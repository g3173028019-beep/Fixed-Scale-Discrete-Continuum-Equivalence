# NI. A geometric and signed transport criterion for the full flat torus record

## 1. What is being classified

Let \(d\ge1\). Let \(Y\) be any infinite connected bounded-degree graph. A realization **over \(Y\)** is on a countable set mapping to \(Y\) with uniformly bounded point multiplicities and bounded edge jumps in \(Y\). Full recovery of the support graph up to quasi-isometry will be a conclusion. The continuum model is a flat \(d\)-torus with any fixed complete finite spectral band containing a basis of characters and their real and imaginary parts. Use an integer basis for which those characters are the coordinate phases. Thus
\[
        K_t\chi_p=e^{-tQ(p)}\chi_p,\qquad p\in\mathbb Z^d ,
\]
where \(Q\) is a positive definite quadratic form. The all-order protocol uses all stationary words with nonempty positive gaps and mixed compositions. The band identification is common, unital, isometric onto the entire closed cutoff at each time and intertwines the restricted actions. The steps are stochastic and reversible for one strictly positive probability, and the observed representatives are bounded. The identification and all sites are unknown.

Write \(A\) for an auxiliary connected bounded-degree graph with a regular map to \(Y\). In this chapter regular means Lipschitz with uniformly bounded point multiplicities. The following purely discrete test does **not** involve the values of \(Q\), any heat time, observed functions, observation tensors or a torus multiplication representation.

* Take unit vectors \(\sigma_u\ge0\) in real counting \(\ell^2(A)\) for \(u\in\mathbb N_0^d\), with supports \(I_u\) and uniformly bounded overlap \(\sup_x\#\{u:x\in I_u\}<\infty\). Require \(I_0=A\).
* For coordinate neighbors \(u,v\) choose real matrices \(R_{v,u}=R_{u,v}^\top:\ell^2(I_u)\to\ell^2(I_v)\) with
\[
                          R_{v,u}\sigma_u=\sigma_v .             \tag{NI1}
\]
Both orientations are required. Equivalently put a signed transport of margins \(\sigma_u^2,\sigma_v^2\) on local incidence pairs, with entry \(R_{v,u}(y,x)\sigma_v(y)\sigma_u(x)\). Projections and vectors on \(I_u\) are padded by zero when convenient.
* There is a symmetric entrywise nonnegative counting matrix \(B\) with edge support the diagonal and the edges of \(A\), with
\[
          B\sigma_0=\sigma_0,\quad B\ge0\ \text{in spectral order},
          \qquad \|B|_{\sigma_0^\perp}\|<1,\qquad
                    B_{xx}\ge b>0 .
\]
For some fixed integer \(D\) and constant \(C\) require the entrywise bounds
\[
             |R_{v,u}|\ \le\
           \exp(C(1+|u|_\infty)^2)\, B^D .                     \tag{NI2}
\]
The inequalities concern **absolute** sizes of entries. They make the transports absolutely summable at each pair of labels, by Cauchy–Schwarz and contractivity. The independent test on \(B\) is a local spectral gap for a root law, not a match of any continuum eigenvalue.

**Theorem NI.** The following statements are equivalent.

1. There exists a realization over \(Y\) for a single infinite set of positive times, with a uniform jump bound.
2. The signed transport test passes.
3. For **every** flat \(d\)-torus, every finite complete band and every compact interval of strictly positive times, there exists a realization over \(Y\) of all the mixed words on that interval. The comparison may depend on the torus, band and interval. The steps can be commuting and positive semidefinite and have one common support.

If \(Y\) has \(V_Y(R)\le C_0(1+R)^s\), item 1 can be replaced by existence at a fixed finite list of rational rank \(>s\) on the basis-containing band. Item 3 applies in particular to that list. For a Euclidean lattice \(Y\), finite slot blow-ups place in the same dimension with any prescribed spacing. For a general graph one may put its own separated bounded-jump placement after this test if it has one.

There is a more precise support conclusion. If item 1 uses actual support \(A\), the comparison of item 3 can have support exactly a fixed finite blow-up of a bounded power of \(A\), hence quasi-isometric to that same graph. If the original support is transitive then so are this power and blow-up. Thus quasi-isometry-class existence in item 1 is equivalent to the same requirement on the auxiliary graph in the test. There is no assertion about arbitrary transfer of (NI2) under a quasi-isometry, or retention of every original edge and no others.

**One positive time at the critical degree.** If \(V_Y(R)=o(R^{d+2})\) along an unbounded sequence, existence of an arbitrary single-time realization over \(Y\) for the basis-containing band already suffices for item 1. The Fourier sparsity proof in [KM, Theorem KM and Section 4](../dimensions_20261227/kernel_mixed.md) uses precisely the uniform growth bound to contradict a lower ball bound valid at every sufficiently large radius. Equivalently use [CTF, Equation (CTF2)](../equivalence_20261227b/compact_time_flat.md) in the character case. The uniform Fourier bound also follows with \(o(R^{d+3})\) on a subsequence if using the extra arithmetic input of [KP](../dimensions_20261227/kernel_planes.md). The component maps to \(Y\) are regular, so each such upper bound on \(Y\) transfers to the support by counting its projected balls. Bounded Fourier support replaces exactly the first paragraph of the overlap proof below. Its remaining signed transports need just the single step. Thus all the equivalences, including the quasi-isometry-class statement and the floor-preserving version of Section 5, hold also for one time at nonabelian critical growth degree \(d+1\).

## 2. Necessity from arbitrary systems

Use the actual union support \(A\). Its degree is bounded by regular mapping into \(Y\) and bounded degree of \(Y\). The simple stationary eigenvalue implies connectedness, since any union component indicator is stationary. Pass to symmetric counting coordinates and write \(r_p\) for the image of \(\chi_p\) under the full reached isometry, so \(r_0(x)=\sqrt{\pi_x}\). The isometry exists by the [Gram identities F](../dcet2/lead_frame.md). All characters are reached since the coordinate phases are observed and the heat never kills a mode. For the step \(P=P_t\) in counting coordinates and the bounded multiplication \(M_{g_j}\) by the representative of the \(j\)-th phase in probability coordinates, these identities give
\[
          P r_p=b_p r_p,\qquad P M_{g_j} r_p=b_{p+e_j}r_{p+e_j},
                    \quad b_p=e^{-tQ(p)} .                      \tag{NI3}
\]

First we need bounded overlap, even if eigenspace multiplicities grow. Each row lies in at most \(K\) energies, uniformly in the site. Indeed every one-step heat translate lies in the short neighboring span, by taking adjoints. On any \(l\) occupied energies and \(l\) different times the exponential matrix is invertible by Rolle induction, giving the bound. With a finite list of rank \(r>s\) use \(\binom{l+r}{r}\) different sums of length through \(l\). For some fixed \(l\) this exceeds the uniform \(O((1+l)^s)\) bound for a row ball. This again gives bounded energy support. Positive powers of a single listed heat now interpolate each function of these energies on that row. In particular multiplication by the \(j\)-th smooth phase maps the row to the span of rows within \(K\) steps, by the adjoint version of (NI3). Hence the set of occupied \(Q(p+e_j)\) at the row is bounded uniformly for each \(j\). The list
\[
                   Q(p),\quad Q(p+e_1),\ldots,Q(p+e_d)
\]
determines \(p\) uniquely by subtracting \(Q(p)\) and using nondegeneracy of the quadratic form. The product of the \(d+1\) finite bounds proves bounded overlap for the **individual Fourier frequencies**.

Take \(I_p=\{x:r_p(x)\ne0\}\), \(\sigma_p=|r_p|\) and \(z_p(x)=r_p(x)/|r_p(x)|\) there, restricting to the nonnegative orthant. For \(q=p+e_j\) put
\[
         R_{q,p}(y,x)=\frac{\operatorname{Re}
          (\overline{z_q(y)}(P M_{g_j} P)(y,x)z_p(x))}{b_p b_q}
                                 \quad(y\in I_q,\ x\in I_p).
\]
By (NI3) the numerator matrix before taking phases and real parts sends \(r_p\) to \(b_p b_q r_q\), and its adjoint sends \(r_q\) to \(b_p b_q r_p\), using the conjugate phase. This proves (NI1). The modulus of its entries before dividing is at most \(\|g_j\|_\infty P^2(y,x)\).

Choose \(B\) as a convex combination of the identity with weight \(1/2\) and all listed steps with positive weights summing to \(1/2\), including a fixed positive weight at the chosen \(P\). For uncountably many steps choose a countable subfamily covering the countable edges. Each step is a symmetric contraction with eigenvector \(r_0\) at one. The chosen complete band cutoff gives a strict upper gap on \(r_0^\perp\) for \(P\), so \(B\) is positive semidefinite and has the stated norm bound. Since \((b_p b_q)^{-1}\le e^{C(1+|p|_\infty)^2}\) and \(B^2\) dominates a fixed multiple of \(P^2\), (NI2) holds.

One may use \(\mathbb Z^d\) in this derivation. The graph of all positive incidences \((p,x)\) joining nonzero transport entries has a Lipschitz quotient to \(\mathbb Z^d\), also from any of its connected components. Every desired neighboring label has at least one lift by the nonzero margin. Its map to \(A\) is regular by bounded overlap and the propagation bound. Signs of the entries do **not** prevent lifting, and on any finite component over an edge or a cube the total masses over the base vertices are equal by summing margins. These statements apply to [NC](nil_collapse.md). For the test over an orthant one can alternatively use \(|p_j|\) in each coordinate to extend to the full lattice, increasing overlap by at most \(2^d\).



## 3. Local channels from signed transports

Suppose (NI1)–(NI2) hold, and fix a new flat torus and band and a positive time interval \([t_0,t_1]\), \(0<t_0\le t_1<\infty\). Use the normalized real sine and cosine basis \(\phi_i\), \(i\in I\), with one signed choice of representative frequency \(v_i\) for each nonzero pair \(\{\pm v\}\). Put \(h_i=|v_i|_\infty\) and \(\lambda_i=Q'(v_i)\) for the new quadratic form \(Q'\), with \(\lambda_i\ge c_0 h_i^2\), \(c_0>0\). The output band consists of the unit and \(i\in O\subset I\), finite with \(h_i\le L\) for a fixed integer \(L\ge1\) on \(O\). Write \(\Lambda\) for its cutoff. For \(p\in O\) put \(T_{pij}=\int \phi_p\phi_i\phi_j\). A nonzero triple forces
\[
       \big\| |v_i|-|v_j|\big\|_\infty\le L
\]
where the inner absolute values are componentwise. For fixed \(p,i\) there are at most a fixed number of such \(j\), by the product identities for sines and cosines.

Give each vertex \(x\in A\) exactly \(S\) slots, with one head slot for \(0\) and one for each other incident type, filling the remaining slots without a mark. Take the integer \(S\ge2\) larger than the overlap. Set the slot probabilities \(\nu(x,s)=\sigma_0(x)^2/S\). Work first on the counting space of the slots, writing \(J_u:\ell^2(I_u)\to\ell^2(\text{slots})\) for the canonical inclusion. The images are orthogonal. Let \(J_*\) take a vertex vector into the slots by splitting equally among the \(S-1\) nonhead slots, with coefficient \(1/\sqrt{S-1}\). Write \(E_S\) for the averaging matrix on the \(S\) slots. For a large fixed \(N\), to be chosen before the heat-tail parameters, let
\[
  B_* = B^N\otimes E_S,\qquad
  \|B|_{\sigma_0^\perp}\|^N<e^{-t_1\Lambda},\qquad N\ge2dD+1 .
\]
Its principal vector is \(\alpha=\sqrt{\nu}\). Its support is all slot pairs at graph distance at most \(N\) in the underlying \(A\).

A profile is a unit nonnegative vector on the type indices plus the symbol \(*\), supported either on \(0,*\) or on one unit cube of types. For the first kind put
\[
             V_w=w_0 J_0^*+w_*J_*^*,\qquad
             a_w=V_w^*\sigma_0,\qquad W_w=V_w^*V_w .
\]
For the second choose a vertex \(h\) of its support. For each \(u\) in its support, compose the matrices \(R\) along a coordinate path of length at most \(d\) from \(u\) to \(h\) within that cube to obtain \(H_{h,u}\), with \(H_{h,h}=I\). Use
\[
          V_w=\sum_{u} w_u H_{h,u}J_u^*,\qquad
          a_w=V_w^*\sigma_h,\qquad W_w=V_w^*V_w .
\]
In particular both choices give the same data for the pure head. By (NI1), \(H_{h,u}\sigma_u=\sigma_h\) and \(H_{h,u}^*\sigma_h=\sigma_u\). It follows that in the second family \(a_w=\sum_u w_u J_u\sigma_u\), independent of the paths and anchor \(h\). Both families have unit \(a_w\), and for any two profiles of the same family
\[
      W_w a_{w'}=\langle w,w'\rangle a_w,\qquad W_w a_w=a_w .
                                                               \tag{NI4}
\]
For the second family this follows by applying \(V_w\) to \(a_{w'}\), which gives \(\sum_u w_u w'_u\sigma_h\), regardless of the anchor for \(w'\). No joint coupling at all vertices of any cube is used. The operators \(W_w\) are positive semidefinite, and are supported on the slots where \(a_w\) is nonzero in both variables.

By (NI2), the lower holding bound for \(B\) and the path length bound,
\[
   |W_w|\le C_1 e^{C_2(1+\max_u|u|_\infty)^2} B_*
                                \quad\text{entrywise}.           \tag{NI5}
\]
Here and below the maximum is zero for the first family. Indeed a slot-to-slot block of the second family has up to \(2d\) factors dominated by the indicated multiples of \(B^D\), with all intermediate restrictions bounded entrywise by removal of restrictions. For any \(k\le N\), \(B^N\ge b^{N-k}B^k\) entrywise. This also covers diagonal blocks and first-family matrices within a vertex. The constants do not depend on the threshold or interpolation speed chosen next.

Choose integers \(H\ge2L\), \(T\ge1\), eventually large. Use
\[
            w^0=S^{-1/2}e_0+\sqrt{1-S^{-1}}\,e_* .
\]
For \(h_i\le H+L\) use profile \(w^0\), so \(a_i=\alpha\). When \(h_i\le H\) put \(W_i=B_*\) instead of the profile matrix. On \(H+L\le h_i\le H+L+T=:h'\) rotate the first profile at constant angular speed along the shorter unit arc from \(w^0\) to \(e_0\). For \(h_i\ge h'\) use the second family with
\[
             w_i=\bigotimes_{j=1}^d
                   \xi\big((|v_{i,j}|-h'-L)_+/T\big).
\]
Here \(\xi(u)=\cos(\pi (u-k)/2)e_k+\sin(\pi (u-k)/2)e_{k+1}\) on \([k,k+1]\). Thus the pure-head plateau lasts through \(h'+L\). The active count per slot is uniformly bounded once \(H,T\) are fixed, since in the second family a given type confines each absolute frequency component to an interval of bounded length. Put \(a_i=a_{w_i}\), and \(W_i=W_{w_i}\) with the low replacement above. Neighbors in any nonzero triple satisfy
\[
       W_j a_i=\omega_{ij}^{-1}a_j,\qquad
       \omega_{ij}=\langle w_i,w_j\rangle^{-1}\in[1,1+\varepsilon_*] .
                                                               \tag{NI6}
\]
Indeed the width-\(L\) plateaus ensure either common family or identical constant ratio profiles at a replaced low output. Both rotations have a Lipschitz bound \(C_d/T\) along frequency increments in absolute coordinates. We can make \(\varepsilon_*\) arbitrarily small. Also \(\omega_{ij}=1\) for nonzero triples when either \(i\) or \(j\) is observed.

The key quantitative point is that every active type has \(|u|_\infty\le 1+h_i/T\). Thus, after choosing \(T\) large enough, for all \(h_i>H\) and all listed \(t\),
\[
         |e^{-t\lambda_i} W_i|
                         \ \le\ C_3 e^{-t_0 c_0 h_i^2/2} B_* .
                                                               \tag{NI7}
\]
Increasing \(H\) decreases the sum of these bounds to zero, leaving \(C_3\) fixed. This tolerates the full quadratic exponential in (NI2). It avoids assuming a uniform norm bound on signed transports at high types.



## 4. Completing the exact stochastic realization

Use the finite conditional law at each slot from [Theorem S, Section 6](../dcet2/lead_spectral.md), with the real eigenbasis above. We recall the parameter choices because (NI7) allows signed local comparisons. Let \(c_*\) be the positive minimum of the continuum heat density over the interval and both spatial variables, which exists by the periodized Gaussian formula. For sufficiently small fixed \(0<\epsilon\le1/8\) impose
\[
           12\epsilon\sum_i e^{-t_0\lambda_i}\|\phi_i\|_\infty^2
                                                <c_*/4 .
\]
Choose \(T\) so that (NI7) holds and the upper bound for \(\omega_{ij}-1\) in (NI6), times the maximal absolute row sum of \((\sum_{p\in O}|T_{pij}|)_{ij}\), is less than \(\kappa/2\) from S, Section 6, for this \(\epsilon\). The row sum is finite uniformly in \(i\) by the frequency shifts and \(\|\phi_i\|_\infty\le\sqrt2\). Now choose \(H\) sufficiently large so that
\[
 \sum_{h_i>H}\left(2 e^{-t_0\lambda_i}
                  +8 C_3 e^{-t_0 c_0 h_i^2/2}\right)<c_*/4,
    \qquad \sup_{h_i>H} C_3 e^{-t_0 c_0 h_i^2/2}<e^{-t_1\Lambda} .
\]

The conditional law gives centered orthonormal variables \(A_i\) on the active indices at that slot, bounded by \(2\sqrt2\), with \(A_i\) within \(4\epsilon\|\phi_i\|_\infty\) of the corresponding continuum value at a cubature point. For \(p\in O\), \(\mathbb E(A_p A_i A_j)=\omega_{ij}T_{pij}\) for every nonzero triple, and the other such moments vanish. These are exactly the hypotheses of the finite law there. To ensure equal counts and a common lower bound on each conditional atom, we need cubature for all products of at most four active indices. Each product expands into at most 16 characters, with a uniformly bounded list size over the slots. A grid on the full torus of fixed order alone need not work on arbitrary high indices. Here is one way to obtain uniform **positive probabilities**, allowing the points to vary. Choose independent Haar samples \(y_1,\ldots,y_m\) in a common large fixed number \(m\). For the finite list \(\psi\) of distinct real normalized sine and cosine functions at nonzero frequencies in these expansions, the expectation is zero and second moment identity. All entries are bounded by \(\sqrt2\). With positive probability the sample mean \(v\) is arbitrarily small and the centered sample covariance \(G\) has eigenvalues in \([1/2,2]\), by the variance bounds entrywise and the uniform finite list size. Choose such a sample and give point \(y_j\) probability
\[
             m^{-1}\big(1-(\psi(y_j)-v)^\top G^{-1}v\big).
\]
These sum to one, give zero means exactly, and are at least \(1/(2m)\) by the chosen smallness of \(v\). Empty lists use equal probabilities. This avoids any dependence on the largest active frequency. Add a fixed finite number of independent signs, padding unused ones. In particular the conditional atom count and positive lower bound are uniform. The observed labels are bounded. No assertion of a finite image of the labels is needed.

After conjugating counting matrices \(W_i,B_*\) into the \(\nu\)-weighted coordinates, denote them by \(\widetilde W_i,\widetilde B_*\). Put \(\widetilde a_i=a_i/\alpha\). With \(F_0,F_i\) the conditional coefficients against \(1,A_i\), extended by zero on absent indices, set
\[
     U1=1,\qquad U\phi_i=\widetilde a_i A_i,\qquad
     P_t F=\widetilde B_* F_0+
                    \sum_i e^{-t\lambda_i}A_i\widetilde W_i F_i .
\]
Conditional orthogonality and unit norms of the counting vectors make \(U\) isometric. The orthogonal channel decomposition makes the \(P_t\)'s commuting, reversible and positive semidefinite. After the low channels, the norms are strictly below the cutoff by (NI7) and the choice of \(H\). Low channels and the conditional mean have strictly smaller complementary norm by the choice of \(N\), and unobserved low constants have energies above \(\Lambda\). Hence the full cutoff is recovered.

On any positive slot pair of \(\widetilde B_*\), divide the entry by that value and by the conditional mass of the destination atom. The constant plus core contribution approximates the kernel at the two cubature points to within the core perturbation and omitted tail bounds above. The signed high contribution is bounded in absolute value using (NI7). The resulting quotient exceeds \(c_*/2\). All other entries vanish. The row sum is one. This proves exact support on **all** pairs of atoms over cells of \(A\)-distance at most \(N\) and nowhere else. If the probability-coordinate \(B\) has a positive floor on its support then the new transitions do also.

Identity (NI6) gives \(P_tU=UK_t\), using \(W_i a_i=a_i\). Multiplication of \(U\phi_i\) by an observed representative \(A_p\) has mean \(\delta_{pi}\) and coefficient \(\omega_{ij}T_{pij}\widetilde a_i\) on active \(j\), zero when the triple vanishes. Applying \(\widetilde W_j\) cancels the reciprocal, proving \(P_t M_{U\phi_p}U=U K_t M_{\phi_p}\). This proves all mixed positive-gap identities and completes NI. The converse from item 3 to item 1 uses any nondegenerate compact positive interval.



## 5. Exact supports in a specified coarse class

There is a stronger invariance statement than the direct support assertion. Call a regular map *coarsely onto* if its image is a net, with one finite covering radius.

**Theorem NI3.** Fix a connected bounded-degree reference graph \(Y\). The following conditions are equivalent.

1. Some comparison as in NI, item 1, has support quasi-isometric to \(Y\).
2. The test of NI passes for an auxiliary graph \(A\) admitting a coarsely onto regular map to \(Y\).
3. The test of NI passes on a fixed finite blow-up of a graph power of \(Y\).
4. Every flat \(d\)-torus band as in NI, item 3, can be realized on a support exactly equal to a fixed finite blow-up of a graph power of \(Y\), for all mixed times on any prescribed compact positive interval. The power and blow-up can depend on the chosen band and interval.

For the implications \(1\Rightarrow2\) and \(3\Rightarrow4\Rightarrow1\) use NI. We prove \(2\Rightarrow3\). Fix a regular map \(f:A\to Y\) with covering radius \(R\). Increase the fixed integer \(R\) as needed to at least one and the jump bound of \(f\).

**Step 1, making the map onto.** Add one new leaf to a vertex \(x_y\) of \(A\) for each missing \(y\in Y\), choosing \(x_y\) with \(d_Y(f(x_y),y)\le R\). Map the leaf to \(y\). The number of leaves at any one vertex is uniformly bounded, since the relevant target ball has bounded size. Denote the enlarged vertex set by \(A'\), the resulting map by \(f'\), and each old vertex together with its assigned leaves by a cluster. Split counting vectors isometrically by the map \(J\) which replaces a value by its constant vector on the cluster, divided by the square root of the cluster size.

If no leaves were needed one can take \(J=I\). Otherwise use \(\sigma'_u=J\sigma_u\), \(R'_{v,u}=JR_{v,u}J^*\), \(B'=JBJ^*\), with graph given by the off-diagonal support of \(B'\). The root is positive, the overlap is unchanged and (NI1) holds. The matrix \(B'\) has the required positive holding and spectral gap since the new orthogonal directions are killed. Also \(|R'_{v,u}|\le J|R_{v,u}|J^*\) and \((B')^D=JB^DJ^*\) for \(D\ge1\), which may be assumed by the holding bound. This proves (NI2). The map \(f'\) is onto, regular and of jump bound \(\le3R\).

**Step 2, adding all missing edges.** Write \(F_y=f'^{-1}(y)\), nonempty of uniformly bounded size. Expand \(A'\) further by bounded duplication inside every \(F_y\) to have the same cardinality \(k\) over each \(y\), as in Step 1, obtaining carrier \(Y\times\{1,\ldots,k\}\), root \(\sigma''_0\), matrix \(B''\), and lifted test data. Use an integer \(r\ge3R\) bounding all its projected jumps. Impose the support of the full finite blow-up of the \(r\)-th power of \(Y\) on this new vertex set. There is a reversible stochastic motion on this support with the prescribed stationary probability \((\sigma''_0)^2\), by putting probability
\[
      \frac1{4\Delta}\min\{1,(\sigma''_0(y')/\sigma''_0(y))^2\}
\]
on each nonloop directed edge between the new vertices \(y,y'\), where \(\Delta\ge1\) bounds the degree, and filling the rest by holding. It is positive semidefinite by its holding bound. In counting coordinates call it \(C\). Replace \(B''\) by \((B''+C)/2\). The spectral gap persists by the norm bound on the orthogonal complement of the root, and (NI2) still holds since the new \(D\)-th power dominates \(2^{-D}(B'')^D\) entrywise. The proof of NI now gives item 4 directly. A graph power of a full finite blow-up of a graph power is again of that form.

This proves item 3, and hence all the equivalences. \(\square\)

In the test the bounded number of scalar copies of a location allows their root masses to vary widely. Merging all of them at once does not obviously preserve (NI2). One special case does admit a direct scalar test, as follows.

**With a positive transition floor.** If the original comparison in item 1 has one uniform positive lower bound on every nonzero transition probability, one can use \(Y\) itself in item 3 and also require a positive floor in item 4. In the necessity proof of NI, if infinitely many operators occur, the balancing matrix \(B\) may have small entries even under a floor on the steps. Instead use the lazy local Metropolis motion on the whole support as just described. Adjacent mass ratios lie between fixed positive bounds by reversibility and the floor. Its entrywise support therefore has a positive floor, and its gap follows by comparison of the Dirichlet form to any one original step. Its suitable power dominates the absolute matrices required for (NI2). Splitting into boundedly many copies at Step 1 preserves mass comparability across all old edges and the floor. Because the map in item 1 is a quasi-isometry, two vertices over the same location or at projected distance bounded by a fixed constant have uniformly comparable masses, even after the bounded splitting.

Now set
\[
       s_u(y)=\Big(\sum_{x\in F_y}\sigma'_u(x)^2\Big)^{1/2}.
\]
On each \(s_u(y)>0\), send the \(y\)-coordinate vector by \(J_u\) to \(\sigma'_u|_{F_y}/s_u(y)\) supported on \(F_y\). These are isometries on the supported subspaces. The vectors \(s_u\) and the matrices \(S_{v,u}=J_v^*R'_{v,u}J_u\) satisfy (NI1), with finite overlap by bounded point fibers. Use \(J_0^*B'J_0\) as the counting matrix for the root. It fixes \(s_0\) and preserves the upper norm bound off the root by compression. Mix it equally with a lazy Metropolis motion on the projected radius-\(3R\) graph power, using the stationary probability \(s_0^2\). The latter motion has a positive floor since every such location pair has bounded mass ratio. Its counting entries have a positive floor as well. Thus the new matrix has the full powered support and a positive floor. Inequality (NI2) follows since the compressed \(S\)-matrices have propagation at most \(3RD\), their entries are bounded by the norm bound \(\exp(C(1+|u|_\infty)^2)\) before compression, and every permitted pair has a lower bound in the \(D\)-th power. Here the scalar test has precisely one vertex over each location, with the graph-power jump convention. If the unpowered graph on \(Y\) is desired, use instead its own lazy Metropolis motion with these masses. Its gap follows by routing the finitely bounded-length powered jumps along shortest paths. At each edge the number of such endpoint pairs is uniformly bounded, their endpoint masses are comparable to the edge masses, and the energy along a length-\(3R\) path is bounded by \(3R\) times the sum of the squared edge differences. Increase \(D\) by the corresponding factor. The floor conclusion for the final stochastic realization follows from Section 4.

Conversely, a witness on a finite blow-up of a graph power with a probability-coordinate floor on \(B\) supplies such a realization by NI. In particular these existence statements with a floor are also invariant under quasi-isometry of bounded-degree supports. No floor is needed in the main equivalence above.
