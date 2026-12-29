# Independent audit of the signed frame criterion

**Verdict.** [Theorem F](lead_frame.md) passes for all the stated orders, including even maximum order \(2j\) with \(j\ge2\). The construction gives one comparison throughout a late ray, with the common jump bound on each compact subinterval. It need not give the original test time or one jump bound on the entire unbounded ray. The final placement can be made explicit as in §5 below.

## 1. What is known at even order

For a nonempty time list, write a propagated half as successive letter multiplications each followed by at least one specified step. On pairing two such halves, reverse the sequence on the left. At the central join the adjoint of its last composition is concatenated with the other composition. All these gaps are allowed even when the atomic steps do not commute. Unit padding includes shorter words. The Gram data through \(2j\) thus give the isometry on \(W_j\). A single listed time suffices to identify the closed generating spaces since the spectral function \(\lambda\mapsto e^{-t\lambda}\) is injective and has no zero eigenspace. Additional propagations do not increase the number of observations.

At order \(2j\), adding one multiplication and one positive propagation to a half through \(j-1\) letters stays within the Gram space. Hence (F1) holds on \(W_-\). In particular \(M_{f_p}W_-\subset W\), and the restriction \(A_p|_{W_-}\) is intrinsic. It is obtained after a positive step by the half-word construction and then by uniqueness under the injective smooth heat. No inverse of the atomic step is needed. Conversely the physical multiplication error on such an input belongs to every single-step kernel. In a central gap of length one, the right error vanishes under the step and the left error pairs to zero against its range. The same holds at the two ends of a longer gap. This proves sufficiency at even order without assuming full compression on the longer space. At odd order the two longer propagated halves test exactly that additional compression.

In the signed formulation, self-adjointness and \(SJ=JT\) give \(J^*S=TJ^*\). Consequently
\[
          T J^*D_p J v=T A_p v
           \quad\Longrightarrow\quad J^*D_pJv=A_pv
                                  \qquad(v\in W_-).
\]
The inclusion \(V\subset W_-\) holds even at the smallest admitted order four. In particular \(z_{pi}=\Pi_H A_p f_i\) is known at every stated order.

## 2. Finite energy supports and the carrier

A placement in \(n\) coordinates gives a uniform upper bound \(C(1+l)^n\) on the ball sizes of the union graph. On any \(k\) distinct occupied energies of one row, translates at \(k\) distinct summed times have independent projections. This follows from the ordinary exponential Chebyshev determinant on the distinct energies, since each original energy projection of the row is nonzero. At rational rank \(r>n\), choose one fixed \(l\) with \(\binom{l+r}{r}>C(1+l)^n\). The \(r\) independent times supply that many distinct translates including the identity. Hence fewer than that many energies occur on **every** row. For infinitely many times with one jump bound use \(l=1\). There is no requirement of simple nonstationary energies.

The counting-coordinate carrier has \(B\alpha=\alpha\). Its diagonal is at least \(3/4\), and its off-diagonal part has norm at most \(1/4\) by the weighted Schur test with positive vector \(\alpha\). Thus \(B\ge I/2\), and the same test gives \(\|B\|\le1\). The weighted absolute bound (F3) ensures absolute convergence of the Dirichlet-form identity even for the signed \(S\). Only off-diagonal entries matter in that identity, and \(B_{xy}\ge\eta |S_{xy}|\) there. Hence the norm on \(\alpha^\perp\) is at most \(1-\eta(1-\gamma)<1\). This proves the strict carrier gap without requiring a lower bound on the signed spectrum.

For the signed local interpolation in [D2 §3](dimension_arrays.md), doubled nodes at each neighbor multiplier ensure the divided differences agree even on the diagonal of the two support lists. The polynomial remainder uses a monic divisor and no inverse energy gaps. In the correction from [DI1](../equivalence_20261227b/degree_times_interval.md) the powers surrounding the middle edge have degrees at most \(2M-2\) and \(K-1\), respectively. Their total length including the edge is at most \(3M\). Absolute domination of \(S\) by \(C_1 B\), including the diagonal, therefore yields the entrywise bound in §3 of F. This is an interpolation on the reached columns only.

## 3. Cross entries and high selection

Write \(\Pi_i\) for the projection to the entire band eigenvalue of \(f_i\). For \(v\in H\cap W_-\), (F4) gives \(F_iD_p Qv=J\Pi_i A_pv\). The latter smooth vector lies in \(V\subset W_-\), so applying the other two factors is justified:
\[
 \begin{split}
 F_0 D_i F_iD_p Qv
        &=\alpha\langle f_i,\Pi_i A_pv\rangle
          =\alpha\langle z_{pi},v\rangle,\\
 F_iD_i\alpha &=J f_i,\qquad F_0\alpha=\alpha.
 \end{split}
\]
In the first line no individual rank-one selection inside a repeated eigenspace is being used. Taking adjoints after the symmetrization yields
\(C_{pi}^*\alpha=(D_pJf_i+D_iJf_p)/2\).
Applying \(Q^*\) gives \(z_{pi}\) because both \(f_i,f_p\) are in \(W_-\). The stronger full-space compression is not needed for this step.

Taking \(u>2M+2\) makes \(\chi(r)r^{u-2}\) admissible in \(C^{2M}\). Its derivatives are bounded by \(C(1+u)^{2M}\sigma_0^{u-2-2M}=O(\sigma^u)\). If \(H=0\) take the high selector zero. Otherwise (F4) and the same two low inputs give \(S'_u C_{pi}^*\alpha=Q T_H^u z_{pi}\). This is the action needed on the physical low product, whose actual high coefficient need not be \(Qz_{pi}\).

## 4. Cellwise matrices and third moments

The column norm of \(R_l\) is between one and \(l+1\). Consequently \(a_{yy}\ge1/(l+1)\) and \(a_{yz}\ge B_{yz}/(l+1)\). When \(D_p(y,z)\ne0\) both slots used for the off-diagonal entry therefore exist. The ratio in (F7) has modulus at most \(C_1(l+1)^2\). Each unordered pair is assigned just once with both orientations. On compression, the two copied factors are precisely \(a_{yy},a_{yz}\), or \(a_{yy}^2\) on the diagonal. This proves the identity simultaneously for every symmetric tuple, regardless of commutation.

By domination of \(C_{pi}\) the entries \(C_{pi}(x,y)/a_{xy}\) are bounded wherever the slots exist and omitted entries of \(C_{pi}\) vanish. Symmetry in \(p,i\) and symmetry of each local \(D'_p\) ensure consistency of all third moments. The finite scalar-cube construction of D2 §4 therefore supplies the needed uniformly bounded laws. In counting coordinates the high vector \(d\) of a low product has entries
\[
        d_{x,y}=\alpha_x C_{pi}(x,y)/a_{xy},
        \qquad (\mathcal I^*d)_y=\sum_x \alpha_x C_{pi}(x,y).
\]
For a high input \(v\), its product with \(Y_p\) has low coefficient at \(i\) equal to
\(\sum_y C_{pi}(x,y)(Qv)_y\).
On \(H\cap W_-\) this equals \(\alpha_x\langle z_{pi},v\rangle\) by §3. Its high propagation uses precisely
\[
       S''_u D'_p\widehat Q v=\mathcal I S'_uD_p Qv .
\]
Both copies of \(\mathcal I\) adjacent to \(D'_p\) have been paired before applying (F6). No insertion of \(\mathcal I\mathcal I^*\) as an identity on arbitrary slot vectors is legitimate or necessary. At odd order the high-high compression is \(Q^*D_p Q\), and the low-high compression on every high input follows by the previous formula for \(\mathcal I^*d\).

## 5. Positivity, placement and quantifiers

The low error divided by the carrier entry is \(O(\max_i b_i^u)\), and the high error is \(O((\sigma/\beta)^u)\). Off the carrier support the high term is zero by \(R_{3l}\) domination. The complementary norm is at most \(\max(2\epsilon_u,C\sigma^u)\), strictly below \(\beta^u\) for large \(u\). The stochastic matrix in probability coordinates fixes one because its counting version fixes the square-root mass vector. Squaring gives nonnegative spectrum at time \(2su\), and preserves both the required band action and the propagated equations. On compact subintervals of the admissible ray the exponents \(k_u\) are bounded. The \(R_{3l}\) term on the diagonal gives at least \(\epsilon_u/(3l+1)\) there, so the relative margin and conditional probability floor give a positive holding floor before squaring, and its square suffices afterward.

For arbitrary original positions \(x\in\mathbb R^n\) separated by \(a\), one explicit placement for at most \(M_0\) outcomes above each point is
\[
                   (M_0+1)x+a j e_1,\qquad 0\le j<M_0 .
\]
Here the dilation acts on every coordinate. The outcome splitting uses only the first. Between different original points the reverse triangle inequality gives distance at least \(2a\), and within a point the separation is at least \(a\). The displacement remains bounded on each compact time interval. Scaling only the first coordinate of an arbitrary nonlattice placement would not by itself justify the separation.

The ray quantifier in assertion 4 is local in time for jumps. One fixed nondegenerate compact subinterval of the ray already supplies an infinite set with a common jump cap, and contains finite sublists of every desired rational rank. No global cap on the unbounded ray is needed. For a rank-\(r\) list, a realizable dimension \(n<r\) necessarily gives a signed witness in that dimension. Conversely a signed witness yields that dimension on every sufficiently late common dilation of the list. Thus truncating the minimum at \(r\) gives the formula of §6 also when no signed witness exists in any dimension. This does not establish arbitrary-time sufficiency at a prescribed early list. \(\square\)
