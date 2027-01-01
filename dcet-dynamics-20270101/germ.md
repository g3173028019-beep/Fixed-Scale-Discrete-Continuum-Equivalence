# What one patch determines and when its symmetries disappear

Let \(\mu\) be the distribution on \([0,1]\) of a stationary binary string interpreted in base two. Write \(F_\mu(x)=\mu[0,x]\) and \(\mathcal G_\mu=\{(x,F_\mu(x))\}\). A **heat law** here comes from one positive time step on a closed connected manifold with a smooth nonconstant binary probability \(0<p<1\), as in [GL](arc.md). We study open nontrivial subarcs, without coordinates, endpoint markers, or a measure on the graph.

Three results describe the role of smoothness.

1. A bi-Lipschitz correspondence of two heat arcs already identifies the laws up to simultaneous bit exchange if it admits a **single** invertible strict differential on the arc. The approximation must compare arbitrary nearby pairs, as specified below. This also gives a transformation group strictly between \(C^1\) diffeomorphisms and bi-Lipschitz homeomorphisms. The proof uses a one-dimensional result about arbitrary bi-Lipschitz maps of measures.
2. At a fixed heat time, almost every sensor in a sufficiently high complete finite band has **no nonidentity increasing \(C^1\) correspondence even between small patches of its own graph**. The unmarked patch determines its position as well as its law.
3. There are smooth nonconstant heat sensors for which **every** replacement of a dyadic prefix gives a \(C^1\) patch correspondence. The construction gives a continuous real forecast with exact dyadic identifications. Its first derivative is zero almost everywhere, and it has no finite nonzero derivative at any point. An exact \(C^{1,\alpha}\) threshold separates all prefix symmetries from rigidity outside a countable exceptional parameter set. The alternating orbit alone gives the threshold in (Gm13).

## 1. Bi-Lipschitz changes of a one-dimensional measure

For a binary word \(w\), let \(b_w\) prepend \(w\) to a binary expansion, an increasing affine map from the unit interval to the dyadic interval \(I_w\). A fully supported nonatomic measure \(\xi\) is quasi-Bernoulli here if, for every Borel \(A\subset[0,1]\),
\[
         \xi(b_w A)\asymp \xi(I_w)\xi(A)                           \tag{Gm1}
\]
with constants independent of \(A,w\). If \(g_i(z)\) is the conditional probability of prepending \(i\) given tail \(z\), positivity and summable variations of \(\log g_i\) imply this bound. The log of the conditional probability \(g_w\) of any entire prefix varies by at most the sum of the variations, by the chain rule. Integrate over \(A\) and the whole interval. Heat laws have exponential variations by [the filter estimate](../dcet-fractals-chaos/approximation.md).

**Theorem GM1.** Suppose \(\xi,\zeta\) satisfy (Gm1), are invariant and mixing for doubling, and have trivial rotation groups on the circle. Let \(u\) be an increasing bi-Lipschitz map between open subintervals. If \(u_*\xi\) and \(\zeta\), restricted to those intervals, are not mutually singular, then \(\xi=\zeta\). For decreasing maps one obtains equality up to reflection. If the two measures are comparable throughout the image interval, the absolute derivative at **every point where it exists** belongs to \(2^{\mathbb Z}\).

Here and below comparability means two-sided bounds by positive constants. In particular, the theorem applies to heat laws by [GL, §§3–4](arc.md). The argument does not assume differentiability at points typical for a singular measure.

**First zoom.** By order reflection it suffices to consider increasing maps. Choose a Borel subset \(E\) of the source interval with positive measure on which the transported and target restrictions are comparable. This follows by retaining a density ratio in a compact subset of \((0,\infty)\) on the common part. Choose \(x\in E\), \(y=u(x)\), both nondyadic, generic for their respective doubling measures and dyadic density points of \(E,u(E)\) respectively. These conditions hold on a common full-measure subset of \(E\) by ergodicity, dyadic martingale convergence and comparability.

There are arbitrarily large \(n\) with both fractional parts \(x_n=\{2^n x\},y_n=\{2^n y\}\) in a common compact subinterval of \((0,1)\). Indeed take that interval to have mass greater than \(3/4\) for both measures, and use the two frequencies. Let \(I_n,J_n\) be the corresponding depth-\(n\) cylinders, with maps \(b_{I_n},b_{J_n}\) from \([0,1]\). The rescaled maps
\[
               u_n=b_{J_n}^{-1}u b_{I_n}
\]
use affine inverses extended to the line. Pass to a subsequence with \(x_n,y_n\) convergent and \(u_n\) converging uniformly to a bi-Lipschitz map \(U\). Uniform bounds follow from \(u_n(x_n)=y_n\) and the common bi-Lipschitz constants.

On a fixed small interval \(V\) about the limiting \(x_n\), all late images \(u_n(V)\) lie in \((0,1)\) and contain a common nonempty open interval. In rescaled coordinates put \(E_n=b_{I_n}^{-1}E\cap[0,1]\), \(E'_n=b_{J_n}^{-1}u(E)\cap[0,1]\). By dyadic density and (Gm1), \(\xi(E_n),\zeta(E'_n)\to1\). For each interval \(A\subset V\),
\[
   \xi(I_n)\xi(A\cap E_n)\asymp
        \zeta(J_n)\zeta(u_n(A)\cap E'_n).
\]
Taking \(A=V\) makes the two cylinder masses comparable. Passage to the limit for all subintervals, using absence of atoms, gives \(\xi(A)\asymp\zeta(U(A))\) throughout \(V\). This extends to Borel sets by interval approximation.

**Second zoom.** Start with such a comparison on an interval and take any interior point \(x\) of differentiability of its bi-Lipschitz map \(U\), with derivative \(a>0\). Such points exist by ordinary one-dimensional differentiation. Rescale by the same dyadic depths around \(x,U(x)\), taking a subsequence on which the two fractional parts converge. Uniformly on \([0,1]\) the rescaled maps now converge to an affine map of slope \(a\), by differentiability at \(x\). No centrality is needed. Select a smaller fixed open subinterval whose limiting image lies strictly inside one unit cell, shifting the target by its integer index. The preceding cylinder-mass comparison with the good sets now full gives comparability on that subinterval under the limiting affine map \(A(v)=av+b\).

**Removing the affine ambiguity.** A translation taking a positive restriction of either measure to an absolutely continuous part of itself has dyadic offset. Indeed, under \(n\) doublings both normalized restrictions converge weakly to the invariant measure by mixing. Thus all accumulation points of the doubled offsets are rotation symmetries, hence zero. Once the offsets stay within distance \(1/4\) of zero modulo one, a nonzero signed distance would keep doubling until it leaves. This proves dyadicity.

Small dyadic translations inside the source interval preserve the measure class by (Gm1), since they replace prefixes. Conjugating them by \(A\) shows that \(a\) is dyadic rational. The inverse gives the same for \(1/a\), whence \(a=2^k\) for \(k\in\mathbb Z\). Push a normalized source restriction forward by \(n+k\) doublings, and its affine image by \(n\) doublings. Mixing shows that each accumulation point of \(2^n b\bmod1\) translates \(\xi\) to \(\zeta\). Trivial rotation symmetry makes this limit unique, so it is the only fixed point of doubling on the circle, zero. This proves equality and also dyadicity of \(b\). When the original comparison is on an interval, the second zoom applies directly at every differentiability point. This completes GM1.

## 2. Axis interchange with only bi-Lipschitz coordinate maps

Suppose locally
\[
              F_\nu(u(F_\mu(x)))=v(x)                             \tag{Gm2}
\]
for increasing bi-Lipschitz maps \(u,v\). We show this is impossible for heat laws. The argument uses only the hypotheses of GM1, continuous positive conditional probabilities with summable log variations, and infinite Markov order of \(\mu\).

Take a full dyadic interval \(I_w\) inside the domain and define
\[
 H(x)=u(F_\mu(b_w x)),\qquad B_i=H b_i H^{-1},\qquad i=0,1.
\]
On the image interval \(H_*dx\asymp\nu\) by (Gm2) and \(H_*\mu\asymp dx\) by (Gm1). More explicitly \(F_\mu(b_w y)-F_\mu(b_w x)=\int_x^y g_w\,d\mu\), and \(g_w\) is bounded above and away from zero. The same formula and (Gm1) imply that \(B_i\) is bi-Lipschitz. Conjugating the length comparison gives \(B_{i*}\nu\asymp\nu\) on its range. Thus GM1 implies
\[
                     B_i'(y)\in 2^\mathbb Z
                 \quad\text{at length-almost every }y .
\]

For \(\mu\)-almost every tail \(z\) with binary value \(x=x(z)\), the derivative of \(u\) exists at both \(F_\mu(b_w x)\) and \(F_\mu(b_w b_i x)\), by the bounded length comparisons above. The increment calculation gives
\[
       g_i(z)\,\frac{W(iz)}{W(z)}\in 2^\mathbb Z,\qquad
       W(z)=u'(F_\mu(b_w x))g_w(z).                                \tag{Gm3}
\]
Indeed the left side is \(B_i'(H(x))\), using nondyadic tails and the ratio of conditional interval masses. This time \(W\) is only measurable. The passage from length-typical differentiability points to \(\mu\)-typical tails is the reason for using GM1.

**Recovering a continuous transfer.** Set \(R(z)=\exp(2\pi i\log_2 W(z))\), \(\chi_j(z)=\exp(2\pi i\log_2 g_j(z))\). Then \(R(z)=\chi_j(z)R(jz)\) for both digits almost everywhere. Define
\[
          \mathcal L f(z)=\sum_j g_j(z)\chi_j(z)f(jz).
\]
It contracts the \(L^1(\mu)\) norm by the conditional probability formula and fixes \(R\). Approximate \(R\) in \(L^1(\mu)\) by cylinder functions \(f_m\) of depth \(m\) bounded in modulus by one. Then \(\mathcal L^m f_m\to R\) in \(L^1\), and these iterates are uniformly equicontinuous. For tails sharing \(k\) digits, the word terms \(f_m(wz)\) agree. The variations of the log weights and the phase exponents are bounded by a constant times
\[
               \sum_{l\ge k}\max_j\operatorname{var}_l(\log g_j).
\]
Summing uses \(\sum_{|w|=m}g_w(z)=1\). A uniformly convergent subsequence now supplies a continuous unit-circle-valued version of \(R\). Prefix quasi-invariance and full support give its identities everywhere.

Lift that version to \(R=e^{2\pi i\beta}\) with continuous real \(\beta\), choosing a branch on each of finitely many disjoint cylinders with small image. Then \(a_j(z)=g_j(z)2^{\beta(jz)-\beta(z)}\) takes values in \(2^\mathbb Z\), so it depends on a finite prefix by continuity and compactness. The continuous positive function \(q=2^{-\beta}\) satisfies \(q(z)=\sum_j a_j(z)q(jz)\). Two tails sharing the determining prefix have identical lists of weights after any number of iterations. The ratio of their sums is squeezed by the minimum and maximum ratios of \(q\) on pairs sharing a long prepended word. These bounds tend to one uniformly. Hence \(q\), then each \(g_j\), has finite memory. This contradicts [GL, §3](arc.md) for nonconstant smooth heat sensors.

## 3. A transformation group between \(C^1\) and bi-Lipschitz

**Theorem GM2.** Suppose a bi-Lipschitz map between open subarcs of two heat graphs admits an invertible strict differential \(A\) at a single interior point \(p\), meaning
\[
  \lim_{\substack{z,z'\to p\\ z\ne z'}}
   \frac{|f(z')-f(z)-A(z'-z)|}{|z'-z|}=0
                 \quad\text{on the source arc}.                  \tag{Gm4}
\]
Then the stationary laws agree up to bit complement. The same conclusion holds for a locally bi-Lipschitz plane homeomorphism differentiable outside a countable union of relatively closed purely \(1\)-unrectifiable sets. These latter maps form a group under composition and inversion on common domains, strictly containing \(C^1\) diffeomorphisms and strictly contained in the locally bi-Lipschitz class.

**Proof.** By simultaneous reflection on the target assume order preservation. Parametrize a graph by \(s=x+F(x)\). The parametrization is bi-Lipschitz, with tangent either \(e_1\) or \(e_2\) almost everywhere. Indeed both coordinates are nondecreasing Lipschitz with sum \(s\), and their increment measures are mutually singular by [G](curve.md). Both tangent types occur on positive-length sets in every subinterval. The induced parameter change is increasing bi-Lipschitz.

Consequently, at almost every parameter the image tangent is a positive multiple of one of the axes, with multiplier bounded above and away from zero. By (Gm4), at such points sufficiently near \(p\) this tangent differs from \(A\) applied to the source tangent by an arbitrarily small amount. Taking sequences of each source type toward \(p\) forces \(A\) to be positive diagonal or positive anti-diagonal. Shrink the subarc so that each tangent type must always correspond to its assigned target type almost everywhere. Thus in the diagonal case the changes of the two coordinates satisfy \(dX\asymp dx,\ dY\asymp dF_\mu\). Integrating over intervals gives \(X=u(x),Y=v(F_\mu(x))\) for increasing bi-Lipschitz \(u,v\). Hence \(u_*\mu\asymp\nu\) locally, and GM1 applies. In the other case the same integration gives (Gm2), excluded by §2.

For the group assertion, purely \(1\)-unrectifiable means meeting every rectifiable curve in a set of zero length. This property and relative closedness are preserved by locally bi-Lipschitz homeomorphisms, using countably many compact patches for the length assertion. Invertibility of the differential wherever it exists follows from the lower Lipschitz bound, and the inverse there is differentiable by direct substitution. Composition preserves the exceptional-set condition by taking unions and preimages.

On the arc, the complement of the exceptional sets is a dense \(G_\delta\) of full length. It is a Baire space. The differential restricted to it is a pointwise limit of continuous difference quotients on interior patches. Thus it has a point of relative continuity. At almost every parameter the ordinary chain rule gives the image tangent by that differential. Near the continuity point the preceding argument applies verbatim to the two tangent types. This argument needs no regularity on the discarded set.

The map \((x,y)\mapsto(x+\eta\sqrt{x^2+y^2},y)\), \(0<\eta<1\), belongs to the group and is not differentiable at the origin. The shear \((x,y)\mapsto(x,y+|x|)\) fails differentiability on a whole line, so it does not belong. In the unrestricted bi-Lipschitz class any pair of such graphs is equivalent by the shear in [G, §5](curve.md). In particular every map between arcs carrying inequivalent laws fails the uniform two-point test (Gm4) at every interior point. Differentiability at a point of a single parametrized curve would be a weaker condition.

## 4. The position of a patch is usually determined

For \(C^1\) plane changes, §3 also gives the stronger coordinate statement of [GL](arc.md) for heat. Continuity of the plane differential gives the same axis permutation everywhere by connectedness. The increasing horizontal change \(u\) is \(C^1\), since its derivative on the arc is obtained by integrating the continuous first diagonal entry against \(dx\). GM1 makes \(u'\) constant, a power of two. The affine comparison in §1 then forces the intercept to be dyadic. Thus on a smaller closed dyadic interval the horizontal map is \(b_w x\mapsto b_v x\) for some words \(w,v\), including the empty word. The vertical derivative along that cylinder, taken at \(F_\mu(b_w x)\), must equal
\[
                       \frac{g_v(z)}{g_w(z)},\qquad x=x(z).        \tag{Gm5}
\]
This follows from the interval increment formula, first at nondyadic \(x\). The ratio must agree at both codings of every dyadic, by one-sided limits. Conversely this agreement for all dyadics on the unit interval suffices. The ratio then descends to a continuous positive function on the quotient interval, and integration of the increment formula gives the vertical \(C^1\) diffeomorphism. Linear extension at the two ends gives a plane product map in neighborhoods.

**Theorem GM3.** Fix a heat time \(t>0\) on a closed connected positive-dimensional manifold. In any complete finite band containing an energy \(\lambda\) with \(e^{-t\lambda}<1/2\), almost every sensor \(0<p<1\) has the following property. Every increasing ambient \(C^1\) equivalence between two open subarcs of its graph acts identically on that subarc. The same holds without the increasing qualifier when the marginal is not \(1/2\), which also holds generically if constants are allowed to vary.

Indeed fix distinct \(w,v\). The difference of the log ratios in (Gm5) at \(01^\infty\) and \(10^\infty\) is real analytic in the sensor throughout the connected open positive sensor domain. To see this use the midpoint operators \(B_i=K^{1/2}M_{p_i}K^{1/2}\), \(p_1=p,\ p_0=1-p\). An eventually constant tail \(i j^\infty\) uses the ray \(B_i u_j\), where \(u_j\) is the positive top eigenvector of \(B_j\). This follows by normalizing finite products and using simplicity of the top eigenvalue. The ratio for prepending a word is a ratio of positive linear functionals on that vector, by the word formula in [M, §2](multiplicity.md). The top ray can be taken locally as its spectral projection applied to \(1\), analytic by integrating the resolvent around the isolated top eigenvalue and expanding by a norm-convergent Neumann series. This proves the claim.

Take a centered unit eigenfunction \(\phi\) of the indicated energy and \(p=1/2+\varepsilon\phi\), \(r=e^{-t\lambda}\). Set \(c(i)=2(2i-1)\). For a word \(w=w_1\ldots w_m\), the tail-dependent term at order two in \(\log g_w\) is
\[
 \left(\sum_{j=1}^{m} c(w_j)r^{m-j+1}\right)
       \left(\sum_{l\ge1} c(z_l)r^{l-1}\right).                   \tag{Gm6}
\]
It comes from the pairs straddling the junction in the log word probability minus the log tail probability. First-order terms vanish by centering.

For these constant-ended tails the calculation passes from finite words to the limit analytically. Near zero, divide the repeated midpoint operator by its continued simple eigenvalue. The complementary block has norm strictly below one at zero and throughout a small complex neighborhood. The repeated factors converge geometrically after this normalization, which cancels in the ratio.

The second parenthesis in (Gm6) changes by a nonzero multiple of \((1-2r)/(1-r)\) at the two expansions. The first parentheses for distinct words differ. Reading from the junction, the first differing coefficient has magnitude four if both digits are present, and all later differences are at most four. If one word has ended its magnitude is two and all later differences are at most two. Thus the leading difference dominates the remaining terms for \(r<1/2\). This gives a nonvanishing analytic test for every pair. Remove the countable union of its null zero sets. Here the elementary real-analytic zero-set fact follows locally by choosing a direction in which some finite derivative is nonzero, applying one-variable isolation of zeros on parallel lines and using Fubini on a countable covering.

For all remaining sensors no two distinct prefixes pass even this one seam test. Hence the affine horizontal map fixes a subinterval and therefore its whole domain, and the graph map fixes every point there. Order reversal would give equality with the complemented law and in particular a fair marginal. This proves GM3. The same witness proves the increasing statement on the slice of mean \(1/2\).

## 5. Exact gluing can give the opposite answer

The exception to GM3 can be large at the level of symmetries. The following construction also gives a new scalar forecast geometry at fixed time, with exactly the dyadic ambiguity.

**Theorem GM4.** There is a family of positive smooth nonconstant binary sensors and fixed heat steps on the circle such that every prefix replacement gives an ambient \(C^1\) correspondence between graph patches. Their scalar forecast factors through the ordinary binary value as a strictly increasing singular homeomorphism onto an interval. The entire conditional future law identifies exactly the same pairs of histories as that scalar. Outside a countable set of family parameters, every increasing ambient \(C^2\) patch correspondence is the identity on the patch.

**Construction.** Use the circle of period \(2\pi\) with normalized volume, and \(K_r e^{ijx}=r^{j^2} e^{ijx}\). Put \(h=\delta\cos x\). For sufficiently small \(\delta>0\) solve for a positive function \(S\) of mean one and a number \(r\) near \(1/2\):
\[
                    K_r(S+h^2/S)=2rS.                            \tag{Gm7}
\]
This is the analytic implicit function theorem at \((S,r,\delta)=(1,1/2,0)\) on continuous functions. The derivative of the left side minus the right side in a centered direction \(u\) and scalar \(b\) is
\((K_{1/2}-I)u-2b\), invertible because the positive minimum of the heat kernel makes the step strictly contracting in sup norm on centered functions. The operator is analytic near this value of \(r\) by its uniformly summable Fourier series. The solution is smooth by the equation. Uniqueness makes \(S\) even and \(\pi\)-periodic, and \(S,r\) are even in \(\delta\). Integrating gives
\[
          S=1+O(\delta^2),\qquad
          r=\tfrac12+\tfrac14\delta^2+O(\delta^4).
\]
The heat time \(-\log r\) is strictly positive and is held fixed for the chosen sensor. Invisible product factors may be added, in particular to give ambient dimension four.

Define the two normalized densities and likelihoods by
\[
       v_\pm=S\pm h,\qquad p_\pm=(S\pm h)/(2S)
\]
with \(+\) corresponding to bit one. The density update is
\[
               F_i v= K_r(p_i v)/\int p_i v .
\]
From (Gm7), \(K_r h=rh\), and \(p_+v_-=p_-v_+\) we obtain
\[
   K_r(p_\pm v_\pm)=r v_\pm,\qquad
       F_+ v_-=F_-v_+.                                           \tag{Gm8}
\]
The constant-tail predictions are \(v_\pm\) by uniform forgetting. The second equality identifies precisely the two states needed for the primary dyadic boundary, and applying any common prefix gives equality at every dyadic pair. Thus the predicted densities, hence all conditional future probabilities, descend continuously to the binary quotient interval. In particular (Gm5) gives every claimed \(C^1\) embedding.

**Strict order.** Write the forecast of the next plus as \(P(x)\) at binary value \(x\). On the even cosine space let \(e_j=\sqrt2\cos(jx)\), \(e=e_1\), \(f_\delta=\cos(x)/S=e/\sqrt2+O(\delta^2)\). Separate centered states into their coordinate along \(e\) and the orthogonal remainder. In the scaled density \(1+\delta u\) the action at \(\delta=0\) is \(u\mapsto K_{1/2}(u\pm e/\sqrt2)\). On a sufficiently large fixed ball the actual maps are uniform analytic perturbations and strict contractions. The derivative blocks at zero have leading factor \(1/2\) and transverse norm \(1/16\). Thus, for a sufficiently large fixed \(C\) and small \(\delta>0\), a secant \(a e+B\) with \(a>0,\ \|B\|\le C\delta a\) stays in the same cone under either common update. Indeed the transverse numerator is bounded by \(O(\delta)a+(1/16+O(\delta))\|B\|\) and the first coordinate below by \((1/2-O(\delta))a\). These bounds apply to derivatives averaged on joining segments. A single change from minus to plus while holding the older tail fixed starts strictly in the cone, by the affine formula at zero. Pairing the unscaled density with \(p_+\) is strictly increasing on these differences.

It follows by finite changes and continuity that coordinatewise ordered pairs give differences in the closed cone. For two lexicographically ordered tails, use the two inner extremal tails at their first split. Their states agree by (Gm8), and each outer comparison is coordinatewise ordered. Hence the cone bound holds for all ordered forecast differences. The descended function is nondecreasing, and strictly increasing because every open subinterval contains a full dyadic cylinder on which a one-digit change gives a nonzero difference. Thus \(P\) is a homeomorphism onto \([1-r,r]\), using (Gm8) and symmetry for the endpoints. Exactly the two expansions of each interior dyadic coalesce. No other histories agree even at the first observation.

**The geometry of the forecast.** Write \(L_w=|P(I_w)|\). There is a constant \(q<1/2\) such that
\[
          L_{1^j}\asymp q^j,\qquad
          L_{w1^j}/L_w\le C_\delta q^j
                \quad\text{for every }w,j.                         \tag{Gm9}
\]
Here \(q\) is the first-coordinate factor at the invariant slope of \(DF_+(v_+)\). To justify the estimates, normalize cone secants to \(e+B\). The slope map after applying the averaged derivative contracts in \(B\), since at zero its norm is at most \(1/8\). It is uniformly Lipschitz in the two initial states, as is the log of the first-coordinate factor. For two secants advanced by common signs, their endpoint discrepancies decay as \(O(\kappa^n)\) for \(\kappa<1\), and their slope discrepancy obeys \(d_{n+1}\le\theta d_n+C\kappa^n\) with \(\theta<1\). Thus the differences of log factors have uniformly bounded sum. The final evaluation by \(p_+\) changes the leading-coordinate comparison by fixed factors by the cone. Comparing a secant on the two extreme states to the fixed derivative direction under repeated plus signs proves the first assertion. Comparing that extreme secant to the secant on the \(1^j\) cylinder through the common word \(w\) proves the second, as in [the width estimates](rigidity.md).

For the sign of \(q-1/2\), the exact derivative on a centered vector \(z\) is
\[
 DF_+(v_+)z=
 \frac{K_r[(1+\delta f_\delta)z]-\delta v_+\langle f_\delta,z\rangle}{2r}.
\]
At zero the invariant direction is \(e\). Its transverse first-order displacement lies only in \(e_2\), since \(f_0e=1/\sqrt2+e_2/2\). The derivative's \(e\)-to-\(e_2\) entry has linear coefficient \(1/32\), while the diagonal gap is \(1/2-1/16\). The normalized invariant vector is consequently \(z=e+\delta e_2/14+O(\delta^2)\) by differentiating the contracting slope equation.

Using \(\langle e,v_+\rangle=\delta/\sqrt2\) gives
\[
 q=\tfrac12+\tfrac{\delta}{2}\langle f_\delta e,z\rangle
          -\frac{\delta}{2r}\langle e,v_+\rangle\langle f_\delta,z\rangle
   =\tfrac12-\tfrac{27}{56}\delta^2+O(\delta^3).
\]
In particular \(q<1/2<r\).

If \(P\) had a finite positive derivative at \(x\), take shrinking dyadic cylinders \(I_w\ni x\). For each **fixed** \(j\), differentiation at \(x\) forces \(L_{w1^j}/L_w\to2^{-j}\), since the inner interval has that relative length and both endpoints are within \(|I_w|\) of \(x\). This contradicts (Gm9) for a sufficiently large fixed \(j\). Monotonicity now gives derivative zero almost everywhere. The same argument applies to
\[
                         A=P\circ F_\mu^{-1}.
\]
Indeed \(\mu(I_{1^j})\asymp r^j\) by (Gm8) and exponential forgetting. By (Gm1), \(\mu(I_{w1^j})/\mu(I_w)\ge c_\delta r^j\). A finite positive derivative of \(A\) at any point would imply a lower bound \((c_\delta/2)r^j\) for the ratios of forecast widths on the corresponding shrinking cylinders, contrary to \(q<r\). Thus \(A'=0\) almost everywhere. This identifies a concrete singular function underlying the vertical derivative of the \(C^1\) prefix embeddings.

**Why \(C^2\) is different.** On any patch where a \(C^2\) ambient equivalence is increasing, its differential along the graph is positive diagonal by GL. The induced vertical function is actually \(C^2\). To check this, write \(G\) for the second ambient component. The function \(G_x\) vanishes along the arc. Its increment measure is \(G_{xx}dx+G_{xy}dF_\mu\), so both coefficients vanish there by mutual singularity, continuity and full support. Consequently the change of \(G_y\) on the arc is \(G_{yy}dF_\mu\). This proves the asserted regularity in the vertical coordinate.

For each fixed word the conditional probability \(g_w\) is a bounded linear functional of the predicted density, by finite likelihood propagation. On the family of densities this makes it Lipschitz in \(P\), since the cone bounds the density distance by a constant times the forecast difference. The same is true of any ratio \(g_v/g_w\), as \(g_w\) stays strictly positive. Thus (Gm5) evaluated at the vertical input \(F_\mu(b_w x)\) is a Lipschitz function of \(A(F_\mu(x))\). The change \(F_\mu(x)\mapsto F_\mu(b_w x)\) is bi-Lipschitz by (Gm1). The ratio as a function of that vertical input therefore has derivative zero almost everywhere, by the result for \(A\). If the correspondence is \(C^2\), this continuous derivative must vanish identically. The ratio is then constant on the entire cylinder in question, that is, for all tails in (Gm5).

It remains to check nonconstancy for distinct words. A constant ratio implies \(\Pr(v\,z)/\Pr(w\,z)\) is that same constant for every finite continuation \(z\), by integrating the corresponding conditional probabilities. Hence the two finite midpoint vectors
\[
                    B_{w_m}\cdots B_{w_1}1,\qquad
                    B_{v_l}\cdots B_{v_1}1
\]
are proportional. Indeed they have proportional inner products with every finite product on the unit, and belong to the span of those vectors.

Apply \(K_r^{1/2}\) and normalize the integral to one. These are the predicted densities after reading \(w,v\) chronologically from the constant prior. Their \(e\)-coordinates are analytic in \(\delta\). For \(w\) the linear coefficient is
\[
           2^{-1/2}\sum_{j=1}^m 2^{-j}(2w_{m+1-j}-1)
\]
by the affine update at zero. All finite words have distinct values, since the numerator after removing the common factor and clearing the denominator \(2^m\) is odd for every nonempty word, and the digits are determined at fixed length. The empty word gives zero. The countable collection of differences therefore has only countably many zeros altogether on a sufficiently small positive parameter interval. Off that set, a constant ratio requires \(v=w\). As in GM3 this forces the whole increasing graph correspondence to be the identity. This proves GM4.

**What is forced.** The sensor and the fixed heat step in (Gm7) are chosen jointly. Once chosen, the exact dyadic gluing, singular forecast function and graph symmetries follow from the ordinary positive-gap word law. The state interval itself does not carry a single-valued continuous deletion at the seam. Identifying its endpoints gives a circle, on which deletion is conjugate by the forecast coordinate to doubling. The quotient is an additional operation, while the conditional future laws distinguish the two endpoints before that operation.

## 6. A sharp Hölder cutoff for every nontrivial prefix replacement

The \(C^1\) versus \(C^2\) distinction in GM4 admits an exact intermediate threshold. In the same example, define for each nonempty word \(w\)
\[
      q_w=\lim_{n\to\infty}L_{w^n}^{1/n},\qquad
      m_w=\lim_{n\to\infty}\mu(I_{w^n})^{1/n},\qquad
      \alpha_*=\inf_{w\ne\varnothing}
        \frac{-\log q_w}{\min\{|w|\log2,-\log m_w\}} .            \tag{Gm10}
\]
These are fixed-observation quantities. In particular \(q_1=q\) and \(m_1=r\).

**Theorem GM5.** One has \(0<\alpha_*<1\). For every \(0<\alpha\le\alpha_*\), every prefix replacement of GM4 is the restriction of an ambient \(C^{1,\alpha}\) diffeomorphism between plane neighborhoods of the corresponding closed subarcs. For \(\alpha_*<\alpha\le1\), outside the same countable set of parameters as in GM4, every increasing ambient \(C^{1,\alpha}\) correspondence of open patches acts identically on the graph.

**Cylinder criterion.** The secant argument in (Gm9) applies to any word in place of \(1^j\). Thus \(L_{uv}\asymp L_u L_v\) uniformly in both words for this fixed experiment. The masses have the same property by (Gm1). For either logarithmic sequence, writing \(a_n\) for its value at \(w^n\), we have \(|a_{n+k}-a_n-a_k|\le C\). Applying subadditivity to \(a_n+C\) and superadditivity to \(a_n-C\) proves the limit of \(a_n/n\) exists and differs from \(a_1\) by at most \(C\). Hence
\[
                      q_w\asymp L_w,\qquad m_w\asymp\mu(I_w)
\]
uniformly in \(w\). All rates in (Gm10) lie strictly between zero and one by the uniform contraction, the lower cone expansion factors, and the conditional probability bounds.

Let \(s(x)=x+F_\mu(x)\), so distances in this coordinate are comparable to Euclidean distances on the graph. Then \(P\circ s^{-1}\) is \(\alpha\)-Hölder exactly when
\[
                     L_w\lesssim (2^{-|w|}+\mu(I_w))^\alpha
                          \quad\text{for all }w .                 \tag{Gm11}
\]
Necessity follows by testing endpoints. For sufficiency stop at the first descendants whose \(s\)-widths are at most a given length \(l\). Their widths are also at least \(c l\) since every child has mass at least a fixed fraction of its parent's mass by (Gm1), and the horizontal lengths halve. Each interval of length \(l\) meets a bounded number of the resulting cells. Summing their forecast oscillations proves the claim. By testing repetitions, (Gm11) implies \(\alpha\le\alpha_*\). The uniform comparisons above give the converse, including equality.

Uniform exponential shrinking shows \(\alpha_*>0\) since the denominator in (Gm10) is at most \(|w|\log2\). If \(\alpha_*\ge1\), (Gm11) would make \(P\circ s^{-1}\) Lipschitz, hence \(dP\ll dx+dF_\mu\). But GM4 gives \(dP\perp dx\) and \(dP\perp dF_\mu\), the latter by transporting the singular variation of \(P\circ F_\mu^{-1}\) back through \(F_\mu\). The two full \(dP\)-mass null sets have full-mass intersection, a contradiction.

**Extension in the plane.** On the source cylinder of a replacement \(w\to v\), use the product correspondence of (Gm5) with its diagonal derivative. Its first entry is constant and the second, \(g_v/g_w\), is Lipschitz in \(P(x)\) by GM4. The original graph distance between tail coordinates is comparable, with constants depending on \(w\), to their graph distance after prepending \(w\) by (Gm1). Therefore the prescribed derivative on the source arc is \(\alpha\)-Hölder for every \(\alpha\le\alpha_*\).

The first-order remainder between endpoints of any subarc is bounded by \(C\) times the chord length to power \(1+\alpha\), by integrating the varying derivative along the arc, whose length is bounded by \(\sqrt2\) times its chord. These are precisely the jet conditions of [Glaeser's Whitney extension theorem, as stated in (1.2) by Azagra and Mudarra](https://arxiv.org/pdf/1912.13317). Apply it to both coordinates. The derivative is invertible on the compact arc, so the extension is a local diffeomorphism nearby. It is injective on some neighborhood of the arc. Otherwise there would be colliding pairs approaching it, and compactness and injectivity on the arc would force a common limit, contradicting local invertibility. This gives the ambient correspondence including the threshold.

**Why no nonconstant ratio can do better.** Let \(R=g_v/g_w\) be nonconstant. In a sufficiently deep cylinder there is a constant \(c>0\) with
\[
             |R(x)-R(y)|\ge c|P(x)-P(y)|                         \tag{Gm12}
\]
for every pair in that cylinder. Here is a proof of this uniform lower bound. The ratio is a quotient of bounded linear functionals of the normalized predicted density, with positive denominator bounded away from zero. For an ordered pair, its secant quotient relative to \(P\) is therefore a uniformly Lipschitz function of the two endpoint densities and the normalized secant slope, for the fixed words and experiment. Explicitly, for \(R=A/B\), densities \(h,h'\) and difference direction \(d\) normalized by its first centered coordinate, the quotient is
\[
              \frac{A(d)B(h')-B(d)A(h')}
                   {B(h)B(h')\langle p_+,d\rangle}.
\]
The last denominator factor stays away from zero in the cone. Across any two secants in a common depth-\(j\) cylinder, both endpoint and slope discrepancies tend uniformly to zero as \(j\) grows, by the common-update estimates of (Gm9). Hence the oscillation of these signed secant quotients tends uniformly to zero.

Some dyadic cylinder has different endpoint values of \(R\) by continuity and nonconstancy. At every deeper level, one of its descendants has an endpoint quotient of magnitude at least the initial magnitude, by telescoping and monotonicity of \(P\). For a sufficiently deep such cylinder, the oscillation bound proves (Gm12).

An increasing \(C^{1,\alpha}\) correspondence restricts to a prefix replacement on a smaller full cylinder, by §4. Its vertical derivative there agrees with \(R\) and is \(\alpha\)-Hölder in the graph distance. If the two words differ, \(R\) is nonconstant off the countable exceptional parameters by GM4. On all descendants of the cylinder in (Gm12), the Hölder estimate now implies (Gm11). Removing the fixed prefix using the two uniform product comparisons proves (Gm11) on **every** word. Thus \(\alpha\le\alpha_*\). Above this value only the identity can occur, completing GM5.

### The alternating orbit gives the exact cutoff

For all sufficiently small parameters of GM4 the infimum in (Gm10) is attained precisely by repetitions and cyclic shifts of \(01\). In particular
\[
     \boxed{\displaystyle \alpha_*=
     -\frac{\log q_{01}}{2\log 2}
       =1-\frac{11\,\delta^2}{36\log 2}+O(\delta^4).}              \tag{Gm13}
\]

Here are the details needed for uniformity over **all** periods. Write digits as \(z_j\in\{-1,1\}\) starting with \(j=0\), and put \(A_a(z)=\sum_{j\ge1}a^j z_0 z_j\). On each infinite past let \(\phi\) be the log first-coordinate factor of the update along its invariant slope and \(\psi\) the log probability of the newest digit given the older tail. The contracting slope recursion in (Gm9) produces this direction by starting at zero slope in the remote past. The same summable discrepancy bound there implies that \(\log q_w\) is the sum of \(\phi\) along the periodic orbit of \(w\), counted for \(|w|\) terms. The analogous fact for \(\log m_w\) follows from bounded variation of the log word probability among tails. Uniformly in a fixed exponential variation norm,
\[
 \begin{split}
   \phi&=-\log 2+\delta^2(A_{1/8}/4-A_{1/2})+O(\delta^4),\\
   \psi&=-\log 2+\delta^2 A_{1/2}/2+O(\delta^4).
 \end{split}                                                      \tag{Gm14}
\]
Indeed, write \(U\) for the scaled state of the older tail, \(U'\) for its update by \(z_0\), and \(Z=e+B\) for the invariant direction at \(U\). Differentiating the scaled recursion gives first-coordinate factor
\[
 \frac{r(1+z_0\delta\langle ef_\delta,Z\rangle)
           -z_0\delta^2\langle e,U'\rangle\langle f_\delta,Z\rangle}
      {1+z_0\delta^2\langle f_\delta,U\rangle}.
\]

At zero, \(\langle e,U\rangle=2^{-1/2}\sum_{j\ge1}2^{-j}z_j\). The linear term of \(B\) is \((\delta/2)e_2\sum_{j\ge1}8^{-j}z_j\), since a slope step has linear recursion \(B_2'=B_2/8+z_0\delta/16\) to this order. Substitution gives the coefficients in (Gm14), using \(\langle ef_\delta,e\rangle=0\) by half-period symmetry and \(r=1/2+\delta^2/4+O(\delta^4)\). Translation by \(\pi\) conjugates opposite signs, and also conjugates the unscaled updates at opposite parameters. Their first-coordinate factors and symbol probabilities are invariant under either operation. This proves evenness in \(\delta\) and invariance under complement. The analytic contraction and slope estimates of (Gm9) persist on a small complex disk, giving common-prefix variation \(O((j+1)\kappa^j)\) for some \(\kappa<1\). Cauchy estimates in a slightly weaker exponential norm prove the uniform remainders, as in [the fixed-step dimension calculation](../dcet-fractals-chaos/dimensions.md).

For a periodic orbit, its correlations \(\overline{z_0 z_j}\) are averages of \(\cos(j\theta)\) under the probability on discrete frequencies given by the squared normalized Fourier coefficients of one period. This follows by expanding the periodic autocorrelation and using orthogonality. Thus the mean of \(A_{1/2}-A_{1/8}/4\) is the corresponding average of
\[
 G(x)=G_{1/2}(x)-G_{1/8}(x)/4,\quad x=\cos\theta,\qquad
 G_a(x)=\frac{a x-a^2}{1-2ax+a^2}.
\]
Since \(G_a'(x)=a(1-a^2)/(1-2ax+a^2)^2\), on \([-1,1]\)
\[
    G'(x)\ge G_{1/2}'(-1)-G_{1/8}'(1)/4
             = 2/27-18/343>0.
\]

Let \(\eta\) be the fraction of adjacent equal signs cyclically. The excess of this mean over \(G(-1)=-11/36\) is at least \(c(1+\overline{z_0 z_1})=2c\eta\) with \(c>0\). For the remainder of \(\phi\) in (Gm14), its mean differs from its alternating value by at most \(C\delta^4\eta\). Indeed compare each tail with the alternating tail starting in its own digit. If the first repeated pair starts at index \(j\), the variation estimate bounds the difference by \(C\delta^4\kappa_1^j\) for some \(\kappa_1<1\), and the fraction of such tails is at most \(\eta\) for each \(j\). Both alternating phases have the same value by complement symmetry.

Hence the mean of \(-\phi\) is strictly minimized on the alternating orbit when \(\delta>0\) is sufficiently small. The denominator of (Gm10) per letter is at most \(\log2\). On the alternating orbit it is exactly \(\log2\), since \(A_{1/2}=-1/3\) and the mean of \(-\psi\) there exceeds \(\log2\). This proves (Gm13), with no exceptional periods. For comparison the constant orbit controls singularity in (Gm9), while the alternating orbit controls the finest ambient regularity of every prefix symmetry.
