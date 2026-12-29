# IR. The invisible endpoint, its multiplicity and the unmarked compact family

I find [Theorem I2](recognition_invisible.md) valid, including its comparison argument with no stochasticity assumption on an affine inverse of the measured step. The exact cutoff uses the spectral projection on the **closed** interval \([\widehat\beta,1]\). It requires neither a smaller norm bound on the complement nor isolation of the threshold.

Sections 1–3 audit the construction. Sections 4–6 strengthen it. The parameter space embeds homeomorphically even in the space of **unmarked** records. The feasible set is \(G_\delta\)-complete relative to this compact family under continuous reductions from Cantor or Baire space. The same statements hold after adding one observed eigenline exactly at the threshold. That version has a simple observed endpoint and a simple reached endpoint at every parameter. A further invisible eigenline is nonetheless forced at some parameters.

## 1. Reversibility, bounds and the reached spectrum

Write \(\rho\) for the unnormalized level weights of I2. Counting coordinates multiply a function at level \(i\) by \(\sqrt{\rho_i}\), up to a fixed normalization and class factor. The diagonal term of \(\beta I-K\) is \(c_i/r_i+c_{i+1}r_{i+1}\), omitting the first summand at zero. The cross term in its form is \(-2c_i x_i x_{i-1}\), giving (I1). The kernel equation forces \(x_i=r_i x_{i-1}\) at every \(i\). Thus the endpoint eigenspace of \(K\) has dimension one or zero according as \(h\) is or is not square summable.

The probability row sum in (I2) uses the ratios \(1/\sigma_i,\sigma_{i+1}\) toward the lower and higher levels. From level two on the incoming contribution to that formula is \(.005(1-\sigma_i/r_i)\). The \(R_i\) bounds follow, including levels zero and one separately. The series for \(d_i\) is dominated by a geometric series of ratio \(10^{-12}\) times \(.016\), and its positive leading term exceeds \(.009\). The paired recursion gives precisely the required probability row sums for \(D\). In counting coordinates its only off-diagonals are \(d_i\sigma_i\sigma_{i-1}\) at displacement two. The stochastic matrix \(Q\) has the specified diagonal on the tail and positive holding at both initial levels. The triple kernels have probability \(1/2\) from their higher endpoint to their center and
\[
        (\rho_k/\rho_{k-1})\big(1-\rho_{k+1}/(2\rho_k)\big)
\]
from their lower endpoint. Both are in \((0,1]\), including the first possible center \(k=1\).

For (I3), the first term of \(\sum_{i\ge2}\rho_i/c_i\) is \(.0002\) and subsequent ratios are at most \(10^{-15}\). The head of (I1) equals \(2W_0-.02(x_0+x_1)^2\). The tail contributes at least \(.499W_1-c_2 x_1^2\). Hence the stated lower coefficients \(1.99,.498\) leave room. The first normalized jump-two coefficient of \(D\) is bounded by \(.016\cdot10^{-6}/\sqrt{.02 c_2}=.0016\). The next is below \(10^{-6}\). From \(i=4\) on the displayed bound in I2 decreases geometrically. Its two incident edges per row cost at most \(.004W\) in total, and the head diagonal costs at most \(.8W_0\). Thus the lower coefficient \(.49\) holds. For \(Q\), the equal two-row head has squared norm on \(x\) at most \(.000101W_1\). The squared norm of the correction is at most \(.00061W\), since each tail column has coefficient ratio bounded by \(3(1.000002)\sigma_i/.005\). The two square roots add to less than \(.04\). As \(W\le .02\|x\|^2\), this gives the claimed norm below \(.006\) on \(\sqrt\rho^\perp\).

Class detailed balance uses \(25000\cdot .00001=.25\) and \(67500\cdot .00001=.675\). At a compatible \(H,L\) sign pair the conditional factors, after sign masses, are \((1/8)(1/3)(1/2)=(1/24)(1/2)\). The class \(A\) has nine conductance-\(\epsilon\) neighbors, so its split level-zero holding value is \((1-9\epsilon)/2\). Its antisymmetric eigenvalue \(b=.065\) fits strictly below that value. The 22 classes other than \(H,L\), together with the 8 and 24 internal states, give 54 sites per level and one extra at the head. The largest possible span of three consecutive levels is \(55+54+54-1=162\) lattice spacings, below the cap of 165.

The most restrictive Gershgorin row on the class matrix is that of \(H\), for which \(.075-2\epsilon-.0016-.0026>.07\). The class graph is connected, hence its stationary line is simple. The nine \(L\) signs and one split sign have multiplier \(b\). On each nonempty proper sign character of \(H\) the average over the three allowed even flips is \(\pm1/3\), and the sum over the four odd flips is zero. Thus the absolute internal block is dominated by \((K+D)/3\). Each normalized coupling to a compatible leaf monomial is \(\sqrt{qt/3}\,Q=.0015 Q\). Besides the constant, nine observed signs and nine \(U_{JI}\), the five remaining \(L\) directions are two independent mean-zero pair selectors and the three pair-supported \(\sigma uw\) functions. They return zero to \(H\). This accounts for all sign directions, including the unique character type \(X_{123}\) carrying \(K\).

On the class-level fluctuations off \(\sqrt\rho\) the edges through \(H\) all carry \(Q\) to other classes. The Euclidean norm of their normalized class coefficients is at most one since they form a subcolumn of a contraction. On the other classes the coefficient matrix of the \(Q\) terms is entrywise dominated by the symmetric nonnegative class contraction, which bounds its norm even if the truncated matrix has negative eigenvalues. The other edges have total norm at most \(10\epsilon\) by their symmetric row bound. The final mixed estimate follows from
\[
                 .2W+.008\|y\|^2-.08\sqrt W\|y\|
                    =.2(\sqrt W-.2\|y\|)^2.
\]
Since every \(W\)-weight is positive this excludes any remaining complementary endpoint vector. Laziness maps \([-1,1]\) to \([.2,1]\), maps \(\beta=.06\) to \(\widehat\beta=.624\), and does not change eigenspaces. The observed band lies strictly above the threshold.

## 2. Why the actual comparison recovers the required signs

The propagated half-word Gram matrix uses only positive waits. The induced unital isometry \(J_0\) agrees with the proposed band map because the restricted matrix is invertible. Its exact intertwining concerns \(R\) and \(R M_{J_0 f}\). To obtain the compression identity in (I5) write \(a=\widehat P a'\) in the reached space and move \(R\) by self-adjointness. The lower bound \(\widehat P\ge.2 I\) on the source justifies this step. No inverse of the comparison is needed.

For each class vector \(s_i\), the identity \(R s_i^2=R s_i=q_i\) yields \(q_i\ge0\) before the \(s_i\) are known to be indicators. Their sum is one. For distinct private labels the \(q_{i^*}\) are orthogonal by their source supports. Also
\[
      \int s_{i^*}^2 Rq_{j^*}
           =\langle R s_{i^*}^2,q_{j^*}\rangle=0 .
\]
Since \(Rq_{j^*}\) is a strictly positive combination of \(q_j,q_{j^*}\), both vanish wherever \(s_{i^*}\ne0\) for \(j\ne i\). Two private marks nonzero together would annihilate every \(q\), impossible. On that same set \(q_{j^*}=0\) and \(s_{j^*}=0\) force \(s_j=0\). A core neighbor \(j\) of \(i\) then has \(q_j\) a positive multiple of \(s_i\), forcing \(s_i=0\). The private mark equals one. On the remaining region the disjoint nonnegative \(q_{i^*}\) are positive multiples of the core marks. This gives a true partition. For restriction by one of its indicators the compressed multiplier in (I5) has exactly the norm of the uncompressed output, proving (I6).

Every distinct-class transfer now uses restriction by two actual indicators and division by the corresponding positive entry of the **measured** class matrix. This preserves both order on the comparison and the transferred vectors. The three-link loop on \(A,B,V_j,A\) produces \(F_j\) on level functions. The \(A\) level-zero vector cannot initially be identified with the square of a transported mark. Instead \(R(J_0f_*)^2\) restricted to \(B\) gives a positive multiple of its level-zero vector. Returning to \(A\) along the identity-index link transfers positivity. After the swap yields \(E_1\), the pair average on \(E_k\) is a positive multiple of \(E_k+E_{k+1}\), and the triple centered at \(k\) applied to \(E_k\) is a positive multiple of \(E_{k-1}\) plus \(\tfrac12 E_{k+1}\). If the next image were negative on a set of positive measure, the two preceding nonnegative images would both be positive there, contradicting orthogonality. Pairwise orthogonality and the \(L^2\) sum to the indicator then give genuine level indicators. Transfer to \(L\) needs only the identity-index edge.

At starts in \(H\), a diagonal entry of the conditional Gram matrix of each leaf triple is \(.4q\), since its square factor 3 cancels the pair probability \(1/3\). Its other entries are the transferred proper sign characters times the same constant. Positivity bounds their absolute values by one. Each character is supported on the actual \(H\) by (I6) and its squared norm is the entire mass of \(H\). Hence it is a sign there. The matrix has rank one, giving the three pair identities \(X_{jk}=X_jX_k\). Conditional squared differences now give the almost-sure destination identities (I8).

For the transfer of \(wX_j\), the destination vector used is \(J_0(a f_{J0})\), with \(a\) a level function on \(L\). It is multiplied by the actual \(f_{Jm}\) and propagated. At \(H\), (I8) extracts \(X_j\) and substitutes \(f_{J0}\). Both propagations transfer by (I5), giving (I9). For \(wX_{jk}\) use \(J_0(a f_{J1})\) and multiply by \(f_{J2}\). Extracting \(X_k\) leaves the propagation with \(f_{J0}\), which transfers to the source product \(a f_{J0}f_{J1}\) and hence to \(.4q J_0(wX_j)\). This verifies the pair case without assuming that the isometry preserves products of arbitrary reached functions.

The unbounded-label extension in Section 8 of I2 is justified for absolute integrability of all the specified products. Joined reverse words give \(L^2\) conditional half-words, and the propagated identities hold on their algebraic span. In the partition argument \(q_i\ge0\) and \(\sum q_i=1\) already imply \(q_i\le1\), so even the integral against \(s_{i^*}^2\) is finite. Bounded class multipliers then transfer on the completion. Jensen and \(\sum_{J,m}R f_{Jm}^2=9R\chi_L\le9\) bound the leaf marks using their nonzero band eigenvalue. The level argument uses just \(R(J_0 f_*)^2=J_0\widehat P E_0\), available from the algebraic span. Finally \(R(J_0 f_*)^2=R J_0E_0\le1\) bounds the split mark as well.

## 3. Positive approximation and the endpoint inequality

The formal solution of \(Qv=h\) is used to approximate one particular positive vector by **positive** inputs. Density of the ordinary range alone would be insufficient. The initial values \(v_0=2,v_1=v_2=0\) solve the rows at zero and one since \(Q_{00}=Q_{10}=1/2\). For \(i\ge3\), induction gives
\[
 \frac{a_i v_{i-1}+Q_{ii}v_i}{h_i}
   \le\frac{a_i}{a_{i-1}}\frac{h_{i-2}}{h_i}
       +\frac{Q_{ii}}{a_i}\frac{h_{i-1}}{h_i}
   \le .002\cdot4+.001\cdot2=.01 .
\]
At \(i=2\) there is no subtraction. This proves nonnegativity and the stated upper bound on every component. The formal input can grow without bound. Its finite positive truncations have images increasing pointwise to \(h\), dominated by \(h\) itself, hence converging in \(\ell^2\) whenever the endpoint vector exists. Dividing by \(\sqrt\rho\) is precisely the change to probability coordinates. The positive cone is norm closed, and multiplication by a sign is bounded on the comparison. This verifies positivity and (I9) for the possibly unbounded \(w=h/\sqrt\rho\).

For \(Z=wX_1X_2X_3\), the identity \(\langle wX_{12},X_3\rangle=0\) transfers exactly. Every band label is constant on \(H\), so \(Z\) is orthogonal to the band. On the stationary pair law, \(w w'\) is integrable by Cauchy–Schwarz. With \(v_i=X_iX_i'\) the expansion of the nonnegative expression after removing \(w w'\) is
\[
        1-v_1-v_2+v_3+v_1v_2-v_1v_3-v_2v_3+v_1v_2v_3 .
\]
On \(H\times H\) this is 8 exactly on the forbidden flip \(\{1,2\}\), zero elsewhere. The additive holding part of the measured step does not introduce the flip. Every term through degree two agrees by (I9), isometry and step intertwining. The triple term has positive sign. Its source value is \(\widehat\beta\|w\|^2\), so in every comparison
\[
                    \langle Z,RZ\rangle\ge\widehat\beta\|Z\|^2 .    \tag{IR1}
\]
Under the weak upper bound this gives an eigenvector, since the nonnegative form of \(\widehat\beta I-R\) vanishes on \(Z\) in the complementary space. Its projection onto the reducing reached space is zero by absence of that complementary eigenvalue there. Without the weak bound, (IR1) excludes a full cutoff but alone need not give an eigenvector at the endpoint. Under the full cutoff the spectral integral of \(\widehat\beta-z\) on any nonzero complementary vector would be strictly positive, even with no uniform margin.

The exact reached-space description in Section 8 of I2 is valid. A kernel vector of \(Q\) satisfies \(|x_{i-1}|\le .003\sup_{j\ge1}|x_j|\) for every \(i\ge2\). Its finite supremum on the tail therefore vanishes, then row zero gives \(x_0=0\). This gives dense range by self-adjointness. The class transfer edges using \(Q\) or identity connect all classes. The \(L\) signs separate its internal states, the split \(A\) sign resolves that pair, and (I9) with linear combinations and closure gives every proper character on \(H\) with all level coefficients. The missing space is exactly the triple sector.

**The endpoint belongs to the essential spectrum of the reached complement for every parameter.** In counting coordinates \(Q\) and \(K+D-\beta I\) are compact, since they have finite bandwidth and each entry on every diagonal tends to zero. On unit vectors \(e_i\) in the \(H\) level space with no sign variation, the \(H\)-block of \(P-\beta I\) thus tends to zero in norm, as do the other output blocks since all couplings from \(H\) use \(Q\). The projection of \(e_i\) onto the fixed finite band tends to zero. Removing that projection and normalizing gives a weakly null unit sequence with residual norm tending to zero for \(\widehat P-\widehat\beta I\), entirely in the reached complement. This sequence transfers to every comparison. A strict uniform margin is impossible even for a single one of the fully realizable records here.

## 4. The family embeds even without a prescribed band frame

**Proposition IR2.** Take the compact parameter space \(\mathcal C=[1/2,1]^{\{2,3,\dots\}}\). Its map into the space of all positive-gap records remains a topological embedding after quotienting by common orthogonal changes of the band frame preserving the unit and restricted step.

**Proof.** Suppose two source records agree up to a band isometry. They have a unitary between the reached spaces intertwining their steps. Since both source steps are at least \(.2I\), cancel the propagation in the intertwining of a step after an observed multiplication. The unitary then intertwines actual multiplications on the reached spaces. In particular the two finite-valued joint band evaluation laws agree after identification, by their polynomial moments. This use of invertibility concerns two defining sources, and is not required for the general comparison argument of Sections 2–3.

The atoms of the joint evaluation law correspond to classes, with two refinements. The 24 states of \(L\) are separate atoms, since their nine observed coordinates distinguish them. In \(A\), the two split signs and the remainder form three atoms. These are atoms of **observed values**, not individual chain states. Their indicators belong to the generated algebra by finite interpolation and thus match under the unitary, as vectors and as multipliers. Their masses and adjacency between distinct atoms, as detected by \(\langle\chi_i,\widehat P\chi_j\rangle>0\), are preserved.

For convenience multiply all masses by the same class normalization \(160021\), and put \(b_\rho=\sum_i\rho_i>2\). The unique atoms of masses 25000 and 67500 identify \(S\) and \(T\). All atoms of mass \(67500/24\) together give \(L\). The only atoms of mass below one have masses \(1/(2b_\rho),1/(2b_\rho),1-1/b_\rho\), so they identify \(A\) and its level-zero union \(E_0\). The other atoms have mass one. Aggregate the identified unions before counting adjacency. The unique remaining atom adjacent to both \(S\) and \(L\) is \(H\).

Among the unit-mass neighbors of \(A\), the private neighbor has only one distinct neighbor, \(B\)'s class vertex has eight, and the six \(V_j\) have three each. This identifies the class \(B\) and the unordered collection \(\{V_j\}\). The measured transfers around the six loops \(A,B,V_j,A\) therefore match as an unordered collection. On the full \(A\)-space they act by the indicated level kernels, killing the antisymmetric split direction. Exactly two loop operators are idempotent. The swap is not, and each triple kernel has a center with zero diagonal but strictly positive two-step return. The two pair averages are idempotent, and the odd-start one alone fixes \(E_0\).

It follows successively that every \(A\) level indicator matches. For the pair average \(F\) starting at \(i\),
\[
                  E_{i+1}=\frac{\rho_i+\rho_{i+1}}{\rho_i}F E_i-E_i .
\]
The identity-index link gives the matching level indicators of \(L\). Transfer to \(H\) from \(L\) matches \(Q^{\rm prob}a\) for every finite level vector \(a\). Since this kernel is common to both sources and has dense range, the \(H\) level spaces match with the same indices. This reasoning recovers the needed identification without prior access to either chain's level names.

In normalized \(H\) level coordinates the diagonal of the compressed step for \(i\ge2\) equals
\[
              .6+.4\big(\beta-c_i/r_i-c_{i+1}r_{i+1}\big),
\]
since \(D\) has no holding there. Equality for two parameters \(r,\widetilde r\) gives
\[
           |r_i-\widetilde r_i|
             =r_i\widetilde r_i\,\frac{c_{i+1}}{c_i}
                           |r_{i+1}-\widetilde r_{i+1}|
             \le10^{-3}|r_{i+1}-\widetilde r_{i+1}| .
\]
Iterate toward infinity and use boundedness to conclude equality at every \(i\).

Continuity follows by the common series bounds and dominated path sums of I2. The unmarked quotient is Hausdorff. For example, enumerate the countable tensor shapes and use the metric given by the sum of \(2^{-j}\) times the corresponding Euclidean tensor differences truncated at one. The frame group is compact and acts by isometries. Distinct orbits have strictly positive distance, with the infimum attained. Thus compactness of \(\mathcal C\) and injectivity prove the embedding. \(\square\)

## 5. Relative descriptive complexity

**Corollary IR3.** In this compact family, marked or unmarked, full-cutoff feasibility is \(G_\delta\)-complete under continuous reductions from Cantor or Baire space. This is a relative classification. It supplies no general upper bound on the complexity of feasibility outside the family.

Indeed by IR2 the divergent-sum condition of I2 is \(G_\delta\) in the compact image. To prove the lower bound, take a binary sequence \((\xi_m)_{m\ge1}\) and build the list \(r_2,r_3,\ldots\) in successive finite blocks. Block \(m\) begins with \(1/2\) and appends \(4^m\) copies of 1 if \(\xi_m=1\), none otherwise. The output at each finite index is determined by finitely many bits. Throughout block \(m\), \(h_i=2^{-m}\), whence
\[
                    \sum_{i\ge0}h_i^2
                 =2+\sum_{m\ge1}(4^{-m}+\xi_m)
                 =\frac73+\sum_{m\ge1}\xi_m .                    \tag{IR2}
\]
Thus the record is feasible exactly for infinitely many ones.

For any \(G_\delta\) set \(\bigcap_{j\ge1}U_j\) in either sequence space with \(U_j\) open, let \(k_m(x)\) be the largest \(k\le m\) for which the entire length-\(m\) cylinder of \(x\) is contained in \(\bigcap_{1\le j\le k}U_j\), allowing \(k=0\). It depends only on the prefix and increases weakly with \(m\). It is unbounded exactly on the given set. Use \(\xi_m=1\) for a strict increase from \(k_{m-1}\), with \(k_0=0\). This gives the required continuous reduction. In particular the non-\(F_\sigma\) result survives quotienting by the band frame. The same argument works with the fixed placement and spectral bounds, or without those restrictions.

## 6. A simple observed endpoint still leaves the obstruction

**Proposition IR4.** The conclusions of I2, IR2 and IR3 persist for a 35-dimensional observed band whose restricted operator has a simple eigenvalue **at** \(\widehat\beta\). In every reached space the endpoint eigenvalue is simple and belongs to the band. All other band eigenvalues are strictly larger. On the infeasible parameters every weak comparison has at least two linearly independent endpoint eigenvectors, one orthogonal to the entire reached space. The source attains multiplicity exactly two there, and exactly one on the feasible parameters.

**Proof.** Work directly with the measured step. The level-zero site of \(S\) has holding probability
\[
         s=.6+.2(1-.00001-\epsilon/25000)>\widehat\beta .
\]
Split this site into equal-mass signs. Split every external arrival equally between them and keep the two exterior departure rows identical to the original. The internal two-by-two matrix has diagonal \((s+\widehat\beta)/2\) and off-diagonal \((s-\widehat\beta)/2\). This preserves reversibility and stochasticity. The old space is the symmetric summand carrying the old step, while the orthogonal line carries \(\widehat\beta\). Copy all old marks symmetrically and **observe** the new sign \(g=\pm1\) on these two sites, zero elsewhere. The lower spectral bound \(.2I\) remains valid. There are now 56 sites at level zero and 54 thereafter, so three consecutive levels span at most \(163\delta\).

The old reached summand is generated by the old words. The added eigenline is generated by \(g\), and \(g^2\) is the \(S\) level-zero indicator, already in the old reached space by Section 3. Multiplication by \(g\) sends any old reached vector to a scalar multiple of \(g\). Every old mark preserves the sign line. Consequently the enlarged reached space is precisely the old one plus that line, with the exact stated cutoff and endpoint multiplicity. On the full source the old triple sector has one endpoint eigenvector if \(\sum h_i^2<\infty\), zero otherwise. No other complementary directions at \(\widehat\beta\) are available by Section 1.

For an arbitrary comparison restrict the record first to the original 34 letters. This restriction preserves all old words and the old band action. At this stage there is no claim of a complete cutoff on just the original band. The construction of \(Z\) and (IR1) uses none. In the enlarged reached space the class indicator \(s_S\) still transfers its multiplication exactly by (I6), so \(g\) is supported on \(S\) in the comparison. This support argument uses just \(g\in L^2\) and the bounded class multiplier \(s_S\), and applies also to the absolutely integrable formulation. The vector \(Z\) is supported on \(H\) and is therefore orthogonal to **all 35** observed directions. Under the weak bound it becomes an extra endpoint eigenvector. The projection of \(Z\) onto the enlarged reducing reached space must vanish, since the only reached endpoint eigenline there is \(\mathbb Rg\). This proves the multiplicity and feasibility claims.

For the assertion about unmarked records, use the same mass identification as in IR2. The one \(S\) atom has been replaced by three, with masses \(25000/(2b_\rho),25000/(2b_\rho),25000(1-1/b_\rho)\). Since \(2<b_\rho<3\), these are exactly the atoms of mass strictly between \(67500/24\) and \(67500\) in the indicated normalization. Their union identifies \(S\), and the rest of the proof of IR2 and IR3 is unchanged. \(\square\)

**Distinctions.** In the original 34-dimensional family the observed eigenvalues are all strictly above \(\widehat\beta\). An open lower endpoint \((\widehat\beta,1]\) would accept every defining source. The closed lower endpoint selects the divergent parameters. In the 35-dimensional family the observed sign belongs at the endpoint, so changing to the open interval would remove a required band vector. Requiring the **observed** endpoint to be simple differs from requiring it to be the **entire** endpoint eigenspace. A spectral gap strictly below the endpoint fails on both families by the reached approximate eigenvectors of Section 3.

If the extra split sign is left unobserved instead, the old record is unchanged and the split adds one invisible endpoint eigenvector to a weak realization, even at a parameter admitting a full realization. More generally replace the single site by \(m+1\) equal masses with internal block
\[
         \widehat\beta I+(s-\widehat\beta)
                                  \frac{\mathbf1\mathbf1^\top}{m+1}.
\]
This adds \(m\) orthogonal invisible eigenvectors at the threshold with a finite jump bound depending on \(m\). Thus exact full-cutoff feasibility is existential, and the forced lower multiplicities above are minimal multiplicities under the weak bound.

As finite checks I verified the rational head and tail inequalities through level 17, all eight flip values in the sign expansion, and the block-sum identity (IR2) on all 64 prefixes of length six with zero tails. The infinite-dimensional inequalities and the comparison argument use the proofs above.
