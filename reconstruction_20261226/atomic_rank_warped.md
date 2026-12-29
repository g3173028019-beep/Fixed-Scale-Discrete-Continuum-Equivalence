# The warped four-torus has one-dimensional cost at fixed waiting horizons

26 December 2026. This gives a counterexample to a dimension-four lower bound without sufficient observed directions, even when high but fixed orders and waits are recorded. It also distinguishes three sources of cardinality cost: Gram rank, positivity for a small fixed step, and the number of visible spectral levels exposed by long waits.

## 1. Model and answer

Use the example of [Proposition C](time_moments.md). On the torus with period-\(2\pi\) coordinates \(x,y,z,w\), take
\[
   A(x)=1+c\sin^2 x,\qquad
   g=A^{-1}dx^2+\epsilon^2 A^{-2}dy^2+\epsilon^2(dz^2+dw^2)
\]
with \(0<c\le1/4,\ 0<\epsilon\le1/2\). The entire Laplace band through 1 is \(B=\operatorname{span}\{1,f\}\) with \(f=\cos x\), \(Hf=f\). Fix \(m\ge4\) and a positive integer \(D\). Record all tensors of at most \(m\) insertions with individual waits from 0 through \(D\) in integer multiples of a fixed \(t>0\), as well as the full band action and the exact cutoff.

**Theorem RW.** Among finite positive-mass reversible stochastic realizations, both the least number of sites and the least number of distinct evaluations of \(f\) are comparable to
\[
                          1+t^{-1/2}.
\]
The constants can depend on \(c,\epsilon,m,D\). The upper bound holds with positive definite operator, bounded degree and jumps of size \(O(\min(1,\sqrt t))\) on a weighted circle. No finite transition suffices for all \(D\) at a fixed \(t\). Quantitatively, for every \(m\ge4\), \(D\ge1\), the number of sites obeys the simultaneous lower bound
\[
               N\ \ge\ \max\{c_0(1+t^{-1/2}),\ \lfloor D/2\rfloor+3\},
\tag{RW1}
\]
with \(c_0>0\) independent of \(m,D,t\). The second bound counts states of the transition and need not count distinct probe values. Nothing here asserts a uniform upper constant as \(D\) increases.

## 2. The lower bounds

The case \(q=1\) of [R1–R2](atomic_rank.md) needs just the band action, the static fourth tensor, and the single entry \(\langle f^2,Pf^2\rangle\). To see it directly, let \(n\) be the number of distinct values, \(a=e^{-t}\), \(s_j=\int f^j\,d\mu\) for even \(j\), and \(b=\langle f^2,H_t f^2\rangle\). With \(X,Y\) consecutive states of any realizing chain,
\[
 \mathbb E|\xi|^2=2(1-a)s_2,\quad
 \mathbb E|\xi|^4=2s_4-8a s_4+6b,\quad
 \mathbb E|\mathbb E(\xi\mid X)|^2=(1-a)^2s_2 ,
 \qquad \xi=f(Y)-f(X).
\]
Thus (R2) gives the explicit bound
\[
           n\ \ge\
          \frac{\sqrt{2(1-a)}\,s_2}
               {\sqrt{2s_4-8a s_4+6b}}.
\tag{RW2}
\]
On the continuum the denominator is \(O(t)\) by the fourth-increment cancellation, while the numerator is bounded below by a constant times \(\sqrt t\) for \(0<t\le1\). Nor can there be zero sites. This proves the first bound uniformly in the protocol once these observations are included.

For the rank bound put \(p=f^2-s_2\). The density and \(f^2\) are invariant under \(x\mapsto x+\pi\), whereas \(f\) changes sign. Hence \(p\perp B\) by the first and third moments, in the continuum and in each realization. All its propagations remain orthogonal to \(B\) by reversibility. The generator in the variable \(z=\cos x\) is
\[
      H F(z)=z F'(z)-(1-z^2)[1+c(1-z^2)]F''(z).
\]
On a polynomial of degree \(k\ge2\) the new leading term is of degree \(k+2\) with nonzero coefficient \(-c k(k-1)\) times the old leading coefficient. Thus \(H^j p\) are independent, and \(p\) has infinitely many distinct nonzero spectral components. The matrix
\[
       \big(\langle p,H_t^{i+j}p\rangle\big)_{i,j=0}^{\lfloor D/2\rfloor}
\]
is positive definite: a nonzero polynomial of the specified degree cannot vanish at all the distinct visible positive heat multipliers. It is also the Gram matrix of the finite-model propagations of \(p\), with all its entries prescribed. The full rank therefore costs \(\lfloor D/2\rfloor+1\) dimensions **in addition** to \(B\). This proves (RW1). If one uses a total insertion bound larger than four, constant insertions can extend the effective central wait further. The same proof gives \(\lfloor(m-3)D/2\rfloor+3\) sites since \(m-4\) extra units between the two outside pairs allow every central sum through \((m-3)D\).

## 3. A weighted one-dimensional upper construction

All the retained probes depend only on \(x\). Products keep this property, and the heat evolution on this subspace is generated exactly by
\[
             L=-A\partial_x^2+\tfrac12 A'\partial_x
               =-\rho^{-1}\partial_x(\rho A\,\partial_x),\qquad
                         \rho=A^{-3/2}.
\]
The normalized marginal volume on this circle is proportional to \(\rho\,dx\). Consequently all the tensors in the question can be computed on the circle alone. The first omitted circle eigenvalue is \(1+c>1\) as in Proposition C. The comparison now uses an **analytic uniformly elliptic weighted diffusion** on the circle. The weighted circle is an auxiliary source for constructing the discrete transition, without asserting that it is an ordinary unweighted one-dimensional Riemannian realization.

For completeness, the local construction of [Theorem UA](atomic_audit_protocols.md) applies on this circle with the following checks.

* Its distance is that of the analytic metric \(A^{-1}dx^2\), and \(\rho\,dx\) differs from metric length by the positive bounded smooth factor \(A^{-1}\). All small balls have mass comparable to their radius. The Voronoi argument uses intervals, with the same high-order local rule and global Gram correction. All packing and shell estimates in [U](bounded_degree.md) apply with \(d=1\).
* The needed heat estimates are for a positive smooth density and a symmetric elliptic operator. They follow directly from [Neel and Sacchelli, Theorems 1.2 and 1.4](https://arxiv.org/pdf/2012.12888#page=5) applied to the generator \(-L\). In the arclength coordinate it has principal part \(\partial_s^2\) and smooth drift, so their full-rank condition holds, and locally the squared distance is ordinary arclength squared. The measure normalization is constant. Alternatively conjugation by the square root of the relative density gives an ordinary circle Schrödinger operator with a bounded analytic potential.
* The analyticity input in UA uses [Seeley's coefficient characterization](https://arxiv.org/pdf/1410.2637#page=4), valid for a positive analytic elliptic operator on a closed analytic manifold. Changing the positive analytic volume is harmless by the same unitary conjugation, and one may shift by the identity for strict positivity. The analytic-vector multiplication, Gaussian representation and finite jet bounds in UA then apply. Analytic functions on the connected circle cannot be nonzero and flat at a point. The smooth eigenfunction unique continuation needed in the static proof would also follow from the second-order ODE here.
* Local row interpolation, skew correction and spectral exclusion use only ball masses, the jet estimate, reversibility and the strict next eigenvalue gap. These properties hold on this circle. [The invertibility refinement](atomic_audit_obstruction.md) uses interval overlaps in the same manner. On any range of steps bounded away from zero, the common-site construction in UA applies.

This gives \(O(1+t^{-1/2})\) sites at each fixed horizon. Composing the circle tensor identification with the integral equalities just proved supplies a unital band comparison to the four-torus. Together with (RW2) this is the asserted order. No independent four-dimensional site geometry has been imposed. Requiring a dense geometric sample of the entire four-torus would be an additional restriction on the comparison.

## 4. What changes when delays are removed?

For the same first band, all static moments through any fixed degree plus all tensors through three insertions at arbitrary waits have a model of **bounded size independent of the step**. Choose a finite positive quadrature of the law of \(f\) through the requested degree or degree three, whichever is larger. Symmetrize under \(f\mapsto-f\) by splitting into equal-mass pairs, keeping a zero pair if needed. The following construction uses that quadrature with values \(f_i\) and masses \(\pi_i\). In \(L^2(\pi)\) let \(\Pi_0\) be projection onto 1 and \(\Pi_f\) projection onto \(f\). Set
\[
           P=\gamma I+(1-\gamma)\Pi_0+(a-\gamma)\Pi_f,\qquad
                         a=e^{-t},\quad 0<\gamma<a .
\]
For each \(t>0\) choose \(\gamma\) sufficiently close to \(a\) that
\[
           (a-\gamma)\max_i |f_i|^2/s_2 < 1-\gamma .
\]
This is possible since \(a<1\). Every entry is positive, the operator is positive definite, and the whole spectral space at cutoff \(a\) is the constant and \(f\). Reversing the propagation on the first factor reduces the triple tensor to a static one on band arguments. Thus one delayed fourth entry produces an unbounded cardinality cost over positive steps where the given lower-order observations alone require only a fixed number of sites.

## 5. A sharp transition and the exact horizon cost above it

For the full protocols at \(m=4,5\), let
\[
       L=(m-3)D,\quad b_j=\langle f^2,H_t^j f^2\rangle,\qquad
       p_0=s_2^2/s_4\in(0,1),\qquad a=e^{-t}.
\]
The reflection \(x\mapsto x+\pi\) flips \(f\) and preserves the diffusion. All words containing an odd number of copies of \(f\) vanish. For four copies, moving the two outer propagations onto the outer singletons reduces the tensor to \(a^{n_1+n_3}b_{n_2}\). Constants inside a word simply add adjacent waits. Thus through \(m=4,5\) the sequence \(b_0,\ldots,b_L\), the band action, second moment and the odd cancellations suffice for every argument and every allowed wait pattern.

**Theorem RW3.** There is a unique positive \(t_*\) satisfying
\[
        b_1/s_4=e^{-t_*}\quad\text{at }t=t_*,
                 \qquad 0<t_*<\log(1/p_0).
\]
For either protocol the following are equivalent.

* A finite reversible realization with just three distinct \(f\)-values exists.
* The observable inequality \(b_1/s_4\ge a\) holds.
* \(t\ge t_*\).

Throughout this range the exact minima are
\[
         \min N=\lfloor L/2\rfloor+3,\qquad
      \min|\{f(i)\}|=3 ,
\]
and a single model achieves both. Its transition has positive definite spectrum, positive holding probabilities, and a connected support graph of bounded degree independent of the horizon \(D\). For \(t>t_*\) one can instead achieve both minima with every matrix entry strictly positive. At equality an opposite-sign entry must vanish in any three-value realization. For \(t<t_*\) the three-value ansatz fails for **all** \(D\ge1\), even with arbitrarily many hidden copies of each value.

**Proof of the threshold.** Let \(\nu_t\) be the spectral probability measure of \(H_t\) on \(f^2/\sqrt{s_4}\). It has mass \(p_0\) at 1, and infinitely many atoms in \((0,a)\), since \(f^2-s_2\perp B\) and its spectral support is infinite. On the generator side write the corresponding spectral probability as \(\nu\), independent of \(t\). Then
\[
             R(t)=e^t b_1/s_4=\int e^{(1-\lambda)t}\,d\nu(\lambda)
\]
is strictly convex, \(R(0)=1\), and \(R(\log(1/p_0))>1\) by the nonconstant part. Also
\[
  R'(0)=1-\frac{\langle f^2,Hf^2\rangle}{s_4}
       =1-\frac{4\int f^2|df|^2\,d\mu}{s_4}
       =1-4/3<0
\]
using \(Hf=f\) and integration by parts against \(f^3\). Smoothness justifies the finite moments of \(\nu\) used here. Strict convexity proves the assertion about the positive crossing.

**Necessity for three values.** Positive variance and \(s_4>s_2^2\) with zero third moment imply that the Gram matrix of \(1,f,f^2\) has rank three, so fewer values cannot work. Collapse any three-value realization to the three classes by averaging the stationary flow over those classes and dividing by the class masses. This gives a reversible stochastic \(3\times3\) matrix \(Q\) whose eigenfunction \(f\) still has eigenvalue \(a\). The orthogonal third direction \(f^2-s_2\) has eigenvalue
\[
           \eta=(b_1-s_2^2)/(s_4-s_2^2)\in(0,a)
\]
by the one-step pairing. No assertion that the collapsed process reproduces longer waits is needed. Write the extreme values as \(-u,v\), \(u,v>0\). The pointwise inequality \((u+f)(v-f)f^2\ge0\) and zero third moment give \(uv\ge s_4/s_2\). In the decomposition \(Q=\eta I+(1-\eta)\Pi_0+(a-\eta)\Pi_f\) the extreme-to-extreme entry therefore forces
\[
      1-\eta\ \ge\ (a-\eta)uv/s_2
                  \ \ge\ (a-\eta)/p_0 .
\]
Equivalently \(a\le p_0+(1-p_0)\eta=b_1/s_4\). At equality the extreme-to-extreme stationary flow is zero.

**Sufficiency and the exact size.** Put \(h=\lfloor L/2\rfloor+1\). Retain the atom \(p_0\) at 1 and replace the remaining spectral measure by \(h\) distinct positive nodes in \((0,a)\) with positive weights matching its moments through degree \(2h-1\ge L\). To justify this step directly, take its monic orthogonal polynomial of degree \(h\). It has \(h\) distinct roots in the interior of the convex hull of the support. Otherwise multiplying by the product of the linear factors at its interior sign changes would give a polynomial of degree below \(h\) against which its integral had constant nonzero sign, contradicting orthogonality. Division by the monic polynomial followed by interpolation of the remainder gives the rule through \(2h-1\), and applying the rule to the squared cardinal polynomials proves strict positivity of every weight. The new total measure \(\widehat\nu\) has \(h+1\) nodes, largest 1, and moments \(b_j/s_4\) through \(L\).

In its real polynomial basis orthonormalized from \(1,x,\ldots,x^h\) with positive leading coefficients, multiplication by the spectral variable is a symmetric tridiagonal matrix \(J\) with strictly positive subdiagonals and positive diagonal. Tridiagonality follows by orthogonality, positivity of subdiagonals by leading coefficients and positivity of diagonals by the positive support. Its spectrum is the node set. The normalized Perron vector \(z>0\) at 1 has \(z_0^2=p_0\), since the spectral measure at the first polynomial \(1\) is \(\widehat\nu\). In particular
\[
                  (J^j)_{00}=b_j/s_4\quad(0\le j\le L).
\]
The matrix \(Q=\operatorname{diag}(z)^{-1}J\operatorname{diag}(z)\) is stochastic and reversible with masses \(z_i^2\).

Split state 0 into two copies of masses \(p_0/2\). At other states the two incoming probabilities toward those copies are each half the former probability toward 0. Each copy has the former outgoing probabilities from 0 to every other state. Within the two copies use the block
\[
             \frac12\begin{pmatrix} Q_{00}+a&Q_{00}-a\\
                                     Q_{00}-a&Q_{00}+a\end{pmatrix}.
\]
It is nonnegative precisely under the required \(Q_{00}=b_1/s_4\ge a\). The even subspace carries \(Q\), and the odd difference vector has eigenvalue \(a\). The resulting matrix is reversible positive definite and its complete retained band is the constant and this single odd direction. Assign \(f\) the values \(\pm\sqrt{s_4/s_2}\) on the copies and zero elsewhere. It has exactly the required second and fourth moments. The squared observable is supported on the split class and its autocorrelations are \(s_4(Q^j)_{00}=b_j\) for the entire requested horizon. Swapping the two copies gives every odd cancellation. The number of sites is \(h+2\), attaining the rank bound in Section 2. Splitting the endpoint of a path adds only a bounded number of neighbors at each vertex.

For strict entrywise positivity at \(t>t_*\) it suffices to make \(J\) entrywise positive by orthogonal conjugations fixing the first coordinate. Begin with the last two indices, already a strictly positive principal block. Suppose a trailing block is positive and the preceding row couples to it by a nonzero nonnegative vector. Rotate only inside the trailing block by an arbitrarily small orthogonal matrix to make every coordinate of that row vector strictly positive. Such rotations exist by spherical transitivity near a nonzero vector. The strict entries of the block and the positivity of the Perron vector persist by taking the rotation small. Earlier rows had zero couplings to that trailing block by the initial tridiagonal structure and the prior trailing rotations. Repeat toward the first row. All rotations fix the first coordinate, so its spectral measure and the split-state formula are unchanged. Strict positivity of the final two-by-two block now follows from \(Q_{00}>a\). \(\square\)

The same proof applies to any centered first eigenfunction with symmetric word law, one-dimensional nonconstant retained eigenspace, and infinitely many spectral levels in its square. Rescale time by the first eigenvalue. The explicit warped example meets all of these hypotheses.

Below \(t_*\) the [general horizon theorem](atomic_rank_horizon.md) gives \(\min N=\lfloor L/2\rfloor+O_t(1)\) as \(D\) grows, with a uniform additive constant on every range bounded away from \(t=0\). A single countable model at each step realizes all four- and five-insertion waits despite the impossibility for finite models. Its number of distinct probe values is finite at each fixed step.
