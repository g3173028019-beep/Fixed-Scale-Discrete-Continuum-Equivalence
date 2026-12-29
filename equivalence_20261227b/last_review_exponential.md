# Independent audit of the fourfold and sixteenfold recurrences

**Verdict.** Both exponential bounds in [the six-observation review, Sections 4–5](last_review_six.md) hold at eight observations under the stated hypotheses. Fourfold growth uses the deterministic single-letter heat-range test. The sixteenfold recurrence uses the additional probability-one nonresonance event. This event is simultaneous for every positive heat time. Neither proof requires independent random choices on the two spheres.

The starting argument for sixteenfold growth can be sharpened. On that same probability-one event, for every center and every integer \(D\ge1\),
\[
                 |B_D(o)|\ \ge\ \big(2\cdot4^{D-1}+2\big)^2 .   \tag{EX1}
\]
The right side is the exact minimum dimension of the length-\(D\) smooth word span from an arbitrary nonzero input. This statement about smooth input vectors does not claim a microscopic model attaining equality. Section 5 gives the proof.

## 1. Available adjoint moves and the fourfold recurrence

At order eight the full-space version of (L62) in [L6](last_six.md) gives, for any one chosen listed step \(t>0\),
\[
                 M_b K_t U^*=U^* M_{g_b} P_t
\]
for real band letters. Thus every factor move \(T_{1,a}\otimes T_{2,b}\) is available in one graph step, where \(T_{i,a}=M_{f_{i,a}}e^{-t L_i}\) and \(f_{i,0}=1\). The full tensor basis is in the cutoff as checked in [NM Section 3](next_metric.md). No simultaneous application of two distinct physical steps is needed. Each row at the center is nonzero by its pairing with the unit. If an infinite ball occurs, only the finite earlier radii need a dimension proof.

For a single factor let \(A=e^{-tL}\), \(W=\operatorname{span}\{1,f\}\). From \(Au_0+fAu_1\in W\), both \(Au_1\) and \(fAu_1\) are heat vectors at time \(t\). The single-letter conclusion of [LAH](last_analytic.md) gives \(Au_1\) constant, and \(A^{-1}(W)=W\) by spectral reduction and heat injectivity. This gives (S1) with no claim that \(T_{1,1}\) maps \(W\) into itself.

The tensor implication (S2) is valid for completed Hilbert tensor products. On slicing the vanishing projection in the second variable against \(z\in W_2^\perp\), the first-factor sum belongs to \(W_1\). By the first hypothesis each sum of input slices against \(T_{2,b}^* z\) belongs to \(W_1\). Pairing with any \(y\in W_1^\perp\) and varying \(z\) puts the corresponding second-factor sum in \(W_2\). The second hypothesis now puts each of the individual \(y\)-slices in \(W_2\). This gives the claim by density of elementary tensors. These bounded slice maps can also be used after complexification. For a relation among images of chosen lifts of a projected basis, (S2) kills the projection of the input combination separately for every pair of letters. The coefficients therefore vanish, proving (S3).

The proposed start \(\dim(P\mathscr R(1))\ge4\) is sound. A nonzero element of either four-dimensional factor band cannot vanish on an open patch. Powers of its local Laplacian separate the four distinct energies there, and each individual nonconstant mode has regular zeros in the near-round neighborhood. A nonzero smooth slice of \(K_t U^*\delta_o\) therefore acts injectively by multiplication on the first band, losing at most two dimensions on projection onto \(W_1^\perp\). Select two independent projected images at such a second point. They stay independent on a neighborhood by continuity of their Gram matrix. Independent variation of two second-band coefficients gives dimension eight before the second projection, by the same open-patch test. In the kernel of that projection the vector-valued functions have the form \(a_0+h(y)a_1\) with fixed first-factor vectors. Two evaluations with different \(h\)-values determine the function, and each evaluation has image dimension at most two. The equality of the functions extends from almost everywhere to every point by continuity. Thus the last kernel costs at most four dimensions. Iterating (S3) gives (S4).

## 2. Full simplicity and nonresonance on a single sphere

Work with the **unnormalized** mass form \(\rho\,d\sigma\) and the even densities in the logarithmically weighted open ball of [NO](next_octaves.md). The observation law may be normalized afterward. At a positive eigenvalue the derivative matrix on an orthonormal eigenspace is
\[
                     -\lambda\int h\,\phi_i\phi_j\,d\sigma .
\]
Within either parity all these products are even. If every even polynomial perturbation gave only a scalar form on a multiple eigenspace of that parity, two distinct orthonormal vectors would have both equal squares and zero product everywhere by polynomial density, a contradiction. Successive perturbations split any fixed finite prefix within each parity, retaining the previous gaps by continuity.

On a chart simple within the two parities an equality of opposite-parity positive levels cannot persist on an open subset. Their derivatives in every even polynomial direction would force equality of the two squares. On a nonempty open patch where one function is nonzero they would then be equal up to one sign, and unique continuation for their common equation gives the same sign everywhere, contradicting parity. Equivalently, one may choose a polynomial density in the open subset and use the analytic argument in the supplied proof. The finitely many cross-parity equalities are relatively closed with empty interior in the simple chart, so they can be avoided simultaneously. The zero energy is already simple by connectedness. This proves density of full simplicity through every fixed finite cutoff with a gap at its end.

Suppose \(\sum_i a_i\lambda_i=0\) throughout an open chart on distinct simple positive levels. Differentiation gives \(Q=\sum_i a_i\lambda_i\phi_i^2=0\) pointwise, since it is even and its integral against every even polynomial vanishes. For completeness the repeated operation on pointwise identities is legitimate on this **open** chart. Set \(X\phi_i=\lambda_i\phi_i,\ X\lambda_i=0\) as a derivation on formal polynomials. Applying the positive round Laplacian to an identity \(Q=0\) gives
\[
      \rho XQ=\sum_{i,j}Q_{\phi_i\phi_j}
                                  \langle d\phi_i,d\phi_j\rangle_{g_0}.
\]
At a fixed chart point the differentiated eigenfunction solves
\[
    (L_0-\lambda_i\rho)\dot\phi_i
          =(\lambda_i h+\dot\lambda_i\rho)\phi_i.
\]
The right member is bounded in \(L^2\) by the \(L^2\) norm of \(h\), and differentiated normalization controls the kernel component. The reduced elliptic inverse bounds \(\dot\phi_i\) in \(H^2\). All differentiated terms except \(h XQ\) are compact as maps from even \(L^2\) to \(L^2\), using the compact inclusion into \(H^1\), smooth fixed coefficients and the scalar eigenvalue derivatives. Multiplication by \(XQ\) on even inputs must therefore be compact too. Disjoint normalized indicators symmetrized over antipodal patches show it vanishes. This works at every chart point, so the operation can be iterated.

In the \(j\)-th iterate of the identity of squares there is a common factor \(2^j\) from \(X^j(\phi_i^2)=(2\lambda_i)^j\phi_i^2\). Dividing it out and integrating against \(\rho\,d\sigma\) gives \(\sum_i a_i\lambda_i^{j+1}=0\). The first as many equations as levels have determinant equal up to sign to the Vandermonde times \(\prod_i\lambda_i\), which is nonzero. Thus no nontrivial prescribed relation holds on an open set.

The probability upgrade uses the finite-dimensional absolutely continuous blocks of NO Section 3. On a contour chart use the discriminant of the entire finite spectral cluster for simplicity, then the rational linear forms on charts of ordered simple levels. These functions are analytic along any finite even polynomial line with continuous directional derivatives, by the resolvent expansion on a contour avoiding the spectrum. At each zero a sufficiently close point of nonvanishing exists by the preceding open-set argument. Polynomial approximation and continuity allow a finite polynomial displacement with the entire segment in the chart. Some derivative in this one direction is nonzero at the zero, and stays so on a neighborhood. Separability supplies a countable subcover. In each neighborhood condition on every random block except one whose finite-dimensional space contains that direction. Parallel lines in this remaining block meet the zeros locally in isolated points, giving conditional probability zero. This uses no uniform bound on the required block degree or derivative order. Countable intersections over the prefixes, charts and finite rational relations give full simplicity and rational independence almost surely. Constant metric rescaling multiplies all energies of one factor by a common positive scalar and preserves this event. The distinct-sum condition between the two factors in NM is separate and still available by its countable exclusion.

## 3. The four-letter sum and spectral matching

Write \(y=\sum_{i=1}^3 f_i u_i\) with \(y\) and the \(u_i\) in positive heat ranges. Use their minimum time. The difference
\[
          b=\sum_i f_i(L+\lambda_i)u_i-Ly
            =2\rho^{-1}\sum_i\langle df_i,du_i\rangle_{g_0}
\]
has the stated sign. Treat real and imaginary parts separately if necessary. On a disk where \(b\) is bounded away from zero, the coefficient \(s\rho\) in stereographic coordinates is recovered by dividing the sum of three Euclidean gradient products times two by \(b\). In [LAH Section 3](last_analytic.md), \(b\) uses only the entries of \(V_0\) for the enlarged finite tuple \((y,f_i,u_i)\). The numerator still has exactly two gradient factors in each term. In (LAH7) only the endpoint where all derivatives hit one gradient uses the unknown \([V_0]_{k+1}\). The distance weights and the factorial ratios in (LAH8) are unchanged. Thus the same induction forces analyticity on a smaller disk, excluded on the chosen probability-one event. This proves (S7) for the sum without requiring the separate \(f_i u_i\) to be heat vectors.

Each \(L^k y\) and \((L+\lambda_i)^k u_i\) is a heat vector at half the original common time for each finite \(k\), by spectral calculus. Induction using (S7), then the convergent time Taylor series about zero, gives the heat identity for all positive \(s\) by analytic continuation. The scalar exponents that occur are a locally finite union of shifted discrete spectra. At any fixed \(s>0\) absolute \(L^2\)-summability follows from the heat trace and Cauchy–Schwarz, allowing successive removal of the least exponent.

For \(\mu>0\), the exponent \(\lambda_i+\mu\) cannot be a single eigenvalue. Equality with \(\lambda_j+\mu'\), \(\mu'>0\), requires equality of the unordered pairs, with repetitions included. This follows from rational independence of the distinct positive energies. If \(\mu\) is outside the observed triple, the coefficient \(f_i\Pi_\mu u_i\) must vanish individually. The zero set of \(f_i\) is null, so \(\Pi_\mu u_i=0\). At a swapped pair inside the triple only the combined coefficient vanishes. This is enough to put \(y\) in the observed triple and all \(u_i\) in \(V\). Moving the unit term in (S6) to the other side and using \(A^{-1}(V)=V\) proves the asserted sum test.

## 4. Sixteenfold recurrence and its proposed start

The tensor argument of Section 1 now applies to \(W_i=V_i\). The two-step common kernel in the proposed start really is zero. The two unit letters first force \(v\in V_i\). With one unit and one odd multiplier, the product of the first odd mode with the odd part of \(A^2v\) must be constant by parity. It vanishes somewhere because that first mode is odd and continuous, so it vanishes everywhere and its odd input is zero. The remaining constant is killed by testing two first odd letters, since \(f_1^2\) is nonconstant and even. The adjoint ranges of the two-step operators consequently span densely in each factor. Their tensor products span densely on the product. Hence the proposed one-dimensional projected start at radius two, followed by (S3), proves (S5). In particular no additional waiting time or an extra observation is being counted for a tensor pair of moves.

## 5. A sharper count from the entire word span

Fix either single factor and write \(T_i=M_{f_i}A\), \(0\le i\le3\). For a word \(w\) use \(T_w\) for its composition, and define
\[
                      Y_j=\operatorname{span}\{T_w1:|w|=j\}.
\]
Then \(Y_1=V\) and \(Y_j\subseteq Y_{j+1}\) by padding at the input with a unit letter. The six products \(f_i f_j\), \(1\le i\le j\le3\), are independent modulo \(V\). Indeed if a combination lies in \(V\), apply the heat identity of Section 3 with each \(u_i\) a combination of the three \(f_j\), assigning each unordered pair to just one ordered slot. The corresponding exponent \(\lambda_i+\lambda_j\) occurs only in that slot and cannot occur on the left. Each individual product is nonzero, so all coefficients vanish. Thus \(\dim Y_2=10\).

For \(k\ge1\), (S6) gives the stronger iterated criterion
\[
       \sum_{|w|=k}T_w v_w\in Y_{k+1}
                  \quad\Longleftrightarrow\quad
                         v_w\in V\quad\text{for every }w .      \tag{EX2}
\]
For the forward implication, subtract an expression in \(\sum_i T_i Y_k=Y_{k+1}\), grouping by the outermost letter. By (S6) every resulting inner difference belongs to \(V\subseteq Y_k\). Each length-\((k-1)\) sum therefore belongs to \(Y_k\). Iterate down to length zero. The reverse implication is immediate from \(V=Y_1\).

In particular the map
\[
      (Y_j/V)^{\oplus4}\longrightarrow Y_{j+1}/Y_2,\qquad
                        ([u_i])\longmapsto [\sum_i T_i u_i]
\]
is an isomorphism for \(j\ge1\), by (EX2) at \(k=1\). Thus \(a_j=\dim Y_j\) satisfies \(a_1=4,\ a_{j+1}=4(a_j-4)+10\), giving
\[
                             a_j=2\cdot4^{j-1}+2 .
\]

Every nonzero single-factor vector \(v\) has length-\(D\) word span of dimension at least \(a_D\). For \(D=1\), the four images are independent by multiplication of the band by the nonzero smooth heat vector \(Av\), which is nonzero on an open patch. For \(D\ge2\), a vector outside \(V\) gives all \(4^D\) images independent by (EX2). A nonzero constant gives \(Y_D\). Otherwise \(v\in V\) has nonzero odd part. The three classes of \(T_i v\), \(i=1,2,3\), modulo \(V\) are independent, since multiplication of a linear form by the nonzero odd part of \(Av\) is injective in the formal polynomial ring and the six quadratic products are independent modulo \(V\). Applying (EX2) to all length-\((D-1)\) prefixes gives \(3\cdot4^{D-1}\ge a_D\) independent vectors.

We next prove the product lower bound for a general nonzero input \(h\) in the completed tensor product. Denote the Hilbert factors by \(\mathcal H_1,\mathcal H_2\), and their operators by \(T_{1,w},T_{2,w}\). For \(D=1\), multiplication of the smooth nonzero product heat vector by the sixteen tensor letters is injective, since it is nonzero on some open rectangle and vanishing of a tensor polynomial there forces all coefficients to vanish by the two single-factor open-patch tests. Fix \(D\ge2\).

If \(h\notin V_1\otimes\mathcal H_2\), choose \(z\in V_1^\perp\) giving a nonzero second-factor slice \(v\). Take \(a_D\) second-factor words \(l\) of length \(D\) with \(T_{2,l}v\) independent. Pair these words with every first-factor word \(w\) of length \(D\). In a dependence, group by \(w\) and apply any second-factor slice. By (EX2), each inner vector \(\sum_l c_{w,l}(I\otimes T_{2,l})h\) must lie in \(V_1\otimes\mathcal H_2\). Its slice against \(z\) is zero, forcing all \(c_{w,l}=0\). The resulting dimension is at least \(4^D a_D\).

It remains to consider \(h=\sum_{j=0}^3 f_j\otimes v_j\) with \(f_j\) the first-factor letters. If only the constant term occurs, the product span has dimension at least \(a_D^2\) by the independent factor spans. Otherwise fix \(a\ge1\) with \(v_a\ne0\) and choose \(a_D\) second-factor words \(l\) with \(T_{2,l}v_a\) independent. On the first factor take any of the three odd letters at the input, followed by all length-\((D-1)\) prefixes \(w\). A dependence has the form
\[
        \sum_{w,i,l} c_{w,i,l}\,
                 (T_{1,w}T_{1,i}\otimes T_{2,l})h=0 ,
                          \qquad 1\le i\le3 .
\]
For each \(w\), (EX2) on the second-variable slices puts the inner sum in \(V_1\otimes\mathcal H_2\). Before the prefix the contribution from index \(j>0\) is \(e^{-t\lambda_j} f_i f_j\otimes T_{2,l}v_j\). The term from \(j=0\) already lies in \(V_1\otimes\mathcal H_2\). Inspecting the coefficient of \(f_a^2\) modulo \(V_1\) now gives \(c_{w,a,l}=0\) for every \(l\). For \(i\ne a\), inspect \(f_i f_a\). Its swapped contribution has just been removed, so \(c_{w,i,l}=0\) as well. This yields at least \(3\cdot4^{D-1}a_D\ge a_D^2\) independent images.

Every pair of length-\(D\) factor words is a length-\(D\) product word, by matching the letters at each step. Applying the product bound to \(U^*\delta_o\) proves (EX1). The constant tensor has word span exactly \(Y_D^{(1)}\otimes Y_D^{(2)}\) of dimension \(a_D^2\), proving the smooth-span minimum. The growth rate \(16\) is therefore the largest possible using this count of available words at a single step.
