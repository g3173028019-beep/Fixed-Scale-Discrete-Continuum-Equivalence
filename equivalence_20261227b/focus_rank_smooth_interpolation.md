# Finite-moment upper bounds from the actual pair orbit at two clocks

The [two-clock escape estimate](mixed_two_escape.md) allows even infinite \(L^p\) norms in its statement. For bounded observations all the individually recovered positive spectral vectors in fact have every finite moment. The quantitative question is their growth across the spectrum. We give an upper estimate that keeps the cost of small eigenvalue spacings, square coefficients and clock resonances explicit. Under moderate nonconcentration hypotheses the exponent is precisely quadratic in energy, the critical order in dimension four.

## 1. Setup and estimate

Fix a closed connected smooth four-manifold, its nonnegative Laplacian \(L\), a real normalized eigenprobe \(f\), and two rationally independent times \(t_1,t_2>0\). Suppose the common reversible countable model has bounded \(g\) and supplies the propagated pair isometry \(U\) on the square space:
\[
             U e^{-sL} f^2=P_\alpha g^2,\qquad
             P_j U= U e^{-t_j L}
\]
for every nonempty word \(\alpha\) of total time \(s\) in these steps and \(j=1,2\). This is the four-insertion conclusion under the identified eigenprobe hypothesis of TE. Neither commutation on the hidden space nor a Markov interpolation to other times is needed. Let \(\mathcal E\) be the distinct energies occupied by \(f^2\). For \(\lambda\in\mathcal E\) put \(w_\lambda=\|\Pi_\lambda f^2\|_2>0\), \(v_\lambda=\Pi_\lambda f^2/w_\lambda\). In the cyclic case these are the individual eigenfunctions up to sign.

For a positive integer \(m\) and \(X\ge1+\lambda\) put
\[
 \begin{split}
   \Omega(m)&=\max_{1\le k\le m}
                \log^+\!\frac{1}{\operatorname{dist}(kt_2/t_1,\mathbb Z)},\\
   A_\lambda(X)&=\sum_{\substack{\mu\in\mathcal E,\ \mu\le X\\\mu\ne\lambda}}
                    \log^+\frac{X}{|\lambda-\mu|},\\
   N(X)&=|\mathcal E\cap[0,X]|,\qquad H=\lceil\sqrt{N(X)}\rceil .
 \end{split}                                                    \tag{AI1}
\]
All logarithms are natural and \(\log^+x=\max(\log x,0)\).

**Theorem AI.** For every finite \(p>2\), take \(X=p(1+\lambda)\) and \(H\) as in (AI1). Then
\[
 \log^+\|Uv_\lambda\|_{p}
   \ \le\ \log^+\frac1{w_\lambda}+ A_\lambda(X)
           + C\left(1+XH+\min\{H\Omega(H),\,X N(X)\}\right) .   \tag{AI2}
\]
Here \(C\) can depend on the two times, the smooth manifold and the probe bound. The estimate is uniform over comparisons with those data and requires no spatial hypothesis. It is an individual finite-moment bound, without a claim of pointwise boundedness of every recovered vector.

## 2. Exact cancellation of all but one low level

Write \(N=N(X)\). Take \(N\) distinct times from the \(H^2\) choices \(s=(j+1)t_1+k t_2\), \(0\le j,k<H\). They are all positive and at most \(C H\). For one chosen time \(s_i\), the following coarse product estimate is useful:
\[
        \prod_{l\ne i}|s_i-s_l|
             \ge H^{N-1}\exp[-C(H^2+H\Omega(H))].               \tag{AI3}
\]
For a proof bound the sum of the positive parts of \(\log(H/|s_i-s_l|)\), extending the list to all \(H^2\) grid points other than \(s_i\). In each fixed second-index row, the first-index distances in units of \(t_1\) are distances of consecutive integers to a translated origin. At most one strictly closest term can be below \(1/2\). That term costs at most \(C+\log H+\Omega(H)\) by irrationality, and in the row through \(s_i\) it is omitted. The other ordered distances are at least \(j/2\) for \(j=1,\ldots,H-1\) after taking out one closest point. The logarithm sum there is \(O(H)\) by the factorial estimate or comparison with the logarithm integral. Summing over \(H\) rows proves (AI3), including subsets of the grid.

Use the exponential matrix \(B_{ij}=e^{-s_i\mu_j}\), where the \(\mu_j\)'s are the distinct active energies through \(X\). For its column at \(\mu_j=\lambda\), we need only the corresponding row of the inverse. The determinant recursion (I1) of [JI](five_joint_filters.md) gives, for each \(i\),
\[
      |(B^{-1})_{ji}|
       \le e^{C X H}
          \frac{(N-1)!}
           {\prod_{l\ne i}|s_i-s_l|\ \prod_{k\ne j}|\mu_j-\mu_k|}.  \tag{AI4}
\]
Indeed the normalized exponential determinant on the deleted lists differs in ratio by at most \(e^{C X H}\). In (I1) choose the omitted time last, put the energies in increasing order, and use that every interlacing energy list is within \(\ell^1\) distance at most \(X\) of the deleted one. The isolated exponential in that recursion costs at most \(e^{C X H}\) too. Restoring the Vandermondes gives (AI4) without any spacing condition between two nontarget energies. The case \(N=1\) follows directly.

We have \(\prod_{\mu\ne\lambda,\ \mu\le X}|\lambda-\mu|=X^{N-1}e^{-A_\lambda(X)}\) on the selected active list. Weyl counting in dimension four gives \(H\le C X\), so \(N\le C X H\). Using \((N-1)!\le N^{N-1}\), the row \(\ell^1\) cost in (AI4) has logarithm at most
\[
                     A_\lambda(X)+ C(1+XH+H\Omega(H)).
\]
Alternatively use \(N\) ordinary consecutive multiples \(s_i=i t_1,\ 1\le i\le N\). Then the normalized determinant ratio costs at most \(e^{C X N}\), while the time product is \(t_1^{N-1}(i-1)!(N-i)!\). The factorial quotient is at most \(2^{N-1}t_1^{1-N}\). Thus the row cost is bounded by \(\exp(A_\lambda(X)+C(1+XN))\). Taking the better of these choices proves the claimed exponent for the coefficients.

Write \(d_i\) for the chosen inverse row and use the actual discrete compositions \(P_{\alpha_i}\) of those total times. The bounded vector
\[
                 v=\sum_i d_i P_{\alpha_i}g^2
\]
satisfies \(\|v\|_\infty\le\|g\|_\infty^2\sum|d_i|\). Its complete expansion within the reducing image of \(U\) is \(w_\lambda Uv_\lambda\) plus a vector with energies strictly above \(X\). No unmeasured low component of \(g^2\) is present because every composed gap is positive.

## 3. From a bounded interpolant to a finite moment

Take the sequence \(v_j=e^{jt_1\lambda}P_1^j v\). It converges in \(L^2(\pi)\) to \(w_\lambda Uv_\lambda\). Consecutive differences satisfy
\[
 \begin{split}
        \|v_{j+1}-v_j\|_2&\le 2\|v\|_\infty e^{-jt_1(X-\lambda)},\\
        \|v_{j+1}-v_j\|_\infty
               &\le 2\|v\|_\infty e^{(j+1)t_1\lambda}.
 \end{split}
\]
The first uses spectral support and the second uses Markov contraction. Interpolation gives an \(L^p\) bound of at most \(2\|v\|_\infty e^{t_1\lambda}e^{-jt_1(2X/p-\lambda)}\). The last exponential has common summable rate since \(2X/p-\lambda=2+\lambda\). Summing the differences and dividing by \(w_\lambda\) proves (AI2). This uses the projection device of [FT, Section 2](five_tails.md) after the low interpolation.

## 4. The quadratic threshold

Let \(d_\lambda\) be the lesser of one and the distance from \(\lambda\) to the other active energies, with \(d_\lambda=1\) for a singleton spectrum. Set \(G_\lambda=\log(1/d_\lambda)\). On a closed smooth four-manifold,
\[
 A_\lambda(X)\le C N(X)\big(1+\log^+(X^2/N(X))\big)
             + C X^{3/2}(\log X+G_\lambda).                     \tag{AI5}
\]
Indeed the sharp Weyl remainder in the frequency parameter is \(O((1+r)^3)\), see [Zelditch, equation (37)](https://sites.math.northwestern.edu/~zelditch/CDMNov22.pdf#page=15). For \(s\ge0\) the count of other active levels up to \(X\) in \(|\mu-\lambda|<Xe^{-s}\) is at most \(C(X^2 e^{-s}+X^{3/2})\) by differencing the counting function at the two clipped endpoints. This also holds for multiple energies by counting with multiplicity on the upper-bound side. The count is separately at most \(N(X)\) and vanishes for \(s\ge\log X+G_\lambda\). Integrating over \(s\) gives (AI5), using \(\int_0^\infty\min(N,CX^2e^{-s})\,ds\le C' N(1+\log^+(X^2/N))\).

Consequently, for \(\Omega(m)=O(m)\),
\[
  G_\lambda=O(\sqrt{1+\lambda}),\qquad
  \log^+(1/w_\lambda)=O((1+\lambda)^2)
       \quad\Longrightarrow\quad
  \log^+\|Uv_\lambda\|_p=O_p((1+\lambda)^2) .                    \tag{AI6}
\]
The subscript indicates dependence on the fixed finite \(p>2\). The one-clock alternative gives an upper exponent three even without the clock arithmetic hypothesis, under the same hypotheses on the gaps and coefficients. These are conditional bounds. No generic uniform lower bounds on square coefficients or eigenvalue spacings are asserted here.

Under the same arithmetic assumption \(\Omega(m)=O(m)\), if \(N(X)=o(X^2)\) and both hypotheses on the left of (AI6) are little-oh bounds, the right hand side is also little-oh. This conclusion concerns the one direction supplied by the square at each active level. In the setting of [TE](mixed_two_escape.md) the cyclic square occupies a simple full spectrum, so \(N(X)\asymp X^2\) and the sparse conclusion does not apply. Even on a full spectrum with very well spaced energies, the term \(XH\) has quadratic order. The [example FA](focus_rank_smooth_amplitudes.md) shows concretely why no subquadratic theorem can follow from the quality of the smooth inputs and clocks alone. It applies to each fixed smooth source and list, with a four-dimensional placement.

## 5. A separate obstruction to stochastic interpolation at smaller times

**Proposition AI-R.** Suppose just one prescribed reversible step \(P\) at time \(t>0\) has a real normalized bounded eigenprobe \(g\) at eigenvalue \(e^{-t\lambda_f}\), with \(\lambda_f>0\), and matches the positive-gap fourth observations of a smooth normalized real eigenfunction \(f\) on a closed manifold. On any countable probability space there is \(s_0>0\) such that \(|P|^s\) is not Markov for \(0<s<s_0\). In particular there are no reversible stochastic roots of arbitrarily large order on this space with this stationary law. No locality assumption is needed.

To see this, remove the two outer eigenprobe gaps to get
\[
    \langle g^2,P^k g^2\rangle=\langle f^2,e^{-ktL}f^2\rangle,
                               \qquad k=1,2,\ldots .
\]
Polynomial approximation on \([-1,1]\) for continuous functions vanishing at zero gives equality of the two spectral measures away from zero. Smooth heat has no zero eigenspace. Consequently
\[
 \int g^4\,d\pi=m_4+b,\quad m_4=\int f^4,\quad b\ge0,\qquad
 \langle g^2,|P|^s g^2\rangle=\langle f^2,e^{-stL}f^2\rangle
                                                 \quad(s>0).
\]
If \(|P|^s\) is Markov, take its stationary pair \(X,Y\) and write \(\Delta=g(Y)-g(X)\), \(a=e^{-st\lambda_f}\). Reversibility and the eigenprobe equation give
\[
 \mathbb E\Delta^2=2(1-a),\qquad
 \mathbb E\Delta^4=(2-8a)(m_4+b)+6\langle f^2,e^{-stL}f^2\rangle .
\]
For sufficiently small \(s\) the contribution \((2-8a)b\) is nonpositive. The other terms have zero constant and linear coefficients, because
\[
        \langle f^2,L f^2\rangle=4\int f^2|\nabla f|^2
                              =\tfrac43\lambda_f m_4
\]
by integration by parts against \(f^3\). The quadratic remainder is bounded using \(\|L f^2\|_2<\infty\). Hence \(c s\le\mathbb E\Delta^2\le C s\), and \(\mathbb E\Delta^4\le C s^2\). Cauchy–Schwarz forces \(\Pr(\Delta\ne0)\ge c'>0\). Yet the law of \(g\) is countably supported. Select a finite set of distinct values of mass greater than \(1-c'/4\), with minimum separation \(\epsilon>0\), taking any positive \(\epsilon\) for a singleton. We have
\[
                \Pr(\Delta\ne0)\le c'/2+\epsilon^{-2}C s .
\]
This contradicts the lower bound for all sufficiently small \(s\). For a reversible stochastic root \(P=Q^m\) the identity \(|P|^{2/m}=Q^2\) completes the proof. \(\square\)

This argument probes the functional calculus of a single fixed operator at fixed spacing. In particular a reversible continuous-time stochastic embedding of even one of the measured steps is impossible under the stated hypotheses. The [hidden discrepancy test HD](focus_rank_smooth_defect.md) uses holomorphic contractions only and therefore does not require such an embedding.
