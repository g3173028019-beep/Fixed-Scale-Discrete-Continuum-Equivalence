# Audit of UW and U4, with a stronger six-observation obstruction

**Finding.** The [deterministic window construction UW](upper_windows.md) and [the four-dimensional two-band result U4](upper_four.md) pass the checks below. In particular the fixed metric precedes the full uncountable family of finite time lists. No argument here closes the rank-two five-observation gap of three to four on the larger band.

The audit also gives an extension. Let \(m\) be the number of distinct listed times, \(r\) their rational rank and \(D\) the graph radius. At six observations on the large band the proof below gives
\[
  |B_D(o)|\gtrsim [1-(2/3)^{1/r}]^{-D}
\]
for the U4 metric as stated. A refinement of the same deterministic construction, made before the times are known, gives
\[
  \boxed{\quad |B_D(o)|\ge 11^{D-4}\ (D\ge4),\qquad
    |B_D(o)|\gtrsim [1-(10/11)^{1/r}]^{-D}.\quad}                  \tag{WA}
\]
For the refined metric the exponential base can also be taken strictly greater than \(10m\) using the actual additive relations in the list. The exact rate below concerns the smooth span of words in the invariant sector, giving a graph lower bound. Attainment of that rate by a stochastic graph is a separate question.

## 1. Checks on the deterministic metric

### Low spectrum and the finite perturbation, UW1–UW4

All norms of any fixed order are uniformly bounded on the logarithmic ball, by summing the round harmonic derivative estimates against the reciprocal weight. The small ball is chosen around a metric with the first odd lines split, with allowance for a slightly larger ball. At the exactly round density the three lines are multiple. The openness used in UW is justified by finite splitting first, as in [NM, Section 1](../equivalence_20261227b/next_metric.md). The degree-two derivative lower bound UW3 uses the whole five-dimensional cluster, so no choice of eigenvectors at a collision is needed. At a unit point \(p\) and a unit tangent \(v\), the traceless quadratic \((p\cdot x)(v\cdot x)\) has derivative one along \(v\) there and uniformly bounded norm.

For UW4 the variation argument of [LSQ](../equivalence_20261227b/last_spacing.md) applies to a single finite-dimensional ball centered at each proposed background. In the reciprocal pencil, the two gradient-normalized lines \(v,w\) used at a collision or near-collision satisfy
\[
    \|v^2-w^2\|_2^2+4\|vw\|_2^2=\|v^2+w^2\|_2^2\gtrsim B^{-4}.
\]
The degree-\(B^4\) projection errors are \(O(B^{-8})\) by the \(H^4\) product bound and harmonic truncation. Some fixed basis direction therefore detects a nonscalar splitting at a multiple line. Iterated splitting and the analytic isolated-cluster discriminants exclude exact collisions up to the required bordering indices off a null set in this ball. At a simple pair the same test gives a polynomial lower bound on a diagonal difference or an off-diagonal variation. The semiconvex sums of the largest reciprocal eigenvalues in LSQ control both sublevel lengths by a polynomial times the gap threshold. Correcting by a quadratic preserves a polynomial total variation bound, with jumps allowed. The volume ratio for the \(O(B^8)\)-dimensional ball of radius \(e^{-32\log^2 B}\) costs \(O(B^4e^{32\log^2 B})\). Thus the reciprocal threshold \(e^{-40\log^2 B}\) has vanishing total failure probability even after polynomially many tests. The reciprocal-to-energy change costs only a constant in the lower bound because the positive reciprocals are bounded above.

The adaptation of [LC](../equivalence_20261227b/last_coeff.md) to every line of energy \(\mu\in[M_0/2,9B^2]\) has the following order of estimates. Use the local frequency \(\sqrt\mu\) through LC13. With \(M_0\) large this gives a direction of size \(O(B^{3/2})\) and derivative at least \(cB^{-2}\), without a gap loss. In the harmonic-tail recurrence substitute the *upper* bound \(9B^2\) for the energy, obtaining the same truncation estimate at \(B^k\), uniformly even at the bottom. The general direction derivative loss is at most \(CB^2 e^{41\log^2 B}\). A fixed large \(k\) therefore suffices for each first derivative to retain magnitude \(\gtrsim B^{-4}\) after normalization. In the second ball the change in that derivative is at most
\[
    C B^{4+4k}e^{82\log^2 B}e^{-8k^2\log^2 B}=o(B^{-4}).
\]
Here the two powers \(B^{2k}\) bound the suprema of the two direction polynomials. A line section at threshold \(e^{-8k^2\log^2 B}B^{-(2k+12)}\) loses \(O(B^{-8})\) of the volume per tested line, hence \(O(B^{-6})\) in all. The enlarged energy intervals have room for the small min–max displacements. The finitely many energies near zero are handled once by the qualitative NM argument, valid in the logarithmic topology because even polynomials are dense and its fixed smooth norms are controlled.

### Frequency sequence and errors, UW5–UW8

The number of real packets is \(O(B^{1/16})\), with all frequencies \(B+O(B^{9/16})\). On each of the fixed patch pairs a unit-speed phase exists for the preceding metric by its normal coordinate construction. The background family has uniform bounds through every fixed order and stays near the round metric in the needed low norms. Local coordinate pairs can therefore be fixed with uniform room. Even phases on the disjoint antipodal partners preserve the even density.

The packet \(H^s\) bound after division by its amplitude is \(O_s(B^{s+1/16})\). Taking the degree cutoff \(B^2\) gains any required inverse power in any fixed target norm. The respective logarithmic costs of the projected packets and the two perturbation blocks are bounded by polynomial factors times
\[
   \exp((-6+o(1))\log^2 B),\quad
   \exp((-16+o(1))\log^2 B),\quad
   \exp((-4k^2+o(1))\log^2 B).
\]
They are summable. The *unweighted* suprema give a future tail bounded by \(e^{-8K^2\log^2 B}\). The coefficient displacement over the segment to the final density costs at most \(CB^2 e^{42\log^2 B}\) times this tail. Together with the min–max gap estimate this gives UW1 for all \(X\) by passing to the next successful stage. The constant can depend on \(K\), which is fixed independently of all time lists. At the current stage every correction outside the main oscillation, including \(\eta^2\), is \(O_N(a_B B^{-N})\) relative to the background density as in UW6.

For the background projection \(P\) through \(2M\), the inverse on its complement has bounded graph-norm cost because \((1+\lambda')/(\lambda'-\lambda)\) stays bounded at \(\lambda'>2M\), \(\lambda\le M\). Expanding a low input on the final metric costs at most a polynomial factor by the round comparison count. Hence the \(H^2\) remainder in UW7 controls the \(H^1\) remainder of the products of first derivatives in UW8, using uniform low \(C^2\) bounds on the other factor. The term \(P(Lv)\) in place of \(L_b Pv\) is essential. The proof uses the correct term.

### Suppression and windows, UW9–UW10

With \(n=\lfloor B^{1/2}\rfloor\) and \(d_0\le B^{1/100}\), the background harmonic recurrence at \(m\ge n\) gives at least \(c m/d_0\) iterations with ratio at most \(CM/m^2\). Even after summation with the \(C^2\) derivative losses this yields \(O(e^{-cB^{2/5}})\). The geometric series approximating the inverse polynomial density has the same accuracy. Thus the approximant to \(A_0\) has degree \(O(n)\) and polynomial norm. After \(J=\lfloor B^{1/8}\rfloor\) iterations the degree is \(O((J+1)n)\). The factor \(2B^{-2}pL_0\) costs at most \(CB^{-3/4}\) per step in the background norm. The cumulative errors of replacing \(\rho_0^{-1}\) by \(p\) are still \(O(e^{-c'B^{2/5}})\), and \((CB^{-3/4})^J\) beats \(e^{-B^{1/10}}\) with room. This proves UW9 with the changing background.

For UW10 both groups \(e^{itL},e^{itL_b}\) are bounded uniformly in a common round space because the densities are uniformly comparable. Their domains are the same \(H^2\). For a domain vector the Duhamel integral uses
\[
    (L-L_b)e^{itL_b}u=(\rho_0/\rho-1)e^{itL_b}L_bu .
\]
Fourier inversion of the fixed smooth cutoff then gives the first bound, with factor \(B^{-3/2}\int |t\widehat\psi(t)|\,dt\). The second follows from the lower support energy and the energy form. In particular the combined bound for the old coefficient is
\[
 \|G_{j,\nu}A\|
 \le C(1+M)^C (B^{-1}+B^{-3/2})a_B B^{1/16}
                  +C e^{-B^{1/10}}=o(a_B).
\]
The direct quasimode error \(CB(1+M)^C\) divided by the window width \(B^{3/2}/4\) costs \(O(B^{-1/2}(1+M)^C)\) on each packet. Even summing over all \(O(B^{1/16})\) packets leaves \(o(1)\). The fixed choice of small \(\delta\) works for the finite set of polynomial losses. The main terms have a joint lower bound by UW3, the positive spectral gap and oscillatory averaging on each patch. Multiplication by \(L^{-1}\) on the output support costs the factor \(B^{-2}\) up to constants. This verifies UW2 with its positive-input restriction. The estimates before that lower bound are valid also for the constant part of an input.

## 2. From these bounds to the all-list assertions

The band cutoffs in U4 follow from \(2(2.05)(1.01)<5\), \(5.9(0.99)>5\), \(6.1(1.01)<7\), and \((5.9+1.95)(0.99)>7\). The extra pair terms have a fixed finite prefix on one factor and hence cost \(O(X)\) in the count through \(X\). Even-even pairs alone have asymptotic density one quarter by the free quotient under the two antipodal maps. A dyadic union bound over \(O(X^4)\) pairs of pairs and UW1 gives U42 for almost every fixed relative scale. No simplicity of the full odd spectrum is needed.

In each octave the index stride in U44 bounds the number of selected neighbors on each side of a selected energy by the original count on that side divided by the stride. There is no extra rounding constant when counting from a selected index. The closed-manifold Weyl remainder thus gives \(Ck(u+E^{-1/2})\) neighbors at relative distance \(u\), and U42 truncates the integral against \(du/u\). The total logarithm is \(O(k)\) because \(E^{-1/2}\log^2 E\) is bounded. In the cofactor estimate of [JI](../equivalence_20261227b/five_joint_filters.md), the ratio of normalized determinants uses only the ranges of the parameters and costs \(e^{C TE}\). After restoring the two Vandermonde factors and the remaining factorial, the cost is at most
\[
      e^{C(TE+k)} \left(\frac{k}{TE}\right)^{k-1}
                         \le e^{C'(TE+k)}
\]
when \(TE\ge c_0k\). This check is important for the commensurable case as well.

Removing both constant strips by \(z_0=(f^2-1)\otimes(f^2-1)\) preserves the count and all remaining coefficients. Every summand is a measured pair. In [U, Section 4](upper.md), the selected scales and the Taylor-moment annihilation can now use the same constants throughout because U44 holds at **every** large scale. For rank at least three the parameters \(w=(H\delta(H))^{1/5}\), \(R=\lfloor H^2/w^4\rfloor\) give \(T_E\delta(H)\gtrsim w^2\) and \(E/H\lesssim w^{-1}\). Thus the [ML mesh bound](../equivalence_20261227b/lead_lists.md) supplies the \(R\) samples at each scale even when \(w\) diverges very slowly. The rank-two rational approximation and the badly approximable case use only \(k\asymp R\) samples at one scale, so do not establish a logarithmic improvement. At rank one, \(k\asymp E^2\) with \(TE\asymp E^3\) gives the input power \(2/3\). All cases use list-dependent samples **after** the metric is fixed.

The pair isometry is bounded on these unit inputs by \(e^{O(R)}\) in site supremum from their coefficient-one-norm and stochasticity. A lazy step has norm below one on the orthogonal complement of constants by the full cutoff and the simple constant. Applying its \(D\)-th power to a normalized point mass gives the required exponential tail at that center. Choosing \(D=\lceil A R\rceil\) absorbs the input cost. The five components of U46 need the middle compression only on even-even inputs, whose smooth products by \(g_i\otimes1\) remain in the pair space. No microscopic multiplication invariance is presumed.

For the first stage \(B\ge R^{C_r}\), one has \(\log B\le KC_r\log R\), so both the spatial and the spectral truncation errors are \(o(a_B B^{-2})\). The second-factor truncation increases each total energy interval by at most \(R^2\), much smaller than the inter-window gap. The contractions \(Q_j\) need only commute with total spectral projections. Each tail of such a projected stack has norm at most the norm of the stack. Summing the angular variation over the windows and excluding all zero sample values yields a window of variation
\[
       O(D^r/B^{1/16})=o(B^{-1/64}).
\]
This cancels the allowed singular-value ratio in U47. All five components have the same exponential-polynomial coefficient vector, so the cost in U48 is a factor of five. This verifies the lower bounds. The small-band fixed-\(q\) argument uses \(O(\sqrt X)\) energies per deleted window at \(X=D^{2r+6}\), giving \(\gtrsim D^{r+3}\) independent windows. Four observations use the earlier FTS test only. The upper placement claims use the previously established constructions cited in U4, not new constructions in this audit.

## 3. Optional refinement of UW with simple unordered sums

The following extra condition can be imposed in UW without changing its frequency stages, exponent choices or any time quantifier. Write \(\mu_0=0<\mu_1<\cdots\) for the even eigenvalues.

**Lemma WB.** One may further require
\[
        \mu_i+\mu_j=\mu_k+\mu_l
        \quad\Longrightarrow\quad \{i,j\}=\{k,l\}
                  \text{ as multisets}.                            \tag{WB}
\]
This condition is on one sphere. It includes repeated terms and zeros. It is preserved by constant rescaling of that sphere.

**Proof.** The key is a uniform bound of two on the derivative order needed to break any individual unwanted equality at simple lines. This avoids assuming that the prescribed sequence of large perturbations meets an arbitrary residual set.

Consider a fixed finite prefix on a region where those even lines are simple and separated from the next. Write the signed difference of the two sums as \(F=\sum_i c_i\mu_i\) with the constants grouped and zero terms discarded. Use eigenfunctions \(\phi_i\) normalized in \(\rho\,d\sigma\). For additive even polynomial variations \(h\),
\[
          DF[h]=-\int h P\,d\sigma,\qquad
                        P=\sum_i c_i\mu_i\phi_i^2 .
\]
Suppose \(F=0\) and all first and second directional derivatives vanish at one density. Then \(P=0\) by density of even polynomials. Polarization of the second derivative gives \(\dot P_h=0\) pointwise for every such \(h\). The identity valid for all nearby simple lines is
\[
 L_0P=2\rho\sum_i c_i\mu_i^2\phi_i^2
                          -2\sum_i c_i\mu_i|d\phi_i|_{g_0}^2 .
\]
Differentiate it at this density. Every term except multiplication of \(h\) by \(2\sum_i c_i\mu_i^2\phi_i^2\) is compact as a linear map from even \(L^2\) to \(L^2\). Indeed the left side is zero for polynomial \(h\), the scalar eigenvalue derivatives have finite rank, and the reduced eigen-equation plus normalization bound \(h\mapsto\dot\phi_i\) from \(L^2\) to \(H^2\), gaining compactness into \(H^1\). Hence the multiplication map is compact by density. An even continuous multiplier on this nonatomic space is compact only if zero, by normalized indicators in disjoint antipodally paired patches. Integration against \(\rho\,d\sigma\) gives \(\sum_i c_i\mu_i^2=0\). Two unordered real pairs with the same sum and sum of squares are identical, contradicting simplicity and the chosen pairs. This is a finite-jet version of [the earlier open-set derivation](../equivalence_20261227b/last_review_six.md).

For each fixed prefix, previous successful stages supply uniform positive gaps there, including the next line, at every later center. More explicitly take a stage whose prefix through \(5B^2\) contains these indices by round comparison. Its bounds persist up to a factor two at every later intermediate center by the same future-tail estimate as in UW. The closure of the later centers, allowing all admissible choices with these gaps, lies in a compact smooth family by the uniform logarithmic norm. On this compact family, for each nontrivial comparison of two pairs, a finite cover and finitely many even polynomial directions suffice. In each neighborhood either \(|F|\), a first directional derivative, or a pure second directional derivative is bounded below by a fixed positive constant. This uses the preceding finite-jet argument and continuity of the isolated projections. The constants and degrees can depend on the fixed prefix. By shrinking the neighborhoods before extracting a finite cover, the entire first ball in UW4 about any such center lies in a suitable neighborhood for all sufficiently large stages. Equivalently use that the perturbations tend to zero in every fixed smooth norm, uniformly over the balls.

Inside that ball impose \(|F|\ge e^{-80\log^2 B}\) for this finite list of relations. In a direction with a first derivative bounded away from zero the excluded length is \(O(e^{-80\log^2 B})\). With second derivative bounded away from zero it is \(O(e^{-40\log^2 B})\), by separating the small first-derivative region from the two monotone regions or by strict convexity after changing sign. The slice-volume factor \(CB^4 e^{32\log^2 B}\) still gives a vanishing failure probability for all tests in the prefix. This intersects the successful LSQ event at that stage. The second UW4 perturbation and every future tail are \(o(e^{-80\log^2 B})\) in supremum norm since \(k>9\) and \(K\) is chosen as in UW. The finitely many tested eigenvalues are Lipschitz there by min–max, so the inequalities survive with half the threshold.

Select successive sufficiently late stages to treat prefixes \(1,2,\ldots\), retaining the ordinary UW construction at every intervening stage. The frequency sequence remains \(B_{\mathrm{next}}=B^K\). For each prefix the eventual stage is available uniformly as proved above. No requirement on an as-yet-unknown future time list is used. This proves WB. \(\square\)

## 4. Separating all five even multipliers on one factor

Use the refined density and denote its first positive even cluster by \(g_i\), with energies \(\lambda_i\), \(1\le i\le5\). Write \(\mathcal D_1=\bigcup_{s>0}\operatorname{ran}e^{-sL}\) on even functions, and \(V=\operatorname{span}\{1,g_1,\ldots,g_5\}\).

**Lemma WC.** For heat vectors \(u_i\in\mathcal D_1\),
\[
          y=\sum_i g_i u_i\in\mathcal D_1
                         \quad\Longrightarrow\quad u_i\in V
                                     \quad\text{for every }i .
                                                                    \tag{WC}
\]

**Proof.** The packet argument in UW, prior to its lower bound with UW3, applies to a sum of five products with different inputs. Truncate each input to energies through \(B^\delta\), writing \(u_{i,B}\). The errors are \(O(e^{-cB^\delta})\) in \(C^2\) by the positive heat times and elliptic regularity. For each patch and packet its leading amplitude in the sum is
\[
            \chi_\nu\sum_i
               \langle dg_i,du_{i,B}\rangle_{\rho_0g_0}.
\]
If the limiting sum of gradient inner products is nonzero somewhere, some patch amplitude has norm bounded below. Oscillatory averaging and the leakage bound of UW give a window norm \(\gtrsim a_B B^{-2}\) for \(\sum_i g_i u_{i,B}\). This contradicts both the truncation error and the \(O(e^{-c'B^2})\) norm of the corresponding window of \(y\). Thus \(\sum_i\Gamma(g_i,u_i)=0\) and
\[
                         Ly=\sum_i g_i(L+\lambda_i)u_i.
\]
The same reasoning applies inductively to all powers, since each finite power of \(L\) preserves the union of positive heat ranges. Taylor expansion at heat time zero on these vectors and analytic continuation in positive time give
\[
              e^{-sL}y=\sum_i e^{-s\lambda_i}g_i e^{-sL}u_i
                                      \qquad(s>0).
\]
The spectral expansions are absolutely convergent in \(L^2\) for positive time by Cauchy–Schwarz and heat trace finiteness. Compare coefficients successively at increasing exponents, multiplying by the least exponential's inverse and sending \(s\) to infinity. For even \(\mu>0\) outside the cluster, WB says \(\lambda_i+\mu\) is neither a single eigenvalue nor any other sum of the displayed form. Therefore \(g_i\Pi_\mu u_i=0\). Since a nonzero eigenfunction cannot vanish on an open set, the smooth component \(\Pi_\mu u_i\) vanishes. This proves WC. Swapped terms at sums of two cluster energies need no separation. \(\square\)

For the original UW metric without WB one can instead use just the single \(g\) of U49 and \(V=\mathbb R1\), obtaining the same implication for this one multiplier. A direct way to complete U49 after the gradient identity is to choose the projection of the round Morse function \(x_1^2-x_2^2\). A sufficiently close \(C^2\) projection remains Morse. Every upward gradient trajectory has a critical point among its limit points by compactness and the finite integral of the squared gradient along it. A smooth function constant along trajectories then takes values in the finite set of its values at the critical points. Connectedness makes it constant. This route needs no unique continuation for heat vectors.

## 5. From six observations to growth with every list

Take \(p=5\) multipliers on each factor for the refined metric, or \(p=1\) on each factor without the refinement. Use \(V\) and the implication of Section 4 for that choice. They are preserved by the fixed rescaling of the second sphere. Put \(\mathcal H=\mathcal E_1\otimes\mathcal E_2\), take \(Q_i\) to be the orthogonal projection onto \(V_i^\perp\) and let \(Q=Q_1\otimes Q_2\). Write
\[
   K_s=e^{-s(L_1+L_2)},\qquad
   A_{i,s}=M_{g_i\otimes1} K_s,\qquad
   B_{i,s}=M_{1\otimes g_i} K_s,\qquad
   \mathcal D=\bigcup_{s>0}K_s(Q\mathcal H).
\]
The two generators act on their respective tensor factors. The omitted tensor identities are understood. The union \(\mathcal D\) is a linear subspace by nesting. All \(Q_i\) commute with their heats.

For clarity about the measured data, the three-insertion half-word isometry agrees with the pair isometry on \(\mathcal H\). For each letter \(b=g_i\otimes1\) or \(1\otimes g_i\) the smooth product remains in that space. Appending a multiplication and a positive propagation gives the exact identity \(P_t M_{\widehat b} U|_{\mathcal H}=U K_t M_b|_{\mathcal H}\), by the six-observation Gram matrices. Taking adjoints **after the restriction** supplies the row actions \(M_bK_t\), just as in [the six-observation audit](../equivalence_20261227b/last_review_six.md). The unit gives \(K_t\). If \(S_D\) is the projection of the site rows in the radius-\(D\) ball to \(\mathcal H\), taking their linear span, each listed operation raises \(D\) by at most one. A composition giving the sum \(s\) costs at most its number of listed steps, even if the microscopic operators fail to commute. Any infinite ball gives the corresponding lower bound immediately.

### A separation property

For arbitrary finite collections \(u_{i,s},v_{i,s}\in\mathcal H\), with \(s>0\),
\[
 Q\sum_{i,s}(A_{i,s}u_{i,s}+B_{i,s}v_{i,s})\in\mathcal D
 \ \Longrightarrow\
       Q\sum_sK_su_{i,s}=Q\sum_sK_sv_{i,s}=0
                             \quad\text{for every }i .             \tag{WD}
\]
Indeed slice at any second-factor eigenline perpendicular to \(V_2\). The left side is a first-factor heat vector in that slice. All \(B\)-terms are also first-factor heat vectors because those multipliers act on the second factor. This remains true after projecting by \(Q\). Restoring the first coordinate's finite \(V_1\) component gives a sum of \(p\) first-factor multipliers of heat vectors which is itself a heat vector. Apply WC, or U49 when \(p=1\). Thus each input sum in that slice lies in \(V_1\). This proves the first assertion for all slices. Exchanging factors proves the second.

Fix one listed time \(t\). Taking a complement \(E_D\) of \(\ker Q\) in \(S_D\), a relation
\[
      Q\Big(K_t x+\sum_i (A_{i,t} y_i+B_{i,t} z_i)\Big)=0
                         \qquad(x,y_i,z_i\in E_D)
\]
forces \(Qy_i=Qz_i=0\) by WD and injectivity of \(K_t\), and then \(Qx=0\). The complement makes all inputs zero. Hence \(\dim QS_{D+1}\ge(1+2p)\dim QS_D\).

For \(p=1\), the root has nonzero constant component. If it has a nonzero mixed projection there is nothing to start. Otherwise a nonzero mean-zero strip gives a mixed vector by the opposite multiplier. A pure constant gives one by two successive opposite multipliers. Thus \(\dim QS_2\ge1\), proving \(3^{D-2}\) for \(D\ge2\).

For \(p=5\), in either single factor write \(T_0=e^{-tL_i}\) and \(T_j=M_{g_j}T_0\). The family \(Q_i T_jT_k\), \(0\le j,k\le5\), has zero common kernel. The two units first force the input into \(V_i\). One multiplication after an initial unit, using the Morse linear combination \(g\), forces the heated input to be constant by U49, since \(V_i\) consists of heat vectors. Two multiplications by that combination on a nonzero constant cannot lie in \(V_i\), again by U49 since \(e^{-tL_i}g\) is nonconstant. Linear combinations here are permitted because we are testing a common kernel. Now use two successive first-factor letters and two successive second-factor letters, allowing units. The projected four-step operators include all products
\[
             (Q_1 T_0^2 T_jT_k)\ \otimes\
                         (Q_2 T_{j'}T_{k'} T_0^2)
\]
with the corresponding factor's own \(T\)'s. Both families still have zero common kernel by heat injectivity and commutation of each \(Q_i\) with heat. Their tensor products have zero common kernel, since the adjoint ranges of each family together span a dense space. The root row is nonzero by its constant coefficient. Thus \(\dim QS_4\ge1\) and \(|B_D(o)|\ge11^{D-4}\). No product of two new letters at one observation is used.

### All additive relations of the time list

Let \(\mathcal T\) be the set of distinct nonnegative sums of the listed times, including zero, and \(l(s)\) the least number of steps yielding \(s\). Put
\[
             P(z)=\sum_{s\in\mathcal T}z^{l(s)},\qquad
                 a=2p\in\{2,10\}.
\]
Its coefficients grow at most polynomially by counting nonnegative integer tuples. Let \(0<\rho_*<1\) be the unique root of \(a(P(\rho_*)-1)=1\). It exists because \(P\) increases strictly and tends to infinity at 1. Then
\[
                        |B_D(o)|\gtrsim \rho_*^{-D}.                \tag{WE}
\]

To prove this, start with a row combination having nonzero \(Q\)-projection as just established. A single additional \(A_{1,t}\) produces a vector \(v\) with \(Qv\notin\mathcal D\), by WD. This costs a total of at most \(D_0=3\) or \(5\) steps respectively. For each integer \(j\ge0\) use every ordered history consisting of blocks \(A_{i,s}\) or \(B_{i,s}\) with \(s>0\), **total cost exactly \(j\)**, applied to \(v\). At cost zero take only \(v\). Their \(Q\)-projections are linearly independent modulo \(\mathcal D\).

For induction at cost \(j>0\), group a relation modulo \(\mathcal D\) by the last block applied. WD gives, for each fixed multiplier separately, \(\sum_sK_s Q w_s=0\), where \(w_s\) is a linear combination of the histories of cost \(j-l(s)\). Take the least numerical \(s_0\) with a nonzero coefficient group and cancel \(K_{s_0}\) by injectivity. Each remaining term contains a heat step of length \(s-s_0>0\), so it belongs to \(\mathcal D\). Hence \(Q w_{s_0}\in\mathcal D\), contradicting the induction hypothesis at that fixed smaller cost. Fixing the cost before induction avoids having to distinguish a free empty word from a sum of nonempty ones.

Finally allow a last plain heat \(K_s\), \(s\ge0\), with the combined cost still exactly \(j\). The same least-time cancellation, now in a relation equal to zero, gives ordinary independence of the projected images. Counting the formal histories gives
\[
                  b_j=[z^j]\frac{P(z)}{1-a(P(z)-1)}.
\]
There are \(b_j\) independent vectors in \(QS_{j+D_0}\). The denominator has precisely one root of modulus at most \(\rho_*\). Indeed equality in the triangle inequality on that circle forces all terms of \(P(z)-1\) to have positive real phase, and the coefficient of \(z\) is nonzero. The pole is simple. Expanding at that pole and applying Cauchy's estimate on a slightly larger circle inside the unit disk gives
\[
                b_j\sim \frac{P(\rho_*)}{a\rho_*P'(\rho_*)}
                                      \rho_*^{-j}.
\]
This proves WE. The count has the correct exponential order for the algebraic span from a nonzero smooth-side starting vector under these \(1+2p\) types of operators. Every such word of length at most \(D\) can be written in the block form with minimal total cost at most \(D\), giving the upper bound \(\sum_{j\le D} b_j=O(\rho_*^{-D})\). For a nonzero vector without constant coefficient in the \(p=1\) case a pure nonzero strip also gives an immediate mixed vector. This upper count concerns word spans, not the existence of a graph comparison at that rate.

An independent rank-\(r\) sublist gives \((1-z)^{-r}\) as its own series. Including extra times can only lower the cost of each old sum, so \(P(z)\ge(1-z)^{-r}\) on \(0<z<1\). This yields \(\rho_*^{-1}\ge [1-(a/(a+1))^{1/r}]^{-1}\). Also \(P(z)>1+m z\) on this interval because the finite list has \(m\) distinct positive members and there are sums not themselves listed. Hence \(\rho_*^{-1}>a m\). The estimates are independent of any Diophantine constants or minimum separation between distinct time sums. The full six-observation statement retains the upper-band cutoff and the original nonzero microscopic spacing throughout.
