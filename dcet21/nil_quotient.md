# NQ. The support geometry of all flat visible bands depends only on the visible rank

## 1. The classification

Let \(M\) be a compact flat torus or its quotient by a finite group of affine isometries. Use the real invariant functions with probability volume, allowing fixed points for the quotient interpretation. A complete finite Laplace cutoff lifts to a family with finite Fourier support on the torus. Denote the union of its nonconstant supports by \(S\), its generated lattice by \(\Gamma\), and let \(d=\operatorname{rank}\Gamma\ge1\). This is the **visible rank**, which may be less than the smooth dimension. Use a lattice basis to identify \(\Gamma\simeq\mathbb Z^d\). On this sublattice the heat multiplier at a fixed time is \(e^{-Q(p)}\), with \(Q(p)=D(p,p)\) positive definite. Use the all-order positive-gap protocol and carrier terminology of [NI](nil_incidence.md).

**Theorem NQ.** Suppose any one such source of visible rank \(d\) admits an exact comparison over a connected bounded-degree graph \(Y\), in any of these regimes.

* Infinitely many times with a common jump cap.
* A finite list of rational rank \(>s\) where \(V_Y(R)=O((1+R)^s)\).
* A **single** positive step, where \(V_Y(R)=o(R^{d+2})\) along an unbounded sequence of radii. The same holds with \(o(R^{d+3})\) using the additional arithmetic input to CTF.

Then the signed test (NI1)–(NI2) of rank \(d\) passes. Conversely that test realizes on a fixed finite blow-up of a graph power of its auxiliary support every complete flat quotient band of visible rank at most \(d\), on every prescribed compact positive time interval, including all mixed words. The resulting steps commute and are positive semidefinite. The required support geometry depends only on the visible rank, even if the original observed functions are arbitrary orbit sums and the full Fourier space is not reached.

All implications have versions with realization in a specified quasi-isometry class, using NI3. A positive transition floor can be retained when available as there. The new time interval may depend on the new question, and the constructed comparison can also depend on it. In particular at critical growth \(d+1\) the existence question for a single fixed-step complete cutoff on any flat quotient of rank \(d\) and the simultaneous compact-interval question for all rank-\(d\) tori have exactly the same answer, both over \(Y\) and for support quasi-isometric to \(Y\). Thus [NC](nil_collapse.md), [RL2](regular_lifts.md), [RU](regular_tubes.md), [NO](nil_cohomology.md) and [NS](nil_slab.md) test this entire class.

## 2. Uniform Fourier sparsity, including nonseparating observations

Choose a real centered observed combination \(f=\sum_{s\in S} c_s\chi_s\) with every \(c_s\ne0\). This avoids a finite union of proper linear subspaces. Let \(\mathcal H\) be the reached space of the original full list of observations, lifted to the \(\Gamma\)-Fourier Hilbert space. This is a reducing space for \(K=e^{-Q}\) and \(M_f\). The Gram identity follows as in [Q1](../dimensions_20261227/duality_max_quotients.md). In particular \(K,M_f K\) send each evaluation row \(h_x\) to the span of its neighbors, including the diagonal. In the first two regimes of NQ there are uniformly at most \(k\) occupied energies in each row by exponential interpolation as in NI. In the third regime the required uniform **Fourier** sparsity already follows from [CTF, Equation (CTF2)](../equivalence_20261227b/compact_time_flat.md). Indeed if the support sizes are unbounded then one exponential coordinate of \(p\) has unboundedly many distinct values, and its Laurent powers are independently testable by Vandermonde. Either the stronger all-coordinate bound with exponent at least \(d+2\) or the second bound with at least two independent variables and exponent at least \(d+3\) applies. Only the stronger growth threshold with the third power uses the separate result [KP](../dimensions_20261227/kernel_planes.md).

For the first two regimes, pass from the \(k\)-energy assertion to a bound on the number of individual occupied Fourier coefficients by the following direct argument. Put \(\mathcal D=(S-S)\setminus\{0\}\) and call a frequency \(q\) deep at threshold \(T\) if
\[
                         |D(q,h)|>T \qquad(h\in\mathcal D).
\]
Take \(T\) large enough that for a deep \(q\), all \(s\in S\) have \(Q(q+s-v)\ne Q(q)\) for \(v\ne s\) in \(S\). From a coefficient nonzero at \(p\), [Lemma Q2](../dimensions_20261227/duality_max_quotients.md) reaches a nonzero coefficient at some deep \(q\) with \(|q-p|\le C_T\) by an operator word of bounded length in \(K,M_f K\). This uses only the finite support of \(f\), with no requirement that the original row be a real vector. For every \(s\), at least one of the subsequent operations \(M_f K^j\), \(1\le j\le |S|\), produces a nonzero coefficient at \(q+s\). Indeed the original coefficient at \(q\) is the unique contributor at its heat multiplier, so the Vandermonde system on the distinct contributors cannot vanish at every such \(j\).

All \(Q(q)\) and \(Q(q+s)\) belong to a list of size bounded in terms of \(T,k\) and the uniform degree, namely the union of the energy supports on a single bounded-radius ball about \(x\). Since \(S\) spans, those energy values determine \(q\) by linear subtraction. There are uniformly few such \(q\), and a bounded number of possible \(p\)'s per \(q\). This proves individual Fourier sparsity in all three regimes.

## 3. Localized pure shifts within a chamber

Let \(\Pi\) denote the orthogonal projection onto \(\mathcal H\) in the lifted Fourier Hilbert space. Write \(\eta_p=\Pi\chi_p\), which can vanish. The projection commutes with \(K,M_f\). There are finitely many nonempty open chambers determined by the signs of the \(D(q,h)\). In each choose \(d\) linearly independent lattice vectors \(w_1,\dots,w_d\) in the chamber, possible by density of rational vectors and openness. They need not be a lattice basis. Choose once for each \(w_i\) a bounded finite string of letters in \(S\) summing to it. All choices over the finitely many chambers can be made before fixing the depth threshold.

Use Q2 from the constant vector and choose \(q_*\) deep at a sufficiently large fixed threshold for the following estimates, with \(\eta_{q_*}\ne0\). Nonvanishing follows because the word reaching \(q_*\) belongs to \(\mathcal H\) and has a nonzero coefficient there. Use the \(w_i\) of its chamber. For \(u\in\mathbb N_0^d\) put
\[
                  q(u)=q_*+\sum_i u_i w_i .
\]
These frequencies are distinct. Along any of the strings from \(q(u)\) to \(q(u+e_i)\), write \(p\to q=p+s\) for one elementary step. All the displacements \(q(u)-q_*\) have chamber-compatible signs and the individual string prefix errors are bounded. Thus we may and do impose
\[
 \begin{split}
         |Q(p+v)-Q(q)|&\ge1 &&(v\in S,\ v\ne s),\\
         |Q(q-v)-Q(p)|&\ge1 &&(v\in S,\ v\ne s).
 \end{split}                                                       \tag{NQ1}
\]
Indeed each difference is a signed \(2D(q(u),s-v)\) plus a bounded constant.

Put \(b(p)=e^{-Q(p)}\). Take real polynomials \(L_q,L_p\) of degree at most \(|S|\), each having zero constant term, so \(L_q\) equals 1 at \(b(q)\) and vanishes at all \(b(p+v)\), \(v\ne s\). Use the reverse list for \(L_p\), with value 1 at \(b(p)\) and zeros at \(b(q-v)\), \(v\ne s\). Explicitly take
\[
                L_q(t)=\frac{t}{b(q)}
                   \prod_{v\ne s}\frac{t-b(p+v)}{b(q)-b(p+v)} .
\]
Repeated competing roots do no harm. By (NQ1) the denominators are bounded below in modulus by \((1-e^{-1}) b(q)\) and analogously for \(p\). The sums of absolute coefficients are therefore at most \(e^{C(1+|u|_\infty)^2}\). This uniform class of estimates does not require a Diophantine separation of generic energy levels.

Let
\[
                     A_{q,p}=L_q(K) M_f L_p(K).
\]
On the ambient Fourier space it sends \(\chi_p\) to \(c_s\chi_q\) and by adjunction in the reverse direction \(\chi_q\) to \(\overline{c_s}\chi_p\). These identities persist on the projected vectors \(\eta\). In particular if one vector is nonzero then so is the other, and their norms are equal by adjunction. The corresponding word on the atomic space is obtained by replacing \(K,M_f\) by the reversible step \(P\) and the atomic multiplication by the representative of \(f\), in symmetric counting coordinates. The full expression and its adjoint intertwine on the image of \(\mathcal H\). This follows from the Gram identities because both polynomials use positive powers. After division by \(c_s\), we obtain the forward and reverse normalized vector equations. Composing along a string produces a bounded propagation transfer, with modulus dominated by \(e^{C'(1+|u|_\infty)^2}B^{D'}\), with fixed \(D'\), by the lazy domination in [NI, Section 2](nil_incidence.md). Thus all the \(q(u)\) yield unit vectors and neighbor transfers.



## 4. Connecting the chamber to the actual root

The chamber origin \(\eta_{q_*}\) is not the unit. It is important to implement the root edge with both adjoint equations, even if the initial path of Q2 cannot be reversed with isolated transitions.

Every finite spectral vector in \(\mathcal H\) is an exact finite linear combination of vectors \(W1\), with \(W\) a word in \(K\) and the observed multiplications separated by positive powers of \(K\). Indeed each individual word on \(1\) has finite Fourier support. For each fixed energy, the projections of words span its reached subspace by density and finite dimensionality. Projecting one of those words onto that level is realized by a polynomial with zero constant term in \(K\), by interpolation on the finite Fourier support of that word. This gives the asserted algebraic span even if the reached subspace is proper.

Use this for \(e_*=\eta_{q_*}/\|\eta_{q_*}\|\) to obtain a finite combination \(W\) with \(W1=e_*\), each term beginning and ending with positive powers of \(K\). The final right power on \(1\) costs nothing but ensures the adjoint identities. The vector \(W^*e_*\) has finite Fourier support and constant coefficient one. Choose a real polynomial \(J\) with zero constant term such that \(J(K)1=1\) and \(J(K)W^*e_*=1\), again by interpolation on this finite support. The operator \(WJ(K)\) and its adjoint now carry \(1\) and \(e_*\) exactly to each other. Their corresponding atomic operators have bounded local cost and the domination of (NI2) with a fixed constant by the same finite-word argument. No uniform estimate over a family of such initial chambers is needed.

Index the root vector by \(u=0\). For \(u\ne0\) in \(\mathbb N_0^d\) take the transported image of \(\eta_{q(u)}/\|\eta_{q(u)}\|\). For the edge \(0\to e_i\) compose the just-constructed root operator with the corresponding first string from \(q_*\). For every other edge use Section 3 as it stands. The adjacent vector and adjoint equations are exact throughout. The supports have uniformly bounded overlap since the frequencies \(q(u)\) are distinct and a nonzero entry of the transported \(\eta_{q(u)}\) is precisely a nonzero \(q(u)\)-coefficient of the evaluation row. Taking absolute values of the vectors and the real part of the phase-adjusted transfers as in NI yields (NI1) and (NI2). This proves necessity in NQ.

## 5. Realizing the new quotient cutoff exactly

Suppose instead that the rank-\(d\) test is given and the new flat quotient has visible rank \(d'\le d\). The zero-rank case uses only the mean motion with a sufficiently high power on the root chain. For positive \(d'\) restrict the test to the first \(d'\) label indices by setting the others to zero. In the new torus Fourier space reduce to the subgroup generated by the new visible support. The functions of that subgroup have the Haar law of a \(d'\)-torus. Indeed nontrivial characters integrate to zero and products are preserved. The original affine isometry group on the covering torus preserves this lattice since the support of each invariant observed function is stable under its linear frequency action. Hence the finite group acts affinely on the reduced torus. Take **all** invariant functions there for the smooth comparison space. The observations and their products belong, and there are no extra low eigenfunctions because any invariant low eigenfunction in the reduction is also one in the full quotient, where the original cutoff is complete. The reduced kernel is the average of the strictly positive heat density over that group and has a uniform positive minimum on the prescribed compact positive interval.

Use the real eigenbasis obtained from invariant spaces of the finite frequency orbits, with sign included in the orbit group. Each orbit contributes at most a uniform finite number of basis functions, uniformly bounded in sup norm by Cauchy–Schwarz on the Fourier coefficients. Using the invariant polytope labeling \(\nu\) of [D, Section 7.1](../dimensions_20261227/duality_max.md), these indices have bounded label multiplicity in \(\mathbb N_0^{d'}\). For every nonzero triple with an observed letter, \(\|\nu(i)-\nu(j)\|_\infty\le L\) for a fixed \(L\). Moreover \(\lambda_i\ge c|\nu(i)|_\infty^2\) by the Lipschitz bound from the origin and positive definiteness. Increase \(L\) to cover the observed labels.

Sections 3 and 4 of NI now apply with \(h_i=|\nu(i)|_\infty\) and the components of \(\nu(i)\) replacing the absolute Fourier components in the profile formula. In particular (NI7) holds by the same choice of large \(T\). The uniform bound on the number of supported triple entries per row follows by bounded label multiplicity. For the conditional law use the original [S, Section 6](../dcet2/lead_spectral.md) with the new sup norm bound. If a uniform floor is desired, replace the cubature by the finite-sampling correction of NI applied to the covering torus. Each product of up to four active functions is supported on uniformly few characters and invariant functions have the same integrals under the cover and quotient probabilities. The remainder of NI uses only these facts, so the full quotient cutoff and all mixed words are recovered.

There is one convention concerning the observed list. We may choose the basis in the band adapted to the invariant orbit blocks because changing the basis is a simultaneous orthogonal change of inputs in all observed tensors, and the ultimate band isometry can be composed with its inverse. This completes the proof. \(\square\)

## 6. Consequences for supports

* At upper growth degree \(d+1\), a solution for one time on a finite flat quotient already yields solutions on every compact positive interval for every other rank-\(d\) flat band, on a finite blow-up of a fixed graph power of the original support. The new observation models may differ between questions. No statement that the original single-step matrix extends is needed.
* Existence of a **transitive** model in the quasi-isometry class of any prescribed vertex-transitive \(Y\) is equivalent here to existence anywhere in that class. NI3 fills the support to make it transitive. At no point are the transition probabilities assumed translation-invariant.
* For a nonabelian torsion-free nilpotent lattice of Hirsch length \(d\) and growth degree \(d+1\), the signed coupling obstructions of this volume apply without any hypothesis on a common cell map. A candidate must evade the one-face and transverse cohomology obstructions on its own rank-\(d\) transport data. The rank of the invisible smooth directions is irrelevant to this restriction.
