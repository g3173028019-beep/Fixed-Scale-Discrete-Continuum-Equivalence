# Exact full-lattice Markov dilations and an obstruction in smooth dimension four

## 1. A stronger form of the upgrade question

Use an existing reversible probability chain \(P\) on \(X\) with strictly positive masses \(\pi_x\), finite graph balls, and finite-dimensional entire cutoff \(V_P=\mathbf1_{[\beta,1]}(P)L^2(\pi)\), \(0<\beta<1\). It can in particular be an all-length comparison for a smooth heat band at a fixed positive step. A Markov dilation asks for a surjection \(\phi\) from the new sites onto \(X\), stationary law pushing forward to \(\pi\), and a reversible step \(Q\) with
\[
                 QJ=JP,\qquad (Jf)(z)=f(\phi(z)).
 \tag{FD1}
\]
This preserves the whole old process and therefore all the desired observations, by using the copied probes. Requiring only the observed heat record, or even keeping its reached isometry, is weaker. The distinction will be strict in §5.

For a reversible \(Q\), equality of the projected one- and two-step stationary transition laws already forces (FD1). Indeed the equalities are \(J^*QJ=P\) and \(J^*Q^2J=P^2\), and their difference in the form
\[
            (QJ-JP)^*(QJ-JP)=J^*Q^2J-P^2
\]
is zero. In particular the obstruction below covers equality of projected stationary processes without any additional assumption about initial conditions.

## 2. A finite repair for the extra spectrum

**Lemma FD.** There is a finite set \(F\subset X\) such that every nonzero \(g\in L^2(\pi)\) supported outside it satisfies
\[
                          \langle g,Pg\rangle<\beta\|g\|^2.
 \tag{FD2}
\]
The inequality is strict for each vector, without a uniform margin below \(\beta\).

**Proof.** If no finite set suffices even with a non-strict inequality, construct more than \(\dim V_P\) nonzero finitely supported vectors with quotient \(>\beta\), each outside the closed one-neighborhood of all previously chosen supports. At each stage choose a violating vector on the complement of this finite set and truncate it, preserving strict violation by norm continuity. Their supports are disjoint and all cross terms for \(P\) vanish. Their span would have every nonzero quotient \(>\beta\), contradicting the spectral bound on \(V_P^\perp\). Thus for some finite \(F_0\) the compression to \(F_0^c\) is at most \(\beta I\).

Enlarge \(F_0\) to contain finitely many coordinates on which evaluation is injective on the finite-dimensional eigenspace at \(\beta\). The compression bound persists. Let \(F\) be the closed one-neighborhood of this enlarged set \(F_0\). If some \(g\) supported outside \(F\) attains equality, positivity of \(\beta I-P\) on the compression forces the compressed eigen-equation on \(F_0^c\). On \(F_0\) both \(g\) and \(Pg\) vanish by the one-step collar. Hence \(g\) is a global eigenfunction at \(\beta\) vanishing at the selected coordinates and is zero. This proves (FD2). \(\square\)

**Theorem FD1.** Suppose there is a reversible stochastic dilation \(Q\) satisfying (FD1) on all of \(a\mathbb Z^n\) with positive masses, bounded jumps, every nearest-neighbor pair and every loop positive. Suppose each \(\phi\)-fiber is finite, without a uniform bound on its size. Then there is such a dilation with the **exact entire cutoff** \(J V_P\), on the same sites and stationary masses. The jump bound may increase. A positive semidefinite \(Q\) gives a positive semidefinite result.

**Proof.** Let \(A\) average conditionally within each fiber over \(F\) in Lemma FD, and act by the identity elsewhere. It is a reversible stochastic orthogonal projection. Only finitely many finite fibers are averaged. Thus \(Q'=AQA\) has bounded jumps, is reversible stochastic and satisfies (FD1). Every old positive entry is still positive by the positive diagonal of \(A\). Positive semidefiniteness, if present, is preserved.

The subspace \(J L^2(\pi)\) reduces both steps. For \(v\) orthogonal to this subspace put \(w=Av\). Then \(w\) vanishes over \(F\). Let \(\rho_x\) be the conditional probability on the fiber at \(x\) and \(g(x)=\|w\|_{L^2(\rho_x)}\). For each positive \(P_{xy}\) the restrictions of \(Q\) between the two fibers, divided by \(P_{xy}\), give a stochastic transfer with conditional marginals \(\rho_x,\rho_y\). The first marginal follows from (FD1), the second from reversibility of \(Q,P\). Jensen or Cauchy–Schwarz on that coupling gives
\[
     |\langle v,Q'v\rangle|=|\langle w,Qw\rangle|
              \le\sum_{x,y}\pi_x P_{xy}g(x)g(y)=\langle g,Pg\rangle.
\]
For \(w\ne0\) the latter is \(<\beta\|g\|^2=\beta\|w\|^2\le\beta\|v\|^2\) by (FD2). If \(w=0\) the strict bound against \(\beta\|v\|^2\) holds for nonzero \(v\) directly. Thus no extra spectral point above the cutoff and no extra eigenvector at its endpoint occurs. All visible spectral data, including the original multiplicity at the endpoint, persist exactly on the copied space. \(\square\)

For a finite common family, take the union of the finitely many repair sets and the same conditional averaging for every step. The copied process remains exact for all mixed words even when the hidden blocks do not commute. No assertion of one bounded repair set over an arbitrary infinite time interval follows.

## 3. A criterion with only fiber couplings

For an irreducible old chain, a bounded-jump dilation with **one** finite fiber already has all fibers finite. Indeed every point over an adjacent state must have a positive neighbor over the first state by (FD1), and its fiber is thus in a finite union of bounded physical balls. Iterate along paths.

**Corollary FDC.** Existence with finite fibers, full occupancy, nearest-neighbor edges, loops and the exact cutoff is equivalent to the following conditions on the old transition support.

* Partition \(a\mathbb Z^n\) into finite nonempty fibers \(Y_x\), \(x\in X\). Give each fiber a strictly positive probability vector \(\rho_x\).
* For each positive \(P_{xy}\) choose a coupling \(C_{xy}\) of \(\rho_x,\rho_y\) with \(C_{yx}=C_{xy}^{\mathsf T}\), taking absent couplings to be zero. Require a common bound on the Euclidean distances used by the couplings, and strictly positive coupling weight on every lattice nearest-neighbor pair and loop.

Given such data put \(\widehat\pi_z=\pi_x\rho_x(z)\) for \(z\in Y_x\), and
\[
                  Q(z,z')=P_{xy}\,C_{xy}(z,z')/\rho_x(z)
                    \quad(z\in Y_x,\ z'\in Y_y).
 \tag{FD3}
\]
The marginal equation gives (FD1) and stochasticity. Detailed balance is immediate. Apply FD1 for the cutoff. Conversely the conditional probabilities and edge couplings of any actual dilation satisfy the conditions by the computation in §2. In particular the problem of honoring the sharp spectral endpoint adds **no extra restriction** to the geometric coupling data in this finite-fiber reversible problem.

For positive semidefiniteness one sufficient condition is that \(P\ge0\) and the couplings are pair marginals of a common random selection \(Z_x\in Y_x\) with law \(\rho_x\), using \(Z_x\) twice on a loop. In that case
\[
                 \langle v,Qv\rangle_{\widehat\pi}
                      =\mathbb E\langle (v(Z_x))_x,
                                            P(v(Z_x))_x\rangle_\pi\ge0 .
\]
The test vector on the right is square integrable almost surely by Tonelli. More generally, given \(P\ge0\), an exact equivalent additional condition for a positive semidefinite upgrade is that some coupling system as above have a matrix (FD3) with finite-dimensional negative spectral subspace. Necessity follows by using the desired dilation itself. For sufficiency the disjoint-support argument of Lemma FD applied to \(-Q\) at threshold zero gives nonnegative quadratic form for \(Q\) off a finite collection of lattice sites. Include their old fibers in the averaging of Theorem FD1. Then \(Av\) for \(v\perp J L^2(\pi)\) vanishes on those sites, so \(AQA\) is positive semidefinite there. It is already so on the copied space.

**Example.** On the orthant \(\mathbb N_0^n\) take any reversible bounded-jump chain with positive masses, positive loops and all spatial nearest-neighbor pairs. Suppose it has a finite-dimensional entire cutoff as above. Map the full lattice to the orthant by absolute values in integer coordinates. Choose a common vector of independent uniform signs and lift each \(x\) by those signs to the corresponding full-lattice point. Its pair marginals satisfy the coupling requirement. The two signs of any coordinate are compatible whenever the two corresponding nonzero entries of a nearest-neighbor pair both occur, and a zero imposes no restriction. The jumps of each lifted edge retain their old length. FD1 therefore fills the ambient lattice in the original dimension at the original step, preserving positive semidefiniteness when present. This also works on a half-line, where a single bounded-jump placement onto a two-ended line would be problematic. The finite repair prevents the unwanted multiplicity arising from simply taking two independent copies.

## 4. Any Markov dilation forces metric doubling

This necessary condition allows **infinite fibers**. Let \(G\) be the support graph of the original chain and suppose a full nearest-neighbor lattice with jumps of at most \(J\) in integer sup norm carries a dilation satisfying (FD1). In integer coordinates \(\phi\) sends each unit lattice edge to one support edge or a point. From any lift \(z\) of \(x\) every \(G\)-path starting at \(x\) can be lifted from \(z\) one edge at a time by (FD1). Thus
\[
             B_R^G(x)\subseteq \phi(z+[-JR,JR]^n_{\mathbb Z}),
             \qquad d_G(\phi(z_1),\phi(z_2))\le\|z_1-z_2\|_1 .
\]
For \(1\le r\le R\), cover the cube by \(O_{J,n}((R/r)^n)\) integer subcubes of one-norm diameter at most \(r\), allowing singletons when \(r<n\). Their images in \(G\) each fit a graph ball of radius \(r\). Hence \(G\) must have the uniform estimate
\[
        N_r(B_R^G(x))\le C_{J,n}(R/r)^n ,
 \tag{FD4}
\]
where \(N_r\) is the least number of radius-\(r\) balls needed for a cover. This implies metric doubling, a stronger condition than uniform polynomial upper growth. In the following example no finite \(n\) can supply such a dilation.

## 5. A nondoubling minimal model of the first four-torus phases

Use [F, §§1–4](../dimensions_20261227/duality_max_embedding.md) with \(r=4\) and \(L(u)=(1+\log_B u)^2\) in its notation. We list the exact properties of that construction used here.

1. The full lattice \(a\mathbb Z^5\) is filled by a uniformly bounded number of conditional atoms above each location. In the upper copy the locations are \((x,\omega)\in\mathbb Z^4\times\Omega\), where \(\Omega\) is the set of finite-support binary strings, numbered by nonnegative integers. Their lattice cell addresses are \((x,\pi_{x_1}(\omega))\), with \(\pi_0\) the identity. Here these \(\pi_i\) are **permutations**, unrelated to the stationary probability. The lower copy fills the negative heights.
2. At fixed \(\omega\) all spatial unit moves communicate, including all conditional pairs over them. At every fixed location all conditional pairs communicate. Every original support jump changes the four spatial coordinates by at most a fixed \(J_0\ge1\) in sup norm. Original support balls have sizes at most \(C(1+R)^4\log^2(2+R)\) uniformly, by the graph bounds of F and [E](../dimensions_20261227/duality_max_growth.md).
3. The means over the auxiliary clusters satisfy (GF4)–(GF5) of [GFM](general_fill.md). In particular they admit a small convex change of their mean motion without changing the observed identities, positive semidefiniteness or the closed cutoff. The law and unital isometry are unchanged.

In GFM first use a cell motion \(C\) joining **only** consecutive nonnegative heights in the spatial column \(x=0\), with all cluster pairs over each such neighboring pair of locations. Take the lazy Metropolis probabilities of that proof on these edges with holding elsewhere. The old cluster graph degree and number of clusters at each location are uniformly bounded. Thus this single change adds exactly the required vertical edges at zero, retaining all old positive entries. Call the resulting support graph \(G\), and the old one \(G_0\). The added jumps have bounded Euclidean length by property 1. The new model still realizes all positive-gap observations of the full first phase band at the original time on the entire five-dimensional lattice. It has uniform polynomial upper growth by packing. Its minimum dimension is five by the [four-torus lower bound](../dimensions_20261227/duality_max_quotients.md).

Fix an atom over the origin with height zero. For an integer \(R\) select one vertex \(v_j\) in the upper copy over \((R e_2,j)\) for every \(0\le j\le R\). All of them belong to the radius-\(2R\) ball in \(G\): first move vertically at zero, then in the second spatial direction without changing the string. Put \(r=\lfloor R/(8J_0)\rfloor\). Any ball of radius \(r\) in \(G\) meeting some \(v_j\) has all its selected vertices in the radius-\(2r\) ball in **\(G_0\)** about that \(v_j\). Indeed a path of length \(2r\) from \(v_j\) cannot reach spatial zero, where every new edge lies.

If \(b\) selected vertices occur in this radius-\(2r\) old ball, its enlargement by \(R\) in \(G_0\) contains at least \(c b R^4\) sites. From each selected vertex all spatial sites within one-norm \(R\) on its original string are reachable, and different strings give disjoint sets even though their displayed height may change with \(x_1\). Property 2 now gives \(b\le C'\log^2(2+R)\). Consequently
\[
                  N_r(B_{2R}^G(o))\ge
                      \frac{R+1}{C'\log^2(2+R)}\longrightarrow\infty ,
\]
contradicting (FD4) for every finite dimension, since \(R/r\) is bounded.

Thus **no reversible Markov dilation**, even with unbounded or infinite fibers, can turn this particular smooth comparison into a full nearest-neighbor model in any finite dimension. Even projection to a fixed positive integer power of its transition is impossible. Holding ensures that the support graph of the power contains every old edge and that distances shrink by at most the power index, so the nondoubling property persists.

Nevertheless, applying GFM a second time, now with every neighboring cell pair, gives a full nearest-neighbor model on exactly the same five-dimensional lattice with the same masses and measured isometry. For this second use, if the initial margin in (GF5) was \(c\le1\) and the first change had size \(\epsilon<c\), the new margin is at least \(\min((c-\epsilon)/(1-\epsilon),1)>0\). The mean still has a strict gap below the required threshold. The new operator thus gives all the same tested words and the same entire band. It cannot preserve the full old process under projection. This separates the two notions of an upgrade without producing a gap between their **observational** dimension minima.

## 6. Filling by finitely many differently placed copies

Here is a way to combine the finite repair with the observed-data upgrade, retaining the time step. It only requires a finite collection of bounded-jump address maps whose **union** covers the integer lattice.

**Proposition FDM.** Assume the cells of [GFM](general_fill.md) have bounded size and satisfy (GF4)–(GF5). Suppose a fixed number \(m\) of address maps from the old cells to \(\mathbb Z^n\) are each bounded-jump on old edges and have bounded fibers. Suppose the union of their images is all of \(\mathbb Z^n\). Then the old record has a full nearest-neighbor comparison in dimension \(n\) with exactly its original time, the whole spectral cutoff and reversibility. It can be positive semidefinite if the old model is. The law and measured vectors are duplicated, with the same probes on each copy. The new step need not project to the old process.

**Proof.** Take \(m\) copies with equal shares of the original law, placing each copy using its own address map. Initially use \(P\otimes I_m\). Apply the averaging of §2 on a finite core, taking whole cells for this core and averaging only the copies of each old site. Enlarge the core further as needed below. The proof of FD1 applies verbatim even before the placement on the final lattice, since the finite repair and its finitely many neighbors have bounded images. It removes the extra high spectrum from the copy differences and retains the entire copied image. The Markov factor at this stage is exact.

The averaging also preserves the decomposition into cell means and their complement, since the same averaging matrix on copy indices is used throughout each cell. The compressed mean operator is the same repair applied to \(B\otimes I_m\). On equal copies its nonconstant spectrum still has upper bound \(b<\beta\). On copy differences the averaged vector vanishes in the core. For a scalar component \(v\) vanishing there,
\[
        \langle v,Bv\rangle
        \le b\|v\|^2+(1-b)|\langle v,1\rangle|^2
        \le\big(b+(1-b)\mu(\text{outside core})\big)\|v\|^2.
\]
Choose the finite core large enough that this upper bound is strictly below \(\beta\). If the bound is negative after the estimate, use zero as an upper bound for the compressed operator on copy differences. The entrywise domination in (GF5) is preserved by averaging on both sides, because all copy matrices are nonnegative and conditional expectation intertwines them. The conditional mean equations hold in every copied cell. We may therefore use GFM on the joint set of copied cells, whose addresses are now surjective with bounded fibers. This proves FDM. \(\square\)

For example, on a coarsely covered half-line two reflected placements suffice after grouping periodically into intervals of a sufficiently large fixed size. More generally finitely many invertible linear changes of a separated placement suffice if together their images are coarsely dense. Group the outputs into large cubes as in [§2 of the direct upgrade](general_fill.md). This allows many original placements with large holes. The proposition does not assume that the original hidden spectrum has any uniform margin below the cutoff.

## 7. A complete criterion allowing infinite fibers

**Theorem FDA.** The geometric coupling test of FDC remains necessary and sufficient without the finiteness of the fibers, with the following one additional requirement. On every individual fiber there must exist a reversible bounded-jump stochastic motion for its conditional law, with a strict spectral upper gap on the orthogonal complement of the constants. The jump bound and gap of these auxiliary motions may depend arbitrarily on the fiber. No uniformity over the old states is required. If positive semidefiniteness of the final step is prescribed, additionally require that the candidate coupling matrix (FD3) be positive semidefinite. In this version (FD3) need not yet have the correct cutoff.

Here the old stationary eigenvalue is simple, as for a connected comparison with the full nontrivial band. Finiteness of the dimension of its entire band and old finite graph neighborhoods are retained. The result applies to the common specified spacing and one prescribed step at its original time.

**Necessity.** In any actual dilation with the correct cutoff, the top of the spectrum off constants is strictly below one. Let \(D=(I+Q)/2\), \(B=(I+P)/2\), and \(\delta=\|D|_{1^\perp}\|<1\). For each \(x\) the normalized return matrix on \(Y_x\),
\[
       T_{x,k}(z,z')=\frac{D^k(z,z')}{B^k(x,x)}
                       \qquad (z,z'\in Y_x),
\]
is stochastic by (FD1). It is reversible for \(\rho_x\) and has bounded jumps for fixed \(k\). Since \(B\) is positive semidefinite, \(B^k(x,x)\ge\pi_x\) by projecting the normalized point onto the constant. A mean-zero function on the fiber, extended by zero, is globally mean-zero. Thus \(\|T_{x,k}|_{1^\perp}\|\le\delta^k/\pi_x\), strictly below one for a sufficiently large \(k\) depending on the fiber. This proves necessity, including for infinite fibers.

**Sufficiency.** Use (FD3) to define \(Q\). Choose \(F_0\) so the compression of \(P\) outside \(F_0\) is bounded above by \(\beta I\), and enlarge it to capture the endpoint eigenspace as in Lemma FD. Put \(F=N[F_0]\). On each fiber over \(F\), take a lazy power of its auxiliary motion with mean-zero norm at most \(\epsilon\), where \(0<3\epsilon^2<\beta\). Use the identity elsewhere and denote the resulting block motion by \(A\). All its jumps are bounded because only finitely many distinct fibers are modified. It has positive holding and satisfies \(AJ=J\). Put \(Q'=AQA\). Its support contains the former support, it has finite propagation, and it is reversible stochastic, preserving positive semidefiniteness if imposed. It still gives (FD1).

For \(v\perp J L^2(\pi)\), put \(g(x)=\|(Av)|_{Y_x}\|_{\rho_x}\). Write \(g=g_0+g_1+g_2\) by restriction to \(F_0,F\setminus F_0,X\setminus F\), respectively. By Jensen as before,
\[
 \begin{split}
     |\langle v,Q'v\rangle|
       &\le \langle g,Pg\rangle\\
       &\le \beta\|g_1+g_2\|^2+\|g_0\|^2+2\|g_0\|\|g_1\|\\
       &\le \beta\|g_2\|^2+3(\|g_0\|^2+\|g_1\|^2).
 \end{split}
\]
The first inequality in the estimate of the old quadratic form uses \(g_0\) having no edges to \(g_2\). The last two squared norms together are at most \(\epsilon^2\|v|_{\phi^{-1}F}\|^2\). If \(v\) has a nonzero part on these fibers, the result is strictly less than \(\beta\|v\|^2\). Otherwise use the strict exterior inequality (FD2). This proves the entire cutoff with no uniform hidden margin. \(\square\)

An immediate application extends FDM to countably many differently placed copies indexed by a connected graph of uniformly bounded degree. Require joint coverage of all integer addresses, bounded total occupancy per lattice cell, uniformly bounded image jumps for the old edges in each copy, and a bounded displacement between copies of **one fixed base site** along every edge of the copy-index graph. For each other fixed site, the displacement between copies along each edge of the copy-index graph is then bounded, with a bound allowed to depend on its old graph distance from the base. Give the copy indices a probability proportional to \(\rho^{\operatorname{dist}(o,j)}\) with \(\rho\) sufficiently small. The biased spanning-tree walk and its gap estimate in [E, §6](../dimensions_20261227/duality_max_growth.md) give the required auxiliary motions on every fiber. Apply the above averaging on the chosen finite collection of old cells, with one common copy motion there. The same conditional mean argument as in FDM works, enlarging the repaired collection first and taking the auxiliary norm small enough to give a strict upper margin on the copied mean motion. Indeed the same exterior estimate there has a uniform bound strictly below \(\beta\) once the unmodified portion has sufficiently small mass. The lemma's proof only used bounded local occupancy and bounded jumps in the integer addresses up to the final lattice assignment, so the initial positions need not yet be distinct. The final duplication and nearest-neighbor repair are those of GFM.
