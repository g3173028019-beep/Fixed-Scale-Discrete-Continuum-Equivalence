# What an optimal Lipschitz cap sees on homogeneous spaces

For a compact system write
\[
 D_T(a)=\inf_{\rho:\,\operatorname{Lip}_\rho T\le e^a}\dim_H(X,\rho),
 \qquad Q_T(a)=aD_T(a),\qquad a>0,
\]
where every compatible metric is eligible. The January [product result](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/review-interval.md) uses global factors. On a torus, local slices suffice even in the absence of rational invariant subspaces. On a nilmanifold their integrability matters. All logarithms are natural.

## 1. Spectral formula and the role of local slices

Let \(X=\Gamma\backslash G\) be compact with \(G\) a real Lie group and \(\Gamma\) discrete. Let
\[
 T(\Gamma g)=\Gamma A(g)c,\qquad A(\Gamma)\subseteq\Gamma,
 \qquad B=\operatorname{Ad}_{c^{-1}}dA_e
\]
for a Lie group endomorphism \(A\). Write \(\lambda_i=\log|\mu_i|\) for the eigenvalues of \(B\), with algebraic multiplicities and \(\log0=-\infty\). Write \(E_\lambda\) for the real spectral block of logarithmic modulus \(\lambda\), pairing conjugates. Fix a smooth Riemannian distance \(d\). The canonical discounted metric is
\[
 d_a(x,y)=\sup_{j\ge0}e^{-aj}d(T^jx,T^jy).
\]
It is compatible and has Lipschitz cap \(e^a\) by tail decay and the index shift.

**Theorem P1.** For every such affine map,
\[
 \dim_H(X,d_a)=\dim_{\rm B}(X,d_a)=
      \sum_i\max(1,\lambda_i/a).
 \tag{1}
\]
Whenever the spectral space \(S=\bigoplus_{\lambda\le a}E_\lambda\) is a Lie subalgebra, this is the minimum over all compatible metrics. In particular **every affine toral endomorphism**, including singular ones, has
\[
 \boxed{Q_T(a)=\sum_i\max(a,\lambda_i).}
 \tag{2}
\]
The right derivative counts \(\lambda_i\le a\). Thus arbitrary topological conjugacy preserves all positive exponents with multiplicity as detected by this profile, together with the number of remaining directions. Applying (2) to the inverse recovers the full list for automorphisms.

**Proof of (1).** Uniformly in the base point, \(v\mapsto x\exp v\) is a regular chart on a fixed small ball, with distances from its center comparable to \(|v|\) and Riemannian volume comparable to Lebesgue measure. We have the exact identity
\[
               T(x\exp v)=T(x)\exp(Bv).
\]
If distances along two orbits stay below a sufficiently small fixed threshold up to time \(N\), the small displacement logarithms at those times are \(B^jv\). Indeed choose the threshold so that one multiplication by \(B\) still lands in the larger injectivity chart, then induct. This argument works without invertibility.

Set \(R=\log(1/r)\) and \(N=\lfloor R/a\rfloor\). In a \(d_a\)-ball of radius \(r\), the displacement is \(O(r)\) at time zero, and the small logarithm at time \(N-C\) is bounded for a fixed large \(C\). Projection to each spectral block of exponent \(\lambda>a\) therefore costs volume at most a constant times \(e^{-\lambda N\dim E_\lambda}\), by its determinant. On the remaining blocks use the initial bound. Uniformly in the center this gives
\[
 \operatorname{vol} B_{d_a}(x,r)\le C' r^D,
 \quad D=\sum_i\max(1,\lambda_i/a).
\]
Conversely each block can vary in a ball of radius
\[
 c_0 (1+N)^{-m}\, r^{\max(1,\lambda/a)}
\]
for \(m\) larger than all Jordan block sizes. Indeed the estimates \(\|B^j|_{E_\lambda}\|\le C(1+j)^m e^{\lambda j}\) for finite exponents give the required bounds through time \(N+C'\) with a fixed sufficiently large \(C'\) and small \(c_0\). The nilpotent block vanishes after finitely many steps. The remaining tail is controlled by the diameter of \(X\). This yields the reverse volume estimate up to a polynomial in \(1+N\). The first bound implies the Hausdorff lower bound by summing volumes over arbitrary small covers, the second gives the upper box bound by disjoint-ball packing. This proves (1).

**Local slicing lemma.** More generally let \(S\) be any \(B\)-invariant Lie subalgebra with invariant vector-space complement \(F\) on which \(B\) is invertible. For *any* compatible metric \(\rho\) at cap \(e^a\),
\[
        \dim_H(X,\rho)\ge \dim S+a^{-1}\log|\det(B|_F)|.
 \tag{3}
\]
Here and below the determinant means that of the restriction. If the determinant has modulus at most one the claim follows already from topological dimension.

Take a small closed product box in the coordinates \(x_0\exp u\exp w\), \(u\in F,w\in S\), and project to \(u\) by \(p\). Work inside a slightly larger chart. The projection is constant on small right multiplications by \(\exp S\), by the local subgroup property. If \(y,z\) lie in the box and \(\rho(y,z)\le r\), their orbit distances in \(d\) stay small through time \(n=\lfloor a^{-1}\log(\delta/r)\rfloor\), for fixed small \(\delta>0\) by uniform continuity. Write
\[
             z=y\exp v\exp w,\qquad v\in F,\quad w\in S .
\]
These relative coordinates are uniformly small. At step \(j\le n\) the corresponding coordinates are \((B^jv,B^jw)\), by the same one-step chart argument. Hence \(v\in (B|_F)^{-n}\mathbb B_C\), and
\[
                         p(z)=p(y\exp v).
\]
The last map of \(v\) has a uniform Lipschitz bound on a fixed small coordinate ball. Each compact subset \(U\) of the box of \(\rho\)-diameter \(r\) therefore satisfies
\[
             |p(U)|\le C |\det(B|_F)|^{-n}.
\]
No global quotient by \(S\), closed subgroup or rationality condition is involved.

Every fiber cube of dimension \(k=\dim S\) has uniform positive \(k\)-content. In the whole box take the minimum \(b>0\) of the distances in \(\rho\) between corresponding pairs of opposite slow faces. The clipped distances to the negative faces give a 1-Lipschitz map onto \([0,b]^k\) on each fiber, using the maximum norm and the multidimensional intermediate value theorem. For \(k=0\) each nonempty set has cost one. Integrate the resulting fiber lower bound over the \(u\)-box. Every sufficiently fine compact cover satisfies
\[
       0<c\le\sum_U (\operatorname{diam}_\rho U)^k|p(U)|
       \le C\sum_U(\operatorname{diam}_\rho U)^{k+a^{-1}\log|\det(B|_F)|}.
\]
Arbitrary covering sets can first be closed and intersected with the box. This proves (3) and then (2) by choosing all slow directions.

**Two-sided extension.** Suppose \(T\) is an affine automorphism and impose simultaneous caps \(e^{a_+}, e^{a_-}\) on \(T,T^{-1}\). If the spectral space for \([-a_-,a_+]\) is a Lie subalgebra, the minimum is
\[
     \sum_i\max(1,\lambda_i/a_+,-\lambda_i/a_-).
 \tag{4}
\]
Take the maximum of the two discounted metrics. The volume estimate above now uses displacement bounds at both endpoints of the time window. The same local projection argument controls \(v\) in the positive and negative fast summands respectively by the forward and backward ellipsoids. Their volume factors multiply. This also proves the discounted dimension in (4) without the subalgebra assumption.

**Example.** For the irreducible cat automorphism with characteristic polynomial \(t^2-3t+1\), let \(L=\log((3+\sqrt5)/2)\). The forward optimum is \(1+\max(1,L/a)\), so the entropy bound alone misses one full dimension at small caps. For the square of the phase space, a four-torus with two copies of this automorphism, the forward optimum is \(2+2\max(1,L/a)\). There is no need to mark any factors to read this function from the dynamics.

## 2. When the slow plane fails to integrate

On the real Heisenberg group with law
\[
  (x,y,z)(u,v,w)=(x+u,y+v,z+w+\tfrac12(xv-yu))
\]
use the lattice \(x,y\in\mathbb Z,z\in\tfrac12\mathbb Z\). For integers \(2\le p\le q\) set
\[
 T(x,y,z)=(px,qy,pqz),\quad b=\log p,\quad c=\log q,\quad s=b+c.
\]
This defines an expanding local diffeomorphism on the compact left quotient. The horizontal directions form the kernel of \(dz-\tfrac12(x\,dy-y\,dx)\). Their bracket generates the center. The discounted cost is
\[
                Q_{\rm disc}(a)=\max(a,b)+\max(a,c)+\max(a,s).
\]

**Theorem P2 (using the [cap principle](caps.md)).** The intrinsic optimum is
\[
             \boxed{Q_T(a)=\max(2s,\ a+c+s,\ 3a).}
 \tag{5}
\]
This is strictly below \(Q_{\rm disc}\) throughout \(c<a<s\). The two breakpoints are \(b\) and \(c+b/2\). The slopes jump directly from one to three, and the second breakpoint need not be any logarithmic eigenvalue. When \(p=q\), the optimal cost is \(3a\) from \(3b/2\) onward, whereas the smooth discounted metric needs \(2b\).

For the lower bound take respectively \(S=0\), the \(x\)-axis, and the full Lie algebra in (3). For the upper bound we use only this implication of the cap principle for closed three-manifolds with a local diffeomorphism. If on small coordinate cubes every continuous map to \(\mathbb R^k\) admits arbitrarily small uniform perturbations with zero set of Bowen entropy at most \(H_k\), and \(H_0=h_{\rm top}(T)\), the intrinsic cost is at most \(\max_{0\le k\le3}(ka+H_k)\). This local test also handles independently perturbed time slots. On patches with injective time maps use Tietze extensions of the perturbations and intersect the dense open finite Bowen-cover conditions as in [caps](caps.md).

We will prove the sufficient estimates
\[
                   H_0=2s,\qquad H_1\le c+s,\qquad H_2\le c,\qquad H_3\le0 .
 \tag{6}
\]
Then \(2a+c\) lies strictly below the average of \(a+c+s\) and \(3a\). On \(c<a<s\) the discounted cost \(2a+s\) strictly exceeds both \(a+c+s\) and \(3a\), and \(a+c+s>2s\). Outside this interval the costs agree.

### Entropies of the slices

The radius-\(\epsilon\) length-\(n\) Bowen balls contain and are contained in translates of boxes with side lengths comparable, for fixed small \(\epsilon\), to
\[
                   (e^{-bn},e^{-cn},e^{-sn}).
\]
This follows from the displacement proof of (1), using the diagonal derivative. Their volumes are comparable to \(e^{-2sn}\), and their ordinary diameters are \(O(e^{-bn})\). Covering and packing give \(H_0=2s\). For \(k=1,3\), approximate the functions on a finite triangulation in a chart by piecewise affine maps with generic vertex values. For \(k=3\) the zero set is finite. For \(k=1\) it lies in finitely many planar polygons. A maximal Bowen-separated subset of these polygons has disjoint half-radius Bowen balls lying in an ordinary \(O(e^{-bn})\) neighborhood of the polygons. This neighborhood has volume \(O(e^{-bn})\), giving at most \(O(e^{(2s-b)n})\) points as required since \(2s-b=c+s\). These estimates hold even for upper capacity entropy, the limsup exponential rate of the number of fixed-radius Bowen balls as the radius goes to zero.

For \(k=2\) a *horizontal* segment has the form \(g\exp(tV)\) with \(V\) horizontal at the identity. Its image under \(T^j\) has length at most \(C e^{cj}\) in a left invariant smooth metric. Dividing its parameter interval into \(O_\epsilon(e^{cn})\) equal pieces controls every iterate through time \(n\). A finite union of horizontal segments therefore costs at most \(c\). The next lemma shows it suffices.


### Horizontal zero-set lemma

Every continuous \(f:K\to\mathbb R^2\) on a closed coordinate cube in the Heisenberg group admits arbitrarily small uniform perturbations whose zero set is contained in a finite union of horizontal segments.

**Proof.** Subdivide into small cubes and triangulate compatibly. Approximate \(f\) by a piecewise affine \(F\) with generic vertex values. On every cube face the zeros are finitely many simple punctures in triangle interiors, avoiding the edges and the face's characteristic points where the horizontal plane is tangent. These conditions follow by avoiding finitely many proper algebraic degeneracies. In the displayed symmetric coordinates a vertical face has no characteristic point and a horizontal one has at most one.

Leave \(F\) on all cube boundaries and on all cubes with no zeros. On each remaining cube \(C\), the norm of \(F\) is uniformly small by the mesh and approximation choices. Its boundary punctures have signs \(\pm1\) given by their local winding numbers with boundary orientation. The sum is zero since the oriented small circles about all punctures sum to zero in homology. Pair opposite signs.

Join each pair by a finite horizontal polygon inside the cube except for its endpoints, entering the faces transversely. Indeed start with short inward horizontal segments, possible by noncharacteristicity. In the open cube the points reachable from any one point by finite horizontal polygons form an open equivalence class. Left translations of short horizontal \(x,y\) steps achieve nearby \(x,y\) coordinates, then a small rectangular commutator changes \(z\) by the signed rectangle area. The steps stay arbitrarily close as the desired adjustment tends to zero. Connectedness proves the claim. Different paths may meet. Call their union \(A\).

Here is a phase extension requiring no disjointness assumption. Close each oriented path by exterior polygonal segments, continuing the end segments straight across the boundary first. For any resulting polygonal loop \(\gamma\) in \(\mathbb R^3\) there is a continuous map \(P_\gamma:\mathbb R^3\setminus\gamma\to S^1\) of meridian degree one, up to orientation, along isolated simple edges. For completeness take a triangular cone from a generic apex to \(\gamma\). Sum the signed solid angles of its oriented triangles at the observation point, divide by two and exponentiate with the factor \(i\). Off these triangles the formula is continuous. Two cones give the same value wherever both formulas are defined. Their difference is the sum of boundaries of tetrahedra with the two apices and each successive edge as vertices, by cancellation of internal faces. A tetrahedral boundary has signed solid angle zero outside and \(\pm4\pi\) inside, by radial projection. Identities initially off all faces extend by continuity wherever both expressions are defined. At each point off \(\gamma\) choose an apex whose triangles miss that point, giving a continuous local definition. Finally a small transverse meridian circle about a simple point of an edge crosses one incident cone triangle once and no others for a generic apex. The triangle's signed solid angle jumps by \(\pm4\pi\) on crossing its interior, since the two one-sided radial projections tend to opposite hemispheres. The resulting phase has degree \(\pm1\), reversed by reversing the loop. This applies at the boundary punctures because the straight continuations put them in simple edge interiors.

Multiply the phases on \(C\setminus A\), choosing orientations to match the signs at each pair. The two degrees at a pair are opposite by the punctured sphere relation. On the punctured boundary the quotient of \(F/|F|\) by this product has degree zero about every puncture, so has a continuous real argument. Indeed the puncture loops generate the fundamental group and lifting along paths is independent of path. Extend the argument by the real-valued Tietze theorem from the relatively closed punctured boundary to \(C\setminus A\). Exponentiating and multiplying by the product gives a phase with the required boundary values. This works with no punctures and an empty product as well.

Extend the prescribed small modulus \(|F|\) on \(\partial C\) and zero on \(A\) by bounded nonnegative Tietze extension, then add a small multiple of distance to \(A\cup\partial C\). This makes it positive off \(A\). Multiply by the phase and declare the result zero on \(A\). The resulting extension is continuous and uniformly small on every modified cube. Taking the mesh, initial approximation error and added modulus sufficiently small proves the lemma. All constructions agree on common faces. \(\square\)

The bracket allows a horizontal polygon to reach any nearby central displacement at additional length cost. The number of pieces needed at each fixed approximation is finite independently of the subsequent Bowen horizon. No uniform bound on total length across successive approximations is required. The line-subgroup bound in (3) records the surviving obstruction.



**A hidden intercept.** In fact all the bounds (6) are equalities for the robust entropies of [C1](caps.md). To force \(H_2\ge c\), prescribe two time-zero measurements equal to \(x,z\) in a small centered box and extend to the whole space. Under small uniform perturbations their common zeros still project onto the full \(y\)-interval by the face argument. Every sufficiently small radius length-\(n\) Bowen ball intersecting this box has \(y\)-projection there of length \(O(e^{-cn})\) by the displacement estimate. Summation over arbitrary variable-length covers proves the lower bound. For \(H_1\ge c+s\) use the single slow coordinate of the product chart in (3) with \(S\) the \(x\)-axis. The same face test forces the whole transverse rectangle, and the projection estimate there has area \(O(e^{-(c+s)n})\) for length-\(n\) Bowen balls. Finally three coordinates force a nonempty zero set. Hence the entropy \(H_2=c\) is genuine, although its affine term never maximizes (C2). The inverse Legendre envelope at index two gives \(\inf_{a>0}(Q_T(a)-2a)=c+b/2>H_2\). This demonstrates a strict gap beyond the product setting.
