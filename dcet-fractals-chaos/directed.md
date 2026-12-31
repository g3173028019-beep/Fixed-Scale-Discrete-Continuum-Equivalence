# Exact directed models and the missing zero gap

Use the fixed positive heat step and finite positive spanning readout of [HP](homogeneous-precision.md) on its separating quotient \(X\) of dimension \(d\). In particular one may take the first band of the square four-torus. Assume exact equality of all stationary word probabilities with those of a finite or countable hidden Markov chain, with arbitrary site likelihoods and conditional independence of emissions. Any blank is implemented by summing symbols. No hidden band action, hidden cutoff or hidden detailed balance is imposed. Write \(P\) for its step on \(\ell^2(\pi)\) after deleting zero-mass vertices, and \(P^*\) for its stationary reverse.

Here are two obstructions on a separated line with bounded jumps, for \(d\ge2\).

* In every placement dimension \(n<d\), stationary circulation beyond radius \(R\) is at least \(\exp(-C R^{3n/d})\) for large \(R\). In dimension four on a line this excludes exponential stationary tails, a gap for the additive reversibilization and exponentially integrable return times. The conclusion applies regardless of holding probabilities.
* If \(\operatorname{Re}\langle v,Pv\rangle\ge0\) for all \(v\), exact agreement is impossible, even with infinite-dimensional kernel and directed transitions everywhere. This covers every chain holding with probability at least \(1/2\) at each vertex. More generally it suffices that a positive integer power be accretive.

Both conclusions use the exact law, including its full collection of positive gaps. They leave a class of genuinely directed models open. The [cycle construction](jump-review.md) establishes approximation in absolute word probabilities only.

## 1. How far the circulation must reach

A ball \(B_j(C)\) uses \(j\) steps in the undirected union of the two transition graphs. Define
\[
        \mathcal J(C^c)=\sum_{x\notin C,y}|\pi_x P_{xy}-\pi_y P_{yx}|.
\]
There are constants \(c,C_1>0\) depending on the reference experiment such that for a finite set of vertices \(C\) and integer \(m\) sufficiently large,
\[
  2|B_{2c m}(C)|<\binom{m+d}{d}
   \quad\Longrightarrow\quad
  \pi(B_{c m}(C))\le e^{C_1m^3}\big(\mathcal J(C^c)+\delta\big).       \tag{D0}
\]
Here \(\delta=0\) in the exact problem. The same estimate holds if all ordinary word probabilities through length \(2cm+1\) have absolute errors at most \(\delta\). We take \(c\) a sufficiently large integer.

A half word means a function at the current state obtained by looking forward through a string of emissions starting one tick later. Its reverse counterpart looks into the past in the same order away from the current state. Thus they are given by the same expression in \(P M_a\) or \(P^* M_a\), respectively, applied to one. Linear combinations may have complex coefficients.

Use [the local tests of GS, §6](general-selector.md) at degree \(m\). There are \(D_m=\binom{m+d}{d}\) word vectors \(W_p1\) and operator words \(T_q=S W_q^*\), with combined lengths at most \(cm\) and absolute coefficient sums at most \(e^{O(m^3)}\), such that on the continuum
\[
                        T_q W_p1=\mathbf1_{p=q}\,1.
\]
Use the expanded continuum word lists, including the reversed and conjugated letters in \(W_q^*\). On hidden states run the whole expression in a single direction at a time. In particular the forward version of the expanded \(W_q^*\) need not equal the adjoint of the hidden forward \(W_q\).

Under the size condition choose a unit vector \(v\in\mathbb C^{D_m}\) such that both \(\sum_p v_p W_p^\pm1\) vanish on \(B_{2cm}(C)\). These are fewer than \(D_m\) scalar linear constraints. Set
\[
        F^\pm=\left(\sum_q\overline{v_q}T_q^\pm\right)
                  \left(\sum_p v_p W_p^\pm1\right)-1.
\]
Both are identically \(-1\) on \(B_{cm}(C)\) by finite propagation. Their common continuum counterpart is zero. Conditioning on the present state separates past from future, hence
\[
        |\langle F^-,F^+\rangle|\le \delta e^{O(m^3)} .
\]
Indeed every pairing is a word probability with a central blank and absolute coefficient costs absorb the expansion of every blank. We also have \(\|F^\pm\|_\infty\le e^{O(m^3)}\).

Outside \(B_{cm}(C)\) no path of these lengths can touch \(C\). For one ordinary word replace \(P\) by \(P^*\) one step at a time, using \(P-P^*\) only at rows outside \(C\). In each term the suffix is bounded by one. Integrating the absolute value of the prefix against \(\pi\) gives a measure dominated by \(\pi\), by stationarity and likelihoods at most one. Thus each replaced step costs at most \(\mathcal J(C^c)\) in \(L^1(\pi)\) on the exterior. Inside the two residuals already agree, so
\[
       \|F^+-F^-\|_1\le e^{O(m^3)}\mathcal J(C^c).
\]
Finally \(\pi(B_{cm}(C))\le\|F^+\|_2^2\le|\langle F^-,F^+\rangle|+
\|F^+-F^-\|_1\|F^+\|_\infty\), proving (D0).

**Spatial consequence.** In \(n<d\) dimensions measure distance in spacing units from an occupied site, and let \(C_R\) be the sites within radius \(R\). Use \(m=\lceil K_0 R^{n/d}\rceil\) with a sufficiently large fixed \(K_0\). The ball \(B_{2cm}(C_R)\) then has at most \((1+2R+4cm A)^n\) sites by packing at jump ratio \(A\). Since \(m=o(R)\), the size condition in (D0) holds for large \(R\). In the exact problem \(\pi(B_{cm}(C_R))\) tends to one, so
\[
       2\pi(C_R^c)\ge\mathcal J(C_R^c)\ge
                           \exp[-C_2 R^{3n/d}].                    \tag{D0a}
\]
In particular even arbitrarily strong directed currents confined to a finite core cannot suffice. For \(d=4,n=1\) the exponent is \(3/4\). The lower bound concerns the current itself, even if the total stationary mass has much heavier tails.

**Renewal and mixing consequences.** If \(d>3n\), no exponential stationary tail is possible. For an irreducible chain let \(T_o\) be the first return time to the chosen site \(o\). The stationary occupation formula on excursions gives
\[
       \pi(C_R^c)
       =\frac{\mathbb E_o\sum_{i=0}^{T_o-1}\mathbf1_{\{X_i\notin C_R\}}}
              {\mathbb E_o T_o}
       \le\frac{\mathbb E_o[T_o\mathbf1_{\{T_o>R/A\}}]}{\mathbb E_o T_o}.
\]
Consequently no return time has an exponential moment. For the additive reversibilization \((P+P^*)/2\), a strictly positive upper spectral gap would make its half-lazy version have centered norm \(\xi<1\). Its \(j\)-step row from \(o\) is supported on \(C_{Aj}\). Applying the centered norm estimate to the density of that row minus one gives \(\pi(C_{Aj}^c)\le\xi^{2j}/\pi_o\), again impossible. On a reducible stationary chain one can apply these conclusions within each positive-mass recurrent class, since the target output law is ergodic.

**Another exact test.** Any finitely supported linear functional that preserves one and kills all forward null words already suffices for a contradiction when \(n<d\). Apply it simultaneously to \(T_q^+W_p^+1-\mathbf1_{p=q}\,1\). The identity of size \(D_m\) would factor through rows \(((W_p^+1)(y))_p\) within \(O(m)\) jumps of that fixed finite support, giving rank \(O(m^n)\). In particular the space of forward null words must have infinite dimension. If finite, it has zero mean and a finite set of coordinates distinguishes its span with the constant, giving such a functional.

## 2. Recovering simultaneous tests by signed positive-gap combinations

We now assume that \(T=P^a\) is accretive for some fixed positive integer \(a\), meaning \(\operatorname{Re}\langle v,Tv\rangle\ge0\). This is automatic for \(a=1\) if \(P=(I+P_0)/2\) for a stochastic \(P_0\) preserving \(\pi\). The holding condition above gives precisely such a decomposition. Write \(Q\) for the orthogonal projection onto \(\ker T\) and \(S=I-Q\).

The operators \(e^{-sT}\) are contractions for \(s\ge0\), by differentiating the squared norm. Also \(\ker T=\ker T^*\), since a vector in either kernel has zero quadratic form for the positive semidefinite \(T+T^*\) and is therefore annihilated by it. On \(\operatorname{ran}T\) the mean of these contractions through time \(u\) tends to zero, since on \(Tv\) it is \((I-e^{-uT})v/u\). This extends to the closure of the range by uniform boundedness. On the kernel the mean is the identity. Consequently
\[
                   I-\frac1u\int_0^u e^{-sP^a}\,ds
                      \longrightarrow S
                  \quad\text{strongly as }u\to\infty.              \tag{D1}
\]
For the continuum step \(K\) the same expression converges strongly to \(I\), since \(K^a\) is positive and injective. The polynomials obtained from the exponential series at each fixed \(u\) have **zero constant term** after subtraction. They converge in norm simultaneously for \(K\) and \(P\). Thus one sequence of such polynomials gives both strong limits with uniformly bounded operator norms. This is a signed test of the positive gaps already specified in the record. It does not evaluate the chain at any new microscopic time.

Choose real band coordinates \(f_j\) separating \(X\), expressed in the observed likelihoods, and denote by \(D_j\) the corresponding bounded real diagonal matrices on hidden sites. Insert the same signed polynomials in every intervening gap of a fixed word. Strong convergence with uniform bounds permits passage through every finite product. Since \(S1=1\), this yields
\[
 A_j=S D_j S,\qquad
 \langle1,A_{j_1}\cdots A_{j_k}1\rangle
       =\int_X f_{j_1}\cdots f_{j_k}\,d\mu .                      \tag{D2}
\]
These are ordered products of self-adjoint operators. Pairing any two polynomials by reversing the first gives an isometry
\[
             U:L^2(X,\mu)\longrightarrow\ell^2(\pi),\qquad
             U1=1,\qquad A_jU=U M_{f_j}.
\]
Indeed send each polynomial applied to one to the corresponding ordered operator polynomial applied to one. All linear relations, including all reorderings, have squared norm zero on both sides. Density follows from separation. The image reduces every \(A_j\) by self-adjointness.

The remainder needs only (D1) in the form of a common uniformly bounded polynomial approximation to \(I\) and \(I-Q\) where \(Q\) projects orthogonally onto the kernel of a fixed finite-propagation operator on the hidden space and \(Q1=0\).

## 3. A cut on a line remains small after kernel projection

For the interval \([-R,R]\) let \(E_R\) denote the diagonal projection onto the hidden sites in it. The rank of \([T,E_R]\) is bounded independently of \(R\), since all its nonzero rows lie within the fixed propagation distance of the two endpoints. Although \(Q\) may have infinite rank and infinite propagation,
\[
  T S E_R Q=T E_R Q=[T,E_R]Q,\qquad
  \operatorname{rank}(S E_R Q)\le \operatorname{rank}[T,E_R]
\]
by injectivity of \(T\) on \(S\ell^2(\pi)\). Taking adjoints controls the opposite block and hence \([E_R,Q]\). Since \(E_R\) commutes with every \(D_j\), \([E_R,A_j]\) also has uniformly bounded rank. Its operator norm is bounded by \(2\|D_j\|\). Thus
\[
     F_R=U^*E_R U\ \longrightarrow I\quad\text{strongly},\qquad
     \sup_R\|[F_R,M_{f_j}]\|_1<\infty ,                            \tag{D3}
\]
where \(\|\cdot\|_1\) is the trace norm. The commutator is exactly \(U^*[E_R,A_j]U\), and \(F_R\) has finite rank. The same proof works for any exhaustion by finite vertex sets with uniformly bounded crossing rank for \(T\).

## 4. Why dimension at least two contradicts (D3)

Take \(d\) of the band coordinates giving a chart, restrict to a smaller open box \(\Omega\) in those coordinates and transfer its positive smooth density to Lebesgue measure by a unitary multiplier. Compress \(F_R\) by this isometric inclusion of \(L^2(\Omega)\). The compressed operators still satisfy (D3) for the coordinate multiplications \(M_j\), since the chart subspace reduces them. Keep the notation \(F_R\) for these compressions.

For \(d\ge2\), the integral operators \(B_j\) on this box with kernels
\[
                      \frac{x_j-y_j}{|x-y|^2}
\]
are compact. Cutting away \(|x-y|<\eta\) gives a square-integrable kernel, and the removed operator has norm \(O(\eta^{d-1})\) by bounding the absolute row and column integrals. The kernels give
\[
                         \sum_{j=1}^d [M_j,B_j]=1\otimes1 .
\]
Take the trace after multiplication by \(F_R\). The right side tends to \(|\Omega|>0\). On the left each term is \(\operatorname{tr}([F_R,M_j]B_j)\) by cyclicity. It tends to zero, first for finite-rank \(B_j\) by strong convergence of the commutator to zero, then for compact \(B_j\) by the uniform trace norm bound. This contradiction proves the line obstruction. Only an independent coordinate chart is used here, so the argument also works for a smooth separating finite readout beyond homogeneous spaces whenever (D1) holds with an injective positive continuum step.

## 5. Finite kernel excludes even a single continuous coordinate

If \(Q\) has finite rank, (D2) is impossible for any placement dimension as soon as one real coordinate \(f\) has a regular point. Indeed \(A=S D S\) differs from the pure point diagonal \(D\) by a finite-rank operator. The intertwining produces a reducing subspace on which \(A\) is multiplication by \(x\) on \(L^2(I,dx)\) for a bounded interval \(I\) of positive length. To obtain it, work in a chart with \(x=f\), absorb the volume density and fix a unit vector in the remaining box coordinates.

For completeness take on that interval the bounded operator \(B\) with kernel \(\operatorname{p.v.}(x-y)^{-1}\), extended by zero on the orthogonal complement. Truncate the kernel on the real line to \(\eta<|x-y|<2|I|\) and compress to \(I\). Its Fourier multipliers are uniformly bounded as \(\eta\downarrow0\) by boundedness of the sine integral, obtained by integrating by parts above one. They converge pointwise, so Plancherel gives the strong limit. Taking the commutator before the limit gives \([A,B]=1_I\otimes1_I\) on the interval subspace and zero off it. Its trace is \(|I|>0\). Yet \([A-D,B]\) has trace zero by cyclicity. Thus \([D,B]\) has finite rank and positive trace, impossible since all its diagonal entries in the site basis vanish. The proof also works whenever \(A-D\) is trace class.

If \(P\) holds with probability at least half and is irreducible, then \(\ker P\) has dimension at most one. For \(P=(I+P_0)/2\), equality \(P_0v=-v\) forces \(v(y)=-v(x)\) on each positive edge of \(P_0\), by equality in the stationary \(L^2\) contraction. Every value is determined by one vertex. For a reducible stationary chain one can restrict to a single recurrent class with the same output law, since the target is ergodic and hence an extreme stationary law. In the countable case every positive-mass vertex is recurrent by stationary recurrence. Thus half-lazy chains are excluded even in higher placement dimension.

## 6. Scope

The rank argument in §1 uses exact equality on the two directions outside the region of circulation. The signed combinations in (D1) can be arbitrarily ill-conditioned in their word coefficients and require a property of the hidden operator. Positivity of the stationary transition probabilities alone does not imply accretivity. In particular the argument does not settle general nonnormal directed chains with circulation at arbitrarily distant sites and no usable positive-power approximation. The line proof requires only bounded jump distance at fixed positive separation. A mere bound on the number of outgoing edges without spatial control does not give its bounded cut ranks.
