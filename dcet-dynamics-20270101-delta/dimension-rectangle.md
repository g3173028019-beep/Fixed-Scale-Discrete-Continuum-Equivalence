# Every visible dimension in a fixed smooth dimension

Use all mixed heat gaps from a nondegenerate compact interval in \((0,\infty)\) and the two directed comparisons of [RZ](realization.md), with bounded jumps and prescribed positive spacing. Also consider the reversible comparison of [the spectral theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md). The smooth dimension of a law here means the least dimension of a closed connected smooth Riemannian realization with the ordinary heat operator and smooth marks. A smooth competitor need not have a complete band.

**Theorem DR.** In every fixed smooth dimension \(d\ge3\), for each \(1\le k\le d\), there is a **complete low spectral band** whose measured heat law has all four properties
\[
 \begin{array}{rl}
          \text{minimum smooth dimension} & d,\\
          \text{gradient rank} & k,\\
          \text{minimum directed dimension in either comparison} & k,\\
          \text{minimum reversible dimension} & k+1 .
 \end{array}                                                     \tag{DR1}
\]
The unit-speed horizontal signal exponent is \(k-1\). For \(k\ge2\) the example is locally symmetric. At \(k=1\) use [the deformed height construction](horizontal-spectra.md). If one allows selected finite spectral observations, (DR1) holds for all \(d\ge1\), with locally symmetric examples throughout. In particular at smooth dimension four we have
\[
\begin{array}{c|rrrr}
 k&1&2&3&4\\ \hline
 n_{\rm directed}&1&2&3&4\\
 n_{\rm reversible}&2&3&4&5\\
 r_{\rm signal}&0&1&2&3 .
\end{array}                                                       \tag{DR2}
\]
The theorem realizes these dimensions. It does not assert a universal upper bound \(n\le d\) whenever a directed realization exists.

## 1. A single height and independent circle coordinates

For \(2\le k<d\) put \(m=d-k+1\ge2,\ b=k-1\). Start with
\[
                   S^m_{\sqrt m}\times\mathbb R^b
\]
using angles in the Euclidean factor. Write a unit sphere coordinate as \((x,y)\in\mathbb R\oplus\mathbb R^m\), so the round metric is scaled by \(m\). Divide by the lattice of translations \(2\pi\mathbb Z^b\) with the first generator also applying \((x,y)\mapsto(x,-y)\). The action is free and proper and the quotient is closed. Use the height \(x\) and the pairs
\[
                 c_i=\cos t_i,\quad s_i=\sin t_i
                          \qquad (1\le i\le b).
\]

These functions and \(1\) are the whole band through energy one. Indeed a degree-\(j\) spherical harmonic contributes \(j(j+m-1)/m\). On its even and odd parts under \(y\mapsto-y\) the first translation frequency is respectively integral and half-integral. Other frequencies are integral. Every odd degree-one mode therefore costs at least \(1+1/4\). The only even degree-one mode of spherical energy one is \(x\), and only with all translation frequencies zero. The degree-zero modes through one give precisely the claimed Fourier terms. All higher spherical degrees cost more.

The measured law on the quotient agrees with the product of the radial heat process of a round sphere and the ordinary heat process on a square \(b\)-torus. Pull back functions of these variables to the cover. The heat generator on this subspace is the sum of the generators of the two factors and probability volume projects to the product of their laws. Polynomials in \(x\) times trigonometric polynomials are a core by the elementary eigenfunction expansion. In particular all the measured multiplications stay in this subspace. All original measurements can equivalently be encoded by a finite spanning probability alphabet of small affine perturbations of constants.

The gradient identities are
\[
 \begin{split}
  Lx=x,\quad \Gamma(x,x)&=(1-x^2)/m,\quad
                 \Gamma(x,c_i)=\Gamma(x,s_i)=0,\\
  c_i^2+s_i^2&=1,\quad
  \Gamma(c_i,c_i)=s_i^2,\quad \Gamma(c_i,s_i)=-s_i c_i,\quad
  \Gamma(s_i,s_i)=c_i^2 .
 \end{split}                                                       \tag{DR3}
\]
The contractions between different circle indices vanish. This gives exactly \(k\) independent gradients at interior positions and none further after closure. The horizontal geodesics have height \(\cos(r+v_0t)\) and circle phases \(t_i+v_it\), with \(m v_0^2+\sum v_i^2=1\). The ordered active frequencies have generic rank \(k-1\), as required by [PH-U](horizontal.md).

## 2. Why a smooth competitor needs all \(d\) dimensions

All identities (DR3) and the joint distribution transfer by positive-gap Gram reconstruction, or by [the finite certificate](finiteband.md). For the first route, the word isometry intertwines the heat steps on the reached spaces and hence the generators by functional calculus. The marks also intertwine by taking limits of gaps decreasing to zero on the continuum sides, via continuation from the supplied positive interval. Multiplication by a gradient contraction is the double commutator divided by two. All equalities on the smooth competitor hold pointwise by continuity and full support.

The value \(x=1\) occurs by compactness and the joint distribution. There \(dx=0\). Let \(B\) be the Hessian endomorphism of \(x\) at any such point. Differentiate the gradient-square equation twice and use \(L=-\Delta\) to obtain
\[
                  B^2=-B/m,\qquad \operatorname{tr}B=-1 .
\]
Thus \(-m B\) is a rank-\(m\) orthogonal projection. Differentiating the zero mixed gradient identities once shows that all \(dc_i,ds_i\), identified by the metric, belong to its kernel. Their Gram matrix has rank \(b\), even at the pole. This proves the lower bound \(m+b=d\). This is a constraint on the continuum dimension that the generic gradient rank alone misses.

There is a finite version. The twice-propagated space has positive energies among \(1,2,4,2(m+1)/m\). The single and double product spaces are contained there by spectral interpolation. The four-reading transfer of [F1](finiteband.md), with at most nine positive integer gaps as a range of **settings** (each gap chosen from \(1,\ldots,9\) in units of one tick), suffices to transfer the coordinate and gradient identities. The compact joint image then follows by the generator identities on polynomials. To see this use powers of \(x\) times characters of the circle coordinates. At nonzero circle multi-index \(n\), stationarity and the triangular generator with positive diagonal \(|n|^2+j(j+m-1)/m\) give zero mean by induction on the power \(j\). At index zero the same induction gives the round radial moments. The compact joint law is determined by these moments. Hence four readings already force the same smooth lower bound under the finite certificate protocol.

## 3. The microscopic minima

In the radial factor the orthogonal degree polynomials have simple energies \(j(j+m-1)/m\). Multiplication by \(x\) has tridiagonal width by orthogonality and degree. In the Fourier factor multiplication by the measured generators shifts a multi-index by one. The reached basis therefore occupies the half-grid \(\mathbb N_0\times\mathbb Z^b\), with a bounded number of real labels per site after taking real and imaginary parts and appropriate folding. For clarity, one may instead take tensor products of sines and cosines in the individual coordinates, indexed by \(\mathbb N_0^b\), with at most \(2^b\) labels per index.

The radial product quotient is a compact full-support probability space with strictly positive continuous heat kernels. For example average the strictly positive product kernels over the compact rotation orbits. The measured functions span its complete low band. The grid constructions in [RZ](realization.md) and [the reversible spectral theorem](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) thus give directed dimension \(k\) and reversible dimension \(k+1\), respectively. The directed lower bound follows from the independent monomials in \(k\) locally independent coordinates and [AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md). The reversible lower bound is [the gradient obstruction](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_cost.md).

If \(k=d\) use the square \(d\)-torus alone. For \(k=1\) and \(d\ge3\) use [HQ14 with one factor](horizontal-spectra.md). With selected spectral observations one can simply take the height of the undeformed round sphere in the latter argument, also at \(d=2\). For \(d=k=1\) use the first circle band. This proves DR. \(\square\)

**Variants.** At \(k\ge2\) and \(m\ge2\), the twisting sign can be replaced by any single orthogonal map on \(y\) with no eigenvalue one, because each nontrivial character adds strictly positive translation energy. Thus a single complete first band has continuously many locally isometric but globally nonisometric realizations of minimal dimension. For instance take one varying rotation pair with angle in \((0,\pi)\), and \(-1\) on all remaining coordinates. The lifted product isometry preserves the positive-Ricci and zero-Ricci distributions and is a product. On the Euclidean factor it induces an orthogonal automorphism of \(2\pi\mathbb Z^b\), hence a signed permutation. Conjugating the nontrivial generator or taking its inverse preserves the angle in this range. Different such angles therefore give nonisometric quotients.
