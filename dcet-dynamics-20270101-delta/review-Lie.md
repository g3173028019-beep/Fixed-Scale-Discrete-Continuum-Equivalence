# Sparse synthesis without orthogonal branching

The upper in [LT](Lie.md) uses multiplicity-free branching on each auxiliary chain. A sharp placement on **every compact connected Lie group** with a bi-invariant metric or a Cartan modification is possible by a different route, including on exceptional groups. Redundant nonorthogonal labels suffice.

**Theorem PB.** Let \(G\) be a compact connected Lie group, \(d=\dim G>0\). On each simple ideal choose a positive multiple of the invariant Casimir and on the center any flat positive Laplacian. Add an arbitrary real quadratic form in the commuting generators of a maximal torus, requiring only that the resulting cometric be positive definite. Then \(G\) and every finite free isometric quotient admit a full directed realization in \(d\) coordinates for every complete finite band. Both [mixed-time concentrated minima](realization.md) equal \(d\) when the gradient algebra has full differential rank somewhere.

## PB1. One-sided synthesis

Here is an extension of [descent](descent.md). Work on algebraic sums of finite energy spaces. The measured space \(H\) is included isometrically in a larger space \(\widetilde H\) and reduces its diagonal energies and bounded measured operators \(M_i\), whose restrictions are the ordinary heat-generator energies and mark multiplications on \(H\). Let the blank be \(I\). The enlarged space may have artificial nonnegative energies. Suppose it admits:

* finite real label spaces at each energy, with a surjective synthesis \(S\) onto each corresponding eigenspace and a right inverse \(R\) there, both preserving energies;
* label matrices \(T_i\) with \(ST_i=M_iS\), \(T_0=I\), whose nonzero entries have uniformly bounded displacement on a common bounded-fiber grid in \(\mathbb N_0^n\);
* label counts summable with weight \(e^{-\epsilon E}\) for every \(\epsilon>0\), and for each such \(\epsilon\) the bounds
\[
 \|S_E\|+\|R_E\|\le C_\epsilon e^{\epsilon E},\qquad
 \|(T_i)_{EF}\|\le C_\epsilon e^{\epsilon(E+F)}.                \tag{PB1}
\]
Then the full directed upper bound in \(n\) coordinates holds on \(H\), with the ordinary compact heat and positive kernel assumptions there.

**Proof.** Split at an energy threshold \(h\) above the band. Write \(P\) for projection onto \(H_{\le h}\), \(P_+\) for projection onto \(\widetilde H_{>h}\), and \(Q_+\) for the high label projection. Use an orthonormal basis of \(H_{\le h}\) and retain all high labels. The hybrid synthesis is \(\mathcal S=I\oplus S_{>h}\). Use
\[
    \mathcal T_i=
       \begin{pmatrix}
        PM_i|_{H_{\le h}} & PM_i S_{>h}\\
        Q_+T_i R|_{H_{\le h}} & Q_+T_i|_{Q_+}
       \end{pmatrix}.                                          \tag{PB2}
\]
Then \(\mathcal S\mathcal T_i=(P+P_+)M_i\mathcal S\), and the blank is the identity. The compression contains \(H\) and preserves its actions. In any product from the unit the synthesized output is therefore exact. The final pairing with the unit is exact because the unit is low. These statements hold algebraically since finite input support propagates to finite support. The energy diagonal intertwines with synthesis. There is no requirement \(RS=I\) or insertion of a Gram projection.

Every mixed entry uses adjacent original low and high labels: for the top right block use \(M_i S=ST_i\), and for the bottom left use the energy support of \(R\). Thus the least low boundary energy tends to infinity, and grouping into cubes as in descent §3 gives fixed carrier radius two. In [(C14)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md) use \(D_a\mathcal T_iD_{s-a}\) with \(D_t\) diagonal heat on hybrid labels and \(a=s_0/2\). The low entries are the true downstairs triple integrals. No symmetry of the two mixed blocks is used in (C14)–(C17). A high excursion contracts with the same scalar return vectors leaving the ordered label product. The synthesis identity gives the desired scalar word.

Use sender factors \(\zeta_j=e^{-a E_j/2}\) as in descent §3. The first perturbation in (C16) uses only low boundary functions and auxiliary signs for high labels. For the second, (PB1)–(PB2) bound each mixed or high term after division by \(\zeta_j\), before the terminal weight, by
\[
              C_\epsilon e^{-a E_j/2-a E_k+\epsilon(E_j+E_k)} .
\]
Here \(\epsilon>0\) can be arbitrarily small by starting with a smaller one in (PB1), absorbing the low receiver's sup norm by (RZ4). High receivers use signs. Both series converge and their boundary tails vanish. Fixed carrier probabilities on affected edges and uniform positivity of the true low kernel give the same vanishing relative error as in descent. Sign orthogonality concerns abstract labels even when the synthesized functions are dependent. Thus (C17) holds. The band identities (C18) use only low orthogonality and absence of measured labels on the boundary. The second kernel has the same receiving-frequency time factor, and the high blank is diagonal, so commutation and strict complementary cutoff follow by the same calculation as in descent. Positivity, stationarity, irreducibility and spacing follow there.

## PB2. Redundant coordinates on each representation

Use highest-weight, Peter–Weyl and Poincaré–Birkhoff–Witt theory, for example [MIT 18.755](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/resources/lecture-notes/). Write \(r\) for the rank of \(G\), including its center rank, and \(b\) for the number of positive roots. Thus \(d=r+2b\). Work first over \(\mathbb C\). Choose ordered negative root vectors \(F_1,\ldots,F_b\) with adjoints \(E_j\) positive root vectors in unitary representations. Normalize so the invariant positive Casimir is a sum of Cartan squares and \(\sum_j(E_jF_j+F_jE_j)\).

For the irreducible \(V_\lambda\) of highest weight \(\lambda\), with unit highest vector \(v_\lambda\), use **all nonzero** vectors
\[
            v_{\lambda,\alpha}=F_1^{\alpha_1}\cdots F_b^{\alpha_b}
                                 v_\lambda .                    \tag{PB3}
\]
Put \(N=2+\|\lambda\|\). All weight distances below the highest weight measured by height in the simple roots are \(O(N)\), by the Weyl orbit convex hull bound. Thus \(|\alpha|\le C N\) and these vectors form a finite spanning set of weight vectors. Every Lie algebra generator used has norm \(O(N)\) by comparison with the Casimir. Each label vector has norm at most \(\exp(CN\log N)\).

**Controlled right inverse.** On a weight space of weight \(\mu\) the operator \(\sum_j F_jE_j\) is the scalar
\[
        \tfrac12\big(\|\lambda\|^2-\|\mu\|^2+
                                   2\langle\rho,\lambda-\mu\rangle\big)
                                                               \tag{PB4}
\]
by the Casimir formula, with \(\rho\) half the sum of positive roots. Center terms cancel. For \(\mu\ne\lambda\) this is bounded below by a fixed positive constant since \(\|\mu\|\le\|\lambda\|\) and \(\lambda-\mu\) is a nonzero sum of simple roots with nonnegative integer coefficients. Thus any such weight vector can be expanded linearly as a sum of lowerings \(F_j\) of higher-weight vectors, with summed norms at most \(C N\) times its norm. Iterate up to the highest weight in at most \(C N\) steps. This yields unordered words with total absolute coefficient at most \(\exp(CN\log N)\) per unit input.

Reordering does not spoil this bound. Appending a single negative root vector to an ordered word of length \(n\) and commuting it to its place costs at most a fixed polynomial in \(n+1\) in total absolute coefficients. Each bracket merges the moving root with one original letter and strictly increases its root height, so there can be only boundedly many such mergers on a branch. The untouched letters remain in order. The new letter can be inserted among them by successive swaps, choosing a new insertion direction after a merger if needed. There are at most \(n+1\) positions per merger and bounded structure constants. Each final exponent list differs by a bounded amount from the original list. Repeated insertion for \(O(N)\) letters costs \(\exp(O(N\log N))\). Dropping zero vectors leaves a linear right inverse of synthesis with that norm bound, since the number of weight spaces is polynomial as well. When a vector has bounded height below the highest weight, the procedure uses only boundedly many steps and gives polynomial bounds in \(N\) and labels of bounded length.

## PB3. Sparse multiplication

Use the two-sided Peter–Weyl block \(V_\lambda\otimes V_\lambda^*\), normalized isometrically in complex \(L^2(G)\). Use (PB3) independently on the two factors with their own highest vectors, giving labels \((\lambda,\alpha,\beta)\). The tensor synthesis and right inverse satisfy the preceding bounds and preserve both Cartan weights. We claim every fixed representative function \(f\), a finite sum of matrix coefficients, admits a matrix \(T_f\) such that
\[
   ST_f=M_f S,\qquad
   \|\lambda'-\lambda\|+|\alpha'-\alpha|+|\beta'-\beta|\le C_f
       \quad\text{for each nonzero entry},
                                                               \tag{PB5}
\]
and the entries are polynomially bounded in \(N\).

It suffices to treat a joint weight vector \(f\) in a fixed finite-dimensional two-sided translation space. For the product of \(f\) and the **two-sided highest vector** in block \(\lambda\), the target blocks \(\lambda'\) have bounded highest-weight shift. Indeed \(V_{\lambda'}\) occurs in \(V_\lambda\otimes V_\nu\) for some fixed \(\nu\), and conversely \(V_\lambda\) occurs in \(V_{\lambda'}\otimes V_\nu^*\). The two dominance inequalities bound each simple-root coordinate of \(\lambda'-\lambda\), and central characters add. The dual shift is bounded likewise. In each target block the two resulting weights are therefore at bounded height below their respective highest weights. Its projection has norm at most \(\|f\|_\infty\) by the unit normalization. By PB2 this product has a bounded-length label expansion in each target, with polynomially bounded coefficients.

To handle all descendants use \(M_f F=F M_f-M_{Ff}\) for each lowering on either translation side. The identity follows by the product rule. Push the multiplier through both ordered words from the left. Only boundedly many letters can land on \(f\), since on each side they strictly lower weights in a fixed finite-dimensional representation. Thus there are polynomially many terms. The remaining words are ordered, with only boundedly many deletions. The new multiplier is from a fixed finite list and now acts on the two-sided highest vector. Apply the previous paragraph. The result on each side is the surviving ordered word followed by a bounded-length word. PB2's insertion estimate changes its exponents by a bounded amount at polynomial cost. This proves (PB5). In particular this proof never solves a global system of linear relations among long monomials. Use the identity itself for the blank.

## PB4. Sharp dimension

The Laplacian of PB acts diagonally on these labels by top Casimirs and Cartan weights. Both synthesis and the controlled right inverse preserve energies. By positive definiteness the energy is bounded below by \(\eta\|\lambda\|^2\) for some \(\eta>0\) by comparison with the full invariant Casimir. Thus every fixed band comprises representative functions. On a quotient the pullback of each eigenfunction has that same property. Label counts below each energy grow polynomially, and \(\exp(CN\log N)\) is bounded by \(C_\epsilon e^{\epsilon E}\) for every \(\epsilon>0\). The estimates (PB1) hold, also as block norm estimates by label counting.

For real marks use the underlying real space of the complex labels, taking the real part of synthesis and the complex right inverse on real inputs. Realification doubles the number of labels and commutes with the energy diagonal. Each realified mark matrix still intertwines because the multiplier is real. There is no need for conjugation of a long monomial to have a sparse expansion. In integral weight-lattice coordinates followed by the two exponent lists the grid dimension is \(r+2b=d\), with bounded fibers after folding signed coordinates by absolute value. Apply PB1 with upstairs space \(L^2(G)\) and downstairs the given quotient. This supplies the upper bound.

If \(d\) measured gradient expressions have independent differentials at a point, their monomials through degree \(m\) are linearly independent, by the open image on a patch. Under finite placement those products lie in the propagated space of depth at most \(Cm\) by the gradient commutator proof in [SR](sumrank.md). The [constant-root bound AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) and packing give the matching minimum. This proves PB. In particular the sharp dimensions for the indicated metrics and sufficiently rich experiments are \(14,52,78,133,248\) for the compact groups of types \(G_2,F_4,E_6,E_7,E_8\), respectively.

## PB5. Nested subgroups without branching assumptions

Take a finite rooted tree of compact connected closed subgroups \(K_j\) of \(G\) with root \(K_1=G\), children contained in their parents and distinct siblings commuting elementwise. Give all subalgebras the restrictions of the same invariant inner product. Let \(C_j\) be the corresponding subgroup Casimirs acting on \(G\) by the infinitesimal right translations. Consider
\[
                       L=\sum_j a_j C_j + Q(D_{\mathfrak t}),
                                                               \tag{PB6}
\]
where the abelian subalgebra \(\mathfrak t\) normalizes all subgroup Lie algebras, \(Q\) is any real quadratic form and the total cometric is positive definite. The individual coefficients may have either sign.

**Corollary PB5.** Finite placement in both senses holds for each complete finite band also on finite free isometric quotients. One upper bound is
\[
      \dim G+\sum_{j>1}(\dim K_j-\operatorname{rank} K_j).         \tag{PB7}
\]
All matrix coefficients along the geodesics upstairs have finite trigonometric expansions.

**Proof.** Order the tree by depth-first traversal with each parent first. On the product of the \(K_j\), use multiplication \(\pi(g)=g_1\cdots g_s\). Its pushforward of product probability Haar measure is Haar by the first factor. Lift \(C_j\) to the full Casimir acting in factor \(j\). Every later factor normalizes \(K_j\) since it is either contained or commutes. Conjugation by their product preserves the chosen inner product, so the lift intertwines exactly by differentiating in the \(j\)-th factor. A right translation by \(z=\exp Z,\ Z\in\mathfrak t\), lifts to
\[
                     (g_1z,z^{-1}g_2z,\ldots,z^{-1}g_s z).
\]
Here the conjugation on each subgroup is inner by its projected generator \(P_jZ\), with \(P_j\) the orthogonal projection onto its Lie algebra. Indeed \([Z,\mathfrak k_j]\subseteq\mathfrak k_j\) and invariance imply \([Z-P_jZ,\mathfrak k_j]=0\). The projected generators commute, by projecting \([Z,W]=0\) and using invariance. Choose maximal tori from the leaves upwards containing these projected generators. At each parent include all the child tori as well. They commute with one another and with the parent projections since their actions there are those of the corresponding child projections.

Use the PB labels in these frames independently on the factors. The lifted expression has diagonal formal energy \(u\). Correct it to
\[
                  \widetilde E=\max(u,\eta v/s),\quad
                     v=\sum_j \text{full Casimir energy on factor }j ,
\]
where \(L\ge\eta C_1\). As in [LT §4.1](Lie.md), this preserves pullback eigenfunctions: within a top representation of \(G\) each restriction to \(K_j\) has Casimir bounded above by the full Casimir, by completing the orthonormal Lie algebra basis. Pullback under multiplication uses just these restricted coefficients in each factor. Hence \(v\le s E/\eta\) for every label component of a pulled-back energy-\(E\) vector. The lift already acts as \(E\) there. The correction is joint spectral calculus in the commuting formal energy and product Casimir. It supplies the quadratic growth for (PB1).

For each nonroot \(j\) take invariants under \((g_{p(j)},g_j)\mapsto(g_{p(j)}z,z^{-1}g_j)\) with \(p(j)\) its parent and \(z\) in the chosen child torus. Intervening factors commute with \(K_j\), so these actions preserve \(\pi\). All such actions commute. Both synthesis and the right inverse preserve their weights, and the multiplication matrices for pullback functions can be restricted by projecting to weight zero at the output. This leaves synthesis intertwining since the pullback functions are invariant, and creates no new entries. The constraints identify a child-side torus weight with a signed restriction of a parent-side weight. They are rational linear equations on the unreduced label lattice. Each child-side weight is an invertible linear function of its highest weight when the exponent lists are fixed, up to an additive function of those exponents, using the dual highest weight if necessary. Thus the equations determine successively every nonroot highest weight from the root label and all exponent lists. Forget the determined coordinates before folding. There remain precisely (PB7) integer coordinates with bounded displacement and bounded fibers. Multipliers of fixed band functions are products or sums of fixed representative functions on the factors. Their sparsity follows from PB3. Pulled-back vectors belong to the invariant space and reduce both the corrected energy and the mark multiplications. Applying PB1 proves the placement bound.

Finally each summand in the classical Hamiltonian has a complete elementary flow. The squared projected momentum onto \(\mathfrak k_j\) generates right multiplication by a one-parameter subgroup of \(K_j\) with constant generator, as the projected momentum is preserved. The abelian quadratic generates right multiplication by an element of the abelian group with constant velocity. The summands Poisson commute by nesting, commutation of siblings and normalization. Hence their individual flows compose to the full flow. Acting first at the leaves and then at the parents preserves every containing projected norm, though it can rotate the containing momentum. To see directly that the group path has finite frequencies, use the reverse order: act by the abelian group first, then parents before children. Each earlier group element normalizes every later subgroup. The current projected momentum for the next step is its initial value conjugated by the inverse of the accumulated group multiplier, since orthogonal projection commutes with this normalizing action. The next exponential thus moves to the left of that accumulated multiplier with the initial generator. The result is a finite product of fixed-generator one-parameter groups after the initial point. Every representation evaluates it to a finite trigonometric sum. This verifies classical and spectral sufficiency separately.

## PB6. Audit of LT

The two local tests in [LT §§2–3](Lie.md) check out. In the four-vertex test the diagonal cometric on the six real skew generators preserves the full skew block, and on either simple ideal the commuting opposite component of \(Ap\) drops out of \([p,Ap]\). Compression gives precisely the three distinct coefficients there. The no-rainbow rule forces the three complementary edges of a monochromatic induced path to have the same color. The connected-color and complement inductions therefore construct the claimed tree even with repeated nonadjacent labels.

In LT §4 grouping a descending chain into one unitary factor is sound. A later head intersecting a chain node lies inside that node, since a strict ancestor between the head and the node would have been a continuing child on the same chain. The subsequent product normalizes each relevant subgroup. The Cartan conjugations are diagonal in the two-sided chain labels. The positive energy correction uses full top blocks before restriction to the invariant subspace, so coincidences between unrelated product energies do not invalidate it. The invariant equations have the claimed independent row-sum variables. The rational involution on the constraint space can be diagonalized over the rationals because it squares to the identity. The hybrid low truncations use the true downstairs kernels and all high errors are controlled by the corrected product energy. I find no defect in LT's stated dimension bound. PB5 supplies an alternative finite upper, generally larger, for the same class without relying on a multiplicity-free subgroup chain.
