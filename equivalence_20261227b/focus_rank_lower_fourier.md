# Sharp exponent for filtered three-factor columns at two times

The residual version below uses a logarithmic allowance. [TX](focus_rank_lower_exact.md) removes this allowance for a single source and works for every prescribed rank-two list.

**Theorem TR.** Take the two positive increments \(1,\sqrt 2\). Let \(L\) be the nonnegative Laplacian of a closed connected smooth four-manifold with probability volume, \(K_t=e^{-tL}\) and \(f\) a real normalized positive-energy eigenfunction. Use nonempty mixed sums \(u,s\) of the increments. Define
\[
                   v_{u,s}=K_u M_f K_s f^2 .
\]
Here \(M_f\) denotes multiplication. Uniformly over all these columns, some space of dimension \(O(D^{3/2})\) approximates them to norm \(O(e^{-D})\) for each \(D\ge 2\). The same bound holds for any fixed rank-two list and a fixed finite family of probes.

On a residual set of metrics in the nonempty full smooth open set \(\mathcal U\) of [MA](lead_mixed.md), on the four-torus, the following lower estimate holds for the normalized first \(f\). Along an unbounded sequence of integers \(K\), set
\[
            R=K^4,\qquad S=K^4(\log K)^2 .
\]
There are \(O(K^6)\) columns with \(s\asymp K^2,\ u\asymp K\), and a linear map \(T\) from \(\mathbb R^\ell\) to their coefficient space with
\[
       \ell\ge cK^6,\quad \|T\|\le e^{C S},\qquad
       V=\mathscr V T\text{ an isometry into the mean-zero space},
       \qquad \mathscr V=(v_{u,s})_{u,s}.                         \tag{TR1}
\]
One may require at the same scales the output test (MA3) of [MA, Section 2](lead_mixed.md), simplicity of the spectrum and cyclicity of \(f^2\). Thus the exponent \(3/2\) in the uniform approximation assertion cannot be reduced. The lower result needs only the specified two increments. The [spatial consequence](focus_rank_lower.md) concerns the projection forced by five observations.

## 1. The upper estimate

By [ER](mixed_endpoint_rank.md) the inner columns \(K_s f^2\) admit a common approximation with dimension \(O(D)\) and error \(O(e^{-D})\), by retaining the sums up to \(\sqrt D\) and cutting at energy \(\sqrt D\) for the rest. The number of mixed sums up to \(A\ge1\) is \(O(A^2)\) by rank two and positivity. Apply \(K_u M_f\) to this space for all \(u\le D^{1/4}\). For larger \(u\) retain all eigenfunctions of energy at most \(D^{3/4}\) and discard the rest. The former dimensions add to \(O(D^{3/2})\), the latter cost \(O(D^{3/2})\) by Weyl, and both errors are \(O(e^{-D})\). This estimate works for each fixed finite collection of bounded multipliers and inner input functions in \(L^2\).

Conversely, if a space approximates the raw columns of (TR1) to error \(e^{-D}\) with \(D=A S\) for sufficiently large fixed \(A\), the operator error after combination by \(T\) is at most \(O(K^3)e^{-D+C S}\). This is less than one. The dimension must be at least \(\ell\).

## 2. Parameters and a separated exponential inverse

For the reference flat cometric use \(\operatorname{diag}(G,1)\) on \((x,y)\in\mathbb T^3\times\mathbb T\) of period \(2\pi\), with the algebraic \(G>10I\) of [GEA, Section 1](five_genuine_angular.md). Only rational linear independence of 1 and the independent entries of \(G\) is needed. Work in the sector even under \(x\mapsto -x\) and \(y\mapsto -y\) separately, with basis elements
\[
       u_{k,n}=2\cos(k\cdot x)\cos(ny),\quad
       E_{k,n}=\Lambda(k)+n^2,\quad \Lambda(k)=k^{\mathsf T}Gk
\]
for nonzero \(k\) up to simultaneous sign and \(n>0\). The first positive mode there is \(f_0=\sqrt2\cos y\). Distinct labels have distinct energies. At polynomial frequencies the spacings are at least \(K^{-C}\), by clearing a fixed denominator and bounding the other conjugates in the field norm of the energy difference.

For \(A=K^2\) or \(K\) take sums \(a+b\sqrt2\), \(a,b\) integers in \([A,C_0 A]\). The number is at least any prescribed fixed multiple of \(A^2\) by choosing \(C_0\), and the gaps are at least \(c/A\) by the quadratic norm. For \(m\le C K^4\) times and \(m\) energies of gaps at least \(K^{-C}\), all positive times bounded by \(T_*\), all energies in \([0,E_*]\), we will use
\[
             \|(e^{-t_i\lambda_j})^{-1}\|
                    \le \exp(C' m\log K+2T_*E_*) .                \tag{TR2}
\]
Indeed the normalized determinant recursion (I1) of [JI](five_joint_filters.md) bounds the ratio of any deleted normalized determinant to the full one by \(e^{2T_*E_*}\), since the interlacing list differs from the deleted list by at most \(E_*\) in \(\ell^1\). The remaining factors in each cofactor ratio are \((m-1)!\) divided by the two products of \(m-1\) gaps. This proves (TR2), absorbing the passage to operator norm.

## 3. Separated high shifts

Put \(B=\operatorname{diag}(0,1,-\beta)\) with \(\beta=(G^{-1})_{22}/(G^{-1})_{33}\), so \(\operatorname{tr}(G^{-1}B)=0\). Fix a sufficiently small \(c_0>0\). Let \(\mathcal P\) consist of labels \(p=(k,n)\) with
\[
        K\le k_1,k_2,n\le 2K,\qquad
               1\le k_3\le c_0K,\qquad n\in 8\mathbb Z .
\]
Use all shifts \((q_j,h_j)\) with all four entries in \(10K\mathbb Z\) and
\[
 K^{3/2}\le q_{j,1},q_{j,2},h_j\le2K^{3/2},\qquad
           1\le q_{j,3}\le c_0K^{3/2}.
\]
Then \(|\mathcal P|\asymp K^4\), the number \(J\) of shifts is \(\asymp K^2\), and
\[
               d_{pj}=(k+q_j)^{\mathsf T}B k\ge c K^{5/2}.
\]
Use as fixed output tests the \(m=J|\mathcal P|\) orthonormal flat functions
\[
                     w_{pj}=u_{k+q_j,n+h_j+1}.
\]
The boxes around distinct shift tuples are disjoint. Distinct shifts may share their horizontal or angular part.

Use the cometric
\[
 \operatorname{diag}\left(e^{\delta D_0 BG^{-1}/2}
               G e^{\delta D_0 G^{-1}B/2},\ 1+\alpha H\right),
 \quad H=\sum_{p\in\mathcal P} u_p,\qquad
 D_0=\sum_{j=1}^J4\cos(q_j\cdot x)\cos(h_j y).                   \tag{TR3}
\]
At \(\alpha=0\) the measure is flat because the horizontal determinant is fixed. Every pure angular eigenfunction is unchanged. Write \(L_\delta\) for this Laplacian and \(L\) for the two-parameter operator. At zero the \(\delta\)-variation of \(L_\delta\) is \(-\operatorname{div}_x(D_0 B\nabla_x)\), whose matrix entry from \(u_{k,n}\) to \(u_{k+q_j,n+h_j}\) is \(d_{pj}\). This follows from the four Fourier coefficients of each cosine product in \(D_0\), each equal to 1.

Choose one set of times \(s\asymp K^2\) as above, with size equal to the number of distinct energies in
\[
               \{0,4\}\cup
        \{E_{k,n},E_{k,n-2},E_{k,n+2}:(k,n)\in\mathcal P\}.
\]
For each \(p\) choose \(F_p(\lambda)=\sum_s b_{ps}e^{-s\lambda}\) equal to 1 at \(E_p\) and 0 elsewhere in this finite list. By (TR2) the coefficient matrix has norm at most \(e^{C K^4\log K}\). Fix also \(J\) distinct times \(u_a\asymp K\) as above. Put
\[
 \begin{split}
   E_{p,+}&=E_{k,n+1},\qquad
   D_{p,a}(\lambda)=(e^{-\lambda}-e^{-E_{p,+}})e^{-u_a\lambda},\\
   Z_{p,a}&= D_{p,a}(L)M_f F_p(L)f^2 .
 \end{split}                                                     \tag{TR4}
\]
Each column uses only actual times, including \(u_a+1\). The matrix of coefficients expressing all \(Z\)'s in raw columns has norm \(\le e^{C K^4\log K}\). Test against \(w_{p'j}\) by the fixed flat measure, forming a square matrix \(\mathcal A\).

## 4. The mixed coefficient

Every column vanishes identically at \(\alpha=0\), since \(f_0^2=1+\cos 2y\) and \(F_p(0)=F_p(4)=0\). By (X3)–(X5) of [GEA](five_genuine_angular.md) its first \(\alpha\)-derivative there is
\[
 \begin{split}
       D_{p,a}(L_\delta)M_{f_0}F_p(L_\delta) W_\delta,\qquad
       W_\delta&=-2 f_0(L_\delta-1)^{-1}\mathcal R f_0
                  +(L_\delta-4)^{-1}\mathcal R\cos 2y,\\
       \mathcal R u&=-H u''-\tfrac12 H_y u'
                              \quad\text{on pure angular functions}.
 \end{split}                                                     \tag{TR5}
\]
The inverses act on functions with zero horizontal average. In fact the variation of \(f\) is the first resolvent factor with the minus sign, without \(2 f_0\). Normalization and eigenvalue derivatives vanish by horizontal averaging. The second factor comes from differentiating the filter on \(\cos 2y\) and using its zero at 4.

At zero, \(W_0\) is supported on the indicated input labels and the angular displacements \(\pm2\). Hence \(F_p(L_0)W_0=a_p u_p\), with
\[
       a_p=-\frac{1-n/2}{E_p-2n}
               -\frac{1+n/2}{E_p+2n}
           =-\frac{2\Lambda(k)}{E_p^2-4n^2},\qquad |a_p|\ge c K^{-2}.
\]
The tests have zero projection on (TR5) at \(\delta=0\).

For the mixed derivative, define
\[
          B_{pj}=E_{k+q_j,n+h_j},\qquad
          C_{pj}=E_{k+q_j,n+h_j+1}.
\]
For any finite heat filter \(F\), the derivative from a mode of energy \(E\) to a different energy \(E'\) is the corresponding variation of \(L\) multiplied by \((F(E')-F(E))/(E'-E)\), by the heat integral. Differentiating (TR5) in \(\delta\) now gives the matrix
\[
 \partial_\delta\partial_\alpha
         \mathcal A_{(p',j),(p,a)}(0,0)
   ={\bf1}_{p'=p}\,
       \frac{a_p d_{pj}}{\sqrt 2}
       (e^{-C_{pj}}-e^{-E_{p,+}}) e^{-u_a C_{pj}}
       \left(\frac{1}{C_{pj}-E_{p,+}}
                     -\frac{1}{B_{pj}-E_p}\right)
          +O(e^{-cK^5}).                                         \tag{TR6}
\]

Here are the separate contributions. Differentiating the outer filter shifts the mode after \(M_{f_0}\). Only the angular increase by 1 contributes, since \(n-1=n'+1\) would contradict the angular residues modulo 8. The output is reached at the specified shift with plus signs, since a negative displacement of any selected low frequency from its shift center misses the output box and changing the shift changes at least one component by \(10K\) or more. Thus the input label must be \(p'\). The value \(D_{p,a}(E_{p,+})=0\) eliminates the low term in this divided difference. Multiplication by \(f_0\) gives the factor \(1/\sqrt2\).

Differentiating the inner filter shifts before multiplication. Its low term is zero except at the single selected \(p\), by interpolation on the full input support of \(W_0\). This gives the second fraction with its minus sign. Its high term, including any contribution from the displaced inputs \(n\pm2\), is negligible. Every pre-multiplication mode that could reach the test must have energy \(\asymp K^3\), and
\[
        |F_p(E')|\le \exp(C K^4\log K-c K^5)
\]
at such energies. The term with \(\partial_\delta W_\delta\) has the same bound up to a polynomial factor. Indeed differentiating either resolvent inserts one differential variation with polynomially bounded coefficients on a finite Fourier sum of polynomial frequencies, and the resolvents on zero horizontal average are uniformly bounded. This proves (TR6) with a uniform error.

The difference of fractions has numerator \(-2h_j\) over the product denominator, hence absolute value \(\gtrsim K^{-9/2}\). The other row factors outside \(e^{-u_a C_{pj}}\) cost at most \(e^{C K^2}\) in inverse norm. For each \(p\) the \(J\) output energies \(C_{pj}\) are distinct with polynomial gaps. Formula (TR2) with \(J=O(K^2)\) and \(T_*E_*=O(K^4)\) gives least singular value \(\ge e^{-C K^4}\) for each block. The entire error matrix has norm \(O(m e^{-c K^5})\), which is negligible. Consequently
\[
       \big|[\alpha^m\delta^m]\det\mathcal A\big|
          =|\det(\partial_\delta\partial_\alpha\mathcal A(0,0))|
          \ge e^{-C m K^4}.                                      \tag{TR7}
\]
The equality follows since every entry contains an \(\alpha\) factor and the coefficient of \(\alpha\) in every entry contains a \(\delta\) factor.

## 5. A single metric with (TR1) and output tests

We give the transfer details since the output matrix is rectangular before testing and the flat first eigenvalue is double on the full torus. Regard \(\mathcal A\) as a function of any nearby real or complex cometric with the given normalized branch of the first eigenfunction. All test functions and numerical filters are fixed at this \(K\). On the fixed local coefficient neighborhoods along the paths of [GE, Sections 3, 5 and 6](five_genuine_entropy.md) one has
\[
                   |\det\mathcal A|^2\le e^{C m K^4\log K}.
\]
Indeed the heat operators are uniformly bounded for the positive times used here by the sectorial estimates there, the probe is bounded, flat testing is bounded and the coefficient norm was estimated in Section 3. Even a heat bound \(C e^{Ct}\) suffices. The square of the determinant is single-valued holomorphic across changes of sign of the normalized branch.

Fix any nonempty smooth neighborhood in \(\mathcal U\). For every sufficiently large \(K\) some metric in this neighborhood satisfies
\[
                  |\det\mathcal A|^2>
                              \exp(-m K^4(\log K)^{3/2}).         \tag{TR8}
\]
Otherwise use a subsequence on which the opposite bound holds throughout that neighborhood. Join its center to the fixed cosine-split cometric of GE by a path with simple first eigenvalue, and continue from there to the flat cometric in the separately even sector. Add the displacement (TR3) from flat along the first path and in the split parameter, exactly as in GE Section 6. That displacement is uniformly small in every needed fixed \(C^j\) norm on \(|\alpha|,|\delta|\le K^{-C_1}\) by choosing \(C_1\) sufficiently large for the neighborhood. The real paths start on a uniformly positive subinterval in the prescribed neighborhood. The even sector agrees with the simple full branch near the split endpoint.

Apply the interval propagation estimate there along the first path, then along the splitting parameter, then in the two rescaled amplitude variables. The upper bound for the holomorphic square costs \(O(m K^4\log K)\) in the logarithm, smaller than the exponent in (TR8). The propagation exponents are positive fixed constants. On a complex bidisk of radii \(c K^{-C_1}\) the square is therefore bounded by \(\exp(-c' m K^4(\log K)^{3/2})\). Cauchy estimation for the coefficient \([\alpha^{2m}\delta^{2m}]\) costs \(O(m\log K)\) in the logarithm. This contradicts (TR7), proving (TR8).

Choose such approximants along a sequence converging smoothly to an arbitrary prescribed background in \(\mathcal U\), using successively smaller neighborhoods. Use [MA, Section 3](lead_mixed.md) with \(R=K^4\) at each of these approximants. Its packet estimate needs smooth convergence of the backgrounds, the Morse condition and the fixed local geometry. It holds for every real perturbation parameter in \([1,2]\). On the fixed complex parameter disk of that construction our determinant has the same upper estimate as above. If its squared modulus were everywhere at most \(e^{-m S}\) on \([1,2]\), propagation back to zero would contradict (TR8). Thus the simultaneous strict inequalities \(|\det\mathcal A|^2>e^{-m S}\) and (MA3) hold in every neighborhood at arbitrarily large \(K\). For each fixed \(K\) these conditions are open, using off-spectrum cuts for the windows. Intersect the open dense unions above every lower bound for \(K\), then intersect with the residual simple and cyclic set of [EC](../dimensions_20261227/generic_cyclicity.md).

At any successful metric the singular values of \(\mathcal A\) are at most \(e^{C K^4\log K}\). Its determinant lower bound implies at least \(m/2\) of them exceed \(e^{-2S}\) for large \(K\). The flat testing map has bounded norm from the current \(L^2\), by orthonormality in flat volume and equivalence of volumes. Restrict to the corresponding input space and then impose the one mean-zero condition on the outputs. Orthonormalize the smooth columns by the inverse square root of their Gram matrix there, at cost \(O(e^{2S})\). Composing with the raw coefficient map of (TR4) proves (TR1). Since all outer times are \(\gtrsim K\), at the cut \(B_R\in(R^2,2R^2)\) of (MA3) we also have
\[
                  \|{\bf1}_{[B_R,\infty)}(L)V\|
                            \le e^{C S-cK^9}.                    \tag{TR9}
\]
This finishes TR. All scales in the construction index tests on one smooth metric and one pair of fixed times. \(\square\)
