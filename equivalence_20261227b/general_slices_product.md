# Slicing off a normal homogeneous factor at a single heat time

28 December 2026. This applies the scalar line argument of [LS](line.tex) to a product without assuming the scalar factor has sparse multiplication, a known spectral law, generic coefficients or an a priori one-dimensional quotient.

## 1. The product theorem

Let \(X\) be a closed connected smooth manifold with normalized volume and \(f\) any nonconstant real Laplace eigenfunction on it. Only this scalar and the unit are needed on \(X\). Let \(Y\) be a compact connected normal homogeneous space with a complete finite nonconstant band. One may use the effective quotient of that band, as in [NH](../dimensions_20261227/duality_max_multiplicities.md). Write \(p\) for the dimension of that quotient and \(g_1,\ldots,g_m\) for a real orthonormal eigenbasis of its centered observed band. At one fixed positive heat time take the stationary words on \(X\times Y\) in
\[
              1,\qquad f\otimes1,\qquad 1\otimes g_1,\ldots,1\otimes g_m,
\]
at all lengths and strictly positive integer gaps. The letter lists need only be included in the observed span. Products between letters at a common instant are not required. Write \(r=p+1\). Use a reversible countable model with positive stationary masses and absolutely integrable observed words, as in LS. Write
\[
                    V(k)=\sup_x |B_k(x)|
\]
for the uniform support-ball count. The comparison need not be given a correspondence to the continuum.

**Theorem GS.** Under these hypotheses
\[
                         \lim_{k\to\infty}\frac{V(k)}{k^r}
                                                    =+\infty .
 \tag{GS1}
\]
In particular at fixed positive separation and bounded Euclidean jumps,
\[
                                n\ge p+2=r+1 .
\]
For example on \(X\times\mathbb T^3\) with a visible basis of phases on the torus, an arbitrary nonconstant scalar eigenfunction on \(X\) and those phases require at least five spatial dimensions. This includes scalar factors with nonclassical weighted interval dynamics. For a four-dimensional smooth product with a one-dimensional factor carrying the scalar, the lower bound is five. The theorem is a lower bound, without a general assertion of attainability for the scalar factor.

The uniform supremum in (GS1) matters. The new argument does not imply that the ratio tends to infinity at every fixed center on the product graph. In the scalar-only case \(p=0\), LS gives that stronger assertion directly. The companion need not have bounded representation multiplicities. Its normal homogeneous structure supplies an equal-length family of tests and a polynomial formula for recovering its energy from relative energy increments.

## 2. The exact scalar input from LS

We record a consequence of the proof of LS that uses **dimensions of row spans**, rather than numbers of sites. Use the scalar heat \(K_X\) and multiplication \(A=M_f\) on the reached space \(\mathcal H_X\). For any matching scalar comparison let \(h_x^0\) be its scalar rows, with normalization \(\langle h_x^0,1\rangle=1\), and put
\[
              d_x^0(k)=\dim\operatorname{span}
                                \{h_y^0:y\in B_k(x)\}.
\]

**Scalar rank lemma.** If the support graph is connected and locally finite and
\[
                   \liminf_{k\to\infty}
                            \sup_x d_x^0(k)/k <\infty ,
 \tag{GS2}
\]
then there is a fixed integer \(L\) such that **every** \(h_x^0\) is supported on at most \(L\) distinct smooth energies.

**Proof.** We give the dependencies in detail because the last volume contradiction of LS is not applicable to the projected graph. In [the scalar article](line.tex), replace the linear ball estimate at a fixed center by the linear row dimension estimate on the sequence in (GS2). The propagation
\[
      K_X E_k^0+A K_X E_k^0\subset E_{k+1}^0
\]
is unchanged. The field rank bound in Theorem L and the codimension bound in [the regularity proof](line_regular.tex) follow by summing \(d^0_o(k+1)-d^0_o(k)\). These bounds use only injectivity of \(K_X\), the increasing total row span and the linear dimension subsequence. The resulting scalar geometric reduction, analytic regularity and effective quotient arguments need no cardinalities. In [the moving spectral cut](line_cut.tex) the two commutator ranks are bounded by a constant times \(d^0_o(k+1)-d^0_o(k-1)\) along a subsequence, obtained by summing up to a successful dimension bound. The continuation, local rank and triangular transfer tests of [the germs argument](line_germs.tex) likewise depend only on the field rank, this cut and finite codimension.

In [LO3](line_final.tex), the spaces \(S_i\) constructed from any putative infinite-support row lie inside \(E^0_{R_0+5^i l_0}\), so their lower dimension \(c9^i\) contradicts the linear **dimension** subsequence by monotonicity between successive radii. This gives finite support for each row. The extreme-shift filter in the same proof, through (LO12), gives constants \(J,C_0\) and a test radius \(s_0=C_0 l\) for each sufficiently large integer \(l\), with
\[
     d_x^0(s_0)\ \ge\
          \min\{\#\{\text{occupied indices above }J\},
                                       \lfloor(l^2+1)/2\rfloor\}.
 \tag{GS3}
\]
Indeed (LO12) counts independent **output vectors** in the local row span, by their separated Vandermonde tests, before it bounds that dimension by the number of sites. The fixed scalar system gives the same \(J,C_0\) at every site. For a sufficiently large successful radius \(k\) take \(l=\lfloor k/C_0\rfloor\). Then \(\lfloor(l^2+1)/2\rfloor\) exceeds the common upper bound \(Ck\). Thus the number of occupied high indices at every site is at most \(Ck\), plus the fixed finite initial part. This proves the lemma. The final geodesic-ray counting argument of LS is not invoked. \(\square\)

## 3. The companion's occupied labels

Write \(K=K_X\otimes K_Y\) and take the smooth reached product space of the indicated letters. It is exactly \(\mathcal H_X\otimes L^2(Y)\), with the effective quotient understood. Indeed it contains the scalar reached vectors tensored with the unit. Reduction of \(K\) and its injectivity give invariance under the observed multipliers. The algebra of the \(g_i\)'s is dense on the effective quotient by point separation and compactness. The reverse inclusion follows by invariance of the tensor product. The effective evaluation is an immersion. Its differential has constant rank by equivariance, and its stabilizer quotient is the orbit with precisely that dimension.

Use the isometry of propagated half words and let \(h_x\) be the corresponding product rows. The argument of LS for separating connected components applies to each word of this finite list, by pairing two identical copies with a positive gap and averaging that gap. The absolute two-copy word gives square integrability of the conditional column. Thus each component separately gives the same data. If \(V(k)\) is infinite for some \(k\), (GS1) already holds. We may restrict to one component and assume all balls finite. Pairing and taking the adjoint of a prepended step gives, with \(M\) any measured multiplication including the unit,
\[
                M K h_x\in\operatorname{span}
                                  \{h_y:y\in B_1(x)\}.
 \tag{GS4}
\]
This remains valid for unbounded microscopic labels under the stated absolute-integrability convention, since the row at any site has finite support and the adjoint identity can first be tested on the dense word span. The projection of \(h_x\) onto \(\mathcal H_X\otimes1\) is \(h_x^0\otimes1\), by the construction of the scalar half-word isometry.

Suppose towards a contradiction that \(V(R)\le C R^{p+1}\) for arbitrarily large \(R\). We first prove a common bound \(M_0\) on the number of occupied **isotypic labels of \(Y\)** in every product row. These are projections to \(\mathcal H_X\otimes H_\alpha^Y\). They may contain unboundedly many scalar energies a priori.

Use the following facts of [NH Sections 3–5](../dimensions_20261227/duality_max_multiplicities.md). Multiplication by the specified companion probes moves an isotypic weight by a bounded distance in a fixed weight lattice. The positive-generator moves of NH1 use sums of squares of words of a single fixed length, and can move any occupied label to a regular one in \(O(k)\) steps, with displacement \(O(k)\). The diagonal filters of NH2 permit simultaneous isolation of one of \(k\) suitably separated regular centers from the union of the \(k\) radius-\(C'k\) windows. At the selected center the block is invertible. This follows from the positive-definite identity contribution of the reversed path and interpolation at the finite isometry orbits. All terms used for a particular diagonal filter have the **same total number of heat factors**. In the notation of NH2 this is \(N+1+4L_0 h\), including the heat factors implicit in the block maps. Thus each lifted filter acts as \(K_X^a\otimes D_Y\), with \(D_Y\) the original filter and a common \(a=O(k)\) for that filter. No scalar spectral multiplier of \(X\) enters the cancellations.

The preparations of NH1 also work on a vector-valued row. To check this, take a partial inner product against a vector on \(X\) witnessing a nonzero selected component. The prepared words have a common scalar-side power, whose range is dense. The witness can equivalently be chosen after that common power, and NH1 applies to the resulting \(Y\)-vector. More directly, acting with \(I_X\otimes W_Y\) on the original witness gives a nonzero component for some word \(W_Y\), which remains nonzero after the common injective power \(K_X^a\). Iteration gives the required preparation. The diagonal filters preserve a nonzero vector in an isolated block by the same tensor argument.

If the number of occupied companion labels were unbounded, then for each fixed \(k\) one could select \(k\) of them on a single row with their finite isometry orbits separated by an arbitrarily large fixed multiple of \(k\). This uses lattice packing and finiteness of the isometry group, exactly as in NH. Choose the separation to allow both the preparations and the test margins. After preparation and filtering, append \(k\) words in all the product probes and project to the smaller windows on the \(Y\)-side. The uncontrolled components cannot enter these windows. The initial isolated vector for each window is nonzero, and the whole family of outputs produced from it stays inside that window. The probes have rank \(p+1\) on a product patch. [CG](../dimensions_20261227/curvature_growth.md) therefore gives at least \(\binom{k+p+1}{p+1}\) independent outputs per isolated center. Thus
\[
                  V(\lceil C_1 k\rceil)\ge
                                 k\binom{k+p+1}{p+1}.
 \tag{GS5}
\]
All length constants are independent of \(k\). This contradicts the selected subsequence by taking \(k\) proportional to those radii. Therefore \(M_0\) exists.

## 4. A fixed-time projection onto the constant companion mode

Direct interpolation in the full heat \(K\) would mix scalar and companion energies. We instead construct a bounded-length selector depending on the occupied companion labels of the input. Its scalar-side heat power is fixed, independently of that input. The following argument applies more generally to any smooth companion with an immersive eigenfunction tuple for which the tensor described below has constant characteristic polynomial and the multiplication graph of the selected spectral labels has bounded valence.

Let \(L_Y\) denote the positive Laplacian on \(Y\), let \(M_i=M_{g_i}\), and let
\[
           D_i u=\langle dg_i,du\rangle
              =\tfrac12\big(\lambda_i M_i-[L_Y,M_i]\big)u .
\]
On smooth functions \(D_i^*=\lambda_i M_i-D_i\) by integration by parts. Each multiplication by \(\langle dg_i,dg_j\rangle\) equals \([D_i,M_j]\). Define the positive self-adjoint endomorphism of the tangent bundle
\[
                    C=\sum_{i=1}^m \nabla g_i\otimes dg_i .
\]
It is invertible by immersion. The full companion band is invariant under a transitive isometry group, acting orthogonally on the chosen orthonormal coordinates. Thus the eigenvalues of \(C\) are independent of position. Let \(G\) be the matrix \((\langle dg_i,dg_j\rangle)_{ij}\). Its nonzero eigenvalues, including their multiplicities, are those of \(C\), since these two matrices are the two Gram operators of the differential of the coordinate tuple. Choose a fixed real polynomial \(P\) equal to \(1/\xi\) on the finite positive spectrum of \(C\). Its value at zero is immaterial. If \(D\) denotes the column of the operators \(D_i\), then
\[
                          L_Y=D^* P(G) D .
 \tag{GS6}
\]
In fact the matrix between tangent gradients in the quadratic form of the right side is \(C P(C)=I\), so the form is precisely the Dirichlet form. Equality on smooth functions follows by polarization. In particular \(L_Y\) is an ordinary noncommutative polynomial in the letters \(M_i,[L_Y,M_i]\), with constants allowed. A bare uncommuted \(L_Y\) is unnecessary. The coefficients of \(P(G)\) are realized by commutators and products, not by postulating new measured letters.

Fix an input with at most \(M_0\) occupied \(Y\)-labels. The distinct companion energies are \(\zeta\), with at most \(M_0\) positive ones. The polynomial
\[
                  H(z)=\prod_{\zeta>0\ \mathrm{occupied}}(1-z/\zeta)
\]
gives the projection to the constant companion mode on that input. By (GS6), \(H(L_Y)\) is a sum of words of a uniformly bounded length \(l_0\) in \(M_i,[L_Y,M_i]\). The coefficients can depend on the input support. These formal words can be tested exactly using only the original positive-gap words, all at a single common total length \(N_0\) chosen in advance.

To prove this last assertion, fix \(l\le l_0\) multiplications, now ordered from the left in the operator expression. The possible label paths starting on the given support are uniformly bounded in number, by bounded movement in the weight lattice and the fixed \(M_0,l_0\). Each label is a single energy even if it has high multiplicity. In a path, a replacement of \(M_i\) by \([L_Y,M_i]\) weights that matrix block by the energy increment \(\Delta_j\) at the corresponding step, meaning output energy minus input energy in application order. The smooth positive-gap word
\[
    K_Y^{t_1} M_{i_1} K_Y^{t_2-t_1}\cdots
                         M_{i_l}K_Y^{N_0-t_l},
        \qquad 0\le t_1<\cdots<t_l<N_0 ,
\]
weights the same path by
\[
            e^{-\tau N_0\zeta_{\rm in}}
                    \prod_{j=1}^l (e^{-\tau\Delta_j})^{t_j}.
\]
This is the telescoping of the heat factors. At each position there are at most \(D_0\) possible distinct increments, with \(D_0\) chosen in advance for all allowed inputs and words. Give \(t_j\) its own interval of \(D_0\) successive integers, starting at \((j-1)D_0\), and choose \(N_0\ge l_0D_0+1\). The evaluation matrix on the distinct positive numbers \(e^{-\tau\Delta_j}\) is a Vandermonde matrix multiplied by an invertible diagonal. Thus a linear combination of the indicated powers gives the constant \(1\) or the increment \(\Delta_j\), as desired, on each possible value. Taking products of these scalar coefficients over the independent choices of \(t_j\) implements the required product of increments. Repeated increments cause no conflict. The common heat power remains on the **input** side. For \(l=0\) take the pure heat word of length \(N_0\).

Consequently \(H(L_Y)K_Y^{N_0}\) is effected on the support by actual words of common length \(N_0\). All scalar-side factors are \(K_X^{N_0}\). The constant companion eigenvalue is simple, and heat fixes its unit. Applying this to the product rows gives
\[
        (K_X^{N_0}h_x^0)\otimes1
                  \ \in\ \operatorname{span}\{h_y:y\in B_{N_0}(x)\}.
 \tag{GS7}
\]
There is no requirement of a lower bound on any nonzero increment or on its distance from other increments. Word coefficients are only used in algebraic rank tests.

## 5. Recovering the scalar rank and excluding the critical exponent

Apply all \(k\)-letter companion words to (GS7) at every site in \(B_j(x)\). On the scalar side one obtains the same injective \(K_X^{N_0+k}\) on the projected rows. On the companion side the outputs span the words from \(1\) of length \(k\), of dimension at least \(\binom{k+p}{p}\) by CG. Thus
\[
       \binom{k+p}{p}\, d_x^0(j)\ \le\
                                     |B_{j+N_0+k}(x)|.
 \tag{GS8}
\]
The dimension multiplies because the full tensor product of the two spans occurs. In the hypothesized sequence \(V(R)\le C R^{p+1}\), take \(k=j=\lfloor(R-N_0)/2\rfloor\). Then \(\sup_x d_x^0(j)\le C' j\) on an unbounded sequence. By Section 2 all projected scalar rows have uniformly bounded energy counts. Each has constant coefficient one. Interpolating in the scalar heat on the left side of (GS7), using at most \(L\) more idle steps of the full product, now puts the actual product constant \(1\otimes1\) in the row span of \(B_T(x)\) for one fixed \(T=N_0+L\) at every site.

For clarity, use the merging proof of [CA Section 2](../dimensions_20261227/curvature_general.md) before substituting a particular growth envelope. With \(s_j=8^j\) it gives
\[
 \frac{|B_{2R}(o)|}{|B_R(o)|}
                   \ge c_r\sum_{32(T+1)\le s_j\le R}
                                      \frac{s_j^r}{V(s_j)} .
 \tag{GS9}
\]
Here is a derivation. Start with a maximal \(s_j/2\)-separated family \(A_j\) in \(B_R(o)\) at the first eligible scale. At the next scale choose a maximal separated subset of the preceding family and continue. The covering radii sum to at most \(4s_j/7\), so \(|A_j|\ge |B_R(o)|/V(s_j)\). Partition \(B_{2R}(o)\) by nearest first centers and merge by successive nearest centers. At scale \(s_j\) every cell of center \(z\) contains the ball of radius \(s_j/16\) about \(z\). Indeed \(z\) was available at the initial assignment, so this point's first assigned center is at most \(s_j/8\) from \(z\). The additional drift before the last assignment is at most \(s_j/14\). Their sum is less than \(s_j/4\), forcing assignment to \(z\). At the first scale the direct nearest choice suffices.

Each such cell contains in its row span every word of length \(s_j/16-T\) applied to the product unit. This common space has dimension at least \(c_r s_j^r\) by CG. Merging \(a\) child cells therefore increases the sum of cardinality minus row dimension by at least \((a-1)c_r s_j^r\). Summing, including the final merger to one set, gives
\[
   |B_{2R}(o)|\ge c_r(1-8^{-r})\sum_j s_j^r |A_j|-c_rR^r .
\]
The last term is absorbed using the universal CG estimate \(|B_{2R}(o)|\ge\binom{2R+r}{r}\). This yields (GS9).

Each arbitrarily large selected \(R'\) with \(V(R')\le C(R')^r\) supplies a scale \(s_j\le R'<8s_j\) contributing at least \(1/(8^r C)\) to the sum. Infinitely many distinct such scales would force the left side of (GS9) to tend to infinity at any fixed center. But along \(R=\lfloor R'/2\rfloor\) this ratio is bounded above by the assumed supremum bound and the CG lower bound at \(R\). This contradiction proves GS. \(\square\)

## 6. A short form on a flat companion

When \(Y\) is a \(p\)-torus with an observed phase basis, both the rank estimate and the constant selector have elementary versions. For \(k\ge1\), the fixed-length zero-displacement schedules in [CE Section 2](compact_equality.md) realize
\[
             K_X^N\otimes (K_Y^N X^w),\qquad
               \|w\|_\infty\le k^2,\qquad N=O_p(k),
\]
up to nonzero scalars, where \(X^w(q)=e^{2D(q,w)}\) for the time-scaled torus form. The symbols \(X^w\) here denote frequency multipliers, distinct from the scalar manifold \(X\). The same words work on arbitrary vector-valued Fourier coefficients, because the other factor contributes exactly the common injective heat power.

On a centered frequency cube of side \(4k+1\), the exponential evaluation matrix using the same cube of exponents is invertible. Its entries \(e^{2D(u,v)}\) form a strictly positive definite Gram matrix by the exponential series and interpolation by ordinary polynomials on finitely many distinct points. Thus one can kill the nonzero frequencies in this cube while retaining zero. Applying the words to every row of \(B_j(x)\), then appending all length-\(k\) torus words and projecting for testing to the radius-\(k\) cube, gives (GS8) with \(j+C_p k\) in place of \(j+N_0+k\). **This projected rank bound requires no sparse-support hypothesis.** Outside frequencies cannot enter the output test. The surviving scalar factor is common to all endpoints and remains injective. Consequently even a linear liminf of the scalar projected ranks at one center follows from a single-center bound \(\liminf_R |B_R(o)|/R^{p+1}<\infty\) in this torus case.

For a genuine uniform constant selector once the number of torus frequencies per row is bounded, pick for each unwanted frequency \(q\) a coordinate \(X_i\) separating it from zero. The product of the factors \((X_i-X_i(q))/(1-X_i(q))\) has bounded degree and gives (GS7) on that row. To verify the needed uniform torus sparsity directly, if unbounded pick \(k\) occupied frequencies with disjoint radius-\(4k\) cubes at one site. Interpolate a diagonal Laurent polynomial equal to one at a selected center and zero on the other tested points in all their radius-\(2k\) cubes. One translated cube costs \(O(k)\) in exponent size by the same Gram calculation. For a cube not containing the chosen center one can kill the entire cube by taking a cardinal polynomial nonzero at the center and multiplying by a coordinate difference vanishing at its own node. Such a cardinal polynomial exists because their sum is identically one. Taking products across cubes costs \(O(k^2)\) in exponent size. The zero-displacement schedules implement that budget in \(O(k)\) steps. Testing after \(k\) further product letters as in Section 3 gives (GS5), proving the required sparsity.

## 7. Weighted scalar examples

The theorem already includes arbitrary smooth eigenfunction factors, without assuming they separate their own manifold. In particular a smooth positively weighted circle of arclength \(s\), with density proportional to \(j(s)>0\) and weighted Laplacian \(-\partial_s^2-(j'/j)\partial_s\), is represented on the smooth two-torus with metric \(ds^2+j(s)^2d\theta^2\) by the functions independent of \(\theta\). Its scalar records are therefore covered for every nonconstant real eigenfunction. The same applies to regular Neumann intervals with positive densities having smooth even extensions at both ends, by reflection to a circle. A further argument for arbitrary positive smooth Neumann densities is given in [the endpoint note](general_slices_interval.md).
### Related reductions and finite checks

The independently developed [OP](general_operator_product.md) treats tori and the ordered scalar-layer hypothesis of SF, which can have nonquadratic energies. The torus conclusions overlap. The distinctive parts here are the full normal homogeneous companion with arbitrary multiplicities, the recovery of its Laplacian by commutators, and the subsequence formulation (GS1). The [finite diagnostics](general_slices_checks.py) check the time-increment interpolation on 27 three-increment paths using 729 exact positive-gap schedules. These verify the ordering and common heat exponent of the schedule identity. The rank estimates and the geometric hypotheses use the proof.
