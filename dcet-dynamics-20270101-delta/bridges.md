# Fourier cancellation in the chart parameter

Work in the weak cosine window at a **fixed positive** strength.
All frequency exponents below are absolute after making the window
sufficiently weak. Constants and thresholds of large frequency may
depend on strength. The actual stationary sign law \(\nu\) equals
its reversal \(\lambda\) by symmetry.

## 1. Three minors at a cut

Work in the orthonormal cosine basis \(e_0=1,e_1,e_2,\ldots\).
Use symmetric letters
\[
 M_s=K^{1/2}(1+s\epsilon f)K^{1/2},\quad
 N_i(w)=\langle E_i,(\wedge^i M_w)E_i\rangle,\quad
 E_i=e_0\wedge\cdots\wedge e_{i-1}.
\]
Here \(M_w\) is the ordered product, \(f=\sqrt2\cos x_1\) acts by
multiplication and \(K\) has eigenvalues \(r^{j^2}\).
Since \(K^{1/2}M_s=K(1+s\epsilon f)K^{1/2}\),
\(\nu[w]=2^{-|w|}N_1(w)\). Reversal transposes all products.
Set \(V_i(w)=(\wedge^i M_w)E_i/N_i(w)\). Then
\[
 N_i(uv)=N_i(u)N_i(v)\langle V_i(\bar u),V_i(v)\rangle,\qquad
 D(w)=N_1(w)N_3(w)/N_2(w)^2 .                                  \tag{B1}
\]
Here bars denote reversal. For \(i=1,2,3\) the vectors lie in an
\(O(\epsilon)\) ball about \(E_i\) in the affine slice with leading
coordinate one. The normalized letters contract there with ratios
\(1/2+O(\epsilon),1/8+O(\epsilon),1/32+O(\epsilon)\), respectively.
Indeed at zero the matrices are diagonal with simple top entry, and
the transverse norm divided by this entry gives the ratio. The
\(O(\epsilon)\) perturbations in operator norm preserve such balls for
large fixed radius coefficient by the strict gaps.

The same observations apply to
\[
 A_s=\wedge^2 M_s,\quad H_s=\wedge^2 A_s,\quad
 E=E_2,\quad J=e_0\wedge e_2,\quad F=E\wedge J .
\]
For \(H_s\) the leading vector is \(F\) and contraction rate
\(1/2+O(\epsilon)\), since the three largest eigenvalues of \(A_s\)
at zero are \(r,r^4,r^5\). By the bordered minor identity
\(\langle F,H_w F\rangle=N_1(w)N_3(w)\). Thus \(D(w)\) has successive
ratios \(1/8+O(\epsilon)\) on extension at either end. All infinite
vectors below use the contraction limits. Inner products in (B1)
are uniformly positive.

For every fixed \(\eta>0\) in a sufficiently weak window,
\[
  \nu\{z:G_p(z)\in I\}\le C_\epsilon |I|^{1-\eta}.                \tag{B2}
\]
This holds for all normalized charts and uniformly bi-Lipschitz changes
such as the corrected \(G_p\) of [January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md).
Indeed [the uniform word count (1)](intervals.md) gives at most
\(t^{-(S-1)_+-o(1)}\) competing words at width \(t\), where \(S\to1\).
Individual masses are at most \(t^{1-O(\epsilon)}\) up to constants
by one-letter probability and width bounds. For
\(x(w)=\langle e_1,V_1(w)\rangle\), (B2) also holds for a random
length-\(l\) word from \(\nu\) at interval lengths at least \(0.51^l\).
Indeed the infinite value of \(x\) is \(\epsilon/\sqrt r\) times the
empty scalar forecast in the scaled \(A\) coordinate, and the finite
truncation error is \(O(0.51^l)\).

## 2. Smoothing the logarithm of \(D\) by many cuts

For arbitrary fixed surrounding words \(a,b\), take \(u,v\) independent
words of length \(l\) sampled from their \(\nu\)-marginals. We claim
for \(\tau\ge2,\ l\ge10\log_2\tau\),
\[
 \left|\mathbb E\exp(i\tau\log D(auvb))\right|
                             \le C_\epsilon\tau^{-0.02}.          \tag{B3}
\]
At the cut \(au\mid vb\), by (B1), the phase divided by \(\tau\)
is a sum of functions of each variable alone plus
\[
 \sum_{i=1}^3 c_i\log\langle V_i(\bar u\bar a),V_i(vb)\rangle,
                          \qquad(c_1,c_2,c_3)=(1,-2,1).
\]
Divide each side into boxes fixing the nearest
\(d=\lfloor0.4\log_2\tau\rfloor\) signs to the cut. Within each box
pair the last two terms vary by \(O(0.14^d)=O(\tau^{-1.12})\),
and the first vectors have diameters \(O(0.51^d)=O(\tau^{-0.38})\).

In each first-vector box, differences from a fixed base have form
\(\Delta x\,h+O(0.09^d)\), with \(h=e_1+O(\epsilon)\) fixed and
\(\Delta x\) the change of first coefficient. Indeed for the common
word \(w\) of length \(d\), subtract its normalized image at \(e_0\)
from the image at \(e_0+\zeta\), \(\zeta\perp e_0\). This gives
\(P\zeta/(1+\langle V_1(\bar w),\zeta\rangle)\) with \(P\) the
normalized derivative at \(e_0\). Its first column divided by its
leading entry gives \(h\), since entries of \(P\) are bordered
two-minors divided by \(N_1(w)^2\). Thus \(P_{11}=N_2(w)/N_1(w)^2\).

The norm after subtracting \(h\) times the first row is bounded by
\(\|\wedge^2P\|/P_{11}\) via bordered minors. The normalized letter
derivatives along this orbit are within \(O(\epsilon)\) of the heat
diagonal on \(e_0^\perp\), so the numerator is at most
\((1/32+O(\epsilon))^d\), whereas
\(P_{11}\ge(1/2-O(\epsilon))^d\). Subtract two such estimates for
any base. Taylor expansion of \(\log\langle V_1,V'_1\rangle\)
about the bases gives up to constant and single-variable terms
\[
             c\,\Delta x\,\Delta y+O(\tau^{-1.12}),
                    \qquad c=1+O(\epsilon).
\]
The mixed derivative on the two near-\(e_1\) directions has the
indicated size, the third-order remainder is \(O(0.51^{3d})\),
and mixed errors involving \(0.09^d\) are smaller. Here
\(x=x(\bar u\bar a),\ y=x(vb)\).

Absorb single-variable phases into complex measures in each box.
Their variations satisfy (B2) at scale \(\tau^{-1.04}\) with
\(\eta=0.01\) since arbitrary continuations after \(l\) symbols
have negligible effect. Smooth by a probability bump at this scale,
losing \(O(\tau^{-0.04})\) times the box pair mass in the bilinear
exponential. Each resulting density has squared \(L^2\) norm at most
\(C_\epsilon\tau^{1.04\eta}\) times its box mass by the supremum bound.
Plancherel for the kernel \(\exp(i\tau cxy)\) gives a factor
\(O(\tau^{-1/2})\) times the two \(L^2\) norms. Summing square roots
of box masses costs at most \(2^{d/2}\) per side by Cauchy–Schwarz.
Thus \(O_\epsilon(\tau^{-1/2+1.04\eta+0.4})\) plus the smoothing
and phase errors proves (B3).

**Many cuts.** There is an absolute \(C_*\) such that if a random word
\(w\) under \(\nu\) contains a free segment of length at least
\(C_*\log_2 T\), \(T\ge 2\), then even conditionally on arbitrary
specified words before and after that segment
\[
       \sup_x\Pr\{|\log D(w)-x|\le 1/T\}\le C_\epsilon/T .          \tag{B4}
\]
To prove this, take \(100\) free blocks \(u_i v_i\) with halves of
length \(l=\lceil 30\log_2 T\rceil\) and intervening buffers of length
\(l\). Condition also on all other letters, including the buffers.
By repeated (B1) or the Gibbs property, the joint law of the remaining
halves is dominated by a constant times their independent product
law. This comparison is used on a positive event only.

Replace each block by a fixed reference word, one at a time.
By (B1) the change in \(\log D\) on varying one block depends up
to \(O(0.51^l)\) only on that block and the fixed context. Indeed
at a cut in the next buffer's far end, the right term cancels
and the change of the interaction term is \(O(0.51^l)\).
The left boundary is identical by reversal. Thus, up to an additive
constant and \(O(0.51^l)\), \(\log D(w)\) is a sum of the hundred
single-block functions with all other blocks held at reference.
For the independent law the characteristic function of this sum
on \(2\le|\tau|\le T\) is at most \(C_\epsilon |\tau|^{-2}\)
by (B3). Integrate the characteristic function against a scaled
squared-sinc majorant of an interval of length \(O(1/T)\), whose
Fourier transform is supported in \([-T,T]\) and bounded by
\(O(1/T)\). This proves (B4), absorbing the negligible approximation
error.

## 3. A Fourier estimate on the projective Cantor set

Write \(Z_p=V_2(p)-E\in E^\perp\) and let \(J_0:E^\perp\to
\wedge^2(\wedge^2\mathcal H)\) be the isometry \(x\mapsto E\wedge x\),
where \(\mathcal H\) is the cosine Hilbert space including constants.
Set
\[
 h_w=J_0^*H_w F/\langle F,H_w F\rangle .
\]
This vector is \(J+O(\epsilon)\). Bordered minors give exactly
\[
 Z_{wu}=Z_w+D(w)
 \frac{J_0^*H_wJ_0 Z_u}
 {\langle F,H_wF\rangle(1+\langle Z_{\bar w},Z_u\rangle)} .        \tag{B5}
\]
The operator \(J_0^*H_wJ_0/\langle F,H_w F\rangle\) differs from
\(h_w\otimes h_{\bar w}\) by \(O(0.52^{|w|})\) in norm. Indeed subtract
the product of the normalized leading column and leading row from
the whole normalized matrix. The remaining transverse block is
exactly the derivative of its normalized projective action at \(F\),
bounded by contraction. Compress by the isometry.

For \(g=J+O(\epsilon)\), \(z_*=O(\epsilon)\), the scalar law of
\[
 B(u)=\langle g,Z_u\rangle/(1+\langle z_*,Z_u\rangle),
                         \qquad u\sim\lambda ,
\]
satisfies \(\Pr\{B\in I\}\le C_\epsilon |I|^{1/4}\) uniformly for
the fixed bounds on these two vectors used here. To see this, the
transverse first-order perturbation of \(A_s E\) is a nonzero
multiple of \(s\epsilon J\), since only the \(1\)-to-\(2\) entry
can leave the leading plane. The normalized linear action on \(J\)
at zero has factor \(1/8\). Summing the uniform first-order
recursion shows that a first-sign split has \(J\)-component of
magnitude \(\gtrsim\epsilon\) and remaining transverse norm
\(O(\epsilon^2)\), since \(1/8<1/2\).

The derivative of one normalized letter preserves the
\(O(\epsilon)\)-slope cone about \(J\), by the next ratio \(1/2\)
for transverse to leading tangent speeds, and its leading factor
there is at least \(0.11\). Integrate along segments, keeping the
orientation, to get separation \(c_\epsilon(0.11)^n\) after \(n\)
common signs, including after applying the scalar quotient.
A length-\(n\) cylinder has mass at most \(0.51^n\). This proves the
claim.

**Fourier lemma.** Let \(f_0(Z)\) be a real function with bounded
first two derivatives on the small ball and assume
\[
                   |df_0(Z_w)h_w|\ge c_\epsilon>0                \tag{B6}
\]
for all sufficiently long prefixes. There is an absolute
\(\gamma>0\) for which
\[
           \left|\int e^{i\omega f_0(Z_p)}\,d\lambda(p)\right|
                         \le C_\epsilon(1+|\omega|)^{-\gamma}.    \tag{B7}
\]
Uniform bounds and starting lengths give uniform constants.

**Proof.** Take \(\omega\) large positive. Choose a sufficiently small
absolute \(\beta>0\) so that
\(n=\lfloor(1-\beta)\log_8\omega\rfloor\) satisfies
\(n/3\ge C_*\log_2(\omega^{2\beta})+3\) for large \(\omega\),
and also \(\omega^{2\beta}0.52^{\lfloor n/3\rfloor}\le\omega^{-\beta}\).
In a sufficiently weak window (B1) gives
\(\omega^{0.95\beta}\le\omega D(w)\le\omega^{1.05\beta}\)
for every word of length \(n\). Split \(p=wu\), keeping the first
and last \(d=\lfloor n/3\rfloor\) signs of \(w\) fixed. In this
conditional average replace the joint law by the conditional law
of \(w\) times the tail law given just the last \(d\) signs.
The total variation error is \(O(0.51^d)\) by (B1) applied to every
finite tail, since \(V_1(\bar w)\) varies this little.

By (B5), Taylor's inequality and contraction from the fixed ends,
uniformly in \(w,u\),
\[
 \omega f_0(Z_{wu})
       =\omega f_0(Z_w)+\omega D(w)c B(u)+O_\epsilon(\omega^{-\beta}).
\]
Here \(c\) is \(df_0(Z_w)h_w\) at one reference completion, and
\(g,z_*\) defining \(B\) are \(h_{\bar w},Z_{\bar w}\) there.
The errors are bounded by a constant times
\(\omega D(w)^2+\omega D(w)0.52^d\). In particular \(c\) is
bounded away from zero by (B6).

Write \(\sigma\) for the law of \(B(u)\) with the fixed conditional
tail distribution. It is bounded by a constant times the unconditional
law by (B1). For every \(T\ge2\),
\[
      \sum_{|l|\le T}\ \sup_{\xi\in[l,l+1]}
                     |\widehat\sigma(\xi)|^2\le C_\epsilon T^{3/4}.
\]
Indeed the one-dimensional Sobolev bound on each unit interval
reduces this to integrating squares of the transform and its
derivative. Both estimates follow by Gaussian majorization in
frequency and the \(1/4\) ball bound, since the derivative corresponds
to a bounded density times \(\sigma\).

The conditional probability of \(\omega D(w)c\) in any one unit
interval is \(O_\epsilon(\omega^{-0.95\beta})\) by taking logarithms
of absolute values and using (B4) at \(T=\omega^{0.95\beta}\).
The arguments all lie in \([-C_\epsilon\omega^{1.05\beta},
C_\epsilon\omega^{1.05\beta}]\). Therefore the conditional mean
of \(|\widehat\sigma(\omega D(w)c)|^2\) is
\(O_\epsilon(\omega^{(-0.95+1.05\cdot 3/4)\beta})\).
Cauchy–Schwarz after tail averaging proves (B7), for instance
with \(\gamma=0.05\beta\).

One can insert a bounded weight of the form
\(\langle v,V_1(p)\rangle\), \(\|v\|\le C\), in (B7).
Freeze it after the first \(n\) symbols at cost \(O(0.51^n)\)
and use the same proof. In particular this allows the true
conditional law of the tail given any prefix, by (B1).

## 4. Applying the lemma to sibling offsets

For \(Z\) close to zero define transverse vectors \(a,b\) by the
components \(b_i=Z_{0i},\ a_i=-Z_{1i}\), \(i\ge2\). Put
\[
 G(Z,x)=\frac{\sqrt r}{\epsilon}
       \frac{\langle e_1+b,V_1(x)\rangle}
            {\langle e_0+a,V_1(x)\rangle}.
\]
Then \(G(Z_p,x)=G_p(x)\) in the corrected coordinates of
[January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md).
Indeed \(E+Z_p=(e_0+a)\wedge(e_1+b)\) is the leading-normalized
plane of the two measurement rows. This follows by transpose
for finite \(p\) and then by continuity. The chart from
\(A\circ F_{\bar p}\) uses these rows before elimination of
their constant and first coefficients. The corrected ratio has
zero value, derivative one and zero second derivative along the
first-coordinate line through state zero, which uniquely fixes
the Möbius correction. In the symmetric coordinates that line is
\(e_0+\epsilon A e_1/\sqrt r\). This proves the formula.
For fixed strength \(G\) is uniformly smooth as a function of
\(Z\) and of the state \(V_1(x)\) on these balls.

For opposite first signs write
\(\Phi(Z)=G(Z,x)-G(Z,y)\). Whenever a sufficiently long \(w\)
satisfies \(|\Phi(Z_w)|\le\epsilon^4\),
\[
                 |d\Phi(Z_w) h_w|\ge c_\epsilon>0 .              \tag{B8}
\]
To see this, orient the first signs as plus and minus. In the
original scaled states the difference is \(H=\Delta+g\) as in
[January (D3)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md).
The small gap bound implies \(g_1=O(\epsilon^4)\):
the positive narrow-cone part contributes at least \(g_1/2\)
in the scalar quotient and \(\Delta\) contributes \(O(\epsilon^4)\)
by the endpoint and covector expansions.

Thus \(H_2=O(\epsilon^5)\), \(H_3=4C_0\epsilon^2+O(\epsilon^4)\)
with \(C_0>0\), \(\|H_{\ge4}\|=O(\epsilon^4)\) and
\(\|H\|=O(\epsilon^2)\). Compare \(w+\) and \(w-\). For their
pullback covector difference \(d\) and \(t=d_2\), the
[transition (T9)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/transition.md) bounds give
\(|d_3|\ge\epsilon|t|/2,\ \|d_{\ge3}\|\le2\epsilon |t|\);
also \(d_1=0\), \(|t|\asymp_\epsilon D(w)\). The last assertion
follows either by the wedge proof of
[January (14)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md) and bordered
minors, or directly from (B5): the \(J\) component of \(Z\)
is a fixed nonzero multiple of the second pullback coordinate and
the two one-digit inputs differ by \(\asymp\epsilon\) along \(J\).
The corrected denominator covectors differ by \(O(\epsilon^2|t|)\)
by [January (A3)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior2.md).
On the original scaled state ball, subtracting the two quotients
therefore gives the linear functional \(d\) plus a remainder of
Lipschitz norm \(O(\epsilon^2|t|)\), since the individual denominator
covectors are \(O(\epsilon^3)\). Pairing with \(H\) proves
\[
          |\Phi(Z_{w+})-\Phi(Z_{w-})|
                  \gtrsim \epsilon^3 |t| .
\]
But the secant displacement in (B5) is a bounded multiple of
\(D(w)h_w\) plus \(O(D(w)0.52^{|w|})\). Taylor expansion now gives
(B8), since the errors divided by \(D(w)\) tend uniformly to zero.

Consequently for such \(w,x,y\) the conditional law over the infinite
tail \(u\) satisfies
\[
 \left|\mathbb E\left[
 e^{i\xi(\Phi(Z_{wu})-\Phi(Z_w))}\mid w\right]\right|
          \le C_\epsilon(1+|\xi|D(w))^{-\gamma}.                 \tag{B9}
\]
Indeed use (B7) at frequency \(\xi D(w)\) with the conditional
weight above. The function of \(Z_u\) is the increment of \(\Phi\)
divided by \(D(w)\), extended by (B5) to the ball. It has uniformly
bounded first two derivatives. In \(C^1\) it differs from
\[
      d\Phi(Z_w)h_w\,
         \frac{\langle h_{\bar w},Z_u\rangle}
              {1+\langle Z_{\bar w},Z_u\rangle}
\]
by \(O_\epsilon(D(w)+0.52^{|w|})\). The quotient's derivative in
every direction \(h_v\) is \(1+O(\epsilon)\) on the ball.
Thus (B6) holds uniformly for large \(w\).

## 5. A linear sibling collision bound at every weak strength

**Theorem.** For the independent sign samples in this integral,
\[
 \iiint 1_{\{x_0\ne y_0,\ |T_p(x)-T_p(y)|\le t\}}\,
             d\nu(x)d\nu(y)d\lambda(p)\le C_\epsilon t .           \tag{B10}
\]
In particular one or both future laws may instead be conditional on
the past \(p\) by Gibbs domination. This estimate averages over actual
infinite histories and does not average strength or heat time.

**Proof.** It suffices to use \(G_p\) and the sign order \(+,-\).
Let \(\omega_0\) be the pushforward of this restricted product law by
\(G_p(x)-G_p(y)\). For dyadic \(R\) and any smooth cutoff \(a\)
supported in \(1/2\le|\xi|\le2\) we show
\[
    \left|\int a(\xi/R)\widehat\omega_0(\xi)\,d\xi\right|
                    \le C_\epsilon R^{-\delta}                   \tag{B11}
\]
with absolute \(\delta>0\) and bounded finitely many cutoff derivatives.
Throughout choose \(\eta>0\) so small that \(3\eta<\gamma/10\).
Shrink the window in (B2) and the word count accordingly.

Stop the history prefix \(w\) where \(D(w)\) first falls below
\(R^{-0.9}\), so \(D(w)\asymp R^{-0.9}\). Condition on \(w\);
all estimates will be uniform. Put \(G_w(x)=G(Z_w,x)\).
Divide the two future spaces into words of length
\(d=\lceil0.2\log_2 R\rceil\) with fixed representatives \(x_I\).
Write \(b=1/2+\kappa\) with \(\kappa>0\) arbitrarily small by
shrinking the window, so \(b\le0.51\) and all child ratios are in
\([1-b,b]\). Their states and \(G_w\) images have diameter
\(O_\epsilon(b^d)\);
call a pair near if its representative \(G_w\) values differ by at most
\(C_\epsilon'b^d\) for a sufficiently large fixed constant.
Otherwise, by (B5) the actual difference is at least \(b^d\)
for all continuations. Integrating in frequency first and integrating
by parts four times bounds the total far contribution by
\(O(R(R b^d)^{-4})\).

The near-pair graph has degree at most \(C_\epsilon R^\eta\)
on each side. Indeed split the possible neighbor interval, converted
to normalized chart coordinates, into \(O_\epsilon((b/(1-b))^d)\)
intervals of length \((1-b)^d\). All depth-\(d\) cylinders have
width at least this length. Their number meeting any one such
interval is at most the first-crossing count in
[the word estimate (1)](intervals.md), since every one reaching
it through its representative has a stopped descendant there.
The exponent can be made smaller than \(\eta\) by taking first
\(\kappa\) sufficiently small and then the window sufficiently weak.

For a box \(I\) put
\[
   F_I(\xi)=\int_{[I]}e^{i\xi G_w(x)}d\nu(x),\qquad
   H_I^2=C_\epsilon R^\eta\nu[I].
\]
For a sufficiently large constant, the \(L^2\) norm of \(F_I\)
on \([-2R,2R]\) is at most \(H_I\). The estimate remains true
with any measurable weight of modulus at most one in the integral.
Indeed Gaussian majorization costs at most
\(C R\int_{[I]}\int e^{-cR^2(G_w(x)-G_w(y))^2}d\nu(y)d\nu(x)\)
for the squared norm, and (B2) applies.

For \(p=wu\) put \(d_u(x)=G_{wu}(x)-G_w(x)\).
The transform on box \(I\) with the true chart is
\[
 e^{i\xi d_u(x_I)}(F_I(\xi)+E_{I,u}(\xi)),\qquad
 \|E_{I,u}\|_{L^2[-2R,2R]}\le C_\epsilon R^{-0.08} H_I .
\]
In fact \(|d_u(x)-d_u(x_I)|\le C_\epsilon D(w)b^d\)
by (B5) and smoothness in the two input vectors. Expand its
exponential in powers of \(\xi\) and apply the weighted \(L^2\)
bound termwise. The resulting factor is at most
\(\exp(C_\epsilon R D(w)b^d)-1=O_\epsilon(R^{-0.08})\).

In the product for a near pair \(I,J'\) all terms involving an error
therefore cost \(O_\epsilon(R^{-0.08})H_I H_{J'}\) after integration,
by Cauchy–Schwarz. The main term uses the two true offset phases at
the representatives, multiplied by \(F_I\overline{F_{J'}}\), which
is independent of \(u\). Average the phases by (B9), applicable for
large \(R\) because \(C_\epsilon'b^d\le\epsilon^4\). Since
\(|\xi|D(w)\asymp R^{0.1}\) on this band, the cost after integration
is at most \(C_\epsilon R^{-0.1\gamma} H_I H_{J'}\).
By the degree bound,
\[
          \sum_{\rm near} H_I H_{J'}\le C_\epsilon R^{2\eta}.
\]
This proves (B11) with a positive exponent. The argument bounds
the integral at zero offset; no uniform decay at distant translated
offsets is needed.

Finally majorize \(1_{[-t,t]}\) by a constant times a Gaussian of
scale \(t\). Its Fourier inversion is a constant times \(t\)
times the integral of \(\widehat\omega_0(\xi)e^{-c t^2\xi^2}\).
Split by a smooth dyadic partition of unity outside \([-1,1]\).
The rescaled cutoffs have uniformly bounded derivatives, including
the Gaussian factor. Summing (B11) and the bounded low-frequency
piece proves (B10). \(\square\)

## 6. Positive length at each positive-pressure parameter

Let \(\mu_S\) be the equilibrium probability of \(S\phi\) with
\(P(S\phi)=0\), and \(\sigma_p=(T_p)_*\mu_S\).

**Theorem.** At **each** sufficiently weak parameter with \(S>1\),
for \(\mu_S\)-almost every infinite history \(p\) the measure
\(\sigma_p\) has an \(L^2\) density, and its support has positive
length in every nonempty relatively open piece. In particular this
holds throughout the disconnected positive-pressure range.
Quantitatively, writing \(K_p=T_p(\Sigma)\),
\[
   \int |K_p|^{-1}\,d\mu_S(p)
      \le\int\left\|\frac{d\sigma_p}{dy}\right\|_2^2d\mu_S(p)
      \le C_\epsilon\big(1+(S-1)^{-1}\big).                      \tag{B12}
\]
The estimate concerns this ensemble. Constants need not be uniform
as the parameter varies. At \(S=1\),
\[
 \int\frac{(\sigma_p\times\sigma_p)\{|x-y|\le t\}}{t}\,
                  d\mu_S(p)\le C_\epsilon\log(2/t).               \tag{B13}
\]
The [zero-length theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior2.md)
at equality concerns all charts.

### Changing both sampling laws

For \(i=1,2\) use the one-sided potential
\[
  \varphi_i(z)=\log\langle E_i,(\wedge^i M_{z_0})V_i(\sigma z)\rangle .
\]
Taking sums telescopes, giving
\(\exp S_n\varphi_i(z)\asymp N_i(z|_n)\) by (B1).
Since \(N_2/N_1^2\) is the first normalized derivative entry, it is
comparable to \(a_w=\exp S_{|w|}\phi(z)\) uniformly on \([w]\).

This is also the bordered minor calculation in
[January §9](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md).
Thus \(\mu_S\) is also Gibbs for \(S(\varphi_2-2\varphi_1)\),
whose variations are \(O(0.51^k)\) by the projective contractions.
It is reversible since the two minors are unchanged by reversal
and hence the reversed law satisfies the same Gibbs bounds.

Normalize this potential by the positive Hölder transfer eigenfunction,
using the full-shift Gibbs theorem in
[the pressure calculation](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/dimensions.md).
The normalized potential \(\Psi\) has variations \(O(0.52^k)\).
Indeed iterated transfer sums on \(1\) have uniformly bounded
log variation \(O(0.51^k)\) by geometric summation, and one can
pass to their normalized limit. In particular the tail after
a prefix \(w\) has density \(\exp S_{|w|}\Psi(wu)/\mu_S[w]\)
relative to \(\mu_S(du)\), by invariance of the normalized transfer law.
These densities are bounded above and below and have variations
\(O(0.52^k)\) in \(u\) uniformly in \(w\). If prefixes agree on their
last \(d\) signs the two densities differ by \(O(0.52^d)\):
after cancellation of the shared suffix terms the log ratio varies
by this much, and both densities integrate to one.

Now (B2) for \(S\ge1\) follows by the very same competing word bound
and the stopped masses \(\asymp t^S\). In (B3) use reversibility.
In (B4) use the Gibbs bound for concatenations. In §3 the mass of
a length-\(n\) cylinder is at most \(C_\epsilon 0.51^n\).
In (B7) use the conditional densities just proved for tail replacement,
and allow any bounded weight with variations \(O(0.52^k)\) by
freezing after \(n\) signs. In particular the conditional version (B9)
remains valid. Section 5 then proves (B10) with all three laws
replaced by \(\mu_S\).

### Summation at comparable widths

Write \(H(p,s)\) for the two-future sibling probability at precision
\(s\), with inputs \(\mu_S\). We have
\(\int H(p,s)\,d\mu_S(p)\lesssim_\epsilon \min(1,s)\).
Split two samples according to their exact common word \(w\).
The restriction formula and the conditional Gibbs bound give the
upper estimate
\[
   C_\epsilon\sum_w\mu_S[w]^2\int H(\bar w p,C_\epsilon t/a_w)
                                                    \,d\mu_S(p)
\]
for the integrated pair probability. Use \(a_w=N_2(w)/N_1(w)^2\)
here, so \(a_{\bar w}=a_w\), and group by
\(2^{-l-1}<a_w\le2^{-l}\). One factor of \(\mu_S[w]\) costs
\(O_\epsilon(2^{-lS})\). By reversibility and the two-sided
conditional density bound, the other factor converts the integral
into at most a constant times the integral of
\(H(p,C'_\epsilon t2^l)\) on \([\bar w]\).
For each fixed \(l\) these cylinders have bounded multiplicity,
since the successive ratios of \(a_{\bar w}\) are uniformly close
to \(1/2\). Hence the upper estimate is at most
\[
       C_\epsilon\sum_{l\ge0} 2^{-lS}\min(1,t2^l).
\]
This proves (B13) at equality and gives the asserted mean square
bound when \(S>1\) by the geometric sum. More explicitly the
squared norms of the dyadic density approximants increase and have
means bounded by this pair estimate divided by the mesh. Thus almost
surely they stay bounded, giving an \(L^2\) density by weak compactness
and the same integrated bound by monotone convergence. Full support
of \(\mu_S\) means every nonempty relative open piece has positive
mass and thus positive length. Cauchy–Schwarz gives the inverse-length
estimate.

This does not show interior in the disconnected range. It also does
not place any prescribed finite or infinite chart in the full-measure
set of (B12).

## 7. Positive Sobolev order in the same ensemble

At every parameter of (B12) one in fact has
\[
              \int\|d\sigma_p/dy\|_{H^s}^2\,d\mu_S(p)<\infty
                        \quad\text{for some }s>0.                \tag{B14}
\]
It is important here to keep the sign cancellation of the frequency
band on the short common prefixes. All measures in this section
refer to \(\mu=\mu_S\).

Take a nonnegative smooth cutoff \(a\) supported on
\(1/2\le|\xi|\le2\), positive on a subannulus whose dyadic dilates
cover the nonzero line. It suffices by Plancherel to show polynomial
decay of
\[
    \int\int a(\xi/R)|\widehat\sigma_p(\xi)|^2\,d\xi\,d\mu(p).
\]
The corresponding spatial kernel \(K_R(t)=\int a(\xi/R)e^{i\xi t}d\xi\)
satisfies
\[
     |K_R(t)|+|t K_R'(t)|\lesssim R(1+R|t|)^{-4}.                \tag{B15}
\]
Split pairs by exact common word \(w\) of length \(n\).

For \(n>0.01\log_2R\), (B15) and the last width summation of §6
bound the contribution in absolute value by
\[
 C_\epsilon\sum_{l\ge0.009\log_2 R-O(1)}
                    2^{-lS}\min(R,2^l)
              \lesssim_\epsilon R^{-0.009(S-1)} .
\]
Indeed \(a_w\le0.51^n\) and (B10) gives the same bound for the
decaying kernel as for the ball kernel by dyadic summation in distance.

Fix now \(n\le0.01\log_2R\), and change variables to \(q=\bar w p\).
For this fixed length the words are disjoint cylinders in \(q\).
Let \(g_u\) be the density of the conditional tail after \(u\) relative
to \(\mu\), as in §6. The entire contribution at this depth is
\[
 \int \frac{\mu[w]}{g_{\bar w}(p)}
    \iint_{x_0\ne y_0}
      K_R\big(W_w(p)(T_q(x)-T_q(y))\big)\,
        g_w(x)g_w(y)d\mu(x)d\mu(y)d\mu(q),                      \tag{B16}
\]
where \(w,p\) are now determined by \(q\). This follows because
the pair pays \(\mu[w]^2\) and changing to \(q\) costs
\(1/(\mu[\bar w]g_{\bar w}(p))\).

Write \(T_q=m_q\circ G_q\) by the normalized fractional linear
formula in [January §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md).
The derivative and inverse derivative of \(m_q\) are uniformly
bounded on the relevant fixed interval, as is its second derivative.
Its coefficients vary by \(O_\epsilon(0.52^j)\) after \(j\)
common signs by (B1), (B5) and the formula there for the normalizer.
The same variation bound holds for each log child width as a function
of history by the endpoint expressions. Summing geometric variations
of log child widths gives it for \(\log W_w(p)\) as a function of
\(p\), uniformly in \(w\).

Condition on the first prefix \(v\) of \(q\) reaching \(D(v)\le
R^{-0.9}\). Its length is at least \(0.27\log_2R\) for a sufficiently
weak window. In particular \(w\) is fixed, and \(p\) is fixed through
at least \(0.26\log_2R\) digits. Use the future boxes of §5 relative
to \(G_v\). For each pair of boxes freeze \(1/g_{\bar w}(p)\) and
\(W_w(p)\) at a fixed completion of \(v\), and freeze also the
positive secant factor
\[
     \frac{m_q(G_q(x))-m_q(G_q(y))}{G_q(x)-G_q(y)}
\]
at that completion and the box representatives, using the derivative
at coincidence. Each relative error is \(O_\epsilon(R^{-0.15})\)
by the variation bounds and box diameters. Leave the difference
\(G_q(x)-G_q(y)\) itself unchanged. The resulting frozen argument
of \(K_R\) is \(c_{IJ'}(G_q(x)-G_q(y))\) with
\(c_{IJ'}\asymp_\epsilon a_w\).
By (B15) the absolute error integrated in (B16) costs at most
\[
   C_\epsilon R^{-0.15}
     \iiint_{x_0\ne y_0}
       R(1+c_\epsilon R^{0.98}|T_q(x)-T_q(y)|)^{-4}
                        d\mu(x)d\mu(y)d\mu(q)
             \lesssim_\epsilon R^{-0.13}
\]
using \(a_w\ge R^{-0.02}\) at these depths, bounded weights and
(B10) of §6.

For the frozen contribution condition again on \(v\). In each
box pair change frequency to \(\zeta=c_{IJ'}\xi\). The prefactor
\(\mu[w]/c_{IJ'}\lesssim_\epsilon a_w^{S-1}\) is bounded and the
remaining weights \(g_w(x),g_w(y)\) are fixed bounded functions.
We can now repeat the conditional estimate in §5, with the
following explicit modifications.

* The band has \(|\zeta|\asymp_\epsilon R a_w\) between constant
  multiples of \(R^{0.98}\) and \(R\). Far pairs are negligible
  by (B15), since \(R^{0.98}b^d\) grows at least as \(cR^{0.78}\).
  The \(L^2\) estimate on the larger band \(|\zeta|\le C_\epsilon R\)
  still gives \(H_I^2=C'_\epsilon R^\eta\mu[I]\), with the same
  error factor \(O_\epsilon(R^{-0.08})\) for the variable offset
  within a box.
* In the main term for each near pair one has
  \(|\zeta|D(v)\gtrsim_\epsilon R^{0.08}\). Formula (B9) thus
  gives \(O_\epsilon(R^{-0.08\gamma})\) before summing, at cost
  \(H_I H_{J'}\). The frozen prefactor and frequency cutoff can
  differ between pairs, since these estimates bound the integral
  for each pair separately before summing.

The degree bound of §5 therefore gives
\(O_\epsilon(R^{-0.08\gamma+2\eta})\) at this depth, choosing
\(\eta<0.01\gamma\) throughout. There are only \(O(\log R)\)
short depths. Together with the long-depth estimate this gives
(B14), for example for any
\(0<s<\min(0.004(S-1),0.02\gamma)\).
This positive regularity is consistent with the obstruction near
protected singleton points in [the uniform congestion note](intervals.md).
It lies below the continuity threshold.
