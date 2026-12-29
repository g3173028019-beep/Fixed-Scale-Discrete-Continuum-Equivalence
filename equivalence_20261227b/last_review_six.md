# Independent review of six and eight observations on the product

**Verdict.** [L6](last_six.md) and [LAH](last_analytic.md) pass. I found no gap in the order-six adjoint, the odd-even stack, the second family of translates or the analytic tower. Graph radii in the exponential count are integers. Sections 4–5 give stronger counts at eight. The first uses the hypotheses already imposed. The second uses an additional probability-one event for the same random density.

## 1. The sixth-order isometry and the adjoint

Pair two smooth halves with at most three insertions each. These have the form \(K_{\alpha}M_{b_1}K_{\beta}M_{b_2}K_{\gamma}b_3\) or shorter versions, with each displayed gap nonempty. In their Gram product all gaps are still positive. On the atomic side the first sequence is reversed, and at the central join the gap is \(P_\alpha^* P_{\alpha'}\). This is a permitted composition whether or not the individual steps commute. Unit letters handle unequal half lengths. Adding any listed step to the outer propagation stays within the same family. Thus the isometry intertwines each listed step on the closed span.

The even-even space \(E\) lies in the pair space by the product spectral calculation of [NM](next_metric.md). In each variable the three odd coordinates have positive sum of squares bounded away from zero. For odd-odd inputs the expansion into products of letters and even-even inputs uses coefficients \(w(x,y)f_i(x)h_j(y)/((\sum f_k^2)(\sum h_l^2))\). These are even-even \(L^2\) functions. The other sectors require one or no odd factor. By bounded multiplication and density of the range of a positive heat, propagated triples span all of \(L^2\) after closure. In particular the right side of (L62) is defined on all pair inputs, also when multiplication leaves the pair space.

For each single listed step self-adjointness gives \(U^*P_t=K_tU^*\). Applying this to (L62) and using injectivity of \(K_t\) gives (L63) on \(\mathcal H_2\). The adjoint needed for (L64) comes from the **propagated** identity, with the restriction made before adjointing:
\[
 P_t M_{g_b}U\Pi_E=U K_t M_b\Pi_E,\qquad
 \Pi_E U^*M_{g_b}P_t=\Pi_E M_b K_t U^* .
\]
For \(b=f\otimes1\), \(\Pi_E M_b=M_b\Pi_O\), where \(O=\mathcal O_1\otimes\mathcal E_2\). Parity commutes with the heat. The left side on a site vector costs at most one support step, followed by a diagonal operation. This proves (L64) without having to lift an odd coordinate vector separately or to assume invariance under atomic multiplication.

## 2. The odd-even stack and the two time counts

The genuine observed pair \((f\otimes h)(f\otimes1)\) gives \(e^{-s\lambda_h}U(e^{-sL_1}f^2\otimes h)\) after propagation. Removing the scalar costs \(e^{O(T)}\), absorbed in [LD4](last_density.md). Thus \(W\) has dimension \(k\asymp B^2\), with the stated supremum and first-factor tail bounds. The first cut at \(B^6\) dominates the interpolation loss \(O(TB^2)=O(B^4)\). After the cut, multiplication by the three fixed first-factor letters gives gradient norm \(O(B^3)\) on unit inputs, so the cut at \(B^8\) costs \(O(B^{-1})\) in norm. The lower singular bound of the stacked multiplication before that cut is \(\min_x(\sum f_i(x)^2)^{1/2}>0\). No such bound on a single one of the three multiplications is assumed.

By (L63) all three true columns are in \(O\). Each joint output restriction is the same cut first-factor stack tensored with the projection of \(h^2\) to one second-factor window. Its singular bounds therefore scale with precisely the norm of that projection. The fixed rescaling affects only constants. For \(Q\asymp B^{5r+10}\) the inter-window gaps exceed \(B^8\) and the window count dominates \(J_D=O_r(B^{4r})\). The truncation error \(O(e^{-cD})\) is negligible compared with \(e^{-C\log^2 Q}\).

A dependence of translated **stacked columns** gives a single vector exponential polynomial, with the same coefficients in each of its three component equations. The Gaussian variation and summation-by-parts estimates use only ordered orthogonal restrictions and the two singular bounds. They remain valid when a total energy has multiplicity, since each tested projection commutes with the total heat. This gives \(kJ_D\) independent vectors in \(\mathscr R_O(2D)^{\oplus3}\), so the factor of three in (L65) is correct.

For (L66), pairing against any even eigenfunction in the second variable gives first-factor heat vectors at the stated times, and multiplication by \(f\otimes1\) commutes with this operation. The full multiplied vector is in the heat range by the hypothesis of (L66). LAH therefore gives a constant slice, which vanishes by oddness. This also proves injectivity of the shifted map. In a relation between its translated images, canceling the smallest smooth heat is valid by injectivity. The remaining terms are in the range of the smallest positive time difference, irrespective of its size. Thus the second \(J_D\) factor in (L67) is exact. The radius \(3D+1\) includes the single step of (L64). Since \(D\asymp B^{2+2/a}\), the gain over \(2r\) is \(a/(a+1)\) with the same arithmetic quantifiers as LD.

## 3. The analytic argument and the eight-letter conclusion

The real part of \(((p+\mathrm i e)\cdot\omega)^{B^2}\) is even, has round \(L^2\) norm at most one and circle derivative of order \(B\) of modulus \(B^{2B}\) before normalization. The line-slicing probability in LAH is summable over dyadic \(B\), simultaneously after the countable intersections over points and factorial constants. This excludes any analytic patch in the round analytic structure.

In (LAH3) the factor is exactly \(a=s\rho\) in stereographic coordinates. The denominator uses only \(V_0\). In (LAH7) the extra distance powers on the two gradients sum to two, precisely the surplus required for the source in (LAH8). At order \(j=k\), the only terms requiring an unknown derivative are those with all \(k\) derivatives on one gradient. After division by \(T_l\), the weight of the unknown \(z_0\) includes
\[
          \frac{(k+1)!(l+1)!}{(k+1)(k+l+1)!}
                =\frac{k!(l+1)!}{(k+l+1)!}\le1 .
\]
For \(j<k\) splitting the weight sum at \(k/2\) gives \(O(1)+O(k+1)\), offset by the interior radius factor \(1/(k+1)\). Choosing the radius parameter first and the spatial constant second closes the estimate at \(l=0\), then at every \(l\). No supremum over an uncontrolled tower level is used. The gradient-flow argument needs only finitely many critical points, as supplied by near-round \(C^2\) control.

At order eight the fourth halves give (L62) on all inputs. Point evaluation after second-factor heat is a bounded linear functional, so partial evaluation preserves the first-factor heat time. The density and continuity argument for \(f\otimes h\) is valid. The intersection of the two images at one more step can have dimension one, which accounts for the subtraction in \(2d_D-1\). Independence of the three first-step columns follows from the absence of positive-volume level sets as claimed. The stated bound follows.

## 4. A fourfold dimension recurrence at eight

Here is a strengthening using only the single-letter conclusion of LAH. Fix one positive listed time \(t\), and on the two factors use \(A_i=e^{-t L_i}\). Put \(W_1=\operatorname{span}\{1,f\}\), \(W_2=\operatorname{span}\{1,h\}\), and \(P_i\) the orthogonal projection onto \(W_i^\perp\). Write \(T_{1,0}=A_1,\ T_{1,1}=M_f A_1\), and use \(h\) on the second factor. Then
\[
                 T_{i,0}u_0+T_{i,1}u_1\in W_i
                          \quad\Longrightarrow\quad u_0,u_1\in W_i . \tag{S1}
\]
Indeed the second term is a heat vector since both \(W_i\) and the first term belong to the heat range. LAH makes \(A_i u_1\) constant. Subtract and use \(A_i^{-1} W_i=W_i\) in the sense of inverse images.

More generally, suppose two finite families \((T_{1,a})\), \((T_{2,b})\) of cardinalities \(p,q\) satisfy the sum version of (S1), that a sum in \(W_i\) forces every input into \(W_i\). Put \(P=P_1\otimes P_2\). Then
\[
     P\sum_{a,b}(T_{1,a}\otimes T_{2,b})u_{ab}=0
                           \quad\Longrightarrow\quad Pu_{ab}=0
                                       \quad\text{for every }a,b . \tag{S2}
\]
Take the partial inner product in variable two against \(z\in W_2^\perp\). The sum of the first-factor terms is in \(W_1\), so for each \(a\) the sum over \(b\) of the partial inner products of \(u_{ab}\) against \(T_{2,b}^*z\) lies in \(W_1\). Pair with any \(y\in W_1^\perp\). Varying \(z\) shows that the sum of \(T_{2,b}\) on the \(y\)-slices of \(u_{ab}\) belongs to \(W_2\). The second-factor hypothesis puts each such slice in \(W_2\). This proves (S2).

At eight observations let \(\mathscr R(D)\) be the full unprojected row space of L6 §5. If the product motions in (S2) are among the available adjoint moves, choosing any lifts of a basis of \(P\mathscr R(D)\) gives
\[
               \dim P\mathscr R(D+1)\ge pq\dim P\mathscr R(D).   \tag{S3}
\]
This argument uses (S2) for a relation among all projected images. It does not require that any \(T_{i,a}\) induce a map of the quotient.

For the two-letter families above \(pq=4\), and in fact \(\dim P\mathscr R(1)\ge4\). To see this put \(w=K_t U^*\delta_o\ne0\), smooth by the heat. Write \(V_1,V_2\) for the full four-dimensional observed factor spaces. No nonzero element in either vanishes on an open set. Applying successive powers of the Laplacian to such a vanishing relation separates the four distinct energies by Vandermonde, and individual letters have no open zero sets. At any second point \(y\) with \(w(\cdot,y)\ne0\), multiplication by that slice on \(V_1\) is injective. Its projection by \(P_1\) has rank at least two. Choose \(b_1,b_2\in V_1\) so \(u_i(y)=P_1(b_i w(\cdot,y))\) are independent on a nonempty open set of \(y\)'s, using continuity. The functions
\[
                   u_1(y)c_1(y)+u_2(y)c_2(y),\qquad c_i\in V_2,
\]
form a space of dimension eight by that independence and the open-set property. The kernel of the further projection in variable two lies among functions of the form \(a_0+h(y)a_1\) with fixed first-factor vectors. Values at two points where \(h\) differs determine such a function, and at each point the possible values lie in a space of dimension at most two. Equality almost everywhere here extends pointwise by continuity in \(y\). Thus the kernel has dimension at most four. All these functions before projection come from the observed product letters applied to \(w\). This proves the start, giving
\[
                            |B_D(o)|\ge 4^D\qquad(D\ge1).         \tag{S4}
\]

## 5. Sixteenfold growth on the same probability-one family

**Additional assertion.** On a probability-one event for the same law, the product can be chosen to satisfy
\[
                     |B_D(o)|\ge 16^{D-2}\qquad(D\ge2)          \tag{S5}
\]
at eight observations. The event does not depend on any time list. The proof below supplies the extra spectral hypothesis used for this strengthening. In particular the hypotheses of the deterministic single-letter lemma alone are not invoked as a substitute for independence of energy sums.

### The additional spectral event

Almost surely the entire single-sphere spectrum is simple, and its positive energies are linearly independent over \(\mathbb Q\). Here simplicity includes separation between the two parities. Work on the same open even-density ball in the logarithmic Banach space of [NO](next_octaves.md). Within either parity the finite-prefix splitting proof of NM applies. A persistent equality of simple opposite-parity positive levels would, on differentiating against all even polynomial density directions, give equal squares of the two normalized eigenfunctions pointwise. This is impossible. For example take a polynomial density in the putative open set. Both eigenfunctions are analytic by the round harmonic tail proof of (NM3), now at their fixed common energy. They agree up to sign on an open patch and hence everywhere, contradicting parity. Thus full finite-prefix simplicity is dense and open when the last gap is included.

On a full simple-prefix neighborhood suppose an energy relation \(\sum_i a_i\lambda_i=0\) holds identically with fixed coefficients on a finite list of distinct positive levels. Differentiating gives the even identity \(\sum_i a_i\lambda_i\phi_i^2=0\) for eigenfunctions normalized in \(\rho\,d\sigma\). For any pointwise polynomial identity in these eigenfunctions and their energies the derivation of NM §1 applies with \(X\phi_i=\lambda_i\phi_i,\ X\lambda_i=0\). Indeed derivatives of each eigenfunction along even polynomial directions extend boundedly from even \(L^2\) to \(H^2\) by the fixed reduced equation. Differentiating the positive Laplacian chain rule leaves \(h XQ\) plus compact terms from \(H^2\hookrightarrow H^1\) and scalar derivatives. Multiplication by \(XQ\) from even \(L^2\) can be compact only if \(XQ=0\), by symmetrized disjoint indicators. Apply \(X^j\) to the identity of squares and integrate at the given density. This gives
\[
                         \sum_i a_i\lambda_i^{j+1}=0
                                        \qquad (j=0,1,\ldots).
\]
Vandermonde forces every \(a_i=0\).

To pass from absence of open identities to probability one, apply the analytic line argument of NO §3 to the discriminants of full finite clusters and then to each rational relation on simple-prefix charts. On a small contour chart these are analytic in finite polynomial perturbations with continuous directional derivatives, by the resolvent formula used there. The spectral discriminant is independent of basis. At any zero some arbitrarily small even polynomial perturbation makes the test nonzero by the density just proved and density of polynomials. One finite directional derivative in that direction at the zero is then nonzero and stays so on a neighborhood. The logarithmic space is separable, so countably many such neighborhoods suffice. On each, condition on all but one block containing that polynomial direction and integrate on parallel lines. The zeros there are isolated locally and have measure zero. Intersect over the countable charts, prefixes and rational relations. Constant metric rescaling preserves these properties within the second factor. No independence between the spectra of the two factors is assumed.

### The four-letter sum on one sphere

In one factor write \(f_0=1\), \(f_i\) for the odd triple, \(V=\operatorname{span}\{f_0,f_1,f_2,f_3\}\) and \(A=e^{-tL}\). I claim
\[
                 \sum_{i=0}^3 f_i A v_i\in V
                          \quad\Longrightarrow\quad v_i\in V
                                              \quad(0\le i\le3). \tag{S6}
\]
First let \(u_i\) and \(y=\sum_{i=1}^3 f_i u_i\) all be heat vectors. The times may be reduced to their positive minimum. We have
\[
                         Ly=\sum_{i=1}^3 f_i(L+\lambda_i)u_i .   \tag{S7}
\]
To justify this, the difference of the right and left sides is \(b=2\rho^{-1}\sum_i\langle df_i,du_i\rangle_{g_0}\). If \(b\) were nonzero on a disk, in the same round coordinates as (LAH3) the coefficient there would be
\[
                    a=\frac{2\sum_i\nabla f_i\cdot\nabla u_i}{b}.
\]
Use the tower for \(Y=(y,f_1,f_2,f_3,u_1,u_2,u_3)\) and \(V_l=(L^lY,L^{l+1}Y)\). The denominator is a polynomial in \(V_0\) and the numerator is a finite sum of products of two first derivatives. In (LAH7) each product separately has the stated bound with the same unknown \([V_0]_{k+1}\). Summing only changes the fixed constant. Equations (LAH8) and the remaining induction are unchanged, and force analyticity of \(\rho\) on a smaller disk, impossible. Thus \(b=0\), proving (S7).

For each integer \(k\), \(L^k y\) and \((L+\lambda_i)^k u_i\) are still heat vectors at half the original common time. Inducting by (S7) gives
\[
           L^k y=\sum_{i=1}^3 f_i (L+\lambda_i)^k u_i .
\]
Taylor expansion at time zero on these analytic vectors, followed by continuation on the positive axis, gives
\[
             e^{-sL}y=\sum_{i=1}^3 e^{-s\lambda_i} f_i e^{-sL}u_i
                                                   \qquad(s>0).
\]
The expansions converge near zero by the positive heat time and the spectral theorem. The identity for all \(s>0\) follows also by holomorphy in the right half-plane. The spectral series converge absolutely in \(L^2\) for \(s>0\) by the finite heat trace and Cauchy–Schwarz. Compare each exponential coefficient, successively canceling the least exponent and taking \(s\to\infty\).

By rational independence no \(\lambda_i+\mu\) with \(\mu>0\) equals a single eigenvalue. Two such sums agree only for identical unordered pairs. If \(\mu\) is outside the observed four energies, the unique term at \(\lambda_i+\mu\) is \(f_i\Pi_\mu u_i\), hence zero. The zero set of \(f_i\) has measure zero, so \(\Pi_\mu u_i=0\). At sums of two observed positive energies there can be two swapped terms. Only their sum is known to vanish, which is sufficient. All positive-\(\mu\) contributions together vanish and \(y=\sum_i f_i\Pi_0u_i\in V\). For (S6) take \(u_i=A v_i\) for \(i\ge1\). Then \(y\) is a heat vector by the hypothesis and \(Av_0\in\operatorname{ran} A\). The calculation puts \(u_i\) and \(y\) in \(V\), hence \(Av_0\in V\) and all \(v_i\in V\) by injectivity on the orthogonal complement. This proves (S6).

### Starting the recurrence

Use \(W_i=V_i\) and all four factors \(T_{i,a}=M_{f_{i,a}}A_i\), including the unit. The product letters are observed, so (S3) gives a factor of sixteen. For a two-step start, in one factor the common kernel of
\[
                 P_i T_{i,a} T_{i,b}\qquad(0\le a,b\le3)
\]
is zero. The two units first force the input into \(V_i\). Using an odd multiplier after one unit forces its odd part to vanish, since the product of the first odd mode with that odd part would have to be constant. It vanishes at zeros of the first mode, so is identically zero, and multiplication by that mode is injective. Finally two uses of the first mode on a nonzero constant give a nonzero multiple of its nonconstant square, outside \(V_i\). The common kernel is indeed zero.

The corresponding adjoint ranges together span a dense subspace of the factor. The tensor products of the two dense spans are dense as well. Thus a nonzero row at the center has some two-step product image with nonzero \(P_1\otimes P_2\) projection, since all pairs of two-step factor words are available. Hence \(\dim P\mathscr R(2)\ge1\). Iterating (S3) proves (S5). One may use this count together with (S4).

## 6. What a one-step Krylov ordering can force before eight

Here a Krylov list means forward iterates under a single listed heat \(K=K_t\), with rows allowed to be linear combinations of those iterates and of arbitrary heat-range vectors. There is an exact one-step obstruction at orders six and seven. It concerns the number of independent starting vectors. It does not justify iterating (S3) at those orders.

Let \(\mathcal A=\bigcup_{\tau>0}\operatorname{ran}K_\tau\) on the even-even sector \(E\). This is a linear space by nesting. Let \(Z\) run through the other three full parity sectors. With \(f,h\) the single first modes, define
\[
  b_{\mathcal O_1\mathcal E_2}=f\otimes1,\quad
  b_{\mathcal E_1\mathcal O_2}=1\otimes h,\quad
  b_{\mathcal O_1\mathcal O_2}=f\otimes h .
\]
The adjoint calculation of §1 gives
\[
     M_{b_Z}K\,\mathscr R_Z(D)\subseteq\mathscr R_E(D+1)
                           \quad\text{for all three }Z.
\]
The natural map from their external direct sum to \(E/\mathcal A\), taking \((v_Z)_Z\) to the class of \(\sum_Z M_{b_Z}K v_Z\), is injective. For a proof, on each factor and each time \(\theta>0\) consider the map
\[
 (e,o)\longmapsto K_\theta^{(i)}e+
                       f^{(i)} K_\theta^{(i)}o
           \quad(\mathcal E_i\oplus\mathcal O_i\to\mathcal E_i),
\]
where \(f^{(1)}=f,\ f^{(2)}=h\). Its kernel is zero by LAH since the odd heat vector would have to be constant. The tensor product is injective too, as follows by density of the two adjoint ranges. If the proposed sum is \(K_\tau w\) with \(w\in E\), take \(\theta=\min(t,\tau)\). The tensor product at \(\theta\) annihilates the four components \(-K_{\tau-\theta}w\) and \(K_{t-\theta}v_Z\). Thus all inputs vanish. This proves joint independence, including the doubly odd sector, with no generic additive-spectrum hypothesis.

Write \(d_Z(D)=\dim\mathscr R_Z(D)\). It follows that a description of \(\mathscr R_E(D+1)\) by any \(q\) starting vectors, arbitrary linear combinations of their positive heat translates, and arbitrary vectors of \(\mathcal A\) must satisfy
\[
                        q\ge\sum_{Z\ne E}d_Z(D).                 \tag{S8}
\]
Only the untranslated generators contribute to the quotient. For the family of these three images alone the bound is attained algebraically by using the images of bases themselves as generators. In particular no fixed finite-seed Krylov ordering, even with arbitrary finite spectral corrections, can cover the full even-even row family of a comparison through six. Every site is in the component of the center, since a second component of positive mass would contradict simplicity of the stationary eigenvalue. Each odd projection has dense row span over all sites by the isometry, so these dimensions cannot stay bounded. This also excludes an all-heat-vector evaluation-row model.

More quantitatively the projected images are jointly free under forward powers. For an integer \(m\ge1\), in a relation among their first \(m\) powers starting at zero, cancel the least power. The new constant term belongs to \(\mathcal A\), so its inputs vanish by the injection. Repeating gives
\[
            d_E(D+m)\ge d_E(D)
                            +m\sum_{Z\ne E} d_Z(D).              \tag{S9}
\]
The additional \(d_E(D)\) comes from \(K^m\mathscr R_E(D)\), which survives the same cancellations. In particular if \(\sum_{Z\ne E}d_Z(D)\ge c\,d_E(D)\) eventually with fixed \(c>0\), the one-step inequality already gives exponential growth before eight. Without that extra comparison of ranks, (S9) is a one-way injection into the even-even projection. Applying the same polynomial ordering to its outputs does not recover the discarded odd projections. The [two-stage chain](last_chain.md) uses an intermediate sector inside the pair space to make another exact injection.

At seven the additional three-letter versus three-letter middle tests give \(U^*M_{g_b}U=M_b\) on the whole space. They do not give the four-letter versus four-letter Gram equality for \(P_tM_{g_b}U\). In particular one cannot replace \(U U^*\) by identity between a physical multiplication and an arbitrary site vector using that compression. The full row recurrence (S3) uses precisely the stronger adjoint identity available at eight. I find no unconditional exponential lower bound at six or seven from this Krylov argument.
