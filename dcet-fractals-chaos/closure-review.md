# Two converses for the closure of word laws

Use [Theorem 13](word-closure.md) with a fixed finite list of rational rank \(>n\), one fixed positive spanning readout \(a\mapsto a(\cdot)\), and one common placement bound. Neither result below assumes any bound on reached multiplicities or on transition ranks. The first characterizes word-law closure by a single deterministic network in the same dimension. The second recovers a complete-cutoff comparison in that dimension under a spatial hypothesis concerning only the stationary masses.

## 1. A single deterministic network suffices

**Theorem CR.** Property \(\mathcal W\) is equivalent to the following data.

* One connected, countable, separated network in \(\mathbb R^n\) with bounded jumps, stochastic steps \(P_i\) reversible for the same positive finite-at-each-site weights \(m_x\), and one emission probability vector \(p_a(x)\) per site. The graph consists of the union of the step supports. Normalize \(m_o=1\) at one vertex. The total weight of a graph ball about \(o\) has subexponential growth.
* Vectors \(w_x\in W\) with \(\langle w_x,1\rangle=1\), satisfying for every raw symbol and every step
\[
        \sum_y P_i(x,y)p_a(y)w_y=M_a K_i w_x.                    \tag{CR1}
\]
Here \(M_a\) multiplies by the **continuum** likelihood and \(K_i=e^{-t_iL}\). The unmarked equation follows by summing over \(a\). No global frame identity or finite total mass is prescribed.

The growth requirement can equivalently be strengthened to \(O((1+R)^n\log^2(2+R))\). The finite models witnessing closure can have connected common support and positive holding, with the same jump cap.

**Necessity.** In the rooted limit of Theorem 13 keep oriented displacement vectors and independent uniform \([0,1]\) vertex labels. All finite cycle identities for the displacements and all fixed lower bounds on pairwise separation pass to limits. The independent labels preserve weighted edge reversal and almost surely distinguish all vertices. Apply the half-word Gram argument to each raw symbol itself, giving (CR1) on all accessible vertices. This use of every raw symbol handles possible extra emission components killed by propagation.

Let \(Q\) be the average of the named steps. Almost surely, from every accessible vertex, a positive \(Q\)-edge has positive reverse. Indeed the mean probability of traversing an edge with zero reverse is zero by weighted edge reversal, and stationarity propagates this to every finite positive path. The same holds for individual steps. Ratios \(Q(x,y)/Q(y,x)\) multiply to one around every positive cycle, by continuity of the cross-multiplied finite identities. Similarly these ratios agree with the analogous ratios for every step positive on that edge. They therefore define common reversible weights \(m_y/m_x\) on the accessible component.

Write \(B_R(x)\) for its graph ball. Then
\[
        \mathbb E\sum_{y\in B_R(o)}m_y/m_o=\mathbb E|B_R(o)|.   \tag{CR2}
\]
For \(R\ge1\) use the lazy kernel \(T=(I+Q)/2\). Its \(R\)-step support is exactly the ball. Weight the reversible pair law of root \(o\) and endpoint \(y\) by \(1/T^R(y,o)\), getting the left side. Reversing the pair gives the right side. Unbounded reciprocals are legitimate by monotone truncation. The labels let both endpoints identify the unique opposite vertex. Packing bounds (CR2) by \(C(1+R)^n\). Markov's inequality and summability of \(j^{-2}\) at radii \(2^j\) prove the stronger growth assertion almost surely, using monotonicity between radii. Choose a single such realization.

**Sufficiency.** Set \(Jv(x)=\langle w_x,v\rangle\). The interpolation in [Theorem 13, §3](word-closure.md) applies directly to (CR1). Every row has uniformly finite energy support. Its individual projected parts and their products by any band letter belong to the algebraic span of finitely many neighboring rows. Thus the algebraic row span contains \(1\), is invariant under energy projections and letter multiplications, and consists entirely of finite spectral vectors. In particular every \(W_k\) is finite dimensional by induction. At the induction step finitely many products of a basis of \(W_{k-1}\) have altogether finite spectral support, and powers of one positive heat step span their individual energy projections by Vandermonde inversion.

Every \(v\in W_k\) is consequently an actual finite combination of propagated words. Equation (CR1) makes \(Jv\) uniformly bounded across sites for each such fixed vector. This assertion does not require a uniform bound on \(\|w_x\|\). Moreover the probability of any given word from site \(x\), **with one preliminary transition** from that site, is \(Jv(x)\) for the corresponding propagated continuum word \(v\). Its target stationary probability is \(\langle1,v\rangle\).

Let \(M_R=m(B_R(o))\). Subexponential growth gives radii tending to infinity with \(M_{R+1}/M_R\to1\). Use the normalized weights on \(B_R(o)\) and replace exits by holding. These restricted steps are reversible. The mean mass of exits in one tick is at most \((M_{R+1}-M_R)/M_R\) by detailed balance. For any fixed bounded site function \(u\), its ball average therefore differs from that of \(P_i u\) by \(o(1)\). Taking \(u=Jv_\lambda\) for each positive energy component of the propagated word, \(P_i u=e^{-t_i\lambda}u\) implies its average tends to zero. Thus the ball average of \(Jv\) tends to \(\langle1,v\rangle\). On any fixed horizon replacing exits by holds changes the result by \(o(1)\) by stationarity of the restricted chain and a union bound. Its preliminary transition leaves its initial law unchanged. Finally mix each restricted step with a vanishing positive fraction of their lazy average to obtain common connected support and holding. This proves CR.

## 2. An exact same-dimension criterion using only spatial concentration

Call the stationary site measures **uniformly expanding at a fixed radius** if for constants \(r,h>0\) independent of the model,
\[
     \pi(N_r(U)\setminus U)\ge h\pi(U)
     \qquad(0<\pi(U)\le1/2).                                    \tag{CR3}
\]
Here \(N_r\) uses all sites within Euclidean distance \(r\) of \(U\), independently of the observed transition graph. Discard zero-mass sites.

**Theorem CS.** In the existence problem with freely chosen high-rank times and a sufficiently weak fixed affine readout, the following are equivalent at the same \(n\).

1. There is an exact all-order complete-cutoff comparison at some list of rational rank \(>n\).
2. There are approximants for \(\mathcal W\) satisfying (CR3).
3. There are approximants for \(\mathcal W\) with an auxiliary reversible stochastic kernel \(B\) on the same stationary sites, with uniform jump bound and uniform centered upper spectral gap.

In 2 and 3 the observed hidden transitions themselves can have arbitrarily small gaps. The implication to 1 gives the [signed-frame theorem F](../dcet2/lead_frame.md) and hence simultaneous comparisons at sufficiently late times. It does not fix the original time list. The equivalence holds whether 2 and 3 allow countable models or require **finite** ones.

**Equivalence of 2 and 3.** A gap \(g>0\) gives outbound flow from \(U\) of at least \(g\pi(U)(1-\pi(U))\), bounded above by the mass of its exterior neighborhood by stationarity. Conversely let \(D\) bound closed \(r\)-neighborhood size by packing. Give each distinct pair within radius \(r\) symmetric flow \(\min(\pi_x,\pi_y)/D\), filling the remaining row mass by holding. Let \(c\) be the sum of minima on crossing pairs before dividing by \(D\). Mark the lighter endpoint of each crossing pair, breaking ties arbitrarily. Total marked mass is at most \(c\). Delete the marked endpoints from \(U\) to obtain \(U'\). Every exterior neighbor of \(U'\) is marked, so \(c\ge h(\pi(U)-c)\). Thus the auxiliary conductance is at least \(\kappa=h/(D(1+h))\).

For completeness, for \(u\ge0\) supported on mass at most half, integration of the crossing-flow inequality on superlevel sets of \(u^2\) gives
\[
 \kappa\|u\|_2^2\le\tfrac12\sum_{x,y}\pi_x B(x,y)|u_x^2-u_y^2|
            \le\sqrt{2\mathcal E_B(u)}\,\|u\|_2 ,
 \qquad \mathcal E_B(u)=\langle u,(I-B)u\rangle_\pi.
\]
Apply this to both signs about a median. Their energies sum to at most the original energy, and the sum of their squared norms dominates the variance. This proves the asserted gap.

**From 1 to 3.** Take the exact model at the given times. The bounded transported marks permit some fixed positive readout strength. Its complete cutoff gives the required gap for any one of its steps.

To obtain finite models, first round the positions to a sufficiently fine cubic lattice so no two sites coalesce, then rescale to the prescribed separation. This increases the jump bound by at most a fixed factor. Clamp each integer coordinate to \([-m,m]\). The resulting map does not increase jumps. Push forward the stationary mass, each symmetric edge flow and the joint site-emission law. Divide by the new site masses to get the compressed kernels and emissions. A test function on compressed sites has exactly the variance and Dirichlet form of its pullback, so the auxiliary gap persists. The open box has singleton fibers, and every path staying inside it has its original probability. The mass outside the open box tends to zero, so stationarity and a union bound give convergence of every fixed word. The same compression works for any approximating sequence in 3 by choosing increasing boxes swallowing all but a vanishing mass in each model.

**Compactness for the converse.** Anchor each model at a site of maximal mass \(p_*\). For its successive balls of radii \(jr\), (CR3) forces growth by \(1+h\) until the mass exceeds \(1/2\). Packing bounds the mass by \(C(1+j)^n p_*\), so the first crossing occurs at uniformly bounded \(j\). The complementary masses thereafter decay by at least the factor \(1/(1+h)\) per enlargement, by applying (CR3) to the complement of the larger ball. These estimates give uniform tightness and a positive lower bound for \(p_*\).

Translate the anchors to zero and take a diagonal local limit of the site sets, masses, emissions and all transitions including \(B\). For example enumerate sites by distance to the anchor, pass to subsequences with each position converging or escaping and use packing on each fixed bounded region. Discard zero limiting masses. No positive limiting mass can jump to a discarded site, by reversibility. Bounded jump and packing preserve each retained row sum, and tightness preserves total mass and every finite word law. The auxiliary gap passes first on finitely supported tests by convergence of the variance and quadratic form, then by density. We have an exact countable stationary readout with this auxiliary gap.

**Transferring a hidden gap without changing the measured equations.** On this exact atomic realization use the isometry \(J\) and bounded real multipliers \(D_i\) of (29). Fix one listed step \(P\) and its continuum heat \(K\). We have
\[
                  PJ=JK,\qquad PD_iJ=JKA_i.
\]
The interpolation of Theorem 13 gives uniformly finite energy support of each row. Apply [DI1](../equivalence_20261227b/degree_times_interval.md) in symmetric counting coordinates to a smooth function which is one at 1 and zero on the remaining reached heat spectrum. In probability coordinates write \(Z=PZ_fP\). Then \(Z\) is self-adjoint with finite propagation and
\[
 ZJ=J\Pi_0,\quad ZD_iJ=J\Pi_0 A_i,\quad Z1=1,\quad
                     |Z|\le C\sum_{j=0}^q P^j
\]
entrywise for fixed \(C,q\). Here \(\Pi_0\) projects onto constants. The sandwich is essential because raw emissions need only obey the propagated identity.

Set
\[
                          S=P-Z(I-B)Z.
\]
The correction annihilates both \(J\) and \(D_iJ\), since \(I-B\) kills constants. Symmetry, finite propagation and uniform absolute row bounds hold for \(S\). It also has a centered upper gap. Indeed \(Z1=1\), the absolute-entry domination and Cauchy–Schwarz give
\[
 \|(I-Z)v\|_2^2\le C'\sum_{j=0}^q\sum_{x,y}
           \pi_x P^j(x,y)|v_x-v_y|^2\le C''\mathcal E_P(v).
\]
The last bound follows from \(1-u^j\le j(1-u)\) on \([-1,1]\). For centered \(v\), \(Zv\) is centered too, whence
\[
 \langle v,(I-S)v\rangle=\mathcal E_P(v)+\mathcal E_B(Zv)
       \ge \mathcal E_P(v)+g\|Zv\|_2^2\gtrsim\|v\|_2^2 .
\]
After conjugation by the square roots of the stationary masses, these are exactly (F2)–(F3). The compression \(J^*D_iJ=A_i\) follows by the two propagated identities and injectivity of \(K\). This proves CS by F.

The gap hypothesis in CS is an extra condition on the **witnessing sequence**. It need not follow for a particular sequence from word convergence. One can duplicate a model into equally weighted, mutually distant copies with unchanged word law. Whether every attainable word law admits some uniformly expanding replacement remains open here.
