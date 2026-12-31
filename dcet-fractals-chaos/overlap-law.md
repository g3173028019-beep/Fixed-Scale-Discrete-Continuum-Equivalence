# Positive length with holes and a singular stationary law

Use the binary torus cosine experiment of [the transition calculation](transition.md). Distances are ordinary absolute differences of conditional probabilities. Keep the microscopic separation fixed. Below, “almost every” applied to a parameter uses Lebesgue measure. Applied to a past it uses the actual stationary sign law.

## 1. Four thresholds

**Theorem 15.** For fixed sufficiently small \(\epsilon>0\), let \(r=e^{-t}\) vary in a fixed open neighborhood of \(1/2\). Write \(S(r)\) for the zero of \(\mathcal P(S\phi)=0\) and \(D_*(r)=h/\chi\) for the entropy divided by mean logarithmic contraction as in [the dimension calculation](dimensions.md). These expressions extend smoothly across overlaps. For almost every such \(r\),
\[
   \dim_H Y_r=\min(1,S(r)),\qquad
   \dim_{\rm loc}\mu_r=\min(1,D_*(r))\quad\mu_r\text{-a.e.}       \tag{32}
\]
Here \(Y_r\) is the support of the one-step forecasts and \(\mu_r\) their stationary distribution. In the same almost-everywhere sense \(S>1\) implies that \(Y_r\) has positive length, and \(D_*>1\) implies absolute continuity of \(\mu_r\). For **every** parameter, \(S<1\) forces zero length and \(D_*<1\) forces a singular law.

In the window
\[
                 r=\tfrac12+\tfrac12\epsilon^2+\rho\epsilon^4,
                    \qquad |\rho|\le1 ,
\]
let \(\rho_P\) solve \(S=1\) and \(\rho_M\) solve \(D_*=1\). For sufficiently small fixed strength these roots are unique and obey
\[
 \begin{split}
  \rho_L&<\rho_P<\rho_U<\rho_M,\\
  \rho_P&=\tfrac1{60}+O(\epsilon^2),\\
  \rho_M&=\tfrac1{60}+\tfrac14\left(3-\tfrac15+\tfrac1{252}\right)
                                  +O(\epsilon^2).
 \end{split}                                                       \tag{33}
\]
The geometric thresholds \(\rho_L,\rho_U\) are the last injective value and the first interval value from (T1). Each of the following ranges has positive length.

| Range | Geometry and law |
|---|---|
| \(\rho_L<\rho<\rho_P\) | Distinct pasts have identical forecasts. The support is a zero-length Cantor set. |
| \(\rho_P<\rho<\rho_U\) | Infinitely many holes persist. Almost every parameter has positive support length. The law is singular throughout. |
| \(\rho_U<\rho<\rho_M\) | The support is a full interval carrying a singular law. |
| \(\rho_M<\rho\le1\) | The support is a full interval and the law is absolutely continuous for almost every parameter. |

The proof uses transversality in the spirit of [Peres and Solomyak](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/01/MRL-1996-0003-0002-a008.pdf) and the [parameter-dependent Gibbs measure literature](https://arxiv.org/abs/2107.03692). One-dimensional iteration on the forecast itself can fail here. We give the estimates directly for the normalized heat updates on the full density space.

## 2. Prefix scales and transversality

Work with the rescaled coordinate \(A\), an affine change of forecast at fixed strength. Let \(\pi_r(z)=A(v(z))\). For a prefix \(w\) of length \(j\), put \(W_w\) equal to the width of its image hull. The two constant tails give its endpoints by coordinatewise monotonicity. For **every** \(z\in[w]\),
\[
           W_w\asymp e^{S_j\phi_r(z)},\quad
           |\partial_r^k W_w|\le C (1+j)^k W_w,\quad k=1,2.      \tag{34}
\]
The first assertion uses the slope argument of (11) on the two extreme states, whose difference is in the narrow cone. Summable variations permit any representative. No separation of arbitrary pasts is used. For derivatives propagate this fixed secant, dividing after each step by its positive first-coordinate factor. The slope quotient of the derivative averaged over the joining segment is a strict contraction in slope, uniformly on the narrow cone. All state orbits and successive normalized slopes have bounded first two parameter derivatives by geometric summation of their recurrences. This uses \(K_r e_j=r^{j^2}e_j\), analytic in operator norm on a neighborhood compactly inside \(0<r<1\). Each log factor and its first two derivatives are bounded, proving (34).

For tails \(x,y\) starting in opposite signs, plus first, define
\[
     D_{w,x,y}(r)=\frac{\pi_r(wx)-\pi_r(wy)}{W_w(r)}.
\]
These functions are uniformly bounded in \(C^2\) in \(r\), and converge there as \(\epsilon\to0\), uniformly in word length and tails, to
\[
   \frac{1-r}{2}\sum_{k\ge0} r^k(x_k-y_k).                        \tag{35}
\]
To cancel the tiny prefix scale apply the affine-fraction identity (T6) with reference input zero. The common derivative factor cancels between numerator and denominator. The remaining differences are formed from
\[
           \frac{\langle e_1+u,v\rangle}{1+b_w(v)} .
\]
Here \(u=O(\epsilon)\) and \(\|b_w\|=O(\epsilon^2)\) with the same two derivative bounds by the contracting dual recurrence (T4) and the convergent sum of log-normalizer differences along two states. Equivalently use the uniform bounds on a small complex disk and Cauchy's estimate. The residual denominator tends to \(2r/(1-r)\), bounded away from zero. This proves (35).

At \(r=1/2\) the only zero of (35) among opposite first signs has the two remaining tails constantly minus and constantly plus. Its derivative is \(-2\). Compactness of the tail pair space gives constants \(c>0\), a fixed neighborhood \(I\) and a common strength bound with
\[
                  |D_{w,x,y}|\le c\ \Longrightarrow\
                                \partial_r D_{w,x,y}\le-c.         \tag{36}
\]
The small-value set is an interval or empty by this derivative sign. This estimate is uniform even for prefixes whose child hulls overlap on a scale much smaller than \(W_w\).

## 3. A parameter estimate permitting varying cylinder probabilities

Let \(\nu_r\) be the symbolic law of pasts, either the actual stationary sign law or a **fixed** Hölder Gibbs law chosen later. At a reference \(r_0\) write \(h_0\) for its entropy and \(\chi_0=-\int\phi_{r_0}\,d\nu_{r_0}>0\). The actual symbolic Gibbs potential is \(\psi_r\) from (10). For the fixed law use its own pressure-zero potential. We show that locally about \(r_0\), for almost every \(r\), the projected law admits an increasing full-mass exhaustion by finite \(s\)-energy restrictions if \(0<s<\min(1,h_0/\chi_0)\), and by absolutely continuous pieces when \(1<h_0/\chi_0\). In the latter case take \(s=1\) below.

**Typical pasts.** Fix a small tolerance \(\zeta>0\) with \(s<(h_0-\zeta)/(\chi_0+\zeta)\). At every depth \(l\ge l_0\), impose on the length-\(l\) prefix \(w\) the inequalities
\[
       \nu_{r_0}[w]\le e^{-(h_0-\zeta)l},\qquad
       W_w(r_0)\ge e^{-(\chi_0+\zeta/2)l}.
\]
Let \(E\) denote the codes passing all tests. The union over \(l_0\) has full \(\nu_r\) measure in a sufficiently small parameter neighborhood. The probability of failing a test at level \(l\) is at most \(C e^{-c_1 l}\), uniformly there. Indeed at \(r_0\) the Gibbs bounds and (34) reduce this to deviations of two fixed Hölder sums. Integration of \(e^{u S_l a}\) for any such function \(a\) is bounded by a constant times \(\exp(l[\mathcal P(\psi+ua)-\mathcal P(\psi)])\) by the cylinder bounds and summable variations. Differentiability at zero and an exponential Markov bound give the claim in both directions. For the moving law,
\[
          |\partial_r\log\nu_r[w]|\le C l                          \tag{37}
\]
since the heat density has a positive minimum and bounded first derivative uniformly in the parameter range. Differentiate the integral of the path likelihood product, bounding the derivative by the integrand times \(Cl\). Hence shrinking the parameter neighborhood preserves the exponential estimate with a common reduced \(c_1>0\).

**Fourier annuli.** Choose a nonnegative smooth even bump \(\Phi\) supported away from zero and at least one on \(1\le|\xi|\le2\). Its inverse Fourier transform \(G\) and an antiderivative are Schwartz since \(\Phi\) vanishes near zero. Put \(T=2^j\). For the restriction to \(E\), replace the infinitely many tests by those through \(J=\lceil C_* j\rceil\) and replace each retained cylinder by one fixed representative. At frequencies \(|\xi|\le C T\) the Fourier transform error is \(O(e^{-c_1 J}+T\kappa^J)\) by the exponential tail of omitted tests and contraction. Choose \(C_*\) sufficiently large that this is \(O(T^{-4})\). Estimate the squared Fourier transform of this finite measure integrated against \(\Phi(\xi/T)\) and a smooth nonnegative compactly supported parameter cutoff.

For each pair of distinct representatives \(z,z'\) with longest common prefix \(w\) of length \(l\), the Fourier integral yields the kernel \(T G(TF(r))\) up to a fixed Fourier convention, where \(F=W_w D_{w,x,y}\), interchanging the pair if needed. On a sufficiently small interval \(I'\) about \(r_0\), (34) and the prefix tests imply \(W_w\ge c_{l_0} e^{-(\chi_0+\zeta)l}=:b_l\). Include the empty prefix. The pair's weight is the cutoff times the product of the two cylinder masses. It and its derivative are bounded by
\[
       C(1+J)e^{C J |I'|}\nu_{r_0}[z|_J]\nu_{r_0}[z'|_J]=:M_{z,z'}
\]
by (37). Here \([z|_J]\) denotes the prefix cylinder. The constant outside the exponential may depend on the cutoff.

The absolute value **after** parameter integration is bounded by
\[
 C(1+J)^C M_{z,z'} \min\{T,\ T^{-1} b_l^{-2}\}.                  \tag{38}
\]
The trivial bound gives \(T\). For the other bound localize by a smooth cutoff to \(|D|\le c'/(1+l)\), equal to one on half this interval. Off that region use Schwartz decay of order two. On it \(|F'|\gtrsim W_w\) by (34),(36) for small \(c'\), and \(|F''|\le C(1+l)^2 W_w\). Write \(T G(TF)=(1/F')\partial_r H(TF)\) using the Schwartz primitive \(H\). Integration by parts puts the derivative on the cutoff, the two masses, or \(1/F'\), costing at most \(C(1+J)^C M_{z,z'}/b_l\). On the interval in question \(F\) is monotone, so the integral of \(|H(TF)|\) is \(O(1/(T b_l))\). This proves (38).

Summing the reference mass products at common depth \(l\) costs at most \(C_{l_0}e^{-(h_0-\zeta)l}\) by the retained prefix test. The identical-representative diagonal costs at most \(C T e^{-(h_0-\zeta)J}\) before the common prefactors. Splitting the sum at \(l=\log T/(\chi_0+\zeta)\) bounds the total by
\[
      C_{l_0}(1+J)^C e^{C J |I'|}
         \left[T^{\,1-\min(2,(h_0-\zeta)/(\chi_0+\zeta))}
                    +T e^{-(h_0-\zeta)J}\right]+O(T^{-3}).
\]
Increase \(C_*\) if necessary and **then** shrink \(I'\) so this is summable over dyadic \(T\) after multiplication by \(T^{s-1}\). This order of choices handles the dependence of the symbolic measure on the parameter. Using a cutoff positive on a smaller neighborhood proves the asserted finite Fourier integral there for almost every \(r\). For \(s=1\), Plancherel gives an \(L^2\) density on each restricted piece. For \(0<s<1\) the integral with weight \(|\xi|^{s-1}\) is equivalent to \(s\)-energy by integrating the Fourier transform of the Gaussian in \(|x|^{-s}=c_s\int_0^\infty a^{s/2-1}e^{-a x^2}\,da\). The low-frequency integral is finite. Exhaust by \(l_0\). The increasing projected submeasures tend to the full measure. Differentiation on the line gives positive limiting density relative to the full measure for at least one piece at almost every point. Its finite energy gives lower local dimension at least \(s\) there for the full law.

## 4. The two dimensions and the four thresholds

For the stationary measure the complementary upper local bound \(\min(1,h/\chi)\) follows from (34), the almost sure cylinder rates and the ambient dimension. A ball of cylinder diameter contains the entire cylinder mass, and consecutive widths are comparable. The upper local dimension of a finite measure on the line is at most one almost everywhere by dyadic counting. Applying the local estimate at countably many rational exponents on a countable subcover proves the measure assertion in (32), including absolute continuity above one. For the set, summing powers of cylinder widths gives the pressure upper bound for every parameter. At each reference parameter use the **fixed Gibbs measure** for \(S(r_0)\phi_{r_0}\). Its entropy divided by its contraction there equals \(S(r_0)\). The same local estimate and countable subcovers give the set assertion and positive length when the pressure root exceeds one. The positive-length proof can use this auxiliary measure even if the actual stationary probability is singular.

It remains to locate the thresholds. The width recurrence in [the transition proof, §4](transition.md) and (34) give
\[
       \mathcal P(\phi)=(2\rho-1/30)\epsilon^4+O(\epsilon^6).
\]
The derivative of pressure in the dimension variable is \(-\log2+O(\epsilon^2)\). Thus \(S=1+(2\rho-1/30)\epsilon^4/\log2+O(\epsilon^6)\). The pressure calculation (13) and its Hessian apply to \(S-D_*\) even with overlaps, since both are symbolic quantities. Substitution of \(r=1/2+O(\epsilon^2)\), \(m=0\) and \(c_k=r^{3k}/2\) gives
\[
 S-D_*=
       \frac{\epsilon^4}{2\log 2}
       \left(3-\frac15+\frac1{252}\right)+O(\epsilon^6).
\]
The expansions are analytic with uniform first derivatives in \(\rho\) by the fixed Hölder-norm bounds. Therefore both are strictly increasing across the window at small strength. This gives (33) using (T1). The remaining fixed-parameter geometry follows from [the two geometric thresholds](transition.md). Existence of small intervals in the positive-length disconnected regime is a different question. These arguments leave it open.
