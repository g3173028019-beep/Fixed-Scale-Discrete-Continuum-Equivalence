# A sphere-bundle criterion for the equal triangles

For the remaining shapes in [Theorem DSP](singular_period.md) one can eliminate the unknown Laplacian and all spectral completion conditions, leaving a smooth topological question on three bundles and their identifications. The result below also constructs the eight-dimensional saving in the octonionic example.

Fix \(p_0=p_1=p_2=m\ge2\), \(2\le c\le m\), and \(D=3m-c\). Use the complete affine first band of [Theorem DS](singular_simplex.md). We normalize \(\kappa=4\) as in [the smooth proof](singular_smooth.md). Write \(S(E)\) for the unit sphere bundle of a real Euclidean vector bundle \(E\).

**Theorem DST.** A smooth realization in dimension \(D\) exists if and only if the following data exist.

1. For each vertex \(i\in\{0,1,2\}\), a connected closed smooth manifold \(B_i\) of dimension \(m-c\) and two rank-\(m\) real Euclidean bundles \(E_{ij},E_{ik}\to B_i\), where \(i,j,k\) are distinct. Put
   \[
        C_{ij}=S(E_{ij}),\qquad
        L_i=S(E_{ij})\times_{B_i}S(E_{ik}),\qquad
        \pi_{ij}:C_{ij}\longrightarrow B_i .
   \]
   A connected base of dimension zero is a point.
2. For each directed edge \(ij=01,12,20\), a diffeomorphism \(\psi_{ij}:C_{ij}\to C_{ji}\) and a smooth orthogonal vector bundle isomorphism
   \[
         \pi_{ij}^{*}E_{ik}\longrightarrow
                         \psi_{ij}^{*}(\pi_{ji}^{*}E_{jk}).       \tag{1}
   \]
   Passing to unit spheres gives a diffeomorphism \(\Phi_{ij}:L_i\to L_j\), with the two factors at each vertex understood by their indices.
3. The composite \(\Phi_{20}\Phi_{12}\Phi_{01}\) is smoothly isotopic to the identity of \(L_0\).

The condition is on the existence of these data. The record does not specify the bundles or any identifications. This is a reduction to lower-dimensional smooth topology, not a finite decision algorithm.

## Necessity

Use the metric identities and polar geometry of [the smooth proof, (1)–(4)](singular_smooth.md). Put \(r_i=\sqrt{X_i}\). The values \(r=(r_0,r_1,r_2)\) lie in the nonnegative octant \(T\) of the unit two-sphere. The interior \(T^\circ\) is a disk. Its preimage is a smooth fiber bundle over that disk by the mixed metric identity and properness over the interior. In fact it is trivial, by lifting straight paths from a center in the squared coordinates. The same local triviality by horizontal path lifting applies over the open edges within the corresponding faces.

At vertex \(i\), let \(B_i=\{X_i=1\}\). This is connected, since the regular scalar region is connected by removal of the two focal sets of codimensions \(m,2m\ge2\) and maps onto \(B_i\) by the normal projection. The normal bundle splits as \(E_{ij}\oplus E_{ik}\) by the Hessians of \(X_j,X_k\), each rank \(m\). In a sufficiently small tube there are smooth vector coordinates \(z_j,z_k\) in these two bundles in which
\[
                         X_j=|z_j|^2,\qquad X_k=|z_k|^2 .        \tag{2}
\]
Indeed replace the normal exponential coordinate \(v\) by \((\sin|v|/|v|)v\), using the limit one at zero. The polar formula gives (2), and the replacement is a diffeomorphism near zero. Thus the regular angular fiber of this chart is precisely \(L_i\).

Along the open edge \(ij\), use \(A_k=\{X_k=0\}\) and
\[
          u=r_k,\qquad t=\arctan(r_j/r_i),\qquad
          r_i=\sqrt{1-u^2}\cos t,\quad r_j=\sqrt{1-u^2}\sin t.   \tag{3}
\]
On \(A_k\) the angle \(0<t<\pi/2\) is a submersion since the other gradients are tangent and satisfy the same metric identities. On a compact subinterval joining the two vertex tubes trivialize this fibration and its rank-\(m\) normal bundle by smooth transport, using orthogonal transport on the latter. A normal exponential chart about \(A_k\) with radial variable \(u=\sin(\operatorname{distance})\) preserves \(t\). This follows because \(X_i/(1-X_k)\) and \(X_j/(1-X_k)\) are constant along the radial geodesics by the mixed gradient identities. The edge chart therefore has regular fiber the unit normal sphere bundle over a fixed \(t\)-level in \(A_k\).

At a small fixed \(t\) inside the vertex \(i\) chart, the edge level at \(u=0\) is \(C_{ij}\) by \(z_j=\sin t\,v_j,\ |v_j|=1\). The derivative in \(z_k\) of the vertex chart, projected onto the normal space of \(A_k\), identifies \(\pi_{ij}^*E_{ik}\) orthogonally with the normal bundle there. Indeed \(X_k=|z_k|^2\), and its Hessian is twice the normal projection. The same identification holds at the other end with \(C_{ji}\). Transport along the edge now gives \(\psi_{ij}\) and (1).

To check the isotopy condition, compare the two angular charts at the same small fixed \(t\) and at \(u>0\) near zero. Their transition extends smoothly to \(u=0\) on the **unit direction variables**. In the edge normal coordinates, the vector vanishes at \(u=0\), and its quotient by \(u\) is smooth by integration of its derivative. At zero this quotient is the orthogonal identification just proved, since the change in \(z_j=\sqrt{1-u^2}\sin t\,v_j\) has zero first derivative there. The base part tends to the edge-level identification. Hence the limiting map is a diffeomorphism and is isotopic to the transitions at small positive \(u\). This argument applies at both ends of each edge.

Choose a global trivialization over \(T^\circ\). In that trivialization the identifications of a fixed \(L_i\) with the regular fiber throughout its connected vertex patch vary by isotopy. The edge trivializations over the connected edge strips have the same property. Thus the interiors of these charts give transitions whose isotopy classes telescope around the three edges. The limiting transitions defining \(\Phi_{ij}\) have those same classes. Their product is isotopic to the identity, proving necessity.

## Arranging the angular densities

Suppose the three data conditions hold. Give each \(B_i\) a metric of volume one and its bundles metric connections. Use the point measure of mass one when \(m=c\). On \(C_{ij}\) let \(\sigma_{ij}\) be this base density times ordinary unit spherical area. On \(L_i\) let \(\sigma_i\) be base density times both spherical areas. These densities in orthonormal frames are globally well defined. All the \(C_{ij}\) have the same total volume, and likewise the \(L_i\). They are connected because \(m\ge2\).

Modify \(\psi_{ij}\) by isotopy to carry \(\sigma_{ij}\) to \(\sigma_{ji}\). Lift the isotopy to (1) using orthogonal parallel transport in the target bundle. The resulting \(\Phi_{ij}\) preserve the respective densities, as the final sphere map is orthogonal on each fiber. The isotopy classes have not changed. The last condition can now be implemented by a density-preserving isotopy.

For detail, the needed density adjustment is the closed-manifold case of [Moser's theorem for smooth positive densities](https://www.mat.univie.ac.at/~armin/publ/Moser-corners.pdf#page=6). The parameter dependence and the endpoint assertion follow directly. Given a reference density \(\sigma\) and another \(f\sigma\) of the same mass on a closed connected positive-dimensional manifold, solve \(\operatorname{div}_\sigma W=1-f\) linearly by the mean-zero Poisson inverse for a fixed metric of volume \(\sigma\). Flow for time \(v\in[0,1]\) with vector field \(W/(1-v+vf)\). The pulled-back interpolated density \((1-v+vf)\sigma\) is constant under this flow. This gives a correction diffeomorphism depending smoothly on any smooth external parameter by elliptic regularity and smooth dependence of the flow. It equals the identity if \(f=1\). Applying the correction to the pullback densities of a path of diffeomorphisms with density-preserving endpoints fixes its endpoints. This works also for nonorientable bases using densities.

## Filling the corners and edges

Use a collar of the boundary of the spherical triangle \(T\). Near vertex \(i\) take a small open disk-bundle neighborhood in \(E_{ij}\oplus E_{ik}\) with (2), and use \(r_i=\sqrt{1-|z_j|^2-|z_k|^2}\). Away from the vertex tubes each edge strip has coordinates (3), a point in \(C_{ij}\) and a disk vector of length \(u\) in \(\pi_{ij}^*E_{ik}\). It extends into each adjacent vertex tube. At the first end, identifying an angular point with \((v_j,v_k)\in L_i\), glue by
\[
                     z_j=\sqrt{1-u^2}\sin t\,v_j,\qquad
                     z_k=u v_k .
\]
At the other end use \(\psi_{ij}\) and (1), interchanging \(i,j\). These maps extend smoothly and invertibly over \(u=0\) since \(t\) stays away from the two vertices within a strip, and the disk-vector map is linear and orthogonal. Choose the vertex patches disjoint and each strip sufficiently thin that the strips do not meet. Explicitly one may use vertex patches with \(1-r_i^2<\delta^2\), strips with \(u<\epsilon,\ \delta/2<t<\pi/2-\delta/2\) for small \(\delta\) and \(\epsilon\ll\delta\). The regular angular charts have **constant** transitions in the base variables, with the specified \(\Phi_{ij}\) between vertex fibers.

The resulting regular bundle on an annulus just inside the boundary is the mapping torus of the composite in condition 3, times a transverse interval. This follows by cutting the annulus once and using the constant transitions successively around it. By the density-preserving isotopy, made constant near its ends by reparameterization, the bundle is trivial there with a fixed density. Use this trivialization to attach the product over the remaining interior disk. For instance an annular overlap can be obtained from small positive regular levels of \(r_0r_1r_2\), whose logarithm in squared coordinates is strictly concave and has only one critical point at the center. This construction gives a smooth connected closed manifold. Locally over the base it is given by the displayed disk bundles or by a product in the interior. Two points over different base points are separated by the base coordinates, and points over the same base point are separated in a common such chart. A finite cover by smaller closed base patches with compact preimages gives compactness. The coordinate squares are smooth throughout.

## A metric with the exact differential identities

Use the spherical metric \(g_T=\sum_i dr_i^2\) restricted to the triangle for the two horizontal directions. On the regular collar take these directions to be the base coordinate directions in the constant angular charts. We prescribe angular volume density
\[
                         w(r)\sigma_i,\qquad
                     w(r)=(r_0 r_1 r_2)^{m-1}.                 \tag{4}
\]
For \(i\) fixed near its vertex put \(v=r_j^2+r_k^2\) and
\[
           a_j=\exp\!\left(r_j^2\frac{\log\sqrt{1-v}}v\right),
      \qquad a_k=\exp\!\left(r_k^2\frac{\log\sqrt{1-v}}v\right)
\]
using the smooth extension at zero. Then \(a_j a_k=r_i\) and \(a_h=1+O(r_h^2)\) smoothly in the squared variables. Use the angular metric on \(L_i\) given by the chosen base metric and connection sphere metrics of radii \(r_j a_j,r_k a_k\). Its density is (4), even for a point base. The sum with \(g_T\) is smooth and positive across either disk origin and the vertex itself. Indeed
\[
         g_T=dr_j^2+dr_k^2+
          \frac{(r_j\,dr_j+r_k\,dr_k)^2}{1-r_j^2-r_k^2}.
\]
Each \(dr_h^2+r_h^2 g_{\rm sph,h}\) is the squared connection differential of \(z_h\). Its additional angular term is a smooth multiple of \(r_h^4 g_{\rm sph,h}\), smooth in disk coordinates since this equals \(r_h^2|Dz_h|^2-\langle z_h,Dz_h\rangle^2\). The displayed last term is also smooth.

In an edge strip the spherical metric is
\[
                      \frac{du^2}{1-u^2}+(1-u^2)\,dt^2 .
\]
Use an angular metric on the unit sphere bundle of \(\pi_{ij}^*E_{ik}\) consisting of a metric \(G(t,u^2)\) on \(C_{ij}\), a metric connection in the \(C_{ij}\) directions and sphere radius \(u a(t,u^2)\). At the ends these data are exactly the vertex data just constructed, transported by the constant angular identifications. In particular the connection at the first end is the pullback from the \(E_{ik}\)-connection, and the other uses (1). Interpolate the connections affinely and interpolate \(a\) positively in \(t\), keeping it equal to one at \(u=0\) and equal to the end expressions on the overlaps. Interpolate \(G\) by positive convex combinations and conformally normalize it to have volume
\[
                (r_i r_j)^{m-1}a(t,u^2)^{1-m}\sigma_{ij}.
\]
This is a smooth positive density in \(t,u^2\) and agrees at both ends by (4). The dimension of \(C_{ij}\) is positive, so the normalization is possible. The resulting angular volume is (4), and the disk metric is smooth at \(u=0\) by the same calculation as at the vertices, including the smooth term \(u^2du^2/(1-u^2)\).

In the interior use the density-preserving trivialization on the overlap. The collar horizontal transport preserves the fixed angular density \(\sigma\), with the factor \(w(r)\) kept separate. In the trivialization each horizontal lift of a base coordinate field has a vertical component divergence-free for \(\sigma\). Cut off those vertical components smoothly in the base to obtain product horizontal lifts on the inner disk. This preserves the divergence-free property. Extend the angular metrics by convex interpolation to any fixed positive angular metric, followed by pointwise conformal normalization to volume \(w(r)\sigma\). Declare the horizontal distribution orthogonal to the fiber metric and isometric to \(g_T\). This gives a global smooth metric.

For functions of \(r\), the gradient is the horizontal lift of the spherical gradient. Its divergence uses the density \(w\,d\operatorname{vol}_{g_T}\) on the base since the vertical part of each coordinate lift has zero angular divergence. Thus the mixed gradients and Laplacians are those for the squared block lengths on the ordinary sphere in \((\mathbb R^m)^3\), which has the same base metric and the same weight by ordinary polar coordinates in each block. In particular
\[
      \langle dX_i,dX_j\rangle=4(X_i\delta_{ij}-X_iX_j),\qquad
                       \Delta X_i=6m X_i-2m .
\]
The equations extend to the filled faces by smoothness. This proves the exact polynomial law of DS.

Finally the regular fibers are connected, their dimension is \(D-2\ge2\), and their conditional measures in each angular chart are fixed normalized densities. The angular metrics are uniformly bounded above by a fixed smooth metric on the model fiber of each such chart. This follows on the vertex and edge charts from the smooth bounded coefficients and collapsing radii, and on the remaining compact region by ordinary compactness. The Poincaré inequality for each reference metric and fixed smooth density therefore gives a common positive conditional gap, using finitely many charts. The singular set has volume zero. [Lemma DS3](singular_smooth.md) raises the nonbasic spectrum above \(6m\) without changing the polynomial action. The complete first band is then exactly the affine one, proving sufficiency. \(\square\)

For \(m=c\) the data reduce to three maps of \(S^{m-1}\times S^{m-1}\) interchanging projection roles through fiberwise linear isometries. For \(m=8\) the octonionic transitions in [DSP](singular_period.md) satisfy the relation exactly. For \(c<m\) the vertex bases can have nontrivial topology, which the criterion retains.
