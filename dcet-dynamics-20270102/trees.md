# Four leaves force infinitely many successors

## 1. Answer and quantitative questions

No bounded-degree reversible countable Markov chain can match all trivalent trees of a nonconstant observed ordinary heat manifold. This holds already at **one fixed positive tick** for a directed chain. The obstruction uses two independent children sent one step from a stationary root, each with two conditionally independent ordinary observation records. A common long prefix of either branch may consist entirely of blanks. Marginals are allowed. In fact [BF](branches.md) excludes even one finite positive-mass row. In this note the finite versions estimate how large a row must be before passing restricted tests, including a near-maximal rank law on spectral windows.

The four-leaf obstruction is sharp as a universal leaf count. There are cyclic analytic data for which bounded jumps on a separated finite-dimensional placement give every trivalent tree through three terminal records. For instance take a circle and a small-contrast pair of first sines and cosines in a positive alphabet, using [BS and its extensions](branches.md) on the common late ray. The word space is cyclic by polynomial density. With at most three terminal records the connecting tree reduces to a single star by reversibility and suppressing degree-two vertices. At four leaves shape matters: a four-arm star excludes any countable root, whereas the balanced binary tree excludes local placement but permits countable full-support models. See [BC, BN and BF](branches.md).

For the quantitative results see §§6–9 for the circle and product tori. On a four-torus and full binary tree of height \(h\), the sharp leading maximal row size is \((2^{h-1}+1)^4\), and the exact minimum site count for large \(h\) is \((2^h+1)^4\). Sections 10–12 give the two extremes on a single circle. Finite Fourier readout can cost order \(2^h\) per row. A fixed analytic scalar can instead force \(\exp(\Theta(2^h))\) at **every** positive clock. A finite half-heat compression proves the matching upper growth scale.

For a minimum in **actual bits**, §§13–15 give a different sharp example. At a fixed tick an irreducible nearest-neighbor reversible line model matches all trees through three single terminal bits at arbitrary integer waits. Four single bits force unbounded outdegree as the waits vary. A second construction on flat tori, using ten-state components, handles every positive real wait and nonzero cubic moments. Its chain need not be irreducible.

Throughout let \(M\) be closed, connected, smooth, of positive dimension \(d\), with probability volume \(\mu\), \(L=-\Delta\ge0\) and \(K=e^{-\tau L}\), \(\tau>0\). Write \(P\) for a proposed countable transition with stationary probability \(\pi\), supported on its positive-mass sites. Neither reversibility nor a tail assumption is needed unless specified. The root samples law \(\pi\). Sites use a finite alphabet of likelihoods, and outgoing transitions of different children are independent given their parent. Put \(D(z)=\#\{y:P(z,y)>0\}\), allowing infinity.

## 2. A finite matrix bound with no assumption on rank or spectral support

Fix any finite family of ordinary branch programs, including the blank column \(1\). Use the balanced quartet with these programs at the four leaves. A branch program includes its initial positive wait. Its conditional probability is a continuous function evaluated at the parent. By taking real linear combinations, choose smooth-side conditional columns \(u_1,\ldots,u_N\) orthonormal in \(L^2(\mu)\) spanning the family. They transfer by the same combinations to orthonormal columns \(\widetilde u_i\) on the countable side, since two arms at one child have a common stationary starting point. Define
\[
       B_{ij}(x)=K(u_i u_j)(x),\qquad
       A_{ij}(z)=\sum_y P(z,y)\widetilde u_i(y)\widetilde u_j(y).
\]
These are positive semidefinite matrices, and \(\operatorname{rank} A(z)\le D(z)\). The matching hypothesis gives
\[
        \mathbb E A=I,\qquad
         \mathbb E A_{ij}A_{kl}=\int B_{ij}B_{kl}\,d\mu .          \tag{TR1}
\]
In particular the means and **all linear relations** of the entries are preserved, by testing squared errors. Only the two child edges have fixed length one here. The same formulas hold with those edges of length \(b\) ticks by replacing \(P,K\) by their \(b\)-th powers and counting distinct \(b\)-step endpoints.

**Theorem TR1.** Let \(k_t\) denote the heat kernel relative to probability volume and \(C_\tau=\max_y k_{2\tau}(y,y)\). Then
\[
    \mathbb E_\pi\min(D,N)
       \ \ge\ \frac{N^2}{\int\operatorname{tr}(B^2)\,d\mu}
       \ \ge\ \frac{N}{C_\tau}.                                 \tag{TR2}
\]
The same lower bound applies to \(\mathbb E_\pi\operatorname{rank}A\). For \(0<\eta<1/C_\tau\), the mass of sites with \(D\ge\eta N\) is at least \((C_\tau^{-1}-\eta)/(1-\eta)\). With longer common waits \(b\) the coefficient \(1/C_{b\tau}\) tends exponentially to one. The mean-square bound
\[
    \mathbb E_\pi(N-D)_+
              \le\int\operatorname{tr}(B^2)\,d\mu-N
\]
also follows by testing \(I-A\) on its eigenvectors.

**Proof.** Use \(\operatorname{tr}A\le\sqrt{\operatorname{rank} A}\sqrt{\operatorname{tr}(A^2)}\), then Cauchy–Schwarz and (TR1). For fixed \(x\), \(B(x)\) is the compression of multiplication by \(k_\tau(x,\cdot)\). Hence
\[
      \int\operatorname{tr}(B^2)\,d\mu
         \le \sum_i\int k_{2\tau}(y,y)|u_i(y)|^2\,d\mu(y)
         \le N C_\tau
\]
by Bessel and kernel composition. The remaining conclusions follow from \(0\le\min(D,N)\le N\) and the eigenvalue cost of the nullspace. \(\square\)

## 3. Actual path depth at one tick

Let \(W_m\) be the real span of the conditional columns on one outgoing branch with at most \(m\) transitions, one reading after each, permitting blanks. It contains \(1\). Write \(w_m=\dim W_m\), and let the unital mark span have a finite basis containing \(1\). Then
\[
                 W_{m+1}=K\Big(W_m+\sum_i M_{F_i}W_m\Big).
\]
These spaces are nested by terminal padding. If the observation is continuous and nonconstant, \(w_m\ge m+1\). Equality of consecutive dimensions would make a finite-dimensional \(W_m\) invariant under \(K\) and all \(K M_{F_i}\). Injectivity makes \(KW_m=W_m\) and hence all the likelihood multipliers preserve it. This contradicts independence of all powers of one nonconstant real likelihood on a connected manifold.

More generally suppose \(q\) real linear combinations of the likelihoods, \(f_1,\ldots,f_q\), are algebraically independent. A smooth tuple of rank \(q\) somewhere suffices. For each \(m\ge0\),
\[
             w_{m+1}\ge w_m+w_m^{1-1/q},
             \qquad w_m\ge c_q (m+1)^q .                       \tag{TR3}
\]
The argument adapts [the leading monomial bound](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/chain-cut.md) without requiring an analytic metric. One small point is that a nonzero \(u\in W_m\) cannot vanish identically on an open set. Indeed \(u=K v\) for some \(v\in L^2\). For \(S_t=\sin(t\sqrt L)/\sqrt L\), the map \(t\mapsto S_tu\) is entire in \(L^2\) by spectral damping. Its derivatives at zero are signed Laplace powers of \(u\) or zero. If \(u\) vanishes on an open set, so do all these powers. Thus \(S_tu\) vanishes there for all real \(t\), which forces \(u=0\) by wave controllability on the full space, [QW, §7.1](quotient.md).

Use the module over \(\mathbb R[f_1,\ldots,f_q]\) of continuous functions and localize at nonzero polynomials. Even if this module has torsion, the map on \(W_m\) is injective: a nonzero polynomial is nonzero on an open set, so cannot annihilate such a vector. Choose a rational-function basis of the localized span of \(W_m\) and clear a common denominator on a finite vector-space basis. This gives an injection of \(W_m\) into finitely many copies of the polynomial ring. On the enlarged space including the \(f_i W_m\), the same assignment may have a kernel but respects those multiplications, so it suffices to lower-bound the image dimension. In each component of an echelon leading-monomial list, a finite exponent set \(S\) expands by at least \(|S|^{1-1/q}\) under adjoining the unit coordinate shifts: some projection deleting one coordinate has that size by the discrete Loomis–Whitney inequality, and the last monomial on each line gives a new one. Summing over component tags and using injectivity of \(K\) proves the recursion. Taking \(q\)-th roots gives the polynomial bound.

Consequently agreement for just the balanced quartet with at most \(m\) transitions on each of its branches forces
\[
       D_{\max}\ \ge\ w_m/C_\tau\ \ge\
                    c_q (m+1)^q/C_\tau .
\]
The total observation depth from the original root is at most \(m+1\). In a placement with separation \(\delta>0\) in \(n\) coordinates and jump cap \(J\), ordinary volume packing gives \(D_{\max}\le (1+2J/\delta)^n\). Thus even the finite subtree family forces a jump-to-spacing ratio of order at least \(w_m^{1/n}\) up to fixed constants. Finitely many settings suffice at each \(m\), using any basis of actual columns. Neither an infinite family of clocks nor agreement on the entire singly observed law is used.

## 4. A random smooth weight behind every finite comparison

There is a stronger pointwise representation of (TR1). Let
\(E=\operatorname{span}\{K(u_i u_j)\}\subset L^2(M)\), and \(J_E:E\to L^2(\pi)\) send each such entry to \(A_{ij}\). This is a well-defined isometry by (TR1), and \(J_E1=1\) since the blank is retained. Set
\[
  h_z=J_E^*(\mathbf1_{\{z\}}/\pi_z),\quad
  b_z=e^{-\tau L/2}h_z,\qquad g_z=e^{-\tau L/2}b_z .
\]
Then
\[
 \begin{split}
    A_{ij}(z)&=\int_M u_i u_j g_z\,d\mu,\qquad
    \int_M g_z\,d\mu=\int_M b_z\,d\mu=1 ,\\
    \|b_z\|_2&\le\pi_z^{-1/2},\qquad
    \mathbb E_\pi\|b_z\|_2^2\le\operatorname{Tr}(e^{-\tau L}) .
 \end{split}                                                       \tag{TR4}
\]
Indeed the \(h_z\)'s with weights \(\pi_z\) form a Parseval frame for \(E\), so the last estimate follows by tracing the heat on \(E\). The entries are true moments against a common smooth weight for each individual root. The weight is allowed to have either sign. In particular an upper bound on the **second moment** of the regularized weight is independent of both the model and the number of tested columns. This avoids any lower bound on individual stationary masses.

## 5. Near-full degree on spectral windows on any closed smooth manifold

Write \(V_R=\mathbf1_{[0,R]}(\sqrt L)L^2(M)\), \(N_R=\dim V_R\). Suppose the tested column span contains \(V_R\). This is a finite span condition, with examples below. For every \(\eta\in(0,1)\) and \(A>0\), for all sufficiently large \(R\) depending only on \(M,\tau,\eta,A\), the matched row satisfies
\[
  \|b_z\|_2\le A
          \quad\Longrightarrow\quad D(z)\ge N_{R-R^\eta}.         \tag{TR5}
\]
Thus for any sequence of passing models the fraction of stationary mass with degree below that bound tends to zero, by (TR4) and then \(A\to\infty\). The bound is asymptotic to \(N_R\) by Weyl counting. The estimate is a rank lower bound. It does not promise an exact stochastic realization with just that many successors.

**Proof.** Consider the compact family in \(C^\infty(M)\)
\[
        \mathcal G_A=\{e^{-\tau L/2}b:\|b\|_2\le A,\ \int b=1\}.
\]
Compactness follows from weak compactness of the ball and smoothing. No member can be flat at a point. If all derivatives vanished there, so would every Laplace power. The scalar heat evolution at that point is analytic in time through the initial moment by positive prior smoothing and would vanish for all positive times, contradicting convergence to one.

Consequently, for some \(C,\alpha>0\) independent of the member,
\[
                   \mu\{|g|<t\}\le Ct^\alpha\quad(0<t<1).
\]
Cover \(\mathcal G_A\times M\) by finitely many product boxes, on each of which one fixed coordinate-direction derivative of order \(j\) is bounded away from zero, allowing a linear change of coordinates. At order zero this excludes the sublevel set for small \(t\). At positive order slice in that direction and use the elementary one-dimensional estimate of length \(O(t^{1/j})\). Indeed a set of length \(a\) contains \(j+1\) points mutually spaced by at least \(a/(3j)\). The divided difference there has size \(O_j(t/a^j)\), whereas the derivative lower bound keeps it away from zero. Integrate the slices and sum the finite bounds.

There are constants \(C',k\) with \(\|u\|_\infty\le C'(1+R)^k\|u\|_2\) on \(V_R\), by elliptic and Sobolev estimates. Choosing \(t=c(1+R)^{-2k/\alpha}\) in the sublevel estimate shows that at least half the squared mass of any unit vector there is outside the sublevel. Thus
\[
                \|gu\|_2\ge c'(1+R)^{-B}\|u\|_2                 \tag{TR6}
\]
uniformly on this family, for some \(B<\infty\).

On the other hand, let \(\Pi_R\) be the projection onto \(V_R\). For each integer \(j>0\),
\[
           \|(1-\Pi_R)M_g\Pi_{R-R^\eta}\|
                                \le C_j(1+R)^{d/2-j\eta}.
\]
Indeed \(\mathrm{ad}_L^j(M_g)\) is a differential operator of order at most \(j\) with uniformly controlled coefficients on this family. On a unit eigenvector with root energy at most \(R-R^\eta\), its output norm is \(O_j((1+R)^j)\). Every output component above \(R\) is the corresponding component of \(gu\) multiplied by a power of a spectral difference at least \(R^{1+\eta}\) for large \(R\). Sum the resulting squared bound over the \(O(R^d)\) input vectors. Taking \(j\) large compared with \(B,d,\eta\) and using (TR6) proves that \(\Pi_R M_g\) is injective on \(V_{R-R^\eta}\). This compression is part of \(A(z)\), proving (TR5). \(\square\)

**What finite records suffice.** For a cyclic reference and any fixed \(A,\eta\), (TR5) can always be forced by finitely many actual branch records, even without exact finite spectral membership. Approximate a real eigenbasis of \(V_R\) by ordinary positive-wait columns in \(L^2\), taking signed finite combinations, and keep the blank exactly. The operator from \(V_R\) to this list can be made arbitrarily close to the inclusion in \(L^2\) operator norm. Its compressed product matrix against \(g\in\mathcal G_A\) then differs uniformly little from \(\Pi_R M_g\Pi_R\), by the uniform sup-norm bound on \(g\). Use (TR4) for the actual list, orthonormalizing its span first. Accuracy below half the injectivity margin obtained above suffices. This gives a finite certificate at each specified mass tolerance. For general smooth observations it does not bound the required time depth of those particular approximations.

## 6. A bounded degree deficit on the circle at one tick

On the unit circle use a finite positive alphabet whose real span contains \(1,\cos x,\sin x\) and is contained in their span. The exact \(m\)-step conditional space has dimension \(N=2m+1\) and consists of the Fourier modes \(|j|\le m\). Indeed use complex signed sums to multiply by either oriented character, acting with one heat step after each multiplication. The scalar heat factors are nonzero. Conversely each step changes frequency by at most one.

**Theorem TC.** There are constants \(C,c>0\), depending on the tick but independent of \(m\) and the passing model, such that for every positive integer \(s\),
\[
             \pi\{D<2m+1-s\}\le C e^{-c s^2},\qquad
             \mathbb E_\pi(2m+1-D)_+\le C.                       \tag{TR7}
\]
In particular some row has at least \(2m+1-O_\tau(1)\) successors. For every individual positive-mass site,
\[
              D(z)\ge 2m+1-C_\tau'
                              \sqrt{1+\log(1/\pi_z)} .
\]
All statements use only the finite one-tick branch programs up to depth \(m\) and their quartet.

**Proof.** Use \(g_z\) of (TR4), and denote \(B=\|b_z\|_2\ge1\). The periodic function \(g_z\) extends to an entire function of its angle, with
\[
             |g_z(x+iy)|\le C_\tau' B\,e^{C_\tau' y^2}
\]
by Cauchy–Schwarz on its Gaussian-damped Fourier series. Choose \(x_0\) with \(|g_z(x_0)|\ge1\). Jensen's formula bounds the number of zeros in the disk of radius \(R/2\) about \(x_0\) by \(C_\tau'(1+\log B+R^2)\). For \(R\ge8\pi\) that disk contains at least a constant times \(R\) full real periods. Taking \(R=8\pi+\sqrt{\log B}\) bounds the number \(s_z\) of sign changes in one period by
\[
                          s_z\le C_\tau'\sqrt{1+\log B}.
\]

The number \(s_z\) is even. At its sign-changing zeros \(a_i\) form
\(Q(x)=\pm\prod_{i=1}^{s_z}\sin((x-a_i)/2)\),
with sign chosen so \(Q g_z\ge0\). This is a real periodic polynomial of Fourier degree \(s_z/2\). For every nonzero Fourier polynomial \(p\) of degree at most \(m-s_z/2\), the paired test \(Qp\) still has degree at most \(m\), and
\[
                       \int g_z p\,\overline{Qp}\,d\mu>0
\]
since the zero sets are finite. Thus the compression of multiplication by \(g_z\) on the tested window has rank at least \(2m+1-s_z\) whenever the bound is positive. Use \(B\le\pi_z^{-1/2}\) for the individual result and the second-moment estimate of (TR4) for the Gaussian tail, then sum the tail. \(\square\)

## 7. The circle upper bound with only \(2m+1\) successors

The leading coefficient in TC is attained. For each sufficiently large \(m\) there is a **finite reversible** stationary chain of outdegree at most \(2m+1\) reproducing every quartet with one-tick edges from root to children and up to \(m\) further ticks on each arm. The construction is a mixture of finite communicating classes. There is no size or jump-cap bound uniform in \(m\). Thus the minimum maximal row size for these comparisons is \(2m+1-O_\tau(1)\) to \(2m+1\), where the lower bound holds even for directed chains.

Set \(\lambda_j=e^{-\tau j^2}\). On a sufficiently large cyclic grid of angles take a symmetric increment law \(\nu\) with cosine coefficients \(c_j=\int\cos(jt)\,d\nu(t)\) satisfying
\[
             c_0=1,\qquad c_j=\lambda_j\quad(1\le j\le m).
\]
A random walk using these increments and uniform stationary measure gives the exact conditional columns through \(m\) steps restricted to the grid, since each intermediate frequency is at most \(m\). In the pair sent to the root the product has frequencies through \(2m\). Thus the one further transition multiplies each frequency by \(c_{|j|}\). In a mixture over classes the quartet agrees whenever
\[
                  \mathbb E_{\rm classes} c_j^2=\lambda_j^2
                                      \quad(m<j\le2m),           \tag{TR8}
\]
provided every grid has more than \(4m\) points. Indeed the root average of a product of two such propagated pairs imposes opposite frequencies with no aliasing.

We produce (TR8) with symmetric increments supported on at most \(2m+1\) grid points per class. Prescribe first a list of ideal vectors of higher cosine coefficients. Use the all-zero vector and, for each \(m<j\le2m\), the vector with only \(j\)-th coordinate nonzero, equal to \(\sqrt{2m}\lambda_j\). Together with the common lower coefficients, all these vectors have strictly positive representing densities
\[
                   1+2\sum_{j=1}^{2m} c_j\cos(jt)
\]
relative to uniform circle probability, for large enough \(m\). They converge uniformly to the strictly positive heat increment density, since the tail is exponentially small even with the displayed amplification. The vector of desired **squared** higher coefficients is strictly interior to the simplex of the squared ideal vectors: use weight \(1/2\) at zero and \(1/(2m)\) at each other vertex.

For each ideal measure pass to \(s=\cos t\in[-1,1]\). There is a positive quadrature matching degrees through \(2m\) with fixed endpoint \(1\) and \(m\) distinct interior nodes. To verify this, take the monic orthogonal polynomial of degree \(m\) for the measure multiplied by \(1-s\). Its roots are distinct and interior by the elementary sign-change argument. Interpolate at those roots and \(1\) through degree \(m\). Division by \((1-s)\) times the orthogonal polynomial proves exactness to \(2m\) because the quotient degree is at most \(m-1\). Testing squares of the cardinal polynomials proves strict positivity of the weights.

Perturb the interior nodes to cosines of angles on an arbitrarily fine common cyclic grid, keeping the endpoint fixed. Solve the interpolation equations through degree \(m\) again with the original lower moments. Vandermonde invertibility keeps the weights positive and the upper moments as close to the desired ones as necessary. Split each interior node evenly between its two angle choices. The squared upper moment vectors still have the target strictly inside their simplex, so exact positive mixture weights solve (TR8). This completes the construction at fixed \(m\). No irrational increments or limiting approximation remain in the actual chain.

**Exact late-tick optimum.** If
\[
                         2\sum_{j\ge1} e^{-\tau j^2}<1,           \tag{TR9}
\]
the minimum maximal row size is exactly \(2m+1\) at every \(m\) for which the preceding positivity construction works. Indeed (TR4) gives \(\mathbb E|\widehat h_z(j)|^2\le1\) on every Fourier mode by the projection bound. The constant coefficient of \(g_z\) is one. Thus \(\mathbb E\|g_z-1\|_\infty<1\) under (TR9). At some positive-mass row \(g_z>0\) everywhere, forcing the full tested rank. The same argument applies to any orthonormal column list on that circle.

## 8. Product tori, including four dimensions

Use a rectangular flat \(d\)-torus in angles of period \(2\pi\), with positive Laplace scales \(\lambda_1,\ldots,\lambda_d\). Take a fixed positive alphabet spanning the real Fourier box \(|k|_\infty\le1\), for instance tensor products of strictly positive circle alphabets as in §6. Then at one tick
\[
            W_m=\mathcal T_m,\qquad
            N(m):=\dim\mathcal T_m=(2m+1)^d ,
\]
where \(\mathcal T_m\) is the full box through \(m\). To see exact reach use coordinatewise signed unit shifts in at most \(m\) steps, with nonzero heat factors. Conversely each step increases the label radius by at most one.

**Theorem TT.** For the same one-tick quartet protocol the minimum maximal outdegree over all stationary countable models is
\[
        (2m+1)^d-O_{d,\tau,g}\big(m^{d-1}\log(2+m)\big)
                \ \le D_{\min}(m)\le (2m+1)^d                   \tag{TR10}
\]
for large \(m\). The upper bound is reversible. If
\(\sum_{k\ne0}\exp(-\tau\sum_j\lambda_j k_j^2)<1\),
the minimum is exactly \((2m+1)^d\) for all sufficiently large \(m\). There is also an independent sharp lower bound of \((4m+1)^d\) on the **total site count**, attained by a single finite grid model. These two optima are asserted separately.

**Lower bound on rows.** The following quantitative statement works for arbitrary flat metrics since it only needs a quadratic lower bound on the Fourier energies. For \(1\le s<m\),
\[
           \pi\{D<N(m-s)\}
                    \le C\exp(-c s^2+C s\log(2+m)).              \tag{TR11}
\]
To prove it, take the regularized weight \(g_z\) in (TR4) and let \(G\) be its Fourier truncation through \(s\). Then \(\int G=1\) and
\(\|g_z-G\|_\infty\le C\|b_z\|_2 e^{-c s^2}\)
by Cauchy–Schwarz. We need a simple multiplication estimate
\[
       \|G p\|_2\ge (2+m)^{-Cs}\|p\|_2
                    \quad(p\in\mathcal T_{m-s}).                 \tag{TR12}
\]
Normalize \(p\) to have supremum one. On a product cube around a maximizer of side \(c_d(2+m)^{-d-1}\) it has modulus at least \(1/2\), by bounding every Fourier coefficient by one and summing the differentiated series. The supremum of \(G\) on this cube is at least \((2+m)^{-C_ds}\). Indeed in each coordinate multiply by a unit-modulus monomial to obtain a polynomial in the circle variable of degree at most \(2s\), and use Lagrange interpolation at \(2s+1\) equally spaced points of the small arc. Their mutual chord distances are at least \(c_d(2+m)^{-d-1}/s\), so iterating the elementary interpolation bound through \(d\) coordinates controls the global supremum by \((2+m)^{C_ds}\) times the local supremum. The global supremum is at least one. Finally \(Gp\in\mathcal T_m\), so Cauchy–Schwarz on its finite Fourier expansion gives (TR12).

If the rank is below \(N(m-s)\), some unit \(p\) in that smaller box has \(g_z p\) projecting to zero on \(\mathcal T_m\). Since \(G p\) lies in the latter, (TR12) forces \(C\|b_z\|_2 e^{-cs^2}\ge(2+m)^{-Cs}\). The second moment of (TR4) gives (TR11) after adjusting constants. Taking \(s\) a sufficiently large multiple of \(\log(2+m)\) proves the lower bound in (TR10), even on all but a superpolynomially small stationary mass. The exact late-tick assertion follows by the same absolute Fourier sum argument as (TR9).

**Row upper bound.** Take independent products of the circle constructions of §7 with their individual time scales. Conditional Fourier columns factor on elementary tensors, and so do their quartet entries. Expansion by linearity handles arbitrary real likelihoods in the specified box, evaluated at the grid points of each product class. The row supports multiply, giving \((2m+1)^d\).

**Site count.** The quartet Gram matrix of the entries \(K(u_i u_j)\) has rank exactly \((4m+1)^d\), since products of columns span precisely \(\mathcal T_{2m}\) and \(K\) is injective. The matched matrix has rank at most the total number of sites. Conversely take the single grid of side \(4m+1\) in each direction and symmetric increments given by the heat Fourier series truncated to \(\mathcal T_{2m}\) relative to uniform grid probability. It is strictly positive for all sufficiently large \(m\) by uniform heat convergence. Discrete Fourier orthogonality gives exact heat on that box. Root averaging integrates all products of two such propagated pairs, because no nonconstant frequency through \(4m\) aliases to zero. This proves sharpness. \(\square\)

Thus in four dimensions the leading optimal maximal row size is \(16m^4\), achieved asymptotically with a finite reversible model. The optimal total site count is exactly \((4m+1)^4\) for all sufficiently large \(m\). If one also counts the jump cap divided by separation in any fixed positive placement dimension \(n\), the lower bound from §3 and the single-grid upper model packed into an \(n\)-cube give the sharp order \(m^{4/n}\). The finite constructions may change with \(m\). A single bounded-jump placement valid for all these quartet depths is impossible.

## 9. Exact exponential cost in binary branching depth

The estimates also give exponential growth in genuine **branching depth**, without long linear records. Suppose the full binary tree of height \(h\ge2\) has a stationary unobserved root, two children at each internal node, one positive tick on every edge, and one actual letter at each terminal node. All terminal marginals are allowed. Depth counts edges from the root. Use the same Fourier-box alphabet and rectangular torus as in §8.

**Theorem TB.** For all sufficiently large \(h\), the least possible total site count is exactly
\[
                                  (2^h+1)^d .
\]
Separately, the minimum maximal outdegree is
\[
       (2^{h-1}+1)^d-O_{d,\tau,g}(h\,2^{(d-1)h})
            \ \le D_{\min}(h)\le (2^{h-1}+1)^d .                 \tag{TR13}
\]
At the late ticks of §8 the upper bound is exact. In dimension one the subtracted error at arbitrary ticks is \(O_\tau(1)\). The lower bounds hold for directed chains and the finite upper bounds are reversible. In particular, at fixed spacing in any \(n\ge1\) placement coordinates the least allowed jump cap is of order \(2^{dh/n}\). For \(d=4\), doubling the leaf count costs a factor tending to sixteen in optimal row size.

**Proof.** A program on one arm starts with a single transition. With one remaining edge its column space is \(K\mathcal T_1=\mathcal T_1\). With \(b\) remaining edges it is
\[
           U_b=K\,\operatorname{span}(U_{b-1}U_{b-1})
                                     =\mathcal T_{2^{b-1}},
\]
since box frequencies add and every heat multiplier is nonzero. For \(h\ge3\), the four subtrees starting at the children of the root thus give a quartet with box radius \(m=2^{h-2}\) on each of its arms. In particular the conditional spaces, not just their dimensions, are precisely the ones used in §§6–8. The quartet lower bounds apply without other information.

Both earlier upper constructions transport every mode through \(m\) exactly on each increment grid. Induction from the leaves therefore gives the exact conditional columns through that level, including in each separate mixture class of §7. The last pair propagation and root averaging use exactly (TR8), or the whole box of radius \(2m\) on the single grid. Substitution in (TR10) gives (TR13), and the site count is \(N(2m)\). Packing and the single-grid size yield the jump statement. \(\square\)

The comparison here uses only letters at the final level, including summed letters as blanks. It also allows every pruned unobserved binary tree obtained by deleting subtrees, with observations remaining at the surviving terminal level. If earlier termination with an actual observation is additionally allowed, the same upper bounds work by induction since the terminal box of radius one fits any remaining budget.

### 9.1. Bounding total terminal count instead of depth

Allow all trivalent trees with at most \(L\) terminal readings and arbitrary positive integer edge lengths. Internal vertices are unobserved, and vertices of degree two may be suppressed by adding times. With the same alphabet, the least total number of sites for every sufficiently large even \(L\) is exactly \((L+1)^d\). For odd \(L\) the lower bound \(L^d\) and the same upper bound apply. One lower refinement for odd \(L\) is below.

Indeed a branch with \(j\) terminal readings produces frequencies through \(j\), and spans this box already on any one binary shape with \(j\) leaves by the same induction. Two such branches with \(j=\lfloor L/2\rfloor\) give the rank lower bound \(N(j)\) by a Gram test. Conversely choose the single grid of side \(L+1\) and retain heat multipliers through \(\lfloor L/2\rfloor\) by Fourier truncation. For large \(L\) this is a positive stochastic step. Place the root at a tree vertex whose outgoing components each contain at most \(L/2\) leaves: moving toward any heavier component terminates at such a vertex. Root relocation is legitimate for this reversible upper construction and the reference. The conditional recursion is exact on every outward subtree. At the root the total product has frequencies at most \(L\), so grid averaging integrates it exactly, including the odd case. This proves the assertions.

For \(L=2m+1\), one obtains the additional lower bound
\[
                         (2m+1)^d+(2m+1)^{d-1}.
\]
In fact the two-branch test embeds the box \(\mathcal T_m\) by an isometry \(J\) into the site space. For the character \(e\) of frequency \((1,0,\dots,0)\), let \(D\) be diagonal multiplication by its image \(Je\), obtained by a single terminal reading with scalar correction for the one-step heat. From a trivalent root with \(m,m,1\) leaves in the three branches we have \(J^*DJ=T\), the forward shift truncated to the box. On the face with first frequency \(m\), \(T\) is zero and \(T^*\) is isometric. For \(v\) in this face, using normality of the diagonal operator,
\[
     \|(I-JJ^*)DJv\|^2
       =\|(I-JJ^*)D^*Jv\|^2+\|T^*v\|^2-\|Tv\|^2
       \ge\|v\|^2 .
\]
The orthogonal complement must accommodate the full face. This proves the refinement and also exact site count \(L+1\) in dimension one for odd \(L\). No factorization of a competitor's alphabet probabilities into independent coordinate probabilities has been assumed.

## 10. One explicit analytic scalar with maximal growth on every tree

There is a sharp opposite extreme to the polynomial Fourier windows. On the ordinary circle take
\[
       N_j=2^{3^j}\quad(j\ge1),\qquad
       F(x)=\tfrac12+\tfrac18\left(\cos x+\tfrac1{100}\sin 2x+
                         \sum_{j\ge1} e^{-N_j^2}\cos(N_jx)\right).
                                                                    \tag{TR14}
\]
This is a strictly interior binary plus probability, entire as a periodic function. The upper tail is arbitrarily small in the first two derivative bounds already with the displayed starting index. In particular the scalar has precisely two critical points, by the fixed signs of the leading sine away from neighborhoods of its zeros and of the leading second derivative on those neighborhoods. The first harmonic forces a preserving isometry to have zero translation, and \(\sin 2x\) excludes reflection. The gradient algebra therefore separates the circle by local analytic continuation in a regular scalar coordinate, as in [BH, §2.2](branches.md). Thus the ordinary smooth realization is cyclic. No frequency in the sensor depends on the tick.

**Theorem TF.** Consider arbitrary finite rooted trees with strictly positive real edge lengths, any subset of vertices marked with \(F\), and no other observations. Conditional on the root point, a marked vertex contributes \(F\) evaluated there, and independent heat transitions run along the outgoing edges. Prune unmarked terminal subtrees and suppress unmarked unary vertices, adding edge lengths and retaining the designated root. Up to rooted marked length-preserving isomorphism the conditional columns of the resulting distinct trees are linearly independent, simultaneously for all such finite lists. Include also the empty column \(1\). In particular the nonempty columns whose root is unmarked with one outgoing edge are algebraically independent over the reals. These are exact identities of functions on a single one-dimensional circle.

**Proof.** For a tree with \(k\) marked vertices enumerate them and form the symmetric matrix \(Q\) whose \(ij\) entry is the common length of their two paths from the root. In particular \(Q_{ii}\) is the depth of mark \(i\). This matrix up to simultaneous permutation determines the tree. Indeed take the \(k\) path intervals with these lengths and identify their initial segments up to every prescribed common length. This is precisely the reduced metric tree with the marks at the ends of the represented intervals, including any mark lying on the way to another. A mark at the root has length zero.

If the chosen Fourier frequencies at the \(k\) marks are \(n_i\), their contribution to the frequency \(\sum_i n_i\) of the output has the product of their Fourier coefficients times
\[
       \exp\left(-\sum_e t_e\Big(\sum_{i\ {\rm below}\ e}n_i\Big)^2\right)
                       =\exp(-n^\top Qn).
\]
This follows by multiplication and the ordinary unit-circle heat multipliers. All expansions are absolutely convergent.

Suppose there is a finite nontrivial linear relation, and take the largest mark count \(k>0\) with nonzero coefficient. For all sufficiently large \(a\), inspect the output frequency \(N_{a+1}+\cdots+N_{a+k}\). It cannot be made with fewer than \(k\) allowed input frequencies, and with \(k\) it requires those very \(k\) positive terms, once each. Indeed any largest discrepant index from this block or above has frequency exceeding \(2k\) times the preceding frequency, so a different net multiplicity there is impossible. The required net multiplicities already use up all \(k\) available positions. The argument permits the negative frequencies, zero, and the two low harmonics in (TR14).

Divide by the common nonzero product of high coefficients. The remaining expression is a linear combination of sums over permutations of
\(\exp(-n(a)^\top Qn(a))\) with \(n(a)_i=N_{a+i}\). Distinct real quadratic forms have strictly ordered evaluations with differences tending in absolute value to infinity. Indeed the monomials for unordered pairs have the distinct growth rates
\[
                N_{a+i}N_{a+j}=2^{(3^i+3^j)3^a},
\]
by uniqueness in base three. In a nonzero difference the largest growth rate with nonzero coefficient dominates. Distinct trees give disjoint sets of permuted forms. The eventually smallest quadratic value therefore belongs to a single tree, with a positive integer multiplicity for its repeated permutations. Divide by its exponential and send \(a\) to infinity. The coefficient of that tree would have to vanish, a contradiction. The empty column alone cannot satisfy a nontrivial relation. This proves independence. A product of unmarked single-arm columns is the tree obtained by identifying the roots. The decomposition into arms is unique up to permutation, so different monomials give distinct reduced trees. This proves the algebraic assertion. \(\square\)

### 10.1. Consequences for row growth

For \(m\) successive readings at one tick, blank or plus, all \(2^m\) subsets of positions give distinct marked chains even after terminal blanks are discarded. Thus \(w_m=2^m\), the maximum possible for a binary alphabet. Already (TR2) implies \(D_{\max}\ge 2^m/C_\tau\) for a quartet with these arms.

For a branch that splits as a full binary subtree with terminal observations at depth \(b\) counted from its parent, put
\[
                 n_1=2,\qquad n_{b+1}=n_b(n_b+1)/2 .
\]
The branch has exactly \(n_b\) independent columns. At each split the two child decorations form an unordered pair. A missing child is recovered as the unique empty decoration when re-expanding the pruned tree into its full depth, because the common tick and all remaining edge lengths specify the missing unary levels. Alternatively the single-arm algebraic independence above gives exactly the symmetric square dimension before the injective heat step. No binary model can exceed this recursion. Moreover
\[
                     \log n_b=\Theta(2^b),
\]
since \(n_2>2\) and \(\log(n_{b+1}/2)\ge2\log(n_b/2)\). For a complete observed tree of height \(h\ge3\), (TR2) gives \(D_{\max}\ge n_{h-2}/C_\tau\). The total site count is at least \(n_{h-1}\) by the branch Gram test. Both lower bounds grow doubly exponentially in the true branching depth, on a cyclic analytic one-dimensional reference and at every fixed positive tick.

## 11. A universal finite upper construction by compressing the half-step

There is a matching growth scale for the binary-depth lower bound, even with no spectral locality in the observation. Use any closed ordinary smooth heat source, fixed positive tick and finite continuous probability alphabet.

**Theorem TU.** Let \(V\subset C(M)\) be a finite real space containing the constant, of dimension \(m\). One can reproduce the action of \(K\) on all functions of \(V\) at a finite set of sites with a positive, reversible, positive semidefinite stochastic matrix having stationary site probabilities that also integrate any specified additional \(l\)-dimensional space exactly. The total number of sites is at most
\[
                      (m+b_\tau)m+l+1                           \tag{TR15}
\]
for \(b_\tau\) the size of a sufficiently large fixed low spectral set, independently of \(V\). The resulting chain can instead be made directed with at most \(3m\) outgoing neighbors per site, allowing more sites. Exact reproduction means the transition applied to the sampled vector of \(v\) gives the sampled vector of \(Kv\). No geometric dictionary is required for choosing a candidate comparison.

**Proof.** Choose once a finite spectral projection \(\Pi_0\) onto sufficiently many low eigenfunctions that
\[
     \sup_x\|(1-\Pi_0)k_{\tau/2}(x,\cdot)\|_2^2
                        <\tfrac12\min_{x,y} k_\tau(x,y).
\]
Such a projection exists by compactness of the half-kernel section family in \(L^2\) and strict positivity. Enlarge its range by \(K^{1/2}V\), using orthogonal projection \(\Pi\) onto the sum. Then
\[
                      T=K^{1/2}\Pi K^{1/2}
\]
has rank at most \(m+\operatorname{rank}\Pi_0\), is self-adjoint and positive semidefinite, and agrees with \(K\) on \(V\). Its continuous kernel differs from \(k_\tau\) by the inner product of the two residual half-kernel sections, hence is strictly positive **uniformly over all choices of \(V\)**. This argument needs no estimate for the sup norms of a basis of \(V\).

Write its kernel as \(\sum_{i=1}^{m'} a_i(x)a_i(y)\) using an orthonormal basis of the projected space and half-step smoothing. Use a positive probability cubature exact on all \(a_i v\), \(v\in V\), and on the requested additional space. Such a cubature on at most \(m'm+l+1\) points follows by ordinary convex hull reduction of the compact evaluation image. If the points and weights are \(x_j,p_j\), use
\[
                           T_{ij}=T(x_i,x_j)p_j.
\]
This gives the announced action by exactness, including the unit. Kernel symmetry and the Gram form prove stationarity, reversibility and positive semidefiniteness.

For the directed version, decompose each row \(i\) into a finite convex combination \(\sum_c t_{ic}Q_{ic}\) of probability rows with the same \(V\)-moments and at most \(m\) positive entries. This follows by taking extreme points of the finite probability polytope with these equality constraints including the unit. To keep stationarity, first allocate mass \(p_i t_{ic}\) to type \((i,c)\). Split every positive type mass into equal submasses between \(\epsilon\) and \(2\epsilon\), taking \(\epsilon\) smaller than every positive type mass. This is possible by splitting a mass \(a\) into \(\lfloor a/\epsilon\rfloor\) equal parts. Each new site uses its type's row \(Q_{ic}\) toward the original locations.

The required destination subsite masses at each location \(j\) total \(p_j\), exactly the total offered to it by all source subsites. Partition an interval of length \(p_j\) first by incoming offers, then independently by the required destination submasses. Send the lengths of the intersections as stationary flows. Every offer has length at most \(2\epsilon\) and so crosses at most three destination cells in positive length. Thus every source subsite has at most \(3m\) successors. Dividing flows by the source masses gives a stationary chain with unchanged \(V\)-action, since all the destination subsites at a location use the same sampled values. This proves TU. \(\square\)

### 11.1. Two finite protocols

For ordinary arms of depth at most \(m\) with one reading per transition, take \(V\) to contain \(1\), the span of \(F_i W_{m-1}\), and the products \(W_mW_m\). As the additional cubature space take the span of products of pairs from \(K(W_mW_m)\). The arm recursion and the last two child transitions are then exact, followed by exact root integration. In particular \(O(w_m^2)\) successors and \(O(w_m^4)\) total sites in the respective directed and reversible upper constructions suffice. If the measured columns have bounded product growth \(\dim\operatorname{span}(W_mW_m)=O(w_m)\), the directed row bound is \(O(w_m)\), matching (TR2) in order. Its site count need not be that of the reversible construction.

For a binary tree of exact height \(h\) with only terminal observations, form the conditional spaces \(U_b\) as in §9 with the given alphabet. Use \(V\) spanned by the letters and all \(U_b U_b\) through \(b=h-2\), including the unit. The additional cubature needs \(U_{h-1}U_{h-1}\). Indeed these are exactly the functions applied to the transition at every subtree and the integrands at the root. The maximal binary numbers of §10.1 bound \(\dim V\) by \(O(n_{h-1})\) and the last product dimension by \(O(n_h)\). Therefore both the total site count and the maximum row size can always be achieved with \(\exp(O(2^h))\) resources, even for a positive reversible step. Combined with TF, the worst-case growth is exactly
\[
                 \log D_{\min}(h)=\Theta(2^h),\qquad
                 \log |S|_{\min}(h)=\Theta(2^h).
\]
The explicit analytic circle (TR14) attains this scale at every fixed positive tick. In contrast, the finite Fourier examples in TB have logarithms of order \(h\). The ordinary-arm version for (TR14) gives \(\log D_{\min}(m)=\Theta(m)\) by (TR2) and TU. These comparisons distinguish actual finite-depth realizability from agreement with one fixed chain for all depths.

## 12. Even a single nonconstant observable forces exponential degree in branching depth

The lower extreme in exponential order does not depend on a Fourier hypothesis. Let \(U_b\) denote the arm spaces for exact binary depth \(b\) as before, with terminal observations only. Write \(a=\dim\operatorname{span}\{F_i\}\), including the blank. For every compact connected ordinary heat manifold and continuous tuple,
\[
                       \dim U_b\ge1+2^{b-1}(a-1).                \tag{TR16}
\]
In particular the minimum row size in the sense of maximal outdegree for the full tree of height \(h\ge3\) is at least
\((1+2^{h-3}(a-1))/C_\tau\).
When \(a>1\) this is exponential. The exponential order \(2^h\) is attained already with cyclic analytic data by the one-dimensional case of TB. For a single nonconstant binary alphabet it is attained in order also by any separating-gradient trigonometric scalar of fixed degree on that circle: its columns have Fourier radius at most that degree times the number of leaves, so the positive single-grid construction uses \(O(2^h)\) sites.

**Proof.** Each \(U_b\) consists of heat images at the given positive time, so §3 excludes vanishing on an open set for any nonzero member. The formal Taylor map is injective on this finite-dimensional space at some point. Indeed choose a basis of size \(k\) and consider all derivative rows of its coordinate expressions on a patch, including the value row. At a point where their rank is maximal, take independent rows spanning that rank and put them into a matrix \(J\). On a smaller ball they remain independent, so \(\partial_i J=A_i J\) with smooth matrices \(A_i\), because the new rows are also derivative rows and a fixed minor is invertible. If the rank were below \(k\), a nonzero vector in the kernel of \(J\) at the center would stay in its kernel throughout the ball by the linear ODE along radial lines. It would also annihilate the value row there, a contradiction.

Choose a degree-compatible monomial order in these local coordinates, using the lowest term of each nonzero formal series. On \(U_b\) choose an echelon basis with distinct first exponents \(a_1<\cdots<a_k\). Such a basis uses only finitely many jet rows by injectivity and finite dimension. The products with first exponents
\[
         a_1+a_1,\ a_1+a_2,\ldots,a_1+a_k,\
                       a_2+a_k,\ldots,a_k+a_k
\]
are independent by the strict ordering. Hence \(\dim U_{b+1}\ge2\dim U_b-1\) by the injectivity of the heat step applied to these products. Since \(\dim U_1=a\), this proves (TR16).

## 13. Counting actual readings while allowing arbitrary blank waits

The earlier quartet may have long records on its four arms. A separate criterion addresses arbitrarily placed **single readings**, one per terminal leaf. Edges have arbitrary positive integer lengths in the fixed tick, and internal branch nodes have valence at most three. Shorter tests and marginals are included.

Let \(E_j\) be the closed span of conditional columns of single arms carrying at most \(j\) terminal readings, including the blank and allowing any number of successive blanks on the initial edge. Internal binary splits are allowed inside each arm. If \(E_1,\ldots,E_{j-1}\) are finite-dimensional, \(E_j\) is obtained by taking the closed span of all positive heat powers of the original letters and of products \(uv\) with \(u\in E_a,\ v\in E_b,\ a+b\le j,\ a,b\ge1\). Indeed every split has that form, and finite spans are closed. At the first stage include just the letters. At every finite stage the span is a finite spectral space reducing \(K\), by invariance, self-adjointness and the discrete positive heat spectrum. Thus this recursion can be performed through the first infinite space by spectral projections.

**Exact criterion.** Fix \(L\ge2\) and put \(j=\lfloor L/2\rfloor\).
A finite-state stationary realization of all these tree tests through \(L\) readings exists if and only if \(\dim E_j<\infty\). When it exists, one may use a positive reversible step. Furthermore, if \(a\) is the first index with infinite-dimensional \(E_a\), then

* the first obstruction to **finite site count** is exactly \(2a\) readings,
* a **bounded-degree** realization is impossible by \(4a\) readings, even in the directed class,
* conversely, if no such index exists, every fixed reading bound admits a finite-state realization, with the model allowed to depend on that bound.

**Proof.** Two arms through \(j\) readings each give the Gram matrix of \(E_j\), so finite sites require finite dimension. Conversely root each smooth connecting tree at a vertex so all outward components have at most \(j\) leaves, using the centroid argument of §9.1. At the two-leaf case insert a midpoint if there is a wait of at least two ticks, and for a single step just compute the two-letter correlation directly. On all outward subtrees the conditional columns belong to \(E_j\). At a binary split producing such a column, the product before the wait also belongs to \(E_j\), since its one-step heat is in this reducing space and heat is injective. The same holds for the raw letters.

Use TU with \(V=E_j\), integrating additionally all products of at most three members of \(E_j\). Because \(K V\subset V\), the sampled step is exact also at every power on \(V\). This gives every subtree recursion and root integral, with root relocation valid for both reversible models. If the original rooted data include a bivalent root, a test with two short arms is still covered by these computations. At the first infinite \(E_a\), place four arbitrary finite lists of independent such columns on the balanced quartet. The proof of (TR2) used only conditional independence, so the maximal degree must be unbounded. These conclusions prove the criterion.

Equivalently, the absence of a finite-reading obstruction for the entire hierarchy means that the algebraic closure of the observed functions under products, sums and **individual heat spectral projections** contains only functions of finite spectral support. Indeed if each finite stage is finite, their increasing union is stable by those operations. Conversely each finite generating product then has finite spectral support, so each inductive stage stays finite. Testing this statement does not require including a hidden observation at an internal node.

## 14. A sharp obstruction with four actual bits on a cyclic analytic circle

Here the minimum number of **actual terminal observations** giving a bounded-degree obstruction is exactly four. The cheaper model through order three is a reversible chain on a one-dimensional uniformly separated set with jumps bounded by a single fixed constant. Only blank waits vary, and the example works for any given positive tick.

Let \(f\) be a nonzero bounded real smooth function with infinitely many occupied eigenvalues, and suppose a measure-preserving isometry sends \(f\) to \(-f\). Then its mean is zero. Take a binary probability \(1/2+\epsilon f\) for sufficiently small positive \(\epsilon\). For terminal tests through order three every centered odd moment vanishes by the isometry. Thus one needs only the correlations
\[
      \langle f,K^j f\rangle
          =\|f\|_2^2\int s^j\,d\nu(s),\qquad j\ge0 ,
\]
where \(\nu\) is the spectral probability of \(f\) for \(K\). Its support is infinite in \([0,\rho]\) for some \(\rho<1\), by the positive spectral gap. A single chain matches this entire list and the sign symmetry.

Take the orthonormal polynomials of \(\nu\) with positive leading coefficients, starting at \(1\). Their span is dense by compact polynomial approximation. Multiplication by \(s\) has a symmetric tridiagonal matrix \(T\) in this basis by orthogonality. Diagonal entries are nonnegative, and the adjacent entries are strictly positive by the leading coefficients. The operator norm is at most \(\rho\). Set
\[
       b=(I-T)^{-1}\mathbf e_0,\qquad \alpha=b/\|b\|_2,\qquad
       A_{ij}=T_{ij}\alpha_j/\alpha_i,\qquad
       B=A+\operatorname{diag}(1-A\mathbf1).
\]
The Neumann series gives \(b_i>0\) everywhere. The matrix \(A\) is substochastic, with positive deficit only at \(i=0\), and \(B\) is stochastic. Both are reversible for the probability \(\alpha_i^2\).

On sites \((i,\sigma)\), \(i\ge0,\ \sigma=\pm1\), use probability \(\alpha_i^2/2\) and
\[
   P((i,\sigma),(j,\omega))=\tfrac12(B_{ij}+\sigma\omega A_{ij}),
       \qquad
   f_{\rm site}(i,\sigma)=
                      \frac{\|f\|_2}{\alpha_0}\sigma\mathbf1_{\{i=0\}}.
\]
This is a reversible stochastic step. Each positive integer level moves within its sign and can only stay or move to a neighboring level. At zero an additional sign change is possible. Numbering the two half-lines by the nonnegative and the negative integers respectively puts every nonzero move at distance one. The chain is irreducible, and its stationary tails are exponential since the Neumann series reaching level \(i\) starts with power \(i\) and \(\|T\|\le\rho\).

The odd sector has action \(A\), unitarily identified with \(T\) by multiplication by \(\alpha\). Consequently the correlations of \(f_{\rm site}\) give exactly the prescribed moments. The global flip is a symmetry sending it to its negative. Choose \(\epsilon\) small enough for both sets of likelihoods to be strictly positive. By rerooting and integrating the omitted factors, every tree with at most three terminal bits agrees at every schedule of positive integer waits. In contrast \(\dim E_1=\infty\), so §13 forbids a bounded-degree model with four bits. Quantitatively the first \(m\) positive waits on a single bit plus the blank give \(m+1\) independent columns, by the infinitely many distinct multipliers and polynomial uniqueness. Thus already those settings force \(D_{\max}\ge(m+1)/C_\tau\).

An explicit cyclic analytic source is
\[
         f(x)=\cos x+\tfrac1{100}\sin(3x)
                        +\sum_{j\ge1}e^{-N_j^2}\cos(N_jx),
                                \qquad N_j=3^{3^j} .
\]
Translation by \(\pi\) reverses its sign. The first harmonic precludes nonidentity preserving translations and forces the only possible preserving reflection to be \(x\mapsto-x\), excluded by the third harmonic. There are exactly two critical points, using the derivative and second derivative bounds as for (TR14). The same analytic gradient argument gives cyclicity. All lacunary coding in §10 works with this odd sequence as well. Thus one may use the **same** analytic circle to exhibit the sharp four-bit obstruction with unbounded waits and the maximal nested branching growth with unit edges. For a prescribed tick, choose the contrast after the spectral construction. For all ticks bounded below by a given positive number, a common sufficiently small contrast works since \(\alpha_0\ge1-\rho\). The tridiagonal realization itself may depend on the tick.

For comparison, every single real probability \(F\) on a compact heat model admits the two-reading tests at every integer wait by a bounded-degree reversible chain at a fixed tick, without sign symmetry or a small contrast assumption. For \(0<m=\int F\) put \(q=\int F^2\), take the spectral probability of \(F/\sqrt q\), and form its Jacobi matrix as above, now including its atom at \(1\) of mass \(m^2/q\). The nonnegative tridiagonal matrix has a positive unit eigenvector \(\alpha\) at one with \(\alpha_0=m/\sqrt q\), by the eigenvector for that atom and positivity on the connected tridiagonal graph. Indeed taking the entrywise absolute value does not decrease the maximal Rayleigh quotient and a nonnegative eigenvector at the top cannot vanish at one index. Use its stochastic transform \(P_{ij}=T_{ij}\alpha_j/\alpha_i\), stationary probability \(\alpha_i^2\), and site likelihood \((q/m)\mathbf1_{\{i=0\}}\), which is in \([0,1]\). Its mean is \(m\) and the two-time moments are precisely those of \(F\). Finite spectral support gives a finite Jacobi matrix, and the zero mark is immediate.

### 14.1. Two sites per component suffice when irreducibility is dropped

The two-reading universal construction even has maximum row size two if one allows disconnected chains. Write \(m=\int F\in(0,1)\), \(v=\operatorname{var}F>0\), and choose a component by the spectral probability of the centered mark normalized by \(\sqrt v\). In the component of multiplier \(\lambda\), use a Bernoulli-\(m\) variable \(\xi\) and transition \(\lambda I+(1-\lambda)\mathbf 1\otimes\mathbb P_m\), where the second term uses independent refreshing from that Bernoulli probability. The site likelihood
\[
                       m+\sqrt{v/(m(1-m))}\,(\xi-m)
\]
lies in \([0,1]\) and gives the right mean and lag covariances by mixing the multipliers. The same construction with \(\lambda=e^{-tE}\) works at all positive times with one common placement indexed by energy \(E\). For the sign-symmetric example with \(m=1/2\), every centered triple is again zero, giving all terminal trees through three bits as well. Each component can occupy two adjacent sites along the integer line.

A stationary countable deterministic step cannot give even the two-time laws of a nonconstant mark. Its positive-mass states lie on finite cycles by recurrence. Along factorial return times every fixed state returns exactly eventually, and bounded convergence makes the limiting covariance the variance of the site likelihood, whereas smooth heat is mixing. The one-tick centered covariance on the smooth side is strictly positive, excluding zero variance. Thus the maximum outdegree two is sharp through order three for the sign-symmetric example in the disconnected class.

## 15. Three literal readings at every positive time, without a sign symmetry

The sharp four-bit failure also has nonsymmetric examples. Here the model even has a common **continuous-time reversible semigroup with at most ten reachable sites from any start**, for all real positive gaps. It is a disconnected mixture, and its claim concerns up to three terminal readings, in contrast to arbitrarily long records on each of three arms in [BS](branches.md).

Let the smooth source be any fixed flat torus of positive dimension. Use any finite family of real smooth functions as centered probes after subtracting their means. Take a probability alphabet by a sufficiently small positive common contrast about interior constant probabilities, assuming the centered probes sum to zero. A countable mixture of chains of at most ten states, placed in one separated coordinate at bounded jumps, matches all tests with at most three terminal readings at arbitrary positive times. If one probe has infinite spectral support then §13 excludes every bounded-degree model with four such readings already on a single clock and its integer multiples.

### 15.1. A ten-state packet with arbitrary specified energies

For three positive energies \(\lambda_i\), \(i=1,2,3\), put \(\Lambda=\max_i\lambda_i\). Use a center of four sign states \((R,S)\in\{\pm1\}^2\), with the three characters \(r_1=R,\ r_2=S,\ r_3=RS\). Arm \(i\) has two states carrying sign \(\sigma\). In this paragraph arms are internal states of the auxiliary finite chain. From each center state jump at rate \(\Lambda\) to the matching sign in each of the three arms. From arm \(i\) return at total rate \(\lambda_i\) to the two matching center states with equal probabilities, and flip the arm sign at rate
\[
                  \lambda_i/(2u_i),\qquad u_i=3-\lambda_i/\Lambda .
\]
The stationary masses of center and arms are respectively \(1/D\) and \((\Lambda/\lambda_i)/D\), distributed uniformly within each, where \(D=1+\sum_i\Lambda/\lambda_i\). Edge balance proves reversibility.

Define \(v_i\) to be \(p_i r_i\) at the center, \(p_i u_i\sigma\) at arm \(i\), and zero on the other arms, with
\[
                   p_i=\sqrt{\frac{D}{1+u_i^2\Lambda/\lambda_i}} .
\]
These are centered orthonormal eigenfunctions of energies \(\lambda_i\). At the center the generator gives \(\Lambda(u_i-3)p_i r_i\). At the matching arm the return contributes \(\lambda_i(1-u_i)p_i\sigma\) and the flip contributes \(-\lambda_i p_i\sigma\). At all other arms averaging the two matching returns gives zero. All third moments vanish except permutations of the three different slots, with common value
\[
                  \kappa=p_1 p_2 p_3/D>0.
\]
This follows from the sign symmetries and the supports. When the second largest energy is at least a fixed positive fraction of \(\Lambda\), \(\kappa\) is bounded below by a positive constant. Indeed at most one of the three ratios \(\Lambda/\lambda_i\) is large and its square-root growth cancels between numerator and denominator. The smallest-energy slot is then uniformly bounded, and the other sup norms grow at most as a constant times \(\sqrt{\Lambda/\min_i\lambda_i}\).

### 15.2. Assembling the finite components

Take the ordinary real orthonormal Fourier basis \(1,\phi_i\), ordering nonconstant labels by increasing root energy \(r_i=\sqrt{\lambda_i}\). Each \(\phi_i\) is a single sine or cosine. For a nonzero triple \(T_{ijk}=\int\phi_i\phi_j\phi_k\) with \(r_i\le r_j\le r_k\), a choice of signed frequency vectors sums to zero. In particular \(r_j\ge r_k/2\), and fixing any two indices leaves only a bounded number of choices for the third. This works in every flat metric by its frequency norm.

For each unordered nonzero triple take its own ten-state packet using the three energies, even if some repeat. Put
\[
       e=\epsilon (1+r_i)^{-d-2},\qquad
       h=(1+r_j)^{-d-2},\qquad
       t=\frac{T_{ijk}}{m\kappa},
\]
where \(d\) is torus dimension and \(m\) is the product of factorials of the repeated basis indices. Give the packet probability \(e^3 h\). Assign functions \(C\) on the packet by the coordinates of the vector
\[
              \frac{t}{e}v_1\mathbf e_i+
              \frac1{e\sqrt h}v_2\mathbf e_j+
              \frac1{e\sqrt h}v_3\mathbf e_k .
\]
The three occurrences add at repeated indices. Conditional on the packet the term in each coordinate is an eigenfunction of that coordinate's specified energy. The weighted cubic expectation gives exactly the requested triple with its permutations, because the packet third tensor is zero except on the three different slots. Its covariance is diagonal and the three variance costs are \(t^2eh,e,e\), respectively. The \(t\)'s are uniformly bounded by §15.1. For any fixed first slot the sum of \(h\) over middle labels converges by lattice counting and a bounded number of final choices. For either other slot sum \(e\) over the first label. Consequently the total cost per index is \(O(\epsilon)\), and the packet probabilities sum to \(O(\epsilon^3)\).

Choose \(\epsilon\) small, leaving positive remaining variances and probability. For each coordinate fill its variance by an independent two-state component with symmetric flip rate \(\lambda_i/2\), and signs of magnitude \(A(1+r_i)^{d+1}\) for sufficiently large \(A\). Give this component probability equal to the missing variance divided by the squared magnitude. Put leftover mass at a singleton carrying zero. This yields uniformly polynomial bounds in \(1+r_i\) on the functions \(C_i\), using the smallest-slot and high-slot estimates in §15.1. We now have centered unit eigenfunctions on the disjoint chain, with the covariance and third moments of the original Fourier basis.

Smooth centered probes have rapidly decreasing Fourier coefficients. Substitute \(C_i\) for \(\phi_i\) in each probe and retain the same constants. The resulting site series converge uniformly by those polynomial bounds, so a sufficiently small common contrast gives valid strictly positive probabilities on both spaces. Conditional means after each time multiply the same coordinates by the same heat factors. Up to three arms with one reading each therefore agree, and rerooting a connecting tree preserves equality by reversibility. Each component fits in ten consecutive locations on one separated integer line with a common jump cap. All continuous-time chains are nonexplosive since a sample remains in its finite component. This proves the assertion.

For a cyclic analytic circle example with nonzero centered cubic signal replace the second harmonic in (TR14) by a small nonzero multiple of \(\cos(2x+\pi/4)\). Keep the nonconstant part of (TR14) with this change and scale to small positive contrast. The leading two harmonics now supply a nonzero cubic integral via \(1+1=2\), and no new triple uses the lacunary tail. The symmetry exclusion and maximal independence proof still apply. Thus the sharp three-versus-four terminal threshold here does not depend on the odd-moment vanishing of §14.
