# Two long paths per visible direction obstruct a cubic comparison

The delay in [XPF](extended_floor.md) can send an exceptional linear combination very far while its prescribed low projections remain tiny. Using this operation on both heat coordinates of a general shell encounters a volume obstruction. The proof below includes arbitrary redistributions of the norm of a spectral input over countably many path copies. It uses the exponential tail of **one propagated square**, without additional bounds on the many prescribed low columns.

* Theorem NU rules out balanced product paths on a smooth four-torus for every rationally independent pair of times. The same obstruction applies to arbitrarily unequal lengths if the short end faces isolate their coordinates. These are properties of [FMU](five_mixed_upper.md) and XPF.
* Theorem NUA quantifies what an asymmetric construction would have to do. For \(M\gg E\) visible directions at energies \(O(E)\), nearly all must have copies of length at least order \(M\) in one direction and at most order \(E^2/M\) in the other. In particular a window test of size comparable to \(E^2\) requires a bounded short length and a long length of order at least \(E^2\). The short face itself must have spatial diameter at least order \(M\) on a contributing column.
* Theorem NUC proves the corner localization used in both results even without isolation of the spectral coordinates, for a class of packets with arbitrary orthogonal end frames. It gives exact interpolation of up to \(C E^2\) distinct spectral inputs using degree \(O(E)\) in two perturbed heat variables. No separation of the input energies is needed. This extension uses a badly approximable time ratio.

These are obstructions to specified realizations. They do not prove that unrestricted cubic comparison fails. A single shared path with a banded first motion, as in [NM](next_metric.md), has a different geometry.

## 1. Intrinsic data and the path hypotheses

Work in the rank-two comparison through five. Let \(f\) be an observed real eigenprobe, \(g\) its bounded representative, \(K_t\) the smooth heat and \(U\) the pair isometry of [FM](five_mixed_lower.md). We may restrict to the cyclic space of \(f^2\), or use the full measured pair space. Write \(L\) for the restricted Laplacian and \(Y=U^*M_gU\) for the compressed smooth multiplication there. The identities used are
\[
      P_t U=U K_t,\qquad U K_{t_0}f^2=P_{t_0}g^2,\qquad
           Y=\Pi_{\mathcal H}M_f|_{\mathcal H}.                    \tag{NU1}
\]
Here \(t_0\) is any one listed step with a spectral gap on the complement of the constants. Such a gap holds for full cutoffs. Let \(B_D\) be the radius-\(D\) ball about one fixed site in the union support graph, containing the supports of all moves of at most \(D\) steps from that site. Assume finite balls. If using a Euclidean placement, one may take Euclidean balls with distances divided by a uniform positive jump bound. Each step still enlarges a ball by at most one. Let
\[
                          Z=U K_{t_0} f^2 .
\]
By the lazy-step estimate of FM and boundedness of \(g\),
\[
                      \|\mathbf1_{B_D^c}Z\|_2\le C e^{-cD}.       \tag{NU2}
\]

Consider an unbounded sequence of integer scales \(E\). At such a scale take a finite orthonormal family \((\phi_i)_{i\in I_E}\) of smooth eigenvectors in the pair space and write \(M=|I_E|\), \(V=\operatorname{span}\{\phi_i:i\in I_E\}\). Suppose for a fixed \(A>0\)
\[
    \lambda_i\le A E,\qquad
          |\langle K_{t_0}f^2,\phi_i\rangle|\ge e^{-AE}.          \tag{NU3}
\]
A bound on the unpropagated square of the same form suffices by increasing \(A\). Use \(m_E\) output projections \(R_j\) supported on disjoint ordered finite spectral intervals, commuting with \(L\), such that
\[
  h_j=\sigma_{\min}(R_jY|_V)\ge e^{-A E},\qquad
   \|R_jY|_V\|\le \kappa_E h_j,\qquad
                \frac{m_E}{\kappa_E E^2}\longrightarrow\infty .   \tag{NU4}
\]
The projections need not keep the entire spectrum of their intervals. All constants in bounds below are independent of the growing scale.

### Product paths

For each tested \(i\) allow finite or countably many occurrences \(p\) with label \(i(p)=i\) and \(\sum_{p:i(p)=i}|\omega_p|^2=1\). An occurrence has two integer lengths \(l_{1p},l_{2p}\ge0\), and unit path vectors \(x_{ap}\) on \(0,\ldots,l_{ap}\). Use real coordinates. Assume there are jointly orthonormal atomic vectors \(v_{p,\mathbf u}\), indexed by these occurrences and \(0\le u_a\le l_{ap}\), with
\[
     U^*v_{p,\mathbf u}=\omega_p x_{1p}(u_1)x_{2p}(u_2)\phi_{i(p)} .
                                                                    \tag{NU5}
\]
Bessel is equality for \(U\phi_i\) in its own occurrence span, so (NU5) is precisely a product expansion there. The vectors \(v_{p,\mathbf u}\) can be arbitrary changing orthogonal combinations of conditional slots, with no requirement that their site supports be disjoint. Impose
\[
 \begin{split}
  |x_{ap}(l_{ap})|&\ge e^{-AE}\quad(a=1,2),\\
  \operatorname{supp}v_{p,\mathbf u'}&
       \subseteq N_J(\operatorname{supp}v_{p,\mathbf u})
                      \qquad(\|\mathbf u-\mathbf u'\|_1=1),\\
  \operatorname{diam}\operatorname{supp}v_{p,(l_{1p},l_{2p})}
                  &\le JE ,
 \end{split}                                                       \tag{NU6}
\]
for a fixed \(J\ge1\). Here \(N_J\) denotes a distance-\(J\) neighborhood and the second condition applies in both directions. The corner is the **far end of both scalar recurrences**, opposite the depth-zero measurement rows. The last condition is automatic for isolated corner slots. Section 5 below proves it in a larger class.

These hypotheses have direct checks in the delayed path method. In the form (U3) of FMU write \(p_0=1,\ p_v=b_v p_{v-1}>0\) for the zero mode before adding the terminal potential. If the positive normalized vector \(x\) has eigenvalue \(s=e^{-\tau\lambda}\) at scale \(\eta\), then taking its inner product equation against \(p\) gives
\[
                          \eta d\, p_l x_l=s\langle p,x\rangle .
                                                                    \tag{NU7}
\]
Thus \(x_l\ge c_1s\) whenever \(x_0\ge c_2>0,\ p_l\le C,\ \eta d\le C\). This holds in FMU and XPF and permits the bounded last-edge adjustment of NM. No bound on the length or on a decay parameter is used. In particular taking a much faster decaying path profile cannot remove the end mass while retaining these equations. Length zero has unit endpoint.

For the second line of (NU6) the block between adjacent depths sends the transformed column at one end to a nonzero scalar multiple of the one at the other end. It suffices that this block have bounded propagation. In a conditional realization one can project to a chosen depth at both sides by within-cell projections. A nonzero block of a high motion between cells requires a move between those cells, and the common positive cell law connects all outcomes within each cell. Hence such projections cost bounded distance. In a list constructed by products of generators with positive loops, every edge of a generator used in that list is retained in the union graph. This verifies the condition using actual moves and does not require edges between arbitrarily numbered slots.

## 2. Two-dimensional growth from a corner and escape from the low window

Say the paths satisfy the following alternative at scale \(E\). For each occurrence at least one of the following holds.

* Both lengths are at least \(E\).
* Both lengths are at most \(JE\).
* One length, say \(l_{1p}\), is less than \(E\), and for every \(u_2\) the support of \(v_{p,(l_{1p},u_2)}\) has diameter at most \(JE\). The exchanged condition is allowed.

This covers uniformly comparable lengths, including equal lengths, and also arbitrary lengths with isolated end faces.

**Theorem NU.** Under (NU1)–(NU6) and this alternative there are constants \(C_*,c_*>0\) with
\[
                       |B_{\lceil C_* E\rceil}|
                                  \ge c_* M E^2                  \tag{NU8}
\]
at every sufficiently large tested scale. In particular when \(M/E\to\infty\) these paths cannot yield a cubic comparison.

**Proof.** Fix \(H>A+2\). Choose a sufficiently large constant \(a\), to be used in (NU2) at radius \(\lceil aE\rceil\). Call a vector near if its support meets that ball. On all the corners which are not near, Bessel applied to the exterior part of \(Z\) gives
\[
   \sum_{p:\,\mathrm{corner\ not\ near}} |\omega_p|^2
                    \le C^2 e^{6AE-2caE}\le e^{-2(H+1)E}.        \tag{NU9}
\]
Indeed the corresponding coordinate of \(Z\) is the product in (NU5) times the coefficient of (NU3). This aggregate estimate allows arbitrarily many copies with arbitrarily small nonzero weights.

For each near corner with both lengths at least \(E\), translate backwards up to \(E\) steps independently on each path. All \((E+1)^2\) resulting vectors are supported in \(B_{\lceil (a+3J+1)E\rceil}\) by (NU6). They are orthonormal over all such occurrences. Thus the number of **labels** having even one such occurrence is at most \(|B_D|/(E+1)^2\) for \(D=\lceil C_1 E\rceil\) and \(C_1\ge a+3J+1\).

Remove those labels and let \(W\) be the span of the remaining inputs. For paths with both lengths at most \(JE\) and a near corner, the entire occurrence is supported in \(B_D\) on increasing \(C_1\) to \(a+3J+2J^2+2\). The other corners of such paths and the remaining long-long paths cost at most (NU9) in squared expansion norm. For a short first path with the third alternative, consider each end-face vector at \((l_{1p},u_2)\). If near, its entire line of first coordinates is supported in \(B_D\). On the others the same Bessel argument gives
\[
 \sum_{p,u_2:\,\mathrm{face\ vector\ not\ near}}
           |\omega_p|^2 |x_{2p}(u_2)|^2
                \le C^2 e^{4AE-2caE}.
\]
This pays for the whole missing line since \(x_{1p}\) has norm one. Apply the same argument to the other orientation. Assign each occurrence to just one applicable case. By orthogonality of the omitted expansion vectors and contraction on restricting to an exterior set, these estimates give
\[
      \|\mathbf1_{B_D^c}U|_W\|_{\rm HS}\le e^{-HE},
          \qquad \dim W\ge M-|B_D|/(E+1)^2 .                    \tag{NU10}
\]

For clarity the following rank argument also works at other radii \(D\) whenever \(m_E/(\kappa_E D^2)\to\infty\) and the exterior operator norm is at most \(e^{-HE}\). Set \(Y_D=U^*\mathbf1_{B_D} M_gU|_W\). Its distance from \(Y|_W\) is at most \(\|g\|_\infty e^{-HE}\). On each output test the singular values of \(R_jY_D\) are therefore in \([h_j/2,2\kappa_E h_j]\) for large \(E\). All its columns lie in the span of the images under \(U^*\) of the sites of \(B_D\). For two rationally independent listed times, their translates of total degree at most \(D\) lie in the corresponding span for \(B_{2D}\), by (NU1). Consequently
\[
                         \dim W\binom{D+2}{2}\le |B_{2D}| .     \tag{NU11}
\]
Indeed if it failed a dependence would give a nonzero \(W\)-valued sum \(p(\lambda)\) of \(J_D=\binom{D+2}{2}\) distinct real exponentials with \(\Pi_\lambda Y_Dp(\lambda)=0\) on each energy. There are at most \(J_D-1\) zeros. On the remaining ordered samples the unit directions have total angular variation at most \(\pi(J_D-1)\), by scalar testing against a standard Gaussian and Rolle's theorem as in [RT §2](focus_rank_metric.md). Some entire test avoids zeros and has variation \(o(1/\kappa_E)\). Subtracting its successive directions from the first unit direction and telescoping, each difference is acted on by a terminal spectral subset of \(R_jY_D\), of norm at most \(2\kappa_E h_j\). The resulting norm is \(o(h_j)\), contradicting the lower bound. Equations (NU10)–(NU11) imply (NU8). \(\square\)

## 3. Necessary asymmetry without the end-face hypothesis

**Theorem NUA.** Assume (NU1)–(NU6), \(M/E\to\infty\), \(M\le C E^2\), \(m_E/(\kappa_E M^2)\to\infty\), and cubic volume \(|B_D|\le C(1+D)^3\). Drop the three alternatives of §2. For every fixed \(0<\varepsilon<1\), at all large tested scales at least \((1-\varepsilon)M\) labels have an occurrence of nonzero weight with
\[
       l_{\rm long}\ge c_\varepsilon M,\qquad
       1+l_{\rm short}\le C_\varepsilon E^2/M .                 \tag{NU12}
\]
Moreover some vector at the short end, with the long coordinate free, in that occurrence has support of diameter at least \(c_\varepsilon M\).

**Proof.** Choose \(D=\lfloor bM\rfloor\) with a fixed small \(b>0\). At most \(\varepsilon M/3\) of the original labels can satisfy
\(\|\mathbf1_{B_D^c}U\phi_i\|_2\le e^{-(H+1)E}\). Otherwise their span has exterior norm at most \(\sqrt M e^{-(H+1)E}\le e^{-HE}\) and (NU11) bounds its dimension by \(C' D\), a contradiction on choosing \(b\) small. The stronger window hypothesis is used here.

Keep the definition of near at radius \(\lceil aE\rceil\) and take \(a\) large enough that (NU9) and the end-face Bessel bounds hold with \(H+3\) in place of \(H+1\). A near corner with \(l_{\rm long}<D/(4J)\) has its entire occurrence in \(B_D\), since \((a+J)E+1=o(D)\). For near corners with \(l_{\rm long}\ge D/(4J)\) the long length exceeds \(E\) eventually. The inward count of §2 yields
\[
       (E+1)\sum_{p:\,\mathrm{near\ corner},\ l_{\rm long}\ge D/(4J)}
                        \min(E+1,1+l_{\rm short})\le C'' E^3 .   \tag{NU13}
\]
Consequently at most \(\varepsilon M/3\) labels have any such occurrence with \(1+l_{\rm short}>C_\varepsilon E^2/M\), taking \(C_\varepsilon\) large and using \(E^2/M=o(E)\).

On each remaining escaping label the near-corner occurrences capable of leaving \(B_D\) must have the two lengths in (NU12). If all their short end-face vectors had diameter below \(D/4\), each near one would have its entire line in \(B_D\), since \(J l_{\rm short}=o(D)\). All other lines and the non-near corners together contribute exterior norm below \(e^{-(H+1)E}\), by the strengthened Bessel bounds. This contradicts escape. Ignore zero-weight occurrences throughout. The conclusion follows after decreasing \(c_\varepsilon\). \(\square\)

In particular a slowly varying profile on two comparable paths of length \(E^2\), followed by arbitrary folding of the two depth coordinates, cannot provide the needed escape. Inward volume in the proof is counted using orthogonality and the actual support propagation. No bound on the shapes or spacing of unused rows enters.

## 4. Smooth examples for the obstruction

**A power gap.** Take the fixed smooth four-torus and normalized probe \(F\) of [J §2](five_joint.md). Only the two-clock records are used here. In the simple reducing sector of the three weighted factors, take the inputs of \(\mathcal V_R\) in [JW §4](five_joint_windows.md) and put \(E=R^2\), with \(R=\lceil(\log N)^3\rceil\) on the successful sequence. Their number is \(R(R+1)^2\asymp E^{3/2}\). Their energies are \(O(E)\), and every coefficient of \(F^2\) on these directions has magnitude at least \(e^{-3\sqrt R}\). Thus (NU3) holds after a fixed positive wait. The projections onto \(\mathcal W_{j,N}\) have disjoint ordered enclosing intervals in total energy as verified in J §3. By (J11) their lower scales exceed \(e^{-2(\log N)^2}\), their condition numbers are at most \(e^{2\sqrt{\log N}}\), and their number is \(\lfloor N^{1/16}\rfloor\). This is more than enough for both window hypotheses.

Under the path alternatives of NU the volume along this sequence is therefore at least \(c E^{7/2}\) at radius \(C E\). Without the alternatives but retaining (NU6), a cubic realization would require short lengths \(O_\varepsilon(E^{1/2})\), long lengths \(\gtrsim_\varepsilon E^{3/2}\) and short-face diameters \(\gtrsim_\varepsilon E^{3/2}\) as in NUA. These statements apply to the scalar sector, or to a larger band when its proposed path decomposition has (NU5) on these directions.

**A residual class with simple ambient spectrum.** Use the simultaneous tests in [MA §2](lead_mixed.md) with its auxiliary \(d=4,r=3\), intersected with simple spectrum and cyclic first square. The tests are properties of the smooth metric. The actual realization is tested with two independent times. Write \(S_R=R\log\log R\) as in that note, and take \(E=\lceil(C+2)S_R\rceil\) with \(C\) from its first test. That test implies at least \(cR\log R\) positive levels through \(E\) with \(|\langle f^2,\phi_i\rangle|\ge e^{-E}\), after decreasing \(c\) if needed. Indeed all the analytic test times are at least one. Discarding higher levels costs \(O(e^{-E})\) per column and discarding the smaller coefficients through \(E\) costs \(O((1+E)e^{-E})\) by Weyl counting. Even the Hilbert–Schmidt cost over the polynomially many columns is smaller than the least retained singular value. The rank conclusion follows, as in [TR §5](mixed_two_radial.md). Remove any fixed low prefix. On the remaining chosen labels (MA3) applies because \(E<R^2\). Its \(m_N\) windows dominate \(\kappa_E E^4\). Thus NU requires
\[
              |B_{\lceil C_* E\rceil}|
                  \ \gtrsim\ E^3\log E/\log\log E
\]
along this sequence. This example uses the full first band and has no ambiguity about which energy lines are visible.

## 5. Corner localization without isolating the end rows

Here is an exact obstruction to replacing the final isolated rows by a dense orthogonal basis **within a common packet**. The two end operators will have to be local in that basis. They need not be the original heat multipliers. We first prove an interpolation lemma for their actual modified eigenvalues.

**Lemma NUI.** Fix positive rates \(\tau_1,\tau_2\) satisfying
\[
       |a\tau_1+b\tau_2|\ge c_0/(1+|b|)
           \quad ((a,b)\in\mathbb Z^2\setminus\{(0,0)\}),        \tag{NU14}
\]
and constants \(C_0,\rho>0\). Let \(G_a(s)=s(1+\sum_{k\ge1}c_{a,k}s^k)\) be real analytic series, possibly varying with \(E\), satisfying
\[
                 |c_{a,k}|e^{-k\tau_a\lambda_0}
                                      \le e^{-\rho E k}.        \tag{NU15}
\]
At any \(P\le C_0 E^2\) distinct real \(\lambda_i\ge\lambda_0\), polynomials of total degree \(\le C_1E\) in the two functions \(G_a(e^{-\tau_a\lambda})\) interpolate arbitrary values for all sufficiently large \(E\). The constants do not depend on the \(\lambda_i\), \(\lambda_0\) or the series. This is an exact rank assertion without a conditioning guarantee.

For example (NU14) holds for \(1,\sqrt2\) by taking the quadratic norm, and likewise for any positive independent rational basis of their span. More generally it holds for a badly approximable ratio. For the isolated-end result of §2 no such condition is needed.

### Proof of NUI

Choose a small constant \(\delta>0\), then take
\[
           m=\lfloor\delta E\rfloor,\qquad
           n=\lceil (C_0+1)E/\delta\rceil .
\]
Use the rectangular set \(0\le i\le n,\ 0\le j\le m\) of monomials, ordered first by increasing \(i\), then by increasing \(j\). The number exceeds \(C_0 E^2\), and the degree is \(O_\delta(E)\). We will show that every initial Wronskian is nonzero on \([\lambda_0,\infty)\).

For one ordered prefix write its distinct frequencies \(\mu_\nu=i_\nu\tau_1+j_\nu\tau_2\) and let \(\Delta\) be the Vandermonde product. We need a bound for simultaneous shifts \(h_\nu\) each zero or at least \(\tau_{\min}=\min_a\tau_a\):
\[
 \log\frac{|\Delta(\mu+h)|}{|\Delta(\mu)|}
  \ \le\ C (m+1)\big(1+\log(1+n/(m+1))\big)
                                 \sum_\nu h_\nu .                \tag{NU16}
\]
The constant depends only on the rates and (NU14). A zero numerator causes no difficulty. A bound obtained by taking absolute values of every first-order change separately would lose a factor of order \(\log E\).

For a pair set \(x=\mu_i-\mu_j\), \(R=h_i^2+h_j^2\). Applying \(\log t\le t-1\) to \((x+h_i-h_j)^2/(x^2+R)\) gives
\[
 \log\frac{|x+h_i-h_j|}{|x|}
    \le \tfrac12\log(1+R/x^2)+\frac{x(h_i-h_j)}{x^2+R}.
\]
Replacing the last term by \(h_i x/(x^2+h_i^2)-h_jx/(x^2+h_j^2)\) costs at most \(R/(2(x^2+R))\), since \(|h_i x|/(x^2+h_i^2)\le1/2\). Absorb this cost in another half logarithm. Splitting \(\log(1+R/x^2)\) into the upper bound \(\sum_{a=i,j}\log(1+h_a^2/x^2)\), the total cost per index \(i\) from these logarithms is at most
\[
      2\sum_{k\ge1}\log\big(1+(h_i(m+1)/(c_0 k))^2\big)
                    \le C h_i(m+1).
\]
Indeed (NU14) gives the spacing, and integrating the decreasing summand from zero gives the last inequality.

For the remaining signed sum fix one index with \(h=h_i>0\) and put \(z=\mu_i\). We must bound the sum of \((z-\mu_j)/((z-\mu_j)^2+h^2)\) over the prefix, with its own zero summand harmless. The prefix consists of full columns \(0\le i'<q\) and at most one partial column of \(m+1\) points. The latter costs \(O((m+1)/h)\). For a fixed \(0\le j'\le m\), with \(z'=z-j'\tau_2\), the full column sum over \(i'\) differs from its integral by \(O(1/h)\) by total variation. That integral is
\[
                 \frac1{2\tau_1}
             \log\frac{(z')^2+h^2}{(z'-q\tau_1)^2+h^2}.
\]
By the triangle inequality and \(h\ge\tau_{\min}\), its modulus is at most a constant times the sum of
\(\log(1+C(n+1)/(1+|z-j'\tau_2-u|))\)
over \(u=0,q\tau_1\). For each \(u\), ordering the distances to the equally spaced \(j'\tau_2\) bounds the sum over \(j'\) by
\[
           \sum_{k=1}^{m+1}\log(1+C'(n+1)/k)
              \le C'' (m+1)(1+\log(1+n/(m+1))).
\]
The last inequality follows from the factorial bound. Multiplying by \(h_i\) and summing proves (NU16).

Factor \(e^{-\mu_\nu\lambda}\) from the value of each monomial. The remaining factor is a product of powers of the two series in (NU15), expressed in \(X_a=e^{-\tau_a(\lambda-\lambda_0)}\). On the bidisk of radii \(e^{\rho E/2}\) its modulus is at most \((1+O(e^{-\rho E/2}))^{n+m}\le2\). The constant coefficient is one and every coefficient of multi-degree \(\beta\ne0\) has modulus at most \(2e^{-\rho E|\beta|/2}\) by Cauchy. Expand the Wronskian multilinearly using these series. The zero shifts give the ordinary exponential Wronskian, nonzero by (NU14). A term with choices \(\beta_\nu\) has frequency shifts \(h_\nu=\tau\cdot\beta_\nu\). Relative to the zero term, its exponential factors beyond the coefficient bounds are \(e^{-\sum h_\nu(\lambda-\lambda_0)}\le1\), and its determinant factor is bounded by (NU16). The series and all required finite derivatives converge absolutely.

Choose \(\delta\) small enough, before \(E\), that the factor multiplying \(\sum h_\nu\) in (NU16) times \(\max\tau_a\) is at most \(\rho E/4\) for large \(E\). This is possible since \(\delta(1+\log(1+(C_0+1)/\delta^2))\to0\). All other terms together, relative to the zero term, have modulus at most
\[
       \left(1+2\sum_{k\ge1}(k+1)e^{-\rho E k/4}\right)^{(m+1)(n+1)}
                     -1=o(1).
\]
This holds for every prefix. Nonvanishing of the initial Wronskians implies that a nonzero combination of any first \(P\) functions has at most \(P-1\) distinct zeros. For completeness divide by the first function and differentiate. The successive Wronskians of the differentiated quotients are the original ones divided by the corresponding power of the first function, by elementary column operations and the product rule. Induction and Rolle's theorem give the zero bound. Evaluation at the \(P\) nodes is therefore invertible. \(\square\)

### Application to a common product packet

Consider one packet with \(P\le C_0 E^2\) distinct energies \(\lambda_i\ge\lambda_0=\min_i\lambda_i\). The two axis lengths are constant over the packet and may differ from each other. At the last coordinate in direction \(a\) allow the individual path matrices, including their scaling, to be
\[
     J_{a,i}=
        \begin{pmatrix} A_a&u_a\\ u_a^*&d_{a,i}\end{pmatrix},
     \qquad s_{a,i}=e^{-\tau_a\lambda_i},\qquad
     e^{-\tau_a\lambda_0}\|A_a^{-1}\|\le e^{-\rho E}.             \tag{NU17}
\]
The common real symmetric \(A_a\) is positive definite, the common vector \(u_a\) is bounded, and \(s_{a,i}\) is the required eigenvalue. A length-zero axis uses \(d_{a,i}=s_{a,i}\) and an empty prefix. The prefix bound holds, for example, in a shell of scale comparable to \(E\) for the ordinary XPF recurrence before any last-edge adjustment. In the form (U3) the Dirichlet prefix with \(x_l=0\) satisfies
\[
  \|A_a^{-1}\|\le \operatorname{tr}(A_a^{-1})
    =\eta^{-1}\sum_{k=0}^{l-1}p_k^2\sum_{j=k+1}^l p_j^{-2}
    =\eta^{-1}\|T\|_\infty .
\]
Indeed summing the differences of \(x_k/p_k\) back from \(x_l=0\) gives the inverse triangular factor of the quadratic form and hence this trace. The last expression is exactly the triangular current estimate of [XP §5](extended_profile.md). The same scale condition should be checked when packets below the tested energy scale are included.

At each packet corner assume the projection onto the span of its orthonormal rows \(v_i=v_{p_i,(l_1,l_2)}\) and the two operators
\[
       \sum_i d_{a,i}|v_i\rangle\langle v_i|,\qquad a=1,2,
                                                                    \tag{NU18}
\]
have propagation bounded by a fixed constant. Here propagation is the maximum distance between indices of a nonzero matrix entry. These conditions hold for a square orthogonal frame on the packet layer with local motions, because the layer projections are within cells and (NU18) are the same-layer blocks of the corresponding motions. They are separate hypotheses when additional hidden states are mixed into that layer. On a short end face, when invoked below, make the analogous assumption for its layer projection and its own single end operator.

**Theorem NUC.** Under (NU14), (NU17) and (NU18) each corner vector has support diameter \(O(E)\), regardless of the end frame. For the tested energies \(\lambda_i\le A E\) the scalar endpoint amplitudes satisfy the first inequality of (NU6) with an enlarged constant. Thus Theorem NU applies to balanced packets with these data and the adjacent transfer property. In the unequal case of NUA a necessary occurrence with large short-face diameter must have packet size \(\gtrsim_\varepsilon M\) if the short-face operators satisfy the stated propagation assumption.

**Proof.** The Schur complement gives
\[
      d_{a,i}=s_{a,i}+\langle u_a,(A_a-s_{a,i}I)^{-1}u_a\rangle .
\]
The normalized eigenvector has end modulus
\((1+\|(A_a-s_{a,i}I)^{-1}u_a\|^2)^{-1/2}\).
For a tested label this is at least \(c e^{-C E}\) by (NU17) and \(\lambda_0\le\lambda_i\le A E\). Shift \(d_{a,i}\) by subtracting \(\langle u_a,A_a^{-1}u_a\rangle\) and divide by \(1+\|A_a^{-1}u_a\|^2\). The resulting value is \(G_a(s_{a,i})\) with
\[
      c_{a,k}=
       \frac{\langle u_a,A_a^{-(k+2)}u_a\rangle}
            {1+\|A_a^{-1}u_a\|^2}
                   \le \|A_a^{-1}\|^k,\qquad k\ge1.
\]
This is (NU15). Apply NUI to prescribe the value one at a chosen label and zero at all the others. Evaluating the polynomial in the shifted and scaled (NU18), with the layer projection as identity, gives the rank-one projector onto \(v_i\). Its propagation is \(O(E)\), since propagation adds under products and takes the maximum under sums. A rank-one projector has nonzero entries between every pair of points of the support of its vector. This proves the corner assertion exactly, without any bound on interpolation coefficients.

On any individual end face the corresponding \(d_a(s)\) is strictly increasing in \(s\) below the prefix spectrum, by the same formula. Single-variable interpolation isolates a projector with propagation \(O(1+P)\) there. A face of diameter at least \(c_\varepsilon M\) consequently requires \(P\gtrsim_\varepsilon M\). \(\square\)

## 6. What remains for the cubic problem

The obstruction is stronger than the failure of a particular triangular-wave address. It holds after any placement satisfying the stated local transfer and corner conditions. For energy \(E\) there are two independent costs of order \(E^2\) in the proof. The first is the number of positions reached by moving inward through depth pairs from one significant long corner. The second is the number of distinct heat translates needed per input still confined to a ball of radius proportional to \(E\). Splitting a label over infinitely many low-weight packets does not avoid the Bessel bound (NU9).

The argument leaves open a genuinely different representation using a short or absent second path and a widely spread row action, a non-product embedding, or a terminal dilation where the common coordinate layer does not have the local operators (NU18). In particular the interpolation proof does not cover arbitrary hidden spectral complements or arbitrary changes of the last edge. Isolated end faces obey the direct proof independently of those additional assumptions. The general minimum at rank two through five remains open between three and four.
