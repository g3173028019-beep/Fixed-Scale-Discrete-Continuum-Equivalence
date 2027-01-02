# A four-reading check and a shorter gap requirement

I find the four-reading proof and the three-reading obstruction
in [height-selector §4](height-selector.md) correct. In fact one
can reduce the **maximum gap from three to two**. Only the
height-square tests require the longer middle gap. Here a blank
counts as a reading and is available by the span assumption, or
by summing the probabilities of the alphabet at the unused tick.

## 1. The positive-time certificate

Use the notation and sampling normalization of that note.
For any closed connected smooth unweighted heat competitor,
write \(K=e^{-L}\), \(L=-\Delta\) in sampling units. All
coordinate eigenvalue tests
\[
              \langle y,K(K-e^{-\lambda})^2 y\rangle=0
\]
are available from four consecutive readings: insert blanks to
obtain lags 1, 2 and 3. Spectral positivity, including injectivity
of \(K\), gives \(L y=\lambda y\) exactly. This even promotes
square-integrable competitor marks to smooth representatives.
One-step pairings give simultaneous second moments on dividing
by the known positive heat factors. All linear relations with
the unit transfer by the same one-step zero test. For each
coordinate \(y\) put
\[
        m=\int y^2,\qquad z=y^2-m,\qquad c=4\lambda/3 .
\]
Both \(\langle z,K^j z\rangle\), \(j=1,2\), are known from the
four-reading words with gaps \(1,j,1\) by the identity
\(y^2=e^\lambda M_yK y\), with the known centering terms.
On the reference source \(z\) has a single energy \(l_0>c\):
\(2c_i(m_i+1)\) for a height and \(4u_i\) for either coordinate
of a circle.

The missing spectral test is replaced by integration by parts.
On either source,
\[
 \langle z,Lz\rangle
    =4\int y^2|\nabla y|^2
    =\frac43\langle y^3,Ly\rangle
    =c\big(\|z\|_2^2+m^2\big).
\]

Let \(\mu\) be the spectral measure of \(z\) in the energy
variable \(l\). Weight by \(e^{-l}\), normalize by the known
positive first moment \(T_1=\langle z,K z\rangle\), and use
\(X=e^{-l}\) as random variable. With \(x_0=e^{-l_0}\), these
tests give
\[
       \mathbb E X=x_0,\qquad
       \mathbb E h(X)=c m^2/T_1=h(x_0),\qquad
                         h(x)=(-\log x-c)/x .
\]
The second expectation is finite by smoothness. The tangent
to \(h\) at \(x_0\) is strictly supporting throughout \(0<x\le1\).
Indeed
\[
 h'(x)=(\log x+c-1)/x^2,\qquad
 h''(x)=(3-2\log x-2c)/x^3 .
\]
If \(c\le3/2\) this is strict convexity in the interior. Otherwise
\(h'\) increases up to \(\exp(3/2-c)>x_0\) and then decreases
to \(h'(1)=c-1>0>h'(x_0)\). Thus in either case the tangent
inequality is strict away from \(x_0\). Equality of the expectations
forces \(X=x_0\) almost surely. The weighting is strictly positive,
so \(Lz=l_0 z\).

For each circle one can avoid its square tests altogether.
The relation \(y_1^2+y_2^2=1\) transfers by the one-step zero
test applied to the difference, using only four consecutive
readings. Differentiating it gives \(y_1dy_1+y_2dy_2=0\);
applying \(L\) gives \(|dy_1|^2+|dy_2|^2=u_i\). Consequently
the gradient matrix of the pair is \(u_i(I-yy^\mathsf T)\).
In particular its centered coordinate squares have the required
energy \(4u_i\) by the product rule.


For coordinates \(u,v\) from distinct factors the square pairing
\(\langle u^2,Kv^2\rangle\) uses four consecutive readings.
Since the centered square of \(v\) is an eigenfunction, this
transfers \(\int u^2v^2=(\int u^2)(\int v^2)\). Hence
\[
 4\int uv\,\langle du,dv\rangle
                =\langle u^2,Lv^2\rangle=0.
\]
The spectral measure of \(uv\) now has known positive mass
\(\int u^2v^2\) and normalized mean energy \(\lambda_u+\lambda_v\),
by the Laplacian product rule. A further four-consecutive-reading
test gives
\[
        \langle uv,K(uv)\rangle
                   =e^{-(\lambda_u+\lambda_v)}\int u^2v^2 .
\]
Strict convexity of \(e^{-l}\) gives a point spectral measure.
Thus every cross gradient vanishes pointwise.

This proves that **four consecutive readings, and the extra
four-reading words with gaps \(1,2,1\) for each individual
height alone**, suffice. For affine likelihoods these are
linear combinations of the recorded word probabilities. No
simultaneous observations or zero-gap products are required.
The polynomial generator argument in the original note now
gives the entire stationary law at arbitrary positive times.
The maximum two-gap claim is a sufficient bound, not a
minimality claim for the gap length.

## 2. Smooth dimension and three-reading sharpness

The resulting moment induction uses a positive triangular
diagonal on every nonconstant height monomial times a circle
character. Compactness and full support give a simultaneous
point of maximum for all heights. At that point the Hessians
obey \(H_i^2=-c_i H_i\) by differentiating the squared-gradient
identity twice; vanishing of the first derivative there removes
the higher-jet terms. The unweighted eigen-equation gives
\(\operatorname{tr} H_i=-c_i m_i\). The projections
\(-H_i/c_i\) are thus of rank \(m_i\); their ranges are
pairwise orthogonal by differentiating the cross-gradient
identities. They are orthogonal to the \(b\) independent circle
directions by one differentiation. This proves the sharp lower
bound \(d=\sum_i m_i+b\).


For a height of dimension \(m_i>1\), the replacement
\(\sqrt{2/(m_i+1)}\cos s_i\) on a circle of scale \(c_i m_i\)
has the same variance and single heat energy. Independence
gives the same pairings across factors. In every triple of
nonconstant coordinates some factor occurs an odd number of
times. Its path law is invariant under a simultaneous sign
reversal, by the height reflection or a circle half-turn.
The triple vanishes on both sources at any times, including
coincident times. Constants and affine likelihoods then transfer
by expansion. The replacement joint range lies in the original
range, so the nonnegativity of every likelihood is preserved.

The competitor is distinguishable already by the consecutive
height word of length four. For the replaced coordinate \(y\)
write \(m=\int y^2=1/(m_i+1)\) and \(V=\int y^4-m^2\).
On the sphere \(V=2m_i/((m_i+1)^2(m_i+3))\), by beta integration;
on the scaled circle \(V=1/(2(m_i+1)^2)\). The first is strictly
larger when \(m_i>1\), and the sphere square energy
\(2c_i(m_i+1)\) is strictly smaller than the circle square energy
\(4c_i m_i\). Hence the quantity
\(e^{-2c_i m_i}(m^2+V e^{-l_0})\) differs strictly.
It is exactly the four-consecutive-reading expectation.
Thus order four is necessary for dimension certification against
general smooth competitors whenever \(d>k\), even allowing
arbitrary gaps at orders up to three. The free twisted model
with \(b\ge1\) and common scales also makes the smaller source
a complete-band competitor, since rescaling by nonzero constants
does not change the linear span. No such extra complete-band
claim is required for the general obstruction.
