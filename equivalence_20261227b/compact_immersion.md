# One fewer coordinate by a rotating immersed curve

27 December 2026. We improve the geometric lemma of [CF](compact_frames.md) and the resulting compactness threshold of [CT](compact_tracks.md). The algebraic realization and the comparison of stationary words are unchanged.

**Theorem CI.** In the setting of [CT](compact_tracks.md) every integer \(n\ge3d+4\) admits the exact fixed-time, fixed-spacing full-lattice realization with compact multiplier errors. There is some \(\sigma(d)>0\) for which \(s_j(L_f)\le C_f j^{-\sigma(d)/d}\) for all retained \(f\). The stronger estimates
\[
   \begin{array}{c|c}
          n\ge4d+4 & s_j(L_f)\le C_f j^{-1/d},\\
          n\ge5d+5 & s_j(L_f)\le C_f j^{-1/d}/\log(2+j)
   \end{array}
\]
also hold. In particular the three sufficient dimensions on a four-torus are respectively **16, 20, 25**. The common necessary bound 13 for an observed basis of phases is [KF](../dimensions_20261227/kernel_freedom.md).

The point of the proof is that the per-scale torus need only separate a controlled range of central differences. This permits a regular immersed figure-eight in place of the innermost circle. We deform it through regular immersions to absorb arbitrary phase shifts. The transition intervals can be very narrow in the horizontal variable, which does not enter the central separation estimates. At such transitions we attenuate the two-scales-finer term and recover its usual relative size over many subsequent scale ratios.

## 1. The group lemma

Take \(G\) and its generators from [CF Section 1](compact_frames.md). There is a map \(J:G\to\mathbb Z^{2d+1}\) satisfying (CT1) of [CT](compact_tracks.md), with some \(\gamma\in(0,1)\) arbitrarily close to one. Thus retaining \(b,v\) gives an injective map to \(\mathbb Z^{3d+2}\) with bounded jumps. We prove the real-valued lower bound (CF1) first and then take integer floors as in CF.

Use \(A=\mathbb R^d\) and \(N=\mathbb R^{d+1}\) with orthonormal bases \(a'_1,\ldots,a'_d\) and \(e_0,\ldots,e_d\), respectively. The extra axis \(e_*\) of CF is absent. For a fixed \(L\), write \(b/L=j+s\), \(j\in\mathbb Z\), \(0\le s<1\), and
\[
                 t=(T-(b-jL)v)/L^2,\qquad w=v/L.
\]
The auxiliary transition parameter \(u=u(s)\in[0,1]\) is zero near the beginning and one near the end of the strip. Its change will be confined to a short interval chosen in Section 4.

## 2. A family of regular planar curves

Extend \(\varphi(t)=-\pi+4\pi t\) for \(0\le t\le1/2\), \(\varphi(t)=3\pi-4\pi t\) for \(1/2\le t\le1\), periodically with period one. Then \(\varphi(t+1/2)=-\varphi(t)\). Define
\[
 V(\theta)=\cos\theta\,e_d+\sin\theta\,e_0,\qquad
       h_0(t)=4\pi\int_0^t V(\varphi(x))\,dx.
\]
This is a closed curve with period one, consisting of the two unit circles centered at \(-e_0,e_0\). The \(e_d\) component is \(\sin\varphi(t)\) on the first half and \(-\sin\varphi(t)\) on the second. The \(e_0\) components are \(-1-\cos\varphi(t)\) and \(1+\cos\varphi(t)\), respectively. Consequently \(\|h_0\|\le2\), \(|\langle h_0,e_d\rangle|\le1\), and
\[
 h_0(t')=h_0(t),\quad |t'-t|<1/2
                      \quad\Longrightarrow\quad t'=t.
 \tag{CI1}
\]
Its derivative is Lipschitz and has constant norm \(4\pi\).

We require a regular deformation from \(h_0(t)\) to \(h_0(t+w)\), periodic in the shift \(w\). For this paragraph \(w\) is scalar. Choose a smooth function \(a:[0,1]\to[0,\pi]\) equal to zero near the endpoints and equal to \(\pi\) on \([1/5,4/5]\). Write
\[
 \vartheta(t,w,u)=(1-u)\varphi(t)+u\varphi(t+w)+a(u)\cos(4\pi t),
             \qquad V_{w,u}(t)=V(\vartheta(t,w,u)).
\]
For each \(w,u\) the range interval of the real angle has length strictly greater than \(\pi\). For \(u\le1/5\), compare \(t=0,1/2\). The equal cosine terms cancel, and the difference is at least \(2\pi(1-2u)\). For \(u\ge4/5\) compare \(t=-w,1/2-w\) in the same way. In the middle interval the averages at \(t,t+1/2\) of the two angles equal \(\pi\cos(4\pi t)\), which already has range of length \(2\pi\). In particular the unit vectors \(V_{w,u}(t)\) are not contained in a closed semicircle.

In the two-plane let \(\lambda(w,u)\) minimize
\[
                I(\lambda)=\int_0^1
                       \exp\langle\lambda,V_{w,u}(t)\rangle\,dt .
\]
This minimizer exists, is unique, bounded and Lipschitz in the parameters. Indeed for every unit direction the maximum inner product with the vector field is positive, uniformly by compactness in \(w\bmod1,u\) and the direction. The uniform Lipschitz bound in \(t\) gives an interval of uniformly positive length with product above half this lower bound. This proves uniform coercivity. The Hessian is the integral of \(V_{w,u}V_{w,u}^{\top}\) times the positive weight, hence positive definite, uniformly on the compact set of bounded \(\lambda\)'s under consideration. The gradient is uniformly Lipschitz in \(w,u\) there. Comparing the two zero-gradient equations and using the Hessian bound gives the Lipschitz assertion.

Set
\[
 h_*(t,w,u)=u h_0(w)+4\pi\int_0^t
       V_{w,u}(x)\exp\langle\lambda(w,u),V_{w,u}(x)\rangle\,dx .
 \tag{CI2}
\]
The zero-gradient equation makes the integrand mean zero. Thus the curve is periodic in both \(t,w\), with bounded Lipschitz derivative in \(t\), whose norm has a uniform positive lower bound. The curve and derivative are also Lipschitz in all parameters, by the integral on one period and the previous estimates. At \(u=0,1\) the vector field already has mean zero, so \(\lambda=0\). It follows that the endpoint curves are exactly \(h_0(t)\) and \(h_0(t+w)\). This completes the deformation with no extra coordinate.

## 3. Nested rotations and a uniform small-difference estimate

For each \(i<d\) let \(R_i(t_i)\) rotate the \(e_0,e_i\) plane as in CF, and take \(U_i(w_i,u)\) to be the three-dimensional homotopy from \(I\) to \(R_i(w_i)\) in CF Section 2 with \(e_d\) in place of \(e_*\). These homotopies have period two in \(w_i\). Write
\[
   P_j=U_1R_1\cdots U_jR_j\quad(j<d),\qquad P_0=I .
\]
Let \(R_*\) be the planar rotation fixing the other axes and sending \(e_d\) to \(V_{w_d,u}(t_d)\) in the \(e_0,e_d\) plane. Use the orthogonal frame and point
\[
 P=P_{d-1}R_*,\qquad
 h=\sum_{i<d}r_i P_i e_0+
              r_d P_{d-1}h_*(t_d,w_d,u).
 \tag{CI3}
\]
Take \(r_i=\epsilon_0^{\,i-1}\) for a fixed sufficiently small \(\epsilon_0>0\) that
\[
       \sum_{j=i+1}^{d-1}r_j+r_d\sup\|h_*\|\le r_i/100
                                    \quad(i<d).
\]
Empty products and sums give the planar case \(d=1\) directly.

All later factors in (CI3) fix \(e_i\) for \(i<d\). Thus \(\partial_{t_i}h\) is a positive multiple of \(P e_i\), of norm between \(2\pi(0.99)r_i\) and \(2\pi(1.01)r_i\), by the derivative calculation of (CF3). For \(i=d\), (CI2) gives a positive multiple of \(P e_d\) of norm at least a fixed positive constant. These are orthogonal tangent directions. The derivative in \(t\) is uniformly Lipschitz. Let \(h_k,P_k\) denote these objects at \(L=L_k=B^k\) below.

Call a scale ordinary at \(b\) if \(u=0\) or \(1\), and exceptional otherwise. At ordinary scales all \(U_i\) are planar rotations in \(e_0,e_i\), hence fix \(e_d\). It follows that
\[
   |\langle h,e_i\rangle|\le1.01r_i \quad(1\le i\le d),\qquad
   \|\partial_{t_i}h\|\ge 6.2r_i.
 \tag{CI4}
\]
For the last direction use the \(e_d\)-bound and speed of \(h_0\). For \(i<d\), earlier summands are perpendicular to \(e_i\). At ordinary scales \(h\) separates every pair with \(0<\|t'-t\|_\infty\le a_0=9/20\). In fact undo the successive outer rotations as in (CF2), recovering each of the first \(d-1\) parameters modulo one from a positive radial coefficient. The final parameter then follows from (CI1). Compactness gives a uniform separation for differences in each closed subinterval of \((0,a_0]\).

For all scales, the common positive lower bound on the norms of the tangent vectors and the uniform Lipschitz derivative give a number \(c_1>0\) and \(0<\delta<a_0\) with the following property. For \(x=\|t'-t\|_\infty\le\delta\), pick an \(i\) attaining the maximum. The projection of \(h(t')-h(t)\) on \(P(t)e_i\) has modulus at least \(c_1x\), and at least \(6r_i x\) on ordinary scales. This is Taylor's estimate with a uniform \(O(x^2)\) remainder. These constants are independent of the strip transition width and the scale ratio \(B\).

The formulas at \(u=0,1\) match across strip boundaries, since \(t\) increases by \(w\) at each change of strip and both the frame and the inner curve use the shifted argument at \(u=1\). As in (CF5), \(h_k,P_k\) have differences bounded by \(C_B/L_k\) along each \(b,v\) generator, once the strip transition function is chosen. They are Lipschitz in \(T\) with constant \(C/L_k^2\), independently of \(B\) and the transition function. For the first assertion use that \(t\) is constant on the \(b\)-generator flow within the strip, and its variation along any \(v_i\) generator is at most \(1/L_k\). Piecewise Lipschitz bounds and agreement at seams suffice.

## 4. Sparse strip changes and relative amplitudes

Fix \(C_h\ge\sup\|h\|\) positive. Choose \(A_0>0\) large enough that
\[
              \frac{2C_h e^{1/50-A_0}}{\delta}<c_1/4 .
 \tag{CI5}
\]
Take an integer \(m_0>4\) so large that \(4 A_0/(m_0-2)<1/50\). Define a nonnegative sequence \(h^\circ\) on the integers supported in \([0,m_0]\) by
\[
 h^\circ(0)=h^\circ(1)=1,\qquad
 h^\circ(l)=2(m_0-l)/(m_0-2)\quad(2\le l\le m_0).
\]

For each sufficiently large integer \(B\), choose nested open intervals \(I\Subset I'\Subset(0,1)\) such that \(I'\) is disjoint modulo one from \(B^q I'\) for \(1\le q\le m_0+3\). For example center \(I'\) at \(B^{-m_0-5}\) with radius one tenth that number. Choose a smooth \(u(s)\) rising from zero to one inside \(I\), constant before and after it, and a smooth periodic cutoff \(\psi(s)\in[0,1]\) supported in \(I'\), equal to one on \(I\). Set
\[
 \psi_j(b)=\psi(b/B^j),\qquad
 c_k(b)=\exp\!\left(-A_0\sum_{j\ge k} h^\circ(j-k)\psi_j(b)\right).
 \tag{CI6}
\]
If two marks \(\psi_j(b)\) and \(\psi_{j'}(b)\) are positive, their indices differ by more than \(m_0+3\) unless equal, by multiplying the larger-index argument by \(B^{|j-j'|}\). Thus \(e^{-2A_0}\le c_k\le1\), and the \(b\)-Lipschitz constant of \(c_k\) is at most \(C_B/L_k\). These weights do not depend on \(T,v\).

For \(k\ge2\) their two-scale ratio satisfies
\[
 \frac{c_{k-2}}{c_k}\le e^{1/50},\qquad
 \frac{c_{k-2}}{c_k}\le e^{-A_0}
     \quad\text{if any of }k-2,k-1,k\text{ is exceptional}.
 \tag{CI7}
\]
Indeed at most one index contributes to the union of the two sums. For \(l=j-k=-2,-1,0\) we have \(h^\circ(l+2)-h^\circ(l)=1\). Else the difference is at least \(-4/(m_0-2)\). In the exceptional case the corresponding mark equals one. This justifies both assertions.

## 5. Central separation

Define \(G_k\) on \(A\oplus N\) by \(G_k a'_i=P_k e_i\), \(G_k e_i=a'_i\) for \(1\le i\le d\), and \(G_ke_0=P_ke_0\). For a finite truncation \(m\) use
\[
 W_m=I,\quad W_k=G_m\cdots G_{k+1},\qquad
 f_m=\sum_{k=0}^m L_k^\gamma c_k W_k h_k,\qquad
             \gamma=1-\frac1{100\log B}.
\]
All estimates on products of orthogonal matrices in CF Section 3 apply here with Lipschitz differences. In particular horizontal and central generator differences of each summand are at most \(C_B L_k^{\gamma-1}\), uniformly in \(m\). The \(T\)-Lipschitz bound of \(W_k\) is \(C/L_{k+1}^2\) with \(C\) independent of \(B\). In what follows all constants in central comparisons are independent of \(B\), since the marks and strip parameters are fixed when \(T\) changes.

Take integer \(1\le D=\|\Delta\|_\infty\le\delta L_m^2\) and compare \(T,T+\Delta\) at fixed \(b,v\). Let \(a_k=a_0\) at ordinary scales and \(a_k=\delta\) at exceptional ones, with \(a_0\) here denoting the numerical ordinary threshold \(9/20\). Take the smallest \(k\) with \(D\le a_k L_k^2\). Then \(k\ge1\) and
\[
                 a_{k-1}/B^2<x=D/L_k^2\le a_k.
\]
Measure differences in units of \(c_k L_k^\gamma\). Since all amplitude ratios are at most \(e^{2A_0}\), the same geometric sums as in CF give a total coarser error \(O(x B^{\gamma-2})\) and a main-frame error \(O(x/B^2)\). If \(x>\delta\), scale \(k\) is ordinary, so the main difference is uniformly separated by Section 3 and the total finer error \(O(B^{-\gamma})\) is negligible.

If \(x\le\delta\), project on \(\xi=W_k P_k e_i\) at the first point with \(|\Delta_i|=D\). The main difference with the frame fixed has projected modulus at least \(c_1 x\) and, when ordinary, at least \(6 r_i x\). The adjacent finer term is orthogonal to its own direction at each point, so its cost is \(O(x B^{-\gamma})\) by the \(O(x)\) change in the direction. All terms at scales \(l\le k-3\) together cost \(O(B^{-3\gamma})=o(x)\) uniformly, since \(x>\delta/B^2\).

Only the \(k-2\) term, if present, needs a separate estimate. At each point
\[
  \langle W_{k-2}h_{k-2}, W_k P_k e_i\rangle
                           =\langle h_{k-2},e_i\rangle
\]
by the two swaps of summands in \(G_k,G_{k-1}\). Using the two pointwise directions instead of the fixed direction costs \(O(xB^{-2\gamma})\). If any of \(k-2,k-1,k\) is exceptional, the remaining cost is at most
\[
            2C_h e^{-A_0} B^{-2\gamma}
                     \le \frac{2C_h e^{1/50-A_0}}{\delta}x
                     < c_1 x/4
\]
by (CI5) and (CI7). Otherwise \(x>(9/20)B^{-2}\) and the cost by (CI4) and (CI7) is at most
\[
        2.02 r_i e^{1/50}B^{-2\gamma}
               \le \frac{2.02 e^{1/25}}{9/20}r_i x
               < 4.7 r_i x .
\]
The main term in this case was at least \(6 r_i x\). All the small errors can be absorbed simultaneously by fixing \(B\) large, since \(c_1,\delta,r_i\) were fixed independently of \(B\). For \(k=1\) there is no twice-finer term. The central lower bound is therefore \(c_B L_k^\gamma\ge c_B D^{\gamma/2}\) for some positive constant independent of the truncation.

Subtract \(f_m(0)\) and pass to a pointwise diagonal subsequence on \(G\) as in CF. The central separation estimate holds for every fixed pair eventually. The geometric summation proof of (CT1) in [CT Section 1](compact_tracks.md) applies since a summand has norm \(O(L_k^\gamma)\) and generator differences \(O_B(L_k^{\gamma-1})\). Rescale by a fixed factor and take floors to get \(J:G\to\mathbb Z^{2d+1}\) with the claimed injectivity and sublinear upper bound. This proves the group lemma.

## 6. Dimensions in the comparison

In the two constructions of CF Section 4 replace the \(2d+2\) central axes by the \(2d+1\) just obtained. Every bounded-jump, bounded-multiplicity and inner-contraction estimate is preserved. This saves one dimension in each case.

For CT use \(z\in\mathbb Z^{2d+3}\) for the depth, \(b\) and central axes. The moving slots need just one of the central axes, and the center, residue and dyadic offsets together use only \(2d+1\) components of \(z\). The proof of terminal Lipschitz recovery and the reservoir completion in CT Sections 3–4 therefore applies verbatim with the smaller box dimension. The fixed exponent \(\sigma=(1-\gamma)/(16d)>0\) still gives all the required layer inequalities. Appending \(v\) and the extra coordinate for the balanced lifting gives \(2d+3+d+1=3d+4\). The exact stochastic and spectral conclusions now follow from CT. \(\square\)
