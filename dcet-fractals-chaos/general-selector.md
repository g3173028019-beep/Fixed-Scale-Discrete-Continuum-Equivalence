# A short constant selector on normal homogeneous spaces

Use the setting of [HP](homogeneous-precision.md), including one fixed positive heat time and a finite likelihood alphabet spanning the observed band. Pass to the quotient separated by that band, of dimension \(d>0\). Use a connected compact transitive group \(G\) and write the quotient as \(X=G/J\), with its normal metric. For a connected quotient one may take the identity component of the original group, since its orbits are open. Write \(K=e^{-t\Delta}\), \(E_m=\mathbf1_{\sqrt\Delta\le m}L^2(X)\), and \(D=\operatorname{rank}G\).

**Theorem GS.** Put \(\alpha=1/(D+1)\). On \(E_m\) the orthogonal projection to constants agrees exactly with a linear combination of likelihood and blank words, with at least one heat step between letters and at both ends. For \(m\ge2\) the maximal number of steps and the logarithm of the absolute coefficient sum are respectively
\[
                   O(m^{1-\alpha}),\qquad O(m^{1+\alpha}).          \tag{GS1}
\]
There are no assumptions on multiplicities, rationality of the metric or separation of the high eigenvalues.

**Consequence.** For any stationary reversible discrete hidden Markov model approximating the consecutive word probabilities through length \(N\) to absolute error \(\delta\), put \(H=\min\{N,(\log(1/\delta))^{1/3}\}\). The jump ratio in \(n\) coordinates satisfies
\[
 A\gtrsim
 \begin{cases}
 H^{d/n-1},&n<d,\\
 (\log H)^{1/d},&n=d,\\
 1,&n>d .
 \end{cases}                                                       \tag{GS2}
\]
In particular exact all-order agreement forces \(n\ge d+1\) at finite jump ratio. No hidden spectral cutoff or band isometry is needed. Reversibility is required of the hidden step. As [the sign-cycle construction](jump-review.md) shows, reversal symmetry of the output alone does not suffice for the approximate bound. This proves the lower half of [HJ](homogeneous-precision.md) for every such quotient. General upper placement requires separate arguments.

The main idea is to force a short portion of a highest-weight path to follow a single Weyl transformation. Several independent directions can then be tested within that portion. The test uses many more blank steps than multiplications, so the portion can be short even when the Casimir has many distinct values.

## 1. Highest weights and word operators

Use the real weight space with the invariant inner product incorporating \(t\), the weight lattice \(\mathcal L\), Weyl group \(\mathcal W\) and half-sum of positive roots \(\rho\). On the isotypic block of highest weight \(\lambda\), the heat multiplier is
\[
                h(\lambda)=\exp[-|\lambda+\rho|^2+|\rho|^2].
\]
This is the ordinary compact Casimir formula, with \(\rho=0\) on the central torus. In particular \(E_m\) uses only \(|\lambda|\le C m\) for \(m\ge1\), and frequencies of labels with \(|\lambda|\le u\) are \(O(1+u)\).

Let \(\Gamma\) be the set of occurring highest weights, \(V=\operatorname{span}_{\mathbb R}\Gamma\) and \(r=\dim V\). Choose a basis \(\tau_1,\ldots,\tau_r\) from \(\Gamma\). For each choose a nonzero highest weight function \(f_a\). It is a polynomial in the observed letters. Indeed the union of the polynomial spaces of bounded degree is dense by separation, and each space is \(G\)-invariant. Projection to a given isotypic block by character averaging preserves every such space. That block is finite-dimensional since it lies in a single elliptic eigenspace. The projected polynomials therefore exhaust the block. All the functions are analytic, being finite sums of matrix coefficients. There is a common open set on which their moduli are bounded below by a positive constant. Consequently
\[
                       \tau=\sum_{a=1}^r\tau_a\in\Gamma
\]
with highest weight function \(f_\tau=\prod_a f_a\). Here and below a product of highest weight functions is highest of the summed weight, by the derivation rule for raising operators.

We use two elementary facts about weights.

1. If an operator transforms under conjugation by \(G\) in isotypic type \(\xi\), its block from \(\lambda\) to \(\lambda'\) vanishes unless \(\lambda'=\lambda+\mu\) for a weight \(\mu\) of the irreducible representation of highest weight \(\xi\). Indeed its action is an intertwiner from the tensor product. A highest vector in that product has a nonzero component at the highest weight of the first factor. Choose a component of maximal first-factor weight in the dominance order. Its raising in the first factor has no possible cancellation from a higher first-factor component, so it is killed by all first-factor raising operators.

2. For \(\mu\) a weight of \(\tau\) and \(\nu\) a weight of \(\xi\in\{\tau,\tau_1,\ldots,\tau_r\}\),
\[
                      \langle\mu,\nu\rangle\le\langle\tau,\xi\rangle .
\]
Move \(\mu\) to the dominant chamber. The difference between a highest weight and each of its weights is a nonnegative sum of simple roots. Apply this first against dominant \(\mu\), then against \(\xi\). Also \(|\mu|\le|\tau|\), with equality only on the Weyl orbit of \(\tau\). For the equality claim write \(\mu^+\) for its dominant representative and use \(|\mu^+|^2\le\langle\mu^+,\tau\rangle\). If \(\mu=w\tau\) and the displayed pairing is maximal, necessarily \(\nu=w\xi\). Indeed \(\xi-w^{-1}\nu\) then uses only simple roots orthogonal to \(\tau\), each of which is orthogonal to every \(\tau_a\) by dominance and the sum defining \(\tau\). Any nonzero such difference would give \(|w^{-1}\nu|>|\xi|\), impossible by the norm bound.

We next realize one prescribed step of type \(\xi\) by a bounded length word operator. Fix a target input label \(\gamma\) of norm \(O(b)\), with \(b\ge1\) a scale. There is an operator \(A_{\xi,\gamma}\), of type \(\xi\) under conjugation, acting on that entire input block as multiplication by \(f_\xi\). Its word length is \(O(1)\) and coefficient cost is \(e^{O(b^2)}\). Internal gaps are positive.

To see this, expand the fixed polynomial for \(f_\xi\). For input in the indicated block, every intermediate product uses only a uniformly bounded number of labels at bounded distance from \(\gamma\), by fact 1 applied successively to the finite band. For the resulting finite list of heat multipliers \(h>0\) use
\[
                   p(z)=1-\prod_h(1-z/h).
\]
It has zero constant term, equals one at every listed multiplier and costs \(e^{O(b^2)}\) in coefficient sum. Insert \(p(K)\) at every internal gap. This reproduces multiplication on the target block without any division by differences of eigenvalues. Finally project the entire operator under conjugation to type \(\xi\) by the normalized character projector \(\dim(\xi)\int_G\overline{\chi_\xi(g)}\,T_g(\cdot)T_g^{-1}\,dg\), where \(T_g\) is translation. On the target block this simply projects \(f_\xi\) to itself. Translation commutes with heat and translates every letter in the same finite band, so the integrated operator is a finite combination of the required words at the asserted cost. The group operations are used to choose coefficients on the continuum side only.

## 2. Interpolating on shifted lattices

Write \(\mathcal A=\sum_a\mathbb Z\tau_a\), a full lattice in \(V\). For any fixed finite collection of translates of \(\mathcal A\) in \(V\) and any fixed \(C_0\), there is an exponential polynomial
\[
 F_m(x)=\sum_{\substack{u\in\mathcal A\\|u|\le C_1m}}
                       c_u e^{-2\langle x,u\rangle}
\]
such that \(F_m(0)=1\), \(\sum |c_u|\le C_1\), and \(F_m\) vanishes on all points of these translates with \(C_2<|x|\le C_0m\). Constants \(C_1,C_2\) are independent of \(m\).

For one translate \(\eta+\mathcal A\), let \(S\) consist of the lattice elements of norm at most \(C_0m+|\eta|+1\). The matrix \(G_{uv}=e^{-|u-v|^2}\) on \(S\) has \(G\ge cI\) uniformly. Indeed, in lattice coordinates its entries are Fourier transforms of a strictly positive Gaussian density at integer differences. Restricting the integral of the squared trigonometric polynomial to a fundamental cube bounds it below by orthogonality and the positive minimum of the density there.

Put \(z=-\eta\), \(v_u=e^{-|z-u|^2}\) and \(a=G^{-1}v\). Then \(\|a\|_2\) is uniformly bounded. Since
\[
                     e^{-|z|^2}=\sum_{j\in S} e^{-|j|^2}a_j ,
\]
the tail outside a fixed ball is smaller in modulus than half the left side, by Cauchy–Schwarz. Some \(j\) in that ball satisfies \(|a_j|\ge c_\eta>0\). Now
\[
 L_j(y)=e^{|y|^2}\sum_{u\in S}(G^{-1})_{uj}e^{-|y-u|^2}
       =\sum_{u\in S}(G^{-1})_{uj}e^{-|u|^2}e^{2\langle y,u\rangle}
\]
vanishes on \(S\setminus\{j\}\) and \(L_j(z)=e^{|z|^2}a_j\). Use \(L_j(x-\eta)/L_j(-\eta)\). Its coefficient sum is bounded by the inverse norm and Gaussian summability even after the shift. Reflect the frequency signs to match the stated convention. Multiplication over the fixed list of translates proves the assertion. This argument allows a bounded exceptional ball, which avoids any need for the translates to coincide.

## 3. Forcing a straight stretch of a path

Take \(b=\lfloor m^\alpha\rfloor\) for large \(m\). Place \(1+\#\mathrm{wt}(\tau)\) designated copies of \(\tau\) in a sequence, counting distinct weights. Between successive designated copies insert \(b\) copies of \(\tau_1\), then \(b\) copies of \(\tau_2\), continuing through \(\tau_r\). The number \(s\) of steps is \(O(b)\). Denote their types by \(\xi_i\) and their target labels by
\[
                   \gamma_0=0,\qquad \gamma_i=\sum_{a=1}^i\xi_a .
\]
Use \(A_i=A_{\xi_i,\gamma_{i-1}}\) from §1 in this order, with one heat step on the input, between each pair and on the output. On the constant input the only path is \(\gamma_0,\ldots,\gamma_s\), since each multiplication gives the next highest vector. Its output is the product of the corresponding highest functions times \(\prod_{i=0}^s h(\gamma_i)\), of norm at least \(e^{-C b^3}\) by the common open set and the label bound.

On a general input insert isotypic projections between the \(A_i\). A contributing path has labels \(\lambda_i\in\Gamma\) with increments \(\mu_i=\lambda_i-\lambda_{i-1}\) weights of \(\xi_i\). Put \(H_i=h(\lambda_i)\) and \(H_i^0=h(\gamma_i)\). Any polynomial in the \(H_i\) is available as a multiplier of the path, since each power inserts additional heat steps at the indicated position. The internal words implementing \(A_i\) are kept together in these operations.

For each pair \(i<j\) of designated positions, if their increments agree, then
\[
 \frac{H_j H_{i-1}}{H_{j-1}H_i}
       =\exp\left[-2\left\langle\mu_i,
                         \sum_{\ell=i}^{j-1}\mu_\ell\right\rangle\right]
       \ge c_{ij}^0
       :=\exp\left[-2\left\langle\tau,
                         \sum_{\ell=i}^{j-1}\xi_\ell\right\rangle\right].
                                                                    \tag{GS3}
\]
The ratio on the target path equals \(c_{ij}^0\). Among paths with equal increments at these positions there are \(O(b^D)\) possible values, since the sum of the increments is a weight-lattice point of norm \(O(b)\). For each possible value \(c\ne c_{ij}^0\), multiply by
\[
       \frac{H_jH_{i-1}-cH_{j-1}H_i}
            {H_j^0H_{i-1}^0-cH_{j-1}^0H_i^0}.
\]
Take all these factors for all designated pairs. This costs \(O(b^D)\) extra heat steps and logarithmic coefficient cost \(O(b^{D+2})\). Indeed \(c\le e^{Cb}\), and every strict defect in a term of the pairing in (GS3) is bounded below by a positive constant, by §1 and the fixed finite weight sets. Thus \(c/c_{ij}^0\) is bounded away from one whenever it exceeds one. The denominator has modulus at least \(e^{-C b^2}\), even for irrational metric scales.

Every surviving path has some pair of equal designated increments by pigeonhole. Equality must then hold in (GS3). The term \(\ell=i\) forces \(\mu_i=w\tau\) for some \(w\in\mathcal W\). Every intervening increment must be exactly \(w\xi_\ell\) by fact 2 in §1. In particular at least one full gap between consecutive designated positions follows this single Weyl transformation. Since every \(w\tau_a\) there is a difference of two occurring labels, \(wV=V\).

## 4. Testing all directions on one stretch

We impose the following additional polynomial on **each** gap between consecutive designated positions. Analyze its value on any gap that is straight as above. Let \(i\) be its starting designated position and write
\[
         x=P_V\big[w^{-1}(\lambda_i+\rho)-(\gamma_i+\rho)\big].
\]
For input in \(E_m\), \(|x|\le C_0m\) with fixed \(C_0\). Moreover \(x\) lies on one of finitely many translates of \(\mathcal A\) independent of \(m\). Indeed \(w^{-1}\lambda_i-\gamma_i\in\mathcal L\cap V\), a finite-index extension of \(\mathcal A\), and \(P_V(w^{-1}\rho-\rho)\) has a finite list of possibilities.

Let \(j_a=i+(a-1)b\) be the position just before the run of type \(\tau_a\). For \(0\le u\le b\), direct expansion of the Casimir gives
\[
 \frac{H_{j_a+u}}{H_{j_a+u}^0}
   =\frac{H_{j_a}}{H_{j_a}^0}\,e^{-2u\langle x,\tau_a\rangle}.       \tag{GS4}
\]
In particular the unknown label at the start of the gap supplies the **same** \(x\) in all directions. This is where it is useful to force a joint stretch instead of separate straight paths.

Use the polynomial of §2 for the list of translates just obtained. Its frequencies have the form \(\sum_a l_a\tau_a\) with integers \(|l_a|\le T=\lceil C_3m\rceil\). Put \(B=\lceil2T/b\rceil\). For each monomial and each \(a\), choose \(B\) integers in \([0,b]\) with sum \(T+l_a\), possible by filling one slot at a time. Insert one extra heat for each integer \(u\) at position \(j_a+u\), normalizing it by \(1/H_{j_a+u}^0\). Multiply these choices over \(a\) and combine the monomials with the coefficients from §2. By (GS4), on a straight gap the resulting multiplier is
\[
       \left(\prod_a (H_{j_a}/H_{j_a}^0)^B\right)
       \exp\left[-2T\left\langle x,\sum_a\tau_a\right\rangle\right]
       F_m(x).
\]
No knowledge of the successful gap or the Weyl element enters the inserted polynomial. On the target path every such multiplier is one. On every surviving straight gap it forces \(|x|\le C_2\). The total extra degree is \(O(m/b)\) and logarithmic coefficient cost \(O(mb)\), since each \(1/H_j^0\le e^{Cb^2}\) and the number of gaps is fixed.

As \(w^{-1}\lambda_i\in V\), the bound on \(x\) gives \(|\lambda_i|\le|\gamma_i|+O(1)=O(b)\). All increments are bounded, so the original label \(\lambda_0\) must have norm at most \(C_4 b\). We have proved this using only one of the straight gaps guaranteed by §3.

## 5. Closing the selector

Before the word operator constructed in §§3–4 insert the heat polynomial
\[
           \prod_{\substack{\lambda\in\Gamma,\ 0<|\lambda|\le C_4 b}}
                 \frac{K-h(\lambda) I}{1-h(\lambda)}.
\]
It preserves constants and kills every remaining nonconstant input block from \(E_m\). Its degree and log coefficient cost are \(O(b^D)\) by lattice counting and the fixed gap above the constant mode. Repeated eigenvalues in the product are harmless. Call the resulting operator \(U\). It annihilates \(E_m\ominus\mathbf1\), and \(\|U1\|_2\ge e^{-C b^3}\). Every term of \(U\) uses \(O(b)\) nonblank band multiplications. Thus \(U^*U1\in E_{Cb}\subset E_m\) for large \(m\), by the frequency addition bound in [HP, §1](homogeneous-precision.md). Here nonblank counts refer to the operator presentation before expanding inserted identities into sums of likelihoods. It follows that
\[
                       \frac{U^*U}{\|U1\|_2^2}\bigg|_{E_m}
                       =\Pi_{\mathbf1}\big|_{E_m}.
\]
Taking adjoints reverses the words with their exterior heat steps intact. The total length is \(O(b+b^D+m/b)\) and log coefficient cost is \(O(b^3+b^{D+2}+mb)\). Substituting \(b=\lfloor m^{1/(D+1)}\rfloor\) proves (GS1), with any bounded smaller \(m\) treated by a single sufficiently large fixed cutoff.

**Sharper exponent.** In (GS1) one may replace \(D\) by
\[
 q=\max\left(1,\max_{\mu\in\mathrm{wt}(\tau)}
     \dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}
           \{\langle\mu,\beta\rangle:\beta\text{ a simple root}\}\right).
\]
In particular length \(O(\sqrt m)\) and log coefficient cost \(O(m^{3/2})\) suffice when the simple-root squared lengths are rational multiples of one scale, regardless of the central metric. Indeed weight–coroot pairings are integral. In (GS3) each sum of increments differs from the sum of their highest weights by an integer combination of simple roots with coefficients \(O(b)\). For fixed \(\mu_i\) the scalar pairing therefore has only \(O(b^q)\) distinct values, by expanding in a rational basis and clearing fixed denominators. The same fixed-gap-from-the-maximum estimate applies.

Use \(b=\lfloor m^{1/(q+1)}\rfloor\). Instead of the last heat polynomial, precompose with the **already proved** selector (GS1) at cutoff \(C_5 b\) containing all labels of norm at most \(C_4 b\), averaged under conjugation by \(G\). The average still projects exactly on that cutoff and preserves every isotypic block everywhere. Thus higher input blocks cannot leak into the low surviving labels. Its length is \(O(b^{D/(D+1)})\), and log cost \(O(b^{1+1/(D+1)})\), including re-expansion after translation. All previous arguments apply, with \(b^q\) in place of \(b^D\) in the anchor count. The sharper exponent follows.

## 6. From the selector to jump bounds

Choose \(d\) real band coordinates independent on an open chart of \(X\). In the nested polynomial spaces of total degree at most \(s\) in these coordinates choose an adapted orthonormal basis, writing \(F_s\) for its first \(\binom{s+d}{d}\) indices. By [HP, (H1)](homogeneous-precision.md), each axis \(\phi_p\) through \(s\) can be written as \(W_p1\) with length \(O(s)\) and coefficient sum \(e^{O(1+s^3)}\). The operators use heat after each multiplication. For \(p,q\in F_m\), \(W_q^*\phi_p\in E_{Cm}\) by frequency addition. Apply (GS1) there with selector \(S\). Then
\[
                        S W_q^* W_p1=\mathbf1_{p=q}\,1 .
\]
The exterior heat steps ensure positive gaps. On the discrete model use the same coefficient lists applied to its likelihoods and step, denoted by tildes. For \(q\in F_s\) the row of \(\widetilde S\,\widetilde W_q^*\) is supported within \(O(m^{1-\alpha}+s)\) jumps. It has absolute sum at most \(e^{C m^3}\) and each entry from \(x\) to \(y\) has modulus at most \(e^{C m^3}\pi_y/\pi_x\) by stationarity and path domination. The common rows \(u(y)=((\widetilde W_p1)(y))_{p\in F_m}\) have norm bounded by \(e^{C m^3}\).

For \(m\le cH\), with \(c\) small enough, all squared residuals are computable by expanding two half words across a central blank using reversibility. The total lengths are \(O(m)\), with coefficient costs \(e^{O(m^3)}\) even when every blank is expanded. Consequently
\[
 \sum_{p,q\in F_m}
 \|\widetilde S\,\widetilde W_q^*\widetilde W_p1
              -\mathbf1_{p=q}\,1\|_{L^2(\pi)}^2
        \le \delta e^{C m^3}.
\]
This is exactly [the hypothesis (J3)](jump-review.md). At \(m=\lfloor cH\rfloor\) one good center recovers \(\asymp H^d\) directions within \(O(H)\) jumps, giving the subcritical bound. In the critical case take \(m=\lfloor H^{3/4}\rfloor\). The localization and determinant argument of [§§3–5 there](jump-review.md) applies with the initial radius a sufficiently large constant times \(m^{1-\alpha}\), and the last radius comparable to \(m\). For each radius \(R_i\) take \(s_i=\lfloor c'R_i\rfloor\) with \(c'>0\) small, so the tests fit within \(R_i/4\). Successive dimensions increase by order \(R_i^d\), and there are still order \(\alpha\log H\) scales. Thus the intrinsic sum (J2) holds on this range with \(r\) there replaced by \(d\). Packing proves the critical bound. A nonconstant eigenletter tested at lags one and two gives \(A\ge1\). This proves (GS2). The quantitative time-reversal obstruction (J5) follows by the same stationary symmetrization.
