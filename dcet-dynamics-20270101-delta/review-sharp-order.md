# Four readings recover the entire rational energy span on a flat torus

There is a different use of the spectral endpoints from [SO5–SO6](sharp-order.md). For **every** smooth separating sensor on **every** flat torus, four observations recover the rational linear span of the whole Laplace spectrum, even when the sensor itself has only finitely many frequencies. This gives a sharp order-four theorem for generic flat metrics. It does not settle the unrestricted ten-to-thirty interval: on a square torus the rational energy rank is one in every dimension.

## 1. The measured spectral set

Use the positive integer gaps and fixed tick of [F5](finiteband.md). Write \(p_\lambda=P_\lambda p\) for the full energy component of the real sensor. Define
\[
 \mathcal E_2=
 \{\lambda:p_\lambda\ne0\}
 \ \cup\
 \{\nu:P_\nu(p\,p_\lambda)\ne0\ \text{for some }\lambda\}.
\]
No vector or frequency labels are part of the observation. The set itself is determined through order four. Indeed the two-point function determines the spectral measure of \(p\), and the three gap slots in the four-point function recover
\[
                  \langle p_\lambda,M_pP_\nu M_p p_\lambda\rangle
                      =\|P_\nu(p\,p_\lambda)\|_2^2.
\]
For each endpoint one first holds the other slots fixed and recovers the spectral projections from positive moments by the scalar spectral theorem. Then use the middle slot. Only projections to whole eigenspaces are needed. If physical time units are not supplied, all energies are measured in tick units, a common positive factor irrelevant to the ranks below.

**Theorem RE.** On \(X=\mathbb R^d/2\pi\mathbb Z^d\) with constant inverse metric \(Q>0\), assume the Fourier support of \(p\in C^\infty(X)\) spans \(\mathbb R^d\). Then
\[
 \boxed{\quad\operatorname{span}_{\mathbb Q}\mathcal E_2
        =\operatorname{span}_{\mathbb Q}
                      \{Q_{ij}:1\le i\le j\le d\}.
 \quad}                                                       \tag{RE1}
\]
The right side is the rational span of the full Laplace spectrum by polarization on the integer lattice. The spanning assumption follows from local separation by the gradient iterates: otherwise translation along a common annihilator leaves the sensor and every such iterate unchanged. The same result applies to a finite free isometric quotient of a flat torus, using any such cover and the pulled-back sensor, provided it separates locally by the iterates.

**Proof.** Let \(\mathcal S\subset\mathbb Z^d\) be the union of the Fourier supports of \(p\) and of all \(p\,p_\lambda\). We show that the matrices \(k k^\top\), \(k\in\mathcal S\), span the full space of symmetric matrices over \(\mathbb R\). They are integral, so the same rank holds over \(\mathbb Q\). The image of this rational span by \(R\mapsto\operatorname{tr}(Q R)\) is precisely the left side of (RE1).

Suppose a real symmetric matrix \(B\), with no positivity condition, satisfies \(k^\top Bk=0\) for every \(k\in\mathcal S\). The constant-coefficient operator \(D_B=\sum B_{ij}\partial_i\partial_j\) kills \(p,p_\lambda,p\,p_\lambda\). Its product rule gives
\[
          (dp_\lambda)^\top B\,dp=0\quad\text{for every }\lambda,
          \qquad (dp)^\top B\,dp=0.                              \tag{RE2}
\]
The second equality uses smooth convergence of the Fourier series. Define the periodic vector field \(V=B\,dp\). Differentiating the second equality gives \(\operatorname{Hess} p\,V=0\). Consequently \(D_V V=0\) for the flat connection and the trajectories of \(V\) are the straight lines \(x+tV(x)\) modulo the lattice. The first equalities therefore give
\[
                        p_\lambda(x+tV(x))=p_\lambda(x)
                        \qquad(t\in\mathbb R).
\]

Fix \(\lambda\), with finite Fourier set \(F\). On a dense open set of \(x\)'s, the coincidence pattern of the finitely many values \(k\cdot V(x)\), \(k\in F\cup\{0\}\), is locally constant. Remove the finitely many boundaries of their closed equality sets to see this; analyticity of \(V\) is unnecessary. On any such small open patch a nonzero-frequency class \(J\subseteq F\) would satisfy
\[
                    \sum_{k\in J}\widehat p(k)e^{ik\cdot x}=0
\]
throughout the patch, by independence of the distinct exponentials of \(t\) on each line. A nonempty trigonometric polynomial of distinct characters with nonzero coefficients cannot vanish on an open set. Thus \(k\cdot V=0\) for each \(k\in F\), first on the dense open set and then everywhere. This works separately at every shell without requiring simultaneous genericity over the shells. Since the original support spans, \(V=0\). Taking its Fourier coefficients gives \(Bk=0\) at every sensor frequency, so \(B=0\). This proves the span assertion, and hence (RE1). Lifting from a finite quotient preserves all observed norms and the whole-eigenspace projections of the lifted functions, proving the last claim. \(\square\)

Only the full-eigenspace decomposition is used. Neither simplicity of a visible shell nor absence of cancellations in \(p\,p_\lambda\) is assumed. The real symmetric span in the proof is a geometric intermediate result. Without lattice coordinates the scalar experiment need not assign any individual energy to a specified Fourier vector.

## 2. Consequences for dimension, including homogeneous competitors

Let \(r=\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}\mathcal E_2\). Every flat competitor of dimension \(m\) has \(r\le m(m+1)/2\), even with no separation assumption on that competitor. Thus \(r>10\) excludes dimension at most four, and \(r>6\) excludes dimension at most three. If the entries of \(Q\) on and above its diagonal are rationally independent, then \(r=d(d+1)/2\). Such positive matrices have full measure and are residual, since the excluded conditions are countably many proper rational hyperplanes. Consequently four readings determine the exact dimension within this generic metric class for every separating smooth sensor. Against arbitrary flat competitors this gives a lower bound on their dimension, not an upper bound.

The same exclusion applies to any compact **normal homogeneous** competitor, or a finite Riemannian quotient thereof. To justify the numerical constant, for \(G/H\) with \(G\) compact connected take the parameter space of bi-invariant quadratic forms on the Lie algebra in cometric convention. In an integral basis on the central torus and rationally normalized simple-root conventions on the simple factors, each appearing Casimir eigenvalue is a rational linear functional of the parameters, by the highest-weight formula \((\lambda,\lambda+2\rho)\) on each simple ideal and the quadratic central character term. Passing through a finite central quotient merely restricts the allowed weights. The family of all these functionals has real rank at most \(m(m+1)/2\): their common kernel contains the kernel of the linear restriction of the cometric to the annihilator of \(\mathfrak h\) at the base point. Indeed a form restricting to zero gives zero energy pairing on right-\(H\)-invariant functions, by the invariant integral of its bilinear pairing on the horizontal differentials. Thus its Casimir acts by zero on each occurring representation. Since the functionals have rational coefficients, their rational rank has the same bound. Evaluation at the actual parameters cannot increase rational rank. Spectral restriction under a further finite quotient also cannot increase it. This uses the [ordinary compact Casimir conventions](normal.md), and makes no analogous assertion for general invariant metrics with nonscalar multiplicity operators.


## 3. Sharpness of four within generic flat metrics

Order three can fail even for generic metrics in dimensions four and five, in both finite and infinite spectral bands. Here “generic” denotes precisely the entrywise rational independence used in §2. The metrics of the two examples are related; the assertion concerns a uniform test on the generic class.

Take on the four-torus the five integer directions
\[
                     v_i=e_i\quad(i\le4),\qquad
                     v_5=e_1+e_2+e_3+e_4 .
\]
On the five-torus take \(w_i=e_i,\ 1\le i\le5\). Given a positive inverse metric \(Q\) in dimension four, prescribe the five diagonal entries of the positive inverse metric \(Q'\) in dimension five to be \(Q(v_i,v_i)\). Choose the off-diagonal entries freely near zero. The five linear forms specifying the diagonal are rationally independent as forms in \(Q\), since only the fifth contains its off-diagonal entries. Thus individual entrywise rational independence on both metrics holds for a dense full-measure set of the joint parameters.

Take real analytic periodic functions \(f_i\) and on the two tori use
\[
                       \sum_i f_i(v_i\cdot x),\qquad
                       \sum_i f_i(w_i\cdot y).
\]
One common affine rescaling makes both strict probability sensors. At order at most three any contribution to a stationary all-plus moment has zero net frequency separately on each used axis because any three distinct directions on each side are independent. At most **one** axis can have nonconstant letters: each such axis costs at least two letters to balance. Thus all heat factors agree by the equality of the five diagonal lengths. This holds for every gap and hence for all signed words by marginalization. The Fourier sums converge absolutely for the given analytic functions.

Here are details ensuring simultaneous separation. Use the [Morse criterion of F6](finiteband.md). Start with the same normalized profile \(f(t)=\cos t+\eta\sin(2t)\), with \(\eta>0\) small, and take the functions \(f_i=a_i f\) with positive amplitudes. The profile has just two simple critical points with nonzero third derivatives, since at a critical point \(f'''=-6\eta\cos(2t)\). To get the infinite-band version add a sufficiently small real analytic periodic function of infinite Fourier support to this profile; these open properties persist. Take distinct amplitudes with distinct critical sums for the first four coordinates. Take \(Q\) diagonal initially and choose the diagonal and amplitudes so that each of the finitely many coordinate Hessian spectra at these critical points is simple. On the four-torus start with \(a_5=0\); all critical eigendirections then have nonzero cubic. Taking \(a_5>0\) sufficiently small retains these conditions and the Morse critical point list there. On the five-torus take \(Q'\) diagonal initially. With the fifth amplitude small and nonzero this gives simple spectra, nonzero cubics in the eigenvectors, and distinct critical values as well.

To impose rational independence of the Hessian eigenvalues at every critical point, vary \(Q\) and the free entries of \(Q'\). On the four-torus the coordinate Hessian \(H\) at each critical point is fixed and nonsingular, independently of \(Q\). The ordered eigenvalues of \(QH\) have independent first variations in \(Q\) at a simple spectrum. Indeed conjugate first by the current \(Q^{1/2}\) so that the inverse metric is the identity and the resulting symmetric Hessian is diagonal in an orthonormal basis. Diagonal variations independently rescale its nonzero entries. On the five-torus the five diagonal entries of \(Q'\) are independently variable through \(Q\), and its other entries are free, so the same argument applies. Countably many rational hyperplanes can be avoided simultaneously on the open set above, including the metric hyperplanes in §2. This proves separation on both sides by F6. The fourth-order spans have ranks 10 and 15 by (RE1), proving the asserted sharpness.

## 4. A finite-band counterpart to the flat twenty-six test

In a different direction one can complete the spectral normal-derivative test of [SO6](sharp-order.md) for finite sensors having just one **observed antipodal pair** at the highest shell. No assumption on ambient eigenspace multiplicities, rational rank of \(Q\), lower shells or absence of low spectral resonances is needed.

**Theorem RP.** Within flat tori and their finite free isometric quotients with gradient-iterate separation, 26 observations detect dimension four if either the sensor has infinitely many visible energies or its highest positive observed energy carries only one pair of Fourier frequencies on the covering torus. The single-pair condition is itself detected at order four within the entire flat class.

In fact assume \(p\) has a highest positive occupied energy \(\lambda\), detectable from order two. Write \(u=P_\lambda p\) and \(v=P_{4\lambda}(p\,u)\). Then on the flat cover
\[
             v=\sum_{|k|^2=\lambda}\widehat p(k)^2 e^{2ik\cdot x}.
\]
Equality in the triangle inequality at norm \(2\sqrt\lambda\) requires the two input frequencies of norm at most \(\sqrt\lambda\) to be identical. Real-valuedness and Parseval give
\[
                \|v\|_2^2\le\tfrac12\|u\|_2^4 ,
\]
with equality exactly for a single nonzero antipodal pair. This uses only order four by the initial spectral calculation. In that case \(u^2=v+\|u\|_2^2\), a vector formula requiring just two readings. The identity need not hold for an arbitrary curved competitor.

Take the three lists, theoretical operators \(A_j\) and total \(A_*\) of SO6. With \(N_*=\sum_jN_j\), the following nonnegative quantity now uses at most \(24+2\) readings:
\[
     \langle u,A_*u\rangle
             -\langle1,A_*(v+\|u\|_2^2)\rangle
                             =\int N_*(du,du).                  \tag{RE3}
\]
The equality holds since the unknown scalar potential is \(A_*1\), so formal self-adjointness cancels it exactly. In dimension at most four this vanishes. In dimension at least five, the derivative of the single harmonic \(u\) is a nonzero scalar multiple of the same constant covector \(k\) except on a union of parallel hypersurfaces. The no-constant-direction proof of SO6 supplies an open set where \(N_*(k,k)>0\). Thus (RE3) is strictly positive. Its use of constant covectors and Fourier frequencies is on the cover only. The criterion descends by integration and spectral projection. Infinite-band cases use SO6 and the lower-dimensional comparison uses F5's order-twenty test. This proves RP.

More generally, use the same construction for a highest shell of any **one fixed-cost reachable sensor** when the budget and the multiplication operation allow it. For example an available multiplier \(M_f\) of cost two with a single extreme pair gives an endpoint test of cost \(24+4=28\), using \(P_\lambda f\) and \(P_{4\lambda}(fP_\lambda f)\). This last assertion is restricted to the flat classes where the spectral single-pair test is valid, and to functions supplied by actual bounded-cost multiplier expressions.


## 5. Four readings on every fixed flat torus, against every smooth rival

The generic order-four dimension conclusion here follows already from [J2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse2.md), which proves the stronger density of the two-step span on general compact manifolds. A direct flat frequency construction below gives a separate consequence for extremely sparse analytic sensors. Its essential feature is the freedom to use an arbitrarily high preparatory energy while keeping the **final** spectral window bounded. Only this final window enters the comparison with a lower-dimensional manifold.

**Theorem RH.** On every fixed flat torus of dimension \(d\ge1\), for a residual set of smooth separating probability sensors, order-four data exclude **every** lower-dimensional smooth closed elliptic competitor, whether or not the competitor separates. In particular four observations recognize the dimension among these generic-sensor flat sources, including the distinction of four from all other dimensions. Both the metric and the tick are arbitrary and fixed before varying the sensor. No cutoffs on the preparatory gap indices or energies are imposed.

For an arbitrary smooth compact source define its two-step rank function
\[
  \mathcal N_2(R)=\dim\operatorname{span}
   \{P_\nu M_p P_\lambda p:\ \nu\le R^2,\quad
                                      \lambda\text{ arbitrary}\}.       \tag{RE4}
\]
The data through order four determine it. The matrix entry between two of these vectors vanishes for different output energies; at equal output energy it is
\[
                \langle p,P_\lambda M_pP_\nu M_pP_{\lambda'}p\rangle .
\]
These are spectral projections in three successive slots. All involved positive integer gap sequences are available. A finite signed-measure moment inversion in each slot as in F5 recovers every such entry. More concretely one may first retrieve the countable endpoint energy set from the two-point measure, then the union of the middle energy supports from the positive diagonal measures, and then apply polarization or recover the off-diagonal middle measures. Take the supremum of the ranks of finite Gram matrices. Weyl's upper bound on any \(m\)-dimensional compact smooth elliptic source gives
\[
                              \mathcal N_2(R)=O((1+R)^m).
\]
There is no factor for the number or magnitude of the input energies.

### 5.1. A single large carrier

Fix a finite set \(K\) of nonzero integral frequencies in a ball of radius \(R\), all lying in a small cluster satisfying
\[
                   \max_{k,k'\in K}|k-k'|<\min_{k\in K}|k| ,
                                                                  \tag{RE5}
\]
where \(|\cdot|\) denotes the actual dual norm of the metric in tick units. For instance take lattice points in a ball of radius \(R/10\) centered at distance \(R/2\) from zero. Such a set has \(\gg R^d\) elements for all large \(R\). There is a single integer vector \(a\), of arbitrarily large norm, such that all
\[
                          |a|^2,\quad |a-k|^2\quad(k\in K)
\]
are distinct. Each unwanted equality is a proper affine hyperplane condition on \(a\). One can choose an integer direction not orthogonal in the dual metric to any of the finitely many nonzero differences and take any sufficiently large integer multiple of it.

Use the witness
\[
            p(x)=\tfrac12+\epsilon\bigg(\cos(a\cdot x)+
                               \sum_{k\in K}\cos((a-k)\cdot x)\bigg)
\]
for fixed sufficiently small \(\epsilon>0\), possibly depending on \(R\). The preparatory projection at \(\lambda_k=|a-k|^2\) gives just \(\epsilon\cos((a-k)\cdot x)\). Multiply by \(p\) and project to \(\nu_k=|k|^2\). The carrier contributes \(\epsilon^2\cos(k\cdot x)/2\). All other terms vanish. The sums of two large positive cluster frequencies, as well as the mean times the selected input, have norm above \(R\), and the differences between two noncarrier cluster frequencies have norm strictly less than \(|k|\) by (RE5). Thus
\[
                   P_{\nu_k} M_pP_{\lambda_k}p
                                      =\tfrac12\epsilon^2\cos(k\cdot x).
\]
These vectors are independent, including within repeated terminal energies. The test uses no independent control of different Fourier coefficients of the actual sensor. The witness is used solely to prove that a finite Gram determinant is not the zero polynomial on sensor space.

Each determinant is continuous and polynomial in the sensor. Its nonzero set is open dense by the line to the witness, also inside the strict probability window. Intersect along integer \(R\to\infty\) and with the residual separating set from [J2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse2.md). Then \(\mathcal N_2(R)\gg R^d\) for all large integer \(R\), proving RH.

The argument uses arbitrarily many distinct input shells when \(R\) increases, which is permitted at fixed observation order. The norm of the inverse operation need not be uniformly bounded. This conclusion is consistent with the finite-list impossibility of SO2: the shell projection is extracted from an infinite set of gap values.



### 5.2. Entire sensors with arbitrarily few low input energies and full two-step span

The large-carrier argument also gives an explicit alternative to genericity. For any function \(g(R)\to\infty\) there are real analytic separating sensors with
\[
        \#\{\lambda\le R^2:p_\lambda\ne0\}\le g(R)
         \quad\text{for all sufficiently large }R,
\]
yet \(\mathcal N_2(R)\) is the **entire** eigenvalue count with multiplicities through \(R^2\), including the constant, for every \(R\ge0\). The Fourier series of the sensor can be entire on the complex torus. Thus no lower bound on how fast one-step support grows is needed for the full-rank effect.

Start with a real trigonometric polynomial \(p_0\) satisfying the Morse criterion of F6 on the given torus. Such a polynomial exists at each fixed metric. Begin with any smooth Morse function with distinct critical values. At the finitely many critical points keep the first jets fixed and independently vary the Hessians and cubic tensors by small supported perturbations. This gives simple Hessian spectra, nonzero cubic values in their eigenvectors, and open differential freedom to vary the eigenvalues by the diagonal Hessian directions in the principal frames. Trigonometric approximation of the function and these finitely many directions preserves those open conditions and differential ranks. Within this finite band avoid countably many eigenvalue relations by the submersion property at each critical point. Scale into the strict probability range.

Enumerate one representative of every nonzero pair \(\{k,-k\}\) twice, for cosine and sine respectively. At stage \(j\) for the required frequency \(k=k_j\), take an integer carrier \(a_j\) of norm more than ten times the sum of the earlier maximal norm, \(|k|\) and one, avoiding \(|a_j|=|a_j-k|\). Add to a single series the two terms
\[
              \epsilon_j\big(\cos((a_j-k)\cdot x)
                              +F_j(a_j\cdot x)\big),
\]
where \(F_j\) is the requested cosine or sine. Make \(\epsilon_j>0\) decrease sufficiently fast, for instance at most \(e^{-|a_j|^2}\). Choose the carrier large enough that \(g(R)\) exceeds the number of initial occupied shells plus \(2j\) for all \(R\ge |a_j|-|k_j|\). This ensures the displayed sparsity. Denote the series by \(F\) and set \(p=p_0+\tau F\) with common nonzero sufficiently small real \(\tau\). All Fourier series converge on compact complex sets. The critical points and their simple Hessian eigenvalues depend real analytically on \(\tau\) near zero. No integer relation is identically satisfied there, since none holds at zero. Avoid the countably many isolated bad parameters; the other Morse conditions and strict range persist by openness.

The level \(|a_j-k_j|^2\) in \(p\) has exactly its designated cosine pair. Multiplication by \(p\) and projection at \(|k_j|^2\) isolates a nonzero multiple of the requested cosine or sine. Contributions of previous and later stages are excluded by the norm separation. The other self-product frequencies are zero and the double input, both outside the target. This yields both lines in every real Fourier pair. Projecting a squared visible nonzero component to the constant gives a nonzero constant, proving the assertion for (RE4). The argument of [J](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse2.md) now gives five-reading recovery among full-span sources and six against arbitrary separating smooth competitors for these examples.

## 6. Audit of the sharp-order argument

I found no substantive issue with [SO1–SO6](sharp-order.md). The following checks distinguish the local and full-data statements.

* **SO1.** At fixed nonzero \(dp\), the \(j+1\) jet contribution in \(dh_j\) has coefficient two for every \(j\ge1\), since differentiating the recurrence lifts only the previous highest term at the next order. The polynomial independence argument extends the allowed open set to all covector lists by polynomial identity. In one multidegree the orthogonal singleton matchings are distinguished by assigning a different unit axis to each selected pair and using independent rescalings to distinguish the used subsets. Descending by size then leaves genuinely free Gram and cross entries. In the other multiplicity regime the lower weight is \(n(n+1)+a^2\) at \(r=n-a\) and \(2a\) singletons, with equality at \(a=0\). Warp differentiation changes only integration weights at the lifted sensor, since the horizontal inverse metric remains fixed there.
* **SO2–SO3.** The quadratic forms for a gap list recover all distances between numbered positions on substitution of \(e_i-e_j\). The extremal pair fixes the ordering up to reflection. Different columns in the derivative witness cannot balance across scales, since a nonzero net multiple from the largest scale dominates the sum of smaller ones. At order two the designated mode and its derivative direction coincide, giving a nonzero covariance derivative. In (SO2) the prefactor sign is correct: the derivative of the nonnegative weighted generator is \(-\nabla a(Nx)\cdot\nabla\), and Duhamel contributes a further minus. On the only surviving high-to-low transition \(l+m=0\) the limit is positive \(a_{-l}\) times the base heat. The density derivative then shifts the averaged sensor by one constant at every reading; centering removes it. The finite-dimensional constrained perturbation still requires jet freedom after imposing the moments. Smooth integral rows remain independent from point-jet distributions, and the loss of at most the number of independent moment rows on the remaining unrestricted tests is accounted for in the chosen derivative order.
* **SO4.** On the deformed sphere \(a=s+\delta s^{5/2} b(u)\cdot\omega\) is the actual contravariant coefficient because \(V_0u=s\). The square-root dependence is confined to the cylinder chart. The original tensor is globally analytic. The displayed gradient formulas produce at most the next index in the filtration. If the new variable is used when pairing with \(u\), the cost increases by one, and pairing two entries has additive cost. The determinant obstruction concerns this cost filtration; it does not impose a lower bound on methods using arbitrary spectral projections.
* **SO5.** The principal symbol of the commutator product is negative four times the indicated real covector contraction, cancelling precisely the cofactor term. Formal self-adjointness removes the real first-order remainder, leaving the unknown bounded potential. This use of a bounded remainder is valid for the infinite statistic but would not justify discarding it in a finite test; (RE3) removes it exactly under its additional assumption.
* **SO6.** In the invisible-direction argument one works on a patch where \(ds,dp\) are independent. Otherwise \(p\) depends only on the affine coordinate \(s\) locally, contradicting the rank condition. With \(h_1=F(s,p)\), flatness gives \(Vt=\Gamma(s,h_1)/2\), and hence closure in three functions. For shell observation, after the small directional cutoff, inter-coset cross terms disappear by the absolutely summable Fourier tail, with the bound one on each translated coefficient correlation. Every surviving coset has the same induced inner product on the lower-rank lattice. The smooth cutoff pushes to a continuous density positive on an open set there. This supplies the uniform constant required by induction, even for translated shells. In applying the result to the tensor, approximation of the continuous square root by smooth matrices gives the vanishing commutator in norm without differentiating the square root across rank drops.

The lower construction in §3 and the rational-span theorem use the full choice of gap slots. Neither conflicts with finite-list matching. The general threshold for arbitrary smooth separating sensors remains open.
