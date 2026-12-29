# Sharp visible-rank thresholds for all closed flat quotients

27 December 2026. The comparison uses a single fixed positive heat step, all positive integer waiting times and all word lengths. This proof allows arbitrary holonomy, phase factors, incomplete observed directions and large orbit sums. No individual sine, cosine or character needs to be an available probe.

## 1. Conclusions

Let \(Y\) be a closed connected flat manifold, written as a finite free affine quotient of a flat torus. Fix \(\tau>0\) and the complete finite cutoff of the heat operator \(K=e^{-\tau\Delta_Y}\) at multipliers at least \(\beta\in(0,1)\). Lift the observed band to the covering torus. Let \(S\) consist of every nonzero frequency with nonzero Fourier coefficient in at least one lifted observable. Put
\[
              \Gamma=\operatorname{span}_{\mathbb Z} S,\qquad
              r=\operatorname{rank}\Gamma .
\]
We take \(r\ge1\). For the constant band the criterion below is unnecessary.

**Theorem Q.** Fix \(a>0\). A countably atomic probability law on an \(a\)-separated subset of \(\mathbb R^n\), with bounded jumps, a reversible stochastic transition, bounded probes, the same complete spectral cutoff and exactly the same positive-gap stationary tensors, exists **if and only if \(n\ge r+1\)**. The comparison uses one unit-preserving band isometry intertwining the restricted steps, with no prescribed point matching.

More precisely, if a uniform support-graph bound
\[
          |B_R(x)|\le C(1+R)^r L(1+R)\qquad(x\text{ arbitrary},\ R\ge0)
                                                                  \tag{1}
\]
is also prescribed for a finite nondecreasing \(L\ge1\), the additional necessary and sufficient condition is
\[
                         \sum_{m\ge0}\frac1{L(2^m)}<\infty .         \tag{2}
\]
This bound alone, on arbitrary abstract support graphs, has the same summability criterion. The upper construction can use the entire lattice \(a\mathbb Z^{r+1}\). Without the separate graph envelope the lattice can include all nearest-neighbor pairs in its support.

The rank \(r\) is itself determined by the data. Let \(h_k\) be the Gram rank of the propagated half words of length at most \(k\), using **unit** heat steps. Then
\[
                         h_k\asymp (1+k)^r.                         \tag{3}
\]
Thus the rank does not depend on a choice of finite torus cover. If the observed band separates points of \(Y\), then \(r=\dim Y\). At ambient dimension four the sharp threshold is five for every such band. With incomplete directions it can be smaller.

**More general lower result.** The proofs of necessity and (3) only require a finite real space of trigonometric polynomials on a torus, containing \(1\) with nonempty frequency support \(S\) as above. Even invariance under heat is unnecessary for these obstructions, which ask just for agreement of the strictly positive-gap words on those arguments. The discrete model need not be positive semidefinite or have a complete cutoff. Infinite row support at a single site forces a lower bound of order \(R^{r+1}\) on its large graph balls. Uniform upper growth \(o(R^{r+1})\), even on a sequence of radii, forces a common finite bound on the Fourier support size of all rows.

The proof has two distinct mechanisms. Short differences of insertion times distinguish a common isometry acting on every letter of a long frequency list from all other choices of terms in the observed sums. Many repeated blocks then give quadratic-range diagonal interpolation in linear time. To cope with the zeros of these filters, a separate argument moves any frequency into a regular chamber using only one real observed function. The continuum calculations are algebraic tests of linear span. They do not require preparing a microscopic site or applying an inverse heat step.

## 2. Setup on the observed frequency lattice

Choose integer coordinates on \(\Gamma\cong\mathbb Z^r\). The homomorphism from the covering torus to the angle torus of this basis is surjective by real full rank of the coordinate map, and pushes Haar probability to Haar probability. The reduced heat rule on characters is
\[
            K\chi_p=e^{-Q(p)}\chi_p,\qquad
            Q(p)=D(p,p)>0\quad(p\ne0),
\]
where \(D\) is the time-scaled positive definite form on the real span of \(\Gamma\). Every heat word on the chosen probes lies in this reduced Fourier space with the original inner products. We work there, without assuming the probes reach its entire \(L^2\).

There is a real observed function
\[
                        f=\sum_{v\in S} c_v\chi_v
               \quad\text{with }c_v\ne0,\quad c_{-v}=\overline{c_v}.
                                                                  \tag{4}
\]
Indeed avoid the finitely many proper real kernels of the nonzero coefficient maps and subtract the mean. In particular \(S=-S\). Define the finite group
\[
        G=\{g\in O(D):g S=S\}.
\]
It acts faithfully on \(S\) and preserves \(\Gamma\). It can be larger than the holonomy group and need not preserve the individual \(c_v\).

Let \(\mathcal W_N(h)\) be the span of all words of length at most \(N\) in \(M_uK\) applied to \(h\), where \(u\) is any observed function, including \(1\). We allow length zero. Work over the complex numbers. Put \(A=\max_{v\in S}\|v\|_\infty\), so each multiplication moves a frequency by at most \(A\). The following spatial implication is the only property of a discrete realization needed below.

**Lemma Q1.** For each site \(x\) there is \(h_x\) in the reached continuum space, with constant coefficient one, satisfying
\[
       \mathcal W_N(h_x)\subseteq
              E_{B_N(x)}:=\operatorname{span}\{h_y:y\in B_N(x)\}
                                                                  \tag{5}
\]
whenever the ball is finite.

**Proof.** In both systems take half words formed from 1 by multiplications followed by positive steps. Their Gram matrices agree because reversal by self-adjointness joins two free-end waits into one positive wait. Thus taking corresponding vectors gives a unital isometry \(U\) from the closed reached continuum span into the atomic \(L^2\). For real observed \(u\) and its representative \(g_u\), prepending gives
\[
                    P M_{g_u}U=U K M_u .
\]
The reached continuum span reduces \(K\) by self-adjointness and invariance under the unit letter. It is invariant under \(M_u\), since \(K M_u\) takes it into itself and \(K\) is injective on its orthogonal complement. For stationary mass \(w_x>0\) put \(h_x=U^*(\mathbf 1_x/w_x)\). Its constant coefficient is one. Taking adjoints and using reversibility gives \(M_uK h_x=\sum_y P(x,y)g_u(y)h_y\) for a finite row, proving (5) by iteration. \(\square\)

## 3. Reaching a regular frequency in linear cost

Write \(\mathcal D=\{u-v:u,v\in S,\ u\ne v\}\). For \(T\ge1\) call \(p\) regular at scale \(T\) if
\[
                         |D(p,h)|>T\quad(h\in\mathcal D).           \tag{6}
\]
A step \(p\to p+u\), \(u\in S\), will be called admissible if
\[
           2D(p,u-v)+Q(u-v)\ne0\quad(v\in S,\ v\ne u).             \tag{7}
\]
For a vector \(h\) with \(\widehat h(p)\ne0\), this step can be made at cost at most \(|S|\). Indeed
\[
        \widehat{M_fK^t h}(p+u)
         =\sum_{v\in S} c_v e^{-tQ(p+u-v)}
                                        \widehat h(p+u-v).
\]
By (7) the \(v=u\) term has a multiplier distinct from all others. Grouping equal multipliers and applying the Vandermonde determinant at \(t=1,\ldots,|S|\) shows that at least one of these positive waits gives a nonzero coefficient. Only the chosen wait may depend on the starting vector.

**Lemma Q2.** There is a finite constant \(C_0\) such that from every \(p\in\Gamma\) one can reach a frequency regular at scale \(T\) in at most \(C_0 T\) admissible steps, for every \(T\ge1\).

**Proof.** Let \(m(p,T)\) be the minimal admissible length, allowing infinity. Suppose some sequence \((p_j,T_j)\) has \(m(p_j,T_j)/T_j\to\infty\). By subselection each of the finitely many \(|D(p_j,h)|/T_j\) is either bounded or tends to infinity. Among such sequences minimize the number of bounded members, writing \(\mathcal D_0\) for their set. This set is nonempty, since otherwise (6) already holds eventually. Put \(W=\operatorname{span}_\mathbb R \mathcal D_0\), with orthogonality taken for \(D\).

Let \(\pi_W\) be orthogonal projection onto \(W\) and write \(H(q)=\max_{u\in S}D(\pi_W q,u)\). At a current position \(q\) choose a maximizing \(u\) with \(\pi_W u\ne0\). Such a choice is possible because \(S=-S\) spans, so the maximum is positive when \(\pi_W q\ne0\) and all choices tie otherwise. For \(v\ne u\) with \(u-v\in W\), \(D(q,u-v)\ge0\), so (7) holds against that competitor. Moreover
\[
               H(q+u)\ge H(q)+Q(\pi_W u)\ge H(q)+c_0
\]
for some fixed \(c_0>0\) by finiteness.

Choose integers \(m_j\) with \(m_j/T_j\to\infty\) so slowly that \(m_j\le m(p_j,T_j)/2\) and \(m_j=o(|D(p_j,h)|)\) for every \(h\in\mathcal D\setminus\mathcal D_0\). This is possible by the finite list, interpreting an infinite minimal length as no restriction. For \(u-v\notin W\), the corresponding pairing stays unbounded in absolute value throughout \(m_j\) steps, since each step changes it by at most a fixed constant. Thus (7) holds also for these other competitors for large \(j\). After \(m_j\) greedy steps to \(p'_j\), every previously unbounded scaled pairing still tends to infinity in absolute value. Also \(H(p'_j)/T_j\to\infty\), so at least one previously bounded pairing tends to infinity in absolute value after a subselection. Indeed every \(\pi_W u\) is a fixed linear combination of members of \(\mathcal D_0\). Pass to a further subsequence to make all scaled absolute pairings bounded or divergent. But \(m(p'_j,T_j)/T_j\to\infty\), since a path from \(p'_j\) could be appended to the admissible prefix. This contradicts minimality. \(\square\)

## 4. Diagonal interpolation from a single real Fourier sum

For \(p\in\Gamma\) put \(z(p)_i=\exp[-2D(p,e_i)]\) in the chosen integer basis, so \(z(p)^w=\exp[-2D(p,w)]\). This map is injective. The central word identity is as follows.

**Lemma Q3.** For each integer \(k\ge1\) there are \(N\le C_1 k\) and a scalar function \(H_k\ge0\) on \(\Gamma\), strictly positive at every frequency regular at scale \(C_1 k\), such that for every Laurent polynomial \(F\) with coordinate exponents of magnitude at most \(k^2\), the diagonal operator
\[
 \chi_p\ \longmapsto\ e^{-NQ(p)}
            \left(\sum_{g\in G} H_k(g^{-1}p) F(z(g^{-1}p))\right)\chi_p
                                                                  \tag{8}
\]
is a linear combination of length-\(N\) words in \(K,M_fK\). The same conclusion with any fixed multiple of \(k^2\) holds after enlarging \(C_1\). The filter \(H_k\) and \(N\) are common to all polynomials at that \(k\).

**Proof.** Schedule \(h\) occurrences of \(M_fK\) at positions \(0\le t_1<\cdots<t_h<N\) counted from the left, padding every other position with \(K\). Thus the word is
\[
        K^{t_1}M_f K^{t_2-t_1}M_f\cdots M_f K^{N-t_h}.
\]
For a choice of frequencies \(W=(w_1,\ldots,w_h)\in S^h\), define
\[
         a_{W,i}=Q(w_i)+2D\left(w_i,\sum_{l>i}w_l\right),
         \qquad E_{W,i}(p)=a_{W,i}+2D(p,w_i).
\]
Its contribution to the word at \(\chi_p\) is
\[
     e^{-NQ(p)}
       \left(\prod_i c_{w_i}\right)
              e^{-\sum_i t_i E_{W,i}(p)}\,
                         \chi_{p+\sum_i w_i}.                      \tag{9}
\]
Indeed \(E_{W,i}\) is the increment of \(Q\) when adding the \(i\)-th frequency to \(p\) plus all frequencies to its right. Telescoping gives (9). No inverse heat is needed.

### A repeated template and short comparisons

Fix an ordering of \(S\) and form one finite list \(A_0\) by concatenating the following sublists.

* First list every \(v\in S\) once. These positions will distinguish permutations.
* For every \(v\in S\) append \((v,v)\).
* For every ordered pair \(v,w\in S\) append \((v,w,v)\).

Every frequency occurs \(3+3|S|\) times, hence the list has sum zero by \(S=-S\). The repeated entries of the short sublists will test the norms and pairings of the permutation.

For each \(b\in S\) create a block \((A_0,b)\) of common length \(m_0\). Concatenate \(k\) such blocks for the first \(b\), then \(k\) for the second \(b\), and so on. Call the full template \(V=(v_1,\ldots,v_h)\), with \(h=m_0|S|k\). Its sum is zero, its individual frequencies have equal multiplicities, and each block has sum \(b\). For \(i<j\) with \(j-i\le2m_0\), compare the scheduled times by the shift
\[
            (\mathcal T_{ij}F_0)(t)=F_0(t+e_i-e_j)
\]
on expressions depending on \(t\). On the term (9) this acts by the scalar \(\exp[-E_{W,i}(p)+E_{W,j}(p)]\).

When \(w_i=w_j\), the relevant energy difference is independent of \(p\) and of the distant suffix, since
\[
             E_{W,i}(p)-E_{W,j}(p)
                     =2D\left(w_i,\sum_{l=i+1}^{j}w_l\right).
\]
Let \(\mathcal A\) be the fixed finite set of all numbers \(2D(v,u_1+\dots+u_l)\), \(v,u_i\in S,\ 1\le l\le2m_0\). For each of the above pairs define a polynomial
\[
      P_{ij}(X)=
       \prod_{\substack{a\in\mathcal A:\\
                 v_i\ne v_j\ \text{or}\ a\ne a_{V,i}-a_{V,j}}}
                              (X-e^{-a})^2 .                       \tag{10}
\]
Use the product over the pairs of \(P_{ij}(\mathcal T_{ij})\) on the scheduled word. This is a finite linear combination of words. Each position participates in at most \(4m_0\) pairs, each polynomial has degree at most \(2|\mathcal A|\), and all shifts commute. Therefore every coordinate of the schedule moves by at most
\[
                              D_0=8m_0|\mathcal A| .
\]
Leaving this much slack at both ends and spacing consecutive times by at least \(2D_0+1\) suffices. The reserve is **independent of \(k\)**.

### The surviving choices of frequencies

A term (9) not killed by these comparisons must satisfy, whenever the compared entries \(w_i,w_j\) coincide,
\[
                    v_i=v_j,\qquad
                    a_{W,i}-a_{W,j}=a_{V,i}-a_{V,j}.             \tag{11}
\]
In each first list of a block the \(w_i\)'s must therefore all be distinct, since the corresponding \(v_i\)'s are distinct. They exhaust \(S\), giving a permutation \(\sigma\) of \(S\) on these positions. Every other \(w_j\) in the block equals one of these \(w_i\), so (11) forces \(w_j=\sigma v_j\) there as well. The first lists of consecutive blocks are within the comparison range. Matching their equal \(w_i\)'s shows that the permutation is the same in every block.

On each two-term sublist \((v,v)\), (11) gives \(2Q(\sigma v)=2Q(v)\). On the two outside positions in \((v,w,v)\), it gives
\[
              2D(\sigma v,\sigma w+\sigma v)=2D(v,w+v).
\]
Thus the permutation preserves every pairing on \(S\). Since \(S\) spans, it extends to a linear isometry \(g\) preserving \(S\). For instance, the norms of all linear combinations are unchanged, so every linear relation is respected. The only possibly surviving choices are therefore \(W=gV\) with \(g\in G\).

For each such \(g\), \(a_{gV,i}=a_{V,i}\) and \(E_{gV,i}(p)=E_{V,i}(g^{-1}p)\). The coefficient \(\prod c_{g v_i}\) equals the same nonzero constant for every \(g\), since the template has equal multiplicities. The product of the comparison polynomials evaluates to \(\Psi_k(g^{-1}p)\) where
\[
       \Psi_k(q)=\prod_{i<j,\ j-i\le2m_0}
                    P_{ij}\left(e^{-E_{V,i}(q)+E_{V,j}(q)}\right).
\]
This is nonnegative by (10). When \(v_i=v_j\), the relevant root is omitted, giving a strictly positive factor. Otherwise
\[
           E_{V,i}(q)-E_{V,j}(q)
               =a_{V,i}-a_{V,j}+2D(q,v_i-v_j)
\]
where the first two terms have magnitude \(O(k)\) by the template length, while the excluded scalar set \(\mathcal A\) is fixed. Thus all factors are strictly positive whenever (6) holds with threshold \(C k\) for a sufficiently large fixed \(C\).

### The quadratic range

All surviving choices have zero endpoint. After removing the common nonzero scalar \(\exp[-\sum_i t_i a_{V,i}]\prod_i c_{v_i}\), the filtered word therefore acts diagonally at \(\chi_p\) by
\[
         e^{-NQ(p)}\sum_{g\in G}\Psi_k(g^{-1}p)
                              z(g^{-1}p)^{\sum_i t_i v_i}.          \tag{12}
\]
For a fixed positive integer \(J_0\) to be chosen, reserve an extra interval of \(J_0 k\) possible shifts in each of the \(|S|\) groups of \(k\) blocks. Explicitly, for the \(i\)-th position in the \(b\)-group of index \(j=0,\ldots,|S|-1\), take baseline times
\[
             t_i^0=D_0+(2D_0+1)(i-1)+jJ_0 k .
\]
Add to every position of a block in that group a common integer between zero and \(J_0 k\), nondecreasing from block to block within the group. This preserves the spacing above. Take the common \(N\) larger by \(D_0+1\) than the greatest possible time. It is at most \(C'k\).

The sum of the shifts over those \(k\) blocks may be any integer from zero through \(J_0 k^2\), by taking consecutive integer values in the requisite multiplicities. The weighted spatial exponent in (12) is consequently
\[
              w_0+\sum_{b\in S} n_b b,\qquad
      w_0=\sum_i t_i^0 v_i,\qquad 0\le n_b\le J_0 k^2 .
\]
Since \(S=-S\) generates \(\Gamma\), express the signed coordinate basis as fixed sums from \(S\). Choosing \(J_0\) sufficiently large, the variable part covers the entire requested integer cube of exponents, also for any prescribed constant multiple of its side. Absorb \(z(q)^{w_0}>0\) into \(H_k(q)=\Psi_k(q)z(q)^{w_0}\). Taking linear combinations proves (8) on every character. The word identities are identities of bounded operators, either by the finite word sums themselves or by the Gaussian factor against finitely many exponential weights at each \(k\). Thus they apply also to vectors of infinite Fourier support. \(\square\)

## 5. Independent growth near each selected frequency

The next steps use shifts that stay away from the finite collection of hyperplanes through the origin with normals in \(\mathcal D\). Let
\[
                 T_* =1+\max_{u,v\in S}
                         \big(Q(u-v)+|Q(u)-Q(v)|\big).
\]
If \(p\) satisfies (6) with \(T_*\), every step is admissible, and the numbers \(Q(p+u)\) for \(u\in S\) are pairwise distinct. Also \(p\) has trivial stabilizer in \(G\), because the numbers \(D(p,u)\) are distinct, and \(S\) spans.

There are finitely many open chambers specified by the signs of the pairings in (6). Inside each nonempty chamber choose \(r\) independent lattice vectors \(b_1,\ldots,b_r\), possible by openness, scaling and rational density. Express each \(b_i\) as a finite path of letters of \(S\) with sum \(b_i\). Let \(J_1\) bound the lengths of all these finitely many paths, over all chambers. Choose \(T_1>T_*\) so that \(T_1-T_*\) exceeds the absolute pairing of any path prefix with any element of \(\mathcal D\).

If \(p\) is regular at scale \(T_1\), use its own chamber. Any concatenation of its chosen paths stays regular at scale \(T_*\). A completed path adds pairings of the same strict signs as the starting ones, while an unfinished prefix costs less than the margin. In particular for \(l_i\in\mathbb N_0\) with \(\sum_i l_i\le k\) we can reach each of the \(\binom{k+r}{r}\) distinct frequencies
\[
                            p+\sum_i l_i b_i                        \tag{13}
\]
in at most \(J_1 k\) letters, through regular intermediate points.

**Lemma Q4.** Suppose a finite vector \(h\) is supported in \(Gp\), with \(\widehat h(p)\ne0\) and \(p\) regular at scale \(T_1\). For every endpoint (13), a word combination of length at most \(|S|J_1 k\) gives a vector supported in its \(G\)-orbit with nonzero coefficient at that endpoint. Each word uses at most \(J_1 k\) nonconstant insertions.

**Proof.** At an intermediate regular point \(q\) assume the current vector is supported in \(Gq\) with nonzero \(q\)-coefficient. Apply \(M_fK\). The resulting frequencies have the form \(g(q+v)\) with \(v\in S\). To make the chosen step \(u\), multiply this vector by a polynomial in \(K\) of degree at most \(|S|-1\), equal to one at \(e^{-Q(q+u)}\) and zero at each of the other distinct \(e^{-Q(q+v)}\). Only \(G(q+u)\) survives. The coefficient at \(q+u\) comes from the unique starting point \(q\) and letter \(u\). Indeed a contributing term \(g(q+v)=q+u\) first forces \(v=u\) by the energies, then \(g=I\) by the trivial stabilizer at the next regular point. The coefficient is multiplied by \(c_u e^{-Q(q)}\ne0\). Iteration proves the assertion. The polynomial can use a constant term, corresponding simply to zero further applications of \(K\) after the insertion already preceded by heat. \(\square\)

We now combine these facts without projecting any discrete operator onto a prescribed frequency. Write \(M_G=\max_{g\in G}\|g\|_{\infty\to\infty}\).

**Lemma Q5.** There exist constants \(C_2,C_3,c>0\) depending only on the fixed continuum probes and quadratic form such that for every \(k\ge1\) and \(1\le J\le k\), if the support of \(\widehat h\) contains \(p_1,\ldots,p_J\) with
\[
              \|gp_i-g'p_j\|_\infty>C_2 k
                     \quad(i\ne j,\ g,g'\in G),
\]
then
\[
                 \dim\mathcal W_{\lceil C_3 k\rceil}(h)
                                   \ \ge\ c J k^r .                 \tag{14}
\]

**Proof.** Put \(A_1=A J_1\), so all the endpoint paths above displace frequencies by at most \(A_1 k\). Choose an integer \(R_0>2M_G A_1\). In Lemma Q3 allow coordinate exponents of magnitude up to
\[
                          |G|(R_0+1) k^2 .
\]
Let \(C_1\) be its constant for this choice. By Q2 and the positive-wait Vandermonde rule, for each \(i\) separately, in at most \(C_4 k\) steps we obtain a vector \(h_i\in\mathcal W_{\lceil C_4 k\rceil}(h)\) with a nonzero coefficient at \(q_i\), regular at scale \(\max(C_1 k,T_1)\). We have \(\|p_i-q_i\|_\infty\le A C_4 k\) after enlarging \(C_4\) for rounding. Thus we may choose \(C_2\) large enough to guarantee sup distances exceeding \(4R_0 k\) between any two distinct orbits \(Gq_i,Gq_j\), for example \(C_2=4R_0+2 M_G A C_4+1\). The constants in the interpolation and the margin were chosen before this last separation constant.

Consider the union of the integer cubes of radius \(R_0 k\) around every point of every \(Gq_j\). For each \(i\) a Laurent polynomial \(F_i\) within the chosen degree bound can be made one at \(z(q_i)\) and zero at every other \(z(p)\) from this union. Here and below, specifying a polynomial at a frequency means evaluation at its \(z\)-tuple. To see the interpolation, on a single integer cube of radius \(b=R_0 k\), Laurent exponents in \([-b,b]^r\) give an invertible evaluation matrix. Index the columns by negative offsets and factor out the common center factor in each column. The matrix on the offsets is \(\exp(2D(u,v))\). Its strict positive definiteness follows by the exponential series, since a null vector would annihilate all tensor powers of the distinct offsets, hence all polynomials on a finite set of distinct points. On each cube containing \(q_i\), take its cardinal polynomial there. On a cube missing \(q_i\), some cardinal polynomial for a point \(u\) is nonzero at \(q_i\), since the sum of the cardinal polynomials is identically one. Multiply that polynomial by a coordinate factor \(z_l-z(u)_l\) nonzero at \(q_i\). This vanishes on the entire cube and costs at most \(b+1\) per coordinate. Multiplying over the at most \(|G|J\) cubes and normalizing at \(q_i\) gives \(F_i\), since \(|G|J(b+1)\le |G|(R_0+1) k^2\). Cubes around members of the same orbit may overlap.

Apply (8) with \(F_i\) to \(h_i\). In the union of the smaller cubes of radius \(2A_1 k\) about the same centers the result is supported on \(Gq_i\), with nonzero coefficient at \(q_i\). Indeed all \(g^{-1}p\) from these smaller cubes belong to the interpolation union by the norm bound \(M_G\). The surviving terms at \(q_i\) all have \(g^{-1}q_i=q_i\) and \(H_k(q_i)>0\), so no cancellation occurs. The coefficients elsewhere are unrestricted.

Apply the words in Q4, and **test** their outputs only on the union of cubes of radius \(A_1 k\) about the orbit centers. No coefficients from outside the preceding smaller cubes can enter this test because of the bound on nonconstant insertions. Within it the output is exactly the one from the finite vector on \(Gq_i\), and that entire finite output remains in the test region. The endpoints (13) give at least \(\binom{k+r}{r}/|G|\) distinct orbits for each \(i\). Choosing one vector for each such orbit gives independent vectors, by disjoint support after the test. The tests for different \(i\)'s are disjoint too. The combined cost from Q2–Q4 is at most \(C_3 k\). This proves (14). \(\square\)

## 6. Necessity, rank and the frequency incidence count

Taking \(J=1\) in Q5 for \(h=1\) gives \(\dim\mathcal W_k(1)\ge c'(1+k)^r\) after rescaling the length by a constant. Conversely all such words are supported at frequencies with sup norm at most \(Ak\), giving the matching upper bound. The propagated half words with unit waits span \(K\mathcal W_k(1)\), since \(K1=1\), and \(K\) is injective. This proves (3) directly, including for highly symmetric probes whose instantaneous image has few coordinates.

For a site \(x\), let \(\mathcal S_x=\operatorname{supp}\widehat h_x\). An infinite support contains \(k\) points with orbits separated as in Q5 at every prescribed \(k\), since the forbidden region around finitely many finite orbits is finite. Thus by (5) and (14), \(|B_R(x)|\ge c''R^{r+1}\) at every sufficiently large radius, interpreting infinite balls as satisfying the bound. Conversely if the ball upper bound is \(o(R^{r+1})\) uniformly along even a sequence of radii, choose a single sufficiently large such radius and \(k\) proportional to it so that (14) with \(J=k\) is impossible at any site. A maximal family of separated support points then has fewer than \(k\) members. Each remaining point lies within \(M_G C_2 k\) of one of the orbit points of that family, by applying the inverse of one group element to a failed separation inequality. It follows that
\[
                         \sup_x|\mathcal S_x|\le T<\infty .          \tag{15}
\]

Now suppose (1) holds but the sum in (2) diverges. There is a subsequence \(m\to\infty\) with \(L(2^m)/2^m\to0\), since a fixed positive lower bound for this ratio eventually would force convergence. Along \(R=2^m-1\) the hypothesis giving (15) follows. No eventual polynomial upper bound on the whole function \(L\) is required.

To use (15), take one admissible path from \(0\) to a point \(q_0\) regular at scale \(T_1\), supplied by Q2 with a constant length bound. Use the \(r\) chamber vectors \(b_i\) of that point in (13). For the full lattice of nonnegative tuples \(l=(l_1,\ldots,l_r)\), put
\[
                  p(l)=q_0+\sum_i l_i b_i,\qquad
                  I_l=\{x:p(l)\in\mathcal S_x\}.
\]
All the \(p(l)\) are distinct. The same path from \(0\) followed by any of the chamber concatenations consists of admissible steps. Since every \(h_x\) has constant coefficient one, the incoming Vandermonde rule of Section 3 gives some word starting at \(h_x\), of length at most \(C_5(1+\|l\|_1)\), with nonzero coefficient at \(p(l)\). By (5) some site in that ball belongs to \(I_l\). This argument does not require an individual character to belong to the reached space.

Take \(C_5\) an integer. For each \(l\) with \(C_5(1+\|l\|_1)\le R\), balls of this radius about \(I_l\cap B_{2R}(o)\) cover \(B_R(o)\). A site belongs to at most \(T\) of the sets \(I_l\). Summing incidences and counting nonnegative tuples of degree \(j\) gives
\[
  \frac{|B_{2R}(o)|}{|B_R(o)|}
       \ \ge\ \frac1{CT}
            \sum_{j:\,C_5(1+j)\le R}
            \frac{\binom{j+r-1}{r-1}}
             {(1+C_5(1+j))^r L(1+C_5(1+j))}.                       \tag{16}
\]
On the block \(2^{m-1}\le j<2^m\) this contributes at least \(c_6/L(2^{m+c_7})\) for fixed \(c_6>0\) and integer \(c_7\), by monotonicity. Hence the doubling ratio in (16) tends to infinity. Iterating once it exceeds \(2^{r+2}\) gives \(|B_{2^j}(o)|\ge c_8\,2^{j(r+2)}\) for all large \(j\). Yet (1) at \(2^{m-1}\) along the above subsequence gives at most \(C2^{mr} L(2^m)=o(2^{m(r+1)})\). This is impossible. Thus (2) is necessary.

Finally, in \(\mathbb R^n\) with separation \(a\) and jumps at most \(J_*\), disjoint balls of radius \(a/2\) give \(|B_R(x)|\le(1+2RJ_*/a)^n\). If \(n\le r\) this is (1) with \(L=1\), already excluded. This proves the Euclidean obstruction.

## 7. Exact upper constructions when the affine quotient loses directions

For completeness, we justify using \(r\), rather than the dimension of the original flat manifold, in the upper construction. A closed connected flat manifold is a finite free affine quotient of a flat torus by the [Bieberbach theorem as explained in Goldman's *Geometric Structures on Manifolds*, §6.2.1](https://www.terpconnect.umd.edu/~wmg/gstom.pdf#page=158). Let \(F\) denote this finite affine action. Its frequency permutations preserve the union \(S\) because every observed function is invariant and pullback of a character is a phase times the transformed character. Therefore \(\Gamma\) is invariant. On the angle torus of \(\Gamma\) used in Section 2, the action descends to a finite group \(\bar F\) of affine isometries. Indeed for \(p\in\Gamma\), each transformed character still has frequency in \(\Gamma\) and its phase is a character of \(\Gamma\) as a function of \(p\). This defines the affine action, with the quadratic form unchanged.

The reduced action need not be free. Use the **invariant Hilbert subspace** of the angle torus, with multiplication by invariant functions and the restricted heat. Its complete spectral cutoff is exactly the original one. In one direction this follows by the definition of \(S\). In the other, every invariant reduced function in that cutoff lifts isometrically to an \(F\)-invariant function of the same energies on the covering torus, hence is among the original observations. The multiplication and heat words agree by pullback. It does not matter whether the observations reach every invariant function upstairs or downstairs.

[Theorem D, Section 7.1](duality_max.md) supplies labels with \(r\) integer coordinates, of bounded multiplicity and bounded change under observed multiplication. Its proof groups Fourier frequencies by the finite linear part augmented by \(-I\) and uses the equivariant face subdivision of a polytope. It involves no freeness. To check the remaining hypotheses of the construction explicitly, take real orthonormal trigonometric eigenfunctions in the invariant sector. Haar probability realizes their moments. Their spectral expansion represents the kernel obtained by averaging the torus heat kernel in its second variable over \(\bar F\). This has a positive minimum for each fixed positive time and uniformly on any compact interval of such times. The sum of heat multipliers times squared sup norms is finite by the same diagonal estimate as in Theorem D, or by bounded orbit cardinality and Gaussian summability. Finite cubature on the reduced angle torus reproduces all products needed in the conditional construction. Thus Sections 2–6 of Theorem D apply unchanged, giving an exact realization on \(a\mathbb Z^n\) for every \(n\ge r+1\), with full spectral cutoff and all nearest-neighbor pairs allowed in the support.

If (2) is also required, [Theorems E](duality_max_growth.md) and [F](duality_max_embedding.md) replace only the spatial hierarchy of that proof. They yield (1) on the full lattice of dimension \(r+1\), with bounded Euclidean jumps. Include that lattice in higher-dimensional spaces if desired. The construction still satisfies the exact measurement protocol, including every smaller complete cutoff, and can be common to a compact interval of positive heat times. No mixed times were used in the lower proof.

If the band separates points on the original quotient, \(r\) must equal its dimension. Otherwise the angle reduction has positive-dimensional fibers on the cover, whereas a fiber of the finite quotient has only finitely many points. Two different points of the quotient would have the same observed values. This completes Theorem Q. \(\square\)

## 8. Scope and related examples

The rank in (3) can exceed the dimension of the instantaneous observation image. For example, on the square \(r\)-torus the single function \(f=2\sum_{j=1}^r\cos\theta_j\) and the unit already obey the lower result at rank \(r\), even though \(f\) is one real scalar. Its equal-frequency shell is invariant under heat. A finite translation, sign or permutation group need not preserve the individual characters for the argument to apply. For a non-complete list of probes the lower theorem remains valid, while an assertion of full microscopic spectral completeness would require the corresponding continuum or invariant-sector cutoff to have the stated multiplicity.

For a finite affine quotient with no observed nonconstant frequency, the complete cutoff consists only of the unit. A one-point atomic model suffices, with no growth obstruction. For \(r>0\) the results above are conditions on unlimited strictly positive-gap observations at one fixed step, with no simultaneous-product requirement. They are compatible with the strict instantaneous fourth-moment discrepancy in the realizations of Theorem D.

### A four-dimensional free quotient with one nontrivial horizontal sum

Use angles \(x_1,x_2,x_3,y\), cometric
\[
              p_1^2+p_2^2+p_3^2+c p_y^2
\]
with \(c>0\), and the free cyclic isometry generated by
\[
         (x_1,x_2,x_3,y)\longmapsto(-x_2,x_3,x_1,y+2\pi/6).
\]
Its horizontal linear part has cube \(-I\), and every nonidentity power has a nonzero translation on the last circle. The six signed first horizontal frequencies lie in one orbit. At energy cutoff one their invariant real contribution is the single scalar \(f=2(\cos x_1+\cos x_2+\cos x_3)\). No mixed horizontal-vertical frequency qualifies. Pure vertical frequencies must be multiples of six.

* At \(c=1\) the full band is \(\operatorname{span}\{1,f\}\). Its nonconstant instantaneous image has dimension one. Nevertheless \(r=3\) and the sharp Euclidean threshold is four.
* At \(c=1/36\) the band additionally contains \(\cos(6y),\sin(6y)\). The maximum differential rank is two, while \(r=4\) and the sharp Euclidean threshold is five. The probes still do not separate points of the quotient. The automatic separation result at rank four for an ordinary torus in [R1](duality_max_recognition.md) uses all individual characters of the torus cutoff and does not transfer to orbit sums.

In the first case the smooth dimension exceeds the measured frequency rank. In the second case the ranks agree even though the instantaneous observation map loses two differential directions. The growth of the delayed half-word rank distinguishes the two effects.

### Non-invariant lists

For a finite list of arbitrary real trigonometric polynomials and the unit, the same existence and obstruction thresholds hold if one asks only for the unital isometry and all positive-gap stationary words, with no requirement that this list itself form a complete invariant spectral band. For existence, reduce to the \(r\)-torus of \(\Gamma\) and take any complete finite cutoff containing every frequency of the list. Restrict the resulting comparison to the list. Only the complete larger space has spectral completeness asserted by this argument. For necessity Sections 2–6 used just the single real sum (4) and the unit.
