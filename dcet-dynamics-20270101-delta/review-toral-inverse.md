# Central frequencies and an inverse without the discount or the seed

The main new results are an exact inverse from unlabelled sum moments at an unknown gap (§§7–8), and a nonconjugate degree-two ambiguity (§§4,9).

This note repairs two filtration issues in [TI](toral-inverse.md). The conclusions of TI4–TI6 and the generic infranil statements TI8–TI10 survive with the central-frequency argument below. For the explicit seed in TI7 use the modified construction in §2, or take the generic conclusion of TI9 for trivial holonomy. The proof here does not assert that every choice made in the original explicit upper-central construction works unchanged.

## 1. The last central quotient need not be the abelianization

For the product of the real Heisenberg group and \(\mathbb R\), the first center contains the extra real factor. Dividing by the whole center gives a two-dimensional torus at the compact level; the abelianization gives a three-dimensional one. A reflection on the extra coordinate acts trivially on the former but is not unipotent. Thus the final-torus argument for finiteness in TI4 and the inference about the full abelianization in TI7 need a correction. The example also admits expanding integral dilations, so expansion alone does not repair them.

Here is a proof for **the hypotheses of TI2 as written**, without adding a visibility assumption. All quotient averaging, tangent compactness and finite-fiber arguments through TI4 before its last paragraph apply. In particular take a relation
\[
               T_z(t)=\mu T_w(Pt)\quad(t\in G),
\]
with \(P\) a Lie automorphism and \(\mu\) in a compact interval of positive numbers. A nonempty relation has both projections full by the dense right action. Thus \(R(Pt)=\mu^{-1}R(t)\) in the notation of TI3. Properness controls both \(dP\) and its inverse uniformly. Central averaging passes the tangent identity to all successive central quotients, with full projections, since \(P\) preserves the centers and their linear images of large boxes give the same Haar averages. The map \(P\) need not respect a quotient lattice.

### 1.1. The amplitude on one central layer

At any one layer use the notation \(g,A,Z\) there, let \(C\) denote \(A|_{\mathfrak z}\), let \(D=C^\top\), and let \(L_Z^*\) be the character lattice of the compact center. Use central Fourier components
\[
       g_k(x)=\int_{Z_{\rm tor}}g(xu)\overline{\chi_k(u)}\,du,
                \qquad k\in L_Z^*.
\]
The functions \(g_k\) are primitive because right translations preserve \(\ker L\), and \(\|g_k\|_\infty\le C_0/|k|\) for \(k\ne0\) by one central derivative. The characteristic frequencies in the simply connected center are not restricted to the character lattice. For each nonzero real covector \(\xi\) put
\[
  b_\xi(z)=\sum_{\substack{j\in\mathbb Z\\D^{-j}\xi\in L_Z^*}}
                \lambda^j g_{D^{-j}\xi}(z_j),\qquad
              M(\xi)=\sup_z |b_\xi(z)|.
\]
The sum converges uniformly on each compact frequency annulus. For large positive \(j\) there is no term because \(D^{-j}\xi\) is too small to be a nonzero lattice vector. For negative \(j\), use
\(|D^{-j}\xi|\ge c a^{-j}|\xi|\), with \(1/\lambda<a<\Lambda\), giving summable tails \(O((\lambda a)^j/|\xi|)\). In particular only finitely many frequencies in each compact annulus have \(M\) above any fixed positive threshold. After truncating the two tails the lattice intersection is finite.

The formula is read by the ordinary mean Fourier coefficient of the **bounded increment**
\[
           T_z(\exp(v+u))-T_z(\exp v),\qquad v,u\in\mathfrak z ,
\]
as a function of \(v\), at frequency \(\xi\). That coefficient is
\((e^{2\pi i\xi(u)}-1)b_\xi(z)\). First use finite layers and approximate the continuous periodic function in each layer uniformly by trigonometric polynomials. The uniform increment tails then pass the formula to all layers. In particular the mean is unchanged if one uses invertible linear images of expanding boxes. There is no averaging of an unbounded tangent itself.

Importantly a central character need not be primitive in the torus lattice even though \(g\) is primitive on the nilmanifold. Terms at different layers for a given \(\xi\) still cannot cancel identically. They are orthogonal in \(L^2\) of the history Haar law by TI3, since every \(g_k\) lies in \(\ker L\). Thus \(M(\xi)>0\) if any occurring \(g_k\) is nonzero. The span of the visible \(\xi\)'s is the full central dual by (TI2): it contains \(D^j k\) for every \(j\ge0\) and every nonzero coefficient of \(g\). A vector annihilating these pairs would give the prohibited central one-parameter invariance by Fourier uniqueness.

### 1.2. Finiteness on all layers

Write \(B=dP|_{\mathfrak z}\) for the action on this layer. The two full projections of the relation and the coefficient computation give
\[
                         M(B^\top\xi)=\mu M(\xi)
\]
for all nonzero \(\xi\), by choosing a nonzero increment factor. The uniform norm and inverse bounds send a fixed visible basis into a compact annulus. Hence there are only finitely many possibilities for \(B\) and each determines \(\mu\). This applies simultaneously on every layer.

Two choices agreeing on all central layers have the same multiplier. Their quotient preserves \(R\), hence has bounded powers and bounded inverse powers in the differential representation. Its action is identity on the consecutive factors of the **upper** central series, so it is unipotent. It is therefore identity. This proves the finiteness asserted by TI4 and supplies exactly the finite list required in TI5–TI6 and TI8–TI9. No identification of the uppermost quotient with the abelianization is involved.

## 2. A corrected explicit construction for TI7

Instead of dividing first by the whole center, divide at each stage by the **last nonzero lower central subgroup** of the current nonabelian group. Stop at the abelianization. These are connected characteristic central subgroups at their respective stages and the compact fibers are tori. To check the lattice assertion directly, let the nilpotency step be \(c\). Logarithms of iterated lattice commutators of length \(c\) are exactly the corresponding Lie brackets, since every higher-order term vanishes. They span \(\mathfrak g^c\), because the lattice logarithms generate the Lie algebra and all extra bracket lengths vanish. Hence the lattice intersection with the last subgroup contains a full lattice there. Its projection to the quotient is discrete: for a sequence approaching the identity in the quotient, use a local section and reduce the remaining central components into a fixed compact cell by those lattice translations. Discreteness upstairs now suffices. Cocompactness is inherited. Repeat on the quotient.

All steps in TI3 and the finite-history-fiber argument use central translations in the chosen subgroup and averaging along compact central fibers. They still apply with visibility imposed on these lower series factors. Properness is proved by the same ascent from the final quotient. The last torus now really is the abelianization, so either the original final-torus finiteness argument or §1 above applies. In this version the original argument gives uniqueness of \(P\) at a fixed action on the abelianization, since the quotient of two such maps preserves \(R\) and induces the identity on the associated graded Lie algebra generated by the abelianization.

Make the choices of (TI11) in the character spaces of these smaller tori. They are principal torus fibers as required for the local bump construction. Larger-stage nontrivial characters vanish on averaging down, and lifts from the next quotient are invariant under the current fiber torus. The nonvanishing argument at primitive characters, its countable algebraic-independence choice and the injectivity proof therefore give the same result on this filtration. The torus seed at the bottom now tests the entire abelianized action of a passing affine lift, giving \(B=\alpha^j\) as needed. This proves the explicit version with this change in the construction. In particular it gives the same existence and simultaneous conclusion as TI7.

## 3. Remaining audit of TI

* In TI3 right translation by \(t\) on histories is well-defined on left cosets, with right factors \(\alpha^j t\). The averaged subspace and its orthogonal complement are invariant under right translation because it uses a central torus. At the level of the transfer, \(\operatorname{ran} U\) is invariant under every right translation and its inverse by the homomorphism identity, so the primitive part is invariant under translation too. Distality on the central fiber uses a fixed nontrivial torus difference and the absence of fixed points for that fiber action. Inverse expansion in a left frame is uniform and the mean-zero sup estimate follows by integrating the first derivative along paths of bounded length on the quotient.
* In TI4 two projected-equal histories have a unique central difference history, because the fiber tori act freely. Subtraction of the two tangents yields differences of translated primitive functions. The mean-zero argument after orthogonality therefore recovers the finite group of possible differences. For varying bases, compactness and distality show that any simultaneous limit of lists of a common length has exactly that length, which suffices for uniform near-selection on the connected boxes of TI5. The finite **linear** list is the separate issue repaired in §1.
* The scaled derivative compactness in TI5 concerns a fixed finite-dimensional linear span of continuous functions on each coordinate box, independent of \(n\). In the regular-patch contradiction the constant-rank coordinates must still parametrize a full-dimensional open patch: retain one variable from the kernel and include all other variables, including other kernel variables, in the parameter \(a\). This permits the arbitrary nearby centers of TI3. Local invertibility, used only after this rank step, permits arbitrary target phases. A lift to the group in a small ball about a lifted center is unique by the positive injectivity radius of the compact quotient. The selected lifting element in the comparison of two continuous group paths is locally constant even if the paths travel far in the universal cover. Thus applying \(\alpha^{-n}\) controls the actual maps, including all possible decaying shears.
* A compact sequence with finite cluster set and successive distances tending to zero converges. Applying this on the indicated arithmetic subsequences in TI6 gives both the fixed linear part and the limiting history. Exact eventual stabilization of the zero coordinate follows by contraction of inverse sheets; negative history coordinates then stabilize as well by going back fixed multiples of the chosen period. This exact finite-coordinate agreement justifies comparison under unbounded right translates. The sufficient tangent test only uses right translation of the equality by its own variable, and the regular decomposition at the chosen power recovers the stated \(C^r\) residual.
* In TI8 a competitor lifts from the simply connected cover even before it is known to respect the nil lattice. Only the source projection and the local lift of the competitor are needed for TI5. In TI9, right translation by the lift fixed point conjugates the source to the endomorphism whose linear part is \(D=\operatorname{Ad}_a\alpha\). Its conjugation of the deck group preserves the pure translation lattice. The holonomy permutation descends through a quotient with possibly ineffective action because surjectivity implies the kernel maps into itself, and a permutation preserving a finite subgroup preserves it in both directions.
* The simultaneous perturbation argument uses fixed smooth variations on local parameter boxes and rank avoidance for smooth starting seeds. Compactness gives openness already in \(C^1\); smooth approximation gives density there. In (TI12) an open-set collision with the own depth-zero evaluation would imply a deck identity on the normalized model; determinants force the only possible index \(j=-\beta\). Substituting a large iterate of \(D^l\) then gives the excluded eventual equality. Removing the countable coincidence sets therefore gives independent atoms even though infinitely many positive-depth evaluations may be dense. The negative-depth evaluations converge into a finite set, away from which the signed measure used in that argument is well-defined. The finite-dimensional coordinate families in TI10 simply add parameters. The product example of TI10 indeed has a first upper central layer including the torus factor; its post-averaging quotient is the Heisenberg horizontal torus. This example illustrates why the filtration correction is necessary.

## 4. One exact scalar can come from nonconjugate expanding maps

On the Heisenberg group with law
\[
        (x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy'),
\]
use the integer lattice \(\Gamma\), and fix an **odd** prime \(p\). Put \(D(x,y,z)=(px,py,p^2z)\), \(c=(1/p,0,0)\), and denote the induced maps of \(X=\Gamma\backslash G\) by \(F=D\), \(S=cD\). The second descends since
\[
                 cD(i,j,k)c^{-1}=(pi,pj,p^2k+j)
\]
is integral. Both maps are expanding in the left frame. Since \(D(c)=(1,0,0)\in\Gamma\) commutes with \(c\), one has
\[
                FS=F^2,\qquad SF=S^2,\qquad F\ne S .
\]
These two maps are not topologically conjugate. The characteristic subgroup of \(\Gamma\) generated by \(p\)-th powers is exactly the triples with all coordinates divisible by \(p\). Indeed the central cross term in the \(p\)-th power is \(\binom p2 ij\), divisible by the odd prime, and the powers of the coordinate generators suffice. The deck homomorphism induced by \(F\) has image in this subgroup; the one induced by \(S\) sends \((0,1,0)\) to \((0,p,1)\), outside it. An induced homomorphism is specified up to inner conjugation. Neither this ambiguity nor a group isomorphism coming from a conjugacy changes the property of landing in this characteristic subgroup.

For every \(1/p<\lambda<1\) and every smooth seed \(f\), set
\[
 W=\sum_{j\ge0}\lambda^j f\circ F^j,\qquad
                 g=f+\lambda(f\circ F-f\circ S).
\]
Then \(W-\lambda W\circ S=g\), so the **same exact function** is the discounted response of \(S\) to \(g\). The operator \(K=U_F-U_S\) with \(U_A h=h\circ A\) satisfies \(K^2=0\) by the two map identities. Thus \(f\mapsto g=(I+\lambda K)f\) is a linear homeomorphism with inverse \(I-\lambda K\) on every \(C^r\) space including the smooth Fréchet space. For a fixed discount both seeds can simultaneously lie in any prescribed residual classes by intersection. In particular even two generic presentations need not be conjugate. This detects an actual obstruction to upgrading eventual equality for unknown seeds, beyond relabelling the same system.

## 5. A finite unlabelled one-step experiment removes the ambiguity

Let \(M=\Pi\backslash G\) be a fixed compact infranilmanifold of dimension \(d\), and use the expanding affine source class of TI9 with all admissible discounts. Give \(M\) its smooth structure. Let \(m\) be normalized Haar probability on the nil cover pushed to \(M\). Write \(X\sim m\). One observes the function
\[
             W=\sum_{j\ge0}\lambda^j f\circ F^j
\]
but not the source, discount or seed. In addition supply only the mixed moments through total order \(d+3\) of the two real numbers
\[
                            (W(X),W(FX)).                         \tag{UT1}
\]
The two time positions are distinguished. There is no state label on any pair, and no observed correspondence between states. In fact after the discount is recovered just the \(d+2\) ordinary moments of orders \(2,\ldots,d+3\) of the difference \(W(X)-\lambda W(FX)\) suffice.

**Theorem UT.** A residual set of real \(C^r\) seeds on \(M\), for each \(1\le r\le\infty\), works simultaneously for every source and every admissible discount. The function and the unlabelled moments (UT1) identify **the exact one-step map** among \(C^1\) candidates at the recovered discount with Lipschitz residual, and hence the seed. The map conclusion is unchanged when the same unknown nonzero affine change of the scalar is used in both parts of the observation. In that case the seed is recovered in the induced affine units. There is no need to supply \(m\) separately. For the smooth conjugacy families in TI10, with a uniform upper bound \(b\) on their parameter dimensions, replace the moment cutoff by \(d+b+3\), and use the transported probability. For countably many fixed sources with discounts still unknown the cutoff can instead be three. With both source family countable and discount fixed in advance the second moment alone of the stated difference suffices in addition to the function.

The TI9 conclusion, with the repair in §1, first recovers the largest accepted multiplier below one as \(\lambda\). A passing \(S\) there satisfies \(F^N S=F^{N+1}\) for some \(N\ge0\). The following proof only uses this event, which holds for the actual seed. It does not require any genericity of a false candidate's proposed seed.

### 5.1. Parameters, branches and sampling law

Normalize the universal lift as in TI9. Denote the lifted group automorphism by \(D\), the translated deck group by \(\Pi_b\) for the fixed-point parameter \(b\in G\) of that normalization, and set \(D_0=|\det dD|>1\). To avoid confusion, the dimension bound on extra coordinate families in the theorem is an integer, independent of this group point. Every candidate has a lift
\[
                   D^{-N}\,\gamma_b\, D^{N+1},
                             \qquad \gamma_b\in\Pi_b,
                                                                    \tag{UT2}
\]
since the lifts of the two sides differ by one deck transformation on the connected universal cover. For a fixed source these choices are countable. They are smooth affine maps where they descend. The linear holonomy is a finite group permuted by conjugation with \(D\), so each lifted linear part is \(hD\) with \(h\) in that group. Its \(n\)-th power has form \(h_nD^n\) with \(h_n\) in the same finite group. Consequently the iterate inverse derivatives contract uniformly exponentially, and the Jacobians of all passing maps with respect to \(m\) are constant \(D_0\). All are surjective finite coverings preserving \(m\). These properties pass to fixed coordinate changes with the sampling measure transported as well.

For any passing \(S\) at the recovered discount and any point, equally weighted preimages of depth \(n\) converge weakly to this same \(m\). Indeed the inverse transfer averages of a smooth function have gradients bounded by a constant times the exponential inverse derivative bound. Their integrals are fixed by invariance, hence the averages converge uniformly to that integral. Approximate continuous tests uniformly. This intrinsically recovers the sampling law using an arbitrary passing map.

For a false candidate use the smallest \(N\ge1\). Set
\[
               A_i=F^i,\qquad B_i=F^{i-1}S,\qquad 1\le i\le N .
\]
Each has Jacobian \(D_0^i\) with respect to \(m\), and \(A_N,B_N\) never agree at a point. Indeed they are two lifts of the same map through the covering \(F\), and agreement anywhere would give equality everywhere, contrary to minimality. Exact cancellation gives a finite operator on the seed,
\[
       W-\lambda W\circ S
           =Kf,\qquad K=I+\sum_{i=1}^{N}\lambda^i(U_{A_i}-U_{B_i}).
                                                                    \tag{UT3}
\]
All terms after the last displayed one cancel. In particular \(K\) fixes constants and preserves the integral. These statements concern each candidate, independently of how large \(N\) is.

At fixed \(D,N\) and fixed original deck element defining \(\gamma_b\), all possible tuples have at most \(p=d+1\) real parameters, the group point and the discount. The countable discrete data require no additional continuous parameters. In the coordinate families include their parameter dimension in \(p\). For countably many fixed sources only the discount varies. The condition that the maps descend is closed locally, since the images of each deck element under conjugation must lie in a discrete closed subgroup. Minimality of \(N\) is open relative to the permissible set. We may thus exhaust by countably many compact parameter pieces in boxes in \(\mathbb R^p\).

On small boxes all finite evaluations below are smooth in the parameters for smooth seeds, with smooth extensions off any constrained parameter set. Indeed in local coordinates use the lifts in (UT2) and the fixed inverse branches through any chosen preimage. These persist on a common small box for the finite list of points in question. For global integrals use finitely many local lifts and a smooth partition of unity on the domain: on permissible parameters these formulas coincide, and off them they define a smooth extension by summing the weighted local integrals. Transported smooth sampling densities vary smoothly. Only continuity in the seed, uniform on the compact pieces, is required at finite regularity.

### 5.2. Surjectivity of the moment discrepancies

Put \(r_0=p+1\), independent of \(N\). Use the \(r_0\) discrepancies
\[
           J_{j+1}(f)=\int (Kf)^{j+1}\,dm-\int f^{j+1}\,dm ,
                             \quad 1\le j\le r_0.
\]
For the derivative in a seed direction \(h\), divide by \(j+1\) and integrate \(h\) against the continuous function
\[
                      Z_j=K^*((Kf)^j)-f^j .                      \tag{UT4}
\]
The adjoint of a covering pullback in \(K\) averages uniformly over its preimages. It suffices for surjectivity of the derivative that the \(Z_j\)'s have an invertible evaluation matrix at \(r_0\) points. Indeed integrals against smooth bumps can then approximate those evaluations.

At one permissible parameter choose a point \(x\) and a sheet \(y(x)\) of \(A_N^{-1}\). In (UT4) evaluated at \(x\), the value \(f(y(x))\) enters only through
\[
                     \lambda^N D_0^{-N}\,(Kf(y(x)))^j
\]
for generic \(x\). To verify this, expand all the evaluations. The Jacobian of \(x\mapsto y(x)\) is \(D_0^{-N}\). Each preimage of smaller depth has strictly larger Jacobian. Every additional evaluation obtained by applying a positive-depth map to any preimage also has strictly larger Jacobian. The remaining competing preimages at depth \(N\) are disjoint by covering uniqueness and the noncoincidence of \(A_N,B_N\). Thus every undesired equality involving the selected sheet has empty interior. The same holds for coincidences with evaluations from a separate variable in a product of finitely many point boxes, since the evaluation maps are local diffeomorphisms.

Choose \(r_0\) disjoint lists of \(r_0\) points each with these selected evaluations distinct from every other evaluation apart from their required occurrences. For each selected evaluation use a smooth perturbation supported near it, equal to one on a smaller neighborhood and missing all other evaluations. These choices persist on a smaller parameter box. In one list, for the row associated with \(x_i\), the variable \(t_i\) of its selected perturbation thus enters column \(j\) by
\[
           Z_j(x_i)=\lambda^N D_0^{-N}(t_i+c_i)^j+c_{ij}
\]
where \(c_i,c_{ij}\) depend on the starting seed and the parameter but on none of the selected variables. The determinant is a polynomial in that list's variables with nonzero leading homogeneous part
\[
                  (\lambda^N D_0^{-N})^{r_0}
                              \det(t_i^j)_{i,j=1}^{r_0}.
\]
It is a Vandermonde times the product of the variables, up to the displayed nonzero factor. In particular this determinant is never the zero polynomial for any fixed parameter or starting seed.

Take a smooth starting seed. The simultaneous zero set of the determinants of **all** lists, in parameter and perturbation variables, is covered by countably many smooth submanifold patches of codimension \(r_0\). To justify this even at multiple polynomial zeros, for each list choose a derivative in its own variables of minimal positive order nonzero at the zero under consideration. One of its immediate predecessor derivatives vanishes and has nonzero gradient in that list. The resulting \(r_0\) scalar equations have independent gradients in disjoint variable blocks. Use the implicit function theorem on their regular parts and the finitely many derivative choices. Since \(r_0>p\), projection to perturbation space has Lebesgue measure zero, using compact chart exhaustion. Small perturbations therefore ensure at least one nonsingular list at every permissible parameter in the compact piece. That condition is open there in the uniform norm by compactness. Smooth approximation gives density in each stated seed topology.

### 5.3. Avoiding equal moment vectors

On the preceding open dense set the moment map has surjective seed derivative at every parameter in the compact piece. Start with a smooth seed there. By compactness use finitely many smooth directions, collecting local bases from a finite subcover, so surjectivity holds in their span throughout that piece and for all sufficiently small perturbations in that span. With \(q\) directions the zero condition for the discrepancies is now contained in countably many smooth patches of dimension \(p+q-r_0<q\), by the implicit function theorem. Its projection to perturbation space is null. Hence arbitrarily small perturbations avoid simultaneous vanishing at **all** permissible parameters on the piece. Avoidance is open by compactness and uniform continuity of the integrals. Taking the countable intersection, including over the discrete data and the TI9 residual set, proves the generic assertion.

Given the measured mixed moments and the recovered \(\lambda\), expand each power of \(W(X)-\lambda W(FX)\) by the binomial formula. Compare those moments with the computable moments of \(W-\lambda W\circ S\) under the recovered \(m\), for every passing \(S\) at that discount. The first moment agrees automatically. By the preceding result the remaining \(r_0\) comparisons single out \(F\), and the exact residual is then the seed. If the displayed record is \(aW+c\) with \(a\ne0\), each tested residual has undergone the same affine change \(z\mapsto az+(1-\lambda)c\). Equality of the moment lists through a fixed order is invariant under this transformation, since the degree-zero and degree-one entries already agree. This proves UT.

The proof uses a countable collection of compact parameter boxes, including all minimal depths \(N\), and an order cutoff **independent** of those depths. It is an exact identification statement. It does not give a uniform gap in the moment comparisons as the false phase varies.

## 6. An alternative with one marked transition

For the same simultaneous quantifiers one can instead supply just \(x\) and the one number \(W(Fx)\) at a typical independent point. The receiving state \(Fx\) is not marked. The conclusion holds for a residual set of seeds in each of the indicated topologies. For each fixed permissible source and discount it works at almost every \(x\) for any smooth volume, and hence also for the intrinsic sampling law of UT.

Indeed the false difference, up to an irrelevant nonzero factor, is
\[
              (K-I)f(x)=\sum_{i=1}^N\lambda^i
                          [f(A_i x)-f(B_i x)].
\]
The evaluation \(B_Nx\) or \(A_Nx\) at the highest depth is separate from the other one by minimality. More directly, for **all but finitely many** \(x\) the evaluation \(A_1x=Fx\) is separate from every other one. It differs from \(B_1x=Sx\) everywhere by lifting through \(F^N\). Coincidence with a later evaluation gives \(F^{N+1}x=F^{N+i}x\) after applying \(F^N\), putting \(x\) in finitely many preimages of points of bounded period. These sets are finite by expansion and compactness.

On each small parameter-point box avoiding these coincidences, the seed jet of any prescribed order \(j\) at \(A_1 x\) independently controls the whole spatial \(j\)-jet of \((K-I)f\) at \(x\), by a cutoff in a disjoint neighborhood and the invertible differential of the branch. Choose \(j\) with \(\binom{d+j}d>p+d\). As in TI9, on each compact subbox smooth perturbations making the entire jet nonzero simultaneously in parameter and point are dense by solving for that many coefficients using a persistent square minor. Avoidance is open in smooth topology. On a fixed compact parameter piece, countably many boxes exhaust all ordinary points. Thus a dense set of **smooth** seeds gives, for every parameter there, a spatial zero set of measure zero. Indeed at each zero outside the finite exceptional list a derivative of minimal positive order is nonzero, so a predecessor derivative vanishes with nonzero gradient. The zero set is covered by countably many hypersurface patches and the finite exception.

To pass this conclusion to \(C^1\) without taking high derivatives there, fix a background smooth probability and a compact parameter piece. For each integer \(l\ge1\) impose the existence of \(\eta>0\) such that the measure of \(\{|(K-I)f|\le\eta\}\) is uniformly less than \(1/l\) on the piece. This is open in the uniform norm by decreasing \(\eta\) after perturbation. Every smooth seed just obtained satisfies it by compactness: otherwise take parameters converging along shrinking thresholds and use uniform convergence of the corresponding functions to contradict nullity of the limiting zero set. Smooth approximation gives density in all the stated topologies. Countable intersections now give the conclusion. For each fixed source and discount only countably many candidates remain, so one point avoids all their null sets almost surely.

## 7. Removing time order, both state labels and the gap

There is a sharper replacement for (UT1). Keep the observed scalar function \(V=aW+c\) with unknown real \(a\ne0,c\). Now give just the moments of **one real distribution**
\[
                    Y=V(X)+V(F^hX),\qquad h\ge1,                 \tag{UT5}
\]
where neither endpoint is marked and the positive integer gap \(h\) is unknown. The same scalar units are used in the function and in the sum. The state probability is the intrinsic equal-preimage measure, which agrees with Haar in the affine case. Only the moments of orders \(2,\ldots,p+2\) are needed, where \(p\) is the continuous parameter dimension in §5.1. In particular the mean is not needed.

**Theorem UU.** With the simultaneous residual quantifiers of UT, \(V\) and these moments determine the exact generator \(F\), the discount \(\lambda\), the gap \(h\) and the seed in the induced scalar units. All positive integer gaps are covered on the same residual set. As in UT, the comparison uses the largest passing multiplier below one. The theorem remains valid with \(|V(X)-V(F^hX)|\) in place of the sum, using only its first \(p+1\) even moments. For the sum, no information on the order of the two endpoints is present even before discarding all but finitely many moments.

**Clock convention.** The generic true source in these theorems is primitive in the observable sense that its discount is the largest passing one below unity. All rival maps at this recovered multiplier are tested, without a genericity assumption on them. Two generic presentations are therefore identified. If one permits a nongeneric blocked presentation to declare a smaller multiplier its primitive clock, exact recovery at unknown gap is impossible: when \(j\mid h\), replace \(F,\lambda,f,h\) by \(F^j,\lambda^j,\sum_{i<j}\lambda^i f\circ F^i,h/j\). This leaves the entire function, sampling law and pair observations unchanged.

### 7.1. A fixed quotient for the parameter derivatives

On the normalized nil cover \(X_0=\Gamma\backslash G\), the deck transformations representing \(\Pi_b/\Gamma\) commute with a fixed positive power of \(D\). Indeed conjugation by \(D\) permutes that finite group, so one may use the factorial of its order. Hence their images of the identity coset are fixed points of that power, a finite list. In a fixed original deck lift \(x\mapsto t\varphi(x)\), right translation by \(b\) gives
\[
             x\mapsto t\varphi(x)\varphi(b)b^{-1}
                        =(t\varphi(x)t^{-1})t_b,
                       \qquad t_b=t\varphi(b)b^{-1}.
\]
There are countably many possible \(t_b\) by the fixed-point fact and countability of the lattice. The remaining automorphism \(x\mapsto t\varphi(x)t^{-1}\) is fixed. A finite list of original representatives suffices. We may therefore partition the permissible parameters into countably many classes with **fixed normalized deck group**, with these lifts fixed, and consequently with fixed normalized maps \(F,S\) for each choice in (UT2). The equalities prescribing the lifted values are closed, so local compact exhaustion applies. This argument allows the holonomy automorphisms in the right-translated description to vary before the partition.

On one such piece the normalized seed depends smoothly on the continuous parameters for smooth starting seeds. A smooth extension off the permissible set can be made on the common nil cover by the formula in TI9, followed by averaging over the now fixed deck group. This agrees on the piece with the true normalized seed. For the coordinate families also pull back through the prescribed inverse coordinate change. The normalized \(W\) then depends \(C^1\) on these parameters in the **uniform norm**, by geometric summation on compact discount intervals. The maps being iterated here are fixed. We have not differentiated the rough function in a state variable. The sampling measure on the normalized manifold is fixed.

For each permissible parameter, smooth perturbations of the original seed realize arbitrary smooth perturbations \(g\) of the normalized \(W\): transport \(g-\lambda g\circ F\) back to the original seed space. Thus arbitrary finite point evaluations of \(W\) at distinct normalized points can be controlled independently. Surjectivity at finitely many fixed points persists on a small parameter neighborhood, by continuity of the matrix of these evaluations on the chosen directions.

### 7.2. Distinct maps and the derivative of a sum moment

Write \(A=F^h\), \(B=S^k\) for the true and a competing positive gap, with \(S\) a passing primitive candidate. If \(A=B\), comparison of covering degrees gives \(h=k\). Then \(S\) commutes with \(F^h\). For \(jh\ge N\),
\[
                S F^{jh}=F^{jh}S=F^{jh+1},
\]
so \(S=F\) by surjectivity. Thus the remaining comparisons are of distinct maps. If \(h=k\), \(A,B\) never agree at one point by uniqueness of lifts through \(F^N\). For \(h\ne k\), agreement on an open set is impossible by applying \(F^N\) and using expansion. Both \(A^2x=x\) and \(BAx=x\) also have empty interior: the second would force \(F^{N+k+h}x=F^Nx\). In fact all these coincidences lie in finite sets when they are not identical.

Compare the moments of orders \(j+1\), \(1\le j\le r_0=p+1\), of the sums for \(A,B\). Their derivatives in a response perturbation \(g\), divided by \(j+1\), are integrals of \(g(x)\) against
\[
 \begin{split}
 Z_j(x)={}&(W(x)+W(Ax))^j+
           \frac1{\deg A}\sum_{Ay=x}(W(y)+W(x))^j\\
          &-(W(x)+W(Bx))^j-
           \frac1{\deg B}\sum_{By=x}(W(y)+W(x))^j .
 \end{split}                                                       \tag{UT6}
\]
The isolated value \(W(Ax)\) enters only the first term, outside the finite coincidences just listed. Choose \(r_0\) disjoint lists of \(r_0\) points each with these distinguished evaluations distinct from all other evaluations in the combined array. As before, cross-list coincidences are avoided because all branches are local diffeomorphisms.

Use all distinct evaluation values as independent coordinates in the seed perturbation, inverting the finite matrix on the chosen neighborhood. For fixed parameters this is an invertible affine change of the perturbation variables, smooth in parameters for smooth starting seeds. In each list the determinant of (UT6), treating the remaining evaluation coordinates as parameters, has leading homogeneous part \(\det(t_i^j)\) in the selected \(t_i=W(Ax_i)\). Thus the disjoint-block avoidance proof in §5.2 gives full derivative rank simultaneously throughout a compact parameter piece for an open dense choice. For the final rank step use that smooth response perturbations can realize the required integrals against \(Z_j\). Equation (UT6) uses continuous functions and the sampling measure has full support. The compact perturbation proof of §5.3 now excludes simultaneous moment equality for every false comparison. All gap pairs and all normalized rivals form countable lists.

The zeroth and first moments of both sums already agree by invariance. An affine change of the response induces the same affine change \(y\mapsto ay+2c\) on the two sums. Thus comparison in the observed units is equivalent to the one just proved. For absolute differences use powers \(2j\), \(1\le j\le r_0\). In (UT6) replace each sum by the difference with \(W(x)\) first and the power by \(2j-1\). The leading determinant in the selected variables is, up to sign, \(\prod_i t_i\) times a Vandermonde in the \(t_i^2\), a nonzero polynomial. The same proof goes through; constant offsets drop out and each moment is multiplied by \(|a|^{2j}\). This proves UU.

## 8. Two numbers for prescribed countable classes of nonlinear expanding maps

The argument for UU has a second version beyond all the affine and smooth conjugacy hypotheses. Let \(M\) be a closed connected smooth manifold and take any fixed countable family of smooth expanding maps as in [Theorem E](seed.md), with the single analytic Gaussian perturbation law of that theorem. The actual source need not be identified within the family before applying the test.

**Theorem UX.** Almost surely, simultaneously for every listed source, every admissible discount, and every unknown positive integer gap, the observed scalar function \(V=aW+c\) together with the **second and third moments of \(V(X)+V(F^h X)\)** determines \(F,\lambda,h\) and the seed in the given affine units. Alternatively take the second and fourth moments of the absolute difference. The comparison at the recovered largest multiplier is against all smooth competitors, with no need to enumerate a finite list of source labels in the inverse. Here \(X\) follows the equal-preimage measure of the source, intrinsically recoverable in the test. For a countable list of admissible discounts as well, the second moment alone suffices for either measurement. Smoothness of the competitor can be replaced by the fixed-source regularity in E when that bound is specified.

### 8.1. The sampling measure

For a covering of degree \(D>1\), let \(L_F\) average over the \(D\) preimages. The inverse contraction estimate gives
\[
             \operatorname{Lip}(L_F^n g)\le\Lambda^{-n}
                                      \operatorname{Lip}(g)
\]
for Lipschitz \(g\), by lifting paths. A stationary probability for the dual exists by compactness and Cesàro averaging. The estimate therefore makes \(L_F^n g\) converge uniformly to the same constant from every point, first for Lipschitz \(g\), then by uniform approximation for continuous \(g\). This determines the unique equal-preimage probability \(m\). It has full support. For example every ball covers the manifold after a sufficiently high iterate by lifting shortest paths back from the iterated center, so some inverse image of every point lies in it. We have \(L_F U_F=I\), so \(m\) is invariant.

By E the largest passing discount recovers \(\lambda\), and every corresponding \(S\) satisfies \(F^N S=F^{N+1}\). Such maps are smooth local lifts and covering maps of degree \(D\), with only finitely many choices for each \(N\) by specifying a single value. Moreover \(F^N S^j=F^{N+j}\). Differentiating this identity shows \(\|(DS^j)^{-1}\|\le C_N\Lambda^{-j}\). Thus the candidate also has a unique equal-preimage probability. Since
\[
                   L_F^N L_S=L_{F^{N+1}},
\]
integration against \(m\) shows it is the very same probability. Hence \(m\) may be read from any passing primitive candidate. The adjoint formulas in (UT6) require only these averaging identities. They do not require absolute continuity of \(m\) with respect to volume.

### 8.2. Simultaneity for a random seed and continuum of discounts

Fix the source and a false comparison of powers \(F^h,S^k\), which are now fixed smooth maps. All coincidence and branch arguments of §7.2 remain valid by §8.1. Only \(\lambda\) varies, so take \(p=1\), \(r_0=2\). For a fixed seed the response varies analytically in the uniform norm on \(0<\lambda<1\) by geometric summation. The perturbation directions of the Gaussian law are weighted monomials of the embedding coordinates. Their finite linear combinations are dense in \(C(M)\) by real polynomial approximation on the compact embedded space. The map \(f\mapsto W\) is a bounded linear isomorphism of \(C(M)\), with inverse \(I-\lambda U_F\). Thus the response directions still have dense span in the uniform norm for each fixed \(\lambda\). In particular a finite selection can realize the finite evaluation coordinates used in §7.2 by invertibility of a minor. Continuity keeps that selection valid on a small discount interval.

Condition on the Gaussian coordinates outside this finite selection. The remaining independent real variables have a joint density. Conditional on almost every tail, the same polynomial determinant argument of §5.2, in the finite evaluation coordinates with their smooth discount dependence, rules out simultaneous rank failure throughout that interval almost surely. Invertibility can be taken on countably many compact intervals covering the allowed discounts. Consequently the two moment discrepancies have independent continuous derivatives in the seed at every discount, almost surely.

For clarity, use a separate countable-chart argument to pass from this rank assertion to exclusion of the zero vector of moments. At any point of rank two some pair of the countably many Gaussian coordinate directions gives a nonzero differential determinant, by density and continuity. Fix such a pair and condition on all other coordinates. In the three real variables consisting of the two coordinates and the discount, zeros with this determinant nonzero are covered by countably many smooth one-dimensional patches, by the implicit function theorem. Their projection to the two coordinates is null. Measurability follows also by exhausting the parameter interval and the determinant lower bounds by compact restrictions. Fubini and countable union exclude every such zero. This does not condition the Gaussian coordinates on a previously asserted rank event. The proof with a specified discount uses \(p=0,r_0=1\) and one real perturbation coordinate in the final step.

Intersect with the event of E and over the countable comparisons. The resulting assertions hold simultaneously for all stated gaps and discounts. The nonlinear source theorem E is used here for eventual identification only; the removal of that ambiguity comes from two scalar moments, with all branch labels and the lag withheld.

## 9. Sharpness in moment order, even for nonconjugate maps

For a countable smooth expanding source family, the cutoff three for the sum moments is sharp as a cutoff on the **total polynomial degree**, when the same generic assertion must work simultaneously at every admissible discount. In fact even the complete bivariate moment table through total degree two can fail with the correct gap known to be one. This is compatible with the one-moment conclusion for a prescribed countable discount list: the bad discount below depends on the seed.

Use the two nonconjugate Heisenberg maps of §4, with the common Haar probability \(m\). Put \(A=U_F-U_S\), so \(A^2=0\). For a smooth real \(f\) with \(Af\ne0\), let
\[
           C(f)=\tfrac12\|Af\|_2^2>0,\qquad
           \lambda_F(f)=-\langle f,Af\rangle/C(f).
\]
The set on which \(1/p<\lambda_F(f)<1\) is nonempty and open. Indeed any seed separating the two maps has \(Af\ne0\) and replacing \(f\) by \(f+tAf\) subtracts \(2t\) from the displayed quotient. At every such seed take the discount \(\lambda=\lambda_F(f)\), and the two presentations of \(W\) from §4.

Their marginal scalar laws agree, since both maps preserve \(m\), and their lag-one covariance difference is
\[
 \begin{split}
     \langle W,U_F W-U_S W\rangle
        &=\langle W,Af\rangle\\
        &=\langle f,Af\rangle+\lambda C(f)=0 .
 \end{split}
\]
Indeed \(F^j=F^{j-1} S\) for every \(j\ge2\). This gives the first equality by cancellation in the response, and also gives \(\langle U_F^jf,Af\rangle=0\) for \(j\ge2\) by integrating once through \(F\) and once through \(S\). The coefficient at \(j=1\) is \(C(f)\) since \(\|U_F f\|_2=\|U_S f\|_2\). This verifies equality of the full moment table claimed above.

The transformation between the two open sets of seeds is
\[
                   f\longmapsto g=f+\lambda_F(f)Af.
\]
Since \(Ag=Af\), one has \(\langle g,Ag\rangle=\lambda_F(f) C(f)\). Interchanging the maps replaces \(A\) by \(-A\), so \(\lambda_S(g)=\lambda_F(f)\) and the reverse transformation is the inverse. This is a homeomorphism on the respective open sets of each prescribed seed topology. It follows by Baire that both seeds can lie in arbitrary prescribed residual sets. The degree-two obstruction survives any such restriction.

There is also a probabilistic obstruction in the comparison against arbitrary smooth false candidates: every nonempty open set of scalar seeds in the uniform topology has positive probability for the Gaussian law of E. Indeed approximate its center by a finite linear combination of the weighted monomials after subtracting the deterministic mean, use positive probability of a small neighborhood of those coefficients, and use independence and uniform tail summability for the rest. The open condition just constructed is uniform-topology open. It therefore occurs with positive probability, even after intersecting the true source with the full-measure event of E. This last argument does not claim equivalence of the two Gaussian seed laws under the change of seed.


## 10. Exact list if the primitive clock is not imposed

The preceding clock ambiguity is **exhaustive** on a further residual set in UU and a further probability-one event in UX. Test all passing multipliers \(0<\mu<1\) and arbitrary positive integer gaps. For the true horizon \(h\), the full list compatible with the sum moments (or the absolute-difference moments in the alternate experiment) consists precisely of
\[
                 (\mu,S,k)=(\lambda^j,F^j,h/j),\qquad j\mid h.
\]
In particular for a genuine one-step observation the list has one member even under this comparison. This claim uses the full scalar function, not merely its distribution.

Indeed the only new candidate class is \(F^N S=F^{N+j}\) with \(j\ge1\). The normalized lift in (UT2) changes to \(D^{-N}\gamma_bD^{N+j}\), with the same parameter count and the same sampling law. In the nonlinear proof one uses \(L_F^N L_S=L_F^{N+j}\), and the inverse derivatives of \(S^k\) contract at rate \(O_N(\Lambda^{-jk})\). Compare \(A=F^h\) with \(B=S^k\). The coincidence tests of §7.2 are identical with \(k\) replaced by \(jk\) in the exponents after postcomposition by \(F^N\). In particular if \(jk=h\) and \(A\ne B\), covering uniqueness again prohibits coincidences anywhere. Hence the very same rank proof excludes moment equality unless \(A=B\), simultaneously for all these countably many choices. Equality forces \(jk=h\) by degrees, and \(S\) commutes with \(F^h\) since \(F^h=S^k\). For sufficiently large \(l\) this gives
\[
               S F^{lh}=F^{lh}S=F^{lh+j},
\]
so \(S=F^j\) by surjectivity. The converse is the exact blocking identity in §7. Thus the largest admissible multiplier, the recovered primitive map, and the list of all possible resamplings have separate meanings even without a clock label.
