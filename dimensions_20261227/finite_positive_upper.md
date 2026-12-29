# Attaining the positive-gap finite-horizon growth bounds

27 December 2026. Companion to [FP1](finite_positive_lower.md). This uses a finite range of frequency labels in [GM](growth_max.md) and a finite number of bits. The weights, step and hidden coordinates of a realization may depend on the chosen observation order. The site degree, observed-value bounds and local conditional dimensions are bounded independently of that order.

## 1. Exact finite-order upper bounds

Fix a flat \(d\)-torus, a finite heat cutoff and any fixed time in a compact interval of strictly positive times. The constructions work also for the finite affine quotients in GM. Set \(m\ge2,\ q=\lfloor m/2\rfloor\). The goal is all stationary multilinear observations through \(m\) factors with arbitrary **strictly positive** integer waits, together with the entire observed cutoff, the unit and the band action under one common identification. There is no prescribed correspondence of points.

**Theorem FP2.** The following are achieved on countably infinite positive masses by connected reversible positive semidefinite steps. Both the maximum degree and the reciprocal of the smallest positive entry are bounded independently of \(m\).

1. For every nondecreasing \(L\ge1,\ L(1)=1\), there is such a model satisfying
   \[
            \sup_x |B_R(x)|\le C R^d
                     \min\{R,S_q(L)L(R)\}\qquad(R\ge1), \tag{FP11}
   \]
   where \(S_q(L)=\sum_{0\le j\le\lfloor\log_2 q\rfloor}1/L(2^j)\). The constant is independent of \(L,m\). In particular the optimal constant multiplying \(R^dL(R)\) is of order \(S_q(L)\) whenever the lower hypotheses in FP1 hold. Even measuring the upper envelope only through \(q\) gives the same order.
2. For each integer \(n\ge1\), an exact model exists on **all** of \(a\mathbb Z^n\), \(a>0\), with every lattice nearest-neighbor edge and every loop present and maximum Euclidean jump at most
   \[
             Ca\begin{cases}
                    q^{d/n-1},&n<d,\\
                    (1+\log q)^{1/d},&n=d,\\
                    1,&n>d .
                 \end{cases}                                   \tag{FP12}
   \]
   The bound on degree includes the lattice nearest neighbors. In particular the critical penalty in FP1 can be put entirely into the jump range while keeping the number of allowed destinations uniformly bounded and every positive entry uniformly large. For any specified \(\delta>0\), nearest-neighbor stationary mass ratios can additionally lie in \([e^{-\delta},e^\delta]\), with constants depending on \(\delta\). The allowed displacement list need not be translation invariant.

The comparisons hold simultaneously for smaller cutoffs as in GM. With the choices there for a compact time interval, the steps can be taken commuting with common support, and positive waits can combine steps at the different times. For the lower direction the torus band must contain a lattice basis of characters. No such assumption is needed for the upper bounds. The case \(n>d\) follows directly from [GU](growth_max_uniform.md) without truncation.

## 2. Finite versions of the cluster construction

We supply the details needed to retain constants independent of \(m\). Let \(Y\) be a countably infinite connected graph of bounded degree \(\Delta\). The finite type set is \(\mathcal U=\{0,\ldots,U\}^d\). Suppose maps \(F_u:Y\to Y\) satisfy
\[
 \begin{split}
      F_0(x)&=x,\\
      d_Y(F_u(x),F_v(x))&\le D\quad(\|u-v\|_\infty\le1),\\
      \#\{u:z\in F_u(Y)\}&\le K_0\quad(z\in Y).
 \end{split}                                                     \tag{FP13}
\]
Assume \(\Delta,D,K_0\) bounded by fixed constants and \(U\) chosen sufficiently large of order \(1+m\), as specified below. Each \(z\) will be the anchor of a cell of at most \(C_0\) sites. The final step connects every pair within a cell and between adjacent cells of \(Y\), and has no pairs at anchor distance exceeding \(C_0\). Thus
\[
              |B_R(x)|\le C_0 |B^Y_{C_0R}(z_x)|.                 \tag{FP14}
\]
One can pad each cell to any one common integer size between \(C_0\) and a fixed larger constant by splitting a head outcome into positive-mass copies. Every bound here is independent of the size of the type set. We verify this reduction using the notation and equations of [GM, Sections 3–9](growth_max.md).

**Uniform slot masses.** Use the comparable-mass construction of [GU, Sections 2–4](growth_max_uniform.md), with the following changes for the finite type box and a general head graph. Fix \(0<b<1\) with \(\Delta b<1/64\), and give \(Y\) probability \(\mu(y)\) proportional to \(b^{d_Y(o,y)}\). It is summable by the degree bound. Set \(S=K_0+1\). In cell \(z\) assign a separate slot to each \((u,z)\) with \(z\in F_u(Y)\), including the unique head \(u=0\), and use the remaining slots as unmarked nonheads. Every slot in this cell has actual mass \(\pi(z,s)=\mu(z)/S\). The pushforward \(\mu_u=(F_u)_*\mu\) does **not** define site masses.

**Mean motion.** On \(Y\) take the reversible edge probabilities
\[
           D_0(x,y)=\delta\min(1,\mu(y)/\mu(x)),
                 \qquad x\sim y,\qquad \delta=1/(4\Delta),
\]
with the rest on the diagonal. This positive semidefinite step has holding at least \(3/4\) and every edge at least \(\delta b\). Choose for each nonroot vertex a parent one step closer to the root. If \(Vf\) reads the parent off the root and is zero at the root then \(\|V\|\le\sqrt{\Delta b}\). For \(f(o)=0\), the parent edges alone give
\[
        \langle f,(I-D_0)f\rangle_\mu\ge
             \delta\|f-Vf\|^2\ge\delta(1-\sqrt{\Delta b})^2\|f\|^2.
\]
The same lower bound holds on mean-zero functions by subtracting the root value, which preserves energy and cannot decrease their norm. Take a fixed \(N\ge\max(1,D)\) large enough that the \(N\)-th power of the complementary norm bound is strictly below the smallest required cutoff multiplier. The mean motion \(B\) between slots is \(D_0^N\) on cells followed by uniform choice of destination slot. It is positive semidefinite, with the required strict gap. Its positive entries are exactly all slot pairs at anchor distance \(\le N\), each of probability at least \((\delta b)^N/S\).

**Profiles and channels.** In the notation of GU (41) use the isometry \(J_u\) from the type law \(\mu_u\) into the marked slots, scaling a value by \(\sqrt{\mu_u(z)/\pi(u,z)}\), and the isometry \(R_u\) taking a type function \(f\) to \(f(F_u(x))\) on the leaves \(Y\). In the first case restrict the type space to positive \(\mu_u\). The \(J_u\) have orthogonal ranges. Let \(H_0 f=\sqrt{S}f\) on the head of each cell and zero elsewhere, and \(H_1 f=\sqrt{S/(S-1)}f\) on the nonhead slots and zero on heads. These are orthogonal isometries, including all padding slots. Use maps from slots to leaves
\[
   V(\alpha)=\cos\alpha\,H_0^*+\sin\alpha\,H_1^*,\qquad
   V[w]=\sum_u w_u R_u J_u^*,
\]
with \(w\) a nonnegative unit vector supported on a single unit cube of types. They are contractions, by orthogonality and Cauchy–Schwarz. Write \(a_V=V^*1,\ W_V=V^*V\). For pairs within either family,
\[
              \|a_V\|=1,\qquad
              W_V a_{V'}=\langle a_V,a_{V'}\rangle a_V ,
\]
because \(V(V')^*1\) equals the constant \(\cos(\alpha-\alpha')\) or \(\langle w,w'\rangle\), respectively. The families agree at the pure head. The first profile at \(\gamma=\arccos(1/\sqrt S)\) is identically one. All \(W_V\) are entrywise nonnegative and supported on cells at distance \(\le D\). For the second family this follows from the common leaf in \(R_u^*R_{u'}\) and (FP13). Their operator norms give
\[
    W_V(c,c')\le\sqrt{\pi(c')/\pi(c)}\le b^{-D/2}
\]
on their support. Consequently \(W_V\le C_1 B\) entrywise for a constant independent of \(U,m\). The normalized type amplitudes may be large. This has no effect on the step bounds.

**The finite spectral range.** Use \(\lambda(v),\varphi(v),A_*\) of GM (8), with the group trivial if desired. In this paragraph \(L_0\) denotes the integer frequency width called \(L\) in GU, unrelated to the growth envelope. Choose it to contain all torus frequencies at or above the smallest required cutoff multiplier for any of the chosen times. Choose \(H,\epsilon,T\) as in GU (47)–(48) using the constant \(C_1\) just obtained. In particular \(H\ge2L_0\) and
\[
       (1+4C_1)\sum_{\lambda(v)>H} b_v(\tau_0)
                +9\epsilon\sum_v b_v(\tau_0)<c_*/2 ,
\]
where \(b_v(\tau)\) is the heat multiplier, \(\tau_0>0\) the minimum time, and \(c_*>0\) the uniform lower bound for the continuum heat density. Keep the frequencies
\[
  \Omega=\{v:\lambda(v)\le W\},\qquad
  W=H+L_0+T+mL_0,\qquad U=2+\lceil A_* W/T\rceil .
\]
The tensor supports in GU Section 4 fit in \(\mathcal U\), since \(\varphi_i(v)\le A_*\lambda(v)\). All choices are consistent: the geometric constructions below have \(\Delta,D,K_0\) bounded independently of \(U\).

As in GU use \(a_v=1,W_v=B\) through \(\lambda(v)\le H\), then the first family \(V(\gamma)\) through \(H+L_0\), rotating to angle zero over the next \(T\) units, and the tensor family \(V[w(v)]\) thereafter. The latter starts with the pure head for at least \(L_0\) units. The adjacent overlap bound (48) holds unchanged for endpoints remaining in \(\Omega\). The number of active frequencies per slot stays uniformly bounded by the bounded multiplicity of GM (8), and the finite frequency range is sign and orbit invariant. Use the uniformly weighted conditional labels of GU Section 4, with the same number of outcomes on every slot. The conditional law matches the needed third moments by GM (15)–(18). It only uses the local active set. Removing frequencies outside \(\Omega\) does not disturb any of the prescribed resonances inside it.

Define \(U_{\rm tor}\chi_v=a_v A_v\) and the transition by GM (19) summing only over \(\Omega\), with \(A_v\) the conditional labels. The same orthogonal channel decomposition gives positive semidefiniteness. The proof of entrywise positivity charges both omitted ordinary heat terms and included high-frequency terms to the full tail \(\sum_{\lambda(v)>H} b_v\). Each entry is at least \(c_*/2\) times the corresponding \(B\) entry times the destination conditional probability. Thus every **positive transition probability** has a uniform positive lower bound, independent of the horizon. On the low channels \(W_v=B\) with the strict complementary gap. Every channel above \(H\) has norm below the cutoff, and the unused subspace is killed. This gives the entire cutoff and common support. The group quotient in GM Section 9 acts within cells and preserves all conclusions. The action on the group coordinate is free, so the resulting conditional outcomes still have equal masses and a common finite number per slot. Splitting into a bounded number of identical copies with equal proportions preserves the positive lower bound.

**Words through the specified order.** The resulting \(U_{\rm tor}\) is an isometry on the span of \(\chi_v,\ v\in\Omega\), with \(P U_{\rm tor}\chi_v=b_v U_{\rm tor}\chi_v\). For \(p\) in the visible frequency range and \(v,v+p\in\Omega\), the overlap identity and GM (15) give exactly
\[
          P M_{U_{\rm tor}\chi_p} U_{\rm tor}\chi_v
                          =b_{v+p}U_{\rm tor}\chi_{v+p}.
\]
No claim is made at a missing endpoint. Every partial sum of at most \(m\) observed frequencies has \(\lambda\le mL_0\) by subadditivity. Thus applying this identity successively from the right and using the isometry for the scalar at the left gives every required word for arbitrary strictly positive waits. The identity is unchanged on the invariant subspace of a finite quotient. All observed values come from the low conditional labels, with the fixed finite-value version of GM Section 10. This proves the reduction. The construction permits a nontrivial kernel and does not assert simultaneous multiplication identities.

## 3. Spatial maps with a finite tag

For the two constructions use head vertices \((x,\sigma)\) with \(x\in\mathbb Z^n\), \(1\le n\le d\), and a finite binary string \(\sigma\). In this section the index \(k\) of a type \(u\) is determined by
\[
        2^k-1\le j=|u|_1<2^{k+1}-1,\qquad s=2^k,\qquad
               t=j-(s-1)\in[0,s-1].
\]
The last possible index is \(K=\lfloor\log_2(1+dU)\rfloor\). Thus \(2^K\asymp1+m\) with constants fixed by the original comparison. Define \(c_k(l)=2s\lfloor l/s\rfloor+s\), \(\varepsilon_i=\operatorname{sign}(c_{k+1}(x_i)-c_k(x_i))\), and
\[
 \begin{split}
      z_1&=c_k(x_1)+t\varepsilon_1,\\
      z_{i+1}&=c_k(x_{i+1})+t\varepsilon_{i+1}+u_i\quad(1\le i<n),\\
      h(z)&=\lfloor(z-\mathbf1)/2\rfloor .
 \end{split}                                                     \tag{FP15}
\]
The remaining coordinates to encode are \(v=(u_n,\ldots,u_{d-1})\), empty if \(n=d\). Use a binary tag \(\tau_{k,v}\) of length \(b_k\) for every possible pair \((k,v)\). The lengths are nondecreasing with \(b_0=0\). Define
\[
             F_u(x,\sigma)=(h(z),\ \tau_{k,v}\,\sigma_{>b_k}) . \tag{FP16}
\]
At \(u=0\) this is identity. For \(u\to u+e_i\) the spatial part moves at most \(n\) axis steps. Indeed the unshifted centers move by at most one per level even at a stage change, the shift changes by at most one, and the rounding divides by two.

Suppose every string begins with at most \(C_3\) eligible tags, counting multiplicity. Then every anchor is used by at most \(C_3 4^n\) types. For a fixed matching tag, \(z_1\) has at most two possible values. Its residue modulo \(4s\) is \(s+t\) or \(3s-t\), determining \(t\) and hence \(j\). For \(i<n\), \(z_{i+1}\) again has at most two values, and its unshifted residue is one of those same two. Since \(0\le u_i\le j<2s\), at most four choices of \(u_i\) follow. The tag gives the next \(d-n\) coordinates, and the total \(j\) gives the last. This proves the bound.

The following elementary assignment suffices. If the tag multiplicities by length have total \(\sum_{k,v}2^{-b_k}\le C_4\), assign in nondecreasing order of length. At a new length \(b\), choose a string whose number of already assigned prefixes is minimal among strings of length \(b\). That minimum is at most \(C_4\) by averaging. Since no preceding tag is longer, the load on any extension of the new tag after assignment is at most \(1+C_4\). Thus the final maximum prefix count is bounded uniformly. Tags need not be distinct.

## 4. An abstract growth envelope with bounded degree

Here \(n=d\) and there is one tag \(\tau_k\) for each \(k\). Put \(L_i=L(2^i)\) and
\[
  l_k=\min_{0\le i\le k}2^{k-i}L_i,\quad
  S=\sum_{i=0}^K 1/l_i,\qquad
  b_k=\min\big(k,\lceil\log_2(S l_k)\rceil\big).
\]
Then \(l_0=1,\ l_k\le l_{k+1}\le2l_k\) and
\[
       S\le\sum_{i=0}^K\sum_{j\le i}2^{j-i}/L_j
                     \le2\sum_{j=0}^K 1/L_j\le C S_q(L).
\]
The last inequality uses \(K\le \log_2 q+O(1)\) and \(S_q\ge1\). The bit lengths increase by at most one, and \(\sum_{k=0}^K2^{-b_k}\le\sum 2^{-k}+\sum 1/(Sl_k)\le3\). Assign tags by Section 3 using strings of total length \(b_K\).

Use the graph of [GE, Section 4](growth_max_envelopes.md) with only the levels \(0,\ldots,K-1\). Include lattice edges at fixed string. At first coordinate \(y_1\) with \(y_1+1\ne0,\ \nu_2(y_1+1)=k<K\), allow flips of the bits \(b_k<i\le b_{k+1}\). Also allow a string beginning in \(\tau_k\) to replace its first \(b_{k+1}\) bits by \(\tau_{k+1}\), preserving the remaining bits. Include all inverse edges. The degree is bounded independently of \(m,L\) since each gate has a single level and at most two inverse choices. The bit flips give connectivity. At a stage change in (FP16) the new first coordinate is \(s(2l+1)-1\) for an integer \(l\), precisely a gate of level \(k\). Thus one replacement, or its reverse, suffices in addition to the spatial moves. A change of type in sup-norm by at most one can be broken into at most \(d\) unit changes within the box. This proves (FP13) with uniform constants.

For a radius \(R\ge1\) in \(Y\) put \(i=\min(K,\lceil\log_2(2R+1)\rceil)\). At most one coordinate in the accessible first-coordinate interval has a gate of level at least \(i\). The lower gates can only change the first \(b_i\) bits. If a higher gate occurs, of level \(k\ge i\), the substring from \(b_i+1\) through \(b_k\) can have at most three values, its original value and the two corresponding parts of \(\tau_k,\tau_{k+1}\). The next bit has at most two choices and all later bits are fixed. This remains true after any number of uses of the gate. Thus the number of strings accessible is at most \(6\cdot2^{b_i}\). The spatial factor gives \(O(R^d)\). Since \(l_k\) at most doubles at each stage, even after replacing \(R\) by \(C_0R\) this is bounded by
\[
                  C R^d\min\{R,S L(R)\}.
\]
Together with (FP14) this proves (FP11). In the case \(L=1\), the head balls also have matching lower order \(R^d\min(R,1+\log q)\). Visit the gates \(0,\ldots,l-1\) in increasing order at travel cost \(<2^l\), setting the first \(b_l\) bits at cost \(\le l\). Take \(l=\min(K,\lfloor\log_2 R\rfloor-3)\) for sufficiently large \(R\). The remaining ordinary lattice moves give the lower bound, and the all-pairs connections between adjacent head cells carry it to the final support.

## 5. Physical placement in every integer dimension

For \(n\le d\), let \(h_*=d-n\). Use (FP15)–(FP16). For \(h_*=0\) take
\[
              b_k=\min(k,\lceil\log_2(K+1)\rceil).
\]
For \(h_*>0\) take
\[
              b_k=h_* k+\min(k,K-k).
\]
These lengths are nondecreasing, start at zero and have increments at most \(h_*+1\). There are at most \(2^{h_*(k+1)}\) possible remaining vectors \(v\) at stage \(k\) since \(0\le u_i<2^{k+1}\). Hence the prefix sum of Section 3 is bounded by 3 when \(h_*=0\) and otherwise by
\[
                   2^{h_*}\sum_{k=0}^K2^{-\min(k,K-k)}
                            \le 4\cdot2^{h_*}.
\]
Assign the tags. Pad the strings to total length \(b=n\lceil b_K/n\rceil\) and identify all strings bijectively with \(\{0,\ldots,M-1\}^n\), \(M=2^{b/n}\). The padding means arbitrary additional bits on the **leaves**, untouched by the overwrites. Thus
\[
             M\asymp
              \begin{cases}
                  (1+\log q)^{1/d},&n=d,\\
                  q^{(d-n)/n},&n<d .
              \end{cases}
\]

Choose \(Y\) on the pairs \((x,\sigma)\) as follows.

* Include the ordinary lattice edges in \(x\) at fixed string. Also include the preimages of all nearest-neighbor edges under the bijection \((x,\sigma)\mapsto Mx+\operatorname{index}(\sigma)\) onto \(\mathbb Z^n\).
* At fixed \(x\), for any tag pair \((k,v),(k',v')\) occurring on a directed unit change \(u\to u+e_i\), allow the overwrite from the first to the second tag, keeping the tail beyond \(b_{k'}\) as in Section 4. Include all inverse moves.

Each matching input tag permits only boundedly many successor tags. The stage stays or increases by one, and \(v'\) equals \(v\) or differs by one positive unit. Similarly each matching output tag has boundedly many predecessors and at most \(2^{h_*+1}\) tails to restore for each predecessor. The bounded prefix count proves a uniform degree bound. Every edge changes \(x\) by at most one in lattice distance. The spatial moves and tag replacements prove (FP13), and connectivity is already provided by the nearest-neighbor edges. This construction uses the extra bits for local occupancy when there are fewer spatial coordinates than frequency indices.

After the cluster construction, pad each cell to a fixed \(A^n\) sites, \(A\) independent of \(m\). Put this cell on the lattice block
\[
           a\big(A(Mx+\operatorname{index}(\sigma))
                               +\{0,\ldots,A-1\}^n\big).
\]
These blocks tile the whole lattice bijectively. Adjacent lattice sites are in the same or adjacent cells of \(Y\), so all physical nearest-neighbor edges are present. Every support step uses boundedly many edges in \(Y\), hence changes the final physical position by at most \(C a M\). Uniform degree follows from (FP14). This proves (FP12).

## 6. Optional control of nearest-neighbor mass ratios

The cell law in Section 2 gives the same number \(F\) of equally weighted outcomes at every anchor and a total mass \(w_z\) with adjacent ratios bounded above and below by a fixed constant \(C\), for the adjacency in the physical array of head positions. This holds on an infinite lattice as in Section 5 or on a finite box as in [FP3](finite_positive_size.md). Here we explain a modification of the final padding for arbitrarily small \(\delta\). The size of the necessary block and the new entry floor depend on \(\delta\) and the fixed comparison. Neither depends on \(m\).

Represent each head by the unit cube centered at its physical array index. Extend the function \(\log w_z\) to a continuous function \(g\) on the union of cubes. Start with multilinear interpolation on the integer grid, extending the boundary values by clamping outside a finite box. In each coordinate first reparametrize the interval between consecutive integer indices by a map equal to zero up to \(1/2-\epsilon\), one after \(1/2+\epsilon\), and linear in between. On the cube of \(z\) this gives \(|g-\log w_z|\le n\log C\), with equality to the central value off the boundary strips of width \(\epsilon\). The function is Lipschitz with constant depending just on \(n,C,\epsilon\).

Sample \(g\) at the centers of a regular \(T^n\) subdivision of each cube. The relative error of the average of \(e^g\) from \(w_z\) is at most \(2n(\epsilon+1/T)(1+C^n)\). Correct this average exactly on each cube by multiplying \(e^g\) by \(1+c_z\phi_z\), where \(\phi_z\) is a translate of a fixed Lipschitz bump in \([0,1]\) supported in the central half cube and equal to one in the central quarter cube. For \(\epsilon<1/4\) the sampled average of \(e^g\phi_z\) is at least \(c_n w_z\) for large enough \(T\). Thus first choosing \(\epsilon\) sufficiently small, then \(T\) sufficiently large ensures \(|c_z|\le1/2\) simultaneously. The corrected log function remains globally Lipschitz with constant independent of \(T,m\). Increase \(T\) so its neighboring sampled values differ by at most \(\delta\).

Assign each sampled subcube the corrected weight divided by \(T^n\), and place inside it a fixed block of \(F^n\) copies, with every original outcome represented \(F^{n-1}\) times, all these copies equally weighted. Their combined masses recover the original outcomes exactly. The transition to each copy is apportioned in proportion to the copy mass, preserving every comparison by conditional averaging. All fractions are bounded below by a fixed positive constant. The block sides can be scaled to put the individual points at integer lattice spacing \(a\). Nearest neighbors are present since all pairs in the same and adjacent cells were positive, and their mass ratios obey the requested bounds. The increase in jump length, degree and finite site count is by fixed factors.

The resulting family has bounded neighbor counts and a uniform positive entry floor at **every** finite observation order, with constants uniform as that order varies. The optimal jump range still diverges at and below \(d\). The same single realization cannot serve unbounded lengths there. Allowing simultaneous factors instead would force the sharply different row-size and entry-floor laws in [finite_cost.md](finite_cost.md).
