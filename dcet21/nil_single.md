# NB. Local boundary inequalities at a single positive time

## 1. A boundary theorem for arbitrary visible flat bands

Consider all-order positive-gap observations at one fixed positive time as in [NQ](nil_quotient.md), with visible lattice \(\Gamma=\mathbb Z^d\) and a real centered observed combination \(f=\sum_{s\in S}c_s\chi_s\), all \(c_s\ne0\), \(S=-S\) generating the lattice. Let \(A\) be a bounded-degree support graph carrying the atomic model. For a finite set of vertices \(U\) let \(b(U)\) be the number of edges from \(U\) to its complement. Let the evaluation rows be \(h_x\) of the reached isometry in the lifted Fourier space, normalized by \(\widehat h_x(0)=1\). Define
\[
                            E_U=\operatorname{span}_{\mathbb C}\{h_x:x\in U\}.
\]
The row property used below is just propagation of \(K,M_fK\), with \(K\chi_p=e^{-Q(p)}\chi_p\), \(Q(p)=D(p,p)\) as in NQ, incorporating the given time.

**Theorem NB.** For \(d\ge2\) and every nonempty finite \(U\),
\[
         b(U)\ \ge\ c(\dim E_U)^{1-1/d}.                        \tag{NB1}
\]
In particular if \(U\) contains a radius-\(R\) graph ball,
\[
                                b(U)\ge c' (1+R)^{d-1}.         \tag{NB2}
\]
Both statements hold also over a bounded-degree carrier by using in (NB2) the preimage of a finite carrier set containing a radius-\(R\) ball at the image of a site. The constants may depend on the graph and comparison bounds. No uniform global upper growth bound is assumed. The same conclusion restricted to any sublist of \(d\) algebraically independent literal letters follows more directly from [CG](../dimensions_20261227/curvature_growth.md). Here the visible frequencies can come from a single real function, even when there is no such sublist of letters.

## 2. Defects and a Laurent extension on the good frequencies

Use the complex vector space of arbitrary sequences indexed by \(p\in\Gamma\). It allows all the diagonal multiplications and shifts below, even when some are unbounded on \(\ell^2\). For a finite-dimensional space \(E\) write
\[
                  \partial_E(T)=\dim(E+TE)-\dim E .
\]
It is subadditive for sums and products, since \(TE\) differs from a subspace of \(E\) by at most \(\partial_E(T)\) additional directions. An invertible \(T\) has equal defects for \(T\) and \(T^{-1}\). Fix \(E=E_U\) and \(b=b(U)\). The two generators \(K,M_fK\) have defects \(\le b\) by propagation. Each fixed linear combination of finite words therefore has defect \(O(b)\). Throughout, constants in \(O(b)\) are independent of \(U\).

For a diagonal \(D_0\), write \(\Pi\) for the coordinate projection onto its nonzero set, \(D_0^\#\) for its reciprocal there and zero elsewhere. If its defect is \(a\), then
\[
                       \partial_E(\Pi)\le a,\qquad
                       \partial_E(D_0^\#)\le2a.                 \tag{NB3}
\]
Indeed \(D_0E\subset\operatorname{ran}\Pi\) has dimension \(\dim\Pi E\) and meets \(E\) in dimension at least \(\dim\Pi E-a\). Thus \(E\cap\operatorname{ran}\Pi=E\cap\Pi E\) has at most codimension \(a\) inside \(\Pi E\). In \(\Pi E\), the spaces \(D_0E\) and \(\Pi E\) also meet in codimension at most \(a\). Applying the inverse on \(\operatorname{ran}\Pi\) bounds the defect of \(D_0^\# E=D_0^\#\Pi E\) relative to \(\Pi E\) by \(a\). Combine the two comparisons. This proves (NB3).

Use the Laurent variables \(z(p)^w=\exp(-2D(p,w))\), \(w\in\Gamma\), and the finite group \(G=\{g\in O(D):gS=S\}\), acting by its integral lattice matrices. Let \(R=\mathbb C[z_1^{\pm1},\dots,z_d^{\pm1}]\), \(R^G\) its invariant ring under \(z(p)\mapsto z(gp)\). There is a finitely generated subalgebra \(R_0\subseteq R^G\) over which \(R\) is a finite module. For each \(z_i^{\pm1}\) use the coefficients of the monic polynomial having its finitely many group images as roots. The polynomial identities reduce powers to a fixed finite list, proving the assertion. Fix Laurent module generators \(m_1,\ldots,m_a\) including 1.

For this finite list of invariant generators of \(R_0\), apply [Q3](../dimensions_20261227/duality_max_quotients.md) at one fixed sufficiently large \(k\). Its use with \(1\) gives a diagonal word combination
\[
                D_0(p)=e^{-NQ(p)}\sum_{g\in G}H_k(g^{-1}p),
\]
and use with each invariant generator \(I\) gives \(D_0 I\). All have defects \(O(b)\). Write \(\Pi\) for the diagonal projection onto the nonzero set of \(D_0\), denoted \(B\). It contains every sufficiently deep frequency in the sense \(|D(p,s-s')|>T_*\) for all distinct \(s,s'\in S\), by Q3 and its nonnegativity. Its complement lies in a finite union of **exact affine hyperplanes**
\[
                        D(p,s-s')=t .                           \tag{NB4}
\]
Indeed the identity term of the filter \(H_k\) is a nonzero exponential times a product of the squares of differences in (10) and (12) of Q3. The equal-letter comparisons omit their actual root. The other comparisons have scalar exponential arguments with nonzero linear part \(2D(p,s-s')\), up to sign. Their zero sets are hyperplanes of the displayed form. An empty zero set causes no problem.

By (NB3), \(\Pi\) has defect \(O(b)\), and every \(\Pi I=D_0^\#D_0 I\) has defect \(O(b)\). Put
\[
                         V=\sum_{\alpha=1}^a m_\alpha\,\Pi E .
\]
We have \(V\subset\operatorname{ran}\Pi\). Each fixed Laurent diagonal has defect \(O(b)\) on \(V\), since a Laurent multiple of any module generator is an \(R_0\)-linear combination of that fixed list, and \(R_0\) acts with defect \(O(b)\) on \(\Pi E\). To see the latter, \(I\Pi E=\Pi I E\) is in the range of \(\Pi\), so projecting an inclusion in \(E\) plus an \(O(b)\)-dimensional error into \(\Pi E\) gives the bound. The heat diagonal \(K\) also has defect \(O(b)\) on \(V\) by commutation. This proves the same bound for every fixed polynomial in \(K,z^{\pm1}\), its diagonal reciprocal on its nonzero set, and the corresponding hard zero or nonzero masks. In particular projections onto arbitrary fixed affine hyperplanes (NB4), their integer translates and finite Boolean combinations act with defect \(O(b)\) on \(V\).

There is a dimension bound
\[
                         \dim E\le C(\dim V+b).                 \tag{NB5}
\]
For each nonzero sequence in \(E\), any one of its nonzero coefficients can be moved to a deep coefficient by some word of uniformly bounded length in \(K,M_f K\), by [Q2](../dimensions_20261227/duality_max_quotients.md) and Vandermonde isolation of that transition from its competitors. Here depth \(T_*\) is fixed. Consequently the map taking the list of \(\Pi W h\) for **all** words through that fixed length is injective on \(E\). Each target span lies in \(\Pi E\) plus a subspace of dimension \(O(b)\), proving (NB5).



## 3. Removing every exact resonant hyperplane by a unilateral shift

This step converts a filter that works off finitely many affine hyperplanes into a full boundary estimate. It does not require any lattice spacing in the values of the pairings \(D(p,s-s')\).

For a fixed finite path \(s_1,\ldots,s_l\) of letters from \(S\), put \(\delta=\sum_i s_i\). Call the path admissible at \(p\) when each step \(r\to r+s\) satisfies \(Q(r+s-v)\ne Q(r)\) for all \(v\in S\setminus\{s\}\). This condition excludes only finitely many exact hyperplanes, as in Q2. Use the operator \(T_\delta\) translating a sequence by \(\delta\), and write \(E_{\rm path}\) for the diagonal indicator of admissible starting frequencies. We have
\[
   \partial_V\big(\Pi T_\delta E_{\rm path}\big)=O(b).           \tag{NB6}
\]
Indeed [CTF3–CTF4](../equivalence_20261227b/compact_time_flat.md) give a polynomial diagonal times the translated sequence as a finite linear combination of the word sequences with Laurent and heat diagonal coefficients. For a single step \(p\to q=p+s\), this is just the evaluation at \(q\) of
\[
   \sum_{j=0}^{|S|-1} d_j(q)(M_f K^{j+1}h)(q)
   =c_s e^{-Q(p)}\!\prod_{v\ne s}\big(e^{-Q(p)}-e^{-Q(q-v)}\big)h(p)
\]
with \(\sum_j d_j(q)t^j=\prod_{v\ne s}(t-e^{-Q(q-v)})\). Iterate at each step, substituting the already shifted word expression at the preceding point. The product diagonal is nonzero exactly on admissible paths. Apply the final projection \(\Pi\). For initial \(h\in E\), the rightward word outputs after projection lie inside \(V\) up to \(O(b)\) additional directions, since each fixed word has defect \(O(b)\) on \(E\) and the projected Laurent coefficients act with that defect on \(V\). Take the reciprocal diagonal on its nonzero set by (NB3) on \(V\). This proves the inclusion on \(E\). For inputs from \(V\), one may replace \(\Pi E\) by \(E\) modulo \(O(b)\) added directions by (NB3) on \(E\), and commute each \(m_\alpha\) through the translation by shifting its argument in the output coefficients. This proves (NB6). No restriction is made on the size of the nonzero reciprocal multipliers.

**Hyperplane lemma.** For any fixed affine lattice hyperplane
\[
                     L=\{p:D(p,h)=a\},\qquad h\in(S-S)\setminus\{0\},
\]
the dimension of the coordinate restriction \(V|_L\) is \(O(b)\). The constant may depend on \(L\).

To prove this, first consider a nonempty chamber of fixed signs for all \(D(p,h')\) with \(h'\in(S-S)\setminus\{0\}\). Choose \(w\in\Gamma\) inside the chamber and a fixed path from \(S\) with displacement \(w\). Then \(D(w,h)\ne0\). Choose \(T\) so large that every \(p\) of this chamber with all absolute pairings \(>T\) belongs to \(B\), the path is admissible there, and these conclusions hold along the entire progression \(p+n w\), \(n\ge0\). Such a \(T\) exists because the path prefixes are fixed and every signed pairing increases along \(w\). Use the maximum of the thresholds over the finitely many chambers.

Let \(I\) be any subset of the deep part of \(L\) in this chamber, and write
\[
                          X=\bigcup_{n\ge0}(I+n w).
\]
The union is disjoint since \(w\) is transverse to \(L\). Modify the operator in (NB6) for the chosen path by zeroing its outputs on \(L\). This fixed mask has defect \(O(b)\) on \(V\), so the modified operator \(U\) still has defect \(O(b)\). **No filter for \(I\) or \(X\) is required.** Restrict the output of \(U\) to the set \(X\). Since every point of \(X\setminus I\) has its unique translated predecessor in \(X\), and all initial outputs on \(I\) are killed, this restriction is exactly the unilateral shift of the restricted input by \(w\):
\[
                           (Uv)|_X = S_+(v|_X).
\]
In particular \(S_+\) has defect \(O(b)\) on \(V|_X\). It is injective. The subspace of \(V|_X\) lying in its shifted copy therefore has codimension \(O(b)\) in \(V|_X\). It vanishes on the whole initial set \(I\). This proves \(\dim V|_I=O(b)\) for the deep part, with a bound uniform in the choice of \(I\). The argument applies to every fixed translate of \(L\) as well.

For the remaining points of \(L\cap B\), take all admissible paths through the fixed bound of Q2 for the chosen \(T\). At every such starting point at least one path is admissible with endpoint deep in some chamber. Partition the starting points according to one such path and chamber. On each set its output is supported for the restriction test on a deep subset of \(L+\delta\). More precisely the coordinate list of \(v\in V\) on this set equals, after translation by \(\delta\), the restriction of \(\Pi T_\delta E_{\rm path}v\) to those endpoints. By (NB6) and the preceding deep estimate the restricted dimension is \(O(b)\). Sum over the fixed finite partition. On \(L\setminus B\) every \(v\in V\) vanishes. This proves the lemma.

## 4. The full boundary estimate

For one elementary shift \(s\in S\), the operator of (NB6) differs from \(T_s\) only on starting points in finitely many exact affine hyperplanes of the indicated kind. Indeed these are the inadmissible starts and the shifts back of the excluded output hyperplanes in (NB4). By the hyperplane lemma the discrepancy has rank \(O(b)\) on \(V\). Thus \(\partial_V(T_s)=O(b)\) for all \(s\in S\), and the same is true for each coordinate shift \(T_{e_i}\), by generation and composition.

All vectors in \(V\) lie in some common Gaussian-smoothed sequence class **after one extra heat step**. In order to apply the ordinary polynomial shadow estimate, set \(V'=K V\). Multiplication by \(K\) is injective, and since \(K\) has defect \(O(b)\) on \(V\), the two equal-dimensional spaces meet in codimension \(O(b)\). Each shift consequently still has defect \(O(b)\) on \(V'\). Every member of \(V\) is a combination of fixed Laurent exponential diagonals times a masked \(\ell^2\)-sequence. Thus \(V'\subset\ell^2(\Gamma)\), even with Gaussian decay of the coefficients. Under ordinary Fourier synthesis the shifts act as multiplication by the \(d\) coordinate characters. A nonzero complex polynomial in these characters is nonzero almost everywhere on the torus, by induction and the one-variable root count. The module generated by \(V'\) over the polynomial ring is therefore torsion-free. By the localization and leading-monomial argument of [CG Sections 2–3](../dimensions_20261227/curvature_growth.md), over the complex field in this instance,
\[
        \dim\big(V'+\sum_{i=1}^d T_{e_i}V'\big)-\dim V'
                                     \ge c_d(\dim V')^{1-1/d}
\]
whenever \(V'\ne0\). Its left side is \(O(b)\). Use (NB5) and \(b\ge1\) to obtain (NB1). The latter positivity follows from connectedness and infinitude of the support. Alternatively if \(b=0\), the argument itself forces \(E=0\) at positive rank.

Every row has orbit through length \(R\) spanning at least \(c(1+R)^d\) dimensions by [Q Sections 3–5](../dimensions_20261227/duality_max_quotients.md), and the orbit stays in \(E_U\) whenever the corresponding ball is in \(U\). This proves (NB2). For a regular map to a carrier, the inverse image of a finite set is finite. A radius-\(R\) ball at the image of a site contains the image of a ball of radius comparable to \(R\) at that site. A crossing edge in the support must touch a preimage of the fixed-width neighborhood of the carrier cut, and the number of such edges is bounded by a fixed multiple of the carrier edge boundary. This proves the last assertion of NB. \(\square\)



## 5. Rank one and small cuts force Fourier sparsity on the interior

At visible rank one a single heat step still gives a useful local restriction. We do not assume that the entire support has polynomial growth.

**Theorem NB3.** For every integer \(b\ge1\) there is an integer \(L_b\) such that for every finite vertex set \(U\) with \(b(U)\le b\), each row \(h_x\) at distance at least \(L_b\) from \(A\setminus U\) has finite Fourier support. Its cardinality is bounded by a finite number depending only on \(|U|,b\), the degree bound and the fixed comparison inputs, independently of \(U,x\). For a fixed regular map to a carrier, the same holds for inverse images of small-boundary sets with the corresponding fixed changes in constants.

**Proof.** Write the rank-one heat as \(K(p)=e^{-\alpha p^2}\), \(\alpha>0\). By Q3 there is a fixed diagonal word combination
\[
                  V(p)=e^{-N\alpha p^2} H(e^{-2\alpha p}),
\]
for some nonconstant Laurent polynomial \(H\) and integer \(N\). Indeed the identity-group and reflected terms in Q3 with \(F=1\) give a nonzero Laurent polynomial \(H_0\), by positivity at deep frequencies. Use \(F(z)=z+z^{-1}\) if necessary. It multiplies \(H_0\) by a nonconstant symmetric factor and cannot yield a constant if \(H_0\) is a nonzero constant. Thus either choice supplies a nonconstant \(H\).

For every integer \(m\), a nonzero polynomial \(g(t,v)\) of degree at most \(m\) gives a function \(p\mapsto g(K(p),V(p))\) with at most \(Z_m<\infty\) real zeros, uniformly in its coefficients. To see this collect the terms by powers of \(e^{-\alpha p^2}\). At a common power \(k\) the coefficient is a linear combination of distinct powers of \(H(e^{-2\alpha p})\), one per original monomial \(t^i v^j\) with \(i+Nj=k\). A nonzero such combination remains nonzero since \(H\) is nonconstant. After expansion these are sums of a bounded number of exponentials of distinct real quadratic-linear forms, with no constant terms in the exponents. Such functions with nonzero coefficients are independent, by their successive dominance as \(p\to+\infty\). This independence remains valid with polynomial prefactors. For the uniform zero bound take a nonzero real or imaginary part. Divide by one exponential, differentiate one more time than the maximal prefactor degree to remove its term, and use Rolle's theorem. Each remaining polynomial prefactor has degree at most twice the preceding maximum plus one, since derivatives of the exponent differences are linear. For every remaining term its new polynomial is nonzero, by comparing the leading power under differentiation of a polynomial times a nonconstant quadratic-linear exponential. Induct on the number of exponentials, ending with the polynomial bound. This proves the asserted \(Z_m\) without any estimate on the coefficients.

Write \(E=E_U\), \(E'=E+KE+VE\). Then \(\dim E'-\dim E\le C_0 b\) since \(V\) is a fixed word combination. Work over the rational field \(\mathbb F=\mathbb C(t,v)\) with two formal variables. Define the finite-dimensional quotient
\[
       W=(E'\otimes\mathbb F)\big/
          \operatorname{span}_{\mathbb F}
            \{Ke-t e,\ Ve-v e:e\in E\},
\]
where the displayed vectors are understood in the scalar extension. Write \([E]\) and \([E']\) for the images as **complex linear spaces** in \(W\). If \(m_0=\dim_{\mathbb C}[E]\) then
\[
 \dim_{\mathbb C}([E]+t[E]+v[E])-m_0
       =\dim_{\mathbb C}[E']-m_0\le C_0 b.
\]
The two-variable polynomial shadow inequality applies to this \(\mathbb F\)-vector space by taking coordinates in an \(\mathbb F\)-basis and clearing denominators in a complex basis of \([E]\). Hence \(m_0\le C_1 b^2\), including the case \(W=0\).

Let \(J_0\) bound the row propagation cost of \(K,V\). Take \(L_b=1+J_0\lceil C_1 b^2+1\rceil\). For each \(x\) as in the theorem, every \(K^j h_x\) through \(j=\lceil C_1 b^2+1\rceil\) lies in \(E\). Its image in \(W\) is \(t^j[h_x]\). These vectors are complex-linearly independent if \([h_x]\ne0\), since \(t\) is transcendental over \(\mathbb C\). Thus \([h_x]=0\).

Take coordinates in a complex basis of \(E'\) and the relation matrix whose columns are the two families of relations on a basis of \(E\). The vanishing just proved means that the column \(h_x\) is in their span over \(\mathbb F\). Choose independent columns spanning that column space and a nonvanishing square minor \(g(t,v)\) of their full rank. By Cramer's rule \(g(t,v)h_x\) is a combination of the relations with polynomial coefficients, of degree bounded in terms of \(\dim E'\le 3|U|\). For a frequency \(p\), apply its coefficient functional and then set \(t=K(p), v=V(p)\). Every relation vanishes, so
\[
                        g(K(p),V(p))\widehat h_x(p)=0 .
\]
The zero bound gives at most \(Z_{3|U|}\) possible frequencies. This proof uses no bound on the positions of occupied frequencies. The transfer to regular placements is the same boundary-neighborhood argument as for NB. \(\square\)



## 6. Every threshold in NY and NY+ is exact at any individual positive time

**Theorem NB4.** The examples of [NY](nil_spectrum.md) and [NY+](nil_placement.md) have exactly the same thresholds for a single prescribed positive step as for an infinite compact time set. In particular for every \(Q\ge2\) and every pair in (NY2), there is a one-ended support geometry of uniform volume \(R^Q\) and prescribed placement value \(Q\) or \(Q+1\) whose maximum visible rank in the full flat-band problem is exactly the prescribed \(k\) even at one step, with the same answer at every nonempty finite list and every time set contained in a compact positive interval.

**Proof for positive \(k\).** The positive constructions are unchanged. The single portal cut in Section 2 of NY, also in the tree-modified graph in NY+, has boundary \(O(s^{k-1})\) while containing a ball of radius comparable to \(s\) at any fixed site for large \(s\). By (NB2) this excludes each \(d>k\), since then \(d\ge2\). This works for regular placement over the carriers and any fixed-step flat quotient band.

**Proof for \(k=0\).** Denote either zero-threshold carrier by \(Y\), and let its ray addresses and all their attached finite blocks be as in NY and NY+. For \(d\ge2\), take the cut surrounding the first \(s\) addresses with their entire attachments. This set has boundary one and contains a radius comparable to \(s\) for large \(s\), so (NB2) excludes those ranks. For \(d=1\), suppose a support graph \(A\) maps regularly into \(Y\) with jump bound \(J\) and multiplicity bound \(B\), taking \(J\ge1\). Its image lies within \(J\) of every sufficiently late ray point, in the sense that there is an image vertex within that distance. This follows by connectedness and infinitude as in NY.

For any interval of ray addresses, the finite carrier set containing those addresses and all their attached blocks has boundary at most two. By regularity the preimage has a uniform boundary bound \(b\). Choose \(L_b\) by NB3. For a site whose image address lies more than \(J L_b\) from either endpoint of that interval, the row support is bounded by \(Z_{3B m}\), where \(m\) is the size of the carrier set. Every sufficiently late site can be included in such an interval, and initial sites can instead use an interval starting at zero with a distant right endpoint.

We need a trajectory whose successive times test distinct Fourier coefficients. Choose the largest positive frequency \(m_*\) of the real function \(f\). If \(\widehat h_x(p)\ne0\) for \(p\ge0\), the coefficient at \(p+m_*\) of \(M_f K^j h_x\) contains \(c_{m_*}e^{-\alpha jp^2}\widehat h_x(p)\). All other contributors have index \(p+m_*-s>p\), hence strictly different energy. For at least one \(1\le j\le |S|\) this coefficient is nonzero by Vandermonde interpolation. The row-neighborhood formula now gives some site at distance at most \(|S|\) with nonzero coefficient at \(p+m_*\). Starting at \(p=0\) gives an infinite succession of sites with nonzero coefficient at time index \(i m_*\) for every \(i\ge0\). Their projected jumps are at most \(J'=J|S|\). Wherever the row support count is at most \(B_0\), the projected vertex can be visited at no more than \(B B_0\) distinct time indices over **all** these trajectories. We only need such counts in two selected kinds of region.

First, fix a large dyadic integer \(r\), center \(l=(4n+2)r\), and use the interval \([l-r,l+r]\). The larger interval \([l-3r/2,l+3r/2]\) still contains no multiple of \(4r\). With its attachments it has size \(O(r^Q)\) by the same dyadic sum as in NY. Thus all states with projected address in the first interval have support count bounded by a common finite \(B(r)\), possibly very large, independently of \(n\). A trajectory starting within \(J\) of the central ray point has to exit the interval by time \(T(r)=C B B(r) r^Q+1\). Otherwise it would exceed the total allowable visits to all its vertices.

Second, put \(W=2J'+J L_b+10\). Call a late ray address good when the interval of width \(2W+1\) centered there contains no multiple of a fixed dyadic integer \(P>100(2W+1)\). Each such interval with all attachments has size bounded by a constant independent of its position, since every attachment scale is \(<P\). Thus every projected trajectory vertex within \(J'\) of a good ray point has support count bounded by a single constant \(B_*\), independently of \(r,n\). The proportion of good points in any sufficiently long interval exceeds \(1/2\).

The first-exit argument of NY now applies on the good points. In the exit direction between distances \(r/2\) and \(3r/4\) it supplies at least \(c r\) distinct trajectory vertices in the fixed \(J'\)-neighborhood of good ray points, at times between \(r/(4J')\) and \(T(r)\), for all sufficiently large dyadic \(r\). The constant may depend on \(J'\). Interpolate each jump by its bounded path in \(Y\), as in NY, noting that an individual recorded vertex accounts for boundedly many such ray points. Select arbitrarily many dyadic \(r\)'s with pairwise disjoint indicated time windows, possible by finiteness of each \(T(r)\). Within each scale use the disjoint address intervals at the corresponding centers inside a sufficiently long initial ray segment of length \(L\), discarding the finite exceptional initial range. At least \(c'L\) distinct vertices are recorded at each scale. There are only \(O(L)\) eligible vertices, and each can be counted at at most \(B B_*\) scales. This is impossible for arbitrarily many selected scales.

Finally every comparison at a larger time set restricts to an individual step with the same placement over the carrier. The conclusion follows. \(\square\)
