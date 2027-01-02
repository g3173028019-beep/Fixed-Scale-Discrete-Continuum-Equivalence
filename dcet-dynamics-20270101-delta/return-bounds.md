# Heat returns with no countable fibers

The [heat return argument](heat-return.md) uses a supremum over probabilities obtained by weighting the observation. The compactness proof is valid for time-dependent maximizers, since every subsequential weak limit also gives weak convergence of the product measures. The same argument yields three refinements.

## 1. Full smooth dimension even when every level is large

**Theorem HB.** For every \(d\ge2\) a scalar trigonometric polynomial on the square \(d\)-torus has all its nonempty fibers of covering dimension at least \(d-1\), yet its complete binary heat law forces smooth dimension \(d\). The maximum in (HD2) is one.

Use \(x\in\mathbb T,\ y\in\mathbb T^{d-1}\). Choose an integer \(N\ge1\) with \(2N+1>d\), and set
\[
 \begin{split}
 A(x,y)&=(1-\cos x)^N+\sum_i(1-\cos y_i)^N,\\
 F(x,y)&=\sin x\big((\sin x)^{2N}+\epsilon A(x,y)\cos^2 x\big),
              \qquad 0<\epsilon<1/\max A .
 \end{split}
\]
The bracket is at most one since \(\sin^{2N} x\le\sin^2 x\). For every \(y\) the function ranges between \(-1\) and one at the same two extremal values of \(x\). At a nonzero interior level choose \(y_1\notin\{0,\pi\}\) and an \(x\) attaining the level. Then \(\sin x\cos x\ne0\). The derivative in \(y_1\) is nonzero, so the fiber has a smooth patch of dimension \(d-1\). The zero level consists of two tori \(x=0,\pi\), and both extremal levels contain an entire torus as well.

The only singular point at level zero is the origin. The bracket is positive on \(x=\pi\), and on \(x=0\) except at \(y=0\). At the origin \(|F(x,y)|\le C|(x,y)|^{2N+1}\). Take a continuous bump of \(F/\delta\) between zero and one, equal to one on \([-1/2,1/2]\) and zero outside \((-1,1)\). Its integral is at least \(c\delta^{d/(2N+1)}\) by the small ball at the origin. Outside any fixed neighborhood of the origin its integral is \(O(\delta)\) by a finite covering of the remaining zero level by regular charts. Normalization gives weak convergence to the unit atom at the origin. Apply (HD2) to the binary probabilities \(1/2\pm F/4\). No assertion about the rank of the iterated gradient algebra is needed.

## 2. The sharp return coefficient for a compact isometry action

Let a compact Lie group \(G\) act isometrically on \(M\), and suppose the continuous tuple \(F\) identifies precisely its orbits. Write \(k=\min_x\dim Gx\) and \(V_k\) for the smallest induced \(k\)-volume of a \(k\)-dimensional orbit, using counting measure at \(k=0\). Then
\[
  \lim_{t\downarrow0}(4\pi t)^{(d-k)/2}B_F(t)
                    =\operatorname{vol}(M)/V_k .                 \tag{HB1}
\]
Thus the intrinsic exponent is \(d-k\), including actions with no finite orbit.

Write \(\sigma_x\) for normalized invariant measure on \(Gx\). Then
\[
            B_F(t)=\max_{x\in M}\int K_t(x,y)\,d\sigma_x(y).
\]
Every admissible measure is a mixture of orbit probabilities by group averaging, and its energy is at most the largest of theirs by convexity of the squared norm after the half step. Every orbit probability is a weak limit of observed bumps at its value, by compactness and uniqueness of the invariant probability on one orbit. Invariance reduces the double energy of that probability to the displayed integral.

For a fixed orbit \(O=Gx\) of dimension \(j\), the local parametrix gives
\[
             \int K_t(x,y)\,d\sigma_x(y)
       \sim \frac{\operatorname{vol}(M)}
                   {(4\pi t)^{(d-j)/2}\operatorname{vol}_j(O)} .
\]
In normal coordinates the volume element on the embedded orbit scales by \(t^{j/2}\) under the substitution by \(\sqrt t\) times a tangent variable. The Gaussian integral gives \((4\pi)^{j/2}\). This supplies the lower bound at minimum-dimensional orbits.

For the uniform upper bound take \(t_n\downarrow0\) and maximizers \(x_n\to x\) after extraction. All of \(Gx_n\) is within distance \(d_M(x_n,x)\) of \(O\), so nearest-point projection \(p\) onto \(O\) is eventually smooth there and equivariant. It sends \(\sigma_{x_n}\) to \(\sigma_x\). Moreover
\[
 d_M(p x_n,p y)\le(1+o(1))d_M(x_n,y)
\]
uniformly when \(y\in Gx_n\) and \(d_M(x_n,y)\le t_n^{1/3}\). Indeed the minimizing segment stays in a shrinking tube and \(dp\) on \(O\) is orthogonal projection.

Away from this small ball the kernel contributes less than any power of \(t_n\) by the Gaussian parametrix with arbitrarily high uniform remainder as in HD. Inside, the leading amplitude tends uniformly to one. Bound the Gaussian by the projected Gaussian with time \((1+o(1))t_n\), adjusting the prefactor by \(1+o(1)\), then integrate on \(O\). Its center \(p x_n\in O\) has the same orbit integral as \(x\). The fixed-orbit calculation gives the same upper coefficient as for \(O\). If \(j>k\) this would vanish at the required normalization, contradicting the lower bound. Thus \(j=k\), and its coefficient dominates that of every other \(k\)-orbit. This proves attainment of \(V_k\) and (HB1).

For example, a product \(M=B\times G\) measured by a tuple embedding \(B\), with the group acting transitively by isometries on the other factor, attains the dimension bound \(d-k\) by the base heat process.

## 3. Equal volumes and a dense singleton set

Suppose the points \(x\) with \(F^{-1}(F(x))=\{x\}\) are dense in \(M\). Any smooth realization of the same law in the same dimension has volume at least that of \(M\), by HD. In case of equality the realizations are isometric by an isometry intertwining their measured tuples.

Indeed normalize bumps around each singleton value. In the competitor any subsequential weak limit \(\sigma\) of these probabilities has energy \(K_t(x,x)\) at every positive time by equality of the two-block laws. The fixed-measure limit in HD gives \(\sum_y\sigma\{y\}^2=1\), so it is one atom. Cross-testing two bump sequences gives the same diagonal value, impossible for distinct limiting atoms by the off-diagonal limit in HD. Write \(j(x)\) for this point. At distinct singleton values the same cross-test gives
\[
                 K'_t(j(x),j(z))=K_t(x,z)
\]
for all positive \(t\). [Varadhan’s short-time distance formula](https://www.math.uni-bielefeld.de/~grigor/cornell-lect.pdf#page=6) gives equality of distances, since a constant volume normalization does not change the limit of minus four times time times the log kernel. The extension from the dense set is an isometric embedding of compact connected manifolds of the same dimension. It is onto by invariance of domain, and the measured tuples intertwine by continuity.
