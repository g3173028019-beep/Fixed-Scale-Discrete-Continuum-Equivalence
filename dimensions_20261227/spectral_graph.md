# An intrinsic test for some finite Euclidean dimension

## 1. The data and the graph

The smooth source is a closed connected manifold with positive Laplacian \(\Delta\) and probability volume. Retain a fixed complete finite band \(V\) containing a nonconstant function. Suppose one is given a **common** record of stationary words, of all lengths, with one argument of \(V\) per observed instant. Allowed gaps are compositions of steps \(K_t=e^{-t\Delta}\) at prescribed times \(t\) in an infinite subset \(\mathcal T\subset[t_0,t_1]\), where \(0<t_0\le t_1<\infty\). All observations are exact. The space and cutoff do not vary. A discrete model uses countably many positive masses with a family of reversible stochastic transitions on the same sites, a common unit-preserving identification of the entire observed band and a uniform finite jump radius. The transitions need not satisfy a semigroup law on the unobserved space.

Let \(\mathcal H\) be the closed span reached by the positive-gap half words, including 1. It reduces the single-step heat, hence every heat time by spectral calculus. Since the step is injective, every observed multiplier preserves \(\mathcal H\): the product followed by a step belongs to \(\mathcal H\), and a preimage of that space under heat must belong to it. Thus \(\mathcal H\) is also the smallest closed subspace containing 1 invariant under the heat projections and the observed multipliers. For point-separating probes it is the full \(L^2\) by polynomial density. The arguments work on the reached space even without point separation.

On \(\mathcal H\) form the following unweighted undirected graph \(G\):
- vertices are the distinct visible energies \(\lambda\) with nonzero eigenspace \(H_\lambda\) in \(\mathcal H\);
- put an edge between different \(\lambda,\mu\) if \(\Pi_\mu M_f\Pi_\lambda\ne0\) for some \(f\in V\).

Here \(\Pi\) denotes spectral projections in the reached space. The graph is connected since the summand of its component at zero reduces every operator used to reach \(\mathcal H\). It is intrinsic to the records. The unit vector is the empty word. The Gram form of half words is obtained by joining them, and an insertion at their junction gives the compressed multiplier. The heat step on this space is obtained by shifting a gap by one. Thus spectral projection and a basis test on \(V\) suffice to determine the edges. No site labels or point map are supplied. Compare [the earlier spectral spread test](curvature_general.md).

For a graph \(X\) write \(N_X(R)=\sup_{x\in X}|B_R(x)|\), and define \(j(X)\) as the least integer \(n\ge1\) for which there is a map into \(\mathbb Z^n\) with uniformly bounded fibers and a uniform finite bound on the sup distances along edges. Put \(j(X)=\infty\) in the absence of such a map. For a graph with finitely many vertices use 1. Bounded fibers cause no change from an injection with a possibly larger jump radius: multiply positions by a fixed integer and assign distinct residues in each block. Equivalently the graph admits an \(a\)-separated placement in \(\mathbb R^n\) with bounded jumps. To see the reverse implication, round to cubes of a fixed side much smaller than \(a/\sqrt n\). No inverse Lipschitz bound is required. This convention differs from the least dimension of an injective **unit** contraction.

## 2. Simple spectrum and the intrinsic growth test

**Theorem SG.** Suppose every reached energy has multiplicity one and the reached space is closed under taking absolute values. In particular the latter condition holds if the probes separate points, or if the smooth system is already minimal in the sense of total reachability. The following are equivalent.

1. The stated record has a common finite-propagation realization on a positively separated subset of a Euclidean space of some finite dimension.
2. \(j(G)<\infty\).
3. \(G\) has uniform polynomial growth.

Writing \(n_*\) for the least Euclidean dimension and \(\rho(G)=\limsup_{k\to\infty}\log N_G(k)/\log k\),
\[
                     \lceil\rho(G)\rceil\ \le\ n_*\ \le\ j(G)+1 .                 \tag{SG1}
\]
The upper construction may occupy the entire lattice with each nearest-neighbor pair present. If \(V\) contains \(r\) algebraically independent functions, then \(n_*\ge r+1\) and any uniform support growth bound \(C(1+R)^r L(1+R)\) for finite nondecreasing \(L\ge1\) requires \(\sum_{k\ge0}L(2^k)^{-1}<\infty\). If also \(j(G)=r\), these bounds are sharp and the Euclidean and graph envelope requirements can be imposed simultaneously, with the full minimal lattice but without requiring every nearest-neighbor pair for a strict subpolynomial correction.

**Qualification.** The upper direction on a proper reached subspace uses the absolute-value hypothesis. The lower direction has no such hypothesis. Section 4 explains both the role of this condition and a version requiring only a sufficiently large heat step.

**Lower direction.** A common unital isometry \(U:\mathcal H\to\ell^2(w)\) intertwines every \(K_t\) by the half-word Gram argument. The rows \(h_x=U^*(\mathbf 1_x/w_x)\) have constant projection 1 and total linear span after taking closures. Write \(A\) for the union support graph of the discrete steps. It has uniformly bounded degree by Euclidean packing, say ball size at one at most \(D\). Let \(E_x=\operatorname{span}\{h_y:y\in B_1(x)\}\). Then
\[
          K_t h_x,\quad M_f K_t h_x \ \in E_x
                   \qquad(t\in\mathcal T,\ f\in V).                \tag{SG2}
\]
This follows by taking adjoints of the propagated multiplication identity on half words. The boundedness of \(V\) and each concrete multiplier is assumed, with no bound on \(h_x\) uniform in \(x\).

Every row is supported on at most \(D\) distinct energies. Indeed on any finite list of \(J\) visible levels of that row, the \(J\) distinct-time heat translates have independent projections by invertibility of \((e^{-t_i\lambda_j})\). The exponential interpolation fact follows inductively by factoring out one exponential and differentiating, using Rolle's theorem. Therefore \(J\le D\). In particular
\[
 \Pi_\lambda h_x,\ M_f\Pi_\lambda h_x\in E_x,\qquad
 \Pi_\mu M_f\Pi_\lambda h_x\in\operatorname{span}\{h_y:y\in B_2(x)\}.
                                                                    \tag{SG3}
\]
For a simple spectrum let \(I_\lambda=\{x:\Pi_\lambda h_x\ne0\}\). If \(x\in I_\lambda\) and \(\mu\) is adjacent to \(\lambda\), some member of \(B_2(x)\) belongs to \(I_\mu\). Thus \(|B_k^G(\lambda)|\le D|B_{2k}^A(x)|\), giving polynomial growth and \(n\) at least the polynomial growth exponent. This implication does **not** automatically give a coherent choice of one position per energy with bounded relative displacements on all graph edges. Section 3 below states the exact quantitative conclusion that follows.

The lower statement involving algebraic independence follows from [CA](curvature_general.md) since interpolating each row's constant projection places the common function 1 in every \(E_x\). In particular direct Euclidean packing would violate the constant-envelope obstruction if \(n\le r\).

## 3. The step from polynomial growth to integer labels

The equivalence of 2 and 3 is an established graph theorem. An embedding as in 2 gives 3 by counting lattice points in a cube. Conversely use [Krauthgamer and Lee, The intrinsic dimensionality of graphs](https://homes.cs.washington.edu/~jrl/papers/pdf/dim.pdf), or the strengthened [Bernshteyn and Yu, Corollary 1.9](https://arxiv.org/pdf/2302.04727#page=7). The latter supplies an injection into \(\mathbb Z^n\) with graph edges mapped a bounded distance apart and \(n=O_\epsilon(\rho(G))\) for any fixed \(0<\epsilon<1\), on an infinite connected graph of finite uniform asymptotic polynomial growth. In the present nonconstant case the reached space is infinite dimensional by ordinary polynomial independence of the powers of a nonconstant probe and heat injectivity. Thus there are infinitely many eigenvalues, so \(\rho(G)\ge1\) whenever the graph has polynomial growth. The bound is on the growth of a ball **uniformly** in its center. It is not an implication from rooted polynomial growth alone.

Fold the integer coordinates of such an injection one coordinate at a time by \(x\mapsto 2x\) for \(x\ge0\) and \(x\mapsto-2x-1\) otherwise. This is injective and multiplies the edge bound by at most two. It supplies exactly the frequency labels of [Theorem D](duality_max.md) with \(j(G)\) nonnegative coordinates. That result gives a common lattice with dimension \(j(G)+1\) and the required interval of positive times. For the growth-envelope statement use [Theorem F](duality_max_embedding.md). It remains to justify that the harmonic analysis hypotheses of those constructions hold on the reached space itself.

There is a gap between the two graph indices in (SG1). A choice of one row site for every eigenvalue independently does not give a Lipschitz lift of the spectral graph. The proof establishes
\[
 \lceil\rho(G)\rceil\le n_*\le 1+j(G)\le 1+C\rho(G),
\]
with an absolute constant from the cited graph result at fixed \(\epsilon=1/2\). The stronger lower bound \(r+1\) in the algebraically independent case follows from the merger estimate CA. No exact formula for \(n_*\) in the general case follows from (SG1) alone.

## 4. Positivity on the reached part

The orthogonal projection \(Q\) to \(\mathcal H\) is positive under the absolute-value hypothesis. Indeed decompose \(Qu=(Qu)_+-(Qu)_-\) with both parts in \(\mathcal H\). For \(u\ge0\), pairing with \((Qu)_-\) gives a nonnegative number equal to \(-\|(Qu)_-\|^2\). Also \(Q1=1\). For the full continuous heat kernel at time \(t\) let \(c_t\) be its positive minimum. On \(u\ge0\) we have
\[
                    K_t Q u\ \ge\ c_t\int Qu=c_t\int u .
\]
The continuous kernel of \(K_t Q\) exists. Take a real orthonormal eigenbasis of \(\mathcal H\) using the inherited Laplace eigenfunctions \(\phi_j\). The series of \(e^{-t\lambda_j}\|\phi_j\|_\infty^2\) converges uniformly for \(t\ge t_0\) by the heat diagonal bound at \(t_0/2\) and finite heat trace there. Hence its expansion \(1+\sum_{j>0} e^{-t\lambda_j}\phi_j(x)\phi_j(y)\) is continuous. The displayed inequality implies a pointwise lower bound on \(M\times M\) by continuity and full support. There is a uniform positive lower bound for the entire prescribed interval.

Inspection of [Theorem D, Sections 5–6](duality_max.md) shows that its construction only needs the continuous functions \(\phi_i\) on a compact probability space, the uniform summable kernel estimate and positive minimum just proved, the spectral gap at the cutoff, and closure of \(\mathcal H\) under multiplication by each probe. Cubature is on each finite list of actual smooth functions on \(M\). Orthonormality, the triple constants, bounded labels and these hypotheses give the entire computation there, including the missing levels. Thus the existence direction holds with the reached space. If the absolute-value condition is dropped, the same argument works on any prescribed interval above a sufficiently large time, since the constant term one strictly dominates the uniform absolute tail by heat summability. For the unrestricted finite-dimensional question it is also enough to use the graph of the entire smooth eigensystem when the full spectrum is simple and that graph has uniform polynomial growth. This stronger sufficient test can include invisible components. This completes the proof of SG.

## 5. A bounded-multiplicity extension and an exact necessary growth test

The multiplicity-free restriction is substantive. A path of nonzero matrices can have zero product. Here is a criterion that applies to nontrivial multiplicities. Assume \(\dim H_\lambda\le m\) uniformly. For a vector \(v\in H_\lambda\) define \(D_k(v)\) to be the span of every result of at most \(k\) successive operations \(\Pi_\mu M_f\) applied to \(v\), using arbitrary energies and probes. Every layer is a direct sum over energy spaces. The quantities
\[
 d_k=\sup_{\lambda}\dim \sum_{v\in H_\lambda}D_k(v)
\]
are measurable from the reached representation. They are allowed to be infinite. If a common Euclidean model exists, then
\[
                  d_k\le m\sup_x |B^A_{2k+1}(x)|.
\]
Indeed the vectors \(\Pi_\lambda h_x\) span \(H_\lambda\), so at most \(m\) sites suffice for a basis. Each such vector lies in \(E_x\) by (SG3). If \(v\) is a combination of rows at sites in a set \(S\) then \(K_t v\) and \(M_f K_t v\) lie in the span of the rows of its one-neighborhood. When \(v\) has a single energy one can divide by its positive scalar multiplier. Each single projection then costs at most one additional step by (SG3). Iteration yields the bound. In particular an infinite spectral support in a single product \(\phi f\) with \(\phi\) a reached eigenfunction excludes **any** common locally finite support for the infinite set of prescribed heat times, without any uniform multiplicity hypothesis. A finite number of eigenfunctions can be handled individually, and local finiteness bounds the union of their chosen neighborhoods.

If the eigenvalue multiplicity is bounded and there is a fixed \(l\) such that for every \(\mu\) adjacent to \(\lambda\) every nonzero vector \(v\in H_\lambda\) can reach a nonzero component at \(\mu\) in at most \(l\) operations, the proof of SG applies as written, with \(2lk+1\) replacing \(2k\) in the geometric estimate. This condition can be tested by common kernels of finite lists of matrices for graphs with bounded valence. More generally any uniform comparison \(N_G(k)\le C d_{C'k}\) suffices. The upper proof only needs bounded multiplicities to replicate labels. Thus the three finiteness criteria of SG remain equivalent under these hypotheses.

### A finite number of times can be enough

Suppose \(\mathcal T\) contains \(n+1\) rationally independent times and the question is feasibility in a fixed \(\mathbb R^n\). For a uniform jump bound, \(|B_k^A(x)|\le C(1+k)^n\). The vectors obtained by applying all heat steps with total operation count at most \(k\) to \(h_x\) have \(\binom{k+n+1}{n+1}\) distinct times. Their rank is the lesser of this number and the number of energies in \(h_x\), by the same interpolation argument. One large fixed \(k\) therefore bounds every support size uniformly, and linear combinations of these operations perform each energy projection on a row at a uniformly bounded spatial cost. This replaces (SG3) with a constant radius independent of the row, so the polynomial-growth necessity and the test on \(d_j\) continue to hold. This proof is compatible with [CA-T](curvature_general.md). No continuous-time semigroup on hidden modes is postulated.

### Why mixed observations matter

For equalities concerning unrelated time steps on separately chosen chains the finite interpolation argument need not apply. Here a common identification with all mixed words forces a single reached representation. To see this explicitly, start with one of the times. Its reached space on the smooth side reduces all the other smooth heat steps because \(K_t\) is a bounded Borel function of that first step. Between half words of the first step a single insertion of another transition recovers its compression. Repeating it twice recovers the norm of its image on each half word and each finite linear combination. Equality of that norm to the norm of the compression proves that no component leaves the image. The same test with a multiplication immediately prior to that other step gives the second identity (SG2). Thus the proof does not require the full microscopic transitions to commute. It uses only the designated mixed records.

This theorem treats a class of exact observations on existing positive times. Polynomial growth of the graph of eigenvalue interactions is an obstruction on the smooth data themselves. This graph is generally distinct from, and can have smaller dimension than, the microscopic support graph.
