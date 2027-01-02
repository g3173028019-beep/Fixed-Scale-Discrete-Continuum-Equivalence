# All couplings on products of three-spheres and circles

The classification for rank-one couplings in [LA4](review-axes.md) has a larger version. Higher-rank interactions permit simultaneous rotations of groups of spheres. The admissible groups form a hierarchy. A triangle with three different isotropic couplings is excluded, and equal-strength couplings on a four-vertex path are excluded as well.

## CP1. Classification

Take \(G=SU(2)^p\times\mathbb T^q\), with arbitrary positive left-invariant cometric and any finite free isometric quotient, including the trivial one. Write its quadratic form in round body momenta \(x_i\in\mathbb R^3\) and torus momenta \(k\in\mathbb R^q\) as
\[
   H=\sum_i x_i^\mathsf T A_i x_i
       +2\sum_{i<j}x_i^\mathsf T B_{ij}x_j
       +2\sum_i x_i^\mathsf T C_i k+k^\mathsf T B_0 k,
           \qquad B_{ji}=B_{ij}^\mathsf T .                      \tag{CP1}
\]
Use the mixed positive heat gaps and the two minimum placement dimensions of [realization §1](realization.md). Take a complete finite band whose algebra under multiplication, linear combinations and gradient pairing has full differential rank somewhere. This includes every separating complete band and every sufficiently high complete band.

**Theorem CP.** The two minima are \(3p+q\) if the following description holds, and both are infinite otherwise. Independent rotations of the \(p\) oriented round frames are allowed.

* Partition the sphere indices into blocks \(D\). Put \(X_S=\sum_{i\in S}x_i\).
* Within each \(D\) take subsets nested or disjoint in pairs, including the singletons. Use arbitrary linear combinations of \(|X_S|^2\) on these families.
* Add an arbitrary quadratic form in \(k\) and **one total axial coordinate** \(z_D\cdot X_D\) per block, with \(|z_D|=1\). Only the full form has to be positive definite.

The proof uses the connected components of the graph of edges with \(\operatorname{rank}B_{ij}\ge2\), including isolated vertices, for the blocks. The lower direction below uses the geodesic consequence of [SR](sumrank.md). The matching construction uses [Theorem CT](review-triaxial.md) and [finite descent](descent.md).

## CP2. What the geodesic test supplies

Under a finite placement, every gradient expression is a finite spectral sum and restricts to a trigonometric sum on every complete geodesic by SR. Lift a list with full differential rank somewhere to \(G\). Following [CG and the Fourier lifting theorem FL](review-triaxial.md), form the vector of a basis of their left translates' span. The span is finite dimensional because left translations preserve each eigenspace upstairs. Every coordinate restricts to a finite trigonometric sum on every geodesic upstairs by left invariance and projection of geodesics to the quotient. The resulting equivariant map is immersive everywhere by transitivity. FL therefore gives finite trigonometric sums for all sphere and torus coordinates upstairs, with uniform term bounds for each coordinate by [SV §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_spanning.md). Body velocities are polynomial in these coordinates and their derivatives by quaternion and circle inversion. A fixed invertible matrix then gives the body momenta, again with uniformly boundedly many frequencies.

After a fixed time normalization the Euler and reconstruction equations are
\[
    \dot x_i=x_i\times u_i,\qquad
    u_i=A_ix_i+\sum_{j\ne i}B_{ij}x_j+C_i k,\quad \dot k=0,\qquad
    \dot g_i=\tfrac12g_i\,\mathbf u_i ,
                                                               \tag{CP2}
\]
where boldface denotes the imaginary quaternion matrix. These are the left-trivialized equations from \([v,w]=2v\times w\) and variation of body velocity by \(\dot\eta+[u,\eta]\). The torus velocity is a fixed nonzero multiple of \(B_0k+\sum_i C_i^\mathsf T x_i\). It is constant: a trigonometric sum of modulus one has just one frequency by the coefficient at the extreme difference.

Two implications of the uniform frequency bound will be used.

* Complexified Euler equations admit no solution \(x(t)=v/(1-\lambda t)\) with \(k=0,\ v\ne0,\ \lambda\ne0\). Every component's initial derivative Hankel matrices have uniformly bounded rank for real data. Their minors are polynomials in the initial data and vanish also for complex data. A nonzero pole component gives derivatives proportional to \(j!\lambda^j\), of infinite Hankel rank by the positive moments of \(e^{-s}\,ds\) on \([0,\infty)\).
* No real equilibrium has a linearization eigenvalue off the imaginary axis. Every first variation is a compact-time smooth limit of difference quotients of uniformly bounded-frequency-count solutions. Such a limit is killed by a nonzero constant-coefficient differential polynomial with only imaginary roots. Pad the frequency lists to a fixed length with zeros and pass to a subsequence on which each frequency tends to a finite value or signed infinity. Keep each bounded factor \(\partial_t-\mathrm i\omega\), and divide unbounded factors by \(-\mathrm i\omega\). Pass to the limit in the equations. A nonimaginary eigenmode contradicts this, taking complex linear combinations of real variations if necessary.

## CP3. A rotating field on a passive sphere

Set \(x_j=0\), which persists by (CP2). Suppose its driving field is
\[
          u_j(t)=v+r\cos(\omega t)+s\sin(\omega t),\qquad \omega\ne0 .
\]
Then either \(r=s=0\), or \(r,s\) have equal nonzero lengths, are orthogonal, and \(v\) is perpendicular to both.

Indeed use the inverse quaternion matrix of \(g_j\), trigonometric by CP2, and a nonzero column satisfying \(\dot w=-\mathbf u_j w/2\). Take \(\omega>0\) by reversing the sine vector if needed. The field coefficient at \(+\omega\) is \(h=(r-\mathrm i s)/2\). At the largest frequency of \(w\) plus \(\omega\), the equation says that \(\mathbf h\) kills the leading coefficient of \(w\). If \(h\ne0\), the identity \(\mathbf h^2=-(h\cdot h)I\) gives \(h\cdot h=0\), and the image and kernel of \(\mathbf h\) are the same line. At the largest frequency itself, \(\mathbf v\) must preserve that line. The anticommutator identity \(\mathbf h\mathbf v+\mathbf v\mathbf h=-2(h\cdot v)I\) gives \(h\cdot v=0\).

This test works also in a uniformly rotating frame. If \(R(t)\) rotates about \(z\) at speed \(\omega_0\), then \(R(t)x\) solves the rotated equation with field \(R(t)u-\omega_0 z\). The reconstructed variable changes by right multiplication by \(\exp(-t\omega_0\mathbf z/2)\), preserving finite frequencies by (CP2).

## CP4. Two active spheres

In the Euler equations put \(k=0\). Inactive momenta stay zero. Scalar parts of the diagonal blocks make no contribution and will be suppressed. Every \(A_i\) is scalar or axial, by the single-spin argument in [TR](triaxial.md) applied with the others inactive, or directly by the Euler-top quartic (TR5). Indeed a nonconstant real trigonometric sum \(z\) cannot satisfy \((\dot z)^2=F(z)\) for a polynomial \(F\) of degree greater than two, by comparing largest positive frequencies. We therefore write each nonscalar part as \(\alpha zz^\mathsf T\) for a unit vector \(z\).

Call \(ij\) **strong** when \(B=B_{ij}\) has rank at least two, and **weak** otherwise. We prove that on a strong edge one can rotate frames so that the two axial corrections coincide and
\[
                   B=t I+\alpha zz^\mathsf T,\qquad t\ne0 .
                                                               \tag{CP3}
\]
Here \(\alpha=0\) when both blocks are scalar. In these aligned frames the isotropic sign and frame identification are unique: for scalar blocks \(B=tR\) specifies \(t\) and \(R\in SO(3)\); in the axial case a rotation matching the axes sends the transverse plane by the normalized transverse map up to sign, and the longitudinal entry fixes the sign of \(t\). Equivalently reversing the sign of the transverse map leaves its two-dimensional determinant, hence the action on the axis, unchanged.

**Scalar pair.** Put \(B\) in signed diagonal singular-value form using proper rotations. The equal-momentum locus \(x=y\) is invariant and gives the ordinary Euler top with this diagonal. A signed singular diagonal with three different entries is forbidden by the quartic argument. For rank at least two, this leaves only three equal singular values. Indeed a repeated nonzero pair different from the third can be given opposite signs while maintaining the determinant convention. Thus \(B=tR\).

**Axial endpoint.** Activate only a spin with correction \(\alpha zz^\mathsf T\ne0\). Its momentum rotates around \(z\) with nonzero speed for nonzero longitudinal part and has arbitrary transverse radius. By CP3 the outgoing map \(B^\mathsf T\) either kills the transverse plane or acts there by a similarity with its longitudinal image perpendicular to that plane's image. In particular every weak coupling at an axial endpoint uses just its axis. On a strong edge choose frames giving
\[
                       B=\operatorname{diag}(t,t,b),\qquad t\ne0 .
\]
If the other block is axial its axis must be the third direction unless \(|b|=|t|\), by applying the same test there. We treat the nonparallel exception below.

**Aligned pair.** Let the two corrections be \(\alpha zz^\mathsf T,\delta zz^\mathsf T\), allowing \(\delta=0\). For \(u=x_z,\ v=y_z\) we have constant \(K=u+v\), lengths \(r,s\), and
\[
 E=\tfrac12\alpha u^2+\tfrac12\delta v^2+buv+t x_\perp\cdot y_\perp .
\]
Then
\[
 (\dot u)^2=t^2(r^2-u^2)(s^2-(K-u)^2)
     -\big(E-\tfrac12\alpha u^2-\tfrac12\delta(K-u)^2-bu(K-u)\big)^2 .
\]
Choose \(K\ne0\) and nonparallel transverse components so that \(\dot u(0)\ne0\). With \(d=(\alpha+\delta-2b)/2\), the fourth and third coefficients are \(t^2-d^2,\ 2K(d(\delta-b)-t^2)\). Both vanish by finite frequencies. Thus \(\alpha=\delta=b\pm t\). Rotating a transverse plane by \(\pi\) if necessary gives (CP3).

## CP5. Excluding nonparallel axes

It remains to exclude \(B=tI\) with nonzero corrections \(\alpha zz^\mathsf T,\delta ww^\mathsf T\) and nonparallel \(z,w\). If \(\alpha\delta<0\), take \(x=y=n\) a unit normal to both axes. This is an equilibrium. On the two unit spheres the Hessian of half the energy restricted to tangent variables \(u,v\in n^\perp\) has form
\[
          \alpha(z\cdot u)^2+\delta(w\cdot v)^2-t|u-v|^2 .
\]
The two scalar forms and the vector difference together form invertible coordinates, by independence of the axes. Thus the determinant is negative. The linearization multiplies this Hessian by the block rotations \(n\times\) on the two planes, of determinant one. A real matrix with negative determinant has a nonzero real eigenvalue, contradicting CP2.

If \(\alpha\delta>0\), set \(r=\sqrt{\alpha/\delta}>0\). With \(z=(0,0,1)\), \(w=(\sin\theta,0,\cos\theta)\), \(0<\theta<\pi\), use complex null vectors
\[
 x=z+\mathrm i(\cos u,\sin u,0),\qquad
 y=r\big(w+\mathrm i(\cos\theta\cos v,\sin v,-\sin\theta\cos v)\big).
\]
Write \(f=x\cdot y/r\) for the bilinear dot product. It suffices to arrange
\[
           f=-\alpha/(tr),\qquad r f_u=f_v\ne0 .                  \tag{CP4}
\]
Indeed \(x\) is then perpendicular to \(\alpha z+t y\), and \(y\) to \(\delta r w+t x\). The cross product of a nonzero null vector with a perpendicular vector lies on the null vector's own line, by dimension if independent and trivially otherwise. The proportionality factors in the two Euler equations are \(t r f_u,t f_v\), by taking the \(z,w\) components and using \(\partial_u x=z\times x,\ \partial_v y=w\times y\). Equality at a common nonzero \(\lambda\) gives the forbidden pole solution \((x,y)/(1-\lambda s)\).

To solve (CP4) put \(P=(u-v)/2,\ Q=(u+v)/2,\ C=\cos(\theta/2),\ S=\sin(\theta/2)\). Direct expansion gives
\[
         f=2(C\sin P-\mathrm i S\sin Q)^2 .
\]
Choose \(H\) with \(2H^2=-\alpha/(tr)\); it is nonzero real or purely imaginary. We require
\[
 C\sin P-\mathrm iS\sin Q=H,\qquad
 (r+1)C\cos P=\mathrm i(r-1)S\cos Q .
\]
For \(r\ne1\), put \(X=C\sin P\). Solve
\[
        (r+1)^2(C^2-X^2)=(r-1)^2(-S^2-(H-X)^2).
\]
This is quadratic with leading difference \(-4r\). Complex sines attain all values, and the cosine signs can be chosen to restore the unsquared equation. Both cosines cannot vanish, since \(H\ne\pm C\pm\mathrm i S\). Hence neither vanishes and \(f_v\ne0\). For \(r=1\) take \(\sin P=1\); the first equation determines a sine for \(Q\) with nonzero cosine. Again \(f_v\ne0\). This proves the two-sphere claim in full.

## CP6. Triangles and compatibility of the frames

Across a strong edge \(ij\) use the alignment (CP3), writing its two momenta as \(x,y\), their sum as \(m\), and the common axial correction as \(\alpha zz^\mathsf T\). In this pair alone \(m_z\) is constant. A common frame rotating about \(z\) at speed \(\alpha m_z\) removes the axial field. There \(m\) is constant and \(x\) rotates around it by \(\dot x=t x\times m\). Its longitudinal part and transverse radius can be chosen arbitrarily for each \(m\ne0\).

At a third passive vertex let \(P,Q\) be the maps from \(i,j\) to that vertex. Its driving field is \(Qm+(P-Q)x\). First take \(m\perp z\), so no rotating frame is needed. With \(D=P-Q\), CP3 gives
\[
 D|_{m^\perp}\ \text{conformal or zero},\qquad
 Qm\perp D(m^\perp).
                                                               \tag{CP5}
\]
Since \(m^\perp\) contains \(z\) and an arbitrary horizontal direction, \(D^\mathsf T D\) is scalar. Thus either \(P=Q\), or \(D\) is a nonzero scalar times a rotation. In the latter case \(Qm\) is a multiple of \(Dm\) throughout the horizontal plane, with one common multiple by linearity. In particular if both arrows are weak, then \(P=Q\).

Suppose at least one is strong, say \(P\). Align the passive frame along that edge so \(P=pI+\alpha zz^\mathsf T\). We claim
\[
                    Q=qI+\alpha zz^\mathsf T                    \tag{CP6}
\]
with \(q=0\) for a weak edge, and the indicated identity alignment for a strong one. It holds for \(P=Q\). For \(\alpha=0\), (CP5) applies to all \(m\), so \(Q\) is proportional to \(D\), and \(P=pI\) gives the result. For \(\alpha\ne0,\ P\ne Q\), the horizontal restrictions of \(D,Q\) are scalar because \(P\) acts there by \(pI\) and \(Q\) is proportional to \(D\) there. As \(D\) is conformal it maps the axis to itself. In particular both \(P,Q\) commute with every rotation about \(z\).

Now use unrestricted \(m\), rotating **all three** frames about \(z\) at speed \(\alpha m_z\). CP3 applies to the rotated passive sphere. Its field in the rotating frame is
\[
                 (Q-\alpha zz^\mathsf T)m+D x .
\]
Thus \(Q-\alpha zz^\mathsf T\) is proportional to \(D\) on all of \(\mathbb R^3\), by the same argument as in (CP5). Since \(P-\alpha zz^\mathsf T=pI\), both are scalar matrices. This proves (CP6) and consistency around every strong triangle.

Whenever two edges are strong the triangle can therefore be aligned with pair couplings \(t_{ij}I+\alpha zz^\mathsf T\), counting a weak edge as \(t_{ij}=0\). Remove the common axial term by rotating about the conserved total axial component. In any purely isotropic triangle **two of the three coefficients must agree**. Indeed the derivatives of the three pairwise dot products are signed differences of the other couplings times the common scalar triple product. If all coefficients differ, those dot products are affine functions of one another with nonzero slopes. The squared scalar triple product is their Gram determinant, with a nonzero cubic leading term in any one dot product. Start with independent momenta. The squared derivative of one varying dot product is then a genuine cubic in its value, impossible for a trigonometric sum. This argument includes zero couplings.

## CP7. Four vertices and global alignment

Two linearization computations will be useful. For isotropic edges \(t_{ij}\) and equal axes \(z\), the configuration \(x_i=s_i z\) is stationary. On transverse components identified with \(\mathbb C\) by \(z\times=\mathrm i\), the linearization is
\[
               \mathrm i\big(\operatorname{diag}(s)T
                     -\operatorname{diag}(Ts)\big),               \tag{CP7}
\]
where \(T=(t_{ij})\) has zero diagonal. A common axial term contributes zero on these transverse variations if \(\sum_i s_i=0\), as does a common complete-graph isotropic term when restricting also to variations of zero sum.

**No induced path of four strong vertices.** In path order \(1,2,3,4\) align along the three edges. By CP6 each distance-two interaction is the common axial term, and all three strong coefficients agree, say \(t\ne0\). The remaining weak interaction \(14\) is also the common axial term since \(1\) has only weak links to \(3,4\), which agree in their aligned frames by (CP5). Put all other momenta zero. Use \(s=(1,-1,-1,1)\). For the ordinary path adjacency matrix \(T\), the real matrix inside parentheses in (CP7) has characteristic polynomial
\[
                          \lambda^2(\lambda^2-2\lambda+2).
\]
Indeed its rows are \((1,1,0,0),(-1,0,-1,0),(0,-1,0,-1),(0,0,1,1)\). Multiplication by \(\mathrm i t\) gives eigenvalues off the imaginary axis. This contradicts CP2. The same computation excludes a purely isotropic complete four-vertex graph with one coefficient on the path edges and a different common coefficient on the other three edges. Subtract the common complete-graph term on zero-sum variations and factor out the nonzero difference. The nonreal eigenvectors of the path matrix have zero sum because all its column sums vanish.

**A chordless four-cycle has trivial rotation around it.** Align three consecutive strong edges. The two diagonals are weak. CP6 gives the same coefficient \(t\ne0\) on all strong edges and the two common axial corrections on the diagonals. The last edge has residual rotation \(R\). When \(\alpha\ne0\), this rotation fixes \(z\) including its sign. Indeed applying CP6 to the two-edge path containing this last edge and one already aligned edge computes the weak diagonal as the transported axial tensor. Its agreement with \(\alpha zz^\mathsf T\) forces \(Rz=z\). For \(\alpha=0\) choose \(z\) to be a rotation axis of \(R\). All four strong couplings are then the common axial term plus \(t\) times the corresponding rotation.

In cyclic order take \(s=(1,1,-1,-1)\). Each vertex sees neighboring signed sum zero. This is again an equilibrium. Group the two alternating pairs of vertices and identify the transverse planes with \(\mathbb C\). After removing the factor \(\mathrm i t\) the transverse linearization has off-diagonal blocks \(SP,SP^*\) and zero diagonal blocks, where
\[
     S=\operatorname{diag}(1,-1),\qquad
     P=\begin{pmatrix}1&e^{\mathrm i\theta}\\1&1\end{pmatrix}
\]
for the angle of \(R\) up to sign. If \(R\ne I\), \(SPSP^*\) has trace zero and positive determinant \(|\det P|^2\). Its eigenvalues are nonreal, so the original linearization has eigenvalues off the imaginary axis. This contradiction proves the assertion.

Every chordless cycle has length at most four by the path exclusion. Since all triangles and chordless four-cycles have consistent rotations, splitting any longer cycle at chords proves consistency on every cycle. Thus align frames globally on each strong component \(D\), using a spanning tree. It has a common axial correction \(\alpha_D z_Dz_D^\mathsf T\), possibly zero. Any distinct nonadjacent vertices in \(D\) have strong-graph distance two, since a shortest path of length at least three would contain an induced four-vertex path. Therefore every internal weak interaction is precisely that common axial correction. The contribution of \(D\) is, apart from individual scalar terms,
\[
            \alpha_D(z_D\cdot X_D)^2+
                     2\sum_{i<j\in D}t_{ij}\,x_i\cdot x_j,
                                                               \tag{CP8}
\]
where \(t_{ij}=0\) on weak edges. Nothing so far asserts a hierarchy for the \(t_{ij}\).

## CP8. Hierarchy and interactions between components

Within \(D\) the edge colors \(t_{ij}\) have no three-color triangle by CP6. This includes triangles with at most one strong edge. No single color induces a four-vertex path. Indeed if three consecutive edges have color \(a\) and the three other edges have colors different from \(a\), the no-three-color condition on the two triangles containing the long diagonal forces those other three colors to agree. This is the two-color exclusion of CP7, applied after removing the axial term as in CP6. All vertices outside the chosen four may have zero momentum.

For completeness these two combinatorial rules yield the required nested representation. In any induced set of at least two vertices, some color has a connected spanning graph. Choose a largest connected monochromatic component over all colors. Each outside vertex sees it entirely in one other color, by walking along its edges and forbidding a three-color triangle. That gives a larger monochromatic component, impossible. A connected graph without an induced four-vertex path has disconnected complement. To prove this by induction remove a vertex leaving a connected graph, for example a leaf of a spanning tree. The two-vertex case is immediate. The remaining complement has at least two components by induction. If the full complement is connected, the removed vertex must have a nonneighbor in every such component and a neighbor in at least one. In a mixed component take consecutive vertices \(u,w\) on a complement path with \(u\) a neighbor and \(w\) a nonneighbor of the removed vertex. A nonneighbor \(y\) in another component gives the induced path consisting of the removed vertex, \(u,y,w\), a contradiction.

Split at the components of that complement. All cross edges have the chosen color. Repeat inside each child. The resulting tree labels each internal node by the color of all pairs first separated there. Give \(|X_S|^2\) at node \(S\) the node color minus its parent's color, with outer parent color zero. Telescoping gives precisely the non-diagonal isotropic terms of (CP8). Adjust the individual scalar terms by singleton squares.

Finally any outside sphere sees every vertex of \(D\) by the same weak map: propagate equality along aligned strong edges by (CP5). Between two components all interactions are therefore one common rank-at-most-one map applied to their two totals. The torus maps \(C_i\) are likewise constant within \(D\). Indeed along an active strong pair at \(k=0\), constancy of the torus velocity gives \(C_i^\mathsf T\dot x+C_j^\mathsf T\dot y=0\). The contribution from each diagonal block vanishes separately by testing just one active spin. The mixed term then gives
\[
       C_i^\mathsf T(x\times B_{ij}y)+
       C_j^\mathsf T(y\times B_{ji}x)=0 .
\]
If \(\alpha_D\ne0\), each column is axial by the one-spin test, so the axial part of \(B_{ij}\) drops out. For \(\alpha_D=0\) it is absent. The remaining term gives \(C_i=C_j\) since \(t_{ij}\ne0\).

The weak maps and torus columns at a component must all share one axis. For nonzero \(\alpha_D\) this follows from the rotating-field and one-spin tests. Otherwise take one representative from each component. Between these representatives every coupling has rank at most one. At a scalar representative \(i\), activate only \(x_i\) and \(k\) with \(C_i k\ne0\), if possible. Since \(x_i\) can rotate on an arbitrary circle about \(C_i k\), constancy of \(C_i^\mathsf T x_i\) forces all torus columns there to be parallel. Every outgoing weak coupling must kill the transverse plane by CP3, since the periodic part it sends to a passive sphere has rank at most one.

It remains to align two weak directions at a scalar representative \(i\) with no torus column. Activate \(i\) and one neighboring representative \(j\), setting \(x_j\) along its nonzero incident direction. The diagonal at \(j\) is scalar or aligned, so \(x_j\) stays fixed. Then \(x_i\) rotates about the first incident direction. At every other passive representative, the field from \(j\) is constant and the periodic part from \(i\) has rank at most one. CP3 forces that part to vanish, aligning every other nonzero incident direction with the first. This also covers isolated strong-graph vertices.

The component totals with those common axes and \(k\) account for the entire remaining quadratic form. This proves necessity. Conversely the nested squares are diagonalized by successive angular-momentum addition, with the total weights and torus frequencies commuting, as in [CT](review-triaxial.md). That theorem and descent supply the \(3p+q\) upper bound. For the matching lower bound choose \(3p+q\) gradient expressions independent in differential on a patch. Their ordinary monomials through degree \(n\) are independent and cost at most \(Cn\) marks. The monomials lie in the propagated space of that depth by the commutator construction of [SR §3–4](sumrank.md). The constant-root [propagated-space estimate AC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) and packing thus give minimum dimension at least \(3p+q\).

## CP9. An equivalent geodesic criterion

For this class of metrics a finite placement at the indicated observation richness is equivalent to a statement solely about the lifted geodesics: **every sphere and torus coordinate on every lifted geodesic has a finite trigonometric expansion**. Even the almost-everywhere version suffices by [SV §5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_spanning.md), which upgrades it to uniform bounds on all geodesics. Indeed these coordinates and the uniform bounds are the only consequences of placement used after CP2.

In the other direction the prescription in CP1 makes the expansion explicit. For a term \(a_S|X_S|^2\) alone, (CP2) preserves \(X_S\); all group variables with indices in \(S\) are multiplied on the right by
\[
                    \exp\big(t a_S\mathbf X_S/2\big).
\]
The body momenta in \(S\) rotate together about \(X_S\). Thus the term preserves each nested or disjoint square and all root axial components. The last quadratic form in CP1 alone preserves all its arguments and acts by simultaneous rotations about the chosen axes, with constant torus rates. These Hamiltonians Poisson commute, since each is constant along the others' flows. Their complete flows therefore commute and compose at the same time \(t\) to give the full geodesic flow.

Apply the nested terms in order from smaller subsets to larger ones and the last quadratic form at the end. Each \(X_S\) still has its initial value at its own turn, since the preceding rotations preserve sums on every containing node. The final axial arguments also retain their initial values. Consequently the lifted geodesic is a product of a bounded number of quaternion and circle exponentials with constant generators linear in the initial momenta. This proves the frequency claim, including zero generators. It also gives an \(O(1+|t|)\) differential bound for the geodesic flow on the unit cotangent bundle: differentiating a unitary exponential of a linear generator costs at most \(C|t|\) by the integral derivative formula, and the momenta transform by the corresponding rotations with the same bound. Compactness and polynomial covering numbers at inverse-linear resolution give zero topological entropy, also downstairs. No converse from zero entropy alone is used.
