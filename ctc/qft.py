"""SPDX-License-Identifier: MIT. PPS and P-CTC when the CR system is a quantum field (THEOREMS.md, Theorem 10).

Setting. A loop system of finite dimension n (the message) meets a quantum field in a bounded region L
of an ordinary spacetime by a unitary U in A(L) x M_n. Then C = Tr_loop U lies in the local algebra
A(L). The field is in a state with the Reeh-Schlieder property (the Minkowski vacuum, for example).

  10(1)  P-CTC changes the statistics of every region spacelike to L unless C^dag C is a multiple of 1;
         two loop settings are told apart from any spacelike region unless their C^dag C are
         proportional. A local C != 0 never annihilates the vacuum, so the vacuum has no paradox world.
  10(2)  PPS with worlds = records of probes completed outside J+(L) keeps every such record's
         statistics (no Alice -> Bob signalling on those records), for any field and any state;
         HOWEVER, whenever C Omega is cyclic for A(L) and P-CTC would alter a probe's distribution,
         that probe's presence or basis choice changes the state on A(L) (Bob -> Alice superluminal
         signalling — the field-theory version of Theorem 4's outside-split counterexample).
  10(3)  The state rule needs a density matrix of the input region; local algebras of relativistic
         fields (type III) have none, so it is undefined for a field region. Combined with 10(1)-(2),
         a local nontrivial postselected loop on the vacuum faces a genuine QFT trilemma.
  10(4)  Exact example: a qubit loop coupled by U = exp(-i lam sigma_x phi(f)), so C = 2 cos(lam phi(f)).
         For a quasi-free state, with s_f = <phi(f)^2>, s_g = <phi(g)^2>, kappa = <phi(f) phi(g)> and g
         commuting with f (spacelike, or equal-time Gaussian smearings), P-CTC gives
             <phi(g)^2>' = s_g - (2 lam kappa)^2 e^{-2 lam^2 s_f} / (1 + e^{-2 lam^2 s_f}),
         and the density of a phi(g) reading becomes
             p'(y) = p(y) [1 + cos(2 lam kappa y / s_g) e^{-2 lam^2 (s_f - kappa^2 / s_g)}] / (1 + e^{-2 lam^2 s_f}).
         For the massless scalar in 3 + 1 dimensions with Gaussian smearing of width sigma at distance r,
         kappa = F(r / 2 sigma) / (4 pi^2 sigma r) (F = Dawson's integral) -> 1 / (4 pi^2 r^2).

The finite-dimensional functions below are the lattice analogue used by the tests: a pure state of
L x R with full Schmidt rank is cyclic and separating for both factors, which is what the
Reeh-Schlieder theorem provides for a field.
"""
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import dawsn

from models import d_ctc, partial_trace_operator_loop


# ---------------------------------------------------------------- 10(4): the free-field example

def pctc_variance(lam, s_f, s_g, kappa):
    """<phi(g)^2> after P-CTC with C = 2 cos(lam phi(f)), phi(f) and phi(g) jointly Gaussian and commuting."""
    e = np.exp(-2 * lam ** 2 * s_f)
    return s_g - (2 * lam * kappa) ** 2 * e / (1 + e)


def pctc_density(y, lam, s_f, s_g, kappa):
    """Density of a phi(g) reading after P-CTC (no records anywhere)."""
    p = np.exp(-y ** 2 / (2 * s_g)) / np.sqrt(2 * np.pi * s_g)
    damp = np.exp(-2 * lam ** 2 * (s_f - kappa ** 2 / s_g))
    return p * (1 + np.cos(2 * lam * kappa * y / s_g) * damp) / (1 + np.exp(-2 * lam ** 2 * s_f))


def future_density(x, lam, s_f):
    """Density of a later phi(f) reading, inside J+(L): p(x) cos^2(lam x), renormalized (H2', the
    future is reweighted). The same under P-CTC and PPS when nothing outside J+(L) recorded phi."""
    p = np.exp(-x ** 2 / (2 * s_f)) / np.sqrt(2 * np.pi * s_f)
    return p * np.cos(lam * x) ** 2 / ((1 + np.exp(-2 * lam ** 2 * s_f)) / 2)


def massless_two_point(r, sigma):
    """<phi(f) phi(g)> in the 3 + 1 massless vacuum, f and g normalized Gaussians of width sigma on one
    time slice, centres a distance r apart: int d^3k / ((2 pi)^3 2|k|) e^{-sigma^2 k^2} e^{ik.r}."""
    r = np.asarray(r, float)
    small = r < 1e-12 * sigma
    out = np.where(small, 1 / (8 * np.pi ** 2 * sigma ** 2),
                   dawsn(r / (2 * sigma)) / (4 * np.pi ** 2 * sigma * np.where(small, 1, r)))
    return out if out.ndim else float(out)


def massless_two_point_numeric(r, sigma):
    """The same integral done numerically in k (radial form), as a check of the closed form."""
    val, _ = quad(lambda k: np.sin(k * r) * np.exp(-(sigma * k) ** 2), 0, np.inf, limit=400)
    return val / (4 * np.pi ** 2 * r)


def pctc_signal(r, sigma, lam):
    """Change of <phi(g)^2> at distance r caused by a loop at f (P-CTC). PPS: exactly 0 for any probe
    record of phi(g) completed outside J+(L)."""
    s = massless_two_point(0.0, sigma)
    k = massless_two_point(r, sigma)
    return pctc_variance(lam, s, s, k) - s


# ---------------------------------------------------------------- Fock-space check of 10(4)

def _ladder(n):
    return np.diag(np.sqrt(np.arange(1, n)), 1)


def two_mode_field(s_f, s_g, kappa, n):
    """A pure two-mode Gaussian state whose commuting quadratures X = q_1, Y = q_2 (q = (a + a^dag)/sqrt 2)
    have variances s_f, s_g and covariance kappa: these stand for phi(f) and phi(g) in the vacuum. A
    two-mode squeezer sets the correlation, local squeezers the variances. Returns (psi, X, Y)."""
    a = _ladder(n)
    eye = np.eye(n)
    A, B = np.kron(a, eye), np.kron(eye, a)
    t = abs(kappa) / np.sqrt(s_f * s_g)
    r = np.arctanh(t) / 2
    c = np.cosh(2 * r)
    z1, z2 = -np.log(2 * s_f / c) / 2, -np.log(2 * s_g / c) / 2
    sign = 1.0 if kappa >= 0 else -1.0
    two = sign * r * (A.conj().T @ B.conj().T - A @ B)                       # two-mode squeezing first
    local = z1 / 2 * (A @ A - A.conj().T @ A.conj().T) + z2 / 2 * (B @ B - B.conj().T @ B.conj().T)
    vac = np.zeros(n * n, complex)
    vac[0] = 1
    psi = expm(local) @ (expm(two) @ vac)
    q = (a + a.T) / np.sqrt(2)
    return psi / np.linalg.norm(psi), np.kron(q, eye), np.kron(eye, q)


def loop_coupling(X, lam):
    """U = exp(-i lam sigma_x (x) X) on (field) x (loop qubit), field first; C = Tr_loop U = 2 cos(lam X)."""
    sx = np.array([[0, 1], [1, 0]], complex)
    w, v = np.linalg.eigh(X)
    H = np.kron(v @ np.diag(w) @ v.conj().T, sx)
    return expm(-1j * lam * H)


def function_of(X, fn):
    w, v = np.linalg.eigh(X)
    return v @ np.diag(fn(w)) @ v.conj().T


# ---------------------------------------------------------------- 10(3): no worlds in a field region

def chain_block_spectrum(n_sites, block, mass, spacing):
    """Symplectic eigenvalues nu_k >= 1/2 of the reduced ground state of a block of sites in the middle
    of a lattice scalar field (open chain). With q_i = sqrt(a) phi_i, H = sum p^2 / 2 + q^T V q / 2,
    V = m^2 + (discrete Laplacian) / a^2, so <q q^T> = V^{-1/2} / 2 and <p p^T> = V^{1/2} / 2."""
    lap = 2 * np.eye(n_sites) - np.eye(n_sites, k=1) - np.eye(n_sites, k=-1)
    w, v = np.linalg.eigh(mass ** 2 * np.eye(n_sites) + lap / spacing ** 2)
    Xq = (v / np.sqrt(w)) @ v.T / 2
    Pp = (v * np.sqrt(w)) @ v.T / 2
    i0 = (n_sites - block) // 2
    sl = slice(i0, i0 + block)
    nu = np.sqrt(np.clip(np.linalg.eigvals(Xq[sl, sl] @ Pp[sl, sl]).real, 0.25, None))
    return np.sort(nu)


def block_entropy(nu):
    n = nu - 0.5
    n = n[n > 1e-14]
    return float(np.sum((n + 1) * np.log(n + 1) - n * np.log(n)))


def largest_world_weight(nu):
    """Largest eigenvalue of the block's reduced state: the weight of the heaviest world the state rule
    could pick (product of thermal ground-state weights 1 / (n_k + 1))."""
    return float(np.prod(1 / (nu + 0.5)))


# ---------------------------------------------------------------- lattice analogue of 10(1)-(2)

def random_state(d_l, d_r, rng, schmidt_rank=None):
    """A pure state of L x R; full Schmidt rank by default (cyclic and separating for both sides)."""
    k = min(d_l, d_r) if schmidt_rank is None else schmidt_rank
    lam = rng.random(k) + 0.1
    lam /= np.linalg.norm(lam)
    ul = np.linalg.qr(rng.normal(size=(d_l, d_l)) + 1j * rng.normal(size=(d_l, d_l)))[0]
    ur = np.linalg.qr(rng.normal(size=(d_r, d_r)) + 1j * rng.normal(size=(d_r, d_r)))[0]
    return sum(lam[i] * np.kron(ul[:, i], ur[:, i]) for i in range(k))


def reduced_l(psi_or_rho, d_l, d_r):
    rho = psi_or_rho if psi_or_rho.ndim == 2 else np.outer(psi_or_rho, psi_or_rho.conj())
    return np.einsum('ijkj->ik', rho.reshape(d_l, d_r, d_l, d_r))


def reduced_r(psi_or_rho, d_l, d_r):
    rho = psi_or_rho if psi_or_rho.ndim == 2 else np.outer(psi_or_rho, psi_or_rho.conj())
    return np.einsum('ijik->jk', rho.reshape(d_l, d_r, d_l, d_r))


def pctc_on_l(C, psi, d_l, d_r):
    """P-CTC with C acting on L only; returns the normalized output state of L x R."""
    out = np.kron(C, np.eye(d_r)) @ psi
    return np.outer(out, out.conj()) / np.vdot(out, out).real


def c_of(U, d_l, n):
    return partial_trace_operator_loop(U, d_l, n)


def record_probabilities(rho, d_l, d_r, basis_r):
    """Probabilities of a probe record of R in the orthonormal basis basis_r (columns)."""
    red = reduced_r(rho, d_l, d_r)
    return np.real(np.einsum('ir,ij,jr->r', basis_r.conj(), red, basis_r))


def pps_with_records(U, psi, d_l, d_r, n, basis_r):
    """PPS whose worlds are the outcomes r of a probe record of R completed outside J+(L): each world is
    the no-loop state conditioned on r, then P-CTC on L (open-loop fallback if C kills it), weight kept.
    Returns the output state of L x R and the world weights."""
    C = c_of(U, d_l, n)
    rho = np.outer(psi, psi.conj())
    out = np.zeros_like(rho)
    weights = []
    for r in range(d_r):
        P = np.kron(np.eye(d_l), np.outer(basis_r[:, r], basis_r[:, r].conj()))
        rho_r = P @ rho @ P
        w = np.trace(rho_r).real
        weights.append(w)
        if w < 1e-15:
            continue
        CC = np.kron(C, np.eye(d_r))
        o = CC @ rho_r @ CC.conj().T
        z = np.trace(o).real
        if z > 1e-12 * w:
            out += w * o / z
        else:                                                     # open-loop fallback (Theorem 8)
            out += open_loop_on_l(U, rho_r, d_l, d_r, n)
    return out, np.array(weights)


def open_loop_on_l(U, rho, d_l, d_r, n):
    """Loop cut and fed 1/n: Tr_loop[U (rho x 1/n) U^dag], U acting on L x loop."""
    Ufull = embed_l_loop(U, d_l, d_r, n)
    big = Ufull @ np.kron(rho, np.eye(n) / n) @ Ufull.conj().T
    return np.einsum('iaja->ij', big.reshape(d_l * d_r, n, d_l * d_r, n))


def embed_l_loop(U, d_l, d_r, n):
    """U on L x loop  ->  U on (L x R) x loop."""
    T = U.reshape(d_l, n, d_l, n)
    full = np.einsum('ambn,rs->armbsn', T, np.eye(d_r))
    return full.reshape(d_l * d_r * n, d_l * d_r * n)


def dctc_on_l(U, psi, d_l, d_r, n):
    """D-CTC with the loop meeting L only: a channel on L, so R's state cannot change."""
    rho = np.outer(psi, psi.conj())
    return d_ctc(embed_l_loop(U, d_l, d_r, n), rho, d_l * d_r, n)
