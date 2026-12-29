# O8. Exponential operator growth at the sharp finite minimum for a nonlocal torus

The polynomial growth in [O7](orders_growth.md) is sufficient. Even on a smooth compact continuum with a smooth strictly positive reversible kernel, the global operator test need not be necessary. This note uses a **nonlocal** Markov generator. It does not decide necessity for Laplace–Beltrami heat.

Let \(Y=\mathbb T^d\), \(d\ge1\), have probability Haar volume and angle periods \(2\pi\). Use the nonnegative flat Laplacian \(\Delta\), with \(\Delta_1=-\partial_1^2\), and choose \(0<\eta<1\). Put
\[
 L=\Delta+\eta\big(I-(I+\Delta_1)^{-1}\big),\qquad
 \lambda(p)=|p|^2+\eta\left(1-\frac1{1+p_1^2}\right),
                  \quad p\in\mathbb Z^d .                      \tag{O8.1}
\]
Use \(K_t=e^{-tL}\) and complete cutoff \(1+\eta/2\). The real band consists of the unit and both phases in every coordinate, so it embeds \(Y\) and reaches its whole \(L^2\).

**Theorem O8.** At any single \(t>0\), and also for a single comparison of all times in any prescribed compact interval in \((0,\infty)\), the minimum separated Euclidean dimension at all positive-gap orders is exactly \(d+1\). The upper model can use the entire lattice, commuting reversible positive semidefinite steps and a common jump bound. At every single \(t>0\), the smooth algebra of words in \(M_b K_t\), \(b\) in the band, has dimension through length \(m\) at least \(2^m/(m+1)^3\). Every individual Fourier character, and in fact every trigonometric polynomial, has polynomial orbit growth. The same contrast therefore holds at \(d=4\) with minimum five.

## 1. Positivity and the upper bound

The resolvent \(J=(I+\Delta_1)^{-1}\) is stochastic and self-adjoint by the integral \(\int_0^\infty e^{-s}e^{-s\Delta_1}\,ds\). The semigroup is
\[
 K_t=e^{-t\Delta} e^{-\eta t}\sum_{j\ge0}(\eta t)^j J^j/j!.
\]
It has strictly positive density bounded below on each compact positive time interval by the \(j=0\) term. The Fourier series and every spatial derivative converge uniformly there by \(\lambda(p)\ge |p|^2\). All modes beyond the stated cutoff cost at least two. In a real sine and cosine basis, assigning to each index its vector of absolute Fourier coordinates gives uniformly bounded multiplicity and sup displacement at most one in every nonzero product entry of an observed letter. This follows by expanding the product into characters.

Apply the proof of [the one-extra-dimension construction, §§2–6](../dimensions_20261227/duality_max.md). To specify its extension here, the spatial cells, conditional cubature, pair coefficients and auxiliary motions are determined by that bounded displacement and the ordinary triple integrals. Neither changes. In §§5–6 put \(b_i(t)=e^{-t\lambda(p_i)}\) for the actual dispersion (O8.1), and use the minimum density just proved and the finite sum \(\sum_i b_i(t_0)\|\phi_i\|_\infty^2\) at the left endpoint \(t_0>0\). Those are the continuum-kernel inputs to its entry-positivity approximation (7)–(8) and (17). Its strict spectral comparison uses the threshold \(e^{-t(1+\eta/2)}\), with an absolute complementary gap by the next energy. Its propagated multiplication calculation uses only the same \(b_i(t)\) on both sides of (17). Thus all steps of that construction apply, giving \(d+1\) dimensions, including the joint interval assertion.

## 2. Exponential operator growth

Complexify and take the two letters \(1,\chi_{e_1}\), where \(\chi_p(x)=e^{i p\cdot x}\). For a binary string of length \(m\), let \(q_j\) denote the first-axis shift before the \((j+1)\)-st heat, \(q_0=0\). Write \(c_k=\#\{0\le j<m:q_j=k\}\). The final shift \(q_m\) together with these counts specifies the string, since the sequence \(q_0,\dots,q_{m-1}\) is nondecreasing in increments zero or one. Some class with fixed \(q_m\) and \(\sum k c_k\) has at least \(2^m/(m+1)^3\) strings.

On input \(\chi_{n e_1}\) every such string gives the same output frequency \(n+q_m\) in that coordinate. Remove the common exponential factor in \(n^2,n\) and a nonzero scalar depending on the string. The remaining weights are
\[
          \exp\left(t\eta\sum_{k=0}^m
                        \frac{c_k}{1+(n+k)^2}\right).          \tag{O8.2}
\]
They are linearly independent as functions of integer \(n\). Indeed a relation extends first to a complex neighborhood of infinity by the identity theorem in \(1/n\), then to the plane punctured at \(-k\pm i\). At one pole \(z_0=-k+i\) group the summands according to \(c_k\). In the local coordinate \(u=t\eta/(1+(z+k)^2)\) the relation has form
\[
                           \sum_l e^{lu} a_l(1/u)=0,
\]
where each \(a_l\) is holomorphic at zero. A nonzero coefficient at the largest present \(l\) would decay at most as a fixed inverse power along positive real \(u\to\infty\), yet division by \(e^{lu}\) would bound it by an exponentially decreasing function. Thus the grouped coefficient vanishes identically. Repeat for all groups and poles to separate every count vector, which determines the string within this class. This proves the lower bound on the complexified operator span, hence on the real span since complex character words expand in the complexification of the real band-word space.

On a fixed input frequency all words through length \(m\) have output within its translate of the integer \(m\)-ball. This proves the polynomial orbit assertion for every finite Fourier support. In particular the unit is cyclic with polynomial orbit growth even though the operator algebra grows exponentially.

## 3. Independent suffixes on every nonzero input

This part works for any dispersion \(\lambda(p)=Q(p)+b(p)\) with \(Q\) positive definite quadratic and \(b\) bounded. Fix \(t>0\) and write \(\mathcal Q\) for the bilinear form of \(Q\). Use \(h=dk,\ N=5h+1\). Each \(v\in\{0,\ldots,k\}^d\) can be reached in \(N\) letters with zero sum of all prefix shifts before the successive heats. Indeed represent it by at most \(h\) positive unit summands \(b_i\). For the \(i\)-th one place \(b_i,b_i,-b_i\) at the three positions of respective weights \(h+i,2h+i,3h+2i\), the weight of the \(l\)-th position being \(N-l\). They are disjoint and their weighted sum is zero. Fill all other slots by the unit. This is the cancellation used in [the earlier interpolation proof, (20)](../dimensions_20261227/duality_max.md).

On a nonzero input with Fourier coefficients \(\widehat u(p)\), the resulting vectors have values at frequency \(p+v\) of the form
\[
                      a(p)c_v(p),\qquad
        a(p)=e^{-tNQ(p)}\widehat u(p),\qquad
            0<c_k\le |c_v(p)|\le C_k<\infty .
\]
Indeed the linear term in \(p\) from the quadratic form cancels. The contribution of the bounded error is bounded above and bounded away from zero at this fixed length.

These vectors are independent. In any nontrivial relation choose \(\xi\in\mathbb R^d\) with a unique maximizer \(v_*\) of \(\xi\cdot v\) among shifts with nonzero coefficients. For each \(T>0\), pick a frequency \(p\) attaining the positive maximum of \(e^{T\xi\cdot p}|a(p)|\), possible by the Gaussian factor. At \(p+v_*\) every other shift \(w\) sees
\[
              |a(p+v_*-w)|\le e^{-T\xi\cdot(v_*-w)}|a(p)|.
\]
Division by the nonzero \(v_*\) term and \(T\to\infty\) contradict the relation.

For (O8.1) the same argument applies after fixing one coordinate of the input frequency and the net shift in that coordinate, and testing dependence over all shifts in the other coordinates. The common Gaussian weight is restricted to the input slice, the bounded factors may depend on the chosen full shift, and the slice must be nonzero. Zero remaining axes gives just a nonzero scalar.

## 4. Uniform finite interpolation far from zero

Choose one axis \(a\). A prefix of length \(4k\) can have endpoint zero on that axis and any weighted sum \(S\in[-4k^2,4k^2]\), with no shifts elsewhere. Pair the extreme slots, then the next extremes and so on. Opposite signs or two zeros in each pair give independent signed contributions \(1,3,\dots,4k-1\). The signed sums fill the interval by induction since the next odd number is at most one plus twice the previous radius. For each \(S\) choose one such prefix, and write \(q_l(S)\) for its shifts before the successive heats.

For \(m\le 4k^2+1\), take the \(m\) choices \(S=0,\ldots,m-1\). On a set of \(m\) distinct integer input frequencies \(n\) in axis \(a\), the corresponding multiplier matrix, after nonzero row and column scalings, has entries
\[
                    x_n^S\, (1+\delta_{nS}),\quad
                    x_n=e^{-2tn}.
\]
On an ordinary axis the errors vanish. On the first axis
\[
        1+\delta_{nS}
              =\exp\left(t\eta\sum_{l=1}^{4k}
                              \frac1{1+(n+q_l(S))^2}\right).
\]
The errors tend uniformly to zero for fixed \(k,t,\eta\) as \(\min |n|\to\infty\), since \(|q_l|\le4k\). The other coordinates contribute the same positive, injective heat factor to each column.

Invertibility holds beyond a threshold \(N_0(k,t,\eta)\) independent of the positions and of \(m\) in the indicated range. Sort the \(x_n\) increasingly. The Vandermonde determinant divided by its largest permutation product has modulus
\[
                      \prod_{i<j}(1-x_i/x_j)
                            \ge (1-e^{-2t})^{m(m-1)/2}.
\]
In this normalization the determinant change is bounded by \(m!((1+\max|\delta|)^m-1)\). This proves the assertion without a uniform bound on the separations of the input frequencies from above.

## 5. The spatial lower bound

Suppose an all-order comparison at time \(t\) has uniform graph growth \(|B_\ell(x)|\le C(1+\ell)^d\). Any separated dimension at most \(d\) would give this. As in [the earlier all-order Gram argument](../dimensions_20261227/duality_max.md), the propagated words identify an isometry \(U\) on every character since the heat multipliers are strictly positive. The site evaluation row \(h_x\) representing \(f\mapsto(Uf)(x)\) has unit coefficient one. The adjoint of each propagated letter identity gives \(M_{\chi_b} K_t h_x\) in the span of the neighboring evaluation rows, for \(b=0,\pm e_1,\dots,\pm e_d\), by using the conjugate letter as needed. It follows that the span of all smooth word images of \(h_x\) through length \(\ell\) has dimension at most \(|B_\ell(x)|\). Section 3 already gives a uniform lower bound \(c(1+\ell)^d\) at all sufficiently large radii by monotonicity.

Fix \(J\le k\). Suppose the Fourier support of \(h_x\) projects on some axis onto points including \(n_1,\ldots,n_J\) with \(|n_i|>N_0(k,t,\eta)+k\), separated by more than \(2k\) from one another. On that axis use §4 to interpolate the cardinal functions of the \(n_i\) on
\[
                   \bigcup_{i=1}^J (n_i+[-k,k])\cap\mathbb Z .
\]
The count is \(J(2k+1)\le4k^2+1\). Apply the resulting \(J\) linear combinations of return prefixes to \(h_x\), followed by all the suffixes of §3.

At final axis frequency \(n_i+w,\ 0\le w\le k\), the input to any contributing suffix must have been at \(n_i+w-v_a\). Interpolation makes this zero except for the \(i\)-th combination and \(v_a=w\). The remaining input on the other coordinates is nonzero by the definition of \(n_i\) and injectivity of their common prefix heat. The suffixes are independent on it by §3, with only nonzero factors contributed by the fixed axis. Hence
\[
                         |B_{4k+N}(x)|\ge J(k+1)^d.
\]
First choose \(J>C(5d+6)^d\), then fix \(k\ge J\). This contradicts the uniform bound. Thus every coordinate projection of every row support has bounded size, by covering the exterior with at most \(J-1\) intervals of radius \(2k\) and adding the bounded central interval. The full Fourier support size is uniformly bounded by some constant \(T\).

Finally write \(I_p=\{x:(U\chi_p)(x)\ne0\}\). The propagated identity
\[
                   P(M_{g_{-b}} U\chi_{p+b})
                              =e^{-t\lambda(p)}U\chi_p
\]
puts a neighbor in \(I_{p+b}\) at every point of \(I_p\). Since \(I_0\) is all sites, each \(I_p\) is \(\|p\|_1\)-dense. For \(\|p\|_1\le R\), cover \(B_R(o)\) from \(I_p\cap B_{2R}(o)\) and sum over \(p\). The uniform support bound gives
\[
             T|B_{2R}(o)|\ge \frac{|B_R(o)|}{C}
                      \sum_{\|p\|_1\le R}(1+\|p\|_1)^{-d}.
\]
The sum diverges while the ball ratio is bounded. This proves the sharp lower bound and O8. \(\square\)

The example separates polynomial operator growth from finite placement and from polynomial growth at every vector of a dense algebraic core. Its kernel is a Brownian semigroup with an additional jump term. None of the calculations assert that the same dispersion is a local Riemannian Laplacian.


## 6. Stability of the sharp dimension under asymptotically constant changes of dispersion

**Theorem O8a.** Let \(Q\) be any positive definite quadratic form on \(\mathbb R^d\) and let the real translation-invariant symmetric Markov generator on \(\mathbb T^d\) have dispersion
\[
                  \lambda(p)=Q(p)+c+o(1)
                  \qquad (|p|\longrightarrow\infty).
\]
Assume simple stationary eigenvalue, strictly positive continuous kernels at positive times, and a complete finite cutoff containing both phases of every coordinate character. At each positive time, or for a common comparison on any compact positive interval, the all-order minimum is exactly \(d+1\).

The upper proof of §1 applies since Gaussian Fourier summability yields joint continuity on each such interval. The lower proof of §5 uses §3 without change, but one must interpolate on full frequency cubes, since the perturbation need not separate by coordinates. The following argument supplies this step. In particular O8 also has an isotropic version with \((I+\Delta)^{-1}\) in place of \((I+\Delta_1)^{-1}\), with the same proof of its exponential operator bound on the first axis.

Write \(Q(p)=p^{\mathsf T}A p\) with \(A=A^{\mathsf T}>0\). Choose an arbitrary positive integer \(J\) and then \(k\) large relative to \(J,d\). Use a return prefix of length \(4dk\), one length-\(4k\) block per axis as in §4. Its endpoint is zero and the weighted sum \(S\) can be any integer vector in \([-4k^2,4k^2]^d\). Each zero-endpoint block retains its weighted sum when moved along the word. On a fixed finite list of such prefixes the multiplier matrix at \(p\), up to nonzero row and column scalings, is
\[
              e^{-2t p^{\mathsf T}A S}(1+\delta_{pS}),
                      \qquad \sup_S|\delta_{pS}|\to0
                                  \quad (|p|\to\infty).
\]
The convergence holds uniformly for these finitely many paths because their prefix shifts are bounded.

Suppose a Fourier support contains \(J\) points \(p_1,\ldots,p_J\) with norms larger than \(H\), and all pair differences satisfy
\[
            (A(p_j-p_i))_a=\|A(p_j-p_i)\|_\infty\ge G
                                         \quad(j>i)              \tag{O8.3}
\]
for one axis \(a\). The thresholds \(G,H\) will be chosen after \(J,k\). Use row blocks \(p_i+u\), \(u\in[-k,k]^d\cap\mathbb Z^d\), and column blocks \(S=-b k j e_a-v\) for the same set of \(v\), with \(b=10(d+1)\). These are permitted shifts once \(k\ge bJ+1\). Take \(G\) sufficiently large for disjoint row blocks.

First ignore the errors. Each matched block, up to positive row and column scalings, is
\[
                              (e^{2t u^{\mathsf T}A v})_{u,v}.
\]
This matrix is strictly positive definite by the exponential series, since the tensor powers of \(A^{1/2}u\) separate point masses by polynomial interpolation. Write \(\rho>0\) for its determinant divided by its largest permutation product. Row and column scalings do not change this ratio.

If a permutation fails to match row blocks to like-numbered column blocks, it has an inversion involving two different row blocks and two different column blocks. Indeed otherwise the first row block must use exactly the first column block by equal sizes, and then induction applies. Correcting any such inversion multiplies its product by
\[
  \exp\!\left(2t
       (A(p_j+u'-p_i-u))\cdot (bk(h-l)e_a+v'-v)\right)
             \ \ge\ \exp(c_1 t k G)
\]
for \(j>i,\ h>l\), once \(G\ge C_{A,d}k\). To see the bound write \(D=\|A(p_j-p_i)\|_\infty\). The perturbed \(a\)-component is \(\ge D-C_A k\), and the remaining dot-product error from \(v'-v\) is at most \(2dk(D+C_Ak)\). The choice of \(b\) and \(D\ge G\) suffice.

The largest product is thus achieved by matching blocks. Normalize by it. The contribution of all matching permutations is \(\rho^J\). Cross-block terms have absolute sum at most \(M!\exp(-c_1tkG)\), \(M=J(2k+1)^d\), since even one swap increases their product by the indicated factor. Choose \(G\) so that this is less than \(\rho^J/4\). Next choose \(H\) sufficiently large that the perturbation in this normalized determinant is also less than \(\rho^J/4\), using \(M!((1+\max|\delta|)^M-1)\) as before. This proves uniform invertibility for every such configuration.

Interpolate the cardinal functions of the \(p_i\)'s on the union of these cubes. With the shifts of §3, evaluation at \(p_j+w\) gives a diagonal matrix on the pairs \((i,v)\), since \(p_j+w-v\) lies in the \(j\)-th cube and cardinality requires \(i=j,\ v=w\). The diagonal is nonzero. Hence \(|B_{4dk+5dk+1}(x)|\ge J(k+1)^d\). Taking \(J>C(9d+2)^d\) excludes (O8.3) under the hypothesized uniform degree-\(d\) growth.

If row support sizes were unbounded, remove the central ball of radius \(H\) and greedily select arbitrarily many points separated in the norm \(\|A p\|_\infty\) by at least \(G\). A ball of this fixed radius contains a uniformly bounded number of integer points. Color each pair by an axis where the absolute maximum occurs, breaking ties by the smallest index. The finite Ramsey theorem gives \(J\) points with one color. Equivalently, repeatedly select one point and keep a largest subset of remaining points of a common color relative to it. After \(d(J-1)+1\) selections from a sufficiently large finite starting set, some \(J\) selected points have the same chosen color. Sorting by that coordinate of \(Ap\) gives precisely (O8.3). This contradiction gives uniformly finite row support, and the incidence proof of §5 finishes O8a. \(\square\)

### A weaker hypothesis on the dispersion

The same conclusion holds under the asymptotic second-difference condition
\[
 \lambda(p)=Q(p)+b(p),\qquad
          \Delta_i\Delta_j b(p)\longrightarrow0
                                 \quad (|p|\to\infty)
\]
for all forward unit lattice differences. The other assumptions of O8a remain in force. This includes unbounded lower-order terms such as \(|p|^\alpha\) for \(0<\alpha<2\).

Indeed write \(d(p)=(\Delta_i b(p))_i\). For every \(\epsilon>0\),
\[
   \|d(p)-d(q)\|_\infty\le\epsilon\|p-q\|_1+C_\epsilon .
\]
Sum the differences along a coordinate-monotone path. Outside a fixed finite region they are small, and each exceptional edge is visited at most once. Thus \(d(p)=o(|p|)\), and summation again gives \(b(p)=o(|p|^2)\). In particular the Gaussian estimates continue to hold. For every fixed finite set of offsets,
\[
            b(p+u)=b(p)+d(p)\cdot u+o(1)
\]
uniformly as \(|p|\to\infty\). For the suffixes the linear correction cancels by the zero weighted shift. Use \(a(p)=e^{-Nt\lambda(p)}\widehat u(p)\) in §3. The residual factors remain bounded above and away from zero, since all offsets in the fixed test form a finite set.

For the prefix interpolation replace \(Ap\) by \(z(p)=Ap+d(p)/2\). The modified scaled matrix is \(e^{-2tz(p)\cdot S}(1+o(1))\) uniformly on the fixed test words. Inside each row block \(z(p_i+u)=z(p_i)+Au+o(1)\). Absorb this last error into the same entrywise perturbation before comparing determinants. The exact comparison matrix therefore uses center \(z(p_i)\) and offset \(Au\), and its within-block positive determinant and inversion estimates are unchanged. Choose the separated points using the \(z\)-coordinates and sort by a common largest difference coordinate there. The preceding difference bound for \(d\) and invertibility of \(A\) imply \(\|z(p)-z(q)\|_\infty\ge c\|p-q\|_\infty-C\) for suitable constants. Thus the bounded packing and Ramsey selection still hold, and the lower bound follows.
