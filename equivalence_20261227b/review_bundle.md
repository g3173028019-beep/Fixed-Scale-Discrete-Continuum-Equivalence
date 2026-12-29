# Independent audit of the graph-growth and torus-bundle arguments

**Verdict.** I found no blocking defect in [GEG](five_genuine_growth.md) or [GEB](five_genuine_bundle.md), including transfer of the reference determinant and the assumptions behind the refined scalar threshold. For a bundle over \(\mathbb T^q\), \(q\ge3\), the prescribed-time assertion uses the base dimension \(q\). The simultaneous-time proof uses the **total** dimension \(d\) for interpolation and requires \(d+2<2q\). In particular the circle-bundle example \(q=3,d=4\) is covered at every prescribed time, with no claim here of a single common residual set over all times in that borderline case.

Section 4 gives a consequence for prescribed negative spectral floors. The same generic **individual** smooth record infimum is \(\max\{b_2,K_{5/2}^{\ell}(b)\}\) under \(P\ge\ell I\), simultaneously in \(-1\le\ell\le0\) wherever the underlying entropy exclusion is established.

## 1. Counting a graph ball with its actual transition parameters

Fix a root \(x\) with probability at least \(1/M_0\), an upper gap \(\kappa>0\) on the orthogonal complement of constants, and the common growth and moment bounds of GEG. Shrink \(\kappa\) to at most one if needed. The lazy step \(D=(I+P)/2\) gives
\[
   \pi(B_R(x)^c)\le
   \|D^R({\bf1}_x/\pi_x)-1\|_2^2
       \le M_0(1-\kappa/2)^{2R}.
\]
This uses support of \(D^R\) inside the radius-\(R\) ball, and allows spectrum at \(-1\) for the original step. Conditioning on the initial site of the three-reading formula at time \(-i\) is legitimate even when \(G\) is not a transition eigenvector. With \(i,j\le J\le R\), paths started inside \(B_R(x)\) stay in \(B_{3R}(x)\). Hence the substochastic compression to that larger finite set computes the retained path sum with no boundary error. The discarded events from the exterior initial mass and the readings above \(e^R\) cost exponentially little by Hölder and the fixed \(L^p\) bound for some \(p>5\).

Write \(m=|B_{3R}(x)|\) and \(e'\) for its internal positive off-diagonal edge count. For \(m+e'=O(R^a)\) the endpoints of all edges, the root label and the retained subset of initial sites cost at most \(\exp(O(R^a\log R))\) discrete choices. There are at most \(2e'+m\) directed transition entries including holds, plus \(O(m)\) masses and clipped values. For two admissible boxes of the same pattern at entrywise distance \(\delta\), the supremum operator norm of the transition difference is at most \(m\delta\), and powers through \(J\) differ by at most \(Jm\delta\) by telescoping. The initial law difference costs at most \(m\delta\) in total variation up to normalization convention. Consequently the maximum array error is at most \(C(1+R)^{a+1} e^{5R}\delta\). Choosing admissible representatives in occupied boxes of mesh \(e^{-C'R}\) gives the asserted \(\exp(O(R^{1+a}))\) cover at exponentially small radius, including for the projected closure. No uniform bound on maximum degree is needed for that count.

For the contradiction, the entropy cost may be enlarged to exponent \(a\ge1\) when the hypothesized exponent is smaller. On a torus the strict inequality \(a<2d/(d+2)\) permits \(d\epsilon/2<\sigma\) and \(a(d+\sigma+2+\epsilon)<2d\) simultaneously. Thus \(R^a=o(n_0)\) and \(H_*=o(R)\) in [the angular proof](five_genuine_angular.md). The extra common interpolation list costs \(O((1+E_*^{d/2})R)\) in the logarithm, absorbed by \(O(R^{1+a})\). The projected image lower bound \(\exp(cRn_0)\) from [GE](five_genuine_entropy.md) is incompatible with the graph cover. The same argument on bundles uses the base row count \(n_0\asymp K^{2q}\), giving the two exponents recorded in GEG. Fixed-time tests need no interpolation list.

An individual violation of the limsup bound at any positive-mass root would furnish a rational exponent strictly between that limsup and the threshold, a finite integer root-mass bound, and an integer growth constant absorbing all finitely many initial radii. These choices and the gap and moment bounds range over countable families. Thus the Baire conclusion holds for every root at once without any countable enumeration of possible graphs. If a ball is infinite the asserted lower bound already holds. In bounded degree \(E_x(R)\) is at most a constant times \(V_x(R)\). In a separated Euclidean placement, packing supplies this degree bound and \(V_x(R)=O((1+R)^n)\). For \(d=4\) the graph exponent is \(4/3\), hence \(n\ge2\). No claim of Euclidean sufficiency follows from it.

## 2. The bundle lift and the first spectral branch

Let \(\pi:M\to\mathbb T^q\) be the given bundle and \(k=d-q>0\). If the original vertical metric has fiber volume \(v(x)\), multiplying it by \(v(x)^{-2/k}\) makes that volume one smoothly. Write the normalized vertical density as \(\omega\). Transport by a lift of a base coordinate field is a diffeomorphism between nearby fibers. The variation \(\sigma_i\omega\) of the density under that transport has zero fiber integral because the total volume is constant. Solving \(\Delta_h v_i=\sigma_i\) in zero-mean functions and adding \(\nabla_h v_i\) to the lift cancels the variation, since the positive Laplacian has \(\operatorname{div}_h\nabla_h=-\Delta_h\). Adding the mean projection to the family of Laplacians gives invertible operators between fixed-order Sobolev spaces in each local trivialization. Smooth coefficient dependence, the inverse operator formula and elliptic regularity give smooth solutions. Uniqueness of the zero-mean solutions ensures that these glue on overlaps. Using densities accommodates nonorientable fibers.

Call the fixed vertical scale \(\delta_f>0\) to distinguish it from the Fourier parameter. The lifted cometric is the sum of the base cometric in the corrected horizontal frame and \(\delta_f^{-2}h^{-1}\) in the vertical space. In any bundle chart the frame change from the coordinate lifts to the corrected lifts is block triangular with determinant one. The volume density is consequently the base volume density times \(\delta_f^k\omega\), giving product disintegration after normalization. With \(\bar u\) the fiber average, preservation of \(\omega\) gives
\[
           \partial_i\bar u=\int_{\pi^{-1}(x)} H_i u\,\omega .
\]
Thus the total energy pairing between \(f\circ\pi\) and \(u\) equals the base pairing between \(f\) and \(\bar u\). This verifies exact intertwining of the Laplacians on all basic functions. It requires no commutation of the horizontal lifts. Lifts of the base eigenbasis span a reducing subspace, and the orthogonal complement consists of the fiberwise mean-zero functions. Its energy is bounded below by the vertical energy, hence by \(\delta_f^{-2}\inf_x\lambda_1(h_x)\) times its squared norm. Fiber connectedness and compactness of the base make the infimum positive by local form comparison. A single fixed \(\delta_f\) therefore places that spectrum above 4, leaving the simple split first branch of the base as the full first branch near the split endpoint.

## 3. Why the determinant on the base applies to all total-space metrics

The lifting map is affine in the cometric, with fixed vertical term. Extracting coefficients by the pulled-back coordinate one-forms and reinserting the varied horizontal matrix defines a linear vector field on arbitrary total-space cometrics. Its restriction to the lifted family is the derivative of the affine lift in the base Fourier direction. The fixed smooth lift fields cost constants in each chosen \(C^j\) norm. The only frequency-dependent losses are polynomial, as required in the derivative and Cauchy bounds.

Each lifted filtered pairing agrees exactly with the base pairing, since the first eigenfunction, its square, all applications of the heat step and multiplication in the central slot stay basic. Differentiating this identity along the lifted direction fields gives the determinant identity up to the common first-eigenfunction sign, removed by squaring. Any collision of a high base eigenvalue with a vertical eigenvalue is harmless. Neither the heat polynomials nor this differentiation require a simple high eigenvalue on \(M\).

Starting from an alleged open set in **all** metrics, the simple-first path argument is used on the total space. Adding the small horizontal endpoint differences along that path leaves its initial subinterval in the open set and preserves full first simplicity through a uniform neighborhood of the split endpoint. For the resulting real split and Fourier parameters, the far endpoint is precisely a lifted cometric, so the squared determinant can be identified with the base value. Continuing the latter in the even symmetry space takes place entirely on the base. In particular no reflection of the torus is assumed to extend to a bundle automorphism. The argument is local in the parameters and does not shrink the vertical scale during the comparison.

At a fixed time the polynomials of [GEA, Section 2](five_genuine_angular.md) are chosen at that time. Their degree and estimates then use the base exponent \(q\), and total-space elliptic regularity requires only a sufficiently large fixed differentiability index depending on \(d\). For a variable time the interpolation list must instead include the eigenvalues of arbitrary nearby total-space metrics. Its length is \(O(E_*^{d/2})\). The choices
\[
       d\epsilon/2<\sigma,\qquad d+\sigma+2+\epsilon<2q
\]
give \(E_*^{d/2}=o(L_0)\), \(H_*=o(R)\), \(R=o(K^{2q})\) and \(K^q\log K=o(R)\). The larger shift spacing \(K^{d+5}\) preserves the row-pole calculation and makes the high-frequency error negligible. For graph growth exponent \(a\ge1\), replace the second condition by \(a(d+\sigma+2+\epsilon)<2q\), possible whenever \(a<2q/(d+2)\). For fixed time the corresponding inequality is \(a(q+\sigma+2+\epsilon)<2q\), giving \(2q/(q+2)\). At \(d+2=2q\) the simultaneous argument has no such positive slack.

## 4. Individual-record threshold and extension to signed spectra

The threshold uses the full first-band records **through** five, including the cubic and the residual fourth moments. The fifth-array entropy exclusion alone allows a more general \(G\) without an eigenprobe hypothesis. The threshold consequence requires the competing probes to be exact real unit eigenprobes of the prescribed \(b=e^{-\tau\lambda_1}\), with common upper complementary bound \(\theta<b\) off \(1,G\). Spacing and a finite jump bound must be common across the fitting family. The bounds can be chosen for each proposed \(\theta\) and time, independently of the finite list and tolerance. The upper construction does not furnish arbitrary previously fixed small jump bounds. No equality case at the infimum follows.

**Corollary GBF.** On the generic sets of GE, GEA or GEB, with their respective time quantifiers, impose the spectral floor \(P\ge\ell I\), \(-1\le\ell\le0\), on reversible line competitors. Then the individual-record infimum for exact or arbitrarily accurate finite-list fitting is
\[
                 \max\{b_2,K_{5/2}^{\ell}(b)\},                  \tag{GB1}
\]
where \(K_p^\ell\) is defined by [SPF](review_spectral.md). This includes the positive semidefinite formula at \(\ell=0\) and the unrestricted reversible formula with \(D_{5/2}(b)\) at \(\ell=-1\). The result remains valid for probes unbounded in an individual model when all tested words are absolutely integrable.

**Proof.** Intersect with the residual class of [EC](../dimensions_20261227/generic_cyclicity.md) on the total manifold. The square of the first eigenfunction then has infinite spectral support and nonzero projection at the second energy. These conditions hold independently of \(\tau\). The upper fitting assertion for every strict \(\theta\) above (GB1) and below \(b\) is [SPF5](review_spectral.md), or [PS5](lead_spectral.md) in the positive semidefinite class. Take the actual prescribed smooth fifth entries in that construction.

For necessity consider a sequence fitting increasing finite prefixes with errors tending to zero. Include the cubic and the fourth word at waits \((1,2,1)\) from the start. The latter equals \(b^2\|P(G^2)\|_2^2\) and is at least \(b^6\|G\|_4^4\) by Jensen. For unbounded probes this follows by conditioning on the two intermediate states using the exact eigen-equation, then by reversibility and nonnegative integration. Thus a common fourth-moment bound follows from the data. For each model the complementary spectral measure of \(G^2\) is positive on \([\ell,\theta]\). Its moments after subtracting the unit and observed contributions satisfy
\[
       \int t^{2j+1}\,d\mu(t)\le\theta\int t^{2j}\,d\mu(t).
\]
Passing to the fit limit at fixed \(j\) and then taking the smooth ratio limit gives \(\theta\ge b_2\). The even-to-odd choice is valid regardless of negative spectrum.

Now suppose \(\theta<K_{5/2}^\ell(b)\). The sharp function is the maximum of \(D_p(b)\) and
\[
          \ell+(1-\ell)S_p\big((b-\ell)/(1-\ell)\big)
\]
by the two lower bounds and sharp examples of SPF. It is continuous and decreasing in \(p\). Choose \(5/2<p<3\) with \(\theta<K_p^\ell(b)\). If a competitor has finite critical exponent \(2s=\sup\{v:G\in L^v\}\le2p\), then \(s\ge2\) by the fourth-word bound. Apply [PT](five_tails_sign.md) to \(P\) and separately to the positive semidefinite stochastic step \((P-\ell I)/(1-\ell)\). Their complementary upper bounds are \(\theta\) and \((\theta-\ell)/(1-\ell)\), respectively. The eigenprobe and its critical integrability exponent are unchanged, with the prescribed eigenvalue shifted in the second test. Thus \(\theta\ge K_s^\ell(b)\ge K_p^\ell(b)\), a contradiction. In particular each probe has a finite \(2p\)-moment before the following uniform estimate is applied.

Splitting the SPF Rayleigh bound off the unit and the observed probe gives
\[
  (K_p^\ell(b)-\theta)\|G\|_{2p}^{2p}
    \le (1-\theta)\big(\|G\|_p^{2p}
                     +\|G\|_4^2\|G\|_{4p/3}^{2p}\big).
\]
Since \(4p/3<4\), the right side is uniformly bounded. There is therefore a common norm bound at an exponent greater than five and a common upper gap off constants because \(b,\theta<1\). Removing the two known exterior factors \(b\) from the fifth words puts the smooth array in the entrywise closure excluded by the applicable entropy theorem. This contradiction proves (GB1). The entropy class excluded there is independent of the spectral floor, so the same residual set suffices for all \(\ell\). \(\square\)
