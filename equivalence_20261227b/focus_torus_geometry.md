# Matrix currents count time layers even when all central coordinates are mixed

The scalar currents of [CE](compact_equality.md) count occupied group labels. A rank-one matrix on each edge instead pays for an entire transverse family at once. This gives a restriction on the **number of distinct heat times alone**, after arbitrary recentering on each heat line. The restriction is intrinsic in the masked-span version below. It applies to critical dimension \(3d+1\), including dimension 13 for the first square four-torus band. It does not rule out general comparisons in dimensions 13 or 14.

## 1. Setup and a finite family at a root

Use the notation of [KF](../dimensions_20261227/kernel_freedom.md), with invertible formal operators \(U,X^w,T_v\) on unrestricted Fourier sequences. In particular \(U(p)=e^{-Q(p)}\). The exact heat equation for the rows is
\[
                    U h_y=\sum_z P(y,z)h_z ,
\]
where \(P\) has locally finite support, reversible probability \(\pi\) and positive masses. The first signed phase letters and the unit give the local propagation of all forward words. The hypothesis of compact multiplication errors enters through KF's independent root at any specified finite complexity.

Let \(R\) be a positive integer and \(L=(2d+6)R+1\). There is a single finite set \(\mathcal F_R\) of labels \(g=(b,v,w)\) of forward words of length at most \(L\), of size at least \(c_d R^{3d+1}\). We may use the rectangular choices in KF Section 1. The rightmost \(T_v\) is applied first in \(A_g=U^b X^w T_v\). Write
\[
 W_0=\operatorname{span}\{X^w T_v h_x:(b,v,w)\in\mathcal F_R\}.
\]
Choose \(x\) by KF so that the vectors \(U^j X^w T_v h_x\), over these transverse labels and \(|j|\le L\), are jointly independent, omitting repetitions. This can be done outside any prescribed finite set. For each \(g\in\mathcal F_R\) the row \(A_g h_x\) belongs to the span of the physical rows in \(B_L(x)\).

Fix an arbitrary function \(\varphi(v,w)\) on the transverse labels with values in \(\mathbb R\). Put \(t(g)=b+\varphi(v,w)\) and let \(G_t=\{g\in\mathcal F_R:t(g)=t\}\) for the finitely many nonempty slices. The function may depend on \(R\), with no bound on its range. The same chosen root works for every such function.

For each slice choose any linear map \(\Lambda_t\) from unrestricted sequences to \(\mathbb C^{G_t}\) such that
\[
           \Lambda_t(U^{-b} A_{g'}h_x)_g=\mathbf1_{\{g=g'\}},
                 \qquad g=(b,v,w)\in G_t,\quad g'\in G_t .
                 \tag{TG1}
\]
Here the index \(g\) on the left selects one coordinate, so the power \(-b\) is allowed to depend on that coordinate. The specifications follow from the finite independence at \(x\). They may all use the same coordinate functional \(\lambda_{v,w}\) for fixed \((v,w)\), taking the coefficient of \(X^wT_v h_x\) on the independent list and extending linearly. More generally **each** coordinate functional can be chosen independently, and only on the indicated finite tests. Denote these functionals by \(\lambda_g\).

Define a row vector at site \(y\), for \(-R\le k\le R\), by
\[
       F_{t,k}(y)_g=\lambda_g(U^{-b-k}h_y),
                      \qquad g=(b,v,w)\in G_t .
\]
In particular \(P F_{t,k+1}=F_{t,k}\) coordinatewise. Let \(\mathcal T_y\) be the set of **distinct real values** \(t+k\) for which \(F_{t,k}(y)\ne0\) in at least one of these tests, and write \(M_y=|\mathcal T_y|\). A coordinate may be nonzero for arbitrarily many transverse labels at the same value with no increase of the count.

**Theorem TG.** Uniformly in \(\varphi\) and all the choices above,
\[
 R|\mathcal F_R|
     \ \le\
 \sum_{\substack{y,z\in B_{L+R}(x)\\ P(y,z)>0}}
       \#\{(\alpha,\beta)\in\mathcal T_y\times\mathcal T_z:
                            \beta-\alpha\in\{1,3,\ldots,2R-1\}\}
     \ \le\ \Delta\sum_{y\in B_{L+R}(x)} M_y^2 ,                 \tag{TG2}
\]
where \(\Delta\) bounds the number of neighbors, counting a loop once. In particular the root-mean-square number of distinct time layers is at least \(c\sqrt R\) for separated bounded-jump placements in \(\mathbb R^{3d+1}\). Even a single site with all central and angular labels at some one time contributes only one to \(M_y\) for \(\varphi=0\). The lower estimate still applies when the transverse functionals have been chosen separately to make time support as thin as possible.

## 2. Proof by nested space-time cuts

The matrix of rows \(F_{t,0}(y)\), \(y\in B_L(x)\), has column rank \(|G_t|\). Applying to these rows the linear combinations giving \(A_{g'} h_x\) produces the identity matrix by (TG1). Thus the starting Gram matrix on this ball is positive definite. Linearity here is in the algebraic Fourier sequence space. One can use standard Hermitian adjoints for the resulting finite scalar matrices.

In the graph with levels \(0,\ldots,R\), charge the vertex \((k,y)\) and the edge from \((k,y)\) to \((k+1,z)\) by
\[
 \begin{aligned}
 Q_{t,k}(y)&=\pi_y F_{t,-k}(y)^* F_{t,k}(y),\\
 I_{t,k}(y,z)&=\pi_y P(y,z) F_{t,-k}(y)^* F_{t,k+1}(z).
 \end{aligned}
\]
The outgoing sum is \(Q_{t,k}(y)\). Detailed balance and \(P F_{t,-k}=F_{t,-k-1}\) make the incoming sum \(Q_{t,k+1}(z)\). There is no positivity assumption at an intermediate layer. At level zero all charges are positive semidefinite. Each edge matrix has rank at most one.

For any finite vertex set of this layered graph containing \(\{0\}\times B_L(x)\) and missing level \(R\), sum the divergence over it. The result on the source side is positive definite of rank \(|G_t|\), since all additional level-zero terms are positive semidefinite. The signed sum over the edges of its cut therefore needs at least \(|G_t|\) nonzero matrices. Take the \(R\) sets
\[
        \{(k,y):\max(k,\operatorname{dist}(y,B_L(x)))\le j\},
                         \qquad 0\le j<R .
\]
The maximum changes by at most one on an edge. The cuts are thus edge disjoint, and all their endpoints project inside \(B_{L+R}(x)\). We have at least \(R|G_t|\) different nonzero edges for each slice.

A nonzero matrix marks \(\alpha=t-k\) at \(y\) and \(\beta=t+k+1\) at \(z\). This ordered pair determines \(k=(\beta-\alpha-1)/2\) and \(t=(\beta+\alpha-1)/2\). No ordered physical edge with those marks has been counted twice, even across different slices. Summing proves the first inequality in (TG2). The second follows from \(M_y M_z\le (M_y^2+M_z^2)/2\) and the symmetric support bound. Euclidean packing proves the final assertion. \(\square\)

For the arrays of [CE](compact_equality.md), a single functional \(\lambda\) isolating the root label on the requisite finite list suffices by taking
\[
              \lambda_g(h)=\lambda((X^w T_v)^{-1}h).
\]
Then \(F_{t,k}(y)_g=\lambda(A_{b+k,v,w}^{-1}h_y)\). A root functional meeting all these requirements exists by KF applied to the finite list of differences of the formal monomials, including the identity. Consequently (TG2) applies to the actual occupied labels of that array in a group ball of radius \(O_d(R)\), after projection to \(b+\varphi(v,w)\). The extra independence test is only needed for this single-functional formulation.

## 3. A conclusion on row spans with no selected functionals

Use now the rectangular family with a common list of transverse labels at every time in an interval of length \(R+1\). This can be obtained directly by placing the extra idle letters **after** the nonidle word in the operator action. Left multiplication by \(U^j\) increases \(b\) by \(j\) and leaves \(v,w\) unchanged. Thus one may take \(b\in I=\{L-R,\ldots,L\}\) and a common independent transverse family of size \(q\ge c R^{3d}\), namely the family of [CB](compact_sharp_cuts.md) shortened to length \(L-R\) by omitting the \(R\) optional initial idle letters. Keep the independent root through \(|j|\le L\) as above. Define
\[
                  W_{\ne0}=\sum_{0<|j|\le R} U^j W_0 .
\]
Give every \(y\in B_{L+R}(x)\) an arbitrary allowed set \(H_y\subset I+[-R,R]_{\mathbb Z}\) of times. Form the span of the forbidden rows
\[
   V_{\rm off}=\operatorname{span}
      \{U^{-a}h_y:y\in B_{L+R}(x),\
                        a\in (I+[-R,R]_{\mathbb Z})\setminus H_y\}.
\]
There is the following estimate on the dimension of the remaining quotient.
\[
 \begin{split}
 r&=\dim W_0/\big(W_0\cap(V_{\rm off}+W_{\ne0})\big),\\
 R(R+1) r
 &\le\sum_{\substack{y,z\in B_{L+R}(x)\\P(y,z)>0}}
       \#\{(a,a')\in H_y\times H_z:
                              a'-a\in\{1,3,\ldots,2R-1\}\}.
                                                            \tag{TG3}
 \end{split}
\]
To see this, take a single linear map \(\Lambda\) onto \(\mathbb C^r\) from \(W_0\) inducing that quotient, zero on the other two spaces and extended to all sequences. In the matrix argument use \(F_{b,k}(y)=\Lambda(U^{-b-k}h_y)\) for \(b\in I\). The matrix at layer zero has rank \(r\) on \(B_L(x)\) since that ball spans \(U^b W_0\) for every \(b\). Nonzero edges mark only the allowed pairs. This proves (TG3). The same argument works even if \(W_{\ne0}\) is omitted in the definition of \(r\), giving the stronger estimate with \(r=\dim W_0/(W_0\cap V_{\rm off})\).

In dimension \(m=3d+1\), if \(\max_y |H_y|\le K\), the loss of transverse rank outside the forbidden-row span is at most \(C K^2 R^{m-2}\). Compared with \(q\ge cR^{m-1}\), the fractional loss is \(O(K^2/R)\). In particular after arbitrary deletion of \(o(\sqrt R)\) times **at each individual site**, the remaining shifted rows still span all but an \(o(1)\) fraction of the independent transverse root space, in the sense of intersection dimension. The deleted times may be chosen after seeing the rows. This is a restriction on the actual row family without an assumed monomial expansion.

## 4. A quantitative alternative for coefficients with small tails

Consider any finite-dimensional vector-valued solution \(P F_{j+1}=F_j\) on the required site and time ranges. Let \(I\) be any finite integer interval and \(I'=I+[-R,R]_{\mathbb Z}\). For any \(\alpha\in\mathbb R\), set \(G_j=e^{-\alpha j}F_j\) and
\[
 E_{\rm in}=\sum_{y\in B_L(x)}\pi_y\sum_{b\in I}\|G_b(y)\|^2,\qquad
 E_{\rm out}=\sum_{y\in B_{L+R}(x)}\pi_y\sum_{a\in I'}\|G_a(y)\|^2 .
\]
Taking traces of the same divergence identities and estimating absolute values on each cut gives
\[
 R E_{\rm in}
 \ \le\ e^\alpha\sum_{y\in B_{L+R}(x)}\pi_y
                     \left(\sum_{a\in I'}\|G_a(y)\|\right)^2 .     \tag{TG4}
\]
Indeed multiply the identity for each starting time \(b\) by \(e^{-2\alpha b}\). Each ordered edge contributes at most \(e^\alpha\pi_y P(y,z)\|G_{b-k}(y)\|\|G_{b+k+1}(z)\|\). Again the marked times determine \(b,k\). Sum over all ordered pairs of times to bound this from above, then use stationarity and the inequality \(2uv\le u^2+v^2\).

If \(E_{\rm out}\le C E_{\rm in}\) with \(E_{\rm in}>0\), at some site the squared \(\ell^1\)-to-\(\ell^2\) ratio of the time norms on \(I'\) is at least \(R e^{-\alpha}/C\). This remains meaningful with every coefficient nonzero. Conversely small ratios force growth of the outer energy. There is no general bounded doubling ratio for the algebraic test functionals in Sections 1–3. Equation (TG4) alone cannot impose one.
