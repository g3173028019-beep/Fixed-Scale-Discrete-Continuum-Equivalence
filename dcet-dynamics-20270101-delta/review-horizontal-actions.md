# The partial-rank boundary and a complete-band test example

The quotient and entropy arguments of [PAH](partial-actions.md) pass the checks in §1. Under the full phase hypothesis the drift test is automatic on compact homogeneous spaces with torus fibers by §6. For a complete band on any compact homogeneous source it is also automatic whenever the gradient rank exceeds the original measured rank by at most two, in particular at all horizontal ranks through four, by §7. The main qualification is that even a complete first band, finite spectral closure of **all** differential words, and the horizontal finite-frequency law do not imply the drift test. Section 2 gives an example with gradient rank five and a six-dimensional compact image of the reached eigenfunctions. The reached Hilbert space there is the whole space. Consequently the example fails the stronger [PH test on reached phase points](horizontal.md), as verified explicitly in §3. It does not give a counterexample admitting the concentrated mixed-time comparison.

## 1. Review of the quotient and entropy proof

1. The use of a fixed finite tuple \(J=(1,F,u,A)\) is justified on \(D>0\). Differentiating the simple algebraic branches gives each derivative in the localized algebra, and gradient products introduce only entries of the same \(A\). A continuous representative measurable in the completed sigma field has equal values on all plaques over a common regular graph by Fubini and continuity, including disjoint components. This is stronger than local constancy along connected fibers.
2. In the drift criterion, if \(Lu_i\) is basic, the displayed coordinate formula preserves **global** smooth basic functions. On each regular graph the ordinary derivatives of their common local representatives agree. A countable graph cover suffices for measurable factorization across the full-measure regular locus. Spectral interpolation applies only to the finite words originating at the unit. No arbitrary smooth basic function has to have finite spectrum.
3. In the action calculation, preservation of the tautological form at fixed angular translation follows by first using the invariance of its angular part along regular returns. Its contraction with \(d\lambda\) vanishes by division along arbitrarily late returns. The terms multiplied by time then vanish identically at the regular return angles, and density yields invariance of the remaining terms. The radial extension uses positive homogeneity, so the local argument does not presume a smooth quotient across a singular trajectory. The coefficient closure supplies the hypotheses also of [AN](action-normal.md), after contracting the angular coordinates on their actual Euclidean subspace.
4. The displacement estimate in \(W=\operatorname{ran}S\) requires only Lipschitz dependence on the momentum variables. At a regular return the new image plane contains the old one on the stated generic subset. This avoids identifying all branches of the action across a singular chart. The normalized estimate in the remaining directions uses the entire numerator \(D_w\mathcal L^2\), a trigonometric polynomial on a fixed finite list. The radial selector on the compact ball may jump. Its lengths are used only on the finitely many smooth pieces; those suffice for the integral estimate. The normalization by the denominator coefficient norm is legitimate even if all of its original coefficients tend to zero together.
5. The crossing argument compares every pair of regular angles by a common time shift, then takes that shift to zero. It needs no modulus uniform over the tori until (PAH5)–(PAH9) have been proved. For the limiting tori, uniform convergence of the angular maps and convergence of the velocity vectors suffice on every fixed time interval. Only the restriction of the limiting map to the line closure enters the period subgroup. The lower frequency-box argument works for variable-length covers by projecting to the \(r\) selected frequencies before adding costs. The short-interval signal lower bound in the accuracy estimate uses a compact patch on which finitely many sampled derivatives detect all transverse state directions, as supplied by the position and velocity coordinates.
6. For the submetry formula, the shortest segment to a regular target starts horizontally when reversed. At a regular source the arriving velocity is horizontal by (PH17). A starting direction with the same coefficients over another lift gives the same \(J\)-signal by continuation, which puts its end over the prescribed regular target. Thus the distance-to-fiber function is indeed basic. For a singular target, compactness and regular approximation give minimizing lifts without selecting a continuous inverse. This also proves equality of the two compact quotients. The lower metric dimension follows from the Lipschitz map \(u\) onto a set with nonempty interior. The radial parametrization gives the upper covering bounds.
7. In the basic Weyl argument, \(D>0\) on the quotient is an ordinary regular graph locus. Compact preimages permit uniform coarea and Gaussian kernel calculations on compact subsets of this locus. Near the complement the Harnack comparison uses any closest lift from the submetry and a positive heat solution averaged over a **regular** target fiber. Each small quotient piece then costs at most a fixed constant in the trace integral. The cubes in the radial ball meeting the shrinking sublevels give a vanishing normalized contribution because the radial discriminant is analytic, nonzero somewhere and the ball is compact. This does not prove a Weyl law on a larger reached space if (PAH4) fails.


## 2. A complete first band whose drift enlarges the rank

Let \(G=SO(4)\), write \(r_i(g)=g e_i\) for its columns, and let \(X_{ij}\) be the left invariant field with flow \(g\mapsto g\exp(tE_{ij})\), where \(E_{ij}e_i=e_j\), \(E_{ij}e_j=-e_i\), with zero action on the other two axes. Form the right quotient by
\[
                     h=\operatorname{diag}(1,-1,-1,1).
\]
Use the left invariant cometric on \(G\) with positive Laplacian
\[
 \begin{split}
    C&=-\sum_{i<j}X_{ij}^2,\\
    L&=C-\kappa X_{34}^2-\tau X_{12}^2
                 -\delta(X_{12}X_{13}+X_{13}X_{12}),\\
    &\hspace{20mm}\kappa=1/8,\quad \tau=1/4,\quad \delta=1/32 .
 \end{split}                                                       \tag{RH1}
\]
The cometric dominates \(1-\delta\) times the standard cometric by the mixed-term inequality. The fields are divergence free for the invariant volume, which explains the operator formula. Right multiplication by \(h\) changes the signs of \(X_{12}\) and \(X_{13}\) together and preserves the form. Thus the quotient \(M=G/\langle h\rangle\) is a closed smooth connected Riemannian six-manifold.

**First band.** The complete first positive eigenspace on \(M\) consists of the four components of \(r_4\), at energy \(3+\kappa\). Here are the spectral details. In the unit quaternion cover of \(SO(4)\) the action of \((a,b)\) is \(z\mapsto az\bar b\), with kernel \(\{(1,1),(-1,-1)\}\). The infinitesimal fields for imaginary quaternions \(u,v\) act by \(L_u-R_v\), with \(L,R\) denoting left and right quaternion multiplication here. In the trace norm \(-\tfrac12\mathrm{tr}(A^2)\) the squared norm is \(2(|u|^2+|v|^2)\), by direct multiplication on the quaternion basis. Therefore the standard bi-invariant Laplacian \(C\) on the cover is half the sum of the two unit three-sphere Laplacians. Its eigenvalues on \(G\) are
\[
                  [a(a+2)+b(b+2)]/2,
                          \quad a,b\ge0,\quad a+b\text{ even}.
\]
The first is \(3\) on bidegree \((1,1)\), spanned by the sixteen matrix entries. Indeed these entries are bilinear upstairs and independent by orthogonality of the coordinate functions under left and right Haar rotations. The next energy is at least \(4\). Invariance under \(h\) retains just columns one and four at this first level. They have respective \(L\)-eigenvalues \(3+\tau\) and \(3+\kappa\) by the field action. All higher levels cost at least \(4(1-\delta)>3+\tau\), since the bi-invariant \(C\) commutes with every left invariant field. This proves the assertion. In fact every differential word in these marks and \(L\) applied to \(1\) has finite spectrum. Polynomials of each bounded degree in the entries are a finite-dimensional \(L\)-invariant space.

**The gradient algebra.** Put \(Q=r_3r_3^\mathsf T\). Its entries belong to \(\mathcal A\) since
\[
  \Gamma((r_4)_i,(r_4)_j)=\delta_{ij}-(r_4)_i(r_4)_j+\kappa Q_{ij}.
\]
On all functions independent of the first two columns the mixed term of (RH1) contributes zero to their gradient pairings. These pairings remain independent of the first two columns since the remaining terms \(C\) and \(X_{34}^2\) commute with right rotation of those columns. They also preserve the \(h\)-symmetry. Thus \(\mathcal A\) separates precisely the quotient by the compact subgroup generated by \(h\) and \(\exp(t E_{12})\) on the right. This quotient is the space of a unit vector \(r_4\) and an unoriented line \([r_3]\subset r_4^\perp\), of dimension \(3+2=5\). Its map by \(r_4,Q\) is an immersion as seen by choosing the sign of \(r_3\) locally. Hence \(e=5\) at **every** point. All functions in \(\mathcal A\) are polynomials in the matrix entries.

**Horizontal signals.** In left momentum variables \(p_{ij}\) the horizontal constraint is \(p_{12}=0\). Indeed its annihilated direction is the tangent to the fiber of this submersion, and the gradient subspace is its orthogonal complement. The kinetic Hamiltonian is
\[
        H=H_0+\tau p_{12}^2/2+\delta p_{12}p_{13},\qquad
        H_0=|p|^2/2+\kappa p_{34}^2/2 .
\]
The constraint is invariant since \(p_{12}\) commutes with \(H_0\) and its bracket with the rest is divisible by \(p_{12}\). On that constraint the extra vector field is \(\delta p_{13}X_{p_{12}}\), tangent to the rotation action in the first two columns on phase space. Since the \(H_0\)-flow commutes with this action, a trajectory projects modulo that rotation to the \(H_0\)-trajectory. The latter has position
\[
                 g\,\exp(tP)\exp(t\kappa p_{34}E_{34}),
                          \qquad P=\sum_{i<j}p_{ij}E_{ij}.
\]
This follows by the commuting Casimir and single rotation flows. Every gradient expression thus has uniformly finite trigonometric restrictions on all horizontal geodesics by diagonalization of real skew matrices and finite polynomial degree. Section 3 shows how the law fails at some nonhorizontal initial states.

**Detection of the missing circle.** On a rotation-basic function \(b\), \([X_{12},X_{13}]=X_{23}\) gives
\[
                   Lb=(C-\kappa X_{34}^2)b-\delta X_{23}b .
\]
In particular
\[
                  -X_{23}Q=r_2r_3^\mathsf T+r_3r_2^\mathsf T .
                                                                    \tag{RH2}
\]
The entries of the left side are reached finite sums, since \(LQ\) is reached and \((C-\kappa X_{34}^2)Q\) is a rotation-basic polynomial in \(r_4,Q\). For example \(C Q=8Q-2I\) and \(X_{34}^2 Q=2(r_4r_4^\mathsf T-Q)\). Given the right side of (RH2), multiply by either unit choice of \(r_3\) to recover \(r_2\) with the matching sign. Orientation then gives \(r_1\). The only ambiguity is exactly \(h\). Smooth local sign choices show the compact image of the reached eigenfunctions is an embedded copy of \(M\), of dimension six. Its inverse only needs the displayed finite tuple. Already the drift of the quadratic test \(Q\) is nonbasic. This failure uses neither a singular fiber nor an incomplete first eigenspace.


## 3. Why this candidate cannot have the full mixed-time comparison

The difference between position separation and full Hilbert-space reach is important here. In (RH1) we can prove full reach independently. Work over a small coordinate box in the regular five-dimensional quotient, choosing a sign for \(r_3\) and an oriented orthonormal frame of \(\{r_3,r_4\}^\perp\). Let \(\theta\) be the rotation parameter of the first two columns in this frame, so \(X_{12}=\partial_\theta\) on the local lift. Use compact supports interior to this box. The reached subspace contains all square integrable basic functions by polynomial approximation in \(r_4,Q\), reduces the heat operator, and is a module over bounded basic functions. For the last assertion, multiplication by a gradient expression preserves reached finite sums by the double commutator identity followed by spectral closure, and uniform approximation plus bounded almost-everywhere approximation gives the claim. In particular smooth basic multipliers suffice below. If a smooth function belongs to the reached space then so does its \(L\)-image by spectral reduction.

Suppose all smooth local modes of order at most \(n\) in absolute value are reached, with arbitrary smooth compactly supported basic coefficients. A local trivialization on the sign cover suffices; the right action of \(h\) simply reverses the choice of orientation of the angular coordinate. For a real smooth basic \(b\) and an order-\(n\) mode \(g\), take the commutator \([L,M_b]g\). The part from \(C-\kappa X_{34}^2-\tau X_{12}^2\) preserves the mode, by right rotation invariance. The mixed part is
\[
              -\delta\,[(X_{23}b)g+2(X_{13}b)X_{12}g] .
\]
Here \(X_{12}(X_{13}b)=X_{23}b\), and the two functions \(X_{13}b,X_{23}b\) are first harmonics in \(\theta\), by the elementary rotation of \(r_1,r_2\). For \(n>0\) the order \(n+1\) coefficient of this expression is \(-i\delta(2n+1)\) times the order-one coefficient of \(X_{13}b\) times the basic coefficient of \(g\). The lower mode is already reached, so subtracting it isolates the next mode. The first-harmonic coefficient can be chosen nonvanishing on any sufficiently small box by prescribing the differential of \(b\) along a direction rotating \(r_3\) toward the chosen first column. Thus any compactly supported coefficient can be obtained there. At \(n=0\), use two \(b\)'s with independent cosine and sine coefficients for \(X_{23}b\), possible by the same two-dimensional local freedom. Complex conjugation gives the negative modes. A partition of unity gives the claim for arbitrary supported data at each stage. Fourier density and a finite chart cover prove
\[
                          \mathcal H=L^2(M).
\]

An explicit nontrigonometric geodesic now rules out (RH1) under the full comparison assumptions. Use the invariant subgroup \(SO(3)\) on the first three coordinates. The left momentum equations stay there since the quadratic form preserves the subalgebra and it is closed under the bracket. Identify \((p_{23},-p_{13},p_{12})=p\in\mathbb R^3\) with its cross-product matrix. The angular velocity is \(Dp\), where
\[
                   Dp=p-\delta p_3 e_2+
                             (\tau p_3-\delta p_2)e_3.
\]
In left coordinates \(\dot p=p\times Dp\) and \(gp\) is spatially constant. Take \(|p|=1,\ \tau p_3=2\delta p_2,\ p_3\ne0\). On this invariant circle \(Dp-p=-\delta p_3 e_2+\delta p_2 e_3\), so
\[
             \dot p_1=\delta(1-p_1^2),\qquad
             \dot p_2=-\delta p_1 p_2,\qquad
             \dot p_3=-\delta p_1 p_3 .
\]
In particular \(p_3^2\) is nonzero initially and tends to zero as \(t\to+\infty\). If \(v=gp\) is the conserved spatial vector, \(v^\mathsf T Q(g(t))v=p_3(t)^2\). This is a gradient expression and cannot be a finite real-frequency sum, since a finite trigonometric sum tending to zero has zero mean square and all coefficients zero.

Since the reached space is full, every phase point is reached by ordinary localized semiclassical packets. [PH](horizontal.md) would therefore impose its trigonometric condition on this geodesic as well. This contradiction is why a construction with finite spectral **support** and the right horizontal equations alone is not enough to answer the full comparison problem affirmatively.


## 4. One hidden dimension on a compact Lie group

In this class the failure mechanism above can always be detected.

**Theorem RH.** Suppose \(M=G/\Xi\) for a compact connected Lie group \(G\) with a left invariant Riemannian metric and a finite group \(\Xi\subset G\) of right translations preserving the metric. Use a complete finite Laplace band, or more generally a left-translation-stable finite spectral family. Suppose the gradient rank is \(e=\dim G-1\). If the full reached-phase conclusion of [PH](horizontal.md) holds, then (PAH4) holds. In particular under the concentrated mixed-time comparison no example of this type has a larger reached dimension. This proof uses the homogeneous action to isolate vertical Fourier modes, without assuming the right action of the hidden circle is isometric.

### 4.1. A single possible drift vector

Pull functions back to \(G\), and let \(K\) be the closed subgroup preserving by **right translation** all functions of \(\mathcal A\). Indeed the common value relation is left invariant, and the class of the identity is precisely this subgroup. The functions are right \(K\)-invariant and their closures in the continuous and square-integrable categories give all such functions by Stone–Weierstrass and density. They have constant differential rank by transitivity. The constant rank theorem applied to a local independent tuple shows that all the other functions are locally constant on its connected plaques. Hence \(K\) has dimension one. The finite quotient \(\Xi\) lies in \(K\).

Use an adjoint-invariant real inner product on the Lie algebra, choose a unit vector \(A\) generating \(\operatorname{Lie}K\), and write the cometric as
\[
          Q=\begin{pmatrix}q&W^\mathsf T\\ W&B\end{pmatrix}
         \qquad\text{on }\mathbb R A\oplus A^\perp .
\]
The horizontal compression \(B\) commutes with the action of every \(k\in K\), because the gradient pairings of basic functions agree across the fibers and their differentials span the base cotangent space. Write \(X_V\) for the left invariant field with body vector \(V\), and \(L_0\) for the nonnegative Laplacian given by the block diagonal part. In particular \(L_0\) commutes with right \(K\). On a basic function \(b\),
\[
       L=L_0-X_A X_W-X_W X_A,\qquad
       Lb=L_0 b-X_{[A,W]} b.                                    \tag{RH3}
\]
Thus \([A,W]=0\) implies the drift condition. In the opposite case put \(Z=[A,W]\ne0\).

### 4.2. Reach in every phase direction

The reached space is left \(G\)-stable by the hypothesis on the marks and the metric. It is a module over basic functions and contains all such functions, as in §3. Work on a box of \(G/K\) with smooth section \(s(y)\), writing an element of the fiber as \(s(y)k\). Use representatives \(k_j\) of the finitely many components of \(K\), so that \(k=\exp(\theta A)k_j\) on each component. Write \(P>0\) for the primitive period of \(A\) in \(G\). Right \(\Xi\)-invariance is retained throughout.

For a reached smooth function supported over a compact subset of the box, one can project onto any single mode of the common angle \(\theta\) while staying in the reached space. At \(s(y)k\), shifting \(\theta\) by \(\alpha\) is left multiplication by \(s(y)\exp(\alpha A)s(y)^{-1}\), acting within that fiber. Continuous left-translation parameters depending on \(y\) are allowed on the box. Indeed approximate them uniformly on compact subboxes by piecewise constant choices, multiplying by bounded basic cutoffs in \(y\). Left invariance and closure prove the assertion. Integrate against each circle character. The results are smooth with the indicated compact supports. This projection uses the left action on the \(k\) variable, not an assumed symmetry of the ambient metric on the right.

Choose a positive frequency \(\nu\in (2\pi/P)\mathbb Z\) present in the rotation \(\operatorname{Ad}_{\exp(\theta A)}W\). One exists because \(Z\ne0\). For a smooth basic \(b\), the function \(X_W b\) on the box equals
\[
              \langle\zeta_b(y),\operatorname{Ad}_{\exp(\theta A)k_j}W\rangle ,
\]
where \(\zeta_b(y)\in A^\perp\) represents its differential at the section. The field \(X_A\) acts on component \(j\) by \(\epsilon_j\partial_\theta\), where \(\operatorname{Ad}_{k_j}A=\epsilon_j A,\ \epsilon_j=\pm1\). Consequently \(X_{[A,W]}b=X_A(X_W b)\). By taking finite basic linear combinations of commutators \([L,M_b]\), with coefficients multiplied on the left, the covector \(\zeta_b(y)\) in their mixed terms can be replaced by any **constant** \(\zeta\in A^\perp\) on the subbox. This is just expressing the corresponding base one-form in a local differential basis. All functions may be cut off farther out. The resulting sum of \([L_0,M_b]\) terms preserves every \(\theta\)-mode. To check this last assertion, the operation on the local fiber is right rotation by \(\epsilon_j\alpha\) on component \(j\) of the local product chart. Its sign is locally constant there, and \(L_0\) is differential and commutes with each fixed such rotation.

Write \(c_j\) for the frequency-\(\nu\) coefficient of \(\langle\zeta,\operatorname{Ad}_{\exp(\theta A)k_j}W\rangle\), choosing \(\zeta\) so at least one \(c_j\ne0\). On an input of frequency \(n\nu\), projection to \((n+1)\nu\) after the commutator multiplies its coefficient on component \(j\) by
\[
                         -i(2n+1)\nu\,\epsilon_j c_j .
\]
This follows from the two terms \(-X_{[A,W]}b-2(X_Wb)X_A\). It proves inductively that for every \(n\ge1\) the reached space contains, up to scalar, the vectors
\[
              \chi(y)(\epsilon_j c_j)^n e^{in\nu\theta}           \tag{RH4}
\]
on all the components together, with arbitrary smooth supported basic coefficient \(\chi\). Right \(\Xi\)-invariance follows as well from the construction by reached operations. It is unnecessary to separate the components by multiplication.

Normalize (RH4), taking \(\chi\) a bump of width \(n^{-1/2}\) about any fixed base point in the subbox, times an arbitrary horizontal plane wave at semiclassical scale \(h=\lambda/(n\nu)\), \(\lambda>0\). Each component of maximal \(|c_j|\) carries a positive limiting fraction of the norm by local Haar disintegration. On this component every angle has phase support with angular momentum \(\lambda\) in the local coordinate \(\theta\), and horizontal covector in the chosen chart given by the plane wave. For clarity, localizing within any fixed angular arc leaves positive mass and \(hD\) minus the prescribed coordinate covector has norm tending to zero on the normalized localized vectors by the bump derivative estimate \(O(h\sqrt n)\). This is the elementary phase-packet criterion for the semiclassical measure there. Working on a sufficiently small lifted arc descends through the finite local isometry \(G\to M\). Any possible sign from \(\epsilon_j\) is reversed by complex conjugation. Thus we get every nonzero value on the body direction \(A\) and every remaining cotangent component at a point, then at all points by left invariance. Covectors annihilating \(A\) already arise from basic packets. This proves full phase reach.


### 4.3. The unstable variation is visible

Choose an eigenspace of \(B\) with eigenvalue \(\beta\) and projection \(W_\beta\) of \(W\) such that
\[
                        p_0=[A,W_\beta]\ne0 .
\]
This is possible since \(B\) commutes with \(\operatorname{ad}_A\). The vector \(p_0\) is orthogonal to \(W\) by skewness and the orthogonal eigenspace splitting. Therefore \(Qp_0=\beta p_0\). In left momentum coordinates the geodesic equations are \(\dot g=g Qp,\ \dot p=[p,Qp]\) with conserved spatial momentum \(\operatorname{Ad}_g p\). The unperturbed trajectory with \(p=p_0\) is thus a one-parameter group orbit. Write \(p=uA+v\), \(v\perp A\). The vertical momentum equation is exactly
\[
                  \dot u=u\langle v,[W,A]\rangle .
\]
Indeed the term with \(Bv\) is zero by skewness and commutation with \(\operatorname{ad}_A\); all remaining terms follow by invariance of the inner product. The variation starting at \(p_0+\epsilon A\) with fixed initial group element has
\[
                 \partial_\epsilon u(t)|_0
                       =\exp(-t\,|p_0|^2).
\]
It grows exponentially in negative time.

Let \(\xi=g^{-1}\partial_\epsilon g|_0\). Differentiating the conserved spatial momentum gives
\[
                   \partial_\epsilon p|_0+[\xi,p_0]
                                   =\operatorname{Ad}_{g(t)^{-1}g(0)}A .
\]
In particular the exponentially large component against \(A\) forces the \(A^\perp\) component of \(\xi\) to grow exponentially in negative time, since \(\langle[\xi,p_0],A\rangle=\langle\xi,[p_0,A]\rangle\) and the right side stays bounded. This is visible in a finite tuple of gradient expressions. Indeed compactness and constant rank permit finitely many such expressions whose joint differential is uniformly bounded below on the \(A^\perp\) directions in left frames.

On the other hand, full phase reach and PH give uniformly finite trigonometric term counts for each of those expressions along the whole variation. A first variation is therefore polynomially bounded for all time. For a direct proof, the difference quotients have at most twice the fixed number of frequencies, hence uniformly bounded translate rank. Their limit inherits the rank bound by evaluation minors. On its finite-dimensional translation span, time differentiation acts by a constant matrix. Equivalently the limiting smooth signal is an exponential polynomial. The roots can be chosen purely imaginary: for each difference quotient the annihilator has imaginary roots and bounded degree. Normalize its coefficient vector to unit length, take a convergent subsequence and use convergence of all time derivatives on compact intervals. A nonzero limiting polynomial can only have imaginary finite roots by continuity of zeros on bounded discs; roots escaping to infinity cause no issue. Thus the first variation has at most polynomial growth in either time direction. This contradiction proves \(Z=0\). By (RH3), (PAH4) holds, completing RH.

The proof also shows why checking only the horizontal part misses the obstruction. Its kinetic symbol is the compressed cometric \(B\); the mixed term in \(Q\) reveals itself through the vertical phase ladder and the variation normal to the horizontal momentum constraint, even when the exact horizontal geodesic signals have bounded trigonometric degree counts.

## 5. Scope

The example separates the analytic and finite-spectral hypotheses from the full phase restriction of a genuine comparison. Theorem RH proves the drift condition in the homogeneous, one-hidden-direction case under that stronger hypothesis. Neither argument establishes (PAH4) on arbitrary manifolds at rank \(e\ge2\) when the measured tuple itself has smaller rank. Section 6 gives the higher-dimensional version when the connected vertical group modulo connected isotropy is a torus. The remaining nonabelian case need not have the weight decomposition used there.


## 6. Extension to compact homogeneous spaces with torus fibers

The scalar obstruction has a useful vector form. The unstable direction and the accessible vertical Fourier frequency can be chosen to be the **same** torus weight. Full phase reach in every direction is unnecessary.

**Theorem RHT.** Let \(M=G/\Xi\) be compact homogeneous under a connected compact Lie group, with any \(G\)-invariant metric, and use a left-translation-stable measured family, in particular a complete finite spectral band. Assume the reached-phase trigonometric conclusion PH. Write \(G/K\) for the gradient quotient as in §4.1, now allowing positive-dimensional \(\Xi\). Suppose
\[
                       [\mathfrak k,\mathfrak k]\subseteq\mathfrak h,
                 \qquad \mathfrak h=\operatorname{Lie}\Xi,\quad
                        \mathfrak k=\operatorname{Lie}K.            \tag{RH5}
\]
Then the drift test holds, and the compact reached eigenfunction quotient has dimension \(e=\dim G/K\). This includes **every compact homogeneous space with one hidden dimension**, since a codimension-one subalgebra of a compact Lie algebra contains the derived algebra. Indeed in an invariant inner product the one-dimensional orthogonal complement is preserved by the subalgebra, hence centralized by it. More generally (RH5) permits arbitrary vertical torus dimension and disconnected isotropy groups.

Choose an adjoint-invariant inner product and write the orthogonal splitting
\[
                   \mathfrak g=\mathfrak h\oplus\mathfrak a
                              \oplus\mathfrak p,\quad
   \mathfrak a=\mathfrak k\ominus\mathfrak h,\quad
   \mathfrak p=\mathfrak k^\perp .
\]
Under (RH5) the algebra \(\mathfrak a\) is central in \(\mathfrak k\), by invariance of the inner product. The connected fiber \(K^0/\Xi^0\) is a compact torus with Lie algebra \(\mathfrak a\). The identity component \(\Xi^0\) is normal in \(K^0\), but no normality in the whole of \(K\) is required.

Lift the cometric of \(M\) to a left invariant metric on \(G\) by the identity in the \(\mathfrak h\) block, zero mixed entries with that block, and
\[
                    \begin{pmatrix}D&W^\top\\ W&B\end{pmatrix}
                         \quad\text{on }\mathfrak a\oplus\mathfrak p .
\]
It is \(\operatorname{Ad}_\Xi\)-invariant. On right \(\Xi\)-invariant functions the lifted Laplacian agrees with the given one, since gradient pairings and normalized Dirichlet forms agree by invariant integration. Geodesics with zero \(\mathfrak h\)-momentum project to the quotient geodesics by Riemannian submersion. Again \(B\) commutes with \(\operatorname{Ad}_K\), and \(W\mathfrak a\) is centralized by \(\mathfrak h\) since \(W\) intertwines the \(\Xi^0\)-action with its trivial action on \(\mathfrak a\).

For an orthonormal basis \(A_j\) of \(\mathfrak a\), the drift correction on basic functions is \(-X_Z\), where
\[
                          Z=\sum_j[A_j,WA_j].
\]
Use the torus weight decomposition of the \(\mathfrak h\)-fixed part of \(\mathfrak p\). On each real nonzero weight space \(\mathfrak p_\alpha\) use a choice of sign \(\alpha\) and complex structure \(J_\alpha\) with \([A,v]=\alpha(A)J_\alpha v\). These are actual characters of \(K^0/\Xi^0\), since the whole connected isotropy acts trivially there. Writing \(W_\alpha\) for the corresponding orthogonal projection of \(W\), we have
\[
                         Z_\alpha=J_\alpha W_\alpha\alpha^\sharp .
\]
Thus if \(Z\ne0\) some \(\alpha\) has \(W_\alpha\alpha^\sharp\ne0\).

### 6.1. Isolating that weight in the reached space

Work on \(G\) with right \(\Xi\)-invariant functions. In a box \(s(y)K\) over the base use coordinates \(k=k_0 k_j\) for representatives \(k_j\) of the finitely many components of \(K\). Left translation of this fiber by \(K^0\), via the base-dependent conjugation in §4.2, preserves the local reached module. Hence one may project on any character of \(K^0\), including \(n\alpha\) trivial on \(\Xi^0\). Regard the character as a function of \(k_0\). The projection always preserves the actual right-\(\Xi\) symmetry. On any component where that character is incompatible with right \(\Xi\)-invariance, the resulting coefficient is zero.

There is a small modification in using the block diagonal commutator. Its horizontal vector part on basic tests is \(-2X_{B\zeta_b}\) in body notation, and its scalar part basic. The horizontal derivative commutes with all right \(K\)-translations because the horizontal metric given by \(B\) is \(K\)-invariant. It also preserves the **left** \(K^0\)-character on the local fiber. In section coordinates a right-equivariant horizontal transport has the form \(k\mapsto h(y,y')k\) for some \(h(y,y')\in K^0\) on short paths. Characters are multiplicative and are unchanged as labels by this pullback. This proves the mode assertion without assuming the whole lifted block diagonal operator is right \(K\)-invariant.

For the mixed term the formula is
\[
                -\sum_l\left[(X_{[A_l,WA_l]}b)g
                            +2(X_{WA_l}b)X_{A_l}g\right].
\]
As in §4.2 use linear combinations to prescribe any fixed base covector \(\zeta\) in the section frame. On component \(j\), \(X_{A_l}\) acts on a character \(n\alpha\) by \(i n\alpha(\operatorname{Ad}_{k_j}A_l)\), extending \(\alpha\) to vanish on \(\mathfrak h\). Write
\[
                a_j=\operatorname{Ad}_{k_j}^{-1}\alpha^\sharp,
                   \qquad u_j=\operatorname{pr}_{\mathfrak a}a_j .
\]
Summing the coefficients therefore gives the following multiplier from \(n\alpha\) to \((n+1)\alpha\):
\[
 -i(2n+1)c_j,\quad
 c_j=\text{the coefficient at }\alpha\text{ of }
             k_0\mapsto\langle\zeta,\operatorname{Ad}_{k_0k_j}Wu_j\rangle.
                                                                    \tag{RH6}
\]
Here the first term uses \(X_{[A_l,WA_l]}b=X_{A_l}(X_{WA_l}b)\). Choose \(\zeta\) so that \(c_j\ne0\) on the identity component by the nonzero weight projection above. Induction from basic functions yields the analogues of (RH4) with coefficients \(c_j^n\) and character \(n\alpha\).

On any component with \(c_j\ne0\), \(a_j\) annihilates \(\mathfrak h\). Indeed the function defining \(c_j\) is invariant under \(k_0\mapsto k_0 k_j h k_j^{-1}\) for \(h\in\Xi^0\), since \(W u_j\) is \(\mathfrak h\)-fixed. Thus the character \(\alpha\) is trivial on that connected conjugate. On such a component \(a_j=u_j\) and the conjugate character \(\alpha'=\alpha\circ\operatorname{Ad}_{k_j}\) is again trivial on \(\Xi^0\). Formula (RH6) implies \(W_{\alpha'}(\alpha')^\sharp\ne0\), by translating the coefficient computation back to the identity component. Choose one of maximal \(|c_j|\), and use the packet proof of §4.2 there. In this version the vertical variable is a torus on each component after right \(\Xi^0\)-reduction, followed by a finite right action. The phases at nonzero multiples of \(\alpha'\) descend locally to \(M\). All base covectors can again be added by basic oscillatory factors. Left translations then give, at the identity coset, all reached covectors
\[
                        p+t(\alpha')^\sharp,
                  \qquad p\in\mathfrak p,\quad t\in\mathbb R .
\]
We relabel this active character as \(\alpha\).


### 6.2. An unstable line inside the vector equation

Project \(W_\alpha\alpha^\sharp\) to a \(B\)-eigenspace of eigenvalue \(\beta\) where its component \(V\) is nonzero. The compression commutes with \(K\), so both the weight projection and the complex structure on that weight space commute with it. Take \(p_0=J_\alpha V\). Then \(B p_0=\beta p_0\) and
\[
                  \alpha(W^\top p_0)
                     =\langle W\alpha^\sharp,J_\alpha V\rangle=0.
\]
Consequently \([p_0,Qp_0]=0\). The extra \(\mathfrak a\)-component of \(Qp_0\) centralizes \(p_0\), even though it need not be zero.

For left momentum \(p=v+u\) with \(v\in\mathfrak p,\ u\in\mathfrak a\) and zero \(\mathfrak h\)-momentum the Euler equation gives
\[
                   \langle\dot u,A\rangle
                           =\langle[A,v],Wu\rangle
                      \qquad(A\in\mathfrak a).
\]
Here \(B\) commutes with \(\operatorname{ad}_A\) and \(\mathfrak a\) is abelian. Linearize at \(p_0\) in the reached initial direction \(\alpha^\sharp\). For the vertical variation \(U(t)\) this gives
\[
                       \dot U=-\alpha^\sharp\langle V,W U\rangle,
                       \qquad U(0)=\alpha^\sharp .
\]
Its solution is \(e^{-t|V|^2}\alpha^\sharp\). The conserved spatial momentum argument of §4.3 paired with \(A=\alpha^\sharp\) forces an exponentially large horizontal displacement variation in negative time, since \([p_0,A]\) is horizontal. This is impossible by PH along the reached variation and the finite translate-rank argument there. Thus the mixed drift vanishes even for this larger class. This proves RHT.



## 7. The nonabelian case in horizontal ranks through four

There is a stronger consequence. Write \(e_0\) for the differential rank of the original measured tuple before adjoining gradient pairings. Assume here that its span is invariant under \(L\) as well as left translations, as it is for a complete band. The ranks are constant by homogeneity.

**Theorem RHL.** Under the full PH hypothesis on a compact connected homogeneous space, if \(e-e_0\le2\), then (PAH4) holds. In particular it holds for **every complete band with \(e\le4\)**, irrespective of the dimension or noncommutativity of the hidden fiber. Any failure in this class must have \(e\ge5,\ e_0\ge2,\ e-e_0\ge3\).

To prove this, take \(K\) as before but allow arbitrary \(\mathfrak k\). Extend \(W:\mathfrak k\to\mathfrak p\) by zero on \(\mathfrak h\). Work with the \(\mathfrak k\oplus\mathfrak p\) splitting of the lifted cometric and all of a \(\mathfrak k\)-orthonormal basis in the mixed term. Again on basic functions the extra term is \(-X_Z\), where
\[
        Z=\sum_{A_j\in\text{basis of }\mathfrak k}[A_j,W A_j].
\]
It suffices to prove \(Z=0\). The representation of \(K^0\) on \(\mathfrak p\) need not be abelian. Put
\[
          \mathfrak p_{\rm ab}
              =\{v\in\mathfrak p:[[\mathfrak k,\mathfrak k],v]=0\}.
\]
The connected group acts on this space through a torus. The orthogonal projection of \(Z\) to this space is zero, as we prove next.

Take an orthonormal basis of \(\mathfrak k\) split between its center and its derived algebra. Brackets with the derived algebra are orthogonal to \(\mathfrak p_{\rm ab}\) by skewness. The projection of \(Z\) to a nonzero real character space \(\alpha\) in \(\mathfrak p_{\rm ab}\) therefore remains \(J_\alpha W_\alpha\alpha^\sharp\), where \(\alpha^\sharp\) is central. Its projection to the trivial representation is zero. Suppose some such nonzero character contribution is nonzero.

The projection onto a one-dimensional character of the left \(K^0\)-action on the fiber in §6.1 still works, by integration against the conjugate character over Haar probability on \(K^0\). Here the only characters needed are those of its abelianization. All powers are one-dimensional. The identity
\[
 \operatorname{proj}_{(n+1)\alpha}\bigl(\chi_{n\alpha} b\bigr)
                  =\chi_{n\alpha}\operatorname{proj}_{\alpha} b
\]
on the connected group is immediate by integration. The right derivative \(X_A\) on a component \(k_0 k_j\) acts on a character by \(i n\alpha(\operatorname{Ad}_{k_j}A)\), even when the group is not abelian. Horizontal transport preserves the character label by left multiplication as in §6.1. Thus the multiplier computation in (RH6) is unchanged with \(u_j\) there replaced by all of \(a_j=\operatorname{Ad}_{k_j}^{-1}\alpha^\sharp\), since the sum now uses the full \(\mathfrak k\)-basis.

For precision, \(a_j\) is central, and \(W a_j\) is fixed by \(\Xi^0\) by intertwining. Hence a nonzero coefficient implies \(\alpha\) vanishes on \(\operatorname{Ad}_{k_j}\mathfrak h\). Its conjugate \(\alpha'\) descends to a character function on the homogeneous fiber \(K^0/\Xi^0\), even if that space is not a group. Its differential there in body coordinates is the nonzero covector \((\alpha')^\sharp\). The maximal-component phase packet works as before: use a smooth angular cutoff on the component only when testing the microlocal mass, not as an operation required to produce reached vectors. The character on the component has unit modulus everywhere, and the basic packet localizes the base. A positive fraction of mass lies on any fixed open angular patch of a component of maximal coefficient. This supplies the line of reached perturbations in the conjugate weight. As before, relabel this character \(\alpha\).

The equilibrium \(p_0=J_\alpha V\) of §6.2 still works since \([A,p_0]=\alpha(A)J_\alpha p_0\) for every \(A\in\mathfrak k\), and \(B\) preserves each \(K^0\)-character space. The vertical equation acquires the additional term \(\langle[A,u],D u+W^\top v\rangle\), where \(D\) is the full vertical block. Its linearization at \(u=0,v=p_0\) vanishes on \(U\in\mathbb R\alpha^\sharp\) by centrality. The other term gives precisely the same invariant unstable line, now in \(\mathfrak k\). The conserved spatial momentum and observable derivative contradiction again exclude this character. This proves
\[
                             Z\perp\mathfrak p_{\rm ab}.           \tag{RH7}
\]

Let \(K_0\) denote the right stabilizer of the original measured family, so \(K\subseteq K_0\), and set \(\mathfrak v=\operatorname{Lie} K_0\ominus\mathfrak k\). This \(K\)-invariant subspace of \(\mathfrak p\) has dimension \(e-e_0\). We claim \(Z\in\mathfrak v\). On a measured component \(f\), both \(Lf\) and \(L_0 f\) are right \(K\)-invariant, the former by invariance of the band and the latter by the horizontal compression formula. Hence \(X_Z f\) is right \(K\)-invariant. Averaging it on the right over \(K^0\) replaces \(Z\) by its average under the adjoint action, which is zero because every summand of \(Z\) is a bracket with \(\mathfrak k\). Therefore \(X_Z f=0\). Testing all measured components gives the claim by the constant rank description of their joint level sets. When \(\dim\mathfrak v\le2\) its connected orthogonal action is abelian, so \(\mathfrak v\subseteq\mathfrak p_{\rm ab}\). Equation (RH7) forces \(Z=0\).

Finally \(e_0=1\) on a homogeneous space implies \(e=1\). Indeed the projection to the measured quotient \(G/K_0\) has a one-dimensional cometric compression. Every adjoint action of \(K_0\) on that line is orthogonal for the fixed reference inner product and hence preserves this scalar compression. Thus every gradient pairing of smooth measured-quotient functions is again a function on the same quotient. Induction gives the equality of ranks. This proves RHL.

These results leave open failures with a genuinely nonabelian action on the extra directions in \(\mathfrak v\), as well as the arbitrary nonhomogeneous problem.
