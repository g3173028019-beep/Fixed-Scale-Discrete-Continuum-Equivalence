# Fifth-order obstruction under absolute compression

Two extensions apply when \(g\) is unbounded. A spectral upper bound prevents a critical moment at five without assuming any higher integrability in advance. A one-sided bound on the probe then gives an exact line obstruction in the full \(L^{5+\epsilon}\) range. These results concern a fixed step.

## 1. The spectral cost of a critical moment

Let a reversible stationary probability step have spectral top at most \(\theta\) off a finite-dimensional reducing space. Suppose \(Pg=bg\), \(0<b<1\), \(g\in L^2\), with finite critical moment
\[
               2s=\sup\{q:g\in L^q\}>2 .
\]
No compactness of the spectral measure of the square is assumed.

**Lemma PT.** One has \(\theta\ge D_s(b)\) in general, and \(\theta\ge S_s(b)\) for positive semidefinite \(P\). Here \(D_s\) is defined by (10) of [F5c](five_lower.md) and \(S_s(b)=D_s(\sqrt b)^2\) as in [PS](lead_spectral.md).

**Proof.** Set \(X=1+|g|\). For small \(\epsilon>0\) use \(W=X^{2s-\epsilon}\min(X,T)^{2\epsilon}\). It is integrable for finite \(T\) and \(\mathbb E W\to\infty\), including when the critical moment itself is finite. The normalized \(\sqrt W\) converges weakly to zero. Indeed it is bounded in \(L^2\) after normalization, and its norm on every fixed region \(X\le M\) tends to zero. Such regions exhaust the space. The finite-dimensional bound therefore gives
\[
              m_T=\frac{\langle\sqrt W,P\sqrt W\rangle}
                               {\mathbb E W}\le\theta+o(1).
\]
On a stationary pair let \(w=\tfrac12\log(W_y/W_x)\) and \(z=\log(X_y/X_x)\). Then \(z=(1/s+O(\epsilon))w\) by the Lipschitz clipping. Thus for \(c=1-1/s\) one has
\[
                 \cosh(w-z)\le\cosh(cw)+C\epsilon\cosh w
\]
uniformly in the pair, by the mean value theorem and \(c<1\). Give the stationary pair density \(\sqrt{W_xW_y}/(m_T\mathbb E W)\), writing \(\mathbb E_T\) for its expectation. Then \(\mathbb E_T\cosh w=1/m_T\), and the left side has expectation \(\mathbb E(W PX/X)/(m_T\mathbb E W)\ge b/m_T\), by reversibility and \(PX\ge bX\). Consequently
\[
             b\le m_T\mathbb E_T\cosh(cw)+C\epsilon .
\]
In general the first term is at most \(m_T\cosh(c\operatorname{arcosh}(1/m_T))\) by the scalar concavity from F5c. Under positive semidefiniteness it is at most \(m_T\cosh^2(c\operatorname{arcosh}(1/\sqrt{m_T}))\) by [PV](five_tails_psd.md) applied to the reweighted pair. Both bounds extend continuously to zero with value zero and increase in \(m_T\). Let \(T\to\infty\) and then \(\epsilon\downarrow0\), and invert as in F5c or PS. \(\square\)

In particular a normalized exact \(L^5\) eigenprobe must belong to \(L^{5+\epsilon}\) for some \(\epsilon>0\) if \(\theta<D_{5/2}(b)\), or \(\theta<S_{5/2}(b)\) in the positive semidefinite case. The finite-dimensional spectral exception in PT may contain modes unrelated to \(g\).

## 2. The one-sided case

Use the generic smooth sources, exact five-insertion comparison and separated line geometry of [F5](five_lower.md), with a gap below the unit. Suppose \(g\in L^{5+\epsilon}\), \(\epsilon>0\). The propagated-pair isometry \(U\) in (6) of F5 still exists. Write \(\mathcal D=\operatorname{span}\{K^j f^2:j\ge1\}\).

**Theorem FC.** A necessary condition for an exact comparison in this class is
\[
             \sup_{\substack{v\in\mathcal D\\\|v\|_2=1}}
                        \int |g|\,|Uv|^2\,d\pi=\infty .          \tag{S1}
\]
In particular both the upper and lower tails of \(g\) must be unbounded, and the compressions of both its positive and negative parts on \(\mathcal D\) must be unbounded.

Indeed each fifth pairing on \(\mathcal D\) is integrable by Hölder and Markov contraction, and it gives
\[
                \int g\,(Uv)(Uw)\,d\pi=\langle v,M_f w\rangle
                             \qquad(v,w\in\mathcal D).
\]
If (S1) fails, let \(C\) be a finite bound for that supremum. For \(v_j=K^j f^2\) the vector \(y_j=fv_j\) is determined by its inner products with this dense space. For a finite set \(B_R\) with exponentially small complementary mass as in (2) of F5a, define
\[
         y_{j,R}=U^*\big(\mathbf1_{B_R}gP^j g^2\big).
\]
The input is square integrable by finiteness of the set. On \(\mathcal D\), Cauchy–Schwarz in the measure \(|g|d\pi\) gives
\[
 \begin{split}
         |\langle y_j-y_{j,R},w\rangle|
          &\le \sqrt C\|w\|_2
                 \left(\int_{B_R^c}|g|\,|P^j g^2|^2\,d\pi\right)^{1/2}\\
          &\le \sqrt C\|w\|_2\|g\|_{5+\epsilon}^{5/2}
                      \pi(B_R^c)^{\epsilon/(2(5+\epsilon))}.
 \end{split}
\]
The last inequality uses Hölder with all five powers and the event. This gives the exponential approximation (8) in F5 despite the lack of a square-integrable triple. In the sum following (9) of F5 use \(\sum_j\|y_{j,R}\|_2^2\), uniformly bounded by this approximation, in place of the full triple norms. The coefficient vectors of \(y_{j,R}\) have exactly the polynomial representation there, since each input is supported in \(B_R\). The rest of the proof of F5a applies unchanged, contradicting the line cut bound. Thus (S1) holds. The difference of the two nonnegative compressions is the bounded form of \(M_f\), proving the final claim. \(\square\)

For example if \(g\ge-C_0\), then \(\int |g|\,|Uv|^2\le(\|f\|_\infty+2C_0)\|v\|_2^2\) on \(\mathcal D\). A common one-sided bound on candidate probes therefore suffices for finite stable exclusion at the full threshold \(\theta<S_{5/2}(b)\) in the positive semidefinite class, and at \(\theta<D_{5/2}(b)\) for general reversible steps. This follows by the same compactness argument as [FT2](five_tails.md), using the uniform \(L^{5+\epsilon}\) estimate before passing to the limit and FC at the limit. No assumption on the largest square multiplier is needed for this one-sided result.

More generally a uniform inequality bounding the absolute compression on every finite combination \(\sum c_j P^j g^2\) by \(C\|\sum c_j P^j g^2\|_2^2\), with one \(C\) independent of the candidate, suffices in place of the one-sided bound. The same uniform fifth-power integrability passes these absolute pairings to the limit by truncation and stationarity, and the squared norm is a fourth-order expression. The conclusion leaves open the case of two unbounded sign tails with unbounded absolute compression.
