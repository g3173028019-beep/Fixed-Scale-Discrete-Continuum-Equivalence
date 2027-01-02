# The dimension and a cubic cost from predictions across one cut

Fix a flat \(d\)-torus with Haar probability and a positive heat tick \(\tau\). Write \(e_p\) for its characters and \(K e_p=e^{-\tau Q(p)} e_p\) for a positive definite quadratic form \(Q\) on the dual coordinates. The microscopic spacing does not enter the following limits. The only quantity sent to zero is a tolerance for predicting the law.

Suppose a finite probability alphabet \(f_i\) on the torus is trigonometric and its complex linear span contains **every** character in its joint Fourier support \(S\). Include the unit and delete identically zero letters. Let \(\Lambda=\langle S\rangle_{\mathbb Z}\), \(k=\operatorname{rank}\Lambda\ge1\), \(E=\mathbb R\Lambda\), \(C=\operatorname{conv} S\). Thus \(S=-S\) and \(C\) is a symmetric convex body in \(E\). Use Lebesgue measure on \(E\) normalized to lattice covolume one.

Given the two strict halves of one stationary observed sequence, omit time zero. Read the past backwards and the future forwards. The two sequences have the same law \(\nu\). Write \(\Psi(y,z)\) for their joint density relative to \(\nu\otimes\nu\) and \(D\) for its operator on \(L^2(\nu)\). These data are determined by the observed sequence alone. They are also common to every exactly matching countable model, regardless of jumps, tails and support symmetry.

Define a homogeneous cost on \(E\) by
\[
     A(p)=\inf_{\gamma}\int_0^T Q(\gamma(s))\,ds,\qquad
        \gamma(0)=0,\quad\gamma(T)=p,\quad\dot\gamma\in C
                         \quad\text{almost everywhere},           \tag{PC1}
\]
where \(T>0\) is free and the paths are absolutely continuous. Put \(V=\operatorname{vol}_\Lambda\{p:A(p)\le1\}\).

**Theorem PC.** The density exists, is bounded and uniformly positive. Its operator is positive and trace class. Count eigenvalues with multiplicity. Then
\[
           \#\{\lambda_j(D)\ge e^{-u}\}
                \sim V\left(\frac{u}{2\tau}\right)^{k/3}
                               \qquad(u\to\infty).                 \tag{PC2}
\]
The same asymptotic holds for the minimum number of separated terms \(a_j(y)b_j(z)\) required to approximate the joint density within \(e^{-u}\) in essential supremum. It also holds if error is measured in total variation of the joint probability and the approximants are arbitrary finite-rank signed measures, even with factors singular to \(\nu\). The positivity-constrained prediction experiment is treated in §4.

This measures the rank of the observable lattice, which can be smaller than ambient dimension. It detects exactly the minimum smooth dimension because the observed tuple separates the effective \(k\)-torus, so [HD](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/heat-return.md) applies there. The exponent can be read without labels on either half when the two sigma-fields and their joint probability are retained. Counting singular values instead of eigenvalues allows different identifications of the two halves.

## 1. The uniform lattice action

The cost \(A\) satisfies
\[
  A(rp)=r^3 A(p)\quad(r\ge0),\qquad
       c|p|^3\le A(p)\le C_1 |p|^3 .
\]
Rescale both space and duration. The final stretch of length comparable to \(|p|\) stays at distance at least \(|p|/2\) from zero by bounded speed. The straight segment gives the upper bound. Appending a straight segment to a near minimizer proves
\[
     |A(x)-A(y)|\le C_2 |x-y|(|x|+|y|)^2.
\]
In particular \(A\) is continuous. Its unit level set has zero \(k\)-dimensional measure by radial homogeneity. Hence lattice counting by Riemann sums gives
\[
                       \#\{p\in\Lambda:A(p)\le R\}
                                     \sim V R^{k/3}.              \tag{PC3}
\]

We record two path bounds. For every \(\eta>0\), for all sufficiently large \(p\in\Lambda\), there is a discrete path \(p_0=0,\ldots,p_m=p\) with increments in \(S\), length at most \(C_\eta |p|\) and
\[
                        \sum_{j=1}^m Q(p_j)
                              \le A(p)+\eta |p|^3 .               \tag{PC4}
\]
To prove this choose a finite net on the unit sphere and a near minimizing path at each net point. Polygonal interpolation on short time intervals has velocities in \(C\), with uniformly small change of cost for this finite list. Rescale each polygon by \(R=|p|\) in space and time. For one piece of duration \(Rl\) and velocity \(\sum_s a_s s\), take \(\lfloor Rl a_s\rfloor\) copies of each increment \(s\), in any order. Endpoints have error bounded by a constant per piece. In the scaled-down coordinates the deviation from the polygon within a piece is at most twice its duration times the velocity bound plus \(O(1/R)\), so sufficiently short pieces give the required integral accuracy. Finally any lattice displacement \(z\) has a word of length at most \(C_3 |z|\) in \(S\) by expanding a lattice basis. Correcting the final displacement therefore costs \(O(\delta R^3)+O_\delta(R^2)\) for net mesh \(\delta\). Choose the net, path and polygon errors before \(R\). This proves (PC4).

In the other direction, for \(R=|p|\ge1\), any backward path \(p=p_0,p_1,\ldots\) taking steps in \(S\) has among its first \(\lceil L_\eta R\rceil\) terms a partial sum of costs at least \(A(p)-\eta R^3\). More precisely the sum of the first \(\lceil L_\eta R\rceil\) costs is already this large. If the path avoids the ball of radius \(\delta R\), this is immediate by choosing \(L_\eta\) large. If it enters that ball, prepend a straight line from zero to the entrance point and follow the path in reverse to \(p\). The extra cost is at most \(C_1\delta^3 R^3\). Linear interpolation of the reversed steps changes the corresponding sum by at most \(O_{L_\eta}(R^2)\), since each step has bounded length and all points have norm \(O_{L_\eta}(R)\). This proves the lower estimate for large \(p\), choosing \(\delta\) first.

## 2. Half histories

For a future cylinder \([w]\) let
\[
     a_w(x)=K M_{f_{w_1}}K M_{f_{w_2}}\cdots K M_{f_{w_m}}1(x).
\]
The map \(B:L^2(\nu)\to L^2(\mathbb T^d)\) taking the cylinder indicator to \(a_w\) is conditional expectation given the present hidden state. For every cylinder the quotient \(a_w(x)/\nu[w]\) lies between the uniform lower and upper bounds of the positive kernel of \(K\). These bounds pass to conditional measures on infinite futures by cylinder approximation. Thus \(B\) has a bounded positive density relative to the product probabilities, and \(D=B^*B\) by conditional independence and reversal. All its rows have mass one. Set \(\beta_p=B^*e_p\). They vanish off \(\Lambda\).

**Exponential profile.** Uniformly in \(p\) as \(|p|\to\infty\) in \(\Lambda\),
\[
     \|\beta_p\|_\infty\le \exp[-\tau A(p)+o(|p|^3)] .           \tag{PC5}
\]
To see this, take any cylinder. The cost of stripping a leading symbol in the normalized Fourier recursion is at most a fixed factor. Indeed
\[
 \frac{|\widehat a_{iw}(p)|}{\nu[iw]}
   \le c^{-1}e^{-\tau Q(p)}\sum_{s\in S}
       |\widehat f_i(s)|\frac{|\widehat a_w(p-s)|}{\nu[w]} .
\]
Here \(\nu[iw]/\nu[w]\ge c>0\) by the uniform heat lower bound and the minimum of the positive letter integrals. The empty suffix is permitted. For short cylinders pad at the end by blank symbols. Stop after \(\lceil L_\eta|p|\rceil\) steps and use \(|\widehat a_w(v)|\le\nu[w]\) at the terminal frequency. The backward bound gives the estimate, since summing all paths costs at most \(C^{1+L_\eta|p|}\). The cylinder averages bound the essential supremum by martingale convergence. As \(\eta\) was arbitrary this proves (PC5).

**Exact dual tests.** For every \(p\) one can find a bounded complex cylinder function \(g_p\) with
\[
           B g_p=e_p,\qquad
                 \|g_p\|_\infty\le \exp[\tau A(p)+o(|p|^3)] .    \tag{PC6}
\]
Use (PC4). Each increment \(s\) can be read by one signed complex combination of letters with coefficients bounded by a common constant. Put the increments in reverse chronological order. The product statistic has conditional expectation \(\exp(-\tau\sum_{j=1}^m Q(p_j))e_p\) by successive applications of \(K\). Divide by that scalar and take the best available bound. Equivalently all estimates involving (PC6) can first fix \(\eta>0\), use lengths \(O_\eta(|p|)\), and then let \(\eta\downarrow0\).

## 3. Rank and error

Parseval gives
\[
                  \Psi(y,z)=\sum_{p\in\Lambda}
                             \beta_p(y)\overline{\beta_p(z)}
\]
up to the harmless conjugation convention, with \(\beta_0=1\). This series converges absolutely in the uniform essential norm by (PC5). Conjugate pairs can be written with two real terms. Truncate at \(A(p)\le(1+\eta)u/(2\tau)\). Equations (PC3) and (PC5) make the uniform error \(o(e^{-u})\) for fixed \(\eta>0\), by grouping the tail in unit cost shells. This is the upper count for the eigenvalues and both approximation problems.

Conversely take all \(p\) with \(A(p)\le(1-\eta)u/(2\tau)\). There are \(m\sim V((1-\eta)u/(2\tau))^{k/3}\). On their tests (PC6) the joint matrix equals the \(m\times m\) identity. If the joint law is replaced by any finite sum of products of finite signed measures within \(e^{-u}\) in total variation, the matrix perturbation has operator norm at most
\[
                    2m\,e^{-u}\max_p\|g_p\|_\infty^2=o(1).
\]
The test matrix must still have rank \(m\). The same estimate uses \(L^2\) norms in place of the supremum for an operator-norm error, so applies also to the spectral truncation retaining only eigenvalues at least \(e^{-u}\). Let \(\eta\downarrow0\). This proves PC. In particular, to test the lower asymptotic up to any given relative loss one only needs the two finite halves through \(C_\eta u^{1/3}\) ticks. The probabilities are used at very high absolute precision, and the length estimate alone is not a numerical stability assertion.

## 4. Nonnegative probabilities at the same cost

**Theorem PP.** The asymptotic (PC2) is unchanged when the approximant must be a probability mixture of independent half histories with nonnegative factors and the correct marginals. The two laws within a component may differ. They can also be required to agree, as shown below.

Work with the real sine and cosine coordinates, denoting their images under \(B^*\) by \(b_i\). They have mean zero, and \(\sum_i\|b_i\|_\infty<\infty\). For the low modes \(A\le R_0\), write the corresponding finite Fourier density as \(1+g_x(y)\). It is bounded below by a constant \(c>0\) for all \(x\) and almost every \(y\), once \(R_0\) is large enough. This follows from uniform convergence and the lower bound for the full density, first for almost every \(x\) by testing in \(L^2\), then for every \(x\) by continuity of the finite sums and Fubini. The bound can be chosen independent of large \(R_0\). The first two moments of the finite-dimensional vector of real Fourier modes at \(x\) can be reproduced by a positive quadrature with finitely many points, by taking its mean in the compact convex hull of the lifted moment vector. Therefore \(\int g_x\,dx=0\) and its covariance \(\sum_{\rm low} b_i\otimes b_i\) can be retained at a cost depending only on \(R_0\).

Set the final truncation at \(A\le(1+\eta)u/(2\tau)\) and let \(r\) be the number of real high coordinates between the two levels. Choose once and for all a small \(0<\theta<1\) such that \(1+g_x/\sqrt{1-\theta}\ge0\) on the low quadrature. This uses the lower bound \(c\) alone. Give those conditional laws total weight \(1-\theta\). On a uniform set of exactly \(r+1\) points choose \(r\) centered real orthonormal functions \(\xi_i\) bounded by \(\sqrt2\), for instance the normalized real Fourier basis of the cyclic group. On these points use densities
\[
                    1+\theta^{-1/2}\sum_{\rm high}\xi_i b_i .
\]
For sufficiently large fixed \(R_0\) the entire remaining tail has summed sup norms at most \(\sqrt{\theta/2}\), so all of these are probability densities. Give this second ensemble total weight \(\theta\).

At a sampled point use its density independently on the two halves. Both marginals are unchanged. The joint density is exactly the spectral-coordinate truncation of §3 since the mean corrections vanish and the two covariance contributions have the required weights. Thus the total number of components is the truncation rank plus \(O_{R_0}(1)\). This proves PP.

A consequence for any matching countable hidden Markov law is
\[
            \liminf_{u\to\infty}
              \frac{N_\pi(e^{-u})}{u^{k/3}}
                      \ \ge\ V(2\tau)^{-k/3},                    \tag{PC7}
\]
where \(N_\pi(\epsilon)\) is the least number of sites carrying mass \(1-\epsilon\) or more. Indeed the two strict halves are independent given the current hidden site. Truncating their probability mixture to those sites costs at most \(e^{-u}\). No reversibility or concentration assumption on that law was used. Conversely PP is a statement about the **single cut**. Its independent factors need not be the past and future law of a common fitted chain, and it is not an upper estimate for the number of sites needed by such a chain.

## 5. An explicit coordinate experiment

For the alphabet supported on the coordinate quadratures of a rectangular \(k\)-torus, \(Q(p)=\sum a_i p_i^2\) with each \(a_i>0\), the body \(C\) is the unit ball for the sum norm. There is a useful formula for the action. For \(x_i=|p_i|\) define \(W(s)\), \(s\ge0\), by
\[
 W(s)=\min\left\{\sum_i a_i z_i^2:
              0\le z_i\le x_i,\quad \sum_i z_i=(\sum_i x_i-s)_+\right\}.
\]
Then
\[
                   A(p)=\int_0^{\sum_i x_i} W(s)\,ds .            \tag{PC8}
\]
Indeed run time backwards from \(p\). After time \(s\) the sum distance moved is at most \(s\), so the cost is at least \(W(s)\) by clipping each coordinate along its original sign toward zero. This lower bound is attained simultaneously at every time: take \(z_i=\min(x_i,\lambda/a_i)\) with \(\lambda\) chosen for the displayed sum. These are the minimizing coordinates by the Lagrange multiplier inequality and are all nonincreasing, so the path has unit sum speed until it reaches zero.

For \(a_i=1\), layer integration gives the closed expression
\[
                  A(p)=\frac13\sum_{i,j}\min(x_i,x_j)^3
                            +\sum_{i,j:\,x_i<x_j}x_i^2(x_j-x_i). \tag{PC9}
\]
To verify it, parametrize by \(0\le\lambda\le\max x_i\). The volume-speed element of the sum constraint is \(\#\{j:x_j>\lambda\}\,d\lambda\). For each \(i,j\) this yields \(\int_0^{x_j}\min(x_i,\lambda)^2\,d\lambda\), giving (PC9). In dimension one the count is asymptotic to \(2(3u/(2\tau a_1))^{1/3}\). In four dimensions the exponent is \(4/3\) regardless of the aspect ratios, with the coefficient determined by (PC8). This exponent concerns precision of the two-history law. It is unrelated to the near-\(4/3\) gap exponent of the weak cosine support.

## 6. What the action can recover

The level set of \(A\) alone has more information than its volume. It is observable if the individual Fourier directions can be tested by their conditional prediction columns. Under the given alphabet the characters are fixed linear combinations at a single smooth site. At a single tick the values
\(\langle B g,e_p\rangle\)
for arbitrary cylinder tests \(g\) are recoverable by inserting the corresponding product of basis characters at time zero, using zero-wait interpolation by [HR §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/recognition.md). Thus the lifted norms \(\|\beta_p\|_1\) are intrinsic for the specified Fourier test. In particular this last directional assertion retains the indicated grading; (PC2) requires no such grading.

Since \(1=|\langle B g_p,e_p\rangle|\le\|g_p\|_\infty\|\beta_p\|_1\), estimates (PC5)–(PC6) yield
\[
           -\lim_{n\to\infty}n^{-3}\log\|\beta_{np}\|_1
                                  =\tau A(p).                    \tag{PC10}
\]
By homogeneity and continuity this gives \(\tau A\) on \(E\). In turn it gives \(\tau Q\) without diagonalization.

Write \(\|\cdot\|_C\) for the gauge of \(C\). At \(p\ne0\),
\[
       Q(p)=\lim_{\delta\downarrow0}
          \frac{A(p)-\min_{\|z-p\|_C\le\delta}A(z)}{\delta}.
\]
For the upper estimate append a straight segment from the minimizing \(z\), of duration \(\delta\). For the lower estimate take a path with cost within \(\delta^2\) of the infimum. Its last \(\delta\) units of time cost \(\delta(Q(p)+o(1))\) and its earlier part costs at least the stated minimum. This proves the formula at every point, even on nondifferentiable walls of the action.

All the preceding norm and rank limits take place at the original heat tick. Small directed or continuous-time processes are not used to approximate the measured table. The integral in (PC1) is the leading cost of long discrete paths of Fourier labels.
