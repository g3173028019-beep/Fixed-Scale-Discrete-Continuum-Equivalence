# First-band entropy beyond the square torus

Let a closed connected Riemannian manifold have first positive Laplace
energy \(E\) of multiplicity \(m\). Observe the constant and that **whole**
eigenspace, with no higher levels in the cutoff. Write \(F=(f_1,\ldots,f_m)\)
for an orthonormal basis, \(G\) for the transported real marks,
\(T=Et\) and \(\rho=e^{-T}\). Use the all-order positive-gap comparison
and the entropy rate of the actual mark process, in nats per step.

**Theorem.** Suppose a [signed witness F](../dcet2/lead_frame.md)
exists in the prescribed placement dimension. At any fixed positive
spacing the infimum of the entropy rate, divided by \(T\rho\), has
the following limits as \(T\to\infty\).

| Step constraint | Limit | Range proved |
|---|---:|---|
| Complete upper cutoff | \(\sqrt{m-1}\) | \(m\ge2\) |
| Complete upper cutoff, simple first eigenvalue | \(1/2\) | \(m=1\) |
| Also \(P\succeq-cI\) for any fixed \(0<c<1\) | \(\sqrt m\) | \(m\ge1\) |
| Absolute complementary norm below \(\rho\) | \(\sqrt m\) | \(m=1\) or \(m\ge3\) |
| Positive semidefinite | \(m/(\sqrt{m+3}-1)\) | \(m\ge4\), also \(m=1,2\) |

The lower bounds require no witness. The last lower bound holds for
all \(m\ge2\), and the absolute-norm lower bound holds also at \(m=2\).
See [the low-multiplicity bounds](low-entropy.md) for the two unresolved sharp constants. The upper bounds
allow finite alphabets of unrestricted size and do not require uniform
jump caps as time grows. Each exact model uses a finite time and the
prescribed spacing.

For \(m\ge2\) the distinction between the general and fixed-floor
coefficients is a loss of **one** variance direction. This count
depends on reversibility and the upper
cutoff. It is independent of homogeneity, the pointwise norm of \(F\),
the tensor \(\tau_{ijk}=\int f_i f_j f_k\) and the ratio of the next
energy to \(E\), provided the first positive level is isolated.
For example on the unit four-sphere \(E=4\), \(m=5\), so the respective
coefficients are \(2,\sqrt5,\sqrt5,5/(\sqrt8-1)\), multiplying
\(4t e^{-4t}\). The five-coordinate witness follows from
[H9](../dcet22/hom_low.md) and F.

## 1. General lower bounds

The quadratic rule and compression give
\[
  PG=\rho G,\qquad P(GG^{\mathsf T})=I+\mathcal E,\qquad
             \|\mathcal E\|_{L^2({\rm HS})}=O(\rho).
\]
Indeed \(P(G_iG_j)=U K_t(f_if_j)\), and the centered product starts at
energy at least \(E\). This estimate accommodates nonzero cubic moments.

Here are the details needed to extend the
[alternating-mode proof](alternation.md). Assume \(h=O(T\rho)\).
For an atom of mass \(b\), with row probability \(q\), the spectral
inequality \(P^2\preceq \rho I-(1-\rho)P+2(1-\rho)\Pi_1\) and
entrywise positivity give \(\mathbb E q^2\le(\rho+2b)b\).
The inequality follows on the interval \([-1,\rho]\) and at the
constant eigenvalue. Since \(h\ge\sum\mathbb E[q(1-q)]\), all atoms
of mass at most \(2/5\) have total mass \(O(T\rho)\). There are at
most two others. Under the fixed spectral floor the norm on centered
functions is at most \(c<1\) eventually, so
\(\sum\mathbb E q^2\le c^2+(1-c^2)\sum b^2\). Then a single mark has
mass \(1-O(T\rho)\).

Project \(G\) orthonormally to \(Z\) in \(k=m-1\) directions perpendicular
to the difference of the two common marks, or take \(k=m\) in the
one-mark case. Their common projection \(z_0\) is \(O(\sqrt{T\rho})\)
by centering. Put
\[
    L_0=\rho^{-1/2}/T^2,\qquad A=\{|Z|>L_0\},\qquad
    b_0=\mathbf1_{A^c} Z=z_0+d .
\]
Here \(\mathbb E|d|=o(\sqrt\rho)\) and \(\mathbb E|b_0|^2=o(1)\),
since \(d\) vanishes on the common marks and has size at most
\(L_0+|z_0|\). Entrywise positivity and the upper cutoff give
\(|\langle d,Pd\rangle|\le(\mathbb E|d|)^2+\rho\mathbb E|d|^2=o(\rho)\).
Thus \(\langle b_0,Pb_0\rangle\ge-o(\rho)\), and
\[
    \langle \mathbf1_A Z,P(\mathbf1_A Z)\rangle\ge k\rho-o(\rho).
\]
With \(u=Z/|Z|\) on \(A\), reversibility, the arithmetic-geometric
mean inequality on the two radii, and row Cauchy bound this by
\[
   \mathbb E\left[\mathbf1_A\sqrt{(P|Z|^2)\,
                                   u^{\mathsf T}P(ZZ^{\mathsf T})u}\right]
   \le \sqrt k\,\Pr(A)+O(\rho\sqrt{\Pr(A)}).
\]
The last estimate follows by bounding the square root by the tangent
linear form at \((k,1)\), then applying Cauchy to
\(\mathbb E[\mathbf1_A\|\mathcal E\|]\). The restriction to \(A\)
makes this error \(o(\rho)\), even when the centered product has a
first-level component.

The row probability \(q_A\) is at most
\(\rho T^4(m+\sqrt m\|\mathcal E\|_{\rm HS})\).
Consequently
\[
    h\ge\mathbb E[-q_A\log q_A]\ge
       \Pr(A)(T-4\log T-\log m)-O(\rho).
\]
For the last term use \(q_A\le1\) and \(\log(1+x)\le x\).
This proves the lower bounds for \(k\ge1\). Section 5 treats the unrestricted case with \(m=1\).

### Positive semidefinite steps

Use the [weighted angular argument](entropy-extension.md) with the
actual normalizer
\[
  D_0=\mathbb E[|G|^2|G'|^2]=\langle |F|^2,K_t|F|^2\rangle
                              =m^2+O(\rho).
\]
The prime indicates the next mark. Under the pair law reweighted by
\(|G|^2|G'|^2/D_0\), write \(s\) for the dot product of the two unit
directions, \(\ell=\mathbb E_w s\), \(b_2=\mathbb E_w s^2\).
Compression on each quadratic gives
\(b_2=D_0^{-1}\sum_{ij}\langle f_i f_j,K_t(f_i f_j)\rangle
=1/m+O(\rho)\).
For \(m\ge2\), positive semidefiniteness on the weighted traceless
cubic tensor gives \(\mathbb E_w s^3\ge3\ell/(m+2)\). Applying
\((1-s)(s-r)^2\ge0\) and minimizing in \(r\) gives
\[
    (1-\ell)(b_2-3\ell/(m+2))\ge(\ell-b_2)^2,
    \qquad \ell\le\lambda_m+o(1),\quad
    \lambda_m=\frac{\sqrt{m+3}-1}{m}.
\]
Projection onto the first eigenspace in the positive form gives
\(\ell\ge \rho(\mathbb E|G|^3)^2/(m D_0)\) by the trace inequality.
For the one-mark case above use \(Z=G\). Then
\(\mathbb E[\mathbf1_A|G|^2]=m-o(1)\), so Hölder yields
\[
        \Pr(A)\ge(m-o(1))^3/(\mathbb E|G|^3)^2
                   \ge(\lambda_m^{-1}-o(1))\rho .
\]
The same entropy estimate finishes this case. At \(m=1\) the
fixed-floor bound already gives one.

## 2. Angular choices and their ranges

Use the finite angular rules of [the extension](entropy-extension.md)
in dimension \(k=m\) for the nonalternating construction or \(k=m-1\)
for the alternating construction. Write \(U=\sqrt k\,u\), with \(u\)
on the unit sphere. The kernel \(K(u,u')\) must be strictly positive.
Its constant, linear and quadratic multipliers are \(1,\lambda,0\),
where the quadratic space is traceless. Write
\[
              L=K-1-\lambda U\cdot U'.
\]
The residual kills every restriction of degree at most two. We need
its upper spectral bound strictly below \(\lambda\), or the analogous
absolute bound in the absolute-norm case. For positive semidefinite
steps we need also \(L\succeq0\).

For clarity, the degree-\(j\) multiplier of a rotational transition at
unit dot \(s\) is
\[
       A_j(s)=\mathbb E(s+i\sqrt{1-s^2}\,\xi_1)^j ,
\]
where \(\xi_1\) is a coordinate of a uniform perpendicular unit
vector, as proved in the extension. For \(k\ge3\) take \(s=1/\sqrt k\).
The third multiplier is \(-2/(k\sqrt{k})\). For \(j\ge4\), bounding
the modulus by its fourth power gives \(|A_j|\le6/[k(k+1)]\).
Both bounds are strictly below \(1/\sqrt k\) in magnitude.

For the positive semidefinite construction in \(k=m\ge4\) set
\[
 x=\sqrt{k+3},\quad r=1/(x+1),\quad a=2/(kx),\qquad
              s\sim a\delta_1+(1-a)\delta_r .
\]
Direct substitution gives the first multiplier \(\lambda_k\) and
second and third multipliers zero. For \(j\ge4\),
\[
 |A_j(r)|\le B_4=r^4+\frac{2r^2(1-r^2)}{k-1}
               +\frac{3(1-r^2)^2}{(k-1)(k+1)} .
\]
The identity
\[
 \frac{a-(1-a)B_4}{a}=
 \frac{(x^2+1)(x^2-x-4)}{(x+1)^2(x^2-2)}>0
\]
shows that every higher multiplier of the mixture is positive and
less than \(2a<\lambda_k\).

In both cases compose with the normalized polynomial density
\(C_N(1+u\cdot u')^N\). The smoothing multipliers are nonnegative,
bounded by one, and tend to one at degree one. Thus for sufficiently
large \(N\) the required strict bounds persist and \(\lambda\) can
approach the target. Use finite positive cubature exact through
degree \(\max(2N,6)\) to retain the polynomial action and the
interpolation properties below.

For \(k=2\) with just an upper cutoff, use a uniform regular octagon.
Mix its equal-neighbor walk with a small positive uniform refresh.
Before mixing, the multipliers are \(\cos(j\pi/4)\), \(0\le j<8\).
Thus \(\lambda\) approaches \(1/\sqrt2\), the degree-two multipliers
vanish and \(L\preceq0\). The negative multipliers are allowed for
the fixed-floor result since they are later multiplied by \(O(\rho)\).
For \(k=1\) take two fair signs with \(K=1+\lambda u u'\),
\(0<\lambda<1\), so \(L=0\) and \(\lambda\) can approach one.

**Two additional angular rules from the independent review.**
When \(m=2\) and positive semidefiniteness is required, use the uniform
regular pentagon and \(K=1+\lambda U\cdot U'\) with
\(0<\lambda<1/(2\cos(\pi/5))=(\sqrt5-1)/2=\lambda_2\).
All entries are strictly positive, the linear multiplier is \(\lambda\),
and the residual is zero. Although degree-six cubature fails, the
two-radius cubic interpolation in Section 3 still works. The ten
monomials \(z^a\bar z^b\), \(a+b\le3\), split by \(a-b\bmod5\)
into five pairs of radial degrees \(0,2\), \(1,3\), \(1,3\), \(2,3\)
and \(2,3\). Each pair is independent on two distinct positive radii.
The pentagon integrates the first three degrees exactly. This
attains the lower coefficient \((1+\sqrt5)/2\) at \(m=2\).

For the absolute complementary cutoff at \(m=2\), put \(z=\cos(2\pi/7)\)
and use a regular heptagon walk with holding probability
\(a=(1/2-z^2)/(1-z^2)\), otherwise jumping equally to its two
neighbors. The degree-two multiplier is zero. The first multiplier
\(a+(1-a)z\) is about \(0.6920\), and the absolute value of the
remaining multiplier \(a+(1-a)\cos(6\pi/7)\) is strictly smaller.
Indeed \(0.62<z<0.63\) gives \(0.17<a<0.19\), and
\(-0.91<\cos(6\pi/7)<-0.90\) suffices. Add an arbitrarily small
uniform refresh. Degree-six cubature holds. This gives an upper
coefficient \(1/(a+(1-a)z)\), leaving a gap to \(\sqrt2\).

## 3. Prescribing the cubic tensor

Set \(p=\rho/\lambda\), \(R=p^{-1/2}\). All cell laws use a common
component of mass \(1-p\) and a rare component of mass \(p\).
For the nonalternating case use zero and \(G=R X\) with \(X=r U\),
where \(r>0\) has independent equiprobable squared values
\(1-\delta,1+\delta\). For the alternating case use the two signs
and \(X=(b v,r U)\) of
[Section 4 of the extension](entropy-extension.md), with
\[
   q=1-p+\rho,\qquad a^2=\rho/(q+\rho),\qquad b^2=q/(q+\rho).
\]
The common marks are \(\pm a e_1/\sqrt{1-p}\). The independent
scalar \(v\) has a fair sign and the same squared law as \(r\).
In both cases choose \(\delta>0\) fixed with
\(k\lambda\delta<\min K/4\), and in the alternating case also
\(\sqrt{\lambda(1+\delta)}<1\).

Call this reference rare law \(\nu_0\). It has zero first and third
moments. No polynomial of degree at most three vanishes on its support
except the zero polynomial. Indeed, in the angular variables exactness
of degree six extends vanishing at cubature nodes to vanishing on
each whole sphere of the two radii. Vanishing on both would require
the product of the two defining quadrics as a factor. One can see
divisibility by a single sphere equation by division in the last
variable and evaluation on its two roots over the open ball.
For one angular dimension there are simply four distinct points.
In the alternating case first use the four distinct scalar values to
separate coefficients in \(v\). The regular octagon integrates degree
six by the finite Fourier sum.

Invert the Gram matrix of monomials through degree three to find a
bounded real function \(H(X)\) orthogonal to degrees zero through two
under \(\nu_0\) with
\(\mathbb E_0[X_iX_jX_l H]=\tau_{ijl}\).
The bounds are uniform as \(b\to1\). Use the actual rare law
\[
           d\nu=\ell(X)d\nu_0,\qquad \ell=1+H/R .
\]
This is positive for large \(T\). The mean and covariance of the
marks stay fixed and \(\mathbb E G_iG_jG_l=\tau_{ijl}\) exactly,
since \(pR^3=R\).

For the auxiliary vector \(Z\) use the cell prescription of the
extension with this actual law. Explicitly, take a bounded conditional
mean \(d(X)\) on the rare outcomes satisfying
\[
 \mathbb E_\nu d=0,\qquad \mathbb E_\nu X_i d=0,\qquad
 \mathbb E_\nu X_iX_jd=M_{ij},
\]
by degree-two Gram inversion. Take rare conditional second moment
\(R(BI+\sum_i(\Sigma^{-1}X)_i D_i)\) with
\(\Sigma=\mathbb E_\nu XX^{\mathsf T}\) and \(B\) large as in the
extension. The common outcomes have mean zero and second moment
\((1-B/R)I/(1-p)\) at every sign. Use fair auxiliary signs to realize
the covariances. These choices give all of F8.

For each rare outcome replace the weight of the extension by
\[
       w=\frac{1-d(X)^{\mathsf T}V^{-1}(Z-d(X))}{\ell(X)},\qquad
           V=\operatorname{Cov}(Z\mid X).
\]
Now \(\mathbb E[w Z\mid X]=0\) and
\(\ell(X)\mathbb E[w\mid X]=1\). Thus each weighted angular or sign
inner product against a mark polynomial uses the symmetric reference
law, as required to annihilate the F1 inputs. Also
\(w=1+O(R^{-1/2})\), and
\(\ell(X)\mathbb E[w^2\mid X]=1+O(R^{-1})\).
The angular correction still has upper norm bound strictly below
\(\rho\) by a fixed relative margin, with the analogous absolute or
positive semidefinite properties whenever claimed. In the alternating
case the function
\(\phi=b\mathbf1_C\sigma/\sqrt{1-p}-a\mathbf1_A wv/\sqrt p\)
remains orthogonal to \(1,G_i,G_iG_j,Z,G_i Z\) by the same weighted
identities. Here \(C,A\) denote the common and rare components.

## 4. A positive correction for arbitrarily small energy gaps

Let the next reached energy above \(E\) be \(E'>E\), and choose
\(1<\gamma<E'/E\). Use F with the
[squared high channel](entropy-cost.md) and eigenvalue \(\rho\)
on the first level. In the notation of the extension let
\(B_t^\circ\) be its cell averaging matrix,
\(D=\sum_{j=0}^{6l} B_{\rm cell}^j\), and \(d_0=6l+1\).
Then \(D\alpha=d_0\alpha\), \(D\succeq I\), and
\(\|B_t^\circ|_{\alpha^\perp}\|\le\rho/4\). Define \(f=1\) on
the common component and \(f=\sqrt R\) on the rare component.
The high term in the divided entries of F §5 is bounded by
\(C_1\rho^\gamma D_{xz} f f'\), by the bounds for the auxiliary signs.

Add to those entries
\[
               C_2\rho^\gamma (D-d_0 B_t^\circ)_{xz} f f',
                         \qquad C_2>C_1 .
\]
This operator is positive semidefinite since its cell factor kills
\(\alpha\) and is positive on \(\alpha^\perp\) for late \(T\).
Its norm is \(O(\rho^\gamma)=o(\rho)\) because
\(\mathbb E f^2=1-p+pR=O(1)\). It annihilates the required inputs.
For \(Z,G_i Z\) the \(f\)-weighted conditional expectation vanishes
componentwise. For the marks, their products and the unit it is a
cell-independent scalar, giving a multiple of \(\alpha\) in counting
coordinates. Thus both propagation and compression are retained.
The norm estimate and the fixed relative spectral margins preserve
the cutoff. There is no requirement that \(E'/E>3/2\).

Indeed the term with \(D\) dominates the entire high error, and the
subtraction relative to the cell mean is at most
\(C_2d_0\rho^\gamma R=o(1)\). Use the angular correction from the
extension with the new \(w\). In the alternating case subtract
\((q-C_3\rho^\gamma)(B_t^\circ)_{xz}\phi\phi'\), a negative
semidefinite correction, taking \(C_3>2C_2d_0+1\).
For common equal signs the resulting low term before the new
positive correction has relative size
\(C_3\rho^\gamma b^2/(1-p)\). This absorbs the common subtraction
\(C_2 d_0\rho^\gamma\). Opposite signs have relative size
\(2+o(1)\). Common-rare pairs have size at least
\(1-\sqrt{\lambda(1+\delta)}-o(1)>0\).
For rare pairs the first sign coordinate cancels to \(o(1)\) by
\(\rho b^2=q a^2\), and the relative angular part is
\[
                  K(u,u')+\lambda(rr'-1) U\cdot U'+o(1)>0 .
\]
In the nonalternating construction only this last angular estimate
and the unchanged unit term on pairs involving zero are needed.
These estimates prove entrywise positivity, including the new
correction. The supports stay within the same cell propagation bound,
with every within-cell pair communicating.

In the alternating case the probability of equal successive common
signs is \(O(\rho^\gamma)\) after stationary averaging, since
\(\langle\alpha,D\alpha\rangle=d_0\). The entropy estimate in the
extension now yields, for either construction,
\[
              h\le H_{\rm bin}(p)+O(p)+O(T\rho^\gamma)
                =(\lambda^{-1}+o(1))\,T\rho .
\]
First take \(T\) large with all angular data fixed, then take
\(\lambda\) arbitrarily close to its target. This proves the stated
upper bounds in exactly the witness placement dimension.

## 5. One simple mode still costs half a unit

For \(m=1\) the projection perpendicular to the alternating contrast
has dimension zero. A different argument gives a strictly positive
coefficient. If only one common mark remains, Section 1 already gives
the lower coefficient one. Otherwise write the two common marks as
\(g_\pm=b_0\pm a_0\), with masses \(p_\pm>2/5\). Let \(C\) be their
union, \(S\) its complement, \(p=\Pr(S)\), and
\(\sigma=\mathbf1_{\{G=g_+\}}-\mathbf1_{\{G=g_-\}}\).

We have \(p=O(T\rho)\). If \(p=0\) the two centered marks span the
one-dimensional centered space of that binary partition and
\(PG=\rho G\) forces a binary transition entropy bounded away from
zero for late times, a contradiction. The bound on row probabilities in Section 1,
applied to \(S\) and Jensen under the row law reweighted by
\(P\mathbf1_S/p\), gives \(h\ge p\log(1/(\rho+2p))\), so \(p=O(\rho)\).
For either common mark of mass \(b\), keep the term in \(P\) in the
spectral inequality of Section 1. Its one-step repeat probability
in stationarity is at most \(2b^2-b+h/(1-\rho)\).
This forces \(p_\pm=1/2+O(T\rho)\) and repeat probability \(O(T\rho)\).

Write \(G_C=\mathbf1_C G\), \(G_S=\mathbf1_S G\).
The common marks are bounded by their second moment and mass.
Centering gives \(|b_0|\le\sqrt p+O(T\rho)\). Since almost all common
pairs alternate,
\[
    \langle\sigma,P G_C\rangle=-a_0+O(T\rho),\qquad
    |\langle\sigma,P G_S\rangle|\le\mathbb E|G_S|\le\sqrt p .
\]
Using \(PG=\rho G\) gives \(|a_0|\le\sqrt p+O(T\rho)\).
In particular both common marks are \(O(\sqrt\rho)\), so the repeat
error in their quadratic form is now \(o(\rho)\). Thus
\[
   \langle G_C,P G_C\rangle=b_0^2-a_0^2+o(\rho)\ge-p-o(\rho).
\]
On rare pairs use \(GG'\le(G^2+G'^2)/2\) and reversibility to get
\(\langle G_S,P G_S\rangle\le\mathbb E[\mathbf1_S P G^2]
\le p+O(\rho\sqrt p)\). Subtracting the two quadratic forms yields
\[
 \rho=\langle G_S,P G_S\rangle-\langle G_C,P G_C\rangle
                    +2\rho\|G_C\|_2^2\le2p+o(\rho).
\]
The entropy estimate for \(p\) proves the lower coefficient \(1/2\).

For attainment fix \(1<\lambda<2\), \(p=\rho/\lambda\), \(R=p^{-1/2}\).
Use just the scalar part of the alternating construction with
\[
       a^2=\rho/2,\qquad b^2=1-a^2,\qquad
                    q=(1-p+\rho a^2)/b^2 .
\]
The common marks are \(\pm a/\sqrt{1-p}\), the four rare marks
are \(R b v\), and \(\delta>0\) is so small that
\((\lambda/2)(1+\delta)<1\). The four values of \(v\) permit cubic
interpolation exactly as in Section 3. Use the same \(\phi\) and
positive correction as in Section 4, omitting the angular correction.
The common sign cancellation is exact since
\(\rho a^2-q b^2=-(1-p)\). The limiting coefficient of \(\sigma v'\)
on common-rare pairs is
\[
         \lim_{T\to\infty}\frac{(\rho+q)ab}{\sqrt{p(1-p)}}
                 =\sqrt{\lambda/2},
\]
and that of \(v v'\) on rare pairs is
\(\lim(\rho b^2-q a^2)/p=\lambda/2\). Both leave a strict positive
margin with the chosen radii. The \(w\) factors change these estimates
by \(o(1)\). All other propagation, cutoff and entropy arguments are
unchanged. Taking \(\lambda\uparrow2\) proves the claim.
