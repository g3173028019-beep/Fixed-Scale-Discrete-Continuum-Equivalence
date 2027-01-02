# Three branches admit countable realization at every positive tick

There is a sharp distinction between three and four independent futures from a shared state. A single countable randomization can reproduce every test with three branches of arbitrary lengths. For ordinary heat with strictly positive continuous likelihoods, the entire branching experiment can even be run on a single stationary reversible countable Markov model. Four branches rule out **every** countable conditional mixture for a nonconstant continuous observation by [BH §8.2](branches.md). This is a statement about positive waiting times and the observation protocol. No upper jump bound is imposed in the first construction.

The argument is independent of spectral growth. It matches the cubic tensor on a dense algebra using a countable martingale transform, keeping a compact list of positive functions uniformly positive. The compact list can be infinite.

## 1. A countable isometry preserving all cubic products

Let \((X,\mu)\) be a compact metric probability space with full support. Fix a compact family \(\mathcal F\subset C(X,\mathbb R)\) and a tolerance \(\epsilon>0\). There are a countable probability space \((A,\pi)\), a unital real isometry
\[
                       J:L^2(X,\mu)\to L^2(A,\pi)
\]
and points \(x_a\in X\) with the following properties.

* At each atom \(a\), \(Ju(a)\) is integration against a bounded signed density with respect to \(\mu\), of integral one.
* The chosen family is uniformly controlled, with
\[
             \sup_{a\in A,\ f\in\mathcal F}|Jf(a)-f(x_a)|<\epsilon.
\]
* For any bounded \(u\) with \(Ju\) bounded, and arbitrary \(v,w\in L^2\), one has
\[
           \int_A (Ju)(Jv)(Jw)\,d\pi=\int_X uvw\,d\mu .          \tag{MC1}
\]
In particular \(J^*M_{Ju}J=M_u\).

**Proof.** Take successive refining finite Borel partitions \(\mathcal P_0,\mathcal P_1,\ldots\) with meshes tending to zero. Ignore null cells. Let \(E_j\) be averaging on the cells, and let \(D_j=E_j-E_{j-1}\) for \(j\ge1\). These are mutually orthogonal increments. On an auxiliary probability space choose \(N\ge1\) with \(\Pr(N=j)=p_j=2^{-j}\). Conditional on \(N=j\), let \(Z_j\) be supported on the two roots of
\[
                z^2-z=R_j,\qquad
       R_j=\frac{\Pr(N\le j)}{p_j},
\]
with mean zero. Thus its second and third moments are both \(R_j\). Independently choose a point \(x\sim\mu\), retaining only its cell at level \(N\). This gives the countable probability \((A,\pi)\). Put
\[
          Ju=E_{N-1}u+Z_N D_Nu
              =E_0u+\sum_{j\ge1} A_jD_ju,
     \quad
     A_j=\begin{cases}1&N>j,\\ Z_j&N=j,\\0&N<j.\end{cases}       \tag{MC2}
\]
Each evaluation is a finite signed average. We have
\[
       \mathbb E A_j^2=\mathbb E A_j^3=1,\qquad
       \mathbb E A_i A_j^2=1\quad(1\le i<j).
\]
Indeed the earlier coefficient is one whenever the later is active. This is the reason to keep every earlier increment unchanged.

For finite-level step functions expand any triple, writing \(E_0\) as the degree-zero slot with multiplier one. The integral of a product containing a unique highest strictly positive level vanishes by conditioning on the preceding partition. When the highest level occurs at least twice its scalar multiplier has expectation one. Thus all triple integrals agree. Taking the third factor to be the unit proves isometry, which extends by density. Pointwise evaluation in the target is continuous at every retained atom, so (MC2) still gives the extension. To verify (MC1) take \(v,w\) first of finite level. Their images are bounded since each involves only finitely many possible exceptional coefficients. Approximate \(u\) in \(L^2\) by step functions. Finally take arbitrary \(v,w\) by \(L^2\) continuity with the two bounded multipliers \(u,Ju\).

Choose the mesh at level \(j-1\) so every \(f\in\mathcal F\) oscillates on each such cell by less than \(\epsilon/(2+2\max|Z_j|)\). This is possible by compactness. Both averages at a level-\(j\) atom lie within this oscillation of the value at any representative point in the cell. The displayed uniform estimate follows. \(\square\)

## 2. All positive clocks bounded away from zero

Let \(K_t\) be the heat operators on a closed connected Riemannian manifold with probability volume and fix any \(t_0>0\). The next construction gives **a single countable reversible chain family**, not merely a mixing law for the root.

**Theorem MC.** For every finite strictly positive continuous likelihood alphabet, the three-branch table over all waits \(t\ge t_0\) admits a common stationary countable realization, with uniformly positive likelihoods. The transitions are reversible, positive semidefinite, additive in elapsed time and have a common strictly positive minorant times the stationary probability. Every branch starts with a positive wait. The statement holds for individual branch lengths without bound. With arbitrary continuous likelihoods taking values in \([0,1]\) the three-branch table still has a common countable root mixture at these waits, with no assertion about the likelihoods on that root chain.

**Proof.** In (MC2) arrange that for each signed density \(h_a\) of row \(a\), one has
\[
       \sup_a\|K_{t_0/2} h_a-k_{t_0/2}(\cdot,x_a)\|_\infty<\epsilon .
\]
Just add the compact family of kernel sections at the indicated time to \(\mathcal F\). For \(s\ge t_0\), define \(P_s=J K_s J^*\). With respect to the atomic probability its kernel is
\[
             \langle K_{t_0/2}h_a,K_{s-t_0}K_{t_0/2}h_b\rangle .
\]
It differs from \(k_s(x_a,x_b)\) by at most \(2\epsilon+\epsilon^2\), using sup-norm contraction, self-adjointness and the unit \(L^1\) norm of actual kernel sections. The latter kernels have a common positive lower bound by heat composition and compactness. Thus small \(\epsilon\) gives the claimed positive minorant. Unitality, stationarity, reversibility, positivity in spectral order and the composition rule follow from \(J^*J=I\) and \(J1=1\).

Include all likelihoods in \(\mathcal F\). For a strictly positive alphabet, small \(\epsilon\) makes the \(Jf_i\) valid positive probabilities. The identity
\[
                 P_s M_{Jf_i} J=J K_s M_{f_i}                    \tag{MC3}
\]
follows from (MC1). Thus every hidden conditional word column after one initial step equals \(J\) applied to its continuum counterpart. All columns are bounded on both sides because both models are stochastic. Apply (MC1) to the three columns.

For the assertion about countable root mixtures drop the likelihood test from the construction and just require \(K_{t_0/2} h_a>0\) by the same approximation. From root \(a\) at first wait \(s\), use the ordinary continuum from density \(K_s h_a\) onward. This is a genuine conditional law, consistent under further initial waits, and the same coefficient identity for the columns holds by construction. This proves MC. \(\square\)

On any separated infinite placement the strictly positive transitions above have unbounded jumps. Their additive rule does not conflict with [the grading obstruction](schedule.md), which assumes local finiteness. The construction works for arbitrarily early **fixed** \(t_0\), with an alphabet and root set chosen for that lower endpoint. No single construction here passes to \(t_0=0\).


## 3. Sharp power costs of the elementary construction

Suppose a compact metric probability space has partitions of mesh \(r\) with at most \(C r^{-d}\) cells, nested at all dyadic scales. This holds on a closed Riemannian manifold by taking finitely many bounded coordinate patches and dyadic subdivision in each, keeping a disjoint chart assignment. If the prescribed compact family has uniform Hölder exponent \(\beta\in(0,1]\), then (MC2) can achieve
\[
                 \sum_a\pi_a^\alpha<\infty
                      \quad\text{for all }\alpha>d/(d+2\beta).
\]
Choose the level \(j-1\) mesh comparable to \(c\,2^{-j/(2\beta)}\) by dyadic rounding, with sufficiently small \(c>0\). At fixed \(N=j\) there are \(O(2^{jd/(2\beta)})\) atoms and their total mass is \(2^{-j}\). Concavity gives exactly the bound, with the usual trivial assertion at powers above one.

Here is a contrasting constraint. On a closed \(d\)-manifold, require for every member of the **entire** unit Hölder ball a uniform bound \(\|Ju\|_\infty\le C\) under any linear isometry to a countable probability space, without any third moment hypothesis. For \(m\asymp r^{-d}\) take disjoint small bumps of height \(r^\beta\) in balls of radius \(r\) inside a fixed coordinate box, with centers separated by at least \(4r\). The bumps can be translates of a fixed smooth bump after scaling. After multiplication by a fixed constant all their signed sums have Hölder norm at most one, and their \(L^2\) norms are bounded below by \(c r^{d/2+\beta}\). At each atom the sum of the absolute values of the images is at most \(C\), by choosing signs separately for the estimate at that atom.

Divide the individual bumps by their \(L^2\) norms to obtain an orthonormal list. Write the masses of the atoms in nonincreasing order. The sum of squared row norms in probability-weighted coordinates is \(m\). Each row contributes at most one by orthonormality, and at most \(C' r^{-d-2\beta}\pi_a\) by the preceding bound. Thus
\[
              \sum_{a>m/2}\pi_a\ge c m^{-2\beta/d}.
\]
If \(\sum_a\pi_a^\alpha<\infty\) for some \(0<\alpha<1\), monotone summability gives \(\pi_a=o(a^{-1/\alpha})\), hence the tail is \(o(m^{1-1/\alpha})\). We obtain the strict necessary condition \(\alpha>d/(d+2\beta)\). Thus the threshold achieved above is exact for simultaneous boundedness on the whole Hölder ball. The bound does not apply just from having a fixed finite list of smooth measured likelihoods.

## 4. A concentrated construction for smooth data

For any finite smooth alphabet the countable realization of MC may be chosen with
\[
                    \sum_{a\in A}\pi_a^\alpha<\infty
                          \quad\text{for every }\alpha>0.         \tag{MC4}
\]
Here strict positivity is used for the all-countable chain. For the root mixture the same assertion holds for arbitrary marks. The argument below uses the shell decomposition of [BH §11](branches.md) with a change of construction at low frequencies.

Start with a real orthonormal basis of eigenfunctions, \(\phi_0=1\), and frequency \((1+\lambda_i)^{1/2}\) for energy \(\lambda_i\). Group in shells of frequencies \([2^k,2^{k+1})\). All shell cardinalities and individual sup norms grow at most polynomially in the frequency. The finite likelihood list and the kernel sections at \(t_0/2\) have uniformly rapidly decaying coefficients. We shall construct a centered orthonormal family of coordinates \(C_i\), \(i>0\), with the prescribed third tensor. Their low entries will be small perturbations of common point evaluations, and all higher entries will have a common subexponential envelope adapted to the smooth data.
**Proof.** Use the local sphere construction of [BC §12](branches.md). Its only inputs from the spherical model are a countable unital cubic identity and row bounds on finitely many derivatives of a test function, with constants independent of the small coordinate pieces. We replace the countable spherical law by the following one with subpolynomial tail counts and a row estimate on a bounded family of smooth functions. The estimate on the sphere will use a fixed sequence of derivative bounds for that family rather than a single finite-order norm.

Let \(\phi_i\), \(i\ge1\), be the real spherical harmonics of positive degree, orthonormal in probability measure, and write \(n_i\ge1\) for the degree. The sphere dimension is fixed. There are at most \(C(1+n)^B\) labels through degree \(n\), with \(\|\phi_i\|_\infty\le C(1+n_i)^B\). For a nonzero triple \(T_{ijk}=\int\phi_i\phi_j\phi_k\), order the labels by nondecreasing degrees and then by index. Then
\[
                   n_i\le n_j\le n_k\le 2 n_j,\qquad
                   |T_{ijk}|\le C(1+n_i)^B                       \tag{MC5}
\]
by polynomial degree and Cauchy–Schwarz. We use entire shells to avoid charging an unbounded covariance cost to a fixed low coordinate.

Let \(S_l\) be the dyadic shell \(2^l\le n_i<2^{l+1}\). Choose a nondecreasing sequence \(D_l\ge 2^l\) with \(\log D_l/l\to\infty\), slowly enough that
\[
          \sum_{l\ge0} D_{l+1}\,2^{Cl}
                  \sup_{u\in\mathcal F_*}\max_{i\in S_l}
                          |\widehat u_i|<\infty                 \tag{MC6}
\]
for every fixed \(C>0\), where \(\mathcal F_*\) is the required bounded family in \(C^\infty\) on the sphere. This is possible by the uniform faster-than-any-power decay of the coefficients. For example take a stepwise increasing sequence of integer slopes tending to infinity, setting \(D_l=2^{l a_l}\) and requiring the coefficient bounds one shell earlier to beat \(2^{-3 l a_l}\) from the start of each step. An initial finite segment is irrelevant.

For a distinguished least index \(i\) and a shell \(l\) meeting the tail \(j\ge i\), consider the symmetric matrix on \(S_l\cup S_{l+1}\) with entries
\[
         Q_{jk}=T_{ijk}/(1+\mathbf1_{i=j}+\mathbf1_{i=k})
\]
when \(j,k\ge i\) and the smaller of their shell numbers is \(l\), zero otherwise. Its operator norm is bounded independently of \(l\) by \(L_i=10(1+\|\phi_i\|_\infty)\). Indeed start with multiplication by \(\phi_i\), compress to the two tail shells and remove the upper principal block. Rescale the distinguished row and column off the diagonal by \(1/2\) and its diagonal by \(1/3\), realized by a bounded number of orthogonal coordinate compressions. Denote \(M_i=D\,i^2 L_i\) for a fixed large constant \(D\). Assign this packet probability
\[
        p_{il}=\eta i^{-2} M_i^{-2} D_l^{-2} .
\]
Use a fair sign \(R\) and a centrally symmetric random vector \(\xi\) with covariance identity on the two shells, independent of \(R\). Use the uniform probability on the \(2h\) vectors \(\pm\sqrt h\,e_j\) in dimension \(h\), so the number of outcomes in the packet is polynomial in \(2^l\). On this packet put
\[
 C=M_i R e_i+
       \sqrt{L_i/(p_{il}M_i)}\,(1+R Q/L_i)^{1/2}\xi .
\]
Use the identity matrix for \(1\) in the square root. As in the cubic packet calculation in BH, the weighted third tensor is the sum of the three placements of \(e_i\) against \(Q\). The diagonal denominator precisely corrects repetitions of the minimum. All nonzero triples occur by (MC5). The unconditioned covariance is diagonal. The variance charged to the distinguished index by its first term summed in \(l\) is \(O(\eta i^{-2})\). Each coordinate meets at most two shells per distinguished index in the second term, with total cost bounded by \(2\sum_i 1/(D i^2)\). Taking \(D\) large and \(\eta\) small leaves at least half of each variance and probability free.

Fill each missing variance by a separate symmetric single-index packet with amplitude \(A(1+i)^2D_l\) on index \(i\) in shell \(l\), for fixed \(A\) large enough to leave unused probability, and put the rest at zero. There are only polynomially many atoms in \(2^l\) attached to shell \(l\), each of mass \(O(D_l^{-2})\). This proves (MC4). All outputs have finite support in the harmonics. At every atom and every \(i\in S_l\), \(|C_i|\le C'2^{B'l}D_l\) for some fixed constants: if \(i\) is the distinguished index this follows from the polynomial bound on \(M_i\), and the other contribution comes only from packets on the same or preceding shell. The unit and these coordinates therefore give a unital isometry preserving all finite harmonic triple products.

For precision on the passage to small pieces, use the construction in [BC §12.2](branches.md). Each piece is the image of one fixed sphere by a smooth map \(\Phi_j\) of diameter \(O(\delta)\) and derivatives of all positive orders \(O_k(\delta)\), for a mesh \(\delta\). The pushforward of uniform sphere probability is uniform simplex probability in its affine chart. The density of the actual conditional volume relative to this probability pulls back to \(a_j^3\), where \(a_j-1=O_k(\delta)\) at every derivative order by (BH28). The constants at each fixed order are independent of mesh and piece. For all meshes in a countable refining sequence take the family of pullbacks
\[
       a_j(f\circ\Phi_j-f(x_j))/\delta,\qquad (a_j-1)/\delta
\]
for the finite list of smooth marks and all heat sections \(f=k_{t_0/2}(x,\cdot)\) with \(x\in M\), and \(x_j\) any point of the piece. This family is bounded in \(C^\infty\), so take it for \(\mathcal F_*\). The coefficient estimates (MC6) give a uniform bound on every transformed member by its absolutely summable spherical expansion. Writing \(L_c\) for the sphere rows, \(m_{jc}=L_c a_j=1+O(\delta)\). Consequently the ratios \(L_c(a_j f\circ\Phi_j)/m_{jc}\) for the likelihood and kernel values are uniformly within \(O(\delta)\) of the point values. Only one variable of the kernel needs control, by the argument of §2.

At a sufficiently fine fixed mesh use precisely the rows \(Ju(j,c)=L_c(a_j u\circ\Phi_j)/m_{jc}\) and masses \(\mu_j\omega_c m_{jc}^3\), with \(\mu_j\) the piece mass and \(\omega_c\) the sphere atom mass. The third powers cancel. On the unit, marks and kernel sections, all needed cubic expansions converge by (MC6). The second-moment identity on all \(L^2\) inputs follows by the same cancellation with one unit factor: for finite harmonic tests \(v,w\), \(\mathbb E[L_c(a_j)L_c(v)L_c(w)]=\int a_j v w\). Pass to all \(v,w\in L^2\) using boundedness of the first factor and the isometry. The same argument with \(a_j f\circ\Phi_j\) in its place gives the exact compression for each mark, and for each kernel section. For smoothings \(K_s u\), \(s\ge t_0\), integrate the kernel-section identity against the smoothed input, using uniform boundedness of the transformed sections. Thus the conditional branch columns after a wait also have the required triple identity. The finite sum over pieces preserves (MC4). This proves the stated construction. \(\square\)

The concentration conclusion is compatible with the lower bound in §3: the bounded family of smooth data used here has uniform bounds at every derivative order, whereas the entire Hölder ball has no such bounds.
