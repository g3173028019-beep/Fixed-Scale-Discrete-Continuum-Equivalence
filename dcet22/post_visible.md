# The packet criterion with invisible fibers

## 1. Result

Use the nonconstant complete smooth heat band, with maximum gradient rank \(e\ge1\) and transverse drift identity (TV1) of [TV](post_transverse.md). The ambient dimension \(d\) is arbitrary. We no longer assume bounded reached energy multiplicities.

**Theorem VP.** Subject to (TV1), the reduced criterion of [DMP](dual_review_mp.md) holds verbatim for bounded individual transition ranks. It retains the two-step spanning test, sparse dyadic Parseval frames and both congruences in (MP1). More generally [PX](post_paths.md) holds under its stated short-path expansion and growth hypotheses with the full-rank assumption replaced by (TV1). The conclusion in either case is exact existence in some finite dimension at freely chosen high-rank times.

Under the overlap and frame assumptions of either test,
\[
         V_R\subset W_{\lceil CR\rceil}\quad(R\ge1),\qquad
         W_k\subset V_{C(1+k)},\qquad
         \dim W_k\asymp(1+k)^e .                                 \tag{VP1}
\]
Here \(V_R\) is the reached cutoff at Laplace eigenvalue \(R^2\). In particular the minimal finite cardinality through order \(N\) at positive times bounded below is comparable to \(N^e\). Every all-order high-rank comparison has \(n\ge e+1\). No matching upper integer is asserted at unbounded multiplicity. At bounded multiplicity the answer is already (TV2).

## 2. Which regularity is actually available?

Start with bounded overlap of the feature spaces and the packet frames from either test, or with a successful high-rank comparison. In the latter case the same overlap and frame support bounds follow by the interpolation and bounded reuse argument of MP and PX. This implication uses no gradient-rank restriction. One can initially choose arbitrary orthonormal bases of the feature spaces. Such a choice has only the effect of multiplying support bounds by a fixed factor. The formal relation tests for necessity are then performed anew in the specified bases after their construction. This avoids circularity in the choice of scalar graph.

Project the packet frames to each separate level. This gives a Parseval family on that level. Each member has a bounded number of active feature indices, since different levels use disjoint feature lists. Its image under an original letter is a sum of boundedly many vectors in single opposite feature spaces, by the expansion in question. Each subsequent fixed multiplication uses boundedly many features by overlap. Energy projections and the generator preserve these sums of pure-energy spaces. Consequently every fixed gradient expression has bounded output energy count on our Parseval vectors. This verifies exactly the hypothesis of [H](../dcet21/lead_horizontal.md), even for \(e<d\). There is no need here for the full-dimensional spanning theorem SV. For sufficiency, the initial assumption of sparse packet frames can equivalently be imposed in any preliminary choice of bases as well as in the final test. For necessity, projecting the original rows gives these frames before any geometric construction.

By H and [TR](../dcet21/lead_transverse.md), the gradient expressions are locally algebraic analytic functions of the transverse coordinates \(u\) where the independent minor is nonzero. All original finite differential words on the unit are global fractions of gradient expressions on the regular locus with the specified drift denominator nonzero. Shrink the locus as necessary to avoid the finitely many coefficient denominators. Put
\[
              A=(\Gamma(u_i,u_j)),\qquad a=\det A.
\]
On it the only additional germs needed to generate all these words by the chain rule are the original letters, \(A\), and \(L u_i\), the latter supplied by (TV1). Each word output has a single formula in these data and their transverse derivatives. Higher derivatives introduce no additional independent branches because implicit differentiation preserves the finite algebraic field.

## 3. A patch visible to every reached eigenvector

To replace the global finite cover used in [SC](lead_scale.md), choose the finite list \(\mathcal B\) consisting of the original letters, \(A_{ij}\), and the numerators \(c_i\) and denominator \(b\) in (TV1). For each entry \(h\) choose a nonzero polynomial identity \(P_h(u,h)=0\) with \(\partial_h P_h(u,h)\) not identically zero. This is possible by algebraicity on a regular chart and characteristic zero. Clearing denominators gives a gradient expression vanishing on that chart, hence globally by finite spectral support and unique continuation. Select \(o\) where \(ab\prod_h \partial_h P_h\ne0\), using the nonvanishing almost everywhere of the finitely many factors. Take \(F\) to be \(u\), the list \(\mathcal B\) and \(a\).

Near the value \(F(o)\), every \(h\in\mathcal B\) is the **same** analytic function of \(u\) on the whole preimage, by the implicit function theorem with simple root at the chosen value. The preimage can contain infinitely many points in an individual fiber. This conclusion does not involve a bound on their number. Since \(a,b\) remain nonzero, \(L\) on functions of \(u\) has a single analytic expression there:
\[
                 L_{\rm tr}=-A_{ij}\partial_i\partial_j
                                         +(c_i/b)\partial_i .
\]
Every differential word on the unit therefore uses the same local branch on this preimage. The usual finite spectral isolation shows that each reached eigenvector is a finite linear combination of these words. Thus the same branch property holds for every reached eigenvector, with a neighborhood independent of the vector.

Take a small open product box about \(o\) contained in that preimage, and its transverse coordinate box \(B\). For any real reached eigenfunction \(f\) of frequency \(\sqrt\lambda\le R\), normalized globally, its local transverse representative \(\varphi\) obeys \(\|\varphi\|_{L^2(B)}\le C\) by integration over the other coordinates on this box. The function \(\cosh(\sqrt\lambda\,t)\varphi(u)\) satisfies the fixed analytic elliptic equation
\[
                         (\partial_t^2-L_{\rm tr})v=0
\]
on \(B\times(-1,1)\), and has norm \(O(e^R)\) there. It extends near the chosen center to a complex polydisk of fixed radius with supremum at most \(Ce^R\) on a smaller polydisk.

For clarity, the uniform local extension estimate follows already from qualitative [analytic elliptic regularity, Morrey–Nirenberg](https://sites.math.northwestern.edu/~zelditch/Eigenfunction.pdf#page=355). The \(L^2\) space of distributional solutions on the fixed box is complete. For positive integers \(m\), consider the subset where all Taylor coefficients at the fixed center have modulus at most \(m^{1+|\alpha|}\). Each subset is closed by interior elliptic estimates of every fixed order, and their union is the space by analyticity. One has nonempty interior by Baire. Subtract two elements of that ball and rescale to bound every coefficient on the unit ball by \(C m^{1+|\alpha|}\). This gives the uniform smaller holomorphic polydisk. Equality to the original solution on its real part follows by the analytic identity theorem. In particular the same estimate holds after taking \(t=0\).

Finally the normalized \(f\) has squared mass at least \(e^{-C_U R}\) on any fixed open neighborhood \(U\) of \(o\) by the [spectral inequality of Burq and Moyano, (1.6)](https://arxiv.org/pdf/1912.07402#page=3) on the original smooth manifold. No analytic assumption on its unmeasured directions is needed.

## 4. Frequency and realization

Take an open preimage of a sufficiently small neighborhood of \(F(o)\) for the set called \(D\) in SC §2. The Taylor polynomial of \(\varphi\) on its common polydisk approximates \(f\) on this entire set at error \(e^{CR-\gamma m}\) in degree \(m\). Outside the set the weight \(1-\epsilon|F-F(o)|^2\), with \(\epsilon\) small and fixed, is bounded above by a constant strictly below one. All its entries are gradient expressions. The localization proof of SC §2 applies, giving \(V_R\subset W_{\lceil C R\rceil}\) with \(e\) visible variables. In the reverse direction interpolate each projected path from an individual feature input at bounded differential cost per step, as in SC §3 or PX §2. This uses bounded overlap and fixed path lengths, never the total number of possible outputs from a whole level. The same finite algebraic basis and denominator calculation as in TV §2 puts \(W_k\) in a coordinate space of dimension \(O((1+k)^e)\) and gives the upper frequency bound using [QV §6](uv_ore.md). Coordinate monomials give the reverse dimension estimate. Thus (VP1) holds. The two cutoff inclusions give comparability of adjacent energies as in SC and of endpoints of the short paths as in PX.

For clarity on ordering the hypotheses, the bounded-overlap graph has a controlled scalar refinement under the preliminary Parseval assumption of Section 2. The differential operator count in \(e\) variables on solutions of a single equation \(L_{\rm tr}v=\lambda v\) is \(O((1+k)^{2e-1})\) by the normal reduction of TR. The interpolation argument on the individual feature spaces, the bounded-rank cost of their support projections and the coloring used in PX now give the polynomial path count. Apply AM and O7 exactly as there. These are the required graph addresses for the final paired bases. The sparse frames imply the preliminary frame hypothesis independently of those bases by the bounded support change noted in Section 2.

All remaining steps of MP and PX are finite-dimensional packet estimates, local assembly and the signed-to-positive result US, with no full-rank requirement. Polynomial counts at a given height follow already from ambient Weyl and coloring. The uniform arity and heat weights use the just established frequency comparison and the same dyadic partition. In particular no form of Weyl asymptotics on the space of fibers is needed. This proves VP. The cardinality and strict dimension consequences are [DZ](depth_size.md), [DF](depth_lower.md) and (VP1). \(\square\)

This extension combines the two reviewed constructions through the common regular branch. Its distinct additional step is the uniform transverse continuation and single formula on the full preimage in Section 3. The [independent review of VP](review_vp.md) checks the regular branch and continuation estimates.
