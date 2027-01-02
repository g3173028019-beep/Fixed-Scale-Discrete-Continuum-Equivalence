# Fixed Gaussian controls suffice for every integral affine group

The infinitely many heat widths in [T13–T14](tails.md) can be omitted. The microscopic-adjoint minimum is one more than the polynomial growth degree of the whole affine group whenever that degree is finite. The proof works for finite noncommuting generating sets and arbitrary fixed positive definite Gaussian forms. Its main ingredient is a common positive multiplier that allows products of \(s\) different remote Gaussian tests at a total cost of \(O(s)\) observed transitions. This gives the local independence required at the critical dimension, even for non-graded nilpotent groups.

**Dimension classification.** Sections 12–14 determine the entire list of possible finite adjoint minima in each torus dimension, count the control pairs needed for the largest one, and find the extremum for simultaneously unipotent generators at every generator count. In dimension four the list is \(5,7,8,\ldots,19,21\). Every entry is realized with at most two pairs, all at a common fixed width. Section 15 recovers the affine group, including the previously unlabelled adjoint pairing, from the law. Section 6 records the audit of T10–T15. Sections 7–11 treat forward-only experiments, arbitrary phases and beyond-Gaussian examples. For one forward four-dimensional Jordan block the concentration lower bound is ten. The unrestricted directed question without concentration is separate.

## 1. Statement

Use the characters \(e_v(x)=e^{i v\cdot x}\) of the \(d\)-torus, \(d\ge1\). Take a finite nonempty family of controls and their stationary adjoints
\[
             K_i e_v=e^{-Q_i(v)}e_{B_i v},\qquad
             B_i\in GL_d(\mathbb Z),                            \tag{TG1}
\]
with arbitrary fixed real positive definite quadratic forms \(Q_i\). These kernels preserve Haar probability and are strictly positive, by the periodized Gaussian followed by the indicated automorphism. Assume the same strictly positive finite trigonometric likelihood tuple at every reading, spanning the sine and cosine of every coordinate over the reals. Use the stationary word table for all control lists with summation over unmeasured slots. Put
\[
        H=\langle B_i\rangle,\qquad
        \Gamma=\mathbb Z^d\rtimes H
\]
acting by \(v\mapsto Bv+b\). Let \(V(s)\) be the supremum over all sites of the number reachable in at most \(s\) jumps in the undirected union of supports.

**Theorem TG.** Compare the following two classes on a single countable separated set with common stationary probability \(\pi\) and bounded jumps.

* In the adjoint class the steps realizing each adjoint pair must be stationary adjoints. No concentration is assumed.
* In the directed class steps are arbitrary with \(\log N_\pi(e^{-u})=o(u)\) as in (T25).

Finite-dimensional placement in either class is possible exactly when \(\Gamma\) has polynomial growth. Equivalently every element of \(H\) has all eigenvalues on the unit circle. In the polynomial case write \(p\) for its growth degree, so \(|B_\Gamma(s)|\asymp(1+s)^p\). Then
\[
\begin{aligned}
              n_{\mathrm{adj}}&=p+1,\\
              p\ \le\ n_{\mathrm{dir}}&\le p+1,\qquad
                    n_{\mathrm{dir}}=p=d\quad\text{if }H\text{ is finite}.
\end{aligned}                                                    \tag{TG2}
\]
In both classes \(V(Cs)\ge|B_\Gamma(s)|\) for a fixed \(C\) after harmless enlargement of the constant. Outside polynomial growth, jump-ball growth must be at least exponential. The bounded-degree realization in T9 extends to this finite family and attains exponential growth. There is no claim about general directed steps without concentration.

In particular the three elementary shears of T14 in dimension four, each at just one fixed positive heat width and each accompanied by its adjoint, have exact adjoint minimum \(21\) and directed bounds \(20\) through \(21\). The widths may all coincide. There is no separate pure heat control. The proof uses only fixed positive observation increments. The large spatial scales used in the critical packing obstruction do not alter the microscopic spacing or the tested experiment.

### 1.1. Elementary reduction to a unipotent group

If an element of \(H\) has an eigenvalue off the unit circle it has spectral radius greater than one by absolute determinant one. It is the linear action of a fixed control word \(W\) having again a positive definite Gaussian amplitude. Its adjoint is available. The five-list argument of T §12 applies to \(W,W^*\), as detailed in §5 below, and gives exponential lower growth. The affine group itself has exponential growth by the same binary shifts.

Otherwise reduce \(H\) modulo an integer \(m>2d\) and take the kernel \(H_0\). Its index is finite. Each element has real trace in \([-d,d]\) congruent to \(d\) modulo \(m\), hence trace \(d\), forcing all eigenvalues one. These matrices are simultaneously unipotent upper triangular in a real basis. To see this, the span \(\mathcal N\) of \(h-I\) for \(h\in H_0\) is an associative algebra by the product identity. All its elements have trace zero, as do all their powers, hence each is nilpotent. For completeness, on any nonzero finite-dimensional module \(V\) for this matrix algebra, \(\mathcal N V=V\) is impossible. Choose a shortest generating list over \(\mathbb R I+\mathcal N\). Such an equality would express its last vector as a combination of the list with coefficients in \(\mathcal N\). Subtract the last term and invert \(I-N\) by the finite geometric series to shorten the list. Therefore the filtration by powers of \(\mathcal N\) strictly descends until zero, supplying the basis.

It follows that \(\Lambda=\mathbb Z^d\rtimes H_0\) is a finitely generated torsion-free nilpotent group by the homogeneous-coordinate representation. It has finite index in \(\Gamma\), and is nonabelian exactly when \(H_0\) is nontrivial, by conjugating a unit translation. Use any finite symmetric generating set of \(\Lambda\) enlarged by the unit translations. Its growth degree is
\[
        p=\sum_{j\ge1} j\ \operatorname{rank}_{\mathbb Z}
                              (\Lambda_j/\Lambda_{j+1}),\qquad
        \Lambda_1=\Lambda,\quad\Lambda_{j+1}=[\Lambda,\Lambda_j].
                                                                  \tag{TG3}
\]
We use the [Bass–Guivarc'h growth formula and Pansu cone theorem](https://arxiv.org/pdf/1204.1613#page=4). Finite index preserves the growth degree by bounded-length coset representatives and rewriting along generator paths. We use right-invariant word distance, so the ball centered at \(a\) is \(B_\Lambda(s)a\). Inversion converts from the left-invariant convention.

## 2. Common positive multipliers at one width

Call a list padded if its two outer factors are transitions and consecutive likelihood multipliers are separated by at least one transition. A linear combination of padded lists of length at most \(m\) uses at most \(m\) jumps per summand, counting transitions. A character multiplier by a signed unit coordinate is a linear combination of the actual likelihood multipliers. A blank stands for the sum of the letters. Fix one control and put
\[
             D=K_1^*K_1,\qquad D e_v=e^{-Q(v)}e_v,\qquad Q=2Q_1 .
\]
Every \(\gamma\in\Lambda\) has a padded list \(W_\gamma\) of cost \(O(1+|\gamma|)\) taking \(e_v\) to \(e_{\gamma v}\) times a strictly positive Gaussian amplitude. Indeed implement the linear generators by their fixed words, the unit translations by character multipliers, and use \(D\) for padding. A product of such monomial operators has the same form with an inhomogeneous quadratic exponent. The formal adjoint of a padded list is again available. All identities in this section concern the continuum lists. No inverse of a Markov step is used.

For \(g\in B_\Lambda(s)\) set \(f_g(v)=\exp(-Q(g^{-1}v))\). The following cost bound is the main point.

**Lemma TG-A.** For every integer \(s\ge1\) there is a single strictly positive scalar function \(R_s(v)\) such that every polynomial of total degree at most \(s\) in all the \(f_g\), multiplied by \(R_s\), is the diagonal multiplier of a linear combination of padded lists of cost at most \(C s\). Here \(C\) is independent of \(s\) and of the number of factors in the monomials. It can depend on the original finite experiment. A polynomial of degree zero is included.

### 2.1. Differences and their weights

On the space of inhomogeneous quadratic polynomials define
\[
          \sigma_h P(v)=P(hv),\qquad \Delta_h=\sigma_h-I .
\]
Writing these as homogeneous quadratics on \((v,1)\), simultaneous unipotent triangularity gives a uniform \(b\) such that every product of more than \(b\) differences is zero. For example a strict upper triangular substitution on the arguments increases the sum of the coordinate indices in every term of the difference of a quadratic monomial. The order convention for composition is immaterial since we include all ordered words.

For a string \(I=(i_1,\ldots,i_j)\) of the chosen group generators \(h_i\), use the polynomial
\[
           P_I=\Delta_{h_{i_1}}\cdots \Delta_{h_{i_j}}Q,
                  \qquad P_\varnothing=Q .
\]
There are only finitely many strings of depth \(j\le b\). Expanding a product of up to \(s\) factors \(I+\Delta_h\) shows that every \(\sigma_{g^{-1}}Q\), \(|g|\le s\), is an integer combination of those polynomials with coefficients at depth \(j\) bounded by \(s^j\). A sum of at most \(s\) such exponents therefore has coefficients bounded by \(s^{j+1}\). One need not choose an independent polynomial basis.

### 2.2. Exact differences of genuine loop exponents

For two padded diagonal lists \(L_0,L_1\) with positive multipliers \(\exp(-A_0),\exp(-A_1)\), say they give the difference \(P=A_1-A_0\). For a generator power \(h^m\) take \(W=W_{h^m}\). Then the two padded diagonal lists
\[
             (W^*L_0W)L_1,\qquad (W^*L_1W)L_0
\]
give exactly \((\sigma_{h^m}-I)P\). The attenuation in \(W\) is identical in both and cancels in the difference. Starting with \(D,D^{m_0+1}\), repeat this operation in the required order to produce the difference
\[
         m_0(\sigma_{h_{i_1}^{m_1}}-I)\cdots
                  (\sigma_{h_{i_j}^{m_j}}-I) Q                 \tag{TG4}
\]
at list cost \(O_b(m_0+\cdots+m_j)\) for positive integers \(m_i\). The number of iterations is bounded. The two lists are actual permitted padded experiments after expanding the character multipliers.

To program the binary digit \(2^a\) at depth \(j\), choose each \(m_i\) a power of two with the \(j+1\) exponents summing to \(a\) and differing by at most one. In
\[
        \sigma_{h^m}-I=\sum_{r=1}^b\binom mr\Delta_h^r
\]
the leading coefficient is \(m\). Thus (TG4) is \(2^a P_I\) plus only deeper terms, with coefficients at depth \(l>j\) bounded by \(C_b\,2^{a(l+1)/(j+1)}\). This follows by multiplying the binomial bounds and counting the initial \(m_0\). Its cost is at most \(C_b\,2^{a/(j+1)}\).

### 2.3. Simultaneous compensation of all deeper terms

Prepare a fixed collection of these pairs for each string \(I\), with bit indices from zero to \(\lfloor\log_2(C_j s^{j+1})\rfloor\) at depth \(j\). For a bit pair use both lists once in the baseline product. To add or subtract its difference use two copies of the second or two copies of the first, respectively. All loops are diagonal on the continuum. Thus every choice has one fixed baseline exponent plus the signed sum of the selected differences.

Choose \(C_0=1\) and settle the coefficients in increasing depth. At depth \(j\) every target integer of absolute value at most \(C_j s^{j+1}\) is attainable up to deeper errors by signed binary digits. The total cost of the prepared pairs at this depth is \(O_{C_j,b}(s)\) by a geometric sum. For each depth \(l>j\), the new coefficient errors are bounded by \(C'_{j,l}s^{l+1}\), by the other geometric sum from §2.2 and the fixed number of strings. Thus one can choose \(C_l\) in advance recursively, starting with one for the original bound and adding all earlier error constants. Each programmed correction is integral in the formal list of strings, so it can be corrected at the next depth even in the presence of linear dependencies. Nothing survives beyond depth \(b\). This realizes the exponent of every monomial times the common positive baseline \(R_s\) at cost \(O(s)\). Taking linear combinations proves TG-A.

## 3. Interpolation on unions of translated group balls

### 3.1. One remote start separates a whole ball

Write \(Q(v)=v^T A v\), \(A\) positive definite. For any finite \(E\subset\Lambda\), set
\[
               M_E(u)_{h,g}=\exp(-Q(g^{-1} h u)),
                          \qquad h,g\in E .
\]
Here \(u\) is a real variable in \(\mathbb R^d\). If the linear part of \(g\) is \(B_g\), the homogeneous quadratic coefficient of the negative exponent in the \((h,g)\) entry has matrix
\(T^T A T\), \(T=B_g^{-1} B_h\). Its pairing with \(A^{-1}\) is
\[
              \operatorname{tr}(A^{-1}T^T A T)
                   =\|A^{1/2}T A^{-1/2}\|_{\mathrm F}^2\ge d ,
\]
by the arithmetic-geometric mean inequality on squared singular values. Equality requires \(T\) orthogonal for \(A\), and hence \(T=I\) since it is unipotent. Thus the determinant terms matching equal linear parts attain the smallest total trace pairing, strictly separated from every permutation mixing different linear parts.

These matched terms do not cancel. In a block of fixed linear part \(B\), write \(h(v)=Bv+b_h\) and \(z_h=B^{-1}b_h\). Then
\[
          \exp(-Q(g^{-1}h u))
              =\exp(-Q(u+z_h-z_g)).
\]
After removing the common factor \(e^{-Q(u)}\) and opposite row and column factors, the block is \([\exp(-Q(z_h-z_g))]\) with distinct \(z_h\). This matrix is strictly positive definite, for example by integrating the squared modulus of a finite exponential sum against a strictly positive Gaussian density. The exponential sum cannot vanish identically unless every coefficient is zero, by restricting to a line separating the frequencies. The row and column factors cancel in the block determinant. The matched sum is therefore a nonzero constant times \(e^{-|E|Q(u)}\). No other term has this same homogeneous quadratic coefficient.

Group the determinant expansion by exponent polynomials modulo constants, retaining each nonzero combined coefficient. The resulting finite list is nonempty. This remains true on replacing \(u\) by \(a u\) for any invertible affine \(a\). For any finite family of these determinants one can choose a common integer \(p_0\) where they are all nonzero. Choose an integer direction \(v\) on which the highest nonconstant homogeneous part of every difference of distinct retained exponents within each list is nonzero. A finite product of nonzero polynomials cannot vanish on the whole integer grid. Along \(u=Mv\) each determinant is a nonempty sum of real exponentials of polynomials with distinct nonconstant parts. One term dominates as \(M\to+\infty\), so all determinants are nonzero for every sufficiently large integer \(M\). The same finite exclusions arrange distinct \(g p_0\) for all distinct \(g\) in any prescribed finite region. The starting point may depend on the region and the largest scale.

### 3.2. Simultaneous interpolation with no dependence of the length constant on the number of balls

**Lemma TG-B.** Fix any finite region of \(\Lambda\) and any finite upper scale. Choose one integer \(p_0\) as above, using \(E=B_\Lambda(s)\) and every center \(a\) in the region, at every integer scale up to the upper scale. Include all these balls in the finite exclusions for distinct images. On the labels \(g p_0\) in any union of \(k\) right-invariant balls of radius \(s\ge 2k\) with these centers, every diagonal function can be interpolated by a linear combination of padded lists of length at most \(C s\). The bound is independent of \(k\), the centers, the upper scale and \(p_0\).

**Proof.** At a label \(v\) take the vector
\[
                   b(v)=(1,(f_g(v))_{g\in B_\Lambda(s)}).
\]
These vectors are linearly independent over each single translated ball \(B_\Lambda(s)a\), by the determinant calculation at \(a p_0\). They are distinct for distinct labels even across balls, since \(f_1\) for the identity group element and the \(d\) unit translations determine \(v\) by subtracting the logarithms of the Gaussian values. Their initial coordinate is one, so distinct vectors cannot be collinear.

Fix a target vector \(x=b(v_*)\) and remove it from every batch. For each remaining independent batch \(S\), if \(x\notin\operatorname{span} S\) choose a linear functional vanishing on \(S\) and nonzero at \(x\). Otherwise write \(x\) in that basis. At least two coefficients are nonzero by noncollinearity. Split off one such member. Neither its singleton nor the remaining set spans \(x\), so two linear functionals suffice. Multiply all these functionals over all batches. This polynomial of degree at most \(2k\) kills every nontarget vector and is nonzero on \(x\). By TG-A it is available with the same positive factor \(R_s\). Normalize at the target. Linear combinations over the targets prove the lemma.

The determinant is used only on **one translated ball at a time**. Polynomial separation and the extra power in the exponent bounds of TG-A supply uniform length for unions. This avoids any requirement of a common ordering of distant centers by heat energies.

## 4. Lower bounds in the polynomial case

### 4.1. From interpolation to uniform growth

Take one ball of integer radius \(s\ge2\) at the identity. Apply TG-B and start from \(e_{p_0}\). Each \(g\) in the ball has a padded list \(W_g\) sending this character to a nonzero multiple of \(e_{g p_0}\). Normalize to give the latter exactly. A diagonal interpolant at \(g p_0\) followed by the formal adjoint of the padded list and a scalar normalization gives \(T_g\), so
\[
                    T_g W_h e_{p_0}=\mathbf1_{\{g=h\}}e_{p_0}.
                                                                  \tag{TG5}
\]
The lengths are \(O(s)\). In the adjoint case let \(J\) be the isometry obtained by sending continuum padded word columns on \(1\) to the corresponding hidden columns. Their Gram entries agree since reversal gives the actual adjoints and products of padded lists are permitted. These columns contain every character up to a nonzero factor by repeated unit shifts and heat padding. Thus \(J\) extends to the full space, and every padded list intertwines by prepending to these columns. At a site where \(J e_{p_0}\ne0\), (TG5) gives a diagonal matrix of full rank factoring through sites in a ball of \(O(s)\) jumps.

For directed controls, the reversals in (TG5) are formal observed controls. Prepare \(e_{p_0}=U1\) by a finite normalized padded list and close by its formal adjoint. Between them put \(m\) pairs \(T_g W_h\), exchanging the two labels in the even pairs. The scalar matrix on the two index strings is the identity of order \(|B_\Lambda(s)|^m\). The two fixed preparation lists may be arbitrarily long. For fixed \(s,p_0\), retain only a finite set of sites of mass \(1-e^{-A m}\) or more at the first cut inside a pair. The remaining cuts within successive pairs move by \(O(s)\) jumps. At fixed cut sites the intervening factors alternate between row-only and column-only labels, giving rank one. The retained matrix thus has rank at most
\[
                        N_\pi(e^{-A m})\,V(Cs)^{m-1}.
\]
The discarded operator norm is at most \(C_0 C_1^m e^{-A m}\) by stationarity, bounded marks and summing absolute coefficients, with the size of the index set absorbed into \(C_1\). First fix \(s,p_0\), then take \(A\) large. The retained matrix is invertible for large \(m\). Taking \(m\)-th roots and using (T25) proves \(V(Cs)\ge |B_\Lambda(s)|\). This is also the adjoint bound just proved. Finite-index comparison and enlarging \(C\) give the assertion for \(\Gamma\) and hence \(n\ge p\).

### 4.2. Packing at the critical exponent

If \(H\) is finite, \(p=d\) and the single derived control \(D=K_1^*K_1\) gives the [reversible flat torus bound](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-fractals-chaos/jump-review.md), also for oblique \(Q\), since its hidden step is reversible with at most twice the jump cap. Hence assume \(H_0\ne\{I\}\). Suppose an adjoint placement exists in dimension \(p\). Drop zero-mass sites and measure spatial positions in separation units.

At a large integer scale \(L\) take a common starting point as in TG-B throughout the group ball of radius \(5L\) and scales through \(L\), with distinctness also on the enlarged balls. Attach to a group point \(g\) the nonempty set
\[
             X_g=\{x:(J e_{g p_0})(x)\ne0\}
\]
of spatial sites. When \(g,h\) are within \(s\) in the group metric, the support sets are within \(C(s+1)\) of each other in both directions. Indeed the affine word for \(h g^{-1}\) sends \(e_{g p_0}\) to a nonzero multiple of \(e_{h p_0}\). Intertwining implies every nonzero evaluation at the latter site comes from a nonzero evaluation within the list length at the former label. Reverse the two labels for the opposite direction.

There is a fixed integer \(k\) such that, for \(2k\le s\le L\), a spatial ball of radius \(s\) cannot meet supports for \(k\) group points in the ball of radius \(3L\) with mutual group distances greater than \(3s\). Otherwise their disjoint group balls of radius \(s\) contain at least \(c k s^p\) labels. Each has some nonzero evaluation in a common spatial ball of radius \(C_2 s\) by propagation. For each label take its TG-B interpolant and evaluate at that label's chosen site. On the lifted columns of the union this is a diagonal matrix with nonzero diagonal. Its rows factor through evaluations in a common spatial ball of radius \(C_3 s\), since every interpolant has cost \(O(s)\). Packing gives at most \(C_4s^p\) sites there. The constants are independent of \(k\), so taking \(k>C_4/c\) proves the assertion.

### 4.3. Passing to the nonabelian graded group

We give details for arbitrary \(\Lambda\), since no exact dilations on the original group are presumed. By the cited Pansu theorem, after dividing distances by \(L\), its closed balls of fixed radius converge in pointed Gromov–Hausdorff distance to balls of a graded nilpotent Lie group \(G\) with the right-invariant horizontal path metric. The graded Lie algebra is obtained from the lower central series of the Malcev completion. The first layer generates it, and dilations act by \(r^j\) on layer \(j\). In particular the last nonzero layer has index \(b\ge2\), since the group is nonabelian. Lebesgue measure in exponential coordinates is Haar measure, and balls have volume proportional to their radius to power \(p\). Use maps of the scaled ball of radius four into its limiting compact ball with distortion tending to zero and images becoming dense, with origins matched.

For each \(L\) translate one site in \(X_1\) to spatial zero, then divide positions by \(L\). Take the finite relation of group points in the scaled ball of radius two and all their associated sites in a spatial closed ball of radius \(R\). Use the group approximation maps for the first coordinate. Along a subsequence these compact relations converge in Hausdorff distance to a closed relation \(Z\). Choose \(R\) large enough that every limit fiber \(Z_g\) for \(g\) in the open group unit ball \(U\) meets the spatial ball of radius \(R/2\), by propagation from the translated origin. Two properties follow.

1. For \(x\in Z_g,\ g,h\in U,\ |x|+C_5 d_G(g,h)<R\), some \(y\in Z_h\) satisfies \(|x-y|\le C_5d_G(g,h)\). Approximate \((g,x)\) along the subsequence and approximate \(h\) by group points. The unscaled propagation has additive \(O(1)\), which becomes \(o(1)\), and the strict spatial margin keeps the resulting sites in the truncated relation.
2. The set of \(g\in U\) whose fiber meets a fixed spatial ball of radius \(\delta\) cannot contain \(k\) points at mutual group distances greater than \(8\delta\), for every sufficiently small \(\delta>0\). Otherwise approximate those finitely many pairs simultaneously and apply §4.2 at \(s=\lceil2\delta L\rceil\). At this fixed \(\delta\), both the distortion and the Hausdorff errors vanish and \(s\ge2k\) eventually.

The preimage in the second assertion has Haar measure at most \(C_6\delta^p\) by a maximal separated subset. Using closed spatial cubes of diameter \(\delta\), there are \(O_R(\delta^{-p})\) covering the spatial ball. The number meeting a given fiber has uniformly bounded integral over \(U\), with measurability by compact projection. Fatou shows fibers are finite almost everywhere, since every fixed finite subset of a fiber eventually requires distinct cubes. Some spatial rational ball \(\overline B(a,r_0)\) with \(\overline B(a,3r_0)\) in the open spatial ball of radius \(R\) therefore has a positive-measure set \(E\subset U\) of fibers meeting it and having only one point in \(\overline B(a,2r_0)\). This condition is Borel by testing pairs of points at distance at least \(1/j\) and projecting compact sets. Select that unique point as \(f(g)\). The first assertion gives a Lipschitz map on \(E\) by uniqueness for nearby inputs and boundedness for distant ones. It retains the second assertion's inverse packing bound.

### 4.4. Central collapse

Extend each component of \(f\) to \(G\) by the Lipschitz infimum formula. Take a nonidentity \(z\) in the last layer and write it as a finite product of one-parameter elements from a fixed basis of the horizontal layer. Such products generate the group. For instance the span of all conjugates of the horizontal layer by those products is invariant under its infinitesimal brackets, hence equals the Lie algebra. Choosing a basis of those conjugates and multiplying the associated one-parameter elements gives an open neighborhood of the identity by the inverse function theorem. Connectedness finishes the argument. The signed horizontal displacements in the product for \(z\) sum to zero by the projection to the first layer. Insert group dilations \(\delta_r\) into this product. Then
\[
        \frac{f(\delta_r(z)g)-f(g)}{r}\longrightarrow0
                                 \quad\text{in local }L^1(dg).  \tag{TG6}
\]

Indeed along each basis generator, the one-variable difference quotients converge almost everywhere by ordinary Lipschitz differentiation and Fubini in smooth local flow coordinates. They are uniformly bounded by right invariance and the horizontal path bound, giving local \(L^1\) convergence. Telescoping the dilated product evaluates them at points translated by earlier factors, tending to the identity. Haar translations are continuous in local \(L^1\) on smaller compact sets by approximation by continuous functions. The limit is therefore the sum of the basis derivatives times their signed parameters, zero for each basis direction separately. This proves (TG6).

Choose \(z\) large enough in the last layer that \(1,z,\ldots,z^{k-1}\) have pairwise distances greater than eight. This is possible by dilation. For small \(r\), almost all of \(E\) up to a set of measure tending to zero has each of the translates \(\delta_r(z^j)g\) in \(E\), by translation continuity of its indicator. Equation (TG6) for each of these finitely many powers gives, outside another exceptional set of vanishing measure, images within distance \(r\) of \(f(g)\). Their input distances exceed \(8r\) by right invariance and dilation. This contradicts inverse packing, excluding dimension \(p\). This part of the proof uses no stationary concentration.

## 5. Exponential alternatives and upper constructions

### 5.1. A hyperbolic element suffices

Suppose some \(B\in H\) has spectral radius greater than one. Write a fixed blank word for it and its stationary adjoint. A complex left eigenvector with eigenvalue \(|\lambda|>1\), a unit coordinate \(a\) on which it does not vanish, and an integer \(r\) with \(|\lambda|^r>2\) give \(2^m\) distinct shifts
\[
                  p=\sum_{j=1}^m \epsilon_j B^{rj} a,\qquad
                            \epsilon_j\in\{0,1\}.
\]
The leading nonzero digit of a difference dominates all earlier ones after applying the left eigenvector. Descend and return by the fixed word and adjoint as in [T §12](tails.md), using the same slots throughout. The net linear part is identity and the differences are available by signed digits. The cost is \(O(m)\). For each such shift the list acts by
\[
            W_p e_v=e^{-P(v)-2b_p\cdot v-c_p}e_{v+p},
\]
with common positive definite quadratic \(P\). Negate all marked shifts to get \(\overline W_p\). Applying \(\overline W_p,W_0,\overline W_p^*,W_p,W_p\) in that order and normalizing at zero leaves the multiplier \(e^{-5P(v)}\) with net shift \(2p\), since the linear terms cancel. Denote this list by \(S_p\). The loops \(S_a S_a^*\) for all difference shifts \(a\) have multiplier \(\exp(-10P(v-2a))\). The same positive Gaussian determinant as in §3 gives a diagonal selector \(L_0\) for zero on the doubled difference set. Thus \(L_0 S_p^*S_q 1=\mathbf1_{\{p=q\}}1\). The argument of §4.1, now with starting character one, yields \(V(Cm)\ge2^m\) in both classes. This bound also implies \(V(C' m)\ge|B_\Gamma(m)|\) after enlarging the constant, since the group is finitely generated.

### 5.2. Upper bounds and hypotheses

Take the common real sine-cosine basis and add each of the finitely many dynamical permutations to the multiplication graph of [T9](tails.md). Every radius-\(s\) ball of this enlarged graph projects to a subset of the affine orbit of the starting frequency under \(B_\Gamma(Cs)\), up to sign and the two quadrature slots. The possible sign folds commute with linear transformations and only reverse the signs of later shifts. Thus its uniform growth is \(O((1+s)^p)\) in the polynomial case. Use the placement of T §13.3 with \(n=p+1\) and [S §§3–5](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet2/lead_spectral.md). In the exponential case use the countable base of T §10.2. These constructions depend only on the common graph and the choice of finite core.

Here are the checks needed to use the same upper construction simultaneously for distinct Gaussian forms and permutations.

* Only multiplication-neighbor overlap is needed. Short profile tails are controlled by the polynomial growth of the pure multiplication graph in both cases. Dynamic edges have height difference at most one in the enlarged graph. Include every one of the corresponding conditional transport edges in the common baseline. The incidence estimate in T §10.3 increases by at most a fixed factor for the added permutations.
* Use the finite core of norm at most \(R\). Whenever a dynamic edge has an endpoint outside that core, the input frequency norm is at least \(R/C_0\), with one constant from the finitely many matrices and their inverses. All amplitudes are bounded by \(e^{-c |v|^2}\) for a common \(c>0\). The actual torus kernels have a common positive minimum. Hence the two perturbation estimates in T §10.4, respectively \(O(\epsilon)\) for core corrections and \(O((1+|E|^2)\sum_{|v|>R/C_0} e^{-c|v|^2+C|v|})\) for the rest, are uniform. First fix \(\epsilon\), then profile accuracy, then \(R\).
* In the Euclidean case use the half location average and half case-3 Metropolis baseline of T §13.3. The potentially large occupancy constant of the lattice assignment does not enter the comparison to the first half. On conditional cell edges the ratio estimate uses type weights and the two opposite conditional fractions. The head fraction is constant at each location, which is exactly what is needed for both low-height coefficients. All transport reversals are genuine adjoints for the one common stationary law. The local variables in (T30) are shared since their prescribed triples depend on the alphabet and profiles only.

Thus (T31) realizes each control with the same isometry and emission variables, giving the requested joint law, with the adjoint identities and (T25). In the Euclidean version the quantum of separation can be fixed after the bounded number of sites at each lattice address has been determined.

For finite \(H\), the invariant label of [T15](tails.md) gives the directed upper dimension \(d\). In the proof of that result let \(L_0\) be ordinary heat of a small fixed width \(a>0\). For each available transition \(K\) with form \(Q_K\), use \(R_K=K L_0^{-1}\) on Fourier polynomials. All the remaining forms \(Q_K(v)-a|v|^2\) are uniformly positive definite, so \(R_K\) is a strictly positive continuous Markov kernel. The proof with \(X_{i,K}=L_0 M_{\ell_i}R_K\) is unchanged. This proves all upper assertions of TG.

## 6. Audit of T10–T15

The results hold in their stated classes. The following details delimit what was checked.

* In T10, the stable-unstable estimate uses only the nonzero integer iterate at the middle of the gap, so unimodularity is unnecessary there. For fixed finite words, applying either stationary adjoint or forward transition preserves rapid Fourier decay even for arbitrary noise multipliers bounded by one. On a finite prefix span finitely many coordinates separate vectors, so scalar superexponential bounds on a finite set of pairs give a matrix superexponential bound. The blank minus the stationary rank-one operator is nilpotent. The distinction between a gap of \(g\) unobserved ticks and two letter positions \(g+1\) steps apart does not affect the estimate. T4 applies because subtracting a small uniform emission refresh gives a genuine underlying process, and inverse channels preserve the blank and the finite-rank property.
* The five-list calculation in T §12 has the correct sign. The third factor is the adjoint of the sign-reversed list at input \(v-p\), hence reads the same amplitude as the first factor at \(v\). The quadratic cross terms at \(v-p,v+p\) cancel, and the remaining linear contributions involving \(b_p\) cancel separately. The last occurrence of \(2b_p\cdot p\) contributes only a scalar. Difference shifts in the directed argument require separate signed choices in the same slots, which are available for the binary constructions used there.

* T11's dyadic digit in layer \(j\) has step \(h^j\) modulo higher layers and uses disjoint exponent slots within the corresponding scale block. The geometric sum of scale lengths is \(O(s)\), including the bounded repetitions assigned to each layer. Distinct starting levels in (T40) have strictly increasing quadratic slopes once \(u\) is shifted along \(Nu\). Its rearrangement argument matches whole equal-slope row blocks to the respective heat powers. The residual determinants are Gaussian Gram matrices after row and column scaling. The preparation of an arbitrarily distant character is paid only at the two outer ends of the repeated test.
* In T12, the cancellation in (T43) follows from the two shifts \(\pm2p\) on the symmetric loops. Their common exponent is \(-20Q(v)\) up to a scalar, and the extra \(H^s\) contributes \(8ts\,v\cdot p\) to the linear part. The site packing argument needs one start working simultaneously at every radius and every finite choice of centers within the region. For that fixed region, each group determinant after removal of the common row factors is a finite real exponential sum. Any minor nonzero along an unbounded sequence is eventually nonzero, since its largest surviving exponent dominates. There are only finitely many choices to settle. The constants in the length bounds do not depend on the number \(k\) of groups once the lower threshold on \(s\) is met. Sections 2–4 above give an independent proof of this uniform interpolation and the critical exclusion without the slope ordering.
* The support truncation in T §14.3 is valid at interior spatial points. A strict margin is needed in the propagation inequality before taking subsequences, whereas inverse packing requires only approximations to finitely many specified pairs. Finite fibers almost everywhere follow by Fatou on the cell counts, without convergence of the counts along every shrinking grid. In the line differentiation argument take a fixed basis of the first layer so each signed basis coefficient cancels. Left translations move points by the parameter length for a right-invariant metric, as required.

* In T13, intermediate and exterior heat blanks in the distance selectors supply common nonzero diagonal weights. One may divide by their value at the selected output because all other tested frequencies have already been killed. A positive accumulation point of the widths suffices. In T14 the integer word box argument is unaffected by the extra unit translations. The degree counts the affine group, giving \(1\cdot4+2\cdot3+3\cdot2+4\cdot1=20\) in dimension four. Left elementary flows admit the stated global sections. TG removes the need for variable-width controls in both results.
* In T15 the finite collection of row choices can be made simultaneously invertible by avoiding finitely many nonzero determinant polynomials. The blank preserves the entire label block, and the individual row masses after the transfer are \(U L f_i\), strictly positive and independent of the following control. The departure split therefore uses one stationary mass for all controls. The excursion cancellation is valid because the low transfer is allowed to differ between controls but its scalar carrier is fixed. This directed construction does not assert hidden adjunction.

## 7. Opposite linear maps suffice in the directed experiment

The directed conclusion does not require observing the actual stationary adjoints. Suppose the given finite family consists of (TG1) alone, and its linear parts generate their group \(H\) already as a monoid. Thus a positive list of available transitions can implement each inverse linear part, with an arbitrary accumulated Gaussian attenuation. All directed conclusions of TG hold under this weaker hypothesis. The proof even allows an infinite generating experiment containing such a finite subfamily for the lower bounds.

In §2 use for \(D\) any nonempty positive blank list with identity linear part. Its quadratic \(Q\) is positive definite. In §2.2 replace \(W^*\) by any padded list with the inverse affine action. Such a list costs \(O(1+|h^m|)\), since inverses of the fixed generators have fixed positive words. The attenuation added on the return is exactly the same in the two lists being compared. Thus the difference calculation and all of TG-A, TG-B are unchanged. In (TG5) return by an inverse-action list after the selector, normalizing the output scalar. For the two exterior preparations, take any padded list sending the starting character to a nonzero multiple of the constant in place of the formal adjoint, and normalize. The concentration proof uses only the resulting measured scalar equality.

For the exponential case one can shorten the five-list calculation when only the directed rank bound is needed. Make a fixed descent word with inverse linear action, then return using the desired expanding word, and insert the binary marks on the return. Again \(W_a\) for a difference \(a\) has common quadratic \(P\). The **two** lists \(W_a,\overline W_a\) in this order have net shift zero. Their combined negative logarithm of attenuation is
\[
          2P(v)+2\langle v,a\rangle_P+\text{constant},
\]
since the terms \(2b_a\cdot v\) cancel. Use also the opposite signs, so the difference-set multipliers give the strictly positive definite interpolation matrix \([\exp(2\langle v,a\rangle_P)]\) after scalar and row normalization. This follows by diagonal scaling of the positive Gaussian matrix. Apply its selector at zero after \(\overline W_p W_q\) on the starting constant. This supplies the same exponential alternating test without any observed adjoint. For the upper bounds one may adjoin all stationary adjoints before applying TG and then restrict the resulting realization to the requested subfamily.

## 8. Forward-only unipotent controls: a positive-word lemma

The arrows in the experiment may generate a proper semigroup without any positive word returning the linear action to identity. Even then one can prove a lower bound at the full translation growth exponent. The next lemma explains how to clear formal inverses in a nilpotent calculation without changing the starting constant at the end of a selector. The symmetry in the lemma is essential for that last step.

**Lemma TP.** Let \(G\) be a finitely generated nilpotent group and \(S\) a finite generating set as a group. Write \(B(s)\) for its symmetric word ball and \(S^{\le m}\) for positive words of length at most \(m\), including the empty word. Let \(\tau\) be an involution of the group permuting \(S\). There are \(C<\infty\) and \(u_s\in S^{\le Cs}\) for each integer \(s\ge1\) such that
\[
                  \tau(u_s)=u_s,\qquad
                    u_s B(s)\subset S^{\le Cs}.                \tag{TP1}
\]
Constants in this lemma can depend on the fixed group and alphabet. The identity involution is allowed.

### 8.1. Two elementary collection estimates

Write \(G_j\) for the lower central series, \(G_{c+1}=1\). We use that \([G_i,G_j]\subset G_{i+j}\), and modulo the next layer iterated commutators are multilinear in the abelianized entries. These follow from the elementary commutator identities and the three-subgroup lemma. The quotients \(G_j/G_{j+1}\) are generated by the left-nested commutators of weight \(j\) on \(S\), by induction. Choose ordered lifts of cyclic-factor generators in each such finitely generated abelian group, including the finite cyclic factors. Assign weight \(j\) to the corresponding lifts and their inverses.

A word with at most \(C_j s^j\) occurrences of each weight \(j\) can be put in ordered coordinates with each weight-\(j\) exponent \(O(s^j)\), reducing torsion residues. Indeed sort the lowest weight first and then higher weights. Interchanging letters of weights \(i,j\) inserts only a fixed word of weights at least \(i+j\), placed to their right. Each pair of individual existing letters crosses at most once. Reducing a full run of a finite cyclic factor to its allowed residue inserts a bounded word of higher weights per removed period, placed to the right of the residue. The number of these reductions is at most the total number of letters of the reduced weight. Inducting on the weight of created letters bounds their total number at weight \(l\) by a constant times
\[
                  s^l+\sum_{i+j\le l}s^{i+j}+\sum_{i<l}s^i
                           =O(s^l).
\]
No replacement creates letters of the weight it is currently sorting. One may use a bounded initial expansion of each original letter into the chosen lifts. In particular any central element of \(G_c\) in \(B(s)\) is a product of fixed weight-\(c\) commutators to powers \(O(s^c)\), since its earlier coordinates vanish.

Conversely every element with the indicated coordinate bounds has symmetric word length \(O(s)\). Correct the lowest layer first. Modulo \(G_{j+1}\) a weight-\(j\) commutator to power \(a\), \(|a|\le C s^j\), is realized by \(O(s)\) letters. Write the magnitude in base \(C's+1\) with \(j\) digits for an integer \(C'\) large enough. Each term is a product of \(j\) signed integers bounded by \(C's+1\), padding by ones. Use those powers of the entries of the commutator. The correction may change higher coordinates, which still have the same order bounds by the preceding collection estimate applied to the old coordinates and the inverse of the correction. Continue through all layers. In particular a fixed \(u\in G_j\) satisfies
\[
                      |u^a|=O(s)\qquad (|a|\le s^j),             \tag{TP2}
\]
by expanding \(u\) in lifts of weights at least \(j\) and applying both estimates.

### 8.2. Central changes by positive pairs

For each iterated left-nested commutator \(z=[\ldots[s_1,s_2],\ldots,s_j]\) of weight \(j\le c\), and positive integers \(b_i\), one can find positive words \(A,B\) of length \(O_c(\sum_i b_i)\) with \(D=A^{-1}B\in G_j\) equal to \(z^{\prod_i b_i}\) modulo \(G_{j+1}\). At weight one use \(1,s_1^{b_1}\). For the induction step write \(V=s_{j+1}^{b_{j+1}}\) and take the two positive words
\[
               A'=(A V B)(B A),\qquad
               B'=(B V A)(A B).
\]
With \([x,y]=xyx^{-1}y^{-1}\) and \(B=AD\), the ratio of \(B V A\) to \(A V B\) modulo \(G_{j+2}\) is the central factor \([D,VA]\). The opposite ratio of \(A B\) to \(B A\) removes \([D,A]\). Thus \((A')^{-1}B'=[D,V]\) modulo \(G_{j+2}\), as required.

At weight \(c\) this equality is exact and central. For each power of two through \(C_0s^c\), split its exponent evenly among \(c\) powers of two, so their product is that power and their sum is at most a fixed factor times its \(c\)-th root. Use the corresponding pair. A baseline containing both words of each pair can gain or lose that central digit by using the second or first word twice. The geometric sum of all lengths is \(O(s)\), for any fixed \(C_0\). Apply this to each of the finitely many top commutators. By §8.1 we obtain \(V_0\in S^{\le C_1 s}\) with
\[
            V_0 (G_c\cap B(C_2s))\subset S^{\le C_1s}
\]
for any preassigned constant \(C_2\), with \(C_1\) chosen afterwards.

### 8.3. Symmetric center

Induct on \(c\). For an abelian group take \(s\) copies of every generator. This word is fixed by \(\tau\) and absorbs every signed word of length at most \(s\) by adjusting exponents. In the induction step apply the result modulo \(G_c\), and lift the positive center there to a positive word \(U\). Then \(\tau(U)\) differs from \(U\) by a central element, so \(W=\tau(U)U\) is fixed by \(\tau\). For each \(g\in B(s)\), \(Ug\) is a positive word \(P_g\) of length \(O(s)\) modulo \(G_c\). Hence
\[
                       Wg=\tau(U)P_g z_g
\]
with \(z_g\in G_c\cap B(C_2s)\) for a fixed \(C_2\).

Obtain \(V_0\) as in §8.2 for this \(C_2\). Apply the quotient induction again at the scale \(C_1s\) to absorb \(V_0^{-1}\) modulo \(G_c\). This gives a positive word \(A\) of length \(O(s)\) such that \(AV_0\) is fixed modulo \(G_c\), since its image is the new quotient center. Thus \(V=\tau(AV_0)AV_0\) is fixed exactly and \(V z_g\) is positive of length \(O(s)\). Now use \(u_s=VW\). It is fixed by the involution, and \(u_sg=(V z_g)\tau(U)P_g\) is positive at the required cost. This proves TP.

## 9. Forward-only controls force the translation exponent

Take a finite nonempty family (TG1) without adjoining any reverse controls. Suppose \(H\) is virtually unipotent as in §1.1. Choose a finite positive-word family whose linear parts \(B_i\) generate the unipotent finite-index subgroup \(H_0\) as a group. This is always possible. In the finite quotient choose nonnegative word representatives \(a_f,b_f\) for each element \(f\) and its inverse, respectively, with the identity representatives empty. For an original generator \(g\), the positive words \(a_f g b_{f\bar g}\) and \(a_{f\bar g} b_{f\bar g}\) return to the identity coset. Their quotient gives the usual generator \(a_f g a_{f\bar g}^{-1}\) for rewriting paths. Inverse edges use inverses of these generators. Include one nonempty positive return word if necessary. The resulting controls, reindexed by \(i\) in this section, still have positive definite Gaussian forms, which we denote by matrices \(A_i\).

On the real frequency space form the descending rational subspaces
\[
      V_1=\mathbb R^d,\qquad V_{j+1}=\sum_i(B_i-I)V_j,\qquad
      p_T=\sum_{j\ge1}\dim V_j .                                \tag{TF1}
\]
They terminate by triangularity. These spaces are invariant under all \(B_i^{\pm1}\), and allowing all \(h-I\) for \(h\in H_0\) gives the same filtration by expanding products. The exponent \(p_T\) counts only the translation directions, with their actual weights in the affine group.

**Theorem TF.** Every directed common placement with (T25) for these forward controls satisfies
\[
                           V(Cs)\ge c\,s^{p_T},
                 \qquad n\ge p_T.                              \tag{TF2}
\]
In particular a **single** nontrivial unipotent Jordan block of length four acting on a four-torus, with one fixed positive heat width and no reverse observation, forces at least ten separated coordinates under (T25). TG gives twelve as an upper bound. No independent heat step or identity-return schedule is required.

### 9.1. The formal group and its centered displacement

Work first on the algebraic span of Fourier characters, where all individual operators are invertible. Generate a group \(\widehat G\) using the positive alphabet consisting of \(K_i\) and \(K_1M_{e_{\pm e_j}}K_1\) for each unit translation. Here \(M_{e_a}\) multiplies by the character of frequency \(a\). Each positive generator is padded, at bounded cost in the original experiment. In the group one has the formal shifts \(M_{e_{\pm e_j}}\) themselves by cancellation.

Every element acts on the labels by an affine map \(h\) and has coefficient \(\exp(-P(v))\) for a real polynomial of degree at most two. This group is nilpotent. Indeed on the coordinate vector of homogeneous quadratic monomials in \((v,1)\), the affine substitutions act by simultaneous unipotent triangular matrices. Adjoin a real coordinate accumulating \(P(v)\) additively as a linear combination of these monomials. This is a faithful unipotent triangular representation, since the homogeneous monomials include \(v_i\) and the constant when the last coordinate equals one. The involution induced by \(v\mapsto-v\) fixes the \(K_i\) and exchanges the two signed shifts. A fixed element has linear frequency action, with no translation, so it sends the constant character to a positive multiple of itself.

Consequently by TP, **any collection of formal words of symmetric length \(O(s)\)** can be left multiplied by one fixed element \(U_s\) fixing the constant up to a nonzero scalar so that every resulting word is an actual padded positive list of cost \(O(s)\). If needed multiply the common center on the left by \(K_1\) to avoid an empty list. The calculation involving inverses takes place entirely in the formal group. The realized lists act by positive-direction transitions and complex linear combinations of observed letters only.

### 9.2. Obtaining linear diagonal exponents at the correct weights

Consider elements of the form
\[
      A(z,b,c)e_v=e^{-b(v)-c}e_{v+z},
           \qquad z\in\mathbb Z^d,\quad b\in(\mathbb R^d)^* .
\]
They form a group, and dropping \(c\) gives an additive homomorphism to the pair \((z,b)\). They are preserved by conjugation by \(K_i\), since
\[
      K_i A(z,b,c)K_i^{-1}
            \quad\longmapsto\quad
       \big(B_i z,\,B_i^{-T}(b+2A_i z)\big) .                  \tag{TF3}
\]
The column notation for covectors is used on the right. Hence commutation with \(K_i\) sends the first coordinate to \((B_i-I)z\), and the second to
\[
                  (B_i^{-T}-I)b+2B_i^{-T}A_i z .
\]

Let \(W_j\) be the real span of the covectors from elements \(A(0,b,c)\) belonging to the \(j\)-th lower central subgroup of \(\widehat G\). These subspaces descend, are invariant under all \(B_i^{-T}\), and satisfy
\[
                 W_{j+1}|_{V_j}=V_j^* .                       \tag{TF4}
\]
To prove this, the annihilator of \(W_{j+1}\) inside \(V_j\) is invariant. If nonzero, it contains a nonzero common fixed vector \(x\), by triangularity. The rational space \(V_j\cap\bigcap_i\ker(B_i-I)\) is spanned by integer linear combinations \(z\) of the vectors
\((B_{i_1}-I)\cdots(B_{i_{j-1}}-I)e_a\) that lie in this common kernel. Here the kernel condition applies to the **combination**, not necessarily to its individual summands. Indeed the spanning matrix and the linear kernel conditions have integer entries.

Each such \(z\) occurs in an element \(A(z,b,c)\) of the \(j\)-th subgroup by iterating the commutators in (TF3) on unit translations and multiplying the resulting elements. Commuting once more with a fixed \(K_i\) now gives translation zero. The new covector, evaluated at \(x\), is \(2x^T A_i z\) because \(B_i x=x\). This would have to vanish for every such \(z\), hence also with \(z\) replaced by \(x\) by real linearity. Positive definiteness gives a contradiction. This proves (TF4).

There exists one symmetric positive definite matrix \(P\) with
\[
                         P V_j\subset W_{j+1}
                                     \quad\text{for every }j .   \tag{TF5}
\]
Construct compatible dual bases from the deepest nonzero layer upwards. Given a basis of \(V_{j+1}\) with dual covectors already selected from \(W_{j+2}\), extend its dual list to a basis of the dual of \(V_j\) by members of \(W_{j+1}\), possible by (TF4). Take the new covectors to vanish on \(V_{j+1}\) by subtracting old ones. In the primal basis extend by vectors in \(V_j\) annihilated by the old covectors and paired dually with the new ones. Once the whole space is reached, declare this basis orthonormal. The map to its dual is \(P\) as required.

### 9.3. A stable finite interpolation despite irrational quadratic forms

Choose at each weight \(j\) integer vectors \(v_{j,a}\) among the iterated differences in §9.2 giving a basis of \(V_j/V_{j+1}\). Put
\[
        E_s=\left\{\sum_{j,a} m_{j,a}v_{j,a}:
                    m_{j,a}\in\mathbb Z,\quad |m_{j,a}|\le s^j\right\}.
\]
This has at least \(c s^{p_T}\) points, since
\(\sum_j j\dim(V_j/V_{j+1})=p_T\). Each label \(z\in E_s\) is the translation part of a word \(W_z\) of signed length \(O(s)\) in \(\widehat G\), by (TF3), (TP2) and the finitely many basis vectors. Thus \(W_z1\) is a nonzero multiple of \(e_z\).

For each such label \(z\), and a large constant \(M\) to be fixed, realize a linear diagonal exponent \(\lambda_z\) with
\[
                   |\lambda_z-M P z|\le C_0
\]
at signed cost \(O_M(s)\). Indeed write \(P v_{j,a}\) as a real combination of finitely many actual pure diagonal covectors at weight \(j+1\) by (TF5). Multiply their coefficients by \(M m_{j,a}\) and round the coefficients to integers. The rounding error has a bound independent of \(M,s,z\). Take those integer powers of the corresponding elements \(A(0,b,c)\), using inverses for the sign and ignoring the final scalar factor. By (TP2) each power costs \(O_M(s)\). This produces the multiplier \(e^{\lambda_z(v)}\) up to a nonzero scalar. No rationality of any \(A_i\) has been assumed.

On \(v,z\in E_s\), the matrix \([e^{\lambda_z(v)}]\) is nonsingular for one fixed large \(M\). Scale row \(v\) by \(e^{-M v^TPv/2}\) and column \(z\) by \(e^{M z^TPz/2-\lambda_z(z)}\). The diagonal is one. The entry at \(v,z\) becomes
\[
      \exp\left(-\tfrac M2(v-z)^T P(v-z)
                      +(\lambda_z-MPz)\cdot(v-z)\right).
\]
The sum of all off-diagonal magnitudes in any row is bounded by
\(\sum_{0\ne w\in\mathbb Z^d}\exp(-c M|w|^2+C_0|w|)\), less than one for large \(M\). Hence every diagonal function on \(E_s\) can be interpolated by linear combinations at the indicated signed cost.

### 9.4. Repairing the two halves separately

The signed identities alone do not imply any hidden support bound. We give the positive lists explicitly in terms of TP. Normalize \(W_z\) so \(W_z1=e_z\), separating scalar factors from formal group elements. Write \(L_z\) for a signed-word sum interpolating the indicator at \(z\) on \(E_s\). The formal rows \(T_z=W_z^{-1}L_z\) give \(T_z W_w1=\mathbf1_{\{z=w\}}1\).

Use the common center \(U\) of §9.1 so that \(U W_w\) are actual positive-direction words times scalars. Its own group length is \(O(s)\). The sums \(T_z U^{-1}\) still have signed length \(O(s)\) per term. Use TP a second time with a new center \(V\), making \(V T_z U^{-1}\) positive-direction sums as well. Both centers have zero translation and \(V1=c_V 1\) with \(c_V>0\). Therefore
\[
                  (c_V^{-1}V T_z U^{-1})(U W_w)1
                            =\mathbf1_{\{z=w\}}1 .
\]
All unobservable inverses have disappeared within the **individual halves**, and each half has length \(O(s)\). The alternating argument in §4.1 with no exterior preparation proves (TF2). This completes TF.

The proof distinguishes two costs. The growing translation boxes can be tested even when the controls always advance. The extra linear-group exponent in TG required the possibility of returning remote starting frequencies. A singleton forward hyperbolic control can instead have finite hidden rank by T5. The forward lower bound here is specific to the virtually unipotent case.

## 10. Phase freedom, including affine shifts

The conclusion of TG still holds when (TG1) is replaced by
\[
          K_i e_v=e^{-Q_i(v)}\omega_i(v)e_{B_i v},
                    \qquad |\omega_i(v)|=1,                    \tag{TG7}
\]
provided each operator is a Markov kernel with a strictly positive continuous density. Thus \(\omega_i(0)=1\), \(\omega_i(-v)=\overline{\omega_i(v)}\). The hypothesis includes arbitrary deterministic torus translations, with \(\omega_i(v)=e^{i\theta_i\cdot v}\). It allows nonlinear phases as well. For example, take \(Q_i\) large enough that the sum of all the nonconstant Gaussian coefficients is below one. Then every such conjugate-symmetric choice gives a strictly positive kernel. The adjoints are included among the observed controls as in TG.

**Proof.** In the polynomial case \(D=K_1^*K_1\) has the original positive multiplier. Conjugating a positive diagonal list by \(W^*,W\) cancels all phases of \(W\) pointwise. Hence every pair in TG-A is still positive diagonal and has the asserted difference. TG-B is unchanged. Affine transport and the remote preparations use only nonvanishing amplitudes, since their phases can be removed at the single chosen input by a scalar normalization.

In the exponential case \(W_a\) for a difference shift \(a\) has the modulus in §5.1, now with arbitrary phase. Take \(U_a=\overline W_a W_a\), where the bar denotes **only** negating the marked unit shifts along the same control list. This diagonal list may have a phase, but \(U_a^*U_a\) has multiplier
\[
                   C_a e^{-4P(v)-4\langle v,a\rangle_P},
                         \qquad C_a>0 .
\]
Use the negatives of the difference indices to obtain the positive Gaussian interpolation in §7. This again yields an exponential family of exact selectors, without a restriction on the phases.

For the upper bounds the real Fourier action on each nonzero opposite pair becomes its Gaussian amplitude times a two-by-two orthogonal matrix between the two quadrature spaces. Include both quadrature labels on every dynamic edge. In (T31) sum \(c_{ab}A_a W_{ab}G_b\) over all entries of these blocks in place of the single entry per incoming index. Each transport identity (T28) works separately, the adjoint entries are transposed, and the incident counts and tail estimates change only by fixed factors. This proves the upper bounds in the polynomial and exponential cases. In T15 the deconvolution \(K_i H_a^{-1}\) for small \(a>0\) still has a strictly positive kernel. Its Fourier series converges uniformly back to the original kernel as \(a\downarrow0\) by Gaussian summability. The label blocks are still preserved and the directed construction applies. The lower bound for finite \(H\) with adjoints only uses \(K_1^*K_1\). This proves the extension.

For TF, which lacks the opposite controls, arbitrary deterministic translations can also be included. Lift the formal group in §9 to keep complex polynomial exponents, without reducing imaginary constants modulo \(2\pi\). The triangular representation adds their real and imaginary accumulators. The involution on a word with affine action \(h\) and exponent \(P\) now uses \(-h(-v)\) and \(\overline{P(-v)}\), so it still permutes the positive generating lists. Under conjugation the added linear phase of \(K_i\) contributes only an imaginary constant to (TF3). The covectors used there remain real. The group calculation, including the translated-ball clearing in TP, works upstairs before evaluating the exponents. At the end divide by a nonzero scalar instead of a positive one. This proves (TF2) for such shifts. No forward-only assertion for general nonlinear phases is made here.

## 11. Beyond Gaussians: a local quadratic difference suffices

There is further flexibility in the amplitude. Let the finite controls and their stationary adjoints act by
\[
       K_i e_v=c_i(v)e_{B_i v},\qquad
               0<|c_i(v)|\le C e^{-a|v|^2},
                                                                  \tag{TG8}
\]
where each is Markov with a strictly positive continuous kernel. Retain the alphabet and placement classes of TG. Suppose at least one amplitude has
\[
                 |c_i(v)|=\exp(-P(v))
\]
where \(P\) is a real even polynomial with strictly positive highest homogeneous part away from zero. The other controls can have arbitrary nonvanishing amplitudes subject to (TG8).

**Theorem TH.** The existence criterion and all dimension conclusions (TG2) hold for this class too. For polynomial growth the lower bound \(V(Cs)\ge |B_\Gamma(s)|\) still holds. For nonpolynomial growth the proof here gives \(V(Cm^2)\ge2^m\), sufficient to exclude every finite dimension. The stronger exponential-in-radius assertion of TG above is retained for (TG7). These new hypotheses are nonvacuous, for example \(P(v)=t|v|^4\) with \(t\) large enough that the constant Fourier term dominates all the others.

### 11.1. Constructing a positive quadratic form from a polynomial

Say that a function \(Q\) is available as a difference if two fixed diagonal padded lists with positive multipliers have ratio \(e^{-Q(v)}\) up to a scalar. Such differences are closed under integer combinations by multiplying and exchanging the lists. They are closed under precomposition with any attainable affine action \(h\) by placing the two lists between \(W_h^*\) and \(W_h\). This holds for arbitrary nonzero amplitudes because the attenuation cancels. Thus \(2P\), available from \(K_i^*K_i\) by comparison of successive positive powers, gives every integer translation difference of \(2P\) as well.

Let \(P_b\) denote the top homogeneous part of degree \(b\). If \(b=2\) it already gives a positive definite form. Otherwise take successive finite differences in coordinate directions of total order \(b-2\). The resulting polynomials have degree at most two, with quadratic part the corresponding derivative of \(2P_b\). Adding the reflection \(v\mapsto-v\) cancels the linear term and is available by reversing the finite-difference displacement signs, since \(P\) is even.

The real span of these quadratic forms contains a positive definite one. If it missed the open positive definite cone, separation in the symmetric matrices would give a nonzero positive semidefinite \(A\) orthogonal to the span in the trace pairing. Then \(\sum A_{ij}\partial_i\partial_j P_b=0\), because every derivative of order \(b-2\) of this homogeneous polynomial of degree \(b-2\) vanishes. Restricted to the range of \(A\) and after a linear change of coordinates this makes \(P_b\) a nonnegative harmonic function vanishing at the origin, contradicting strict positivity elsewhere on that subspace. Approximate the coefficients of a positive definite combination by rationals and clear denominators. This supplies a positive definite quadratic \(Q\) as an available difference up to an irrelevant constant.

In the polynomial-growth case start the induction in §2.2 with the two lists exhibiting \(Q\), each raised to \(m_0\). All subsequent differences in the argument are computed from these differences alone. The common attenuation of their underlying lists does not enter, and all constants can be normalized away. Sections 2–4 therefore prove the same growth and critical obstructions when \(H\) is infinite. In §5.2 the upper bounds use only the common Gaussian tail estimate, positivity of the kernels and finite propagation of Fourier labels, as in §10. The finite group case of the adjoint lower bound is treated next without assuming a Gaussian kernel is present.

### 11.2. A direct critical obstruction for commuting translation directions

In any adjoint realization, the isometry \(J\) of §4.1 still exists since every integer shift is a padded list with nonzero amplitude. Suppose sites are placed in exactly \(d\) dimensions with separation one. For \(m\ge1\) let \(F_m=[-m,m]^d\cap\mathbb Z^d\) and at each site write \(u(x)=((J e_v)(x))_{v\in F_m}\).

First obtain diagonal selectors for all labels in \(F_m\) at cost \(O(\sqrt m)\). The difference of the translates \(Q(v+a)-Q(v)\) gives \(2\langle v,a\rangle_Q\) up to a scalar. For each coordinate and each binary weight \(2^j\le m\), use \(a=2^{\lfloor j/2\rfloor}e_i\) and raise both underlying lists for \(Q\) to power \(2^{\lceil j/2\rceil}\) **before** conjugating them by the translation and forming the difference as in §2.2. This costs \(O(2^{j/2})\) and gives the corresponding linear digit. Use the fixed baseline containing both lists of each pair, switching the selected digits to realize either sign. The resulting family has common positive row factor and otherwise consists, up to column normalization, of the multipliers \(e^{2\langle v,a\rangle_Q}\) for \(a\in F_m\). The positive Gaussian determinant gives the desired selectors.

For any \(p\in F_m\), apply its selector and translate by \(-p\) at cost \(O(1+|p|)\), normalizing at \(p\). The resulting test returns the constant on that column and zero on all others. Intertwining and \(J1=1\) imply at **every** site \(x\)
\[
   \operatorname{span}\{u(y):|y-x|\le C(\sqrt m+l)\}
             \ \supset\ \operatorname{span}\{\mathbf e_p:p\in F_l\},
                    \qquad 1\le l\le m .                       \tag{TG9}
\]
Here \(\mathbf e_p\) denotes a coordinate row. This includes all sites of positive mass and uses actual spatial distances. In particular the ball at radius \(2Cm\) about a chosen site contains at least \((2m+1)^d\) sites.

For clarity we give the short exact packing argument. Increase \(C\ge1\). Call the sites in that ball \(Z\), and the sites in the concentric ball of radius \(4Cm\) the finite set \(Y\). Separation gives \(|Y|\le C_1 m^d\). Use nested translated grids of cubes with successive side ratios a large fixed integer \(B\), considering levels of side \(a\) with
\[
                     8C\sqrt m\le a\le m .
\]
At each level mark a cube if it contains a point of \(Z\) at distance at least \(a/4\) from its boundary. By (TG9) the span of the rows of \(Y\) in that cube contains a common coordinate space of dimension at least \(c_1 a^d\), using \(l=\lfloor a/(8C)\rfloor\). All required sites belong to \(Y\).

Translate the nested grids uniformly modulo the largest side, including the parent of the largest listed level. At any single level the expected number of interior points of \(Z\) qualifying for the mark is \(2^{-d}|Z|\). A cube contains at most \(C_2 a^d\) sites, so the expected marked cube count is at least \(c_2 m^d/a^d\). For \(Ba\le m\), the number of parents meeting \(Z\) is at most \(C_3 m^d/(Ba)^d\), by containment of \(Z\) in its spatial ball. Take \(B\) so large that this is below half the expected marked count.

In each parent the sum of child span dimensions minus the parent span dimension is nonnegative. If \(b\) children are marked, it is at least \((b-1)c_1a^d\) for \(b\ge1\), since all these children contain the same subspace. Summing and taking expectations gives loss at least \(c_3 m^d\) per listed scale with \(Ba\le m\). The sum over all scales telescopes and is at most \(|Y|\), whereas the number of scales grows unboundedly. This contradiction proves the critical exclusion \(n=d\). Smaller dimensions already fail (TG9). For finite \(H\) this proves the remaining adjoint lower bound.

### 11.3. Superpolynomial obstruction without polynomial path attenuations

If an expanding element occurs, keep the distinct binary labels from §5.1. A list translating by \(B^{rj}a\) has cost \(O(j)\), using one marked shift on the excursion. Precomposing the available \(Q\) with that action and subtracting \(Q\) supplies the linear exponent \(2\langle v,B^{rj}a\rangle_Q\) up to a constant, with no condition on the transition coefficients beyond nonvanishing. Use one such pair per digit, with both signs or the baseline as in §2.3. This costs \(O(m^2)\) in all and realizes the positive interpolation matrix \(e^{2\langle v,z\rangle_Q}\), up to positive row and column factors, on the binary label differences. The selector at zero followed in order of operator action after the difference shift gives (TG5) from the starting constant. Hence \(V(Cm^2)\ge2^m\) by §4.1. This completes TH.

## 12. The complete dimension list as the linear group varies

The fixed-control theorem gives more than a test for a supplied group. One can classify the possible finite minima over **all** finite families in dimension \(d\).

**Theorem TL.** Write \(D_d=\binom{d+2}{3}\). As the integral linear group in TG varies, the possible finite degrees \(p\), hence the possible finite microscopic-adjoint minima \(p+1\), are exactly as follows:
\[
\begin{array}{c|l}
 d & \text{all finite }p\\ \hline
 1 & 1\\
 2 & 2,\ 4\\
 3 & 3,\ 5,\ 6,\ 7,\ 8,\ 10\\
 4 & 4,\ 6,7,\ldots,18,\ 20\\
 d\ge5 & d,\ d+2,d+3,\ldots,D_d .
\end{array}                                                     \tag{TL1}
\]
Thus for four-dimensional tori the finite adjoint minima are **5, every integer from 7 through 19, and 21**. Neither 6 nor 20 is possible. The missing next-to-largest value in dimensions three and four reappears in all dimensions at least five. Each attainable degree has examples generated by upper unitriangular integral matrices, all at one and the same fixed heat width, with a fixed strictly positive embedding alphabet. For \(d\ge2\) the infinite alternative is attained as well, for example by a hyperbolic two-by-two block. The statement classifies this family of experiments, with all adjoints and generating quadratures, rather than all torus observations.

### 12.1. Rational Lie algebras and the formula for \(p\)

Pass to \(H_0\) as before. The simultaneous flag proof in §1.1 works over \(\mathbb Q\). In that basis let \(\mathfrak h\) be the rational span of the logarithms of its elements, contained in the strictly upper triangular algebra \(\mathfrak n_d\). Write \(\mathfrak h_j\) for its lower central Lie series. The group formula (TG3) becomes
\[
   p=p_H+p_T,\qquad
   p_H=\sum_{j\ge1}\dim\mathfrak h_j,\qquad
   p_T=\sum_{j\ge0}\dim\mathfrak h^{\,j}\mathbb Q^d .           \tag{TL2}
\]
Here \(\mathfrak h^{\,j}\mathbb Q^d\) is the span of all \(j\)-fold products applied to the vector space. It is the space \(V_{j+1}\) of (TF1) over the rationals. Indeed logarithms and deviations from the identity are polynomials in one another without constant term, and these product filtrations are descending.

Here are details for the passage to (TL2). Logarithms and exponentials in these nilpotent matrices are finite rational polynomials. The coefficient of \(mn\) in the logarithm of \([g^m,h^n]\) is \([\log g,\log h]\), and it lies in the span of its values at integers by interpolation. This proves bracket closure. The same argument inductively, with the finite Baker–Campbell–Hausdorff formula for the reverse inclusion, proves that the logarithms of the group lower central terms span exactly the corresponding Lie terms. Logarithm modulo the next Lie term is additive there. Its kernel modulo the next group term is torsion. Indeed if a logarithm lies in the next Lie term, after multiplying by an integer one can express it as an integral combination of logarithms of next-term group elements. Correcting that power by the inverse of the corresponding product leaves its logarithm one step deeper. Repeating and passing to further powers ends at the identity modulo the next group term, which is normal. Hence the ranks in (TG3) equal the dimensions of the graded Lie quotients.

For the affine group the Lie algebra is \(\mathfrak h\ltimes\mathbb Q^d\), since the translations span the entire vector space. Its \(j\)-th term is \(\mathfrak h_j\ltimes\mathfrak h^{\,j-1}\mathbb Q^d\), by the bracket formula and \(\mathfrak h_j\subset\operatorname{span}(\mathfrak h^{\,j})\). Summing graded dimensions with weights \(j\) telescopes to the sum of dimensions of the terms. This proves (TL2). Conversely every rational Lie subalgebra of \(\mathfrak n_d\) is obtained by exponentiating a rational basis after multiplication by a sufficiently divisible positive integer. All resulting matrices and their inverses are integral unitriangular, and the logarithm span is exactly the given algebra. Thus no rational example below needs irrational linear controls.

Write \(t_j=j(j+1)/2\), including \(t_0=0\). We have \(p_H\le D_{d-1}\) and \(p_T\le t_d\), by containment in the corresponding filtrations of \(\mathfrak n_d\). Equality in the second bound holds if the algebra contains a regular nilpotent matrix, meaning here a matrix with all first-superdiagonal entries nonzero. Its powers have ranks \(d-j\). The sum \(D_{d-1}+t_d=D_d\) is attained by \(\mathfrak n_d\). The zero algebra gives \(d\). Every nonzero algebra contributes at least one to \(p_H\) and at least one above \(d\) to \(p_T\), excluding \(d+1\).

### 12.2. The small dimensions

A subalgebra mapping onto the entire first superdiagonal must be all of \(\mathfrak n_d\). Indeed brackets of lifts of successive matrix units generate each higher layer modulo the still higher ones, so the dimension is full. In dimension three a proper subalgebra therefore has dimension at most two and is abelian, giving \(p\le8\). In dimension four the horizontal image of a proper subalgebra has dimension at most two. Its brackets on the second superdiagonal have rank at most one by exterior squaring. Thus the first three lower central dimensions are at most \(5,2,1\), so \(p_H\le8\) and \(p\le18\). This proves the extra exclusions at the top. The two-dimensional list is immediate.

For \(d=3\) the nonextreme examples in increasing order are the spans of
\[
       E_{12},\qquad (E_{12},E_{13}),\qquad
       E_{12}+E_{23},\qquad (E_{12}+E_{23},E_{13}),
\]
giving \(5,6,7,8\). In dimension four write \(a,b,c\) for \(E_{12},E_{23},E_{34}\), \(u,v,w\) for \(E_{13},E_{24},E_{14}\), and \(x=a+b+c\). The nonzero brackets of basic elements up to reversal are \([a,b]=u,[b,c]=v,[a,v]=[u,c]=w\). The following table gives the required examples by (TL2). Each row denotes a vector-space span.
\[
\begin{array}{c|l|c|c}
 p & \text{spanning list} & p_H & p_T\\\hline
 6&a&1&5\\
 7&a,u&2&5\\
 8&a,u,w&3&5\\
 9&u,v,w&3&6\\
10&b,u,v,w&4&6\\
11&x&1&10\\
12&x,w&2&10\\
13&x,u+v,w&3&10\\
14&x,u,w&4&10\\
15&x,u,v,w&5&10\\
16&b,c,u,v,w&7&9\\
17&a+c,b,u-v,w&7&10\\
18&a+c,b,u,v,w&8&10\\
20&a,b,c,u,v,w&10&10
\end{array}
\]
In particular the deficits from \(D_4=20\) attained by regular examples include \(0,2,3,5,6,7,8,9\).

### 12.3. Regular examples with small prescribed deficit

For every \(d\ge5\) and \(0\le k\le d-1\) there is a regular example of degree \(D_d-k\). Let \(L_j\) be the \(j\)-th superdiagonal and \(a_i=E_{i,i+1}\). Partition the first-superdiagonal positions \(1,\ldots,d-1\) into consecutive blocks. Take the subalgebra consisting of the span of each block sum, together with all of \(\bigoplus_{j\ge2}L_j\). It contains \(X=\sum_i a_i\), hence \(p_T=t_d\).

In the \(j\)-th lower central term all layers strictly above \(j\) occur fully, since \([X,L_i]=L_{i+1}\) by the surjectivity of successive finite differences on a finite list. For \(j\ge2\) its component in \(L_j\) is spanned precisely by matrix units \(E_{i,i+j}\) whose interval of first-layer positions \(i,\ldots,i+j-1\) meets at least two blocks. Internal intervals do not occur, since inside a single block the horizontal generators restrict to multiples of a single vector and nested brackets there vanish. At length two the boundary units are brackets of neighboring block sums. At larger lengths remove an endpoint leaving a shorter interval still crossing a boundary. The bracket with the omitted endpoint's block sum produces exactly the longer unit up to sign, since extension at the opposite end cannot use that same block. This proves the assertion by induction.

A block of length \(l\) therefore contributes deficit
\[
                   (l-1)+\sum_{j=2}^l(l-j+1)=t_l-1.
\]
Singletons cost zero. Blocks of lengths two and three cost two and five, respectively. Every even \(k\le d-1\) is attained by pairs, and every odd \(k\ge5\) in range by one triple and pairs using \(3+k-5\le d-1\) positions. For deficit three take one initial pair with all remaining blocks singletons, and omit \(E_{13}\) from the second layer of the algebra itself. That unit was already missing from its commutators. All layers from three on are generated by nested horizontal brackets, so the deficit increases from two to three.

For deficit one, impose equality of the first and fourth horizontal coefficients, leaving all other coefficients free. This is possible for \(d\ge5\). The horizontal brackets realize every second-layer unit independently: use the sum \(a_1+a_4\) against \(a_2,a_3\) and, if present, \(a_5\) for its incident edges. Other edges use their individual generators. Since \(X\) is present, all higher layers then occur fully at their correct weights. This supplies the remaining regular example.

### 12.4. Filling the intervals in every dimension

Embedding an algebra of size \(d-1\) in size \(d\) with an isolated extra coordinate increases \(p\) by one. A more flexible lift starts with a regular algebra \(\mathfrak h\) of size \(d-1\) in the lower-right block, adding the first-row space
\[
               R_j=\operatorname{span}\{E_{1i}:d-j+1\le i\le d\},
                   \qquad 0\le j\le d-1 .
\]
It is invariant under right multiplication by \(\mathfrak h\) and is abelian. In the \(l\)-th Lie term the added row space is \(R_j\mathfrak h^{\,l-1}\), of dimension \(\max(j-l+1,0)\) by triangularity and the regular element. Its total contribution to \(p_H\) is \(t_j\). For \(p_T\) the new coordinate contributes once at weight zero in the product filtration and once more at each positive product depth \(l\le j\). Indeed the possible new outputs are \(R_j\mathfrak h^{\,l-1}\mathbb Q^{d-1}\) on the first axis, as the old maps vanish there. Hence
\[
                         p_{\mathrm{new}}=p_{\mathrm{old}}+t_{j+1}.
                                                                  \tag{TL3}
\]

For \(d=5\), the isolated-coordinate lift and \(20+t_i-k\) with \(1\le i\le5\), \(k\in\{0,2,3,5,6,7,8,9\}\) from the four-dimensional regular examples cover \(5\) and every integer \(7,\ldots,35\) except \(31,34\). These two are regular deficits four and one from §12.3.

For \(d\ge6\) the isolated-coordinate lift covers \(d\) and all integers from \(d+2\) through \(D_{d-1}+1\) by induction. The regular examples in dimension \(d-1\) and (TL3) add all intervals
\[
         [D_{d-1}+t_i-(d-2),\ D_{d-1}+t_i]\cap\mathbb Z ,
                                  \qquad 1\le i\le d .
\]
Their upper endpoints differ successively by \(i+1\). Only the last gap can leave an uncovered integer, namely \(D_d-(d-1)\), which is supplied by §12.3 in dimension \(d\). This proves TL.

## 13. How many paired controls are necessary?

Count one linear generator and its available adjoint as one pair. The heat widths can remain equal. The use of a finite extension of a unipotent group matters for this question.

**Theorem TK.** For \(d\ge2\), the largest finite adjoint minimum \(D_d+1\) is attainable with \(k\ge1\) pairs if and only if
\[
                          d-1\le 1+(k-1)2^k .                   \tag{TK1}
\]
In dimension four **every** finite entry of TL is attainable with at most two pairs. The entries attainable with one pair are precisely \(5,7,8,9,12\). In particular two pairs already force \(21\), whereas one pair can force at most \(12\) when finite.

### 13.1. Counting the available sign characters

First suppose \(p=D_d\). In the triangular basis of §12 the unipotent Lie algebra must equal \(\mathfrak n_d\) since otherwise the term at weight one already loses dimension. The full group normalizes that algebra because \(H_0\) is normal. It preserves the standard flag given by images of the powers of \(\mathfrak n_d\), hence is upper triangular in this basis. Its diagonal values are real of modulus one, thus signs. The unipotent kernel has finite index. Write a triangular element as \(uD\) with \(D\) its diagonal and \(u\) unitriangular.

On first-superdiagonal coordinates the group operation is the affine law
\[
               (x,D)(y,E)=(x+D\cdot y,DE),
         \qquad (D\cdot y)_i=D_{ii}D_{i+1,i+1}y_i .
\]
The horizontal parts of the unipotent kernel must span all these coordinates. Each coordinate has a sign character \(\chi\) recording its sign under the \(k\) generating diagonal matrices. There are at most \(2^k\) such characters. The trivial-character block has dimension at most \(k\), by linear generation. On a nontrivial-character block one can eliminate the horizontal vector of one generator acting by minus one, by changing the affine origin in that block. The horizontal actions of the unipotent kernel are translations, unaffected by this change. The remaining generators span at most \(k-1\) directions there. Summing the bounds gives (TK1).

Conversely assign the \(d-1\) positions to sign characters with those capacities. The prescribed successive sign ratios for each generator can be realized by starting with sign one and successively multiplying by the ratios. The next lemma gives the required integral lifts.

**Sign realization lemma.** Let a rational nilpotent subalgebra \(\mathfrak h\subset\mathfrak n_d\) be preserved by \(k\) diagonal sign matrices \(D_j\). Suppose on \(\mathfrak h/[\mathfrak h,\mathfrak h]\) the multiplicities of their simultaneous sign characters are at most \(k\) for the trivial character and \(k-1\) otherwise. There are \(k\) integral generators of the form \(\exp(X_j)D_j\) with finite-index unipotent Lie algebra exactly \(\mathfrak h\).

For each nontrivial character choose one index \(j\) acting by minus one. Set the component of \(X_j\) in this quotient block to zero, and assign a basis of that block to available remaining generators. For the trivial block assign a basis using all generators as needed. Rational choices suffice by diagonalization of commuting involutions. Lift the \(X_j\) to \(\mathfrak h\), multiplying by one sufficiently divisible common integer to make all exponentials integral.

In the semidirect product of this abelianized algebra with the sign group, let \(W\) be the span of translations from the kernel of the sign homomorphism. It is invariant under the sign group, hence splits by characters, for instance by averaging with the character signs. If a block is not filled, take a nonzero linear functional on it vanishing on \(W\). Applied to the translations of all group elements it gives a scalar crossed homomorphism factoring through the finite group of signs. Its values satisfy \(b(DE)=b(D)+\chi(D)b(E)\). Averaging over \(E\) gives \(b(D)=(1-\chi(D))\bar b\). Thus it is zero on the trivial block, and on every nontrivial block it is zero because the chosen generator of sign minus one has zero translation there. This contradicts the spanning assignment.

The unipotent kernel logarithms therefore span a Lie algebra surjecting on the abelianization of \(\mathfrak h\). Such a subalgebra equals the full nilpotent algebra, since lifts of its abelian generators bracket to span each successive lower central quotient. A further finite-index restriction does not change the logarithm span, by taking positive powers. This proves the lemma and the converse in (TK1).

### 13.2. The four-dimensional list with only two pairs

Use the notation of §12.2. For a single generator the unipotent power has Jordan sizes partitioning four. The translation contribution is \(\sum t_s\) over the blocks and the linear contribution is zero or one according as that power is trivial or nontrivial. Thus the one-pair degrees are \(4,6,7,8,11\), all realized by the identity or the indicated Jordan types.

The other degrees reduce to the following elementary cases. For \(p=12,14,17\), the respective Lie algebras in §12.2 are generated by the two elements \((x,w),(x,u),(a+c,b)\), so two unipotent exponentials after clearing denominators suffice. For \(p=13\) use instead the Lie algebra generated by \(b,c+u\). Its bracket is \(v\), central in this algebra. The first and second product images on the vector space have dimensions three and two, and the third vanishes. This gives \(p_H=4,\ p_T=9\).

For \(p=9,10,15,16,18\) use the algebras of §12.2 and the sign realization lemma. Describe the two diagonal generators by assigning a sign character \(s_i\in\mathbb F_2^2\) to coordinate \(i\), so that \(E_{ij}\) has character \(s_i+s_j\). Put \(X=(1,0)\), \(Y=(0,1)\), and list the assignments and the resulting abelianized characters, with multiplicity:

\[
\begin{array}{c|c|c|c}
 p &(s_1,s_2,s_3,s_4)&
       \text{abelianized basis representatives} &\text{characters}\\\hline
 9 &(0,X,0,X)&u,v,w&0,0,X\\
10 &(0,X,0,Y)&b,u,v,w&X,0,X+Y,Y\\
15 &(0,X,0,X)&x,u,v&X,0,0\\
16 &(X,0,0,0)&b,c,u&0,0,X\\
18 &(0,X,X+Y,Y)&a+c,b,u&X,Y,X+Y
\end{array}
\]
Each assignment preserves the indicated algebra and has the required multiplicities. Finally \(p=20\) follows from (TK1). An explicit pair for that degree is
\[
     B_1=I+E_{12}+E_{34},\qquad
     B_2=(I+E_{23})\operatorname{diag}(1,1,1,-1).
\]
Indeed \(B_1,B_2 B_1 B_2^{-1},B_2^2\) have pure unipotent first-layer projections \(a+c,a-c,2b\), spanning the full layer. This completes TK.

## 14. Sharp extremum for any number of simultaneously unipotent generators

When all the generators themselves are simultaneously unipotent, rather than just having a unipotent finite-index subgroup, there is an exact formula for the largest possible finite degree at **every** pair \((d,k)\). Allow \(k\ge1\) pairs of controls. Let \(l_j(k)\) be the dimension of the space of all degree-\(j\) bracket words on \(k\) letters, expanded in the free associative algebra over \(\mathbb Q\) using \([A,B]=AB-BA\). This finite rank definition suffices to evaluate the formula.

**Theorem TW.** Under simultaneous unipotence, the largest finite degree and the largest microscopic-adjoint minimum are respectively \(P(d,k)\) and \(P(d,k)+1\), where
\[
               P(d,k)=t_d+\sum_{j=1}^{d-1}
                            j\min\{d-j,l_j(k)\}.               \tag{TW1}
\]
For example two simultaneously unipotent linear generators in dimension four attain at most \(p=17\), since the first three free ranks are \(2,1,2\). Section 13 gives \(p=20\) with two generators when a finite sign extension is allowed. For every fixed \(k\ge2\),
\[
         D_d-P(d,k)=\tfrac12d(\log_k d)^2
                          +O_k(d\log d\log\log d).                \tag{TW2}
\]
Consequently even two fixed unipotent linear generators, together with the two adjoint controls, permit a minimum asymptotic to the absolute maximum \(d^3/6\).

**Upper bound.** The algebra \(\mathfrak h\) is generated as a Lie algebra by the logarithms of the \(k\) generators, by the logarithm argument of §12.1. Its \(i\)-th lower central term is spanned by bracket words of length at least \(i\) in those logarithms. A bracket of length \(j\) belongs to the sum of superdiagonals of index at least \(j\). For \(j\ge2\) the sequence \(l_j(k)\) is nondecreasing. Indeed bracketing with the first generator \(X\) is injective on these homogeneous Lie spaces. A homogeneous associative polynomial commuting with \(X\) is a multiple of \(X^j\), by comparing monomials in \(XP=PX\) and removing successive initial \(X\)'s. A bracket polynomial of degree at least two has zero coefficient at \(X^j\).

Assume \(k\ge2\). The first index \(m\) at which \(l_m(k)\ge d-m\) therefore begins an entire tail of saturated layers. If \(m=1\) note also \(l_2(k)=k(k-1)/2\ge d-2\) when \(k\ge d-1\). Take \(m=d\) if the tail is empty. For \(i<m\) the dimension of \(\mathfrak h_i\) is at most
\[
                     \sum_{j=i}^{m-1}l_j(k)+\sum_{j=m}^{d-1}(d-j)
\]
by counting short bracket words and bounding the deeper span by all the remaining superdiagonals. For \(i\ge m\) the bound is just \(\sum_{j=i}^{d-1}(d-j)\). Summing proves the upper bound of (TW1) since \(p_T\le t_d\). For \(k=1\) the algebra has dimension at most one and the formula follows directly, including \(d=1\).

**Simultaneously attaining every layer.** Use matrices supported entirely on the first superdiagonal. Choose an integer \(R>k\) and put
\[
              X_b=\sum_{i=1}^{d-1} z^{b R^i}E_{i,i+1},
                              \qquad b=0,\ldots,k-1 ,
\]
for a single sufficiently large positive integer \(z\). In particular \(X_0\) is regular, giving \(p_T=t_d\). For any associative word \(b_0\cdots b_{j-1}\) of length \(j\), its evaluation on those matrices is supported on the \(j\)-th layer and its \((i,i+j)\) entry equals
\[
                      z^{\, R^i\sum_{a=0}^{j-1} b_a R^a}.
\]
The integer in the sum identifies the word at that length. Row-reduce a basis of bracket polynomials of degree \(j\) in descending order of these integers, obtaining distinct leading integers. Choose \(\min(d-j,l_j(k))\) of the resulting polynomials and the same number of distinct row positions \(i\). The determinant of their evaluation matrix is a nonzero polynomial in \(z\). Its unique top term matches the ordered leading integers with the ordered powers \(R^i\), by the strict rearrangement inequality, and every leading coefficient is nonzero. Since only finitely many layers are used, a single integer \(z\) works for all. Each homogeneous bracket layer therefore has exactly the rank in (TW1). These layers are in direct sum, and the \(i\)-th lower central space consists precisely of those at levels at least \(i\). Exponentiate sufficiently divisible multiples of the matrices as in §12.1. This proves attainment by \(k\) integral unipotent matrices.

**Asymptotic deficit.** We use
\[
               (k^j-C_k k^{j/2})/j\ \le l_j(k)\le k^j .
\]
For the lower estimate, discard the at most \(\sum_{l=1}^{\lfloor j/2\rfloor}k^l\) words that are powers of shorter words and take the lexicographically least rotation in each remaining cyclic class of size \(j\). Such a word \(w\) is strictly smaller than each proper nonempty suffix \(v\). Indeed for \(w=uv\) one has \(w<vu\). If \(v\) were a prefix, writing \(w=vr\) would give \(r<u\) at equal lengths and hence the smaller rotation \(rv<uv\). Otherwise the comparison with \(vu\) already gives \(w<v\).

Any word strictly smaller than each proper nonempty suffix occurs as the first associative monomial of a bracket polynomial. For length greater than one choose its least proper nonempty suffix \(v\) and write \(w=uv\). The suffix \(v\) has the same property. For any proper nonempty suffix \(t\) of \(u\), \(uv<tv\). If \(u=tr\) this would imply \(rv<v\), contradicting the minimality of \(v\). Thus \(u<t\), proving the property for \(u\) too. Inductively bracket the polynomials of \(u,v\) in that order. Their first words give \(uv<vu\), so the first monomial is \(w\). Distinct first monomials prove independence and the bound.

Writing \(J=\lfloor\log_k d\rfloor\), the deficit is bounded below by \(\sum_{j=1}^J j(d-j-k^j)=dJ(J+1)/2-O_k(J^3+Jk^J)\). The lower estimate on the free ranks ensures saturation by \(J+\lceil\log_k(J+1)\rceil+C_k'\). Up to that index bound each deficit before weighting by \(d\). The resulting bounds prove (TW2).

## 15. Recovering the affine group from the table with no supplied pairing or Fourier coordinates

The group in TG can be reconstructed from stationary words alone in the stated torus class. In particular the growth degree and the dimension list can be applied without supplying a Fourier chart, numerical smearing parameters, coefficients of the measured quadratures, or even a list of which controls are adjoints.

**Theorem TR.** Suppose a table indexed by a finite set of abstract controls and a finite probability alphabet has a realization by (TG8), with fixed finite trigonometric likelihoods spanning the coordinate quadratures and with the stationary adjoints included as controls. The table uniquely determines the adjoint involution after duplicate controls are identified. It determines an abstract free abelian group \(\mathcal L\) of rank \(d\), each linear action \(B_i\) on this group, its modulus function \(|c_i|\) and the emission functions on its marked torus, up to the common angular origin and integral basis choice. Thus \(\mathcal L\rtimes\langle B_i\rangle\) and the placement degrees above are intrinsic within this class. The result holds more generally for nonvanishing coefficients tending to zero off finite sets and a separating finite trigonometric tuple, provided the padded columns are dense.

### 15.1. The adjoint pairing is testable

Use all formal padded lists, including an empty list giving \(1\). Two controls are duplicates exactly when exchanging them at any one slot in all scalar words leaves all entries unchanged. Necessity is immediate, and sufficiency follows by testing the operator difference between arbitrary left and right padded columns, both dense because the true adjoints occur. In the stated generating experiment density follows by repeated coordinate shifts and a padding step \(K_i^*K_i\), with no assumption that these combinations are initially known.

After taking the quotient of duplicates, try all involutions \(\sigma\) of the finite control set. Reverse a first padded list, conjugating letter coefficients and replacing its controls by \(\sigma\), concatenate it with the second and evaluate from the table, summing over blanks as needed. Require all finite resulting Gram forms to be Hermitian positive semidefinite. The actual pairing \(\tau\) passes.

For a passing \(\sigma\), let \(\rho=\tau\circ\sigma\). On actual columns write \(J(U1)=(\rho U)1\), meaning that only the controls of \(U\) are replaced by \(\rho\). The trial form on lists is precisely \(\langle J(U1),V1\rangle\), also for linear combinations. If \(U1=0\), its trial square norm vanishes, so its trial pairing with every \(V\) vanishes. Density proves \(J(U1)=0\), making this map well defined. It is symmetric and positive on the algebraic span. The permutation has finite order, so every orbit of a vector under \(J\) spans a finite-dimensional invariant space, on which a positive symmetric operator of finite order is the identity. No boundedness of \(J\) was needed. Prepending a control now gives \(K_{\rho(i)}=K_i\) on the dense span, so the removal of duplicates forces \(\rho=1\). The true pairing is unique.

### 15.2. Coalescing emissions and recovering the compact space

With the recovered involution use \(D=K_{\sigma(i)}K_i\) for any one index. This has positive multipliers \(|c_i(v)|^2\) and is injective. Products of observations at coincident times are computable by inserting \(I-(I-D)^m\) between the corresponding marks. This polynomial has zero constant term, hence is a signed combination of measured positive-gap lists. It converges strongly to the identity and is bounded by one, so simultaneous coalescences in each fixed word converge by telescoping. This step is performed in the observed table. It makes no semigroup assumption on the hidden model.

The joint moments so obtained determine the probability distribution \(\mu\) of the likelihood tuple on the compact probability simplex, and the joint distribution of that tuple at the ends of each single control. Use \(Z=\operatorname{supp}\mu\) with the coordinate marks. The two-point distributions determine the bounded operators \(K_i\) on \(L^2(Z,\mu)\) by testing their bilinear forms against continuous functions. In an actual model the tuple is a continuous injection onto \(Z\) because it spans all generating quadratures. That injection is a homeomorphism by compactness, with probability volume carried to \(\mu\). Thus these are the full operators.

### 15.3. Intrinsic frequency lattice

Take the continuous functions of modulus one on \(Z\) that are eigenfunctions of \(D\) at a positive eigenvalue. Identify functions differing by a constant phase. In a genuine torus model the resulting set consists **exactly** of character classes. Every eigenspace at a positive eigenvalue is supported on finitely many characters by the decay assumption. A finite trigonometric polynomial of constant modulus has just one nonzero coefficient. Indeed if it has at least two, choose a linear functional separating its finite frequency set. The extreme frequency difference in its squared modulus comes from just the two unique extremes, with nonzero coefficient. This contradicts constancy.

Consequently these classes form \(\mathcal L\) under pointwise multiplication. On each class \(K_i\) gives a nonzero multiple of another class, defining the intrinsic automorphism \(B_i\). The norm of the image is \(|c_i(v)|\), independent of the phase representative. In the Gaussian case polarization of \(-\log |c_i(v)|\) recovers the quadratic form without any spectral simplicity. A basis of \(\mathcal L\) and one representative for each basis element identify the joint torus coordinates. Changing representatives translates the angular origin and changing basis is an integral linear coordinate change. This proves TR.

### 15.4. An exact recognition test for the fixed Gaussian class

For completeness these calculations can be used even without the initial realization promise. Remove duplicate controls as above and require a passing involution. Carry out the coalescence tests, requiring the compact probability tuple law and the two-point laws to exist with the stated moments and marginals. Construct their Markov contractions and require the tested adjoint equalities and agreement of the original table with all stationary words of these contractions and coordinate marks. Form the modulus-one classes for \(D\) by the rule in §15.3. Require that these functions separate \(Z\), that their classes are closed under multiplication and inverse and form a free abelian group of rank \(d\), and that distinct classes are orthogonal. Require the coordinate marks to have finite support in their span and to span the real quadratures of some basis. Finally require that each observed operator sends a representative of each class to a nonzero scalar multiple of a class by a group automorphism.

For (TG1) require that one simultaneous choice of phases on the basis, extended multiplicatively to all classes, makes the operator coefficients positive real, with negative logarithms positive definite quadratic forms. For (TG7) require only the modulus version of that condition together with strictly positive kernels. The latter condition is an explicit check on the uniformly convergent Fourier series. The same coordinate tests with (TG8) and its polynomial hypothesis work for TH.

To verify sufficiency, evaluate the chosen basis functions on \(Z\). The image in the \(d\)-torus separates points by generation and the separation check. Its probability is Haar, since orthogonality to the constant makes every nontrivial character integral zero, and trigonometric polynomials are dense. Compactness and full support give surjectivity, so this is a homeomorphism of measured marked spaces. The operator requirements now identify the torus model on all characters and hence on the full space. The checked table equality proves the claim. Necessity was proved above. This is an infinite recognition test with no prespecified pairing or correspondence. It does not assert uniqueness among arbitrary smooth dynamics outside this class.
