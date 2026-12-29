# The analytic scalar obstruction at six and eight

This completes [SL](six_late_plane.md) using its centered arclength coordinate \(-B\le s\le B\) and \(q(x)=(1-x^2)(1+cx^2)\). An alternative proof using MP appears in [the review](review_late_poles.md).

**Lemma SP.** For sufficiently large fixed \(\tau>0\), \(K=e^{-\tau L}\) on the radial space satisfies
\[
                 v\in\operatorname{ran}K,\quad Xv\in\operatorname{ran}K
                               \quad\Longrightarrow\quad v\ \text{constant}.
\]

Conjugate by \(U=(1+cX^2)^{-1/2}\), absorbing the fixed probability normalization into the unitary. The Schrödinger potential is
\[
              V=U''/U=2+c-\frac{2(1+c)}{1+cX^2}.
\]
On \(s=B+it\) put \(Z(t)=1/X(B+it)\). Near zero (S1) gives
\[
       (Z')^2=(1-Z^2)(Z^2+c),\quad Z(0)=1,\quad Z'(0)=0,\quad Z''(0)=-(1+c).
\]
The differentiated equation has a real analytic solution decreasing to zero at
\[
                T=\int_0^1\frac{dz}{\sqrt{(1-z^2)(z^2+c)}} ,
\]
then to \(-1\) at \(2T\), returning by reflection. Hence \(Z(t+2T)=-Z(t)\) and the odd multiples of \(T\) are simple zeros. Thus \(X\) continues meromorphically along that path, with simple poles at these points. The potential \(V_*(t)=2+c-2(1+c)Z(t)^2/(Z(t)^2+c)\) is regular there, even and \(2T\)-periodic.

For the normalized conjugated Neumann eigenfunctions \(\psi_n\), starting at \(n=0\), write
\[
       \psi_n(B+it)=\psi_n(B)y_n(t),\quad
       y_n''=(\lambda_n-V_*)y_n,\quad y_n(0)=1,\quad y_n'(0)=0 .
\]
The derivative at \(B\) vanishes and the value is nonzero. Along any compact segment and a small complex neighborhood continuation costs at most a polynomial in \(1+\lambda_n\) times \(e^{C\sqrt{1+\lambda_n}}\), by the initial elliptic bounds and the first-order system scaled by \(\sqrt{1+\lambda_n}\). Thus each heat expansion continues normally since \(\lambda_n=\nu^2 n^2+O(1)\), \(\nu=\pi/(2B)\). If \(Xv\) also belongs to the heat range then the continued conjugate of \(v\) vanishes at every pole, by continuing the product identity around the isolated poles.

Write \(z_n\) for half the trace of the fundamental transfer matrix through a period. Its determinant is one by the Wronskian. Cayley–Hamilton and evenness give
\[
   y_n((2j+1)T)=y_n(T)P_j(z_n),\quad P_0=1,\quad P_1=2z-1,\quad
                 P_{j+1}=2z P_j-P_{j-1}.
\]
Indeed the transfer based at \(T\) has the same trace, and \(y_n(-T)=y_n(T)\). The polynomials span the full polynomial ring.

For \(n\ge2\), \(\lambda_n\ge4/(1+c)>2+c\) by the Neumann Rayleigh comparison using \(w\ge1/(1+c),\ w\le1,\ 2B\le\pi\). The coefficient \(\lambda_n-V_*\) is positive. The Volterra integral equations for initial data \((1,0)\) and \((0,1)\) have positive iterates, with kernel \((t-u)(\lambda_n-V_*(u))\) on \(0\le u\le t\). This proves \(y_n(T)>0\) and strict increase of the two diagonal transfer entries with energy, using also the derivative of the second integral equation. Comparison with constant coefficients, \(C=2+c\), gives
\[
           \cosh(2T\sqrt{\lambda_n-C})\le z_n
                              \le\cosh(2T\sqrt{\lambda_n+C}).
\]
Thus \(z_n>1,\ \log z_n=2T\nu n+O(1)\) and \(y_n(T)\le C_1 e^{C_2 n}\). The conjugated constant continues proportionally to \(Z/\sqrt{Z^2+c}\), zero at \(T\). The conjugate of \(X\) continues proportionally to \(1/\sqrt{Z^2+c}\), nonzero at \(T\) and periodic, hence \(z_1=1\).

For \(v=Kh\) denote the preimage coefficients by \(h_n\). The pole conditions give
\[
          \sum_{n\ge1}h_n e^{-\tau\lambda_n}\psi_n(B)y_n(T)P(z_n)=0
                                    \quad\text{for all polynomials }P.
\]
For fixed \(i\ge1\) take \(P(z)=\prod_{1\le n\le M,n\ne i}(z-z_n)/(z_i-z_n)\), \(M\ge i\). The absolute denominator product is bounded below independently of \(M\) because the factors eventually exceed one. At \(n>M\) the numerator is bounded above by \(\exp((2T\nu n+C_3)M)\). The boundary values \(\psi_n(B)\) grow at most polynomially. For \(\tau\nu^2>2T\nu\) the tail thus tends to zero by Gaussian summation. The isolated coefficient \(h_i\) vanishes, proving SP. \(\square\)

## Consequences for the two orders

For an arbitrary given step one may first pass to a sufficiently large fixed odd integer power. The comparison then uses a subset of the original waits, with a finite increased jump bound and the same simple stationary eigenvalue. Use \(P,K\) for the chosen powers and \(g\) for the microscopic probe. Pairing propagated half words through length three at order six gives the isometry \(U\) from the whole radial space by the density established in SL. It intertwines the steps and satisfies \(P M_g Uv=U K(fv)\) on the pair space, by appending a letter and one propagation to the pair states.

Let \(h_x=U^*(\mathbf1_x/\sqrt{\pi_x})\). For support balls about one fixed site write \(E_R,O_R\) for the spans of their even and odd projections, respectively. By taking adjoints,
\[
       K E_R\subset E_{R+1},\qquad K O_R\subset O_{R+1},
                                     \qquad f K O_R\subset E_{R+1}.
\]
The last inclusion tests only on even inputs, which all belong to the pair space. The spaces \(K^j f K O_R,\ 0\le j\le R\), form a direct sum by SP. Otherwise cancel the smallest power of \(K\) in a relation to obtain \(fK v\in\operatorname{ran}K\) for some nonzero odd \(v\), impossible. Thus
\[
                      (R+1)\dim O_R\le \dim E_{2R+1}.
\]
On a separated bounded-jump line the right side is \(O(R)\), but the union of the odd row spans is dense in an infinite-dimensional space by the isometry and connectivity. This excludes a line at six and seven.

At eight, the same pairing with up to four factors in each half gives the propagated identity on the whole triple space, hence on every radial input. The full row spans \(D_R\) now satisfy
\[
                K D_R+f K D_R\subset D_{R+1},\qquad
                           \dim D_{R+1}\ge2\dim D_R-1
\]
since the intersection has dimension at most one by SP. Their union is dense and the growth therefore exponential, impossible in finite Euclidean dimension. Together with [the construction](six_late_plane.md), this proves SL. \(\square\)
