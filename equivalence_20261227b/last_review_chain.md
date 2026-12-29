# Independent audit of L6-T and the three successive rank gains

**Verdict.** [Theorem L6-T, (AT1)](last_review_analytic.md) passes review under the complete-cutoff, bounded-probe assumptions of [L6](last_six.md) and the specified common probability-one choice of surface. The estimate is a limit to infinity at every fixed site, not merely a subsequential improvement. In particular it excludes \(n\le3r\) at orders six and seven. There is no matching existence assertion at \(3r+1\).

## 1. The low amplitudes and the growing family of spectral tests

For the first odd mode \(f\) and any fixed list of \(k\) positive even eigenlines, the amplitudes \(A_j/\rho\) of (AT2) are odd. A vanishing real linear combination implies that the corresponding linear combination of the even eigenfunctions is invariant along the gradient flow of \(f\). Every trajectory has an accumulation point in the finite critical set, since the time integral of the squared gradient is bounded by the oscillation of \(f\). The invariant function thus has finite image and is constant by connectedness. Orthogonality to the constant and independence of the inputs force zero coefficients. This argument uses the two-critical-point property in [LAH §4](last_analytic.md). It requires no high-energy gap assumption.

Independence permits a nonsingular evaluation matrix at \(k\) points. None of the points can be an antipode of another, since oddness would then give proportional rows. By shrinking disjoint patches and the density neighborhood, continuity gives (AT5) uniformly for each unit real coefficient vector, with its choice of patch depending on the vector. All low eigenlines can be followed on a larger neighborhood with positive gaps in the appropriate parity sectors. Fixed-order smooth estimates are uniform there by the log-norm embedding, the finite gaps and ellipticity. A smaller ball with a fixed margin to the larger ball suffices when conditioning.

For the Chebyshev interpolation factors, \(\cosh(m\,\operatorname{arcosh}(1+m^{-2}))\) stays bounded. Thus \(T_m\) is uniformly bounded on the enlarged interval. Markov's polynomial derivative inequality there and the divided difference formula give
\[
       \sup_{|x|\le1+m^{-2}} |p_l^{(a)}(x)|
                                      \le C_a m^{2a+1}
\]
for each fixed derivative order \(a\), since \(|T_m'(x_l)|\ge m\). The width \(m^{-2}\) of each cutoff transition costs a power of \(m\) per derivative. The denominator \(E+Wx-\lambda-\mu_j\) in \(q_{lj,\rho}\) is comparable to \(B^2\) on the support. Extending by zero gives a smooth compactly supported multiplier with every fixed derivative bounded polynomially in \(m\). In particular three integrations by parts at \(|t|\ge1\) give \(\int|t\widehat q(t)|\,dt=O(m^C)\). No estimate of a derivative of order \(m\) of the spectral cutoff is needed.

## 2. Moving the density and the narrow polynomial tests

For a fixed unit \(c\in\mathbb R^{mk}\), some row has norm at least \(m^{-1/2}\). The corresponding patch with (AT5) contains \(m^2\) disjoint disks of radius \(c'/m\), with disjoint reflected copies in its antipodal patch. A common phase of unit gradient for the center metric is available on that patch by the local normal coordinates of [NG §2](next_review_gevery.md). An \(L^2\)-normalized bump at that scale has supremum \(O(m)\) and each fixed derivative introduces at most polynomial losses in \(m\). Nonstationary integration of the double-frequency term bounds the oscillatory packet norms below. Their supports are disjoint before round projection. The positive phase frequency is comparable to \(B\) because \(|Wx_{l_0}|\le B^{3/2}\). In \(L_{\rho_0}-E-Wx_{l_0}\) the quadratic term cancels, leaving \(O(Bm^C)\) in norm, also with any of the fixed amplitudes \(A_j/\rho_0\).

The degree-\(B^2\) round projection has tail from \(H^s\) into \(H^2\) of norm \(O(B^{4-2s})\). Multiplying by the packet \(H^s\) norm gives the claimed \(O(B^{4-s}m^{C_s})\). A linear combination of \(m^2\) unit coefficient coordinates costs at most another factor \(m\) by Cauchy–Schwarz. Even the \(O(B^2)\) spectral shift on that projection error can be absorbed by taking fixed \(s\) sufficiently large. Since \(m=\lceil100\log B\rceil\), polynomial powers of \(m\) do not affect this choice. Hence the projected packet span still has dimension \(m^2\), its original Gram bounds remain uniform, and its three estimates in (AT6) hold in the fixed round norm.

I checked the finite-difference identity (AT7) between arbitrary points \(\rho,\rho'=\rho+h\) on a parallel slice of the conditional ball. Write \(A_j(\rho)=\rho^{-1}D_j(\rho)\), where \(D_j(\rho)=\langle df,d\phi_j\rangle_{g_0}\). Here \(D_j\) is just a smooth function. The signs of the simple low lines can be chosen consistently. The estimates used in [NO §2](next_octaves.md) apply to each of these fixed low lines, giving
\[
 \|D_j(\rho')-D_j(\rho)\|_{H^1}\le C_k\|h\|_2,\qquad
 A_j(\rho')-A_j(\rho)
   =(\rho')^{-1}\big(D_j(\rho')-D_j(\rho)\big)
          -(A_j(\rho_0)/\rho_0)h+O_{L^2}(B^C\varepsilon_B\|h\|_2).
\]
For the first estimate, the difference of the low eigenfunctions is \(O(\|h\|_2)\) in \(H^2\) by subtracting the generalized equations, testing with the original line and applying the reduced inverse. Uniform \(C^2\) bounds on the two functions control the differentiated product. The second estimate uses the exact reciprocal difference \(-h/(\rho'\rho)\) and the closeness of both densities and low lines to their central values. Since this is a degree-\(B^2\) ball of radius \(\varepsilon_B\), all fixed smooth variations from its center cost at most \(B^C\varepsilon_B\).

By (AT2), each column of \(Z\) can be computed using \(-2q_{lj,\rho}((L_\rho-E)/W)A_j(\rho)\). The term containing the \(H^1\) difference in the preceding display costs \(O(B^{-1}m^C\|h\|_2)\) after the spectral cutoff. The variation of the scalar low energies in \(q\) costs \(O(B^{-2}m^C\|h\|_\infty)\). The Duhamel bound on a fixed smooth input costs \(O(W^{-1}m^C\|h\|_\infty)\). In the last two terms \(\|h\|_\infty\le C m^C\|h\|_2\) on the chosen subspace. On the new input \((A_j(\rho_0)/\rho_0)h\), freezing the operator at \(\rho_0\) costs \(O(B^C\varepsilon_B\|h\|_2)\) because its \(H^2\) norm is at most polynomial in \(B\) times \(\|h\|_2\). These errors are proportional to the **actual difference** \(h\), even for arbitrarily short chords.

On the frozen new input the error in replacing the functional calculus by its value at \(x_{l_0}\) is at most \(C m^C B/W\) times \(\|h\|_2\) by (AT6) and the spectral theorem. The cardinal factor at that point is \(\mathbf1_{\{l=l_0\}}\); dropping \(\lambda+\mu_j\) in the denominator costs \(O(B^{-2})\). Combining with the two negative signs in (AT2) and the density derivative gives the positive factor \(2B^2/(E+Wx_{l_0})\) of (AT7). Summation only adds powers of \(m\) for fixed \(k\). The final error \(O(B^{-1/2}m^C)\|h\|_2\) is \(o(m^{-1/2})\|h\|_2\).

## 3. The conditional small-ball estimate and net

The projection \(J\) onto the complement of the full central range is fixed for every direction \(c\) in the same center and energy-window test. For each fixed \(c\), imposing \(\mathcal D_c h\perp\operatorname{ran} Z_{\rho_0}\) loses at most \(mk\) dimensions from the \(m^2\) packet directions. On the remaining space \(J\mathcal D_c h=\mathcal D_c h\), whose norm is at least \(c_1 m^{-1/2}\|h\|_2\). The preceding finite-difference error gives the expansion estimate uniformly on all parallel slices. Thus two points in a slice with projected norms at most \(2\gamma_B\) are at distance at most \(C\sqrt m\,\gamma_B\).

For ambient dimension \(d=O(B^4)\) and remaining dimension \(d'\ge m^2-mk\), a set of such slice diameters has relative volume at most
\[
   \frac{\operatorname{vol}(\mathbb B^{d-d'})
               \operatorname{vol}(\mathbb B^{d'})}
        {\operatorname{vol}(\mathbb B^d)}
             \left(\frac{C\sqrt m\,\gamma_B}{\varepsilon_B}\right)^{d'}
     \le \left(C'\sqrt m B^{-4}\right)^{d'} .
\]
Indeed each nonempty slice is contained in a ball of its diameter, the projected ambient set lies in a radius-\(\varepsilon_B\) ball, and successive codimension-one ball ratios cost \(O(\sqrt d)\) each. This is uniform over slice orientations. Fixed \(k\) is essential to the bound \(d'\gtrsim m^2\) eventually.

The estimate \(\|JZ_\rho\|\le B^{C_3}\varepsilon_B\) holds on the whole conditional ball, independently of the packet subspace. Subtract \(JZ_{\rho_0}=0\), apply the Duhamel estimate to fixed low inputs and the uniform low variation estimates to changed inputs, and allow the general block supremum bound \(O(B^2\varepsilon_B)\). A \(B^{-C_3-7}\) net thus turns failure of (AT4) into projected norm at most \(2\gamma_B\) at a net point, with no demand on the conditioning of the central range. The positive log of the net size is \(O_k(m\log B)\), and the negative log in (AT8) is \(\gtrsim_k m^2\log B\). The grid has \(O(B^{1/2})\) centers, so the union is summable over dyadic scales. Every section estimate bounds the original measurable small-singular-value event, and does not require a measurable choice of the auxiliary packet subspaces. The countable cover by simple-prefix neighborhoods and intersection over \(k\) give the probability-one statement independently of all time lists. Conversion to probability normalization multiplies the column maps by fixed nonzero factors, harmless for the later strict exponential comparison.

## 4. From polynomial tests to independent heat translates

The six-letter Gram construction provides one isometry on the full triple space. In each factor the first odd triple has no common zero by point separation. Any odd \(w\) is \(\sum_i f_i(w f_i/\sum_s f_s^2)\) with even coefficients. Taking tensor products and the dense positive heat range identifies the triple space with all of \(L^2\). The second identity of (L62) is required only on \(\mathcal H_2\). Intertwining and the injectivity of smooth heat yield (L63) there, with the full triple space as codomain.

For each \(v_j=\phi_j\otimes h\) the exposing pair is \((f\otimes h)(f\otimes1)\). Its coefficient at that active sum is nonzero by square nonvanishing and the chosen relative scaling. The polynomial with zero constant term used in §4 of L6-T has smooth error exponentially small in its power and atomic supremum cost at most exponential in that power. This uses isolation in the smooth active spectrum at a fixed positive multiplier, without any hidden eigenvalue separation. With the stationary mass tail, each of the fixed \(k\) modes has exponentially small exterior \(L^2\) norm. Consequently \(y'_j\), after projection and taking the partial inner product against \(h\), differs from \(f\phi_j\) by \(O_k(e^{-c_kD})\). A scalar relation between the translates survives this partial inner product with its coefficients multiplied by the nonzero factors \(e^{-s_\alpha\lambda_h}\). Independence of the times prevents all the resulting exponential polynomials from vanishing identically unless the original coefficients were all zero.

For (AT9), set \(H=\sum_j b_j^2\). If a derivative of order \(a\) is \(P_{a,j}/H^{a+1/2}\), the next numerator is
\[
                 P_{a+1,j}=P'_{a,j}H-(a+\tfrac12)P_{a,j}H'.
\]
Differentiation preserves degree in the \(r\) generating exponentials. The degree bound \((2a+1)D\) follows, and each nonzero numerator has at most \(\binom{(2a+1)D+r}{r}-1\) real zeros. A nontrivial component of \(b\) controls the common zeros. Taking \(a=m+1\) for the derivative tests gives \(O_{k,r}((mD)^r)=o(B^{1/4})\) bad points at the chosen dyadic \(B\asymp D^{8(r+1)}\). The \(O(B^{1/4})\) grid centers lost per bad point or endpoint leave a center with the asserted full interval free of exceptions.

On this interval the derivative \(u_j^{(m)}\) is monotone, including the constant case. At an interior point in its central half, choose the side on which it retains its sign and has magnitude at least its value there. If that value is zero the desired bound is automatic. The integral representation of the order-\(m\) finite difference at step \(B^{7/4}/(2m)\) and the bound \(2^m\) on that difference yield precisely \((4m/B^{7/4})^m\). The Taylor segment \(|x|\le2\) in the \(W\)-rescaled variable stays in this half-interval for large \(B\). Dividing by \(m!\ge(m/e)^m\) gives
\[
       (8eW/B^{7/4})^m
            =\exp(-25\log^2 B+O(\log B))\le e^{-20\log^2 B}.
\]
On the cutoff support the normalized direction is well defined. The spectral cancellation in (AT9) is exact after division by \(|b|\) separately at each energy, regardless of how small that scalar is. The polynomials \(P_j\) use the whole degree-\(<m\) cardinal basis. Their coefficient list has norm at least \(1/2\) by evaluation at a Chebyshev node. Thus (AT4) gives a lower bound \(c\varepsilon_B B^{-6}\), whereas (AT10) and the exponential truncation give at most \(C_kB^2(e^{-c_kD}+e^{-20\log^2B})\). The latter is strictly smaller eventually for each fixed \(k,r\). This proves (AT11) at every sufficiently large integer \(D\).

## 5. The remaining two rank transfers

For \(Z=\mathcal E_1\mathcal F_2\) the adjoint of (L62), tested on \(Z\subseteq\mathcal H_2\), gives
\[
 \Pi_Z U^* M_g P_t
          =\Pi_Z M_{f\otimes1}K_t U^*
          =M_{f\otimes1}K_t\Pi_{\mathcal O_1\mathcal F_2}U^* .
\]
The first expression increases the row radius by at most one. This is an identity of projected rows, not an assumption that multiplication preserves the full atomic range. If a nonzero vector of \(\mathcal O_1\mathcal F_2\) is propagated and multiplied as on the right, at least one second-factor coefficient starts as a nonzero odd first-factor heat vector. Its full product with \(f\) cannot be a heat vector at any positive time by [LAH](last_analytic.md), using the lesser of the two times. In particular the mapped vector cannot be zero. A relation among its \(J_D\) heat translates, with different vectors allowed at each translate, can be reduced by canceling the smallest common heat time by smooth injectivity. The earliest vector would be a positive-time heat vector or zero, so its input vanishes. Iteration proves directness and yields \(kJ_D^2\) dimensions in \(\mathscr R_{\mathcal E_1\mathcal F_2}(3D+1)\).

The two projected row spaces at radius \(3D+1\) use the same unprojected span. Since \(\Pi_{\mathcal E_1\mathcal F_2}\Pi_{\mathcal E_1\mathcal O_2}=\Pi_{\mathcal E_1\mathcal F_2}\), projection from the larger parity sector is onto the smaller row space. This gives the required lower bound on the **dimension** of \(\mathscr R_{\mathcal E_1\mathcal O_2}\). It need not contain the smaller row space as a subspace. The second adjoint identity on \(\mathcal E_1\mathcal E_2\subseteq\mathcal H_2\) uses the entire odd second sector. Taking first-factor even eigenfunction coefficients now gives the same injectivity and directness. No projection of an odd product onto only a finite subset of even lines occurs in either transfer.

The total radius cost is \(D+D+(1+D)+(1+D)=4D+2\). Hence the count \(|B_{4D+2}(o)|\ge k\binom{D+r}{r}^3\) holds eventually for each fixed \(k\). Substitution \(D=\lfloor(R-2)/4\rfloor\) gives a limiting lower ratio at least \(k/(4^{3r}(r!)^3)\) for every fixed \(k\). Letting \(k\) be arbitrarily large proves (AT1). Dependence of the onset on \(k\), the list, the center and the comparison is consistent with the limit. No spacing of the time sums or independence of hidden heat motions was assumed.
