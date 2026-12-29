# Sixth order alone with two central delays

## 1. A protocol without nonresonance or lower-order tensors

A smooth closed connected source has positive heat step \(K\), real normalized nonconstant eigenprobe \(Kf=\eta f\) and \(f^2\) cyclic for the heat step. The competitor has a reversible stationary step \(P\), a bounded normalized real probe \(Pg=\eta g\), and a simple stationary line. Assume \(P\ge0\) as a quadratic form. A complete two-dimensional cutoff with positive multipliers and a positive semidefinite step suffices. No assumption on the rest of the spectrum is made. We first state the result for this case and then give the signed version.

**Theorem SO.** Choose any two positive integers \(l,h\) and any unbounded set \(A\) of positive integers. For each \(a,c\in A\) and \(b\in\{2l,2l+h\}\) compare only the scalar sixth-order word with gaps
\[
                             (1,a,b,c,1).                         \tag{SO1}
\]
These comparisons are equivalent to equality of **every** strictly positive-gap scalar word after possibly changing the sign of \(g\). If \(P\) can have signed spectrum, require \(A\) to contain an unbounded even subsequence and at least one odd index, and choose \(h\) odd. The same conclusion holds. No fourth or fifth words or prescribed average are needed. The normalization and eigenaction are part of the band. No distinct-sum hypothesis is required.

Both central delays can be fixed at 2 and 3. The source may in fact be any bounded-probe system with compact positive injective reversible step, simple stationary line and cyclic square, provided \(M_f\) has dense range. On a smooth source the last condition follows from the zero set of a nontrivial eigenfunction having zero volume. For a smooth connected source open-set unique continuation and continuity of heat-range vectors suffice for this step. An abstract source may instead assume that \(M_fK^l\) is injective. Cyclicity alone would not imply this, as shown in the [independent review](review_joint.md).

## 2. The square isometry

Divide each compared tensor by \(\eta^2\) to obtain the Gram and shifted Gram values
\[
      \langle M_f K^a f^2,K^b M_f K^c f^2\rangle
          =\langle M_g P^a g^2,P^b M_g P^c g^2\rangle .          \tag{SO2}
\]
As \(c\) tends to infinity within \(A\), \(K^c f^2\to1\). The same holds on the competitor for nonnegative spectrum. In the signed case a possible eigenvalue \(-1\) is orthogonal to \(g^2\). Indeed \(Pu=-u\) implies \(u(y)=-u(x)\) on stationary transitions by the integrated square of the sum. Thus \(P(ug)=-\eta ug\), and pairing with \(g\) gives \(\langle u,g^2\rangle=0\) since \(\eta>0\). These identities hold in \(L^2\) by boundedness of \(g\). The spectral theorem now gives convergence also for signed spectrum. Therefore (SO2), after division by \(\eta^b\), gives the fourth spectral moments
\[
                 \langle f^2,K^a f^2\rangle
                           =\langle g^2,P^a g^2\rangle
                                       \qquad(a\in A).
\]
By the positive-measure peeling argument of [ES](sparse_schedules.md), the spectral weights of the squares coincide away from multiplier zero, even in the signed case. In particular the isometry \(U\) matching the spectral components of \(f^2\) to those of \(g^2\) satisfies
\[
          U1=1,\quad PU=UK,\quad U K^a f^2=P^a g^2\quad(a\ge1).
\]
It has the full source as its domain by cyclicity. The vectors \(K^a f^2\) for \(a\in A\) already span densely, by the same distinct-exponential argument as in ES.

## 3. A second isometry and the coincidence subspace

The \(b=2l\) identity in (SO2) defines another isometry \(W\) by the following formula, first on a dense family and then by continuity:
\[
                      W K^l M_f=P^l M_g U.                       \tag{SO3}
\]
Its domain is the closed subspace \(D=\overline{K^l M_f L^2}\). There is no need to assume \(D=L^2\). Write \(\Pi_D\) for its orthogonal projection. The second central delay gives
\[
                     W^* P^h W=\Pi_D K^h|_D.                    \tag{SO4}
\]
Here there is a convenient direct proof of \(D=L^2\) in the smooth case by open-set unique continuation, without a nodal-set theorem. If \(v\in D^\perp\) then \(f K^l v=0\). The heat-range function \(K^l v\) is continuous. Any point where it were nonzero would have an open neighborhood on which \(f=0\), impossible by ordinary open-set unique continuation. Injectivity gives \(v=0\). Consequently both (SO3) and (SO4) act on the whole source for the cases stated in Section 1. This reasoning also applies to any abstract system in which \(M_f K^l\) is injective.

Now (SO4) applied to 1 gives \(\langle W1,P^h W1\rangle=1\). Equality for a self-adjoint contraction forces \(P^hW1=W1\). Its unit eigenspace is the stationary line, by positivity or the odd choice of \(h\), so \(W1=\sigma1\), \(\sigma=\pm1\). From (SO3) with input 1, \(Wf=g\). Pairing (SO3) on arbitrary inputs with the constant gives \(U^*g=\sigma f\), and equality of norms then gives \(Uf=\sigma g\). In particular
\[
              W K^l f^2=\sigma P^l g^2=\sigma U K^l f^2 .       \tag{SO5}
\]
Set \(E=\ker(W-\sigma U)\). This closed subspace is invariant under \(K^h\). Indeed for \(v\in E\) we have \(P^h Wv=\sigma U K^h v\), whose norm equals \(\|K^h v\|\). Its projection onto the range of \(W\) is \(W K^h v\) by (SO4), of that same norm. Hence the vectors coincide. By (SO5), \(E\) contains \(K^{l+jh}f^2\) for every \(j\ge0\), a total family by cyclicity and positivity of the source step. This proves \(W=\sigma U\).

Equation (SO3) therefore gives \(P^l(M_{\sigma g}U-UM_f)=0\), equivalently \(P(M_{\sigma g}U-UM_f)=0\) by self-adjointness. Together with \(PU=UK\), \(U1=1\) this proves the desired all-length identity. Conversely changing sign has no effect on sixth-order tensors. This proves SO. \(\square\)

## 4. Consequences

For a generic smooth metric in any dimension at least two, [EC](generic_cyclicity.md) supplies cyclicity for any nonconstant real eigenfunction. Thus (SO1) alone rules out every countable model of polynomial spatial growth in the stated class by [EA](generic_algebra.md) and [CE](curvature_surface.md). If the competitor is injective the same argument rules out every purely atomic model, without a growth bound. For smooth competitors the defect vanishes by injectivity, so [the geometric recovery theorem](intrinsic_reverse.md) applies when its separation condition holds. On a generic four-manifold the recovered dimension is four. Additional dimensions can be hidden by a product with a high-energy factor. The sign ambiguity is necessary for any observation of even order alone.

The distinction between the two isometries is important. Equality of the first Gram family alone supplies an isometry of propagated triples. The second delay provides only a compression of \(P^h\), which need not intertwine on an arbitrary subspace. The cyclic coincidence vector in (SO5) turns that compression into the required equality. No hidden semigroup, spectral simplicity on the competing side apart from stationarity, or prescribed observation dictionary enters the proof.

## 5. A single explicit sixth-order sequence

**Theorem SO1.** Assume in addition a competitor gap in absolute value off constants, \(\|P|_{1^\perp}\|=\rho<1\). This is automatic in the intended positive semidefinite complete-band class with simple stationary line. Partition any unbounded subset \(A\subset\mathbb N\) into two unbounded pieces \(A_0,A_1\). The conclusion of SO already follows from one record per \(j\in A\), with gaps
\[
                    (1,j,2l+h\,\mathbf1_{A_1}(j),j^2,1).       \tag{SO6}
\]
For a signed step take \(h\) odd and require both even and odd subsequences of \(A\) unbounded. No specific common gap size across competitors is needed. For instance take \(A=\mathbb N,\ l=h=1\), alternating the middle waits two and three.

**Proof.** Let \(b_j\) denote the chosen middle delay. In (SO2) replace \(P^{j^2}g^2\) on the right by 1. The error has magnitude at most \(\|g\|_\infty^2\|g^2\|_2\|g^2-1\|_2\rho^{j^2}\). The analogous source estimate holds with its own spectral gap. The resulting main term is \(\eta^{b_j}\langle g^2,P^j g^2\rangle\). Consequently the fourth spectral moments differ by \(O(\rho_0^{j^2})\) for some \(\rho_0<1\). The constant can depend on the competitor. This error is \(o(t^j)\) for every \(t>0\).

Endpoint and mass extraction for nonnegative measures is unchanged by an error of that size. At each successive remaining source maximum \(t>0\) the moments have \(j\)-th root tending to \(t\), and after division by \(t^j\) the error vanishes. Thus the square spectral measure agrees off zero. For the signed case the even subsequence identifies the absolute measure. A nonzero negative mass at any \(-t\) would force a discrepancy at least \(2t^j\) times that mass along the odd subsequence, impossible.

For a smooth source the following absolute series argument suffices. For an abstract compact source the operator-norm alternative at the end of the proof needs no trace-class assumption.

Now for fixed middle delay \(b\) the two sides of (SO2) have absolutely summable expansions with terms
\[
     t_i^{\,j}t_k^{\,j^2}\langle M_g s_i,P^b M_g s_k\rangle
\]
and their source counterparts. There is no hidden spectral expansion at the central delay. All remaining \(t_i,t_k>0\) come from the smooth source. Coefficients are bounded and \(\sum_i t_i<\infty\). If a coefficient difference is nonzero, choose the largest \(t_k\) with one, then the largest \(t_i\) in that column. Divide by \(t_i^{\,j}t_k^{\,j^2}\) on the assigned unbounded piece. All smaller \(t_k\)'s are suppressed by a strictly negative quadratic exponent even after an \(O(j)\) loss, using summability at \(j=1\). The same-column remainder vanishes by the analogous linear exponent. This contradicts the surviving coefficient. Thus every coefficient agrees for each of the two middle delays, giving (SO2) for all positive \(a,c\). Now apply SO. \(\square\)

**Operator-norm alternative.** After identifying the square measures, the discrepancy for each middle delay is a pairing of \(K^j f^2\) and \(K^{j^2}f^2\) through a fixed bounded difference operator on the source. In descending distinct positive multipliers, select the largest column \(t_k\) with a nonzero entry and then the largest row \(t_i\) with a nonzero entry there. The vector tail from the smaller columns has norm at most \(\|f^2\|t_{k+1}^{j^2}\). The row tail in the selected column contributes at most a constant times \(t_{i+1}^j t_k^{j^2}\). Missing tails count as zero. Both terms vanish after division by \(t_i^j t_k^{j^2}\). This is the alternative supplied by [the independent review](review_joint.md).

For the two original delays \(2,3\) there are only five factors of evolution in each observation, of which the central one is uniformly bounded and the two outer ones fixed. The competitor's hidden spectrum may be arbitrary inside the gap, including a nullspace of unlimited dimension. The role of the gap was solely to estimate the extraction of the square law along the one-dimensional schedule.

The idea of comparing the square and triple isometries is shared with [the smooth interval argument](intrinsic_six.md). The two-delay compression and the use of a superexponentially small error before identifying the fourth spectral law permit an arbitrary competitor spectrum subject to the stated hypotheses.

## 6. Robust finite exclusions with sixth words only

The one-sequence extraction in Section 5 is qualitative. For robust finite tests a second family of sixth observations replaces the fourth and fifth measurements of [W+](finite_witness.md).

**Theorem SOF.** Take any unbounded set \(A\) of positive integers, a cyclic-square smooth eigenprobe as in SO with the rank lower bound (W2) for one scalar and the unit, and a microscopic class of reversible positive semidefinite steps with unit stationary eigenvector and a common spectral upper bound \(0<\theta<1\) off constants. Require normalized bounded eigenprobes of multiplier \(\eta\). No common bound on the probes is required. Fix \(a_0>0\), \(J<\infty\) and dimension \(n\) for which the lower bound \(r\) in (W2) at some \(k\) satisfies
\[
                    r>(1+2(k+1)J/a_0)^n.
\]
Then a **finite** sublist of (SO1) with \(l=h=1\) and a positive tolerance excludes every such model with separation at least \(a_0\) and jumps at most \(J\) in \(\mathbb R^n\). This holds for every specified \(n,a_0,J\) for a generic smooth source of dimension at least two. In the complete two-dimensional band class one can take \(\theta=\eta\). The statement permits arbitrarily small stationary masses and arbitrarily small positive probabilities.

**Proof.** If false, take a sequence of competitors, indexed by \(N\), converging on all specified sixth entries by matching longer finite lists with smaller errors. Write \(P,g\) for the \(N\)-th law temporarily. Let
\[
               x_j=P^j g^2,\qquad y_j=P(g x_j)\qquad(j\in A).
\]
The norms of each \(y_j\) are bounded along the sequence by the diagonal sixth data with middle wait two. Moreover
\[
        \langle g,y_j\rangle=\eta\langle g^2,P^j g^2\rangle
            \ge\eta^{2j+1}\int g^4.
\]
This is Jensen applied to \(P^jg=\eta^jg\). Fix just one \(j\in A\). The resulting uniform fourth-moment bound controls every \(x_j\) in \(L^2\), including \(x_0=g^2\). Thus all vectors obtained by applying arbitrary nonnegative integer powers of \(P\) to \(1,g,x_0,y_j\) are bounded in norm for each fixed label.

Take a subsequence along which all pairwise inner products of this countable list converge. Use the limiting Gram quotient, writing \(P,e,g,x_0,x_j,y_j\) for the resulting shift and vectors, with \(x_j=P^jx_0\) now for all \(j\ge0\). The shift is well defined since it is a contraction on the finite spans. It is positive self-adjoint, fixes the unit \(e\) and has upper bound \(\theta\) on \(e^\perp\) by the corresponding quadratic-form inequality. No multiplication operator by a limiting \(g\) is presumed. We have the limits
\[
 \langle e,x_0\rangle=1,\quad \|g\|=1,\quad Pg=\eta g,\quad
 \langle e,y_j\rangle=\langle g,x_j\rangle,\quad
 \langle g,y_j\rangle=\eta\langle x_0,P^jx_0\rangle .
\]
The last quantity tends to \(\eta\) as \(j\to\infty\), by the common gap. The diagonal sixth identity gives \(\|y_j\|^2\to\eta^2\), by evaluating its source expression. Therefore \(y_j\to\eta g\) in the limiting Hilbert space.

Pair this convergence with each fixed \(y_i\) in the sixth data. The resulting fourth moments \(\langle x_0,P^i x_0\rangle\) for \(i\in A\) are the source ones, as in Section 2. Peeling gives the same unital isometry \(U\) with \(U K^j f^2=x_j\) for every \(j\ge1\). The two middle delays supply the isometry \(W\) on the source with
\[
       W K M_f K^j f^2=y_j\quad (j\in A),\qquad W^*PW=K.
\]
Its domain is the whole source by the density argument for (SO3). As before \(W1=\sigma e\) and \(Wf=g\). Pairing its defining identity with \(e\) gives \(U^*g=\sigma f\). To justify (SO5) without any limiting multiplication operator, use the exact symmetric identity in each original law
\[
        \langle y_j,x_i\rangle
              =\langle x_{j-1},y_{i+1}\rangle
                        \quad(j\in A,\ j\ge2,\ i+1\in A,\ i\ge1).
\]
Indeed both sides equal \(\int g x_j x_{i+1}\). Pass to the limiting Gram matrix. The vectors \(K^{j-1} f^2\) for \(j\in A,\ j\ge2\) span densely. Thus by linearity and continuity
\[
        \langle W K M_f K v,x_i\rangle=\langle Uv,y_{i+1}\rangle
                \quad\text{for all }v.
\]
Take \(v=f/\eta\). Since \(Uf=\sigma g\), this gives
\[
       \langle W K f^2,x_i\rangle=\sigma\langle x_0,x_{i+1}\rangle
                            =\sigma\langle U K f^2,x_i\rangle .
\]
The indicated \(x_i\) span the range of \(U\) after closure. The two vectors on the left of the pairings have equal norm, giving \(WK f^2=\sigma UK f^2\). Apply the coincidence argument of Section 3 to get \(W=\sigma U\).

It remains to pass a **finite rank test** on the original models. A direct variant of (W7) avoids any assumption that the higher unmeasured moments converge. Replace each original probe by \(\sigma g\). For the finite pair spaces \(S\) in W+ use the unit and the vectors \(K^j f^2,\ j\in A,\ j\ge2\), with increasing prefixes. These are total, and have independent finite Gram matrices together with the unit by cyclicity of the infinite-dimensional source. Their actual counterparts are 1 and the \(x_j\). For the unit insertion their propagated images are 1 and \(x_{j+1}\), and for the scalar insertion they are \(\sigma\eta g\) and \(\sigma y_j\). All pairings between these vectors and the pair spaces, and all their norms, converge to the source values by \(W=\sigma U\). Thus **every** finite matrix in (W3) and (W4), including the small-subspace version in (W7), converges after orthonormalization. Shifted indices outside \(A\) used here belong to the limiting Gram list and are identified by \(U\).

The fourth-moment bound already proved implies \(\|g\mathbf1_{\{|g|>R\}}\|_2\le C/R\) uniformly for some finite \(C\). Use that upper bound as \(d(R)\) in (W7). Choose \(0<\delta<1\), then \(B,S_0\), successive heights and finally \(S\) by the argument of W+. These choices make the strict inequalities hold in the limit, and therefore on the competing sequence eventually. This contradicts the packing bound and proves SOF. \(\square\)

This is stability of an exclusion at fixed spatial parameters. It does not claim stable reconstruction of the entire process from an infinite record. The equalities of limiting Gram vectors were used only to force a finite test on actual competitors. The proof gives no useful numerical estimate on the largest delay that is required.
