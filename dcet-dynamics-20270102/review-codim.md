# Compact transport, Fourier rigidity and checks on the codimension arguments

**Main result.** [RA2 in §8](#8-all-transitive-surface-transport-algebras) excludes a cyclic four-dimensional ambiguity over a regular two-dimensional base with connected fibers whenever the available vertical fields are transitive on one fiber. No finiteness assumption on their algebra is needed. RT in §1 treats full torus translations in any fiber dimension. The audit of CO and CS–CR is in §3. The four-dimensional case with nontransitive transport or a general three-dimensional hidden fiber is left open.

## 1. A torus at one fiber is enough

**Theorem RT.** Let a cyclic ordinary heat model be a smooth Riemannian submersion onto a closed connected base \(X\), with basic likelihoods. Suppose the full \(C(X)\) multiplier action is common to all competitors as in [CT](codim-one.md), for example by smooth gradient separation. At a single fiber \(Y\) suppose the available vertical half-density flows include, in some smooth torus coordinates \(Y=\mathbb R^m/(2\pi\mathbb Z)^m\), all the translations. Then every cyclic ordinary smooth heat competitor is uniquely marked isometric to the source.

There is no requirement that the fiber metrics be flat, that induced probabilities be Haar or that the chosen torus coordinates vary globally in the base. It suffices to have the available vertical fields of CT giving the constant coordinate fields at that one fiber. The full statement works in **every** fiber dimension, in particular over a one-dimensional base with three invisible torus coordinates and over a two-dimensional base with a two-torus fiber.

### 1.1. The transported operators and a common compact action

Write \(J\) for the real unitary between the two full word spaces and \(Y'\) for the distinguished competitor fiber. The common base coordinates give its smooth Riemannian submersion by the generator double commutator and elliptic regularity. The isometry \(J\) restricts to a unitary \(J_0\) between the fiber \(L^2\)'s for their conditional probabilities, preserving smooth functions continuously in both directions. Indeed localization of squared norms by every base multiplier gives this pointwise by continuity of fiber integrals and smooth extension from the chosen fiber. Both ambient dimensions and hence both fiber dimensions agree by Weyl growth. For every horizontal path \(\gamma\) from that fiber, \(J\) intertwines fiber half-density transports \(T_\gamma,T'_\gamma\) by integration of the first generator commutator, as in [FC §1](family.md). The same applies to the flows of bracket and transport fields on that fiber.

For reference, if \(W_i\) is a local orthonormal base frame and \(\widetilde W_i\) its horizontal lifts, subtract \(\sum_i\mathcal D_{\widetilde W_i}^2\) from \(\Delta\), using the half-density derivative \(\mathcal D_V=V+\operatorname{div}V/2\) in the corresponding volume. The difference \(B\) is the intrinsic vertical Laplacian plus a scalar potential. This follows from
\(\mathcal D_V^2 u=\operatorname{div}((Vu)V)+u\mathcal D_V^2 1\)
and coarea. Conjugate the endpoint fiber operators by the transports back to the distinguished fiber. The resulting family \(B_\gamma\) intertwines with \(B'_\gamma\) under \(J_0\). Their principal cometrics are exactly those of the transported metrics \(g_\gamma=F_\gamma^*g_{\rm end}\), with \(F_\gamma\) the horizontal transport diffeomorphism. This family includes arbitrary paths and the constant path. No invariance of the zeroth terms under frame change is needed.

Use Haar probability \(dz\) on \(Y\), writing the source conditional probability as \(f^2 dz\) with \(f>0\), and set \(A v=J_0(v/f)\), so \(Af=1\). Translation in these coordinates acts on the source half-densities by ordinary translation. On \(Y'\) the corresponding actions are weighted pullbacks by diffeomorphisms, with the positive square roots of the Jacobians as weights. These give a genuine smooth torus action: the unitary intertwiner gives the group relations, the images of \(1\) and of separating functions determine each diffeomorphism, and compositions of the individual coordinate flows give smooth dependence. Averaging translates of \(f\) shows \(A1>0\) everywhere. Indeed the input average is a positive constant, while each output is the strictly positive half-density translate of \(1\).

Set \(\rho=A1\). Then \(\rho^{-1}A\) is a unital unitary to the space with measure \(\rho^2d\mu_{Y'}\), intertwining the translation action with ordinary pullbacks. That action is transitive on \(Y'\) because it has only the constants as invariant functions, and distinct compact orbits could be separated by averaging. Its stabilizer is trivial by commutativity and faithfulness of the source action. Choosing a target origin therefore identifies \(Y'\) with the same torus and this probability with Haar. In the common half-density coordinates the unitary is a Fourier multiplier
\[
                 S e_k=u_k e_k,\qquad e_k(z)=e^{ik\cdot z},
      \qquad |u_k|=1,\quad u_0=1,\quad u_{-k}=\overline{u_k}.
\]
Conjugation of the transported operators to these measures leaves their principal symbols unchanged. We still denote them by \(B_\gamma,B'_\gamma\).

### 1.2. Algebraic rigidity of the top coefficients

For any fixed \(\gamma\), the Fourier matrix entry
\[
       p_n(k)=\langle e_{k+n},B_\gamma e_k\rangle
\]
is the restriction of a complex polynomial of degree at most two in \(k\), by writing the derivatives to the right. Use \(p'_n\) for the corresponding target expression. Then
\[
                   p'_n(k)=u_{k+n}\overline{u_k}\,p_n(k).
 \tag{RT1}
\]
Call a shift \(n\) active when some transported **principal** coefficient has a nonzero Fourier term there, so for some \(\gamma\) the polynomial \(p_n\) has degree two. For each such \(n\), use one such choice to form the rational function \(r_n=p'_n/p_n\). It is independent of the choice by cross multiplication on the Zariski-dense integer grid. Also \(|p_n'|^2=|p_n|^2\) as real-variable polynomial identities. Thus the homogeneous leading quotient \(s_n(\xi)\) is degree zero and satisfies \(s_n\bar s_n=1\), where the bar conjugates coefficients.

Active shifts span \(\mathbb R^m\). Otherwise there is a nonzero translation direction fixing every transported metric. This contradicts cyclicity by [FC §1.2](family.md): the common fiber isometry group of all \(g_\gamma\) is normalized by loop transports. Its transported Haar averages give a reducing projection fixing \(1\), since the averages commute with horizontal derivatives and intrinsic fiber Laplacians and are self-adjoint in fiber volume. The same argument excludes a proper sublattice of index greater than one, though real spanning already suffices for the next step.

For two active shifts \(n,l\), (RT1) gives the rational identity
\[
                 r_n(k+l)r_l(k)=r_l(k+n)r_n(k).
\]
The identity follows first on the integer lattice off finitely many polynomial zero sets where ratios are undefined, then by clearing denominators. At \(k=t\xi\), compare coefficients through relative order \(t^{-1}\) as \(t\to\infty\). The lower homogeneous terms of \(r_n,r_l\) cancel, leaving
\[
                \frac{l\cdot \partial s_n}{s_n}
                      =\frac{n\cdot\partial s_l}{s_l}.
 \tag{RT2}
\]
These are identities of rational functions.

If a complex irreducible factor \(F\) occurs in a leading quotient \(s_n\), denote its nonzero signed multiplicity by \(v_n\) and its multiplicities in all other active quotients by \(v_l\), possibly zero. Taking the pole in (RT2) gives
\[
              v_n\,l\cdot\partial F-v_l\,n\cdot\partial F
                            \equiv0\pmod F .
\]
The degree is too small for a nonzero multiple of \(F\), hence the equality is exact. Since the \(l\)'s span, the gradient of \(F\) is a polynomial times a fixed **real** vector: solve for it using any independent selection of the \(l\)'s and the real numbers \(v_l/v_n\). If \(n\cdot\partial F\) were identically zero then the gradient would vanish. Thus \(F\) depends only on one real linear functional of \(\xi\); as a homogeneous irreducible factor it is proportional to that real linear functional. This contradicts \(s_n\bar s_n=1\), in which any real factor has net multiplicity zero. Hence every \(s_n\) is constant.

The constants form a character on the generated lattice. Indeed for any finite relation among signed active shifts, follow the associated path in the integer lattice using (RT1) or its inverse. At generic large lattice starting points the product telescopes to one. Taking the leading quotient gives the same identity for the constants. Thus there is a single \(b\in\mathbb T^m\) with \(s_n=e^{in\cdot b}\). The principal coefficient comparison in (RT1) applies to **all** paths, including those not used to define the ratios, by the same cross multiplication. Inactive shifts are inactive on both sides, by the polynomial norm identities. Consequently
\[
                         g'_\gamma(z)=g_\gamma(z+b)
                                  \qquad\text{for every }\gamma .
 \tag{RT3}
\]
This only asserts a character for the top coefficients. No claim about the individual values of \(u_k\) at exceptional lattice zeros is needed.

### 1.3. Globalization

The translation in (RT3) gives an isometry \(I:Y\to Y'\) matching every transported metric, uniquely by the triviality of the common group. For every horizontal loop \(\delta\), both \(I F_\delta\) and \(F'_\delta I\) pull \(g'_\gamma\) back to \(g_{\delta\gamma}\) for every \(\gamma\), writing the loop first. Their ratio is therefore identity. Consequently
\[
                          I_x=F'_\gamma I F_\gamma^{-1}
\]
is independent of the path to \(x\). This is a smooth family in local transport trivializations, preserving the vertical metrics and horizontal transport. The resulting map is a global marked isometry. Uniqueness follows by density of ordinary word columns. This proves RT. \(\square\)

## 2. One compact transitive action on a surface

**Corollary RK.** In RT replace the torus assumption by a compact connected Lie group of available vertical half-density flows transitive on the chosen **two-dimensional** fiber. Assume \(1\le\dim X\le2\). Then every cyclic ordinary smooth competitor is uniquely marked isometric to the source. The compact action is required only in that one fiber. Neither a product bundle nor prescribed conditional volumes nor a global coordinate action is needed.

Here and in RT the availability hypothesis includes an action generated by a collection of the paired vertical fields. It is also enough for the specified source action to lie in the smooth closure of the generated group on that fiber. Indeed limits of the half-density pullbacks act on each smooth vector in the smooth topology. Fiberwise unitary conjugation, which preserves smooth convergence in both directions, gives such limits on the target. The limits and their inverses are again smooth weighted pullbacks by diffeomorphisms. For detail their weights are the limits on \(1\), smooth and nonnegative. The supremum norms of the weights of the inverses stay bounded by their own smooth convergence, so the original weights are bounded below by a common positive number. Smooth embedding coordinates then give smooth convergence of the maps and similarly of the inverses. Dependence on the limiting group parameters is smooth by evaluating the conjugated operators on the same finite set of smooth functions.

**Proof of RK.** Average a metric under the transitive action. Its Gaussian curvature is constant. Negative curvature is impossible by the integrated Killing-field identity \(\int|\nabla V|^2=\int\operatorname{Ric}(V,V)\), and in the flat case the generating Killing fields are parallel. In that case two independent fields give a transitive translation action, so RT applies. In positive curvature the universal cover is the round sphere after scaling. A finite free group of spherical isometries has at most two elements because any nonidentity orientation-preserving rotation fixes a point; a free order-two isometry must be the antipode. Thus the surface is the sphere or projective plane. The compact action contains the rotations, because no proper Lie subalgebra of \(\mathfrak{so}(3)\) has dimension at least two.

Use the rotational identification of [CR §11.1](codim-one.md) **just at this fiber**. To recall its main steps, normalize using the round source measure as in §1.1. Averaging the translates of the positive square root of the original density proves strict positivity of the image of the new constant. Dividing by this image gives a unital rotation intertwiner in the adjusted probability spaces. The rotation action on the other fiber is transitive since its invariant space is one-dimensional. The two possible homogeneous surfaces have distinct degree spectra, so they agree in type. After an equivariant identification the normalized intertwiner is a fixed sign \(S\) on each real spherical harmonic degree. The target probability in these coordinates is the round probability.

Now take **any** base chart and choose a smooth family of paths from the distinguished fiber to its points. Trivialize the source and target by the corresponding horizontal transport maps. In these two charts the half-density intertwiner is exactly the same fixed \(S\) throughout, because endpoint density changes cancel the transport Jacobians. The base probability is common. There is no need to require that the source transports on the initial bundle be rotations. Express the two Laplace operators against the product of the common base probability and round probability in these charts. The coefficient argument of [CR §§11.2–11.3](codim-one.md), checked below, applies with the same signs across **all** these choices. In particular it applies to the transported vertical operators \(B_\gamma\) of §1.1.

For the sphere, if no odd displacement occurs in any transported vertical operator, then all transported metrics admit the antipode as a common isometry. This contradicts the common group argument of §1.2. If some odd displacement occurs, all coefficient comparisons are by identity or by the geometric antipode, the same choice for every path. In particular all transported vertical metrics match by that one map. Globalize as in §1.3.

For the projective plane, either the same identity case holds, or the round harmonic sign \(U\) of [T](transplant.md) conjugates all coefficients instead. One must justify using the unit in this alternative even in local charts. The high-degree argument of §3.3 below shows that whenever an anticommuting projective coefficient occurs, displacement two is active between every consecutive pair of sufficiently large even degrees. Thus \(S\) and \(U\) differ at most by an overall sign and a finite-rank rotation-equivariant smoothing operator. Write
\[
                             S=\delta U+R,\qquad \delta=\pm1 .
\]
For a horizontal loop \(T,T'\) the equality \(ST=T'S\) implies that \(UT-T'U\) has a smooth kernel. By the off-incidence Fourier kernel of [SK](small-dual.md), the singular incidence hypersurface of \(U\) is precisely orthogonality of projective points. Its kernel off incidence is a nonzero constant times \(|z\cdot w|^{-3/2}\), with unbounded limits at incidence. Composing with a smooth diffeomorphism and positive Jacobian preserves that singular locus. Hence the two loop diffeomorphisms carry the incidence relation to itself as a pair. The first map and its inverse carry projective lines to projective lines, so it is induced by an invertible real matrix and the second by its inverse transpose. For a direct proof of the projective claim, normalize the images of a projective frame by a projective matrix. In affine coordinates with fixed line at infinity, preservation of all vertical and horizontal lines and the diagonal gives the form \((x,y)\mapsto(h(x),h(y))\), \(h(0)=0,h(1)=1\). Parallel translates of the diagonal yield additivity, so continuity gives identity. The transformed dual lines determine the second map. The Fourier change of variables therefore gives \(UT=T'U\) exactly, including the half-density weights.

Consequently the local operators \(U\) in the transport charts do patch together as a unitary intertwiner of the two global Laplacians. The one-dimensional smooth ground spaces are matched up to sign; the sign is positive since in every chart \(U\) preserves round fiber integrals and the volume square roots are positive. Now [CU](codim-one.md) applies locally through the determinant argument and the local calculation of [S4](small-dual.md). It forces the heat of basic functions to stay basic, contradicting cyclicity. This proves RK. \(\square\)

## 3. Checks of CO and the exceptional Fourier argument

I checked the microlocal mechanism in CO §§1–5, the sextic restrictions CS, the incidence obstruction CI and the classification steps CN and CR. The projective symbol exclusion S4 and the projective half-density lemma TR enter as separate inputs. The latter has the independent argument in [TRm](check-dual.md).

### 3.1. The one-dimensional vertical case

For the relation in (CO2) the projection to the entire source cotangent bundle uses the isometry property, not just absence of an operator kernel. At a fixed input box an \(O(1)\) bound for the semiclassical first derivative of the images permits the complement of a target frequency box to be made \(O(1/R)\) in **operator norm**. Compact covering of the finite shell is then legitimate. The length test follows by the compact spectral cutoff (CO3). The \(C^1\) phase approximation is made after simultaneous conjugation. The factor of \(h^{-1}\) in the difference of phases is absorbed by the kernel bound with one factor of scaled distance, so the approximation errors are uniform. The regular atlas used for this is the one on the common target, as in [Kapovitch–Lytchak](https://arxiv.org/pdf/2007.01325#page=2).

At a regular point, translating by all common horizontal covectors first recovers equality of the horizontal components and of the vertical norms. With one vertical dimension, scaling and those translations give the full tangent graph from one pair with nonzero vertical part. At a regular nonhorizontal radial arrival, Gauss's lemma recovers the last missing covector and its pairing with the horizontal ones; the calculation needs the vertical part of the radial arrival to be **nonzero**, not an unproved smooth extension of regular chart coordinates to singular points. The Baire argument supplies these arrivals densely for a dense set of centers. At every point of the resulting smooth local isometry, graph inclusion follows from closedness, so recentering can be done by taking limits even if the new center lies above a singular value. The continuation radius is uniform by compact injectivity radii. Finally the proper barrier in §5 has uniformly bounded Laplacian because all weights in the support of an overlapping family differ by a bounded amount. Equality of lifted heat columns and their separation on the cyclic source therefore give the finite covering. In particular a noncyclic target of the same dimension is permitted there. The independent circle argument in [FC](family.md) covers smooth submersions with both models cyclic. It is unnecessary to assume that all fibers over singular base values happen to be circles.

### 3.2. Sextics and incidence

Use the homogeneous extensions of degree \(-3/2\) and the unitary Fourier convention of CS. The gamma representation gives the eigenvalue \((-i)^l\) since the radial powers before and after the transform coincide. In transforming the differentiated equation, the derivative of the extra dual coordinate contributes one copy of \(P_j\), leaving \(1-1/4=3/4\) in (CO10). The pole of order six at a smooth generic point is nonzero unless the tangent lies on the other divisor. In the binary initial-form argument (CO11), if \(B\) has two or more roots, at least one multiplicity is not divisible by four since their sum is at most six. Its nontrivial scalar monodromy excludes every directional basis solution belonging to a different root, leaving no possible singularity at another root. This supplies the one-tangent argument also in the integral homogeneity case.

At an ordinary tangency the differential operator \(\partial_x\partial_z-\partial_y^2/4\) lowers the exponent \(\nu\) of \(xz-y^2\) with factor \(\nu(\lambda+\nu+1/2)\) on the indicated \(x^\lambda\) multiple. Iteration leaves the factor \((m-n)/4\) and no other vanishing factor. The weighted scaling retains the \(P_x\) term because replacing one \(X\)-derivative there costs zero transverse weight; dropping it would give an incorrect restriction. I recomputed the flex residuals at \(q=3,4,5,6\), obtaining
\[
            -7/576,\quad9/128,\quad-255261/640000,\quad416635/165888 .
\]
For the genus count, a real quartic without real points has odd genus since the genus deficits occur in conjugate pairs. The inequality \(2+2g\le3-g\) is impossible. A real sextic has even genus and \(4+2g\le10-g\), leaving zero or two. Equality at genus two gives only single-branch ordinary cusps, which would give smooth dual flexes. At genus zero the budget per conjugate representative is five. One branch of multiplicity three uses the entire ramification budget after conjugation. Its possible tangent orders four, five and six give respectively a dual flex, insufficient room for the remaining dual ramification, and a second multiplicity-three point after blowing up. For multiplicity two, a further smooth branch at the same point costs at least four, leaving at most one for the other representative, hence a forbidden ordinary cusp. Without such a branch there are exactly four unibranch singular points: two distinct smooth branches sharing a tangent at any further point cost at least two more per representative, unavailable. The hypothesis of [Koras–Palka's theorem](https://arxiv.org/pdf/1905.11376#page=1) is then met and gives degree five, excluding six.

For the common-axis calculation I expanded the series through \(b_5\) and recovered the three displayed polynomials with prefactors \(-1/(2048 s_3),-45/(8192s_3),-75/(65536s_3)\) respectively. Eliminating \(s_3\) leaves the two extra factors \(1095s_1^2-3131s_2\) and \(29913s_1^2-86813s_2\), which have different ratios. For the independent-axis exception the simplex substitution has determinant \((AB)^{-2}\), while the product \(u'v'w'=uvw/(AB)^2\), so the transformed density gets exactly \((AB)^{-1/2}\). Thus the exceptional pair really is Fourier dual.

The extra metric restriction in CI matters. At a rank-zero binary restriction a tangent pencil with square determinant \(c s^2\) has a common isotropic vector for its two quadratics: a kernel line of the \(t\)-coefficient works by the mixed coefficient identity if that matrix is nonzero, and otherwise one chooses an isotropic vector of the \(s\)-coefficient over the complex numbers. This justifies using every singular pair in the incidence calculation. In the even character the three subtracted squares remove the three restricted quartics, and then all diagonal coefficients have pairwise sums zero. For a mixed character the two restriction equations and the first variations at the other two pairs leave at most one free parameter. The displayed product of bilinears is a nonzero such element. I independently computed the adjugate vector for the three bilinears as
\[
 \big(x(a x^2+y^2+a t^2),\ y(a x^2+y^2+t^2),\ t(x^2+y^2+t^2)\big).
\]
After the three axis normalizations the mixed monomial discrepancy is \(-(a-1)^2 x^2y^2t^2/a\), exactly as claimed. The one-sided determinant would not suffice when the second model has larger dimension and only a weighted pushforward.

### 3.3. Nonround transport and the harmonic signs

In CN the passage from the round reference to the unknown probability preserves the half-density derivatives by conjugation. In particular the positivity needed to apply TR to an embedding follows by rotation averaging of the conditional square root, since this function goes to the constant \(1\). No global order preservation of the word map follows or is required. When lifting the dual operator across a finite covering, its intrinsic measure equals its metric probability by local isometry. This is exactly the input needed in CU.

For CR the number of symmetric operator families is four at angular type \(j\ge2\): scalar value, symbol trace and the two real parameters of the trace-free Hessian. The skew families have two real parameters, obtained by the two gradient orientations. In (CO14) the principal symbols of the two last symmetric families supply the weight-two plane. The null-vector Gaussian contraction for the toroidal field \(Z_v\) requires the cross-product linear form to pair with the middle power, so reduces all three degrees by one for the remaining triangle test. This yields \(j\le2l+d-1\), \(d\le j-1\) and opposite parities of \(d,j\). For any block that survives at least once, the resulting coefficient polynomial is nonzero except for finitely many indices. Thus its displacement sign is forced at every sufficiently high degree. In the even-only model an anticommuting coefficient annihilates the diagonal at all degrees, killing the \(A,B\) terms in the multiplication-parity polynomial. Every surviving anticommuting type then has displacement two active at all sufficiently large even starting degrees. The two- and four-step sign consequences in CR, including the appeal to the positive normalized ground state when replacing the intertwiner by \(U\), follow under the original global product hypothesis. The argument of §2 above explains the additional gluing required for the one-fiber variant.

## 4. A shear criterion from an abelian ideal

In the following sections the base hypothesis is as in RT. At a distinguished connected fiber use a Lie subalgebra \(\mathfrak g\) of the available vertical fields, assumed transitive in the infinitesimal sense: evaluations span the tangent space at every point. We require its generators to be available as in CT, with paired local fields for the two models extending them near the fiber. Brackets and horizontal conjugations are permitted. This gives the same pairing at any fiber after choosing a path and a smooth local family of nearby paths.

For a cyclic competitor the corresponding algebra acts faithfully on the distinguished target fiber and transitively on each of its connected components. Indeed the fiber unitary conjugates the half-density derivatives and their flows, and a derivative determines its vector field by its first-order term. Thus linear and Lie relations hold on both sides. By (CO7) every target vertical covector has a source partner of the same norm inducing the same evaluation functional. If the target covector kills all fields the corresponding source covector is zero by transitivity. This proves the evaluation rank at each point. In the compact transitive case §1.1 shows connectedness by the invariant probability. Below we give the additional arguments for the noncompact cases.

**Lemma RA.** On a two-dimensional connected source fiber, a nonzero abelian ideal \(\mathfrak a\subset\mathfrak g\) of dimension at least two suffices for marked cyclic rigidity, provided \(\mathfrak g\) is finite dimensional. In fact the proof of the rank-one distribution case only needs a finite-dimensional such ideal invariant under the generated flows.

**Proof.** Its rank is constant by transitivity, since the ideal is carried into itself by the adjoint actions of the flows. If the rank is two on the source, commuting flows act transitively and faithfully as a torus, so RT applies. Suppose the rank is one. The line of evaluation functionals in \(\mathfrak a^*\) gives a smooth map to projective space. It cannot be constant, since then its common kernel would be a nonzero subspace of fields vanishing everywhere. Its differential has rank one everywhere by flow equivariance and transitivity. At each source point one can therefore choose \(V,W\in\mathfrak a\) with \(V\ne0\) there, \(W=fV\) locally and \(df\ne0\) in the fiber, where \(Vf=0\) by commutativity.

The target distribution of \(\mathfrak a\) has constant rank on each component. At every match with a nonzero moment its rank is at least one, which is sufficient for the propagation argument. Rank two on a target component is impossible for the following reason. Its commuting fields act transitively there; therefore that component is a torus and its \(L^2\) space in half-density coordinates has pure point joint spectrum for these flows. In particular it supplies a nonzero joint character. By the fiber unitary the same nonzero character would occur on the source. This cannot happen: a joint character vector in \(L^2\) obeys \(\mathcal D_{V_i}u=i\lambda_i u\) distributionally. Locally write \(V_i=f_i V\) with \(Vf_i=0\), so on the support of the vector the functional \(\lambda\ne0\) must belong to the line of evaluations. The rank-one projective map has null fibers by the constant-rank theorem, ruling this out. Thus at any matched point where the moment is nonzero the target has rank exactly one, as needed.

Choose local product trivializations by paired horizontal transports and extend \(V,W\) by those same transports. Their paired fields \(V',W'\) then satisfy \(W'=f'V'\) near a matched point with \(\xi(V)\ne0\), because rank one holds on that target component, and \(V'f'=0\). The moment equalities force \(f(x)=f'(y)=c\). The field \(W-cV\) vanishes at \(x\), with derivative \(V\otimes df\) whose square is zero. The same holds at \(y\). The paired cotangent lifts of these flows preserve the relation of CO by conjugation with half-density pullbacks. Thus all translations
\[
       (\xi,\eta)\ \longmapsto\
       (\xi-t\xi(V)df,\ \eta-t\eta(V')df')
 \tag{RC1}
\]
are allowed at this pair. Here the differentials are total-space differentials of the locally transported ratios. The calculation only uses fields in open neighborhoods of the two points, hence base cutoffs and the transport extensions are sufficient.

Together with the common base translations and simultaneous scaling, (RC1) gives the full graph (CO5) of a linear isometry at every matched source covector with \(\xi(V)\ne0\). Indeed vertical rank two as a fiber dimension supplies two covector directions, one given by \(df\), the other by \(\xi\) modulo the horizontal part. They are independent since \(df(V)=0\) and \(\xi(V)\ne0\). The same coefficients on the target preserve every squared length, hence all Gram entries. The image covers the whole source by nonzero scaling and then closure for scaling tending to zero.

To propagate the isometry use the normal-ball proof of CO with one extra coordinate. For each base patch the covectors nonzero on the transported line form an open dense set. Use a countable collection of patches covering the base, so their union gives an open dense set in the total cotangent bundle. For a dense set of initial centers, a dense set of radial geodesics arrives in this set, by the same Baire argument as in CO. The exponential map comparison at such a center already preserves the base. Near a regular arrival, the moment ratio computed from its radial velocities also gives \(f=f'\circ\Psi\) throughout a neighborhood: the matched radial velocities remain nonzero on the chosen \(V,V'\). Thus \(d\Psi\) carries the additional covector as well as the base covectors. The remaining radial covector is identified by Gauss's lemma. Their Gram matrix is the one of the full isometry just obtained by (RC1) at the arrival. Consequently \(\Psi\) is an isometry there with the full graph property. Continuity, recentering, universal continuation and descent as in CO §§4–5 finish the proof. This use of regular arrivals does not require target connectedness in a fiber. \(\square\)

## 5. The noncompact simple action on a two-torus

**Lemma RL.** In the setting of §4, assume a transitive \(\mathfrak{sl}_2(\mathbb R)\) of available fields on the distinguished compact connected surface. Then every cyclic competitor is uniquely marked isometric. No assumption on the dimension of the base is needed.

### 5.1. The angular and radial coordinates of the action

The infinitesimal action integrates to the simply connected group covering \(SL(2,\mathbb R)\), by completeness on the compact surface and the [Lie–Palais theorem](https://www.fstg-marrakech.ac.ma/IGSseminar/archives/arxivabouqateb/abouqateb16.pdf). Use the same action convention on the competitor, where the algebra is transitive on each component by the source moment test. On any component the isotropy algebra is one-dimensional. Its line in \(\mathfrak{sl}_2\) must be nilpotent. Otherwise sending a point to its isotropy line would map the compact homogeneous surface onto the adjoint orbit of an elliptic or split semisimple line. Neither is compact: conjugating a nonzero semisimple element after making an off-diagonal entry nonzero by the diagonal one-parameter subgroup gives a projective limit at a nilpotent line, outside that orbit.

Choose an initial point whose stabilizer algebra is the strictly upper triangular line. The connected stabilizer is then the upper unipotent group. The simply connected group modulo that subgroup identifies with the universal cover of the punctured plane, by sending a matrix to its first column and lifting the polar angle. Explicitly the planar coordinates are
\[
                    e^t(\cos\theta,\sin\theta),\qquad
                    (\theta,t)\in\mathbb R^2 .
\]
This also follows directly by orthogonalizing the two columns: the positive length and lifted angular coordinate specify the coset and the remaining shear is unipotent. The full stabilizer normalizes the unipotent group, whose normalizer projects to the upper triangular subgroup. Its action on the right of these coordinates is by translations \((\theta,t)\mapsto(\theta+n\pi,t+s)\). The subgroup of such translations arising from the full stabilizer is discrete, and cocompact by compactness of the orbit. Thus the surface is a torus \(\mathbb R^2/\Lambda\) with
\[
       \Lambda=\langle (0,L),\ (m\pi,\beta)\rangle_\mathbb Z,
           \qquad L>0,\quad m\in\mathbb N .
\]
The same normalization of the stabilizer is possible separately on every target component since the nilpotent lines form one adjoint orbit.

Work in the flat probability coordinates for half-densities, conjugating by the appropriate positive weights. The infinitesimal angular rotation is \(\partial_\theta\). For the traceless diagonal generator \(\operatorname{diag}(1,-1)\) the field is \(\cos(2\theta)\partial_t-\sin(2\theta)\partial_\theta\); the symmetric off-diagonal generator gives \(\sin(2\theta)\partial_t+\cos(2\theta)\partial_\theta\). Their half-density derivatives combine to
\[
          D_\pm=e^{\pm 2i\theta}(\partial_t\pm i\partial_\theta-1).
\]
For a normalized Fourier mode \(e_{\ell,\nu}=\exp(i\ell\theta+i\nu t)\) in the dual lattice \(\Lambda^*\), \(D_+\) shifts \(\ell\) by two with coefficient \(i\nu-\ell-1\), and \(D_-D_+\) has eigenvalue \(-\nu^2-(\ell+1)^2\). Thus the normalized fiber unitary \(S\) preserves each pair \((\ell,\nu^2)\). The pair \((0,0)\) has one eigenvector per component, proving that the target fiber is connected. Also \(L\) and \(m\) agree, by the smallest positive absolute radial frequency and the angular spacing when \(\nu=0\). The skew period \(\beta\) has not yet been identified.

### 5.2. A polynomial constraint on the reflected frequencies

For \(\nu\ne0\) write
\[
          S e_{\ell,\nu}
             =a_{\ell,\nu}e'_{\ell,\nu}
                   + b_{\ell,\nu}e'_{\ell,-\nu},
\]
with a coefficient zero when the corresponding mode does not occur. Consecutive coefficients satisfy
\[
      a_{\ell+2,\nu}=a_{\ell,\nu},\qquad
      b_{\ell+2,\nu}=b_{\ell,\nu}
                   \frac{\ell+1+i\nu}{\ell+1-i\nu},\qquad
      |a_{\ell,\nu}|^2+|b_{\ell,\nu}|^2=1 .
 \tag{RC2}
\]
These follow immediately by intertwining \(D_+\). In particular the moduli are unchanged along each angular progression of spacing two, even before matching the two lattices.

Among all transported vertical operators of §1.1, choose an active shift \(n=(d,c)\) of the principal symbols with \(c\ne0\). Such a shift exists, since otherwise every transported metric would admit the common nontrivial radial translations, contrary to cyclicity. Write \(p(\ell,\nu)\) for the resulting polynomial entry, of degree two. In the target use the reflected shift \((d,-c)\) and write \(p^-(\ell,\nu)=p'_{(d,-c)}(\ell,-\nu)\), with zero polynomial if this shift is unavailable.

We claim
\[
              \sup_{\ell:(\ell,\nu)\in\Lambda^*}
                                   |b_{\ell,\nu}|\longrightarrow0
                            \qquad (|\nu|\to\infty).
 \tag{RC3}
\]
Suppose a sequence of progressions violates this. By reality take \(\nu\to+\infty\) and a positive lower bound on \(|b_{\ell,\nu}|\) along each selected progression, for all its \(\ell\). The reflected component of the transported operator intertwining gives
\[
        p(\ell,\nu)b_{\ell+d,\nu+c}
                   =p^-(\ell,\nu)b_{\ell,\nu}
                          +O_N(\nu^{-N}),\qquad |\ell|\le C\nu ,
 \tag{RC4}
\]
for every \(C,N\), with all errors uniform on that window. Indeed the only other source and target entries have radial shifts of size \(2\nu+O(1)\). Fourier coefficients of smooth differential operators decay faster than any power in the shift, with at most quadratic input growth. The convention for absent labels is harmless: if the reflected target output is absent, the first coefficient on the left is zero and the main term on the right must also vanish on this input. The same estimate holds on all progressions with no lower bound assumption.

The **direct** output equation, with the same absent-label conventions, is
\[
          p(\ell,\nu)a_{\ell+d,\nu+c}
               =p'_{(d,c)}(\ell,\nu)a_{\ell,\nu}+O_N(\nu^{-N}).
\]
We exclude a missing reflected principal coefficient using the inverse intertwining. A test on the direct source output from a reflected target input gives
\[
          p(\ell,\nu)\overline{b_{\ell,\nu}}
                   =p^-(\ell,\nu)\overline{b_{\ell+d,\nu+c}}
                         +O_N(\nu^{-N}) .
 \tag{RC5}
\]
The reflected target input exists on the selected progression. Its only other preimage is at opposite radial frequency, and the other target output has the same high shift as above. For \(\ell/\nu\) in an interval where the top homogeneous part of \(p\) does not vanish on \((\ell/\nu,1)\), (RC5) forces \(p^-\) to have degree two and \(|b_{\ell+d,\nu+c}|\) bounded below, with all modes needed in (RC4)–(RC5) present.

Compare (RC5) at \(\ell\) and \(\ell+2\), using (RC2). Clearing denominators yields, as a rational identity in independent variables \(l,v\),
\[
       \frac{R(l+2,v)}{R(l,v)}
          =\frac{(l+d+1+i(v+c))(l+1-iv)}
                  {(l+d+1-i(v+c))(l+1+iv)},\qquad
                R(l,v)=\frac{p^-(l,v)}{p(l,v)} .
 \tag{RC6}
\]
To check the sign one may instead use (RC4), where the ratio is \(b_{\ell+d,\nu+c}/b_{\ell,\nu}\). To justify the exact rational identity, after cross multiplication the polynomial difference is \(O_N(\nu^{-N})\) along the selected progressions throughout the chosen angular interval, by the lower bounds and the two adjacent equations. A nonzero polynomial is impossible: divide by its top power of \(\nu\) and approximate any slope in the interval by progression points, whose scaled mesh tends to zero. Its leading homogeneous restriction would vanish on the whole interval.

The identity (RC6) is impossible for real \(c\ne0\). In a multiplicative difference \(R(l+2,v)/R(l,v)\), the total signed multiplicity on each orbit of irreducible factors under \(l\mapsto l+2\) must be zero, by finite support of the divisor. But the two factors with \(+iv\) on the right have constants differing by \(d+ic\), not an even integer, and factors with \(-iv\) lie on different orbits. This contradiction proves (RC3).

### 5.3. Identification after removing the reflected tail

By (RC3) every source label with sufficiently large positive radial component must occur as a direct target label. Hence \(\Lambda^*\subset(\Lambda')^*\), by writing any label as a difference of two such large labels. The lattices have equal covolume by equality of \(L,m\), so are equal. Now the direct output equation is valid for every fixed shift \(n=(d,c)\) and every transported operator. With \(r_n=p'_n/p_n\) for an active principal shift, it gives on any interval of slopes avoiding the roots of the leading source coefficient
\[
                r_n(\ell,\nu)
                 =\frac{a_{\ell+d,\nu+c}}{a_{\ell,\nu}}
                              +O_N(\nu^{-N}),\qquad \nu\to+\infty.
\]
The leading quotient has modulus one and is constant: along any one progression on the input at each large radial frequency the right side, apart from the error, is independent of \(\ell\) by (RC2). The scaled progression approaches every slope, so every leading value is the same. This also proves consistency when a shift is used in different operators. For an inactive source shift the same direct identity excludes a nonzero degree-two target term. Following finite chains of shifts with generic slopes gives the character identities by telescoping; there are only finitely many roots to avoid in any given chain. The common character on the active lattice gives a translation on the torus, exactly as in RT. Hence all transported metrics match and the globalization of §1.3 proves RL. \(\square\)

## 6. Every finite-dimensional transitive vertical algebra on a surface

**Theorem RF.** Suppose a cyclic source as in RT has two-dimensional connected fibers and base dimension at most two. If the available vertical fields contain **any finite-dimensional transitive Lie algebra on one fiber**, every cyclic ordinary competitor is uniquely marked isometric to the source. The connection itself need not take values in that algebra. In particular any cyclic four-dimensional counterexample with a regular smooth rank-two base and connected fibers must avoid every such transitive subalgebra.

**Proof.** Use the actual Lie algebra \(\mathfrak g\) of vector fields, so the action is infinitesimally faithful. Every ideal has constant evaluation rank, because it is invariant under the flows of \(\mathfrak g\) and these act transitively.

First suppose \(\mathfrak g\) has nonzero solvable radical. The final nonzero derived algebra of the radical gives an abelian ideal. An ideal of dimension at least two is covered by RA. Otherwise let \(\mathbb R V\) be a one-dimensional ideal, so \(V\) is nowhere zero. Its centralizer \(\mathfrak b\) is an ideal of codimension at most one, the kernel of the action on \(\mathbb R V\). If \(\mathfrak b\) has rank one, all its fields are multiples of \(V\) constant along \(V\), hence commute. If its dimension is at least two, again use RA. In the remaining case \(\mathfrak g\) is two-dimensional with a global frame \(V,W\) and \([W,V]=c V\). The divergence of \(W\) in the volume of that frame is the constant \(-c\); its integral is zero, so \(c=0\). This gives RT.

Suppose instead \(\mathfrak b\) has rank two. The sum of squares of a fixed basis of \(\mathfrak b\) is a positive cometric preserved by \(V\). The closure of its flow in the compact isometry group is a torus, commuting with the transitive \(\mathfrak b\)-action. Hence the stabilizers of this effective torus are identical everywhere and trivial. A two-torus is handled by RT including its smooth-closure version. Otherwise we have a free circle, and the transitive \(\mathfrak b\) descends to a finite-dimensional transitive algebra on the quotient circle.

We record why that circle algebra contains a nowhere vanishing field. No nonzero field can vanish to all orders at one point. The subspace of fields flat there is an ideal by the bracket formula, so is flow invariant by finite dimensionality and must vanish everywhere by transitivity. Thus the maximum vanishing order at a point is finite and by transitivity independent of the point. If the maximum \(d\) were at least three, bracketing a field of order \(d\) with a nonvanishing field gives order \(d-1\); bracketing these two higher-order fields gives order \(2d-2>d\), impossible. If the maximum is two, take a field attaining it. Its adjoint is nilpotent since it strictly increases the order of all jets at that point. It cannot have a simple zero elsewhere: the adjoint at a simple zero acts with a nonzero eigenvalue on the one-dimensional evaluation quotient. Hence all its zeros are double and its sign is constant. A finite sum of translates under flows is strictly positive, by transitivity and compactness. If the maximum is at most one, the algebra has dimension at most two by injectivity of the first jet. In the nonabelian two-dimensional case its derived line is a nowhere vanishing ideal. In an abelian transitive algebra every nonzero field is nowhere vanishing. This proves the circle assertion. Lift the nowhere vanishing field to an element of \(\mathfrak b\); it commutes with \(V\) and is everywhere independent of it, giving RT.

It remains to handle semisimple \(\mathfrak g\). Use the [Cartan decomposition of a real semisimple Lie algebra](https://www.math.nthu.edu.tw/~chuah/Notes1.pdf#page=14) as \(\mathfrak k+\mathfrak p\), with Killing form negative on \(\mathfrak k\), positive on \(\mathfrak p\). If \([\mathfrak k,\mathfrak k]\ne0\) we have a nonzero compact semisimple algebra. Its simply connected compact group acts by completeness. A one-dimensional compact orbit cannot be moved nontrivially by a connected semisimple compact group, by averaging the orbit metric and using the circle isometry group. There must be a two-dimensional orbit, both open and closed, giving RK.

If \(\mathfrak k\) is abelian, \(\mathfrak p\) splits orthogonally into two-dimensional rotation planes and fixed lines for its skew actions. A fixed line would be central by Killing invariance and \([\mathfrak p,\mathfrak p]\subset\mathfrak k\). Different rotation planes commute, since the bracket paired with any \(\mathfrak k\)-element vanishes by the same invariance. For a plane \(P\), its bracket line \([P,P]\subset\mathfrak k\) is nonzero, acts only on \(P\) by Jacobi, and acts nontrivially there by nondegeneracy of the negative Killing form on that line. Thus \(P+[P,P]\) is a three-dimensional simple noncompact algebra, isomorphic to \(\mathfrak{sl}_2(\mathbb R)\) by rescaling the plane and rotation basis. The orthogonal complement of these lines in \(\mathfrak k\) acts trivially and is central. Hence the whole algebra is a sum of commuting copies of \(\mathfrak{sl}_2(\mathbb R)\).

If any factor has rank two use RL. Otherwise the isotropy algebra in every factor at any point has dimension two and cannot contain an elliptic generator: its adjoint is a nonzero rotation on the two-dimensional complement of the elliptic line and therefore cannot preserve a two-plane containing that line. Fix one elliptic generator in each factor. They give commuting nowhere vanishing fields. Choose two factors whose evaluations span the surface at some point, possible by transitivity. Their chosen fields are independent everywhere since the factor ranks and the rank of their ideal sum are constant. This yields RT, completing the proof. \(\square\)

RF treats cyclic competitors and does not cover arbitrary nontransitive transport or infinite-dimensional algebras with no transitive finite-dimensional subalgebra. The one-dimensional-base, three-dimensional-fiber torus case is covered by RT, with no corresponding general three-dimensional-fiber assertion.

## 7. Open cotangent orbits force rigidity even for infinite-dimensional algebras

The following observation avoids classifying infinite-dimensional transitive subalgebras of surface fields. Two different fiber directions on a common cotangent orbit impose a finite-type differential system. Its local solution dimension is at most eight.

For this and the next section use the full space of **paired** smooth vertical fields: their two half-density derivatives intertwine under the global word unitary. It contains the paired bracket and transport fields, is closed under brackets, and is preserved by paired vertical flows and paired horizontal transports, by the flow identities of CT. Local fields can be used with common base cutoffs. At the distinguished source fiber let \(\mathfrak g\) be the space of restrictions of all these fields. A zero restriction on one member gives a zero restriction on the other by fiberwise unitarity. The paired vertical algebras are therefore identified. In the hypotheses below it suffices to have the stated rank for a subspace of the available fields on the source. Any additional paired fields can only increase the rank.

**Theorem RO.** Assume the setting of RF except for finite dimensionality. Suppose \(\mathfrak g\) is transitive on the distinguished surface \(Y\), and at some \(\lambda=(x,\xi)\in T^*Y\setminus0\) the infinitesimal cotangent lifts of its fields span the four-dimensional tangent space of \(T^*Y\). Then every cyclic competitor is uniquely marked isometric. Equivalently the first derivatives of fields vanishing at \(x\), transposed and applied to the one covector \(\xi\), span \(T_x^*Y\). Thus if this rank holds for even one covector and the connected source fiber is homogeneous under the available fields, the dimension-four ambiguity is excluded.

### 7.1. Two line fields

Choose a partner \(\lambda'=(y,\eta)\) by CO1 with zero horizontal components. Write \(m_V(x,\xi)=\xi(V_x)\) on the vertical cotangent bundle and similarly \(m'_V\) for the paired field. The corresponding Hamiltonian fields are the infinitesimal cotangent lifts. At the matched pair
\[
                  m_V=m'_V,\qquad m_{[V,W]}=m'_{[V,W]} .
\]
Their pairwise symplectic products are therefore identical, since these products give the bracket moments up to a common sign. Take four fields whose Hamiltonians span at \(\lambda\). Their paired fields span at \(\lambda'\) by nondegeneracy of this matrix. Composing the four cotangent flows from the chosen pair gives local charts at both points, by the inverse function theorem. The resulting map \(\Psi\) between open parts of the two cotangent bundles intertwines all the moments, since the relation is invariant under the paired flows. This last assertion applies after restriction to vertical covectors: a total cotangent lift may introduce horizontal components, but their removal by paired base translations preserves the match and the vertical restrictions.

The map \(\Psi\) is symplectic throughout a smaller neighborhood. Indeed the four moment functions are local coordinates on both sides by independence of their Hamiltonian fields. The equalities of all their Poisson brackets at matching points give the symplectic assertion. Local scaling of covectors is intertwined by the same coordinates and homogeneity of the moments. Therefore the Euler fields correspond, the canonical one-forms correspond by contraction with the symplectic forms, and on the local space of rays the induced map is contact. Here that space is three-dimensional; in a cotangent slope chart its contact plane has equation \(dy-p\,dx=0\).

Consider on this local space the vertical line fields of the two ray projections, identified by the contact map. Both lines are in the contact plane. If they are distinct anywhere, shrink to an open set of distinct lines with nonvanishing local generators \(X,Y\). Then \(Z=[X,Y]\) is transverse to their span by the contact condition. Use a smooth local section of the positive rays to represent a degree-one homogeneous function by a scalar \(u\). Each moment \(m_V\) is linear along cotangent fibers for **both** projections. Consequently it satisfies two linear equations
\[
                             X^2 u=a X u+b u,\qquad
                             Y^2 u=c Y u+d u
 \tag{RC7}
\]
with smooth coefficients independent of the moment. For example along a slope coordinate the function has the form \(w(p)(A+Bp)\) for a fixed smooth nonzero scale \(w\) and coefficients constant on that ray fiber. These two independent functions solve the same monic second-order equation along the slope. Changing the generator preserves the stated form.

### 7.2. Finite type of (RC7)

Give \(X,Y\) weight one, \(Z\) weight two and functions weight zero. In leading weight, commutations give the Heisenberg relation \(XY-YX=Z\) with \(Z\) central, since \([X,Z],[Y,Z]\) are ordinary fields of weight at most two. Differentiating a coefficient also contributes only lower weight in such a commutation. In the associated graded system on a formal solution vector \(u\), \(X^2u=Y^2u=0\). It follows that
\[
   X^2Y u=2ZXu,\qquad 2ZXYu=Z^2u,\qquad
                    Z^2Xu=Z^2Yu=Z^3u=0 .
\]
For the second identity commute \(Y^2X^2u\) into the order \(X,Y,Z\), giving \(-4ZXYu+2Z^2u=0\). Applying \(X,Y\) in turn gives the two third identities, and their commutator gives the last. Thus every word reduces, by ordering the letters and then these identities, to a linear combination of
\[
               1,\quad X,\quad Y,\quad XY,\quad Z,\quad
                                     ZX,\quad ZY,\quad Z^2
 \tag{RC8}
\]
on \(u\), modulo lower weight. In the actual smooth system the lower-weight terms are linear in derivatives of \(u\), with fixed smooth coefficient functions. Induction on the weight gives exact reduction to (RC8), with smooth coefficients. Equivalently one can apply each displayed commutation identity with its discarded lower-weight remainder and repeat until there are no unreduced words. Hence the eight-vector of derivatives (RC8) satisfies a first-order linear system along the frame \(X,Y,Z\). Its value at one point determines the solution on a connected neighborhood by ordinary differential uniqueness along paths. The local space of solutions has dimension at most eight.

The restriction of the moment space to this neighborhood determines the original vector fields on an open patch of the source surface: a linear functional on a two-plane is determined by values on any open interval of rays there. Therefore the space of restrictions of \(\mathfrak g\) to that patch has dimension at most eight. Conjugate the patch by the transitive generated flows and cover the compact surface by finitely many translates. All restriction spaces have the same dimension because \(\mathfrak g\) is invariant under these conjugations. The global algebra is consequently finite dimensional. Apply RF.

### 7.3. Coincident lines

Otherwise the two ray projections have the same local vertical lines. In a small cotangent neighborhood \(\Psi\) then covers a local diffeomorphism of the two surfaces, since it carries the radial direction as well. Thus the moments at a given pair of points match on an open set of cotangent directions. Below we explain why this already suffices for global descent; connectedness or transitivity of the target as a single orbit on the chosen fiber is not required.

Here is a globalization principle, which we also use when the rank drops in §8.

**Lemma RG.** Suppose the paired vertical algebras are transitive in the infinitesimal sense on the fibers, and there is one pair of points \(x,y\) in corresponding fibers such that
\[
          V_x\longmapsto V'_y
 \tag{RC9}
\]
is a well-defined linear isomorphism for **all** the paired vertical fields, with an open set of matched vertical covectors at this fixed pair. Then the equal-dimensional cyclic models are uniquely marked isometric.

**Proof.** The covector identifications necessarily agree with the dual rule of (RC9), by equality of moments. Norm equality on an open set makes this linear isomorphism an isometry by the quadratic polynomial identity. Extend it to horizontal vectors by the common base differential. Apply paired flows of all vertical fields and of all horizontal lifts, including time-dependent ones. At each pair of endpoints (RC9) persists since conjugating a vertical field by those flows preserves the paired family. The open set of matched vertical covectors persists too, by the fiber diffeomorphisms and removal of any horizontal parts by base translations. Thus the isometry conclusion holds at every transported pair.

For detail on continuation, take the closure of the orbit of the point pair in the compact fiber product. At every limit point (RC9) holds with an isometric identification: take a limit of the isometries in local frames and use continuity of every paired evaluation. The closure is invariant under all the paired flows. At each pair in this closure choose a finite list of vertical fields and horizontal lifts giving a basis. Composing their local flows gives two smooth local charts with the same time parameters. The paired chart relation is an isometry. Indeed each coordinate derivative is a paired field pushed through the subsequent flows. It still intertwines half-density derivatives by conjugation. It projects to the same base field on the two sides, so after subtracting the common horizontal lift its two vertical parts belong to the family used in (RC9). Thus all derivatives correspond by the isometry just obtained at the transported point. The normal coordinate radii may be chosen uniformly positive by compactness of the closure and smooth dependence of these charts on their starting points. At overlaps the isometric germ is unique from its value and derivative: the latter is fixed by (RC9) and the horizontal identification. Continue and descend on the universal covers as in CO §§4–5. The resulting covering is one-sheeted by cyclicity on both sides, proving RG. \(\square\)

In the coincident-line case of RO the common projection of cotangent rays identifies \(E_x=E'_y\) at the chosen points, where \(E_x\) denotes the plane of all evaluation functionals on the common field space as in CT. Indeed all moment values on an open subset of \(T^*_xY\) then belong to \(E'_y\) and span \(E_x\). The two planes have equal dimension by transitivity. This proves (RC9) and supplies exactly the open set required in RG. Hence RO follows. \(\square\)

## 8. All transitive surface transport algebras

**Theorem RA2.** In RF one can drop the finite-dimensionality hypothesis entirely. Suppose the connected two-dimensional fiber at one basepoint has tangent spaces spanned everywhere by the available vertical fields of CT, with base dimension at most two and the common base multiplier assumption of RT. Then every cyclic smooth competitor is uniquely marked isometric. In particular an ambiguity in four dimensions with a regular rank-two base and connected fibers would have to lack transitive infinitesimal vertical transport.

**Proof.** Use the full paired algebra of §7. Suppose the open cotangent case has been excluded. At each point the derivatives of fields vanishing there form a subspace \(D_x\subset\operatorname{End}(T_xY)\). If \(D_x=0\) everywhere then the algebra has dimension at most two. Indeed the derivative of any field at a point is determined linearly by its value. The coefficient functions in this first-order system are smooth by choosing a local frame among the fields. Along paths a field is thus determined by one evaluation, and RF applies. That case aside, \(D_x\ne0\) everywhere by transitivity and conjugacy. At every \(x\) and generic \(\xi\ne0\), the span of \(A^\top\xi\), \(A\in D_x\), therefore has dimension exactly one. The rank of the simultaneous moment map
\[
                 (x,\xi)\longmapsto(\xi(V_x))_{V\in\mathfrak g}
\]
is three there, since its differentials are symplectic duals of the lifted fields. Its rank is at most three everywhere by the exclusion of RO. On projectivized covectors the rank of its projective version is consequently two on an open dense set, at most two everywhere. Rank in these statements means the maximum obtained by finitely many coordinate differentials. Invariance of that rank under paired flows follows directly by the invertible change of field labels under conjugation.

The two **images** of projective moments coincide since the relation has partners from both sides with identical evaluations. The target has no rank-three patch in projective variables. Otherwise some three ratios of target moments would have an open image there, whereas on the source they have a null image by Sard's theorem. Use the same denominator moment, nonzero on each domain under consideration. Every target point on a component admits the necessary evaluation rank on vertical covectors by (CO7).

Choose a nonempty source patch of projective rank two. In a chart with denominator \(m_{V_0}\ne0\), use two ratios \(r_i=m_{V_i}/m_{V_0}\), \(i=1,2\), giving a submersion there. Complete them to product coordinates \((r_1,r_2,t)\) in a smaller box. Every ratio \(f_V=m_V/m_{V_0}\) is a smooth function of the first two coordinates alone on that box, since adding it does not increase the rank. We can ensure that the infinitesimal cotangent action projects to a nonzero direction **on the projective line over its own point**, using fields vanishing at the point. Here is the check. If every \(A^\top\xi\) is proportional to \(\xi\) for every \(\xi\), every \(A\in D_x\) is scalar. In that case all \(D_x\) are scalar by transitivity, and the algebra is finite dimensional. In fact a field vanishing with first derivative zero at a point has second derivative zero there by the first prolongation: a symmetric bilinear map \(B\) with \(B(u,v)=\lambda(u)v\) is zero in dimension two. To justify applying this at a point, locally subtract the linear combination of a fixed field frame giving the value, and write the first derivative as a smooth linear function of the value plus a scalar times the identity. Differentiate this formula at a point where the value and first derivative vanish. The second derivatives are therefore linear functions of the first jet of the field in local coordinates. A smooth linear rule follows by choosing a local basis for the attained first jets, whose dimension is constant by transitivity. Along paths the first jets satisfy a closed linear system, proving finite dimensionality. Otherwise the vectors \(\xi,A^\top\xi\) are independent for an open dense set of covectors at each point. Choose the patch inside this latter open set.

To obtain a common smooth moment image patch with **actual matches**, work with a source section over a small closed disk of \(r=(r_1,r_2)\)-values in the preceding box. Choose unit representatives of its rays continuously. Match these by the compact unit-vertical relation. The target denominator is bounded away from zero by equality with the source denominator. Target critical values of the two chosen ratios form a meager null subset of the disk, by Sard and compact exhaustion. Cover the remaining target domain by countably many compact subboxes inside open rank-two product charts, in which the ratios again depend only on \(r\). For each compact subbox the values of \(r\) admitting a matched target representative there form a closed set by compactness and closedness of the relation. Baire gives one such subbox for an open subdisk. On this subdisk every ratio function agrees in the two product charts, since there is a match for each \(r\), and the functions depend only on \(r\). No differentiable selection of the matching relation is being assumed.

At any matched pair on this subdisk the source and target projective lines over their respective fixed surface points determine straight directions in the \(r\)-plane. Indeed varying the covector with \(m_{V_0}=1\) is an affine line, and the coordinates \(r_1,r_2\) there are linear evaluations. Its projected direction is nonzero: otherwise all ratios would have zero derivative along the projective fiber since they depend only on \(r\), contradicting injectivity of evaluation on cotangent planes.

If these two directions coincide at even one matched pair, the two moment planes \(E_x,E'_y\) coincide. They are generated by a common evaluation with \(m_{V_0}=1\) and the common derivative of all the functions \(f_V(r)\) in that straight direction. Thus (RC9) is well defined. By the choice of the source patch, a field vanishing at \(x\) has derivative moving the chosen covector nonradially. Its target counterpart vanishes at \(y\) by (RC9). Paired flow by this field and simultaneous scaling therefore generate an open set of matched vertical covectors at that fixed pair. Apply RG.

If at a matched pair the two directions differ, choose smooth local sections of the two product charts passing through that pair. They need not continue to be matched. Their directed line tangents now give two independent smooth fields \(X,Y\) on a smaller common disk of \(r\)-values. Every smooth ratio \(f_V\) is affine along a straight line with the indicated tangent through each point of the disk, separately for either section: use the affine variation of the corresponding covector normalized by \(m_{V_0}=1\). Thus its ordinary coordinate Hessian satisfies
\[
               \operatorname{Hess} f_V(X,X)=
               \operatorname{Hess} f_V(Y,Y)=0 .
\]
These equations have local solution dimension at most four. Indeed they reduce \(X^2,Y^2\) on solutions to first derivatives and \([X,Y]\) is first order in the same frame. Reordering letters and reducing by induction on ordinary order expresses all derivatives in terms of \(1,X,Y,XY\). Along paths the four-vector of these values solves a first-order linear system, so is determined at one point. Hence all the moment ratios together have finite-dimensional span on the smaller disk. In the full corresponding source product box this determines the restrictions of the original fields to an open surface patch, since at each point the box contains an open set of covector directions and the denominator is fixed. As in §7.2, finitely many translates cover the surface and preserve the full paired field algebra. Thus the algebra is finite dimensional. Apply RF. This finishes RA2. \(\square\)

The distinction between one and two invisible dimensions is now narrower. In codimension one the metric argument of CO needs no vertical transitivity, while in codimension two this proof needs transitivity but no finite-dimensionality, roundness, compactness of the action, three-point interpolation property or prescribed fiber representation.
