# Periodic containment without a Lipschitz competitor

Let \(T\) be a transitive Anosov diffeomorphism of a positive-dimensional closed connected Riemannian manifold \(M\), as in [A](anosov.md). Write \(d=\dim M\ge2\), fix \(L>1\) bounding the Lipschitz constants of \(T^{\pm1}\), and write \(\theta=e^{-\chi}<1\) for a common contraction parameter in (A1). Put \(h=h_{\rm top}(T)\). Let \(S:M\to M\) be continuous and suppose it sends each periodic orbit of \(T\) into itself. No commutation is assumed. Write \(\omega\) for its uniform modulus of continuity.

**Theorem HY.** There are constants \(C,N_0\) independent of \(S\) such that
\[
 \delta_N(x):=\min_{|i|\le N}d(Sx,T^ix)
       \le C\,\omega(Ce^{-\chi N}\delta_N(x))
       \quad(N\ge N_0,\ x\in M).                                \tag{HY1}
\]
In particular every continuous competitor takes each point into its two-sided orbit closure. If \(S\) is Hölder of exponent \(0<\alpha<1\), then
\[
 \sup_x\delta_N(x)\le C_S e^{-\beta N},
           \qquad \beta=\frac{\alpha\chi}{1-\alpha}.
\]
For \(\beta>\log L+2h/(d-1)\), one has \(S=T^k\) for a single integer \(k\). Lipschitz competitors satisfy this conclusion as well.

Under the same Hölder bound, equality of the single-state functionals \(\mathcal R_S=\mathcal R_T\) thus implies \(S=T^{\pm1}\). Indeed the constant test at leading order is finite, forcing finite entropy and meeting cost of \(S\) by [P](pressure.md), even when its regularity alone would not. The order-minimal measure argument and periodic approximation in §3 of A then give periodic containment. Positivity and equality of entropies force \(|k|=1\).

The proof uses the stable manifold estimates, shadowing and expansivity recorded with sources in [A](anosov.md). On sufficiently small stable and unstable plaques intrinsic distances are uniformly comparable with ambient distances. The corresponding global leaves have their intrinsic lengths contracted by \(C_0\theta^j\) in their contracting time direction, by integration of the Anosov derivative bounds along paths. Constants below may depend on this fixed data.

## 1. From periodic containment to every orbit closure

Fix \(x\) and suppose \(v=Sx\) lies outside the closed two-sided orbit \(K=\overline{\{T^i x:i\in\mathbb Z\}}\). Choose a periodic orbit \(P\) disjoint from \(v\), and limits \(a,b\) of arbitrarily late forward and backward iterates of \(x\), respectively.

There is a point \(z\) with \(d(T^{-j}z,T^{-j}a)\to0\) and \(d(T^jz,P)\to0\), whose orbit misses \(v\). To see this, the union of the orbits satisfying these asymptotics without the avoidance requirement is dense. Trace a pseudo-orbit following \(a\) in the past through time zero, passing through any prescribed small open ball by two transitivity bridges and following \(P\) thereafter, just as in §1 of A. The tracing tolerance is smaller than the ball margin and the local plaque scale, so (A1) gives the required tails. If one such orbit contains \(v\), its closure lies in \(K\cup P\) together with that countable orbit. This closed set misses a nonempty open set since \(K\) misses a neighborhood of \(v\). Use density to find another orbit. The same argument in reverse supplies \(w\) asymptotic to \(P\) in the past and to \(b\) with matched phase in the future, avoiding \(v\). Both orbit closures miss \(v\), since their limit sets lie in \(K\cup P\).

Close longer and longer central pieces of the orbit of \(x\) along \(z,P,w\). Explicitly, for each large \(j\) take \(n,m>2j\) with \(T^{n-j}x\) within \(1/j\) of \(T^{-j}a\) and \(T^{-m+j}x\) within \(1/j\) of \(T^jb\). This is possible by the limit-point choices and continuity for fixed \(j\). Replace the orbit at \(n-j\) by \(T^{-j}z\), then go to \(T^jz\), bridge by the appropriate finite phases of \(P\), continue from \(T^{-j}w\) through \(T^{j-1}w\), then resume at \(T^{-m+j}x\). All jump errors tend to zero. Periodic tracers approach \(x\) at index zero while their entire orbits stay a fixed distance from \(v\). This contradicts continuity of \(S\) and periodic containment. This step only requires transitivity, expansivity, shadowing with asymptotic tails, and enough room to avoid a single orbit.

## 2. Avoiding a target at the scale of a plaque

For some \(c,r_0>0\), every intrinsic closed unstable ball of radius \(0<r\le r_0\) contains a point whose entire future stays at ambient distance at least \(cr\) from a prescribed target \(v\). The time-reversed statement holds on stable leaves.

Choose a large block length \(m\) so that \(C_0\theta^m<1/(20(m+1))=:b\). For small enough \(r_0\), inside the initial ball there are \(m+1\) closed subballs of radius \(br\) with pairwise distances greater than \(br\), by placing them along a local arc in uniform plaque coordinates. Shrink \(r_0\) so that all images through time \(m\) of any one initial ball lie on local plaques, using the fixed finite iterate bounds. For each \(0\le i<m\), points of the ball entering the ambient target ball of radius \(cr\) at time \(i\) have intrinsic diameter at most \(C_1 cr\). Indeed the image distances compare on the local plaque and the inverse contracts intrinsically up to a fixed factor. Choose \(c\) so small this diameter is below \(br\). Each forbidden set meets at most one candidate, leaving a whole subball safe through the block. Its image at time \(m\) contains the intrinsic ball of radius \(r\) about the image center by inverse contraction. Iterate the selection there. Nested compact preimages give the infinite safe future.

For \(\delta=\delta_N(x)>0\) take \(r=\eta\delta\), with \(\eta\) small enough that \(r\le r_0\) and \(C_0r\le\delta/4\) always. At \(T^N x\) choose a safe unstable point for target \(v=Sx\) and pull it back by \(N\) to obtain \(x^+\). At \(T^{-N}x\) choose a safe stable point and push forward to obtain \(x^-\). Both points are within \(C_0\theta^N r\) of \(x\). At every time \(0\le j\le N\) the first orbit is within \(C_0r\) of the original, and symmetrically in negative time for the second.

Splice the past of \(x^-\) and the future of \(x^+\) by intersecting their local unstable and stable plaques respectively. The intersection \(x'\) is within \(C_2\theta^N r\) of both, by uniform transversality. In local coordinates the two plaques are graphs of uniformly small slopes over complementary subspaces, giving this linear bound without a transverse Lipschitz foliation assumption. In the corresponding half times their orbits stay within \(C_3\theta^N r\). Thus for all sufficiently large \(N\), the orbit closure of \(x'\) stays at distance at least \(cr/2\) from \(v\), decreasing \(c\) if needed. By Section 1 this applies to \(Sx'\). Comparing \(Sx'\) with \(Sx\) gives (HY1) and hence the stated Hölder estimate.

## 3. Exponentially good selection of a time

Suppose \(\delta_N\le C_S e^{-\beta N}\) uniformly. Consider the closed sets
\[
 U_{N,i}=\{x:d(Sx,T^ix)\le C_S e^{-\beta N}\},
                     \qquad |i|\le N+1.
\]
They cover \(M\). Their pairwise overlaps for distinct indices are contained in the union of balls of radius \(C_4 e^{-(\beta-\log L)N}\) centered on points of period at most \(2N+2\). Indeed at an overlap \(T^ix\) returns within \(2C_S e^{-\beta N}\) after \(j-i\) steps for \(i<j\). A periodic point of that period lies within a constant times this error. To recall the linear estimate, a periodic pseudo-orbit with one such jump is traced within a fixed small tolerance by ordinary shadowing. On a jump-free stretch of length \(n\), maximal tracing error at the ends controls the interior by stable and unstable contraction from the two ends, using the same local product as above. For a one-jump cycle this yields the linear estimate by the argument below. Pulling back by \(T^{-i}\) then costs at most \(L^{N+1}\).

Here are details avoiding a quantitative shadowing hypothesis. Let \(p\) trace the repeated segment \(y,\ldots,T^{n-1}y\), with \(T^np=p\) and \(d(T^ny,y)=e\). For a fixed large \(l\), both endpoint displacements \(d(T^{\pm l}p,T^{\pm l}y)\) are bounded by \(d(p,y)\) times a constant only after accounting for their possible growth. Instead use the global maximum \(D\) of the tracing errors over the cyclic list. At each index \(i\) compare the corresponding tracer and reference points over \([-l,l]\). The true orbit of the reference point differs from the repeated list by at most \(C_l e\) there, by finite iteration in both directions, even if the period is shorter than \(l\). Thus the two actual orbits are within \(D+C_l e\) throughout the window. A local product at time zero splits the separation into a stable and unstable part. The unstable separation at the right end is at most \(C_5(D+C_l e)\) by the triangle inequality and stable contraction, and it stays within the local scale throughout the positive half. Pulling back by \(l\) gives an unstable separation of at most \(C_6\theta^l(D+C_l e)\). The stable estimate follows from the left end. Take \(l\) large enough to absorb the coefficient of \(D\), then the tracing tolerance and \(e\) sufficiently small. Maximization gives \(D=O(e)\) as claimed.

The number of centers is at most \(C_\epsilon e^{(2h+\epsilon)N}\) for each \(\epsilon>0\), since points fixed by \(T^m\) are separated in the length-\(m\) Bowen distance at a fixed expansivity scale. Under the strict exponent condition the sum over all these balls and all large \(N\) of their radii to power \(d-1\) converges.

Work in a relatively compact coordinate box. For almost every line parallel to any one coordinate axis, its segment in the box misses all the balls at all sufficiently large stages. Indeed the measure of transverse parameters meeting a ball is at most a constant times its radius to power \(d-1\), and the tails of the convergent sum vanish. On such a segment the finite closed cover by \(U_{N,i}\) is disjoint, hence has a single active index by connectedness. The active index persists at the next stage since the next approximation of order \(N+1\) lies inside the previous enlarged list with its weaker error threshold. Letting \(N\) grow shows \(S=T^i\) on the entire segment.

Almost every pair of box points is joined by an axis-parallel polygon consisting of such segments, with all vertices nonperiodic, by Fubini and countability of periodic points. The indices agree at their common vertices. Fixing a nonperiodic first endpoint good for almost every second endpoint proves a common index almost everywhere on the box and hence everywhere by continuity. Overlapping boxes have a nonperiodic point in common. Connectedness finishes the proof.

## 4. A stronger threshold by measuring near returns

The counting of centers in Section 3 loses the shape of a near-return neighborhood. Define
\[
 \lambda=\lim_{n\to\infty}n^{-1}\log\max_{|i|\le n}\operatorname{Lip}(T^i),
 \qquad
 J=\lim_{n\to\infty}n^{-1}\log\max_{|i|\le n}\|\,|\det DT^i|\,\|_\infty .
\]
The limits exist by subadditivity and are independent of the Riemannian metric. The first lies between \(\chi\) and \(\log L\). The second vanishes for a preserved volume with positive continuous density.

**Theorem HY2.** The single-iterate conclusion of HY holds already if
\[
                  \beta>\frac{\lambda+J}{d-1}.                    \tag{HY2}
\]
One may use whichever threshold is smaller. In particular, for a hyperbolic torus automorphism with all expanding and contracting eigenvalues of moduli \(e^\lambda\) and \(e^{-\lambda}\) respectively, any Hölder exponent \(\alpha>1/d\) suffices, including every \(\alpha>1/4\) in dimension four. Jordan blocks are allowed, by taking \(\chi\) arbitrarily close to \(\lambda\).

**The required volume estimate.** Write \(V\) for Riemannian volume. For every \(\epsilon>0\) and sufficiently small \(r>0\), uniformly for all integers \(n\ge1\),
\[
              V\{y:d(T^ny,y)<r\}\ \le\ C_\epsilon e^{\epsilon n} r^d.
                                                                    \tag{HY3}
\]
For a toral automorphism this follows with no exponential loss, since \(T^n-I\) is a surjective torus endomorphism preserving Haar probability. For the general \(C^1\) assertion we give the details.

Around each \(p\in\mathrm{Fix}(T^n)\), take the tube
\[
 U_p=\{y:\max_{0\le i\le n}d(T^iy,T^ip)<s\}.
\]
Here \(s>0\) is fixed sufficiently small depending on \(\epsilon\). These tubes are pairwise disjoint by expansivity. Use one coordinate chart about \(p\), with uniform bounds from a finite atlas, and define \(F_p(y)=\varphi(T^ny)-\varphi(y)\) on the tube. For all sufficiently large \(n\),
\[
 |\det DF_p(y)|\asymp J_n^u(y),\qquad
 \max_{0\le i\le n}\|D(T^i)_y(DF_p(y))^{-1}\|\le C,
\]
where \(J_n^u\) is the absolute unstable Jacobian. To check both estimates, write an input tangent vector as \(v_s+DT^{-n}_{T^ny}w_u\), with \(v_s\in E^s_y\), \(w_u\in E^u_{T^ny}\). In these variables \(DF_p\) is
\[
             D\varphi_{T^ny} w_u-D\varphi_y v_s
                       +O(\theta^n)(|v_s|+|w_u|).
\]
The leading map has a uniform inverse by continuity and transversality of the splitting since both endpoints are near \(p\). The determinant of the input parametrization is comparable with \(1/J_n^u(y)\). At intermediate times stable and unstable parts have lengths bounded by constant multiples of \(\theta^i|v_s|\) and \(\theta^{n-i}|w_u|\). This proves the estimates.

Lift each straight path from zero to \(v\), \(|v|<cs\), under \(F_p\) starting at \(p\), for a uniform sufficiently small \(c\). The lifts exist for their whole length by the intermediate derivative bound, which keeps every iterate within \(s/3\) of its reference, and compactness of the closed smaller tube. Ordinary local inverse charts along a lift show that its endpoint depends continuously on \(v\) and gives a \(C^1\) inverse branch. Every point with \(d(T^ny,y)<r\) lies on one of these branches at \(|v|\le C' r\), when \(r\) is sufficiently small. Indeed shadow the cyclic list to tolerance \(s/3\) to select \(p\), then lift the reverse straight path to zero starting at \(y\). The lift stays in \(U_p\) and ends at an \(n\)-periodic point there, necessarily \(p\). Uniqueness of local lifts gives the assertion.

By uniform continuity of the log one-step unstable Jacobian, choose \(s\) so its oscillation at distance \(2s\) is below \(\epsilon\). The Jacobians of each inverse branch vary by a factor at most \(C e^{\epsilon n}\). Comparing the volumes of the inverse images of the balls of radii \(C'r\) and \(cs\), then summing the disjoint larger images, proves (HY3). For the finitely many small periods use the inverse function theorem at their finitely many hyperbolic periodic points and compactness away from them.

**Application.** Put \(r_N=e^{-\beta N}\) and \(a_N=r_N e^{-(\lambda+\epsilon)N}\). The \(a_N\)-neighborhood of every pairwise overlap of Section 3 lies in
\[
       \{x:d(T^i x,T^j x)\le C_\epsilon r_N\}
\]
by the definition of \(\lambda\). Its volume is at most \(C_\epsilon e^{(J+3\epsilon)N}r_N^d\), changing variables by \(T^i\) and using (HY3) with \(n=j-i\). In a relatively compact coordinate box the transverse measure of lines meeting the overlap is bounded by a constant times this volume divided by \(a_N\), by thickening along each line in a slightly larger box. There are \(O(N^2)\) pairs. The series of these bounds converges for small enough \(\epsilon\) under (HY2). The same line argument proves rigidity. In particular the volume estimate requires neither a smooth invariant measure nor Hölder regularity of \(DT\).

## 5. Critical Hölder regularity on the torus

**Theorem HY3.** Let \(T=A\) be **any** hyperbolic toral automorphism. Then even a \(1/d\)-Hölder competitor preserving each periodic orbit is a single iterate. Thus on the four-torus the class of leading functionals of hyperbolic automorphisms is rigid up to reversal against competitors of Hölder exponent at least **one quarter**.

Use a flat metric and normalized Haar measure \(V\). Transitivity here is automatic. Every nonzero lattice character has an infinite orbit under the transpose action by hyperbolicity, so any invariant square-integrable function is constant by square summability of Fourier coefficients. Haar is ergodic with full support. The key is to use different horizons on the two sides and choose the direction of each escape according to its horizon. Let \(E_+\) and \(E_-\) be the expanding and contracting subspaces. For the positive integer stage \(N\), take
\[
 n_\pm=\min\{n\ge1:\|A^{\pm n}|_{E_\pm}\|\ge e^N\},
                 \qquad I_N=[-n_-,n_+]\cap\mathbb Z .
\]
These nested lists have size \(O(N)\), and
\[
                     \sum_{j\in I_N}\|A^j\|\le C e^N.                \tag{HY5}
\]
Indeed the last norms on each side overshoot by at most a fixed factor. For earlier powers on the expanding subspace of the indicated direction, factor out the last power and use exponential contraction of the inverse for the gap. The other subspace contracts throughout, proving the estimate by two geometric sums.

At the positive endpoint choose a straight line in \(E_+\) in a direction whose unit vector contracts under \(A^{-n_+}\) by at most \(e^{-N}\). Take the normalized image of a maximizing unit vector for \(A^{n_+}|_{E_+}\). At the negative endpoint use the counterpart in \(E_-\). The escape proof of Section 2 works on an interval of radius \(r\) in **any** such line. At each block all the points lie in a uniformly small local plaque and the image segment contains the next interval in its image line, by uniform inverse contraction. Its direction may change from block to block. In particular the resulting safe point at the positive endpoint, pulled back to time zero, is within \(e^{-N}r\) of the original point, and the corresponding negative endpoint has the same bound. All intermediate displacements are at most \(C_0r\) on their respective half intervals. The local product splice therefore gives the estimate of Section 2 with \(\theta^N\) replaced by \(e^{-N}\) and the minimum taken over \(I_N\).

Put \(r_N=e^{-N/(d-1)}\). The \(1/d\)-Hölder hypothesis gives a closed cover
\[
 U_{N,i}=\{x:d(Sx,T^ix)\le C_S r_N\},\qquad i\in I_{N+1},
\]
where even \(I_N\) suffices. Almost every point belongs to
\[
                    \bigcup_{i\in\mathbb Z}E_i,
               \qquad E_i=\{x:Sx=T^ix\}.
\]
Indeed all pairwise overlaps at stage \(N\) have total volume bounded by \(C N^2 r_N^d\) by the Haar calculation in Section 4. Their sum is finite, so the active index eventually stabilizes almost everywhere as before.

Fix **one** index \(i\). At the critical exponent it is enough to prove that the volume density \(q\) of \(E_i\) on any sufficiently small coordinate cube \(B\) of side \(b\) satisfies
\[
                        2q(1-q)\le C_i b.                           \tag{HY4}
\]
In contrast to Section 3, there is no need to sum over all scales for line segments.

For \(j\ne i\), define
\[
 D_{N,j}=\{x:d(T^ix,T^jx)\le C' r_N\},\qquad
 a_{N,j}=r_N/(1+\|A^i\|+\|A^j\|) .
\]
Choose \(C'\) large enough so the \(a_{N,j}\)-neighborhood of \(U_{N,i}\cap U_{N,j}\) lies in \(D_{N,j}\). For fixed \(B\) we have
\[
      V(D_{N,j}\cap 2B)\le C b^d r_N^d
\]
for all large \(|j|\), with threshold depending on \(B,i\) but with the constant independent of \(B\). Here \(2B\) is the concentric double cube. To see this, normalized restriction of Haar to \(D_{N,j}\) converges weakly to Haar uniformly in \(N\) as \(|j|\to\infty\). The restriction is invariant under translations in the kernel of \(A^j-A^i\), so its Fourier coefficient at a nonzero lattice vector \(m\) vanishes unless
\[
                m\in ((A^j)^t-(A^i)^t)\mathbb Z^d.
\]
The latter is impossible for all sufficiently large \(|j|\). Indeed the inverse matrices applied to \(m\) stay bounded by the hyperbolic splitting, since after factoring out \((A^i)^t\) the inverse of \((A^t)^{j-i}-I\) tends to minus the identity on the contracting subspace and to zero on the expanding subspace for that direction of time. Thus an integer preimage along a subsequence would repeat a fixed nonzero vector, contradicting invertibility of the difference of two distinct powers. Approximation by trigonometric polynomials and a continuous majorant for the cube prove the estimate, since \(V(D_{N,j})\le C r_N^d\).

For any fixed coordinate direction, the transverse measure of line segments in \(B\) meeting an overlap involving \(i\) is bounded above by
\[
              C\sum_{j\in I_{N+1},\ j\ne i}
                          a_{N,j}^{-1} V(D_{N,j}\cap 2B)
\]
for all large \(N\), by thickening along the line. The finitely many small indices contribute \(o(1)\) by the global Haar estimate. The rest give at most
\[
             C_i b^d r_N^{d-1} e^N=C_i b^d
\]
by (HY5). If the two endpoints of a coordinate segment have different membership in \(E_i\), then for every sufficiently large \(N\) they have different membership in \(U_{N,i}\). Connectedness and the finite closed cover force an overlap involving \(i\) somewhere on that segment. For two independent uniform points in the cube, join them by a coordinate polygon. Each segment has uniform transverse parameters, and if the endpoints disagree at least one segment has disagreeing endpoints. Fatou's lemma and the preceding bound divided by \(b^{d-1}\) prove (HY4).

For each fixed sufficiently small \(b\) the density on the translated cubes varies continuously with their centers. By (HY4) and connectedness all these densities are uniformly near zero or all uniformly near one, within \(O_i(b)\). Averaging over centers gives the same alternative for the fixed number \(V(E_i)\). Letting \(b\) decrease shows that it is zero or one. Some \(E_i\) must have full measure, hence is the entire torus by closedness. This proves HY3.

This includes conjugate presentations. If \(H\) and \(H^{-1}\) have Hölder exponents \(u,v\), transporting a competitor of exponent \(w\) gives exponent \(uvw\). Thus equality of the functionals after this identification forces conjugacy or reversal whenever \(uvw\ge1/d\), with the reference map a hyperbolic toral automorphism. For two smooth systems in dimension four, a bi-Hölder identification of exponent one half in both directions already suffices under this reference assumption.

The threshold in HY3 is sufficient. No lower regularity counterexample on a connected manifold is asserted. The orbit-closure statement and (HY1) remain valid without any power-law modulus.
