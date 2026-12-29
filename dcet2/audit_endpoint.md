# Endpoint audit and the hidden parity compression

**Verdict.** The compact families [IF](recognition_floor.md) and [J2](recognition.md) give the stated non-\(F_\sigma\) obstructions, including the uniform probability floors. I obtain additional conclusions below. Every IF comparison has an infinite-dimensional hidden subspace carrying the exact **compression** of the parity transition. Every full comparison of a feasible record in either family has complementary spectral values arbitrarily near the cutoff. For IF there are also infeasible parameters whose reached representation has a strict uniform gap below the cutoff. The compact families remain topological copies of the parameter cube after forgetting the orthonormal frame, and their respective feasibility sets are relatively \(G_\delta\)-complete.

The [cone estimates](recognition_cone.md) and the smooth [holding theorem](recognition_holding.md) work with the following two quantifier clarifications.

* The C4 construction has \(\eta\ge1/324\). If \(\eta\) denotes the exact infimum in (C2.1), equality to that constant is false. Section 6 below gives \(\eta\ge1/323\).
* The abstract extension of (H2.2) uses an essential norm at the top of multiplication. A nonzero absolutely continuous component alone is enough for the trace argument but does not ensure the spectral supremum is approached on weakly null unit vectors. Section 7 gives the general bound and a sharpening for smooth records.

## 1. Numerical margins and closed cutoffs

For J2, the denominator in (J2.1) lies in \([14,15]\) and the numerator at the stated box of coefficients lies in
\([1/2+7/(16\cdot30),\,1/2+15/(16\cdot25)]\).
The interval is invariant and the contraction factor is below \(1/14\). The smallest diagonal of \(K\) is bounded below by \(.5-.08-.04=.38\), with an off-diagonal row sum at most \(.08\). Thus \(K\ge .30 I\). The form of \(\beta I-K\) identifies the whole endpoint eigenspace with the square-summable solutions \(x_i=r_i x_{i-1}\). The positive root correction gives \(Q\Omega=\Omega\). The plane argument for strict inequality on \(\Omega^\perp\) works since a nonzero vector vanishing at zero cannot solve that recurrence. Strict inequality on each vector does not imply a uniform margin.

The first split has same-sign and opposite-sign blocks \(K+(u/2)e_0 e_0^T\) and \((u/2)e_0 e_0^T\). Splitting the two root signs again gives holding at least \((.71+.625)/2\), internal links at least \((.71-.625)/2\), cross-root links \(u/4\), and the two tail links of counting size \(a_1/\sqrt2\ge1/(30\sqrt2)>1/50\). The tail entries meet the same bound. The square of each counting entry is the product of the two directed transition probabilities, giving the claimed \(1/2500\) floor. Four roots and two states at level one give a maximal index distance of five. Normalization of \(v=f_+^2-f_-^2\) gives exactly the first antisymmetric coordinate \(2e_0/\Omega_0\). The positive moments of \(v\) therefore force its spectral measure off zero in every comparison. No band vector has multiplier \(1/2\). A nonzero endpoint atom rules out the full band, even if a competitor has negative eigenvalues.

For IF the recursion denominator lies in \([126,127]\) and its image bounds are
\[
 \frac{.75+(.5-s)\cdot .0058}{127}>.0058,\qquad
 \frac{.75+(1-s)\cdot .0061}{126}<.0061 .
\]
This also gives \(.75<u<.757\). Both boundary levels have unnormalized mass \(1/2\), while the level-zero mass is \(s^2\), giving exact detailed balance. The boundary difference is a zero mode of the unshifted \(Q\). On the symmetric boundary copy, intersection of a hypothetical violating plane with the zero-boundary subspace would force the tail vector proportional to \(h\). Equality requires the coefficient of the stationary vector in that plane to vanish, since its multiplier is \(1>\beta\). The positive tail vector cannot be orthogonal to the stationary vector. Therefore the upper form on the stationary complement is strictly below \(\beta\) pointwise in the vector.

The smallest tail diagonal of the index matrix exceeds or equals \(.25-3(.0061)=.2317\). The boundary diagonal after subtraction in (IF2) is at least \((1-.757s^2)/2-9\zeta>.499\). The smallest off-diagonal that can be reduced is bounded below by \(\min(.0058s,.75s^2)>.000045\), and loses at most \(7\epsilon\). The star edges absorb every possible negative form from the special edges since \(\zeta>14\epsilon\). This argument applies as well after extension by zero off the tail. No positivity in spectral order of an individual triple kernel is required.

There are \(18+18\cdot2\cdot9=342\) independent band directions. The row-sum estimate gives class eigenvalues at least \(1-18\zeta>.99\) before the shift. A boundary mark is orthogonal to the constant in its cell and has no cross-cell image, because the conditional arrival sign \(\sigma\) is centered. Its multiplier is \(b=.26\). The bracket in (IF4) is greater than \(.499-.235-9(.025)=.039\). For the exceptional triple centered at zero the lower endpoint is \(Y_1\) and its conditional arrival law is uniform, as needed by (IF7) and the induction. The smallest positive special transition on levels is at least \(s^2/2\), including the reverse probabilities at the first triple. Thus \(.4\epsilon s^2/48>10^{-14}\) is a valid floor after the shift. The boundary-to-tail part occupies \(432+432+144=1008\) consecutive addresses at most. All other edges have no larger range.

On each proper nonconstant tail character the flip multiplier is \(1/3\) or \(-1/3\). The total upper form bound is \(\beta/3+2(.0061)+9\zeta<.10\). The boundary block on the remaining directions is \(.235 I\). Reversibility bounds the two-sided coupling norm by \(us<.006\), from the two opposite conditional mass bounds \(u\) and \(us^2\). This leaves the whole mixed remainder strictly below \(.241\). The measured affine shift is applied to the **source**. Its lower bound \(.2 I\) justifies reached multiplication invariance. There is no assumption that an inverse affine shift of a competitor is stochastic.

## 2. Reconstruction in arbitrary IF comparisons

Let \(U\) be the propagated-word isometry from the source reached space \(\mathcal H\) into the comparison, with step \(R\). All orders and positive gaps are used here. The range equals the corresponding reached subspace of the comparison, by the definition as a closed word span. The shortening of outside waits in a Gram product uses the known invertible band action. Injectivity on the source reached space gives the compression in (IF6), irrespective of any kernel of \(R\).

For the transported class marks \(s_i\), the variables \(q_i=Rs_i=R(s_i^2)\) are nonnegative with sum one. Two different private-class \(q\)'s are orthogonal by the source class matrix. For \(i\ne j\), testing \(s_{i^*}^2\) against \(R q_{j^*}\), a positive linear combination of \(q_j,q_{j^*}\), forces both to vanish wherever \(s_{i^*}\ne0\). Two simultaneously nonzero private marks would thus annihilate every \(q_i\). The equations \(q_{j^*}=0\) then remove all the other core marks there, and \(q_j=0\) at a core neighbor removes the remaining core mark. Where no private mark is nonzero, the private \(q_{i^*}\)'s are positive multiples of the respective core \(s_i\)'s. This proves the class partition. Idempotence of each of its actual indicators makes the compressed multiplier an exact intertwining multiplier by equality of norms.

For each boundary level, positivity follows by applying the **propagated** sum of the nine squares to a neighboring class through an identity-index edge. No pointwise equality of an unpropagated actual square and an isometric image is needed. The two starts for the pair averages force level zero by disjointness of the earlier boundary indicators. The pair and triple outputs at the inductive step have positive coefficients on the next level, and their two earlier terms have disjoint supports. Thus the next level is nonnegative and reached. The isometric norms, orthogonality, and the sum equal to each class indicator then give actual level indicators.

For the signs, (IF7) uses \(3\) from the squared mark and the matching pair probability \(1/3\). At every start at least one of the two boundary identity matrices is absent. Hence the recovered symmetric matrix is positive pointwise. In a matrix with common diagonal the actual indicator, the off-diagonal absolute values are at most that indicator. Equality of the squared norms with the corresponding level masses then gives signs, and equality in the matrix Cauchy–Schwarz inequality makes the pair entry the product of the singleton entries. The two positive transfers at the next level again have disjoint earlier contributions. For \(i=0\) the uniformly reset lower endpoint supplies precisely the scalar identity matrix on \(Y_1\). This verifies the induction without assuming level multiplication intertwines on the whole reached space.

For initially square-integrable comparison marks the final paragraph of IF is valid with absolute integrability of every listed full word. The algebraic Gram construction first gives propagated square identities. After the private-class argument, class restrictions are bounded and extend to the closure. Once the boundary indicators have been recovered, the propagated sum of their nine squares is at most nine by positivity and preservation of one. Jensen and the nonzero boundary multiplier bound each actual mark. This avoids taking an unproved bounded multiplication operator on the full measured closure.

## 3. Every IF comparison contains the hidden parity compression

**Proposition EA.** Use the IF all-order record, without requiring a complementary cutoff in this proposition. In every comparison the recovered signs are uniform on the eight sign triples conditional on each class and tail level. Almost every transition with both endpoints in the tail preserves their parity. The whole class-level tail compression of the measured source step is unitarily represented as a compression of \(R\) on an infinite-dimensional subspace of \((U\mathcal H)^\perp\).

**Proof.** In the source the reached space is exactly the orthogonal complement of the triple sector. Indeed all tail level means and all six proper nonconstant sign characters on each such level have been recovered. The nine boundary marks of a cell separate its 24 states. Invariance under band multiplication gives all their singleton indicators by finite polynomial interpolation. The triple sector is orthogonal to the unit and invariant under the step and each band multiplication, so no more directions are reached.

Write \(E_{c,i}\) for the level indicators and \(X_j\) for the recovered global singleton signs, zero off the tail, using the corresponding interpretation in each model. On each actual level the first and second Walsh moments vanish by the isometry and the product identities. The third vanishes since the singleton is orthogonal to the pair on that level. The seven moments determine the uniform distribution on the eight triples. Let \(\tau=X_1X_2X_3\) and \(Z_{c,i}=E_{c,i}\tau\) in the comparison. For a finitely supported nonnegative source weight \(w\) on the class-level tail put \(Z_w=(Uw)\tau\).

Use independently two such weights \(w,w'\) on the two ends of the one-step observation. The expression
\[
 (Uw)(x)(Uw')(y)
 (1-X_1(x)X_1(y))(1-X_2(x)X_2(y))(1+X_3(x)X_3(y))
\]
is nonnegative. Its source analogue vanishes since no tail move flips just bits 1 and 2. In its expansion all terms except the triple agree by the reached identities, and the triple has positive sign. The source triple term equals its unsigned term since **every** source tail-to-tail move preserves parity. Therefore
\[
 \langle Uw,R Uw'\rangle
       \le\langle Z_w,R Z_{w'}\rangle
       \le\langle Uw,R Uw'\rangle .
                                                               \tag{EA1}
\]
The last inequality uses positivity and \(|Z_w|=Uw\). Taking the two weights to be arbitrary individual class-level indicators forces almost-sure parity preservation on the entire tail. Bilinearity and closure give equality of the compressed operator on the \(Z_{c,i}\)'s with the source tail compression on level functions, with their actual masses. In particular
\[
  E_{\rm tail} R Z_{c,i}
                   = \tau E_{\rm tail} R U E_{c,i}
\]
in the comparison. Only indicator multiplication on the actual probability space is used here.

Every \(Z_{c,i}\) is orthogonal to all reached tail modes by conditional uniformity. For a source vector \(v\) supported at one boundary level in class \(c\), with zero conditional mean at that level, choose the class \(d\) joined to \(c\) by the private edge, in either direction. Write \(\mathbf1_c,\mathbf1_d\) for actual class indicators. The source transfer across this edge resets the boundary signs and preserves the level, so \(\mathbf1_d R Uv=0\). Conversely
\[
                  \mathbf1_c R Z_{d,i}=.4\zeta Z_{c,i}.
\]
Indeed the unsigned level transfer is exact and supported on the corresponding tail level, and (EA1) fixes the relative parity there. Positivity excludes any additional value away from this level. Since \(Uv\) is supported on class \(c\), reversibility now gives
\[
       .4\zeta\,\langle Z_{c,i},Uv\rangle
            =\langle Z_{d,i},R Uv\rangle=0.
\]
Boundary means have already been recovered as level indicators. Different classes are disjoint, so this proves orthogonality to the entire reached space and the proposition. \(\square\)

The compression identity alone need not give invariance of the span of the \(Z_{c,i}\) under \(R\). Unmeasured boundary outputs could remain. In the convergent-sum case use \(w_i=h_i/\sqrt{\rho_i}\) independent of class, and zero on the boundary. Then (EA1) gives the exact quotient \(\langle Z_w,RZ_w\rangle=\widehat\beta\|Z_w\|^2\). This excludes every full cutoff. If the weak upper bound is imposed, equality forces \(RZ_w=\widehat\beta Z_w\) by spectral calculus, yielding an actual hidden endpoint eigenvector. In the source that eigenline is unique. Equality in the class form estimate forces every class difference on the star and private edges to vanish, and (IF1) then leaves only multiples of \(h\).

## 4. Essential edges and endpoint regimes

**Proposition EB.** For the Jacobi operator \(K\) in either IF or J2, write \(\lambda_{\rm e}=\sup\sigma_{\rm ess}(K)\). Then
\[
  \lambda_{\rm e}=\beta\quad\Longleftrightarrow\quad
  \text{for every }m,N\ge1,\quad
              \sup_{i\ge N}\prod_{j=1}^{m}r_{i+j}=1 .            \tag{EB1}
\]
For IF the upper essential edges of the full source, the reached restriction and the parity compression all equal \(.6+.4\lambda_{\rm e}\). For J2 the full source upper essential edge equals \(\lambda_{\rm e}\).

**Proof.** Use the unilateral weighted shift \(T\) with \((Tx)_i=r_i x_{i-1}\) for \(i\ge1\), zero at zero. The coefficients \(a_i/r_i\) in the Jacobi form are bounded above and away from zero. On vectors supported in a tail excluding zero the form is therefore comparable to \(\|(I-T)x\|^2\). If (EB1) fails, the restriction of \(T^m\) to a suitable invariant tail has norm at most some \(q<1\). The inverse of \(I-T\) there has norm at most \(m/(1-q)\), by grouping the series in blocks of length \(m\). The finite-codimension form bound gives \(\lambda_{\rm e}<\beta\). It also gives geometric decay of \(h_i\) along every \(m\)-th index, so \(\sum h_i^2<\infty\).

If the product condition holds, choose arbitrarily remote runs of length \(m\) with product greater than \(1-1/m\), hence every ratio greater than \(1-1/m\). On the normalized indicator of the run, the two boundary differences have total squared norm at most \(2/m\), and the interior differences contribute at most \(1/m^2\). These vectors tend weakly to zero with Rayleigh quotients tending to \(\beta\), proving the converse.

In J2 the symmetric part differs from \(K\) only at its first diagonal, and the antisymmetric part is \(K\). The root splits add only two dimensions. For IF, work before the affine shift. The class-symmetric level functions reduce the operator to \(Q\), a finite augmentation of \(K\), and belong to the reached space. All class-level forms together are bounded above by \(I_{18}\otimes Q\), so their upper essential edge is exactly \(\lambda_{\rm e}\). The triple sector has the same upper edge by the tail form comparison and equality on class-symmetric coefficients. Long normalized indicators arbitrarily far in the tail show
\[
          \lambda_{\rm e}\ge .25-3(.0061)+2(.0058)=.2433 .
\]
The remaining infinite sector has upper form bound below \(.241\), and the band is finite. This proves the claims. \(\square\)

Consequently every feasible parameter in either family has \(\lambda_{\rm e}=\beta\). For IF all competitors have the same reached restriction by positive-gap Gram matching. Under the weak upper bound their hidden essential edge also equals \(\widehat\beta\), by the weakly null vectors in the parity compression of EA. For J2 even the fourth tensors alone force arbitrarily near-endpoint spectral mass on a feasible parameter, since \(e_0\) is cyclic for the tridiagonal matrix with positive off-diagonals and its spectral measure is determined off zero by these tensors. **No feasible record in either family admits a uniform complementary upper margin** in the corresponding protocol.

Infeasible IF parameters can have either visible behavior. If \(r_i=1/2\) throughout then \(a_i=a\) is constant and \(\lambda_{\rm e}=\beta-a/2\). This follows from the constant tail diagonal \(\beta-5a/2\), the upper off-diagonal bound \(2a\) and long tail indicators. The reached representation has no eigenvector at \(\widehat\beta\) and therefore has a strict uniform margin, yet the hidden endpoint is forced in every weak comparison. Alternatively concatenate one ratio \(1/2\) followed by \(j\) ratios equal to one for each \(j=1,2,\ldots\). Then \(\sum (j+1)4^{-j}<\infty\) gives an invisible eigenline, and (EB1) simultaneously gives visible essential accumulation. For a feasible example take all ratios one.

## 5. Forgetting the frame and the relative complexity

**Proposition EC.** For IF and J2 the parameter cube still embeds homeomorphically into the compact family after quotient by orthogonal band changes preserving the unit and step. For this injectivity it is enough to use the fourth tensors with gaps \((1,k,1)\). Relative to either compact family, the full-cutoff feasibility sets are \(G_\delta\)-complete under continuous reductions from Cantor or Baire space. The feasibility statement uses all positive-gap words for IF, and only the stated fourth tensors and band data for J2.

**Proof.** Let \(f_a\) be an orthonormal basis of the boundary eigenspace in IF, with measured multiplier \(\widehat b=.6+.4(.26)=.704\). It is intrinsic since the entire class spectrum lies strictly above it. Each boundary cell has the same stationary mass \(m_0=(1-s^2)/36\). The basis-independent function \(S=\sum_a f_a^2\) equals \((9/m_0)\mathbf1_\partial\) in the defining source, where \(\partial\) is the union of the two boundary levels in all classes. The contraction
\[
      \widehat b^{-2}\sum_{a,b} C(f_a,f_a,f_b,f_b;1,k,1)
                        =\langle S,\widehat P^k S\rangle
\]
thus gives all the scalar moments of the normalized boundary indicator. The missing zeroth moment is fixed. On class-symmetric level functions with equal values on the two boundary levels, the operator is tridiagonal in normalized counting coordinates ordered as the merged boundary, tail zero, tail one, and so on. All its first off-diagonals are strictly positive, including the initial one \(.4us\). Consequently this indicator is cyclic in that subspace. Gram–Schmidt on its successive powers with positive leading coefficients reconstructs every Jacobi entry, since the \(j\)-th power has positive entry at the \(j\)-th coordinate and none beyond it. Removing the known affine shift in this reconstructed matrix recovers all tail entries of \(K\). This reasoning is solely for parameter identification inside the explicit family.

For J2 take the two-dimensional nonconstant eigenspace of multiplier \(b\), in any orthonormal basis \(f_a\). The two contractions
\[
 T_k=b^{-2}\sum_{a,b} C(f_a,f_b,f_a,f_b;1,k,1),\qquad
 S_k=b^{-2}\sum_{a,b} C(f_a,f_a,f_b,f_b;1,k,1)
\]
are invariant under orthogonal changes of basis. In the original signs \(f_+f_-=0\), so \(2T_k-S_k=\langle v,P^k v\rangle\) with \(v=f_+^2-f_-^2\). The same Jacobi recovery therefore yields \(K\), using its fixed zeroth moment after normalization. For either family the common recurrence
\[
      r_1=(\beta-K_{00})/a_1,\qquad
      r_{i+1}=(\beta-K_{ii}-a_i/r_i)/a_{i+1}
\]
gives every parameter. The parameter-to-record maps are continuous by fixed finite branching and stationary domination. The frame quotient is Hausdorff since the frame group is compact and acts by tensor isometries. Compactness and injectivity prove the assertion.

For the descriptive statement use the divergent-sum criterion proved for IF and J2. Its set is a \(G_\delta\) by continuous finite partial sums. To verify completeness directly, any \(G_\delta=\bigcap_n O_n\) in Cantor or Baire space reduces to the event of infinitely many ones in a binary sequence. At stage \(i\) record the largest \(n\le i\) such that the input cylinder of length \(i\) is contained in \(\bigcap_{j\le n} O_j\), allowing \(n=0\). Output a one on strict increases. The counts are nondecreasing, unbounded exactly on the desired set, and each output depends only on a finite prefix. Now at binary stage \(k\ge1\) emit a ratio \(1/2\), followed by \(4^k\) ratios one if the bit is one. The contribution to \(\sum h_i^2\) at this stage is \(4^{-k}\) plus the bit. Each finite parameter prefix is determined by finitely many bits. This proves completeness by continuous composition. For the related construction without the common floor see [IR2–IR3](review_invisible.md). No global descriptive upper bound outside these compact families is inferred. \(\square\)

## 6. The positive cone and Schatten estimates

In C2 the absolute-value operation preserves weak nullity of bounded sequences in counting coordinates because it preserves convergence to zero at each fixed coordinate. The upper essential edge therefore equals the essential norm for a symmetric nonnegative-entry step. Weakly null unit vectors attaining this upper edge are approximate eigenvectors. To see this, for each \(\epsilon>0\) discard the finite-dimensional spectral space above the upper edge plus \(\epsilon\), then bound from the Rayleigh quotient the mass below the upper edge minus a fixed \(\delta>0\), and let \(\epsilon\downarrow0\). Their nonnegative versions give the same conclusion. A uniform lower bound on the projection norm transfers the approximate eigenvectors to the reducing subspace. In the converse, failure of a uniform margin at a complete finite cutoff makes the essential edge equal to the threshold. If the reached essential edge lies below it, the projections of the constructed remote vectors tend to zero. For a finite-dimensional reached restriction this last property follows directly from weak convergence. One can use the convention \(s(K)=-\infty\) for the empty essential spectrum.

For IF itself the positive-cone constant is **exactly \(1/2\)**. Its missing space consists of one normalized parity direction per tail cell. Each such direction has four equal positive and four equal negative entries in counting coordinates. The squared projection of a nonnegative vector on this direction is at most half its squared norm in that cell, with equality on a constant supported on the four positive entries. Boundary directions are fully reached. This verifies (C2.1) and independently explains equality of the visible and full upper essential edges, including in the parameter with an isolated hidden eigenline.

In C3 the strict column cutoff \(r_i<t\) gives a strict norm bound on each nonzero vector supported there by the row Cauchy–Schwarz inequality. It need not give a uniform strict operator bound, and none is used. For the other estimate the normalized nonnegative columns have at least \(\eta/2\) squared mass on the indicated reached spectral window. Their Bessel bound is \(D\) by support counting, so the constant \(2D/\eta\) follows. Summing the positive-column inequality for \(P^m\) gives the Hilbert–Schmidt bound without degree restrictions. The counting integrals work also below Schatten exponent one. The path in the stationary tail estimate uses distinct vertices, since amplitudes at least double at every step before the finite set. Thus the rearrangement product bound is valid.

For C4 the quadratic-character projection kernel follows by expanding \((x\cdot y)^2\). The bound \(E_j(x,y)\ge-q_j/(2N_j)\) means that the adverse contribution of the whole block is at most \(\Omega_x\Omega_y/2\). The chosen series of visible eigenvalues costs at most \(\sum_{n\ge1}2^{-n-4}=1/16\) times this rank-one scale before the block term. The remaining lower bound is strictly positive, and the unsplit root diagonal exceeds \(1/2\). The basis recursion has dense span since the residual coefficient of each fixed old basis vector tends to zero. Every new vector has nonzero root entry. Thus the cyclic restriction on \(\mathcal H_0\) recovers every visible eigenline, even if a hidden eigenvalue coincides with one of them. The multiplicity \(q_j(q_j-1)/2\) and eigenvalue \(m_j/q_j\) give finite square sum and divergent \(p\)-sum for every \(0<p<2\).

There is a numerical distinction in the C4 statement. Its proof supplies a lower bound on the infimum \(\eta\) in (C2.1). In fact let \(f\) be a real unit homogeneous quadratic on a block, in probability normalization. Both sign parts have \(L^1\) norm at least \(1/18\). Each then has support probability at least \(1/324\) by Cauchy–Schwarz, so each support probability is at most \(323/324\). Applying Cauchy–Schwarz once more gives
\[
                       \|f^\pm\|_2^2\ge 1/323.
\]
Summing over disjoint blocks and projecting a nonnegative unit vector off their quadratic spaces gives \(\eta\ge1/323\). Thus \(1/324\) is a valid conservative constant, but not the exact infimum. This correction has no effect on the sharp Schatten exponent.

## 7. Holding probabilities and the sharp norm used in H2

For the nonconstant smooth \(f\) of H2, the reached space reduces multiplication by \(f\), since it reduces the injective heat and is closed under its propagated products. Thus \(K\) in the intertwining identities is injective on that space. For the defect \(D=GU-UM_f\) one obtains \(AD=0\) and \(K U^*D=0\), hence \(U^*D=0\). On the nonzero absolutely continuous component of the cyclic law of \(f\), restrict to a bounded positive-measure part of the line where the density is positive and finite and the singular measure vanishes. The resulting inclusion \(J\) from Lebesgue \(L^2\) is an isometry. The truncated Hilbert kernels in H2 have uniformly bounded Fourier multipliers by the Dirichlet integral estimate. Their commutators with the coordinate have kernels tending in Hilbert–Schmidt norm to the constant one. Taking a weak operator subsequential limit gives precisely the desired rank-one commutator, with positive trace \(|E|\). In the expansion using \(Y=UJ,\ R=DJ\), both error traces vanish by \(Y^*R=0\). The atomic diagonal of the full commutator is zero. Trace class of \(D\) would therefore give a contradiction. Since \(D\) is bounded and lands in the actual kernel, that kernel must be infinite-dimensional.

The finite-exterior selection in H2a works even with infinitely many endpoint eigenvalues. It removes all directions strictly above the threshold on an exterior compression, without assuming a uniform spectral gap there. Add the neighbors of the first removed set. An equality vector outside the larger set would have an absolute value that attains the upper bound for the first compression. Its zeros at the exterior neighbors propagate through each component by nonnegative entries. Thus all the required inequalities are strict on individual nonzero vectors outside the larger finite set. This proves the restriction injection on the kernel and forces infinitely many sites strictly below \(\beta/2\). The spectral sharpness example with split pairs has a strictly smaller holding probability at every tail pair but limit \(\beta/2\), as claimed. It concerns an abstract infinite kernel.

**Proposition ED.** In H2 put
\[
 m_f=\|M_f|_{\mathcal H}\|_{\rm ess},\qquad
 M_{\rm tail}=\limsup_{x\to\infty}|g(x)|.
\]
Under the positive off-diagonal floor hypothesis the stronger inequality is
\[
 \beta-2h\ \ge\
 \frac{\alpha^2(1-b)^2}{\beta(\sqrt2+\sqrt{2+4\alpha})^2}
                       \frac{m_f^2}{M_{\rm tail}^2}.             \tag{ED1}
\]
The expression is asserted for \(m_f>0\). The compression \(U^*GU=M_f\) gives \(M_{\rm tail}=\|G\|_{\rm ess}\ge m_f\). In the smooth setting \(m_f=\|f\|_\infty\), so (ED1) implies the original estimate and may improve it.

**Proof.** Use a weakly null unit sequence \(\xi_j\) in the reached space attaining \(m_f\), for example an orthonormal sequence in increasingly narrow spectral windows of \(|M_f|\) at its upper essential edge. Write \(v=U\xi_j,\ w=|v|,\ \gamma=\beta-2h\ge0\), taking real vectors. Compactness of the reached heat and boundedness of the multiplication give \(Av,AGv\to0\). For any weakly null unit sequence \(z\) the absolute-value inequality and the finite-dimensional upper outliers imply \(\liminf\langle z,Az\rangle\ge-\gamma\). Therefore the essential spectrum lies in \([-\gamma,\beta]\), and \(\liminf\langle w,Aw\rangle\ge2h\). The scalar inequality \((\beta-\lambda)^2\le(\beta+\gamma)(\beta-\lambda)\) on this interval gives
\(\limsup\|(A-\beta)w\|^2\le2\beta\gamma\), after discarding fixed-distance finite spectral outliers. These arguments use only the weak upper cutoff.

Fix \(M'>M_{\rm tail}\). Exclude the finitely many vertices with \(|g|>M'\) and all edges incident to them. Local finiteness makes this an exclusion of finitely many edges. Their contributions to the unsigned and signed gradient sums, to \(R=\sum_{x,y}w_x^2p_{xy}(g_x-g_y)^2\), and to the reverse-weighted sum in (H2.7) tend to zero, since the weakly null vectors tend coordinatewise to zero. The original signed gradient identity and (H2.5) therefore give \(E\le4(M')^2\gamma+o(1)\) for the unsigned sum. On the retained edges the error term in (H2.7) is bounded by \(2M'\sqrt R\,\|(A-\beta)w\|\) by Cauchy–Schwarz. The off-diagonal floor controls the left side by \(\alpha R-o(1)\) from below. With \(L=\limsup\sqrt R\) this yields
\[
 \alpha L^2\le4\beta(M')^2\gamma+2M'L\sqrt{2\beta\gamma}.
\]
The positive root of this quadratic is \(M'\sqrt{\beta\gamma}(\sqrt2+\sqrt{2+4\alpha})/\alpha\). On the other hand, Jensen using the eigenprobe and then compression give
\[
           R\ge(1-b)^2\|Gv\|^2\ge(1-b)^2\|M_f\xi_j\|^2 .
\]
Letting \(M'\) decrease to \(M_{\rm tail}\) proves (ED1). \(\square\)

On a connected smooth source the image of a nonconstant continuous \(f\) is an interval and every nonempty open subinterval has positive probability. The cyclic space of \(1\) contains normalized indicators of disjoint intervals approaching the maximal absolute value. These give the weakly null maximizing sequence and prove the smooth norm equality. For an abstract cyclic multiplication law, a nonzero absolutely continuous part can coexist with an isolated atom of larger modulus. In that case the atom may give only a finite-dimensional spectral subspace. Thus using the full supremum in the abstract statement needs the additional maximizing-sequence hypothesis. The nonzero absolutely continuous component still ensures \(m_f>0\) and supplies the trace argument.

**Finite checks.** I reran [the IF rational test](recognition_floor_checks.py) on 512 prefixes, its boundary balance, special transfers, sign rules and scalar inequalities. A separate rational calculation for J2 checked 512 prefixes, using eight endpoint choices for \(r_i\) independently in \(\{1/2,1\}\) and both terminal values \(1/30,1/25\) for the final recursion coefficient. All row sums, interval bounds, diagonal margins and split-root floor checks passed. The checks test the formulas. The infinite endpoint and descriptive conclusions follow from the proofs above.
