# Prescribing the spectral decay on one embedded sphere

**Theorem PW.** For every real \(p\ge2\) there is a smooth Riemannian metric on \(S^2\) whose first three positive eigenfunctions are odd, simple, have energies in \((1.9,2.1)\), and embed the sphere. Every subsequent energy exceeds \(5.6\). Denote this complete first band, with the unit included, by \(V\). For the probability-volume normalization, put
\[
 w_\mu=\left(\sum_{i,j=1}^3\|\Pi_\mu(f_i f_j)\|_2^2\right)^{1/2}.
\]
Writing \(w_j^*\) for the decreasing rearrangement over distinct energies,
\[
      c\exp(-Cj^{1/p})\ \le\ w_j^*\ \le\ C\exp(-c j^{1/p}).
                                                               \tag{PW1}
\]
In fact the even spectrum is simple and every high even line \(\phi_\mu\) has
\[
  e^{-C\mu^{1/p}}\le |\langle f_1^2,\phi_\mu\rangle|
             \le w_\mu\le C e^{-c\mu^{1/p}} .                  \tag{PW2}
\]
The density has round harmonic decay of Gevrey order \(p/2\). In particular \(p=2\) gives a real analytic metric. One can impose nonvanishing on the finitely many other even lines too.

This extends the logarithmic decay construction using the gap estimate of [LSQ](../equivalence_20261227b/last_spacing.md) and the isolated-line derivative of [LC](../equivalence_20261227b/last_coeff.md). The issue in changing their law is the degree cutoff. A polynomial of degree \(B^k\), with \(k>1\), does not produce the required exponent at energy \(B^2\). Below both the gap and square-coefficient tests use degree \(O(B)\), with different fixed constants.

## 1. The law and the spectral upper bound

Let \(\alpha=2/p\in(0,1]\), \(L_0\) be the nonnegative round Laplacian, \(P_l\) its degree \(l\) projection, and \(d\sigma\) round probability measure. Use the positive even density \(\rho\), metric \(\rho g_0\), and operator \(L=\rho^{-1}L_0\). Normalize eigenvectors for the moment with \(\rho\,d\sigma\). Take a fixed even polynomial background \(\rho_*\) very close to 1 with separated first triple as in [NM §1](../equivalence_20261227b/next_metric.md). For dyadic integers \(M\ge M_0\), add independent uniform round \(L^2\) balls in the even polynomials of degrees at most \(M\), with radii
\[
                         \varepsilon_M=\exp(-4M^\alpha).
\]
The support, including arbitrary conditional centers obtained by omitting one block, lies in a common small neighborhood with all the low cluster, embedding, first gap and Morse bounds of LC. Take \(M_0\) sufficiently large after fixing the background. Indeed each term has norm at most \(\sqrt{M+1}\exp(-2M^\alpha)\) in the space with norm \(\sum_l e^{2l^\alpha}\|P_l u\|_{2,\sigma}\). The law is supported in this space, which continuously controls each fixed smooth norm and the logarithmic norm of LC.

For \(s\in[0,1]\) use the weighted sum \(\|v\|_s=\sum_l e^{s l^\alpha}\|P_l v\|_{2,\sigma}\). Multiplication by \(q\) has operator norm at most
\[
                 \sum_{m\ge0}(2m+1)^{3/2}e^{s m^\alpha}\|P_mq\|_{2,\sigma}.
                                                               \tag{PW3}
\]
In fact a product of degrees \(l,m\) has degrees between \(|l-m|\) and \(l+m\), by the polynomial degree bound and orthogonality applied also to the other two pairings. There are at most \(2m+1\) outputs. Use subadditivity of the \(\alpha\)-power and the round supremum bound \(\sqrt{2m+1}\|P_mq\|_2\). Choose the background close enough to 1 and \(M_0\) large enough that (PW3) for \(\rho-1\) is less than \(1/2\). Thus multiplication by both \(\rho\) and \(\rho^{-1}\) is uniformly bounded at every such \(s\), by the Neumann series for the inverse. These estimates still hold with capped weights \(e^{s\min(l^\alpha,N)}\), since the weight ratio for an output and input is at most \(e^{s m^\alpha}\).

If \(L\phi=\mu\phi\), \(\mu\le C_*B^2\), \(\|\phi\|_{2,\rho}=1\), for \(B\ge1\), the round equation \(L_0\phi=\mu\rho\phi\) bounds the part of the capped norm above degree \(C_0 B\) by \(C C_* C_0^{-2}\) times the entire capped norm. Fix \(C_0\) so that the factor is at most \(1/2\). The low part costs at most \(C\sqrt{1+B}\exp((C_0B)^\alpha)\). First use smoothness for finiteness at a capped weight, then let \(N\) increase. We obtain
\[
     \|\phi\|_1\le C e^{C B^\alpha},\qquad
     \|P_{>H B}\phi\|_{C^1}\le C\exp\big((C-H^\alpha/2)B^\alpha\big).
                                                               \tag{PW4}
\]
The second inequality uses the degree derivative bound from NM. It also holds for \(\rho\). All constants preceding the \(H^\alpha\) term are independent of \(H\).

In particular \(\|f_i f_j\|_{1/2}\) is uniformly bounded by (PW3)–(PW4). For \(0\le s'<s\le1/2\),
\[
                  \|Lv\|_{s'}\le C(s-s')^{-2/\alpha}\|v\|_s
\]
by taking the supremum of \(l(l+1)e^{-(s-s')l^\alpha}\). Apply \(k\) times with equal decrements of \(1/(2k)\). This bounds the weighted \(L^2(\rho\,d\sigma)\) norm of \(L^k(f_i f_j)\) by \(C(C k^{2/\alpha})^k\). Projecting onto energy \(\mu\) and taking \(k=\lfloor c\mu^{\alpha/2}\rfloor\) with sufficiently small \(c\) gives the upper bound in (PW2), for the whole projected norm even with multiplicities. Round harmonic decay at \(p=2\) gives analyticity by the rotation charts of NM, choosing the complex chart radius sufficiently small.

Almost-sure simplicity and qualitative square nonvanishing on each finite prefix follow from [NO §3](../equivalence_20261227b/next_octaves.md). To specify why the change of law is harmless, the finite-prefix spectral determinant is analytic along each polynomial line on a contour chart. The splitting and nonvanishing proof in NM uses arbitrary even polynomial directions on an open set. These are dense in the new weighted space, and the argument with the compact derivative in round \(L^2\) is unchanged. At a zero, a polynomial direction has a nonzero finite derivative, by approximation of a nearby nonzero point and one-variable analyticity. On a neighborhood this derivative stays nonzero. Take a countable subcover and condition on all but a single block containing the direction. The zero set has zero length on the corresponding lines. The positive radii, full-dimensional ball laws and unbounded degrees suffice. Only even-sector simplicity is needed below.

## 2. A gap bound at the required exponent

Almost surely for all large dyadic \(B\), every pair of different even lines through energy \(10B^2\) has spacing at least \(\exp(-A B^\alpha)\) for a deterministic \(A\). Here are the details of the degree and probability losses in LSQ. On the round mean-zero even space take \(A_0=L_0^{-1/2}\) extended by zero on constants, and the compact positive pencil
\[
       K_\rho=A_0(M_\rho-|\rho\rangle\langle\rho|/\bar\rho) A_0,
                  \qquad \bar\rho=\int\rho\,d\sigma .
\]
Its eigenvalues \(\kappa_j\) in decreasing order are the reciprocals of positive even energies. For normalized eigenvectors \(u_j\), put \(v_j=A_0u_j-\overline{\rho A_0u_j}/\bar\rho\). Then \(\|v_j\|_{2,\rho}^2=\kappa_j\), \(L_0 v_j=\kappa_j^{-1}\rho v_j\), and \(\langle u_i,K_\rho'[h]u_j\rangle=\int h v_i v_j\,d\sigma\). The comparison with the round density puts the indices tested, including a neighbor on either side, below \(C B^2\), with energies \(O(B^2)\).

For neighbors \(v,w\) put \(W=v^2+w^2\), \(X=v^2-w^2\), \(Y=2vw\). Then \(\|X\|_2^2+\|Y\|_2^2=\|W\|_2^2\gtrsim B^{-4}\), in round norm. Applying \(L_0\) to \(W\) and integrating against \(W\) gives
\[
 \int W(|dv|_0^2+|dw|_0^2)\,d\sigma\le C B^2\|W\|_2^2 .
\]
Pointwise \(|dX|_0^2+|dY|_0^2=4W(|dv|_0^2+|dw|_0^2)\). Hence degree \(M=H_gB\), with a sufficiently large fixed dyadic \(H_g\), captures at least half the squared norm. One of the \(O(B^2)\) fixed orthonormal degree-\(\le M\) directions \(h\) has
\[
 |\partial_h(\kappa_j-\kappa_{j+1})|\ge B^{-C}
     \quad\hbox{or}\quad |\langle u_j,K_\rho'[h]u_{j+1}\rangle|\ge B^{-C}
\]
on the simple locus. This is a pointwise choice among a fixed list.

Along any line in any such direction, the locus where \(0<\kappa_j-\kappa_{j+1}<\delta\) and the corresponding alternative holds has length at most \(B^{C'}\delta\). For clarity, first and second operator derivatives of \(K_\rho\) cost polynomial factors. The sum \(F_j\) of its top \(j\) levels is the supremum of rank-\(j\) projection traces. Thus \(F_j+C B^{C'} t^2\) is convex on the line and \(F_j'\) has polynomial variation and supremum. On the simple locus its second derivative apart from \(\operatorname{tr}(Q_j K_\rho'')\) is the positive sum \(2\sum_{i\le j<l}|\langle u_i,K_\rho'u_l\rangle|^2/(\kappa_i-\kappa_l)\), where \(Q_j\) projects onto the first \(j\) lines. Integration proves the off-diagonal alternative. For the other, set \(d=2F_j-F_{j-1}-F_{j+1}\) and integrate \((\min(d,\delta))'d'\) using bounded variation. The bound is \(\delta(2\|d'\|_\infty+\operatorname{Var}(d'))\). These are exactly the line estimates of [LSQ §2](../equivalence_20261227b/last_spacing.md).

Condition on all but the block at \(M=H_gB\). The ratio of the projected ball volume to the ball volume is \(O(M/\varepsilon_M)\), by the Euclidean ball formula. After summing over directions and indices the failure probability is at most
\[
                     C B^C\exp(4H_g^\alpha B^\alpha)\delta .
\]
Take \(\delta=\exp(-(4H_g^\alpha+2)B^\alpha)\). Summability over dyadic \(B\) and the bound on the reciprocals' denominators prove the claim for a slightly larger \(A\). The constant mode is uniformly separated. These bounds do not assume independent gaps.

## 3. The lower coefficient bound

Fix the gap constant \(A\). For an even line at \(\mu\asymp B^2\) with gap at least \(e^{-(A+1)B^\alpha}\), write \(c_\phi=\langle f_1^2,\phi\rangle_\rho\). We use [LC §§2–3](../equivalence_20261227b/last_coeff.md) only through (LC13), **before** any restriction on the degree of the perturbation. With \(f=f_1\), a critical point \(x_0\) of \(f\), and \(\chi=(1-(x_0\cdot\omega)^2)^2\), the density direction there is
\[
 h=3\rho\chi\phi^3+\mu^{-1}\big((L_0\chi)\phi^3
       -12\chi\phi |d\phi|_0^2-8\phi^2\langle d\chi,d\phi\rangle_0\big).
\]
It obeys \(D c_\phi[h]\le-c B^{-2}\) and \(\|h\|_{2,\sigma}\le C B^{3/2}\). The cancellation in LC is \(h\phi=\mu^{-1}\rho(L-\mu)(\chi\phi^4)\), which removes the high reduced resolvent in this derivative. All uniform smooth and first-gap hypotheses of that estimate were fixed in §1.

Replace \(\rho,\phi\) in this expression by round polynomials through degree \(H B\). The resulting degree is at most \(6H B+10\), and (PW4) and polynomial low-derivative bounds give supremum error at most \(C B^C e^{(C-H^\alpha/2)B^\alpha}\). The unrestricted derivative norm on the supremum unit ball is \(\le C B^2 e^{(A+1)B^\alpha}\) by (LC8). Thus a sufficiently large fixed \(H\) gives an even polynomial direction with the same lower magnitude up to a factor two. Normalize it in round norm to obtain \(|D c_\phi[w]|\ge c B^{-4}\). The dependence of \(H\) on the already fixed gap constant is essential.

Choose another fixed dyadic \(H_c>6H+10\) with \(4H_c^\alpha>2(A+1)+2\). Condition on all blocks except the one of degree \(M=H_cB\). If a final line in \([B^2,4B^2]\) has gap \(\ge e^{-A B^\alpha}\), its index at the conditional center lies in \([B^2/2,5B^2]\) with gap at least \(e^{-A B^\alpha}/2\). Indeed the min–max displacement across the block is \(O(B^2 M\varepsilon_M)\). For every such center index the preceding direction can be chosen at the center, and its derivative keeps the same sign and at least half the lower magnitude throughout the block. To see this, continue the signs from the center. The bound (LC15) there and throughout the block gives derivative variation at most
\[
              C B^4 e^{2(A+1)B^\alpha} M^2\varepsilon_M=o(B^{-4}).
\]
For each index the length in parallel lines where \(|c_\phi|<\varepsilon_M B^{-12}\) is at most \(C\varepsilon_M B^{-8}\). The ball ratio costs \(O(M/\varepsilon_M)\) and there are \(O(B^2)\) indices. The resulting \(O(B^{-5})\) bound is summable and concerns the event of a bad coefficient **and** a good final gap. Together with §2 this proves (PW2) eventually, because the dyadic intervals cover the high energies. The fixed probability normalization only changes constants.

The even sector is the space on the antipodal quotient. Its counting function is comparable to energy by round comparison, and its eigenvalues are simple. Products \(f_i f_j\) are even. The upper bound in (PW2) outside the first \(j-1\) even lines bounds \(w_j^*\) above, and the corresponding lower bound on any first \(j\) high lines bounds it below, after changing constants. This proves (PW1). \(\square\)

For the dimension consequences, see [the product and cutoff theorem](product.md). No numerical fit to the distribution of spectral weights is used.
