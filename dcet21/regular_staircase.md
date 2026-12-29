# RW. A one-sided central inequality permits dyadic singularities

## 1. The geometric question

Consider the group in [NT](../equivalence_20261227b/next_transport.md), with integer coordinates \(b\in\mathbb Z\), \(v,w\in\mathbb Z^d\) and a right-invariant Carnot distance, so the distance between \((b,v,w)\) and \((b',v',w')\) is comparable to
\[
              |b'-b|+|v'-v|+\sqrt{|w'-w-b(v'-v)|}.
\]
It has homogeneous dimension \(m=3d+1\). The forward letters \(s_\nu=(1,\nu,\nu)\), \(\nu=0,\pm e_j\), act by left multiplication. The horizontal increments are \((1,\nu)\) and the central increment is \((b+1)\nu\).

One might seek a contradiction from the following geometric relaxation of the local Laurent equations. Each physical site has a horizontal label and two central marks \(w^-,w^+\). Both horizontal coordinates advance by exactly the indicated letters along a prescribed path. At each step the upper central mark advances by at least the indicated increment and the lower mark by at most that increment. Over every physical radius-\(r\) ball the pairs of group marks can be covered by a bounded number of product balls of radius \(Cr\). Many paths with any common prescribed sequence can be taken simultaneously, with uniformly bounded multiplicity at each step.

**Theorem RW.** All these properties hold simultaneously, with componentwise central inequalities, on a full-dimensional cone of the Euclidean integer lattice \(\mathbb Z^m\). The cone contains balls of every radius and is invariant under all forward paths. Its graph has uniform two-sided order \(r^m\) for \(r\ge1\). The mark inequalities hold along every forward edge. Both horizontal coordinates are literal coordinate projections and the starting path sets may be entire graph balls, with multiplicity one at every time.

There is a separate version on the entire lattice with a single upper mark, or a single lower mark. The construction exhibits a limitation on arguments using one-sided transport. It provides no Laurent representation, no independent word vectors and no compact-error comparison.

## 2. Construction on the cone

Use physical coordinates \((b,v,u)\) with \(u\in\mathbb Z^{2d}\), and impose \(b\ge\|v\|_\infty\). Use bounded-length undirected edges underlying the increments
\[
        (1,\nu,\eta),\qquad \nu\in\{0,\pm e_j\},\qquad
                   \eta\in\{0,\pm e_k\}\subset\mathbb Z^{2d},
\]
where notation involving \(e_k\) denotes all coordinate directions of the indicated space. They preserve the cone. One may also use only \(\eta=0\) or only \(\nu=0\) at a given step with the other coordinate arbitrary in its allowed list. The graph is connected, since moving forward far enough permits adjustment of all the other coordinates and the remaining time by steps with \(\nu=\eta=0\). Every radius-\(r\) graph ball has \(\gtrsim r^m\) distinct forward endpoints at lengths in \([r/2,r]\) by varying \(v,u\) in small fixed fractions of the coordinate box of side \(r\). The upper bound is Euclidean packing. For a common letter sequence choose \(\eta=0\) each time. These translations are injective even on the entire cone.

For one angular coordinate \(v_j\) put \(p=b+v_j\), \(q=b-v_j\), so \(p,q\ge0\). They are nondecreasing on every forward step. At level \(k\ge0\), replace both coordinates by the lower multiples \(p_k,q_k\) of \(2^k\). Write
\[
              b_k=(p_k+q_k)/2,\qquad v_k=(p_k-q_k)/2 .
\]
Use this notation locally for this pair of coordinates. Starting with \(b_k=v_k=0\) at large \(k\), define the dyadic sum
\[
         H_j(b,v_j)=\sum_{k\ge0} b_{k+1}(v_k-v_{k+1}).
\]
The sum has only finitely many nonzero terms, all integers since \(b_{k+1}\) and both angular endpoints are integers. If two points have the same \(p_k,q_k\), put \(s=2^k\). The higher terms agree and
\[
       |H_j'-H_j-b(v'_j-v_j)|\le C_0 s^2 .                       \tag{RW1}
\]
Indeed each path from \((b_k,v_k)\) to the endpoint has total angular variation at most \(s\), and all its base values differ from the original \(b\) by at most \(2s\). The two path errors give (RW1), say with \(C_0=4\).

For a nonnegative integer \(x\) define a staircase
\[
                   D(x)=\sum_{k\ge0}4^k\lfloor x/2^k\rfloor .
\]
If \(x,x'\) have the same lower multiple at scale \(s=2^k\), then
\[
             |D(x')-D(x)|\le
                    \sum_{l<k}4^l 2^{k-l}\le s^2 .
\]
If instead \(x'\ge x\) crosses a wall at scale \(2^j\), the increase is at least \(4^j\). Put
\[
            w_j^\pm=H_j\pm C_1(D(p)+D(q))
\]
for a fixed large integer \(C_1\). Take any forward edge, and let \(k\ge1\) be the first level at which both rounded coordinates agree across this edge. Such a level exists since the coordinates are nonnegative. At least one of \(p,q\) crosses a wall at level \(k-1\), and neither decreases. Thus the total correction grows by at least \(C_1 4^{k-1}\). With \(C_1\ge4(C_0+1)\), (RW1) and \(|\nu_j|\le1\) imply
\[
                  w_j^{+\,\prime}\ge w_j^++(b+1)\nu_j,
        \qquad    w_j^{-\,\prime}\le w_j^-+(b+1)\nu_j .          \tag{RW2}
\]
Moreover \(w_j^-\le w_j^+\) throughout the cone.

In a physical ball of radius \(r\ge1\) choose a dyadic \(s\) in \([8r,16r)\). Each of the \(2d\) variables \(b\pm v_j\) has range at most \(4r\). There are at most \(2^{2d}\) combinations of their rounded values at scale \(s\). On each class (RW1) and the staircase bound give a common \(O_d(r^2)\) bound on the corrected central differences for both signs. Thus the joint mark set has the required product ball cover. Extra physical coordinates \(u\) make no change to this estimate.

## 3. Global construction with one extreme

To avoid a distinguished infinite wall of the standard dyadic grid on \(\mathbb Z\), choose a nested grid whose scale-\(2^k\) walls have residue
\[
                   a_k=\sum_{\substack{0\le i<k\\i\ {\rm even}}}2^i
                                       \pmod{2^k}.
\]
Both \(a_k\) and \(2^k-a_k\) tend to infinity. Therefore any two integers eventually lie in a common dyadic interval. Round each \(x\) down to \(a_k+2^k\lfloor(x-a_k)/2^k\rfloor\), with \(a_0=0\). Define \(b_k,v_k\) as before and use
\[
      \widetilde D(x)=\sum_{k\ge0}4^k
          \left(\left\lfloor\frac{x-a_k}{2^k}\right\rfloor
                      -\left\lfloor\frac{-a_k}{2^k}\right\rfloor\right).
\]
These sums are again finite at every integer. For sufficiently large \(k\), both \(p,q\) round to the same lower endpoint, hence \(v_k=0\), so \(H_j\) with the new rounding is also well-defined. The differences satisfy the same estimates. Formula (RW2) holds on the whole lattice for both formulas separately. The two formulas now need not obey \(w^-\le w^+\) globally. Any prescribed finite region can have that ordering restored by adding opposite constants. The simultaneous ordering and all forward paths on one infinite domain are already supplied by Section 2.

The phenomenon is supported by crossing large grid walls. Although each radius-\(r\) ball needs only boundedly many balls of radius \(O(r)\) to cover its marks, there is no uniform control on the central distance between the different classes. A proof using paths continuous in the product Carnot metric must justify that continuity by further information.
