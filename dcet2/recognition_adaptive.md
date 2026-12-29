# A local refinement of the smooth placement estimate

**Theorem RA.** The conclusion of [AP](audit_placement.md) holds for
\[
   \sup_x|B(x,r)|\le
      C\,\frac{r^k}{(\log r)^{k+1}(\log\log r)^B},\qquad
                B>1+(1+\log_2 5)k .
\]
This proof uses the smooth density, interpolation and rounding of AP Sections 4–7. I checked the identity (AP2) by conditioning on the first uniform in the density series, and (AP3) by summing the \(O(2^{-2j})\) interpolation error over \(O(2^j)\) active tents after weighting by \(2^{j/2}\). Its reconstruction costs are uniformly summable on the monitored grid. The only change needed is the random field used for the large-volume centers.

Choose \(\epsilon,\eta>0,\ 1/2<\theta<1\) as in AP, with
\[
 D=5+2\epsilon,\quad p=\log D/\log(1/\theta),\quad
              q=B-k(1+\eta+p)>1+2\eta .
\]
Put \(L=\log s,\ R=2^s,\ r=R/2,\ \delta=(s L^{1+\eta})^{-1}\).
Use the smaller radius \(H_0=R s L^{1+\eta}\) in AP. Keep the list \(a_i=D^i H_0\) through \(i=J+1\), \(J=\lceil\log(3L)/\log(1/\theta)\rceil\). For large \(s\) the growth bound implies
\[
                V_x(20a_{J+1})\le V_*:=C_1 R^k/(s L^q)
\]
uniformly on any finite subset with the ambient metric. Assign every dense point, defined by \(V_x(H_0)\ge V_*/s^3\), its radius \(a_i\) and stratum \(l\) exactly as in AP Section 5. In particular (AP5) holds.

Define the local cost
\[
       \Lambda(x)=\min\{1+3L,\ 1+\log(V_x(20a_{J+1})/V_x(H_0/32))\}.
\]
For each dyadic \(j=1,2,4,\ldots\) through the first one at least \(1+3L\), let \(E_j=\{x:\Lambda(x)\le j\}\). Independently for this threshold, repeat the net construction of AP using only dense points in \(E_j\). The same per-stratum color and support bounds apply. In any one stratum the number of centers within \((2+\epsilon)a_i\) of a point is at most \(e^j\) when \(j<1+3L\). Indeed their disjoint balls of radius \(a_i\) each contain at least an \(e^{-j}\) fraction of the whole union by the definition at the center, since the union is inside its \(20a_{J+1}\)-ball. At the final threshold the original bound \(s^3\) for all batches applies.

Use independent seed lists at every threshold. Form the maximum field
\[
 W_j(x)=\max\left\{U_{*,j}(x)-(2+\epsilon/4)c A_j-2,\
                  \max_z(T_{j,z}-c A_j d(x,z)/a_z)\right\},
\]
with \(c\ge4/\epsilon\), \(A_j=C_2(j+\log L)\) and \(C_2\) a fixed sufficiently large constant. Here \(U_{*,j}\) is an independent [RP1](recognition_placement.md) uniform field at radius \(H_0/16\), and \(T_{j,z}\) are rate-one exponentials truncated at \(A_j\). As in AP, no center beyond \((2+\epsilon)a_z\) contributes. The number visible at any point is at most \(O((J+1)L)e^j\) for the smaller thresholds and \(s^3\) at the last. Hence it is at most \(e^{A_j}-1\) for large \(s\). By the product derivative estimate in AP6 the density of \(W_j(x)\) is at most three. Its unconditional distribution function gives a uniform field whose pathwise Lipschitz bound for \(x,y\) is
\[
           C\big(j+\log L+\lambda_{H_0/16}(x)+\lambda_{H_0/16}(y)\big)/H_0
\]
with the notation of RP1.

Combine the threshold fields by the collars in RP1, now with radii \(t_j=\epsilon H_0(1-1/j)/8\) around \(E_j\). At most two weights are nonzero, each active threshold is at most \(2\Lambda(x)\), and the same weight-difference proof followed by the unconditional distribution transform gives a uniform variable. Use independent copies in all coordinates. A point \(x\) with \(V_x(H_0/2)\ge V_*/s^3\) uses no residual seed. Indeed for any active threshold it has a neighbor \(y\in E_j\) within \(\epsilon H_0/8\). This \(y\) is dense, so a chosen center of its stratum is within \(2a_i\) of \(y\) and hence within \((2+\epsilon/8)a_i\) of \(x\). The shifted residual term cannot win there.

The total pairwise Lipschitz cost of the displacement at level \(s\) is bounded by
\[
 C\frac{\Lambda(x)+\Lambda(y)+\log L+
               \lambda_{H_0/16}(x)+\lambda_{H_0/16}(y)}
          {s L^{1+\eta}}.
\]
The \(\lambda\)-terms are summable by (RP3). For \(\Lambda\), the radius intervals \([H_0/32,20a_{J+1}]\) through index \(m\) have overlap \(O(1+\log\log m)\), since \(H_0\) grows at least dyadically and \(a_{J+1}/H_0\le C(\log m)^p\). The total unweighted local cost is thus \(O(m(1+\log\log m))\) uniformly by the log-volume increments. Grouping indices dyadically gives a convergent series, bounded by \(C\sum_{n\ge2}(1+\log n)n^{-1-\eta}\).

Finally process the center batches separately at each threshold. All marginal transformations and collar weights are fixed, so a vertex still sees at most one seed of the current batch. Formula (AP8) acquires at most a factor \(O(1+\log L)\) from the number of thresholds. The resulting discrepancy \(O(V_*(1+\log L)^2)\) is \(o(\delta R^k)\). The only remaining random vertices have \(V_x(H_0/2)<V_*/s^3\), and their combined residual dependence radius is at most \(H_0/8\). Hence the coloring, concentration and local lemma of (AP9) go through with the same exponent \(s^2 L^{q-2-2\eta}\). The final smooth cap interpolation and integer placement of AP Section 7 apply unchanged. \(\square\)
