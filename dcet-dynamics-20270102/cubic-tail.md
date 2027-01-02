# Optimal concentration of stationary mass at fixed spacing

The prediction exponent in [PC](predict.md) is attainable by a single stationary model, simultaneous in precision. Take the trigonometric alphabet of PC at visible lattice rank \(k\), and any prescribed compact interval of positive heat gaps. This includes any one tick. Use the effective \(k\)-torus obtained by taking a lattice basis. Measured frequencies can have arbitrary bounded displacements in that basis. Write \(N_\pi(\eta)\) for the least number of atoms carrying probability at least \(1-\eta\).

**Theorem CT.** At any prescribed separation there is a common countable directed realization on \(k\) Euclidean coordinates with bounded jumps and
\[
                    \pi\{|x|>R\}\le C e^{-cR^3},\qquad
                   N_\pi(e^{-u})\asymp (1+u)^{k/3}
                          \quad(u\ge1).                           \tag{CT1}
\]
The site likelihoods, stationary probability and jump bound are common to all mixed positive gaps in the interval. The steps may be made commuting, with both band actions and the strict norm cutoff of [C12](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) on any fixed complete band containing the observations. The log ratios of the stationary fluxes in opposite directions on the same edges can be required to be arbitrarily small, with a fixed bound chosen in advance.

Every countable stationary realization of even one of these ticks satisfies the lower order bound on \(N_\pi\), without geometric hypotheses. More generally in \(n\) separated coordinates the optimal spatial tail exponent for \(n\ge k\) is \(3n/k\). For \(n<k\) no stretched exponential stationary tail of any positive power is possible. These are exponents of **mass**, distinct from the mark deviations of [O](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/one-tick.md).

## 1. A carrier with cubic tails

We use the two-lane normalization of [C §§9.1–9.2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md), with a compact transfer in place of its first lane. The second lane also acquires a cubic tail. This latter statement requires a compact-operator estimate. Exponential decay of return probabilities alone gives no such conclusion.

Fix the finite propagation range \(L\ge1\), and the cutoff margin and flux precision as in C §9.3. Choose \(0<\delta<1/4\) and \(0<t<\delta/4\) sufficiently small for those margins. These parameters concern the carrier only. The band cutoff radius \(m\) will be taken large, and \(D=m+L\). Use a symmetric matrix on the positive integers
\[
            H_{ij}=\epsilon\,e^{-\gamma i^2-\gamma j^2}
                            ( (2L+1)\mathbf1_{i=j}
                               +\mathbf1_{0<|i-j|\le L}).
\]
Here \(\epsilon>0\) is a small fixed constant such that \(\|H\|\le t/2\), and \(\gamma>0\) will be chosen sufficiently small, independently of \(m\). The constant \(\epsilon\) need not depend on \(\gamma\). The matrix is positive definite by diagonal scaling of a strictly diagonally dominant band matrix. It is compact. Use the identical finite vectors \(v=u=b\,2^{-D}\mathbf1_{[1,D]}\) of C, with \(b\) small.

For clarity recall the normalization. In a lane with matrix \(H\), use \(a=(1-H)^{-1}v\), \(c=(1-H)^{-1}u\). The transition from \(i\) to \(j\) is \(H_{ij}a_j/a_i\), to the root is \(v_i/a_i\), and from the root to \(i\) is \(u_i a_i\). The mass relative to unit root mass is \(a_i c_i\), and the first-return probabilities of lengths \(l+2\) are \(u^\top H^l v\). Give the root holding probability \(s=1-\delta\) and fill the remaining return sequence with a second tridiagonal lane.

Write \(\omega\) for the spectral measure of \(H\) at \(v\). The probability \(\chi\) proportional to
\[
                \frac{s\delta\,\delta_\delta-\omega}{z^2-t^2}
\]
is supported in \([0,t/2]\cup\{\delta\}\). Its mean is at least \(\delta/2\) by the uniform smallness of \(b\). The Jacobi matrix \(G\) of multiplication by \(z\) in its orthonormal polynomial basis has positive off-diagonals, nonnegative diagonal and norm \(\delta\). Its basis is infinite because \(H^j v\) has a new last nonzero coordinate at every step. Use the two vectors \(\sqrt Z(G-tI)e_1,\sqrt Z(G+tI)e_1\), with \(Z\) the total mass before normalizing \(\chi\). The same normalization works, and the sum of the two return sequences is \(s\delta^{l+1}\) at lengths \(l+2\). All flux and operator norm bounds in C §9.3 use only the norm bounds and the ratio of the two entry vectors on the second lane. They are unchanged. In particular the two root copies in the synchronous product give the exact scalar identities (C3).

**First lane.** For fixed \(m\) and \(j>D\), let \(b_j=\sup_{i\ge j}a_i\). Then
\[
               b_j\le C e^{-\gamma j^2}b_{j-L}
\]
by the homogeneous tail equation. Iteration gives \(b_j\le C_m e^{-c_\gamma j^3}\). Here \(c=a\) as vectors.

**Second lane.** Decreasing nonzero eigenvalues \(\lambda_j\) of \(H\), counting multiplicity, satisfy
\[
                \lambda_j\le C \exp(-c j^2).
\]
For example restrict the quadratic form to the subspace vanishing in the first \(j-1\) coordinates. Thus the positive support of \(\chi\) in decreasing order \(z_1,z_2,\ldots\) has this same upper bound with adjusted constants. Define
\[
          P_l(z)=\prod_{i=1}^l\frac{z-z_i}{1-z_i},\qquad
          R_{l-1}(z)=\frac{1-P_l(z)}{1-z}.
\]
The second expression is a polynomial of degree at most \(l-1\). On the support of \(\chi\), including zero, \(P_l\) vanishes or has magnitude at most
\(\prod_{i=1}^l z_i/(1-\delta)^l\le C e^{-c'l^3}\).
Consequently \((I-G)^{-1}e_1\) is within this order of the first \(l\) coordinate span, by the spectral representation and \(1-z\ge1-\delta\). Both normalized lane columns are linear combinations of this resolvent column and \(e_1\), since \((I-G)^{-1}G=(I-G)^{-1}-I\). Their product has tail bounded by \(C e^{-c''l^3}\). This proves the required mass bound on both lanes. Constants may depend on the chosen model.

## 2. Positivity after the change of carrier

The first-lane transition to any positive neighbor \(j\) of \(i\) with \(|j-i|\le L\) is at least \(H_{ij}^2\), since \(a_j\ge H_{ji}a_i\). The root entries in either direction at \(i\le D\) are bounded below by \(\exp(-C D)\), using \(a_i\ge v_i\) and \(\|a\|_2\le\|v\|_2/(1-t/2)\). These estimates suffice in the synchronous \(k\)-fold product and root split. A required ordinary neighbor edge of maximum endpoint radius \(R\) now has carrier probability at least
\[
                    \exp(-C_0 D-C_1\gamma R^2) .                 \tag{CT2}
\]
The constants may be fixed independently of \(\gamma,m\).

Put the spectral labels at the ordinary sites indexed by absolute values of their integer coordinates. Use real sine and cosine pairs, so local multiplicity is bounded. Every measured multiplication changes addresses by at most \(L\), increasing \(L\) to cover the whole chosen band. The eigenenergies are at least \(c R^2\) on labels of radius \(R\) by positive definiteness. In the construction [C §§8.2–8.4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) split the transfer at half the smallest allowed time. The only baseline edges carrying a high-frequency correction have both spectral radii above \(m-L\), with differences at most \(L\). For a low–high correction the ordinary site is adjacent to the root and the high label has radius at most \(D\). For a high–high correction the carrier edge is between the two ordinary labels. Thus if \(R\) denotes the larger spectral radius, the correction in the outgoing kernel (C16), before its finite terminal weight, is at most
\[
                   C(1+m)^C e^{-c_2 R^2}
\]
uniformly in time. This follows termwise from the two heat factors in (C14), bounded Fourier modes, polynomially many core labels and the polynomial inverse of the small factor \(\zeta\) in (C16). The receiving sign average has total mass one. The carrier lower bound (CT2) holds on each such edge with this \(R\), also for root edges.

Choose \(\gamma\) so small that \(C_1\gamma<c_2/2\). Then take \(m\) large. Division by (CT2) leaves a uniform relative error tending to zero, since \(R>m-L\) and \(D=m+L\). The incoming kernel in (C16) has its original small error. This establishes the only changed positivity estimate. All exact block and stationarity identities in (C14)–(C18), commutation by the common carrier, and the norm and flux estimates in §§8.4, 9.3 now apply. The observed likelihoods are true node evaluations, so their possible zeros cause no difficulty. The product lanes and auxiliary labels require only boundedly many slots over each integer point, with constants depending on the chosen finite cutoff. A bounded change of scale and bounded displacements for slots give the asserted positive separation, bounded jumps and cubic localization.

## 3. Sharpness and other dimensions

For \(n=k\), the upper bound for \(N_\pi\) follows by truncating at radius \(O((1+u)^{1/3})\). The lower bound is (PC7) on any one measured clock. In dimension \(n\), separation and an upper tail \(Ce^{-cR^\beta}\) would give \(N_\pi(e^{-u})=O((1+u)^{n/\beta})\), so \(\beta\le3n/k\). Below \(k\) any such tail implies the concentration hypothesis (AC2) and contradicts the [one-tick lower bound](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-tick.md).

For \(n\ge k\), one needs to use the extra coordinates without breaking any bounded jumps. Use the placement lemma of [O §§10–11](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/one-tick.md) in its purely geometric form, namely a bounded-displacement-on-edges, bounded-occupancy assignment from \(\mathbb N_0^k\) to \(\mathbb Z^n\) with output radius at most \(C(1+R)^{k/n}\) at input radius \(R\). It applies to all slots above a fixed address. Consequently a site outside output radius \(r\) came from input radius at least \(c r^{n/k}-1\). This gives the claimed tail exponent without altering any probability. This proves CT. \(\square\)
