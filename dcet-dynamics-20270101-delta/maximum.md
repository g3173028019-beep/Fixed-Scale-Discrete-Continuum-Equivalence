# Unique maxima and finite observation order

[HD](heat-return.md) identifies the least smooth dimension from the full two-time **distribution** for a scalar with one maximizing point. This does not convert that distribution into two bit readings. The former supplies all mixed powers at the two endpoints. A word of order \(q\) supplies total degree only through \(q\), but may use infinitely many choices of the gaps.

## What cannot be uniform

* **Finite individual tests fail even at a fixed generic four-dimensional reference.** Apply [SO2](sharp-order.md) on a flat four-torus. Its separating gradient iterates imply a unique maximum, since at any critical point every iterate after the original value is zero. The five-dimensional competitors there also separate and have a unique maximum. HD gives different minimum dimensions for their full laws. Thus no finite set of positive integer-gap probabilities, even selected after seeing the reference, certifies this dimension against the one-maximum class. One can additionally match the entire first-gradient table through cost 29 by SO3. This does not settle a test with unrestricted gap choices at fixed order.
* **Even with arbitrary gaps there is no absolute order valid over all target dimensions.** In [FS](review-finiteband.md) the independent summands on the two tori have a single maximum and all coefficients are positive. The sums therefore have one maximizing point. In dimensions \(n-1,n\) they agree through \(2n-1\) readings at every gap and HD gives their respective least smooth dimensions. Taking \(n=5\) gives the lower bound ten for recognizing dimension four.
* On the one-maximum class the upper bound thirty from [F5](finiteband.md) cannot simply be quoted. For example a sphere height has gradient-iterate rank one in every dimension. The lower bound ten persists, while a uniform all-gap upper bound for the unrestricted one-maximum class at dimension four is not established by either result.

## A finite-order replacement for HD on polynomial radial profiles

Let \(p\) be a nonconstant smooth probability sensor on a closed connected manifold with normalized volume, with a unique maximum. Suppose
\[
                    \Gamma(p,p)=A(p),\qquad Lp=B(p)
\]
for real polynomials \(A,B\), \(L=-\Delta\). Put \(k=\max(2,\deg A,\deg B)\). **Order \(2k\) at all positive integer gaps certifies the least smooth dimension against arbitrary smooth heat competitors**, even if their sensors have no prescribed functional relations and even if the reference has infinite spectral support. Within one-maximum realizations it fixes the actual dimension. The formula in sampling units is
\[
                          d=-\frac{2B(b)}{A'(b)},
               \qquad b=\max p .                             \tag{M1}
\]

Indeed the two squared residuals are determined at that order. Use \(M_{\Gamma(p,p)}=[M_p,[L,M_p]]/2\) and \(Lp\) as a vector. The slot argument of F5 recovers powers zero and one of the generator from positive heat powers between smooth vectors. Thus both identities transfer pointwise to the competing sensor. The coefficients can also be recovered by polynomial Gram regression since a nonconstant continuous function has interval range and volume has full support. An unknown common heat unit scales both numerator and denominator of (M1) together.

For any realization with these identities the range is a closed nontrivial interval \([a,b]\), by connectedness and equality of the first two moments. Both endpoints are zeros of \(A\) and \(A\ge0\) on this interval. No point \(r\) in the range can be a zero of order at least two. Otherwise \(|\nabla(p-r)|\le C|p-r|\) near that level, and integration along short paths from it makes the level open as well as closed. This excludes every interior zero and shows the endpoint zeros are simple. Thus the range is the closure of a positive component of \(A\), and the known mean, strictly between its endpoints, identifies that component uniquely. In particular a competing source has the same \(b\).

At any maximum the Hessian endomorphism \(H\) satisfies \(2H^2=A'(b)H\) by twice differentiating the first equation, and \(-\operatorname{tr}H=B(b)\). Hence its rank is the right side of (M1). At a unique maximum that rank is full. To see this put
\[
                    r(x)=\int_{p(x)}^b\frac{du}{\sqrt{A(u)}}.
\]
Near the top and away from the maximizer, \(|\nabla r|=1\). The negative gradient trajectory has unit speed and reaches the sole maximum after length \(r(x)\), by compactness and the identity \(\dot r=-1\). Consequently \(\operatorname{dist}(x,x_*)\le r(x)\). The simple root gives \(r(x)\sim2\sqrt{(b-p(x))/|A'(b)|}\). A Hessian null direction would yield \(r=o(\operatorname{dist}(x,x_*))\) along its radial geodesic, a contradiction. Thus the reference has dimension (M1), and every matching source has at least this dimension.

The order four at \(k=2\) is sharp even with one maximum on each side. On round spheres of dimensions four and five use the height multiplied by \(\sqrt{d+1}\), with the radii chosen to make its eigenvalue one. Apply a common small affine change to give probabilities. The centered two-point function is then the same exponential at every gap and odd moments vanish by antipodal symmetry. Both heights have unique maxima and different dimensions.

This argument goes beyond finite spectral closure. For example on a topological \(d\)-sphere, \(d\ge2\), use polar coordinate \(0\le r\le\pi\) and metric
\[
            dr^2+\sin^2r\, e^{2P(\cos r)}g_{S^{d-1}},
              \qquad P(1)=P(-1)=0
\]
for a nonzero polynomial \(P\). The warping is odd with unit leading derivative in the distance from each pole, so the metric is smooth there. For \(u=\cos r\) one gets \(A(u)=1-u^2\) and
\[
               B(u)=du-(d-1)(1-u^2)P'(u).
\]
An affine change puts the sensor in range. On polynomials in \(u\) the generator acts by \(B\partial_u-A\partial_u^2\), raising every positive degree by \(\deg P\). Hence the successive generator powers of the height are independent and it cannot have finite spectral support. Nevertheless (M1) gives the finite-order dimension certificate.
