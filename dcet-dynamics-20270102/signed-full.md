# Normal-momentum polynomials in the full signed permutation case

**Result.** Combining [SE3](spheres.md) and the [four-frame reduction](review-spheres.md) with §§1–5 below excludes **every full-phase-rank nonperiodic reflected three-sphere** under the standing hypotheses on the six-sphere. The last four rows are excluded by comparison of the squared label roots as the normal momentum varies. Analytic continuation of a first integral across the tangential states then forces a Killing field. Section 6 gives a separate application to dihedral phase rank two.

Use [the reflected-sphere classification](spheres.md) and [the conormal and imaginary-slice argument](review-spheres.md). We work with a putative nonperiodic signed \(S^3\) of phase dimension three. The group of mirror-invariant moment labels consists of all signed permutations. Normalize the longest axial period to \(2\pi\), and let \(N\) be the coordinate two-sphere of the other two axes. Use Euclidean labels with \(2H=|I|^2\). The largest axis is normal to \(N\). Its unit label is denoted \(b\) up to the ambiguity group.

We use the following inputs of the conormal analysis. All unit normals along \(N\) have label \([b]\). The metric of \(N\) has a round model with cometric
\[
                 2H_N=(1+\rho^2)r^2+\sigma^2 L^2 ,
\]
where \(r\) is the cotangent norm for a round unit sphere, \(L\) a primitive axial rotation momentum, and \(\rho,\sigma>0\). The second original axis is the meridian and the third the equator. Write \(p\) for the signed normal momentum and \(\eta\) for the tangent momentum at a point \(y\in N\). The leading transverse action in \(b^\perp\), evaluated as \(\eta\) is scaled to zero, has orbit represented by
\[
                    \rho w_2 r' + \sigma w_3 L'
\]
for an orthonormal pair \(w_2,w_3\) and another round unit model on \(N\), with the same axes designated as meridian and equator. The primes distinguish the two models. Their agreement in the underlying coordinates requires proof. The cases below use the corresponding lattice frames and are conditional on this conormal and lattice reduction.

## 1. An analytic continuation across tangent rays

**Lemma NF.** In signed normal coordinates \(R,y\) about a totally geodesic hypersurface \(N\), let \(H=p^2/2+H_R(y,\eta)\) be an analytic geodesic Hamiltonian. Suppose a first integral \(F\) is analytic near a relatively open set of the tangent states \(R=p=0\). Suppose over \(R=0\) its value \(f(y,\eta)\) is independent of small \(p\). Then \(F=f\) throughout a neighborhood and \(\{f,H_R\}_{y,\eta}=0\) for every small \(R\).

Indeed the equation is
\[
            p\partial_R F+\{F,H_R\}_{y,\eta}
                         -(\partial_R H_R)\partial_p F=0 .
\]
If \(F=f+O(R^{j+1})\), the coefficient of \(R^j\) gives
\[
              (j+1)p F_{j+1}=-\{f,[R^j]H_R\}_{y,\eta}.
\]
The right side is independent of \(p\) and the left side vanishes at \(p=0\). Thus \(F_{j+1}=0\) for all small \(p\). Induct and use analyticity.

In particular if one simple root of the polynomial with roots \(I_i^2\) is \(L^2\) over \(N\) for all small normal momenta, the corresponding analytic branch is a first integral by conservation of the polynomial. Hence the field of \(L\), extended constantly in \(R\), is Killing by the product rule. We may work on \(L\ne0\). The local field continues globally on the complete simply connected analytic three-sphere, impossible by [CV §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/check-vertex.md). More generally the same argument applies if any analytic label combination restricts to a nonzero constant times \(L\) or its square independent of \(p\).

**Axis matching.** Use the sectional linear formula in [SO](spheres.md). In primitive momentum units the second axial label over \(N\) is represented by \(U_2=b+\rho w_2\) and the third by \(U_3=b+\rho w_2+\sigma w_3\), each up to the full group. Indeed on each incident normal meridian section the lift is linear in round norm and equatorial angular momentum. At the equator the pure tangent ray has equal magnitudes of these two quantities. The leading transverse vector along that section gives the equatorial coefficient itself by linearity, up to a stabilizer of \(b\). The unit equatorial angle agrees on the two models of each fixed axial circle, since by their sectional formulas each is a constant-speed parameter of the same primitive interval in the original metric. For \(K\) this follows directly from its prescribed restrictions to the two axes. Thus on \(N\) itself write
\[
                 I\sim u r+v L,\qquad
            u=U_2,\quad |v|=\sigma,\quad v\perp u,\quad
                            u+v\sim U_3 ,
\]
where \(\sim\) means equal up to signs and permutations and the first expression is for \(p=0\).


## 2. The coordinate-axis label

For \(b=e_1\), fix \(y,\eta\), let \(s=p^2\) and write \(\mathcal P_s(X)=\prod_i(X-I_i^2)\). Its coefficients are polynomials in \(s\), since they are homogeneous polynomial integrals of the corresponding even degree and the normal reflection fixes its basepoint. For \(s\to\infty\) the largest root is \(s+O(1)\), and the other two tend as an unordered pair to the squared coordinates of the transverse vector at \(y,\eta\) by homogeneity. Thus
\[
             \mathcal P_s(X)=\mathcal P_0(X)-s\,Q(X),
\]
where \(Q\) is monic quadratic with these two limiting roots. All three roots are real nonnegative for every \(s\ge0\).

**Theorem NA.** The frame \(b=e_1,\ w_2=e_2,\ w_3=e_3,\ \rho=\sigma=1\) is impossible.

Here \(u=e_1+e_2\), and at \(r=L=1\) the vector \(u+v\) has three coordinates of absolute value one. Its first two coordinates sum to two, so \(v=\pm e_3\). Consequently
\[
                \mathcal P_s(X)=(X-r^2)^2(X-L^2)
                                  -s (X-r'^2)(X-L'^2).         \tag{NA1}
\]
Let \(a=r^2,\ c=L^2,\ A=r'^2,\ C=L'^2\) so \(a\ge c,\ A\ge C\). At \(a>c\) a negative value of \((a-A)(a-C)\) would separate the double root into a nonreal pair for small \(s>0\), by expanding at \(X=a\). Thus if \(A>a\), one must have \(C\ge a\). In the case \(C>a\) the roots for small positive \(s\) all lie below \(C\). At least one exceeds \(C\) for large \(s\), but \(\mathcal P_s(C)\ne0\) for every \(s\). If \(C=a\), cancel the factor \(X-a\). Both remaining roots start below \(A\) and cannot cross \(A\) either. This proves \(A\le a\), first on \(a>c\) and then everywhere by continuity.

Both \(r^2\) and \(r'^2\) are round unit cometrics on the same sphere with equal total area. The inequality forces equality by the volume density. Their specified equator and rotation axis then give \(L'^2=L^2\). Substitution into (NA1) makes \(L^2\) a simple root for all \(p\) over \(r>|L|\). Lemma NF gives the contradiction.


## 3. The diagonal transverse frame at a coordinate axis

**Theorem NB.** The frame \(b=e_1,\ w_2=(e_2+e_3)/\sqrt2,\ w_3=(e_2-e_3)/\sqrt2,\ \rho^2=\sigma^2=1/2\) is impossible. This is the second lattice row after relabeling.

One has \(u=(1,1/2,1/2)\), while \(u+v\) has absolute coordinates \(1,1,0\) in some order. Its pairing with \(u\) must equal \(3/2\), so it equals \((1,1,0)\) up to interchanging the last two coordinates. Thus the exact pencil is
\[
\begin{split}
 \mathcal P_s(X)&=(X-r^2)
       \prod_{\pm}\left(X-(r\pm L)^2/4\right)-s Q(X),\\
 Q(X)&=\prod_{\pm}\left(X-(r'\pm L')^2/4\right).
\end{split}                                                        \tag{NB1}
\]

### 3.1. A wall intersection detects the meridians

At a state tangent to \(N\) with \(L=0,\ r>0\) use local positive square roots \(I_1\) near \(r\) and \(I_2,I_3\) near \(r/2\), the last two unordered. Consider
\[
                 F=I_1-I_2-I_3,\qquad J=(I_2-I_3)^2 .
\]
Both functions are analytic by local invariance. The first generates a compact circle by the rational lattice. Indeed the signed permutation axes are rational directions as the individual sign eigenspaces, and their unit vectors have a common normalization by the permutations. The circle fixes \(T^*N\) pointwise near this state. Its restriction has zero Hamiltonian there since \(F=0\) identically on this tangential patch and its differential in the symplectic normal plane vanishes by mirror symmetry. Its linear action on the normal plane is nontrivial, since otherwise the invariant metric one-jet test gives an identity on an open set, contradicting angular independence.

The Hessian of \(J\) at this zero has isotropic image in the Poisson pairing by the argument of [SV](spheres.md). It is block diagonal for the symplectic tangent and normal planes by reflection symmetry, so its normal block has rank at most one. But it is invariant under the indicated nontrivial circle rotation, because \(F,J\) commute. Hence that block is zero. In particular \(J=o(p^2)\) over the fixed tangent momentum. The sum of the two nearby squared roots is analytic even in \(p\), so each squared root is \(r^2/4+o(|p|)\). Evaluation of (NB1) there gives \(Q(r^2/4)=0\).

Use ordinary polar coordinates \((\theta,\phi)\) of the unprimed unit round sphere, so \(L=p_\phi\). Taking \(\eta=d\theta\) gives \(r'\pm L'=1\) for at least one sign, since \(r'\ge |L'|\). The product of the corresponding analytic factors vanishes on the entire connected open cylinder. Thus one factor vanishes identically. The meridian mirror fixes \(d\theta\) after pullback and reverses \(L'\), so both vanish identically. Therefore
\[
                     r'(d\theta)=1,\qquad L'(d\theta)=0 .
\]
The primed rotations are tangent to the unprimed latitudes. Their two poles coincide with the unprimed poles by continuity. Each ordinary latitude is a single rotation orbit, so the primed polar distance depends on \(\theta\) alone with derivative of absolute value one. Choose its orientation to make it \(\theta\). Write the primed longitude locally as \(\phi'=f(\theta,\phi)\) with positive angular derivative. Then
\[
 \begin{split}
     (r')^2&=(k+aL)^2+b_0^2\csc^2\theta\,L^2,\qquad
           L'=b_0 L,\qquad k=p_\theta,\\
     a&=-f_\theta/f_\phi,\qquad b_0=1/f_\phi,\qquad
        (b_0)_\theta=b_0 a_\phi-a(b_0)_\phi .
 \end{split}                                                      \tag{NB2}
\]
At the equator \(a=0\) by the common equatorial reflection, and \(b_0=1\) by the common primitive angle there.

### 3.2. A fixed-energy bracket kills the longitude shear

First integrals commuting on the full cotangent bundle restrict to commuting functions on the transversal \(R=0,\ p=\sqrt{E-2H_N}\) with \(E\) fixed. Indeed on the positive crossing the restriction of the symplectic form is the ordinary cotangent form of \(N\), and projection along the energy flow intertwines the Hamiltonian fields. This also follows immediately from the normal transport equation of NF.

Take \(k>0\) and expand at small \(L\) with \(E>3k^2/2\) fixed. Put \(s_0=E-3k^2/2,\ t=s_0/(s_0+3k^2/4)\). The two squared roots near \(k^2/4\) are
\[
                 k^2/4+(kL/2)(ta\pm\sqrt A)+O(L^2),\qquad
            A=1+t(b_0^2-1-a^2)+t^2 a^2 .
\]
For detail insert \(X=k^2/4+(kL/2)\lambda\) in (NB1). Since \(s=s_0+O(L^2)\), the leading equation is
\[
        (3k^2/4)(\lambda^2-1)+s_0((\lambda-a)^2-b_0^2)=0 .
\]
Use \(t\) near zero so the two branches separate in this expansion. Their positive square roots give the commuting pair
\[
              (I_2+I_3)^2=k^2+2kL ta+O(L^2),
                \qquad (I_2-I_3)^2=A L^2+O(L^3).
\]
In the reduced bracket the term of order \(L^2\) reads
\[
                         A_\theta+t a A_\phi=2t a_\phi A .
\]
Here \(t\) depends on \(k,E\) only. Its momentum derivatives occur too late to affect this coefficient. Varying \(E\) and comparing the first power of \(t\) gives \(\partial_\theta(b_0^2-1-a^2)=2a_\phi\). With (NB2) this says
\[
                  a a_\theta=(b_0^2-1)a_\phi-a b_0(b_0)_\phi .
\]
Suppose \(a\) has first nonzero equatorial Taylor order \(m\ge1\), with coefficient nonzero on an arc. Equation (NB2) and the initial value \(b_0=1\) give \(b_0-1=O((\theta-\pi/2)^{m+1})\). The displayed left side has order \(2m-1\) and the right at least \(2m+1\), impossible. Hence \(a=0\), then \(b_0=1\) by analyticity. The models agree.

The factor \(Q\) in (NB1) now divides the entire pencil. On the open set \(0<|L|<r\) the indicated two roots are separated and \((I_2-I_3)^2=L^2\) for all small normal momenta. Apply NF to finish NB.


## 4. A double-coordinate normal with the axial transverse meridian

**Theorem NC.** Put \(e_\pm=(e_1\pm e_2)/\sqrt2\). The third lattice row \(b=e_+,\ w_2=e_3,\ w_3=e_-,\ \rho^2=2,\ \sigma^2=1\) is impossible.

Here \(u=(1,1,2)/\sqrt2\), while \(u+v\) has absolute coordinates \((2,0,2)/\sqrt2\) up to permutation. The pairing \(\langle u,u+v\rangle=3\) forces the third coordinate positive and nonzero and the other nonzero coordinate positive. Thus at zero normal momentum the squared labels are
\[
                  (r+L)^2/2,\quad (r-L)^2/2,\quad 2r^2.
\]
Write \(s=p^2,\ \ell=3r^2+L^2,\ S=s+\ell\), and \(e_j\) for the elementary symmetric functions of the three squared labels \(X_i\).

### 4.1. An inequality on two meridian metrics

With a choice of labels at infinity put \(A=(I_1+I_2)/\sqrt2,\ B=(I_1-I_2)/\sqrt2,\ C=I_3\). Then \(B^2\to L'^2,\ C^2\to 2r'^2\) as \(s\to\infty\). The precise polynomial \(e_2\) is recovered using
\[
        e_2=(A^2-B^2)^2/4+(A^2+B^2)C^2,\qquad
                         A^2=S-B^2-C^2 .
\]
Comparing the two high coefficients at infinity and the known value at zero gives
\[
             e_2=S^2/4+s(r'^2-L'^2).
\]
Use \(S^2\ge 3e_2\), the sum-of-squared-differences inequality, at \(s=\ell\). This proves the global cometric inequality
\[
                       r'^2-L'^2\le r^2+L^2/3.                   \tag{NC1}
\]

Although the left side degenerates on the equator, the inequality determines both models. The two poles in each model are precisely the points a quarter of the way around the common second axis from the vertex, since the starting vertex lies on the common equator and the two models have the same primitive meridian angle there. To see the normalization along the whole axis, \(2H_N\) and \(K\) along it in that angle are respectively \(1+\rho^2\) and \(\rho^2\) times the angular momentum squared, and both axes are fixed geodesic circles. Orient the pole pairs alike. In the cometric \(r^2+L^2/3\) the pole distance is \(\pi\). Indeed the metric has radial part \(d\theta^2\) and positive angular part away from the poles. By (NC1) a primed unit meridian has speed at most one in this metric, by inverse comparison off the equator and continuity through it. Its duration is exactly \(\pi\). It must therefore be an ordinary unit meridian with the same polar time. This identifies all the meridians. The equator angles also agree, up to isometry of the angle circle, since the coefficients in the common primitive parameter there are \(1+\rho^2+\sigma^2\) and \(\rho^2+\sigma^2\). Thus \(r'=r,\ L'^2=L^2\).

### 4.2. Two ordered double roots

With the models identified the polynomial with the following trial triple of squared labels has the correct \(S,e_2\):
\[
             \frac{(\sqrt{s+r^2}+L)^2}{2},\quad
             \frac{(\sqrt{s+r^2}-L)^2}{2},\quad 2r^2 .
\]
Its \(e_3\) is \(r^2(s+r^2-L^2)^2/2\). The true \(e_3\) has degree at most two in \(s\) since \(C\) stays bounded. It has the same leading coefficient by the limit of \(C^2\), and the same constant term by the tangent labels. Thus the change of constant term in the monic characteristic polynomial is exactly \(sD(y,\eta)\).

For \(0<|L|<r\) there are two strictly positive values \(s_\pm=(2r\pm |L|)^2-r^2\). At \(s_-\) the trial polynomial has a double **largest** root, a local minimum of value zero. At \(s_+\) it has a double **smallest** root, a local maximum of value zero. A constant perturbation retaining three real roots at both parameters must therefore satisfy \(D\le0\) and \(D\ge0\). This determines the whole polynomial. Near \(s=0\) the lower roots are simple, and the square of the difference of their positive square roots is \(2L^2\). Apply NF, proving NC.


## 5. A double-coordinate normal with the diagonal transverse meridian

**Theorem ND.** The fourth lattice row \(b=e_+,\ w_2=e_-,\ w_3=e_3,\ \rho^2=1,\ \sigma^2=2\) is impossible.

Here \(u=\sqrt2 e_1\) and \(u+v\) has two nonzero coordinates of absolute value \(\sqrt2\). Its first coordinate is positive by orthogonality of \(u,v\). Hence at zero normal momentum the squared labels are
\[
                             2r^2,\quad 2L^2,\quad 0 .
\]
Use the notation of §4 with \(\ell=2r^2+2L^2\). Now \(B^2\to r'^2,\ C^2\to 2L'^2\). Thus
\[
 \begin{split}
         e_2 &= s^2/4+s(\ell/2+L'^2-r'^2)+4r^2L^2,\\
         e_3 &= s^2 L'^2/2+sD,\qquad D\ge0 .
 \end{split}                                                      \tag{ND1}
\]
The sign follows from nonnegativity of every squared label for small \(s>0\).

Choose a meridional momentum \(L=0,\ r>0\). As \(s\downarrow0\) one root is \(2r^2+O(s)\) by simplicity, while the other two are nonnegative and have sum \(O(s)\). Their product is \(O(s^2)\), forcing \(D=0\) at this momentum. More precisely their sum and product are
\[
          s\,\frac{r^2-r'^2+L'^2}{2r^2}+O(s^2),\qquad
          s^2\,\frac{L'^2}{4r^2}+O(s^3)
\]
by (ND1). The arithmetic-geometric mean inequality yields \(r'^2\le (r-|L'|)^2\). Since \(r'\ge |L'|\) and \(r>0\), this says
\[
                          r'+|L'|\le r\qquad (L=0).
\]

In particular \(r'(d\theta)\le1\) on the unprimed polar chart. The pole pairs agree by the arclength argument of NC. The unprimed polar distance increases by \(\pi\) along every primed unit meridian from one pole to the other in time \(\pi\), with derivative at most one by duality. It therefore equals the primed polar distance everywhere. The same inequality gives \(L'(d\theta)=0\), also immediate from equality of the latitudes. The gradient of the polar distance in the primed coordinates is the primed meridian field. To identify the longitudes one must still exclude a latitude-dependent shear. We do this next.


Use (NB2) again, with \(k=p_\theta=1\) fixed and \(L\to0\). Take \(s=t|L|\), \(t>0\). Then \(e_2=O(L^2)\) and one root tends to two. The sum of the two smaller nonnegative roots is \(O(L^2)\), and their product is \(O(L^4)\). By (ND1) and \(D\ge0\) this gives \(D=O(|L|^3)\). As \(D\) is analytic and nonnegative on both sides, actually \(D=O(L^4)\). The two small roots therefore have
\[
 \begin{split}
        \text{sum}&=\tfrac12 L^2(t^2/4-2t a\operatorname{sgn}L+4)
                                                      +o(L^2),\\
        \text{product}&=\tfrac14 t^2 b_0^2 L^4+o(L^4).
 \end{split}
\]
Apply the same inequality at \(t=4\) for the two signs. It gives \(b_0+|a|\le1\). But \(b_0=1/f_\phi>0\) and \(f\) is a degree-one longitude diffeomorphism on each latitude. Hence \(f_\phi\ge1\) with integral \(2\pi\) on the circle, forcing \(b_0=1,\ a=0\). Thus \(r'=r,\ L'^2=L^2\).

The trial triple
\[
         \frac{(\sqrt{s+r^2}+r)^2}{2},\quad
         \frac{(\sqrt{s+r^2}-r)^2}{2},\quad 2L^2
\]
has the correct first two symmetric functions and product \(s^2 L^2/2\). For \(0<|L|<r\), at \(s=(r+2|L|)^2-r^2>0\) the two smaller trial roots coincide. This gives a local maximum of the trial cubic of value zero. The true cubic differs by \(-sD\), forcing \(D\le0\) to keep three real roots. Thus \(D=0\) and \(2L^2\) is a root independent of \(p\), simple near \(s=0\). Apply NF.

**Full-rank conclusion.**

Given the conormal and lattice reduction of [the crossing analysis](review-spheres.md), the four exclusions NA–ND leave no nonperiodic reflected three-sphere at full phase dimension. The main tools are the real-root condition on *all* normal momenta and continuation of an analytic first integral through tangent geodesics. The zero-order metric on the mirror and the transverse metric on the space of its normals are initially separate. Their alignment in the four cases uses, respectively, equal round area, the reduced Poisson bracket, a comparison of meridian lengths, and an inequality at two coincident small roots. This proof does not exclude the separate phase-dimension-two cases.


## 6. A complex wall test for a dihedral angle

This part is a separate consequence for the unique-longest cases in [XI4–5](review-spheres.md). Here the phase dimension is two. We keep \(N\) as the mirror of the two shorter axes, \(R\) as its signed normal distance, and \(p\) as the dual momentum.

**Lemma NW.** Suppose near a generic nonzero tangent state of a reflection hypersurface there is a nonnegative real analytic Hamiltonian \(P\) vanishing at \(R=p=0\), with
\[
                 P(0,y;p,\eta)=p^4 c(y,p,\eta),\qquad c(y,0,\eta)>0 .
\]
Let \(f\) be an analytic position test vanishing to a finite positive order along \(N\). Suppose that \(X_P^M f=0\) on the local complex divisor \(P=0\) for some \(M\), as a consequence of an analytic identity near the state. Then at generic tangent parameters \(P\) has a local real analytic square root whose restriction to \(R=0\) can be chosen positive for both small signs of \(p\). The same conclusion with opposite signs on the two sides holds for order two instead of four.

**Proof.** Use analytic preparation in \(p\) with parameters \(R\) and \(z=(y,\eta)\). At a generic \(z\), after replacing \(R\) by \(t^n\), the distinct roots are holomorphic functions \(p=\psi(R,z)\) of \(t,z\) vanishing at \(t=0\). For clarity one can take the square-free part over the field of meromorphic germs, avoiding identically zero leading denominator and discriminant coefficients in \(R\) by choice of \(z\). On a sufficiently small punctured disk times a parameter polydisk all distinct roots are unbranched. A common finite power cover kills the permutation around the disk. Boundedness by the prepared coefficients gives joint removability at \(t=0\). Their multiplicities are fixed on this neighborhood.

Suppose some branch is simple. Along that branch \(P_p\ne0\) off the divisor of the parameter and its order in \(R\) is some finite \(a>0\), possibly fractional. In fact \(a\ge1\). For order four the coefficients of \(p^j\) for \(j<4\) vanish at \(R=0\), and the constant term is \(O(R^2)\) by nonnegativity. The linear term in \(p\) is \(O(R)\). Consequently every vanishing root has order at least \(1/3\), since otherwise \(p^4\) alone would have smallest order. The differentiated expansion then gives \(a\ge1\). For order two the same argument gives root order at least one and again \(a\ge1\).

Implicit differentiation of \(P(R,z,\psi)=0\) in the tangential variables shows that the induced Hamiltonian derivative on the branch has the form
\[
                P_p\left(\partial_R+\sum_\alpha
                           O(R^\delta)\partial_{z_\alpha}\right),
                             \qquad \delta>0 .
\]
Indeed the tangential coefficients are signed components of \(d_z\psi\), whose orders are positive. The \(\partial_R\) here differentiates along the graph at fixed \(z\). If \(f=R^m f_m(y)+\cdots\) has \(m>0\), every successive derivative has nonzero first term of order \(m+j(a-1)\) at step \(j\), since the normal derivative strictly dominates the tangential terms. Choose generic parameters where the leading coefficients are nonzero. This contradicts the vanishing of \(X_P^M f\).

Thus every root has multiplicity at least two. In degrees two and four all multiplicities are consequently even. The monic prepared polynomial is an analytic square, by comparing coefficients downwards to determine the unique monic square root. The unit has a real analytic square root since its value at the central point is positive. This proves NW.

In the angular setting take \(P\) to be the square of the component perpendicular to a dihedral wall ray carrying the unit tangential label of \(N\). Its Hamiltonian velocity is linear in that component. For any fixed measured invariant gradient test the regular finite angular list gives a recurrence
\[
                 \prod_l (\partial_t^2+c_l P)\,
                          f(\pi\Phi_P^t w)=0
\]
with a fixed finite number of constants, enlarging by all local ambiguity transforms and adjoining a zero frequency when needed. This is an analytic time-jet identity. At \(P=0\) its specialization gives precisely the complex vanishing used in NW. A test vanishing to finite positive order exists by the gradient Gram determinant of NM, since \(N\) is a reflection mirror and the observations have full rank somewhere.

**Theorem NE.** The dihedral cases \((h,\kappa)=(4,1),(6,3)\) with a unique longest axis are impossible. The same conclusion holds for \((6,1/3)\) once the angular model satisfies \(K=\ell/4\) and the tangential wall invariant has zero quadratic normal term, as considered in [the crossing analysis](review-spheres.md).

By XI5, \(N\) has round metric with \(\ell=2H_N=(1+\kappa)r^2\), and the label over \(R=0\) has representative
\[
                   \left(\sqrt{p^2+r^2},\sqrt\kappa\,r\right).
\]
For clarity the extra hypothesis in the third case gives exactly the same orbit formula. The polynomial \(f(x)\) of XI5 with \(x=\ell/(p^2+\ell)\) has degree at most three and has \(f(0)=1,\ f'(0)=-18K/\ell=-9/2,\ f(1)=-1\). The zero normal quadratic term gives \(f'(1)=0\). These four conditions determine \(1-9x/2+3x^2-x^3/2\), which is \(\cos(6\arcsin(\sqrt x/2))\). It gives precisely the displayed representative, with \(\ell=4K=(1+\kappa)r^2\) in the round unit model \(K=\kappa r^2\).

In each case the tangent label lies on the reflection ray of slope \(\sqrt\kappa\). The square \(P\) transverse to this ray restricts to
\[
                 \frac{\kappa}{1+\kappa}
                           (\sqrt{p^2+r^2}-r)^2 .
\]
It has order four in \(p\) at every nonzero tangent covector. By NW take a signed analytic root agreeing on \(R=0\) with the displayed positive expression before squaring. The component along the wall is analytic by the local fixed-space formula MO2. Together the two components recover an analytic branch of the vector in the fixed plane basis. Its second component restricts to \(\sqrt\kappa\,r\) for both signs of small \(p\). It is a first integral since the square-root identity gives this by differentiation away from the zero locus and then by continuity. Lemma NF applied to its square now gives
\[
                             \{r^2,H_R\}_{y,\eta}=0
\]
on a collar, by analyticity from the generic tangent patch. No global choice of a signed root was needed.

The tangential cometric at each small \(R\) is a quadratic first integral of the unit round sphere. It is therefore a quadratic form in its three angular momenta by the round-plane argument of [VA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/vertex.md). The independent mirror signs on \(N\) diagonalize this form. In ordinary coordinates \((x_0,x_2,x_3)\) on that sphere, its coefficients for rotations of the \(02\) and \(03\) planes are both \(\sec^2 R+\kappa\). Indeed each of the two old meridian sections is normal to \(N\) along its equator. The normal collar there follows its meridians and the angular coordinate of its equator is the primitive round coordinate of the corresponding great circle of \(N\). The twisted sectional model gives the stated coefficient at latitude \(R\). Thus the full metric admits local \(23\)-rotations. The field extends globally. A reversing mirror for this field has a rotational section by the very same model, contrary to [Theorem R](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-nonperiodic.md). This proves NE.
