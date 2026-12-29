# Review of FA, AI and HD, with a compactness consequence

I found no blocking defect in [FA](focus_rank_smooth_amplitudes.md), [AI and AI-R](focus_rank_smooth_interpolation.md), or [HD, HD-O and HD-F](focus_rank_smooth_defect.md). Sections 1–3 record the scope of the conclusions and checks on their proofs. Section 4 gives an arithmetic-free consequence of HD on residual sets chosen for prescribed clock lists. Section 5 gives an additional obstruction to compact hidden discrepancy **without a transition floor**, by replacing the point test of HD-F with a test between separated annuli.

## 1. Amplitude example FA

* The list is fixed, finite and positive, with rational rank exactly two. The two half-generators need not be members of it. The simplex reduction and the final adjoint products in [MD](mixed_device.md) preserve the common stationary law and cutoff, and do not use hidden commutation. The construction varies with the list. A uniform inverse spacing condition on the generators is unnecessary.
* The additional packets of degree \(b\) number \(b+1\) per prescribed vector, so the score \(b^2\) has linear cumulative count. The estimate on the moving rows is the active restriction of (MD4), not a bound on every row of a unitary completion. In applying it to a packet one can restore the already ended columns in that packet, since they vanish on the active rows. For a fixed degree the sum of absolute monomial coefficients times their evaluation factors is bounded at every contributing coordinate by (D12) of [the radial device](mixed_device_radial.md). Thus summing first in the monomial index and applying Cauchy–Schwarz to the row entries against the absolute input coordinates gives the claimed bound without a hidden multiplicity loss. Nonzero contributions with large \(y=u'/q\) require \(b\gtrsim\sqrt y\). The factor \(b\sqrt{1+m+y}\) pays for \(y+\sqrt m+\ell\), leaving an exponentially summable degree tail. The constant term is handled separately on a bounded prefix.
* The unfolded row and the two coordinates for the radial traversal, together with the angular coordinate, give dimension four. Conditional labels in [FE, Section 7](five_max.md) are orthonormal in each cell. Consequently terminal mass on a union of whole cells cannot be cancelled by other labels inside those cells. Bessel's bound on the first \(\lfloor\delta N/4\rfloor\) terminal rows discards at most \(\delta N/2\) columns of the \(N\) under consideration. The remaining fixed low and primary modes cost \(o(N)\). With \(N\asymp X^2\), the exterior cells have total probability at most \(C e^{-c_\delta X^2}\), and Hölder yields the lower exponent \((1/2-1/p)c_\delta X^2\) up to a bounded additive loss in the logarithm. This also proves failure of (T3) on every set of positive lower density, since one can choose \(\delta\) smaller than that density.
* The optional nonzero-label variant is compatible with the finite cubature. For a positive-energy eigenfunction any level set of positive volume has a density point where the function minus the level vanishes to infinite order, since a first nonzero Taylor term would exclude a positive cone of nearby points from the set. The eigenfunction equation forces the level to be zero there, and strong unique continuation excludes that case. The deleted level sets are therefore null. The claimed interior convex-hull argument permits the remaining cubature points. This is an optional choice for one specified eigenprobe.
* With a noncyclic square the full-space isometry is part of the example. Only its restriction to the reached space is forced by the observations. In particular FA on a source with few active eigenvalues does not disprove a stronger estimate for those particular sparse directions. In the cyclic case the example concerns the intrinsic pair embedding itself.

## 2. Automatic finite moments AI

The argument needs a bounded starting column in the measured image. Under the stated hypotheses all nonempty propagated squares have that bound by the Markov contraction. The unpropagated \(g^2\) may have a joint zero-multiplier component and must not be silently substituted for \(Uf^2\).

For each target energy the cofactor calculation uses gaps from that target only. In (AI3) one exceptional near-integer distance per second-index row is charged to \(\Omega(H)\). The ordered remaining distances have a factorial product lower bound. In (AI4) the normalized determinant comparison in [JI](five_joint_filters.md) costs \(e^{O(XH)}\), since both the interlacing displacement and the isolated exponent have that scale. The remaining factorial term after division by \((XH)^{N-1}\) is \(e^{O(N)}\) by \(N\le C XH\). Ordinary consecutive multiples of one step replace this cost by \(e^{O(XN)}\). Taking the smaller bound gives (AI2), including for irrational ratios with very large \(\Omega\).

After removing the lower levels, interpolation between the \(L^2\) and \(L^\infty\) difference bounds gives decay exponent
\[
              (2/p)(X-\lambda)-(1-2/p)\lambda
                            =2X/p-\lambda=2+\lambda .
\]
This proves the finite-\(p\) conclusion for every fixed \(p>2\). Smaller finite moments follow on a probability space. The consecutive-multiple proof requires only one step, hence also applies to commensurable lists. The conclusion is for the single recovered direction at each active energy. No assertion follows about every vector of an unobserved multiplicity space or the essential supremum of these recovered directions.

I checked the cited [Zelditch Weyl estimate, equation (37)](https://sites.math.northwestern.edu/~zelditch/CDMNov22.pdf#page=15). The parameter there is frequency. Passing to energy gives remainder \(O(X^{3/2})\) in dimension four. The layer-cake integral over \(|\mu-\lambda|<Xe^{-s}\) therefore gives (AI5), with the upper endpoint \(\log X+G_\lambda\). The quadratic upper estimate additionally requires the stated gap and coefficient hypotheses and \(\Omega(m)=O(m)\). The cubic alternative dispenses with this arithmetic hypothesis but retains the assumptions on gaps and coefficients. Sparsity \(N(X)=o(X^2)\) alone does not justify a subquadratic estimate. The little-oh sentence after (AI6) should retain explicitly the same arithmetic hypothesis, or another estimate implying \(H\Omega(H)=o(X^2)\), unless the one-clock alternative already gives the desired rate.

For AI-R, the positive moments determine the spectral measure of \(g^2\) off multiplier zero, by approximating continuous functions vanishing there. The possible excess mass \(b\) at zero has coefficient \(2-8a<0\) for small fractional times. The linear term of the remaining fourth increment is \(8t\lambda_f m_4-6t(4\lambda_f m_4/3)=0\), and the second increment has a strictly positive linear term. Cauchy–Schwarz and countable support give the contradiction as stated. The root conclusion uses \(Q^2=|Q^m|^{2/m}\) for self-adjoint \(Q\) on the same stationary space. It makes no assertion about arbitrary nonreversible roots.

## 3. Hidden discrepancy HD

The two steps must have irrational ratio in (H6). All \(N^2\) distinct nodes are positive. The row spacing product has logarithmic cost \(O_\xi(N^2+N\Omega(N))\), with no such cost when all node values vanish. The estimate follows after scalar pairing, bounded division by the finite Blaschke product and taking the supremum over unit vectors. The telescoping order in (H8) is correct without commutation. The support bound uses the squares of the two steps, so each letter there costs two original graph edges. Truncation before using the node zeros is essential. The loss on the discarded part is added only after holomorphic interpolation.

For \(N=\lfloor N_R/2\rfloor\), the synthetic exponent \(s\) ranges between constant multiples of \(R^{1-\beta_+}\) and \(R^{1-\beta_-}\). Thus \(s=o(N)\), \(Ns\gtrsim C_0 R\log\log R\), \(N=o(D)\) and \(N_R^2/(R\log\log R)\to\infty\). These are precisely the inequalities needed in (H10). For a supplementary space of dimension less than \(\ell/2\), orthogonal projection onto the sum and then the quotient by the local rows gives an input kernel of dimension at least \(\ell/2\). Conditioning of the two subspaces never enters. If the supplementary space is infinite dimensional the exact dimension claim is already satisfied.

One may simplify the last dependence step by translating the approximating columns themselves. There are \(\ell'\binom{D+2}{2}>|B_{2D}|\) translates, so a nonzero real polynomial vector of degrees at most \(D\) annihilates them. Irrationality, Rolle's theorem and normalization bound the total variation polynomially in \(R\). The disjoint windows of (MA3) dominate this polynomial times \(e^{2R^{1/4}}\). The resulting singular-value contradiction is unchanged.

In (H5) the index has order \(R^{1-\beta_+}\log R/\log\log R\). For \(\Omega(N_R)=O(N_R)\), the exponent is \(O(R^{2\beta_+}(\log\log R)^2)\), giving precisely the strict test \(\beta_+<(2+\delta)/(4+\delta)\). In (H13) the corresponding test is \(2\beta_+<1+\delta\). Neither argument as written implies a Gaussian exclusion at exponent exactly two for \(C\), or an exponential exclusion at exponent exactly one for \(T_\rho\). The \(T_\rho\) domain is a Hilbert direct sum and the \(\rho^{-2N}\sqrt{2N}\) cost is absorbed by the same exponent.

HD-F uses the support graph of the squared steps and a floor on both original kernels. In the orthonormal coordinate basis each positive squared entry is at least \(\epsilon^2\). The suffix in (H12) has its original order, hence still has finite propagation. The opposite-side Blaschke product at \(s_W\) is bounded by \(e^{-c_\xi D^2}\) since the sum of the nodes is of order \(D^3\) and \(s_W=O_\xi(D)\). This proves the asserted uniform failure of compactness on infinite components. To apply it everywhere using a gapped step, choose that step in the pair. Its connected support has at most two even-walk classes, both infinite if it splits, by local finiteness. The additional squared edges cannot create a finite component.

## 4. Arithmetic caveat and a fixed-list strengthening

The exact dimension estimate (H4) is simultaneous in the independent pairs on the residual set of [MA](lead_mixed.md). The rate statements derived from (H5) and (H13) on that set should keep their arithmetic qualification. There is an unconditional variant for **each prescribed countable collection of finite lists**, with the residual set allowed to depend on the collection.

For each independent ratio \(\xi\) in this collection and each of a countable sequence of admissible \(\beta_+\downarrow1/2\), choose reduced approximants \(p/q\) to \(\xi\) of error \(<q^{-2}\) and restrict the MA construction to
\[
                   R_q=\left\lfloor
                        q^{1/\beta_+}/(\log q)^2\right\rfloor .
\]
For any fixed comparison constant \(C_0\), \(N_{R_q}=o(q)\) and \(\log N_{R_q}\sim\log q\). For \(1\le j\le N_{R_q}\) the distance of \(j\xi\) from the integers is at least \(1/q-j/q^2\ge1/(2q)\) eventually. Thus \(\Omega(N_{R_q})=O(\log N_{R_q})\) on this subsequence even for very well approximable ratios. No advance choice of \(C_0\) is necessary.

The simultaneous input and output construction in MA and [MV](mixed_volume.md) gives density along any prescribed unbounded subsequence, since the initial approximants are available at every sufficiently large scale and the packet step then applies. Intersect the resulting residual sets over this countable family of ratios and exponents, choosing any admissible \(\beta_-<\beta_+\) for each. The same full simple Morse neighborhood can be used, as its construction in MV Section 2 precedes the scale choices. The contradictions to \(s_j(C)\le C'e^{-c' j^{2+\delta}}\) and \(s_j(T_\rho)\le C'e^{-c' j^{1+\delta}}\) now hold for every \(\delta>0\) for the prescribed pairs, without any arithmetic restriction. This argument alone does not give a common residual set for uncountably many exceptionally approximable ratios.

## 5. Compact discrepancy forces all stationary exponential moments

**Proposition HC.** Let \(P_1,P_2\) be countable reversible Markov steps with a common strictly positive stationary probability law. Let \(\xi>0\) be irrational and put
\[
                 A=P_1^2,\qquad B=P_2^2,\qquad C=B-A^\xi .
\]
Assume \(C\) compact on \(L^2(\pi)\) and at least one of these two steps has an upper spectral gap off constants. In the union support graph, from any fixed center \(o\),
\[
             \pi(B_R(o)^c)=O_b(e^{-bR})\qquad\text{for every }b>0 .
                                                                    \tag{HC1}
\]
One may enlarge the graph by any additional steps. There is no degree bound, probability floor or assumption on the hidden commutator. The proof uses uniform approximation on annular inputs and does not require a smooth comparison.

**Proof.** Write \(d(x)\) for graph distance from the center and \(\chi_{>r}\) for the exterior projection. The gapped step has a connected support graph, since any nontrivial invariant component would produce a nonconstant fixed vector. Therefore \(\chi_{>r}\to0\) strongly, and compactness gives
\[
                           \|C\chi_{>r}\|\longrightarrow0 .       \tag{HC2}
\]
Fix \(0<\delta<1/2\), take a large integer \(D\), and set \(h=\lfloor\delta D\rfloor\). For \(R>D\) define
\[
           J_R={\bf1}_{\{R-D<d(x)\le R-h\}},\qquad
           F_R(z)=\chi_{>R-1} A^z J_R,\quad \Re z>0 .
\]
This operator-valued function is holomorphic of norm at most one. All scalar pairings have the same estimates. Put \(N=\lfloor c_\xi h\rfloor\), choosing \(c_\xi>0\) sufficiently small that
\[
             8N<h-1,\qquad
             2(1+\xi)N\le \tfrac14\min(1,\xi)h
\]
for all large \(D\). At each node \(a=j+\xi k,\ N\le j,k<2N\), the word \(B^k A^j\) gives zero between these two projections by propagation. Replace its \(B\)'s by \(A^\xi\) from left to right. In each error term the suffix to the right of \(C\) still consists of original letters. It acts on \(J_R\) into the exterior of \(R-D-8N\). All other factors are contractions. Hence
\[
                  \|F_R(a)\|\le 2N\|C\chi_{>R-D-8N}\| .          \tag{HC3}
\]

Let \(P\) be either gapped member of the pair. We claim that for \(D\) sufficiently large and then all \(R\) sufficiently large depending on \(D,\delta\),
\[
             \max_{0\le l\le D}\|\chi_{>R}P^l J_R\|
                                   \le e^{-c_{\xi,\delta}D^2}.  \tag{HC4}
\]
For \(l\le h\) the left block vanishes. Otherwise put \(j_0=\lfloor l/2\rfloor\). For \(P=P_1\) set \(s=j_0\), and for \(P=P_2\) set \(s=\xi j_0\). In both cases
\[
       \tfrac12\min(1,\xi)h\le s\le \tfrac12\max(1,\xi)D .
\]
This point is to the right of every node. As in HD-F, the finite Blaschke product has modulus at \(s\) at most
\[
              \exp\left(-2\sum_{a\in\mathcal A_N}a/s\right)
                      \le\exp(-c_\xi' N^3/D)
                      \le\exp(-c_{\xi,\delta}'D^2).
\]
Subtracting the finite cardinal interpolant as in (H6), now using (HC3), bounds \(\|F_R(s)\|\) by this last exponential plus
\(C_{\xi,D}\|C\chi_{>R-D-8N}\|\). The constant is finite by irrationality. For \(P=P_2\), replacing \(B^{j_0}\) by \(A^{\xi j_0}\) in the even part incurs a further error at most \(D\|C\chi_{>R-2D-8N}\|\), by the same suffix argument. For odd \(l\) use \(\chi_{>R}P=\chi_{>R}P\chi_{>R-1}\). For fixed \(D,\delta\) all additional errors tend to zero as \(R\to\infty\), by (HC2). This proves (HC4) with a decreased exponent constant. The order of the two choices is important when \(\xi\) has extremely close rational approximants.

Let \(Q=(I+P)/2\), and choose \(0<\rho<1\) bounding its norm on the complement of constants. Put \(u_R=\sqrt{\pi(d>R)}\). The bound (HC4) holds for \(Q^D\) by convexity. In the stationary identity \({\bf1}=Q^D{\bf1}\), the part from \(d\le R-D\) cannot reach \(d>R\). The annular part is bounded in exterior norm by \(e^{-c_{\xi,\delta}D^2}u_{R-D}\). On the remaining input \(\chi_{>R-h}{\bf1}\) split off its constant part \(u_{R-h}^2{\bf1}\). This gives
\[
           u_R\le u_{R-h}^2 u_R+\rho^D u_{R-h}
                               + e^{-c_{\xi,\delta}D^2}u_{R-D}.
\]
Since \(u_R\to0\), for all sufficiently large \(R\) we have
\[
              u_R\le 2\rho^D u_{R-h}
                              +2e^{-c_{\xi,\delta}D^2}u_{R-D}.  \tag{HC5}
\]
Given any \(a>0\), first choose \(\delta\) so small that \(a\delta<-\frac12\log\rho\). Then choose \(D\) so large that \(h\ge1\) and
\[
             2\rho^D e^{ah}+2e^{-c_{\xi,\delta}D^2+aD}<1 .
\]
Finally take the finite threshold in \(R\) from (HC5). Induction on integer radii gives \(\sup_R e^{aR}u_R<\infty\). This proves (HC1) and hence finiteness of all stationary exponential moments of distance. \(\square\)

**Corollary HC4.** For every prescribed finite list of positive times of rational rank two, take the smooth four-torus source of [EC3–EC4](mixed_endpoint_cubic.md). In any cubic comparison through five with bounded probe, the discrepancy \(P_2^2-(P_1^2)^{t_2/t_1}\) is noncompact for each independent pair containing a gapped step. For a complete-band comparison every pair of independent listed steps qualifies. No entry floor is needed. Under compact discrepancy the cubic volume ratio has infinite limsup by EC4. The argument gives no specified superlinear power in the exponent of the stationary tail, so by itself it does not imply a quartic lower bound.

Indeed (HC1) gives every exponential tail rate for the bounded \(P_tg^2\) and \(g^2\) in stationary \(L^2\). Use \(w=P_tg^2\) and zero finite-span summand in EC4. The union graph of all steps is an enlargement, which only decreases the tail. One may also use the metric of [TX](focus_rank_lower_exact.md) for the cubic contradiction. To see this, group the raw TR columns by the \(O(K^2)\) distinct outer sums. If the inner matrix \((K_s f^2)_s\) has fewer than \(c'K^4\) singular values above \(e^{-A K^4}\), truncate it there and then multiply by \(f\) and propagate for each outer sum. The assembled matrix has rank \(O(c'K^6)\) and error \(O(K)e^{-A K^4}\), contradicting (TR1) with \(S=K^4\) for sufficiently small \(c'\) and large \(A\). The inner matrix therefore supplies \(\gtrsim K^4\) mean-zero orthonormal directions at cost \(e^{O(K^4)}\) after losing at most one direction. Their high tails are negligible at the same (MA3) cut. With (HC1), the corresponding bounded lifts multiplied by \(g\) truncate at radius \(aK^4\) with error \(e^{-cK^4}\) for **any** fixed \(a>0\), by increasing the stationary tail rate. Formula (LP4) of [LP](focus_rank_lower.md) applies to this family by its proof. The lower bound \(\gtrsim K^4(aK^4)^2\) contradicts a cubic upper bound for sufficiently small \(a\).

HC4 asserts noncompactness of the full hidden discrepancy for these sources. It does not assert noncompactness of its observed image \(T_\rho\). The latter has the distinct lower estimate (H13).
