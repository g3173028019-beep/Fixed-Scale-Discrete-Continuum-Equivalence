# Bounded multiplicities at maximal phase rank: the case of one nonlinear action

At maximal phase rank the arithmetic restriction to sign representations leaves a real possibility of curvature. An irrational twist over a flat circle can remove the spectral degeneracies of a round sphere while keeping its curvature. We classify the case of one remaining nonlinear action and give full-rank, bounded-multiplicity examples in dimensions three and four. Sections SB10–SB11 also classify the full-phase locally symmetric case with any number of nonlinear actions. The general nonsymmetric case with two or more nonlinear actions remains open.

## SB1. Hypotheses and conclusion

Use [QL](quantized.md) at \(s=d\) on its compact analytic cover \(X\), including finite spectra of the reached differential words, a finite gradient tuple of full rank somewhere, and finite angular support of its terms. Suppose that the multiplicities of the **reached** eigenspaces are uniformly bounded. By [RX2](review-AX.md) the finite action group is elementary abelian. In a rational sign basis of the action variables, every coordinate square is a global quadratic integral, and coordinates in sign spaces of dimension at least two are locally linear in the momenta. This uses the full central algebra [RA](review-PA.md), [AX](action-extension.md). A trivial character also gives a linear integral. Call an individual remaining sign coordinate nonlinear if its square has generic rank greater than one as a quadratic form on the physical cotangent fibers.

**Theorem SB.** If there are no nonlinear coordinates then \(X\) is flat. If there is precisely one, a finite Riemannian cover is one of the following, with the indicated metrics up to local isometry:
\[
 \begin{array}{ll}
 S^2_{\rm round}\times \mathbb R^{d-2},&
 \text{with translation lattice acting by axial rotations on } S^2,\\[2mm]
 S^3_{\rm Berger}\times \mathbb R^{d-3},&
 \text{with translation lattice acting by the two coordinate rotations on } S^3.
 \end{array}                                                    \tag{SB1}
\]
Here the round three-sphere is included in the Berger notation. An additional finite cyclic quotient in the two-circle collapse description can be removed by the stated finite cover. The translation lattice acts freely through its Euclidean factor. The rotations need not have finite order. In the first case \(d\ge3\), and in the second \(d\ge4\). In either case the action matrix \(S\) is singular. Thus nonsingular twist forces flatness in this sector. The examples in SB7 realize both kinds of curvature at full phase rank and bounded multiplicity, without needing the arithmetic collision hypothesis (QL5) as an assumption.

The proof uses the kinetic Hamiltonian of a periodic corrected motion and the volume form of the **original** scalar Laplacian. The latter distinguishes an actual metric in this setting from just adding an arbitrary constant angular quadratic to a periodic Hamiltonian.

## SB2. From sign squares to a torus action

For completeness, a global analytic rank-one square near a point of full angular projection supplies a local Killing field as in RX2. The sign is selected at one nonzero covector; the square root agrees with the action as an analytic function on the patch. A generic rank-one tensor is enough, since vanishing of all its two-row minors is an analytic identity. Different local fields commute because their momenta are linear combinations of actions and the Poisson identities hold on an open momentum set.

These fields lift simultaneously to a finite cover. Here is one direct way to see the extension. A local Killing field on a real analytic metric extends through a small normal ball centered at any point where its germ is given. Use the Jacobi equation on radial geodesics with the given value and covariant derivative; dependence on the initial tangent and terminal time is analytic, including at the center. The analytic vector field so defined agrees with the given germ and its Killing equation continues over the ball. On the compact manifold a common small radius suffices, so one may continue along paths. Uniqueness on overlaps gives a single field on the universal cover by the monodromy argument. Deck transformations preserve its square, hence send the analytic field to itself or its negative, by the identity theorem on a nonvanishing open set. Passing to the intersection of these finitely many sign kernels and taking an orientable cover gives the required finite cover. Commutation persists there. If there are \(d\) linear momenta, the independent commuting frame makes the metric locally constant and analytic continuation gives flatness.

Take now \(d-1\) linear momenta \(\eta_i\) and one nonlinear coordinate \(I_0\). Choose the linear momenta in a rational basis of their block, as is possible by RX2. They give a torus action on this finite cover. In fact each generates rational angular translations on the original regular tori, with a period independent of the torus after the common finite lifting convention. Along such a torus the Hamiltonian flow of the momentum on the cover projects to the corresponding angular translation: locally this is the moment identity, and along arbitrary real times the equality follows by analytic continuation of the flows and phase parametrization. At the original common period the lifted orbit can move to another sheet. Iterating a common finite factorial of the period kills this permutation. Thus each projected Killing flow has a period on an open set by density of generic states, and globally by the isometry identity. Independent positions at a regular point give a torus of dimension \(d-1\) after dividing out its finite ineffective kernel. Use henceforth a \(2\pi\)-basis of the resulting lattice. This is another rational change of basis.

The nonlinear sign character is distinct from all the others. In particular no cross term with it is present in the original quadratic energy. Thus
\[
               2H=c I_0^2+\eta^t A\eta,\qquad
               2H_*=2H-\eta^t A\eta=c I_0^2                    \tag{SB2}
\]
with constant symmetric \(A\). Here \(c>0\) by positivity on covectors annihilating the torus directions, using nonnegativity of the square. The latter holds everywhere since the quadratic identity in the action chart transports to every other regular piece by [RG](review-PA.md), and those pieces are dense. The momenta \(\eta_i\) now refer to the globally chosen Killing fields, so the formula for \(H_*\) gives a global analytic Hamiltonian. Its flow is complete: it is the original kinetic flow followed by angular translation through \(-tA\eta\), by commutation of the momenta.

On \(2H_*=1\) the corrected motion has a common period. On a regular angular chart this follows from (SB2) since \(I_0\) was chosen in a rational direction, and the speed in that direction is constant up to sign. A finite lift only multiplies the period by a bounded integer factor. The identity return extends by analyticity to \(H_*>0\) at time \(T/\sqrt{2H_*}\) for some common \(T>0\). Indeed \(H_*\) has rank at least one everywhere by the \(d-1\) momenta, and rank at least two on a dense open base set by the nonlinear assumption. The positive locus is connected: the projections of two different components are open, and cannot overlap since any open overlap contains a point whose positive fiber is connected. These projections cover the connected base.


## SB3. The meridian and its rational coordinate

On the principal part of this cohomogeneity-one torus action use an arclength meridian \(x\) orthogonal to the orbits, and torus parameters \(\theta\). Orthogonality persists along the meridian by the Killing momenta. On a lifted interval the kinetic tensors are
\[
       2H=p_x^2+\eta^t G(x)\eta,\qquad
       2H_*=p_x^2+\eta^t P(x)\eta,\qquad P(x)=G(x)-A\ge0.         \tag{SB3}
\]
Here \(G\) is the contravariant angular matrix.

We recall the local orbit facts used below. The stabilizer acts trivially on tangent directions of the torus orbit and faithfully on the normal slice, by connectedness of the manifold and effectiveness of the action. If the stabilizer has dimension \(l>0\), the normal slice has dimension \(l+1\), and the faithful real torus representation needs at least \(2l\) dimensions. Thus \(l=1\). Orientability and connectedness of the acting group imply orientation preservation on the normal plane, so the entire stabilizer embeds into \(SO(2)\) and equals the rotating circle, acting with weight one in its own primitive parameter. On a one-dimensional slice, orientation preservation forces the stabilizer to be trivial. Normal exponential tubes now give a circle or an interval as orbit space, with one collapsing primitive circle at each interval end.

The orbit circle is impossible here. In that case lift \(x\) to the real line with periodic \(G,P\); successive turns change \(\theta\) by a fixed torus translation. Near \(\eta=0\) the positive unit motion of \(H_*\) makes a fixed positive number of turns in the common period. Its angular shift relative to the meridian is
\[
               \int P(x)\eta\,(1-\eta^t P(x)\eta)^{-1/2}\,dx
\]
over those turns. The return condition makes this shift constant modulo periods and hence constant near zero. Its derivative gives \(\int P=0\), implying \(P=0\) by positivity. This contradicts nonlinearity of \(I_0\).

Let the interval be \([0,L]\). At each endpoint the collapsing generator \(v\) is a primitive vector in the \(2\pi\)-lattice convention. In the distance \(r\) from that endpoint,
\[
                       G=r^{-2}vv^t+O(1).                       \tag{SB4}
\]
Indeed the collapsing vector field has length \(r+O(r^3)\) by its weight one normal action and mixed scalar products with noncollapsing directions are \(O(r^2)\) by smoothness and reflection of the slice. The other directions stay nondegenerate. Invert this block matrix. In particular the determinant has a positive finite leading coefficient at order \(r^{-2}\).

We need a meridian coordinate that is also Laurent along the corrected flow. Let \(\mathcal T\) be generated under linear combinations, products, complex conjugation and gradient pairings by the torus translates of the original gradient expressions. This enlargement here serves only the **classical** trajectory argument. No spectral closure after taking arbitrary products of translates is assumed.

Every member restricts to a trigonometric polynomial on every unit trajectory of \(H_*\), with frequencies from one finite integral list times \(\omega=2\pi/T\) depending on the member. Indeed the original finite angular expansions on the full-rank action chart survive torus translations, acting there by shifts in the linear angular directions. They also survive gradient pairings by the canonical Poisson formula (QL2), since there are no frozen variables at full phase rank. Formula (SB2) then gives the stated finite list on the corrected motion on the regular patch. Equivalently the product of the corresponding paired frequency factors in the time derivative annihilates the signal, including both signs if necessary. Use the real analytic identity for the normalized field \(X_{H_*}/\sqrt{2H_*}\) on its connected positive locus to extend to every unit trajectory. Torus Fourier extraction of each original generator requires only finitely many translates: its finite angular support on the open patch gives a fixed finite torus list there, and analytic continuation in the base gives it everywhere. The same is true of every algebraic expression in \(\mathcal T\).

**Radial functions.** There are infinitely many independent torus invariant functions in \(\mathcal T\) which are individually finite spectral sums of the original Laplacian. Use torus averages of polynomials of a fixed full-rank original gradient tuple \(u\). These polynomials are original gradient expressions, hence finite spectral sums, and averaging is by actual isometries of the finite cover. For any desired number of independent averages choose that many orbits successively with one position value \(u(y)\) on each new orbit outside the union of the preceding compact orbit images. This is possible: on a regular box a \(d\)-subtuple has open image while each orbit image has dimension at most \(d-1\) by smoothness. The pushforwards of orbit Haar probabilities under \(u\) have these compact images as their supports. They are linearly independent by the successive choices. Polynomials test independence by uniform approximation on the compact image, proving the assertion.

Use \(Y=e^{i\omega x}\). The field \(K\) generated over \(\mathbb C\) by all torus-invariant members of \(\mathcal T\) restricted to the meridian is a nonconstant subfield of \(\mathbb C(Y)\). Such restrictions are Laurent by the preceding trajectory statement, and even about both ends by the collapsing half-turn. We have
\[
                              K=\mathbb C(z),
             \qquad z=\cos(qx),\quad q\in\omega\mathbb N .        \tag{SB5}
\]
Indeed pick a nonconstant radial \(u\). Both \(u\) and \(u'^2=\Gamma(u,u)\) lie in the field. For any algebraic embedding over \(K\) taking \(Y\) to \(Y'\), work on a generic local branch and differentiate \(u(Y')=u(Y)\). Equality of the squared derivatives gives \(dY'/Y'=\pm dY/Y\), so \(Y'\) is \(cY\) or \(c/Y\) for a constant \(c\). These all belong to \(\mathbb C(Y)\). Thus the finite extension is Galois; its group contains \(Y\mapsto1/Y\) and its rotations are a finite cyclic group. The fixed field is exactly (SB5) with \(q/\omega\) that cyclic order. Laurent invariant expressions are polynomials in \(z\). Evenness about the opposite end gives \(qL\in\pi\mathbb N\). The conclusions concern field equality; a single original sensor need not realize the generator \(z\).

**The angular cometric.** Every entry of \(G\) belongs to \(K\). Choose pure weights \(f_j=h_j(x)e^{i w_j\cdot\theta}\) of \(\mathcal T\) with independent \(w_j\) in the \(d-1\) angular directions. Their existence follows from full differential rank. The products \(f_j\bar f_j\) and \(\Gamma(u,f_j)\bar f_j\) are invariant, and division gives \(u'h_j'/h_j\in K\). Hence \(h_i'h_j'/(h_i h_j)\in K\). The invariant quotient
\[
             \frac{\Gamma(f_i,f_j)\bar f_i\bar f_j}
                             {|f_i|^2|f_j|^2}
             =\frac{h_i'h_j'}{h_i h_j}-w_i^tG w_j
\]
gives all entries by the spanning weights. All quotients need only be formed on a nonvanishing open subinterval.


## SB4. The angular poles are forced by the corrected motion

By (SB5), \(P\) is rational in \(z\). For every small real vector \(\eta\) choose initial data on \(2H_*=1\) with \(p_x>0\) and \(x\) at a fixed ordinary point of the interval. The function \(z(t)=\cos(qx(t))\) on this local trajectory extends to a Laurent polynomial in \(Y_t=e^{i\omega t}\). Indeed it is rational in \(Y_t\) by the expression of \(z\) as a ratio of invariant trajectory observables in \(K\), choosing a start where that denominator does not vanish. A nonconstant invariant Laurent polynomial \(u=U(z)\) gives \(U(z(t))\) Laurent in \(Y_t\), with \(U\) an ordinary nonconstant polynomial. Thus \(z(t)\) has no poles at finite nonzero \(Y_t\). It is nonconstant and real at real times, with both a positive and a negative extreme Laurent exponent.

Its scalar differential equation is
\[
             \dot z^2=q^2(1-z^2)\big(1-\eta^t P(z)\eta\big).     \tag{SB6}
\]
Both sides are rational identities. Every finite complex value of \(z\) is reached at a nonzero finite \(Y_t\), since \(z(Y_t)\) is rational with poles at both ends. A pole of the right side as a rational function of \(z\) is impossible. At \(Y_t=\infty\) the orders show that the right side has degree exactly two in \(z\), since the logarithmic derivative in time preserves the top Laurent order. Varying \(\eta\) proves
\[
                          P(z)=P_\infty+\frac{B+Cz}{1-z^2}.
\]
If the highest Laurent degree of \(z(t)\) is \(j\), comparison of the top coefficients in (SB6) gives \(j^2\omega^2=q^2(1-\eta^t P_\infty\eta)\). The right side varies continuously for all small \(\eta\) while the left side is discrete. Hence \(P_\infty=0\).

There is a pole at \(x=0\) by (SB4) and \(P\) is finite in the interior. Thus \(qL=\pi\) or \(2\pi\), since a larger multiple would put another occurrence of \(z=1\) in the interior. For \(qL=2\pi\), the potential pole at \(z=-1\) in the interior is removable. Both ends then have the same collapsing direction. Let \(v_0,v_L\) be the primitive endpoint vectors, with signs immaterial. Matching the polar coefficients in (SB4) gives exactly
\[
 P(x)=\beta^2\left(\frac{v_0 v_0^t}{\sin^2(\beta x)}
                       +\frac{v_L v_L^t}{\cos^2(\beta x)}\right),
 \qquad \beta=\frac{\pi}{2L}.                                  \tag{SB7}
\]
For \(qL=\pi\) this follows from the two partial fractions at \(z=\pm1\). For \(qL=2\pi\) use the identity \(\csc^2 y+\sec^2 y=4\csc^2(2y)\). In either case all invariant members of \(\mathcal T\) are polynomials of \(w=\cos(\pi x/L)\) on the meridian.

## SB5. Volume rigidity from radial finite spectral sums

Write \(a=\pi/L\) and
\[
                     R(w)=(1-w^2)\det G(x).
\]
By (SB7) and multilinearity, \(R\) is a polynomial of degree at most two: each pole matrix has rank one, so no determinant term uses it twice. It is strictly positive on the closed real interval by positive definiteness and (SB4). For the **original** metric the radial volume is a constant multiple of \(R(w)^{-1/2}dw\). Its positive Laplacian on radial functions is
\[
  \mathscr L=a^2\left[-(1-w^2)\partial_w^2+
              \left(2w+\frac{(1-w^2)R'}{2R}\right)\partial_w\right].
                                                                    \tag{SB8}
\]
We show that \(R\) is constant.

The radial eigenvalues in increasing order with multiplicity satisfy
\[
                         \lambda_n=a^2 n(n+1)+O(1).              \tag{SB9}
\]
Indeed multiplication by the smooth positive factor \(R^{-1/4}\) gives a unitary identification with constant weight up to an overall normalization. It conjugates (SB8) to the Legendre operator scaled by \(a^2\) plus a bounded multiplication operator, by direct differentiation. The endpoint domains agree in this comparison. Smooth invariant functions near either endpoint are smooth functions of squared normal radius by circle invariance, equivalently of \(w\) near that endpoint. Conversely every smooth function of \(w\) gives a smooth radial function. These are form cores by averaging smooth approximations on the closed manifold. The corresponding Legendre core can also be obtained by radial averaging on the round two-sphere. Legendre polynomials give the unperturbed complete spectrum by polynomial density and symmetry of the operator, and the min–max bound proves (SB9).

By SB3 there are radial polynomials of arbitrarily large degree \(M\) with finite spectral support for \(\mathscr L\). For each such polynomial a nonzero polynomial in \(\mathscr L\), whose roots are those eigenvalues, annihilates it. In rational functions of \(w\), (SB8) does not raise the order at infinity and multiplies the leading coefficient at order \(M\) by
\[
                       a^2 M(M+1-\deg R/2).
\]
Thus this value must be an actual radial eigenvalue. This argument requires no control at the possible *finite complex* poles of the intermediate iterates. Comparing with (SB9) gives \(n=M-\deg R/4+O(1/M)\), impossible along unbounded integer \(M\) for either positive degree 1 or 2. This proves constancy.


## SB6. Reading the geometry and the twists

Complete the collapsing vector to an integral basis in the equal-direction case. When the directions are independent, take both as the first basis vectors in a finite-index sublattice and complete to a real basis by further lattice vectors. Passing to this torus cover of the principal cylinder extends to an unbranched finite cover at both ends, since the primitive collapsing circle is unchanged at each end. Explicitly the kernel of the torus covering meets neither collapsing circle upstairs nontrivially, so acts freely there too. The interval has a global meridian section on the principal part, and the two normal disks fill the standard collapses. In the same-direction case this gives \(S^2\times\mathbb T^{d-2}\); collapsing two distinct coordinate circles gives \(S^3\times\mathbb T^{d-3}\) by the coordinates \((\sin(\beta x)e^{i\theta_1},\cos(\beta x)e^{i\theta_2})\).

In this basis \(P=P_0\oplus0\), with \(P_0\) of size \(l=1\) or 2. Partition the constant \(A\) accordingly. Its noncollapsing diagonal block \(B=A_{22}\) is positive definite if present. Completing the square gives the angular part of the energy as
\[
              m^t(P_0+C)m+(k+D m)^t B(k+D m),                 \tag{SB10}
\]
where \(m\) denotes the collapsing momenta, \(k\) the others, \(D=B^{-1} A_{21}\), and \(C=A_{11}-D^tBD\). Empty blocks are omitted. Hence \(\det G=\det B\,\det(P_0+C)\).

* For one collapse direction, \(P_0=a^2/(1-w^2)\). Constancy of \(R\) forces \(C=0\). The meridian plus this single angle have the round cometric of curvature \(a^2\).
* For two collapse directions,
\[
                P_0=\operatorname{diag}\big(2\beta^2/(1-w),
                                      2\beta^2/(1+w)\big).
\]
Multiplying \(\det(P_0+C)\) by \(1-w^2\) shows that its linear term forces \(C_{11}=C_{22}\) and its quadratic term forces \(\det C=0\). Thus \(C=b(1,\pm1)^t(1,\pm1)\) for some \(b>-\beta^2\), including \(b=0\). The lower bound is exactly positive definiteness, since the generator of the simultaneous signed rotation has constant squared length \(1/\beta^2\) on the round sphere. This is the Berger cometric on the three-sphere, with either choice of Hopf direction.

On lifting the noncollapsing angles \(u\) to \(\mathbb R^{d-1-l}\), change the collapsing angles to \(\theta-D^t u\). In the new coordinates the noncollapsing momenta are \(k+Dm\); the cometric is the direct product just described. The deck lattice acts by translations and simultaneous rotations through \(-2\pi D^t n\), \(n\in\mathbb Z^{d-1-l}\). This proves (SB1).

In both cases \(A\) is singular because its Schur complement \(C\) is singular. There can be no nonzero rational \(m\in\ker C\) with \(Dm\) rational, since \((m,-Dm)\) would be a nonzero rational radical direction, contrary to the full angular rank of the chosen frequency list. Here the \(2\pi\)-lattice change and the collapse cover were rational changes. In particular a noncollapsing direction is necessary in both cases, since \(\ker C\) always contains nonzero rational vectors. No finite cover trivializes all the required twists. This proves SB.

## SB7. Curved examples with multiplicities at most two

Conversely take either of the metrics in (SB10), with \(j=d-1-l\ge1\) noncollapsing coordinates. In the round two-sphere case put \(c=a^2,\ r=1,\ b=0\). In the three-sphere case put \(c=\beta^2,\ r=2\), with the specified \(b>-c\). Their scalar spectra, including multiplicities by counting the labels, are respectively
\[
 \begin{split}
     &c\,n(n+1)+(k+D m)^t B(k+D m),
                         \qquad |m|\le n,\\
     &c\,n(n+2)+b(m_1\pm m_2)^2+(k+Dm)^t B(k+Dm),
       \qquad |m_1|+|m_2|\le n,\quad n-|m_1|-|m_2|\ {\rm even},
 \end{split}                                                      \tag{SB11}
\]
where \(n\ge0\) is integral and \(m\in\mathbb Z^l,\ k\in\mathbb Z^j\). In fact the volume is a constant times round times flat volume by SB5–SB6, so each added constant angular quadratic gives exactly the corresponding constant-coefficient differential operator in the angles. Use the ordinary spherical harmonics and the flat exponentials in the original untwisted product coordinates. Each allowed weight of the sphere is simple at fixed \(n\). For the two-sphere this follows from the usual axis weights, or by counting homogeneous monomials in \(z,\bar z,x\) of weight \(m\) and subtracting the count two degrees below. For the three-sphere, in two complex variables the corresponding degree-\(n\) count is \(1+(n-|m_1|-|m_2|)/2\) at allowed weights; subtracting the count two degrees below gives one. This subtraction uses the ordinary decomposition into harmonics and squared radius times polynomials of degree two less.

Take \(c\), the entries on and above the diagonal of \(B\), the entries of \(D\), and \(b\) when permitted, algebraically independent over \(\mathbb Q\), subject to the open positivity conditions. One may also take \(b=0\) in the second model, omitting that parameter from the list. Then the multiplicities are **at most two**. Indeed equality of energies is a polynomial identity in the parameters. The coefficient of \(c\) gives the same \(n\) and comparison of the coefficients of \(B\) gives identical outer products of the two polynomial vectors \(k+Dm,\ k'+Dm'\). In the polynomial domain this forces equality up to one global sign, hence \((k',m')=\pm(k,m)\), also when both vanish. Generic parameters have no rational radical by the same independence. These choices exist by countable avoidance of proper algebraic hypersurfaces.

These are full examples of the hypotheses, not just lattice lists. A sufficiently large finite complete band contains the sphere position coordinates and the basic flat characters, so separates and immerses the whole product. Its polynomial algebra consists of restrictions of spherical polynomials times finite flat sums. It is stable under the Laplacian by (SB11), hence under gradient pairings and all the required differential words, and spans the entire spectral list. Geodesic trajectories are round great-circle motions followed by the commuting angular motions prescribed by (SB10), so the coordinate functions have finite trigonometric signals. The \(d\) phase speeds consist, in a fixed normalization, of the round rotation speed and the \(l+j\) angular components \(A(m,k)^t\) (momenta now real). A rational relation holding on an open set first loses its round coefficient by varying the radial momentum, then would give a rational radical of \(A\), already excluded. The phase map has full differential rank at a point with nonzero radial momentum, since the round motion is transverse to the principal angular orbits there. The phase rank is exactly \(d\).

In dimension four this gives both \(S^2\) with two translation directions and Berger \(S^3\) with one, including the round \(S^3\) limit. In both cases the frequency rank on the unit shell is \(d-2\) for a rank-one deficiency of \(A\), and \(d-3\) for the round three-sphere case where the deficiency is two, by PC. The two-sphere example always has deficiency one.


## SB8. A sharp arithmetic dichotomy when the angular coefficients are independent

This section concerns the two explicit product presentations, with all modes retained. Write \(z=(m,k)\in\mathbb Z^{d-1}\), and let \(A\) be the angular matrix in (SB10), including the constant Hopf correction if present. The energy is
\[
                          c\,n(n+r)+z^t A z .                    \tag{SB12}
\]
Suppose that the entries of \(A\) on and above its diagonal are linearly independent over \(\mathbb Q\). This condition is possible even though \(A\) is singular. Indeed for generic \(D,B\), a rational trace relation among the entries would vanish as a polynomial in the entries of \(D,B\). The terms of degree two, then one, then zero in \(D\), each linear in \(B\), force successively the collapsing block, mixed block and remaining block of the coefficient matrix to vanish, since \(j\ge1\).

**Theorem SC.** Under this independence hypothesis, bounded multiplicity of (SB12) is equivalent to
\[
                   c\notin\mathbb Q\, (u^t A u)
                    \quad(0\ne u\in\mathbb Q^{d-1}).             \tag{SB13}
\]
If bounded, multiplicities are at most four. The bound four is attained in some examples of both types. If (SB13) fails the multiplicities are unbounded even on labels strictly inside the angular-weight cone.

To see this, the map \(F\mapsto\operatorname{tr}(AF)\) is injective on rational symmetric matrices. If \(c\) is outside its image, equality requires \(n=n'\) and \(zz^t=z'z'^t\), giving multiplicity at most two. Otherwise let \(F\) be its unique rational preimage. For any equal-energy pair one has
\[
                  zz^t-z'z'^t
                      =\big(n'(n'+r)-n(n+r)\big) F .             \tag{SB14}
\]
If \(\operatorname{rank}F>2\), again only the two sign choices occur. If \(\operatorname{rank}F=2\), any pair with distinct degrees has independent \(z,z'\) spanning the image of \(F\). All labels of that energy then lie in this fixed plane (for the angular part), up to signs. In the plane the determinant of \(zz^t+tF\) is a degree-two polynomial in \(t\) with nonzero top coefficient. It has at most two zeros. Thus at most two outer products, each with at most two vector representatives, are possible. Positive or negative semidefinite \(F\) of rank two cannot even occur as a nonzero multiple of the difference in (SB14), by inertia.

To realize multiplicity four choose a generic angular matrix with the indicated independence and take \(b=0\) if the three-sphere is used. Take two distinct positive even degrees \(n<n'\), say 2 and 4. For \(z\) take zero collapsing weight and a sufficiently large integer translation vector, and for \(z'\) take a nonzero even collapsing weight of size two and zero translation vector. The angular vectors are independent and satisfy the weight conditions. Put
\[
                       c=\frac{z^t A z-z'^t A z'}
                              {n'(n'+r)-n(n+r)}>0 .
\]
Then \(F\) has rank two and these four signed labels coincide in energy.

Finally rank one means exactly \(F=f u u^t\) for a primitive integral vector \(u\) and nonzero rational \(f\). Restrict to \(z=su\) and put \(N=2n+r\). Up to constant translation and multiplication by \(4/c\), the energy becomes
\[
                         N^2+\frac4f s^2 .
\]
The congruence conditions \(N\equiv r\bmod4\), \(s\equiv0\bmod 2\) suffice for the parity restrictions in both models. The inequality \(N>r+2|s|\|u_{\rm col}\|_1\), with \(u_{\rm col}\) the collapsing coordinates, gives the required strict cone. For any prescribed number of labels choose that many distinct sufficiently small rational rotations or hyperbolic rotations of this quadratic form by the Cayley transform in [RX2](review-AX.md). Explicitly take an integral nonzero multiple \(J\) of
\(\begin{pmatrix}0&-4/f\\1&0\end{pmatrix}\), and matrices \((1+tJ)(1-tJ)^{-1}\) with \(t=4/q\), \(q\) odd and sufficiently large. Each differs from the identity by eight times a matrix with odd denominator. The images of \((1,0)\) are distinct and inside the open cone of positive first coordinate and sufficiently small second coordinate. Take a common odd denominator \(D_0\) and arbitrarily large positive \(N\equiv r\bmod4\) divisible by \(D_0\). Applying the matrices to \((N,0)\) produces distinct integral pairs satisfying the prescribed congruence and strict inequality, at one energy. This proves unboundedness and finishes SC.

The rank-two case also separates the bounded-multiplicity requirement from a generic assumption on all quadratic coefficients. No independence of the spherical constant from the angular entries is necessary for bounded multiplicity.



## SB9. Visible labels and a failure of the finite-orbit hypothesis

For the product presentations the indices in (SB11) can themselves be taken as QL leading labels. Use as angles the unit-speed-angle rotation along the round great circle, axial rotations, and flat translations. Their commuting momenta are the ordinary positive round angular momentum, the axial weights and the flat momenta. The convention for the first rescales the speed by the radius, so its circle parameter has period \(2\pi\). These actions are linearly independent on the regular tori: at nonzero radial momentum the first angular generator is transverse in position to the others. The old time flow is generically dense in them when the rational radical condition above holds. Thus these are valid angular variables, allowing the finite-cover convention of QL. In particular there is indeed just one nonlinear action direction in these examples, the square root of the round cometric. The other momenta are linear, and the nontrivial sign of the square root is seen by continuation around the complex null quadric of a sphere cotangent fiber.

A degree-\(n\) harmonic polynomial \(Y\), restricted to the chosen great circle through orthonormal real vectors \(u,v\), has top Laurent coefficient \(2^{-n}Y(u-i v)\) on the unit-radius reference sphere. It is nonzero for generic \((u,v)\). Indeed otherwise the homogeneous polynomial would vanish on the full complex null quadric, since each nonzero null vector has orthogonal real and imaginary parts of equal length. It would be divisible by the squared radius and so zero by the harmonic decomposition. Take a generic reference torus avoiding the countably many zero sets for the selected weight basis. This is possible also with nonresonant time and regular projection, by intersecting countably many dense open conditions on phase space. The other angular characters of a basis member are exactly its axial and translation weights. Thus every direction with positive first coordinate and rationally independent entries assigns leading exponent \((n,m,k)\). Distinct basis members give distinct leading exponents and no further labels for their linear span.

In particular the multiplicity-four examples in SB8 do **not** admit (QL5) in these coordinates, even for the reached labels. To verify this, an affine rational isometry of (SB12) must preserve the center \((-r/2,0)\), since the critical equations have only one rational solution by the absence of a rational radical. Center at this point and put \(N=2n+r\). In the rank-two case of SB8 the rational linear transformation \((N,z)\mapsto(N',z')\) now preserves the matrix polynomial
\[
                          zz^t+\tfrac14 N^2 F.
\]
Indeed its trace pairing with \(A\) is preserved and the pairing is injective on rational coefficients. At \((1,0)\) the rank-two property forces \(z'=0,\ N'=\pm1\). Comparing the mixed \(N,z\) terms then gives \(N'=\pm N\) identically, with no linear contribution from \(z\). Thus every such isometry preserves the nonnegative spherical degree whenever both labels are actual labels. The two distinct degrees at the exhibited collision cannot be identified by any of them.

Nevertheless the stronger visible-label count condition (V2) of [review-quantized](review-quantized.md) holds here with four, by the direction-independent labeling just proved. The direct grid is available also: multiplication by a fixed finite sum moves \((m,k)\) by a finite list and changes \(n\) by at most its largest spherical degree. The upper degree bound follows by polynomial multiplication, the lower by taking the adjoint and interchanging the degrees. The real sine and cosine basis can group opposite weights and use absolute values of the axial and translation indices for bounded cell occupancy. This gives the dimension-\(d\) grid directly even at cross-degree collisions. For the one-time selector the rational anisotropy alternative of [Theorem V](review-quantized.md) holds directly. A rational zero \((v,z)\) of the unshifted quadratic would force \(v^2 F+zz^t=0\) by trace injectivity. Rank two of \(F\) implies \(v=0\) and then \(z=0\). Thus the model exhibits the sharp placement conclusions in this class even though the proposed finite-orbit collision criterion fails.



## SB10. Arbitrarily many curved factors in the symmetric screw class

The sign-block reduction does not imply that only one nonlinear action can occur. The following classification handles any number of them within a geometric class. It needs no list of irreducible symmetric spaces.

Let \(Y=G/K\) be a simply connected compact symmetric space of compact type with its symmetric metric. Use an effective connected compact transvection group up to finite central kernel, so the Lie algebra \(\mathfrak g=\mathfrak k\oplus\mathfrak p\) is compact semisimple and the isotropy representation is faithful infinitesimally. Let \(X\) have a finite Riemannian cover of the form
\[
             (Y\times\mathbb R^j)/\mathbb Z^j ,
\]
where the lattice acts by full-rank translations and by commuting rotations in a fixed torus of \(G\) on \(Y\). The Euclidean factor may be zero. Normalize the translation lattice to \(2\pi\mathbb Z^j\) by linear coordinates with constant metric.

**Theorem SY.** If the phase rank is maximal in the geometric sense that a geodesic state has orbit closure of dimension \(\dim X\), then \(Y\) is a product of round two-spheres and round three-spheres and the lattice rotations are dense in a maximal torus of \(G\). The same conclusion follows from the full regular phase hypothesis of QL. Conversely every such product with dense lattice rotations has maximal phase rank. With generic parameters on the displayed screw cover the spectral multiplicities are at most two even with any finite number of spherical factors.

**Rank obstruction.** Take a lift of a geodesic with initial horizontal generator \(P\in\mathfrak p\), translating the basepoint by an element of \(G\) if needed. Extend \(P\) to a maximal abelian \(\mathfrak a\subset\mathfrak p\) and write \(r=\dim\mathfrak a\). The symmetric-space geodesic is a translate of \(\exp(tP)K\); the compact closure of \(\exp(\mathfrak a)\) has dimension \(r\). Indeed the involution defining the symmetric pair acts by inversion there, so its Lie algebra is still in \(\mathfrak p\), where maximality applies. Write \(l\) for the dimension of the closure of the lattice rotations. A finite-index lattice removes the finite component group of that closure. Untwist the quotient by extending the lattice rotations linearly in angles to the real translations, with values in the connected \(l\)-torus. Then the geodesic and its velocity are smooth functions of at most
\[
                            r+l+j
\]
angles, comprising the horizontal motion, the correcting rotation and the flat position modulo its lattice. Commutation of the rotation with the original geodesic generator in \(G\) is unnecessary: take the product of the two motions in the given order. This bounds the dimension of the compact state orbit closure, including on the finite quotient. A full regular phase torus thus requires
\[
                       \dim Y\le r+l\le r+\operatorname{rank}G .  \tag{SB15}
\]

Here is a direct reverse inequality and the equality case. Simultaneously diagonalize the commuting skew-adjoint \(\operatorname{ad}(\mathfrak a)\) for a positive invariant inner product, chosen invariant under the involution as well. Choose one representative \(\alpha\) per nonzero pair of restricted weights \(\pm i\alpha\), with multiplicity \(m_\alpha\). The involution exchanges the two complex eigenspaces and conjugation exchanges them as well. The corresponding real summand therefore has \(m_\alpha\) dimensions \(\mathfrak p_\alpha\) in \(\mathfrak p\) and \(m_\alpha\) in \(\mathfrak k\). The zero summand is \(\mathfrak a\oplus\mathfrak m\), \(\mathfrak m=Z_{\mathfrak k}(\mathfrak a)\), by maximality. A maximal abelian subalgebra of \(\mathfrak m\) together with \(\mathfrak a\) is maximal abelian in \(\mathfrak g\). Since \(\mathfrak m\) acts faithfully on the sum of the \(\mathfrak p_\alpha\) and preserves each, its rank is at most \(\sum_\alpha\lfloor m_\alpha/2\rfloor\) by simultaneous real rotation planes. The weights span \(\mathfrak a^*\) since \(\mathfrak g\) has zero center. Consequently
\[
 \dim Y-r-\operatorname{rank}G
     =\sum_\alpha m_\alpha-r-\operatorname{rank}\mathfrak m
     \ \ge\ \sum_\alpha\lceil m_\alpha/2\rceil-r\ \ge\ 0 .       \tag{SB16}
\]
Equality requires exactly \(r\) mutually independent weights, each with multiplicity one or two, and \(l=\operatorname{rank}G\).

For clarity, these equalities force the product geometry. Weight summands for different \(\alpha\) commute by the bracket rule, since no sum or difference of distinct weights is a weight or zero. For a real nonzero \(Z\in\mathfrak p_\alpha\) and \(H\in\mathfrak a\) with \(\alpha(H)\ne0\), the bracket \([Z,[H,Z]]\) lies in \(\mathfrak a\): twice the weight is absent, and the parity is \(\mathfrak p\). Pairing with \(H'\in\mathfrak a\) gives the nonzero multiple \(\alpha(H)\alpha(H')|Z|^2\), by skew-adjointness. It therefore spans the dual line of \(\alpha\). By Jacobi this line commutes with every other weight summand. The spaces \(\mathfrak p^i=\mathbb R\alpha_i^\sharp+\mathfrak p_{\alpha_i}\) thus commute mutually. Together with their own brackets they generate commuting symmetric ideals, since the transvection algebra is generated by \(\mathfrak p\). Their sum is direct by the zero center. On each such space of dimension two or three the isotropy algebra acts transitively on its unit sphere. Indeed \([H,Z]\) sends \(H\) to a nonzero multiple of \(Z\); since these span the tangent plane at the axial unit vector, the compact isotropy orbit is open and closed. In dimension at most three this gives the full rotation action (in dimension three a proper subalgebra of \(\mathfrak{so}(3)\) has dimension at most one). In particular there are no fixed tangent vectors in a factor, and invariance of the actual metric makes the distinct factors orthogonal. Each has constant positive curvature by this isotropy and compact type. The commuting factors give a local Riemannian product, hence the simply connected complete \(Y\) is the product of the indicated round spheres.

**Converse and multiplicities.** In standard axial and coordinate-plane tori let \(m\) collect all the integer spherical weights and \(k\in\mathbb Z^j\) the translation frequencies. The density condition is exactly the absence of nonzero integral \(m\) with \(D m\in\mathbb Z^j\), writing \(D\) for the twist matrix as in (SB10). In untwisted coordinates the angular speeds from the translations are \(D^t v,v\) with \(v\) the freely variable flat velocity. Each spherical factor contributes one independently variable round speed. Hence the generic time line has no integral relation. The phase map has full differential rank when the spherical meridian velocities are nonzero, and the closure has the full dimension. Taking a finite quotient preserves this dimension.

The product-spectrum formula on the screw cover is
\[
           \sum_i c_i n_i(n_i+r_i)
                     +(k+Dm)^t B(k+Dm),\qquad r_i=1\text{ or }2 ,
\]
with the factorwise restrictions in (SB11). It follows by the same volume and mode calculation. Algebraic independence of the radii parameters \(c_i\), the independent entries of \(B\), and the entries of \(D\) gives equal individual \(n_i\)'s and just the common sign ambiguity for \((k,m)\), by the outer-product argument of SB7. Finite quotient multiplicities cannot increase. This also gives arbitrarily many nonlinear action coordinates in the maximal phase setting: take one positive round norm per factor and the linear angular and translation momenta. Each norm is a square root of a rank at least two quadratic on its own cotangent space. The corresponding independent sign changes appear already by varying these momentum variables around their separate complex null divisors.

In dimension four the nonflat symmetric examples of full phase rank on such covers are exactly the \(S^2\) plus two translation directions and the round \(S^3\) plus one. Two round two-spheres alone leave no flat direction and cannot meet the density requirement. SB also permits the nonround Berger three-sphere with one translation, outside the symmetric class.


## SB11. Exhaustion of the locally symmetric case

**Corollary.** Under the full phase hypotheses of QL and the geodesic conclusions of [PC](phase-growth.md), every closed locally symmetric example admits the finite cover in SY. Thus SY classifies maximal phase rank within the locally symmetric class, including when the reached multiplicities are bounded. The geometric necessity does not require the arithmetic multiplicity bound.

Here are the covering details. By the complete simply connected symmetric-space decomposition [Eschenburg, §§1–3](https://myweb.rz.uni-augsburg.de/~eschenbu/symspace.pdf), the universal Riemannian cover is a product of Euclidean, compact-type and noncompact-type factors. Noncompact type is impossible. Indeed the polynomial fixed-horizon cover of PC, restricted to the unit directions at one basepoint, lifts to a polynomial cover of their unit-time-step endpoints at distances up to any integer \(N\) in the universal cover, by balls of a fixed small radius. Use tolerance less than one fourth of the injectivity radius downstairs. Two paths uniformly close at every time with identical starts downstairs lift, with equal chosen start, to paths uniformly close: at each time the short lift is unique and varies continuously. A representative from each nonempty restricted cover element and every integer time through \(N\) therefore cover the universal ball of radius \(N\) by a polynomial number of balls of radius \(1+\epsilon\), using minimizing geodesics. These balls have uniformly bounded volume by homogeneity.

A nontrivial noncompact-type factor has nonpositive curvature and some strictly negative sectional curvature. On a nonempty open set of unit directions at one point, one eigenvalue of the radial curvature operator is bounded above by \(-\delta<0\). Parallel curvature keeps that spectrum constant along the ray. In polar coordinates the corresponding Jacobi factor is at least \(\sinh(\sqrt\delta\,t)/\sqrt\delta\); every other factor is at least \(t\). The global exponential coordinates of the simply connected nonpositive factor therefore give exponential ball volume. Taking a product with fixed small balls in the other factors contradicts the polynomial bound.

On the remaining \(Y\times\mathbb R^j\) the full deck group preserves the Euclidean splitting by the parallel fields, and the compact factor has compact isometry group. Its projection to the Euclidean isometry group is discrete, since a convergent sequence of projected elements admits convergent compact components along a subsequence, contradicting discreteness unless eventually repeated. The kernel is finite and the image cocompact. By the [first Bieberbach theorem](https://www.math.uni-bielefeld.de/~sek/select/rw4.pdf#page=2), restrict to a finite-index subgroup projecting to the translation lattice. Centralize the finite kernel by another finite-index restriction. The commutators of any lifts of lattice basis vectors now lie in that finite central kernel. Raising all the chosen lifts to a common multiple of its exponent makes them commute. The subgroup they generate has injective lattice projection and finite index. Finally the compact projection has abelian closure with finitely many connected components; pass to the preimage of its identity component. This is the required graph of a lattice in translations and a compact torus.

For completeness this last compact torus is in the connected transvection group of the compact factor. At a fixed origin the differential of a connected stabilizer preserves curvature. On the infinitesimal level such a skew endomorphism \(D\) of \(\mathfrak p\) extends to a derivation of \(\mathfrak g\) by commutator with \(D\) on \(\mathfrak k\subset\operatorname{End}(\mathfrak p)\): curvature identifies the action of \([X,Y]\) with \(-R(X,Y)\), and curvature preservation gives precisely the derivation rule on these generators. The mixed and isotropy brackets obey it by the commutator identity. A derivation of the compact semisimple algebra is inner. One short verification uses the negative Killing form. Derivations are skew by differentiating invariance of that form, and \(\operatorname{ad}\mathfrak g\) is an ideal in the derivation algebra. Its orthogonal complement under negative trace is another ideal and centralizes it. A derivation commuting with every \(\operatorname{ad}X\) has \(\operatorname{ad}(DX)=0\), hence vanishes. The inner generator of the extension belongs to \(\mathfrak k\), since the extension commutes with the symmetric involution and the Lie algebra has zero center. Thus the connected isotropy introduces no new infinitesimal isometries. This proves the covering assertion without a classification of symmetric pairs.
