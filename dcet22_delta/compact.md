# DCO. What fails without the mark condition in finite-order compactness

**Result.** The limiting argument of [DC](../dcet22/depth_compact.md) up through the two row equations survives removal of (DC1). There is a concrete obstruction to deducing the remaining boundedness or absolute convergence from the finite-order isometries and local stochastic bounds alone. Even with the **same record at every order**, two fixed rationally independent times, a uniform jump bound on a line, complete cutoffs, a common finite energy-row bound and a uniform positive floor on every nonzero transition, the limiting labels can be essentially unbounded and the limiting path words need not be integrable. This example has a finite reversible source, outside the smooth class. It shows a failure of this compactness proof and does not refute an existence equivalence for smooth records after replacement of the comparison.

## 1. What still passes for smooth records

Keep all hypotheses of DC except (DC1). The time bounds of [DS](../dcet22/depth_short.md), the finite energy-row counts of [DF](../dcet22/depth_lower.md), and the mass tails of DC are unchanged. At every retained slot \(x\), \(\alpha_{i,x}\to\alpha_x>0\) and \(|g_{i,p}(x)|\le1/\alpha_{i,x}\). Diagonal extraction gives finite pointwise limits \(g_p(x)\). The uniform fourth estimate (DC2) gives \(g_p\in L^4(\pi)\), strong convergence of the counting columns \(\alpha_i g_{i,p}\) and strong convergence of every retained marked transition row by (DC3). Thus, with \(J\) the weak limiting contraction, one still has
\[
      PJ=JK_t,\qquad (P D_p)_{\rm row} J=J K_t M_p,
                 \qquad J f_p=\alpha g_p .                         \tag{DCO1}
\]
The left side of the second equality is evaluated at each retained row. This is valid on the entire reached space by density and the norm of the individual marked row. It does not assert \(D_pJv\in\ell^2\), and moving \(P\) by self-adjointness in this equality requires further justification.

One precise weakening for the Gram argument is uniform integrability of \(|g_{i,p}|\,|U_i v|^2\) for each fixed finite spectral \(v\), in probability coordinates. Here uniform integrability includes the usual bound on the integrals. Under it, pair two fixed finite spectral columns and use \(2|ab|\le |a|^2+|b|^2\) to pass the full finite-order compression by the mass tails, giving \(\langle Ju,D_pJv\rangle=\langle u,M_pv\rangle\) as an absolutely convergent form. At a fixed finite order compare on any fixed finite spectral set once it lies in the shorter space. For the Gram itself, a sufficient condition is the corresponding bound for \(|g_{i,p}|^2 |U_i v|^2\) in **integral only**, uniformly in \(i\) for each fixed \(v\). Then \(D_pJv\in\ell^2\) by Fatou. Moving \(P\) in (DCO1) gives the Gram propagation of DC on finite spectral pairs. The products \(M_pv\) have finite spectral support by DF. Symmetry, the normalized unit and cyclicity imply \(J^*J=I\). This last argument still gives no bound on the limiting marks.

## 2. A fixed record with arbitrarily deep chains

Let \(r=10^8\), \(q=r^{-5/4}=10^{-10}\). Use the fixed time list \(t=1,\ 1+\sqrt2/10000\). Put
\[
          b=(4/r)^t,\qquad c=(2/r)^t .
\]
At both times \(1.9/r<c\le2/r<3.8/r<b\le4/r\). The source is the three-atom law of \(f=0,\sqrt2,-\sqrt2\) with masses \(1/2,1/4,1/4\). Its orthonormal basis is \(1,f,h=f^2-1\), with \(fh=f\). Use the reversible transition with density \(1+b f(x)f(y)+c h(x)h(y)\) relative to the destination mass. This density is strictly positive. The complete cutoff through energy \(-\log(4/r)\) consists of \(1,f\). All target words are fixed.

For \(L\ge2\) use layer zero with one atom and layers \(1,\ldots,L\) with two atoms, signs \(\sigma=\pm1\) equiprobable conditionally. Define
\[
     Z=\sum_{l=0}^{L-1}q^l,\quad m_i=q^{i-1}/Z,\quad
     u_i=u_1 r^{i-1},\quad
     u_1=\frac{2Z}{\sum_{l=0}^{L-1}(qr)^l},\qquad u_0=0.
\]
Give each positive layer mass \(\rho_i=m_i/u_i\) and put \(\rho_0=1-\sum_{i\ge1}\rho_i\). Thus \(1.98\le u_1\le2\), \(0.49<\rho_0<0.51\). The transported labels are \(g=\sigma\sqrt{u_i}\) and \(H=u_i-1\), with \(g=0\) at zero. Then \(1,g,H\) are orthonormal because \(\sum\rho_i u_i=1,\ \sum\rho_i u_i^2=2\). The conditional signs are essential.

## 3. The even and odd transition blocks

On layer functions take the tridiagonal matrix \(Q\) with downward probabilities
\[
 Q_{i,i-1}=\frac{(1-c)\sum_{k=i}^L \rho_k(u_k-1)}
                         {\rho_i(u_i-u_{i-1})},\quad 1\le i\le L .
\]
Fill upward entries by reversibility for \(\rho\) and diagonal entries by unit row sums. Telescoping adjacent flows gives \(Q u=1+c(u-1)\), including the endpoints.

On positive layers define a signed matrix \(R\) by
\[
 R_{i,i-1}=\frac{\sum_{k=i}^L m_k(u_k-2)}
                         {m_i(u_i-u_{i-1})},\quad 2\le i\le L .
\]
Fill upward entries by reversibility for \(m\) and the diagonal by unit row sums. Telescoping now gives \(Ru=2\mathbf1\) by \(\sum m_i u_i=2\). Let
\[
             D_{ij}=b\sqrt{u_i/u_j}\, R_{ij}\quad(i,j>0).
\]
This is reversible for \(\rho\) and will act on odd sign functions. On positive layers use the transition
\[
       P((i,\sigma),(j,\tau))=(Q_{ij}+\sigma\tau D_{ij})/2 .
\]
The transitions to and from zero use \(Q\), splitting any positive destination layer equally. This is reversible by construction.

Here are quantitative sign and cutoff checks. For \(i\ge2\) the down entry of \(Q\) is
\[
 \frac{1-c}{1-1/r}\left(\sum_{l=0}^{L-i}q^l-
            u_i^{-1}\sum_{l=0}^{L-i}(q/r)^l\right).
\]
Using \(u_i\ge1.98r\) and \(q=0.01/r\) gives
\[
 1-1.6/r<Q_{i,i-1}<1-0.88/r,\qquad
               0.87/r<Q_{ii}<1.6/r
\]
since \(Q_{i,i+1}\le q/r\). The same formula for \(R_{i,i-1}\) has prefactor \(1/(1-1/r)\) and inner sums \(\sum(qr)^l-2u_i^{-1}\sum q^l\). It lies between \(0.99\) and \(1.02\), so \(|R_{ii}|<0.03\). Therefore \(|D_{i,i-1}|\le 4.08/\sqrt r\), \(|D_{ii}|<0.12/r\) there. The reverse edges have the same ratios to \(Q\). At \(i=1\) the down entry of \(Q\) is \((1-c)\rho_0/m_1\), between \(0.48\) and \(0.52\), and \(Q_{01}=(1-c)/u_1\). The first odd diagonal has magnitude at most \(b\). These give \(|D_{ij}|<Q_{ij}/2\) on every positive-layer edge and loop. The nonzero entries of the full transition have an \(L\)-independent positive floor, since the positive-layer successive mass ratio \(q/r\) is fixed. Ordering by layers puts all atoms on a line with jumps at most three spacings.

The symmetric counting compression of \(Q\) outside layers zero and one has upper norm at most \(1.6/r+2\sqrt{q/r}=1.8/r<c\) by row sums. Its codimension is two. The eigenvectors \(1,H\) of \(Q\) already have eigenvalues \(1,c\), so no other eigenvalue can reach \(c\). On the odd block \(D\sqrt u=b\sqrt u\). Its off-diagonal entries are strictly positive on adjacent positive layers. Adding a sufficiently large scalar identity gives an irreducible nonnegative matrix with a strictly positive eigenvector, so \(b\) is a simple maximal eigenvalue of \(D\). Hence the complete upper cutoff holds. No positive semidefinite constraint on the full transition is used.

## 4. Exact all-order agreement and failure in the limit

Send \(1,f,h\) to \(1,g,H\). Ordinary action intertwines by construction. For a letter followed by a step the only remaining tests are
\[
         P g^2=1+cH,\qquad
         P(g H)=\sigma b\sqrt{u_i}\,(R(u-1))_i=b g .
\]
Thus \(P M_g U=U K_t M_f\) on the entire source. Every mixed, strictly positive-gap stationary word agrees, by propagating from the rightmost letter. The rows occupy at most three energies. Every individual finite model has bounded labels. One may use these very models at orders tending to infinity.

For each fixed \(i>0\) the limiting mass is positive and \(u_i\to u_* r^{i-1}\) with \(u_*=2(1-qr)/(1-q)\). Thus (DC1) fails for every fixed bound on every subsequence. The limiting Gram columns nevertheless converge strongly in counting coordinates, since the squared tail for \(H\) is \(O((qr)^i)\). In contrast, \({\bf E}|g|H^2\) and \({\bf E}g^2 H^2\) diverge, since already \(q r^{3/2}>1\). Even \({\bf E}|g|^6\) diverges in the limit, and the uniform holding floor shows that the absolute six-letter path product has infinite mean by restricting to paths staying at a single site. The signed propagated identities hold rowwise throughout. The compressed matrix entry involving \(g H^2\) is zero at every finite stage by sign cancellation.

This obstruction goes beyond a failure of a fourth-order diagonal estimate. Higher propagated norms are uniformly bounded here at every order, and the ordinary intertwiners converge strongly on all three columns. In particular no argument based solely on these isometries, the stochastic and geometric bounds, finite support of evaluation rows and closed cutoffs can infer bounded limiting labels, or even absolute integrability of the limiting record. The source itself has a bounded comparison. Nothing here rules out replacing an escaping sequence by a different comparison. For the smooth problem the general removal of (DC1) in the exact-dimension conclusion remains open.
