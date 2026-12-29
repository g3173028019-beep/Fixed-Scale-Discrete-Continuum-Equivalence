# A reverse theorem from an observed transition to a smooth manifold

## 1. Target class and conceptual issue

This chapter starts with a discrete reversible Markov transition, or with exact word tensors that admit such a realization, and constructs the continuum **without a point correspondence or a preselected manifold**. The observed space \(V\) is real, finite dimensional, unital, consists of bounded functions and is invariant under a self-adjoint transition \(P\). It is the entire cutoff for multipliers at least \(\beta\), with \(0<\beta<1\), and the comparison uses one specified time unit \(\tau>0\). The data are stationary tensors of every length with strictly positive integer waits. These distinctions from the finite-list problem are crucial.

We seek a smooth closed connected Riemannian manifold with probability volume and the same entire heat cutoff. We can give a necessary and sufficient criterion for a substantial geometric class. The visible functions and their iterated pointwise gradient inner products must separate the points and span the cotangent space everywhere. Call this the *separation and spanning assumption*. It holds whenever the measured functions themselves give an embedding, including the torus bands with their coordinate phases, spheres and projective examples. It also allows coordinates which become available only through gradient products. A single function with a critical point will fail the global spanning condition for this particular recursion at that point. This is why the generic scalar result is given separately.

Some input conditions below are tests of exact Hilbert-space identities, boundedness and local flows. They are not finite numerically stable procedures. The interest is to characterize a genuine duality class, including singular countable transitions, without assuming a graph-to-manifold map. A bare Hilbert space or mere matching of eigenvalues does not define the tests.

## 2. Extracting the operator data

An observed half word is generated starting at 1 and applying any finite sequence of \(P^n M_f,\ n\ge1,\ f\in V\). Let \(\mathcal H\) be the closed linear span of these words. The inner products of half words are exactly measured tensors by reversing one half. If working abstractly, quotient the formal real span by the radical of this Gram matrix and complete. In the given model \(\mathcal H\) reduces \(P\), since it is invariant and \(P\) is self-adjoint. Define
\[
 T=P|_{\mathcal H},\qquad A_f=\Pi_{\mathcal H} M_f|_{\mathcal H}.
\]
The shift of a half word by one step gives \(T\). Inserting \(f\) at the junction of two propagated words gives every matrix element of \(A_f\), using positive waits only. Constants are allowed as factors. Also \(A_f1=f\) since the invertible action on the observed cutoff puts \(V\) inside \(\mathcal H\). Replacing a left or right half by 1 uses the corresponding endpoint measurement. The nullspace of \(P\) is orthogonal to \(\mathcal H\) since every generating vector is propagated and \(P1=1\). Thus \(T\) is injective. The identity \(P M_f u=T A_f u\) for \(u\in\mathcal H\) follows because the left side lies in \(\mathcal H\). Consequently these operators determine all the data, up to a single unitary preserving 1 and the identification of \(V\). They may be quite different from the site multipliers on the entire space.

For abstract input one first checks the unital, symmetric, shift and insertion consistencies, including that these operations descend to the Gram quotient, are bounded there, and regenerate the specified words. If the data come from the stated discrete structure these conditions are automatic.

### The intrinsic tests

**I. Spectral action.** Require \(0<T\le I\) in the sense of a nonnegative injective operator, \(T\) compact, \(T1=1\), and the eigenline at 1 simple. The cutoff on \(\mathcal H\) is \(V\). Put
\[
                  H=-\tau^{-1}\log T,\qquad
                  \mathcal D_\infty=\bigcap_{n\ge1}\operatorname{Dom}(H^n)
\]
with graph seminorms. We use real operators, or their complexifications to apply spectral calculus.

**II. Reconstruct multiplication.** Starting with \(I\) and \(A_f,\ f\in V\), close under real linear combinations, products and the two-variable operation
\[
             (A,B)\longmapsto-\tfrac12[[H,A],B] .              \tag{1}
\]
Require the operators to preserve \(\mathcal D_\infty\) continuously and every expression (1), initially there, to extend boundedly and uniquely on \(\mathcal H\). Require the generated algebra to consist of commuting self-adjoint operators. Denote its uniform operator closure by \(\mathcal C\). Require 1 to be a cyclic vector for \(\mathcal C\). The real continuous functional calculus, or the complex Gelfand representation with its real-valued part, gives \(\mathcal C=C(Z,\mathbb R)\) for a compact character space \(Z\). The vector state at 1 gives a probability \(\mu\) on \(Z\). Its support is all of \(Z\), since an element of \(\mathcal C\) killing 1 kills a dense set by commutation. Thus \(\mathcal H=L^2(Z,\mu)\), \(A_f\) is multiplication by the corresponding continuous coordinate, and the norm-closed algebra is intrinsic. The generating family is separable, being generated algebraically from a finite basis and the bilinear operation (1).

Require a finite real tuple \(p=(p_1,\ldots,p_b)\) from the generated algebra whose joint map is injective on \(Z\). The requirement is an existence test on derived operators. No preferred basis is required. Their values identify \(Z\) homeomorphically with a compact subset of \(\mathbb R^b\) by the joint spectrum. Use \(A_u\) also for the multiplier of a function \(u\in\mathcal C\). Write
\[
 B_{ij}=-\tfrac12[[H,A_{p_i}],A_{p_j}]\in\mathcal C .
\]
This is a matrix of real-valued functions on \(Z\); the letter \(B\) here denotes a cometric matrix, not the observed band.

**III. Dimension from flows.** Require that the matrix \(B(z)\) is positive semidefinite of constant rank \(d\), with connected \(Z\). Each entry on \(Z\) must be the restriction of a smooth function on a neighborhood of \(Z\subset\mathbb R^b\). Let \(W_i\) be the ambient vector field with components \(B_{ij}\), extended smoothly in this manner. Require the local flows, for both signs of time, to preserve \(Z\) and act transitively by finite concatenations on \(Z\). Require also that they preserve the rank-\(d\) subspaces \(\operatorname{im}B\) along \(Z\) by their differentials. The conditions are independent of the chosen extensions if they hold for one choice, by the proof below. An equivalent, geometrically simpler test is that \(Z\) is a smooth embedded manifold without boundary and \(\operatorname{im}B(z)=T_z Z\) there. The flow version replaces this a priori regularity test by ordinary differential equations and rank. Neither uses the identification of sites with putative continuum points.

**IV. Metric and exact operator.** On the recovered space from III use the positive inverse of \(B\) on its tangent spaces as metric, in the Euclidean pairing. Check that \(\mu\) is its normalized Riemannian volume. Check that \(H p_i\) is the continuous function \(\Delta_g p_i\) for every \(i\), as an equality of \(L^2\) vectors. Each test uses a finite number of vectors once \(Z\) and the measure are known. The volume assertion is an equality of measures, not only a comparison of finitely many moments.

**Theorem V.** Tests I–IV are necessary and sufficient for the observed word data to have a closed connected Riemannian realization of dimension \(d\) satisfying the separation and spanning assumption. The realization is unique up to an isometry inducing the prescribed identification on the probes. For dimension four the rank test is \(d=4\). In dimension \(d\) a realization with this separation property is unique even among all equal-dimensional competitors if the reconstructed manifold is simply connected. More generally, without requiring separation on the competitor, all smooth realizations are precisely minimal-fiber Riemannian submersions onto the recovered space whose extra spectrum stays outside the specified cutoff. In equal dimension this reduces to a test on finite Riemannian covers.

## 3. Proof that the flow criterion detects an embedded manifold

Here are details that avoid presuming that a single immersed orbit inside a compact set is embedded. Let \(z\in Z\). Choose \(d\) fields independent at \(z\). Their successive local flows applied to \(z\) give a smooth \(d\)-parameter map through \(z\) of full rank there, hence a small embedded patch in \(Z\). Its tangent equals \(\operatorname{im}B\) throughout after shrinking, since each partial derivative is a pushforward of a field by the subsequent flows, and rank is constant. The inverse function theorem can use any \(d\) of the ambient components giving a nonsingular minor.

There is a countable cover of \(Z\) by compact subpatches of such immersed charts. To verify this, fix a base point and a finite string of field indices. All times for which the concatenation is defined are an open parameter domain. At every tuple of times append \(d\) additional independent fields at zero time. The resulting map has rank \(d\) in a neighborhood by the same derivative argument and the upper rank bound. The constant-rank theorem puts its image locally inside a single embedded \(d\)-patch in \(Z\). Restricting the extra times to zero and covering the original parameter domain by countably many compact boxes inside these neighborhoods gives the asserted compact images. There are countably many strings and transitivity covers \(Z\). Compactness and the Baire property supply one such compact image with nonempty relative interior in \(Z\). Near an interior point of that image, \(Z\) is contained in the corresponding patch, and the patch itself is in \(Z\). This gives a genuine embedded neighborhood. Each ambient flow is a local diffeomorphism and preserves \(Z\) in both directions. Transitivity therefore transports the embedded neighborhood property to every point. The tangent formula follows from the first local calculation.

Conversely, on a smooth compact embedded \(Z\) with \(\operatorname{im}B=T Z\), every such extension restricts to a tangent field and its local flow preserves \(Z\) and tangent spaces. Orbits are relatively open by the independent-field patches, hence form one orbit by connectedness. Smoothness and the inverse on the tangent bundle give a smooth Riemannian metric. This proves the equivalence claimed in III.

## 4. Proof of necessity and sufficiency

**Necessity.** In a smooth realization denote by \(\mathcal H_Y\) the closed span of propagated half words. As explained in [the countable boundary criterion](countable_boundary.md), injectivity of \(K=e^{-\tau\Delta_Y}\) implies \(\mathcal H_Y\) reduces every observed multiplier. Indeed \(K M_f u\in\mathcal H_Y\) for \(u\in\mathcal H_Y\), and \(K\) is injective on the reducing orthogonal complement. The words give an isometry of \(\mathcal H\) onto \(\mathcal H_Y\) intertwining \(T\) with \(K\) and the observed compressed multipliers with these actual multipliers. This follows by pairing words, shifting the end time and inserting a factor between positive propagations.

The reached space reduces all spectral projections of \(K\), hence also \(\Delta_Y\) with its natural domain. Its smooth vectors are obtained by intersecting the power domains. Smooth vectors in the reached space are dense there by spectral truncation. The identity (1) on smooth functions gives multiplication by the pointwise gradient inner product. It follows inductively, first on smooth vectors in \(\mathcal H_Y\) and then by continuity, that the reached space reduces every derived smooth multiplier. Since it contains 1, separation of the points forces the reached space to equal \(L^2(Y)\) by Stone–Weierstrass and full support. This proves I and the first assertions of II. The smooth-vector topology is the ordinary \(C^\infty\) topology by elliptic regularity and the Sobolev embeddings, so bounded smooth multiplication preserves it continuously.

Finitely many derived functions give an embedding. At each point choose finitely many with independent differentials. Compactness gives a finite tuple of full rank and local injectivity everywhere. The remaining pairs outside neighborhoods of the diagonal form a compact set of distinct pairs and can be separated by adding finitely many of the functions from the separating family. The character space of the resulting uniform closure is precisely \(Y\). For an embedded image the matrix of differential inner products has image its tangent space, and recovers the original metric. This gives III and IV.

**Sufficiency.** Let \(H\) now denote the reconstructed self-adjoint operator in \(L^2(Z,\mu)\). Since the coordinate multipliers commute with every element of the generated algebra, the ordinary commutator identity
\[
 [H,AB]=[H,A]B+A[H,B]
\]
shows by the product rule that the double commutator of any two coordinate polynomials acts by their induced cometric, the usual differentiated polynomial contraction with \(B_{ij}\). Apply to 1 and use \(H1=0\). Induction starting at IV proves \(H F=\Delta_g F\) for every polynomial restriction in the \(p_i\). All of them are in the common smooth core by II. Real polynomial restrictions are dense in \(C^2(Z)\) on smooth inputs in the \(C^2\) norm. For instance extend a smooth function to a compactly supported smooth function in the ambient space by a tubular neighborhood and cutoff, put it inside one periodic cube and approximate it in \(C^2\) by finite Fourier sums. Each exponential in such a finite sum is uniformly approximated with its first two derivatives by ordinary Taylor polynomials on the fixed box. Restrict back and take real parts. Thus every smooth function is approximated in the graph norm of \(\Delta_g\) by the polynomial restrictions. The smooth functions form a core for the self-adjoint Laplacian on the closed manifold. Closedness and self-adjointness now give \(H=\Delta_g\).

It follows also that the initially continuous probe functions are smooth, since they belong to the finite spectral space. The reconstructed normalized volume, multipliers and heat operator reproduce all the measured words. The chosen derived tuple gives separation and spanning since its embedding supplies a chart near every point. This proves sufficiency with no arbitrary map from the sites to the continuum.

**All competitors.** Let a smooth \(Y'\) have the same data, without assuming separation there. The preceding Gram construction gives an isometry \(U:L^2(Z)\to L^2(Y')\) onto its reached space; it intertwines the heat and hence the Laplace operators there. In this paragraph \(Y'\) has positive injective heat, so actual probe multiplication maps that reached space into itself. Repeated double commutators give actual multiplication by every transported derived function on the image. All these functions are smooth by the same argument on the smooth core. The coordinate tuple on \(Y'\) has the same joint law as that on \(Z\): the intertwining and \(U1=1\) identify all its polynomial moments, and the two compact images lie in a common compact box. Thus their images agree by full support and polynomial density. The resulting smooth map \(p:Y'\to Z\) is onto and \(U\) is its pullback by polynomial density. Smoothness of the target as an embedded manifold justifies this assertion globally.

The gradient Gram computation is \(dp\,g_{Y'}^{-1}dp^*=g^{-1}\). Hence \(p\) is a Riemannian submersion. Intertwining the full Laplacian removes the trace of the vertical second fundamental form by testing on the coordinates, whose differentials span. Conversely a Riemannian submersion with minimal fibers intertwines the Laplacians on pullbacks, and probability volume pushes forward to probability volume by integrating the base Laplacian. See the direct calculation in [the December 16 sphere note](../intrinsic_moments_20261216/sphere.md) and [Gilkey and Park, Theorem 1](https://doi.org/10.1215/ijm/1255986099). All words therefore agree. For the declared whole cutoff the orthogonal complement must have no extra modes in the interval. This condition is sufficient since the pullback space is closed and reducing. If the derived functions separate points in the competitor, \(p\) is one-to-one, hence an isometry. In equal dimension a proper local isometry is a finite covering, proving the final assertions. \(\square\)

### The marked unit and unknown basis

If no equivalence of observed frames is given, the tests apply to the abstract \(V\) obtained from the specified band or from its two-tensor. In comparing two collections one may also require a common orthogonal map fixing 1 and respecting the restricted operator. Each word identity on a basis is a closed polynomial equation in that finite matrix. Existence of a common map for every finite sublist implies existence of one for the whole collection by compactness. This quantifier must not be replaced by unrelated isometries for each single tensor.

### A purely static restriction cannot be substituted

When \(P\) is a finite matrix, \(\mathcal H\) is finite dimensional, so its commutative operator algebra has finite spectrum. Test III cannot give a positive-dimensional embedded manifold. The theorem does not contradict the finite models in [Theorem U](bounded_degree.md): they match a finite observation class. When \(P\) is countable but injective, the reached space reduces actual site multipliers. Their joint laws on the unit would be atomic, also impossible for a nonconstant smooth probe. When \(P\) has nullspace, only the compressed multipliers must act honestly. This is exactly the mechanism used in [the unrestricted countable construction](audit.md) and [the bounded-degree torus](dimension_bands_anytime.md).

**Relation to existing work.** [Connes, Theorems 1.1–1.2](https://arxiv.org/pdf/0810.2088#page=3) address reconstruction in the different category of commutative spectral triples. The present statement starts with scalar transition tensors and a partial collection of multipliers. Its hypotheses include rank, local integral curves and an explicit volume test. It makes no classification claim outside the stated observable class. [Arendt and ter Elst](https://arxiv.org/abs/1104.1012) give related diffusion rigidity once an order isomorphism is available. Here the derivation of the observable continuous algebra from possibly singular transition data is a separate step.

## 5. Uniqueness before geometry, and the exact role of the zero eigenspace

There is a useful distinction between two multiplications. The site functions always have an ordinary product. The multiplication **seen through the propagating observations** is forced by the tensors even when it is different from that ordinary product.

**Proposition V2.** For two reversible probability models carrying the same bounded observed band with injective band step, the following conditions are equivalent.

1. All stationary tensors at all strictly positive integer waits and arbitrary length agree for one common identification of the probes.
2. There is a unique unitary of their reached spaces sending the unit to the unit, intertwining the reached steps and the compressions \(A_f\) for every observed \(f\), and implementing that same identification.

The proof is the Gram construction of Section 2 in both directions. Uniqueness holds because the identity on all generating half words follows inductively from intertwining \(T A_f\) and the unit. This proves equivalence of the canonical reached representations even when neither model is assumed smooth. No other basis choices enter. If the step on the full space is singular, the following individual formula can be used on that space:
\[
 A_f u=(I-P_{\ker P})M_f u \quad(u\in\mathcal H).
\]
Indeed \(P M_f u\in\mathcal H\), so on the reducing complement \(P(I-\Pi_\mathcal H)M_f u=0\). The kernel is orthogonal to \(\mathcal H\). This proves the formula and shows that when the step is injective, \(\mathcal H\) reduces the original measured multipliers.

**A formula in terms of actual waits.** The polynomial \(D_n(z)=1-(1-z^2)^n\) uses only positive powers, has values in \([0,1]\) on \([-1,1]\), and converges spectrally to the projection onto the orthogonal complement of the zero eigenspace. Thus
\[
       \langle u,A_f A_g v\rangle
            =\lim_{n\to\infty}\langle u,M_f D_n(P) M_g v\rangle
                    \qquad (u,v\in\mathcal H).
\]
Each term on the right for propagated words is a finite signed combination of positive-gap tensors. The identity uses the infinite record of **one fixed chain**, with neither the number of sites nor the time unit changing. On an injective smooth heat realization, replacing any number of internal gaps in this way gives its true instantaneous tensors. On a discrete realization the raw instantaneous answer instead differs at a single such junction by
\[
 \langle u,M_f M_g v\rangle-\langle u,A_f A_g v\rangle
                 =\langle P_{\ker P}M_f u,P_{\ker P}M_g v\rangle .
\]
Thus repeated-time data have an intrinsic defect Gram matrix. Its rank lower-bounds the dimension of the unseen kernel. It is observable from a family of repeated-instant tests and the canonical distinct-time comparison. If it vanishes on every diagonal for a dense set of \(u\) and basis probes \(f\), the reached space reduces all the original multipliers, recovering all coincidences exactly. No convergence rate uniform over all spectra is assumed.

**Example.** For a transported unit torus phase \(z\), the continuum equality \(|z|^2=1\) implies \(A_{\bar z} A_z=I\) in the canonical representation. In a discrete realization, \(u\mapsto M_z u\) can increase the norm on the reached space. Applied to \(u=\bar z\), the excess squared norm is precisely \(\int |z|^4-1\). In the explicit small-label model [TG](torus_growth.md) this is \(512^2-1\). Agreement of all distinct-time measurements is compatible with that specific, fully visible instantaneous failure.

The statements about uniqueness concern the reached representation. A graph may have further states and spectral levels carrying no projected observations. They explain why tests on the hidden spectrum and support in [the graph criterion](graph_criterion.md) are additional requirements even after the canonical representation has been determined.
