# An unmarked metric fiber reveals a second dimension inside it

Work in the weak cosine window of [the fixed-chart theorem](fixed-chart.md), with positive geometric pressure \(P(\phi)>0\). Write \(b\) for the heat multiplier near \(1/2\), \(e=\epsilon^2>0\) for the strength parameter, and \(\nu\) for the stationary sign law of normalized log potential \(\psi\). Use the usual one-sided binary shift, newest digit first. On its address space put the **rank ultrametric**
\[
                 d(z,z')=\nu[z\wedge z']\quad(z\ne z'),           \tag{UM1}
\]
where the right side is the length of the smallest common cylinder in stationary rank. The measure on a fiber is not supplied. This is the diameter of a common rank cell, distinct from the ordinary distance between the two ranks.

Fix any normalized chart \(T_q\). Retain only the unmarked metric space
\[
                        E_y=T_q^{-1}(y)
\]
with distance (UM1). The initial chart, level, ambient code tree, sign names, all measures, the shift and even an overall distance multiplier can be forgotten. The metric uses stationary cylinder lengths in the experimental rule. It need not be accompanied by the probabilities of either child of a visible cylinder. Long single-child stretches in the fiber are invisible.

For an arbitrary compact metric space \(E\) define a subset \(\mathcal R(E)\subset (0,1)^2\) as follows. Take five, possibly repeated, points \(z_1,\ldots,z_5\) of \(E\). Put \(D=\operatorname{diam}\{z_1,\ldots,z_5\}>0\). Use the pair of ratios
\[
                    \left(\frac{d(z_1,z_2)}D,
                          \frac{d(z_3,z_4)}D\right).
\]
Keep all limit points in the open square along configurations with \(D\to0\). The following result uses just two ordinary Hausdorff dimensions.

**Theorem UM.** At length-almost every \(y\) of the support of each prescribed chart,
\[
 \begin{split}
  \dim_H E_y&=s,               & P(\phi+s\psi)&=0,\\
  \dim_H\mathcal R(E_y)&=1+t, & P(\phi+t\xi)&=0 ,
 \end{split}                                                       \tag{UM2}
\]
where \(\xi\) is the second log contraction of predictive states. The pair \((s,t)\) determines \(b,\epsilon\) and hence the full stationary sign law, its entropy and its dynamics up to global symbol convention. No testing perturbations are required. The same pair is obtainable on every nonempty relatively open part of a single typical fiber, including from an unmarked germ. The results persist after an unknown positive global distance multiplier, and more generally a continuous positive local similarity factor with asymptotically vanishing relative error.

Sections 5–6 remove an unknown power of the same distance and, generically, identify the individual addresses. Section 7 gives a distortion counterexample.

The first equality of (UM2) is the support version of [the single-fiber formula](review-multifractal.md) for cost \(-\psi\), since the metric scales are comparable by Gibbs bounds. The second arises because a finite descendant ratio evaluates a linear functional of the **past predictive state**. Two suitably chosen descendants see both leading directions. The proof does not label these descendants in the observed space.

## 1. Dual states, flags and two measurements

Use the real Hilbert space of the orthonormal cosine basis \(e_0=1,e_1,e_2,\ldots\), with heat diagonal \(K_{jj}=b^{j^2}\). Write \(f=\sqrt2\cos\), acting by multiplication. The letter and its dual are
\[
        M_s=K(1+s\epsilon f),\qquad
        L_s=(1+s\epsilon f)K,                    \qquad s\in\{-,+\}.
\]
Products use the displayed word order. For a finite or infinite word \(p\), write
\[
        X(p)=\frac{M_p e_0}{\langle e_0,M_pe_0\rangle}
             =e_0+\epsilon v(p),\qquad
        Y(p)=\frac{L_p e_0}{\langle e_0,L_pe_0\rangle}.
\]
Infinite products here and in the exterior powers mean limits after normalization. One has \(X=KY\) by intertwining, with \(v\) the scaled predicted state of [January D3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). If \(w\) is a finite word and \(\bar w\) its reversal, then for every finite \(a\)
\[
     \frac{\nu[wa]}{\nu[w]}
           =\nu[a]\langle Y(\bar w),X(a)\rangle .                 \tag{UM3}
\]
This is immediate from \(\nu[w]=2^{-|w|}\langle e_0,M_w e_0\rangle\). The left side is observable whenever both words are genuine branch nodes in the recorded fiber.

We need the leading two directions of the possible variations of \(Y\). Let \(F_i(p)\) for \(i=1,2,3\) be the limit of the planes spanned by the images of \(e_0,\ldots,e_{i-1}\) under the dual product, so \(F_1\) is the line of \(Y\). The planes form a nested flag and are graphs of norm \(O(\epsilon)\) over the indicated coordinate spaces. Indeed in the normalized exterior powers the unperturbed leading entries are \(1,b,b^5\), the transverse ratios at most \(b,b^3,b^5\), respectively. The \(O(\epsilon)\) operator perturbations preserve small cones and contract each normalized action uniformly there, as in [B1](bridges.md). Define \(h_1=e_1+u_p\) to be the vector of \(F_2\) with coefficients zero and one at indices zero and one. Define \(h_2=e_2+c_p\) similarly in \(F_3\) with first three coefficients \((0,0,1)\). Then
\[
   F_3(p)\cap e_0^\perp=\operatorname{span}(h_1(p),h_2(p)),\qquad
                         \|c_p\|\le2\epsilon .                    \tag{UM4}
\]
To see the last bound, apply \(L_{p_1}\) to the normalized third vector for the suffix. On indices \(\ge3\) the old remainder contracts by at most \(b^9(1+C\epsilon)\) before normalization, while the new contribution from \(e_2\) has norm \(\epsilon b^4/\sqrt2\). Correcting the two lower indices costs \(O(\epsilon^2)\) on the transverse coordinates by the graph bounds, and the normalization divisor is \(b^4+O(\epsilon)\). Taking the supremum gives the claimed estimate for small strength since \(b^5<1/2\).

**Secants.** On every sufficiently long common-prefix cylinder,
\[
              \|Y(p)-Y(p')\|\asymp\|X(p)-X(p')\|.
                                                                    \tag{UM5}
\]
Furthermore the normalized differences on arbitrarily small cylinders about a fixed infinite \(p_0\) approach the plane \(F_3(p_0)\cap e_0^\perp\), uniformly for all distinct pairs there. For the proof take the common prefix \(w\) of length \(n\). The distance of either normalized dual state from \(F_3(w)\) is at most \(C(b^9+O(\epsilon))^n\). Wedge its unnormalized numerator with the leading three images, bounding the numerator by the fourth exterior norm \((b^{14}+O(\epsilon))^n\). The three-volume in the denominator is at least \((b^5-O(\epsilon))^n\), by the cone estimate, and scalar normalization is at least a constant times \((1-O(\epsilon))^n\). On the other hand the norm of the difference of the dual states dominates that of the forward states since \(X=KY\). By (D3) of the cited January note the latter is at least \(c_\epsilon (b^4-O(\epsilon))^n\) for \(n\ge1\). Hence the angular error tends to zero. The difference has zero constant coefficient, so the limiting plane can be intersected with \(e_0^\perp\) by the uniform graph bound. On that plane \(K\) is bounded below by its first two nonconstant coordinates up to fixed constants. This gives (UM5).

In particular every nonempty sufficiently small dual cylinder has dimension \(1+t\) in its Hilbert norm. Indeed the [all-parameter predictive dimension theorem, §1 item 3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) gives the dimension of the whole forward state set. Each prefix action is bi-Lipschitz on the two first-sign pieces at fixed prefix length. One way to see the lower bound is to use (D3) before and after the prefix. The initial scalar comparison is made in the reversed prefix chart, and the final one in the empty chart, so these differences change by its fixed positive width factor. Second widths also change by a fixed factor up to distortion. Thus the image of every cylinder contains the image of a first-sign set of maximal dimension under a bi-Lipschitz restriction. Use (UM5) on small cylinders.

## 2. Why actual split words give two independent evaluations

A word is a split in a fiber when both immediate child cylinders meet the fiber. Fix an infinite past \(p\). The corrected chart of [January §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md) and [the chart calculation in §8](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/interior.md) has the form
\[
      G_p(v)=\frac{\langle h_1(p),v\rangle}{1+\beta_p(v)},\qquad
                 \|\beta_p\|=O(\epsilon^3).
\]
Here \(v\) is in the nonconstant modes. Indeed the two chart rows are the limits of \(L_p e_0,L_p e_1\) after normalization and elimination. Eliminating the constant coordinate of the numerator and normalizing its first entry produces exactly the vector \(h_1\) above. The denominator correction is the same row operation as in January. The corrected chart is a one-to-one change from the normalized scalar \(T_p\).

Suppose \(z,z'\) are distinct codes of the **same first sign** giving the same reading in this chart, with nonzero corrected value. The two linear evaluations against \(X(z),X(z')\) are independent on the plane in (UM4). Indeed after division by \(\epsilon(1+\beta_p(v))\), both rows of their two-by-two matrix have first component the same nonzero value \(G_p(v)\). Their second components are different. To see this, put \(H=v(z)-v(z')\), \(L=\|(H_1,H_2)\|\). By [January (C25)](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical.md) and (D3)–(D4),
\[
    L>0,\qquad \epsilon\|H_{\ge3}\|\le L/4,\qquad
             |H_1|\le C\epsilon L,\quad |H_2|\ge(1-C\epsilon^2)L .
\]
Thus \(|\langle h_2,H\rangle|\ge(1/2-C\epsilon^2)L\) by (UM4), and variation of the denominator changes the comparison by only \(O(\epsilon^2)L\). This proves independence. It is important that the first chart value is nonzero, but no uniform distance from zero is required.

Take sufficiently long prefixes \(a,a'\) of \(z,z'\). The linear evaluations against \(X(a),X(a')\) are still independent on the plane by convergence. Thus, for some cylinder \(U\) about \(p\), the map from dual states on \(U\) to
\[
      \big(\nu[a]\langle Y(p'),X(a)\rangle,\
                   \nu[a']\langle Y(p'),X(a')\rangle\big),
                            \qquad p'\in U                         \tag{UM6}
\]
is bi-Lipschitz in the Hilbert metric by the uniform secant estimate of §1. The positive scale factors need not be known.

We can arrange that the root and both prefixes are actual splits on a positive-length set of readings in every chart near \(p\). Here are the details, which also ensure that a single externally fixed chart will see these configurations.

Use the geometric equilibrium \(\gamma=\mu_{S\phi}\), where \(P(S\phi)=0\), \(S>1\). It has full support and entropy excess \(h_\gamma+\gamma(\phi)>0\). For each fixed chart its projection is equivalent to length on the support, with a uniform \(L^2\) bound by [FC1](fixed-chart.md). Almost every conditional measure is nonatomic by [FC8](fixed-chart.md). This applies also with the conditional input law given any typical infinite history, by uniform Gibbs comparison. The conditional entropy of the next sign given the past and the scalar equals the positive excess by [the all-parameter theorem, item 2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). Hence for some infinite past \(p\) there is positive length of readings where both first children have positive conditional probability.

Choose such a reading with nonzero corrected value and a nonatomic conditional measure, also a length-density point of **each** cylinder image containing it. The latter costs only countably many null sets. On one first-sign piece choose two distinct points of the conditional support. Every such point has arbitrarily long prefixes at which both children meet the fiber, since otherwise the point would be isolated in the support. Use such incomparable split prefixes \(a,a'\) in the preceding independence argument. The six cylinder images corresponding to
\[
                        +,-,\quad a+,a-,\quad a'+,a'-
\]
have intersection of positive length by the density-point choice. Denote this intersection in chart \(p'\) by \(J(p')\).

**Continuity in length.** As two charts approach one another by agreement on longer and longer prefixes, each fixed cylinder image varies continuously in symmetric-difference length. In fact the full projected densities of \(\gamma\) vary in \(L^1\), by uniform positive Sobolev regularity, weak convergence and compact support in FC1. The support of a fixed cylinder is the affine image of the residual support under its known normalized restriction. Its normalized conditional law is uniformly comparable with the corresponding rescaled full projection by Gibbs bounds. For the full supports the length of a difference tends to zero by [I8](interior.md) and \(L^1\) convergence, since the other law vanishes on that difference. For a fixed cylinder use the affine formula and continuity of translation and dilation in \(L^1\) for its indicator. These conclusions are uniform for common prefixes of length tending to infinity by compactness of the family of finite and infinite histories. They apply to \(J\) by finite intersection. Shrink \(U\) to ensure \(|J(p')|\) is bounded below uniformly there.

## 3. Observing the configurations in a single unmarked fiber

Take a two-sided stationary trajectory with law the natural extension of \(\gamma\), let \(z\) be its future from zero, and write \(p_n,z_n\) for the reversed past and forward tail at time \(n\). For any smaller nonempty cylinder \(U'\subset U\), the event
\[
                  p_n\in U',\qquad T_{p_n}(z_n)\in J(p_n)         \tag{UM7}
\]
has positive probability. Indeed the past has full support and the conditional future law is comparable to \(\gamma\). By ergodicity the event has positive limiting frequency almost surely.

Now fix the actual prescribed chart \(q\). Write \(w=z|_n\), let \(q_n=\bar w q\). The charts \(q_n,p_n\) share \(n\) digits. The probability of disagreement between the two membership tests
\[
                T_{p_n}(z_n)\in J(p_n),\qquad T_{q_n}(z_n)\in J(q_n)
\]
tends to zero. The outputs are uniformly close, but that fact alone would not suffice for a possibly nowhere dense intersection. Conditional on the past, both output laws have uniformly bounded \(L^2\) norms. The indicators \(1_{J(p)}\) form a compact family in \(L^1\) by §2, so can be approximated uniformly there by a finite collection of continuous functions with values in \([0,1]\). For close charts use the same approximant, convert the \(L^1\) errors to \(L^2\) errors by boundedness, and use ordinary uniform continuity on the finite list.

Consequently the expected fraction of disagreements up to depth \(N\) tends to zero. Choose a deterministic subsequence on which these expectations are summable. Almost surely the fraction tends to zero on that subsequence, while (UM7) retains its positive frequency. Thus the finite-history versions of (UM7) occur at arbitrarily large depths. Intersect over countably many \(U'\). Only the future \(z\) is needed for the resulting assertion: the actual chart has the required splits after arbitrarily long words \(w\) whose reversals approach every point of \(U\). The affine restriction formula shows all three splits occur inside the exact same fiber \(E_y\), \(y=T_q(z)\). This transfers to length-almost every \(y\) by equivalence of the projection. Equivalently the countable occurrence events for \(y\) are measurable unions and intersections of finite cylinder images.

At those occurrences, take a point in the opposite first child and two points splitting at each of \(wa,wa'\). Their total diameter is \(\nu[w]\) and the two smaller distances are \(\nu[wa],\nu[wa']\). Hence \(\mathcal R(E_y)\) contains the entire image (UM6) by taking limits in (UM3). This proves the lower bound \(1+t\) and uses just **five** points.

Conversely any configuration contributing to a limit in the open square has a common prefix \(w\) of length tending to infinity and its smaller distances are given by two extensions \(wa,wa'\). Since both ratio limits are positive, the lengths of these extensions beyond \(w\) stay bounded, by uniform exponential decay of conditional probabilities. Pass to constant \(a,a'\) and a convergent reversed history subsequence. The limit has precisely the form (UM6). The countable union of all such images has dimension at most \(1+t\) by §1 and linearity. This proves (UM2).

The proof takes place at arbitrarily small scales. In fact the property for all subcylinders of the observed fiber holds on one full-measure set. Apply the same proof for each chart reached by a finite prefix and pull back its null set by the corresponding invertible affine restriction. An additional fixed prefix changes the rank metric by bounded factors, and leaves the limiting descendant ratios unchanged because its reversal only appends a remote suffix to the growing histories. Every nonempty relatively open subset contains a fiber cylinder. Monotonicity and the two bounds give the same dimensions on that subset. If distances are multiplied locally by a continuous positive factor with uniform relative error tending to zero on small pairs, the dimensions of the fiber and the actual limiting ratio set are unchanged: all distances in a shrinking configuration have a common factor up to relative \(o(1)\). The conclusion is local on compact neighborhoods as well.

## 4. Why the two dimensions separate the parameters

Write \(L=\log 2\), \(A=P(\phi)\). Use the analytic exterior-minor potentials \(\varphi_i\) of [the variable-scale inverse](review-fiber.md), so that up to coboundaries
\[
  \psi=\varphi_1-L,\qquad
  \phi=\varphi_2-2\varphi_1,\qquad
  \xi=\varphi_3-\varphi_2-\varphi_1.
\]
The analytic calculation is local in an open neighborhood of \((b,e)=(1/2,0)\), before restricting to the physical window. The normalized exterior actions preserve the small projective balls uniformly on a complex neighborhood, giving analytic Hölder potentials by contraction. Conjugation by the diagonal signs \((-1)^j\) changes \(\epsilon\) to \(-\epsilon\) and preserves the leading normalized coefficients, so the potentials are analytic in \(e\).

For the fair Bernoulli law the means of \(\varphi_1,\varphi_2,\varphi_3\) to first order in \(e\) are respectively
\[
                         0,\quad \log b-e,\quad 5\log b-3e/2 .
\]
Indeed the leading diagonal minors of the individual letters are \(1,b(1-e),b^5(1-3e/2)\): the first two off-diagonal entries of the multiplication matrix for \(f\) are \(1,1/\sqrt2\). At order \(\epsilon^2\) the only extra term in the log normalizer pairs the off-diagonal first-order change with the first-order variation of the normalized tail. Its mean vanishes because the initial sign is independent and centered. This computation also follows with the symmetric matrices by diagonal similarity on the leading minors.

At \(e=0\) all the potentials are constant. Thus \(A=\log(2b)-e+O(e^2)\) by the pressure derivative at the fair law. Factor the two analytic pressure equations in (UM2) as
\[
              A=sH,\qquad A=tJ ,
\]
where \(H\) is the average of \(-\int\psi\) over the equilibrium laws for \(\phi+\theta s\psi\), \(0\le\theta\le1\), and \(J\) is the average of \(-\int\xi\) for \(\phi+\theta t\xi\). Both are analytic and positive here by the implicit function theorem. Their expansions are
\[
               H=L+O(e^2),\qquad J=-4\log b+e/2+O(e^2).
\]
All first-order changes of the integrating probability act on constants at \(e=0\), hence contribute zero. The ratio \(s/t=J/H\) therefore extends analytically through the common zero-pressure locus. At the central point the two rows of the Jacobian of \((s,s/t)\) with respect to \((b,e)\) are
\[
                         (2/L,-1/L),\qquad (-8/L,1/(2L)).
\]
Its determinant is \(-7/L^2\), so this pair is injective throughout a sufficiently small window. Positive pressure gives \(s,t>0\) and positive strength selects \(\epsilon=\sqrt e\). Substitution in the original sign updates determines the stationary law. No entropy-excess assumption on the actual sign process was used. This proves UM.

The second dimension is close to one. Both \(s\) and \(t\) become small near the transition, and the inversion divides them. Exact dimensions are part of the observation; no stability estimate for noisy samples is asserted.


## 5. Removing even an unknown power of the distance

The preceding inverse treats the canonical rank metric. Suppose now the unmarked distance is
\[
                         d'=c\,d^a,\qquad c,a>0                    \tag{UM7a}
\]
with both constants unknown. This remains an ultrametric for any power. One more dimension from **the same space** recovers the parameters and \(a\). No original probability measure is supplied or chosen.

At each small resolution \(\delta\), take one representative of each closed \(\delta\)-ball, using the resulting finite metric space \(N_\delta\) with the uniform probability. Consider each of its distinct closed balls \(B\) containing at least two points, once each. Give it weight \(\#B/\#N_\delta\). Sample five points independently and uniformly from \(B\), allowing repetitions. If their diameter is \(\operatorname{diam} B\), record
\[
            \left(d'(z_1,z_2)/\operatorname{diam} B,\
                  d'(z_3,z_4)/\operatorname{diam} B\right).
\]
Otherwise contribute zero measure. Sum the weighted laws and divide by \(\log(1/\delta)\), calling the resulting finite measure on the closed square \(\kappa_\delta\). This uses only finite distances. Equivalently average over all ordered five-tuples in each ball. Different choices of representatives give isometric finite spaces by the ultrametric inequality.

**Theorem UN.** At a typical level as in UM, the measures \(\kappa_\delta\) converge weakly to a finite measure \(\kappa\). Put
\[
  \eta=\mu_{\phi+s\psi},\quad
  H_*=-\eta(\psi),\quad J_*=-\eta(\xi),\qquad
  u=sH_*/J_* .
\]
Then
\[
 \boxed{\quad \dim_H(E_y,d')=s/a,\quad
   \dim_H\mathcal R(E_y,d')=1+t,\quad
   \overline{\dim}_H\big(\kappa|_{(0,1)^2}\big)=1+u.\quad}         \tag{UM8}
\]
Here the last dimension means the infimum of the Hausdorff dimensions of Borel sets carrying the whole restricted measure. It is positive and the measure is nonzero. The three numbers recover \(b,\epsilon,a\). The second is unchanged because the power map on the open square is locally bi-Lipschitz. The third is a sampling dimension, which need not equal that of the full set of limiting ratios.

### 5.1. Uniform counting actually selects a conditional law

We give the selection proof because the conditional laws along a fixed fiber cannot simply be replaced by a Gibbs distribution. Write \(L=\log(1/\delta)\). Give the representatives uniform probability and let \(z\) denote the random representative in ambient code coordinates, used only for the proof. Let \(\tau\) be its first prefix length with \(c\nu[z|_\tau]^a\le\delta\). The stopping words meeting the fiber give precisely the classes in the finite sample. Uniform contraction and Gibbs estimates give
\[
       C^{-1}L\le\tau\le CL,\qquad
                -a S_\tau\psi(z)=L+O(1).
\]
One has
\[
   L^{-1}\log\#N_\delta\to s/a,\qquad
   \mathcal E_\tau(z)\to\eta\text{ in probability},\qquad
   \mathbb E\tau/L\to1/(aH_*).                                  \tag{UM9}
\]

For detail, the upper count argument of [F §5.5](review-multifractal.md) applies to all stopped words. The simultaneous obstruction excludes infeasible empirical limits; on the invariant feasible laws the maximum of
\[
               (h_\rho+\rho(\phi))/(-\rho(\psi))
\]
is \(s\), attained only by \(\eta\) by the pressure equation and uniqueness. For exponents strictly above the maximum the finite-cover argument of that section sums the cylinder costs over all relevant \(O(L)\) lengths. On a closed complement of any neighborhood of \(\eta\) the maximum is strictly smaller by upper semicontinuity, giving an exponentially smaller count there. The lower exponential rate of the total count follows from the Hausdorff dimension in UM. Indeed a sequence of coverings at a strictly smaller rate would reduce that dimension. These arguments give the first two assertions of (UM9); the bounded normalized lengths and stopping equation give the third.

Take a depth \(j\) before stopping and write \(p_j\) for the reversed prefix of \(z\) through that depth with a fixed infinite padding, and \(z_j=\sigma^j z\). Let \(\Pi_j\) be the distribution of the remaining tail under the uniform finite sample conditional on that prefix. The following law on triples is a probability:
\[
     \Theta_\delta=
       \frac{1}{\mathbb E\tau}\,
           \mathbb E \sum_{0\le j<\tau}\delta_{(p_j,z_j,\Pi_j)} .
\]
In every weak limit \(\Theta\) the first two coordinates have law the two-sided stationary extension of \(\eta\), in past and future notation. Indeed fixed two-sided cylinders are counted by ordinary empirical frequencies shifted by a fixed number of positions, with a bounded boundary error. The length bias is bounded by (UM9). Further,
\[
   \mathcal L(z\mid p,\Pi)=\Pi,\qquad
                      T_p\text{ is constant }\Pi\text{-almost surely} .
                                                                    \tag{UM10}
\]
For the first assertion test against continuous products, since the event \(j<\tau\) is known from the prefix. For the second, at each finite stage the actual residual chart after the prefix is constant on the conditional tails. Replacing that chart by the infinite padding has an error tending uniformly to zero with \(j\). Test the integrated absolute difference on two independent conditional tails, continuous in the chart and probability. Thus the common reading \(x=T_p(z)\) is a measurable function of \((p,\Pi)\).

Write \(\Pi[k]\) for the vector of \(k\)-word probabilities and \(\mathsf H\) for finite Shannon entropy. The chain rule gives
\[
     \mathbb E \sum_{j<\tau}\mathsf H(\Pi_j[k])
                   = k\log\#N_\delta+O(k^2).
\]
Indeed beyond the stopping word the continuation of each chosen representative is deterministic. Each one-step conditional entropy is therefore counted \(k\) times except near the initial boundary, where at most \(k^2\) bits are lost. Normalizing and using (UM9) gives
\[
                  \int\mathsf H(\Pi[k])\,d\Theta=k s H_* .
\]
By [January's conditional entropy formula](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md),
\[
         \mathsf H_\eta(Z_k\mid p,T_p z)
           =k(h_\eta+\eta(\phi))=k s H_* .
\]
For the block version, apply the chain rule. Given the previous digits, the past and the scalar reading are equivalent to the updated past and updated reading by the affine restriction, with the previous digits retained in the updated past. Each term is thus the same by stationarity. The excess is strictly positive, since \(s,H_*>0\).

In (UM10) the block law given \((p,x)\) is the conditional mean of \(\Pi[k]\). The equality of the two entropies just obtained is equality in the concavity inequality for this conditional mean. Strict concavity forces \(\Pi[k]\) to equal the conditional block law given \((p,x)\) almost surely. Intersect over \(k\). Consequently \(\Pi\) is the genuine full conditional law of \(\eta\) given the past and reading. This identifies every subsequential limit and proves convergence of \(\Theta_\delta\).

### 5.2. The measured ratios

At a vertex with prefix \(w\) before stopping, five independent conditional tails contribute precisely when not all their first signs are the same. Vertices with one visible child contribute zero. Each genuine branch ball of the finite metric sample occurs at exactly one prefix, the common prefix ending just before its split. The weights \(\#B/\#N_\delta\) are exactly the probabilities of visiting those vertices.

The two measured ratios at that vertex are given by the \(a\)-th powers of (UM3), one per pair of tails, using value zero for identical tails and one for an immediate split. Replacing \(Y(\bar w)\) by the padded past changes these expressions by a uniform \(o(1)\) at growing depths. As functions of the infinite past and the sampled tails they are continuous, including at identical tails by uniform exponential decay of extension probabilities. The five-point acceptance event is clopen in those tails. Thus convergence of \(\Theta_\delta\), the last assertion of (UM9), and ordinary weak convergence of product probabilities give convergence of \(\kappa_\delta\). The limit is the five-point conditional experiment on \((p,\Pi)\) with overall multiplier \(1/(aH_*)\).

The past marginal is \(\eta\) read as a new one-sided word. Indeed the equilibrium is reversible: the normalized potentials are formed from the first two log principal-minor ratios; reversal preserves their word sums up to bounded errors by transpose in symmetric coordinates. The reversed stationary law therefore has the same Gibbs bounds and is identical by uniqueness. Its forward predictive-state law has exact dimension
\[
             1+(h_\eta+\eta(\phi))/(-\eta(\xi))=1+u
\]
by [January D2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md). The same is true on sufficiently small cylinders in the dual coordinates, by (UM5), upon restricting the cylinder law. More precisely the first-sign pieces of the forward state distribution are absolutely continuous with respect to the whole law, and restriction preserves the dimension of positive portions of an exact-dimensional measure. The same conclusion follows by taking full-measure carriers and observing that every positive-mass Borel set has dimension at least the stated dimension.

Every interior contribution to \(\kappa\) is indexed by two finite nonempty common words of the sampled pairs. Thus it is a countable sum of images under the powered versions of (UM6), with nonnegative weights from the conditional experiment. Each is dominated up to a constant by the corresponding image of the past law. This gives the upper bound on its full-measure dimension.

For the lower bound, the one-step conditional entropy is positive, so there is positive probability of both children having positive conditional mass. The conditional probabilities are nonatomic almost surely by the positive conditional state dimension of January, item 2. The corrected reading is nonzero almost surely by the scalar dimension in January D1 and Gibbs domination of the future given the past. Thus on a positive event we can repeat the choice of two distinct conditional support points in the same first child from §2. Choose long split prefixes of each so that both children of each chosen prefix have positive conditional mass. The argument of §2 gives a cylinder of histories where (UM6) is bi-Lipschitz. The possible prefix pairs, cylinders and signs are countable, so one choice has positive probability of satisfying all these requirements. The five-point test has positive conditional probability there by choosing the two prescribed pairs and one opposite first sign. This gives a positive component which is a bi-Lipschitz image of a nonzero weighted restriction of the dual past law, followed by a power change on a compact subset of the open square. No lower-dimensional set can carry that component. This proves (UM8).

The measured lower bound concerns a positive part of the past law. Recovering the larger unmeasured dimension in §3 uses persistence of the finite image intersections under varying the past, which gives an entire cylinder of past states.


### 5.3. A strict gap supplies the missing scale

Let
\[
             V=\phi+s\psi,\qquad D=\xi-(s/t)\psi .
\]
Both potentials extend analytically through \(A=0\) by §4. The two endpoint pressures \(P(V)\) and \(P(V+tD)\) are zero. Taylor's formula with integral remainder gives
\[
        t-u=\frac{t^2}{J_*}
                  \int_0^1(1-\theta)\,
                   P''_{V+\theta tD}(D,D)\,d\theta .             \tag{UM11}
\]
Indeed \(t\eta(D)=-tJ_*+sH_*=-(t-u)J_*\). The curvature on the right vanishes on constant arguments. We show that after factoring \(e^2\) its coefficient is strictly positive at the central parameter. The pressure derivative and variance formulas are the same Hölder formulas used in [the intrinsic pressure inverse](review-fiber.md).

Here is the calculation in symmetric letter coordinates. For the \(i\)-th normalized exterior map the sole first-order transverse forcing from \(E_i\) replaces mode \(i-1\) by \(i\). The diagonal contraction ratio of this new wedge coordinate is \(b^{2i-1}\), and the off-diagonal coefficient divided by the leading one is \(c_i b^{(2i-1)/2}\), where \(c_1=1\) and \(c_2=c_3=1/\sqrt2\). Symmetry gives the same coefficient in the leading row. Summing the linear tail recursion, the nonconstant order-\(e\) term of \(\varphi_i\) is therefore
\[
               \sum_{j\ge1} c_i^2 b^{(2i-1)j}z_0z_j
\]
up to a coboundary. Symmetric and original letters give equal invariant averages by their identical leading word minors. Thus at \(b=1/2,e=0\), where \(s/t=4\) by analytic continuation, the nonconstant first variation of \(D\) in \(e\) has coefficients
\[
                 d_j=\tfrac12 b^{5j}-\tfrac12 b^{3j}-5b^j .
\]
The variation of the scalar factor \(s/t\) acts on the constant zeroth-order potential \(\psi\). Every \(d_j\) is nonzero. At the central fair law the asymptotic variance of the pair series is \(\sum_{j\ge1}d_j^2>0\): distinct unordered sign pairs are orthogonal and the coefficients are absolutely summable. All expansions hold in a fixed Hölder norm by the analytic cone estimates.

Consequently
\[
                 \frac{\sqrt{t-u}}{t}=e\,C(b,e),\qquad
                 C(1/2,0)^2=\frac{\sum_j d_j^2}{8\log2}>0,        \tag{UM12}
\]
with \(C\) analytic positive after shrinking the weak window. Indeed at \(e=0\) for any nearby \(b\), \(D\) is constant and its nonconstant part factors \(e\), so the integral in (UM11) factors \(e^2\) analytically. In particular \(t>u\) at every sufficiently weak positive strength and positive pressure. The ordinary root \(t\) has derivative \(1/(2\log2)\) in \(b\) at the central point. The pair \((t,\sqrt{t-u}/t)\) therefore identifies \(b,e\) by the inverse function theorem with no knowledge of \(a\). Compute \(s\) from the recovered parameters, then divide it by the first number of (UM8) to obtain \(a\). This proves UN.

The ratio dimension \(1+t\) is a set statistic, while \(1+u\) concerns a law extracted by equal sampling at fine resolution. Their difference has leading order \(t^2e^2\). Discarding it as a small correction would lose the uncalibrated inverse.

## 6. Exact metric rigidity at generic parameters

One can go beyond recovering the experiment. Assume in this section that \(b,e\) are algebraically independent over the rationals. This holds for planar Lebesgue-almost every parameter pair in the open weak positive-pressure region, by countability of polynomials. For every such fixed pair and each chart, restrict to the full-measure event of UM and UN and the recurrence already used in §3.

**Theorem UA.** Between two typical records of the form (UM7a), every isometry is the restriction of either the identity on binary codes or the global sign change. Even if similarities rather than isometries are allowed, the only freedom in addresses is the same global choice. In particular the unmarked metric space determines the addresses of all its members simultaneously up to that one convention. Hence it recovers the chart and level, the stationary sign probabilities and the actual posterior on the recorded fiber up to the same convention. The chart and reading identification here uses the original cosine family.

By UN the two parameter pairs and distance powers coincide. After taking the common inverse power, suppose corresponding distances satisfy
\[
                         \nu[w']=C\nu[w]                          \tag{UA1}
\]
with one fixed \(C>0\), where \(w,w'\) are the longest common prefixes for a pair and its image. Fix one such pair \(v,v'\) as reference. These relations give
\(\nu[w']\nu[v]=\nu[w]\nu[v']\).

Each finite-word probability is a polynomial in \(b,e\) with rational coefficients, and
\[
        2^{|w|}\nu[w]=1+
           e\sum_{j=1}^{|w|-1} b^j R_j(w)+O(e^2),\qquad
             R_j(w)=\sum_{i=1}^{|w|-j}w_i w_{i+j}.               \tag{UA2}
\]
Use signs \(\pm1\). Indeed the finite transfer product starts and ends at Fourier index zero. Each nonconstant multiplication moves the index by one, so their number is even. The factor \(1/\sqrt2\) on the higher edges occurs an even number of times, since each such edge must be crossed equally often in both directions. Heat factors are integral powers of \(b\). The only two-move terms rise to mode one and return after \(j\) heat steps, giving (UA2).

The product equality is therefore an exact polynomial identity. Comparing the constant and linear coefficients in \(e\), with the latter polynomial in \(b\), gives
\[
       |w'|-|w|=L:=|v'|-|v|,\qquad
                    R_j(w')=R_j(w)\quad(j\ge M),                 \tag{UA3}
\]
where \(M=\max(|v|,|v'|,1)\) and missing lags are zero. We will not assume any finite word is determined by its autocorrelations.

**Abundant reversed prefixes on one path.** For almost every \(y\) a dense set of individual codes \(z\in E_y\) has the following property. Among prefixes of \(z\) at which the fiber splits, the reversed prefixes have every infinite past in a fixed nonempty cylinder \(U\) as a subsequential limit. Indeed the recurrence in §3 was proved for almost every *trajectory* of \(\gamma\) before passage to the reading. Disintegrate it. Almost surely the corresponding conditional law has full support on the fiber, since for any fixed prefix the restricted output law is equivalent to length on its own image by the affine restriction and Gibbs comparison. Simultaneously over the countable words, every occupied prefix thus has positive conditional mass.

Fix such a code \(z\) and its image \(z'\) under the proposed identification. For a visibly splitting prefix of length \(n\) choose a code taking the opposite child. Then the corresponding prefix in the target has length \(n+L\), by (UA3). Let \(P,P'\) be limits of the reversed prefixes along a subsequence, extracting further if needed. Here and below write \(Z(X),Z'(X),P(X),P'(X)\) for the formal power series of the four sign sequences, indexed from exponent zero. The indeterminate \(X\) in these expressions does not denote a predictive state.

For fixed \(k\ge\max(0,-L)\), the coefficient of \(X^k\) in \(ZP\) is the limit of \(R_{n-1-k}(z|_n)\). Indeed that autocorrelation pairs the first \(k+1\) signs with the last \(k+1\) signs in the convolution order. Thus for every \(P\in U\) there exists a binary series \(P'\) satisfying
\[
                Z'P'=X^L ZP+B,                                  \tag{UA4}
\]
where \(B\) is one of a finite set of Laurent polynomials supported between \(\min(0,L)\) and \(\max(0,L)-1\). For \(L>0\) these are the first \(L\) coefficients of \(Z'P'\); for \(L<0\) they cancel the negative degrees of \(X^L ZP\). Finiteness follows from bounded integer coefficients in these fixed degrees. For \(L=0\) take just zero.

For each possible \(B\), the set of \(P\) for which
\[
             P'=X^L(Z/Z')P+B/Z'
\]
has only signs in nonnegative degrees and no negative terms is closed, since every coefficient uses only finitely many digits. Their finite union covers \(U\), so one choice works on a whole nonempty subcylinder. The constant term of \(Z/Z'\) is \(\pm1\). At any sufficiently large output index \(j\), varying the single free input sign at index \(j-L\) gives two output values at distance two, hence the average of those outputs must be zero. The sum of **all other** contributions at that index is therefore zero for every permitted input. Varying the sign at \(j-L-k\), with \(k>0\) fixed and \(j\) arbitrarily large, forces the degree-\(k\) coefficient of \(Z/Z'\) to vanish. Thus \(z'=z\) or \(z'=-z\). The argument does not require knowing \(L\), and does not attempt to invert a single finite autocorrelation vector.

The same alternative holds at every point by continuity and density. On either occupied first-sign piece the choice must be constant. Otherwise two codes agreeing at the first sign have images disagreeing there, contradicting the common depth difference after checking it locally as follows. The two choices define disjoint relatively clopen sets, since no code equals its negative. Any nonempty one contains two distinct codes because all nonempty fiber cylinders have positive dimension by UM. Their common prefix length is unchanged, forcing \(L=0\) in (UA3). Thus disagreement at the first sign is now preserved across *all* pairs. The choice is constant within each piece and agrees across the two pieces if both are present. This also forces \(C=1\) in (UA1) by sign symmetry of the stationary law. When the original distance units are retained, any one distinct pair then determines \(c\) in (UM7a).

Finally, for the recovered set of codes there is only one chart making all readings coincide. Use two distinct histories in the same first-sign piece and [January D3 and D4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/critical2.md): they have distinct states and, on a common level of one chart, any different normalized chart separates them. Their common value supplies the reading. Global sign reversal reflects the scalar coordinate and reverses the sign convention. The recovered experiment identifies the disintegration at almost every reading; as usual a posterior version is determined only modulo the null set of the experiment.

### 6.1. How little of the fiber suffices

For the same typical observation take **any** nonempty relatively open and closed part, or just a metric neighborhood of one point in the ultrametric. The global label conclusion persists if both proposed experiments are typical and both observations are of this kind. Here are the minor additional checks.

Every clopen part is a finite union of cylinders. For the unmeasured dimensions use §3. For the finite-net measures of §5 use the same argument on the restricted part: stopping depths have the same bounds, the upper deviation estimate only decreases on restriction, and the dimension lower bound is unchanged. The finitely many early prefix constraints cost \(o(1)\) in the normalized sum. At later stages the conditional tails still lie in a single residual chart fiber. Thus the entropy equality and (UM8) still hold. The dense set in §6 remains dense on restriction, and all sufficiently deep splits through such a code are visible within the part. The autocorrelation argument and chart identification are unchanged. An open ball in this ultrametric is also closed. This gives local recovery without knowing the size or depth of a supplied piece.

## 7. Limits of this observation

**Topology alone.** Every nonempty open part of the typical fiber has positive dimension by UM, so there are no isolated points. The fiber is compact, metrizable and zero-dimensional topologically. Hence it is a Cantor space for every parameter in the range. A bare homeomorphism type cannot recover the law.

**Arbitrarily small bounded metric errors can destroy the ratio observable.** For \(\theta>0\) round every nonzero distance \(r\) down to
\[
                 \exp\{\theta\lfloor(\log r)/\theta\rfloor\}.
\]
The new distance is an ultrametric by monotonicity, within factor \(e^\theta\) of the old one. The first dimension is unchanged. In the open square the limiting ratio set is contained in the discrete pairs of powers of \(e^{-\theta}\), of Hausdorff dimension at most zero. This is different from a local similarity with a vanishing relative error.

The opposite effect is possible as well. Multiply each actual branch diameter of (UM1) independently by a random factor uniform on \([1,1+\delta]\). Take \(\delta>0\) so small that strict decrease along nested branch nodes is preserved by the uniform child-ratio bound. This defines another ultrametric within that factor, now with limiting ratio set of dimension two almost surely. Indeed use one of the recurring five-point configurations of §3 with the same two incomparable descendant words and with past tending to a fixed point of \(U\). Pass to a subsequence with no branch nodes reused by taking disjoint depth ranges. The unmodified ratios converge to an interior pair \((r_1,r_2)\). The three modifying factors at those nodes are independent across the subsequence. Almost surely their triples accumulate on the entire factor cube, by independence and a countable basis of open boxes. The new limiting pairs thus include \((r_1 c_1/c_0,r_2 c_2/c_0)\) for all such triples, giving interior.

These examples disprove invariance of (UM8)'s ratio statistics under arbitrary small bi-Lipschitz distortion. They do not prove that every other metric-only inverse under that larger equivalence is impossible. The [metric probability inverse](review-fiber.md) retains the posterior and has a different robustness statement.
