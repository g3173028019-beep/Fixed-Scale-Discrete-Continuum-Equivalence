# When the word law determines a canonical metric quotient

A measured heat space can have an observation of low rank, infinite fibers, a singular quotient and a nonuniform induced density. We give a necessary and sufficient criterion for a form of reconstruction in which all nonnegative functions on a quotient can be approximated by **positive** observation experiments. The criterion is intrinsic to the fixed-step word law. It gives the same quotient on every smooth realization. It distinguishes a positive reconstruction from a dense linear span, as in [the transplantation example](transplant.md).

We use ordinary heat on a closed connected Riemannian manifold \(M\) with probability volume \(\mu\). The measured tuple \(F\) is a continuous finite likelihood alphabet. Conditional readings at different ticks are independent given the state trajectory. The unit of time is the actual positive tick. Smoothness of \(F\) enters only in §6. We assume at least one such realization until the recognition theorem below.

## 1. The criterion

Construct the real Hilbert space \(\mathcal H\), distinguished unit vector \(\mathbf1\), commuting mark operators \(M_i\), and injective positive contraction \(K\) by [HR §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/recognition.md). This uses stationary probabilities at the given tick and arbitrary word length. In brief, positive integer waits in one slot give moments of a signed measure on \([0,1]\). Spectral injectivity removes the ambiguity at zero, so adjacent letters can be coalesced. This is done separately for every slot. Reversing the first word and joining it to the second gives the Gram form. The resulting representation embeds isometrically as the reducing word span in every smooth realization. We write \(P_t=K^t\), \(t>0\), also for the actual heat on an ambient realization when the distinction is clear.

Inside \(\mathcal H\) define a closed convex cone \(C\) by starting at \(\mathbf1\), applying finite strings of

* \(P_t\) at positive rational times,
* nonnegative continuous functions of the joint mark tuple acting by multiplication,

then taking nonnegative linear combinations and Hilbert closure. Rational polynomial squares are sufficient for the second operation by uniform approximation. Positivity is required of the function on the joint mark spectrum. This spectrum in any realization is its compact marked image, since the unit belongs to the representation and volume has full support. In particular the elementary tests are common to all realizations. The cone is acute in the sense \(C\subset C^*\), with \(C^*=\{w:\langle w,C\rangle\ge0\}\), and its real linear span is dense.

**Theorem CQ.** The following conditions are equivalent.

1. \(C=C^*\) in the reconstructed Hilbert space.
2. In some smooth realization, normalized positive experiments recover exactly the positive cone of a factor, in the following precise sense. There is a completed sub-sigma-field \(\mathcal B\) with \(\mathcal H=L^2(\mathcal B)\) and \(C=L^2_+(\mathcal B)\) in the word embedding.
3. The assertion in 2 holds in every smooth realization.
4. In some smooth realization every square of a finite real linear combination of word functions belongs to \(C\). Here the square is pointwise on that realization, and membership includes lying in the word span.

Under these conditions the law determines a compact connected measured length space \((B,d_B,\nu)\) and continuous likelihood tuple \(f\) up to a unique marked measure-preserving isometry. Every realization admits a unique continuous surjection \(\pi:M\to B\) with \(F=f\circ\pi\), pushing probability volume to \(\nu\), satisfying the metric and conditional-measure conditions in §3. Conversely, those conditions suffice for exact equality of words. On a smooth base with ordinary heat they reduce to the minimal-fiber criterion of [HS](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/volume.md).

This theorem characterizes the stated positive reconstruction property. We do not assume that every observation law has it. Its conclusion is about all measurements at the tick. Neither individual hidden paths nor a bijection between arbitrary realizations is asserted.

## 2. Positivity gives an actual algebra

Fix a realization and let \(Q\) be the orthogonal projection in \(L^2(M,\mu)\) onto its word span. For \(v\ge0\), \(Qv\) has nonnegative inner product with \(C\). Thus 1 implies \(Qv\in C\) and \(Q\) is positive. As \(Q1=1\), it contracts the uniform norm. For a bounded real \(v\) we have \(Q(v^2)\ge (Qv)^2\) by applying positivity to \((v-a)^2\) for all rational constants \(a\). If \(Qv=v\), integration gives equality. Bounded functions in the range are consequently closed under products by polarization. For the implication from 4 one does not initially need positivity of \(Q\). Word functions are bounded and continuous. The assumption puts all their pairwise products in \(\mathcal H\). Multiplication by any fixed word function then preserves \(\mathcal H\) by density and its uniform bound. Products of any finite number of these functions can be approximated uniformly by linear combinations of words if the word span is smoothed after approximation. We detail this step next.

Let
\[
       \mathcal A=C(M)\cap\mathcal H.
\]
Any member can be approximated uniformly by real linear combinations of words. Indeed first approximate it by its heat at a small positive rational time in uniform norm, then use the bounded map \(P_t:L^2\to C(M)\) on the difference between the function and a finite word approximation in \(L^2\). Thus \(\mathcal A\) is a closed unital algebra both under assumption 1 and under assumption 4. For 1, \(C\) already equals the nonnegative part of the word space because \(Qv=v\) for such \(v\). For 4, each nonnegative element of \(\mathcal A\) has square root in \(\mathcal A\) by polynomial approximation, so uniform word approximation and 4 put it in \(C\).

Take the compact metrizable quotient \(\pi:M\to B\) identifying points on which every member of \(\mathcal A\) agrees. Use an embedding into a countable product by a uniformly dense sequence. Stone–Weierstrass gives \(\mathcal A=\pi^*C(B)\). With \(\nu=\pi_*\mu\) the word space is \(\pi^*L^2(B,\nu)\), and nonnegative continuous functions are dense in its nonnegative cone by probability regularity. This proves both 1 implies 3 and 4 implies 2. The converses follow since the ordinary nonnegative \(L^2\) cone is self-dual and all word functions are bounded. The projection \(Q\) is conditional expectation onto this quotient and commutes with heat. The tuple \(F\) descends to a continuous tuple \(f\).

The construction is intrinsic. In two realizations the word isometry \(J\) between reached spaces preserves the two cones in both directions and sends 1 to 1. The order-unit norm on bounded vectors is their essential supremum. Thus \(J\) carries the uniform closure of continuous word functions isometrically onto its counterpart. It preserves products there by the square inequality and equality of integrals as above. A unital isomorphism of these algebras comes from a homeomorphism of the compact quotients, since the evaluation characters are exactly the point characters. It preserves probability, the measured functions and heat. A self-homeomorphism with all three properties fixes every word and hence every continuous function. The metric construction next makes this a marked isometry and ensures uniqueness even when heat intertwining is not separately imposed.

## 3. An intrinsic distance and exact couplings of whole fibers

Let \(U\subset B\) be nonempty open. The function \(P_t1_{\pi^{-1}U}\) is continuous and constant on each fiber. On a compact Riemannian manifold the uniform short-time distance formula and full support give
\[
 \lim_{t\downarrow0}-4t\log P_t1_{\pi^{-1}U}(x)
                          =\operatorname{dist}_M(x,\pi^{-1}U)^2.   \tag{CQ1}
\]
For the upper probability estimate use the shortest distance to the set. For the lower one integrate over a small ball in the open set as close to that distance as desired. The [Varadhan formula](https://www.math.uni-bielefeld.de/~grigor/cornell-lect.pdf#page=6) is used uniformly here. The pointwise version also suffices with parabolic Harnack on compact coordinate balls.

Shrink a neighborhood basis of \(b'\in B\) with nested closures. Compactness gives for \(x\in L_b=\pi^{-1}(b)\)
\[
    \operatorname{dist}(x,L_{b'})=d_B(b,b')
         :=\sup_{U\ni b'}\lim_{t\downarrow0}
                 \sqrt{-4t\log P_t1_{\pi^{-1}U}(x)} .              \tag{CQ2}
\]
This number is intrinsic, independent of the point \(x\), and equals the minimum distance between the two fibers. Hence it is symmetric and separates them. The triangle inequality follows by successive nearest points. The map \(\pi\) is 1-Lipschitz, sending each closed ball onto the closed ball of the same radius at its image. This is a submetry. Compactness makes the two quotient topologies agree. Projecting a shortest segment between fibers gives a minimizing path. Compare the general geometric theory of [Kapovitch and Lytchak](https://www.math.toronto.edu/vtk/submetry-arxiv.pdf).

The conditional expectation \(Q\) sends continuous functions to continuous functions. For continuous \(u\), the continuous functions \(QP_t u=P_t Qu\) converge in the essential supremum norm, hence uniformly, as \(t\downarrow0\), by uniform contraction and continuity of heat at zero on \(C(M)\). Their limit represents \(Qu\). Thus there exists a weakly continuous family of probabilities \(\sigma_b\) on \(M\) with
\[
        Qu(x)=\int u\,d\sigma_{\pi(x)},\qquad
        \mu=\int_B \sigma_b\,d\nu(b),\qquad
        \sigma_b(L_b)=1 .
\]
The last assertion follows by testing basic continuous functions. All identities hold on the entire compact quotient, not merely almost everywhere.

**Exact coupling.** For any \(b,b'\) there is a coupling of \(\sigma_b,\sigma_{b'}\) concentrated on pairs at distance \(d_B(b,b')\). To see this choose shrinking open neighborhoods \(U_j,V_j\) of \(b,b'\). Restrict the joint law of a stationary heat step to \(\pi(x)\in U_j,\ \pi(y)\in V_j\) and normalize. Its first marginal has a basic density, proportional to
\[
                      1_{\pi^{-1}U_j}\,P_t1_{\pi^{-1}V_j}.
\]
The second has a basic density by symmetry. The weak continuity just proved makes the marginals converge to \(\sigma_b,\sigma_{b'}\) as \(j\to\infty\), for any choice of positive times. For fixed \(j\) the two open sets contain a minimizing pair for the central fibers. The same exponential comparison as in (CQ1) makes the mass at distances exceeding \(d_B(b,b')+1/j\) tend to zero as \(t\downarrow0\). Choose the times accordingly and take a weak limit. Its support is as claimed.

In particular \(\operatorname{supp}\sigma_b=L_b\) for every \(b\). If the ball of radius \(\rho\) about \(x\in L_b\) had zero \(\sigma_b\)-mass, all fibers over the open \(\rho/2\)-ball about \(b\) would assign zero probability to the \(\rho/2\)-ball about \(x\), by the coupling. All other fibers miss that open ball altogether. This contradicts full support of volume. In Wasserstein terminology the conditional law map is simultaneously isometric for every transport order from one to infinity. This is the metric measure foliation condition in [Galaz-García, Kell, Mondino and Sosa, §8](https://cvgmt.sns.it/media/doc/paper/3399/quotientSubmitted.pdf#page=38). The argument here obtains it directly from the observed cone and heat.

## 4. The converse without a hidden kernel test

The required geometric conditions on a candidate continuous surjection onto the computed marked metric probability space are the following.

* It is 1-Lipschitz and preserves the probability and observation tuple.
* There is a disintegration over the quotient supported on its fibers admitting the exact couplings above for every two base values.

These imply full support on every fiber by the preceding argument, hence the submetry property as well. The coupling implies weak continuity. We give a direct energy argument showing the conditions force the same heat on the quotient independently of the smooth total space.

On the base let \(E_B\) be the lower semicontinuous relaxation in \(L^2(\nu)\) of
\[
               v\longmapsto\int_B(\operatorname{lip} v)^2\,d\nu
\]
on Lipschitz functions, where the pointwise upper slope is the limsup of absolute differences divided by distance from the point. Use slope zero at isolated points. On the manifold let \(E_M(u)=\int_M |\nabla u|^2\,d\mu\) on \(H^1\), extended by infinity. Write \(Jv=v\circ\pi\) and \(Au(b)=\int u\,d\sigma_b\), so \(A=J^*\). Pullback and the pointwise slope bound give
\[
                        E_M(Jv)\le E_B(v).                       \tag{CQ3}
\]
Indeed this holds first for the unrelaxed expression by almost everywhere differentiability of a Lipschitz function upstairs, then by lower semicontinuity. Conversely for smooth \(u\), \(Au\) is Lipschitz and
\[
          \operatorname{lip}(Au)(b)
                     \le\int_{L_b}|\nabla u|\,d\sigma_b .
\]
Integrate the difference of \(u\) over an exact coupling and bound it along the minimizing segments by the length times \(|\nabla u|\) at the first point plus a uniform modulus error. Jensen, integration and smooth approximation give
\[
                        E_B(Au)\le E_M(u).                       \tag{CQ4}
\]
Thus \(E_M(Jv)=E_B(v)\). These inequalities parallel the Cheeger energy results on [metric measure foliations](https://arxiv.org/abs/1804.00407).

For \(h\in L^2(\nu)\), minimize \(\|u-Jh\|_2^2+sE_M(u)\) at \(s>0\). The projection \(JA\) decreases the energy and strictly decreases the distance unless \(u\) is already basic. The unique minimizer therefore pulls back the minimizer of the corresponding problem for \(E_B\). The ambient resolvent preserves the pulled-back subspace and is completely determined there by \(B\). Powers of the resolvent recover the same heat there by the scalar spectral theorem. Thus every such total space gives the same marked word table. The quotient map is unique, since on pullbacks of all continuous word functions it is forced by heat and the marks, and these functions are uniformly dense in \(C(B)\) by §2. This completes CQ.

For a smooth Riemannian base with its own volume one can alternatively apply [HS](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/volume.md) to the heat-intertwining pullback. Its smooth coordinate pullbacks are smooth by spectral calculus and elliptic estimates. The gradient product identity gives a Riemannian submersion and the Laplacian identity gives minimal fibers. Conversely that geometry gives heat intertwining. The resulting disintegrations can either be obtained as above or by fiber integration.

## 5. Identifying the base without a point correspondence

The quotient can also be read without any maximizing-density assumption. Assume the Hilbert data come from at least one smooth realization and the cone is self-dual. Take the closure \(\mathcal C\) of normalized positive word curves in [HR §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/recognition.md), without the dimension test. This compact convex space is affinely homeomorphic to the probabilities on \(B\). Its extreme points are precisely the point sections of \(B\), including every singular point.

Indeed, for any probability \(\xi\) on \(B\), lift it to \(\int\sigma_b\,d\xi(b)\) and smooth upstairs at every positive rational time. This gives a continuous map into the product of the Hilbert spaces by the compact heat kernels and continuity of the disintegration. Its terms are basic: approximate \(\xi\) weakly by probabilities with continuous densities on the base and use heat invariance. Such approximations exist by compactness and full support, first for point masses by bumps and then by mixtures. Every normalized basic \(L^2\) density can itself be approximated by normalized positive words in \(L^2\) by self-duality and §2. Conversely every positive word has a basic density, so compactness identifies the whole curve set with the image of the probability space. The map is injective by letting time decrease to zero on continuous functions. Extreme points now determine \(B\) with its exact topology.

The constant curve of the unit determines its unique representing probability on these extreme points, namely \(\nu\). For two extreme curves \(c,e\), the pairing \(\langle c_{t/2},e_{t/2}\rangle\) equals the integral of the ambient kernel against \(\sigma_b\otimes\sigma_{b'}\). Its short-time squared distance limit is \(d_B(b,b')^2\) since the support is the full product of the fibers. Finally \(\lim_{t\downarrow0}\langle c_t,M_i\mathbf1\rangle=f_i(b)\). For this route there is no preferred finite atomic size and no constant diagonal volume coefficient. This is important for singular quotient measures.

## 6. A class where the cone test is automatic

Suppose continuous measured functions generate a uniformly dense algebra on a compact quotient, and the heat preserves its pullback. Then every nonnegative continuous function there is a nonnegative continuous multiplier of the tuple, applied to the unit. Thus \(C\) is the entire positive cone. Examples include nonfree compact isometry actions when the marks distinguish all orbits and the height products of [DR](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/dimension-rectangle.md).

A stronger variant applies when the reached space is generated by the smooth gradient algebra, possibly without separation by the tuple itself. This requires a different intrinsic cone, because signed commutators do not preserve a given positive cone. For smooth comparisons take every finite expression in the marks, constants, products, sums and gradient pairings. Its multiplication operator on the reached space is intrinsic. Indeed
\[
               2M_{\Gamma(u,v)}=[[\,\Delta,M_u\,],M_v]
\]
on smooth vectors and all required generator domains are preserved by the word isometry. The resulting operators are bounded on compact realizations, and applying the formula to all smooth word vectors and taking limits shows that they preserve the reached span. All finite expressions are thus transported as multiplication operators between smooth realizations.

Enlarge the cone by permitting nonnegative continuous functions of finite lists of these multipliers. Repeat the argument in §§1–5 with this cone for smooth realizations only. In particular if the reached space equals the \(L^2\) space of the completed sigma-field generated by the gradient algebra, the enlarged cone is self-dual by density of cylinder functions. This includes the class tested by [PAH4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/partial-actions.md). In the converse comparison with the extracted marked base the original letters suffice: both heat and original multiplications agree there, forcing all original words and the identification by uniform density. This result makes no assertion that an arbitrary smoothed vector can serve as a new measured multiplication operator.
