# Review of the effective sheets and a first-band ellipse obstruction

28 December 2026. I take [Theorem L](lead_line.md) and the analytic conclusion RL as inputs. **Theorem RQ and Sections 5–7 of [the quotient chapter](review_lead_line.md) pass** for the stated reversible comparison, with \(f\) nonconstant as in L. The number of sheets refers to the effective quotient after the invisible symmetries have been divided out. Simplicity on that quotient is a claim about reached eigenfunctions. It is a claim about the entire original first eigenspace when that entire eigenspace belongs to the observed band.

I obtain a further exclusion.

**Theorem SE.** Suppose a complete first band has a repeated positive eigenvalue and satisfies the one-center hypothesis
\[
                   c_o=\liminf_{R\to\infty}|B_R(o)|/R<\infty.
\]
Then its two-dimensional centered eigenspace cannot trace **any ellipse**, even one whose geometric center differs from the mean. In particular the argument through Section 6 alone gives \(c_o\ge3\) for a repeated first level. Section 7 combines the counting lemma with the independent complex-curve obstruction to exclude repeated observed levels altogether.

The proof below treats shifted ellipses by complex continuation and the centered case by a shortest-path counting argument. The latter upgrades the uniform flat-circle obstruction for this purpose. The ellipse exclusion is independent of the additive-constant refinement in Section 8 of the quotient chapter.

## 1. Quotient and invariance checks

The original component quotient \(Q\) must retain separate components of a scalar level. A regular component at a critical value is compact, since each singular component has a definite tube disjoint from other parts of that level. The short parallel transports of a regular component are compact and open in the respective levels, so they are full components. A singular tube with connected normal sphere bundle contributes one incident branch, and a two-sided critical hypersurface contributes two. A nontrivial normal line bundle has connected sphere bundle and belongs to the first case. Distinct components of the same level have disjoint saturated neighborhoods from these charts. The charts establish the interval or circle alternatives, without a branching vertex of higher valence. The level averaging uses normalized area on each connected leaf separately. Treating a whole level as one leaf would lose the second sheet of the circle case.

When an interval is doubled, its doubled density near a former endpoint is \(\tfrac12|s|^{k-1}J(s^2)\) in a signed coordinate. It is the **square** of the density that is guaranteed analytic on the double. The lifts of all observed eigenfunctions are analytic and even there by RL. The reflection of the double belongs to the stabilizer of the observations and density. Its presence makes the finite-group average even at both glued endpoints. Thus the average of the even lift of a smooth basic eigenfunction descends smoothly through the original caps, even when some group elements move one of the regular endpoints of exponent zero. Off the finite set of endpoint images every term solves the same basic equation. Smoothness after descent then gives the equation everywhere. Hence the averaging projection commutes with heat on the basic space. This argument imposes no independent transmission condition on the singular double.

For the converse, the reached space is reducing for the observed multipliers and the gradient square by the double commutator in L. Their joint bounded Borel calculus applied to the unit therefore gives the \(L^2\)-space of the generated measurable algebra after closure. On an open interval of regular values, label two lifted inverse branches \(s_1(t),s_2(t)\). If their observation tuples, augmented by the gradient square, agree on a set of positive measure, analyticity gives identity on the interval. Equal gradient squares imply \(s_2'=\pm s_1'\), with constant sign by regularity. Thus they differ by a circle translation or reflection. This isometry preserves the observed functions everywhere by analytic continuation. On the chosen arc the equation for the nonconstant eigenfunction gives proportional densities by logarithmic differentiation. Equality up to the same constant extends to the squares of the densities and hence to the nonnegative densities. Their equal total masses force the constant to be one. This checks the inference of a **global** symmetry from a branch identity.

In fact there are only finitely many remaining coincidences. At a critical value a nonconstant real analytic function in a one-dimensional coordinate is locally its value plus or minus a positive integer power of a new analytic coordinate, by factoring the first nonzero Taylor term. Over either side of such a value, the two branches and the analytic tuple therefore extend analytically after using a common root of the distance to the value, taking a common multiple of the two vanishing orders. This works also for regular points over the critical value. Isolated coincidences cannot accumulate there. Finiteness on the remaining compact subintervals follows from analyticity. Removing the finitely many exceptional points and passing to compact exhaustions gives a measurable inverse on the orbit quotient. The effective quotient of the doubled circle is therefore exact in \(L^2\), with no additional unidentified measurable components.

A density zero comes only from a doubled endpoint and is fixed by a reflection. It must project to a quotient endpoint. At any other reflection endpoint the density is positive and even analytic. On an open arc of scalar regular values, inverse change of variables gives positive measures \(j(s_i(t))|s_i'(t)|\,dt\) on the sheets, all mutually equivalent to Lebesgue measure there. Thus the multiplier multiplicity is their essential maximum count. This argument applies to any nonconstant real analytic observed linear combination. The constant probe alone has a point mass and is outside this sheet-count statement.

## 2. First levels and field degrees

The nodal-domain argument in Section 6 uses the variational characterization of the first positive eigenvalue. It applies also at a multiple eigenvalue: a mean-zero combination of two zero-extended restrictions would vanish on the open third domain, contradicting unique continuation. The quotient cannot have more sign arcs than the original space has sign domains, since every path joining different such arcs would project to a path through a zero. On an interval the vanishing of \(jF'\) at each end and the sign of \((jF')'=-\lambda jF\) give strict monotonicity. Writing \(F(s)=F_*+\xi s^2/2+O(s^4)\) at a cap gives \(d((F')^2)/dF=2\xi=-2\lambda F_*/k\) there. On a circle the two simple zeros give two sign arcs, each with one extremum by the same differential equation. The only possible nonidentity symmetry preserving \(F\) is reflection fixing these two extrema. If it does not preserve the other observations and the density, the two sheets both remain in the reached space.

The topological consequence for \(H^1(M;\mathbb F_2)=0\) also checks. The component projection to a circle is locally a smooth submersion including at the two-sided critical hypersurfaces, since its coordinate there is signed distance. Lifting one circuit and closing within the connected fiber gives an element mapping to a generator of the circle fundamental group. A rank-one interval end instead gives a loop with one transverse intersection modulo two by joining the normal endpoints in the connected unit normal cover. Thus either case contradicts the cohomology assumption. In dimension four the six unordered pairs with entries in \(\{2,3,4\}\) lose precisely \(\{3,4\}\) by [Theorem I](../dimensions_20261227/intrinsic_scalar.md), with the equal-leading-density condition retained for \(\{4,4\}\).

For two independent first eigenprobes \(F,G\), the constant weighted Wronskian cannot vanish by ordinary differential equation uniqueness. The degree of the angle is one up to sign by counting the two zeros of \(F\) and using the nonvanishing angle derivative. The signed curvature numerator is \(\lambda(FG'-F'G)\). Strict convexity follows also directly: every nonzero linear combination is a first eigenfunction and therefore has a unique maximum and minimum, so every tangent is a supporting line with a unique point of contact.

In Section 7 the localization for any nonconstant linear combination \(t\) is injective by analyticity and nullity of its level sets. The least field rank among finite-real-codimension subspaces \(W_0\) exists, since the possible ranks are positive integers bounded by the early growth argument in L. Each multiplication \(f_i:W_0\to E/W_0\) has finite-rank image by (RL1). Its kernel has the same field span as \(W_0\), by minimality. This proves invariance of that span under the whole observed polynomial algebra. A nonzero polynomial function acts injectively there, and hence invertibly by finite dimension. This checks (RL8) without assuming all of \(E\) is already a module for the observed field.

For an independent pair modulo constants the substitution \(F=t-bG\) is an automorphism of the two-variable polynomial algebra. Choosing \(b\) with nonzero top coefficient makes the irreducible relation have its full total degree as degree in \(G\). It is primitive over \(\mathbb R[t]\), so the bound over the fraction field is legitimate. In the derivative argument the partial derivative with respect to \(G\) is nonzero modulo the irreducible relation in characteristic zero, hence vanishes at at most finitely many points of the effective base. Locally \(G=H(F)\) with \(H',H''\) rational in the two functions by implicit differentiation. The sign in
\[
           \nu H(F)=\lambda F H'(F)-|dF|^2 H''(F)
\]
uses the nonnegative Laplacian. Vanishing of \(H''\) on an arc would force an affine relation everywhere. This proves recovery of the gradient square on a conull set and therefore separation by the original tuple when there are two independent nonconstant eigenprobes. The Wronskian and simple-root perturbation argument for the size of the band is valid on one local arc. Taking a nearby regular scalar value avoids coincidences with critical values on other arcs. On a circle crossings occur in opposite pairs, giving the stated even rounding.

If \(c_o<3\), the degree bound for the repeated first pair forces an irreducible real conic. A smooth compact embedded oval in such a conic must be an ellipse: the singular options are points or lines, and the smooth unbounded options have only noncompact components. Sections 3–6 below prove the stronger exclusion of every elliptical pair.

## 3. The forced operator on an ellipse

An invertible **linear** change of the two eigenprobes sends their ellipse to a unit circle with center \((d,0)\), for \(0\le d<1\). The strict inequality follows because the mean is zero for a full-support positive probability on the oval. A supporting functional would otherwise be nonnegative with zero integral and hence vanish on the oval. No translation of the eigenprobes is needed. Write the new pair as
\[
                       (d+\cos\theta,\sin\theta).
\]
The angle is a regular coordinate of degree one after orienting arclength \(s\). Let \(\lambda\) be the common first energy and \(j(s)\) the quotient density. The radial and tangential components of the eigen-equation give, with \(p=1+d\cos\theta\),
\[
       \theta'^2=\lambda p,\qquad
       \theta''+(j'/j)\theta'=\lambda d\sin\theta,\qquad
       j(s)=C p^{-3/2}.
\]
Indeed differentiating the first equation gives \(\theta''=-\lambda d\sin\theta/2\). In the angle coordinate the probability is proportional to \(p^{-2}d\theta\) and the operator is
\[
             \mathcal L=-\lambda\big(p\,\partial_\theta^2+
                                           d\sin\theta\,\partial_\theta\big).
                                                               \tag{S1}
\]
Direct substitution gives the original pair at energy \(\lambda\). In particular being off-center does not contradict either the eigen-equation or zero mean.

These weighted circles can in fact occur as smooth complete first-band quotients without the linear-growth comparison. The two independent solutions are first: if there were an eigenfunction of smaller positive energy \(\nu\), choose a linear combination of the pair sharing one of its zeros. In every nodal interval of the lower eigenfunction \(v\), the chosen solution \(h\) has an interior zero. Otherwise arrange both signs positive inside that interval. Then \(j(vh'-v'h)\) has derivative \((\nu-\lambda)jvh<0\), yet it starts nonpositive and ends nonnegative. Both signs of \(v\) occur by zero mean, so this would give at least three zeros of \(h\), including the shared boundary zero, impossible for a line through the origin cutting this ellipse. The two-dimensional ordinary equation bounds multiplicity by two. On the smooth torus with metric \(ds^2+\epsilon^2 j(s)^2 d\varphi^2\), the circle average reduces the Laplacian and has precisely (S1) on its range. The zero-average angular modes have energy at least \((\epsilon\max j)^{-2}\), so choose a fixed \(\epsilon>0\) making this exceed \(\lambda\). Extra small flat factors preserve the same complete first band. Thus the obstruction proved here concerns the microscopic comparison.

## 4. Shifted ellipses have infinitely many independent polar tests

Suppose \(0<d<1\) and complexify the reached space. Write \(z=e^{i\theta}\). Both \(z,z^{-1}\) lie in the complexified observed band with the unit, and the reached space is the full \(L^2\) of this weighted circle. A solution at energy \(\lambda E\) satisfies
\[
     q(z)v''+(z+d)v'-Ev=0,\qquad
     q(z)=\tfrac d2 z^3+z^2+\tfrac d2 z
           =\tfrac d2 z(z-\alpha)(z-\beta),
                       \qquad \alpha<-1<\beta<0 .               \tag{S2}
\]
Derivatives here are in \(z\). In particular \(q>0\) on \((\alpha,\beta)\), and at either of its two negative roots \(a\) one has \(q'(a)=-(a+d)\ne0\). All solution germs will first be based at \(-1\).

### Two unipotent monodromies

Write \(x=z-a,\ b_a=q'(a)\). The exponents at \(a\) are 0 and 2. There is a uniquely normalized analytic solution \(\phi_a=x^2+O(x^3)\). A general solution continued to \(a\) from the open segment has expansion
\[
      v=c_a(v)-\frac{E c_a(v)}{b_a}x+O(x^2)
              +\frac{E(1-E)}{2b_a^2}c_a(v)\phi_a\log x,         \tag{S3}
\]
with the nonlogarithmic remainder analytic. To check existence, the recursion for the analytic solution starting at degree two divides the next coefficient of degree \(n\ge3\) by \(b_a n(n-2)\). Its right side involves only the preceding two coefficients with factors \(O_E(n^2)\), so the power series converges. If \(\mu'/\mu=(z+d)/q\), reduction of order gives the second solution \(\phi_a\int dz/(\mu\phi_a^2)\). Here \(\mu\) has a simple pole times an analytic nonzero factor, so the integral has leading pole of order two and at most a logarithm. Substitution in (S2) at degrees zero and one gives (S3). A choice of logarithm on the approached side affects only the analytic part.

Transport \(\phi_\alpha,\phi_\beta\) to \(-1\) along the segment. A positive loop about \(a\) with stem in the segment acts there by
\[
        M_a=I+2\pi i\,d_a\,\phi_a c_a,\qquad
                       d_a=E(1-E)/(2b_a^2).
\]
Since \(c_a(\phi_a)=0\), this has determinant one. For \(E>1\) it is a nontrivial unipotent with unique invariant line generated by \(\phi_a\).

For \(\mu>0\) on the segment as above, the equation becomes
\[
                     (\mu v')'=E\mu v/q .
\]
At the left endpoint \(\mu\phi_\alpha'\) tends to a strictly positive constant independent of \(E\). While \(\phi_\alpha>0\) this derivative flux is increasing, so \(\phi_\alpha\) stays positive and increases to the other endpoint. Its value there is at least that constant times \(\int_\alpha^\beta\mu^{-1}dz>0\), independent of \(E>0\). The value is finite by (S3). Reversing the segment gives the same conclusion for \(c_\alpha(\phi_\beta)\). Thus the two invariant lines are distinct. Moreover for \(M=M_\alpha M_\beta\),
\[
     \det M=1,\qquad
     \operatorname{tr}M=2-4\pi^2 d_\alpha d_\beta\,
                              c_\alpha(\phi_\beta)c_\beta(\phi_\alpha)
                             \longrightarrow-\infty             \tag{S4}
\]
as \(E\to+\infty\). The real growth estimate along this finite segment is enough. No asymptotic formula for the eigenfunctions on their real circle is needed.

### The pole test and its continuity

Continue germs from \(-1\) by a fixed nonsingular path to the positive real axis and approach \(z=0\) from the right. The linear functional
\[
                             \ell(v)=\lim_{z\downarrow0} z v(z)
\]
on the solution space at each \(E\) is nonzero. Indeed the indicial exponents are \(0,-1\). The analytic solution of value one has a convergent recursion with divisor \((d/2)n(n+1)\) at degree \(n\ge1\). Now \(\mu\) is \(z^2\) times a nonzero analytic factor and reduction of order gives a second solution with nonzero simple polar coefficient and at worst a logarithmic remainder. These assertions hold after any fixed finite word of loops at \(-1\) preceding the final path.

For each such path the functional extends continuously to the heat range \(K\mathcal H\), with norm \(\|K^{-1}u\|_{L^2}\), where \(K=e^{-\tau\mathcal L}\). In this assertion the polar functional is evaluated by actual analytic continuation of the heat vector. The estimates proving this are useful since the pole is outside the initial real circle. Choose an orthonormal eigenbasis. For a unit eigenfunction at \(\lambda E\) the value and first derivative at the base point are bounded by a polynomial in \(1+E\). This follows from the energy identity and (S1), whose coefficients and positive density are smooth and bounded above and below where needed, followed by the one-dimensional Sobolev inequality. On a fixed compact path avoiding the singularities, the equation on \((v,v'/\sqrt{1+E})\) has matrix bounded by \(C\sqrt{1+E}\), giving a bound by a polynomial times \(\exp(C_\gamma\sqrt{1+E})\). The same bound holds on finitely many small overlapping disks following the path by slightly extending the paths in those disks.

For the final approach set \(z=z_0 e^{-t}\) with \(z_0>0\) small, and denote the pullback by \(V(t)\). The system on \((V,\dot V)\) has coefficient matrix
\[
              A_0+R(t),\qquad
              A_0=\begin{pmatrix}0&1\\0&1\end{pmatrix},\qquad
              \|R(t)\|\le C(1+E)z_0e^{-t}.
\]
This follows from \(\ddot V=((z+d)z/q-1)\dot V+E z^2 V/q\). The constant \(C\) is independent of sufficiently small \(z_0\). Using \(\|e^{tA_0}\|\le C' e^t\) for \(t\ge0\), variation of constants and Gronwall applied after multiplication by \(e^{-t}\) give the additional bound \(\exp(C''(1+E)z_0)\) on \(e^{-t}(|V|+|\dot V|)\) times a constant times the initial norm. Take \(C''z_0<\tau\lambda/2\). Then the weighted eigenfunction bounds for \(zv\), including the heat factor \(e^{-\tau\lambda E}\), are square summable uniformly on the final segment. For example the heat trace is finite by restriction of the original closed-manifold heat operator. Thus by Cauchy–Schwarz the heat series continues on all the compact path disks and its polar coefficient can be taken termwise with the asserted continuity. There is no requirement of uniformity over increasingly long words of loops.

## 5. The finite-defect contradiction

Use the complexifications \(E_{\rm row}=\bigcup_R E_R\), \(W=K E_{\rm row}\) of the quotient chapter. By (RL1),
\[
 \dim(E_{\rm row}/W)<\infty,\qquad z^{-1}W\subset E_{\rm row}.
\]
Thus \(W_*=\{u\in W:z^{-1}u\in W\}\) has finite codimension in \(W\). Every continued polar test above vanishes on \(W_*\). Indeed continuation of the second heat vector agrees with \(z^{-1}\) times the continuation of the first one by uniqueness. The finite polar limit for the second implies the first vector has finite value in the limit and hence zero polar coefficient. Since \(W\) is dense in \(K\mathcal H\) for the heat-range norm by density of the row span, continuity forces the span of all these tests on the full heat range to be finite-dimensional. The density here is deliberately in the preimage norm.

There are infinitely many distinct circle energies tending to infinity, by compactness of heat, injectivity and infinite dimension. Choose a sequence of unit eigenfunctions \(v_j\) at energies \(\lambda E_j\) with \(E_j>1\) and the traces in (S4) pairwise distinct. Each eigenfunction belongs to the heat range. At each energy at least one of \(P=I,M_\alpha,M_\beta\) satisfies \(\ell(P v_j)\ne0\), for otherwise the line \(\ker\ell\) would be invariant under both nontrivial unipotents. Pass to an infinite subsequence with the same choice of the loop word \(P\). The entries of the sequences
\[
                       a_{n,j}=\ell(P M^n v_j),\qquad n\ge0,
\]
are evaluations of common path tests, with the matrices interpreted at each \(E_j\). Each column is nonzero and is annihilated under the forward shift by \(X^2-(\operatorname{tr}M(E_j))X+1\), by Cayley–Hamilton. These polynomials are pairwise coprime: subtracting two leaves a nonzero multiple of \(X\), and zero is not a root. Any finite set of the columns is independent. Indeed a polynomial in the shift can be chosen to be the identity modulo one annihilator and zero modulo the others. This contradicts the finite-dimensional span of the tests. It excludes every \(0<d<1\).

## 6. A centered ellipse and linear growth about a single center

If \(d=0\), (S1) is the flat circle with the two phases. We first give the general counting step. For a finite vertex set \(S\) let \(E(S)\) be the span of its evaluation rows \(h_x\). Let \(W_k(v)\) be the span of words of length at most \(k\) in \(M_f K\) applied to \(v\), including \(K\) among the letters. As in [CA](../dimensions_20261227/curvature_general.md),
\[
                 v\in E(B_T(x))\quad\Longrightarrow\quad
                         W_k(v)\subset E(B_{T+k}(x)).            \tag{S5}
\]

**Lemma SE1.** Suppose a connected infinite support graph has arbitrarily large integer radii \(R\) with \(|B_R(o)|\le C R\), \(C\ge1\). There cannot be fixed integers \(s_0\ge1,T\ge0\), a vector \(v\ne0\) and a number \(c>0\) such that
\[
     |B_{s_0}(x)|\le48 C s_0\ \Longrightarrow\
                 v\in E(B_T(x))\quad\text{for all }x,\qquad
       \dim W_k(v)\ge c k\quad(k\ge1).                           \tag{S6}
\]

**Proof.** Every ball is finite by the assumption and connectedness. Take a geodesic ray \(x_i\) starting at \(o\), obtained by nested subsequences of longer shortest paths using finite branching. At one of the specified \(R\ge2s_0\), call an index \(0\le i<\lfloor R/2\rfloor\) good when the volume test in (S6) holds. Each vertex belongs to at most \(2s_0+1\) of the tested balls by its distance from \(o\), and every such ball lies in \(B_R(o)\). Thus
\[
               \sum_i |B_{s_0}(x_i)|\le (2s_0+1) C R.
\]
There are at most \(R/16\) bad indices.

Use the dyadic partitions of the nonnegative integer depths by intervals \([ls,(l+1)s)\) of size \(s=2^j\). A cell means **all** graph vertices with depth in that interval. Consider sizes \(8(T+1)\le s\le R/32\). A full cell within the tested depth range is usable if its middle half contains a good ray index. Its row span then contains the common space \(W_{s/4-T}(v)\) by (S5), because the radius-\(s/4\) ball about that index lies in the cell. The common dimension is at least \(cs/8\).

At most \(R/(8s)\) full cells of size \(s\) are unusable, by the bad-index count. There are \(\lfloor R/(4s)\rfloor\) full parents of size \(2s\), so at least \(R/(16s)\) have both children usable. Put \(D(S)=|S|-\dim E(S)\). When merging two disjoint children their defects add, with the dimension of the intersection of their row spans as an additional summand. Every counted parent therefore adds at least \(cs/8\). All increments at other parents are nonnegative. Summing over nested dyadic merges inside \(B_R(o)\) gives at least \(cR/128\) per eligible size. For example perform the mergers on the full dyadic cells within the tested range in order of increasing size, retaining any unmerged cells and all other vertices before taking the final disjoint union. The number of eligible sizes tends to infinity, contradicting \(D(B_R(o))\le CR\). \(\square\)

Apply this with \(v=1\). On the flat circle take the characters \(z^p,\ p\in\mathbb Z\). The step has multipliers \(e^{-\tau\lambda p^2}\), and the two phase letters give \(\dim W_k(1)\ge2k+1\). The support graph must be infinite since the reached space is infinite-dimensional. A word of length \(2t\) with elementary shifts \(\epsilon_i\in\{0,1,-1\}\) of total zero acts on input frequency \(p\) by
\[
         C_{\epsilon}\exp(-2t\tau\lambda p^2)
                  \big(\exp(-2\tau\lambda p)\big)^S,\qquad
                      S=\sum_{i=1}^{2t}(2t-i)\epsilon_i ,
\]
where \(C_\epsilon\ne0\) is independent of \(p\). Pairing the two extreme weights, then the next two and so on, gives independent signed choices of \(1,3,\ldots,2t-1\) or zero on each pair. Their sums fill the integers from \(-t^2\) to \(t^2\) by induction, as in [C6](../reconstruction_20261226/dimension_count_flat.md). Testing the resulting vectors at any finite list of occupied frequencies of \(h_x\) gives a Vandermonde matrix on distinct positive bases. Consequently
\[
             |B_{2t}(x)|\ge
                     \min\{2t^2+1,\#\operatorname{supp}\widehat h_x\}.
\]
Take one fixed integer \(t>48C\) and \(s_0=2t\). Every site satisfying the small-ball condition in (S6) now has at most \(T=\lceil48 C s_0\rceil\) occupied frequencies. The constant coefficient of \(h_x\) is one, and the constant has the unique heat multiplier one. A polynomial in \(K\) of degree at most \(T\) therefore projects this particular row onto 1 by interpolation on its finite spectrum. By locality \(1\in E(B_T(x))\), giving (S6) and the contradiction. This completes Theorem SE. \(\square\)

The counting argument requires only one fixed test radius, selected after the proposed rooted bound \(C\). It does not assume a uniform growth estimate about arbitrary centers. It also applies to a rank-one instance of [the spectral-layer test SF](singular_filter.md): the separated-layer proof there, at a single fixed sufficiently large \(k\), bounds the layer count of **each** row whose own \(C_0 k\)-ball is linearly small, with an integer ceiling on the radius. Interpolating the constant and using the rank hypothesis of SF at \(1\) again gives (S6).

## 7. Combining the one-center argument with the complex-curve test

**Corollary SE2.** Under the hypotheses of L and the single-center linear liminf, there are no two independent observed eigenprobes of the same positive energy. For a complete observed cutoff all its positive levels must consequently be simple. In particular a complete first band has at most two dimensions including the unit. This does not address unobserved eigenspace multiplicities.

**Proof.** The independent [Theorems O and OR](line_analytic_ode.md) give the complex-curve and spectral inputs. Here are the details permitting application above the first level. Suppose \(F,G\) are two independent observations at common energy \(\lambda>0\). RQ forces the effective quotient to be a circle since the interval spectrum is simple. It has strictly positive analytic density \(j\), and the reached space is the whole weighted circle space. The weighted Wronskian of \(F,G\) is a nonzero constant by ordinary differential equation uniqueness. No assumption about the number of turns of \((F,G)\) is needed. The irreducible polynomial relation from (RL8) supplies a compact connected curve of the two meromorphic functions, as constructed in OR. The differential expressions (O7) and the valuation computation (O8) use only the common eigenvalue and the Wronskian. Thus the continuation equation has only regular singularities, with \(p\) at most simple and \(r\) at most double in the notation \(u''+p u'+\nu r u=0\).

By O a double pole of \(r\) is necessary. At that point \(p_{-1}\) and \(r_{-2}\) are real by (O8). The indicial roots are
\[
                  c\pm\sqrt{c^2-\nu r_{-2}},\qquad
                             c=(1-p_{-1})/2 .
\]
If \(r_{-2}>0\), the monodromy eigenvalue moduli are unbounded along the spectrum, contrary to O. Otherwise put \(\gamma=-r_{-2}>0\). Finiteness of the monodromy pairs implies that the fractional parts of \(\sqrt{c^2+\gamma\nu}\) take only finitely many values. The periodic spectral estimate (O9) gives, on one eigenvalue in each sufficiently high cluster,
\[
       \nu_n=\omega^2 n^2+\overline V+o(1),\qquad
       \omega=2\pi/\operatorname{length}(Q_{\rm eff}),\qquad
       \overline V=\operatorname{mean}\big((\log\sqrt j)'^2\big)\ge0 .
\]
The differences of the square roots converge to \(\sqrt\gamma\,\omega\) in a finite union of translates of the integers, so they are eventually equal to that constant. Their original error from \(\sqrt\gamma\,\omega n\) tends to zero. Squaring the resulting exact equality gives \(c^2+\gamma\overline V=0\). Thus \(j\) is constant.

On this flat circle the two observations span a sine and cosine pair at some integer harmonic \(h\ge1\). Restrict to the subrecord of this pair and the unit. Its reached space has the character basis indexed by \(hn,\ n\in\mathbb Z\), since successive phase insertions give every such index with nonzero heat factors. The proof in Section 6 applies with the index \(n\) and the common energy of the pair. It gives the contradiction using the same support graph. This completes SE2. \(\square\)

**Additional constraint for distinct energies.** Suppose that the effective base is a circle and the observed cutoff is complete. For two independent nonconstant eigenprobes of distinct energies \(\lambda,\eta\), their algebraic continuation must have at least one **irregular** singularity. To see this, use the meromorphic curve of \(F,G\) from their irreducible relation. On a regular arc the shared coefficients \(p,r\) are obtained by solving
\[
                 p F'+\lambda rF=-F'',\qquad
                 p G'+\eta rG=-G'' .
\]
The determinant \(\eta F'G-\lambda FG'\) cannot vanish identically. Otherwise on a smaller arc \(G=C|F|^{\eta/\lambda}\) by logarithmic differentiation with nonzero \(F,G\). In the variable \(F\), one has \(\eta G=\lambda F\,dG/dF-|dF|^2 d^2G/dF^2\), which would give zero second derivative despite \(\eta/\lambda\notin\{0,1\}\). This proves that the coefficients and the squared gradient \((F')^2/r\) are meromorphic. Here the primes are derivatives in the local coordinate of the curve.

If all singularities were regular, O would again require some double pole of \(r\). The local orders \(a,b\) of \(F,G\) there satisfy
\[
       a p_{-1}+\lambda r_{-2}=a(1-a),\qquad
       b p_{-1}+\eta r_{-2}=b(1-b).
\]
Both orders are nonzero since \(r_{-2}\ne0\). If \(a/\lambda=b/\eta\), dividing the two equations by \(a,b\) respectively would give \(a=b\), contrary to distinct energies. The real coefficient system is therefore invertible, giving real \(p_{-1},r_{-2}\). The same spectral argument as in SE2 forces a constant-density circle. Its fundamental pair is then observed by completeness, contradicting Section 6. This proves the necessary irregularity assertion. It does not imply that a model with an irregular singularity is feasible.
