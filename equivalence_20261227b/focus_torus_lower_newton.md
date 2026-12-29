# Convex support including the commutator coordinates

This supplement to [FC](focus_torus_lower_coordinates.md) gives a way to follow the entire convex hull of a scalar polynomial in overlapping rank-one charts. A lexicographic leading exponent alone loses most of this information.

## 1. Exact product formula

In logarithmic coordinates \(x=(b,v,z)\), \(z=w-bv/2\), the group product is
\[
             x*y=x+y+\tfrac12[x,y],\qquad
             [x,y]=(0,0,b_y v_x-b_x v_y).
\]
Write \(N(p)\) for the ordinary Euclidean convex hull of the logarithms of the support labels of a nonzero twisted Laurent polynomial \(p\). Define \(K\circ L\) for convex bodies to be the convex hull of \(x*y\) for \(x\in K,\ y\in L\).

**Lemma FN.** For arbitrary nonzero polynomials one has
\[
                              N(pq)=N(p)\circ N(q).
                         \tag{FN1}
\]
This identity includes the center and allows arbitrary nonzero twisting scalars.

Indeed the product in logarithmic coordinates is affine separately in each variable, so the right-hand side is the convex hull of products from the finite support lists. If two distinct pairs produce one vertex \(z\) of that hull, write \(g_1h_1=g_2h_2=k\) for their products in group coordinates. Both mixed products \(g_1h_2\), \(g_2h_1\) occur in the list before collecting terms. They are \(u k,u^{-1} k\), where \(u=g_1g_2^{-1}\ne1\). Their logarithms are distinct with midpoint \(\log k\), by the product formula. This contradicts extremality. Each vertex therefore has just one contributing pair and survives with nonzero coefficient. This proves (FN1). The same argument applies to exposed faces by restricting to the contributing pairs.

## 2. Local oscillation and the first variation

Normalize a polynomial representation at a global scale \(R\) by applying \(\delta_{1/R}\) to its Newton bodies. Consider two nonzero polynomials \(u,v\) with normalized bodies in a fixed compact set. Suppose
\[
                       p u=q v,\qquad
               p,q\ne0,\qquad p,q\in\mathcal A_r,\quad 1\le r\le R .
                         \tag{FN2}
\]
Put \(h=r/R\). Denote the normalized bodies of \(u,v,p,q\) by \(K,L,P,Q\) respectively. The horizontal coordinates of \(P,Q\) are \(O(h)\) and their central coordinates are \(O(h^2)\). Consequently
\[
              P\circ K=Q\circ L,\qquad d_{\rm Haus}(K,L)\le C h
                         \tag{FN3}
\]
in ordinary Euclidean logarithmic coordinates. In fact \(P\circ K\) differs from \(K\) by at most \(C h\) in both Hausdorff directions, by comparison of \(x*y\) to \(y\). The same holds with \(Q,L\).

Let \(\lambda\) be a real linear functional on the full Lie algebra, and \(H_B\) the support function of a convex body \(B\). Suppose along a sequence \(h\to0\) that \(K\to K_0\) and that \(\lambda\) exposes a unique point \(y_0\in K_0\). For a horizontal vector \(a=(b,v,0)\) put
\[
                     \beta(a)=\lambda(a+\tfrac12[a,y_0]).
\]
If \(P_{\rm hor},Q_{\rm hor}\) denote horizontal projections, then
\[
                 H_L(\lambda)-H_K(\lambda)
                       =H_{P_{\rm hor}}(\beta)-H_{Q_{\rm hor}}(\beta)
                                  +o(h).
                        \tag{FN4}
\]
Indeed the maximizers \(x\in P,y\in K\) of \(\lambda(x*y)\) have \(y\to y_0\) by compactness, uniform smallness of \(x\) and uniqueness. The term involving \(x\) equals \(\beta(x_{\rm hor})+o(h)\). This gives the upper estimate
\[
              H_{P\circ K}(\lambda)\le H_K(\lambda)
                                      +H_{P_{\rm hor}}(\beta)+o(h).
\]
Taking \(y\) maximizing \(\lambda\) on \(K\) and \(x\) maximizing the horizontal term gives the reverse estimate. By (FN3) the same proof works for \(Q,L\) with the very same \(y_0,\beta\). Subtracting proves (FN4).

In a one-anchor local chart with the coefficient radius bounds of FC, (FN2) holds for any two nonzero rows in the same local chart whenever the larger polynomial map respects the requisite relations. Indeed (FC2) gives the two rows as \(a b_1,c b_1\) with \(a,c\) of radius \(O(r)\). A common left multiple of \(a,c\) of radius \(O(r)\) exists by [FC, Section 3](focus_torus_lower_coordinates.md), and the larger map preserves that relation. Thus (FN4) is a directional constraint even on broad supports at the larger scale. It does not imply that the body has positive volume or that a particular exposed point transports through a prescribed sequence of letters.
