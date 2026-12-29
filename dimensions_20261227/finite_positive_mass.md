# Stationary concentration and the amplitudes reached at finite order

27 December 2026. Use [FP1–FP3](finite_positive_size.md), with a fixed flat torus, time, complete finite band containing a character basis, and \(m\) factors at strictly positive gaps. Throughout \(q=\lfloor m/2\rfloor\). In addition to the sharp geometric costs there is a sharp price in **global** stationary mass variation, even when the nonzero transition probabilities have a uniform floor.

## 1. Statement

Put
\[
   B=q^{d/n},\qquad
   J_*=\begin{cases}
       B/q,& n<d,\\
       (1+\log q)^{1/d},&n=d,\\
       1,&n>d .
   \end{cases}
\]
Use the dimensionless geometric units of a fixed separation \(a>0\). For a countable or finite model enumerate stationary masses in nonincreasing order as \(\pi_{(1)},\pi_{(2)},\ldots\). Let \(f_p\) be the normalized reached orthonormal functions of FP1, \(p\in\mathcal A_q=\{p:|p|_1\le q\}\), let \(N_q=|\mathcal A_q|\asymp q^d\) and set
\[
             E_q=\sup_x\Big(\sum_{p\in\mathcal A_q}|f_p(x)|^2\Big)^{1/2}.
\]
This is the norm of point evaluation on the finite reached space, maximized over sites, independent of the orthonormal basis on that space. The original observed functions are only the first few \(f_p\). Their norms need not grow.

**Theorem FP4.** Every model on \(a\)-separated sites in \(\mathbb R^n\) with jump bound \(aJ\) satisfies
\[
 \begin{split}
       \pi_{(N_q)}&\le \min\{1/N_q,\ C e^{-c B/J}/N_q\},\\
       E_q&\ge c\sqrt{N_q}\exp(c B/J),\\
       \max_{p\in\mathcal A_q}\|f_p\|_\infty&\ge c\exp(c B/J).
 \end{split}                                                    \tag{FP19}
\]
The constants depend on the fixed first spectral gap and dimensions. For every \(J_*\le J\le B\) there are matching constructions up to constants in the logarithms, with jumps \(\le C aJ\), on both a finite \(n\)-dimensional cube of side \(\asymp B\) lattice units and **all** of \(a\mathbb Z^n\):
\[
      \pi_{(N_q)}\ge\exp[-C(\log(2+q)+B/J)],\qquad
      E_q\le\exp[C(\log(2+q)+B/J)].                      \tag{FP20}
\]
On the finite cube the same lower bound applies to **every** mass. The degree, nonzero-entry reciprocal and original observed amplitudes remain uniformly bounded. At the optimal geometric scale \(J\asymp J_*\), even the logarithm of the largest *individual* reached amplitude has sharp order \(B/J_*\). At \(n=d=4\) this is \(q/(1+\log q)^{1/4}\). In particular comparable masses on \(O(q^d)\) sites require \(J\gtrsim B\). Section 5 attains **uniform** masses at that full range.

These estimates concern one finite family of measured tensors. Normalizing a long path by products of very small nonzero heat multipliers is an exact algebraic operation. The bounds are not numerical conditioning guarantees.

## 2. The lower estimate

Let \(g>0\) be the gap from 1 to the largest nonconstant multiplier. It is fixed by the complete cutoff. By testing the spectral gap on an indicator, every set \(A\) with stationary measure \(\pi(A)\le1/2\) has outgoing mass at least \(g\pi(A)/2\). For any coordinate function of the physical position divided by \(a\), choose a stationary median. A step changes this scalar by at most \(J\). For the event that it exceeds the median by \(r\ge J\), the outgoing mass is carried by the layer between thresholds \(r-J\) and \(r\). The probability of that event is therefore at most \((1+g/2)^{-1}\) times the probability at threshold \(r-J\), with strict exceedance at both thresholds. Repeat, and apply the same argument below the median. A union bound shows that outside a coordinate cube of half-side \(r\) centered at these medians the total mass is at most \(C e^{-cr/J}\).

Choose \(r=c_n N_q^{1/n}\) with \(c_n>0\) sufficiently small. For all sufficiently large \(q\) the cube contains at most \(N_q/2\) sites by separation. Thus at least \(N_q/2\) of the first \(N_q\) masses lie outside, proving the first bound. By Bessel's inequality \(\pi_x\sum_p |f_p(x)|^2\le1\) at every site. The total weighted integral of that sum is \(N_q\), so at least \(N_q/2\) comes from outside the cube. This gives the other two inequalities. Constants absorb bounded \(q\), since a nonconstant band forces \(J\ge1\).

## 3. An isotropic head box for \(n>d\)

For \(n\le d\), [FP3](finite_positive_size.md) already gives finite head cubes of side comparable to \(B\), with a bounded-degree graph \(Y\) satisfying the map conditions (FP13) in [FP2](finite_positive_upper.md). Head edges have length \(O(J_*)\) in their ordinary placement, including all lattice nearest-neighbor edges. Here we refine FP3 above the torus dimension to a full \(n\)-dimensional cube of side \(\asymp B\), with bounded head jumps.

Use the type bound \(U\asymp q\) of FP2. Take \(n\) cycles of the same dyadic length \(A\asymp_{d,n} U^{d/n}\), choosing the implicit constant large below. Write \(h=n-d>0\) for the number of extra coordinates. Start with the **first range** of FP3 Section 3 using the size \(A\) in place of both cycle lengths, for \(0\le j=|u|_1<2(A-1)\). In every extra coordinate use the same second-clock rule as in the first extra coordinate, with its own leaf input. The pair consisting of the first horizontal and first extra coordinate still determines the stage and progress up to the bounded ambiguities in FP3. All extra coordinates finish at \(y_0=\lfloor(A-1)/2\rfloor\). Each horizontal unrounded center finishes at \(A\), with the usual shifts by \(u_i\). Increments of the type still have uniformly bounded cost.

For \(j\ge2(A-1)\) put \(t=j-2(A-1)\) and \(w=(t,u_1,\ldots,u_{d-1})\). Use unrounded horizontal coordinates \(A+w_i\), rounded and reduced as in FP3. We must distinguish the high parts of \(w\) in the \(h\) remaining axes. There is an \(h\times d\) real matrix \(T\) with entries in \([0,A)\) for which
\[
       \operatorname{dist}_\infty(Tv,A\mathbb Z^h)\ge1
       \quad\text{for every }0\ne v\in\mathbb Z^d,\quad
                         |v|_\infty\le dU/(2A).                   \tag{FP21}
\]
Indeed take independent entries uniform modulo \(A\). For each such nonzero integer \(v\), the \(h\) output residues are independent uniform variables since multiplication by a nonzero integer preserves uniform measure on a circle. A union bound on the failure probability is at most
\[
               (1+dU/A)^d(2/A)^h<1
\]
by choosing the constant in \(A\asymp U^{d/n}\) sufficiently large, enlarging bounded \(U\) if necessary.

Use as actual extra coordinates, modulo \(A\),
\[
          y_0\mathbf1+\left\lfloor \min(t/A,1)\,Tw/(2A)\right\rfloor .
 \tag{FP22}
\]
The formula agrees with the first range at its endpoint. During the ramp \(t\le A\), every \(w_i\le3A\), so the change in (FP22) under a unit type increment is bounded by a constant depending only on \(d\), even for the last ramp step. After the ramp use the bound on entries of \(T\) directly. During the ramp the horizontal residues determine \(w\) up to a bounded number of choices. Afterwards, for any fixed one of the \(2^d\) possible residue tuples of \(w\bmod 2A\), two candidates differ by \(2Av\). Agreement of the rounded extra coordinates modulo \(A\) forces \(\operatorname{dist}_\infty(Tv,A\mathbb Z^h)<1\), so they are equal by (FP21). The last type coordinate follows from \(j\). This proves (FP13) with uniform constants. Permute the cycles into straight intervals as in FP3 and include the inverse images of ordinary nearest-neighbor edges. This gives the desired isotropic head box.

## 4. Trading range for mass variation

Take the head cube just obtained or the appropriate one from FP3. Its side is \(\asymp B\) and all head edges have physical length \(O(J_*)\) in lattice units. Inside it partition into subboxes of side at most \(\max(1,\lfloor J\rfloor)\), by ordinary coordinate intervals with a possible final shorter piece. Give each subbox a rooted binary tree on its own vertices of height \(O(\log(2+q))\) by numbering the vertices breadth first. Connect roots of adjacent subboxes. These extra head edges have length \(O(J)\), preserve uniformly bounded degree, and ensure graph diameter
\[
                       D_*\le C(\log(2+q)+B/J).
\]
Include these edges before constructing the channel operators. For a countably infinite realization tile the lattice by the same head cubes, use identical maps inside each cube, and add physical nearest-neighbor edges crossing the cube boundaries. The image of a leaf under any of the maps remains in its own cube. Conditions (FP13) are unchanged or improved by the extra edges. The degree bound for this enlargement can be fixed before the choice of \(U\).

Use the mean law \(\mu\) of FP2 Section 2 with the root in a central cube. The normalization factor of \(b^{d_Y(o,x)}\) is bounded above and below uniformly by the degree bound and small fixed \(b\). Thus all sites in the central cube have mass at least \(c b^{D_*}\), up to bounded replication and conditional factors. That cube contains at least \(N_q\) sites: the same finite construction before tiling on this cube alone has \(N_q\) orthonormal reached functions. Equivalently one can enlarge the fixed padding factor at the start. This proves the mass assertion of (FP20). Moving from head lattice units to fixed-size site blocks as in FP2 costs only a constant in all asserted lengths.

For the finite system the bound on \(E_q\) follows from the minimum mass. For the tiled system, all leaves contributing to a type pushforward at any cell \(z\) belong to its cube, at distance \(\le D_*\). Therefore \(\mu_u(z)/\mu(z)\le C B^n b^{-D_*}\). In the tensor profiles of FP2 the square of the amplitude at a type-\(u\) slot is at most \(S\mu_u(z)/\mu(z)\), with \(S\) fixed, and all other profiles are uniformly bounded. The conditional labels have modulus at most two. The reached functions \(f_p\) are exactly these normalized images, so summing their squared bounds gives (FP20) globally. This completes the matching logarithmic estimates.

## 5. Uniform stationary weights are possible at full range

On the finite head cube one may replace the geometric law by uniform probability if \(J=B\). We give a direct existence argument retaining bounded degree. On any set of \(M\ge2\) heads choose 12 independent uniform permutations. There is a choice for which every subset \(A\), \(1\le k=|A|\le M/2\), sends at least \(12k/16\) directed edges outside itself in these permutations.

Indeed, for a fixed \(A\), failure means at least \(15/16\) of the \(12k\) directed images lie in \(A\). For any selected subset of \(j\) images the probability that they all lie there is at most \((k/M)^j\), by sampling without replacement within each permutation. The possible selections of at least \(15/16\) of the images number at most \(e^{12k H(1/16)}\), where \(H(p)=-p\log p-(1-p)\log(1-p)\). This follows by giving each selected complement its binomial probability at parameter \(1/16\). With \({M\choose k}\le(eM/k)^k\), the union bound per \(k\) is
\[
           \left[e^{1+12H(1/16)}(k/M)^{12(15/16)-1}\right]^k
                                  \le (1/10)^k .
\]
Summing proves existence. Symmetrize the permutation edges with their inverses in the uniform walk, then mix with a fixed positive fraction of a symmetric walk giving a fixed positive probability to each original head edge, filling with holds using the degree bound. Finally add holding \(1/2\). This gives uniform stationary masses, a fixed positive entry floor, positive semidefiniteness and a fixed lower conductance \(c>0\).

For clarity the gap is uniform by the elementary level-set proof. For a nonnegative \(f\) supported on at most half the heads, integrate the outgoing-flow bound over level sets of \(f^2\). With symmetric stationary flow \(F\) the result is \(c\|f\|_2^2\le\frac12\sum F_{ij}|f_i^2-f_j^2|\). Cauchy–Schwarz and \((f_i+f_j)^2\le2(f_i^2+f_j^2)\) give energy at least \(c^2\|f\|_2^2/2\). Apply to both signs about a median for a general centered function. Their energies sum to at most the original energy, and their squared norms sum to at least the original centered squared norm.

The mean motion therefore replaces \(D_0\) in FP2 with the same needed uniform bounds. The maps still use the original head edges, so the channel support requirement is met. Use the equally likely conditional outcomes there and equally replicate every outcome to make the cell size a fixed \(n\)-th power, for example by taking that power of the original cell count. This yields exactly uniform stationary weights and degree bounded independently of \(q\). The required jumps have length \(O(a B)\), which is the optimal order under comparable masses by (FP19).
