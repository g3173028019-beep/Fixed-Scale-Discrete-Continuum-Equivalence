# Equal spacing, unseen spectrum and a sharp volume criterion

26 December 2026 · One real scalar probe · One fixed heat time

The following results sharpen the [previous single-probe argument](curved_review.md).

* Among generic smooth four-dimensional realizations **one fifth-order sequence at exactly equal gaps** determines the metric and the normalized eigenfunction. The probe may be any positive-eigenvalue eigenfunction. Its index, eigenvalue and the lower-order sequences are unnecessary.
* If the source probe is the first positive eigenfunction, that single fifth sequence also determines the minimum-volume realization in its dimension among competitors with a simple first probe and nonzero cubic moment. No assumption about their spectral resonances, cyclicity or higher multiplicities is needed. Theorem 9 proves this even when an exact multiplier compression is initially unavailable.
* Starting from one generic source, allow an arbitrary smooth competitor with a bounded scalar probe. Equal-gap fourth and fifth sequences and probe normalization force the competing Laplacian to contain the source spectrum. If both manifolds have the same dimension, the competitor has at least the source volume. **Equality of absolute volumes forces isometry** even when the competitor has no genericity assumptions. This conclusion permits an initially unknown set of missing spectral levels of zero Weyl density.
* Without information about volume or dimension, adjoining the equal-gap sixth sequence characterizes every competitor as a minimal-fiber Riemannian submersion onto the source. A single positively weighted average of that sequence already suffices once the fourth and fifth sequences match.

All sequences are exact at an unbounded set of positive integer delays. The word lengths are bounded. Statements about an unbounded schedule do not imply that finitely many measurements suffice.

## 1. Spectral setup and the resonance test

Let \(X\) be a smooth closed connected Riemannian manifold, with normalized volume, nonnegative Laplacian \(\Delta\), and \(K=e^{-\tau\Delta}\) at a known \(\tau>0\). For a bounded real \(f\) with multiplication operator \(M_f\), use

\[
 C_r^f(n)=
 \langle f,K^n M_f K^n\cdots M_f K^n f\rangle
\]

with \(r\) copies of \(f\) and \(r-1\) equal gaps, \(n\ge1\). These are ordinary stationary moments. One may extract the sequences from a temporal record at the one step \(\tau\) by taking every \(n\)-th sample. We use the exact expectation values.

**Lemma 1.** On a fixed closed connected manifold of dimension \(d\ge3\), generically there is no nontrivial equality of two finite sums of positive Laplace eigenvalues with positive integer coefficients when at least one side involves fewer than \(d\) distinct eigenvalues. The other side may contain arbitrarily many. In particular unordered pair sums, allowing repetitions and including the simple zero eigenvalue, determine their summands.

**Proof.** Work locally where the relevant positive indices are simple and suppose a relation \(\sum_i c_i\lambda_i=0\) persists on an open set. Combine repeated indices, delete zero coefficients and take \(c_i\) to be signed integers with the positive side having fewer than \(d\) distinct indices. Normalize the real eigenfunctions \(f_i\) in probability volume. For a trace-free cometric perturbation \(B\) the volume is stationary to first order and \(\dot\lambda_i=\int B(df_i,df_i)\). Thus

\[
 T=\sum_i c_i df_i\otimes df_i=\phi\,g
\]

pointwise by arbitrary localized variations. Evaluating on a nonzero common kernel vector of the positive group gives \(\phi\le0\). Yet \(\int{\rm tr}_g T=\sum_i c_i\lambda_i=0\), so \(\phi=0\) everywhere. The spans of the positive and negative differential families must coincide at each point, since the two positive sums of squares then have the same kernel. Hence their union has rank at most the number of positive indices. Choose all those indices and one negative index. Their number is at most \(d\), and [Lemma G](curved_review.md) supplies a metric in the alleged open set where these differentials are independent somewhere. This contradiction proves empty interior. Countable intersection with the simple-spectrum sets proves the assertion. \(\square\)

Only the simple-spectrum input and the local column perturbation in Lemma G are needed here. In particular there is no reliance on a full rational-independence theorem for the spectrum.

For the remaining arguments let \(f\) be a real unit eigenfunction of positive eigenvalue \(\lambda\), with cyclic square. Write \(P_a\) for spectral projection at a distinct eigenvalue \(a\) and put

\[
 r_a=P_a f^2,\qquad w_a=\|r_a\|^2,\qquad
 B_{ab}=\langle r_a,M_f r_b\rangle,\qquad \gamma=\int f^3.
\]

Cyclicity is equivalent to simple spectrum and \(w_a>0\) at every level. In particular \(r_0=1\), \(r_\lambda=\gamma f\) and \(\gamma\ne0\). Symmetry and the eigenfunction equation give

\[
 B_{0a}=\gamma\,{\bf1}_{a=\lambda},\qquad
 B_{\lambda a}=\gamma w_a ,
\]

\[
 C_4^f(n)=\sum_a w_a e^{-\tau n(2\lambda+a)},\qquad
 C_5^f(n)=\sum_{a,b} B_{ab} e^{-\tau n(2\lambda+a+b)} .
 \tag{1}
\]

These Dirichlet series identify their grouped exponents and coefficients from the values on **any unbounded subset** of positive integers. For a difference series, divide by the slowest decaying exponential with nonzero coefficient. The remaining terms vanish in the limit by absolute convergence at \(n=1\) and local finiteness of the exponents. Absolute convergence follows from the finite heat trace and bounded coefficients. This principle identifies grouped sums only. Lemma 1 will separate their individual summands where needed.

## 2. A single equal-gap fifth sequence

**Theorem 2.** Within the residual class of smooth metrics described here on closed connected manifolds of dimensions \(d\ge4\), the single sequence \(C_5^f(n)\) on any unbounded set determines the manifold up to isometry and the chosen normalized real nonconstant eigenfunction. The index need not be supplied.

**Proof.** Intersect the residual sets of Lemma 1 with those giving cyclic squares and separation by the tuple of gradient functions in [Sections 1–3 of the companion proof](curved_review.md). Require these properties for **every** positive index. Let \(\mathcal S\) be the set of exponents in (1) with nonzero coefficients, in eigenvalue units so the common \(\tau\) is removed. Then

\[
 \mathcal S=\{u\}\ \cup\
 \{s_{ab}=2\lambda+a+b:\ a,b>0,\ B_{ab}\ne0\},
 \qquad u=3\lambda .
 \tag{2}
\]

The singleton is distinct from the other entries by Lemma 1. Every \(s_{aa}\) occurs since \(B_{aa}=\|r_a\|^2\int f\varphi_a^2\) for a real unit eigenfunction \(\varphi_a\) and its square is cyclic. Every \(s_{\lambda a}\) occurs by the row formula above. No assumption on the other off-diagonal entries is required.

One can find \(u\) from addition on the observed set. It is the unique element taking part in **no nontrivial equality of two unordered pair sums** of elements of \(\mathcal S\), allowing repeated terms. Indeed each observed \(s_{ab}\) with \(a\ne b\) satisfies

\[
 2s_{ab}=s_{aa}+s_{bb}.
\]

Every diagonal participates by choosing the other index to be \(\lambda\), or any other index if \(a=\lambda\). A relation \(u+s_{ab}=s_{cd}+s_{ef}\) would require \(\lambda+a+b=c+d+e+f\), impossible by Lemma 1 since the left side has at most three distinct indices and the two sides have different numbers of summands. A relation \(2u=s_{cd}+s_{ef}\) likewise requires \(2\lambda=c+d+e+f\). Relations with \(u\) on both sides cancel to trivial equalities. Thus \(\lambda=u/3\) is recovered.

Remove \(u\). The diagonal entries \(s_{aa}\) are now exactly the elements that are **not** midpoints of two distinct remaining elements. Each off-diagonal entry is such a midpoint, and a diagonal midpoint would require \(4a=b+c+d+e\), forcing all four indices equal to \(a\) by Lemma 1. Consequently \(s_{aa}/2-\lambda\) gives precisely the positive spectrum. Pair-sum uniqueness now identifies \(B_{aa}\) directly and \(B_{ab}\) for \(a\ne b\) by halving the grouped coefficient. The coefficient at \(u\) is \(2\gamma\). The row \(B_{\lambda a}\) gives every \(w_a\).

Thus the orthogonal basis \(r_a\), all its norms, the Laplacian on it and the matrix of \(M_f\) are identified up to the unitary sending one such basis to the other. This unitary sends \(1=r_0\) to 1. By the [smooth multiplier argument](curved_review.md) it induces an isometry carrying the first probe to the second. \(\square\)

If the probe is specified to be a **first** positive eigenfunction, dimension \(d\ge3\) suffices. The smallest exponent is then \(3\lambda\), and the midpoint step uses a single distinct eigenvalue on its short side. In both variants the use of genericity is symmetric between source and competitor in this theorem.

## 3. The exact compression determined against an arbitrary competitor

Take a source as above of dimension \(d\ge3\), requiring only cyclicity of \(f^2\), pair-sum uniqueness, and the geometric conditions stated below. A competing smooth closed connected Riemannian manifold \(Y\) has normalized volume and a bounded real probe \(g\). Primes indicate its operators. Assume

\[
 C_4^g(n)=C_4^f(n),\qquad C_5^g(n)=C_5^f(n)
 \tag{3}
\]

on an unbounded set of positive integers. Also require \(\|g\|_2=1\), or just equality of one two-point correlation \(C_2^g(n_0)=e^{-\tau n_0\lambda}\) at a known positive integer \(n_0\).

**Lemma 3.** These conditions force \(g\) to be a unit eigenfunction of eigenvalue \(\lambda\), and give an isometric linear embedding \(U:L^2(X)\to L^2(Y)\) such that

\[
 U1=1,\quad Uf=g,\quad
 U\Delta=\Delta' U,\quad U^* M_g U=M_f .
 \tag{4}
\]

Its range is reducing for \(\Delta'\). It is the closed cyclic span of \(g^2\) under the heat operator.

**Proof.** Let \(b\) be the lowest eigenvalue with \(g_b=P'_b g\ne0\). The zero probe is ruled out by (3). By self-adjointness

\[
 C_4^g(n)=\|(K')^{n/2} M_g (K')^n g\|^2,
 \qquad e^{2\tau b n}C_4^g(n)\longrightarrow\|g_b\|^4.
\]

Indeed the inner rescaled heat vector tends to \(g_b\), multiplication is bounded, and the outer heat tends strongly to projection onto constants. Comparing with (1) gives \(b=\lambda,\ \|g_b\|=1\). Either stated normalization rules out any further spectral component by positivity of the two-point spectral coefficients. Thus \(g\) has a smooth representative.

The fourth sequence now gives \(\|P'_a g^2\|^2=w_a\) on the source spectrum and zero elsewhere. Put \(r'_a=P'_a g^2\). The equal-gap fifth sequence identifies every entry \(\langle r'_a,M_g r'_b\rangle=B_{ab}\) by pair-sum uniqueness on just the **source** spectral set, since every other \(r'_a\) is zero. In particular \(\langle r'_\lambda,g\rangle=\gamma\) and \(\|r'_\lambda\|=|\gamma|\), so \(r'_\lambda=\gamma g\) even if \(\lambda\) is multiple on \(Y\). Sending \(r_a\) to \(r'_a\) gives (4). The range is a sum of lines in eigenspaces, hence reducing and exactly the claimed cyclic span by spectral projection. \(\square\)

The operator identity in (4) is a compression. The missing part is

\[
 Q=I-UU^*,\qquad L=Q M_g U=M_g U-U M_f.
 \tag{5}
\]

A conclusion that \(L=0\) requires more argument. The next two sections give different ways of obtaining geometric rigidity.

## 4. One additional averaged sixth-order statistic

For every positive integer \(n\) use the equal-gap sixth moment. The exact identity is

\[
 C_6^g(n)-C_6^f(n)
 =e^{-2\tau n\lambda}
 \big\|(K')^{n/2} L K^n f^2\big\|^2\ge0 .
 \tag{6}
\]

Indeed the middle gap splits into two half heat steps in the squared norm of the propagated three-insertion vector. Its two components are orthogonal, since (4) gives the visible component and the orthogonal complement is reducing. Only the analytic proof uses the half step, whereas the observed gaps are all \(n\tau\).

**Theorem 4.** Under Lemma 3, assume the source tuple defined in Section 5 separates points. Let \(\pi_n\) be any fixed probability distribution on positive integers with unbounded support, for instance \(2^{-n}\). Then

\[
 \sum_n\pi_n C_6^g(n)=\sum_n\pi_n C_6^f(n)
 \tag{7}
\]

if and only if \(g=f\circ p\) for a surjective Riemannian submersion \(p:Y\to X\) with minimal fibers. In particular one aggregate scalar with this unbounded random choice of equal gaps suffices. This does not assert a bound on elapsed time.

**Proof.** Every term in the weighted difference is nonnegative by (6). At each supported \(n\), injectivity of the positive-time heat operator forces \(L K^n f^2=0\). These vectors before applying \(L\) have dense span even on a sparse unbounded subset. Indeed orthogonality to all those translates gives a zero Dirichlet series with coefficients \(\langle v,r_a\rangle\), forcing each coefficient zero by the leading-exponent argument. The \(r_a\) are complete. Thus \(L=0\). Equation (4) now intertwines the multipliers exactly, and [the one-sided geometric argument](curved_review.md) proves the assertion and its converse. In the smooth pullback direction all stationary moments agree. \(\square\)

## 5. Fifth-order rigidity at minimum volume

There is a geometric alternative to the additional scalar (7). Write

\[
 h_0=f,\qquad h_{j+1}=\langle df,dh_j\rangle,\qquad
 \mathcal F=(h_0,\ldots,h_{2d}).
\]

**Theorem 5.** Suppose the normalized source eigenfunction has cyclic square, the source spectrum has unique unordered pair sums, and the source tuple \(\mathcal F\) is injective everywhere and immersive off the finite critical set of \(f\). These conditions hold simultaneously for every positive eigenfunction on a residual set of smooth metrics on each closed connected manifold of dimension \(d\ge3\). Under (3) and either normalization of Lemma 3, among all smooth closed connected competitors the following hold.

1. The dimension of \(Y\) is at least \(d\).
2. In dimension \(d\), \({\rm vol}(Y)\ge{\rm vol}(X)\).
3. In dimension \(d\), equality of absolute volumes is equivalent to existence of an isometry \(p:Y\to X\) with \(g=f\circ p\).

Equivalently the geometric source can be singled out by first minimizing the dimension and then the absolute volume among all smooth competitors with the same data. Any spectral complement of the visible cyclic space on another competitor either has positive leading Weyl density or is absent. In particular merely allowing finitely many unobserved eigenvectors introduces no new equal-dimensional realization.

The proof uses local spectral asymptotics of the unknown **smooth** realizations. The observations are all made at a fixed positive time unit. No varying microscopic mesh or continuum limit occurs.

### 5.1. The immersion condition is generic

Injectivity and the required jet control were proved in [Theorem C and Lemma B](curved_review.md). For completeness, at any regular point choose normal coordinates with \(\nabla f\) along the first axis. Infinitesimal trace-free cometric variations supported away from that point with stationary probe eigenvalue realize every prescribed finite jet of \(\dot f\) satisfying the derivatives of the homogeneous eigenfunction equation through the required order. At each order at least two, that equation fixes only the trace of the new symmetric derivative tensor in terms of lower orders.

Keep \(\dot f,d\dot f\) zero there. For \(1\le j\le2d\) the term of highest order in the variation of \(dh_j\) is

\[
 2\,\nabla^{j+1}\dot f(\nabla f,\ldots,\nabla f,\cdot),
\]

with \(j\) copies of \(\nabla f\). All lower terms use already chosen jets. The trace-free part of the new tensor alone maps onto the cotangent space under this contraction. In normal coordinates the real and imaginary parts of \((x_1+i x_k)^{j+1}\), \(2\le k\le d\), are harmonic and supply the first and the \(k\)-th direction. Thus the projected vectors \(dh_1,\ldots,dh_{2d}\) modulo \(df\) can be varied arbitrarily and independently at that point. In local frames their matrix has \(2d\) rows and \(d-1\) columns. The strata of rank at most \(d-2\) have codimension at least \(d+2\), by the rank-\(j\) codimension formula \((2d-j)(d-1-j)\).

On the compact restrictions \(|df|\ge1/n\), using a fixed auxiliary norm, a finite family of parameter variations suffices near every defective point by compactness and finite minors. The parameter derivative is surjective in these neighborhoods, and new eligible defects cannot occur away from them for small parameters. Each rank stratum in the joint space of points and parameters has dimension strictly smaller than the parameter dimension, so its projection has measure zero. This proves open dense avoidance at each \(n\), as in the compact exhaustion in the proof of Theorem C. The Morse condition is generic by the same argument for first jets of \(f\) and transversality of \(df\) to the zero section, using Sard's theorem on the projection of that joint zero set. A Morse function on a compact manifold has finitely many critical points. Intersect over positive eigenvalue indices and the residual sets in Lemma 1 and the previous cyclicity argument.

### 5.2. Restricted spectral traces determine differential invariants

Write \(\Pi_X(T)={\bf1}_{[0,T]}(\Delta)\), \(N_X(T)={\rm rank}\,\Pi_X(T)\), and likewise on \(Y\). By (4), \(N_Y(T)\ge N_X(T)\). The Weyl law

\[
 N_X(T)\sim (2\pi)^{-d}\omega_d\,{\rm vol}(X)\,T^{d/2}
\]

proves the first two assertions of Theorem 5, with \(\omega_d\) the Euclidean unit ball volume. We also use the local Weyl law, in its diagonal form for a closed manifold. For every smooth scalar \(v\),

\[
 \frac{{\rm Tr}(\Pi_X(T)M_v\Pi_X(T))}{N_X(T)}
       \longrightarrow \int_X v\,d\mu_X .
 \tag{8}
\]

Here \(\mu_X\) is normalized volume, so the leading dimensional constant cancels. These versions follow from the diagonal spectral projector expansion in [Rivera, Theorem 2.4 and Remark 2.5](https://www.numdam.org/item/10.5802/afst.1699.pdf#page=15) with the identity inserted.

Assume the dimension and absolute volume are equal. Then, with \(Q\) as in (5),

\[
 {\rm rank}\big(Q\Pi_Y(2T)\big)=N_Y(2T)-N_X(2T)=o(N_X(T)).
 \tag{9}
\]

The following step deals with the unbounded derivatives in the commutators used to recover the metric. Small relative rank of missed modes alone would not justify estimating an unbounded word by its norm.

**Lemma 6.** Let \(W\) be a fixed noncommutative polynomial in two variables, with real coefficients, such that \(W_X=W(\Delta,M_f)\) and \(W_Y=W(\Delta',M_g)\) on the smooth cores equal multiplication by smooth functions \(v_X,v_Y\). Under (4) and (9) one has

\[
 \int_X v_X\,d\mu_X=\int_Y v_Y\,d\mu_Y.
 \tag{10}
\]

**Proof.** On the smooth cores, telescope each word of \(W_Y U-UW_X\). Every occurrence of \(\Delta' U-U\Delta\) vanishes. By (5) the remaining terms have the form

\[
 D_Y\,Q\,M_g U D_X,
 \tag{11}
\]

where \(D_Y,D_X\) are fixed differential operators of orders \(p,q\), respectively. The embedding \(U\) intertwines Laplacians and preserves all spectral Sobolev norms, hence maps smooth functions to smooth functions. Its adjoint does likewise on the smooth core, since the range reduces the Laplacian. The same holds for \(Q\).

Restrict (11) on the right to \(\Pi_X(T)\). Insert \(\Pi_Y(2T)+(I-\Pi_Y(2T))\) after \(Q\). The first contribution has rank \(o(N_X(T))\) by (9), regardless of its norm. The second tends to zero in operator norm. To justify the latter, set \(J=M_g U D_X\) and \(\mathcal D(J)=\Delta' J-J\Delta\). For any nonnegative integer \(m\),

\[
 \mathcal D^m(J)=
 \sum_{j=0}^m \binom mj
 ({\rm ad}_{\Delta'}^j M_g)\,U\,
 ({\rm ad}_\Delta^{m-j} D_X).
 \tag{12}
\]

The orders of the two differential factors are at most \(j\) and \(q+m-j\), since commutation with a scalar second-order operator raises differential order by at most one. By Sobolev boundedness and the intertwining of \(U\), (12) is bounded from \(H^{q+m}(X)\) to \(L^2(Y)\). On a unit source eigenfunction \(\varphi\) of eigenvalue \(a\le T\),

\[
 \|(\Delta'-a)^m J\varphi\|_2
 \le C_m(1+T)^{(q+m)/2}.
\]

At target energies \(b>2T\) one has \(b-a>b/2\). The operator \(Q\) commutes with all the projections. Applying the \(H^p\)-to-\(L^2\) bound for \(D_Y\) therefore yields, for \(T\ge1,\ m>p/2\),

\[
 \|D_Y Q(I-\Pi_Y(2T))J\varphi\|_2
 \le C_{m,p,q}\, T^{(p+q-m)/2}.
\]

Summing squares over the \(N_X(T)\) basis vectors controls the Hilbert–Schmidt norm. Taking \(m>p+q+d/2\) proves decay even in that norm.

After summing the finitely many terms we have

\[
 (W_Y U-UW_X)\Pi_X(T)=R_T+E_T,
 \qquad {\rm rank}(R_T)=o(N_X(T)),\qquad \|E_T\|=o(1).
\]

The **sum** on the left is uniformly bounded because both evaluated polynomials are multipliers. Consequently \(\|R_T\|=O(1)\), although such a bound need not hold for individual unbounded words. Compress with \(\Pi_X(T)U^*\) on the left. Its trace is \(o(N_X(T))\) using the rank bound on the first term and the norm bound on the second. Thus the trace of \(W_X\) on the source window differs by \(o(N_X(T))\) from the trace of \(W_Y\) on the corresponding visible target window. Adjoining the missing target eigenvectors changes that latter trace by at most \(\|W_Y\|(N_Y(T)-N_X(T))=o(N_X(T))\). Applying (8) on both sides gives (10). \(\square\)

### 5.3. Recovering the map and extending over critical points

The identity

\[
 -\tfrac12[[\Delta,M_u],M_v]=M_{\langle du,dv\rangle}
 \tag{13}
\]

on smooth functions expresses each multiplier by \(h_j\), and each multiplier by \(G_{ij}=\langle dh_i,dh_j\rangle\), as one of the fixed polynomials in Lemma 6. The same is true for the corresponding tuple \(\mathcal F'\) built on \(Y\) from \(g\), with its metric Gram matrix \(G'\). Thus all polynomials in the entries of \((\mathcal F,G)\) have the same normalized integral as their counterparts on \(Y\). By polynomial density on the compact union of their images, the joint probability laws are the same. Their supports are exactly the images by full support of the volumes.

The source \(\mathcal F\) is injective and compact, so

\[
 p=\mathcal F^{-1}\circ\mathcal F':Y\to X
\]

is continuous and onto, \(g=f\circ p\), and \(G'=G\circ p\). Put \(X_0=X\setminus{\rm Crit}(f)\). On \(X_0\) the source tuple is immersive. At each point select \(d\) components as smooth local coordinates there. Their target counterparts show that \(p\) is smooth on \(Y_0=p^{-1}(X_0)\). Equality of the corresponding Gram matrices proves that \(p:Y_0\to X_0\) is a local isometry. It is proper by compactness of \(Y\), hence a finite covering. The punctured manifold \(X_0\) is connected for \(d\ge2\). Its volume is the entire volume of \(X\). Equality of absolute volumes forces the one-sheet case. Also \(Y_0\) is dense since its complement has zero volume.

The inverse on \(X_0\) is distance nonincreasing into \(Y\) for the ambient distances. Indeed the intrinsic distance on \(X_0\) equals the ambient distance on \(X\), since a path through a finite set of excluded points can be detoured around small coordinate balls in dimension at least two with arbitrarily small excess length. The inverse therefore extends continuously to \(X\). It is inverse to \(p\) everywhere by density and continuity. In particular \(Y\setminus Y_0\) is now also finite, so the same detour argument gives equality of the two ambient distances. The resulting distance-preserving bijection is a Riemannian isometry. This proves Theorem 5. \(\square\)

The volume qualification has content. A nontrivial connected \(k\)-sheeted Riemannian cover of the source with the probe pulled back reproduces every scalar correlation but has volume \(k\,{\rm vol}(X)\). Thus neither absolute volume nor uniqueness among all larger-volume competitors follows from scalar observations alone on a general base.

## 6. A first probe and a single fifth-order record against resonant spectra

The preceding equal-gap fifth-sequence proof for two generic systems used pair-sum uniqueness on both sides. For a first eigenfunction there is a stronger argument using the additive structure of the exponents. It allows arbitrary resonances of the competing spectrum.

**Theorem 7.** Let \(f\) be the first positive unit eigenfunction of a source as in Theorem 5 satisfying Lemma 1. Let \(g\) be a unit eigenfunction of the **simple first positive eigenvalue** of any competing smooth closed connected manifold. Suppose \(\int g^3\ne0\), or that the two first eigenvalues are known to agree. Assume equality only of the scalar sequence \(C_5(n)\) on an unbounded subset of positive integers. Write \(\mu\) for the second distinct positive eigenvalue of the source.

1. Every source eigenvalue occurs on the competitor, with the same squared norm of the spectral projection of the probe square. Additional active levels of \(g^2\), if any, have the form
   \[
   \lambda+\sum_{j=1}^k(a_j-\lambda),\qquad k\ge2,\quad
   a_j>\lambda\ \text{source eigenvalues}.
   \tag{14}
   \]
2. The fourth moment and each equal-gap fourth correlation of the competitor are at least the corresponding source values. Equality at **one** delay, including zero, gives the full conclusion of Lemma 3 and hence Theorems 4 and 5 under their remaining conditions.
3. If \(\mu>7\lambda/6\), the conclusion in part 2 follows with **no** fourth-order observation. Thus in equal dimension and absolute volume the sole fifth-order record identifies the geometry even against this larger class of competitors. The gap condition is sufficient. Its optimality is not asserted.

**Proof.** Let the competing first eigenvalue be \(\lambda'\). If the competing cubic is nonzero, the first nonzero exponent is \(3\lambda'\) with coefficient \(2\int g^3\). All nonconstant pairs have exponent at least \(4\lambda'\). The same comparison on the source forces \(\lambda'=\lambda\) and \(\int g^3=\gamma\). If the eigenvalue is already known, the coefficient at \(3\lambda\) gives the same conclusion.

For each system take the set of positive **shifts** of active levels, denoted by \(S\) for the source and \(S'\) for the competitor. Thus \(S=\{a-\lambda:a>\lambda\}\), whereas \(S'=\{a-\lambda:a>\lambda,\ \|P'_a g^2\|>0\}\). Both are locally finite subsets of the strictly positive line. In the fifth-order expansion remove the isolated \(3\lambda\) term, the \(4\lambda\) term from \((\lambda,\lambda)\), and shift all remaining exponents down by \(4\lambda\). If \(D\) denotes the common support of the resulting nonzero grouped coefficients, then

\[
 D\subseteq S\cup(S+S),\qquad D\subseteq S'\cup(S'+S').
\]

Moreover for each \(p\in S'\) there is a nonzero linear contribution \(2\gamma\|P'_{\lambda+p}g^2\|^2\) at \(p\), since the competing first eigenspace is simple. If \(p\notin D\), cancellation requires an expression \(p=q+r\) with \(q,r\in S'\) strictly smaller. Induction on the locally finite set \(S'\) shows that \(S'\) lies in the additive monoid generated by \(D\). The same statement holds for \(S\). Consequently the three sets generate a common additive monoid.

Every \(p=a-\lambda\in S\) is irreducible in this monoid. A decomposition into two or more source shifts would imply

\[
 a+(k-1)\lambda=\sum_{j=1}^k a_j,
 \qquad a_j>\lambda,\quad k\ge2,
\]

contradicting Lemma 1 since there are only two distinct indices on the left. Each such irreducible element must belong to any generating set, in particular \(S'\). At its exponent no pair of positive shifts can contribute. The fifth-order coefficient thus gives precisely the same projection norm for the two systems. Simplicity gives equality at \(\lambda\), and the constant coefficients coincide by normalization. This proves part 1. The positive expansion of \(C_4\) in (1) immediately gives part 2.

Finally integration by parts for any real unit eigenfunction \(h\) of eigenvalue \(\lambda\) gives

\[
 \sum_a \big(a-\tfrac43\lambda\big)\|P_a h^2\|^2=0,
\]

because \(\langle h^2,\Delta h^2\rangle=\tfrac43\langle h^3,\Delta h\rangle\). Subtract the identities for \(g\) and \(f\). Only the possible extra active levels remain. Their eigenvalues are at least \(2\mu-\lambda\), strictly greater than \(4\lambda/3\) under the assumed gap. Every remaining contribution would be positive, an impossibility. With no extra active levels the fifth-order coefficients recover the entire compressed multiplier by source pair-sum uniqueness, as in Lemma 3. \(\square\)

This shows explicitly which ambiguity the extra fourth-order statistic removes. It detects spectral mass on composite shifts, while the fifth tensor already recovers every irreducible shift and its coefficient. The argument does not assert that the remaining formal possibilities occur as smooth systems.

## 7. An even-order alternative when the sign of the probe is immaterial

**Proposition 8.** On the generic class of Theorem 2, for a normalized first positive eigenfunction \(f\), the single equal-gap record \(C_6^f(n)\) determines the geometry and the probe up to overall sign and isometry.

**Proof.** Its exponents are \(2\lambda+a+b+c\), with coefficient at an ordered triple given by

\[
 A_{abc}=\langle P_b M_f r_a,P_b M_f r_c\rangle .
\]

If \(a=0\) or \(c=0\), only \(b=\lambda\) contributes, with \(A_{0,\lambda,c}=w_c\). If \(b=0\) then \(a=c=\lambda\) is required and the coefficient is \(\gamma^2\). The slowest exponent is therefore \(3\lambda\), with coefficient 1. Remove its common outer shift \(2\lambda\) from the full spectrum of exponents. The grouped coefficient at \(2\lambda\) after this shift is \(3\gamma^2\). For every \(a>\lambda\) the grouped coefficient at \(\lambda+a\) is \(2w_a>0\), since Lemma 1 forbids overlap with a sum of three positive eigenvalues. The remaining exponents come from triples of positive indices, with possible cancellations within each unordered triple.

One can recover the positive spectrum successively. Starting with the known first level, exclude the already known terms from zero indices and every sum of three known positive levels, whether or not present. If the next unknown level is \(a\), the least remaining exponent is \(\lambda+a\), because any positive triple involving an unknown level is at least \(2\lambda+a\). This identifies every \(a\) and \(w_a\). Lemma 1 also ensures that distinct unordered triples of positive eigenvalues have distinct sums, since \(d\ge4\).

Choose the sign so that \(\gamma>0\). For \(a,b>\lambda,\ a\ne b\) the coefficient of the unordered triple \(\{\lambda,a,b\}\), taken to be zero if absent, is

\[
 2w_aw_b+4\gamma B_{ab}.
\]

The first term comes from placing \(\lambda\) in the center and the second from the other four permutations using \(M_f r_\lambda=\gamma f^2\). For \(a=b>\lambda\) the coefficient is \(w_a^2+2\gamma B_{aa}\). These formulas determine all remaining entries of the multiplier. The proof of Theorem 2 now applies. \(\square\)

## 8. Two genuine failures at the boundary

### 8.1. Smooth four-dimensional competitors of the same volume

The assumptions on the source cannot all be discarded. The following closed connected manifolds share absolute volume, probe distribution and every correlation through five insertions, at **arbitrary** gaps, but are not isometric. They differ at six insertions even at equal gaps. Both probes are first eigenfunctions.

Take four angles of period \(2\pi\), write \(a=1/8,\ b=a^2/2=1/128\), and prescribe the two constant cometrics

\[
 G_T=\begin{pmatrix}
 1&a&a&0\\ a&1&b&0\\ a&b&1&0\\0&0&0&1
 \end{pmatrix},\qquad
 G_P=\begin{pmatrix}
 1&a&0&0\\ a&1&b&0\\ 0&b&1&a\\0&0&a&1
 \end{pmatrix}.
 \tag{15}
\]

The weighted graph of nonzero off-diagonal entries is a triangle and an isolated vertex in the first case, and a path in the second. Their determinants are respectively \(1-2a^2-b^2+2a^2b\) and \(1-2a^2-b^2+a^4\), equal by the choice of \(b\). Both matrices have eigenvalues at least \(1-2a=3/4\). Thus the whole first positive eigenspace at 1 consists of the eight signed axis characters, since every nonaxis frequency has squared Euclidean length at least two.

An isometry would send each axis character to a unit-modulus Laurent polynomial in the first space. Its product with its conjugate is 1, so it must be a constant phase times one signed axis character. For example, a real linear functional separating the finitely many exponents would give a unique nonzero extreme Fourier difference in the squared norm if there were two or more terms. Orthogonality therefore forces a signed coordinate permutation. It would have to preserve the cometric on the phase forms, which is impossible for the two different graphs in (15).

Choose in both cases

\[
 f=2^{-1/2}\sum_{j=1}^4\cos x_j .
\]

This has unit second moment, and even the whole static distribution is equal by normalized Haar measure. In a stationary \(r\)-point moment, Fourier expansion gives a sum over walks of \(r\) signed unit steps returning to zero. Each step contributes the same positive coefficient \(1/(2\sqrt2)\). If the partial frequency after step \(j\) is \(k_j\), the corresponding heat weight is \(\exp[-\tau\sum_{j=1}^{r-1}n_j k_j^T Gk_j]\). Odd orders have no returning walks. Each walk of length at most four uses at most two axes. The sum over any chosen pair depends only on its off-diagonal entry since the two diagonal entries are 1. The two cometrics have identical multisets of the six pair entries. This proves equality through order five even with unrelated gaps.

For order six take equal gaps \(n\). Again all walks using at most two axes give equal total contributions. A remaining walk uses exactly three axes, each once with each sign. Its first and fifth partial energies are both 1. The second and fourth partial frequencies are either zero or a pair of signed axes. If the third partial frequency is a single signed axis the sum of all five energies is at most \(7+4a=7.5\).

Otherwise the first three steps use the three different axes. The middle frequency then contains all three, and the second and fourth each contain an axis pair. The total energy has diagonal contribution 9. Its off-diagonal contribution is twice a signed sum over the three pairs, counted once per pair at the third step and once more for each of the pairs at the second and fourth steps. Even its smallest possible value is bounded below by \(9-10a>7.5\). In the triangle choose the signed second and fourth pair both to be the same edge of weight \(a\), and make both \(a\) edges negative at the third step by choosing opposite signs across them. The \(b\) edge then has positive sign. Such a walk, for example \(+e_1,-e_2,-e_3,+e_3,+e_2,-e_1\), has total energy

\[
 9-8a+2b .
\]

In the path any three axes contain at most one \(a\) edge and at most one \(b\) edge. The smallest possible energy in this sector is therefore at least \(9-6a-4b\), strictly greater since \(a>3b\). The exhibited triangle coefficient is positive and cannot be canceled by other three-axis terms of the path. This proves different equal-gap sixth sequences, by uniqueness of the finite exponential sums. The example lacks cyclicity and simplicity. It does not settle the one-sided generic-source problem.

### 8.2. A cyclic source with strictly positive reversible dynamics

The next example isolates the reason that compression alone does not supply the sixth-order identity. It is a finite state example with a cyclic source, rather than a counterexample in the class of smooth manifolds.

Use the distinct labels \(x_i=0,1,2,3,4,5,7\) in increasing order, indexed from zero, and the respective masses

\[
 \left(\tfrac6{161},\ \tfrac5{23},\ \tfrac{12}{23},\
       \tfrac{15}{23},\ \tfrac{10}{23},\ \tfrac3{23},\ \tfrac1{161}\right).
\]

Use the odd indices as a three-state source, the even ones as a four-state target. Each list has total probability 1. The mass difference, target minus source, at each \(x_i\) equals \((720/23)\big/\prod_{j\ne i}(x_i-x_j)\). By comparing the coefficient of degree six in Lagrange interpolation, moments agree through degree five and the target sixth moment exceeds the source one by \(720/23\).

Take the scalar probe \(f=(x-65/23)/\sqrt v\) with \(v=720/529\), the common variance. The third centered moment of \(x\) is \(240/12167\), so \(\int f^3\ne0\). On each space orthonormalize \(1,f,f^2,\ldots\) in increasing degree with positive leading coefficients. Denote the rank-one projections by \(P_j\) starting at 0. Define

\[
 H=500(I-P_0)+\sum_{j\ge1}j P_j
\]

up to the available degree. It is the nonnegative Laplacian of a reversible chain with strictly positive rates between every distinct pair. In fact, relative to probability weights the off-diagonal kernel of \(500(I-P_0)\) is \(-500\). The absolute kernel of the remaining sum is at most \(3\sqrt{(w_i^{-1}-1)(w_j^{-1}-1)}\le480\) by completeness and Cauchy–Schwarz. The operator kills constants, proving the rate assertion. Every positive-time transition \(e^{-\tau H}\) is stochastic and strictly positive. The source probe is the simple first mode and its square has a nonzero component on each of its three eigenlines, hence is cyclic.

All correlations up to order five coincide at every choice of nonnegative waiting times. Indeed the space of polynomials of degree at most two has the same inner product, restricted heat, and compressed multiplication by \(f\) because these use moments only through five. Starting from the two ends of any such word, two insertions on each side produce vectors in that common space. Pair them directly or through the one remaining central multiplication, exactly as in (4). But degree three has a nonzero orthogonal remainder on the target, whereas it has none on the source. At equal gaps \(t>0\) in actual time the sixth-order discrepancy, target minus source, is

\[
 e^{-(2\cdot501+2\cdot502+503)t}\frac{720}{23v^3}>0.
\]

Indeed the component of \(f^2\) in degree two is multiplied by \(e^{-502t}\), then multiplication by \(f\) creates the degree-three remainder of \(f^3\) with that same factor. Its squared norm is the difference of sixth moments after normalizing \(x\), since the projection onto degree at most two is identical. The other factors in the display are the outer probe propagation and the middle degree-three heat. Thus even simple spectra, cyclicity of the source, strictly positive transitions at all positive times and a first probe do not eliminate leakage for arbitrary finite Markov systems.

## 9. The fifth-order sequence alone at minimum volume

**Theorem 9.** Use the first-probe hypotheses of Theorem 7 with \(d\ge4\). There is no smaller-dimensional competing smooth realization, and in dimension \(d\) the source minimizes absolute volume. Every competing realization of the same dimension and absolute volume is isometric to the source with the same probe. No fourth or sixth moment is required, and no numerical lower bound on the spectral gap is imposed.

**Proof.** Theorem 7 identifies an isometric embedding \(U\) by \(U r_a=r'_a\) for each source label \(a\). This embedding intertwines the Laplacians and sends \(1,f\) to \(1,g\). The target may have further active levels. In particular \(U^* M_g U=M_f\) has not been granted. Nevertheless dimension and volume minimality follow immediately by counting the embedded spectrum. Assume from now on equality of both dimension and volume, so (9) holds.

**The possible errors in the multiplier matrix are sparse.** Write \(D=U^*M_gU-M_f\) in the orthonormal source basis \(r_a/\sqrt{w_a}\). Its entries involving level 0 or \(\lambda\) vanish by the row identities. Consider \(a,b>\lambda\) and the corresponding sum of shifts

\[
 (a-\lambda)+(b-\lambda).
\]

It cannot equal a sum of three or more positive source shifts. Otherwise

\[
 a+b+(k-2)\lambda=\sum_{i=1}^k c_i,\qquad k\ge3,\quad c_i>\lambda
\]

would contradict Lemma 1 since the left side uses at most three distinct eigenvalues. Nor is there any other decomposition into two source shifts, by the same lemma. Each extra active shift is a sum of at least two source shifts by Theorem 7. Hence at this exponent of the fifth sequence the only possible contaminating term is a **single** extra active shift, paired with the zero shift. Its level would be \(a+b-\lambda\). In the absence of this extra active level the matrix entries must agree. Different unordered pairs \(\{a,b\}\) require distinct extra levels by pair-sum uniqueness.

Consequently a window \(\Pi_X(T')D\Pi_X(T')\) has at most \(2\,{\rm rank}(Q\Pi_Y(2T'))\) nonzero matrix entries, counting both orders. Here \(Q=I-UU^*\) now includes the possible extra active levels in addition to completely invisible modes. In particular the rectangular defect

\[
 R=M_gU-UM_f=QM_gU+UD
\]

satisfies

\[
 {\rm rank}\big(\Pi_Y(3T) R\Pi_X(2T)\big)
 \le {\rm rank}(Q\Pi_Y(3T))+2\,{\rm rank}(Q\Pi_Y(6T))
 =o(N_X(T)).
 \tag{16}
\]

**Trace comparison with the rectangular defect.** In the proof of Lemma 6 the telescoping terms are now \(D_Y R D_X\Pi_X(T)\). Inserting \(\Pi_Y(3T)\) and \(\Pi_X(2T)\) on the two sides of \(R\) gives a term of rank \(o(N_X(T))\) by (16). Two discarded terms remain. First

\[
 D_Y(I-\Pi_Y(3T))R D_X\Pi_X(T)
\]

decays in norm faster than any power of \(T\) by exactly the separated-window estimate (12), applied to \(M_g U D_X\) and to \(U M_fD_X\). The latter uses the source differential operator \(M_f D_X\) inside \(U\). The other discarded term is

\[
 D_Y\Pi_Y(3T)R(I-\Pi_X(2T))D_X\Pi_X(T).
\]

Here the factor \(D_Y\Pi_Y(3T)\) grows at most as \(O(T^{p/2})\), \(R\) is bounded, and the separated source windows around \(D_X\) give arbitrary power decay by the same commutator proof with \(U=I\). This proves the estimate for the complete bounded polynomial word exactly as in Lemma 6. The local Weyl comparison and Section 5.3 now give the isometry. \(\square\)

This separates two uses of rank. The residual cometric information is recovered from joint laws of finitely many differential expressions. The missing spectrum is controlled by its asymptotic counting density. No smallness of the individual matrix coefficients at resonant labels was assumed.

## 10. Why a fixed finite transition cannot give the generic fifth sequence

In Theorem 2 the nonzero rates in (2) are infinite in number, already by the entries \(s_{\lambda a}\). The same holds for the nonzero rates in Proposition 8. A sequence

\[
 c_n=\sum_{j\ge1} c_j^*\,u_j^n,\qquad
 1\ge u_1>u_2>\cdots>0,\qquad
 \sum_j |c_j^*|u_j<\infty ,
\]

with all \(c_j^*\ne0\) cannot satisfy a nonzero constant-coefficient linear recurrence, even if required only for all sufficiently large \(n\). Applying a recurrence polynomial \(p\) in the forward shift gives the same series with coefficients \(c_j^* p(u_j)\). Successive leading-exponent comparison would give infinitely many polynomial roots. By contrast an \(N\)-state transition \(P\), even arbitrary real and nondiagonalizable, produces its equal-gap \(r\)-point sequence as a linear functional of \((P^{\otimes(r-1)})^n\). Cayley–Hamilton gives a recurrence of order at most \(N^{r-1}\). This rules out an exact finite-state match for the full integer schedule.

There is also a finite rank test. Fix \(D\ge1\). The determinant of \((c_{n+i+j})_{i,j=0}^D\) is nonzero for every sufficiently large starting index \(n\). By Cauchy–Binet its leading term is

\[
 \left(\prod_{j=1}^{D+1} c_j^*u_j^n\right)
 \prod_{1\le i<j\le D+1}(u_i-u_j)^2 .
\]

Indeed each further subset of \(D+1\) indices has an exponentially smaller product of rates, uniformly bounded in ratio by \(u_{D+2}/u_{D+1}<1\) before taking powers. The sum of absolute determinant terms at \(n=1\) converges by the displayed summability and bounded Vandermonde factors. This proves the leading-term claim regardless of signs. Any finite linear realization of those \(2D+1\) consecutive observations must have \(N^{r-1}\ge D+1\). The starting index in this statement depends on the unknown spectrum and coefficients. The test is exact and may be very ill-conditioned.

## Checks and boundaries

The [exact arithmetic checks](curved_scalar_checks.py) enumerate the ordered partial energies of every returning signed-axis walk through length six in (15). They verify equality of the entire ordered spectra through length five. At length six, the energy \(513/64\) has multiplicity 32 on the triangle and zero on the path among 5,120 returning walks. The script also verifies the two discrete probability laws, their matching moments, degree-three remainder norm and strict jump-rate signs with fractions. The genericity, trace and geometry proofs are analytic. No priority claim is made.

The unrestricted one-sided five-insertion question at **larger** volume or dimension remains open here. The proofs neither force every such competitor to be a submersion nor produce a smooth counterexample with a generic source. Theorem 4 establishes exactly that submersion conclusion with one extra averaged sixth statistic. Fourth-order equal-gap data alone recover the cyclic spectral measure in Lemma 3 but do not supply the multiplier matrix by this argument.
