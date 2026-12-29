# A signed frame criterion at every observation order

## 1. The input spaces

Let \(M\) be a closed connected smooth manifold with probability volume, \(L\) the nonnegative Laplacian, and \(V\) the complete spectral band through \(\Lambda\), with real orthonormal eigenbasis \(1,f_1,\ldots,f_m\), \(m\ge1\). Use a maximum order \(N=2j\) or \(2j+1\), \(j\ge2\), or \(N=\infty\). Every gap is a nonempty composition of the specified positive-time steps. One unital isometry identifies the whole band with the full discrete cutoff on \([e^{-t\Lambda},1]\) at each step and preserves the action. The law has positive stationary masses, bounded representatives and reversible stochastic steps. Positions are separated by a prescribed \(a>0\) with a finite common jump bound.

Write
\[
 W_0=\mathbb R1,\qquad
 W_l=\overline{\operatorname{span}}\{K_s^k M_b v:
        v\in W_{l-1},\ b\in V,\ k\ge1\},\qquad K_s=e^{-sL}.
\]
These increasing spaces reduce every heat by spectral calculus and are independent of \(s>0\). Each contains all energy projections of its generating products, and the products themselves by injectivity. Put \(W=W_j\), \(W_-=W_{j-1}\) at finite order. At all orders both equal the closed union. Put \(A_p=\Pi_W M_{f_p}|_W\), \(A_0=I\). At even order only the restrictions \(A_p|_{W_-}\) are used.

**Gram rule.** Propagated halves determine the unique isometry \(U\) on \(W\) into each comparison. In stationary coordinates,
\[
 P_tU=U K_t,\qquad P_t M_{g_p}Uv=U K_t A_pv\quad(v\in W_-),
 \qquad g_p=Uf_p .
                                                               \tag{F1}
\]
At odd order or infinity also \(U^*M_{g_p}U=A_p\). Conversely these identities suffice. Pair two propagated halves, reversing the left and keeping a nonempty middle gap. Extending an outer propagation leaves half length unchanged. Prepending a letter to a shorter half and propagating gives the second identity. Taking adjoints of the first and using injectivity gives the compression on \(W_-\). The odd middle insertion gives full compression by density. In reverse, an even join with just one middle step gives the correct result since each step kills the discrepancy \(M_{g_p}Uv-UA_pv\) on \(W_-\). An odd join uses two propagated halves directly. Linearity and unit padding cover shorter words. Thus all inputs are intrinsic to the stated order. Compare [the earlier Gram construction](../equivalence_20261227b/five_mixed_lower.md).

## 2. Test and conclusion

For an integer \(n\ge1\), choose a countable graph \(G\) admitting a separated placement in \(\mathbb R^n\) with bounded edge lengths. It has uniformly bounded degree. Use counting coordinates.

* Seek a real isometry \(J:W\to\ell^2(G)\) with \(\alpha=J1\) strictly positive on every vertex. Each row of \(J\) occupies at most \(K\) distinct energies, for one finite \(K\).
* Seek bounded real symmetric matrices \(S,D_1,\ldots,D_m\) supported on the diagonal and edges and one number \(s>0\), with
\[
       SJ=J K_s,\qquad S D_p J|_{W_-}=J K_s A_p|_{W_-}.
                                                               \tag{F2}
\]
At odd order or infinity require \(J^*D_pJ=A_p\). No commutation or prescribed values of \(D_p\alpha\) are imposed.
* With entrywise absolute values, require for finite \(C\) and some \(\gamma<1\)
\[
        (|S|+\sum_p|D_p|)\alpha\le C\alpha,\qquad
                       S|_{\alpha^\perp}\le\gamma I .              \tag{F3}
\]
The constant \(C\) need not be one. No stochastic transition, entrywise sign, hidden cutoff or probability measure on a continuum is imposed.

**Theorem F.** The following are equivalent at each \(N,n\).

1. A common comparison exists in dimension \(n\) for some finite list of rational rank greater than \(n\).
2. A common comparison exists in that dimension for some infinite set of positive times with one finite jump bound.
3. The signed test holds.
4. There are \(t_*>0\) and one common comparison in that dimension for every \(t\ge t_*\), with positive semidefinite reversible steps and all mixed observations through \(N\). In this assertion the jump bound and the positive holding floor are uniform on each compact subinterval. The constants may depend on the subinterval.

The test is necessary at every prescribed list of rank \(>n\), and sufficient for every such list whose smallest time is sufficiently late. The threshold in part 4 can depend on the witness. This does not convert an arbitrary signed solution to a stochastic one at its test time \(s\). Compare [D2](dimension_arrays.md) through five, [DH](../equivalence_20261227b/analytic_holding.md) at all orders with an already stochastic single step and [R2](recognition.md) at arbitrary fixed lists.

### Necessity

Take \(G\) to be the union support and \(J=\operatorname{diag}(\sqrt{\pi})U\), \(S\) a step in symmetric counting coordinates and \(D_p=M_{g_p}\). The complete band supplies the upper gap on \(\alpha^\perp\). The absolute bound follows from entrywise positivity of \(S\), \(S\alpha=\alpha\) and bounded labels. Equation (F1) gives (F2).

Every heat translate of \(J^*e_x\) by a sum of length at most \(l\) lies in the span of the rows on the \(l\)-ball about \(x\). On any \(k\) distinct occupied energies, translates at \(k\) distinct times have independent projections by invertibility of exponential interpolation, proved by Rolle induction after dividing by the first exponential. At rank \(r>n\), the \(\binom{l+r}{r}\) sums from an independent sublist exceed the packing bound \(C'(1+l)^n\) for one sufficiently large fixed \(l\). Thus there is a uniform bound on the number of occupied energies. For infinitely many listed times the same argument uses \(l=1\). This proves 1 or 2 implies 3.


## 3. Domination and spectral selection

Fix a signed solution. Denote \(T=K_s|_W\), \(H=W\ominus V\), \(Q=J|_H\), \(z_{pi}=\Pi_H(f_p f_i)\) for \(p,i>0\). Set
\[
 B_{xy}=\eta(|S_{xy}|+\sum_p |D_p(x,y)|)\quad(x\ne y),\qquad
 B_{xx}=1-\sum_{y\ne x}B_{xy}\alpha_y/\alpha_x
\]
with \(\eta>0\) so small that \(B_{xx}\ge3/4\) by (F3). Then \(B\) is a symmetric nonnegative contraction with \(B\alpha=\alpha\), positive semidefinite by holding. The absolute matrices are bounded entrywise by \(C_1 B\), including the diagonal. Moreover
\[
 \langle v,(I-B)v\rangle
   =\tfrac12\sum_{x,y} B_{xy}\alpha_x\alpha_y
           (v_x/\alpha_x-v_y/\alpha_y)^2
       \ge\eta\langle v,(I-S)v\rangle .
\]
The same identity holds for the signed summands of \(S\), converging absolutely by (F3). Thus \(\|B|_{\alpha^\perp}\|<1\). Unused graph edges need not occur.

Apply the [local interpolation identity DI1](../equivalence_20261227b/degree_times_interval.md) to \(S,J\). The signed proof in [D2 §3](dimension_arrays.md) applies on \([0,1]\) with \(M=K(1+\deg G)\), where \(\deg G\) is the uniform degree bound. For any real \(u\in C^{2M}([0,1])\) obtain a symmetric matrix \(Z_u\) of propagation at most \(3M\), satisfying
\[
                 Z_u J=Ju(T),\qquad
             |Z_u|\le C_2\|u\|_{C^{2M}}\sum_{a=0}^{3M} B^a .
\]
For the estimate use the divided differences and polynomial remainders in DI1. Each monomial is bounded by a corresponding product of \(|S|\), hence the indicated product of \(B\) up to a fixed constant. No spectral restriction on the hidden vectors enters. With \(E_u=S Z_u S\), \(l_0=3M+2\) and \(R_l=\sum_{a=0}^l B^a\), we have
\[
 E_u J=J T^2u(T),\quad
 E_u D_pJ|_{W_-}=J T^2u(T) A_p|_{W_-},\quad
            |E_u|\le C_3\|u\|_{C^{2M}}R_{l_0}.                 \tag{F4}
\]
For each band multiplier \(b_i=e^{-s\lambda_i}\), including \(b_0=1\), take \(F_i=E_u\) where \(r^2u(r)\) selects the whole corresponding eigenspace and vanishes at every other reached multiplier, by isolation. Use the same selector at repeated eigenvalues.

The cross maps between the band and higher energies are
\[
 C_{pi}=\tfrac12(F_0D_i F_iD_p+F_0D_p F_pD_i).
\]
They are symmetric in \(p,i\) and dominated in absolute value by \(C_4R_l\), \(l=2l_0+2\). They satisfy
\[
 \begin{split}
 C_{pi}Qv&=\alpha\langle z_{pi},v\rangle
                                   &&(v\in H\cap W_-),\\
 C_{pi}^*\alpha&=\tfrac12(D_pJ f_i+D_iJ f_p),\\
 Q^* C_{pi}^*\alpha&=z_{pi}.
 \end{split}                                                    \tag{F5}
\]
For the first line (F4) selects the \(b_i\) component of \(A_pv\) and the second selection pairs it with \(f_i\). The second line follows from \(F_0\alpha=\alpha\) and \(F_iD_i\alpha=J f_i\), even when \(D_i\alpha\ne J f_i\). For the last line take adjoints of \(SJ=JT\) in (F2) and cancel \(T\), obtaining \(J^*D_pJv=A_pv\) for \(v\in W_-\), which contains \(V\). Thus the last identity holds also at even maximum order.

Choose \(\|T|_H\|<\sigma_0<\sigma<\beta=e^{-s\Lambda}\) using the isolated complete cutoff on the smooth side. With \(\chi\) smooth, equal to one on the high spectrum and zero above \(\sigma_0\), put \(S_u'=E_{\chi(r)r^{u-2}}\) for real \(u\) sufficiently large. The letter \(u\) now denotes a time ratio. Then
\[
 |S'_u|\le C_5\sigma^u R_{l_0},\quad
 S'_uJ=Q T_H^u\Pi_H,\qquad
 S'_u D_p J|_{W_-}=Q T_H^u\Pi_H A_p|_{W_-},
                                                               \tag{F6}
\]
where \(T_H=T|_H\). Differentiate the scalar function at most \(2M\) times and absorb its polynomial in \(u\) by the strict inequality \(\sigma_0<\sigma\). In particular \(S'_u C_{pi}^*\alpha=Q T_H^u z_{pi}\).

## 4. Replacing simultaneous noncommuting observations by conditional moments

Use the columns
\[
   a_{xy}=(R_l)_{xy}/\|R_l e_y\|,\qquad
       (\mathcal I v)_{x,y}=a_{xy}v_y\qquad(a_{xy}>0).
\]
This is an isometry into the orthogonal direct sum of finite spaces indexed by \(x\), with uniformly bounded sizes. In particular \(a_{xy}\ge(R_l)_{xy}/(l+1)\). Put \(\widehat Q=\mathcal I Q\), \(S_u''=\mathcal I S'_u\mathcal I^*\). Its entries between cells \(x,z\) are at most \(C_6\sigma^u(R_{3l})_{xz}\) in absolute value, by expanding \(R_l R_{l_0}R_l\).

The new issue compared with the previous diagonal mark construction is to compress a whole list of arbitrary signed symmetric matrices to cellwise symmetric matrices. For \(D_p\) assign its diagonal entry at \(y\) to slot \((y,y)\), divided by \(a_{yy}^2\). For each unordered pair \(y\ne z\) with nonzero entry, assign its two symmetric entries to the block at the earlier vertex \(y\) of a fixed enumeration, on slots \((y,y),(y,z)\), divided by \(a_{yy}a_{yz}\). Use zeros elsewhere. The resulting matrix \(D_p'(x)\) in each cell is uniformly bounded because \(|D_p(y,z)|\le C_1 B_{yz}\) and the slot counts are bounded. Its direct sum satisfies
\[
                         \mathcal I^* D'_p\mathcal I=D_p.        \tag{F7}
\]
The column normalization in (F6)–(F7) avoids any lower bound on individual edge weights. The identity is a compression. No invariance of the range of \(\mathcal I\) under \(D'_p\) is needed.

Use at \(x\) a finite distribution \(\nu_x\) on centered orthonormal labels \(Y_i,Z_y\), where \(i\) ranges over the nonconstant band and \(y\) over the slots within \(x\), with third moments
\[
 \mathbb E_x Y_pY_iY_j=\int f_pf_if_j,\qquad
 \mathbb E_xY_pY_i Z_y=C_{pi}(x,y)/a_{xy},\qquad
 \mathbb E_x Y_p ZZ^{\mathsf T}=D'_p(x).                         \tag{F8}
\]
The right sides form a bounded symmetric third tensor upon taking zero for the missing entries. Realize it by the [finite law in D2 §4](dimension_arrays.md), which writes a symmetric tensor as a sum of pure cubes, realizes each by an independent centered two-point variable of fixed small variance, and adds symmetric noise for the remaining covariance. Uniformly bounded outcomes, cardinalities and a positive lower bound on conditional probabilities follow from the fixed tensor bounds and finitely many possible dimensions.



## 5. The common stochastic comparison

On conditional means in counting coordinates use
\[
  B_u=(1-\epsilon_u) B^{k_u}+\epsilon_u R_{3l}/(3l+1),
                 \qquad \epsilon_u=\beta^u/8 ,
\]
where \(k_u\ge3l\) is the smallest integer with \(\|B|_{\alpha^\perp}\|^{k_u}\le\epsilon_u\). Then \(B_u\alpha=\alpha\), \(\|B_u|_{\alpha^\perp}\|\le2\epsilon_u\), and \(B_u\) dominates \(\epsilon_u R_{3l}/(3l+1)\) entrywise. Give outcome \((x,\omega)\) mass \(\alpha_x^2\nu_x(\omega)\). On the conditional \(Y_i\) channels use \(b_i^u B_u\), on the \(Z\) channels use \(S''_u\) and on the orthogonal remainder use zero. Counting coordinates for channel coefficients include a factor \(\alpha_x\). Denote the resulting self-adjoint matrix by \(P'_u\). Dividing the entry between outcomes over \(x,z\) by the square root of the product of the conditional probabilities gives
\[
 (B_u)_{xz}\left(1+\sum_i b_i^u Y_i(x,\omega)Y_i(z,\omega')\right)
                 + Z(x,\omega)^{\mathsf T}(S_u'')_{xz}Z(z,\omega').
\]
The low correction is \(o(1)\) relative to the first constant term. The high correction is \(O((\sigma/\beta)^u)\) relative to that term by domination, with both entries zero off the support of \(B_u\). For all sufficiently large \(u\) this is nonnegative with a uniform relative margin, and the square-root mass vector is fixed. Returning to probability coordinates gives reversible stochastic steps. The entire orthogonal complement of the band has norm strictly less than \(\beta^u\). This follows from \(2\epsilon_u<\beta^u\) and the high estimate (F6). On compact intervals of admissible \(u\) the support has bounded jumps and holding probabilities bounded away from zero. If there are at most \(M'\) outcomes, dilate all original site coordinates by \(M'+1\), then separate the outcomes by offsets \(0,a,\ldots,(M'-1)a\) along the first axis. This preserves the prescribed minimum spacing in the same dimension.

Define the new isometry \(U'\) by \(1\mapsto1,\ f_i\mapsto Y_i\), and \(v\in H\mapsto Z(x,\omega)^{\mathsf T}(\widehat Qv)_x/\alpha_x\). It intertwines \(P'_u\) in probability coordinates with \(T^u\). For a low input \(f_i\), the mean and low coefficients of \(Y_pY_i\) are canonical. Its high coefficient vector has entries \(\alpha_x C_{pi}(x,y)/a_{xy}\) and pulls back by \(\mathcal I^*\) to \(C_{pi}^*\alpha\). Equation (F6) thus gives the correct action after propagation. On a high input \(v\in H\cap W_-\), the conditional mean of \(Y_pU'v\) is zero. Its low counting coefficients are \(C_{pi}Qv=\alpha\langle z_{pi},v\rangle\), and its high input before propagation is \(D_p'\widehat Qv\). Equations (F6)–(F7) give
\[
              S_u''D'_p\widehat Qv=\widehat Q T_H^u\Pi_H A_pv .
\]
This verifies (F1) at time \(su\). At odd order the low-high compression is correct on all of \(H\) by the last identity of (F5). The high-high compression is \(Q^*D_pQ\) by (F7). The unit and remaining low entries follow from (F8).

Finally use \((P'_u)^2\) at time \(2su\), retaining the common labels and isometry. The absolute complementary norm bound gives the complete cutoff and the propagated identities persist. This proves assertion 4. Restricting a compact subinterval gives 1 and 2. \(\square\)

## 6. A dimension consequence

Let \(s_N\) be the least positive dimension of a signed witness, or infinity. For a fixed finite rational rank \(r\), the least dimension attainable with freedom to choose the actual positive times of that rank is exactly \(s_N\) whenever \(s_N<r\). When \(s_N\ge r\), every such list requires at least \(r\). Indeed every smaller comparison would produce a signed witness by necessity, and a late comparison can be restricted to rank \(r\). Equivalently for any one fixed rank-\(r\) list scaled by a common factor, the minimum truncated above at \(r\) eventually equals \(\min(r,s_N)\). These assertions involve exact models at each specified spacing and heat scale.

In particular an infinite-time-set question at arbitrary observation order reduces to a single signed test, without point labels in the input and without requiring a simultaneous stochastic solution over uncountably many times. For the mere existence of some finite dimension one may replace geometric placement in the test by uniform polynomial graph growth by [Theorem P](placement.md). A prescribed dimension still requires its own placement test.
