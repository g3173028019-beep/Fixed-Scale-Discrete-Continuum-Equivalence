# Reading dynamics from an unlabelled forecast set

One extreme of a real fractal can identify a whole experiment. For the weak torus cosine, the germ of the forecast support at its maximum determines **both** the unknown heat multiplier and the unknown observation strength whenever the support has a hole. This holds through the regime with multiple histories per point. A change of coordinate differentiable at the extreme with positive derivative leaves the reconstruction intact.

For an unknown number of equally weighted torus directions, three statistics of one stationary forecast law suffice even after interval filling. A separate result below reconstructs an ordered dynamics directly from gaps without assuming a torus.

## 1. What is being identified

Use the [binary heat experiment](../dcet-fractals-chaos/prediction.md). The newest symbol of a past \(z\in\{-,+\}^{\mathbb N}\) comes first. Write
\[
  p(z)=\Pr(+\mid z),\qquad Y=p(\{-,+\}^{\mathbb N}),\qquad
  \mu=p_*\nu ,
\]
where \(\nu\) is the stationary past law. The set \(Y\) carries neither a measure nor a specified address map. In a calibrated coordinate its points are actual probabilities. A graph retaining the past as a coordinate specifies \(p\). The image alone forgets that coordinate.

Throughout the torus results let
\[
 f_d=\sqrt{2/d}\sum_{j=1}^d\cos x_j,\qquad
 r=e^{-t},\quad s=\epsilon^2,\quad P=1/d.
\]
Here \(d\) counts active coordinates. Additional invisible factors are unrestricted. Fix any compact interval \(I\subset(0,1)\). Take \(r\in I\) and \(0<s<s_0(I)\) subject to \(2ds<1\). No parameter value is supplied to the inversions. We may enlarge \(I\) to contain \(1/2\) in its interior. The smallness bound will be uniform in \(d\).

**Theorem R1 (one endpoint).** In the single-cosine family \(d=1\), if \(Y\) is not an interval, its germ at \(b=\max Y\) determines \((s,r)\) even up to increasing changes of coordinate differentiable there with nonzero derivative. After interval filling, the entire calibrated support can be shared by a continuum of parameter pairs with distinct sign correlations.

**Theorem R2 (one law).** In that family, the calibrated numbers
\[
 b,\qquad \alpha_b=\lim_{\delta\downarrow0}
 \frac{\log\mu([b-\delta,b])}{\log\delta}
\]
determine \((s,r)\) for every support type. For the entire equal-weight family, adding \(\operatorname{Var}_{\mu}(x)\) determines \((d,s,r)\). These data distinguish four active directions from every other positive integer. They also determine the \(d+1\) minimum in the setting of the [one-bit torus theorem](../dcet-fractals-chaos/scalar-torus.md).

The parameters give the whole sign law and the forecast function including its collisions. In the overlap regime they do not turn the current scalar into a deterministic state. The [transition theorem](../dcet-fractals-chaos/transition.md) gives histories that collide now and separate after either sign.

## 2. Uniform width and endpoint estimates

Write \(K=e^{-tL}\), \(f=f_d\), \(A(v)=\langle f,v\rangle\), \(v=A(v)f+B(v)\) for centered vectors, \(D=f^2-1\), and \(T=K\) on the transverse space. Work in the subspace invariant under coordinate permutations and individual reflections. There the energy-one line is simple and \(\|T\|\le r^2\). For a prediction density \(1+\epsilon v\), the update \(v'=F_\sigma v\), \(\sigma=\pm1\), satisfies
\[
 \begin{split}
 A'&=\frac{r[A+\sigma+\sigma\epsilon\langle D,B\rangle]}
                   {1+\sigma s A},\\
 B'&=\frac{TB+\sigma\epsilon T(DA+Q(fB))}
                   {1+\sigma s A},
 \qquad p=(1+sA)/2 ,
 \end{split}                                                     \tag{R1}
\]
where \(Q\) is transverse projection. The analytic recursions extend to fixed complex neighborhoods of \(I\) and \(\epsilon=0\), using complex-linear coordinate functionals.

Although \(\|f_d\|_\infty\) grows, \(\|KM_{f_d}\|\) is uniformly bounded. On Fourier shells \(|k|_1=j\), multiplication raises or lowers the shell by one. For the raising block the absolute column sums are at most \(\sqrt{2d}\) and the row sums at most \((j+1)/\sqrt{2d}\), by counting predecessors in the smaller shell. Cauchy–Schwarz gives norm at most \(\sqrt{j+1}\). The lowering block is the adjoint of the preceding raising block. Heat on output shell \(l\) costs at most \(|r|^l\). Each of the two shell shifts thus has bounded norm on the orthogonal sum. Also \(\|D\|^2=2-3P/2\).

At zero strength the updates on a centered ball of sufficiently large fixed radius are strict inward contractions, uniformly in \(d,r\). The preceding bounds give the same conclusions for small complex strengths. Hence all past states \(v(z)\) are analytic limits with uniform exponential forgetting. They satisfy \(B=O(\epsilon)\). Write \(v_\pm=v(\pm^\infty)\) and \(M=A(v_+)\). Simultaneous translation by \(\pi\) in all coordinates reverses \(f\), so \(A(v_-)=-M\). The scalar predictions \(A(v(z))\) are even in \(\epsilon\), by changing the sign of the strength and applying that translation to the original density. They are analytic in \(s\).

For a finite word \(w\), write \(F_w\) in newest-first composition order and \(I_w\) for the hull of the \(A\)-forecasts in that cylinder. Its endpoints are \(A(F_w v_\pm)\). Indeed, changing one older sign from minus to plus gives initially \(\Delta A=2r+O(s)>0\) and \(\|\Delta B\|\le C\epsilon\Delta A\). This cone is preserved by common updates, since the derivative blocks at zero are \(r,0,0,T\) with \(\|T\|/r\le\max I<1\). Finite changes and continuity give coordinatewise monotonicity. This argument only orders coordinatewise comparable histories. Let
\[
 W_w=|I_w|,\quad R_{w,\sigma}=W_{w\sigma}/W_w,\quad
 g_w=1-R_{w,+}-R_{w,-}.
\]
Thus \(g_w W_w\) is the signed distance between inner endpoints. Widths on the probability line have the common extra factor \(s/2\).

We use the following estimates, including analytic uniformity in the length of \(w\):
\[
 R_{w,\sigma}=r+O(s),\qquad g_w=1-2r+O(s),\qquad
 \partial_r g_w=-2+O(s).
                                                               \tag{R2}
\]
Also \(R_{+^N,+}\to q,\ R_{+^N,-}\to q_-\) exponentially, with analytic limits. Put \(\gamma=1-q-q_-\).

For endpoints \(v,w'\) of a secant, transform a vector \((1,u)\) by the derivative of \(F_\sigma\) averaged on their joining segment, writing the result as \(J(1,u')\). For bounded slopes the maps are analytic, \(J=r+O(\epsilon)\) stays away from zero and \(u\mapsto u'\) contracts with a common factor \(\theta<1\). At zero the slope map is \(T/r\). Starting with \(v_\pm\) or \(F_\sigma v_\pm\) gives slopes \(O(\epsilon)\) throughout. For two such pairs updated through a common word, the state discrepancy after \(j\) steps is \(O(\kappa^j)\) and the slope discrepancy is \(O((j+1)\max(\kappa,\theta)^j)\), for some \(\kappa<1\). Thus differences of their \(\log J\)'s are absolutely summable with uniform geometric tails. The logarithm of \(R_{w,\sigma}\) consists of the initial log width ratio and that sum through the reversed word. This proves uniform bounded analyticity and convergence along \(+^N\). At zero the ratios equal \(r\). Evenness and Cauchy estimates give (R2). The limit \(q\) also equals the first-coordinate derivative at \(v_+\) in the invariant slope there, by taking the secant of \(F_+\) on \(v_+,F_+^N v_-\).

Since \(q\in(0,1)\), we have \(W_{+^N}\asymp q^N\). A history with exactly \(N\) initial plus signs falls short of the maximum by a distance comparable to \(q^N\), from \(1-R_{+^N,-}=1-r+O(s)\). On the probability line the constants can depend on \(s>0\). The stationary probability of \(+^N\) is comparable to \(b^N\), because its successive conditional probabilities from the empty past converge exponentially to \(b=(1+sM)/2\). Consequently the mass within radius \(\delta\) of \(b\) lies between prefix masses with depths \(\log\delta/\log q+O(1)\). In particular
\[
                    \alpha_b=\log b/\log q.                     \tag{R3}
\]
This establishes the endpoint formula irrespective of interior overlap.

## 3. Extracting two numbers from unmarked holes

Take \(d=1\). Uniformly for every finite \(w\), \(g_w\) has one root \(r_w\) near \(1/2\), by (R2). The [cosine root calculation, (T7)–(T9)](../dcet-fractals-chaos/transition.md) places all these roots in the window \(r=1/2+s/2+\rho s^2\) and proves
\[
                r_w<r_U,\qquad r_{+^N}\longrightarrow r_U,
       \qquad r_U=1/2+s/2+\rho_U s^2 .
\]
When \(r\ge r_U\), all child hulls cover their parents and shrink, so \(Y\) is an interval. Suppose henceforth \(r<r_U\). From the uniform derivative in (R2),
\[
    (g_w)_+\le (2+O(s))(r_U-r),\qquad
    \gamma=(2+O(s))(r_U-r)>0 .                                  \tag{R4}
\]
The multiplicative error is essential arbitrarily close to interval filling.

For each bounded complementary interval \(J\) of \(Y\) score it by
\[
             \mathcal R(J)=|J|/(b-\operatorname{mid}J).
\]
Each hole is a positive geometric gap of some \(I_w\), expressed on the probability line. Indeed, follow the midpoint down any available child hull until neither contains it. This terminates by shrinking. The gap then contains the midpoint and has both endpoints in the support. Conversely, a positive geometric gap may be covered from outside.

For all sufficiently large \(N\), the gap \(J_N\) at \(+^N\) is a genuine hole. At a shorter prefix \(+^k\), every point in its minus child is at distance at least \((1-r-O(s))W_{+^k}\) from the maximum in the \(A\)-coordinate. The far end of the proposed gap is at distance at most
\[
 (1-r+O(s)) W_{+^N}\le (1-r+O(s))(r+O(s)) W_{+^k}.
\]
This is strictly smaller. Its score converges to
\[
              L=\frac{\gamma}{q+\gamma/2}=(2+O(s))\gamma.
\]
Any other representing word \(+^k-v\) has width at most \((r+O(s))W_{+^k}\) and lies at distance at least \((1-r-O(s))W_{+^k}\) from the maximum. As \(r<r_U=1/2+O(s)\), (R4) shows that its score is at most \((1+O(s))\gamma\).

It follows that \(L\) is exactly the limsup of the scores as the holes approach \(b\). Those scoring above \(3L/4\) are, near \(b\), precisely the consecutive \(J_N\). The distances of their right endpoints from \(b\) equal \(sW_{+^{N+1}}/2\), so the successive distance ratio tends to \(q\). This recovers
\[
                    \gamma=qL/(1-L/2).                          \tag{R5}
\]
Under an increasing coordinate change differentiable at \(b\) with positive derivative, distances to \(b\) are multiplied by that derivative times \(1+o(1)\). Scores change by \(o(1)\) in **absolute** error, uniformly for holes near \(b\), by applying this estimate at both endpoints. The strict score separation persists at the fixed parameters. Hence \(q,\gamma\) depend only on the indicated germ.

## 4. What those numbers measure

Put \(R=r/(1-r)\) and
\[
 E=\langle D,T(I-T)^{-1}D\rangle,\qquad
 H=\gamma+2q-1=q-q_-,\qquad
 K_0(r)=\frac{r^4}{1-r^3}-\frac{4r^2}{1-r}<0 .
\]
For all \(d\) the following expansions hold.
\[
\begin{split}
 M&=R+sR^2(E-1-R)+O(s^2),\\
 q&=r+s[-r+P K_0(r)/2]+O(s^2),\\
 H&=s P K_0(r)+O(s^2),\\
 E&=2(1-P)\frac{r^2}{1-r^2}+\frac P2\frac{r^4}{1-r^4}.
\end{split}                                                     \tag{R6}
\]
Indeed \(D\) has squared masses \(2(1-P)\) at energy two and \(P/2\) at energy four, by expanding \(f_d^2\). On writing \(B=\epsilon C\), the constant plus state has \(C_+=R(I-T)^{-1}TD+O(\epsilon)\). Substituting into (R1) and using evenness gives \(M\). The invariant slope at the plus fixed point has first term \(\epsilon(T/r)(I-T/r)^{-1}D\), by the block derivative in (R1). The resulting first-coordinate factor is
\[
 q=r+sr[-1-2R+\langle D,(T/r)(I-T/r)^{-1}D\rangle]+O(s^2).
\]
The two masses give the stated coefficient.

For the asymmetry \(H\), use the four inputs \(v_+,v_-,x=F_+v_-,y=F_-v_+\) with weights \(1,1,-1,-1\), writing \([\,\cdot\,]\) for their signed sum. After \(N\) plus steps their signed scalar sum divided by \(W_{+^N}\) equals \(R_{+^N,+}-R_{+^N,-}\). Initially \([A]=0\) identically by reflection. At \(s=0\) the initial \(A\)'s are \(R,-R,X,-X\), \(X=R(1-2r)\). At these inputs \([C]=4RTD\), since \(C_x=T(C_+-RD)\) at leading order and the reflected inputs have equal leading \(C\). At zero strength the recursions are \(A'=r(A+1)\) and \(C'=T(C+DA)\). Thus at step \(j\)
\[
 [A_j]=0,\qquad [A_j^2]=2r^{2j}(R^2-X^2),\qquad
 [C_j]=4RT^{j+1}D .
\]
Differentiate \(A'=r(A+1)+sr(\langle D,C\rangle-A^2-A)+O(s^2)\) in \(s\) at zero, using evenness of \(\langle D,C\rangle\) on these inputs. Divide the signed sum by its zero-strength width \(2Rr^N\). Its derivative tends to
\[
  2\langle D,T(I-T/r)^{-1}D\rangle
       -\frac{R^2-X^2}{R(1-r)}=P K_0(r).
\]
The uniform analyticity in §2 justifies taking the derivative of the limit. This proves (R6).

For \(P=1\), equality of \(q\) for two parameter pairs implies \(|\Delta r|\le C|\Delta s|\), since \(\partial_r q=1+O(s)\). Equality of \(H\) implies \(|\Delta s|\le C s_0|\Delta r|\), as \(K_0\) stays strictly negative on \(I\). This proves injectivity in R1. For R2 use \(B_*=2b-1=sM\) in place of \(H\), since \(R>0\) on \(I\), and use (R3) to find \(q\).

For the converse in R1 take a closed, nontrivial interval of \(r\)'s above \(1/2\). Then \(Y=[1-b,b]\) at uniformly weak strength. For every small common \(B_*>0\), the equation \(sM=B_*\) has a unique small positive solution for each \(r\) in this interval. These experiments have identical sets and different laws, since their sign correlations at lag \(j\ge1\) are \(sr^j\).

## 5. Recovering an unknown number of directions

The extra observable is
\[
  V=\frac{4\operatorname{Var}_\mu(x)}{B_*^2}
    =\frac{N}{M^2},\qquad N=\int A(v(z))^2\,d\nu(z).
\]
We show
\[
             N=\frac{r^2}{1-r^2}+sN_1(r)+O(s^2)                 \tag{R7}
\]
with \(N_1\) independent of \(d\). For a length-\(l\) past write \(L_0\) for its word probability divided by \(2^{-l}\), and \(L_1=L_0 A\) using the finite predictor. Expansion of the binary experiment gives
\[
 \begin{split}
 L_0&=1+s\sum_{i<j} r^{j-i}\sigma_i\sigma_j+O_l(s^2),\\
 L_1&=\sum_{j=1}^l r^j\sigma_j
       +s\sum_{i<j<k}m_{0ijk}\sigma_i\sigma_j\sigma_k+O_l(s^2),
 \end{split}
\]
where \(m_{0ijk}\) is the four-letter moment with the indicated ages. In the fair-sign average of \(L_1^2/L_0\), the linear term times a triple of distinct signs averages to zero. This removes all dependence on \(d\) at order one.

These finite averages converge analytically to \(N\), uniformly in \(d\). In fact the sum of absolute word probabilities is bounded by \((1+C|s|)^l\) using the finite conditional probabilities in (R1). By stationarity and forgetting, increasing \(l\) by one changes the average by at most \(C(1+C|s|)^{l+1}\kappa^l\). Shrink the complex disk to sum this bound. This proves (R7).

**Why arbitrarily large integers can be distinguished.** A uniform \(O(s^2)\) error alone could hide the difference between \(1/d\) and \(1/(d+1)\). The remainders in (R6)–(R7), divided by \(s^2\), are uniformly Lipschitz on \(P\in\{1,1/2,\ldots\}\), with bounded \(s,r\) derivatives. We give the details.

Every order-\(k\) coefficient in \(M,q,H,N\) is a polynomial in \(P\) of degree at most \(k\). In a moment of \(2j\) letters group positions assigned to the same coordinate. Each group has even size by translation symmetry. A partition into \(a\) nonempty groups contributes a constant times
\[
                 d(d-1)\cdots(d-a+1)/d^j ,
\]
of degree at most \(j-1\) in \(P\). This gives the degree bound for \(L_0,L_1\), their products and quotients with nonzero dimension-independent constant denominator, hence for finite predictors and the finite average above. It also gives the bound for widths and their ratios by truncating the two constant tails, since zero-strength widths are positive and independent of \(d\). First let the tail truncation grow at fixed prefix, then use the analytic limits of §2. Degree bounds pass to pointwise coefficient limits by interpolation at \(k+1\) distinct reciprocals.

If a polynomial \(U\) of degree \(k\ge1\) is bounded by \(A_0\) at all reciprocals, its Lipschitz constant on that set is \(O(k^6 A_0)\). Indeed let \(h=1/(16k^3)\), \(C_0=\sup_{[0,h]}|U|\). The cosine polynomial \(U(h(1+\cos\theta)/2)\) has coefficients of magnitude at most \(2C_0\). By \(|\sin(j\theta)|\le j|\sin\theta|\), we have \(\sup_{[0,h]}|U'|\le4k^3C_0/h\). The reciprocals in this interval have mesh at most \(h^2\) including the limit zero. Thus \(C_0\le A_0+C_0/4\). Any two distinct reciprocals with one above \(h\) differ by at least \(h^2/2\). This proves the claim. Cauchy estimates give \(A_0\le C^{k+1}\) uniformly for our coefficients, so summing on a smaller disk proves the required remainder control.

**Elimination.** Set \(V_0(r)=(1-r)/(1+r)\). From (R6)–(R7),
\[
  V-V_0(q)=s[U_0(r)+P U_1(r)]+O(s^2),\qquad
  U_1(r)=\frac{r^4/(1-r^3)-r^5(1+r)/(1-r^4)-4r^2}{(1+r)^2}.       \tag{R8}
\]
Indeed, the coefficient of \(sP\) in \(V\) is
\(-2V_0R[r^4/(2(1-r^4))-2r^2/(1-r^2)]\). Subtract \(V_0'(r)K_0(r)/2\) to get \(U_1\). The difference of the first two terms in the numerator of \(U_1\) is at most \(r^4\), since \(r(1+r)/(1-r^4)\ge r^3/(1-r^3)\). Thus \(U_1\) stays strictly negative on \(I\).

For two experiments sharing \(B_*,q\), both strengths satisfy \(s\asymp B_*\). The preceding estimates yield
\[
 |\Delta s|\le C(B_*|\Delta r|+B_*^2|\Delta P|),\qquad
 |\Delta r|\le C(|\Delta s|+B_*|\Delta P|).
\]
Hence \(|\Delta s|\le C B_*^2|\Delta P|\) and \(|\Delta r|\le C B_*|\Delta P|\). Taking the difference in (R8) leaves
\[
        \Delta V=s_1 U_1(r_1)\Delta P+O(B_*^2|\Delta P|).
\]
It follows that \(|\Delta V|\asymp B_*|\Delta P|\) at common \(B_*,q\). Equality gives \(P_1=P_2\) and then equality of both other parameters. This proves R2. The same estimate quantifies how discrimination degrades at high dimension.

The quantifiers here concern laws known to come from the indicated experiments. The three scalar statistics are not a sufficient test of equality against unrestricted hidden models.

## 6. Recovering the entire address tree

Here we allow any continuous strictly increasing function \(p\) from lexicographically ordered binary pasts onto a compact subset of \((0,1)\). Write \(I_w\) for the hull of \(p([w])\), and \(W_w,R_{w,\sigma},g_w\) as in §2. Every gap is the split of a unique parent, since the two children are disjoint and cylinders shrink.

**Theorem R3 (unmarked tree).** There is an absolute \(\delta_0>0\) for which the calibrated set alone determines \(p\), the two updates and deletion, and the unique compatible stationary law within the union of the following classes. Put \(g=\sup_w g_w\).

1. Every child width ratio is less than \(1/3\).
2. Every ratio is at most \(0.55\), sibling ratios differ by at most \(\delta_0\), and \(g_w\ge0.8g\) at every vertex.
3. Every ratio is within \(\delta_0/4\) of \(1/2\), and \(g_w\ge g/2\) whenever \(w\) ends in two equal signs.

In the third case the infimum of the relative gaps can vanish. The assertion about the tree alone is invariant under increasing affine changes of the coordinate.

In class 1 a parent's gap exceeds a third of its width and every descendant gap is smaller. In class 2 every descendant gap has size at most \(0.55g\) times the parent width. Thus in either class splitting repeatedly at the largest gap recovers the entire tree. If the largest gap of the whole set exceeds \(\delta_0 W_\varnothing/2\), class 3 is impossible. Otherwise class 1 is impossible, and in class 2 the root gap bounds \(g\le\delta_0/1.6\). The sibling difference then implies \(|R_{w,\sigma}-1/2|<\delta_0\). It remains to give the algorithm under this last width condition and the two-equal-sign condition of class 3.

**Following gaps toward an invisible cut.** Given \(I_w\), normalize it to \([0,1]\). To find \(E=\sup I_{w-}\), use the centers \(c_j\) of the gaps at \(w-+^j\), \(j\ge2\). These parent hulls have widths \(l_j\), a common right endpoint \(E\), and
\[
  E-c_j=(1/2+O(\delta_0))l_j,\qquad l_{j+1}/l_j=1/2+O(\delta_0).
\]
For \(j=2,3\), predict the center by \(1/2-2^{-j-2}\) and width by \(2^{-j-1}\). Thereafter predict them by
\[
  \widehat c_j=(3c_{j-1}-c_{j-2})/2,\qquad
  \widehat l_j=c_{j-1}-c_{j-2}.
\]
The displayed relations show \(|\widehat c_j-c_j|=O(\delta_0)l_j\) and \(\widehat l_j/l_j=1+O(\delta_0)\) uniformly, since each estimate uses only a bounded number of width ratios. Take \(\delta_0\) so small that both relative errors are below \(1/50\) and all ratios lie between \(0.49\) and \(0.51\).

Choose the largest gap whose center lies within \(\widehat l_j/10\) of \(\widehat c_j\). The target qualifies, and the entire search window lies within \(0.15l_j\) of its center, inside its parent. A direct child gap center is at least \(0.49^2l_j\) away, by the width of the intervening grandchild. Any deeper gap has length at most \(0.51^2 g l_j<g l_j/2\), smaller than the target. This recovers \(c_j\) exactly by induction. Its limit is \(E\). Reflect to recover \(\inf I_{w+}\) from \(w+-^j\). Recursion constructs every hull, whose nested intersections give \(p\).

**From the tree to probabilities.** The updates are \(p(z)\mapsto p(\sigma z)\) for a prepended sign \(\sigma\), and deletion is their inverse on the two disjoint pieces. With the probabilities \(p(z),1-p(z)\) the past chain has a stationary law by compactness, taking a weak limit of Cesàro averages for its continuous transition operator. It is unique. Couple two such chains using common independent uniforms. After \(j\) agreements the chance of disagreement is at most \(C(0.55)^j\). At all times the chance of agreement is bounded below by a positive constant because \(Y\) stays away from zero and one. The product of these agreement bounds, using the better one at each depth, is positive. After each failure restart the argument. Almost surely there are finitely many failures and the two chains agree on arbitrarily long recent blocks. This proves uniqueness on cylinders. The same proof works with any exponential variation bound.

**Applications.**

* For any fixed isolated eigenletter step \(0<r\le1/2\) in the [scalar forecast theorem](../dcet-fractals-chaos/prediction.md), class 2 holds at weak positive strength. The secant estimate of §2 gives \(R_{w,\sigma}=r+O(\epsilon)\) with no symmetry needed. For gap versus width compare the initial inner-endpoint secant and outer-endpoint secant through the same word. At \(r=1/2\) both have bounded slopes by the borderline proof there, even though the initial inner gap is small. Their log first-coordinate factors differ in total by \(O(\epsilon)\), because \(\log J=\log r\) at zero, its state and slope derivatives are \(O(\epsilon)\), and discrepancies are summable. Thus \(g_w/g_\varnothing=1+O(\epsilon)\).
* In the [cosine transition window](../dcet-fractals-chaos/transition.md) through \(\rho=\rho_L\), class 3 holds. The width bound follows from (R2). For two equal final signs the reversed sum in (T2) is at least \(2/8-256/1785\), since its first term is \(1/8\) and the absolute sum is at most \(256/1785\). With \(\rho\le\rho_L\), (T1)–(T2) therefore give \(g_w\ge g/2\) on those suffixes, even at the endpoint where the infimum over all vertices is zero.

**Corollary R4 (a generic manifold from a set).** In the [weighted experiment I5](inverse.md), increase the finite stride \(N\) if needed and then use sufficiently weak final readout. Given only the unlabelled calibrated forecast support, the public baseline \(\beta\) and the stride, one recovers both strengths, the untilted word law, and the minimal Riemannian quotient with the time convention of I1. The competing protocols here satisfy the same small-width condition of class 1.

Indeed use I4 with positive semidefinite \(S\), \(T=S^N\), \(r=\lambda^N<1/4\) and centered sensor \(u\) as there. At zero final strength the **scaled** scalar width at depth \(k\) is
\[
 (c_+(0)-c_-(0))\sum_{j\ge1}\langle u,T^{k+j}u\rangle .
\]
Consecutive ratios are at most \(r\) by positivity and the centered spectral bound. For this fixed \(N\) they change by \(O_N(\delta)\) uniformly in the prefix at strength \(\delta\). To see this use the log secant comparison of §2 along the simple mode \(e\), with the two starting pairs given by the constant states and their common one-symbol images. In the small fixed cone of I4 their initial first components stay separated and the slope contraction is strict. The complex perturbation preserves these margins. The additional factor for projecting a final secant onto \(u\) is \(\langle u,e+w\rangle\) at slope \(w\), bounded above and away from zero by the same cone choice. The ratios are thus uniformly bounded analytic functions near zero, giving the perturbation bound. I4 supplies strict order. Class 1 gives the word law, and I5 undoes the weighting. This reconstruction uses neither marked periodic points nor a measure on \(Y\).

## 7. What the set can forget

A known strictly increasing forecast **law** allows another inversion with no width tests. Here strict increase means the coding \(p\) is strictly increasing in binary lexicographic order. Let \(Q_\mu\) be the generalized quantile of \(\mu\). The lower and upper updates at \(x\) are, \(\mu\)-almost everywhere,
\[
 Q_\mu\!\left(\int_{(-\infty,x]}(1-y)\,d\mu(y)\right),\qquad
 Q_\mu\!\left(\int(1-y)\,d\mu(y)+\int_{(-\infty,x]}y\,d\mu(y)\right).
\]
Indeed stationarity pushes \((1-y)\mu\) and \(y\mu\) increasingly onto successive pieces of \(\mu\). The law has full support and no atoms by positivity and uniform bounds away from deterministic emissions. The quantile ambiguity at gap ends affects a null set. Continuity determines the updates everywhere, giving the coding by nested images.

By contrast, strict order and exponentially shrinking cylinders alone do not let the **set** recover even the entropy rate. Let \(C\) be the usual increasing ternary Cantor coding of bits \(0,1\) by digits \(0,2\). Let \(h_0\) replace the respective prefixes \(0,10,11\) by \(00,01,1\), keeping the tails. This is an increasing homeomorphism with \(h_0z<z\) away from the two endpoints. Set \(h(0z)=0h_0(z)\) and \(h(1z)=1\overline{h_0(\bar z)}\) with bitwise complement. Both
\[
  p_1=1/2+a(2C-1),\qquad p_2=p_1\circ h,\qquad 0<a<1/2
\]
are calibrated, strictly increasing and have the same Cantor range. Prefix lengths change by bounded amounts under the substitutions, so both codings have exponential variation. They generate unique stationary laws by the coupling proof. Both have fair marginals by reflection. As \(a\downarrow0\) their past laws converge on cylinders to fair signs by uniform convergence of the probabilities. Their entropy deficits divided by \(2a^2\) tend respectively to the fair averages of \((2C-1)^2\) and \((2C\circ h-1)^2\), by the Taylor expansion of binary entropy and continuity. The latter is strictly larger, since \(h\) moves each half outward almost everywhere. For every sufficiently small fixed \(a>0\) the same set thus supports different entropy rates. This counterexample concerns general calibrated processes. The interval family in §4 gives ambiguity inside the heat class itself.
