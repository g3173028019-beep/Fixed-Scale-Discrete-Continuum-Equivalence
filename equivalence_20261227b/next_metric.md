# A point-embedding band with positive Weyl density and exact cubic minimum

**Theorem NM.** There is a Gevrey-32 Riemannian metric on \(S^2\times S^2\), with a complete finite band embedding the manifold, for which the number of distinct active pair energies through \(E\) satisfies
\[
       \#\{\lambda\le E:Z_\lambda\ne0\}
            \sim \dim\mathbf1_{[0,E]}(L)\mathcal H_2
            \sim \tfrac14\,\dim\mathbf1_{[0,E]}(L)L^2(Y)
            \asymp E^2 .                                         \tag{NM1}
\]
For **every** finite positive time list of rational rank two, the least separated Euclidean dimension through five mixed positive-gap observations is exactly **three**. The upper comparison uses the entire lattice \(a\mathbb Z^3\) at any prescribed \(a>0\), positive stationary masses, commuting reversible positive semidefinite steps, bounded jumps, every loop and nearest neighbor, a common positive floor on positive entries and finite-image observed labels. The lower bound allows unrestricted bounded representatives with complete cutoffs, without a commutation or entry-floor assumption.

Here \(Z_\lambda=\operatorname{span}\{\Pi_\lambda(uv):u,v\in V\}\) and \(\mathcal H_2=\bigoplus_\lambda Z_\lambda\), with \(V\) the full observed band including the unit. The proof gives the cubic upper bound on an entire class of products, including examples where the individual factors have very slowly decreasing square coefficients. It uses two moving orthogonal bases, one in each surface, and **one shared path** for the second generator. An adjustable last edge makes all terminal normalizations exactly equal. This preserves the full fifth multiplier on the tensor product, including its infinite-rank strips.

The metric construction below specifies a residual set in a fixed Gevrey Banach ball and a nested choice of one metric. It does not give a closed elementary formula for the individual conformal density. No relation between microscopic sites and smooth points is assumed.

## 1. The surface and its spectral properties

Write \(\mathbb S^2\) for the unit round sphere with metric \(g_0\), positive Laplacian \(L_0\) and round normalized measure \(d\sigma\). Use a positive even density \(r(\omega)=r(-\omega)\) and the surface metric \(r g_0\). Its positive Laplacian is
\[
                        L_r=r^{-1}L_0 .
\]
In the following local spectral arguments use \(r\,d\sigma\) without probability renormalization. Normalizing the measure at the end changes nonzero coefficients by fixed factors only. Let \(P_\ell\) be the round degree-\(\ell\) projection. Use the real Banach space of even functions with
\[
                  \|r\|_*=\sum_{\ell\ {\rm even}}
                       e^{\ell^{1/32}}\|P_\ell r\|_{2,\sigma}<\infty .
\]
Finite harmonic sums are dense. This topology embeds continuously in each fixed \(C^k\), and its members are Gevrey of order 32. Indeed an infinitesimal rotation preserves degree \(\ell\) and has \(L^2\) operator norm at most \(\ell+1\) for a unit rotation, by the round energy form. On that degree the pointwise norm is bounded by \(\sqrt{2\ell+1}\) times the \(L^2\) norm by rotational invariance of its projection kernel. In local analytic charts obtained by applying two successive rotations to a point, derivatives of order \(k\) on a harmonic obey the product bound \(\sqrt{2\ell+1}(\ell+1)^k\) times its \(L^2\) norm. Maximizing after multiplying by \(e^{-\ell^{1/32}}\) gives \(C^{k+1}(k!)^{32}\), as claimed.

In a sufficiently small neighborhood of 1 the first three positive levels, counted with multiplicity, are in \((1.9,2.1)\) and odd under the antipodal map. All further levels exceed \(5.6\). This follows by min–max and the invariant parity decomposition at the round metric. The span of the first three still embeds the sphere, since its projection of the three round coordinates varies in \(C^1\) and embeddings of a compact manifold are \(C^1\)-open. This last fact also follows by retaining local injectivity in finitely many coordinate charts and a positive separation off the corresponding neighborhood of the diagonal.

Take a nonempty small open ball \(\mathcal U\) there with the first three lines simple. To see existence, on an eigenspace of positive energy \(\lambda\), normalized using \(r\,d\sigma\), the first variation under addition of a density \(h\) is the symmetric form
\[
                     -\lambda\int h\,u_i u_j\,d\sigma .
\]
The formula follows from differentiating the round energy form with varying mass. It also follows by restricting the generalized eigenvalue equation to the varying isolated spectral cluster via its contour projection. In either parity space the splitting forms cannot all be scalar on a multiple eigenvalue. Otherwise density of even polynomials forces \(u_1u_2=0\) and \(u_1^2=u_2^2\) pointwise for two orthonormal vectors of that parity, impossible. Small polynomial perturbations successively split every finite list of clusters, retaining previously opened gaps. In particular simplicity of the even spectrum is residual in \(\mathcal U\).

We will take \(r\in\mathcal U\) with the following two properties for its normalized first eigenfunction \(f\).

1. Every even eigenvalue is simple in that parity space and \(f^2\) has nonzero projection on every even eigenline.
2. Set \(\alpha=1/6,\ \beta=1/3,\ \delta=1/16\), and for an integer \(N\) let
\[
 m_N=\lfloor N^\alpha\rfloor,\quad h_N=N^{2-\alpha}/10,\quad
 E_j=N^2+4j h_N,\quad I_j=(E_j-h_N,E_j+h_N),
                         \qquad 1\le j\le m_N .
\]
For arbitrarily large \(N\),
\[
                 \|\mathbf1_{I_j}(L_r)f^2\|_2>
                              e^{-2N^\delta}\qquad(1\le j\le m_N).
                                                                    \tag{NM2}
\]

### Nonvanishing in the even sector

Here is a direct two-dimensional argument in the specified Banach topology. Suppose that on an open set of simplicity the coefficient of an even positive line \(\phi\), of energy \(\mu\), vanishes identically. Write \(\lambda\) for the energy of \(f\). Define the reduced solutions in their respective parity spaces by
\[
         (L_r-\lambda)u=f\phi,\qquad (L_r-\mu)v=f^2,\qquad
                         u\perp f,\quad v\perp\phi .
\]
The sources are orthogonal to the named lines by the assumed identity. Differentiating \(\int r f^2\phi\,d\sigma=0\) in any even polynomial direction \(h\), and using the reduced equations to remove the eigenfunction derivatives, gives
\[
          \int hF\,d\sigma=0,\qquad
               F=f^2\phi+2\lambda f u+\mu\phi v .
\]
All summands are even, hence \(F=0\) throughout that open set.

On polynomials in \(z=(f,\phi,u,v)\) and the two energies define the derivation
\[
       Xf=\lambda f,\quad X\phi=\mu\phi,\quad
       Xu=\lambda u+f\phi,\quad Xv=\mu v+f^2,\quad
                            X\lambda=X\mu=0 .
\]
Every pointwise polynomial identity \(Q=0\) throughout that open set implies \(XQ=0\) there. Indeed the equation \(L_0 Q=0\) gives
\[
       r XQ=\sum_{a,b} Q_{ab}\langle dz_a,dz_b\rangle_{g_0}.
\]
At a fixed density, differentiate in \(h\). The map from \(h\) to each derivative \(\dot z_a\) is bounded from the even \(L^2(d\sigma)\) norm into \(H^2\) on the polynomial directions. To verify this, differentiating the eigen-equations gives right sides \(\dot\lambda r f+\lambda h f\) and \(\dot\mu r\phi+\mu h\phi\) for \(L_0-\lambda r,L_0-\mu r\). The energy derivatives are bounded linear functionals and normalization fixes the components in the simple lines. In the reduced equations the additional terms are products of fixed smooth factors with \(h,\dot f,\dot\phi\) and the energy derivatives. Differentiating the two orthogonality conditions again controls the kernel components. The fixed reduced resolvents and elliptic estimate give the asserted bounds. Differentiability in each smooth direction follows from isolated spectral projections and inversion on the orthogonal complements.

Consequently, except for \(hXQ\), every differentiated term defines a compact map from even \(L^2\) into \(L^2\), by compactness of \(H^2\) into \(H^1\). Even polynomials are dense, so multiplication by \(XQ\) on even \(L^2\) is compact. It must vanish, since otherwise disjoint normalized indicators on a patch where its modulus is bounded below, symmetrized over the antipodal pair of patches, contradict compactness. This proves the implication. Applying \((X-2\lambda)^2(X-2\mu)\) to \(F=0\) yields
\[
                              4\lambda^2\mu f^2\phi=0 .
\]
For instance \(X(fu)=2\lambda fu+f^2\phi\) and \(X(\phi v)=2\mu\phi v+f^2\phi\). The result contradicts nonvanishing on an open set, by unique continuation. Equivalently the neighborhood can be chosen so every first eigenfunction is \(C^1\)-close to a normalized round linear coordinate and has regular zeros. The zero sets of these coefficient tests are relatively closed on the corresponding open simplicity regions. Intersecting the open dense conditions over finite even prefixes proves property 1.

## 2. Small Gevrey perturbations with many square coefficients

We prove property 2 residually in the same ball. The proof uses the special surface conformal equation, so the perturbation need not be polynomially large. Work first at an even polynomial density \(r\in\mathcal U\), with first eigenfunction \(f\), and set \(A=|df|_{r g_0}^2\). There is a fixed patch, disjoint from its antipode, where \(A\) has a positive lower bound.

We use the estimate
\[
                   \|\mathbf1_{(N^2/2,\infty)}(L_r)A\|_2
                                          \le C e^{-cN}.           \tag{NM3}
\]
For clarity, analyticity here can be seen directly. If \(r\) is a polynomial of degree \(d_0\ge1\), the equation \(L_0 f=\lambda r f\) gives
\[
       \|P_{>\ell} f\|_{2,\sigma}
          \le C(1+\ell)^{-2}\|P_{>\ell-d_0} f\|_{2,\sigma}
\]
by the degree bound on products of spherical polynomials. Iterating gives faster than exponential degree decay. Round harmonics in the rotation charts above have complex extensions bounded by \(C\sqrt{2\ell+1}e^{C\ell}\) times their \(L^2\) norms on fixed small complex boxes, by the same rotation generator bound and the exponential series. Thus \(f\), and then \(A\), are analytic. The constant-density case is immediate. On finitely many nested analytic chart boxes, Cauchy estimates for \(k\) applications of \(L_r\), shrinking the box by a fixed total margin in \(k\) equal steps, give \(\|L_r^k A\|_2\le C(C k^2)^k\). Taking \(k\) a sufficiently small constant times \(N\) proves (NM3).

For the frequencies in (NM2), choose centers \(p_j\) along a short arc of the patch separated by \(\gtrsim N^{-\alpha}\). Choose unit tangent vectors \(e_j\) there, set \(b=\lceil N^{2\beta}\rceil\), and define
\[
   B_j(\omega)=\left(\frac{1+p_j\cdot\omega}{2}\right)^b,\qquad
   \xi_j(\omega)= e_j\cdot\omega,\qquad
   u_j=B_j\cos\!\big(\sqrt{E_j r(p_j)}\,\xi_j\big),\qquad
   W_j=N^\beta u_j .
\]
Let \(H_N\) be the sum of the \(u_j\)'s and their antipodal translates, replacing each cosine by its Taylor polynomial of degree \(\lceil C_0N\rceil\) with \(C_0\) sufficiently large. This replacement has error \(O(e^{-cN})\) in every fixed derivative norm, by the factorial remainder bound and the \(O(N)\) arguments. The antipodally paired sum is an even polynomial of degree \(O(N)\). Put
\[
               \varepsilon=e^{-N^\delta},\qquad r'=r+\varepsilon H_N .
\]
Its displacement tends to zero in the stated Banach norm, since the number of degrees is \(O(N)\), \(\|H_N\|_\infty=O(1)\), and \(1/32<\delta\).

The following bounds are uniform in \(j\), with \(L'=L_{r'}\):
\[
 \begin{split}
   &\|W_j\|_{2,r'}\asymp1,\qquad
       \|(L'-E_j)W_j\|_{2,r'}\le C N^{2-\beta},\\
   &\|H_N\|_{2,r'}\le C N^{\alpha/2-\beta},\qquad
      \langle W_j,(H_N/r) A\rangle_{r'}\ge c N^{-\beta}.
 \end{split}                                                       \tag{NM4}
\]
Here the subscripts denote the weighted measures. To check them, at round distance \(t\) from \(p_j\), \(B_j=\cos^{2b}(t/2)\le e^{-c b t^2}\). Its first and second derivatives satisfy bounds \(C_h b^{h/2}e^{-c' b t^2}\), \(h=1,2\), by differentiation. Apart from an exponentially small error in \(N^{2(\beta-\alpha)}\), the distinct bumps are disjoint, by restricting to balls of a small fixed multiple of \(N^{-\alpha}\). This gives the supremum and sum estimates. In tangent projection coordinates scaled by \(N^\beta\), the bumps converge locally to \(e^{-|z|^2/4}\) and the phases are linear functions with frequencies comparable to \(N^{1-\beta}\). The integral with the squared cosine tends to half the corresponding Gaussian integral, by one integration by parts on bounded subboxes followed by the Gaussian tail bound. This proves the lower estimates, using positivity of \(A\) on the patch. For the differential estimate the principal factor at the center agrees with \(E_j\), since \(|d\xi_j|_{g_0}^2=1-\xi_j^2\). Across the packet its variation costs \(O(N^2(N^{-\beta}+\varepsilon))\) in normalized \(L^2\). The differentiated bump and lower-order terms cost \(O(N^{1+\beta}+N^{2\beta}+N)\), which suffices as \(\beta=1/3\).

Writing \(\Pi'_j=\mathbf1_{I_j}(L')\), the first line of (NM4) gives \(\|(I-\Pi'_j)W_j\|\le C N^{\alpha-\beta}\). Its product with the bound for \(\|(H_N/r) A\|\) is \(O(N^{3\alpha/2-2\beta})=o(N^{-\beta})\). Thus
\[
                         \|\Pi'_j (H_N/r) A\|\ge c N^{-\beta}.      \tag{NM5}
\]

To control the moving spectrum on the unperturbed signal, split \(A=A_{\rm lo}+A_{\rm hi}\) at \(N^2/2\) for \(L_r\). The high term satisfies (NM3). For the low term use
\[
 \Pi'_j A_{\rm lo}
       =\int_0^\infty e^{-tL'}\Pi'_j (L'-L_r)e^{tL_r}A_{\rm lo}\,dt .
\]
This follows by differentiating the product with \(\Pi'_j\) between the semigroups, whose ranges here have separated energies. Since \(L'-L_r=-(\varepsilon H_N/r')L_r\), the integrand has norm at most \(C\varepsilon e^{-tN^2/2}\|L_r A\|\). Thus \(\|\Pi'_j A\|\le C\varepsilon/N^2+C e^{-cN}\).

Let \(f'\) denote the first eigenfunction at \(r'\), signs matched. The min–max bound gives energy change \(O(\varepsilon)\), and
\(\|f'-f\|_{H^2}=O(\varepsilon)\) by the fixed reduced resolvent of \(L_0-\lambda r\), applied to the perturbed equation and using normalization. The \(C^2\) norms stay bounded by convergence of \(r'\) in the smooth topology and elliptic estimates. Hence \(\||df'|_{r g_0}^2-A\|_{H^1}=O(\varepsilon)\). Expanding the conformal factor,
\[
       |df'|_{r' g_0}^2
          = A-\varepsilon (H_N/r) A + R_N,\qquad
                   \|\Pi'_j R_N\|\le C(\varepsilon/N+\varepsilon^2).
\]
Indeed the unmultiplied difference of the two gradient squares is \(O(\varepsilon)\) in \(H^1\) and gains \(1/N\) in the high projection by the energy form. The remaining products are \(O(\varepsilon^2)\) in \(L^2\). Combining with (NM5) gives \(\|\Pi'_j |df'|_{r'g_0}^2\|\ge c\varepsilon N^{-\beta}\). The identity
\[
                  (L'-2\lambda') (f')^2=-2|df'|_{r'g_0}^2
\]
now gives \(\|\Pi'_j (f')^2\|\ge c\varepsilon N^{-2-\beta}>e^{-2N^\delta}\) simultaneously for every \(j\) for sufficiently large \(N\).

These strict tests are open by restricting, if necessary, to closed subintervals of the \(I_j\)'s with endpoints off the spectrum. The union over \(N\ge N_0\) is dense for every \(N_0\) by the dense polynomial backgrounds just used. This proves property 2 by countable intersection, simultaneously with property 1. Returning to probability normalization can be done throughout the argument, or by allowing the harmless factor in the lower bound, since \(c\varepsilon N^{-2-\beta}\) beats \(2e^{-2N^\delta}\) for large \(N\).

## 3. The four-dimensional metric and the measured space

Fix one \(r\) satisfying both properties and take two copies of this sphere with metrics \(r g_0\) and \(s^{-1} r g_0\). Choose \(s\in(0.99,1.01)\) so that all sums of an even-sector energy or one of the three odd energies in the first factor and \(s\) times such an energy in the second are distinct for distinct pairs. This excludes only countably many points since these individual lists are simple. If a single specification by nested choices is desired, enumerate the open dense finite-prefix and window conditions above. In a fixed enumeration of rational-polynomial-center balls with rational radii, choose successively the first ball of radius less than \(2^{-j}\) whose closure lies inside the preceding ball and the \(j\)-th open condition. Their unique limiting density works. Use the same nested rational-interval rule for \(s\) avoiding successive forbidden values. These are existence specifications and do not require an algorithm for certifying containment of balls.

Use cutoff \(\Lambda=5\). The full observed band is exactly
\[
             V=V_1\otimes V_2,\qquad
             V_a=\operatorname{span}\{1,f_{a,1},f_{a,2},f_{a,3}\},
\]
where the three nonconstants are the odd first cluster in that sphere. Indeed all sums of first energies are below five, and every higher single-factor level is above five. The band embeds the product by the two single-factor triples. Write \(U_a^{\rm odd}\) for each three-dimensional odd space and \(E_a\) for all even functions. The single-factor pair spaces are
\[
                    H_a=E_a\oplus U_a^{\rm odd}.
\]
Products of two odd functions are even, products with the unit recover the odd triple, and property 1 gives every even eigenline by positive heat powers of the first square. Thus the product pair space is \(H_1\otimes H_2\), since all products of single-factor pairs are themselves observed pairs and the sum energies separate the occupied tensor lines. The even sector on each sphere is the quotient surface \(\mathbb{RP}^2\), with half the Weyl coefficient of the sphere. The full even-even sector is therefore the function space of the product of those two quotient surfaces, with one quarter of the ambient four-dimensional Weyl coefficient. The remaining finite-by-even strips cost \(O(E)\) lines. This proves (NM1).

For any observed odd letter \(f_{a,p}\), let \(T_{a,p}\) denote its multiplication compressed to \(H_a\). With \(h_{a,pq}=f_{a,p} f_{a,q}\) and \(|u\rangle\langle v|\) the map \(x\mapsto u\langle v,x\rangle\), parity gives
\[
                 T_{a,p}=\sum_{q=1}^3
                 (|h_{a,pq}\rangle\langle f_{a,q}|
                    +|f_{a,q}\rangle\langle h_{a,pq}|).          \tag{NM6}
\]
The observed product multipliers on the pair space are \(T_{1,p}\otimes I\), \(I\otimes T_{2,q}\) and \(T_{1,p}\otimes T_{2,q}\). In particular some have infinite rank. The proof below does not treat the two first families as finite-rank corrections.

## 4. The unrestricted lower bound

Consider a comparison with quadratic growth about one center, as would hold on a separated planar set with bounded jumps. Write \(U\) for the pair isometry of [FM §2](five_mixed_lower.md), \(g=U(f\otimes1)\) for the bounded representative, and \(K_t=e^{-tL}\). All mixed through-five data give \(P_tU=UK_t\) and \(U^*M_g U=T_{1,1}\otimes I\) on the pair space. For \(D\ge1\) write \(E_D\) for the span of \(U^*\) applied to site coordinate vectors within graph distance \(D\) of the center. Then \(K_t E_D\subseteq E_{D+1}\) for each listed time.

Fix any \(\ell\) distinct real orthonormal even eigenfunctions \(\psi_1,\ldots,\psi_\ell\) in the second factor and take the inputs \(v_i=f\otimes\psi_i\). Write \(V'\) for their span. For every fixed input the image \(Uv_i\) has exponentially small exterior \(L^2\) tail. Here is the argument from [RX §5](focus_rank_metric_example.md). The input is a nonzero scalar multiple of the energy projection of an observed pair, since \(f\otimes f_{2,1}^2\) is such a product and the active sums are distinct. If \(b>0\) is the isolated multiplier of that input at one listed step and \(a\ne0\) the pair coefficient, apply the polynomial
\[
                 \frac{z}{ab}\left(1-\frac{(z-b)^2}{4}\right)^j
\]
to the bounded observed product at that step. The zero constant term identifies its image with the corresponding smooth filter transported by \(U\). Its \(L^2\) error is exponentially small in \(j\) by spectral isolation, while its supremum grows at most exponentially in \(j\) by stochasticity. Stationary mass outside the support ball decays exponentially in \(D\) by the lazy contraction from the full cutoff. Taking \(j\) a small fixed multiple of \(D\) proves the tail bound. Consequently
\[
 Y_D=U^*\mathbf1_{B_D} M_gU|_{V'},\qquad
       \|Y_D-(T_{1,1}\otimes I)|_{V'}\|\le C_\ell e^{-c_\ell D}.
\]
The true image of \(f\otimes\psi_i\) is exactly \(f^2\otimes\psi_i\). Projecting the output to the first-factor interval \(I_j\) of (NM2) and the chosen second-factor span therefore gives a scaled isometry on \(V'\), with scale \(h_j'=\|\mathbf1_{I_j}(L_r)f^2\|\). The corresponding sets of total output energies are disjoint and ordered for large \(N\) because the second-factor energy shifts are fixed and the first-factor gaps diverge.

Take \(D=\lfloor N^{1/14}\rfloor\) along (NM2). Then \(C_\ell e^{-c_\ell D}=o(e^{-2N^{1/16}})\) and \(J=\binom{D+2}{2}=o(m_N)\). Hence the tested maps of \(Y_D\) have all singular values between \(h_j'/2\) and \(2h_j'\). For two rationally independent times \(t_1,t_2\), the \(J\) translates of each of the \(\ell\) columns lie in \(E_{2D}\). Choose \(\ell\) fixed so large that \(\ell J>|B_{2D}|\) for every sufficiently large \(D\), using quadratic growth. A dependence gives a nonzero vector exponential polynomial
\[
       p(\lambda)=\sum_{i+j\le D} c_{ij}e^{-(i t_1+j t_2)\lambda},
          \qquad c_{ij}\in V',\quad \Pi_\lambda Y_D p(\lambda)=0
\]
at every active energy, with \(i,j\ge0\). Its direction at nonzero samples has total variation at most \(\pi(J-1)\) and at most \(J-1\) energies are zeros. Indeed scalar testing against a standard Gaussian vector gives at most \(J-1\) sign changes by Rolle's theorem, with expected changes equal to the sum of successive angles divided by \(\pi\). This is [RT §2](focus_rank_metric.md). One of the \(m_N\) ordered tests therefore has no zero and variation \(o(1)\). In that test take the first unit direction as input, subtract the direction at each output energy and telescope. Each increment is acted on by a terminal subset of the projected output map, of norm at most \(2h_j'\), so the output norm is \(o(h_j')\), a contradiction. This proves the lower bound without any regularity of the unobserved representatives.

## 5. Two moving bases and one common terminal factor

Use two positive generators \(\tau_1,\tau_2\) for the finite time list by [FMU §1](five_mixed_upper.md). We give an upper construction using only the two-surface spectral structure of §3. In each factor enumerate the active eigenbasis from index 1, including the unit, by increasing energy. Write \(D_a\) for the first-generator heat in factor \(a\). Use a large cutoff \(R\) and retain as low all ambient eigenvectors in each factor with \(1+\lambda<R\). The low space on the product is the tensor product of the two ambient low spaces. All omitted eigenvectors have total energy at least \(R-1\). In the active part denote the low prefix lengths by \(n_a=O(R)\). The high space \(H\) consists of active pairs \((i,j)\) outside the rectangle \(i\le n_1,\ j\le n_2\). Their total energies satisfy
\[
                           \lambda_{ij}\ge c(R+i+j)               \tag{NM7}
\]
for a constant independent of \(R\), by linear spectral counting in each factor.

### Moving coordinates

On each active factor keep the low prefix unchanged. On its high part there are orthogonal coordinates \(O_{a,v}\) at layers \(v\ge0\) with the following properties, with constants independent of \(R\).

* Each \(O_{a,0} h_{a,pq}\) is supported through \(n_a+C\).
* A successive change has row displacement at most one. The transformed \(D_a\) has bandwidth at most \(C\) at every layer.
* The column of the global factor index \(i\) is supported through \(C i+v\), and equals the coordinate at \(i\) permanently when \(v\ge C i\).

These follow from the moving-basis argument of [FMU §5](five_mixed_upper.md) with constant terminal factors. In detail, modulo finite spectral support the module generated by the finite list \(h_{a,pq}\) over the polynomial ring in \(D_a\) is torsion-free, since any nonzero polynomial kills only finitely many distinct heat eigenvalues. It has a finite free basis. Choose lifts \(w_1,\ldots,w_b\) as polynomial combinations of the list. Above a sufficiently large cutoff each projected \(h_{a,pq}\) is a fixed polynomial combination of the projected lifts. No nonzero polynomial combination of the projected lifts has finite support. Orthogonalize the list with blocks
\[
          D_a^{s-1} w_1,\ldots,D_a^{s-1}w_b,\quad e_s^{\rm high}
                                \qquad(s\ge1)
\]
on the high part, projecting the lifts there. This is independent with dense span. At each layer swap every adjacent ordinary item followed by an eigenvector item. These disjoint swaps give adjacent orthogonal changes. After \(v\) layers the \(s\)-th eigenvector item lies at position \(\max(s,(b+1)s-v)\). Heat sends an ordinary item \(b\) places ahead in the ordinary subsequence, at most \(b+1\) places in the full ordered list after the initial segment of isolated eigenvectors. This gives the uniform bandwidth by symmetry. The case of a zero module uses the eigenbasis alone.

At depth \(v\) use \(O_v=O_{1,v}\otimes O_{2,v}\). It preserves the high space since each factor preserves the low prefix. The first-generator heat on the transformed product is banded in both row indices. Each successive frame change also has bounded displacements in both coordinates.

### A last-edge adjustment

For each high pair \(I=(i,j)\) assign a path of length \(l=l_I=C_0(i+j+1)\) with fixed integer \(C_0\) large enough that the column is already isolated at layer \(l-1\). On this path the first motion is scalar \(e^{-\tau_1\lambda_I}\). For the second motion use \(\eta=e^{-\min(\tau_1,\tau_2)R/4}\) times the form
\[
         \sum_{v=1}^l (x_v-b_vx_{v-1})^2+d_I x_l^2 .
\]
We require eigenvalue \(e^{-\tau_2\lambda_I}\) with a normalized vector whose initial entry is the **same constant** \(F\) for every pair. Choose
\[
  p_0=1,\qquad p_v=\epsilon_0 e^{-\zeta v}\ (v\ge1),\qquad
                   S=\sum_{v\ge0}p_v^2,\qquad F=S^{-1/2}.
\]
Take \(\zeta>0\) sufficiently small, then \(\epsilon_0>0\) small enough that \(S\le1+\delta_0\) for any required fixed margin \(\delta_0>0\). Put \(\vartheta=e^{-\tau_2\lambda_I}/\eta\). By (NM7) we may arrange, uniformly in \(I\) for all sufficiently large \(R\),
\[
                      l\,\vartheta\,p_l^{-4}
                                   \le C e^{-c'(R+i+j)} .        \tag{NM8}
\]
Use \(b_v=p_v/p_{v-1}\) for \(v<l\). With \(y_0=1\) compute \(x_v=p_v y_v\) through \(v=l-1\) by
\[
       p_{v+1}^2(y_v-y_{v+1})
                          =\vartheta\sum_{u=0}^v p_u^2 y_u .
\]
As in FMU the total drop is at most \(S l\vartheta p_l^{-2}\), which keeps all \(y_v\) between \(1/2\) and one. Now write
\[
        r_*=S-\sum_{u<l}p_u^2 y_u^2,\qquad
        b_*=\vartheta\sum_{u<l}p_u^2 y_u .
\]
The missing tail gives \(r_*\ge p_l^2\) and (NM8) gives \(r_*\le C p_l^2\). There is a unique positive \(p'_l\) satisfying
\[
                p'_l y_{l-1}-b_*/p'_l=\sqrt{r_*}.
\]
Indeed the left side is strictly increasing from minus infinity to infinity. The bounds just proved and \(b_*\le S\vartheta\) give \(p_l\le p'_l\le C p_l\). Set \(b_l=p'_l/p_{l-1}\), \(y_l=y_{l-1}-b_* /(p'_l)^2\), \(x_l=p'_l y_l\), and
\[
                       d_I=\vartheta+y_{l-1}/y_l-1 .
\]
This completes the recurrence, gives \(0\le d_I\le1\) for large \(R\), and makes the squared norm exactly \(S\). The coefficients \(b_l\) are uniformly bounded, so the full second motion is positive semidefinite with norm \(O(\eta)\). Both motions commute on the entire path space. After normalization the terminal coefficient is \(F\), the same on **all** high pairs.

Use the direct sum embedding of the high coordinates by these normalized path vectors. Change the rows at depth \(v\) by \(O_v\) on the indices with \(l_I\ge v\). The absent columns are already isolated and their coordinate slots are fixed, so this is a unitary change onto the same surviving row set. Denote the resulting isometry by \(Q\). The first motion is the restriction of the banded product heat in this layer. In the second motion the exceptional diagonal at the penultimate coordinate and the exceptional last edge occur only on columns isolated at both ends of the edge. The other continuing coefficients are common and give the successive frame change across depths. Ended columns were isolated before removal. Thus both motions have bounded displacements in the raw indices \((u_1,u_2,v)\), commute, intertwine the desired high heats and have norms exponentially small in \(R\).

## 6. Cell placement, exact compression and completion

For an observed nonconstant product-basis letter \(b\), write \(A^b\) for its compression to \(H_1\otimes H_2\), \(A_H^b\) for the high block. For any active low basis vector \(u\), let \(z_{b,u}=\Pi_H A^b u\). Give inactive low inputs zero prescribed vector. Then
\[
   \|z_{b,u}\|\le C_M R^{-M}\quad(M>0),\qquad
       O_0 z_{b,u}\text{ is supported in }
                  [1,n_1+C]\times[1,n_2+C] .                    \tag{NM9}
\]
Indeed by (NM6), on an even input a nonconstant factor sends the input into the odd triple, and on an odd input it produces a fixed smooth product. The unit factor preserves its low input. Every high component therefore uses at least one tail of one of the fixed smooth products, proving both assertions. This is why the rectangular cutoff needs no primary taper.

Use ordinary cubes in the three indices, of side \(L_R=\lceil C_5 R\rceil\), with zero-based coordinates \((u_1-1,u_2-1,v)\), and take their integer cube indices as cell addresses in \(\mathbb Z^3\), translating one step along the first axis to avoid the root. Take \(C_5\) large enough to contain the two initial prefixes in the first tile and to accommodate all displacements. A cell has at most \(L_R^3\) slots. For the vectors (NM9) the leading part of a depth slice is
\[
                  F p_v O_v z_{b,u}
\]
restricted to the surviving rows. Its norm is at most \(p_v\|z_{b,u}\|\) and its support in each row coordinate is bounded by \(C R+v\), by the frame displacements. The error in the normalized scalar profile is bounded by \(C e^{-c'(i+j)}\) on each surviving column \((i,j)\), including at the last depth by \(p'_l=O(p_l)\). Any contributing column satisfies \(v\le C_0(i+j+1)\) and \(u_a\le C i_a+v\) for \(i_1=i,\ i_2=j\). Row norm at most one therefore bounds the error at a slot by
\[
                C e^{-c''\max(u_1,u_2,v)}\|z_{b,u}\| .
\]
The factor \(\pi_x^{-1/2}\) from [FE §2](five_max.md) is at most \(C\exp(C'\max(u_1,u_2,v)/L_R)\). These bounds and (NM9) give (FE14) after a polynomial cell loss. Constants are independent of \(R\).

At depth zero \(Q=F O_0\) on that slice. On the terminal slots put the tuple
\[
                        S O_0 A_H^b O_0^* ,
\]
and put zero on every other slot. Each tuple acts within individual cells. Indeed each transformed \(T_{a,p}\) is supported on its initial prefix by (NM6) and the first property of the moving coordinates. In \(T_{1,p}\otimes I\) only the first coordinate can change, within that prefix, while the second stays fixed. The other single-factor and product letters obey the same placement rule. Cutting to the high space just removes the low rectangle of slots. Thus the full compression under \(Q\) is exactly \(A_H^b\) since \(SF^2=1\).

We give the positivity details because this tuple need not commute from letter to letter. Fix the constants of FE §§2, 7–8 for the full product band and the two generator times, using their common positive heat-density minimum. Let \(\mathcal C\) be the convex hull of the vector of observed nonconstant labels on the manifold. Choose the fixed finite alphabet inside \((1+\delta/4)\mathcal C\) containing \(\mathcal C\) in its convex hull as in FE, with \(0<\delta<1/8\) there. Express the genuine tuple pointwise by measurable barycentric coordinates, then compress these multiplication effects to the active high space, conjugate by \(O_0\), and compress to each terminal cell separately. These effects remain positive and sum to the identity in each cell. Their common alphabet is scaled by \(S\), still inside \((1+2\delta)\mathcal C\) by taking \(\delta_0\) small enough in §5. Include zero for the interior slots. This gives the positive representation (RD4) of [RD §6](focus_rank_dilation.md) cellwise. The effects themselves need not preserve cells before this last compression. The tuple they represent does preserve cells.

Apply the low-label construction in FE §§7–8 using **all** low ambient rectangle modes, with the full low third tensor and no primary slots. Use the secondary conditional matrices of RD §6 with
\[
                    d_{b,u,x}=(Qz_{b,u})_x/\sqrt{\pi_x}
\]
on the nonroot cells. At the root use just the low law and zero extra motion. For observed \(b,u\) these coefficients are symmetric and describe the whole high component of the actual smooth product. The low component of that product lies in the active rectangle. By (FE14) and polynomially many low indices the covariance correction is within the fixed positive margin. Thus (FE16) holds simultaneously for all measured letters, and the common product outcome law still gives bounded finite-image low labels.

On means and low coefficients take the same mean motion and its heat-scaled versions as in FE. The low heat-density approximation remains valid for the rectangle, since the omitted ambient energies are all at least \(R-1\). The primary slots are absent and all high motions have exponentially small norms with polynomial label costs. The FE entry estimate therefore gives positivity and a common probability floor at one sufficiently large \(R\). The full cutoff follows from the strict mean-complement bound, the unobserved low multipliers and the high norm bounds. The common isometry on the active space sends each active low input to its low label and each high input through the extra labels with coefficients \(Q\). By (FE16) the compression of each multiplier is correct on low-high entries, by the terminal tuple it is correct on high-high entries, and the low third tensor gives the low-low entries. The observed pair-product discrepancy lies in the common kernel of the generators since its full mean, low and extra coefficients agree. Thus all mixed five-letter words match by propagating the two outer pairs and testing at the middle multiplier. Composing the generators and using the full-lattice outcome placement of FE §8 proves the upper assertion, and completes NM. \(\square\)

## 7. Separation from the previous cubic criteria

The linear active-count test [FMA](five_mixed_active.md) fails by (NM1). The rearranged exponential test [TS](mixed_two_sparse.md) fails as well. At any fixed sufficiently large low cutoff, the multiplier column from the observed input \(f\otimes1\) under the same letter is \(f^2\otimes1\). In each window of (NM2) some even output line has coefficient at least \(cN^{-1}e^{-2N^{1/16}}\) by the surface Weyl count. With scalar threshold \(e^{-u}\) for \(u=3N^{1/16}\), the count is therefore at least \(\lfloor N^{1/6}\rfloor\) along an unbounded sequence, superlinear in \(u\). This does not decide the different joint test of SP, which restricts the energy at the same time.

Even the finite-offset plus bounded shell defect condition [FU](focus_rank_upper_fibres.md) fails. Suppose the offset widths are bounded by \(C_\Delta\). Fix one even eigenfunction \(\phi\) in the first sphere with energy \(\mu\) such that \(\mu-\lambda(f)>C_\Delta+1\). Its square coefficient \(\langle\phi,f^2\rangle\) is nonzero. Given any integer \(b\), for all sufficiently large dyadic \(E\) choose \(b\) even lines \(\psi_i\) of the second surface in \([5E/4,7E/4]\) with energies separated by more than \(\mu-\lambda(f)+C_\Delta+1\). To do so take \(b\) disjoint intervals of fixed positive relative length with relative gaps inside this range and use the even Weyl law. All \(b\) tested input lines \(f\otimes\psi_i\) and output lines \(\phi\otimes\psi_i\) are in the same base-energy shell regardless of the bounded offsets. Simplicity on the active space fixes every line. Every tested input-output energy difference has modulus greater than \(C_\Delta\), so the block-diagonal part of FU vanishes on this rectangle. The true matrix for \(f\otimes1\) on the rectangle is \(\langle\phi,f^2\rangle I_b\). Its defect rank is at least \(b\), contradicting a fixed shell bound. Taking no background also rules out the original bounded shell rank condition [RD](focus_rank_dilation.md).

### Scope

The mechanism uses a finite-rank compression in each factor separately, despite a positive density of active tensor lines and unbounded ranks of the product multiplier strips. The scalar square in the whole manifold need not be cyclic on the ambient space. The result supplies a positive-density example with unrestricted cubic minimum and an embedding complete band. It does not assert this minimum for arbitrary four-dimensional metrics.
