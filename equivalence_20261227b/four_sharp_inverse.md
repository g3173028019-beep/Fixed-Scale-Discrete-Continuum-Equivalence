# Prescribing the first square and exact four-observation dimensions on four-tori

Use the common mixed-time comparison of [FTS](five_mixed_four.md) with bounded probes and the entire discrete cutoff at every prescribed step.

## 1. Three exact thresholds with the same active energy count

**Theorem FSI.** For each \(s\in\{1,2,3\}\) there is a real analytic Riemannian four-torus with simple first positive eigenvalue and complete first band \(\operatorname{span}\{1,F\}\) such that the following hold.

* The number of distinct energies through \(E\) occurring in \(F^2\) is comparable to \(E^{3/2}\).
* The positive norms of the energy projections of \(F^2\), in decreasing order, satisfy
\[
                   c e^{-C j^{1/s}}\le w_j^*
                                         \le C e^{-c j^{1/s}} .  \tag{I1}
\]
* Through four observations at fixed positive spacing, the exact minimum is \(n=s\) for every finite list of heat times of rational rank \(r\ge s\). The same minimum holds for every infinite set of distinct times in a compact interval of positive times, requiring one common realization and a uniform jump bound.

Thus even a simple complete first band with order \(E^{3/2}\) different active energies on a smooth four-manifold can have exact minimum two at rank two or exact minimum one at that same rank. At rank at least three all three minima can occur with the same activation exponent. The cutoff here need not separate the four-torus. A separate point-embedding example attaining three at rank at least three is in [FS3](four_sharp_examples.md).

The result follows by an analytic inverse argument for the scalar square on a weighted circle. It is important to prescribe the **nonlinear** coefficients themselves. A first derivative at the flat metric would not bound the higher corrections for a tail as small as \(\exp(-n^3)\).

## 2. The analytic coefficient map

Use the \(2\pi\)-periodic real variable \(x\), and normalized flat probability \(dx/(2\pi)\). Set
\[
  l(x)=\sum_{j\ge1} b_j\cos(2jx),\qquad
  \rho_l=e^{2l}/\int e^{2l},\qquad L_l=-\partial_x^2-2l'\partial_x .
\]
Integrals without a measure here use flat probability. Work on the even subspace, equivalently Neumann conditions on \([0,\pi]\). Denote the real normalized eigenfunctions by \(\phi_m\) and their energies by \(\mu_m\), beginning with the constant. Take signs continuously from \(e_0=1,\ e_m=\sqrt2\cos(mx)\) at the flat metric. Write \(f=\phi_1\). For small \(l\) the even-sector levels stay simple. Translation by \(\pi\) commutes with this operator and acts by \((-1)^m\) on \(\phi_m\), by simplicity and continuity. In particular \(f^2\) has zero entries at all odd indices and
\[
                         c_m=\int f^2\phi_m\rho_l
\]
are its coefficients in the weighted modes.

Fix a sufficiently large positive \(b\), for example \(b=5\), and write \(W_j=(1+2j)^2 e^{bj}\). We claim the map
\[
       (b_j)_{j\ge1}\ \longmapsto\
              y_j=\frac{(2j)^2}{2\sqrt2}\,c_{2j},\qquad j\ge2        \tag{I2}
\]
is a local real analytic isomorphism at zero between the two weighted \(\ell^1(W_j)\) spaces on their respective index sets. The letter \(b\) denotes the fixed exponent and the \(b_j\)'s the varying input coordinates.

### Analyticity with no loss of exponential weight

Let \(\mathcal A_k\) be the Banach space with norm on ordinary exponential Fourier coefficients
\[
          \|v\|_{\mathcal A_k}=\sum_{n\in\mathbb Z}
              (1+|n|)^k e^{b|n|/2}|\widehat v(n)|,\qquad k\ge0 .
\]
These are algebras for pointwise multiplication, and differentiation maps \(\mathcal A_{k+1}\) to \(\mathcal A_k\). On even functions these norms are equivalent to the same weighted sums of normalized cosine coefficients. We use complexification near zero for the analytic estimates.

Multiplication by \(\sqrt{\rho_l}\) conjugates \(L_l\) to \(H_l=-\partial_x^2+V_l\) with \(V_l=l''+(l')^2\). In particular \(V_l\) is analytic in the input as a small element of \(\mathcal A_0\). Let \(P_m(l)\) be the spectral projection of \(H_l\) in the even sector on the circle \(|z-m^2|=1/3\). These projections exist uniformly for all \(m\ge0\) by a resolvent Neumann series. For real \(l\) they are orthogonal projections of rank one, and the corresponding vectors in flat space are \(\psi_m=P_m e_m/d_m^{1/2}\), \(d_m=\langle e_m,P_m e_m\rangle\). Here \(\langle\, ,\,\rangle\) uses the ordinary integral of the product, extended bilinearly when continuing complex inputs. The functions \(\phi_m=\rho_l^{-1/2}\psi_m\) give the asserted weighted normalization. The scalars \(d_m\) are uniformly close to one. Both \((d_m)\) and the spectral shifts \((\mu_m-m^2)\) are analytic in the bounded-sequence norm. For the latter integrate the resolvent times \(z-m^2\) on the same circle between the two \(e_m\)'s, then divide by \(d_m\). Uniform convergence follows from the common contour distance \(1/3\) to the free spectrum.

We give the operator estimate underlying the nonlinear inversion. The matrix
\[
                      B_{mk}=\langle e_m,P_m(l)e_k\rangle
\]
is analytic as an operator on the even \(\mathcal A_2\) coefficient space. For verification let \(\mathcal V_{aj}=\langle e_a,V_l e_j\rangle\) in the free even basis. The matrix \((e^{b|a-j|/2}|\mathcal V_{aj}|)\) has column sums bounded by \(C\|V_l\|_{\mathcal A_0}\), by the cosine product identity, including index zero. In the order-\(h\) term of the resolvent expansion of \(B_{mk}\), \(h\ge1\), each summand has a chain of \(h\) such entries, the initial denominator \(z-m^2\), the last \(z-k^2\), and \(h-1\) intermediate denominators. The initial one is canceled in magnitude by the contour radius. The intermediate inverses are bounded by 3. Uniformly on the contour the last inverse satisfies
\[
                  |z-k^2|^{-1}\le\frac{C}{1+|m-k|^2}.
\]
This absorbs the polynomial weight ratio \((1+m)^2/(1+k)^2\le(1+|m-k|)^2\). The exponential weight ratio is absorbed along the chain of differences. Consequently the operator norm of the entire order-\(h\) term is at most \(C(3C\|V_l\|_{\mathcal A_0})^h\), by summing nonnegative matrix products. This proves the claim by a normally convergent series of continuous homogeneous polynomials. Dividing the rows by \(\sqrt{d_m}\) proves analyticity of the transformation \(v\mapsto(\langle v,\psi_m\rangle)_m\) with the same weights.

The individual \(\psi_1\) is analytic with values in \(\mathcal A_2\), by the free resolvent mapping \(\mathcal A_0\) into \(\mathcal A_2\) on its fixed contour followed by the Neumann expansion. Thus \(f\) also depends analytically in \(\mathcal A_2\). The original equation \(f''=-2l'f'-\mu_1 f\) then puts \(f''\) analytically in \(\mathcal A_1\). Dividing by the squared Fourier frequencies away from zero gives \(f\in\mathcal A_3\) analytically. This gain is the reason to return to the original weighted equation.

For \(m\ge4\) the product identity gives
\[
          (\mu_m-2\mu_1)c_m=-2\langle\sqrt{\rho_l}(f')^2,\psi_m\rangle.
                                                                  \tag{I3}
\]
The right side belongs analytically to the even \(\mathcal A_2\) coefficient space by the matrix estimate and the algebra property. The sequence \(m^2/(\mu_m-2\mu_1)\) is bounded analytic there as a diagonal multiplier, using the bounded spectral shifts and the free denominators at \(m\ge4\). This proves the analyticity of (I2) between the specified spaces. The loss of two derivatives implicit in the perturbation of \(H_l\) has been accounted for both in the change of basis and in (I3).

## 3. The tridiagonal derivative and its inverse

At the flat weight \(c_m=0\) for all \(m\ge4\). For \(m=2j,\ j\ge2\), the derivative in the direction \(l=\sum_{j\ge1} b_j\cos(2jx)\) is
\[
      \dot c_m=2\sqrt2
         \left[-\frac{b_{j-1}}{m(m+2)}
                +\frac{2b_j}{m^2-4}
                -\frac{b_{j+1}}{m(m-2)}\right].                \tag{I4}
\]
Here is a direct calculation. For the direction \(\cos(kx)\), the variation of a mode with unnormalized initial value \(\cos(nx)\) solves the free equation shifted by \(n^2\), with forcing terms \(kn\cos((k-n)x)-kn\cos((k+n)x)\) and an energy derivative parallel to the original mode. Thus each nonparallel term is divided by its squared frequency minus \(n^2\). At resonance omit the parallel term. The normalization corrections are parallel to the initial mode and drop out of \(\dot c_m\) for \(m\ge4\) since \(c_m=0\) there. In units \(2\sqrt2\) the three contributions are
\[
\begin{array}{c|ccc}
     k &2f\dot f&\dot\phi_m&2\cos(kx)\text{ in the density}\\ \hline
     m-2 &-1/(2m)&-m/(4(m+2))&1/4\\
     m &\tfrac12(1/(m-2)-1/(m+2))&-1/2&1/2\\
     m+2 &1/(2m)&-m/(4(m-2))&1/4 .
\end{array}
\]
All other frequencies give zero by the product rule for cosines. Summation gives (I4). This includes \(m=4,\ k=2\) by omission of the resonant parallel term.

The derivative in (I2) is \(S+T\), with
\[
   (Sb)_j=-\frac{m}{m+2}b_{j-1},\qquad
   (Tb)_j=\frac{2m^2}{m^2-4} b_j-\frac{m}{m-2} b_{j+1},
                           \qquad m=2j,\ j\ge2.
\]
The shift \(S\) is a bounded isomorphism onto the output space, since consecutive weights have a bounded ratio and \(m/(m+2)\ge2/3\). In particular
\[
   \|S^{-1}\|\le\tfrac32 e^{-b},\qquad
   \|T\|\le 8/3+2 e^{-b}.
\]
With \(b=5\) the product is less than \(1/4\). The Neumann series proves invertibility. The analytic inverse function theorem on Banach spaces now proves the claim in Section 2.

Choose a target direction with \(y_2=-1\) and all other entries initially zero. The inverse derivative applied to this direction has positive first component. Indeed \(S^{-1}\) of the direction is \(3/2\) at input 1 and zero elsewhere, and the Neumann correction has norm at most a third of the leading norm. Perturb the target direction in a sufficiently small weighted norm by giving its entries \(j\ge3\) the nonzero values
\[
                             \epsilon_1 e^{-D j^{3/s}}
\]
for fixed \(D>b+1\) and small \(\epsilon_1>0\). This preserves positivity of the first inverse derivative component. For targets a sufficiently small positive multiple of this fixed direction, the exact inverse has \(b_1>0\) and depends analytically on that scalar multiple. All even coefficients at \(m=2j,\ j\ge2\), are exactly those specified by (I2), including their polynomial factor \(2\sqrt2/(2j)^2\). The coefficient \(c_2\) stays nonzero by its flat value \(1/\sqrt2\), and \(c_0=1\). Thus for the resulting weight
\[
                c e^{-C j^{3/s}}\le |c_{2j}|\le C e^{-c j^{3/s}}
                          \qquad(j\ge0).                         \tag{I5}
\]

## 4. Making the prescribed mode a simple first eigenfunction

On the whole weighted circle the flat first level splits into cosine and sine because each parity is invariant. In the log-density direction \(l=\sum b_j\cos(2jx)\), their two first variations at the flat weight are \(-2b_1\) and \(2b_1\). Indeed differentiate the energy Rayleigh quotient to obtain \(2\int l((u')^2-u^2)\) at the normalized free mode. The inverse curve above has strictly positive first derivative of its \(b_1\) coordinate. Hence for a sufficiently small positive target multiple the cosine branch \(f\) is the unique lowest positive eigenfunction. It is also the lowest eigenfunction on the sector antiperiodic under translation by \(\pi\). Require its energy to be in \((0.99,1.01)\), with the lowest positive energy of the period-\(\pi\) sector above \(3.9\). This holds by smallness and bounded perturbation of the conjugated circle operator.

Take three copies of this weighted circle in the first three coordinates of a four-torus with coordinates \(x_1,x_2,x_3,y\), each \(2\pi\)-periodic. Use the metric
\[
        \sum_{i=1}^3 a_i^{-1}\,dx_i^2+
              \delta^2 \exp\left(4\sum_{i=1}^3 l(x_i)\right)dy^2
                                                                  \tag{I6}
\]
with \(a_i\in[1,1.05]\) and \(\delta>0\) sufficiently small. Take the quotient by the four translations that add \(\pi\) to an even number of the first three coordinates. This free action preserves the metric. The quotient is a smooth real analytic four-torus because the group enlarges the period lattice by a finite index. There is no quotient boundary.

The nonzero \(y\)-frequency modes cost at least \(\delta^{-2}\min\exp(-4\sum_i l(x_i))\), which can be made greater than 5. At zero \(y\)-frequency the heat generator is \(\sum_i a_i L_l^{(i)}\) in the product weighted probability law, by direct use of the volume density in (I6). For invariant functions the quotient probability integral agrees with the original integral. Each product eigenfunction transforms under the three independent half-period translations by three signs. It survives the group projection exactly when all signs agree. These products give a complete eigenbasis on the invariant sector by the three commuting translations and the product eigenbasis. The all-positive sector has the constant and then energies above \(3.9\). The all-negative sector has the unique lowest vector
\[
                      F=f(x_1)f(x_2)f(x_3)
\]
of energy \((a_1+a_2+a_3)\mu_1\le 3.15\cdot 1.01<3.9\). Hence the entire first band is \(\operatorname{span}\{1,F\}\). Its volume normalization is one and \(F\) is a normalized eigenfunction with zero mean.

Choose the three \(a_i\)'s outside the countably many proper hyperplanes where two different sums \(\sum_i a_i\mu_{2j_i}\) coincide. This is possible since the even-sector energies are strictly increasing in index. The square \(F^2\) expands entirely in the products of the three even modes \(\phi_{2j_i}\) with respective coefficients \(\prod_i c_{2j_i}\). Indeed \(f^2\) is both even and period-\(\pi\), and its weighted expansion on that sector is precisely the one in Section 2. These products survive the quotient. Degeneracy with another sector cannot alter the projection norm because all other components of \(F^2\) vanish. The active energies are thus in one-to-one correspondence with triples \(j_i\ge0\), each comparable up to fixed additive and multiplicative constants to \(\sum j_i^2\). This gives the active count \(\asymp E^{3/2}\). By (I5) the coefficient magnitudes are bounded above and below by exponentials with negative exponent comparable to \(\sum_i j_i^{3/s}\), allowing constant factors. Counting triples in cubes for the lower estimate and using the largest coordinate for the upper estimate gives (I1).

By [FTS](five_mixed_four.md), (I1) suffices for a common four-observation model in \(n=s\) at all times in any fixed compact interval contained in \((0,\infty)\). For \(n<s\le r\) necessity in FTS would give \(w_j^*\le C e^{-c j^{1/n}}\), contradicting (I1). The same argument applies to an infinite list of distinct positive times with uniform bounded jumps. For \(s=1\) the minimum is already the least positive integer. For a finite list in a single commensurability class CF gives minimum one for every example, and for \(s=3,r=2\) we claim only the bounds \(2\le n_*\le3\). This proves FSI. \(\square\)

### Finite derivative check

As a separate arithmetic test of (I4), I expanded all three terms of the differentiated cosine integral using the free Fourier shifts in the proof, dropping the parallel term when \(k=2n\). The 1,680 entries of \(\dot c_m/(2\sqrt2)\) for \(m=4,6,\ldots,82\) and \(k=2,4,\ldots,84\) agreed exactly in rational arithmetic with the tridiagonal formula. This tests the coefficient signs and resonance bookkeeping, independently of the infinite operator norm estimates used for the inverse.
