# An exterior scaling for every three-manifold

**Theorem G3.** The conclusion [G4](five_global_transfer_draft.md) holds on every fixed smooth closed connected three-manifold as well, simultaneously for all positive times. The threshold statement for the individual first-band record, including the open endpoint at \(K_{5/2}^\ell(b)\), has the same hypotheses and proof from [IE](five_global_endpoint.md).

In dimension three a direct use of the four-dimensional interior scaling with fixed exterior would require a scale too small for the determinant estimates. We shrink the exterior as we enlarge the slab. The two exponents are chosen so that the two physical spectral parameters stay off their respective positive axes on the same complex heat contour.

## 1. Geometry and exponents

Use the collar of a standard embedded two-torus in a coordinate ball. The interior is \(\mathbb T^2\times[0,\pi]\). Use the horizontal and angular labels of [GEA](five_genuine_angular.md) with \(m=2\), including the nonvanishing bilinear condition (X1), the distinct second-coordinate ranges and the angles divisible by 8. Thus the number of selected cross pairs is \(n\asymp K^6\), and the squared determinant coefficient at the flat Neumann reference is at least \(\exp(-C n K^3\log K)\). The ordinary energy polynomials through the first cut have degree \(O(K^3)\), since the scaled energy cuts \(A,A'\) of G4 can now be taken at distance \(cK^{-1}\) from the flat spectrum by counting \(O(K^3)\) eigenvalues. Their logarithmic growth on the low contour is \(O(K^3\log K)\).

Use the scales
\[
       R=\lfloor K^{5.9}\rfloor,\quad M=\lceil K^{3.6}\rceil,\quad
       z_K=K^{-2.4},\quad a=1.05,\qquad
       R z_K^a\asymp K^{3.38},\quad M z_K K^2\asymp K^{3.2}.
\]
The time-one raw array at waits \(M,\ldots,2M\) has the required cover under the interior hypothesis. In the varying-time argument use the energy cutoff \(K^{2.35}\), giving a common list of \(O(K^{3.525})=o(M)\) nodes and tail suppression \(M K^{2.35}\asymp K^{5.95}\gg R\). All the pre-continuation estimates of G4 therefore hold, since \(M\log K=o(R)\) and \(R=o(n)\).

## 2. The two metrics and the weak transmission problem

On the interior take \(g_I/z\), and on the exterior take \(z^{4/5}g_E\). On the positive real axis these are ordinary metric rescalings. Multiply the weak energy and mass by the same scalar \(z^{3/2}\). Their expressions are
\[
       z\mathfrak a_I+z^{19/10}\mathfrak a_E,\qquad
                 \mathfrak m_I+z^{27/10}\mathfrak m_E .         \tag{T1}
\]
Indeed in dimension three scaling the metric by \(u\) scales energy by \(u^{1/2}\) and mass by \(u^{3/2}\). For the physical spectral parameter \(w\), the interior equation involves \(w/z\), the exterior one \(w z^{4/5}\). Eliminating the latter on functions with matching traces gives
\[
    \mathfrak a_I-(w/z)\mathfrak m_I+
          z^{9/10}\operatorname{tr}^* N_E(w z^{4/5})\operatorname{tr}.
                                                                    \tag{T2}
\]
The bulk resolvent source \(f=(f_I,f_E)\) enters in the interior as \(f_I/z\) and in the exterior as \(z^{4/5}f_E\), in addition to the induced boundary functional. For the scaled resolvent at \(s=w/z\), multiply the physical source by \(z\).

On the small scaled contours \(w=zs\), the exterior spectral parameter is \(z^{9/5}s\), uniformly small for \(|z|\le4 z_K\) and \(|s|=O(K^2)\). The bound (S2) of the [sector proof](five_global_sector.md) now costs \(O(K^2)\) for the squared trace norm. The normal energy sum costs \(O(K)\) by the gaps \(cK^{-1}\), and the tangential weight is \(O(K)\). The large-tangential-frequency integral estimate is unchanged. The entire boundary perturbation is thus \(O(K^2|z|^{9/10})=O(K^{-0.16})\). Even for complex parameters near zero the scaled contours are regular in the coordinate \(\xi=z^{1/10}\). Indeed all factors in (T1)–(T2), including \(z^{9/5}\) in the scaled exterior source, become nonnegative integral powers of \(\xi\). Use the full disk \(|\xi|\le 4^{1/10} K^{-0.24}\). At \(\xi=0\) only the Neumann bulk contributes to all the normalized filtered observations. The rank, cut-gap and normalized first eigenfunction estimates in Section 2 of the sector proof follow with these changes.

## 3. Sector and layers

For the heat continuation work in \(z\) on the branch real positive on the positive axis, with
\[
                \pi/(2a)<\theta<\psi<\pi/2,\qquad
                |\arg z|\le\theta,\quad \arg w=\pm\psi .
\]
Then \(w/z\) stays at angular distance at least \(\psi-\theta>0\) from the positive axis. The exterior parameter \(w z^{4/5}\) stays at distance at least \(\psi-4\theta/5>0\), since \(\psi+4\theta/5<\pi\). On the inner arc of physical radius \(c|z|\) both resolvents are controlled at their small energies as before. The scale of the exterior trace norm is \((1+|w||z|^{4/5})^{1/2}\), no larger than the interior one \((1+|w/z|)^{1/2}\). Hence the relative form cost of the last term in (T2) on the heat contour is \(O(|z|^{9/10})\). The sectorial estimate with polynomial loss in \(1/|z|\) follows by the same inverse and source bounds as in the four-dimensional proof. In particular the sector propagation concerns \(z\), not a sector in the tenth root. The factor remains \(z_K^a\).

For the [smooth-layer proof](five_global_interface.md) with \(z\) in a fixed positive interval, change the final scale factor in the smoothing profile to \(z^{4/5}\). Both sides are uniformly elliptic there, with product collars. Tangential frequency bounds and all inverse-polynomial costs persist with two rather than three tangential coordinates. The same \(H^1\subset L^4\) bound holds on the fixed three-dimensional bulk spaces. The splitting proof applies in dimension three, including at the piecewise endpoint, since a symmetric product of two covectors has rank at most two. All the thickness and determinant continuation estimates therefore hold. In particular the \(l=\lfloor n/3\rfloor\) raw determinant bound at \(z_K\le z\le2 z_K\) is \(\exp(-c l K^{3.38}/\log K)\).

## 4. Low recovery

At each real small \(z\) the Hermite correction through \(A'\) needs only \(O(K^3)\) nodes with multiplicities, since these ranks equal their flat Neumann values. Its degree is less than \(M\). The coefficient estimate in Section 5 of G4 becomes
\[
        \exp\big(M z(A+C K^{-1})+O(K^3\log K)\big).
\]
The high-tail gain is \(M z(A'-A)\gtrsim K^{3.2}\), and all remaining factors in the value and derivative estimates are polynomial or \(\exp(O(K^3\log K))\). The loss when transforming the raw derivative rows is at most \(\exp(CK^{3.2})\), negligible compared with the available raw exponent per row. Thus the absolute determinant of the scaled low array is at most \(\exp(-c n K^{3.2})\). It is holomorphic in \(\xi\) on the low disk with growth at most \(\exp(CnK^3\log K)\). In the coordinate \(\xi K^{0.24}\) the interval of smallness \([1,2^{1/10}]\) has fixed positive length and is strictly within the disk of radius \(4^{1/10}\). Consequently propagation to zero costs only a fixed factor. The remaining Cauchy comparison in the Fourier parameters contradicts the Neumann coefficient lower bound as in G4. This proves G3. \(\square\)
