# Recovering probability calibration by time reversal

The [unmarked-tree theorem R3](rigidity.md) recovers addresses from the geometry of a separated binary forecast support. There is still a potential ambiguity if the support is known only up to an affine change of coordinate. The numbers written next to these addresses are conditional probabilities. Can their origin, unit and orientation be inferred?

**Theorem A1 (affine rigidity).** Take the [tilted experiment I5](inverse.md) on a closed connected smooth Riemannian manifold. Fix a positive time \(t\), a baseline \(\beta>1/2\) below one, and a compact interval \(J\subset(1/2,1)\) with \(\beta\) in its interior. For almost every centered unit sensor in every sufficiently large complete finite band, choose a sufficiently small positive tilt, then a sufficiently large finite stride \(N\), then a sufficiently small positive readout strength \(\delta\). The following conclusions hold.

1. **The support up to arbitrary affine equivalence determines the calibrated forecast function.** The competing codes can be any increasing binary forecast codings with child width ratios less than \(1/3\), ranges in \(J\), and reversible stationary sign laws. No marks, deletion dynamics or measure on the support are supplied. Reflection is allowed in the data.
2. Consequently, given also \(\beta,N\), the data determine both strengths, the original untilted sensor law and the minimal Riemannian quotient in the time convention of I1. In this conclusion competitors are in the protocol of I5 within the class in part 1.

The criterion for part 1 uses only three time-reversal identities of the decoded function. The proof works for more general reversible models under a fourth-moment independence test stated next. For an unbiased experiment, reflecting a support and interchanging both names can preserve reversibility. The side condition \(J\subset(1/2,1)\) fixes the meaning of plus.

## 1. The test and its spectral source

First take a reversible positive semidefinite stationary Markov step \(S\), with simple constant and centered spectral radius less than one. Use the sampled step \(T=S^N\) and a bounded sensor \(g\) with plus probability \(\beta+\delta g\). Put \(u=g-\int g\), and write \(C_n=\langle u,T^n u\rangle\) for the centered covariances. We require a positive first centered rate \(\lambda\) of \(S\) on which \(u\) has nonzero projection. In particular with \(r=\lambda^N\),
\[
                    c r^n\le C_n\le C r^n \qquad(n\ge1),             \tag{A1}
\]
with positive constants independent of \(N\). Let \(m(n,i,j)\) be the fourfold \(u\)-moment at consecutive gaps \(n,i,j\) in the sampled chain, and put
\[
 \begin{split}
 K(n,i,j)&=m(n,i,j)-C_n C_j-C_{n+i}C_{i+j}-C_{n+i+j}C_i,\\
 E_{ij}&=\sum_{n\ge1}\big[K(n,i,j)-K(n,j,i)\big],\\
 D_{ij}&=C_{i+j}(C_i-C_j).
 \end{split}                                                       \tag{A2}
\]
The series converges absolutely by centered spectral decay at the first gap. The test is independence of the two real three-vectors
\[
             E=(E_{i1})_{i=2,3,4},\qquad D=(D_{i1})_{i=2,3,4}.       \tag{A3}
\]

**Lemma A2.** In I5 the test holds for almost every sensor as in A1, for all sufficiently small positive tilts and then all sufficiently large finite strides.

**Proof.** At zero tilt and stride one, \(S=e^{-tL}\) and \(u=f\). The minors of (A3) are homogeneous polynomials in the sensor on each finite band. For the series this follows by the spectral bound, or by summing a geometric series of operators on the centered space. We exhibit a nonzero minor on the first eigenspace.

Let \(a>0\) be the first positive energy. Choose a unit eigenfunction \(e\) extremizing \(\int e^3\) on that eigenspace's unit sphere. The projection of \(e^2\) onto the eigenspace is \(c e\), by stationarity on the sphere. There must be another component of \(e^2\) at an energy outside \(\{0,a,2a\}\). Otherwise
\[
            L(e^2)=2a(e^2-1)-ac e,\qquad
            |\nabla e|^2=a(1+c e/2).
\]
This is impossible at the distinct global maximum and minimum.

Set \(l=e^{-ta}\), and let \(b_\rho\) be the squared length of the projection of \(e^2-1\) at heat multiplier \(\rho\in(0,l]\). For the witness \(u=e\) one has \(C_n=l^n\) and
\[
 K(n,i,j)=l^{n+j}\left[\sum_\rho b_\rho \rho^i-2l^{2i}\right].
\]
After division of coordinate \(i\) by \(l^{i+1}\), \(D\) becomes \(l^i-l\), and \(E\) becomes
\[
 \frac{l}{1-l}\left[\sum_\rho b_\rho
       \big((\rho/l)^i-\rho/l\big)-2(l^i-l)\right].
\]
On these three coordinates apply the linear functional with coefficients
\((2l+l^2,-1-2l,1)\). On \(x^i-x\) its value is \(x(x-1)(x-l)^2\). It kills the scaled \(D\) and gives a strictly negative value on the scaled \(E\), by the extra component proved above. Since \(D\ne0\), the witness passes. A nonzero homogeneous polynomial vanishes on a null subset of the unit sphere, so the test holds generically, simultaneously with I2.

At stride one the chosen nonzero minor remains nonzero for small tilts. Indeed I5 conjugates the tilted step to a norm-continuous family on the original space with a simple isolated top eigenvalue, continuously varying stationary vector and uniform spectral gap. The multipliers \(u\) vary continuously in sup norm and the series (A2) has a uniform geometric bound.

Finally fix one such tilt. The tilted step is trace class. In I5 the operator before normalization and unitary conjugation is \(M_{\sqrt a} e^{-tL} M_{\sqrt a}\) with \(a\) now the positive tilt weight, a Hilbert–Schmidt operator times its adjoint by splitting the smooth heat kernel at half time. In the eigenbasis each entry of \(D,E\), hence each minor, as a function of \(N\ge1\), has a representation
\[
                   \sum_{\xi} c_\xi \xi^N,\qquad
      \xi\in(0,1),\quad \sum_\xi |c_\xi|\xi<\infty.                 \tag{A4}
\]
The rates have no positive accumulation point after repetitions are combined. For detail, insert spectral projections at the three positive gaps of \(m\). The first and third exclude the constant since \(u\) is centered. Each coefficient is bounded by \(\|u\|_2^2\|u\|_\infty^2\). Each rate is a product of eigenvalues raised to the gap lengths, allowing the middle eigenvalue one. The sum over \(n\ge1\) is absolutely bounded at \(N=1\) because \(\sum_{\lambda_j<1}\lambda_j/(1-\lambda_j)<\infty\) on the centered spectrum. Products of covariances satisfy the same bounds. Products of these series preserve the stated properties. A minor nonzero at \(N=1\) therefore has a largest rate with nonzero coefficient. Dividing by that rate to the power \(N\) gives a nonzero limit by dominated convergence. This proves eventual independence, without any nonresonance assumption. \(\square\)

## 2. Three reversal identities without an observed measure

For a function \(F\) of signs \(\sigma_0,\sigma_1,\ldots\) with exponentially decreasing prefix variations, use independent fair signs as a reference and define
\[
 \mathcal A_{ij}(F)=\sum_{k\ge0}\mathbb E_0\!\left[
  F\,\sigma_k(\sigma_{k+i}-\sigma_{k+j})\sigma_{k+i+j}\right],
 \qquad \mathcal A=(\mathcal A_{i1})_{i=2,3,4}.                      \tag{A5}
\]
Here \(\sigma_0\) is the next symbol, and \(\sigma_1,\sigma_2,\ldots\) are the past in order of increasing age. The functional is bounded for the norm
\(\|F\|_\infty+\sup_k \omega^{-k}\operatorname{var}_k F\), \(0<\omega<1\), where variation uses agreement on the first \(k\) entries. Each summand is bounded by twice the variation at \(k\), by subtracting a function of the first \(k\) entries.

For any forecast function \(p\) with this regularity, range away from 0 and 1, and a reversible stationary law,
\[
  \mathcal A(\ell_p)=0,\qquad
  \ell_p=\mathbf 1_{\sigma_0=+}\log p+
                         \mathbf 1_{\sigma_0=-}\log(1-p).           \tag{A6}
\]
To prove it, take the log probability of a block of length \(2m+i+j+1\), ordered newest first. Its fair average against the triple difference in (A5) at \(k=m\) vanishes by reversal around the center. Expand the log by the chain rule from oldest to newest. Terms starting at positions \(l>m\) drop out by independence of \(\sigma_m\) under the fair signs. For \(l\le m\), replace each log conditional probability by \(\ell_p\) shifted to \(l\), appending an independent fair tail. The error summed over \(l\) is \(O(\omega^m)\), since finite conditional probabilities lie between the extremes over the omitted tail. The resulting expression is the partial sum in (A5) from zero to \(m\). This proves (A6).

For the true experiment put
\[
   h=\delta^2,\quad a_*=\mathbb E_0 p,\quad X=(p-a_*)/h,\quad
   c=\frac1{2\beta(1-\beta)},\qquad
   X_0=c\sum_{n\ge1}C_n\sigma_n .
\]
We use this normalization in the proof. The reconstruction can search directly over the affine images of any representative of the recovered address function. At fixed stride the following estimates hold as \(\delta\downarrow0\):
\[
 \begin{split}
  X&=X_0+O(\delta),\\
  \mathcal A(X)&=h c^3 E+O(h\delta),\\
  \mathcal A(X^2)&=O(\delta),\qquad
  \mathcal A(\sigma_0 X^2)=2c^2D+O(\delta).
 \end{split}                                                       \tag{A7}
\]
Here \(X\) is analytic in \(\delta\) in the exponential variation norm for some \(\omega<1\). Indeed the scaled analytic contraction in I4 applies on a fixed ball for all small complex \(\delta\). Differences between a finite truncation and the limit decay uniformly as \(O(\kappa^k)\) after \(k\) common signs. Taking \(\kappa<\omega<1\) gives convergence of truncations in the stated norm, by using the uniform error for variation indices below the truncation length and the geometric variation bound above it. The prediction differs from its baseline \(\beta+\delta\int g\) by \(\delta^2\) times a bounded analytic function by (I6).

To compute the coefficients use \(b=\beta+\delta\int g\) and \(c_i=\sigma_i/b_{\sigma_i}\), \(b_+=b,\ b_-=1-b\). On a finite past the forecast is
\[
  b+\delta\frac{\mathbb E\left[u_0\prod_{i\ge1}(1+\delta c_i u_i)\right]}
                       {\mathbb E\left[\prod_{i\ge1}(1+\delta c_i u_i)\right]},
\]
with products through the truncation and expectation over the hidden stationary path. The order-two term is \(\sum C_i c_i(0)\) times \(\delta^2\). Removing its fair average gives \(X_0\) after division by \(h\).

The first term involving three distinct past signs occurs at order four in \(p\). At ages \(n,n+i,n+i+j\) its coefficient is \(c^3K(n,i,j)\). Indeed the numerator supplies the fourfold moment and division subtracts all three pairings. Lower-order terms and derivatives of the \(c_i\)'s cannot introduce another distinct index. Thus (A5) yields the vector \(E\) as claimed, passing to the analytic limit. The square of \(X_0\) has no triple of distinct signs. In \(\mathcal A(\sigma_0 X_0^2)\) only \(k=0\) contributes, giving \(2c^2D\).

## 3. Excluding a distant calibration

By R3 and the class 1 conclusion of R4, the shape fixes the coding up to increasing affine change, or reversal of order combined with complementing every address digit. In the latter case first exchange the names of both outcomes of the competing experiment. Its forecast \(1-p'(\bar z)\) is again reversible. Consequently we need only consider candidates
\[
                 p'=a+vX,\qquad v>0,                              \tag{A8}
\]
with range in one of \(J,1-J\). In particular \(a=\mathbb E_0 p'\) stays away from \(0,1,1/2\).

We claim that for all sufficiently large fixed \(N\), every solution to (A6) of form (A8) has \(v\to0\) as \(\delta\to0\). This step prevents an unknown magnification from invalidating a local expansion.

For the limiting shape \(X_0=\sum w_n\sigma_n\), the weights satisfy \(w_n\asymp r^n>0\) with uniform constants by (A1). Suppose \(a+vX_0\) lies in one of the allowed intervals. Then \(v\le C/r\) by its oscillation. Write
\[
       A(y)=\tfrac12\log(y(1-y)),\qquad
       B(y)=\tfrac12\log(y/(1-y)).
\]
The log conditional is \(A(p')+\sigma_0B(p')\). On either interval \(B''\) has fixed nonzero sign and magnitude bounded above and below, and \(A'''\) is bounded.

Apply \(\mathcal A_{21}\). The \(k=0\) term is the difference of the two fair coefficients of \(B(a+vX_0)\) at the pairs \((2,3)\) and \((1,3)\). Their magnitudes are comparable to \(v^2w_2w_3\) and \(v^2w_1w_3\). To see this, average over the two indicated signs by taking central differences, equivalent to integrating \(B''\) on the two increments with uniform weights. The values at intermediate arguments stay in the same interval. Thus the difference has magnitude at least \(c_1v^2r^4\) for sufficiently small \(r\). At \(k\ge1\) only the \(A\) term survives. The corresponding three central differences, bounded using \(A'''\), have total magnitude at most
\[
     C v^3\sum_{k\ge1} w_k(w_{k+1}+w_{k+2})w_{k+3}
       \le C'v^3 r^7\le C'' v^2 r^6 .
\]
For sufficiently large \(N\) cancellation is impossible. This rules out every positive \(v\) at \(X_0\).

For \(X\to X_0\) at this fixed stride, feasible \(v\)'s remain bounded by the oscillation condition. A subsequence bounded away from zero would have a limiting pair \(a,v>0\) satisfying (A6) at \(X_0\), by convergence in the variation norm and smoothness of the logs on the allowed intervals. This proves the claim.

## 4. Uniqueness near the constant forecast

For (A8) write
\[
 \theta=1-2a,\qquad t'=\frac{v}{a(1-a)},\qquad
 y=t'\theta,\qquad k(\theta)=\frac{1+\theta^2}{4\theta}.
\]
Use a star for the true values, so \(v_*=h\) and \(-y_*\asymp h\). Expanding the two logs and multiplying (A6) by \(2/t'\) gives
\[
 0=F+\theta U-\tfrac y2 W-y k(\theta)V+y^2 Z(\theta,y),
 \quad
 \begin{cases}
 F=\mathcal A(\sigma_0 X), &U=\mathcal A(X),\\
 W=\mathcal A(\sigma_0 X^2), &V=\mathcal A(X^2).
 \end{cases}                                                      \tag{A9}
\]
Indeed the linear term of the normalized log is \((\sigma_0+\theta)X\), and the quadratic term is
\(-t'[(1+\theta^2)/4+\theta\sigma_0/2]X^2\). The constant-in-past terms vanish under (A5). The remainder \(Z\) is bounded and Lipschitz in \(\theta,y\) uniformly for small \(\delta,|y|\). This follows by expanding the two log series in the variation norm, an algebra norm, with \(X\) bounded and \(\theta\) in two compact intervals separated from zero. Bounds across the components follow from their positive separation.

At the true pair (A7) and (A9) give \(F=O(h)\). Since \(W\to2c^2D\ne0\), \(V=O(\delta)\), \(U=O(h)\), and all feasible solutions have \(y=o(1)\) by §3, (A9) forces \(|y|=O(h)\) for every solution. Subtract the true equation. With \(\Delta\) denoting candidate minus true values, this gives
\[
 h c^3 E\Delta\theta-c^2D\Delta y
          =O(\delta)\big(h|\Delta\theta|+|\Delta y|\big).           \tag{A10}
\]
In particular the term \(y^2Z\) costs at most \(C(h^2|\Delta\theta|+h|\Delta y|)\) by its Lipschitz bound. Independence (A3) bounds the norm of the left side below by a fixed positive multiple of \(h|\Delta\theta|+|\Delta y|\) at this stride. For sufficiently small fixed \(\delta>0\) both differences vanish.

Thus \(a=a_*\) and \(v=h\). The lower interval cannot supply a solution. The true calibration has been singled out by the three equations (A6) and the range restriction, with no observed time series or masses.

Apply this argument to the weighted step \(S\) and \(g=f/(1+\eta f)\) in I5. That theorem supplies the positive simple mode and visibility in (A1). Lemma A2 supplies independence for every sufficiently large stride. R4 supplies the address reconstruction at sufficiently weak readout, with the range in \(J\) by the bias. After the unique affine calibration is found, R3 supplies the stationary word law and I5 unweights it. This proves A1.

The affine restriction is substantive. A general monotone homeomorphism of a real Cantor set can send any ordered Cantor coding to any other, by matching addresses and interpolating linearly across gaps. The proof uses reversibility to remove two scalar degrees of freedom and a possible reflection. It does not infer a preferred metric from the abstract full shift.
