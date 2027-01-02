# Uniform linear coefficients on all states and review of the phase argument

I find [Theorems PB and PC](phase-growth.md) valid. The estimate
(PA6) has a further consequence for the actual Jacobi cocycle.
It propagates the linear-coefficient bound from regular tori to
**every** singular orbit, even through changes of the effective
phase torus. The local compact actions used below are those
of [PR7–PR9](pole-removal.md), with the full-cotangent
correction to (PR7).

## 1. The uniform residual estimate

Work on the finite analytic cover \(X\) and on a compact
speed annulus in its slit cotangent bundle, with \(H=|p|^2/2\)
and geodesic flow \(G^t\). Any fixed smooth norms will do,
and the estimates are taken on a smaller interior speed annulus.
Use the joint tuple \(U\) of PB. Include a clearing denominator
\(A\) and the products \(Ah\) for the finite quotient-separating
tuple of PR9, as well as the regular coordinates, their cometric,
the original marks and the unit. We may use this enlarged tuple
as the source of the joint recurrence in PR4: the contraction
argument uses only that it contains \(A,Ah\). The same tuple
must be used in all the arguments below.

Write \(\lambda(w)\) for the ordered joint roots of \(U\), with
multiplicities, and \(\nu_{ij}=\lambda_i+\lambda_j\), \(i\le j\),
for the list in PR4. Reserve the extra speed parameter in the
definition of the fibers there. The map \(\lambda\) is uniformly
Lipschitz on compact annuli by hyperbolicity and the analytic
coefficients. Fix **any** state \(w_0\) in the interior annulus,
including a completely singular state. Set \(\lambda_0=\lambda(w_0)\).
Use the compact action of PR9 on a neighborhood of the central
frequency fiber, lifted through the identity, and let \(S_0^u\)
denote its one-parameter subgroup of velocity \(\nu(w_0)\).
Its infinitesimal vector field is \(Z_0\). Thus \(G^t=S_0^t\)
on that fiber. Define
\[
                R_0^t=S_0^{-t}G^t,\qquad
                N_{w_0}=d(Z-Z_0)_{w_0},
\]
where \(Z\) generates \(G^t\). The two actions commute, and
\(R_0^t\) fixes \(w_0\). In particular the differential in the
last expression is intrinsic.

**Lemma RS.** On a neighborhood of the central fiber, which
may shrink with \(w_0\), one has
\[
          |Z(y)-Z_0(y)|\ \le\ C|\lambda(y)-\lambda_0|.             \tag{RS1}
\]
The constant is uniform, including in the choice of the
central fiber. The neighborhood can be taken invariant under
the geodesic flow.

**Proof.** There are only finitely many regular pieces with
the ordered labels of PB. After shrinking the parameter
neighborhood ignore all pieces whose frequency-image closure
does not contain \(\lambda_0\). On a remaining piece, the
velocity lies in \(W=\operatorname{ran} S\) by (PA3), so
\(\lambda_0\in W\) as well, irrespective of whether this
piece actually meets the central fiber. This use of a closed
linear subspace is essential.

For a generic \(y\) on the piece, use the lifted phase map
\(R_y\) of PC, writing \(M\) for its finite covering multiplier.
Then
\[
 \begin{split}
         G^u y &= R_y\bigl(\exp(iu\lambda(y)/M)\bigr),\\
         S_0^u y&= R_y\bigl(\exp(iu\lambda_0/M)\bigr).
 \end{split}                                                       \tag{RS2}
\]
To check the second identity, the prescribed translation of
the \(U\)-modes gives the multiplication of the coefficients
of \(A^2,A^2h\) by exactly \(e^{iu(\lambda_{0,i}+\lambda_{0,j})}\).
At this generic \(y\), \(A\) does not vanish identically along
the trajectory. The shifted list for \(A\) still has distinct
active frequencies and nonzero coefficients, so the shifted
square is nonzero as a time signal as well. Hence the second
path gives the same quotient signals as the prescribed PR9
action, including at denominator zeros by continuity. The
two analytic lifted paths are related at every time by an
element of the finite group \(D\). A single element relates
them for the whole line by analyticity. It fixes \(y\) at
time zero. Since \(S_0^u\) commutes with \(D\), the two paths
coincide. This argument is insensitive to extra finite
coverings of the angle torus.

Apply (PA6) to the difference of the two arguments of \(R_y\).
Both velocities belong to the same \(W\), and (PA6) is uniform
over the finitely many regular pieces, also at nearby speeds
by homogeneity. Thus
\[
             d(G^u y,S_0^u y)\le
                        C |u|\,|\lambda(y)-\lambda_0|.            \tag{RS3}
\]
The factors \(M\) cancel when (PA6) is written in physical angular
coordinates. Differentiating in time at zero gives (RS1) at
generic \(y\). Continuity of both vector fields and of the
roots gives it on the neighborhood. The action neighborhoods
and the exclusions above can be taken over relatively open
parameter neighborhoods, hence invariant. \(\square\)

## 2. No higher blocks and a common bound for the linear coefficient

**Theorem UC.** Uniformly over all unit states, all real
times and the full cotangent differential,
\[
          N_w^2=0,\qquad
          \boxed{\quad\|dG^t_w N_w\|=\|d(S_w^t)_w N_w\|\le C'.\quad}
                                                                    \tag{RS4}
\]
In particular the time-linear coefficient is uniformly
bounded even at singular states. On each individual geodesic
every Jacobi datum has growth bounded or comparable to
\(1+|t|\) in position-velocity norm. This rules out the
higher Jordan alternatives in all dimensions under the
present full-rank assumptions.

**Proof.** For the fixed central action in Lemma RS,
\(V=Z-Z_0\) vanishes at the central state. Commutation gives,
on the chosen neighborhood and for every fixed real \(t\),
\[
      dG^t_y V(y)=V(G^t y),\qquad
      |V(G^t y)|\le C\,|\lambda(y)-\lambda(w_0)| .
\]
The second estimate uses invariance of the ordered roots.
Differentiate the identity at \(w_0\) in the initial state.
The derivative hitting \(dG^t_y\) vanishes after multiplication
by \(V(w_0)=0\). On the right the Lipschitz estimate suffices:
take a difference quotient of the *smooth* vector-valued
left side, using a local frame at \(G^t w_0\). There is no
need to differentiate the ordered roots. We obtain
\[
                   \|dG^t_{w_0} N_{w_0}\|
                               \le C\,\operatorname{Lip}(\lambda).
\]
Both constants are independent of \(w_0,t\). A uniform radius
for the initial difference quotient is unnecessary.

Now \(dG^t_{w_0}=d(S_0^t)_{w_0} e^{t N_{w_0}}\).
For this fixed central action the inverse of the compact
factor is bounded at all times. By [RU](review-pole.md)
the residual linearization is nilpotent. The matrix
\(e^{tN_{w_0}}N_{w_0}\) is therefore a bounded polynomial
in \(t\), hence constant. Its first derivative at zero gives
\(N_{w_0}^2=0\). This proves (RS4) and the stated dichotomy
for a fixed orbit, by boundedness and bounded invertibility
of the compact factor there. \(\square\)

A direct version avoids differentiating an inequality of
vector fields. Apply (RS3) at \(G^t y\), differentiate the
comparison of the two maps in the initial state at \(w_0\),
where they agree, and divide by \(|u|\). The limit as
\(u\to0\) gives the same estimate.

A global bound on the complete differential is now equivalent
to \(\|d(S_w^t)_w\|\le C(1+|t|)\) uniformly in \(w,t\).
For this equivalence use
\[
                dG^t_w=d(S_w^t)_w+t\,dG^t_w N_w                  \tag{RS5}
\]
in both directions. Compactness of the acting group for one
fiber does not by itself supply a uniform bound as the
fiber varies.

## 3. Audit of PA, PB and PC

**Centrality and polynomiality.** In the regular action chart
the positive-degree central integrals depend on the actions
\(I\), since the recovered central family has differential
rank \(s\), the Poisson center has annihilator of codimension
\(s\), and the angular generators are independent. The needed
denominator removal is the *central* part of
[AS4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_singular.md), beyond simply averaging
the gradient determinant. The local actions used in that
argument preserve the canonical one-form by the differentiated
return identity with the term \(t\,dH\) on the full cone.
A detecting scalar is chosen at one generic point of the
joint list. Its nonzero leading Hankel determinant stays
nonzero on a dense open set by analyticity.

For a generic linear combination including \(H\) the row
velocities of (PA1) are distinct at the same point. The
forbidden combinations form finitely many proper hyperplanes
since the \(H\)-column itself is simple there. In the
recurrence-module argument, projection to the first \(k\)
coordinates of the sequence span is injective over every
analytic germ fraction field, by the same nonzero determinant
as a germ. The shifted module is therefore a submodule of
a finite free module. Noetherianity and the determinant trick
give integrality of all recurrence roots. The coefficients
in the local fraction field extend analytically by normality.
This includes germs at the zero section, which is essential
to turn homogeneity into polynomiality in the covectors.
Polarization in the generic pencil parameters recovers every
mixed power sum and hence the permutation invariants by
subtracting repeated-index sums. The regular formulas determine
the same symmetric functions on other components by the
global recurrence, independent of permutation of the rows.
Hyperbolicity and the real root bound used in (PA6) are
valid for each column. For the present estimate one only
needs them for \(\lambda\).

**The finite-span step of PB.** The relevant finite-dimensional
spaces are spaces of analytic germs in \(I\). Restriction from
the homogeneous polynomial first integrals is injective by
analytic continuation and submersivity. The chosen gradient
pairing is the one on the whole angular space \(E\), even if
the image of the actual time velocity is smaller. The
Hamilton–Jacobi ODE stays in \(V_2\) by (PA2).
Differentiating along a characteristic gives
\(\frac{d}{dt}\nabla K_t(y_t)=0\).
For each fixed \(j\) the evaluations of a basis at
\(y_t=x+t\nabla K(x)\) solve the same linear system for every
\(x\), with \(t\)-dependent coefficients in the finite space.
The transport coefficients of \(F_t\) also solve a fixed
finite system. Thus the norm-square germs of (PA4) do lie in
one finite-dimensional space, regardless of the size of the
initial chart. A common domain beyond zero is unnecessary.

The inverse matrix in (PA4) is symmetric. The numerators in
its partial fractions are squared lengths of real projections.
For distinct nonzero eigenvalues the poles are distinct and
cannot cancel. A basis extracted from the rational norm-square
germs bounds all possible pole locations by a finite set.
On a dense open pattern of coincidences, the differential
of the symmetric functions of the ambient entries of
\(\nabla K\) detects every variation of this vector:
differentiate the root polynomial logarithmically, use the
fixed multiplicities and separate the simple fractions.
It follows that every nonzero eigenspace of \(\nabla^2 K\)
is detected by at least one of these tests. Both trace and
Hilbert–Schmidt norm are therefore constant by continuity on
the connected chart. The Euclidean identity for the Laplacian
of the squared Hessian norm then gives \(\nabla^3 K=0\).
Homogeneity removes the lower degrees. This argument does
not assert that all action functions of higher degree are
polynomials in the actions.

**Gluing.** Work on the connected components where the
ordered joint list is simple, its amplitudes are active, and
the clearing determinant is not identically zero on the
trajectory. Temporal derivatives of the denominator up to
the finite recurrence order test the last condition. These
are finitely many definable components on the unit bundle.
On an initial position-regular patch the infinitesimal
translation field is uniquely determined by the phase changes
of the position coordinates and their first jets. The same
uniqueness holds at any state of the indicated component:
move by a fixed short time to a regular position, do the
calculation there and transport back. Overlaps agree on the
dense generic starts by uniqueness of the lifted path, hence
analytically. Thus the moments glue with the fixed ordered
labels. Since \(dI\) is onto, \(d\lambda=S\,dI\) determines
\(S\) uniquely. Its local constancy on the dense regular
subpatches gives constancy throughout each connected piece
by smoothness. In particular this construction does not
force one common matrix across a permutation of colliding
labels.

For a generic state, the entire phase torus stays in its
regular component as defined above. Its distinct joint
frequencies and the absolute values of its joint amplitudes
are fixed. The denominator signal is not identically zero
after any phase shift, since its nonzero coefficient remains
nonzero. The torus is connected. The phase generators in
(PA6) thus extend along the whole torus, including passage
through a singular position. In the finite covering
convention the bound for angular derivatives gains just the
fixed multiplier \(M\).

**Norming and passage to the actual states.** On each piece
one eligible generic time line already lies in \(W\) and
is dense modulo the phase lattice. Thus a translated open
disk of \(W\) norms the finite character space: a polynomial
vanishing on the disk vanishes by analytic continuation
on the entire translated \(W\), then by continuity everywhere.
Compactness of the coefficient unit sphere and the phase
torus gives (PA7). Distinctness of the denominator characters
can be checked on the generic time line, including after the
fixed power \(M\). Only a lower bound at the first of the
two shifted points is needed for the division estimate, since
the second \(h\)-value is itself bounded. The two translations
back have small cost by (PA6). Connecting the parameters by
a short path before lifting correctly deals with changing
finite-group stabilizers. The lifted image lies in a connected
chain of at most \(|D|\) small balls, with diameter at most
\(2|D|\) times their radius. Applying that argument at a
second short time gives state closeness. The finite net of
maps required by PC follows by Arzelà–Ascoli. The frequency
quadric in \(W\) is smooth at \(\lambda\cdot S^\dagger
\lambda=1\), and the bounded image lies in a compact part of
it. The rank on the unit shell is exactly
\(\operatorname{rank}S-1\), since the kernel of \(S\) is
contained in \(\lambda^\perp\) and \(dI\) is onto on the
full cone. The passage to closures at each fixed finite
horizon adds no code count. This verifies (PA5) without
a rationality assumption on \(W\).

## 4. A local criterion for the complete differential

We give a geometric sufficient condition for controlling the
remaining constant factor. It allows an arbitrary common
even order of vanishing of a squared frequency gap, with a
positive definite transverse leading term. The argument uses
volume preservation and the uniformly bounded variation of
short angular curves. It does not follow just from boundedness
of the angular velocity field.

Fix the center frequency \(\lambda_0\) as in §1. Let \(E_0\)
be the Lie algebra of the closure of its phase line, in the
ambient angles of the ordered list \(\lambda\). Use \(P_0\)
for the Euclidean projection onto \(E_0\) and put
\[
              p(y)=P_0\lambda(y),\qquad
              f(y)=|\lambda(y)-p(y)|^2 .                         \tag{RS6}
\]
On a neighborhood of the center fiber these are analytic:
a vector in \(E_0\) has equal entries on each central
collision cluster, so its pairing with \(\lambda\) uses only
cluster sums. These are analytic by contour projection of
the companion matrix. The total square sum is a symmetric
polynomial. Use the speed annulus as in §1 throughout.

Let \(S^\theta\) denote the analytic compact action of this
central torus on that neighborhood, with a finite covering of
its lattice. In the pair-sum variables this uses the map
\(\theta\mapsto(\theta_i+\theta_j)_{i\le j}\) and the lifting
through the identity from PR9. The diagonal entries \(2\theta_i\)
make its kernel finite. Define the smooth residual field and
its flow by
\[
             V=Z-U_{p(y)},\qquad
             R^t(y)=S^{-t p(y)}G^t y,                              \tag{RS7}
\]
where \(U_{p(y)}\) is the infinitesimal central action evaluated
with the indicated coefficients at \(y\). All ordered roots are
preserved by the central action, so this is a commuting
factorization. The residual flow preserves smooth Liouville
volume: its generators \(Z\) and the constant compact-action
generators are Hamiltonian, and the coefficients in \(p\)
are constant along every action generator.

**Theorem RM.** Suppose every incident regular piece, after
shrinking near the central frequency, has phase space \(E\)
satisfying \(\dim E-\dim E_0\le1\). On the chosen neighborhood
suppose either \(f\equiv0\), or \(F=\{f=0\}\) is an analytic
submanifold with the following property. In analytic coordinates
\((y,x)\) with \(F=\{x=0\}\) the first transverse term of
\(f\) has degree \(2a\) and is strictly positive away from zero:
\[
          f(y,x)=F_{2a}(y,x)+O(|x|^{2a+1}),
           \qquad F_{2a}(y,x)>0\ \text{for } x\ne0 .              \tag{RS8}
\]
Here \(a\) is a positive integer locally constant along \(F\)
and \(F_{2a}\) is homogeneous in \(x\). In particular this
includes a Morse–Bott minimum with zero value. Then
\[
                 \|dG^t_w\|\le C_{\lambda_0}(1+|t|)              \tag{RS9}
\]
uniformly near the central fiber. If these conditions hold
at every parameter the bound is global by compactness.
The result is local in the parameters and the constants in
this section need not be uniform until taking a finite cover.

### 4.1. The residual circle and its normal part

Each incident regular \(E\) contains \(E_0\). Both are rational
subspaces of the ambient angle space. If they coincide then
the residual field vanishes on this piece. Otherwise the
orthogonal difference is one rational line with unit direction
\(e\). Write \(\rho=\sqrt f\). On the generic tori of the piece
the residual flow is precisely translation by
\(\pm t\rho e\) in the physical angular coordinates, so has
period \(L/\rho\) for some constant \(L>0\) depending only on
the angular lattice of the piece and the fixed lift multiplier.
The sign is immaterial. This identity extends by continuity to
the open part of that piece with \(\rho>0\). There are finitely
many possible \(L\)'s. To justify the translation formula, the
argument of (RS2) applies to any direction of \(E_0\), since the
central torus acts on every nearby fiber by its prescribed
phase shifts. Subtract the central velocity.

On the neighborhood,
\[
                             |V|\le C\rho .                      \tag{RS10}
\]
Indeed, \(\operatorname{ran}S=W\) from PB cannot be contained
in \(E_0\) on a piece with a residual line: its exponential
is dense in the whole torus with Lie algebra \(E\).
Write \(e=b+b_0\) for fixed \(b\in W,\ b_0\in E_0\) on each
such piece. The \(b\)-generator is bounded by (PA6), and the
\(b_0\)-generator is bounded on a relatively compact central
neighborhood by the analytic action. Use the residual
translation formula and then continuity. Thus \(V=0\) on
\(F\). In the case \(f\equiv0\) the geodesic flow itself is
the smooth central action at angle \(tp(y)\), and (RS9)
is immediate.

Under (RS8) we claim that in the indicated coordinates
\[
             V_y=O(|x|^a),\qquad V_x=O(|x|^{a+1}).               \tag{RS11}
\]
Both components are \(O(|x|^a)\) by (RS10). To gain one order
in the normal component, fix \(y_0\) and write \(P(x)\) for
the homogeneous degree-\(a\) term of \(V_x(y_0,x)\).
Conservation of \(f\) and of smooth positive volume gives
\[
                  d_x F_{2a}(y_0,x)P(x)=0,\qquad
                  \operatorname{div}_x P=0.                     \tag{RS12}
\]
Indeed in the first equation the contribution of \(V_y\)
has one higher degree in \(x\). In the second, the derivatives
along \(y\) and the logarithmic density term have degree at
least \(a\), whereas the leading normal divergence has degree
\(a-1\).

Suppose \(P\ne0\). The level
\(F_{2a}(y_0,x)=1\) is compact and smooth by positivity and
Euler homogeneity. The flow \(X'=P(X)\) on it preserves a
smooth positive finite measure, the restriction of the
Euclidean volume divided by \(d F_{2a}\) in transverse
coordinates. This follows by (RS12), or by using \(F_{2a}\)
as the first coordinate and writing divergence on its
levels. Choose a recurrent nonstationary point there by
Poincaré recurrence. Its normalized direction \(X/|X|\)
has infinite total variation over positive times. Indeed the
radial projection is a diffeomorphism of the level onto
the unit sphere. A finite-variation curve on the complete
target has a limit, which is impossible here by recurrence
and nonstationarity.

Choose generic real starting points \((y_\delta,x_\delta)\)
tending to \((y_0,0)\) with \(x_\delta/\delta\) tending to
that recurrent point, for \(\delta\downarrow0\). On each
fixed interval of scaled time \(s\ge0\) put
\(t=\delta^{1-a}s,\ x=\delta X\) in the residual flow.
The equations become
\[
     \frac{dy}{ds}=O(\delta),\qquad
     \frac{dX}{ds}=P(X)+o(1)
\]
on the relevant compact sets as \(y\to y_0\). Taylor expansion
gives the convergence uniformly with bounded first derivatives
in the rescaled variables. Smooth dependence on compact
time intervals yields convergence of the normalized normal
directions to those of the recurrent trajectory. For each
fixed interval the actual points stay in the same chart and
away from \(x=0\) after rescaling.

On the other hand these normalized directions have uniformly
bounded total variation on **all** the scaled intervals, with
one bound independent of their fixed length after taking
\(\delta\) small enough. Indeed the residual angular length
is at most \(C\delta s\), so is less than one for each fixed
interval and sufficiently small \(\delta\). In a fixed analytic
chart the map \(x\mapsto x/|x|\) is bounded and definable off
zero. The finite-valued short-orbit relation in
[SF §2](sharp-flow.md) applies equally to this composed
observation on any such short angular segment. There are
only finitely many regular pieces and line directions. By
cell decomposition, each continuous branch has boundedly
many monotone intervals in each scalar component, with a
uniform bound in the parameters, including the interval
endpoints. The range is bounded. Thus the total variation
is uniformly bounded even on arbitrarily small punctured
neighborhoods. Passing to the limit on every fixed compact
interval contradicts infinite total variation of the
recurrent solution. This proves \(P=0\) at every \(y_0\),
and establishes (RS11).

### 4.2. The angular derivative after normal rescaling

Write \(x=l\theta\), \(l\ge0,\ |\theta|=1\). Instead of
\(l\) use the coordinate
\[
                 r=f^{1/(2a)}
                  =l\left(F_{2a}(y,\theta)+O(l)\right)^{1/(2a)} .
\]
This is smooth and invertible down to \(l=0\) in these
coordinates by (RS8). In particular \(l\asymp r\) and
\(\rho=r^a\). By (RS11) the equations take the form
\[
            \dot r=0,\qquad
            (\dot y,\dot\theta)=r^a\, W(y,\theta,r)                \tag{RS13}
\]
with \(W\) smooth up to the boundary. In the normal direction
the only division was by \(l\) in differentiating \(x/|x|\),
canceled by the gained order. These coordinates are the
ordinary real normal blow-up of the submanifold \(F\).
Changes of chart are smooth up to the boundary and preserve
\(r\). Near the compact central fiber finitely many charts
suffice. One may work over a closed smaller invariant parameter
neighborhood inside the action region. Its lift is compact,
and the rescaled trajectories stay inside since the whole
frequency parameter is preserved. At the boundary this
statement follows by continuity, or by constancy of the
parameter along (RS13) after rescaling and taking a limit.
If the orders differ on distinct components of \(F\), take
disjoint neighborhoods of those components near the compact
central fiber and shrink the parameter neighborhood. The
same estimates apply on each one.

For the rescaled time \(\sigma=r^a t\) in any fixed bounded
interval, the flow of \(W\) has bounded first derivatives in
these coordinates, also with respect to \(r\). For small
\(|\sigma|\) its output base coordinate \(y_{\rm out}\)
has derivative \(O(|\sigma|)\) in the incoming angular
variable \(\theta\) at fixed \(r\), since at zero time this
derivative vanishes. This estimate also holds on bounded
intervals after enlarging the constant and using smaller
charts for the near-zero statement. The output normal
coordinate \(x_{\rm out}=l_{\rm out}\theta_{\rm out}\) has
derivative \(O(r)\) in the incoming angles. In the original
coordinates \(\|dr\|\le C,\ \|d\theta\|\le C/r\).
Differentiating the time \(\sigma=r^a t\) costs at most
\(C |t| r^{a-1}\). Thus for \(|t|\rho\le L\) we obtain
\[
                  \|dR^t\|\le C_L(1+|t|r^{a-1}).                 \tag{RS14}
\]
The same reasoning controls an arbitrary elapsed time on
each open regular piece: there use an integer \(j\) so that
\(t'=t-j L/\rho\) has the same sign as \(t\) and
\(|t'|\le\min(|t|,L/\rho)\). In taking the derivative at
this state keep \(j\) fixed. The period identity holds on the
piece and \(|j|L\le |t|\rho\), so the extra time derivative
term is bounded by
\[
       |V(R^{t'}y)|\,|j| L\,\rho^{-2}\|d\rho\|
                     \le C |t|\,r^{a-1}
\]
by (RS10). In particular (RS14) with a common constant holds
at the required times. Finally \(G^t=S^{t p(y)}R^t\) and
\(p\) and the compact action have uniformly bounded first
derivatives on the smaller neighborhood in their respective
variables. This proves (RS9) on the dense regular pieces and
hence everywhere by continuity at each fixed finite time.
\(\square\)

The projection \(p\) in (RS6) uses only cluster sums. The
argument does not require it to be a submersion. The remaining
limitations of Theorem RM are the single residual phase
direction and (RS8), which rules out a transverse leading
polynomial vanishing in some nonzero directions. Neither
limitation is used in Theorem UC.

## 5. A matrix criterion without a normal-order assumption

There is a second route to a global linear estimate which does
not use (RS8). It uses the entire family of quadratic first
integrals from PB. On a fixed regular piece denote their
constant symmetric action matrices by
\[
            \mathscr S=\{\nabla_I^2 K:K\in\mathcal Z_2\}
                   \subseteq\operatorname{Sym}(E).
\]
Their linear span is finite dimensional. It contains the
kinetic matrix \(S\). For a partition \(\mathcal P\) of the
\(k\) labels of the joint tuple, let
\[
        E(\mathcal P)=\{a\in E:a_i=a_j\ \text{within every
                                             class of }\mathcal P\}.
\]

**Theorem RI.** Fix a regular piece and a point \(w_0\) of
its closure in the speed annulus. There is a subspace \(L\)
of phase directions whose action Hamiltonians extend analytically
on a neighborhood of \(w_0\), agreeing on the piece, with the
following properties:
\[
 \begin{split}
      &L=E(\mathcal P),\qquad \lambda(w_0)\in L,\\
      &T L\subset L \qquad (T\in\mathscr S),                     \tag{RS15}
 \end{split}
\]
where \(\mathcal P\) refines the coincidence partition of
\(\lambda(w_0)\). In fact take the entire space of extendible
directions. In particular a failure of a uniform linear
differential bound requires, on some piece, a **proper nonzero**
common invariant subspace of this specified partition form,
containing a limiting velocity. If every regular piece admits
no such subspace, the full uniform linear estimate follows.
It suffices that \(S\) alone have no such invariant subspace.
A proper invariant subspace with no constraint on its form
would be a much weaker obstruction.

### 5.1. The space of extendible directions

Let \(L\) consist of all \(a\in E\) for which \(I_a=a\cdot I\)
extends to a real analytic germ agreeing on the regular piece
near \(w_0\). Use the full speed annulus, so the Hamiltonian
fields of such germs are extensions of the original angular
generators. This is a vector space. We first recall the
coordinate recovery argument, in a version that applies also
after a refinement of the collision classes.

Suppose that for each regular position coordinate \(u\) in the
tuple and each fixed sufficiently small real \(t\), the function
\[
                \sum_l i a_l c_l^u(w)e^{it\lambda_l(w)}            \tag{RS16}
\]
extends analytically near \(w_0\), with the extensions on a common
chart for those times. It is the derivative of \(u\circ\pi G^t\)
along the angular generator. At two close times at which the
position coordinates are regular these derivatives determine
the field, using the differential of the two-position map on
the full slit bundle. Select minors to obtain a meromorphic
germ on a small complex chart. The equations at any other
fixed small time hold for the same germ by analytic continuation
from a real open set of the original piece. At a generic point
of each complex hypersurface one can choose two such times with
regular position coordinates. Indeed a divisor entirely over
the bad position locus has, over a generic point of a reduced
position divisor, an open set of momentum values. Generic
trajectories there leave the divisor transversally. For the
other divisors use continuity at a regular initial position.
The two-position differential is invertible for distinct small
times, also in the complex chart, as is seen by dividing the
endpoint difference by the time gap before taking its
zero-gap limit. Hence the meromorphic field has no divisorial
pole. Local factorization gives a holomorphic extension and
evaluation against the canonical one-form gives that of \(I_a\).
This is the full-cone version of [RC](review-pole.md).

For \(a\) constant on every initial collision cluster, (RS16)
extends by using the joint companion matrix and summing within
each cluster by a resolvent contour. Thus the corresponding
\(E(\mathcal P_0)\) is contained in \(L\), where \(\mathcal P_0\)
is the coincidence partition of \(\lambda(w_0)\). In particular
\(\lambda(w_0)\in L\). This vector is nonzero on a positive
speed annulus: otherwise every contracted signal of SE §2
would have just frequency zero, so the separating quotient
position signal would be constant. A nonconstant positive-speed
geodesic cannot be contained in a finite isometry orbit.

Let \(\mathcal P\) be the partition by equality of coordinates
for every \(a\in L\). A single generic \(a\in L\) realizes
exactly this partition, by avoiding finitely many proper
hyperplanes. It refines \(\mathcal P_0\), since
\(\lambda(w_0)\in L\). For each class \(C\), let \(p_C\) be a
polynomial taking value one on the common number \(i a_l\)
of that class and zero on the other such numbers. Apply
\(p_C(X_{I_a})\) to \(u\circ\pi G^t\). This is analytic in a
common chart at \(w_0\) using the extending Hamiltonian.
On the original regular piece its value is exactly
\[
                         \sum_{l\in C} c_l^u e^{it\lambda_l}.
\]
This follows by the angular character formula and constancy
of the \(\lambda_l\) under phase translations. Therefore (RS16)
extends for every \(a'\in E(\mathcal P)\), by taking the
corresponding linear combinations of these partial sums.
The recovery argument yields \(E(\mathcal P)\subseteq L\), and
the reverse inclusion is its definition.

### 5.2. Analyticity propagates by each quadratic matrix

For \(T\in\mathscr S\) choose a central quadratic integral
\(K\) with \(\theta_K=T I\). Use the same projection \(p_C\)
on the detecting scalar \(f\) of [PA](phase-growth.md),
giving the analytic germ \(f_C\). On the original piece
\[
     i^{-n} X_{K+bH}^n f_C
               =\sum_{l\in C} c_l
                       \bigl((T I)_l+b\lambda_l\bigr)^n .         \tag{RS17}
\]
The real scalar \(b\) can be chosen so the displayed nodes
are pairwise distinct at one point of the piece arbitrarily
near \(w_0\), with all amplitudes nonzero. For a fixed such
point only finitely many choices fail, since the \(\lambda_l\)
are distinct. All entries on the left are analytic germs at
\(w_0\). The recurrence-module proof of PA applies to these
germs with order \(|C|\), irrespective of loss of Hankel rank
on the boundary. In particular the sum of the nodes extends
analytically. Use two distinct choices of \(b\) to recover
\(\sum_{l\in C}(TI)_l\) separately. The recovered germ agrees
on the whole incident piece near \(w_0\): on the dense locus
of the nonzero Hankel minor it is given by the unique
recurrence, then use continuity. No polynomiality at the zero
section of these local germs is needed.

Every vector \(a'\in L=E(\mathcal P)\) is constant within
the classes. Hence \(a'\cdot TI=(Ta')\cdot I\) extends,
proving (RS15). This is an analytic criterion even for an
irrational matrix \(T\). At the level of a finite computation
one starts with the space constant on the initial coincidence
classes, closes under the finitely many matrices of a basis
of \(\mathscr S\), then includes all vectors of \(E\) constant
on the new equality classes. Repeat whenever the dimension
increases. Each step stays inside \(L\).

### 5.3. From infinitesimal extension to a common linear bound

If \(L=E\) at every boundary point, choose a basis of angular
generators on each regular piece. The extension property and
compactness of its closure bound their first derivatives
uniformly on the piece. It is useful here to use invariant
regular pieces as in §3 so that the whole orbit torus of a
generic state remains on the piece. At a fixed generic state
and time \(t\), reduce the angle \(t\lambda(w)\) modulo the
common finite-cover period lattice to a vector \(a\) of
bounded length. The fixed-angle map at \(w\) has uniformly
bounded differential. Indeed it is the time-one flow of
the combination of the regular generators with coefficients
\(a\), along a path staying on the generic orbit torus.
Grönwall's inequality uses only the common derivative bounds
and the bounded length of \(a\). For its germ one can work
over this finite angular path in overlapping local charts.
The identity of a period translation as a germ follows from
the period identity on the dense generic starts in a small
neighborhood and continuity. Equivalently use the local
PR9 action for the generic fiber and its fixed period lattice.

Now differentiate the actual translation at the varying angle
\(t\lambda(w)\). Its fixed-angle term is uniformly bounded by
the preceding argument, and its time-linear coefficient is
uniformly bounded by (RS4). Hence
\[
                      \sup_w\|dG^t_w\|\le C(1+|t|)
\]
on generic starts and thus everywhere by continuity at each
fixed \(t\). A failure therefore gives the proper \(L\)
asserted in Theorem RI. \(\square\)

For instance, when \(E_0\) has codimension one in \(E\),
a failure of analytic extension in that component requires
the missing line \(E\ominus E_0\) to be a common eigenline
of every \(T\in\mathscr S\), provided the lower bound
\(E_0\subseteq L\) is used. Thus in this case any quadratic
matrix mixing the two spaces gives analytic extension even
if the gap vanishes with complicated orders. The real normal
rescaling in §4 handles a different case in which such mixing
is absent. Theorems RI and RM do not assert that their
hypotheses exhaust all possible collisions.
