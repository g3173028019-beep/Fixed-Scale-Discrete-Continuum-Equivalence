# Sparse equal-gap tests against atomic competitors with a kernel

## 1. A sparse scalar criterion

Let \(f\) be a real normalized nonconstant eigenfunction of a compact connected smooth source, \(Kf=\eta f\) with \(0<\eta<1\), where \(K=e^{-\tau H}\) at one fixed time. Suppose \(f^2\) is cyclic for \(K\) and that unordered sums of two Laplace energies, including zero and repeats, are unique. These conditions hold generically in dimensions at least two by [EA](generic_algebra.md), [CP](curvature_surface.md) and [EC](generic_cyclicity.md). Write \(C_j(n)\) for the stationary word with \(j\) identical factors and every gap \(n\). An arbitrary reversible stationary competitor has a bounded normalized real probe \(g\), \(Pg=\eta g\). Its operator may have kernel, continuous spectrum and infinitely many connected components.

**Theorem ES.** Suppose first \(P\ge0\) as a quadratic form. The following are equivalent.

* All strictly positive-gap scalar words agree.
* Fourth and fifth equal-gap sequences agree on any prescribed unbounded subsets of the positive integers, and one positive weighted average of the sixth equal-gap sequence agrees, with any probability weights of unbounded support.

No lower-order words are needed beyond the given eigenprobe normalization and action. For signed operator spectrum use the fourth sequence on one unbounded set of even integers and another unbounded set of odd integers. Keep the same fifth test and support the sixth average on even integers only. The assertion also holds then. No compactness or trace condition on the competitor is needed. If even powers are the only permitted waits and negative spectrum is allowed, a sign ambiguity in the step can remain.

This extends [the equal-gap comparison](../reconstruction_20261226/curved_scalar.md) to singular competitors with no spectral discreteness. A discrete model may pass even though instantaneous multiplication fails. If \(g\) is part of a complete two-dimensional band with the given step, the scalar conclusion includes all band words by multilinearity, since unit insertions only add adjacent waits.

## 2. Extraction without discreteness of the competitor

The fourth sequence divided by \(\eta^{2n}\) is the \(n\)-th moment of the spectral measure of \(g^2\) for \(P\). For the source the measure is a sum of positive atoms \(w_a=\|r_a\|^2\) at \(t_a=e^{-\tau a}\), \(r_a=\Pi_a f^2\) for each Laplace energy \(a\), tending to zero in multiplier as the energy increases. On \([0,1]\), equality on any unbounded set of positive powers forces equality of the restrictions to \((0,1]\). Indeed the \(n\)-th root of moments of a nonzero positive finite measure tends to its essential upper endpoint. Dividing by that endpoint to the \(n\)-th power and taking a limit gives its atom there by dominated convergence. Remove it on both sides and iterate. Any leftover measure is supported at zero. When \(P\) has signed spectrum perform this argument on \(|P|\) using the even powers. For any one odd comparison, once the absolute weights are known the discrepancy is twice the sum of the negative-side masses times positive powers of \(t_a\). It forces every such mass zero. Thus one odd fourth comparison suffices in the signed version.

Write \(s_a=\mathbf1_{\{t_a\}}(P)g^2\). The stationary projection \(s_0\) has norm 1 and pairs to 1 with the constant, so \(s_0=1\) without any ergodicity assumption. The component of \(g^2\) at multiplier zero remains unknown. The fifth sequence divided by \(\eta^{2n}\) is
\[
             \sum_{a,b}(t_a t_b)^n\langle s_a,M_g s_b\rangle .
\]
At \(n\ge1\) this converges absolutely since the source heat trace is finite and \(g\) is bounded. The positive products are locally finite away from zero and distinct up to permutation by hypothesis. Extract each coefficient by the leading exponential argument on the specified unbounded set, dividing by two off the diagonal. The resulting matrix coincides with the source matrix. Thus the isometry \(U:r_a\mapsto s_a\) is unital, defined on the entire source space by cyclicity, satisfies \(PU=UK\), and compresses \(M_g\) to \(M_f\). Moreover \(U^*g=f\) and both norms are one, hence \(g=Uf\).

## 3. What the sixth measurement tests

Put \(L=M_gU-UM_f\). Its range is perpendicular to the range of \(U\), which reduces \(P\). Since \(P^n g^2=U K^n f^2\) for all \(n\ge1\), reversibility gives
\[
       C_6^g(n)-C_6^f(n)=\eta^{2n}
            \langle L K^n f^2,P^n L K^n f^2\rangle .             \tag{ES1}
\]
Every term on the chosen support is nonnegative. The average exists by boundedness. Equality forces \(P L K^n f^2=0\) there, by spectral calculus including the possible nullspace. The span of these translates is dense even on the unbounded support, by peeling off the largest exponential in the pairing with any orthogonal vector. Thus \(PL=0\). It follows that \(P M_g U=U K M_f\) on all inputs. Iteration starting at 1 proves all positive-gap words. Conversely full equality obviously implies the tests.

If \(P\) is injective then \(L=0\), so \(U f^j=g^j\) for all \(j\). The bounded scalar laws must agree and a purely atomic competitor is impossible. With a nontrivial kernel (ES1) tests exactly the first propagation of the multiplier defect. It cannot force \(L=0\) in general. For the generic source the full equality still forces exponential spatial growth. For instance at a nonnegative step the orders four, five and six with all equal gaps in \(\{2^{2^j}:j\ge1\}\) suffice to exclude every finite-dimensional separated bounded-jump competitor. No condition on the size of the omitted gaps enters.

## 4. An equivalent scalar statement with a prescribed schedule but no average

One may replace the sixth average by equality on an arbitrary unbounded sequence of the same parity class. Conversely a finite list of equal-gap words of **any** orders never excludes all finite models without geometric restrictions, by [finite positive interpolation](../reconstruction_20261226/time_moments.md). The infinite sparse schedule in ES is different from [W+](finite_witness.md), which provides robust finite exclusions at a prescribed finite dimension and jump length and allows unequal waits within each observation.

## 5. A finite and stable sparse-delay exclusion

**Theorem ESF.** Fix a generic source as above, an arbitrary infinite set of allowed positive delays, \(a>0\), \(J<\infty\), \(n<\infty\) and a common bound \(B\) on the absolute values of the competitors' normalized eigenprobes. For positive semidefinite competitors there is a finite subset of those delays and a tolerance \(\epsilon>0\) such that **only equal-gap scalar observations of orders four, five and six** at this finite subset exclude every reversible atomic competitor in \(\mathbb R^n\) with separation \(a\) and jump length at most \(J\). In fact, equality of the observed eigenmultiplier may be replaced with an error less than \(\epsilon\) in \(\|Pg-\eta g\|_2\) if the mean and second moment are fixed. For arbitrary signed spectra use an unbounded set of even delays and one odd fourth measurement. No spectral margin or lower mass bound is required.

**Proof.** If no such finite exclusion exists, take a sequence of competing laws with errors approaching zero on successively longer prefixes and, if allowed, on the eigenrelation. Their complete noncommutative moments in \(P,M_g\) at 1, including arbitrary repeated multiplications, admit a joint convergent subsequence by countability and the common bounds. On the real span of formal words quotient by the limiting Gram radical and complete. Left multiplication by the two letters gives a self-adjoint contraction \(P_\infty\) and self-adjoint \(M_\infty\) of norm at most \(B\). Indeed the corresponding norm inequalities and symmetries hold on every polynomial vector before taking limits. Positivity of the step passes as well when assumed. The empty vector \(e\) is a unit fixed by the step. The vector \(g_\infty=M_\infty e\) has norm one and \(P_\infty g_\infty=\eta g_\infty\).

The proof of ES uses only these Hilbert-space identities, with \(M_\infty^2e\) in place of \(g^2\) and \(M_\infty\) in place of \(M_g\). In particular its projection to the stationary space has norm one by the fourth sequence and inner product one with \(e\). Thus the limiting word data agree with all positive-gap words. The finitely many tests of [W](finite_witness.md) for the fixed spatial class must then pass eventually, contradicting the packing bound. No geometry is attributed to the limiting Hilbert space. Only the actual candidate laws in the sequence face the finite packing test. \(\square\)

The uniform bound \(B\) is used for the compactness of the moment arrays of **unmeasured** words. The removal of that bound in W+ uses nonequal delays and does not by itself remove it here.
