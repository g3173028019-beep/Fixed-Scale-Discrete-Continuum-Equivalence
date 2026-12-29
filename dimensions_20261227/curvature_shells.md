# Strict exclusion at the matching growth exponent on curved spaces

27 December 2026. This extends the [flat-torus obstruction C6](../reconstruction_20261226/dimension_count_flat.md) by a different way of isolating spectral levels. Short heat words with two insertions encode both a squared degree parameter and a hyperbolic function of that parameter. Their joint interpolation is quadratic in the available word length. All heat propagations used by the argument have strictly positive integer length.

## 1. The result

Take any finite product \(Y\) of round spheres of dimensions at least two, real, complex or quaternionic projective spaces of real dimensions at least two with their metrics from the unit sphere, and an optional flat torus with arbitrary positive definite metric. Scale each factor independently. Write \(d=\dim_{\mathbb R}Y\). The band must contain the constants and the following probes pulled up from the individual factors.

* On each sphere include all linear coordinates.
* On each projective space include all real coordinates of the rank-one orthogonal projector onto a line.
* On the torus include the real and imaginary parts of a lattice basis of characters.

These requirements concern the span of the observed functions and hold for all sufficiently large fixed finite cutoffs. The factors separate points, so polynomial density and the reached-space argument of [C3](../reconstruction_20261226/dimension_count.md) give the entire continuum \(L^2\). Use the same countably atomic reversible comparison with bounded probes as in [CG](curvature_growth.md). Let \(B_k(x)\) be the support-graph ball of radius \(k\).

**Theorem CS.** There is no common bound
\[
              |B_k(x)|\le C(1+k)^d L(1+k)                       \tag{1}
\]
over all vertices and integers \(k\), where \(L\ge1\) is nondecreasing, \(L(j)=o(j)\), and \(\sum_{j\ge1}1/(jL(j))=\infty\). In particular a uniform polynomial upper exponent \(n\) must be strictly larger than \(d\). Even an additional single logarithm in (1) is insufficient. Thus at \(d=4\) this excludes finite propagation on every positively separated Euclidean subset in dimensions through four, for example for \(S^4,\mathbb{RP}^4,\mathbb{CP}^2,S^2\times S^2\) and \(S^2\times\mathbb T^2\). Arbitrary additional modes and kernels of the reversible comparison are allowed. Each assertion holds at each fixed positive heat step.

**Intermediate restriction.** A uniform \(o(k^{d+1})\) upper bound forces the evaluation vectors at all sites to involve at most a common finite number of joint spectral levels. Here one level specifies a harmonic degree on each curved factor and a frequency vector on the torus. The dimension within a single such level is unrestricted. If even one row touches infinitely many levels, a lower bound \(c k^{d+1}\) holds for all sufficiently large balls at that site.

The argument will yield no strict exclusion above the summability boundary in (1). In particular it leaves exponent \(d+1\) open. Exponential-growth bounded-degree models are compatible with the result.

## 2. The curved spectral levels

The proof uses the following normalization on a single curved factor. Write \(D\) for its real dimension, \(R\) for the length multiplier, and \(t=t(x,y)\). For a projective space over \(\mathbb F\) let \(f=\dim_{\mathbb R}\mathbb F\in\{1,2,4\}\) and take unit representatives \(x,y\) of lines. For a sphere use unit coordinates.

| Factor | \(t\) | \(\alpha\) | \(\beta\) | \(h\) |
|---|---|---|---|---|
| Sphere | \(x\cdot y\) | \(D/2-1\) | \(D/2-1\) | \(\tau/R^2\) |
| Projective | \(2\lvert x^*y\rvert^2-1\) | \(D/2-1\) | \(f/2-1\) | \(4\tau/R^2\) |

Put \(c=\alpha+\beta+1>0\) and \(\delta=\alpha-\beta\ge0\). The harmonic spaces \(H_m\), \(m=0,1,\ldots\), have heat multipliers
\[
                  b_m=\exp[-h m(m+c)] .
\]
For spheres these are the usual degrees. For projective spaces lift to the sphere in \(\mathbb F^{D/f+1}\) and take invariant harmonics of real degree \(2m\) under right unit scalars. Invariance under sign excludes odd degrees. Completeness follows by averaging the complete spherical decomposition, with the sphere calculation given in [TN-S](../reconstruction_20261226/dimension_bands_sphere.md). The lift preserves probability volume by transitivity of the unitary group over \(\mathbb F\), and gradients of lifted functions are horizontal with preserved lengths by the quotient metric. Integrating the Dirichlet form proves agreement of the Laplacians on invariant functions. The spherical energies give the displayed formula.

With \(y\) fixed, \(t(x,y)\) has density proportional to \((1-t)^\alpha(1+t)^\beta\) on \((-1,1)\). For projective spaces this follows by splitting the Euclidean sphere into its first \(f\) and remaining \(D\) real coordinates, so the squared norm in the first group is beta distributed with parameters \(f/2,D/2\). On a sphere it is the usual latitude measure.

Write \(a_m=\dim H_m\). The orthogonal projection kernel is \(a_m\Phi_m(t)\), where \(\Phi_m\) is the degree-\(m\) orthogonal polynomial in this density with value 1 at 1. To check this, the kernel is invariant under simultaneous isometries. The stabilizer of \(y\) acts transitively at fixed \(t\). A polynomial invariant under that stabilizer is a polynomial in \(t\) of the claimed degree at most. Indeed on a sphere restrict to the plane of the first two real coordinates and use reflection of the second one. For lines restrict to two real nonnegative coordinates of the representative, and use the two independent sign changes to obtain a polynomial in their squares. All powers \(t^i\), \(i\le m\), lie in the spectral span through \(m\) by their lifted degrees. The function \(t^m\) cannot lie in the span through \(m-1\), since its invariant projection there would be of degree at most \(m-1\). This also proves \(a_m>0\). Orthogonality to the lower powers and the diagonal trace \(a_m\) now give the kernel.

In particular the span through \(m\) is exactly the span of products of at most \(m\) of the indicated probes. The inclusion from products follows by degree. In reverse the translates of each projection kernel span its eigenspace, and \(t(x,y)\) for fixed \(y\) is a linear combination of the probes and the unit. Multiplication by any one probe changes degree by at most one, by the degree bound and self-adjointness.

The normalized three-term recurrence reads
\[
       t\Phi_m=u_m\Phi_{m+1}+w_m\Phi_m+l_m\Phi_{m-1},
       \qquad s=2m+c,
\]
\[
 u_m=\frac{(s+c)(s+\delta+1)}{2s(s+1)},\qquad
 l_m=\frac{(s-c)(s-\delta-1)}{2s(s-1)},\qquad
 w_m=1-u_m-l_m .                                               \tag{2}
\]
Set \(l_0=0\), including at \(s=1\). One derivation uses
\[
 P_m(t)=\frac{(-1)^m}{2^m m!(1-t)^\alpha(1+t)^\beta}
          \frac{d^m}{dt^m}\big[(1-t)^{m+\alpha}(1+t)^{m+\beta}\big].
\]
Integration by parts gives orthogonality, since the endpoint derivatives through \(m-1\) vanish. Leibniz expansion gives \(P_m(1)={m+\alpha\choose m}\) and leading coefficient \(2^{-m}{2m+\alpha+\beta\choose m}\), by the binomial convolution. For \(m>0\) its subleading-to-leading coefficient ratio is \(m(\alpha-\beta)/(2m+\alpha+\beta)\), by weighting the convolution by the binomial index. The ratio is taken as zero at degree zero. Normalize by \(P_m(1)\). The leading coefficients give \(u_m\), the difference of successive subleading ratios gives \(w_m\), and evaluation at 1 gives \(l_m\). The absence of further terms follows by orthogonality. In particular \(u_m>0\) for all \(m\) and \(l_m>0\) for \(m>0\).

## 3. Two insertions give a second independent variable

Return to the product, writing \(K\) for its full heat operator. On the selected curved factor write \(t(x,y)=\sum_i d_i f_i(x)f_i(y)\) as a finite real bilinear decomposition using the specified probes and the unit. For projective spaces use the real trace pairing of the projectors. Coefficients may have either sign. For \(q=1,2,3,4\) form
\[
              C_q=\sum_i d_i M_{f_i}K^q M_{f_i}K .
\]
These operators lie in the span of length-\((q+1)\) words on the product, using \(K=M_1K\). They commute and are scalar on every joint level. Their values there equal the full heat multiplier to the power \(q+1\), times
\[
           e^{-qh}\mu_q,\qquad
           \mu_q=l_m z^q+u_m z^{-q}+w_m A^q,\quad
           z=e^{hs},\quad A=e^h.                                \tag{3}
\]
Indeed the kernel of the middle sum on the selected factor is \(t\) times the kernel of \(K_{\rm factor}^q\). On \(H_m\) the \(t\)-recurrence and \(a_m u_m=a_{m+1} l_{m+1}\) give the scalar \(l_m b_{m-1}^q+w_m b_m^q+u_m b_{m+1}^q\), omitting the lower term when \(m=0\). The identity between dimensions follows by symmetry of multiplication by \(t\) in the one-variable density and \(\|\Phi_m\|^2=1/a_m\) by the reproducing kernel. All other factors simply contribute their heat powers. Dividing the scalar formula on paper gives (3). No inverse heat operation occurs in an actual word.

More precisely, any polynomial in \(\mu_1,\ldots,\mu_4\) of total degree at most \(b\), multiplied on each level by the full heat multiplier to the power \(5b\), is realized in the span of length-\(5b\) words. Multiply out using \(e^{qh}C_q\) and pad each monomial with copies of \(K\). We set \(\mu_0=1\).

**Interpolation lemma.** On any set of at most \(k(4k+1)\) distinct degrees \(m\), arbitrary values can be interpolated by a polynomial in \(\mu_1,\ldots,\mu_4\) of degree at most \(C_0 k\), where \(k\ge1\) and \(C_0\) depends only on the factor parameters.

*Proof.* First recover three scalar functions as fixed rational expressions in the \(\mu_q\), with denominators nowhere zero on the indicated sequence. Put \(D_q=\mu_{q+1}-A\mu_q\) for \(0\le q\le3\). Then
\[
      S=z+z^{-1}
       =\frac{(D_2+D_0)D_1+(D_3+D_1)D_2}{D_1^2+D_2^2}.
\]
Indeed \(D_q=l_m(z-A)z^q+u_m(z^{-1}-A)z^{-q}\) obeys a second-order recurrence. The two bases differ since \(s>0\), and the second coefficient is nonzero, so \(D_1,D_2\) cannot vanish together.

If \(\delta(c-1)\ne0\), then \(s\ne1\) at every degree. Equations (2) and (3) give
\[
     w_m=\frac{\mu_2-S\mu_1+1}{A^2-SA+1}
         =-\frac{\delta(c-1)}{s^2-1}.
\]
This determines \(s^2\). Also
\[
     u_m-l_m=\frac{Q(s^2)}{s},\qquad
     Q(v)=\frac{(c+\delta)v-c(\delta+1)}{v-1},\qquad
     s(z-z^{-1})=\frac{s^2\big[(1-w_m)S+2w_m A-2\mu_1\big]}{Q(s^2)} .
\]
The denominator \(Q(s^2)\) is nonzero. At \(m=0\) use \(u_0>0\), and at \(m\ge1\) use \(s\ge2+c\) and \(c(\delta+1)/(c+\delta)\le\delta+1\le c+1\), since \(\delta\le c\).

If \(\delta(c-1)=0\), the equations reduce to
\[
   S-2\mu_1=\frac{c+\delta}{s}(z-z^{-1}),\qquad
   s^2=\frac{(c+\delta)^2(S^2-4)}{(S-2\mu_1)^2},\qquad
   s(z-z^{-1})=\frac{s^2(S-2\mu_1)}{c+\delta}.
\]
The first equality holds also at \(s=c=1,m=0\), since then \(z=A,\ u_0=(2+\delta)/2,\ w_0=-\delta/2\). Thus all expressions are valid even for the low degrees.

Fix \(J=2k\). Consider the even real exponential polynomials
\[
                     \sum_{j=-J}^J p_j(s)e^{jhs},
                  \qquad \deg p_j\le2J .
\]
The full space before imposing evenness has dimension \(N=(2J+1)^2\), and a nonzero member has at most \(N-1\) distinct real zeros. Indeed divide by one exponential and differentiate \(2J+1\) times to eliminate its polynomial. Every remaining polynomial is acted on by an invertible shifted derivative power. Induction and Rolle's theorem give the bound and linear independence, starting with ordinary polynomials. The even subspace has dimension \((N+1)/2\), using the free polynomials for \(j>0\), their reflected partners and an even constant-exponent polynomial. As every positive zero has a reflected negative zero, evaluation at any \((N+1)/2\) positive distinct points is invertible. This number exceeds \(k(4k+1)\), and smaller lists can be completed.

The even subspace is spanned by \(s^{2a}(z^j+z^{-j})\) and \(s^{2a+1}(z^j-z^{-j})\) at the indicated degrees, including even powers alone. The two-term recurrences in \(S\) express these as polynomials of degree at most \(2J+1\) in \(S,s^2,s(z-z^{-1})\). After substitution use a common, nonvanishing polynomial denominator raised to that same power. This yields polynomials in \(\mu_1,\ldots,\mu_4\) of degree \(O(k)\), with only a common nonzero factor on evaluation. Prescribing the values divided by that factor proves the lemma. \(\square\)

## 4. Sparsity or an extra power of spatial growth

Let \(h_x=U^*(\mathbf1_x/w_x)\) as in CG. Its joint level support consists of levels where the orthogonal projection of \(h_x\) is nonzero. On a fixed curved factor suppose this support touches \(k\) degrees \(m_i\) at pairwise distances greater than \(4k\). Use the interpolation lemma on the union of the integer windows \([m_i-2k,m_i+2k]\) restricted to nonnegative degrees. For each \(i\) choose values 1 at \(m_i\) and 0 at every other member of the union. The actual length-\(M\) linear combination of words, \(M=5\lceil C_0 k\rceil\), produces these values times \(K^M h_x\) there, without any restriction elsewhere.

Apply all length-\(k\) words in the observed probes and project to the union of the smaller windows \([m_i-k,m_i+k]\). Degree changes by at most one at each step, so the \(i\)-th output there equals exactly the corresponding word applied to \(K^M\) times the \(m_i\)-projection of \(h_x\). The output is confined to its own smaller window. No unknown values outside the larger windows enter. This starting vector is nonzero even if it has infinitely many levels on other factors. The probes have differential rank \(d\), by the coordinate or projector embeddings and the torus phases. Theorem CG gives a word rank of at least \({k+d\choose d}\) separately in each of the disjoint windows. Hence
\[
                    |B_{M+k}(x)|\ge k{k+d\choose d}.              \tag{4}
\]
All projections in this step are tests of independence of continuum vectors. They need no discrete implementation.

If a torus of dimension \(p>0\) occurs, the same implication holds when \(k\) frequencies in its support have pairwise sup-distance greater than \(4k\). Indeed [C6, equation (5)](../reconstruction_20261226/dimension_count_flat.md) uses words on torus probes of length \(M=(4p+5)k+1\). The other factors merely supply the common power \(K_{\rm rest}^M\) since these probes are constant there. The interpolation consists of a cardinal Laurent polynomial on a cube of radius \(2k\) about each chosen frequency, times one vanishing factor per other cube. The exponent bound \(k(2k+1)\le4k^2\) is achieved by the zero-endpoint loops of C6. As proved there, for each selected frequency \(p_i\) and each lattice shift \(\|v\|_1\le k\) the resulting vectors, when tested on the union of the smaller frequency windows \(p_j+w,\ \|w\|_1\le k\), have only the \(p_i+v\) component, a nonzero scalar times \(K_{\rm rest}^M\) applied to the original coefficient at \(p_i\). Now use \(k\) more steps on the curved factors only. They preserve every torus frequency up to a nonzero heat scalar. The word rank within each tested component is at least \({k+d-p\choose d-p}\) by CG, or 1 if the torus is the whole space. Thus the ball contains at least \(kV_p(k){k+d-p\choose d-p}\) sites, where \(V_p(k)\) counts the integer one-norm ball in \(\mathbb Z^p\). This also has order \(k^{d+1}\).

An infinite joint level support has an infinite projection in at least one factor. The preceding lower bound then holds for every \(k\), with radius at most a fixed multiple of \(k\). Conversely a uniform \(o(k^{d+1})\) upper bound permits a single large \(k\) for which no site and no factor can have \(k\) such separated indices. A maximal separated subfamily covers each projection by at most \(k-1\) windows of radius \(4k\). Thus the size of every joint level support is at most a common finite \(T\). This proves the intermediate restriction.

## 5. Counting dimensions inside levels

Assume (1), so that the preceding \(T\) exists. Let \(E_S=\operatorname{span}\{h_x:x\in S\}\). Every \(E_{B_T(x)}\) contains the actual continuum constant 1. To see this, the constant component of \(h_x\) is 1 and the eigenvalue 1 is simple. A polynomial in \(K\) of degree at most \(T\) retains that component and kills every other multiplier in the finite row support. Each \(K^j h_x\) lies in \(E_{B_j(x)}\). Degeneracies in positive energies do not affect this argument.

Define the total level \(l\) to be the sum of the curved degrees and the lattice one-norm of the torus frequency, and write \(G_l\) for the sum of all joint spaces with that total. Use complexification for torus characters. Products of at most \(l\) probes span \(F_l=\bigoplus_{j\le l}G_j\) by Section 2 and the torus character rule. Since \(K\) maps each \(F_l\) onto itself, length-\(l\) words from 1 span \(F_l\), by induction and the availability of the unit. Consequently
\[
                    F_l\subseteq E_{B_{T+l}(x)}
                          \quad\text{for every }x,l.
\]
Put \(g_l=\dim G_l\) and \(I_l=\{y:\Pi_{G_l}h_y\ne0\}\). Projection gives
\[
                    |I_l\cap B_{T+l}(x)|\ge g_l.                \tag{5}
\]
The factor \(g_l\) accounts for the large multiplicities of spherical and projective harmonics. Each row belongs to at most \(T\) of the \(I_l\).

Fix \(o\). Count the pairs in (5) for \(x\in B_R(o)\) and \(0\le l\le R\). A fixed \(y\in I_l\) can be counted at most \(C(1+T+l)^dL(1+T+l)\) times for this \(l\) by (1). Thus
\[
        \frac{|B_{2R+T}(o)|}{|B_R(o)|}
              \ \ge\ \frac1{CT}\sum_{l=0}^R
                     \frac{g_l}{(1+T+l)^d L(1+T+l)} .          \tag{6}
\]
The partial sums \(\sum_{l\le j}g_l\) are at least \({j+d\choose d}\) by CG, or directly by ordinary coordinate monomials. Summation by parts in (6) gives divergence, since successive decreases of the reciprocal denominator are at least \(c_1(1+T+l)^{-d-1}/L(1+T+l)\) by monotonicity. For large \(R\), \(2R+T\le3R\). Thus \(|B_{3R}(o)|/|B_R(o)|\) eventually exceeds \(3^{d+2}\) at every radius, contradicting (1) by iteration. This proves CS. \(\square\)

The proof separates three effects. Ordinary algebraic independence forces the underlying power \(d\). The two-insertion loops force a uniform bound on the number of levels per row whenever growth is \(o(k^{d+1})\). Counting the ranks required **within** those levels then excludes the matching power and the envelopes in (1). These conclusions concern one fixed positive step throughout.

## 6. A complementary bounded-degree realization for complex projective spaces

**Corollary CS-P.** The comparison on \(\mathbb{CP}^q\) exists at every positive time and every finite complete spectral cutoff on a countably infinite bounded-degree graph with edges of any prescribed positive length. The transition has finite propagation, is reversible, stochastic and positive semidefinite, and has the complete matched band. This follows from [TN](../reconstruction_20261226/dimension_bands_sphere.md) once a compatible real basis is chosen. In particular \(\mathbb{CP}^2\) exhibits both the restriction of CS and existence on an exponential-growth graph. No claim of optimal graph growth is made.

Here are the required labels. On the unit sphere in \(\mathbb C^j\) use complex harmonics of bidegree \((p_j,q_j)\) in \(z,\bar z\), with \(p_j,q_j\ge0\). They come from polynomials killed by \(\sum_i\partial_{z_i}\partial_{\bar z_i}\). At \(j=1\), at least one of \(p_1,q_1\) is zero. Given one such harmonic \(h(x)\) on \(\mathbb C^j\) of bidegree \((p,r)\), extend it to \(\mathbb C^{j+1}\) at any bidegree \((p+a,r+b)\), \(a,b\ge0\), by
\[
     h(x)\sum_{\ell=0}^{\min(a,b)}
                 c_\ell |x|^{2\ell} z^{a-\ell}\bar z^{b-\ell},
  \qquad c_0=1,\quad
  c_{\ell+1}=-\frac{(a-\ell)(b-\ell)}
                         {(\ell+1)(p+r+j+\ell)}\,c_\ell .
\]
Indeed applying the complex second-derivative sum to \(|x|^{2s}h(x)\) gives \(s(p+r+j+s-1)|x|^{2s-2}h(x)\), so consecutive contributions cancel. The extension is nonzero by the distinct bidegrees in the last variable.

After restriction to the sphere and writing \(x=|x|\omega\), the extension separates into \(h(\omega)\) times a function of \(|x|\) and the last angle. Orthogonality at fixed top bidegree follows from lower angular orthogonality. Different top bidegrees are distinguished by their total degree or the common phase weight \(p_j-q_j\). For completeness let \(P_j(p,r)={p+j-1\choose j-1}{r+j-1\choose j-1}\) for nonnegative indices and zero otherwise. The dimension of the bidegree harmonics is
\[
                         P_j(p,r)-P_j(p-1,r-1).
\]
Indeed induction gives the decomposition into harmonic polynomials and \(|x|^2\) times lower bidegree, using the positive derivative coefficient above on the successive harmonic summands. Summing these dimensions over \(0\le p\le p',\,0\le r\le r'\) gives \(P_{j+1}(p',r')-P_{j+1}(p'-1,r'-1)\). Thus all the extensions exhaust the top space. Normalization can be chosen with conjugation interchanging the two chains of indices.

On \(\mathbb{CP}^q\) retain just \(p_{q+1}=q_{q+1}\), by common phase invariance. A real orthonormal basis is obtained by real and imaginary parts with the usual \(\sqrt2\) factors on distinct conjugate pairs and the real members on fixed chains. Label a chain by
\[
     p_j+q_j\quad(1\le j\le q+1),\qquad
     |p_j-q_j|\quad(2\le j\le q),
\]
adding one to each component for the convention in TN. The first absolute difference is already the first total and the last difference is zero. There are \(2q\) components and the multiplicity per label is uniformly bounded, since each pair is determined up to interchange.

A nonzero real triple of basis members has some nonzero complex triple after expanding conjugate pairs. The separated form shows by successive integration that at each lower sphere the corresponding angular triple also has nonzero integral. At each such stage the three total degrees obey the triangle inequalities by polynomial degree and orthogonality. The three signed common phase weights sum to zero by rotational invariance. Thus the change in each displayed label between the two unobserved members is bounded by the total degree of the observed member at that stage, at most its top total degree. This proves precisely the finite label-change condition of TN and hence CS-P. \(\square\)
