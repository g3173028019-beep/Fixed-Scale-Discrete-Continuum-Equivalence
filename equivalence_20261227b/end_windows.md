# Spectral dispersion on arbitrarily placed logarithmic windows

The local collapse theorem [SC](focus_collapse.md) forces tiny nonzero eigenvalues. Their magnitudes could in principle all be equal. A second consequence of the Gaussian identity rules this out even for a window chosen after seeing the comparison. The key is to compare the products of two translated heat operators at a fixed sum of their translation indices. Spectral windows can be handled with rational functions of **fixed degree**, independent of their location. The rank estimates are therefore uniform even for exceptionally small eigenvalues.

## 1. Statement

Use the hypotheses of [SC](focus_collapse.md) with \(m=3d+1\). The finite inequality below uses only the two signed measured shifts and the propagated heat identities. The applications use compactness for the lower bound on the local reached rank.

For a finite set \(S\), use symmetric counting coordinates, \(F=\operatorname{ran}(\mathbf1_S J)\), \(D=\dim F>0\), \(e=e_1(S)\) and \(B=E_F P|_F\) as in SC. For \(t>0,\ W\ge0\), let \(n_B(t,W)\) count the eigenvalues of \(B\) with absolute values in \([t,t e^W]\), including multiplicities.

**Theorem EW.** With a constant depending only on the heat exponent of the chosen direction,
\[
           \frac{n_B(t,W)}{D}
           \le C\left(\frac{(1+\sqrt W)e}{D}\right)^{1/8}
              \qquad(t>0,\ W\ge0).                            \tag{EW1}
\]
This is a uniform bound on a single interval, including intervals degenerating to a point. In the selected balls \(S=B_s(x)\) of SC, \(R\le s\le 2R\), its right side is \(O(((1+\sqrt W)/R)^{1/8})\).

## 2. Products with equal index sum

By [SC3](focus_collapse.md), the injective \(H=J^*|_F\), a unitary \(V\) and the self-adjoint \(B\) satisfy
\[
 \operatorname{rank}(HV^{\pm1}-T^{\pm1}H)\le6e,\qquad
 \operatorname{rank}(HB-KH)\le2e.
\]
Write \(a=Q(\nu)>0\), and choose integers \(k,N\ge1\). Put \(B_i=V^{ki} B V^{-ki}\) for \(1\le i\le N\). Their smooth counterparts
\(K_i=T^{ki} K T^{-ki}\) are diagonal with entries
\(\exp[-Q(p-ki\nu)]\). For \(i+j=l+h\) and \(i<l<h<j\) the quadratic expansion gives
\[
                 K_i K_j=\alpha K_l K_h,\qquad
     \alpha=\exp[-2a k^2(l-i)(j-l)].                           \tag{EW2}
\]
In fact \(i^2+j^2-l^2-h^2=2(l-i)(j-l)\). All smooth operators commute. Telescoping the intertwining errors and using injectivity of \(H\) gives
\[
 \operatorname{rank}[B_i,B_j]\le CkNe,\qquad
 \operatorname{rank}(B_iB_j-\alpha B_lB_h)\le CkNe.             \tag{EW3}
\]
The first holds for every pair and the second for (EW2). No conditioning bound on \(H\) is needed.

If matrices \(A,A'\) have commutator of rank at most \(r\), the commutator of any two rational functions of them, of bounded degrees and with no poles on their respective spectra, has rank at most a constant times \(r\). Indeed use the product rule for commutators and \([X^{-1},Y]=-X^{-1}[X,Y]X^{-1}\) successively in the two variables. This estimate is independent of the scalar coefficients. In particular we may rearrange any bounded number of the factors below with total rank error \(O(kNe)\).

## 3. A uniform window estimate

Set \(b=t e^W\), and introduce the nonnegative rational function
\[
          f(x)=\frac{x^2}{x^2+t^2}\frac{b^2}{b^2+x^2},
          \qquad u(x)=\frac{x b^2}{(x^2+t^2)(b^2+x^2)}.
\]
Thus \(f=xu\), \(0\le f\le1\), \(f\ge1/4\) on the desired absolute window, \(\|u\|_\infty\le1/t\), \(\|x f(x)\|_\infty\le b\) on the real line. Write \(F_i=f(B_i)\). These are positive contractions with common trace \(\mu D\).

For two distinct pairs \(i<j,\ l<h\) of the same sum, order them by \(i<l\), so \(i<l<h<j\). Any product of the four \(F\)'s in any order equals, up to rank \(O(kNe)\),
\[
           u(B_i)u(B_j) B_i B_j F_l F_h
       \quad\text{and hence}\quad
           \alpha\,u(B_i)u(B_j)(B_lF_l)(B_hF_h).
\]
The second product has norm at most \(\alpha e^{2W}\). Choose
\(k=\lceil\sqrt{(2W+1)/(2a)}\rceil\). This norm is at most
\(\exp[-(l-i)(j-l)]\le\exp[-(l-i)]\). The original product is a contraction, so its absolute trace is at most
\[
                      CkNe+D e^{-(l-i)} .                      \tag{EW4}
\]
For example its difference from the last product has norm at most two and rank \(O(kNe)\). At no point is a rank error estimated by the norm of an intermediate inverse.

For each integer sum \(s\) put
\[
                     Y_s=\sum_{1\le i<j\le N,\ i+j=s} F_i F_j .
\]
The diagonal terms in \(\operatorname{tr}Y_s^*Y_s\) are at most \(D\) each. For the other terms use (EW4). The sum of the exponential terms for each fixed first index is bounded by a numerical constant. It follows that
\[
 \operatorname{tr}Y_s^*Y_s\le C(DN+kN^3e),\qquad
 |\operatorname{tr}Y_s|\le C D\left(\sqrt N+N\sqrt{kNe/D}\right).
\]
On the other hand
\[
 \begin{split}
     (N\mu)^2 D
       &\le \operatorname{tr}\left(\sum_i F_i\right)^2
         =\sum_i\operatorname{tr} F_i^2+2\sum_s\operatorname{tr}Y_s\\
       &\le ND+C DN\left(\sqrt N+N\sqrt{kNe/D}\right).
 \end{split}
\]
The middle term denotes the trace of the square. Therefore
\(\mu\le C(N^{-1/4}+(kNe/D)^{1/4})\). If \(0<ke<D\), take \(N\) comparable to \((D/(ke))^{1/2}\). If \(ke\ge D\), use the trivial bound and \(k\le C_a(1+\sqrt W)\). If \(e=0\), let \(N\) increase without bound. The inequality \(n_B(t,W)\le4\mu D\) completes (EW1). \(\square\)

## 4. Transfer to the actual transition on the ball

On the critical balls of SC we have \(D\ge c_0 R^m,\ |S|\le C_1 R^m,\ e\le C_2R^{m-1}\). The proof of (SC4) gives at least \(D/3\) absolute eigenvalues of \(B\) at most \(\tau=\exp(-c_3R^2)\) for a sufficiently small fixed \(c_3>0\). The kernel has dimension at most \(2e\). For any union \(\mathcal I\) of \(L\) absolute windows of log width \(\le W\), (EW1) removes at most \(C L D((1+\sqrt W)/R)^{1/8}\) further eigenvalues. Thus \(B\) has at least \(D/4\) absolute eigenvalues in
\[
                         (0,\tau]\setminus\mathcal I             \tag{EW5}
\]
when \(L\le c_4(R/(1+\sqrt W))^{1/8}\), taking \(R\) large and \(c_4\) small.



The actual Hermitian matrix \(P_{SS}\) differs from
\(B\oplus ((I-E_F)P_{SS}|_{F^\perp\cap\mathbb C^S})\)
by rank at most \(2e\). Indeed the off-diagonal block has rank at most \(e\) by SC2. For Hermitian matrices whose difference has rank at most \(r\), at any spectral cut the counts on one side differ by at most \(r\), by intersecting the relevant subspace with the kernel of the difference. This holds for either convention at the endpoint. Thus on (EW5), a union of at most \(2(L+1)\) signed intervals, the loss is at most \(8(L+1)e=o(D)\). The other direct summand can only add to the count.

**Corollary EWA.** At least \(cR^m\) of the nonzero absolute eigenvalues of the actual compression on a critical ball are at most \(\exp(-cR^2)\) and outside any specified union of at most \(c(R/(1+\sqrt W))^{1/8}\) logarithmic windows of width \(W\). This includes a list of exact values chosen after seeing the actual compression. In particular these tiny eigenvalues occupy at least \(c R^{1/8}\) distinct multiplicative scales of fixed log width.

Passing to a disjoint partition with \(o(R^m/L)\) discarded sites also preserves a positive count outside the windows by the same rank inequality. A partition with just a fixed small fraction of discarded sites would not by itself suffice when \(L\) tends to infinity. The number of eigenvalues of a finite submatrix does not directly control the number of different scalar entries in its rows.
