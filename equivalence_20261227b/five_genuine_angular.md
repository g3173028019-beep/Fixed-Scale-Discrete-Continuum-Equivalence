# Angular Fourier directions and simultaneous positive times on tori

**Theorem GEA.** For every \(d\ge3\) the entropy exclusion [GE](five_genuine_entropy.md) and the individual-record infimum [GE1](five_genuine_entropy.md) hold on a single residual set of smooth metrics on \(\mathbb T^d\), simultaneously for all \(\tau>0\). In particular the sharp infimum for a fixed generic smooth first-band fifth record in the positive semidefinite class is \(\max\{b_2,S_{5/2}(b)\}\), including the strict intermediate interval of PFT. The chain can vary with the time. This theorem does not assert endpoint attainment.

We retain the line covering estimate, analytic bounds, simple-branch path and determinant continuation of GE. There are two changes. First, the reference modes vary in the last angular index as well. This increases the number of independent entries. Second, high vanishing order at zero permits a common filtered array to be recovered to the required accuracy from whichever fixed time is available. All temporary frequency parameters are used only in the proof of the exclusion.

## 1. Frequency sets and metric directions

Use the reference flat cometric \(\operatorname{diag}(G,1)\) of [the horizontal calculation](five_genuine_fourier.md) on \((x,y)\in\mathbb T^m\times\mathbb T^1\) with \(m=d-1\ge2\), again restricting to functions even in \(x\) and \(y\) separately at the reference. Strengthen the algebraic choice of \(G>10 I\) so that **all monomials of degree at most two** in its independent entries are linearly independent over \(\mathbb Q\). For example use \(16I\) plus a small rational multiple of the symmetric matrix of distinct powers \(z^{3^j}\), \(0\le j<m(m+1)/2\), with \(z\) a positive root of \(z^D=2\) for \(D>2\cdot3^{m(m+1)/2}\). Uniqueness of radix-three sums of at most two such powers and Eisenstein's criterion give the claim before the affine change, which preserves the independence. The same polynomial separation bounds apply to all nonzero rational expressions of fixed degree and polynomial height in the fixed number field.

Use a fixed real symmetric algebraic \(B\) satisfying \(\operatorname{tr}(G^{-1}B)=0\) such that
\[
           u^{\mathsf T} B v\ne0
               \quad\text{for all nonzero }u,v\in\mathbb Q(G)^m .
                                                               \tag{X1}
\]
Indeed the linear functional given by this pairing is nonzero on that hyperplane. Its representing symmetric tensor \(u\odot v\) cannot be proportional to the definite matrix \(G^{-1}\). This holds also in dimension two, since the tensor has rank one or is indefinite. Choose a basis of the hyperplane over \(\mathbb Q(G)\) and take a linear combination with real algebraic coefficients linearly independent over that field. One may use successive powers of a real root of \(x^q-2\) for an integer \(q\) larger than the dimension times \([\mathbb Q(G):\mathbb Q]\). We no longer require \(B e_1=0\).

Use a large integer \(K\). Let \(I_1,I_2\) be disjoint sets of labels \(a=(k,n)\), where \(k\) is a horizontal integer vector with every coordinate in \([K,2K]\) and the positive angular integer \(n\) is in \([K,2K]\) and divisible by 8. In \(I_1\) restrict \(k_2\) to \([K,5K/4]\), and in \(I_2\) to \([3K/2,7K/4]\). Both sets have order \(K^d\) labels. The output entries will be the \(n_0=|I_1||I_2|\asymp K^{2d}\) pairs \(a\in I_1,\ b'\in I_2\), with no diagonal entries needed. Put
\[
     \Lambda(k)=k^{\mathsf T}G k,\quad
     u_{k,n}=2\cos(k\cdot x)\cos(ny),\quad
     f_0=\sqrt2\cos y,\qquad
     H_0=\sum_{a\in I_1\cup I_2}u_a .
\]
For \(1\le j\le 10(|I_1|+|I_2|)+20\), put \(q_j=j K^{d+5}\). Define
\[
 \begin{split}
        D_0 &=\sum_j 4\cos(q_j x_1)\cos(q_j y),\\
        V_{q,h,H}&=4\cos((q e_1+h)\cdot x)\cos((q+H)y),
 \end{split}
\]
where \(q=q_j\), \(h=k+l,\ H=n+r+1\) for some \(a=(k,n)\in I_1,\ b'=(l,r)\in I_2\). Use one direction per distinct \((q,h,H)\), so their total number is \(O(n_0)\). Use the cometric
\[
       \operatorname{diag}\big(M(\delta D_0+v V_{q,h,H}),
                                                    1+\alpha H_0\big),
              \qquad M(z)=e^{zBG^{-1}/2}G e^{zG^{-1}B/2}.      \tag{X2}
\]
The global vector fields are those in (F2) of the horizontal calculation with \(V f_0\) replaced by \(V_{q,h,H}\). At \(\alpha=0\) every pure angular mode is unchanged and the density is flat. The determinant of the horizontal cometric is constant. At first order in \(\alpha\), the variation applied to a pure angular function \(u\) is now
\[
                     \mathcal R u=-H_0 u''-\tfrac12 H_{0,y} u'. \tag{X3}
\]
This follows from the angular part of the divergence form with density proportional to \((1+\alpha H_0)^{-1/2}\).

## 2. Filters and the mixed coefficient

Set
\[
   \sigma=(d-2)/4,\qquad \epsilon=(d-2)/(4d),\qquad
   L_0=\lceil K^{d+\sigma}\rceil,\quad E_*=K^{2+\epsilon},\quad
   R=\lfloor L_0 E_*\rfloor,\quad H_*=L_0 K^2 .
\]
The scales satisfy
\[
    K^d=o(L_0),\qquad E_*^{d/2}=o(L_0),\qquad
                           H_*=o(R),\qquad R=o(n_0).             \tag{X4}
\]
For the **reference filtered array** take time 1. Use the polynomials of Section 2 of [the horizontal calculation](five_genuine_fourier.md) with three changes. Include all distinct energies \(\Lambda(k)+n^2\) with \(|k|,|n|\le C K\), for a sufficiently large constant \(C\), so there are \(O(K^d)\) entries. Target the selected energies \(E_a=\Lambda(k)+n^2\). In the simple interpolation product replace the factor \(t/t_{E_a}\) by \((t/t_{E_a})^{L_0}\), retaining the subsequent cubing and inverse Taylor factor. The resulting polynomials have degree \(J=O(L_0)\), vanish to order at least \(L_0\) at zero and have absolute coefficient sums at most \(\exp(C H_*)\). The bounds follow from the same gap calculation and the cost \(O(L_0 K^2)\) in the logarithm for the extra power. Use these in the \(n_0\)-vector of filtered fifth entries (E4).

At \(\alpha=0\) both filtered states still vanish identically. The derivative of the state in \(\alpha\) is the filter applied to
\[
       w_z=-2 f_0(L_z-1)^{-1}\mathcal R f_0
                               +(L_z-4)^{-1}\mathcal R\cos 2y ,
\]
where \(L_z\) is the Laplacian at \(\alpha=0\). Again both inverses are on the zero-horizontal-average subspace. In particular \(w_0\) has coefficient
\[
       -\frac{1-n/2}{\Lambda(k)+n^2-2n}
       -\frac{1+n/2}{\Lambda(k)+n^2+2n}
             =-\frac{2\Lambda(k)}{(\Lambda(k)+n^2)^2-4n^2}      \tag{X5}
\]
at \(u_{k,n}\). The two terms come from \(\mathcal R f_0\) at angular degrees \(n-1,n+1\), then multiplication by \(f_0\). The remaining terms at \(n\pm2\) cannot intersect the chosen angular indices. As in (F3), the zero mean in \(x\) makes both the energy and normalization derivatives of the first mode vanish.

The projection replacement for the coefficient of \(\alpha^2\delta v\) works as before. Each intermediate horizontal frequency has size at most \(CK\) or at least \(K^{d+5}/2\), and the same alternative holds for its angular index, after enlarging \(C\). Either large component gives exponential smallness of the filter and its first two energy derivatives. The residue calculation thus has error at most \(\exp(-c K^{2d+10})\). The derivative in \(v\) alone at order \(\alpha^2\) vanishes exactly by the single large shift.

For the projected calculation at zero, the middle entry \(\langle u_a,f_0 u_{b'}\rangle\) and its first derivatives in \(\delta\) and \(v\) vanish, since the horizontal vectors are distinct and each single shift is large. Thus the mixed derivative of the projected expression is the product of the two factors (X5) and the mixed derivative of the middle eigenfunction entry. Derivatives of the projection amplitudes make no contribution.

## 3. Full pole calculation

Fix \(a=(k,n), b'=(l,r)\) and write \(A=\Lambda(k)+n^2,\ B'=\Lambda(l)+r^2\). Use the notation
\[
 \begin{array}{ll}
       A_+=\Lambda(k)+(n+1)^2,&B'_+=\Lambda(l)+(r+1)^2,\\
       A_q=\Lambda(k+q e_1)+(n+q)^2,&
             B'_q=\Lambda(l+q e_1)+(r+q)^2,\\
       A_{q+}=\Lambda(k+q e_1)+(n+q+1)^2,&
             B'_{q+}=\Lambda(l+q e_1)+(r+q+1)^2 .
 \end{array}
\]
Set
\[
   X=A-B'_+,\quad Y=B'-A_+,\quad
   U=A-A_q,\quad V=B'-B'_q,\quad
   W=A-B'_{q+},\quad Z=B'-A_{q+},
\]
and \(d_k=(k+q e_1)^{\mathsf T}Bk,\ z_k=(k+q e_1)^{\mathsf T}B l\), with \(d_l,z_l\) obtained by interchanging \(k,l\). For the frequency group \(h=k+l,\ H=n+r+1\), the mixed derivative of the middle entry is
\[
\begin{split}
\sqrt2\,R_{ab'}(q)={}&-k^{\mathsf T}BG^{-1}Bl\, (X^{-1}+Y^{-1})\\
  &-d_k z_k\left(\frac1{XU}+\frac1{YZ}+\frac1{UZ}\right)\\
  &-d_l z_l\left(\frac1{XW}+\frac1{YV}+\frac1{WV}\right).
\end{split}                                                       \tag{X6}
\]
All other frequency groups give zero. Here \(V\) in denominators denotes the displayed scalar.

To verify isolation, use the exponential terms in the normalized cosine modes. A large shift in the background must cancel a shift of the same \(q\) in the test. In the horizontal second coordinate only a sum \(k_2+l_2\) is possible. The full horizontal shift must then be \(k+l\) up to reversal of the overall signs. In the angular coordinate only a sum \(n+r\) with a unit shift is possible. The other unit sign would change the required sum by two and is excluded by divisibility by 8. The horizontal and angular orientations can be reversed independently and give equal contributions. In one orientation the path travels from \((k,n)\) to \((-l,-r)\), with shifts \((q e_1,q)\), \((-q e_1-h,-q-H)\), and \((0,1)\) in some order. All four choices of orientation together cancel the factors \(1/2\) at the two endpoint cosines. The central \(f_0\) contributes \(1/\sqrt2\).

Call the three shifts \(D,V_*,f\), in that order of definition. The mixed metric derivative gives a direct term with coefficient \(-k^{\mathsf T}BG^{-1}Bl\) and denominators \(X\) or \(Y\). For the remaining terms the two Laplacian matrix elements multiply to \(-d_k z_k\) or \(-d_l z_l\). The energy denominators from the two endpoint perturbations are
\[
\begin{array}{c|ccc}
     & D V_* f & f D V_* & D f V_* \\ \hline
   -d_k z_k & XU & YZ & UZ\\
\end{array}
\qquad
\begin{array}{c|ccc}
      & V_* D f & f V_* D & V_* f D \\ \hline
   -d_l z_l & XW & YV & WV .
\end{array}
\]
For instance in \(D f V_*\) the intermediate states are \((k+q e_1,n+q)\) and \((k+q e_1,n+q+1)\), with denominators measured from the left and right endpoint respectively. When both perturbations act on one side both denominators are measured from that endpoint. These terms follow by twice differentiating the isolated eigenfunction equation. The two first energy derivatives vanish because single large shifts have zero diagonal. Components parallel to an endpoint mode drop out against the zero unperturbed middle entry. This proves (X6).

### Distinct row poles and quantitative independence

In one fixed group \((h,H)\) each endpoint label occurs in just one row. For each first endpoint \(a=(k,n)\) use the root of \(U\) given by
\[
                      q_*=-\frac{2((Gk)_1+n)}{G_{11}+1}.
\]
It is nonzero and differs from all other endpoint roots, by the independence of the entries of \(G\). In particular \(U\) has a simple zero there. No \(W\) or \(Z\) from any row can vanish at this root. Indeed after substitution in either expression, clear the denominator \(G_{11}+1\) using the common quadratic term \(-(G_{11}+1)q_*^2\). The result is a polynomial of degree at most two in the entries of \(G\). Its \(G_{22}\) coefficient as a polynomial in the other entries is \(\pm(G_{11}+1)(k_2'^2-l_2'^2)\) from the constant energy difference of that row, which is nonzero by the two disjoint second-coordinate ranges. All terms depending on \(q\) use only entries in the first row of \(G\). Thus quadratic independence gives the assertion.

The singular part of this row at \(q_*\) has coefficient proportional to
\[
                   d_k z_k\left(\frac1X+\frac1Z\right).
\]
Both numerator pairings are nonzero by (X1), since \(k+q_* e_1\) has nonzero second entry. At this root \(Z=Y-2q_*\), so \(X+Z=-2(n+r+1+q_*)\ne0\). The last inequality follows already from the coefficient of \(G_{12}\) in the equation \(q_*=-(n+r+1)\). Thus each row has a pole unused by every other row. The nonzero denominators and residues in these evaluations are bounded below by inverse polynomials in \(K\), by the algebraic norm bound in Section 1.

For any row combination in this group multiply by the product of \(U,V,W,Z\) over its rows. The resulting polynomial has degree at most eight times the group size plus a fixed constant, since each factor has degree two and the numerators have degree at most two. The samples formerly specified outnumber this degree. All sample values of that product cost at most \(\exp(C K^d\log K)\). Interpolate at the distinct \(q_j\)'s exactly as in Section 3 of the horizontal proof, then evaluate at the row roots. Since the root is simple and unique to that row, the remaining factor has magnitude at least \(\exp(-C K^d\log K)\) by the polynomial separation just proved. Hence the full mixed Jacobian in the available directions has least row singular value at least \(\exp(-C K^d\log K)\). This includes the two factors in (X5) and the exponentially smaller projection replacement errors.

There are \(O(n_0)\) columns, so Cauchy–Binet and the same vanishing orders as in (F7) give a choice of \(n_0\) columns with
\[
              \left|[\alpha^{4n_0}\delta^{2n_0}]\mathcal J^2\right|
                              \ge\exp(-C n_0 K^d\log K).         \tag{X7}
\]
The determinant here uses (E5) with these rows, columns and filters. This lower bound is sufficient for the fixed-time version of GE in all dimensions \(d\ge3\). We next prove that the time need not be fixed in the Baire argument.

## 4. A uniform cover when the time can vary

Fix \(0<\tau_-\le\tau_+<\infty\), and the bounds of Section 2 of GE. Take the set of simple-first metrics for which at some \(\tau\in[\tau_-,\tau_+]\) the reduced fifth array belongs to the closed line class \(\mathscr C\) at these bounds. This set is relatively closed by joint continuity and compactness of the time interval. As before suppose it contains an open neighborhood. Work in a smaller neighborhood of a fixed smooth metric with common uniform metric comparison, local derivative bounds and a common supremum bound on \(f\). Through energy \(E_*\) the number \(M_*\) of eigenvalues counted with multiplicities is at most \(C E_*^{d/2}\) by comparison of energy and volume forms and Weyl counting at the fixed metric. It is \(o(L_0)\). Neither simplicity at these high levels nor control of their spacings is assumed.

Keep the **same time-one** filtered array (E4). If the available time is \(\tau\), write \(t=e^{-\tau\lambda}\) for a multiplier. For each polynomial \(p_a\), choose the integer \(r_0=\lfloor L_0/(2\tau_+)\rfloor\) and put
\[
                  A_{a,\tau}(t)=t^{-r_0}p_a(t^{1/\tau})
                                       \qquad(0<t\le1).
\]
The powers in this expression are at least \(L_0/(2\tau_+)\). The function extends to zero with all derivatives through order \(M_*+2\) needed below. Let \(Q_a\) be \(t^{r_0}\) times the Newton interpolation polynomial for \(A_{a,\tau}\) through the \(M_*\) multipliers of all energies \(\le E_*\). Repetitions are allowed by continuous divided differences. The degree is \(O(L_0)\) and the constant term vanishes. This family of polynomials is determined by the common list of real nodes, the single real \(\tau\) and its length. These are the only new parameters.

The absolute coefficient sums and their Lipschitz constants in the nodes and \(\tau\) are bounded by \(\exp(C H_*)\), uniformly over all lengths \(M_*\le C E_*^{d/2}\). To see this, each real power \(t^\gamma\) has derivatives through order \(M_*+2\) bounded on \([0,1]\) by \((C L_0)^{M_*+2}\) up to a constant. Differentiation also in \(\tau\) costs at most a further polynomial factor in \(L_0\), by the product rule and \(t^\beta|\log t|\le 1/(e\beta)\) for \(\beta>0\). Use the coefficient bound on \(p_a\) and \(M_*\log L_0=o(H_*)\). A divided difference of order \(j\) equals the integral of the \(j\)-th derivative over barycentric combinations of the nodes with simplex volume \(1/j!\). This follows from the fundamental theorem of calculus and the divided-difference recursion, or by iteration on successive node differences. It gives the same uniform estimates after differentiating once in any node or in \(\tau\), without inverse gaps. Each factor \(t-t_i\) in a Newton product has absolute coefficient sum at most 2, and the derivative of such a product costs at most an extra factor of its degree. This proves the bounds.

By construction \(Q_a(t)=p_a(t^{1/\tau})\) on the low multipliers. Beyond \(E_*\) both quantities are bounded by
\[
                   \exp(C H_*-\tau_- r_0 E_*)\le e^{-cR}
\]
for some \(c>0\), since both have the factor \(t^{r_0}\) and \(H_*=o(R)\). Thus the substituted filtered smooth vectors differ in \(L^2\) by \(O(e^{-cR})\), by the spectral theorem and the local bound on \(f\). Their pairings across \(f\) then differ from the desired time-one entries by at most \(e^{-c'R}\), after absorbing the other state's possible norm \(\exp(C H_*)\) and the polynomial number of entries.

At the available time the raw array through \(O(L_0)\) is in the line closure. Its entries are uniformly bounded by Hölder. Use the cover of GE, Section 2 with radius \(C'e^{-c''R}\), then grid the \(M_*+1\) common interpolation parameters at mesh \(e^{-C'''R}\), including all possible lengths up to \(C E_*^{d/2}\). The coefficient and Lipschitz bounds show that the time-one filtered vector is covered with radius \(\exp(-c_1 R)\) for some fixed \(c_1>0\). The raw cover costs \(\exp(O(R^2))\) and the new grid costs at most \(\exp(O((1+E_*^{d/2})R))\). The total remains \(\exp(O(R^2))\). In particular no independent list of interpolation coefficients is charged to each output row.

## 5. Completing the simultaneous theorem

Use the volume argument of GE, Section 4, with \(n_0,H_*,R\) and the fixed time-one filtered vector. The bounds (X4) are exactly those required there. We obtain \(|\mathcal J|^2\le\exp(-c_2 R n_0)\) uniformly on a smaller open set. The connecting path and even branch of GE, Section 5, are unchanged, since at zero parameters the same flat first angular modes occur. The analytic propagation in GE, Section 6, applies with the new cometric displacement (X2) at \(v=0\). Its finite \(C^k\) norms have polynomial costs after restriction to inverse-polynomial parameter radii. The analytically continued observables are always the fixed time-one polynomials, irrespective of the varying \(\tau\) used in the covering argument. Cauchy's estimate gives an upper bound \(\exp(-c_3 R n_0+O(n_0\log K))\) on the coefficient in (X7), contradicting that lower bound. This proves empty interior. Countably many compact time intervals \([1/j,j]\) and the same countable choices of line bounds as in GE prove GEA. \(\square\)

The auxiliary target time 1 in Section 4 is a fixed scalar used to compare parameter counts. We have not postulated a second microscopic step or matched any observation at a noninteger delay. The interpolation error is used in the entropy proof, while the excluded comparison would have to match the given single-step array exactly or belong to its indicated coordinatewise closure.

The [exact finite diagnostic](five_genuine_checks.py) enumerates exponential shifts for nine angular examples of (X5)–(X6), nine off-group angular zeros, six horizontal coefficients of (F6) including three diagonal entries, and six off-group horizontal zeros. The test uses rational matrices to check the algebra, without assuming they have the global independence properties of the proof. It also checks three repeated-node Newton interpolants with the required vanishing at zero. The rank growth and continuation arguments are analytic.
