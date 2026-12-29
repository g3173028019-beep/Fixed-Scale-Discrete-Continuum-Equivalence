# RSph. Audit of spherical completion and a sharp exponential size estimate

## 1. Verdict

[The spherical completion theorem FSph](five_sphere.md) holds under its stated hypotheses. In particular the upper bound on the number of conditional high coordinates per cell may depend arbitrarily on the fixed auxiliary cutoff. It must be finite uniformly over the cells at that cutoff for the stated placement conclusion. The constructions below give an alternative proof of FSph1 with at most \(\exp(Cd)\) outcomes in dimension \(d\), independently of the largest dimension on the input list. Exponential size is necessary for a single marginal that works for **all** the matrices in the indicated operator ball, even just the symmetric matrices in one dimension parameter \(d\). This lower bound concerns that universal coupling problem. It is not an obstruction to some other realization of a fixed finite list.

### Continuous and finite coupling checks

In FSph1 at \(m\le n\), with \(X\) on the radius-\(\sqrt n\) sphere and \(P:\mathbb R^n\to\mathbb R^m\) a coisometry, write \(PX=R\Theta\). The uniform direction \(\Theta\) is independent of \(R\), including the sign case \(m=1\), and the component perpendicular to \(\operatorname{ran}P^*\) has conditional mean zero given \(PX\). The conditional success probability \(R/\sqrt n\) is admissible. The successful part contributes \(\sqrt{m/n}\,PX\) to the first conditional expectation and the unsuccessful part zero. For the reverse conditional expectation the unsuccessful part has zero vector integral by symmetry. The successful part contributes \(P^*\Theta\,\mathbb E R^2/\sqrt n=(m/\sqrt n)P^*\Theta\) per unit of the smaller uniform marginal. This is \(\sqrt{m/n}\,P^*Y\). Singular values in \([0,1]\) can be averaged from signed choices in a fixed singular vector pair of frames, proving the claim for all contractions after scaling.

Whitening conditional means of a partition changes them uniformly by \(o(1)\) at fixed dimension as the mesh tends to zero. In the regression equations, conditioning on one full piece has norm one on bounded functions even when the piece is rare. Hence no factor of the inverse minimum mass is needed. With \(X,Y\) the two column isometries and the two errors \(E,F\) as in FSph1,
\[
       R=E Y^*+X F^*-X(X^*E)Y^*,\qquad
       R Y=E,\qquad R^*X=F .
\]
These follow by \(F^*Y=X^*E\) and the two isometry equations. The centered columns kill the constants in both directions. This confirms the finite correction with the probability-weighted adjoints, independent of how many partition pieces are used.

### Conditional completion

In the large-mark construction of [CL, Section 6](../dcet21/cubic_law.md) at most \(2m+1\) different noise maps are needed per address because the \(2m\) indicator terms have disjoint rare supports. Each has operator norm at most a fixed power of \(R\), using the inverse-polynomial lower masses and the positive effects. The span of all deterministic parts \(F_x\) has dimension bounded by the number of low quadratic correction functions, even if the underlying conditional law has a much larger cardinality. Its sup norm is polynomial by the norm bound on the cross matrix. This checks the first block of the common flag. The low kernels annihilate that part since they annihilate the individual correction functions.

Write \(V_{x,j}\) for the sum through block \(j\). The required enlargement at \(x\) by the incident operators applied to the \(V_{y,j-1}\) costs at most \(L\sum_{i<j}D_i\le D_j\) additional dimensions. Adjoint operators on reversed edges are part of this list. This proves block tridiagonality in orthogonal increments. Arbitrarily many slots initially cause no difficulty since the flag can first be padded to the same terminal dimension at all addresses. For the original positive-effect version use individual matrix factors of the \(H_l(x)^{1/2}\) before scalar combination, as specified in FSph, Section 5. The incident range count uses the fixed finite alphabet.

Let \(S_{xy}\) be a high counting block and write \(\widehat B_{xy}=\sqrt{\pi_x/\pi_y}B(x,y)\) for the mean counting entry. Dividing the high probability kernel by the mean probability kernel indeed gives the coefficient \(S_{xy}/\widehat B_{xy}\). In (FSph1), both mixed linear terms use only the first flag block by taking adjoints where needed. The bilinear blocks have operator norms \(\le C R^C e^{-cR}\). Their three matchings couple disjoint coordinates within each matching. The regressions at the two ends identify the action on all linear and constant functions of the entire independent noise tuple, including unmatched coordinates. In particular no independence of different matchings in the final convex correction is required.

For each fixed pair of low outcomes the replacement minus the original bilinear term vanishes on affine inputs and its adjoint vanishes there too. On the orthogonal complement the bilinear term acts as zero and each matching contributes at most \(\eta\) in operator norm, by the contraction of conditional expectation. Pointwise fiber norms followed by the mean Markov operator and averaging over the original low outcome therefore bound the global complementary norm by \(3\eta\). These estimates use the fixed lower bound on allowed entries in symmetric counting coordinates. In particular the conditional density lower bound remains \(R^{-C}-O(R^Ce^{-cR})-3\eta>0\). The finite number of outcomes at fixed cutoff gives a positive probability floor for a reversible mean graph with the stated symmetric lower bound, since each stochastic entry is at least the square of its symmetric counting entry.

The original low kernel on affine inputs acts by averaging the independent noise, and both original and replaced steps preserve the affine subspace with arbitrary coefficients on the low outcomes. The observed labels depend only on the low outcomes. Their multiplication therefore preserves the affine subspace, including all the measured pair images. The high isometry, the propagated pair equations, and the central compression remain exact. No sixth-word identity or commutation on the new complement has been used. The complementary norm stays strictly below the finite list of band cutoffs at large \(R\), including on the final adjoint products.

## 2. A universal finite law of exponential size

**Theorem RSph.** For every positive integer \(d\) one can choose a finite law \(\nu_d\) on the sphere of radius \(\sqrt d\) in \(\mathbb R^d\), centered with covariance \(I_d\), with \(|\operatorname{supp}\nu_d|\le C^d\) for one absolute \(C\). For every \(m,n\), and every real \(m\)-by-\(n\) matrix \(T\) of norm at most \(\tfrac12\sqrt{\min(m,n)/\max(m,n)}\), there is a joint density \(k_T\) for these same marginals with
\[
          \tfrac14\le k_T\le C^{m+n},\qquad
          \mathbb E[Y\mid X]=T X,\qquad
          \mathbb E[X\mid Y]=T^*Y
\]
where \(Y\sim\nu_m,\ X\sim\nu_n\). Reversal and transpose symmetrization hold as in FSph. More generally the factor \(1/2\) may be replaced by any \(c<1-\delta\), with lower density \(\delta\in(0,1)\) and \(C=C(c,\delta)\).

**Proof.** Let \(\sigma_d\) be the uniform probability on the indicated sphere. For \(l\ge2\) take the nonnegative density
\[
       K_{d,l}(x,x')=\frac{(1+x\cdot x'/d)^l}
                   {\int (1+x\cdot y/d)^l\,d\sigma_d(y)} .
\]
The denominator is independent of \(x\), and at least one by convexity. Thus the kernel is symmetric and at most \(2^l\). It preserves the uniform law, and its action on the coordinates is a scalar \(\rho_{d,l}\) by symmetry. For \(d\ge2\), \(u=(1+x\cdot y/d)/2\) under the uniform law has density proportional to \(u^{(d-3)/2}(1-u)^{(d-3)/2}\), by slicing the sphere. Weighting by \(u^l\) gives
\[
               \rho_{d,l}=\mathbb E(2u-1)
                           =\frac{l}{l+d-1}.
\]
The same formula at \(d=1\) follows from the two-point distribution. Take \(l_d=10d\) for the first assertion, or \(l_d=\lceil C_1d\rceil\) with \(C_1\ge2\) large enough that \((C_1/(1+C_1))^2>c/(1-\delta)\) for the general form.

Use the continuous coupling of Section 1 with matrix \(T/((1-\delta)\rho_{m,l_m}\rho_{n,l_n})\), allowed by the choice of degrees. Independently apply \(K_{m,l_m}\) and \(K_{n,l_n}\) at the two ends. Since these kernels are symmetric, conditioning the old coordinate given the new one also multiplies by \(\rho\). Thus both regression matrices acquire the product factor \(\rho_{m,l_m}\rho_{n,l_n}\). Mix the result with weight \(\delta\) of the independent law, giving the required regressions. The resulting density is a nonnegative polynomial in the two sphere coordinates of separate degrees at most \(l_m,l_n\), bounded below by \(\delta\) and above by \(1+2^{l_m+l_n}\). The uniform marginal and regression identities initially valid almost everywhere now hold everywhere by continuity and full support.

For each \(d\) choose once a finite positive cubature exact through degree \(l_d+1\) for \(\sigma_d\). Convex hull reduction on the compact sphere gives at most \(\binom{d+l_d+1}{d}\) nodes, since one coordinate of the moment vector is the constant. This is bounded by \(C^d\). Each law is centered and has identity covariance. Restrict the two-variable polynomial density to the two cubatures. All conditional mass and first-moment identities remain exact at each individual node because the integrands have degree at most \(l_d+1\) in the averaged variable. The marginals depend only on the dimension and the fixed constants. No simultaneous choice over uncountably many matrix parameters is needed. This proves the theorem. \(\square\)

**Corollary.** In FSph the common number of noise outcomes may be bounded by
\[
                 \exp(C(N_R+R^C))
\]
in addition to the low-law size. Indeed the product costs at most \(C_2^{\sum_j D_j}\), and minimal geometric padding up to the largest required dimension costs at most a constant times \(N_R+D_0\). The common length of the finite address blocks can therefore be controlled without the mesh size of an approximating spherical partition.

## 3. Necessity of exponential cardinality for a universal law

Let a finite real law be centered and isotropic in dimension \(d\ge2\), and work with this same law at both ends. Suppose the forward regression can be prescribed for every symmetric matrix \(cU\), \(U\) orthogonal and symmetric, with joint density at least \(\delta\), \(0\le\delta<1\). Let \(M\) be the largest norm of a point of positive mass. Subtract the independent part of density \(\delta\) and renormalize. Conditional means of the residual law at one extremal point \(x\) must include \(c M/(1-\delta)\) times every unit vector, since a reflection or the identity takes \(x/M\) to any such vector. Thus the convex hull of the original support divided by \(M\) contains the ball of radius \(a=c/(1-\delta)\). It cannot do so for \(a\ge1\), as the support is finite and lies in the closed unit ball.

For \(0<a<1\) the caps \(\{u\in S^{d-1}:u\cdot y\ge a\}\) for the rescaled support points \(y\) cover the unit sphere. The uniform measure of each is at most \(\tfrac12(1-a^2)^{(d-1)/2}\). Indeed write a uniform direction as a normalized standard Gaussian vector, rotate \(y\) to the first axis, and condition on the squared norm \(S\) of its last \(d-1\) components. The first Gaussian must exceed \(a\sqrt{S/(1-a^2)}\). Use the normal tail bound \(\Pr(G\ge t)\le e^{-t^2/2}/2\) for \(t\ge0\), obtained by translating the integral to \(t+[0,\infty)\), and then integrate the Gaussian Laplace transform. Consequently the support size is at least
\[
                    2(1-a^2)^{-(d-1)/2}.
\]
This proves sharp exponential order for any fixed \(c,\delta\) in the admissible range. The lower bound uses a universal family of regression targets and cannot be directly transferred to a particular finite list of steps.
