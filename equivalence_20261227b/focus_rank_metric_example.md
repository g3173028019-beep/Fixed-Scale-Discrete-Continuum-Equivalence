# A single four-torus where two positive times distinguish three from four

## 1. Two sharp minima on the same record

There is an explicit smooth metric on \(\mathbb T^4\), with coefficients of Gevrey order three, and a complete finite band with the following properties. They persist for **every larger complete finite band**, including bands embedding the whole four-manifold. Take any nonempty finite list of positive times of rational rank two. The protocol uses the same site set, positive stationary probability law, bounded observed representatives, unital band identification and reversible transitions with the full cutoffs. Each gap can be any nonempty composition of the listed steps. All words through five observations are required. The spacing is fixed and positive, and jumps are bounded.

Let \(\mathcal H_2\) be the closed smooth span of the positively propagated band pairs. The Gram tests through four determine, in each comparison, the unique isometry \(U\) taking these propagated pairs to the corresponding atomic vectors, by [FM](five_mixed_lower.md). The restricted Laplacian \(L\) on \(\mathcal H_2\) is determined by the smooth heat step at any one of the listed times. For \(p>2\), including infinity, consider the regularity condition
\[
                  Ue^{-sL}:\mathcal H_2\longrightarrow L^p(\pi)
                     \text{ is bounded for every }s>0 .          \tag{RX1}
\]
No additional microscopic step at \(s\) is required. This condition asks about the norms of the already identified smooth spectral representatives. Its constants may depend arbitrarily on \(s\).

**Theorem RX.** For the same metric, band and two-clock record the minima are as follows.

| Requirement | Least Euclidean dimension |
|---|---:|
| Original positive-gap protocol through five | \(3\) |
| Also require \(Ue^{-s_0L}\) bounded into \(L^\infty\) at one arbitrarily prescribed \(s_0>0\) | \(3\) |
| Also require (RX1) for some \(p>2\) | \(4\) |

The upper comparisons can be positive semidefinite on the whole lattice in their indicated dimension. The four-dimensional model satisfies (RX1) into \(L^\infty\). For each \(p>2\), the infimum over three-dimensional models of the least smoothing time in the sense of an infimum is zero, but that value is unattainable: each such model has a strictly positive lower threshold, possibly infinity. The construction does not give an unrestricted four-dimensional lower bound for all sources. On this source the unrestricted minimum is exactly three.

The proof uses a prescribed matrix pattern in two angular sectors. One can avoid the loss from rational cofactors by working directly with all the translated columns. The [variation bound (RT5)–(RT6)](focus_rank_metric.md) uses neither separation of the output energies nor a condition on the rational approximation of the two times.

## 2. A prescribed Fourier matrix

Use the setup of [LA, Section 2](five_line_analytic.md). Write the angular variables as \(\theta,\psi\) and the two base variables as \(x,y\), all of period \(2\pi\). We construct a real positive function \(F\) on the base, even separately in \(x,y\). Its Fourier coefficients have nonzero entries at every index. The relevant norm is
\[
        \|F\|_j=\sum_{k\in\mathbb Z^2}(1+|k|_1)^j
                             e^{a|k|_1^{1/3}}|\widehat F(k)| ,
                       \qquad j=0,1,2 ,
\]
with a fixed sufficiently small \(a>0\).

Take the successive integers \(M=2^l\) for all sufficiently large \(l\), and put \(X=M^2,\ N=M^5\). For low indices use the square
\[
                     \mathcal I_X=\{1,\ldots,M\}^2 .
\]
It has \(X\) members. Choose high centers \(k\in[N,2N]^2\cap(4M\mathbb Z)^2\). Their number is comparable to \(N^2/M^2=X^4\). Order them by \(k_1^2+\sqrt2\,k_2^2\), with no ties. Group them into consecutive batches of \(X\), discarding any incomplete last batch. There are at least \(cX^3\) batches. Fix an \(X\times X\) real sign matrix \(H_X\) with \(H_X^{\mathsf T}H_X=XI\), obtained by tensor powers of the two-by-two matrix with rows \((1,1),(1,-1)\). Its columns are indexed by the low square in lexicographic order.

In the positive quadrant at every index \(k+(\sigma_1 i_1,\sigma_2 i_2)\), \(i\in\mathcal I_X,\ \sigma_j=\pm1\), for the center \(k\) in row \(u\) of its batch, prescribe
\[
            \widehat F(k+(\sigma_1 i_1,\sigma_2 i_2))
                        =\epsilon e^{-N^{1/3}}(H_X)_{ui} .       \tag{RX2}
\]
Use the same values at the independently reflected coordinates. No conflicting prescription occurs: a center's square has radius \(M\), different centers are separated by \(4M\) in at least one coordinate, and successive frequency scales differ by a factor of 32. Fill every remaining nonzero index by \(\epsilon e^{-|k|_1}\). Use constant coefficient 1. Since all prescribed indices have \(|k|_1\le5N\) and there are only polynomially many at each scale, the norm of \(F-1\) at \(j=2\) is \(O(\epsilon)\) for \(a<5^{-1/3}\). Fix a sufficiently small positive \(\epsilon\). This gives a positive function in the stated weighted class. Derivative bounds of Gevrey order three follow by maximizing \(x^j e^{-a x^{1/3}}\). We do not claim real analyticity of this function.

## 3. The metric, full cutoff and active energies

Put \(D=\partial_x^2+\sqrt2\,\partial_y^2\). As in LA, solve
\[
     -4D u-2F^{-1}\nabla_D F\cdot\nabla u-F^{-1}(D F)u=\mu u
\]
near \(u=1,\mu=0\) in the separately even space, then normalize \(u\) to have mean square 1 on the flat base. The proof with the present weights is unchanged: these are Banach algebras by subadditivity of the cube root, derivatives lose one polynomial weight, and the linearization in the mean-zero part of \(u\) and the scalar is \((v,h)\mapsto-4Dv-h\), invertible from order two and a scalar to order zero by Fourier division. The implicit function theorem and the final scalar normalization give a positive \(u\) in the same weighted space.

Set \(C=1/10,\ Q=Du/u,\ G=C-Q\), and use the cometric
\[
                    \operatorname{diag}(1,\sqrt2,G,u^{-4}/G).
\]
The volume probability is \(u^2\) times flat probability. With \(\epsilon\) sufficiently small, \(\|Q\|_\infty,|\mu|<1/100\) and \(\|u-1\|_\infty<1/10\). Conjugation by \(u\) in the \(\psi\)-independent sector \(e^{im\theta}\) gives \(-D+Q+m^2G\). In sectors \(\pm1\) this is the flat operator \(-D+C\), and the equation for \(u\) gives an eigenfunction \(f=F e^{2\mathrm i\theta}\) at \(4C+\mu\). The complete band through this energy has complex span
\[
             1,\quad u^{-1}e^{\pm\mathrm i\theta},\quad f,\bar f .
\]
Indeed any nonzero \(\psi\) frequency costs more than one, by the last cometric entry. For \(m=0\) the first excitation costs at least \(1-\|Q\|_\infty\), and for \(m=\pm1\) at least \(1+C\). For \(m=\pm2\) the first excitation costs at least \(1+4C-3\|Q\|_\infty\). For \(|m|\ge3\) the potential is at least \(9C-8\|Q\|_\infty\). Complex notation is only the complexification of real measurements.

For \(k_1,k_2>0\) put
\[
   \Gamma_k=2\cos(k_1 x)\cos(k_2 y),\qquad
   \phi_{k,\pm}=u^{-1}e^{\pm\mathrm i\theta}\Gamma_k,\qquad
   \lambda_k=C+k_1^2+\sqrt2\,k_2^2 .
\]
These normalized eigenfunctions belong individually to \(\mathcal H_2\). Indeed the product of \(f\) with \(u^{-1}e^{-\mathrm i\theta}\) conjugates to \(F e^{\mathrm i\theta}\). Every cosine coefficient is nonzero. Inside the separately even sector the displayed energies have no ties, and the product has no other angular sectors. The positive powers of any one heat step recover each spectral projection, since the multiplier has no kernel. The other sign follows by conjugation. This proof still works when some unrelated energies coincide.

For this band or any fixed larger complete band the active pair directions through energy \(E\) have count \(\asymp E\). The lower bound follows from the square of indices above. For the upper bound the two angular translations commute with the Laplacian. Uniform ellipticity bounds the squared sizes of the two angular frequencies by a constant times the energy. Hence a fixed finite band uses only a finite set of angular frequencies, as do all its pair products. At each such frequency \((m,l)\) the conjugated base operator is
\[
                   -D+Q+m^2 G+l^2 u^{-4}/G .
\]
Its number of levels through \(E\), including multiplicity, is \(O(1+E)\) by bounded-potential comparison with the two-dimensional flat operator. The upper bound follows by summing over the fixed finite set. The full smooth Weyl count on the four-manifold is of order \(E^2\). Taking a larger finite band to obtain an embedding is possible by approximation in \(C^1\) of the eight ordinary circle coordinates by finite spectral sums on this fixed metric, using elliptic regularity and compactness of the embedding.

## 4. Full-rank packets with no spacing hypothesis

For the \(X\) inputs \(v_i=\phi_{i,-}\), \(i\in\mathcal I_X\), test multiplication by \(f\) at the output modes \(\phi_{k,+}\) of each batch. The two inverse density factors cancel the measure. Using the four horizontal sign choices at each endpoint gives
\[
    \langle\phi_{k,+},f v_i\rangle
          =\int \Gamma_k F\Gamma_i
          =\sum_{\sigma_1,\sigma_2=\pm1}
                       \widehat F(k+(\sigma_1 i_1,\sigma_2 i_2))
          =4\epsilon e^{-X^{5/6}}(H_X)_{ui}.                    \tag{RX3}
\]
The integral is in flat base probability. In each batch the singular values of the projected map are all
\[
                         h_X=4\epsilon\sqrt X e^{-X^{5/6}} .
\]
This remains exact on any restriction to an input subspace. Output projection here means only the chosen modes, not every eigenvector in the interval between them. This distinction avoids counting coincidences with other sectors.

Take two rationally independent times from the list. For a candidate write \(g=Uf\) and use \(K_t=e^{-tL}\). The mixed Gram construction and the fifth middle insertion give
\[
           P_tU=UK_t,\qquad U^*M_gU=\Pi_{\mathcal H_2}M_f|_{\mathcal H_2}.
\]
Both equations follow first by testing against the propagated pair span and then by continuity. Complexification uses the actual linear combination of the bounded real observations corresponding to \(f\). For any center \(o\) define \(E_D\) as the span of the images under \(U^*\) of the atomic coordinate vectors in \(B_D(o)\). Then \(K_t E_D\subseteq E_{D+1}\). Let \(V_X=\operatorname{span}\{v_i:i\in\mathcal I_X\}\).

For each fixed \(a>0\) put \(D=\lfloor aX\rfloor\). Write \(m_X\) for the dimension of any subspace \(V'\subset V_X\) on which
\[
                \|{\bf1}_{B_D(o)^c}M_g Uv\|_2\le h_X\|v\|_2/4 .
\]
Then for all sufficiently large \(X\) along the specified scales,
\[
                        m_X\binom{D+2}{2}\le |B_{2D}(o)| .       \tag{RX4}
\]
To verify this, put \(Y'=U^*{\bf1}_{B_D(o)}M_g U|_{V'}\). At each batch its projected singular values are between \(3h_X/4\) and \(5h_X/4\), by (RX3). If (RX4) failed there would be a nonzero exponential vector relation
\[
      p(\lambda)=\sum_{\alpha_1+\alpha_2\le D} c_\alpha
                  e^{-(\alpha_1 t_1+\alpha_2 t_2)\lambda},
            \qquad \Pi_\lambda Y'p(\lambda)=0
\]
with nonnegative integer indices and \(c_\alpha\in V'\). This is linear dependence of the indicated translates of the \(m_X\) columns in \(E_{2D}\). There are at most \(J-1\) exceptional zeros of \(p\) for \(J=\binom{D+2}{2}\), and the total angular variation of its normalized direction on nonzero samples is at most \(\pi(J-1)\). The latter follows by taking the expected number of sign changes against a standard Gaussian linear functional on the underlying real Euclidean space, as in [RT5](focus_rank_metric.md). This proof works for complex coefficient vectors as well. Distinct real exponentials are used here, with no estimates on their rate separations.

There are order \(X^3\) disjoint batches in increasing output-energy order. The exceptional zeros discard at most \(O(D^2)\) batches. On some remaining batch the variation is \(O(D^2/X^3)=o(1)\). For a unit direction fixed at the first sample, telescope its differences with the directions at successive samples. Each difference is acted on by a projection to a terminal subset of the batch, with norm at most \(5h_X/4\) for the projected map. This is the summation by parts estimate (RT6). It contradicts the lower singular value on that batch. This proves (RX4).

## 5. The two lower bounds

Suppose first that the model has quadratic ball growth at one center, as would follow from a separated planar placement. Every fixed \(U v_i\) has exponentially small exterior \(L^2\) tail. Indeed its smooth eigenline occurs in an observed pair \(w\) of the two indicated angular modes, with no other component at that energy in this particular product. Write \(t_i=e^{-t_1\lambda_i}\) in this paragraph and \(a_i=\langle v_i,w\rangle\ne0\). Apply
\[
                 \frac{z}{t_i a_i}
                 \left(1-\frac{(z-t_i)^2}{4}\right)^j
\]
to the corresponding bounded atomic product using \(P_{t_1}\). Since the polynomial has zero constant term this gives the image of the same smooth filtered pair. Its \(L^2\) error from \(U v_i\) decreases exponentially in \(j\) by isolation of the chosen positive multiplier. Its supremum is bounded by \(C_i2^j\) by stochasticity. The stationary tail outside \(B_D(o)\) is exponentially small by the upper gap of one listed step and lazification. Taking \(j\) a sufficiently small positive multiple of \(D\) gives the asserted tail. This also applies after multiplication by the fixed bounded \(g\).

Take \(D=X\) in (RX4) and any fixed finite number of low inputs. For large \(X\) all occur in \(\mathcal I_X\). On their span the exponential tails are smaller than \(h_X/4\), since \(X^{5/6}=o(X)\). Quadratic ball growth bounds \(m_X\) in (RX4) by a constant independent of the chosen number of inputs. Taking that number large proves the contradiction. Therefore at least three spatial dimensions are required under the unrestricted protocol.

Suppose next that \(|B_D(o)|\le C(1+D)^3\) and (RX1) holds for some \(p>2\). For each \(s>0\) there is a constant \(C_s\) with
\[
                 \|U v_i\|_p\le C_s e^{s\lambda_i}.
\]
Since \(\lambda_i\le C_0 X\) on \(\mathcal I_X\), Hölder and the exponential stationary tail imply that, for fixed \(D=\lfloor aX\rfloor\),
\[
                  \|{\bf1}_{B_D(o)^c}M_g U|_{V_X}\|_{\rm op}
                         \le C_s'\sqrt X\,e^{s C_0 X-c_pD}.
\]
After choosing \(a>0\) small, take \(s>0\) sufficiently small in this bound. This gives \(m_X=X\) in (RX4), whereas the cubic volume bound forces \(m_X\le C'(1+aX)\) with \(C'\) independent of \(a\). Choosing \(a\) small enough first gives a contradiction. This proves the four-dimensional lower bound under (RX1).

More quantitatively, in any cubic model, for each \(0<\delta<1\) take \(a>0\) sufficiently small in (RX4). The dimension of the subspace of right singular vectors of the tail map with singular value below \(h_X/4\) is then at most \(\delta X/2\). By the trace of its orthogonal projection at least \((1-\delta)X\) of the original basis vectors have tail norm at least \(h_X/(4\sqrt2)\). Hence for each \(p>2\) at those indices \(\|U v_i\|_p\ge e^{c_{\delta,p}X}\) at every sufficiently large chosen scale. This includes infinite norms. This proves a strictly positive obstruction to small smoothing times separately for each proposed cubic model.

## 6. Upper bounds with the matching amount of smoothing

The linear active count of Section 3 gives the unrestricted three-dimensional upper bound by [FMA](five_mixed_active.md) with \(h=1\). For clarity, the isometry in that construction is on the complete auxiliary low part and only the active pair directions in each higher energy. On the pair space it is the forced isometry of the comparison because every propagated pair is carried identically. For a high input eigenbasis vector of index \(i\) in the active list the paths end at depth at most \(C_1 i+C_2(q+1)\) with \(q\) the finite low cross-list size. Its original column support is through \(C_3(i+q+1)\) in the row coordinate, and the row changes can move that support by at most the depth. Thus in [FMU, Sections 2–4](five_mixed_upper.md), with the one-dimensional traversal on each of the three indices, this vector has cell radius at most
\[
                         C+C'\,(i+q+1)/L_R .
\]
Here \(C'\) is independent of the final grouping size \(L_R\). In particular \(i\le C''(1+\lambda_i)\) by active counting, with \(C''\) independent of the final auxiliary cutoff. The probability bound (FE5) of [FE](five_max.md) has exponential rate independent of \(L_R\). The slot count and conditional label bounds at the final cutoff enter only a finite prefactor. Consequently
\[
             \|U\phi_i\|_\infty\le C_{\rm model}
                                       \exp(C_4\lambda_i/L_R)
\]
for the active eigenbasis, with \(C_4\) independent of the grouping. One may increase the fixed multiplier in \(L_R=\lceil C_5(q+1)\rceil\) arbitrarily before the last large cutoff is chosen. This improves the exponential rate and costs only polynomial factors in that cutoff, as in FMA. Given \(s_0>0\), take \(C_4/L_R<s_0/2\). Cauchy–Schwarz on the spectral expansion and the active count prove boundedness into \(L^\infty\) at the given \(s_0\). This verifies the second row of the table.

For four dimensions use [MD](mixed_device.md) with the row-radial placement of [TE, Section 4](mixed_two_escape.md), on the same active high space. The restriction is legitimate for the same reasons as in FMA. The full low spectrum is retained in the heat-density estimate. The angular masks act on the active high eigendirections, and the positive operator tuple is compressed there. The vectors in (FE7) for arbitrary low modes are their active high projections. For two observed inputs the entire product belongs to the chosen low-plus-active space. The high-index estimate of MD, \(\lambda_i\gtrsim R+\sqrt i\), holds with room to spare by the linear active count. The low cross-list size is still \(O(R^2)\), so the placement and the weighted localization of that construction apply unchanged. The fifth identity needs only the multiplication matrix compressed to the chosen space.

The individual eigenvector estimate in TE before applying the ambient Weyl count is \(\|U\phi_i\|_\infty\le C\exp(C'(1+i)^{3/4})\). By active counting this becomes \(C\exp(C''(1+\lambda_i)^{3/4})\). Thus the one fixed four-dimensional model has \(U e^{-sL}\) bounded into \(L^\infty\) for **every** \(s>0\). In particular it satisfies (RX1). This proves RX. \(\square\)

The distinction here is between two regularity requirements on the transported spectral directions. No extra measured slots, shorter physical times or prescribed correspondence have been used. The construction does not determine whether every smooth four-manifold can be fitted in three dimensions under the original unrestricted rank-two protocol.

### Finite diagnostic

I checked the shifted-frequency calculation in exact integer arithmetic for \(M=2,4,8\), taking one square of \(M^2\) distinct centers at each scale. The prescribed shifts had respectively \(64,1024,16384\) distinct positive-quadrant labels, with no collisions. Expanding all sixteen endpoint sign choices in the normalized cosine product and removing the common factor \(\epsilon e^{-N^{1/3}}\) gave Gram matrices \(16X I_X\) at \(X=4,16,64\). The available counts of full batches at those scales were \(6,264,16416\). The diagnostic checks the convolution, disjoint labels and normalization. The isometric realization and asymptotic lower bounds use the arguments above.
