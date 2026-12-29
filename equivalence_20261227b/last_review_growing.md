# Independent audit of the growing-input chain

**Verdict.** I found no blocking error in [CH and CH3](last_chain.md). The radii, uniform gap conditioning, number of packet directions, stacked projection and final growth powers are consistent. The two new ingredients compared with [L6-T](last_review_analytic.md) are essential here. The immersion gives uniform control of every normalized growing input direction after stacking three measurements, and the output scale makes all the low inverse-gap costs subpolynomial while preserving the accuracy of the spatial truncations.

## 1. What the two exact injections use

For one site-row span \(R(D)\), the projected spaces \(\mathscr R_{Z_j}(D)\) are the images \(\Pi_{Z_j}R(D)\). The parity identity for \(f\otimes1\) is
\[
       \Pi_{Z_1} M_{f\otimes1}
                         =M_{f\otimes1}\Pi_{Z_0}.
\]
The spectator projection onto \(\mathcal G=\mathbb Rh\) is unchanged, and it commutes with heat since \(h\) is an eigenfunction. Adjoint (L62) restricts its smooth output to \(Z_1\subset\mathcal H_2\); this is exactly where the multiplication yields its full odd-to-even result. For every nonzero \(v\in Z_0\), the slice of \(K_t v\) against \(h\) is a nonzero odd heat vector. [LAH](last_analytic.md) excludes membership of \(M_{f\otimes1}K_t v\) in any positive heat range, including the zero output. Injectivity and the direct sum for the \(J_D\) translates follow by canceling the least time in a dependence, as in (L66).

The middle comparison is the surjection \(\Pi_{Z_1}\mathscr R_{Z_2}(R)=\mathscr R_{Z_1}(R)\). It does not require a lift preserving a common row representative across multiple input directions. For the next map \(\Pi_{Z_3} M_{1\otimes h}=M_{1\otimes h}\Pi_{Z_2}\) holds on the full space. Taking partial inner products against a first-factor even eigenbasis extracts every odd second-factor coefficient and gives the same direct sum by LAH. Thus from starting radius \(R\) and translate lengths bounded by \(D\) one obtains
\[
                     |B_{R+2D+2}(o)|\ge J_D^2 d_0(R).
\]
This verifies both (CH1) at \(R=D\) and the last use at \(R=2D\). If a ball is infinite the eventual lower counts are immediate.

## 2. The growing random test

Let \(b=\log B\). The prefix size is \(n_B=O(e^{b^{1/3}})\); \(n=mn_B\) with \(m=\lceil100b\rceil\). Every fixed power of \(n\), of \(Y=e^{b^{1/3}}\), and of the reciprocal of the gap \(e^{-C\log^2Y}\) is at most \(\exp(C'(1+b^{2/3}))\). This permits all the fixed products below. There are no derivative orders comparable to \(m\) in the probabilistic part. The high-order derivative count in the last section of CH3 acts only on an exponential polynomial.

**Conditioning.** By comparison with the round form the relevant positive energies and the next neighboring levels lie below \(C Y\). Applying [LSQ](last_spacing.md) at the least dyadic frequency exceeding a sufficiently large constant times \(\sqrt Y\) supplies the required eventual gap. Repetitions of that smaller dyadic frequency as \(B\) varies have no effect on eventual almost sure success. In the conditional ball at \(B\), the largest sup displacement between two densities is \(O(B^2\epsilon_B)\), by the projection kernel with \(\epsilon_B=e^{-8b^2}\). Relative min–max moves these energies by \(O(Y B^2\epsilon_B)=o(e^{-C\log^2Y})\). Thus if the gap event occurs anywhere, all the simple branches exist on the entire conditional ball with at least half that gap. Bounding the probability of both a failed packet test and a good gap uses the original uniform volume there.

**Eigenfunction variation.** For a line \(u\) at energy \(\mu=O(Y)\), a density derivative \(v\) gives
\[
       (L_0-\mu \rho)\dot u=\dot\mu\,\rho u+\mu v u,\qquad
       \dot\mu=-\mu\int v u^2\,d\sigma,\qquad
       \langle \dot u,u\rangle_\rho=-\tfrac12\int v u^2\,d\sigma.
\]
The right sides cost \(B^{o(1)}\|v\|_2\) in the indicated scalar or \(L^2\) norms. The reduced inverse costs the same type of bound by the gap, and the fixed elliptic \(H^2\) estimate adds at most a fixed power of \(Y\). The low \(C^s\) bounds at every needed fixed order have the same subpolynomial size. The coarser fixed-order variations in \(C^s\) may contain positive powers of \(B\) from differentiating the density direction. They multiply \(\epsilon_B\) when used for freezing the coefficient at the conditional center. Simple signs can be continued by the same \(H^2\) bound.

**Stack and packet dimensions.** For unit coefficients \(v_j\), the combination \(w=\sum v_j\phi_j\) has weighted mean zero and unit norm. Uniform immersion on the compact near-round ball gives
\[
           \sum_i\left\|\langle df_i,dw\rangle_{\rho_0g_0}/\rho_0
                        \right\|_{2,\sigma}^2
                 \ \ge\ c\int |dw|_{g_0}^2\,d\sigma\ge c'>0 .
\]
The last bound is the first positive even energy. Hence one component has modulus bounded below at a point and throughout a patch of radius at least \(\exp(-C(1+b^{2/3}))\) by the \(C^1\) bound. The patch can be chosen disjoint from its antipode and inside a fixed phase chart. It depends on the tested direction, which is permissible for a fixed conditional volume bound. The full vector coefficient of the selected Chebyshev row loses only \(m^{-1/2}\).

One can pack \(n^2\) disjoint disks with inverse radii \(B^{o(1)}\) in this patch. Their normalized real oscillatory packets and antipodal reflections have uniformly positive \(L^2\) norms by one nonstationary integration by parts, with error \(B^{-1+o(1)}\). The disjoint supports before projection give uniform bounds on every normalized combination. After projection the \(H^2\) error per column is at most \(B^{-20}B^{12+o(1)}\), since this is a round harmonic degree cut at \(B^2\), with round eigenvalue of order \(B^4\). Even a factor \(B^2 n^2\) preserves negligibility. This checks all three inequalities of (CH5), including the lower multiplier bound for every vector in the packet subspace. Its dimension \(n^2\) is eventually much smaller than the available dimension of order \(B^4\).

**Finite differences.** On cutoff support \(E+Wx\asymp B^2\), and \(\lambda_i+\mu_j=O(Y)\). For the multiplier
\[
             q_{lij,\rho}(x)=\frac{B^2\Psi_l(x)}
                                {E+Wx-\lambda_i-\mu_j}
\]
the derivative bounds at each fixed order are \(B^{o(1)}\), uniformly in all three indices. In particular the first absolute Fourier moment has this bound. The following are the error costs in stacked round norm, divided by \(\|h'\|_2\).

| Operation | Upper cost |
|---|---:|
| Change \(\lambda_i,\mu_j\) in the denominator | \(B^{-2+o(1)}\) |
| Change the spectral operator on the unperturbed \(A_{ij}\) by (NO4) | \(B^{-3/2+o(1)}\) |
| Change the gradient pairing with the density factor fixed, after (NO5) | \(B^{-1+o(1)}\) |
| Freeze the direct reciprocal-density term and its operator at the center | \(B^C\epsilon_B\) |
| Evaluate the frozen multiplier on the packet by (CH5) | \(B^{-1/2+o(1)}\) |
| Drop \(\lambda_i+\mu_j\) at the chosen node | \(B^{-2+o(1)}\) |

For the third row, the \(H^1\) change of the gradient product follows from one \(H^2\) difference bound and uniform \(C^2\) bounds on the other factors, with multiplication by the fixed smooth density inverse harmless. The fourth row permits the degree-bound losses because every conditional background is \(O(B^{C_s}\epsilon_B)\) from the center in each fixed \(C^s\) norm. The last two rows use
\[
       \Psi_l(x_{l_0})=\mathbf1_{\{l=l_0\}},\qquad B/W=B^{-1/2}.
\]
The direct reciprocal-density derivative and the negative factor in (AT2) give the positive sign of \(\mathcal D_c\). The \(3n\) terms and all low gap losses fit inside \(B^{o(1)}\). In particular \(B^{-1/2+o(1)}=o(m^{-1/2})\).

**Probability estimate.** The codomain is the direct sum of three round Hilbert spaces, but the central **stacked** range has dimension at most \(n\), not three independently chosen domains. Its orthogonal projection off that range is common to every tested unit array. Requiring \(\mathcal D_c h'\) to survive the projection costs at most \(n\) real dimensions. In every retained parallel slice of dimension at least \(n^2-n\), the bad part has diameter \(O(\sqrt m\,\epsilon_B B^{-6})\) by the finite-difference lower bound. Iterating the central slice volume ratio costs at most \(CB^2/\epsilon_B\) per dimension, absorbing the volume of a unit ball by that of its containing cube. The projected operator on the whole conditional ball has norm \(\le B^C\epsilon_B\), by vanishing at the center and the coarse derivative bounds. Thus the polynomial resolution net is sufficient and its log cost is \(O(n\log B)\). The negative log of the remaining bound is at least \(c(n^2-n)\log B\), which also pays for every grid center. The resulting sums over dyadic \(B\) converge. There is no union over every possible subspace of directions, since the volume bound is obtained for each net vector at each fixed conditional center. The original least singular value is at least its projected counterpart. This proves the asserted use of Borel–Cantelli without conditioning the law on any success event.

## 3. Transfer to the growing input space

I checked the two cutoffs separately. The \(k\asymp P^2\) columns of [LD, (LD4)](last_density.md) lie in the positive heat translates of the first square, and the physical pair is \((f\otimes h)(f\otimes1)\) up to known outer gaps and the second-factor heat eigenvalue. Removing that last scalar costs \(e^{O(T)}\), absorbed by \(e^{CTP^2}\). The \(P^6\) tail uses the fixed minimum nonempty time. Since \(TP^2=O(P^4)\), the error \(e^{-cP^6+CTP^2}\) is negligible. The mean-zero constraint costs at most one dimension, applies before tensoring with \(h\), and removes the constant omitted in (CH4).

Choose \(D\asymp TP^2\) with a sufficiently large constant to pay for the stationary tail, then \(\log B=(10\log D)^3+O(1)\). In particular
\[
 Y\ge D^{10}>P^6,\quad m=O((\log D)^3),\quad
           \log^2 B=O((\log D)^6)=o(D).
\]
The projection of the first factors of \(V'\) to the tested positive prefix is a near isometry in operator norm on the **whole subspace**. Thus it preserves the norm of each interpolated coefficient row separately. The scalar normalization change from \(\rho\,d\sigma\) to probability volume is fixed and nonzero.

Let \(Y_i:V'\to\mathscr R_{Z_0}(D)\) be the three truncated maps. The smooth products \(M_{f_i\otimes1}V'\) are entirely in \(Z_0\) since the first inputs are even and the spectator is exactly \(h\). Hence the use of the projected adjoint and (L63) gives an error \(O(e^{-c'D})\) on each whole map. A dependence of the \(k'J_D\) **stacked** columns supplies one coefficient vector per time, common to the three equations. After taking the inner product with \(h\), the factors \(e^{-s\lambda_h}\) are common and strictly nonzero. The resulting vector exponential polynomial is nontrivial by distinctness of the sums. Normalization on output energies thus uses the same unit direction in all three components.

The number of zeros of that vector and all the nonzero numerators of the derivatives of order \(m+1\) is \(O_r(k'(mD)^r)=B^{o(1)}\). Here it matters that the \(r\) variables are the independent exponentials. Counting all expanded monomials without collecting exponents would give an unnecessary much larger bound. There are order \(B^{1/2}\) centers, and each forbidden point removes at most \(O(B^{1/4})\) centers of radius \(B^{7/4}\). The chosen interval permits monotonicity of the \(m\)-th derivatives. At points in its central half a one-sided finite difference with step \(B^{7/4}/(2m)\) gives the derivative bound of CH3. The Taylor error is at most \((8e B^{-1/4})^m\le e^{-20\log^2 B}\) eventually. All the cutoff supports lie in the region \(|x|\le2\) where this estimate holds.

There is no polynomial coefficient conditioning loss in passing back to the test. At each node the polynomial approximation in the orthonormal input basis differs from a unit vector by at most \(\sqrt{k'}e^{-20\log^2 B}=o(1)\). The smooth prefix projection has lower bound \(1-o(1)\). The resulting coefficient array therefore has norm bounded below, with \(1/2\) valid in a common normalization. To compare its image with zero, first replace the normalized directions by the polynomials while the outputs are still written in the \(k'\)-dimensional input basis. The polynomials are bounded by \(1+o(1)\) throughout the support. Replacing the physical columns and removing the smooth input tails cost at most \(k'\) times the corresponding individual errors there. Only then use exact Chebyshev interpolation to identify this expression with the stack from (CH4). The ratio of the total error to its required lower bound is at most
\[
 C k' B^8 e^{8\log^2 B}
       \left(e^{-20\log^2 B}+e^{-c'D}+e^{-cP^6+CTP^2}\right)=o(1).
\]
This verifies the contradiction even with the \(B^2\) normalization in (CH4). No independence of three unrelated input families is being asserted.

Consequently \(3d_0(2D)\ge k'J_D\), and the two injections give \(|B_{4D+2}|\ge k'J_D^3/3\). Since \(D\asymp P^{2+2/a}\), \(k'\asymp D^{a/(a+1)}\). For \(a=1\) the argument is unconditional at all large radii. For \(a=2\) and any irrational pair the good rational denominators yield the unbounded subsequence of LD. Under its linear-form bound the specified \(a\) works on all dyadic input scales, with interpolation to all large radii by monotonicity. This establishes the exponents \(3r+1/2,\ 3r+2/3,\ 3r+a/(a+1)\) with the stated quantifiers. For \(r=2\) each exceeds six, requiring at least seven coordinates, with no assertion of existence at seven.
