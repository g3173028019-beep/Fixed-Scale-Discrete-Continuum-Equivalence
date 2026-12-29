# Local towers from an exact null vector through the collapsing spectrum

Assume [SC](focus_collapse.md) on a flat \(d\)-torus with all signed basis phases, a fixed positive heat step and compact multiplier errors, at the critical uniform support growth \(V(r)\le C(1+r)^m,\ m=3d+1\). Use symmetric counting coordinates on the sites throughout. The step \(P\) can have negative spectrum. Denote the reached isometry by \(J\), the smooth heat by \(K\), the signed phase multipliers on the sites by \(M_\nu\), and their smooth Fourier shifts by \(T_\nu\). Fix **one** signed phase \(\nu_0\). Every radius below is in the physical support graph. Euclidean critical packing is sufficient for the growth hypothesis.

## 1. Result

For a finite piece \(A\) let \(F_A=\operatorname{ran}(\mathbf1_A J)\) with zero extension, let \(E_A\) be the orthogonal projection onto \(F_A\), and use
\[
 H_A=J^*|_{F_A},\qquad B_A=E_A P|_{F_A},\qquad
 C_{\nu,A}=E_A M_\nu|_{F_A},\qquad
 \mathcal N_A=\{\psi:\operatorname{supp}\psi\subset A,\ P\psi=0\}.
\]
Thus \(H_A\) is injective. We distinguish the exact null space of the **full outgoing map** from the kernel of the principal compression \(P_{AA}\). For a word \(W\) in the individual letters \(K,T_{\pm e_j}\), write \(W_A\) for its finite version with \(B_A,C_{\pm e_j,A}\), respectively. These are auxiliary finite matrices, with no assertion that an isolated shift is an observed local operation. Distinct smooth monomial labels are counted up to nonzero scalars in the twisted algebra of [TA](focus_torus_algebra.md).

**Theorem EC.** There are radii \(R_i\to\infty\), escaping centers \(x_i\), and balls \(S_i\) of radii between \(R_i\) and \(2R_i\) about \(x_i\). For each fixed integer \(l\ge1\), after discarding an initial segment of the sequence, one can find disjoint pieces \(A\subset S_i\) of graph diameter and cardinality at most \(M_l\), and unit vectors \(\psi_{A,j}\in\mathcal N_A\) with these properties.

1. The \(\psi_{A,j}\) are orthonormal. There are at least \(c R_i^m\) in total, with \(c>0\) **independent of \(l\)**. Their projections
   \[
       u_{A,j}=E_A M_{\nu_0}\psi_{A,j}\in F_A,\qquad
       h_{A,j}=H_A u_{A,j}=J^*M_{\nu_0}\psi_{A,j}
                                                               \tag{EC1}
   \]
   are nonzero. The \(u_{A,j}\) are mutually orthogonal. The \(h_{A,j}\) are linearly independent even across the pieces.

2. There are numbers \(\tau_i\to0\) such that, for every \(u\) in the span of the starts \(u_{A,j}\) on a piece and every word \(W\) of length at most \(l\),
   \[
                H_A W_Au=W H_Au .
   \]
   On the entire space spanned by these \(W_Au\), each compressed phase \(C_{\nu,A}\) is isometric, \(P v=B_A v\) as full site vectors, and
   \[
          v\perp\ker P_{AA},\qquad
                 0<\|Pv\|\le \tau_i\|v\|\quad(v\ne0).            \tag{EC2}
   \]
   Thus the phase steps on this space entail no norm loss, and every heat step in the word acts by the actual step, losing at least the factor indicated by \(\tau_i\).

3. For **every** nonzero linear combination \(h\) of all the \(h_{A,j}\), the smooth products \(W h\), one per distinct monomial label of length at most \(l\), are independent. In particular, on any one piece every nonzero combination of starts generates \(\gtrsim_d l^m\) independent finite directions satisfying (EC2). For an individual start \(u=u_{A,j}\), the vectors
   \[
                   \psi_{A,j},\quad u,\quad Pu,\quad
                          \ldots,\quad P^l u                     \tag{EC3}
   \]
   are independent, and \(\|P^{b+1}u\|\le\tau_i\|P^b u\|\) for \(0\le b<l\). In addition to this strictly increasing sequence of spans, the twisted Gaussian identities hold exactly on the starts within the indicated length. For example, when \(4k+2\le l\),
   \[
          C_{\nu,A}^k B_A C_{-\nu,A}^{2k} B_A C_{\nu,A}^k u
                            =e^{-2k^2Q(\nu)}B_A^2 u .
   \]

4. One may prescribe any strictly positive error sequence \(\xi_R\to0\) in advance. On the aggregate span of the \(\psi_{A,j}\), the norm of \(J^*M_{\nu_0}\) is at most \(\xi_{R_i}\). Thus either the projection in (EC1) has singular values tending to zero on many null directions, or \(J^*\) is small on many normalized projected starts, as quantified in Section 5.

In particular for \(d=4\), one may retain one start on each of at least \(c_l R_i^{13}\) disjoint bounded pieces and get independent **physical** lists on their union, each with order \(l^{13}\) nonzero directions in (EC2) in addition to an exact null vector. Enlarging the separation of the retained pieces to distance greater than two costs only a factor depending on \(l\) and the degree bound.

The uniform diameter bound depends on the desired finite length \(l\). An unbounded linearly independent list on a single fixed finite piece would contradict finite dimension. The numbers \(\tau_i\) here need only tend to zero. The faster \(e^{-cR_i^2}\) estimate of [SCL](focus_review_collapse.md) applies to its isolated near-null directions. The gain here is simultaneous control of the whole tower, with its starting link from the exact kernel and its exact intertwining.

## 2. A supply of visible images free of bounded relations

We first give a uniform rank argument on the original complex sequence space. Let \(\mathscr A\) be the full twisted Laurent algebra in \(K,X,T\) of TA over \(\mathbb C\), with boxes \(\mathscr A_r\) spanned by \(A_g\) for
\[
                  |b|\le r,\quad \|v\|_\infty\le r,\quad
                                   \|w\|_\infty\le r^2 .
\]
Here \(g=(b,v,w)\), \(A_g=K^b X^w T_v\). These are operators on unrestricted Fourier sequences when negative time powers occur. They form a formal domain with the group multiplication up to scalar. Only finite relations will be tested.

There is a finite bound, depending just on the number \(s\) of nonzero polynomials and their common support radius \(r\), for the support radius of a nonzero common left multiple. Indeed \(\mathscr A_t\mathscr A_r\subseteq\mathscr A_{t+r}\) by the group law and \(\dim\mathscr A_t=(2t+1)^{d+1}(2t^2+1)^d\). For \(t\) sufficiently large in terms of \(s,r\), the subspaces \(\mathscr A_t p_j\) of \(\mathscr A_{t+r}\) have common intersection of dimension at least
\[
       s\dim\mathscr A_t-(s-1)\dim\mathscr A_{t+r}>0 .
\]
No bound on the coefficients is necessary.

For a root \(x\), put \(h_y=J^*\delta_y\) for counting unit vectors. The rows satisfy \(K h=P h\) and \(T_\nu K h=P M_\nu h\) in the column-of-rows convention. Let \(d_y=T_{\nu_0}h_y-g_{\nu_0}(y)h_y\), with \(M_{\nu_0}\) diagonal of entries \(g_{\nu_0}\). We use the one-sign Gaussian argument of [the algebra review, Section 5](focus_review_algebra.md). There are a fixed nonzero monomial \(D_0\) and a finite set \(\mathcal L\) of invertible monomials such that
\[
  D_0\,\operatorname{span}\{h_y:y\in B_{R-2}(x)\}
        \ \subseteq\ \sum_{W\in\mathcal L} W
                         \operatorname{span}\{d_y:y\in B_R(x)\}.
                                                               \tag{EC4}
\]
To recall the single-sign point, with \(T=T_{\nu_0}\), \(q=e^{-2Q(\nu_0)}\), \(a=2\Delta^2+1\) and \(0\le k\le2\Delta^2\), use
\[
      T^{a+k} K T^{2a-2k} K T^{a+k}
                          =q^{(a-k)^2} T^{2a}K^2T^{2a}.
\]
All shift powers are positive. Expanding the powers modulo translates of the defects leaves at most \(\Delta^2\) two-step geometric progressions in \(k\) at a site. Sites with zero phase contribute zero throughout the range and may be omitted. The Gaussian column has Hankel rank \(\Delta^2+1\) by a Vandermonde determinant after row and column scaling. Eliminating the progressions gives (EC4), with \(\Delta\) a degree bound including possible loops.

Partition any \(S=B_s(x)\), \(R\le s\le2R\), into finite pieces \(A\); let \(Z\) contain both endpoints of all edges between pieces or leaving \(S\). Put
\[
  V=\sum_A J^*M_{\nu_0}\mathcal N_A,\qquad
  V_{\rm bad}=\operatorname{span}\{v\in V:\ p v=0
                                      \text{ for some }0\ne p\in\mathscr A_R\}.
\]
Then \(\operatorname{span}\{d_y:y\in S\}\subseteq V+\operatorname{span}\{d_y:y\in Z\}\). Indeed for a complex linear test \(\lambda\) annihilating this last sum, \(v_y=\lambda(d_y)\) satisfies \(P v=0\) and vanishes on \(Z\). Its restriction to each piece, extended by zero, is null, as is its conjugate. Since \(J^*\) kills all null vectors by heat injectivity,
\[
            \sum_{y\in A}|v_y|^2
                    =\lambda\big(T J^*(\mathbf1_A\bar v)
                            -J^*M_{\nu_0}(\mathbf1_A\bar v)\big)=0 .
\]
Duality gives the inclusion.

For each large \(R\) choose a root \(x\) using [KF](../dimensions_20261227/kernel_freedom.md) with a sufficiently large finite independence test as specified next. Then **simultaneously for every such partition**,
\[
                  \dim(V/V_{\rm bad})\ge c_0 R^m-|Z|            \tag{EC5}
\]
with fixed \(c_0>0\). Indeed a basis of \(V_{\rm bad}\) can be taken among its defining vectors, numbering at most \(|S|\le C'(1+R)^m\). For each such vector \(v\) killed by \(p\), \(Wv\) is killed by \(W p W^{-1}\), of bounded support in terms of \(R,\mathcal L\). Take one nonzero common left multiple \(p_*\) for all these polynomials, or 1 for the empty list. Its radius has a bound depending only on \(R\) and fixed data by the preceding dimension argument. Multiply (EC4) by \(p_*\). The right side now has dimension at most \(|\mathcal L|(\dim(V/V_{\rm bad})+|Z|)\). The left side contains \(p_* D_0 A_g h_x\) for at least \(c_d R^m\) distinct positive words of length at most \(R-2\). Their formal operators are independent by the domain property. All their supports, for all possible choices of \(p_*\), lie in one finite box known before choosing \(x\). Require KF independence on that box, proving (EC5). Taking roots far out also ensures the compactness estimate in Section 5. This proof uses the span of vectors killed by individual bounded relations. The relation can vary arbitrarily with the vector.

## 3. Passing the nearly full collapse to bounded pieces

For each of those roots choose \(S_R\) with inner boundary size \(O(R^{m-1})\) by the shell argument of SC. We show there is a subsequence \(S_i=S_{R_i}\) with the following property. For **any fixed** \(\epsilon>0\), on all sufficiently late balls of the subsequence there are partitions into connected pieces of uniformly bounded size, with
\[
 \begin{split}
    |Z|+\sum_A e_1(A)&\le\epsilon R_i^m,\\
    G_A^0\subseteq F_A,\qquad
    \sum_A\operatorname{codim}_{F_A}G_A^0&\le\epsilon R_i^m,\qquad
    \|Pv\|\le\tau_i\|v\|\quad(v\in G_A^0)
 \end{split}                                                     \tag{EC6}
\]
for some \(\tau_i\to0\) common to all these choices of fixed \(\epsilon\). Bounded size here can depend on \(\epsilon\). The main issue is that the sum of the ranks of \(F_A\) can exceed the rank of \(F_{S_i}\). A single application of SCF on \(S_i\) gives no small bound on this excess.

For each integer \(j\ge1\), partition \(S_R\) into connected pieces of size at most \(M(j)\), with the sum of inner boundary counts at most
\[
                  C_2 2^{-j} R^m+O(R^{m-1}) .
\]
Use the greedy ball-and-sphere argument of SCL on the induced graph of remaining sites with ordinary adjacency. Namely, the next sphere can be required to have size at most \(2^{-j}\) times the current ball by a radius depending only on \(j\), since otherwise the polynomial growth bound fails. Retain the ball, remove the next sphere, and repeat. Use sites of the removed spheres as singleton pieces. Every crossing edge either meets a removed sphere or leaves \(S_R\), giving the bound by bounded degree. The endpoint count \(|Z|\) is bounded by a constant times the same estimate. Pick one such partition \(\mathcal P_{R,j}\) for every \(R,j\). Write
\[
          a_R(j)=R^{-m}\sum_{A\in\mathcal P_{R,j}}\dim F_A .
\]
These numbers are uniformly bounded. Take a diagonal subsequence on which they converge to \(a(j)\) for every \(j\), and let \(a_*=\liminf_{j\to\infty} a(j)\). Choose \(j_i\to\infty\) sufficiently slowly on a further subsequence so that \(a_{R_i}(j_i)\to a_*\), by first selecting levels along the liminf and then realizing their finite tests. Call \(\mathcal P_{R_i,j_i}\) the coarse partition. Its total inner boundary \(e_i\) is \(o(R_i^m)\). No nesting of these partitions is assumed.

Use [SCF, (C1)](focus_review_collapse.md) on each coarse piece \(C\) at the same integer \(k_i\to\infty\) chosen so that \(k_i e_i=o(R_i^m)\). This gives subspaces of the \(F_C\) on which \(\|Pv\|\le\tau_i\|v\|\), \(\tau_i=e^{-\gamma k_i^2/2}\). The total codimension is \(o(R_i^m)\). In detail, with \(b=d/(2d+1)\), the sum of the losses is bounded by
\[
  C_3\sum_C(\dim F_C)^{1-b}(k_i e_1(C))^b+4e_i
        \le C_3\left(\sum_C \dim F_C\right)^{1-b}(k_i e_i)^b+4e_i .
\]
Ignore zero-dimensional pieces. Impose vanishing at all inner boundary vertices in the corresponding input pieces, costing at most \(e_i\) further dimensions. The images under \(P\) are now supported separately in their own pieces. Consequently the direct sum \(Y_i\) satisfies the same norm estimate and has dimension \((a_*+o(1))R_i^m\).

Fix a large level \(j\) with \(a(j)\) within \(\epsilon'\) of \(a_*\) and \(2^{-j}\le\epsilon'\), where \(\epsilon'>0\) will be sufficiently small compared with \(\epsilon\). Use the fine partition \(\mathcal P_{R_i,j}\). A connected fine piece not contained in one coarse piece contains an endpoint of a coarse crossing edge. The total size of all such fine pieces is at most \(M(j)e_i=o(R_i^m)\), as \(j\) is now fixed. Restrict \(Y_i\) by requiring zero on these pieces and on all inner boundary vertices of fine pieces. This costs at most \((C_2\epsilon'+o(1))R_i^m\) dimensions. Each remaining vector belongs to
\[
                \bigoplus_A F_A^{\rm int},\qquad
     F_A^{\rm int}=\{u\in F_A:u=0\text{ on the inner boundary of } A\}.
\]
Indeed restriction of a vector in \(F_C\) to any \(A\subset C\) lies in \(F_A\). On this last direct sum the form \(\|Pv\|^2\) splits by pieces, since each input has no exterior output. Its spectral subspace below or equal to \(\tau_i^2\) is therefore the direct sum of corresponding \(G_A^0\subset F_A^{\rm int}\). Min–max gives this sum dimension at least \((a_*-C_2\epsilon'-o(1))R_i^m\). On the other hand \(\sum_A\dim F_A\le(a_*+\epsilon'+o(1))R_i^m\). Taking \(\epsilon'\) small proves both estimates of (EC6). This is a finite-dimensional comparison of two partitions on each original ball.

## 4. Propagation without losing the visible directions

For each piece use the subspace \(F_0\) of SC, of codimension at most \(2e_1(A)\), where \(P v=B_Av\) and \(H_A B_Av=K H_Av\). For each sign use also \(B_A F_0\) and its preimage under \(C_{\nu,A}\), losing at most another \(4e_1(A)\) per sign. As in SC, on their intersection \(H_A C_{\nu,A}v=T_\nu H_Av\) and \(C_{\nu,A}^* C_{\nu,A}v=v\). Finally impose orthogonality to \(\ker P_{AA}\), costing at most \(2e_1(A)\) dimensions within \(F_A\) by the projection argument of SC. Intersect all these spaces with \(G_A^0\) from (EC6), calling the result \(G_A\). The sum of their codimensions in \(F_A\) is at most \(C_d\epsilon R_i^m\).

Let \(G_A(l)\) be the intersection of the inverse images of \(G_A\) under \(W_A\) for all words of length at most \(l\), including the empty word. These words are taken from the finite alphabet of individual shifts and heat. Their number \(N_l\) is independent of \(i\); hence
\[
       \sum_A\operatorname{codim}_{F_A} G_A(l)
                              \le N_l C_d\epsilon R_i^m .
\]
On \(G_A(l)\) one has exact intertwining for every such word by induction from the right, and every output is in \(G_A\). Alternatively, imposing just one shortest representative per label suffices by induction on length and injectivity of \(H_A\), since words with equal labels differ by scalars after intertwining. The full finite list suffices here.

For each piece restrict \(\psi\in\mathcal N_A\) by \(E_A M_{\nu_0}\psi\in G_A(l)\). The lost dimension of its image under \(J^*M_{\nu_0}\), summed over all pieces, is at most the last codimension bound, since \(J^*M_{\nu_0}\psi=H_A E_A M_{\nu_0}\psi\). In (EC5) take \(\epsilon\) so small in terms of \(l\) that the projected images of these restricted null spaces span at least \((c_0/2)R_i^m\) dimensions modulo \(V_{\rm bad}\). Select a basis of that image from the individual piece images and choose preimages in the respective restricted null spaces. Within the selected span of preimages on one piece, \(E_A M_{\nu_0}\) is injective. Choose an orthonormal basis diagonalizing its positive Gram matrix. This preserves independence of the selected images modulo \(V_{\rm bad}\) and makes the projected starts mutually orthogonal. Different pieces have disjoint supports.

Every nonzero linear combination \(h\) of the selected smooth images is outside \(V_{\rm bad}\). No nonzero polynomial in \(\mathscr A_{R_i}\) can kill it by the definition of that space. In particular the words of length at most \(l\), with one representative per distinct label, are independent on \(h\) as soon as \(R_i\) is sufficiently large. Their count is comparable to \(l^m\) by the positive cone in KF, allowing a constant change of length since \(T_\nu K\) now costs two letters. The matching upper bound follows from the group law. Exact intertwining and injectivity of \(H_A\) give the assertions on each finite piece. The vector \(\psi_{A,j}\) belongs to \(\ker J^*\), hence is perpendicular to all of \(F_A\). This proves (EC2)–(EC3), including independence from the initial exact null vector.

## 5. Compactness and strict phase excess on the same pieces

For \(\psi\in\ker P\), \(J^*\psi=0\), so
\[
          J^*M_{\nu_0}\psi=
           (J^*M_{\nu_0}-T_{\nu_0}J^*)\psi .
\]
The parenthesized operator is the adjoint of the opposite-sign compact multiplier error. Its norm on the complement of a sufficiently large finite coordinate set is at most any prescribed \(\xi_R>0\), by finite-rank approximation. Choose the root in Section 2 outside the \(2R\)-neighborhood of this finite set, enlarging the set along an exhaustion to ensure escape. KF allows this. It follows that the estimate holds on the entire span of the selected null vectors, even as their number increases.

There is a useful dichotomy with actual normalized finite vectors. Put \(s_{A,j}=\|u_{A,j}\|\). Either at least half of the starts have \(0<s_{A,j}\le\sqrt{\xi_{R_i}}\), or at least half have \(s_{A,j}>\sqrt{\xi_{R_i}}\). In the second case \(J^*\) has norm at most \(\sqrt{\xi_{R_i}}\) on the span of those **normalized** projected starts, by orthogonality and the preceding compactness bound. The first case means that the local map from the selected exact kernel directions to their projected phase images has many small positive singular values. No lower bound on \(s_{A,j}\) is asserted.

There is also a pointwise conclusion independent of this dichotomy. On each piece let \(U_A\) be the span of its projected starts, and write \(g=g_{\nu_0}\), \(M=M_{\nu_0}\). For \(0\ne v\in U_A\), the opposite compressed phase is isometric on \(v\) by (EC2). Thus
\[
     \sum_{y\in A} (|g(y)|^2-1)|v(y)|^2
       =\|(I-E_A) M^* v\|^2
       \ \ge\ \sum_j|\langle u_{A,j},v\rangle|^2>0 .             \tag{EC7}
\]
For the inequality, project onto the orthonormal \(\psi_{A,j}\in F_A^\perp\) and use (EC1). In particular at least \(\dim U_A\) distinct sites on that same piece have \(|g(y)|>1\), by the positive index of the diagonal form. Summing gives at least \(c R_i^m\) such sites in the test ball. In the second case of the dichotomy the same argument gives the strict bound \(|g(y)|^2>1+\xi_{R_i}\) at at least half as many sites, by restricting to the large singular directions. The strict excess need not be uniform in \(i\).

This completes EC. \(\square\)

## 6. One pointed sequence with unbounded finite lengths

One can choose **one** further pointed sequence witnessing the towers for an unbounded set of lengths. On \(S_i\) put the uniform probability and, for each \(l\), mark the union of the pieces of its construction having at least one selected start. Give the mark value zero before that construction is available. Since each such piece has at most its cardinality of starts, the fraction marked is at least a fixed \(p>0\) eventually for every \(l\), independent of \(l\).

Pass to a subsequence on which the probabilities of every finite binary pattern of marks converge. The consistent limiting cylinder probabilities define a probability law on binary sequences, for instance by successively subdividing a unit interval into subintervals of the specified lengths. Every mark has probability at least \(p\); the event of infinitely many marks has probability at least \(p\) by continuity from above applied to the unions of the tails. Choose a sequence in that event outside the countable union of zero-probability cylinders. By a diagonal choice of indices and vertices \(y_i\in S_i\), every fixed prefix of this sequence is eventually attained at \(y_i\). Thus for each of its infinitely many marked lengths \(l\), a corresponding piece with a tower lies in the fixed ball \(B_{M_l}(y_i)\), for all sufficiently large \(i\).

In the **algebraic ultrapower** at these vertices each such finite list retains exact linear independence over the scalar ultrapower field. Indeed each list has fixed finite length and independence at all sufficiently large indices. The norm ratios in (EC3) are infinitesimal, while none of the powers vanishes there. In an ordinary pointed limit of the bounded counting-matrix entries the small factors can disappear. There is still an ordinary rank statement: on each marked piece orthonormalize the space generated by one start up to length \(l\), and adjoin its orthogonal exact null vector. By (EC2) the full outgoing norm on this whole orthonormal space is at most \(\tau_i\). Extract a pointed subsequence with stabilized finite graph neighborhoods, converging matrix entries and converging finite orthonormal lists, diagonally over the marked lengths. The degree bound, fixed piece sizes at each length, and bounded counting entries suffice. In that ordinary limit the ball \(B_{M_l}\) supports at least \(1+c_d l^m\) independent exact kernel directions for every marked \(l\). This last assertion is about the limiting symmetric contraction; no stochasticity of its entrywise limit is needed.

The theorem forces arbitrarily long finite towers on one pointed sequence, with an explicit distinction between exact independence and loss of norm in the limit. It supplies a necessary local condition at the critical exponent. It does not exclude a variable, increasingly ill-conditioned family of local pieces or settle the unrestricted integer threshold.
