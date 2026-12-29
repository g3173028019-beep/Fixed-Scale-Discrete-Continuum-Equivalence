# The heat-power direction costs a further spatial dimension

27 December 2026. This strengthens Theorem K-local of [the compact-defect note](kernel_sparse.md) by allowing the length of a frequency loop to vary. It uses only the strictly positive integer waits of the original observation protocol, even at short fixed heat times. The argument never compares rows by a presumed point identification.

**Theorem K-plus.** On a flat \(d\)-torus suppose a complete observed band contains both real components of each first character in some lattice basis. Give the torus any positive-definite cometric and any fixed positive heat time. In a countable reversible comparison for all strictly positive-gap words, assume the forced multiplier defects of these \(2d\) real probes are compact. For each integer \(t\ge1\),
\[
 \sup_x |B_{(2d+1)t}(x)|\ \ge\ (t+1)(2t^2+1)^d .
 \tag{KP1}
\]
The same supremum bound holds after deleting any finite list of centers. Consequently a uniform polynomial upper exponent must satisfy \(n\ge 2d+1\), and a uniformly separated Euclidean realization with bounded jumps needs at least \(2d+1\) dimensions. The first square four-torus band requires \(n\ge9\) under compact defects. In particular dimension eight, the endpoint of K-local, is excluded.

## 1. A row supporting a specified translated pattern

Use Fourier coordinates with the heat \(K\chi_p=e^{-Q(p)}\chi_p\), \(Q\) positive definite and \(D\) its polarization with \(Q(p)=D(p,p)\). Write \(u_p=U\chi_p\), where \(U\) is the forced isometry. The hypotheses imply compact defects for signed character multipliers, since each is a linear combination of real defects. Let \(Z_s\) be the unitary diagonal obtained by normalizing \(U\chi_s\) to modulus one, using value one at zeros. As in (K11),
\[
 \|Z_su_p-u_{p+s}\|
 \le 2\|L_{\chi_s}\chi_p\|+\|L_{\chi_{-s}}\chi_{p+s}\| .
\]
The right side tends to zero when \(|p|\to\infty\). For every fixed finite \(A\subset\mathbb Z^d\) and any sequence of centers \(p\) escaping to infinity, telescoping along fixed paths gives
\[
 \sum_{v\in A}\|Z^v u_p-u_{p+v}\|^2\ \longrightarrow\ 0 .
 \tag{KP2}
\]
The sum of \(w_x |u_p(x)|^2\) over sites missing even one frequency of \(p+A\) is bounded above by the left side, because a missing frequency gives the full contribution \(w_x|u_p(x)|^2\) in that term. Thus almost all of this probability weight is on rows with all frequencies of the translated pattern. In particular one can find such rows off any finite set, since each fixed \(u_p(x)\to0\) by orthonormality and positive site weight.

## 2. Many lengths and many sums

Let \(h_x\) be the evaluation row on the torus \(L^2\) from H1. The dual row formula of [C6](../reconstruction_20261226/dimension_count_flat.md) places each product of \(N\) letters \(M_{\chi_s}K\), \(s=0,\pm e_1,\ldots,\pm e_d\), applied to \(h_x\), in the span of rows in \(B_N(x)\). If the ball in question is infinite the conclusion is automatic. The zero letter uses the observed unit.

For any integral \(S\in[-t^2,t^2]^d\), use a word of \(2dt\) letters with total displacement zero and sum of all pre-letter displacements \(S\). To see the full choice, allocate \(2t\) consecutive slots per coordinate. Assign opposite signs or two zeros in each matched pair of slots from the two ends of its block. The possible signed sums of \(1,3,\ldots,2t-1\) with coefficients in \(\{-1,0,1\}\) cover every integer in \([-t^2,t^2]\), by induction. Each block returns to zero. Append between zero and \(t\) additional zero letters. This keeps \(S\) unchanged and permits every length \(N\in[2dt,(2d+1)t]\).

On each Fourier coordinate \(p\) the resulting word acts by
\[
       c_{N,S}\exp(-NQ(p)-2D(p,S))
\]
with a nonzero constant \(c_{N,S}\) independent of \(p\). We prove independence of all \(M=(t+1)(2t^2+1)^d\) such functions after evaluation at \(M\) sites of an appropriate frequency line. Unlike the fixed-length argument, the extra parameter \(N\) cannot be absorbed into a common scalar function of the test frequency.

Choose a nonzero integer direction \(v\) such that \(D(v,S)\) is distinct over the finite set of \(S\)'s. A finite union of proper linear hyperplanes cannot contain \(\mathbb Z^d\). For example test \((1,j,\ldots,j^{d-1})\) outside the finitely many roots of the corresponding nonzero polynomials. Put \(p=(m+k)v,\ k=0,\ldots,M-1\). The integer \(m\) will be sufficiently large. After nonzero row scalings the evaluation matrix of the \(M\) functions, with columns indexed by \(k\), is
\[
     \exp(-NQ(v) k^2-2D(v,S)k)\, z^{Nk},
                \qquad z=e^{-2mQ(v)} .
\]
Its determinant is a polynomial in \(z\) with nonzero lowest-order coefficient. Indeed a minimum of the sum of \(Nk\) in a determinant term assigns the smallest consecutive block of \(k\)'s to the largest \(N\), then the next block to the next largest \(N\), and so on. Any inversion between distinct \(N\)'s strictly increases the sum by the exchange argument. Inside each fixed block the coefficient determinant is a nonzero Vandermonde in \(\exp(-2D(v,S))\), times nonzero row and column factors arising from the initial offset of the block and the \(k^2\) term. The product of these determinants, up to the fixed sorting sign, is the coefficient of the least power. Therefore the matrix is invertible for all sufficiently large \(m\).

Use (KP2) with \(p=mv\) and offsets \(0,v,\ldots,(M-1)v\). All these frequencies occur in one row \(h_x\). Testing the word vectors at these frequencies only adds nonzero scalings by the corresponding Fourier coefficients of \(h_x\). There are thus \(M\) independent vectors in the span of the rows in the common ball, proving (KP1). Euclidean packing gives \(|B_k(x)|\le(1+2kL/a)^n\) for separation \(a>0\) and jump bound \(L\). This proves the dimension assertion. \(\square\)
