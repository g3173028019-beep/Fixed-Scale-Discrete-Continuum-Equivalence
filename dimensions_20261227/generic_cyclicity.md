# Generic nonvanishing of all higher eigenfunction integrals

## 1. Statement and use

**Theorem EC.** On every fixed closed connected smooth manifold of dimension \(d\ge2\), a residual set of smooth metrics has simple positive spectrum and
\[
               \int_M f_1\cdots f_m\,dV\ne0 \qquad(m\ge3)
                                                                    \tag{EC1}
\]
for every list of real nonconstant eigenfunctions, repetitions allowed. For surfaces the assertion also holds residually inside each fixed smooth conformal class. The restriction \(m\ge3\) is essential because of mean zero and orthogonality.

In particular the square of every nonconstant eigenfunction is cyclic under the positive heat powers, including on surfaces, and the same holds for a product from two distinct positive eigenlines after adjoining the unit. Thus [W+](finite_witness.md) and the six-insertion consequence of [CF](curvature_four.md) hold generically in all dimensions \(d\ge2\). The proof extends the square calculation of [P](../reconstruction_20261226/generic_probe.md). It uses reduced inhomogeneous eigenvalue equations and does not require that their solutions be in any heat or Poisson range.

## 2. First variation and removal of the metric tensor

Fix a finite list of positive eigenvalue indices in the open set of simplicity through them. Write \(H=-\operatorname{div}\nabla\), \(H f_i=\alpha_i f_i\), and \(P=\prod_i f_i\), \(P_i=\prod_{j\ne i}f_j\) with occurrences distinguished. Suppose the integral vanishes on a nonempty open region of metrics. Use ordinary volume. At each such metric define
\[
                (H-\alpha_i)u_i=P_i,\qquad u_i\perp f_i.
\]
Existence and uniqueness follow by the assumed vanishing and simplicity. Along any smooth one-parameter change in this open region choose local smooth real normalized eigenfunctions, with the same signs for repeated indices. The usual isolated spectral projection or Dirichlet-form variation justifies differentiation. Denote by \(D=\sqrt{\det g}\,g^{-1}\) the contravariant density in a chart, by \(\dot D=\sqrt{\det g}\, A\) its variation, and by \(\omega\) the relative volume variation. Differentiating the weak equation with test function \(u_i\) held fixed gives
\[
      \int P_i\dot f_i=\int\big(\omega\alpha_i f_i u_i-A(df_i,du_i)\big).
\]
The term in \(\dot\alpha_i\) vanishes by the orthogonality condition. Therefore
\[
  0=\int\big(\omega F-A:S\big),\qquad
    F=P+\sum_i\alpha_i f_i u_i,\qquad S=\sum_i df_i\odot du_i .    \tag{EC2}
\]
In dimension two use arbitrary local conformal variations, giving \(A=0\) and arbitrary \(\omega\), hence \(F=0\). For \(d\ge3\), \(A\) is arbitrary and \(\omega=\operatorname{tr}_g A/(d-2)\). This gives \((d-2)S=Fg\) throughout the open set. We claim again \(F=0\).

At any base metric of that open set use the localized transverse perturbations of [E1](generic_growth.md), with amplitude \(\varepsilon_N=N^{-p}\) and phase \(\varphi\). The eigenvalues converge and the isolated normalized \(f_{i,N}\) converge up to consistent signs in \(C^1\). The \(u_{i,N}\) have bounded \(L^2\) norms by the uniform gaps in the reduced resolvents and boundedness of \(P_{i,N}\). All \(f_{i,N}\) and \(u_{i,N}\) are bounded in \(H^{p+2}\) in fixed background norms. For the eigenfunctions this is (E2). For the reduced solutions use the uniform elliptic estimate there through order \(p\), with right side \(\alpha_{i,N}u_{i,N}+P_{i,N}\), and bootstrap from \(L^2\). Compact embedding and uniqueness imply their \(C^1\) convergence. In particular the \(u_i\) need not satisfy inverse heat estimates. These same estimates hold on surfaces with \(g_N=(1+\varepsilon_N\chi\cos(N\varphi))^{-1}g\) since then \(H_N=(1+\varepsilon_N\chi\cos(N\varphi))H\).

For \(d\ge3\) use \(g_N=g+\varepsilon_N\chi\cos(N\varphi)C+O(\varepsilon_N^2)\), with a nonzero transverse density variation giving nonzero \(C\) at the chosen point as in [EA](generic_algebra.md). If \(F\ne0\) there, select one component of \(C\) and a smaller support where its product with \(F\) has constant strict sign. Integrate that component of \((d-2)S_N-F_N g\) against \(\chi\cos(N\varphi)\) in coordinates. By the uniform \(H^{p+1}\) bounds it is \(O(N^{-p-1})\). The metric equation instead gives, upon division by \(\varepsilon_N\), a limit of one half the integral of \(\chi^2 F C\) in that component, nonzero by construction. This proves \(F=0\) on the entire open set in every dimension considered.

## 3. A polynomial derivation forces a contradiction

On formal variables \(x_i,y_i,a_i\) corresponding to \(f_i,u_i,\alpha_i\) define a derivation
\[
        Xx_i=a_i x_i,\qquad Xy_i=a_i y_i+\prod_{j\ne i}x_j,
                        \qquad Xa_i=0 .
\]
Every polynomial identity \(Q(x,y,a)=0\) valid pointwise throughout the open set implies \(XQ=0\) throughout that set. Indeed for \(z=(f,u)\) the chain rule gives
\[
         (XQ)(z,\alpha)=G:\sum_{ij} Q_{ij}(z,\alpha)\,dz_i\odot dz_j,
                   \qquad G=g^{-1},
\]
with the Hessian only in the \(z\) variables. At the oscillating metrics the tensor and the left side have the uniform \(H^{p+1}\) estimates proved above. Test the equation against \(\chi\cos(N\varphi)\) as in E1, keeping the base metric fixed in the nonoscillating term. By \(C^1\) convergence the contraction with each first cometric variation must vanish at the base metric, since one can localize in a patch of constant strict sign if it fails. For \(d\ge3\) these variations span by the rank-one argument of E1. For surfaces the conformal variation itself detects the required contraction with \(G\). The base metric was arbitrary. This proves the implication, including for repeated variables upon evaluation. Local continuous sign choices suffice.

Let \(s=\sum_i\alpha_i\), write \(Z_i=f_i u_i\), and now evaluate the resulting formal expressions. We have
\[
          XP=sP,\qquad X Z_i=2\alpha_i Z_i+P,
                    \qquad F=P+\sum_i\alpha_i Z_i=0 .
\]
Apply \(\prod_i (X-2\alpha_i)\) to \(F\). Every term vanishes as a function, by repeated use of the implication. The explicit result is
\[
    \left(\prod_i(s-2\alpha_i)
        +\sum_i\alpha_i\prod_{j\ne i}(s-2\alpha_j)\right)P=0.       \tag{EC3}
\]
At most one \(\alpha_i\) can be at least \(s/2\), since \(m\ge3\) and all are positive. In case of equality the single surviving term is positive. If all are smaller, every term is positive. In the remaining case name the dominant value \(\alpha_1\), set \(b=\sum_{i>1}\alpha_i\), \(\delta=\alpha_1-b>0\), and divide the coefficient by the nonzero product in its first term. The quotient is
\[
              -\frac b\delta+
                 \sum_{i>1}\frac{\alpha_i}{\delta+2(b-\alpha_i)}<0
\]
because there are at least two positive summands in \(b\). Hence the coefficient never vanishes. Unique continuation makes the product nonzero on a dense open set, contradicting (EC3).

The zero set for a fixed list is relatively closed on the open dense simplicity region, by local continuous choice and sign invariance of vanishing. Its closure has empty interior in the whole metric space. The simplicity arguments of E and CP and countable intersection over lists finish the proof. \(\square\)

This establishes the higher integral statement directly. Linear independence of finite monomials as functions alone would not give nonzero integrals against the constant. The use of the open family, rather than an isolated accidental identity, is essential.

**Relation to the December 26 proofs.** The earlier [curved review, Sections 2 and 7](../reconstruction_20261226/curved_review.md) already established square cyclicity on surfaces, all surface monomials in a fixed conformal class and the case of fewer than \(d\) distinct indices above dimension two. Here the varying-density argument removes that last restriction and gives a common polynomial derivation for the two cases. [ET](generic_transversality.md) strengthens the conclusion to independent prescription of finitely many moments.
