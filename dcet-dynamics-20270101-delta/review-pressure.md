# What survives an entropy discontinuity, and simultaneous iterate caps

The [weighted cap formula and graph inverse](pressure.md) pass the
following checks. I give an exact one-point interpretation in terms of
the upper semicontinuous regularization of measure entropy, a pair of
homeomorphisms showing that true entropies cannot always be recovered
from those data, and a two-point recovery without a semicontinuity
hypothesis. Finally I extend the metric theorem to arbitrary positive
continuous local penalties on all iterates.

## 1. Proof checks for P and Q

For Theorem P the first-crossing choice of \(n\) gives
\(n\le1+\log(\delta/r)/m\), which verifies the stated diameter
inequality even for an open set without a point of maximal diameter.
The chain metric dominates \(d_0\). Near-minimal chains remain
uniformly close to the point being tested, so the edge inequality
passes to the full local pair condition. The Baire cover requirements
have their weights fixed before taking the open neighborhoods of a
perturbed tuple, as needed. In the diagonal construction ensure
that the exponents \(b_sN_s\) are increasing even when successive
weights have very different suprema. One can take
\(b_s=s+\max_{j\le s}\|u_j\|_\infty\), or require the next minimum
length to exceed \(b_sN_s\). This keeps every subsequent coordinate
weight below the current error. All finite length choices remain
available. The changes do not affect the cost estimate.

For the pressure equation, a word of overlapping cover members gives
a lower bound on its orbit sum by the sum of their individual infima.
Discarding the final overshoot loses at most \(M l\), with \(l\)
the maximum length of that finite cover. The resulting pressure
inequality is valid before sending the cover diameter to zero.
For Theorem Q, upward closure makes every strict lower separating
functional nonnegative. The same is true of the zero-penalty face
after adding the positive cone. This sum is closed by weak-star
compactness on bounded mass sets. If all responses to the rank-one
increase agree, every positive one-coordinate test therefore has
the same infimum on the original set and on this enlarged face.
Every order-minimal member then vanishes on the penalty, precisely
the contradiction required by (P9). The argument uses the minimum
of mass **under** each dominating ergodic multiple, not a universal
minimum independent of the measure.

## 2. Exact information on an invariant ray

Suppose \(D<\infty\) and \(0<h_{\rm top}(T)<\infty\). For any
invariant probability \(\mu\), define
\[
 h^{\rm usc}(\mu)=
 \inf_{U\ni\mu}\ \sup_{\nu\in U\cap\mathcal M_T} h_\nu(T),
\]
using weak-star neighborhoods. For the cone \(\mathcal K_T\)
obtained from the leading one-coordinate data in (P7),
\[
 \boxed{\quad
 \left(\inf\{r>0:r\mu\in\mathcal K_T\}\right)^{-1}
                =h^{\rm usc}(\mu).\quad}                         \tag{R1}
\]
Use \(1/\infty=0\). This applies to nonergodic invariant probabilities
as well.

If \(h^{\rm usc}(\mu)>0\), take \(\nu_j\to\mu\) with entropies
tending to that value. Their normalized measures tend to the
corresponding multiple of \(\mu\), proving one bound. Conversely
write \(r\mu=\sigma+\lambda\) with \(\lambda\ge0\) and \(\sigma\)
a weak-star limit of convex combinations of normalized invariant
measures of positive entropy. Each finite combination is itself
\(\nu_j/h_{\nu_j}\) for an invariant probability \(\nu_j\), by
entropy affinity after normalization to mass one. Sequences suffice
on mass-bounded sets. Write \(b=\sigma(X)\), so
\(0<1/h_{\rm top}(T)\le b\le r\),
\(\nu_j\to\sigma/b\) and \(h_{\nu_j}\to1/b\). The remainder
\(\lambda\) is invariant as a difference. The probabilities
\((b/r)\nu_j+\lambda/r\) converge to \(\mu\) and their entropies
have lower limit at least \(1/r\). This proves (R1).

In particular if the invariant simplex is supplied as well, the
leading one-coordinate data are equivalent to its regularized
entropy function. For the reverse determination, taking a supremum
of \(h_\mu/\int u\,d\mu\) or of its version with \(h^{\rm usc}\)
gives the same value by positivity and continuity of the denominator.

**Two-time data give the true value.** Theorem Q determines
\(T|_{X_+}\) from the probe algebra and two-time responses. For any
given invariant probability \(\mu\), let \(q=\mu(X_+)\). Then
\[
 h_\mu(T)=
 \begin{cases}
 q\,h_{\mu|_{X_+}/q}(T|_{X_+}),&q>0,\\
 0,&q=0 .
 \end{cases}                                                     \tag{R2}
\]
Indeed the support core is closed and invariant, and its preimage
differs from it by a \(\mu\)-null set. The normalized complement
when present is invariant and has zero entropy by ergodic
decomposition. Affinity gives (R2). The right side is intrinsic to
the data and the supplied measure. For example, take the supremum
over finite Borel partitions of the core of the infimum over \(n\)
of the normalized entropy of the \(n\)-fold consecutive join.
The map and all the relevant measures on the core are known.
No upper semicontinuity is needed. All positive-entropy ergodic
probabilities can themselves be identified by testing the dynamics
on the core. Invariance of an arbitrary probability outside it is
not determined in general.

## 3. Even full one-coordinate responses can miss an ergodic entropy

**Theorem R.** There are two homeomorphisms of the same compact
zero-dimensional space with exactly the same invariant probabilities,
the same ergodic probabilities and the same optimal dimension for
every positive continuous one-coordinate penalty. A common ergodic
probability has entropy \(h>0\) for one map and \(2h\) for the other.
Both entropy maps fail upper semicontinuity there. Both support
cores \(X_+\) are the entire space.

### An odd-block subshift

We give the construction to avoid relying on a realization theorem.
Start with all binary words of a large odd length \(l_1\), say
\(l_1=21\). Given \(N_j\) words \(\mathcal W_j\) of odd length
\(l_j\), form each word of \(\mathcal W_{j+1}\) by interleaving
two arbitrary permutations of that list of words, then appending
one fixed designated word of \(\mathcal W_j\). Hence
\[
        l_{j+1}=(2N_j+1)l_j,\qquad N_{j+1}=(N_j!)^2 .
\]
Let \(Y_j\) be the two-sided subshift of bi-infinite concatenations
of \(\mathcal W_j\) with arbitrary origin. These are nonempty
nested compact subshifts. Write \(Y=\bigcap_jY_j\) and \(S\) for
its left shift. Every word of \(\mathcal W_j\) occurs in \(Y\),
as does its consecutive double. Indeed a double is permitted in
some word at the next level by choosing the first entries of the
two permutations alike. Each such next-level word occurs at every
higher level. Align the specified occurrence and use nested
compactness. It follows that \(h=h_{\rm top}(S)>0\). Explicitly,
the word entropy at \(l_j\) is at least
\(a_j=(\log N_j)/l_j\), and
\[
       a_{j+1}\ge a_j-1/l_j-(\log 2)/(2N_j+1)
\]
by \(\log N!\ge N\log N-N\). The losses sum to less than
\(\log 2\) since \(l_{j+1}\ge5l_j\) and \(N_{j+1}\ge2N_j\).
Subadditivity gives convergence of normalized word complexity,
so the subsequence bound suffices.

Both \(S\) and \(S^2\) are uniquely ergodic, with the same
probability \(\mu\). To check this, fix a binary test word of
length \(d\). In a level \(j+1\) word, among the first \(2N_j\)
subblocks every level \(j\) word starts once in each parity,
because \(l_j\) is odd. The number of occurrences wholly inside
these subblocks starting at a specified parity therefore equals
the sum of the ordinary internal counts of the test word over
\(\mathcal W_j\), independent of the chosen parity and the
level \(j+1\) word. The last subblock and crossings contribute
at most \(O(l_j+N_j d)\) more positions. After normalization by
the number of positions of the specified parity, the resulting
frequencies differ by at most \(O(d/l_j+1/N_j)\), including the
possible one-position difference between parity counts. Along
long intervals in any point of \(Y\), decompose into these
level \(j+1\) words, discarding the two end pieces and allowing
the same crossing error. For fixed \(j\) the end contribution
tends uniformly to zero as the interval grows. Thus all invariant
probabilities for \(S^2\) give each cylinder the same mass by
integrating the even-position averages and sending \(j\to\infty\).
This works at any cylinder offset by the parity statement. An
\(S\)-invariant measure exists by compactness and is \(S^2\)-invariant,
proving both assertions. By the entropy variational principle and
the power rule its two entropies are \(h\) and \(2h\).

### Common invariant data on finite-height layers

Choose \(w_j\in\mathcal W_j\), and let \(p_j\) be its periodic
repetition in the ambient binary shift. Include \(l_j\) phases
indexed by \(i\in\mathbb Z/l_j\mathbb Z\), even if repetitions
coincide. The first coordinate of phase \(i\) is \(S^i p_j\),
where \(S\) also denotes the ambient shift. Every limit of phases
as \(j\to\infty\) lies in \(Y\), since any fixed window eventually
fits in the doubled word just verified. Alternatively each such
periodic sequence belongs to every earlier \(Y_k\).
Their phase-uniform probabilities converge to \(\mu\), since
any limit is supported on \(Y\) and invariant under \(S\).

On layer \(j\), attach a two-sided full shift \(Z_j\) on
\(8^{l_j}\) symbols to every phase. To specify the topology,
let \(W\) be the one-point compactification of the disjoint union
of all phase copies of \(Z_j\), adding a point \(o\). Take
\[
 X=(Y\times\{o\})\cup
 \{(S^i p_j,(j,i,z)):j\ge1,\ i\in\mathbb Z/l_j\mathbb Z,\ z\in Z_j\}
\]
inside the ambient binary shift times \(W\). It is compact
metrizable and zero-dimensional. Its layer pieces are clopen and
the assertion about phase limits proves closedness.

For \(r=1,2\), define \(T_r\) on the limit component by \(S^r\).
On each layer advance the phase by \(r\), changing the first
coordinate accordingly. Leave \(z\) fixed except on the single
edge returning to phase zero, where the full shift acts once.
Since \(l_j\) is odd this is one cycle for either \(r\).
The resulting bijections are continuous, including at the limit
component by the exact shift action on the first coordinate and
the preserved layer index. Thus both are homeomorphisms.

For either advance, invariant probabilities on layer \(j\) are
precisely the uniform phase distribution times a shift-invariant
probability \(\nu\) on \(Z_j\), with the prescribed first coordinate.
Indeed all conditionals agree along the nonreturn edges and the
return edge forces shift invariance. Their entropy is
\(h_\nu/l_j\) by taking the \(l_j\)-th iterate, and the maximum is
\(\log 8\), achieved by the uniform Bernoulli law. The ergodic
probabilities there correspond to ergodic \(\nu\). Together with
the common \(\mu\) at the limit, these give all ergodic probabilities
since the layers and the limit partition the space into countably
many invariant Borel sets. General invariant probabilities are
the same on both systems.

The maximizing layer probabilities tend weakly to \(\mu\), with
entropy \(\log 8>2\log2\ge2h\). This proves both failures of
upper semicontinuity. The support of each maximizing layer
probability is the full layer. The phase cluster set is all of \(Y\).
Any adjacent pair \(u,v\) of words of \(\mathcal W_j\), including
equal words, occurs at the beginning of some \(\mathcal W_{j+1}\)
word. Any window of length at most \(l_j\) seen in \(Y\) straddles
at most two such words and hence occurs inside some level \(j+1\)
word. Every level \(j+2\) word contains that word. Thus every
allowed cylinder occurs in all sufficiently high phase cycles and
also with bounded gaps in \(Y\). In particular both \(X_+\) equal
\(X\).

Finally \(D=0\), so by (P3) and (P6) the entire one-coordinate
response to \(u>0\) is the supremum of \(h_\nu/\int u\,d\nu\)
over ergodic probabilities. At the limiting measure this ratio
is strictly smaller than the limit along the layer maxima for
either system. All layer terms agree. The responses are identical
for all \(u\) despite the different entropies of the very same
ergodic measure. This proves Theorem R.

## 4. Separate budgets for all iterate lengths

Let \(v_j\in C(X,(0,\infty))\), \(j\ge1\), with no uniform
positivity or compatibility condition as \(j\) varies. Require
simultaneously
\[
 \limsup_{\substack{y,z\to x\\y\ne z}}
        \frac{\rho(T^j y,T^j z)}{\rho(y,z)}
                    \le e^{v_j(x)}
              \qquad(x\in X,\ j\ge1).                            \tag{R3}
\]
The neighborhood in this condition may depend on \(j\).
In particular each \(v_j\) can be a positive continuous function
of the length-\((j+1)\) orbit segment.

For a finite prefix \(1\le j\le K\), use the least total cost of
a decomposition into permitted jumps,
\[
 W^{K}_0=0,\qquad
 W^{K}_n(x)=\min_{\substack{j_1+\cdots+j_l=n\\1\le j_i\le K}}
     \sum_{i=1}^l v_{j_i}(T^{j_1+\cdots+j_{i-1}}x).              \tag{R4}
\]
Define \(b_{W^K}(E)\) and \(B_k(W^K)\) by the definitions in
[pressure.md](pressure.md) with \(U_n\) replaced by \(W^K_n\).

**Theorem I.** The minimum Hausdorff dimension under (R3) is
\[
 \boxed{\quad
       \sup_{K\ge1}\ \sup_{k\ge0}\{k+B_k(W^K)\}.
       \quad}                                                    \tag{R5}
\]
Each inner supremum is the attainable optimum for the finite
prefix. There is a single background metric \(d_0\) for all
sequences of continuous positive penalties. The conversion from
\(d_0\) to a minimizing metric uses the penalties and a sequence
of scalar truncations. The procedure imposes the bounds locally
for each prescribed iterate, without a common neighborhood
requirement for infinitely many iterates.

**Finite-prefix estimates.** Suppress the superscript \(K\) and
put
\[
 m=\min_{j\le K}\min_X v_j/j>0,\quad M=\max_X v_1,\quad C=KM.
\]
Then
\[
 mn\le W_n\le Mn,\quad W_{n+r}(x)\ge W_n(x)-C,\quad
 W_{n+r}(x)\le W_n(x)+W_r(T^n x).
 \tag{R6}
\]
The second inequality uses an optimal path to \(n+r\). Truncate
at the last visited time \(\le n\) and finish by at most \(K\)
one-step jumps. The last inequality follows by concatenation.
On orbits close for \(n\) ticks, \(W_n\) varies by at most
\(n\epsilon\) once all \(v_j\), \(j\le K\), oscillate by at most
\(\epsilon\) at the chosen tolerance. Compare each candidate sum.
All the countable stability, entropy comparison and residual
cheap-cover arguments of Theorem P therefore apply. The proof
of (R5) does not require shift invariance of weighted subset
dimensions or a pressure variational principle.

For the lower bound choose a small \(\delta>0\) so that on a set
of diameter \(<\delta\) containing \(x'\), the image under each
\(T^j\), \(1\le j\le K\), has diameter at most
\(e^{v_j(x')+\epsilon}\) times its diameter, and the \(v_j\)
oscillate by at most \(\epsilon\) there. This follows from (R3)
and compactness, simultaneously for the finite list. For an open
set \(V\) of positive diameter \(r<\delta\) and \(x\in V\), take
\(n\) least with \(W_n(x)+\epsilon n\ge\log(\delta/r)\).
Induction on \(t<n\) gives
\[
         \operatorname{diam}_\rho T^t V
                   \le r\,e^{W_t(x)+\epsilon t}<\delta .
\]
Use the last jump of an optimal decomposition in (R4) and the
induction hypothesis at its starting time. Hence
\(\inf_V W_n\ge\log(\delta/r)-2\epsilon n\) and
\(n\le1+\log(\delta/r)/m\). As \(r\to0\) the lengths tend to
infinity by \(W_n\le Mn\). The open-cover comparison of Theorem P
yields \(b_W(E)\le\dim_H(E,\rho)\). The slicing argument in
[C, §1](caps.md) applies because the first cap makes \(T\)
globally Lipschitz. This proves the required lower bound at
every finite prefix.

**An edge cost with truncations.** Start with any compatible
\(d_0\le1\). Fix positive numbers \(\delta_j\to0\). Given \(y,z\)
and a finite word of jump lengths \(j_1,\ldots,j_l\), write
\(t_i=j_1+\cdots+j_i\), \(t_0=0\). Start with
\(s_l=d_0(T^{t_l}y,T^{t_l}z)\) and propagate backwards by
\[
 s_{i-1}=\min\left\{\delta_{j_i},\
       e^{-\max(v_{j_i}(T^{t_{i-1}}y),v_{j_i}(T^{t_{i-1}}z))}
                         s_i\right\}.                            \tag{R7}
\]
Let \(c(y,z)\) be the supremum of \(s_0\) over these words,
including the empty word giving \(d_0(y,z)\). It is continuous.
Words containing a jump \(>K\) contribute at most
\(\sup_{j>K}\delta_j\), since all operations are nonincreasing
in the sense \(s_{i-1}\le s_i\). The remaining words of total
length \(n\) contribute at most \(e^{-m n}\) for the finite-prefix
\(m\), leaving only finitely many relevant words at each tolerance.

Prepending a jump of length \(j\) gives
\[
 c(y,z)\ge\min\{\delta_j,\
      e^{-\max(v_j(y),v_j(z))} c(T^j y,T^j z)\}.
\]
Thus the desired one-edge inequality holds whenever
\(c(y,z)<\delta_j\). Define \(\rho\) by the infimum of sums of
\(c\) over chains as in (P4). This metric lies between \(d_0\)
and \(c\). For fixed \(j\) near-minimal chains between nearby
points have every edge below \(\delta_j\) and lie in a shrinking
neighborhood of the common limit. Their images prove (R3).
For a finite prefix simply allow words with letters \(\le K\)
and set the truncations there to one. The same construction works
on every compact system, including the infinite optimum cases.

**A common background metric.** Assume \(H_0,D<\infty\).
Enumerate countable dense families of all finite positive tuples
in the uniform norm, allowing every tuple infinitely often,
and run the coordinate construction of [C, §§2–6](caps.md) and
[Theorem P](pressure.md). At stage \(s\) write \(K_s\) for the
current tuple length, and \(W,m,M,C\) for its quantities in
(R4) and (R6). The stage is arranged as follows.

* Use template-count tolerance \(m/s\) in (C8), with resulting
  constant \(C_0\). In the complete-contact cover (P5) use the
  weights \(W_n\) with charges \(B_k(W)\). Take the minimal length
  above all earlier maxima and so large that \(mn\ge C+s\).
  Choose total budget \(e^{-s(C+1)}/\max(1,C_0)\) at exponents
  \(B_k(W)+1/s\). These choices use only countable stability,
  compact cheap-cover tests and the bounds \(mn\le W_n\le Mn\)
  for the eventually periodic set.
* After the finite subcover, let \(N_s\) be its largest length.
  Take the smoothing error and next coordinate weight
  \(e^{-b_sN_s}\) with \(b_s=s+\max_{i\le s} M_i\), where \(M_i\)
  are the earlier and current one-step upper bounds. Impose the
  summable subsequent changes as in Theorem P. The limiting
  coordinates yield one compatible \(d_0\) independent of which
  infinite penalty sequence will be specified.
* For a member \(V\) of length \(n\) and charge \(k\), put
  \(r_V=e^{-\inf_V W_n}\). At most
  \(C_0 e^{mn/s}(2/r_V)^k\) subsets suffice on each of which all
  the first \(n\) iterates have \(d_0\)-diameter at most \(C_D' r_V\).
  This is exactly the finite array estimate, since \(r_V\ge e^{-M N_s}\)
  dominates all errors and later weights.

Now fix any desired infinite list of penalties and let the right
side of (R5) be \(P<\infty\). Choose a subsequence of stages with
\(K_s\to\infty\) strictly increasing and with tuple \(\tilde v\)
satisfying
\[
          (1-\epsilon_s)v_j\le\tilde v_j\le v_j
                       \quad(1\le j\le K_s),\qquad \epsilon_s\to0 .
\]
This is possible by approximating from below one finite prefix at
a time, with any prescribed successive relative errors. In the
remaining estimates \(W,m,M,C\) refer to the approximating tuple
at that stage. By comparison of each path and of covering costs,
\[
          B_k(W)\le B_k(W^{K_s}_{\rm true})/(1-\epsilon_s)
                       \quad(0\le k\le D).
\]
Choose the positive \(\delta_j\to0\) so that at every selected stage
\(\sup_{j>K_s}\delta_j\le e^{-M N_s}\). For each fixed \(j\)
only finitely many constraints arise, so one may take the minimum
of their bounds and \(1/j\).

Use (R7) with the **true** penalties. On each of the covering
pieces just described a word containing a jump \(>K_s\) contributes
at most \(r_V\). With only smaller jumps and total length \(t<n\)
the \(d_0\) estimate suffices. For \(t\ge n\) the contribution is
at most \(e^{-W_t(y)}\le e^C r_V\) by (R6) for any starting
point \(y\) in the piece. Thus its \(\rho\)-diameter is at most
\(C_D'' e^C r_V\), and the mesh is \(O_D(e^{-s})\).
For fixed \(p>P\), eventually \(p-k>B_k(W)+2/s\) for all
\(k\le D\). Since \(mn\le\inf_V W_n\), summing the \(p\)-cost
at this stage gives at most
\[
             (C_D'')^p 2^D\,e^{p C-s(C+1)} \longrightarrow 0 .
\]
This proves the upper bound for the infinite list. For a single
finite prefix use the analogous subsequence with fixed \(K_s=K\)
and the words restricted to that prefix, without any larger-jump
conditions. This proves all assertions of Theorem I.

The local quantifier in (R3) is essential to this proof. Large
jumps can be made irrelevant on earlier covers because their
thresholds for the exact local inequality may shrink with the
jump length. The result makes no claim for a single common
neighborhood prescribed for every iterate.
