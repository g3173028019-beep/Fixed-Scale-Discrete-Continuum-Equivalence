# The Gaussian identity forces many locally visible null vectors

For a flat \(d\)-torus with the full signed basis phases, write \(m=3d+1\). The following strengthens the structure required of **arbitrary** compact-error comparisons in the lowest open dimension. The proof does not assume sparsity in the Fourier labels, a finite moment bound on their distribution, a particular circuit, or a lower bound on the nonzero transition entries.

**Theorem GAN.** In a reversible comparison as in [KF](../dimensions_20261227/kernel_freedom.md), assume bounded jumps and positive separation in dimension \(m\). Write \(J\) for the reached isometry and \(g_\nu\) for the observed representative of a basis character. There are \(C,c,R_*>0\), independent of the large integer \(R\), with the following property. At a root \(x\) that may depend on \(R\), there are at least \(cR^m\) nonzero, pairwise disjointly supported vectors \(\psi\in\ker P\) within \(B_{CR}(x)\), each supported inside a ball of fixed graph radius \(R_*\). Their vectors
\[
                                J^*M_{g_\nu}\psi                 \tag{G1}
\]
are linearly independent. This holds for each signed basis direction, with the root common to all and with the lists allowed to differ. The root can avoid any prescribed finite set. In particular every such comparison in dimension 13 for the first four-torus phases must have a positive density of local null directions in these growing balls, with independent images under a specified observed multiplier.

If all compactly supported null vectors are killed by \(J^*M_{g_\nu}\) for even one signed basis phase, the uniform ball supremum in bounded degree is at least \(cR^{m+1}\) for large \(R\), so a separated placement requires \(n\ge m+1\). This includes absence of finitely supported null vectors, as in the case of an exposed common stencil. The conclusion also applies when there are arbitrarily many local null vectors invisible to the specified multiplier. All constants may depend on the fixed geometric bounds. No estimate on the norms of the images in (G1) is made.

## 1. A local identity with no compactness hypothesis

Use positive-gap words and a bounded-degree reversible graph, with the counting not requiring completeness of the cutoff or positivity of the spectrum. In the Fourier conventions of [the separator note](focus_torus_algebra.md), write \(h_y=J^*(\mathbf1_y/\pi_y)\), \(U(p)=e^{-Q(p)}\) and \(T=T_\nu\). The operator \(T\) is unitary and invertible on the smooth space. The signed shifts have row defects
\[
       d_{+,y}=T h_y-g_\nu(y)h_y,\qquad
       d_{-,y}=T^{-1}h_y-\overline{g_\nu(y)}h_y .
\]
Here the convention for the signed phase is chosen so \(T U h=P M_{g_\nu} h\) as a row equation. Then \(P d_\pm=0\) coordinatewise, because \(U h=P h\) and row mixing commutes with \(T\). These are also the defect vectors of [GK, Section 2](../dimensions_20261227/growth_max_stencil_kernel.md). Complex conjugation of functions exchanges the two signs since the comparison is real on the real band. Thus the two lists have equal ranks on each finite site set.

Put \(E(S)=\operatorname{span}\{h_y:y\in S\}\) and \(D_\pm(S)=\operatorname{span}\{d_{\pm,y}:y\in S\}\). We claim there is a finite list \(\mathcal L\) of bounded operators built from \(U,T,T^{-1}\), with size bounded in terms of the degree bound \(\Delta\), such that
\[
                U^2 E(S)\ \subseteq\
      \sum_{A\in\mathcal L} A\left(D_+(B_2(S))+D_-(B_2(S))\right)
                                                                 \tag{G2}
\]
for every finite \(S\). In particular
\[
            \dim D_+(B_2(S))=\dim D_-(B_2(S))
                       \ge c_\Delta\dim E(S).                     \tag{G3}
\]
The time power and the two-neighborhood in this assertion are independent even of \(\Delta\).

To prove it, put \(q=e^{-2Q(\nu)}\in(0,1)\). The exact operator identity for every integer \(k\ge0\) is
\[
               T^k U T^{-2k} U T^k=q^{k^2} U^2 .                \tag{G4}
\]
Indeed the two heat exponents are \(Q(p+k\nu)\) and \(Q(p-k\nu)\). Write \(a_y=g_\nu(y)\). In expanding the left side on \(h_y\), use the elementary telescoping
\[
 T^k h_y=a_y^k h_y+\sum_{j=0}^{k-1}a_y^{k-1-j}T^j d_{+,y}
\]
and its negative-shift version, using \(\bar a_y\) for the latter. Between the three shift blocks use \(U h_y=\sum_z P(y,z)h_z\). For \(0\le k\le K=2\Delta^2\) this gives
\[
 q^{k^2}U^2 h_y
       -\sum_{z,w} P(y,z)P(z,w)
                      (a_y\bar a_z^{\,2}a_w)^k h_w
           \ \in\
        \sum_{A\in\mathcal L} A\left(D_+(B_2(y))+D_-(B_2(y))\right).
                                                                 \tag{G5}
\]
One may take in \(\mathcal L\) the operators \(T^k U T^{-2k} U T^j\) for \(j<k\), \(T^k U T^{-j}\) for \(j<2k\) and \(T^j\) for \(j<k\), with indices nonnegative. The sums with \(k=0\) use every zeroth power equal to one, including at zero.

For a fixed \(y\) the second term is a sum of at most \(\Delta^2\) geometric sequences in \(k\) with vector coefficients. The scalar column \((q^{k^2})_{0\le k\le2\Delta^2}\) does not lie in the span of that many scalar geometric progressions, with any complex bases. Its square Hankel matrix at indices \(0\le i,j\le\Delta^2\) is invertible: removing \(q^{i^2}\) and \(q^{j^2}\) gives the Vandermonde matrix of the distinct numbers \(q^{2i}\). A geometric progression contributes rank at most one. Thus a scalar linear combination of (G5), allowed to depend on \(y\), annihilates every geometric sequence and retains \(U^2h_y\). This proves (G2), and injectivity of \(U\) and equality of the two signed ranks give (G3).

In particular (G3) is a lower bound for the actual rank of the defects, even when every nonzero singular value involved is arbitrarily small. This is why no contradiction with compactness alone is inferred.

## 2. From algebraic rank to a visible kernel

Let \(S\) be contained in a finite union of disjoint finite sets \(A_i\). Take a set \(F\) containing both endpoints of every edge joining different sets or leaving the union. Fix the defect sign so that its scalar multiplier in Section 1 is \(\bar g_\nu\). For any complex linear functional \(\Lambda\) on the smooth coefficient space form the scalar function
\[
                               v(y)=\Lambda(d_{\pm,y}).
\]
It satisfies \(P v=0\) pointwise. Restrictions of these functions to \(S\) have dimension \(\dim D_\pm(S)\). Requiring zero on \(F\) still permits a restriction space of dimension at least \(\dim D_\pm(S)-|F|\). The restriction to each \(A_i\), extended by zero, now lies in \(\ker P\) by locality. One can further split \(A_i\) into components for edges of graph distance at most two inside the set, with this distance measured in the original graph: no vertex sees two different such components in a single step. Thus every component restriction is still null.

Let \(\Omega\) be the union of the components meeting \(S\). Write \(\mathcal N\) for the direct sum of the finite null spaces supported separately on these components. For every such \(v\) vanishing on \(F\), its restriction \(\psi=\mathbf1_\Omega v\) belongs to \(\mathcal N\). The map in (G1) is injective on the subspace of these restrictions. Indeed \(J^*\psi=0\) since \(PJ=J U\) and \(U\) is injective on the smooth space. If \(J^*M_{g_\nu}\psi=0\) as well, then
\[
       \|\psi\|_2^2=\sum_{y\in\Omega}\pi_y\bar\psi(y)\Lambda(d_{\pm,y})
        =\Lambda\!\left(T^{\pm1}J^*\bar\psi
                                     -J^*(\bar g_\nu\bar\psi)\right)=0 .
\]
Here \(J\) respects conjugation, and every sum is finite. We conclude
\[
               \dim J^* M_{g_\nu}\mathcal N
                              \ge \dim D_\pm(S)-|F| .             \tag{G6}
\]
Every occurrence of \(v\) in this proof can be taken with a bounded linear functional by first prescribing values on a finite span and extending. No estimate on its norm is needed.

## 3. The geometric consequences

By KF there are constants \(c_d,C_d>0\) and, for each sufficiently large integer \(R\), a root \(x\) outside any prescribed finite set with
\[
               \dim E(B_{\lceil C_d R\rceil}(x))\ge c_d R^m .
\]
Use \(S=B_{\lceil C_d R\rceil+2}(x)\). Estimate (G3) gives \(\dim D_\pm(S)\ge c_d c_\Delta R^m\) for every signed basis direction. If no finite-support null vector has nonzero image under (G1), use a single set \(A_1=B_j(x)\) for any \(j\) between \(\lceil C_d R\rceil+2\) and \(\lceil C_d R\rceil+2+R\). Its two frontier layers can serve as \(F\). By (G6) they have at least \(c_d c_\Delta R^m\) sites. Summing over \(j\), with each site counted at most twice, proves the asserted \(R^{m+1}\) lower bound on the uniform ball supremum. Taking \(R\) comparable to any large prescribed radius is legitimate because the KF tests are available at every large scale.

In dimension \(m\) the set \(S\) lies in a physical cube of side \(C_0 R\) by bounded jumps. Partition space into half-open cubes of fixed side \(L\) larger than twice the jump bound, and retain all sites of all cubes meeting \(S\). They give the \(A_i\). All the required frontier sites, including external ones, lie in the strips of width the jump bound on either side of the cubical grid planes, inside an enlargement of side \(C_0R+O(L)\). For large \(R\ge L\), Euclidean packing bounds their count by \(C_1 R^m/L\), with \(C_1\) independent of \(L,R\). For instance place disjoint balls of radius half the separation at those sites and enlarge the strips by that radius. Choose \(L\) **once** so large that the count is at most \(c_d c_\Delta R^m/2\). Each cube contains at most \(M_L\) sites, a constant now independent of \(R\). Every distance-two component meeting \(S\) lies in its \(2M_L\)-neighborhood and has graph diameter at most \(2M_L\).

Equation (G6) gives at least \(c_d c_\Delta R^m/2\) independent images from the direct sum of component null spaces. A basis for these images may be chosen from individual component images. At most \(M_L\) elements can come from one component. Taking one from each represented component gives the required order \(R^m\) disjointly supported null vectors of uniformly bounded graph diameter, whose images stay independent. This proves GAN. \(\square\)

### A variant independent of the ambient dimension

Local null-space visibility is forced even at graph centers with smaller exponent than \(m\). If a given center admits a subsequence with
\[
        \liminf_{R\to\infty}
              \frac{|B_{3R+4}(x)|}{R\,\dim E(B_R(x))}=0 ,
\]
then on that subsequence the rank of (G1) on null vectors supported in \(B_{2R+4}(x)\) is at least a fixed positive multiple of \(\dim E(B_R(x))\) eventually. Take one intermediate boundary with at most \(2|B_{3R+4}(x)|/R\) frontier vertices in (G6), and apply (G3). This last implication needs no compact-error assumption.

## 4. Exact reconstruction from every enclosing cut

The estimate (G6) admits a linear-span strengthening. For a finite set \(A\) take both endpoints of all crossing edges as \(F\), and write \(\mathcal N_A\) for the null vectors supported on \(A\). Put \(I_A=\{y\in A:B_2(y)\subseteq A\}\). There is a fixed positive integer \(b\) and, for each sign, a fixed finite set \(\mathcal W_\pm\) of positive words of length at most \(b\), depending only on \(d,\Delta\), such that
\[
        U^b E(I_A)\subseteq E(B_b(F))+
           \sum_{\pm}\ \sum_{W\in\mathcal W_\pm}
                          W J^* M_{g_{\pm\nu}}\mathcal N_A .     \tag{G7}
\]
Here \(g_{+\nu}=g_\nu\), \(g_{-\nu}=\bar g_\nu\). In particular if all finitely supported null vectors are invisible for one sign, they are invisible for both by conjugation, and **the same** \(U^b E(S)\) lies in the span of the thickened frontier of every finite \(A\) with \(B_2(S)\subseteq A\). This is an exact statement on the original Hilbert-space rows prior to any localization.

For the proof fix the minus defect as in Section 2. The self-norm argument there proves
\[
             D_-(A)\subseteq
                   D_-(F)+J^*M_{\bar g_\nu}\mathcal N_A .
\]
Indeed if a linear functional annihilates the right side, its defect evaluation truncated to \(A\) is a null vector \(\psi\). Since \(\bar\psi\) is again null, the two terms in the self-norm identity vanish under this functional and \(\psi=0\). Annihilator duality on the finite span proves the inclusion. The other sign follows by conjugation. Apply (G2) and multiply the result on the left by \(U^{b-2}\). By (A1) of [TAR](focus_torus_algebra.md) one may choose \(b\) so large that for every \(A'\in\mathcal L\) all of \(U^{b-2} A'\) and \(U^{b-2}A'T^{\pm1}\) are nonzero scalar multiples of positive words. Their lengths are at most \(b\), since each \(A'\) uses at most two heat factors. The frontier defects therefore contribute only rows in \(B_b(F)\), proving (G7).
