# One deterministic metric for the consecutive bands and the sharp word-span growth

**Verdict.** [UC](upper_common.md) passes. Its parity argument, six-observation count and single-letter exponential bound use the same deterministic [UW](upper_windows.md) sphere and [U4+](upper_four.md) scale. The separate upper comparison [O4](orders.md) applies to each of the two factors at cutoff 5, so the minima through six and seven on the smaller band are finite. There is also a strengthening of the eight-observation bound on an admissible choice of this metric.

**Theorem AC.** The sphere and scale of UC can be chosen once so that UC and all the consecutive-band results of U4+ remain valid and, for every finite nonempty time list, every comparison through eight on the **16-mode** band satisfies
\[
                  |B_D(o)|\ \ge\ (2\cdot4^{D-1}+2)^2
                        \qquad(D\ge1,\ D\text{ integral}) .       \tag{AC1}
\]
The smooth length-\(D\) word-span lower count is sharp among nonzero smooth-side inputs at any one fixed time. This does not assert that an atomic comparison attains equality. The proof requires no infinite-order nonresonance assumption. It suffices to exclude linear relations on at most four distinct positive energies of one sphere. Sections 3–5 arrange this by adding a much smaller polynomial perturbation after each UW stage. This is an existence statement for one refined UW choice. The unrefined UC proof already works on its stated choices.

## 1. Verification of the common parity windows

The low assumptions can be met simultaneously. The splitting in U4+ selects a simple Morse first even line, while the whole first odd cluster remains near the normalized linear harmonics. Every normalized real vector of that cluster is \(C^2\)-close to a normalized linear function, uniformly over the coefficient sphere, after shrinking the initial ball. In particular each individual odd eigenfunction is Morse with regular zero set. The later spectral and packet perturbations remain in the low open neighborhood.

In UW §§3–4 the projection estimate (UW7) uses only the low spectral bound and elliptic estimates. The background spectral tail (UW9) uses the polynomial degree of the previous density, the round equation and the approximation of its reciprocal. They apply separately in either parity or on the full Hilbert space. Likewise the Fourier integral and first-order energy bound in (UW10) do not use evenness of the input. For an odd letter \(f\) and a definite-parity input \(v\), every term of the product rule, including \(\chi_\nu\langle df,dv\rangle_{\rho_0g_0}\), has the parity of \(fv\). The antipodally paired cutoffs and the cosine factors are even. The operator is the same scalar function of the Laplacian on the output parity. No expansion in individually separated odd high eigenlines is used.

Here are the error comparisons needed for the scalar lower bound, since an unspecified \(o(a_B)\) would not suffice for a polynomial loss. For a unit input with spectrum through \(M=B^\delta\), put \(A,A_0\) as in UW §3 with \(f\) in place of \(g_i\). The term \(G_{j,\nu}(A-A_0)\) is bounded by \(C a_B B^{-1+1/16}(1+M)^C\) by (UW8), (UW10). On \(A_0\) the change of spectral multiplier costs \(C a_B B^{-3/2+1/16}(1+M)^C\), and the background contributes at most \(e^{-B^{1/10}}\). The remainder in (UW6) costs \(O_N(a_B B^{-N})(1+M)^C\) for each fixed \(N\). The own-packet loss and the sum over the \(O(B^{1/16})\) other packets cost \(O(a_B B^{-1/2+1/16}(1+M)^C)\). These bounds hold simultaneously in every window. The phase averaging error on the squared amplitude is \(O((1+M)^C/B)\).

By the gradient-flow estimate (U410), the covering by \(\chi_\nu\) and the equivalence of the two conformal metrics, at least one amplitude has norm \(\ge c(1+M)^{-C}\) on every real mean-zero unit input. The estimate remains valid for complex inputs by real and imaginary parts. Decrease \(\delta>0\) once, after taking the largest of the finitely many polynomial exponents, so this lower bound is at least \(c B^{-1/128}\), the upper norms are at most \(C B^{1/128}\), and all errors above are negligible at the lower scale. Dividing on the support by energies comparable to \(B^2\) proves (UC2). This change of \(\delta\) is a restriction of the already established estimates. It does not change any packet, density, scale factor or time list.

For \(u,fu\) in positive heat ranges, remove the mean of \(u\). Its product with \(f\) is a heat vector. Split into parities and cut each remaining input at \(B^\delta\). The input tails \(O(e^{-c B^\delta})\) and the true product window norms \(O(e^{-c'B^2})\) are both \(o(a_B B^{-2-1/128})\). Applying (UC2) to the low parts forces both mean-zero parts to vanish. The same argument works after constant rescaling of the metric by rescaling the heat time. The first factor and the scaled second one therefore have exactly the heat-product implication used by the two injections.

## 2. Verification of the six-observation bound

The 16-mode cutoff is the tensor of the two unit-plus-odd first bands, and the pair space is \((\mathcal E_1\oplus\mathcal F_1)\otimes(\mathcal E_2\oplus\mathcal F_2)\) by even square visibility and separation of the occupied sums. Tensor odd products with the even-even sector span the whole space: on one sphere the denominator \(\sum_i f_i^2\) is bounded below by compactness and separation of antipodes. Appending one positive heat gives dense range. Thus the Gram construction through six gives the full-space isometry, with the appended multiplication law on the **pair** space only. Adjunction gives
\[
    \Pi_{Z_1}M_{f\otimes1}K_t
       =M_{f\otimes1}K_t\Pi_{Z_0},\qquad
    \Pi_{Z_3}M_{1\otimes h}K_t
       =M_{1\otimes h}K_t\Pi_{Z_2}
\]
on smooth-side inputs, where \(Z_i\) are the sectors of UC. Each left projection lies in the pair space, so the corresponding operation on a projected row costs only one graph step. For distinct nonnegative increments \(s\), cancel the smallest common heat in a relation. The term at this increment must belong to a positive heat range because all remaining increments are strictly positive after subtraction. If there is no remaining increment the term is zero, which is also in a positive heat range. The first-factor implication in §1 kills any odd coefficient, and one repeats for the other factor by testing against fixed first-factor eigenfunctions. The intervening map \(R_{Z_2}\to R_{Z_1}\) is a surjection by projection of the same rows. Thus a lower count on \(R_{Z_0}(2D)\) gains precisely \(J^2\) at radius \(4D+2\), where \(J=\binom{D+r}{r}\).

For the initial span use \(k\asymp E\) even modes, \(k\) selected sums \(s_i\le C T\) with minimum spacing \(e^{-CT}\), \(T\asymp E^{1/a}\). The cofactor factors in [JI §1](../equivalence_20261227b/five_joint_filters.md) have combined log loss
\[
        O(TE+kT+k\log^2 E+k\log k)=O(TE).
\]
The square coefficients cost only \(O(\log^2 E)\) additionally. Imposing mean zero removes at most one dimension. The actual product \((f\otimes1)(f\otimes h)\) permits the bounded microscopic lift of that subspace after undoing only \(e^{-s_i\lambda_h}\), absorbed in the same exponential bound. Thus \(D=\lceil ATE\rceil\) with \(A\) large gives truncation error \(e^{-c D}\) by the stationary mass tail. The energy cutoff through \(D^2\) discards a smooth input tail \(O(e^{C TE-c'D^2})\).

For the first stage \(B\ge D^C\) in UC, \(B\le D^{CK}\) eventually by the fixed power stage rule. Hence both errors are negligible relative to \(a_B B^{-2-1/128}\). The test windows remain disjoint after the fixed spectator shift. Their condition numbers are \(O(B^{1/64})\), while their number is \(\gtrsim B^{1/16}\) and \(J B^{-3/64}\to0\). The exponential-polynomial direction estimate therefore gives a zero-free window with angular variation \(o(B^{-1/64})\) in any putative dependence. Telescoping within that window contradicts the least singular bound. This gives \((k-1)J\) independent projected columns before the other two injections. Their combined count is \((k-1)J^3\), and \(k\asymp D^{a/(a+1)}\).

The coefficient-box argument for \(a\) independent times gives bounded successive scale ratios under the integer-form lower bound and applies unconditionally at \(a=1\). For an arbitrary independent pair, denominators \(q\) with rational approximation error at most \(q^{-2}\) and both coefficients bounded by \(q/4\) give separation \(\gtrsim q^{-1}\) on \(\asymp q^2\) sums. These yield the asserted subsequence with \(a=2\). The metric and its relative scale do not depend on these choices. The original single-letter recurrence at eight is valid because the multiplier is injective off its null zero set and its heat-image intersection has dimension at most one by §1.

## 3. A finite-order derivative bound for resonances

We prove a local fact to allow a quantitative extra stage without changing the prescribed schedule. Use the even conformal density variable \(\rho\) and unnormalized \(\rho\,d\sigma\) for eigenfunction normalization. Work on a chart of fixed positive eigenlines, each simple in its own parity. The eigenfunctions and eigenvalues are smooth along finite polynomial displacements, by the isolated generalized resolvent. In particular all derivatives considered here exist and are continuous locally in the logarithmic topology of UW.

**Lemma AC2.** Suppose that \(\lambda_i\), \(1\le i\le m\), are pairwise distinct positive levels on the chart, with eigenfunctions \(\phi_i\). If
\[
                   A(\rho)=\sum_{i=1}^m a_i\lambda_i=0,\qquad
                         (a_1,\ldots,a_m)\ne0 ,
\]
some directional derivative of order at most \(m\) of \(A\) in one even polynomial direction is nonzero at \(\rho\). In addition, at an equality of one positive even and one positive odd energy, simple in their respective parities, the **first** derivative of their difference in some even polynomial direction is nonzero.

**Proof.** Assume all pure directional derivatives of \(A\) through order \(m\) vanish. Polarization gives the same for the mixed derivatives on even polynomial directions. Put
\[
                Q_s=\sum_i a_i\lambda_i^{s+1}\phi_i^2 .
\]
The first variation \(D_h A=-\int h Q_0\,d\sigma\) for all even polynomials \(h\) implies that the derivatives of \(Q_0\) **including order zero** through order \(m-1\) vanish as functions. Indeed differentiate in the other fixed directions, use density of even polynomials and evenness of every differentiated square.

We claim that vanishing through order \(j\ge1\) of \(Q_s\) implies vanishing through order \(j-1\) of \(Q_{s+1}\). The identity
\[
 L_0 Q_s=2\rho Q_{s+1}
                -2\sum_i a_i\lambda_i^{s+1}|d\phi_i|_{g_0}^2
\]
holds on the entire chart. Fix any \(j'\le j-1\) polynomial directions, including the empty list, and apply their derivatives, denoted \(D'\), and one more derivative in the polynomial \(h\). The left side is zero by hypothesis. On the right all terms except \(2hD'Q_{s+1}\) extend to compact maps from even \(L^2(d\sigma)\) in \(h\) to \(L^2(d\sigma)\).

Here is the derivative justification for this last statement. For a single variable direction \(h\) and any sublist \(I\) of the fixed directions, \(D_hD_I\lambda_i\) is a bounded linear functional in the round \(L^2\) norm by differentiating
\[
                  D_h\lambda_i=-\lambda_i\int h\phi_i^2\,d\sigma
\]
only in the fixed directions. Next \(D_hD_I\phi_i\) is bounded in \(H^2\) by \(C_I\|h\|_2\). Induct on \(|I|\) in the differentiated equation \(L_0\phi_i=\lambda_i\rho\phi_i\). After moving the term \(\lambda_i\rho\,D_hD_I\phi_i\) to the left, the right side is a sum of smooth functions times \(h\), scalar functionals of \(h\), or lower mixed derivatives already so bounded. Differentiation of \(\int\rho\phi_i^2\,d\sigma=1\) controls the eigenline component by the same induction. The fixed reduced inverse on that parity and elliptic regularity give the assertion. Consequently every differentiated function term carrying \(h\), also after one gradient, factors through the compact embedding of \(H^2\) into \(H^1\). This uses only one variable direction at a time. When \(h\) differentiates the explicit \(\rho\) in \(2\rho Q_{s+1}\) it gives exactly the displayed exceptional term.

Thus multiplication by \(D'Q_{s+1}\) on the even \(L^2\) input is compact, initially by equality on a dense subspace. This even smooth function must vanish since otherwise disjoint antipodally symmetrized normalized indicators on a patch contradict compactness. This proves the claim for every list of length \(j'\). Iterating gives \(Q_0,\ldots,Q_{m-1}=0\) at the point. Integration against \(\rho\,d\sigma\) yields the \(m\) equations \(\sum_i a_i\lambda_i^{s+1}=0\) for \(0\le s<m\). Their coefficient matrix is Vandermonde times a nonsingular diagonal, contradicting the coefficients. A nonzero mixed derivative supplies a nonzero pure direction by polarization.

At an even–odd collision, failure of all first directional tests would imply equality of the two squared eigenfunctions by the first variation and positivity of their common energy. On an open patch one eigenfunction is nonzero and the other equals it up to a constant sign. Unique continuation of the difference or sum for the common eigen-equation gives equality up to sign everywhere, impossible for opposite parities. This proves AC2. \(\square\)

The order bound is important. Qualitative existence of some nonzero analytic derivative, without control on its order, would not justify the scale competition in the next section.

## 4. A simultaneous choice at all deterministic UW stages

Use the low open conditions of U4+ and the constants \(k,C_*,K\) from UW, increasing \(K\) beforehand if needed. Write
\[
         A=C_*+100,\qquad \epsilon_B=e^{-A\log^2 B}.
\]
In particular \(8K^2>10 A\). At each prescribed UW stage \(B\), after the packet and the two perturbations of (UW4), add an even polynomial of degree at most \(B^4\) and round \(L^2\) norm at most \(\epsilon_B\). We will choose it using finite-dimensional volume at that stage only.

**Preservation of UW.** Every such extra polynomial has supremum \(O(B^4\epsilon_B)\) and logarithmic norm \(O(B^2 e^{\log^2(2+B^4)}\epsilon_B)\). The latter is summable and the former, with any fixed number of derivatives, is \(O_N(a_B B^{-N})\) for every fixed \(N\). The stage degree is still at most \(B^{2k}\). Starting at a sufficiently large first stage, all densities stay in the prescribed ball with the low open conditions. In (UW4) the even gaps are at least \(e^{-42\log^2 B}\). Through the smaller prefix \(5B^2\), the eigenvalue movement from this new block costs \(O(B^6\epsilon_B)\), and the square coefficient movement costs \(O(B^6 e^{42\log^2 B}\epsilon_B)\) by (LC8) of [LC](../equivalence_20261227b/last_coeff.md) and the retained gap. These are negligible against the respective thresholds. The original low-prefix choices still cover the bottom of the coefficient test. The supremum of all changes after the completed stage is at most \(e^{-8K^2\log^2 B}\) for large \(B\), as before. Thus (UW1), (UW6), the subsequent packet estimates and §1 of this review all hold with unchanged powers. The background used for each next packet includes the new block.

**Within-parity simplicity.** On the added polynomial ball, require also that odd-sector gaps through \(8B^2\) be at least \(e^{-(A+3)\log^2 B}\). This has failure probability tending to zero. For completeness, on the odd sector the compact pencil of [LSQ](../equivalence_20261227b/last_spacing.md) is simply \(L_0^{-1/2}M_\rho L_0^{-1/2}\), since there is no constant to remove. Its matrix derivatives on normalized eigenvectors \(u_i,u_j\) are \(\int h v_i v_j\,d\sigma\) with \(v_i=L_0^{-1/2}u_i\). The squared differences and products are even, and the same degree-\(B^4\) projections and polynomial Sobolev bounds as (LSQ2) therefore apply, including the nonscalar splitting at multiple odd lines. Through an enlarged fixed multiple of \(B^2\) the discriminant argument of UW §1 yields simplicity almost everywhere on the ball. The line-section bounds of LSQ §2 for reciprocal gaps below \(\delta\) cost \(B^C\delta\), independent of the ball radius. The projected-ball to ball volume ratio is now \(O(B^4/\epsilon_B)\). Taking \(\delta=e^{-(A+2)\log^2 B}\), the union over the polynomial number of indices and directions still has probability tending to zero. The upper bound for the reciprocal levels gives the displayed odd energy gap, with room for a neighboring level. All later movements through the smaller prefix \(5B^2\) are negligible against it. Together with the even tests this gives simplicity within each parity on the limiting sphere.

**Opposite parities and relations of at most four levels.** Index levels in each parity by their ordered positions. Consider the countable family of the following zero tests:

1. Equality between a positive even and a positive odd line, locally simple in their respective parities.
2. Vanishing of a nonzero integer linear combination of at most four **distinct** positive levels, each simple in its own parity.

At every zero on the indicated open locus, AC2 gives an even polynomial direction of round norm one and an order \(1\le j\le4\) for which the absolute \(j\)-th derivative of the tested function is bounded below by some \(c>0\) on an open neighborhood. The topology is separable and metrizable. Choose a countable subcover for each test and enumerate the resulting neighborhoods together with their tests, directions, orders and constants in a single list. Nothing about this enumeration depends on the stage choices.

At stage \(B\), inspect the first \(\lfloor B\rfloor\) entries. Retain only those for which the direction has degree at most \(B^4\), the derivative bound is at least \(1/B\), and the entire current perturbation ball lies in that neighborhood. Require for each retained test the absolute value at the new density to be at least
\[
                             \delta_B=e^{-5A\log^2 B}.          \tag{AC3}
\]
On a line parallel to its chosen unit direction the sublevel set has length at most \(C_j(B\delta_B)^{1/j}\). Indeed if its length is \(l>0\), one can select \(j+1\) points at pairwise distances at least \(l/(4(j+1))\) by successive deletion. The order-\(j\) divided difference is at most \(C_j\delta_B l^{-j}\), whereas the mean-value formula gives magnitude at least \(1/(B j!)\). This proves the estimate without bounding the number of components of the sublevel set.

The failure probability for all the retained tests together, under uniform volume on that one ball, is at most
\[
              C B^C \epsilon_B^{-1}\delta_B^{1/4}
                         = C B^C e^{-A\log^2 B/4}=o(1).
\]
This estimate and the odd simplicity and gap estimate hold uniformly at the current center. Hence one may choose a successful polynomial at every sufficiently large stage. No probability independence of successive stage events, or choice of a common random distribution for all the conditions, is needed.

Suppose now the limit failed any opposite-parity test. It lies in one of the enumerated open neighborhoods since within-parity simplicity has already been proved. For every sufficiently large stage the entire small perturbation ball lies in that neighborhood: its center converges to the limit and its logarithmic radius tends to zero. Its fixed index, degree and lower derivative constant then meet the finite requirements as well. Thus (AC3) holds after every sufficiently large stage. For a fixed test, the future eigenvalue change is at most a constant times \(e^{-8K^2\log^2 B}\) by min–max and the bounded indices in the test. This is \(o(\delta_B)\), contradicting vanishing in the limit. Once opposite-parity simplicity is known, the identical argument excludes every remaining relation on at most four distinct positive levels. This constructs one sphere with the claimed additional properties.

In particular the scale on the second sphere can still be chosen in the full-measure interval \((1,1.01)\) specified in U4+. Single-sphere simplicity and the absence of these relations are unchanged by multiplying all its energies by a common positive number. The relative scaling is used for the separate sum tests between the factors. No independence between arbitrary product eigenvalue sums is asserted.

## 5. The four-letter test and the product recurrence

Let \(\mathcal A=\bigcup_{s>0}\operatorname{ran} e^{-s L}\) on the whole sphere. Suppose \(u_1,u_2,u_3\in\mathcal A\) and \(y=\sum_{i=1}^3 f_i u_i\in\mathcal A\) for the three odd first eigenfunctions. We claim that
\[
                    \sum_{i=1}^3\langle df_i,du_i\rangle_{\rho g_0}=0.
                                                                  \tag{AC4}
\]
The scalar lower estimate for one letter does not by itself prove this assertion. Instead sum the **packet expansions before taking norms**. Truncate each \(u_i\) to \(u_{i,B}\) through \(B^\delta\). It converges in \(C^2\) with error \(O(e^{-c B^\delta})\) by positive heat and elliptic estimates. The full-space versions of (UW7)–(UW10) and the packet error bounds in §1 apply to these three inputs without any mean-zero or parity restriction. For each of the individual cutoffs \(G_{j,\nu}\) this gives
\[
    G_{j,\nu}L\!\left(\sum_i f_i u_{i,B}\right)
        =-2a_B\chi_\nu
           \left(\sum_i\langle df_i,du_{i,B}\rangle_{\rho_0g_0}\right)
                  \cos(\xi_{j,\nu}y_\nu)+o(a_B)                 \tag{AC5}
\]
in norm. The inputs here have uniformly bounded \(L^2\) norms, and the polynomial losses of §1 still apply. If the proposed gradient sum is nonzero, one fixed patch has a nonzero limiting amplitude in \(L^2\), since the backgrounds converge smoothly and the cutoffs cover. The phase averaging estimate of UW then bounds the norm of the right hand side below by \(c a_B\). The left hand side is \(O(B^2(e^{-c B^\delta}+e^{-c'B^2}))=o(a_B)\) by the high-frequency support and the two heat-range assumptions. This contradiction proves (AC4).

Consequently \(Ly=\sum f_i(L+\lambda_i)u_i\). All finite powers of \(L\) preserve membership in \(\mathcal A\), so induction and the common positive heat radius give
\[
                  e^{-sL} y
                    =\sum_i f_i e^{-s(L+\lambda_i)}u_i
                               \qquad(s>0).
\]
Indeed both sides are analytic near zero in \(L^2\) for these particular inputs and extend along the positive real axis. At each fixed positive \(s\) the spectral series converge absolutely in \(L^2\) by the heat trace and Cauchy–Schwarz, and the exponents form a locally finite set. Thus each coefficient agrees separately by removing the smallest exponent successively. A sum \(\lambda_i+\mu\) with \(\mu>0\) cannot be a single positive level, and equality with \(\lambda_j+\mu'\), \(\mu'>0\), forces equality of the unordered pairs including repetitions. These are precisely relations involving at most four distinct positive energies. If \(\mu\) is outside the first triple, the coefficient \(f_i\Pi_\mu u_i\) must vanish by itself. The regular zero set of \(f_i\) has measure zero. Hence \(u_i\in V=\operatorname{span}\{1,f_1,f_2,f_3\}\), and \(y\) lies in the first triple.

For a fixed \(t>0\) write \(T_i=M_{f_i}e^{-tL}\) with \(f_0=1\). Moving the unit term to the other side and using heat injectivity now gives
\[
                \sum_{i=0}^3 T_i v_i\in V
                         \quad\Longrightarrow\quad v_i\in V
                                        \quad(0\le i\le3).       \tag{AC6}
\]
Indeed the sum for the nonunit terms belongs to \(\mathcal A\), so their heat inputs and the nonunit sum itself are in \(V\) by the preceding argument. The unit contribution is then in \(V\) too. The six products \(f_if_j\) for \(1\le i\le j\le3\) are independent modulo \(V\): assign each unordered pair in any combination to one ordered slot, then compare the exponents in the heat identity above. Each of these products is nonzero and its exponent has no competing term. This proves independence.

For completeness, the remaining word argument of [EX §5](../equivalence_20261227b/last_review_exponential.md) uses only (AC6), the last independence and the open-patch independence of \(V\). The latter follows by applying powers of \(L\) on an open patch to separate the four distinct energies. Write \(Y_j=\operatorname{span}\{T_w1:|w|=j\}\). Then \(Y_1=V\), \(\dim Y_2=10\), and (AC6) makes
\[
      (Y_j/V)^{\oplus4}\ \longrightarrow\ Y_{j+1}/Y_2,
          \qquad ([u_i])\longmapsto [\textstyle\sum_i T_i u_i]
\]
an isomorphism. Indeed to test membership in \(Y_2\) subtract a representation by \(T_i V\) before applying (AC6). Thus \(a_j=\dim Y_j\) satisfies \(a_{j+1}=4(a_j-4)+10\), giving \(a_j=2\cdot4^{j-1}+2\). Iterating the same subtraction proves that any sum of length-\(D\) images in \(Y_{D+1}\) must have every input in \(V\). Hence a vector outside \(V\) gives \(4^D\) independent length-\(D\) images. A nonconstant vector in \(V\) gives three independent classes modulo \(V\) after one odd letter by the quadratic independence, then \(3\cdot4^{D-1}\ge a_D\) independent images for \(D\ge2\). For \(D=1\) open-patch independence gives four. The constant attains \(a_D\).

On the tensor product, if the initial vector has a nonzero slice against \(V_1^\perp\), use \(a_D\) independent second-factor images of that slice and all first-factor words. A dependence tested by all second-variable slices forces each summed input of a first-factor word into \(V_1\otimes L^2\), contradicting independence of the chosen second-factor images after the first slice. If the vector lies in \(V_1\otimes L^2\), write it as \(\sum_{i=0}^3 f_i\otimes v_i\). With only the constant coefficient the product bound follows immediately. Otherwise fix \(a>0\) with \(v_a\ne0\), take \(a_D\) independent second-factor images of \(v_a\), and on factor one start with an odd letter followed by all length-\((D-1)\) prefixes. For \(D\ge2\) any dependence puts the corresponding inner sums in \(V_1\otimes L^2\) separately for each prefix. Reading the coefficient of \(f_a^2\) modulo \(V_1\) first eliminates all terms starting with letter \(a\). Reading \(f_i f_a\) then eliminates all remaining terms since their swapped partners are already zero. This gives at least \(3\cdot4^{D-1}a_D\ge a_D^2\) independent images. For \(D=1\) use open-patch independence on a rectangle where the smoothed input is nonzero.

At order eight the adjoint propagated identity holds on the entire smooth-side space. All pairs of simultaneous first-band letters are measured in the 16-mode band, so every pair of length-\(D\) words uses just \(D\) graph steps. Applying the product count to the nonzero site row, whose pairing with the unit is nonzero, proves (AC1). The constant tensor yields exactly \(a_D^2\) smooth vectors in its span. This finishes AC. \(\square\)

The quantitative four-point nonresonance in this construction is only a stagewise avoidance test needed to pass to the final density. The conclusion used in the word argument is qualitative. Nothing here implies a lower bound on resonance gaps uniform in the spectral indices, a change of the rank-two five-observation minimum, or equality of the six- and seven-observation minima.
