# Critical forecasts, exact inversion and the density seen from length

For the weak positive critical cosine law, every prescribed chart
has the absolute arcsine prefix-success curve (F19). At precision
\(e^{-l}\) the scalar entropy is
\(l-v\sqrt{2l/(\pi\chi)}+\tfrac12\log(1+l)+O(1)\).
This logarithmic term has a geometric counterpart. At ordinary
length points, multiplying cell densities by the square root of
the number of bits gives a finite positive lower envelope on the
support, with unbounded upward excursions. Clipping that envelope
and renormalizing recovers the original singular law.

The main proof chain is §§1–4 here, [the mixture and suffix
argument AC §§1–5](contact.md), then §§5–6 here together with
the previously established posterior saturation criterion.
The Fourier bound treats two forecasts at **one common input**.
The mixture step uses it to control an entropy increment before
a heavy reading. This avoids needing high-frequency cancellation
from an arbitrarily short random history.

* §§7–13 prove the exponential error bounds, the single-mesh
  logarithmic correction and the decoding entropy through the
  endpoint, including its fourth-root and logarithmic terms.
* §§14–22 construct the length density, the clipped inverse (F56)
  and the sharp integral test (F64) for its upward excursions.
* §§23–26 give the exact diffuse posterior on typical length
  fibers, its strong approximation (F76), the reciprocal test
  (F77) and reconstruction of the input from the ordered space of
  continuously weighted measurements. The stationary exact inverse
  and the diffuse posterior refer to different sampling measures.
* §27 obtains the ordinary tail coefficient after averaging over
  histories. For one prescribed chart the proved coefficient
  is for clipped integrals, with two-sided ordinary tail bounds.
  §§28–29 give the lower-envelope inverse in higher dimensions,
  even under unknown bi-Lipschitz mixing of the coordinates. For
  \(k\) independent critical factors the density normalization has
  power \(k/2\), the clipping integral has logarithmic power \(k\),
  and the almost sure small-information exponent on the exact
  fibers is \(1/k\).

## Fourier separation of two forecasts on the same input

Work at any fixed positive strength in a sufficiently weak cosine
window. Use the symmetric matrices, normalized columns, minor notation
and sign law of [bridges §§1–3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md).
The histories \(p,q\) below are arbitrary, finite or infinite. Write
\[
 V_1(p)=e_0+u_p,\quad V_2(p)=(e_0+a_p)\wedge(e_1+b_p),\quad
 a_p,b_p\perp e_0,e_1,\quad
 H(p,q)=|u_{p,1}-u_{q,1}|+|b_{p,2}-b_{q,2}|.
\]
Use the affine normalization \(T_p\) with endpoint values 0 and 1.
For arbitrary \(s,t>0\) set
\[
             D=|s-t|+\min(s,t)\,\epsilon H(p,q).
\]

**Theorem F.** There is an absolute \(\gamma>0\) such that
\[
 \left|\int e^{i\xi(sT_p(x)-tT_q(x))}g(x)\,d\nu(x)\right|
                \le C_\epsilon(1+|\xi|D)^{-\gamma}.             \tag{F1}
\]
Here \(|g|\le1\) can depend arbitrarily on up to
\(\lfloor\frac14\log_2(2+|\xi|D)\rfloor\) initial digits of \(x\).
One may also multiply by a uniformly bounded function with variations
\(O(0.52^j)\) after \(j\) common digits. In particular these estimates
allow the conditional sign law given any earlier word. Translations
of either forecast are immaterial. If \(p\ne q\) with \(k\) common
initial digits (allowing termination), then
\[
              D\ge |s-t|+c\min(s,t)\epsilon^2(0.11)^k .          \tag{F2}
\]

The Fourier variable here acts on the **difference at one common
input**. There is no averaging over charts. This allows arbitrary
correlation of translations, dilations and histories in a later
mixture calculation.

## 1. Directions and their distortion

The normalized \(M_i\)-action on \(u\in e_0^\perp\) is denoted by
\(L_i(u)\), so \(u_{ix}=L_i(u_x)\). Let \(h_x=e_1+b_x\). Since the
line column lies in the plane column,
\[
 u_{p,\ge2}=a_p+u_{p,1}b_p,\qquad
 DL_i(u_x)h_x=\lambda_i(x)h_{ix},\qquad
                     \lambda_i(x)=r+O(\epsilon)>0.              \tag{F3}
\]
In fact the latter is the tangent of a projective line, with its
first coordinate giving the multiplier. Both formulas include finite
words by the same argument, then pass to infinite words by uniform
contraction. Define for \(u\) in the small state ball
\[
 Q_p(u)=\frac{\langle h_p,u\rangle}{1+\langle u_p,u\rangle},
 \qquad B_p=Q_p(u_{+^\infty})-Q_p(u_{-^\infty}).
\]
Then
\[
 T_p(x)=\frac{Q_p(u_x)-Q_p(u_{-^\infty})}{B_p},
                   \qquad B_p\asymp\epsilon .                   \tag{F4}
\]
Indeed by symmetry the denominator row of the original measurement
after the reversed word is proportional to \(V_1(p)\), and subtracting
its multiple from the numerator to remove the constant gives a row
proportional to \(h_p\). The positive factor cancels on endpoint
normalization. This proves (F4) for finite histories, then for all
histories by continuity. We use \(T_p(u)\) also for the right hand
side viewed as a function of state \(u\).

Here are useful uniform estimates. Each of \(u_p,b_p\) is
\(O(\epsilon)\), and
\[
 \|u_{p,\ge2}\|+\|b_{p,\ge3}\|+\|a_p\|=O(\epsilon^2),\qquad
 \|\Delta u_{\ge2}\|+\|\Delta b_{\ge3}\|+\|\Delta a\|
                                      \le C\epsilon H(p,q),     \tag{F5}
\]
where \(\Delta\) denotes subtraction at \(p,q\). For the plane, use
the slope cone from [bridges §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md)
around \(J=e_0\wedge e_2\). At a first digit discrepancy the leading
component is comparable to \(\epsilon\), all other components
\(O(\epsilon^2)\), also if one history terminates. In detail, the
linear-in-\(\epsilon\) term of the normalized two-minor action at
\(e_0\wedge e_1\) points along \(J\), with nonzero coefficient times
the sign. Its iterations give
\[
 b_{x,2}=\epsilon\,c_r\sum_{j\ge0}r^{3j}x_j+O(\epsilon^2),
 \qquad
 u_{x,1}=\epsilon\sqrt r\sum_{j\ge0}r^j x_j+O(\epsilon^2),       \tag{F6}
\]
where \(c_r=r^{3/2}/\sqrt2\), and terminating digits afterwards
contribute zero. These uniform expansions follow by iterating the
first-order recursions, whose factors are bounded away from one.
The derivative of the normalized two-minor action at zero strength
has leading factor \(r^3\) and next norm \(r^4\). Thus for a large
fixed cone coefficient the slope bound \(C\epsilon\) persists on
integration along a segment, with the oriented leading component
multiplied by a number in \([0.11,0.14]\). This gives the plane
claims of (F5) and (F2). The line claims follow from (F3).

The same estimates imply
\[
     H(ip,iq)\asymp H(p,q),\qquad
     \|T_p-T_q\|_\infty+|B_p-B_q|/\epsilon
                                        \le C\epsilon H(p,q).   \tag{F7}
\]
For the first one, the second plane coordinate has the lower factor
just proved, and the new difference in the line's first coordinate
is \(r\Delta u_1+O(\epsilon^2 H(p,q))\), directly from the first two
rows of \(M_i\) and (F5). For the second one, the numerator difference
in \(Q\) is \(O(\epsilon^2 H)\) on actual states since \(b\) is
transverse, and the denominator difference is \(O(\epsilon H)\).
Now use (F4).

## 2. A uniform small-derivative test

Assume \(D>0\), set \(F=(sT_p-tT_q)/D\) on the state ball, and put
\[
                         U(x)=dF(u_x)h_x .
\]
For each fixed strength, \(\|F\|_{C^2}\le C_\epsilon\) uniformly.
This follows from (F4)–(F7) by subtracting the rational functions on
the small ball. We claim that for an absolute \(\alpha>0\)
\[
                         \nu\{|U|\le v\}\le C_\epsilon v^\alpha,
                                            \quad 0<v<1.         \tag{F8}
\]

First every member of the family admits an entire cylinder of some
fixed absolute length on which \(|U|\ge c/\epsilon\). To see this set
\(S=\epsilon s/B_p,\ T=\epsilon t/B_q,\ m=\min(S,T)\).
By (F7),
\[
                    |S-T|+m\epsilon H(p,q)\asymp D.
\]
Differentiating \(Q_p\) in direction \(h_x\) gives
\[
 dQ_p(u_x)h_x=
 \frac{1+\langle b_p,b_x\rangle}{1+\langle u_p,u_x\rangle}
 -\frac{\langle h_p,u_x\rangle\langle u_p,h_x\rangle}
               {(1+\langle u_p,u_x\rangle)^2}.
\]
Its expansion is \(1+b_{p,2}b_{x,2}-2u_{p,1}u_{x,1}+O(\epsilon^4)\).
The remainder changes by at most \(C\epsilon^3 H(p,q)\) on changing
the history, by (F5) term by term. Thus
\[
 \epsilon D U(x)=S-T+
       m\big(\Delta b_2\,b_{x,2}-2\Delta u_1\,u_{x,1}\big)
                     +O(\epsilon^2D).                           \tag{F9}
\]
The three test points \(+^\infty,-^\infty,+-^\infty\) have
noncollinear pairs \((b_{x,2}/\epsilon,u_{x,1}/\epsilon)\), with
determinant of the augmented three rows bounded away from zero.
Indeed in (F6) at \(r=1/2\) the third point has second coordinate
zero and nonzero first coordinate, while the first two are opposite
with nonzero second coordinate. The three coefficients in (F9),
after using these scaled coordinates, have sum of absolute values
comparable to \(D\). This gives the assertion at one test point and
on a whole fixed cylinder by the uniform geometric variations in
(F6) and the small uniform remainder.

Second the same argument can be restarted at **every** descendant.
Restrict to input \(ix\). Up to additive constants the new pair is
\((ip,sW_i(p)),(iq,tW_i(q))\), where \(W_i\) is the child width.
Its new separation \(D_i\) satisfies
\[
                           D_i\asymp D .                         \tag{F10}
\]
Indeed \(W_i\asymp1\) with \(|W_i(p)-W_i(q)|\le C\epsilon H(p,q)\)
by (F7), so the new absolute scale difference is at most a constant
times \(D\), and at least \(c|s-t|-C\min(s,t)\epsilon H(p,q)\).
The new second term of \(D_i\) is comparable to the original second
term by (F7). The affine restriction holds on the state ball by
the projective row identity proving (F4). By (F3) the parent \(U(ix)\)
is the child's normalized derivative at \(x\) times
\(D_i/(D\lambda_i(x))\), hence in absolute value at least \(c_0\)
times the child's, for an absolute \(0<c_0<1\).

Consequently in each length-\(j\) cylinder there is a subcylinder
of a fixed additional length \(L\) with \(|U|\ge c c_0^j/\epsilon\).
The conditional probability of that subcylinder is at least a fixed
positive constant, by the one-letter probability bounds. Removing
these subcylinders successively at \(j=0,L,2L,\ldots\) while the
lower bound exceeds \(v\) proves (F8).

## 3. Smoothing the scalar width

Write \(A(w)=N_2(w)/N_1(w)^2\), using the symmetric minor notation.
The smoothing estimate [bridges (B4)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md)
applies verbatim to \(\log A\). Explicitly for an absolute \(C_*\)
and a free segment of length at least \(C_*\log_2 L\) in \(w\),
conditionally on arbitrary words on both sides of the segment,
\[
        \sup_y\Pr\{|\log A(w)-y|\le1/L\}\le C_\epsilon/L,
                                              \qquad L\ge2.      \tag{F11}
\]
To detail why the earlier proof transfers, in the logarithmic cut
identity replace the coefficient vector \((1,-2,1)\) by
\((-2,1,0)\). The second-plane term has the same \(0.14^j\)
variation at \(j\) common digits, and the third term is absent.
The mixed linearized phase from the first column has coefficient
\(-2+O(\epsilon)\), bounded away from zero, so the same Plancherel
bound at a single cut gives \(O_\epsilon(|\tau|^{-0.02})\) for
two independent free halves of length at least
\(10\log_2|\tau|\). All buffer replacement errors for \(\log A\)
are still \(O(0.51^l)\) with buffers of length \(l\). Conditioning
on the buffers, use domination by independent halves for the positive
small-interval event, freeze the other blocks at reference as in
(B4), and take 100 independent blocks. The integrable bound
\(C_\epsilon(1+|\tau|)^{-2}\) through frequency \(L\), with
\(l=\lceil30\log_2L\rceil\), gives (F11) by the band-limited interval
majorant there.

For any word \(w\), uniformly in tails \(z\), one has
\[
 u_{wz}=u_w+A(w)\big(h_w Q_{\bar w}(u_z)
                                      +O_\epsilon(0.14^{|w|})\big).
                                                                  \tag{F12}
\]
Indeed the normalized derivative of the \(M_w\)-action at \(e_0\)
is the compression of \(\wedge^2 M_w/N_1(w)^2\) by
\(u\mapsto e_0\wedge u\). Divide this matrix by \(A(w)\).
Subtracting the product of its uncompressed normalized leading
column and leading row leaves the transverse derivative of the
two-minor projective action, of norm \(O(0.14^{|w|})\). Compressing
the retained rank-one matrix gives \(h_w\otimes h_{\bar w}\).
The exact projective difference divides the derivative applied to
\(u_z\) by \(1+\langle u_{\bar w},u_z\rangle\). This proves (F12).

## 4. Proof of Theorem F

Take \(\Omega=|\xi|D\) large, absorb the sign of \(\xi\) into the
phase, and use \(\Omega F\) as the phase. Fix an absolute
\(\beta>0\) sufficiently small, and let
\[
 n=\lfloor(1-\beta)\log_2\Omega\rfloor,\qquad d=\lfloor n/3\rfloor.
\]
Choose \(\beta\) so \(n-2d\ge C_*\log_2(\Omega^{2\beta})\) and
\(\Omega^{2\beta}0.51^d\le\Omega^{-\beta}\) for large \(\Omega\).
Shrinking the weak window if necessary, the one-letter ratios for
\(A\) tend uniformly to \(1/2\), giving
\[
       \Omega^{0.95\beta}\le\Omega A(w)\le\Omega^{1.05\beta}
                                               \quad(|w|=n).
\]
Write \(x=wz\), condition on the first and last \(d\) digits of
\(w\), and freeze \(g\) on the first \(d\) digits. This is exact
for the finite-digit weight for large \(\Omega\), with error
\(O(0.52^d)\) for the extra varying factor. Replace the conditional
tail law given \(w\) by the conditional law given its last \(d\)
digits. The total variation cost is \(O(0.51^d)\) by the exact
likelihood \(\langle V_1(\bar w),V_1(z)\rangle\) from (B1).

Evaluate \(c=dF(u_w)h_w\) and \(Q_{\bar w}\) at any one reference
completion of the frozen ends, writing \(Q_*\) for this fixed
quotient. By (F12), Taylor's theorem and exponential forgetting,
\[
        \Omega F(u_{wz})=\Omega F(u_w)+
                    \Omega A(w)c\,Q_*(u_z)+O_\epsilon(\Omega^{-\beta}).
\]
Indeed the error is at most a constant times
\(\Omega A(w)^2+\Omega A(w)0.51^d\). The same freezing changes
\(U(x)\) by \(O_\epsilon(0.51^d)\). Thus the total probability of
frozen ends with \(|c|<\Omega^{-0.05\beta}\) is
\(O_\epsilon(\Omega^{-0.05\alpha\beta})\) by (F8).

For the remaining ends let \(\sigma\) denote the law of \(Q_*(u_z)\)
under the replaced tail distribution. Its interval bound is
\(C_\epsilon |I|^{0.9}\) by [bridges (B2)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/bridges.md),
(F4) and the uniform Gibbs comparison. As in (B7), Gaussian
majorization followed by the unit-interval Sobolev inequality gives
\[
        \sum_{|j|\le L}\sup_{\eta\in[j,j+1]}
                 |\widehat\sigma(\eta)|^2\le C_\epsilon L^{0.1}.
\]
For clarity the integral of the squared transform on the enlarged
band is bounded by a constant times
\(L\iint e^{-c'L^2|x-y|^2}d\sigma(x)d\sigma(y)\), and the same
bound applies to its derivative since the measure has bounded
support. The argument \(\Omega A(w)c\) has magnitude between
\(\Omega^{0.9\beta}\) and \(C_\epsilon\Omega^{1.05\beta}\).
Conditionally on the frozen ends, (F11) gives probability at most
\(C_\epsilon\Omega^{-0.9\beta}\) for each unit interval by taking
logarithms of absolute values. Hence the conditional mean squared
transform is \(O_\epsilon(\Omega^{-(0.9-0.105)\beta})\). Take the
square root, add the bad-end and freezing errors, and obtain (F1)
with an absolute positive exponent. The case \(D=0\) is trivial.

## 5. A deterministic barrier for all initial charts

We now use [Theorem AC](contact.md), whose mixture estimates use
Theorem F above. This section depends only on its following interface.
Fix a sufficiently weak positive **critical** experiment, \(h=\chi\).
Let \(q\) be any finite or infinite starting chart. For width
\(W_w=W_w(q)\) write \(\tau_j\) for the first depth at width at
most \(2^{-j}\). Set \(\tau_0=0\). Let \(\mathcal D_j\) be any
translated dyadic grid at level \(j\) and use \(I^\pm\) for the two
children of \(I\). For \(L\) large, \(K=\lceil A L\rceil\) with
the absolute \(A>1\) in AC, take \(j\ge3K+2\). Suppose an event
\(E\) is determined by the word stopped at \(\tau_{j-K-2}\)
and each admitted stopping word \(w\) has \(\nu[w]\le B W_w\),
\(B\ge1\). Write \(m=(T_q)_*(1_E\nu)\). The required estimate is
\[
 \sum_{I\in\mathcal D_j:\ 2^j m(I)\ge B 2^{40K}}
       |m(I^+)-m(I^-)|\ \le C_\epsilon 2^{-c_0 L}.              \tag{F13}
\]
It suffices that this hold in mean over a uniform common grid
translation. The proof also works for any fixed constant in
place of 40 after increasing it to at least 4.

Write \(Z_i=x|_i\) for the sampled prefix, and let
\[
 R_i(q,x)=\log\frac{\nu[Z_i]}{W_{Z_i}(q)},\qquad
 \mathcal M_j(q,x)=\max_{0\le i\le\tau_j}R_i(q,x),\qquad
 D_j=\log\big(2^j(T_q)_*\nu(I_j)\big),
\]
where \(I_j\) is the cell containing \(T_q(x)\). All logarithms of
probabilities are natural.

**Theorem FB.** There are \(C,c>0\) such that for every \(J\ge0\)
and \(u\ge1\),
\[
 \Pr_\nu\{|D_J-\mathcal M_J|>u\}
                    \le C(1+J)^2e^{-cu}.                        \tag{F14}
\]
The estimate is uniform in the initial chart and the grid translation.
It also holds with the corresponding changes for arbitrary mesh in
\((0,1]\).

**Proof.** Fix a deterministic log barrier \(y\ge0\). Use nested
grids, and at each \(j\ge3K+2\) impose the survival event
\[
 E_j^y=\big\{R_i\le y\text{ for every }0\le i\le\tau_{j-K-2}\big\}.
\]
These events decrease with \(j\). Their projected subprobabilities
\(m_j=(T_q)_*(1_{E_j^y}\nu)\) therefore decrease as measures.
Equation (F13) applies at each \(j\) with \(B=e^y\), because the
barrier includes the stopping word itself.

Put \(H=e^y2^{40K+1}\) and consider the excess mass
\[
                U_j=\sum_{I\in\mathcal D_j}
                                (m_j(I)-2^{-j}H)_+ .
\]
Initially \(U_{3K+2}=0\). If \(m_j(I)<2^{-j-1}H\), neither child
contributes to \(U_{j+1}\). For the remaining cells use monotonicity
of the surviving measures and
\[
 (a-b/2)_+ + (a'-b/2)_+
                   \le (a+a'-b)_++|a-a'|,\qquad a,a',b\ge0,
\]
with the two \(m_j\)-child masses and \(b=2^{-j}H\).
The extra term is charged to (F13). Consequently
\[
                     U_J\le C_\epsilon J 2^{-c_0 L}.            \tag{F15}
\]
The same bound in expectation holds under the averaged version of
(F13).

At cells with \(2^Jm_J(I)>2H\) the entire surviving mass is at
most twice the excess. At cells where \(m_J(I)\) is less than
\(2^{-L}\) times the full mass, the total surviving mass is at most
\(2^{-L}\). Since \(\mathcal M_J\le y\) implies survival, we obtain
\[
 \Pr\{\mathcal M_J\le y,\
               D_J>y+(40K+L+2)\log 2\}
             \le 2C_\epsilon J 2^{-c_0 L}+2^{-L}.               \tag{F16}
\]
For \(J<3K+2\) the event is empty by the elementary upper bound
\(D_J\le J\log2\). The stopping width is at least \(0.49\,2^{-J}\)
for \(J>0\), so \(0\le\mathcal M_J\le J\log2+O(1)\).
Take the union in (F16) over integer \(y\) in that range enlarged
by one, using \(y=\lceil\mathcal M_J\rceil\) on each path.
The resulting upper tail is the one in (F14), by choosing \(L\)
a sufficiently small fixed multiple of \(u\), with bounded \(u\)
absorbed in \(C\).

For the lower tail, a depth-\(i\) word \(w\) with \(i\le\tau_J\)
on its cylinder has width at least \(0.49\,2^{-J}\) and meets
at most \(2+2^JW_w\) grid cells. Given this word the probability
of a full cell mass smaller than \(e^{-u}2^{-J}\nu[w]/W_w\) is
therefore \(O(e^{-u})\). Sum over words at each depth and then
over the \(O(1+J)\) possible depths. The stopping condition
\(i\le\tau_J\) is determined by the preceding symbols. This gives
the other tail.

For two partitions with cells of comparable length and arbitrary
translations, the probability that the sampled mass in the first
exceeds \(e^v\) times that in the second is \(O(e^{-v})\). Indeed
sum over the cells of the first and their bounded number of
intersecting cells of the second. This proves (F14) for deterministic
grids even from a random-grid result. It also transfers to an
arbitrary mesh by dyadic rounding since the stopping depth changes
by a bounded number of signs, and \(R_i\) has bounded increments.

## 6. Joint prefix profiles and absolute arcsine success

At resolution \(l\ge0\) in natural units, with arbitrary grid of
mesh \(e^{-l}\), let
\[
 D_i(l)=l+\log\nu\{z:z|_i=Z_i,\ T_q(z)\in I_l(T_q(x))\},
 \qquad \tau(l)=\min\{i:W_{Z_i}(q)\le e^{-l}\}.
\]
Here \(i\) indexes the supplied prefix, whereas the index on \(D\)
in §5 denoted grid level. At a fixed list of polynomially many
resolutions \(0\le l\le C N\) one has, simultaneously for
\(0\le i\le C'N\), outside probability \(O_A(N^{-A})\) for every
prescribed \(A\),
\[
 D_i(l)=
 \begin{cases}
       \displaystyle\max_{i\le k\le\tau(l)}R_k+O_A(\log(2+N)),
                                                  &i\le\tau(l),\\
       l+\log\nu[Z_i]+O_A(\log(2+N)),              &i>\tau(l).
 \end{cases}                                                       \tag{F17}
\]
Constants can depend on the fixed strength and polynomial degree.

Indeed condition first on \(Z_i=w\). For \(W_w>e^{-l}\) use the
exact affine restriction to \(T_{\bar wq}\) at residual log precision
\(l+\log W_w\). The continuation law after \(w\) differs from \(\nu\)
by factors bounded on both sides, as does the likelihood of each
future prefix. Thus (F14) holds for the actual continuation, with
bounded additive changes in the logarithms. Adding \(R_i\) gives
exactly the indicated range of the maximum up to these bounded
changes. For \(W_w\le e^{-l}\) the conditional output can meet at
most two cells, giving an exponential tail for the error in the
second line. At the first crossing, the stopping width is comparable
to the mesh, agreeing with the first line. These estimates are
uniform over the given word, so averaging needs no union over
its possible values. A polynomial union over depths and resolutions
gives (F17).

By bounded distortion \(R_i=S_i(\psi-\phi)+O(1)\).
Write \(X=vB\) for the Brownian limit from
[arcsine §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/arcsine.md),
and let \(M^a(t)=\max_{a\le s\le t}X(s)\). For \(0\le a<t\),
(F17) implies
\[
 \frac{D_{\lfloor aN\rfloor}(\chi Nt)}{\sqrt N}
       \ \Longrightarrow\ M^a(t),\qquad
 \frac{-\log\Pr\{Z_{\lfloor aN\rfloor}\text{ at its sampled value}
                         \mid I_{\chi Nt}\}}{\sqrt N}
       \ \Longrightarrow\ M^0(t)-M^a(t).                         \tag{F18}
\]
These statements hold jointly with the input path and on finite
lists, also in first moments. Indeed \(\tau(\chi Nt)/N\to t\)
in probability by the uniform width law. The scaled partial-sum
modulus and square maximal bound used in
[critical transfer §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/critical-transfer.md)
allow this time replacement in \(L^1\) for the maxima. The errors
in (F14) have means \(O(\log(2+N))\) by integration, uniformly
also after conditioning, and a fixed early stopping deviation has
exponentially small probability.

In particular the uniform criterion \(J_N\to0\) of
[critical transfer §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/critical-transfer.md)
holds. Take \(a=0,t=1\) and compare the two maxima in that criterion
using the same modulus estimate. The criterion yields **absolute
optimal prefix success**
\[
        \boxed{\displaystyle
                \lim_{N\to\infty} S_N(a,t)
                     =\frac2\pi\arccos\sqrt{a/t}}
                          \qquad(0<a<t),                         \tag{F19}
\]
uniformly in every prescribed initial chart and grid position.
This last inference uses the posterior saturation result
[full arcsine (A4)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/full-arcsine.md)
and its nested-grid extension in the criterion. Small **normalized**
log loss by itself would allow residual finite ambiguity. The older
saturation and finite-history estimates require no part of (F14)
or (F19).

## 7. The logarithmic correction at one mesh

The polynomial loss in (F14) hides a deterministic second-order
term. The following refinement uses the weighted comparison
[AC13](contact.md) and a version of its Fourier argument with a
future maximum constraint. Keep \(h=\chi\) and take the window
sufficiently weak throughout. Write \(\ell_w=-\log_2 W_w\),
\(\ell_i=\ell_{Z_i}\). In particular \(R_i\) is in natural units
and \(\ell_i\) in bits.

**Theorem FC.** Uniformly in \(J\ge0\), chart and grid translation,
the random variable
\[
             D_J-\mathcal M_J+\tfrac12\log(1+J)                 \tag{F20}
\]
has exponentially decreasing tails. Here \(D_J,\mathcal M_J\)
have the grid-level meaning of §5. Equivalently, at a fixed mesh
the multiplicative correction to the largest ancestral density is
of order \(1/\sqrt{1+J}\) in probability. In particular
\[
       J\log 2-H(I_J)=\mathbb E\mathcal M_J
                                   -\tfrac12\log(1+J)+O(1).     \tag{F21}
\]
The first term remains the expectation at the actual width cut.
All exponential rate constants in this refinement may depend on the
fixed experiment.

For real \(n,t\) put
\[
 b_n(t)=-\tfrac12\log(1+(n-t)_+)-2(t-n)_+,\qquad
         L_J=\max_{i\ge0}\{R_i+b_J(\ell_i)\}.                   \tag{F22}
\]
This penalty is uniformly Lipschitz in either variable. The maximum
can be taken through \(\tau_J\), since after that point the linear
decrease strictly dominates the bounded one-step change of \(R\).
The proof first shows exponential tails for \(D_J-L_J\). The
remaining time in the logarithm measures how long an input starting
near the barrier must avoid crossing it again.

### Two survival estimates

For any starting chart, any conditioning on an earlier sign word,
and \(a\ge0\), the probability that all the next \(d\) partial sums
of the increments of \(R\) stay below \(a\) is at most
\[
                            C(1+a)/\sqrt{1+d}.                  \tag{F23}
\]
This follows from the bounded martingale approximation and (C19)
in [January](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md), with bounded
distortion and bounded conditional likelihoods. The same statement
holds for the negative of the increments, by the identical exit
argument. Conditional log likelihoods in \(R\) instead of
unconditional ones change each partial sum by \(O(1)\).
In particular
\[
         \Pr\{\mathcal M_j-R_{\tau_j}\le a\}
                                    \le C(1+a)/\sqrt{1+j}.      \tag{F24}
\]
Indeed for a stopped word \(w\), every prefix of \(\bar w\)
corresponds to a suffix of \(w\) whose cost is at least \(-a-O(1)\)
on this event. This uses the reversible minor scale \(A(w)\asymp W_w\),
the Gibbs bounds and \(\nu[w]=\nu[\bar w]\). Reversed stopped
cylinders have bounded multiplicity since their \(A\)'s are all
comparable to \(2^{-j}\) and \(A\) decreases by a fixed factor per
digit. Every such cylinder has length at least \(c j\). Use (F23)
for the negative process on the common initial length \(\lfloor c j\rfloor\).

There is a useful conditional version of the forward bound. After
any prefix \(w\), the event \(L_J\le y+1\) is impossible if the
past maximum in (F22) already exceeds \(y+1\). Otherwise its
conditional probability is at most
\[
 C\frac{1+(y-R_w-b_J(\ell_w))_+}{\sqrt{1+(J-\ell_w)_+}} .        \tag{F25}
\]
At \(\ell_w<J\), the first \(c(J-\ell_w)\) additional digits
remain on the increasing part of \(b_J\) for sufficiently small
absolute \(c\), so (F23) applies there. At or beyond \(J\) the bound
is trivial. This argument is unchanged for any fixed enlargement
of the level \(y+1\).

### Lower tail of the density

If \(i\) attains \(L_J\), put \(j=\lfloor\ell_i\rfloor\wedge J\)
for integer \(J\). Then \(i\) is within a bounded number of steps
of \(\tau_j\), and
\[
 \mathcal M_j-R_{\tau_j}
        \le C+\tfrac12\log\frac{1+J}{1+J-j}.
\]
Indeed compare \(R_i+b_J(\ell_i)\) with the cost of each earlier
prefix and use bounded changes over the extra steps.
On any word stopped at \(j\) satisfying this drawdown bound,
\(D_J<L_J-u\) with such a maximizing \(i\) requires the sampled
cell mass to be at most
\[
          C e^{-u}2^{-J}\frac{\nu[Z_{\tau_j}]}
                                      {W_{Z_{\tau_j}}\sqrt{1+J-j}} .
\]
Count at most \(2+2^J W_{Z_{\tau_j}}\) cells at that word.
After summing over words by (F24) and over levels \(j\), the
probability is at most
\[
 C e^{-u}\sum_{j=0}^{J}
     \frac{1+\log((1+J)/(1+J-j))}
                 {\sqrt{(1+j)(1+J-j)}}\le C' e^{-u}.            \tag{F26}
\]
The sum is bounded by splitting at \(J/2\) and then into dyadic
ranges of \(1+J-j\).

## 8. Keeping a terminal constraint in the mixture estimate

Fix \(0\le j\le J\), write \(m=1+J-j\), and choose a smooth
decreasing \(G\) valued in \([0,1]\), equal to 1 on
\((-\infty,0]\) and 0 on \([1,\infty)\). Use the terminal weight
\[
                         g_y(x)=G(L_J(x)-y).
\]
The following strengthening of [AC2](contact.md) is needed. All
geometric and parameter conditions of that estimate are kept.
Use its cut \(h=j-k\), \(T=2^k\), the parameter points \(P_h(w)\)
and the conditional tail laws after the cut words \(w\).
Suppose, for a fixed \(C_*>1\), that
\[
               |y-R_w-b_J(\ell_w)|\le C_* k                     \tag{F27}
\]
on the mixture. In the component after \(w\), multiply its tail
law by \(g_y(wz)\). Then the bound in (AC2) holds with right hand
side
\[
            C_{\epsilon,C_*}\, M\,2^{-\sigma' k}/\sqrt m         \tag{F28}
\]
for some \(\sigma'>0\), where \(M\) is its benchmark mass.
No lower bound on the weight is required.

**Proof.** Throughout, polynomial factors in \(k\) are harmless.
For readability put \(P=(1+k)^3/\sqrt m\), even when this is
greater than one. Estimates for \(O(k)\) initial signs below
allow any fixed length multiple, changing the constants. For an
arbitrary beginning word \(v\) denote by \(\rho_v\) the conditional
continuation law. With \(p=\bar v q\) and
\(n=J-\ell_v\), write
\[
 \mathcal L_{v,p,n}(z)
   =\max_{i\ge0}\left\{
       \log\frac{\rho_v[z|_i]}{W_{z|_i}(p)}
                              + b_n(-\log_2 W_{z|_i}(p))\right\}.
\]
The formula is also defined with the conditioning word and chart
chosen separately. If \(a_v\) is the maximum in (F22) through
\(v\), minus \(y\), then exactly
\[
       g_y(vz)=G\big(\max\{a_v,R_v-y+\mathcal L_{v,p,n}(z)\}\big).
                                                                    \tag{F29}
\]
Each log likelihood in this latter maximum changes uniformly by
\(O_\epsilon(0.51^d)\) when the conditioning words share their last
\(d\) signs, by (B1). The logarithms of **all** descendant widths
are uniformly Lipschitz, at fixed strength, in the two angle
coordinates in (AC2). For this, the changes of child log widths
are Lipschitz by (F7), while the two line and plane states contract
by \(0.51\) per sign, with initial norm difference bounded by (F5).
Sum the variations. Thus the maximum is uniformly Lipschitz in
\(n\) as well, by (F22).

For \(v=w\) as in (F27), or \(w\) followed by \(O(k)\) more
signs, (F25) bounds the probability of the enlarged surviving
constraint by \(C_{\epsilon,C_*}P\), including conditionally on any
further \(O(k)\) signs. More explicitly throughout the argument
\(n\) is in \(J-j+[-C k,C k]\), and a sublevel constraint on
\(\mathcal L_{v,p,n}\) has upper endpoint at most
\(-\frac12\log m+C' k\). After fixing \(O(k)\) signs the same
conditions hold with larger constants. If \(m\) is larger than a
sufficiently large multiple of \(k\), apply (F23) for a fixed
fraction of \(m\) signs with threshold \(O(k+1)\), using
\(b_n(t)\ge-\tfrac12\log m-O(1)\) there. Otherwise use probability
one. This reasoning also covers independently frozen conditioning
words or charts and all fixed enlargements.

Within a parameter cluster of (AC2), the two scalar parameters
\(a_w\) and \(R_w-y\) in (F29) range over intervals of length
\(O_{C_*}(1+k)\) after omitting words with \(a_w\ge1\). Indeed
\(a_w\ge R_w-y+b_J(\ell_w)\) and \(\ell_w=j-k+O(1)\).
Partition these two intervals in bins of size \(T^{-\zeta}\)
for a small \(\zeta>0\) to be chosen last. Within each resulting
class freeze \(g_y(wz)\) at a reference word \(w_*\). The error in
the weight is \(O_{\epsilon,C_*}(T^{-\zeta})\) for \(\zeta<0.1\),
using the common terminal digits, the scale coordinate and (F29).
It vanishes off the enlarged survival event. The integrated error
against a test of modulus at most one, summed over the classes,
is \(O_{\epsilon,C_*}(MP T^{-\zeta})\). The conditional laws
may also be frozen at \(\rho_{w_*}\) with error \(O_\epsilon(T^{-0.2})\)
in the likelihood and hence total cost \(O_{\epsilon,C_*}(MP T^{-0.2})\).

It remains to prove (AC2) with a common multiplier \(g_y(w_*z)\)
and a factor \(P\), up to powers of \(k\), independently of
\(\zeta\). Each subclass inherits the parameter ball bound with
the original benchmark. We give the needed details of the
conditional estimate (AC4), since simply treating the multiplier
as an arbitrary bounded input loses its dependence on the
random middle word.

### A maximal estimate for the final tail

Use the same \(d=\lfloor(1-2\delta)k\rfloor\) as in (AC4).
Denote a future box of that depth by \(U\), and condition on its
first and last \(\lfloor d/3\rfloor\) signs. As in (AC4), freeze
the quotient \(Q\), the coefficient in the linearized phase,
and the conditional law \(\rho'\) after \(w_*U\) on these ends.
In (F29) for \(v=w_*U\) one can also freeze the conditioning
word and the chart in \(\mathcal L\), at error \(O_\epsilon(T^{-0.2})\)
by forgetting. Keep the three scalar parameters \(a_v,R_v-y,n\)
unfrozen. On the residual tail this leaves the family
\[
 G(\max\{a,d_0+H_n(z)\}),\quad
 H_n(z)=\mathcal L_{\mathrm{frozen},n}(z),\quad
     n\in\mathcal I=[J-j-Ck,J-j+Ck],\quad
     1-d_0\le U_0=-\tfrac12\log m+C'k.
\]
Use large fixed constants in \(\mathcal I,U_0\). The weight
vanishes unless \(H_n\le U_0\). All the preceding errors, including
the linearization error of (AC4), are \(O_\epsilon(P T^{-0.15})\)
in the conditional transform because the enlarged surviving sets
have probability \(O(P)\).

For \(B\le T^{3\delta}\) and every such frozen choice we claim
\[
 \sum_{|r|\le B}\sup_{\substack{\xi\in[r,r+1]\\a,d_0,n}}
  \left|\int e^{i\xi Q(u_z)} G(\max\{a,d_0+H_n(z)\})d\rho'(z)\right|^2
          \le C_{\epsilon,C_*}(1+k)^C P^2 B^\eta,\quad B\ge2,   \tag{F30}
\]
where the supremum is subject to the displayed restrictions and
\(\eta\) is as in (AC4).

First fix \(n\), a bounded multiplier \(|v(z)|\le C\), and replace
the weight by \(v(z)1_{\{H_n(z)\le u\}}\), taking the supremum
over \(u\le U_0\). The entire eligible measure
\(\lambda=1_{\{H_n\le U_0\}}\rho'\) has mass at most \(CP\)
and its \(Q\)-projection has interval bound \(C_\epsilon P r^{1-\eta}\)
at lengths \(r\ge 1/B\). Indeed on all cylinders of length \(C_7 k\)
its mass is at most \(CP\) times the unrestricted mass by the
conditional survival estimate above. Take \(C_7\) fixed large enough
that the \(Q\)-oscillation there is at most \(1/B\), and apply (B2)
to an enlarged interval. Constants absorb bounded \(k\).

For a measurable piece \(E\) of this eligible measure, Gaussian
majorization and the unit-interval Sobolev inequality as in §4
give the bound \(C P B^\eta\lambda(E)\) for the sum of squared
unit-interval suprema of the transform of \(1_E v\,\lambda\).
Use the order by \(H_n\), splitting ties by an independent uniform
coordinate if necessary. At each level of a dyadic division into
equal-mass intervals in that order, summing this bound over the
partition costs at most \(C P^2 B^\eta\). Any initial interval
is the union of at most one piece per level up to depth
\(\lceil 2\log_2 B\rceil\), plus a remainder of mass \(O(P B^{-2})\).
At each frequency take the maximum for each level, bounded in square
by the sum of the squares over the level, and use the triangle
inequality in the frequency \(\ell^2\) norm. This costs only an
extra \(O((1+\log B)^2)\) in the squared estimate. It proves the
claimed maximal bound for all the sublevels, also with strict
inequality. By integration it applies to any uniformly bounded
family of functions of \(H_n\) supported on \((-\infty,U_0]\)
with uniformly bounded total variation.

In particular it covers the displayed \(G\)-family with \(n\)
fixed. To take the remaining supremum, start at the left endpoint
of \(\mathcal I\) and integrate the derivative in \(n\). Each
\(H_n(z)\) is uniformly Lipschitz in \(n\). The derivative of the
weight for almost every \(n\) is
\[
       (\partial_n H_n(z))\,1_{\{H_n(z)>a-d_0\}}\,
                                      G'(d_0+H_n(z)).
\]
For fixed \(n\) the first factor is a common bounded multiplier,
and the last two are functions of bounded variation as just
treated. The chain rule holds also on level sets since the
derivative of a Lipschitz function vanishes almost everywhere
on a level set. Equivalently one may first use countably many
parameters and pass to the supremum by continuity. Fubini and the
triangle inequality on \(\mathcal I\) cost at most
\(O((1+k)^2)\) more in the squared estimate. This proves (F30).

### Completion of the weighted annular estimate

In (AC4) the argument of the fixed quotient transform is still
\(\xi c_* A(U)\). Its conditional probability per unit interval is
\(O_\epsilon(T^{-2\delta+3\eta})\) by (F11) for the free middle,
and it lies in the tested band of (F30). Thus (F30) gives the
right hand side of (AC4) times \(C(1+k)^C P^2\), even though
\(a,d_0,n\) depend on the free middle. There is no exponent loss
from the number of possible values of these parameters.

For clarity, in the remainder of (AC3) the base mass of a box
is still \(\rho_{w_*}[U]\). Its weighted mass is at most \(CP\)
times this by the conditional estimate. Consequently the box
freezing errors, the discarded far pairs and their degree bounds
in that proof incur at most the same additional factor \(C P^2\)
after squaring. The offset average can be frozen on the first
third of \(U\) as before. After using the weighted (AC4) the average
of the squared offsets is taken under the **unweighted**
\(\rho_{w_*}\), exactly the input of Theorem F. Thus the same
annular gain holds up to a polynomial in \(k\) and the factor
\(P^2\). To pass to the signed test, the weighted projection has
ball bound \(C P r^{1-\eta/10}\) down to scale \(T^{-2}\),
by the same cylinder enlargement as above with (B2) at the
stronger exponent. Hence the boundary smoothing and the low
frequencies also cost only an additional \(O(P)\).
This proves a bound \(C_{\epsilon,C_*} M P (1+k)^C 2^{-\sigma k}\)
for each class, with \(\sigma>0\) independent of \(\zeta\).
Choose \(0<\zeta<\min(0.1,\sigma/4)\), sum over
\(O((1+k)^2 T^{2\zeta})\) classes and add the freezing errors.
Absorbing polynomial factors proves (F28).

## 9. A localized heavy-cell estimate

Use \(A,K=\lceil A L\rceil,j\ge 3K+2,h_*=j-K-2\) as in AC,
and \(E\) determined by the stop at \(h_*\). Assume that on its
admitted words \(u\)
\[
     \nu[u]\le B W_u,\qquad |y-R_u-b_J(\ell_u)|\le C_*K,
                                                       \quad B>0.
\]
Let \(\mu_E=(T_q)_*(1_E\nu)\) and
\(m_{y,E}=(T_q)_*(1_E g_y\nu)\). Write \(3I\) for the interval with
the same center as \(I\) and three times its length.
Then
\[
\begin{split}
 &\sum_{I\in\mathcal D_j:\ 2^j\mu_E(3I)\ge B\,2^{40K}}
                |m_{y,E}(I^+)-m_{y,E}(I^-)|\\
 &\quad\le \frac{C_{\epsilon,C_*}}{\sqrt{1+J-j}}\left(
      2^{-cL}\nu(E)+\sum_{g\ge K/6}2^{-cg}\nu(P_{t_g}(E))\right),
\end{split}                                                     \tag{F31}
\]
where \(t_g=\max(0,j-K-2g-C_6)\).
Here \(P_t(E)\) is the union of all stopping cylinders at \(t\)
meeting \(E\), as in (AC13). The constant \(c>0\) can be decreased
from that estimate. Also, directly,
\[
       m_{y,E}(I)\le
             C_{\epsilon,C_*}\frac{(1+K)^3}{\sqrt{1+J-j}}\,
                                            \mu_E(3I).          \tag{F32}
\]

**Proof.** For (F32), keep all words at \(\tau_{j+2}\) meeting
\(I\) and lying in \(E\). Their hulls are contained in \(3I\).
Their costs and their levels in (F22) have changed by \(O(1+K)\)
from the defining cut. Apply (F25) on each word.

For (F31) use the cuts, parameters, masses restricted to \(E\)
and ancestor lists of (AC13). At all these cuts (F27) follows
with a fixed enlargement of \(C_*\), by bounded increments and
\(L\le k\le K\). The first-good-cut part of that argument now
uses (F28). The benchmark sum is \(O(\nu(E))\) and the bounded
test of signed child differences is still unrestricted on any
chosen collection of cells. It remains to account for inputs
with no good cut.

In (AC10) and (AC11) replace the denominator mass by
\(\mu_E(3I)\). Charge an entire cylinder of \(\tau_{j+2}\) if
its hull meets a tested cell \(I\) on which any comparison fails.
All required cuts are earlier, so good-cut tests and all candidate
masses are fixed throughout this cylinder. The unweighted bound
for charged cylinders is still
\[
          C_\epsilon\left(2^{-cL}\nu(E)
                    +\sum_{g\ge K/6}2^{-cg}\nu(P_{t_g}(E))\right).
                                                                  \tag{F33}
\]
Indeed the packing argument of (AC10) uses the same parameter
boxes for each \(I\) and \(\sum_I\mu_E(3I)\le 3\nu(E)\), up to a
harmless endpoint constant. In (AC13) the cost of all charged
cylinders meeting \(I\) is at most \(\mu_E(3I)\).
The small denominator comparison with the ancestor measure thus
uses the same triple enlargement on both sides. The counting proof
of (AC7) is unchanged with these enlargements, since the center
ball can be enlarged by a fixed factor and still has multiplicity
\(O(2^{j-t})\) at level \(t\le j\). In the remaining normalized
expectation the bound after division is pointwise for the
indicated \(I\). The match in (AC6) is a prefix condition and
holds on the whole charged cylinder for any contributing match.
Each cylinder meets at most two \(I\)'s. This proves the
long-suffix part of (F33). The phase exceptions of (AC9) still
cost \(O(2^{-L/3}\nu(E))\) in mean because those events are
decided by the earlier cuts. The diagonal term at \(K\) is still
negligible by the assumed heavy threshold with \(\mu_E(3I)\).
The iteration (AC9)–(AC12) therefore proves (F33) for all no-good
inputs in the tested cells, using phases selected as there.

Finally (F25) on each charged cylinder multiplies this last
unweighted estimate by at most \(C(1+K)^3/\sqrt{1+J-j}\).
Absorb polynomial factors by reducing \(c\). This proves (F31).

## 10. Squared child discrepancies and a smooth excess

For the remainder let \(m_y=(T_q)_*(g_y\nu)\) for integer \(y\).
At an intermediate level \(j<J\) put \(m=1+J-j\). We claim for
all sufficiently large real \(u>0\)
\[
 \sum_{y\in\mathbb Z}
 \sum_{I\in\mathcal D_j:\ 2^j m_y(I)\ge e^{y+u}/2}
       \frac{|m_y(I^+)-m_y(I^-)|^2}{m_y(I)}
 \ \le\ C e^{-cu}
     \frac{1+\log((1+J)/m)}{\sqrt{(1+j)m}} .                    \tag{F34}
\]
The square is essential here. A subpopulation contributing only
a tiny fraction of one parent's mass must pay that fraction again
in the estimate.

By (F25) at the empty word the total mass of \(m_y\) is at most
\[
         C(2+z)/\sqrt{1+J},\qquad z=y+\tfrac12\log(1+J)\ge-1 ,
\]
and it vanishes if \(z<-1\). Thus a tested cell is possible only
if \(u+z_+\le C_0(1+j)\). In particular \(j\) is large and on
every path with \(g_y>0\)
\[
 d_t=y-R_{\tau_t}-b_J(\ell_{\tau_t}),\qquad
                       -1\le d_j\le C_1(1+j).
\]
In this section it suffices to consider integer \(y\) passing
this preliminary test.

Use \(H_r=2^r u\), \(r\ge0\), up to the first value exceeding
\(C_1(1+j)\), increasing \(C_1\) if necessary. Set
\[
 L_r=\lfloor\beta H_r\rfloor,\quad
 K_r=\lceil A L_r\rceil,\quad h_r=j-K_r-2
\]
for a sufficiently small **new** fixed \(\beta>0\). We may arrange
\(j\ge3K_r+2\) and \(|d_j-d_{h_r}|\le H_r/6\) for every \(r\),
by bounded costs per unit of width time. At this cut test that all
partial values in (F22) through \(\tau_{h_r}\) are at most \(y+1\),
and require
\[
                   a_r\le d_{h_r}\le2H_r,\qquad
                 a_0=-1,\quad a_r=H_r/3\quad(r>0).
\]
Process the cuts from largest to smallest \(r\), taking the first
passed test. The resulting disjoint events \(E_{y,r}\) are each
decided at their own cut, and cover the support of \(g_y\) in
the sense that every path with positive weight is assigned.
Indeed take the smallest \(r\) with \(H_r\ge d_j\) and use the
variation bound. On \(E_{y,r}\) the hypotheses of §9 hold with
a fixed \(C_*\) depending on \(\beta,A\), and with
\[
                      B_r=e^{y-a_r}\sqrt{m+K_r+3}.
\]

Write \(m_r=m_{y,E_{y,r}}\), \(\nu_r=\mu_{E_{y,r}}\), and
\(\Delta_r(I)=m_r(I^+)-m_r(I^-)\). We estimate the square in
(F34) by \(C\sum_r(1+r)^2|\Delta_r(I)|^2\). Fix \(r\).
Where \(2^j\nu_r(3I)\ge B_r2^{40K_r}\), bound
\(|\Delta_r(I)|^2/m_y(I)\le|\Delta_r(I)|\) and use (F31).
On the other cells in (F34), (F32) gives
\[
 \frac{m_r(I)}{m_y(I)}
 \le C(1+K_r)^3\sqrt{(m+K_r+3)/m}\;
                    e^{-u-a_r}2^{40K_r}\le C'e^{-c H_r}.
\]
For the last inequality choose \(\beta\) small enough that
\(40(\log2)K_r\le H_r/8\). Thus the squared discrepancy divided by
\(m_y(I)\) costs at most \(C'e^{-c H_r}m_r(I)\) on these cells.
The total mass of \(m_r\) is at most
\(C(1+K_r)^3\nu(E_{y,r})/\sqrt m\) by (F25). These estimates
bound the required sum at \(y,r\), before the factor \((1+r)^2\),
by
\[
 \frac{C}{\sqrt m}
    \left(e^{-c H_r}\nu(E_{y,r})+
      \sum_{g\ge K_r/6} e^{-cg}\nu(P_{t_g}(E_{y,r}))\right).
                                                                  \tag{F35}
\]

To sum over levels \(y\), take \(t=h_r\) or \(t=t_g\). The latter
allows the long matches in the earlier history. Put \(g=0\)
for \(t=h_r\). At a prefix extending to \(E_{y,r}\), the gap
\(d_t\) lies between \(-1\) and \(C(1+H_r+g)\), since the number
of removed digits is \(O(1+g)\). Hence on any path there are at
most \(C(1+H_r+g)\) possible integers \(y\). Moreover, the tested
upper bound on the earlier partial values gives
\[
       \mathcal M_t-R_{\tau_t}
            \le C(1+H_r+g)+\tfrac12\log((1+J)/m).
\]
For \(t\ge j/2\) use (F24). For \(t<j/2\) one has
\(1+H_r+g\gtrsim1+j\), so the trivial probability bound suffices.
Together these give
\[
 \sum_y\nu(P_t(E_{y,r}))\le
     \frac{C(1+H_r+g)^2(1+\log((1+J)/m))}{\sqrt{1+j}} .
\]
Use this in (F35). Summing over \(g\) and \(r\), the polynomial
factors are absorbed in the exponential since \(K_r\asymp H_r\)
and \(H_r=2^r u\). This proves (F34).

### Summing the excess

Let \(H=e^{y+u}\), and use the continuous convex function
\[
              f_H(x)=\frac{(x-H)_+^2}{x}\quad(x>0),
              \qquad f_H(0)=0 .
\]
For \(0\le v\le x\) its symmetric second difference divided by
two satisfies
\[
 \tfrac12 f_H(x+v)+\tfrac12 f_H(x-v)-f_H(x)
                       \le C\,1_{\{x\ge H/2\}}v^2/x .
\]
Indeed it vanishes below the indicated threshold, for \(v\le x/2\)
use the bound \(C/x\) on the second derivative over the interval
and continuity of the first derivative, and for larger \(v\) use
\(0\le f_H(s)\le s\). The convention at \(x=0\) is zero.
Consequently the increase of
\[
                 \sum_{I\in\mathcal D_j}2^{-j} f_H(2^j m_y(I))
\]
is bounded by a constant times the inner sum in (F34), taking
\(x=2^j m_y(I)\), \(v=2^j|m_y(I^+)-m_y(I^-)|\).
Its initial value is zero for large \(u\) by the total mass
bound at the start of §10. Sum (F34) over \(j=0,\ldots,J-1\),
using (F26)'s bounded sum. Since \(f_H(x)\ge x/4\) at \(x\ge2H\),
\[
          \sum_y\sum_{I\in\mathcal D_J:\ 2^J m_y(I)\ge2 e^{y+u}}
                       m_y(I)\le C e^{-cu}.                     \tag{F36}
\]
To transfer to the original measure \(\mu=(T_q)_*\nu\), label
each positive-mass terminal cell \(I\) by the single integer
\(y=\lfloor\log(2^J\mu(I))-2u\rfloor\). On \(D_J>L_J+2u+1\)
the input has \(L_J\le y\), so its entire mass is included in
\(m_y\). Where \(m_y(I)<e^{-u/2}\mu(I)\), summation costs at most
\(e^{-u/2}\) by the single choice per cell. Else
\(2^J m_y(I)\ge e^{y+3u/2}\) and (F36) applies. This gives an
exponential upper tail for \(D_J-L_J\). Together with (F26) both
tails are now controlled independently of \(J\).

## 11. Returning to the ordinary running maximum

We show
\[
       -C\le L_J-\mathcal M_J+\tfrac12\log(1+J),\qquad
       \Pr\{L_J-\mathcal M_J+\tfrac12\log(1+J)>u\}
                                          \le C e^{-cu}.         \tag{F37}
\]
The first bound follows by testing the maximizer of \(\mathcal M_J\),
using the bounded width overshoot. For the other, start with a
late near-record estimate. For integers \(0\le l\le J/2\) and
\(a\ge0\), the probability that some \(i\) from \(\tau_{J-l}\)
through \(\tau_J\) satisfies \(R_i\ge\mathcal M_J-a\) is at most
\[
                    C(1+a+\sqrt{1+l})/\sqrt{1+J}.               \tag{F38}
\]
In fact after the first of these stopping times there are at most
\(C(1+l)\) more digits. The conditional probability of a rise
of height \(b+C'\) is at most \(C e^{-c b^2/(1+l)}\) by the
bounded martingale approximation, conditional likelihood comparison
and the maximal inequality. The initial drawdown has (F24)'s bound.
Split it at \(a+C'\) and then into intervals of length
\(\sqrt{1+l}\) above that threshold. The Gaussian sum proves (F38).

If a maximizing \(i\) in (F22) gives the strict inequality in (F37),
write \(v=\lfloor\mathcal M_J-R_i\rfloor\ge0\). Then
\[
           1+(J-\ell_i)_+ < (1+J)e^{-2(u+v)} .
\]
In particular the right side is at least one, and \(i\) is in the
interval of (F38) with
\(l=\lceil(1+J)e^{-2(u+v)}\rceil\), \(a=v+1\).
For large \(u\) this satisfies \(l\le J/2\) whenever the event
is possible. The sum of the square-root terms in (F38) is
\(O(e^{-u})\), and the other terms sum to at most
\[
       C\frac{(1+\frac12\log(1+J)-u)^2}{\sqrt{1+J}}
                         \le C' e^{-u}
          \quad\text{when }u\le\tfrac12\log(1+J).
\]
This proves (F37), hence (F20)–(F21). As in §5, bounded mesh
rounding and arbitrary deterministic grid positions are harmless.

**Conditional form.** Given any word of width greater than the
mesh, the same proof by restriction as in §6 gives the first line
of (F17) with additive term
\[
        -\tfrac12\log(1+l+\log W_{Z_i})+O_{\Pr}(1)
\]
at a **single** index and mesh. Here the remainder has two-sided
exponential tails uniformly conditional on that word. Changing
between dyadic and natural width time costs \(O(1)\).
The correction is therefore shared, up to a bounded term, between
the unsupplied and the supplied density at two fixed interior
fractions of the resolution. Their difference has an
\(O_{\Pr}(1)\) error against the difference of the running maxima
at the actual stopping depth, though its small-error side alone
does not imply saturation.

## 12. A constant-error Brownian comparison

To identify the first term of (F21), a time replacement with
error \(o(\sqrt J)\) does not suffice. We prove a coupling with a
standard normal \(Z\) such that
\[
      \mathbb E\left|\mathcal M_J
            -v\sqrt{J\log2/\chi}\,|Z|\right|\le C .              \tag{F39}
\]
The constant is uniform in \(J\) and in the chart. It is enough
to prove this for \(J\ge1\).

Use the forward martingale \(M_i\) of [January (C17)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md).
Its increments are bounded Hölder functions of the sign past and
newest sign, and \(|M_i-R_i|\le C\). We first record a concentration
estimate at near-record indices. For any bounded centered Hölder
observable on the two-sided shift, write \(S_i\) for its sum over
the first \(i\) indices. For a fixed \(C_0\), \(i\ge1\) and \(s\ge0\),
\[
 \Pr\left\{M_i\ge\max_{l\le i}M_l-C_0,\ |S_i|\ge s\right\}
                     \le \frac{C}{\sqrt i}
                           \exp\left(-c\,s^2/i\right).           \tag{F40}
\]
For the proof reverse the \(i\) signs. The near-record condition
implies that all reversed prefix costs \(R_l\) through \(i\) are
bounded below by a fixed negative constant, exactly as in (F24).
Without the deviation test this costs \(O(i^{-1/2})\) by (F23).
We can therefore assume \(s\ge\sqrt i\).

Split the reversed word into the successive blocks
\[
       (\lfloor i/2^{k+1}\rfloor,\ \lfloor i/2^k\rfloor],
                       \quad k=0,1,\ldots
\]
until empty, with indices starting at one. If the sum has absolute
value at least \(s\), one such block has an absolute sum at least
\(c_1 s\,2^{-k/4}\), with \(c_1\) small and absolute. A block's
Hölder sum can be tested on a fixed completion, at a bounded
additive cost by summable variations. The probability of its
deviation, also conditionally on the preceding reversed digits,
is at most \(C\exp(-c s^2 2^{k/2}/i)\). Indeed bounded Gibbs
comparison reduces this to the unconditional block probability.
The analytic pressure bound for the centered observable gives
\(\mathbb E e^{tS_n}\le C e^{C n t^2}\) for small \(|t|\), hence
the claimed Gaussian estimate on the entire possible range by
bounded increments. Reversal of the block causes no change to its
probability. The earlier reversed digits must survive, at cost
\(C2^{k/2}/\sqrt i\) by (F23), valid even when their number is zero.
Sum over \(k\) to get (F40).

Use the Brownian exit embedding of
[arcsine §6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/arcsine.md),
\(M_i=W(T_i)\). It is useful to track the times conditionally on
all signs. At a given step let \(a,b\) be the two possible signed
increments, with the actual choice \(a\). If both vanish set the
elapsed time equal to zero. Otherwise the signed increments have
opposite signs and the conditional mean elapsed time for this choice
is
\[
                              a(a-2b)/3.                        \tag{F41}
\]
In fact the stopped square martingale gives the unconditional
one-step mean \(-ab\) given the past. Stopping the cubic martingale
\(W^3-3tW\) gives the first moment of elapsed time multiplied by
the endpoint. Solving these two equations for the two conditional
means proves (F41). The stopped quantities are integrable with
the required moments since exit times are dominated by exit from
a bounded interval. They have a uniform exponential tail even
conditionally on the chosen sign by the uniform positive sign
probabilities and the Markov bound on survival over repeated
fixed time intervals.

The conditional mean (F41) is itself a Hölder function of the
past and new sign, including at a joint zero. Its stationary
mean is \(v^2\). Given the signs, the successive elapsed times
are independent with these conditional means because the law at each
exit depends only on the signs already read, and the future
signs use fresh randomness given the updated past. This
factorization follows first for any finite sequence by multiplying
the successive joint kernels of sign and elapsed time, then by
conditioning on the remaining signs. Consequently, for
\(A_i=\{M_i\ge\max_{l\le i}M_l-C_0\}\),
\[
 \Pr\{A_i,\ |T_i-v^2 i|\ge s\}
              \le\frac C{\sqrt i}e^{-c\min(s^2/i,s)}.            \tag{F42}
\]
Indeed use (F40) for the sum of the conditional means and the
conditional exponential-moment bound for the centered independent
times, multiplied by \(\Pr(A_i)\). The same estimate holds for
\(|\ell_i-(\chi/\log2)i|\) by (F40) and bounded distortion of
the Hölder width sums.

Set \(n=J\log2/\chi\) and \(\rho=\inf\{i:T_i\ge v^2 n\}\).
This is finite almost surely by the time law or (F42)'s
unconditional exponential estimate. The running maximum
\(M_i^*=\max_{l\le i}M_l\) increases by a bounded amount at
each step and only at a record. For step \(i+1\) such a rise
requires \(A_i\) with \(C_0\) the increment bound. The step is
included in the maximum through \(\tau_J\) exactly if
\(\ell_i<J\), and through \(\rho\) exactly if \(T_i<v^2n\).
If these tests differ, one of the deviations in (F42) or its
width analog exceeds \(c|i-n|\), allowing equality at the boundary.
Hence
\[
 \mathbb E|M_{\tau_J}^*-M_\rho^*|
 \le C+C\sum_{i\ge1}i^{-1/2}
             e^{-c\min((i-n)^2/i,\,|i-n|)}\le C'.
\]
On \(n/2\le i\le2n\) the Gaussian sum is \(O(\sqrt n)\) before
the prefactor, and both other ranges decay exponentially. The
Brownian path on each exit interval stays within a bounded
distance of its starting value. Thus \(M_\rho^*\) differs by
\(O(1)\) from the Brownian maximum through \(v^2 n\), including
the final incomplete interval. Reflection gives (F39).

Combining (F20) and (F39), the entropy of any grid cell name
at natural resolution \(l\) has the uniform expansion
\[
 \boxed{\displaystyle
        H(I_l)=l-v\sqrt{\frac{2l}{\pi\chi}}
                            +\tfrac12\log(1+l)+O(1).}           \tag{F43}
\]
Here the harmless dyadic rounding is as in §5. The coupling also
gives a bounded Wasserstein distance of order one, in unscaled
units, between the sampled log density and
\(v\sqrt{l/\chi}\,|Z|-\tfrac12\log(1+l)\).

### Conditioning on a preceding word

Formula (F43) applies with a uniform \(O(1)\) also to any
conditional continuation law \(\rho_w\). To see this, (F20)
transfers by bounded likelihoods and comparison of the sampled
cell masses. The only extra point is the expectation of the
running maximum. Couple a continuation of \(w\) with an
unconditional input using a maximal coupling at each sign.
After \(d\) agreeing signs the conditional probabilities differ
by at most \(C0.51^d\), by (B1), and at all times there is a
fixed positive chance to agree at the next sign. Consequently
the expected number of disagreements is bounded uniformly.
After each disagreement the probability of eternal subsequent
agreement is bounded below by a positive infinite product,
using the fixed bound for the first finitely many steps.
For two paths with \(r\) disagreements, all their width and
log-probability sums differ by at most \(C(1+r)\) by summing the
geometric variations along each agreement run. The number of
steps separating their width stops is then at most \(C'(1+r)\),
and their two running maxima differ by this order as well.
This couples the conditional and unconditional maxima within
bounded mean absolute error. It proves the conditional assertion
and the same Wasserstein estimate.

## 13. Critical decoding entropy through the endpoint

Put \(c_v=v\sqrt{2/\pi}\). For an arbitrary supplied depth \(k\ge0\)
set \(U=l+\log W_{Z_k}\) and \(U_-=\max(0,-U)\). Uniformly over
\(k,l\), charts and deterministic grids, the critical binary
prefix entropy obeys
\[
 \boxed{\begin{aligned}
 H(Z_k\mid I_l)&=
       \mathbb E U_-+
       \frac{c_v}{\sqrt\chi}\big(\sqrt l-\mathbb E\sqrt{U_+}\big)\\
       &\quad-\tfrac12\left[\log(1+l)-\mathbb E\log(1+U_+)\right]
       +O(1).
 \end{aligned}}                                                 \tag{F44}
\]
In fact \(H(Z_k)=\chi k+O(1)\) and
\(\mathbb E\log W_{Z_k}=-\chi k+O(1)\) by stationarity and bounded
distortion. Conditional on the word, use (F43) after affine
restriction at residual precision \(U\) when \(U>0\), and entropy
at most \(\log2\) otherwise. The identity
\(H(Z_k\mid I_l)=H(Z_k)+H(I_l\mid Z_k)-H(I_l)\) now gives (F44).

There is also a formula involving only ordinary Gaussian integrals.
In all the expectations on the right of (F44), one may replace
\(U\) by
\[
             U^G=l-\chi k+\sigma_\phi\sqrt k\, Z,               \tag{F45}
\]
where \(\sigma_\phi^2\) is the asymptotic variance of \(\phi\)
and \(Z\) is standard normal. This variance is positive in the
weak nonzero window as recalled in [full arcsine §10](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/full-arcsine.md).

Here are details of the needed approximation. The centered width
sum differs by a bounded amount from a centered Hölder sum. The
normalized sum over \(k\) signs, in variance-one units, has
Wasserstein distance \(O(k^{-1/2})\) of order one from \(Z\).
For completeness the analytic Gibbs transfer estimate used in
[arcsine §9](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/arcsine.md) gives
its characteristic function in the form
\[
       f_k(t)=e^{kP(i t/\sqrt k)}a(i t/\sqrt k)+r_k(i t/\sqrt k)
                         \qquad(|t|\le c\sqrt k).
\]
The pressure and amplitude are analytic at zero,
\(P(z)=z^2/2+O(z^3)\), \(a(0)=1\), and the remainder is
exponentially small in \(k\) together with any fixed number
of derivatives on a smaller disk, with \(r_k(0)=0\). This is the
top eigenprojection and contracting remainder of the transfer
operator with the variance-one centered potential.

Smooth the normalized variable and \(Z\) by the same independent
Schwartz probability noise, scaled by \(1/\sqrt k\), whose Fourier
transform \(\omega\) is supported in \([-c,c]\) (use a normalized
square of a band-limited Schwartz function). The Fourier
transform of the difference of their cumulative distribution
functions, up to the sign convention, is
\[
                    \omega(t/\sqrt k)
                 \frac{f_k(t)-e^{-t^2/2}}{it}.
\]
Its \(H^1\) norm in \(t\) is \(O(k^{-1/2})\). On \(|t|\le1\)
this follows by Taylor's formula with the common value at zero
and the \(O(k^{-1/2})\) bounds on the differences of the first
two derivatives. On \(1\le|t|\le c\sqrt k\), choosing \(c\)
small, the exponential and its first derivative differ from
the Gaussian counterparts by at most
\(C k^{-1/2}(1+|t|^5)e^{-c' t^2}\), plus the exponentially small
remainder. Indeed interpolate the exponent between
\(-t^2/2\) and \(kP(i t/\sqrt k)\), using the cubic Taylor bound
and the negative quadratic real part throughout.
Plancherel and Cauchy–Schwarz with weight \((1+x^2)^{-1}\)
bound the spatial \(L^1\) norm of the cumulative difference by
\(O(k^{-1/2})\). This norm is the order-one Wasserstein distance
by the quantile formula. Removing the smoothing costs the same
order. After unscaling, \(U\) and \(U^G\) can therefore be coupled
within \(O(1)\) mean absolute distance. The negative part and
\(\log(1+U_+)\) are Lipschitz and the square root is
\(1/2\)-Hölder, proving the substitution in (F44).

At \(l=\chi N,\ k=\lfloor N+u\sqrt N\rfloor\), put
\(V=\sigma_\phi Z/\chi\). Uniformly for bounded \(u\), (F44) gives
\[
 \boxed{\begin{aligned}
 H(Z_k\mid I_{\chi N})
    &=\sqrt N\big(\chi\mathbb E(u-V)_+ +c_v\big)
        -N^{1/4}c_v\,\mathbb E\sqrt{(V-u)_+}\\
    &\quad-\left(\tfrac12-\tfrac14\Pr\{V>u\}\right)\log N+O(1).
 \end{aligned}}                                                 \tag{F46}
\]
Indeed replacing \(U^G\) by \(\chi\sqrt N(V-u)\) has bounded
mean absolute cost. For the logarithm split at \(V=u\) and use
uniform integrability of the logarithmic singularity against
bounded Gaussian densities, together with their Gaussian tails.
For any fixed \(0<a<1\) and \(k=\lfloor aN\rfloor\) the same
argument gives \(H(Z_k\mid I_{\chi N})
=c_v\sqrt N(1-\sqrt{1-a})+O(1)\). The logarithmic terms of the two
densities cancel to bounded order in this interior case.

## 14. The density seen from length

The normalization implicit in (F20) has a second interpretation.
Now sample locations using **Lebesgue measure**, and regard cell
densities as functions on the line, zero on cells of zero mass.
Write \(\mu_q=(T_q)_*\nu\), \(K_q=T_q(\Sigma)\). Define
\[
 f_{q,J}(y)=\sqrt{1+J}\,2^J\mu_q(I_J(y)),\qquad
               \kappa=\frac1v\sqrt{\frac{2\chi}{\pi\log 2}} .
\]
The factor \(\log2\) in \(\kappa\) uses \(J\) in bits.

**Theorem FD.** For each chart \(q\), these functions converge
in Lebesgue measure to a finite nonnegative \(f_q\), independent
of the grid translations even if the translations vary with \(J\).
It vanishes almost everywhere off \(K_q\) and is positive almost
everywhere on \(K_q\). Uniformly in \(q\), as \(t\to\infty\),
\[
       \int_{\mathbb R}\min(f_q(y),t)\,dy=\kappa\log t+O(1),
       \qquad |\{y:f_q(y)>t\}|\asymp t^{-1}.                    \tag{F47}
\]
In particular \(f_q\) has infinite integral. The original stationary
projection is singular in this critical regime. The limit describes
its rescaled finite-resolution densities at ordinary length locations.

### The survival change of measure

Use the auxiliary score with the logarithmic penalty deleted,
\[
        B_J=\max_{i\ge0}\{R_i-2(\ell_i-J)_+\},\qquad
        g^a_J=G(B_J-a),\quad a\ge0 .
\]
We will use
\[
  \Lambda^a_{q,J}=\sqrt{1+J}\,g^a_J\nu,\qquad
  f^a_{q,J}(y)=2^J(T_q)_*\Lambda^a_{q,J}(I_J(y)).
\]
For every fixed \(a,q\) there is a finite limiting symbolic measure
\(\Lambda_q^a\) to which \(\Lambda^a_{q,J}\) converges weakly, and
\[
                  \Lambda_q^a(\Sigma)=\kappa a+O(1)             \tag{F48}
\]
uniformly in \(a,q\).

To prove this, let
\(\rho_b=\inf\{i\ge0:R_i>b\}\) for \(b\ge0\). It is finite
almost surely by (F23). Use the two-sided martingale \(M_i\)
of §12 and let \(C\) bound \(|M_i-R_i|\), the increments and
the Brownian excursions in the embedding. For every fixed cylinder
\(E\),
\[
 \lim_{n\to\infty}\sqrt n\,\Pr(E,\rho_b>n)
     =\frac{\sqrt{2/\pi}}{v}\,
       \lim_{m\to\infty}\mathbb E[1_E1_{\{\rho_b>m\}}(b-M_m)] .
                                                                  \tag{F49}
\]
The right-hand limit exists. Once \(m\) exceeds the cylinder length,
the stopped martingale identity makes
\(\mathbb E[1_E M_{m\wedge\rho_b}]\) constant, and
\(M_{\rho_b}\) differs from \(b\) by a bounded amount. In
particular the inner limit for \(E=\Sigma\) is
\(\mathbb E M_{\rho_b}=b+O(1)\).

For the comparison in (F49), fix \(m\) after the cylinder and
restrict to \(E,\rho_b>m\). The elapsed Brownian time from \(m\)
to \(n\) lies in \([(1-\delta)v^2 n,(1+\delta)v^2 n]\) outside
an event of exponentially small probability for every fixed
\(0<\delta<1\) and large \(n\). This follows from the proof of
(F42) without the record test. By the strong Markov property at
\(T_m\), reflection bounds the remaining survival probability
above using height \(b-M_m+2C\) and the shorter time, and below
using height \((b-M_m-2C)_+\) and the longer time. The bounds
hold after integrating over the past, with the stated exceptional
probability added or subtracted, so independence of the elapsed
time from the Brownian motion is unnecessary. For fixed \(m\)
the heights are bounded. Multiplying by \(\sqrt n\), sending
\(n\to\infty\) and then \(\delta\downarrow0\) gives the asserted
factor times the two expected heights. Their difference from the
desired expectation is \(O(\Pr(\rho_b>m))\). Let \(m\to\infty\).

The width law with exponential deviations replaces \(n\) by
\(\tau_J\) in this formula by squeezing between
\((1\pm\delta)J\log2/\chi\) and then decreasing \(\delta\).
Also \(\mathcal M_{J-2}\le B_J\le\mathcal M_J\) for \(J\ge2\)
by the one-step width bounds. Thus for the indicator \(1_{\{B_J\le b\}}\)
we have (F49) with factor \(\kappa\) and normalization \(\sqrt{1+J}\).
Integrate in \(b\) against \(-G'(b-a)\,db\), supported on
\([a,a+1]\), using (F23) for domination. Cylinder convergence and
bounded total masses prove weak convergence on the compact shift and
(F48).

## 15. Summable oscillations under a fixed barrier

For the remainder of the argument the estimates (F28), (F31),
(F32) also hold replacing \(b_n(t)\) throughout by
\(b_n^0(t)=-2(t-n)_+\) and using \(g^a_J\). Indeed the fixed
sublevel argument following (F29) now uses an upper threshold
\(C' k\) in place of \(-\frac12\log m+C'k\). The first fixed
fraction of the remaining signs has \(b_n^0=0\). Lipschitz
continuity in \(n,t\), all variation estimates and (F30) are
unchanged. In particular (F25) holds with \(a\) and \(b_J^0\).

Write \(\lambda_J=(T_q)_*\Lambda^a_{q,J}\) and
\[
       V_j(\lambda_J)=\sum_{I\in\mathcal D_j}
                        |\lambda_J(I^+)-\lambda_J(I^-)| .
\]
For fixed \(a\) we show
\[
      \lim_{l\to\infty}\ \sup_{J>l,\ q,\ \text{translations}}
                          \sum_{j=l}^{J-1} V_j(\lambda_J)=0.     \tag{F50}
\]
Here the grids within each sum are nested.

For a large \(j\) take \(H=C_0\log(2+j)\),
\(L=\lfloor\beta H\rfloor,\ K=\lceil AL\rceil,\ h=j-K-2\).
Choose \(\beta>0\) sufficiently small that \(40(\log 2)K\le H/4\)
for large \(H\). We choose \(C_0\) large only afterwards.
At the stopping prefix of level \(h\) discard paths that have
already exceeded \(a+1\), on which the multiplier vanishes.
First consider those with \(R_{\tau_h}\le a-H\), calling this
event \(E\) with the preceding constraint included. Then
\(B=e^{a-H}\) suffices in (F31). On these paths
\(|a-R_{\tau_h}|\le C_a(1+j)\), which can exceed \(C_*K\).
The following explicit polynomial allowance handles this change.

In (F28)–(F32) one may replace that gap hypothesis by
\(C_a(1+j)\) at the price of a common factor \(C_a(1+j)^C\)
for some fixed exponent \(C\) independent of \(C_0\). In fact
the bound \(P\) for survival and for its cylinder restrictions can
be increased to \(C_a(1+j)^3/\sqrt{1+J-j}\) by (F23).
The number of bins for the two initial scalar parameters in §8
is at most \(C_a(1+j)^2T^{2\zeta}\), and the allowed upper endpoint
in (F30) increases to \(C_a(1+j)\). The maximal estimate there
uses only the conditional probability bound at that endpoint,
the bounded variation of \(G\) and its derivative, and the length
\(O(k)\) of the remaining width-time interval. No derivative or
parameter Lipschitz bound depends on the threshold height. Hence
these are polynomial losses with the same exponential gains.

On tested cells (F31) now gives a contribution to \(V_j\) at most
\[
            C_a(1+j)^C 2^{-cL}\sqrt{(1+J)/(1+J-j)} .
\]
On the other cells bound by their total retained mass, using
(F32) and the upper threshold
\(2^j\mu_E(3I)<e^{a-H}2^{40K}\). There are \(O(2^j)\) relevant
cells since the output support is in \([0,1]\). This gives the
same displayed bound with \(e^{-3H/4}\) replacing \(2^{-cL}\),
allowing another polynomial factor. The square-root ratio is at
most \(\sqrt{1+j}\). Thus \(C_0\) can be chosen to bound both
contributions by \(O_a((1+j)^{-3})\).

The remaining event has \(R_{\tau_h}>a-H\) and
\(\mathcal M_h\le a+1\). At any deterministic depth \(n\),
\[
   \Pr\{\max_{i\le n} R_i\le a+1,\ R_n>a-H\}
                  \le C(a+2)(H+2)^2(1+n)^{-3/2}.               \tag{F51}
\]
To see this split the word in thirds and use the Gibbs product
upper bound. The first third must survive below \(a+1\), the
reversed last third above \(-H-O(1)\), by reversible bounded
distortion and the terminal constraint. This gives two factors
by (F23). With both thirds fixed the middle cost lies in an
interval of length \(H+O(1)\), costing \(C(H+2)/\sqrt{1+n}\).
For this concentration estimate the centered potential for \(R\)
has positive variance. Its characteristic function at unscaled
frequency \(t\) is bounded by \(C(e^{-c n t^2}+e^{-cn})\)
on a fixed neighborhood of zero by the analytic transfer expansion
in §13. A squared-sinc interval majorant with Fourier support in
that neighborhood gives the unit-interval bound by integration.
An \(O(1)\) enlargement handles the distortion errors. This
proves (F51).

The contribution at level \(j\) is at most the mass of this event
under the normalized survivor measure. By the conditional form of
(F25) this costs at most its original probability times
\(C(H+2)\sqrt{(1+J)/(1+J-j)}\). In summing those probabilities
one can interchange \(n=\tau_h\) and \(j\) with bounded multiplicity
on every path. Indeed each step changes \(\ell_n\) by \(O(1)\),
and for sufficiently large indices \(j'<j\),
\(h_j-h_{j'}\ge(j-j')/2-C_A\) from the logarithmic formula for
\(K\) and rounding. Also \(n\asymp j\).

For \(l\le j\le J/2\), (F51) thus bounds the sum by
\(C_a\sum_{n\ge c l}(1+n)^{-3/2}\log^3(2+n)\).
For \(J/2<j\le J-J^{2/3}\), the additional factor is at most
\(C J^{1/6}\), giving \(O_a(J^{-1/3}\log^3(2+J))\).
On the last \(J^{2/3}\) levels restrict \(n\) to within
\(C J^{2/3}\) of \(J\log2/\chi\). Outside this range the
unconditional width-sum deviation bound costs
\(O(e^{-cJ^{1/3}})\) per level by taking the constant large,
and the additional factors are polynomial. Inside, use (F51)
on the \(O(J^{2/3})\) possible depths with factor \(O(\sqrt J)\),
again giving \(O_a(J^{-1/3}\log^3(2+J))\). This proves (F50).

Consequently \(f^a_{q,J}\) converges in \(L^1(dy)\) to the density
\(f_q^a\) of \((T_q)_*\Lambda_q^a\). In detail, the distance
in \(L^1\) between successive dyadic densities of \(\lambda_J\)
equals \(V_j(\lambda_J)\). For each fixed \(l\), replacing the
terminal density by its projection at level \(l\) thus costs
\(o_l(1)\) uniformly in \(J>l\). The terminal densities converge
weakly as measures by §14 and the vanishing cell diameter.
The coarse densities are bounded by \(C_a2^l\). Testing open sets
and then increasing \(l\) gives absolute continuity of the weak
limit. At fixed \(l\), weak convergence of the masses of intervals
is now uniform over positions because the limiting distribution
function is continuous and supports stay in one compact interval.
Thus the coarse approximations converge in \(L^1\) to the
corresponding averages of \(f_q^a\) even for moving translations.
Those averages approximate \(f_q^a\) in \(L^1\) as \(l\to\infty\),
uniformly over the translations by continuous approximation.
This establishes the assertion, also for real terminal precision
by using a nested sequence of meshes with a common initial
logarithmic offset in \([0,1)\) bits. In the latter case all
the estimates use the same width inequalities with that bounded
offset, or equivalently one may take \(T_q\) multiplied by a
fixed factor in \([1,2]\) in the cell comparisons.

## 16. The limiting density and its tail

The decisive uniform estimate, now also in \(a\), is
\[
       \int_{\{f_q^a>e^{a+u}\}} f_q^a(y)\,dy\le C e^{-cu}
                                               \qquad(u\ge0).    \tag{F52}
\]
We detail why the constants here do not grow with the survival
level. Use \(\lambda_J\) only on levels \(0\le j\le J/2\),
where the normalization \(\sqrt{1+J}\) cancels the denominator
\(\sqrt{1+J-j}\) in (F31)–(F32) up to a constant. The total
mass is \(O(1+a)\) by (F23). For large \(u\), a parent with
\(2^j\lambda_J(I)\ge e^{a+u}/2\) is therefore possible only for
\(a+u\le C(1+j)\).

Repeat the decomposition of §10 with fixed level \(a\) in place
of \(y\), \(b^0\) for the penalty, and test gaps \(a-R_{\tau_{h_r}}\).
All these earlier cuts lie before \(J\), and use the same
\(H_r,L_r,K_r,h_r,a_r\) as there. Take the sequence \(H_r=2^r u\)
only as far as \(C_1(1+j)\) as in that proof. Thus
\(B_r=e^{a-a_r}\) suffices. For the scaled measure the light-cell
ratio bound for the \(r\)-th piece is now
\(C(1+K_r)^3 e^{-u-a_r}2^{40 K_r}\), still exponentially small
in \(H_r\). The squared child discrepancies on the tested cells
are bounded by the sum over \(r\) of
\[
       C(1+r)^2\left(e^{-cH_r}\nu(E_{j,r})+
           \sum_{g\ge K_r/6}e^{-cg}\nu(P_{t_g}(E_{j,r}))\right),
                                                                  \tag{F53}
\]
where \(E_{j,r}\) are the assigned prefix events. This is exactly
(F35) with the square-root factor canceled.

Instead of summing over \(y\), use the following occupation bound,
uniformly for \(a,H\ge0\).
\[
   \mathbb E\#\{n\ge0:\ \max_{i\le n}R_i\le a+1,\
                            R_n\ge a-H\}\le C(1+H)^2.           \tag{F54}
\]
Indeed sample the martingale \(M_n\) at multiples of the fixed
\(b_0\) of [January (C18)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md).
Its sampled steps have bounded size \(C_2\) and conditional second
moment bounded below. Let \(d=a+C_3-M_n\), choosing \(C_3\)
large enough that all indices in (F54) precede the sampled first
crossing \(d<0\). Each such index lies within a block starting
at \(0\le d\le H+C_4\) by the bounded step sizes. For the sampled
martingale stopped on crossing use the concave function
\[
                 F(d)=B^2-(B-d)_+^2,\qquad B=H+C_4+C_2+1 .
\]
Its range on \(d\ge-C_2\) has length \(O((1+H)^2)\).
The conditional expected decrease is nonnegative everywhere
before stopping and bounded below by a fixed positive constant
when \(0\le d\le H+C_4\), since the next step is still in the
quadratic region. Sum through a finite horizon and then increase
it. Multiplying by \(b_0\) proves (F54).

For each fixed \(r\), the cut \(h_r=j-K_r-2\) varies by one
with \(j\). Its admitted paths have gap bounded by \(2H_r\)
and prior maximum at most \(a+1\). The same properties with
gap \(O(1+H_r+g)\) hold at \(t_g\) for the ancestor term.
The truncation \(t_g=0\) has multiplicity at most \(C(1+K_r+g)\).
Other levels have bounded multiplicity per depth by the width
ratios. Equation (F54) therefore bounds the sum over \(j\) of
each probability in (F53) by \(C(1+H_r+g)^2\), with \(g=0\)
for the first. Summing (F53) over all \(j\le J/2\) gives
\(C e^{-cu}\), uniformly in \(a\). Apply the smooth excess
argument of §10 at threshold \(e^{a+u}\), first through any
fixed dyadic level \(l\le J/2\). The initial surplus is zero
for large \(u\). Let \(J\to\infty\) at fixed \(l\), then
\(l\to\infty\), using §15 and the Lipschitz property of the
excess function. This proves (F52) for large \(u\), with an
inessential constant factor in the threshold.

For bounded \(u\), decrease \(a\) by a sufficiently large fixed
constant, down to zero if needed. The difference between the two
densities is nonnegative by monotonicity and has uniformly bounded
integral by (F48). On a set where their sum representation
\(f_q^a=f_q^{a'}+(f_q^a-f_q^{a'})\) exceeds the threshold, either
\(f_q^{a'}\) exceeds half the threshold or \(f_q^a\) is at most twice
the difference. This proves (F52) throughout, using the total mass
bound if \(a\) itself is bounded.

To remove the barrier, let \(\mathcal B_a\) be the union of the
hulls of the first-crossing words \(w\) for \(R_w>a\), each
enlarged by \(4W_w\) on both sides. These words are prefix-free,
and hence
\[
                         |\mathcal B_a|\le9e^{-a}.
\]
Outside \(\mathcal B_a\), the original and truncated terminal
densities \(f_{q,J},f^a_{q,J}\) coincide for every \(J\). Every
discarded contribution crossed by \(\tau_J\), at width at least
\(0.49\,2^{-J}\), so even its whole terminal cell lies in the
enlargement. For increasing integer barriers the almost everywhere
increasing limit \(f_q=\lim_{a\to\infty} f_q^a\) thus agrees with
\(f_q^a\) almost everywhere off \(\mathcal B_a\), by the \(L^1\)
convergence at each fixed barrier. This proves finiteness almost
everywhere, convergence in measure of the original densities,
and independence of translations. Each \(f_q^a\) is supported on
\(K_q\).

For \(a=\log t\), using integer rounding if needed, the integral of
\(\min(f_q,t)\) is at most \(\int f_q^a + t|\mathcal B_a|\), and at
least \(\int f_q^a-\int_{\{f_q^a>t\}} f_q^a\). By (F48) and (F52)
this gives \(\kappa\log t+O(1)\). Likewise the upper tail is at
most \(|\mathcal B_a|+t^{-1}\int_{\{f_q^a>t\}} f_q^a\le C/t\).
Subtract the two truncated integral formulas at \(t\) and \(Ct\),
taking a fixed \(C>1\) sufficiently large. Their difference is
bounded below by a positive constant and above by
\((C-1)t|\{f_q>t\}|\), proving (F47).

Finally, in each cylinder \(w\) the original projected measure
dominates \(c\nu[w]\) times the affine copy of \(\mu_{\bar w q}\)
by the Gibbs bound. Passing to the rescaled cell limits in measure
gives, for almost every \(y\) in its hull of origin \(a_w\),
\[
        f_q(y)\ge c\frac{\nu[w]}{W_w}
               f_{\bar w q}\big((y-a_w)/W_w\big).               \tag{F55}
\]
Here the induced residual grid may have a bounded fractional-bit
offset, allowed at the end of §15, and the two square-root
normalizations have ratio tending to one at each fixed \(w\).
By (F47) every chart has a positive set of length bounded below
uniformly. Thus every cylinder hull has a fixed positive fraction
where \(f_q>0\). Each point of \(K_q\) belongs to arbitrarily
small such hulls. Lebesgue differentiation excludes a positive
length subset of \(K_q\) on which \(f_q=0\). This completes
Theorem FD. Equation (F55) also shows that the integral is
infinite in every nonempty relatively open part of the support.

## 17. Recovering the singular law from the length density

There is an exact reverse construction. Uniformly in \(q\) and in
tests \(\Phi\) with \(\|\Phi\|_\infty+\operatorname{Lip}\Phi\le1\),
\[
       \int \Phi(y)\min\{f_q(y),t\}\,dy
               =\kappa\log t\int\Phi\,d\mu_q+O(1).              \tag{F56}
\]
In particular the **normalized** clipped length measures recover
the original stationary scalar distribution in order-one Wasserstein
distance with error \(O(1/\log t)\). Neither \(\kappa\) nor the
hidden symbolic coding is required for the reverse operation.

Indeed for every cylinder \(E=[w]\) of depth \(n\), (F49) gives
\[
       |\Lambda_q^a(E)-\kappa a\,\nu(E)|\le C(1+n)\nu(E).
\]
To verify the uniform error, for \(b\in[a,a+1]\) the limit inside
(F49) equals
\(\mathbb E[1_E(M_{\rho_b}-M_{n\wedge\rho_b})]\) by stopping,
using \(\Pr(\rho_b>m)\to0\) and the bounded overshoot of \(M_{\rho_b}\).
The latter exceeds \(b-O(1)\) and is at most \(b+O(1)\), and
\(|M_{n\wedge\rho_b}|\le C n\). Integrate the bound against
\(-G'(b-a)\). Approximate \(\Phi\circ T_q\) successively on cylinders
of depth \(n=0,1,\ldots\) by their values at arbitrary representatives.
The consecutive differences have uniform norms \(O(0.51^{n-1})\).
Their integrated errors are summable by the last cylinder estimate.
Thus \(\int\Phi f_q^a\,dy=\kappa a\int\Phi\,d\mu_q+O(1)\).
At \(a=\lfloor\log t\rfloor\),
\[
             \|\min(f_q,t)-f_q^a\|_1\le
                t|\mathcal B_a|+\int_{\{f_q^a>t\}} f_q^a=O(1)
\]
by (F52). This proves (F56). The normalization follows from
(F47) and the compact support. The length limit resolves the
singular input law into
a nonintegrable function, and clipping that function at increasingly
large heights returns the singular law.

## 18. A pointwise lower envelope

There is a sharp distinction between convergence in measure
and pointwise convergence in Theorem FD. For a fixed nested dyadic
grid we will show, almost everywhere on \(K_q\),
\[
         \liminf_{J\to\infty} f_{q,J}=f_q,\qquad
         \limsup_{J\to\infty} f_{q,J}=+\infty.                  \tag{F57}
\]
The second assertion even holds for any deterministic sequence
of translations. Here \(J\) runs through the integers.

For the first assertion we need a quantitative version of §15.
For fixed \(a\ge0\), uniformly in the chart and translations,
\[
                   \|f_{q,J}^a-f_q^a\|_1\le C_a J^{-c}
                                  \quad(J\ge2)                  \tag{F58}
\]
with some \(c>0\). We supply the details because the interpolation
between sparse levels will use genuine summability.

Take \(m=\lfloor J^{1/4}\rfloor\) and restrict all symbolic tests
to events \(E\) decided by that depth. The finite measure
convergence of §14 is uniform on this finite partition, with total
variation error \(O_a(J^{-1/8})\). In the Brownian argument for
(F49), use a relative time tolerance \(J^{-1/4}\) both for the
width stop and for elapsed Brownian times. The unconditional
deviation probabilities are \(O(e^{-c\sqrt J})\) by the same
centered concentration bounds as in §12. The time at \(m\)
itself is negligible on this tolerance, with a smaller exceptional
probability by the exit-time bound. On survival through \(m\)
both reflection heights are \(O_a(1+m)\). The error in the
linear approximation to the scaled Brownian survival probability
is \(O_a((1+m)^3/J)\) by Taylor's formula. The relative change
of time costs \(O_a(J^{-1/4})\) after integration, since
\(\mathbb E[1_{\{\rho_b>m\}}(b-M_m)_+]\le C_a\) by stopping
and bounded overshoot. The two constant height errors cost
\(O_a(\Pr(\rho_b>m))=O_a(J^{-1/8})\).
The difference of the time-\(m\) stopped expression from the exact
limit is at most \(C\Pr(\rho_b>m)\) too, by (F49) and the
overshoot at \(\rho_b\). These bounds are uniform in the test
event \(E\) and \(b\in[a,a+1]\). Taking the supremum over unions
of cylinders gives the claimed total variation estimate. The
two-width squeeze for \(B_J\) and integration in \(b\) are
unchanged.

At a coarse level \(l=\lfloor m/4\rfloor\) the pushes of the
two symbolic measures differ on this grid by \(O_a(J^{-1/8})\)
in total variation. Indeed use one scalar representative per
length-\(m\) word. Its displacement is at most \(0.51^m\), and
all words straddling a boundary have combined mass
\(O_a((1+m)2^l(0.51^m)^{0.9})\). For the prelimit this follows
by (F25), which after normalization bounds each such cylinder
mass by \(C_a(1+m)\nu[w]\), and (B2) for its enlarged boundary
neighborhoods. The same bound holds for the limit by (F49).
Finally (F50)'s proof gives
\(O_a(l^{-1/3}\log^3(2+l))\) for the uniform tail from level \(l\).
It also bounds the corresponding tail for the limit by first passing
to the limit on any finite list of levels and then increasing the list.
This proves (F58).

Choose \(J_n=\lfloor n^p\rfloor\) with \(pc>2\) and use the fixed
zero-origin grid at \(s_n=J_{n+1}+n\). The differences in (F58)
are summable there. Thus the uncentered maximal averages of
\(|f_{q,s_n}^a-f_q^a|\) tend to zero almost everywhere by the
weak \((1,1)\) maximal inequality and summation. If desired the
same conclusion follows by differentiating the integrable sum of
the absolute errors and taking tails. For \(J_n\le J\le J_{n+1}\)
the multiplier \(g_J^a\) dominates \(g_{s_n}^a\) pointwise.
Take the union \(I'\) of the level-\(s_n\) cells wholly inside
the level-\(J\) interval \(I\) through the point, losing at most
a fraction \(2^{1-n}\) of its length. Then
\[
  f_{q,J}(y)\ \ge\
       \sqrt{\frac{1+J}{1+s_n}}\,2^J\int_{I'} f_{q,s_n}^a .
\]
By differentiation of \(f_q^a\) and the maximal estimate, this
gives \(\liminf f_{q,J}\ge f_q^a\) almost everywhere, even for
arbitrary moving translations. Increase \(a\) over the integers.
Convergence in measure gives the reverse inequality for every
prescribed sequence of translations by extracting an almost
everywhere convergent subsequence.

## 19. A family of high-density stopping intervals

Fix \(a\ge0\) and any \(D>1\). Start with a large integer level
\(n\), and set
\[
 b=\log D-\tfrac12\log(1+n),\qquad
 E_n=\{\mathcal M_n\le a,\ R_{\tau_n}<b\}.
\]
On \(E_n\) continue to the first symbolic index \(i>\tau_n\)
at which \(R_i\ge b\). It is finite almost surely by (F23).
Write \(\mathcal W_n\) for the resulting prefix-free stopping set.
Each \(w\in\mathcal W_n\) has
\[
             D\le \sqrt{1+n}\,\nu[w]/W_w\le C D.                \tag{F59}
\]
Let \(j_w=\lfloor\ell_w\rfloor\ge n\). Use the **prescribed**
translated grid at \(j_w\), choosing one of the at most two
cells meeting the hull which receives at least half its mass.
Call this cell \(I_w\). Then on the whole cell
\[
                           f_{q,j_w}\ge D/4.                    \tag{F60}
\]
Spread the stopping mass uniformly on that cell and define
\[
        r_n(y)=\sqrt{1+n}\sum_{w\in\mathcal W_n}
                       \nu[w]\,\frac{1_{I_w}(y)}{|I_w|}.
\]
Only a distance \(O(2^{-n})\) of transport has been used.
The measures \(r_n\,dy\) converge weakly to the projection of
the hard-barrier change of measure from (F49) at \(b=a\)
(with the factor \(\kappa\) appropriate to the width stop).
Indeed omitting the extra condition \(R_{\tau_n}<b\) gives
that limit. The discarded probability is \(o(n^{-1/2})\) by
(F51) with \(H=O_{a,D}(\log n)\), summing over depths within
\(O(n^{2/3})\) of \(n\log2/\chi\), and using exponential width
concentration outside. This limiting measure dominates
\(f_q^{a-1}\,dy\) when \(a\ge1\), by the same hard-barrier
formula integrated over levels in \([a-1,a]\).

The key point will be **uniform integrability** of \(r_n\),
despite their construction on high-density cells. This allows
the weak convergence to be tested on arbitrary measurable sets.

## 20. Uniform integrability of the stopping densities

Use an auxiliary dyadic grid with a uniform translation common to
all its levels, independent of the prescribed grids selecting
the \(I_w\). For a positive measure \(\lambda\) set
\[
  \mathcal E_j(\lambda)=
       \sum_{I\in\mathcal D_j:\ 2^j\lambda(I)\ge1/2}
           \frac{|\lambda(I^+)-\lambda(I^-)|^2}{\lambda(I)} .
\]
We prove, writing \(\mathbb E_{\rm grid}\) for this auxiliary average,
\[
       \sum_{j=n}^\infty\mathbb E_{\rm grid}
               \mathcal E_j(r_n\,dy)\le C_{a,D}.                \tag{F61}
\]

### Keeping only active paths at a test level

For \(j\ge n\), let \(\lambda_j\) be the true scalar projection
of \(\sqrt{1+n}\,\nu\) restricted to \(E_n\) and to paths not
yet stopped by \(\tau_j\). We will bound (F61) by the sum of the
active costs (F62) below, with a bounded additional error.
In fact only the child **differences** need to be compared for
already stopped paths. A component already stopped by \(\tau_j\)
is uniform on \(I_w\), with \(j_w\le j+1\) since
\(\ell_{\tau_j}\le j+1.1\). Its total child discrepancy at
this level is at most its mass times \(C\min(1,2^{j_w-j})\),
by counting the two endpoints. Summing from \(j\ge j_w-1\)
costs a constant times that mass. For active paths the terminal
spread can be coupled to the actual output with displacement
\(O(2^{-j_w})\). They have \(j_w\ge j\), and the probability of
separating the two values by an auxiliary child boundary is at most
\(C\min(1,2^{j-j_w})\). Summing up to \(j_w\) again costs a
bounded factor. Total mass is \(O_a(1)\) by (F23).

More precisely, on a parent write \(m'\) for the mass of \(r_n\,dy\)
and \(m\) for that of \(\lambda_j\). The sum over all parents and
levels of the expected values of \((m-m')_+\) and the absolute
differences of their signed child discrepancies is bounded by
the preceding estimates. If \(2^j m'\ge1/2\) and \(m>2m'\),
charge \(m'\) to \((m-m')_+\). If \(m\le2m'\) and \(2^j m<1/4\),
one cannot discard the active part merely by size. Instead retain
the denominator \(m'\) for this case. Writing \(\Delta\) for
the active discrepancy, it suffices in both cases with \(m\le2m'\)
to bound, up to an absolute factor,
\[
                  \sum_{I\in\mathcal D_j}
                        \frac{\Delta(I)^2}{m(I)+2^{-j}} .       \tag{F62}
\]
Indeed \(m+2^{-j}\le4m'\) on the tested cells. Replacing the
discrepancy in the numerator costs at most three times its absolute
change since both discrepancies are bounded by \(2m'\). This
justifies the reduction, in the precise form (F62).

### A decomposition up to the new barrier

The finitely many levels with \(j-n\) bounded can be charged by
total mass. For larger \(j-n\), choose fixed large \(H_0\),
let \(H_r=2^r H_0\), \(L_r=\lfloor\beta H_r\rfloor\) and
\(K_r=\lceil A L_r\rceil\) with the small \(\beta\) of §10,
decreasing it if needed. Use the largest \(r_*=r_*(j)\) with
\(K_{r_*}+2\le(j-n)/4\), starting far enough from \(n\) that
\(r_*\ge1\). At \(h_r=j-K_r-2\) for \(1\le r\le r_*\) test
membership in \(E_n\), survival without hitting \(b\) through
\(\tau_{h_r}\), and
\[
        b-R_{\tau_{h_r}}\ge H_r/3,\qquad
        b-R_{\tau_{h_r}}\le 2H_r\quad\text{if }r<r_* .
\]
Assign the first passed test in order of decreasing \(r\), writing
\(E_{j,r}\) for the assigned prefixes. Every assigned path remains
active through \(\tau_j\) **whatever the continuation**. Indeed
the total possible change of \(R\) through those \(O(K_r+1)\)
signs is at most \(H_r/6\). Conversely, any unassigned active path
has \(0<b-R_{\tau_j}\le H_0\), by choosing a dyadic height just
above that gap or using the unbounded final class. The assigned
events are decided by the indicated cuts and yield the unrestricted
continuation laws needed by (AC13).

Write \(\lambda_{j,r}\) for their projected submeasures with
the scaling \(\sqrt{1+n}\), and index the unassigned remainder
by \(r=0\). Use Cauchy–Schwarz with factors \(C(1+r)^2\) in
(F62). The remainder costs at most its mass. For \(r\ge1\) the
rescaled word densities at the cut are at most
\(B_r=D e^{-H_r/3}\). On cells with
\(2^j\lambda_{j,r}(I)\ge B_r2^{40K_r}\) bound the squared
term by the absolute discrepancy of this component since
\(m\ge\lambda_{j,r}(I)\). Apply (AC13) with the normalization
factor \(\sqrt{1+n}\) on both sides. On all other cells the
denominator \(2^{-j}\) bounds the squared term by
\(D e^{-cH_r}\lambda_{j,r}(I)\). Thus at \(j,r\ge1\), before
the factor \(C(1+r)^2\), the cost is at most
\[
 C_D\sqrt{1+n}\left(
       e^{-cH_r}\nu(E_{j,r})+
       \sum_{g\ge K_r/6} e^{-cg}\nu(P_{t_g}(E_{j,r}))\right),
      \qquad t_g=\max(0,j-K_r-2g-C_6).                          \tag{F63}
\]

### Occupation after the initial cut

Starting at the stopped word of level \(n\) in \(E_n\), the
expected number of visits before hitting \(b\) with gap at most
\(H\) is \(O((1+H)^2)\), conditionally on that word. The proof
of (F54) applies to the martingale after the stopping time,
with its fixed bounded error from \(R\). There one uses the
conditional second moment inequality (C18) also at a stopping time
by splitting over its integer values. The same bound thus holds
for visits at width cuts, by bounded multiplicity. The initial
scaling is harmless since \(\sqrt{1+n}\nu(E_n)\le C_a\).
This sums the unassigned cost over \(j\).

For fixed \(r\), the indices with \(r=r_*(j)\) satisfy
\(j-n\le C(1+K_r)\), so the unrestricted initial mass bound
suffices for their first term in (F63). On all other indices the
gap test and occupation give
\(\sum_j\sqrt{1+n}\nu(E_{j,r})\le C_a(1+H_r)^2\)
including the just discussed indices. At an ancestor \(t_g\ge n\)
of an assigned event with \(r<r_*(j)\), the gap is at most
\(C(1+H_r+g)\) and no crossing has occurred. Thus the same
occupation bound with that enlarged height applies. For \(r=r_*(j)\)
again use the bounded number of such indices and initial mass.
When \(t_g<n\), we have \(j-n\le C(1+K_r+g)\) and an ancestor
must survive below \(a\) through \(\tau_{t_g}\). The scaled
probability is at most
\[
                C_a\sqrt{\frac{1+n}{1+t_g}}
                     \le C'_a\sqrt{1+K_r+g}
\]
by (F23). This includes \(t_g=0\). Thus after summing over \(j\)
each scaled ancestor probability costs at most a fixed polynomial
in \(1+H_r+g\). The exponentials in (F63) absorb these factors
and \((1+r)^2\), giving a summable bound over \(g,r\). This
proves (F61) via (F62).

### A capped entropy argument

The level-\(n\) dyadic averages \(P_n r_n\) are uniformly integrable
over \(n\) and auxiliary translations. Indeed the terminal spreads
only move the retained mass by \(O(2^{-n})\), and the true
restricted measure is dominated by \(\lambda_n=(T_q)_*\Lambda^a_{q,n}\)
in the notation of §15. Thus \(P_n r_n\) is bounded by a sum of
a fixed number of translates of \(f_{q,n}^a\) from that section.
Their uniform \(L^1\) convergence for the fixed \(q,a\) gives the
assertion. For bounded \(n\) use the uniform cell average bound.

For \(T>H\ge1\) let \(\Phi_{H,T}\) be zero on \([0,H]\),
equal to \(x\log(x/H)-x+H\) on \([H,T]\), and extended by
its tangent line beyond \(T\). Its symmetric second difference
at \(x\) with radius \(0\le z\le x\) is bounded by
\(C1_{\{x\ge1/2\}}z^2/x\), since \(0\le\Phi''_{H,T}(s)\le1/s\)
almost everywhere and the derivative is continuous. For
\(z>x/2\) integrate the triangular second-difference kernel
against \(1/s\), using the bound at \(z=x\), which is \(2x\log2\).
Thus by (F61), summing over all refinements and averaging over
the auxiliary translation,
\[
 \int\Phi_{H,T}(r_n)\le C_{a,D}+
          \log(T/H)\sup_{\text{translations}}
                      \int_{\{P_n r_n>H\}}P_n r_n .
\]
Here differentiation or \(L^1\) convergence of the dyadic
averages justifies the endpoint since \(\Phi_{H,T}\) is Lipschitz.
For \(x\ge T\), \(\Phi_{H,T}(x)\ge x(\log(T/H)-1)\).
Let \(T\to\infty\) first and then \(H\to\infty\). This proves
uniform integrability of \(r_n\).

## 21. Unbounded excursions despite convergence in measure

The measures \(r_n\,dy\) have supports in a common compact interval.
Uniform integrability and weak convergence imply convergence against
all bounded measurable functions, by continuous approximation in
Lebesgue measure. In particular for any fixed integer \(N\), the set
\[
              \{y:f_{q,j}(y)<D/4\text{ for all }j\ge N\}
\]
has zero limiting measure, since by (F60) it has zero \(r_n\)-mass
whenever \(n\ge N\). The limiting measure dominates \(f_q^{a-1}dy\)
for \(a\ge1\). Increase \(a\) through the integers and use positivity
of \(f_q\) on \(K_q\). The displayed set is therefore Lebesgue null
in \(K_q\). Union over \(N\) and increase \(D\) through the integers
to prove the upper assertion of (F57).

The same arguments hold for every prescribed sequence of grid
origins. Thus (F57) describes a sequence converging in measure to
a finite positive value on the support, with that value as its
pointwise lower limit, yet with arbitrarily high upward excursions
there at almost every length location. This is a property of the
finite readings of the single stationary scalar distribution.
Neither a random choice of initial history nor any spatial
averaging over the measured charts is present in the statement.

## 22. An integral test for the upward excursions

The excursions in (F57) admit a sharp almost everywhere test.
Let \(D_j\ge1\) be nondecreasing, and use arbitrary prescribed
translations. At Lebesgue-almost every \(y\in K_q\),
\[
 \boxed{\displaystyle
 \limsup_{j\to\infty}\frac{f_{q,j}(y)}{D_j}
       =
 \begin{cases}
      0,&\displaystyle\sum_{j\ge2}(jD_j)^{-1}<\infty,\\
      +\infty,&\displaystyle\sum_{j\ge2}(jD_j)^{-1}=\infty .
 \end{cases}}                                                   \tag{F64}
\]
In particular
\[
            \limsup_{j\to\infty}\frac{\log f_{q,j}(y)}
                                      {\log\log j}=1 .
\]
Here \(D_j\) denotes only the deterministic thresholds in this
section, not a sampled log density. We use the equivalent series
\(\sum_{n=2^m}1/D_n\), by dyadic grouping.

For the convergence case take \(n\le j\le 2n\).
Off \(\mathcal B_a\) from §16, the level-\(j\) density equals its
version with \(g_j^a\), which is at most the corresponding average
of \(\sqrt{1+2n}\,(T_q)_*(g_n^a\nu)\) by monotonicity.
This last measure has mass \(O_a(1)\) by (F23). The uncentered
maximal inequality bounds the length where any such density
exceeds \(\delta D_n\) by \(C_a/(\delta D_n)\).
Sum over dyadic \(n\), then decrease \(\delta\) and increase \(a\).
The lengths of \(\mathcal B_a\) tend to zero.

### The pooled stopping measures

For the divergent case fix \(a\ge0\), an integer \(B\ge4\) which
is a power of two, and \(D>1\). Use dyadic starting levels \(n\),
and set
\[
             A_n=D D_{Bn},\qquad b_n=\log A_n-\tfrac12\log(1+n).
\]
The series \(\sum 1/A_n\) diverges. We may omit all levels with
\(A_n>n^{1/4}\), since their sum of reciprocals is finite, and
ignore bounded initial levels. Let \(\mathcal N\) be any finite
collection of the remaining levels with
\[
         Z=\sum_{n\in\mathcal N}1/A_n\ge1,\qquad
                          p_n=1/(ZA_n).
\]
In particular \(p_n A_n\le1\).

Modify §19 by starting with the entire weighted input
\(\sqrt{1+n}\,g_n^a\nu\). Its weight is determined at \(\tau_n\).
Stop immediately at \(\tau_n\) if \(R_{\tau_n}\ge b_n\),
otherwise at the first crossing of \(b_n\) after \(\tau_n\).
Call the resulting density obtained by spreading mass \(r_n^*\).
Use the same terminal interval \(I_w\) determined by the original
unweighted cylinder contribution as in §19. Thus on \(I_w\)
we have \(f_{q,j_w}\ge A_n/4\), including immediate stops.
The measures \(r_n^*\,dy\) converge weakly to \(f_q^a\,dy\) by
§14 and the \(O(2^{-n})\) transport bound. We claim that
\[
                         r=\sum_{n\in\mathcal N} p_n r_n^*       \tag{F65}
\]
is uniformly integrable over the finite collections \(\mathcal N\).
Individual \(r_n^*\) need not have that property for growing
\(A_n\). The normalization \(p_n A_n\le1\) will enter at precisely
the light-cell step of §20.

### Uniform integrability of the pool

Use the auxiliary grid of §20. We prove
\[
               \sum_{j\ge0}\mathbb E_{\rm grid}
                         \mathcal E_j(r\,dy)\le C_a.             \tag{F66}
\]
By the capped entropy argument this time starting at level zero,
the initial mass bound \(O_a(1)\) then gives uniform integrability.

For each \(j\) and \(n>j\), replace that component's signed child
discrepancies by those of the true projection of
\(\sqrt{1+n}\,g_n^a\nu\). The transport error costs at most
\(C_a2^{j-n}\) in expectation by averaging boundaries. The sum
of the true absolute discrepancies over \(j<n\) is bounded
uniformly by (F50) and the total mass bound for the finitely many
small \(j\). For \(n\le j\) make the active-path reduction in §20,
including immediate stops. Each terminal mass costs at most a fixed
multiple of itself in the sum over all \(j\ge n\).
Weighting by \(p_n\), all these omitted discrepancy terms cost
\(O_a(1)\). For the positive excess of the active parent mass
over the full parent mass the same transport estimate applies
because unstarted components simply add nonnegative parent mass.
Consequently it suffices to estimate (F62) with \(m,\Delta\)
for the weighted sum of the active components \(n\le j\).

Use Cauchy–Schwarz in its numerator first across \(n\le j\), with
factors \(C(1+\log(j/n))^2\), valid since the \(n\)'s are dyadic.
For each \(n\) use the second Cauchy–Schwarz and the dyadic
decomposition in §20 at barrier \(b_n\). On starting prefixes
keep the constant multiplier \(g_n^a\in[0,1]\). Its nonzero set
is contained in \(\{\mathcal M_n\le a+C\}\). The whole active
component has additional normalization \(p_n\sqrt{1+n}\).
Thus a class of height \(H_r\) now has scaled word density at
most \(p_n A_n e^{-H_r/3}\le e^{-H_r/3}\).

For precision in applying (AC13), the absolute discrepancy bound
on heavy cells remains valid for such a multiplier, with the
benchmarks, cut tests and heavy cells computed on the unweighted
admitted set before multiplying. Indeed in its proof insert the
multiplier only on the words retained at the first good cut,
which is later than the starting stop. The upper bounds on masses
of parameter balls persist. The no-good input cost is dominated
by the same unweighted exception and the signed test can still
have arbitrary signs on the chosen cells. Use the factor
\(p_n\sqrt{1+n}\) on the resulting inequality. For the squared
terms retain the common denominator \(m+2^{-j}\), at least the
actual weighted component mass on the parent. On the light cells
the scaled **unweighted** component mass is less than
\(2^{-j}p_n A_n e^{-H_r/3}2^{40K_r}\), so its ratio to the
denominator is \(O(e^{-cH_r})\). This gives the estimate (F63)
with its leading factor \(C_D\sqrt{1+n}\) replaced by
\(C p_n\sqrt{1+n}\), independently of \(A_n\). The unassigned
parts are bounded by their weighted masses.

It remains to justify the factor \((1+\log(j/n))^2\) in the
occupation bounds. Conditional on admission at level \(n\), the
expected survival cost after averaging over the initial prefixes
satisfies the following bound for \(s\ge2n\).
\[
 \sqrt{1+n}\,\Pr\{\mathcal M_n\le a+C,\ R_{\tau_n}<b_n,\
          \text{no hit of }b_n\text{ through }\tau_s\}
                                     \le C_a\sqrt{n/s}.         \tag{F67}
\]
By (F23) after \(\tau_n\) there is a denominator \(c\sqrt s\),
since the number of further signs is at least \(c s\).
The average numerator \(1+(b_n-R_{\tau_n})_+\) on the initial
event has bounded integral under the original law, uniformly in
\(n,A_n\). Indeed \(b_n\le0\) for large \(n\). Stop the forward
martingale at the earlier of \(\tau_n\) and the first crossing
of \(a+C\) by \(R\). On crossing, its terminal value is bounded
above by \(a+C'\). On survival, \(R_{\tau_n}\) is also bounded
above by a fixed constant. The stopped mean zero and bounded
martingale approximation therefore bound the integral of its
negative part on survival. This proves (F67).

For each fixed height class \(r\) and lag \(g\) in (F63), including
\(g=0\) for the first term, indices with \(j\le C'(n+K_r+g+1)\)
incur at most an additional polynomial in \(1+H_r+g\) from the
logarithm. The occupation bounds of §20 still apply there, and
this range includes every occurrence of the unbounded top class
\(r=r_*(j)\) by taking \(C'\) large. For larger \(j\) group
\(2^l n\le j<2^{l+1}n\). Every counted ancestor time or tested
cut is at least \(2^{l-1}n\) by the formulas for \(h_r,t_g\).
Start the occupation estimate at the earlier stop of level
\(2^{l-2}n\), where the same no-hit constraint already holds.
Condition there, use (F54) as in §20 for the remaining visits,
and use (F67) for the earlier survival. The scaled bound for
the group is
\[
                 C_a(1+H_r+g)^2\,2^{-l/2}.
\]
This absorbs the additional \(O((1+l)^2)\) factor upon summation.
The identical argument covers the bounded-gap remainder at level
\(j\) itself. Hence after summing over \(j,r,g\), each starting
component costs \(O_a(p_n)\), including the log factors. This
proves (F66) and uniform integrability of (F65).

### From the pooled bound to infinitely many high levels

Take successive finite collections as above with minimum \(n\)
tending to infinity. Each pool converges weakly to \(f_q^a\,dy\)
by the individual weak convergence. Uniform integrability gives
convergence against bounded measurable functions. The total
pooled mass stopped after \(\tau_{Bn}\), with this cutoff taken
separately for each component, is bounded by \(C_a/\sqrt B\)
by (F67). To guarantee \(j_w\le Bn\) one can instead stop the
test at \(\tau_{Bn-2}\), with the same bound after enlarging
the constant. Thus all but \(C_a/\sqrt B\) of the mass lies on
cells of levels \(j\ge\min\mathcal N\) where
\[
                       f_{q,j}\ge A_n/4\ge D D_j/4
\]
by monotonicity of \(D_j\). For every fixed \(N\) the set where
\(f_{q,j}<D D_j/4\) for all \(j\ge N\) therefore has integral
against \(f_q^a\,dy\) at most \(C_a/\sqrt B\). Since the divergent
series supplies the pools for every such \(B\), let \(B\to\infty\).
Increase \(a\) through the integers and use positivity of the
limiting length density. Finally union over \(N\) and increase
\(D\). This proves (F64) and its logarithmic consequence.

## 23. An exact posterior on typical length fibers

The normalization in §14 produces a second inverse problem.
At a point sampled from the **stationary** scalar distribution
the critical exact inverse is almost surely unique in that
distribution. At almost every **length** location in the support
we will find a canonical diffuse posterior with a different
asymptotic law.

Write \(\Gamma_q^a\) for the finite **hard** measure of (F49)
with barrier \(a\ge0\), using the width-time factor \(\kappa\).
Let \(S(x)=\sup_{i\ge0}R_i(q,x)\). The measures increase with
\(a\) by construction, and
\[
     \Gamma_q^\infty=\lim_{a\to\infty}\Gamma_q^a,\qquad
     \Gamma_q^\infty|_{\{S\le a\}}=\Gamma_q^a,\qquad
                 (T_q)_*\Gamma_q^\infty=f_q(y)\,dy.             \tag{F68}
\]
To check consistency, \(\Gamma_q^a\) is supported on \(S\le a\)
by testing every finite prefix. For \(b>a\), restrict the
\(\Gamma_q^b\) mass of a cylinder to \(\{\rho_a>n\}\) at any
later depth \(n\). Its difference from the \(\Gamma_q^a\) mass
of that cylinder equals
\(\kappa\mathbb E[1_{\mathrm{cylinder}}1_{\{\rho_a>n\}}
(M_{\rho_b}-M_{\rho_a})]\) by (F49). This tends to zero since
the two terminal values are bounded for fixed \(a,b\). The
last assertion in (F68) follows from the smoothing sandwich
\(\Gamma_q^a\le\Lambda_q^a\le\Gamma_q^{a+1}\). In particular the
input and output measures are both sigma-finite. We have
\(\Gamma_q^\infty(S=\infty)=0\).

Every word \(w\) gives the exact factorization
\[
  \Gamma_q^\infty(w\,dz)
       =\nu[w]\,g_w(z)\,\Gamma_{\bar wq}^\infty(dz),\qquad
  g_w(z)=\langle V_1(\bar w),V_1(z)\rangle .                      \tag{F69}
\]
For the justification let \(p=\bar w q\). On \(wz\), costs after
the word equal \(R_w+R_i(p,z)\) up to the log conditional
likelihood of \(z|_i\), bounded by an absolute constant \(C\).
For fixed \(a\) and \(w\) surviving to its end, the restricted
hard measure therefore lies between the two measures on the right
with barriers \(a-R_w-C\) and \(a-R_w+C\) in place of infinity.
A negative lower barrier means the zero measure. This follows by
taking the fixed-depth survival limits of (F49) on the original
and residual inputs, noting that removing \(|w|\) signs leaves
the ratio of square-root factors tending to one. The bounded
continuous likelihood \(g_w\) passes through the weak limits.
If the initial word has exceeded the barrier there is no mass.
Increase \(a\), proving (F69).

Disintegrate \(\Gamma_q^\infty\) given \(T_q=y\), writing
\(\Pi_{q,y}\) for the probability on that exact fiber. It is
defined for Lebesgue-almost every \(y\in K_q\) by (F47) and
(F68). Equivalently use ordinary probability disintegrations
on countably many pieces where the output density has finite
integral. Equation (F69) gives, along sampled paths, simultaneously
at all depths \(n\),
\[
 \log\Pi_{q,y}[w]
       =R_w+\log f_p\left(\frac{y-a_w}{W_w}\right)
                   -\log f_q(y)+O(1),
      \quad w=Z_n,\quad p=\bar wq .                             \tag{F70}
\]
The bounded error is solely the conditional expectation of
\(g_w\) on the residual fiber, taken in logarithms. The
conditional expectation is uniformly bounded above and away
from zero by (B1).

### An information identity with a future supremum

For every fixed barrier \(b\ge0\) and all \(n,u\ge1\),
\[
 \Gamma_q^b\left\{
    \left|\log\Pi_{q,T_q(x)}[Z_n]-\sup_{i\ge n}R_i(q,x)
                           +\log f_q(T_q(x))\right|>u\right\}
                                     \le C(1+b)e^{-cu}.         \tag{F71}
\]
First prove for any chart \(p\) the one-coordinate bound
\[
   \Gamma_p^b\{|\log f_p(T_p(z))-S(z)|>u\}\le C(1+b)e^{-cu}.
\]
Group \(S\) in intervals \([r,r+1]\) with integer \(0\le r\le b\).
On this group the input measure is dominated by
\(\Gamma_p^{r+1}\le\Lambda_p^{r+1}\). If \(f_p>e^{r+u}\), the
set of output locations has length \(O(e^{-r-u})\) by (F47).
Where \(f_p^{r+1}\) exceeds \(e^{r+u/2}\), use (F52) to bound
its integral, and elsewhere multiply the length bound by
\(e^{r+u/2}\). For the low tail \(f_p<e^{r+1-u}\), the image of
\(S\ge r\) has length \(O(e^{-r})\) by first crossing of \(r-1\)
(or the unit length at \(r=0\)). Integrate \(f_p\) on this set.
Sum over \(r\).

For (F71) apply that bound to the tail in (F70), using the upper
hard-barrier comparison before (F69) with level \(b-R_w+C\).
The cost on the original path after \(n\) is \(R_w\) plus the
residual cost up to \(O(1)\). The required sum of coefficients
is at most
\[
     C\sum_{w:\ |w|=n,\ \rho_b>n}\nu[w](1+b-R_w+C)
                                               \le C'(1+b)
\]
by stopping the martingale at \(n\wedge\rho_b\). This proves
(F71). Borel–Cantelli and the increasing union of finite measures
give the almost sure form
\[
       -\log\Pi_{q,T_q(x)}[Z_n]
               =-\sup_{i\ge n} R_i(q,x)+O_x(\log(2+n))
                    \qquad(\Gamma_q^\infty\text{-a.e.}).         \tag{F72}
\]
The posterior of a prefix at an exact scalar point thus involves
the entire future cost, even though the underlying word likelihood
uses only that prefix.

## 24. A conditioned strong approximation

Fix any \(b\) with \(\Gamma_q^b(\Sigma)>0\) and normalize that
measure. On an extension of this probability space one can
construct standard three-dimensional Brownian motion \(\mathbf B\)
such that
\[
        b-R_i=v|\mathbf B(i)|+O_x(i^{0.32})
                                  \qquad\text{almost surely}.   \tag{F73}
\]
We give the coupling proof to specify its dependence on the
conditioning. The additive bounded distortion in \(R_i\) does
not have to be removed to define the stopping rule.

First lift to the two-sided past in (C17). Up to time \(i\)
the unnormalized law for \(\Gamma_q^b\), with this past retained,
has density
\[
        \kappa 1_{\{\rho_b>i\}}\,
                  H_i,\qquad
       H_i=\mathbb E[M_{\rho_b}-M_i\mid\mathcal F_i]
                                     = b-M_i+O(1)               \tag{F74}
\]
on survival. The expectation is taken under the original law.
Nonnegativity follows by stopping at later deterministic times
and passing to the limit as in (F49), also with any event in
\(\mathcal F_i\) in place of a cylinder. The densities are
consistent by the stopped martingale identity, giving a lift
with the required marginal by (F49). Under this lift, for each
dyadic \(n\), the probability of \(d=b-M_n<n^{0.4}\) is
\(O_b(n^{-0.1})\) by (F23), (F74) and normalization. In particular
almost surely eventually \(d\ge n^{0.4}\) at those times.

Conditional on the past at \(n\), under the original law, the
next \(n\) martingale steps admit a coupling with a Brownian
motion \(W\) started at zero such that, outside probability
\(O(e^{-c n^\eta})\) for some \(\eta>0\),
\[
   \max_{0\le i\le n}|M_{n+i}-M_n-vW(i)|\le C n^{0.32}=:e_n,
   \qquad
   \sup_{\substack{0\le s,t\le n\\|s-t|\le1}}
                             v|W(t)-W(s)|\le e_n.               \tag{F75}
\]
These estimates are uniform in the initial past. Use the exit
embedding of §12 from that past. Through all these steps the
clock differs from \(v^2 i\) by at most \(n^{0.56}\) outside
a stretched exponentially small event. Indeed the centered
conditional mean times have the same Hölder concentration as in
(F40) without the record test. Fixing an infinite past changes
their partial sums on a given sign word by \(O(1)\) by geometric
variations and the word probabilities by bounded factors by (B1).
The centered elapsed times given the signs have the uniform
conditional exponential moments used in (F42). Take a union
over \(i\le n\). The Brownian modulus for intervals of length
\(O(n^{0.56})\) up to time \(C n\) is \(O(n^{0.32})\) outside a
stretched exponentially small event by covering with overlapping
intervals and using reflection. Rescale the Brownian motion by
\(v\) and include the unit-interval bound. This proves (F75).

For a surviving past with \(d\ge n^{0.4}\) compare the two
densities on this coupled block,
\[
       \frac{1_{\{\rho_b>2n\}}H_{2n}}{H_n},
       \qquad \frac{C_d}{d},\qquad
       C_z=(z-vW(n))1_{\{\sup_{t\le n}vW(t)<z\}}\quad(z>0).
\]
Both integrate to one by stopping. On (F75) the first numerator
lies between \(C_{d-4e_n}\) and \(C_{d+4e_n}\) for large \(n\),
by the bounded difference between \(M\) and \(R\), including
the unit-interval modulus to compare continuous and integer
survival. Since \(C_z\) is increasing and \(\mathbb E C_z=z\),
the \(L^1\) difference of numerators there is at most \(8e_n\).
The exceptional contribution is negligible by the bounded
martingale steps, Gaussian moments and (F75). Also \(H_n=d+O(1)\).
The two probability densities therefore differ in \(L^1\) by
\(O(n^{-0.08})\).

Under the second density \(d-vW(t)\) has the law of the Euclidean
radius of a three-dimensional Brownian motion of variance rate
\(v^2\) in each coordinate, started at radius \(d\). Indeed by
reflection the killed transition density on the positive half-line
is \(p_t(y-x)-p_t(y+x)\) for \(x,y>0\), with \(p_t\) the centered
normal density of variance \(v^2 t\). The change of measure
multiplies this by \(y/x\) at every step by telescoping. Integrating
the three-dimensional Gaussian density over the sphere of radius
\(y\) about the origin, starting at a vector of length \(x\),
gives precisely this kernel.

Use the common part of the two block probabilities and couple the
remainders arbitrarily. The resulting signs have their lifted
transition law, and their future gaps \(b-M_{n+i}\) differ at the
integer times from the indicated radius by at most \(e_n\) except
with conditional probability \(O(n^{-0.08})\). The exceptional
set in (F75) remains negligible after either weighting. To make
successive blocks consistent, at the start of a block choose
the initial vector of length \(d\) along the current vector
\(v\mathbf B(n)\), using a fixed direction at zero. Given the
coupled radial trajectory, sample the three-dimensional increments
conditionally on those radii, using rotation of the fixed-axis
construction. Marginally these are fresh Brownian increments
independent of all earlier blocks. The existence of such conditional
laws follows on the usual continuous path spaces. All couplings
can be chosen measurably by taking the minimum of the two
densities above and the product of the normalized remainders.
On a bad initial gap simply take independent continuations.

Proceed on the dyadic blocks, initializing through time one
with the required marginals. Only finitely many bad gaps and
failed blocks occur almost surely, by the summable dyadic bounds.
On a successful block, starting the same increments at
\(v\mathbf B(n)\) changes the radius by at most the absolute
initial radius error by the triangle inequality. Thus the maximal
error increases by at most \(e_n\) on that block. Summing the
geometric series through each dyadic length and using
\(|M_i-R_i|\le C\) proves (F73).

## 25. Critical ambiguity on a length fiber

Under each normalized \(\Gamma_q^b\) of positive mass there is a
standard one-dimensional Brownian motion \(W\) on an extension
such that
\[
 \boxed{\displaystyle
       -\log\Pi_{q,T_q(x)}[Z_n]
             =v\max_{0\le s\le n}W(s)+O_x(n^{0.4})
                                        \quad\text{a.s.}}        \tag{F76}
\]
This compares the same posterior \(\Pi\) for all barriers \(b\).
The coupling is for a sampled fiber and path. It does not assert
a Brownian approximation under conditioning on every fixed fiber.

First one may pass from (F73) to the future infimum with error
\(O_x(n^{0.4})\). For standard three-dimensional Brownian motion,
almost surely for all sufficiently large real \(t\),
\[
                         t^{0.46}\le|\mathbf B(t)|\le t^{0.52}.
\]
The upper bound follows from Gaussian maxima on dyadic intervals.
For the lower bound, from radius \(r\) the chance of ever reaching
radius \(s<r\) is at most \(s/r\) by stopping the harmonic function
\(1/|x|\) on annuli. At dyadic time \(l\) the expected reciprocal
radius is \(C/\sqrt l\), so the probability to reach radius
\((2l)^{0.46}\) afterwards is summable over dyadic \(l\).
These bounds and (F73) show that for large \(n\) the two future
infima, of the continuous radius and the discrete gaps, are
attained before \(n^{1.2}\), since \(1.2\cdot0.46>0.52\).
On this interval the error of (F73) is \(O_x(n^{0.384})\)
and the continuous unit-time modulus is \(O_x(\log n)\) by
Gaussian maxima. Therefore (F72) yields
\[
      -\log\Pi_{q,T_q(x)}[Z_n]=
                    v\inf_{s\ge n}|\mathbf B(s)|+O_x(n^{0.4}).
\]

For completeness, the future infimum process of this radius has
the law of the running maximum of standard Brownian motion.
Write \(m_t=\max_{s\le t}W(s)\), \(Y_t=2m_t-W(t)\).
By reflection, given \(Y_t=y\), \(m_t\) is uniform on \([0,y]\).
This remains true with any finite earlier list of \(Y\)'s given,
as the following transition calculation verifies. Start with
\(Y=y>0\) and a uniform \(m\in[0,y]\). After time \(t\), at
\(Y'=y'\) and \(0<m'<y'\), the joint density contribution with
unchanged maximum is
\[
    \frac{1_{\{m'<y\}}}{y}
             \big(p_t(y'-y)-p_t(y+y'-2m')\big),
\]
where \(p_t\) now has variance \(t\). The contribution from a
strictly new maximum is
\[
     \frac{1}{y}\int_0^{\min(y,m')}
          \frac{2(y+y'-2m)}{t}p_t(y+y'-2m)\,dm .
\]
The first is the killed Brownian kernel at the old maximum, the
second the derivative of the reflected endpoint formula with
respect to the new maximum. Their sum is
\((p_t(y'-y)-p_t(y+y'))/y\), constant in \(m'\). Integrating over
\(m'\) gives the radial kernel of §24 at \(v=1\). From zero the
same law follows by the ordinary joint reflection formula or the
limit as \(y\downarrow0\). Thus \(Y\) has the law of the radial
process by induction and continuity. Moreover
\(\inf_{s\ge t}Y_s=m_t\) since \(Y_s\ge m_s\) and Brownian motion
subsequently returns to \(m_t\) almost surely. This holds
simultaneously first for rational times and then for all times.
One may therefore realize the one-dimensional motion conditionally
on the radial path, proving (F76).

### A second integral test on exactly the same length locations

Let \(D_n\ge1\) be deterministic and nondecreasing. For Lebesgue
almost every \(y\in K_q\), for \(\Pi_{q,y}\)-almost every \(x\),
\[
 \boxed{\displaystyle
 \liminf_{n\to\infty}
       D_n\,\frac{-\log\Pi_{q,y}[Z_n]}{\sqrt n}
       =
 \begin{cases}
     +\infty,&\displaystyle\sum_{n\ge2}(nD_n)^{-1}<\infty,\\
      0,&\displaystyle\sum_{n\ge2}(nD_n)^{-1}=\infty .
 \end{cases}}                                                   \tag{F77}
\]
Thus the very same numerical test that governs the high excursions
of the measurable density in (F64) governs the low excursions
of information on the exact fiber, with reciprocal thresholds.
The test makes no claim that their individual exceptional indices
coincide.

Here is a direct proof. For Brownian maxima \(m_n\) the convergent
case follows by reflection and Borel–Cantelli at dyadic \(n=2^j\)
and then monotonicity on the intervening intervals. In the divergent
case keep dyadic levels \(n\) with \(D_n\le n^{0.05}\), still
giving a divergent sum of the reciprocals. For fixed
\(0<d<1\) set \(E_n=\{m_n<d\sqrt n/D_n\}\), of probability
comparable to \(d/D_n\). For two retained levels \(l<n\),
reflection after \(l\) gives
\[
   \Pr(E_l\cap E_n)\le C\Pr(E_l)
                            \big(\Pr(E_n)+\sqrt{l/n}\big).
\]
Indeed the survival chance from \(W(l)\) is at most
\(C(d\sqrt n/D_n+(-W(l))_+)/\sqrt n\), and
\(\mathbb E[1_{E_l}(-W(l))_+]\le C d\sqrt l/D_l\) by stopping
at the earlier of \(l\) and the crossing of \(d\sqrt l/D_l\).
The pair bound and Cauchy–Schwarz give positive probability of
infinitely many \(E_n\) by taking arbitrarily long sums on every
tail. The event that the liminf of \(D_n m_n/\sqrt n\) along
these retained dyadic levels is at most \(d\) is a tail event
of independent increments. Changing a bounded initial segment
alters the maxima by at most a bounded amount, negligible at
these levels. Thus the probability is one. Decrease \(d\) to zero.

These arguments transfer by (F76). In the divergent case the
retained levels have negligible approximation error after the
indicated normalization. In the convergent case one can replace
\(D_n\) by \(\min(D_n,n^{0.05})\), still with convergent series.
The almost sure statements hold under each normalized hard measure
and therefore under their increasing limit. Disintegrate by (F68)
and use \(f_q>0\) almost everywhere on \(K_q\) to obtain (F77).

### The full fiber and the posterior have different sizes

For the same almost every length location, \(\Pi_{q,y}\) is
nonatomic and has full support in the exact fiber \(T_q^{-1}(y)\).
Indeed (F77) with \(D_n=n^{0.05}\) gives divergence of the
information. A feasible cylinder \(w\) has \(y\in a_w+W_w K_p\),
where \(p=\bar wq\), and on almost every point of this image
its posterior mass is positive by (F69), (F47) and the two-sided
Gibbs bound. Intersect the full-measure conditions over the
countably many words. In particular there are no isolated
codings in this compact fiber, which is a Cantor set.

The path law is finer than zero dimensionality. With the convention
of linear interpolation, almost surely on these posteriors the
profiles
\[
       t\longmapsto\frac{-\log\Pi_{q,y}[Z_{\lfloor nt\rfloor}]}
                       {v\sqrt{2n\log\log n}},\qquad 0\le t\le1
\]
are relatively compact with limit set
\[
 \left\{g:g(0)=0,\ g\text{ absolutely continuous},\
                    g'\ge0\text{ a.e.},\ \int_0^1(g')^2\le1\right\}.
                                                                  \tag{F78}
\]
Indeed apply the Brownian functional law of the iterated logarithm
used in [arcsine §6](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/arcsine.md)
to (F76) and the continuous running-maximum operation. Interpolation
on integer time changes the Brownian maximum by a negligible amount
on this scale by Gaussian maxima. Taking the running maximum of an
absolutely continuous function starting at zero preserves absolute
continuity, and its derivative is zero off contact and equals the
original derivative almost everywhere on the contact set. Thus
the energy cannot increase. Each displayed candidate is its own
running maximum. Transfer from the hard measures to the a.e. fiber
as in (F77).

In particular the posterior has local dimension zero almost surely
both for the ordinary symbolic metric and for the cylinder-width
metric, since the information is \(o(n)\) and log inverse widths
are comparable to \(n\). The **whole** fiber has Hausdorff and
packing dimensions \(S-1>0\) in the cylinder-width metric in the
positive-pressure critical case by
[fixed chart §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/fixed-chart.md).
That result uses a different posterior induced by the width
equilibrium probability. The conditional probabilities here come
from the survival change of measure recovered with the square-root
normalization, and concentrate on a much smaller subset while
still charging every nonempty relative cylinder.

## 26. A faithful observation space with diffuse point posteriors

Let \(g\in C(\Sigma,\mathbb R)\). At level \(J\), use the weighted
measurement
\[
 \mu_{q,g}=(T_q)_*(g\nu),\qquad
 f_{q,g,J}(y)=\sqrt{1+J}\,2^J\mu_{q,g}(I_J(y)).
\]
Here \(\Sigma\) is the one-sided binary shift. In terms of the
exact posterior of §23 define
\[
             (Pg)(y)=\int g(x)\,\Pi_{q,y}(dx).
\]
This is a unital positive operator into \(L^\infty(K_q,dy)\).

1. The observable fields \(f_{q,g,J}\) converge in Lebesgue
   measure to \(f_q\,Pg\), with zero extension off the support.
   In particular the stationary posterior means at finite mesh
   converge in length measure on \(K_q\) to \(Pg\).
2. The map \(P\) is an **isometric order embedding**. Its
   representing probabilities are diffuse and have full support
   on their exact fibers at almost every length point. Nevertheless
   their essential range has every point mass \(\delta_x\) in its
   weak closure.
3. The ordered space of these limiting posterior means, together
   with \(f_q\) and the measured real coordinate, recovers the
   compact symbolic input space, its original probability and
   the scalar coding map up to the natural isomorphism. This
   formulation uses the whole space of continuous input weights.
   No reconstruction of that space from a single scalar function
   is being assumed.

**Proof of the observable limit.** For a fixed cylinder weight
\(g=1_{[w]}\), apply §15 to the measures restricted to \([w]\).
For all sufficiently large \(j\) the cut \(h=j-K-2\) used there
already sees \(w\). Thus its indicator simply restricts the
retained set in the proof of (F50), and the rare complementary
event has at most its former probability. All the estimates
survive. Weak convergence follows by the same restriction in
(F49), so we again have \(L^1\) convergence for each fixed
barrier. Remove the barrier off \(\mathcal B_a\) as in §16 and
use (F68). This proves the first assertion for cylinders and
their finite linear combinations. Uniform approximation works
for every continuous \(g\) since the error at finite level is
at most the uniform input error times \(f_{q,J}\), a sequence
bounded in measure. Division by \(f_q>0\) gives the posterior
statement, with arbitrary versions on empty cells.

### Recovering the entire joint law

Put \(Z_t=\int\min(f_q,t)\,dy\) and define the clipped input
probability on \(\Sigma\) by
\[
           \eta_t(dx)=\frac{1}{Z_t}
                       \int \min(f_q(y),t)\Pi_{q,y}(dx)\,dy .
\]
Then
\[
               \eta_t\ \Longrightarrow\ \nu,\qquad
 \frac{1}{Z_t}\min(f_q(y),t)\,dy\,\Pi_{q,y}(dx)
                   \ \Longrightarrow\ \nu(dx)\delta_{T_q(x)}(dy).
                                                                  \tag{F79}
\]
For the first convergence compare the unnormalized joint measure
with \(\Gamma_q^\infty\) restricted to \(S\le a\),
\(a=\lfloor\log t\rfloor\), using the scalar output along each
path. Omitting the paths with \(S>a\) from the clipped measure
costs at most \(t|\mathcal B_a|=O(1)\), since all their outputs
hit a first-crossing hull. The restriction of the unclipped
measure has mass \(\kappa a+O(1)\) by (F49). The clipped total
mass is \(\kappa\log t+O(1)\) by (F47). On \(S\le a\) clipping
only decreases mass, so the total variation cost of the entire
comparison is \(O(1)\). By the stopped cylinder argument of
(F56), \(\Gamma_q^a[w]=\kappa a\,\nu[w]+O((1+|w|)\nu[w])\).
Hence the clipped input probabilities converge on all cylinders.
In fact the same error bound summed over a depth-\(d\) partition
gives total variation \(O((1+d)/\log t)\) there. The joint
convergence follows by continuity of \(T_q\).

A stronger statement retains the posterior itself as a point
of the compact probability space \(\mathcal P(\Sigma)\).
\[
      \frac{\min(f_q,t)}{Z_t}\,dy\,\delta_{\Pi_{q,y}}(d\pi)
            \ \Longrightarrow\ \mathrm{Law}_\nu(T_q(x),\delta_x).
                                                                  \tag{F80}
\]
Indeed take any subsequential weak limit on this compact product.
Averaging the probability coordinate in the limit gives (F79)
against every continuous test. Conditional on the first coordinate,
this barycenter is a point mass for \(\mu_q\)-almost every point
by the [critical exact inverse](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/critical-reading.md).
A mixture whose barycenter is a point mass is supported on that
point mass, by testing a countable generating algebra. This
identifies the whole limit and proves (F80).

### Intrinsic order and evaluation

By (F80) and full support of \(\nu\), every neighborhood of each
\(\delta_x\) is hit by the posterior on a set of positive length.
It follows directly that
\[
   \operatorname*{ess\,sup} Pg=\max_\Sigma g,\qquad
   \operatorname*{ess\,inf} Pg=\min_\Sigma g .                   \tag{F81}
\]
Thus \(P\) has the asserted order and norm properties. In general
\(P(g^2)\ne(Pg)^2\). Indeed for a.e. length point some cylinder
indicator has positive conditional variance by diffuseness, so
one of the countably many such indicators does so on a positive
length set. On the other hand (F80) gives, for any finite list,
\[
     \lim_{t\to\infty}\frac1{Z_t}
       \int \prod_i(Pg_i)(y)\,\min(f_q(y),t)\,dy
                                  =\int\prod_i g_i\,d\nu .       \tag{F82}
\]
In this sense ordinary products on the length space recover the
original joint moments even though \(P\) need not preserve products.

For the dictionary-free formulation, take the range of \(P\)
as a unital ordered space of functions modulo length null sets.
Its positive linear functionals with value one on the unit
are precisely the probability laws on the compact input, by (F81)
and representation on continuous functions. Their extreme points
are the evaluations, and their weak-star topology on those
extremes gives the original compact topology. Equivalently a
non-point probability splits by restriction to a set of probability
strictly between zero and one, whereas an evaluation has no
nontrivial splitting. Compactness and separation by continuous
functions identify the evaluation map homeomorphically with the
extreme boundary. This recovers the compact input without a
specified identification of its individual states. The real
coordinate \(y\) belongs to the range as \(P T_q\), so evaluating
this member at the extreme states recovers the coding. The limit
in (F82) with one factor recovers the input probability. A
designated shift or a choice of names for the binary digits would
require its own data. Neither is inferred just from the abstract
ordered space.

There is also a quantitative boundary statement. Even along
**unaveraged** upper tails \(\{f_q>t\}\), the posterior approaches
the set of point masses in probability under normalized length.
For any weak limit of the corresponding laws of
\((y,\Pi_{q,y})\), the first marginal is equivalent to \(\mu_q\)
and the random probability is its exact inverse point mass.
Here equivalence allows different weights, in contrast to the
specific limiting law in (F80).

To prove it use the unnormalized joint measures
\[
       \vartheta_t(dy,dx)
                =t\,1_{\{f_q>t\}}\,dy\,\Pi_{q,y}(dx)
          =\frac{t\,1_{\{f_q(y)>t\}}}{f_q(y)}\,\Gamma_q^\infty(dx),
                \qquad y=T_q(x).
\]
Their total masses are bounded above and away from zero by (F47).
For each clopen \(E\) decided at depth \(d\), the stopping formula
of §17 gives
\[
     \Gamma_q^\infty(E,\ b<S\le b+l)
              =\kappa(l+O(1))\nu(E),\qquad b\ge C(1+d),\quad l>0 .
\]
Indeed both stopped terms through \(d\) then coincide, and the
overshoots are uniformly bounded. Write \(t=e^u\).
For fixed large \(k\), the part of \(\vartheta_t\) where \(S>u+k\)
has mass at most \(t|\mathcal B_{u+k}|\le C e^{-k}\).
The part with \(S\le u-k\) has mass \(O(e^{-ck})\) by (F52).
Its projected measure is bounded by \(f_q^{u-k}\,dy\), and
\(\{f_q>e^u\}\) has length \(O(e^{-u})\), so split at
\(f_q^{u-k}=e^{u-k/2}\). The intervening mass on \(E\) is at
most \(C(1+k)\nu(E)\) by the stopping formula.

Conversely restrict \(\Gamma_q^\infty\) to
\(u+k<S\le u+k+l\), choosing \(l\) fixed larger than twice the
uniform overshoot error. Its mass on \(E\) is at least \(c\nu(E)\)
for large \(u\). The part with \(f_q\le t\) costs at most
\(t|\mathcal B_{u+k}|\), and the part with
\(f_q>t e^{2k+l}\) costs \(O(e^{-ck})\) by the same split
using (F52). The remaining mass is multiplied by at least
\(e^{-2k-l}\) in \(\vartheta_t\). Consequently any subsequential
input limit \(\vartheta\) satisfies
\[
 e^{-2k-l}\big(c\nu(E)-C e^{-ck}\big)
       \le\vartheta(E)\le C(1+k)\nu(E)+C e^{-ck}.               \tag{F83}
\]
The constants do not depend on \(E\), so these inequalities extend
from the clopen algebra to all Borel sets by simultaneous
approximation under the two finite measures. Letting \(k\) grow
proves mutual absolute continuity. The joint limits are still
supported on \(y=T_q(x)\) by continuity, so the barycenter
argument for (F80) gives the asserted concentration on inverse
point masses. Formula (F83) does not prove a nonaveraged tail
constant.

## 27. An exact tail constant after sampling the past

At each individual chart (F47) is a two-sided tail bound. For
the stationary ensemble of histories the ordinary tail has an
exact limit, with no averaging over height. Let \(\lambda\) be
the stationary law of the infinite history \(p\), written newest
sign first. Keep \(\mu_p=(T_p)_*\nu\) and \(f_p\) as in §14.
For every integrable history weight \(V\) and continuous test
\(\Phi\) on \([0,1]\),
\[
 \boxed{\displaystyle
 \lim_{t\to\infty}t\int V(p)
           \int_{\{f_p>t\}}\Phi(y)\,dy\,d\lambda(p)
             =\kappa\int V(p)\int\Phi\,d\mu_p\,d\lambda(p).}     \tag{F84}
\]
This is weak convergence in the history variable against every
fixed integrable weight. The input law in this formula is the
independent law \(\nu\), as before. The proof first treats an
input conditionally stationary given \(p\).

Define
\[
 \rho_p=g_p\nu,\qquad g_p(x)=\langle V_1(p),V_1(x)\rangle,
 \quad
 \mathfrak f_p(y)=f_p(y)\int g_p(z)\Pi_{p,y}(dz).
\]
The density limit of §26 applies to this input, and
\(\mathfrak f_p\asymp f_p\) on its support. These fields may be
chosen measurably jointly in \(p,y\). For example the
length-limit construction uses the increasing limits of the
finite barrier densities, each the a.e. dyadic differentiation
limit of measures whose cylinder masses are given by (F49).
Measurability for weighted inputs follows first for cylinder
weights and then by uniform approximation, including continuous
dependence of the weights on the chart.

At a random next sign \(s\) of law \(p_s=\rho_p[s]\), the new
history \(sp\) has stationary law \(\lambda\), and the conditional
continuation has law \(\rho_{sp}\) by (B1). Set
\[
       r_s(p)=\log(p_s/W_s(p)),\quad
       P u(p)=\sum_s p_s u(sp).
\]
Here \(P\) denotes the history transition in this section. For
a real argument \(x\), put \(C_p(x)=\int\min(\mathfrak f_p,e^x)\).
We have uniformly for \(x\ge0\)
\[
           C_p(x)=\kappa x+O(1),\qquad
                       \operatorname{Lip}(C_p)\le C.             \tag{F85}
\]
Indeed replacing \(\min(\mathfrak f_p,t)\) by
\(\min(f_p,t)\int g_p\,d\Pi_{p,y}\) costs at most
\(C t|\{f_p>c t\}|\) in \(L^1\), bounded by (F47).
The unnormalized cylinder estimate in (F79), applied successively
to cylinder approximations of \(g_p\) with uniform geometric
variations, gives \(\kappa\log t+O(1)\) for its integral.
The derivative bound follows from the same upper tail by
integrating lengths over thresholds. The Lipschitz estimate also
holds on the negative axis.

### An integrable defect and a square estimate

Affine restriction and the almost everywhere length limits give
\[
    \mathfrak f_p(y)=\sum_s e^{r_s(p)}
                   \mathfrak f_{sp}((y-a_s)/W_s(p))
                         \quad\text{for a.e. }y,               \tag{F86}
\]
using the origin \(a_s\) in that parent and zero extensions.
Indeed the two component finite-resolution densities add and
the ratios of the square-root normalizations tend to one.
Consequently
\[
          \Delta_p(x)=\sum_s p_s C_{sp}(x-r_s(p))-C_p(x)\ge0.   \tag{F87}
\]
This is just subadditivity of clipping on a sum of positive
functions.

The function \(d(p)=\sum_s p_s r_s(p)\) is Hölder and has
stationary mean zero by criticality and bounded distortion
(applied to the additive log probability divided by width).
There is a bounded \(\zeta\) with \(P\zeta-\zeta=d\).
For instance use \(-\sum_{n\ge0}P^n d\), uniformly convergent
by the normalized Gibbs transfer gap on the history shift.
Indeed the transition probabilities are the positive normalized
Hölder conditional probabilities from (B1). Hence
\[
    H_p(x)=C_p(x)-\kappa x-\kappa\zeta(p),\qquad
     \sum_s p_s H_{sp}(x-r_s(p))-H_p(x)=\Delta_p(x).
\]
These functions are uniformly bounded on every fixed lower-bounded
half-line. Integrate over stationary histories and \(1\le x\le X\).
The integral of the difference is bounded independently of \(X\).
Shift the argument in each integral by \(r_s\), costing a bounded
endpoint error, and use stationarity. Thus \(\Delta\) is integrable
there. Apply the same endpoint argument to \(H^2\). Expanding the
square and using boundedness of \(H\) against the integrable defect
gives
\[
     \int_1^\infty\int\sum_s p_s
            |H_{sp}(x-r_s(p))-H_p(x)|^2\,d\lambda(p)\,dx<\infty .
                                                                  \tag{F88}
\]

For a random continuation \(w=w_1\cdots w_n\) put
\[
     p_n=\bar w p,\qquad
     R(w,p)=\log(\rho_p[w]/W_w(p))
             =\sum_{i=1}^n r_{w_i}(p_{i-1}).
\]
For every **fixed** \(n\), as \(x\to\infty\),
\[
              H_{p_n}(x)-H_p(x+R(w,p))\ \longrightarrow0
                         \quad\text{in }L^1(d\lambda(p)d\rho_p(w)).
                                                                  \tag{F89}
\]
In fact the integrand of (F88) averaged in the histories is
uniformly Lipschitz on a terminal half-line, so tends to zero
there. Its consequence for a one-step difference also holds
with the supremum over a fixed compact interval of argument shifts
inside the expectation. Take a finite mesh and then use the uniform
Lipschitz bound. All random argument shifts along a fixed number
of steps range over such an interval. Telescope along the stationary
chain, proving (F89).

### Translation smoothing of the accumulated cost

For each fixed real \(h\) and fixed final word \(v\) of bounded
length, the following estimate holds uniformly in the initial
history \(p\).
\[
 \sup_{\substack{\|F\|_\infty\le1\\\operatorname{Lip}(F)\le1}}
  \left|\mathbb E_{\rho_p}
    [F(R(w,p)+h)-F(R(w,p))\mid w\text{ ends in }v]\right|
                         \ \longrightarrow0 \quad(n\to\infty).
                                                                  \tag{F90}
\]
We give a direct proof to verify the needed nonlattice effect
at fixed strength. At each fixed \(T>0\), and for any \(A>1\),
the conditional characteristic function is bounded for \(|t|\le T\)
by
\[
             C_{\epsilon,T,A,v}\big(
                 \exp(-c_T n t^2/\log n)+n^{-A}\big).           \tag{F91}
\]

First, for a word of length \(n\),
\[
 R(w,p)=-n\log2+3\log N_1(w)-\log N_2(w)+e(w,p),
\]
where \(e(w,p)\) varies by at most \(C_\epsilon 0.51^l\) among
words with the first and last \(l\) symbols fixed, \(2l\le n\).
For the likelihood this follows from (B1). For the width use
(F4) and the wedge formula for the difference at the two
endpoints \(v_\pm=V_1(\pm^\infty)\),
\[
 \frac{W_w(p)}{A(w)}
 =
 \frac{\langle V_2(p),(\wedge^2 M_w)(v_-\wedge v_+)\rangle/N_2(w)}
 {B_p\prod_{\pm}\big[\langle V_1(p),V_1(w(\pm^\infty))\rangle
                      \langle V_1(\bar w),v_\pm\rangle\big]}.
\]
Here \(V_2(p)=V_1(p)\wedge h_p\), and the factors follow by
canceling the normalizations of \(M_wv_\pm\). By the rank-one
estimate in (F12) the numerator may be evaluated with the outer
product \(V_2(w)\otimes V_2(\bar w)\) up to
\(O_\epsilon(0.14^n)\). All normalized endpoint differences are
bounded away from zero at fixed strength. This proves the
variation bound for the logarithmic error.

Second, (F11) holds for \(3\log N_1-\log N_2\) in exactly the
same way, now with mixed coefficient \(3+O(\epsilon)\)
at a cut. Consequently there is a fixed length \(l_T\) such
that varying any free block of that length in the middle third
of a sufficiently long word, under its law given all other
signs and \(p\), gives
\[
 \left|\mathbb E\big[e^{itR(w,p)}
                          \mid\text{all other signs},p\big]\right|
                             \le 1-c_T t^2,\quad |t|\le T .     \tag{F92}
\]
Indeed take a large fixed \(L\) and \(l_T=\lceil C_*\log_2 L\rceil\).
The conditional probabilities of intervals of length \(1/L\)
are \(O_\epsilon(1/L)\) for the cost, by the modified (F11),
bounded likelihood comparison and the endpoint error. Its range
over the block has length \(O_\epsilon(1+l_T)\) by (B1).
For \(0<|t|\le T\) any translate of \((2\pi/|t|)\mathbb Z\)
has only \(O_{\epsilon,T}(1+l_T)\) points within distance \(1/L\)
of that range. Choose \(L\) large enough that at most half the
probability lies within \(1/L\) of the translate, uniformly in
the translate. Use a translate matching the argument of the
conditional mean exponential. On the complement the cosine
loss is at least \(c t^2/L^2\). This proves (F92), including
the trivial zero frequency.

Place \(\asymp n/\log n\) such blocks in the middle third with
buffers of length \(C_A\log n\). Condition on all other signs,
including the buffers. The resulting law can be replaced in
total variation by a product of single-block laws, and the cost
by a constant plus a sum of single-block functions, both to
error \(O_T(n^{-A})\). Here is a direct verification. Use reference
values on the other free blocks in each single-block change.
Changing a block affects the log of either minor through (B1).
The dependence of this change on a context beyond a buffer is
\(O_\epsilon(0.51^{C_A\log n})\), by cutting at the outer end of
the buffer and subtracting the two cut identities. The same
holds for the two endpoint errors, by the preceding variation
bound (all blocks are in the middle third). Thus telescoping
all the replacements proves the additive approximation. Apply
the identical argument to the log likelihood. Its uniform
additive error gives the claimed total variation approximation
after exponentiating and normalizing. The individual laws are
precisely those of a block with its other sites at the chosen
reference values. Multiply (F92) for these independent laws,
absorbing the phase and probability errors and then unconditioning.
The fixed suffix is among the conditioned signs. This proves (F91).

To conclude (F90), smooth the distribution by a Schwartz probability
of arbitrarily small fixed first absolute moment with Fourier
support \([-T,T]\). Translation by \(h\) changes its smoothed
density in uniform norm by at most \(C_h\) times the integral
of \(|t|\) times (F91), hence by \(O_{\epsilon,T,h,v}(\log n/n)\).
The cost \(R(w,p)\) lies within \([-n^{0.6},n^{0.6}]\) outside
vanishing probability uniformly by the centered Hölder bound
of §12 and Gibbs comparison, also after conditioning on the
fixed last signs. The smoothed density and its translate therefore
have \(L^1\) difference tending to zero. Removing the smoothing
on Lipschitz tests and then decreasing its first absolute moment
proves (F90).

### The averaged derivative and the tail

For any fixed \(h>0\),
\[
  \int V(p)\,[C_p(x+h)-C_p(x)]\,d\lambda(p)
                      \longrightarrow \kappa h\int V\,d\lambda .
                                                                  \tag{F93}
\]
First take \(V\) a cylinder test. Use stationarity to evaluate
at \(p_n\) instead of \(p\). By (F89), for any fixed \(n\)
exceeding the cylinder depth, the contribution of the bounded
corrected functions differs by \(o_{x\to\infty}(1)\) from
\[
  \mathbb E\big[V(p_n)
    (H_p(x+h+R(w,p))-H_p(x+R(w,p)))\big].
\]
The weight \(V(p_n)\) is fixed by the last digits of \(w\).
Extend \(H_p\) from the positive half-line as a uniformly
bounded Lipschitz function, constant to the left of zero.
For fixed \(n\) the extension has no effect at large \(x\).
Now (F90) bounds the last display by a quantity tending to
zero as \(n\to\infty\), uniformly over translations of the
extended functions. This proves (F93) for cylinder tests.
Approximate in \(L^1(d\lambda)\) by (F85) for the general case.
The same proof allows \(x\) replaced by \(x+u(p)\) for any bounded
measurable shift, by approximating it uniformly by a finite-valued
function and using the Lipschitz bound.

To remove the conditional input, fix a depth \(d\) and write
\(\mathfrak f_p=\sum_{|w|=d}F_{p,w}\) by (F86). Each component
is an affine copy of \(\mathfrak f_{\bar w p}\) with density
multiplier \(e^{R(w,p)}\). The mean clipping defect of this
decomposition tends to zero as \(x\to\infty\). Indeed iterate
(F87), using the one-step defect at finitely many bounded
argument shifts. Its stationary mean tends to zero even with
the supremum over such shifts inside the integral, by
integrability, the uniform Lipschitz bound and a finite mesh.
This continues to hold after multiplying each component by
any positive factors bounded by a fixed \(M\). The defect is
nondecreasing in each summand separately, since increasing it
by a fixed amount increases its individual clipped value by at
least the increase in the clipped sum. Thus the new defect is
bounded by \(M\) times the old defect at \(x-\log M\).
Multiplication by bounded tests preserves convergence in mean.

Let \(Q_{x,h}(z)=(z\wedge e^{x+h})-(z\wedge e^x)\).
For any positive bounded factors \(c_w(p)\) bounded away from
zero, (F93) and its shift extension give
\[
   \int V(p)\int Q_{x,h}(c_w(p)F_{p,w})\,dy\,d\lambda(p)
       \longrightarrow \kappa h
            \int V(p)c_w(p)\rho_p[w]\,d\lambda(p).
\]
Indeed change variables in the affine copy. The argument shift
is \(-R(w,p)-\log c_w(p)\) and \(p\mapsto\bar w p\) pushes
the weighted history law to one absolutely continuous relative
to \(\lambda\), by stationarity with positive branch weights.
The fixed word can be stripped back off, so the shifts are
measurable in the new history.

Take \(c_w(p)=1/g_p(x_w)\) for representatives \(x_w\) of
the depth-\(d\) cylinders. The sum \(\sum_w c_w F_{p,w}\)
approximates \(f_p\) from above and below up to relative factors
\(1+O(0.51^d)\), by the uniform variations and positive lower
bound of \(g_p\). This also follows directly by taking length
limits of the ordered finite-resolution measures. The function
\(Q_{x,h}\) is nondecreasing on nonnegative inputs, so the
relative factors can be applied to the approximating sum without
an error proportional to \(x\). Moreover \(\Phi(y)\) is uniformly
approximated on each component support by
\(\Phi(T_p(x_w))\), since their diameters tend to zero.
For nonnegative bounded \(V,\Phi\) sandwich by the two relative
factors, use the vanishing clipping defect at both arguments,
apply the component limits, and then let \(d\to\infty\).
The resulting formula is
\[
   \int V(p)\int \Phi(y)Q_{x,h}(f_p(y))\,dy\,d\lambda(p)
       \longrightarrow
                \kappa h\int V(p)\int\Phi\,d\mu_p\,d\lambda(p).
\]
The bounded-test errors are controlled by (F47), which also
allows \(L^1\) approximation of \(V\). Finally \(Q_{x,h}(f_p)\)
is the integral of \(1_{\{f_p>t\}}\) over
\([e^x,e^{x+h}]\). For nonnegative tests use the preceding
interval and the following interval at \(e^x\) to squeeze the
tail by monotonicity in \(t\), then decrease \(h\) to zero.
Taking differences proves (F84) for signed tests. The proof
does not imply the same ordinary tail constant at a fixed
deterministic history.

## 28. Several independent critical coordinates in an unknown chart

This gives a length-based reconstruction in every dimension,
including four. Let \(1\le k\le d\). Take \(k\) independent weak
critical scalar projections \(\mu_i\) as above, possibly with
different parameters and histories. In the remaining \(d-k\)
coordinates use a probability of continuous density \(g\) bounded
above and below by positive constants on the cube. Omit this
factor for \(k=d\). Let \(h\) be an arbitrary bi-Lipschitz
homeomorphism between open neighborhoods in \(\mathbb R^d\) of
the cube and its image. The measured probability is
\[
             \mu=h_*\big(\mu_1\otimes\cdots\otimes\mu_k
                                                \otimes g\,dx'\big).
\]
The observation coordinate map \(h\) need not be supplied. The
support is the image of the product of supports and has positive
\(d\)-dimensional length. For a point \(y\) put
\[
       U_r(y)=\frac{\mu(B(y,r))}{|B(y,r)|},\qquad
                       L_r=\log_2(1/r).
\]

**Theorem FP.** At almost every length point of the support the
unique exponent \(\alpha\) with a finite nonzero lower limit of
\(L_r^\alpha U_r(y)\) is \(k/2\). Denote this lower limit by \(F(y)\)
and set it to zero elsewhere. Then
\[
 \begin{aligned}
    L_r^{k/2} U_r&\longrightarrow F
                                  &&\text{in length measure},\\
    F(h(x))&=\frac{g(x')}{J_h(x)}
                              \prod_{i=1}^k f_i(x_i)
                                  &&\text{for a.e. }x,
 \end{aligned}                                                   \tag{F94}
\]
\[
 \int\Phi(y)\min(F(y),t)\,dy
       =\frac{\prod_{i=1}^k\kappa_i}{k!}(\log t)^k
                    \int\Phi\,d\mu+O((1+\log t)^{k-1})
                                  \quad(t\ge2).                 \tag{F95}
\]
Here \(J_h=|\det Dh|\), \(f_i,\kappa_i\) are the quantities of
§14, and the error is uniform for tests of bounded Lipschitz norm
at the fixed experiment. Thus the measured singular probability
is recovered from the lower envelope by clipping and normalizing,
with Wasserstein error \(O(1/\log t)\). In four dimensions four
critical coordinates give exponent 2 and clipping coefficient
\(\kappa_1\kappa_2\kappa_3\kappa_4/24\).

The spikes still obey (F64) at dyadic radii \(r=2^{-j}\) with
\(j^{k/2}U_{2^{-j}}\) in place of \(f_{q,j}\). In particular the
exponent in the almost sure upper excursion test does not
increase with the number of critical factors.

### Balls and arbitrary local coordinates

We first note a one-dimensional extension of (F57). For any
fixed \(C>1\), intervals of length comparable to \(r\), within
distance \(Cr\) of \(x\), have normalized density at least
\(f_i(x)-o(1)\) as \(r\downarrow0\), at almost every \(x\).
Indeed the fine-cell lower approximation in §18 still works.
The maximal and differentiation inequalities apply on an enlarged
centered interval of comparable length, and only two boundary
cells are lost. The levels \(J_n\le\log_2(1/r)\le J_{n+1}\)
in that proof can be real as well. In addition, for intervals
\(x+r[c_1,c_2]\) with any fixed \(c_1<c_2\), the normalized
density tends to \(f_i(x)\) in length measure. For the upper
bound, partition the line into cells of length \(\delta r\)
at a fixed \(\delta>0\). Enlarge the tested interval to the union
of the cells meeting it, losing total length at most \(2\delta r\).
Their cell densities at the corresponding bit normalization
converge in measure to \(f_i(x)\) simultaneously. In fact they
are evaluated at \(x\) or translations by a bounded integer
multiple of \(\delta r\), and Theorem FD combines with continuity
of translations in measure for a finite a.e. function of bounded
support. Decrease \(\delta\) to zero.

For \(y=h(x)\) partition a fixed-size multiple of the radius-\(r\)
cube about \(x\) into cubes of side \(\delta r\) with corners at
\(x+\delta r\,m\), \(m\in\mathbb Z^d\). The preimage of the ball
lies in that larger neighborhood. Its inner and outer covers by
these cubes differ by volume \(O_h(\delta r^d)\), since cubes meeting
the boundary map into a spherical annulus of relative thickness
\(O_h(\delta)\), and inverse volume distortion is bounded.
Almost every \(x\) in the cube is interior to it. The preimage
volume divided by \(|B(y,r)|\) tends almost everywhere to
\(1/J_h(x)\) by the bi-Lipschitz change of variables and
differentiation. For fixed \(\delta\), only a bounded number of
rectangle patterns are used. The one-dimensional lower bounds
and convergence in measure apply to all their sides. Multiply
across coordinates and use continuity of \(g\), taking inner
and outer sums and then decreasing \(\delta\) along a countable
sequence. This proves (F94), including the lower bound for the
pointwise liminf. A subsequence from convergence in measure gives
the reverse bound. Changing the exponent now proves uniqueness.

### Clipping a product

For each factor restrict initially to \(f_i\ge1\), put
\(s_i=\log f_i\) and use the measure \(f_i(x_i)\,dx_i\).
For every \(l\ge0\) the integral against a bounded Lipschitz
test \(\varphi\) on \(0\le s_i\le l\) is
\[
                 \kappa_i l\int\varphi\,d\mu_i+O(1)
\]
by (F56), because the clipped tail and the omitted low part both
cost \(O(1)\) by (F47). Thus each unit interval of \(s_i\)
has uniformly bounded mass. On the simplex
\(\sum_i s_i\le l\), integration of any bounded Lipschitz test
of the original coordinates against the product of these measures
can replace each factor successively by
\(\kappa_i\,ds_i\,d\mu_i(x_i)\) with total error
\(O((1+l)^{k-1})\). Indeed freeze the other variables and integrate
the chosen one up to its residual upper endpoint. The other
\(k-1\) height variables have at most the indicated total mass
by the unit-interval bound. The remaining Euclidean simplex has
volume \(l^k/k!\).

The overflow on \(\sum_i s_i>\log t\), integrated against length
and multiplied by \(t\), is \(O((1+\log t)^{k-1})\). To see it,
group the \(s_i\)'s in unit bins. Bins whose lower endpoints
sum to \(j\) have total length \(O((1+j)^{k-1}e^{-j})\) by
the preceding bound and the number of compositions. Sum from
\(j\ge\log t-k\). If some \(f_i<1\), bound those factors by
one and apply the same estimates to the lower-dimensional product,
costing \(O((1+\log t)^{k-1})\) as well. This proves the clipped
asymptotic in product coordinates. After change of variables,
\[
          J_h(x)\min\{F(h(x)),t\}
                 =g(x')\min\left\{\prod_i f_i(x_i),
                                         tJ_h(x)/g(x')\right\}.
\]
The threshold factor is bounded above and away from zero,
so it can be replaced by one at the same overflow cost. Apply
the preceding asymptotic to \(\Phi\circ h\) with \(x'\) fixed
and integrate \(g(x')\,dx'\). This proves (F95).

### The excursion test survives mixing of coordinates

For the upper bound over \(n\le j\le2n\), exclude the images of
product points having some \(x_i\) in the exceptional first-crossing
set \(\mathcal B_a\) of §16. Use enlargements by a larger fixed
constant depending on \(h\), still costing \(O_h(e^{-a})\).
A contribution to \(B(h(x),2^{-j})\) discarded by \(g_n^a\)
in one factor would require a crossing cylinder there of width
at least \(0.49\,2^{-n}\), putting \(x_i\) inside the enlargement.
Thus throughout the block \(j^{k/2} U_{2^{-j}}\) is bounded off
that set by a fixed multiple of the ordinary ball maximal function
of
\[
   h_*\left(\bigotimes_i(T_{q_i})_*\Lambda^a_{q_i,n}
                                      \ \otimes\ g\,dx'\right).
\]
Its mass is \(O_a(1)\) uniformly. The \(d\)-dimensional weak
\((1,1)\) maximal inequality gives exactly the convergent side
of (F64) by dyadic summation. This use of one isotropic maximal
function avoids any loss from a product of separate maximal
functions.

For divergence place inside the preimage ball a cube centered
at \(x\) of side \(c_h2^{-j}\), small enough by Lipschitz continuity.
Its first-coordinate interval contains the ordinary dyadic cell
at depth \(j+C_h\) through \(x_1\), for a fixed integer \(C_h\).
Every other critical coordinate has strictly positive lower
normalized density by the interval bound, and the smooth density
is bounded below on the cube for almost every such \(x\) and small
radii. Apply the divergent side of (F64) to the first coordinate
with thresholds \(D_{l-C_h}\) at \(l=j+C_h\), extending the
sequence at bounded indices. The series criterion is unchanged.
This proves the lower bound for the product and completes FP.

## 29. Counting the critical directions inside a typical fiber

In FP use the sigma-finite product of the \(k\) input measures
\(\Gamma_i^\infty\) and the smooth factor. The projected measure
is exactly \(F(y)\,dy\). Since \(h\) is invertible, the posterior
on the symbolic coordinates is the product of the individual
\(\Pi_{i,x_i}\) at \(x=h^{-1}(y)\), as follows by integration
on rectangles. The smooth coordinates are then known. Write
\(I_n^{\rm fib}\) for the negative logarithm of the posterior
of the sampled \(n\)-prefix in **each** of the \(k\) sign inputs
jointly.

For almost every length location and almost every corresponding
posterior path, the following complementary integral test holds
for each prescribed nondecreasing \(D_n\ge1\).
\[
 \boxed{\displaystyle
 \liminf_{n\to\infty}D_n\frac{I_n^{\rm fib}}{\sqrt n}
  =\begin{cases}
     +\infty,&\displaystyle\sum_{n\ge2}\frac1{nD_n^k}<\infty,\\
      0,&\displaystyle\sum_{n\ge2}\frac1{nD_n^k}=\infty .
    \end{cases}}                                                 \tag{F96}
\]
Consequently
\[
 \limsup_{n\to\infty}
       \frac{\log(\sqrt n/I_n^{\rm fib})}{\log\log n}=\frac1k,
 \qquad
 \limsup_{n\to\infty}
       \frac{I_n^{\rm fib}}{\sqrt{2n\log\log n}}
                                =\sqrt{\sum_{i=1}^k v_i^2}.       \tag{F97}
\]
Thus while the **upper** spikes of the density use the same test
for every \(k\), unusually small losses on the length fibers see
\(k\) through the power on \(D_n\). Four critical directions give
exponent \(1/4\) in the first limit.

**Proof.** Work first under any product of normalized positive-mass
hard changes of measure. By independent couplings in (F76),
\[
       I_n^{\rm fib}=\sum_{i=1}^k v_i
                         \max_{s\le n}W_i(s)+O_x(n^{0.4})
\]
for independent standard Brownian motions \(W_i\).
For the convergent series replace \(D_n\) by
\(\min(D_n,n^{0.05})\) as in (F77). The probability at a dyadic
level that the sum of maxima is at most \(C\sqrt n/D_n\) is
\(O_C(D_n^{-k})\) by independence and reflection. Use
Borel–Cantelli and monotonicity between dyadic levels.
For divergence use the retained dyadic levels with \(D_n\le n^{0.05}\)
and require all maxima to be less than \(d\sqrt n/D_n\)
simultaneously. The event \(E_n\) now has probability comparable
to \((d/D_n)^k\). By independence and the one-dimensional pair
estimate for (F77), for \(l<n\)
\[
       \Pr(E_l\cap E_n)
          \le C_k\Pr(E_l)\big(\Pr(E_n)+(l/n)^{k/2}\big).
\]
This uses \((a+b)^k\le2^{k-1}(a^k+b^k)\). The geometric term
remains summable at dyadic levels. The second moment and tail
argument of (F77) completes (F96).

The first statement in (F97) follows by testing
\(D_n=(\log n)^s\) on either side of \(s=1/k\). For the second,
the lower bound follows from the ordinary Brownian limsup for
\(\sum_i v_i W_i\) at integer times. For the upper bound, at
each fixed \(n\) the sum of maxima is distributed as
\(\sqrt n\sum_i v_i |Z_i|\) for independent standard normal
\(Z_i\). Its upper tail is bounded by \(2^k\) times the normal
tail with variance \(n\sum_i v_i^2\), by taking every choice
of signs. On the levels \(\lfloor(1+\delta)^j\rfloor\)
this gives a summable upper bound at every strictly enlarged
iterated-logarithm constant. Interpolate by monotonicity and
decrease \(\delta\). The pathwise conclusions pass to the
increasing union of the product hard measures, then to the
disintegration by \(F(y)\,dy\), equivalent to length on the
support. This proves the assertions under the indicated quantifiers.
