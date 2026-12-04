"""SPDX-License-Identifier: MIT. PPS and P-CTC with a quantum field as the CR system (THEOREMS.md, Theorem 10).

  10(1)  P-CTC is local only if C^dag C is a multiple of 1; otherwise every spacelike region changes,
         and two settings are told apart unless their C^dag C are proportional. A local C != 0 never
         annihilates the vacuum. (Lattice analogue: a pure state of full Schmidt rank is cyclic and
         separating, as the Reeh-Schlieder theorem makes the vacuum.)
  10(2)  PPS with worlds = probe records completed outside J+(L) keeps their statistics (Alice -> Bob),
         but lets an outside probe signal superluminally back to L (Bob -> Alice) whenever P-CTC would
         have changed those records; D-CTC is two-way local.
  10(3)  A field region has no world of nonzero weight: on a lattice, the heaviest eigenvector of a
         block's state loses all weight and the entropy grows as (1/3) ln(1/a) as the spacing a -> 0.
  10(4)  Exact free-field example, checked in Fock space; the 3 + 1 massless two-point function; the
         P-CTC signal falls as r^-4 and never vanishes.

Run from the repository root:  python -B ctc/tests/test_qft.py
"""
from pathlib import Path
import sys
import unittest

import numpy as np
from scipy.integrate import quad

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from field_loop import truncated_model  # noqa: E402
from models import partial_trace_operator_loop  # noqa: E402
from qft import (block_entropy, c_of, chain_block_spectrum, dctc_on_l, function_of, future_density,  # noqa: E402
                 largest_world_weight, loop_coupling, massless_two_point, massless_two_point_numeric,
                 pctc_density, pctc_on_l, pctc_signal, pctc_variance, pps_with_records, random_state,
                 record_probabilities, reduced_l, reduced_r, two_mode_field)

RNG = np.random.default_rng(1010)
ATOL = 1e-10


def haar(d):
    z = RNG.normal(size=(d, d)) + 1j * RNG.normal(size=(d, d))
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def r_after(C, psi, d_l, d_r):
    return reduced_r(pctc_on_l(C, psi, d_l, d_r), d_l, d_r)


class PCTCIsNonlocal(unittest.TestCase):
    def test_a_generic_loop_changes_every_spacelike_region(self):
        for d_l, d_r in ((2, 2), (3, 3), (2, 4)):
            for _ in range(5):
                psi = random_state(d_l, d_r, RNG)
                C = c_of(haar(2 * d_l), d_l, 2)
                self.assertGreater(np.abs(r_after(C, psi, d_l, d_r) - reduced_r(psi, d_l, d_r)).max(), 1e-3)

    def test_local_exactly_when_c_dagger_c_is_a_multiple_of_one(self):
        """<=: a product U = V x W gives C = Tr(W) V. =>: X -> Tr_L[(X x 1) psi psi^dag] is injective on
        operators of L when psi has full Schmidt rank (finite Reeh-Schlieder), so a change is forced."""
        d_l, d_r = 3, 3
        psi = random_state(d_l, d_r, RNG)
        C = c_of(np.kron(haar(d_l), haar(2)), d_l, 2)
        np.testing.assert_allclose(r_after(C, psi, d_l, d_r), reduced_r(psi, d_l, d_r), atol=ATOL)
        rho = np.outer(psi, psi.conj())
        cols = []
        for i in range(d_l):
            for j in range(d_l):
                X = np.zeros((d_l, d_l))
                X[i, j] = 1
                cols.append(reduced_r(np.kron(X, np.eye(d_r)) @ rho, d_l, d_r).reshape(-1))
        self.assertEqual(np.linalg.matrix_rank(np.array(cols).T, tol=1e-10), d_l ** 2)

    def test_without_entanglement_nothing_moves(self):
        """The nonlocality comes from the entanglement the Reeh-Schlieder theorem guarantees: with a
        product state, P-CTC on L leaves R alone."""
        psi = random_state(3, 3, RNG, schmidt_rank=1)
        C = c_of(haar(6), 3, 2)
        np.testing.assert_allclose(r_after(C, psi, 3, 3), reduced_r(psi, 3, 3), atol=ATOL)

    def test_two_settings_are_told_apart_unless_proportional(self):
        d_l, d_r = 3, 3
        psi = random_state(d_l, d_r, RNG)
        C1, C2 = c_of(haar(6), 3, 2), c_of(haar(6), 3, 2)
        self.assertGreater(np.abs(r_after(C1, psi, 3, 3) - r_after(C2, psi, 3, 3)).max(), 1e-3)
        C3 = 2.5 * haar(3) @ C1                                    # C3^dag C3 = 6.25 C1^dag C1
        np.testing.assert_allclose(r_after(C3, psi, 3, 3), r_after(C1, psi, 3, 3), atol=ATOL)

    def test_the_vacuum_has_no_paradox_world(self):
        psi = random_state(3, 3, RNG)
        for _ in range(10):
            C = c_of(haar(6), 3, 2)
            P = np.outer(haar(3)[:, 0], haar(3)[:, 0].conj())     # even a rank-one C
            for M in (C, P):
                self.assertGreater(np.linalg.norm(np.kron(M, np.eye(3)) @ psi), 1e-3)
        prod = random_state(3, 3, RNG, schmidt_rank=1)               # a product state can be killed
        a = prod.reshape(3, 3)[:, np.argmax(np.abs(prod.reshape(3, 3)).sum(0))]
        a = a / np.linalg.norm(a)
        kill = np.eye(3) - np.outer(a, a.conj())
        self.assertLess(np.linalg.norm(np.kron(kill, np.eye(3)) @ prod), 1e-10)

    def test_a_coupling_that_leaves_the_vacuum_alone_is_not_local(self):
        """FIELD_LOOP.md's beamsplitter: C maps the vacuum to a multiple of itself, yet C is not a
        multiple of 1, so by the separating property it is not an operator of any local region."""
        n = 18
        U, _ = truncated_model(1.2, 0.7, n)
        C = partial_trace_operator_loop(U, n, n)
        v = C[:, 0]
        self.assertLess(np.linalg.norm(v - v[0] * np.eye(n)[0]), 1e-9)
        self.assertGreater(np.abs(C[:6, :6] - C[0, 0] * np.eye(6)).max(), 1e-2)


class PPSProbeRecords(unittest.TestCase):
    def test_probe_records_outside_keep_their_statistics(self):
        for d_l, d_r in ((2, 3), (3, 3)):
            for _ in range(6):
                psi = random_state(d_l, d_r, RNG)
                U = haar(2 * d_l)
                B = haar(d_r)
                p0 = record_probabilities(np.outer(psi, psi.conj()), d_l, d_r, B)
                out, w = pps_with_records(U, psi, d_l, d_r, 2, B)
                np.testing.assert_allclose(w, p0, atol=ATOL)
                np.testing.assert_allclose(record_probabilities(out, d_l, d_r, B), p0, atol=1e-9)
                pc = record_probabilities(pctc_on_l(c_of(U, d_l, 2), psi, d_l, d_r), d_l, d_r, B)
                self.assertGreater(np.abs(pc - p0).max(), 1e-4)

    def test_the_future_still_changes(self):
        d_l, d_r = 3, 3
        psi = random_state(d_l, d_r, RNG)
        U = haar(6)
        out, _ = pps_with_records(U, psi, d_l, d_r, 2, haar(3))
        self.assertGreater(np.abs(reduced_l(out, d_l, d_r) - reduced_l(psi, d_l, d_r)).max(), 1e-3)

    def test_outside_probe_signals_to_the_loop_region(self):
        """Theorem 10(2b): splitting worlds on Bob's spacelike probe records in R lets Bob signal
        superluminally to Alice in L, both by turning the probe on/off and by switching probe basis.
        Only when C^dag C is proportional to 1 (product U) does the signal vanish."""
        d_l, d_r = 3, 3
        psi = random_state(d_l, d_r, RNG)
        U = haar(2 * d_l)
        C = c_of(U, d_l, 2)
        B1, B2 = haar(d_r), haar(d_r)
        rho_l_nop = reduced_l(pctc_on_l(C, psi, d_l, d_r), d_l, d_r)
        rho_l_b1 = reduced_l(pps_with_records(U, psi, d_l, d_r, 2, B1)[0], d_l, d_r)
        rho_l_b2 = reduced_l(pps_with_records(U, psi, d_l, d_r, 2, B2)[0], d_l, d_r)
        self.assertGreater(np.abs(rho_l_b1 - rho_l_nop).max(), 1e-3)
        self.assertGreater(np.abs(rho_l_b1 - rho_l_b2).max(), 1e-3)
        U_prod = np.kron(haar(d_l), haar(2))
        C_prod = c_of(U_prod, d_l, 2)
        np.testing.assert_allclose(
            reduced_l(pps_with_records(U_prod, psi, d_l, d_r, 2, B1)[0], d_l, d_r),
            reduced_l(pctc_on_l(C_prod, psi, d_l, d_r), d_l, d_r),
            atol=ATOL,
        )

    def test_dctc_is_local(self):
        psi = random_state(2, 3, RNG)
        out, _, _ = dctc_on_l(haar(4), psi, 2, 3, 2)
        np.testing.assert_allclose(reduced_r(out, 2, 3), reduced_r(psi, 2, 3), atol=1e-9)


class NoWorldsInAFieldRegion(unittest.TestCase):
    def test_the_heaviest_world_loses_its_weight_in_the_continuum(self):
        """A block of fixed physical length (m * length = 1) in a lattice field: halving the spacing adds
        (1/3) ln 2 to the entropy (two endpoints, c = 1) and multiplies the largest eigenvalue of the
        block's state by a fixed factor < 1, so it tends to 0: no eigenvector keeps a nonzero weight."""
        S, top = [], []
        for k in (16, 32, 64, 128):
            nu = chain_block_spectrum(4 * k, k, 1.0, 1.0 / k)
            S.append(block_entropy(nu))
            top.append(largest_world_weight(nu))
        for ds in np.diff(S):
            self.assertAlmostEqual(ds, np.log(2) / 3, delta=0.005)
        ratios = np.array(top[1:]) / np.array(top[:-1])
        self.assertTrue(np.all(ratios < 0.93))
        self.assertLess(abs(np.log(top[-1]) + S[-1] / 2), 0.25)     # single-copy entanglement ~ S/2


class FreeField(unittest.TestCase):
    PARAMS = ((0.4, 0.6, 0.2), (0.5, 0.5, -0.3))

    def test_c_is_twice_the_cosine_of_the_field(self):
        psi, X, Y = two_mode_field(0.4, 0.6, 0.2, 14)
        for lam in (0.5, 1.3):
            C = partial_trace_operator_loop(loop_coupling(X, lam), 14 * 14, 2)
            np.testing.assert_allclose(C, 2 * function_of(X, lambda w: np.cos(lam * w)), atol=1e-10)

    def test_the_variance_formula(self):
        for s_f, s_g, k in self.PARAMS:
            psi, X, Y = two_mode_field(s_f, s_g, k, 40)
            for lam in (0.0, 0.8, 1.5, 3.0):
                o = 2 * function_of(X, lambda w: np.cos(lam * w)) @ psi
                o /= np.linalg.norm(o)
                self.assertAlmostEqual(np.vdot(o, Y @ Y @ o).real, pctc_variance(lam, s_f, s_g, k), delta=1e-9)

    def test_the_distribution_of_the_distant_field(self):
        """Characteristic function <cos(tY)> after P-CTC, from the operator and from the density."""
        for s_f, s_g, k in self.PARAMS:
            psi, X, Y = two_mode_field(s_f, s_g, k, 40)
            lam = 1.2
            o = 2 * function_of(X, lambda w: np.cos(lam * w)) @ psi
            o /= np.linalg.norm(o)
            for t in (0.7, 2.0):
                op = np.vdot(o, function_of(Y, lambda w: np.cos(t * w)) @ o).real
                dens = quad(lambda y: np.cos(t * y) * pctc_density(y, lam, s_f, s_g, k), -12, 12)[0]
                self.assertAlmostEqual(op, dens, delta=1e-8)
            self.assertAlmostEqual(quad(lambda y: pctc_density(y, lam, s_f, s_g, k), -12, 12)[0], 1, delta=1e-10)

    def test_the_future_is_reweighted(self):
        s_f, s_g, k = self.PARAMS[0]
        psi, X, Y = two_mode_field(s_f, s_g, k, 40)
        lam = 1.2
        o = 2 * function_of(X, lambda w: np.cos(lam * w)) @ psi
        o /= np.linalg.norm(o)
        for t in (0.5, 1.7):
            op = np.vdot(o, function_of(X, lambda w: np.cos(t * w)) @ o).real
            dens = quad(lambda x: np.cos(t * x) * future_density(x, lam, s_f), -12, 12)[0]
            self.assertAlmostEqual(op, dens, delta=1e-8)

    def test_a_probe_record_of_the_distant_field_is_unchanged_under_pps(self):
        n = 12
        psi, X, Y = two_mode_field(0.4, 0.6, 0.2, n)
        a = np.diag(np.sqrt(np.arange(1, n)), 1)
        q = (a + a.T) / np.sqrt(2)
        p_op = 1j * (a.T - a) / np.sqrt(2)
        U = loop_coupling(q, 1.2)                                   # field mode at f only, x loop qubit
        B_q = np.linalg.eigh(q)[1]                                  # record: a reading of phi(g)
        B_p = np.linalg.eigh(p_op)[1]                               # incompatible record: pi(g)
        p0 = record_probabilities(np.outer(psi, psi.conj()), n, n, B_q)
        out_q, w = pps_with_records(U, psi, n, n, 2, B_q)
        np.testing.assert_allclose(record_probabilities(out_q, n, n, B_q), p0, atol=1e-9)
        pc = record_probabilities(pctc_on_l(c_of(U, n, 2), psi, n, n), n, n, B_q)
        self.assertGreater(np.abs(pc - p0).max(), 1e-3)
        # Bob -> Alice signalling in the free-field example: measuring phi(g) vs pi(g) or nothing shifts <phi(f)^2>
        out_p, _ = pps_with_records(U, psi, n, n, 2, B_p)
        var_q = np.trace(reduced_l(out_q, n, n) @ q @ q).real
        var_p = np.trace(reduced_l(out_p, n, n) @ q @ q).real
        var_nop = np.trace(reduced_l(pctc_on_l(c_of(U, n, 2), psi, n, n), n, n) @ q @ q).real
        self.assertGreater(abs(var_q - var_p), 1e-3)
        self.assertGreater(abs(var_q - var_nop), 1e-3)

    def test_the_massless_two_point_function(self):
        for r in (0.3, 1.0, 2.5, 6.0):
            self.assertAlmostEqual(massless_two_point(r, 1.0) / massless_two_point_numeric(r, 1.0), 1, delta=1e-7)
        self.assertAlmostEqual(massless_two_point(1e-9, 1.0) / massless_two_point(0.0, 1.0), 1, delta=1e-6)
        self.assertAlmostEqual(massless_two_point(200.0, 1.0) * 4 * np.pi ** 2 * 200.0 ** 2, 1, delta=1e-4)

    def test_the_pctc_signal_falls_as_r_to_the_minus_four_and_never_vanishes(self):
        s = massless_two_point(0.0, 1.0)
        lam = 1 / np.sqrt(2 * s)
        sig = [pctc_signal(r, 1.0, lam) for r in (40.0, 80.0, 160.0)]
        self.assertTrue(all(x < 0 for x in sig))
        for a, b in zip(sig, sig[1:]):
            self.assertAlmostEqual(a / b, 16, delta=0.05)


if __name__ == '__main__':
    unittest.main(verbosity=1)
