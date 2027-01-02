# Height experiments at one tick and a uniform four-reading certificate

Use \(a\) height coordinates \(x_j\) of sphere dimensions \(m_j\ge1\) and \(b\) ordinary circles with observed pairs \((\cos t_l,\sin t_l)\). Put
\[
           k=a+b,\qquad d=\sum_{j=1}^a m_j+b .
\]
Take the product law, with positive Laplacian scales \(c_j\) on the heights and \(u_l\) on the circles. We use either these marks and the unit or a finite likelihood experiment spanning the same space. At one arbitrary positive step the sharp directed minimum with (AC2) is \(k\), the reversible minimum even without concentration is \(k+1\), and the least closed smooth unweighted heat dimension is \(d\). **Four readings with all gaps at most three certify the smooth dimension and the entire stationary record**, uniformly in all of the dimensions and scales. Three readings with even unrestricted positive gaps fail to certify the dimension if \(d>k\) against general smooth competitors.

## 1. A single involution handles several heights

Suppose \(b\ge1\). On
\[
       \prod_j S^{m_j}\ \times\
       (\mathbb R/4\pi\mathbb Z)\ \times\
       (\mathbb R/2\pi\mathbb Z)^{b-1}
\]
use the product metric with the given inverse squared scales. On each sphere denote the ambient coordinates by \((x_j,y_j)\in\mathbb R\oplus\mathbb R^{m_j}\). Divide by the involution simultaneously replacing every \(y_j\) by \(-y_j\) and translating the first circle through \(2\pi\). It acts freely and isometrically. The height functions and the displayed base pairs descend. All words, including arbitrary mixed positive gaps, agree with the product experiment. Indeed this subspace of functions is invariant under heat and multiplication by every observed function, and the pushforward of probability volume is the product law. The first doubled circle contributes the ordinary \(2\pi\)-periodic heat on these functions.

Set \(c_j m_j=u_l=1\). The complete band through any cutoff \(1\le\Lambda<5/4\) consists exactly of the unit and the displayed marks. To check this, an odd half-frequency on the doubled circle costs at least \(1/4\) and requires a nontrivial odd spherical component of energy at least one. At zero base frequency the only invariant vectors of spherical energy one are the heights. A single spherical harmonic of degree at least two costs at least \(2(m_j+1)/m_j>2\), and two nonconstant spherical factors cost at least two. Nonzero ordinary base frequencies have energy at least one with equality only on the coordinate harmonics; two simultaneous base harmonics cost at least two. These statements include a height on \(S^1\), with the reflected sine as excluded coordinate. Strict separation permits small independent changes of all the scales about this choice, with a common cutoff strictly between the wanted and unwanted bands.

Consequently for the single-height construction \(a=1,\ b=k-1\), the claimed complete-band example works for every \(k\ge2\) and \(m_1=d-k+1\ge1\), in particular \(m_1=2\). Arbitrary simultaneous height multiplicities need no extra base circles. On the open set away from the poles, the coordinates \(x_j\) and one member of each base pair with nonzero derivative have independent differentials. All iterated gradient expressions are functions of the same \(k\) variables by the product rule and the identities below. Hence the gradient rank equals \(k\). The rank need only be attained on one patch.

## 2. Check of the isolated height for \(b=0\)

The deformation in [horizontal-spectra §10.1](horizontal-spectra.md) is valid for each \(m\ge3\). In its notation the angular determinant is unchanged because \(\operatorname{tr}A=0\), so the mean-zero angular complement remains reducing. The perturbation on that complement has form
\[
  \int \sin^{m-3} r\,
   \left\langle (e^{\epsilon b_N A}-I)\nabla_\theta v,
                                        \nabla_\theta v\right\rangle
                                                 dr\,d\theta
\]
up to fixed probability normalization. On \(v=\sin r\,Y\) the coefficient of \(\epsilon\) vanishes exactly. The second coefficient tends to a positive multiple of \(\int|A\nabla Y|^2\), uniformly on the unit sphere of the finite-dimensional first angular space \(E\). Nonzero degree-one \(Y\) has nonvanishing gradient on a dense open set, so the stated open-set invertibility of \(A\) suffices. The first-order operator on \(E\) has radial factor \(b_N/\sin r\) times a fixed smooth angular divergence, with no derivative of \(b_N\); the interior support removes any endpoint issue. It converges weakly to zero. The compact inverse square root of \(R=(L_0-m)|_F\), on the remaining angular complement \(F\), converts that convergence to norm convergence there.

In detail for \(v\in E,w\in F\) put \(X=\|v\|\), \(Y=\|R^{1/2}w\|\), \(\eta_N=\|R^{-1/2}\Pi_F T_N|_E\|\). The perturbed form minus \(m\) times the norm square has lower bound
\[
           c\epsilon^2 X^2+\tfrac12 Y^2
                        -2|\epsilon|(\eta_N+C|\epsilon|)XY .
\]
The remainder bound uses only the coefficient sup norm and the unperturbed form gap on \(F\), and is uniform in \(N\). First make \(\eta_N\) small and then choose \(|\epsilon|\) small so that \(4(\eta_N+C|\epsilon|)^2<c/2\). Young's inequality leaves a positive lower bound by \(c\epsilon^2 X^2/2+Y^2/4\). Thus the angular spectrum is strictly above \(m\), with the height the entire first eigenline. No large-frequency limit of metrics is used in the actual example. The angular trace-free construction is unavailable in dimension two, where the angular tangent space has dimension one. The twisted construction of §1 avoids that problem whenever there is a base circle.

## 3. A common-time selector on the whole product

On the height interval the measure has density proportional to \((1-x_j^2)^{m_j/2-1}\) and the nonnegative generator is
\[
                 c_j\big(-(1-x_j^2)\partial_j^2+m_j x_j\partial_j\big).
\]
The orthogonal polynomial of degree \(l\) has energy \(c_j l(l+m_j-1)\). Multiplication by \(x_j\) changes its degree by exactly \(+1\) or \(-1\) in the matrix expansion: orthogonality gives tridiagonality, parity kills the diagonal, and the leading term ensures the upward coefficient never vanishes. This includes \(m_j=1\). For the circle factors use the full signed frequency labels. Product labels therefore belong to \(\mathbb N_0^a\times\mathbb Z^b\) with one independent vector per label. The measured subspace is exactly this product space by density of polynomials and trigonometric polynomials.

We verify directly the common-elapsed-length version of [the orientation filter](review-chain.md) needed here. At fixed sampling time \(t>0\), take one height with scale \(c\), set \(q=e^{-2tc}\), \(\eta=(m_j-1)/2\), and \(x=l+\eta\). At grade \(l\) the multiplier is \(q^{(x^2-\eta^2)/2}\). To select the constant on grades through \(M\), take a walk with \(p=\lceil\sqrt{2M}\rceil\) prescribed up steps and \(p\) down steps. Let \(d_i\) be these prescribed signs and \(s_i=\sum_{j\le i}d_j\). Use \(2p\) copies of height multiplication and write \(H_i\) for the single-tick multiplier at every actual intermediate grade, including the initial and final ones. Set \(R_i=H_i/H_{i-1}\). Insert the Laurent mask
\[
                \prod_{i=2}^{2p}
                 (q^{d_i s_{i-1}-(1+d_i)/2}R_i R_1^{d_i}-1).
\]
If the first actual increment is \(\sigma\), the first later increment disagreeing with \(\sigma d_i\) has ratio \(q^{-d_i(\sigma x+s_{i-1})+1/2}\), while \(R_1=q^{\sigma x+1/2}\). It is killed. Each surviving path returns to its initial grade; at \(l=0\) only the positive orientation occurs and every mask factor is \(q^{2d_i(\eta+s_{i-1})}-1\ne0\). The return coefficient at zero is positive before applying the mask.

Multiply by \((H_0H_1)^{2p+2}\prod_{i=0}^{2p}H_i^3\). This clears every denominator with at least one step left in each slot, and each term has the same total length because the ratios have degree zero. Insert \(p\) extra waits distributed at the slots so that the sum of their prescribed heights is any chosen integer \(v\in[0,p^2]\). After dividing by the fixed scalar from the squared heights, this contributes \(q^{v\sigma x}\) times a factor independent of \(v\). Combine the choices using the coefficients of
\[
               \prod_{l'=1}^M (z-q^{l'+\eta})(z-q^{-(l'+\eta)}).
\]
This polynomial vanishes for both orientations at every undesired grade and is nonzero at \(q^\eta\). Normalization gives a diagonal constant selector of common elapsed length \(O(\sqrt M)\). For a circle use prescribed complex shifts \(e^{\pm it_l}\) in the two parts of the walk. There is only one orientation, with signed input \(x\in\mathbb Z\) and \(\eta=0\); omit the mask and use the same polynomial. Only positive waits and real linear combinations after complexification are needed.

On the full product, a selector on one factor acts by its own selector there and by **one fixed power of the ordinary heat step** on every untouched factor, since all its summands have the same elapsed length. Hence multiplying the individual selectors gives an exact constant projection on the rectangular window of all coordinate magnitudes through \(M\), still of cost \(O(\sqrt M)\). All product energy coincidences and every real choice of positive scales are allowed.

To count columns, use consecutive height multiplications and positive waits to increase each prescribed height degree, and oriented shifts for each prescribed circle frequency. The highest product label has nonzero coefficient and all other terms have smaller total degree, where total degree uses the absolute circle frequencies. Thus the columns through \(s\) steps span exactly the product labels of total degree at most \(s\), allowing the empty word. This gives \(\asymp s^k\) independent vectors at that depth. For an adapted orthonormal list \(A_j1\), the products \(A_i^*A_j1\) through depth \(s\) lie in the rectangular window through \(2s\). The selector therefore returns their scalar inner products times the constant exactly. The [alternating cuts and nested-cell proof](chain-cut.md) yield \(n\ge k\) with directed concentration and \(n\ge k+1\) under reversibility alone. In the reversible argument the first useful cell side is \(O(\sqrt s)\), hence there are order \(\log s\) usable scales.

The upper bounds hold on the entire compact positive interval of gaps. The reached compact base is a product of height intervals and circles with positive continuous heat kernel, obtained by averaging ordinary round heat over the transverse rotations and reflections. The degree and signed frequency labels give bounded shifts and bounded fibers in \(k\) grid coordinates after folding complex conjugates. Thus [spectral locality](realization.md) gives the full directed upper bound, and the orthogonal profile construction [S](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) gives commuting positive semidefinite reversible steps in \(k+1\) coordinates. Only compact heat convergence, positivity and quadratures on the reached base are used there. In the isolated or twisted examples the complete cutoff on the whole manifold has exactly the specified visible eigenfunctions, so no additional low eigenvalue is being ignored.

## 4. Four readings and gaps one through three

This improves the dimension-dependent gap bound in [HQ §10.2](horizontal-spectra.md). Compare against any closed connected smooth unweighted heat source. Use the same linear combinations of its marks to form the prescribed coordinates. Incorporate the sampling time into all Laplacian scales. At this normalization write \(K=e^{-L}\).

Every individual nonconstant coordinate \(y_i\) has zero mean and a single positive energy \(\lambda_i\). The equality
\[
            \langle y_i,K(K-e^{-\lambda_i})^2 y_i\rangle=0
\]
uses just two readings at gaps \(1,2,3\), and forces the very same eigen-equation on the competitor, since its \(K\) is positive injective by spectral calculus. The measured lag-one pairings now give all simultaneous second moments
\[
                   m_{ij}=\int y_i y_j=e^{\lambda_j}
                                             \langle y_i,K y_j\rangle .
\]
For every pair the centered product \(z_{ij}=y_i y_j-m_{ij}\) again has a single specified energy. For a height square this is \(2c_j(m_j+1)\). For products within one circle pair it is \(4u_l\). Across distinct factors it is \(\lambda_i+\lambda_j\). These claims follow from the displayed polynomial generator and the double-angle identities. Use the identical positive test on \(z_{ij}\) at its indicated multiplier. Its three matrix elements are observable because
\[
          y_i y_j=e^{\lambda_j} M_{y_i} K y_j
\]
on both sources. Thus \(\langle z_{ij},K^h z_{ij}\rangle\) uses four readings with gaps \(1,h,1\), and lower-order centering terms. Linear dependencies such as the sum of the two circle squares being one transfer by a zero norm with one intervening \(K\). Any relations among the original alphabet and the chosen coordinates plus unit transfer the same way.

The Laplacian product rule now fixes the entire gradient matrix. Each height has squared gradient \(c_j(1-x_j^2)\), and on each circle pair \(y=(\cos t_l,\sin t_l)\) the matrix is \(u_l(I-yy^{\mathsf T})\). All cross-factor gradients are orthogonal. The drift and gradient equations determine the generator on every polynomial in the marks, with the circle relations imposed. Concretely, monomials in heights and characters in the circle pairs are triangular: each height degree contributes \(c_j n_j(n_j+m_j-1)\), each circle frequency contributes \(u_l h_l^2\), and other terms lower a height degree by two. The total diagonal is strictly positive off the constant. Stationarity determines every moment by induction, then compact support determines the joint distribution. These same finite polynomial spaces are heat invariant on both sources by the generator equations. All stationary mixed words at arbitrary positive times consequently agree, in the common sampling units.

The coordinate image is the full product of closed intervals and circles, by equality of probability laws, compactness and full support. Choose a point where all heights equal one. For each height put \(H_j=\nabla^2 x_j\) there as an endomorphism. Differentiating the gradient equations twice and using the drift gives
\[
       H_j^2=-c_j H_j,\qquad -\operatorname{tr}H_j=c_jm_j,
                    \qquad H_i H_j+H_j H_i=0\quad(i\ne j).
\]
Thus \(-H_j/c_j\) are rank-\(m_j\) orthogonal projections with mutually orthogonal ranges: on the range of the first, the anticommutator identity forces the squared norm of the second projection to vanish. Differentiating each height–circle orthogonality once gives \(H_j\nabla y_i=0\) for every circle coordinate. The circle gradients have joint rank \(b\) at the chosen point by the circle matrices and cross orthogonality. Therefore the ambient dimension is at least \(\sum_j m_j+b\). The product of round spheres and circles attains it for the word law. Sections 1–2 supply complete-band instances as well.

**Sharp order for \(d>k\).** Replace each height by
\[
                  \widetilde x_j=\sqrt{2/(m_j+1)}\cos s_j
\]
on an independent circle with Laplacian scale \(c_j m_j\), retaining the original base circles. Its variance is \(1/(m_j+1)\), the same as the round height, and its energy agrees. All two-time correlations of the coordinates now agree. Every centered three-time moment is zero on both systems, by independent sign reversals of the individual heights and half-turns of each base circle. Expanding affine likelihoods gives equality of *every* word of order at most three, at arbitrary positive gaps. The competitor's joint range is contained in the reference range, so all the same affine probabilities are valid. Its smooth dimension is \(k<d\). For the common-scale twisted examples with \(b\ge1\), one may also use the twist of §1 with all new \(m_j=1\) to make this smaller competitor a complete-band source when the amplitudes are nonzero, as they are here. Thus the order-four assertion for these examples is sharp even with that added competitor requirement.
