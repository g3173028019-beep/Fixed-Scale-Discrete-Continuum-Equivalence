# Every closed flat manifold at a prescribed positive step

26 December 2026. Extension of [TA](dimension_bands_anytime.md) to general torus convolution and finite flat quotients. The extra coordinate blocks used to lift a finite group action are auxiliary. Directions orthogonal to the pullback subspace are erased in one step on the auxiliary torus. Only the geometry of the actual finite-propagation graph is used for locality.

## 1. The result

**Theorem TF.** Let \(Y\) be a closed connected flat Riemannian manifold of any positive dimension. Fix any finite Laplace cutoff \(\Lambda\), any prescribed \(\tau>0\), and a microscopic edge length \(a>0\). There is a countably infinite connected graph of uniformly bounded degree with a reversible positive semidefinite stochastic transition of uniformly bounded jump radius, such that:

* The **complete** spectral space of the transition at multipliers at least \(e^{-\tau\Lambda}\) agrees by a unital real isometry with the full continuum heat band. The restricted operators intertwine.
* All stationary tensors on that band, at arbitrary lengths and arbitrary strictly positive integer waits, agree exactly. The same holds simultaneously for every smaller complete cutoff.
* The transition has infinite nullity and is noncompact. The graph realization can use one common set of observed functions and commuting transitions for a specified compact interval of strictly positive times, including all mixed words. This last assertion does not impose the semigroup law on the unobserved sector.

The graph is constructed for this comparison. The proof does not assume a pre-existing dictionary for a given microscopic graph. It also does not claim determination of the manifold by every low cutoff. All constants in the degree and propagation bounds may depend on the geometry, cutoff and specified time interval. The graph generally has exponential growth, and its fixed length \(a\) is unrelated to the distance between values of the observed functions.

## 2. General convolution step on a torus

On \(\mathbb T^D=(\mathbb R/2\pi\mathbb Z)^D\), use Haar probability. Let a continuous convolution density \(k\) have positive minimum \(c_*>0\), real nonnegative Fourier coefficients \(b_v=b_{-v}\) summable on \(\mathbb Z^D\), and \(b_0=1\). Write \(K\chi_v=b_v\chi_v\). Fix \(\beta>0\) and choose \(L\ge1\) with all frequencies having \(b_v\ge\beta\) inside \([-L,L]^D\). We allow zero multipliers elsewhere. The constant is the unique eigenvector at one by strict positivity of the density.

Use one copy of the cluster space of TA for every coordinate, with common parameters. Refer to TA for \(D_{\rm tree}\) (there called \(D\)), the conditional measure and labels \(A_n\), profiles \(\alpha(n)\), matrices \(B,W_n\) and constant \(\theta\). Set \(W_0=B,\ \alpha(0)=1,\ A_0=1\). Choose \(N\ge2\) with \(\theta^N<\beta\), take \(B=D_{\rm tree}^N\), and keep \(C_N=10(1+d)d^{-1}2^{N-1}\) with \(d=1/256\) as in TA. For \(v\in\mathbb Z^D\) take the products
\[
   A_v=\prod_i A_{v_i},\qquad
   \alpha_v=\prod_i\alpha(|v_i|),\qquad
   W_v=\bigotimes_i W_{|v_i|}.
\]
The context distinguishes a scalar label from a multi-index label.

In place of the time estimates in TA (2), choose \(H\ge2L\) and \(0<\epsilon\le1/8\) with
\[
   \left(1+4^D C_N^D\right)\sum_{\|v\|_\infty>H} b_v<c_*/4,
   \qquad
   6D\,2^{2D-1}\epsilon\sum_v b_v<c_*/4 .
 \tag{1}
\]
Use the same choices of \(c,\kappa,T\) in TA from this \(\epsilon,L\). No change to the conditional moments or transfer identities is required. A finite selection is possible by absolute summability. For Gaussian coefficients \(b_n=e^{-\tau n^\top A n}\) one can bound \(n^\top A n\ge c_A|n|^2\) and use a product of convergent one-dimensional Gaussian sums. The skew metric introduces no requirement of coordinate independence.

Define \(U\chi_v=\alpha_v A_v\). For \(F_v=\mathbb E(\overline{A_v} F\mid\text{cluster tuple})\) put
\[
                    PF=\sum_{v\in\mathbb Z^D} b_v A_v W_v F_v .
 \tag{2}
\]
Conditional orthogonality gives precisely the same isometry argument as in TA. The coefficient matrices are self-adjoint positive semidefinite contractions multiplied by \(b_v\). Conjugate symmetry makes the kernel real. The zero channel \(B^{\otimes D}\) fixes 1. This differs from a product walk when the spectral weights are not coordinate products.

**Entrywise positivity.** Divide a matrix entry by its conditional destination mass and the positive entry of \(B^{\otimes D}\), if the latter is nonzero. If it is zero, every contributing entry vanishes by (5) of TA. For the low cube \(\|v\|_\infty\le H\) one has \(W_v=B^{\otimes D}\). Each product \(A_v(x)\overline{A_v(y)}\) differs from the corresponding character at the difference of the two conditional phases by at most \(6D\,2^{2D-1}\epsilon\), by telescoping \(2D\) bounded factors. Thus the low cube contributes within \(c_*/4\) of the truncated density. All remaining labels contribute at most \(4^D C_N^D\) times the coefficient tail, by the entrywise bounds on \(W_n\) and the amplitude bounds. Together with the omitted ordinary series this error is below \(c_*/4\). The full quotient is therefore greater than \(c_*/2\). In particular the stochastic support is exactly the support of the mean motion in the cluster coordinates, with all conditional pairs allowed.

**Intertwining.** In each coefficient space \(W_v\alpha_v=\alpha_v\), so \(PU=UK\). For \(\|p\|_\infty\le L\), multiplying \(U\chi_v\) by \(U\chi_p\) can contribute only to \(v+p\) after projection onto the active labels. In each coordinate the conditional coefficient in (7) of TA and the profile identity (6) cancel each other, including the cases of a zero input, shift or output. Their product leaves precisely the profile \(\alpha_{v+p}\) after \(W_{v+p}\) and hence
\[
                       P M_{U\chi_p}U=UKM_{\chi_p}.
 \tag{3}
\]
This proof does not divide by an eigenvalue and works also at a zero multiplier. For \(\|v\|_\infty\le H\) the complementary norm inside that channel is at most \(b_v\theta^N<\beta\). Outside this cube all channel norms are below \(\beta\), uniformly because of summability and the choice of \(L\). Consequently the entire cutoff is the designated one with the correct multiplicities. Equations (2)–(3) prove the stationary word statements as in TA.

The graph is the Cartesian product of \(D\) copies of the elementary graph of TA. It has degree at most \(D(8N_*-1)\) and the step travels at most \(DN a\). One may enlarge \(T\) and the cyclic order \(Q\) in TA as needed below, replacing \(N_*\) by the actual finite count. For a compact family of kernels with common positive minimum, common summable tail bound and common finite frequency box for all required cutoffs, the same choices work simultaneously, using the least positive threshold for the complement of the low cube. The rate arrays alone change in (2), so the transitions commute. In particular this applies to all heat times in a compact interval of positive times.

## 3. Flat manifolds and a permutation lift

By [Bieberbach's theorem, Theorem 8.1.7 in Goldman, *Geometric Structures on Manifolds*](https://www.terpconnect.umd.edu/~wmg/gstom.pdf#page=196), \(Y\) is a quotient of a flat torus by a finite free isometry group \(G\). Indeed the full lattice of translations is normal of finite index. Write the torus as \(\mathbb T^n\) in lattice coordinates, with positive definite cometric \(A\). The group acts by
\[
                   x\longmapsto M_g x+t_g,\qquad
            M_g\in{\rm GL}(n,\mathbb Z),\quad M_g A M_g^\top=A .
\]
Let \(s=|G|\). After a common change of origin the translations satisfy \(s t_g=0\) in the torus. To see this take \(u\) with \(s u=\sum_h t_h\), possible by surjectivity of multiplication by \(s\). Summing \(t_{gh}=t_g+M_g t_h\) over \(h\) shows \(s(t_g+M_g u-u)=0\), giving the claim in the new coordinates.

The matrices \(M_g\) need not be signed permutations in the given integral lattice. To represent the actions without this restriction use \(D=ns\) and define
\[
     \pi:(\mathbb T^n)^G\longrightarrow\mathbb T^n,\qquad
     \pi(x)=\sum_{h\in G}M_h x_h,\qquad
     (L_g x)_h=x_{g^{-1}h}.
\]
Then \(\pi L_g=M_g\pi\). The identity block makes \(\pi\) onto, also on \(s\)-torsion. Its pushforward of Haar probability is Haar probability. The pullback on frequencies is
\[
                \iota v=(M_h^\top v)_{h\in G}.
\]
An affine lift is furnished by the **finite group**
\[
        \widetilde G=\{(g,b):b\in\mathbb T^D,\ s b=0,\ \pi b=t_g\},
                 \qquad x\mapsto L_g x+b .
\]
It is closed under composition by the cocycle identity. Every \(g\) has a lift by using the identity block, and \(\pi\) intertwines the respective actions. Including all these lifts avoids assuming a choice of representatives compatible with the group multiplication.

Let \(k_\tau\) be the ordinary torus heat density on \(\mathbb T^n\) and use the convolution density \(k_\tau(\pi x)\) on \(\mathbb T^D\). The latter has the same positive minimum and its only nonzero coefficients are
\[
                     b_{\iota v}=\exp(-\tau v^\top A v).
 \tag{4}
\]
Indeed substitute the absolutely convergent Fourier series of the base heat density. Its strict positivity also follows directly by periodizing the centered Gaussian with covariance \(2\tau A\). Thus Section 2 applies with \(\beta=e^{-\tau\Lambda}\), choosing \(L\) large enough for all the labels \(\iota v\) with \(v^\top A v\le\Lambda\). If desired a concrete tail bound follows from \(\|\iota v\|_\infty\le C\|v\|_\infty\), \(C=\max_h\|M_h^\top\|_\infty\), and the preceding Gaussian estimate. The auxiliary operator is heat on the pulled-back space and zero on its orthogonal complement. It is used as an exact intermediate kernel. It is not asserted to be a full-dimensional heat operator on the enlarged torus.

## 4. Equivariance and the quotient graph

In the TA construction take \(T\) divisible by \(s\), and take the cyclic order \(Q\) to be any multiple of \(s\) strictly exceeding \(2K_*+2L\). The integer relabellings \(\ell(n)\) of TA then satisfy \(\ell(n)\equiv n\bmod s\) everywhere, because their changes are multiples of \(T\). A translation by \(b\in\mathbb T^D[s]\) acts on the conditional cyclic phase in coordinate \(j\) by \(z_j\mapsto e^{ib_j}z_j\), leaving all other conditional choices and all cluster coordinates fixed. These permutations preserve the uniform conditional measures, and every active label gains exactly its ordinary character phase \(e^{iv\cdot b}\). Coordinate permutations act by permutation of the entire factors. Thus \(U\) intertwines every element of \(\widetilde G\) as a pullback of functions. Each such element preserves the elementary graph and the site masses.

The microscopic transition (2) is invariant under these permutations. Translations cancel between a channel's input and output, and \(L_g\) permutes the coordinate factors of both \(W_v\) and the labels. The coefficients (4) are unchanged because \(\pi L_g=M_g\pi\) and \(M_g A M_g^\top=A\). The complement of \(\iota\mathbb Z^n\) is invariant as well.

Use the graph of orbits under this finite group, retaining an edge if some representatives were adjacent. Give edges length \(a\). An orbit has only finitely many members, so the vertex set is countably infinite. Every neighboring orbit has a representative adjacent to a fixed representative of the starting orbit by the group action. The degree cannot increase, and projected paths prove the propagation bound. Taking the sum of outgoing probabilities to each destination orbit gives the same result at every representative of the initial orbit. Orbit masses give detailed balance by summing over the two orbits. Equivalently this is the restriction of \(P\) to the invariant Hilbert space, with its usual pointwise multiplication.

In the auxiliary continuum every positive spectral vector is a pullback under \(\pi\), and the \(\widetilde G\)-invariant such vectors are precisely the pullbacks of \(G\)-invariant torus functions. Those are exactly the functions on \(Y\) with the same spectral action because the base torus is its finite Riemannian cover. On the discrete side the entire low spectral space is the image by \(U\) of the auxiliary low band, so taking invariants leaves precisely the required low band on \(Y\). Multiplication and the step preserve invariant functions. Therefore (3) descends to the required band, at every integer waiting time and all lengths. The same reasoning holds with a common construction at several times.

**Noncompactness and nullity on the quotient.** To see an infinite-multiplicity positive eigenvalue even after taking invariants, choose an integral \(v\) with every component of every \(M_h^\top v\) nonzero, then multiply it by a sufficiently large multiple of \(s\). This avoids only finitely many proper hyperplanes. All coordinates of \(k=\iota v\) are now high enough for their \(W_{|k_i|}\) to be the single-type or vertical-pair projections of TA. Each has infinitely many disjoint nonnegative coefficient eigenvectors at eigenvalue one, supported on the appropriate types at a fixed word. Take tensor products with the **same** word in every factor, multiply by \(A_k\) and average over \(\widetilde G\). The translates by \(b\) have phase one since \(k\) is divisible by \(s\). The remaining terms permute the characters. Different channels are orthogonal and within a fixed channel the coefficient vectors are nonnegative, so the average is nonzero. The resulting invariant eigenvectors have multiplier \(b_k>0\) and are orthogonal for different common words. For nullity, the real part of the auxiliary fourth-root variable \(Z\) of TA has conditional mean zero and is orthogonal to every nonzero label by independence of \(z\). Sum these real parts over the coordinate factors, restricting to clusters with the same prescribed word and type in all factors. This function is invariant and annihilated by (2). Varying the word gives infinitely many orthogonal examples. This completes the proof of TF. \(\square\)

No group action on the original coefficient tree had to implement a general integral linear transformation. The finite permutation lift is precisely what makes the quotient preserve the bounded geometry of the elementary graph. The construction concerns finite cutoffs, one unsplit band factor per instant and strictly positive waits. It does not identify the full instantaneous function algebras of a continuum and a countable set.
