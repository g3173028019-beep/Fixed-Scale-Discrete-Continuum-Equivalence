# The metric set alone can determine the dynamics and the manifold

The [angular reconstruction theorem](multiplicity.md) used an unlabeled one-step relation. Here we discard that relation as well. In the binary case the input is a single unmarked compact metric space, with no preferred point, probability, coordinates, ordering or map.

**Theorem AS.** On every closed connected positive-dimensional Riemannian manifold, take a sufficiently high finite Laplace band. For almost every smooth binary probability \(p\) in the band with \(0<p<1\), and at every sufficiently late **fixed** sampling time, the angular set (M1) has the following properties.

1. Its metric alone determines the two branches and deletion, up to interchanging the symbols. Deletion is conjugate to the full one-sided binary shift.
2. Within this class of experiments the metric determines the Riemannian manifold, the function \(p\) up to bit complement, its mean, and all the stationary word probabilities. The metric tensor is recovered in sampling units. No spectral simplicity, DCET existence or auxiliary probability measure is assumed.

The cutoff and lower bound on sampling time can depend on the manifold, and the latter also on \(p\). The class can be enlarged to the explicit conditions in Sections 2 and 4. In particular, the first conclusion holds for any smooth positive binary likelihood pair with sufficiently distinct branch images. The second conclusion compares two experiments in the indicated class. No uniqueness of the ambient manifold against arbitrary invisible extensions is intended.

## 1. A positive operator is determined by its projective image

Write \(X\) for a compact subset of the unit sphere in a real Hilbert space with dense linear span. For a positive definite bounded self-adjoint operator \(A\), meaning \(\langle Ax,x\rangle>0\) for \(x\ne0\), write \(F_A x=Ax/\|Ax\|\).

**Image lemma.** If \(A,B\) are two such operators with \(F_A X=F_B X\) and \(\langle Ax,y\rangle>0\) for every pair \(x,y\in X\), then \(B=cA\) for a positive scalar \(c\). No compact inverse estimate is needed.

Indeed \(h=F_A^{-1} F_B\) is a homeomorphism of \(X\), since both maps are continuous injections with compact domain. Define the continuous quotient
\[
                 R(x)=\frac{\langle Bx,x\rangle}{\langle Ax,x\rangle}.
\]
For \(y=hx\) write \(Bx=s Ay\), \(s>0\). Cauchy–Schwarz for the \(B\)-form gives
\[
 R(y)\ \ge\ \frac{\langle Bx,y\rangle^2}
                  {\langle Bx,x\rangle\langle Ay,y\rangle}
       =s\,\frac{\langle Ay,y\rangle}{\langle Ax,y\rangle},
 \qquad
 R(x)=s\,\frac{\langle Ax,y\rangle}{\langle Ax,x\rangle}.
\]
Thus \(R(y)>R(x)\) unless \(y=x\), by strict Cauchy–Schwarz for the \(A\)-form and positivity of the cross pairing. For a moving point the forward and backward orbit accumulation sets would therefore contain fixed points with different quotient values. To see this, \(R(h^j x)\) has limits at both ends by bounded monotonicity. Continuity implies equality of the quotient before and after applying \(h\) at every accumulation point. A fixed point satisfies \(Bx=R(x)Ax\). Fixed points with different values would be orthogonal for the \(A\)-form by self-adjointness, a contradiction. Thus every point is fixed, and the same argument makes \(R\) constant. Dense span proves the lemma.

The strict pairing hypothesis holds for the midpoint heat operators \(B_i=T^{1/2}M_{a_i}T^{1/2}\) and \(X\) of [Theorem M](multiplicity.md). The kernel \(\cos d\) constructs the Hilbert realization up to a common isometry, with span dense by Section 2 there. Consequently, **knowing the first-level pieces as subsets suffices**. On each piece the correct parametrization is forced. The lemma explains why no independent choice of a bijection between the children of different vertices survives in this problem.

## 2. Recognizing the pieces from the distances

Suppose the number \(m\ge2\) of symbols is fixed and \(Y_i=F_{B_i}X\) satisfy
\[
         \max_i\operatorname{diam}Y_i
               <\min_{i\ne j}\operatorname{dist}(Y_i,Y_j).
 \tag{AS1}
\]
Then the \(m\) sets are determined by the bare metric. For instance, connect points at distance \(<s\) for all \(s>0\), using finite chains for connectivity. In the interval between the two bounds the components are exactly the \(Y_i\). At any two scales with exactly \(m\) components the partitions coincide by nesting. The image lemma recovers each branch, up to one permutation. The disjoint partition and injectivity give deletion, and shrinking cylinders give the full shift. For \(m=2\), the partition can be recognized without a numerical scale by the unique two-component division in this filtration.

Here is a sufficient condition for (AS1) at a fixed late tick. Let \(E\) be the first positive eigenspace on the reached space, \(\lambda\) its energy, and set \(r=e^{-t\lambda}\), \(\pi_i=\int a_i\). Assume the vectors
\[
                 b_i=\Pi_E a_i/\pi_i
 \tag{AS2}
\]
are pairwise distinct. In a binary experiment this is just a nonzero projection of \(p\) on \(E\). The space reached by the likelihoods is independent of positive \(t\), since spectral calculus of any one heat step gives all energy projections.

Work on midpoint rays in the affine slice of integral one. Any such state is \(1+u\), \(u\perp1\). Its update has centered part
\[
  U_i(u)=
    \frac{T_0^{1/2} Q\,M_{a_i}(1+T_0^{1/2}u)}
         {\pi_i+\langle a_i,T_0^{1/2}u\rangle},
 \qquad Q=I-\Pi_0,\quad T_0=T|_{1^\perp},
 \tag{AS3}
\]
where \(T_0^{1/2}\) is extended by zero on constants. For a sufficiently large fixed \(C\) the ball \(\|u\|\le C\sqrt r\) maps into itself for all large \(t\), since the denominator is \(\pi_i+O(r)\) and \(\|T_0^{1/2}\|=\sqrt r\). The updates have Lipschitz constants \(O(r)\) there by subtraction of (AS3). Starting at \(u=0\) and passing to the limit places the entire attractor in this ball. Uniformly over the ball,
\[
          U_i(u)=T_0^{1/2}Q a_i/\pi_i+O(r^{3/2})
                =\sqrt r\, b_i+o(\sqrt r).
\]
The final estimate uses only isolation of the first energy above constants. Returning to unit norm and angular distance, chord length is \(2\sin(d/2)\), and unit normalization is smooth near \(1\) with differential the identity on \(1^\perp\). Thus each image has diameter \(O(r^{3/2})\), while the distances across images satisfy
\[
             d(x_i,x_j)=\sqrt r\,\|b_i-b_j\|+o(\sqrt r),
                       \qquad x_i\in Y_i,\ x_j\in Y_j .
 \tag{AS4}
\]
This proves (AS1) for every sufficiently late fixed tick. Only that tick enters the metric given to the inverse problem.

**An option without a supplied alphabet size.** Write \(D\) for the infimum of the chain scales at which the entire space is connected. For the finite configuration \(\{b_i\}\) let \(D_b\) denote the same quantity in its Euclidean metric. If \(\min_{i\ne j}\|b_i-b_j\|>D_b/2\), then at all sufficiently late ticks the components at \(D/2\) recover the pieces and hence \(m\). Indeed (AS4) and the inside diameter estimate give \(D=\sqrt r\,D_b+o(\sqrt r)\), by projecting finite chains to their indices and by lifting a spanning tree on the indices. This criterion holds for two points and for equally spaced points on a line.

On every nonconstant complete finite band there are independent positive spanning alphabets satisfying this last strict condition. In the \(b\)-dimensional centered part choose a first-energy unit vector \(f\). Give \(b+1\) vectors equally spaced distinct coefficients on \(f\), centered to sum to zero. In a basis of its orthogonal complement use as the other coefficient columns a basis of the perpendicular complement in \(\mathbb R^{b+1}\) of the constant column and the equally spaced column. Scale these extra columns by a small positive number. The centered vectors \(w_i\) still sum to zero and span the centered part with this as their only relation. Their first-energy projections satisfy the strict condition by continuity, even when the first energy is multiple. Set \(a_i=(1+\eta w_i)/(b+1)\) with \(\eta>0\) small enough for positivity. The likelihoods are independent. The choice of a suitable experiment is an input. Its geometry at one sufficiently late tick determines the number of symbols and their dynamics within this class.

Thus both the equal-marginal reconstruction and the uncalibrated horizontal-rigidity reconstruction of Theorem M apply with no relation supplied. The latter gives a metric-set invariant for exact DCET dimension at arbitrary multiplicity under the stated hypotheses of that theorem.

## 3. Removing unknown marginals without the DCET motion hypothesis

We next use a different mechanism, available when the observed smooth coordinates separate the manifold with few singularities. Use the metric tensors divided by their respective sampling times so that the tick generators are the nonnegative Laplacians in those metrics.

Suppose each of two binary experiments has (AS1). Let its probability \(p\) generate a point-separating gradient algebra by products and \(\Gamma(u,v)=\langle\nabla u,\nabla v\rangle\), and assume this algebra has full differential rank outside a finite set. We prove that isometric bare angular sets give isometric manifolds in these units, carrying the probability functions into each other up to bit complement. No prior is specified.

Identify the two branch rays by Sections 1–2. Their multipliers, after polar transport in [Theorem M, Section 4](multiplicity.md), obey
\[
      e^{-H'}=C e^{-H} C,\qquad
      p'=\frac{c_1 p}{g},\qquad
      g=c_1p+c_0(1-p),\qquad C=M_{\sqrt g}
 \tag{AS5}
\]
as operators in the common representation. The bit numbering includes the possible exchange. Here \(H,H'\) are the tick generators. The gradient lemma (M7) preserves all products and gradient products of smooth functions in the common representation. In particular \(p\) corresponds to a smooth rational function of \(p'\) and conversely, both denominators strictly positive. Take a countable tuple consisting of these two corresponding functions and their iterated products and gradient products on each side. The joint compact images agree by the multiplier norm argument after (M8). Both tuples are injective, so they define a homeomorphism \(\Phi\) of the two manifolds preserving all these values.

The full-rank assumptions imply that a largest nonzero gradient Gram determinant has the dimension of each manifold, hence these dimensions coincide. A Gram determinant of that size is nonzero at a point exactly when the same one is nonzero at the corresponding point. The exceptional sets for the common tuple therefore correspond and are finite. On their complements use any such nonsingular subtuple as local coordinates. Equality of the cometric coefficients makes \(\Phi\) a smooth local isometry there. It preserves normalized volume as a homeomorphism, since the exceptional sets have zero volume. It is also a metric isometry globally. In dimension at least two a path meeting the finite exceptional set can be replaced, at arbitrarily small extra length, by one avoiding it between regular endpoints. For example replace each passage of a minimizing geodesic through a small exceptional ball from first entry to last exit by a path of length \(O(\rho)\) on its radius-\(\rho\) boundary in normal coordinates, using disjoint balls. Apply the argument in both directions and use continuity. In dimension one the complementary arcs have lengths preserved by local isometry and endpoints matched by continuity, so both arc distances are preserved. A distance isometry is smooth here directly by using squared distances to nearby ordinary points as local coordinates. Choose nearby points along an independent set of directions inside a common normal neighborhood, and use the equality of the distance functions and their nondegenerate coordinate systems. Equivalently, at an exceptional point the chosen nearby distances have independent differentials on both sides since their mutual distances, after rescaling by their common small radius, approximate those of an orthonormal frame in normal coordinates on both sides.

It remains to remove \(g\), since an isometry of these underlying spaces alone has not yet identified the true sensor. The reached spaces are all of \(L^2\) by separation and Stone–Weierstrass, as the displayed gradient multipliers preserve the reached spaces and \(1\) is reached. Let \(\psi\) denote the second unit vector in the representation (AS5). Then \(|\psi|=1\) almost everywhere. Indeed the probability integrals of all continuous functions of the common tuple coincide by volume preservation, which says that \(|\psi|^2\,d\mu=d\mu\) by separation. Moreover \(C e^{-H} C\) has a strictly positive integral kernel and norm one, so its real unit eigenvector at one has one sign. A sign change would strictly increase its Rayleigh quotient on taking the absolute value. Hence it fixes \(1\). Writing \(c=\sqrt g\), we obtain
\[
                 e^{-H}c=c^{-1},\qquad
    \left(\int c\right)^2\le \langle c,e^{-H}c\rangle=1,
      \qquad \int c=\int c^{-1}\ge1 .
\]
The first inequality uses positivity of heat on the centered subspace, and the last is Cauchy–Schwarz. Equality forces \(c=1\). Since \(p\) is nonconstant, \(c_1=c_0=1\). This proves the uncalibrated conclusion and hence equality of all stationary word laws.

## 4. Why this covers generic single sensors on every manifold

The point-separation and uniform finite-jet interpolation of [Theorem I2](inverse.md) apply to
\[
             h_0=p,\qquad h_{j+1}=\Gamma(p,h_j).
\]
For completeness we verify the additional differential rank requirement. Take a sufficiently high band with the constant included. All needed one-point jets are onto at every point. The following arguments concern Lebesgue measure on this finite-dimensional band, restricted to the open positive sensor set.

Almost every sensor has only finitely many critical points. At a fixed point the conditions \(dp=0\) and Hessian of specified corank \(k\ge1\) have codimension \(d+k(k+1)/2\), using the ordinary symmetric matrix rank strata. Indeed in a chart with an invertible \((d-k)\)-minor the remaining symmetric Schur complement vanishes. The incidence sets over the \(d\)-dimensional manifold have dimension below the parameter dimension and project to a null set. The remaining critical points are nondegenerate, hence isolated and finite by compactness.

For a unit tangent vector \(u\) at a noncritical point, the \(2d\) equations
\[
                d h_j(u)=0,\qquad 0\le j\le2d-1
\]
have independent differentials in the sensor parameters. The first uses \(dp(u)\). For \(j\ge1\) the highest order term is
\[
        2(\nabla^{j+1}p)(u,\nabla p,\ldots,\nabla p).
\]
It is nonzero as a linear functional on the freely varied symmetric top derivative, by evaluating on a power of a covector not annihilating either vector. Lower terms use jets of order at most \(j\). The triangular structure proves the assertion. The unit tangent bundle has dimension \(2d-1\), so projection of the incidence set again has measure zero. Thus the first \(2d\) gradient coordinates immerse away from the finitely many critical points. For both incidence arguments a smooth image of lower dimension is null by a countable cover by bounded coordinate patches with bounded derivative.

By I2 the slightly longer tuple through \(h_{2d}\) separates the points for almost every sensor. Its reached space is therefore the full space. The projection of the centered sensor onto the first positive eigenspace is nonzero except on a proper linear subspace, so (AS2) and then (AS1) hold for all sufficiently late fixed times. This proves Theorem AS, including when the first eigenspace has large multiplicity.

The metric is essential to this conclusion. All these late binary spaces are abstract Cantor spaces. Even restoring the topological dynamics alone gives the same full two-shift. Here the pairwise angles force the dynamics and, under the stated separation and rank hypotheses, also the diffusion geometry and sensor.
