# Resonant Fourier supports, product inverses and compact group generators

This note checks HU and the product inverse in [Hankel-scalar](hankel-scalar.md), including sparse frequencies and coincidences. It then treats central finite Fourier experiments on compact semisimple groups. The group result has an extra factor: the initial vector after the Weyl transform can occupy more than one congruence class of the generated lattice. This effect already occurs on the round three-sphere.

## 1. Checks on the finite-torus proof

The following checks use the strict cut and outward ordering of the two halves, so \(D=B^*B\). A heat tick \(\tau\) on the effective flat torus acts by \(e^{-\tau Q(p)}\). Use all nonzero Fourier frequencies occurring in **any one** of the letters, where this means their union, and let \(\Lambda\) be the integer span of that union. Equivalently choose one real linear combination with every coefficient on that union nonzero. A finite union of proper real linear subspaces cannot obstruct this choice. We call the resulting move set \(S\).

* **An imprimitive alphabet.** The torus in HU must have character lattice \(\Lambda\), with \(Q\) restricted to its real span. Neither saturation of \(\Lambda\) in the original lattice nor a separate division by the order of the original translation symmetry is warranted. All conditional columns factor through this effective torus, and its Haar probability is the pushforward of the original one by group surjectivity. For instance \(S=\{\pm p\}\subset\mathbb Z\) has one effective step in either direction and effective scale \(Q(p)\), even when the original realization has \(p\) coincident translated copies.
* **Gradient separation.** At a maximal-rank patch the Hessian term in differentiating \(\dot y=\sum_i z_i\nabla h_i\) is \(\frac12\sum z_i z_l\nabla\Gamma(h_i,h_l)\), canceled exactly by the prescribed evolution of the \(z\)'s. Thus the equality of scalar traces holds on actual straight lines. A collision of two projected Fourier frequencies identically on the patch would put their difference perpendicular to the full real span of \(S\), since all chosen coefficients are nonzero. Hence at a generic point they are separated, including from zero. Recovery of the individual phases forces equality on each local \(h\)-fiber and proves full rank. The germ comparison then gives the affine symmetry group of the **whole marked alphabet**. A permutation of output letters which does not fix them individually is not an additional divisor.
* **Exact seeds.** The reached finite-preparation space is stable under one heat step and under heat followed in operator notation by a likelihood multiplier. On finite spectra positive powers can interpolate both the inverse step and the individual eigenprojections. The double commutator is valid without a prior decomposition of a shell into separate characters. After the generic orbit argument gives density in the invariant subspace, projecting the approximants into a finite-dimensional shell makes the desired vector an exact finite preparation there, since the projected linear span is closed. Sparse \(S\) causes no missing cosets once one passes to \(\Lambda\).
* **Block determinant.** Ordering each multiset oppositely to increasing wait lengths gives one minimizing ordered list when (HS21) holds. In the determinant expansion the schedule labels \(t_i-i+1\) and the nondecreasing direction indices have identical coordinate counts. Rearrangement in each coordinate forces equality in every coordinate at the minimum. No additional equality arises from distinct multisets with the same displacement. Formally selecting one multiset column sets all others to zero; the actual vector is the sum of the surviving formal columns at its endpoint. The error to the linear cost is uniformly \(O_L(1)\) and the number of terms is fixed before taking the gradient threshold. Thus the coefficient bound is uniform over all other energy coincidences. When \(L\) is fixed the adjugate cost of the rescaled matrix is exponential in \(O_L(1+|p|)\).
* **Crossings.** In a tied projection class, the difference of the two endpoint energies on a maximal downward step is exactly (HS30a). A competitor sufficiently close to a tie is strictly on the nonnegative side, with distance from zero uniformly positive because there are finitely many shifts. Any needed such endpoint can be reached by first reversing the chosen step into the high incoming region and then descending to it. In connecting two high points, ordering positive increments first and negative last keeps every intermediate normal coordinate at least the smaller of the two endpoints. The remaining unremoved neighbors need only be separated from the desired one. Repetitions of an undesired energy can occur in the interpolation polynomial without harming its value at the target. Transversality of the repeated word's **net** displacement, after generic polygon perturbation, bounds the number of repetitions in the strip. These verifications include exact resonances of any multiplicity within the crossing class.
* **Stabilizers.** In the effective torus any point of the dual lattice fixed by a nonidentity linear part lies on a gradient wall: choose a moved \(s\in S\), then \([p,s]=[p,Ls]\) by the isometry. Distinct linear parts have distinct actions on some support vector. At a crossing the subtraction of a too-close neighbor uses another prepared word from the original incoming label, not a word factored only through the current tied endpoint. The resulting entire linear operator commutes with averaging over the marking group. Thus no inverse of an intermediate orbit norm is needed even at a fixed plane with zero projected character. One removes only a null set of limiting directions and \(O(R^{k-1}+1)\) exceptional lattice points. Complex-conjugate orbit pairs can be replaced by their two orthonormal real parts; a self-conjugate orbit line can be made real by a unit scalar.
* **Joint time and precision.** Duration slack can be inserted before approximating the polygons for interior points by first mixing velocities with the interior straight velocity. The terminal correction is implemented by signed words for lattice units. A path endpoint in a nonsaturated coset of the original lattice causes no problem in the effective lattice. In (HS32) the finite-duration sublevel sets decrease to the required set for shrinking upper slack by compactness, and radial scaling excludes positive-volume level sets. The bounded extra waits per block give an arbitrarily small relative time overhead before the final scaling limit. For HC the retained basis on a high-sublevel truncation need not be an initial segment; all fixed low coordinates enter eventually, and the bounded contrasts are paid from a summable tail.

These checks give the coefficient in (HS31) with no arithmetic gap assumption and the joint profile (HS32)–(HS33). A key distinction in the extension below is that the starting vector on a compact group after radial reduction is not the constant on a torus.

## 2. Product inverse checks and the one remaining resonance in the reached spectrum

A **block** here is a group of \(m\) height coordinates with identical triple \((w,d,c)\) in §9 of the main note. Record a block by \((w,d;m)\), temporarily forgetting its numerical amplitude but retaining which coordinates have equal amplitudes at that scale and dimension. Blocks with the same \(w,d\) can have arbitrary multiplicities and need not be merged.

**Theorem HG.** The reached heat spectrum with multiplicities in the scalar product experiment determines the multiset of these blocks up to exactly the following reversible substitutions:
\[
                 (w,2;2)\quad\longleftrightarrow\quad
                           (2w,1;1)+(w,2;1).
 \tag{RG1}
\]
Equivalently expand every block on the left by this rule. The resulting multiset is determined uniquely by that spectrum alone. The full length–precision profile in HI removes even this ambiguity. Together with the reached spectrum it determines **the multiset of equal-amplitude group sizes at each \((w,d)\)**, not just the dimension counts. Absolute amplitude values require additional data, for example HM. These are identification statements about the round height presentation class.

**Why the substitution is real.** The permutation-invariant degree labels of a pair of equal two-spheres have energies
\[
                    w(i(i+1)+j(j+1)),\qquad i\ge j\ge0 .
\]
If \(i+j\) is even put \(n=(i+j)/2,\ l=(i-j)/2\). If it is odd put \(n=(i-j-1)/2,\ l=(i+j+1)/2\). These are precisely the two regions \(n\ge l\) and \(l>n\), respectively, of the nonnegative integer quadrant. In both cases the displayed energy is \(2w(l^2+n(n+1))\). Thus (RG1) preserves the complete spectrum, including coincident energy multiplicities. It is a substitution of **blocks**; when both resulting singletons have the same parameters as other coordinates one chooses the new amplitudes distinct from theirs. This is possible within a positive probability channel. The substitution need not preserve the word law or the individual finite-omission half-history eigenvalues.

### 2.1. Polynomial identity without assuming scales known

The reached spectrum is available from the central omission lists by (HS39). The upper and lower singular-value bounds there use the first \(j\) and \(j+1\) eigenvectors respectively, starting at index zero. The lower Gram eigenvalue of their images is strictly positive on each fixed finite set by injectivity on the reached subspace. No ordering inside ties is needed.

It suffices to compare two presentations with the same reached heat trace. By (HS40)–(HS41) the trace is a product of symmetric-power factors, whose common leading order at zero is a positive constant times \(t^{-k/2}\) for \(k=\sum m\). Only the identity permutations contribute to that order, so \(k\) is recovered. The argument separating the \(X,s,t\) variables in §16 requires **no** common list of scales in advance: use the union of the two finite scale lists to expand the two traces. The \(1/t\)-exponents form a locally finite set with polynomially bounded counts, even at arbitrary rational coincidences. Subtracting traces and isolating the least exponent with nonzero total coefficient would force a finite analytic function of \(\sqrt t\), after multiplication by \(t^{k/2}\), to decay exponentially at zero. Independence of the remaining functions \(t^{-j/2}e^{\beta t}\) follows by real exponential growth at infinity and then by powers. Thus the two independent-variable polynomials coincide.

Here is convenient notation for the resulting factors. Put \(z=X\sqrt s\), \(\delta=0\) for odd \(d\) and \(1/2\) for even \(d\), and write
\[
    C_{w,d;r}(z;s,t)=z\,A_{rw,\delta}(s)/\sqrt s-H_{rw,d}(t),
 \qquad
    P_{w,d;m}=[Y^m]\exp\!\left(\sum_{r\ge1}
                      C_{w,d;r}(z;s,t)Y^r/r\right).
 \tag{RG2}
\]
The formula is just cycle counting in (HS40): a permutation with \(n_r\) cycles of length \(r\) has multiplicity \(m!/\prod_r(r^{n_r}n_r!)\). In particular formal differentiation in \(C_{w,d;r}\) gives \(P_{w,d;m-r}/r\), with negative subscripts zero. The common product of the polynomials in (RG2) is known up to a nonzero \(z\)-independent factor, which initially suffices. The removed exponential \(e^{t\sum_i w_i((d_i-1)/2)^2}\) is itself determined from the leading \(X\)-coefficient as a function of \(t\) at fixed \(s\). We may cancel identical blocks in the two candidate lists at any stage.

### 2.2. Positive moving roots recognize every even \(d\ge4\)

Take \(t=s+c\) for a fixed small \(c>0\) and let \(s\to\infty\). Here \(c\) is a probe of the reconstructed polynomial identity, unrelated to a letter amplitude. For an even dimension put \(j_d=d/2-1\). Remove the common factor \(e^{-mws/4}\) from its polynomial by multiplying each cycle coefficient of length \(r\) by \(e^{rws/4}\). The resulting coefficients are
\[
       z\sum_{j\ge0}e^{-rw j(j+1)s}
          - e^{-rw c/4}\sum_{0\le j<j_d}e^{-rw j(j+1)(s+c)} .
\]
For \(d=2\) the second sum is empty. For \(d\ge4\) the limiting coefficient is \(z-\rho^r\) with \(\rho=e^{-wc/4}\). Thus the limiting group polynomial is
\[
       [Y^m](1-\rho Y)(1-Y)^{-z}
           =\frac{z^{\overline{m-1}}}{m!}
                       (z+m-1-m\rho),
 \tag{RG3}
\]
where \(z^{\overline j}\) denotes the rising factorial. For small enough positive \(c\) there is exactly one simple limiting root in \((0,1)\), namely \(1-m+m e^{-wc/4}\). The \(d=2\) limit is the ordinary rising factorial divided by \(m!\), and the odd limits are the same factorial evaluated at \((z+1)/2\) for \(d=1\) and at \((z-1)/2\) otherwise. None of these has a root in the open interval. Thus the positive limiting roots, as analytic functions of \(c\) on a sufficiently small interval, give precisely the list of \(m,w\) for even groups with \(d\ge4\). The first two derivatives at zero distinguish their parameters. Repeated curves are counted with multiplicity.

For the same \(m,w\), two distinct such dimensions have different roots for sufficiently large \(s\). Indeed at the first extra missing \(j\) in the larger dimension, the changed first cycle coefficient has a nonzero leading term of order \(e^{-w j(j+1)s}\), and the higher cycle changes are of strictly smaller order. The limiting derivative \(P_{m-1}\) in that coefficient at the root in (RG3) is nonzero. It equals one for \(m=1\); for \(m>1\) the last linear factor of its own (RG3) equals \(\rho-1\ne0\). Evaluating one polynomial at the other's root thus gives a nonzero difference. Taking a generic small \(c\) separates all the different limiting curves of the two finite lists; within each curve the argument just given separates distinct dimensions. Hence equality of polynomial multisets forces equal block multiplicities for all even \(d\ge4\). Cancel these blocks.

### 2.3. Odd dimensions at least three

For odd \(d=2b+1\ge3\) the limiting polynomial at \(t=s+c\) has a unique root at \(1\) and derivative \(1/(2m)\) there. Let \(q=e^{-ws}\). Evaluating its actual polynomial at \(1\) gives
\[
        [Y^m]\prod_{j\ge1}(1-Y q^{j^2})^{-1}
                        \prod_{1\le j<b}(1-Y q^{j^2}e^{-wcj^2})
           =q^m\big(\alpha_b(c)+o(1)\big),
\quad
 \alpha_b(c)=
 \begin{cases}1,& b=1,\\1-e^{-wc},&b\ge2.\end{cases}
 \tag{RG4}
\]
Only the first frequency is needed at this order. All roots tending to one in the remaining product come from such groups. Their displacements are therefore
\[
                       1-z=2m\,\alpha_b(c)e^{-mw s}(1+o(1)).
\]
As functions of \(c\), the constant or nonconstant leading coefficients together with the exponential rate identify \(m,w\) and whether \(b=1\). Distinct nonconstant coefficients can agree on an interval only if both \(m,w\) agree. This handles equal products \(mw\) by using the coefficient as well. A generic small \(c>0\) avoids accidental equalities of distinct functions from the two finite lists.

When \(b'>b\ge2\) at fixed \(w,m\), consider the root for \(b\). The derivative with respect to the first cycle coefficient there is
\[
            P_{m-1}(z)=q^{m-1}\big(\alpha_b(c)+o(1)\big)
                     \quad(m>1),
\]
by (RG4) and \(z-1=O(q^m)\). For \(m=1\) it is one. In changing to \(b'\) the first cycle's change starts at \(-q^{b^2} e^{-wc b^2}\). Any term in the change of the polynomial involving a total change of cycle lengths \(j\ge2\) is \(O(q^{j b^2+m-j})\), by (RG2) and the same bound on \(P_{m-j}\) at this root. This is smaller than the nonzero contribution of order \(q^{b^2+m-1}\). Higher missing frequencies in the first cycle also cost strictly more. Thus the roots from distinct \(b\)'s cannot coincide for all large \(s\). This determines and cancels all odd groups with \(d\ge3\).

### 2.4. The root at minus one separates the reduced lists

Use (RG1) to put both remaining lists in the form where no pair \((w,2;2)\) occurs. They have the same reached trace and hence still have equal polynomial products after the replacements. For \(d=1\) and each group of size \(m\), set \(q=e^{-ws}\) and write (RG2) as
\[
                 [Y^m](1-Y)^{-(z+1)/2}
                                  \prod_{j\ge1}(1-Y q^{j^2})^{-z}.
\]
For \(d=2\), remove the common exponential as before and use
\[
                 [Y^n](1-Y)^{-z}
                                  \prod_{j\ge1}(1-Y q^{j(j+1)})^{-z}.
\]
Each \(d=1\) group contributes a simple root tending to \(-1\), as does each \(d=2\) group of size \(n\ge3\). The remaining \(d=2\) singletons contribute no such root.

At \(z=-1\) the \(d=1\) polynomial has value
\((-1)^m q^{S_m}(1+O(q^{2m+1}))\), \(S_m=\sum_{j=1}^m j^2\), since the first \(m\) distinct positive frequencies give the unique leading term. Its derivative there tends to \(1/(2m)\), and for \(m\ge2\) the derivative equals
\[
             \frac1{2m}-\frac{q}{2(m-1)}+O(q^2).
\]
Indeed the \(q\)-term of the polynomial is \(z q\) times the limiting polynomial at \(m-1\). For \(d=2,\ n\ge3\), the value is \((-1)^n q^{T_n}(1+O(q^{2n}))\) where \(T_n=\sum_{j=1}^{n-1} j(j+1)\), and the derivative equals
\[
            -\frac1{n(n-1)}+\frac{q^2}{(n-1)(n-2)}+O(q^4).
\]
Here one takes the \(n\) smallest distinct frequencies including zero at \(z=-1\). The first variation of the limiting polynomial is \(z q^2\) times the limiting polynomial at \(n-1\).

Consequently the roots in question satisfy
\[
 \begin{array}{ll}
 d=1,\ m=1:& z+1=2q(1+O(q)),\\
 d=1,\ m\ge2:&
 z+1=(-1)^{m+1}2m\,q^{S_m}
                       \big(1+\frac m{m-1}q+O(q^2)\big),\\
 d=2,\ n\ge3:&
 z+1=(-1)^n n(n-1)\,q^{T_n}
                       \big(1+\frac n{n-2}q^2+O(q^4)\big).
 \end{array}                                                       \tag{RG5}
\]
The quadratic Taylor correction in the root equation is smaller than the retained terms since \(S_m\ge5\) and \(T_n\ge8\) in the respective nontrivial rows.

Within one dimension the first coefficient and exponential rate give the group size and \(w\). Across the two cases, equality of leading absolute coefficients would require \(2m=n(n-1)\), which excludes \(m=1\) after expansion of (RG1). Equality of the next nonzero relative corrections would require both equality of their decay rates and \(m/(m-1)=n/(n-2)\), so \(n=2m\). The only simultaneous solution has \(n=2\), which is absent. Therefore (RG5) separates every candidate type of root in the reduced list. Counting roots with multiplicity determines all contributing blocks. Finally only the \(d=2\) singletons remain in the **original heat trace product after cancelling the recovered blocks of the reduced list**. Each such factor has expansion \(1+e^{-2wt}+O(e^{-6wt})\) at infinity. The least nonconstant rate gives the smallest remaining \(w\) and its multiplicity; divide out and repeat. This proves uniqueness of the reduced list.

To undo the reductions when the profile of HI is available, use its list of all scales with multiplicity. A replacement in (RG1) moves precisely one coordinate from \(w\) to \(2w\), leaving the other at \(w\). Thus the count discrepancy at scale \(w\) between reduced and original lists equals \(n(w/2)-n(w)\), with \(n(w)\) the number of replacements made at \(w\). A finitely supported solution is unique, since the difference of two solutions would be constant along each full doubling chain and vanish below its least supported scale. This recovers the exact block sizes and proves HG. \(\square\)

No assignment of actual amplitude values to the separate recovered groups follows from the reached trace alone. In particular (RG1) is a genuine arithmetic collision for the reached spectrum, while the rest of the proof explains why it does not compromise HD after the length profile is included.

## 3. Checks on the full product inverse, including the mixed-time amplitude step

* The gradient-jet reconstruction in HR needs only a generic point in each product model, not a uniform separation of the rates \(c_i w_i\). On the full-measure set of distinct real-line offsets, even identical spacings give separate pole lines. Each residue is \(1/w_i\), and the spacing is \(\pi/(c_i w_i)\). After recovering the pairs \((c_i,w_i)\), the products of \(P_r\)'s and \(Q_r\)'s are attained **as vectors** by the stated induction on the number of dimension-weighted factors. This avoids treating an attained vector as an automatic multiplier. The linear terms in the height generator have no effect on the leading homogeneous action.
* On a fixed ordering chamber the coordinates \(c_i(\lambda_i-\lambda_{i-1})\) are nonnegative and sum to one, with nonsingular affine transformation. The capped path has second derivative of its energy changed by \(2(a_{i+1}-a_i)\) at the \(i\)-th saturation. The value and first derivative are continuous, giving (HS35). In the density at a vertex the removed integral on \(0<V<t\) has sign \(-(-1)^{l-1}=(-1)^l\), exponent \(l+h/3-1\). The integrated one-sided coefficient is nonzero even when the exponent \(l+h/3\) is an integer. For the last vertex, \(-(-t)_+^l\) differs from \((-1)^l t_+^l\) by a polynomial, which checks that endpoint sign too. Thus any repeated subset sum retains the contribution with largest cardinality, since all chamber weights are positive and this cardinality fixes the sign. The prefix-minimum argument uses only strict positivity of the \(u_i\)'s, so it handles every tie.
* In HD, the coefficient \(X^{k-1}\) receives only the missing single factor and the single-transposition contributions. The latter have no residual \(t\)-dependence after division by the leading term, since each cycle decomposition uses exactly the same total exponential. The independence argument for \(1/A_{w,\delta}\) separates the two parities even at common \(w\). The moving root near one in (HS43) is a simple root of each individual limiting group polynomial, although several factors of the combined polynomial may have the same limiting root. In a repeated product the multiset of roots keeps their multiplicities. The argument of §2 above gives an alternative proof tracking the groups individually.
* In HM the two selected energies exceed the lower-degree window for sufficiently large \(m\), by the convex vertex bound at \(m-1\). A label contributing there has a single largest exponent \(m-l\) with bounded \(l\), since \(\sum n_i^2\le m\max n_i\). The condition on the coefficient of \(m\) at the second energy permits \(l=0,d_i=d_*-2\), but its constant term is zero instead of \(2w_*\). There is no further accidental resonance at large orders: the finite lists with bounded \(l\) give finitely many nonidentical quadratic equations in \(m\). The exceptional first-energy index can coincide in energy without sharing the same \((w,d)\), as accounted for by \(V_{\lambda_*}\). If the second energy coefficient is zero, the remaining identity still determines the ratio as \(P_{m-1}/P_m=1/V_{\lambda_*}\). The ratio argument itself uses the first energy trace and the common factor in (HS45), not identification of individual eigenvectors within any degenerate eigenspace.
* At separated pairs the derivative in the last sign moment of the reciprocal sum is the negative product of \(-2b_j/(1-b_j^2)^2\). Strictly positive heat correlation and full support make it nonzero. The candidate moments both approach the pair product uniformly as the minimum separating gap increases, so monotonicity on a joining interval gives agreement on a whole integer tail in each independent separating gap. Vandermonde continuation is on **distinct numerical multipliers**, after combining equal ones. Finally the unordered-coordinate distribution in a fixed \((c,w)\)-group suffices to obtain \(\prod_i(1+z/(d_i+1))\), which fixes every remaining dimension count. No genericity correction to HI–HM is needed.

## 4. Central observations on compact semisimple groups

A compact connected semisimple group with a bi-invariant metric is a compact symmetric space of group type. The next result allows an arbitrary finite collection of central trigonometric-polynomial probabilities. They need not contain separate characters, generate a saturated lattice or resolve the Casimir degeneracies. A single binary channel suffices.

Take the simply connected cover of the active simple group factors, with maximal torus \(T\), character lattice \(P\), Weyl group \(W\) and half sum \(\rho\) of positive roots. The quadratic form \(Q\) on \(P\otimes\mathbb R\) is induced by the bi-invariant metric on the torus, without the heat time \(\tau\). A finite central readout means that each probability restricts to a \(W\)-invariant finite Fourier series. Delete identically zero letters and assume some mark is nonconstant. The real span of the union \(S\) of nonzero Fourier moves is the whole active weight space: it is invariant under independent Weyl groups, and projection to each nontrivial simple factor generates that whole factor by irreducibility, or by taking differences of reflections and their translates. Inactive factors contribute independent unmeasured coordinates and can be dropped. Passing to the simply connected cover does not change the word law, by finite local isometry and normalized Haar pushforward.

Let \(\Lambda=\mathbb Z S\subset P\) and \(k=\operatorname{rank}\Lambda\). Use the effective torus \(T_\Lambda\), its mark-preserving affine isometry group \(\mathfrak G\) from HU, \(C=\operatorname{conv}S\), and the action \(A_t\) with cost \(Q\) and velocity body \(C\). Volumes are in units of \(\Lambda\). In particular \(V=|\{A_\infty\le1\}|_\Lambda\).

To specify the additional integer, let
\[
          h(z)=\frac1{\sqrt{|W|}}\prod_{\alpha>0}
                                       2\sin\big(\alpha(z)/2\big)
 \tag{RG6}
\]
with any constant sign. This is a real trigonometric polynomial on \(T\). Define
\[
 P^\sharp=\sum_{g\in\mathfrak G} L_g^* P,\qquad
 T^\sharp=T_{P^\sharp},\qquad
 \widetilde G=\{\text{all affine lifts of }\mathfrak G
                                      \text{ to }T^\sharp\},
\]
where \(L_g\) is the linear part of \(g\). The lattice sum is finite-index over \(\Lambda\) since \(P\subset [P:\Lambda]^{-1}\Lambda\), and every linear part preserves it as a set. It contains \(P\). The group \(\widetilde G\) has normal translation subgroup \(H=\ker(T^\sharp\to T_\Lambda)\), and quotient \(\mathfrak G\); distinct elements of \(\mathfrak G\) have distinct linear parts. Pull \(h\) and the marks to \(T^\sharp\). Define
\[
                       b_h=\dim_{\mathbb C}
                           \operatorname{span}\{h\circ g:g\in\widetilde G\}.
 \tag{RG7}
\]
All ingredients in (RG7) are finite matrices of Fourier coefficients.

**Theorem HCG.** For this experiment the strict half-history spectrum has
\[
       \#\{j:\lambda_j(D)\ge e^{-u}\}
              \sim \frac{b_h}{|\mathfrak G|}\,
                       V\left(\frac{u}{2\tau}\right)^{k/3}.
 \tag{RG8}
\]
For \(m/u^{1/3}\to t\in(0,\infty]\), the finite-length count normalized by \(u^{k/3}\) tends to
\[
        \frac{b_h}{|\mathfrak G|}
                   |\{A_t\le 1/(2\tau)\}|_\Lambda .
\]
The exact finite-history rank divided by \(m^k\) tends to
\(b_h |C|_\Lambda/|\mathfrak G|\). The signed and identical-factor positive approximation counts have the corresponding limits as in HF. The harmonics appearing in a generic orbit can have dimension greater than one. It is the span in (RG7), rather than the number of orbit *vectors* before linear relations are removed, that enters the coefficient.

### 4.1. Reduction and all exact seeds

By the [Weyl integration formula](https://www.math.columbia.edu/~woit/LieGroups-2012/weylcharacter.pdf#page=3) and [Weyl character formula](https://ocw-preview.odl.mit.edu/courses/18-745-lie-groups-and-lie-algebras-i-fall-2020/mit18_745_f20_lec_full.pdf#page=138), restriction followed by multiplication by \(h\) is an isometry of central \(L^2\) onto the alternating torus subspace. The unit goes to \(h\). The finite alternating polynomials are reached by finite sums of irreducible characters under this identification, since each alternating sum over a regular Weyl orbit reduces after division by \(h\) to a character times a common scalar. To see the generator normalization directly, at a regular torus point the orthogonal complement of the tangent to the conjugacy orbit is the torus tangent. The gradient pairing on central functions restricts to the ordinary torus pairing. Thus the radial divergence operator has weight \(h^2\) by integration against central tests, and conjugation by \(h\) gives the ordinary torus nonnegative generator minus \(Q(\rho)\). Indeed the denominator is supported on the orbit \(W\rho\). This calculation on the regular set gives the eigenvalue equation everywhere for smooth character inputs by continuity. Consequently
\[
           K e_p=\exp(-\tau(Q(p)-Q(\rho)))\,e_p
 \tag{RG9}
\]
on alternating sums. We extend this diagonal formula formally to the whole of \(L^2(T^\sharp)\). It is a bounded positive self-adjoint operator there, even if some artificial low multipliers exceed one. Only its actual reached part is used as a heat contraction. Letter multipliers retain their original torus form.

For the proof on \(T^\sharp\) use the unitary group action \(R_g u=u\circ g^{-1}\). Put \(U=\operatorname{span}\{R_g h\}\). Define the closed subspace
\[
        \mathcal E=\{u:\ \sum_g c_g R_g h=0
                                 \Longrightarrow \sum_g c_g R_g u=0\}.
 \tag{RG10}
\]
The joint reached space from \(h\) is contained in \(\mathcal E\), since every word operator commutes with all \(R_g\). In particular (RG10) itself forces alternation under \(W\) and invariance under the translations annihilating \(P\). The Weyl group is a subgroup of \(\widetilde G\) because it preserves every mark, and all these latter translations are in \(H\). Thus no spurious nonalternating or wrong-period modes can enter this space.

In fact the reached space is **exactly** \(\mathcal E\). As in HU, finite preparations are stable under the heat logarithm, mark multiplications and gradient algebra multiplications, by finite interpolation and the double commutator. The shift \(Q(\rho)\) in the generator cancels. The generic separation proof of HU on \(T_\Lambda\) gives in the closed reached space stability under every bounded \(\widetilde G\)-invariant Borel multiplier. Its generic orbit fibers are precisely all lifts of the generic \(\mathfrak G\)-orbits. Work on a small open patch disjoint from its other translates, where the gradient expressions give regular local coordinates. On a smaller patch and its translates we can use arbitrary smooth cutoff affine functions in the flat coordinates of the first patch, extended equivariantly by invariance. The commutator \([\Delta,M_f]=2\nabla f+\Delta f\) gives all simultaneous first partial derivatives on the smaller patches, with the coordinates transported by the affine isometries. This use of closed-space derivatives is valid on smooth reached vectors by spectral reduction and elliptic regularity. Iterating with nested cutoffs supplies every local derivative of \(h\).

More explicitly write the orbit evaluation vector as \((R_g h(x))_{g\in\widetilde G}\). The span of all such vectors on the torus is some fixed \(b_h\)-dimensional subspace \(B\) of \(\mathbb C^{|\widetilde G|}\). At any regular point in the patch the derivatives of this vector span \(B\): a coefficient row annihilating every derivative gives a trigonometric polynomial flat at that point, hence zero identically. Choose finitely many derivatives giving a basis and shrink the patch to preserve independence. Thus all sections of this constant fiber space \(B\) with bounded compactly supported coefficients are in the closed reached space by the invariant multiplication rule. Exhaust the regular set by such patches, with disjoint Borel subdivision downstairs and bounded truncations. This gives all \(L^2\) sections satisfying (RG10), proving the assertion. Finally each finite Fourier element in that space can be prepared **exactly** by projecting approximants to its finitely many energy shells, as in HU.

### 4.2. How many independent tests per congruence class?

For \(a\in P^\sharp/\Lambda\), let \(b_a\) be the dimension of the \(H\)-character subspace in \(U\) on which translations act as they do on \(e_p\) with \(p\bmod\Lambda=a\). Thus \(\sum_a b_a=b_h\), and \(b_a\) is constant under the linear parts of \(\mathfrak G\). Call a label free when no nonidentity linear part fixes it. The orbit space
\(\mathcal O_p=\operatorname{span}\{R_g e_p\}\)
at a free label is a sum of exactly \(|\mathfrak G|\) distinct orthogonal character lines. Its intersection with (RG10) has dimension \(b_a\). Here is a direct argument.

Sending an intertwiner \(T:U\to\mathcal O_p\) to \(Th\) identifies the intertwiner space with \(\mathcal E\cap\mathcal O_p\), by the defining relations (RG10) and cyclic generation of \(U\) from \(h\). The coefficient along \(e_p\) of \(Tv\) is an arbitrary linear functional on the \(a\)-space of \(U\), extended by zero on the other character spaces. It determines all the other coefficients by translating. In the reverse construction, use the coefficient functional applied to \(R_g^{-1}v\) for the coefficient along \(R_g e_p\), one representative per coset \(gH\). A different representative changes that coefficient by the inverse of the change of phase on the basis vector. Thus this really defines an intertwiner, with exactly \(b_a\) free entries.

Consequently the dimension contribution for free labels in a symmetric region equals
\[
                  \frac1{|\mathfrak G|}\sum_{p} b_{p\bmod\Lambda}.
\]
Exceptional labels in a ball of radius \(R\) contribute \(O(1+R^{k-1})\) since the sum lattice is fixed. Each coset has the same asymptotic density in the volume normalization of \(\Lambda\), giving the constant \(b_h/|\mathfrak G|\).

### 4.3. Propagation and cost

Two free labels \(p,p'\) in the same coset admit a canonical unitary on their orbit spaces sending \(R_g e_p\) to \(R_g e_{p'}\) for every \(g\). Indeed their stabilizers of the character lines consist just of the translations \(H\) and have the same character there. This unitary restricts to one between their reached parts by equivariance. If a formal path operator commuting with \(\widetilde G\) sends the single character \(e_p\) to \(e_{p'}\), it necessarily implements exactly that unitary on the entire starting orbit space. In particular we do not project a single character to one invariant average when \(b_a>1\).

Use the polygons of HU and the resonant crossings HW. Start each selected ray by preparing the \(b_a\) orthonormal seed vectors in the corresponding coset and free orbit. The starting point need not be the origin: choose a fixed representative of the residue class and repeat the first word sufficiently many fixed times to get a free seed well away from the walls. This changes the polygon by a bounded shift. There are finitely many cosets and finitely many approximants at fixed slack. Exact preparation was proved in §4.1. All desired endpoints are in the same coset, so their small terminal corrections can be expressed by lattice moves in \(S\). The gradient gaps and the local competition calculation of HW are unchanged by the constant shift in (RG9). Even through a wall the formal construction commutes with the whole group, including any translation phases. Its total action therefore transports the \(b_a\)-basis with the same cost. The selected free endpoints admit \(b_a\) independent orthonormal tests with log cost at most \(\tau A_\infty(p)+\epsilon |p|^3\) and length \(O_\epsilon(1+|p|)\) on compact good directions. With prescribed duration use the two strict margins of HF instead.

For the upper estimates all the recursion coefficients in the ambient Fourier lattice still use the finite shifts \(S\cup\{0\}\). The initial unit has fixed finite support, and subtracting \(Q(\rho)\) costs \(O(1)\) per step. In a path of length \(O(R)\) the fixed starting displacement changes the cost by \(O(R^2)\) and the scaled duration by at most \(O(1/R)\) to prepend a straight segment from zero. The infinite-half upper bound uses only a fixed multiple of \(R\) steps of the backward path estimate in [PC](predict.md), applied to the actual normalized conditional functions after multiplication by \(h\). They have uniformly bounded \(L^2\) norms because the original compact heat kernel is bounded above and below. Hence the same uniform bound \(\exp(-\tau A_\infty(p)+o(|p|^3))\) holds up to fixed orbit constants. The full rank upper support sits in the finite union of translates of \(mC\) by the Fourier support of \(h\). The orbit count of §4.2 and the upper truncation and lower identity arguments of HU and HF now give the asserted limits.

The real-coordinate positive-mixture proof is unchanged. Each normalized reached orbit vector divided by \(h\) represents a genuine smooth central eigenfunction, since a finite alternating sum is a linear combination of Weyl character numerators. Its sup norm grows at most polynomially in frequency by ordinary elliptic estimates on the group. Choose a real orthonormal basis of each pair of conjugate orbit spaces or of a conjugation-stable orbit space. The exponentially summable coordinate tails dominate the polynomial number of quadrature and low-product conditions, as required in HC. This completes HCG. \(\square\)

### 4.4. A sparse single character direction on \(SU(2)\)

On the round three-sphere written as \(SU(2)\), let the eigenangles be \(\pm\theta\) and use the binary channel with centered mark \(c\cos(p\theta)\), integer \(p\ge1,\ 0<c<1\). This is a polynomial of the trace. Here \(Q(n)=n^2\), \(h=\sqrt2\sin\theta\), and the effective lattice is \(p\mathbb Z\). The reduced affine symmetry group has order two, and translations in the lift include \(\theta\mapsto\theta+2\pi/p\). Therefore \(b_h=1\) for \(p=1,2\) and \(b_h=2\) for all \(p\ge3\). The action is \(|x|^3/(3p)\) and the lattice-normalized volume is \(2(3p)^{1/3}/p\). We obtain
\[
       \#\{\lambda_j(D)\ge e^{-u}\}
                 \sim b_h\left(\frac{3u}{2\tau p^2}\right)^{1/3},
       \qquad
       \operatorname{rank} D^{[m]}\sim b_h m .
\]
Directly on labels the denominator starts at the two frequencies \(\pm1\), which are congruent modulo \(p\) exactly in the first two cases. In particular an application of the effective flat-torus formula ignoring the denominator misses a factor of two for every \(p\ge3\).
