# Reversal with a hidden change of labels

## 1. Audit of the cut argument

I find no gap in [H1–H6](rigiditycuts.md) under the stated finite
schedule, common support geometry, common stationary law and strict
alternating rank surplus. In particular the controlled schedule step
need not be stochastic separately at each label.

* In H3, use a path with an emission at each site and the schedule
  label on every crossing. Conditional emission laws agree, so the
  only costs before projection are the finite initial entropy and the
  sum of the joint crossing costs. A run can be defined on a half-open
  time interval, assigning the initial emission and crossing to each
  tick. This avoids sharing an emission between martingale increments.
  The Poisson correction has the stated sign. The finite support makes
  the initial entropy finite for each individual competitor, which is
  all that the order of limits uses.
* In H4 the finite lists, including the signed join, can have different
  lengths. Fixing each cut site gives the alternating factorization
  before summing over sites. It is independent of row stochasticity of
  the individual divided kernels. Prefixing by blanks costs one
  polynomial factor in the first cut, not one per subsequent cut.
  The adjoint pairing is observable because a positive prefix
  separates the two marked halves. The rank contradiction only uses
  one fixed large repetition count, so convergence for fixed words is
  sufficient.
* In H1 the Perron control is supported where both edge probabilities
  are positive for that label. Both log ratios cancel exactly under
  its stationary edge measure. A symmetric matrix with nonnegative
  entries has absolute quadratic forms bounded by the form at absolute
  values. In H2 the square roots of endpoint masses and the product of
  the schedule weights are exactly the factors left after path
  reversal. Conditioning on observations preserves the averaged
  affinity by equality of the observed marginals.
* H5 follows by completing a square in the two oriented edge flows.
  For H5a a jump of index length at most \(A\) crosses at most \(A\)
  cuts. The short-interval argument correctly charges each boundary
  edge at most \(A\) times without using a whole-line cut when an
  exterior edge might skip the entire interval.
* In H6 the common-length padding in
  [R3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-AC.md) is essential to the
  entrywise domination by one power of the scheduled transition.
  The killed contribution is unchanged and the scalar powers remain
  observable because the inserted lists have exterior blanks.
  Positivity and finitely many positive initial masses then give the
  spectral-radius conclusion even for a reducible killed kernel.

## 2. A second reversal experiment

Use the same hypotheses and notation as H1. Let \(\tau\) be **any**
involution of the hidden sites preserving each mark. It need not
preserve the stationary masses or the positions. Write \(J\) for
permutation by \(\tau\) in counting coordinates. Define
\[
 H_s(x,y)=\sqrt{P_s(x,y)P_s(\tau y,\tau x)},\qquad
 H=\sum_s p_s H_s,\qquad B=JH .
 \tag{T1}
\]
Thus \(B\) is symmetric with nonnegative entries. Assume in addition
that \(B\) is positive semidefinite on finitely supported vectors.
For example this holds if
\(\sum_s p_s P_s(x,\tau x)\ge 1/2\) for all \(x\).
Indeed \(B(x,y)\) is the weighted sum of geometric means of
\(P_s(\tau x,y)\) and \(P_s(\tau y,x)\). In the quadratic form, bound
each pair of off-diagonal products below by minus the sum of the
corresponding squares with these two transition probabilities.
The resulting lower bound is
\(\sum_x(2\sum_s p_s P_s(\tau x,x)-1)|v_x|^2\).

**Theorem T.** There exists \(\gamma>0\), uniform in the realization
and the involution under the fixed test and packing data of H1, such
that
\[
                         \|H^j\|\le e^{-\gamma(j-1)}
                         \quad(j\ge1).
                         \tag{T2}
\]
If \(M_j^\tau\) is the original stationary path law reversed and
relabelled by \(\tau\) at every site, with the schedule labels
reversed in order, then
\[
 \sum_\omega\sqrt{M_j(\omega)M_j^\tau(\omega)}
     =\langle\sqrt\pi,H^j J\sqrt\pi\rangle
     \le e^{-\gamma(j-1)} .
 \tag{T3}
\]
The observed laws still coincide because the involution preserves
the marks. The same conditional-affinity and testing consequences as
in H2 follow, with the one-tick shift in the exponent.

In particular a model below the visible dimension cannot be invariant
under reversal with such a hidden change of labels. The raw reversed
path law of the same chain could already be exponentially distinct
from the forward one. Section 5 exhibits this distinction.

### 2.1. Entropy cost for finite controls

Consider the finite stationary controls of H3. Assume now that
\(\nu_{\tau x}=\nu_x\), the support is \(\tau\)-invariant, and on its
\(L^2(\nu)\) space
\[
 R_s^*=J R_s J,\qquad Q=J\sum_s R_s\succeq0 .
 \tag{T4}
\]
Here \(R_s\) includes the schedule probability and
\(A_s=R_s/p_s\). We claim that their H3 costs are bounded below by
a uniform positive \(\gamma\). Otherwise take a sequence of costs
tending to zero. The convergence of fixed words in H3 applies.

Use the prefixed alternating matrix \(U(x)\) of H4 and its fixed
continuum target matrix \(H_k\). Put \(F(x)=U(x)-H_k\). On the
controls, \(J\) is now unitary, fixes \(1\), and commutes with the
marks. For each entry \(F_{ab}=L_{ab}1\), with the constant term
included, there is the exact identity
\[
 \langle F_{ab},Q F_{ab}\rangle_\nu
   =\langle1,L_{ab}^{\mathrm{rev}}
                   (\sum_s R_s)L_{ab}1\rangle_\nu,
 \qquad L_{ab}^{\mathrm{rev}}=J L_{ab}^*J.
 \tag{T5}
\]
The reversed list uses the same forward divided kernels and conjugate
coefficients. This is an allowed scalar test, since the central gap
is one additional scheduled jump. As the costs tend to zero the sum
of (T5) over all entries tends to its continuum value
\(\sum_{ab}\langle F^c_{ab},K_\star F^c_{ab}\rangle\), where
\(K_\star=\sum_s p_s K_s\). This is bounded above by H4, hence less
than \(4^{-k}/2\) for the same choice of prefix.

On the other hand \(Q\) is a positive contraction by (T4) and the
stationary Markov contraction estimate. Hence
\[
 \langle F_{ab},Q F_{ab}\rangle_\nu
       \ge \|Q F_{ab}\|_\nu^2
       = \|(\sum_s R_s)F_{ab}\|_\nu^2 .
\]
The rightmost step is stochastic and uses only allowed jumps for
finite entropy. It appends one initial blank to \(U\) and leaves the
constant matrix fixed. The H4 pointwise rank bound now has first
factor \(V(1+q+L)\), so for one fixed large \(k\) the sum on the
right is at least \(4^{-k}\). This proves the cost gap.

### 2.2. From the cost gap to powers

By Cauchy–Schwarz, \(\|H\|\le1\). Indeed in the bilinear form with
absolute vectors \(u,v\), split each term into
\(|u_x|\sqrt{p_sP_s(x,y)}\) and
\(|v_y|\sqrt{p_sP_s(\tau y,\tau x)}\), and sum their squares.
Work first on a finite \(\tau\)-invariant compression, keeping the
same names for the compressed matrices. Then \(0\le B\le I\)
as an operator and \(H=JB\). The real symmetric matrix
\(B^{1/2}JB^{1/2}\) has the same nonzero eigenvalues as \(H\).
Its norm is therefore the spectral radius \(\lambda\) of \(H\).

If \(\lambda>0\), choose a strongly connected Perron block.
Its \(\tau\)-image is another Perron block since \(H^\top=JHJ\).
For every \(x\) in the chosen block there is a nonzero outgoing
entry of \(H\), so row \(\tau x\) of \(B\) is nonzero. A positive
semidefinite matrix then has \(B(\tau x,\tau x)>0\) by the
two-by-two principal minors. Thus \(H(x,\tau x)>0\). Applying
the same argument to \(\tau x\), which belongs to the image Perron
block, gives the return edge. Hence this block is
\(\tau\)-invariant. Its compression still has \(JH\succeq0\).
Choose a positive right Perron vector \(v\) on that block and set
\[
 \nu_x=\frac{v_x v_{\tau x}}{\sum_z v_z v_{\tau z}},
 \qquad R_s(x,y)=\frac{p_s H_s(x,y)v_y}{\lambda v_x}
 \tag{T6}
\]
inside the block. The left Perron vector is \(Jv\), so (T6) is stationary. The edge
flows are invariant under \((x,y)\mapsto(\tau y,\tau x)\) separately
for each \(s\). Positivity in (T4) follows because the quadratic
form of \(J\sum_s R_s\) in \(L^2(\nu)\) is a positive multiple of
the form of \(B\) at the vector with entries \(v_x f_x\). Finally
the \(v\)-ratios in H3 cancel by stationarity and the remaining
antisymmetric log ratios by the indicated flow symmetry. Thus
\(-\log\lambda\ge\gamma\).

For \(j\ge1\),
\[
    H^j=J B^{1/2}(B^{1/2}J B^{1/2})^{j-1}B^{1/2}.
\]
This proves (T2) on the finite compression, including the zero
spectral radius case. Increase through finite \(\tau\)-invariant
compressions. Strong convergence of every fixed power follows from
the uniform contraction bound. Factoring path probabilities now
proves (T3). The positive square roots were needed because \(H\)
itself need not be normal.

## 3. Exact symmetry with an indefinite scalar product

The rank argument also has a version without probabilistic
permutations. Suppose \(J\) on \(L^2(\pi)\) is bounded, self-adjoint
and boundedly invertible, fixes \(1\), and satisfies
\[
       J P_s=P_s^*J,\qquad J D_i=D_i J
\]
for all measured real marks and steps used in the alternating test.
Let \(A\) be a finite linear combination of positive-length blank
lists, using only these steps, normalized by \(A1=1\). If
\(JA\succeq0\), the dimension deficit is impossible.

Indeed (T5) holds with \(J^{-1}L_{ab}^*J\) in place of the reversed
list and \(A\) in the central gap, by direct multiplication.
The continuum cost is at most a fixed constant times H4. Meanwhile
\[
       \|A F_{ab}\|^2\le
       \|J^{-1}\|^2\|JA\|\langle F_{ab}, JA F_{ab}\rangle.
\]
The initial factor in the rank bound only changes by adding the
maximum length of the fixed blank lists to \(q+L\), even with
signed coefficients. Increasing the prefix constant in H4 proves
the contradiction. Thus for one step every polynomial \(a\) with
\(a(0)=0\), \(a(1)=1\) must fail \(J a(P)\succeq0\) whenever this
adjoint relation holds and the rank surplus is strict.

## 4. A class excluded even without the positivity of the vertex step

Let \(S\) be any reversible vertex transition with probability
\(\rho\). On its positive directed edges take
\[
     \pi(x,y)=\rho_x S(x,y),\qquad
     P((x,y),(y,z))=S(y,z),\qquad
     D_i(x,y)=D_i(y,x).
     \tag{T7}
\]
These are walks with observations attached to unoriented edges,
including randomized emissions given the edge. Reversal followed by
\(\tau(x,y)=(y,x)\) preserves the path law. With
\(C f(x)=\sum_y S(x,y) f(x,y)\), one has
\[
                 P=J C^* C,\qquad C C^*=I .
\]
Thus \(JP\) is a projection and Section 3 applies, regardless of
the spectrum of \(S\). Alternatively \(B\) in (T1) is the counting
coordinate version of \(JP\), so (T3) contradicts exact invariance.
Any bounded-degree, bounded-jump vertex placement yields an edge
placement in the same dimension by finite splitting at the tail.

One can also see this special case directly. The observed edge
transfer on vertices has entries \(S(x,y)D_i(x,y)\), self-adjoint in
\(L^2(\rho)\). The H4 reversal test therefore applies with each
letter attached to its crossing. Theorems T and Section 3 cover
additional settings where such a vertex interpretation is absent.

## 5. An explicit line family passing the raw reversal and escape tests

Here is an example separating the mechanisms. It has polynomial
stationary tails, an infinite-dimensional space of new past
directions at the current tick, full binary choices at positive
spatial density, exponential separation from ordinary reversal,
and polynomial finite-set escape. It fails the new test in the
strongest possible way. No claim of matching torus words is made.

Use vertices \(x=0,1,\ldots\) with \(\rho_x=c(1+x)^{-2}\). Choose
an infinite binary string \(\omega_j\) containing each finite string
arbitrarily far out, for example by successively listing all words
of length at most \(m\) for \(m=1,2,\ldots\). Choose numbers \(a_x\)
in open intervals with the following centers and radius \(1/500\),
\[
     a_{2j}:\quad 1/12+\omega_j/24,\qquad
     a_{2j+1}:\quad 1/12 .
\]
Take
\[
    S(x,x+1)=a_x\frac{\rho_{x+1}}{\rho_x},\qquad
    S(x,x-1)=a_{x-1}\quad(x>0),\qquad
    S(x,x)=s_x
\]
where the remaining mass is assigned to holding. Choose each \(a_x\)
so \(s_x\) differs from the finitely many preceding holding values.
This is possible since \(s_x\) is strictly decreasing in \(a_x\)
for fixed preceding choices. The chain is reversible and connected.
All existing transitions are bounded below by a fixed constant.
Holding is uniformly greater than \(1/2\), and \(s_x\le1-\epsilon\)
for a common \(\epsilon>0\).

Use the directed edge chain (T7) and at least the symmetric mark
\(D(x,y)=1_{x=y}\), equivalently a strictly positive binary readout
affinely spanning this mark. Place the outgoing edges consecutively
at each vertex in the order of their heads. The degrees are three
except at zero. Thus jumps have bounded index length, and the
stationary masses in this order are comparable to \((1+i)^{-2}\).

* **Spatial complexity.** The entry from \((2j+1,2j+1)\) to
  \((2j+1,2j)\) is \(a_{2j}\), a fixed displacement in this ordering.
  These entries, spaced six indices apart, distinguish the two
  disjoint closed intervals containing the two choices. Every finite
  pattern occurs arbitrarily far out, so compactness of the bounded
  local tables gives all infinite binary prescriptions on this
  arithmetic progression in the translated limit set. The same
  conclusion holds for the divided likelihood tables by summing
  letters.
* **Ordinary reversal.** An edge-state transition can have a positive
  reverse only for \((x,y)\to(y,x)\), including loops. The matrix
  \(G\) in H1 is a weighted permutation, with nonzero entries
  \(\sqrt{S(x,y)S(y,x)}\le1-\epsilon\). Its norm is bounded away
  from one. In contrast every path is distributed exactly as its
  reversed and flipped path.
* **Escape.** For a set \(U\) of \(m\) vertices and any function
  supported there, telescope from each \(x\in U\) to the first
  point to its right outside \(U\), at most \(m\) steps. Along this
  segment the edge weights \(\rho_yS(y,y+1)\) are at least
  \(c_1\rho_x/(m+1)^2\). By Cauchy–Schwarz and summing over \(x\),
  \(\|f\|_\rho^2\le C(m+1)^4\langle f,(I-S)f\rangle_\rho\).
  Thus the killed vertex norm is at most \(1-c_2(m+1)^{-4}\),
  since \(S\) is positive semidefinite by holding. Remaining in
  any \(m\) edge states implies remaining in at most \(m\) tail
  vertices. This proves H6 already with \(N=1\).
* **New directions.** In the notation of
  [Theorem P](placement.md), the strict past space \(V_0\) is the
  full space of functions of \(x\), the current tail. Indeed \(P^*\)
  maps into that space and the probability of \(l\) successive
  previous loops is \(s_x^l\). Distinctness and compact polynomial
  density give the full space. Hence \(E=V\ominus V_0\) contains
  \((D-s_x)f(x)\) for every \(f\in L^2(\rho)\), an infinite-dimensional
  space. The strict future likewise contains every function of \(y\).
  Its projection onto \(E\) has infinite rank, since the pairings of
  \(g(y)\) with these directions are the pairings on vertices of
  \(s_x(I-S)g(x)\) with \(f(x)\). This operator has kernel precisely
  the constants by connectedness. Thus even the future-visible part
  of the defect is infinite.
* **No accretive power.** The formula
  \(P^l=J C^* S^{l-1} C\) follows from \(C J C^*=S\). A bounded
  accretive operator \(T\) has \(\ker T\subset\ker T^*\), since the
  positive real part then vanishes on \(\ker T\). Here \(\ker C\)
  lies in \(\ker P^l\) for every \(l\ge1\), whereas
  \((P^l)^*(D-s_x)=C^* S^{l-1}(I-S)s\ne0\) by strict positivity of
  \(S\) as an operator and nonconstancy of \(s\). Thus the
  positive-power method alone does not exclude this family.

The example tests the compatibility of the listed hidden traits.
It is the exact or approximate change-of-label reversal, subject to
the positivity in (T1), that the new theorem obstructs below the
visible dimension. A general directed line model need have no such
involution.

## 6. Stability under a small negative part

In Theorem T one may weaken positivity to \(B\ge-\delta I\) for
some uniform \(\delta>0\) depending only on the fixed rank test
data. The bound becomes \(\|H^j\|\le C e^{-\gamma' j}\).
This includes involutions with average flip probability slightly
below \(1/2\) at every site.

First there is a uniform \(\eta\in(0,1/10)\) and a sufficiently
small \(\delta>0\) such that all finite \(\tau\)-invariant
compressions have spectral radius at most \(1-\eta\). Otherwise
take compressions with \(\delta\to0\) and Perron radii
\(\lambda\to1\). A Perron block \(U\) disjoint from its
\(\tau\)-image has no crossing edges in at least one direction
between the two blocks, by strong connectivity. Hence one diagonal
block of \(B\) on \(U,\tau U\) is zero. By positivity of
\(B+\delta I\), its off-diagonal block has norm at most
\(\sqrt{\delta(1+\delta)}\) by Cauchy–Schwarz, contradicting the
radius of \(H_{UU}\). Thus use (T6) on an invariant Perron block.
For \(\|v\|=1\) the normalizing denominator obeys
\[
    \lambda\langle v,Jv\rangle=\langle v,Bv\rangle
            \ge \|Bv\|^2-2\delta=\lambda^2-2\delta
\]
since \(-\delta I\le B\le I\). The cost is still
\(-\log\lambda\to0\). For the resulting self-adjoint contraction
\(Q\) in (T4), every uniformly bounded \(f\) has
\[
    \langle f,Q f\rangle_\nu
       \ge-\delta\|f\|_\infty^2/(\lambda^2-2\delta)
\]
by the same congruence as before. Apply this to
\(f=(I-Q)F_{ab}\), uniformly bounded at the chosen fixed \(k\)
since \(Q\) is stochastic and the divided steps have bounded row
sums. The identity
\[
     Q-Q^2=(I-Q)Q(I-Q)+Q^2(I-Q)
\]
shows \(\langle F_{ab},Q F_{ab}\rangle_\nu
\ge\|QF_{ab}\|^2-o(1)\), as the last summand is positive.
This gives the same rank contradiction.

To pass to powers uniformly, work on a finite compression, letting
\(B_+\) denote its positive part. In the two eigenspaces of \(J\)
write \(B=\left(\begin{smallmatrix}A&D\\D^*&L\end{smallmatrix}\right)\).
Then \(\|D\|\le(1+\delta)/2\) by subtracting
\((1-\delta)I/2\). For \(t>1-\eta\) the Schur complement
\[
        A-tI-D(L+tI)^{-1}D^*
\]
is strictly negative. Indeed it is negative for large \(t\) and
cannot become singular because \(B-tJ\) is invertible.
For \(\delta<1/20\) its derivative is at most
\((-1+\|D\|^2/(t-\delta)^2)I\le-I/2\).
Thus for \(t\ge1-\eta/2\) it is at most \(-\eta I/4\).
Replacing \(B\) by \(B_+\) changes the complement by \(O(\delta)\)
uniformly, by the inverse identity and \(L+tI\ge(0.9-\delta)I\).
Decrease \(\delta\) again. Applying the same proof to \(-J\)
gives spectral radius at most \(1-\eta/2\) for \(JB_+\), whose
spectrum is real. The positive-case factorization of Section 2.2
now yields \(\|(JB_+)^m\|\le(1-\eta/2)^{m-1}\).
Fix \(m\) making this at most \(1/4\). Since both steps are
contractions, \(\|H^m-(JB_+)^m\|\le m\delta\). A final decrease
of \(\delta\) gives \(\|H^m\|\le1/2\) uniformly. Strong passage to
the full space and submultiplicativity complete the proof.
