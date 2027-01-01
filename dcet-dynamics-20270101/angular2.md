# A canonical metric Cantor set at every positive heat time

Fix **any** time \(t>0\). Every closed connected Riemannian manifold of positive dimension admits an intrinsic finite-band experiment whose unmarked angular set determines the manifold in sampling units. The experiment can use exactly as many outcomes as the dimension of its complete band, the minimum for linear spanning. A separate two-outcome construction reaches every manifold at the same prescribed time when linear spanning is dropped.

The design compensates for attenuation over half a tick on one finite band. It distributes the slowly decaying modes over the alphabet so that every possible earlier history has a small effect on current branch membership. No late tick, thinning, observation of an extra half tick, generic metric, simple eigenvalue, externally supplied probe, or probability law on the metric set is required.

## 1. Precise invariant

Use probability volume, the nonnegative Laplacian \(L\), \(H=tL\), and \(T=e^{-H}\). These are the unit-time objects of the metric \(g/t\). For a finite positive likelihood alphabet summing to one, let \(p(w)\) denote the stationary probabilities of consecutive words of the heat experiment. The **only** output retained is the abstract compact metric space \(X\) obtained from infinite pasts using
\[
 d(u,v)=\arccos\frac{p(u\,\operatorname{rev}v)}
                 {\sqrt{p(u\,\operatorname{rev}u)\,p(v\,\operatorname{rev}v)}}
 \tag{AC1}
\]
on finite chronological suffixes and taking limits, as in [Theorem M](multiplicity.md). Neither a root, alphabet size, coordinates, symbolic coding, deletion map, sampling measure nor the individual probabilities survive as separate inputs.

**Theorem AC.** The construction in Sections 2–4 assigns a metric Cantor set \(X(M,g/t)\) to each such manifold. The assignment is well defined up to isometry, and
\[
 X(M,g/t)\cong X(M',g'/t')
       \quad\Longleftrightarrow\quad
                 (M,g/t)\cong(M',g'/t')
 \tag{AC2}
\]
by isometries. The metric set determines the deletion dynamics and the entire stationary word law up to a permutation. In particular it recovers every positive-gap measurement of the chosen band, including at other times expressed in tick units. It also determines every lower complete band and therefore its exact DCET dimension problem. The full metric set has positive finite Hausdorff dimension.

The band may need to be large at short times, and the likelihood contrasts may be very small. The construction uses the source manifold to design a measurement and then forgets that design. It does not assert that every prescribed small band contains such a measurement. The estimates concern exact distances.

## 2. A spanning experiment whose past cannot conceal its first digit

List the positive eigenvalues of \(H\) in increasing order with multiplicity, writing \(r_k\) for the corresponding eigenvalues of \(T\), so \(1>r=r_1\ge r_2\ge\cdots>0\). Choose a finite initial list through index \(b\), ending at a whole eigenspace. Require

* the evaluation tuple of that positive band to embed \(M\) smoothly,
* the bound
  \[
      \tau_b=\frac{\big((2/b)\sum_{k=1}^b r_k^2\big)^{1/2}}{1-r}
                     \le\frac1{100}.
  \tag{AC3}
  \]

Take the first such endpoint. Existence in the second condition follows just by Cesàro convergence. For the first, smooth finite spectral sums approximate every smooth function in \(C^1\). One can obtain a smooth embedding into a finite Euclidean space by taking a finite coordinate cover, smooth nonnegative cutoffs positive on smaller sets covering the manifold, and both the cutoffs and each cutoff times its coordinates. Nonzero cutoff values recover the corresponding coordinates. The embedding persists under small \(C^1\) perturbations by local coordinate invertibility on a finite cover and compact separation away from the diagonal. A common finite spectral approximation therefore gives an embedding, and its containing full evaluation tuple embeds too. Removing constants makes no difference here.

Use any real ordered centered eigenbasis \(\phi_1,\ldots,\phi_b\) of the band for now. Section 4 removes the choice. Set \(m=b+1\) and use the vectors
\[
 w_i=\sqrt{\frac2b}\sum_{k=1}^b
         \cos\left(\frac{\pi(i+1/2)k}{m}\right)\phi_k,
                   \qquad 0\le i<m.
 \tag{AC4}
\]
They sum to zero, have norm one and pairwise inner products \(-1/b\) for distinct indices. Indeed the constant column of norm one and the cosine columns with factor \(\sqrt{2/m}\) form an orthogonal matrix by summing the cosines of the sum and difference angles. Removing its constant column and rescaling gives the assertions. In particular their only linear dependence is the sum relation. Crucially every individual coordinate is bounded by \(\sqrt{2/b}\), so
\[
  \sum_{\ell\ge1}\max_i\|T^\ell w_i\|_2
     \le \frac{\max_i\|T w_i\|_2}{1-r}\le\tau_b.
 \tag{AC5}
\]

Write \(s=r_b,\ q=r_{b+1}<s\), \(S=T^{1/2}\), and on this **finite** band put
\[
 f_i=S^{-1}w_i,\quad F=\max_i\|f_i\|_\infty,\qquad
 \epsilon=\frac{\min(1-r,s-q)}{1000 F},\qquad
                  a_i=\frac{1+\epsilon f_i}{m}.
 \tag{AC6}
\]
In particular \(F\ge1\). These are strictly positive, sum to one, have equal marginals and are linearly independent. They span the full band including \(1\), so no smaller alphabet can do this by linear span. The inverse square root here only rescales the coefficients of the likelihoods before the experiment. Every measured word still uses one likelihood at each ordinary tick.

The projective representation of (AC1) has branch operators \(B_i=S M_{a_i} S\) by [Theorem M, Section 2](multiplicity.md). Write rays in their integral-one slice as \(1+\epsilon u\) with \(u\perp1\). The exact update on the centered coordinate is
\[
 U_i(u)=
 \frac{T u+w_i+\epsilon Q S(f_i S u)}
           {1+\epsilon^2\langle w_i,u\rangle},
                  \qquad Q=I-\Pi_0 .
 \tag{AC7}
\]
On \(\|u\|\le2\), subtraction of the affine part gives
\[
    \|U_i(u)-Tu-w_i\|
       \le\frac{2\epsilon F+6\epsilon^2}{1-2\epsilon^2}
       < 0.003(1-r).
 \tag{AC8}
\]
Starting at zero, every finite affine iterate has norm at most \(1+\tau_b\) by (AC5), and differs from its newest \(w_i\) by at most \(\tau_b\). Subtract the actual and affine recursions. Induction using (AC8) bounds their difference by \(0.003(1-r)\sum_{j\ge0}r^j=0.003\), justifying use of the radius-two ball throughout. These bounds pass to infinite pasts.

Return to unit vectors \(x=(1+\epsilon u)/\sqrt{1+\epsilon^2\|u\|^2}\), and use the chord metric \(\ell(x,y)=2\sin(d(x,y)/2)\), determined by the given angles. In the piece \(Y_i\) with newest digit \(i\),
\[
            \|x-(1+\epsilon w_i)\|<0.014\,\epsilon .
 \tag{AC9}
\]
Indeed \(\|u-w_i\|\le0.013\) and the normalization correction is at most \(\epsilon^2\|u\|^2/2\). Consequently
\[
  \operatorname{diam}_\ell Y_i\le0.028\epsilon,\qquad
  (\sqrt2-0.028)\epsilon\le \ell(x_i,x_j)\le(2+0.028)\epsilon
       \quad(x_i\in Y_i,\ x_j\in Y_j,\ i\ne j).
 \tag{AC10}
\]
Every pair in the same piece and only such pairs have chord distance less than **half the diameter of \(X\)**. This gives the partition and its size from the bare metric, without knowing \(b,t,\epsilon\) or even a reference point.

## 3. Recovering the geometry and bounding the fractal dimension

The [image lemma](angular-set.md) now forces the projective maps of all the branches. It uses the strict positivity of their pairings and their self-adjoint positive forms. Since the first-level images are disjoint and each branch injective, deletion is recovered. Shrinking cylinders imply a conjugacy to the full \(m\)-shift and entropy \(\log m\).

To see that this is a genuinely positive-dimensional Cantor set, let \(P\) project onto the centered chosen band inside \(1^\perp\). On the radius-two ball (AC7) gives
\[
                   \|D U_i(u)-T\|\le 5\epsilon F=:\alpha .
\]
Indeed differentiating the numerator contributes at most \(\epsilon F\) beyond \(T\), division changes the leading term by at most \(2\epsilon^2/(1-2\epsilon^2)\), and the derivative of the reciprocal contributes at most \((3+2\epsilon F)\epsilon^2/(1-2\epsilon^2)^2\). Thus the averages of the derivatives on any segment preserve the cone
\(\|(I-P)v\|\le\|P v\|\). On that cone the projected output has norm at least \((s-\sqrt2\alpha)\|Pv\|\), while its complementary part has norm at most \((q+\sqrt2\alpha)\|Pv\|\). The choice (AC6) gives the strict cone inclusion and \(s-\sqrt2\alpha>s/2\). Differences at a first split lie in this cone with projected norm greater than one by the estimates before (AC9).

Consequently distances of histories with common prefix exactly \(j\) are between \(c(s/2)^j\) and \(C(r+\alpha)^j\) with fixed \(c,C>0\). The lower estimate uses the cone at each step, the upper uses the global derivative bound, and unit normalization and its inverse on this slice are bi-Lipschitz with experiment-dependent constants. Uniform independent digits give mass \(m^{-j}\) on each depth-\(j\) cylinder. Balls smaller than the corresponding lower separation meet at most one such cylinder. The mass bound and the covering by all cylinders yield
\[
       0<\frac{\log m}{|\log(s/2)|}
           \le\dim_H X\le\overline{\dim}_{\rm B}X
           \le\frac{\log m}{|\log(r+\alpha)|}<\infty .
 \tag{AC11}
\]
The independent digits are only an auxiliary measure for the lower bound. The actual stationary law is recovered from the geometry and is generally dependent.

For that recovery use the equal-marginal minimization (M5) in [Theorem M](multiplicity.md). It determines the unit, \(T\), the likelihood multiplications and every word probability up to one permutation. The algebra generated by these likelihoods is dense in \(C(M)\) by the embedding condition, so the reached Hilbert space is all of \(L^2(M)\). The unit and multipliers give the full joint compact image of the likelihood tuple, by testing the uniform norm of polynomials or integrating continuous cutoffs. The double commutator with the recovered \(H\) gives the gradient products
\[
             \tfrac12[M_u,[H,M_v]]=M_{\Gamma(u,v)}
\]
in the rescaled metric. This holds on smooth functions, a common dense domain fixed by the powers of \(H\), and the right hand side is bounded. Hence equal data give identical joint images with these extra coordinates included. Identifying the embedded manifolds by the likelihood tuple matches all their cometric coefficients in nonsingular local subtuples. This is an isometry of the metrics \(g/t\) and \(g'/t'\). All spectral cutoffs and all heat words in these units follow. This proves the inverse implication of (AC2) for **every** choice of frame in the construction.

## 4. Making the assignment intrinsic, including at repeated eigenvalues

For a coordinate-free assignment of a single isometry class, it suffices to pick an ordered eigenframe up to isometry. The following rule uses static functions and their first derivatives on the source manifold. It does not search among output laws.

Over the compact product of orthogonal groups giving the ordered eigenframes, take the tuple
\[
       Z_\phi=((\phi_i)_{i=1}^b,\ (\Gamma(\phi_i,\phi_j))_{1\le i\le j\le b})
\]
with all \(b\) functions first, followed by the upper triangular gradient entries in order. List the ordinary monomials in this finite tuple in graded lexicographic order. Minimize their normalized volume integrals successively, each time on the compact set of preceding minimizers. The nested minimizer sets have nonempty intersection. Any two surviving frames have identical joint distributions of their tuples, by polynomial density on a compact box. Full support gives identical images. Their first coordinates embed, so the identification of the images is an isometry by the local cometric argument above. It carries one ordered frame to the other.

For any one manifold a finite initial part of this rule suffices, although no uniform stopping index is claimed. In coordinates relative to any fixed frame the integral of each listed monomial is a polynomial in the change-of-frame entries, by bilinearity of \(\Gamma\). For two variable frames form the differences of these polynomials. The ideals generated by the first \(j\) differences in the polynomial ring on both matrices stabilize by the Hilbert basis theorem. Thus equality on a sufficiently long initial list implies equality throughout. In particular all minimizers through that initial list already belong to the one isometry orbit.

An isometry of the original manifolds carries the frame minimization problems into one another, leaves (AC3) unchanged and therefore gives identical word probabilities in the chosen numbering after aligning the frames. The resulting metric sets are isometric. This proves the forward implication of (AC2).

On a round sphere a shorter rule uses the restrictions of monomials in the ambient Euclidean coordinates, projected in each degree to its spherical harmonics and orthonormalized in a fixed monomial order, omitting zero residuals. All ambient orthonormal frames differ by isometries. On a square flat torus choose any origin and an ordered shortest lattice basis, and use the real Fourier phases in a fixed order within each energy. Translations and signed permutations account for all these choices. In both examples the static moment minimization is unnecessary. At sufficiently late times the first complete nonconstant band already embeds and obeys (AC3), yielding \(d+2\) outcomes on \(S^d\) and \(2d+1\) on the square \(d\)-torus. In dimension four these are six and nine.

There is a sharp distinction between this intrinsic isometry class and requiring the *individual finite family* on a given copy of \(M\) to be preserved by every isometry. A connected isometry group acts trivially on any invariant finite set of distinct functions by continuity. If it is transitive all those functions are constant. Thus the stronger requirement would preclude nonconstant intrinsic finite alphabets even on spheres. The recovered metric class needs no such choice of an absolute orientation.

## 5. A binary version at any fixed time

The large alphabet in (AC6) serves linear spanning. For pure inverse geometry, two effects suffice on every manifold with the same absence of a time restriction.

**Theorem AB.** At every prescribed positive tick there is an isometry-invariant choice, up to isometry, of one balanced finite-band binary sensor on each closed connected positive-dimensional manifold, such that its bare angular set is a complete isometry invariant in sampling units. The set is a Cantor set of positive finite Hausdorff dimension. The recovered law fixes all smooth multiplication and heat data as in [I1](inverse.md). This argument does not make an arbitrary prescribed two-effect measurement sufficient.

**An open supply with good separation.** Choose a sufficiently high complete embedding band as above, enlarged if necessary so that \(s=r_b<1/1000\) and the uniform jets of [I2](inverse.md) through order \(2d\) at two distinct points are available. These properties hold eventually. For the jet requirement, finite spectral sums approximate all smooth functions in all \(C^k\) norms, and the near-diagonal two-point interpolation in I2 follows by replacing the two collapsing evaluation lists by finite Hermite divided differences along their joining line. These conditions are intrinsic. Use the first eligible endpoint and choose a frame by Section 4.

In the centered band take a unit \(w\) close enough to \(\phi_b\) that
\[
             \sum_{\ell\ge1}\|T^\ell w\|
         \le \frac{s}{1-s}+\frac{r}{1-r}\|w-\phi_b\|<1/100.
 \tag{AC12}
\]
Take \(w_0=w,\ w_1=-w\), \(f_i=S^{-1}w_i\), \(m=2\), and use (AC6)–(AC7). The only uses of (AC4) in the geometric estimates were unit norms, separation, the sum relation and (AC5). They all hold here. Thus (AC10)–(AC11) follow with \(m=2\). In particular this is a single measurement at the original tick, with the resulting set determining the two projective maps. The first digit wins over every possible past because its chosen direction has very little total propagated tail.

For almost every such \(w\), \(f=S^{-1}w\) separates by the tuple \(h_0=f,\ h_{j+1}=\Gamma(f,h_j)\) through \(j=2d\) by I2. The invertible linear map \(S^{-1}\) on the finite band preserves null sets, and the exceptional set is conic since rescaling \(f\) rescales the tuple entries by nonzero factors. The same separation holds for the affine binary probability. Equal marginals give its law by Theorem M, and I1 identifies the manifold and probability up to isometry and complement among separating experiments. This already proves existence at every time.

**A deterministic choice if no generic probe is to be supplied.** Choose a closed spherical cap \(K\) about \(\phi_b\) of positive relative area satisfying (AC12), for instance of chord radius \((1-r)/1000\). Use normalized surface measure on it for this selection only. For \(w\in K\) put \(J_w=(h_0,\ldots,h_{2d})\) as above, and let
\[
 d_j(w)=\min_{\operatorname{dist}(x,y)\ge 1/j}
                    \|J_w(x)-J_w(y)\|
\]
with value one if the indexing set is empty. These are continuous functions on \(K\) and are positive almost everywhere. For each \(j\ge1\) take the first positive integer \(n_j\) such that the relative area of \(\{d_j<1/n_j\}\) is at most \(2^{-j-2}\). The compact intersection of \(\{d_j\ge1/n_j\}\) in \(K\) has positive relative area. Select its lexicographically least coefficient vector in the chosen frame by successive minimization on this compact set. Its tuple separates all points. Every rule is preserved when an isometry transports the frame and the metric. Hence the result is well defined up to isometry as claimed.

The binary selection rule is existential and uses countably many separation constraints. The spanning construction of Theorem AC avoids this last selection entirely. Both constructions replace an arbitrary probe by a specified measurement convention, with its isometry class forced by the source. Neither establishes uniqueness of that convention among all conceivable experiments.
