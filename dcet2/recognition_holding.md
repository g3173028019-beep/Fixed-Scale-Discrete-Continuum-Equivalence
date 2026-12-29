# Holding probabilities forced by a nonconstant smooth record

Consider an all-order positive-gap comparison for a finite complete smooth heat band at a fixed positive time. Let \(0<\beta<1\) be the multiplier cutoff. The microscopic step \(P\) is reversible stochastic on countably many positive atoms and the observed functions are bounded. Only the weak complementary upper bound \(P|_{V^\perp}\le\beta I\) is needed below. Write \(p_{xy}\) for stochastic entries and \(A_{xy}=\sqrt{p_{xy}p_{yx}}\) for the symmetric counting matrix. The support graph is assumed locally finite, as it is for every separated bounded-jump placement at fixed positive spacing.

**Theorem H2.** Suppose the smooth band has a nonconstant real eigenfunction \(f\) of multiplier \(b\in[\beta,1)\). Then

1. The actual kernel of the microscopic step is infinite-dimensional. In fact the multiplication error for this single probe is not trace class.
2. Infinitely many sites have
\[
                          p_{xx}<\beta/2 .                     \tag{H2.1}
\]
More precisely, on the kernel of \(A\), restriction to these sites and a finite additional set is injective. This holds even if the invisible spectrum can accumulate at the cutoff.
3. If each positive off-diagonal probability is at least \(\alpha>0\), let \(g\) be the comparison mark of \(f\), \(M=\|g\|_\infty\), and \(h=\liminf_{x\to\infty}p_{xx}\), where the liminf is outside finite sets. Then
\[
   \boxed{\quad
       \beta-2h\ \ge\
        \frac{\alpha^2(1-b)^2}{\beta(\sqrt2+\sqrt{2+4\alpha})^2}
             \frac{\|f\|_\infty^2}{M^2}>0 .
       \quad}                                                   \tag{H2.2}
\]

No continuum limit, correspondence of points, or positive semidefiniteness of the microscopic step is required. Parts 1 and 2 also hold for abstract reached data with the compactness, multiplication and absolutely continuous spectral part used in the proof. In part 3 on abstract spaces use the essential norm of the reached multiplier in the numerator as in [the endpoint audit](audit_endpoint.md), unless its norm is approached by a weakly null unit sequence.

## 1. An elementary obstruction to small multiplication error

Let \(\mathcal H\) be the smooth reached space generated from \(1\) by positive propagations \(K M_v\) with \(K\) the fixed heat step and \(v\) a band mark. The space reduces \(K\). Since \(K\) is injective, \(K M_v\mathcal H\subset\mathcal H\) implies \(M_v\mathcal H\subset\mathcal H\) by projection on the reducing complement. In particular \(\mathcal H\) contains the cyclic subspace of \(1\) for multiplication by \(f\).

Gram matching gives an isometry \(U:\mathcal H\to\ell^2\) in counting coordinates. With \(G\) diagonal multiplication by \(g\), write
\[
  AU=UK,\qquad A G U=U K M_f,\qquad
  D=GU-UM_f .
\]
Thus \(AD=0\), and \(U^*D=0\) since \(K\) is injective. We give a direct trace argument showing \(D\) cannot be trace class.

The distribution of \(f\) has a nonzero absolutely continuous part. Indeed the differential is nonzero at some point of the connected smooth source, and a smaller coordinate chart using \(f\) as one coordinate gives such a part by integration of a positive smooth density. In the cyclic representation of \(1\) by the distribution of \(f\), there is consequently a reducing copy of \(L^2(E,dx)\) for a bounded measurable set \(E\subset\mathbb R\) of positive Lebesgue measure. Remove a null support of the singular measure and restrict to where the density is positive and finite, dividing functions by the square root of that density. Denote the inclusion by \(J\), and multiplication by the variable on \(E\) by \(X\). Thus \(M_f J=JX\).

There is a bounded operator \(B\) on \(L^2(E)\) for which \([X,B]\) is the rank-one operator with integral kernel 1. To see this, use the truncated kernels
\[
            \frac{1_{\{\epsilon<|x-y|<L\}}}{x-y},
                         \qquad L>\operatorname{diam} E .
\]
Extend by zero from \(E\) to the line and use Plancherel. The Fourier multipliers are uniformly bounded because \(\int_a^b\sin u\,du/u\) is uniformly bounded for \(0<a<b\), by direct estimation below 1 and integration by parts above 1. Take a weak-operator converging subsequence as \(\epsilon\downarrow0\). The commutator kernels converge in Hilbert–Schmidt norm to 1. This auxiliary operator proof keeps all microscopic and heat scales fixed.

If \(D\) were trace class, so would be \(R=DJ\). Put \(Y=UJ\). The relations \(GY=YX+R,\ Y^*R=0\) give
\[
            [G,YBY^*]=Y[X,B]Y^*+RBY^*-YBR^* .
\]
The two error terms have trace zero by cyclicity. The first term has trace \(|E|>0\). But the trace-class commutator on the left has zero diagonal in the atomic coordinate basis because \(G\) is diagonal. This contradiction proves part 1. The proof only used a nonzero absolutely continuous part in the cyclic multiplication law and injectivity on the reached space.

## 2. Strict exterior forms and the actual kernel

**Lemma H2a.** If a connected locally finite symmetric nonnegative matrix \(A\) has at most \(m\) spectral dimensions strictly above \(\beta\), then there is a finite set \(F\) such that every nonzero vector \(u\) supported outside \(F\) satisfies
\[
                         \langle u,A u\rangle<\beta\|u\|^2 .
                                                               \tag{H2.3}
\]
The inequality need not be uniform in \(u\).

If no finite set sufficed for the weak inequality \(\le\), choose a finitely supported unit vector of Rayleigh quotient \(>\beta\) by density. Remove its support and all its neighbors and repeat. Local finiteness permits \(m+1\) choices with no interaction in the quadratic form, contradicting the spectral dimension bound. Thus a nonempty finite set \(F_0\) works for the weak inequality. Add its neighbors to obtain \(F\). If equality were attained by a vector supported outside \(F\), then its absolute value would attain equality too by entrywise positivity. It would be an eigenvector at \(\beta\) for the compression to \(F_0^c\). Each component of that complement has a vertex adjacent to \(F_0\). A nonnegative eigenvector vanishing at this vertex must vanish on the whole component by propagation of zeros. This proves the lemma.

The comparison satisfies these hypotheses. In particular the stationary eigenspace is simple, so its support is connected. If \(u\in\ker A\) vanishes on \(F\), positivity of the off-diagonal entries gives
\[
    2\sum_x p_{xx}|u_x|^2
       \le \langle |u|,A|u|\rangle+\langle u,Au\rangle
       <\beta\|u\|^2                                            \tag{H2.4}
\]
for nonzero \(u\). Hence the restriction asserted in part 2 is injective. If there were only finitely many sites satisfying (H2.1), the kernel would be finite-dimensional, contradicting part 1.

More generally let \(L=\{x:p_{xx}<\beta/2\}\). Every such kernel vector satisfies
\[
     \sum_{p_{xx}>\beta/2}(2p_{xx}-\beta)|u_x|^2
            <\sum_{x\in L}(\beta-2p_{xx})|u_x|^2 .
\]
The argument applies to an eigenvector of multiplier \(\lambda\) in place of a kernel vector if the holding threshold is replaced by \((\beta+\lambda)/2\). It therefore constrains any eigenspace of infinite multiplicity, without reference to a smooth source.

## 3. The quantitative gap

Use any real weakly null unit sequence \(v=U\xi\) in the reached space. Set \(w=|v|\), \(d_x=p_{xx}\), \(h=\liminf d_x\), and \(\gamma=\beta-2h\ge0\). The sequence \(w\) is weakly null since convergence to zero on each atom and a common norm bound suffice. Compactness of the reached heat gives
\[
                 Av\longrightarrow0,\qquad AGv\longrightarrow0 .
\]
Consequently
\[
  0\le \sum_{x\ne y} A_{xy}(w_xw_y+v_xv_y)
      =\langle w,Aw\rangle+\langle v,Av\rangle-2\sum_x d_x w_x^2
      \le \gamma+o(1).
                                                               \tag{H2.5}
\]
Here the complementary bound and finite band give \(\langle w,Aw\rangle\le\beta+o(1)\), and the diagonal term has liminf at least \(2h\) after the factor two. For any weakly null unit sequence \(z\) the same absolute-value inequality gives
\[
              \liminf \langle z,Az\rangle\ge 2h-\beta=-\gamma .
\]
The essential spectrum is thus in \([-\gamma,\beta]\), by applying the bound to orthonormal spectral vectors in any contrary interval. On this interval
\((\beta-\lambda)^2\le(\beta+\gamma)(\beta-\lambda)\).
Finite-dimensional spectral outliers a fixed distance from the interval disappear on weakly null sequences. Applying the inequality on enlarged intervals and shrinking the enlargement gives
\[
   \limsup\|(A-\beta)w\|^2
     \le (\beta+\gamma)\limsup\langle w,(\beta-A)w\rangle
     \le 2\beta\gamma ,                                        \tag{H2.6}
\]
where \(\langle w,Aw\rangle\ge2h-o(1)\) follows from (H2.5) and \(\gamma\le\beta\).

Write \(\Delta_{xy}=g_x-g_y\). The signed gradient sum
\[
     \sum_{x,y} A_{xy}v_xv_y\Delta_{xy}^2
       =2\langle G^2v,Av\rangle-2\langle Gv,AGv\rangle
\]
tends to zero. Equations (H2.5) and \(|\Delta_{xy}|\le2M\) therefore give
\[
      E=\sum_{x,y} A_{xy}w_x w_y\Delta_{xy}^2
                       \le4M^2\gamma+o(1).
\]
Define the probability-weighted gradient
\[
                     R=\sum_{x,y} w_x^2 p_{xy}\Delta_{xy}^2 .
\]
For \(e=(A-\beta)w\), the nonnegative entries imply
\(A_{xy}w_x\le (Aw)_y\le\beta w_y+|e_y|\).
Multiply by \(A_{xy}w_x\Delta_{xy}^2\) and sum. Using \(A_{xy}=\sqrt{p_{xy}p_{yx}}\) and Cauchy–Schwarz gives
\[
 \sum_{x,y} w_x^2 p_{xy}p_{yx}\Delta_{xy}^2
     \le \beta E +2M\sqrt R\,\|e\| .                           \tag{H2.7}
\]
Indeed the last factor in the error after Cauchy–Schwarz is bounded by \((\sum_{x,y}p_{yx} e_y^2\Delta_{xy}^2)^{1/2}\le2M\|e\|\). No degree estimate is needed here.

With the proposed floor the left side is at least \(\alpha R\). Hence for \(L_0=\limsup\sqrt R\), (H2.6)–(H2.7) yield
\[
     \alpha L_0^2\le 4\beta M^2\gamma+2M L_0\sqrt{2\beta\gamma},
     \qquad
     L_0\le\frac{M\sqrt{\beta\gamma}}{\alpha}
                              (\sqrt2+\sqrt{2+4\alpha}).
\]
On the other hand Jensen applied to the eigenfunction equation gives \(R\ge(1-b)^2\|Gv\|^2\), and the compression identity gives \(\|Gv\|\ge\|M_f\xi\|\). The cyclic subspace of the nonconstant smooth \(f\) has an orthonormal sequence with \(\|M_f\xi\|\) tending to \(\|f\|_\infty\). For instance the range of \(f\) is an interval by connectedness, every nonempty open subinterval has positive probability, and one can use normalized indicators of disjoint subintervals approaching a maximal absolute value. The preceding inequality proves (H2.2). \(\square\)

At the borderline \(h=\beta/2\) with no probability floor, (H2.7) still implies compactness of the map
\[
          \xi\longmapsto
        \left(\sum_y p_{xy}p_{yx}(g_x-g_y)^2\right)^{1/2}
                   (U\xi)_x
\]
from the reached space to counting coordinates. It takes every weakly null unit sequence to a norm-null sequence. Yet the gradient weighted by \(p_{xy}\) alone stays bounded below along the chosen spectral sequence. For each fixed \(\varepsilon>0\), the part of that gradient contributed by edges with \(p_{yx}\ge\varepsilon\) tends to zero. Thus all the surviving variation along that sequence must run through edges with arbitrarily small reverse transition probabilities.

## 4. Sharpness of the kernel threshold as a spectral statement

The abstract infinite-kernel implication in part 2 does not by itself yield \(h<\beta/2\). Fix \(0<\beta<b<1\). On the half-line take symmetric counting off-diagonals \(a_i>0\) between \(i-1,i\) for \(i\ge1\), with \(a_i\to0\) and \(\sup a_i\) sufficiently small. On indices \(i\ge1\) set the diagonal to \(\beta-2(a_i+a_{i+1})\). Let \(C\) be the tail matrix on indices \(i\ge1\). By row sums and smallness, \(C\) is positive definite, bounded above by \(\beta I\) with strict inequality in the quadratic form on every nonzero vector. Its diagonal tends to \(\beta\).

Put \(u_0=1,\ u_{\rm tail}=a_1(I-C)^{-1}e_1\) and set the root diagonal to \(1-a_1 u_1\). The resulting counting matrix fixes \(u\), which is square summable and strictly positive by the nonnegative Neumann series and connectivity. The root diagonal exceeds \(b\) for sufficiently small \(a_1\), and the full matrix is positive definite by diagonal dominance. Normalize \(u\) and conjugate to get a stochastic step. The complementary upper form is strictly below \(\beta\): any nonconstant spectral vector orthogonal to the fixed vector with Rayleigh quotient at least \(\beta\) would give a two-dimensional subspace of such quotients, meeting the subspace vanishing at the root. This contradicts the strict tail form.

Split the root into two signs of equal mass with antisymmetric multiplier \(b\) as in [Theorem J](recognition.md), and split every other vertex into two equal copies with antisymmetric multiplier zero. Thus each arrival to a split pair is uniform, apart from the specified root sign block. This gives a locally finite model on a line with a nonconstant bounded observed sign, the complete cutoff and an infinite-dimensional kernel. The tail holding probabilities tend to \(\beta/2\) from below. This sharpness example concerns the infinite-kernel condition only. It does not realize a nonconstant smooth record, and its reached step need not be compact.
