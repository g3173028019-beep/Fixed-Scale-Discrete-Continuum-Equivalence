# A degree-two test for the strict one-step dimension bound

27 December 2026. This is a sufficient obstruction criterion on an arbitrary closed smooth manifold. It assumes no homogeneous action, explicit eigenbasis, ambient curvature, isometric immersion, or a priori integer level structure. The checks on the smooth probes use functions of degree at most two. The comparison still tests positive-gap words of unbounded length.

## 1. Criterion

Let \(L=\Delta_g\) be the positive Laplacian on a closed connected smooth manifold. Fix nonconstant real eigenfunctions \(f_1,\ldots,f_b\) of the same eigenvalue \(\lambda>0\), in the observed band. Let \(F_m\) be the span of polynomials of degree at most \(m\) in them. Suppose
\[
  \sum_i f_i^2=1,\qquad
  (L-\lambda_2)F_2\subset F_1\quad\text{for some real }\lambda_2,
  \qquad
  \max_x\operatorname{rank}df(x)\ge2 .                          \tag{1}
\]
Only the existence of a coordinate choice in the observed span is required. The second condition asks that the quadratic part orthogonal to constants and linear functions have a single eigenvalue. The eigenmap need not be injective. Let \(r\) be any positive number of algebraically independent functions in the linear span of \(1,f_1,\ldots,f_b\), in particular the maximum differential rank is permissible.

**Theorem CQ.** Under (1) no reversible countably atomic model of the full strictly positive-gap protocol at any one fixed heat step \(\tau>0\) can satisfy
\[
        |B_t(x)|\le C(1+t)^r L_0(1+t)\quad\text{uniformly},
         \qquad \sum_{j=1}^\infty\frac{1}{jL_0(j)}=\infty         \tag{2}
\]
for \(L_0\ge1\) nondecreasing. Thus an immersed eigenmap as in (1) on a \(d\)-manifold requires \(n\ge d+1\) for a separated Euclidean placement with bounded jumps. Combined with [D](duality_max.md), this is an equivalence if one additionally has the bounded multiplicity and finite change labels there with label dimension \(d\).

The tests (1) can be evaluated in the reached smooth representation. For instance \(K M_{f_i}\) is known from the words and \(K\) is injective there. After recovering the quadratic vectors, the second condition checks a scalar heat action on \(F_2\ominus F_1\) by positive-time matrix elements and squared norms. Equivalently use spectral calculus of \(K\). No evaluation correspondence at sites, or simultaneous product identity on the microscopic side, is part of the assumptions.

## 2. Recovering the levels

Put \(a=(\lambda_2-2\lambda)/2\). By the product rule, (1) gives
\[
            \langle df_i,df_j\rangle=-a f_i f_j+\ell_{ij}(f)
                         \qquad(\ell_{ij}\text{ affine}).
\]
Applying the rule to a monomial then yields
\[
     (L-\lambda_m)F_m\subset F_{m-1},
       \qquad \lambda_m=m\lambda+a m(m-1) \quad(m\ge1).          \tag{3}
\]
The spaces \(H_m=F_m\ominus F_{m-1}\), with \(H_0=F_0\), are spectral by symmetry. None vanish since equality of successive polynomial spaces would make their union finite dimensional, whereas all powers of one nonconstant scalar are independent. Positivity of \(L\) excludes \(a<0\).

If \(a=0\), along any integral curve of \(\nabla f_i\) the vector of all \(f_j\) satisfies a fixed affine linear ordinary differential equation by the preceding gradient formula. It is defined and bounded for the whole real line by compactness. After adjoining the constant coordinate, its scalar components are finite linear combinations of purely imaginary exponentials, including constants, by Jordan decomposition and boundedness at both ends. The \(i\)-th coordinate is nondecreasing, since its derivative is \(|df_i|^2\). It has a limit at \(+\infty\), so its nonzero frequencies vanish by averaging against each corresponding exponential. This makes \(|df_i|\) identically zero on every such curve, impossible. Therefore \(a>0\).

Set
\[
       c=\lambda/a-1>-1,\qquad h=\tau a,\qquad
       b_m=e^{-h m(m+c)},\qquad s=2m+c .
\]
The \(\lambda_m\) are strictly increasing. Restrict the comparison to the indicated probes and the unit. Its smooth reached space is the closure of \(\bigcup_m F_m\), since this closure is invariant under \(K=e^{-\tau L}\) and the selected multipliers, and conversely the reached space is multiplier-invariant by injectivity of \(K\). Multiplication by any \(f_i\) sends \(H_m\) into \(H_{m-1}\oplus H_m\oplus H_{m+1}\) by polynomial degree and symmetry. All statements below concern this reached space.

## 3. A matrix-valued three-term calculation

Write \(M_i=M_{f_i}\) and \(\Pi_j\) for projection onto \(H_j\). The identities
\[
                   \sum_i M_i^2=I,\qquad
                   \sum_i M_i L M_i=L+\lambda I               \tag{4}
\]
follow from (1) and \(\sum_i f_i df_i=0\). We use them first on finite polynomial vectors. Each \(D_j=\sum_i M_i\Pi_j M_i\) preserves every \(H_m\). Indeed between two distinct levels \(H_m,H_{m'}\) there are at most two possible intermediate levels \(j\), by the three-term property. The corresponding off-diagonal blocks of \(D_j\) sum to zero and their sum weighted by \(\lambda_j\) is zero by (4). The weights are distinct, so both blocks vanish individually.

On \(H_m\) for \(m\ge1\) the three positive operators \(D_{m+1},D_m,D_{m-1}\) thus satisfy two independent linear relations with scalar right sides, by (4). They are simultaneously diagonalizable, without a scalar assumption on each block. On any common unit eigenvector \(v\) let the eigenvalues be \(u,w,l\) in that order. Then
\[
   u+l+w=1,\qquad
   (s+1)u+(1-s)l=1+c,\qquad s(u-l)=c+w.                        \tag{5}
\]
Here \(s>1\) and \(u>0\). In fact \(u-l>0\). This holds directly when \(c>0\). For the other cases compute
\[
 \begin{split}
 a^2[(s+1)^2u+(1-s)^2l]
       &=\sum_i\|(L-\lambda_m)M_i v\|^2\\
       &=\lambda^2+4\sum_i\|\langle df_i,dv\rangle\|^2\\
       &<\lambda^2+4\lambda\lambda_m .
 \end{split}                                                    \tag{6}
\]
The cross terms vanish by (1). The tensor \(\sum_i df_i\otimes df_i\) has trace \(\lambda\) by \(L\sum f_i^2=0\). Its largest eigenvalue is strictly smaller than its trace on a nonempty open set by the rank hypothesis. The nonconstant eigenfunction \(v\) cannot have zero differential throughout that set by its equation and unique continuation. This proves strictness. If \(u\le l\), (5) implies \(u+l\ge1+c\), and the left side divided by \(a^2\) is
\[
          (s^2-1)(u+l)+2(1+c)\ \ge\ (s^2+1)(1+c).
\]
But the right bound after division is \((1+c)(s^2+1+c-c^2)\), incompatible for \(c\le0\). This proves the assertion in all cases.

## 4. Short words separate large sets of levels

Consider the commuting positive-gap word combinations \(C_q=\sum_i M_i K^q M_i K\), \(q=1,2,3,4\). On the common eigenvector in Section 3 their eigenvalues equal \(b_m^{q+1}e^{-qh}\mu_q\), where
\[
       \mu_q=l z^q+u z^{-q}+w A^q,\qquad
       z=e^{hs},\quad A=e^h,\quad \mu_0=1 .
\]
The \(C_q\) commute by the block calculation, also on the one-dimensional constant space. A degree-\(B\) polynomial in the normalized variables \(\mu_q\), multiplied by \(K^{5B}\), is realized by linear combinations of length-\(5B\) words by padding each monomial with \(K\). No inverse heat step is used.

The new point is that \(u,w,l\) may depend on the eigenvector within a level. We recover three functions of \(s\) alone by rational expressions **valid on every such eigenvector** for \(m\ge1\). With \(D'_q=\mu_{q+1}-A\mu_q\), one has
\[
 \begin{split}
 S=z+z^{-1}
      &=\frac{(D'_2+D'_0)D'_1+(D'_3+D'_1)D'_2}
                  {(D'_1)^2+(D'_2)^2},\\
 w&=\frac{\mu_2-S\mu_1+1}{A^2-SA+1},\\
 R&=(1-w)S+2wA-2\mu_1=(u-l)(z-z^{-1}),\\
 s^2&=\frac{(c+w)^2(S^2-4)}{R^2},\qquad
 s(z-z^{-1})=\frac{(c+w)(S^2-4)}{R}.
 \end{split}                                                     \tag{7}
\]
The first line follows from the two-exponential recurrence as in [CS, Section 3](curvature_shells.md). The two consecutive differences cannot both vanish, since \(u>0\) and \(z> A>1\). The second denominator is nonzero for the same reason. The last lines follow by (5) and \(u-l>0\).

Use the even exponential polynomials of [CS, Section 3](curvature_shells.md). On any set of \(k(4k+1)\) or fewer distinct positive degrees they interpolate arbitrary scalar values by polynomials of degree \(O(k)\) in \(S,s^2,s(z-z^{-1})\). In detail the even part of \(\sum_{j=-2k}^{2k}p_j(s)e^{jhs}\), \(\deg p_j\le4k\), has dimension \(((4k+1)^2+1)/2\). A nonzero member has fewer positive zeros than this dimension by Rolle's theorem and reflection. The elementary recurrences for \(z^j\pm z^{-j}\) give the asserted degree bound. Substitute (7) and clear a common denominator raised to the corresponding power. This yields an \(O(k)\)-length word combination equal to zero on every level assigned zero, and **invertible** on every level assigned one. Indeed its extra factor is a common power of heat times a polynomial denominator nonzero on every simultaneous eigenvector there. It need not be a scalar on the retained level.

## 5. The spatial conclusion

If a row \(h_x\) has support at \(k\) indices \(m_i>2k\) separated pairwise by more than \(4k\), interpolate on the union of the windows of radius \(2k\) about those indices. For each \(i\), assign a one at \(m_i\) and zero elsewhere in the union. Projecting the result of any further \(k\) letters to the windows of radius \(k\) eliminates every uncontrolled component by the degree change bound. What remains is the same further word on one nonzero vector in \(H_{m_i}\), with distinct \(i\)'s confined to disjoint windows. By CG, for some fixed \(C_1\),
\[
                |B_{C_1 k}(x)|\ge k{k+r\choose r}.              \tag{8}
\]
Choose a single sufficiently large \(k\) for which (8) contradicts (2) uniformly. Such a \(k\) exists because otherwise monotonicity would give \(L_0(t)\ge c_1 t\) eventually, contradicting the series condition. Every site's support above \(2k\) is therefore contained in at most \(k-1\) windows of radius \(4k\). This gives a common bound on the number of distinct heat eigenvalues in every row. The constant becomes accessible in uniform radius by interpolation in \(K\), contradicting [CA](curvature_general.md). This proves CQ. \(\square\)

The criterion covers the standard rank-one examples via their first coordinate or projector probes. Its significance here is the deduction from the degree-two identities alone, without first classifying manifolds satisfying them. The proof does not assert the existence of further locally inhomogeneous examples meeting (1), or that an arbitrary immersion satisfies the quadratic identity.
