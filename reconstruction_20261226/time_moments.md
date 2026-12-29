# Repeated observations at one fixed positive time step

## 1. Which structure is being compared?

Fix a smooth closed connected Riemannian manifold \(Y\) of positive dimension, normalized volume \(\mu\), positive Laplacian \(\Delta\), and a time step \(\tau>0\). Write \(K=e^{-\tau\Delta}\). Let \(V\) be the entire real spectral subspace through \(\Lambda>0\), including 1. Complexification is harmless when conjugation is included. The spectral threshold for the transition is \(\beta=e^{-\tau\Lambda}\). Everything below concerns this fixed space and fixed step. All examples in the main text can be taken in dimension four.

A finite model consists of positive masses \(w_x\) summing to one and a stochastic matrix \(P\) reversible for these masses. For existence we can take all entries strictly positive and the operator positive semidefinite. The observed space is its whole spectral subspace for multipliers at least \(\beta\). Equivalence asks for a unital real linear bijection onto this space preserving a stated class of tensors, with the actual band action intertwined. No correspondence of points is supplied in the comparison. Coordinate-free identification from given matrices is discussed separately below. A finite model may be given one fixed positive minimum distance \(a\). These first results put no locality or prescribed rate law on the matrix. The companion [bounded-degree theorem](bounded_degree.md) treats a local geometric construction.

For real \(f_i\in V\) the observed stationary tensor is
\[
 C(f_1,\ldots,f_j;n_1,\ldots,n_{j-1})
 =\int f_1 K^{n_1}( f_2 \cdots K^{n_{j-1}}f_j)\,d\mu ,
 \qquad n_i\in\mathbb N_0 .
\]
The inner expression is nested from the right, with pointwise multiplication at each insertion. On the finite side use \(P,w\). Zero gaps include the earlier joint moments. Positive gaps probe the excursions of products outside the band even when the band itself is invariant. Matching these tensors does not assume that all intermediate functions are also declared macroscopic. Throughout, length counts the number of insertions, not the elapsed time.

Two standard analytic inputs will be used. The heat kernel on a closed connected smooth manifold is smooth and strictly positive at each positive time by parabolic regularity and the strong maximum principle. On the compact square its minimum is positive. The eigenfunction expansion converges absolutely and uniformly at each such time. See [Baudoin, Lecture 12, spectral expansion theorem](https://fabricebaudoin.blog/2013/08/28/lecture-12-the-heat-semigroup-on-a-compact-riemannian-manifold/). For positive cubature on finitely many functions compare [Bayer and Teichmann, Corollary 2](https://arxiv.org/pdf/math/0502473#page=3). The elementary compact case is proved below. We use these facts for an exact finite construction, without a space or time limit in the comparison.

## 2. Exact positive interpolation at a finite list of functions

**Lemma A.** For any finite-dimensional space \(F\subset C^\infty(Y,\mathbb R)\), there exists a finite-rank self-adjoint integral operator \(L\) with smooth strictly positive kernel, \(0\le L\le K\) in quadratic-form order, \(L1=1\), and
\[
                    L f=K f\quad(f\in F+V).
\]
The whole spectral subspace of \(L\) for multipliers \(\ge\beta\) is exactly \(V\).

**Proof.** Put \(S=e^{-\tau\Delta/2}\), with row \(s_x=S(x,\cdot)\in L^2\). Choose a finite spectral space \(E_0\supseteq V\) large enough that
\[
 \sup_{x\in Y}\|(I-\Pi_{E_0})s_x\|_2^2<\min_{x,y}K(x,y).
\]
Such a space exists by the diagonal heat expansion. Equivalently, the family \(x\mapsto s_x\) is norm continuous on a compact set and has a finite net, whose span could be included instead. Fix a single such space. Define
\[
 E=E_0+S F,\qquad L=S\Pi_E S .
\]
In particular \(\dim E\le\dim E_0+\dim F\). We have \(K-L=S(I-\Pi_E)S\ge0\). Its kernel is the inner product of \((I-\Pi_E)s_x,(I-\Pi_E)s_y\) and therefore has absolute value strictly smaller than the minimum of \(K\). This proves strict entrywise positivity. The kernel is smooth by its finite separated expansion. For each prescribed \(f\), \(Sf\in E\), giving exact equality. On the orthogonal complement of \(V\), \(K\) has operator norm strictly less than \(\beta\) by the full cutoff and compactness. The same is true of \(L\) by the operator inequality and invariance. \(\square\)

**Lemma B.** Let \(U\) contain \(1,V,\operatorname{ran} L\), together with finitely many more smooth test functions. There exist distinct sites \(x_i\in Y\) and positive masses \(w_i\) such that evaluation \(J\) is an isometry on \(U\). One can include any additional finite list of continuous moment constraints given by their \(\mu\)-integrals. With these nodes set
\[
                        P_{ij}=w_j L(x_i,x_j).
\]
Then \(P\) is strictly positive, stochastic, reversible and positive semidefinite. On \(U\) it satisfies \(P J f=J Lf\), and its entire nonzero spectrum with multiplicities is that of \(L\). In particular its full retained band is \(JV\).

**Proof.** Take every pair product of basis members of \(U\), the additional functions and 1. Their vector of integrals lies in the compact convex hull of the evaluation vectors. By Carathéodory in the affine hyperplane with unit coordinate one may use at most the dimension of their real span in sites. Merge repetitions and discard zero masses. Products make \(J\) isometric. In an orthonormal eigenbasis of the finite range the kernel is \(\sum_\ell \eta_\ell h_\ell(x)h_\ell(y)\), with \(\eta_\ell>0\). The evaluated vectors \(Jh_\ell\) are still orthonormal in \(L^2(w)\). This proves the spectral and intertwining assertions. The constant is fixed and detailed balance is immediate. \(\square\)

These lemmas solve an existence problem. The proof selects a cubature using the continuum. It does not show that an unspecified finite graph with independent edge rules realizes that continuum, or that it is uniquely recoverable. For independent graph constructions see the companion results and the December 16 examples.

## 3. Bounded length and bounded waiting times

**Theorem A.** Every finite list of word lengths and waiting-time patterns admits a single finite model matching the corresponding tensors for **all** arguments in \(V\). The model also matches the complete low spectrum and the exact band action. One can simultaneously add any fixed finite collection of static moments on \(V\).

**Proof.** Include 0 in a finite gap alphabet \(\mathcal N\) and let the maximum length be \(m\). Compute all indicated words on a basis of \(V\), traversing from right to left. Collect every intermediate smooth input to a heat step \(K\), including its intermediate powers whenever the gap is \(n>1\), and every result of insertion or heat propagation. There are finitely many. Use their span for \(F\) in Lemma A, and include all of \(F\) in \(U\) of Lemma B. Every product is evaluated pointwise correctly and every propagation step agrees because \(L=K\) on the required inputs. Integrals of the final results agree by pairing with 1. By multilinearity this verifies all arguments in \(V\), including arbitrary linear combinations. Add static products to the extra cubature list as desired. \(\square\)

Here is a size bound which uses the split at the middle of a word. For \(m=2r\) or \(2r+1\), \(r\ge1\), put \(b=\dim V\), let the allowed gaps be integers between 0 and \(D\), and set
\[
 R_0=\mathbb R1,\qquad
 R_j=\operatorname{span}\{K^n(fu):0\le n\le D,\ f\in V,\ u\in R_{j-1}\}.
\]
Write \(h=\dim R_r\), so \(h\le [b(D+1)]^r\). The spaces are nested by padding with 1 and \(n=0\). Take \(F=R_r\), \(E_0\) as in Lemma A with dimension \(h_0\), \(U=R_r+\operatorname{ran}L\), of dimension at most \(s=2h+h_0\). Exactness through length \(2r\) follows by splitting into two halves and taking their inner product after assigning the central gap to one half, using reversibility. For length \(2r+1\) pair two propagated halves with the central factor inserted. Include the products \(v u_1u_2,\ v\in V,\ u_i\in R_r\) in the cubature for odd length. Thus respective upper bounds on the number of sites are
\[
 s(s+1)/2,\qquad s(s+1)/2+b h(h+1)/2.
\]
For bounded gaps a lower bound is the dimension of the space defined as \(R_r\) with final propagation omitted, since the Gram tensors of those unpropagated halves have legal gaps after gluing. A bound valid with propagation is \(\dim R_r\) computed with outermost gap at most \(\lfloor D/2\rfloor\) and inner gaps at most \(D\). Indeed the two outer gaps add when gluing. We have used exact finite lists, rather than truncating an infinite moment identity.

## 4. Arbitrarily long waits at bounded insertion count

Let \(\mathcal R_0=\mathbb R1\) and
\[
 \mathcal R_j=\operatorname{span}\{K^n(fu): n\in\mathbb N_0,\ f\in V,\ u\in\mathcal R_{j-1}\}.
\]
These are algebraic spans of half words. For a scalar \(h\), its heat translates span a finite-dimensional space exactly when \(h\) has nonzero projection on finitely many distinct Laplace eigenspaces. Indeed a linear relation gives a nonzero polynomial annihilating every visible multiplier, and conversely Lagrange polynomials isolate each nonzero spectral projection.

**Theorem B.** For \(m=2r\) or \(2r+1\) with \(r\ge1\), the following are equivalent.

1. A finite reversible model reproduces all stationary tensors of length at most \(m\), with arbitrary nonnegative integer gaps and arguments in \(V\), preserving the whole band and the restricted transition.
2. \(\dim\mathcal R_r<\infty\).
3. Each stage through \(r\) is finite and each product \(fu\) for \(f\) and \(u\) ranging over bases of \(V\) and the preceding stage has finite Laplace spectral support.

Every finite realization in 1 needs at least \(\dim\mathcal R_r\) sites. The bounds from Section 3 apply with \(h=\dim\mathcal R_r\) when this is finite.

**Proof.** Inner products of any two propagated halves of lengths at most \(r\) are correlations of length at most \(2r\). Reverse one half and add the two outer gaps, using self-adjointness and the real multiplication operators. Thus the full Gram matrix of an arbitrary finite selection of such halves agrees on the two sides. A model with \(N\) sites bounds all these ranks by \(N\). This gives 2 and the lower bound. Even without reversibility on the discrete side, the same rank obstruction follows by factoring the entries across the central junction as row times column in dimension \(N\).

The spectral polynomial observation gives \(2\Leftrightarrow3\) by induction and nestedness. For sufficiency take \(F=\mathcal R_r\). For each word half, every individual heat step and each result of a multiplication is in \(F\) up to that length. Lemmas A and B therefore transport the whole half-word family, no matter how large its gaps. Pair halves as in Section 3. In the odd case the extra trilinear forms with one central factor suffice. This proves 1. \(\square\)

**Intrinsic content.** The ranks need no point identification. Form the matrix with rows and columns indexed by formal half words on an abstract real observation space. Each entry is the observed joined word. Quotienting by its nullspace recovers \(\mathcal R_r\) with its inner product, and shifting the final gap by one recovers \(K\) there. When the shift is known on the continuum, the same formula defines it on the quotient since any zero combination remains zero under \(K\). On a finite-dimensional quotient it is directly computable from inner products with a basis. Inserting one factor recovers multiplication from \(\mathcal R_{r-1}\) to \(\mathcal R_r\). Length \(2r+1\) further recovers the compression of multiplication by a member of \(V\) to all of \(\mathcal R_r\). The two parities therefore have the same finiteness test but carry different information. This is a Gram-matrix argument for this specific reversible problem, without any general inference that finite rank alone provides a positive hidden-state realization for arbitrary word data.

**Four-factor consequence.** Through three insertions every smooth compact example passes. For four or five insertions the exact condition is that every product of two observed eigenfunctions has finite spectral support. In this case \(\mathcal R_2\) can already be recovered from the matrix sequence
\[
  C_{ij,kl}(n)=\langle f_i f_j,K^n(f_k f_l)\rangle .
\]
The infinite block matrix with blocks \(C(p+q)\) is the Gram matrix of the \(K^p(f_i f_j)\). Requiring strictly positive gaps also gives the infinite-rank obstruction for a pair product if the two insertions on each side are eigenfunctions: fixed unit gaps inside each pair only multiply by known nonzero scalar factors. Shifting the central gap by one preserves the rank of every single-product Hankel matrix, since the weights at positive heat multipliers remain positive.

**No uniformly finite model for all insertion counts.** For a nonconstant continuous real \(f\in V\), all powers of \(f\) are linearly independent on a connected continuum with full-support measure, since its range is a nondegenerate interval. Since zero gaps are allowed, \(\mathcal R_r\) contains \(1,f,\ldots,f^r\). A fixed finite model cannot realize unbounded insertion counts. For a compact homogeneous space and the Casimir operator in [Geller and Pesenson, Theorem 6.1](https://arxiv.org/pdf/1002.3841#page=15), the product of any two spectral polynomials is a spectral polynomial. Then every fixed \(r\) has a finite model. Such a statement does not give one common finite model for all \(r\). On tori or round spheres the finite-support assertion follows directly by multiplying characters or polynomial restrictions.

## 5. A curved four-torus with only two retained modes

**Proposition C.** Take a torus with four angles \(x,y,z,w\) of period \(2\pi\). Fix \(0<c\le1/4\), \(0<\epsilon\le1/2\), set \(A=1+c\sin^2 x\), and use the metric
\[
 g=A^{-1}dx^2+\epsilon^2 A^{-2}dy^2+\epsilon^2(dz^2+dw^2).
\]
The complete cutoff through eigenvalue 1 is \(V=\operatorname{span}\{1,\cos x\}\). Every fixed finite list of moments and waits has a finite positive realization. Exact four-factor agreement for all integer waits is impossible for any finite transition matrix. Already the waits from 0 through \(2D\) in one four-factor tensor require at least \(D+1\) sites, for every fixed nonnegative integer \(D\).

**Proof.** The \(x,y\) component in arclength \(ds=A^{-1/2}dx\) is \(ds^2+b(s)^2dy^2\), \(b=\epsilon/A\), with Gaussian curvature \(-b''/b\). The warping is periodic and nonconstant, so curvature is nonzero somewhere. The normalized volume has \(x\)-density proportional to \(\rho=A^{-3/2}\). The positive Laplacian acting on \(x\)-functions is
\[
 H=-A\partial_x^2+\tfrac12 A'\partial_x,\qquad
 H\cos x=\cos x,\qquad H\sin x=(1+c)\sin x .
\]
Transverse nonconstant Fourier sectors have energy at least \(\epsilon^{-2}\ge4\). On the \(x\)-circle the Rayleigh quotient is \(\int A^{-1/2}|f'|^2/\int A^{-3/2}|f|^2\), bounded below by \((1+c)^{-1/2}\) times the flat quotient. By the variational eigenvalue characterization the fourth eigenvalue counting zero and multiplicities is at least \(4/\sqrt{1+c}>1+c\). Thus all the asserted lowest modes and the gap are exact.

Put \(t=\cos x\). Direct substitution gives
\[
 H F(t)=t F'(t)-(1-t^2)[1+c(1-t^2)]F''(t).
\]
For a polynomial of degree \(k\ge2\) with leading coefficient \(a_k\), the new degree is exactly \(k+2\) with leading coefficient \(-c k(k-1)a_k\). Consequently \(H^j(t^2)\) have strictly increasing degrees and are linearly independent. A finite spectral expansion for \(t^2\) would contradict this. All its heat multipliers are positive and infinitely many are distinct.

For \(m_n=\langle t^2,K^n t^2\rangle\), the Hankel matrix \((m_{i+j})_{i,j=0}^D\) is positive definite: its quadratic form is the sum of \(\|P_\lambda t^2\|^2 |p(e^{-\tau\lambda})|^2\) for a polynomial \(p\) of degree at most \(D\). No nonzero such polynomial can vanish on all visible multipliers. Any \(N\)-state linear transition gives rank at most \(N\) by factoring through the state at the intervening time. This proves the lower bound. The same proof works for gaps 1 through \(2D+1\) or any common positive shift. Both outer gaps may be required to be positive by the eigenfunction calculation in Section 4. For example with equal unit outer gaps the measured tensor is \(e^{-2\tau}m_n\) for this unnormalized \(t\). \(\square\)

**Control at \(c=0\).** In the flat case the complete cutoff 1 also includes \(\sin x\). All products now have finite spectral support. For the same single probe \(t\), the correlation is \(1/4+e^{-4n\tau}/8\), so the rank is exactly two when \(D\ge1\). The proof for \(c>0\) uses no perturbative limit.

**A countably infinite discrete strengthening.** Even if the microscopic number of sites is allowed to be countably infinite, all words of unbounded insertion count containing zero gaps cannot match the continuum distribution of \(t\) in Proposition C. Boundedness of \(t\) constrains any real discrete representative \(t_X\) with equal even moments to \([-1,1]\) almost surely: any positive mass where \(|t_X|>1+\delta\) violates the bound at a finite even power. Equality of all moments then identifies the two probability laws by polynomial density. The pushforward of the smooth volume by \(\cos x\) has no atoms, whereas a countable probability distribution is atomic. This argument concerns simultaneous unbounded orders. It gives no countable obstruction at fixed order four.

## 6. What happens for generic metrics?

A recent preprint, [Fürst, Hekkelman and Leimbach, Main Theorem (2)](https://arxiv.org/pdf/2610.40859#page=2), states that on a fixed closed connected smooth manifold of dimension at least two, for a residual set of smooth Riemannian metrics the monomials in the nonconstant Laplace eigenfunctions are linearly independent, with the constant included. The following deductions use that result as an external input. Proposition C is independent of it.

- For any nonconstant basis eigenfunction \(f\), \(f^2\) cannot be a finite linear combination of eigenfunctions. Thus every nonconstant complete spectral band fails the four-factor arbitrary-wait test on those metrics.
- The quadratic evaluation space from the December 16 recognition argument for a finite complete band \(1,f_1,\ldots,f_b\) is then the entire affine space \(\mathbb R^b\). Indeed none of the degree-at-most-two monomials except repeats can satisfy an identity. The same failure persists using polynomial identities of **any fixed finite degree**. The actual moment values retain information beyond those identities. This conclusion alone does not prove a metric nonuniqueness theorem.
- Static moments through degree \(2r\) still imply a strong cardinality bound. The Gram matrix of degree-at-most-\(r\) products has rank \(\binom{b+r}{r}\), giving this many necessary sites. Positive cubature gives \(\binom{b+2r}{2r}\) as an upper bound for static moments alone. The large algebraic rank can be unrelated to the four-dimensional source.

There is also a distinction between finite support one product at a time and a uniform bound over an entire eigenbasis. [Greilhuber and Speciel, Theorem 2.2](https://arxiv.org/pdf/2611.03619#page=5) proves that the existence of an orthonormal eigenbasis with a uniform bound on the number of distinct visible eigenspaces in every pair product characterizes flatness. Equivalently one can take uniformly bounded ranks of the single-product correlation matrices above, using conjugate products as appropriate for a complex basis. The theorem is global over the eigenbasis. A single finite band cannot be used to draw this conclusion. The quantitative use of external preprints is conditional on their results. No claim of independent verification of their full proofs is made.
