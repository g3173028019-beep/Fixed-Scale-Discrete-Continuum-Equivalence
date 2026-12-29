# A spatially local criterion at and below the logarithmic threshold

The uniform growth exponent tests the largest ball at each scale, and its maximizer may change completely between scales. Here the Lipschitz costs can be summed separately at each center while retaining a global cap for the density errors. This yields a new sufficient criterion, including a height-dependent version. It gives sharp placement even when the **uniform** growth is of order \(R^n/\log^b R\) for any prescribed \(b>1\), including \(b=n\), \(b=n+1\) and \(1<b<n\). The [subdivision obstruction](../dcet2/placement_examples.md) shows why the spatial assumption matters in the latter range.

## 1. Varying the source radius point by point

Let \(Y\) be a finite metric space with minimum distance at least one and \(h:Y\to[1,\infty)\) be a 1-Lipschitz function, possibly the restriction of a function in a larger space. Write \(V_x\) for the ball counts on \(Y\). Suppose
\[
                        V_x(h(x)/2)\le W\qquad(x\in Y).
\]
Define the local cost
\[
                 \Lambda_h(x)=1+\log\frac{V_x(h(x)/2)}
                                                {V_x(h(x)/10^6)}.
\]
With the smooth cap of [PU](power_uniform.md) there is a choice of \(U:Y\to[0,1]^n\) for any \(D\subseteq Y\), \(f:Y\to\mathbb R^n\) and \(R>0\) satisfying
\[
 \begin{split}
 D_{R/2}(f+R U;D)&\le D_R(f;D)+C_n W/R^n ,\\
 \|U(x)-U(y)\|_\infty
       &\le C_n d(x,y)\big(\Lambda_h(x)/h(x)+\Lambda_h(y)/h(y)\big).
 \end{split}                                                       \tag{PL1}
\]

**Proof.** Interpolate linearly in \(\log_2 h(x)\) between consecutive integer levels \(i\). At each level \(i\) prepare the PU field of Sections 1–3 of that proof, with \(H=2^i/256\) on the finite subset \(Y_i\) of points with \(2^{i-2}\le h\le2^{i+2}\). This is possible since \(20H\le2^{i-3}\) and hence its \(20H\)-ball count is at most \(W\) everywhere. Whenever this level contributes nonzero weight at \(x\), all ambient balls about \(x\) through radius \(20H\) are included in \(Y_i\), by the Lipschitz property of \(h\). At those points \(\lambda_H^{Y_i}(x)\le\Lambda_h(x)\), since \(H/100\ge h(x)/10^6\) and \(20H\le h(x)/2\).

The two fields combined at each vertex are independent. As in PU the weighted scalar sum admits a marginal distribution transform at Lipschitz cost at most four. The interpolation weights have pairwise difference sum at most \(C d(x,y)(1/h(x)+1/h(y))\), since the logarithm changes at most by the indicated bound and the total variation of the two linear weights per unit change of the argument is two. These facts imply the slope estimate in (PL1). Use independent coordinate lists.

For discrepancy, process levels of even \(i\) together, then levels of odd \(i\). Each vertex sees at most one \(i\) per parity. Take the identical PU batches at the same threshold and same color index simultaneously over the levels of one parity, including the parity rule on threshold indices there. The number of batches per threshold and the support size estimates there use \(W\) in place of \(V_*\). More precisely the two nets of PU at level \(i\) use the threshold \(V_* B^{-4}\) with \(V_*=\max_{x\in Y_i}V^{Y_i}_x(20H)\le W\). Their support bounds are therefore bounded above with \(W\) substituted. All distribution transforms at both interpolation stages are fixed independently of the seed choices. The aggregate discrepancy proof in Section 4 of PU thus costs a factor two, proving (PL1). \(\square\)

## 2. A local ball criterion for ordinary placement

Let \(X\) be a connected locally finite graph. Take a positive nonincreasing sequence \(w_i\), \(i\ge0\), with
\[
        \sum_i w_i<\infty,\qquad
                    2^{-1/2}\le w_{i+1}/w_i\le 1.
\]
Write \(V_x(r)=|B_X(x,r)|\). Assume
\[

 \sup_x\sum_{i\ge0}
       \left(\frac{V_x(2^{i+1})}{2^{in} w_i}\right)^{1/n}
          \left(1+\log\frac{V_x(2^{i+1})}{V_x(2^i/10^6)}\right)<\infty.
                                                                   \tag{PL2}
\]
**Theorem PLV.** Condition (PL2) implies an injective Lipschitz map \(X\to\mathbb Z^n\).

**Proof.** Finite graphs are immediate, so take \(X\) infinite. To apply the local cost to finite subsets, take a finite \(Y\subset X\) on which the placement is wanted and prepare fields on a finite enlargement containing all ambient balls used at points of \(Y\). The cap tests use only the original subset. The following construction of radii is intrinsic to \(X\).

First we allow the error sequence to depend on the target level \(s\) instead, and set \(R_s=2^s\), \(W_s=2^{sn}w_s\) for sufficiently large \(s\), so \(W_s\ge2\). Let
\[
        h_s(x)=\min\{r: V_x(r)>W_s\}.
\]
These first-excess radii are finite, at least one and 1-Lipschitz by ball inclusion. They satisfy \(V_x(h_s(x)/2)\le W_s\). Along any fixed vertex, group \(s\) by \(2^i\le h_s(x)<2^{i+1}\). All scales belonging to that group satisfy \(2^{sn}w_s<V_x(2^{i+1})\). The local volume ratio in (PL1) is bounded by the ratio in (PL2). To sum \(R_s/h_s\) we need comparability of \(w_s\) and \(w_i\). At \(s\le i\) monotonicity gives \(w_s\ge w_i\).

By (PL2), \(V_x(2^{i+1})\le C2^{in}w_i\). Hence \(s\le i+C'\), by the lower ratio bound on \(w_{i+1}/w_i\). Consequently \(w_s\gtrsim w_i\) for all indices of the group. Summing the geometric \(R_s\) through the largest such index gives
\[
        \sum_{s:\,2^i\le h_s(x)<2^{i+1}}
                    \frac{R_s}{h_s(x)}
                 \le C''\left(\frac{V_x(2^{i+1})}{2^{in} w_i}\right)^{1/n}.
\]
Thus all local slope costs are summable at each vertex, with a uniform bound.

Begin with the constant map at a sufficiently large top target radius for the finite set \(Y\). Apply (PL1) successively at decreasing dyadic scales, using finite enlargements containing all balls through \(h_s(x)\) for \(x\in Y\). Such enlargements need not be the same between stages. For the radius estimates at all vertices in the enlargement use the ambient \(h_s\), so \(V_x(h_s/2)\le W_s\) still holds after restriction. Extend the existing map arbitrarily off \(Y\) for this step, since only \(Y\) is used in the cap tests. The aggregate cap loss is at most \(C_n\sum_s w_s\), and the Lipschitz bound is uniform by (PL2). At any fixed bottom scale round by residues as in P, then take a rooted diagonal subsequence over the increasing original sets. This proves PLV. \(\square\)

### A uniform tail is only needed for small slopes

The preceding argument gives a uniform Lipschitz constant even if the supremum in (PL2) fails to tend to zero upon omission of the first \(i_0\) terms. If it does tend to zero, the slope of the real placement can be made arbitrarily small by increasing the bottom scale. Indeed (PL2) implies a uniform bound on every fixed-radius ball, so the radius group index \(i\) tends uniformly to infinity with \(s\).


## 3. Anchored version

Let \(m\ge1\) be a 1-Lipschitz integer height and \(f\) a Lipschitz seed map. Fix \(K\ge4\). In place of (PL2) assume its sum through just the indices with \(2^{i+1}\le m(x)/K\), and assume the tails of these restricted sums tend to zero uniformly over \(x\). Put \(W_s=2^{sn} w_s\) as before. Assume there is an increasing list \(M_s\) with bounded successive ratios at least two and \(M_s\ge C_0 2^s\) for some fixed \(C_0\ge 16\), with the following properties:
\[
\begin{split}
 \sum_s 2^s/M_s &<\infty,\\
 \sup_z\#\{x:M_{s-1}\le m(x)< M_s,\ f(x)\in z+[0,8R_s]^n\}
                                    &\le C W_s,\\
 \sup_z\#\{x:m(x)\le B,\ f(x)\in z+[0,1]^n\} &<\infty
                                     \qquad(B<\infty).
\end{split}                                                        \tag{PL3}
\]
For the construction we also allow finitely many disconnected components or infinite ones. The height-restricted seed bound gives countability even for infinitely many components. 

**Theorem PLVA.** Under (PL3), the height-restricted version of (PL2) with uniform tails, and either
\[
       \sum_s \frac{2^s \log(2+M_s)}{M_s}<\infty                 \tag{PL4}
\]
or a uniform bound on \(V_x(m(x)/(8K))/V_x(m(x)/(4K\cdot10^6))\), there is a Lipschitz correction to \(f\) with arbitrarily small slope and displacement relative to the height, giving bounded unit-cube occupancy.

The auxiliary alternatives are removable by the final paragraph of the proof.

**Proof.** Start on finite subsets, using the high set \(D_s=\{m\ge M_s\}\) and the taper \(\omega_s=\min(1,(2m/M_s-1)_+)\) of PA. Use (PL1) with
\[
 h_s(x)=\min\{m(x)/(4K),\,\inf\{r:V_x(r)>W_s\}\}.
\]
Here the infimum can be infinite and the field needs to be prepared only at \(m\ge4K\), on finite enlargements of the moving part containing their relevant balls. For this preparation take the bottom scale large enough that every moving point, of height above \(M_s/2\), has its full \(h_s\)-ball above \(4K\). The function \(h_s\) is 1-Lipschitz, satisfies the ball bound needed for (PL1), and is at least one on that part. At any step a finite enlargement can include all balls at the moving vertices since the height restriction in (PL2) bounds their cardinalities.

The first-excess case \(h_s(x)<m(x)/(4K)\) is handled just as in Section 2, since at \(2^i\le h_s(x)<2^{i+1}\) one has \(2^{i+1}\le m(x)/K\). At a capped site \(h_s(x)=m(x)/(4K)\), the local ratio \(\Lambda_h\) is uniformly bounded under the second alternative. Then the contribution is at most \(C_K 2^s/M_s\) since \(m(x)>M_s/2\). Under the first alternative, restricted (PL2) gives \(V_x(h_s/2)\le C(1+h_s)^n\) and hence \(\Lambda_h\le C\log(2+m(x))\). The contribution at a capped moving vertex is therefore bounded by \(C_K 2^s\log(2+M_s)/M_s\) and is summable under (PL4).

The cap recursion over the old set costs \(C_n W_s/R_s^n\) by (PL1). The new sites have not moved in preceding steps and now move by at most \(R_s\). A translate of side \(8R_s\) in the seed covers them for each test. Thus (PL3) charges \(O(w_s)\) for their admission. The slope of the taper costs \(2R_s/M_s\) per step. With the schedule condition the Lipschitz tail is uniformly small. The sum of displacements through sites of height \(m\) is at most twice the largest \(R_s\) for which \(M_s<2m\). This gives uniformly small relative displacements at all large heights. Taking the bottom scale high enough and extracting a diagonal subsequence as in PW proves the anchored placement assertion under either alternative. \(\square\)


The capped schedule condition (PL4) can be relaxed to \(\sup_{s\ge s_0} s R_s/M_s\to0\) as \(s_0\to\infty\). Indeed at a fixed vertex of height \(m\), only the levels with \(M_s<2m\) move it. The sum of the capped errors above the bottom cutoff is at most
\[
                C_K 2^{s_*}\log(2+m)/m ,
\]
where \(s_*\) is the last moving level for this vertex. The function \(\log(2+m)/m\) decreases, and \(M_{s_*}\le 2m\) while \(\log M_{s_*}=O(s_*)\) by the bounded successive ratios. Thus this sum tends uniformly to zero. In fact the original (PL3) with \(M_s/M_{s-1}\ge2\) implies this relaxation, since the nonincreasing sequence \(2^s/M_s\) is summable. Consequently **the extra alternative (PL4) or bounded capped ratios can be omitted entirely**.

## 4. Sharp placements below the uniform threshold

**Theorem PLVX.** For every integer \(n\ge2\) and real \(b>1\) there is a connected bounded-degree graph satisfying (PL2) with
\[
                     V_X(r)\asymp r^n/\ell_1(r)^b,\qquad e(X)=n .
\]
The conclusion here is the validity of a local sufficient test below the uniform threshold. Examples of the volume profile and placement alone follow already by the ray construction of [PX](../dcet2/placement_examples.md). The examples below have unbounded finite pieces modeled on progressively more subdivided \((n+1)\)-dimensional grids. The theorem is sharp for (PL2) among these asymptotic envelopes. Indeed (PL2) itself implies \(V_X(2^{i+1})\le C 2^{in}w_i\) with summable \(w_i\), which is impossible for \(b\le1\).

**Construction.** Fix \(1<a<b\), choose \(s_0\) large and take \(w_i=(i+s_0)^{-a}\). Choose a fixed \(c>3n\). At index \(j\) sufficiently large put
\[
           D=2^j,\qquad L=\lceil (D j^b)^{1/n}\rceil,\qquad
           h=\lfloor D/L\rfloor,\qquad B=\lceil j^c\rceil .
\]
Use the induced nearest-neighbor graph of the integer set
\[
 Q=\{(t,z):0\le t\le hB,\quad z\in\mathbb Z_{\ge0}^n,\quad
                   z_i\le u(t)=\lfloor h/(1+t/h)\rfloor\}.
\]
Subdivide every edge into a path of \(L\) unit edges. Attach the terminal vertex \((hB,0)\) to one point of an integer ray by identification. Use distinct ray heights \(2^{j^2}\) for the different blocks. This graph has uniformly bounded degree. Large \(j\) ensures that \(h/B\to\infty\), all parameters are positive, and \(hL\asymp D\). In what follows constants depend only on the fixed parameters.

The unsubdivided set has \(\asymp h^{n+1}\) vertices by summing \((1+u(t))^n\), since \(n>1\) and the first \(h\) levels already give this order. Its subdivision has \(\asymp D^n/j^b\) vertices. The first \(h\) levels contain a box of side \(\lfloor h/2\rfloor\) and supply a ball of radius \(C_n D\) containing at least \(c_n D^n/j^b\) vertices. Dyadic choices of \(D\) prove the lower volume bound.

**Local volume estimates inside a block.** Distances between unsubdivided vertices of \(Q\) agree with ambient \(\ell^1\) distance. From the larger section one may first decrease the transverse coordinates to the componentwise minimum, move along the axis, and increase to the endpoint, using monotonicity of the width. After subdivision one multiplies these distances by \(L\). For every ball of radius \(r\ge1\) within the block, including centers on subdivided edges, its cardinality is at most
\[
              C r+C\min\{r^{n+1}/L^n,\ D^n/j^b\}.              \tag{PL5}
\]
For \(r\le L\) this follows by bounded degree and edge lengths. At larger radii count vertices of the ambient box of radius \(2r/L\) around a nearest original vertex, multiplying by \(O(L)\) for the incident paths. The total block size gives the other bound.

The ratio of the size of this ball to the ball of radius \(r/K_1\) about the same vertex, for any fixed \(K_1\ge1\), is bounded by
\[
                          C_{K_1}(1+r/D)^{n+1}.                \tag{PL6}
\]
Here is a proof uniform in \(B\). If \(r/L\) is bounded in terms of \(n,K_1\), use the linear bounds from path lengths, since the block diameter is much larger than any fixed multiple of \(L\) at large \(j\). For the rest let \(t\) be the level of a nearest original vertex, and put \(P=r/L\). The number of original vertices within the large ball, allowing the indicated one-edge rounding, is at most
\[
             C(1+\min\{hB,P\})(1+\min\{P,u((t-\lceil 2P\rceil)_+)\})^n .
\]
For the smaller ball one has a lower bound of order
\[
             c(1+\min\{h,P\})(1+\min\{P,u(t)\})^n .
\]
Use the uniform estimate from [APU1](audit_pu.md). Take \(p=\min\{\lfloor h/4\rfloor,\lfloor P/(10(n+1)K_1)\rfloor\}\). When \(t\ge p\), use the axial interval \([t-p,t]\) with width at least \(u(t)\). Otherwise use \([0,p]\), with minimum width comparable to \(h\) and deficit from the center coordinates at most \(p+1\). In either case intersect the common transverse box with a box of radius \(3p+3\) about the center. It contains a fixed fraction of \((1+\min\{P,u(t)\})^n\) sites. In all cases the chosen original sites fit in the smaller ball with room for an incident path of length \(L\), by the fixed numerical factor in \(p\) and taking \(P\) above a fixed threshold. Thus upper and lower counts may both be multiplied by \(L\) up to constants. The ratio of the two transverse widths in these bounds is at most \(C(1+P/h)\) by the formula for \(u\). This proves (PL6), including the one possible loss in axial length.

**Near the terminal junction.** In the last quarter of the block the width is \(O(h/B)\). The portion of the block seen by a ball centered on the ray at radius \(r\le DB/8\) has size at most
\[
            C r+C\min\{r^{n+1}/L^n,\ r (h/B)^n\}.              \tag{PL7}
\]
Every axial level involved lies in the last quarter for large \(j\). There are \(O(r/L)\) such levels if \(r\ge L\), and the same subdivision count proves (PL7). For \(r\ge DB/8\), the total block size is \(O(r^n/j^{b+cn})\). For the intermediate range in (PL7), divide by \(r^n\). The second term in this ratio is maximized up to constants near \(r=h L/B\asymp D/B\), giving \(O(j^{-b-c})\). In particular a ball centered on the ray has block contribution at most
\[
          C r+C\,r^n/\ell_1(r)^{b+c}
\]
even if it sees all of one block. To check the last assertion for \(r\ge DB/8\), use monotonicity of \(r^n/\ell_1(r)^{b+c}\) at large \(r\) and compare at \(DB/8\).

At most one attachment at height above \(4r\) can lie in an interval of length \(2r\) on the ray, by the lacunary successive heights. All blocks at lower heights together have size \(O(2^{n\sqrt{\log_2(4r)}})=O(1+r)\) by the total block bound and geometric summation. Consequently, uniformly for every center on the ray,
\[
                V_x(r)\le C r+C\,r^n/\ell_1(r)^{b+c}.           \tag{PL8}
\]
For a center off the ray in a fixed block, the part outside its own block satisfies (PL8) by comparison at its junction. Its own portion satisfies (PL5), which is \(O(r^n/\ell_1(r)^b)\) for all large \(r\). This proves the upper volume bound.

**Summing the local criterion.** At each level \(i\) take \(r=2^{i+1}\), with the smaller comparison radius \(r/(2\cdot10^6)\). The ratio of volumes is always at most \(C(1+r)^n\), giving log cost \(O(1+i)\). The terms of (PL2) for which the portion bounded by (PL8) dominates the full ball up to a factor two are therefore summable uniformly, since
\[
               \sum_i (1+i)^{1+(a-b-c)/n}<\infty
\]
and the linear term is exponentially smaller in the normalized ratio when \(n>1\). All remaining levels have a center in a fixed block \(j\) and are dominated by the inside portion. The ratio estimate (PL6) then applies up to a factor two since the smaller ambient ball contains the smaller block ball. The linear term of (PL5) again costs a convergent series, and the remaining terms are bounded in sum by
\[
       C\sum_{i\ge0}
          (1+|i-j|)\,(i+s_0)^{a/n}\, j^{-b/n}
                    \min\{2^{(i-j)/n},\,2^{j-i}\} .
\]
This is \(O(j^{(a-b)/n})\) by geometric decay, uniformly for all large \(j\). Its tails are uniformly small since \(a<b\), and finitely many initial blocks contribute vanishing tails as well. This proves (PL2), so PLV gives placement in dimension \(n\). Packing excludes fewer coordinates. \(\square\)

In these examples the full growth bound alone does not control the sum in (PL2). What matters is that a typical vertex sees near-maximal normalized growth at only a short range of radii. The terminal taper ensures this assertion also at the exceptional vertices close to the attaching ray.
