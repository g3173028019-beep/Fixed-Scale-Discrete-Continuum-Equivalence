# CD. A multichannel obstruction to central recoding

## 1. Local frames, with arbitrary coefficients

A site in [CF](critical_frames.md) can carry a fixed number of directions of large and unrelated central degrees. A bound on the rational cost of the transitions between these **frames** can look much weaker than a bound on each separate row ratio. In particular neighboring vectors may have no short rational dependence in pairs. This chapter rules out the frame version at the critical volume exponent. Only a single scalar invariant of the transition matrix, its determinant degree, enters the result.

Use \(\Gamma_d\), \(m=3d+1\), and the twist of the heat rows in [KF](../dimensions_20261227/kernel_freedom.md). In particular the central monomials \(X^c\) at \(c\in\mathbb Z^d\) multiply as a commutative Laurent algebra. Write \(K=\mathbb F(X_1,\ldots,X_d)\) for their rational function field. With \(h=(b,v)\) put \(A_h=U^b T_v\) in the notation of KF. A homogeneous row of horizontal degree \(h\) has the form
\[
                              A_h a,\qquad a\in K^s,
\]
where coefficients are on the **right** of \(A_h\). Here \(s\) is any finite number of components, with no bound required on it. We take the direct sum over \(h\in\mathbb Z^{1+d}\). Scalar linear combinations are over \(\mathbb F\). The formal left letters are the heat letters \(L_\nu=T_\nu U\), up to individual nonzero scalar factors. Thus
\[
       L_\nu(A_h a)=c(h,\nu)\, A_{h+(1,\nu)}
                                         X^{(b+1)\nu}a
                          \quad(c(h,\nu)\ne0).                     \tag{CD1}
\]
One may clear all central denominators in a finite test by one common right multiplier. All assertions below concern this same formal setting, with arbitrary scalar coefficients. Finite scalar Laurent systems may be split by the full horizontal labels before applying the result if the numbers of resulting packets per site are bounded.

Suppose such rows, nonzero and assigned to sites of bounded unit-ball occupancy in \(\mathbb R^m\), satisfy (CF1) with an expansion at each site and for each letter. For homogeneous rows keep only the terms in the matching destination degree. Write \(u_y=A_{h_y} a_y\). At each \(y\) pick \(1\le k_y\le k_*\) rows of **the same horizontal degree** as \(u_y\) in a fixed radius \(D_*\) about \(y\), forming a frame of linearly independent coefficient vectors over \(K\). The rows may include \(u_y\). More generally one may pick independent scalar combinations of rows of that degree in this ball. Denote by \(C_y\) the \(k_y\)-row matrix of coefficient vectors. Let \(V_y\) be its \(K\)-row space in \(K^s\).

For each incidence \(y\to z\) of a letter \(\nu\), either \(V_y\ne V_z\), or there is a unique invertible matrix \(T_{zy}\) over \(K\) with
\[
                         X^{(b_y+1)\nu} C_y=T_{zy} C_z.            \tag{CD2}
\]
Here \(X\) is a central variable and the scalar in (CD1) is suppressed. For a normalized \(\ell\) as in CF, let \(d_\ell\) be the greatest \(\ell\)-degree on Laurent polynomials and the numerator degree minus the denominator degree on rational functions. This is additive on products by the leading-face product rule. Define
\[
      b_{zy}=
      \begin{cases}
        \infty & V_y\ne V_z,\\
        \sqrt{|d_\ell(\det T_{zy})|/k_y} & V_y=V_z .
      \end{cases}
\]

**Theorem CD.** For every \(R\) sufficiently large in any radius-\(R\) physical ball \(B\) about a nonzero row with the indicated equations on its interior, there are at least \(cR^{m-1}\) directed incidences in \(B\) for which \(b_{zy}\ge cR\). In particular
\[
             \sum_{y\to z\ {\rm inside}\ B}
                       \min(R,b_{zy})\ \ge\ c'R^m\log R .          \tag{CD3}
\]
All constants are uniform in the choice of frames, field, coefficients, number of components, and normalized \(\ell\), with \(k_*,D_*\) and the geometric bounds fixed. For the four-torus, \(m=13\).

Thus with a common \(k\)-dimensional row space, a macroscopic jump of determinant degree of order \(R^2\) must occur on at least surface order many edges. In particular local rational entries of the adjusted transition matrices of uniformly bounded degree are impossible. Indeed if each entry has Laurent numerator and denominator exponents bounded in modulus by \(l\), clearing all \(k^2\) denominators shows \(|d_\ell(\det T_{zy})|\le C_{d,k}l\). Conversely this bound on a determinant degree does not require a bound on the individual entries. Inhomogeneous row spaces are allowed in the theorem, with the indicated alternative of changing the row space.

## 2. Mark assignments and scalarization

For each \(1\le k\le k_*\) choose a single \(K\)-linear functional \(\lambda_k\) on the exterior power \(\bigwedge^k K^s\) nonzero on every frame wedge being tested. A finite test has only finitely many such nonzero wedges, so existence follows by avoiding finitely many hyperplanes over the infinite field. Use
\[
               w_y=k_y^{-1} d_\ell(\lambda_{k_y}(\bigwedge C_y)),
        \qquad g_y=(b_y,\ell(v_y),w_y).
\]
Here \(\bigwedge C_y\) is the wedge of the listed rows in order. At incidences with \(V_y=V_z\), applying (CD2) gives
\[
             w_z-w_y-(b_y+1)\ell(\nu)
                    =-k_y^{-1}d_\ell(\det T_{zy}).
\]
The central error \(E(y,z)\) of CF therefore satisfies \(E(y,z)\le1+b_{zy}^2\) everywhere, including in the extended sense at changing row spaces. It remains to prove the cover in CF for these marks. Counting determinants by their total number of terms would not be uniform.

## 3. A bounded number of central anchors over a physical ball

Fix a physical radius \(r\ge1\), and a ball deep enough that the equations are valid on a fixed \(O(r+D_*)\) enlargement. As in CF the horizontal degrees in this ball lie in a bounded number of boxes of side \(O(r)\). For a direct proof take a maximal list of horizontally \(C_0 r\)-separated degrees with \(C_0\) large. Each corresponding row has \(\gtrsim r^m\) independent forward translates of length \(\le r\), by clearing denominators and taking a leading term in a nonzero component. The lists for different rows have disjoint horizontal support. Packing proves the assertion.

Fix one box and a horizontal reference \(h_0=(b_0,v_0)\) in it. Recenter each coefficient by
\[
                           a'_y=X^{-b_0(v_y-v_0)}a_y .
\]
Include all the rows used by the selected frames as well. Up to scalars \(A_{h_0}a'_y\) comes from \(u_y\) by the inverse of the monomial with group coordinates \((b_y-b_0,v_y-v_0,0)\). This follows by the group law, since the central contribution on multiplying that monomial on the left of \(A_{h_0}\) is \(b_0(v_y-v_0)\). This is a bounded amount of group movement even for unbounded \(b_0\), namely \(O_d(r)\).

Let \(W\) be the scalar span of the recentered coefficient vectors. For every \(t\ge r\), let \(\mathcal A_t\) denote the original monomial span in a Carnot radius \(t\). One has
\[
                   \dim_{\mathbb F}\mathcal A_t (A_{h_0} W)
                                              \le C(1+t)^m        \tag{CD4}
\]
as long as the equations are available on the required \(O(t+D_*)\) enlargement. Indeed multiply by one common left heat monomial of time \(O(t)\). The products with the recentering operations are positive words up to scalars by [TA, (A1)](../equivalence_20261227b/focus_torus_algebra.md). The heat monomial is invertible formally, so (CD4) follows by packing. For a central box of radius \(l\ge r^2\) let
\[
          B_l=\operatorname{span}_{\mathbb F}
                  \{X^c:\|c\|_\infty\le l\}.
\]
Distinct left translates of \(A_{h_0}B_l W\) by horizontal monomials in a box of side \(\lfloor\sqrt l\rfloor\) have disjoint horizontal degrees. All those vectors are in \(\mathcal A_{C_d\sqrt l}(A_{h_0}W)\), since conjugating by \(A_{h_0}\) on the central algebra only rescales monomials. Taking dimensions in (CD4) yields
\[
                        \dim_{\mathbb F} B_l W \le C' l^d.         \tag{CD5}
\]
It suffices in all that follows to have this for \(r^2\le l\le C_{**}r^2\), for a fixed sufficiently large constant.

We give the precise algebraic consequence of (CD5), a commutative specialization of [FC](../equivalence_20261227b/focus_torus_lower_coordinates.md). There are boundedly many \(b_1,\ldots,b_M\in K^s\) such that
\[
                              W\subset \sum_{j=1}^M B_{C r^2} b_j.
                                                                    \tag{CD6}
\]
For clarity, (CD5) suffices with boundedly many scales. Put \(l_0=\lceil r^2\rceil\). For every \(l\ge l_0\), a nonzero \(u\in B_l W\) is detected by a map from \(B_l W\) into \(B_{C_2 l}\) respecting all multiplications by monomials in \(B_l\) on \(W\). To construct the map, let \(T=C_2 l\) with a fixed large integer \(C_2\). The span of \(X^{-c}W\) over the shell \(T-2l\le\|c\|_\infty\le T+2l\) has dimension at most \(C_3 C_2^{d-1} l^d\), by covering the shell by boxes of side \(l\) and using (CD5) at \(l\). The elements \(X^{-c}u\) in the half-sized box are independent, numbering \(\gtrsim T^d\). Choose a scalar linear functional \(\phi\) killing the shell but nonzero on one of these elements. Then \(v\mapsto\sum_{\|c\|_\infty\le T}\phi(X^{-c}v)X^c\) works, since any term crossing the truncation boundary originates in the shell. Extend \(\phi\) to the finite ambient space needed here.

Now let \(k(T)\) be the \(K\)-dimension of the span of restrictions to \(W\) of maps from \(B_{l_0} W\) into \(B_T\) respecting these multiplications on \(W\). If \(k(T)\) such restrictions are independent, there are \(k(T)\) inputs in \(W\) with invertible evaluation matrix over \(K\). Their translates by \(B_{l_0}\) are therefore independent over \(\mathbb F\), giving \(k(T)\le M\) by (CD5). At a scale \(T\) among \(l_0,D l_0,\ldots,D^M l_0\), \(k(T)=k(DT)\). The constant \(D\) is fixed below. For a basis at \(T\) with values row \(\Phi(v)\) and invertible evaluation matrix \(B=(\Phi(u_i))_i\), every eligible map \(F\) at \(DT\) satisfies
\[
                      F(v)=\Phi(v)B^{-1}(F(u_i))_i .
\]
The same formula holds for the actual vectors \(v,u_i\) in place of \(F(v),F(u_i)\). Otherwise multiply their nonzero difference by \(\det B\) and apply the detecting construction at \(l=(M+1)T\). Its restriction is eligible at \(DT\) when \(D\ge C_2(M+1)\), contradicting the displayed equation after clearing denominators. The case of the empty matrix uses the same detecting test directly. This proves (CD6) by taking the entries of \(B^{-1}(u_i)_i\). Only (CD5) up to \(l=(M+1)D^M l_0\) was used.

## 4. Covering the determinant marks

Fix the frame size \(k\). Wedges of the recentered frame vectors have coefficients in \(B_{Ck r^2}\) on at most \(\binom M k\) fixed wedges of the anchors (CD6). Applying the same linear functional \(\lambda_k\), the resulting scalars \(s_y\in K\) satisfy
\[
 \dim_{\mathbb F} \operatorname{span}\{B_{\lceil r^2\rceil}s_y\}_y
       \le C' r^{2d},\qquad
        d_\ell(s_y)=k(w_y-b_0\ell(v_y-v_0)).
\]
The number of these degrees mutually separated by more than \(4d\lceil r^2\rceil\) is bounded. For each selected scalar, the space of its \(B_{\lceil r^2\rceil}\) multiples has dimension \(\gtrsim r^{2d}\), and the \(\ell\)-degrees of its nonzero elements all lie within \(d\lceil r^2\rceil\) of the indicated degree. Hence the selected spaces are in direct sum. Repeating for the boundedly many frame sizes and horizontal boxes gives the required cover by \(O(1)\) balls of radius \(O(r)\) for the marks. This also shows why no control on the size or central degree of \(\lambda_k\) is needed.

Finally apply the macroscopic-jump version of [CF proved in the independent audit](audit_critical.md), to an inner ball if necessary. On a jump with \(E(y,z)\gtrsim R^2\), one has \(b_{zy}\gtrsim R\), for all sufficiently large \(R\). Summing over dyadic subballs proves (CD3) exactly as in CF. This completes the proof. \(\square\)

## 5. Application to one extra physical dimension

In a reversible system with boundedly many **full** horizontal pairs per site, the same frame marks also obey the cover in physical dimension \(n=m+1\), with a modification to the packing step and with bounded thickness of the frame neighborhoods as before. In fact the disjoint escape proof in [RV](route_vertical.md) gives an \(O(r^m)\) dimension bound on the scalar span of the packet rows in a physical radius-\(r\) ball. To use it on a full horizontal pair, take the packet indices to be \((b,v)\) instead of \((b,\ell v)\) in the idle current. The layer identities are unchanged, the central coefficient space is carried as a vector space, and the two ordered horizontal packet labels of a used edge determine its layer and its initial packet label. The same proof therefore gives the bound on independent lists even before any choice of central mark. Thus both the horizontal box count and (CD4) apply unchanged, replacing packing of sites by the bound on independent lists. These arguments use the reversible equations on the full Laurent polynomials as required by RV, with each packet kept at its physical site.

Consequently [RT](route.md) or [RV](route_vertical.md) excludes a uniformly bounded determinant degree on every listed incidence including the two-edge turns in \(n=m+1\), provided those same-pair turns at a projected horizontal pair also admit the required mark control. For clarity, one can instead carry **full** horizontal pairs in the vertical argument and use the projected group only for the geometric argument. A turn then compares frames at exactly the same full horizontal pair by (CD2) with multiplier \(1\). If two different full horizontal pairs have the same projection, refine all packet identities and vertical currents before taking limits. Their aggregate mass and multiplicity estimates are unchanged by the uniform packet count. In particular, on the four-torus a putative recoding in dimension 14 that keeps a bounded number of full horizontal pairs per site and encodes the central directions in bounded rational frames with those turn conditions is also excluded. This last consequence retains the additional conditions on the specific formal presentation.

More quantitatively, the proof of [RA](route_affine.md) with the full horizontal labels in place of the single affine grading gives, in physical dimension \(n=m+1\),
\[
  \#\{y\to z:\ b_{zy}\ge cR\}\ge cR^{n-2},\qquad
  \sum_{y\to z}\min(R^2,b_{zy}^2)\ge c'R^n\log R .               \tag{CD7}
\]
Here we count the forward and two-edge incidences in the tested ball. The argument of RA §2 uses the full label on a current edge to determine its layer and its initial label. The growth estimate RA4 in §3 uses the actual leading terms, which have the same horizontal coordinates as the determinant marks. In particular the nonbad packets reached by short paths have the required bound on their leading time by the cover proved above and RA3. The vertical paths use only idle incidences and equal full-pair turns. The horizontal trajectories of RA §6 can be taken simply as repetitions of the idle letter and the signed angular letter with \(\ell(\nu)=1\), since each pair is fixed. For each path avoiding bad incidences the two limiting horizontal increments are therefore exact. The remaining translation, quotient and summation arguments require just the mark cover and these two motions. This verifies the modification for (CD7).
