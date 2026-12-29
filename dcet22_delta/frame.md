# Normalized packet coordinates and a diagonal obstruction

This is a partial result on removing (DC1) in [DC](../dcet22/depth_compact.md). The mark is denoted by \(g\). The difficulty below concerns scalar estimates on the extracted packet rows. The example does not disprove compactness for smooth comparisons at growing depth.

## 1. Normalizing the support groups

Fix a finite spectral patch and use the grouping by bounded feature supports in [HR §2](../dcet22/hom_relation.md). Use symmetric counting coordinates \(w_{xP}\) for the projected evaluation rows at a packet \(P\). In each group write the frame operator on its range as \(\sum_a s_a^2 u_a u_a^*\), with \(0<s_a\le1\) and the \(u_a\) orthonormal within that group. The ordinary Parseval vectors in this group are \(v_a=s_a u_a\). The inverse \(s_a^{-1}\) in the usual compressed row can be avoided for the marked estimates.

Keep the ordinary frame slots \([a,\lambda]\) of MP. Adjoin auxiliary slots \((a,\lambda)\) synthesizing \(\Pi_\lambda u_a\), omitting zero projections. Write \(b_a=\sum_\lambda [a,\lambda]\), \(e_a=\sum_\lambda (a,\lambda)\). These sums use uniformly boundedly many slots. With sums restricted to the group containing \(x\), put
\[
 q'_x=\sum_a\langle u_a,w_{xP}\rangle e_a .
\]
Its synthesis is \(w_{xP}\), and \(\|q'_x\|_1\le C\|w_{xP}\|\), with a constant depending just on the support bound. In the enlarged formal space one has
\[
 \sum_x q'_x w_{xP}^*=\sum_a s_a^2 e_a u_a^*\equiv
       \sum_a b_a v_a^*=R_P,\qquad
 \sum_x q'_x(q'_x)^*=\sum_a s_a^2 e_a e_a^*
       \equiv\sum_a b_a b_a^*=G_P .
\]
Indeed \(b_a-s_a e_a\) is itself a uniformly short null, and the tensor difference factors as a sum with this null in either leg. All costs are polynomial in the packet height. The auxiliary slots may be kept through the positive covariance completion of [MP §4](../dcet22/lead_packets.md), taking the same \(G=BB^*\) and enlarging the synthesis \(V\). The relations \(VB=U,\ VGV^*=I\) persist. The added slots have norm at most one, bounded feature support and polynomial count. The singleton reserve, feature anchors and heat estimates of MP therefore work unchanged. There is no reason to eliminate an auxiliary coordinate by dividing by its \(s_a\).

Consequently an estimate of the form
\[
             \sum_x |g(x)|^2\|w_{xP}\|^2\le C e^{C h_P}
\]
would suffice for the marked selector estimates even with arbitrarily small group eigenvalues. One may also use this construction patchwise before taking limits. Pad the groups by labels fixed by their support sets, retaining the auxiliary slots even at a limiting zero \(s_a\). The short relations pass to limits with the same bounded coefficients.

## 2. What the initial diagonal estimates alone cannot supply

For \(q>1\) take a symmetric four-atom random variable \(g\) with
\[
   g^2=1+q\quad\text{with probability }(1+q^2)^{-1},
   \qquad g^2=1-1/q\quad\text{otherwise}.
\]
Both signs have equal probabilities on each pair. Put \(h=g^2-1\). Then \(1,g,h\) are orthonormal and \(E g^4=2\). With \(\Pi\) expectation, the reversible positive semidefinite stochastic step
\[
                 S=\rho I+(1-\rho)\Pi,\qquad 0<\rho<1,
\]
has a fixed gap, degree at most four, \(Sg=\rho g,\ Sh=\rho h,\ S g^2=1+\rho h\). Thus \(h\) is already reached by one propagated multiplication from \(g\). In particular the fourth-moment and Jensen bounds of DC hold uniformly. The compression of the mark to these three orthonormal directions is exactly
\[
          \begin{pmatrix}0&1&0\\1&0&1\\0&1&0\end{pmatrix}.
\]
Nevertheless on the single reached column \(h\) the absolute diagonal and squared diagonal costs satisfy
\[
       E(|g|h^2)\ge \frac{q^2\sqrt{1+q}}{1+q^2},\qquad
       E(g^2h^2)\ge\frac{q^2(1+q)}{1+q^2}.
\]
Both diverge. Any normalized-coordinate estimate with uniformly bounded slot norms must see at least these costs, since synthesis bounds the norm of the physical row by the coefficient one-norm. Signed compression alone cancels the two large signs. The example also has identical positive-gap scalar records through four observations as \(q\) varies, since expanding each power of \(S\) into \(I,\Pi\) leaves only moments through order four.

This obstruction applies to a proof using only the initial fourth record, bounded compressed multiplier, reached second-order directions and stochasticity. In this example \(\|S(gh)\|_2=\rho\|gh\|_2\) diverges, so it does not satisfy the higher-depth uniform estimates of a fixed smooth record. A successful argument may exploit those estimates or the extra smooth spectral relations. No removal of (DC1) is asserted here.
