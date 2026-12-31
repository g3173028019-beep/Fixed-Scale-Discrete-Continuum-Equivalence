# Which powers of the stationary density are integrable?

Use the cosine forecast, the parameter neighborhood and the notation of [Theorem 15](overlap-law.md). In particular \(\nu_r\) is the actual symbolic law, \(\mu_r\) its scalar forecast projection, \(\psi_r\) the pressure-zero log conditional probability, \(\phi_r\) the log contraction potential, and \(W_w\) the cylinder hull width. The affine change from the scaled coordinate to a probability changes none of the conclusions. We use the full-shift Gibbs bounds and pressure derivatives recorded in [the dimension calculation](dimensions.md).

## Results

For fixed sufficiently small positive strength, in the window \(r=1/2+\epsilon^2/2+\rho\epsilon^4,\ |\rho|\le1\), put
\[
       B=3-\tfrac15+\tfrac1{252},\qquad
       \mathcal Q(p)=\mathcal P(p\psi-(p-1)\phi).
\]

* At **every** \(\rho\le\rho_M\) the stationary law is singular, including equality. Throughout the window it has **no square-integrable density**, even where the support is an interval and the law is absolutely continuous.
* For \(\rho>\rho_M\) there is a unique second root \(1<p_*<2\) of \(\mathcal Q(p)=0\), with
  \[
                 p_*=\frac{4(\rho-1/60)}{B}+O(\epsilon^2).
  \]
  For almost every such \(\rho\) the law has a density in \(L^p\) exactly for \(1\le p<p_*\). The obstruction at and above \(p_*\) holds for **every** such \(\rho\). At the top of the window the leading critical power is about \(1.40\).
* More generally in a fixed sufficiently small neighborhood of \(r=1/2\), define \(R_p\) for \(1<p\le2\) by
  \[
                  \mathcal P(p\psi-(p-1)R_p\phi)=0 .
  \]
  For almost every \(r\), simultaneously for \(1<p\le2\), the Rényi dimensions of the stationary forecast law are
  \[
    \lim_{j\to\infty}
       \frac{-\log\sum_{I\in\mathcal D_j}\mu_r(I)^p}
            {(p-1)j\log2}
              =\min(1,R_p),                                      \tag{1}
  \]
  where \(\mathcal D_j\) is the dyadic partition of width \(2^{-j}\). In particular \(R_p>1\) implies an \(L^p\) density almost everywhere in parameter. In the window,
  \[
            R_p=1+\frac{2\rho-1/30-p B/2}{\log2}\epsilon^4
                     +O(\epsilon^6).
  \]
  Thus the generic law can have local dimension one and strictly smaller correlation dimension \(R_2\).

All parameter exceptions refer to fixed \(\epsilon>0\). Nothing here excludes an exceptional parameter at any specified value of \(r\) in a generic assertion. Section 5 gives quantitative estimates on the size of the exceptional sets in Theorem 15.

## 1. Fixed-parameter obstructions

Suppress \(r\) and set \(U=\psi-\phi\). Assume first that the projected density \(f\) is in \(L^p\), \(p>1\). The projection of the restricted measure on a symbolic cylinder \([w]\) has a density \(f_w\) supported in its hull. It has mass \(\nu[w]\). For any collection of disjoint symbolic cylinders,
\[
             \int f^p\ \ge\ \sum_w\int f_w^p
                    \ \ge\ \sum_w\nu[w]^p W_w^{1-p}.             \tag{2}
\]
Here disjointness is needed only before projection. Positivity gives the first inequality even with arbitrarily many projected overlaps. On a full level the last sum is comparable to \(\exp(n\mathcal Q(p))\) by (34) and the Gibbs bounds. Thus \(\mathcal Q(p)>0\) rules out an \(L^p\) density.

When \(\mathcal Q(p)=0\), let \(\lambda\) be the Gibbs law of \(p\psi-(p-1)\phi\). If \(\lambda\ne\nu\), there are unions \(E_n\) of length-\(n\) cylinders with \(\nu(E_n)\to0\) and \(\lambda(E_n)\to1\). For example use the empirical frequency of a finite word on which the two ergodic laws differ. The projected subdensities of these unions are bounded by \(f\) and tend to zero in \(L^1\), so they tend to zero in \(L^p\) by truncating \(f\) at a large fixed value. But (2) for the subdensities gives a lower bound comparable to \(\lambda(E_n)\). This contradiction excludes the endpoint whenever the tilted law differs.

For (1), stop each symbolic path at the first \(W_w\le2^{-j}\). Relative child widths are bounded below, so \(W_w\asymp2^{-j}\). Each stopped cylinder meets at most a bounded number of grid cells, and the projected masses add. Consequently
\[
        \sum_{I\in\mathcal D_j}\mu(I)^p
                  \ \gtrsim\ \sum_{w\text{ stopped}}\nu[w]^p
                  \ \asymp\ 2^{-j(p-1)R_p}.
\]
The last comparison sums the cylinder masses of the Gibbs law for \(p\psi-(p-1)R_p\phi\) over the stopping partition. Together with the ambient bound one this gives the upper dimension bound at every parameter.

## 2. The moving law and an annular \(L^p\) estimate

Here is the key sufficiency statement. Fix \(1<p\le2\), a reference \(r_0\), and \(0<d<\min(2,R_p(r_0))\). For a smooth Fourier multiplier supported on a compact annulus, let \(A_T\) denote the dilate with multiplier \(\omega(\xi/T)\), \(T=2^j\). Given any \(\delta>0\), on some neighborhood \(I'\) of \(r_0\) we have
\[
         \int_{I'} \|A_T\mu_r\|_p^p\,dr
                   \le C T^{(p-1)(1-d)+\delta}.                  \tag{3}
\]
The measure moves with the parameter. Grouping by the largest contribution along each path avoids requiring a common typical mass bound.

Use \(J=\lceil C_* \log T\rceil\) and replace each length-\(J\) cylinder by a fixed representative with its actual \(r\)-dependent mass. The replacement has \(L^p\) error after convolution at most \(C T^{2-1/p}\kappa^J\) by the \(L^p\) norm of the derivative of the dilated Schwartz kernel and the uniform state contraction. Choose \(C_*\) large enough to make this \(O(T^{-4})\) and ensure \(W_w\le1/T\) at depth \(J\). This choice precedes shrinking the parameter interval.

In the following definition take **all** widths and masses at \(r_0\). Include the empty prefix, and for a length-\(J\) word \(z\) set
\[
       X(z)=\max_{w\preceq z} \nu_0[w]\,K_T(W_w),\qquad
       K_T(W)=\min(T,T^{-1}W^{-2}),
       \qquad \nu_0=\nu_{r_0}.
\]
Group the words by \(x\le X(z)<2x\) for dyadic \(x\). There are \(O(1+\log T)\) groups since \(c/T\le X(z)\le T\). For one group \(E\) let \(M=\nu_0(E)\), and denote the finite projected submeasure by \(\sigma_{E,r}\). Uniformly on a sufficiently small interval of diameter \(\Delta\) around \(r_0\),
\[
 \begin{split}
     \|A_T\sigma_{E,r}\|_1&\le C e^{CJ\Delta}M,\\
     \int_{I'}\|A_T\sigma_{E,r}\|_2^2\,dr
           &\le C(1+J)^C e^{CJ\Delta} x M .                      \tag{4}
 \end{split}
\]
Here \(I'\) lies inside that interval with a smooth cutoff equal to one on \(I'\). The first bound uses the kernel \(L^1\) norm and (37). For the second use (38) with Fourier bump \(|\omega|^2\). By (34) the minimum width on the integration interval is at least \(W_w(r_0)e^{-C(1+J)\Delta}\), so a pair with longest common prefix \(w\) costs at most the common prefactor times its reference mass product times \(K_T(W_w(r_0))\). At any depth, sum over one representative \(z\in E\) and all paired representatives sharing that prefix. The second mass sum is \(\le\nu_0[w]\), and \(\nu_0[w]K_T(W_w)\le 2x\). The diagonal obeys the same estimate at depth \(J\) since \(K_T(W_z)=T\). Summing over depths gives (4).

Interpolate the two bounds over space and parameter using \(\int |g|^p\le(\int |g|)^{2-p}(\int |g|^2)^{p-1}\). Summing the groups costs only a power of \(1+J\), so the right side of (3) before absorbing these factors is bounded by
\[
 C(1+J)^C e^{CJ\Delta}\int X^{p-1}\,d\nu_0+O(T^{-4}).
\]
For \(0<d<2\), \(K_T(W)\le W^{-1}(TW)^{1-d}\). Bounding the maximum by a sum after taking the power gives
\[
    \int X^{p-1}\,d\nu_0
       \le T^{(p-1)(1-d)}
            \sum_{l=0}^J\sum_{|w|=l}
                    \nu_0[w]^p W_w^{-(p-1)d}.
\]
The sum is uniformly bounded because \(\mathcal P(p\psi_0-(p-1)d\phi_0)<0\). Shrink \(\Delta\) to absorb the exponential and polynomial prefactors in \(T^\delta\). This proves (3).

## 3. Recovering densities and dimensions

Choose a smooth compactly supported low-frequency multiplier equal to one near zero. Its successive dyadic differences are of the annular form in (3). Markov's inequality and summation in the dyadic index give \(\|A_T\mu_r\|_p^p\le T^{(p-1)(1-d)+2\delta}\) eventually for almost every parameter in \(I'\). If \(d>1\), take \(\delta\) so the exponent is negative. The successive increments are summable in \(L^p\), and the low-frequency approximations converge to the measure as distributions. This proves existence of an \(L^p\) density.

If \(0<d<1\), sum the increments through frequency \(T\). The resulting smooth low-pass approximation has \(p\)-th power of its norm bounded by \(C_r T^{(p-1)(1-d)+2\delta}\). This bound also holds for \(k_T*\mu_r\), where \(k_T(x)=Tk(Tx)\), \(k\) is nonnegative Schwartz, positive on \([-1,1]\), and its Fourier support lies inside the region where the original low-pass multiplier is one. Such \(k\) is obtained by squaring the modulus of a sufficiently broad band-limited Schwartz function nonzero at zero. Apply Young's inequality to the low-pass approximation. On each grid cell of length \(T^{-1}\), the convolution is at least \(cT\) times that cell's mass. Therefore
\[
            \sum_{I\in\mathcal D_j}\mu_r(I)^p
                          \le C_r T^{-d(p-1)+2\delta}.
\]
Take countable neighborhood covers for rational \(d,\delta\), then let \(d\) approach \(\min(1,R_p(r))\) and \(\delta\downarrow0\). This proves (1) for each fixed \(p\). Use a countable dense set of powers including \(2\), monotonicity of the grid Rényi entropies in \(p\), and continuity of \(R_p\) to obtain the simultaneous dimension statement. In the window the density assertion below \(p_*\) follows by taking a rational power strictly between the desired power and \(p_*\), using compact support.

## 4. Endpoints and the location of the critical power

In the stated window set \(F(s)=\mathcal P(\psi+s U)\), \(U=\psi-\phi\). Its first derivative at zero is \(\chi-h\). By (13) and the Hessian calculation in [the dimension note](dimensions.md), the leading nonconstant part of \(U\) is \(\epsilon^2\sum_{k\ge1}(3\,2^{-k}-2^{-3k}/2)s_0s_k\). Its fair-sign asymptotic variance coefficient is \(B\). The potentials are even in \(\epsilon\) for this letter by translation by \(\pi\). Hence, uniformly on bounded \(s\)-intervals,
\[
     F''(s)=B\epsilon^4+O(\epsilon^6),\qquad
     F'(0)=\left[-2\rho+1/30+B/2\right]\epsilon^4+O(\epsilon^6)
\]
using (33) and its dimension expansions. Thus
\[
      \mathcal Q(p)=F(p-1)
       =(p-1)\epsilon^4[1/30-2\rho+p B/2+O(\epsilon^2)] .          \tag{5}
\]
The positive curvature excludes equality of the tilted law and \(\nu\): equal laws at two slopes would give equal derivatives of \(F\). At \(p=2\) the bracket is positive for all \(|\rho|\le1\). If \(\rho>\rho_M\), \(F'(0)<0\), giving the unique second zero by convexity and the uniform strict curvature up to \(p=2\). Equation (5) gives the displayed \(p_*\). Varying the dimension variable in the defining pressure of \(R_p\) has derivative \((p-1)(\log2+O(\epsilon^2))\), giving its expansion. Equations (2)–(4) now prove the claimed integrability classification.

At \(\rho=\rho_M\), \(F'(0)=0\) and \(F''(0)>0\). We claim \(\sup_n S_n U=\infty\) for \(\nu\)-almost every past. Here \(S_n U=\sum_{j=0}^{n-1}U\circ\sigma^j\). Boundedness above is shift invariant and \(\nu\) is ergodic. If bounded above almost surely, then for each fixed \(M>0\) the variables \(\exp(M S_n U/\sqrt n)\) have limsup at most one almost surely. On the other hand, for small real \(t\) the Gibbs bounds give
\[
           c\,e^{n F(t)}\ \le\ \int e^{t S_n U}\,d\nu
               \ \le\ C\,e^{n F(t)}
\]
with constants uniform in \(n,t\). Indeed the partition sums of \(\psi+tU\) have uniform distortion and multiplicative bounds since the variations sum uniformly near zero. Using \(t=2M/\sqrt n\) gives a uniform second moment bound for the variables at fixed \(M\). Hence the limsup of their expectations is at most one by truncation. Using \(t=M/\sqrt n\) instead gives liminf at least \(c\exp(M^2 F''(0)/2)>1\) for sufficiently large fixed \(M\). This proves the claim.

By (34), \(\nu[w]/W_w\asymp\exp(S_n U)\) along a past. The ball centered at its forecast of radius \(W_w\) contains its cylinder. Thus the upper length density of \(\mu_r\) is infinite at \(\mu_r\)-almost every point. Differentiation of finite measures on the line rules out any absolutely continuous part. Below \(\rho_M\) singularity already follows from Theorem 15.

## 5. How large can the exceptional parameter sets be?

Fix \(1<d<2\). Within \(\{r:D_*(r)\ge d\}\) the parameters failing absolute continuity have Hausdorff dimension at most \(2-d\). Within \(\{r:S(r)\ge d\}\) the parameters failing positive support length have the same bound. More generally, on either superlevel set with \(0<s<1,\ s<d<2\), failure of the corresponding lower dimension bound \(s\) has exceptional parameter dimension at most \(1+s-d\) when this number is nonnegative. Here the measure claim concerns the lower local dimension almost everywhere. These bounds use \(r\) as parameter and transfer to \(\rho\) by its affine change at fixed strength.

To prove this, take the nonnegative annular squared Fourier integral \(f_T(r)\) of the finite approximation to one fixed typical piece from [Theorem 15, §3](overlap-law.md), multiplied by its smooth nonnegative parameter cutoff. Use the actual law for \(D_*\) and the fixed reference equilibrium for \(S\). For \(d'<d\) arbitrarily close to \(d\), the estimates there give \(\int f_T(r)\,dr\le C T^{1-d'}\) after choosing the neighborhood sufficiently small. Moreover, for every integer \(k\ge1\),
\[
                     \|f_T^{(k)}\|_\infty\le C_k T^{k+1}.
\]
Indeed the retained representatives are independent of \(r\), their projected coordinates have uniformly bounded derivatives of each fixed order by analytic contraction, and each differentiated depth-\(J\) cylinder mass is bounded by \(C_k(1+J)^k\) times that mass by the heat kernel product rule. Since \(J=O(\log T)\), allocating \(l\) derivatives to the mass costs at most \(C_l T^l\). The frequency integration costs \(O(T)\).

Let \(\eta\) be any probability on the parameter interval with \(\eta(B(x,u))\le C u^\alpha\). Smooth \(f_T\) at width \(v=T^{-1-\tau}\), \(\tau>0\), by a compactly supported smooth kernel of integral one with the first \(k-1\) moments zero. Signed kernels of this kind follow by taking a polynomial times a positive bump and solving its moment system. Taylor's formula and convolution against \(\eta\) give
\[
        \int f_T\,d\eta
            \le C v^{\alpha-1}\int f_T\,dr+C_k v^k T^{k+1}.
\]
The first term uses \(f_T\ge0\) and the bound on the absolute kernel. For \(\alpha>1+s-d\), choose \(d'\) close enough to \(d\), then \(\tau\) small and \(k\) large. Multiplication by \(T^{s-1}\) now gives dyadic summability. For \(s=1\) use \(\alpha>2-d\). The approximation errors are uniform, so the rest of the piecewise Fourier argument applies with parameter measure \(\eta\). Countable covers and the Frostman lemma give the dimension bounds. One may apply that lemma directly to the Borel sets of failure of the piecewise Fourier sums, which contain the asserted exceptions.

The same \(2-d\) exceptional bound holds for failure of an \(L^p\) density on \(\{R_p\ge d\}\), for each fixed \(1<p\le2,\ 1<d<2\). Apply the smoothing estimate separately to the squared annular \(L^2\) norms in (4). Their derivative bounds have the extra factor \(e^{CJ\Delta}M^2\), by retaining both group masses in the product rule. Since \(M\le1\) and \(x\gtrsim T^{-1}\), the Taylor error is absorbed into (4) by choosing \(k\tau>2\). The parameter measure therefore costs at most \(T^{(1+\tau)(1-\alpha)}\) in the second line of (4), and no extra power in the first. After interpolation (3) holds with exponent \((p-1)[1-d'+(1+\tau)(1-\alpha)]+\delta\) for any \(d'<d\) sufficiently close to \(d\). This is negative for \(\alpha>2-d\) after choosing \(\tau,\delta\) small, as required.
