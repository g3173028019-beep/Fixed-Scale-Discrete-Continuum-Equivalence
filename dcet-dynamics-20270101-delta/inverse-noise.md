# What an arbitrary bi-Lipschitz change leaves on an unmarked forecast fiber

There is no unrestricted inverse, even for strictly positive analytic hidden transition kernels and even if **all** exact forecast fibers are given with their projected law and conditional probabilities. On the positive side, one typical bare metric fiber can determine a whole stationary law in an infinite-dimensional family of binary forecasts. The new invariant is a pressure of covering-number increments measured along the log resolution axis. It does not require resolving individual branch diameters. Section N5 gives a second obstruction with positive-semidefinite hidden steps. In the original equal-step weak cosine model, N7 permits large errors below half the shortest visible split gap on nonresonant windows, and N8 gives annular statistics with no distortion bound.

## N1. A general isometric obstruction with positive-dimensional fibers

Use newest-first one-sided histories \(z\in\{\pm1\}^{\mathbb N_0}\), deletion \(\sigma\), and a stationary sign-symmetric law \(\nu\), with a continuous positive forecast \(Q(z)\) for prepending a plus. Set
\[
        (Jz)_i=(-1)^{i+1}z_i,\qquad \nu'=J_*\nu .
\]
Since \(\sigma J=-J\sigma\), sign symmetry makes \(\nu'\) stationary and sign symmetric. Its forecast satisfies
\[
                            Q'(Jz)=Q(z).
\]
Indeed encode the full word including the new symbol by \(-J\), which has the same output law as \(J\). Its first symbol is unchanged and its tail is transformed by \(J\). Thus \(J\) maps **every** level \(Q^{-1}(y)\) onto \((Q')^{-1}(y)\). It is an isometry both for equal-step distance \(e^{-a|z\wedge z'|}\) and for the stationary rank ultrametrics \(\nu[z\wedge z']^a\) and \(\nu'[Jz\wedge Jz']^a\), for all \(a>0\). This follows because whole cylinders are carried to cylinders of the same length and probability. The forecast marginal agrees, and the actual posterior probabilities at almost every level are transported as well by uniqueness of disintegration.

If the original lag-one correlation is nonzero, the laws differ even after any global sign convention, since their lag-one correlations are opposite. Even as one-sided topological systems equipped with their stationary laws they cannot be conjugate, by the binary one-sided automorphism argument of [January I3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md). The alternating map does not commute with deletion.

**The weak cosine model with one modified step.** Let the original hidden chain have the circle heat transition \(K\) of multiplier \(b\), stationary uniform measure, and emission probabilities \((1\pm\epsilon\sqrt2\cos x)/2\). Let \(R\) be translation by a half-turn. The model with hidden step \(KR\) and the same emission realizes the transformed sign law: apply alternating half-turns to the original stationary hidden trajectory, using commutation of \(K\) and \(R\). Both kernels are strictly positive, analytic, reversible, compact and injective. The sign laws have lag-one correlations \(\pm\epsilon^2 b\), by the cosine eigenvalue. At parameters with \(h_\nu>\chi_\nu\) in the weak positive-pressure window, [FC8–FC9](fixed-chart.md) and [UM](unmarked.md) give positive-dimensional typical ordinary forecast fibers in the indicated metrics. The scalar forecast is the original cosine reading up to an affine change. Thus this example does not rely on singleton fibers or loss of the observed value. The example lifts to a four-torus by adding independent unobserved heat coordinates.

The change of operator is material. The half-turn makes the odd Fourier eigenvalues of \(KR\) negative. Thus this is an obstruction **among positive transition densities**, not a pair of positive-spectrum heat operators satisfying the original strict clock hypothesis. Rank and equal-length metric inverses within the original weak cosine family are consistent with it.

## N2. Binary forecasts with an unobserved block partition

Fix an integer \(L\ge2\), a partition of all \(L\)-letter binary words into nonempty classes indexed by a finite set \(\mathcal A\), with class cardinalities \(d_u\) not all one. Write \(A_i(z)\) for the class of positions \(Li,\ldots,Li+L-1\). On the space of all binary histories take the forecast
\[
                    Q(z)=G(A_0(z),A_1(z),\ldots),               \tag{N1}
\]
where \(G\) is injective, Hölder and takes values in a compact subset of \((0,1)\). This is an ordinary time-homogeneous one-symbol rule. At each new prediction the blocks start again at the newest position; there is no external phase variable. The unique positive Hölder \(g\)-measure is mixing and full support by the normalized transfer gap. Its log potential is
\[
 \psi(z)=\log p_{z_0}(\sigma z),\qquad
                 p_+(w)=Q(w),\quad p_-(w)=1-Q(w).
\]
Give only one typical exact forecast fiber as a metric space, up to arbitrary bi-Lipschitz equivalence of the equal-step metric \(e^{-a|z\wedge z'|}\) for unknown \(a>0\). Here typical means with respect to the law of the actual forecast. Neither its numerical value, the ambient addresses, the posterior nor the class sequence is given.

**Theorem N.** For the fixed block rule, this observation recovers \(a\) and the whole function
\[
                u\longmapsto P_{\sigma^L}
                 (S_L\psi+u\log d_{A_0}) ,\qquad u\in\mathbb R,   \tag{N2}
\]
where \(S_L\) denotes the \(L\)-step sum, and block pressure uses the full shift on \(2^L\) words. The same holds on any nonempty relatively open subset of the typical fiber. In particular, there are such binary families with an arbitrarily large finite number of real parameters where this pressure, and therefore the **metric alone**, determines every parameter and the full stationary sign law, as shown in N3. No bound on the bi-Lipschitz constant is used.

**Proof.** For a fixed level in the image, injectivity of \(G\) means that its fiber consists exactly of the independent *choices of words* in each prescribed class. This is a set product, with no assertion that choices are independent under the posterior. Denote by \(N_E(t)\) the least number of sets of diameter at most \(e^{-t}\) covering the observed set. In the original metric
\[
                  \log N_E(aLn)=\sum_{i<n}\log d_{A_i}.          \tag{N3}
\]
Indeed exactly the occupied length-\(Ln\) prefixes are needed. An arbitrary bi-Lipschitz change moves \(t\) by at most a constant in either direction in the two covering inequalities. Changing a depth by a bounded number changes the log count by a bounded amount. Thus (N3) is valid with a uniform additive \(O(1)\) error in the observed metric. The same holds on any nonempty relatively open piece: its counts are bounded above by the whole counts, and below by those in a fixed occupied cylinder, losing only a fixed finite initial product.

Put \(d_{\max}=\max d_u\). The statistic
\[
       \lim_{R\to\infty}\frac1R\sup_{t\ge0}
           [\log N_E(t+R)-\log N_E(t)]
                      =\frac{\log d_{\max}}{aL}                 \tag{N4}
\]
recovers the unit. For the upper bound apply (N3) with rounding and the maximum allowed cardinality. For the lower bound almost every sequence realizes arbitrarily late runs of every finite number of maximal-cardinality blocks, by ergodicity of \(\sigma^L\) and full support. This property passes to the class sequence and hence to almost every sampled level. No location of a particular branch vertex enters.


With \(a\) now known, let \(b_j=\log N_E(aLj)\). For every real \(u\) form
\[
 \mathcal P_E(u)=\lim_{n\to\infty}\frac1n\log
    \left(\limsup_{M\to\infty}\frac1M
       \sum_{j=0}^{M-1} \exp\{u(b_{j+n}-b_j)\}\right).           \tag{N5}
\]
The inner \(\limsup\) allows a distortion with no average at all. It could equally be a \(\liminf\). For each fixed \(n\), ordinary block frequencies on a typical sample and (N3) sandwich this average between \(e^{\pm C|u|}\) times
\[
                       \int\prod_{i<n}d_{A_i}^{u}\,d\nu .
\]
The error is independent of \(n\). All real \(u\) work on the same full-measure set since the finite-word frequencies suffice. The Gibbs cylinder bounds identify the exponential rate of the integral with (N2): the original block pressure is zero by normalization. This proves N.

A related observation is that the Hausdorff and box dimensions of this bare fiber are both \(\int\log d_{A_0}\,d\nu/(aL)\). Indeed (N3) and ergodicity give the box dimension, and equal weights on the allowed choices at each block give the Hausdorff lower bound by cylinder masses. Thus (N5) extracts information beyond the derivative at zero given by ordinary dimension.

## N3. Exact recovery with infinitely many unknown strengths

Here is an injective class in N2 with a free sequence of real parameters, rather than just a finite list. Take \(L=2\), with \(A=1\) for the word \(++\) and \(A=0\) for the other three words. Fix a background \(p\in(0,1)\), and a strictly separated positive summable code \(b_i> \sum_{j>i} b_j\), \(i\ge0\). Use unknown coefficients \(c_n\ge0\), \(n\ge1\), with
\[
  G(A)=p+\sum_{i\ge0} b_i A_i
                +\sum_{n\ge1} c_n\prod_{i=0}^{n-1} A_i .           \tag{N6}
\]
Require the two sequences to decrease in magnitude at least exponentially in the sense of upper bounds, and \(p+\sum b_i+\sum c_n<1\). For example take \(p=1/2,\ b_i=4^{-i}/16,\ 0\le c_n\le 2^{-n}/8\). Every sequence of strengths inside these independent intervals is allowed.

The code is Hölder and injective. At a first difference with a one against a zero the background code strictly increases. The extra prefix terms cannot diminish that difference: terms including this position vanish on the zero side, and shorter terms cancel. Thus (N1) is a legitimate positive Hölder binary forecast. Every original symbol position can influence it by changing a corresponding pair from or to \(++\). There is no memory cutoff. A prediction uses a single conditional probability, with no auxiliary measurement or temporal subsampling of the experiment.

**Theorem NI.** One typical bare forecast fiber of (N6) in its equal-step metric up to an arbitrary bi-Lipschitz homeomorphism determines the sampling unit and **all** the \(c_n\), hence the whole stationary binary law. In particular infinitely many independent continuous parameters can survive unrestricted bounded log distortion without the posterior. No numerical bound on the distortion or prior choice of a word on the fiber is used.

By (N2) and \(d_0=3,d_1=1\) the data determine
\[
              P_c(w)=P_{\sigma^2}(\Phi_c+(\log w) A_0),
          \qquad \Phi_c=S_2\psi_c,\qquad 0<w\le1,               \tag{N7}
\]
by \(w=3^{-u}\) and subtraction of \(u\log3\). The pressure variable \(w\) is a numerical test in (N5) on the one metric space. It is not a variation of the source.

**Uniform finite-word estimate.** For each fixed block word \(v\) of length \(s\), its probability under the equilibrium \(\eta_{c,w}\) of (N7) satisfies
\[
              C_s^{-1}w^{\#_{++}(v)}
          \le \eta_{c,w}[v]\le C_s w^{\#_{++}(v)},                \tag{N8}
\]
where \(C_s\) is independent of \(0<w\le1\). To verify uniformity use the positive transfer eigenfunction \(h_w\) and probability eigenmeasure at potential \(\Phi_c+(\log w)A_0\). The ratio of the eigenfunction at two tails is uniformly bounded. Indeed iterate its eigen-equation \(j\) times, pairing identical prefixes. The unbounded single-symbol penalties cancel exactly, the sums of \(\Phi_c\) differ by a bounded total variation, and for each fixed \(w\) the terminal ratio of the eigenfunction on paired prefixes tends to one uniformly by continuity and positivity. Let \(j\to\infty\) first at fixed \(w\). The eigenvalue is bounded above and below independently of \(w\) by comparing with the four-letter full shift and a fixed no-penalty word orbit. The normalized conditional probability of \(v\) given the tail is therefore comparable to \(w^{\#_{++}(v)}\) with constants depending on \(s\). Integrate to get (N8). Only the ordinary positive Hölder transfer theorem is used at each \(w>0\).

**Separating the first difference.** Suppose \(c,c'\) first differ at \(n\), with \(c'_n>c_n\). For the two-letter block \(s_0s_1\) followed by the tail \(z\),
\[
 \Phi_c(s_0s_1z)=
           \log p^{c}_{s_0}(s_1 z)+\log p^{c}_{s_1}(z).
\]
A difference in the second term requires at least \(n\) consecutive \(++\) blocks starting at \(z\). A difference in the first requires \(s_1=+\) and at least \(2n-1\) consecutive plus signs starting at \(z\). Among words with fewer than \(n\) occurrences of \(++\) in blocks \(0,\ldots,n\), the **only** way to achieve this is the pattern
\[
                         (-,+)\,(+,+)^{n-1}\,(+,-).              \tag{N9}
\]
It has exactly \(n-1\) favored blocks. In the shifted parsing beginning with \(s_1\) there are precisely \(n\) initial \(++\) blocks, since the next symbol is minus. Hence the first conditional plus probability increases by exactly \(c'_n-c_n\), while the observed \(s_0\) is minus. On (N9) this gives
\[
                  \Phi_{c'}-\Phi_c\le -(c'_n-c_n).
\]
All other potential changes are confined to the finite union of length-\((n+1)\) block cylinders containing at least \(n\) favored blocks. Both block potentials are bounded. Using (N8) in the equilibrium for \(c'\), the pressure variational principle gives
\[
 \begin{split}
 P_{c'}(w)-P_c(w)
   &\le\int(\Phi_{c'}-\Phi_c)\,d\eta_{c',w}\\
   &\le -C^{-1}(c'_n-c_n)w^{n-1}+C w^n<0
 \end{split}
\]
for all sufficiently small positive \(w\). Thus the recovered pressure is injective on the whole family. This also gives a successive exact comparison rule: after fixing the preceding entries, compare any trial \(n\)-th value with the unknown law using the eventual sign at order \(w^{n-1}\). If the trial agrees through \(n\), applying (N8) to both equilibria bounds the remaining difference by \(O(w^n)\). No uniform condition number over large \(n\) is asserted.

The comparison of models in NI is within the stated family. The unknowns include the entire sequence of strengths. The code \(b_i\) and the fixed background \(p\) are part of the experiment. Their values are not implicitly inferred by the argument.


## N4. An interval of forecast values, and a distinction between typicality conventions

The Cantor image in (N6) is unnecessary. Write
\[
  x(A)=\sum_{i\ge0}2^{-i-1}A_i,\qquad
  G_c(A)=p+\kappa x(A)+\sum_{n\ge1}c_n\,
                     g(2^n(x(A)-1+2^{-n})),
                                                                    \tag{N10}
\]
where \(p,\kappa>0,\ p+\kappa<1\), and \(g\) is a fixed smooth nonnegative function supported inside \((0,1/2)\), strictly positive on \([1/4,3/8]\). Take \(0\le c_n\le C 2^{-n}\) with \(C\|g'\|_\infty<\kappa/2\). The bump intervals are disjoint. The function of \(x\) in (N10) is bi-Lipschitz and increasing onto the same interval \([p,p+\kappa]\) for every parameter sequence. The derivative bounds on finite partial sums and uniform convergence prove both inequalities. One can even use \(0\le c_n\le C2^{-n^2}\) for smooth dependence on \(x\) at the endpoint.

**Corollary NI2.** The conclusion of NI holds for (N10) under actual stationary sampling. In contrast, when the level is sampled according to length on the support and its numerical value forgotten, there is no typical inverse on this family, even from an exact isometry class.

Indeed the only multiple class addresses are dyadic ambiguities. They have actual probability zero since every constant run has exponentially small probability: conditioning on the tail gives each of the two class choices probability bounded below, uniformly. The support is the full interval by full symbolic support. Thus N2 still applies. For the first differing parameter \(n\), the changes of (N10) require \(n\) initial successes just as in N3. On (N9) only the \(n\)-th bump can change the first term, and the sign of its effect is nonpositive. Append three more blocks
\[
                              (-,+)(+,-)(-,-)
\]
to (N9). They add no \(++\) block. In the shifted parsing the three digits immediately after the initial \(n\) successes are now \(0,1,0\). The bump argument is therefore in \([1/4,3/8]\), so the potential decreases by at least a fixed positive multiple of \(c'_n-c_n\) on this subcylinder. Its probability is still bounded below by a constant times \(w^{n-1}\) by (N8). The rest of the pressure argument is unchanged.

On the other hand, pull length back from the forecast interval through (N10). The resulting law of \(x\) is equivalent to uniform length, hence that of the digits \(A\) is equivalent to the fair independent law, **for every** sequence of parameters. The actual metric fiber with its equal-step clock depends on \(A\) alone. Consequently one may take any full-length sets in two experiments and find a common class sequence arising in both, with exactly the same fiber. Thus the typical-record sets of different experiments cannot be made disjoint by deleting length-null sets. This obstruction is stronger than coincidence of the dimensions. In particular support typicality and stationary typicality differ here, whereas the positive density and equivalence arguments in the restricted weak cosine entropy-excess regime identify those two conventions.


## N5. Positive-spectrum ambiguity through a hidden change of measure

One might try to exclude N1 solely by requiring that the hidden step be positive as an operator. The following construction gives the same **bare equal-clock** fibers even with this requirement, for a continuum of distinct laws. It works for an injective positive-definite two-state step, or with a positive-semidefinite real analytic transition density on a connected four-torus. Here posterior probabilities are not part of the common data.

Take a probability space with real \(v\) of symmetric distribution, \(\int v^2=1\), \(\|v\|_\infty<1.1\). Two useful choices are the two equiprobable signs with \(v=\pm1\), and the normalized function proportional to \(\tanh(M\cos x_1)\) on the four-torus with Haar probability and \(M\) sufficiently large. In the latter case the bound follows by dominated convergence of the normalizing integral to 1. Write \(\mu\) for this base probability. For \(5/8<b<0.63\) use
\[
 K_b(x,dy)=(1+b v(x)v(y))\,d\mu(y),\qquad
                p_s(x)=(1+s\epsilon v(x))/2 .
\]
Both step density and emission probabilities are strictly positive for small \(\epsilon>0\). The only nonzero step eigenvalues are \(1,b\). The span of \(1,v\) contains every predicted density after one step. With density \(1+\epsilon x v\) its scalar update after sign \(s\) and a step is
\[
            F_s(x)=b\frac{x+s}{1+s\epsilon^2 x}.                 \tag{N11}
\]
Indeed this is normalization of \(M_s=K_b M_{p_s}\) by integration, using \(\int v^3=0\). On \([-2,2]\) these are increasing uniform contractions into the interior for sufficiently small \(\epsilon\). Let \(\Pi(z)\) be the limit of the compositions in newest-first order. Then the forecast is \(Q(z)=(1+\epsilon^2\Pi(z))/2\).

**An interval of distinct hidden models with identical partitions.** For real \(u\) close to zero put
\[
 d_s=e^{us},\quad D=\sum_s d_s p_s,\quad
                   K_b M_D r=\kappa r
\]
with the positive leading eigenfunction \(r\) normalized by \(\int r=1\). Existence and smooth dependence here follow directly by perturbing the simple eigenvalue 1 in the two-dimensional span, with \(r\) uniformly close to 1. Define the new step, emissions and probability by
\[
 K^{(u)}h=\frac{K_b(D r h)}{\kappa r},\qquad
 p_s^{(u)}=\frac{d_s p_s}{D},\qquad
             d\mu^{(u)}=\frac{Dr^2}{\int Dr^2\,d\mu}\,d\mu .    \tag{N12}
\]
The eigen-equation gives the unit. Symmetry of the stationary joint kernel proves reversibility. The quadratic form for positivity is a positive constant times \(\langle Drh,K_b(Drh)\rangle_\mu\); thus operator positivity and rank are retained. The two-state step remains positive definite. The torus step is real analytic of rank two, with a nontrivial kernel.

The new letters are exactly \(d_s\kappa^{-1}M_{1/r} M_s M_r\). Their products cancel the adjacent multipliers. Applied to the unit, the initial vector on the old side is now \(r\). For small \(|u|\) at a fixed small \(\epsilon\), its scaled coordinate is inside the contraction interval of (N11); this uses continuity at \(u=0\), uniformly in \(b\). Thus the new forecast is
\[
     Q^{(u)}(z)=
     \frac{d_+\int p_+ r(1+\epsilon \Pi(z)v)\,d\mu}
          {\int D r(1+\epsilon\Pi(z)v)\,d\mu}.                    \tag{N13}
\]
The right side is a strictly increasing fractional linear function of \(\Pi(z)\), by continuity of its strictly positive derivative at \(u=0\) for fixed \(\epsilon\). Hence **the exact partition of all binary histories into forecast fibers is independent of \(u\)**. In particular the fibers agree as actual sets after a smooth increasing recalibration of the level, and their bare equal-clock metrics agree without any distortion. The probabilities differ. For instance
\[
 \lim_{n\to\infty}\frac1n\log
           \frac{\nu_u[+^n]}{\nu_u[-^n]}=2u.
\]
The letter conjugation gives the factor \(e^{2nu}\), and the remaining integrals with positive endpoint weights \(Dr,r\) are comparable by bounded factors to the original equal probabilities. Distinct nonnegative tilts are therefore distinct even modulo a global symbol reversal.

### Every interior fiber has positive dimension

Rescale the interval between the fixed points of \(F_-,F_+\) to \([0,1]\). In these coordinates the maps are uniformly \(C^1\)-close to \(x\mapsto bx\) and \(x\mapsto1-b+bx\). Their images cover the interval. Call them \(f_-,f_+\) here. Choose \(\delta>0\) so small that for \(I=[\delta,1-\delta]\) the overlap
\[
                 J=[f_+(\delta),f_-(1-\delta)]
\]
is nondegenerate and
\[
 f_-^{-1}(f_+(\delta))<f_-(1-\delta),\qquad
 f_+^{-1}(f_-(1-\delta))>f_+(\delta).
\]
At zero perturbation and \(\delta=0\) the strict inequalities are just \(1-b<b^2\), uniform for \(5/8\le b\le0.63\). They persist. From below \(J\) in \(I\), repeatedly apply \(f_-^{-1}\) until reaching \(J\). The inequality prevents overshoot and inverse expansion from zero gives a common bound on the number of steps. From above use \(f_+^{-1}\) and the endpoint 1. At \(J\) either inverse is possible and both remain in \(I\). Every interior starting point enters \(I\) in finitely many steps by the same rule. Repeating gives a binary subtree with at most a fixed \(N\) levels between choices after that initial entrance. Its fair splitting law gives Hausdorff dimension at least \(\log 2/(a N)>0\) in equal-step distance \(e^{-a|z\wedge z'|}\).


### The ambiguity persists at actual typical readings

For any fixed small tilt as above and fixed sufficiently small positive \(\epsilon\), the law of \(\Pi\) is equivalent to length on its interval for almost every \(b\) in the displayed range. Here and only here in this example we use the parameter-dependent Gibbs projection theorem of [Bárány, Simon, Solomyak and Śpiewak, Theorem 3.3](https://arxiv.org/pdf/2107.03692#page=8). The verification follows.

The interval maps (N11) are analytic in \(b,x\) on a neighborhood of the compact parameter and state rectangles, with derivatives in \(x\) bounded above by a strict contraction and bounded below by a positive constant. The coding maps and their first \(b\)-derivatives tend uniformly, as \(\epsilon\to0\), to those of \(x\mapsto b(x+s)\), by the differentiated contraction recursion. For codes first differing at position zero the latter difference, after orientation and division by \(2b\), is
\[
                  g(b)=1+\sum_{j\ge1} c_j b^j,\qquad |c_j|\le1 .
\]
Uniformly on this interval
\[
       b g'(b)-4g(b)\le
       -4+3b+2b^2+b^3+\frac{b^5}{(1-b)^2}<-0.3 .
\]
Thus small difference forces a derivative bounded away from zero, proving the required transversality for small positive perturbations too. The symbolic potentials given by the logs of (N13) and its complement have uniformly geometric variations and Lipschitz parameter dependence in \(b\), by the same recursion and finite-dimensional perturbation. The sign law is their normalized Gibbs law. Its entropy is uniformly close to \(\log 2\), whereas the contraction exponent of (N11) is uniformly close to \(-\log b<\log 2\). This verifies the strict entropy condition. The theorem therefore gives absolute continuity of the projected stationary law.

For the reverse inclusion, a projected null set has preimage of zero probability after every fixed prefix by Gibbs comparison. In each cylinder interval the complement therefore has a fixed positive relative length, since pulling back gives a set of full projected probability in the base interval and the inverse comparison uses bounded distortion of the smooth contractions. More explicitly, absolute continuity supplies a positive lower length bound for any set of projected probability one, and bounded distortion follows by summing the geometric variations of the log derivatives. Shrinking cylinder intervals around a length-density point rule out a null set of positive length. This proves equivalence.

For any prescribed finite or countable list of tilts we may now choose the **same** \(b\) good for all of them. One may even take a continuum of tilts at a fixed \(b\) by Fubini, since the projected probabilities depend weakly continuously on the parameters and absolute continuity is Borel (test the small-set criterion on finite unions of rational intervals). The level changes (N13) are smooth with derivative strictly positive, so the two typicality conventions transport under the recalibration. Thus even using all actual typical bare equal-clock fibers cannot separate these laws. The data distributions on metric fibers need only be mutually absolutely continuous here; equality of distributions was proved in the different example N1.

## N6. An exact metric comparison criterion for the two-letter block family

For a class sequence in N3 or N4 write \(p_1<p_2<\cdots\) for its free positions, where the class is zero and there are three possible words. Typical sequences have infinitely many. For two such fibers with equal-step exponents \(a,a'>0\), there is a bi-Lipschitz bijection if and only if
\[
                           \sup_j |a p_j-a' p'_j|<\infty .       \tag{N14}
\]
Indeed for a compact metric space consider the least achievable maximum diameter of a cover by at most \(3^{j-1}\) sets. For this fiber it lies between \(e^{-a(2p_j+1)}\) and \(e^{-2a p_j}\). The upper bound uses the first \(j-1\) free words. For the lower bound take one point per choice of the first \(j\) free words; any two differ by the end of the \(j\)-th free word. These covering diameters change by bounded factors under a bi-Lipschitz map. Conversely match the three choices at each free position bijectively in order of the free positions. The same bounds on the location of the first difference give bi-Lipschitz control by (N14).

This criterion is stronger than bounded error of cumulative counts alone when long forced stretches occur. It gives a second proof that a change of a few local branch lengths is harmless in the positive family. None of N1–N6 settles the unrestricted equal-step inverse **within the original positive-spectrum weak cosine family**. N1 changes the sign of some spectral values. N5 retains positivity but uses a different hidden model. The conclusion there is for the equal-step metric and does not assert an isometry of the stationary rank metrics or equality of the posterior probabilities.


## N7. A growing tolerance for the original weak cosine model

Here is a direct result in the equal-step weak cosine setting of [C](commensurate.md). Use its hypotheses \(A\ge1/10\), geometric pressure \(P_0=P(\phi)\), true exponent \(a>0\), typical level and initial chart conventions. Work in the nonresonant subwindows
\[
                  1.01\le 2^{k+1}P_0\le1.99
                     \quad\text{for an integer }k.               \tag{N15}
\]
The endpoints are only convenient fixed margins. The integer is unknown. We work throughout sufficiently weak subwindows, so \(k\to\infty,\ ek\to0\) in the uniform estimates of C. No change of the chosen experiment is part of the observation.

**Theorem NH.** Allow an arbitrary compatible metric \(d'\) on the fiber satisfying
\[
  \big|-\log d'(x,y)-a|x\wedge y|-c\big|\le B,\qquad
                     2B<ak,                                    \tag{N16}
\]
where the absolute value encloses the entire difference, \(c\in\mathbb R\) is an arbitrary common offset and \(B\) is unknown. Then this unmarked space determines \(k,a,b,e\) and the stationary cosine sign law. Here \(b\) is the heat multiplier \(r\) in C, and \(e=\epsilon^2\). In particular for any fixed bi-Lipschitz bound \(e^B\), however large, and any fixed lower bound on the step exponent, this works throughout sufficiently weak subwindows (N15). The allowable multiplicative distortion grows exponentially in \(k\). More generally **no bound at all** on \(B<\infty\) relative to \(k\) is needed if the deep branching hierarchy is preserved with bounded log-diameter discrepancy.

The data do not need to distinguish intervals of one tick. The statistic will measure averages along very long strings of splits and the exponential cost of almost saturating their fastest possible rate.

### The fastest path average

By the offset proof of C4, with (N15) in place of C3, every split gap is at least \(k\). Indeed in units of \(2^{-k-1}\) the smallest offset at depth \(k-1\) is \(2-o(1)\), whereas by C2 the threshold is at most \(1.99\cdot1.001\). At depth \(k\) the threshold is strictly between the offsets \(1+o(1)\) and \(3-o(1)\). Thus a gap of exactly \(k\) followed by a terminal split occurs precisely for the word \(w_s=s(-s)^{k-1}\) of C4. Each prescribed string of such words followed by a split has positive stationary probability under the geometric equilibrium \(\eta=\mu_\phi\), and appears arbitrarily late on a typical fiber. The whole fiber has dimension \(D=P_0/a\) and the \(\eta\)-generic codes have that dimension too.

Form the chain ultrametric of [V §7.1](variational.md). Equation (N16) preserves the hierarchy of every split even when individual unary depths are not distinguished. Indeed any two distinct nested splits differ by at least \(ak\) in true log diameter, so all within-child distances are below every cross distance. The two nonempty children of a split are exactly its two maximal proper subballs, allowing a singleton. The measured negative log diameter \(L_C\) of each positive-diameter ball differs from the true value at that split by \(c+O(B)\), with absolute error from \(c\) at most \(B\).

For a point \(x\) write \(C_j(x)\) for the successive split balls containing it, in decreasing order of inclusion. Use only indices for which the indicated balls exist. Then
\[
 \mathcal A=\lim_{n\to\infty}\frac1n
         \inf_{x,j}\left(L_{C_{j+n}(x)}-L_{C_j(x)}\right)=ak .     \tag{N17}
\]
For the lower bound the discrepancy is at worst \(2B\) on the **whole** segment. For the upper bound each string of \(n\) shortest gaps is realized arbitrarily deep. One may require arbitrarily large initial \(L_{C_j}\) in the infimum. This version works when the hierarchy is preserved only at large depths.

### Entropy of near-minimizing chains

For \(n\ge1,\tau>0\) define the upper frequency
\[
 F_{n,\tau}(x)=\limsup_{R\to\infty}\frac1R\#
 \{j: L_{C_j(x)}\le R,\
               L_{C_{j+n}(x)}-L_{C_j(x)}\le n(\mathcal A+\tau)\}.
\]
Only existing pairs are counted. From the metric define
\[
 b_{n,\tau}=\sup\{z\ge0:\dim_H\{x:F_{n,\tau}(x)\ge z\}=D\}.
\]
Let \(P_k\) be the pressure on the two \(k\)-blocks in C §1.3. Then
\[
          \lim_{\tau\downarrow0}\limsup_{n\to\infty}
                    n^{-1}\log b_{n,\tau}=P_k-kP_0 .             \tag{N18}
\]
One may use the inner lower limit as well.

To prove this, write \(d_n\) for the stationary probability of a split and \(n\) more splits at exact distances \(k,2k,\ldots,nk\). C5 gives its exponential rate \(P_k-kP_0\). For each fixed \(\tau>0\) and every \(n>2B/\tau\), every exact run is counted. The log-budget conversion costs only a factor \(1/a\). The full dimension of generic codes therefore gives
\[
                       b_{n,\tau}\ge d_n/a.
\]
Conversely every counted occurrence is an occurrence, in the true model, of a split followed by \(n\) consecutive split gaps totaling at most \(n(k+2\tau/a)\). For fixed \(n,\tau\) this is a finite-window split event. Write \(p_n(\delta)\) for its stationary probability with \(2\tau/a\) replaced by \(\delta\). Then \(b_{n,\tau}\le p_n(2\tau/a)/a\).

Here the needed upper-frequency assertion is the following slight strengthening of C §1.2. If a bounded-window split event has equilibrium probability \(p\), the set of paths with upper frequency at least \(p+\epsilon\) per true digit has dimension strictly below \(D\), for each \(\epsilon>0\). In fact every subsequence of empirical laws tending to \(\eta\) has event averages tending to \(p\), by the zero boundary mass and the forgetting of the initial chart in C. Thus the offending depths avoid one fixed neighborhood of \(\eta\). The strict pressure gap off that neighborhood gives a realized-prefix count \(O(\exp(n(P_0-\delta')))\) for some \(\delta'>0\) by [F §5.5](review-multifractal.md), using compactness and the uniform upper count. The cylinders at **all** such depths cover the limsup set with summable powers of their diameters at an exponent below \(D\). The bounded metric distortion does not change that conclusion.

It remains to bound \(p_n(\delta)\). Write the successive gaps as \(k+u_i\), \(u_i\ge0\), \(\sum u_i\le n\delta\). There are at most
\[
                  \binom{n+\lfloor n\delta\rfloor}{n}
\]
choices. At most \(t\le n\delta\) positions have \(u_i>0\). All other positions occur in at most \(t+1\) runs of \(k\)-blocks. For one such run of length \(l\), the sum of the Gibbs probabilities of its allowed words is at most \(C_k\exp(l(P_k-kP_0))\) by bounded distortion and the full-shift pressure on the two blocks. The remaining positions can be left completely free. Applying the Gibbs upper product bound at the at most \(2t+1\) joins, and increasing the fixed constant \(C_k\), gives
\[
 p_n(\delta)\le
 \binom{n+\lfloor n\delta\rfloor}{n}
   \max_{0\le t\le n\delta}
      C_k^{\,2t+2}\exp((n-t)(P_k-kP_0)).
\]
The per-gap log loss tends to zero with \(\delta\) at the fixed source. This proves (N18).

### Recovering the unknown unit

Since \(\phi=-\log2+O(e)\) uniformly in the indicated window,
\[
                P_k-kP_0=(1-k)\log2+O(ke).
\]
Thus for sufficiently weak parameters \(k\) is the nearest integer to one minus the value in (N18) divided by \(\log2\). Now \(a=\mathcal A/k,\ P_0=aD\), and \(P_k\) follows from (N18). The derivative comparison in C6 identifies both parameters. All the arguments persist on clopen pieces of typical fibers by the countable prefix reduction used in C.

This result uses a gap between *visible branching levels*, which is much larger than the gap between raw clock ticks. It does not give an unrestricted inverse at one fixed experiment when a bi-Lipschitz equivalence is allowed to rearrange the tree across arbitrarily many visible branches.


## N8. A surviving statistic without any preservation of branch order

For arbitrary compact metric spaces and a point \(x\), consider the occurrence of an empty annulus on the log scale:
\[
             \mathscr L(x)=\{-\log d(x,y):y\ne x\}.
\]
A bi-Lipschitz homeomorphism with constant \(e^B\) places the corresponding sets of log distances within Hausdorff distance \(B\) on the real line. No matching of individual vertices is needed. For \(R>0\) put
\[
 \begin{split}
 V_R(x)&=\limsup_{T\to\infty} T^{-1}
    \left|\{0\le t\le T:\mathscr L(x)\cap[t,t+R]=\varnothing\}\right|,\\
 V_E(R)&=\sup\{z\ge0:\dim_H\{x:V_R(x)\ge z\}=\dim_H E\}.
 \end{split}
\]
The bars in the first line mean length. For positive-dimensional compact spaces, bi-Lipschitz equivalence gives
\[
             V_{E'}(R+2B)\le V_E(R)\le V_{E'}(R-2B)
                              \quad(R>2B),                       \tag{N19}
\]
by trimming the ends and translating the starting interval by \(B\). Thus both lower and upper exponential rates of decay as \(R\to\infty\) are unrestricted bi-Lipschitz invariants. More precisely the entire nonincreasing function is retained up to horizontal shifts by a bounded amount in the sense of (N19).

For the typical equal-step weak cosine fiber of C, **without** the nonresonance restriction (N15), write \(q_n=\Pr_{\widehat\eta}(D_0=\cdots=D_{n-1}=0)\), \(q_0=1\). Then
\[
            V_E(a(n+s))=(1-s)q_n+s q_{n+1},
                          \qquad n\ge0,\quad 0\le s\le1.         \tag{N20}
\]
Indeed the log-distance set along a point consists of precisely its split times. Integration of the starting time over one interval between adjacent ticks gives weights \(1-s,s\) for the two possible numbers of ticks. Generic codes give the lower bound by the same maximal-dimension principle as N7. The upper-frequency estimate there applies to this bounded-window linear combination as well and gives the reverse bound.

One has \(c e^{-C n}\le q_n\le C e^{-c n}\) for some positive constants at each fixed experiment. The lower estimate follows by prescribing \(n+2\) equal signs, since two successive equal signs already rule out a split in the stated weak window. For the upper estimate an initial sign followed by a sufficiently long run of its opposite forces a split for all continuations in every residual chart. The chance of that fixed word in each disjoint test block is uniformly positive conditionally on earlier letters by Gibbs comparison. Thus the two rates in (N19) are finite and positive in this example.

For a cost depending on one or two consecutive digits, under the same full-dimensional generic-code and strict upper-frequency hypotheses as C8, the analogous formula uses the stationary integer or real suspension. If \(c_i\) is the true positive length at position \(i\), \(S_j=\sum_{i<j,\ i\ge0}c_i\), and \(\eta\) now denotes the corresponding maximizing law, then
\[
  V_E(R)=\frac{1}{\mathbb E_{\widehat\eta}c_0}
    \mathbb E_{\widehat\eta}
      \int_0^{c_0}\mathbf1\{D_j=0
            \text{ whenever } j\ge1,\ S_j\in[t,t+R]\}\,dt .
\]
Each fixed integral uses boundedly many future split positions. Endpoints in \(t\) do not affect it. The stationary average per digit is divided by the average time per digit; the same full-dimension proof applies. These rates and comparison inequalities require no bound on the number of branch generations disturbed. I do not claim that they separate all the original weak cosine parameters.
