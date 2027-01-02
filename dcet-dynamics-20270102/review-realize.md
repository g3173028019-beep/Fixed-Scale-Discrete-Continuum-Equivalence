# Bounded degree and reversibility at finite schedules

**Main conclusions.** RR gives reversible bounded-degree realizations for arbitrary finite likelihood tuples and finite positive clock lists, even with zeros, with \(N_\pi(e^{-u})\) bounded by a polynomial in \(1+u\). The stronger positive-floor conclusion of the directed construction needs strictly positive smooth-side likelihoods under reversibility. RX and RZ give a single separating table on every flat torus of dimension \(d\ge3\) whose concentrated directed minimum on a compact positive interval is \(d\), yet no reversible bounded-degree model works on **any infinite set** of distinct clocks. In dimension four this gives four directed coordinates versus no bounded-degree reversible graph. Arbitrarily small uniform-letter noise changes the latter answer to the sharp five-coordinate realization by RY.

## 1. Review of the directed construction

I checked [RT, RP and RM](realize.md) in §§11–13. The finite-clock and interval statements hold under their stated hypotheses. Four details affect the comparison.

* In the unsplit tree of RT, arrival at outward depth \(j\) has probability \(u^{2j-1}\). The immediate turn and the one-step delayed turn therefore give first-return masses \(p u^{2j-1}\) and \(p u^{2j}\) at lengths \(2j,2j+1\), in addition to the hold at one. At positive elapsed times a root start has total root probability \(p\), and the last split is independent and uniform. This gives (RT3) for positive lengths. At zero length the specified asymmetric root vectors give \(b_0a_0=1\) directly. Thus adjacent signed excursions have the correct coefficient too.
* On the even path of length two, the entrance and turn are the only edges. The entrance averages over the stored first control only on the constant row. Each \(\lambda\) is canceled by the single inverse factor on the turn. The last-letter summation vanishes in the continuum high excursion with all other parameters held fixed. For length three the additional middle letter and gap occur at the turn. The same cancellations apply with the product taken in the order written, including the reversed list of stored inward symbols.
* On a four-port node the empty product contracts to \(u_0v_0+\langle u',v'\rangle\). The \(O\) port supplies exactly the second term. For any nonempty product the only port occurring at an interior visit to this node is \(P\). Thus the pivot inserted at each such visit is precisely \(e e^*\), while first-return subpaths through a child give the complementary projections. Empty inner paths are essential when the excursion through a child has length two. The killed scalar contraction is bounded by \(1/8+(13/16)/2+2/16=21/32\), sufficient to install the two extra lanes. The level-mass estimate follows by equating the two flows across each ordinary parent edge, an identity on the scalar tree independent of reversibility of the lifted signed steps.
* For the conversion from edges to sites it is \(\nu M_{s,i}\), as a whole destination row, that must be independent of \(s\). Nonroot sources have zero perturbation after the sign average. At a root source the quadrature integral leaves just mode zero, for which the entrance factor is independent of the first control. In RP the norm of the entering zero-mode vector is independent of the stored first gap as well. In RM the same assertion holds after projection to each target subspace. The interval construction uses a fixed positive splitting \(0<a<\min S\), so none of the norm estimates deteriorates at an endpoint. After the centered conversion, summing the letter at one arrival gives \((1-\gamma)N_{s,i}+\gamma P_s/q=M_{s,i}\), including the initial arrival when weighted by \(\nu\). Conditional site labels therefore require no control input.

None of these arguments bounds the polynomial growth of jump balls. The additional question here is whether removing Euclidean positioning also removes the **reversible** obstruction. At a finite list of clocks, it does for the law itself.

## 2. Finite-clock result

Let \(X\) be a closed connected Riemannian manifold with probability volume, \(K_s=e^{-sL}\) its heat, and \(f_i\ge0,\ \sum_i f_i=1\) a finite continuous likelihood tuple. Delete identically zero letters. Fix an arbitrary nonempty finite list of strictly positive times. The word law uses each site's conditional letter distribution and a transition at the chosen gap between successive readings.

**Theorem RR.** There is a countable model with one stationary law and one readout, reversible positive semidefinite stochastic steps for all the clocks, and a bounded-degree common jump graph. It gives the exact law of all mixed words. All steps are irreducible and aperiodic and the stationary weights \(\pi_x>0\) have
\[
                         \sum_x\pi_x^\alpha<\infty
                              \qquad\text{for every }\alpha>0 .
\]
One can prescribe any finite heat-energy cutoff in advance and obtain an isometric unital copy of that band, with precisely those eigenvalues and multiplicities at and above the corresponding step threshold. The readout can be deterministic. No pairwise commutation on the unmeasured directions is asserted.

The cutoff assertion concerns the spectrum and action. The deterministic site mark can differ from the isometric image of its smooth likelihood by a vector killed by the steps. The observable conclusion concerns the positive-gap words, with no zero-gap identification. Compare the earlier [D](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/equivalence_20261227b/degree.md) and [sparse lemma](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/equivalence_20261227b/degree_sparse.md) for a one-clock complete-band model with the marked isometry itself and a different return graph. Here the projection alphabet accommodates arbitrary continuous likelihoods, including zeros, and the copying scheme gives the stated concentration.

There is one genuine distinction from the directed conclusion of RP. A common strictly positive lower bound on the probabilities of all present letters is possible under reversibility **if and only if** \(\min_X f_i>0\) for every such letter. This distinction does not require a separating alphabet. In particular for the two likelihoods \((1\pm\cos x)/2\) on a circle, RP gives a positive floor but no reversible model can have one.

The proof will use two principles. Arbitrary observed likelihoods are treated by a direct sum on which the marks are projections, eliminating the need to perturb the alphabet at its boundary. In bounded degree, exponentially large families of high-energy directions can be used. The price of duplicating them for symmetry can be absorbed by a faster choice of spectral thresholds. A separate replication by finite suffix codes puts the same low space everywhere while retaining all positive Rényi orders.

### 2.1. The exact floor condition

Suppose the reversible model has site likelihoods at least \(\delta>0\). At one listed tick form propagated word halves, beginning with the constant and preceding each inserted multiplication by at least one heat step on the output side. Their closed span \(W\) reduces the heat by self-adjointness. It contains \(M_i W\): project \(M_i W\) onto \(W^\perp\), apply the heat and use the defining closure and injectivity. Thus \(W\) contains every polynomial in the marks. A pairing of two such halves is an observed linear combination by reversal, and the same is true with a central insertion of a single likelihood. There is a positive gap on each side of the insertion when that half is nonconstant. Consequently the inequality
\[
             \langle v,M_i v\rangle\ \ge\ \delta\|v\|^2
\]
valid on the discrete halves holds on all of \(W\) by transfer and continuity. Testing on polynomials of \(f_i\) and then continuous approximations to a bump below \(\delta\) proves \(f_i\ge\delta\) by full support. Conversely, if the minima are positive, choose \(0<\delta<\min(1/q,\min_i\min_X f_i)\). Use the theorem for \((f_i-\delta)/(1-q\delta)\), and independently retain the resulting letter with probability \(1-q\delta\), otherwise emitting a uniform letter. This yields the required floor without changing the steps.

## 3. A projection-valued alphabet and rapidly decaying layers

Put \(\mu_i=f_i\,d\mu\), \(p_i=\mu_i(X)>0\), and work on
\[
      \widehat H=\bigoplus_i L^2(X,\mu_i),\qquad
      Jv=(v,\ldots,v),\qquad \widehat T_s=J K_s J^* .
\]
Here \(J\) is an isometry. The projections \(D_i\) onto the summands satisfy \(J^*D_iJ=M_i\). Thus the original law is exactly the stationary law of the projection alphabet on this direct sum. All measures are finite, the constant is \(J1\), and the heat kernel at a positive time is the ordinary strictly positive kernel independent of the two summand labels. This auxiliary system has a nullspace, which is allowed throughout.

Use half-times \(s\) of the prescribed list and let \(s_*>0\) be their minimum. Take \(R\ge2\) large compared with the requested cutoff. With real orthonormal eigenfunctions \(\phi_j\) of \(L\) of energies \(E_j\), put \(\Phi_j=J\phi_j\). Write
\[
       T_s=\widehat T_s-\sum_{E_j<R}e^{-sE_j}\Phi_j\Phi_j^* .
\]
The finite sum has uniformly positive kernel for all these times once \(R\) is sufficiently large, by the uniform convergence of the heat series. We construct a symmetric sparse lift of \(T_s\).

Let \(W_1=\operatorname{span}\{D_i\Phi_j:E_j<R\}\) and for \(k\ge2\) take \(W_k\) to be the sum of \(W_{k-1}\), all \(D_i T_s W_{k-1}\), and all \(D_i\Phi_j\) with \(E_j<R k^4\). The spaces reduce the \(D_i\), and their union is dense by density of \(L^2(d\mu)\) in each \(L^2(\mu_i)\) and \(\mu_i\le\mu\). Decompose \(W_k\ominus W_{k-1}\) by the letters, putting \(W_0=0\), and choose real orthonormal bases in these blocks. Call them raw basis vectors, of level \(k\). Level one is the head. The operators \(T_s\) move levels by at most one, by construction and symmetry. There are constants \(C,c>0\) independent of \(R,k\) such that
\[
       \dim W_k\le R^C C^k,\qquad
       \|T_s|_{W_k\ominus W_{k-1}}\|\le e^{-c R k^4}.           \tag{RR1}
\]
For the first use Weyl counting at the displayed threshold and the fixed number of maps at each stage. For the second use the tail for \(k=1\), and orthogonality to the eigenvectors through the previous threshold for \(k\ge2\). We may therefore use a fixed finite alphabet of arrows \(A\) which operate on a single block by a specified target-block component of \(e^{c R k^4}T_s\), as well as the identity. A target is specified by its level increment and letter. Every arrow is a contraction on its source, and the block of a composition is determined by its starting block and the successive arrows. Zero paths can be retained as zero vectors or omitted.

## 4. A bounded-degree list of high directions

We use \(R^C\) for possibly different fixed polynomial bounds. The useful allowance for the number of records at level \(k\) is \(R^{Ck}\). The construction here replaces the polynomial-growth hypothesis of [O7](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/orders_growth.md) by a larger space of actual words. There is no need for interpolation or commutativity of the \(T_s\).

The list contains unit or subunit vectors \(r_i\) of single raw blocks. It contains distinguished copies of every raw basis vector. Each \(r_i\) has a tree of identities ending in the distinguished basis, using only same-level edges. Each \(T_s r_i\) has a one-step linear expansion in list vectors at levels \(k-1,k,k+1\). We require that the common graph of these local relations, including reverse edges, have degree at most \(R^C\). There will be at most \(R^{Ck}\) vectors per level. Identity trees have at most \(R^{Ck}\) nodes and every coefficient product on a path has modulus at most one. Each directed heat coefficient has modulus at most \(e^{-cR k^4}\).

**Starting records.** Use the distinguished raw basis and also seeds \((e_i\pm e_j)/\sqrt2\) for every distinct pair of raw vectors in a single nonhead block. For \(k\ge20\) let \(m(k)=\lfloor k/5\rfloor\). Also allow the following starting records. From a raw vector of level \(j\ge20\) take the result of a word of length \(m(j)\) in the contraction arrows, starting in its own block. The formal all-identity word means the distinguished raw vector itself. Other records keep the raw source and the word, even when the resulting vector is zero or coincides with another. The output level \(k\) lies between \(4j/5\) and \(6j/5\). Consequently the number of starting records of level \(k\) is at most \(R^{Ck}\) by (RR1). There is no iterative accumulation of arbitrary products of starting vectors: all such additional starts are words on **raw** vectors.

**Splitting and forgetting.** Fix \(k\ge20\) and \(m=m(k)\). Encode the starting records at level \(k\), and separately the raw basis there, by words of length \(a=\lfloor m/2\rfloor\) in an alphabet of cardinality at most \(R^C\), choosing the exponent large enough once and for all. At a starting record of vector \(v\), the first \(a\) steps split its coordinates in its block by successive prefixes of the raw code. Simultaneously append a chosen contraction arrow at every step, retaining its entire word. At step \(t<a\) a record represents
\[
                             A_t\cdots A_1 \Pi_I v ,
\]
where \(\Pi_I\) is coordinate projection onto a prefix class in the original block. The parent after application of the next chosen arrow is the sum of its children. At step \(a\) the class is a singleton \(e_j\); put its coefficient in \(v\) on that edge and from then on use \(A_t\cdots A_1 e_j\). Each step still has a determined output block. The last \(m-a\) steps erase one old code digit per step, with a possible idle step **before** erasure, continuing to append arrows. Merge records with identical surviving data, which give identical vectors. At step \(m\) the raw label and word are exactly a starting record of the kind just specified.

The graph degree bound is two-sided. A split branches into at most \(R^C\) new prefixes, and an erasure forgets at most \(R^C\) old choices. The arrow just appended is recorded. Before erasure the original start determines the initial level and while erasing the new raw label does. At the terminal identification even the all-identity case determines that level by the raw source. Thus no terminal has unbounded incoming multiplicity. At bounded starting levels \(k<20\) take the direct raw expansions of the identity and arrows; their sizes and all corresponding incidences are polynomial in \(R\). The first and last levels of every long run are comparable with all its intermediate levels. Counting the initial codes, prefixes and bounded-alphabet words gives at most \(R^{Ck}\) records at actual level \(k\).

Choose identity edges by taking the identity arrow until the terminal. A nontrivial terminal is itself a starting record, and a fresh all-identity run resolves it into the distinguished raw vectors. Thus every identity tree finishes after \(O(k)\) edges on each path, with the claimed bounds and no change of actual level. At every record, choosing the corresponding genuine arrows and restoring the factor \(e^{-cR k^4}\) gives the desired directed heat expansion. The all-identity formal word serves only to branch and resolve coefficients, not as an unscaled contribution to a heat step.

## 5. Exact covariance and symmetry

At the head use the raw basis itself with weight one. For every other record take the analysis row \(\gamma_i r_i^*\) with \(\gamma_i=R^{-C_1 k_i}\) at its level \(k_i\). Choose \(C_1\) so large that within each block the absolute row sums of this preliminary covariance in the raw basis are below \(1/4\). Indeed they are bounded by the sum of \(\gamma_i^2\|r_i\|_1^2\) there, using (RR1) and the list count. The remaining Gram to be filled is diagonally dominant and has diagonal entries at most one. For each off-diagonal value \(z_{ij}\), \(i<j\), take the additional row \(\sqrt{|z_{ij}|}(e_i+\operatorname{sgn}(z_{ij}) e_j)^*\). Fill the unused diagonal by individual scaled raw vectors. Each added row is a subunit multiple of a prepared direction. Treat its small coefficient as part of \(r_i\), setting \(\gamma_i=1\) on the added rows. It has a one-edge identity expansion into its seed and uses the seed's directed expansion multiplied by that same scalar. This adds only bounded duplication of the incidence counts. The result is an analysis isometry \(Q\) with rows supported on single letters, so \(Q D_i=D_i^{\rm slot} Q\) for diagonal slot projections.

We need the following enhancement of [O2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/orders_routing.md) without Euclidean geometry:

* After finite equal duplication of individual rows, still denoted \(Q\), there are symmetric matrices \(S_s\) with \(S_s Q=Q T_s\). Head rows can be left unduplicated.
* Their joint graph has degree \(R^C\), every edge changes level by at most one, the count at level \(k\) is at most \(R^{Ck}\), and all entries meeting level \(k\) obey
\[
                             |(S_s)_{ij}|\le e^{-c' R k^4}.       \tag{RR2}
\]
All constants may be enlarged or decreased uniformly, and \(R\) is sufficiently large.

Here is a construction. Each preduplication index \(i\) gets a distinct code \(z_i\) of length \(k_i\) over an alphabet of cardinality at most \(R^C\). Use as its partner set \(C_i\) **all strings of lengths through \(k_i+1\)** in that alphabet, with cardinality \(N_i\). Make copies \((i,w,\pm)\) for \(w\in C_i\) and the two orientations, of coefficient \(\alpha_i=\gamma_i/\sqrt{2N_i}\) times \(r_i^*\). The analysis remains an isometry. In any directed term \(i\to j\), written \(\gamma_i T_s r_i=\sum_j t_{ij} r_j\), all partners along its two identity trees are available since levels differ by at most one.

For this term, in each orientation let \(\rho:C_i\to C_j\) truncate to the allowed length. Each fiber has size at most \(1+R^C\). In the tree of strings rooted anew at \(z_i\), write \(p(w)\) for the parent and \(n_w\) for the descendant count including the vertex. Put \(u=t_{ij}/(\sqrt{2N_i}\alpha_j)\). Add \(n_w u\) to the entry from \((i,w)\) to \((j,\rho(w))\), and \(-n_w u\) from \((i,p(w))\) to that same destination if \(w\ne z_i\). The row sums of these entries are \(u\), by cancellation of the child counts. The column sums are zero except at \((j,z_i)\), where the sum is \(N_i u\). Hence the directed matrix has the requested action on the copied rows, and adding its transpose creates just one residual per term and orientation.

Call a residual at \((v,z_u,\pm)\) of size \(q\,r_u/\alpha_v\) a charge \(q\). The initial charge to correct the transpose is \(-\gamma_i t_{ij}/2\) at \((j,z_i,\pm)\). Expand \(r_u=\sum_l c_{ul}r_l\) by the chosen identity, repeating a terminal by the identity if the other leg is unfinished. Add symmetric entries \(q c_{ul}/(\alpha_v\alpha_l)\) between the current site and \((l,z_v,\mp)\). They meet the current demand and create charges \(-q c_{ul}\) there. Alternating the two trees leaves only distinguished raw basis pairs. The sum of charges asking for the ordered pair \((i,j)\) of raw directions then equals the sum for \((j,i)\). Indeed the copied analysis adjoint times the desired output is \(T_s\), symmetric, and each correction subtracted so far was symmetric. The raw basis is orthonormal and the two orientations have equal charge sums by construction. Match opposite orientations of swapped terminal pairs by one symmetric entry equal to the charge divided by the two \(\alpha\)'s; diagonal entries solve same-index requests.

For the graph bounds, the string trees have degree at most \(1+R^C\), truncation fibers and both directed incidences are polynomial in \(R\), and the partner \(z_u\) identifies exactly one index in the alternating correction. Thus each such correction site has neighbors only from the bounded-degree identity relation, with a possible additional terminal swap. Every intermediate pair has the two original levels, in one order or the other. At level \(k\) the number of terms, tree sizes, inverse scales and all copy counts are bounded by \(R^{Ck}\). An alternating history uses a path in each finite identity tree and incurs only their two path products times the original heat coefficient, since intermediate denominators cancel. Summing absolute costs at these levels therefore costs at most \(R^{Ck}e^{-c R k^4}\), changing \(c\) to allow the neighboring level. This is summable, justifies the symmetry argument and implies (RR2). Compress each head fiber back onto its constant coordinate. Both input and desired output are constant there before the compression, and its polynomial size in \(R\) preserves all the bounds. In particular the norm of each resulting \(S_s\) is exponentially small in \(R\). Duplication and compression have preserved the single-letter property of all rows.

## 6. Replication with suffix codes

This replaces the Euclidean copying step of [O1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/orders_replication.md). Write \(i\) for a slot after §5. Choose a sufficiently large integer \(b\) polynomial in \(R\) that
\[
                     \sum_{i:\,k_i\ge2} b^{-k_i}<1/2 .
\]
Give each nonhead slot a suffix of length \(k_i\) in base \(b\), permitting initial zero digits within a suffix, with no assigned suffix ending in another. To see existence, work by increasing lengths. Each earlier suffix of length \(l\) excludes \(b^{k-l}\) words at length \(k\), so the sum bound ensures enough choices. Denote the integer represented by the suffix by \(c_i\).

Let the set of locations be \(Y=\mathbb N_0\), with \(d(y)\) its base-\(b\) digit count, \(d(0)=0\). Give it probability
\[
               \nu(y)=Z^{-1} b^{-A d(y)^2}                       \tag{RR3}
\]
for a fixed large constant \(A\). Every positive power is summable since at most \(b^j\) locations have digit count \(j\). For a nonhead slot \(i\) use the partition into common quotients \(\lfloor y/b^{k_i}\rfloor\). The cell with quotient \(m\) has copy location \(b^{k_i}m+c_i\). For head slots use singleton cells with the identity location map. Every location now has the entire head and at most one nonhead slot by suffix disjointness, including at numbers represented with extra leading zeros.

Tensor the signed slot space with \(L^2(\nu)\), \(S_s\) with the identity and the analysis with the constant one. Compress to functions constant on each slot's cells. In normalized coordinates the analysis row on a copy of cell \(C\) is \(\sqrt{\nu(C)}Q_i\). The \(ij\)-entry of the new signed matrix between copies of cells \(C,C'\) is
\[
                    (S_s)_{ij}
                     \frac{\nu(C\cap C')}{\sqrt{\nu(C)\nu(C')}} .
\]
Denote these replicated matrices and isometry by \(S'_s,Q'\). The compression is exact on both input and requested output, giving \(S'_s Q'=Q'T_s\). All replicated rows still respect the letter projections.

Every nonzero entry joins intersecting cells. The numbers of intersecting cells for one slot pair are bounded by \(b^2\) per cell: the two exponents differ by at most one outside the head, and from the head one can reach at most level two. The location graph of all signed entries therefore has degree \(D\le R^C\), counting the entire head at a location. If \(L\) is the greater of the two cell exponents, with exponent zero on the head, both assigned locations share the same quotient by \(b^L\). When it is nonzero their digit counts agree. Otherwise both are at most \(L\). In particular
\[
                      \min(\nu(y)/\nu(z),\nu(z)/\nu(y))
                           \ \ge\ b^{-A L^2}.                   \tag{RR4}
\]

### 6.1. A reversible positive baseline

It is enough to have a reversible stochastic baseline of small **absolute** norm off constants. We take squares for the final steps. Let the desired norm bound be \(\epsilon>0\), fixed independently of \(R\). Include parent edges joining each \(y>0\) to \(\lfloor y/b\rfloor\). First form a reversible motion \(B_0\) on these edges. A nonroot point of digit count \(j\) jumps to its parent with probability \(1-\epsilon_1\), for a small fixed \(0<\epsilon_1<1\). The reverse probability is given by detailed balance. Each child costs at most \(b^{-A}\). Fill the diagonal by the remaining row sum, positive for large \(b\). In symmetric counting coordinates this differs from the projection onto the single root coordinate by norm at most \(\epsilon_1+O(b^{1-A/2})\), by the absolute row sums: each edge contributes at most \(b^{-A/2}\). That projection differs from the projection onto \(\sqrt\nu\) by \(O(b^{(1-A)/2})\).

Next form a reversible motion \(B_1\) on all the nonloop signed location edges by putting
\[
                   \frac{1}{2(D+1)}
                         \min(1,\nu(z)/\nu(y))
\]
from \(y\) to each such \(z\) and completing the diagonal. Use \(B=(1-\epsilon_2)B_0+\epsilon_2 B_1\), for a second small fixed positive constant. For \(\epsilon_1,\epsilon_2\) small and \(A,b\) sufficiently large, the norm on the complement of constants is \(<\epsilon\). Write \(\mathcal B\) for its symmetric counting matrix. On any pair with a signed entry, including equal locations,
\[
                   \mathcal B_{yz}\ge c R^{-C} b^{-A L^2/2}.
\]
In particular every individual entry of \(S'_s\) over these locations is bounded by \(e^{-c'R}\mathcal B_{yz}\), with a decreased constant \(c'>0\), by (RR2) and \(b\le R^C\). Indeed \(L\le1+k_i\) on an incident pair, and the loss at most \(C (1+k_i)^2\log R\) in the exponent is dominated by \(c R k_i^4\). When \(\mathcal B_{yz}=0\) all signed entries there vanish.

## 7. The observation-preserving probability space

The finite head can be badly conditioned after restriction to one letter. We need a conditional realization at each location which preserves its covariance, leaves the original low heat sum positive, and keeps the evaluations of **orthonormal head directions** polynomially bounded. The construction below uses no bound on the smallest nonzero singular value of a restriction.

Let \(F(x)=(\phi_j(x))_{E_j<R}\), including the unit. Fix a letter \(i\), and use \(\mu_i/p_i\) as the current probability. Write \(m_i\) for the mean of \(F\) and \(G_i\) for its covariance. On the range of this covariance, of dimension \(h_i\), use \(W=G_i^{-1/2}(F-m_i)\), so \(\mathbb E W=0,\ \mathbb E WW^*=I\). The case of zero range uses just \(m_i\). Notice \(\|G_i\|\le1/p_i\), by the original orthonormality and \(f_i\le1\).

Choose \(L_0=R^{C_0}\) with large fixed exponent. Put \(a=\max(1,\|W\|/L_0)\), \(Z_i=\mathbb E a^2\), change the probability by density \(a^2/Z_i\), and put \(Y_0=W/a\). In the new probability its mean \(v\) and uncentered second moment satisfy
\[
        \|v\|\le h_i/L_0,\qquad
        \mathbb E_{\rm new}Y_0 Y_0^*=I/Z_i,\qquad
        1\le Z_i\le1+h_i/L_0^2 .
\]
The mean estimate uses \(\mathbb E W=0\) and \((a-1)\|W\|\le\|W\|^2/L_0\). Set
\[
       Y=\sqrt{Z_i}(I-Z_i vv^*)^{-1/2}(Y_0-v),\qquad
       F'=m_i+G_i^{1/2}Y .
\]
Thus \(Y\) has mean zero and covariance identity, \(\|Y\|\le2L_0\), and \(\|Y-Y_0\|\le C(1+h_i)^2/L_0\). Indeed the inverse-square-root correction differs from the identity by \(O(h_i^2/L_0^2)\). The new \(F'\) preserves both first and second moments, including the constant coordinate identically equal to one. Moreover it differs uniformly by \(O_i((1+h_i)^2/L_0)\) from a point in \(\operatorname{conv}F(X)\), namely \(m_i+(F-m_i)/a\). All variables can be taken on the support of \(\mu_i\), where the affine relations used in defining \(W\) hold by continuity. Use finite positive cubature on the resulting compact range to preserve the first and second moments.

Use these finite laws at every location, choosing letter \(i\) first with probability \(p_i\). The map \(D_i\Phi_j\mapsto{\bf1}_{\{i\}}F'_j\) is an isometry of the head respecting letters and the constant, by the moment identities. A unit head vector evaluates to at most \(C(1+L_0)\) in absolute value, since it is affine in \(Y\) on each letter and its constant and linear coefficients have squared sum at most \(1/p_i\). The low heat kernel at the new head values,
\[
                  \sum_{E_j<R} e^{-sE_j} F'_j F''_j ,
\]
has a uniform positive lower bound for every pair of outcomes and every listed half-time. This follows by convexity separately at each endpoint from the positive lower bound on the original truncated kernel. The error of replacing a convex combination by the new values tends to zero, by the polynomial head count, the error estimate and the uniform bound \(\sum_j e^{-s_*E_j}\|\phi_j\|_\infty^2<\infty\). Choose \(C_0\) sufficiently large once.

Where an ordinary slot of letter \(i\) is present, assign it one independent symmetric sign multiplied by \({\bf1}_{\{i\}}/\sqrt{p_i}\). It is orthogonal to the head and has norm one. The same sign can be included unused at locations without an ordinary slot. Thus each location carries a conditional orthonormal family \(Z_j\) indexed by all its slots, each supported on its assigned letter. The conditional law is the same at every location and has fixed finite support after \(R\) is chosen.

## 8. Finishing the reversible model

Let the conditional outcomes be \(\omega\) with probabilities \(\rho(\omega)>0\). Give the sites \((y,\omega)\) masses \(\nu(y)\rho(\omega)\). Map the replicated slot space isometrically to these site functions by
\[
                    (Uc)(y,\omega)
                      =\nu(y)^{-1/2}\sum_{j\ {\rm at}\ y}
                                          c_j Z_j(y,\omega).
\]
Then \(\mathcal J=U Q'\) is a unital isometry of \(\widehat H\). It intertwines every \(D_i\) with multiplication by the indicator of the outcome letter, and \(\mathcal J\Phi_j=F'_j\) for \(E_j<R\). In particular this assertion does not require any calibration of the original \(f_i\) by smooth eigenfunctions.

Define a half step \(P_s^0\) by the sum of \(U S'_s U^*\) and the operator
\[
          \sum_{E_j<R} e^{-sE_j} B\otimes |F'_j\rangle\langle F'_j|
\]
on \(L^2(\nu)\otimes L^2(\rho)\). All its entries are real and it is self-adjoint. The second summand acts on \(\mathcal J\widehat H\) as the lifted low sum, since \(Q\) uses the original head basis there and the remaining slots are orthogonal to every head direction at each location. The first summand is the lifted tail by §6. Thus
\[
                  P_s^0\mathcal J=\mathcal J\widehat T_s,\qquad
                  P_s^0{\bf1}={\bf1}.
\]
For entrywise positivity use symmetric counting coordinates and divide the entry between two outcomes by \(\sqrt{\rho(\omega)\rho(\omega')}\). The second summand gives \(\mathcal B_{yz}\) times the uniformly positive truncated kernel of §7. The absolute first summand is bounded by
\[
                  \sum_{i\ {\rm at}\ y,\ j\ {\rm at}\ z}
                        |(S'_s)_{ij} Z_i(y,\omega)Z_j(z,\omega')|
                    \ \le\ R^C e^{-c'R}\mathcal B_{yz}.
\]
Here the polynomial bound uses the fixed choice of exponent in §7. For sufficiently large fixed \(R\) this proves positivity on every baseline pair and vanishing elsewhere. The parent edges and holds guarantee irreducibility and aperiodicity, and the degree is uniformly bounded for all half-times in the list.

To verify the cutoff \(\Lambda\), choose \(\epsilon\) in §6.1 below half the smallest \(e^{-s\Lambda}\) in the finite list. On the orthogonal complement of the actual low band through \(\Lambda\), the baseline sum has norm at most the maximum of \(\epsilon\) and \(e^{-s E_+}\), with \(E_+\) the first energy above \(\Lambda\). The signed term has norm exponentially small in \(R\). Take \(R\) large enough to fit within the strict gap for every listed half-time. No spurious positive or negative eigenvalue can enter that absolute cutoff.

Use \(P_{2s}=(P_s^0)^2\) at the actual observation gaps. These are positive semidefinite reversible steps with the stated full cutoff and the same stationary law. Their joint degree is finite since they are squares from a common bounded-degree graph. The intertwining identities persist on squaring, and induction on the measured words now gives all desired records from §3, with no commutation on the extra directions needed. The mass power sums follow from (RR3) and the common finite conditional law. This completes RR.

The concentration obtained this way is quantitatively stronger than the qualitative positive-order conclusion. At most \(C b^l\) sites occur through digit count \(l\), and the tail beyond it is bounded by \(C b^{-c l^2}\). Consequently \(\log N_\pi(e^{-u})=O(\sqrt{1+u})\). One may replace the exponent four in (RR1) by any fixed exponent larger than two and the square in (RR3) by any fixed intermediate power \(>1\), after changing the constants.

In fact **\(N_\pi(e^{-u})\le C(1+u)^C\)** is available. Replace \(Rk^4\) in the filtration by \(R2^{k-1}\). The count in (RR1) stays valid by Weyl counting, and the norm bound becomes \(e^{-cR2^k}\). Use this changed scaling in the arrow definition and (RR2); it still absorbs \(R^{Ck}\) and allows a one-level displacement by changing \(c\). In (RR3) use \(2^{d(y)}-1\) in place of \(d(y)^2\). The parent ratio is still at most \(b^{-A}\). The loss in §6.1 is at most \(C2^{k_i}\log R\), dominated by \(cR2^{k_i}\). The new tail after digit count \(l\) is at most \(C b^{-c 2^l}\); counting the sites through that depth proves the assertion. Here the exponent may depend on the model.

## 9. A sharp finite-versus-infinite separation on flat tori

**Theorem RX.** On every flat torus of dimension \(d\ge3\), including \(d=4\), there is a separating finite trigonometric likelihood tuple for which the following three conclusions hold.

1. At every finite collection of positive clocks there is a common bounded-degree concentrated reversible realization, with all mixed words.
2. For every compact interval of positive clocks there is a common bounded-degree concentrated directed realization, even with a positive floor on all letters.
3. For **any infinite set** of distinct positive clocks there is no common bounded-degree reversible realization. Neither concentration, a Euclidean embedding, a norm cutoff nor a positive floor is imposed in this obstruction.

The mechanism is a positivity constraint on the rows of the recovered isometry. For infinite clocks, bounded degree gives a uniform bound on the number of Fourier frequencies in each row in the example below. Curved zero sets force the bounded-frequency-count pieces to vanish to higher order than the likelihood itself allows. In particular sparsity of the **matrix of the likelihood** in the heat basis does not suffice for a reversible bounded-degree realization with nonnegative likelihoods.

### 9.1. A nonnegative sextic and its directions

Use the homogeneous real sextic
\[
       R(x,y,z)=x^6+y^6+z^6
              -\sum_{\rm sym} x^4 y^2+3 x^2 y^2 z^2 ,
\]
where the sum has the six ordered terms. With \(a=x^2,b=y^2,c=z^2\) this equals \(\sum_{\rm cyc} a(a-b)(a-c)\). Sorting \(a\ge b\ge c\), the first two terms combine to \((a-b)^2(a+b-c)\) and the last is \(c(a-c)(b-c)\). Hence it is nonnegative, with the ten projective zero directions
\[
       (\pm1,\pm1,\pm1),\qquad
       \text{permutations of }(\pm1,\pm1,0)
\]
modulo common sign. No nonzero homogeneous complex cubic vanishes on all these directions. Indeed testing on each coordinate plane forces the coefficient of \(xy^2\) and of \(xz^2\) to be the negative of the coefficient of \(x^3\), and cyclically. On the remaining sign cube the three single signs and their triple product are independent, killing the remaining four parameters. The same exclusion holds in lower degrees by multiplying by a monomial to degree three.

Choose a real invertible \(3\times3\) matrix \(M\) such that for each of the ten vectors \(w\), all entries of \(v=M^{-1}w\) are nonzero and have pairwise distinct absolute values. Such \(M^{-1}\) exist by avoidance of finitely many proper hyperplanes and the determinant hypersurface. On the torus use the likelihood
\[
             f_*(\theta)=c_* R\big(M(\sin\theta_1,\sin\theta_2,
                                            \sin\theta_3)^{\mathsf T}\big),
                                                                    \tag{RX1}
\]
with \(c_*>0\) small enough that \(f_*\le1/4\). For each coordinate add the letters \((2\pm\cos\theta_j)/(16d)\) and \((2\pm\sin\theta_j)/(16d)\). Their sum over the coordinates is \(1/2\). Use \(1/2-f_*\) as the final letter. This is a separating probability tuple.

Use ordinary \(2\pi\)-periodic coordinates in a lattice basis of the flat torus, so that the frequency energies are \(Q(n)=n^\top G n\) for a positive definite matrix \(G\). The first assertion follows from RR. For the second, take real sine and cosine eigenvectors. The finite Fourier supports give (RM1) of [RM](realize.md) with one-dimensional blocks, proving the claim.

### 9.2. The row condition at infinitely many clocks

Suppose a reversible realization of the full word laws exists. The propagated halves give an isometry into the counting coordinates of the hidden space, with rows \(q_x\in L^2(\mathbb T^d)\). For completeness the equality of inner products follows by reversing a half and concatenating, and appending a heat gives the intertwining of each step. Inserting the central letter gives equality of the compressed multiplication, as in §2.1. The domain is the whole space by separation and density of the polynomial algebra. In particular for the nonnegative site likelihood \(g_*(x)\),
\[
               M_{f_*}=\sum_x g_*(x) q_x q_x^*.                 \tag{RX2}
\]
All statements extend to complex functions by complexification.

At a given row the vectors \(K_t q_x\) for the infinitely many clocks belong to the span of a uniformly bounded number of neighboring rows, by adjunction of the step identities. If \(q_x\) met more distinct energies than that bound, selecting that many different positive times would give independent projections by exponential interpolation. Indeed a nonzero combination of \(m\) exponentials of distinct real exponents has at most \(m-1\) distinct real zeros, by removing one exponential and applying Rolle induction.

More generally a uniform energy count per row for **any reversible bounded-degree comparison here** would give a uniform count of Fourier monomials. Indeed for a single fixed tick \(T\), each \(q_x\) is a linear combination of \(T^j q_x\) with positive \(j\) through that bound, by interpolation on its support. Multiplying those powers by any mark keeps the outputs in the span of rows on a uniformly bounded ball: the measured propagated identity is \(P^j D_i U=U T^j M_i\) on the reached space with analysis \(U\) and site likelihood multipliers \(D_i\), so use its adjoint. Thus the energies of \(e^{i\theta_l}q_x\) have bounded count as well, since the measured span contains the coordinate characters. For each occupied frequency \(n\), \(Q(n)\) and all \(Q(n+e_l)\) are among these bounded lists. Their differences give the entries \(2(Gn)_l+G_{ll}\) and determine \(n\) uniquely. Hence the number of Fourier monomials in each \(q_x\) has a common finite bound \(K\). No bound on their absolute frequencies or on degeneracies of the torus energies has been used.

For any \(x\) with \(g_*(x)>0\) one has \(|q_x|^2/f_*\) integrable. This follows from the single rank-one inequality in (RX2) by testing on \(q_x/(f_*+\varepsilon)\) and using monotone convergence. In the first three variables the zero set near the origin contains the ten analytic arcs
\[
                     \theta_j(t)=\arcsin(v_j t),\quad 1\le j\le3
                                                                    \tag{RX3}
\]
with the other coordinates free. Each is a smooth codimension-two sheet locally. A nonnegative smooth function is bounded above by a constant times squared normal distance to such a sheet, by Taylor's formula. In two normal dimensions the reciprocal of this bound is not locally integrable. Continuity therefore forces every contributing \(q_x\) to vanish on all the indicated sheets. This use of codimension two is why a single extra independent coordinate presents no difficulty in dimension four.

### 9.3. Why arbitrarily high sparse frequencies cannot evade these arcs

**Lemma RX.** On any one arc (RX3), every minimally linearly dependent collection of \(r\) distinct characters in the first three coordinates has frequency diameter in \(\ell^1\) at most \(48(r-1)(r-2)\).

Here is a proof using only one-variable differentiation. The restricted characters are monomials in
\[
              z_j=s_j+i v_j t,\qquad
              s_j^2=1-v_j^2t^2,\qquad
              z_j^{-1}=s_j-i v_j t .
\]
All are nonzero on finite regular branches. The six branch values \(\pm1/v_j\) are distinct. Analytic continuation around these points changes the three signs independently. Consequently a relation on the chosen real arc holds on all eight branches, and independence on one branch implies independence on all.

For a minimal dependence let \(m=r-1\). The Wronskian \(W\), for differentiation in \(t\), of any \(m\) of the terms is nonzero as an analytic function. Indeed for independent analytic functions reduction of Taylor coefficients gives a basis with distinct leading orders, and the leading Wronskian coefficient is a nonzero Vandermonde times the leading coefficients. Omitting another term changes the Wronskian by a nonzero constant since every coefficient of the relation is nonzero.

Take the product of the eight continuations of \(W\) at a given \(t\). It is a nonzero rational function of \(t\): the derivatives are rational in \(t,s_1,s_2,s_3\) and the product is invariant under sign changes, so successive use of \(s_j^2=1-v_j^2t^2\) removes the square roots. Finite poles can occur only over the six branch values. In a local coordinate \(w\) with \(t-t_0=w^2\), one \(t\)-derivative lowers order by at most two. All the characters are regular there, so each Wronskian has order at least \(-m(m-1)\) in \(w\). The eightfold product therefore has pole order at most \(4m(m-1)\) in \(t-t_0\), and total finite pole order at most \(24m(m-1)\).

At infinity use \(w=1/t\). On each branch the order of \(z_j\) is \(+1\) or \(-1\), since the two reciprocal expressions have respectively cancellation or a simple pole. All sign combinations occur. Write \(\nu_l(\epsilon)=\epsilon\cdot n_l\) for the order of the character of frequency \(n_l\) on the branch \(\epsilon\in\{-1,1\}^3\). A derivative \(-w^2\partial_w\) raises order by at least one. Omitting a character with the smallest order on that branch gives
\[
             \operatorname{ord}_{\epsilon} W
                  \ \ge\ \sum_l\nu_l(\epsilon)-\min_l\nu_l(\epsilon).
\]
The omitted character can vary with the branch because the Wronskians differ only by constants. Summing this inequality, the first sum cancels between opposite branches. A rational function cannot have order at infinity greater than its total finite pole order, so
\[
                   -\sum_\epsilon\min_l\nu_l(\epsilon)
                               \ \le\ 24m(m-1).
\]
The sum of the widths \(\max_l\nu_l-\min_l\nu_l\) is twice this left side. Each pairwise \(\ell^1\) distance is the maximum over these signs of the absolute order difference. This proves the lemma.

### 9.4. The contradiction after summing the frame

For each contributing \(q_x\) group its at most \(K\) frequencies by the last \(d-3\) coordinates. In each group join frequencies at \(\ell^1\) distance at most \(48K^2\) in the first three coordinates and take the connected components. The diameter of each component is at most \(48K^3\). Every component polynomial vanishes separately on **all ten** arcs. Indeed the extra coordinates are free, so Fourier uniqueness separates the first grouping. For any one arc a relation between the remaining characters is a linear combination of minimal relations, by successive subtraction to remove a nonzero coefficient. By Lemma RX each such relation is internal to a component of this same graph. The argument applies to every arc independently.

Choose a frequency in each component as anchor \(m_{xj}\) and write the polynomial as
\[
                q_x(\theta)=\sum_j e^{i m_{xj}\cdot\theta}
                             p_{xj}(\theta_1,\theta_2,\theta_3).
\]
All \(p_{xj}\) belong to one finite-dimensional space \(V\) of trigonometric polynomials with frequencies bounded by \(48K^3\) and vanishing on the arcs. Every member of \(V\) vanishes to order at least four at zero: otherwise its lowest nonzero homogeneous Taylor term has degree at most three and vanishes at all the tangent directions \(M^{-1} w\), contrary to §9.1. Let \(b_l\) be an orthonormal basis of \(V\) in normalized Haar measure.

Uniformly for every anchor \(m\),
\[
       \sum_{x,j:\ m_{xj}=m} g_*(x)\|p_{xj}\|_2^2
       \ \le\ \sum_{\delta}\sum_x g_*(x)|\widehat q_x(m+\delta)|^2
       \ \le\ C_K .
\]
The finite set of offsets \(\delta\) has the indicated radius and zero extra coordinates. Distinct component supports of one row are disjoint. The last inequality uses the diagonal of (RX2) on unit characters. Thus for any \(h\in L^2\), by Cauchy–Schwarz on the at most \(K\) components, then in the basis of \(V\), and finally by Parseval,
\[
 \begin{split}
     \int f_* |h|^2
          &=\sum_x g_*(x)|\langle q_x,h\rangle|^2\\
          &\le K C_K \sum_{m,l}
                           |\widehat{\,\overline{b_l} h\,}(m)|^2
           = K C_K\int\sum_l |b_l|^2 |h|^2 .
 \end{split}
\]
This gives the pointwise inequality \(f_*\le K C_K\sum_l |b_l|^2\) everywhere by continuity. Its right side is \(O(|\theta_{1:3}|^8)\) at zero, while (RX1) has a nonzero homogeneous term of degree six. Along any direction where that term is positive there is a contradiction. This proves RX.

### 9.5. A finite-list cost even without varying the geometry

The same tuple gives a quantitative lower bound. For \(m\ge1\) distinct positive times, the union of possible destinations from some site in **every** reversible bounded-degree comparison contains at least
\[
                              m+2m^{\,1-1/d}                    \tag{RX4}
\]
sites, including the site itself if it is a possible destination. For a common jump cap \(J\) at separation \(a\) in \(n\) Euclidean coordinates this forces \((1+2J/a)^n\ge m+2m^{1-1/d}\), by ball packing.

In fact the argument above excludes a uniform finite energy count even for this finite list. Choose a row \(q_x\) with at least \(m\) energies. Then \(W=\operatorname{span}\{K_t q_x:t\text{ listed}\}\) has dimension \(m\) by the exponential interpolation. The destination row span at \(x\) contains \(W\) and \(M_i W\) for every original mark by the adjoint identity in §9.2, with \(D_i\) there denoting the multiplication by the site likelihood. The measured span includes \(1,\sin\theta_j,1-\cos\theta_j\) for all \(j\).

The members of \(W\) are real analytic, by Gaussian Fourier damping. In a monomial order increasing with degree, elimination on their Taylor coefficients at zero gives a basis with distinct first exponents \(A\subset\mathbb N_0^d\), \(|A|=m\). The destination span consequently has dimension at least \(|A+\{0,e_j,2e_j:1\le j\le d\}|\) by multiplication of first terms. For each \(j\) this is at least \(m+2|\operatorname{pr}_{\hat j}A|\), by adjoining the next two positions beyond the last one on each occupied coordinate line. Some projection has size at least \(m^{1-1/d}\). Indeed, for a uniform random point of \(A\), write each projected entropy by the coordinate chain rule. Dropping a conditioning coordinate can only increase each retained term, and every original coordinate is retained \(d-1\) times, so the sum of projected entropies is at least \((d-1)\log m\). This proves (RX4).

## 10. Sharp positive constructions on the other side of the boundary

**Theorem RY.** On any flat \(d\)-torus, suppose the likelihoods are finite sums of squares of real trigonometric polynomials, with sum one. Then every compact interval of positive gaps admits a common reversible positive semidefinite stationary model with deterministic letters, at any fixed separation in **\(d+1\) Euclidean coordinates** with bounded jumps. Any specified finite heat cutoff can be retained as in RR. For a separating tuple the dimension is sharp even at one positive tick. In particular this applies to every strictly positive trigonometric tuple, and in that case the site likelihoods can be chosen with a common positive floor. Zeros are allowed in the sum-of-squares construction itself.

**Proof.** Write \(f_i=\sum_\alpha a_{i\alpha}^2\). Replace the auxiliary space of §3 by the direct sum of copies of ordinary torus \(L^2\) indexed by \((i,\alpha)\), the isometry by \(Jv=(a_{i\alpha}v)\) and the projections by selection of the entire letter \(i\). We still have \(J^*D_iJ=M_i\). Use \(\Phi_j=J\phi_j\) and take the head \(W_1=\operatorname{span}\{D_i\Phi_j:E_j<R\}\) exactly as before. Although \(J1\) need not be the ordinary constant on this direct sum, the head probability construction of §7 is unchanged: the inner products of these head vectors are precisely \(\int f_i\phi_j\phi_l\) within each letter and zero between letters. In the resulting conditional realization \(J1\) is the constant one.

In a real Fourier basis with signs folded, the matrices \(J K_s J^*\) and of their tails \(T_s\) have uniformly bounded displacement on a bounded-fiber \(d\)-grid, since all the multiplying polynomials have fixed finite Fourier supports. All head vectors are supported in a box of radius \(O(1+\sqrt R)\). Change orthonormal basis within that box separately on each letter to include the chosen head basis. Use the identity analysis on the resulting space. The signed tail is already symmetric there and has norm \(\le e^{-s_*R}\). Group the grid into cubes of side \(O(1+\sqrt R)\) large enough to put all exceptional basis labels at the origin, using translation of the grid first. Occupancy is polynomial in \(R\), and the displacement bound is now independent of \(R\).

In §6 replace the suffix copying by [O1 §§1,3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/orders_replication.md) in its \(d+1\)-coordinate version. Its replication and normalized-cell formula are exactly those of §6, with every head cell a singleton over each location. Its occupancy estimate gives at most \(R^C\) ordinary slots per location, with bounded displacement. Use the quotient parent motion in O1 §2, of sufficiently small absolute norm off constants and with a fixed positive floor on symmetric counting entries at all the bounded displacements. Thus §6.1's domination estimate follows directly from \(\|T_s\|\le e^{-s_*R}\). At a location with several ordinary slots use independent copies of the sign of §7 on the corresponding letters. Their conditional norms and sup bounds are unchanged. Every estimate in §§7–8 still applies, since the number of slots at a location costs just a polynomial in \(R\). All choices are uniform on the specified interval of half-times by the heat-kernel minimum there. Finally separate the boundedly many outcomes at each grid point by a fixed dilation and offsets. This proves the upper bound with all mixed times. A separating band of trigonometric functions has full differential rank somewhere by the maximal-rank theorem. The one-time reversible obstruction [CC §7](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chain-cut.md) applies to the span of the observed letters, a finite representative sum containing the unit, and gives the lower bound.

To verify the positive case directly, take a large finite frequency cube \(A=\{0,\ldots,m-1\}^d\), and write \(w_k=|A\cap(A+k)|/|A|\). For a strictly positive trigonometric polynomial \(f\), form \(g\) with Fourier coefficients \(\widehat f(k)/w_k\) on its finite support and zero elsewhere. For large \(m\) every required denominator is positive, and \(g\) is strictly positive by uniform convergence to \(f\). Then
\[
          f(\theta)=\int g(y)
              \left|\frac1{\sqrt{|A|}}\sum_{l\in A}e^{i l\cdot(\theta-y)}\right|^2\,d\mu(y).
\]
The modulus bars here mean the squared absolute value of the normalized character sum. Finite cubature in \(y\) on the coefficient functions turns this into a finite sum of squares by taking real and imaginary parts. The construction in §2.1 supplies the positive floor while retaining the \(d+1\) bound.

In particular arbitrarily small independent uniform-letter noise added to (RX1) changes its infinite-clock reversible answer from **no bounded degree** to the sharp \(d+1\) Euclidean placement on every compact positive interval. The change is at the exact boundary of the likelihood simplex. This does not assert that all tuples with zeros are obstructed. For example \((1+\cos\theta_j)\) is a sum of squares by \(\big((1+\cos\theta_j)^2+\sin^2\theta_j\big)/2\), and likewise for the other signs and coordinates.

## 11. The directed side of RX fits in the exact smooth dimension

**Theorem RZ.** For any finite trigonometric likelihood alphabet on a flat \(d\)-torus, including zeros, there is a common stationary directed placement in \(d\) separated Euclidean coordinates with a finite jump bound on each prescribed compact positive interval. The steps commute, the site likelihoods have a positive floor after absent letters are deleted, and the stationary law has finite Rényi entropies of every positive order. For a separating tuple the minimum among concentrated stationary directed models is \(d\). Thus the single table of RX has sharp concentrated directed dimension \(d\) and **no** bounded-degree reversible realization on that same interval.

Here are details, including how to maintain probability values when the smooth alphabet touches zero. Use [RT §11.1](realize.md) with \(X_{s,i}=K_{s-a} M_{f_i} K_a\), \(0<a<\min s\). Take as the low subspace \(F\) the real Fourier modes in the box \(\|n\|_\infty\le N\), and use its positive quadrature, evaluation isometry \(U\) and low matrices \(R_{s,i}=U F X_{s,i} F U^*\). The lower bounds \(R_{s,i}(r,l)\ge c_* w_l\) are uniform at large \(N\) and all times in the compact interval. Let \(H=I-F\).

Use the reversible scalar motion \(B\) of [the January construction §10](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md), with stationary law \(\xi\), ordinary all-plus locations on \(\mathbb N_0^d\), and root signs carrying a column \(a_0\) and row \(b_0\) satisfying
\[
                  \xi a_0=b_0{\bf1}=1,\qquad b_0B^j a_0=1
                                  \quad(j\ge0).
\]
Take the fixed power there large enough for all ordinary edges through radius two and all edges from every root sign to and from ordinary locations through radius two, with positive uniform lower bounds. The motion is irreducible with holds, bounded jumps and geometric position tails. The root signs need not have identical outgoing rows. Only the displayed scalar moments are used.

For a high frequency \(n\), place its real sine or cosine label at the ordinary location of coordinates
\[
                          1+\lfloor |n_l|/(N+1)\rfloor .
\]
The number of labels there is \(O((1+N)^d)\). All low modes remain on the root signs. Since the original alphabet has finite Fourier support, for large \(N\) the interacting high locations differ by at most one and a high location meeting the low subspace lies within two of the root. The folding of a real frequency and its negative respects these assertions.

At every scalar vertex take the low quadrature with weights \(w_r\) and independent uniform signs for the high slots, padding to a common finite size. For \(z=(s,i)\) form edge matrices exactly in the normalization of (RT4), namely the destination sign probability times
\[
                 B_{xy} R_z(r,l) + w_l D_z(x,r,\sigma;y,l,\tau).
\]
The perturbation \(D_z\) is given as follows. Denote the vector of low basis values by \(\phi(r)\), the column of occupied signs at \(x\) by \(\sigma_x\), and the projection onto its occupied high labels by \(H_x\). Write \(X_z\) in the orthonormal basis, identifying restrictions with their coordinate matrices.
\[
\begin{array}{c|c}
 \text{source and destination} & D_z\\ \hline
 \text{root, ordinary} &
          a_0(x)\phi(r)^* F X_z H_y \tau_y\\
 \text{ordinary, root} &
          \sigma_x^* H_x X_z F\phi(l)b_0(y)\\
 \text{ordinary, ordinary} &
          \sigma_x^* H_x X_z H_y\tau_y .
\end{array}
\]
Use zero elsewhere. All these entries before \(w_l\) have magnitude at most a fixed polynomial in \(N\) times \(\exp(-c N^2)\): the low and high endpoints are polynomial in number, and at least one heat factor acts on a high mode. Thus every perturbation is uniformly smaller than half the positive baseline on its support. No factor \(B_{xy}\) is inserted into the perturbation.

The sum \(P_s\) over letters is the direct sum on orthogonal channels of \(B\otimes U F K_s F U^*\) on grid functions independent of the signs, the diagonal high multipliers \(e^{-sE_n}\) on individual occupied sign channels, and zero elsewhere. Indeed the endpoint blocks disappear since \(K_s\) preserves the low and high spaces. In particular it is stochastic with common law \(\nu=\xi\) times the grid and sign laws. For each \(i\), \(\nu M_{s,i}\) is independent of \(s\): only the constant Fourier row survives an initial grid average and nonroot perturbations disappear by sign averaging. Products of signed terms contract their occupied signs exactly. At nonroot positions a break adjoining a baseline requires a centered sign to be averaged alone. Thus all contiguous signed strings split into complete low-to-high-to-low excursions, as in RT. Summing over intermediate positions gives the full \(H\)-projections, and the scalar root factors cancel by the displayed identities including \(j=0\). This gives every continuum word.

Finally the matrices satisfy \(P_s M_{t,i}=P_t M_{s,i}\). To check this, their low-to-low block has the same \(B^2\) factor on both sides and the continuum factor \(K_s X_{t,i}=K_t X_{s,i}\). In the low-to-high block \(B\) acts on the same fixed entrance column \(a_0\) and the same heat identity holds. In the high-source blocks \(P_s\) acts by the high diagonal heat, giving that identity once again. These exhaust the active channels. Apply the positive site conversion of RT §11.4 with a common small \(\gamma\) and \(N_{s,i}=(M_{s,i}-\gamma P_s/q)/(1-\gamma)\). The two-step transition to a given arrival letter \(i\) is \(P_s N_{t,i}\), symmetric in \(s,t\), proving commutation on the enlarged space. The conditional readout and common stationary law are those of RT. The finite number of cells above each ordinary grid position is uniformly bounded for the fixed \(N\), so dilation and offsets give the requested spacing and jumps in \(d\) coordinates. The geometric tails imply the concentration hypothesis. The matching lower bound follows at one clock from [CC §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chain-cut.md), since the measured span is a finite representative sum, contains the unit and has full rank for a separating tuple.

## 12. A sufficient test for arbitrary mixed intervals

The positive construction in RY has a graph version. In a real orthonormal eigenbasis of any closed connected smooth heat manifold suppose the multiplication matrices of all the likelihoods have representations
\[
                        M_{f_i}=\sum_j w_{ij}w_{ij}^*             \tag{RW1}
\]
with at most \(K\) heat basis coordinates in each \(w_{ij}\) and with any basis coordinate appearing in at most \(K\) of the vectors in total. There need be no metric control of the labels occurring together.

**Theorem RW.** Under (RW1) a common reversible model as in RR exists over any prescribed compact positive interval, with continuous transition probabilities and \(N_\pi(e^{-u})\le C(1+u)^C\). On a torus with the coordinate letters of §9, the row-width condition in (RW1) alone is necessary for any infinite set of clocks, in the real Fourier basis. The column-incidence condition is an additional sufficient hypothesis.

**Proof.** Define \(J\) with rows \(w_{ij}^*\) into the direct sum of the letter coordinate spaces. This is an isometry by \(\sum_i f_i=1\). Discard zero rows. The identity \(J^*D_iJ=M_{f_i}\) holds exactly. Use the head of RY with the same conditional realizations because the restricted inner products are unchanged. In the original slot basis every entry of \(J K_s J^*\) is a finite sum and the support is contained in the graph \(\Gamma\) connecting slots with any common basis coordinate. Its degree is bounded by \(K^2\).

For each original slot \(x\) let \(E(x)\) be the least energy in its support. Define heights by
\[
     h(x)=\min_y\left(
            \operatorname{dist}_{\Gamma}(x,y)+
           1+\max\{0,\lceil\log_2((1+E(y))/(1+R))\rceil\}
                                 \right).
\]
These are finite positive integers changing by at most one on edges. The number through height \(j\) is at most \(R^C C^j\), by Weyl counting, the column-incidence bound and the degree bound on graph balls. Every slot of height \(j\ge2\) has energy \(1+E(x)>(1+R)2^{j-2}\). All head vectors belong to the finite height-one region, where we change basis separately by letter to include them, completing with arbitrary orthonormal vectors. Treat the extra height-one vectors as ordinary slots with suffix length one. The head and ordinary slots together at height one cost at most \(R^C\), so the change of basis preserves the degree and count requirements and the one-level bound. Choose \(b\) large enough to include the additional suffixes.

Use the tail \(T_s\) in this basis directly as the signed matrix. At height one its norm bound is \(e^{-s_*R}\), and above it each original column has norm at most \(e^{-s_*E(x)}\) because \(J\) is isometric. Thus the exponential-threshold variant of (RR2) holds with \(2^j\) in the exponent. The suffix replication and probability construction of §§6–8 apply without the network of §§4–5. The allowed graph is fixed over the interval, so the common baseline is independent of time. Individual coefficients remain continuous under the fixed compressions and squares by finite degree. This proves sufficiency.

For necessity of the stated row width use the projection argument of §9.2 simultaneously for all site letters. The vectors in (RW1) there are the rows of the recovered isometry weighted by the square roots of the corresponding site probabilities. Passing from complex characters to sines and cosines costs at most a factor two. This reasoning gives no uniform column-incidence bound. Thus it leaves a precise distinction between a sparse positive decomposition of the likelihoods and the simple block-degree bound adequate in the directed RM construction.
