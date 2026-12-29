# HH. Horizontal determinant audit and finite coordinates through the singular set

**Verdict.** [Theorem H](lead_horizontal.md) and [Theorem AQ](lead_analytic.md) pass under their stated hypotheses. Taking a power of the determinant yields a genuine saving per copy. The semiclassical propagation acts on the full manifold and needs no pseudodifferential structure on the reached subspace. The universal-cover extension in AQ uses simple connectedness of both source and target. I give the details in Sections 1–3. Sections 4–6 strengthen the singular-fiber recovery in AQ: a finite tuple of actual propagated half words at one fixed positive step suffices to separate all finite-group orbits, and gives analytic local quotient coordinates with a quantitative inverse bound.

## 1. Why the determinant powers work

Use \(K=K_f\), \(N=K+1\), \(D_j=\operatorname{ad}_L^j M_f\), \(p=lN(N-1)\), \(h=(1+\lambda)^{-1/2}\). Work at a single frame vector \(w\) of energy \(\lambda\). A degree at most \(K\) polynomial that vanishes on the occupied scaled differences \(h(\mu-\lambda)\) provides a common null column combination in all \(N\) rows, when the entries act on \(w\). Set \(C_j=h^j D_j\). The column rotation in H uses numbers constant on the manifold, with magnitudes at most one. Its dependence on the selected vector causes no extra commutators. The row-ordered determinant is alternating multilinear in the columns even in the noncommutative operator algebra, since swapping two equal columns pairs permutations giving identical factors in exactly the same order. Thus the rotated determinant changes by a scalar sign. Before rotating, every term of its \(l\)-th power has the same scalar factor \(h^p\).

For clarity, write one term after rotation as
\[
                R_0 A_1 R_1 A_2\cdots A_l R_l ,
\]
where \(A_iw=0\) is the designated entry in the \(i\)-th copy, and the \(R_i\) are the intervening products, possibly identities. Define \(B_l=[A_l,R_l]\) and \(B_j=[A_j,R_j B_{j+1}]\) for \(1\le j<l\). The original term on \(w\) equals \(R_0B_1w\). This identity uses only that \(A_j w=0\), never that it kills an arbitrary descendant of \(w\). Each \(C_j\) is a power \(h^j\) times a scalar differential operator of order at most \(j\). In the expansion of \(B_i\), each monomial with scalar power \(h^a\) has differential order at most \(a-(l-i+1)\), by repeated use of the one-order loss under scalar commutation. A negative order means that term is zero. The finite lists and coefficient bounds are independent of \(w\). It follows by the eigenfunction Sobolev estimate, also for terms with different \(a\), that \(R_0 B_1 w\) has norm \(O(h^l)\|w\|\). This proves (H1) by Parseval on each reached eigenspace and the ambient upper Weyl estimate. No product of separate inequalities on different vectors is needed.

## 2. Ambient propagation on a proper reached space

Each \(e^{iRu}\) has norm one in probability volume and lies in the complexification of the reached space by uniform polynomial approximation. The unitary group \(U_\hbar(t)=\exp(-it\hbar L/2)\), with \(\hbar=R^{-1}\), preserves the reached space and all energy cutoffs and Sobolev norms. For fixed \(A\) the part below \(AR^2\) contributes \(O_A(R^{d/2-l})\) to \(\|\hbar^p P_N U_\hbar(t)e^{iRu}\|\). The part above contributes \(O(1/A)\) because \(p\) is even and the \(H^{p+2}\) norm of the initial wave is \(O(R^{p+2})\). The constants in these two bounds are uniform in \(t\). First passing to large \(R\), then using arbitrarily large \(A\), proves convergence to zero. The two parameters here test differential operators at the same fixed observation model.

The compact-test version of Egorov used in (H2) is also stated in [Anantharaman, Koch and Nonnenmacher, Theorem 1.1](https://arxiv.org/pdf/0704.1564#page=2), with their nonpositive Laplacian corresponding to \(-L\) here. This supplies a separately accessible reference for the sign and flow normalization. The compact phase-symbol calculus used for fixed times is independent of the extra dynamical hypotheses in the entropy applications of that paper. In fact differentiating \(U_\hbar(-s)\operatorname{Op}_\hbar(b\circ G^{t-s})U_\hbar(s)\) gives operator norm \(O_t(\hbar)\), because the leading derivative and Hamiltonian commutator cancel. All symbols remain compact in cotangent variables for a bounded time interval, since the energy of the geodesic flow is constant. On the initial wave the diagonal stationary-phase evaluation yields \(b(x,du_x)\), integrated against probability volume. Thus the sign in H is the forward flow \(G^t\) for the generator \(|\xi|^2/2\).

The potentially unbounded operator \(\hbar^p P_N\) is used **to the right** of a compact-momentum observable. In a local quantization, integrating derivatives by parts against the compact-frequency kernel gives principal symbol \(b\sigma_p(P_N)\) and an \(O(\hbar)\) remainder bounded on \(L^2\). Indeed the remaining amplitudes have uniformly bounded derivatives and common compact momentum support, so integration by parts in momentum gives \(O(\hbar^{-d}(1+|x-y|/\hbar)^{-d-1})\) kernel bounds before the extra factor \(\hbar\). Partitioning coordinates and operators contributes only lower-order terms. No estimate for the full unlocalized differential operator on arbitrary \(L^2\) vectors is required. Neither the test operator nor its symbol has to preserve the reached space.

At every fixed time choose \(b\) equal to the conjugate of the principal symbol on the propagated phase graph, cutting off smoothly outside a compact neighborhood. Vanishing of the resulting integral of squared modulus implies pointwise vanishing on the whole graph by continuity and full support. A horizontal direction at a singular point is the gradient of a fixed real linear combination from the algebra. It therefore receives exactly the same argument as one at a regular point. The symbol of the determinant power is a nonzero scalar times the \(l\)-th power of the geodesic derivative Hankel determinant, since the total derivative index in each unrotated determinant term is \(N(N-1)\). Its vanishing for all times gives the global recurrence as in [DR](../dcet2/duality_record.md). No assertion that horizontal directions themselves remain horizontal at a rank change enters this proof.

For the transverse rank conclusion, the local map \(u\circ\exp_x|_{E_x}\) at a maximal-rank point has invertible differential at zero. Local functions with differentials in the span of \(du_i\) are constant on the connected small slices in complementary coordinates. Thus a polynomial relation on that exponential slice propagates to an open patch. All algebra elements are finite spectral sums, so continuation as in [V](lead_valence.md) is justified. The algebraic Jacobian argument needs only that a tuple of \(e+1\) such functions have smooth image of zero \((e+1)\)-dimensional measure, which follows by Sard even when \(e<d\). A binary expression of positive cost can have its cost-zero subexpressions removed by linearity and the zero gradient of constants. Thus the filtration cost bound in H accounts correctly for the number of multiplications and gradient products. These checks verify all three assertions.

## 3. Analyticity and the universal-cover sheets

Radial analyticity in [AQ](lead_analytic.md) applies at **every** origin because its hypothesis is full gradient rank somewhere and [V](lead_valence.md) gives finite exponential expansions along every geodesic, including those tangent to singular sets. This is stronger than the horizontal conclusion of H on its own. The multivariate Chebyshev estimate is valid. In a real box of simultaneous boundedness of the homogeneous Taylor terms from Baire's theorem, coefficients in the tensor cosine basis are bounded by \(2^d m\). There are at most \((j+1)^d\) coefficients for the degree-\(j\) term, absorbed by the exponential majorant. Affine rescaling of the box does not need to preserve the origin. The exponential bound is subsequently on the unit complex polydisk in the original variables, where homogeneity gives a common positive radius of convergence. Pointwise agreement for real inputs follows by setting the radial variable to one inside this radius.

All metric coefficients in normal coordinates are smooth. For the chosen gradient-coordinate tuple the Jacobian determinant is nonzero almost everywhere in these charts. The analytic identity
\[
    (\det J)^2 g^{-1}=\operatorname{adj}(J) A\operatorname{adj}(J)^\top
\]
therefore has a nonzero denominator germ at every point, even at a zero of the determinant. In the Taylor series ring that germ divides every numerator because of the original smooth coefficients. The convergent division remainder agrees with the formal remainder: both are unique polynomials in the last variable of degree lower than the order of regularity there. Choosing a regular last direction and applying [Weierstrass division in the formal and convergent settings](https://www.isibang.ac.in/~gm/UpLect.pdf#page=17) proves analyticity at the zero. Taking local inverses of the positive matrix and using analytic geodesic equations completes the analytic atlas.

At regular points agreeing on the algebra, the selected coordinates agree and the derivative formulas in V give identical jets of every letter and of the metric at their common coordinate value. The analytic inverse theorem supplies a local identification. The [continuation theorem for isometries, Theorem 2.22 and the paragraph following](https://metaphor.ethz.ch/x/2018/fs/401-3226-00L/symmetric_spaces_notes.pdf#page=12), gives a global isometry on the universal cover. In detail the extension theorem initially supplies a local isometry on the entire source; applying it also to the inverse germ gives the global inverse because both manifolds in this use are complete and simply connected. Global preservation of the original letters follows by analytic uniqueness.

The stabilizer of the chosen regular lift is trivial. An isometry preserving the letters preserves all gradient expressions, hence the chosen local coordinates, and fixes the entire local patch once it fixes the point. Evaluation at that lift therefore distinguishes left deck cosets modulo projection to the base. Its image lies in a compact discrete fiber since every point in the fiber has the same positive determinant. The finite-index and normal-core conclusions follow. On the open full-measure set of regular points the gradient expressions distinguish the finite-group orbits. Their generated sigma field gives the invariant \(L^2\) by exhaustion by compact regular sets. This last argument needs no assertion of separation on the singular locus by the gradient expressions alone. The following result identifies finite additional observables that do separate it.


## 4. A finite list of actual observations supplies singular quotient coordinates

Keep the hypotheses of AQ, and use its connected finite cover \(\widehat M\) and finite isometric group \(G\). Write \(\pi:\widehat M\to M\) for the covering. For each \(x\in\widehat M\) write \(G_x\) for its stabilizer and set \(b=\max_x|G_x|\). The quotient distance is
\[
            \operatorname{dist}_G(x,y)
                      =\min_{g\in G}\operatorname{dist}_{\widehat M}(x,gy).
\]
This is a metric on the orbit space. Choose any one allowed heat time \(\tau>0\). A propagated half word here means a function made from \(1\) by finitely many operations \(w\mapsto e^{-j\tau L}(f_i w)\), \(j\) a positive integer, also allowing the unit letter.

**Theorem HH.** There is a finite list of such individual propagated half words, pulled back by \(\pi\) and denoted jointly by \(W\), with
\[
           c\,\operatorname{dist}_G(x,y)^b
                   \le \|W(x)-W(y)\|
                   \le C\,\operatorname{dist}_G(x,y)
                        \qquad(x,y\in\widehat M),                \tag{HH1}
\]
for some positive constants \(c,C\). At every orbit the analytic germs of invariant functions are exactly the germs of analytic functions of this tuple \(W\). In particular these functions identify the quotient and separate points even at the singular orbits. A smaller local exponent \(|G_x|\) works on a sufficiently small invariant neighborhood of \(Gx\).

The conclusion concerns the functions recovered in the all-order representation. Their finiteness does not claim that finitely many scalar stationary measurements determine the full record. A new multiplication probe on the atomic side has not been assumed to agree with multiplication by one of these functions. The theorem distinguishes recovery of a smooth function from an identification of all site products.

**Finite spectral vectors are finite sums of half words.** By the weak frame hypothesis and finite multiplicity each letter sends a finite spectral sum in the reached space into a finite spectral sum. Let \(D_\tau\) be the algebraic linear span of the half words. It lies inside the finite spectral sums. On the finite set of positive heat multipliers of any one vector we can interpolate an individual spectral projection as a polynomial with zero constant term. Thus \(D_\tau\) is closed under projection of its elements to single energies. It is also invariant under every letter: for \(v\in D_\tau\), \(f_pv\) is a finite spectral sum, and its recovery from the positive powers of the heat on that sum uses the same interpolation. Hence the closure reduces the heat at \(\tau\), all its spectral functions and the letters. It contains all half words at arbitrary other positive steps by spectral calculus and contains the unit. The closure is all of \(\mathcal H\). Projection onto an individual reached level is then surjective from \(D_\tau\) by finite dimensionality. We have proved equality with the algebraic sum.

These vectors are analytic by the proof of AQ. More explicitly, by (V3) and spectral interpolation the algebraic sum equals the span of differential words in \(L,M_p\) applied to \(1\). Analyticity of the letters and metric makes those expressions analytic. Their lifts are exactly the \(G\)-invariant finite spectral sums on \(\widehat M\), by AQ. This lifted linear space is dense in \(C^\infty(\widehat M)^G\) in the smooth topology, since spectral truncation commutes with all group elements and converges in every elliptic Sobolev norm on smooth inputs.

## 5. Finite-group invariant germs and jet recovery

Fix one \(x\in\widehat M\), let \(H=G_x\), \(n=|H|\), and use normal coordinates \(v\) at \(x\). The action of \(H\) is linear orthogonal, the chart is analytic by AQ, and translates outside \(H\) of a sufficiently small chart are disjoint from it. Thus local invariant germs at this orbit are precisely the \(H\)-invariant germs at zero. We give an elementary analytic generation argument so no smooth-to-analytic inference for an arbitrary quotient map is required.

Choose a minimal finite set \(q=(q_1,\ldots,q_s)\) of homogeneous positive-degree generators of the real invariant polynomial algebra. Both finite generation and the needed analytic property follow as follows. For each coordinate \(v_i\) use
\[
 \prod_{h\in H}\big(T-(hv)_i\big)
                   =T^n+\sum_{j=1}^n a_{ij}(v)T^{n-j}.
\]
The coefficient \(a_{ij}\) is invariant homogeneous of degree \(j\). Substituting \(T=v_i\) permits reduction of every monomial by powers of \(v_i^n\) to a sum of products in those coefficients times residual monomials \(v^\alpha\) with every \(\alpha_i<n\). Average over \(H\) to replace each residual monomial by its invariant average. Thus the nonconstant coefficients and nonconstant averaged residual monomials form a finite homogeneous generating list. Remove redundant generators sequentially to obtain \(q\), of degrees \(m_i\) say. Each original generator is a fixed weighted homogeneous polynomial in \(q\), by retaining terms of the matching ordinary degree after substitution.

Every analytic invariant germ \(g(v)\) can be expressed as \(B(q(v))\) for a real analytic germ \(B\) at zero. Indeed a monomial of total degree \(j\) needs at most \(j\) reductions on any branch, with at most \(n\) terms per substitution. The coefficient absolute sum in the original generating list is bounded by \(n^j\), treating the averaged residual monomial as one factor. Replacing these generators by their fixed polynomials in \(q\) raises the bound at most exponentially in \(j\), since each product has at most \(j\) positive-weight factors. The absolute coefficient sums of the Taylor homogeneous pieces of an analytic germ are also bounded exponentially in \(j\), and the pieces are individually invariant. This supplies an expansion by polynomials of weighted degree \(j\) in \(q\) with coefficient absolute sum at most \(C^{j+1}\). Each monomial in this expansion has ordinary degree at least \(j/\max m_i\). The series converges normally on a small polydisk of independent \(q\)-variables. This proves the assertion.

Write \(\mathfrak m\) for the ideal of positive-degree invariant polynomials. The classes of the \(q_i\) in \(\mathfrak m/\mathfrak m^2\) are linearly independent. Indeed any linear relation modulo decomposables would give one in a single degree, expressing one generator as a sum of other generators of that degree and products of lower-degree generators. This contradicts minimality.

Let \(D=\max_i m_i\). Each \(q_i\) is the local germ of an invariant smooth function on \(\widehat M\) by cutting it off in an \(H\)-invariant chart and extending over the translated charts equivariantly. The map from invariant finite spectral sums to order-\(D\) jets at \(x\) has a finite-dimensional image and hence closed image. Its smooth density proved above gives invariant finite spectral sums \(z_i\) agreeing with \(q_i\) through degree \(D\). They are analytic. Using the preceding weighted expansion we obtain
\[
                   z_i(v)=q_i(v)+B_i(q(v)),\qquad d B_i(0)=0 ,
                                                                    \tag{HH2}
\]
since all remaining terms have weighted degree strictly larger than \(D\) and thus ordinary degree at least two. The analytic inverse theorem on the ambient \(s\) variables expresses \(q\) as analytic functions of the \(z_i\). Every local invariant analytic germ is consequently a function of these \(z_i\), each of which is itself a finite linear combination of the allowed half words. The coordinate count \(s\) is minimal for analytic generation at this orbit, since the weighted jet map into \(\mathfrak m/\mathfrak m^2\) detects \(s\) independent linear classes and products of vanishing germs map to zero.

## 6. Quantitative orbit separation

For small \(v,w\) write \(\rho=\min_{h\in H}\|w-hv\|\). Assume \(\rho>0\), as the lower bound is automatic on one orbit. There exists a unit linear functional \(\ell\) with
\[
                   |\ell(w-hv)|\ge c_{d,n}\rho
                                    \qquad(h\in H).
\]
Indeed for each \(n\)-tuple of unit directions the maximum over unit functionals of the minimum absolute evaluation is positive, since finitely many proper hyperplanes cannot cover the whole dual space. This maximum is continuous in the tuple of directions. Compactness supplies a strictly positive minimum over all tuples. Apply this to the normalized difference directions.

The coefficient polynomials of
\[
                   P_v(T)=\prod_{h\in H}(T-\ell(hv))
\]
are invariant in \(v\) and polynomials in \(q(v)\), with a common coefficient bound for \(\|\ell\|=1\). This follows by expanding first in the components of \(\ell\), then expressing the finitely many fixed invariant coefficients via \(q\). Since \(P_w(\ell(w))=0\), polynomial Lipschitz bounds on a compact box give
\[
               c_{d,n}^n \rho^n\le |P_v(\ell(w))|
                      \le C \|q(v)-q(w)\|
                      \le C'\|z(v)-z(w)\|.
\]
The last inequality uses (HH2) on a sufficiently small neighborhood. In normal coordinates the quotient distance near the orbit is comparable to \(\rho\): translates outside \(H\) stay separated and the coordinate chart and its inverse have bounded derivatives on smaller balls. This proves the asserted local power bound using finitely many propagated half words. The local upper Lipschitz bound follows from smoothness.

By compactness choose finitely many such saturated neighborhoods covering the quotient, and concatenate their finite lists. A Lebesgue number for this cover handles all sufficiently close pairs with power \(b=\max_x |G_x|\), restricting to distances at most one. On the remaining compact set of pairs at a positive distance, invariant smooth cutoffs separate each pair. Smooth density and the finite half-word description show that some individual half word separates each. A finite subcover yields finitely many further coordinates. Compactness supplies a positive lower bound for the norm of their difference on this set. Since the quotient has bounded diameter this gives (HH1). The global upper bound follows from bounded derivatives and invariance. All additional functions are invariant analytic, so adjoining them preserves the local analytic generation established in Section 5. This proves HH. \(\square\)

The same proof shows that the coordinate count needed for analytic germs can exceed the regular dimension at singular orbits. For a reflection through one coordinate hyperplane, the \(d-1\) tangential coordinates and the square of the normal coordinate generate. For simultaneous sign reversal \(v\mapsto-v\), the independent quadratics \(v_iv_j\), \(i\le j\), generate, giving \(d(d+1)/2\) local analytic generators. The power two is sharp in both cases by taking one point at zero and the other along a reversed axis. All invariant smooth functions have first derivative zero along that axis at the origin. These are local statements about the quotient representation. No particular singularity is assumed to occur for every cutoff.
