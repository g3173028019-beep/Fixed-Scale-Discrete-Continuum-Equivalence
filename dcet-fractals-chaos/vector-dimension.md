# A sharp dimension coefficient for critical vector forecasts

Use the [whole-eigenspace experiment](multi-forecast.md) at its critical heat step \(r=1/q\). Assume the cubic tensor vanishes, take unit digit scales, and let \(m\) be the slow multiplicity. The determinant upper bound there has a sharp first correction in the following cases.

**Theorem.** In each case below, in ordinary forecast distance,
\[
             \dim_H Y=m-\frac{m}{\log q}\epsilon^2+O(\epsilon^4).
                                                               \tag{1}
\]

* For the **unperturbed** binary square on the first sine and cosine of a circle, \(m=q=2\), the coding is also injective. This experiment can use one circle factor of a higher-dimensional square torus.
* For \(q\ge3\) and any band as above, (1) holds for almost every perturbation of the alphabet specified below.
* For \(q=2\) and the **full first band of any square torus**, the same almost-everywhere conclusion holds in the standard sine and cosine coordinates. In particular on the four-torus the answer is \(8-8\epsilon^2/\log 2+O(\epsilon^4)\).

For the last two claims label the \(N=q^m\) unperturbed cube digits by \(a\in S\). Use independent vector parameters \(\theta_a\in[-1,1]^m\) and set
\[
          s_a=a+\epsilon^2(\theta_a-\bar\theta),\qquad
          \bar\theta=N^{-1}\sum_a\theta_a .
\]
Use this **same** alphabet at every time, with probabilities \(N^{-1}(1+\epsilon\,s_a\cdot f)\). Centering retains exact normalization. The probability change is of order \(\epsilon^3\) and uses only one linear combination of letters at each time. All forecasts are determined by the shared words. The perturbation is an experimental choice. The theorem does not prove (1) for the unperturbed eight-coordinate cube.

The generic estimate has constants independent of the parameters. It holds for each sufficiently small fixed positive \(\epsilon\) for Lebesgue-almost every \(\theta\). Thus it also holds for almost every single parameter choice simultaneously along any prescribed countable sequence of such strengths, or for almost every strength by Fubini. The measure used to lower-bound the support dimension is the pushforward of uniform independent **labels**. No stationary forecast dimension is asserted.

## 1. Uniformly normalized prefixes

Use \(E=\mathbb R^m\), fast space \(H\), fast heat step \(T\), and the product block \(D_s a=Q[(s\cdot f)(a\cdot f)]\) of [the vector filter](multi-forecast.md). Write \(v(z)=(A(z),B(z))\) for the scaled predicted state of a past, newest label first. For a common prefix \(w\), write the projected filter in the exact form
\[
  a_w(v)=a_w(0)+L_w P_w(v),\qquad
  P_w(v)=\frac{A+U_w B}{1+b_w(v)},\qquad
  U_w=L_w^{-1}M_w .
                                                               \tag{2}
\]
Here \((L_w,M_w)\) is its derivative at zero, \(b_w\) is linear, and \(\|U_w\|=O(\epsilon)\), \(\|b_w\|=O(\epsilon^2)\), uniformly in the prefix. This is (4)–(5) of the vector filter. The affine map from \(A\) to the probability vector has rank \(m\) for all small strengths because the digits still span.

All these uniform estimates extend to bounded complex parameter polydiscs, say \(|\theta_{a,i}|\le3\), and a fixed small complex strength disc. In the filter use bilinear pairings and complexify the real operators. The same strict contraction and tangent graph bounds apply by norm perturbation from the block diagonal at zero. In particular the transpose products still preserve the narrow graph cone, and the product of scalar denominators divided by its value at zero has logarithmic derivative \(O(\epsilon^2)\) by summing the state contraction. This proves the claims in (2) also there. Consequently Taylor remainders of \(P_w(v(z))\) and their first parameter derivatives are uniform by Cauchy's estimate. For real labels,
\[
       P_w(v(z))=\sum_{j\ge0}r^{j+1} s_{z_j}+O(\epsilon^2).
\]
More precisely its order-\(\epsilon^2\) coefficient, after subtracting the displayed digit sum, is independent of \(\theta\). Indeed the parameter enters the filter only through the digits, at order two. Its first effect at this order is exactly the affine digit sum. Equivalently, the zero-strength prefix map \(P_w\) is independent of all digits and the zero-strength state projection is linear in them. The first-order correction vanishes by the zero cubic tensor.

## 2. An inverse moment bound and the upper bound

Take a word constructed by prepending uniform independent labels to the empty word. At its current state \(v=F_w(0)\) let \(W:E\to H\) be the tangent graph obtained from the original horizontal tangent plane. Then \(B=O(\epsilon)\), \(W=O(\epsilon)\). For an added symbol \(s=s_a\) the new slow derivative is \(L_{aw}=R_s L_w\), where
\[
   R_s=\frac r{1+\epsilon^2 s\cdot A}
      \left[I+\epsilon D_s^*W-\epsilon^2(\alpha_s/r)s^\top\right],
   \qquad \alpha_s/r=A+s+O(\epsilon^2).
\]
The star denotes the real transpose extended bilinearly. Conditional on the word, put \(J_s=R_s/r\). Uniformly, also for complex parameters,
\[
  J_s=I+O(\epsilon^2),\quad
  \mathbb E_a J_s=I-\epsilon^2 I+O(\epsilon^4),\quad
  \mathbb E_a J_s^{-1}=I+\epsilon^2 I+O(\epsilon^4).              \tag{3}
\]
In fact \(\mathbb E_a s=0\), \(\mathbb E_a ss^\top=I+O(\epsilon^2)\), and the term involving \(W\) averages to zero before the scalar normalization. Products of the perturbations are \(O(\epsilon^4)\). For real parameters the same calculation gives \(\mathbb E_a\det J_s=1-m\epsilon^2+O(\epsilon^4)\). Thus the projected-ellipsoid cover of [the vector filter](multi-forecast.md) applies with total volume factor \(1-m\epsilon^2+O(\epsilon^4)\) per level, and least semiaxis bounded below by a constant times \((r-c\epsilon^2)^{|w|}\). This proves the upper side of (1) for every parameter.

For the lower bound the least semiaxis estimate with an unspecified \(c\) would lose the coefficient. Instead put \(Z_w=r^{|w|}L_w^{-1}\), so \(Z_{aw}=Z_w J_s^{-1}\). Taylor expansion of the \(2m\)-th power of the Frobenius norm on its unit sphere, using (3) and real differentiation even for complex matrices, gives
\[
        \mathbb E_a\|Z_{aw}\|_F^{2m}
                   \le (1+2m\epsilon^2+C\epsilon^4)\|Z_w\|_F^{2m}.
\]
The linear term is \(2m\epsilon^2\) by homogeneity. Iteration bounds the mean for a uniform word of length \(n\). To take the supremum over real parameters inside that mean, apply the Cauchy integral formula on the complex parameter torus of radii two. The supremum on the unit polydisc to power \(2m\) is bounded by a fixed multiple of the mean of that power on the torus, independently of \(n\). Taking lower moments gives, for \(0<\sigma<m\),
\[
   \mathbb E_{|w|=n}\sup_\theta \|L_w^{-1}\|^\sigma
     \le C_0\,r^{-n\sigma}\exp[n(\sigma\epsilon^2+C_1\epsilon^4)] .
                                                               \tag{4}
\]
This estimate also holds for the fixed unperturbed alphabet.

## 3. What is needed at the first different symbol

For tails \(x,y\) with \(x_0\ne y_0\), set
\[
              H_w(x,y)=P_w(v(x))-P_w(v(y)).
\]
It suffices to bound \(\int |H_w(x,y)|^{-\sigma}\,d\theta\) uniformly in \(w,x,y\) for each fixed small strength and \(0<\sigma<m\), with normalized Lebesgue measure. In the deterministic case it suffices that \(|H_w|\) have a uniform positive lower bound. Indeed, for two independent uniform pasts the chance of a common initial block of length \(n\) is \(N^{-n}\). Conditional on first disagreement just after it the block is uniform and independent of the two remaining tails. By (2) and (4), the averaged \(\sigma\)-energy of the projected coding measure is bounded by a constant depending on \(\epsilon,\sigma\) times
\[
               \sum_{n\ge0} q^{-mn} r^{-n\sigma}
                              \exp[n(\sigma\epsilon^2+C_1\epsilon^4)] .
\]
This is finite when \(\sigma=m-m\epsilon^2/\log q-K\epsilon^4\) for a sufficiently large fixed \(K\). Finite energy gives a dimension lower bound \(\sigma\) for the support. Indeed the potential is bounded on a subset of positive measure, which gives a ball mass bound there. This proves (1) once the first-disagreement estimates hold.

Let \(a=x_0\). From §1,
\[
   \partial_{\theta_a}H_w
          =\epsilon^2 c_a(x,y)I+O(\epsilon^3),\qquad
   c_a(x,y)=\sum_{j\ge0}r^{j+1}
             (\mathbf1_{x_j=a}-\mathbf1_{y_j=a}).
                                                               \tag{5}
\]
The centering term cancels. If \(q\ge3\), \(c_a\ge r-r^2/(1-r)>0\). Holding the other parameters fixed, integration along segments gives a lower Lipschitz bound \(c\epsilon^2\) in \(\theta_a\). Thus the parameter volume of \(\{|H_w|<t\}\) is at most a constant times \(\min(1,(t/\epsilon^2)^m)\), proving integrability. This finishes the \(q\ge3\) case.

At \(q=2\), the two coefficients \(c_a\) and \(-c_b\), where \(b=y_0\), are nonnegative. Both vanish only for the swapped tails
\[
                         x=(a,b,b,\ldots),\qquad
                         y=(b,a,a,\ldots).                       \tag{6}
\]
Outside any fixed neighborhood of these finitely many pairs their maximum is bounded below by compactness, so (5) applies with one of the two parameters. The next calculation handles the exceptional neighborhoods.

## 4. The binary square torus in any dimension

Let \(K\) act at \(r=1/2\) on the full first sine and cosine band of a square torus. Put \(t=(a+b)/2\), \(d=(a-b)/2\) for (6). These vectors have disjoint coordinate supports and \(|t|^2+|d|^2=m\). Let \(R=(I-T)^{-1}T\). For an unperturbed constant label \(a\) the state has expansion
\[
    B=\epsilon R D_a a+O(\epsilon^2),\qquad
    A=a+\epsilon^2(D_a^* R D_a a-2m a)+O(\epsilon^3).
\]
These follow by substitution into the two fixed point equations. For (6) the affine slow coordinates coincide at \(t\), and a single application to the opposite constant tail gives
\[
 \begin{split}
      A(x)-A(y)&=\epsilon^2(2m d-4D_t^*R D_t d)+O(\epsilon^3),\\
      B(x)-B(y)&=-4\epsilon T R D_t d+O(\epsilon^2).
 \end{split}                                                    \tag{7}
\]
Here \(D_a b=D_b a\). The order-two slow difference is unchanged under the alphabet perturbation, since the two affine digit sums in (6) agree for *every* alphabet.

Writing the labels of \(w\) oldest first as \(u_0,\ldots,u_{n-1}\), the first-order term of \(U_w\) is
\[
                  U_w=\epsilon\sum_{j<n} D_{u_j}^*(2T)^j+O(\epsilon^2).
\]
This follows by a single off-diagonal transfer in the derivative product. The order-two coefficient of \(b_w(v)\) depends only on \(A\), since the zero-strength step is block diagonal. Thus its contribution to the difference cancels at (6). By (7),
\[
 \epsilon^{-2}d\cdot H_w
   =2m|d|^2-4\left(\langle D_t d,R D_t d\rangle+
       \sum_{j<n}\langle D_{u_j}d,(2T)^j T R D_t d\rangle\right)+O(\epsilon).
                                                               \tag{8}
\]
The product \(D_t d\) is a sum of mutually orthogonal monomials \(f_i f_l\) with \(i\in\operatorname{supp}t,\ l\in\operatorname{supp}d\), each with coefficient of absolute value one. For distinct circle factors the squared norm is one and the heat multiplier is \(\tau=1/4\). For sine and cosine of the same factor these are \(1/2\) and \(1/16\). Squares are orthogonal to the listed monomials. In the projection of any \(D_{u_j}d\) onto these monomials the corresponding coefficient also has absolute value one. Consequently each monomial contributes at most its squared norm times
\[
           \frac{\tau}{1-\tau}
               \left(1+\frac{\tau}{1-2\tau}\right)
              =\frac{\tau}{1-2\tau}\le\frac12
\]
to the parentheses. The leading coefficient in (8) is therefore at least
\[
                  2m|d|^2-2|t|^2|d|^2=2|d|^4>0 .
\]

This sign holds for the order-two coefficient in a fixed neighborhood of (6), uniformly over prefixes and parameters. Indeed the states for tails agreeing for \(k\) symbols differ by \(O(\kappa^k)\) on the fixed complex strength disc, and \(P_w\) is uniformly Lipschitz there by (2), so Cauchy's estimate gives the same continuity for the coefficients. The order-zero difference paired with \(d\) is **nonnegative everywhere** for the given first digits, since each differing binary coordinate is ordered at \(r=1/2\). There is no order-one term. Thus \(d\cdot H_w\ge c\epsilon^2\) throughout these neighborhoods. Together with (5) off the neighborhoods this proves the generic binary claim.

## 5. A deterministic binary square on a circle

Here \(m=2\), \(f=(\sqrt2\cos x,\sqrt2\sin x)\), \(\|T\|=1/16\). We prove first-disagreement separation for the unperturbed square directly. Write the slow and fast expansions for a tail as
\[
      A=A^0+\epsilon^2 A^2+O(\epsilon^3),\qquad
      B=\epsilon B^1+O(\epsilon^2),
\]
using superscripts for coefficients. Subscripts \(k\) below refer to the tail starting at position \(k\), with label \(s_k\). The recursion gives
\[
   A_k^2=\tfrac12 A_{k+1}^2+\tfrac12 D_{s_k}^*B_{k+1}^1
                       - A_k^0(s_k\cdot A_{k+1}^0),\qquad
   B_k^1=T(B_{k+1}^1+D_{s_k}A_{k+1}^0).
\]
The second harmonic product formula yields \(|D_s a|=|s||a|/\sqrt2\) in the \(L^2\) norm, hence \(\|D_s\|=1\) for the square digits. As \(|A_k^0|\le\sqrt2\), we have \(\|B_k^1\|\le\sqrt2/15\). The total fast contribution to \(A_0^2\) has norm at most \(\sqrt2/15\). The prefix correction from \(U_wB\) has norm at most \(8\sqrt2/(7\cdot15)\) at order two, by the series in §4.

Consider an affine collision for two different first labels, so their \(A_0^0\) coincide. Choose a differing coordinate \(i\), orienting the first sequence to have initial sign \(+1\) there. Its remaining signs there must all be \(-1\), and for the other sequence the opposite holds. For the first sequence let \(t_k\) be its other digit and \(u_k\) the other coordinate of \(A_k^0\). The normalization term in coordinate \(i\) contributes
\[
      \sum_{k\ge1}2^{-k}(1+t_k u_{k+1})\ \ge\ \tfrac12 .
\]
In fact \(2u_k=t_k+u_{k+1}\) gives \(t_k u_{k+1}=2u_k^2-(1+u_{k+1}^2)/2\), which proves the inequality by summation. The second sequence contributes at most \(-1/2\) there. Each fast and prefix correction together has norm at most \((1+8/7)\sqrt2/15<0.203\). The denominator correction cancels because the affine coordinates coincide. Hence the second-order split in coordinate \(i\) is strictly positive uniformly at every affine collision.

Uniform coefficient continuity as in §4 and compactness extend the estimate to a neighborhood of the collision set, with the affine difference still nonnegative in the chosen coordinate. On its complement the affine vector separation is bounded below. Thus \(|H_w|\ge c\epsilon^2\) at every first disagreement, uniformly in \(w\). Equation (2) gives injectivity, and §§2–3 prove (1) without varying the alphabet.

## 6. A reversed split and an exact vector collision on the four-torus

The two-dimensional ordering argument has a concrete obstruction in eight coordinates. Keep \(q=2\), \(r=1/2\) on the square four-torus. Choose coordinate \(i\) to be the first cosine, keep its digit weight one, and give all seven others the same weight \(\eta\in[1/2,1]\). Compare a past with digit sequence \(+---\ldots\) in coordinate \(i\) to the past with \(-+++\ldots\) there. In each of the other seven coordinates both pasts have the same alternating signs \(t_k=(-1)^k\). The reflection \(x_1\mapsto\pi-x_1\) flips exactly letter \(i\). Thus the two forecast vectors in \(A\) coordinates agree except for opposite values of \(A_i\).

Take the first past. Its affine values in coordinate \(i\) are zero at \(k=0\) and \(-1\) at \(k\ge1\). In each other coordinate they are \(\eta t_k/3\). By the recursion in §5, the normalization contribution to \((A_0^2)_i\) is \(1-7\eta^2/3\). For each of the six labels \(j\) from other circle factors, the coefficient \(b_k=\langle f_i f_j,B_k^1\rangle\) satisfies
\[
              b_k=b_{k+1}/4-\eta t_k/6=-2\eta t_k/15
                       \quad (k\ge1).
\]
The second equality is the unique bounded solution. Thus \(s_{k,j} b_{k+1}=2\eta^2/15\) at every \(k\ge0\). Each such fast harmonic contributes \(2\eta^2/15\) after summation with weights \(2^{-k-1}\). For the second cosine and sine harmonics of the first circle, the two coefficients of \(B_k^1\) at \(k\ge1\) are respectively
\[
           \frac{1+\eta^2/3}{15\sqrt2},\qquad
           -\frac{2\eta t_k}{3\cdot17\sqrt2}.
\]
Indeed the two product inputs before the \(1/16\) heat multiplier are \((1+\eta^2/3)/\sqrt2\) and \(-2\eta t_k/(3\sqrt2)\). In \(A_i\) the constant cosine coefficient cancels because \(\sum_{k\ge0}2^{-k-1}s_{k,i}=0\). The sine coefficient contributes \(\eta^2/51\). Consequently
\[
          A_i=\epsilon^2\left[1-\frac{23}{15}\eta^2+
                  \frac{\eta^2}{51}\right]+O(\epsilon^4)
              =\epsilon^2\left[1-\frac{386}{255}\eta^2\right]+O(\epsilon^4).
\]
Only even powers occur because simultaneous translation by \(\pi\) reverses the band when the sign of \(\epsilon\) is reversed. The expansion and its \(\eta\)-derivative are uniform by analytic contraction.

For the **unperturbed cube** \(\eta=1\), the first past has the smaller forecast in coordinate \(i\) despite its larger first digit. At \(\eta=1/2\) it has the larger forecast. For every sufficiently small positive strength these two pasts have identical whole next-symbol probability vectors at a unique weight in this range,
\[
                     \eta_*(\epsilon)=\sqrt{255/386}+O(\epsilon^2).
\]
This follows by strict monotonicity of \(A_i/\epsilon^2\) in the indicated range and the implicit function theorem.

They still have distinct two-symbol laws. Indeed \(b_0=(b_1-\eta/3-\eta)/4=-3\eta/10\), and reflection negates this coefficient. For the next two sign vectors \(\xi,\xi'\) before digit weighting, the conditional moment \(\mathbb E[\xi_i\xi'_j\mid z]\) equals \(\epsilon^3 r\eta\langle f_i f_j,v(z)\rangle\), by the heat action on \(f_j\). Its difference between the pasts is \(-3r\eta^2\epsilon^4/5+O(\epsilon^5)\). Thus a complete one-step probability vector can lose predictive information at the critical step. The reversal at unit weights alone does not establish a collision at unit weights.
