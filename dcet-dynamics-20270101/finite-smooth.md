# Finite differentiability admits excess dimension at zero entropy

The smooth hypothesis of [D1](readings.md) cannot be replaced by \(C^1\), or by **any** fixed finite order of differentiability. The same failure occurs for diffeomorphisms. The mechanism is an infinite sequence of increasingly fine choices in wandering regions. They remain visible to the exponentially discounted path metric even though no invariant probability can charge the regions carrying them.

Write \(s\ge1\) for a finite regularity order, with \(C^s=C^{k,\alpha}\) when \(s=k+\alpha\), \(k\ge1,\ 0<\alpha<1\), and the usual \(C^k\) convention at integers. On a closed Riemannian \(d\)-manifold put
\[
 D_a(x,y)=\sup_{j\ge0}e^{-aj}\rho(T^j x,T^j y),\qquad
 \Gamma(T)=\lim_{j\to\infty} j^{-1}\log\max(1,\|DT^j\|_\infty).
\]
The limit exists by subadditivity. Throughout, write \(h=h_{\rm top}(T)\). The map and its observation time remain fixed when changing \(a\).

**Theorem FS.** For every finite \(s\ge1\) the following hold.

1. For every \(C^s\) self-map,
   \[
   a\,\overline{\dim}_{\rm B}(M,D_a)
       \le ad+h+\frac d s\,\Gamma(T).                             \tag{FS1}
   \]
   The coefficient \(d/s\) cannot be decreased. In every dimension there are finite-to-one \(C^s\) examples with arbitrarily large \(\Gamma(T)\), \(h\le d\log 6\), and \(a\dim_H(M,D_a)\ge d\,\Gamma(T)/s\) simultaneously for all \(a>0\).
2. For each \(d\ge2\) and arbitrarily large \(\Lambda\), a finite-to-one \(C^s\) endomorphism of \(\mathbb T^d\) has just two recurrent points, both fixed, with
   \[
        h=0,\qquad \Gamma(T)=\log\Lambda,\qquad
        a\dim_H(M,D_a)\ge (d-1)\log\Lambda/s \quad (a>0).          \tag{FS2}
   \]
3. For each \(d\ge3\) there are \(C^s\) diffeomorphisms with zero entropy and
   \[
         a\dim_H(M,D_a)\ge
            \left\lfloor\frac{d-1}{2}\right\rfloor
                       \frac{\log\Lambda}{s}\quad (a>0)           \tag{FS3}
   \]
   for any chosen \(\Lambda>1\).

In particular the upper bound, entropy limit and positive-entropy detector in D1 can all fail for finite smoothness. These results do not disprove equality of the [HausLip invariant of Roth and Roth](https://arxiv.org/abs/1807.01196) with entropy. That invariant allows a change of compatible background metric. The failure here persists under every bi-Lipschitz change of the background distance, in particular every change of smooth Riemannian metric on the compact manifold.

## 1. Upper bound and a counting device

For integer \(s\ge2\), stop the [D2 reparametrization proof](readings.md) at order \(s\) and block size \(p\), keeping \(A_p=\max(1,\|DT^p\|_\infty)\) instead of bounding it by \(A_1^p\). The subdivision cost is \(C_s A_p^{d/s}\) per block. At \(s=1\) the ordinary Lipschitz bound on \(T^p\) alone gives the needed estimate by subdividing at scale \(A_p^{-1}\). For \(s=k+\alpha\), take the Taylor polynomial of degree \(k\) after subdivision at scale \(c_s A_p^{-1/s}\). In the scaled block charts, derivatives of orders \(2,\ldots,k\) and the \(\alpha\)-Hölder seminorm of the \(k\)-th derivative are bounded by one after shrinking the chart radius at fixed \(p\). The first derivative is \(O(A_p)\). Composing with a controlled parameter chart therefore costs \(O_s(A_p)\) in \(C^{k,\alpha}\) by the product and chain rules. On each rescaled subcube the Taylor remainder has \(C^{k,\alpha}\) norm \(O_s(A_p(c_s A_p^{-1/s})^{k+\alpha})\), small for fixed small \(c_s\). Use the same bounded-degree graph parametrization as D2 with parameter derivatives through \(k+1\), which controls the required Hölder seminorms. The remainder, the old maps and the graph parameter functions regain the common norm bound after one constant subdivision. For all finite orders the covering calculation consequently gives
\[
 a\,\overline{\dim}_{\rm B}\le
         ad+h+\eta+\frac{\log C_s}{p}+\frac{d\log A_p}{sp}.
\]
Let \(p\to\infty\) and \(\eta\downarrow0\). This proves (FS1).

Here is the lower-bound device used in every example. Fix \(\Lambda>1\) and for sufficiently large \(n\ge n_0\) take
\[
        K_n=4\left\lfloor\frac{\Lambda^{n/s}}{4 n^8}\right\rfloor,
        \qquad s_{n_0}=0,\qquad s_{n+1}=s_n+n+m                 \tag{FS4}
\]
where \(m\ge1\) is fixed. Suppose compact sets of initial states form a nested tree, with each stage \(n\) admitting at least \((cK_n)^l\) children per node. Distinct children of any node have their points at distance at least \(c n^{-4}/K_n\) at time \(s_n\). Retain the same integer number of children at each node of a level, rounding down. Then for every \(a>0\) the infinite survivors satisfy
\[
                  \dim_H(E,D_a)\ge l\log\Lambda/(sa).            \tag{FS5}
\]
Indeed the separation through level \(n\) is at least \(c e^{-a s_n}n^{-4}/K_n\), decreasing after increasing \(n_0\). The negative log of this scale is \(a n^2/2+O_a(n+\log n)\). Equal mass per retained branch gives negative log cylinder mass \(l(\log\Lambda)n^2/(2s)+O(n\log n)\). One can take a weak limit of probabilities on the finite levels, since the finitely many compact cylinders of each fixed level are disjoint and positively separated. A ball with diameter below the stated separation meets at most one such cylinder. Consecutive logarithmic scales have ratio tending to one, proving the mass bound at every exponent strictly below (FS5). No contraction of the initial sets to singletons is required.

## 2. Sharpness already on a circle, with bounded entropy

Use coordinates \(\mathbb R/\mathbb Z\) and \(c=1/8,\ b=1/(4\Lambda)\), with \(\Lambda\) sufficiently large. Near zero set \(T(x)=\Lambda x\) on \([-b,b]\) in signed coordinates. On the right of \(c\) choose disjoint intervals
\[
 I_n=[l_n,l_n+w_n],\qquad l_n=c+1/n,\quad w_n=n^{-4},
      \qquad n\ge n_0 .
\]
Increase \(n_0\) so these intervals lie below \(1/4\) and above \(2b\). On each put
\[
       T(x)=\Lambda^{-n}\left(l_{n+1}
                 + w_{n+1}\,G(K_n(x-l_n)/w_n)\right).             \tag{FS6}
\]
Use a smooth periodic \(G\) of period one, increasing strictly from zero to one on the first half-period and decreasing strictly to zero on the second, with all positive derivatives zero at the turns. For instance, integrate a strictly positive flat-ended smooth bump on the half-period, normalize and reflect. Every one of the \(K_n\) increasing half-laps covers \(\Lambda^{-n} I_{n+1}\) exactly. The next \(n\) steps multiply by \(\Lambda\) until the orbit reaches \(I_{n+1}\), since \(I_{n+1}/\Lambda\subset(0,b)\).

Put \(T(c)=0\). On the gaps between successive intervals interpolate their endpoint values \(\Lambda^{-n}l_{n+1}\) increasingly with a rescaled flat-ended smooth step. On \([b,2b]\) taper the positive slope \(\Lambda\) smoothly to zero, with all positive derivatives of the resulting function vanishing at \(2b\), so its maximum lies below \(1/2\). On \([2b,c]\) decrease from this maximum to zero by a flat-ended step. Use the reflected negative map \(T(x)=-T(1-x)\) on \([1-2b,1]\), with the right-hand side using the already defined initial segment. Join the right endpoint of \(I_{n_0}\) to this negative branch at \(1-2b\) by a decreasing flat-ended step. Use real values before reducing modulo one. This is a smooth gluing except possibly at \(c\).

On \(I_n\) each differentiated oscillation through order \(s\), including the highest Hölder seminorm when present, costs at most
\[
             C_s\Lambda^{-n}w_{n+1}(K_n/w_n)^s=o(1).
\]
The gap lengths have order \(n^{-2}\), with exponentially small value differences, so the corresponding bounds there also tend to zero. Values tend to zero, and the derivatives vanish at every joining endpoint. These estimates give \(C^s\) at \(c\) by successive integration of the limiting derivatives. For a fractional order the cross-interval seminorm follows by comparison to the intervening endpoints of zero derivative. The maximal slope is \(\Lambda\) when \(\Lambda,n_0\) are large, since outside the linear part and its taper the two fixed-length joining steps have uniformly bounded slopes and the small-interval slopes vanish. The fixed point zero gives \(\Gamma(T)=\log\Lambda\).

The map is finite-to-one. The target intervals \(\Lambda^{-n}I_{n+1}\) are disjoint, and connecting gaps increase over disjoint interiors of value ranges. Every individual oscillatory interval has finitely many laps. No uniform fiber bound is claimed. No point of \(I_n\) ever returns to \(I_n\), so invariant measures give zero mass to their union. Replace each oscillatory interval by its common endpoint value. The comparison map agrees almost everywhere under every original invariant probability, on all forward iterates by invariance. It has at most six monotone pieces in \([0,1)\) after splitting at the additional crossing of zero and using representatives modulo one. An orbit itinerary through those pieces gives monotone coordinate functions at every time on its interval of inputs. Thus a length-\(N\) separated set at fixed scale \(\epsilon\) has at most \(1+N/\epsilon\) points on each itinerary by summing consecutive coordinate changes. The comparison entropy is at most \(\log6\). The variational principle gives the same upper bound for \(T\).

Taking the product of \(d\) copies gives the claimed derivative growth and entropy bound by product covers. Each stage supplies \(K_n^d\) choices of increasing half-laps, with sibling separation at least \(w_n/(2K_n)\). Pulling the choices back along the onto branches produces the nested tree of (FS5), with \(m=1,l=d\). Letting \(\Lambda\) grow at fixed \(a,d,s\) proves the optimality of the coefficient in (FS1).

## 3. A finite-to-one map with only two recurrent points

Write a point of \(\mathbb T^d\) as \((x_1,\ldots,x_l,y)\), \(l=d-1\). Use signed lifts for the last coordinate in \([-1/2,1/2]\). The last coordinate both schedules the oscillations and prevents recurrence on the transitions of the horizontal branches.

**Horizontal base map.** Keep \(c=1/8,\ b=1/(4\Lambda)\) with \(\Lambda\ge16\). Choose a smooth real periodic function \(F\) with
\[
  F(x)=\Lambda x\quad (|x|\le b),\qquad
  F(c+u)=-\operatorname{sign}(u)e^{-1/u^2}\quad (|u|\le \tau),
  \qquad F(c)=0,                                                \tag{FS7}
\]
where \(0<\tau<c/4\). It can be chosen with finite level sets. On the joining intervals \([b,c-\tau]\) and \([c+\tau,1-b]\), interpolate the two indicated formulas using a smooth increasing transition flat at the endpoints and real analytic in the interior. The linear function at the rightmost endpoint uses \(x-1\). For example the transition on \([0,1]\) is \(H(v)/(H(v)+H(1-v))\), where \(H(v)=e^{-1/v}\) for \(v>0\) and zero otherwise. The interpolated functions are analytic in each interior, with nonzero derivatives at the two ends. They have finite level sets there by isolation and compactness, and the prescribed pieces are strictly monotone. The function is bounded and so reduction modulo one also has finite fibers.

**Vertical motion.** Put \(g(y)=y+\gamma\sin^2(2\pi y)\), \(0<\gamma<1/(4\pi)\). Choose smooth nonnegative \(\omega\) equal to one near zero and supported in \(|y|<1/8\). Define
\[
 \begin{aligned}
   D(x,y)&=\omega(y)\left(\sum_{i=1}^l H(\sin^2(\pi x_i)-\sin^2(\pi b))\right)\\
         &\hspace{16mm}\cdot\prod_{i=1}^l
          H(\sin^2(\pi(x_i-c))-\sin^2(\pi y)),\\
   y'&=g(y)+\eta D(x,y) .
 \end{aligned}                                                  \tag{FS8}
\]
Take \(\eta>0\) so small that the derivative in \(y\) is strictly positive everywhere. For each \(x\) this lift fixes both endpoints and is nondecreasing along motion in the sense \(y'\ge y\). The drift is strictly positive except possibly at \(y=0\) and the identified endpoints. At \(y=0\) it vanishes exactly when all \(|x_i|\le b\) or at least one \(x_i=c\). Also \(D=0\) whenever any coordinate lies within \(|y|\) of \(c\), using circle distances.

Take smooth \(\kappa(y)>0\), equal to one on \(|y|\le1/8\) and so small at the endpoints that \(\kappa(1/2)\|F'\|_\infty<1\). The horizontal coordinates will be
\[
                 x_i'=\kappa(y)F(x_i)+\Phi(x_i,y)\pmod1 .
\]
The perturbation \(\Phi\) will vanish on \(y=0\) and outside a small interval of negative \(y\). Thus the only recurrent points are the two fixed points \((0,0)\) and \((0,1/2)\), with \(0\) denoting the zero horizontal tuple. To check this, any positive vertical increment from the interior of the lift prevents recurrence, even if the limiting point is the identified endpoint. At the endpoint the horizontal map is a strict contraction fixing zero. An orbit staying at \(y=0\) cannot have a recurrent point with any coordinate \(c\), since that coordinate is sent to zero forever. If the point is recurrent, the same holds at all its forward images by continuity. Thus all coordinates must stay in the expanding segment forever, which requires each to be zero. This establishes \(h=0\) by recurrence and the variational principle.

**Scheduling.** Use the orbit \(y_j=g^j(y_0)\) of any fixed \(y_0\in(-1/16,0)\). It increases to zero, with
\[
            |y_j|\asymp (1+j)^{-1},\qquad
            y_{j+1}-y_j\asymp(1+j)^{-2}.
\]
Indeed the increment is comparable to \(y_j^2\) near zero, so successive differences of \(1/|y_j|\) are bounded above and below. Use (FS4) with \(m=1\). At each time \(s_n\) put a smooth bump \(\theta_n\) of height one centered at \(y_{s_n}\), supported in an interval of radius \(c_0 n^{-4}\), by rescaling a single fixed nonnegative bump. For sufficiently small \(c_0\) the supports are disjoint, contain no other member of the orbit, and stay within \((-1/8,0)\). This uses \(s_n=O(n^2)\) and the spacing just proved.

Now let \(w_n=n^{-4}\) and \(I_n=[c+w_n,c+2w_n]\). Choose a smooth bump \(\chi\) on \([0,1]\), zero to infinite order at both ends, equal to one on \([1/4,3/4]\), with real analytic transitions as in (FS7). Set \(v_n(x)=(x-c)/w_n-1\) on \(I_n\). Use the perturbation
\[
 \Phi(x,y)=\sum_{n\ge n_0}\theta_n(y)\Lambda^{-n}\chi(v_n(x))
       \left[c+\tfrac32 w_{n+1}
                     -w_{n+1}\sin(2\pi K_n v_n(x))\right] .       \tag{FS9}
\]
Each summand vanishes outside its displayed horizontal interval. Take \(n_0\) large enough that all active strips have \(2w_n<|y|\) and \(I_n\subset(c,c+\tau)\). The \(C^s\) norm of each summand is bounded by
\[
         C_s\Lambda^{-n}\big(n^4(1+K_n)\big)^s\le C_s' n^{-4s}.
\]
For fractional orders use the derivative bounds at the two neighboring integers and the elementary Hölder interpolation inequality. The series therefore converges in \(C^s\), with first derivatives vanishing on \(y=0\).

**Finite fibers.** Where any perturbation is active or \(\kappa(y)\ne1\), (FS8) has \(D=0\), so the target last coordinate fixes \(y\) uniquely by \(g\). At this \(y\) each horizontal map has finite level sets. Indeed on a pulse strip the scalar function is piecewise real analytic inside \(I_n\), with strictly negative derivative at both endpoints of \(I_n\) by (FS7). At the two interior joins of \(\chi\) it still has negative derivative since \(K_n\) is divisible by four and the sine carries a minus sign. Thus there are no accumulating level crossings. Elsewhere the claim follows from (FS7). In the remaining region, where all perturbations vanish and \(\kappa=1\), the horizontal targets determine finitely many \(x\)'s by (FS7), and strict monotonicity of (FS8) determines \(y\) for each. This proves finite-to-one, allowing the finite cardinalities to be unbounded.

**Expansion rate.** The derivative at the zero fixed point has horizontal block \(\Lambda I\) and vertical entry one, with other blocks zero. At the second fixed point the horizontal block is a strict contraction and the last entry is one. Let \(G=\log\max(1,\|DT\|)\) for the flat product norm. Then \(j^{-1}\log\max(1,\|DT^j\|_\infty)\le\sup_x j^{-1}\sum_{i<j}G(T^i x)\). Any subsequential limit of maximizing empirical measures is invariant, hence supported on the two fixed points. The upper limit is at most \(\log\Lambda\), with equality supplied by the first fixed point.

**The choices survive.** At \((x,y_{s_n})\), \(x\in I_n^l\), the vertical drift correction vanishes. On a horizontal coordinate with \(v=v_n(x_i)\in[1/4,3/4]\),
\[
   \Lambda^n x_i'=c+\tfrac32w_{n+1}
           -w_{n+1}\sin(2\pi K_n v)+O(\Lambda^n e^{-n^8/4}) .
\]
Use the intervals \(|v-j/K_n|\le1/(6K_n)\) contained in this plateau. The sine runs from \(-\sqrt3/2\) to \(+\sqrt3/2\) and the exact function decreases strictly by (FS7). Shrink each interval so the scaled output is exactly \(I_{n+1}\). There are at least \(c_1 K_n\) such intervals separated by at least \(2w_n/(3K_n)\) in the initial horizontal coordinate. During the following \(n\) ticks all inputs have \(|x_i|\le b\), so \(D=0\), \(\kappa=1\) and the motion is exactly the common horizontal expansion by \(\Lambda\). The vertical coordinate follows the designated orbit and visits no other bump. The next box is \(I_{n+1}^l\times\{y_{s_{n+1}}\}\). Independent choices in each coordinate at each stage give (FS5) with \(l=d-1\), proving (FS2).

## 4. The invertible example

Here a smooth surface flow supplies a single homoclinic loop, and a contracting direction preserves injectivity during the repeated choices. Only the dependence on the additional circle coordinate needs a finite regularity bound for the whole sequence of perturbations.

**Base flow.** On \(S^2\) take a smooth vector field equal to
\[
           \dot x=(\log\Lambda)x,\qquad
           \dot y=(\log\kappa)y,\qquad 0<\kappa<1/\Lambda
\]
on a neighborhood of the square \([-1,1]^2\) in a plane chart, with the positive unstable ray joined to the positive stable ray in a homoclinic loop. For existence, retain the linear field on a slightly larger square and connect the continued two rays outside it by a smooth simple arc in the first quadrant. The arc leaves along the positive \(x\)-axis and returns down the positive \(y\)-axis, agreeing with the rays on collars. Choose a nonvanishing tangent field on the arc agreeing there with the linear velocities. Extend it in a tubular neighborhood, keeping the linear formula near the collars, and glue by a smooth partition of unity. Use a cutoff supported in the chart and equal to one near the square and arc. This constructs the required flow on the sphere.

Let \(F\) denote its time-one diffeomorphism. Its entropy is zero. For a direct verification, an ergodic \(F\)-invariant probability either lives at equilibria, where entropy is zero, or gives full mass to regular points. At almost every such point the flow vector has exponent zero, since it is carried to the vector at the iterated point, is bounded and returns arbitrarily near its original nonzero value by recurrence. The exponent exists by the multiplicative ergodic theorem. Positive entropy would require both a positive and a negative exponent by Ruelle's inequality for \(F\) and \(F^{-1}\), impossible with the zero exponent in dimension two. The variational principle proves the assertion. See [L.-S. Young, *Entropy in Dynamical Systems*, Theorems 2 and 5](https://cims.nyu.edu/~lsy/papers/entropy.pdf).

Choose a point \((x_0,0)\) with \(0<x_0<1\) on the outgoing ray. For a sufficiently large fixed positive integer \(m\), its \(m\)-th iterate is on the incoming ray strictly inside the square, with positive second coordinate. In a rectangle about \((x_0,0)\), write \(F^m(x,y)=(X(x,y),Y(x,y))\). On a small closed nondegenerate interval \(I=[a_0,b_0]\subset(0,1)\) around \(x_0\),
\[
             X(x,0)=0,\qquad 0<Y(x,0)<1,\qquad
             |\partial_y X(x,0)|\ge c_1>0 .                      \tag{FS10}
\]
The last bound follows from invertibility of the derivative and \(\partial_x X(x,0)=0\). Shrink the rectangle so \(Y\) stays strictly between zero and one.

**A smooth circle motion and small shears.** Use a circle coordinate \(z\), \(G(z)=z-\gamma\sin^2(\pi z)\pmod1\), \(0<\gamma<1/(2\pi)\). This smooth orientation-preserving diffeomorphism has just one recurrent point, zero. For a fixed \(z_0\in(0,1/4)\), \(z_j=G^j z_0\) decreases to zero with \(z_j\asymp(1+j)^{-1}\) and gaps comparable to \((1+j)^{-2}\). Use (FS4) with the chosen \(m\), and smooth nonnegative disjoint bumps \(\theta_n\) of height one at \(z_{s_n}\), supported on radii \(c_2 n^{-4}\) and avoiding every other clock iterate, exactly as in §3.

Let \(D>0\) satisfy \(c_1D>2\). Choose a smooth cutoff \(\chi(x,y)\) equal to one near \(I\times\{0\}\), supported in the plane chart. Define
\[
 \begin{split}
  \tau_z(x,y)&=\left(x,\ y+\chi(x,y)\sum_{n\ge n_0}
       \theta_n(z)\,D\Lambda^{-n}
       \sin\left(2\pi K_n\,\frac{x-a_0}{b_0-a_0}\right)\right),\\
  T(z,p)&=(Gz,F(\tau_z p)).
 \end{split}                                                     \tag{FS11}
\]
Extend the shears by the identity. For \(n_0\) large, their vertical derivatives exceed \(1/2\), so every shear is a diffeomorphism. The \(C^s\) norm of the \(n\)-th displacement is at most \(C\Lambda^{-n}(1+K_n+n^4)^s\), summable by (FS4). This gives a \(C^s\) diffeomorphism on \(S^1\times S^2\). It is smooth away from the fiber \(z=0\), and on the fiber the induced map is exactly \(F\). Every invariant probability projects to the point mass at zero, so \(h_{\rm top}(T)=0\).

**Crossing argument.** At stage \(n\) consider the rectangle \(R_n=I\times[-\kappa^{n-1},\kappa^{n-1}]\) in the fiber \(z=z_{s_n}\). The first \(m\) steps send \((x,y)\in R_n\) to
\[
   (X(x,y+\Delta_n(x)),Y(x,y+\Delta_n(x))),\qquad
   \Delta_n(x)=D\Lambda^{-n}\sin(2\pi K_n(x-a_0)/(b_0-a_0)).
\]
There is just one shear in these steps. Uniformly on \(R_n\),
\[
 \Lambda^n X(x,y+\Delta_n(x))
    =\partial_y X(x,0)\,D\sin(2\pi K_n(x-a_0)/(b_0-a_0))+o(1).
\]
Here \(\Lambda^n\kappa^{n-1}\to0\) and the quadratic Taylor error after scaling tends to zero. Select at least \(c_3 K_n\) disjoint subintervals of \(I\) on which the sine runs between opposite extrema with the sign giving a crossing from below \(a_0\) to above \(b_0\). They have gaps at least \(c_4/K_n\). The endpoint inequalities hold for **every** permitted \(y\).

Start with any continuous path across \(R_n\) from its left face to its right face. For each selected subinterval keep a subpath crossing its vertical strip inside it. This is possible by taking the first hit of its right edge and the last preceding hit of its left edge. On that subpath the scaled \(X\)-output crosses the target interval \(I\). Trim the subpath once more by the same first and last hitting rule to keep that scaled output inside \(I\), crossing it. On the trimmed subpath the next \(n\) ticks are precisely the linear flow, since all intermediate points stay in the square. The vertical coordinate ends between zero and \(\kappa^n\). The image is therefore a path across \(R_{n+1}\). The distinct subpaths chosen at the original stage remain separated there by \(c_4/K_n\).

Starting at \(z_0\) with the horizontal path \(I\times\{0\}\), repeat this trimming on nested compact parameter intervals. Injectivity is preserved in the ambient system, and no horseshoe in a recurrent fiber is being used. This proves (FS5) with \(l=1\). For \(l=\lfloor(d-1)/2\rfloor\) take \(l\) independent surface factors with the **same** circle motion and their own shears of the form (FS11). The crossing choices multiply at each stage. The restriction at the only recurrent circle point is the product of \(l\) zero-entropy surface maps. Add an identity circle if one more dimension is needed. This proves (FS3).

## 5. Consequences for scalar responses and the metric question

The covariance argument of [D3 in the readings note](readings.md) applies to any Frostman measure supported on the survivor set in (FS5). Thus when \(0<a<l\log\Lambda/(sd)\), the graph of the \(d\) consecutive Gaussian readings has dimension **strictly above \(d\)** almost surely, although the entropy in §§3–4 is zero. The same holds with the uniformly bounded rescaled coefficients of that note.

This also contradicts the smooth-test criterion (D4) if the underlying dynamics there is weakened to finite \(C^s\) regularity while the allowed tests remain smooth. Indeed take \(n_0>d\), and let \(\widetilde T\) be the smooth map obtained by keeping only the first pulse in (FS9) or (FS11). On every initial survivor the first \(d-1\) steps of the original and truncated dynamics coincide. Therefore \(g_j=\widetilde T^{\,j-1}\) are smooth test maps whose graph with the original scalar response contains the entire survivor graph just used. Likewise the exact phase-family metric comparison [P3](phase.md) transfers the excess dimension to a deterministic family of smooth phase functions.

For any Lipschitz system the discounted metric has the exact identity
\[
                \operatorname{Lip}_{D_a}T
                    =\min\{e^a,\operatorname{Lip}_\rho T\}.
\]
Indeed \(D_a(x,y)=\max(\rho(x,y),e^{-a}D_a(Tx,Ty))\). If \(\operatorname{Lip}_\rho T\le e^a\) then \(D_a=\rho\). Otherwise some pair has \(D_a(x,y)>\rho(x,y)\) and attains the factor \(e^a\). Thus in the examples (FS2) and (FS3) even the infimum of the Hausdorff-dimension times log-Lipschitz product over **all discounts of the original background metric** is at least \(l\log\Lambda/s>0\). Use (FS5) below the original log-Lipschitz constant and dimension \(d\) above it, since the original map has an expanding eigenvalue \(\Lambda\) at a fixed point.

In contrast, the torus maps in §3 are finite-to-one and their periodic point sets consist of the two fixed points. They satisfy both hypotheses of [Theorem T3](topological.md), which gives a different compatible metric with Hausdorff dimension \(d\) and Lipschitz constant at most \(e^a\) for every prescribed \(a>0\). Thus these **same maps** have \(\operatorname{HausLip}=0\). A bi-Lipschitz change of the original background metric would give only a bi-Lipschitz change of each discounted metric, preserving the excess dimension. The freedom to distort the background small scales is essential here.
