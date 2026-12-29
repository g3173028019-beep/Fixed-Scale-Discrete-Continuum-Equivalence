# A flat torus rules out even the matching uniform growth exponent

26 December 2026. Exact comparison at a fixed positive heat time, using arbitrary lengths and **only strictly positive waits**. The countable transition can be noncompact, with an arbitrary nullspace and additional fast spectrum.

**Theorem C6.** Let a finite observed band on a flat \(d\)-torus contain the unit and the real and imaginary parts of a lattice basis of characters, \(d\ge1\). Suppose a countably atomic reversible stationary chain matches the restricted transition and every positive-gap stationary word, with bounded observed functions. In its undirected support graph write \(B_k(x)\) for the ordinary ball of \(k\) steps. Then
\[
        |B_{5k+1}(x)|\ \ge\
        V_d(k):=\#\{v\in\mathbb Z^d:\|v\|_1\le k\}
           \qquad(k\ge1)
 \tag{1}
\]
for every site \(x\). In fact **no** constant \(C\) can satisfy
\[
                     |B_k(x)|\le C(1+k)^d
                     \qquad\text{for every }x,k .
 \tag{2}
\]
Thus at \(d=4\) there is no finite-propagation realization on an \(a\)-separated subset of \(\mathbb R^n\) for any \(n\le4\), at any fixed \(a>0\). A uniform polynomial upper exponent \(n\) must strictly exceed \(d\). This is a necessary condition. Existence at a larger exponent is not established here. A growth estimate only at a single center is not the uniform assumption (2).

## 1. From a site to frequency words

Use the identities of [Section 1 of the spatial growth note](dimension_count.md), complexified. The selected characters generate the entire torus algebra, so the isometry \(U\) has domain all of \(L^2\) of the torus. Write \(\chi_p\) for a character in the observed lattice basis and \(K\chi_p=e^{-Q(p)}\chi_p\), with \(Q\) a positive definite quadratic form including the time factor. Let \(D(p,q)\) be its symmetric bilinear form. Neither the basis nor the flat metric needs to be orthogonal in these coordinates. Set
\[
       A_s=M_{\chi_s}K,\qquad s\in\{0,\pm e_1,\ldots,\pm e_d\}.
\]
If \(h_x=U^*(\mathbf1_x/w_x)\), the span of
\[
               A_{s_k}\cdots A_{s_1}h_x
\]
has dimension at most the number of sites reachable in exactly \(k\) steps, by (2) of the cited note. In the complex version the adjoint puts the conjugate of the chosen factor on both sides. The allowed letters already contain both signs. No pointwise modulus-one assumption is made on the transported discrete probes. The vector \(h_x\) has nonzero constant coefficient because \(U1=1\).

For a sequence of \(N\) letters let \(v_j=s_1+\cdots+s_j\), \(v_0=0\), \(v=v_N\), and \(S=\sum_{j=0}^{N-1}v_j=\sum_{i=1}^N(N-i)s_i\). Direct multiplication on each Fourier mode gives
\[
  A_{s_N}\cdots A_{s_1}\chi_p
       =\exp\!\left[-\sum_{j=0}^{N-1}Q(v_j)\right]
         e^{-NQ(p)}e^{-2D(p,S)}\chi_{p+v}.
 \tag{3}
\]
In a linear span the first scalar, independent of \(p\), can always be removed. Two elementary ways to prescribe the remaining indices will be useful.

* **Prescribed endpoint and zero sum.** In \(5k+1\) letters achieve every \(v\) with \(\|v\|_1\le k\) at \(S=0\). List its signed unit vectors \(b_i\) for \(1\le i\le\|v\|_1\). At weights \(k+i,2k+i,3k+2i\) of the sum \(\sum (N-i)s_i\), put respectively \(b_i,b_i,-b_i\). All weights are distinct, and each triple has zero weighted sum. Put zero at the other positions.
* **Zero endpoint and prescribed sum.** In \(2d t\) letters, for an integer \(t\ge1\), achieve \(v=0\) and every integral \(S\) with \(\|S\|_\infty\le t^2\). Allocate a consecutive block of \(2t\) weights to each axis. Pair the two ends, the next two ends and so on. By placing opposite signs or two zeros on each pair one obtains the signed sums of the odd numbers \(1,3,\ldots,2t-1\) with coefficients in \(\{-1,0,1\}\). These fill the interval \([-t^2,t^2]\) in integers. Inductively the three translates of \([-(t-1)^2,(t-1)^2]\) by \(0,\pm(2t-1)\) overlap or touch in the integer lattice.

The first construction gives the independent vectors \(\chi_v K^{5k+1} h_x\) up to nonzero scalars. A nonzero trigonometric polynomial cannot vanish on a set of positive volume. This follows from the one-variable polynomial root bound and Fubini by induction. Since \(K\) is injective and \(h_x\ne0\), a linear dependence is impossible. This proves (1).

## 2. Small balls would impose uniform Fourier sparsity at every site

Define the site frequency support
\[
      \mathcal S_x=\{p:\widehat h_x(p)\ne0\}
                  =\{p:(U\chi_p)(x)\ne0\}.
\]
The following finite bound is the main step. If \(\mathcal S_x\) contains \(J\) frequencies \(p_1,\ldots,p_J\) at pairwise sup-distance greater than \(4k\), where \(1\le J\le k\), then
\[
       \left|B_{(4d+5)k+1}(x)\right|\ \ge\ J V_d(k).
 \tag{4}
\]

**Interpolation proof.** Put \(z(p)_j=\exp(-2D(p,e_j))\), a positive tuple injective in \(p\). The factor \(e^{-2D(p,S)}\) in (3) is the Laurent monomial \(z(p)^S\). First use the zero-endpoint construction with \(t=2k\), then the prescribed-endpoint construction. Concatenation gives length \(N=(4d+5)k+1\). The first part ends at zero, so its weighted sum is unchanged by appending the other part. After taking linear combinations and removing the path scalars, the resulting span therefore contains
\[
       \sum_p \widehat h_x(p)e^{-NQ(p)}F(z(p))\chi_{p+v}
 \tag{5}
\]
for every \(\|v\|_1\le k\) and every Laurent polynomial with all exponents in \([-4k^2,4k^2]^d\).

On a cube \(C_i=p_i+[-2k,2k]^d\) of integer points, the Laurent monomials with exponents in \([-2k,2k]^d\) interpolate arbitrary data on the \(z(p)\). To see this, index the monomials by negatives of the cube offsets and factor out a nonzero scalar per column from \(p_i\). The remaining square matrix has entries \(\exp(2D(u,v))\) on the offsets. It is strictly positive definite: expand the exponential, writing \(D\) as a Euclidean inner product after an invertible linear change. A zero quadratic form would force a linear combination of all tensor powers of the distinct offsets to vanish. Polynomial interpolation on a finite set then makes all coefficients zero.

For each \(i\), start with the cardinal polynomial on \(C_i\) equal to 1 at \(p_i\) and zero at all other points of \(C_i\). For each \(j\ne i\), choose a polynomial vanishing on \(C_j\) but nonzero at \(p_i\), with Laurent exponents bounded by \(2k+1\) in every coordinate. Indeed the cardinal polynomials on \(C_j\) sum identically to 1, since the interpolating space contains 1. Some cardinal polynomial for \(u\in C_j\) is thus nonzero at \(p_i\). Multiply it by \(z_l-z_l(u)\) for a coordinate distinguishing \(z(p_i)\) from \(z(u)\). Multiply the initial cardinal polynomial by all these factors and renormalize to get \(F_i\). The total degree bound per coordinate is \(J(2k+1)\le4k^2\). It equals 1 at \(z(p_i)\) and vanishes at every other point of the union of the disjoint cubes.

Use (5) with these \(J\) polynomials and the \(V_d(k)\) endpoints. Testing the coefficient at \(p_j+w\), with \(\|w\|_1\le k\), evaluates the polynomial at \(z(p_j+w-v)\), inside \(C_j\). The result is zero unless \(i=j\) and \(v=w\), when the coefficient is nonzero. Thus all \(JV_d(k)\) vectors are independent, proving (4). \(\square\)

Under (2), choose an integer \(J>C[d(4d+7)]^d\) and take a fixed \(k\ge\max(J,d)\). Since \(V_d(k)\ge(k/d)^d\) by the inscribed integer cube, (4) would contradict (2). Hence each \(\mathcal S_x\) can be covered by at most \(J-1\) cubes of radius \(4k\), by taking a maximal separated subset. In particular there is a common finite bound
\[
                      |\mathcal S_x|\le T=(J-1)(8k+1)^d
                   \qquad\text{for every }x .
 \tag{6}
\]

## 3. Every frequency must be close to every site

Let \(I_p=\{x:p\in\mathcal S_x\}\). For a signed unit letter \(s\), write \(g_{-s}\) for the transported probe of frequency \(-s\). The unadjointed form of (1) in the spatial growth note gives
\[
             P\big(g_{-s}\,U\chi_{p+s}\big)
                        = e^{-Q(p)} U\chi_p .
\]
If \(x\in I_p\), some neighbor of \(x\) must therefore belong to \(I_{p+s}\). Since \(I_0\) is the entire space, every \(x\) lies within \(\|p\|_1\) steps of \(I_p\).

Fix a center \(o\) and integer \(r\ge1\). For any \(\|p\|_1\le r\), balls of radius \(\|p\|_1\) about \(I_p\cap B_{2r}(o)\) cover \(B_r(o)\). Under (2) and (6), counting these incidences gives
\[
        T|B_{2r}(o)|\ \ge\
        \frac{|B_r(o)|}{C}
             \sum_{\|p\|_1\le r}\frac1{(1+\|p\|_1)^d}.
 \tag{7}
\]
The ratio \(|B_{2r}(o)|/|B_r(o)|\) is bounded for all \(r\ge10d+2\) by (1) and (2). But the sum is unbounded: already the nonnegative integer frequencies of one-norm \(j\) have cardinality \({j+d-1\choose d-1}\), giving a constant times the harmonic sum. Choosing one sufficiently large integer \(r\) in (7) is a contradiction. This proves C6. \(\square\)

Finally, on an \(a\)-separated subset of \(\mathbb R^n\) with jumps of Euclidean length at most \(L\), a \(k\)-step ball has cardinality at most \((1+2kL/a)^n\) by disjoint balls of radius \(a/2\). This supplies (2) when \(n\le d\). All tests concern one countable structure at the given spacing and positive heat step. There is no passage from finite models to a continuum limit. The theorem does not require irreducibility of the chain, a bound on the multiplicity of any unobserved eigenvalue, or compactness of its operator.
