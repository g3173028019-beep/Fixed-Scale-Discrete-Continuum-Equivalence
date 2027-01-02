# Intermediate spectral powers on oblique tori

A discrete path translation gives the curvature comparison needed for parity separation in arbitrary dimension. It does not require a convex lattice value function. A second operation removes the cost of returns toward the origin, allowing **real** parity channels with no prescribed orientation. On any fixed flat torus, including arbitrary energy coincidences, this gives the sharp coefficient at every positive tick for one explicit finite alphabet of entire sensors.

## 1. Experiment and theorem

Use the strict halves and rank conventions of [PC](predict.md) and [the intermediate construction](middle.md). Let \(Q\) be any positive definite form on the dual lattice, \(|x|=\sqrt{Q(x)}\), and \(V_Q=\operatorname{vol}\{x:Q(x)\le1\}\) in coordinates of lattice covolume one. At tick \(t>0\) use \(K e_p=e^{-t|p|^2}e_p\), \(e_p(x)=e^{ip\cdot x}\). Fix \(a>0,\ s>2\). For every parity class \(\iota\in(\mathbb Z/2)^d\), take the single real function
\[
                  f_\iota=\sum_{j\ne0,\ j\equiv\iota\ (2)}
                                         e^{-a|j|^s}e_j .       \tag{RM1}
\]
The symmetry of each class makes this real, and the series are entire. Use the unit, these functions, and the \(2d\) real first sine and cosine coordinates as the exact linear span of the likelihood tuple. At most \(2^d+2d+1\) strictly positive letters suffice by small affine perturbations of a uniform tuple and its complement. No additional observable is required as the desired precision increases.

Put
\[
     \gamma=2/s,\qquad h=3-\gamma,\qquad
     b=\left(\frac{t}{a(s-1)}\right)^{1/s},\qquad
     c=\frac{as b^{s-1}}h .
\]
Let \(B\) be conditional expectation from the strict future to the unobserved present, and \(D=B^*B\) the strict past–future operator. Then
\[
            \boxed{\displaystyle
           \#\{j:\lambda_j(D)\ge e^{-u}\}
                   \sim V_Q\left(\frac{u}{2c}\right)^{d/h}.}     \tag{RM2}
\]
The equivalent also holds for the least signed rank in total variation or essential uniform density error \(e^{-u}\), and for the least number of positive components with identical independent halves and exact marginals. Lower tests need \(O(u^{(1-\gamma)/h})\) time slots per half. The same fixed sensors work for all \(t>0\); their construction uses \(Q\) but not \(t\). The coefficient uses the full ellipsoid volume, in contrast with the product example's sum of coordinate costs.

## 2. Translation of an optimal path

For \(p\in\mathbb Z^d\) minimize the sum
\[
      A(p)=\min\sum_{i=1}^N
          \left(t|p_i|^2+a|p_i-p_{i-1}|^s\right),
                     \qquad p_0=0,\ p_N=p,
\]
allowing the empty path at zero. Zero jumps can be deleted. Each nonzero jump costs a fixed positive minimum and a bound on the cost bounds all visited positions. Thus the minimum exists. Every prefix minimizes and
\[
              A(q+j)\le A(q)+t|q+j|^2+a|j|^s.                  \tag{RM3}
\]
Uniformly in direction,
\[
                       A(p)\sim c|p|^h.                         \tag{RM4}
\]
Indeed \(W(x)=c|x|^h\) is convex and
\(\min_z\{t|x|^2+a|z|^s-\nabla W(x)\cdot z\}=0\)
at \(z=b|x|^{\gamma-1}x\). Summing the convex inequalities gives \(A\ge W\). Conversely take at every sufficiently large target that real increment rounded to a bounded lattice error. The one-step cost divided by \(W(x)-W(x-z)\) tends uniformly to one by \(\gamma<1\) and \(|z|\to\infty\). The radius decreases by at least \(c_0|x|^\gamma\), so any fixed relative slack and a finite initial allowance give the reverse asymptotic.

Every optimal path has \(N=O(1+|p|^{1-\gamma})\), even if the norm is not monotone along the path. All its radii are \(O(1+|p|)\) by (RM4) and prefix optimality. The prefix through the **last** visit to the shell \(R\le |v|<2R\), \(R\ge1\), costs \(O(R^h)\), whereas each of its visits there costs at least \(tR^2\). Thus this shell contributes \(O(R^{1-\gamma})\) visits. Sum geometrically, also allowing the bounded number in the finite inner region.

For any lattice displacement \(v\), first go optimally to \(v\), then follow a translate by \(v\) of the minimizing path to \(p\). Using also \(-v\) gives
\[
 \begin{split}
       A(p+v)&\le A(p)+A(v)+
              2t\sum_i \langle p_i,v\rangle_Q+tN|v|^2,\\
       A(p+v)+A(p-v)-2A(p)&\le 2 A(v)+2tN|v|^2 .               \tag{RM5}
 \end{split}
\]
The linear term cancels exactly. Equal and nearby heat energies cause no denominator in this bound. In particular for \(|p|\) large and \(|v|\le |p|\),
\[
             A(p+v)-A(p)\le C |v|\, |p|^{2-\gamma}.             \tag{RM6}
\]

## 3. A single almost optimal translation per parity

At input \(q\), the matrix \(K M_{f_\iota}\) in coordinates weighted by \(e^{A(p)}\) has entries for its allowed jumps \(j\) given by
\[
           \exp L_q(j),\qquad
           L_q(j)=A(q+j)-t|q+j|^2-A(q)-a|j|^s\le0.
\]
Write \(r=|q|\). Outside the range \(\epsilon r^\gamma\le |j|\le C_0r^\gamma\) the total sum is \(O(e^{-c_1 r^2})\) for small \(\epsilon\) and large \(C_0\). In fact for short jumps (RM6) is absorbed by a fixed part of \(t|q+j|^2\); for larger ones up to \(r\) it is absorbed by \(a|j|^s/2\) since \(\gamma(s-1)=2-\gamma\). For \(|j|>r\) use \(h<s\) in (RM4). Lattice counts cost only polynomial factors.

For distinct jumps \(j,j'\) in the central range and the same parity put \(w=(j+j')/2,\ v=(j-j')/2\). Both are lattice vectors. Convexity with a quantitative gap gives
\[
           \frac{|j|^s+|j'|^s}{2}-|w|^s
                         \ge c_2 r^{2-2\gamma}|v|^2 .
\]
For instance rescale the pair by \(r^\gamma\). On the compact annulus the quotient by the squared distance has positive lower bound off the diagonal by strict convexity and near it by the uniformly positive Hessian. This includes the case of opposite directions. Apply the second inequality of (RM5) at \(q+w\) with displacement \(v\). Its cost is
\[
        O(A(v)+r^{1-\gamma}|v|^2)=O(r^{1-\gamma}|v|^2),
\]
since \(v\ne0\), \(|v|=O(r^\gamma)\), and \(h-2=1-\gamma\). Consequently for all large \(r\)
\[
             \tfrac12(L_q(j)+L_q(j'))\le
                  L_q(w)-c_3 r^{2-2\gamma}|v|^2 .              \tag{RM7}
\]
The midpoint need not be a measured jump of the same parity, since (RM3) holds for every lattice increment including zero. As the shortest nonzero lattice length is positive, at most one entry of each parity can exceed \(\exp(-c_4 r^{2-2\gamma})\) for a small \(c_4>0\). Thus the weighted column sum is at most
\[
                    1+C e^{-c_5 r^{2-2\gamma}} ,
\]
and when an optimal transition is present its entry is exactly one and the sum of the others is bounded by the error. This proves the analogue of [I5](middle.md) without requiring convexity of the discrete action or unique nearest points.

## 4. Removing low returns while keeping the time bound

Fix a target radius \(R\), and put
\[
                 H_R=C_6(\log(2+R))^{1/(2-2\gamma)}
\]
with \(C_6\) large enough that multiplying the column-sum bound of §3 at any \(O(1+R^{1-\gamma})\) inputs of norm above \(H_R\) costs at most \(5/4\), for the path-length constant above and large \(R\). The first characters give the exact vectors \(e^{-A(q)}e_q\) for \(|q|\le 3 H_R\) by single-unit walks with inverse heat factors. Their lengths are \(O(H_R)\) and their statistic sup norms at most \(\exp(O(1+H_R^3))\). The constants absorb the lattice norm equivalence.

For any target outside this seed range choose a minimizing path and take the first vertex after its last visit to the radius-\(H_R\) ball. Its radius is at most \(3H_R\) for large \(R\). Indeed an optimal jump from the ball has \(a|j|^s\le A(q+j)=O(1+(|j|+H_R)^h)\), impossible for \(|j|>2H_R\) at large \(R\). Start at that exact seed. Prepend the parity channel of each successive optimal increment. After each step subtract all the coefficients on \(|q|\le H_R\) by subtracting signed multiples of the exact seed tests. This manipulation is a linear combination of finite statistics on the same half, using blanks at the far end. It does not require access to hidden coordinates.

In weighted Fourier coordinates the retained column is still nonnegative. The intended path is untouched and has coefficient at least one at its current target. No active input in the next transfer has norm at most \(H_R\), so the repeated column sums bound the total weighted norm by \(5/4\). At each correction the sum of the absolute multipliers of the weighted seed tests is itself bounded by \(5/4\), since the column sum bound applies before deletion as well. The lengths are therefore \(O(H_R+R^{1-\gamma})\) and the sup norms are at most
\[
                       \exp O(1+H_R^3+R^{1-\gamma}).
\]
In fact each step multiplies the preceding cost by a fixed constant and adds at most \(5/4\) times the largest seed cost. There is no product of large seed costs.

On the entire radius-\(R\) projection the resulting weighted column matrix is within \(1/4\) of the identity in sum norm. Invert by a geometric series, then undo the weight on the individual requested target. Thus for every \(|q|\le R\) we have a finite test \(G_q\) with
\[
 P_R B G_q=e_q,\qquad
 \log\|G_q\|_\infty\le A(q)+o(R^h),\qquad
           \operatorname{length}(G_q)=O(1+R^{1-\gamma}).        \tag{RM8}
\]
All errors are uniform over the ball. Weighted infinite columns used before projection are legitimate by the absolute column bounds in §3. Complex conjugation is available through the real and imaginary first-character channels.

For the upper comparison the proof of [I7](middle.md) needs only (RM3). In the normalized absolute Fourier recursion with weight \(e^{(1-\eta)A(p)}\), the row sum is at most \(C_\eta e^{-\eta t|p|^2}\), using \(\sum_j e^{-\eta a|j|^s}<\infty\). At bounded frequencies use positivity and normalization. Therefore \(\|B^*e_p\|_\infty\le C_\eta e^{-(1-\eta)A(p)}\). Counting the action ball by (RM4) gives \(V_Q(r/c)^{d/h}(1+o(1))\) through action \(r\). Truncating the two-half density series above \((1+\epsilon)u/2\) costs \(o(e^{-u})\) by taking \(\eta\) sufficiently small. The positive quadrature and centered real frame of [PP](predict.md) work since the first-tick conditional density has a uniform positive lower bound and the Fourier tail is uniformly summable. For the reverse inequality apply (RM8) on the ball enclosing \(\{A\le(1-\epsilon)u/2\}\). The test Gram matrix dominates the identity by projection. Any signed rank approximation in variation \(e^{-u}\) perturbs each entry by at most a constant times \(e^{-\epsilon u+o(u)}\); the number of tests is polynomial. The matrix therefore retains full rank. The same Gram estimate on the operator gives (RM2) after sending \(\epsilon\downarrow0\).

The alphabet in (RM1) can equally well retain finitely many extra trigonometric polynomial contrasts. The uniform upper argument absorbs their coefficients in a fixed constant. These marks separate the torus already through the first coordinates, so its least smooth dimension is \(d\) by [HS](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/volume.md).

## 5. One entire tuple for all flat metrics, with a variational coefficient

The Fourier norm need not match the heat metric. This yields a single fixed tuple with exact asymptotics **simultaneously for all positive definite flat forms and all positive times**. More generally, let \(\Phi\) be even, positive away from zero, homogeneous of degree \(s>2\), twice continuously differentiable away from zero, and with
\[
               D^2\Phi(v)\succeq c_0 |v|_{\rm Eucl}^{s-2} I .
\]
Replace the Fourier weights in (RM1) by \(e^{-\Phi(j)}\). The same choice of finite spanning probability tuple can be fixed before choosing \(Q,t\).

Define on \(\mathbb R^d\)
\[
 \begin{split}
 \mathcal W(x)&=\inf_{T>0,\ \eta(0)=0,\ \eta(T)=x}
              \int_0^T\!\left(tQ(\eta(r))+\Phi(\dot\eta(r))\right)dr,\\
            \mathcal V&=\operatorname{vol}\{x:\mathcal W(x)\le1\}.
 \end{split}                                                       \tag{RM9}
\]
Use absolutely continuous paths with finite integral. Equivalently for \(\|v\|_\Phi=\Phi(v)^{1/s}\),
\[
  \mathcal W(x)=s(s-1)^{1/s-1}
       \inf_\eta\int (t Q(\eta))^{1-1/s}\,\|d\eta\|_\Phi .        \tag{RM10}
\]
For the latter infimum take polygonal curves. The lower bound follows by minimizing the integrand per unit of \(\Phi\)-length with respect to speed, and the reverse by taking the optimal speed \((tQ/(s-1))^{1/s}\). Its reciprocal is integrable at a straight crossing of the origin since \(2/s<1\). Polygonal approximation in \(W^{1,s}\) at fixed duration preserves the integral in (RM9), by uniform convergence of positions, convergence of velocities in \(L^s\) and the homogeneous derivative bound. Convexity and homogeneity make \(\|\cdot\|_\Phi\) a norm.

**Theorem RA.** With this alphabet the equivalent for all the counts in (RM2) is
\[
                              \mathcal V (u/2)^{d/h}.           \tag{RM11}
\]
The variational problem computes a constant of the fixed lattice experiment. It imposes no reduction of microscopic spacing.

**Proof.** The function \(\mathcal W\) is homogeneous of degree \(h=3-2/s\), by scaling space by \(R\) and duration by \(R^{1-\gamma}\). It is comparable to \(|x|^h\) by comparison with two matching norms, and locally Lipschitz by adding a straight segment in (RM10). Its unit level has zero volume by radial integration. When \(\Phi(j)=aQ(j)^{s/2}\), radial paths attain both the convex lower estimate of §2 and the right side of (RM10), giving \(\mathcal W(x)=c|x|^h\).

In the lattice definition of \(A\) replace \(a|j|^s\) by \(\Phi(j)\). Comparability with the radial cases gives \(A(p)\asymp|p|^h\) away from zero and \(N=O(1+|p|^{1-\gamma})\) for every optimal path as before. For \(|p|\asymp R\), Hölder gives
\[
       \sum_i|p_i-p_{i-1}|\le C N^{1-1/s} A(p)^{1/s}=O(R).
\]
Joining these vertices by affine segments of unit duration preserves their kinetic costs and changes the total heat cost by \(O(R^2)\), since each term changes by at most \(C R |p_i-p_{i-1}|\). Thus \(A(p)\ge\mathcal W(p)-O(R^2)\).

For the upper bound first fix \(x\ne0\) and a piecewise affine competitor on a fixed time interval for (RM9). Scale it by the above factors, round the scaled duration to an integer by uniform time change, sample at integer times and round to lattice points. This ends at a nearest lattice point to \(R x\). Dividing the heat sum by \(R^h\) gives the corresponding integral by Riemann summation, since \(R^{2+1-\gamma}=R^h\). The velocity divided by \(R^\gamma\) on each segment tends to its specified velocity, with bounded rounding error before division. The boundedly many corner steps contribute \(O(R^2)\). By \(\gamma s=2\) the scaled kinetic cost therefore also tends to its integral. Now take the infimum of the fixed competitors. The first inequality of (RM5) works for \(\Phi\) by the same path translation, hence (RM6) gives equicontinuity on rescaled compact annuli up to the \(O(1/R)\) rounding. A finite net shows
\[
                      A(p)=\mathcal W(p)+o(|p|^h)
\]
uniformly at large radius. The central midpoint estimate (RM7) uses precisely the stated Hessian condition and the same second difference bound (RM5), since \(\Phi\) is even. The entire column construction and rank estimates above now apply with the action volume from (RM9). This proves (RM11).

## 6. Two different degrees in one oblique quadratic form

The following construction has a finite set of directions for some motion, and arbitrarily long jumps with analytic cost in the complementary directions. The interaction between them changes the leading constant. Fix \(1\le k<d\), write lattice coordinates as \((z,w)\in\mathbb Z^k\times\mathbb Z^{d-k}\), and complete squares:
\[
                 Q(z,w)=Q_f(z+\Lambda w)+Q_s(w).                \tag{RM12}
\]
Here \(Q_s\) is the Schur complement, not generally the restriction of \(Q\) to the second coordinate plane. No rationality of \(\Lambda\) is assumed.

Use the fast tuple of §5 on the first \(k\) coordinates with cost \(\Phi\) of degree \(s>2\), including its unit characters. Also include a finite set of pure characters at \((u,\pm e_i)\) in the other directions, using both real parts and imaginary parts. Choose the set symmetric and large enough to include the changes
\[
 z_0(w\pm e_i)-z_0(w),\qquad
                   z_0(w)=\lfloor-\Lambda w\rceil,\quad z_0(0)=0 ,
\]
with any fixed coordinatewise nearest-integer convention. This is a finite set of changes because the rounding errors at the two ends are bounded. We can also include \((0,\pm e_i)\). Additional bounded fast displacements at these same transverse steps are harmless. One tuple can be chosen for a compact family of forms, by allowing a fixed larger finite set. All functions are still entire and each tick carries one finite letter.

Write \(\mathcal W_f\) for (RM9) with \(Q_f,\Phi\). Let
\[
   \mathcal W_s(y)=\inf_{\gamma(0)=0,\ \gamma(T)=y,\
                                  \|\dot\gamma\|_1\le1}
                          \int_0^T tQ_s(\gamma(r))\,dr
\]
over all durations, the finite-support action of [PC](predict.md) including \(t\) in the cost. It is homogeneous of degree three. Put
\[
    \nu_*=\frac{k}{h}+\frac{d-k}{3},\qquad
    \mathcal V_*=\operatorname{vol}
      \{(x,y):\mathcal W_f(x)+\mathcal W_s(y)\le1\}.
\]
**Theorem RH.** The count, total variation ranks and positive mixture counts of §1 now have sharp equivalent
\[
                          \mathcal V_* (u/2)^{\nu_*}.            \tag{RM13}
\]
The two factors need not be statistically independent. The slow directions use the minimized quadratic \(Q_s\). The fast directions use the unreduced \(Q_f\) because their terminal momentum is of a larger order.

### A lower bound on every Fourier path cost

Charge a path \(tQ\) at all new vertices, \(\Phi(v)\) at each fast step \((v,0)\), and no jump charge on the finitely many slow steps \((u,\pm e_i)\) or fast unit generators. If a unit generator also occurs among the long jumps, take the cheaper charge for this upper-count argument. Let \(\mathcal C\) be the minimum over these paths. The inequality of extending it by one more letter gives the weighted upper bound of §4 with \(\mathcal C\), since the finitely excepted jumps have bounded coefficients and all other ones pay the specified decay. We claim
\[
      \mathcal C(z,w)\ge
       \mathcal W_f(z)+\mathcal W_s(w)
                 -o\big(1+\mathcal C(z,w)\big)                   \tag{RM14}
\]
at large cost. Here and below all little-oh bounds are uniform over the indicated sublevel sets.

Write \(L\) for the total cost of a minimizing path. Every visited \(w\) has size \(O((1+L)^{1/3})\), since a unit transverse increment requires a cubic cost to reach a large transverse radius, by \(Q\ge Q_s\). Charging \(tQ_s\) at each slow step alone gives at least \(\mathcal W_s(w)-o(L)\) by [the finite lattice comparison PC](predict.md). For a direct check, remove repetitions in the projected transverse path by loop erasure, retaining the other step charges only for the fast-coordinate estimate. Interpolate transversely down to the last visit to the ball of radius \(\eta L^{1/3}\) in the sense of the final outgoing portion of the path. Beyond that visit there are \(O_\eta(L^{1/3})\) steps, and changing vertex sampling to integration costs \(O_\eta(L^{2/3})\). A connector from the origin to that visit costs \(O(\eta^3L)\). Let \(\eta\downarrow0\).

In the fast coordinate put \(T=L^{1/3+\delta}\) with \(0<\delta<1/h-1/3\). After the last vertex with \(|z|\le T\), each landing has
\[
              Q(z,w)\ge(1-o(1))Q_f(z),
\]
uniformly by (RM12). Also the number of all such steps is \(O(L/T^2)=o(L^{1/3})\). Delete the slow steps from this terminal portion, keeping the fast increments. Their removal changes each fast position by \(O(L/T^2)=o(T)\). The initial vertex at fast radius at most \(T\) can be reached by a pure fast path of cost \(O(T^h)=o(L)\). A unit step whose \(\Phi\) cost had been waived now costs at most a fixed amount, negligible over the remaining steps. The resulting pure fast path, ending at \(z'=z+O(L/T^2)\), costs at most the original fast-step charges times \(1+o(1)\) plus \(o(L)\). Here only heat at fast landings has been used. If the last vertex itself has \(|z|\le T\), the required fast estimate is trivial.

The pure fast estimate of §5 gives \(|z'|=O(L^{1/h})\) and \(\mathcal W_f(z')\le(1+o(1))\) times the terminal fast charges plus \(o(L)\). Since \(L/T^2=o(L^{1/h})\), continuity on rescaled compact sets replaces \(z'\) by \(z\) at cost \(o(L)\). The two sets of charged landings are disjoint. This proves (RM14). The reverse comparison with \(O(1+|z|^h+|w|^3)\) follows by first following rounded minimizing fast positions along unit transverse steps, then using a pure fast path at fixed \(w\), with \(O(1+|z-z_0(w)|^{1-\gamma})\) steps. Indeed the extra term \(O(|w|^2(1+|z-z_0(w)|^{1-\gamma}))\) is bounded by the claimed order by \(2/3+(1-\gamma)/h<1\). These estimates justify the lattice tail truncation uniformly.

### Producing the columns at the same cost

Use action level \(L\to\infty\) and all targets with \(\mathcal W_f(z)+\mathcal W_s(w)\le L\). The projected slow word can be chosen to reach \(w\) by \(O_\eta(1+L^{1/3})\) unit steps at cost at most \(\mathcal W_s(w)+\eta L+o_\eta(L)\), by the finite path approximation of PC or a finite net of scaled polygonal paths. Choose the included paired shifts to track \(z_0(w)\) exactly at each stage. Then \(Q_f(z_0(w)+\Lambda w)\) stays bounded, so the extra heat is \(O_\eta(1+L^{1/3})\). Pure characters give an **exact** prepared character at \((z_0(w),w)\) with this total exponent cost up to \(o_\eta(L)\) in the fixed letter norm factors.

Keep that final transverse coordinate fixed. For the remaining fast operations the normalized heat at fast label \(p=z-z_0(w)\) is
\[
      e^{-t Q_f(p+\delta_w)},\qquad
      \delta_w=z_0(w)+\Lambda w ,
\]
after multiplying each operation by \(e^{tQ_s(w)}\). The vector \(\delta_w\) is uniformly bounded. The proofs of §§2–5 apply with this bounded shift in the fast heat. To spell this out, the fast minimum \(A_\delta(p)\) with heat \(tQ_f(p+\delta)\) and \(A_\delta(0)=0\) still has \(O(1+|p|^{1-\gamma})\) steps by shell counting, using comparability to the original heat at large radius and a bounded finite inner region. The leading asymptotic remains \(\mathcal W_f(p)\), since changing heat by the bounded shift on either minimizing path costs \(O(1+|p|^{2-\gamma})\). Translating those paths still cancels the linear term in (RM5), with \(A_\delta(v)+A_\delta(-v)\) in place of \(2A(v)\). The midpoint estimate and the return removal are unchanged. Thus the right inverses (RM8) are uniform in \(\delta_w\) for the normalized columns.

Use a common fast window of radius \(O(L^{1/h})\) containing the tested targets after the shift to \(p\). When the low-return seeds or other terms have shorter fast duration, compensate by the factor \(e^{tQ_s(w)}\) per actual fast step in each term separately, prepending them to the same slow preparation. This costs in log norm at most
\[
                   O(L^{2/3+(1-\gamma)/h})=o(L).
\]
One can also see the bound directly in the additive seed-cost recursion of §4. The difference \(\mathcal W_f(z-z_0(w))-\mathcal W_f(z)\) is \(o(L)\) by \(L^{1/3}=o(L^{1/h})\). Therefore the resulting test is exact on the tested projection, with log cost at most \(\mathcal W_s(w)+\mathcal W_f(z)+\eta L+o_\eta(L)\), and preserves the chosen transverse frequency throughout the fast operations. The different slow endpoints give mutually orthogonal sectors. Use the same Gram estimate as in §4 and let \(\eta\downarrow0\). Finally scale the lattice by \(L^{1/h}\) in the first coordinates and \(L^{1/3}\) in the others. Positivity and the two homogeneities give a bounded unit set with null boundary and volume \(\mathcal V_*\). This proves (RM13).

## 7. A higher-dimensional test using only the law

There is a deterministic distinction between finite Fourier support and genuinely unbounded motion in every direction. Here is a sufficient geometric hypothesis on the infinite side.

Let the observed tuple be real entire periodic on a flat \(d\)-torus. Suppose that for **every** \(x\) and every nonzero real vector \(v\), at least one of its components \(g\) has restriction \(t\mapsto g(x+t v)\) with unbounded real frequency support, after grouping coincident frequencies. Then
\[
                 \lim_{j\to\infty}
                    \frac{-\log\lambda_j(B^*B)}{j^{3/d}}=0 .    \tag{RM15}
\]
For a finite polynomial tuple generating rank \(d\) in the dual, the liminf is strictly positive by the elementary finite propagation bound of [IH §11](infinite-hankel.md). Thus the same scalar statistic separates these classes for every flat metric. The hypothesis is a condition on the entire tuple, not an assertion about all infinite Fourier supports.

### Reaching the correct sector

In fact every real analytic tuple with Fourier support of full real rank has full gradient rank somewhere on the torus. To see this, on a patch of maximal rank choose gradient-algebra functions \(U_1,\ldots,U_r\) with independent differentials. Every algebra function, and in particular the cometric matrix \(G_{ij}=\Gamma(U_i,U_j)\), is locally a function of \(U\) by the rank condition. Shrink to a submersion chart. The horizontal subspace there is the image of \(Q(DU)^{\mathsf T}\). Some such subspace contains a vector \(v\) with \(k\cdot v\ne0\) for every nonzero integer \(k\). Otherwise Baire's theorem first within each subspace and then on the patch gives a fixed nonzero \(k\) annihilating all horizontal vectors on an open set. Analytic continuation makes \(Qk\) annihilate the gradients of all observed functions everywhere, contradicting full Fourier rank.

Fix that point \(x\) and \(v=Q(DU(x))^{\mathsf T}\eta\). For nearby \(y\) in the same local \(U\)-fiber put \(v_y=Q(DU(y))^{\mathsf T}\eta\). The observed functions along the two lines \(x+tv,y+t v_y\) agree. Indeed locally the lifted equations
\[
       \dot y=Q(DU(y))^{\mathsf T}\eta,\qquad
       \dot\eta=-\tfrac12\partial_U(\eta^{\mathsf T}G(U)\eta)
\]
give \(\dot U=G(U)\eta\), determined by the common initial data. Differentiating \((DU(y))^{\mathsf T}\eta\) gives zero by the chain rule for \(G\), so the lifted paths are straight. Analyticity extends the signal equality to all times.

If \(r<d\), almost every \(y\) on the connected small fiber has \(v_y\) rationally independent, since the countably many analytic tests are nonzero at \(x\). At each occupied Fourier index \(k\), the frequency \(k\cdot v_y\) must therefore occur in the fixed countable list of frequencies for \(x\), by averaging absolutely convergent Fourier series against each time character. The analytic function \(k\cdot v_y\) is consequently constant: a nonconstant analytic function cannot be carried by a countable set on a positive-volume patch. Hence \(v_y=v\) by full rank. Now the same time averages identify all coefficients \(e^{ik\cdot y}\widehat g(k)=e^{ik\cdot x}\widehat g(k)\). Nearby points satisfying these identities are just \(x\), by the full real rank, a contradiction. Thus \(r=d\).

By [the quotient theorem Q](quotient.md) the reached space is the sector invariant under the lifted observation-preserving isometries. Their translation subgroup contains the period lattice at finite index by full rank. To work with a genuine finite group on a torus one may pass to the common finite normal covering torus of Q. Equivalently take the primitive common period lattice, so the remaining symmetries are a finite group on this torus. The heat balls commute with these symmetries and the invariant part of a radius-\(R\) Fourier ball has dimension \(\gtrsim R^d\). Indeed generic lattice labels have free orbits under the finite linear parts, with only \(O(R^{d-1})\) exceptional labels by the fixed proper linear subspaces. Averaging a character on a free orbit gives one nonzero invariant vector per orbit. The line hypothesis implies full rank, since otherwise all marks are constant on some lines.

### Uniform annular invertibility

Fix any integer thickness \(h_0>1\), use the primitive torus, and let \(P_R\) denote the full Fourier projection in the heat norm. On the shell \(R-h_0<|k|\le R\) we claim for all sufficiently large \(R\)
\[
                 \sum_g\|P_{R-h_0}(g w)\|_2^2
                                 \ge c(h_0)\|w\|_2^2 .          \tag{RM16}
\]
Sum over the measured components. Suppose there were unit counterexamples with left side tending to zero. We can choose them supported in frequency cubes of diameter \(O(L)\), \(L\to\infty,\ L^2/R\to0\). Indeed use a smooth square partition of unity \(\chi_a(k)\) on cubes of side \(L\), of bounded overlap with derivatives \(O(1/L)\), formed by scaling fixed translates and normalizing their sum of squares. It commutes with the Fourier projections. The square sum over \(a\) of the commutator errors for multiplication by \(g\), in norm after taking the square root, is at most
\[
                  C L^{-1}\sum_m |m|\,|\widehat g(m)|\|w\|_2
\]
by summing translated coefficients and the square-sum Lipschitz bound for the partition. Comparing the localized errors with \(\sum_a\|\chi_a w\|^2=1\) proves the assertion.

Modulate each localized vector to center a supporting frequency \(k_R\) at zero, calling the result \(w_R\). Set \(v_R=Qk_R/|k_R|\), passing to a nonzero limit \(v\). By the quadratic norm expansion, all remaining indices \(l\) have \(|v_R\cdot l|\le H=h_0+2\). Moreover the part of \(g w_R\) with \(v_R\cdot l<-H\) tends to zero in \(L^2\). On a cube of sufficiently large constant times \(L\) this follows by the same expansion and the assumed failure. Outside it the absolute Fourier tail of \(g\) gives the claim. Denote these small parts by \(q_{g,R}\).

We justify a nonzero line limit even if the vectors concentrate. For each point \(x\) put
\[
        W_R(x)=\int_{\mathbb R}|w_R(x+t v_R)|^2
                                  (1+t^2)^{-1}dt
\]
and define \(E_R(x)\) analogously using the sum of squares of the \(q_{g,R}\). Their integrals in \(x\) are \(\pi\) and \(o(1)\), respectively. Also \(|w_R(x)|^2\le C_H W_R(x)\), by reproducing the band-limited line function with a Schwartz kernel whose transform is one on \([-H,H]\) and applying Cauchy–Schwarz. Thus there are \(x_R\) with \(|w_R(x_R)|^2\ge cW_R(x_R)>0\) and \(E_R(x_R)=o(W_R(x_R))\). Indeed the first event carries mass bounded below for \(W_R\,dx\) by taking \(c<1/(2\pi)\). Pass to \(x_R\to x\).

Divide the line functions by \(\sqrt{W_R(x_R)}\). Their weighted \(L^2\) norms are one, and their Fourier supports lie in \([-H,H]\). They have a subsequential distributional limit \(w\) with the same support bound, and convergence locally uniformly as entire functions by the same reproducing kernel with compactly supported smooth Fourier transform, also for derivatives. In particular \(w(0)\ne0\). The limits of the products are \(g(x+t v)w(t)\) in tempered distributions, by local convergence and the weighted \(L^2\) bounds. Their Fourier supports lie in \([-H,\infty)\): the removed terms tend to zero in weighted \(L^2\) by the choice of centers, and the remaining Fourier series have this support.

Here is the analytic contradiction. For \(f(z)=g(x+zv)\), the product \(fw\) on the upper half-plane obeys
\[
                   |f(z)w(z)|\le C(1+|z|)^C e^{(H+1)|\Im z|}.
\]
Indeed pair its Fourier distribution with \(e^{i z\xi}\) times a smooth cutoff zero below \(-H-1\) and one on \([-H,\infty)\), for \(\Im z\ge1\). The pairing equals the entire product there, since the Fourier distribution is the sum of translates of the compactly supported transform of \(w\), with coefficients decaying faster than every exponential in the lattice norm. The cutoff removes a zero distribution and this identity follows first with compact truncations and then by absolute convergence of those translated pairings. For \(0\le\Im z\le1\) use boundedness of \(g\) on a fixed strip and the compact Fourier support of \(w\). The latter also gives \(\log^+|w(z)|=O(1+|z|)\). Jensen's formula at zero bounds the circular mean of \(\log^-|w|\) by \(O(1+|z|)\) since \(w(0)\ne0\). Thus on upper semicircles the integral in angle of \(\log^+|f|\) has the same order. Reflection of the real entire \(f\) gives the full-circle bound. The subharmonic Poisson bound on a disk of twice the radius now yields \(|f(z)|\le C e^{C|z|}\).

Such a bounded-real-axis function has bounded real frequency support here by a direct test. Average \(f(t)e^{-i\xi t}\) against the centered Gaussian density of variance \(L\) and send \(L\to\infty\). Absolute Fourier convergence gives the grouped coefficient at \(\xi\). Shifting the contour to imaginary height \(-L\operatorname{sign}\xi\) bounds the average by \(C'\exp[(C+C^2/2+1/2-|\xi|)L]\), using \(|z|\le|\Re z|+L\). All sufficiently high grouped frequencies vanish. This holds for every \(g\), contradicting the hypothesis and proving (RM16).

### Completing the distinction

The adjoint of (RM16) supplies a bounded inverse onto the shell from marked inner inputs. Restrict to the invariant sector by averaging the inputs under the finite symmetry group, since all multipliers and projections commute with it. Blank inner inputs cancel the output in the inner ball. Advance from radius \(R-h_0+1\) to \(R\) using the previous prepared columns only through \(R-h_0\). This is the unit buffer in [IH24](infinite-hankel.md). Explicitly replace the inner inclusions by the already prepared columns, which on the unit interior have exponentially small tail. Correct the finite inverse by a Neumann series, multiply the target by inverse heat before this correction, and prepend a single letter or blank. The resulting image has exterior error \(O_{h_0}(e^{-t(2R-1)})\) on \(E_{R-1}\), and the new log test norm increases by at most \(tR^2+O_{h_0}(1)\). Initialize at any finitely many required windows by approximating their bases to sufficiently high accuracy using the dense reached sector and inverting the finite projections. Summing gives log norm at most \(tR^3/(3(h_0-1))+O_{h_0}(R^2)\). The invariant dimension lower bound has a constant independent of \(h_0\); hence min-max and then \(h_0\to\infty\) prove (RM15).

The line condition holds, for instance, for an independent list of nonpolynomial entire functions of the individual coordinates, since every nonzero direction varies some coordinate. A binary example is any small affine conversion of
\(\sum_i 3^i\sum_{n\ge1} e^{-n^s}\cos(nx_i)\), \(s>1\). At frequency \(n\max|v_i|\) the contributions of all axes attaining the maximum cannot cancel by the strict dominance of the largest coefficient among them. Any other contributing axis uses index strictly larger than \(n\), negligible by the displayed decay. Thus no arithmetic relation between the velocities can invalidate this test.

There is a separate complete criterion for independent products of nonconstant continuous circle sensors, even when only one factor has an infinite tail. The conditional operators tensorize. By [IF](infinite-hankel.md), on every factor the negative logs of half-law eigenvalues are \(O(j^3)\), and they are \(o(j^3)\) on any infinite-support factor. Hence the product count divided by \(u^{d/3}\) tends to infinity if at least one such factor exists: take the product of the individual counts at \(u/d\). With all supports finite, this ratio is bounded by the same one-dimensional estimates in the opposite direction. The test needs only the spectrum and the effective dimension. For these independent products the latter is available from the heat spectrum on the reached sector by the positive-gap Gram construction: each primitive circle retains its full or reflected spectrum as in IF, and their product has counting exponent \(d/2\). The criteria do not settle arbitrary entire tuples with exceptional finite-frequency lines outside the product class.

## 8. Checks on the intermediate construction

I checked [middle](middle.md) against the earlier BP, IH and PC estimates. No gap was found in the power and coefficient arguments reviewed here. The following details are pertinent.

* I3 is an inductive merge because the newly appended slope is strictly above the current order statistic. The next unused slope in the first list bounds \(d_{n+1}\), giving the stated second-difference recursion. The integral midpoint uses I4 at a jump of either parity; no forbidden observation is inserted.
* In I6 the off-target weighted norm is bounded by the total column norm minus one by positivity. The sum-norm inverse thus has a uniform per-column cost also in larger tested boxes. This justifies using the sum action rather than the maximum enclosing-box action in the product lower bound. The upper comparison I7 uses the leftover positive fraction of the jump penalty for absolute summability.
* The compact-family argument for I9–I11 needs the uniform class of projection pairs before taking a Gaussian realization. IH §9 supplies that event. Weak input vectors in the indicated compact sets meet a compact heat step before the continuity test. Full reach excludes a nontrivial reducing complement of the span from any nonzero vector, since the projection commutes with heat and the constant eigenspace is simple. The finite subcover argument only needs lower semicontinuity of the finite rank tests.
* The auxiliary frequencies of I13 and I16 have standard-coordinate cost \(e^{O(L^s)}\). The multiplication proof is uniform over those deterministic means by the translated Gaussian small-ball bound, and on fixed initial windows the weak-star perturbations disappear after the first compact heat step. In oblique metrics the old inverse is used on an inner ball, so the gap is radial and independent of energy multiplicity. The determinant penalty \(O((R/L+\log L)L^s)\) per column is \(O(R^{3-2/s})\) at \(L\asymp R^{2/s}\). This supports two-sided powers; it does not identify a sharp coefficient for that binary proof.
* In I17–I20 the change of tilt must have \(\Delta<tR'\), since the endpoint value at \(R'\) in the second maximum must beat its value at zero. The stated strict choice of \(\beta\) gives it. The opposite optimal shift on a nonzero input loses at least \(2\theta_R\) in the exponent. The initial analytic column preparation followed by one heat step is valid at any fixed tilt. Summation of the stated per-step cost gives \((t/\beta+as\beta^{s-1})/h\), hence the asserted bound \(C_*\).
* In §10 the half-step adjustment is quadratic in frequency, lower order than all the stated powers \(h>2\). The endpoint factors at the first and last inserted cuts each pay the full action tail. The intervening factors are summable even on records of length \(O(R)\) because each incurs the Gaussian penalty there. The fixed-alphabet test length has log cell count \(o(R)\), sufficient for the martingale rank test of BP §11. This check uses the previously established finite positive implementation and distinguishes the transition-emitting convention from the separately stated binary implementation.

The extensions in §§1–7 are independent deductions, with (RM16) and the mixed action in (RM14) requiring their own review.
