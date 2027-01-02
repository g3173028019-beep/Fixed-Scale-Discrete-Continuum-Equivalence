# Fixed horizons can force the full additive cost

For a compact system write \(Q_H(a)\), \(Q_-(a)\), \(Q_+(a)\) for
\(a\) times the infimum at Lipschitz cap \(e^a\) of Hausdorff, lower
box, and upper box dimension respectively. Box dimension uses the
minimum number \(N_\rho(r)\) of sets of diameter \(\le r\) covering
the space, with the usual liminf or limsup. All compatible metrics
are allowed and \(a>0\).

**Theorem B.** For every \(h>0\) and integer \(D\ge1\) there is a
homeomorphism with entropy \(h\), meeting number \(D_*=D\), and
\[
 Q_H(a)=\max(h,Da),\qquad Q_-(a)=Q_+(a)=h+Da.                     \tag{B1}
\]
One initial metric gives discounted metrics attaining all three
optima simultaneously at every \(a>0\). The gap for lower box is
as large as permitted by
the elementary lower bound and the [January upper
bound](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-light.md). In particular
the optimal lower box dimension can be twice the optimal Hausdorff
dimension.

There are also homeomorphisms for which \(Q_-\) is nonconvex,
or has a noninteger affine slope on an interval. The constructions
keep the complete robust entropy spectrum from [Theorem C](caps.md)
fixed while the box profiles change.

## 1. Symbolic spaces and the transient cubes

Fix an integer \(m\) with \(L=\log m\ge h\) and
\(\alpha=h/L\). Use the alphabet \(0,\ldots,m-1\). To obtain a
two-sided subshift \(Y\) of entropy exactly \(h\), take the
sequence
\[
 b_j=\lfloor(j+1)\alpha\rfloor-\lfloor j\alpha\rfloor,\qquad
 j\in\mathbb Z .
\]
Allow an arbitrary symbol where \(b_j=1\), and only zero elsewhere.
Take the union over all integer translates of this prescription and
then the closure, and let \(S\) be the left shift on it. The number
of words of length \(n\) is between \(m^{\lfloor n\alpha\rfloor}\)
and \((2n+4)m^{n\alpha+1}\). Indeed each mask interval has
\(n\alpha+O(1)\) ones, and depends on a starting phase modulo one
through the \(n+1\) floors of that phase plus \(j\alpha\). Their
breakpoints give at most \(2n+4\) mask words including endpoints.
Closure adds no finite words. Counting cylinders gives entropy
\(h\), since an arbitrary fixed extra window at both ends changes
the length by only a constant.

Choose subsets \(P_i\subset\{j\ge0:b_j=1\}\), \(1\le i\le D\), and
write \(A_i(n)=|P_i\cap[0,n)|\). Let \(E_i\subset Y\) consist of
the zero sequence and all sequences supported on
\[
                   P_i\cap[\lfloor\sqrt l\rfloor,l)
                        \quad\text{for some integer }l\ge1.
\]
This is countable and compact. The only possible accumulation
point of sequences from unbounded \(l\) is the zero sequence.
The number of length-\(n\) words beginning at index zero is between
\(m^{A_i(n)-\sqrt n}\) and \(m^{A_i(n)}\), by taking \(l=n\) for
the lower bound. These words give large fixed-horizon complexity
even though \(h_B(E_i)=0\).

Take one topological space \(W\) made of a point \(o\) and disjoint
copies of \([0,1]^i\) labelled \((i,j)\), \(1\le i\le D,\ j\in\mathbb Z\).
Each copy is open and closed and neighborhoods of \(o\) include all
but finitely many copies. This is the one-point compactification of
their disjoint union. Let \(R\) fix \(o\) and send
\((i,j,u)\) to \((i,j+1,u)\). In \(Y\times W\) take
\[
 X=(Y\times\{o\})\ \cup\
   \bigcup_{i,j}\{(S^j e,(i,j,u)):e\in E_i,\ u\in[0,1]^i\},
 \qquad T=(S\times R)|_X .                                         \tag{B2}
\]
The space is closed by compactness of each \(E_i\) and inclusion
of the whole base. The product homeomorphism preserves it in both
directions. Each individual cube over a fixed \(e,i,j\) has zero
Bowen entropy. At any fixed tolerance its iterates eventually have
diameter below that tolerance uniformly for all subsequent times.
This follows in the product topology since the tags approach \(o\)
and the base point at each time is the same throughout that cube.
The finite initial segment only requires a fixed finite cover.
There are countably many such cubes, so the complement of the base
has zero Bowen entropy and the whole entropy is \(h\).

## 2. Exact costs for arbitrary position sets

Define
\[
 B_n(a)=\max\left\{h,\ \max_{1\le i\le D}
                     \left(ia+\frac{L A_i(n)}{n}\right)\right\}.
\]
For every choice of the sets \(P_i\), the exact optima on (B2) are
\[
 \boxed{\quad Q_H(a)=\max(h,Da),\quad
        Q_-(a)=\liminf_n B_n(a),\quad Q_+(a)=\limsup_n B_n(a).\quad}
 \tag{B3}
\]

**Metric-independent bounds.** Let \(\rho\) be any compatible
metric with \(\operatorname{Lip}_\rho T\le e^a\). The disjoint
compact cylinders on \(X\) determined by distinct symbols of the
base point at index zero have positive pairwise separation. Choose
\(\delta>0\) smaller than the minimum over the nonempty pairs.
Then a set of \(\rho\)-diameter \(r_n=\delta e^{-an}\) can meet
only one initial length-\(n\) word, since after \(t<n\) steps its
diameter is below \(\delta\).

In each tag \((i,0)\) there are at least \(m^{A_i(n)-\sqrt n}\)
words. Choose one cube per word. Each costs at least
\((c_i/r_n)^i\) sets in a cover, with \(c_i>0\) independent of
the cube and of \(n\). Indeed the unions of corresponding opposite
faces over all \(e\in E_i\) are disjoint compact pairs. Let
\(c_i\) be their minimum separation. Clipped distances to the negative
faces yield a 1-Lipschitz surjection of each cube to \([0,c_i]^i\)
with its maximum metric, by the multidimensional intermediate value
theorem. Volume gives the bound. Since no cover member can be used
for distinct words, and the base contributes \(e^{hn-O(1)}\)
different words on its own,
\[
                n^{-1}\log N_\rho(r_n)\ge B_n(a)-o(1).            \tag{B4}
\]
Geometric radii with constant ratio capture both box dimensions by
monotonicity between consecutive radii. The same face argument on
a single \(D\)-cube gives Hausdorff dimension at least \(D\).
The entropy bound gives at least \(h/a\).

**One metric realizing all three optima at the cap.** On \(Y\) put
\[
 d_Y(y,y')=\sup_{j\in\mathbb Z} w_j\,1_{y_j\ne y'_j},\qquad
 w_j=
 \begin{cases}
 e^{-aj},&j\ge0,\\
 e^{-j^2},&j<0.
 \end{cases}
\]
On the tag \((i,j)\) use the maximum metric on the cube multiplied by
\[
 t_j=\begin{cases}e^{aj},&j\le0,\\ e^{-j^2},&j>0.\end{cases}
\]
Give points of different tags distance \(\max(t_j,t_{j'})\) and
give tag \(j\) distance \(t_j\) from \(o\). This defines a compatible
metric on \(W\) since within-tag diameters are at most \(t_j\).
Take the maximum product metric restricted to \(X\). The shift
ratios \(w_{j-1}/w_j\) and \(t_{j+1}/t_j\) are at most \(e^a\), so
this is admissible. The rapid decay on positive tags is useful.
It prevents late shifts of a sparse set from filling out an entire
new word at the resolution being tested.

At radius \(r=e^{-an}\) the base is covered by specifying all
coordinates in \([-\lceil\sqrt{an}\rceil,n)\), at a cost
\(e^{hn+o(n)}\). Thus the base has Hausdorff dimension at most
\(h/a\). Each remaining cube has dimension \(i\) in the chosen
metric. Countable stability gives the Hausdorff upper bound in
(B3).

Tags with \(t_j\le r\) can all be covered together with the base
by those same cylinders. The remaining tags have
\(-n<j<1+\sqrt{an}\), so number only \(O_a(Dn)\). On such a tag
the listed base coordinates are formed from positions of \(e\in E_i\)
in the translated interval
\([j-\lceil\sqrt{an}\rceil,n+j)\). Negative positions are zero and
at most \(O_a(\sqrt n)\) extra nonnegative positions beyond \(n-1\)
are needed. Hence the number of base words on this tag is at most
\(m^{A_i(n)+O_a(\sqrt n)}\). Each corresponding cube coordinate
costs at most \((2/r)^i\) sets of diameter at most \(r\). Combining
all tags yields
\[
      n^{-1}\log N_\rho(e^{-an})\le B_n(a)+o(1)
\]
for this product metric. This and (B4) prove (B3).

Even the initial metric for the discount can be fixed once.
Give both base coordinates and tags weights \(e^{-j^2}\) for
all integer indices \(j\), keeping the same maximum formulas.
Discounting by \(e^{-ak}\) over \(k\ge0\) replaces the base
weight at \(j\) by \(\sup_{k\ge0}e^{-ak-(j-k)^2}\). This equals
\(e^{-j^2}\) for \(j<0\), and lies between \(e^{-aj}\) and
\(e^{a^2/4}e^{-aj}\) for \(j\ge0\), by choosing \(k=j\) and
completing the square respectively. Tag weights have \(j+k\)
in place of \(j-k\), giving the reflected estimate. The supremum
commutes with all maximum formulas, so at each cap the discounted
metric is bi-Lipschitz equivalent to the one used above.

For completeness the robust entropy sequence is exactly
\((h,0,\ldots,0)\) through index \(D\), then \(-\infty\).
Since \(T\) is invertible all time slots may be tested at time zero.
Perturb any positive number of functions on the zero-dimensional
base to avoid a common zero there using clopen approximation and
extend the changes by Tietze. The remainder has Bowen entropy zero.
The face test on a single cube forces meetings through size \(D\).
Beyond that size, avoiding a common zero on any fixed cube is open
dense by piecewise affine approximation and a generic translation,
extending the changes by Tietze. Intersect these conditions over
the countably many cubes and the base.

Taking \(P_D\) to be every allowed nonnegative position gives (B1).
Taking every \(P_i\) empty makes all three optima coincide at
\(\max(h,Da)\) with exactly the same robust entropy sequence.

## 3. A realization theorem for variable fixed-horizon behavior

In fact **any** nonempty compact set \(K\subset[0,h]^D\) gives
realizable profiles
\[
 \begin{split}
 F_v(a)&=\max\{h,a+v_1,\ldots,Da+v_D\},\\
 Q_H(a)&=\max(h,Da),\qquad
 Q_-(a)=\min_{v\in K} F_v(a),\qquad
 Q_+(a)=\max_{v\in K} F_v(a).
 \end{split}                                                       \tag{B5}
\]
First suppose \(K\) is connected. Choose a sequence \(v^{(j)}\)
in \(K\) with cluster set all of \(K\) and successive distances
tending to zero. Indeed one can visit a finite \(1/l\)-net at
stage \(l\) using successive \(1/l\)-chains in \(K\), starting from
the preceding endpoint. The chain equivalence classes are relatively
open and hence there is only one.

Choose block endpoints \(0=N_0<N_1<\cdots\) with
\(N_{j-1}/N_j\to0\). Within \([N_{j-1},N_j)\) enumerate the allowed
mask positions in order. Select for \(P_i\) the positions where
the integer part of the running allowed count times \(v_i^{(j)}/h\)
increases, restarting the count in each block. For any partial block
of length \(l\) the mask has \(\alpha l+O(1)\) allowed positions, so
the contribution to \(L A_i\) is \(v_i^{(j)}l+O(L)\) uniformly.
Consequently the vector \(x(n)=(LA_i(n)/n)_i\) at \(N_j\) differs
from \(v^{(j)}\) by \(o(1)\). Inside block \(j\) it lies within
\(O(L/n)\) of the convex combination of \(x(N_{j-1})\) and \(v^{(j)}\)
with weights \(N_{j-1}/n\) and \(1-N_{j-1}/n\). The endpoints of
these segments approach each other. Thus the cluster set of \(x(n)\)
is exactly \(K\), and (B3) gives (B5).

For arbitrary compact \(K\), form \(v^*\) by taking the maximum of
each coordinate separately. Add the segments from every \(v\in K\)
to \(v^*\). This is compact and connected. Along each added segment
\(F\) is nondecreasing and \(F_{v^*}=\max_{v\in K}F_v\) pointwise.
The minimum and maximum in (B5) are therefore unchanged.

**Fractional slope.** With \(D=2\) take
\(K=\{(x,h-x):0\le x\le h\}\). Balancing the two nonconstant terms
until the endpoint is reached gives
\[
      Q_-(a)=\max\{h,(h+3a)/2,2a\},\qquad Q_+(a)=h+2a .
\]
In particular the lower box profile has slope \(3/2\) on
\((h/3,h)\).

**Failure of convexity.** With \(D=2\) take the two points
\((h,0),(0,h/2)\). Then
\[
 \begin{split}
 Q_-(a)&=\min\{\max(h+a,2a),\max(h,2a+h/2)\}\\
 &=\begin{cases}
 h,&0<a\le h/4,\\
 2a+h/2,&h/4\le a\le h/2,\\
 a+h,&h/2\le a\le h,\\
 2a,&a\ge h.
 \end{cases}
 \end{split}
\]
The slope drops from two to one at \(h/2\). Both examples have
\(Q_H(a)=\max(h,2a)\). The lower box requirement synchronizes
the horizon over all tags. Exchanging the maximum over tags with
the lower limit would lose that constraint.

## 4. Keeping arbitrary Hausdorff intercepts

Let \(h=h_0\ge h_1\ge\cdots\ge h_D\ge0\) be prescribed. Take the
finite disjoint union of (B2) with systems \(Y_i\times[0,1]^i\)
carrying the product of a two-sided shift of entropy \(h_i\) and
the identity, for \(1\le i\le D\). Use §1 with entropy \(h_i\)
or a singleton when \(h_i=0\). All components are homeomorphisms.

The robust spectrum is \(H_i=h_i\). Invertibility reduces the tests
to time zero. On components of cube dimension \(<k\) in the added
products, approximate on a clopen partition of the base by piecewise
affine maps of the cube and translate off zero in \(\mathbb R^k\).
The remaining products have entropy at most \(h_k\). Component
\(k\) forces entropy \(h_k\) by the centered cube coordinates, since
every small perturbation still has a zero above each base point.
Arbitrary variable-length covers of those zeros project to covers
of the entire base of small orbit diameter at the same lengths.
Use the earlier zero-entropy perturbation on (B2) independently.

Each added product has all three optimal costs equal to
\(h_i+ia\). For the lower bound use (C2) on that product alone,
and for the upper bound take the maximum of the §2 shift metric
and the ordinary cube metric. Its fixed-scale counts have the
claimed upper exponent at every sufficiently fine scale. Normalize
the finitely many chosen metrics to diameter at most one and put
distance one between distinct components. Restriction gives the
matching lower bounds for arbitrary admissible metrics. Thus with
\(G(a)=\max_{0\le i\le D}(h_i+ia)\) we obtain
\[
 Q_H(a)=G(a),\qquad
 Q_-(a)=\max\{G(a),\min_{v\in K}F_v(a)\},\qquad
 Q_+(a)=\max\{G(a),\max_{v\in K}F_v(a)\}.
\]
For the lower box upper bound one takes the good subsequence of
(B2), using the all-scale estimates for the additional products.
Thus any prescribed finite robust spectrum can coexist with an
independently raised box profile \(\max_i(g_i+ia)\) for
\(g_0=h_0\) and \(h_i\le g_i\le h_0\), by taking a singleton \(K\).
The realization theorem does not assert that all possible box
profiles are of this form.
