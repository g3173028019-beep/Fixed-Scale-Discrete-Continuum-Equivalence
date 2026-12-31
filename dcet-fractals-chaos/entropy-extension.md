# Sharp entropy costs and the effect of negative spectrum

Use the square four-torus and the eight orthonormal real marks of
[the alphabet construction](torus42.md). Put \(m=8\), \(\rho=e^{-t}\).
Write \(G\) for the transported mark vector. First consider the
radial condition
\[
                   |G|\in\{0,\sqrt{m/p}\}.
\]
Here \(p\) is the stationary probability of the nonzero sphere, by
\(\mathbb E|G|^2=m\). The separate coordinate pairs need not have equal
lengths. No bound on alphabet size is imposed.

**Result.** The infimum of the entropy rate of the mark process,
divided by \(t e^{-t}\), has the following limits.

| Reversible step | Zero plus one sphere | Arbitrary marks |
|---|---:|---:|
| General | \(\sqrt8=2.828427\ldots\) | \(\sqrt7=2.645751\ldots\) |
| Absolute complementary norm below \(\rho\) | \(\sqrt8\) | \(\sqrt8\) |
| Positive semidefinite | \(8/(\sqrt{11}-1)=3.453299\ldots\) | \(8/(\sqrt{11}-1)\) |

The upper bounds use five placement coordinates, any prescribed positive
spacing, finite alphabets and the full upper spectral cutoff. None
claims 42 marks. The general lower bound \(\sqrt7\) is proved in
[the alternating-mode lower bound](alternation.md). The construction in Section 4
saves one angular direction by using a nearly alternating pair of
marks. It uses negative spectrum near \(-1\).

## 1. A two-time obstruction

Write \(G'\) for the next mark. The [quadratic rule](alphabet-lower-review.md)
gives \(P|G|^2=m\), so the indicators of the sphere are iid Bernoulli
of parameter \(p\). Conditional on both marks being on the sphere,
put \(u=\sqrt{p/m}\,G,\ v=\sqrt{p/m}\,G'\) and \(s=u\cdot v\). In this
section expectations of \(s\) are under that conditional law. Then
\[
 \mathbb E s=\lambda:=\rho/p,\qquad
 \mathbb E s^2=b_\rho:=\tfrac18+\tfrac34\rho^2+\tfrac18\rho^4 .
\]
Indeed \(\mathbb E(G\cdot G')=m\rho\) before conditioning, and
\(\mathbb E(G\cdot G')^2\) agrees with the continuum value by the
propagated quadratic rule and compression. In the continuum the dot
product is twice the sum of four independent cosines of heat increments.
Its second moment is \(8+48\rho^2+8\rho^4\).
Thus \(\lambda\le\sqrt{b_\rho}\).

If \(P\) is positive semidefinite, put
\[
 T_{ijk}(u)=u_i u_j u_k-
  (u_i\delta_{jk}+u_j\delta_{ik}+u_k\delta_{ij})/(m+2).
\]
Extend each component by zero at the origin. Its one-step autocorrelation
is nonnegative. Summing and using
\(\langle T(u),T(v)\rangle=s^3-3s/(m+2)\) yields
\(\mathbb E s^3\ge3\lambda/(m+2)\).
For any real \(r\), \((1-s)(s-r)^2\ge0\). Taking expectations and
minimizing in \(r\) gives
\[
       (1-\lambda)(b_\rho-3\lambda/10)\ \ge\ (\lambda-b_\rho)^2 .
\]
Consequently \(\limsup\lambda\le\lambda_*=(\sqrt{11}-1)/8\) in the
positive semidefinite case.

These probability bounds give entropy-rate bounds. In each row the
conditional mean of the successor unit direction given a sphere hit
has norm at most \(\lambda\), by \(PG=\rho G\). Each such atom therefore
has probability at most \((1+\lambda)/2\). Conditioning on the hidden
site gives
\[
     h(G)\ge H_{\rm bin}(p)+p\log\bigl(2/(1+\lambda)\bigr).
\]
Any sequence with bounded \(h(G)/(t\rho)\) has \(p\to0\). Monotonicity
of binary entropy near zero and \(p=\rho/\lambda\) give the claimed
lower coefficients.

## 1a. Removing the sphere assumption for positive semidefinite steps

Allow any mark law. Reweight the stationary one-step pair by
\[
                    |G|^2|G'|^2/m^2 .
\]
This is a probability law because \(P|G|^2=m\). Take \(u,v\) to be
the two unit directions under this law. Zero marks have zero weight.
With \(s=u\cdot v\) again, the weighted second moment is exactly
\(b_\rho\). Applying positive semidefiniteness to the components of
\(|G|^2 T(u)\), defined as zero at the origin, gives the same
cubic inequality. Hence the weighted mean \(\bar s\) satisfies
\(\bar s\le\lambda_*+o(1)\). On the other hand, retaining the
orthonormal eigenfunctions \(G_j\) with eigenvalue \(\rho\) in the
quadratic form of \(P\) gives
\[
 \bar s=\frac1{m^2}\sum_i\langle |G|G_i,P(|G|G_i)\rangle
 \ \ge\ \frac{\rho}{m^2}\|\mathbb E |G| GG^{\mathsf T}\|_F^2
 \ \ge\ \frac{\rho}{m^3}(\mathbb E |G|^3)^2 .
\]
The last estimate uses the trace. All moments here are finite at each
fixed time since \(\rho |G|\le\sqrt m\) by Jensen.

It suffices to study sequences with \(h(G)=O(t\rho)\). They satisfy
\(\mathbb E|G|=O(\sqrt\rho)\). Indeed, write \(\delta_x\) for the row
mass away from its most probable mark. The triangle inequality and
\(P|G|^2=m\) give
\[
   (1-\rho)\mathbb E|G|\le 2\sqrt m\,\mathbb E\sqrt{\delta_x}.
\]
The row entropy \(H_x\) is at least both \(\delta_x\) and
\(-\delta_x\log\delta_x\). On \(\delta_x\le\sqrt\rho\) use
\(\delta_x\le2H_x/t\) and Cauchy. On the complement use
\(\sqrt{\delta_x}\le\rho^{-1/4} H_x\). Since
\(\mathbb E H_x\le h(G)\), the stated estimate follows.

Fix \(\eta>0\) small and let \(A=\{|G|>\eta/\sqrt\rho\}\).
Then \(\mathbb E[\mathbf1_A |G|^2]\ge m-O(\eta)\), so Hölder gives
\[
      \Pr(A)\ge\frac{(m-O(\eta))^3}{(\mathbb E|G|^3)^2}
           \ge \frac{\rho(1-O(\eta))}{\lambda_*+o(1)} .
\]
Every row assigns \(A\) probability at most \(m\rho/\eta^2\).
Its entropy is at least its probability of \(A\) times
\(t-\log(m/\eta^2)\). Average, let \(t\) grow, then send \(\eta\)
to zero. The resulting lower coefficient \(1/\lambda_*\) matches
the five-coordinate construction below for arbitrary marks.

## 2. Angular kernels

Use normalized surface measure on the unit sphere in \(\mathbb R^m\).
A rotational transition at fixed dot product \(s\) takes \(u\) to
\(su+\sqrt{1-s^2}\,\xi\), with \(\xi\) uniform on the perpendicular
unit sphere. On spherical harmonics of degree \(k\) its multiplier is
\[
 A_k(s)=\mathbb E\bigl(s+i\sqrt{1-s^2}\,\xi_1\bigr)^k ,
\]
where \(\xi_1\) is any one perpendicular coordinate. To see the scalar
action, Taylor expand a homogeneous harmonic polynomial at \(su\).
Odd perpendicular moments vanish. Even moments of order \(2j\)
contract derivatives to a constant times the \(j\)-th power of the
perpendicular Laplacian, by rotational symmetry. Harmonicity replaces
that power by \((-\partial_u^2)^j\), so every term is a scalar times
the value at \(u\). Testing the harmonic power
\(((u+i w)\cdot v)^k\) for unit \(w\perp u\) gives the formula.
In particular
\[
 A_0=1,\quad A_1=s,\quad A_2=(m s^2-1)/(m-1),\quad
 A_3=((m+2)s^3-3s)/(m-1).
\]

We need strictly positive polynomial transition densities \(K(u\cdot v)\)
with first multiplier \(\lambda>2/m\), second zero and absolute higher
multipliers at most \(2/m\). To construct them, first consider two
possibly singular laws of \(s\).

* For general reversible transitions take \(s=1/\sqrt m\) identically.
* For positive semidefinite transitions take
  \[
  r_*=\frac{\lambda_*-1/8}{1-\lambda_*},\qquad
  a=\frac{1/8-r_*^2}{1-r_*^2},\qquad
  s\sim a\delta_1+(1-a)\delta_{r_*}.
  \]
  The first two moments are \(\lambda_*,1/8\). The cubic inequality
  above is an equality, so the third multiplier vanishes. For \(k\ge4\),
  bounding the modulus in the formula for \(A_k\) by its fourth power
  gives
  \[
  |A_k(r_*)|\le r_*^4+
   \frac{2r_*^2(1-r_*^2)}7+\frac{3(1-r_*^2)^2}{7\cdot9}
     <0.062<\frac{a}{1-a}.
  \]
  The strict bounds follow already from \(0.231<r_*<0.232\) and
  \(a>0.075\). Thus all higher multipliers of the mixture are positive.

For either law, the same modulus bound with power two shows
\[
        |\mathbb E A_k(s)|\le
        \mathbb E[s^2+(1-s^2)/(m-1)]=2/m\qquad (k\ge2).
\]
Compose the rotational transition with the normalized polynomial
density \(C_N(1+u\cdot v)^N\). This kernel is positive semidefinite
by expansion into tensor powers, and its first multiplier tends to one
by concentration at \(s=1\). Its multipliers lie in \([0,1]\).
The composition multiplies the harmonic multipliers. It has a polynomial
density \(K\) of degree at most \(N\), since integrating out the
intermediate point leaves a rotation-invariant polynomial in \(v\).
It is everywhere strictly positive since the intermediate law is never
concentrated at the antipode of \(v\). Fix \(N\) large enough that the
first multiplier \(\lambda>2/m\). As \(N\) increases these multipliers
approach the respective upper values from Section 1.

Fix a finite positive cubature law \(\nu\) on the unit sphere exact
through degree \(\max(2N,4)\). Such a law follows by taking the
surface moment vector in the convex hull of the compact set of point
evaluation vectors. On \(L^2(\nu)\) put
\[
       L(u,v)=K(u\cdot v)-1-m\lambda\,u\cdot v .
\]
Then \(L\) kills all quadratic, linear and constant restrictions,
\(\|L\|\le 2/m\), and \(L\succeq0\) in the second construction.
Indeed restrictions of harmonics through degree \(N\) retain their
inner products and the kernel action by cubature. The orthogonal
complement is killed since the kernel is polynomial. This uses the
elementary harmonic decomposition of polynomials on a sphere, obtained
by successively subtracting traces of homogeneous tensors.

## 3. Exact lift through the signed frame

Fix the five-dimensional witness, cell slots and high transition from
[the late-time construction](entropy-cost.md), using the positive
semidefinite high channel in both cases. Keep the notation \(M_{ij},D_i\)
for the required conditional moments in [the cell problem](torus42.md).
In particular \(\sum_i M_{ii}=0\). For the target time choose
\[
          R=\sqrt{\lambda/\rho},\qquad p=R^{-2}.
\]
In each cell set \(G=0\) with probability \(1-p\), otherwise take
\(G=R U\), \(U=\sqrt m\,u\) with \(u\sim \nu\). The conditional
auxiliary vector \(Z\) on the sphere has mean and second moment
\[
 b(U)=\frac{m+2}{2m}\sum_{i,j} M_{ij} U_iU_j,\qquad
 \mathbb E[ZZ^{\mathsf T}\mid U]=R(BI+\sum_i U_iD_i).
\]
Take a common constant \(B\) so the parenthesis is at least \(I\).
At zero take mean zero and second moment \((1-B/R)I/(1-p)\).
Realize the laws by adding the covariance square root times fair
independent signs. The spherical fourth moment tensor is
\(m/(m+2)\) times the sum of the three delta pairings for \(U\).
Together with the vanishing trace this gives
\(\mathbb E_\nu b=0,\ \mathbb E_\nu U_i b=0,\
\mathbb E_\nu U_iU_j b=M_{ij}\).
Consequently all the orthonormality and third moments required by
[F8](../dcet2/lead_frame.md) hold, with \(Z=O(\sqrt R)\).

The angular transition must leave the propagated products \(G_i Z\)
unchanged as well as \(G_iG_j\). For each sphere outcome in its cell
write \(V=\operatorname{Cov}(Z\mid U)\) and introduce the scalar
\[
          w=1-b(U)^{\mathsf T} V^{-1}(Z-b(U)).
\]
Uniformly in cells, \(V\succeq (R/2)I\) for large \(R\), and
\[
 \mathbb E[w\mid U]=1,\qquad
 \mathbb E[w Z\mid U]=0,\qquad
 w=1+O(R^{-1/2}),\qquad
 \mathbb E[w^2\mid U]=1+O(R^{-1}).
\]

Use the symmetric cell matrix \(B_{t/s_0}\) from F, where \(s_0\)
is the witness time, with the adjusted domination powers of
[the late-time construction](entropy-cost.md). Denote this matrix by
\(B_t^\circ\). In the divided entries of F §5 add, only for two
sphere outcomes over cells \(x,z\), the term
\[
                (B_t^\circ)_{xz}\,w_x w_z L(u,v).
\]
For clarity, in cellwise \(L^2\) coordinates with counting measure on
the cells this correction is \(W(B_t^\circ\otimes L)W^*\), where
\((Wf)_x=\mathbf1_{\rm sphere}\,w_x f_x(u)\).
The adjoint takes a conditional expectation on the sphere against
\(p w_x\). It sends \(1,G_i,G_iG_j\) to polynomials of degree at most
two and sends \(Z,G_iZ\) to zero. Hence the correction kills all
these inputs cellwise. This preserves every propagated identity in
F1, including those with high inputs, and does not alter compression.
It acts entirely on the previously zero complementary channel.
Its norm is bounded by
\[
      p(1+O(R^{-1}))\,2/m < \rho
\]
for sufficiently late times. It is positive semidefinite in the second
construction, since \(B_t^\circ\) and \(L\) are then positive
semidefinite.

Entrywise, after division by the mean cell entry wherever positive,
the old low term including the constant, plus the new correction, is
\[
        1+m\lambda\,u\cdot v+w_xw_z L(u,v)
                  =K(u\cdot v)+O(R^{-1/2})
\]
on sphere pairs and is one elsewhere. The high contribution is
\(O(R\rho^{\gamma-1})=o(1)\) with \(3/2<\gamma<2\), as in the cited
construction. The strictly positive minimum of the fixed \(K\)
therefore gives entrywise positivity on the mean support. All other
entries vanish. The original cell support, bounded jumps at each
prescribed time and separated placement in five dimensions persist.
All pairs within a cell communicate, so every finite mark word occurs.

Finally
\[
    H_{\rm bin}(p)\ \le\ h(G)\ \le\
      H_{\rm bin}(p)+p H(\nu)
        =(\lambda^{-1}+o(1))\,t e^{-t}.
\]
First let \(t\) grow with the polynomial and cubature fixed, then
let \(N\) grow. This proves both upper bounds. All equalities of
observations hold at each chosen positive spacing and finite time.

## 4. Achieving the unrestricted coefficient with an alternating pair

Here the full cutoff is the upper interval \([\rho,1]\). A strongly
negative eigenvalue can make a common pair of marks almost alternate
while each of the eight observations still has the **positive**
eigenvalue \(\rho\). This permits the rare-to-rare angular transition
to operate in just seven dimensions.

### 4.1. The conditional law

Use the first angular construction of Section 2 in dimension \(k=7\).
Thus \(U=\sqrt{k}\,u\) and \(K,L,\nu\) are the corresponding polynomial
kernel, residual kernel and finite cubature. We have
\[
     L(u,v)=K(u\cdot v)-1-k\lambda\,u\cdot v,\qquad
     \|L\|\le 2/k<\lambda,\qquad
     \lambda\longrightarrow 1/\sqrt{k}
\]
as the smoothing degree increases. Fix the degree first. For the
chosen time set
\[
 p=\rho/\lambda,\quad R=p^{-1/2},\quad q=1-p+\rho,\qquad
 a=\sqrt{\frac{\rho}{q+\rho}},\qquad b=\sqrt{\frac{q}{q+\rho}}.
\]
In every cell use two components of the mark law.

* The common component \(C\), of probability \(1-p\), has a fair sign
  \(\sigma\), with \(G=(a\sigma/\sqrt{1-p},0,\ldots,0)\).
* The rare component \(A\), of probability \(p\), has mark
  \(G=R X\), where \(X=(b v,r U)\). Here \(r^2,v^2\) are independent
  and each uniform on \(1-\delta,1+\delta\). The sign of \(v\) is
  fair, \(r>0\), and \(u\sim\nu\) is independent of these variables.

Take \(\delta>0\) so small that
\[
             k\lambda\delta<\tfrac14\min K,\qquad
                    \sqrt{\lambda(1+\delta)}<1 .
\]
In the conditional cell space write
\[
 e_C=\mathbf1_C\sigma/\sqrt{1-p},\qquad
 e_A=\mathbf1_A v/\sqrt p .
\]
These functions are orthonormal and \(G_1=a e_C+b e_A\).
The other seven marks are orthonormal, orthogonal to \(G_1\), and
all linear and cubic moments vanish by symmetry.

The small independent radius variations permit all the quadratic
moments needed by F. Specifically, no nonzero polynomial of degree
at most two vanishes on the conditional support of \(X\). For fixed
\(v,r\), vanishing on the angular nodes implies vanishing on the
whole sphere by exactness on the square of the polynomial. Varying
the two radii eliminates the sole angular quadratic relation, and
the four values of \(v\) determine all degree-two polynomials in
that variable. Therefore there is a uniformly bounded vector function
\(d(X)\) with
\[
 \mathbb E_A d=0,\qquad \mathbb E_A X_i d=0,\qquad
                \mathbb E_A X_iX_jd=M_{ij},
\]
where \(\mathbb E_A\) denotes expectation conditional on the rare
component. This follows by inverting the finite Gram matrix, uniformly
as \(b\to1\).
On \(A\) give \(Z\) mean \(d(X)\) and second moment
\[
      R\left(B I+\sum_i(\Sigma^{-1}X)_i D_i\right),\qquad
      \Sigma=\mathbb E_A XX^{\mathsf T}=\operatorname{diag}(b^2,1,\ldots,1).
\]
Use the same sufficiently large constant convention for \(B\) as
before. On \(C\) give \(Z\) mean zero and second moment
\((1-B/R)I/(1-p)\) independently of the sign. These laws again
satisfy F8, since \(pR^2=1\) and \(\mathbb E_A X(\Sigma^{-1}X)^{\mathsf T}=I\).
Realize them using fair signs as in Section 3. In particular \(Z=O(1)\)
on \(C\), \(Z=O(\sqrt R)\) on \(A\). On \(A\) use the scalar \(w\)
from Section 3 with \(d(X)\) in place of \(b(U)\). It satisfies the
same estimates with conditioning now on \(X\).

### 4.2. Two corrections that preserve every propagated product

Retain the base transition and cell averaging matrix \(B_t^\circ\)
of Section 3, with the positive semidefinite high channel. Write
\(D=\sum_{j=0}^{6l} B_{\rm cell}^j\), where \(B_{\rm cell}\) is
the matrix named \(B\) in F §3. In particular \(D\succeq0\),
\(D\alpha=(6l+1)\alpha\), and
\[
          B_t^\circ\ \ge\ \rho D/[8(6l+1)]
\]
both entrywise and as quadratic forms. The high matrix between cells
is bounded in absolute value by a fixed constant times
\(\rho^\gamma D\), with \(3/2<\gamma<2\).

Use the angular correction of Section 3 on \(A\times A\), with
\((W f)_x=\mathbf1_A w f_x(u)\). The same proof applies by averaging
also over \(v,r\). Its absolute norm is at most
\(p(1+O(R^{-1}))\,2/k<\rho\).
In addition put
\[
  \phi=b e_C-a w e_A,\qquad
  D_t=q B_t^\circ-C_0\rho^\gamma D ,
\]
where \(C_0>0\) is a sufficiently large fixed constant chosen below.
Use \(w e_A=0\) on \(C\). Subtract
\[
                    (D_t)_{xz}\,\phi_x\phi_z
\]
from the divided entry for the two outcomes over \(x,z\).
For all sufficiently late times \(D_t\succeq0\) by the displayed
domination. Consequently this second correction is negative
semidefinite, even if the two corrections have overlapping ranges.

Within each cell \(\phi\) is orthogonal to
\(1,G_i,G_iG_j,Z,G_i Z\). In fact the terms involving \(Z\) vanish
by the conditional cancellation \(\mathbb E[wZ\mid X]=0\) on \(A\)
and the zero mean on each sign of \(C\). On the other terms \(w\)
can be replaced by one, leaving odd moments, independence of the
scalar sign and the angular variable, and the identity
\(\langle b e_C-a e_A,a e_C+b e_A\rangle=0\).
Thus both corrections annihilate the required F1 inputs and act
solely on the formerly zero complement. Their sum has upper bound
strictly below \(\rho I\), so no extra direction enters the cutoff.

### 4.3. Entrywise positivity and the cost of imperfect alternation

On the support of \(B_t^\circ\), write
\(\Delta_{xz}=C_0\rho^\gamma D_{xz}/(B_t^\circ)_{xz}
=O(\rho^{\gamma-1})\). Off that support all entries vanish.
The high contribution relative to the cell mean is uniformly
\(O(R\rho^{\gamma-1})=o(1)\), and on \(C\times C\) its absolute
size before dividing by the cell mean is at most \(C_1\rho^\gamma D_{xz}\)
for a fixed \(C_1\). There are three cases.

* On \(C\times C\), before adding the high term and before dividing
  by the cell mean, the entry equals
  \[
  (B_t^\circ)_{xz}(1-\sigma\sigma')
   +\frac{C_0 b^2}{1-p}\rho^\gamma D_{xz}\,\sigma\sigma'.
  \]
  Here \(\rho a^2-q b^2=\rho-q=-(1-p)\).
  Choose \(C_0>2C_1+1\). Equal signs have nonnegative entries,
  positive when \(D_{xz}>0\). Opposite signs have relative entry
  \(2+o(1)\). The local adjustment by \(D\) is important. The
  stationary probability of two successive common marks with equal
  sign is \(O(\rho^\gamma)\), since
  \(\langle\alpha,D\alpha\rangle=6l+1\). This estimate uses the
  stationary pair weights \(\alpha_x\alpha_z\) times the two conditional
  outcome probabilities and the divided entry.
* On \(C\times A\), after dividing by the mean, the entry is
  \[
    1+\sigma v'\frac{ab}{\sqrt{p(1-p)}}
                     [\rho+(q-\Delta_{xz})w']+o(1)
    =1+\sigma v'\sqrt{\lambda q/(1-p)}+o(1).
  \]
  This is uniformly positive by the choice of \(\delta\).
* On \(A\times A\) the first-coordinate coefficient of \(v v'\)
  is \((\rho b^2-(q-\Delta_{xz})a^2 w w')/p=o(1)\), since
  \(\rho b^2=q a^2\). Thus the relative entry equals
  \[
             K(u\cdot u')+
               k\lambda(rr'-1)\,u\cdot u' +o(1)>0 ,
  \]
  since \(|rr'-1|\le\delta\).

All errors are uniform after fixing the angular rule and radii.
This proves stochastic positivity. The constant is preserved and
the matrix is self-adjoint. All within-cell pairs communicate,
including equal common signs since \(D\) contains \(I\). The spacing,
placement and support conclusions of Section 3 follow unchanged.

Finally let \(M\) be the fixed number of distinct rare marks.
Condition on the preceding mark. The next component indicator costs
at most \(H_{\rm bin}(p)\) by stationarity. Rare successors cost at
most \(p\log M\) more, and a common successor following a rare mark
costs at most \(p\log2\) more. For two common marks, the second sign
is determined by the first and the indicator of a failure to alternate.
The latter event has probability \(O(\rho^\gamma)\). Hence
\[
 h(G)\le H_{\rm bin}(p)+p\log M+p\log2+
        H_{\rm bin}\bigl(O(\rho^\gamma)\bigr)
        =(\lambda^{-1}+o(1))\,t e^{-t}.
\]
Taking the angular smoothing degree arbitrarily large gives the
upper coefficient \(\sqrt7\). The reduction from \(\sqrt8\) is
accomplished by the alternating pair, while the rare directions
continue to carry nearly all the variance.

## 5. A gap above \(-1\) rules out the saving

More generally, fix any \(0<c<1\) and require \(P\succeq-cI\) along
with the complete upper cutoff. The sharp coefficient returns to
\(\sqrt8\) even with arbitrary marks. Section 3 achieves it with
absolute complementary norm below \(\rho\).

For the lower bound take \(h(G)=O(t\rho)\). At sufficiently late
times \(\|P|_{1^\perp}\|\le c\). If \(p_a\) is the mass of mark \(a\)
and \(q_a=P\mathbf1_{\{G=a\}}\), then
\[
   \sum_a\mathbb E q_a^2\le c^2+(1-c^2)\sum_a p_a^2 .
\]
Since \(h(G)\ge 1-\sum_a\mathbb E q_a^2\), a single mark \(g\) has
mass tending to one. Let \(S=\{G\ne g\}\), \(p=\Pr(S)\), \(q=P\mathbf1_S\).
Then \(p=O(t\rho)\). The spectral inequality
\(P^2\preceq\rho I-(1-\rho)P+2(1-\rho)\Pi_1\), with \(\Pi_1\) the
constant projection, follows by testing the interval \([-1,\rho]\)
and the eigenvalue one. It gives \(\mathbb E q^2\le p(\rho+2p)\)
by entrywise positivity. Jensen under the law reweighted by \(q/p\)
now yields
\[
      h(G)\ge\mathbb E[-q\log q]\ge p\log(1/(\rho+2p)),
\]
so \(p=O(\rho)\).

The constant mark satisfies \(|g|=O(\sqrt p)\) by centering. Set
\(E_x=P(GG^{\mathsf T})(x)-I\). The quadratic rule gives
\(\|\|E_x\|\|_{L^2}=O(\rho^2)\), since each centered continuum
product has energy at least two. By conditional Cauchy in the
direction of \(P(\mathbf1_S G)\),
\[
             |\rho G-g(1-q)|^2\le q(1+\|E_x\|).
\]
Multiply by \(|G|^2\) and average. The cubic moment
\(\mathbb E |G|^2G=0\) follows by compression. Also
\(\mathbb E|G|^2q=mp\) by reversibility, and \(\rho|G|\le\sqrt m\).
Thus, with \(M=\mathbb E|G|^4\),
\[
       \rho^2 M\le mp+O(p^{3/2}+\rho^2\sqrt M),\qquad
       M\ge (m-O(p))^2/p .
\]
The error involving \(\sqrt M\) is \(o(\rho^2 M)\). Consequently
\(p\ge(\sqrt m-o(1))\rho\), giving the claimed lower coefficient.
In particular any improvement by a fixed amount over \(\sqrt8\)
requires spectrum approaching \(-1\).
