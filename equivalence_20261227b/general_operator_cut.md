# Spectral observability from finite row spaces of an immersed band

Let \(L=-\operatorname{div}\nabla\) on a smooth closed connected manifold and let \(K=\exp(-\tau L)\), \(\tau>0\). Write \(A_i=M_{f_i}\) for finitely many real smooth observed multipliers, \(1\le i\le b\), and \(A_0=I\). Work on a closed infinite-dimensional subspace \(\mathcal H\subset L^2(M)\) reducing \(K\) and the multipliers, such as the reached space. Assume
\[
            \sum_{i=1}^b |df_i(\xi)|^2\ge \kappa|\xi|^2
                             \qquad(\xi\in TM),\quad\kappa>0.      \tag{C1}
\]

**Theorem OC.** Let \(E_0\subset E_1\subset\cdots\subset\mathcal H\) be finite-dimensional spaces of dense union with
\[
                     A_i K E_R\subset E_{R+1}\qquad(0\le i\le b).
                                                                    \tag{C2}
\]
Put \(\Pi_R\) for their orthogonal projections and let \(\Lambda_R\) be the infimum of the Laplace Rayleigh quotient on \(\mathcal H\ominus E_R\), using the form domain. There is \(c>0\), independent of the filtration, such that eventually
\[
     \Lambda_R-\Lambda_{R-1}\ge c\sqrt{\Lambda_R},\qquad
         \Lambda_R\ge c'R^2 .                                     \tag{C3}
\]
For fixed \(a,\delta>0\) sufficiently small, also independent of the filtration, eventually
\[
   \big\|(I-\Pi_R)\mathbf1_{[0,aR^2]}(L)|_{\mathcal H}\big\|
                                      \le e^{-\delta R^3}.         \tag{C4}
\]
The starting threshold can depend on the filtration. For the actual rows at any one center \(o\) of a connected locally finite comparison, take \(E_R=\operatorname{span}\{h_x:x\in B_R(o)\}\) as in [the earlier row argument](../dimensions_20261227/curvature_general.md). The same theorem applies to the span of words of length at most \(R\) in \(A_iK\) starting at \(1\) on the reached space. Indeed the closure of their span is invariant under \(K\), hence reducing, and the restriction of \(K\) there has dense range by injectivity. Thus the closure is also invariant under each \(A_i\).

## 1. A fixed amount of mass below a narrow frequency window

Let \(v\) be a unit vector spectrally supported in \([\lambda-\epsilon\sqrt\lambda,\lambda+\epsilon\sqrt\lambda]\) for large \(\lambda\), where a small constant \(\epsilon>0\) is chosen below. For the positive finite measure
\[
     \mu_v(J)=\sum_{i=1}^b
                   \|\mathbf1_J((L-\lambda)/\sqrt\lambda) A_i v\|_2^2
\]
the mass is uniformly bounded. We claim there are fixed \(\epsilon,\eta,c_0>0\) such that
\[
                               \mu_v((-\infty,-\eta])\ge c_0.     \tag{C5}
\]
First,
\[
     [L,A_i]v=(L f_i)v-2\langle df_i,dv\rangle .
\]
The combined \(L^2\) norm of the gradient terms is at least \(2\sqrt{\kappa}\|\nabla v\|_2\), of order \(\sqrt\lambda\) by (C1). Thus the second moment of \(\mu_v\) is bounded below by a positive constant for all sufficiently small \(\epsilon\), since the remaining terms in \((L-\lambda)A_i v\) cost at most \(C(1+\epsilon\sqrt\lambda)\) in combined norm.

Its fourth moment is uniformly bounded. Indeed
\[
    (L-\lambda)^2 A_i v
       = [L,[L,A_i]]v+2[L,A_i](L-\lambda)v+A_i(L-\lambda)^2v .
\]
The differential operators in the first two terms have orders at most two and one respectively. The spectral support and elliptic estimates give \(O(\lambda)\) for the displayed norm, uniformly for \(\epsilon\le1\). Finally the signed first moment is at most \(C(\epsilon+\lambda^{-1/2})\) in modulus, since
\[
  \langle A_i v,(L-\lambda)A_i v\rangle
      =\operatorname{Re}\langle A_i^2 v,(L-\lambda)v\rangle
                                     +\int |df_i|^2 |v|^2 .
\]
Integration by parts proves the identity. Interpolating the moments gives \(\int |s|\,d\mu_v\ge (\int s^2\,d\mu_v)^{3/2}/(\int s^4\,d\mu_v)^{1/2}\), bounded below uniformly. Choose \(\epsilon\) small enough that the signed first moment cannot cancel this lower bound in the negative part. Taking \(\eta\) small removes arbitrarily little of the negative first absolute moment near zero. Cauchy–Schwarz and the uniform second moment upper bound yield (C5).

## 2. The complement must move up in frequency

The infimum \(\Lambda_R\) is finite since the form domain in \(\mathcal H\) contains infinitely many eigenvectors, and is attained by compact embedding of the form domain into \(L^2\). It tends to infinity, since otherwise a subsequence of minimizing unit vectors would converge in \(L^2\) to a unit vector orthogonal to the dense union. Write \(\lambda=\Lambda_R,\ \mu=\Lambda_{R-1}\). Choose a unit minimizer \(u\in\mathcal H\ominus E_R\). By adjointness in (C2), \(K A_i u\perp E_{R-1}\). Thus for \(v=A_i u\), including \(v=u\), the spectral measure \(\sigma_v\) of \(L\) satisfies
\[
             \int(\nu-\mu)e^{-2\tau\nu}d\sigma_v(\nu)\ge0 .
\]
For any \(t>0\), the positive contribution, multiplied by \(e^{2\tau\mu}\), is at most \(\|v\|^2/(2e\tau)\). It follows that
\[
           \|\mathbf1_{[0,\mu-t]}(L) v\|^2
                   \le (2e\tau t)^{-1} e^{-2\tau t}\|v\|^2.      \tag{C6}
\]

Suppose that the first inequality in (C3) can fail at arbitrarily large \(\lambda\) with \((\lambda-\mu)/\sqrt\lambda\to0\). For any small fixed \(\epsilon'>0\), the mass of \(u\) below \(\lambda-\epsilon'\sqrt\lambda\) is exponentially small in \(\sqrt\lambda\) by (C6). Thus its total negative deviation from \(\lambda\) in the first moment is at most \(\epsilon'\sqrt\lambda+o(1)\), using nonnegativity of \(L\). Since its mean is \(\lambda\) and \(\epsilon'\) is arbitrary, its positive first deviation is also \(o(\sqrt\lambda)\). Markov's inequality shows that the projection of \(u\) to the window in Section 1 has norm \(1-o(1)\). The normalized projection differs from \(u\) by \(o(1)\) in \(L^2\). By boundedness of the finitely many \(A_i\), (C5) gives a fixed positive lower bound for the combined squared mass of \(A_i u\) below \(\lambda-\eta\sqrt\lambda\). This contradicts (C6) there with \(t\ge\eta\sqrt\lambda/2\). The constants in this argument depend only on the probes, operator and time. It therefore rules out such sequences across filtrations as well.

Dividing the first inequality of (C3) by \(\sqrt{\Lambda_R}+\sqrt{\Lambda_{R-1}}\) and summing proves the second with uniform \(c'\) after a filtration-dependent threshold.

## 3. Cubic accuracy

Use \(m=\lfloor R/2\rfloor\). Each unit \(u\perp E_R\) in \(\mathcal H\) satisfies \(K^m u\perp E_{R-m}\). Its spectral measure thus has
\[
                    \int(\nu-\Lambda_{R-m})e^{-2m\tau\nu}
                                                   d\sigma_u(\nu)\ge0 .
\]
Apply (C6) with time \(m\tau\) and \(t=\Lambda_{R-m}-aR^2\ge c''R^2\) by (C3), taking \(a<c'/4\). This yields a bound \(e^{-2\delta R^3}\) on the low spectral mass. Taking the supremum over \(u\) and using adjoints proves (C4).

For a fully reached \(d\)-manifold the projection in (C4) has rank of order \(R^d\) by Weyl's law. Thus a ball of radius \(R\) approximates an entire spectral space of that order in operator norm. No lower bound on any individual atomic row coefficient is used.
