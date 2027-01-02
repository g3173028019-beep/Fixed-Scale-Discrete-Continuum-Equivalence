# A two-variable obstruction at a single positive time

This note concerns the countable directed all-word problem. A separating
torus of dimension at least two forces infinitely many independent
directions of **new information at one observation** in every
countable realization. This holds with arbitrary stationary tails, even
without a jump bound. The conclusion is about a linear space of hidden
conditional expectations. It does not say the latest letter by itself
has infinite entropy.

## 1. The prediction spaces

Use one fixed positive time, bounded real marks including the blank,
and stationary all-word equality. Write \(K\) for the self-adjoint
continuum Markov step, \(\mu\) for its probability, \(P\) for the
directed countable step on \(H=L^2(\pi)\), and \(D_a\) for multiplication
by the matching hidden mark. Linear combinations of measured marks
are allowed. For probabilistic letters use their likelihood functions.
Delete zero-mass sites.

Take two bounded real marks \(z_1,z_2\) such that the pushforward
\(\nu=z_*\mu\) is nonatomic and no nonzero two-variable polynomial
vanishes \(\nu\)-almost surely. Assume all polynomials in these two
marks are finite linear combinations of propagated continuum columns
\[
      1,\qquad K M_{a_1} K M_{a_2}\cdots K M_{a_l}1 .
      \tag{P1}
\]
Other measured letters may occur in the lists. The assumption holds
on any flat torus for two independent cosine coordinates when both
quadratures of generating characters are available. Successive
character shifts reach each lattice character up to a nonzero scalar,
since each intervening heat multiplier is positive. The two phases
have joint Haar law on the two-torus, so the cosine law has a positive
density inside the square. On the round sphere of dimension at least
two, one can take two coordinate functions from the full first band.
Indeed multiplication by a coordinate and heat propagate the polynomial
span at degree \(l\) onto the span through degree \(l+1\), since heat
is invertible there by the finite harmonic decomposition. The coordinate
projection has an absolutely continuous law on the disk. Only the
positive-time lists (P1) are used.

Let \(V\) be the closed span of the columns for the past including
the current tick, and \(Y\) the closed span for the strict future,
\[
\begin{aligned}
 V&=\overline{\operatorname{span}}
   \{1,\ D_{a_1}P^*D_{a_2}P^*\cdots P^* D_{a_l}1\},\\
 Y&=\overline{\operatorname{span}}
   \{1,\ P D_{a_1}P D_{a_2}\cdots P D_{a_l}1\},\\
 V_0&=\overline{P^*V}\subset V,\qquad E=V\ominus V_0 .
\end{aligned}
\]
Here \(P^*\) is stationary reversal. The blank gives the inclusion,
and \(D_a V_0\subset V\). For likelihoods, these are spans of
conditional event probabilities at the present hidden site. In
particular \(V_0\) omits the current observation.

**Theorem P.** In the setting above, \(E\) is infinite dimensional.
The same holds after interchanging past and future and replacing
\(P\) by \(P^*\). More precisely, choose any one representation
(P1) for each monomial, use \(1\) for the constant, and evaluate these
same lists on the hidden side to give \(W(f)\) by linear extension.
Write \(D_i=D_{z_i}\).
The projections onto \(E\) of the following three families together
span an infinite-dimensional space,
\[
       W(f),\qquad D_1\Pi_{V_0}W(f),\qquad D_2\Pi_{V_0}W(f).
       \tag{P0}
\]

In particular the compressed operator \(\Pi_V P|_V\) has infinite
kernel, since its kernel is \(E\). No corresponding assertion about
the kernel of the full \(P\) is needed. The directions could have
nonlocal support. The first family alone can project to zero,
for instance when \(P=P^*\), since in that case \(Y=V_0\).

## 2. A polynomial lemma

Let \(R=\mathbb R[t_1,t_2]\) act on a real vector space by any commuting
operators. Suppose \(v:R\longrightarrow H\) is linear and the two maps
\[
        f\longmapsto v(t_i f)-t_i v(f)
        \tag{P2}
\]
have finite-dimensional images. Then for some \(0\ne g\in R\),
\(h\in H\), and a linear map \(B:R\to H\) of finite rank,
\[
                    v(g f)=f h+B(f)\qquad(f\in R).
                    \tag{P3}
\]
The conclusion uses no boundedness of \(v\) or closedness of any ranges.

First take \(H=R\) with the usual multiplication and put
\(w_p=v(t^p)\), \(p\in\mathbb N_0^2\). The coefficients of every
\(w_{p+e_i}-t_i w_p\) are supported in one square \([0,b]^2\),
by finite rank. For a fixed \(a\in\mathbb Z^2\), the coefficient of
\(t^{p+a}\) in \(w_p\), with \(p+a\ge0\) coordinatewise and outside
the square, is a constant \(c_a\) independent of \(p\). Indeed increasing
either coordinate of \(p\) preserves that coefficient by the recurrence,
and two admissible indices have a common larger one.
If \(a_i<0\), take \(p_i=-a_i\) and the other coordinate so large that
\(p+a\) lies outside the square. Apply the recurrence from \(p-e_i\).
The final exponent in coordinate \(i\) is zero, so \(c_a=0\).
For \(a\ge0\) outside the square take \(p=0\), which gives only
finitely many nonzero \(c_a\). Thus \(w_p-t^p\sum_{a\ge0}c_a t^a\)
is always supported in the square. This proves the free case with
\(g=1\), also for finite direct sums by taking coordinates. The
second variable allowed the other exponent to be arbitrarily large
while the selected one was zero.

In general the \(R\)-module \(M\) generated by \(v(1)\) and bases of
the images in (P2) contains \(v(R)\) by induction. Among these finitely
many generators choose a maximal \(R\)-linearly independent list
\(u_1,\ldots,u_s\). Each remaining generator admits a relation with
this list with a nonzero coefficient on that generator, by maximality
and independence. Multiplying these coefficients gives a nonzero
\(g\) with \(gM\subset\bigoplus_i R u_i\), including the case of the
empty independent list. The map \(g v\) into this free module still
has finite-dimensional defects. Apply the free case. Finally
\(v(g f)-g v(f)\) has finite-dimensional range by expanding the fixed
polynomial \(g\) and telescoping (P2). This proves (P3).

## 3. Proof of Theorem P

Use real Hilbert spaces and put \(D_i=D_{z_i}\). Extend the chosen
monomial lists linearly, writing \(W(f)\in Y\) for their hidden columns.
Write \(v(f)=\Pi_V W(f)\), \(u(f)=\Pi_{V_0}W(f)\), and
\(e(f)=v(f)-u(f)\). Suppose the three projected families in (P0)
have finite-dimensional joint span.

For any past list \(b\) including the current observation, denote its
continuum column by \(b_c\) and its hidden one by \(b_h\). All-word
equality gives
\[
       \langle b_h,v(f)\rangle=\int b_c f(z)\,d\mu .
       \tag{P4}
\]
Both sides of
\[
 \langle b_h,P D_i W(f)\rangle=
 \langle b_h,P W(t_i f)\rangle
\]
are evaluations with continuum future \(K(z_i f(z))\). Every gap
between observations is positive. Hence \(W(t_i f)-D_i W(f)\)
is perpendicular to \(V_0\), and since \(D_i V_0\subset V\),
\[
          u(t_i f)=\Pi_{V_0} D_i v(f).
\]
Also \(D_i u(f)\in V\). Thus
\[
 v(t_i f)-D_i v(f)=
 e(t_i f)-(I-\Pi_{V_0})D_i u(f)
              -(I-\Pi_{V_0})D_i e(f)
 \tag{P5}
\]
has finite rank. Indeed the middle term belongs to the projection of
the corresponding marked family onto \(E\), and the other two terms
have finite rank by the first family.

Use the polynomial lemma for \(t_i=D_i\). Choose a nonzero real
polynomial \(q\) and a past list with \(b_c=q(z)\) such that
\(b_h\perp\operatorname{ran} B\). For this, use the past versions of
(P1) for more independent monomials than \(\operatorname{rank} B\),
and take a nontrivial linear combination killing the finitely many
pairings. Self-adjointness of the continuum step guarantees the same
monomials in reverse time. Then (P3) and (P4) give for every polynomial
\(f\)
\[
       \int q(t)g(t) f(t)\,d\nu(t)
       =\sum_x \pi_x b_h(x) h(x)\, f(D_1(x),D_2(x)).
       \tag{P6}
\]
The right side is a finite signed atomic measure by Cauchy–Schwarz.
The left side is a nonzero nonatomic signed measure, since \(qg\ne0\)
as a polynomial. Both are supported on a common compact square by
boundedness of the marks. Polynomial density contradicts (P6). This
proves Theorem P, also for the reversed model by reversing all words.

The argument fails in one indeterminate already at the polynomial
lemma. For an example violating (P3), take a nonrational formal series
\(\sum_{l\ge0} a_l s^l\) and set \(v(t^k)=\sum_{l=0}^k a_l t^{k-l}\).
The defect is always constant, while (P3) would force
\(g(1/s)\sum_{l\ge0}a_l s^l=h(1/s)\) by comparing arbitrarily high
degrees for \(f=t^k\).

## 4. Quantitative growth for finite hidden readouts

Suppose there are \(d\) marks satisfying the analogous polynomial
independence and accessibility hypotheses, and the hidden joint
mark vector takes at most \(b\) different values. Denote by \(r_m\)
the dimension spanned by the projections in (P0), now using all
\(d\) marked families and polynomials through total degree \(m\).
Then
\[
          \binom{m+d}{d}\le b\,[1+(d+1)r_m].
          \tag{P6a}
\]
Indeed, (P4) paired with past polynomial lists makes \(v\) injective.
By (P5) every defect through input degree \(m-1\) belongs to the
sum of the indicated \(r_m\)-space and its images under
\((I-\Pi_{V_0})D_i\). Together with \(1\) these vectors generate all
\(v(f)\) through degree \(m\) by multiplication by the \(D_i\)'s.
The algebra of those diagonal multipliers has dimension at most \(b\),
giving (P6a). This elementary bound also holds for \(d=1\).

For a finite likelihood alphabet of size \(b\), any given model can
be split into sites \((x,a)\) by attaching the emitted letter and using
transition probabilities \(P(x,y)p_y(a')\) to \((y,a')\). The
stationary masses are \(\pi_x p_x(a)\). Linear combinations of the
letters have at most \(b\) joint values, so (P6a) applies to the split
model. A finite number of copies preserves bounded-jump placement
dimension by a fixed enlargement of the spacing cells. The estimate
on the split model does not measure the unsplit model's defect.

## 5. A directed line obstruction from the location of the defect

Suppose that \(\nu\) has a strictly positive density on a box, allowing
restriction to its absolutely continuous part. For a separated
bounded-jump line placement the following two inclusions cannot both
hold,
\[
                E\subset\ker P,\qquad
                W(f)\perp E\quad(f\in R).
                \tag{P7}
\]
The first inclusion says that the new directions detected in Theorem P
die immediately under \(P\), instead of merely disappearing after
projection back onto \(V\). The second says that the selected strict
future words do not see them. For example, a sufficient pair of
conditions for (P7) is \(PV\subset V\) and
\(\ker P\subset\ker P^*\), since \(W(f)\) lies in the range of \(P\).
This criterion does not use spectral continuation or mass concentration.

In fact set \(S=I-\Pi_{\ker P}\). Then \(V_0\subset S H\). By (P7),
\(u(f)=v(f)\), while \(D_i u(f)\in V=V_0\oplus E\). Consequently
\[
                   S D_i S\,u(f)=u(t_i f).
\]
Since \(S D_i S\) is self-adjoint and \(u(1)=1\), (P4) now gives
\(\langle u(f),u(h)\rangle=\int f h\,d\nu\). Thus the isometric
extension of \(u\) realizes multiplication by both coordinates on
a reducing subspace of \(S D_i S\).

Here are the cut and trace details, adapted from the
[positive-power argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/directed.md).
Let \(F_R\) project onto the sites in \([-R,R]\). By finite bandwidth
\([P,F_R]\) has bounded rank independent of \(R\). Since
\[
              P S F_R(I-S)=[P,F_R](I-S)
\]
and \(P\) is injective on \(S H\), the same holds for
\(S F_R(I-S)\), hence for \([S,F_R]\) by adjunction. Therefore
\([S D_i S,F_R]\) has uniformly bounded trace norm. Restrict the
reducing multiplication operators to the indicated box \(\Omega\)
with Lebesgue measure by removing the singular part and using the
square root of the density. The corresponding compressions \(G_R\)
of \(F_R\) are finite rank, converge strongly to the identity and
have uniformly bounded trace norms of \([G_R,M_{t_i}]\).
The operators \(B_i\) with kernels
\((x_i-y_i)/|x-y|^2\) on this bounded box are compact, by removing
the diagonal strip of radius \(\eta\) at operator cost \(O(\eta)\)
using the row and column integral bounds. Yet
\[
      \sum_i [M_{t_i}, B_i]=1\otimes 1.
\]
The trace against \(G_R\) tends on the right to \(|\Omega|>0\), while
each term on the left is
\(\operatorname{tr}([G_R,M_{t_i}]B_i)\to0\) by finite-rank approximation
of \(B_i\) and strong convergence. This proves the line claim.

In particular any hypothetical directed line model must have, in
**each** time orientation, either a defect that survives the actual
step or a defect that pairs nontrivially with the selected future
words. If the first fails, the second entails
\(\ker P\not\subset\ker P^*\).

## 6. Why multiplicative interpolation cannot supply the missing tails

The [single-time selectors](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md)
on a separating torus give another restriction. Suppose \(n<d\), and
choose a fixed selector family \(T_i,W_j\) with
\(T_i W_j1=\delta_{ij}1\) on the continuum. Write \(D\) for the number
of indices and \(V_*\) for the largest number of sites reachable
through the first list from any starting site. We may take \(D>V_*\)
by the polynomial growth surplus. Use a common initial blank if
needed, counted in \(V_*\), so that every expression starts in the
strict future.

At a hidden site \(x\) write \(H_{ij}(x)=(T_i W_j1)(x)\), evaluating
each list in the same forward direction. The matrix has rank at most
\(V_*\), by factoring at its joining site. Each entry of
\(Z=H-I\) is orthogonal to \(V\) by the continuum selector identity,
and in particular has zero stationary mean. Choose a principal
submatrix \(J\) of size \(V_*+1\). Pointwise on the entire hidden set,
\[
             0=\det(I+Z_{J,J})
               =1+\sum_{\varnothing\ne L\subset J}\det Z_{L,L}.
\]
Thus the ideal generated by these null entries in the unital
commutative algebra of their pointwise products already contains \(1\),
with a certificate of degree at most \(V_*+1\). In particular no
unital multiplicative evaluation on that algebra can send the hidden
columns to their continuum constants. For a probabilistic readout,
even conditional on any positive-probability observed past, some
product of two through \(V_*+1\) entries has conditional expectation
of absolute value at least
\(\big(\sum_{j=2}^{|J|}\binom{|J|}{j}j!\big)^{-1}\) by expansion and
the vanishing linear terms. This rules out analytic interpolation
schemes where the null identities persist under all pointwise
products, including signed schemes of that form.

Neither the dimension of \(E\) nor its position relative to the
actual kernel presently follows from a line placement alone. These
obstructions leave the general heavy-tailed directed problem open.
