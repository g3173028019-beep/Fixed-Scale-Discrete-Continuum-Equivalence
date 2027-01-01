# Entropy zero, infinite HausLip in finite topological dimension

For a continuous map \(T\) of a compact metrizable space \(X\), [Roth and Roth, §2](https://arxiv.org/abs/1807.01196) consider
\[
  \operatorname{HausLip}(X,T)=
           \inf_{d}\dim_H(X,d)\log^+\operatorname{Lip}_d(T).
\]
The infimum uses compatible metrics for which \(T\) is Lipschitz and the Hausdorff dimension is finite. It is infinite if there is no such metric. They ask in particular whether strict inequality over topological entropy can occur on an interval.

**Theorem C1.** There is a \(1/2\)-Hölder surjection of the Euclidean square onto itself with every point eventually fixed, yet HausLip infinite. There is also such a continuous surjection on a path-connected, one-dimensional compact planar space with every point eventually reaching a single fixed point. Both have entropy zero. The same mechanism gives any prescribed finite positive entropy after adjoining suitable independent dynamics. The one-dimensional compactum is a fan.

## 1. A metric-independent obstruction

Suppose that for arbitrarily large \(N\) there are compact layers \(E_N,\ldots,E_1\subset X\) with \(T(E_i)\subseteq E_{i-1}\) for \(2\le i\le N\). In \(E_i\) choose disjoint nonempty closed sets \(A_i,B_i\). Assume that each point of \(E_{i-1}\) has a connected set of preimages in \(E_i\) meeting **both** \(A_i\) and \(B_i\), and that a connected subset of \(E_1\) meets both its designated sets.

In an arbitrary compatible metric \(d\) making \(T\) Lipschitz, put
\[
        g_i(x)=\frac{d(x,A_i)}{d(x,A_i)+d(x,B_i)} .
\]
This is Lipschitz since the denominator is bounded below by \(d(A_i,B_i)>0\). It takes all values of \([0,1]\) on every designated connected set. Consequently
\[
 x\longmapsto \left(g_N(x),g_{N-1}(Tx),\ldots,g_1(T^{N-1}x)\right)
                    \quad (x\in E_N)                               \tag{C1}
\]
is Lipschitz **onto** the \(N\)-cube. Indeed choose a point of \(E_1\) realizing the last coordinate. Move backwards one layer at a time, prescribing the next coordinate on a connected set of preimages of the already chosen point. Thus \(\dim_H(X,d)\ge N\). Neither the Lipschitz constants of the \(g_i\) nor the separations of \(A_i,B_i\) need be uniform in \(N\). This proves the obstruction.

The construction makes no claim of independent positive-scale orbit choices at an asymptotic frequency. It realizes arbitrarily many independent real coordinates on arbitrarily long **finite** orbit segments. Lipschitz regularity would impose each finite dimension bound simultaneously on the underlying metric.

## 2. A continuous surjection of the square

Use \(X=[0,1]^2\) and the strips
\[
                 E_i=[2^{-i},2^{1-i}]\times[0,1],\qquad i\ge1 .
\]
For \(i\ge2\), write \(a_i=2^{-i}\) and \(\delta_i=2a_i\). Construct a continuous path \(p_i:[0,1]\to E_{i-1}\) onto the entire preceding strip, with the second coordinate of \(p_i(y)\) differing from \(y\) by at most \(\delta_i\). Partition the parameter interval into \(1/\delta_i\) equal pieces. On each use a scaled square-filling path for the corresponding horizontal slice of \(E_{i-1}\), with initial and final points its lower and upper left corners. They concatenate continuously.

For completeness a \(1/2\)-Hölder square-filling path with those endpoints is given by swapping coordinates of the solution \(P\) of
\[
 P((k+t)/4)=S_k(P(t)),\qquad
 \begin{aligned}
 S_0(x,y)&=(y/2,x/2),& S_1(x,y)&=(x/2,1/2+y/2),\\
 S_2(x,y)&=(1/2+x/2,1/2+y/2),&
 S_3(x,y)&=(1-y/2,1/2-x/2).
 \end{aligned}
\]
The recursion is a contraction on continuous paths with endpoints \((0,0),(1,0)\), since successive rescaled endpoints agree. Its image meets every nested sequence of prescribed dyadic squares, by composing the similarities and using the corresponding nested parameter intervals. An interval of length at most \(4^{-j}\) lies in at most two adjacent parameter cells of that scale, hence has image diameter at most \(2\sqrt 2\,2^{-j}\). Thus the required Hölder bound follows. The paths \(p_i\) have a common \(1/2\)-Hölder bound. For distances at most \(\delta_i\), use at most two scaled path pieces. For larger distances the width of the strip and the vertical displacement bound give a constant times the parameter distance.

Write \(x=2^{-i}(1+t)\), \(0\le t\le1\), in \(E_i\). Let \(\beta\) be a piecewise linear function into \([0,1]\) equal to zero at the endpoints and one on \([1/3,2/3]\). Set
\[
 T(x,y)=(1-\beta(t))(2x,y)+\beta(t)p_i(y)
                              \qquad ((x,y)\in E_i,\ i\ge2).
\]
On \(E_1\) use \(T(x,y)=(1,y)\), and put \(T(0,y)=(0,y)\). The formulas coincide on all seams. Continuity at the limiting edge follows since the first coordinate on \(E_i\) is at most \(2^{2-i}\) and the vertical change at most \(\delta_i\). For fixed \(y\), \(T\) is uniformly Lipschitz in \(x\), because \(|p_i(y)-(2x,y)|=O(a_i)\) compensates for the factor \(1/a_i\) in the slope of the cutoff. The uniform bounds glue across all seams. For fixed \(x\) the common \(1/2\)-Hölder estimate in \(y\) applies. This proves joint \(1/2\)-Hölder regularity. Convexity gives \(T(E_i)\subset E_{i-1}\), and the middle third maps onto all of \(E_{i-1}\). Together with the fixed left edge this proves surjectivity.

For every target point in \(E_{i-1}\), choose \(y\) attaining it under \(p_i\). The entire horizontal middle-third segment at this \(y\) is in its preimage. Take \(A_i,B_i\) to be the two vertical edges of the middle third, also for \(i=1\). The obstruction (C1) applies. Every orbit off the left edge reaches the right edge in finitely many steps. For any invariant probability the entropy is zero, since it is supported on the fixed set. Indeed the increasing sets \(T^{-n}\operatorname{Fix}(T)\) cover \(X\) and all have the same mass. The variational principle gives zero topological entropy.

One can also obtain positive finite entropy on the **same square**. For \(q\ge2\) integral let \(g\) be the continuous sawtooth on \([0,1]\) with \(q\) full affine branches of slopes \(\pm q\), starting at zero. Replace only the formula on \(E_1\) by
\[
                  T(x,y)=(1,(2-2x)y+(2x-1)g(y)).
\]
This preserves the seam, surjectivity, regularity and all preimage layers. Every invariant probability is supported on the two vertical edges by the same increasing-preimages argument. The right edge has entropy \(\log q\), by its Lipschitz upper bound and the independent uniform branch process of Lebesgue measure. Thus \(h_{\rm top}(T)=\log q\), still with infinite HausLip.

## 3. A path-connected example of covering dimension one

Use a Cantor set \(C\) and the compact fan
\[
          F=(C\times[0,1])/(C\times\{0\}),\qquad o=[c,0].
\]
There is a continuous surjection \(p:C\to F\). For example split the digits in \(\{0,1\}^{\mathbb N}\) into odd and even subsequences, use one to specify a Cantor element and one to specify a binary real, then take the quotient. The maps \(H_u([c,t])=[c,ut]\) contract the fan onto its apex as \(u\downarrow0\).

Place copies \(F_i\), \(i\ge1\), in disjoint angular sectors of the plane with a common apex \(o\), and with radial lengths \(2^{-i}\). Form their union \(X\). This is compact by the shrinking diameters and path connected by the radial segments. It has covering dimension exactly one. Away from the apex each fan is the countable union of closed truncated products \(C\times[1/k,1]\); the countable closed sum theorem gives the upper bound on \(X\), and a segment gives the lower bound. Equivalently, the planar realization has Hausdorff dimension one when the angular Cantor sets have upper box dimension zero, as one can arrange by superexponential digit scales.

For \(i\ge2\) map \([c,t]\in F_i\) into \(F_{i-1}\) by
\[
                          [c,t]\longmapsto H_{\min(1,2t)}(p(c)).
\]
Collapse \(F_1\) to \(o\). At the apex the formula is independent of \(c\), and the shrinking diameters guarantee continuity through the infinitely many sectors. Every \(F_{i-1}\) is covered by \(F_i\), giving surjectivity. Take as \(A_i,B_i\) the sections \(t=1/2,1\) in \(F_i\). Each required preimage includes a full radial segment joining the sections. All orbits eventually reach \(o\). This proves C1.

Taking a disjoint union with a finite-entropy shift changes the entropy to that of the shift and preserves the obstruction by restricting metrics. For arbitrary prescribed \(h>0\), let \(p_j/q_j\to h/\log 2\) from below with positive integers \(p_j,q_j\). A cyclic height-\(q_j\) tower with return map the \(p_j\)-th power of the two-sided binary shift has entropy \(p_j\log 2/q_j\), as is seen by taking its \(q_j\)-th power. Adjoin these disjoint compact towers accumulating at one fixed point, with diameters tending to zero. Their entropies have supremum \(h\), giving precisely \(h\) by the variational principle on the invariant pieces. This variant keeps covering dimension one, though it need not be connected.

## 4. Optimal regularity for the connected-preimage mechanism

If \(T\) is \(\alpha\)-Hölder in any compatible metric, \(0<\alpha\le1\), the layers of Section 1 satisfy
\[
             \dim_H E_i\ \ge\ 1+\alpha\dim_H E_{i-1}.             \tag{C2}
\]
Indeed for any \(z\in[0,1]\), the portion \(\{x\in E_i:g_i(x)=z\}\) maps onto \(E_{i-1}\). Take \(s<\dim_H E_{i-1}\), \(s>0\), and a sufficiently fine cover by compact pieces \(U_j\) of \(E_i\). For each \(z\) the images of the pieces with \(z\in g_i(U_j)\) cover \(E_{i-1}\), so the sum of \((\operatorname{diam}U_j)^{\alpha s}\) for those pieces is bounded below by a positive constant independent of \(z\), by the Hausdorff content bound at the image scale. Integrate in \(z\). Each piece is charged on a set of length at most \(\operatorname{Lip}(g_i)\operatorname{diam}U_j\), proving (C2). Each layer has dimension at least one by the connected sets. For arbitrarily long towers and \(\alpha<1\) this forces ambient Hausdorff dimension at least \(1/(1-\alpha)\). In the Euclidean square this method therefore requires \(\alpha\le1/2\), attained in Section 2. It is a threshold for the mechanism, not a general assertion for every square map.

## 5. Why truncating the tower does not give a finite strict gap

For any finite \(N\), retain just the first \(N\) layers of the fan example. The **least Hausdorff dimension among compatible metrics making the map Lipschitz is exactly \(N\)**, even though the covering dimension is one. Yet HausLip is zero for this truncation.

To attain the lower bound from (C1), use \(C=(\{0,1\}^{\mathbb N})^{\mathbb N}\) and choose the surjection explicitly as \(p(c)=[\sigma c,u(c_1)]\). Here \(\sigma\) drops the first row and \(u\) maps the binary row to its real binary value. In layer \(i\), metrize the first \(i-1\) rows separately by the ultrametric \(2^{-k}\) for a common prefix of length \(k\). Metrize the remaining array, enumerated in a fixed diagonal order relative to its first row, by \(2^{-k^2}\) for a common prefix of length \(k\). Use the maximum of these metrics, denoted \(\rho_i\). Then \(u(c_1)\) and the shift into \(\rho_{i-1}\) are Lipschitz for \(i\ge2\). The array tail has upper box dimension zero, since resolution \(2^{-j}\) costs at most \(2^{\lceil\sqrt j\rceil}\) cylinders. Thus \(\rho_i\) has upper box dimension at most \(i-1\).

On the cone use
\[
         d_i([c,t],[c',t'])=|t-t'|+\min(t,t')\rho_i(c,c').
\]
This is a compatible metric. For the triangle inequality, if the intermediate radius is below both endpoint radii, the radial detour compensates for the lost angular factor since \(\rho_i\le1\); otherwise apply the angular triangle inequality directly. The cone is a Lipschitz image of the product, of upper box dimension at most \(i\). The map to the next layer is Lipschitz. Its new radius is \(\min(1,2t)u(c_1)\), whose variation is at most \(2|t-t'|+2\min(t,t')\rho_i(c,c')\), and the shifted angular term is at most \(2\min(t,t')\rho_i(c,c')\). Glue the finitely many metrics by adding distances to the apex between distinct layers. The maximum layer bound gives \(\dim_H X\le N\), and the glued map is Lipschitz since every component map fixes the apex.

Finally \(T^N\) is constant, so replacing \(d\) by the bi-Lipschitz equivalent \(\max_{0\le j<N} d(T^j x,T^j y)\) makes \(T\) nonexpanding. Hence HausLip is zero. Even pairing this finite tower with a one-sided full shift on \(q\ge2\) symbols does not give a strict gap. In the max metric with shift distance \(e^{-u k}\) at common prefix length \(k\), the product has upper box dimension at most \(N+\log q/u\) and Lipschitz constant at most \(e^u\). Let \(u\downarrow0\) and use the entropy lower bound. Thus the examples establish strict inequality with infinite HausLip. The [dichotomy theorem](light.md) excludes a finite strict gap in general.
