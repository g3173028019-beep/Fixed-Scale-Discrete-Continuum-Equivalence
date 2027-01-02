# Quantization of volume at a singleton observation

Take the unweighted smooth heat models of [HD](heat-return.md) with probability volume. Assume equality of all measured word laws at a fixed positive step, equivalently with all positive gaps on the smooth sides in common sampling units. Write \(F:M\to\mathbb R^l\) and \(G:N\to\mathbb R^l\) for the measured tuples. The manifolds are closed and connected. The next argument needs only continuous tuples. Their compact images agree by full support.

**Theorem HV.** Suppose both manifolds have dimension \(d\) and \(F^{-1}(u)=\{x\}\). Then the volume ratio
\[
                         r=\frac{\operatorname{vol}N}
                                  {\operatorname{vol}M}
\]
is a positive integer. In the \(N\) model, normalized continuous nonnegative observation weights supported on balls shrinking to \(u\) converge weakly to the uniform measure on a unique \(r\)-point subset of \(G^{-1}(u)\), independent of the chosen weights. If \(G\) is Lipschitz and \(F\) has a local lower Lipschitz bound at \(x\), this subset is the entire fiber. The same holds if a scalar linear combination of \(F\) attains its unique maximum at \(x\) with negative definite Hessian, with smooth \(F,G\), and \(u=F(x)\). In this last case every corresponding maximum on \(N\) is nondegenerate, and their negative Hessian determinants agree with the one on \(M\).

In particular the least-volume question has an integer gap, even if the singleton occurs at one exceptional measured value. Dimension minimality here already follows from HD.

## 1. Two returns and three returns

Choose continuous nonnegative weights normalized against the common image law and supported in shrinking balls about \(u\). Their lifts converge to \(\delta_x\) on \(M\). On \(N\) take any weak subsequential limit \(\sigma\). It is a probability supported on the fiber. For two and three test positions with common successive gap \(t>0\), the limiting correlations on \(M\) equal \(K^M_t(x,x)\) and its square. Equality on \(N\) follows by the continuation and coalescence argument of HD for two or three blocks. At each fixed time the product of kernels is continuous, so the limits can be taken before varying time.

Normalize each transition by \((4\pi t)^{d/2}/\operatorname{vol}N\). The normalized \(N\) kernel is uniformly bounded as \(t\downarrow0\) and tends to the indicator of the diagonal. Thus on writing \(p(y)=\sigma\{y\}\), the two tests give
\[
             \int p(y)\,d\sigma(y)=1/r,\qquad
             \int p(y)^2\,d\sigma(y)=1/r^2 .
\]
The second formula measures the full triple diagonal. Hence \(p=1/r\) almost surely. No diffuse part can remain, and all atoms have the same mass. This proves integrality. For two possible limits cross-test their weight sequences at two positions. Their atomic inner product is also \(1/r\), forcing identical supports. This proves convergence and uniqueness.

## 2. When no points are missed

For the Lipschitz assertion suppose \(|F(z)-u|\ge c\,d_M(z,x)\) near \(x\). The preimage of a ball of radius \(\delta\) has probability \(O(\delta^d)\) by compactness and uniqueness. For every point of the competitor fiber the preimage of the half ball contains a metric ball of radius \(c'\delta\). Choose a bump equal to one on the half ball and normalize. Each fixed fiber point then receives a fixed positive limiting mass in every closed neighborhood, hence is one of the atoms.

For the smooth scalar maximum use that scalar alone. Write \(a\) for its top value. The upper tail in the first model has mass asymptotic to
\[
          \frac{\operatorname{vol}(\mathbb B^d)(2\delta)^{d/2}}
               {\operatorname{vol}(M)\sqrt{\det B_x}},
        \quad B_x=-\nabla^2 F_{\rm scalar}(x),
\]
for values above \(a-\delta\). This follows by rescaling normal coordinates by \(\sqrt\delta\). In the competitor the scalar has zero gradient at any maximum, so its half-tail contains a ball of radius \(c'\sqrt\delta\) about that point. The previous argument applies. The scalar fiber is the tuple fiber because the scalar maximum has just one tuple value on the common image.

A semidefinite but singular negative Hessian at a maximum would give infinite lower limit for its tail volume divided by \(\delta^{d/2}\). Indeed on each fixed rescaled ball Fatou gives at least the volume of the open unit sublevel of the limiting quadratic there. This volume diverges as the ball grows. Thus each of the \(r\) maxima is nondegenerate. For a fixed bump profile at the top rescaled by \(\delta\), relative masses of the maxima tend to weights proportional to \((\det B_y)^{-1/2}\). They must be equal by §1. The common tail law and volume ratio now give \(\det B_y=\det B_x\). This proves HV. \(\square\)

## 3. A statewise heat identity and sharpness

For the \(r\) selected points \(y_i\), put
\[
              b_i(t)=\frac1r\sum_{j=1}^r K^N_t(y_i,y_j).
\]
The two-position test before taking the short-time limit gives the mean of the \(b_i\)'s equal to \(K^M_t(x,x)\). The three-position test gives their mean square equal to its square by kernel symmetry. Hence \(b_i(t)=K^M_t(x,x)\) for every \(i,t\). More generally take any second singleton of the first tuple, with its own \(r\) selected lifts in the second. Using it at both outer positions of the triple proves the identical row-sum formula for the rectangular cross-kernel. Thus the minimal distances from each lifted point to the other selected set equal the distance downstairs by [Varadhan's formula](https://www.math.uni-bielefeld.de/~grigor/cornell-lect.pdf#page=6) and a finite sum. The diagonal local heat coefficients of every selected point agree individually with those of \(x\), since the other finitely many off-diagonal terms are negligible to all orders.

Every positive integer is realized. Take a flat torus with an embedding tuple of first sines and cosines, or just a positive weighted sum of cosines having a unique nondegenerate maximum. Use an index-\(r\) sublattice and pull the observation back under the resulting connected Riemannian cover. Heat and multiplication preserve the pulled-back functions, normalized volume projects to normalized volume, and every stationary word agrees. The extra volume is exactly the degree.


## 4. A dense singleton set gives a finite covering

There is a global converse when singleton points are dense in \(M\). No initial assignment of states and no differentiability of the tuple is needed. In this case every same-dimensional smooth realization \(N\) is a connected \(r\)-sheeted Riemannian cover of \(M\), with the given tuple pulled back. Conversely any such cover gives the same stationary law.

To prove this, let \(A\) be the dense set of singleton points. It is Borel since fibers of diameter at least \(1/j\) form a compact exceptional set of values for each \(j\). For \(x\in A\) write \(\sigma_x\) for its uniform selected measure on \(N\). As \(x_n\to x\) in \(M\) with \(x_n\in A\), take any weak limit of these probabilities. Passing to the limit in the two- and three-position identities of §1 gives the same diagonal identities at \(x\), whether or not \(x\in A\). The cross identities give uniqueness also across two approximating sequences. Thus the assignment extends continuously to all \(M\), always with \(r\) distinct equal atoms, supported on the corresponding fiber by continuity. Equivalently its support sets \(Y_x\) vary continuously in Hausdorff distance, with locally continuous individual sheets obtained by disjoint balls about the \(r\) points. The row-sum identities of §3 persist, so
\[
              \operatorname{dist}_N(y,Y_z)=d_M(x,z)
                       \qquad(y\in Y_x,\ x,z\in M).
\]
This also proves disjointness for distinct \(x,z\). Near each fixed \(x\), two nearby values have their nearest pairs on corresponding sheets by the local separation. Each sheet is thus an isometric embedding of an open ball into \(N\), with open image by invariance of domain. The union of all sheets is nonempty, open and compact by continuity, so it equals connected \(N\). Sending \(Y_x\) to \(x\) defines the covering with the stated metric and tuple. The converse is the heat pullback argument in §3.

## 5. Arbitrary competitor dimension

**Theorem HS.** Assume the singleton-fiber points of \(F\) are dense. The dimension of \(N\) can now be arbitrary. The stationary word laws coincide at one fixed positive tick if and only if there exists a smooth Riemannian submersion
\[
                 \pi:N\longrightarrow M
\]
with minimal fibers and \(G=F\circ\pi\). Such a map is unique. The assertion uses ordinary probability volume and unweighted Laplacians in common sampling units. Continuity of the observation tuples suffices. Neither a spectral-band assumption nor an injective observation almost everywhere is needed. In particular the finite covering conclusion above is the equal-dimension case.

**Proof.** By §1 and HD we know all two-time joint distributions of the real tuples at every positive gap. In fact these alone suffice. Write \(P_t^M,P_t^N\) for heat. On linear spans the rule
\[
           J(P_t^M f(F))=P_t^N f(G),\qquad
                      f\text{ continuous},\quad t\ge0
\]
preserves inner products. They are computed by adding two heat times, with zero time obtained by continuity. It is thus well-defined and extends to an isometry of the closures, intertwining the semigroups.

At each singleton point \(x\in M\), normalized nonnegative bumps at \(F(x)\) after any fixed positive heat time converge uniformly to \(K^M_t(x,\cdot)\), by compactness and continuity. Thus the closed domain contains these kernel sections, and their images are nonnegative in \(L^2(N)\). Density gives this at every \(x\) for the fixed time. Their span is dense even for one \(t>0\), since a vector orthogonal to all sections has zero heat and hence vanishes. Further, every nonnegative continuous \(u\) has \(J P_t^M u\ge0\), by integrating the sections with weights \(u(x)\,d\mu(x)\). Sending \(t\) to zero proves positivity of \(J\). Also \(J1=1\).

For continuous real \(u\), positivity gives \(\|Ju\|_\infty\le\|u\|_\infty\). Apply it to \((u-a)^2\) for countably many rational \(a\) to deduce \(J(u^2)\ge(Ju)^2\) almost everywhere. The two integrals agree by the isometry and \(J1=1\). Thus equality holds, and polarization gives multiplicativity. Moreover \(Ju\) has a continuous representative by uniform approximation with \(JP_t^M u=P_t^N Ju\). All these identities therefore hold everywhere. The resulting unital homomorphism \(C(M)\to C(N)\) is pullback by a continuous map \(\pi:N\to M\). Indeed for any evaluation on \(N\), functions in the kernel of the composed character have a common zero by compactness and the sum-of-squares argument, and that zero is unique by separation. The map preserves probability by the unit identity, hence is surjective, and \(F\circ\pi=G\).

Heat intertwining sends every smooth function to a smooth function. One way to see this is to use intertwining on the domains of every generator power and elliptic regularity on the closed manifolds. Applying this to smooth local coordinates times cutoffs gives smoothness of \(\pi\). The product formula for the Laplacian gives
\[
              \Gamma_N(u\circ\pi,v\circ\pi)=\Gamma_M(u,v)\circ\pi
\]
for all smooth functions. Differentials of smooth functions span each cotangent space, so \(d\pi^*\) is isometric. In an orthonormal horizontal and vertical frame the trace of the Hessian of \(u\circ\pi\) is the base Laplacian plus the negative derivative of \(u\) along the projected trace of the second fundamental form of the fiber. The horizontal identity follows by the Koszul formula on basic horizontal lifts. In a vertical direction the first derivative vanishes identically. Thus Laplace intertwining forces this trace to vanish, which says precisely that the fibers are minimal.

Conversely a Riemannian submersion with minimal fibers has exactly this Laplace intertwining, hence intertwines heat by uniqueness. The pushforward of the stationary probability is stationary on the connected base, hence equals probability volume there. Pullback also intertwines all mark multiplications, so every word agrees. Any two such maps have identical pullbacks on the dense span used to construct \(J\), hence agree everywhere by continuity. This proves HS. \(\square\)

**An intrinsic weakening.** The same argument works if the cone of nonnegative measured weights on \(M\), normalized to have integral one, has every point mass in its weak closure. It is enough to have this for a dense set, since the closure is closed. Conversely this condition is not needed for every possible identification theorem. For smooth marks the gradient-generated observables can be used in place of the original tuple when their full mixed word data are recovered by the double commutator and coalescence argument. For HS the only required bridge to the competitor is the two-time joint law of the chosen observables.

This proof gives a dimension-free version of the rigidity part of HV. Its mechanism is positivity forced by a dense family of kernel sections. The integer coefficient for **one** singleton in §1 needs no such density and does not follow from that mechanism.
