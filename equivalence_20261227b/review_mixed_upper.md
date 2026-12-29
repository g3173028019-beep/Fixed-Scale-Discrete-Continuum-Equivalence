# Independent review of the common mixed-time upper bounds

**Verdict.** The constructions in [FMU](five_mixed_upper.md) support the sufficient dimensions \(r\lceil d/2\rceil\) through four insertions and \((r+1)\lceil d/2\rceil\) through five, with a single system and commuting positive semidefinite steps. I found no blocking defect in the stable swaps, the potentially nonsurjective terminal isometry, or the common-time estimates. The separate spectral-tail equivalence in [FTS](five_mixed_four.md) also passes under the complete-cutoff convention. Its necessity uses a spectral gap for one microscopic step, as detailed below.

This review concerns the upper proofs and the direct fourth-order test. The assertions of generic sharpness additionally rely on [FM](five_mixed_lower.md), including its separate generic window estimates. The stronger rank-one five-letter construction uses [FP](five_max_plane.md). I did not rederive those independent theorems here.

## 1. Positive generators and the scalar path estimates

In coordinates for a rational basis of the span of the original times the functional \(L\) is real linear and injective on rational vectors. Normalized positive rational directions are dense in \(L=1\). A sufficiently large simplex contains all normalized listed vectors strictly, and a sufficiently small perturbation retains this and affine independence. The unnormalized rational directions are a real and rational basis. Cramer's rule gives rational coefficients for each original time vector, with strictly positive signs from the simplex containment. Dividing the directions by a common denominator makes these coefficients integral. This step may produce small generators, which is harmless since the list is finite and all constants can depend on it.

On the common band complement the product norm is at most the product of the distinct prescribed powers of the generator bounds, strictly below the threshold for the summed time. Commutation is needed here for the positivity of the product of positive semidefinite motions, and is verified on the entire space below. The minimum probability floor applies to the finitely many listed transitions. If a listed transition has word length \(k\), every positive entry is at least the \(k\)-th power of the common generator floor by following one positive path. There is no claim of a uniform floor over arbitrarily long gaps.

For the scalar path, the first equation is \(p_1^2(1-y_1)=\vartheta\). Telescoping the interior equations yields the displayed weighted difference rule in FMU §2. Since \(l_i^\gamma\le C(R+i^\gamma)\), choose \(\alpha\) so \(2\alpha C<c_2/2\). The polynomial \(l_i\) and the fixed factor \(\epsilon_0^{-2}\sum p_k^2\) are absorbed by a further fixed decrease in the exponential rate. Inductively the partial drops cannot reach \(1/2\) at large \(R\). The endpoint equation is
\[
                 (1+d_{a,i}-\vartheta)y_{l_i}=y_{l_i-1}.
\]
Consequently \(d_{a,i}\) is nonnegative and exponentially small. The quadratic form is positive semidefinite, with the stated norm bound by row sums. As \(0<y_v\le1\), normalization gives exactly the lower bound on \(F_{a,i}\). The choices of lengths, \(\alpha\), \(\epsilon_0\), and finally \(R\) are in a valid order. The Weyl estimate uses only the counting exponent and not gaps between eigenvalues.

## 2. Completing the moving isometry

Let \(H_v\) be the closed span of coordinates with \(l_i\ge v\), and write \(E_v\) for its coordinate projection on \(\ell^2(\mathbb N)\). Distinguish the initial isometry \(O\) from the unitary
\[
     J_v:\ell^2(\mathbb N)\oplus\mathcal D\longrightarrow\ell^2(\mathbb N),
     \qquad J_v(z,w)=G_v\cdots G_1(Oz+w),\qquad
     \mathcal D=(\operatorname{ran}O)^\perp .
\]
The range of \(O\) is closed. The orthogonal complement of \(H_v\oplus\mathcal D\) in the domain consists of the inactive columns, already sent by \(J_v\) to the corresponding signed coordinate vectors. Hence \(J_v\) restricts to a unitary onto \(H_v\). This is a separate restriction at each depth tuple with maximum \(v\). No convergence or surjectivity of the infinite product of all rotation layers is needed.

Before conjugation the extra channel is \(\ell^2(\mathbb N_0^s)\otimes\mathcal D\). In each direction the operator there is the scalar infinite half-line form tensored with the identity on the other factors. It is bounded, positive semidefinite and commutes with all the other directions. The original finite cubes also use tensor factors, independently of that extra summand. The direct sum of the levelwise unitaries therefore gives common conjugation of commuting motions. The additional spectral norm remains at most \(5\eta\), including possible zero modes, and no input vector has a component there before conjugation.

For an edge increasing one depth, the maximum either stays at \(v\) or becomes \(v+1\). If unchanged every active coordinate continues and the block is scalar on \(H_v\). In the second case the block apart from its scalar is
\[
           J_{v+1}(E_{v+1}\oplus I_{\mathcal D})J_v^*
                 =G_{v+1}E_{v+1}.
\]
The equality uses isolation at depth \(v\) of all columns with \(l_i\le v\), including those just ending. Thus the off-level row displacement is at most one. The diagonal at a fixed depth is scalar except for genuine endpoints \(v_a=l_i=v\), already isolated at their own row. The half-line has the same continuing scalar coefficients. This proves locality even when \(\mathcal D\) is infinite-dimensional.

For example the unilateral shift \(Oe_i=e_{i+1}\) has \(\mathcal D=\mathbb R e_1\). With \(G_v\) exchanging \(v,v+1\), the complement at depth \(v\) is the slot \(v+1\). Its survival at every finite depth illustrates why the completion is needed even though each individual input column eventually reaches its own slot.

## 3. Localization, fifth-order compression and the QR schedule

At a depth tuple with maximum \(v\), deleting the inactive input columns can affect only inactive output coordinates in the leading term. A leading support bound \(u\le C_3(q+1)+v\) thus holds. In the remainder, at row \(u\), only indices \(i\ge (u-v)/C_3-q-1\) can occur. Cauchy–Schwarz uses a row norm at most one, so (U4) gives a decreasing exponential in this lower bound raised to \(\gamma\), with no factor for the number of terms. Writing \(s_+=(u-C_3(q+1))_+\), one has
\[
            s_+^\gamma\le v^\gamma+(s_+-v)_+^\gamma.
\]
The common path product supplies \(e^{-\alpha v^\gamma}\), giving the joint estimate (U6) after decreasing its constant. The cell norm loss in (U7) is at most \(L_R^{(s+1)/2}\), since the traversal is injective on tiles. The mass cost beyond the initial segment can be absorbed by \(C_5^{-\gamma}\) made sufficiently small. The initial segment itself occupies a bounded number of tiles. This leaves rapid decay in \(R\) for the prescribed family.

For the five-letter effects, the discrepancy on the two adjacent strips has norm at most twice the single-block bound. On each remaining pair of separated dyadic blocks the weight correction is uniformly bounded and (FE2) dominates any polynomial mode count. The double sum of the squared entries is small uniformly in the high tail. Hence \(W\) can be fixed and later the inverse-terminal correction \(F^{-1}\) made sufficiently close to the identity. The two signs at each coordinate contribute \(\delta I/(2m)\) to the mass and \(E_p\) to the \(p\)-th compression. Each effect is positive since \(\|E_p\|/(2\kappa)\le\delta/(4m)\). The main effects contribute \(1-\delta/2\) of the mass and all of \(A^p\). The terminal compression on inputs is consequently
\[
                 F\,(A^p+E_p)\,F=B^p .
\]
The conditional values lie in the required convex range. Measurable barycentric coefficients exist by the finite simplex rule in §4.1, including on lower-dimensional faces.

For each effect, orthonormalizing the prescribed vectors first and then the images of successive coordinate vectors gives the initial support bounds even for a nonclosed range of the square root, because one takes its closure. Zero output rows for a finite-dimensional range are legitimate. Stacking and interleaving the factors gives an isometry, and the preceding completion supplies the whole remaining output.

In the serial QR process, earlier columns use rows no farther than \(B(q+i)\) for column \(i\), so each column needs only finitely many rotations. The scheduled times are at least \(2i+1\). Across columns \(i<i'\), a tie or reversal requires \(u'-u\ge(B+2)(i'-i)\), so the two recorded row pairs are disjoint. Thus each fixed finite schedule agrees with serial elimination. At a fixed layer only finitely many columns have started. To check column \(i\) at \(v=Bq+(B+1)i\), take a finite column list containing all those started by this time. All remaining rotations of this list belong to columns \(>i\) and fix row \(i\). In the final product the \(i\)-th column is \(\pm e_i\), so the same holds already at time \(v\) by inverting the remaining rotations. Later columns also fix this row. This proves the schedule assertion in the infinite-dimensional setting.

## 4. The stable swaps at order four

The polynomial module is taken modulo the vector subspace of finite spectral support. A nonzero polynomial applied to \(K_{\tau_1}\) can kill only finitely many energies, since the multipliers are distinct on distinct energy levels. The quotient is therefore torsion-free. The submodule generated by the finitely many product classes is free over \(\mathbb R[X]\). Its chosen lifts and the degrees in the product expansions can be fixed before the high cutoff. Projection above a sufficiently large cutoff removes the finitely supported remainders. There is no division by an unbounded inverse heat operator on the Hilbert space.

Applying \(F^{-1}\) to a dependence in (U8) preserves finite spectral support and commutes with \(D_1\). Thus polynomial independence gives linear independence of the entire ordered list, including all \(e_i\). The countable list is complete since every \(e_i\) occurs. Any finite layer of simultaneous exchanges is a permutation of the list, preserving these properties.

Let \(p_i(v)\) be the position of marked item \(i\). If \(p_i(v)>i\), then under the formula \(p_i(v)=\max(i,(a+1)i-v)\) the distance to the previous marked position is at least two. The gap is \(a+1\) if neither has stopped, and is at least two when only the previous one has stopped. If \(p_i(v)=i\), all preceding positions are marked. This proves the formula by induction, including the leading item. Each pair exchange changes only its two Gram–Schmidt vectors since the span of the pair and all subsequent preceding spans remain unchanged. The infinite simultaneous layer is an orthogonal direct sum of these two-dimensional changes and singleton identities. No finite prefix depends on infinitely many changes.

Once the initial marked segment is removed, consecutive marked positions have spacing \(a+1\). Starting at any ordinary position, the next \(a+1\) positions therefore contain at least \(a\) ordinary ones. The successor in the polynomial chain is the \(a\)-th such one, giving the forward span bound by \(a+1\). Symmetry gives the opposite bandwidth. At depth \(v\ge ai\) the first \(i\) positions are the first \(i\) eigenbasis vectors themselves. In particular all deleted rows at any depth are isolated eigenvectors of the first heat. The compressed matrix on the surviving slots is exactly the conjugate of the restricted first heat, without any new boundary coupling. Before this common conjugation that heat acts by a scalar on each input cube. Its commutation with every path factor follows on the entire space. In this case \(O\) is unitary, so there is no defect summand requiring an additional first motion.

## 5. The below-rank spectral-tail criterion

The theorem now explicitly includes the identification of the entire atomic cutoff and orders the square roots \(w_\lambda\) of the energy masses. The cutoff gives the upper spectral gap used in the necessity argument. Positive-gap pair Gram matching alone does not assert a gap on the whole hidden space.

**Necessity.** The first and last gaps at one base time remove the two known eigenvalue factors from each four-letter word. The resulting mixed central products give the Gram entries of all positively propagated pair products, with the first list reversed by self-adjointness. On the smooth side their closed span is the orthogonal sum of the spans of the projected products at each distinct energy. Indeed positive powers determine finite spectral measures on the complement of zero and the heat operator is injective. The resulting isometry \(U\) intertwines all steps on this span, with \(U^*(g_p g_q)=f_p f_q\). No commutation assertion on unobserved vectors is needed.

For any one step with an upper gap, the lazy operator contracts the complement of constants strictly, including any negative spectrum of the original step. A point mass density propagated by the lazy operator \(R\) times is supported in the graph ball. Its exponential convergence to one bounds the exterior probability exponentially. Bounded probes therefore give exponentially accurate truncations of the pair products in \(E_R\). The stated \(L^{4+\varepsilon}\) variant also follows by Hölder.

For \(r\) independent times the \(\binom{R+r}{r}\) monomials in these heat steps have distinct total times. Distinct real exponentials evaluated on distinct energies have the required square interpolation ranks by Rolle's theorem. Thus when \(n<r\) each \(v\in E_R\) has support on at most \(\dim E_{2R}=O(R^n)\) distinct energies, irrespective of multiplicity inside each energy. The same cap holds for the union of the supports. If it failed, select \(\dim E_{2R}+1\) supported energies and take a combination avoiding the corresponding finitely many proper kernels. For infinitely many times with a uniform jump bound, the union graph still has finite balls by packing. Arbitrarily many distinct single steps give the same argument already with \(\dim E_{R+1}\).

These simultaneous truncations give an exponentially small squared tail outside \(O(R^n)\) levels for the whole projected tensor. Rearrangement and a sufficiently small fixed multiple of \(j^{1/n}\) as radius prove (T1). The centered tensor-product Hilbert–Schmidt norm is basis independent. Positive moments at a single base time determine all the energy masses separately away from multiplier zero, so undetected mass at zero cannot change (T1).

**Sufficiency.** Each high projected pair span has dimension at most \(m(m+1)/2\), independent of its full multiplicity. After assigning \(L\) slots per cell the radius cost is \(O(1+(j/L)^{1/n})\). Choosing \(L\) before the auxiliary energy cutoff absorbs the exponential stationary normalization. For fixed \(j\) the tail rearrangement tends to zero as the cutoff grows, by square summability. Splitting into a finite prefix and a uniformly small tail proves (T2), with \(L\) fixed.

In (T3) the centered auxiliary pair variables have identity covariance on unordered pairs, including diagonal variance one. The independent signs have zero first and third moments. Thus tilting leaves the low law and sign covariance intact, preserves the low-sign orthogonality, and produces the prescribed pair coefficient exactly. The factor \(\sigma^{-2}\) cancels the two independent-auxiliary factors in the product of observed modes. The finite outcome probabilities are bounded below uniformly in the cells after fixing the cutoff. High coefficients in counting coordinates are the required product Fourier coefficients since the normalization contributes \(\sqrt{\pi_x}\). The remaining product error belongs to the common zero channel.

## 6. Passage to probabilities and verification limits

For both mixed constructions the low and conditional moment choices are made once. The common mean motion and its scalar multiples use a fixed conditional orthogonal decomposition. In the high block, counting normalization divides a site kernel correction by the symmetric mean entry in the positivity estimate. The extra term is bounded by the product of the high norm and the two label-vector norm bounds, divided by the uniform mean-entry floor. The polynomial losses are absorbed by the exponentially small high norm. For FTS the extra block is diagonal within a cell, yielding the stated simpler bound. In FMU the placement gives cell distance at most one, so no high entry lies outside the support of the mean motion. The lower heat-density estimate is uniform over the finitely many generators in FMU or the entire compact interval in FTS.

The low band and its complement reduce each step. Global high inputs, their orthogonal complements, unused labels, and cells away from their constant low components all have the strict required upper spectral bound. The common kernels kill the pair defects after any nonempty mixed gap. The fifth-order identity uses the full multiplier compression separately. This confirms the distinction between four and five observed letters. Neither conclusion requires a hidden semigroup.

I reran [the mixed finite diagnostics](five_mixed_checks.py). The 38 finite swap layers had maximum off-band leakage \(9.06\cdot10^{-13}\). The two 2,744-slot tests with exponents \(1\) and \(1/2\) had maximum identity residuals \(1.11\cdot10^{-15}\) and \(8.88\cdot10^{-16}\). Independently I checked 3,951 exact simultaneous layers on lists of 65 blocks, for \(a=1,\ldots,18\), verifying the marked position formula and the ordinary successor distance after each update. These finite tests exercise the recurrences, scheduling and locality. In particular a finite complement simulation is not evidence by itself for the infinite-dimensional unitary extension. The latter follows from §2 above.
