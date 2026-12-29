# Algebraic independence forces spatial growth for positive waits

27 December 2026. This argument works on smooth inhomogeneous manifolds. It needs neither a finite spectral expansion of products nor a homogeneous symmetry. It uses the **ordinary algebraic independence of the observed functions**, even though the observational protocol never multiplies two functions at the same instant.

## 1. A growth theorem at every site

Let \(Y\) be a smooth closed connected \(d\)-manifold with Riemannian probability volume and heat \(K=\exp(-\tau\Delta)\) at a fixed \(\tau>0\). The observed space \(V\) is a finite real heat band containing the unit. Suppose a countably atomic reversible stationary chain with positive masses, bounded probes, unit and restricted transition as in [C3](../reconstruction_20261226/dimension_count.md) matches all stationary words on \(V\), at strictly positive integer waits, of every length. The respective probes are identified by one linear isometry on \(V\). Let \(N^k(x)\) be the sites reachable in exactly \(k\) steps of the actual transition.

**Theorem CG.** Suppose \(f_1,\ldots,f_r\in V\), \(r\ge1\), are algebraically independent, so no nonzero real polynomial in them vanishes identically on \(Y\). Then for every site \(x\) and integer \(k\ge0\),
\[
                     |N^k(x)|\ \ge\ {k+r\choose r}.              \tag{1}
\]
More generally, for any nonzero starting vector \(h\in L^2(Y)\) the span of all length-\(k\) words in the operators
\[
                 B_i=M_{f_i}K,\qquad 0\le i\le r,\quad f_0=1,
\]
applied to \(h\) has dimension at least the right side of (1). Starting with a subspace of dimension \({u+r\choose r}\), \(u\ge0\) real, one gets the bound \({u+k+r\choose r}\).

Thus even a polynomial ball bound at **a single center** with exponent \(n\) requires \(n\ge r\). For sites with separation \(a>0\) in Euclidean \(n\)-space and a jump bound \(L\),
\[
                 {k+r\choose r}\le (1+2kL/a)^n
\]
by disjoint balls of radius \(a/2\). In particular \(n=r\) requires \(L/a\ge (r!)^{-1/r}/2\) as a volume bound, independently of any sharper geometric restriction. If the observed differentials have maximum rank \(q\), some \(q\) of the functions have image containing an open set by the submersion theorem. Hence \(r\) can always be taken at least \(q\) when \(q>0\), giving \(n\ge d\) whenever the observed differentials span somewhere. The same conclusion holds when the observed functions separate points, since constant rank on a patch of maximum rank below \(d\) would give a collision. Algebraic independence can be stronger than differential rank.

The best \(r\) in this theorem is intrinsic to the given positive-gap tensors. In the canonical reached representation the transition is injective, and \(K M_f\) is known by prepending an insertion. Consequently the bounded \(M_f\) on the reached space is unique. A polynomial relation holds precisely when the corresponding product polynomial applied to the unit has zero norm. Continuity and full support of the volume justify this criterion. This recovers the relation test on the smooth side without stipulating any pointwise polynomial identities for the atoms. It does not provide a finite-data procedure.

**Generic consequence using a separate input.** If the [preprint of Fürst, Hekkelman and Leimbach, Main Theorem (2)](https://arxiv.org/pdf/2610.40859#page=2) is used, on a residual set of smooth metrics in each dimension \(d\ge2\) one may take \(r=\dim V-1\) for every complete nontrivial band. In particular a generic four-manifold with five or more observed nonconstant eigenfunctions already excludes a separated Euclidean realization in dimensions through four. More widely, any proposed finite \(n\) is excluded by some finite band on the same generic smooth source. That last quantifier permits the band to depend on \(n\). It supplies no all-\(n\) exclusion at one fixed band. The proof of (1) below does not use the preprint.

## 2. A polynomial shadow inequality

For \(t\ge0\), define
\[
         H_r(t)={t+r\choose r},\qquad
         D_r(t)=H_r(t+1)-H_r(t)={t+r\choose r-1}.
\]
We first show that if a finite nonempty \(A\subset\mathbb N_0^r\) has \(|A|=H_r(t)\), then
\[
            |A+\{0,e_1,\ldots,e_r\}|-|A|\ \ge\ D_r(t).          \tag{2}
\]
No ordering or convexity condition on \(A\) is required. The inequality is sharp for the integer simplex of total degree at most \(t\) when \(t\) is integral.

For \(r=1\) the largest element yields one new element. For \(r\ge2\), put \(p=r-1\) and define \(F(z)=0\) on \(0\le z\le1\) and \(F({w+p\choose p})={w+p\choose p+1}\) for \(w\ge0\). This function is increasing in the weak sense and convex. Indeed \(F(z)=zw/(p+1)\) above 1, and
\[
          F'(z)=\frac{w+(\sum_{i=1}^p(w+i)^{-1})^{-1}}{p+1}
\]
is increasing there with positive right limit at 1.

Slice \(A\) by last coordinate \(j\ge0\), with sizes \(m_j\), and let \(b_j\) be the increase in that slice under the sum in (2). Include empty slices and put \(m_{-1}=0\). Then \(b_j\ge m_{j-1}-m_j\), so \(z_j=\sum_{i>j} b_i\ge m_j\). For a nonempty slice write \(m_j=H_p(w)\). By induction \(b_j\ge D_p(w)\). Pascal's identity gives
\[
    F(m_j+D_p(w))-F(m_j)=m_j.
\]
Convexity and monotonicity imply \(F(z_j+b_j)-F(z_j)\ge m_j\), also true for empty slices. Summing telescopically gives \(F(\sum_j b_j)\ge |A|\). Since \(F(D_r(t))=H_r(t)\), (2) follows.

The same proof applies to monomials with an extra component index retained under all the shifts. Alternatively translate each finite component's exponents by a sufficiently large multiple of \(e_1\) so their one-step enlargements remain disjoint.

## 3. Why arbitrary interleaved heat steps do not spoil the bound

Every nonzero \(v\in\operatorname{ran}K\) is nonzero on a dense open set. Indeed, write \(v=e^{-\tau\Delta}h\). If \(v=0\) on an open set \(O\), every \(\Delta^jv\) vanishes there by locality. The \(L^2(O)\)-valued analytic function \(s\mapsto(e^{-s\Delta}h)|_O\) on \(\Re s>0\) has all derivatives zero at \(\tau\), so it vanishes at every positive time. Taking the lowest nonzero eigencomponent of \(h\), multiplying by its inverse heat factor and letting \(s\) grow shows that eigencomponent vanishes on \(O\). This contradicts unique continuation for a smooth metric, for example [Donnelly and Fefferman, Theorem 1.1](https://sites.math.washington.edu/~blwilson/Nodal/Donnelly-Fefferman1988_Article_NodalSetsOfEigenfunctionsOnRei.pdf#page=1). Only the analysis of a single fixed heat operator uses auxiliary times.

Let \(E\subset L^2(Y)\) be finite dimensional and \(W=K E\). Regard \(L^2(Y)\) algebraically as a module over \(R=\mathbb R[t_1,\ldots,t_r]\) with the \(t_i\) acting by \(M_{f_i}\). Pass to the module localized at all nonzero polynomials, a vector space over \(\mathbb R(t_1,\ldots,t_r)\). The kernel of this map consists of elements killed by some nonzero polynomial. Its intersection with \(W\) is zero. In fact a nonzero \(p(f)\) is nonzero on some open set, and no nonzero element of \(W\) vanishes there. This argument permits zero divisors elsewhere in the function algebra.

Take rational-function coordinates on the finite-dimensional span over this field of the image of \(W\). Clear a common denominator on a real basis of \(W\). Thus \(W\) maps injectively to a real space of polynomial vectors and multiplication by each \(f_i\) acts after this map by multiplication by \(t_i\), using the same denominator. The map need not be injective on the enlarged space, which suffices for a lower bound. Row reduce a real basis of the polynomial vectors to distinct leading monomials with component indices in a translation-invariant monomial order. Their multiples by \(1,t_1,\ldots,t_r\) have leading monomials covering the full shadow of this set. Taking one vector for each distinct leading monomial gives a linearly independent family. By (2), if \(\dim E=H_r(u)\), then
\[
               \dim\left(\sum_{i=0}^r M_{f_i}K E\right)
                             \ge H_r(u+1).
\]
Here injectivity of \(K\) gives \(\dim W=\dim E\). Repeat with the new space at every step, using monotonicity of \(H_r\). No commutation of \(K\) past a multiplier is used.

Finally, in the reached-space isometry \(U\) from [C3, Section 1](../reconstruction_20261226/dimension_count.md), put \(h_x=U^*(\mathbf1_x/w_x)\). It has constant coefficient 1. The identity \(B_i U^*=U^* M_{g_i}P\), with \(g_i\) the discrete probe, sends words on \(h_x\) to images of vectors supported on \(N^k(x)\) by reversibility. Their rank yields (1), including the case of infinite intermediate neighborhoods. This proves CG. \(\square\)

The same rank argument on \(h=1\) lower bounds the rank of a continuum Gram matrix tested by \(2k\) insertions at strictly positive waits. This weaker finite-order consequence bounds total site count for any model matching that Gram matrix. The **site-by-site** restriction uses the isometry for the full positive-gap protocol.
