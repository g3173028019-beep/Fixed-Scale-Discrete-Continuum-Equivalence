# Graded controls, autonomous binary probes and unrestricted directed dimensions

This continuation uses [the placement and interpolation theorems T4–T15](tails.md) and [the grading criteria SG, SH and SP](schedule.md). The lower bounds below concern exact equality of all stationary words with bounded site likelihoods. Spacing is positive and fixed. A concentration hypothesis, where used, means
\[
           \log N_\pi(e^{-u})=o(u),
 \qquad N_\pi(\eta)=\min\{|F|:\pi(F^c)\le\eta\}.
 \tag{G1}
\]
It imposes no reversibility. The reversible lower bounds below impose no concentration.

**Three independent conclusions.**

* Sections 9–10 give a sharp dimension classification for noisy observations of expanding circle dynamics with singular invariant probabilities. On one fixed map and invariant measure, smooth binary probes arbitrarily close to a constant attain every directed minimum \(1,2,\ldots,\infty\), with no restrictions on hidden tails or reversal. Alternatively one fixed probe suffices for every \(n\ge2\) when varying the measure at fixed positive entropy and Hausdorff dimension. The lower mechanism is fresh repeated messages that must occur within specified observation windows.
* Sections 1 and 6–8 concern a different continuum class with uniform volume and a strictly positive analytic symmetric transition. On a four-torus, a **single scalar depending on one angle**, observed through independent binary trials at one fixed tick, can require exactly **21** microscopic coordinates for reversible realizations and at least **20** for directed realizations satisfying (G1). Here the operator was designed using noncommuting frequency moves. It is not ordinary heat.
* Sections 2–5 and 11 classify the extra requirement of exact identities on the hidden matrix products. For arbitrary noncommuting torus affine heat controls with finite linear group, a bounded positive grading of the averaged parameters is necessary even for unrestricted stationary tails, and sufficient in \(d\) coordinates. The continuous version uses probability polynomials. With microscopic adjunction the exact minimum is \(d+1\). The underlying schedule obstruction extends to virtually abelian groups.

## 1. A single autonomous step can cost twelve coordinates in dimension four

**Theorem G1.** Fix \(d\ge2\), a torus automorphism \(A\), and \(a>0\). There is a single autonomous Markov kernel \(\mathcal K\) on the ordinary smooth connected torus \(\mathbb T^d\), symmetric for uniform volume, strictly positive and real analytic on the torus square. As an operator it is positive definite and injective. There is a finite strictly positive trigonometric likelihood tuple which embeds the torus and has full differential rank. For its stationary words the following hold.

* If \(A\) has spectral radius larger than one, no finite-dimensional bounded-jump placement exists among reversible models or among directed models satisfying (G1). A countable bounded-degree reversible realization satisfying (G1) does exist. Its required jump-ball growth is exponential.
* Otherwise take a unipotent power \(C=(A^\top)^r=I+N\), and put
\[
             q=\sum_{j\ge0}\operatorname{rank}N^j+
                                    {\bf1}_{N\ne0}.
 \tag{G2}
\]
The exact reversible minimum is \(q+1\). The directed minimum under (G1) lies between \(q\) and \(q+1\) inclusive. In particular when \(A^\top\) is the size-four unipotent Jordan block the reversible minimum is **12** and every directed model satisfying (G1) needs at least **11** coordinates.

All statements are for one fixed transition, without external controls, variable sampling times, latent control labels, or additional dimensions on the continuum side. The construction is a positive integral kernel. It is not claimed to be an ordinary Riemannian heat kernel or to have a Markovian logarithm.

### 1.1. The Fourier sectors

On the \(2\pi\)-periodic torus write \(e_p(x)=\exp(i p\cdot x)\), \(H_t e_p=e^{-t|p|^2}e_p\), \(U_A f(x)=f(Ax)\), and \(X=U_A H_a\). Write \(B=A^\top\). Choose \(0<b<a\) so small that
\[
            a|p|^2-\tfrac b2\big(|p|^2+|Bp|^2\big)>0
                        \qquad(p\ne0).
\]
The operator \(H_b^{-1/2} X H_b^{-1/2}\), initially on Fourier polynomials, is a weighted permutation of norm one. The same applies to the adjoint. In particular the self-adjoint operators
\[
         V=(X+X^*)/2,\qquad W=(X-X^*)/(2i)
\]
are between \(-H_b\) and \(H_b\) in quadratic form order. \(V\) preserves real functions and complex conjugation changes the sign of \(W\).

Use an odd integer \(m\ge7\) and the centered representatives \(\mathcal R\) of \(\mathbb Z^d/m\mathbb Z^d\). For \(h\in\mathcal R\) let
\[
           J_h f(x)=e_h(x)f(mx).
\]
These are isometries onto mutually orthogonal sectors with frequencies \(mp+h\). Their direct sum exhausts \(L^2\). Fix three nonopposite representatives \(h_1,h_2,h_3\) and \(0<\epsilon<1\). Define operators \(L_h\) on the original torus by
\[
\begin{aligned}
 L_0&=H_a,\qquad L_{h_1}=H_b,\qquad
 L_{h_2}=H_b+\epsilon V,\qquad L_{h_3}=H_b+\epsilon W,\\
 L_{-h}&=\overline{L_h},\qquad
 L_h=H_b\quad\hbox{on all remaining nonzero representatives}.
\end{aligned}
\]
The bar is conjugation on both sides by complex conjugation of functions. Each block is self-adjoint and bounded below by a positive multiple of \(H_b\) except for \(L_0=H_a\), also strictly positive in quadratic form. Define
\[
                \mathcal K=J_0 H_a J_0^*
                      +\lambda\sum_{h\ne0}J_h L_h J_h^*
 \tag{G3}
\]
for one sufficiently small \(\lambda>0\). It preserves constants and is self-adjoint, real and injective. If \(l_h\) is the kernel of \(L_h\), the kernel of \(J_h L_h J_h^*\) is \(e_h(x-y)l_h(mx,my)\), by Fourier expansion. All these kernels are analytic, by the Gaussian bounds. The \(h=0\) term has a positive minimum. Thus the finite perturbation is strictly positive pointwise for small enough \(\lambda\). This proves every kernel assertion.

Use the real and imaginary parts of the characters with frequencies \(h_1,h_2,h_3\), the coordinate vectors \(e_j^{\rm lat}\) and their multiples \(m e_j^{\rm lat}\). Here \(e_j^{\rm lat}\) denotes the lattice basis, as distinguished from the character \(e_p\). Remove duplications. For \(r_0\) real functions \(f\) take the probabilities \((1\pm c f)/(2r_0)\), \(0<c<1\). They include a full torus embedding in their span, already by the coordinate quadratures.

### 1.2. Extracting an experiment by legitimate words

The measured shifts give
\[
            M_{e_{-h}}\mathcal K M_{e_h} J_0
                           =\lambda J_0 L_h
                           \qquad(h\ne0).
\]
On sector zero, subtraction of the \(h_1\) list from the \(h_2,h_3\) lists and division by \(\lambda\epsilon\) recover \(V,W\). Thus \(X=V+iW\) and \(X^*=V-iW\) are both present as finite signed lists. No positivity is assigned to these tests. To separate their end letters from any neighboring test, pad by \(\mathcal K\) at both ends. On \(J_0 L^2\) the available operators are then
\[
               H_a,\qquad H_a X H_a,\qquad H_a X^* H_a ,
 \tag{G4}
\]
and shifts by coordinate characters via \(M_{e_{m e_j^{\rm lat}}}\). Each padded list preserves sector zero. There is therefore no leakage between successive lists in a continuum word evaluated from the constant.

The nontrivial frequency actions of (G4) are \(p\mapsto Bp\) and \(p\mapsto B^{-1}p\), with strictly positive Gaussian amplitudes. The second amplitude is the adjoint of the first. The lower proofs in [§§12–14](tails.md) use exactly these frequency properties, a radial Gaussian diagonal, and unit shifts. Their five-list cancellation (T33)–(T34) only requires a common quadratic at a fixed transition pattern. Every occurrence of \(K^*K=H_{2t}\) used for a diagonal filter can here be replaced by the measured \(\mathcal K\) on sector zero, with \(2t=a\). The total length increases by at most a fixed factor. All resulting lists have positive gaps, including their end transitions.

For a reversible hidden competitor the evaluation isometry on the padded lists still holds by reversal of the *original single* hidden step. In particular the support sets and the interpolation argument for remote group balls in T12 apply to \(J_0 e_p\). This yields the lower \(q+1\) when \(N\ne0\). For \(N=0\) the measured ordinary heat subexperiment gives the reversible lower \(d+1\). For an arbitrary directed competitor under (G1), the alternating cuts in T11 apply to the expanded lists. All hidden transitions are the same stochastic step. The coefficient bounds are finite at each fixed scale, which is sufficient when repeating at that scale. This proves the lower \(q\). The exponential lower bound when \(B\) has an expanding eigenvalue follows from (T35)–(T36) and the spaced binary digits of §12. The lower estimates use no assumption that the hidden model respects any decomposition of (G3).

### 1.3. Exact upper models

Here and in the extensions below we use the following sparse-matrix version of [T9 and §13.3](tails.md). Use the real Fourier basis \(\phi_i\), with frequency radii \(r_i\). Suppose a real analytic symmetric stochastic kernel with strictly positive minimum has, on the nonconstants, a real coefficient matrix \(c_{ji}\) with a uniformly bounded number of nonzero entries per row and column. Suppose
\[
          |c_{ji}|\le C\exp[-c(r_i^2+r_j^2)].
 \tag{G5}
\]
Make the enlarged graph using all nonzero coefficient pairs and the multiplication shifts of the measured finite trigonometric alphabet, including unit coordinate shifts. Then there is a bounded-degree countable reversible model satisfying (G1). If the enlarged graph has uniform polynomial growth \(O((1+L)^p)\), one may instead use every Euclidean dimension \(n>p\) and retain (G1).

For clarity, in (T31) replace the nonconstant part by
\[
                       \sum_{j,i} c_{ji} A_j W_{ji}G_i.
\]
Use every indicated dynamic edge for the common baseline and height distance. The bounded incidence changes all degree bounds by at most a fixed factor. The proof of (T28) is for each edge separately, so the two intertwining identities follow by summing. The transport of a profile to itself uses the same three cases. Adjointness follows from \(c_{ji}=c_{ij}\) and \(W_{ji}^*=W_{ij}\). The kernel estimate uses the absolutely summable coefficients in (G5), and its tail error is bounded by
\[
 C(1+|E|^2)\sum_{\max(r_i,r_j)>R}
                e^{-c(r_i^2+r_j^2)+C r_i}=o(1)
\]
since the core \(E\) has polynomial cardinality. All other steps, including the strictly positive site likelihoods and the separation or degree bounds, are unchanged. This verifies the extension for a fixed finite Fourier alphabet. No spectral cutoff on the hidden complement is needed.

For (G3) the complex Fourier matrix has uniformly bounded incidence and Gaussian decay because the number of sectors is fixed and the dynamic matrices are fixed and invertible. Passing to real quadratures costs at most a factor two in incidence. At the level of \(p\) in \(mp+h\), the graph steps are bounded translations, \(B\), \(B^{-1}\), and possible changes of sign. There are finitely many sector and quadrature labels. The polynomial-growth bound (T38) is \(O((1+L)^q)\) uniformly in the starting frequency. This gives the claimed upper \(q+1\). In the expanding case bounded degree supplies the exponential upper bound. This completes G1.

## 2. Audit of the schedule criteria

I find no obstruction to applying [SG, SH and SP](schedule.md) as stated. The following points are the ones used in extending them.

* In SG the ideal annihilated by one row is two-sided because the tested family commutes. The implication from a minimal prime to a nonzero finite invariant row uses the *least* localized nilpotence exponent for a fixed multiplier outside the prime. Positivity and row-mass preservation make the modulus of that row invariant, giving a finite closed support. The propagation to all classes uses the commutation again. No compactness or uniform lower bound on positive entries of the hidden matrices enters.
* In the field-norm argument finite-dimensionality at one row is sufficient. The positive-degree coefficients of the normalization norm have leading homogeneous parts with no common nonzero zero on the augmentation kernel. A nonzero constant norm would make that element a unit, impossible for augmentation zero. The finite list of exceptional units can thus be treated by integer combinations of orders. The cone separation uses absence of any positive product relation among nonidentity unit generators, established by the finite-class factor argument. These steps do not directly apply to a noncommuting family.
* In SH the sign-odd root resolvent has denominator \(1-pv\), since the switch changes the root holding entry to \(1-q\). The even denominator is \(1-qv\). Their stated linear combination uses \((1-pv)(1-qv)/v=z-1\). This verifies the scalar return identity including power zero. In the factorization the extra \(B^{r-1}\) is on the high-to-low entry only. Multiplying the low receiving columns on the right by another carrier power then implements the *sum* of grades even for a product of two different steps.
* In SP the simultaneous single-variable specialization must keep every nonzero norm on the finite-dimensional span nonzero. Distinct exponents after the translated power substitution do this on its finite bounded-degree coefficient space. Padding the numerator and the denominator to the same degree records the order at infinity, so their formal root difference depends only on the rational function. Reversing zero and one in the root weights implements a negative order because total divisor degree is zero. The compact remainder outside the unit neighborhoods is the reason a single disk works for the normalizing norm. There is no continuity claim for a deterministic integer graduation produced by taking least occupied degrees.

## 3. Exact products for noncommuting affine heat controls

For a control label \(s\) on the torus let
\[
         K_s e_p=\exp(i p\cdot b_s-p^\top Q_s p)\,e_{B_s p}.
 \tag{G6}
\]
Here \(B_s\) is integral unimodular, \(b_s\) a translation and \(Q_s\) a real symmetric positive definite quadratic. We use the following hypotheses.

1. All \(B_s\) lie in a fixed **finite** matrix group, and \(Q_s\ge c I\) uniformly for some \(c>0\). One may, in particular, take a compact positive family of quadratics.
2. The prescribed blank-product rules are any equalities between nonempty control lists which hold for the actual operators \(K_s\). The hidden kernels must realize those rules as exact matrix identities on their full site space.
3. There is a bound \(M\) and for each generator a probability polynomial \(p_s(Z)=\sum_{r=1}^M b_r(s)Z^r\) so that prescribed equal products have equal products of these polynomials. In particular one may use positive integer weights adding equally on the prescribed relations.

**Theorem G2.** For any finite strictly positive trigonometric likelihood tuple a common directed placement exists in \(d\) coordinates with exponential tails, satisfying every prescribed identity. The dependence is Borel, respectively continuous, whenever the control data and polynomial coefficients have that regularity. If the coordinate quadratures are available and the tested list products include even one nondegenerate ordinary heat step, the minimum under (G1) is \(d\).

Here 'include' for the last claim allows a fixed finite list whose product on the continuum is ordinary heat. Repeating that list between each observed letter gives the single-tick lower bound [AC §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md), counting all intervening jumps. The upper proof gives a homomorphism on the semigroup of all control products when all their equalities are imposed. We do not assume that distinct continuum products must have distinct hidden matrices.

**Proof.** Use the invariant labels of [T15](tails.md), obtained by flooring the maxima of absolute generic row evaluations over the finite group. In particular the low core \(F\) of labels of radius at most \(m\) and the high labels at each moving site are each invariant under all \(K_s\) and their adjoints. Real sine and cosine rotations from the translations stay within these labels. Choose \(a>0\) so small that
\[
               L=H_a,\qquad R_s=K_s H_a^{-1}
\]
are stochastic smooth operators with uniformly positive kernels. The inverse notation on Fourier polynomials leaves the covariance \(Q_s-aI\). It remains bounded below by a positive scalar covariance. The uniform kernel minimum follows by factoring out this common positive convolution, even when \(Q_s\) is unbounded above. The Fourier matrices of \(R_s\) have uniformly Gaussian tails. Define
\[
               X_{s,i}=L M_{g_i} R_s,\qquad
               \widehat K_s=L R_s=L K_s L^{-1}
 \tag{G7}
\]
in the notation of SH, with \(g_0=1\) and the \(g_i\) an orthonormal basis of the real span of likelihoods. Uniform locality of the multiplications follows from the labels. The last similarity is used on each finite invariant label, so that no unbounded similarity on the full Hilbert space is required.

We detail how to adapt (SH2)–(SH3). First choose a deterministic grade \(1\le r\le M\) independently for each occurrence of a step. Use the same carrier \(B\) and the same \(a_0,b_0\) of (SH1), distinguishing \(B\) from the torus frequency maps \(B_s\). Replicate the low core at every carrier vertex and group high labels in coarse ordinary cells as in SH. Multiply the coefficient of \(X_{s,i}\) from \(j\) at \(x\) to \(l\) at \(y\) by the following factor:
\[
\begin{array}{c|cc}
          & l\in F & l\in H_y\\ \hline
 j\in F   & (B^r)_{xy} & a_0(x)\\
 j\in H_x & (b_0 B^{r-1})(y) &1.
\end{array}
 \tag{G8}
\]
All high interactions are near in the invariant labels since the right factor \(R_s\) preserves each label. Every nonzero factor in (G8) is dominated by \(C(B^r)_{xy}\) on the relevant pairs, just as in (SH2). A run through low labels between two high segments gives \(b_0 B^j a_0=1\) for some integer \(j\ge0\). The initial and terminal low segments and wholly low word similarly contribute one. Hence stationary contraction of these matrices equals the continuum word. The internal product \(R_s L\) gives the actual \(K_s\) in the required order, without rearranging noncommuting operators.

For the positive site implementation retain the two kernels \(\mathsf L,Q_{s,r}\) of (SH3) with the following changes:

* Keep the kernel \(k_a^m\) for the low part of \(\mathsf L\), and use \(\zeta_j=e^{-a|p_j|^2/2}\) at frequency \(p_j\).
* In the low part of \(Q_{s,r}\), replace \(k_{s-a}^m\) by the **whole low-low kernel of \(R_s\)** in the finite quadrature basis. In its remaining terms use the coefficients (G8), including \(X_{s,i}\), set to zero for low-low interactions.

All orthonormal quadrature identities can be required simultaneously on the finite low space and measured triples. The stated uniform Gaussian estimates make both truncated kernels strictly positive at large \(m\) and both errors tend to zero by summation. In the sign perturbation the loss of \(\zeta_j^{-1}\) is absorbed by the factor \(L\) in (G7). All sums have bounded multiplicity at a fixed site for the fixed \(m\). The row sums and the common stationary restrictions follow by sign centering and preservation of the constant by \(L,R_s\) in both orientations. The same local contraction gives \(\mathsf L M_{G_i}Q_{s,r}\) equal to (G8) in the active coordinates, where \(G_i\) is the quadrature readout. In particular the blank transfer \(\mathsf L Q_{s,r}\) on the low block is \(B^r\otimes\widehat K_s\), on each high block it is \(\widehat K_s\), and it is zero on the complement.

The remaining issue is exact multiplication of the **site** steps \(P_{s,r}=Q_{s,r}\mathsf L\). In the low receiving columns of \(Q_{s,r}\) all terms factor through \(B^{r-1}\otimes R_s|_F\) on the right with one fixed left map. Indeed the leading kernel has \(B^r=B B^{r-1}\), and in the high-to-low term (G8) the carrier row is \(b_0 B^{r-1}\). The coefficients there have \(R_s\) on the right by (G7). In the high receiving columns the fixed left map is followed just by \(R_s\) on the corresponding high block. There are no additional columns. Thus multiplying on the right by a blank \(\mathsf L Q_{s',r'}\) adds \(r'\) in the first block and replaces \(R_s\) in both blocks by
\[
                            R_s\widehat K_{s'}=K_s K_{s'} L^{-1}.
\]
Iterating gives a site product depending only on the continuum product and the sum of grades, since the final \(\mathsf L\) is fixed. This calculation does not claim the individual products of \(R_s\)'s equal those of the \(K_s\)'s.

Finally choose \(P_s=\sum_r b_r(s)P_{s,r}\). Multilinearity preserves every mixed word and the polynomial products give precisely the law of the sum of grades. This proves the full matrix rules, including those equating lists of unequal lengths. All construction parameters are fixed before the schedule is used, giving the stated regularity and dimension.

## 4. A noncommutative schedule obstruction

We prove the converse of G2, including continuous steps. The proof works for any semigroup of controls in an abelian group extended by a finite group. It does not require an identity-linear control, an inverse control, or any closure of the list of generators under conjugation.

Let \(G\) be a finite group acting on the right on an abelian group \(M\). Write pairs in the convention
\[
                 (g,u)(h,v)=(gh,u\cdot h+v).
\]
Take a family of generating controls \(s=(g_s,u_s)\), possibly indexed with repetitions, such that the \(g_s\) generate \(G\). Call products of linear part \(1_G\) pure. Pure products commute. Define the orbit sum
\[
                     F(s)=\sum_{h\in G} u_s\cdot h.
 \tag{G9}
\]
Then \(F\) is additive on products regardless of order. The empty word has product the identity. Only nonempty product identities are imposed on hidden kernels.

**Theorem G3.** Suppose stochastic matrices \(T_s\) on a countable set have common invariant probability positive at every site. Assume the union of one-step supports is locally finite in the outgoing direction. Every equality between nonempty products of controls must hold as an equality of products of the \(T_s\). If all \(T_s\) have only infinite classes, then the generators have a bounded **positive integer grading** respecting every equality of sums of the \(F(s)\). For Borel hidden matrices and Borel \(g_s\) the grading is Borel in the generator. For continuous hidden matrices and continuous \(g_s\) on a compact generator space, there are continuous probability polynomials of uniformly bounded positive degrees with this same rule.

Conversely any such grading or polynomial assignment supplies the corresponding stationary family with infinite classes already on a separated line, using powers or polynomial mixtures of a fixed lazy inward-biased walk with geometric invariant probability. Thus the conclusion is an exact criterion for bare schedules in each regularity class. It is also sufficient to ask in the criterion only that the weights or polynomials respect equal control products, since the same walk construction then qualifies for the necessity theorem. All assertions about regularity here are on the generators.

### 4.1. Bridges and a finite row algebra

For each \(h\in G\) fix a word \(a_h\) of linear part \(h\) and a word \(b_h\) of linear part \(h^{-1}\). Positive words suffice since \(G\) is finite. Take \(a_1,b_1\) empty. Define the pure words
\[
       \tau=\prod_{h\in G} b_h a_h,\qquad
       A_s=\prod_{h\in G} b_{g_s h}\,s\,a_h ,
 \tag{G10}
\]
in a fixed order. The \(M\)-coordinate of \(A_s\) equals the \(M\)-coordinate of \(\tau\) plus \(F(s)\), by summing the pair multiplication rule and reindexing \(g_s h\). Use the same letters for the corresponding hidden matrices, with the empty word represented by the identity. All these matrices commute. In particular if two nonempty lists of lengths \(k,l\) have equal sums of \(F\), the product of their \(A\)'s agrees after multiplying the first by \(\tau^l\) and the second by \(\tau^k\). For \(G=\{1\}\), \(\tau=I\).

Fix a site \(x\). Let \(R_0\) be the unital complex algebra generated by the matrices in (G10), modulo the ideal of those killed on the left by \(\delta_x\). It is a commutative algebra of finitely supported rows, with augmentation \(e\) given by the row sum. The rows of the \(A_s\)'s have support in one finite set, since all words in (G10) have uniformly bounded length. Thus \(R_0\) is finitely generated. Localize at the augmentation maximal ideal, so every element of nonzero augmentation is inverted. Then divide out the nilpotent elements. In this reduced local ring form
\[
                           f_s=A_s/\tau .
 \tag{G11}
\]
Each has augmentation one and all lie in one finite-dimensional span. They satisfy every multiplicative identity arising from equal sums of the \(F(s)\) on nonempty lists. The only delicate issue is that division by the bridges might have allowed a positive product of these fractions to become one.

### 4.2. A finite row cannot return after arbitrarily long directed diffusion

Let \(P\) be a stochastic matrix with finite outgoing supports, positive invariant probability \(\pi\) and only infinite classes. Let \(r\) be a finitely supported complex row of mass one and \(U_j\) arbitrary stochastic matrices preserving \(\pi\). Then the sequence
\[
                         r U_j P^{n_j},\qquad n_j\to\infty
 \tag{G12}
\]
cannot be a fixed finitely supported row of mass one.

Indeed \(|r|\le C\pi\), so all \(rU_j\) are bounded by the same multiple of \(\pi\). After a subsequence their densities converge in \(L^2(\pi)\) to the density of a row \(w\), by diagonal selection and domination. Right multiplication by \(P\) acts contractively on densities via the stationary adjoint. If (G12) were the fixed row \(v\), the densities of \(wP^{n_j}\) would converge to that of \(v\). The decreasing norms of the full sequence of iterates therefore imply
\[
                 \|vP^k/\pi\|_2=\|v/\pi\|_2\qquad(k\ge1).
\]
Equality in conditional Jensen says \(v_y/\pi_y=(vP^k)_z/\pi_z\) on every positive \(P^k(y,z)\). Thus if \(y\) belongs to the finite nonempty support \(E\) of \(v\), so does every \(y'\) having, for some common length \(k\), a path to a common endpoint with \(y\).

Fix \(y\in E\) and a return loop of length \(b\ge1\) there. Positive stationarity makes each positive edge reversible by a finite path, so such a loop exists. Suppose \(y'\ne y\) is reached from \(y\) in \(jb\) steps. Choose a return path to \(y\) of length \(l\). From \(y'\) take this return and then \(b-1\) copies of the loop consisting of the outward path and the return. The resulting length \(l+(b-1)(jb+l)\) is divisible by \(b\), so \(y\) reaches the same endpoint \(y\) in that length by its original loop. Hence \(y'\in E\). All reachable states from \(y\) now lie in the union of the first \(b\) forward neighborhoods of the finite set \(E\), a finite class. This contradiction proves (G12).

### 4.3. Killing a spurious unit by finite differences

Suppose a nonempty list \(s_1,\ldots,s_k\) satisfies \(\prod_i f_{s_i}=1\). Fix a common positive exponent \(m\) of \(G\) and take the pure product \(c=\prod_i s_i^m\). Form
\[
          W_j=\prod_{h\in G} b_h c^j a_h\quad(j\ge0),
          \qquad W_0=\tau,\quad \sigma=W_1.
\]
The \(M\)-coordinate of \(W_j\) is that of \(\tau\) plus \(jm\sum_i F(s_i)\). In particular, as actual matrices,
\[
             \sigma W_j=\tau W_{j+1},\qquad
             \tau^{km-1}\sigma=\left(\prod_i A_{s_i}\right)^m .
 \tag{G13}
\]
All the matrices here are pure and commute. The element
\(\left(\prod_i A_{s_i}\right)^m-\tau^{km}\) is nilpotent in the localization of \(R_0\). Clearing one denominator gives a finitely supported row \(v\) of mass one and an integer \(l\ge1\) with
\[
                              v(\sigma-\tau)^l=0.
\]
Indeed the clearing multiplier has nonzero augmentation, and the extra \(\tau^{(km-1)l}\) can be absorbed into the row. This step only uses matrices in \(R_0\) until applying the actual equality (G13).

Multiply this row identity by \(W_j\). The first relation of (G13) yields
\[
                         v\tau^l\,\Delta^l W_j=0,
                         \qquad \Delta W_j=W_{j+1}-W_j.
\]
The exponent of the bridge is fixed, independent of \(j\). Thus the rows \(r W_j\), with \(r=v\tau^l\), form a polynomial sequence in \(j\) of degree at most \(l-1\) in every coordinate. Their total variations are uniformly bounded by that of \(r\), so the sequence is constant, equal to the finite row \(r\tau\) of mass one. But the factor at \(h=1\) is \(c^j\), a product of commuting pure matrices. Moving the first of its factors to the end gives \(W_j=U_j T_{s_1}^{mj}\) for a stochastic \(\pi\)-preserving \(U_j\). This contradicts (G12). Hence no nonempty positive product of the fractions in (G11) equals one.

### 4.4. Integer and continuous conclusions

For precision the reduced ring in (G11) can have several components, and discarding one arbitrarily need not preserve the preceding conclusion. Let \(R\) be the complex subalgebra generated by the fractions in that reduced localization. It is a finitely generated reduced algebra, so embeds in the product of its finitely many minimal-prime quotients \(R_i\), which are domains. Each minimal prime lies in the augmentation ideal. Indeed any element outside that ideal is a unit in the ambient local ring, hence a non-zero-divisor on \(R\), while an element in a minimal prime is a zero divisor or zero by localization there. Thus each \(R_i\) inherits augmentation, and the images \(f_{s,i}\) all have augmentation one.

Use [SG section 1.3](schedule.md) on the finite-dimensional span in each domain. The sum \(d_0\) of the normalization norm degrees is additive, nonnegative and bounded on the generators. Its zero generators form a finite set of tuples of units, by the finite normalized-unit argument in SG on each component. Their multiplicative group modulo componentwise constants is finitely generated and torsion-free, since an element with a constant power in a complex function field is constant. A nonnegative nontrivial relation would give a positive product of generators equal to one, since augmentation fixes every constant. This was excluded in section 4.3. Separate the finite list strictly by a rational linear functional on that group. Orders of field norms in the individual components span its rational dual by the separation argument of SG. A cleared integer combination \(d_1\) therefore gives the required positivity on the exceptional units, with a uniform bound on all generator values. Then \(L d_0+d_1\) for a large integer \(L\) is the positive bounded grading. Finite-dimensional row coordinates, multiplication by the fixed fraction \(1/\tau\), and finitely many polynomial degree and order tests preserve Borel regularity.

In the compact continuous case apply [SP sections 6.1 and 6.2](schedule.md) with the following modification. Specialize the normalization norms in each component and multiply the resulting polynomials, taking constant one for dimension-zero components on normalized elements. This product is nonconstant exactly off the exceptional unit tuples. Use the other specialized norms on their individual components to implement \(d_1\) by the Laurent polynomials (SP1) there, and multiply over the finite list. Near each unit tuple the product is the prescribed positive monomial. The specialized normalization product gives a finite root at every other tuple. A single bounded disk catches at least one root on the compact complement of the unit neighborhoods. The same multiplication by a high power as in SP gives continuous positive-length probability polynomials, preserving every relation. This proves G3.

### 4.5. The criterion for affine heat

**Theorem G4.** In (G6) assume the finite-group and uniform positive covariance hypotheses of G2. Let the finite strictly positive trigonometric likelihood tuple span the coordinate quadratures. Impose all equalities between nonempty products of the continuum controls as matrix equalities on the hidden family. Define
\[
        F(s)=
        \left(\sum_{g\in G} g^\top Q_s g,\
                       \sum_{g\in G}g^\top b_s\pmod{2\pi}\right).
 \tag{G14}
\]
An exact common separated bounded-jump stationary model exists if and only if there is a bounded positive integer grading preserving equal sums of \(F(s)\). The equivalence holds with Borel regularity on the generators when the data are Borel. With continuous data on a compact parameter space, a continuous hidden model exists if and only if the positive-degree probability polynomials of G3 exist. In each positive case the construction has exponential stationary tails and placement dimension \(d\), which is minimal among directed models satisfying (G1).

To check the multiplication convention, applying (G6) to the product \(K_s K_{s'}\) gives linear part \(B_s B_{s'}\) and parameters
\[
             (B_{s'}^\top Q_s B_{s'}+Q_{s'},\,
                   B_{s'}^\top b_s+b_{s'}).
\]
The representation of these triples by operators is faithful. Nonzero Fourier multipliers determine the lattice permutation, their moduli determine the quadratic form by polarization, and the remaining phases determine the translation. Thus G3 applies to the right action used in (G14), once infinite classes are known.

Fix a generator \(s\) and raise it to a common group exponent \(m\). The resulting continuum control is convolution with nonzero multipliers \(\lambda_p=\exp(i p\cdot b-p^\top Qp)\). It gives a mixing single-gap observation law by the positive kernel minorant. Its word table has infinite Hankel rank. Indeed successive shifts by coordinate characters, interspersed with the convolution, produce any character from the constant up to a nonzero scalar. Matching opposite shifts in the prefix produces the dual characters, again with nonzero scalars. Thus arbitrary finite identity matrices occur after normalization at the cut. A finite \(T_s\)-class would give a stationary component of this ergodic single-gap law via its \(m\)-th power. That component would be the entire law, impossible by the rank bound. This proves necessity without any tail hypothesis. Sufficiency follows from G2 since \(F\) is additive on products.

For the sharp dimension with (G1), the same power has the one-step selectors of [AC section 4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md). In their common-length loops the translation adds the common nonzero multiplier \(\exp(i L v\cdot b)\) on the input frequency \(v\), after normalizing the path at zero. This factor does not alter the Gaussian interpolation. All normalized scalar shifts are allowed and the identity selector returns exactly one at zero. Thus the original lower bound \(n\ge d\) applies with each power counted as \(m\) jumps. This proves G4.

## 5. Exact products and microscopic adjoints together

**Theorem G5.** Keep G4 and suppose the family of continuum controls is closed under stationary adjunction. Write \(s^*\) for a label giving \(K_s^*\). Require \(P_{s^*}=P_s^*\) on the microscopic side, in addition to every blank-product identity. Then existence is governed by the **covariance sums alone**:
\[
                          D(s)=\sum_{g\in G}g^\top Q_s g .
 \tag{G15}
\]
Equal sums of \(D(s)\) must admit equal sums of bounded positive integer weights, or equal products of continuous positive-length probability polynomials in the compact continuous version. These criteria are necessary and sufficient. The same statement holds with Borel weights for Borel generators. For the regularity statements assume the adjoint involution on the label space is correspondingly regular, as it is on the space of triples. Moreover in this adjoint-closed experiment the ordinary directed criterion of G4 also reduces to (G15). When feasible, the **exact adjoint minimum is \(d+1\)** with no tail assumption, while the concentrated directed minimum is \(d\).

**Necessity.** The adjoint triple has frequency matrix \(B_s^{-1}\), covariance \(B_s^{-\top}Q_s B_s^{-1}\), and translation \(-B_s^{-\top}b_s\). Consequently
\(F(s)+F(s^*)=(2D(s),0)\).
Symmetrize the weights from G4 by adding the two weights, or the probability polynomials by multiplying them. This respects every equality on (G15) and is unchanged under the involution. Conversely (G15) is additive on products. Assignments respecting its equal sums give the required product rules, and they take the same value on each adjoint pair. For the lower bound the sampled two-transition step \(K_s^*K_s\) is ordinary heat with quadratic \(2Q_s\), while the corresponding \(P_s^*P_s\) is reversible and moves at most twice the jump cap. Apply the [reversible torus lower bound](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/jump-review.md) in its oblique metric version. This does not require (G1).

**A common family of spectral blocks.** Group the real nonconstant Fourier quadratures by the finite \(G\)-orbits of their frequencies, including both signs. Each block has bounded multiplicity, and \(K_s\) acts by a real matrix \(C_\alpha(s)\) on block \(\alpha\). Each matrix-product identity on the continuum holds in every block in the same order. Join blocks when any measured Fourier multiplication connects their indices. Include coordinate shifts for connectivity. A radius-\(l\) ball of this graph has size \(O((1+l)^d)\) uniformly. Indeed a path lifts to a word of shifts of bounded size and elements of the finite group with signs. Its endpoint is at distance \(O(1+l)\) from one of the boundedly many group images of the initial frequency.

We use the base, head averages, short profiles and **projection** channels of [Theorem S, sections 3 to 5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md) in \(d+1\) spatial coordinates, on this graph of blocks. A block counts as one type and its finitely many real basis vectors receive the identical profile. Use a core of blocks intersecting frequency norm at most \(R\). It has size \(O((1+R)^d)\), includes the measured frequencies for large \(R\), and leaves only frequencies of norm above \(R\) outside. The needed properties of S are the following.

* Each block profile gives a nonnegative scalar function \(u_\alpha\) of unit norm on the base vertices, identically one in the core and the first layer. The active count at each vertex is uniformly finite. For adjacent blocks the inner products \(a_{\alpha\beta}=\langle u_\alpha,u_\beta\rangle\) are arbitrarily close to one, with the precision fixed before choosing \(R\).
* There is a reversible bounded-range stochastic baseline \(B\). Take its average with the identity to make the holding floor at least \(1/2\). Off the core the channels \(W_\alpha\) are self-adjoint projections supported in both variables where \(u_\alpha\ne0\). They satisfy
\[
                 W_\alpha u_\alpha=u_\alpha,\qquad
                 W_\alpha u_\beta=a_{\alpha\beta}u_\alpha
 \tag{G16}
\]
for every adjacent block, and \(0\le W_\alpha\le C(1+R)^{2d} B\) entrywise. In the first stage this is \(M_{u_\alpha}E_*M_{u_\alpha}\) using the head-group average. In the second it is \(p_A M_{u_\alpha} E_A M_{u_\alpha}\) using the conditional average in the coarsest cells across its type support \(A\). The normalization follows from \(E_*(u_\alpha^2)=1\) or \(p_A E_A(u_\alpha^2)=1\) on its support. Coarsest-cell grouping is important here. The two-profile conditional transport of [T9](tails.md) would not in general be a projection.
* The base has bounded occupancy on the lattice for each fixed core, exponential spatial tails, and a common finite jump bound. The bounds on the number of active real variables and the multiplication degree change by only the fixed block multiplicity.

Let \(B_s=p_s(B)\) with the grading read as \(p_s(Z)=Z^{h(s)}\) in the deterministic case. Thus \(B_s\) is stochastic, reversible, and entrywise at least \(2^{-(M-1)} B\) since the carrier can hold on the other steps. Its \(M\)-step range bound suffices uniformly. Use \(W_{\alpha,s}=B_s\) in the core, and \(W_{\alpha,s}=W_\alpha\) elsewhere.

**Realizing the blocks.** At each vertex use the finite fiber variables \(A_i\) of [T9 section 10.4](tails.md), with the adjacent triple correction \(a_{\alpha\beta}^{-1}\) between indices of blocks \(\alpha,\beta\). The overlap for indices in the same block is one. Every triple involving a further measured index has correction one by the core plateau. For fiber means \(G_0\) and coefficients \(G_j\) use
\[
          P_s G=B_s G_0+
             \sum_\alpha\sum_{i,j\in\alpha}
                     A_i C_\alpha(s)_{ij} W_{\alpha,s}G_j .
 \tag{G17}
\]
The stochasticity, positivity and intertwining are as in G1. More explicitly, every term has a Gaussian bound \(C\exp(-c'(|p_i|^2+|p_j|^2))\) uniformly since \(G\) is finite and \(Q_s\ge cI\). The low terms share the baseline \(B_s\), so division by that entry on a positive edge recovers the positive continuum kernel up to the uniformly small fiber error and the core truncation. The high terms divided by that entry are bounded by the Gaussian tail times \(C 2^M(1+R)^{2d}\). Choose the fiber precision first and then \(R\) large. Equation (G16) cancels the measured triple corrections. Thus \(J\phi_i=u_\alpha A_i\), \(J1=1\) yield \(P_s J=J K_s\) and \(P_s M_{J f}J=J K_s M_f\) for each measured likelihood. In particular all words agree with the same strictly positive site tuple. The uniform kernel minimum here follows by factoring out the common lower covariance exactly as in G2.

For multiplication decompose the whole site space orthogonally into the scalar base, each active frequency block on its active base vertices, and the unused fiber complement. On the scalar base (G17) gives \(B_s\). In a core block it gives \(C_\alpha(s)\) tensored with \(B_s\). In a noncore block it gives \(C_\alpha(s)\) tensored with the fixed projection \(W_\alpha\), restricted to the common active set of that block. On the last complement it is zero. Products therefore give the continuum matrix products and precisely the claimed polynomial products of the carrier, or one copy of the fixed projection. This proves all identities on the whole site space, including for unequal lengths. Transposition gives the required adjoint relation on each block. The construction is continuous in the input matrices and coefficient vectors when that condition is imposed. Splitting the bounded multiplicities into separated cells finishes G5.

## 6. Arbitrarily many noncommuting generators inside the first Fourier band

The preceding joint work with [the fixed-control theorem TG](review-tails.md) gives a stronger autonomous result than G1. Both the variable heat clock of T13 and the extra measured frequencies of G1 can be removed.

**Theorem G6.** For every \(d\ge2\) and finite list \(B_1,\ldots,B_k\in GL_d(\mathbb Z)\), form
\[
                   \Gamma=\mathbb Z^d\rtimes\langle B_1,\ldots,B_k\rangle .
\]
There is a **single** strictly positive, real analytic, symmetric stationary Markov kernel on the connected standard \(d\)-torus, positive definite as an operator, for which the usual first-harmonic measurement
\[
      \frac{1\pm c\cos x_j}{4d},\qquad
      \frac{1\pm c\sin x_j}{4d},\qquad 1\le j\le d,\quad 0<c<1
 \tag{G18}
\]
has the following exact placement properties.

* A finite-dimensional placement exists in the reversible class or in the directed class with (G1) exactly when \(\Gamma\) has polynomial growth.
* For growth degree \(p\), the reversible minimum is \(p+1\) with arbitrary stationary tails. The concentrated directed minimum lies between \(p\) and \(p+1\). In the other case the necessary graph growth in either class is exponential and a bounded-degree countable reversible model satisfying (G1) exists.

In particular choose the three generators \(B_i=I+E_{i,i+1}\) in \(d=4\). With just the sixteen positive probabilities (G18) at one fixed tick, one autonomous kernel has exact reversible minimum **21**, and directed minimum **20 or 21** under (G1). For comparison the same likelihood tuple with standard ordinary heat has minima 5 and 4 in those classes. The matrix group is an ingredient of the construction only. The record itself supplies no generator choices.

### 6.1. A finite residue construction

Fix \(a>0\), put \(X_i=U_{B_i^\top}H_a\), and choose \(b>0\) as in G1 uniformly for all \(i\). In (G3) use one reference sector with \(L_h=H_b\), and two sectors for each generator with \(L_h=H_b+\epsilon (X_i+X_i^*)/2\) and \(L_h=H_b+\epsilon (X_i-X_i^*)/(2i)\), respectively. In the last denominator \(i\) is the imaginary unit. Use the conjugate sectors as before. Set every other \(L_h\), including \(L_0\), equal to \(H_a\). All nonzero sectors have the same prefactor \(\lambda>0\). Choose the \(2k+1\) distinguished representatives in the positive first-two-coordinate quadrant at a common integer \(\ell^1\) radius \(r>2k+1\), with both coordinates positive and all other entries zero. Take the modulus \(m>2r+1\) odd. The arguments of G1 establish all kernel properties unchanged. This construction has Gaussian bounds (G5).

Let \(T\) denote the resulting one-step operator. All lists in the rest of this proof use only \(T\) and the signed coordinate characters in (G18). For a chosen distinguished \(h\) take a monotone unit-step path to \(h\) within that quadrant, with multipliers \(M_{e_{a_j}}\) implementing the successive shifts. Put a transition between each pair of shifts, and a transition before the first shift in order of action. Call the resulting operator \(R_h\). No proper nonempty prefix lies in a distinguished sector or crosses the residue boundary. Thus
\[
                  R_h J_0= \lambda^{r-1} J_h H_a^r .
\]
More precisely, on an arbitrary individual sector a coordinate multiplier always changes the residue by the prescribed increment, and \(T\) never changes the residue. Hence \(R_h^* J_h=\lambda^{r-1}J_0 H_a^r\), including the absence of other sectors. We deduce
\[
                R_h^* T R_h J_0
                    =\lambda^{2r-1} J_0 H_a^r L_h H_a^r .
\]
These lists are padded and have only positive observation gaps. Subtract the reference, combine the real and imaginary parts, and normalize. This gives the controlled monomial maps
\[
                    H_a^r X_i H_a^r,\qquad
                    H_a^r X_i^* H_a^r
 \tag{G19}
\]
on sector zero. Their amplitudes are strictly positive Gaussians and they are actual formal adjoints of the corresponding complex tests.

For a unit translation on the reduced frequency \(p\), use \(m\) consecutive unit shifts of a single ordinary coordinate, with one \(T\) between every two and at both ends. All visited nonzero residues are on a coordinate axis and avoid the distinguished sectors. The final frequency is \(m(p+e_j^{\rm lat})\). The multiplier is strictly positive, a constant times an exponential of an inhomogeneous quadratic in \(p\), since the centered representative wraps exactly once. The inverse translation is similarly available. In fact the number of intermediate heat factors before and after the wrap is the same, so the multiplier is a constant times
\[
              \exp\left[-a\frac{m+1}{2}
                           (|p|^2+|p+e_j^{\rm lat}|^2)\right].
\]
The orientation change substitutes the opposite shift. No large measured frequency is used.

### 6.2. Proof interface with the group tests

We record the points in [TG](review-tails.md) needed to use these powers in a single word table.

1. The tests for group elements \(g\) are padded lists of length \(O(1+|g|)\) acting by \(e_v\mapsto c_g(v)e_{gv}\) with positive \(c_g(v)\), their formal adjoints available with the same cost. The translations just constructed have all these properties. In the common-positive-multiplier lemma TG-A the factors from \(c_g\) cancel in the two loop exponents being subtracted. The extra quadratic damping therefore changes only the positive baseline, which is never inverted on the whole Hilbert space. A radial \(H_a\) is available on sector zero by one application of \(T\).
2. In the exponential-growth case replace each fixed monomial translation list by its all-blank version when the digit is zero. Its leading quadratic is unchanged, namely \(a(m+1)|p|^2\), and the opposite digit has the opposite linear term. Thus the five-list identity (T33)-(T34) still holds exactly, and the expanding-power construction uses only available words.
3. On the reversible hidden model the isometry follows by reversing the original autonomous words. Every character in sector zero is reachable because the weighted translations have nonzero multipliers. The support relation of [T12](tails.md) and the local interpolation of TG-B therefore apply directly. On the directed side the alternating products are expanded in the actual single transition and actual likelihoods before truncating one cut. Their norm cost is at most exponential in the repetition count at each fixed scale. No positivity of the formal signed monomial tests is assumed on the microscopic model.

For infinite linear group these observations give the lower bounds from TG. With finite linear group the degree-\(d\) lower bound works unchanged. To justify the extra unit for reversibility when the reduced shifts are weighted, here are the multiscale details. Take the translation subgroup in TG-A with \(Q(v)=a|v|^2\). At cost \(O(s)\) it produces, with a common strictly positive diagonal factor, the monomials of degree exactly \(s\) in \(e^{-Q(v-u)}\) with \(\|u\|_\infty\le s\), enlarging the length bound by a fixed factor for the lattice norm. Their sums of shifts fill the whole integer box \(\|b\|_\infty\le s^2\). After scalar normalization all these multipliers are one common positive function times \(e^{2a v\cdot b}\). Tensor polynomial interpolation therefore gives a filter selecting zero exactly on \(\|v\|_\infty\le 2m_0\) at cost \(O(\sqrt{m_0})\).

In the reversible representation restrict the evaluation rows to \(\|v\|_\infty\le m_0\) on sector zero. At **every** site the rows of its \(C(L+\sqrt{m_0})\)-neighborhood span the common coordinate vectors for \(\|v\|_\infty\le L\) when \(L\le m_0\). Apply the shift by minus the desired index and then the preceding filter. The one surviving image is a nonzero multiple of the constant. This is the exact row hypothesis of [the multiscale argument J, sections 3–5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/jump-review.md), now without bad sites or approximation errors. To see the resulting count directly, take finite nested concentric balls \(E'\subset E\) with a buffer of \(C' m_0\) and \(|E|\le2|E'|\). Such a pair exists since otherwise iterated enlargement by that buffer contradicts polynomial packing. Use nested maximal nets on \(E'\) and then extend on \(E\) as in J, at radii \(R_i=8^i R_0\) from a sufficiently large multiple of \(\sqrt{m_0}\) to \(m_0\). The cells centered at the net points of \(E'\) contain their \(R_i/4\) balls, and each such parent has such a child. Their counts satisfy \(G_i\gtrsim |E'|/R_i^d\) in dimension \(d\). Each spans the same coordinate subspace of dimension \(b_i\asymp R_i^d\) at scale \(i\) by taking \(L=\lfloor c R_i\rfloor\) with fixed small \(c\). Merge those children first. The loss in the sum of row ranks on passing to parents is at least \((G_i-G_{i+1})b_i\), by the common subspace. Including the final ranks gives
\[
          |E|\ \ge\ G_0 b_0+\sum_{i\ge1}G_i(b_i-b_{i-1})
                           \ \gtrsim\ |E'|\log m_0 .
\]
This excludes the critical dimension \(d\).

For the upper bound, projection of the real Fourier graph onto \(p\) in the sectors \(mp+h\) changes each observation edge to a bounded translation, and each operator edge to a generator or its inverse or the identity, up to signs. Consequently its uniform growth is bounded by a constant times the growth of \(\Gamma\) at a constant multiple of the radius. Apply the sparse-matrix construction of section 1.3. This proves G6. The elementary-shear example uses the group \(UT_5(\mathbb Z)\), with growth degree \(4+2\cdot3+3\cdot2+4\cdot1=20\).

### 6.3. Number of probes versus number of directions

The full-rank tuple in (G18) can instead be reduced to four real probes in every \(d\ge2\), if injectivity of the raw observation map is dropped. Use only the two quadrature pairs in the first two coordinates. Include additional distinguished sector pairs for both signs of each missing unit translation, taking \(X_{j,\pm}=M_{e_{\pm e_j^{\rm lat}}}H_a\) instead of an automorphism in those pairs. The norm of \(H_b^{-1/2} X_{j,\pm} H_b^{-1/2}\) is finite for \(b<a\) by completing the square, so a smaller fixed \(\epsilon\) ensures the form inequality in G1. These terms are Gaussian and add only unit translations to the enlarged graph. On sector zero the recovered generator is a weighted shift with leading quadratic independent of the sign and opposite linear terms. Use \(T^{2r+1}\) as the corresponding blank with the same quadratic term. The support and interpolation arguments in section 6.2 are unchanged. Thus the same conclusions hold with the eight probabilities formed from the four real probes. This is a claim about the presented smooth dimension and the minimum placement, not an assertion of the least possible smooth dimension for that reduced readout.

## 7. One ordinary binary reading already gives the 21-dimensional obstruction

A single scalar can replace all the quadratures for the polynomial-growth examples, including the four-torus. The kernel changes. A signed experiment must separate propagation in opposite directions even though the scalar is real and the actual step is symmetric. Also, merely compressing an operator to a subspace does not let one compose the compressed words. The lists below preserve the designated subspace exactly.

**Theorem G7.** Let \(d\ge2\). Fix finitely many elementary shears \(B_i=I+E_{r_i,s_i}\), \(r_i<s_i\), on \(\mathbb Z^d\), and let \(p\) be the polynomial growth degree of the group generated by those shears and all unit translations. Assume the list of shears is nonempty. There exist

* one symmetric, strictly positive, analytic Markov kernel \(T\) on the standard \(d\)-torus with uniform invariant probability, positive definite and injective as an operator,
* one strictly positive binary probability tuple \((1\pm f)/2\) with a trigonometric polynomial \(f\) depending on the **first angular coordinate alone**,

such that the exact reversible placement minimum is \(p+1\), and every directed model satisfying (G1) needs at least \(p\) coordinates. A reversible model satisfying (G1) exists in \(p+1\) coordinates. In particular \(p=20\) for the three simple shears in four dimensions. Only one binary trial is made at each tick. The control tests are derived by linear combinations of ordinary positive-gap words.

The same bounds hold with any additional finite strictly positive trigonometric probes, provided the scalar remains in the measured linear span. Thus the example can independently have full differential rank. For the scalar by itself no claim about its least smooth realization dimension is needed.

### 7.1. Frequencies and the single scalar

Index the affine generators \(g_i\) by the chosen shears and the \(d\) positive unit translations on the frequency lattice. Write \(g_i^-(v)=-g_i(-v)\). We will recover the action \(e_v\mapsto c_i(v)e_{g_i v}\) for some strictly positive amplitudes. No inverse Fourier multiplier is needed.

For each index \(i\) choose integers \(a_i,b_i,c_{i1},c_{i2}\) from distinct powers of a common base larger than 100, using distinct powers also across indices. Set
\[
                         d_{ih}=b_i-c_{ih}\qquad(h=1,2).
\]
These integers may be signed. In tests of equalities among at most ten of the displayed numbers, signed freely, the independent powers can be treated as formal independent symbols, by dominance of the largest nonzero power. Use a common odd modulus \(m\) greater than twenty times the maximum absolute value of all the numbers. Write \(J_u g(x)=e^{iu x_1} g(mx)\) when the sector is on the first coordinate axis. Use the full set of centered residue vectors of \(m\mathbb Z^d\) as in G1. In the short tests below there is no carry out of the specified axis representatives.

Use the real scalar \(f\) with support on
\[
                \mathcal F=\{\pm a_i,\ \pm c_{ih},\ \pm d_{ih}\}_{i,h}
\]
in the first angle. All nonzero Fourier coefficients have the same small modulus \(\eta>0\). Take positive real coefficients at \(a_i,c_{i1},d_{i1},d_{i2}\), the coefficient \(\mathrm i\eta\) at \(c_{i2}\), and conjugates at opposite frequencies. Choose \(|\mathcal F|\eta<1\). In particular the \(b_i\)'s are **absent** from the scalar, although \(b_i=c_{ih}+d_{ih}\) has two decompositions. This permits an oriented operator to be isolated from a real observation.

### 7.2. A positive symmetric operator

Fix \(a>0\) and put \(H(v)=e^{-a|v|^2}\). On the zero sector let \(T\) act by \(H_a\). At all ordinary nonzero residue sectors let it act by \(\mu_u H_a\), \(\mu_{-u}=\mu_u>0\). Put \(\mu_0=1\). The special sectors are precisely the \(\pm a_i,\pm b_i\). On each mutually orthogonal pair
\[
                   J_{a_i}e_v,\quad J_{b_i}e_{g_i v}
\]
use the real symmetric matrix
\[
    H(v)\,\frac12
        \begin{pmatrix}
           \lambda_i^++\lambda_i^-&\lambda_i^+-\lambda_i^-\\
           \lambda_i^+-\lambda_i^-&\lambda_i^++\lambda_i^-
        \end{pmatrix},
          \qquad 0<\lambda_i^-<\lambda_i^+ .
 \tag{G20}
\]
On the negative sectors use the conjugate action, replacing \(g_i\) by \(g_i^-\) in this display. Since the \(g_i\) are affine lattice bijections the pairs exhaust all the special sectors. Every eigenvalue is positive. Use a distinct coefficient for each opposite pair \(\pm c_{ih}\), and one further common coefficient for all remaining nonzero ordinary sectors. Choose these parameters and the distinct \(\lambda_i^\pm\) sufficiently small and with their logarithms rationally independent together with \(a\). This is possible by avoiding countably many proper hyperplanes. The lower bound from the sector-zero kernel \(H_a(mx,my)\) dominates the remaining summands, since their Fourier sums are uniformly bounded by a fixed multiple of \(\sum_v H(v)\) times the largest chosen coefficient. Thus \(T\) is real, stochastic, strictly positive and analytic. It is symmetric with trivial nullspace.

### 7.3. A polynomial test of three marked positions

Consider the operator
\[
              T^{l_3} M_f T^{l_2} M_f T^{l_1} M_f T^{l_0},
                      \qquad l_0,l_1,l_2,l_3\ge1 .
 \tag{G21}
\]
Start in sector zero at \(J_0 e_v\). Resolve each use of (G20) in its two spectral projections. A particular path of frequencies and spectral choices in (G21) then has weight a fixed coefficient times
\(z_0^{l_0} z_1^{l_1} z_2^{l_2} z_3^{l_3}\), where \(z_j\) are the corresponding eigenvalues in order of action, \(z_0=H(v)\). The fixed coefficient is the product of three Fourier coefficients and the indicated projection entries. Thus any polynomial in the four \(z_j\)'s divisible by their product can be applied to the paths by a finite signed linear combination of (G21). All three marked positions are actual separate observations and the two end transitions are available. The paths used here are an expansion of a continuum operator identity, without any pathwise assumption on a competitor.

Fix \(i\) and \(h\in\{1,2\}\). We want the following two paths and their indicated first spectral choice:
\[
 \begin{array}{c|c|c|c}
 \text{first mark and transfer}&\text{second sector}&
           \text{third sector}&\text{output frequency}\\ \hline
 a_i\ \text{to}\ b_i,\ \lambda_i^+ &c_{ih}&0&g_i v\\
 -a_i\ \text{to}\ -b_i,\ \lambda_i^+ &-c_{ih}&0&g_i^- v .
 \end{array}
 \tag{G22}
\]
In each case denote the output reduced frequency by \(w\), let \(\lambda=\lambda_i^+\), and \(\mu=\mu_{c_{ih}}\). Its eigenvalue tuple is
\[
                     (H(v),\lambda H(v),\mu H(w),H(w)).
 \tag{G23}
\]

Write \(\mathcal U\) for the finite set of ordinary coefficients \(\mu_u\) including 1, and \(\mathcal L\) for the set of all \(\lambda_j^\pm\). It suffices to include the ordinary coefficients appearing on paths of length three. Let
\[
           \mathcal R=\{u/u':u\in\mathcal U,\
                              u'\in\mathcal U\cup\mathcal L\}.
\]
Use sets without repetitions, adjoining both possible \(c_{ih}\) coefficients to \(\mathcal U\) if necessary. Use the square of the following real polynomial:
\[
\begin{split}
  &z_0 z_1 z_2 z_3
     \prod_{\nu\in(\mathcal U\cup\mathcal L)\setminus\{\lambda\}}
                                          (z_1-\nu z_0)\\
  {}\cdot{}&
     \prod_{\rho\in\mathcal R}(z_2/\mu-\rho z_0)
     \prod_{\nu\in\mathcal L}(z_3-\nu z_0)
     \prod_{\rho\in\mathcal R\setminus\{\mu\}}(z_2-\rho z_3).
\end{split}
 \tag{G24}
\]
Here is a check of every possible unwanted output.

1. The first mark can reach no \(b_j\) sector. Thus \(z_1/z_0\) is a member of \(\mathcal U\cup\mathcal L\), and the first product forces the choice \(\lambda_i^+\) at \(\pm a_i\).
2. After that first transfer the sector is either the same \(\pm a_i\) or the paired \(\pm b_i\). The next mark necessarily takes it to an ordinary sector. Indeed no difference of two special sector labels is in \(\mathcal F\), by independence of the formal powers. If the first transfer was diagonal, the reduced frequency is still \(v\). Then \(z_2/\mu\) equals \(H(v)\) times an ordinary coefficient divided by \(\mu\), and the second product kills the path.
3. Suppose the first transfer reached \(b_i\), or its negative. At the third marked position a \(b_j\) sector with either sign can be reached only by returning to exactly the same signed \(b_i\). No difference between two distinct signed \(b\)'s is a sum of two elements of \(\mathcal F\). To see this, a coefficient of \(b_j\) must come from a signed \(d_{jh}\), carrying a nonzero \(c_{jh}\) component with it. Cancelling that component in two terms either cancels the \(b_j\) too or leaves just one signed \(b_j\). At the same signed \(b_i\) the incoming frequency is \(g_i v\) or \(g_i^-v\), so either spectral choice gives \(z_3=\lambda_i^\pm H(v)\). The third product kills both choices, including their off-diagonal outputs.
4. In every remaining path, the third sector is either ordinary or a signed \(a_j\). In either case \(z_3\) equals \(H(w)\) times an ordinary coefficient or a member of \(\mathcal L\), even if a subsequent spectral projection would change the frequency. Thus \(z_2/z_3\in\mathcal R\). The last product forces ratio \(\mu\). Rational independence of the logarithms forces the ordinary third sector to be 0 and the second to be \(\pm c_{ih}\). From \(b_i\) one can reach \(c_{ih}\) by \(-d_{ih}\), but cannot reach \(-c_{ih}\) by any available mark. The negative sector is symmetric. These are precisely (G22).

**The reversed list must also preserve sector zero.** The preceding argument gives invariance in one direction. To obtain the adjoint identity used below, multiply the square in (G24) by the square of \(P_{\rm back}(z_3,z_2,z_1,z_0)\), where
\[
\begin{split}
 P_{\rm back}(x_0,x_1,x_2,x_3)={}&
 \prod_{\nu\in(\mathcal U\cup\mathcal L)\setminus\{\mu\}}
                         (x_1-\nu x_0)
 \prod_{\nu\in\mathcal U}(x_2-\nu x_0)(x_3-\nu x_0)\\
 &{}\cdot
 \prod_{\rho\in\{\nu/u:\nu\in\mathcal L,\,u\in\mathcal U\}
                    \setminus\{\lambda\}}(x_2-\rho x_3).
\end{split}
\]
In order of action from sector zero in the reversed list the first product forces the ordinary sector \(\pm c_{ih}\). The second mark then either reaches an ordinary sector, killed by the \(x_2\) factors, or reaches the corresponding signed \(b_i\). It cannot reach an \(a_j\), a different signed \(b\), or an opposite sign of \(b_i\), by formal independence. A diagonal transfer at \(b_i\) is killed by the \(x_3\) factors because the next mark necessarily leads to an ordinary sector at the initial reduced frequency. An off-diagonal transfer to \(a_i\) also leads to an ordinary sector at the final mark, now with reduced frequency \(v\) from the pair of (G20). Here the last product forces \(x_2/x_3=\lambda\), so rational independence requires the positive spectral choice and final sector zero. Thus both the tested operator and its formal adjoint preserve sector zero. This extra factor needs no additional marked positions.

On (G23) the combined polynomial equals a strictly positive constant depending on \(i,h\) times a nonnegative function \(D_i(v,w)\) independent of \(h\). Indeed the first and last products of (G24) contribute constant multiples of fixed powers of \(H(v),H(w)\), and \(z_2/\mu=H(w)\). In the reverse factor only the first product depends on \(h\) on those paths, up to a constant times a common power of \(H(w)\). By rational independence and the integrality of squared norms, \(D_i(v,w)>0\) exactly when \(|v|^2\ne |w|^2\). The ratio one in \(\mathcal R\) accounts for the zero at equality.

For the first orientation the three Fourier coefficients in (G22) have product
\(\widehat f(a_i)\widehat f(-d_{ih})\widehat f(-c_{ih})\), equal to \(\eta^3\) for \(h=1\) and \(-\mathrm i\eta^3\) for \(h=2\). The other orientation gives the conjugate. The positive-branch projection from (G20) contributes \(1/2\) in each case. Dividing out the constants and combining the two filters linearly therefore extracts the operator
\[
               J_0 e_v\longmapsto D_i(v,g_i v)J_0 e_{g_i v}.
 \tag{G25}
\]
The two orientations need not be different. In particular the formula still holds for the linear shears. There is no output in any other sector.

### 7.4. Removing the equal-energy zeros

A unit translation \(g_i v=v+e_j^{\rm lat}\) changes squared norm by \(2v_j+1\), never zero on the integer lattice. Thus (G25) and its adjoint realize both signed translations with everywhere positive coefficients. Composing a fixed number of these implements any fixed lattice translation with a strictly positive weight.

For \(B=I+E_{r,s}\) the squared-norm difference at \(v+k e_s^{\rm lat}\) is
\[
      (v_s+k)(2v_r+v_s+k).
\]
At least one of \(k=0,1,2\) avoids its zeros. For each \(k\), apply the weighted translation by \(k e_s^{\rm lat}\), then (G25) for this shear, then the weighted translation by \(-kB e_s^{\rm lat}\). All three choices have output \(Bv\) and nonnegative weights. Their sum has positive weight at every \(v\), and the formal adjoint gives its inverse frequency action with positive weight. The zero-sector restrictions are valid throughout by the reverse test. Every list implementing a fixed generator has a fixed finite expansion, even when some coefficients are extremely small.

Finally apply [TG, sections 2 to 4](review-tails.md) to the integer unitriangular affine subgroup generated by these moves. We explain why its interpolation proof does not need Gaussian weights on the realized permutations. For each group word there is now a padded list \(W_\gamma\) of length \(O(1+|\gamma|)\) taking \(J_0e_v\) to \(J_0e_{\gamma v}\) times a strictly positive coefficient \(c_\gamma(v)\). For two diagonal lists \(L_0,L_1\) with positive multipliers, the ratio of the multipliers of
\((W_\gamma^*L_1 W_\gamma)L_0\) and \((W_\gamma^*L_0 W_\gamma)L_1\) cancels \(|c_\gamma(v)|^2\) exactly. The difference of the negative logarithms is therefore the same finite difference under \(\gamma\) as in TG-A. In constructing products of such pairs every alternative uses the same positive baseline. It can be any nonvanishing function of \(v\). The starting diagonal heat is the actual \(T\) on sector zero. Hence TG-A gives its common positive factor and the full list of polynomial tests at the claimed linear cost. The determinant argument in TG-B concerns only the translated Gaussian probes after the common factor is removed. It gives local interpolation on unions of group balls.

For a reversible realization the evaluation rows on sector zero thus have the support propagation and local independence needed in the critical-dimension proof of TG. In particular every character is reached, using the weighted translations. This gives \(p+1\). For a directed competitor with (G1) the same finite lists at any one scale give the alternating lower bound \(p\) as in (T41). Their expansion consists only of ordinary Markov steps, signed scalar letters and blanks, so the first-cut truncation error is controlled as before. On the other side the frequency graph of (G20) projects to the affine generator graph with bounded multiplicity and bounded-length steps. A measured shift may cause an ordinary carry between residue representatives, which changes the reduced frequency by a bounded translation. Realification only folds signs and doubles quadratures. The sparse-matrix construction of section 1.3 gives a reversible realization in \(p+1\) coordinates with (G1). This proves G7.

### 7.5. A smaller explicit four-dimensional example

For three simple shears and four unit translations one can replace the independent powers by the following integers, for \(1\le i\le7,\ h=1,2\):
\[
\begin{split}
 a_i&=1+7(14+i),\qquad b_i=2+301(i-4),\\
 c_{ih}&=1+7(2i-2+h),\qquad d_{ih}=b_i-c_{ih}.
\end{split}
\]
Use \(m=5601,\ \eta=1/140\). All \(70\) scalar coefficients are supported in \([-916,916]\), giving probabilities between \(1/4\) and \(3/4\). There is no residue wrap in the three-mark tests since \(3\cdot916<2800\).

Here are the arithmetic checks replacing formal independence. The oriented numbers \(a_i,c_{ih},d_{ih}\) are \(1+7u\), where the classes of \(u\) modulo 43 are respectively \(15,\ldots,21\), \(1,\ldots,14\), and \(-1,\ldots,-14\), all distinct. Their negatives are in the opposite class modulo 7. All \(b_i\) equal 2 modulo 301. Thus a difference of two special labels is never in \(\mathcal F\). The only possible residue violation modulo 7 would pair a \(b\) with a same-sign \(a\), but the classes opposite \(15,\ldots,21\) are absent. A signed \(c_{ih}\) reaches a special label only by the corresponding signed \(d_{ih}\), since this is the unique oriented element with the required residue modulo 301. Two shifts cannot connect distinct signed \(b\)'s: opposite orientations are excluded modulo 7, while for equal orientations the shifts would have to sum to zero modulo 301 and hence be exact opposites. These statements also give the required sign when going from \(b_i\) to \(c_{ih}\). Direct integer enumeration checked these conditions, including \(137{,}200\) ordered two-shift tests with both signs and both path choices. This is a check of the finite support design, not a numerical test of the infinite-word equivalence.

The interpolation for a single primitive move has bounded length independent of the frequency tested. In this design \(|\mathcal U|\le16,\ |\mathcal L|=14,\ |\mathcal R|\le480\). The polynomial in (G24) before squaring has degree at most \(4+29+480+14+479=1006\). Its reverse companion has degree at most \(29+32+223=284\). The combined polynomial is homogeneous of degree at most \(2580\). Thus (G25) uses only three marked positions per summand and at most 2580 ticks between its outer ends. The later compositions for the placement bound still use unbounded word lengths. The coefficient costs of these filters give no finite-precision recovery guarantee.

## 8. General scalar classification and exponential growth without Gaussian generator amplitudes

**Theorem G8.** The conclusions of G6, including the exact reversible minimum when finite, can all be realized by a **strictly positive binary observation of a single scalar depending only on the first angle**, as in G7. This holds for every finite linear generating set in \(GL_d(\mathbb Z)\). For a group of exponential growth there is a bounded-degree countable reversible model with (G1), and no polynomial-growth model in either class.

Here are the changes needed in the preceding proof. For a nonorthogonal \(B\) choose an integer vector \(u\) with \(|Bu|^2\ne|u|^2\). The difference \(|B(v+ku)|^2-|v+ku|^2\) is a genuine quadratic in \(k\), so three translations suffice in section 7.4. For an orthogonal \(B\), encode \(v\mapsto Bv+e_1^{\rm lat}\) instead and undo the added unit translation. Its norm difference is an odd integer. Thus one has the desired positive weighted permutations and their formal adjoints on sector zero. The graph upper proof uses the same group of possible affine moves. In the polynomial-growth case TG-A through TG-B and the argument of section 7.4 apply to the finite-index unipotent subgroup of [TG](review-tails.md). When the linear group is finite, use the extra multiscale argument of section 6.2.

For the exponential case the five-list Gaussian cancellation in (T33) need not apply to the newly synthesized amplitudes. We prove the required exponential estimate using only one actual isotropic heat \(H_a\) on sector zero and arbitrary positive weights on the generator permutations.

### 8.1. Exponentials of expanding linear forms

Choose a product of available linear moves with frequency action \(B\) of spectral radius \(\rho>1\), possible by [TG section 1.1](review-tails.md). Its length is fixed. For any signed unit vector \(f_0\) let \(D\) be a weighted translation by \(f_0\) with positive weights. The two diagonal loops
\[
                      D^*H_a D,\qquad (D^*D)H_a
\]
have ratio
\[
                  \exp\{-a(2 f_0\cdot v+1)\}
\]
on frequency \(v\), with the translation weights cancelling exactly. Both loops are actual linear combinations of padded tests. At an intermediate frequency use two copies of these loops, choosing either one of each, or two of either one. Relative to the first choice, and after scalar normalization, the three possibilities have multipliers \(1,e^{2a f_0\cdot v},e^{-2a f_0\cdot v}\).

For an increasing integer list \(J\subset[1,L]\), ascend along \(B\) up to level \(L\), inserting this choice at each level \(j\in J\), and return by the adjoint word. All frequency actions are unchanged by the inserted loops. At cost \(O(L)\) this produces the multipliers
\[
          R(v)\exp\left(2a\sum_{j\in J} y_j f_0\cdot B^j v\right),
                 \qquad y_j\in\{-1,0,1\},
 \tag{G26}
\]
where \(R(v)>0\) is independent of the digits. Likewise, descending first and returning with binary translation choices, a weighted shift by \(\sum_{j\in J} x_j B^j e\) is available at cost \(O(L)\) for a fixed signed unit vector \(e\). Its attenuation may depend arbitrarily on \(x\) and \(v\), but is never zero.

### 8.2. A choice of powers with no angular cancellation

There exist signed unit coordinate vectors \(e,f_0\), constants \(C>c>0\), an integer \(l\ge0\), and a set of positive integers \(I\) with bounded gaps such that for all sufficiently large \(r\in I+I\),
\[
                  c\, r^l\rho^r \le f_0\cdot B^r e
                                       \le C\,r^l\rho^r.
 \tag{G27}
\]
Indeed, let \(l+1\) be the largest size of a Jordan block on the outer spectral circle. The Jordan formula gives
\[
                \rho^{-r} r^{-l} B^r = F(z^r)+o(1)
\]
where \(z\) is the tuple of unit phases of the leading eigenvalues and \(F\) is linear in those phases. Its value at the identity is a nonzero real matrix. The leading coefficient on any one maximal block there is nonzero, and complex conjugate blocks pair to give a real operator. Choose \(e,f_0\) for a strictly positive entry, and a neighborhood \(U\) of the identity such that the real part of that entry stays positive on \(U^2\). The return set \(I=\{j:z^j\in U\}\) has bounded gaps. The nonnegative powers are dense in the compact group generated by \(z\), since a sequence of positive powers approaches the identity by compactness and differences of exponents. Finitely many backward translates of \(U\) therefore cover that group. This proves (G27).

### 8.3. Interpolation by a dominant permutation

Choose a large fixed integer spacing \(h\) and then a large constant \(A_0\). For each sufficiently large \(m\) take \(m\) members \(J_m\) of \(I\) starting above \(A_0m\), with consecutive spacings at least \(h\) and last index \(O(m)\). This is possible by the bounded gaps in \(I\). For ternary digit strings \(x,y\) on \(J_m\), set
\[
         v_x=\sum_{j\in J_m} x_j B^j e,\qquad
         b(x,y)=\sum_{j,k\in J_m}x_j y_k f_0\cdot B^{j+k}e.
\]
Order strings by the largest digit index at which they differ, using \(-1<0<1\). For \(x>x'\) and \(y>y'\), let \(j_*,k_*\) be those respective indices. In \(b(x-x',y-y')\) the term at \((j_*,k_*)\) is at least \(c (j_*+k_*)^l\rho^{j_*+k_*}\), by (G27). The absolute sum of the other terms divided by \((j_*+k_*)^l\rho^{j_*+k_*}\) is at most
\[
                    4C\big((1-\rho^{-h})^{-2}-1\big).
\]
Choose \(h\) so this is below \(c/2\). The resulting strict inequality also proves that the \(v_x\)'s are distinct.

In the determinant of \([\exp(2a b(x,y))]_{x,y}\), the identity permutation has largest exponent. Swapping any inverted pair improves the exponent by at least \(ac \rho^{2A_0m}\), by the preceding estimate, so every other exponent is smaller by at least that amount. Taking \(\rho^{2A_0}>3\) makes this gap larger than \(\log((3^m)!)\) for large \(m\). Thus the identity term dominates all others together. The extra common factors \(R(v_x)\) in (G26) preserve invertibility.

It follows that an \(O(m)\)-length linear combination of the loops in (G26) selects zero on these ternary differences. For the \(2^m\) binary strings, take their weighted shift operators and the adjoints of those same shifts followed by that selector, normalizing each nonzero diagonal. This gives a pointwise identity matrix on the constant, with both halves of length \(O(m)\). The two arguments after (T26) now give exponential jump growth, with actual adjoints or with (G1). This proves G8.

The interpolation just proved is also a statement about other instruments. The weights on the available affine permutations need not be Gaussians, positive kernels, nor uniformly bounded below. It suffices that the corresponding measured lists act by nonzero weights on the invariant character space and that the formal adjoints have the indicated reverse action there. For complex nonzero weights the diagonal normalization at equal shifts uses their absolute squares. The one radial Gaussian used for (G26) is still required.

## 9. Arbitrary directed minima with the same expanding map, probe and measure dimension

The previous results on smooth volume use either reversibility or (G1) for their lower bounds. The next theorem removes both assumptions. It changes the continuum experiment to a single deterministic expanding map with a singular mixing invariant measure. The invariant measures can be chosen to have exactly the same positive Hausdorff dimension.

**Theorem G9.** Fix on the circle the map \(S(x)=3x-1/2\bmod 1\). Use one smooth probability \(f\) equal to \(\epsilon\) on \([1/4,5/12]\) and \(1-\epsilon\) on \([7/12,3/4]\), with values in between elsewhere, for one fixed \(0<\epsilon<1/32\). Use the binary alphabet \(f,1-f\). There are mixing invariant probabilities \(\mu_n\), for all integers \(n\ge2\), satisfying the following.

1. Every \(\mu_n\) is nonatomic with support the same affine middle-thirds Cantor set, and all are exact dimensional of one common strictly positive dimension.
2. The entropy rate of the deterministic binary code before the independent observation noise is the same for every \(n\).
3. The **minimum directed placement dimension** of the full noisy stationary word law is exactly \(n\) among *all* countable stationary site models at positive separation with some finite jump cap. The lower bound uses neither a stationary tail condition nor a likelihood floor on the competitor. It is attained with the same strict binary floor \(\epsilon\).

In particular the original continuum map, the scalar observation, the invariant support, the metric entropy and the invariant measure dimension by themselves do not determine the directed minimum. The mechanism is the number of independent messages that must reach a hidden cut within a known time window. We make the construction and the noise estimate explicit.

### 9.1. Stretched binary trees of dimension \(n\)

Choose a large even integer \(C_0\) depending only on \(\epsilon\). Put
\[
             r_j=C_0 j,\quad M_j=C_0 j^2,\quad
             B_j=200 M_j,\quad D_j=8 B_j,\quad
             S_j=2^{j+1}D_j,\qquad j\ge1 .
\]
Here \(S_j\) denotes a side length. Use the integer lattice in \(n\ge2\) dimensions and a ray along the first axis from the origin. For each \(j\) place an axis-aligned cube of side \(S_j\) centered at
\[
                  (4S_j,1+S_j/2,0,\ldots,0).
\]
The cubes have disjoint first-coordinate ranges and avoid the ray. From the ray at \(4S_j\) a straight segment in the second direction leads to the center.

Inside each cube split the current rectangle into two equal rectangles, in successive coordinate directions \(1,2,\ldots,n\), repeating \(j\) full rounds. Join the center of the rectangle to each child center by a straight axial segment. These segments have integral endpoints and lengths at least \(D_j\). There are \(2^{nj}\) leaves, each recording \(nj\) branch decisions. The longest root-to-leaf length is at most \(n S_j\). Intersections have bounded multiplicity independently of \(j\). Indeed the segment leading to a child lies on the hyperplane of the child's next split, since the next direction differs. After the two outgoing segments leave that hyperplane all subsequent descendants are strictly on one side or the other. The same observation applies to the entrance segment and the first split. Distinct child subtrees otherwise stay inside their respective open rectangles. Subdivide all segments and the ray into unit edges.

A positive recurrent chain makes excursions from the origin. With probability \(1-q\) it holds for one zero tick. With probability \(q\in(0,1)\) it goes out along the ray, selecting cube \(j\) with probability
\[
                         p_j=c\,2^{-j}j^{-4},
\]
where \(c\) normalizes the list. This choice needs no long jump. At the \(j\)-th branch of the ray turn into the cube with probability \(p_j/\sum_{k\ge j}p_k\), otherwise continue. On entering the tree choose each branch independently and uniformly until reaching a leaf. Return along the unique parent route and the return ray to the origin. Use oriented unit edges as states, so the return trajectory needs no recorded stack. More precisely use one state at the origin for the root decision and one state per directed unit edge on each traversed route. A nonholding cycle includes the root tick followed by the outgoing and returning edge ticks. Its length \(\ell_{n,j}\) is deterministic given \(n,j\), since all branch choices at the same depth have the same length. There is a common constant \(C_1\) such that
\[
                \ell_{n,j}\le C_1(n+1) S_j .
\]
Thus the mean root return \(\bar\ell=1-q+q\sum_jp_j\ell_{n,j}\) is finite. Normalized occupation gives a stationary probability. The support is irreducible and the root hold makes it aperiodic, so the chain is mixing, for example by the coupling in [T3](tails.md). Each oriented edge can be placed at a distinct slot near its initial point because the incidence is bounded for fixed \(n\). Enlarging the cells and scaling to any positive spacing gives bounded jumps in \(n\) coordinates.

### 9.2. Signals at the leaves

Give the edge states deterministic binary colors, initially zero. On each child segment traversed outwards, write the branch bit in a constant slot of \(B_j\) ticks just before arriving at the child. On the reverse traversal write the same slot in reverse order. For the *last* segment into a leaf reserve first the following space nearest to its end, moving that segment's bit slot earlier by the reserved length:

* the final \(M_j\) ticks into the leaf and the first \(M_j\) reverse ticks together form one alternating binary string of length \(2M_j\), starting with 1,
* immediately on either side of that alternating string put \(B_j\) zero ticks.

All these slots fit because \(D_j=8B_j\). The other ticks are zero, including the root decision. On either side of the central alternating string a reader thus has the whole \(nj\)-bit word in known slots once the level and center time are known, with order reversed on the right. The edge states determine their own colors because each belongs to a known branch and orientation. Write \(B_i^{\rm col}\) for the resulting stationary binary sequence.

First consider noisy observations of these colors through independent binary flips of any rate \(\epsilon'\) in a fixed interval \([\epsilon,\epsilon_*]\) with \(\epsilon_*<1/32\). We will use a second small flip at the coding stage in section 9.5 to get identical invariant supports and dimensions. All estimates are uniform in this interval.

### 9.3. Two independent tests of one cut

For each fixed \(j\ge2\) and integer cut \(t\), use two tests depending separately on the observations strictly before \(t\) and from \(t\) onwards. A test either fails or gives a string of \(nj\) bits. On the left test the last \(M_j\) ticks in \(j\) consecutive blocks of length \(r_j\). Each must be within Hamming fraction \(1/8\) of one of the two alternating strings. The previous block of length \(r_j\) must be within Hamming fraction \(1/8\) of a constant. Apply the reflected tests on the right. For each side also decode the known bit slots at the proposed level and center by majority on a length-\(r_j\) subinterval centered in each slot. Use the outward bit order for both answers.

At any cut the probability that one of the inspected subintervals has more than a fraction \(1/16\) of flips is at most
\[
                    C_2(n+1)j\exp(-c_2 r_j)
 \tag{G26a}
\]
by the elementary binomial large-deviation estimate and a union bound. Inspection positions at a proposed \(t,j\) are deterministic. On the complementary event every genuine center at this level passes and gives the true common message. Moreover if both tests pass they necessarily give the same answer.

Here are details of the last assertion. Each passing alternating block in the latent colors is within Hamming fraction \(3/16\) of alternating. Outside the central strings the runs are constant for at least \(B_1\) ticks, except for truncation at either endpoint of an inspected interval or at the edge of an alternating string. In fact every one-run there is a bit slot, and the zero gaps between them are at least \(B_1\). Each alternating string of length \(2M_l\) has zero guards of length \(100\) times its length. An interval meeting two or more central strings contains disjoint full guards of at least that ratio for each of them, choosing for the first its right guard and for every later one its left guard. Thus all these strings together occupy at most \(1/100\) of the interval. The ordinary parts of a length-\(r_j\) interval meeting \(b\) strings split into at most \(r_j/B_1+2(b+1)\) constant pieces, with \(b\le1+r_j/B_1\) by the guards. On a constant piece of length \(r\), disagreement with either alternating string is at least \((r-1)/2\). For \(C_0\) large these bounds force a passing block to meet a single actual alternating string and lie more than halfway inside it. Two consecutive passing blocks must meet that same string, since otherwise their union meets at least two strings occupying more than half its length.

The two adjacent checks of constant behavior cannot be completely inside an alternating string. Both actual endpoints therefore differ from the proposed endpoints by at most \(r_j\). Since \(M_j=C_0j^2\), the lengths \(2M_l\) for \(l\ne j\) differ from \(2M_j\) by more than \(2r_j\) when \(j\ge2\). The true level is \(j\) and the center displacement is at most \(r_j\). Every proposed central subinterval in a data slot remains within the corresponding true slot since \(B_j=200 M_j\). This proves the agreement assertion. In particular (G26a) bounds the probability of two distinct nonfailure answers as well as failure to read a true center correctly.

### 9.4. The cost of visiting fresh messages

Consider *any* stationary countable microscopic Markov realization of the same observed law. Write \(X_t\) for its sites. The two test answers are conditionally independent given \(X_t=x\). Let \(u_x(b),v_x(b)\) be their conditional probabilities of each nonfailure answer \(b\), and choose \(b_x\) maximizing \(u_x(b)\), breaking ties arbitrarily. Then
\[
       \sum_{b\ne b_x}u_x(b)v_x(b)
             \ \le\ \sum_b\sum_{a\ne b} u_x(a)v_x(b),
 \tag{G27a}
\]
where the sums are over nonfailure messages. For \(b\ne b_x\), the right side contains \(u_x(b_x)v_x(b)\), which dominates the corresponding summand. The left side bounds the probability that a matched message differs from the single assigned value of the current site. Taking expectations therefore bounds that probability by (G26a), even though individual states may be arbitrarily rare and a given test may usually fail.

Fix a positive-mass site \(x\) and put \(T_j=\lceil 2^j j^5\rceil\). Use the reachable sites in at most \(T_j\) forward jumps from \(x\), with their assigned level-\(j\) messages, to form the deterministic set \(F_j\). Under a proposed separated bounded-jump placement this set is finite. More generally, if the reachable set is infinite the lower bound below is automatic at this scale. With \(C_0\) sufficiently large the sum of (G26a) over \(0\le t<T_j\) is \(o(1)\) as \(j\to\infty\), for each fixed \(n\). By (G27a), the observed event of seeing **no matched answer outside \(F_j\)** at any of these times has probability at least \(\pi_x-o(1)\). Indeed on \(X_0=x\) all assigned answers belong to \(F_j\).

On the actual signal process this same observed probability tends to zero along any subsequence with \(|F_j|\le(1-\alpha)2^{nj}\), for fixed \(\alpha>0\). With probability tending to one, at least \(\lfloor T_j/(2\bar\ell)\rfloor\) full cycles after the first root visit fit in the window by the strong law for iid cycle lengths and almost sure finiteness of the initial delay. Each fresh cycle independently has probability at least \(q p_j\alpha\) of choosing this level and a message outside \(F_j\). The probability that none of this deterministic number of fresh cycles does so is at most
\[
           (1-q p_j\alpha)^{\lfloor T_j/(2\bar\ell)\rfloor}=o(1)
\]
since \(T_jp_j\) tends to infinity. This union bound does not condition the cycles on fitting. Any such center is correctly read except on an event of probability \(o(1)\) in the whole window, by (G26a).

The contradiction proves for every fixed positive-mass site
\[
           |\{y:\ y\text{ reachable from }x
                              \text{ in at most }T_j\text{ jumps}\}|
                           \ \ge\ (1-o(1))\,2^{nj}.
 \tag{G28}
\]
In a placement of dimension \(k<n\) the left side is \(O_x(T_j^k)\), which is smaller. This proves the sharp lower bound irrespective of the stationary mass outside any finite set. Replacing polynomial packing by a general growth bound, (G28) forces lower logarithmic growth exponent at least \(n\), since \(T_{j+1}/T_j\) remains bounded.

### 9.5. Fixing the support and information dimension

Take \(q=1/2\). Choose \(\epsilon_*\in(\epsilon,1/32)\) and then \(0<\delta<1/2\) small enough that
\[
                   \epsilon+(1-2\epsilon)\delta\le\epsilon_* .
\]
Independently flip the latent colors at an auxiliary probability \(\beta\in[0,\delta]\), obtaining a stationary binary process \(Z^{(\beta)}\). Write \(h_n(\beta)\) for its entropy rate before the final observations. The unperturbed entropy rate is bounded above by the average hidden transition entropy, which by stationarity and the one-cycle calculation is
\[
 h_n(0)\ \le\
       \frac{H_{\rm bin}(q)+q H(p)+q n\log 2\sum_j j p_j}
            {\bar\ell}
        \ \le\ C_3/C_0 .
 \tag{G29}
\]
For the first inequality the colors are deterministic functions of the states, so use the same finite truncation of the initial site as in T1. The numerator is the mean negative log probability of a cycle, since the choice of a nonholding route has probability \(q p_j 2^{-nj}\). The denominator dominates \(q\sum_j p_j\,2njD_j\) by the lengths of the child segments alone. The last constant is uniform for \(n\ge2\). On the other hand \(h_n(\delta)\ge H_{\rm bin}(\delta)\) by conditioning on all colors. Coupling the flips by common uniform variables gives
\[
                  |h_n(\beta)-h_n(\beta')|
                            \le H_{\rm bin}(|\beta-\beta'|)
\]
by the entropy of their bitwise difference. Increase \(C_0\) once for all \(n\) so that (G29) is below \(h_*=\tfrac12 H_{\rm bin}(\delta)\). Choose \(\beta_n\in(0,\delta)\) giving \(h_n(\beta_n)=h_*\).

Push the one-sided law of \(Z=Z^{(\beta_n)}\) under the injective coding
\[
                         x=\frac14+\sum_{j\ge0} Z_j 3^{-j-1}.
\]
The left shift is exactly \(S\) in these coordinates. The invariant measure is mixing as a factor of the mixing chain with independent flips, and has full support on the stated Cantor set since \(\beta_n>0\). Every length-\(m\) cylinder has probability at most \((1-\beta_n)^m\), proving nonatomicity. The metric entropy is \(h_*\), since the first digit partition generates.

For clarity the almost sure cylinder exponent follows here from bounded conditional information. On the two-sided stationary code let \(I_m\) be the negative logarithm of the conditional probability of the sampled current bit given the last \(m\) bits. The probability lies in \([\beta_n,1-\beta_n]\), so martingale convergence gives a bounded almost sure and \(L^1\) limit \(I_\infty\), with mean \(h_*\) by the entropy chain rule. The negative log probability of a sampled length-\(N\) cylinder is a sum of the \(I_j\)'s evaluated at their shifted positions, \(0\le j<N\). Replace them by \(I_\infty\). After discarding any fixed initial segment of length \(m\), the limiting average absolute error is bounded by
\(\mathbb E\sup_{j\ge m}|I_j-I_\infty|\) by the ergodic theorem. This tends to zero. Applying that theorem to \(I_\infty\) proves the exponent \(h_*\). The code intervals have length \(3^{-N}/2\) and neighboring intervals of that depth have gaps at least that large. The mass of a ball at scale \(3^{-N}\) is therefore squeezed between masses of the point's own cylinders at depths \(N+O(1)\) and \(N-O(1)\). The exact dimension is \(h_*/\log3\), common to all \(n\).

Finally the actual readout is the fixed smooth plateau \(f\). Its observed sequence agrees with a binary flip of the original colors at rate \(\epsilon'=\epsilon+(1-2\epsilon)\beta_n\). This is precisely the interval of rates treated in sections 9.2 to 9.4. The upper model is the same oriented-edge chain, using this effective noise. If desired, attach the independently flipped bit as one more finite state label and use the original floor \(\epsilon\) there. Bounded multiplicity leaves the dimension unchanged. This proves G9.

## 10. All minima on one fixed measured dynamical system

There is a complementary version where even the invariant probability is fixed. It gives more than a range of different lower bounds. The least dimension can be any prescribed positive integer or infinity.

**Theorem G10.** On the one fixed expanding circle map \(S(x)=3x-1/2\bmod1\) there exists a single mixing nonatomic invariant probability \(\mu\), supported on a compact perfect totally disconnected set and with positive metric entropy, having the following property. For every
\[
                         n\in\{1,2,\ldots\}\cup\{\infty\}
\]
there is a \(C^\infty\) strictly positive binary observation with exact directed placement minimum \(n\), with no tail assumptions. In the infinite case a countable realization of bounded undirected degree still exists. For every one of these choices the observation can be taken arbitrarily close to a fair constant in the \(C^\infty\) topology. Thus every smooth neighborhood of the constant contains representatives of all these minima, on the same system and measure.

**A fixed source.** Use a single stationary concatenation of independent cycles with one zero tick at the start of each cycle. With probability \(1/2\) the cycle ends there. Otherwise choose a type \(k\) from the indicated countable list with fixed probabilities \(w_k>0\), summing to one and satisfying \(\sum_{k<\infty} k^2 w_k<\infty\). For example use mass \(1/2\) at infinity and \(2^{-k-1}\) at finite \(k\).

For type \(2\le k<\infty\) take the nonholding excursion of sections 9.1 and 9.2, omitting the root tick already included. Make the following common changes:
\[
      r_j=C_0 j^2,\quad M_j=j r_j,\quad B_j=200M_j,\quad
      D_j=8B_j,\quad S_j=2^{j+1}D_j,\quad
      p_j=c\,2^{-j}j^{-5}.
 \tag{G30}
\]
Here \(C_0\) is a fixed sufficiently large even integer. For type 1 use the two-bit string \(10\). For type \(\infty\) choose level \(j\) with the same \(p_j\), and use \(j^2\) independent fair bits in place of \(kj\). For this last type it is enough to use the following explicit symmetric arrangement. Choose the level by the outward hazard ray of section 9.1 and a fair depth-\(j^2\) binary tree at that level. Give each edge in the tree \(D_j\) ticks per direction, with the same bit slots, guards and final alternating marker as before. Use the reverse route and return ray. This gives length \(O(j+j^2D_j)\) outside the root, finite mean and bounded undirected degree, without requiring any Euclidean embedding of these trees.

Encode **each** bit \(b\) of a type-\(k\) nonholding excursion by the consecutive binary word
\[
                 11\,0^{\,h(k)}\,1\,0\,b\,0,\qquad
                 h(\infty)=1,\quad h(k)=k+1\ (k<\infty).
 \tag{G31}
\]
Its length is \(L_k=h(k)+6\). The initial zero tick of each cycle stays a single zero. The mean cycle length remains finite by (G30) and the moment assumption on \(w\). Use normalized occupation for stationarity, for example on the countable Markov chain with a branch for each possible excursion string. It is irreducible with the root hold, hence mixing. The only occurrences of \(11\) are at the start of a codeword (G31). Consequently, given the timing and types of the cycles, the binary record contains the sampled independent fair bits at known positions. Even just the occurrences of one fixed finite type and one fixed level have positive stationary frequency and at least one fresh bit each. More formally, conditioning on all timings, types and levels, the entropy in a length-\(N\) window is at least \(\log 2\) times the number of complete cycles of that type and level therein, since their lengths are independent of the bits. In expectation that count grows linearly by the stationary intensity. This proves positive entropy rate.

Push this one stationary binary law to the circle by the code of section 9.5. This fixes \(\mu\) once and for all. The entropy is positive and mixing holds. It is nonatomic because infinitely many independent fair choices occur almost surely. Its support is compact and totally disconnected as a subset of the affine middle-thirds Cantor set, and has no isolated points by nonatomicity and full support relative to that subset.

**The probes.** For a fixed \(n\) let \(G_n\) be a smooth function with values in \([0,1]\) equal on the whole affine Cantor set to the indicator that the current prefix is (G31) for type \(n\) with bit 1. Such a function exists since the finitely many coding intervals of depth \(L_n\) are separated by positive gaps. Smoothly interpolate with plateaus. Use
\[
           f_{n,\alpha}=1/2+\alpha(2G_n-1),
                        \qquad 0<\alpha<1/2.
 \tag{G32}
\]
The output is an independent binary flip of rate \(p=1/2-\alpha\) applied to the following latent sequence. Only type \(n\) contributes any ones. Each of its raw signals appears on the first tick of its length-\(L_n\) codeword, with zero on the other ticks. For each fixed \(n\) the functions in (G32) converge to \(1/2\) in \(C^\infty\) as \(\alpha\downarrow0\).

**Upper realizations.** For fixed finite \(n\ge2\) use the previous \(n\)-dimensional tree placement for active excursions. Give each oriented edge a fixed string of \(L_n\) consecutive states in its cell, emitting the raw signal on the first and zero on the others, before flipping the observation. Type 1 needs only a finite deterministic active branch. For type \(\infty\) the same subdivision preserves bounded degree on the countable graph just described.

All nonactive excursions emit only zeros before flipping. Replace them by their aggregate duration distribution conditional on being nonactive. Each duration outside the root is even since the original raw edge traversals come in outward and return pairs and the type-1 word has length two. To realize a duration \(2l\) with any specified distribution, use an outward and a returning ray. At level \(l\) turn with the conditional probability of that duration given survival there, and include level \(l\) on each of the two traversals. This gives exactly the requested duration with bounded degree. The rays fit on a line, using a fixed extra slot at shared locations in the finite-dimensional examples. The root probabilities are \(1/2\) for a hold, \(w_n/2\) for the active entrance and \((1-w_n)/2\) for the nonactive entrance. The resulting iid cycle lengths and output strings have exactly their original joint law, hence give the same stationary law by normalized occupation. For type 1 the latent indicators cannot be one at two consecutive ticks but have positive marginal. Their lag-one covariance is negative, and remains negative after multiplying by the positive noise factor \((1-2p)^2\). Thus the observed law is not iid and its minimum is one even if dimension zero is allowed.

**Lower bounds for every positive amplitude.** At each proposed integer cut \(t\), inspect the two sides on the subgrid \(t+L_n\mathbb Z\), with \(t\) itself on the right. Conditioned on the entire raw sequence, the latent signal on that subgrid consists only of zeros and complete type-\(n\) excursions sampled at their correct raw spacing. Indeed each active excursion has a single phase modulo \(L_n\) for every potential nonzero bit. If this phase is missed the excursion contributes only zeros. Different excursions may use different phases. Thus the run and guard estimates of section 9.3 hold on every such subgrid; the initial and final silent stretches also separate any two sampled excursions. At the first code tick of the center's right half, the true phase is selected.

For any fixed \(p<1/2\), a block of length \(r_j\) having latent Hamming fraction \(D\) from a fixed pattern has mean observed Hamming fraction \(p+(1-2p)D\). Test at threshold \(p+(1-2p)/8\) instead of \(1/8\). By the independent bounded-increment inequality, the probability of deviation exceeding \((1-2p)/16\) from the mean is at most \(2\exp(-c_p r_j)\) with \(c_p>0\). Apply this to the two alternating patterns and both constants on each inspected interval, including the constant patterns for the bit slots. The same \(3/16\) latent bound and majority conclusions as before hold outside the exceptional event. This costs \(O_n((j+j^2)e^{-c_p r_j})\) per cut, allowing also the infinite type with \(j^2\) bits. Since \(r_j=C_0 j^2\), the bound summed over \(T_j=\lceil 2^j j^6\rceil\) cuts tends to zero for **every** fixed \(p<1/2\). Estimation accuracy is not asserted uniformly as \(p\to1/2\).

The two tests still use only the differing sides of the physical cut. Apply (G27a) at every cut. The fresh-cycle argument of section 9.4 now uses probability \(w_n p_j/2\) for the selected type and level. It gives the reachable-site lower bound (G28) with \(2^{nj}\) for finite \(n\ge2\), and \(2^{j^2}\) for \(n=\infty\), because \(T_jp_j\to\infty\). The latter dominates every fixed power of \(T_j\). This proves G10.

The two experiments G9 and G10 separate different choices. G9 fixes the entire map and readout, the invariant support, entropy and exact dimension while varying the invariant measure. G10 fixes the measure as well as the map, and varies the readout. Both lower bounds concern unrestricted directed realizations. In both cases the process of rare repeated messages is part of the chosen source. The dimension is forced by the observed words without requiring a competing hidden state to carry a declared message label.

### 10.1. The upper models can have finite stationary entropy

For either theorem one may instead take
\[
                p_j\propto 2^{-j}e^{-\sqrt j},\qquad
                T_j=\left\lceil 2^j e^{2\sqrt j}\right\rceil .
\]
The conditions used above still hold. The expected cycle duration is finite, \(T_j p_j\to\infty\), \(\log T_j=j\log2+o(j)\), and the uniform test errors times \(T_j\) tend to zero. The same entropy tuning in G9 applies with the new list. In G10 choose the explicit exponential type weights. For the finite-dimensional realizations every fixed power of \(\log(2+|X_0|)\) now has finite expectation. Indeed in a level-\(j\) active excursion of a fixed finite type the radius is \(O_n(2^j j^3)\), and the length bias in stationarity costs at most \(C_n 2^j j^3\). The same estimate for a nonactive type \(k<\infty\) on the extra ray has the additional factor \(O((k+1)^2)\) in radius and duration, absorbed by the type weights. The infinite-type ray durations grow only polynomially in \(j\). The remaining sum in \(j\) is a polynomial times \(e^{-\sqrt j}\). Thus the stationary site entropy is finite by comparison to a normalized summable power of \(1+|x|\) on the separated sites. The infinite-type bounded-degree graph realization also has finite entropy. A stationary site can be described by the type, level, chosen message and time within its length-biased excursion. The additional cost of \(j^2\) bits at the infinite type is integrable by the same estimate. Hence no use of infinite initial entropy is essential in the sharp dimension examples.

## 11. Further schedule consequences

### 11.1. General virtually abelian groups and the exact zero set

The split convention of G3 is unnecessary. Let the control elements lie in a group \(\mathcal H\) with an abelian normal subgroup \(M\) and finite quotient \(G\). Restrict to the subgroup generated by the controls and use the corresponding quotient if needed. Use the same bridge words as in (G10) and put
\[
            F(s)=\prod_{h\in G} a_{g_s h}^{-1}s a_h\ \in M .
 \tag{G33}
\]
This is multiplicative in the group element, independent of the chosen lifts. For a product insert \(a_{g_t h}a_{g_t h}^{-1}\) between \(s,t\), commute the resulting \(M\)-factors and reindex. Changing a lift by a member of \(M\) cancels the product of the corrections against the reindexed product of their inverses. If \(s\) is pure, \(F(s)\) is the product of its conjugates by these lifts. In the split convention (G33) is (G9). In the underlying group \(A_s=\tau F(s)\), by factoring \(b_{g_s h} a_{g_s h}\) from each term. Also \(W_j=\tau F(c)^j\). Thus all positive-word identities used in (G13) hold and G3 extends without any inverse on the hidden side.

**Theorem G11.** On any common communicating class of the locally finite stationary representation there is a bounded nonnegative integer grading on the generators, respecting equal products of (G33), with
\[
       h(w)=0\quad\Longleftrightarrow\quad
       \text{every class of }T_w\text{ in the common class is finite}.
 \tag{G34}
\]
Here \(h(w)\) adds the generator weights in the word. It can be taken Borel for Borel data. The common class is infinite exactly when this grading is nonzero. It is essential to say **every** on the right in the noncommutative case.

**Proof.** Within the chosen common class, communication using pure words alone gives at most \(|G|\) components. Fix a starting site. If paths to two sites use words of the same quotient value \(g\), a return from the first site can be made with value \(g^{-1}\). Indeed if its original return has value \(k\), append enough copies of the outgoing-return loop to make the quotient product of the full loop the identity. This gives a pure path between the two sites. Positive stationarity makes all relevant reachability relations symmetric. All pure matrices preserve each component and the corresponding normalized restriction of the stationary probability.

Choose one site from each pure component, use the localized row construction of section 4.1 separately, and keep the resulting finite tuple of reduced-ring elements \(f_s\). For a word \(w=s_1\cdots s_k\), write \(f_w=\prod f_{s_i}\). If \(T_w\) has an infinite class, take a pure component containing a site of that class. For a common group exponent \(m\), the class at that site of \(P=T_w^m\) is infinite, since otherwise the first \(m\) neighborhoods of the finite class would contain the whole \(T_w\)-class. Every \(P\)-class in that pure component is then infinite: a finite one propagates along all pure matrices by commutation, as in SG. Use \(c=w^m\) in section 4.3. If \(f_w=1\) in this component the same argument would give a constant sequence \(r U_j P^j\) there, contradicting (G12). Here \(U_j\) is pure.

Conversely suppose all \(T_w\)-classes are finite. With \(c=w^m\), the rows \(\delta_x W_j\) in each of the finitely many constructions are supported in a single finite set independent of \(j\). This follows successively at each of the finitely many bridges since all powers of \(T_c\) from any fixed finite set have finite support union. Choose a nontrivial linear dependence on finitely many of the rows. Multiply by a common large power of \(\tau\), using
\[
                W_j\tau^{kmj-1}=(\prod_i A_{s_i})^{mj}
                        \quad(j\ge1),\qquad W_0=\tau .
\]
The row dependence becomes a polynomial equation on \(f_w^m\) after localization. In each minimal-prime domain a complex algebraic element is constant, and augmentation makes its value one. Since \(f_w\) itself is then algebraic with augmentation one, \(f_w=1\) in the reduced rings.

If \(f_w=1\), every \(T_{s_i}\) in the word has only finite classes. To see this run section 4.3 with \(c=\prod s_i^m\) instead and select a pure component where any putative infinite factor has an infinite \(m\)-th-power class. This contradicts (G12) there. Thus in the finite tuple of rings there is no positive product relation among the **nonidentity** generator tuples. Apply section 4.4 to those tuples, assigning zero to identity. The unit separation argument gives a grading zero precisely on the identity products. This proves (G34).

If all generators have grade zero, then every pure product has finite classes. On each pure component their union of supports need not itself be locally finite, so one further observation is useful. Every \(W_j\) formed from a pure word \(c\) now has finite-class factors. For a direct bound on the common class, choose the finitely many generating rows of (G10) at \(x\). The supports of rows of all their products lie in a fixed finite set, by commutation, the finite classes and the argument of SG section 1.2. For an arbitrary pure word \(w\) of length \(k\), the actual product \(\prod A_{s_i}\) equals \(\tau^{k-1}\prod_h b_h w a_h\). The latter contains \(w\) as a commuting factor at \(h=1\). In a common class all of whose single matrices have finite classes this alone need not bound the support of an intermediate factor. Instead use the following return argument. The full family of \(A_s,\tau\) has finite joint classes, by applying the preceding finite-row argument at every site. In a finite one of these classes \(E\), start with its stationary probability. The product \(\prod A_{s_i}\) returns this probability to itself. Since it factors as commuting pure matrices including \(T_w\), every such \(T_w\) maps the probability to a stationary probability for the joint \(A_s,\tau\) family. To bound the possible supports, use normalized restrictions \(\nu_E\) on the joint classes. Each commuting factor of a product of \(A_s,\tau\) permutes these restrictions: on their simplex the product is the identity, and the two factors act as inverse affine maps. Such a permutation preserves the stationary mass of each class since their mixture is invariant and disjoint. Only finitely many classes have the same positive mass as a fixed one. Thus all pure words from any given site reach just a finite union of finite sets. Each pure component is finite, and there are finitely many components. The reverse implication for a finite common class follows from (G34).

**Example.** On two copies of a half-line, act by a lazy irreducible geometric-stationary walk on the first copy and the identity on the second. Interchange the copies as another control. This represents the semigroup generated by one unit translation of \(\mathbb Z^2\) and the coordinate interchange in \(\mathbb Z^2\rtimes C_2\), with the other translation realized by the conjugate walk. The common class is infinite. The first control has both an infinite class and singleton classes. Formula (G34) gives it positive grade.

### 11.2. Reading product equalities from the table

In G4 no external dictionary of affine parameters is needed to *test* the schedule criterion when the admissibility class is known. Call two nonempty control lists contextually equal if inserting either blank list between arbitrary measured prefix and suffix experiments always gives the same entry of the stationary table. Blank slots are obtained by summing the finite alphabet. This is equivalent to equality of the corresponding continuum operators. The implication from operator equality is immediate. In the reverse direction a fixed generator raised to a common finite-group exponent gives a convolution with nonzero multipliers. By the character argument after (G14) both the available prefix functionals and the suffix vectors span all trigonometric polynomials, allowing complex linear combinations of scalar tests. Contextual equality is therefore equality of all matrix entries on a dense space.

Consequently in the directed test one can label the abstract generators by bounded positive integer weights preserving every contextual equality, or by the regularity variants in G3. The prefixed bridges in that theorem show why the seemingly stronger rule using the averaged parameters gives exactly the same existence answer. For the adjoint class, if the adjoint pairing is supplied one can take the symmetrized grades. If only the abstract table is supplied in the adjoint-closed class, any candidate involution reversing every controlled word gives an admissible observed reversal protocol. For a specified true reversal protocol, G5 applies independently of any coordinate identification. Blank-product equality on the *hidden* matrices is still an additional mathematical requirement of G2 to G5. It cannot be inferred from observed equality on an arbitrary proposed realization.

A concrete example is a family whose frequency matrices generate the whole signed permutation group. Then
\[
              \sum_{g\in G}g^\top Q_s g
                      =\frac{|G|}{d}\operatorname{tr}(Q_s) I,
         \qquad \sum_{g\in G} g^\top b_s=0\quad\bmod 2\pi .
\]
Paired signs kill every off-diagonal entry and permutations average the diagonals. Thus the entire schedule criterion, even for noncommuting affine maps and anisotropic covariances, is the scalar one on the traces. An interval of traces is impossible without any tail or regularity assumptions. Every finite list is possible. Indeed on the finite-dimensional rational span of the traces approximate the identity functional on a rational basis by rational values closely enough to preserve positivity at all the generators, and clear denominators. The finite-list conclusion also works for arbitrary finite linear groups by applying the same construction to the positive traces of (G15).
