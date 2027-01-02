# Quantum integrals and resonant translation strata

This note checks [RI in R7–R9](rational-four.md) and studies the remaining degeneracy in [RE](rational-end.md). We retain the hypotheses of R1–R9, in particular the finite scattering alphabet, its reciprocity AB, the pole result TJ and the differential descent R2–R3. The action form \(S\) may be singular. Its real kernel contains no nonzero rational vector. Write \(y=x-c,\ c=h_{\rm det}/4\), let \([y]\) denote the class modulo the real kernel, and write \(q(y)=y^\mathsf TS y\).

**Five-dimensional result.** Under these full-phase assumptions the sharp orthogonal grid holds if \(S\) is singular (§4), is not proportional to a rational form (§§6–10), or admits one additional independent commuting quadratic in the joint test (§11). Thus in the corresponding complete-band experiment the directed minimum under concentration is five and the reversible minimum is six. The remaining arithmetic case requires nonsingular rational-up-to-scale indefinite twist and infinite transverse transport in the sense of §6. Section 5 gives an abstract wall example where the compatible polynomial values lose an angular variable. It establishes an obstruction to that method and leaves open realization by actual compact spectral data.

The independent geometric inputs are the asymptotic action support of attained labels in §8 and the commuting divergence theorem for rank-two sign tensors in §9. The proof of §9.4 supplies the roundness used in §§9.1–9.3 without requiring the other sign directions to split.

## 1. Checks of the word field

The singular case needs a genuine argument for recovering the components transverse to the centered quotient. The closed tests in R7 do this.

**Differential words.** With \(g^{ij}=\Gamma(f_i,f_j)\), \(a=\det g\), the identity
\[
         [L,M_{f_j}]=M_{Lf_j}-2\sum_k g^{jk}\partial_{f_k}
\]
on the coordinate patch gives the factors \(a^2\) and \(a^3\) in (R11). Indeed left multiplication by \(a^2\) and the adjugate eliminates the cometric matrix and contributes one more factor \(a\). The divergence formula in R7 uses the contravariant determinant and has the positive drift sign. The two types of derivatives acquire at most one and two powers of \(a\) in the denominator, respectively. Thus the finite enlarged real gradient list suffices. Independent logarithmic leading rows \(t_i^\mathsf T\) give the invertible constant logarithmic Jacobian \(T_0\), so the leading coefficients of \(B_i\) are the entries of \(T_0^{-t}x\) times the common coefficient of the multiplier \(a^3\). Nothing here assumes a full-rank constant term of the angular cometric.

Each word has finite scattering support, including the first-order words \(B_i\). At an unchanged formal energy a fixed nonzero shift \(w\) cannot contribute identically, because \(Sw\ne0\). A diagonal action in the triangular eigenseries is triangular on monomials as well. Its unchanged coefficient is polynomial by finite differential order. The real or complex coefficient field of a physical word should be distinguished from the complex Laurent coefficients of its restriction.


**Masks and interpolation.** For the preferred closed pattern, the preliminary pair and its exact reversal give a nonzero identity coefficient by the leading symbol calculation and AB applied to the real multiplier \(B_0\). The exhaustive tail is made of multipliers only. Thus enlarging the competing first slot by a finite union does not affect the final permutation test. In the mask proof the linear recovery is on the quotient alone. If the competing columns there span and agree after the linear isometry \(B\), then each rational relation among the original displacements gives an element of the rational kernel for the competing displacements. It vanishes by hypothesis. The reverse argument is identical. So the induced linear transformation on all the displacements is invertible over the rationals. It preserves \(S\), and induces the quotient isometry on all real labels by extension from the spanning list. This justifies using the same finite group \(G\) even when the projected lattice is dense.

All distinct pattern energy tables are distinct as points over the field of quotient functions. Otherwise subtracting their first entries gives a rational difference of shifts in \(\ker S\), impossible. The finite interpolation extracting the identity pattern in (R12) is a linear combination **over this field** of ordinary scalar word values, hence lies in \(K_0([y])\). The same nonzero mask and all later factors cancel in the ratio of the extractions for \(B_i\) and \(B_0\), giving the full linear function \((T_0^{-t}x)_i\). These recover the kernel directions as well. This proves \(K_0([y])=\mathbb C(x)\). At least one ordinary sum in (R12) is nonzero, since otherwise the extracted identity coefficient would vanish. Multiplying the polynomial weight by a quotient invariant evaluated on the preferred recovered label multiplies this sum by that invariant evaluated at the actual quotient label. The nonzero sum therefore puts all quotient invariants in \(K_0\).

Let \(F=\mathbb C([y])\). Since \(F^G\subseteq K_0\), the compositum \(K_0 F\) is a finite Galois extension of \(K_0\), by the finite Galois extension \(F/F^G\). Its automorphisms restrict injectively to \(G\) because the action of \(G\) on the quotient is faithful and the compositum is the whole field. There is no disjointness assumption on \(F,K_0\). In particular \(\operatorname{trdeg}K_0=d\).


## 2. Removing the affine kernel ambiguity

Given an automorphism \(\tau\) of this compositum over \(K_0\), write \(\Phi(x)=\tau x\) and let \(A\) be its quotient action. In (R12) with a pair \(w,-w\) first, replacing quotient arguments by \(A[y]\) sends the pattern \(\gamma\) to \(A^{-1}\gamma\). Apply \(\tau\) to the interpolation formula, not directly to an individual unweighted operator. The scalar sums are fixed and the two transformed interpolants extract the same \(A^{-1}\)-pattern, once with the inserted multiplier \(r\) and once without. The latter denominator remains nonzero under the automorphism. This gives \(r(\Phi(x)+w)=r(x+A^{-1}w)\). It also gives equality with \(r(\Phi(x+A^{-1}w))\) since \(r\) is fixed. The two arguments are birational substitutions of the indeterminate, so there is no specialization problem in passing from polynomial \(r\)'s to their fraction field. Their quotient coordinates agree. By (R10) the full vectors agree, which is the periodicity of \(\Phi(x)-Ax\). The \(d\) independent periods suffice even when \(A\) was originally obtained on a smaller quotient. A rational function invariant under translation by one nonzero period is constant along that variable, by its finite pole set followed by polynomial degree. Hence the difference is constant.

In the bilinear transpose, the angular logarithmic derivative acquires leading value \(2c_i-x_i\) since the density exponent is \(-2c\). Derivatives of lower coefficients cannot reach the diagonal. In particular transposition normalizes the word field by \(J(x)=2c-x\). The conjugate \(J\Phi J\) acts on the quotient like \(\Phi\) and hence is the same automorphism. Its kernel translation is the negative of the original one, proving that the translation vanishes. This proves the centered full-space action of \(G_0\le G\).

For the extra pole assertion one may take a finite separating list of real polynomial invariants of \(G_0\) in the **full** centered variables and express them as fractions from the word field. Each denominator can vanish identically on only finitely many of the distinct affine pole hyperplanes. On the remaining ones the residue identity for the numerator and denominator applies to both positions since the denominators agree. A fixed group element then identifies the two centered arguments throughout the hyperplane by irreducibility. As \(q(b)\ne0\), the affine hyperplane does not contain zero, so equality determines the full linear transformation \(1-2bb^\mathsf T S/q(b)\). In particular the argument fixes the action on the real kernel, even though the original quotient reflection alone did not.


## 3. Adjoint and principal symbols

The Hermitian adjoint of a commuting word is again a commuting word. Both preserve the full invariant reached eigenspace at each fixed Laplace energy. Their triangular actions preserve the same complex echelon flag, so every one-dimensional orthogonal difference is invariant under both and their scalars are conjugates there. Evaluation at all reached leading labels identifies the adjoint polynomial with the coefficientwise conjugate, using the Zariski dense additive semigroup of independent leading exponents. The corresponding statement for conjugation of differential coefficients uses the *additional* reflection \(J\). Multiplying a denominator by its other three transforms under coefficient conjugation and \(J\) gives a polynomial fixed under both, and similarly for the numerator when the target is real and centered-even. Repeated factors in this operation cause no difficulty. The actual differential operators are specified uniquely by the generic diagonal action, since expansion of rational differential coefficients is injective and the manifold is analytic. Thus the quotient can be taken with real formally self-adjoint words and the analytic division proof of R3 applies. RQ imposes the pole compatibility on the quotient itself, independently of its numerator and denominator.

Finally take finitely many homogeneous centered invariant polynomials of transcendence degree \(d\). Each is a fraction of the real self-adjoint word multipliers. Its top form is the ratio of the corresponding top forms as a homogeneous rational function, by multiplication before comparison of degrees. Thus among the finite list of numerator and denominator top forms one can choose \(d\) algebraically independent polynomials. The degree recursion of R2 shows that a commuting differential word with multiplier of degree \(m\) has order at most \(m\), while its zero shift already has that degree. In logarithmic angular coordinates the determinant of momentum derivatives of the \(d\) principal symbols has constant Laurent coefficient the Jacobian of their \(d\) independent top forms. All other terms are strictly lower, so this determinant is nonzero. This tests independence on an actual real cotangent patch by analytic continuation. The conclusion is differential-operator integrability under the RI hypotheses, with no additional nondegeneracy of \(S\).

This verifies R7–R9, taking TS, AB, TJ, and the R2–R3 rational and analytic descent as inputs.


## 4. Dimension five with singular action form

**Theorem Q5S.** Assume the full-phase hypotheses of R4 in dimension five, with \(S\) singular. Then the orthogonal grid conclusion holds in five coordinates with no restriction on the exceptional normals or their pairings. The sharp directed and reversible dimensions are five and six under the same implementation and concentration conditions as R4.

Two additional ingredients handle the degenerate normal pair left in RE. A rational plane generated by an irrational kernel line can be resolved by actual Killing observables. On each remaining troublesome three-plane the restricted numerical energy is the square of a linear functional with an irrational projective ratio. Algebraic embeddings of coefficients make one further label height visible to bounded error. The construction never assumes that images of lattice points under projection modulo the real kernel are discrete.

### 4.1. A kernel line with rational envelope of dimension two

Suppose first that \(\ker S\) is one-dimensional and its smallest rational containing space \(R\) has dimension two. Use the classical action root group \(W\) over the invariant meromorphic coefficient field of the reached isometry quotient, as in [the joint-operator descent](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/joint-blocks.md). This is a finite rational group preserving \(S\). Every element acts on \(\ker S\) by a sign. Its corresponding eigenspace is rational and hence contains \(R\). Thus \(W\) acts on \(R\) by a single repeated sign character, possibly trivial. This argument applies without assuming anything about the representation on the complementary space.

Choose a rational \(W\)-equivariant projection \(P_R\) onto \(R\), by averaging. The two independent coordinates of this projection transform by the same sign, so all their products are descending quadratic integrals. Each is composed of local commuting Killing momenta. Indeed the full momentum derivative and the square-product identity force two nonproportional quadratic squares with square product to have rank one by unique factorization in a real momentum fiber, as in [RX2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-AX.md). The corresponding local signed linear roots satisfy the Killing equation by conservation, and commute on the chart. The invariant squares give global real analytic divergence operators, commuting with the Laplacian since on the patch they are negatives of the squares of these Killing fields. In the projected angular chart the roots are constant translation generators. In particular their scalar squares act directly on each monomial and their determinant drift is zero in these directions, also seen by transposition. This yields an extra joint polynomial
\[
                         V_R(y)=|P_R y|^2
\]
in centered labels, for any fixed rational Euclidean norm in that basis. It comes from actual commuting operators and is diagonal on the same formal eigenseries by commutation and generic nonresonance. No extra measured letter is needed.


In this case use the subgroup \(G'\le G^\pm\) preserving \(V_R\) for the path estimates. This is legitimate even if the classical group used for descent differs from the alphabet group. In the generic preliminary offset, exclude the finitely many proper quadratic equalities \(V_R(Ay)=V_R(y)\) for group elements violating the identity. Then the numerical ambiguity test with joint values forces the smaller group, as in [the joint test](angle.md) §6. Negation remains in this group. In all other kernel cases use the original group and omit \(V_R\). The original wall list and multipliers of RE, constructed by averaging over the larger group, are still valid.

### 4.2. The finite affine list

Use the joint refinements in [RE](rational-end.md) §5. On a large component the vertices are in a finite union of codimension-two affine intersections of exceptional walls and their translated partners. The short-subpath witness \(x_i\), in centered lifted coordinates, has the same numerical energy as the original label and belongs to
\[
          \mathcal P=\{x:b^\mathsf T Sx=t_b,\quad
                 a^\mathsf TSx=t_a,\quad z^\mathsf TSx=0\}.
                                                               \tag{Q1}
\]
Here \(a,b\) are non-null rational vectors with independent rows, \(z\) is a nonzero rational null vector orthogonal to both, and the lists of all these data and the constants are finite. We have \(x_i+z\in\mathcal P\). Moreover \(x_i\) is a bounded distance from the chosen start of the lifted path. Append all \(G'\)-translates to these lists.

If the extra \(V_R\) is present, then \(P_R z=0\). Indeed in the spanning-pattern argument of RE §3, equal \(V_R\) at all positions determines the corresponding bilinear functional on the same step span from the same cumulative displacements. The repeated starting pattern thus puts \(z\) in the radical of that restricted nonnegative form. This remains true through the smaller-span alternative, since the witness is chosen inside the smaller subpath.

For each nonempty rational part of (Q1), take its real affine hull \(x_0+P\), with \(x_0\) rational and \(P\) rational. Then \(z\in P\). If the three rows are independent, \(\dim P\le2\) and the restriction has rank at most one since \(z\) lies in the radical. Otherwise the span of \([a],[b]\) in the nondegenerate quotient has dimension two and contains \([z]\ne0\) in its radical. Its orthogonal space has dimension at most two since \(\operatorname{rank}S\le4\), and again contains \([z]\) in its radical. Thus in all cases
\[
                   \dim P\le3,\qquad \operatorname{rank}q|_P\le1.
\]
By LC5 and bounded distance, nonpositive restrictions admit only bounded relevant witnesses and labels.


Write the positive restrictions \(q|_P=\ell_P^2\) with real linear forms. The polar functional \(x_0^\mathsf TS|_P\) annihilates \(z\). In dimension two the radical is exactly the line of \(z\). In dimension three one necessarily has \(\operatorname{rank}S=4\) since a quotient of dimension at most three would leave only the radical in the orthogonal space above. In this case \(P\) equals the full direction space of (Q1), and its radical is exactly the span of \(z\) and \(\ker S\). These directions too are annihilated by \(x_0^\mathsf TS\). Completing the square therefore gives fixed constants \(s_P,t_P\), depending also on the affine sheet, such that
\[
       q(x_0+v)-q(c)=(\ell_P(v)+s_P)^2+t_P
                         \qquad(v\in P).                       \tag{Q2}
\]
No rationality of these constants is required.

On every three-dimensional \(P\) in this list the form \(\ell_P\) has an irrational ratio of coefficients in a rational basis. Otherwise its kernel within \(P\) is a rational plane, which by the preceding argument is exactly \(\operatorname{span}(z,\ker S)\). The irrational line \(\ker S\) has this plane as its smallest rational envelope, so §4.1 applies and \(P_R z=0\). But \(z\) belongs to \(R\), contradicting \(z\ne0\). This is why the additional differential observable is necessary for this argument. Absence of a rational vector in the kernel of \(S\) alone does not rule out a rational two-plane containing that kernel and another rational null direction.

### 4.3. A second scalar height built from the numerical energy

Take a field \(K\subset\mathbb C\) finitely generated over \(\mathbb Q\) containing the entries of \(S\), the coefficients of the \(\ell_P\) in rational bases, and all constants in (Q2). Thus each actual numerical energy belongs to \(K\). For each three-plane choose an embedding \(\tau:K\to\mathbb C\) moving one irrational ratio. Indeed if the ratio is algebraic, select another conjugate and extend across a transcendence basis and then a finite algebraic extension. If transcendental, include the ratio in a transcendence basis and change its image to another algebraically independent value. The finite list of resulting embeddings is denoted \(\tau_j\). On rational subspaces interpret \(\tau_j\ell_P\) by applying the embedding to the coefficients in a rational basis and extending linearly over real inputs. This convention is independent of the chosen rational basis.


For real phases \(\theta_j\) and weights \(d_j\), set
\[
 \begin{split}
 g_P(v)&=\sum_j d_j\,
           \big|\operatorname{Re}(e^{i\theta_j}(\tau_j\ell_P)(v))\big|,\\
 g_{\rm num}(\lambda)&=\sum_j d_j\,
           \big|\operatorname{Re}(e^{i\theta_j}\sqrt{\tau_j\lambda})\big|.
 \end{split}                                                     \tag{Q3}
\]
The square-root sign does not matter. These heights need no continuity as functions of the abstract numerical energy. They agree to bounded error on the actual representatives. In fact (Q2) at a rational \(v\) gives
\[
             |g_P(v)-g_{\rm num}(q(x_0+v)-q(c))|\le C .
\]
For complex numbers \(A,B\) one of \(|A-B|,|A+B|\) is at most \(\sqrt{|A^2-B^2|}\). Apply this with the transformed affine linear term and the square root in (Q3), then drop the fixed transformed constant. This argument is uniform even near a zero of a conjugate linear form. The same calculation with the identity embedding gives the first height \(f_P=|\ell_P|\) to bounded error from \(\sqrt\lambda\).

The prescriptions \(f_P,g_P\) agree on intersections. On the common rational subspace the two linear square roots of the same quadratic agree up to a sign, so the conjugated forms do too. They are invariant under \(G'\) by the identical reasoning and rationality of the group. Choose generic \(\theta_j\) so that on each three-plane at least one of the displayed real linear parts is independent of \(\ell_P\), possible since a coefficient ratio moved. Choose the \(d_j\) generically so all linear pieces of \(g_P\) on that three-plane are independent of \(\ell_P\). For each of the finitely many patterns of signs failure is a proper linear condition on the weights. No such independence is required on a two-plane.

### 4.4. The grid

Prescribe \(f_P,g_P\) on the relevant closed sectors of these finitely many rational planes and three-spaces as in §4 of [RE](rational-end.md), cutting by all the sign choices in (Q3). The first coordinate stays positive away from the origin on the prescribed sectors by LC5. Refine to an invariant pointed fan and subdivide by flags. Assign two further coordinates \(a_4,a_5\) by indicators of the face dimensions four and five. They vanish on the prescribed sectors. Choose \(f,g\) on the other rays freely by orbit, keeping \(f>0\). In every full flag the first three rays have rank two in their \((f,g)\)-values. If the three-face belongs to a prescribed sector this follows by the independence there. Otherwise its own barycentric ray is free to assign, since every prescribed sector is a subfan. Its orbit differs from those of the first two rays. One generic choice therefore works. Now give the remaining height \(h\) generic invariant values on the rays. The resulting map
\[
                            (f,g,h,a_4,a_5)
\]
is linear invertible on every full flag cone. For each large-component label \(m\) of numerical value \(\lambda\), the vector \(v=x_i-x_0\) above is a bounded distance from \(m-c\), up to the finite group. It follows by Lipschitz continuity that on such labels
\[
 |f(m-c)-\sqrt\lambda|+|g(m-c)-g_{\rm num}(\lambda)|
                          +|a_4(m-c)|+|a_5(m-c)|\le C .
\]


Use the R6 filtration with height \(\lfloor h(m-c)\rfloor\), preserving the small components separately. Put their bases at the corresponding representative fold points. Put each remaining layer of height \(l\) and energy \(\lambda\) at
\[
                  (\sqrt\lambda,g_{\rm num}(\lambda),l,0,0).
\]
The rank count and bounded occupancy after flooring are exactly the R6 argument. A mark edge between remaining layers gives a pairing through the mark of some two large probes in the respective joint spaces, by spanning and linearity. It therefore gives a bounded difference of their folded \(g\)-values and hence of the two \(g_{\rm num}\) values. This is the needed edge bound even when the embedding \(\tau_j\) is discontinuous. The two probes need not lie in the indicated height windows. As in R6 the height difference instead follows from the adjoint filtration inclusions. The mixed and small edge bounds follow in the same way using the remaining coordinates of the fold. This proves Q5S.


## 5. Why all compatible polynomial multipliers can lose the last angle

The following example is a counterexample to a potential **arithmetic inference** from RI and R3. It is a finite rational wall system, not a claimed example of a heat manifold realizing those formal poles. In nonsingular dimension five compatibility with the exceptional translations, even for every polynomial in a full-transcendence-degree algebra, need not recover the remaining angle on the degenerate three-plane. There can be unboundedly many long step components of one joint label inside a single coercive cone.

Use coordinates \((a,u,v,w)\) with \(w\in\mathbb R^2\), and the rational nonsingular quadratic
\[
                        q=a^2+2uv+|w|^2 .
\]
Write \(B\) for its polar pairing. Put
\[
 b=(2,0,0,0),\quad z_\infty=(0,0,1,0),\qquad
 z_p=(0,1,-|p|^2/2,p),\quad
               p\in\{(0,0),(1,0),(1,2)\}.
\]
Take the finite wall normals \(b\) and \(b+2z_i\) with \(i=\infty\) or one of the three displayed \(p\)'s. They are integral, all non-null of square four. They can all be positive losses in a common open ordering direction, since their \(a\)-entries are positive. Allow their negatives too. For each normal \(h\) impose
\[
                P(x)=P(x-h)\quad\text{on }2B(h,x)=q(h).
                                                               \tag{QE}
\]
Write \(\mathcal A_{\rm wall}\) for all polynomial solutions. Reflection about the origin preserves this algebra. It has full fraction field since the product of the affine wall equations for both signs times any polynomial satisfies (QE). Likewise its even part has the full even invariant field, by taking the squared product and even polynomials.

On
\[
                  A_i=\{a=1,\ B(z_i,x)=0\}
\]
both wall operations are available. Subtract \(b+2z_i\) and then add \(b\). Their composition translates by \(-2z_i\) and preserves \(A_i\). Every compatible polynomial is therefore constant on each entire real line parallel to \(z_i\) in \(A_i\), by one-variable polynomiality. On \(A_\infty\) we have \(u=0\) with quotient coordinate \(w\). On \(A_p\) the relations and quotient coordinate are
\[
             v=|p|^2u/2-p\cdot w,\qquad t_p=w-up,\qquad
                               q=1+|t_p|^2 .
\]
Thus a compatible polynomial restricts to a polynomial of \(w\) on \(A_\infty\) and one of \(t_p\) on each \(A_p\). At \(A_p\cap A_\infty\) these must be exactly the same polynomial, since \(w=t_p\) ranges over the whole plane.


At \(A_p\cap A_{p'}\) the quotient coordinates instead satisfy
\[
   t_{p'}=t_p-\frac{2(p-p')\cdot t_p}{|p-p'|^2}(p-p').
\]
Every \(t_p\) occurs by solving first for \(u\). Hence the common polynomial is invariant under reflections with normals \((1,0)\) and \((1,2)\). Their product is a rotation with cosine \(-3/5\), of infinite order since twice its cosine is not an integer and would be a rational algebraic integer at finite order. In coordinates \(w_1\pm i w_2\) each invariant monomial must have equal exponents. This proves
\[
               \mathcal A_{\rm wall}|_{A_\infty}
                              =\mathbb C[\,|w|^2\,] .
\]
The reverse inclusion uses \(q\) itself. The same conclusion holds for the even part.

For a lattice count take \(R=5^N\) and the integral two-vectors \(w_j\) given as complex numbers by \(5^N((3+4i)/5)^j,\ 0\le j\le N\). They have common norm \(R\) and are distinct since the angle has infinite order. In one fixed closed sector of opening less than \(\pi/3\) there are unboundedly many along a subsequence by finite covering. Include for each such \(w_j\) the full segment
\[
                   (1,0,v,w_j),\qquad v\in 2\mathbb Z,\quad
                                      0\le v\le R .
\]
All have energy \(1+R^2\) and the same values of **all** compatible polynomials. The fixed step \(2z_\infty\) gives arbitrarily long simple paths on every segment. Their union over \(N\) lies in one positive coercive convex cone, for example \(a\ge0,\ 0\le u\le w\cdot e,\ w\) in the sector, \(0\le v\le2w\cdot e\), with \(e\) the sector bisector. On this full-dimensional cone \(|x|^2\le6q(x)\). The number of labels at one joint value thus exceeds every fixed multiple of \(R\) along a subsequence.

It is impossible to put all these segments into boundedly many cells per unit of a single Lipschitz height while assigning all other coordinates, up to bounded error, solely from the common joint polynomial values. Indeed the height diameter on this ball is \(O(R)\), whereas the number of labels divided by \(R\) is unbounded. This disproves the proposed direct analogue of the one-height layer count in this abstract class. It does not disprove a five-dimensional orthogonal grid by different methods. A geometric proof could still constrain which degenerate wall configurations can occur as actual poles.


## 6. A transverse criterion for the nonsingular case

The two-normal version of [AT11](review-angle.md) needs one further step. A negative height keeps competing lifts inside a single null hyperplane, but no longer keeps them on a single exceptional wall. The resulting *three*-dimensional transverse space can still be handled if its finite list of binary sections has finite identifications.

Let \(d=5\), with nonsingular \(S\). Use \(B\) for the polar pairing of \(q\). For each large probe index choose a same-joint-value witness \(y\) from (Q1) within bounded distance, allowing a finite group transform. Here \(c=0\) by LC. The linear direction space of (Q1) contains \(z\) in its radical. Take the rational affine hull as in §4 and retain only directions with positive coercive labels. There are two possibilities.

* A rational plane \(P\subset z^\perp\) with radical \(z\), whose positive part is a rank-one form. A lower-dimensional hull containing \(z\) has no positive directions.
* A rational three-space \(P=\langle z,b\rangle^\perp\) for a non-null rational \(b\perp z\). Its projection to \(W_z=z^\perp/\mathbb R z\) is a nondegenerate binary plane \(D_P\). The form on \(W_z\) is nondegenerate of dimension three.

Use the finite list of such \(P\)'s including all group transforms. In making this list include all consistent choices of a color from RE and a listed null direction \(z\) perpendicular to its two normals in (Q1), whether or not the resulting affine space already occurred as a witness. For simultaneous positive directions in two binary-type spaces, the following are the *full* identifications. If \(z,z'\) are the same line, only the same three-space gives a full identification. If they differ, an intersection of dimension two projecting isomorphically to both binary planes identifies those planes by a rational isometry. Include also the finite symmetries. All other intersections will require only finitely many points on the two unit conics.

**Theorem Q5B.** If the full identifications generate only finitely many maps between each pair of binary planes then the sharp grid holds. In particular this applies when no binary plane in the list has form proportional to a rational quadratic in a rational basis. It allows arbitrary multiplicities. The condition cannot be deduced just from the number of ambient coordinates and non-nullity of the pole normals, by the example in §5.


### 6.1. The transverse height

Use group-invariant norms and a finite set \(\mathcal V\) of directions closed under the group and negation. Include representatives of the null lines, a basis, all exceptional normals, and bases of \(P^\perp\) for all the chosen rational spaces, with orthogonality for \(B\). Include all differences of group-transformed single alphabet steps. Finally include every bounded lattice difference needed for the initial and terminal test offsets and for differences between a tested endpoint and its nearby exact witness, as in AT11. All such differences occur in a fixed-denominator lattice. Set
\[
                   h_z(y)=-\min_{\substack{v\in\mathcal V\\
                                             B(v,z)\ne0}}
                                                      |B(v,y)|.
\]
Use this height on positive sectors of each \(P\), again with fixed angular margin. The height has nonzero slope along \(z\) on each piece. At a common positive point of two spaces with distinct null lines, both prescriptions are zero. Indeed \(z\) cannot belong to \(P'\), since it is null and orthogonal to that positive point, and a nondegenerate binary space has no nonzero null vector orthogonal to a positive vector. The same assertion is immediate on a rank-one plane by its radical. Thus some basis vector of \((P')^\perp\) pairs nontrivially with \(z\). This also proves that intersections of dimension two with different radicals in two binary-type spaces and a positive point project isomorphically to both binary planes. A common positive point with a rank-one plane imposes at most one projected line in each binary plane, since the projection of the rank-one plane has rank at most one there.

For a fixed \(z\), use all \(D_P=P/\mathbb R z\) in \(W_z\), including the positive one-dimensional spaces. For each possible span \(V\) of the images in \(W_z\) of any subset of \(\mathcal V\cap z^\perp\), and every pair \(D,D'\) on this list for that \(z\), mark the unit positive directions of
\[
                           D\cap D'\cap V^\perp                  \tag{Q4}
\]
whenever this intersection is one-dimensional. Mark also the finitely many positive unit directions of lower-dimensional intersections between different null lines, and at least one point in each component of every binary unit conic. Close the markings under the full identifications. This is a finite set by hypothesis.


On each binary plane set \(t_P(y)\) equal to \(\sqrt{q(y)}\) times the distance of its positive unit projection from the nearest mark on the same component of the conic, with length element the square root of the absolute induced quadratic. On a one-dimensional image set \(t_P=0\). The prescriptions agree at actual positive intersections by construction. Use the fold
\[
                 \mathcal F=(\sqrt q,t_P,h_z,0,0)
\]
on these sectors, extending to a homogeneous invariant Lipschitz fold on all five coordinates, with nonpositive third coordinate everywhere. The extension is as in AT10–AT11. To check the point relevant here, split the conic arcs at marks and distance midpoints. On each closed angular piece of a binary plane the first two functions have Lipschitz inverse in the quotient. The third height controls its kernel direction by the nonzero longitudinal slope. On two-dimensional faces either the first pair alone controls differences or the projection to the binary plane lies on a ray and the whole triple is linear and injective there. In an equivariant flag subdivision, when adding a new ray in dimension three one therefore has a common direction near the negative height axis separated from all secants of the first kind. Avoid also the finitely many planes from the second kind. The new vector plus the old secant has a uniform lower bound in terms of their two lengths. In dimensions four and five add one new indicator coordinate each, as in §4. This gives bi-Lipschitz bounds on finitely many full cones and the needed lattice occupancy estimate.

### 6.2. The endpoint argument

Use the height filtration of AT11 with penalty \(K\) sufficiently large and indices \(l\le0\). A generator of cost \(k\ge1\) pairing with a large probe has a reference lifted endpoint boundedly close to a same-joint-value witness \(y\) as in (Q1). Orient all lifts so that their starts are at bounded distance from the same starting probe label. For this witness, the height slack yields
\[
               -h_z(y)\ge Kk-C(1+k),\qquad
                         |y|\ge c_0 Kk.
\]
Here the formula for \(h_z\) can be used at the affine \(y\) up to a bounded error by comparison with \(y-x_0\in P\). Throughout, the actual bound from LC5 for the reference witness gives \(q(y)\ge c_1 |y|^2\) at large norms. The constants \(c_0,c_1\) are independent of the word and of a sufficiently large penalty.

For any other lift, the difference of its endpoint from \(y\) is a sum of bounded increments in \(\mathcal V\). These are the reference endpoint offset, the difference of the starting offsets, and the differences of corresponding steps. Every individual increment \(v\) satisfies \(|B(y,v)|\le C_2(1+k)\). For the two endpoint offsets use equal quadratic values at the respective ends. For the step differences subtract the two energy-change formulas at that step and move both starting points to \(y\) at cost \(O(1+k)\). Thus every increment lies exactly in \(z^\perp\) by the height bound. Consequently the alternative endpoint \(x\) lies in \(z^\perp\), has \(q(x)=q(y)\), and satisfies \(|x-y|\le C_3(1+k)\).


The additional polynomial tests of RE are essential here. The common joint value forces \(x\) to satisfy at least one of the codimension-two affine colors of RE whether or not \(x\) is an actual leading label. Both of its normals belong to \(z^\perp\), since their pairings with \(y\) are \(O(1+k)\) and those normals are in \(\mathcal V\). Thus the projection \(\bar x\) to \(W_z\) belongs to a fixed affine translate of some \(D'\) from our list, while \(\bar y\) lies in a fixed translate of \(D\). The choice of rational affine hull is legitimate because \(x\) is rational. Both are boundedly close to the corresponding *linear* subspaces. Nonpositive directions are impossible by the angular margin. Write \(R=\sqrt{q(y)}\), comparable to \(|y|\).

Take \(V\) the span of projected increments. Then \(\bar x-\bar y\in V\). The two vectors divided by \(R\) are \(O(1/K)\)-close to (Q4), by the bounds on their separation, the affine offsets and the pairings with the increments. This follows by solving a finite list of linear systems on the orthogonal complements of their kernels in any auxiliary Euclidean metric. For \(K\) large there must therefore be a positive direction in (Q4). If (Q4) is two-dimensional then \(D=D'\) is binary and \(V\perp D\), so \(\bar x-\bar y\) is bounded because both points are boundedly close to the same nondegenerate plane. Their transverse height values differ by \(O(1)\).

Otherwise let \(e\) be the nearby positive unit vector in the one-dimensional (Q4). It is a mark. In the decomposition orthogonal for the induced form on \(W_z\) the two points have the same first coefficient,
\[
                \bar x=t e+x_1,\quad\bar y=t e+y_1,\quad
                  x_1,y_1\perp e,\qquad q(x_1)=q(y_1).
\]
Here \(t\) is positive and comparable to \(R\), and \(x_1,y_1=O(R/K)\). The two remainders lie at bounded distance from \(D'\cap e^\perp\) and \(D\cap e^\perp\), respectively. These spaces are zero or non-null lines. If one is zero or the line signs are opposite, both remainders are bounded by their common quadratic value and the bounded offsets. In the remaining case choose unit generators of the two lines of the same sign \(\epsilon=\pm1\). The absolute coefficients \(s_x,s_y\) in their respective bounded-offset decompositions satisfy
\[
                    |s_x^2-s_y^2|\le C_4(1+s_x+s_y),
                       \qquad |s_x-s_y|\le C_5 .
\]


Near that marked direction the angular distance formula for a vector with coefficients \(t,s\) in its binary plane is
\[
     \begin{cases}
       \sqrt{t^2+s^2}\arctan(s/t), &\epsilon=1,\\
       \sqrt{t^2-s^2}\operatorname{arctanh}(s/t), &\epsilon=-1 .
     \end{cases}
\]
The nearest mark is \(e\) by taking \(K\) large enough for this finite collection. These expressions are uniformly Lipschitz for \(s/t\) sufficiently small. Therefore the folded second coordinates of all alternative endpoints are within a bounded distance of the reference value. In passing to the fold one can first subtract the relevant fixed affine offsets to get vectors actually in the prescribed spaces, and use the Lipschitz estimate. This proves the endpoint assertion replacing the single-plane reflection calculation of AT11.

### 6.3. The last count

For the large probes at one joint value, index transverse coordinates by their exact witnesses translated into the linear spaces. In the binary case \(P=\langle z,b\rangle^\perp\) one can subtract \(b/2\): the first affine equation is \(B(b,y)=q(b)/2\), and \(B(z,y)=0\) is the only other independent equation. The translated quadratic value is precisely \(\lambda-q(b)/4\). Thus for each fixed color one obtains a single radius, not an interval of squared radii of width \(O(\sqrt\lambda)\). In the rank-one cases the transverse value is zero.

As in AT11, any interval of fixed length on the transverse coordinate contains boundedly many distinct transverse values at high energy. On each of finitely many conic arcs the corresponding quotient points lie on an arc of bounded length at a radius tending to infinity. They belong to the projection of a fixed-denominator lattice along the rational line \(z\), hence to a lattice in the quotient. Three points would have area tending to zero whereas three different points of the nondegenerate conic are noncollinear and have area bounded below by the exterior lattice. A fixed threshold for neighboring transverse values therefore gives classes of uniformly bounded diameter. The generator endpoint bound, applied through common joint lifts of pairings with the probes, makes each generator after small-component subtraction belong to just one class. All these class spans reduce the filtration, with the same proof as AT11. The layer positions can use the frequency radius, the transverse class value, the height index, and zeros for coordinates four and five. The occupancy and mixed-edge arguments of AT11 apply with joint projections. For an edge between two remaining classes take a nonzero pairing between projected generators and expand their small-component subtractions. A term is either a generator or a small probe whose center is boundedly close in the transverse coordinate to that generator's lifted endpoints. A single common lift including the intervening mark controls the two transverse class coordinates. This proves Q5B.

For the arithmetic sufficient condition, every cycle acts rationally and preserves the binary quadratic. If the latter is not proportional to a rational form, split its entries over the rationals to get at least two independent rational forms preserved simultaneously. Its rational isometry group is finite. Indeed it commutes with a nonscalar endomorphism self-adjoint for the nondegenerate form, obtained by applying the inverse form to one independent preserved symmetric form. In dimension two the centralizer of a nonscalar matrix consists of its linear polynomials, so those commuting isometries are self-adjoint and square to identity. This gives at most four choices, including in the repeated-eigenvalue case. All transport families between any two vertices of this finite graph are then finite by comparison with a fixed path.


## 7. Arithmetic rigidity of an infinite transverse transport system

The potential nonsingular exception in Q5B has a particularly restrictive action matrix. Either \(S\) is proportional to a rational form or
\[
                      S=\lambda S_0+\mu\,v v^\mathsf T         \tag{Q5}
\]
with \(S_0\) rational symmetric and \(v\) rational, and \(\lambda,\mu\) independent over the rationals. In the second case the hyperplane \(v^\perp\) in the ordinary dual pairing is nondegenerate for \(S\). The rational coefficient span of \(S\) therefore has dimension at most two. In particular the sharp grid follows for *every* full-phase five-dimensional system with coefficient span of dimension at least three.

To prove this, suppose an infinite system occurs. Ignore the explicit finite symmetry group in the transports: its elements act by automorphisms on the list and can all be moved to one side of a composition. Hence a connected component of the ordinary graph has infinitely many transports. Each binary form there is proportional to a rational form by §6.3. For an edge between distinct three-spaces \(P,P'\), let \(U=P\cap P'\). This is a rational two-plane on which \(q\) is nondegenerate. The projection of \(U\) to each binary quotient is a rational isometry. Along the component the scalar of proportionality is therefore common, up to rational factors. Choose a real scalar \(\lambda\) with this property, from the rational span of the entries of \(S\), using any nonzero evaluation on a rational vector in such a plane.

Split
\[
               S=\lambda S_0+\sum_{j=1}^k\lambda_j S_j
\]
in a rational basis of its entries, with rational symmetric coefficient matrices. On each three-space \(P\) of this component every \(S_j\), \(j>0\), restricts to zero, since its rational radical direction \(z\) also pairs to zero on \(P\) in every coefficient form. Each \(T_j=S^{-1}S_j\) preserves \(P\). Indeed \(P=\langle b,z\rangle^\perp\) with \(b,z\) rational, so the equations \(B(b,P)=B(z,P)=0\) hold coefficientwise. Thus \(T_j\) preserves each edge plane \(U\), and its restriction there is zero by nondegeneracy. It follows that every \(S_j\), \(j>0\), kills the span \(L\) of all these edge planes.


If the restricted form on \(L\) had rank at most three, all transports in a closed walk would be trivial. Indeed at an intermediate vertex \(P\) two consecutive edge planes either coincide, or they span \(P\) inside \(L\). In the latter case their transport consists of shifting representatives by a multiple of the radical \(z\) of \(P\). This radical belongs to \(\operatorname{rad}L\). For if the quotient \(L/\operatorname{rad}L\) had dimension three and the image of \(P\) were the entire quotient, then \(q|_P\) would have rank three. Its image must therefore be two-dimensional, as it contains the projection of a nondegenerate edge plane. The claim follows, also for quotient dimension two. Thus along the walk the edge representatives have constant image in \(L/\operatorname{rad}L\), giving the identity upon return to a nondegenerate edge plane. This contradicts infinitude.

So \(L\) has restricted rank at least four. If \(L\) has dimension five then all \(S_j\) for \(j>0\) vanish. Otherwise \(L\) is a nondegenerate rational four-space. Every other coefficient matrix annihilates it and is therefore a rational multiple of \(v v^\mathsf T\) for a fixed rational normal covector \(v\). This proves (Q5). This argument gives a sufficient condition using \(S\) alone, without computing the actual formal pole list.


## 8. Principal symbols force asymptotic action support

RI has a further consequence for the actual leading labels. Let \(\mathcal C\) be the attained cone of the classical action coordinates, with the ambiguity lifted in a fixed angular frame as in [MO](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/monodromy.md). Let \(\mathcal G=\langle G_0,-I\rangle\) in the notation of R8. Then
\[
   \lim m_j/R_j\ \in\ \mathcal G\mathcal C
   \quad\text{if the }m_j\text{ are actual leading labels},
     \quad R_j\to\infty,\quad m_j/R_j\text{ converges}.           \tag{Q6}
\]
Here and below the right side uses every classical lift, so it is enough to know the action coordinates on one dense family of regular pieces.

**Identifying the principal symbols.** Let \(r\) be a word multiplier and \(r_{\rm top}\) its top homogeneous part of degree \(k\). In a fixed angular projection chart its differential operator has principal symbol \(r_{\rm top}\) evaluated on the actual actions. To see this, take the real principal-symbol convention in which \(-i\partial_{\theta_j}\) has symbol the \(j\)-th angular momentum. On each nearby full-dimensional regular torus use the projected angular coordinates in a full-rank position patch. The actual covector of a state, pulled back via this projection with action fixed, has components exactly \(I\), by the tautological one-form. The principal symbol is constant on generic tori by its Poisson commutation with the geodesic energy and density of the geodesic line. On the patch its Laurent expansion in angles has leading coefficient \(r_{\rm top}(I)\) and all remaining terms strictly lower. The constancy therefore identifies its value.

For detail on changing the reference torus in this argument, only finitely many rational coefficient expressions and leading terms occur for a given word. They are calculated on the same coordinate patch as in LC and QL using nonzero coefficient germs in the actions. The leading data of the word multiplier are locally constant in the actions. Indeed for generic action values in the same leading chart the diagonal polynomial acts on all reached eigenvectors by their flag values. One may choose a single echelon simultaneously for the word and the Laplacian, using self-adjoint real words as in R9. The finitely many needed labels for polynomial interpolation persist on a common open set. To avoid any dependence on the choice of that echelon one can proceed as follows.


Keep a sufficiently small regular patch on which the finitely many coordinate determinants and coefficient denominators have the same leading monomials, as is possible for the generic rational chart in LC. Use denominators from the coordinate gradients and angular cometric only. Differential words introduce powers of these denominators. On every nearby torus the same \(Q\) is the diagonal of \(L\). A nonzero shift of highest weight of a commuting word is impossible by the generic commutator comparison with \(Q(x+w)-Q(x)\). Thus the word is triangular, and its coefficient at shift zero is a polynomial in \(x\) of bounded degree varying continuously with the chosen action value. It is a finite coefficient computation in the fixed denominator expansions. For each \(m\) in the positive monoid of the independent top shifts, the product of the corresponding multipliers has the same leading exponent throughout the patch. Its spectral component at \(Q(m)\) has that leading exponent by triangularity. Hence the diagonal number for the word at \(m\) belongs to the fixed finite spectrum of its restriction to the reached \(Q(m)\)-space. It is therefore constant in the action value. Monoid interpolation proves constancy of the entire polynomial. This proves the principal-symbol identification on an open phase patch, without requiring any eigensection to remain in a selected line of a repeated eigenspace.

**Joint approximation.** Take finitely many homogeneous polynomials \(p\) separating the \(\mathcal G\)-orbits, including the squared norm in an invariant positive scalar product. By R9 write their centered versions as ratios of real self-adjoint commuting word multipliers \(a_p/b_p\). Denote their principal forms by \(A_p,B_p\) on phase space and \(a_p^0,b_p^0\) on label space. On the regular phase patch they are \(a_p^0(I),b_p^0(I)\) and \(a_p^0=b_p^0 p\). These identities can be continued without a choice of branch. Take the joint polynomial tuple of all \(a_p^0,b_p^0\) and also \(q\), and take the product of squared distances of the actual principal-symbol tuple from its classical evaluations over the finite ambiguity group. As a polynomial in the actual tuple the coefficients of this product are invariant polynomials of the actions, hence globally analytic by AX. The product vanishes on the initial open patch, thus everywhere. At every state the principal-symbol tuple is therefore the joint polynomial tuple at some real lift of the actual classical actions.


Let \(m_j/R_j\to u\ne0\). Choose unit simultaneous eigenvectors with these leading labels, possible by the common flag. On them all the operators in the finite tuple, rescaled by \(R_j^{-k}\) in order \(k\), have eigenvalues tending to the corresponding top polynomials at \(u\). There is a classical state where these limiting values are attained simultaneously.

Here is a direct verification. Otherwise the sum of squared distances of the real principal symbols to their target values has a uniform positive lower bound on phase space, by ellipticity of the included kinetic symbol and compactness of the base. Freeze all principal coefficients in small coordinate boxes. For a cutoff supported in each box the sum of squared operator norms of the frozen principal parts minus their targets is bounded below by the same constant times the cutoff vector norm squared, by the Euclidean Fourier transform in variables rescaled by \(R_j^{-1}\). Take a partition with sum of squared cutoffs one. For each fixed partition the rescaled lower-order terms and cutoff commutators tend to zero by the elliptic Sobolev estimates \(\|\psi_j\|_{H^k}=O(R_j^k)\) on Laplace eigenvectors with \(Q(m_j)=O(R_j^2)\). Replacing the frozen top coefficients by the actual ones has total squared error at most a fixed constant times the square of their common modulus of continuity on the boxes, by the same estimates and sum-of-squares partition. Use a fixed finite atlas and refine the boxes inside it, so the norm-comparison constants remain uniform. Taking sufficiently small boxes and then large \(j\) contradicts the lower bound.

If all \(b_p^0(u)\ne0\), the principal-symbol identification above and the separating ratios show that \(u\) is a group translate of an attained lift. For arbitrary \(u\), choose arbitrarily small positive combinations \(v\) of the independent top shifts avoiding the finitely many top denominator zeros at \(u+v\). The labels \(m_j+\sum_i \lfloor R_j v_i\rfloor t_i\), with \(v=\sum_i v_i t_i\), are attainable by multiplying the original eigenvector by the corresponding gradient monomial and retaining the leading spectral component. Apply the preceding argument to \(u+v\). Closedness of the lifted image on bounded sets in MO1 and finiteness of the group give (Q6) by taking \(v\to0\). This last perturbation uses the attained-label property, absent from a bare set of arithmetic labels.

The same proof works when the invariant field construction uses a smaller group than the full alphabet symmetry group: the group in (Q6) can always be enlarged after the argument. Thus a coarse cone obstruction can be tested using any symmetry group already used for joint path lifts.


## 9. A rank-two sign square always has a commuting quantization

The next observation uses the finite-spectral and finite-geodesic-signal hypotheses, in addition to the full-phase chart. It is useful in (Q5) and also independently of dimension.

**Theorem QR.** Suppose a rational sign line of the classical action representation over the invariant coefficient field gives the globally defined nonnegative quadratic \(K=\tfrac12 B_x(p,p)\), with generic fiber rank two. Then the divergence operator of this tensor in the original Riemannian volume commutes with the scalar Laplacian. More precisely the original vertical cometric in the orthogonal splitting over the regular leaves is pointwise a scalar multiple of the intrinsic leaf cometric, with the scalar constant on each leaf.

The proof has three parts. A local calculation imposes a differential inequality on the anisotropy of the induced metric. The compact rank-two leaves give a uniform bound on that anisotropy, including near singular leaves. A weighted maximum then forces it to vanish.

### 9.1. Round intrinsic leaves and the determinant

A good regular leaf is compact with finite fundamental group by [SC1](signs.md) §2, with all its intrinsic geodesics periodic at a common period. One must justify the round-leaf conclusion, since only a single sign is specified and the other actions need not split. When a generic conormal label has stabilizer acting trivially on the complementary angular space, the compact angular action near this conormal has dimension at least \(d-1\) by MO2. The coisotropic argument of [SC §§3–4](signs.md) gives a cohomogeneity-one isometric circle on the lifted leaf. Its roundness follows from the same meridian and Laurent calculation. Section 9.4 treats the possible larger stabilizer. We use that conclusion first.


Normalize the common intrinsic radius to one by scaling \(K\) on a good patch. Its constancy locally follows from the common geodesic period and the discrete possibilities after doubling the period on the universal cover. On a foliated box take unit sphere coordinates \(n\) along the leaf and transverse coordinates \(y\). Such coordinates are analytic by the leaf exponential with an analytic moving initial frame. Write \(M=n\times p_n\) and \(\zeta\) for the transverse momentum. In the following formulas \(B\) denotes the inverse of the local vertical coefficient matrix \(A\), not the ambient tensor. Commutation with \(|M|^2\) and positive definiteness imply
\[
       2H=g^{ij}(y)(\zeta_i+C_i(y)\cdot M)
                    (\zeta_j+C_j(y)\cdot M)+M^t A(y) M ,
                      \qquad B=A^{-1}>0 .                       \tag{Q7}
\]
Indeed each leafwise coefficient is a round first integral of degree zero, one or two in momentum and hence a constant polynomial in the angular momenta. The local plane proof is in signs §16.1. Completing the square gives (Q7). Positivity for every \(M\) follows by going around the whole universal sphere and taking \(n\perp M\). To justify using all \(n\) on a compact regular leaf, the local forms on overlapping plaques transform by changes of transverse coordinates and by rotations or reflections depending only on those coordinates, since they identify round metrics. In particular the vertical cometric after square completion is intrinsic: it is the inverse of the original metric restricted to the leaf. Its expression \(M^t A M\) extends on the compact universal leaf by analytic continuation from one chart, independently of any transverse trivialization.

On this box the determinant of the full cometric relative to a round vertical volume and transverse coordinate volume is
\[
                         \det(g)\det(A)\,n^t B n.
\]
The original gradient expressions continue polynomially in \(n\) on a complexified unit sphere. Indeed each has a fixed finite frequency list on every unit great circle by the regular phase formula for the sign norm and continuation. Such a function is polynomial on the sphere. Split into antipodal parities and homogenize to the largest corresponding degree. On each two-plane the homogeneous extension is a polynomial from the circle expansion. Therefore it is polynomial globally by interpolation on coordinate lines, each contained in a two-plane. A finite set of evaluations on a small open sphere patch suffices to recover its coefficients in a fixed basis of this space, so the continuation depends analytically on transverse coordinates.


Where \(B\) has unequal eigenvalues the complex divisor \(D=n^t B n=0\) in \(n^t n=1\) is smooth at every real parameter \(y\), because the derivative in \(n\) cannot vanish there for invertible \(B\). The determinant order is one. Thus the divisor must be characteristic by [SI](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet22/sphere_inertia.md), since the original finite spectral gradient identities and full-rank tuple continue with the polynomial expressions. This application uses only generic points of each local component. By continuity it applies at the special complex directions used next.

Let \(b_1\le b_2\le b_3\) be the positive eigenvalues of \(B\). At a point with \(b_1<b_3\) choose orthonormal eigenvectors \(e_i\). Denote by \(\nabla_i B\) the derivative along the transverse horizontal frame from (Q7), including its infinitesimal angular rotation. The horizontal part of the cometric evaluated on \(dD\) is the transverse norm square of \(n^t(\nabla B)n\), complex bilinearly. The vertical part is
\[
            4(n\times Bn)^t A(n\times Bn)
              =-4\det A\, (n^t B^2 n)^2 \qquad(D=0),
\]
by the determinant identity for a cross product. Substitute \(n=e_3/\sqrt{b_3}+i e_1/\sqrt{b_1}\), normalized to have bilinear square one. The common fourth power of the normalizing factor cancels. Taking the real part of the characteristic equation gives
\[
 \left|\frac{(\nabla B)_{33}}{b_3}
                 -\frac{(\nabla B)_{11}}{b_1}\right|^2
     =\frac{4(b_3-b_1)^2}{b_1b_2b_3}
                      +\frac{4|(\nabla B)_{13}|^2}{b_1 b_3}.    \tag{Q8}
\]
These norms use the transverse cometric \(g^{ij}\). The two diagonal terms are the differentials of the corresponding Rayleigh quotient functions in any locally continued orthonormal frame at this point, even at a multiple eigenvalue. The rotation term does not affect the diagonal in an eigenframe.


### 9.2. Uniform control up to singular leaves

The rescaling to unit radius in (Q7) can be taken on each connected regular component. For estimates across components retain the unscaled intrinsic cometric. Its radius \(R\) is bounded above by a fixed multiple of the common period of the root, since a double period works on its sphere cover. Write \(b_i\) as in (Q7) for the moment, so the two nonzero eigenvalues of the **unscaled** ambient tensor relative to the original metric are \(R^{-2}\) times the two vertical inverse-comparison eigenvalues below.

For any smooth nonnegative tensor on a compact Riemannian manifold the square roots of its ordered metric eigenvalues are uniformly Lipschitz. In fact along a unit-speed geodesic test its values on unit parallel covectors. The scalar second derivatives are bounded uniformly, so the first derivative is bounded by a constant times the square root by the nonnegative Taylor estimate. Taking the min–max descriptions after identifying the cotangent fibers by parallel transport preserves that Lipschitz bound. The same proof at an eigenvector bounds the derivative of the square root of the corresponding Rayleigh quotient in any unit extension, since the terms from differentiating the unit extension vanish there.

On the intrinsic leaf cover take
\[
                    n(t)=e_1\cos t+e_3\sin t .
\]
The speed in the original induced metric is \(\sqrt{b_2}\), since the meridian angular momentum lies on \(e_2\). The two positive eigenvalues of the unscaled tensor are
\[
           R^{-2} b_2,\qquad
           R^{-2}\big(\cos^2 t/b_3+\sin^2 t/b_1\big)^{-1}.
\]
Indeed the vertical plane corresponds to the angular momentum plane perpendicular to \(n\), on which one diagonalizes the restriction of \(A\). Test the sum of the ordered square roots, so no ordering problem occurs. If \(b_3\ge2b_1\), at \(t=\arctan\sqrt{b_1/b_3}\) the second unscaled comparison factor inside \(R^{-2}\) is \((b_1+b_3)/2\). Thus
\[
          (1-\sqrt{3/4})\sqrt{b_3}
                    \le C R\sqrt{b_2}\sqrt{b_1/b_3}.
\]
It follows that \(b_3/b_1\) is uniformly bounded on all good leaves, since \(b_2\le b_3\) and \(R\) is bounded. The largest \(b_3/R^2\) is bounded by the ambient tensor bound, by testing at \(n=e_1\).


At a point with \(n\perp e_3\), test the Rayleigh quotient along \(M=e_3\) in the horizontal variation. Its value is \(b_3/R^2\) and its derivative is the derivative of \(B_{33}/R^2\). For the latter formula the unit vector in the angular momentum plane can be continued in a moving orthonormal frame perpendicular to \(n\). At the initial point it is an eigenvector, so terms from the motion of the frame do not affect the derivative. Extending the leaf covector to the full tangent space by annihilating the original horizontal lift gives the same Rayleigh quotient for the ambient tensor. The preceding Lipschitz estimate therefore gives
\[
                        |(\nabla B)_{33}|\le C R\sqrt{b_3}.
\]
The transverse norm is unchanged under foliation transport since the horizontal inverse metric in (Q7) is a function of the transverse coordinates only. One can thus do the test at any suitable point of the good leaf by continuing the initial sphere frame along a leaf path; transition rotations conjugate the matrices and preserve the estimate for every chosen extreme eigenvector.

These inequalities extend to the entire maximal-rank locus. Indeed good points are dense and open there. The intrinsic Gaussian curvature is locally constant there since it is continuous and on good neighborhoods belongs to the same discrete positive set determined by the common period. The normalized round charts and the vertical and transverse coefficients of (Q7) therefore exist locally throughout this locus. The inequalities for extremal eigenspaces at eigenvalue crossings can also be obtained on an arbitrary regular plaque by testing its continued analytic vertical metric along a fixed good leaf limit. For explicitness a simpler derivative bound at crossings follows by local Lipschitz continuity of the extremal function \(\sqrt{b_3}/R\) with the same constant in the transverse metric. On an open dense subset of constant multiplicities its differential has the preceding bound. The complement is a proper analytic rank-drop set locally, of measure zero. The extremal function is locally Lipschitz before the uniform bound, by the smooth local matrices. The almost-everywhere bound implies the same Lipschitz estimate by integration on lines and approximation. Any smooth Rayleigh test touching it from below inherits the derivative bound.

### 9.3. A weighted maximum

Put \(u=\log(b_3/b_1)\). It is bounded by the preceding argument. At any approach to a singular-rank point the smaller positive unscaled eigenvalue tends to zero. Since it is at least \(b_1/R^2\), comparability gives \(b_3/R^2\to0\). Thus \(u(b_3/R^2)^\epsilon\) extends continuously by zero on the singular set for every \(\epsilon>0\). At a positive maximum use local orthonormal extensions of the two selected extremal eigenvectors and replace the two eigenvalues by their Rayleigh quotients. This smooth lower test has the same positive maximum at the point. Differentiation gives
\[
 \left|\frac{(\nabla B)_{33}}{b_3}
                 -\frac{(\nabla B)_{11}}{b_1}\right|
                    \le C\epsilon R\,u/\sqrt{b_3}.
\]
On the other hand (Q8) gives a lower bound \(2(b_3-b_1)/\sqrt{b_1b_2b_3}\ge 2u/\sqrt{b_3}\), using \((b_3-b_1)/\sqrt{b_1 b_3}\ge\log(b_3/b_1)\). Choosing a uniformly small \(\epsilon\) contradicts a positive maximum. Thus \(B\) is scalar everywhere on the regular locus.

The density of the original metric in (Q7) is now the ordinary round density times a transverse function. The divergence quantization of \(K\) is the corresponding constant multiple of the round positive Laplacian along the plaques. In the original Laplacian the horizontal fields are transverse derivatives plus rotations with transverse coefficients, and their divergences depend only on transverse coordinates. These fields commute with the round Laplacian. The vertical term is a transverse scalar times the same Laplacian. This proves commutation on the regular locus and everywhere by analyticity, subject to the roundness assertion completed next.


### 9.4. Why the intrinsic two-sphere is round

This paragraph removes the temporary stabilizer hypothesis of §9.1. Work on the conormal \(F\) of the regular rank-two foliation over a good base patch. At a generic point take a lift \(b\) of the moment label with stabilizer \(W_b\) locally constant **on \(F\)** up to the chosen branch. This is possible by the finite orbit strata of the analytic invariant map. Use a rational invariant angular inner product and put \(L=\operatorname{Fix}(W_b)^\perp\). The sign direction of \(K\) lies in \(L\). Otherwise the linear action is analytic through this point by MO2 and the Hessian of its square at zero has rank at most one, whereas \(K\) has Hessian rank two on \(F\).

In a small phase box the squared norm of the \(L\)-projection of the local lift is analytic and nonnegative, vanishing on \(F\). Hence the moment image of a tube of thickness \(\delta\) about a compact conormal box lies within \(O(\delta)\) of finitely many translates of \(\operatorname{Fix}(W_b)\). The actual phase volume is comparable to \(\delta^2\), and the full-phase action density is bounded by MO4. Thus \(\dim L\le2\). If \(\dim L=1\), §9.1 applies. Otherwise its remaining orthogonal line also carries a rational sign of \(W_b\). Both line squares are analytic on an ambient neighborhood of the whole label fiber by the local contour construction of MO2. The second square vanishes along the characteristic leaf through the chosen conormal since all moment invariants are constant on that leaf.

For the two-line case one needs the vanishing along an open piece of \(F\) throughout this compact characteristic leaf. It follows by analyticity on the conormal, starting from the chosen generic box and continuing along the leaf within the neighborhood of that fixed moment. In foliated coordinates \((q,z;p_q,p_z)\) the second square therefore has a quadratic normal term \(T(q,z,p_z;p_q)\). This defines an intrinsic nonnegative quadratic on the cotangent bundle of the characteristic leaf, which is the finite conormal cover of the compact leaf described in signs §3. For some conormal in each generic patch the term is nonzero. Otherwise a tube of thickness \(\delta\) has width \(O(\delta)\) in the first angular root and \(o(\delta)\) in the second, again contradicting bounded density.


In the real polar replacement \(p_q=\rho w\) by the first unit leaf covector, both normalized root flows lift smoothly to the boundary wherever \(T(w)>0\). The second positive root has the form \(\rho\sqrt{T(w)+O(\rho)}\). Thus its equations there give the intrinsic root flow on the characteristic cotangent bundle, with the transverse variables fixed. Its common period passes to the boundary by compactness on each positive joint level. The other \(d-2\) local linear generators act by cotangent maps on the characteristic leaves wherever they preserve one, as in signs §3. All fields preserve the polar radius by commutation.

At a generic boundary point these \(d\) generators have no lattice circle fixing the point. For any such circle its field has a closed zero set in the boundary chart. A fixed open piece would give an identity differential on the boundary tangent and on the normal quotient. At any stationary point the lifted flow exists near it for one whole period by ordinary ODE dependence. Periodicity on the interior and continuity allow averaging a local metric and imply that its differential is identity also in the remaining normal direction. Thus an open interior patch would be fixed, contradicting full phase independence. Exclude all countably many circle zero sets as in signs §13. In particular the two intrinsic root generators there are independent. They generate a genuine compact torus on their common positive locus, so dependent fields would indeed give a fixing lattice circle.

The two-root proper moment argument VT on the compact intrinsic leaf now forces the second square to have generic rank one. The first is elliptic and both are first integrals for it. Thus the simply connected leaf cover admits a nontrivial rotation by the local square-root Killing argument. The round meridian proof in signs §4 applies. For extra clarity about the test algebra here, restrictions of the original tests have a fixed Laurent list on the unit geodesics of the intrinsic metric by the sign action. Their isometry translates have the same property. Gradient pairing preserves finite geodesic signals by the transported Poisson bracket argument of [SD](spheres.md), which is intrinsic and requires no finite Laplacian support on that leaf. This provides the gradient algebra used in the meridian proof. Full rank somewhere follows from the good initial point. All these arguments apply on an open dense collection of regular patches, sufficient for continuation as in §9.2. This proves QR.


## 10. Removing the rank-one arithmetic exception

**Theorem Q5I.** In dimension five with nonsingular \(S\), the sharp grid holds whenever \(S\) is not proportional to a rational form. The rational-multiple indefinite case with an infinite transport system still needs a different argument.

Use §7 in the only case left, so \(S\) has form (Q5) and every ordinary infinite transport component has its edge planes inside the same nondegenerate rational four-space \(L=\ker v^t\). Indeed the other coefficient matrices have common kernel \(L\). The classical ambiguity group and the alphabet symmetries preserve the two rational coefficient forms separately, since they are rational \(S\)-isometries. Thus the line of \(v\) in the dual action space is a sign line and
\[
                        K=(v^t I)^2/2
\]
is a global nonnegative quadratic. Use the classical group over the quotient-invariant coefficient field as in §4.1. In particular this tensor descends. Denote its generic fiber rank by \(r\).

### 10.1. Small rank cannot give infinite transport

For \(r=1\) the local Killing-root proof gives a commuting divergence. For \(r=2\) use QR. On the angular chart the leading eigenpolynomial of this differential operator is \(p(x)=(v^t x)^2\), since the determinant drift is zero for nonsingular \(S\). To recall the symbol calculation, pair the independent leading coordinate functions with the tensor via the double Poisson bracket using \(K\). The canonical bracket cancels the two terms differentiating their coefficients by the positional bracket identity, leaving the constant top cometric \(vv^t\). Inverting the angular Jacobian and using the original logarithmic volume derivative gives the claimed triangular action, exactly as in QL and the joint operator argument. The chart coefficients are rational by the same bracket calculation. Formal commutation therefore makes the operator diagonal on \(F_x\) and taking residues gives (R3) for \(p\).

This forces every pole normal \(b\) with \(v^t b\ne0\) to be proportional to \(S^{-1}v\). Indeed the identity on \(H_b\) reduces to \(2v^t x=v^t b\). It holds also for the group translates of these poles. Consider two distinct incident edge planes of an infinite transport component lying in the same vertex \(P\). Such a vertex exists, since otherwise all transports use a common plane and every cycle is identity. Then \(P\subset L\) and the two nonparallel normals \(a,b\) from (Q1) span \(P^\perp\), a degenerate plane with radical \(z\). The vector \(S^{-1}v\) lies in \(P^\perp\) and is non-null because \(L\) is nondegenerate. In this plane every non-null vector pairs nontrivially with it. Thus both \(a,b\) are proportional to it, a contradiction.


### 10.2. Large rank confines the realized directions

Suppose \(r\ge3\). The intersection \(\mathcal C\cap L\) has dimension at most \(5-r\le2\). Here is a proof including points where the rank of the tensor drops. On the regular base locus its zero phase set is the conormal of a rank-\(r\) foliation by MO5. The differentials of every polynomial moment there vanish on the characteristic directions by commutation with \(K\). On a local symplectic quotient of dimension \(2(5-r)\) the descended functions still commute, so their joint differential rank is at most \(5-r\). Use a finite generating tuple of the classical invariant ring. On compact speed ranges the image of the regular zero set and its closure have dimension at most \(5-r\), by subanalytic stratification and the rank bound. The same holds after taking the finite inverse of the invariants on action space.

For completeness, the regular conormal image is dense in the whole zero image. Take one good compact regular leaf as in §2 of [the sign note](signs.md) or [NT3](flows.md). From any basepoint a minimizing geodesic to that leaf has initial covector in the kernel of \(K\), since its terminal covector annihilates the leaf and \(K\) is conserved. On the linear kernel fiber at the starting point, the time-one endpoint therefore has maximal tensor rank on an open dense set by analyticity of the rank minors. Along those trajectories the labels at time one have the same orbit values as at the start. Approximate any kernel covector by these covectors to get the claim. By the finite polyhedral description MO3 the intersection \(\mathcal C\cap L\) is consequently contained in a finite union of linear planes of dimension at most two.

Apply (Q6), including the finite alphabet translates. Every unbounded sequence of witnesses on a three-space \(P\subset L\) has all its limiting unit directions in this finite union of planes, since the affine offsets are bounded and \(L\) is invariant. This assertion only concerns actual representatives. Arbitrary untested formal endpoints need not obey (Q6).


### 10.3. A finite system of local identifications

Apply the construction of §6 on smaller angular pieces. On a three-space \(P\subset L\) in an infinite ordinary transport component, split the compact positive limiting directions into pieces indexed by the planes of §10.2 intersected with \(P\). More precisely use the subspaces \(U\le P\) of dimensions at most two from these intersections, restricting to the original compact positive directions. Include all transforms by the finite group. Use the whole selected \(P\) as one piece when it is not so split. We call \(U\) the carrier of its piece, using \(U=P\) in the latter case. Different pieces of the same \(P\) still use the same \(z\) and the same binary quotient.

For a pair of pieces first compare their carriers. Give their binary planes a full identification only when the carrier intersection projects onto both. If both pieces came from the same \(P\), this is the identity. Otherwise this is an ordinary §6 identification. These restricted full identifications have finite transport. To see this in an infinite ordinary component, every such edge uses a common two-plane \(U_0\) inside \(L\), projecting isomorphically to the two binary quotients. At a split vertex this plane is the entire carrier of that piece. At an unsplit vertex outside \(L\) it must be \(P\cap L\). Thus consecutive restricted full edges use exactly the same plane. All cycles act trivially. Components already finite in §6 stay finite, and the finite group acting on the pieces can again be moved to one side of every composition.

All other intersections with positive directions project to at most a line in each corresponding quotient. Indeed the two-dimensional intersection giving a full ordinary identification transports both dimensions, and when the two spaces use the same null line any common direction modulo that line is represented in the same quotient. If one of the two carriers projects to a line, this is a line marking as well. For every such partial intersection mark all its positive projected unit directions on the corresponding conics. Also include the marks (Q4) for every piece of the relevant spaces. Close under the restricted full identifications, producing finitely many marks. Define the distance coordinate separately for each piece using its own markings.


Thicken each closed positive piece slightly **inside its original \(P\)**. The neighborhoods can be finite unions of closed polyhedral sectors, containing a relative open neighborhood of the needed limiting directions. The distance prescriptions still agree on all their intersections when the thickening is sufficiently small. Indeed for an original full edge restricted to a partial identification all possible shared projected directions on the original carriers are now isolated marks. Their distances on the nearby *common* planes agree, since the same linear isometry carries those marks to each other and each is the unique nearest mark on a small neighborhood. For distinct pieces of the very same \(P\) the isometry is the identity. Original intersections projecting only to a line already have value zero there. Disjoint compact positive pieces stay disjoint for small thickness. These statements are simultaneous by finiteness. Thus the fold extends by exactly the construction of §6.1. It suffices to keep \(h_z\) on these prescribed positive sectors, as the height outside can be any nonpositive compatible extension.

The only further issue is the endpoint assertion. A large actual witness at high energy now lies, up to fixed translation, within half the chosen angular tolerance of its limiting pieces, by §10.2. An alternative endpoint in §6.2 is within \(O(1/K)\) of that normalized witness, but may lie on another affine space. This point must also be in a prescribed sector for its own space, provided that sector list includes the limiting intersections with the full union in §10.2. Indeed when the alternative space \(P'\) is split, it is contained in \(L\). The reference witness then lies within \(O(1/K)\) of \(L\). The full compact set of limiting directions of all actual witnesses has its intersection with \(L\) in the indicated finite union by (Q6), independent of which spaces those witnesses were originally assigned to. Compactness therefore suffices: otherwise take penalties tending to infinity and exceptional pairs of increasingly large norm. Their common limit belongs to \(P'\cap L\) and to that same finite union, contradicting the prescribed relative neighborhood. This requires no quantitative rate of convergence to the action cone.

When both endpoints lie on pieces of the same \(P\) but their prescriptions differ, the case of a two-dimensional (Q4) still gives the required bounded difference. The projected endpoints differ by a bounded amount and lie in the two chosen piece neighborhoods with angular separation \(O(1/K)\) in the original space. Choose inner neighborhoods for the above containment with enough slack that both projected points (after translation back into \(P\)) belong to both enlarged sectors in that case. The distance prescriptions coincide there. In the one-dimensional (Q4) case both pieces share that mark and §6.2 applies directly. Bounded initial energies are handled by increasing the fixed offsets. The class count of §6.3 uses only finitely many additional conic arcs and the same rational projected lattice. The filtration argument therefore proves Q5I.


## 11. A single additional quadratic suffices in dimension five

**Theorem Q5J.** In dimension five the sharp grid follows from any further commuting quadratic observable of [the joint test](angle.md) §6 whose leading symmetric matrix \(B_1\) is not proportional to \(S\). No arithmetic condition on the entries, sign condition on \(B_1\), or separate null-vector test is required.

Use Q5S for singular twist. Otherwise the drift is zero and we have a commuting real formally self-adjoint differential operator, rational triangular on the common chart, with multiplier \(y^tB_1y\) up to a constant. Commutation with the original Laplacian makes it diagonal in the formal eigenbasis, and the residue test imposes compatibility on every pole. Hence every actual pole normal is an eigenvector of \(T=S^{-1}B_1\). Indeed \(B_1 b\) must be proportional to \(S b\) by the identity on \(H_b\).

In the joint grid replace the alphabet group by the subgroup preserving \(B_1\) using the initial joint-value test. For the interpolation operators of R4 and RE use the exceptional walls closed under **this smaller group**. Here is a justification of this step. Enlarge the commuting-word construction of RI by allowing this auxiliary operator in the algebra of words. It is a diagonal slot with no extra shifts, so the closed-mask argument, including the interpolation with an inserted word in R8, is unchanged. Equivalently the enlarged word field already contains \(K_0\), so it is a finite intermediate field of the Galois extension in RI. Its ambiguity group fixes the extra polynomial and is contained in the desired subgroup. The rational division and adjoint argument of R9 applies to this enlarged word algebra as well. Thus the interpolation operators remain available. Every exceptional normal in this smaller list is an eigenvector of \(T\); nonexceptional poles impose reflection invariance for elements preserving \(B_1\), since their reflections commute with \(T\). The geometric proof of Q5B requires no change aside from the smaller group and the finite additional joint projections.

Every binary-type three-space \(P\) has orthogonal complement generated by two independent non-null normals \(a,b\) spanning a degenerate plane. They have nonzero mutual pairing, hence share their \(T\)-eigenvalue. Thus \(T\) acts by a scalar on \(P^\perp\), preserves \(P\), and acts self-adjointly on its binary quotient. Full identifications carry these endomorphisms into one another since the common edge planes are invariant under \(T\). In an infinite ordinary transport component the binary endomorphism must be scalar on every vertex, since otherwise the finite-centralizer argument of §6.3 applies to the cycles. With a common scalar \(\lambda\), \(T-\lambda\) therefore vanishes on every edge plane, since that plane maps isomorphically to each quotient. By §7 the span of the edge planes has rank at least four. Since \(T\) is nonscalar, this span must be nondegenerate of dimension four and equal \(\ker(T-\lambda)\).

Take a vertex with two different incident edge planes. Its three-space \(P\) lies in this four-space. Its radical line therefore has eigenvalue \(\lambda\). But its entire orthogonal complement \(P^\perp\) has that same eigenvalue since both wall eigenvalues agree. This complement contains the non-null orthogonal line to \(\ker(T-\lambda)\), a contradiction. Thus all transport components are finite. This proves Q5J.


## 12. What remains in the full-phase five-dimensional problem

A nonzero linear sign momentum, even if only locally defined before a finite cover, gives the independent commuting quadratic by squaring the local generator. A sign tensor of generic rank two supplies it by QR. In either case independence from \(S\) follows from the rank of its one-line action matrix. The whole split-sign case therefore has the sharp grid in dimension five: the positive-root torus reversal argument VT forces a rank-one tensor when every direction splits. In particular bounded reached multiplicities suffice by RX2.

A remaining case must have a nonsingular indefinite \(S\) proportional to a rational matrix and a transverse identification component with infinite transport. There can be no independent commuting quadratic of the joint test and no repeated sign or rank-one or rank-two sign square. Infinite transport requires at least two independent exceptional wall normals spanning a degenerate plane, and edge planes of the transport component whose span has restricted rank at least four. The arithmetic example in §5 does not specify scattering operators or a compact measure space. Thus it cannot establish a failure of the five-dimensional placement theorem itself.
