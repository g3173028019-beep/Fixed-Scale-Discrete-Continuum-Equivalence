# The Hopf fiber test needs only 64 derivatives

I checked the neutral-pair, four-vertex, external coupling and polynomial arguments of [Theorem HJ](finite-jets.md). The theorem passes these checks. The derivative bound can be made **independent of all group sizes and torus weights**. This uses sparse initial momenta and a few functions on the cotangent bundle of the fiber. The smaller list need not separate its points.

**Theorem HJS.** Keep the groups, quotient, rank hypotheses and mixed-gap assumptions of HJ. For each fixed quotient there is an explicit nonnegative homogeneous polynomial of degree \(2112\) in the vertical cometric, possibly identically zero. On the positive cone its vanishing is equivalent to the laminar rule of HJ, hence to both minima being \(d\). Otherwise both are infinite. The polynomial uses derivatives through order **64**. Its degree and derivative order do not depend on \(r,q,m_i\), the number or size of the diagonal blocks, or the integer weights of the subtorus. The number of summands and the dimensions of the spaces on which the derivatives are tested can grow. The test concerns the geometric vertical data. Its probes need not be measured band functions.

## 1. Checks of the original argument

Use \(z\) for the chosen axial unit vector. The axial scalar \(u_i\) is a dual coordinate, distinct from the vertical velocity. For fixed spatial momentum it equals \(P_i\cdot\operatorname{Ad}_{g_i}z\). For equal torus weights, simultaneous right multiplication by an axial phase fixes \(g_k g_i^{-1}\). Both facts matter in passing to a rotating lift.

### 1.1. Neutral pairs and phase consistency

On a neutral active pair the individual spin lengths are constant. The half-energy reduces to \(E=b\,\xi_i\cdot\xi_j-t_{ij}u^2\), and
\(\dot u=b\,z\cdot(\xi_i\times\xi_j)\) in real transverse coordinates. The resulting quartic coefficient in (HJ6) is \(b^2-t_{ij}^2\). A nonconstant real trigonometric sum has a largest strictly positive frequency \(\nu\). Its fourth power has a nonzero coefficient at \(4\nu\), whereas its squared derivative has no frequency above \(2\nu\). The same comparison excludes a genuine cubic. Hence every present edge satisfies \(|b_{ij}|=|t_{ij}|\ne0\).

After pair alignment, put \(v=e_i-e_j\), \(c=Cv\) in an extension of the axial form, identifying the form with its symmetric operator, and \(\gamma=(c_i+c_j)/2\). Then \(c_i-\gamma=-t,\ c_j-\gamma=t\). Removing the common rotating-frame term at rate \(\gamma u\) leaves \(t x_j,t x_i\), up to individual scalar terms. These last terms do not affect momentum evolution. The sum \(m=x_i+x_j\) is constant and horizontal, and can be chosen nonzero with \(x_i\) on a nontrivial rotating circle in \(m^\perp\).

At a passive site \(k\) of the same weight, (HJ7) really does recover the whole adjoint matrix in this lift. Its values on \(m,z\) are known, and its value on \(m\times z\) is the cross product of those values. Thus a possibly nontrigonometric change of frame has **not** been applied to a Fourier expansion. The two trigonometric data are invariant before and after the frame change. The double covering lift [FL](review-triaxial.md) then permits [CP3](couplings.md) for the passive quaternion. The map on \(m^\perp\) scales its two distinguished lines by \(|p-q'|\) and \(|c_k-\gamma|\), with orthogonal images. Expanding (HJ5) gives \(t_{ik}-t_{jk}=c_k-\gamma\). The equal-length condition is therefore exactly (HJ8). On a full triangle it forces equality of the two unit complex phases after dividing by their **signed** coefficients, even if those coefficients have opposite signs.

For a two-edge path the exceptional alternative has both present \(t\)'s equal, the missing \(t\) twice that common value. The equal outer momenta are preserved after removing individual scalar terms. With axial values \(u,-u/2,-u/2\), the axial half-energy is
\[
               -tu^2+2t(u^2/4)=-tu^2/2 .
\]
The sum of the two outer vectors has constant length, and the central axial equation uses exactly their transverse sum. This gives quartic coefficient \(3t^2/4\), impossible with nonparallel initial transverse vectors. The axial extension used in this calculation is legitimate. A form on one selected axial subspace agreeing with the original on its intersection with the constraint can be imposed simultaneously with the original restricted form by completing a basis of that intersection.

### 1.2. Four vertices and external directions

On transverse variables the linearization at \(x_i=s_i z\) is complex linear. Every complex eigenvector is an admissible real transverse variation by the plane identification. Conservation of each spin length gives \(\sum|\xi_i|^2=\sum(r_i^2-u_i^2)\), so only the axial signals require Fourier control in the second variation. Uniformly bounded counts persist under taking the squares and sums for a fixed experiment. An exponential limit of rate \(2\operatorname{Re}\Lambda\ne0\) cannot solve the limiting imaginary-root differential equation, including the case in which every root escapes and that equation has order zero.

On the path the reversal-odd vector \((a,b,-b,-a)\) gives the reduced matrix \(\left(\begin{smallmatrix}1&1\\-1&1\end{smallmatrix}\right)\) after division by \(\mathrm i t\). The complete-graph term acts by zero because both the variations and the equilibrium have zero sum. On a four-cycle put \(z_0=e^{\mathrm i\theta}\). With the ordering of HJ the square block is
\[
                  SPSP^*=
                  \begin{pmatrix}0&1-z_0\\\bar z_0-1&0\end{pmatrix}
\]
by direct multiplication. Hence its determinant is \( |1-z_0|^2\), and a nontrivial residual phase gives a nonreal eigenvalue of this square block. This suffices for the excluded linearization. The induced-path test also excludes graph distances larger than two and chordless cycles of length at least five. Triangle and four-cycle alignment thus remove every phase obstruction by splitting at chords.

For the external test the coefficient of \(u^3\) in
\[
 t^2(r_i^2-u^2)(r_j^2-(K_0-u)^2)
            -(E-tu(K_0-u)-bu)^2
\]
is \(-2t^2K_0+2t(tK_0+b)=2tb\). The transferred data leave the same value of \(C'(e_i-e_j,\cdot)\), by polarization on the neutral block. A \(Z\)-site initially at zero momentum remains passive. Its field induced by the neutral pair is a scalar sinusoid times a fixed vector. The passive-field test forbids a nonzero rank-one oscillation. These two arguments give the **full** annihilation of the neutral differences needed before factoring through the totals.

### 1.3. The original HJ12

The chosen character basis in (HJ11) must be a basis of the integral annihilator, rather than just a rationally independent family of the correct size. The stated integral choice detects points, and the nonzero monomial per character at each point detects all remaining tangent phases. The laminar lift gives a common frequency support of size at most \(2^{r+1}\) for the components of a given quaternion. Products, conjugates, and taking real and imaginary parts fit the stated bound, including the adjoint and ratio probes. In the determinant indexed from zero to \(N\), every term has derivative weight \(\sum_i(i+\sigma(i))=N(N+1)\). Each application of the Euler and reconstruction derivation adds one degree in the initial momentum and one in the cometric. The square therefore has cometric degree \(2N(N+1)\). The nonnegative integral vanishes exactly when the determinant vanishes at every state. Homogeneity extends from the unit sphere, and restarting the autonomous equation extends the vanishing along the entire trajectory. Analyticity then makes the Wronskian test valid, unlike a finite jet at just one arbitrary point. Bounded exponential polynomials on the whole real line have only imaginary exponents and no positive polynomial powers. These checks justify HJ12.


## 2. The sparse polynomial

Use the \(D,I,Z,A\) notation of HJ. For an \(I\)-weight class \(B\) we mean **all** indices of that equal nonzero weight, before deciding which edges of the unknown cometric are present. Orient the axes as in HJ. Write \(\mathscr A\) for the vertical cometric and \(V_{\mathscr A}\) for the derivation of (HJ3) on the constrained lift using the extension by zero on \(\mathfrak k\). All the following probes are real components of the specified expressions. They are functions of the group variable and sometimes the constrained momentum. They are invariant under the simultaneous right action and inverse adjoint action on momentum. In particular \(u_i\) is a well-defined **momentum probe**.

Use the following finite families of linear subspaces of initial momenta in \(\mathfrak k^\perp\). The group variable is unrestricted. Any momentum not explicitly permitted is zero.

1. **Diagonal blocks.** Choose one diagonal block \(D\), permit arbitrary momenta at at most four of its nonreference indices and determine the reference momentum by the zero-sum constraint. Test all quaternion components of \(g_i g_{o_D}^{-1}\) in that block.
2. **Axial subsystem.** Permit all constrained axial and torus data \((u_I,k)\) of (HJ1), the transverse components of \(I\) being zero. Permit arbitrary momenta at at most four \(Z\)-sites. Test the quaternion components of \(g_h\) at every \(Z\)-site, including the passive sites. Also test the vanishing of the first time derivative of the **quotient torus velocity** on this subsystem. Precisely, take the axial and torus entries of the body velocity, project off \(\mathfrak a\) in \(\mathbb R^{|I|+q}\), and denote the resulting vector by \(W\). Test \(V_{\mathscr A}W=0\). Factors of two from the time normalization do not affect this identity.
3. **One weight class.** Choose an entire nonzero class \(B\subseteq I\). Permit arbitrary spin momenta at at most four sites in \(B\), and zero at the other sites of \(B\). On \(I\setminus B\) permit arbitrary axial momenta, and allow arbitrary torus data, always subject to (HJ1). All \(Z\)-momenta vanish. Test \(u_i\) for \(i\in B\) and the quaternion components \(g_h\) at every \(Z\)-site. On the subfamilies with at most **two** permitted sites in \(B\), test additionally the three components of \(\operatorname{Ad}_{g_i}z\) and the quaternion components of \(g_i g_j^{-1}\) for every \(i,j\in B\), including passive indices.

“At most four” means the finite list over all choices of support sets of that size or smaller, allowing zero entries. All tested subspaces are invariant for the evolution. Zero momentum stays zero by the cross-product equation. Entire other classes initially axial stay axial because the only transverse links are within a class. The constraints and the axial character of the permitted outside variables are preserved. The same statements hold on a diagonal simple block by the group constraint. This invariance is necessary for the Wronskian reasoning.

For \(N=32\) and every probe other than the velocity test form the determinant
\[
            \Delta_f=\det[(V_{\mathscr A}^{i+j} f)]_{i,j=0}^N .
\]
For each subspace integrate \(\Delta_f^2\) over the group with normalized Haar measure and over the Euclidean unit sphere of that subspace, with normalized measure. Omit zero subspaces. Sum these integrals over the stated lists. Add the integrals of
\[
                \|\mathscr A\|_{\rm HS}^{2108}
                         \|V_{\mathscr A}W\|^2
\]
on the axial subspaces, where the norm on matrices uses the fixed invariant reference inner product. This is the promised polynomial \(\mathcal P\). In a zero-dimensional fiber take \(\mathcal P=0\).

All derivatives are polynomial in quaternion entries and constrained momenta. There are no high-degree torus characters. The cometric degree of a squared determinant is \(2\cdot32\cdot33=2112\), also for \(u_i\) since it does not contain the cometric. Its momentum degree increases by \(2(N+1)\) for \(u_i\) but remains homogeneous. The squared acceleration has cometric degree four since \(W\) is already linear in \(\mathscr A\). The extra factor is a polynomial and is strictly positive on the positive cone of nonzero dimension. This verifies the stated degree. As in §1.3, vanishing implies every indicated signal has at most 32 frequencies along all tested trajectories and the quotient torus velocities on family 2 are constant. Conversely those signal bounds and velocity identities imply vanishing.

## 3. Why the fixed bound is enough for every laminar system

Apply the commuting product formulas of HJ §8 to the laminar extension. This need not be the extension used for the polynomial. All the tested signals live on the quotient or its cotangent bundle, so the results agree. The axial velocity probe is used only in the axial subsystem, where different lift velocities differ by an element of \(\mathfrak a\) removed by projection.

Fix a single path of successive ancestors containing a chosen leaf. On sparse initial data, the total momentum of a node is the sum over its initially active descendants. Consecutive nodes containing the **same subset of active descendants** give parallel generators, hence one quaternion exponential after combination. Omit empty intersections. The remaining distinct intersections are strictly nested nonempty subsets of the active set. Thus their number is at most its size, including for a passive leaf. Each quaternion exponential contributes at most two frequencies, each adjoint rotation at most three.

In family 1 the nonreference rotations therefore contribute at most four exponentials. Use the laminar extension independent of the reference variable, so the reference coordinate is constant. The ratios have at most 16 frequencies.

In family 2 each \(Z\)-leaf sees at most four such exponentials and one final axial factor, hence at most \(2^5=32\) frequencies. The \(I\)-variables are axial, and the terminal form uses only the conserved root axial components and \(k\). All axial and torus velocities are constant. This includes the projected velocity \(W\).

In family 3 all \(Z\)-sites are passive and see only constant axial rates. Ancestors of an index of \(B\) lie within \(B\). Thus the many axial momenta outside \(B\) can affect only its terminal constant rates. For \(u_i\) there is no contribution from the final rotation about \(z\), and the initial singleton rotation fixes the initial momentum. If the leaf is active, the first nonempty intersection is its singleton, leaving at most **three** adjoint rotations. Hence \(u_i\) uses at most \(3^3=27\) frequencies. If inactive it vanishes. On the pair subfamilies the Hopf vectors use at most \(3^2\) frequencies, again because the final axial factor fixes \(z\).

For a pair ratio in family 3, if the two sites lie in different laminar blocks, at most two nonempty active intersections occur in total across both paths, in addition to at most two terminal axial factors. If they lie in the same block, the terminal axial factor cancels from the ratio, leaving at most two quaternion exponentials on each side. These statements survive different permitted choices of transverse frames at the sites. In aligned coordinates such a change can insert a **constant axial quaternion** between the two products. It commutes with their common terminal axial factor. No cancellation of a nonaxial ancestor across this constant is needed. The ratio therefore uses at most \(2^4=16\) frequencies. This proves necessity of \(\mathcal P=0\).


## 4. Sparse tests force the full rule

### 4.1. What the coupled-spin proof needs

For a product of free unit-quaternion groups and a torus, the necessity proof in [CP](couplings.md) needs only the following hypotheses, imposed on states where at most four spin momenta are nonzero and with the torus momenta arbitrary.

* Every reconstructed quaternion coordinate, including every passive one, is trigonometric with a common finite bound on term count.
* The torus velocity is constant.

Here is a check on the support sizes. The spatial momenta are constant, so the body momenta of each tested spin are trigonometric with a uniform count by the adjoint formula. The quartic Euler-top test uses one spin. The signed singular-value and unequal-axis tests in CP4–5 use two. The passive test CP3 uses one or two active spins and an additional zero-momentum site. The complex pole test of CP5 complexifies only a two-spin plane with zero torus momentum. Polynomial minors vanish already on that whole real plane by the uniform count. In CP6 the third site first acts as passive observer, then the triaxial coupling test activates a triangle only. The path and cycle linearizations CP7 are taken on the four-site subsystem with all other momenta zero, including under variations, which preserves that subsystem. Every remaining edge alignment and graph reduction is algebraic. CP8 compares the two torus maps on a single active edge by constancy of torus velocity, and then uses an active spin driven by a fixed torus momentum or a second spin to align all weak directions. Sites receiving passive fields still have zero momenta. Thus no trajectory activating five sites enters.

Apply this to the independent ratio systems of family 1 and the axial product of family 2. On a simple diagonal block, the section with reference coordinate one identifies the constrained variables with the free momenta at the other sites. The simultaneous right invariance makes all pair maps and diagonals scalar. Hence CP gives exactly the isotropic nested squares stated in HJ. On family 2 the subsystem is \(Sp(1)^{|Z|}\times(\mathbb T^{|I|+q}/A)\), with all dual torus variables permitted. Projecting velocity really gives its quotient torus velocity, so the hypotheses just verified apply. We recover the free-block structure on \(Z\) with its allowed axial couplings to these torus variables.

### 4.2. The two-site observations recover the phases

Family 3 contains all neutral active pairs. Its \(u_i\) test gives the quartic restriction of (HJ6). Align a pair to its signed coefficient. The frame choices use fixed right axial multipliers. The new ratios are products of the old ratios and quaternions of the form
\[
                  g_i c g_i^{-1}
             =\operatorname{Re}(c)+\alpha\,\operatorname{Ad}_{g_i}z ,
\]
where \(c\) is a fixed unit axial quaternion and \(\alpha\) its signed imaginary coordinate. Thus the new ratios remain trigonometric by the extra pair probes. The time-dependent common rotation in (HJ7) also preserves all these ratios and Hopf vectors. With \(m\ne0\) the passive-phase recovery of §1.1 applies unchanged. No ratio observation on a triple of active momenta is required. We obtain (HJ8), the equality of the phases around every present triangle, and the two alternatives for the missing edge. The exceptional alternative is ruled out by the three-site \(u_i\) test in the equal-outer-momentum experiment of §1.1.

### 4.3. Three active axial signals suffice for the triangle test

After phase alignment and removal of scalar diagonal corrections in the momentum equation, on a neutral triangle take the isotropic extension from HJ §5:
\[
               \dot x_i=x_i\times\sum_{j\ne i} t_{ij}x_j.
\]
The total \(m=\sum x_i\) is a conserved horizontal vector. Choose linearly independent initial vectors with \(m\ne0\), as in HJ. Rotate **all initial data on this triple** by any rotation fixing \(m\). This keeps the axial neutrality constraint, and the isotropic equations rotate accordingly. The extended form need only yield this momentum equation on the chosen triple, where the extension calculation in §1.1 applies. At each rotation the observed \(u_i\)'s are trigonometric. Choosing the identity and a quarter turn about \(m\) gives two independent components of each \(x_i\) in \(m^\perp\).

The derivative of the remaining component \(m\cdot x_i\) is a linear combination of \(m\cdot(x_i\times x_j)\). Each of these depends only on the two just recovered components. Therefore this derivative is trigonometric, and the component itself is trigonometric since its primitive is bounded, forcing the zero-frequency coefficient of the derivative to vanish. All three active momenta, and hence all pairwise dot products, are now trigonometric. The cubic Gram determinant argument of HJ §5 excludes three distinct colors. This deduction also works if one edge has coefficient zero.

### 4.4. Four active signals and external data

Family 3 contains the required neutral axial equilibria and **all their transverse perturbations** on a four-vertex path or cycle. The term bound for \(u_i\) suffices for the second variation at these equilibria. Section 1.2 therefore gives the induced-path exclusion and consistency around each chordless cycle. The graph assembly of HJ §5 is unchanged: all phases align, missing edges within a component have zero coefficient, and the complete-graph test makes every resulting edge-color system hierarchical.

Subtract the internal pair terms from \(C\) as in HJ §5, calling the remainder \(C'\). Its restriction to each component's neutral subspace vanishes. For an edge \(ij\) let \(v=e_i-e_j\) and denote its connected component by \(B_0\subset B\), where \(B\) is the whole weight class. The quaternion tests on the passive \(Z\)-sites in family 3 show \(C'(v,x_h)=0\) by the rank-one sinusoid argument.

For axial and torus data, it suffices to test \(C'(v,\cdot)\) on two sets of allowable directions.

1. Transfer the total of the **entire weight class** \(B\) to \(i,j\). Keep all other classes and torus momenta arbitrary and constrained. All sites other than the pair are now axial or zero. The cubic calculation of §1.2 applies, giving \(C'(v,\cdot)=0\) there.
2. For every \(l\in B\setminus\{i,j\}\) use the single difference \(e_l-e_i\). If \(l\in B_0\), polarization on its neutral space gives the result. If \(l\notin B_0\), activate \(i,j\) with the required axial sum and keep \(l\) purely axial. No transverse edge joins \(l\) to the active component, so its momentum stays fixed. There are at most three active momenta in the chosen class. The same cubic calculation applies again.

The distinction between \(B\) and \(B_0\) is essential. The first test alone would miss couplings with another component of the same weight. Subtracting the first transferred datum from any permitted axial datum leaves a sum of differences in that class. Thus the two sets together suffice, proving full annihilation against \(v\) without having to know any component when constructing the polynomial. The edge differences span the neutral spaces of each component. Factoring through the totals and adjoining the axial product conclusion of §4.1 gives exactly the form in HJ §1. This proves sufficiency and Theorem HJS.

## 5. Interpretation of the order bound

The construction replaces a high-degree list separating the quotient by low-degree tests on invariant subsystems. The extra datum is the ability to start the vertical Euler equations at prescribed constrained momenta. The spin tests use coordinate degree at most two in the group entries and one in momentum. No integral basis of torus characters has to be chosen. The homogeneous equations can also be tested by setting their polynomial coefficients to zero after restriction to the appropriate subspaces, since they are homogeneous in momentum. No optimality of the number 64 is asserted.



**Eliminating the group integral.** One can instead start all the experiments at the identity. For a vector probe \(F\) of dimension \(p\le4\), at that group element take the squared determinant for \(f=\ell\cdot F\) and integrate over the unit \(\ell\)-sphere in \(\mathbb R^p\), in addition to the momentum sphere. Equivalently test every coefficient as a polynomial in \(\ell\). The frequency bounds in §3 are common to the whole vector since they count sums of the factor frequencies before selecting components. Conversely, vanishing for every \(\ell\) at the identity implies the original coordinate tests at every group element by left equivariance. Each quaternion ratio transforms by fixed left and right quaternion multiplications, each Hopf vector by rotation, each free quaternion by left multiplication, and the body scalar is unchanged. This also holds for their derivatives since the lifted dynamics commute with left translation. The velocity test is independent of the group element. Thus the revised polynomial has the same zero locus and degree with no integral over a growing product group. Imposing only the separate coordinate tests at the identity would not give this argument.
