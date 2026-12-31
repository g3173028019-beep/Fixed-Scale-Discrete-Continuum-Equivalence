# Entropy with exactly 42 joint observations

Use the square four-torus, its full first band and a step with
\(\rho=e^{-t}\). Count distinct joint marks of the eight real
orthonormal modes. Write \(h\) for their stationary entropy rate and
\(h_{42}(t)\) for its infimum at exactly 42 marks.

**Result.** At any prescribed positive spacing,
\[
  \frac{7+\sqrt{449}}8=3.5237025\ldots
  <\liminf_{t\to\infty}\frac{h_{42}(t)}{t\rho}
  \ \le\ \limsup_{t\to\infty}\frac{h_{42}(t)}{t\rho}
  \ \le\ 4 .
\]
The lower bound allows arbitrary reversible steps with the complete
upper cutoff and any placement dimension. The upper bound already
holds for positive semidefinite steps in five coordinates. In
particular the smallest alphabet forces a strictly higher cost than
even the unrestricted-alphabet positive semidefinite optimum
\(8/(\sqrt{11}-1)\). The exact coefficient in this interval remains open.

## 1. The observed one-step compression

Let \(G\) be the mark vector. By [quadratic saturation](alphabet-lower-review.md),
every function of \(G\) is a quadratic evaluation. On that finite
space let \(J\) be the restriction of the adjoint of the Gram
isometry. The one-step mark compression \(Q\) satisfies
\[
     Q=J^*K_tJ=\Pi_1+\rho\Pi_G+H,\qquad 0\preceq H\preceq\rho^2 I.
\]
Here \(\Pi_G\) projects onto the eight coordinates. Indeed
\(Pb(G)=UK_tJb\) for every mark function by the propagated quadratic
rule. The low projections follow from \(U1=1,\ Uf_i=G_i\), and
on their orthogonal complement \(J\) is a contraction into energies
at least two. This only concerns a stationary one-step pair. Hidden
negative spectrum is allowed and the record need not be Markov.

Consider a sequence with \(h=O(t\rho)\). For a mark event of mass
\(q\) and centered indicator \(v\), the spectral upper cutoff gives
\[
    q(1-q)\le\langle v,(I+P)v\rangle
       \le \frac{\langle v,(I-P^2)v\rangle}{1-\rho}
       \le \frac{h}{2(1-\rho)} .
\]
The first inequality uses \(Q\succeq0\), and the last conditions
on the preceding site as in [the alternating-mode proof](alternation.md).
Thus the largest atom, of mass at least \(1/42\), has mass \(1-p\)
with \(p=O(t\rho)\). For the complementary event \(S\) write
\(q_S=P\mathbf1_S\). Spectral calculus on \([-1,\rho]\) and at
the constant eigenvalue gives
\[
 P^2\preceq\rho I-(1-\rho)P+2(1-\rho)\Pi_1,\qquad
 \mathbb E q_S^2\le(\rho+2p)p .
\]
The latter inequality uses entrywise positivity. Apply Jensen to
\(-\log q_S\) under the density \(q_S/p\) to get
\[
           h\ge p\log(1/(\rho+2p)).
\]
It follows first that \(p=O(\rho)\), then that
\(h/(t\rho)\ge p/\rho-o(1)\).

## 2. A finite angular obstruction

Index the 41 remaining marks by \(i\), of masses \(\pi_i\), and set
\[
  w_i=\pi_i/\rho,\quad C=\sum_i w_i,\quad x_i=\sqrt\rho\,G_i^{\rm mark},
  \quad t_i=|x_i|^2,\quad s_{ij}=x_i\cdot x_j .
\]
Here \(G_i^{\rm mark}\) denotes a full vector value. The common mark
has norm \(O(\sqrt p)\) by centering. Covariance and the vanishing
cubic tensor give
\[
       \sum_i w_i x_i x_i^{\mathsf T}=I_8+o(1),\qquad
       \sum_i w_i x_i^{\otimes3}=o(1).
\]

We need a bound that permits arbitrarily small nonzero atom masses.
From \(P|G|^2=8\) and \(PG=\rho G\) we have
\(|G|\le\sqrt8/\rho\). Moreover
\[
   64\ge \mathbb E[|G||G'|\,G\cdot G']
      \ge \rho\|\mathbb E[|G|GG^{\mathsf T}]\|_F^2
      \ge \tfrac{\rho}{8}(\mathbb E |G|^3)^2 .
\]
The prime denotes the next mark. The first inequality uses
\(\mathbb E|G|^2 |G'|^2=64\), and the second uses \(Q\succeq\rho\Pi_G\)
on each component of \(|G|G\). Thus
\(\sum_i w_i t_i^2\le\rho\mathbb E |G|^4=O(\rho^{-1/2})\).
Also \(C\) stays bounded away from zero by Hölder applied to the
second moment on \(S\).

In normalized indicator coordinates of \(Q\), nonnegativity and the
bound on \(H\) yield
\[
       1+s_{ij}\ge-\rho/\sqrt{w_iw_j}.
\]
For fixed \(0<r<2\) put \(D_r(s)=(1+s)(s-r)^2\). The total negative
part of \(\sum_{ij} w_i w_j D_r(s_{ij})\) is bounded above by
\[
  2\rho\left[\left(\sum_i\sqrt{w_i}\,t_i\right)^2+
                 r^2\left(\sum_i\sqrt{w_i}\right)^2\right]
       =O(\sqrt\rho).
\]
This uses the fixed number of labels. Expanding the polynomial, the
cubic sum is the squared norm of the third tensor, the quadratic sum
tends to eight, and the linear coefficient \(r^2-2r\) is negative.
Keeping the diagonal therefore gives
\[
   8(1-2r)+r^2 C^2+o(1)
      \ \ge\ \sum_i w_i^2 (1+t_i)(t_i-r)^2
      \ \ge\ \frac{C^2}{41}(1+8/C)(8/C-r)^2+o(1) .               \tag{1}
\]
For the last inequality assume \(8/C>r\) with a fixed margin, as
suffices below. Apply Cauchy to the 41 terms \(w_i f(t_i)\) with
\(f(y)=\sqrt{1+y}(y-r)\), then Jensen with weights \(w_i/C\).
Indeed \(f''(y)=(3y+4+r)/(4(1+y)^{3/2})>0\).

Set \(C_0=(7+\sqrt{449})/8\) and \(r=(249-7\sqrt{449})/200\).
The difference of the two outer expressions in (1) without their
errors is strictly increasing for \(C>0\) and vanishes at \(C_0\),
by expansion. This excludes every smaller limit.

Equality at \(C_0\) is also impossible. The Jensen gap tends to zero,
so each limiting positive-weight node has \(t_i\to8/C_0\), and
zero-weight nodes contribute \(w_i f(t_i)\to0\). To see the latter
claim subtract the tangent at \(8/C_0\) from \(f\). The weighted
nonnegative remainders all tend to zero and the remainder grows
superlinearly. Equality in Cauchy requires all 41 products
\(w_i f(t_i)\) to have the same positive limit. Thus all limiting
weights equal \(C_0/41\), and a subsequence of all vectors converges.
The discarded linear term implies their sum is zero. Each off-diagonal
inner product is either \(-1\) or \(r\) by equality in the polynomial
bound. Taking the inner product of the vector sum with any one vector
would give exactly
\[
       \frac{8/C_0+40r}{1+r}=20-\frac{108\sqrt{449}}{449}
\]
neighbors at dot product \(-1\), which is not an integer. This
excludes any sequence with cost tending to \(C_0\).

## 3. A 36-node seed for the upper bound

We construct positive 41-node torus cubatures exact through degree
three and unisolvent through degree two, with every pair of real
coordinate vectors \(F\) having dot product at least \(-4-o(1)\).
Use angles \((x,y,z,w)\) and the 36 equal-weight nodes
\[
      \theta_{ab}=\frac{\pi}{3}(b,a,a+3b,b+3a),
                   \qquad 0\le a,b<6 .
\]
The dot product relative to the origin is
\[
   2[(1+(-1)^a)\cos(\pi b/3)+(1+(-1)^b)\cos(\pi a/3)]\ge-4.
\]
The same bound holds between any pair by translation.

Here are the finite rank checks used below. A frequency
\(n=(n_1,n_2,n_3,n_4)\) restricts to the residue
\((n_2+n_3+3n_4,n_1+3n_3+n_4)\bmod6\).
Only zero maps to zero through degree three, so this is already a
cubature. For each residue collect the frequencies of \(\ell^1\)
norm at most three. The moment differential in weights and positions
has block rows \((1,n)\), by the finite Fourier transform as in
[the original construction](torus42.md). The table gives the counts.

| Block size | Row rank | Number of blocks |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 2 | 8 |
| 3 | 3 | 8 |
| 4 | 4 | 12 |
| 5 | 5 | 4 |
| 6 | 4 | 2 |
| 8 | 5 | 1 |

For reproduction, the following loop also checks the degree-two count.

~~~python
from collections import Counter, defaultdict
from itertools import product
from sympy import Matrix
for degree in (2, 3):
    blocks = defaultdict(list)
    for n in product(range(-degree, degree+1), repeat=4):
        if sum(map(abs, n)) > degree:
            continue
        x, y, z, w = n
        blocks[(y+z+3*w) % 6, (x+3*z+w) % 6].append((1, *n))
    print(Counter((len(v), Matrix(v).rank()) for v in blocks.values()))
~~~

The real differential has rank 122 of 129, including normalization.
The seven missing functionals are the differences of cosines within
each of the following groups, taking differences against the first
member of each group.
\[
  (3x,x+2w,y-z),\qquad (3y,y+2z,x-w),\qquad
  (2x+w,2y+z,3z,3w).
\]
Indeed each such difference and its gradient vanish at the seed nodes,
and the seven are independent. Denote their vector by \(D(\theta)\).

Fix a small positive \(\varepsilon\). Add five nodes translated by
\(\varepsilon(1,2,3,4)\) from the seed indices
\[
          (0,0),\ (0,1),\ (1,0),\ (1,3),\ (2,0)
\]
with weights \(\eta c_j\), where \(c=(1/2,1,1,1,1/2)\).
At these nodes the weighted sum of \(D\) vanishes. The three groups
are multiplied by the three distinct nontrivial parity characters of
\((a,b)\), and all four parities have equal total weight. The
differential of this sum with respect to the five added positions is
onto \(\mathbb R^7\). Indeed the gradient rows within each group are
independent, since its listed linear forms are independent and their
sines at the translation are all nonzero. The distinct parity
characters then separate the three groups.

Vary the original weights and positions by \(\eta Y\), leaving the
five added angles as free variables near their translated values.
Divide all moment discrepancies by \(\eta\), extending smoothly at
zero. At zero the five added nodes solve the seven missing equations,
and some \(Y\) solves the other 122 by the differential rank.
The full differential in \(Y\) and the added positions is onto by
the preceding paragraph. The implicit function theorem gives exact
cubatures for all sufficiently small positive \(\eta\), with all
weights positive.

## 4. The final interpolation pivot

At the seed the degree-two columns occupy 35 residues, missing only
\((3,3)\). Their six real kernel functions can be written as two
triples
\[
      A=e^{2ix}-e^{2iw},\quad S=\sin(x-w),\qquad
      B=e^{2iy}-e^{2iz},\quad T=\sin(y-z),
\]
using real and imaginary parts of \(A,B\). Divide each of the four
functions by its value at the translation vector alone, denoting the
results by \(\widehat A,\widehat S,\widehat B,\widehat T\).
All divisors are nonzero. At the five new nodes for \(\eta=0\) the
normalized triples evaluate to
\[
   \big(\omega^b,(-1)^a,\omega^a,(-1)^b\big),\qquad
                                 \omega=e^{2\pi i/3}.
\]
Splitting the complex entries into real and imaginary parts gives
five independent rows with right null vector
\((1,\sqrt3,-3,2,-2\sqrt3,0)\). Let \(Q_*\) be that real combination
of the six columns. At zero the full 41-node evaluation has rank 40,
and its left null vector is supported on the 36 seed rows with
coefficients \((-1)^{a+b}/36\).

To evaluate the derivative on the two null vectors, put
\(h_x=2x+w,\ h_y=2y+z\). For \(Q=\widehat A\) or \(Q=\widehat S\),
\(e^{-ih_x} Q\) has degree at most three and no constant term,
using the complex column \(\widehat A\) before taking real and
imaginary parts. The analogous statement uses \(h_y\) with
\(\widehat B,\widehat T\). Differentiate exact cubature of these
products in \(\eta\). On the old nodes \(Q=0\) and
\(e^{-ih_x}=e^{-ih_y}=(-1)^{a+b}\), so the projected derivative
equals minus the weighted sum of the products at the five added
nodes, with weights \(c_j\). This calculation eliminates any
dependence on the choice of implicit solution.

For \(\widehat S,\widehat T\) these sums vanish by parity. For
\(\widehat A,\widehat B\) the sums are respectively
\[
       (1-\omega)e^{-6i\varepsilon},\qquad
       (\omega^2-1)e^{-7i\varepsilon}/2 .
\]
Consequently the derivative on \(Q_*\) is
\[
 -\Re\big[(1-i\sqrt3)(1-\omega)e^{-6i\varepsilon}
       +(1+i\sqrt3)(\omega^2-1)e^{-7i\varepsilon}\big]
       =2\sqrt3(\sin(6\varepsilon)+\sin(7\varepsilon))\ne0 .
\]
The simple missing pivot therefore lifts. For every sufficiently
small fixed \(\varepsilon>0\), small positive \(\eta\) gives the
required invertible degree-two evaluations. First choose the
translation small, then the perturbation small to keep all dot
products at least \(-4-\delta\), for any prescribed \(\delta>0\).

## 5. Transfer to the exact comparison

Use this fixed angular law in [the 42-value construction](torus42.md)
and the [positive semidefinite high channel](entropy-cost.md).
For the chosen time take radius \(R\) with
\(R^2=1/((4+2\delta)\rho)\). On shell pairs the constant plus low
term relative to the cell mean is at least
\[
             1-\frac{4+\delta}{4+2\delta}>0.
\]
The high correction is \(O(R\rho^{\gamma-1})=o(1)\) for fixed
\(\gamma>3/2\) below two, with the cubature and witness fixed.
The shell mass is \((4+2\delta)\rho\), so the single-mark entropy
gives the upper coefficient \(4+2\delta\). Sending \(\delta\) to zero
after the late-time bound gives the result.
