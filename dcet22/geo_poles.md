# No extra meridian sheets on a nonperiodic reflected sphere with a pole pair

## 1. Scope and theorem

Consider the two-torus actions on \(S^4\) and \(\mathbb{CP}^2\) in [BR](../dcet21/rf_round.md). Use a complete nonconstant band with a gradient-algebra embedding and the all-order high-rank comparison of [FL](../dcet21/rf_final.md). This means infinitely many common times with bounded jumps or a prescribed finite list of rational rank \(r>n\) in the tested dimension \(n\). Assume the reflected sphere is nonperiodic and has a vertex pole pair as in FL, Alternative 1. This includes every nonperiodic reflected triangle in that setting. The key input on the pole pair is a common prime period, the two orthogonal mirrors through the poles, and the smooth one-to-one polar parametrization away from the poles.

**Theorem NP.** These assumptions are incompatible. Consequently every such comparison on the projective triangle forces the standard Fubini–Study metric up to scale and equivariant diffeomorphism. On the bigon a nonperiodic reflected flow would have to lie in the second alternative of FL, where one mirror fixes all leaves of the torus foliation and the other reverses them.

The positive projective example has minimum five for every common compact positive interval, by BR. The obstruction for a prescribed finite list excludes only dimensions \(n<r\). The proof below concerns the high-rank regimes. It does not infer any single-time exclusion from nonperiodicity. The algebraic argument uses full orbit separation on the reflected chamber. It is stated here under the gradient embedding hypothesis.

The proof uses ideas from [ASP](../dcet21/audit_spherical.md), especially the angular field and the behavior of a hypothetical nonreal meridian along a real mirror. We give all the new steps, including a low-degree integral argument distinguishing at most three candidate meridian lines.

## 2. Coordinates and the radial field

Normalize the common meridian period to \(2\pi\). Denote the pole pair by \(o,o'\), the polar arclength by \(s\in(0,\pi)\), the ordinary direction angle at \(o\) by \(\psi\), and write
\[
             z=\cos s,\qquad x=\cos^2\psi,\qquad
                    g=ds^2+D(s,\psi)^{-1}d\psi^2 .
\]
The first two mirror reflections act as the two independent coordinate sign changes on initial directions. In the triangle a third reflection interchanges the poles. It preserves the two labeled sides individually. The meridian transfer at \(o'\) is orthogonal by [ASP and AST](../dcet21/audit_spherical.md), with the same squared direction coordinates. Therefore the third reflection acts by \(s\mapsto\pi-s\) and preserves \(x\). Its fixed circle is \(s=\pi/2\), since every fixed point has that value of \(s\) and a circle contained in a circle is the whole circle.

Let \(\mathcal B\) be the complexified residual-torus-invariant gradient algebra on the meridian parametrization. A finite list of its real functions separates all points of the closed chamber, by the invariant character argument of [GW §8](../dcet21/geo_weight.md). Two of them have independent differentials somewhere. From [ASP §§7–9](../dcet21/audit_spherical.md) we have
\[
       \mathcal B\subseteq\mathbb C[z,x],\quad
       E=\operatorname{Frac}\mathcal B,\qquad
       E(z)=\mathbb C(z,x)=:K.                                  \tag{NP1}
\]
In the triangle all members are even in \(z\). The cometric is rational over \(K\) in the variables \(z,x\) by the gradient Gram matrix. In any two independent coordinates \(u,v\) of \(\mathcal B\), its entries are in \(E\). Moreover \(\partial_u,\partial_v\) preserve \(E\), since they are calculated by inversion of the gradient Gram matrix and contraction with \(\Gamma\). Thus the time jets of all invariant geodesic signals have coefficients in \(E\) as polynomials in cotangent components dual to \(u,v\).

The extension \(K/E\) is finite separable by transcendence degree two. At a generic real point the conjugates from all \(E\)-embeddings into a splitting field give finitely many complex coordinate germs \((z',x')\). A local model is given by the roots of a primitive-element polynomial off its discriminant and finitely many denominators. They define complex local isometries in the sense that the \(u,v\) coordinates and their cometric are preserved. One can lift to \(s',\psi'\) by the local cosine coordinates at such a point. The radial unit covector \(ds'\) is closed and has squared length one for the complex bilinear metric. Count the distinct **projective** covector lines \([ds']\) among these conjugates by \(N\). This counts neither the two signs of the covector nor the two pole choices when they give the same line. In particular the radial line of the starting sheet is included.


## 3. A first integral of degree at most six over \(E\)

Choose a finite real separating tuple from the algebra and a real scalar combination detecting its maximal number of vector frequencies on the reflected geodesic flow. Use the same real scalar combination for every initial state. Such a choice is obtained at one maximizing state by avoiding finitely many proper linear subspaces. The leading derivative Hankel determinant at this maximum is analytic and nonzero on a dense open subset. Its monic frequency polynomial \(p\) has simple real roots on that subset. The coefficients are rational expressions in the jets there, are constant along the motion, and extend analytically as homogeneous fiber polynomials everywhere by [AC §3](../dcet21/audit_rc.md) and [RN §3](../dcet21/rf_null.md). Use the real frequency roots, i.e. divide the derivative roots by \(i\). On a regular chart the polynomial is over \(E(p_u,p_v)\), where \(p_u,p_v\) are momentum coordinates. The frequency support is symmetric about zero by reality of the detecting function.

The rational vector space spanned by its roots in a splitting field has dimension exactly two. To justify this, on a regular open set order the simple real roots. Their integer relations in the function field are exactly those holding identically on the ordered analytic branches since these roots generate one copy of the splitting field. A dense set of velocities realizes precisely those numerical relations, by the analytic identity theorem and countable exclusion. A signal is the continuous image of the orbit closure on the unit state bundle under the full trajectory map. In FL each such closure is a circle or a two-torus with translation. Equivalently, along that orbit every Fourier frequency of a continuous observable belongs to the additive group generated by at most two real angular velocities, by uniform approximation by torus polynomials and time averaging. Thus the rank is at most two. Rank at most one on a generic open frequency chart would give the periodicity excluded in [FL §2](../dcet21/rf_final.md), by common local period, chamber separation and analytic continuation of the unit geodesic flow. Homogeneity gives the same result on the open cotangent cone.

Write \(\omega_1,\omega_2\) for an integral basis of the lattice generated by the roots. The finite Galois group acts on this lattice through a finite subgroup of \(\operatorname{GL}(2,\mathbb Z)\). It fixes an inner product by averaging and may thus be represented orthogonally after a constant linear change of the frequency coordinates. In these coordinates write the two functions as \(a,b\). Adjoin \(-I\) if necessary to the finite group. The subgroup of rotations is cyclic of order \(l\in\{2,4,6\}\), since its generator has integral trace \(2\cos(2\pi/l)\). Align an axis with a reflection if there is one. Thus the two invariant expressions
\[
                        a^2+b^2,\qquad \operatorname{Re}(a+ib)^l   \tag{NP2}
\]
are real polynomials in \(a,b\), of even degree at most six, fixed under this group. The real-part notation denotes the formal polynomial \(((a+ib)^l+(a-ib)^l)/2\). They lie in \(E(p_u,p_v)\). Each is a polynomial in the frequency roots with constant coefficients. Even when roots collide these expressions extend as globally defined analytic homogeneous fiber polynomials.

Here is justification of the last point. The rational expression over \(E\) in the coordinates \(u,v\) defines a meromorphic germ on every coordinate chart of the analytic cotangent manifold. Write the momenta there by inversion of \(du,dv\) on the regular locus. The denominators are nonzero analytic germs by the identity theorem on the connected manifold. Each expression in (NP2) is integral over the local analytic ring since all roots of the monic analytic polynomial \(p\) are integral there. More explicitly one may multiply the factors \(Z-\mathcal P(\omega)\) over all permutations of a labeling of the roots, for the appropriate fixed polynomial expression \(\mathcal P\) in the labeled values. Its coefficients are symmetric polynomials in the roots, thus analytic functions of the recurrence coefficients. The meromorphic germs are consequently analytic by integral closedness. Homogeneity on the cotangent cone extends over the zero section and forces polynomiality in momenta of the given degree. These integrals are invariant under the mirrors by their rational expression over \(E\). They are geodesic first integrals by the frequency invariance on the original regular patch and analytic continuation.

At least one of (NP2) is nonconstant on the unit bundle. Otherwise the pair \(a,b\) would take only finitely many values there, so all the generic frequencies would be fixed locally. The analytic coefficients of the recurrence would then be constant on the connected unit bundle. The same fixed frequency list, possibly with some zero amplitudes, gives every unit trajectory signal of the tuple by analytic continuation and Vandermonde inversion. On the open set of nonzero amplitudes all these frequencies are fixed. We rule this out directly. In this case the supremum over time of the differential of the tuple signal is bounded, by the fixed-frequency formula and its smooth amplitudes. But the meridian return expansion of ASJ2 may have linear shear zero, so the first derivative alone does not suffice. Instead, the same bounds hold at every fixed jet order, by the same formula. At a generic regular meridian point choose two tuple components forming coordinates and two sufficiently close fixed observation times to recover the full state along returns by the inverse function theorem. Include the two components forming independent coordinates at the outset. The full derivatives at every fixed order of \(G^{2\pi j}\) at that point are bounded uniformly over integers \(j\), by this fixed local inverse, since every iterate returns exactly to the same point. The Poincaré return on a transverse annulus at that point is the local fixed-annulus crossing obtained by a bounded short flow starting from \(G^{2\pi j}\), so it has the same jet bounds for every \(j\) at that point. The jet of first nonzero twist order \(m\) in ASJ2 has coefficient \(j A\) on the \(j\)-th return, \(A\ne0\), a contradiction. Equivalently one can use the dense family of distinct rational-period tori whenever available.

## 4. Counting conjugate meridian lines

Let \(J\) be one of the nonscalar integrals just proved, of degree \(m\le6\). On the central meridian torus it is constant at unit speed. Indeed the first coefficient of its expansion in angular momentum is constant by ASJ2, or use approximation by dense leaves of FL. Subtract the corresponding multiple of \(H^{m/2}\), where \(H\) is the kinetic energy. The result still denoted by \(J\) is nonzero and vanishes on meridians. At unit speed on a positive polar annulus let its first nonzero angular momentum power be \(k\). Its coefficient is a nonzero constant by ASJ2. The mirror \(\psi\mapsto-\psi\) acts by sign on the angular momentum, forcing \(k\) even. In homogeneous momentum variables \(P,T\) for \(s,\psi\) this means
\[
     J=\sum_{j=k}^m A_j(s,\psi)P^{m-j}T^j,\qquad
                   A_k(s,\psi)=c\ne0,\qquad k\ge2.               \tag{NP3}
\]
The coefficient is independent of the section \(s\) also by differentiating the first-integral equation at the lowest power of \(T\). The expression holds throughout the real polar cylinder. In the coordinates \(u,v\) every coefficient is in \(E\), by the rational membership and polynomiality in independent momenta. Polynomial division over the field \(E\) gives the same quotient as on a generic analytic patch.

The projective line of \(ds\) has multiplicity \(k\) in this homogeneous binary form. Its projective coordinates belong to \(K\), since the direction is that of \(dz\) and \(\partial_u,\partial_v\) extend as rational differentiations to \(K\). Thus all \(N\) conjugate lines have the same multiplicity and \(kN\le m\). In particular
\[
                               N\le3 .                            \tag{NP4}
\]


## 5. A real alternate line cannot occur

Use finite real invariant expressions separating the chamber. We choose these to include one extra invariant \(\rho\) with the properties
\[
       \rho(\gamma_\psi(0))=0,\quad
        \left.\frac{d^2}{dt^2}\right|_{t=0}\rho(\gamma_\psi(t))>c_0>0
                                   \quad\text{independently of }\psi .
                                                                    \tag{NP5}
\]
In fact the second derivative can be made a fixed positive constant. At the corresponding total fixed point, use the full gradient embedding on the four-manifold. Take a linear combination and a positive quadratic form in the differences of its coordinates from their values at that point, chosen so the Hessian is twice the original inner product there. Average over the torus, preserving this Hessian because the point is fixed. This gives a radial invariant expression with second derivative two in every unit meridian direction. It holds also for complex directions by polynomial identity in \(x=\cos^2\psi\). Include also a real invariant expression \(h\) for which one meridian harmonic coefficient is nonconstant in \(x\), which exists by chamber separation.

For each invariant \(f\), denote its polynomial by \(F_f(z,x)\). Along a conjugate meridian the following identity holds as an analytic germ at a generic real point \(q\) with complex initial unit covector \(\alpha=ds'\):
\[
      f(\exp_q(t\alpha^\sharp))=F_f(\cos(s'+t),x').              \tag{NP6}
\]
Indeed the local isometry from Section 2 sends the radial trajectory from the point with coordinates \((s',\psi')\) back to the indicated complex trajectory. Equivalently every derivative at zero agrees by the coordinate formula for the geodesic equation. The identity includes both orientations with \(s'\) negated accordingly. Each \(F_f(\cos t,x')\) is an even trigonometric polynomial in \(t\), with equal \(j,-j\) coefficients \(c_{f,j}(x')\).

If the covector line is real, the normalized covector is real as well by positive definiteness. Then the left side of (NP6) is a real-valued function of real \(t\) near zero. Comparing coefficients at \(j,-j\ne0\) of the right side forces \(\operatorname{Im}s'=0\) as soon as any of these coefficients is nonzero. This holds for \(\rho\) by (NP5). The identity for the real trajectory extends throughout real time by analyticity. At \(t=-s'\) all invariant values then agree with their values at \(o\), since \(F_f(1,x')\) is identically that value as a polynomial in \(x'\). Chamber separation puts this trajectory at a pole at that time. Every real geodesic through a pole is one of the given meridians. The one-to-one polar chart and its reversal at the opposite pole identify the unique radial unoriented line at any other real point. Thus there is only one real line. Complex conjugation pairs the other ones at a generic real point. Consequently \(N=1\) or \(3\). If \(N=3\), then \(m=6,\ k=2\), and the three directions of (NP4) are all the roots of the form, each double.

There is a useful boundedness consequence even at limits of the regular patches. As long as the initial complex unit covectors stay in a bounded subset over a compact real patch, all the finitely many coefficients
\[
                 c_{f,j}(x')e^{ijs'},\quad c_{f,j}(x')e^{-ijs'}
\]
remain bounded. The coefficients are linear combinations of the fixed finite initial jets at the real point with its complex initial covector, by the constant integer list of possible meridian frequencies. Their products bound \(c_{f,j}(x')^2\). Using \(h\) gives boundedness of \(x'\) by a nonconstant polynomial test. Using \(\rho\), the second derivative at the vertex in (NP5) is a fixed nonzero linear combination of its nonconstant-frequency coefficients. At least one such coefficient therefore stays bounded below in modulus. It follows that \(|\operatorname{Im}s'|\) stays bounded too. In particular this argument needs no assumption of properness of the radial map on the complex affine plane.


## 6. A global cubic and its null symbol

Assume \(N=3\). After dividing (NP3) by the constant leading coefficient, the homogeneous form on the whole cylinder has the square root
\[
              I=P^2 T+b(s,\psi)PT^2+c(s,\psi)T^3 .               \tag{NP7}
\]
To see this, the three double roots give a square on a dense open set. Comparing the \(P^3T^3\) and \(P^2T^4\) coefficients of the square gives unique real analytic expressions for \(b,c\) there and on the entire cylinder. The remaining polynomial identities extend by continuity. The Poisson equation for \(I^2\) gives the same equation for \(I\) by cancellation. Thus \(I\) is a cubic first integral on the cylinder. The fixed normalization makes \(I\) invariant under the vertex half-turn and anti-invariant under either meridian reflection. In particular \(b,c\) are \(\pi\)-periodic in \(\psi\).

The Hamiltonian \(H=(P^2+D T^2)/2\) gives exactly
\[
 \begin{split}
 b_s&=\tfrac12 D_\psi ,\\
 c_s&=D_s+bD_\psi-D b_\psi,\\
 0&=D c_\psi-\tfrac12 bD_s-\tfrac32 c D_\psi .                  \tag{NP8}
 \end{split}
\]
The first equation includes the contribution \(-\tfrac12 D_\psi T^2 I_T\), even at its lowest angular order. Near \(o\), the angular Jacobi coefficient has expansion \(s-K(o)s^3/6+O(s^4)\), so \(D=s^{-2}+K(o)/3+O(s)\) and \(D_\psi=O(s)\). All angular derivatives of the remainders have the stated bounds. Integrating the first two equations gives
\[
              b=b_0(\psi)+O(s^2),\qquad
              c=D+b_0'(\psi)/s+c_0(\psi)+O(s).
\]
The \(s^{-3}\) coefficient of the third equation is \(b_0''+b_0=0\). Since \(b_0\) is \(\pi\)-periodic, it vanishes. The next order \(s^{-2}\) gives \(c_0'=0\). Write \(c_0\) for this constant. Therefore
\[
                     I=2HT+O(s^3)\,|p|_g^3                       \tag{NP9}
\]
on real covectors uniformly as \(s\to0\), because \(|T|=O(s)|p|_g\) and \(c-D=O(1)\). The same statement holds at the opposite pole using its local polar azimuth. Indeed the endpoint angular transfer is orthogonal, as noted in Section 2, so its angular covector differs at most by sign and its radial covector by sign. Multiply the local expression for \(I\) by a sign if necessary. The same calculation applies there.

In a conformal coordinate \(\zeta\) on the underlying oriented sphere, the coefficient of \(p_\zeta^3\) is a holomorphic contravariant cubic tensor on the punctured sphere. This follows by taking the coefficient of \(p_\zeta^4\) in the first-integral identity with \(H\), exactly as for degree two in [GW §4](../dcet21/geo_weight.md). Its coefficient is \(O(s^3)\) at each pole by (NP9), since the trace term \(2HT\) has no pure cubic part. The bound on real covectors controls all coefficients by equivalence of norms on the fixed finite-dimensional polynomial space, including complex evaluations. Thus both singularities are removable and the coefficient has a zero of order at least three at each.

If the holomorphic cubic part were identically zero the real cubic would be \(2H\) times a linear form at each point. The nonradial roots would then be null, impossible since every generic conjugate direction has a unit representative. Therefore the cubic part is nonzero. On the Riemann sphere a nonzero holomorphic section of the third tensor power of the holomorphic tangent line has exactly six zeros counted with multiplicity. Indeed in a plane chart its coefficient is a polynomial of degree at most six by the transformation at infinity, which supplies the remaining zeros. It follows that the only zeros are the two poles, each of order exactly three. In particular the other two roots of (NP7) are **never null on the real punctured sphere**. A real homogeneous polynomial has a nonzero null root there precisely when its pure coefficient or its conjugate vanishes.

## 7. The complex meridians along a real mirror

Take the circle of the first mirror through the two poles. Its open arc \(0<s<\pi,\ \psi=0\) has \(b=0\), since that reflection negates \(I\). The two nonradial lines at every point of the arc are the roots of \(P^2+c T^2\). They are distinct, nonreal and non-null. Here are details justifying passage from the generic assertion to this one.

At any point of the real cylinder, approximate any nonradial root by generic conjugates in (NP6). It is distinct from the radial root, since \(I/T=1\) at \(P=1,T=0\). It is not null by Section 6, so the normalized covectors have a convergent subsequence. The boundedness argument of Section 5 gives convergent subsequences of \(x'\) and \(s'\) modulo \(2\pi\), with the imaginary part bounded as well. Equation (NP6) passes to the limit for all initial jets of each function, hence as an analytic germ. If the root were real, the argument in Section 5 still places its real geodesic through a pole, contradicting that it is nonradial. Thus no nonradial root is real. The quadratic factor has real coefficients, so the pair is distinct. This proves the assertion and \(c>0\) along the mirror.

At the mirror the normalized alternate covector \(\alpha=P\,ds+T\,d\psi\) therefore satisfies
\[
                      T^2=(D-c)^{-1},\qquad
                      P^2=-c/(D-c).                              \tag{NP10}
\]
Both \(D-c\) and \(P\) are nonzero on the arc. Near the pole \(c-D\) tends to a nonzero constant. In fact \(I\) at the null covector \(P=i,\ T=D^{-1/2}\) has absolute value \(|c-D|D^{-3/2}\) on the mirror. This null covector has uniformly bounded nonzero Hermitian norm in a regular local chart. The pure holomorphic cubic has a zero of exactly order three at the pole. Its evaluation on this null line, using the conjugate coefficient instead if needed, thus has absolute value comparable to \(s^3\). Since \(D^{-3/2}\asymp s^3\), the assertion follows from the expansion in Section 6. Consequently \(P\) has a simple pole at \(s=0\) as a meromorphic function of the meridian variable restricted to this mirror. The same holds at \(s=\pi\).

The residue of \(P\) at either end is purely imaginary. To see this without choosing an algebraic continuation of \(s'\) on that mirror, choose one of the alternate lines and a normalized sign at any interior point. Near it the other line and the two signs are distinct. The resulting analytic choice \(\alpha\) is closed since it is closed on a dense open set by conjugacy. Choose its primitive \(s'\) by the limiting argument of the preceding paragraph or by continuation from a generic real point nearby. At a generic point \(s'\) is the complex angular lift of an algebraic function \(z'=\cos s'\). We explain why the exponential of a primitive is algebraic over the meromorphic germs in the single real coordinate \(s\) at each endpoint.

For a bounded arc away from the endpoints, a continuous unit choice of \(\alpha\) extends analytically because the quadratic roots stay simple and non-null. A primitive on a simply connected neighborhood of the whole arc, including arbitrarily small positive \(s\), can be obtained by choosing narrow variable-width neighborhoods or by continuation on overlapping disks. The function \(\cos s'\) satisfies the monic polynomial of \(z\) over \(E\), after clearing denominators, by the analytic identity theorem. Upon pullback by \(z=\cos s,\ x=\cos^2\psi\) this is a nonzero polynomial in its unknown with coefficients polynomial in \(z,x\), using (NP1). Divide **all** coefficients by their common maximal power of \(x-1\) before restricting to this mirror. The identity still holds by continuity and at least one restricted coefficient is a nonzero polynomial in \(z\). Thus \(e^{is'}\) on the mirror is a root of a nonzero polynomial with coefficients meromorphic at \(s=0,\pi\), by the substitution \(\cos s'=(e^{is'}+e^{-is'})/2\) and clearing powers. This is sufficient for finite local monodromy: outside isolated coefficient zeros the finitely many roots of the square-free part are distinct. Around a small punctured disk about the pole, \(\alpha\) restricted to the mirror is \(P(s)ds\) with a simple Laurent pole. Continuation of \(e^{is'}\) around it thus multiplies its value by \(\exp(-2\pi\operatorname{Res}P)\). Some iterate must return to the starting value. The residue is purely imaginary as claimed.

By (NP10) the coefficient \(P\) is therefore purely imaginary everywhere on the real open arc, has fixed nonzero imaginary sign and diverges like \(1/s\) and \(1/(\pi-s)\) at the respective ends. The real part of the primitive \(s'\) is constant there, and its imaginary part traverses the whole real line.


## 8. The contradiction at a vertex value

We first describe the ambiguity of a real radial representative. Suppose a field conjugate \((s',\psi')\) satisfies \([ds']=[ds]\) as germs on the initial real chart. The unit normalization gives \(s'=\pm s+\delta\) for a constant \(\delta\). At a generic real point, (NP6) along this real unit direction and (NP5) force \(s'\) real and the time \(-s'\) to be a pole hit. The only such times from an interior point on a meridian are congruent to \(\pm s\) modulo \(\pi\), using the corresponding orientation. Thus \(\delta\) is a multiple of \(\pi\). In the bigon the two pole values are distinguished by the tuple, so \(\delta\) is a multiple of \(2\pi\). In the triangle there is the extra change \(z\mapsto-z\). Consequently the fraction field of the invariant expressions has precisely one possible \(z'\) per conjugate projective line in the bigon, and precisely one \(z'^2\) per line in the triangle. Indeed these assertions hold on the radial line. All field embeddings of \(K=E(z)\) over \(E\) lie in one orbit of the normal-closure Galois group, which acts on the projective covectors by their algebraic coordinate expressions. This transfers the same assertions to each line.

Along the first mirror the reflection interchanges the two alternate projective lines, because \(b=0\) and \(P,T\ne0\) in (NP10). It acts trivially on \(E\). Complex conjugation at real points also interchanges the two lines. Hence a primitive chosen by continuation of an actual conjugate as in Section 7 satisfies
\[
             \cos s'\in\mathbb R\quad\text{on the bigon mirror},
             \qquad \cos^2 s'\in\mathbb R\quad\text{on the triangle mirror}.
                                                                    \tag{NP11}
\]
Indeed the identity on generic reflected charts and complex-conjugate charts follows from the uniqueness of the indicated rational value for the given projective line. It extends to the mirror by continuity, without any assumption of nonvanishing discriminants for the coordinate polynomial there.

In the bigon the fixed real part of \(s'\) must therefore be a multiple of \(\pi\), since its imaginary part varies. Where the imaginary part vanishes we have \(\cos s'=\pm1\). Equation (NP6) at \(t=0\) then gives a pole value of the tuple at an interior point of the meridian, impossible by separation. This use of (NP6) requires attention to the choice of a primitive. Along any compact subarc, the sign is chosen continuously and a primitive is continued from a generic small patch. The same \(z'=\cos s'\) gives a conjugate on a dense open set along the continuation, by the polynomial identity and continuation of the distinct projective line off its exceptional locus. On this set \(x'\) is obtained rationally from \(z'\) and \(E\) by (NP1). At a special point take any convergent subsequence of \(x'\), which is bounded by Section 5 since the normalized covector is bounded there. This gives exactly the asserted pole value as a limit. For the triangle the sign of \(z'\) is immaterial.

In the triangle continue the same primitive from the first mirror onto the entire lifted equatorial circle, starting at \(s=\pi/2,\psi=0\). We use the parameter \(\psi\in\mathbb R\) increasing along that circle, so global single-valuedness after one turn is not being assumed. Reflection in the third mirror acts by \((s,\psi)\mapsto(\pi-s,\psi)\), as in Section 2. It fixes the circle pointwise. Invariance of \(J\) under this reflection, and comparison of the coefficient of \(P^2 T\) in \(I\), give \(b=0\) all along that circle. Thus (NP10) holds at each of its points. Since \(D-c\) is continuous, nonzero and positive at its intersection with the first mirror, it is positive around the equator. Therefore \(T=\partial_\psi s'\) is real, continuous and bounded away from zero, with fixed sign. The imaginary part of \(s'\) is constant and its real part traverses the whole real line. This time apply the triangle statement of (NP11) to the **equatorial** mirror. The proof is the same: reflection acts on the two distinct alternate lines by exchanging them, which agrees with complex conjugation. Since \(\cos^2 s'\) is real while the real part varies, its imaginary part must be zero. Somewhere on the equator \(\cos s'=\pm1\). The pole-value contradiction now follows again. This excludes \(N=3\).

## 9. Recovering the true meridian parameter and excluding moving poles

We have proved \(N=1\). The radial ambiguity argument of Section 8 now yields
\[
              z\in E\quad\text{in the bigon},\qquad
                    z^2\in E\quad\text{in the triangle}.           \tag{NP12}
\]
In the triangle the involution \(z\mapsto-z\) fixes \(E\) and fixes \(x\). Its fixed field inside \(K=E(z)\) is precisely \(E\), so \(x\in E\) as well. In the bigon the last assertion is immediate from (NP1). This is stronger than the field identification adjoining the meridian distance. In particular **the invariant field itself contains the angular parameter**.

For clarity one can now exclude every finite moving angular pole directly. The derivative-Hankel identities for invariant functions continue as rational identities of the complex polar initial coordinates and momenta. A germ at regular initial data therefore has an entire exponential polynomial extension. Any quotient of two invariant expressions restricts meromorphically along a complex geodesic whenever its initial denominator is not identically zero. This applies to \(x\) by (NP12).

At a proposed moving finite angular pole write \(u=\psi-a(s)\), \(D=u^{-m}h(s,u)\), \(h\ne0\) at a generic point and \(m>0\). The pole may be taken away from both angular mirrors and both poles of the real sphere, and off zeros of unrelated coefficients. Along the complex Hamilton equations use
\[
         u=\tau^2,\quad T=\tau^m U,\quad P=p_s,\qquad
         H=\tfrac12(P^2+D T^2)=E_0 /2.
\]
Choose \(P(0)\) and \(E_0\) with \(E_0-P(0)^2\ne0\), and set \(U=\sqrt{(E_0-P^2)/h}\) on a local analytic branch. Using \(\tau\) as parameter gives
\[
       \frac{dt}{d\tau}=\frac{2\tau^{m+1}}{h U-\tau^m a'P},
       \qquad \frac{ds}{d\tau}=P\frac{dt}{d\tau},\qquad
       \frac{dP}{d\tau}=-\tfrac12 D_s\,\tau^{2m}U^2\frac{dt}{d\tau}.
\]
Here \(D_s\) is at fixed \(\psi\) and has at worst order \(-2m-2\) in \(\tau\). These are holomorphic equations at zero because \(m\ge1\). They solve the full Hamiltonian system at nonzero small \(\tau\) by energy conservation. Thus \(t-t(0)\) has order \(m+2\), \(s-s(0)\) has order at least \(m+2\), and
\[
              x(\tau)-x(0)=\cos^2\psi(\tau)-\cos^2\psi(0)
                               \quad\text{has order }2 .
\]
The denominator in its invariant fraction is not identically zero along the arc. At a generic point it is a finite power of \(u\) times a nonvanishing unit. Meromorphicity in \(t\) would require divisibility of two by \(m+2\), impossible. The angular poles at fixed angle and at zero or infinity in the angular exponential are excluded by [GP and GP2](../dcet21/geo_final_polar.md). Consequently \(D\) is independent of \(\psi\).

The reflected metric is rotational in either case. Apply [ASR, case 3](../dcet21/audit_spherical.md) to this infinite isometry group to obtain the standard metric. A round reflected sphere has periodic flow, contrary to the standing hypothesis. This proves NP. The periodic triangle conclusion follows from [GW §8](../dcet21/geo_weight.md) and BR.
