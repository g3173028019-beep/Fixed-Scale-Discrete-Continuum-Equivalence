# A finite observation test at rank one

**Verdict.** The criterion, pole resonance, global identification of the germs and sufficiency in [GR](geo_rank.md) pass. The necessity uses [H](lead_horizontal.md) in its stated high-rank range. The output is a genuine common model in two coordinates on compact positive time intervals. The exclusion for a prescribed finite list only addresses dimensions strictly below its rational rank. I give additional finite bounds. In particular, with degree cap \(b\ge1\) the entire criterion is determined by tensors through **\(16b\) observations** using just one step and integer gaps through **\(40b^2+2\)**. There is no input choice of transverse coordinate, profile, period, or rank-one chart. This is a recognition result for exact smooth records. It does not claim that a discrete model matching this finite sublist extends to all orders.

## 1. Audit of the local and global arguments

The normalized transverse coordinate on a regular patch exists because \(d f_1\ne0\) and every gradient-algebra element is locally a function of \(x=f_1\). Integrating \(dx/\sqrt{\Gamma(f_1,f_1)}\) gives the required unit covector, and differentiating its constant squared norm proves that the gradient curves are geodesics. In the sign convention \(L=-\operatorname{div}\nabla\), the coefficient of the first derivative in the arclength equation is \(Lt=-B\), and the drift in the \(x\) equation is \(Lx=\lambda_1 x\). Both signs agree with GR2–GR3.

The rank-one hypothesis alone does not make an arbitrary smooth function of the transverse parameter algebraic. The input for the cyclic frequency argument is H, which supplies both finite trigonometric sums along horizontal geodesics and the algebraic dependence of \(f,\Gamma(f,f)\). On a regular transverse arc \(\Gamma(f,f)=(Df)^2\). Exponential independence for the additive frequency basis transfers this relation to \(P,(DP)^2\) in the Laurent algebra. If the frequency rank were at least two, the centrally symmetric full-dimensional support hull would have zero in its interior. For adjacent support points \(a,c\) on an exposed edge with \(a\) an endpoint, only their two orderings sum to \(a+c\). Their wedge is nonzero, since the supporting hyperplane does not contain zero. The coefficient of the logarithmic wedge in GR is consequently nonzero, contradicting dependence. The one frequency lattice obtained suffices on all patches by the next argument.

GR4 can be written as one resultant. Put \(a=\deg F_1\), \(b=\max_i\deg F_i\), using the largest positive exponent of a real nonconstant Laurent polynomial, and \(G=(F_i,DF_i DF_j)\). Define
\[
 \mathcal S(X,\xi,W)=\operatorname{Res}_z
 \big(z^a(F_1(z)-X),\, z^{2b}\xi\cdot (W-G(z))\big).
                                                               \tag{AR1}
\]
Use nominal degrees \(2a,4b\), with zero padding permitted in the second polynomial. The root-product formula makes this a nonzero constant multiple of GR4, including at multiple roots of the first polynomial, since its leading coefficient and constant term are fixed nonzero numbers. Thus \(\deg_X\mathcal S\le4b\), \(\deg_W\mathcal S\le2a\), and its degree in \(\xi\) is \(2a\). The same bounds follow by expanding the Sylvester matrix determinant.

Vanishing of all the coefficients in \(\xi\) at \(X=f_1,W=(f_i,\Gamma(f_i,f_j))\) holds initially on one open chart in the necessity argument, since all the functions depend only on arclength there. A polynomial in gradient expressions is a finite spectral sum by high-rank row interpolation and double commutators, so the identities are global by unique continuation for the individual spectral components. This use of unique continuation is on the smooth source. It makes no regularity assumption on the support graph.

Conversely, suppose the coefficients of (AR1) vanish everywhere. Even the initial rank-one hypothesis can now be recovered. At a regular value of the Laurent polynomial away from \(0,\infty\), its finitely many inverse branches are analytic in a neighborhood of the value. The coefficient test says at least one branch gives the whole tuple \(W\), because a product of linear forms in \(\xi\) can be identically zero only if a factor is zero. Relative interiors of these finitely many closed equality sets cover a dense open subset of the chosen patch. On such an interior \(f_i\) and \(\Gamma(f_1,f_1)\) are functions of \(f_1\). Thus transverse arclength exists there without a rank assumption. The excluded set \(df_1=0\) and finitely many level sets have empty interior, by the eigen-equation and unique continuation. For a local branch \(\zeta(t)\), the identity \((df_1/dt)^2=(DF_1(\zeta(t)))^2\ne0\) implies \(\zeta(t)=c e^{\pm i\omega t}\). Comparing the extreme conjugate Fourier coefficients of the real function \(F_1(\zeta(t))\) gives \(|c|=1\), using \(a\ge1\). Translation and reversal of arclength are consequently the only adjustments needed. In particular every gradient expression is locally a function of that parameter on a dense open set. By continuity every pairwise gradient minor vanishes on the whole manifold. The nonconstant \(f_1\) forces maximum rank one.

## 2. Pole analysis and finite dimensionality

Write \(y=t-t_*\), \(P=-D^2-BD\), \(D=d/dy\) in the local variable. If \(B\) has order \(-q\) with \(q>1\), an input of nonzero order \(j\) has output of order \(j-q-1\), including negative \(j\). Finite-dimensionality of its iterate space prevents unbounded descent. The local constant of \(F_1\) cannot vanish by its eigen-equation. Subtracting that constant gives order \(q+1\), and \((DF_1)^2\), itself in the word space, has order \(2q\), impossible since \(q+1\nmid 2q\). This justifies the absence of higher poles.

At a simple pole, the assertion that even valuations give even power series in arclength requires the closure under \(Du\,Dv\). Choose \(u\) with \(u^{2a}=F_1-F_1(t_*)\) as in GR. If a germ \(g\) had an odd coefficient in \(u\), the stabilizer of \(g\) under the \(2a\)-th root rotations would have odd order \(a'\). The intermediate field would contain \(u^{a'}\). One needs no passage from formal convergence to analytic convergence here. Represent this element by a polynomial in \(g\) over \(\mathbb C((u^{2a}))\) and truncate the coefficients beyond the finite jet determining the leading nonzero term. This would give a fraction of the original algebra of odd valuation. Applying the resulting parity in \(u\) to \((DF_1)^2\) makes \(Du\) even in \(u\) by uniqueness of the local analytic square root with specified nonzero constant. Thus \(y(u)\) and \(u(y)\) are odd and the claimed parity is indeed in \(y\).

In the other case the descending odd orders terminate at \(1-\rho\), since \(0\) has the wrong parity and \(j(j-1+\rho)\) is the negative of the leading coefficient factor for \(P\). This entails \(\rho=2s\ne0\) integral and even. Gauging by \(G=\exp(\tfrac12\int B\,dy)\) adds \(s\) to all orders and gives the potential \(V=B'/2+B^2/4\). The two attained orders become \(s,1-s\), so the smaller one is \(-l\) and the larger \(l+1\), for \(l=\max(-s,s-1)\). A nonzero eigenfunction germ has one of these two orders.

The strongest necessity step is the existence of infinitely many energies carrying the lower order. For a lower-order germ \(u_0\) and a multiplier of positive even order \(2a\), \(Q^{ap}(f^pu_0)\) has order exactly \(-l\). At every intermediate positive decrement the leading coefficient is nonzero, since the larger indicial root has opposite parity. No lower power of \(Q\) reaches order \(-l\). Therefore any proposed finite annihilator of all the lower-order eigenvalues, multiplied up to a monic polynomial of degree \(ap\), would leave the same lower-order term. All eigenvectors in its output would have higher order, a contradiction. This uses algebraic spectral decomposability of each smooth word and the local gauge, without any global single-valued choice of \(G\).

The denominator \(j(2l+1-j)\) is positive strictly between \(0\) and \(2l+1\). Consequently in the resonant numerator, if the first nonzero odd step is \(2h+1\), the coefficient of \(\lambda^{l-h}\) is \(-v_{2h-1}\) times a strictly positive rational number. All paths attaining this exponent have only size-two steps besides that one odd step. Positivity of this rational number prevents cancellation for complex pole coefficients just as for real ones. The resonant polynomial vanishes at infinitely many energies, proving the odd-coefficient conditions including \(v_{-1}=0\). For \(l=0\) it is simply the equation \(v_{-1}=0\). Multiplication by each \(F_i\) preserves the normalized odd-jet restrictions by applying it to a germ beginning at \(-l\) and dividing by the remaining unit series.

Conversely, under Test B, at the first kind of pole \(B\) is odd and even analytic germs stay even and analytic. At the second kind the space of allowed Laurent germs \(y^{-l}a(y)\) is invariant. The two indicial zeros eliminate the unwanted leading terms of the even and odd sequences respectively. Multiplication by the regular part of the potential does not produce a forbidden odd term, and the \(y^{-1}\) coefficient vanishes. The gauge itself is in this space by \(QG=0\). Undoing the gauge permits a word pole of order at most \(l+s\), equal to zero for \(s\le-1\) and \(2s-1\) for \(s\ge1\). This distinction allows meromorphic words off the real observation patches.

The bounds at zero and infinity are consistent. For \(\deg F_1=a\) the limits of \(B\) are \(-i\omega\kappa,i\omega\kappa\), respectively, with \(\kappa=\lambda_1/(\omega^2a)-a\). Thus \(P\) never raises the allowed pole order at either end, and its action on the two outer coefficients at level \(j\) is the single scalar \(\omega^2j(j+\kappa)\). The filtration by these bounds is finite at every level. Orthogonal differences for the transported smooth inner product diagonalize \(P\) and have uniformly bounded dimension, with the finite bottom level treated separately. Real conjugation is the involution \(h(z)\mapsto\overline{h(1/\bar z)}\) on rational functions and respects this filtration. The image of the complete band can use any eigenbasis adapted to these layers: a change within full observed eigenspaces does not create any new nonzero multiplication blocks outside the common band of layers. The reached-kernel lower bound follows from the conditional expectation description in GR Section 7. The hypotheses of [S](../dcet2/lead_spectral.md) with \(n=2\) and of [C](../dcet2/lead_cost.md) with one independent function are consequently met.

## 3. A uniform pole divisor from the candidate degree

Fix a positive integer \(b\) and restrict the possible real trigonometric profiles to degree at most \(b\) in a common unknown frequency \(\omega>0\). This treats the existence of such a parametrization, allowing degree drop. Repeated energies in the observed band allow any orthonormal eigenbasis. If a tuple works, the transformed linear combinations have the same degree bound and give the same local drift by their eigen-equations on the transverse arcs.

At each finite nonzero complex point, the odd part in \(y=t-t_*\) of a profile of degree at most \(b\) is a linear combination of \(\sin(j\omega y)\), \(1\le j\le b\). Its first \(b\) odd Taylor coefficients detect whether it vanishes identically. The coefficient matrix is a rescaled Vandermonde in \(j^2\). At any pole where one profile is not even, Test B therefore implies \(l\le b-1\). Thus \(1-b\le s\le b\), \(s\ne0\), and every word has pole order at most \(2b-1\) at this pole. At a pole where every profile is even, all words are holomorphic. There are at most \(2b\) finite nonzero poles because they occur among the zeros of \(DF_1\). Hence the combined divisor of possible poles off \(0,\infty\) has degree at most \(2b(2b-1)\).

If the tests pass with this cap, the spaces \(V_j\) of GR Section 6 satisfy
\[
                     \dim V_j\le 2j+1+2b(2b-1).
                                                               \tag{AR2}
\]
Indeed multiply by the fixed polynomial denominator and \(z^j\), which injects into the polynomial space of degree at most \(2j+2b(2b-1)\). The spaces are invariant under \(L\) and every heat, and multiplication by an observed letter raises \(j\) by at most \(b\). In particular the smooth half-word space through \(l\) letters, allowing all positive gaps, lies in \(V_{bl}\).

## 4. A finite test on one smooth record

**Theorem AR.** Suppose a record comes from a smooth closed connected probability-volume manifold with a nontrivial complete finite Laplace band, as in GR. The existence of a tuple passing Tests A and B of degree at most \(b\) is determined by the band data and the stationary tensors at one specified positive heat step through \(16b\) letters with each gap an integer multiple between \(1\) and \(40b^2+2\) of that step. In particular, among smooth records with a matching list of these tensors, either all pass at that cap or none do. Passing forces maximum gradient rank one and all the placement conclusions of GR. This is an exact finite-data determination, allowing linear algebra and the logarithm of a positive matrix. It does not supply an a priori degree bound for all passing records.

**Proof.** Put \(K=e^{-tL}\) for the chosen step, \(h=8b\), \(D=20b^2\). For each \(0\le l\le h\) let \(S_l\) be the span of the unit and the propagated half words of length at most \(l\), every wait between 1 and \(D\), including the final propagation. Form all their Gram entries, their pairings with \(K\) inserted, and the Gram entries also allowing **one additional power on the final propagation** of either or both halves. Pairing reverses the left string, hence requires only the indicated positive-gap tensors. The longest joining wait used is \(2(D+1)=40b^2+2\). Pairing with the empty word simply integrates a single half. The full band action fixes \(K\) on the observed letters and identifies those letters among the propagated vectors.

Test that \(\dim S_h\le D\) and that \(KS_l\subseteq S_l\) for all \(l\), by these Gram matrices. Necessity follows from (AR2), since for \(l\le h\) the containing heat-invariant space \(V_{bl}\) has dimension at most \(D\). Positive powers \(1,\ldots,D\) of its invertible heat span every power on that space by interpolation. In particular an extra power at the final propagation introduces no new direction. This proof uses one finite-dimensional space at the cap, regardless of the number of gaps or times in the all-order conclusion.

If these tests pass, each \(S_l\) is a finite-dimensional reducing space for the ambient self-adjoint heat, whose restriction is injective and thus invertible. Its restriction of \(L\) is \(-t^{-1}\log (K|_{S_l})\). For any letter \(f_i\) and \(v\in S_l\), \(l<h\), the vector \(K M_{f_i}v\) is the corresponding linear combination of the recorded next propagated halves. Hence
\[
               M_{f_i}v=(K|_{S_{l+1}})^{-1}(K M_{f_i}v)
                         \ \in S_{l+1}.
                                                               \tag{AR3}
\]
This uses injectivity of the ambient heat to identify the recovered vector. It recovers the true multiplication on all required inputs, including linear combinations and immediate products. It does not infer an inverse or a same-time product identity in an unknown atomic model.

Use \(M_{\Gamma(f_i,f_j)}=-[[L,M_{f_i}],M_{f_j}]/2\), requiring two letters, and \(M_{f_i}\), requiring one. In (AR1) the degree in \(X\) is at most \(4b\) and that in \(W\) at most \(2a\le2b\). Consequently every coefficient in \(\xi\) evaluated on the smooth tuple, as a vector obtained from the unit, uses at most \(4b+4b=h\) letters. Its norm and vanishing are known using the finite Gram space above. Zero norm gives the pointwise identity by smoothness and full support. Section 1 recovers Test A and maximum gradient rank one.

The remaining search is finite dimensional. For each \(1\le a\le b\) take unknown conjugate-symmetric Laurent coefficients for all profiles and a real \(\omega>0\), with the extreme coefficients of \(F_1\) at \(\pm a\) nonzero. Test the coefficient vectors of (AR1) for vanishing and impose Test B. This is real polynomial feasibility with quantifiers once the recovered finite matrices have been computed. To see the latter assertion, use every nonzero complex root of \(DF_1\), with order at most \(2b\). Split by its order and the cancellation order of \(\lambda_1 F_1+D^2F_1\), allowing the identically zero numerator. At an actual pole check simplicity and either evenness by the Vandermonde bound of Section 3, or the residue and jet tests over the finite list \(1-b\le s\le b\). Local coefficients are rational in the unknowns and in the nonzero root by finite power-series division using \(z=\zeta e^{i\omega y}\). Split real and imaginary parts and clear nonzero denominators. No transcendental evaluation at a variable root is required. Thus all the tests are determined by the listed data. \(\square\)

The minimum order or wait cap for the recognition task is open. The proof uses no observations approaching zero and no asymptotic convergence to the metric. A passing cap at one step certifies the smooth structure required for the common stochastic construction at other positive times. It does not bound the smallest dimension for a single prescribed rank-one list in failure cases.

## 5. Bounding the unknown degree from the smooth record

Let \(U=(f_i,\Gamma(f_i,f_j))\) and put
\[
  h(k)=\dim_{\mathbb C}\operatorname{span}
            \{U^\alpha:|\alpha|\le k\},\qquad
  k_0=\inf\{k\ge1:h(k)<\tbinom{k+2}{2}\}.
                                                               \tag{AR4}
\]
Use infinity for the empty set. The rank \(h(k)\) is the Gram rank of those vectors. It is determined by the smooth stationary tensors through \(4k\) observations at all integer waits of one step by [IC4, Section 4](../dcet2/review_immersions.md). Indeed each gradient multiplication costs two letters by the double commutator. Positive powers of one fixed heat approximate the required spectral functions on smooth inputs by cutting off high energies first. This use of all integer waits to determine \(k_0\) is separate from the bounded waits of Theorem AR.

**Theorem ARD.** A smooth record with \(k_0=\infty\) cannot pass Tests A and B. For finite \(k_0\) one need test only degree at most \(\lfloor k_0/2\rfloor\) in Theorem AR. In particular every passing profile, reduced so that the greatest common divisor of its nonzero frequency indices is one and with largest index \(b\), has
\[
         \lim_{k\to\infty}\frac{h(k)}{k}=D,\qquad
         D\in\{2b,4b\},\qquad D\le k_0\le 2D-2 .                \tag{AR5}
\]
Here \(D=2b\) exactly when the profiles have a common reflection axis in the arclength circle. This gives a test for arbitrary smooth records using an intrinsic numerical rank invariant and a bounded list of moment conditions when that invariant is finite. It supplies no stopping bound on a search proving \(k_0=\infty\).

**Proof.** A common divisor can be absorbed into \(\omega\) without changing the functions in arclength or Test B. Passing Test A identifies the complex span defining \(h(k)\) with the corresponding span of Laurent polynomials in
\[
                   G=(F_i,DF_i DF_j).
\]
Indeed restriction to one patch detects every Laurent-polynomial identity and the dense family of patches carries it back to the manifold. Choose an extreme letter \(F_j\) of degree \(b\). The single coordinate \(T=(DF_j)^2\) has nonzero extreme coefficients at exponents \(\pm 2b\), so for all but finitely many values \(w\), \(T(z)=w\) has \(4b\) distinct nonzero complex roots. Work over a small open disk of suitable values with these analytic inverse branches. Shrink the disk so that for each pair of branches the two values of \(G\) either coincide throughout or differ everywhere. This is possible by the identity theorem since there are only finitely many pairs. We may also assume \(w\ne0\).

If two branch values agree identically, the change of parameter \(\zeta=\zeta(z)\) between them satisfies
\[
                   F_j(\zeta)=F_j(z),\qquad
                      (DF_j(\zeta))^2=(DF_j(z))^2\ne0 .
\]
Differentiation gives \(z\zeta'(z)/\zeta(z)=\pm1\) with constant sign on a connected patch. Thus \(\zeta=cz\) or \(c/z\). The resulting Laurent identities preserve the entire tuple \(F_i\), hence also all \(DF_i DF_l\). A multiplicative symmetry is trivial by the greatest common divisor condition. Two distinct inversions would compose to a nontrivial multiplicative symmetry, so there is at most one. A preserving inversion has \(|c|=1\) by comparison of the conjugate extreme coefficients. Thus the \(4b\) roots have exactly \(D=4b\) distinct \(G\)-values if there is no reflection and \(D=2b\) otherwise, avoiding the finitely many image points of the fixed points of the inversion. This argument works for complex branches away from the actual arclength circle, with no assumption of a globally defined transverse circle on \(X\).

Choose a complex linear combination \(R\) of the components of \(G\) distinguishing these \(D\) values at one parameter and hence on a smaller disk. The powers \(1,R,\ldots,R^{D-1}\) are linearly independent over \(\mathbb C[T]\). Indeed evaluate a proposed relation at the \(D\) distinct values over each \(w\) in the disk and use Vandermonde inversion. Thus
\[
  \sum_{j=0}^{\min(D-1,k)} (k-j+1)\ \le\ h(k)\ \le\ Dk+1 .
\]
The upper bound follows from Laurent exponents of magnitude at most \(2bk\) and, in the reflection case, the identification of each pair of opposite exponents. For \(k<D\) the lower bound equals the triangular number in (AR4), whereas at \(2D-2\) the upper bound is strictly smaller. This proves (AR5). The same necessity already follows from Test A alone. Applying AR at the resulting degree cap gives the stated unrestricted equivalence. \(\square\)

**Consequence for the dimension classification.** In maximum gradient rank one, the finite high-rank minimum is two exactly when \(k_0\) is finite and the test of AR at cap \(\lfloor k_0/2\rfloor\) passes. Otherwise the high-rank minimum is infinite. Every \(h(k)\) is intrinsic under changes of the marked band basis. Consequently the degree reduction does not use the geometry of the invisible fibers or their multiplicity.

## 6. A finite list of candidate degrees from four observations

There is a different way to remove the degree assumption. It uses only the **pair spectrum** for the candidate list. The number of candidates is finite whenever the pair space is finite dimensional. The procedure uses exact commensurability of real numbers, without a claim of computability for arbitrary real inputs.

Let \(\lambda_*\) be the largest observed energy and \(\Sigma\) the positive energies occupied by the pair products, including products with the unit. Obtain this list from the four-letter record with all positive integer waits at one step. More precisely the Gram matrix of propagated pairs determines their closed span \(W_2\), the action of the step on it and hence, by its logarithm, all the energies of that span. Each eigenspace of the reached pair space is the span of the pair projections there, so its multiplicity is bounded by the square of the band dimension.

**Theorem ARP.** If \(\Sigma\) is infinite, no tuple passes. Otherwise, for each \(\mu\in\Sigma\), \(\mu>2\lambda_*\), form
\[
           A_\mu=(\mu-2\lambda_*)/2,\qquad
           c_\mu=\lambda_*/A_\mu-1,\qquad
           r_\mu(\nu)=
          \frac{-c_\mu+\sqrt{c_\mu^2+4\nu/A_\mu}}2 .
                                                               \tag{AR6}
\]
Take the least common multiple of denominators of the rational numbers \(r_\mu(\nu)\), in lowest terms, as \(\nu\) ranges over \(\Sigma\cap[\lambda_*,\mu]\). This includes \(1\) and \(2\). Every passing tuple after primitive reduction has largest degree dividing **one** of the resulting integers. More precisely its largest degree is the least common multiple of denominators of a subset of those rational numbers. Thus taking the maximum of the candidate integers as a cap in AR suffices. An empty candidate list excludes existence.

**Proof.** Assume the primitive degree is \(b\). By (AR2) the pair space is finite-dimensional. Fix an observed letter \(F\) of degree \(b\), normalized for this calculation to leading coefficient one at infinity. At infinity write \(\delta=z\,d/dz\) and
\[
       P/\omega^2=\delta^2+\left(\kappa+\sum_{h\ge1}c_h z^{-h}\right)\delta,
                     \qquad E(j)=j(j+\kappa).
\]
The drift belongs to the same rational operator for all the eigenletters. Each letter of degree \(a\) has energy \(\omega^2 E(a)>0\), so \(a+\kappa>0\). Thus \(E(a)\) strictly increases over the degrees of the letters and \(\lambda_*=\omega^2 E(b)\). For a rational eigenfunction having leading exponent \(j\) at infinity the energy is \(\omega^2 E(j)\), by its leading term. We allow \(j<0\). The spaces of functions of leading exponent at most \(j\) inside the pair space are invariant under \(P\), since its coefficient series has no positive powers. Because \(P\) is symmetric on this finite-dimensional space with the transported inner product, any leading exponent attained there is attained by some eigenvector with precisely that exponent.

Let \(\mathcal J\) consist of the attained leading exponents of pair-space functions between \(b\) and \(2b\), inclusive. It contains \(b\), \(2b\), and \(b+a\) for each letter degree \(a\), by multiplication by \(F\). In particular \(\mu=\omega^2 E(2b)\) belongs to \(\Sigma\) and \(A_\mu=\omega^2 b^2\). Thus \(c_\mu=\kappa/b\), and \(\nu=\omega^2 E(j)\) with \(j\in\mathcal J\) gives \(r_\mu(\nu)=j/b\). The derivative \(2j+\kappa\) is positive throughout this integer range. It suffices to prove \(\gcd\mathcal J=1\).

Suppose this gcd were \(g>1\). It divides \(b\) and every letter degree \(a\). For any eigenfunction with leading term \(z^j\) normalized to one write \(z^j\sum_{h\ge0}v_h z^{-h}\), \(v_0=1\). The equation gives
\[
         h(2j+\kappa-h)v_h
                       =\sum_{i=1}^h c_i(j-h+i)v_{h-i}.
                                                               \tag{AR7}
\]
The scalar on the left is positive for \(1\le h\le j\) when \(j+\kappa>0\). If \(F\) has only exponents divisible by \(g\), the formula for \(B\) using \(F\) makes each \(c_h\) vanish for \(g\nmid h\). Recurrence (AR7) then forces every positive exponent of every letter to be divisible by \(g\), and reality gives the same for the negative ones. This contradicts primitive reduction.

Thus there is a first \(s\), \(1\le s<b\), with \(g\nmid s\) and nonzero \(v_s\) for \(F\), since reality implies the existence of a positive nonmultiple exponent. By (AR7) applied successively to \(F\), \(c_i=0\) for \(i<s\) with \(g\nmid i\), and \(v_s=b c_s/[s(2b+\kappa-s)]\ne0\). The coefficient of \(z^{2b-s}\) in \(F^2\) is therefore
\[
                        \frac{2b c_s}{s(2b+\kappa-s)} .
\]
Expand \(F^2\) in a pair-space eigenbasis adapted to the leading exponent filtration. Each strict leading exponent accounts for only one dimension, since evaluation of its leading coefficient is scalar. Terms of degree below \(2b-s\) cannot contribute. For \(2b-s\le j<2b\) with \(j\in\mathcal J\), the gap \(j-(2b-s)\) is a positive nonmultiple of \(g\) below \(s\). Equation (AR7) forces the corresponding coefficient to vanish. The single leading eigenvector at \(2b\) instead contributes
\[
                        \frac{2b c_s}{s(4b+\kappa-s)} .
\]
These coefficients disagree. The contradiction proves the gcd claim. Since \(b\in\mathcal J\), the least common multiple of the denominators of \(j/b\) over \(\mathcal J\) equals \(b\). Extra pair energies may be ignored or may enlarge the cap, including ones coming from eigenfunctions with negative leading exponent. This proves ARP. \(\square\)

In the four-dimensional example of GR9 the letter has primitive degree two, with \(\lambda_*=3\). The powers \(1,F,F^2\) and their heat translates supply positive energies \(3,15/2,14\). At \(\mu=14\) the ratios (AR6) are \(1,3/2,2\), recovering the degree two. I ran the [GR finite checks](geo_rank_checks.py), including the recurrence through degree twenty, the two radial eigen-equations and 55 resonance tests. The code is a check of these finite identities, not a proof of the classification.
