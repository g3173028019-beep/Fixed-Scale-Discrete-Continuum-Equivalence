# A sharp spectral bound on rooted growth with a positive probability floor

Let a countably infinite connected graph support a reversible stochastic transition \(P\) with positive stationary probability \(\pi\). Use the graph of actual positive off-diagonal transitions and one edge as the distance unit. Write \(S_k(x)\), \(B_k(x)\) for its spheres and balls. Assume every positive off-diagonal probability is at least \(\alpha>0\). This implies bounded degree and makes the graph locally finite. All roots have the same exponential limsup
\[
    \rho=\limsup_{k\to\infty}|B_k(x)|^{1/k}
         =\limsup_{k\to\infty}|S_k(x)|^{1/k}.
\]
Indeed changing the root changes radii by a constant, and summation over smaller radii preserves the limsup because all large spheres are nonempty. This is the rooted growth, not necessarily the uniform supremum over moving centers.

**Theorem GF.** Suppose all but a finite-dimensional spectral subspace of \(P\) is supported on an interval \([\ell,\theta]\), \(-1\le\ell<\theta<1\). Then
\[
               \boxed{\alpha\rho\le
                \frac{(\sqrt{1-\ell}-\sqrt{1-\theta})^2}{4}} .
                                                            \tag{GF1}
\]
In particular for a positive semidefinite step with only finitely many modes above \(\theta\),
\[
       \alpha\rho<\tfrac14,\qquad
       \theta\ge4\sqrt{\alpha\rho}\,(1-\sqrt{\alpha\rho}).
                                                            \tag{GF2}
\]
For an absolute complementary bound \(\theta\) take \(\ell=-\theta\) to obtain \(\alpha\rho<1/2\) and \(\theta\ge 2\sqrt{\alpha\rho(1-\alpha\rho)}\). The two bounds are sharp among reversible chains under their respective spectral hypotheses, for every integer growth base \(p\ge2\). The extremizers below concern that comparison class. They are not asserted to realize a prescribed smooth record.

## 1. Filtering the stationary mass and the outer sphere

Put \(c=(\theta-\ell)/4\), \(z(t)=(2t-\theta-\ell)/(\theta-\ell)\) and
\[
             q=z(1)-\sqrt{z(1)^2-1}
               =\frac{\sqrt{1-\ell}-\sqrt{1-\theta}}
                       {\sqrt{1-\ell}+\sqrt{1-\theta}}\in(0,1).
\]
Write \(T_n\) for the Chebyshev polynomial with \(T_n(\cos u)=\cos(nu)\). Its leading coefficient for \(n\ge1\) is \(2^{n-1}\), its norm on \([-1,1]\) is one and \(T_n(z(1))=(q^{-n}+q^n)/2\), all from the two-term recurrence.

The unit eigenvalue is simple by connectedness and the reversible Dirichlet form. Let \(F\) be the monic polynomial vanishing at the finitely many distinct spectral points outside \([\ell,\theta]\) other than 1, each once, with the empty product allowed. For all large \(k\), set \(n=k-1-\deg F\). Then
\[
     p_{k-1}(t)=
          \frac{F(t)T_n(z(t))}{F(1)T_n(z(1))}
\]
has value one at 1 and sup norm at most \(C q^k\) on the rest of the spectrum. Its degree is \(k-1\). The vector \(p_{k-1}(P)(\mathbf1_x/\pi_x)\) is supported on \(B_{k-1}(x)\), and its difference from 1 has squared norm at most \(C^2 q^{2k}/\pi_x\). In particular
\[
                    \pi(S_k(x))\le C^2 q^{2k}/\pi_x .
                                                            \tag{GF3}
\]
The tail estimate alone does not yield the sharp positive semidefinite bound.

For the second polynomial let \(G(t)=(t-1)F(t)\), \(a=k-\deg G\ge1\). The polynomial
\[
                   Q_k(t)=G(t)\,2c^a T_a(z(t))
\]
is monic of degree \(k\) and satisfies \(\|Q_k(P)\|\le C' c^k\) by the spectral assumption. For \(y\in S_k(x)\), every smaller power of \(P\) vanishes at \((x,y)\), hence
\[
              Q_k(P)_{xy}=P^k(x,y)\ge \alpha^k.
\]
The last inequality uses only one shortest path. In the orthonormal coordinate basis \(\mathbf1_z/\sqrt{\pi_z}\) the corresponding symmetric entries are \(\sqrt{\pi_x/\pi_y}P^k(x,y)\). Therefore
\[
       \pi_x\alpha^{2k}\frac{|S_k(x)|^2}{\pi(S_k(x))}
          \ \le\ \pi_x\sum_{y\in S_k(x)}
                         \frac{P^k(x,y)^2}{\pi_y}
          \ \le\ (C')^2 c^{2k}.
                                                            \tag{GF4}
\]
The first inequality is Cauchy–Schwarz. Combining (GF3) and (GF4) gives the finite bound
\[
                  |S_k(x)|\le\frac{CC'}{\pi_x}(cq/\alpha)^k .
                                                            \tag{GF5}
\]
Taking the limsup at a fixed \(x\) gives (GF1) since \(cq=(\sqrt{1-\ell}-\sqrt{1-\theta})^2/4\). This proves the theorem's inequalities. The bound also applies with the actual lower and upper endpoints of the essential spectrum, by first slightly enlarging the interval and then taking its bounds back to the endpoints. If the essential spectrum were a singleton below 1, the same argument would exclude every infinite connected chain with a positive probability floor.

## 2. Exact sharpness for unrestricted chains

Use the rooted tree with \(p\) children per vertex. At each nonroot vertex move to each child with probability \(\alpha\), to the parent with probability \(b\), and hold with probability \(h=1-p\alpha-b\). At the root add the missing parent probability to the hold. Assume \(0<p\alpha<b,\ h\ge0\). The stationary probability per vertex of depth \(k\) is
\[
              (1-p\alpha/b)(\alpha/b)^k .
\]
Detailed balance is immediate. In counting coordinates the transition is \(hI+\sqrt{p\alpha b}\,(V+V^*)+b e_o e_o^*\), where \(V\) copies a parent's coordinate to all its children divided by \(\sqrt p\), with value zero at the root \(o\). This \(V\) is an isometry. The form is at least \((h-2\sqrt{p\alpha b})I\). It is at most \((h+2\sqrt{p\alpha b})I\) on vectors vanishing at the root, hence also on the orthogonal complement of the stationary vector. For the latter implication, if the bound failed one could combine a violating vector with the stationary vector to obtain a violating vector vanishing at the root. The stationary eigenvalue 1 is strictly larger since \(b>p\alpha\).

With \(\ell=h-2\sqrt{p\alpha b}\), \(\theta=h+2\sqrt{p\alpha b}\) we have
\[
                   1-\ell=(\sqrt b+\sqrt{p\alpha})^2,\qquad
                   1-\theta=(\sqrt b-\sqrt{p\alpha})^2 .
\]
Both the rooted and uniform exponential bases are \(p\), and equality holds in (GF1). The endpoints cannot be improved even after deleting finitely many eigenvalues, by the inequality already proved or by normalized constant and alternating runs in the radial counting coordinates far out on the tree.

For (GF2) take \(x=p\alpha\in(0,1/4)\), \(b=(1-\sqrt x)^2,\ h=2\sqrt x(1-\sqrt x)\). Then \(\ell=0\), \(\theta=4\sqrt x(1-\sqrt x)\), and even the holding probabilities are at least \(\alpha\). For the absolute complementary bound use \(h=0,\ b=1-p\alpha,\ 0<p\alpha<1/2\). The nonroot holding probabilities in this second example vanish. All nonzero probabilities have a common lower bound. The examples remain at any chosen positive edge spacing.

## 3. Application to generic smooth records

On the residual smooth class of [EA](../dimensions_20261227/generic_algebra.md) and [CP](../dimensions_20261227/curvature_surface.md), take the unit and \(p-1\) independent nonconstant eigenprobes at a single positive time, \(p\ge2\). The rank argument gives at least \((p^k+p)/2\) sites at exact wait \(k\) from each start. Indeed the adjoint row operations \(M_{f_i}K\) take an evaluation row into the neighboring row span, and the heat-range independence gives the rank recurrence of CP §6. In particular every rooted base is at least \(p\).

For a complete positive semidefinite comparison through \(\Lambda\) at time \(\tau\), take \(\theta=e^{-\tau\Lambda}\) in (GF2). A positive move floor must satisfy
\[
                 \alpha\le
        \frac{(1-\sqrt{1-e^{-\tau\Lambda}})^2}{4p}.
                                                            \tag{GF6}
\]
One may replace the upper endpoint by any smaller bound valid after removing finitely many modes. If only an upper gap below 1 is known, use (GF1) with \(\ell=-1\) and the given upper bound. The proof uses neither a minimum degree assumption nor a lower bound on holding. In particular the common positive floor in [Theorem D](degree.md) cannot be chosen independently of the heat cutoff at growing \(\tau\Lambda\).

The uniform-in-center exponential growth rate of a graph can exceed the limsup at a fixed root. The factor \(1/\pi_x\) in (GF5) prevents claiming the same universal upper estimate for moving centers. The smooth lower bound applies to every root, so this distinction does not affect (GF6).
