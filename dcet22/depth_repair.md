# DP. Removing hidden cutoff eigenvectors by a local correction of a powered step

A limit of exact comparisons can satisfy a weak upper cutoff while acquiring new eigenvectors exactly at a closed endpoint. We give a local repair on **the same sites, with the same stationary law, labels and observation isometry** after an explicit time dilation. The construction requires no multiplicity or energy-spacing bound. It applies simultaneously to several steps even when the hidden actions fail to commute.

## 1. Statement

Take the complete nonconstant smooth band \(V\) through \(\Lambda\) as in [F](../dcet2/lead_frame.md). Work at any order \(N\ge4\), finite or infinite, in symmetric counting coordinates. Suppose we have the identities
\[
 PJ=JT,\qquad P D_pJ|_{W_-}=JT A_p|_{W_-},\qquad
             J1=\alpha,\quad D_p\alpha=J f_p ,
\]
where \(P\) is reversible stochastic, \(T=e^{-tL}|_W\), \(J\) is the half-space isometry, \(\alpha_x>0\), and \(D_p\) are bounded real diagonal letters. Keep the odd-order compression when required. Put \(\beta=e^{-t\Lambda}\). Assume \(P|_{(JV)^\perp}\le\beta I\), allowing an eigenvalue at equality. All support neighborhoods are finite. Suppose each row of \(J\) occupies at most \(K\) distinct energies.

**Theorem DP.** For every odd integer \(m\ge 8(K+1)+7\) one can replace \(P^m\) by a reversible stochastic \(R_m\) with exactly its positive entry pattern, satisfying the same identities with \(T^m\), such that
\[
            \mathbf1_{[\beta^m,1]}(R_m)=\Pi_{JV}.
\]
The perturbation may be arbitrarily small in trace norm and in relative entry size on the support. It may be zero when the power already passes. No lower spectral bound on \(P\) is needed.

For every even integer \(m\ge 8(K+1)+6\) the conclusion holds if \(P|_{(JV)^\perp}\ge-\beta I\). Under this lower bound \(R_m\) may be chosen positive semidefinite for every even \(m\ge16(K+1)+16\), even if \(P\) has negative spectrum. The odd-time result by itself makes no assertion for its square.

One can apply the construction separately at each listed time. The common Gram identities give all mixed words for the dilated steps. For a common jump cap \(A\) the new cap is \(m A\). No assumption of a common positive entry floor is used. Any such floor on the individual original steps gives a positive floor on their corrected powers, at fixed \(m\).

## 2. Detecting an endpoint eigenvector by bounded-radius relations

Throughout, the graph has an edge for each positive transition. Paths of length zero are allowed. Each edge can be traversed back and forth, so the set \(E_d(x)\) of vertices reachable by an even path of length at most \(2d\) equals the support of \(P^{2d}e_x\), using nonempty neighborhoods. Put \(d_0=K+1\).

The even powers allow the following row-dependent interpolation. For each \(x\) take polynomials \(u_x,z_x\) of degree at most \(d_0\) on the at most \(K+2\) numbers consisting of the occupied squared heat multipliers, \(0\) and \(\beta^2\). The point \(1\) already occurs by \(\alpha_x>0\). Use values one at \(1\) and zero elsewhere for \(u_x\), and one at \(\beta^2\) and zero elsewhere for \(z_x\). Let the \(x\)-rows of \(U,Z\) be the \(x\)-rows of \(u_x(P^2),z_x(P^2)\), respectively. These are finite row formulas, without any requirement of common bounded coefficients. They have support in \(E_{d_0}(x)\) and satisfy
\[
         UJ=J\Pi_0,\qquad ZJ=J\Pi_\Lambda .
\]
In particular \(Zw=w\) pointwise when \(Pw=\pm\beta w\). The displayed identities are also valid when there is no band vector at the exact endpoint.

Let \(p\) run over the orthonormal letters of exact energy \(\Lambda\). Form row functionals
\[
          H_{x,p}=\alpha_x^{-1} (U D_p Z)_{x,*}.
\]
Then \(H_{x,p}J=f_p^*\). In fact \(ZJ\) has range in the endpoint band, a subspace of \(JW_-\). For every \(v\in W_-\), \(D_pJv-JA_pv\in\ker P\). Since \(u_x(0)=0\), we have \(U D_pJv=J\Pi_0 A_pv\), proving the formula.

Use the following countable family of finitely supported real vectors \(h\), identifying a functional with its transpose:
\[
      H_{x,p}-H_{y,p}\quad(y\in E_1(x)),\qquad
      Z_{x,*}-\sum_{\lambda_p=\Lambda}(Jf_p)_x H_{x,p}.          \tag{DP1}
\]
Each annihilates \(J\). Each has support in \(E_{2d_0+1}(x)\). Write \(D=2d_0+1\). If \(w\perp JV\) and \(Pw=\beta w\) annihilates every relation, then \(w=0\). Indeed \(H_{x,p}w\) is constant \(a_{C,p}\) on each even component \(C\), and \(Zw=w\) gives
\[
                      w_x=\sum_p (Jf_p)_x a_{C,p}\qquad(x\in C).
\]
The graph is connected by the centered upper gap. There is either one even component or a bipartition. In the first case \(w\in JV\). In the second, \(P\) switches the two parts. At each vertex the eigenvalue equation gives the same formula using the coefficients on the other part since \(P J f_p=\beta J f_p\). Thus one coefficient vector works globally. This proves the claim, including the empty endpoint list.

For the even-power assertion we must detect the entire space on which \(P^2=\beta^2 I\) off the band. In the bipartite case the alternating unit vector would have eigenvalue \(-1<-\beta\) off \(JV\), excluded by its hypothesis. Therefore there is one even component. The preceding formulas using \(Zw=w\) apply simultaneously on both signs, and force \(w=0\).

## 3. Correction and signs

Enumerate the nonzero relations (DP1), scaling each to unit norm. For any one of them put \(u=P h,\ v=P^2 h\). Both vectors are perpendicular to \(J W\) and to \(D_p J W_-\) for every \(p\). This follows from self-adjointness and the propagated identities. The supports of \(u,v\) are reached from the center by odd paths of length at most \(2D+1\) and even paths of length at most \(2D+2\), respectively.

For odd \(m\ge 4D+3\), every nonzero entry of \(u v^*+v u^*\) is on the positive support of \(P^m\). Join paths at the center and pad by backtracking. Let \(Q\) be the projection onto \((JV)^\perp\), on which
\[
       B=\beta^m I-P^m\ge0,\qquad
       \|(P-\beta I)w\|^2\le C_m\langle w,Bw\rangle
                          \quad(w\in Q\ell^2).
\]
The scalar inequality holds on \([-1,\beta]\) since the sole zero of \(\beta^m-z^m\) there is simple at \(\beta>0\). On this subspace
\[
    \langle w,(uv^*+vu^*)w\rangle
       \ge \beta|\langle u,w\rangle|^2
               -\beta^{-1}\|u\|^2 C_m\langle w,Bw\rangle
\]
by \(v=P u\) and completing the square. Take strictly positive coefficients \(\epsilon_h\) with sum so small that the second terms in total cost at most half the form of \(B\). Also for the \(i\)-th relation require the absolute perturbation at each of its finitely many entries to be at most \(\delta 2^{-i}P^m_{xy}\), with \(0<\delta<1\). This is possible entrywise. The series
\[
              R_m=P^m-\sum_h\epsilon_h(uv^*+vu^*)
\]
converges in trace norm, preserves the signs, the stationary column and all required actions. Equality at the hidden upper bound would force \(Pw=\beta w\) and \(\langle Ph,w\rangle=0\) for every \(h\). Section 2 excludes this. The spectral projection therefore has the required range even if the hidden spectrum accumulates at the endpoint.

For even \(m\ge4D+2\), the simpler correction subtracting \(\epsilon_h u u^*\) works for the upper cutoff. On the possible equality space \(P^2=\beta^2 I\), vanishing of all \(\langle h,Pw\rangle\) forces \(Pw=0\) by the even form of Section 2 and hence \(w=0\).

## 4. Keeping positive semidefiniteness

Assume the even-case spectral hypothesis and choose the least even \(s\ge m/2\), so that \(s+4D+2\le m\) under the stated larger bound. Let \(\Phi=\sum_h\epsilon_h uu^*\), \(c=\beta^{-s}\), and put
\[
           R_m=P^m+\Phi-c(P^s\Phi+\Phi P^s).
\]
The perturbations have the required even support by the bound on \(s\). Choose the coefficients positive and summable, respecting the same relative entry bounds termwise. The propagated identities hold since \(P^s u\) and \(u\) both annihilate the tested columns. Completing the square gives
\[
          R_m\ \succeq\ P^m-c^2 P^s\Phi P^s
                        \ \succeq\ (1-c^2\|\Phi\|)P^m .
\]
On the band complement let \(B=\beta^m I-P^m\). The scalar inequality \((z^s-\beta^s)^2\le C_m(\beta^m-z^m)\) holds for \(-\beta\le z\le\beta\). Thus
\[
    \langle w,(\beta^m I-R_m)w\rangle
       \ge (1-2c^2 C_m\|\Phi\|)\langle w,Bw\rangle
                         +\tfrac12\|\Phi^{1/2}w\|^2 .
\]
Make the coefficients small enough for both prefactors to be positive. Equality in the upper estimate again requires \(P^2w=\beta^2w\) and \(\langle h,Pw\rangle=0\) for every relation, which forces \(w=0\) on this complement. This proves DP. \(\square\)
