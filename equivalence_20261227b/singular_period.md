# A dimension formula from the cohomology of opposite faces

This extends [the smooth simplex proof](singular_smooth.md) to arbitrary integer \(p_0,\ldots,p_s\ge2,\ s\ge2\). Set
\[
      N=\sum_i p_i,\qquad m=\min_i p_i,\qquad
      b=\gcd(4,p_0,\ldots,p_s),\qquad
      b_2=2^{\min_i v_2(p_i)}.
\]
Here \(v_2\) is the exponent of two in an integer. Work with the complete affine first band and the metric convention of [DS](singular_simplex.md). All lower bounds here already follow from its differential identities.

**Theorem DSP.** Except possibly for the equal triples \((m,m,m)\) with \(16\mid m\), the least smooth dimension is
\[
              D_{\min}=
                 \begin{cases}
                   16,&(p_0,p_1,p_2)=(8,8,8),\ s=2,\\
                   N-b,&\text{otherwise}.
                 \end{cases}                                   \tag{1}
\]
For the indicated remaining family,
\[
                          3m-b_2/2\le D_{\min}\le 3m-4.         \tag{2}
\]
The [triangle criterion](singular_triangle.md) gives an exact necessary and sufficient topological test in each undecided integer dimension, without a heat or metric completion. This still leaves the numerical evaluation of those tests open. For every list the least Euclidean placement dimension is \(s+1\), independently of (1)–(2).

For example \(D_{\min}(6,6,6)=16\), \(D_{\min}(8,8,8)=16\), \(D_{\min}(8,8,16)=28\) and \(D_{\min}(8,8,8,8)=28\). The last two exclude an eight-dimensional saving despite the common factor eight. In contrast, the three equal eights admit that saving.

## Strong periodicity for every face

Write \(c=N-D\) for a candidate dimension saving. Only \(c\ge2\) needs a lower-bound argument, and (2) of [the smooth proof](singular_smooth.md) gives \(c\le m\). Fix any index \(i\), and write
\[
       p=p_i,\quad r=N-p,\quad A_i=\{X_i=0\},\quad B_i=\{X_i=1\}.
\]
Their dimensions are \(r-c\) and \(p-c\). Both are connected. Indeed the regular region is connected by removing two submanifolds of codimension at least two from a connected manifold. It retracts to a normal sphere bundle about either end by the radial flow, hence each base is connected. The same flow retracts \(M\setminus B_i\) onto \(A_i\) and \(M\setminus A_i\) onto \(B_i\), using the smooth tubular collars to include the retained end. For example one can first compress the regular radial interval into a short tubular collar while fixing a shorter collar, then retract the tube.

Use coefficients in \(\mathbb F_2\). The pair \((M,M\setminus A_i)\) gives by excision and Thom isomorphism
\[
                H^u(M,M\setminus A_i)\cong H^{u-p}(A_i).
\]
The complementary formula for \(B_i\) uses a shift by \(r\). The long exact sequence therefore gives
\[
     H^u(M)\cong H^u(B_i)\ (u\le p-2),\qquad
     H^u(M)\cong H^u(A_i)\ (u\le r-2).
\]
In particular \(H^u(M)=0\) if \(p-c<u\le p-2\). Also \(H^{p-1}(M)\) injects into \(H^{p-1}(B_i)=0\). For \(u\ge p\) the map \(H^u(M,M\setminus A_i)\to H^u(M)\) is an isomorphism because both \(H^{u-1}(B_i)\) and \(H^u(B_i)\) vanish. Put \(x_i\in H^p(M)\) equal to the image of the Thom class of \(A_i\). The module property of Thom isomorphism now gives
\[
 \begin{gathered}
              H^u(M)=0\quad(p_i-c<u<p_i),\\
       \smile x_i:H^v(M)\overset{\cong}{\longrightarrow}
                  H^{v+p_i}(M)\qquad (0\le v\le D-p_i).
 \end{gathered}                                                  \tag{3}
\]
Indeed restrict to \(A_i\) in degree \(v\le r-c\le r-2\), apply Thom, then forget the relative condition. Thus \(H^{p_i}(M)\) is nonzero and one-dimensional. Every face supplies an actual multiplicative period, including the endpoint isomorphisms. This is stronger than a periodic list of Betti numbers.

## Why a power of two divides every parameter

Let \(q\) be the least positive degree of a nonzero class \(z\) inducing the isomorphisms in (3) through dimension \(D\). It exists with \(q\le m\). Since \(N\ge3m\) and \(c\le m\), one has \(D\ge2m\). [Kennard, Proposition 6 in the preprint](https://arxiv.org/pdf/1203.3808#page=4) gives that \(q\) is a power of two. To check the endpoint convention, the cited result imposes surjectivity below the final degree and injectivity above degree zero. For a nonzero class on a connected closed manifold over \(\mathbb F_2\), the missing end conditions follow from the unit and Poincaré duality. Thus minimality agrees. No assumption on simple connectivity or curvature is used in that proposition.

For every \(i\), divide \(p_i=aq+h\) with \(0\le h<q\). Periodicity gives \(x_i=z^a y\) for \(y\in H^h(M)\). If \(h>0\), multiplication by \(y\) is an isomorphism through input degree \(D-p_i\), since it is followed there by a product of \(a\) isomorphisms to give multiplication by \(x_i\). Now \(D-p_i=\sum_{j\ne i}p_j-c\ge m\ge q\). In any higher input degree \(v\le D-h\), commute multiplication by \(y\) with that by \(z\) and use the isomorphisms shifting degrees \(v-q\) and \(v-q+h\) by \(q\). This extends the isomorphism for \(y\) by induction, contradicting minimality. Hence \(q\mid p_i\) for every index, even if a particular \(p_i\) exceeds \(D/2\).

If \(q<m\), the power \(z^{m/q-1}\) is nonzero in degree \(m-q\). Applying the gap in (3) for the smallest parameter gives \(c\le q\). For \(q=m\) this was the corner inequality. We have proved
\[
                          c\le q\le b_2.                        \tag{4}
\]
In particular this already proves the sharp lower bound \(N-b\) unless all entries are divisible by eight.

## The four-periodicity obstruction and the unique shape of the exception

Assume \(c>4\). Choose \(i\) of minimum parameter \(m\), and \(r=N-m\). The inclusion \(A_i\to M\) is \((r-1)\)-connected. A relative disk of dimension at most \(r-1\) can be perturbed away from \(B_i\) by transversality, then retracted to \(A_i\) by the complementary deformation retraction. In particular this inclusion is \(\dim A_i\)-connected since \(\dim A_i=r-c\), and induces an isomorphism on fundamental groups.

Pass if necessary to a connected finite cover orienting \(M\) and \(A_i\) simultaneously. Indeed intersect the kernel of the orientation character of \(M\) with the kernel of the character transported from \(A_i\) by this fundamental group isomorphism. The preimage of \(A_i\) is connected, the retractions lift, and the upper connectivity persists by the same transversality argument. In this cover the normal bundle of \(A_i\) is oriented. Thus the calculation with \((M,M\setminus A_i)\) applies over \(\mathbb Q\) as well, giving in particular
\[
                    H^{m-4}(M;\mathbb Q)=0,\qquad
                    H^m(M;\mathbb Q)\ne0                         \tag{5}
\]
on the cover. The preimage of \(B_i\) need only have dimension \(m-c\) for these assertions.

If \(D\ge3m\), [Nienhaus, Theorem B, second case](https://arxiv.org/pdf/2211.13151#page=5) gives rational four-periodicity of this cover. Its hypotheses here are the closed orientable ambient manifold, orientable submanifold with \(\dim A_i\)-connected inclusion and codimension \(m\le D/3\). No assumption of positive curvature, complex normal bundle or simple connectivity is required in that case. Surjectivity of multiplication from degree \(m-4\) to \(m\) contradicts (5). Thus \(D<3m\).

There can only be three parameters, since \(N\ge4m\) would imply \(D\ge3m\). Write them as \(m,m+a,m+b'\) with \(a,b'\ge0\). Then \(a+b'<c\). If \(a>0\), degree \(m\) is in the vanishing gap in (3) for \(m+a\), contradicting the nonzero class of degree \(m\). The same argument gives \(b'=0\). Thus any saving exceeding four requires an equal triple, and (4) requires \(8\mid m\).

## A gap larger than half the minimum period

Continue with an equal triple and \(c>4\), so \(q\ge8\). We prove that \(c>q/2\) forces \(q=m=8\). All cohomology in this argument has coefficients in \(\mathbb F_2\). Only the conditional secondary-operation identities recorded below are used, without an infinite-periodicity assumption.

Since \(q\mid m\), shifting the vanishing gap in (3) down by multiples of \(q\) gives
\[
            H^h(M)=0\qquad (q-c<h<q).
\]
It repeats in degrees shifted by \(q\) whenever within the dimension. In particular \(\mathrm{Sq}^h z=0\) for \(q/2\le h<q\), since these classes have degree \(q+h\).

For \(1\le h<q/2\), write \(\mathrm{Sq}^h z=z w_h\) using periodicity. Induct in increasing \(h\). Use the [Adem relation](https://arxiv.org/pdf/1203.3808#page=4) for \(\mathrm{Sq}^{2h}\mathrm{Sq}^{q-h}z\), valid since \(2h<2(q-h)\). The left side is zero by the upper-half vanishing. The right side is a sum over \(0\le j\le h\) of scalar multiples of \(\mathrm{Sq}^{q+h-j}\mathrm{Sq}^j z\). The term \(j=0\) vanishes by instability, and terms \(0<j<h\) vanish by induction. The coefficient at \(j=h\) is \(\binom{q-2h-1}{0}=1\). Hence
\[
                 0=\mathrm{Sq}^q\mathrm{Sq}^h z
                         =\mathrm{Sq}^q(z w_h)=z^2 w_h .
\]
Indeed in the Cartan sum any positive square on \(w_h\) has index at most \(h\) and leaves a square on \(z\) of index strictly between \(q/2\) and \(q\). If \(w_h\) can be nonzero then \(h\le q-c\), so \(2q+h\le3q-c\le D\). Multiplication by \(z^2\) is injective here. Thus all positive squares below \(q\) vanish on \(z\).

For \(q\ge16\) a power of two, Adams' secondary decomposition on this kernel gives
\[
             z^2\in \sum_{\substack{a=2^j\\1\le a<q}}
                          \mathrm{Sq}^a H^{2q-a}(M).
\]
For \(q=8\), the corresponding conditional identity of Gonçalves gives
\[
             z^3\in \sum_{a=1,2,4,8}\mathrm{Sq}^a H^{24-a}(M).
\]
We use the two identities in the form stated and derived in [Harper and Kennard, Section 2, p. 4](https://arxiv.org/pdf/2412.16340#page=4). The first requires the lower power-of-two squares of the degree-\(q\) class to vanish. The second uses \(\mathrm{Sq}^1 z=\mathrm{Sq}^2 z=\mathrm{Sq}^4 z=0\) for a degree-eight class. Those hypotheses have just been checked on the finite-dimensional manifold itself.

In the first identity every group on the right vanishes, since \(a\le q/2<c\). But \(z^2\ne0\) as \(D\ge2q\). In the second identity, if \(m>8\) then \(D\ge24\), so \(z^3\ne0\). The first three input groups vanish by the same gap and the last one is spanned by \(z^2\). The Cartan formula gives \(\mathrm{Sq}^8(z^2)=(\mathrm{Sq}^4 z)^2=0\). Hence only \(q=m=8\) remains when \(c>q/2\).

Combining with (4), a saving \(c>4\) outside \((8,8,8)\) forces \(16\le q\mid m\) and \(c\le q/2\le b_2/2\). In particular the initial undecided triple is \((16,16,16)\), with \(40\le D_{\min}\le44\).

## Attainment and the octonionic triple

The round, complex and quaternionic constructions in [DS](singular_smooth.md) attain \(N-b\) on the complete band. For \((8,8,8)\), use the [triangle criterion](singular_triangle.md) with \(c=8\), so each vertex base is a point and every bundle there is \(\mathbb R^8=\mathbb O\). On a vertex angular fiber record two unit octonions \(u_{ij},u_{ik}\). The edge transition is
\[
                 u_{ji}=\overline{u_{ij}},\qquad
                 u_{jk}=\overline{u_{ij}}\,u_{ik}.               \tag{6}
\]
The first is a sphere diffeomorphism and the second an orthogonal linear map on the other variable, by multiplicativity of the norm. Starting from two entries, all entries obtained lie in the associative subalgebra generated by those two, since conjugation is a real linear combination of a scalar and the element. Thus composition around the triangle is the identity. These are the standard alternativity and norm properties of the octonions, reviewed in [Baez, The Octonions](https://math.ucr.edu/home/baez/octonions/node2.html). The triangle construction gives dimension \(24-8=16\) with the required spectral gap. The corner bound gives equality.

The strengthened upper bound on the saving and the quaternionic construction give (2) in the remaining cases. Applying an unconditional four-periodicity conclusion to a codimension greater than \(D/3\) would lose a genuine example. A general conjecture on truncated cohomological periodicity, such as [Harper and Kennard, Conjecture 6.1](https://arxiv.org/pdf/2412.16340#page=10), has not been assumed.

## Later endpoint improvements

The [vector-field obstruction VF](period_fields.md) uses the actual angular bundle transitions of DST. If \(16\mid m\), it gives
\[
                 D_{\min}\ge 3m-\min\{b_2/2,\ 2\lfloor\rho(m)/2\rfloor\},
\]
where \(\rho(m)=8a+2^b\) for \(v_2(m)=4a+b,\ 0\le b\le3\). This improves (2) whenever \(32\mid m\). The stable-normal argument in VF, Section 4, further gives \(88\le D_{\min}\le92\) at \(m=32\). At \(m=16\) the [tangent and normal comparison K8+](period_K8.md) excludes \(D=40\). It first reduces the vertex topology on a finite cover to rational homology eight-spheres. The difference in degree sixteen of the tangent and normal Pontryagin classes of a face then forces an impossible denominator for a complex \(K\)-theory product, without requiring a spin structure on the ambient manifold. Hence the refined interval at \(m=16\) is \(41\le D_{\min}\le44\).

Dimension 41 would force a [virtually infinite cyclic fundamental group](singular_ends.md), [infinite mod-two homology on each lifted vertex](singular_cyclic.md), [signature two modulo four on a transverse level](period_K9.md) and [unboundedly many torsion classes in specific degrees](singular_linking.md). These are necessary conditions. The remaining candidates can still be tested by the purely topological criterion DST.
