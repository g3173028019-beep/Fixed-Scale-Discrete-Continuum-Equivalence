# From discounted marginal laws to the whole process

The dimensions in [Theorem T](transfer.md) identify pressure, which need not determine a stationary law. Here is an inverse from another part of the same observation. It uses the **one-dimensional distribution** of the vertical coordinate at each discount, without pairing samples across discounts, observing ranks or measuring joint laws across times.

**Theorem M.** Let a stationary binary process have strictly positive Hölder conditional probabilities \(q,1-q\) as in [L2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/regularity2.md). Write
\[
 U(sz)={\bf1}_{s=+}-q(z),\qquad
 R_t=(1-t)\sum_{j\ge0}t^j U\circ\sigma^j .
\]
If the distribution of \(q\) is singular with respect to length, allowing atoms, the marginal distributions of \(R_t\) at **any sequence of distinct known discounts tending to one** determine the entire stationary law. The competing process need not be assumed singular. If both processes satisfy
\[
       \eta\le q\le1-\eta,\qquad \eta\ge(\sqrt2-1)/2,
\]
even the numerical discount labels can be omitted. The distributions then determine the matching labels. Reversing the vertical orientation permits simultaneous interchange of symbols.

This works at **every sufficiently small positive critical cosine strength**. The forecast is singular at each such strength by [the critical fluctuation argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md), and conditional probabilities are uniformly near \(1/2\). It also works at \(h<\chi\) by the typical-cylinder upper bound. Neither parameter is an input to the inverse.

This identifies all joint forecast and history laws. Whether the conditional law of a history given its single undiscounted forecast is almost surely a point mass remains a separate question.

## 1. A series of singular random variables

Let \((X_j)_{j\ge0}\) be uniformly bounded real random variables and put \(S(t)=\sum_{j\ge0} t^j X_j\). If the coordinate marginals are singular with respect to length, the separate laws of \(S(t)\) for all sufficiently small positive \(t\) determine the joint law of the entire sequence. In a stationary comparison it suffices that the first coordinate in one law be singular, since passage to zero identifies this marginal for both.

The key fact is that
\[
                    \sum_{r=0}^n D^r m_r=0
\]
for finite singular signed measures on the line implies \(m_r=0\) for all \(r\). Integrate \(n\) times in distributions. A primitive of each measure is locally integrable, and the integration ambiguity is a polynomial. Thus \(m_n\) is absolutely continuous as well as singular and vanishes. Descend in \(n\). Dense singular supports cause no problem.

Suppose we know, separately for each small \(t>0\), the joint law of
\[
 (H,Y(t)),\quad H=(X_0,\ldots,X_{j-1}),\quad
 Y(t)=X_j+tZ(t),\quad Z(t)=\sum_{l\ge0}t^l X_{j+1+l}.
\]
At \(j=0\) this is the data with \(H\) empty. Passage to zero gives the joint law of \((H,X_j)\). For continuous \(g\) on the bounding box of \(H\) and smooth compactly supported \(f\) on the line, the Taylor coefficient of order \(n\ge1\) of \(\mathbb E[g(H)f(Y(t))]\) is
\[
    \sum_{r=1}^n \frac1{r!}\,
    \mathbb E\left[g(H)f^{(r)}(X_j)[t^{n-r}]Z(t)^r\right].
 \tag{M1}
\]
Finite Taylor expansion with uniform remainder suffices by boundedness. In comparing two sequences each difference is the integral of \(f^{(r)}\) against a signed singular measure in \(X_j\). The derivatives lemma forces equality separately for each \(r\). Varying \(n\) at fixed \(r\ge1\) thus identifies every Taylor coefficient of
\[
            \mathbb E[g(H)u(X_j)Z(t)^r]
\]
for every continuous \(u\). These functions are analytic on \(|t|<1\), by uniform absolute convergence on compact subdisks. Order zero was already known. Polynomial approximation on bounded boxes identifies the full law of \((H,X_j,Z(t))\) at every real \(0<t<1\), completing the induction.

The singularity condition matters for this general lemma. On a cube with coordinates \(x_0,x_1,x_2\) take a smooth compactly supported function \(b\) in its interior with \(g=(\partial_1^2-\partial_0\partial_2)b\ne0\). Perturb the uniform density by \(\pm\epsilon g\) for sufficiently small \(\epsilon>0\). These distinct probabilities have identical projections by \(x_0+t x_1+t^2 x_2\) for every real \(t\), by two integrations by parts. Appending zero coordinates gives a nonstationary counterexample.

## 2. Bringing measurements near one back to zero

Let \(X_j=V\circ\sigma^j\) under a mixing full-shift Gibbs probability \(\nu\) with \(V\) Hölder. For every \(n\ge1\),
\[
                  m_n(t)=(1-t)^n\mathbb E S(t)^n
\]
extends analytically across \(t=1\). Analyticity is needed separately at each order.

Group the \(n\) times by distinct indices \(i_1<\cdots<i_l\), with multiplicities \(r_1,\ldots,r_l\) summing to \(n\). The sum over \(i_1\ge0\) gives \(1/(1-t^n)\) by stationarity. The gap \(i_{j+1}-i_j\) carries weight \(t^{d_j(i_{j+1}-i_j)}\), with \(d_j=\sum_{u>j}r_u\). For the normalized transfer operator \(L\) use
\[
        K_d(t)=\sum_{b\ge1}t^{db}L^b=t^d L(I-t^dL)^{-1}.
\]
Starting with \(V^{r_1}\), successively apply \(K_{d_j}(t)\) and multiply the output by \(V^{r_{j+1}}\). Integrate the final function against \(\nu\) and multiply by the multinomial coefficient and \(1/(1-t^n)\). By the transfer identity this gives exactly the contribution for those multiplicities. In the spectral splitting \(L=\Pi+N\) on Hölder functions, \(\Pi f=\int f\,d\nu\), \(\Pi N=N\Pi=0\) and \(N\) has spectral radius less than one. Thus
\[
    K_d(t)=\frac{t^d}{1-t^d}\Pi+t^d N(I-t^dN)^{-1}
\]
has at most a simple pole at one. The entire term has pole order at most \(l\le n\) before multiplication by \((1-t)^n\), proving the assertion.

An accumulating sequence of exact readings at one identifies every moment near one by analytic uniqueness and then on \(0<t<1\) by continuation. Boundedness at fixed \(t\) makes the moment problem determinate. Removing \(1-t\) gives the data of §1. This gives no stability guarantee for noisy readings.

For Theorem M take \(V=U\). Its marginal is singular since \(U\) lies in either \(-q\) or \(1-q\) according to the newest sign. The sign of each innovation determines that symbol pointwise. Section 1 therefore recovers every finite word probability. Full support and continuity identify the continuous conditional probabilities everywhere.

## 3. Removing the discount labels

Put \(v=\int q(1-q)\,d\nu\). Orthogonality from \(LU=0\) gives \(\mathrm{Var}(R_t)=v(1-t)/(1+t)\). Thus matching equal marginal laws forces \(w(t')=c w(t)\) for \(w(t)=(1-t)/(1+t)\), \(c=v/v'\). Exchange models if needed so \(c\le1\). The matching is along the analytic change
\[
         t'=\frac{t+\beta}{1+\beta t},\qquad \beta=\frac{1-c}{1+c}.
\]
Section 2 gives equality of all moments under this substitution for \(0\le t<1\). At zero this yields \(U\stackrel{\rm law}=R'_\beta\). The bound \(4\eta(1-\eta)\le c\) gives \(\beta\le\eta\) under the stated condition.

If \(\beta>0\), let \(x\) be the maximum of the common support. It is positive and \(x\le1-\eta\). On the second side the maximum occurs at a plus branch since the two branch values differ by \(1-\beta\) for the same tail. The other branch realizes \(x-(1-\beta)\le0\) in the support. Full support and continuity justify this even at individual extremizing sequences. Zero is excluded on the first side, and each negative innovation there occurs with its translate by \(+1\) at the same tail. Thus \(x+\beta\) belongs to the common support, a contradiction. Consequently \(\beta=0\), \(c=1\) and corresponding labels agree.

## 4. Independent check of Theorem T

I find no gap in [the pressure proof](transfer.md), including T4 and T6–T8. The following checks record the dependence on frequency and iteration depth.

* In T4 the weighted phase on the first \(l\) symbols is integrated by \(L_{b_{l-1}}\cdots L_{b_0}\) applied to the conditional density times the prefix correction phase. Only this initial function needs a uniform Hölder norm. The residual phase has modulus one after transfer. Conjugating the moving spectral projections to the fixed splitting leaves a strict uniform contraction on the complement in an equivalent norm. The changes of basis cost \(\exp(O(\sum|\Delta b_j|))\). On the annulus, \(a\sum b_j^2\) converges as a quadratic form to the positive definite Gram integral of the distinct exponentials. At larger frequencies the first entrance under \(D^m\) gives norm at least \(\delta e^{-a\max\beta_i}\), so T3 and conditional averaging really do reduce uniformly to this annulus.
* In T6 the outer Fourier integral for the narrower smoothing pays \(d^{-1}t^{-2k}\) by a linear substitution. The derivative of the wider smoothing pays \(t^{-2(k+1)}\). In the notation of T6 any \(\kappa>0\) with \(\kappa(B+(2k+6)b)<\gamma\) suffices for the \(O(t^4)\) error, including rounding of \(m\).
* In T7 every continuation of a counted block lies in \(x+QB_{3M}\), and the smaller Gaussian has chance bounded below of displacing it by a vector in \(QB_M\). Cancellation of \(d\) against the volume of \(QB_{4M}\) is essential. The exact identity \({\cal A}f=g\) follows by applying the affine block map to the already smoothed tail. The support estimate \(M+3Mt\le2M\) ensures the padding can be cut off with no error beyond the ball.
* Iterating positivity costs only \(L^n\) and a single factor \(O(1/t)\). If \(n\) is minimal with \(Mt^n\le s\), every ellipsoid axis fits under \(s\), and \(n\le1+\log(M/s)/|\log t|\). The covering multiplicity cancels \(d^n\) and gives precisely the exponent loss in T8. Keeping the one-time constant dependent on \(a\) is legitimate when taking dimension at fixed \(a\).

The Gibbs tilt in the graph estimate cancels the inverse-volume factor \(e^{naB}\) from the vertical ellipsoid. The resulting exponentially small error determines all algebraic coefficients but need not vanish identically. The inverse in §§1–3 uses marginal laws, which contain more information than those coefficients.
