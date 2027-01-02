# Removing the positive-likelihood restriction in cubic realization

The isometry, common-clock construction and sharp Hölder exponent in [MC §§1–3](cubic.md) pass the checks below. **Zeros in the observed probabilities are no obstruction to a common countable reversible Markov realization of three branches.** Even bounded measurable likelihoods work. All clocks above a fixed positive threshold may share the chain family. The likelihoods on the countable sites can be deterministic.

There are two different refinements. The short proof in §2 gives the sharp whole-Hölder-ball exponent without regularity of the likelihoods. Section 3 also preserves products of coincident readings up to three factors. For smooth nonnegative likelihoods, §§4–7 give stationary masses summable to **every positive power**, using one locally positive letter to supply a third-moment correction. These constructions retain fully supported transition kernels and do not claim local placement. Section 8 shows why a single countable chain need not work for a countable family of alternative measurements, whereas §9 still allows one countable output alphabet.

## 1. Checks on MC

* Under (MC2), the conditional roots have $Z^2=Z+R_j$ and mean zero. Thus $\mathbb E Z^2=\mathbb E Z^3=R_j$. For each fixed level $j$, $\Pr(N>j)+p_j R_j=1$. Whenever a later coefficient is active all earlier ones are one. This accounts for the coefficients of two or three occurrences of the highest increment. A term with a unique highest positive level has zero spatial integral by conditional averaging, independently of the auxiliary variables. The degree-zero slot always has coefficient one. There is no need for $\mathbb E A_j=1$.
* On any finite level the transformed step functions are bounded. Isometry first follows on their span and evaluation is continuous at a positive-mass atom. For (MC1), approximate the designated bounded $u$ with $Ju$ bounded by finite step functions in $L^2$, with the other two arguments fixed finite-level ones. The convergence uses boundedness only of those latter two images. After this step both multipliers are bounded and one can take arbitrary $L^2$ arguments. This argument avoids assuming the unrestricted cube is continuous on $L^2$.
* The kernel estimate in MC §2 uses $K_{t_0/2}h_a$, not $h_a$ itself. Expanding the errors against the two actual probability kernels and using the Markov contraction costs at most $2\epsilon+\epsilon^2$, uniformly over all $s\ge t_0$. The composition law concerns positive times in that range. No continuity of these compressed operators at time zero on the whole countable Hilbert space is needed.
* If the mesh at level $j-1$ is comparable to $c2^{-j/(2\beta)}$ and the number of level-$j$ atoms is at most $C2^{jd/(2\beta)}$, their contribution to the sum of powers for $0<\alpha<1$ is bounded by $C'2^{jd(1-\alpha)/(2\beta)-j\alpha}$. The factor $\max|Z_j|=O(2^{j/2})$ is canceled by the Hölder oscillation. For the lower bound, normalized disjoint bumps of scale $r$ have at most $C r^{-d/2-\beta}$ for the sum of absolute row entries, because signed sums of the unnormalized bumps of height $r^\beta$ are uniformly Hölder. The weighted squared row sum is at most $C\pi_a r^{-d-2\beta}$ and at most one by orthonormal columns. Summing outside the first half of $m\asymp r^{-d}$ rows gives the stated lower tail. If the decreasing masses have summable $\alpha$-powers, then $j\pi_j^\alpha\to0$ by summing from $\lfloor j/2\rfloor$ to $j$. This excludes equality at the threshold too. The lower bound concerns uniform control of the full Hölder ball, not a fixed finite list.
* In MC §4 the dyadic harmonic packet covariance is diagonal after averaging the sign and the auxiliary vector. An index can appear in at most two adjacent-shell packets for a given distinguished index. The factor $1+\mathbf1_{i=j}+\mathbf1_{i=k}$ exactly cancels the three possible choices of the distinguished slot when some of the minimum indices coincide. On the unit and chosen smooth family, rapid coefficient control justifies passage from finite series. Localization by the third power of the row normalizer gives the correct density with two or three inputs. The preliminary eigenbasis paragraph of §4 is unnecessary once one uses the sphere proof; the working shells in that proof are the spherical ones.

## 2. The short construction works for measurable likelihoods

Let $\mu$ be probability volume on a closed connected manifold $X$, and let $f_i\ge0$, $1\le i\le k$, be bounded measurable and sum to one almost everywhere. Fix $t_0>0$. Denote the ordinary heat by $K_s$, and its kernel in probability volume by $k_s(x,y)$. The hidden state of the reference branches is the point of $X$. Each branch starts by waiting $s\ge t_0$.

Use the auxiliary compact probability space
$$
     \widetilde X=\coprod_{i=1}^k \operatorname{supp}(f_i\mu)
                                     \times\{i\},\qquad
     d\widetilde\mu(x,i)=f_i(x)\,d\mu(x) .
$$
Empty sheets may be omitted. Give the different sheets positive separation. Pullback by the first projection gives a unital isometry $U:L^2(\mu)\to L^2(\widetilde\mu)$. For the sheet indicators $D_i$,
$$
                       U^* M_{D_i} U=M_{f_i}.                    \tag{RC1}
$$
Use the countable martingale isometry $J_0$ of MC §1 on $\widetilde X$, putting the sheet partition into the initial partition and controlling the compact family $U k_{t_0/2}(\cdot,y)$, $y\in X$. Every image atom belongs to a unique sheet and $J_0$ intertwines multiplication by each sheet indicator with multiplication by its corresponding indicator $d_i$ on the atoms. This follows directly from the fact that both averages in each row are on that sheet. Put $J=J_0U$. Thus $J1=1$, $J^*J=I$, and
$$
                      J^*M_{d_i}J=M_{f_i}.                       \tag{RC2}
$$
The pointwise likelihoods $d_i$ are genuine **deterministic** letters. It is not necessary that $d_i=Jf_i$.

For each atom $a$ let $h_a$ be the $L^2(\mu)$ density representing the row of $J$. Then
$$
 P_s=J K_sJ^*,\qquad
 p_s(a,b)=\langle K_{t_0/2}h_a,K_{s-t_0}K_{t_0/2}h_b\rangle
             \qquad(s\ge t_0)                                   \tag{RC3}
$$
defines the transition and its kernel relative to the atomic probability. Each smoothed row is uniformly close to a genuine kernel section by the chosen half-time tests. MC §2 gives a common strictly positive lower bound on $p_s$. The row sums are one, the common probability is stationary, the transitions are positive semidefinite and reversible, and $P_sP_t=P_{s+t}$. The kernels also have a uniform upper bound.

By (RC2), $P_s M_{d_i}J=J K_sM_{f_i}$. Every conditional branch column agrees with the $J$-image of the reference, by induction from the unit. The columns have values in $[0,1]$ in both spaces. Apply (MC1) on $\widetilde X$ to the three pullbacks by $U$. This proves **all three-branch laws simultaneously**, for arbitrary finite lengths and schedules in the allowed range. It is a single countable model, not a randomization over a family of continuum models.

The same construction works on any compact full-support probability space with a symmetric Markov semigroup having continuous strictly positive kernel at $t_0/2$, by precisely this proof. On the manifold, using the nested mesh estimates separately on the finitely many sheets gives
$$
                   \sum_a\pi_a^\alpha<\infty
                       \quad\text{for every }\alpha>d/(d+2\beta)
$$
while controlling the whole unit $\beta$-Hölder ball on $X$. The proof of the bound uses only the number of cells, not a lower volume estimate on the sheet densities.

## 3. An alternative preserving the marked rows themselves

If $f_i$ are only measurable, there is also a direct way to get $d_i=Jf_i$ while retaining (MC1). First partition $X$ by the simultaneous bins
$$
                f_i=0\quad\text{or}\quad
                        2^{-j-1}<f_i\le2^{-j},\quad j\ge0 .
$$
There are countably many initial pieces. On each piece normalize the restricted measure and refine inside the piece, keeping both the heat-section oscillation bound of MC and a relative oscillation bound for every letter at every level. Namely if the positive bin has lower endpoint $b>0$, require oscillation below $b/(4+4\max|Z_j|)$ on each parent cell at step $j$ of (MC2). This is done by finite value subdivisions at each step, in addition to a shrinking finite spatial mesh. Exact zero bins stay zero. The two averages in a row then differ from any representative value on the retained cell by a total error, with the coefficient included, below $b/2$. The transformed letters are nonnegative, and their sum remains one. All estimates are on common full-measure sets and ignore zero-mass pieces.

Apply the isometry and cubic calculation piecewise; for a measurable piece it only needs density of the refining simple functions, obtained from the shrinking spatial mesh and restriction of continuous functions. Recombine with the piece masses. This gives the same countable Markov conclusion with the additional identity $d_i=Jf_i$, hence correct cubic products even when testing repeated coincident marks with up to three total factors. This last feature was not required for branches beginning after a wait. No power-tail estimate for arbitrary relative bins follows from this argument.

## 4. Smooth likelihoods with zeros and every positive power

**Theorem RC.** On a closed connected smooth manifold, for any finite smooth nonnegative alphabet and any fixed $t_0>0$, (RC2)–(RC3) can be achieved with deterministic site labels and
$$
                          \sum_a\pi_a^\alpha<\infty
                               \qquad\text{for every }\alpha>0. \tag{RC4}
$$
The same family reproduces all trivalent networks of [BN](branches.md) with at most one actual mark per vertex, each mark counted as one incidence. In particular it reproduces every three-branch table. A root with three independent waits and one further local reading has four incidences and is not asserted here.

The difficulty with applying the smooth positive-density argument directly to the sheets of §2 is the absence of a lower density bound. Instead we require **second moments on each separate sheet, third moments only after summing the sheets**. On each small spatial piece one likelihood is bounded below throughout. The extra cubic tensor is assigned to that sheet alone.

Use the finite smooth triangulation and sphere-to-simplex substitution in [BC §12.2](branches.md). On each sufficiently small piece of mass $m_j$ the conditional volume is the pushforward by $\Phi:\Sigma\to X$ of $b\,d\sigma$, where $\Sigma=S^{2d+1}$ has uniform probability $\sigma$, $\int b=1$, and
$$
      \|b-1\|_{C^s}\le C_s\epsilon,\qquad
      \|u\circ\Phi-u(x_j)\|_{C^s}\le C_{s,\mathcal F}\epsilon     \tag{RC5}
$$
at each fixed order $s$ uniformly in all pieces of mesh $\epsilon$ and every bounded subset $\mathcal F$ of $C^\infty(X)$. The sphere map uses the squared norms of the $d+1$ complex coordinates as uniform barycentric coordinates. The constant affine determinant cancels in conditional normalization, giving the estimates without a bound on inverse simplex shapes.

Until §7 work on one sphere piece and suppress $j$. Write
$$
          \rho_i=b(f_i\circ\Phi),\quad
          a_i=\int\rho_i\,d\sigma,\quad
          d\nu_i=a_i^{-1}\rho_i\,d\sigma,
$$
omitting zero-mass labels. Since some $f_r(x_j)\ge1/k$, at sufficiently fine meshes we may choose $r$ on each piece with $f_r\circ\Phi\ge 1/(2k)$. The functions $\rho_i$ form a bounded smooth family, $\sum\rho_i=b$, $a_r$ is bounded below, and $\rho_r/a_r$ is bounded above and below with uniform derivative bounds. The other $a_i$ may be arbitrarily small.

We construct unital isometries $J_i:L^2(\nu_i)\to L^2(\omega_i)$ to separate countable probability spaces. Their total masses on this piece are $a_i$. Write $m_i(u)=\int u\,d\nu_i$ and $u_i^\circ=u-m_i(u)$. For $i\ne r$ arrange
$$
  \int (J_i u_i^\circ)(J_i v_i^\circ)(J_i w_i^\circ)\,d\omega_i=0.
$$
For $r$ require the full third moment to be
$$
 \mathcal T(u,v,w)=
       \int uvw\,d\nu_r+
           \frac1{a_r}\sum_{i\ne r}\int
                u_i^\circ v_i^\circ w_i^\circ\rho_i\,d\sigma .   \tag{RC6}
$$
The right side with one argument $1$ is the correct second moment. When these identities are summed with weights $a_i$, every missing centered cubic is restored exactly and the result is $\int uvw b\,d\sigma$. We need the identities for one member of a specified bounded smooth family and two arbitrary square-integrable arguments. The third factor is then integrable by a bounded multiplier estimate proved below.

## 5. Uniform estimates on the two kinds of sheets

Choose a bounded smooth family $\mathcal V$ on the sphere containing all functions
$$
         \big(k_{t_0/4}(\Phi(\cdot),x)-k_{t_0/4}(x_j,x)\big)
                                                           /\epsilon
$$
for $x\in X$ and for a sequence of meshes tending to zero. Include $1$. All bounds below are uniform on this family and over those pieces. We choose a single sufficiently fine finite triangulation at the end.

On a nondistinguished sheet use an orthonormal basis with the unit first, obtained by increasing spherical polynomial degree in $L^2(\nu_i)$. More explicitly take orthogonal complements of the polynomial spans through successive degrees, discarding zero dimensions. A nonzero basis coordinate at degree $n$ is orthogonal to polynomials of degrees less than $n$. The number through degree $n$ is bounded by a fixed polynomial in $1+n$. For all $v\in\mathcal V$ its expansion coefficients at that degree decay faster than every power of $n$, uniformly even in $a_i$. Indeed the coefficient is bounded by the best **uniform** error in approximating $v$ by degree below $n$, since $\nu_i$ is probability. Spherical harmonic truncation gives the assertion by repeated Laplace estimates and polynomial sup and multiplicity bounds. Density follows from uniform polynomial approximation of continuous functions. No estimate of the weighted basis functions in uniform norm is required.

On the distinguished sheet put $s=(\rho_r/a_r)^{1/2}$, a positive smooth unit vector in $L^2(\sigma)$ with $s,s^{-1}$ uniformly bounded in every $C^j$. The orthogonal reflection
$$
     O=-I+2\frac{(1+s)\otimes(1+s)}{\|1+s\|_2^2}
$$
takes $1$ to $s$. Thus if $\phi_i$ are the positive-degree real spherical harmonics in increasing degree $n_i$, then $\psi_i=(O\phi_i)/s$ together with $1$ form an orthonormal basis in $L^2(\nu_r)$. From here on indices on $\phi,\psi$ denote basis elements, not emission labels. The expansion coefficients of $v\in\mathcal V$ again decay uniformly faster than every power, since $O(sv)$ has that bounded smoothness. Also $\|\psi_i\|_\infty\le C(1+n_i)^B$ for fixed $B,C$.

For the symmetric tensor $T_{ijk}=\mathcal T(\psi_i,\psi_j,\psi_k)$ we claim
$$
 \begin{aligned}
   \|[T_{ijk}]_{j,k}\|_{\ell^2\to\ell^2}
           &\le C(1+n_i)^B,\\
   |T_{ijk}| &\le C_A(1+n_k)^{-A}
           \quad(n_i\le n_j,\quad n_k>3n_j)
                      \quad\text{for each fixed }A>0 .           \tag{RC7}
 \end{aligned}
$$
For the first bound test the bilinear form with the first slot fixed. In each correction term a centered first slot costs at most twice its uniform norm, and centering is an orthogonal projection in the corresponding $L^2(\nu_i)$. Cauchy–Schwarz first on each sheet and then over sheets, with $\sum\rho_i=b\le C\rho_r$, proves the claim.

For the second bound expand a centered product in (RC6). In every summand one of the integrals or means contains the factor of largest degree. Retain the density $\rho_i$ in **that** integral, treating the other factors outside it as normalized averages bounded by the relevant uniform norms. This is possible even if the largest-degree factor appears only as its mean, since the overall mass prefactor cancels that denominator. Thus no reciprocal of a small $a_i$ is lost. Inside the resulting integral each $\psi_i$ is a sum of $-\phi_i/s$ and a scalar multiple of the smooth $(1+s)/s$. The scalar coefficients of the latter terms decrease faster than any power by spherical expansion of $1+s$. If the largest-degree harmonic was replaced by this latter term, the bound follows directly. Otherwise its multiplier consists of a product of spherical polynomials of total degree at most $2n_j$ and a member of a fixed bounded smooth family. Approximate that smooth member uniformly by a polynomial of degree below $n_k/3$. If $n_k>3n_j$ the polynomial contribution integrates to zero by orthogonality, and the arbitrary-power remainder absorbs all fixed polynomial sup costs. This proves (RC7).


## 6. Countable cubic integration with a rapidly decreasing off-diagonal

This section extends the adjacent-shell construction of MC §4. Use shells $S_u$ for $2^u\le n_i<2^{u+1}$, $u\ge0$. Let $\epsilon_u$ bound the coefficients at that shell for all members of $\mathcal V$ on either type of sheet. These bounds are uniform over all pieces and decrease faster than every power of $2^u$.

For the distinguished sheet, fix the least participating basis index $i$ and the two shell indices $u\le v$ of the remaining two indices. On $S_u\cup S_v$ form the real symmetric matrix $Q$ whose $jk$ entry is
$$
               \frac{T_{ijk}}{1+\mathbf1_{i=j}+\mathbf1_{i=k}}
$$
when $j,k\ge i$ and their unordered pair of shell indices is $\{u,v\}$, zero otherwise. For $u=v$ both must lie in that one shell. There are bounds
$$
 \|Q\|\le L_i\delta_{uv},\qquad L_i=C(1+n_i)^B,\qquad
 \delta_{uv}=\begin{cases}
       1 & v-u\le2,\\
       \delta_v &v-u\ge3,
 \end{cases}                                                    \tag{RC8}
$$
where $0<\delta_v\le1$ decreases faster than any power of $2^v$. For near pairs this follows by the first estimate of (RC7) and a bounded number of coordinate compressions to select the rectangular blocks and rescale the distinguished row and column. For distant pairs the largest degree exceeds three times the second, so the entrywise estimate of (RC7) absorbs the polynomial dimension bound as well. Increase $C,B$ if necessary. In particular
$$
                   \sup_s\sum_{u\le v:\ s\in\{u,v\}}\delta_{uv}
                              <\infty                            \tag{RC9}
$$
by summing the near pairs, the terms $s\delta_s$ for distant lower shells and the remaining summable tail.

Choose nondecreasing $D_s\ge 2^s$ with $\log D_s/s\to\infty$ so slowly that for every fixed $C'>0$
$$
           \sum_{s\ge0} 2^{C's}
                (D_{s+2}\epsilon_s+D_s\sqrt{\delta_s})<\infty .  \tag{RC10}
$$
For example choose nondecreasing integer slopes $a_s\to\infty$ arbitrarily slowly and put $D_s=2^{s a_s}$, requiring $\epsilon_{s-2}$ and $\sqrt{\delta_s}$ to be below $2^{-3sa_s}$ for large $s$. Such thresholds exist by the arbitrary-power estimates.

For each nonzero matrix (RC8) assign a disjoint packet of probability
$$
        p_{iuv}=\eta i^{-2}M_i^{-2}D_v^{-2},\qquad
                  M_i=D_*(1+i)^2 L_i .
$$
Here $D_*$ is sufficiently large and $\eta$ sufficiently small. Within this packet take a fair sign $R$ and an independent symmetric vector $\xi$ uniformly on $\pm\sqrt h\,e_j$ in dimension $h=|S_u\cup S_v|$. Write $L'=L_i\delta_{uv}$. In the full coordinate space put
$$
       C=M_iR e_i+
          \sqrt{\frac{L'}{p_{iuv}M_i}}\,(I+R Q/L')^{1/2}\xi .     \tag{RC11}
$$
The second term is placed in the shell union, allowing overlap with $i$. Its conditional mean vanishes for each sign, so the unconditional packet mean vanishes. Its probability-weighted covariance is diagonal, charging $p_{iuv}M_i^2$ to index $i$ from the first term and $L'/M_i$ to every shell-union coordinate from the second term. The probability-weighted third tensor consists of the three placements of $e_i$ against $Q$. Indeed only products with exactly two factors from the symmetric second term survive, and the conditional covariance multiplied by $R$ selects $Q/L'$. These formulas still hold when the coordinate $i$ itself belongs to the shell union.

Summing, each third tensor entry is counted exactly once after correcting repeated least indices by the specified denominator. The variance charge to the distinguished index from its first terms is at most $\eta i^{-2}\sum_v(v+1)D_v^{-2}$. Every coordinate's charge from all second terms is bounded by the finite constant of (RC9) times $\sum_i[D_*(1+i)^2]^{-1}$. Choose the parameters so at least half of every variance and half the total probability remain. Fill the remaining variance in each coordinate $i\in S_s$ by a disjoint symmetric single-coordinate packet of amplitude $A(1+i)^2D_s$, with probability equal to the missing variance divided by the squared amplitude. For a sufficiently large fixed $A$ the sum fits. Put the remaining probability at the zero vector.

The resulting random vector has finite support in the **coordinates** at each atom, zero mean, identity covariance and prescribed third moments. Its probability space has polynomially many atoms in $2^v$ for each largest shell $v$, each of mass $O(D_v^{-2})$. This gives (RC4). Moreover for $i\in S_s$ at every atom,
$$
                          |C_i|\le C'2^{B's}D_{s+2} .            \tag{RC12}
$$
The single-index and distinguished terms are immediate since the number of preceding indices is polynomial in $2^s$. In a near pair the larger shell is at most $s+2$, and the square-root factor and $|\xi|$ in (RC11) are bounded by a fixed polynomial in $2^v$ times $D_v$. In a distant pair the bound improves by the factor $\sqrt{\delta_v}$ even for the **lower** coordinate. By (RC10) it is uniformly bounded independently of how far away the other shell was. That last fact is essential to avoid charging a large amplitude to a low coordinate.

Assign $J_r1=1$ and $J_r\psi_i=C_i$. This gives a unital isometry by the first two moments, with (RC6) on finite sums. On each nondistinguished sheet use the same procedure with just the symmetric single-coordinate packets filling all variances. This gives a unital isometry with zero centered cubic on finite sums, satisfying (RC4) and (RC12) as well.

## 7. Passing to the manifold and the common chain

By (RC10)–(RC12) every member of $\mathcal V$ has a uniformly bounded transformed expansion with uniformly vanishing tails. For $J_r$ its original expansion in $\psi_i$ also converges uniformly, by the polynomial bounds on these basis elements. Thus (RC6) extends to a first argument in this family and two finite sums. It then extends to two arbitrary elements of $L^2(\nu_r)$, because both the transformed first argument and the smooth first argument are bounded. Boundedness of the correction terms in this passage is precisely the first estimate argument of (RC7). On the other sheets, the centered cubic is zero under the same hypotheses, first by symmetry for finite sums, then by uniform convergence of the transformed first argument and isometry in the other two slots. No uniform bound on those weighted basis functions is required.

Combine the sheets with probabilities $a_i\omega_i$, then combine the finitely many pieces with weights $m_j$. Pull back functions along each $\Phi$ before applying the component isometries. The map $J$ on $L^2(\mu)$ is unital and isometric by the second moment and $\sum\rho_i=b$. Its atomic weights satisfy (RC4). Label every atom of sheet $i$ by $i$ deterministically. The second moment **on each separate sheet** gives (RC2). The sum of the third moments with (RC6) gives
$$
              J^*M_{Ju}J=M_u\quad
                \text{for every }u=k_{t_0/4}(\cdot,y),          \tag{RC13}
$$
and the same for the unit. The estimates are uniform over every piece and $y$. In detail, the signed row evaluations on the rescaled differences in §5 are uniformly bounded, so
$$
             |Ju(a)-u(x_j)|\le C\epsilon
$$
on every atom of piece $j$ for these sections. The constant does not depend on the chosen mesh in the sequence. Choose one fixed sufficiently fine mesh. As in (RC3), smoothing each row by $K_{t_0/4}$ now makes the common kernel strictly positive with a uniform minorant for all $s\ge t_0$. This proves the stationary countable chain construction.

Integrating (RC13) against any $L^2$ density shows that the same rule applies for $u=K_{t_0/4}v$ with $v\in L^2(\mu)$, and
$$
                  \|J K_{t_0/4}v\|_\infty\le C\|v\|_2 .
$$
The integration can be performed in each row by continuity of its $L^2$ evaluation and in the pairings by the uniform multiplier bound. Every positive-wait branch column is of this form, and (RC2) supplies the intervening observed multiplications. This gives the three-branch identity.

For a trivalent network use a real orthonormal heat eigenbasis $\varphi_l$ of energies $\lambda_l$. The last display gives $\|J\varphi_l\|_\infty\le C e^{t_0\lambda_l/4}$. Thus the kernel expansion on each edge of length at least $t_0$ is absolutely uniformly convergent even after transforming both endpoints, since the trace $\sum_l e^{-t_0\lambda_l/2}$ is finite. Each unmarked vertex of degree at most three has the right tensor by (RC13) and isometry, and each marked vertex of degree at most two by (RC2). Multiply the finitely many kernel series and integrate, with loops counted twice as in BN. This proves RC.

The countable construction reproduces no more than the stated number of simultaneous incidences. Deterministic letters do not in general multiply correctly for two different instantaneous readings at the same site. For ordinary branch histories starting with a wait this is immaterial. The four-branch obstruction for nonconstant continuous likelihoods and the finite-row obstruction of [BF](branches.md) are consistent with the theorem: (RC3) has full row support, and the three-fold tensor is never replaced by an unrestricted fourth-moment identity.


## 8. Where a simultaneous zero-likelihood obstruction really occurs

The alphabet in §§2–7 is fixed. There is a sharp distinction from requiring a common state space and transition to accommodate arbitrarily many **alternative** smooth binary measurements. Even varying one measurement at a time, without asking for a joint measurement of alternatives, can make a common countable model impossible.

Take one ordinary heat tick on a closed positive-dimensional manifold. Fix a smooth finite baseline likelihood tuple separating the points. For every finite collection of additional smooth binary likelihoods one common countable model exists with (RC4) and the mixed branch rules, by applying RC to the finite alphabet recording all those outcomes conditionally independently at a state and then taking marginals. This gives exact compressed multiplications for all the individual alternatives. The following much weaker data already obstruct a single common model for a suitable **countable** family.

* Require two-branch agreement for arbitrary baseline records starting with a positive wait, with the blank allowed.
* Additionally, for each alternative $0\le f\le1$ require single-path agreement for a reading of this alternative followed by any baseline branch, including the empty branch. Use the original common transition at all baseline times and the same stationary law.

There is no common countable Markov model for all such tests if the alternatives approximate the indicators of a generating collection of sets densely enough as specified below. This conclusion does not require reversibility or any restriction on the countable transition support.

**Proof.** The two-branch Gram identities give a unital isometry $J:L^2(\mu)\to L^2(\pi)$ matching all baseline branch columns. Their span is dense. Indeed allow first the usual word space with initial zero wait. It reduces the heat by self-adjointness and contains the multiplication algebra of the baseline marks by the coalescence argument of [HR §1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/recognition.md), hence all $L^2$ by separation. Prefixing one tick preserves density by injectivity and self-adjointness of the heat.

Write $d_f$ for the probability of the alternative's selected outcome at the countable sites. The second test says exactly $J^*d_f=f$. Consequently every passing model must satisfy
$$
                  \|d_f-Jf\|_2^2=\|d_f\|_2^2-\|f\|_2^2
                               \le\int f(1-f)\,d\mu .           \tag{RC14}
$$
This uses only $0\le d_f\le1$ and the common mean. Choose a countable algebra of Borel sets generating the manifold sigma-field, and for each member choose a sequence of smooth $[0,1]$ likelihoods converging to its indicator in $L^2$, for instance by ordinary heat smoothing at times decreasing to zero. Then (RC14) implies $J1_B$ is $[0,1]$-valued for every such set $B$. Its mean and squared norm both equal $\mu(B)$, so it is an indicator. By $L^2$ approximation this holds for every measurable $B$.

In a countable space with a positive-mass atom $a$, take a finite measurable partition of the nonatomic source into sets of masses all less than $\pi_a$. Their indicator images sum to one and are indicators; exactly one contains $a$, contradicting its mass. The very same argument rules out any positive-mass atom on an otherwise arbitrary competing probability space.

An equivalent finite warning is that if only the finitely many indicators of one partition are approached by such alternatives, each atom must already have mass no larger than the largest cell. With noisy but exact finite experiments the bound (RC14) quantifies the deviation from this conclusion for each individual approximate indicator. The obstruction is not caused by a single zero in a likelihood. It is the demand that one and the same hidden realization support successively sharper alternatives in the same two-branch isometry.

## 9. One countable output alphabet is different from countably many alternatives

For a single probability tuple $(f_i)_{i\ge1}$ with countably many nonnegative measurable entries summing to one almost everywhere, §2 still gives a single countable reversible model for every three-branch test at all waits $\ge t_0$. Apply the martingale construction separately on each nonempty normalized sheet $f_i\mu/\int f_i\,d\mu$, taking the same spatial meshes and oscillation tolerances for the half-time sections. Combine with the sheet masses. Countable union preserves countability and all kernel estimates are uniform. For the third-moment identity sum first on each sheet, using boundedness of the first function and of its image and Cauchy–Schwarz in the other two arguments. The stationary power sums are finite whenever
$$
             \alpha>\frac{d}{d+2\beta},\qquad
                         \sum_i\left(\int f_i\,d\mu\right)^\alpha<\infty
$$
in the whole-Hölder-ball version. With deterministic site labels the latter condition is also necessary for $0<\alpha<1$ by grouping masses by their labels.

The stronger smooth construction of §§4–7 extends to such a tuple if
$$
       \sum_i\|f_i\|_{C^s}<\infty\quad\text{for every fixed }s,
       \qquad \sum_i\left(\int f_i\,d\mu\right)^\alpha<\infty
                                      \quad\text{for every }\alpha>0.
$$
Indeed the smooth summability gives a pointwise partition of unity everywhere by continuity. Finitely many positivity patches with a common lower bound cover the compact manifold, so a distinguished letter exists on each sufficiently small piece. In (RC7) the upper bounds on the smooth densities are now summable in the sheet index at every fixed derivative order. For the off-diagonal estimate place the unnormalized density in the integral that contains the largest degree, as in §5; differentiation and approximation are linear in its norm. Centering averages outside that integral still have uniform bounds without using the inverse of a small sheet mass. The resulting tensor estimates are unchanged. The nondistinguished sheet probability constructions have uniform power-sum bounds from (RC10)–(RC12); for the fixed finite number of spatial pieces their mass factors are summable to every power by the second displayed hypothesis. Hence (RC4) follows here too.

A single such alphabet determines all of its stochastic postprocessings in the same model, using the same postprocessings of the deterministic labels. It does not offer the unconstrained alternative measurements of §8.
