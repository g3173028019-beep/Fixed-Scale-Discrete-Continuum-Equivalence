# Reconstructing a spectral gap from long wavelengths

## 1. One scalar at each finite stage

The stationary mass conditions of the [finite](../dcet-fractals-chaos/finite-test.md), [tagged](../dcet-fractals-chaos/tagged-stream.md) and [binary](../dcet-fractals-chaos/binary.md) criteria can all be replaced by **one scalar of the candidate motion**. This scalar uses only displacement at two successive lags. It needs no privileged site, return label, gap for the finite matrices, or control on the largest atom. The probe can be chosen on a Cantor set of arbitrarily small dimension. A rational version requires just a matrix pairing.

Use positions in spacing units, so separation is at least one and all jumps have length at most \(A<\infty\). Write \(P\) for the reversible transition being tested, or the average for an independently scheduled list. Let \(Q=(I+P)/2\). Only the displacement test uses this lazy step. The target words continue to use the original transitions. At a stationary start let \(Y_k=X_k-X_0\) for the \(Q\)-walk.

For the simplest version choose integers \(l_j\ge2\) tending to infinity at any speed. At stage \(j\) put \(q_j=1-l_j^{-4}\). Test
\[
 \Delta_j=\mathbb E\left[q_j^{|Y_{l_j}|^2}
                     -q_j^{|Y_{l_j+1}|^2}\right]\le C\rho^{l_j},
             \qquad 0<\rho<1.                                    \tag{G1}
\]
The constants are common to the sequence. On lattice boxes the powers in (G1) are integers, and the coefficients are rational with polynomial bit length for polynomial \(l_j\). In particular \(l_j=j+1\) works. Candidate variables enter through
\(\sum_{x,y}\pi_x (Q^{l_j}-Q^{l_j+1})(x,y)q_j^{|y-x|^2}\).
The spatial width of the probe is of order \(l_j^2\), larger than the maximum possible displacement on the tested paths for sufficiently large \(j\). The discrete spacing is fixed throughout.

**Theorem G.** Suppose stationary reversible models satisfy the separation and jump bounds above. In any stationary rooted local limit satisfying (G1) along its defining sequence, almost every accessible component carries finite reversible mass. Normalize this mass to \(\pi_{\mathcal C}\). On that component
\[
       \left\|Q_{\mathcal C}\big|_{\mathbf1^\perp}\right\|\le\rho.
                                                                    \tag{G2}
\]
Conversely a common bound (G2) on the components of the original models implies (G1) with \(C=1\). For one fixed connected countable stationary model the limit \(\lim_j\Delta_j^{1/l_j}\) exists and equals the left side of (G2), including the value one. The norm on a zero space is zero.

In particular, the comparison at the same proposed integer \(n\) in each of the three criteria exists exactly when its finite word tests pass with (G1) replacing the mass or gap requirement. Keep the averaged waiting minors for the genuinely single-heat-time test. At high time rank this also gives an equivalence for [word-law closure](../dcet-fractals-chaos/word-closure.md) with (G1), under the usual existential choice of late times and weak fixed readout, without multiplicity or gradient assumptions.

The statistic is an additional test on a witness. Two models with identical output laws can give different answers to it. Section 6 distinguishes the conclusions at \(n\) and \(n+1\).

For existence alone, §7 reduces the experiment to one shrinking frequency on each of \(n\) independent axes. The distinction between exponential coordinate relaxation and a genuine spectral gap is strict even on a planar, bounded-jump, irreducible graph by §8.

## 2. A family of probes and the rooted limit

More generally choose a probability \(\eta\) on \(\mathbb R^n\) with all absolute moments finite, such that no nonzero real polynomial vanishes on its support. Choose
\[
       r_j\downarrow0,\qquad |\log r_j|=o(l_j),\qquad
       K_j(y)=\int \cos(r_j z\cdot y)\,d\eta(z).
\]
Use \(K_j(Y_{l_j})-K_j(Y_{l_j+1})\) in (G1). A standard Gaussian and \(r_j=\sqrt{-2\log q_j}\) give (G1) itself. Compactly supported \(\eta\) tests only frequencies in a shrinking ball. The proof also allows varying probabilities \(\eta_j\) converging weakly to \(\eta\) with uniformly bounded moments of every order. All the arguments remain valid for a subsequence.

For finite or countable candidates let \(e_\theta(x)=e^{i\theta\cdot x}\). By stationarity
\[
 D_{j,k}(\theta)=
 \langle e_\theta,Q_j^k(I-Q_j)e_\theta\rangle_{\pi_j}
 =\mathbb E[\cos(\theta\cdot Y_k)-\cos(\theta\cdot Y_{k+1})].
                                                                    \tag{G3}
\]
This is nonnegative since \(0\le Q_j\le I\). The generalized (G1) is its average at \(k=l_j,\ \theta=r_j z\). A componentwise gap bounds (G3) by \(\rho^k\) for \(k\ge1\), proving the converse.

Root each model at a stationary site and take a local limit. Keep all transition probabilities, relative displacement vectors, and any emissions. One can retain zero limiting edges before restricting to the accessible component. Bounded-degree finite neighborhoods have compact decorations, so diagonal subsequences exist. As in [rooted closure, §§2–3](../dcet-fractals-chaos/word-closure.md) and [CR, §1](../dcet-fractals-chaos/closure-review.md), the rooted law \(\nu\) is stationary under moving the root, and has weighted edge reversal. For clarity, the expected mass of transitions having zero reverse is zero by edge reversal. Stationarity propagates this to all accessible vertices. Ratios \(P(x,y)/P(y,x)\) on positive edges multiply to one on cycles by the finite cross-multiplied identities. They define positive reversible weights \(m_x\) on that component with \(m_o=1\), common to all named steps by the same argument. At this point their sum may be infinite. The displacement vectors add along paths, realize the component in the original \(\mathbb R^n\), and retain the packing bound. These assertions use only local identities. The rooted law itself can be nonatomic.

For fixed \(k\) the expectations in (G3) converge to \(D_k(\theta)\) under \(\nu\), also after any fixed number of derivatives in \(\theta\), since \(|Y_k|\le Ak\). The next step deals with the moving lag, which cannot be passed through local convergence directly.

## 3. A smooth spectral cutoff is flat at zero frequency

Fix \(\rho<a<b<1\). Choose a smooth \(\chi:[0,1]\to[0,1]\) equal to zero on \([0,a]\) and to one on \([b,1]\). Define \(g(u)=(1-u)\chi(u)\) and
\[
             H_j(\theta)=\langle e_\theta,g(Q_j)e_\theta\rangle_{\pi_j}.
\]
By spectral calculus,
\[
 0\le H_j(\theta)\le a^{-l_j}D_{j,l_j}(\theta),\qquad
 D_{j,k}(\theta)\le b^k D_{j,0}(\theta)+H_j(\theta).
                                                                    \tag{G4}
\]
In particular \(\int H_j(r_jz)\,d\eta_j(z)\le C(\rho/a)^{l_j}\).

**Uniform differentiability.** Expand \(g\) in \(T_p(2u-1)\) where \(T_p(\cos t)=\cos(pt)\). Its coefficients decay faster than every power by integration by parts in the smooth periodic function \(g((1+\cos t)/2)\). On counting coordinates conjugated by \(\sqrt{\pi_j}\), the matrix \(T_p(2Q_j-I)\) has norm at most one and is supported within distance \(Ap\). Each row has at most \(C(1+p)^n\) possible entries. Its absolute row sums and column sums are bounded by \(C'(1+p)^{n/2}\) by Cauchy–Schwarz and symmetry. A derivative of order \(m\) of its scalar pairing inserts at most \((Ap)^m\) from position differences. The total bound is therefore \(C_m(1+p)^{m+n/2}\) by the row and column estimates and \(\|\sqrt{\pi_j}\|_2=1\). Each polynomial pairing and its derivatives converge by the fixed-lag argument. The series gives \(C^\infty\) convergence to a function \(H\) with uniform derivative bounds of each fixed order. No moment bound on the positions was used.

**Flatness.** For fixed \(M\), write the Taylor polynomial
\[
      U_j(z)=\sum_{|\alpha|\le M}
             \frac{\partial^\alpha H_j(0)}{\alpha!}
                  r_j^{|\alpha|}z^\alpha .
\]
The uniform derivative bound and nonnegativity give
\[
         \int |U_j|\,d\eta_j
            \le C(\rho/a)^{l_j}+C_M r_j^{M+1}.
\]
The left side controls all coefficients of \(U_j\) with one constant for large \(j\). Otherwise normalize the largest coefficient to one and pass to a convergent polynomial subsequence. Weak convergence tested on compact subsets would give a nonzero polynomial vanishing on \(\operatorname{supp}\eta\). Dividing by \(r_j^M\) now proves \(\partial^\alpha H(0)=0\) for every \(\alpha\) with \(|\alpha|\le M\). We can do this at every order because \(r_j\) shrinks subexponentially. In particular \(H(\theta)=O_M(|\theta|^M)\) for every \(M\).

## 4. From a flat response to a true gap

**Recurrence.** Let \(M_k=\mathbb E_\nu |Y_k|^2\). Take the Laplacian in frequency at zero in the limiting second inequality of (G4). Both sides vanish there, so the inequality of Hessian traces holds. Flatness gives
\[
       0\le M_{k+1}-M_k\le b^k M_1,\qquad
       \sup_k M_k\le A^2/(1-b).                                  \tag{G5}
\]
If \(m(\mathcal C)=\infty\), then \(Q_{\mathcal C}\) on \(\ell^2(m)\) has no eigenvector at one. Indeed zero Dirichlet energy means constant on the connected component. Hence \(Q_{\mathcal C}^k\) converges strongly to zero by the spectral theorem and laziness. From the root, the probability of being in any fixed spatial ball tends to zero since that ball is finite. On every such component the conditional second moment tends to infinity. Fatou and (G5) rule out a positive probability of these components.

**Mixtures.** Once masses are finite, the rooted expectation of any bounded observable equals the integral of its stationary component expectation. Move the root by \(Q^k\) before evaluating it. This preserves the average by stationarity, and on each component the transition converges to its stationary law by the same spectral argument with the constant projection retained. Dominated convergence proves the formula without choosing representatives of unrooted graphs. It also applies to functions defined by first taking a conditional path expectation. In particular \(D_k\) is the integral of the component expressions (G3). By the convergent polynomial expansion, \(H\) is the integral of the nonnegative component functions
\[
                  H_{\mathcal C}(\theta)=
                \langle e_\theta,g(Q_{\mathcal C})e_\theta\rangle_{\pi_{\mathcal C}} .
\]
All pairings are unchanged by translation of the component.

**Coordinate relaxation and tails.** For almost every component the position has finite second moment in its own coordinates. Indeed use the mixture formula for \(M_k\), then Fatou as \(k\to\infty\) on the countable pairs in each component and on the component law. The mean of \(\sum_{x,y}\pi_{\mathcal C}(x)\pi_{\mathcal C}(y)|y-x|^2\) is bounded by (G5). Fixing one positive-mass \(x\) proves the assertion.

For a coordinate direction \(v\), \(g(Q_{\mathcal C})\mathbf1=0\). Divide \(H_{\mathcal C}(t v)\) by \(t^2\) and let \(t\to0\), using \((e_{tv}-1)/t\to i v\cdot x\) in \(L^2(\pi_{\mathcal C})\). Fatou and flatness give
\[
      \langle v\cdot x,g(Q_{\mathcal C})(v\cdot x)\rangle=0
              \quad\text{almost surely}.
\]
Consequently the centered coordinate \(f_v=v\cdot(x-\bar x)\) has spectral support in \([0,b]\), since \(g>0\) on \([b,1)\) and the only eigenvectors at one are constants. Hence \(\|Q_{\mathcal C}^k f_v\|_2\le b^k\|f_v\|_2\). The inequality
\[
            |Q_{\mathcal C}^k f_v(x)-f_v(x)|\le Ak
\]
gives \(\pi_{\mathcal C}(|f_v|>Ak+1)\le b^{2k}\|f_v\|_2^2\). Applying this in all coordinates gives an exponential spatial moment on each such component.

**All modes.** Now \(\theta\mapsto e_\theta\) is real analytic as an \(L^2(\pi_{\mathcal C})\)-valued function on \(\mathbb R^n\), by the exponential moment. Fix a rational direction \(v\). If the nonnegative analytic function \(H_{\mathcal C}(t v)\) is not identically zero, its first nonvanishing Taylor coefficient at zero is positive of even degree \(2h\). For each \(h\), Fatou applied to \(t^{-2h}H_{\mathcal C}(tv)\) and flatness exclude a positive probability of this case. Countably many \(h,v\) and continuity give \(H_{\mathcal C}\equiv0\) almost surely. Thus \(g(Q_{\mathcal C})^{1/2}\) kills every spatial character. They span densely. For example a vector perpendicular to them defines an absolutely summable measure with zero Fourier transform. Averaging that transform against the opposite character of one site over expanding frequency cubes and using dominated convergence recovers its coefficient as zero. It follows that \(g(Q_{\mathcal C})=0\). Take a countable sequence \(b\downarrow\rho\) to prove (G2).

For a fixed irreducible model, if \(\liminf \Delta_j^{1/l_j}\) were below its centered norm, an intermediate \(\rho\) and a subsequence would contradict (G2). The converse upper bound proves the claimed limit. This also handles a zero norm by direct substitution.

## 5. Exact reconstruction, probes, and finite implementation

**Recovering a component law.** If stationary output laws converge to a stationary ergodic target, the rooted limit has exactly that law by locality. By §4 it is a mixture of stationary component output laws. Each of them agrees with the target almost surely. Indeed for a fixed word compare its empirical frequency on a long segment to the target probability. Its mean squared deviation tends to zero under the target by ergodicity. By Jensen the integrated squared discrepancy of the component probabilities is bounded by that quantity at every length. Intersect over the countable words. For mixed laws record the independently chosen step index along with each emission, then condition on the finite index strings. All the candidate components retain the common reversible law and the gap for the average.

The smooth readout target is ergodic by the common positive kernel minorant on the compact manifold. The tagged chain also has such a minorant by its one- and two-step mixture. Refreshing a symbol preserves ergodicity in the binary construction, and the extra side copies communicate with the center with uniformly positive probability. Equivalently the binary chain's Dirichlet form in [Theorem 23, §3](../dcet-fractals-chaos/binary.md) gives an upper gap. Hence the component argument applies to all these target laws.

On the exact component, \(Q_{\mathcal C}\) is the auxiliary bounded-jump step required in [CS](../dcet-fractals-chaos/closure-review.md). For one heat time the averaged waiting-minor condition passes to the rooted limit on every fixed finite minor by locality, and then to every accessible site almost surely by stationarity. For several times use high-rank interpolation. The binary and tagged constructions preserve an auxiliary gap under their respective decodings. The signed-frame theorem therefore gives the exact complete cutoff at the same \(n\) at freely chosen high-rank times. In reverse the existing constructions have uniformly gapped finite witnesses, so (G1) follows. No conclusion about an arbitrary prescribed early time follows.

**An observed implementation.** For each repetition choose \(z\sim\eta_j\) and independently a phase \(s\) uniform on \(\{0,\pi/2\}\). Keep both fixed for the repetition. At a site \(x\), emit an auxiliary sign of mean \(\cos(r_jz\cdot x+s)\), independently at each tick given the path. Twice the sign autocorrelation at a positive lag, averaged over the design, equals \(\mathbb E K_j(Y_k)\) by the cosine addition identity. This uses a separate run of the lazy candidate. It does not label the original observation alphabet. Alternatively (G1) is computed entirely from the candidate variables within a feasibility test.

**A thin determining set.** Take positive numbers \(\alpha_1,\ldots,\alpha_n\) linearly independent over \(\mathbb Q\). Push any probability of infinite compact support on the line through
\[
                z(t)=(e^{\alpha_1 t},\ldots,e^{\alpha_n t}).
\]
Distinct monomials become exponentials with distinct exponents. A finite combination vanishing on the support vanishes analytically, and the derivative Vandermonde system makes every coefficient zero. Thus the probe condition holds. On compact intervals this map is bi-Lipschitz onto its image. It preserves, for instance, the dimension \(\log 2/\log(1/c)\) of the two-endpoint Cantor set with ratio \(0<c<1/2\). To see that dimension directly, the \(2^k\) intervals of length \(c^k\) give the upper bound, and uniform branch weights give the matching ball-mass bound since intervals of a fixed generation have gaps comparable to their length. A countable compact support of dimension zero also suffices. Truncated discrete distributions converging to it may use arbitrarily slowly increasing numbers of frequencies. This fractal is a choice of experiment. The dynamics force the recovery of the gap from it.

## 6. What weaker measurements leave open

**Second displacement moments.** In place of (G1) suppose only
\[
       \mathbb E|Y_{l_j+1}|^2-\mathbb E|Y_{l_j}|^2\le C\rho^{l_j}.
                                                                    \tag{G6}
\]
For finite candidates, the increment at \(k\) is \(2\sum_{i=1}^n\langle x_i,Q_j^k(I-Q_j)x_i\rangle_{\pi_j}\), a moment on \([0,1]\) of total mass at most \(A^2\). For countable candidates first clip each coordinate at \(\pm R\), then use dominated convergence on each bounded displacement. Hölder gives the \(k\)-th increment at most \((A^2)^{1-k/l_j}(C\rho^{l_j})^{k/l_j}\) for \(k\le l_j\). Thus (G5) holds in the limit with \(b=\rho\), with \(A^2\) in place of \(M_1\). The recurrence, mixture, and finite second moment arguments above apply.

The limiting increments are the integrated coordinate spectral moments of the components. Their exponential bound forces the coordinate spectral measures off one to be supported in \([0,\rho]\) almost surely, since the integrands are nonnegative. The same bounded-jump argument gives exponential tails. This yields reconstruction in **at most \(n+1\)** by [CE, §4](../dcet-fractals-chaos/closure-extension.md) and [US](../dcet21/unbounded_signed.md), with the same sparse endpoint improvement there. The decoded central laws in the binary and tagged cases are normalized restrictions, so the exponential tails persist. No necessity of a dimension increase is claimed.

**Missing directions can hide modes.** On the uniform binary square take \(f(x)=(-1)^{x_1+x_2}\) and
\[
              P(x,y)=\tfrac14(1+\lambda f(x)f(y)),\qquad 0<\lambda<1 .
\]
The centered norm of \(Q\) is \((1+\lambda)/2\). Both coordinate functions and every character on either frequency axis miss that mode, giving rate \(1/2\). Thus (G6) alone cannot recover the numerical gap. The example also shows why spanning by the frequency vectors is weaker than the polynomial condition in §2.

**Exponential probe shrinkage can erase the signal.** If \(r_j=e^{-\gamma l_j}\) and the probe has a second moment, then (G3) is bounded after averaging by \(C A^2e^{-2\gamma l_j}\) just by its lag-zero bound. Large uniformly weighted lattice cycles embedded as the boundaries of expanding squares, with the symmetric nearest-neighbor walk, have infinite-mass rooted limits on a line. They pass this weakened test. For a version normalized by \(r_j^2\), the same square parity mode above contributes only \(O(r_j^2((1+\lambda)/2)^{l_j})\) after normalization, since its Fourier coefficient vanishes to second order. Its true rate can still be missed.

**The output law alone.** Take any exact stationary model and form its independent product with the symmetric nearest-neighbor motion on those expanding square boundaries. On each prescribed transition use the product, and keep the original emissions. Every finite output law remains unchanged. The spatial cost is two extra coordinates in this direct embedding, and the rooted limit has infinite mass, even though the original output admits a gapped model. Alternatively add just one coordinate by taking reflecting walks on expanding finite intervals in place of the square boundaries. Endpoints then disappear under stationary rooting. This shows why a proof from ordinary words alone cannot assume recurrence of the given rooted sequence. It leaves open the existence of a different gapped witness at the same integer under unrestricted word closure.

## 7. Finitely many probe directions suffice for existence

The full numerical norm in Theorem G used infinitely many moments. Qualitative reconstruction at the **same integer** needs only a fourth-order argument.

**Theorem G′.** In the finite feasibility criteria replace the kernel in (G1) by
\[
           K_j(y)=\frac1n\sum_{i=1}^n\cos(r_j y_i),
               \qquad r_j\to0,\quad |\log r_j|=o(l_j).
                                                                    \tag{G7}
\]
Every stationary rooted limit has finite reversible mass and a positive centered upper gap on almost every component. The gap may depend on the component. This still gives an exact same-\(n\) criterion. One may use any fixed spanning list of directions and any fixed positive weights summing to one. On the lattice \(r_j=2\arctan(l_j^{-2})\) gives rational coefficients by the double-angle formula.

**What the fourth derivative sees.** Use \(g,H_j,H\) of §3. For each listed direction \(v\), uniform smoothness and evenness give
\[
               H_j(tv)=a_j t^2+b_j t^4+O(t^6).
\]
Here \(a_j\ge0\), the coefficients converge, and \(H_j(r_j v)\le C_v(\rho/a)^{l_j}\) by the fixed positive weight. Dividing first by \(r_j^2\) gives \(\lim a_j=0\). Dividing by \(r_j^4\) and using \(a_j\ge0\) gives \(\lim b_j\le0\). Since \(H\ge0\) and its constant and quadratic coefficients vanish on this line, \(\lim b_j=0\) as well.

The recurrence and coordinate arguments of §4 apply using these directional second derivatives. For a general spanning list use that \(\sum_v |v\cdot y|^2\) controls \(|y|^2\). Thus each component has exponential tails almost surely and \(g(Q_{\mathcal C})^{1/2}\) kills \(1\) and every coordinate. Divide \(H_{\mathcal C}(tv)\) by \(t^4\). Its limit is
\[
             \tfrac14\|g(Q_{\mathcal C})^{1/2}(v\cdot x)^2\|_2^2 .
\]
Fatou and the zero fourth coefficient show this vanishes almost surely. In particular \(F(x)=\sum_v(v\cdot x)^2\) has centered spectral support in \([0,b]\). This observable tends to infinity off finite sets by spanning and separation. The following lemma turns that fact into a gap for the whole component.

**Lemma Gc.** Let \(Q\) be an irreducible positive semidefinite reversible transition on a countable probability space of positive atoms. Suppose \(h\in L^2\) is centered, \(h\ge1\) off a finite set, and \(\|Q^k h\|_2\le C b^k\) with \(b<1\). Then \(Q\) has a positive upper gap.

**Proof.** Write \(K\) for the exceptional set, \(E=K^c\), \(T=Q_{EE}\) and \(B=Q_{EK}\). The finite-state case is immediate. The function \(U(z)=\sum_{k\ge0}z^k Q^k h\) is \(L^2\)-analytic near the closed unit disk. Choose \(M>0\) such that \(V(z)=U(z)+M\mathbf1\) is positive on \(K\) for real \(z\) near one. For \(z<1\) sufficiently close to one,
\[
   V_E(z)=(I-zT)^{-1}w(z),\qquad
   w(z)=h_E+(1-z)M\mathbf1_E+zBV_K(z)\ge\mathbf1_E .
\]
There are constants \(C_0,R>0\) uniform for these \(z\) with
\[
  \|V_E^{(m)}(z)\|_2/m!\le C_0 R^{-m}\quad (m\ge0),\qquad
  \|w^{(m)}(z)\|_\infty/m!\le C_0 R^{-m}\quad(m\ge1).
\]
The second estimate uses finiteness of \(K\), the substochastic rows of \(B\), and the disappearance of \(h_E\) upon differentiation.

The normalized \(m\)-th derivative \(S_m=T^m(I-zT)^{-m-1}\) of the resolvent is positivity preserving. For \(a_m=\|S_m\mathbf1_E\|_2\), differentiation of the product and \(w(z)\ge1\) yield
\[
                 a_m\le C_0 R^{-m}+
                        \sum_{i=1}^m C_0R^{-i}a_{m-i}.
\]
Consequently \(a_m\le C_1 D^m\) for fixed \(C_1,D\), by induction with \(D\) large. Take \(0<t<1/D\) and then \(z<1\) so close to one that \(u=z+t>1\). The nonnegative expansion gives
\[
       \sum_{m\ge0}t^m S_m\mathbf1_E
                  =\sum_{k\ge0}u^k T^k\mathbf1_E
\]
by the binomial theorem, and the left side is in \(L^2\). Hence \(\|T^k\mathbf1_E\|_2=O(u^{-k})\). Indicators of singletons are dominated by \(\mathbf1_E\), so the spectral theorem on their dense span gives \(\|T\|\le u^{-1}<1\). For \(u^{-1}<c<1\) a spectral subspace of \(Q\) on \([c,1]\) of dimension exceeding \(|K|\) would contain a nonzero vector vanishing on \(K\), contradicting this estimate. That subspace is finite dimensional and the eigenvalue one is simple by irreducibility. This proves the lemma.

Apply the lemma to \(h=F-\pi_{\mathcal C}(F)\). Its sublevel sets are finite, so the conclusion proves G′. The parity example in §6 shows why the resulting gap need not be the numerical gap measured on the axes.

## 8. A gapless planar motion with fast coordinates

**Proposition Gx.** There is a connected separated planar reversible stationary chain of bounded jumps with superexponential spatial tails for which (G6) holds at every lag with a common exponential rate but the centered upper spectral edge is one. On the given positioned masses **no bounded-jump auxiliary transition has a positive upper gap**.

The construction tunes the release probabilities of a sequence of nearly absorbing states so that the two coordinate functions lie in an invariant subspace with fast decay. The conclusion concerns this geometry and its masses. It leaves open replacement by a different realization of the original output law.

### 8.1. The path

Put \(R_i=10^{6i}\) for \(i\ge1\), \(R_0=0\), \(\sigma_i=(-1)^i\), and \(J_i=(\sigma_iR_i,0)\), including \(J_0=0\). Join \(J_i\) to \(J_{i-1}\) by a path in the upper half-plane and its reflection. All intermediate sites are distinct. With \(R=R_i,\ \sigma=\sigma_i\) take the following upper path, using unit lattice steps except where noted.

* Go vertically to \((\sigma R,R+1)\), then horizontally to \((-\sigma R,R+1)\).
* Traverse the 1001 columns \(x=-\sigma(R-h)\), \(h=0,\ldots,1000\), each through \(1\le y\le R\). Go down the even columns and up the odd columns with one horizontal step between successive columns.
* From the last column at height one go horizontally to \((-\sigma(R_{i-1}+1),1)\), then diagonally to \(J_{i-1}\).

The columns remain strictly outside the next inner square in the first coordinate. The final horizontal segment stops one unit before its endpoint's vertical line. The top connector is one unit above all column traversals. These observations verify separation within and between the paths. At each \(J_i\), \(i\ge1\), attach a single leaf \(L_i=(\sigma_i(R_i+1/2),0)\). Multiplication of every position by two gives integer sites if desired.

Index the main sites by depth \(n\) from zero along either path, identifying each pair of reflected sites for the moment. Let \(n_i\) be the depth of \(J_i\) and \(f_n\) the first coordinate. The length of the \(i\)-th path is \(1005R_i-999-R_{i-1}\). Hence \(1004R_i\le n_i\le1006R_i\). For \(0\le k<n_i\), one has \(|f_{n_i-k}|\le R_i\), and at least \(99\%\) of these indices satisfy
\[
                  \sigma_i f_{n_i-k}\le-0.99R_i .                 \tag{G8}
\]
Indeed the latest 1001 columns alone supply \(1001R_i\) such sites.

### 8.2. Reversible inward drift and sticky states

Fix a sufficiently small \(\varepsilon>0\). For \(n\ge0\) let
\[
 b_n=\begin{cases}
    \varepsilon/(i+1)^3 & n_i-i\le n\le n_i\text{ for some }i,\\
    \varepsilon 4^{-2n} &\text{otherwise}.
 \end{cases}
\]
Thus \(b_n\to0\) and \(\sum_n b_n\le C\varepsilon\). At every positive main depth take probability \(a_n=1-2b_n\) of moving one step inward, probability \(b_n\) of moving outward, and use the remaining \(b_n\) to hold except at \(n_i\), where it moves to the attached leaf. From zero move outward with probability \(b_0\) and hold otherwise. When leaving a junction into a pair of reflected paths, split the probability equally. A leaf returns to its junction with probability
\[
               p_i\in[1/(10 n_i),\,2/n_i]
\]
and otherwise holds. The reversible weights aggregated over reflected copies are \(m_0=1,\ m_{n+1}=m_n b_n/a_{n+1}\), and \(m_{L_i}=m_{n_i} b_{n_i}/p_i\). Divide the weight equally on each reflected pair. Detailed balance holds and these weights are summable even after multiplication by \(s^n\) for any fixed \(s>1\), using depth \(n_i\) for a leaf. Normalize them. The centered indicator of \(L_i\) has Dirichlet quotient \(p_i/(1-\pi_{L_i})\to0\). Thus the upper gap of \(P\), and also of \(Q=(I+P)/2\), is zero for every choice of the \(p_i\).

In fact every fixed-radius neighborhood of \(L_i\), apart from \(L_i\) itself, has mass \(o(\pi_{L_i})\). For fixed \(r\) and large \(i\), all main sites in the \(r\)-ball have depth at least \(n_i-\lceil r\rceil-2\). Indeed the inward arm near this junction is vertical, its top connector and opposite columns are far away, and the remaining inner stages lie in a much smaller square. No other leaf lies there. Put \(d=\lceil r\rceil+2\). The weight of all main sites of depth at least \(n_i-d\) is at most \(2m_{n_i-d}\) by geometric decrease. For \(i>d\),
\[
 \frac{2m_{n_i-d}}{m_{L_i}}\le
       \frac{4}{n_i}\left(\frac{(i+1)^3}{\varepsilon}\right)^{d+1}
                   \longrightarrow0 .
\]
For any stationary transition of jump cap \(r\) the flow leaving this leaf is at most that exterior mass, which precludes an auxiliary upper gap by the same indicator test.

### 8.3. The invariant fast subspace

For functions even under reflection work modulo constants by subtracting the value at zero. Use main coordinates \(v_n,\ n\ge1,\ v_0=0\), and leaf coordinates \(w_i\), with respective norms
\[
      \|v\|_E=\sup_n4^{-n}|v_n|,\qquad
      \|w\|_F=\sup_i4^{-n_i}|w_i|.
\]
Both spaces embed continuously into the corresponding \(L^2\) spaces by the weight estimate. Write the action of \(P\) in these coordinates as
\[
                (v,w)\longmapsto(Av+Dw,\ Cv+Bw).
\]
Set \(\delta_n=b_n\) at the junctions of positive depth and zero elsewhere. The blocks are
\[
\begin{aligned}
 (Av)_n&=a_n v_{n-1}+b_n v_{n+1}+(b_n-\delta_n)v_n-b_0v_1,\\
 (Dw)_{n_i}&=b_{n_i}w_i,\qquad(Dw)_n=0\quad(n\ne n_i\text{ for all }i),\\
 (Cv)_i&=p_i v_{n_i}-b_0v_1,\qquad (Bw)_i=(1-p_i)w_i.
\end{aligned}
\]
Let \((A_0v)_n=v_{n-1}\). Then \(\|A_0\|\le1/4\), and \(A-A_0,D\) have weighted operator norms at most \(C_0\varepsilon\). Also \(\|B^{-1}\|\le1.1,\ \|C\|\le1/10\). All constants are uniform in the permitted \(p\).

On the closed unit ball of operators \(L:E\to F\), the map
\[
                L\longmapsto B^{-1}\big(L(A+DL)-C\big)
\]
is a contraction with constant at most \(1/2\) for small \(\varepsilon\). Indeed \(\|A+DL\|\le1/3\), and for the difference one adds at most \(\|D\|\) to that bound before multiplying by \(1.1\). Its image is inside the unit ball. The fixed point \(L=L_p\) depends continuously on \(p\) in the sup norm by uniform contraction. The graph \(w=Lv\) is invariant and its action on main coordinates is \(T=A+DL\), of norm at most \(1/3\).

We need the graph to contain the actual first coordinate. Write \(\beta_i=1-p_i\). From \(LT=C+BL\) and convergence of the operator series,
\[
 (L f)_i=-\sum_{k\ge0}\beta_i^{-k-1}
                 \big(p_i(T^k f)_{n_i}-b_0(T^k f)_1\big).
\]
The weighted estimate alone is too coarse at the junctions. Write
\[
 U_n=\sup_{k\ge0}|(T^k f)_n|,\qquad
 W_n=\max_{1\le m\le n} U_m/(1+m),\qquad U_0=0 .
\]
Using the series above with \(T^h f\) in place of \(f\) gives
\[
        \sup_{h\ge0}|(L T^h f)_i|\le C_1(U_{n_i}+\|f\|_E).
\]
Indeed for \(k\le3n_i\) the weights \(p_i\beta_i^{-k-1}\) have bounded sum because \(\beta_i^{-n_i}<8\). For \(k>3n_i\) use \(|(T^{k+h} f)_{n_i}|\le4^{n_i}3^{-k-h}\|f\|_E\). The terms at coordinate one are summable directly by the weighted norm estimate.

Expand \(T^k f-A_0^k f\) as \(\sum_{h=0}^{k-1} A_0^{k-1-h}(T-A_0)T^h f\). At coordinate \(n\) the nonvanishing terms select distinct depths \(m\) between one and \(n\). At each selected depth the part other than the root subtraction is bounded by
\[
       C_2 b_m\big(U_{m-1}+U_m+U_{m+1}+\|f\|_E\big)
\]
using the bound on \(LT^h f\) at a junction. The root subtractions sum to \(O(\varepsilon\|f\|_E)\) by contraction. Thus
\[
 \big|(T^k f)_n-(A_0^k f)_n\big|
 \le C_3\varepsilon\big((1+n)W_{n+1}+\|f\|_E\big)
\]
by summability of \(b_m\). Since \(|f_m|\le 2m\), this yields \(W_n\le C_4+C_5\varepsilon W_{n+1}\). The crude estimate \(W_n\le4^n\|f\|_E\) lets us iterate to infinity for \(4 C_5\varepsilon<1\). This proves a uniform bound on \(W_n\). The error is consequently \(O(\varepsilon(1+n))\) at every depth and time.

Insert that bound into the first \(3n_i+1\) terms of the series for \(L f\), and use \(4^{n_i}3^{-k}\|f\|_E\) thereafter. The error from the latter tail is \(O((4/27)^{n_i})\) with a uniform constant because \(\beta_i^{-n_i}<8\). We obtain
\[
       (L_p f)_i=-p_i\sum_{k=0}^{n_i-1}\beta_i^{-k-1} f_{n_i-k}
                        +O(\varepsilon n_i)+O((4/27)^{n_i}).       \tag{G9}
\]
The constants are independent of every \(p_i\). For an explicit bound the tail is at most \(10^4(4/27)^{n_i}\|f\|_E\) by the geometric series, with \(\|f\|_E\le1\). Since \(n_i\le1006R_i\), choosing \(\varepsilon\) small makes the combined error less than \(0.1R_i\) at every junction.

At the lower endpoint of the interval for \(p_i\), the absolute main term in (G9) is at most \((\beta_i^{-n_i}-1)R_i<0.11R_i\). At the upper endpoint, after multiplication by \(\sigma_i\), it is at least
\[
             (2\cdot0.99^2-2\cdot0.01\cdot8)R_i>1.79R_i
\]
by (G8). Thus \(\sigma_i(L_p f)_i-(R_i+1/2)\) has opposite strict signs on the two faces, independently of the other parameters. There is a simultaneous choice making all these expressions zero. To see this, fix the tail and solve the first \(N\) equations by Brouwer's theorem on their box, subtracting the vector of expressions and clamping to that box. The strict face signs exclude a boundary fixed point. The infinite box is compact in the sup norm since its coordinate diameters tend to zero. A subsequential limit as \(N\to\infty\) solves every equation by continuity.

With this choice the first coordinate lies exactly on the invariant graph. Its centered \(P^k\) images decay in \(L^2\) as \(O(3^{-k})\), since subtracting the mean costs no more in \(L^2\) than subtracting the root value. The second coordinate is odd under reflection. Such functions vanish at junctions and leaves, and the action on the upper arm has weighted sup norm at most \(1/3\) by the same inward shift estimate. This proves the same decay for the second coordinate. Binomial expansion gives decay \(O((2/3)^k)\) for both centered coordinates under \(Q^k\), proving (G6). The absence of a gap proved in §8.2 completes the counterexample.
