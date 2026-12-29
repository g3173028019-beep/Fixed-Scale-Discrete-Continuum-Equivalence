# A quantitative test for fractional transition steps

The obstruction in [Chapter 8](generator.md) excludes a positive reversible continuous-time interpolation. There is a finite, directly measurable restriction on individual roots. In particular it can be tested without evaluating a derivative at time zero.

## 1. Finite site count

Let \(f\) be a real smooth probe of unit \(L^2\) norm and positive eigenvalue \(\lambda\) on a closed connected manifold. Use normalized volume. Write \(\sigma\) for the spectral measure of \(f^2\) in the positive Laplacian, including its constant component. Put
\[
 m_4=\int f^4,\qquad C_f=3\int u^2\,d\sigma(u)=3\|\Delta f^2\|_2^2 .
\]
The second moment of this spectral measure is finite by smoothness. A discrete model has a self-adjoint nonnegative stochastic transition \(P\), bounded unit probe \(g\) and \(P g=e^{-\tau\lambda}g\). Suppose all central gaps of its four-point correlation agree with those of \(f\), including the static \(m_4\). The multiplier distribution of \(g^2\) is then the image of \(\sigma\) by \(u\mapsto e^{-\tau u}\). This includes the case of a kernel on other functions. If \(f^2\) has \(h\) visible levels, the finite central waits from 0 through \(2h\) already force the distribution by J2.

**Theorem J3.** Suppose the principal root \(P^{1/n}\) is stochastic, \(s=\tau/n>0\), and \(s\lambda\le1\). Then the number \(N\) of distinct values of \(g\) must satisfy
\[
            N\ge\frac1{\sqrt{C_f}}\sqrt{\frac{\lambda}{s}} .
\]
Consequently no such root on a model with \(N\) values exists at an integer
\[
                 n>\max\{\tau\lambda,\ C_f N^2\tau/\lambda\}.
\]
No injectivity or lower mass bound is assumed.

**Proof.** In one stationary step of \(P^{1/n}\) write \(D=g(Y)-g(X)\). By spectral calculus and the measure identity,
\[
 \mathbb E D^2=2(1-e^{-s\lambda})\ge s\lambda,\qquad
 \mathbb E|\mathbb E(D\mid X)|\le 1-e^{-s\lambda}\le s\lambda ,
\]
\[
 \mathbb E D^4=2m_4-8m_4 e^{-s\lambda}
                         +6\int e^{-su}\,d\sigma(u)\le C_f s^2 .
\]
For the last inequality use \(1-z\le e^{-z}\le1-z+z^2/2\) for \(z\ge0\). The linear terms cancel since \(\int u\,d\sigma=(4/3)\lambda m_4\). The second moment bound uses \(2(1-e^{-z})\ge z\) on \([0,1]\). For each value \(c\) use the convex 1-Lipschitz function \(|x-c|\). Stationarity and the supporting-line inequality away from \(c\) imply
\[
        \mathbb E[|D|\mathbf1_{\{g(X)=c\}}]
               \le\mathbb E|\mathbb E(D\mid X)|.
\]
Summing over values and using \((\mathbb E D^2)^{3/2}\le\mathbb E|D|\sqrt{\mathbb E D^4}\) proves the stated bound. Rearranging gives the excluded orders. \(\square\)

## 2. A finite bound even for countably many values

For any finite set \(B\) of possible values of \(g\), let \(\delta=\Pr(g\notin B)\). If \(\delta<\lambda^2/C_f\), then
\[
 s\ \ge\ \frac{(\lambda-\sqrt{C_f\delta})^3}
                    {|B|^2\lambda^2 C_f}
 \qquad\text{whenever }s\lambda\le1 .
\]
Indeed Cauchy–Schwarz bounds the contribution to \(\mathbb E D^2\) from outside \(B\) by \(s\sqrt{C_f\delta}\). On \(B\) apply the previous interpolation and supporting-line estimate. Every countable probability law has a finite set of sufficiently large mass, so this excludes all sufficiently high principal roots with an explicit threshold.

The bound uses the number of probe values carrying substantial probability, not just the number of available sites. Its constants can be estimated from a finite spectral description of the square when available. For a circle coordinate \(f=\sqrt2\cos x\) at first eigenvalue \(\lambda\), the square is \(1+\cos 2x\), giving \(C_f=24\lambda^2\). A model with at most \(N\) probe values then cannot have a stochastic principal root for \(n>24N^2\tau\lambda\). This is an upper bound on possible root orders, without a sufficiency assertion.
