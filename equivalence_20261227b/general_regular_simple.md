# Removing every transverse common zero in the heat-product criterion

Use [HA](lead_analytic.md) on a smooth eigenfunction coordinate chart \(t=(t_1,\ldots,t_d)\) and \(K=e^{-\tau\Delta}\) for any fixed \(\tau>0\). No analyticity of the original metric is assumed. In this note \(u,t_i u,t_i t_j u\) are heat vectors at one common positive time, with no bound on the norms of their preimages. The observed coordinate eigenvalues are \(\lambda_i>0\).

**Theorem RS.** If \(u(p)=0\) but \(du(p)\ne0\), the metric is analytic in the original observed coordinates on a neighborhood of \(p\). This includes a shared zero of all the admissible heat vectors, provided some admissible vector is transverse there. Consequently at every nonanalytic point of an immersed band all members of \(\mathcal D_2\) have zero first jet, including the value. The theorem also holds for heat vectors of the full smooth space, without restricting to the reached space.

The multiplier identities lose one derivative at a transverse zero. The proof compensates for it by estimating derivatives of the metric one order behind those of the heat variables in a chart containing \(u\) itself as a coordinate.

## 1. Normalizing the division

For complex inputs take a real or imaginary part with nonzero differential. After permuting coordinates take \(x_1=u,\ x_i=t_i\) for \(i\ge2\), and write \(t_1=\varphi(x)\). This is an ordinary smooth coordinate change, with \(\partial_1\varphi\ne0\). Let \(a^{ij}=\langle dx_i,dx_j\rangle\) denote the cometric in these coordinates and \(L=\Delta\) expressed there. Its drift coefficients are \(Lx_1=Lu\), \(Lx_i=\lambda_i x_i\) for \(i\ge2\). Put \(v_i=t_i u,\ w_{ij}=t_i t_j u\) and use the list \(Y=(u,v_i,w_{ij},t_1,\ldots,t_d)\). Each entry is a heat vector, since the coordinates \(t_i\) are eigenfunctions. Use the overlapping sequences
\[
                     V_\ell=(L^\ell Y,L^{\ell+1}Y),\qquad
                             LV_\ell=V_{\ell+1}.
\]
For \(i,j\ge2\),
\[
       2x_1 a^{ij}=x_i Lv_j+x_j Lv_i-Lw_{ij}-x_i x_j Lu .
                                                                \tag{R1}
\]
For every \(i\), including 1, write
\[
          C_i=\tfrac12(\lambda_i t_i x_1+t_i Lu-Lv_i).
\]
Then \(a^{1i}=C_i\) for \(i\ge2\), and
\[
            a^{11}=\frac{C_1-\sum_{j\ge2}C_j\partial_j\varphi}
                                      {\partial_1\varphi}.      \tag{R2}
\]
Indeed \(C_i=\langle du,dt_i\rangle\). The denominator in (R2) is bounded away from zero on a sufficiently small closed coordinate ball about \(p\). The division in (R1) has a different meaning. Its numerator \(B(x)\) vanishes on the entire local slice \(x_1=0\), so
\[
                B(x)/x_1=\int_0^1\partial_1 B(\theta x_1,x')\,d\theta .
                                                                \tag{R3}
\]
For any derivative of this quotient the extra factors \(\theta\) have magnitude at most one. The map \((x_1,x')\mapsto(\theta x_1,x')\) does not decrease distance to the boundary of a ball centered at \(p\). No coordinate change involving a derivative of an unknown coefficient is used.

## 2. A distance-weighted elliptic estimate with one derivative of loss

Take such a ball \(B\) with radius at most one, and write \(\delta(x)=\operatorname{dist}(x,\partial B)\). Use the maximum norm of ordered partial derivatives. Put \(w(k)=(k+1)^{-4}\) and for \(k\ge1\) aim for
\[
      U_{\ell,k}:=\sup_B \delta^{k-1}|D^k V_\ell|
           \le M H^\ell A^{\max(k-2,0)}(k+\ell)!\,w(k).        \tag{R4}
\]
The order-zero supremum is bounded by \(M H^\ell \ell!\) and the first two orders satisfy (R4) after fixing \(H,M\) sufficiently large independently of \(A\). For every fixed \(k\) the ratio to the proposed bound is bounded uniformly over \(\ell\) for any \(A\ge1\). Indeed split the heat time into halves and use one half for the smooth \(C^k\) norm and the other for the spectral powers at levels \(\ell,\ell+1\). A slightly enlarged \(H\) absorbs the fixed polynomial loss, as in HA.

Write
\[
      C_s=\sup_B \delta^s\max\big(|D^s a|,|D^s b|\big),\qquad
                             b=(Lx_i)_i .
\]
If (R4) holds through order \(k\ge2\), and \(D\) denotes the supremum of the ratios at order \(k+1\), the formulas (R1)–(R3) give, with \(C_0'\) independent of \(A,k,D\) for all sufficiently large \(A\),
\[
 C_s\le C_0' A^{s-1}s!(s+1)^{-3}
       \begin{cases}
          1,&1\le s<k,\\
          \max(1,D),&s=k .
       \end{cases}                                              \tag{R5}
\]
For details, products of finitely many undifferentiated entries of \(V_0\) satisfy the same spatial bounds as (R4), with a new fixed constant. A split into positive derivative orders \(i,j\) uses total distance exponent \(i+j-2\le i+j-1\) and powers of \(A\) no greater than \(\max(i+j-2,0)\). The binomial coefficients cancel the two factorials against the target factorial. The convolution of \((k+1)^{-p}\) with itself is bounded by a fixed multiple of \((k+1)^{-p}\) for \(p>1\), by splitting at the midpoint. At order \(k+1\) only a single top-order derivative can occur. Formula (R3) now costs exactly one derivative, so \(\delta^s D^s(B/x_1)\) is bounded by the order \(s+1\) estimate, giving (R5) since \((s+1)!/(s+2)^4\le s!/(s+1)^3\). The same shifted estimates hold for \(\partial_j\varphi\). Products of these shifted variables have weight \(\delta^s\) at order \(s\) and satisfy the convolution bound with \(p=3\). Reciprocation of \(\partial_1\varphi\) preserves them by differentiating its product with its inverse. After isolating the highest derivative on the inverse, all split terms have an extra factor \(A^{-1}\). Their uniform convolution bound can be absorbed by fixing \(A\) sufficiently large. The one remaining endpoint term uses the fixed reciprocal bound and the estimated derivative, linear also at the top order. This proves (R5) including (R2).

Apply [HA8](lead_analytic.md) in the \(x\)-chart to \(D^k V_\ell\) at radius \(\epsilon\delta(x)/(k+1)\). The operator is the original smooth uniformly elliptic operator expressed in fixed smooth coordinates, so the local estimate has one fixed constant. Multiplying by \(\delta(x)^k\) and controlling the ratios of distances as in HA gives
\[
 \begin{split}
 U_{\ell,k+1}\le C\Big(&
     (k+1)\epsilon^{-1} U_{\ell,k}
     +\frac{\epsilon}{k+1} U_{\ell+1,k}\\
    &+\frac{\epsilon}{k+1}
        \sum_{s=1}^k {k\choose s} C_s
                  (U_{\ell,k-s+2}+U_{\ell,k-s+1})\Big).
 \end{split}                                                     \tag{R6}
\]
In the second-order commutator the total distance exponent is \(s+(k-s+2)-1=k+1\), precisely the exponent available from the radius factor. This explains the shifted distance weights in (R4).

Divide by the right side of (R4) at order \(k+1\). The first two terms have combined ratio at most \(C'(1/(\epsilon A)+\epsilon H/A)\). The second-order term \(s=1\) costs at most \(C''\epsilon D\) by the fixed first-order coefficient bound. For \(2\le s\le k\), put \(j=k-s+2\). The exponent of \(A\) in the product is \((s-1)+(j-2)=k-1\), exactly the target exponent. The factorial ratio satisfies
\[
        \frac{k!}{(k-s)!}\frac{(k-s+2+\ell)!}{(k+1+\ell)!}
                 \le \frac{j(j-1)}{k+1} .
\]
Consequently after including \(1/(k+1)\) from (R6), the sum of the remaining numerical factors is bounded by
\[
       \sum_{s=2}^k
          \frac{j(j-1)(k+2)^4}
               {(k+1)^2(s+1)^3(j+1)^4}\le C''' .
\]
For \(s\le k/2\) bound by \(C(s+1)^{-3}\). For \(s>k/2\) bound by \(C(k+1)^{-1}(j+1)^{-2}\). In these terms the only possible unknown ratio is \(D\) in \(C_k\), since \(j\le k\). The drift terms cost at most another fixed multiple of the same bound, using \(j-1\) in place of \(j\) in the derivative and \(w(j-1)\le16 w(j)\). At \(s=1\) in the drift use the preceding order directly.

Taking the supremum gives
\[
               D\le C_1\left(\frac1{\epsilon A}
                          +\frac{\epsilon H}{A}\right)
                             +C_2\epsilon\max(1,D).
\]
All constants are independent of \(k,\ell,A\) for \(A\) sufficiently large. Choosing first \(\epsilon\) small, then \(A\) large, gives \(D\le1\), since \(D\) is finite. This closes the induction on every tower level. Analyticity of \(V_0\) follows on smaller balls by Taylor's formula. Now (R1) is analytic division by one coordinate with a removable zero, and (R2) is ordinary analytic division by a nonzero function. Thus the new cometric is analytic. Since \(t=(\varphi,x_2,\ldots,x_d)\) is analytic with invertible Jacobian, the original cometric and metric in \(t\) are analytic too. This proves RS. \(\square\)

The use of a single common vector has no genericity condition and does not require a lower bound for its gradient away from the chosen ball. A multiple zero at which every admissible differential vanishes remains outside this argument.
