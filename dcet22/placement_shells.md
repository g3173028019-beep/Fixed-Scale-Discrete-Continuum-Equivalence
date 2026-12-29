# A density criterion relative to a radial graph map

The [additive barrier PB](../dcet21/power_barrier.md) is sharp for a uniform proof using one unconditional density test on all vertices at every scale. The radial idea in [EF5](placement_fibers.md) leads to a different criterion. It permits near-maximal local growth on every scale in a graph, provided the contribution within each enlarged annulus is uniformly bounded. The criterion recovers the bare deficit \(b=n+1\) under the local test below.

## 1. A relative summation test

Use the maximum norm for the target, the graph metric on vertices, and unit minimum nonzero distance. Fix \(n\ge2\). Let \(X\) be a connected graph of bounded degree, \(o\in X\), and \(m(x)=1+d_X(o,x)\). Write \(Y_x(r)=|B_X(x,r)|\),
\[
             P_x(H)=1+\log(Y_x(20H)/Y_x(H/100)).
\]
Let \(A_s=\{2^{s-1}\le m<2^s\}\), \(s\ge1\). Suppose \(|A_s|\le C 2^{ns}\). Take source radii \(H_{s,i}\ge1\), \(1\le i<s\), nondecreasing in \(i\). Assume
\[
\begin{split}
 \sup_s\sum_{i<s} 2^{-ni}\sup_{x\in A_s}Y_x(20H_{s,i})&<\infty,\\
 \sup_s\sup_{x\in A_s}\sum_{i<s} 2^i P_x(H_{s,i})/H_{s,i}&<\infty .
\end{split}                                                       \tag{ES1}
\]
Require the same bounds with \(A_s\) enlarged to \(\widehat A_s=\{2^{s-2}\le m\le 2^{s+1}\}\). Then there is a separated Lipschitz placement \(F:X\to\mathbb R^n\) such that
\[
                    c m(x)\le F_1(x)\le \|F(x)\|_\infty
                                  \le C' m(x).                  \tag{ES2}
\]
The conclusion still holds if the functions \(Y_x\) in the two tests count just the points of \(\widehat A_s\), with the ambient distances, provided one uses the same restricted functions throughout and the interpolation below is performed on a sufficiently wide overlap. The proof will use the restricted version directly.

**Theorem ES.** The preceding statements hold. One may take the nonzero coordinates in an integer lattice with any desired fixed positive spacing. More generally use any 1-Lipschitz height \(m\ge1\) satisfying the same annular hypotheses. In that case the statement is relative to \(m\) and no lower bound in terms of graph distance to the root is claimed.

### Proof

Use continuous, piecewise linear weights \(\theta_s(x)\) in the argument \(u=\log_2 m(x)\) on \([0,\infty)\). The weight of index \(s\ge1\) is \((1-|u-(s-1)|)_+\). They sum to one. At most two consecutive indices are active and a positive weight requires \(2^{s-2}<m(x)<2^s\) except at the first endpoint. Threefold shell separation is therefore available, even though we must make the final positions continuous in the graph metric across shell boundaries. For any two points
\[
       \sum_s|\theta_s(x)-\theta_s(y)|
                    \le C d_X(x,y)(m(x)^{-1}+m(y)^{-1}).
\]

Let \(s(x)\) be such that \(x\in A_{s(x)}\). In the finite construction on a subset \(Y\subset X\), start with \(f(x)=B m(x)e_1\), \(B=10\). Consider decreasing target radii \(R_i=2^i\), starting above the largest \(s(x)+1\). At step \(R_i\to R_{i-1}\), displace
\[
          f_{i-1}(x)= f_i(x)+R_i\omega_i(x) U_i(x),\qquad
          \omega_i(x)=\min(1,\max(0,2m(x)/R_i-1)).
\]
Thus on old points \(m\ge R_i\) the displacement uses unit weight, and new points of \(A_i\) receive at most \(R_i\) before admission into the cap. The taper vanishes on all smaller shells. The first coordinate stays in \([B2^{s-1},(B+2)2^s]\) for every vertex of shell \(A_s\). Thus a translate of a cube of side \(R_{i-1}\) cannot see points in \(A_s,A_{s'}\) of distinct indices \(s,s'\ge i\) of the same parity. In fact for the kernel support of side \(2R_{i-1}\) this also holds.

For each \(s\) prepare the uniform field from [PU §§1–3](../dcet21/power_uniform.md) on the finite set \(\widehat A_s\) at \(H=H_{s,i}\) for each \(i<s\), using independent random seeds for distinct \(s\). The entire annulus is finite by assumption, irrespective of the subset \(Y\). At \(i\ge s\) use a uniform variable constant across \(\widehat A_s\), which can be given one common seed vector. Combine the fields at \(x\) using the weights \(\theta_s(x)\), and transform by the marginal distribution as in [PL1](../dcet21/power_local.md). This gives a uniform vector with deterministic pairwise slope cost summable over steps by the second test of (ES1). Indeed on the support of the taper, \(\sum_{i:R_i\le2m(x)}R_i/m(x)\le4\). The taper itself has slope at most \(2/R_i\) on its transition interval, where active heights between \(R_i/2\) and \(R_i\) occur in just one scale. More explicitly along an edge, if both endpoint weights are different the closed height interval across the edge meets \([R_i/2,R_i]\), possible at only boundedly many levels. For \(x,y\) in the support of one common shell field apply its local cost estimate at both endpoints. When a shell weight is positive at only one endpoint the weight change already bounds the cost. This proves the required uniform sum along each edge. On a finite subset containing an arbitrary pair without its intervening edges, the same direct estimate follows by bounding small \(R_i\) by their amplitudes below \(2d_X(x,y)\) and using the bounded-ratio height range above that scale.

It remains to control the smooth cap on each old shell separately. For a shell \(A_s\) at an old step \(i<s\), only fields indexed by \(s,s+1\) can affect its members. Specifically, when \(u\in[s-1,s)\), the indices of the positive hats are \(s,s+1\). Each index \(j\) contributes only to test shells \(A_j,A_{j-1}\). Process field indices by parity, then use the PU batches within a fixed \(j\). Within each such batch track the two sets of conditional expectations separately, for test contributions from \(A_j\) and \(A_{j-1}\). This takes the direct sum of their coefficient spaces in (AP3). The total coefficient norm at a vertex is unchanged as the two test shells are disjoint. For a given \(j\) the conditional discrepancy costs at most \(C V_j(20H_{j,i})\), where
\[
                  V_j(H)=\sup_{x\in\widehat A_j}
                                      |B_X(x,H)\cap\widehat A_j|.
\]
For fields of the same parity the two lists of tests never overlap, so the choices may be made on their own scales without charging another large field to a small shell. More explicitly, fixing a \(j\)-seed leaves every translate on all test shells except \(A_j,A_{j-1}\) unchanged in conditional expectation, because those test points do not use any of its seeds. The successive changes to any one old shell cap therefore cost at most
\[
               C_n\big(V_s(20H_{s,i})+
                             V_{s+1}(20H_{s+1,i})\big)/R_i^n .
\]
This is an **additive** estimate by the same kernel scaling identity as PU. It is uniform in the previous cap. The displacement variable for a newly admitted vertex can be arbitrary, since its new cap is at most \(2^n C\) by cardinality. All estimates for old shells are inherited by compactness across the finite dyadic meshes as in PU, since every target interval under consideration is bounded.

Summing on the specific shell being tested uses only the first test of (ES1) on that shell and its next neighbor. At bottom, each unit cube receives uniformly bounded occupancy per shell, and the radial separation already shown permits at most two shells. Uniform residue coding yields the separated placement and preserves (ES2) up to constants. Exhaust \(X\) and extract a diagonal subsequence, using the finite target box for each individual vertex supplied by (ES2). This proves ES. \(\square\)

## 2. A sharp blockwise consequence

Suppose \(X\) has a height \(m\) as above with \(|A_s|\le C 2^{ns}\). Put
\[
       V_s(r)=\sup_{x\in\widehat A_s}|B_X(x,r)\cap\widehat A_s|,
       \qquad
       z_{s,j}=V_s(2^j)2^{-jn}.
\]
Then the uniform bound
\[
       \sup_s\sum_{h\ge0}
        \left(2^{hn}\!\!\sum_{2^h\le j<2^{h+1}}\!z_{s,j}
                                                  \right)^{1/(n+1)}
                    <\infty                                    \tag{ES3}
\]
suffices for (ES2). In particular a graph at the bare bound \(V_X(r)\lesssim r^n/\ell(r)^{n+1}\) satisfies (ES3) if for each height annulus the restricted ball counts meet that bound at no more than a fixed number of blocks of logarithmic radii, and have an additional summable deficit elsewhere.

To see the criterion, run the schedule in [PU2 §5](../dcet21/power_uniform.md) separately on each \(\widehat A_s\). The smoothing sequence \(b_j\) there is constructed by convolution on dyadic blocks and has a uniformly bounded block sum \(\sum_h 2^h \sup_{j\in I_h} b_j\) by the proof of PU2. The starting bottom index can be uniform: at \(j=0\) the convolution sum is bounded above independently of \(s\), and for each of the finitely many omitted target scales one may just take \(H=1\). The uniform bound \(V_s(2^j)\le C 2^{jn}\) follows from (ES3), also at bounded scales by monotonicity. Thus the telescoping and cap bounds are uniform at both tests of (ES1). Empty annuli can be skipped.

For a concrete endpoint example, fix \(n\ge2\). At addresses \(2^s\) along an integer ray attach a subdivided integer \(n\)-box of original side \(\lfloor 2^s/L_s\rfloor\), with subdivision length
\[
                       L_s=\lceil s^{(n+1)/(n-1)}\rceil
\]
on each edge. Take \(m\) equal to one plus the address on the ray and constant on each attached block. The finite-scale area estimate inside each box is \(C(r+r^n/L_s^{n-1})\) up to its diameter \(O(2^s)\). Its whole size is \(\asymp 2^{ns}/s^{n+1}\) at all sufficiently large \(s\). The same geometric summation as in PE gives the claimed global volume envelope and uniform exponent \(n\). Each \(\widehat A_s\) sees only a bounded number of comparable boxes and the ray. For \(1\le j\le s+2\),
\[
             z_{s,j}\lesssim 2^{-j(n-1)}+(1+s)^{-n-1}.
\]
For \(j>s+2\) use \(z_{s,j}\lesssim 2^{-n(j-s)}\), improved by \((1+s)^{-n-1}\) on the box term, and the exponentially decaying ray term above. In (ES3) the constant-on-the-block term costs \(O(2^h/(1+s))\) for \(2^h\le s+2\), whose sum is uniformly bounded. The tail estimate bounds the sum of the remaining blocks uniformly. Thus ES yields a sharp placement. The unrestricted cost (PU3) diverges, since a ball of radius \(C_n 2^j\) can see an entire box of the corresponding scale for every large \(j\).

The theorem uses uniform constants at each height and no summation between different annuli. In particular one can put arbitrary complicated finite pieces satisfying the same normalized estimates into these shells, including nongeometric wiring, subject to the stated height and ball conditions. The proof retains the radii of **all** shell placements simultaneously with bounded jumps across their overlaps.
