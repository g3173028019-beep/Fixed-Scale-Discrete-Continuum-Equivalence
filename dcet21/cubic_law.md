# CL. Large observed values on rare outcomes and arbitrary bounded high compressions

## 1. A moment law independent of the convex hull

Use a fixed closed connected smooth Riemannian manifold with probability volume and the positive-gap protocol of [F](../dcet2/lead_frame.md). Put \(L\) for the nonnegative Laplacian, \(1,f_1,\ldots,f_m\) for an orthonormal real Laplace eigenbasis of the complete nonconstant band through \(\Lambda\). Write \(o=(p,l)\) for an unordered pair of nonconstant observed indices, \(1\le p\le l\le m\). We assume
\[
   \sum_o c_o f_p f_l\in \bigcup_{t>0}\operatorname{ran}(e^{-tL}:L^2\to L^2)
                     \quad\Longrightarrow\quad c_o=0\ \text{for all }o .
                                                                    \tag{CL1}
\]
Adding any finite spectral polynomial to the sum on the left does not affect the assumption. This is a property of the four-letter data by the pair Gram construction. Indeed the norm test for the heat range is the finiteness of the sum of squared energy-projection norms multiplied by \(e^{2t\lambda}\). In particular (CL1) can fail, for example if the observed squares sum to a constant.

Fix a finite nonempty list of positive times \(t_a\). They can be auxiliary times for a prescribed list. For an auxiliary spectral cutoff \(R\) large enough, denote the low nonconstant eigenbasis by \(\phi_i\), \(i\in I\), including all observed modes, with the first \(m\) equal to the \(f_p\). Require that it contain every positive mode below \(R-1\) and have all its eigenvalues bounded by a fixed polynomial in \(R\). A bounded cutoff shift is immaterial. Write \(b_{a,i}=e^{-t_a\lambda_i}\) and \(A_{o,i}=\int f_p f_l \phi_i\).

**Theorem CL.** Given any fixed \(M>0\), for every sufficiently large \(R\) there is one finite probability space \(\Omega\) with strictly positive probabilities \(\nu\), and real variables \(Y_i,\ i\in I\), of polynomial size in \(R\), with the following properties.

1. The variables are centered and orthonormal, and their full third tensor equals that of the corresponding smooth low modes. The observed vector \(Y=(Y_1,\ldots,Y_m)\) is bounded independently of \(R\). For each \(p\) the outcomes \(Y=\pm M e_p\) have probabilities at least an inverse polynomial in \(R\), where \(e_p\) denotes the coordinate vector of \(\mathbb R^m\).
2. There exist reversible stochastic steps \(K_a\) on \(\Omega\) with \(K_aY_i=b_{a,i}Y_i\). Their kernels relative to \(\nu\) have lower bound \(R^{-C}\) on all pairs. Their norms on the orthogonal complement of the unit and all low variables are \(o(1)\). For each \(o=(p,l)\) the residual
\[
          R_o=Y_pY_l-\delta_{pl}-\sum_{i\in I}A_{o,i}Y_i
\]
is annihilated by every \(K_a\).
3. The same space permits the additional variables and simultaneous high compressions in Section 6. In particular the norm of an admissible secondary multiplier is no longer limited by the convex hull of the observed smooth tuple.

No polynomial bound on \(|\Omega|\) or lower bound on every individual probability is claimed as \(R\) varies. A single large fixed \(R\) is used in the final model. The construction may give negative eigenvalues off the low space. Final positive semidefinite steps will be obtained by taking products with adjoints.

## 2. Programming a finite tree of low values

Fix a desired observed value \(a\in\mathbb R^m\) from the list of \(2m\) values in CL. Use \(D_s\) for the diagonal heat on the positive spectral coordinates and \(D_s^{\rm obs}\) for its observed block. Use \(A\) for the matrix with entries \(A_{o,i}\) on all positive modes. We identify its output with a symmetric \(m\)-by-\(m\) matrix. Let \(\mathcal S\) be the set of nonnegative sums of the finitely many \(t_a\), including zero. Each bounded interval contains finitely many sums.

Choose \(T>1\) large, outside \(\mathcal S\), so \(D_T^{\rm obs} a\) is very small. For any prescribed matrices \(B_s\) at \(s\in\mathcal S,\ 0<s<T\), there is a finite vector \(y\) in spectral coordinates with
\[
        y_{\rm obs}=a,\quad A D_s y=B_s,\qquad
        \| (1+L)^P D_T y_{\rm unobs}\|_2<\zeta ,                  \tag{CL2}
\]
where \(P\) is any fixed positive integer and \(\zeta>0\) arbitrary. Here and below a finite vector means one with finite spectral support. Indeed prescribe the observed part first. If the remaining finite vectors mapped to the constraints in (CL2) do not approximate every pair \((B,0)\) arbitrarily well, a continuous functional on the finite constraint space times the Hilbert space separates such a point from the closure of this linear image. Its coefficient list \(c_s\) on the constraints is nonzero. Taking the least \(s_0\) with \(c_{s_0}\ne0\), coordinatewise cancellation gives
\[
  A^*c_{s_0}
     =-\sum_{s>s_0} D_{s-s_0} A^*c_s
                         +D_{T-s_0}(1+L)^P h
\]
off the observed modes, for some \(h\in\ell^2\) up to sign. Every term on the right lies in a positive heat range, contrary to (CL1). The finite-dimensional constraint map is onto by density. Fix a finite right inverse and use it to correct the arbitrarily small errors, spending at most another \(\zeta/2\) if the approximation is sufficiently accurate. This proves (CL2).

For each \(0<s<T\) in this finite set prescribe
\[
             B_s=(D_s^{\rm obs}a)(D_s^{\rm obs}a)^\top
                                    +\rho_s I_m-I_m .           \tag{CL3}
\]
Choose positive small numbers \(\rho_s\) successively in decreasing order of \(s\). Their rates of decrease are specified below. Once the interpolation is done, let \(J\) be a common finite initial coordinate set containing all these vectors and the observed coordinates. For every root \(a\) create one rare state with low labels \(y\) from (CL2), and descendants at each \(0<s<T\), with low labels in \(\mathbb R^J\). All remaining coordinates are zero at every rare state.

For each such \(s\), write \(y_s=D_s y\). The target mean and raw observed second moment at that layer,
\[
                y_s,\qquad I_m+A y_s
                =(y_s)_{\rm obs}(y_s)_{\rm obs}^\top+\rho_s I_m ,
\]
are interior in the convex hull of the vectors \((w,w_{\rm obs}w_{\rm obs}^\top)\) with \(|w-y_s|\le C_m\sqrt{\rho_s}\). This assertion is uniform for the observed-coordinate part after translation by its bounded mean. For example use the product of a uniform law on a ball of observed deviations having covariance \(\rho_s I_m\) and a small independent unobserved ball. Any nonconstant affine supporting functional in these features would be a degree-two polynomial constant on an open set, impossible. The unobserved coordinates enter only as means. Thus the containment persists under small perturbations of the mean and second moment, with a tolerance independent of \(|J|\). One can take the product of the observed moment body and a ball of unobserved means, reducing the latter to finite sets after \(J\) is known.

More explicitly, if \(w\) is a state at an earlier layer \(u\) and \(u+t_a=s<T\), we need the target
\[
                  D_{t_a}w,\qquad I_m+A D_{t_a} w .
\]
The change from the central target is at most \(C(1+\|A\|)\sqrt{\rho_u}\), with change zero at the root. The observed central means are known before interpolation and the map \(A\) is bounded independent of \(J\). Thus after choosing \(\rho_s\) for all later layers, take \(\rho_u\) small enough for strict containment at all successors simultaneously. There is also a final target condition. Whenever \(u+t_a>T\), require
\[
               \|(1+L)^P D_{t_a}w\|_2\le\eta .                   \tag{CL4}
\]
Here \(\eta>0\) can be fixed in advance, \(P\) large as in Section 3. This holds for all centers by choosing \(T\) large then \(\zeta\) small, and for their perturbations by the fixed bound on \((1+L)^P D_{t_a}\). At the root there is no perturbation. All these choices are independent of \(R\).

For each layer use finitely many outcomes within the stated balls whose moment convex hull contains the required targets with strict margin. This follows by compactness in finite dimension, or by taking finite convex decompositions of nearby points on both sides of each coordinate axis around each target. The choice may proceed from first to last layer since every possible preceding point in its ball already meets the strict conditions. We have obtained finitely many states, finite vectors of labels, and positive interior tolerances. They can depend on \(M\) and the times but are fixed as \(R\to\infty\).



## 3. The core and its moment correction

Use the core variables of [FE, Section 7](../equivalence_20261227b/five_max.md). Take a finite positive cubature reproducing the products through degree six of the low and any polynomially many primary modes of polynomial energy. Use an independent common symmetric sign \(Z\) and independent symmetric variables \(V_i\) with \(V_i^2\) of probabilities \(1/3,1/2,1/6\) at \(0,1,3\), respectively. Thus each variable has five possible values, variance one and fourth moment two. For a sufficiently small fixed \(\epsilon>0\) put
\[
 c=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},\quad
 \sigma=\frac{\epsilon\sqrt{1-c}}{\sqrt{1+\epsilon^2}},\quad
 H_Z=\frac{1+\epsilon\sqrt c Z}{\sqrt{1+\epsilon^2}},\qquad
 Y_i=H_Z\phi_i(y)+\sigma V_i .
\]
Here \(y\) is the cubature variable. We have \(\mathbb E H_Z^2=1-\sigma^2\) and \(\mathbb E H_Z^3=1\). The \(Y_i\) have identity covariance and the full smooth third moments. By uniform heat summability and strict positive kernel minima on this finite list, the functions
\[
                   K_a^0(v,w)=1+\sum_i b_{a,i}Y_i(v)Y_i(w)      \tag{CL5}
\]
on two core outcomes have a strictly positive common lower bound independent of large \(R\), by first choosing \(\epsilon\) small and then \(R\) large. In this assertion only low, not primary, indices occur. The variables have polynomial suprema by the compact spectral bounds, with the observed ones uniformly bounded. Fix \(P\) in (CL2) so that \(\sum_i(1+\lambda_i)^{-2P}(2\|\phi_i\|_\infty)^2<\infty\). Choose \(\eta\) in (CL4) so small that any vector of such weighted norm at most \(\eta\) gives \(1+\sum_i y'_i Y_i\ge3/4\) on the core. This choice is independent of the low and primary cutoffs.

Give the rare outcomes of Section 2 masses varying by layer. Enumerate the finitely many layer times \(0=s_0<\cdots<s_d<T\), and give each rare state on layer \(s_j\) mass
\[
                            R^{-(d+1-j)B}
\]
for a sufficiently large constant \(B\). In particular every row targeting a later layer has source mass at most \(R^{-B}\) times each destination mass. Correct the core masses by a common density \(1+\Delta\) with
\[
                   \|\Delta\|_\infty\le C R^{C-B}
\]
to restore the constant, linear, quadratic and cubic moments exactly in the combined law \(\nu\).

Here is the uniform conditioning detail for this step. The five-point choice above is important for keeping the polynomial degrees distinct. On each \(V_i\) use orthonormal polynomials through degree three. Products of these of total degree at most three are orthonormal. Testing the monomials of \(Y\) against these products gives a triangular square matrix ordered by total degree. Its diagonal at each multi-index is a nonzero number bounded below in absolute value in terms only of the alphabet and \(\epsilon\), and all off-diagonal entries at equal degree vanish. Its entries and size are polynomial in \(R\), and its inverse has polynomial norm by the four degree blocks. Each product has bounded sup norm. Taking \(\Delta\) a linear combination of these products cancels exactly the moments of the rare outcomes with the stated bound. In particular the total probability is one and every core weight remains positive. From now on use the corrected weights. All estimates of form \(O(R^{C-B})\) below have constants and powers \(C\) independent of \(B\).

## 4. Required zero directions on the core

All auxiliaries in this section are supported on the core and zero on the rare states. Write \(Z_0\) for the span of \(1,Y_i\) on the entire probability space. We construct functions \(h_{pi}\), one per unordered pair of low indices with at least one observed member. Require
\[
   h_{pi}\perp Z_0,\qquad
         \mathbb E_\nu Y_q Y_l h_{pi}=\mathbf1_{\{p,i\}=\{q,l\}},
                                                                   \tag{CL6}
\]
with unordered pairs counted with their multiplicity in the index, so a diagonal pair is allowed. Before the core perturbation use \(h_{pi}=\sigma^{-2}(V_pV_i-\delta_{pi})\). The indicated products of \(V\)'s form an orthonormal system perpendicular to the low variables by independence, parity and the fourth moment. Their tests against low products give (CL6) before perturbation. Dividing each such \(h\) by \(1+\Delta\) on the core gives (CL6) exactly. Their Gram operator differs from \(\sigma^{-4}I\) in norm by \(O(R^{C-B})\).

If primary slots \(k\) are desired at one distinguished spatial cell, use the vectors \(C_k^0\) in FE Section 7.1 on the core. We spell out the requirements on their assigned real numbers \(R_{pi,k}\). Write \(A^p_{ik}=\int f_p\phi_i\phi_k\) and assume the operator with rows indexed by the unordered pairs \(\{p,i\}\) and columns by \(k\), with entries
\[
                    \sigma^{-3}(R_{pi,k}-A^p_{ik}),
\]
has norm at most \(1/\sqrt2\). The values are consistent on repeated indices. The [FE prescription](../equivalence_20261227b/five_max.md) has this property for large \(R\) by its small mask slope at the first cut and the smooth pair tails. Set
\[
 C_k^0=H_Z\phi_k(y)+\sigma \sum_{p,i}
             \sigma^{-3}(R_{pi,k}-A^p_{ik})(V_pV_i-\delta_{pi})
                  +\sigma\big((I-G)^{1/2}\omega\big)_k ,
\]
using independent symmetric signs \(\omega\). The sum counts the pairs once, and \(G\) is the Gram matrix of the indicated columns of scaled residuals. Before perturbation these variables are centered, orthonormal, perpendicular to all low variables and have \(\mathbb E Y_pY_i C_k^0=R_{pi,k}\). This uses the same three moment calculations as FE, which depend on the fourth moment but not any more specific choice of auxiliary alphabet. Take initial \(C_k=C_k^0/(1+\Delta)\) on the core. This keeps all the linear and cross moments. Their Gram differs from \(I\) by \(O(R^{C-B})\). The independent sign term is orthogonal to the others even after division, since \(\Delta\) has no dependence on these signs. Adjust its coefficient matrix to give exact identity Gram. Explicitly, with \(H\) the Gram of the nonsign part after division and \(r=\mathbb E_{\rm old}(1+\Delta)^{-1}\), use \(r^{-1/2}(I-H)^{1/2}\omega/(1+\Delta)\) as the sign term. Since \(I-H\ge(\sigma^2/3)I\) for large \(R\), the independent sign variance retains a uniform lower bound. The resulting primary variables \(C_k\) are polynomially bounded and
\[
                          \mathbb E_\nu Y_pY_i C_k=R_{pi,k}.
\]
The matrices \(\mathbb E_\nu Y_p C C^\top\) are automatically uniformly bounded in operator norm by \(\|Y_p\|_\infty\). We need not prescribe those matrices.

Let \(\mathcal B\) be the column list
\[
                  1,\quad Y_i,\quad R_o,\quad h_{pi},\quad C_k .
\]
Its core Gram matrix has inverse bounded by a polynomial in \(R\). Here \(R_o\) is the residual of CL, defined on all states. Before perturbation the first two lists are orthonormal. The remaining lists are orthogonal to the first two. The independent sign term controls the norm of any combination of \(C_k\) coefficients, including after small perturbation. To see that \(R_o\) contributes independent directions even modulo the \(h_{pi}\), inspect its component
\[
             \sigma H_Z(\phi_p(y)V_l+\phi_l(y)V_p).
\]
This is the component linear in the \(V\)'s with centered nonconstant cubature factor. These components for distinct observed pairs are mutually orthogonal and have norm bounded below by a fixed positive constant, since the low variables contain no such products and orthogonality of the observed \(\phi_p\)'s is exact on the cubature. Finally \(h_{pi}\) have the explicit Gram above. These successive estimates prove a polynomial inverse bound for the original Gram, hence for the corrected core Gram by the small perturbation. All parameters entering these bounds are chosen before \(B\) except the harmless changes of size \(O(R^{C-B})\). This also establishes the assertion when no primary slots are used.



## 5. Exact reversible transitions

Seek a common family \(K_a\) of real kernels symmetric relative to \(\nu\) fixing \(1\), acting by \(b_{a,i}\) on \(Y_i\), and killing \(R_o,h_{pi},C_k\). The target \(K_a\mathcal B=\mathcal B D\) has \(D=\operatorname{diag}(1,(b_{a,i})_i,0,\ldots,0)\) for this step. The Gram matrix of \(\mathcal B\) over the whole law commutes with \(D\) by its moment construction. We first construct the rare rows. It is convenient to give every ordered pair an initial symmetric density \(R^{-B}\) relative to \(\nu\), and then add the following nonnegative contributions.

Process the rare rows in increasing order of their layer time. In a rare row, the sum of transition probabilities already received by reversal from preceding layers is \(O(R^{-B})\), since their stationary masses are so much smaller. The target on \(1,Y_i,R_o\) means exact unit sum, exact mean \(D_{t_a}w\) and exact observed second moments \(I_m+A D_{t_a}w\), for a state of label \(w\). When the target layer is below \(T\), allocate the unassigned probability to that later layer, using strict interior and the small earlier incoming mass. All labels of rare states live on \(J\), and the background distribution has low mean zero and correct second moments. There are no constraints at indices outside \(J\) or on the \(h_{pi},C_k\), since the latter vanish on all rare states and their background means are zero. Assign every reverse entry by detailed balance.

For a rare row past the last usable layer, use instead a density on the core. Before the perturbations a suitable density is
\[
                           1+\sum_i (D_{t_a} w)_i Y_i
\]
by the original core moment identities and the definition of \(R_o\). Its lower bound is \(3/4\) by (CL4). With the corrected core masses, incoming reversals and the background density, all errors in the finite list of targets have size \(O(R^{C-B})\). Add a linear combination from the core list \(\mathcal B\) using the inverse Gram bound from Section 4. The density change is \(O(R^{C-B})\) in sup norm, hence the assignment is positive. Again use the same density on the reverse edges. This finishes the rare rows and all entries touching them.

On the core-core block start with (CL5), retaining the background as well. Write the residual there as a list \(Z\) of column functions on the core, to be added to the current action on \(\mathcal B\). The entries of \(Z\) have size \(O(R^{C-B})\) by the moment perturbations and the rare-to-core assignments with bounded densities. If \(F\) denotes the restriction of \(\mathcal B\) to the core as a map from the finite coefficient space, using core \(\nu\)-inner products, then \(F^* Z\) is symmetric. This is the global compatibility \(\mathcal B^*\mathcal B D=D\mathcal B^*\mathcal B\) after subtracting symmetric entries and using the exact rare rows. With \(G=F^*F\), add the core-core operator
\[
                ZG^{-1}F^*+FG^{-1} Z^*
                      -FG^{-1}(F^* Z)G^{-1}F^* .                \tag{CL7}
\]
It is symmetric and gives exactly \(Z\) on the columns. All density entries of this correction are \(O(R^{C-B})\) by the polynomial bounds. The strict margin of (CL5) thus persists.

On the whole law the difference from the rank-\((1+|I|)\) kernel (CL5), now using also the rare labels, has norm \(o(1)\). Indeed on core pairs this was just shown. In symmetric counting coordinates the entries from rare-to-rare transitions on different layers are \(O(R^{-B/2})\) by the mass ratios, and the other such entries come solely from the small background. The rare-core part has Hilbert–Schmidt norm \(O(R^{C-B/2})\) from its bounded densities, and the comparison kernel itself has the same type of bound on all pairs touching rare states. Taking \(B\) larger than the finitely many polynomial costs proves the norm claim. Off constraints all positive-density margins are at least \(R^{-B}\), or a fixed positive constant. This proves parts 1 and 2 of CL.

## 6. Secondary slots of any bounded operator norm

Add to the conditional spaces independent symmetric sign vectors, with the same number at all addresses and padded to the required slot bound. Use the \(K_a\) kernels just constructed independent of these extra signs, annihilating their centered part. On a secondary cell let \(D_p\) be any real symmetric tuple of slot matrices of a fixed uniform norm \(C_D\). They need not commute. Require cross vectors \(d_{pi}\) for the pairs with observed member. Suppose the matrix of these vectors has operator norm \(\le\varepsilon_0\) for a sufficiently small constant independent of \(R\). Define
\[
                  F_c=\sum_{p,i} d_{pi} h_{pi},\qquad
          G_c=\mathbb E_\nu F_c F_c^\top,\qquad
          H_p=D_p-\mathbb E_\nu Y_p F_c F_c^\top .
\]
The sum uses unordered pairs. We have \(\|G_c\|\le1/4\) by the Gram estimate and a small fixed \(\varepsilon_0\). Since \(F_c\) is supported on the core, \(\|H_p\|\le C_D+C_{\rm obs}/4\) with \(C_{\rm obs}\) the bound for core observed labels only. This is independent of the chosen large value \(M\). Select \(M>2m(C_D+C_{\rm obs}+1)\) at the start. Then
\[
        E_{p,\pm}=\frac{I-G_c}{2m}\ \pm\ \frac{H_p}{2M}
\]
are positive semidefinite. They sum to \(I-G_c\) and give signed differences \(M(E_{p,+}-E_{p,-})=H_p\). For each of the \(2m\) chosen rare roots of labels \(\pm M e_p\), use its normalized indicator \(w_{p,\pm}\) of mean one. With independent sign vectors \(\omega_{p,\pm}\) take
\[
                C_{\rm sec}=F_c+
                     \sum_{p,\pm}\sqrt{w_{p,\pm}}\,E_{p,\pm}^{1/2}
                                                     \omega_{p,\pm} .
\]
They have zero means, identity covariance, are orthogonal to the low variables and are annihilated by every \(K_a\). Their cross moments with \(Y_pY_i\) are \(d_{pi}\), and \(\mathbb E_\nu Y_p C_{\rm sec} C_{\rm sec}^{\top}=D_p\). With a polynomial bound on the number of slots these variables have polynomial suprema because the rare masses are inverse polynomial. This proves part 3. \(\square\)

## 7. A sufficient signed-slot criterion through five

Use a primary and secondary decomposition of high inputs as in [FE §§2–3](../equivalence_20261227b/five_max.md). Here are the exact changes. Select the primary set with low boundary angles as there, and write \(U_0,V_0\) for the cosine and sine masks, \(V_0\) uniformly invertible. Choose the angle \(\theta_0>0\) and mean motion for the root stationary mass \(\pi_0\) so the Section 4 requirement on \(R_{pi,k}\) holds by FE4. This is possible also for the new bounded five-value noise of Section 3, since \(\sigma\) can be chosen before the root mass. First fix the low noise and large observed bound \(M\) as follows.

Let \(A_H^p\) be the true compressed high multiplier and \(D_{\rm pr}^p=\mathbb E_\nu Y_p CC^\top\) at the root using the primary slots of Section 4. Because all primary slots vanish on rare states, \(\|D_{\rm pr}^p\|\le C_{\rm obs}\), independent of \(M\). Therefore the new secondary target
\[
                  B^p=V_0^{-1}(A_H^p-U_0 D_{\rm pr}^p U_0)V_0^{-1}
                                                                    \tag{CL8}
\]
has an a priori fixed norm bound independent of \(M\). One may take \(M\) in terms of any required fixed multiple of this bound. The mask angle and \(\pi_0\) may be chosen using only \(\epsilon\), the actual smooth low labels, the spatial dimension and the strictest time cutoff. No circular requirement on \(M\) results.

Suppose a high isometry \(Q\) and real symmetric high motions \(S_a\) with \(\|S_a\|\le e^{-cR}\), common bounded displacements on the cells along edges of the positive mean motion, disjoint secondary and primary cells, and polynomial slot counts give
\[
                S_a Q=Q e^{-t_a L}|_H,\qquad
                Q^* (\bigoplus_x D_{p,x}) Q=B^p ,
\]
with uniformly bounded symmetric tuples. The primary sector uses diagonal heat on the root. Require that \((Qz_{pi})_x/\sqrt{\pi_x}\), with \(z_{pi}\) of FE7, form a matrix of norm at most \(\varepsilon_0\) over the low pairs, uniformly in cells. This follows, for instance, from the rapid estimate FE14. In the low kernel take \(B_{\rm cell}\otimes K_a\) on all conditional functions, with \(B_{\rm cell}\) the FE mean motion. Add the high action in normalized primary and secondary coefficients as in FE Section 8. There is no overlap between these two actions, since the conditional \(K_a\) kill every added slot. All base entries between allowed cells have conditional density at least \(R^{-B}\). After division by the positive symmetric mean entries of allowed cell pairs, the added density is bounded by \(e^{-cR}\) times a polynomial, giving positivity. Row sums, reversibility and the complete cutoffs follow from exact unit action and the bounds on the complementary spectra. The low action on the centered conditional directions outside the specified low labels is \(o(1)\). Nonconstant low modes outside the observed band are individually strictly below each relevant cutoff. All norms here refer to the actual cutoff at the chosen \(R\).

The low-low and low-high equations are unchanged by (CL6) and the assigned root moments. The high-high compression uses (CL8) exactly. For the observed pair, \(R_o\) is the residual after removing the unit and low coefficients, and is killed by \(K_a\). The actual primary and secondary coefficients of the product agree with the transported smooth high coefficients by FE7. Thus subtracting those coefficients leaves a discrepancy killed also by every added high action. This gives the Gram identities through five even if the hidden steps fail to commute. To require positive semidefinite steps at the specified times, prepare the construction at half-generators and use a product followed by its adjoint for each listed step. The complementary norm of the product stays strictly below the corresponding cutoff. The common finite-outcome placement preserves fixed positive spacing in the given dimension.

In comparison with FE, the construction trades (CL1) for the freedom to use any uniformly bounded simultaneous tuple on secondary slots, with no operator convex-hull condition. This is useful for putting independent matrix elements of a high compression on different systems of paths, as in the next result.



## 8. Three coordinates for a split spectrum with several observed functions

Let \(\mathcal P=\bigoplus_\lambda Z_\lambda\) be the reached pair space, \(Z_\lambda=\operatorname{span}\{\Pi_\lambda(uv):u,v\in V\}\). Write \(Q_\lambda\) for projection to \(Z_\lambda\) and set
\[
 d_\mu(R)^2=\sum_{p=1}^m
   \left\|Q_\mu M_{f_p}\sum_{1+\lambda<R} Q_\lambda\right\|_{\rm HS}^2 .
\]
The data \(d_\mu\) and the independence test (CL1) are intrinsic on the five-observation record.

**Theorem CLS.** For any smooth four-manifold suppose (CL1) and, along some unbounded sequence of \(R\), for fixed finite constants \(C,A\),
\[
    \#\{\mu:R\le1+\mu\le T,\ d_\mu(R)>e^{-T}\}
                          \le C R^A(1+T)\qquad(T\ge1).             \tag{CL9}
\]
Then at rational time rank two the comparison through five exists in three coordinates, and at rank \(r\ge2\) in \(r+1\) coordinates. It uses bounded observed functions of finite image, one stationary law, reversible positive semidefinite steps, the entire cutoffs, and bounded jumps on the full lattice at any given positive spacing with a positive floor on all permitted entries and all nearest-neighbor transitions.

There is no requirement on the norm of a cross block between the two spectral lists of [SP](../equivalence_20261227b/focus_rank_upper_split.md). The scalar theorem SP already holds without (CL1). Here any number of observed multipliers is allowed.

**Proof.** Work on the low spectral subspace and the active high part of \(\mathcal P\), using precisely the convention in SP Section 3, including its treatment of inactive low directions. Use fixed positive half-generators for the given list. Put \(q=m|I|\). In the two lists \(\mathcal I_1,\mathcal I_2\) of SP, order by increasing energy on the first and alternate energy and decreasing amplitude on the second. At each energy the dimension of \(Z_\mu\) is at most \(1+m+m(m+1)/2\). Thus the scalar enumeration bounds remain true after a fixed multiplier. The proof of SP2–SP3 gives a polynomial \(P_R\ge q+1\) such that
\[
 \begin{array}{ll}
   \lambda_j\ge c(R+j/P_R)&(j\text{ on the first list}),\\
   \lambda_j\ge c(R+\sqrt j),\
         \|\mathbf1_{\{j>D\}}z|_{\mathcal I_2}\|
                \le C_N R^{-N}e^{-c D/P_R}
                           &(j\text{ on the second list}),
 \end{array}
\]
for every prescribed vector \(z=z_{pi}\) of FE7, uniformly over \(p,i\), with \(\|z\|\le C_N R^{-N}\) on both lists. On the second list the tail bound is used on the whole vector, independently of \(j\). These estimates use (CL9) by separating \(d_\mu>e^{-(1+\mu)}\) from its complement and use rapid decay on nonadjacent energy blocks. They are unaffected by the new \(D_{\rm pr}^p\), since the \(R_{pi,k}\) are unchanged.

Use the two path profiles of SP Section 3 and the simultaneous product paths of [FMU](../equivalence_20261227b/five_mixed_upper.md) on each such list. There are \(r\) path directions on each input. Choose the interior profile prefactors so each terminal diagonal contraction \(F\) satisfies \(F\ge I/2\). This needs no smallness in the operator target. The prescribed vectors tested at each terminal will be \(Fz\) restricted to that list. By the bounds just established and the local adjacent elimination, all choices of terminal isometries below have the rapid localization FE14. For clarity, the first-list interior paths decay at least as \(e^{-c v/P_R}\) at maximum depth \(v\). Their leading seed term after elimination is confined to row \(u\le C q+v\), since the original seeds are in the first \(C q\) rows. The remaining error is \(O(e^{-c(R+j/P_R)})\) on column \(j\), which covers \(u\) by the prefix and path-length bounds \(u\le C(j+q)\). For the second list the same prefix and length bounds and the tail of \(z\) give \(O_N(R^{-N}e^{-c\max(u,v)/P_R})\) directly. For the first-list errors, summing by row Cauchy–Schwarz against \(\|z\|\) gives the same bound. These are exactly the estimates needed to place the rows in \(r+1\) dimensions by grouping the coordinates \((u,\mathbf v)\) into cubes of side a sufficiently large fixed multiple of \(P_R\), as in SP Section 4. At most polynomially many slots occur in any cell.

Let \(T^p=F^{-1}B^p F^{-1}\) using (CL8). The operator norms are bounded by a fixed constant \(L_0>0\) chosen independently of \(M\). We give an elementary shared-row realization in the two lists. For each \(p\) use two orthogonal summands, one for the two diagonal blocks and one for the cross block, each with input amplitude \(1/\sqrt{2m}\). For the diagonal blocks \(T^p_{aa}\) take the two effects
\[
                  \tfrac12(I\pm T^p_{aa}/L_0)
\]
on the \(a\)-th list. The square roots define an isometry. Within each effect choose coordinates adapted first to the images of the \(q\) prescribed vectors \(Fz\), then to the successive basis vectors. Use local values \(\pm 2m L_0\) only for letter \(p\). The two lists occupy separate slots. For the cross block take isometries \(O_1,O_2\) into common rows with \(O_1^* O_2=T^p_{12}/L_0\). These exist by factoring the positive block matrix with identities on the diagonal and the indicated contraction off diagonal. Choose common row coordinates adapted to both seed lists followed by the two basis lists in alternating order, omitting absent entries. On a matching pair of rows place a symmetric two-by-two matrix with off-diagonal value \(2m L_0\) for letter \(p\) only. This gives the cross block exactly by compression, with zero diagonal contributions. Rows missing on one side can be padded. All other letters on each summand and all nonterminal coefficients vanish. In particular on each list separately the weighted direct sum over all \(p\) and choices is one isometry. The two lists use distinct paths, meeting only in the conditional compression.

The successive-span choices give a uniform prefix bound \(u\le C(j+q)\) on column \(j\) and \(u\le Cq\) on the seeds, with common row numbering when paired and fixed interleaving of the finitely many summands. Choose the path-length constants using these bounds before choosing \(F\). This is legitimate since the bounds are independent of matrix values. Choose \(M\) for \(C_D=2mL_0\). The symmetric bounded cell tuples now meet the hypotheses of CL Section 7. The product path norms are exponentially small in \(R\), the scalar mean and the low variables give the full cutoffs, and the adjoint products preserve all positive-gap words. This proves CLS. \(\square\)

The theorem is a sufficient condition. In particular on a band containing a pair with order \(E^2\) distinct weights above \(e^{-C\log^2 E}\) through energy \(E\), hypothesis (CL9) fails. Thus it does not decide the 17-mode problem of [U4+](../dcet2/upper_four.md).
