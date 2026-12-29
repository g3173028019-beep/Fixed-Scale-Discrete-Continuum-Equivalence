# Dimension tests in the presence of invisible fibers

## 1. Effective rank and the drift

Use the setting of [H](lead_horizontal.md), with \(e=\max\dim E_x\) the maximum differential rank of the gradient algebra \(\mathcal A\) on the \(d\)-manifold, and \(1\le e\le d\). Write \(e_0\) for the maximum differential rank of the original letter tuple. Choose \(u_1,\ldots,u_e\in\mathcal A\) with independent differentials somewhere. Define \(A_{ij}=\Gamma(u_i,u_j)\), \(a=\det A\). The following hypothesis concerns only the smooth side.

**Transverse drift hypothesis.** On \(\{a>0\}\), each \(Lu_i\) is a quotient of members of \(\mathcal A\), with a common denominator not vanishing identically on \(M\). Require the cross-multiplied identities everywhere on that set. Equivalently in the applications below one may require the quotient formulas to hold almost everywhere on \(M\). Under the frame assumption every nonzero denominator from \(\mathcal A\) vanishes only on a null set.

When \(e=e_0\) take \(u_i\) among the original letters, so the hypothesis follows immediately from the eigenfunction equations. When \(e=d\) take the gradient coordinates of [V](lead_valence.md) and use its cometric formula. When \(e_0<e<d\) it is a genuine extra condition. The four-torus extension in [IC7](../dcet2/review_immersions.md) has a Laplacian drift invisible to the gradient expressions, illustrating the distinction. No admissibility claim for that example is needed here.

**Theorem TR.** Under the transverse drift hypothesis and the Parseval frame assumption of H, the reached space is exactly \(L^2(\sigma(\mathcal A))\), with positive reached kernel on every compact positive time interval. Under the stronger one-step hypothesis \(B<\infty\) in V1 we have
\[
  \sup_\lambda\dim\operatorname{span}\{\text{projected path operators from }
                      H_\lambda\text{ through }k\}
                          \le C(1+k)^{2e-1},\qquad
                    D_0(k)\asymp(1+k)^e.                        \tag{TR1}
\]
Consequently finite one-step valence suffices for a common all-order comparison on every compact positive time interval in some finite dimension, with no bound on multiplicities. For uniformly bounded reached multiplicities it is also necessary for either high-rank minimum and
\[
      \max(e+1,\lceil\delta\rceil)\le n_*
                    \le \lfloor\delta\rfloor+1\le 2e .            \tag{TR2}
\]
Here \(\delta\) counts actual projected orbit growth as in [AM](../dcet2/audit_multiplicity.md). The conditions for (TR2) concern the least dimension for one fixed infinite subset inside such an interval, or the least dimension admitting some finite list of rational rank above that dimension. In particular the interval can be prescribed before the test. Neither a regular global quotient nor a weight on one is specified.

## 2. Proof

Every global differential word on the unit in \(L,M_p\) is a finite spectral sum, and those words span all reached eigenspaces algebraically, by V §2. That part of the proof uses no rank condition. On a local product patch with first coordinates \(u_i\), all members of \(\mathcal A\) depend only on these coordinates. By H their germs on the transverse ball are Nash. In particular,
\[
    \partial_i v=\sum_j(A^{-1})_{ij}\Gamma(u_j,v),\qquad
    Lv=-\sum_{ij} A_{ij}\partial_i\partial_j v+
                                  \sum_i (Lu_i)\partial_i v       \tag{TR3}
\]
for a smooth function of the transverse variables. The second identity follows from the Laplace chain rule, including all effects of the remaining coordinates in \(Lu_i\). Its coefficients are fractions in \(\mathcal A\). The first identity and quotient rule show that every operation in (TR3) preserves the algebra localized by the determinant and the chosen common denominator. Therefore every reached eigenfunction has a single global fraction formula on their nonvanishing set. Conversely the reached space contains \(\mathcal A\). Density and the monotone class theorem give the identification as in V. Positivity follows by conditional expectation.

For (TR1), choose any small transverse ball in the nonvanishing locus. The field generated over \(\mathbb R(u)\) by the cometric, the letters, and the finitely many drift coefficients there is finite algebraic and stable under derivations. Use the same filtration as V §4 with \(e\) variables. The equation \(Lv=\lambda v\) on \(H_\lambda\) eliminates \(\partial_e^2\). This leaves \(O((1+k)^{e-1})\) normal derivative indices and coefficients of dimension \(O((1+k)^e)\) in words of length \(O(k)\). The transverse ball detects the restrictions of the vectors and maps under consideration since their outputs are finite spectral sums and unique continuation applies on the ambient manifold. Interpolation on the at most \(B\) output energies per input gives (TR1). On the unit only the order-zero coefficients survive and coordinate monomials give the lower bound exactly as in V. Theorems [HB](hom_blocks.md) and AM now supply the upper statements. The row interpolation of [C](../dcet2/lead_cost.md) gives unit recovery at bounded cost, and [S4](../dcet2/lead_spectral.md) forces the strict lower bound. With bounded multiplicity the first-step valence obstruction is the one in V.

## 3. Resolutions and an operational test of the hypothesis

The same replacement of \(d\) by \(e\) applies in [UB](unbounded.md) under the transverse drift hypothesis. A bounded-valence resolution supplies the frames of H by its square-root rows, since each fixed gradient expression is a bounded-length differential word combination. The proof of UB10 then invokes only normal reduction, (TR3) and bounded-length interpolation, giving exponent \(2e-1\). Coloring, normalization, the lifting through the redundant high spaces, and placement are unchanged. Necessity under fractional rank detection uses no full-rank point. For uniformly bounded resolution ranks the dimension bounds use the actual resolved exponent and (TR2). In particular at \(e=1\) these bounds agree even if the source dimension is arbitrarily large. [GR](geo_rank.md) independently removes the resolution hypothesis at rank one.

The drift condition itself is intrinsic whenever tested by global multiplication identities. All \(u_i\) are constructed on the smooth reached domain by the double commutator. The identities \(b Lu_i=c_i\) with \(b,c_i\in\mathcal A\) are identities of vectors obtained from that domain. They can be tested using the recovered norm. The denominator condition is \(\|b\|>0\). In the presence of finite spectral support for all differential words, validity on any nonempty open patch already gives the global identity by unique continuation, since the products on the left are applications of finite differential words. This is an existential algebraic test, with no stated degree cap.
