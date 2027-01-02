# Dimension rectangles with one heat clock and short records

The [dimension rectangle](dimension-rectangle.md) survives at **one arbitrary positive heat time** for the all-word placement minima, including the orthogonal twists. For the smooth dimension the information budget is different. In dimension four, among the rectangle experiments, a single positive-lag covariance matrix already identifies \(k\). Against arbitrary smooth competitors three readings at all gaps are insufficient for \(d=4\), even for competitors presenting a complete band. For the ordinary tick at time one, the exact minimum **consecutive binary or alphabet record length** forcing the smooth lower bound is
\[
\begin{array}{c|rrrr}
    k&1&2&3&4\\ \hline
    \text{consecutive ticks}&5&5&4&4 .
\end{array}                                                       \tag{DRa}
\]
Here a spanning alphabet is used at every tick. A record includes its marginals. In all four cases only four actual readings are needed when an unread middle tick is permitted.

## 1. Geometry and the twist

Take the height model with \(m=d-k+1,\ b=k-1\) from DR, where present. For \(m\ge2\) let \(U\in O(m)\) have no fixed unit vector. The quotient generator over the first translation has the identification
\[
             (x,y,t_1)\sim (x,Uy,t_1+2\pi).
\]
The action on the sphere factor is an isometry fixing the height. Even if \(U\) has infinite order, the lattice action is free and properly discontinuous by translation. The Haar law on a translation cell times round probability gives the quotient probability. On each finite harmonic degree, diagonalize \(U\) unitarily. A phase \(e^{2\pi i\alpha}\) gives translated Fourier frequencies in \(\mathbb Z\pm\alpha\) according to the pullback convention. On the degree-one space transverse to \(x\), no such phase equals one, so every one of these modes has energy strictly above one. This verifies the full cutoff at one for every stated twist; no uniform gap over a family of twists approaching the identity is implied.

The measured law in every case is the product of the round radial height law and the ordinary square torus law. The algebra of these variables is closed under the heat action and under the measured multiplications. Orthogonal polynomial degrees \(j\ge0\) and circle indices \(p\in\mathbb Z^b\) give energies
\[
                E(j,p)=j(j+m-1)/m+|p|^2.                         \tag{DRb}
\]
No hidden holonomy term remains in this subspace. The formula also applies to the deformed one-height model with \(b=0\), and to \(m=1\) if one uses cosine on a circle as the height. In the latter case a reflection twist removes the sine from the cutoff when \(b>0\). For \(k=d\) in DR the model instead has \(d\) circle pairs and no separate height.

The gradient identities of DR give rank \(1+b\) in the interior of the rectangle and prevent any increase under taking products and pairings. The meridian and circle velocities have one quadratic constraint at unit speed, with freely varying entries on an open patch, hence have measured frequency rank \(k-1\). At the height maximum the Hessian supplies a rank-\(m\) projection times \(-1/m\). The \(b\) independent angular gradients belong to its kernel by differentiation of the mixed identities. Thus the lower bound is \(m+b=d\). For the square torus the independent angular gradients alone give the dimension. The deformed height construction in [HQ14](horizontal-spectra.md) uses the original radial operator and volume and has the required simple first eigenline. These arguments check all entries of DR, subject to the indicated measurement conventions.

For \(m\ge2\) a lifted isometry of two twisted products preserves the distinct positive and zero Ricci eigenspaces. It is a product isometry since the two component maps are constant along the other factor. On the Euclidean component it must conjugate the period lattice to itself by a signed permutation. Conjugating the deck generators preserves the sphere generator up to inversion and orthogonal conjugacy. In the varying-angle example of DR this recovers the angle in \((0,\pi)\). The global nonisometry claim is therefore consistent with identical measured words.

## 2. One-time propagation

Take any one positive heat time \(t\), using all its positive integer gaps. The graph and positive-kernel upper constructions in DR still apply. For the two lower bounds use a common-elapsed-length selector. In one height factor multiplication by the height is tridiagonal in orthogonal degree and all upward coefficients are nonzero by the nonzero top polynomial term. Its energies have the quadratic form required in [the ladder selector](review-chain.md), with positive quadratic coefficient \(1/m\) and offset \((m-1)/2\). On a circle use the two quadratures and the common-length selector of the same reference. Thus on every factor one can select its constant exactly on the window of degrees or absolute indices through \(R\) by lists of length \(O(\sqrt R)\), **the same length for all terms within that factor**.

On the entire product use a selector of one factor with identities in the other factors at multiplication positions. Because the length is common, each other factor contributes the same power of its own heat in all terms. Compose once per factor. On the product window this gives exactly the constant projection, with total length \(O_k(\sqrt R)\) and positive heat padding. This step does not separate coinciding total energies and does not assume independent clocks on the factors.

Through \(R\) measured letter steps the column span from \(1\) has dimension \(\gtrsim R^k\). Indeed repeated height multiplication followed by heat creates consecutive radial polynomials of strictly increasing degree. The two circle letters generate the signed unit character shifts, each followed by a nonzero heat factor. Using total degree \(j+|p|_1\le R\) gives independent columns by the radial triangular calculation. The purely toral and purely radial endpoints use their own factors only. All intermediate supports stay within the product window of degree \(R\). Orthonormalize in growing depth. For the first \(R\)-depth columns \(A_i1\), each \(A_i^*A_j1\) lies in the \(2R\)-window. The selector \(S_{2R}\) therefore gives
\[
                           S_{2R} A_i^* A_j1=\delta_{ij}1 .
\]
The [directed alternating bound](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) gives \(n\ge k\) under (AC2). The [reversible row and packing proof](chain-cut.md), §7, uses only the common selector length \(o(R)\), the nested columns with the indicated growth, their positive padding and these equalities. It excludes \(n=k\) for reversible models without any stationary-tail assumption. Thus the single-clock minima are precisely \(k\) directed with (AC2) or the full cutoff, and \(k+1\) reversible. All statements here concern the all-word law; a finite block matching does not transfer these placement conclusions.

## 3. Two and three readings

In this and the next sections the sensor coordinates can be read via any fixed spanning likelihood alphabet: the required coordinate moments are obtained by multilinearity, with blanks implemented by marginalization. Competing sensor functions need not be calibrated in advance. Use the same time units on both sources.

**Within the rectangle family a single two-reading covariance matrix identifies \(k\).** All nonconstant centered coordinates have energy one, so the covariance at time \(t>0\) is \(e^{-t}\) times their Gram matrix. Its rank \(r\) on a spanning alphabet is \(2k-1\) for a height and \(k-1\) circles, and \(2k\) for a pure torus. Thus
\[
                             k=\lceil r/2\rceil .
\]
If the height is given in its geometric normalization, its variance \(1/(m+1)\) also gives \(d=m+k-1\). With an unknown common scale on the coordinates and at least one circle, the variance ratio of height to a circle coordinate is \(2/(m+1)\), so the common scale cancels. The pure torus has \(d=k\) within this family. These claims about two readings require the stated family information. Without amplitude calibration a height can be rescaled to match a different dimension.

**Against arbitrary smooth competitors in dimension four, three readings fail for every \(k\).** All centered third-order moments at any positive gaps vanish, since a simultaneous sign flip preserves the law, or just by moving the two exterior heat steps onto the eigenfunctions and using the zero simultaneous triple products. Therefore only means and the Gram matrix matter through order three. Each of the following comparisons can even have a complete band on the other side.

* For \(k=1,2,3\) replace \(m=5-k\) by \(m-1\), scaling the new height by \(\sqrt{m/(m+1)}\) to retain its original variance. At \(k=1\) use the deformed three-sphere. At \(k=2\) use the two-sphere twist over the circle. At \(k=3\) use the reflection twist over two circle coordinates on a first circle with height \(\cos r\): the reflection \(r\mapsto-r\) forces the sine to carry a half-integral translation frequency, just as in §1. These competitors all have smooth dimension three and the corresponding observed coordinates still span their complete cutoff through one.
* For \(k=4\) use a flat three-torus whose dual is
\[
      3^{-1/2}\{(p,q,r)\in\mathbb Z^3:p\equiv q\equiv r\pmod2\}.
\]
Its shortest vectors are exactly the eight sign triples divided by \(\sqrt3\), so the four cosine-sine pairs are its complete first band. They have the required Gram matrix and no three of the vectors sum to zero by parity. This competitor changes even the observed differential rank, from four to three.

In all cases the new coordinate image lies inside the original range for the affine likelihood formulas. Thus there is no sign or probability restriction on these counterexamples. The same three-dimensional torus times additional square circles works for every pure square torus dimension \(d\ge4\).

**Least smooth dimension of the truncated data.** Without requiring the comparison band complete, in dimension four the least possible smooth dimension matching all order-two or all order-three data is one for \(k=1\), two for \(k=2,3,4\). For the upper bounds, a single cosine scaled to variance \(1/5\) suffices for \(k=1\). In dimension two use four available Fourier axes represented by
\((1,8),(1,-8),(8,1),(8,-1)\)
on a square torus scaled to assign energy one to squared length \(65\). Use one distinct axis per circle pair and, when needed, one more axis for a height with cosine amplitude \(\sqrt{2/(m+1)}\). Every vector has odd coordinate sum so triple products vanish. For the lower bound a nonzero covariance excludes dimension zero. On a connected closed one-manifold each positive Laplace energy has multiplicity two. The common positive-lag covariance at all integer gaps forces the entire centered coordinate span into one energy by positive moment uniqueness, excluding the circle when \(r>2\). This last conclusion concerns the whole two-reading sequence, not one covariance matrix alone.

## 4. Four consecutive readings already settle the torus directions

Fix any tick \(t>0\) and put \(K=e^{-tL}\). A record of four consecutive ticks supplies the means and two-point moments at lags \(t,2t,3t\). On any smooth heat competitor each centered coordinate is again an energy-one eigenfunction, by testing its spectral measure with
\(z(z-e^{-t})^2\)
and using injectivity of heat. Its variance and all simultaneous pair means are known by dividing the lag-one covariances by \(e^{-t}\). All subsequent formulas refer to these corresponding competitor coordinates.

For any four energy-one linear combinations \(u,v,w,z\), their consecutive expectation equals
\[
                       e^{-2t}\int (uv)\,K(wz)\,d\mu.             \tag{DRc}
\]
This is just self-adjointness on the two exterior factors; use complex multilinearity when needed. Thus we can test every polynomial of degree two formed from centered coordinates against another such polynomial across a single heat step. In particular \(R_i=c_i^2+s_i^2-1\) satisfies \(\langle R_i,K R_i\rangle=0\). Positivity and injectivity force \(R_i=0\) identically.

Write \(z_i=c_i+\mathrm i s_i=e^{\mathrm i\phi_i}\), using local angles. The eigenfunction equation gives \(|\nabla\phi_i|=1\) and \(L\phi_i=0\) by its real and imaginary parts. For distinct circle indices, the functions \(z_i z_j,z_i\overline z_j\) have norm one and lag-\(t\) autocorrelation \(e^{-2t}\), known by (DRc). Their mean spectral energies are \(2\pm2\int\Gamma(\phi_i,\phi_j)\). Both means are at least two by Jensen's inequality for \(e^{-t\lambda}\). Since their sum is four, equality holds for each. Strict convexity makes both functions pure energy two. The product rule now gives \(\Gamma(\phi_i,\phi_j)=0\) pointwise. In particular the circle components by themselves already force their full number of independent gradients and the entire square-torus heat law, by the generator on all characters and stationarity.

When a height is present put \(v=\int x^2=1/(m+1)\). The function \(xz_i\) has squared norm \(v\) and its energy form is
\[
        \int|\nabla(x z_i)|^2=\int|\nabla x|^2+\int x^2=2v.
\]
There is no real cross term. Its autocorrelation is \(v e^{-2t}\) by (DRc). The same strict Jensen argument makes it an energy-two function. Thus \(\Gamma(x,\phi_i)=0\) pointwise for all \(i\).

### The last missing direction when \(m=2\)

The \(b\) orthonormal gradients \(X_i=\nabla\phi_i\) together with \(dx\ne0\) somewhere force dimension at least \(b+1\). Suppose equality holds. Locally complete the \(X_i\) by a unit normal \(V\). We have \(\nabla_{X_i}X_i=0\) by the unit gradient equation. Therefore \(\operatorname{Hess}x(X_i,X_i)=0\), and \(\operatorname{Hess}\phi_j(X_i,X_i)=0\) because \(X_i\phi_j\) is constant. Taking traces yields
\[
              \operatorname{Hess} x(V,V)=-x,\qquad
              \operatorname{Hess}\phi_i(V,V)=0 .
\]
Differentiating \(X_i x=0\) in direction \(V\) now gives \(\operatorname{Hess}x(X_i,V)=0\), since \(\nabla x\) is parallel to \(V\). Consequently \(|\nabla x|^2+x^2\) is constant, with integral \(2v\). The centered square \(Z=x^2-v\) then has energy four.

For any energy-one real function \(x\), integration by parts gives
\[
      \langle Z,(L-4/3)Z\rangle=\tfrac43 v^2.                     \tag{DRd}
\]
Indeed \(4\int x^2|\nabla x|^2=(4/3)\int x^4\). If the centered square has energy \(c\) its lag-\(t\) autocorrelation divided by \(v^2\) is therefore \(\frac{4}{3c-4}e^{-ct}\). For the supposed dimension \(b+1\) this is \(\frac12e^{-4t}\), whereas \(m=2\) gives \(c=3\) and \(\frac45e^{-3t}\). The discrepancy is visible in (DRc). Thus dimension at least \(b+2\) is forced when \(m=2\), including \(d=4,k=3\). In the pure four-torus case the four angular gradients alone already suffice.

## 5. One skipped tick recovers the radial square

Only one additional scalar four-reading pattern is needed for all \(m\), namely the four heights with gaps \(t,2t,t\). This gives \(\langle Z,K^2 Z\rangle\) in addition to \(\langle Z,K Z\rangle\). Let \(c=2+2/m\), the reference energy of \(Z\). For the unknown spectral measure of \(Z\), whose unweighted mass has not been assumed known, consider
\[
       H(E)=s+\alpha-(1+2\alpha)e^{-s}+(1+\alpha)e^{-2s},
        \quad s=t(E-c),\qquad \alpha=t(c-4/3)>0 .
\]
It is nonnegative and vanishes only at \(E=c\). Indeed \(H(c)=0\) and the derivative in \(s\) is
\[
                      (1-e^{-s})(1+2(1+\alpha)e^{-s}).
\]
Its integral is determined: the linear-plus-constant part is \(t(E-4/3)\), available by (DRd), and the other two parts use the two measured lags. The reference integral vanishes. Hence the competitor square has the single energy \(c\), and
\[
              \Gamma(x,x)=x^2-\tfrac12 Lx^2=(1-x^2)/m .
\]
This principle uses the ordinary heat diffusion identity (DRd), not positivity of an arbitrary discrete generator.

The positive maximum of \(x\) must now equal one. Section 1's Hessian argument applies, giving dimension at least \(m+b\). The generator action on powers of \(x\) times circle characters is identical to the reference by the established gradient identities. Its finite-dimensional triangular restrictions determine every heat word. Stationarity determines every such mean inductively, using diagonal \(j(j+m-1)/m+|p|^2\), positive except at the unit. Therefore the two four-reading patterns, together with the indicated marginals, force the **whole** measured law. The same argument works at every fixed \(t>0\). A five-tick consecutive record contains both patterns.

### Why the skipped tick is needed when \(m\ge3\)

Set \(l=\lfloor(m+1)/2\rfloor<m\). Use a square \(l\)-torus with independent real unit-variance eigenfunctions \(U_i=\sqrt2\cos\theta_i\) and take
\[
            \widetilde x=\sqrt v\sum_{i=1}^l\sqrt{a_i}\,U_i,\qquad
                    a_i\ge0,\quad\sum_i a_i=1 .
\]
Its absolute value is at most \(\sqrt{2vl}\le1\), so the original positive likelihood formulas remain valid. The mean is zero, the variance \(v\), the energy one, and its centered third moments vanish. The centered square decomposes into energy-four individual squares and energy-two cross terms. Orthogonality gives
\[
 \frac{\langle\widetilde x^2-v,K(\widetilde x^2-v)\rangle}{v^2}
       =\tfrac12 e^{-4t}\sum_i a_i^2
                         +2e^{-2t}\big(1-\sum_i a_i^2\big).
\]
For a single active coefficient this is below the target
\(\frac{2m}{m+3}e^{-(2+2/m)t}\) by (DRd). For equal coefficients it is above. Indeed \(2(1-1/l)\ge 2m/(m+3)\) for \(m=3\) and \(m\ge5\). For \(m=4\) divide by \(e^{-2t}\) and put \(z=e^{-t/2}\in(0,1)\); then \(1+z^4/4>8z/7\) since the difference is decreasing through \(z=1\) and remains positive there. Choose the coefficients continuously between the two extremes.

The resulting height process has exactly the same four consecutive moments and all their marginals, at this fixed tick. In particular the fourfold match is precisely (DRc) by the variance and the matched centered-square correlation. Take its independent product with the \(b\) original circle processes. All joint moments at those four ticks are unchanged by independence and multilinearity, in smooth dimension \(l+b<m+b\). These last competitors need not realize the full cutoff, consistent with the definition of minimum smooth dimension in DR. This proves the two lower bounds of five ticks in (DRa). It also proves that the entire table (DRa) holds for every positive tick \(t\), with the comparison allowed to depend on that tick.

The clock length counts here concern exact laws of observation strings, not statistical identification from a single realized path. They do not alter the separate all-word rank-two hidden placement question.

## 6. The four-tick counterexamples can themselves use complete bands

For the two entries of (DRa) equal to five one can strengthen §5: even restricting competitors to a complete first band does not change the threshold. We give the construction for \(m=3,4\) and an arbitrary fixed \(t>0\).

On the square two-torus use the conformal metric
\[
 \begin{split}
      g_{\delta,u}&=(1+\delta H_u)(dx^2+dy^2),\\
      H_u&=2u\cos(2x)+2(1-u)\cos(2y)
                           +2\sqrt{u(1-u)}\cos x\cos y,
                    \qquad 0\le u\le 1/2 .
 \end{split}
\]
The density relative to flat probability is \(\rho_{\delta,u}=1+\delta H_u\); its integral is one. Write \(L_0\) for the flat nonnegative Laplacian. In these coordinates the positive generator is \(\rho_{\delta,u}^{-1}L_0\). For every sufficiently small fixed \(\delta>0\) its first positive eigenvalue \(\lambda_{\delta,u}\) is simple, uniformly over this interval, and a normalized first eigenfunction \(\psi_{\delta,u}\) with suitable sign approaches
\[
                 \psi_{0,u}=\sqrt{2u}\cos x+
                                     \sqrt{2(1-u)}\cos y
\]
uniformly in \(C^2\) as \(\delta\to0\).

Here are details of this splitting. Let \(E\) be the original four-dimensional first eigenspace. In the normalized two-cosine and two-sine bases the compression of \(H_u\) to \(E\) has blocks
\[
 \begin{pmatrix}u&\sqrt{u(1-u)}\\\sqrt{u(1-u)}&1-u\end{pmatrix},
               \qquad \operatorname{diag}(-u,-(1-u)).
\]
Its largest eigenvalue is one, simple, with eigenvector \(\psi_{0,u}\). This vector has zero mean even for the perturbed density by oddness under \((x,y)\mapsto(x+\pi,y+\pi)\). Its Rayleigh quotient gives
\(\lambda_{\delta,u}\le (1+\delta)^{-1}\).
For any sequence \(\delta\downarrow0,\ u\to u_*\), uniform equivalence of densities and min–max give \(\lambda_{\delta,u}\to1\). The normalized first eigenfunctions have smoothly convergent subsequences by the equation \(L_0\psi=\lambda\rho\psi\) and successive flat Sobolev estimates. Their limits lie in \(E\). Project that equation to \(E\) to obtain
\[
            P_E(H_u\psi)
               =\frac{\lambda_{\delta,u}^{-1}-1}{\delta} P_E\psi .
\]
The scalar on the right is at least one and bounded along a convergent subsequence since the limit has norm one in \(E\). The limit must therefore be on the simple top line just computed. Two orthogonal first modes would contradict this. Compactness gives the uniform assertions, and the same argument at fixed small \(\delta\), with the sign chosen by positive overlap with \(\psi_{0,u}\), gives continuity in \(u\). The simultaneous half-translation acts by minus one on this first eigenline since it preserves the metric and has that sign on the comparison vector.

Multiply the metric by \(\lambda_{\delta,u}\) to restore first energy one. Use the new height \(\sqrt v\,\psi_{\delta,u}\) with \(v=1/(m+1)\). The centered third moments vanish. The lag-\(t\) autocorrelation of its centered square is continuous in \(u\) and tends uniformly as \(\delta\downarrow0\) to the two-cosine expression of §5. For instance use the integral difference formula for two heat semigroups on a fixed smooth input. The generator difference is a uniformly small coefficient times \(L_0\); the heat evolution of that input under the limiting operator stays bounded in the graph norm through the fixed interval. The varying inputs and densities converge smoothly. This proves the asserted continuity along every convergent parameter sequence.

The strict inequalities in §5 hold at some \(u=0\) and \(u=u_+<1/2\) sufficiently near \(1/2\). On the whole interval \([0,u_+]\), the limiting height has sup norm strictly below one since \(m\ge3\) and the weights are unequal. These inequalities persist for small positive \(\delta\). The intermediate value theorem now supplies a parameter giving the exact fourth match, with the height still in the allowed range. Taking the product with the \(b\) unchanged circles gives a complete first band in dimension \(2+b\), smaller than \(m+b\) in both cases. All four-tick joint laws still agree. Thus (DRa) is sharp even when both sides are required to have the specified complete first band.
