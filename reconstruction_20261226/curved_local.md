# A local finite family that forces a curved four-dimensional metric

26 December 2026 · A fixed spatial step, a fixed time step, and a complete low-frequency band

Choose a length \(a>0\) and any **one** integer \(N\ge64\). There are \(N^4\) equally weighted sites. The transition has at most 50 other sites in each row. Its displacements in the product grid are at most \(4a\). The elapsed time is \(\tau=a^2/4\), independent of \(N\). The rule uses a small positive periodic modulation on one cycle, rational functions of local weights and a nearest-neighbor average. It needs no target spectrum, continuum metric or projection kernel.

**Result.** The entire 27-dimensional slow spectral space with its restricted transition and its second and fourth norms agrees exactly with a whole heat cutoff of a curved four-torus. Among all smooth closed connected Riemannian realizations these data force dimension at least four and negative Ricci curvature somewhere. In dimension four there is exactly one free real metric parameter up to isometry. One further scalar, the absolute stationary covariance of two sine increments over a single step, fixes that parameter and gives a unique smooth four-dimensional realization up to isometry.

In the recovered geometry the sites are separated by more than \(1.5a\), every point is within \(3a\) of a site, and all jumps are shorter than \(6a\). The shortest retained wavelength, measured by \(2\pi/\sqrt{\lambda_{\max}}\), exceeds \(1.4Na\). Every assertion is for finite \(N\). The fourth-order statistic at one delay is a specific addition to the static norms. A second independent delayed statistic distinguishes the finite chain from every one of the smooth realizations.

## 1. Finite input

Use the product of four cycles \((\mathbb Z/N)^4\) with nearest-neighbor axis edges of length \(a\). Call the four indices \(i,j,k,l\) and their step directions \(x,y,z,w\). Write \(C\) for nearest-neighbor averaging on the first cycle. Set

\[
 s=\tfrac18,\quad X=\tfrac12,\quad Y=\tfrac34,\quad Z=\tfrac54,\quad W=\tfrac98,
 \quad u=sX,\quad \epsilon=\tfrac1{16},\quad q_*=\tfrac3{25}.
\]

Give the first cycle a layer weight \(\psi_i=1+\epsilon\cos(2\pi i/N)\). Equivalently this modulation is the first cosine of the cycle with a chosen maximum and amplitude. Form

\[
 \bar\psi=(1-s(Z-Y))\psi+s(Z-Y)C\psi,\qquad
 B_i=\tfrac15+\tfrac X2\,\frac{\bar\psi_i-1}{\psi_i},\qquad
 b_i^0=\frac{B_i-uY}{1-u}.
 \tag{1}
\]

The transition before its final correlation adjustment has the following rule. Each listed hop is equally likely in its two orientations. For a \(y-z\) hop the two nonzero coordinate steps have opposite signs.

1. With probability \(u\) move one step in \(x\). In this case additionally choose a \(y-z\) hop with probability \(sY\), a \(z\) hop with probability \(s(Z-Y)\), and otherwise neither. The orientation is independent of the \(x\) sign.
2. With probability \(1-u\) keep \(i\) fixed. In this case choose a \(y-z\) hop with probability \(s b_i^0\), a \(y\) hop with probability \(s(Y-b_i^0)\), a \(z\) hop with probability \(s(Z-b_i^0)\), and otherwise none.
3. Independently of these choices, hop in \(w\) with probability \(sW\).

Finally in each row adjust the four displacements with only \(z,w\) moving. Add \(s q_*/4\) to each probability with equal signs and subtract \(s q_*/4\) from each with opposite signs. Denote the resulting transition by \(P\). Equivalently the adjustment is

\[
 \tfrac{s q_*}{4}(T_z-T_z^{-1})(T_w-T_w^{-1}),
 \tag{2}
\]

where \(T_j\) shifts by one in its indicated direction. This changes no single-coordinate marginal.

The constants in (1) give \(0.183<B_i<0.215\) and \(0.145<b_i^0<0.180\). Indeed \(C\) acts on the modulation by the cosine of the grid angle, and \(-1/15\le(\psi_i-1)/\psi_i\le1/17\). The initial probability of each displacement from which mass is removed in (2) is

\[
 (1-u)s^2(Z-b_i^0)W/4 > s q_*/4 .
\]

All entries are nonnegative, and the adjustment preserves row sums. Symmetry holds on moving layers because their rule is layer independent, and within layers because displacements come in opposite pairs. Every axis edge occurs. The diagonal is at least \((1-u)(1-s(Y+Z))(1-sW)>1/2\), so the spectrum is strictly positive. The row support has size at most \((7+2\cdot5)3=51\). A jump changes at most four coordinates by one.

## 2. The complete finite cutoff

Define

\[
 \theta=2\pi/N,\quad\delta=1-\cos\theta,\quad
 t=s\delta,\quad C_0=8/5,\quad K_0=77/40 .
\]

The threshold for the transition is \(1-tK_0\), inclusive. For a parameter \(v\) write

\[
 m_v=1-tv,\qquad \widehat v=-t^{-1}\log m_v .
\]

The following notation uses the phases \(x=\theta i,\ y=\theta j,\ z=\theta k,\ w=\theta l\) to diagonalize the input. Write \(e_x=e^{ix}\), with the same convention for other subscripts. Put \(\psi(x)=1+\epsilon\cos x\). The complete band consists of the following functions and their conjugates.

| Representatives | Multiplier | Real dimension including conjugates |
|---|---|---:|
| \(1\) | \(1\) | 1 |
| \(e_x,e_y,e_z,e_w\) | \(m_X,m_Y,m_Z,m_W\) respectively | 8 |
| \(e_{x+y},e_{x-y},e_{x+z},e_{x-z},e_{x+w},e_{x-w}\) | \(m_Xm_Y,m_Xm_Z,m_Xm_W\) for the three pairs | 12 |
| \(e_{y+w},e_{y-w}\) | \(m_Ym_W\) | 4 |
| \(\psi(x)e_{y+z}\) | \(m_{C_0}\) | 2 |

**Proof.** Split into Fourier sectors of the last three cycles with indices \(k_y,k_z,k_w\). Write \(\delta_j=1-\cos(j\theta)\), \(D_j=\delta_j/\delta\) and \(L_x=(I-C)/\delta\). Then \(D_0=0\), \(D_{\pm1}=1\) and \(D_j>3.99\) for every other residue, since \(D_2=2+2\cos\theta>3.99\) for \(N\ge64\). In this section all inequalities are strict where needed. We have \(0<t<1/1600\) and \(0<\delta<1/200\).

Let \(P_{xyz}\) denote the update before the independent \(w\) step and the adjustment. On a \(y,z\) sector define

\[
 \gamma=1-s\big(Y\delta_{k_y-k_z}+(Z-Y)\delta_{k_z}\big).
\]

By the two conditional rules,

\[
 \begin{split}
 H_{yz}:=\frac{I-P_{xyz}}{t}
 &=X\gamma L_x+V_{yz}(i),\\
 V_{yz}(i)&=(Y-B_i)D_{k_y}+(Z-B_i)D_{k_z}+B_i D_{k_y-k_z}.
 \end{split}
 \tag{3}
\]

Here \(\gamma\ge1-2sZ>0\). On adding the \(w\) step and (2), \((I-P)/t\) becomes

\[
 (1-sW\delta_{k_w})H_{yz}
  +W D_{k_w}
  +q_*\frac{\sin(k_z\theta)\sin(k_w\theta)}{\delta}.
 \tag{4}
\]

First set \(k_w=0\). If either \(y,z\) index lies outside \(0,\pm1\), the potential alone exceeds \((Y-0.215)3.99>K_0\). Opposite unit indices have potential \(Y+Z+B_i(D_2-2)>K_0\). For equal unit indices \(\gamma=1-t(Z-Y)\) and

\[
 V_{yz}=C_0-X\gamma\frac{\psi-1}{\psi}.
\]

This follows directly from (1). Since \(L_x\psi=\psi-1\), the vector \(\psi\) has eigenvalue \(C_0\). The second eigenvalue is at least \(\min V_{yz}+X\gamma>K_0\) by the variational principle and the first positive eigenvalue of \(L_x\). This proves precisely one retained layer profile for each equal-sign sector. For an individual unit \(y\) or \(z\) index, the potential is \(Y\) or \(Z\) and \(\gamma=m_Y\) or \(m_Z\). Thus these and the zero sector have exactly the \(x\) frequencies \(0,\pm1\) retained, with the stated multipliers.

If \(k_w\ne0\) and \(k_z=0\), the independent \(w\) multiplier suffices to check the table. A \(w\) frequency other than \(\pm1\) is already below threshold. A unit \(w\) can accompany the constant or an individual unit \(x\) or \(y\) mode, while \(m_Xm_Ym_W<1-tK_0\). If both \(k_z,k_w\ne0\), the last term of (4) is bounded in absolute value by \(q_*(D_{k_z}+D_{k_w})\) using \(\sin^2\alpha\le2(1-\cos\alpha)\). For a nonunit \(w\) the coefficient of \(D_{k_z}\) after this bound remains positive by \((1-2sW)(Z-0.215)>q_*\), and \((W-q_*)3.99>K_0\). For unit \(w\) and zero \(y\) index, \(V_{yz}=Z D_{k_z}\) and (4) is at least \((1-tW)Z+W-2q_*>K_0\). For unit \(w\) and nonzero \(y\) index, (4) is bounded below by

\[
 (1-tW)(Y-0.215)+\big((1-tW)(Z-0.215)-q_*\big)D_{k_z}+W-q_*>K_0 .
\]

This proves exhaustiveness. \(\square\)

For later use, \(v\le\widehat v<v+0.002\) for \(0\le v\le2\), by \(-\log(1-r)-r\le r^2/(2(1-r))\). The four basic two-dimensional eigenspaces are intrinsically identifiable by their multipliers. The near equality \(Z=X+Y\) creates no ambiguity, since \(m_Xm_Y=m_Z+t^2XY>m_Z\). Every other separation in the table follows from the displayed bounds.

## 3. Candidate metrics with the exact same whole band

Set

\[
 \tau=a^2/4,\qquad R^2=\tau/t,\qquad R=a/\sin(\pi/N).
\]

All four continuum angles have period \(2\pi\). To keep the formulas readable put

\[
 A=\widehat X,\quad B=\widehat Y,\quad D=\widehat Z,\quad E=\widehat W,
 \quad F=\widehat{C_0},\quad K=\widehat{K_0}.
\]

Thus \(B\) is constant, whereas the indexed \(B_i\) in the transition varies with the layer. Define

\[
 h(x)=\frac{\epsilon\cos x}{1+\epsilon\cos x},\qquad
 b(x)=\frac{B+D-F+A h(x)}{2},\qquad
 \rho_{\min}=\frac{\max b^2}{B}.
\]

The earlier logarithm bounds give \(0.182<b<0.217\), so \(\rho_{\min}<0.063\). For \(\rho_{\min}<\rho<D\) put

\[
 q_\rho(x)=\sqrt{E\big(\rho-b(x)^2/B\big)},\qquad
 G_\rho(x)=\begin{pmatrix}
 A&0&0&0\\
 0&B&-b(x)&0\\
 0&-b(x)&D&q_\rho(x)\\
 0&0&q_\rho(x)&E
 \end{pmatrix},
 \qquad g_\rho=R^2G_\rho^{-1}.
 \tag{5}
\]

The Schur complement for the \(z\) direction is \(D-\rho\), so this defines a positive smooth metric of constant coordinate density. Its volume is

\[
 {\rm vol}(g_\rho)=
 \frac{(2\pi R)^4}{\sqrt{ABE(D-\rho)}}.
 \tag{6}
\]

In particular distinct parameters give nonisometric metrics despite normalized volume always being Haar probability.

**Proposition 1.** For every \(\rho_{\min}<\rho\le0.085\), the space in Section 2 is exactly the full continuum spectral cutoff \(R^2\Delta_{g_\rho}\le K\), written in continuum angles. Its heat multipliers at time \(\tau\) and the finite transition multipliers coincide. The corresponding second and fourth norms agree on every band element.

**Proof.** In a transverse Fourier sector \(k=(k_y,k_z,k_w)\in\mathbb Z^3\), the scaled positive Laplacian reduces to the circle operator

\[
 L_k=-A\partial_x^2+
 Bk_y^2+Dk_z^2+Ek_w^2-2b(x)k_y k_z+2q_\rho(x)k_z k_w .
 \tag{7}
\]

This follows by divergence with constant coordinate density and the zero \(x\) cross entries. The equal-sign \(y,z\) unit sector with \(k_w=0\) has potential \(F-Ah\). Since \(-\psi''=h\psi\), the profile \(\psi\) has eigenvalue \(F\). Its next eigenvalue is at least \(A+\min(F-Ah)>2.07>K\) by comparison with the constant potential. The opposite-sign sector has potential at least \(B+D+2\min b>K\). The sector with one unit transverse index has constant potential \(B,D\) or \(E\), leaving exactly the three \(x\) frequencies \(0,\pm1\). The two \(y,w\) signs have constant potential \(B+E\) below \(K\), leaving only \(x\) frequency zero. In the zero sector exactly \(0,\pm1\) survive because \(4A\ge2\).

For the parameter range of this proposition, \(q_\rho<0.216\) by the bounds on \(b,B,E\). Thus both \(z,w\) signs have potential at least \(D+E-2\max q_\rho>1.943>K\). Three unit transverse indices have potential at least \(B+D+E-2\max b-2\max q_\rho>K\). The smallest eigenvalue of \(G_\rho\) is at least \(0.5\), by subtracting the absolute off-diagonal row sums from the diagonal entries. Consequently \(|k|^2\ge4\) gives potential at least 2. This proves exhaustiveness. The transition eigenvalues agree by \(e^{-t\widehat v}=m_v\) and additivity of the separated eigenvalues.

Every function in the table is a trigonometric polynomial of degree at most one in each of the four angles. Its second and fourth norms agree for uniform grid and Haar probability, since a nonconstant frequency of magnitude at most four in any coordinate cannot be a multiple of \(N\). This also gives equality of the polarized fourth tensor and the compressed multiplication table. \(\square\)

In this construction the slow eigenvalues are individually close to one, and the declared open or closed edge of a frequency band matters. Here the cutoff includes its boundary. No state at the boundary occurs for the parameter range of Proposition 1.

## 4. Intrinsic geometric recovery with one missing cometric entry

Let a closed connected Riemannian manifold \(M\) of unknown dimension realize the finite data on its whole heat cutoff for multipliers at least \(1-t K_0\). Use normalized volume, a real unital linear equivalence preserving second and fourth moments, and the actual restricted transition. Real polarization and complexification determine all the complex product inner products needed below. The equivalent complex formulation retains conjugation. The heat time is fixed to \(\tau\). Thus the smooth generator on the observed band is known by finite spectral calculus. Work in the scaled metric \(g'=g_M/R^2\), so the observed generator is \(R^2\Delta_{g_M}\).

No site-to-point correspondence is assumed. The four complex unit functions can be extracted by taking real orthonormal bases of the four basic two-dimensional eigenspaces in Section 2, forming \((f_1+i f_2)/\sqrt2\) in each. Only constant phases and conjugations are ambiguous. We can use the bases in the table as witnesses for the following identities. Intrinsically the same identities can be tested by seeking bases in these eigenspaces and testing squared product norms for zero. All identities are transported because equality of the polarized fourth tensor preserves the norm of any linear combination of pair products, including lower-degree terms by padding with units. In a smooth realization vanishing in norm implies pointwise vanishing by continuity and full support.

In particular each complex function has unit modulus. Denote the resulting four circle-valued functions by \(e_x,e_y,e_z,e_w\) and their real phase differentials by \(\alpha_j=-i\bar e_j\,de_j\). These are globally defined closed real one-forms. Local phases are harmonic because the positive Laplacian of a unit complex exponential is itself times \(|d\phi|^2+i\Delta\phi\). Thus their cometric diagonal entries are \(A,B,D,E\). Products \(e_{x+y},e_{x+z},e_{x+w},e_{y+w}\) are retained, and their eigenvalues are the respective sums. Consequently

\[
 \langle\alpha_x,\alpha_j\rangle=0\quad(j=y,z,w),\qquad
 \langle\alpha_y,\alpha_w\rangle=0 .
\]

The final mode \(v\) from the table satisfies

\[
 v\bar e_z=e_y+\tfrac\epsilon2(e_x e_y+\bar e_x e_y).
 \tag{8}
\]

This is a quadratic identity, so in any realization \(v=\psi(x)e_{y+z}\). Taking the real part of \(\Delta_{g'}v/v=F\) gives \(F=A h+B+D+2\langle\alpha_y,\alpha_z\rangle\). Thus the cometric of the four phase functions is exactly the matrix in (5), except that the entry \(q\) is as yet unknown and could depend on the point of \(M\).

### Why the rank is forced

The first three one-forms are independent everywhere since \(BD>b^2\). Consider the flow of the vector field \(U=\alpha_x^\sharp/A\) in the scaled metric. It exists for all times by compactness, advances the \(x\) phase at speed one and leaves all four forms invariant. Indeed \(\mathcal L_U\alpha_j=d(\alpha_j(U))=0\) because their contractions are constants. If at a point \(\alpha_w=c_1\alpha_y+c_2\alpha_z\), the same relation with the same constants persists along its entire orbit. Pairing with \(\alpha_y\) gives \(0=Bc_1-b(x)c_2\) for every \(x\). The function \(b\) is nonconstant, so both coefficients would vanish, contradicting \(E>0\). Orthogonality to \(\alpha_x\) shows this exhausts the possible dependencies.

The phase map \(p:M\to\mathbb T^4\) is therefore a submersion, onto by compactness and openness. In particular \(\dim M\ge4\). The flow argument rules out even isolated rank drops. It does not require separate assumptions about immersions or the topology of \(M\).

### A pointwise curvature consequence in every dimension

The nonconstant inner product of two harmonic forms of constant length forces negative Ricci curvature somewhere. Indeed the [Bochner formula in Wei, Theorem 2.1](https://web.math.ucsb.edu/~wei/paper/06survey.pdf#page=2) applied to a local harmonic potential of a constant-length one-form \(\alpha\) gives

\[
 {\rm Ric}_{g'}(\alpha^\sharp,\alpha^\sharp)=-|\nabla\alpha|^2.
\]

For a direct verification, locally write \(\alpha=d\phi\) and differentiate \(|\nabla\phi|^2/2\) twice in a normal frame. Its ordinary Laplacian equals \(|{\rm Hess}\,\phi|^2+\langle\nabla\phi,\nabla{\rm div}\,\nabla\phi\rangle+{\rm Ric}(\nabla\phi,\nabla\phi)\), where the last term comes from commuting the derivatives on \(d\phi\). The first derivative of the norm and the divergence of the gradient both vanish. At \(x=\pi/2\) the norm of the derivative of the inner product of \(\alpha_y,\alpha_z\) is \(A^{3/2}\epsilon/2\). If both unit directions dual to \(\alpha_y,\alpha_z\) had Ricci curvature greater than \(-c\), the product rule and Cauchy–Schwarz would bound that norm strictly below \(2\sqrt{BDc}\). Hence at such a point at least one of those unit directions in the original metric has

\[
 {\rm Ric}_{g_M}(v,v)\ \le\
 -\frac{A^3\epsilon^2}{16BD\,R^2}.
 \tag{9}
\]

This is a curvature conclusion from restricted data, independent of the status of the unused cometric entry. In particular no flat realization works.

### Completing the cometric by the divergence equation

In dimension four the phase map is a finite connected cover of the torus. Lift to the universal cover in the four phase coordinates. Its deck lattice is \(2\pi\Gamma\) for a finite-index subgroup \(\Gamma\subseteq\mathbb Z^4\). Let \(J\) be the volume density of the scaled metric. The harmonic phase equations read \(\partial_i(JG^{ij})=0\) for each column of the cometric \(G\) already obtained. The \(x\) column gives \(J_x=0\). The \(y\) column gives \(B J_y-b(x)J_z=0\) at every \(x\), hence \(J_y=J_z=0\). The identity

\[
 J^{-2}=ABE\big(D-b(x)^2/B-q^2/E\big)
\]

now forces \(q^2\) to be independent of \(z\). The same holds for \(q\) by continuity on each connected \(z\) line, including a line on which its square is zero. The \(w\) column gives \(\partial_z(Jq)+EJ_w=0\), whence \(J_w=0\). Thus \(J\) is constant and

\[
 q^2=E(\rho-b^2/B),\qquad \rho_{\min}\le\rho<D
 \tag{10}
\]

for one scalar \(\rho\).

### Elimination of nontrivial covers

If \(\Gamma\ne\mathbb Z^4\), its dual contains an element \(\ell\notin\mathbb Z^4\) whose four coordinates all lie in \([-1/2,1/2]\), by subtracting integral frequencies. The character \(e^{i\ell\cdot(x,y,z,w)}\) is orthogonal to the entire table because the lifted volume density is constant and all retained functions have only integral frequencies. Its scaled Rayleigh quotient is at most

\[
 \frac{A+B+D+E}{4}+\frac{\max b+\sqrt{DE}}2<1.62<K,
\]

using \(|q|\le\sqrt{DE}\). This contradicts completeness of the spectral cutoff. Hence \(p\) has one sheet.

The lower endpoint \(\rho=\rho_{\min}\) is impossible on this one-sheet torus. The function \(b^2\) has a unique nondegenerate maximum modulo \(2\pi\) at \(x=0\). On any \(x\)-circle a smooth square root in (10) would have a simple zero there and change sign, but have no other zero on that circle. Thus \(\rho>\rho_{\min}\) and the sign of \(q\) is constant. Reversing the \(w\) coordinate if needed, (5) now gives every possible equal-dimensional metric.

## 5. The entire ambiguity before the extra observation

Define \(\ell(\rho)\) to be the lowest eigenvalue on the periodic \(x\)-circle of

\[
 \mathcal L_\rho=-A\partial_x^2+D+E-2q_\rho(x).
 \tag{11}
\]

**Theorem 2.** There is a unique \(\rho_*\in(0.085,0.12)\) with \(\ell(\rho_*)=K\). The smooth four-dimensional realizations of the whole restricted transition and the two norms are precisely the pairwise nonisometric metrics

\[
 g_\rho,\qquad \rho_{\min}<\rho<\rho_* .
 \tag{12}
\]

**Proof.** Necessity of (5) was proved in Section 4. The function \(\ell(\rho)\) is continuous by the variational bound with the uniform norm of the potential difference. It is strictly decreasing since \(q_\rho\) increases strictly at every point of the compact circle. Proposition 1 shows that \(\ell(0.085)>K\). For \(\rho=0.12\) we have \(q_\rho>0.25\) everywhere, so the constant trial function gives \(\ell(0.12)<K\). The sector with \(k=(0,1,-1)\) is orthogonal to the retained table. Therefore completeness requires \(\ell(\rho)>K\).

Conversely assume this strict inequality. The constant trial function forces the circle average \(\overline q_\rho<(D+E-K)/2<0.227\). Moreover

\[
 \max q_\rho^2-\min q_\rho^2
 \ \le\ (1.127/0.75)(0.217^2-0.182^2)<0.021 .
\]

Consequently \(\max q_\rho<0.270\). This still gives a lower eigenvalue bound of \(0.5\) for \(G_\rho\) by row sums. The three-unit-index sectors cost at least \(B+D+E-2\max b-2\max q_\rho>K\). Among the two \(z,w\) sign choices, (11) has the smaller potential, so the assumed inequality excludes both. All remaining arguments of Proposition 1 are unchanged. Finally (6) distinguishes all the resulting metrics. \(\square\)

Thus even if **every** static moment on the finite band of functions on the different smooth manifolds were known, it would give the same result throughout (12), since the functions and the normalized coordinate density are fixed. This assertion compares the smooth realizations to one another. The finite grid reproduces the static moments only through the degree allowed by its finite quadrature.

## 6. One stationary covariance removes the ambiguity

Let \(U,V\) be the unit-modulus eigenfunctions \(e_z,e_w\), respectively. The following observable requires two consecutive observations of the stationary system and is independent of arbitrary eigenbasis choices

\[
 \mathcal C=
 \left|\mathbb E\left[
 {\rm Im}\big(\overline{U(X_0)}U(X_1)\big)
 {\rm Im}\big(\overline{V(X_0)}V(X_1)\big)\right]\right|.
 \tag{13}
\]

These increments have zero mean by reversibility. Constant phases cancel and conjugating either mode changes at most the sign. Equivalently, for the one-step operator \(T\) it is half the absolute difference

\[
 \mathcal C=
 \tfrac12\left|\langle U\bar V,T(U\bar V)\rangle-
                  \langle UV,T(UV)\rangle\right|.
 \tag{14}
\]

The pointwise products in (14) lie outside the retained band. Thus this is an additional observable. It cannot be computed by applying the restricted transition to the projection of the products onto the band.

On the finite chain the independent \(w\) step contributes zero covariance. The four sign adjustments in (2) yield exactly

\[
 \mathcal C_{\rm fin}=s q_*\sin^2\theta=t q_*(2-\delta).
 \tag{15}
\]

For the continuum let \(\mathcal A=-A\partial_x^2\) and use probability measure on its circle. In the two transverse sectors from (14), the \(x\) profiles of \(UV,U\bar V\) are both the constant 1, so

\[
 \mathcal C(\rho)=
 \tfrac12 e^{-t(D+E)}
 \left\langle 1,\big(e^{-t(\mathcal A-2q_\rho)}
                         -e^{-t(\mathcal A+2q_\rho)}\big)1\right\rangle .
 \tag{16}
\]

The sign is positive by the elementary expansion below.

**Theorem 3.** For each finite \(N\ge64\), there is a unique parameter \(\rho_N\) in (12) matching (15). It satisfies the fixed bounds

\[
 \rho_{\min}+0.002<\rho_N<0.085.
 \tag{17}
\]

Hence the finite moments, complete restricted transition and statistic (13) determine an actual four-dimensional Riemannian geometry up to isometry. Conversely the constructed continuum realizes all these observations.

**Proof.** For a nonnegative bounded potential \(q\), expand \(e^{-t(\mathcal A\mp 2q)}\) by iterated Duhamel integration around the circle heat operator. The term of order \(j\) has \(j\) multiplications by \(2q\) separated by heat steps with nonnegative time intervals summing to \(t\). Its sign is positive for the minus potential and \((-1)^j\) for the plus potential. With both endpoints paired against 1, the unsigned contribution \(I_j(q)\) is nonnegative, monotone in \(q\), and bounded by \((2t\|q\|_\infty)^j/j!\) because the heat operators are positivity preserving contractions fixing 1. These bounds justify the expansion by iterating the integral equation with bounded perturbation, whose remainder tends to zero. In particular \(I_1(q)=2t\overline q\). Subtraction retains exactly the odd orders, so \(\mathcal C(\rho)\) is continuous and strictly increasing by the first term. For \(q_{\max}=\max q_\rho\) one has the useful exact bounds

\[
 2t\overline q_\rho \ \le\
 e^{t(D+E)}\mathcal C(\rho)\
 \le\ 2t\overline q_\rho+\sinh(2t q_{\max})-2t q_{\max}.
 \tag{18}
\]

At \(\rho_{\rm lo}=\rho_{\min}+0.002\) write \(b_0=(B+D-F)/2\), so \(0.199\le b_0\le0.202\). Since

\[
 h=\epsilon\cos x-\frac{\epsilon^2\cos^2 x}{1+\epsilon\cos x},
 \qquad -1/480\le\bar h\le0,
\]

we have \(\max b\le b_0+0.502/34\) and \(\overline b\ge b_0-0.502/960\). It follows that

\[
 \begin{aligned}
 (\overline q_{\rho_{\rm lo}})^2
 &\le\overline{q_{\rho_{\rm lo}}^2}
 \le E\left[0.002+
 \frac{(\max b)^2-(\overline b)^2}{B}\right]\\
 &\le 1.127\left[0.002+
 \frac{(0.202+0.502/34)^2-(0.202-0.502/960)^2}{0.75}\right]
 <0.11^2.
 \end{aligned}
\]

At the upper trial value \(\rho=0.085\), even \(\min q_\rho\) exceeds \(0.157\), by \(b<0.217\) and \(B\ge0.75\). At both trial values, \(q_{\max}<0.216\) and \(t<1/1600\). Thus the last two terms together in (18) are less than \(10^{-6}t\), by the power series for \(\sinh\), and \(e^{-t(D+E)}>0.998\). We conclude

\[
 \mathcal C(\rho_{\rm lo})<0.221t
 <0.239t<\mathcal C_{\rm fin}\le0.24t
 <0.31t<\mathcal C(0.085).
\]

Strict monotonicity proves (17) and uniqueness on the whole admissible interval. \(\square\)

### A nearby observation that fails

Adding instead of subtracting the two pair correlations in (14) gives a sharp distinction. On the grid their half-sum is exactly \(m_Zm_W=e^{-t(D+E)}\), since the opposite signs in (2) cancel and the unadjusted \(w\) hop is independent. On every continuum in (12), their half-sum is

\[
 e^{-t(D+E)}\big(1+I_2(q_\rho)+I_4(q_\rho)+\cdots\big)
 > e^{-t(D+E)}.
\]

Indeed \(I_2>0\) since \(q_\rho>0\). Thus an exact one-step restriction and a successful extra delayed scalar do not imply agreement of the whole delayed fourth tensor.

## 7. The spatial hierarchy is visible in the data

The point set for the comparison is recovered from the four complex phases in Section 4. Up to axis signs and independent choices of angular origin it is the uniform product grid. On the uniquely selected metric (17) the eigenvalues of \(G_\rho\) are between \(0.5\) and \(1.69\) by row sums. Write \(d_{\rm ang}\) for distance on the flat product of four unit circles. The pointwise metric bounds give

\[
 \frac R{\sqrt{1.69}}d_{\rm ang}\le d_{g_\rho}
                \le\frac R{\sqrt{0.5}}d_{\rm ang},
 \qquad 2a\le R\theta<2.001a .
 \tag{19}
\]

The latter follows from \(R=a/\sin(\pi/N)\) and \(\sin u\ge u-u^3/6\) for \(0\le u\le\pi/64\). Distinct grid points have angular distance at least \(\theta\), nearest coordinate rounding costs at most \(\sqrt4\,\theta/2=\theta\), and a single update costs at most \(2\theta\). Thus the separation exceeds \(1.5a\), the covering radius is below \(3a\) and the maximum recovered jump is below \(6a\). On the original grid the jump costs at most \(4a\) in its own axis path metric. In fact for arbitrary pairs of sites that path distance \(d_{\rm grid}\) satisfies

\[
 0.76\,d_{\rm grid}\le d_{g_\rho}\le 2.84\,d_{\rm grid}
\]

by comparing the one-norm and Euclidean norm on four coordinate differences, each reduced modulo \(N\).

The shortest retained spectral wavelength is at least \(2\pi R/\sqrt K>1.4Na\) since \(R\ge Na/\pi\). The macroscopic curvature scale is also controlled. In the metric selected by (17),

\[
 |\sec_{g_{\rho_N}}|<\frac1{3R^2}.
 \tag{20}
\]

To check this, first \(q_{\rho_N}>\sqrt{0.002E}>0.047\). Differentiating \(h\) gives \(|b'|<0.018,\ |b''|<0.021\). Differentiating \(q_\rho^2=E(\rho-b^2/B)\) gives

\[
 |q_\rho'|\le (E/B)|bb'|/q_\rho<0.125,\qquad
 |q_\rho''|\le\big((E/B)(|b'|^2+|bb''|)+|q_\rho'|^2\big)/q_\rho<0.50
\]

at the selected parameter. Denote the transverse \(3\times3\) block of \(G_\rho\) by \(M(x)\). Thus \(\|M'\|<0.13,\ \|M''\|<0.51\) in operator norm, since the only varying entries lie in the central row and column. The scaled metric is \(dr^2+L(r)\) with \(r=x/\sqrt A\) and \(L=M^{-1}\). Put \(J_1=L^{-1/2}\partial_r L\,L^{-1/2}\), \(J_2=L^{-1/2}\partial_r^2 L\,L^{-1/2}\). The inverse derivative formulas and \(\|M^{-1}\|\le2\) give

\[
 \|J_1\|\le \sqrt A\,2\|M'\|<0.185,\qquad
 \|J_2\|\le A\big(2(2\|M'\|)^2+2\|M''\|\big)<0.58 .
\]

Indeed the only nonzero Christoffel symbols up to symmetry are \(\Gamma^r_{ij}=-(\partial_r L)_{ij}/2\) and \(\Gamma^i_{rj}=(L^{-1}\partial_r L)^i_j/2\) for transverse indices. Substitution gives the radial sectional curvature block \(-J_2/2+J_1^2/4\) up to overall curvature convention, and the transverse block is the negative exterior square of \(J_1/2\). There is no mixed block. The operator norm is bounded by \(0.58/2+0.185^2/4<1/3\), proving (20). The forced negative Ricci estimate (9) supplies a nonzero lower bound on the maximum absolute curvature in the same \(R^{-2}\) units.

This is a family of individual exact comparisons with arbitrarily large wavelength-to-spacing ratio. The observed dimension stays 27 and the discrimination of the nearby levels \(m_Z\) and \(m_Xm_Y\) assumes exact data. The time unit \(\tau=a^2/4\), the layer law and the numerical probabilities are construction choices. In particular the modulation and local averaging in (1) are tailored to make one nonconstant mixed profile close exactly under the transition. The rule contains no target metric and does not consult any spectral projector. The slowly varying heterogeneity is present in the finite input.

**A range of independent microscopic parameters.** The curvature and covariance are not tied to an isolated choice of amplitude and rate. The argument remains valid for every \(\epsilon\in[1/32,1/16]\) and \(q_*\in[0.112,0.13]\). The estimates on \(h\) and its derivatives use only the upper bound for \(\epsilon\), and the two rank arguments use its strict positivity. In Section 1, \(s(1-u)(Z-0.180)W>0.14\), so the adjusted probabilities remain positive. Equations (3)–(4) still exclude the same higher frequencies with \(q_*\le0.13\). In the bracket of Section 6, \(0.223t<\mathcal C_{\rm fin}\le0.26t\) suffices. Varying \(q_*\) alone leaves every static and restricted transition test unchanged and varies the identified volume strictly monotonically.

The visible grid is a four-dimensional product by construction. It does not assign a universal microscopic dimension \(n\). If one counts dimensions by product cell structures, extra finite factors with independent one-step uniform resampling preserve the same data and can add any fixed number of invisible directions. In that extension distinct sites in a common extra fiber no longer have distinct recovered evaluations. The separation and covering assertions above apply to the unextended family.

## 8. What happens when one asks for more delayed correlations?

### A local calibrated extension

The half-sum discrepancy in Section 6 can be removed without enlarging the support, at the cost of one additional number computed from the recovered geometry. This modification is separate from the fixed rational rule in Section 1. Let \(S\) denote the continuum half-sum from Section 6 at \(\rho_N\), and add

\[
 \kappa(T_z+T_z^{-1}-2I)(T_w+T_w^{-1}-2I),
 \qquad
 \kappa=\frac{S-m_Zm_W}{4\delta^2},
 \tag{21}
\]

to \(P\). The correction is symmetric with zero row sum. On both \(z,w\) unit sectors it adds \(4\kappa\delta^2\) to the multiplier. Thus it matches the two individual delayed correlations and leaves the covariance unchanged.

The Duhamel estimate gives

\[
 0<\kappa\le\frac{\cosh(2t\max q_{\rho_N})-1}{4\delta^2}<0.0004 ,
\]

using \(\max q_{\rho_N}<0.216\), \(t=s\delta<1/1600\). The only subtractions are \(2\kappa\) on each pure \(z\) and pure \(w\) hop, whose probabilities in Section 1 exceed \(0.04\). Positivity is preserved. Every mode of the retained table has either \(k_z=0\) or \(k_w=0\), so its action is unchanged. To check the remaining spectrum, (4) loses \(4\kappa\delta_{k_z}\delta_{k_w}/t\), at most \(0.0128(D_{k_z}+D_{k_w})\) since \(0\le\delta_j\le2\) and \(uv\le u+v\) on \([0,2]^2\). The estimates after (4) still hold on replacing the coefficient \(q_*\) in the absolute-value bound there by \(0.143\). This proves completeness for the same cutoff, including the parameter range in Section 7.

At two time steps, the sector \(f=e_{z-w}\) already distinguishes the corrected chain from the recovered geometry. It is a finite transition eigenfunction because in (3) the \(z\)-only sector has constant potential and the correction is a translation operator. On the continuum \(f\) has nonconstant potential (11), and is therefore not an eigenfunction. For its unit norm the strict Cauchy–Schwarz inequality gives

\[
 \langle f,e^{-2\tau\Delta}f\rangle>
 |\langle f,e^{-\tau\Delta}f\rangle|^2,
\]

where the strictness follows also from injectivity of \(\lambda\mapsto e^{-\tau\lambda}\). On the corrected chain there is equality.

### No finite model can match this four-factor family at all delays

For **every** admissible \(\rho\) in (12), the product \(e_{z-w}\) has infinite Laplace spectral support. This gives a whole-family obstruction independent of the particular graph above.

**Proof.** In (11) the starting \(x\)-profile is 1. Regard the coefficients as complex analytic germs in \(x\). The denominator \(1+\epsilon\cos x\) has simple complex zeros because \(\epsilon\in(0,1)\). At any such zero \(x_0\), \(b\) has a simple pole with nonzero leading coefficient. Thus \(E(\rho-b^2/B)\) has a double pole with nonzero leading coefficient, and a local square root has a simple pole. Continue the positive real germ of \(q_\rho\) along a path avoiding the isolated zeros and poles of its square, up to a punctured neighborhood of \(x_0\). Either resulting sign has the same pole order.

Consequently \(\mathcal L_\rho 1\) has a simple pole there. Applying \(\mathcal L_\rho\) to a function with pole order \(j\ge1\) gives order \(j+2\), since the second derivative contributes a nonzero leading coefficient while the potential contributes at most order \(j+1\). Thus \(\mathcal L_\rho^r 1\), \(r=1,2,\ldots\), have distinct orders \(2r-1\). A linear dependence on the real circle would continue to a dependence of these germs, which is impossible. Finite spectral support would give exactly such a dependence. \(\square\)

For \(c_j=\langle f,e^{-j\tau\Delta}f\rangle\) the matrix \((c_{i+j})_{i,j=0}^r\) is positive definite for every \(r\). Its quadratic form integrates the squared modulus of a polynomial of degree at most \(r\) against the spectral measure of the heat multiplier, which has infinitely many distinct atoms. Every \(n_s\)-site transition produces a matrix of rank at most \(n_s\), by factoring through the intermediate state space. Thus even just this one product observed at delays 0 through \(2r\) requires at least \(r+1\) sites. This is the four-insertion rank obstruction of the [time-moment note](time_moments.md) applied to the very geometries that the local family recognizes.

## Verification and scope

The [companion script](curved_local_checks.py) uses exact rational arithmetic for selected inequalities, including the log error, cometric bounds, covariance brackets and admissibility of the added coefficient. For \(N=64,97\) it independently constructs the probabilities of each individual displacement at every layer, checks symmetry and positivity, and diagonalizes all 27 transverse blocks with indices \(0,\pm1\), including every layer frequency. These give the predicted 27 retained eigenvectors counting multiplicities. Higher transverse indices are excluded by the analytic estimates in Section 2. No full \(N^4\)-square matrix is required.

For illustration the following numbers come from a numerical periodic Fourier discretization of the one-dimensional continuum operators with 64 and 128 modes. The two numerical resolutions agree on the roots to within \(10^{-9}\). The exact realization is the unique root in (17), and existence does not depend on these estimates.

| \(N\) | \(\rho_{\min}\) | \(\rho_N\) | \(\rho_*\) | optional \(\kappa\) in (21) |
|---:|---:|---:|---:|---:|
| 64 | 0.061414690 | 0.066658922 | 0.097968060 | 0.000118254 |
| 97 | 0.061442999 | 0.066701351 | 0.098032907 | 0.000118467 |

The preceding proofs extend the [earlier partial multiplication method](../intrinsic_moments_20261216/intrinsic_geometry.md) in a setting where one cometric entry is invisible even to the entire invariant band. The role of angular variation in detecting curvature is motivated by the [earlier first-band ambiguity on a torus](../intrinsic_moments_20261216/torus.md). This construction and the estimates are direct arguments. No claim of priority is made.
