# Near-minimal commuting dilations force a spectral convex body

For a convex spectral cutoff the answer depends on the shape, even for arbitrarily weak strictly positive coordinate sensors. For **generating quadratures**, a simultaneous positive commuting dilation with one row per frequency to leading order exists exactly when the limiting convex body tiles by translations. In dimensions at least two, balls and ellipsoids have a strict proportional loss. This holds for arbitrary lifted probability tuples, including those whose induced character values have modulus greater than one. It also rules out exponentially accurate compression on an inner band of asymptotically full size. A vanishing operator-norm error without a rate, or deleting arbitrary sparse internal interfaces, has a different answer.

Sections 1–5 prove the exact obstruction and the construction on tiles. Sections 6–7 give the sharp threshold in operator accuracy and quantitative bounds on the excess rows. Section 8 transfers the obstruction to reversible stationary records and proves strict convexity of the PC action body. Section 9 treats alternative algebraic hypotheses and low-rank exceptions. Section 10 gives matching orders on nontiling zonotopes.

## 1. Setting and result

Use normalized Haar measure on \(\mathbb T^d=\mathbb R^d/\mathbb Z^d\), \(e_v(x)=\exp(2\pi i v\cdot x)\). Let \(K\subset\mathbb R^d\) be a compact convex body with the origin in its interior. Take finite frequency sets \(D_R\) such that for \(a_R=o(R)\), \(a_R\ge0\),
\[
       (R-a_R)K\cap\mathbb Z^d\ \subseteq\ D_R\
             \subseteq\ (R+a_R)K\cap\mathbb Z^d .                \tag{DL1}
\]
Write \(N_R=|D_R|\sim |K|R^d\). Central symmetry is convenient for real-valued realizations, but unnecessary for the complex lower bound. Let \(\ell_1,\ldots,\ell_b\) be a fixed finite tuple of strictly positive real trigonometric polynomials summing to one. On the subspace \(E_D=\operatorname{span}_{v\in D} e_v\), consider
\[
                       A_i=P_D M_{\ell_i}|_{E_D}.
\]
A commuting probability dilation consists of an isometry \(V:E_D\to\mathbb C^m\) and diagonal matrices \(L_i\ge0\), \(\sum_i L_i=I\), with \(V^*L_i V=A_i\). This includes arbitrary simultaneous commuting positive lifts by diagonalization. No value of a lifted letter is prescribed in terms of a continuum point.

**Theorem DL.** Suppose the complex linear span of the likelihoods contains the characters of a finite generating set of the lattice. It need not contain a lattice basis as a subset. Then the following conditions are equivalent.

1. Along some sequence \(R\to\infty\), commuting probability dilations exist with \(m=N_R+o(N_R)\).
2. Along some such sequence they exist with that row count and with operator-norm errors at most \(e^{-cR}\) for any one fixed \(c>0\).
3. \(K\) has an orthonormal basis of exponentials in normalized volume.
4. \(K\) tiles by translations, equivalently by a lattice of translations.

Under condition 4, exact dilations exist at all large \(R\), for **any** fixed trigonometric probability tuple, with
\[
                    m=N_R+O_K\big((1+a_R)R^{d-1}\big),         \tag{DL2}
\]
where the constant also depends on the fixed frequencies. They use ordinary equal-weight point evaluations. On symmetric \(D_R\) they are real in the real trigonometric basis and give a reversible positive semidefinite site transition for every ordinary torus heat tick above a fixed positive lower bound, once \(R\) is sufficiently large.

The equivalence between 3 and 4 is the [convex-body spectral and tiling theorem of Lev and Matolcsi, including the Venkov–McMullen lattice consequence](https://math.bme.hu/~matolcsi/55_ACTA_megjelent#page=2). The new implication needed here is from 2 to 3. In particular, for any nontiling \(K\) and every fixed \(c>0\) there are \(\eta>0\) and \(R_0\) such that the errors in 2 require
\[
                           m\ge(1+\eta)N_R
                              \quad(R\ge R_0).                 \tag{DL3}
\]
Otherwise a sequence violating 3 would satisfy 2. The same statement holds if arbitrary changes outside an inner band are allowed, provided (DL1) and the near-full row comparison hold for the inner band itself. The constants in this argument are qualitative.

A binary or other tuple not containing these quadratures is not covered by the necessary direction. In fact the lower implication needs only the linear span condition on the continuum and a bounded isometric compression of the induced diagonal character matrices. It does not require the continuum likelihoods to be strictly positive. A strictly positive counterexample to a universal near-minimal dilation assertion uses \(2d+1\) letters. List the first coordinate sines and cosines as \(g_1,\ldots,g_{2d}\). Use
\[
          \ell_j=(1+\delta g_j)/(2d+1)\quad(1\le j\le2d),
      \qquad \ell_{2d+1}=(1-\delta\textstyle\sum_j g_j)/(2d+1)
\]
with \(0<\delta<1/(2d)\). The obstruction applies even as this fixed contrast is chosen arbitrarily small.

## 2. Unit modulus is forced on all but a negligible number of rows

First take the standard lattice basis \(u_1,\ldots,u_d\) as available characters. The extension to any finite generating set follows in §3. Write \(S_j=P_D M_{e_{u_j}}|_{E_D}\). It shifts each Fourier basis vector by \(u_j\) when the new index lies in \(D\), and gives zero otherwise. The adjoint is the corresponding negative shift. Take the same complex linear combinations of the lifted probability matrices \(L_i\) as give the \(e_{u_j}\) from the continuum likelihoods. Call the resulting arbitrary diagonal matrices \(T_j\). The probability bound and fixed alphabet give a common \(C\ge1\) with \(\|T_j\|\le C\), not necessarily one. For an approximate dilation assume
\[
          \|V^*T_j V-S_j\|\le\varepsilon,\qquad
                   \varepsilon\le C e^{-cR}.                   \tag{DL4}
\]
This also holds for the adjoints. In the exact result one may even drop the uniform upper norm bound on these diagonal lifts.

Put \(P=VV^*\), \(r=m-N_R\), and \(b_j=\operatorname{rank}(I-S_j^*S_j)\). By (DL1), \(b_j=o(N_R)\), and for exact lattice dilates \(b_j=O_K(R^{d-1})\). With \(B_j=V^*T_j V\),
\[
   V^*(T_j^*T_j-I)V=(S_j^*S_j-I)+
            V^*T_j^*(I-P)T_jV+(B_j^*B_j-S_j^*S_j).
\]

The first two terms have total rank at most \(b_j+r\) and the last has norm at most \(3\varepsilon\) for \(\varepsilon\le1\). For any ambient matrix \(X\), \(X-PXP\) has rank at most \(2r\). Thus the diagonal matrix \(T_j^*T_j-I\) is within \(3\varepsilon\) in operator norm of a matrix of rank at most \(b_j+3r\). At most \(b_j+3r\) of its entries exceed \(3\varepsilon\) in absolute value, since otherwise the coordinate subspace on these entries would contain a nonzero vector killed by the low-rank matrix.

Declare the union of these exceptional rows over \(j\) bad, with cardinality \(b_*\le\sum_j b_j+3dr=o(N_R)\). Let \(P_-\) denote projection to them. For every other row \(y\) the entries of \(T_j\) differ by at most \(3\varepsilon\) from the phases \(e_{u_j}(\theta_y)\) of one point \(\theta_y\in\mathbb T^d\), for large \(R\). In the exact case the phases agree exactly. This obtains point characters on the good rows without assuming the lifted letters take any special values.

### 2.1. Exact shift propagation

Let \(h\) be any polynomial supported in \(D\) in frequency, all of whose frequencies stay in \(D\) after one signed unit shift \(S\). Write \(T\) for the corresponding \(T_j\) or \(T_j^*\). In the exact case if \(P_- V h=0\), then
\[
          \|T Vh\|=\|h\|=\|Sh\|=\|P T Vh\|,\qquad
                         V Sh=T Vh .                            \tag{DL5}
\]
The translated vector is again zero on bad rows. Thus (DL5) iterates along every lattice path keeping the frequency support in \(D\). Only the small starting subspace must kill the bad rows.

### 2.2. Approximate propagation and restarts

Let \(\widetilde T\) be diagonal with the corresponding phases on good rows and zero on bad rows. For a unit vector \(h\) admitting the indicated shift, put \(\beta(h)=\|P_- Vh\|\). From (DL4),
\[
 \begin{aligned}
    \|(I-P)TVh\|^2
       &=\|TVh\|^2-\|V^*TVh\|^2\\
       &\le 1+3\varepsilon+C^2\beta(h)^2-(1-\varepsilon)^2 .
 \end{aligned}
\]
Also \(\|VSh-PTVh\|\le\varepsilon\) and
\(\|(T-\widetilde T)Vh\|\le3\varepsilon+C\beta(h)\). With a fixed \(C_0>2\) this gives
\[
       \|VSh-\widetilde T Vh\|\le C_0(\sqrt\varepsilon+\beta(h)),
       \qquad
       \beta(Sh)\le C_0(\sqrt\varepsilon+\beta(h)).              \tag{DL6}
\]
If a translated vector vanishes on the bad rows at the start of a segment of length \(l\), telescoping along that segment and using the phase contractions gives error at most \(C_1^{l+1}\sqrt\varepsilon\) for a fixed \(C_1>1\). An exponential in the segment length is acceptable. We will restart at a sparse set of translates so that no large lower bound on the exponent \(c\) is needed.

Hereafter it suffices to assume the following, more general than (DL4). Take any positive error bound \(\varepsilon=\varepsilon_R\downarrow0\) for the compressed shifts, and set
\[
        L_R=\min\!\left(R,\left\lfloor
               \frac{\log(1/\varepsilon_R)}{C_2}\right\rfloor\right).
\]
Use a sufficiently large fixed \(C_2\) depending only on \(C,d,K\). Assume
\[
             b_*=o(L_R^d),\qquad
                   \log(1/\varepsilon_R)\gg\log R              \tag{DL7}
\]
where \(\gg\) here means the ratio tends to infinity. The error in (DL4) at any fixed positive exponential rate satisfies both conditions under the proposed row count.

## 3. A contraction of nearly full trace on Fourier evaluations

Choose integers \(l_R\to\infty\) with \(l_R=o(R)\) and
\[
                   b_*(1+R/L_R)^d=o(l_R^d).
\]
This is possible by (DL7). In the exact case it suffices that \(b_*=o(l_R^d)\). Use the small cube \(C_R=[-l_R,l_R]^d\cap\mathbb Z^d\). Choose \(b>0\) with \([-1,1]^d\subset b K\) and set
\[
        \Omega_R=(R-a_R-b(l_R+4))K,\qquad
        F_R=\Omega_R\cap\mathbb Z^d,\qquad n_R=|F_R|\sim N_R .
\]
Every translate of \(C_R\) by a lattice point within sup distance three of \(\Omega_R\) stays inside \(D_R\).

Use as seeds the origin and the coordinatewise nearest lattice points of an \(L_R\)-net of the real body \(\Omega_R\), with \(O_K((1+R/L_R)^d)\) members by packing. For each \(z\in F_R\) there is a path from zero to \(z\) through seeds with \(O_K(1+R/L_R)\) successive segments of at most \(C_3 L_R\) signed unit steps each. To see this subdivide the straight segment at spacing at most \(L_R\) and use a nearby seed for each internal subdivision point. Between successive lattice endpoints use a path within sup distance two of their straight segment, obtained by changing coordinates at their successive unit crossings, breaking simultaneous crossings in any order. All endpoints are within one of the convex body, so all these paths stay within the required distance three. In the exact case use just the straight digital path without intermediate seeds.

On \(\mathbb C^{C_R}\) impose
\[
                 P_- V M_{e_z}h=0
                   \qquad\text{at every seed }z .
\]
The resulting subspace \(\mathcal H_R\) has dimension at least \(|C_R|-b_*\,\#\{\text{seeds}\}=(1-o(1))|C_R|\). In the exact case impose the condition only at zero.

For each unit vector \(h\) in this subspace and \(z\in F_R\),
\[
      \|V(e_z h)-(\mathbf1_{\rm good}(y)e_z(\theta_y)(Vh)_y)_y\|
                                 \le \eta_R,\qquad
                            \sqrt{n_R}\,\eta_R\longrightarrow0.
                                                                  \tag{DL8}
\]
In the exact case take zero error by (DL5). Otherwise apply (DL6) to each segment. The actual vector vanishes on the bad rows at every restart and the phase operators have norm at most one. Thus the errors add, giving
\(C_4(1+R/L_R) C_1^{C_3 L_R+1}\sqrt{\varepsilon_R}\).
Choose \(C_2>4C_3\log C_1\) and use the second condition of (DL7). This proves (DL8).

For an orthonormal basis \(\mathcal B_R\) of \(\mathcal H_R\), form the operator
\[
       X_R(c)=|C_R|^{-1/2}
          \left(V\left(h\sum_{z\in F_R}c_z e_z\right)\right)_{h\in\mathcal B_R}.
\]
It is a contraction, since
\[
        |C_R|^{-1}\sum_{h\in\mathcal B_R}|h(x)|^2\le1
\]
pointwise by completing to a basis of the whole small cube, whose reproducing diagonal is \(|C_R|\). Replace the terms \(V(h e_z)\) in \(X_R\) by the phase columns of (DL8). The new operator \(Y_R\) has norm at most \(1+\sqrt{n_R}\eta_R\), by Cauchy–Schwarz in \(z\) and the averaging normalization.

Put
\[
        b_y=n_R^{-1/2}(\overline{e_z(\theta_y)})_{z\in F_R},\qquad
        \lambda_y=\frac{n_R}{|C_R|}
                 \sum_{h\in\mathcal B_R}|(Vh)_y|^2
\]
on the good rows. Computing \(Y_R^*Y_R\) gives
\[
    \sum_y\lambda_y b_y b_y^*\le(1+o(1))I,\qquad
    \sum_y\lambda_y=n_R\,\frac{\dim\mathcal H_R}{|C_R|}
                                                =(1-o(1))n_R.   \tag{DL9}
\]

In particular \(0\le\lambda_y\le1+o(1)\). Since at most \(m=(1+o(1))n_R\) rows occur, all but \(o(n_R)\) of the needed rows can be retained with weights \(1+o(1)\) uniformly. Formally take a threshold tending to zero more slowly than the square root of the mean deficit from the common upper bound. On these retained rows, testing (DL9) against each \(b_y\) shows
\[
                 \max_{y\ne y'}|\langle b_y,b_{y'}\rangle|=o(1).
                                                                  \tag{DL10}
\]
This step recovers a near-critical Fourier sampling array from an arbitrary commuting dilation. The original rows of \(V\) themselves were never assumed close to point evaluations.

**General generating sets.** For a finite symmetric generating set \(S_0\) of characters, use the argument of §2 for every generating shift, taking the union of all bad rows. Fix once and for all a finite \(S_0\)-path implementing each positive basis step, and the opposite reversed path for its negative. On a good row take the product of the normalized phases along each chosen positive basis path. These \(d\) unit numbers define \(\theta_y\). No consistency of other decompositions is needed. Replace each unit step on the paths above by its chosen path, increasing the constant margin in \(\Omega_R\) by the maximum intermediate excursion of these fixed words. Segment lengths grow by at most a fixed factor, absorbed into \(C_2\). Formula (DL8) follows with precisely these basis phases. This proves the extension, including the case of a character support generating a proper sublattice when that sublattice is itself used as the ambient frequency lattice.

## 4. The rescaled array yields an exponential orthonormal basis

Define
\[
          \Phi_R(u)=\frac1{n_R}\sum_{z\in F_R}
                           \exp(2\pi i z\cdot u/R),\qquad
          \Phi_K(u)=\frac1{|K|}\int_K\exp(2\pi i x\cdot u)\,dx .
\]
These functions converge locally uniformly to \(\Phi_K\), by Riemann sums on the convex body with boundary of measure zero, and the uniform local Lipschitz estimate from bounded \(z/R\). Extend the retained array periodically to the point set
\[
                 \Lambda_R=\bigcup_{y\ {\rm retained}}
                                   R(\theta_y+\mathbb Z^d).
\]
The rows have distinct phases for all large \(R\) by (DL10). These sets are uniformly separated by some \(\delta>0\), since \(\Phi_K(0)=1\) and \(|\Phi_R|\) on differences of distinct rows tends uniformly to zero. Two copies of the same row are at least \(R\) apart.

Translate each set by a uniform point of a period cell. Take a subsequential weak limit of these laws on the compact space of \(\delta\)-separated closed subsets of \(\mathbb R^d\), allowing the empty set. For clarity, adjoin the point at infinity and use Hausdorff distance in the one-point compactification. The family containing infinity and having \(\delta\)-separated finite points is closed in the compact hyperspace, as can be seen by approximating any two distinct finite points. The maps \(\Lambda\mapsto\sum_{\lambda\in\Lambda}g(\lambda)\) for compactly supported continuous \(g\) are bounded continuous by separation. If \(\Lambda\) has the limiting law then
\[
       \mathbb E\sum_{\lambda\in\Lambda}g(\lambda)
         =\lim_R\frac{\#\{\text{retained rows}\}}{R^d}
                                   \int_{\mathbb R^d}g
         =|K|\int_{\mathbb R^d}g .                             \tag{DL11}
\]

Almost surely, distinct \(\lambda,\lambda'\in\Lambda\) satisfy \(\Phi_K(\lambda-\lambda')=0\). Indeed every deterministic subsequential limit of translated arrays has this property by (DL10), approximation of each pair and local uniform convergence. The weak limit is supported on the closed set of such possible subsequential limits by compactness.

Thus almost surely the corresponding exponentials form an orthonormal set in \(L^2(K,dx/|K|)\). To obtain completeness, for any \(u\in\mathbb R^d\) Bessel's inequality gives
\[
             \sum_{\lambda\in\Lambda}|\Phi_K(u-\lambda)|^2\le1 .
\]
By monotone cutoff in (DL11) and Plancherel, its expectation is
\(|K|\int|\Phi_K|^2=1\). Equality holds almost surely for all \(u\in\mathbb Q^d\) simultaneously. Hence the closed span contains each rational-frequency exponential. These separate points of the compact body, are closed under products and conjugation and contain the unit, so their span is dense. This proves spectrality. The probability argument extracts a mathematical witness. It is not a random choice of hidden correspondence.

## 5. A sharp construction for translational tiles

Suppose \(K\) tiles by a lattice \(B\mathbb Z^d\), \(|\det B|=|K|\). Its nonzero translations avoid the interior of \(K-K\). Choose an integer matrix \(B_R\) by entrywise nearest rounding of \((R+a_R+C_0)B\). With a sufficiently large fixed \(C_0\), for the finite union \(S\) of likelihood Fourier supports including zero we have
\[
         B_R(\mathbb Z^d\setminus\{0\})
                            \ \cap\ (D_R-D_R+S)=\varnothing .   \tag{DL12}
\]
Indeed in any potential intersection the integer multiplier \(u\) must have bounded norm by (DL1) and the uniform inverse bound on \(B_R/R\). Thus the rounding applied to \(u\) costs a common bounded vector. In the gauge of the symmetric convex body \(K-K\), every \(Bu\) has size at least one for \(u\ne0\), and the bounded rounding and finite shifts are absorbed in \(C_0\).

Take the finite subgroup \(B_R^{-T}\mathbb Z^d/\mathbb Z^d\) of the spatial torus with uniform probability. Its annihilator is \(B_R\mathbb Z^d\), so by (DL12) the normalized evaluation map is isometric on \(E_{D_R}\), and all its compressed point likelihoods agree exactly. The count \(|\det B_R|=|K|R^d+O((1+a_R)R^{d-1})\) gives (DL2), since the same estimate for \(|D_R|\) follows by inner and outer unit-cube comparison. On symmetric \(D_R\) restrict to real trigonometric functions for the real construction.

For positive definite heat form \(Q\) and any fixed tick floor \(t_0>0\), use the transition obtained by conjugating the diagonal multipliers \(e^{-tQ(v)}\), \(v\in D_R\), by this isometry and its adjoint. The constant is preserved, and the kernel relative to the uniform site law is the real symmetric partial Fourier sum
\[
                \sum_{v\in D_R} e^{-t Q(v)}e_v(x-y).
\]
It converges uniformly for \(t\ge t_0\) to the true heat kernel, bounded below by its positive minimum at \(t_0\). Thus these matrices are stochastic with strictly positive densities for large \(R\), reversible and positive semidefinite. Inserting the exact compressed multiplication identities computes every finite compressed word. This asserts exactness of the dilation on the prescribed truncation, with whatever truncation error the particular application has. It proves DL.

## 6. Sharp threshold for approximate compression

**Theorem DA.** For every fixed strictly positive trigonometric probability tuple and (DL1), one may simultaneously compress the letters with \(m=N_R+o(N_R)\) rows and errors at most \(\varepsilon_R>0\) whenever \(\log^+(1/\varepsilon_R)=o(R)\). When \(D_R\) is symmetric, the dilation can be real in the real Fourier basis and the column representing the constant is strictly positive in every site coordinate. For every fixed positive heat floor \(t_0\) the conjugated heat transition has strictly positive kernel densities uniformly bounded above and below throughout \(t\ge t_0\), for all sufficiently large \(R\). In conjunction with DL, for a nontiling body and a generating alphabet this subexponential condition is both necessary and sufficient for an asymptotically one-row-per-frequency approximation at the specified tolerances. In particular an arbitrary \(o(1)\) bound cannot imply an obstruction.

The construction addresses a boundary problem for positive residual matrices. A positive residual with zero diagonal on an interior coordinate must vanish on every edge from that coordinate. Cutting a transition taper abruptly would therefore fail in an exact construction. The taper below has an exact locally positive correction where both endpoint deficits are nonzero. The final cutoff costs exponentially little in its width.

### 6.1. Two scales and positive residuals

Write \(r\ge1\) for an integer containing every letter frequency in \([-r,r]^d\). Fix an integer \(w\to\infty\) with \(w=o(R)\). Take an odd integer \(L\) comparable to \(\sqrt{wR}\). Partition the frequency lattice into cubes \(C_j=Lj+[-(L-1)/2,(L-1)/2]^d\) of side \(L\) centered at \(Lj\), taking lattice points only. The central cube \(C_0\) is fully inside \(D_R\) for large \(R\). For \(x\in C_j\) define its depth
\[
           d_x=\max\big(0,(L-1)/2-|x-Lj|_\infty-r\big).
\]
This is 1-Lipschitz within a cube. Any pair at sup distance at most \(r\) in different cubes has depth zero at both endpoints.

For a small fixed \(\kappa>0\) put
\[
   (\alpha_x,\beta_x)=
   \begin{cases}
      (\tanh(\kappa d_x),\operatorname{sech}(\kappa d_x)),
                                                    &d_x\le w,\\
      (1,0),& d_x>w .
   \end{cases}
\]
Write \(B=\{x\in D_R:d_x\le w\}\). The sum of squares is one. The main part of the isometry uses on \(D_R\cap C_j\) the equal-weight Fourier grid of side \(L+2r\) on each spatial coordinate, applied to the coefficients multiplied by \(\alpha_x\). Use a separate such grid for every cube meeting \(D_R\). Assign the true likelihood values at the grid nodes. There is no aliasing within a cube since each frequency difference plus a letter frequency has sup norm below \(L+2r\). The main Gram is \(\operatorname{diag}(\alpha_x^2)\), and its letter entries are \(\alpha_x\alpha_y A_i(x,y)\) within one cube and zero between cubes.

On the residual coordinates \(B\) take matrices
\[
                 R_i(x,y)=A_i(x,y)\cosh(\kappa(d_x-d_y)).
                                                                  \tag{DA1}
\]
They sum to the identity there. Moreover \(R_i\) differs in operator norm from the principal compression of \(A_i\) by at most
\[
                 (\cosh(\kappa r)-1)\sum_{s\in\mathbb Z^d}
                                               |\widehat\ell_i(s)| .
\]
Use the row and column absolute sums and the depth bound on all nonzero entries. Since the likelihoods have a common positive minimum, fix \(\kappa\) so each \(R_i\ge c I\) with a fixed \(c>0\).

When \(x,y\in B\) are in the same cube the exact identity
\[
           1-\alpha_x\alpha_y
                 =\beta_x\beta_y\cosh(\kappa(d_x-d_y))           \tag{DA2}
\]
holds. For a nonzero entry between different cubes both depths are zero and the entire coupling is supplied by the residual. Hence adding \(\beta_x\beta_y R_i(x,y)\) on \(B\times B\) gives every such entry exactly.

The only errors occur on edges joining one depth at most \(w\) to another above \(w\), within one cube. The shallower endpoint then has depth greater than \(w-r\), and its deficit in amplitude is at most \(2e^{-2\kappa(w-r)}\). The same row and column sum estimate gives total operator error at most \(C e^{-2\kappa w}\).

For \(b\ge2\) letters, choose fixed \(0<\lambda<\min(c/2,1/b)\) and form
\[
                  R'_i=\frac{R_i-\lambda I}{1-b\lambda}.
\]
These matrices are bounded below by a positive constant, sum to \(I\), and have a common upper bound strictly below \(I\). The map
\[
               U h=\big((R'_i)^{1/2}h\big)_{i=1}^b
\]
is an isometry from the residual coordinate space to \(b|B|\) rows. On the \(i\)-th group of rows use probabilities \(\lambda+(1-b\lambda)\mathbf1_{\{i=j\}}\) for letter \(j\). This compresses exactly to \(R_j\). Apply this isometry to the input weighted by \(\beta_x\) and restricted to \(B\), and stack with the main rows to obtain an exact isometry \(V_0\) with the stated compressed-letter error. One letter alone needs no residual distinction.

The main row count is the number of used cubes times \((L+2r)^d\). The union of used cubes lies in \((R+a_R+C_K L)K\), and the fraction within depth \(w\) in each whole cube is \(O((w+r+1)/L)\). Counting lattice points as in §5 gives
\[
         N_R\le m\le N_R
             \left(1+O\left(\frac{L+a_R}{R}
                              +\frac{w+r+1}{L}\right)\right).
                                                                  \tag{DA3}
\]
In particular the relative excess is \(O(\sqrt{w/R}+a_R/R)\) at fixed alphabet and shape.

### 6.2. A positive constant column and the heat kernel

Assume central symmetry. Use the real trigonometric input space, or equivalently its complexification with the involution \(h_v\mapsto\overline{h_{-v}}\). The residual matrices respect this real structure, so use real coordinates on their spaces. For each noncentral cube pair \(C_j,C_{-j}\) use the same grid. Choose a lattice frequency \(t_j\) whose residue modulo \(L+2r\) is missed by \(C_j\), and \(t_{-j}=-t_j\). Multiply the row at node \(\theta\) of the first grid by \(e_{-t_j}(\theta)\), the other by the conjugate phase. This preserves the compression since the diagonal probabilities are unchanged. On real inputs the two values are conjugates. The unitary change of each such pair to normalized real and imaginary parts keeps the probabilities unchanged and gives a real matrix. All these grids now kill the constant row functional on their output coordinates, since every retained Fourier frequency after the phase shift has nonzero residue. More precisely the all-ones vector on each of the two real output grids is orthogonal to their combined image. On the central cube use ordinary evaluation, with no phase change. Its rows are already real on real input data.

Call the noncentral grids and residual rows peripheral. There is a real unit vector \(u\) supported there, orthogonal to the entire image of \(V_0\), with all peripheral coordinates positive and at least \(c' m^{-3/2}\) after permissible row sign changes. To see this use on each outer grid the span of its all-ones vector. On the residual use the orthogonal complement of the image of \(U\) above. Each residual coordinate projects to this complement with norm bounded below by a fixed constant since \(R'_i\le(1-c'')I\). In a residual row space of dimension \(M'\), take independent standard Gaussian coefficients in an orthonormal basis of that complement. Each coordinate has variance at least \(c''\). A union bound on probabilities of magnitude below \(c_0/M'\), and Markov's inequality on the square norm above \(4M'\), show that some normalized vector has all magnitudes at least \(c_1(M')^{-3/2}\).

Combine the normalized choices with coefficients the square roots of their respective row counts divided by the total peripheral row count, omitting empty groups. Flipping peripheral row signs if necessary gives the asserted lower bound everywhere there. This operation leaves every diagonal compression unchanged.

Let \(\theta=e^{-\kappa w}\). Replace only \(V_0 1\) by
\[
                V1=\sqrt{1-\theta^2}\,V_0 1+\theta u .
\]
Keep the other columns. This is again an isometry, all coordinates of \(V1\) are positive, and the compressed-letter error changes by at most \(C\theta\). The probability vector for the hidden sites is \(\pi_y=|(V1)_y|^2\). For the compressed heat \(K_t\) on \(E_{D_R}\) the candidate transition is
\[
             P_t(y,y')=(V K_t V^*)_{yy'}(V1)_{y'}/(V1)_y .
\]
It has row sums one and detailed balance and is positive semidefinite in \(L^2(\pi)\).

The nonconstant modes of sup norm at most \(L/4\) occur solely in the central grid, unweighted, for all large \(R\). Dividing \(V K_t V^*\) by the two corresponding constant-column coordinates, the constant part is exactly one. At two central rows the low nonconstant part is the actual partial heat sum times \((1-\theta^2)^{-1}\), tending uniformly to the nonconstant heat kernel for \(t\ge t_0>0\). If either row is peripheral, that low nonconstant contribution is zero. The remaining terms are uniformly bounded by
\[
                    C m^3\theta^{-2}\exp(-c_{t_0}L^2)=o(1)
\]
by the spectral norm on the high subspace, the lower bound for the constant-column entries, and \(L^2\asymp wR\). Thus the transition densities relative to \(\pi\) are uniformly bounded above and below by positive constants. The site likelihoods also have a common positive lower bound.

Choose \(w\to\infty\) larger than \(\kappa^{-1}\log(C/\varepsilon_R)\) while keeping \(w=o(R)\). Equations (DA1)–(DA3) and the constant-column rotation prove DA. This controls the individual spectral compression matrices. A word in the compressed model has a telescoping estimate by the number of observed letters times this error for a fixed word, since the individual factors are contractions. The claim does not assert a trajectory total variation bound uniform over unbounded lengths at this same cost.

### 6.3. Quantitative scope of the obstruction

For a nontiling body and a generating alphabet, the proof of §2.2 yields the following bound for exact lattice dilates in dimensions \(d\ge2\), with \(\varepsilon\) the maximum operator error of the compressed likelihoods:
\[
       m-N_R+R^{d-1}
              \ \ge\ c_K \min\{R^d,(\log^+(1/\varepsilon))^d\}
                                                                  \tag{DA4}
\]
for all large \(R\). The constant may depend on the alphabet. Indeed if the ratio tended to zero along a sequence with nonzero denominator, the number of exceptional rows would be \(o(L_R^d)\) after absorbing the fixed linear combination bound into \(\varepsilon_R\). Since the left side includes \(R^{d-1}\), the logarithm would dominate \(\log R\) and the row count would satisfy \(m/N_R\to1\). Thus (DL7) would give spectrality, a contradiction. This is a qualitative lower bound on the excess, not a claimed match to (DA3) at intermediate rates.

Deleting arbitrary internal interfaces instead of sacrificing only an outer band makes even exact agreement on the retained subspace possible with \(N_R+o(N_R)\) rows. Take the cube partition with \(1\ll L\ll R\), delete the frequencies within \(r\) of any cube edge, and use the disjoint grids on the original cubes. The principal compressions on the retained subspace are exact, including interactions across different cubes since those then vanish. Only \(o(N_R)\) dimensions have been deleted. This explains why the geometric inner-band hypothesis is relevant. An unspecified subspace of codimension \(o(N_R)\) would not suffice.

## 7. A stronger quantitative overhead bound

The common subspace in §3 makes the exact obstruction transparent. For errors one can pay for restarts along one path at a time and obtain a stronger estimate.

**Theorem DO.** Let \(d\ge2\), \(D_R=RK\cap\mathbb Z^d\) and let \(K\) fail to tile. For the generating alphabet of DL there are constants \(C,c>0\) such that for all large \(R\), any commuting probability compression with maximum letter error at most \(e^{-w}\), \(w\ge C\log(2+R)\), satisfies
\[
                   m-N_R\ge c R^{d-1}\min(w,R).                 \tag{DO1}
\]
For strictly positive trigonometric alphabets the upper construction of DA can be refined, when \(1\ll w\ll R\) with \(w/R\to0\), to achieve the error \(e^{-w}\) with
\[
         m-N_R=O\big(R^{d-1} w(1+\log(R/w))\big) .             \tag{DO2}
\]
For the positive heat implementation of §6.2 it suffices here to assume \(w\ge C\log(2+R)\). The comparison between these two bounds is up to the indicated logarithm. No optimal intermediate constant is claimed.

### 7.1. Different seed constraints on different paths

Suppose instead there is a sequence for which the ratio in (DO1) tends to zero. With \(L_R\) from §2.2, absorbing the fixed letter-to-shift coefficients in the error, we have \(L_R\asymp\min(w,R)\) and
\[
                   b_*(1+R/L_R)=o(R^d).
\]
Here the boundary term is \(O(R^{d-1})\) and \(w\to\infty\). Take the same small cube \(C_R\), now of radius \(l_R=o(R)\) so large that \(b_*(1+R/L_R)=o(|C_R|)\). Use the same inner frequencies \(F_R\). For each \(z\in F_R\) take **its own** digital path from the origin, breaking it into \(O(1+R/L_R)\) segments of length at most \(C_3 L_R\), including the fixed generating words if needed.

Let \(F_z,G_z\) be the operators on the **whole** \(\mathbb C^{C_R}\) into the lifted space given by the two sides being compared in (DL8), before subtraction. Both are contractions. Imposing the seed equations at only the starts of the segments of this one path gives a subspace of codimension \(o(|C_R|)\), uniformly in \(z\), on which the norm of their difference is \(o(1)\). The proof is (DL6), since \(R\varepsilon_R^{1/4}\to0\) for sufficiently large \(C\) in the hypothesis. On the orthogonal complement the difference has norm at most two. Thus
\[
                 \|F_z-G_z\|_{\rm HS}^2=o(|C_R|)
\]
uniformly, without a common good subspace.

Construct \(X_R,Y_R\) as in §3, now using a basis of the whole small cube. Then \(X_R\) is an isometry by its exact reproducing diagonal. The preceding estimate gives
\[
 \|X_R-Y_R\|_{\rm HS}^2
       =|C_R|^{-1}\sum_{z\in F_R}\|F_z-G_z\|_{\rm HS}^2=o(n_R).
\]
Schatten Cauchy–Schwarz therefore gives
\[
        \|Y_R^*Y_R-I\|_1
           \le(\|Y_R\|_{\rm HS}+\|X_R\|_{\rm HS})
                               \|Y_R-X_R\|_{\rm HS}=o(n_R).
\]
Use the same \(b_y,\lambda_y\) as in (DL9) with this whole basis, and form the \(m\)-by-\(n_R\) matrix \(B\) with rows \(\sqrt{\lambda_y}\,b_y^*\) and zero rows at the bad sites. Then \(B^*B=Y_R^*Y_R\). Since \(m-n_R=o(n_R)\), comparison of the nonzero eigenvalues gives
\(\|BB^*-I\|_1=o(n_R)\).

For \(Z=BB^*-I\), discard the rows where \(|Z|_{yy}\) exceeds a suitably slowly vanishing threshold. Only \(o(n_R)\) rows are lost by the trace norm estimate. On the remaining indices
\[
                       |Z_{yy'}|\le\sqrt{|Z|_{yy}\,|Z|_{y'y'}}
\]
by diagonalizing the Hermitian matrix and applying Cauchy–Schwarz. In particular the remaining weights tend uniformly to one, and (DL10) holds. Section 4 again gives a spectral body, a contradiction. This proves (DO1).

### 7.2. Cubes adapted to the boundary

Use a cutoff width \(w'\asymp w\) large enough for the target error in DA. Choose the smallest side \(L_0\) odd and comparable to \(10(w'+r+1)\), and use the nested partitions into integer cubes of odd sides \(L_j=3^jL_0\) centered at multiples of \(L_j\). The factor three gives nesting and central symmetry simultaneously. Start at a scale larger than the diameter of the body. Keep each maximal cube entirely contained in \(D_R\), and subdivide all remaining cubes meeting \(D_R\) until the smallest side, where one keeps any intersecting cube. Every retained cube of side \(L\) has a parent not wholly contained, so all its lattice points lie within \(O_d(L)\) of the boundary of \(RK\). The total lattice volume of these cubes at that scale is \(O_K(R^{d-1}L)\), by comparing inner and outer dilates of the convex body and allowing a unit-cube margin. The same estimate holds for sides comparable to \(R\).

Use the construction of DA with the corresponding side at each cube. The depth and edge comparison for (DA2) remains true even across unequal cubes, since a point within shift range of another cube is within that range of its own exterior. The wasted volume of partial cubes occurs only at the smallest side and is \(O(R^{d-1}L_0)\). At each scale the additional Fourier rows and residual ranks cost at most the fraction \(C(w'+r+1)/L\) of the lattice volume of those cubes. There are \(O(1+\log(R/w))\) scales, proving (DO2). In the symmetric case the central retained cube has side comparable to \(R\), since it and all its concentric ancestors have the same center and \(K\) contains a neighborhood of zero. The real construction and positive heat estimate of §6.2 apply, with the heat exponent there now of order \(R^2\). Lattice sizes and cutoff widths can all be chosen at the same time with the stated order bounds.

## 8. Application to observed finite-half tests

This is the transfer needed for [PC6](predict.md) and the stationary finite comparison in [HA](tail-constant.md). Use the effective frequency lattice \(\Lambda\) there, in its own integral basis and rank \(d\). Its generating increment set need only span \(\Lambda\) as a group, as explained at the end of §3. The normalization \(e^{-u}\) below is total variation of actual observed records. There is no operator-accuracy assumption.

### 8.1. From a record to an isometric compression

Let \(R=(u/(2\tau))^{1/3}\), \(K=\{A\le1\}\) for the action of PC, and \(D=\{p:A(p)\le(1-\delta)R^3\}\) for fixed \(0<\delta<1\). Suppose the stationary observation law of a finite **reversible** site-emitting chain matches the true stationary record through length \(L(u)\) to total variation error \(e^{-u}\), with \(L(u)/R\to\infty\). Let \(g_p\) be the PC6 strict-future preparations for \(p\in D\). At fixed \(\delta\) these can all be taken with length \(O_\delta(R)\) and sup norm at most \(\exp((1-\delta/2)u/2)\) for large \(u\). The proof of PC4 first fixes a path-error tolerance sufficiently small relative to \(\delta\), using bounded \(R^{-1}|p|\) on the band. The finitely many smaller frequencies do not affect the bound.

For a hidden state \(y\) of positive stationary mass let
\[
            W_{yp}=\sqrt{\pi_y}\,\mathbb E_y[g_p(Y_{1:})].
\]
The same conditional expectation holds on the strict past read backwards by reversibility. Past, present emission and future are conditionally independent given that site. Hence \(W^*W\) is exactly the observed test matrix with the present omitted, and \(W^* L_i W\) the same matrix with the present letter \(i\) required, \(L_i\) the diagonal of its site likelihoods. On the true source these are the identity and \(A_i\) because the conditional columns are exactly \(e_p\).

The tests fit into the measured record. Thus every entry error is at most \(2 e^{-\delta u/2}\) by the sup bounds and total variation, so the operator errors are at most \(2|D|e^{-\delta u/2}\). For large \(u\), \(W\) has full column rank, and \(V=W(W^*W)^{-1/2}\) is an isometry with
\[
              \max_i\|V^* L_i V-A_i\|
                         \le C |D| e^{-\delta u/2}.
\]
Indeed the normalizing matrix differs from identity by \(O(|D|e^{-\delta u/2})\), while \(0\le L_i\le I\). There is no need for any lifted character to be bounded by one. The observed center is essential to get the simultaneous letter forms. The omitted-center Gram test alone supplies just the dimension lower bound.

Suppose a sequence of record approximants attained \(m/(\operatorname{vol}(K)R^d)\to1\). For each \(\delta_j\downarrow0\) take a sufficiently late member of that sequence for the preceding bounds, the half lengths, the ratio estimate and error at most \(e^{-R}\). The inner bands on this diagonal sequence satisfy (DL1) with \(a_R=o(R)\) and \(m/N_R\to1\) for their cardinalities. DL now forces the action body to tile. This diagonal selection avoids applying DL to a fixed positive fractional loss of the band, which by itself would not give the near-minimal row count.

### 8.2. Strict convexity rules out every effective rank above one

The action bodies of PC have more structure than arbitrary convex bodies. Let \(M_0=\max_{v\in C}|v|\) for the symmetric control body in PC1, and \(Q(v)\ge a|v|^2\). Choose near-optimal paths to \(x,y\), waiting initially at zero to align the endpoint times. Their common duration is at least \(|x-y|/(2M_0)\). During the last \(|x-y|/(4M_0)\) time units their difference has norm at least \(|x-y|/2\), by the two speed bounds.

The pointwise convex combination of the two paths is admissible. Quadratic polarization, integration and passage to the infimum give
\[
 A(\lambda x+(1-\lambda)y)
      \le \lambda A(x)+(1-\lambda)A(y)
          -\frac{a}{16M_0}\lambda(1-\lambda)|x-y|^3
                          \qquad (0\le\lambda\le1).
\]
Thus the action body is strictly convex. In dimensions \(d\ge2\) it cannot be a polytope, so cannot tile. The preceding deduction excludes the free leading count for reversible stationary records throughout that range. In dimension one the body is an interval, and the positive realization in HA attains the free count. Neither the strict gap argument nor the dilation obstruction establishes the exact leading coefficient for nontiling bodies. The reversed-half identity fails for general directed approximants, so no such conclusion is asserted there.

## 9. Variants of the spanning requirement

### 9.1. A sphere relation and polynomial generation

The lower implication in DL also holds under this alternative condition. Suppose the real linear span of the alphabet contains fixed trigonometric functions \(g_1,\ldots,g_l\) with \(\sum_a g_a^2=1\), and the unital complex polynomial algebra in them contains the characters of a generating set of the lattice. Thus a generating character may require several observed factors instead of a single linear combination. This is a condition on the mathematical compression problem. The present-letter step in §8 still requires the compressed original letter forms.

Write \(T_a\) for the real diagonal lifts of these linear combinations and \(G_a=P_D M_{g_a}|_{E_D}\). In the presence of operator errors bounded by \(\varepsilon\), enlarge constants depending on the alphabet. For every fixed polynomial identity \(P(g)=0\), the diagonal \(P(T)\) differs from a matrix of rank \(O(m-N_R+b_\partial)\) by an operator of norm \(O(\varepsilon)\). Here \(b_\partial\) counts frequencies outside an inner support with a fixed margin large enough for the finitely many products, \(o(N_R)\) in (DL1). Indeed inserting \(VV^*\) between all consecutive factors in \(V^*P(T)V\) costs rank \(O(m-N_R)\) by telescoping, replacing the compressions by \(G_a\) costs \(O(\varepsilon)\) in norm, and the polynomial in those compressions vanishes on every basis vector staying in the band through the bounded product length. Returning to the full diagonal costs at most \(2(m-N_R)\) more in rank as in §2.

Apply this to the sphere relation and to \(|P_j(g)|^2=1\) for the chosen polynomials representing generating characters. Put every row violating one of these identities by more than the corresponding operator error into the exceptional set. On the other rows the \(P_j(T)\) entries have modulus \(1+O(\varepsilon)\). For \(h\) supported within the fixed margin, \(\sum_a\|G_a h\|^2=\|h\|^2\), and hence
\[
              \sum_a \|(I-VV^*)T_a Vh\|^2
                   \le C\varepsilon\|h\|^2+C\|P_-Vh\|^2 .
\]

This is the estimate of §2.2 for one application of each \(G_a\), setting the bad rows of its lifted diagonal to zero. Iterate through the finitely many monomials defining each \(P_j\), keeping the prescribed input margin and using the fixed multiplier norm bounds. The output on good rows is within \(C'(\sqrt\varepsilon\|h\|+\|P_-Vh\|)\) of \(P_j(T)Vh\), with the same bound on the norm on bad rows. The constant term on the latter rows costs at most its magnitude times \(\|P_-Vh\|\). After normalizing the good phases, this recovers (DL6) for each generating shift. The remainder of the proof applies verbatim with the fixed larger margin.

For example, in two angles \(x,y\) of period \(2\pi\) take the six functions
\[
    \cos x,\ \sin x,\
    \cos(2x)\cos y,\ \sin(2x)\cos y,\
    \cos(3x)\sin y,\ \sin(3x)\sin y .
\]
After division by \(\sqrt2\) their squared sum is one. Their algebra recovers \(\cos y\) and \(\sin y\) by pairing with the corresponding first-angle harmonics. Their linear span contains no pure character involving the second angle, since the two signs of a second-angle frequency are tied at each available first-angle frequency. A weak strictly positive affine probability encoding therefore illustrates the enlargement of the obstruction.

### 9.2. A cyclic visible frequency subgroup

Conversely the body alone does not decide the problem for arbitrary trigonometric tuples. Suppose every observed frequency belongs to the cyclic subgroup \(\mathbb Z a\) for fixed \(a\ne0\), and take the exact dilates \(D_R=RK\cap\mathbb Z^d\). Split into cosets of \(\mathbb Z a\). On each occupied coset the frequencies are an interval of consecutive indices by convexity, and all compressed letter matrices split along these intervals. If the maximum absolute increment in these coordinates is \(r\), use the one-dimensional Fourier grid of size \(L+2r\) on every interval of length \(L\) separately. This yields an exact simultaneous positive dilation. The number of occupied cosets is \(O(R^{d-1})\), by completing the primitive direction of \(a\) to a lattice basis and allowing the fixed index of \(a\) in that direction.

Thus \(N_R+O(R^{d-1})\) rows suffice even for an ellipsoid in dimension greater than one. For symmetric bands one may pair opposite cosets as in §6.2 and center the Fourier indices of any self-opposite interval at its midpoint, allowing half-integers. Only integer differences enter the grid identity. This statement concerns the exact diagonal compression itself. No stationary positivity conclusion for the separate coset grids is needed. Likewise for a binary alphabet alone, diagonalization of one Hermitian compression and the identity complement always gives exactly \(N_R\) rows. These examples delimit the scope of the generating hypothesis.

## 10. Matching quantitative order for zonotopes

For a large class of nontiling cutoffs one can remove the logarithm in (DO2).

**Theorem DZ.** Let \(K\) be a centrally symmetric zonotope of full dimension centered at zero, \(D_R=RK\cap\mathbb Z^d\), and use a strictly positive fixed trigonometric tuple. For \(C\log(2+R)\le w=o(R)\) there are simultaneous commuting compressions of operator error at most \(e^{-w}\) with
\[
                             m-N_R=O(R^{d-1}w).
\]
They can be taken real on real inputs with the positive heat implementation of §6.2. For nontiling \(K\) and generating quadratures this is the optimal order by (DO1). It includes all centrally symmetric nontiling polygons, for example the regular octagon, and their products with cubes in higher dimensions.

**A symmetric dissection.** Write a centered zonotope as the sum of centered segments and start with a parallelotope from \(d\) linearly independent generators. Add the remaining segments one by one. For a convex polytope \(P\) the additional region in \(P+[-v/2,v/2]\) consists, up to boundaries, of the prisms obtained by extruding each facet toward \(v/2\) if its exterior normal has positive pairing with \(v\), and toward \(-v/2\) for negative pairing. This follows by looking at individual lines parallel to \(v\), on which the two endpoints of the old chord each gain half a segment. Facets parallel to \(v\) contribute no full-dimensional prism. The facets of a zonotope are translated zonotopes of dimension one less, by maximizing the normal functional separately on each generating segment. Induct on dimension to dissect each facet into parallelotopes, choosing reflected dissections on opposite facets. Extrusion gives a finite dissection into parallelotopes in opposite pairs and one central parallelotope containing an open neighborhood of zero. In the plane a centrally symmetric polygon is the centered segment sum with generators the edge vectors from one half of its boundary, since the segment sum has the same cyclic edge list up to translation.

**Compression.** Assign every lattice point in \(D_R\) to one of the dilated pieces containing it, resolving boundary ties consistently under negation. In each piece apply the lattice construction of §5 to the assigned frequencies, using the period lattice of that piece and rounding after a fixed outward enlargement. Its difference-set condition is unaffected by translations of the piece. There is no need for a common period lattice across pieces. Opposite pieces use the same periods and spatial nodes. The sum of the grid counts is \(N_R+O(R^{d-1})\) by addition of volumes. Increase the fixed enlargement if necessary to leave at least one unused residue per noncentral grid. This also follows by requiring the no-aliasing condition for all unit shifts and observing that each finite nonempty frequency piece has at least one exterior neighbor.

For a point \(x\) assigned to the piece \(C\) take depth
\[
                     d_x=(\operatorname{dist}_\infty(x,C^c)-r)_+ .
\]
This is 1-Lipschitz within each piece and both depths vanish on every cross-piece coupling of range \(r\). Apply the taper and residual construction of §6.1 with width \(w'\asymp w\) sufficiently large. Only a distance \(w'+r\) neighborhood of finitely many polytope boundaries enters the residual. Its lattice cardinality is \(O(R^{d-1}w)\) by the same unit-cube volume comparison. Equations (DA1)–(DA2) remain valid. On the central piece all frequencies in a ball of radius \(c_K R\) are fully assigned to the main grid since \(w=o(R)\). Thus the real opposite-grid conversion and small constant-column rotation of §6.2 have the same uniform heat positivity, using \(e^{-cR^2}\) for the high tail. This proves the theorem.

The same proof applies to any fixed dissection into convex lattice tiles, in the sense of tiles for possibly different full-rank lattices, as far as the complex simultaneous compression bound is concerned. The real positive heat variant used the central neighborhood and the paired symmetry of the dissection.
