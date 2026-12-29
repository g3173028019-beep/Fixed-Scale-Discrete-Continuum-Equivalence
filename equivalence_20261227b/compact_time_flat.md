# One-time sparsity for arbitrary flat quotient bands

27 December 2026. This note transfers the one-time bounds of [KM](../dimensions_20261227/kernel_mixed.md) and [KP](../dimensions_20261227/kernel_planes.md) to one arbitrary real Fourier sum and the unit. Individual phase observations are unnecessary. The main step is to remove the orbit sums from a family of auxiliary frequency filters at a cost bounded independently of the word length. A finite list of fixed diagonal transformations of the **output vectors** suffices for the dimension estimate. These transformations need not be observations.

## 1. Statement and implications for time intervals

Work in the reduced frequency lattice \(\Gamma\simeq\mathbb Z^r\) of [SQ](stencil_quotient.md) with \(r\ge1\). Thus \(K\chi_p=e^{-Q(p)}\chi_p\) for a positive-definite quadratic form \(Q(p)=D(p,p)\), including the one specified time. Let
\[
        f=\sum_{s\in S} c_s\chi_s,\qquad c_s\ne0,\qquad
                 S=-S,\quad \langle S\rangle_{\mathbb Z}=\Gamma
\]
be a real centered observed combination. In a finite real list use a generic combination so that \(S\) is the entire joint nonconstant support. Write \(h_x\) for the reached site rows, identified with Fourier coefficient sequences in these coordinates. The proof uses only the uniform bounded degree and the propagation
\[
     K h_x,\ M_f K h_x\in \operatorname{span}\{h_y:y\in B_1(x)\}.
 \tag{CTF1}
\]
In particular it applies to every one-time full positive-gap comparison on a closed flat quotient, by [Q1](../dimensions_20261227/duality_max_quotients.md). It does not require a common stencil, absence of compact null vectors, positivity of the spectrum, or a holding floor.

Let \(U(p)=e^{-Q(p)}\), \(X^w(p)=e^{2D(p,w)}\), \(T_v h(p)=h(p-v)\). Write \(X_i=X^{e_i}\). Define \(m\) to be the largest cardinality of a subset of \(U,X_1,\ldots,X_r\) whose Laurent monomials are independent to arbitrarily high degree on single row supports. Precisely, for each finite exponent bound all monomials of that subset through the bound must be independent on the support of some one row, which may depend on the bound. This is the definition of KM.

**Theorem CTF.** If \(m\ge1\), the uniform ball counts have the lower bounds
\[
 \sup_x|B_k(x)|\ \ge\
 \begin{cases}
      c k^{r+2m} &\text{if a maximizing subset uses only the }X_i,\\
      c k^{r+2m-1} &\text{otherwise}
 \end{cases}
 \qquad(k\text{ sufficiently large}).
 \tag{CTF2}
\]
Consequently a uniform growth bound \(o(k^{r+3})\), even along an unbounded sequence, forces **uniformly bounded Fourier support cardinalities** of all rows. This implies uniformly bounded numbers of reached energies. The latter implication holds in particular at Euclidean dimensions \(r+1\) and \(r+2\) under positive separation and bounded jumps. At \(r+1\) no external arithmetic theorem is needed. The extension through \(r+2\) uses the geometric zero-set argument in KP, with the usual uniform nondegenerate exponential-equation bound there.

For a complete four-dimensional flat quotient band of visible rank four, a one-time model in dimension five with a uniform holding floor therefore gives an interval of mixed times and a common identification on the very same sites, by [DI](degree_times_interval.md). The interval can be at later times. The assertion holds also in dimension six. For rank three it applies at matching dimension four and also in dimension five. The result concerns the intrinsic visible rank \(r\). It gives no universal bound in terms of a larger ambient smooth dimension when small unobserved factors can be adjoined. The model-specific compactness obstruction of [CR](compact_reservoirs.md) and the spreading estimates of [CE](compact_equality.md) address a different regime, where the rows on a phase torus cannot have bounded Fourier support.

## 2. Removing a finite initial displacement without a dictionary

Write \(U\) also for multiplication by \(U(p)\) on sequences, so \(K=U\) there. Work with the Laurent ring in \(U,X_i\) over \(\mathbb C\). We use the fixed finite difference set \(\mathcal D=(S-S)\setminus\{0\}\), and the group \(G=\{\gamma\in O(D):\gamma S=S\}\). It is finite since \(S\) spans. Fix any constant \(T_0\ge1\). The following finite list of operations will move each frequency into a chamber with initial margin \(T_0\).

For one letter \(s\in S\), set \(q=p+s\) and introduce the polynomial in \(z\)
\[
      \prod_{s'\ne s}(z-U(q-s'))=\sum_{i=0}^{|S|-1} d_i(q) z^i .
\]
Each \(d_i\) is Laurent in \(U(q),X(q)\), with no negative powers of \(U\), since \(U(q-s')=e^{-Q(s')}X^{s'}(q)U(q)\). Direct expansion gives the **sequence identity**
\[
 \sum_i d_i(q)(M_f K^{i+1} h)(q)
       =c_s U(p)\prod_{s'\ne s}\big(U(p)-U(p+s-s')\big)\,h(p).
 \tag{CTF3}
\]
The coefficient is nonzero precisely when this step is admissible in Q2. All displayed operators act on unrestricted sequences by finite coordinate operations.

For a path of finitely many letters, apply (CTF3) at the final step to every earlier word and multiply by the earlier coefficients evaluated at the preceding frequency. Iteration gives
\[
      \sum_{W} P_W(q)(Wh)(q)=B(q)h(q-\delta)
 \tag{CTF4}
\]
for its displacement \(\delta\), with \(W\) words in \(K,M_fK\) of length at most the path length times \(|S|\). The coefficients are Laurent polynomials with only nonnegative \(U\)-powers, because shifting a frequency preserves this property. The nonvanishing of \(B(q)\) holds on every path admissible from \(p=q-\delta\). The empty path is allowed. By [Q2](../dimensions_20261227/duality_max_quotients.md), taking all paths through a fixed length depending on \(T_0\) ensures that for every \(p\) at least one such path has \(B(p+\delta)\ne0\) and
\[
                  |D(p+\delta,b)|>T_0\qquad(b\in\mathcal D).
 \tag{CTF5}
\]
This is a finite list of identities, not an application of a different observed function at each frequency.

## 3. A fixed output transformation removes the orbit ambiguity

Fix any constant \(C_0\) to bound the endpoints and a second constant \(C_1\) to bound variable Laurent exponents. For every nonempty open chamber specified by signs of all pairings with \(\mathcal D\), choose an interior lattice vector \(b_*\) and a fixed string of letters adding to \(b_*\). Such choices exist by openness, rational density and generation by \(S\). Use one common large integer \(B_*\). For integer \(k\ge1\) consider endpoints
\[
                    v=B_* k b_*+a,\qquad \|a\|_\infty\le C_0 k .
 \tag{CTF6}
\]
For each endpoint use the moving template of [SQ Section 3](stencil_quotient.md), now with the initial margin in **all** directions of \(\mathcal D\). In application order take \(B_* k\) repetitions of the string for \(b_*\), then the usual middle template, then any chosen string for \(a\) of length \(O_{C_0}(k)\). As there, replace each outside letter by its block with the zero-sum comparison prefix. A uniform multiple of \(k\) bounds the entire length. The usual middle has zero total sum, consists of \(k\) blocks for each signed letter, and allows a variable exponent cube of any prescribed fixed multiple of \(k^2\).

For specificity the comparison at positions \(i<j\) of the written list \(v_i\) of letters at bounded separation tests
\[
 2D\Big(q+\sum_{\ell>j}v_\ell,v_i-v_j\Big)
       +Q(v_i)-Q(v_j)+2D\Big(v_i,\sum_{i<\ell\le j}v_\ell\Big).
\]
The local remainder and excluded roots are bounded uniformly. During the initial string repetitions all complete strings increase each signed pairing, and a partial string costs a fixed amount. The excursion throughout the middle and the last string costs \(O_{C_0}(k)\) in each pairing. Choosing \(B_*\) first to dominate these excursions, and then \(T_0\) to dominate the fixed partial-string losses and the excluded differences, keeps every distinct-letter comparison off its excluded roots for every \(q\) satisfying (CTF5) in this chamber. The equal-letter comparisons omit the actual root by definition. These choices are independent of \(k\) and \(C_1\), since the variable times between letters do not affect the sums of frequencies in the comparisons.

Write \(z(q)^w=X^{-w}(q)\). By the schedule computation of [Q3](../dimensions_20261227/duality_max_quotients.md) and SQ (6), each fixed endpoint has a Laurent polynomial \(H_v(q)\) in \(X\), nonzero at every such \(q\), and nonzero scalars \(\alpha_{\gamma,v}\) for which
\[
  \sum_{\gamma\in G}\alpha_{\gamma,v}\,T_{\gamma v}
      \big[U^N H_v(\gamma^{-1}\cdot)
                  F(z(\gamma^{-1}\cdot))\,h\big]
 \tag{CTF7}
\]
is a linear combination of words of length \(N=O(k)\) on \(h\) for all Laurent polynomials \(F\) with coordinate exponents bounded by \(C_1 k^2\) plus any fixed extra slack. The shifts \(T_{\gamma v}\) apply to the whole bracket. The coefficient products need not agree across images. Pad the inputs by powers of \(K\) as necessary so that \(N=N(k)\) is common to all endpoints. The \(H_v\)'s can differ among endpoints but are independent of \(F\). All their exponent sets are finite at fixed \(k\).

At an output frequency \(p'\), put \(q=p'-\gamma v\) in a summand of (CTF7). The argument inside \(F\) is \(z(\gamma^{-1}p'-v)\). For any fixed exponent \(u\), replacing \(F\) by
\[
                     e^{-2D(v,u)} z^u F(z)
\]
therefore multiplies that summand by \(z(\gamma^{-1}p')^u\). For each \(\gamma\ne1\) choose \(s(\gamma)\in S\) moved by \(\gamma\). Use the polynomial in \(Z\)
\[
        \prod_{\gamma\ne1}
               \big(Z^{s(\gamma)}-z(\gamma^{-1}p')^{s(\gamma)}\big)
                   =\sum_{u\in \mathcal U} d_u(p') Z^u .
\]
The finite set \(\mathcal U\) and the output diagonal functions \(d_u\) are **independent of \(k\), \(v\) and the row**. The empty product is one. Apply the corresponding substitutions in (CTF7), multiply their outputs by \(d_u(p')\) and sum. Every image except the identity vanishes. After removing \(\alpha_{1,v}\), the result is
\[
                \Theta(p')\, T_v[U^N H_v F(z) h](p'),\qquad
  \Theta(p')=\prod_{\gamma\ne1}
     \big(z(p')^{s(\gamma)}-z(\gamma^{-1}p')^{s(\gamma)}\big).
 \tag{CTF8}
\]
By the signed margin above, \(\Theta(q+v)\ne0\) whenever \(q\) is regular as in (CTF5) in the chosen chamber. Here one may increase \(T_0\) by one to cover the complete endpoint. The diagonal functions need not be bounded on \(\ell^2\). They act on sequences, and the dimension of the sum of their images of any finite-dimensional span is at most \(|\mathcal U|\) times its dimension.

## 4. A finite list of ordinary shifted families

Insert (CTF4) into (CTF8). More precisely, for a preconditioning path and a chamber, at the intermediate frequency \(q\) expand each \(P_W(q)\) in monomials \(U(q)^j X^l(q)\). The nonnegative power \(j\) can be implemented by using \(K^j Wh\) as input in (CTF8). The \(X^l\) factor is supplied by \(F(z)\). Thus, with \(0\le t\le k\) and \(\|w\|_\infty\le C_1 k^2\), all the vectors
\[
          \Theta\, T_v[U^{N+t} X^w H_v B\, T_\delta h]
             =T_{v+\delta}[P_v\,U^{N+t}(\cdot+\delta)
                                      X^w(\cdot+\delta)\,h]
 \tag{CTF9}
\]
belong to a common space of dimension at most
\[
                    |\mathcal U|\cdot |B_{C_2 k}(x)|
\]
when \(h=h_x\). Indeed every extra factor in \(F\) for (CTF4) and (CTF8) has bounded degree, so fixed extra slack in Section 3 suffices. All inputs have length \(O(k)\) in (CTF1). Here
\[
              P_v(p)=\Theta(p+\delta+v) H_v(p+\delta)B(p+\delta)
\]
is a Laurent polynomial in \(U,X\), fixed for the endpoint and independent of \(t,w\). For fixed \(k\) the path and chamber choices form a finite family of patterns. For **every** lattice point \(p\), one pattern has
\[
             P_v(p)\ne0\quad
         \text{for all }\ v=B_* k b_*+a,\ \|a\|_\infty\le C_0 k.
 \tag{CTF10}
\]
This follows from Q2 and the uniform margin. It avoids any need to choose a trajectory separately for every member of a row. In particular the products of the \(P_v\)'s over the finite endpoint list, one product per pattern, have no common zero on the frequency lattice.

## 5. Interaction with the prime argument of KM

We recall the precise inputs from [KM Sections 2–3](../dimensions_20261227/kernel_mixed.md). Their only row propagation hypothesis is the uniform bounded expansion of \(Uh\) in the row family, which follows from (CTF1). Neither individual phase propagation nor any particular observed multiplication is used there. The following notation distinguishes our finite symmetry group \(G\) from the subgroup of translations below.

Use the ultrapower field \(\mathbb F\) and all ultraproducts of rows \(\mathcal H_*\). Work over the Laurent ring
\[
              \mathscr R=\mathbb F[U^{\pm1},X_1^{\pm1},\ldots,X_r^{\pm1}]
\]
on unrestricted sequences in the ultrapower. Write \(\sigma_a\) for conjugation by \(T_a\). Form the module generated by all translated rows. KM gives a prime \(\mathfrak p\) of transcendence degree \(m\) containing the annihilator of a row \(h_*\) and preserving independence of the chosen maximal generator subset. In its localization this module is a vector space over \(K=\operatorname{Frac}(\mathscr R/\mathfrak p)\), and \(h_*\ne0\). The number of distinct primes of this degree above the annihilator of any one row is bounded by a uniform constant \(C_*\). In particular with
\[
             S_0=\{a\in\Gamma:\sigma_a\mathfrak p=\mathfrak p\},
                   \qquad s_0=\operatorname{rank}S_0 ,
\]
each row survives at a uniformly bounded number of the distinct primes \(\sigma_a\mathfrak p\).

If \(s_0>0\), write \(L_0=\{w:D(w,S_0)=0\}\cap\Gamma\). By (KM2) there is a field \(F_0\) generated by the \(X^{L_0}\) classes such that
\[
         K=F_0(U,Z_1,\ldots,Z_b)
\]
with the displayed variables algebraically independent, the \(Z_i\)'s being monomials for a lattice complement of \(L_0\). For any prescribed finite range of \(a\in S_0\) and any finite degree bound, one row \(h\in\mathcal H_*\) has the monomials in \(U,Z_i\) applied to the translated rows \(T_a h\) independent over \(F_0\) in this localization. This is exactly the stabilizer conclusion of KM, obtained by the formal difference equation of KF-A. In this case a maximizing subset of \(X\)'s alone is impossible. For \(S_0=0\) use the one surviving row \(h_*\) and its maximal algebraically independent subset. In either case a fixed bounded set of translation directions is used to describe \(S_0\).

### Keeping the extra factors nonzero

For the fixed prime and each fixed \(k\), there exists one pattern of (CTF10) with **all** its \(P_v\) outside \(\mathfrak p\). Suppose every pattern product were in \(\mathfrak p\). It would annihilate \(h_*\) in the localization. For each pattern multiply its product by a factor outside \(\mathfrak p\) so it annihilates \(h_*\) before localization. Multiplying all these extra factors together gives a single \(s\notin\mathfrak p\) with \(s h_*\ne0\) annihilated by every pattern product. This contradicts (CTF10), since a nonzero sequence cannot be annihilated by a fixed finite family of coordinate multipliers with no common lattice zero. The last fact passes componentwise to the ultrapower, using finiteness of the family. This argument does not require that an algebraic prime itself be represented by a single lattice point.

### Independent rows for the filtered words

Choose an integral basis for \(S_0\) and \(r-s_0\) vectors independent modulo its rational span. Use combinations \(a\in S_0\) of the first list and \(\eta\) of the second list with coefficients between zero and \(k\). They satisfy \(\|a+\eta\|_\infty\le C_0 k\) for a fixed \(C_0\). Choose \(C_1\) large enough for the following exponent boxes using the fixed monomials. These choices precede the construction of Section 3.
 
Use endpoints \(v=B_* k b_*+a+\eta\) from the good pattern just proved. For a fixed \(\eta\), remove the common outer translation \(T_{B_* k b_*+\eta+\delta}\) from (CTF9). The resulting vectors in the localization at \(\mathfrak p\) have the form, up to nonzero scalars,
\[
       (\sigma_a P_v)\,U^{N+t}\,
                X^{w+(N+t)(a-\delta)} T_a h .
 \tag{CTF11}
\]
The sign follows from \(U(p+\delta)=e^{-Q(\delta)}X^{-\delta}(p)U(p)\). The multiplier \(\sigma_aP_v\) is nonzero modulo \(\mathfrak p\) since \(a\in S_0\).

If \(s_0>0\), use the \(b\) monomials \(Z_i\) and a transcendence basis over \(\mathbb F\) of the field \(F_0\) chosen from the \(X^{L_0}\) generators. There are \(m-1\) independent \(X\)-monomials in total. Vary their exponents independently between zero and \(k^2\) to obtain \(w\), and vary \(t\) from zero to \(k\). For each fixed \(a,\eta\) the coefficients in (CTF11) are independent over \(\mathbb F\). Indeed cancel the common nonzero factor \(\sigma_aP_v\) in the field, group by the \(U\)-power, and use independence of \(U\) over the field of all \(X\)'s. At each power the drift monomial is common and the chosen \(X\)-monomials are algebraically independent. To combine different \(a\)'s, all coefficients in (CTF11) are Laurent polynomials in \(U,Z_i\) over \(F_0\), of finite degrees for this \(k\). Choose the row \(h\) by the stabilizer conclusion **after** bounding all these degrees for all \(a,\eta\). A dependence would then force each coefficient combination for each \(a\) to vanish separately in \(K\), which was excluded. This works even though the filter for one endpoint can differ from the next.

If \(s_0=0\), only \(a=0\) occurs. For the all-\(X\) case use \(m\) independent \(X\)'s, exponents from zero to \(k^2\), and \(t=0\). The common nonzero factors preserve independence. Otherwise the field of the \(X\)'s has transcendence degree \(m-1\) and \(U\) is transcendental over it. Use \(m-1\) independent \(X\)'s and the additional \(k+1\) choices of \(t\). The same argument in \(K\) suffices.

Finally choose a subfamily of the \(\eta\)'s of cardinality at least \(c k^{r-s_0}\) for which the translates by \(\eta\) of
\[
             \{\zeta+S_0:h\text{ survives at }\sigma_\zeta\mathfrak p\}
\]
are disjoint. As in KM Section 4 this costs a factor at most \(C_*^2\) by deleting the forbidden differences at each selection. The set contains the zero coset. Localizing at \(\sigma_{B_*kb_*+\eta+\delta}\mathfrak p\) kills the other families and leaves the chosen one independent by the preceding calculation. All vectors in (CTF9) so selected are therefore independent over \(\mathbb F\) even before localization. At fixed \(k\) this finite independence occurs at some actual row by the elementary ultraproduct argument of KM.
 
Counting the \(a,\eta\) parameters gives at least \(c k^r\) endpoints, and the remaining exponents give at least \(k^{2m}\) or \(k^{2m-1}\) choices. The dimension upper bound of Section 4 proves (CTF2) after a constant rescaling in \(k\).

## 6. Reading the sparsity conclusion

If Fourier support cardinalities are unbounded, some \(X_i\) takes arbitrarily many values on single supports. Otherwise the injective tuple \(X\) would have only a bounded number of values. Vandermonde gives \(m\ge1\), and \(m=1\) then uses an \(X\) alone. Thus (CTF2) excludes unbounded cardinality at every exponent below \(r+2\) without arithmetic input.

To include \(r+2\), use the first equality of [KP Sections 1–3](../dimensions_20261227/kernel_planes.md), a statement purely about sets of lattice points and the real quadratic form. It says that \(m\) is the minimum dimension for covering the lifted supports \((-Q(p),2D(p,e_i)_{i=1}^r)\) by a uniformly bounded number of affine planes with a common finite list of rational directions. Its proof uses [Evertse, Schlickewei and Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2) on Laurent relations, independently of the observed letters. A line meets the lifted strictly concave quadratic graph in at most two points. Thus unbounded support forces \(m\ge2\), and (CTF2) gives at least \(c k^{r+3}\) on the supremum of ball sizes. This proves the last assertion of CTF. \(\square\)

The use of the supremum of ball sizes is essential in this argument. A growth estimate at a single fixed center does not bound the neighborhoods of the moving centers selected by the algebraic argument.

**Corollary CTFI.** In the range \(n<r+3\) of CTF on a bounded-jump separated Euclidean placement, suppose one step has a uniform holding floor. Then the same frame satisfies (DT2) of [DT](degree_times.md) on a bounded power of its graph and admits the interval comparison and the compact-by-compact ray construction of [DI](degree_times_interval.md). This is an implication for the given one-step frame. It does not assert an interval surrounding the original time.

**Proof.** The number of distinct energy projections is bounded by the Fourier support cardinality. Passing from the pulled-back torus description to the reached eigenspace does not introduce new energies. The row equations for powers one through this uniform bound isolate the projected row equations by Vandermonde on the positive multipliers. Apply DI retaining the original sites. \(\square\)

### The dependence on visible rank cannot simply be removed

Here is a counterexample when the comparison dimension is set only by a possibly nonminimal smooth presentation. Start with the complete first phase band on a unit circle at any given heat time, and use [CR](compact_reservoirs.md) in \(n=6\), its \(d'=1\) case. The propagated isometry reaches all circle frequencies. Its multiplier errors are compact and the graph has bounded jumps, positive holding with a common floor and uniformly polynomial balls of exponent at most six. A uniform bound on the number of energies per row would imply a uniform bound on the number of Fourier frequencies, since a circle energy has at most two frequencies. This contradicts [KF](../dimensions_20261227/kernel_freedom.md), which forces arbitrarily large independent monomial families even without endpoint displacements. Equivalently compactness gives arbitrarily long finite patterns in a row support by [K-plus](../dimensions_20261227/kernel_lower.md). The holding floor follows from the positive lower bound in CR Section 6 and the finite conditional laws at the finally fixed cutoff, as in KT. It is unaffected by a uniformly bounded equal split of any duplicated atom.

Adjoin to the smooth circle \(d-1\) flat factors of sufficiently small radii that each has its first nonconstant energy above the chosen cutoff. The smooth observed band, reached space and all positive-gap words remain exactly the circle's. This gives an example at \(n=d+1\) for \(d=5\) and at \(n=d\) for \(d=6\), and similarly at larger dimensions by using the corresponding \(n\) in CR. The example has \(r=1\), so its actual unrestricted microscopic minimum is two by [Q](../dimensions_20261227/duality_max_quotients.md). It is **not** a counterexample at an intrinsic minimum.

A fixed frame in that example cannot extend to an infinite mixed-time family on a common bounded-degree support by DT. This does not preclude using a different frame. The data on the circle themselves admit an interval comparison. The [CE](compact_equality.md) spreading obstructions at \(3r+1\) and \(3r+2\) concern dense monomial expansions of dual sequence tests, which are distinct from the Fourier supports addressed by CTF. In the phase setting with compact errors the necessity \(n\ge3r+1\) still holds. The present argument for a general orbit sum uses the spectral filters and does not add separate observed phase channels.

**Finite checks.** [The exact diagnostics](compact_time_checks.py) verify (CTF3) for 68 instances including collisions and the output-orbit transformation for 1,296 instances with a nontrivial dihedral group and moving endpoints. They check only the stated finite scalar identities. The uniform rank and sampling conclusions use the proof.
