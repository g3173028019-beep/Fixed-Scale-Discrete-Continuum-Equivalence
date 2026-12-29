# Can an actual positive jump generator match the observations?

## 1. A general obstruction at four insertions

Fix a real nonconstant normalized eigenfunction \(f\) with eigenvalue \(\lambda>0\) of the nonnegative smooth Laplacian \(H\) of a closed connected Riemannian manifold with probability volume. Let \(\tau>0\). Consider an atomic stationary reversible Markov semigroup with self-adjoint nonnegative generator \(A\), with a bounded real probe \(g\) of unit norm. Work with the same time scale on both sides. We do not assume a uniform bound on the jump rates.

**Theorem J1.** There is no such atomic semigroup with the correct band action and stationary correlations
\[
          C_4(1,n,1)\qquad (n=1,2,3,\ldots)
\]
for this one eigenfunction. Even an unbounded subset of central waits suffices if the two transitions have pure point spectra with nonzero multipliers locally finite away from zero. With all integer waits, no compactness, upper rate bound, finite site count or simple complementary spectrum is required.

**Proof.** The exact action \(e^{-\tau A}g=e^{-\tau\lambda}g\) forces \(Ag=\lambda g\) by spectral calculus. Alternatively this action follows from the two unit-probe correlations at gaps 1 and 2 by computing the squared norm of the multiplier error. Each four-point correlation in the statement equals \(e^{-2\tau\lambda}\) times the \(n\)-th moment of the multiplier distribution of \(g^2\), with the analogous expression for \(f^2\). On \([0,1]\) equality of all positive moments identifies finite measures except possibly at zero by polynomial density. Both exponential steps are injective, so the mass at zero vanishes on both sides. In the locally finite pure point case, a difference with a nonzero coefficient has a largest positive multiplier with that property, giving the same conclusion along an unbounded subsequence by exponential dominance.

The identified spectral measure gives
\[
  \int g^4=\int f^4=:M_4,\qquad
  \mathcal E_A(g^2)=\int\frac{-\log z}{\tau}\,d\sigma_{g^2}(z)
      =\mathcal E_H(f^2)=\tfrac43\lambda M_4 .
\]
The last identity is the smooth calculation \(4\int f^2|df|^2=(4/3)\langle f^3,Hf\rangle\). These quantities are finite. The logarithm is used on the common spectral measure only. It requires no observation at smaller time steps.

For any reversible Markov step \(Q_s=e^{-sA}\), symmetrization gives the exact identity
\[
 \frac43\left\langle g^3,\frac{I-Q_s}{s}g\right\rangle
    -\left\langle g^2,\frac{I-Q_s}{s}g^2\right\rangle
      =\frac1{6s}\sum_{i,j}w_i Q_s(i,j)(g_i-g_j)^4.               \tag{J1}
\]
The spectral measures also show that the square belongs to the operator domain itself. This extra regularity matters for an arbitrary countably atomic space.

Let \(b_s(i)=s^{-1}\sum_j Q_s(i,j)(g_j-g_i)^2\). Since \(g\) is bounded and \(g^2\in\operatorname{Dom}(A)\) by equality of the spectral measures and smoothness of \(f^2\),
\[
             b_s\longrightarrow b=2\lambda g^2-A(g^2)
                        \quad\text{in }L^2(w).
\]
In particular \(b\ge0\) and \(\int b\,dw=2\lambda\). The left side of (J1) tends to zero by the two energy identities. For one stationary pair with increment \(D=g_j-g_i\), this says \(\mathbb E D^4=o(s)\). Also \(\mathbb E D^2=O(s)\). Consequently \(\mathbb E|D|^3=o(s)\) by Cauchy–Schwarz. For a smooth real function \(\psi\) on a neighborhood of the bounded range, stationarity and Taylor's formula give
\[
             0=-\lambda\int g\psi'(g)\,dw+\tfrac12\int b\psi''(g)\,dw .
\]
Choose any scalar value \(c\) taken by an atom. Let \(\psi''(x)\) be a smooth nonnegative bump of height 1 at \(c\), supported in \((c-\delta,c+\delta)\) and bounded by 1. Choose its primitive \(\psi'\) bounded by \(2\delta\). The second integral is at least the \(b\)-mass of \(\{g=c\}\), and the first is bounded in magnitude by \(2\lambda\delta\int |g|\,dw\). Since \(\delta\) is arbitrary the \(b\)-mass vanishes at that value. There are only countably many values, contradicting \(\int b=2\lambda>0\). This proves J1. \(\square\)

The argument uses the generator domain of a putative continuous-time realization on a **fixed atomic measure**. It does not take a lattice-spacing limit and uses no measurement at times below \(\tau\). In particular it remains valid for self-adjoint Markov generators defined by closed forms that are not specified by a finite sum over neighbors.

## 2. A finite witness when the retained square has finite spectral support

**Corollary J2.** Let the smooth square have exactly \(h\) distinct spectral multipliers of nonzero weight at the given heat step. Correct band action and central waits \(n=1,\ldots,2h+1\) in J1 are already impossible for an atomic reversible Markov semigroup. If the fourth static moment is supplied take \(n=0,\ldots,2h\) instead, where \(n=0\) denotes the central coincidence with the two outer waits still positive.

**Proof.** Form \(p(z)=\prod_\ell(z-\xi_\ell)\) over the \(h\) visible multipliers. The candidate spectral measure integrates \(z p(z)^2\) to zero by the indicated positive moments, hence is supported on those multipliers and possibly zero. Zero mass is excluded by injectivity. The positive weights are uniquely determined by an invertible Vandermonde system using moments 1 to \(h\). With moment zero available simply use \(p^2\). Apply J1. \(\square\)

A shorter test sometimes suffices. For a real normalized \(f\) write \(u\) for the projection of \(f^2\) onto the observed band and \(v=\|f^2-u\|^2\). Suppose \(v>0\) and this residual belongs to a single smooth level of energy \(\nu\). The static tensor and band action then give
\[
 \tfrac43\lambda\int f^4-\langle u,Hu\rangle=v\nu .
\]
Knowing one central wait fixes \(\langle g^2-u',Q_\tau(g^2-u')\rangle=v e^{-\tau\nu}\). The residual's spectral energy is at most \(v\nu\) by (J1) and monotone convergence in the quadratic form, which needs no domain assumption at the outset. Jensen's inequality for the strictly convex exponential implies the same energy is at least \(v\nu\) and forces the residual to be an eigenfunction at equality. Thus \(g^2\) lies in the operator domain and (J1) is saturated, impossible by the preceding argument. The case \(v=0\) is even more immediate from the retained action. This extends the one-delay test in [the gap note](curved_gap.md) from finite jump matrices to arbitrary reversible atomic Markov semigroups.

## 3. One consequence for apparent fractional time steps

The matrices constructed at one time in [the local existence proof](bounded_degree.md) reproduce the exponential operator on the specified retained functions. An injective positive finite matrix may have a self-adjoint logarithm with negative off-diagonal rates. A singular stochastic matrix may not have such a logarithm at all. A common connected discrete-time model matching all strictly positive-gap words has, under H1 and a nonconstant smooth probe, a nontrivial nullspace. Even when a positive model matches through order four alone and has no kernel, J1 prevents extending it to a reversible stochastic semigroup whenever all the indicated waits agree. Functional calculus on a low invariant space by itself does not confer stochastic positivity on the complete microscopic operator.

**A useful diagnostic.** For an arbitrary self-adjoint positive injective stochastic transition \(P\), positivity of \(P^{1/n}\) entrywise for an unbounded set of integers \(n\) would give a reversible Markov semigroup: for any \(s>0\) use integer powers of these roots with exponents over \(n\) tending to \(s\). The spectral theorem gives strong convergence to \(P^s\), and the nonnegative cone is closed. The unit is fixed. Strong continuity at zero follows from injectivity. Therefore for a model matching J1's full four-factor tests, only finitely many such principal roots can be stochastic. This is a property of the single fixed matrix and does not require an additional measurement or a change of microscopic scale.
