# A sharp finite locality test and a constructive bracket at several times

This note gives an exact fixed-grid optimum and a finite certificate that controls the required locality radius on every sufficiently large admissible grid. It complements the strict all-order obstruction [X12](dimension_more.md). The proof supplies bounds for choosing **one finite grid**. No mesh limit occurs.

For the criterion without any additional omitted spectral margin, including coupled jumps and nonrectangular finite subgroups, see Section 7. Section 8 gives the exact optima under the ordinary cutoff alone, with and without operator positivity.

## 1. The comparison class

Use the 33-dimensional square four-torus band of [X6](dimension_time.md), with lowest positive eigenvalue \(\lambda>0\) and heat multiplier \(m=\exp(-\tau\lambda)\) at time \(\tau>0\). The specified band is the whole subspace of multipliers at least \(m^2\). For the observed characters the frequencies form
\[
       A=\{0,\ \pm e_i,\ \pm e_i\pm e_j\ (i<j)\}.
\]
Require the stationary tensors up to \(l=2q\) or \(2q+1\) insertions at all nonnegative integer waits, where \(q\ge2\). Static observations and the restricted transition are included. We impose the following two additional spatial and spectral conditions.

* The four recovered phases have uniform joint law on a rotated product of \(M\)-th roots of unity with \(M>l\). Equivalently they take exactly these tuples with mass \(M^{-4}\) per tuple. Repeated microscopic evaluations, unequal site weights within fibers and extra microscopic structure are allowed.
* Fix a margin \(m^3\le c<m^2\). Require every unobserved multiplier to lie in \([-\sqrt c,c]\). This is sufficient for the complete cutoff, and permits negative eigenvalues of a reversible stochastic operator. It excludes very negative high multipliers and gives a specified margin on the positive side. It is part of this comparison class. With these endpoints the separate coordinate tests are sharp under products.

The phase test is intrinsic. The fourth norm identifies the constant-modulus character lines in the first eigenspace, paired by conjugation, unique up to rotation, reversal and permutation, as in X2. Divide by the phase values at any one site to identify the joint grid. No map between independently labelled sites and continuum points is supplied. Uniformity here is a check on the recovered law, and is not inferred from a fixed finite list of moments on an arbitrary graph.

For a transition \(P\) define its coordinate radius \(r(P)\in[0,\pi]\) as the largest absolute principal phase change in any of the four recovered angles over its positive entries. Each coordinate displacement in the torus has length at most \(r(P)/\sqrt\lambda\). The product geodesic distance is at most \(2r(P)/\sqrt\lambda\). The criterion optimizes the coordinate radius. It does not assume or minimize a separate path distance on hidden sites.

## 2. One scalar linear program is necessary and sufficient

**Theorem X13.** For a given angular radius \(r\), there exists a finite reversible stochastic transition in the specified class with \(r(P)\le r\) if and only if the following real linear program is feasible. Use unknown masses \(w_s\ge0\) for \(0\le s\le\lfloor M/2\rfloor\), and write \(\theta_s=2\pi s/M\).
\[
 \begin{aligned}
   &w_s=0 &&(\theta_s>r),\\
   &\sum_s w_s\cos(j\theta_s)=m^{j^2} &&(0\le j\le q),\\
   &-\sqrt c\le\sum_s w_s\cos(j\theta_s)\le c
                     &&(q<j\le\lfloor M/2\rfloor).
 \end{aligned}
 \tag{1}
\]
The minimum radius, when feasible, is obtained by testing the finite ordered list of \(\theta_s\). One can always attain it with independent coordinate increments on the grid itself. Allowing arbitrary coupled jumps, hidden states or non-translation-invariant rows in this class cannot reduce the value.

**Proof of necessity.** Consider just one of the recovered first phases \(u\). Under the stationary two-time law define \(w_s\) as the probability of an absolute phase difference \(\theta_s\). Then
\[
             \sum_s w_s\cos(j\theta_s)
                      =\langle u^j,P u^j\rangle .
\]
The right side is real by reversibility. For \(j\le q\) it equals \(m^{j^2}\) by the delayed tensors. For \(q<j\le\lfloor M/2\rfloor\) the function \(u^j\) has unit norm and is orthogonal to the retained band by the uniform grid law. The spectral interval bounds its Rayleigh quotient exactly as in (1). Only the one-coordinate increment distribution was used. In particular its being the same in every row was not assumed.

**Sufficiency.** Use a symmetric random increment on the cycle with absolute masses \(w_s\), splitting each pair equally unless the two orientations coincide. Its multipliers are \(r_j=\sum_s w_s\cos(j\theta_s)\), indexed modulo \(M\). Make the four coordinates independent. Uniform measure is stationary and the walk is reversible. On a product character of frequency \(v\) the multiplier is \(\prod_i r_{v_i}\). For the 33 retained characters this equals \(m^{|v|^2}\). Every omitted multiplier lies in \([-\sqrt c,c]\). Indeed a coordinate of least absolute residue \(2\le j\le q\) has multiplier at most \(m^4\le c\). Other omitted one-axis multipliers obey (1). A negative product has magnitude at most \(\sqrt c\), two negative factors have product at most \(c\), and three or more signed first factors have product at most \(m^3\le c\).

Any half word of at most \(q\) insertions has all coordinate frequencies of magnitude at most \(q\) and propagates with the exact continuum multipliers. Pair halves with a possible central insertion by reversibility, and use \(M>l\) to make every final grid integral exact. This gives the required tensors. The radius bound follows directly. If a weighted set of sites over each grid tuple is required, after selecting the next tuple resample the destination site according to its conditional stationary masses. This preserves reversibility, gives zero on the extra orthogonal complement and leaves the observed phase jumps unchanged. \(\square\)

**Several time steps and observation orders.** For a finite list \(\tau_i>0\), let \(m_i=e^{-\tau_i\lambda}\) and give each step its own margin \(m_i^3\le c_i<m_i^2\). If all protocols allow the same \(l\) through mixed words, apply (1) separately for each \(m_i,c_i\) on the same grid. These tests are jointly necessary and sufficient, and the least common radius is the maximum of their optima. Necessity follows from single-step words. The constructions commute and every intermediate propagation on the required frequency box has the correct eigenvalues, proving sufficiency for all orders of the steps and arbitrary powers. Different \(l_i\) can likewise be used for separate protocols, with \(M>\max_i l_i\). This does not impose a heat semigroup law on unobserved frequencies. If steps must be powers of one specified step on the full microscopic space, the construction with that one step supplies its powers, whose jump radii can be greater.

**Other lower bounds on the spectrum.** Theorem X13 holds with any omitted interval \([-b,c]\) for \(0\le b\le\sqrt c\) upon replacing the lower bound in (1) by \(-b\). Indeed every negative product has magnitude at most \(b\), and every product with two or more negative factors has magnitude at most \(b^2\le c\). The particular case \(b=0\) gives an exact positive semidefinite criterion. The finite construction with slack in X14 below uses the two indicated nonzero negative margins and does not assert preservation of a zero lower bound.

The proof extends to a rectangular band with distinct one-axis multipliers when its actual retained set is still \(A\). Use a separate instance of (1) for each axis with its own prescribed Fourier values. The spectral product check then needs a common \(c\) at least as large as every omitted low product, including the triple with the largest multiplier, and below the least retained multiplier. The intrinsic phase lines must be identifiable for this interpretation.

## 3. A finite interval of Fourier tests that suffices with prescribed slack

The size of (1) grows with \(M\). The next result instead gives one finite problem depending only on \(q,m\), a margin and two tolerances. The certificate has no integer-grid variables. Its optimum brackets the grid problem, with an explicit cost in spectral margin for the upper bound.

Fix \(m^3\le c<c'<m^2\) and an angular tolerance \(\varepsilon>0\). For any \(L\ge q\) consider probabilities \(\mu\) on \([0,r]\) obeying
\[
 \begin{aligned}
      \int\cos(j\theta)\,d\mu&=m^{j^2} &&(0\le j\le q),\\
      -\sqrt c\le\int\cos(j\theta)\,d\mu&\le c &&(q<j\le L).
 \end{aligned}
 \tag{2}
\]
Write \(R_L(c)\) for the least feasible \(r\). This is a finite optimization. By convexity in the \(L\) nonconstant moments, at most \(L+1\) atoms suffice. Equivalently use real unknowns \(x_i=\cos\theta_i\in[\cos r,1]\), positive or zero masses and the Chebyshev polynomials \(T_j(x_i)\) in (2). Compactness gives attainment. Feasibility at \(\pi\) follows from the absolute principal angle of the Gaussian with variance \(-2\log m\).

**Theorem X14.** There are explicit finite integers \(L,M_0\) below such that for every integer \(M\ge M_0\), writing \(R_M^{\rm grid}(c)\) for the optimum of (1) or infinity if infeasible,
\[
    R_L(c)\le R_M^{\rm grid}(c),\qquad
    R_M^{\rm grid}(c')\le R_L(c)+\varepsilon .
 \tag{3}
\]
Thus one can exclude every model with the tighter margin below the lower radius, and construct an actual finite model with the stated relaxed margin just above it. Both have a strict gap below the full spectral threshold. For a finite list of times, choose the common grid size above all the individual bounds. The same inequalities hold for the respective maxima of the radii.

### A uniform lower bound for the interpolation matrix

Set \(d=q+1\), choose \(0<\eta<\arccos c\), and take an integer \(J\ge4\pi/\eta\). Put
\[
 \begin{split}
 H&=(q+1)J^q,\qquad \delta=\eta/(2H),\qquad
 t=(\cos\eta-c)/(1+\cos\eta),\\
 \kappa&=\frac{t^q 2^{q(q-1)}(1-\cos\delta)^{q(q+1)}}
                   {d!\,d^{d-1}} .
 \end{split}
 \tag{4}
\]
For any \(\mu\) in (2) with \(L\ge H\), write
\[
   \psi(\theta)=(1,\cos\theta,\ldots,\cos(q\theta))^\top,\qquad
   G_\mu=\int\psi\psi^\top\,d\mu .
\]
Then \(G_\mu\ge\kappa I_d\).

Indeed, for any \(q\) proposed centers on \([0,\pi]\), the simultaneous multiples of their angles by \((q+1)j\) for \(0\le j\le J^q\), reduced modulo \(2\pi\), repeat one of the \(J^q\) equal boxes. Taking the positive difference supplies an integer \(q<n\le H\) for which each center multiplied by \(n\) is within \(\eta/2\) of a multiple of \(2\pi\). On the union of the radius-\(\delta\) intervals at those centers one has \(\cos(n\theta)\ge\cos\eta\). Since the integral is at most \(c\) and the integrand is at least \(-1\), mass at least \(t\) lies outside that union.

Consequently \(d\) independent samples have pairwise separation greater than \(\delta\) with probability at least \(t^q\), by choosing them successively and repeating centers if needed. Their cosines then differ pairwise by at least \(1-\cos\delta\). The determinant of the matrix of columns \(\psi(\theta_i)\) is the Vandermonde in these cosines times \(2^{q(q-1)/2}\), by the leading coefficients of the Chebyshev polynomials. Expanding the square of the determinant and using independence gives its expectation \(d!\det G_\mu\). This bounds the determinant from below. The largest eigenvalue is at most \(d\), since the trace is at most \(d\). Dividing by \(d^{d-1}\) proves the asserted lower bound.

### Explicit grid construction

Choose positive \(\alpha,\omega\) and integers \(L,M_0\) satisfying
\[
 \begin{aligned}
  \alpha&\le\tfrac14\min(1,c,c'-c,\sqrt{c'}-\sqrt c),\\
  \omega&\le\min\{\varepsilon/2,\alpha\kappa/(4dq),\pi/4\},\\
  L&\ge\max\{H,\pi/(\omega\sqrt\alpha)\},\\
  M_0&>\max\{2L,l,\pi/\omega,\pi L/\alpha\}.
 \end{aligned}
 \tag{5}
\]
For \(M\ge M_0\) any grid law in (1) satisfies (2), proving the first inequality of (3).

For the converse, take an optimizer of (2) and distribute its angles symmetrically on the circle. Round to the nearest grid angles, preserving symmetry by splitting ties. Then add an independent grid angle \(2\pi(U-V)/M\), where \(U,V\) are independent uniform integers in \(\{0,\ldots,K\}\), \(K=\lfloor M\omega/(2\pi)\rfloor\). Call the resulting probability \(\nu\). Every coupled angular change from the original angle is at most \(\pi/M+\omega\le2\omega\), so the support radius has grown by at most \(\varepsilon\).

The rounding error on Fourier coefficient \(j\le L\) is at most \(j\pi/M\le\alpha\). Adding the independent noise multiplies each coefficient by
\[
       D_j=\left(\frac{\sin((K+1)\pi j/M)}
                        {(K+1)\sin(\pi j/M)}\right)^2\in[0,1]
\]
for nonzero residues. In particular, for \(q<j\le L\), the coefficient of \(\nu\) lies in \([-\sqrt c-\alpha,c+\alpha]\). For \(L<j\le M/2\), the elementary bound \(\sin(\pi j/M)\ge 2j/M\) gives
\[
       D_j\le\left(\frac{M}{2(K+1)j}\right)^2
               <\left(\frac{\pi}{\omega j}\right)^2\le\alpha .
\]
All as yet untested grid coefficients therefore have magnitude at most \(\alpha\).

It remains to make the first \(q\) coefficients exact. By the angular displacement bound, each entry of \(G_\nu-G_\mu\) has magnitude at most \(4q\omega\). Thus \(\|G_\nu-G_\mu\|\le4dq\omega\le\alpha\kappa\) and \(\|G_\nu^{-1}\|\le2/\kappa\). With \(b=(m^{j^2})_{j=0}^q\) put
\[
 w(\theta)=1+\psi(\theta)^\top G_\nu^{-1}
                          \left(b-\int\psi\,d\nu\right).
\]
The residual vector has norm at most \(2\sqrt d q\omega\), so \(|w-1|\le4dq\omega/\kappa\le\alpha\). The positive symmetric law \(w\,d\nu\) has exactly the required first \(q\) moments by multiplication and integration, including normalization at \(j=0\). This reweighting changes every other coefficient by at most \(\alpha\). Their required interval \([-\sqrt{c'},c']\) now follows from (5). The support has not enlarged under the correction. The product construction of X13 proves the second inequality of (3). \(\square\)

The bounds (4)–(5) can be very conservative. Given a particular measure and grid one can instead compute its rounding error, noise coefficients and moment matrix, and certify the final inequalities of (1) directly. The role of the uniform bounds is to turn the finite truncated problem into a guaranteed construction at one chosen grid size. The two margins in (3) must not be silently identified.

## 4. Every finite truncation eventually misses a strict obstruction

**Theorem X15.** For every \(L\ge q\), define \(H_L,\kappa_L\) by (4) with \(q\) replaced by \(L\), keeping \(c\) fixed. Then
\[
      R_{H_L}(c)\ \ge\ R_L(c)+
       \min\left\{\frac{1-m}{2},
                        \frac{\kappa_L}{8(L+1)L}\right\}.
 \tag{6}
\]
Consequently for every \(M>2H_L\) the same lower bound holds for \(R_M^{\rm grid}(c)\). This gives a strictly increasing subsequence of finite necessary tests. The effect does not rely on irrationality of the optimal nodes. It uses the specified uniform orbit and the high-frequency upper bound.

**Proof.** Let \(\mu\) be an optimizer for \(H_L\), write \(r=R_{H_L}(c)\), and let \(s\) denote the positive increment in (6). Since \(1-\cos\theta\le\theta\) for \(\theta\ge0\), the first moment gives \(r\ge1-m\), so \(s<r\). The proof of (4) only uses the upper bounds on frequencies \(L+1,\ldots,H_L\). Thus \(G_\mu\ge\kappa_L I\) for the vector of cosines through \(L\).

Contract each angle to \((1-s/r)\theta\). The new distribution \(\nu\) has radius at most \(r-s\). Its Gram matrix differs in norm by at most \(2(L+1)Ls\le\kappa_L/4\). Its moments differ through degree \(L\) by at most \(Ls\) per entry. Apply the correction at the end of X14 with target vector equal to the original first \(L+1\) entries (including the constant) of \(\mu\). The correction differs from one by at most \(2(L+1)Ls/\kappa_L\le1/4\), hence it is positive. The corrected measure is an admissible law for (2) through \(L\) with radius at most \(r-s\). This proves (6). Grid necessity follows by testing through \(H_L\). \(\square\)

At \(L=q\) the truncated optimum is precisely the single-row angle \(\arccos(1-b_q)\) of X8. At any fixed \(L\) an optimal law for (2) has at most \(L\) distinct cosines in its support. Otherwise the matrix for its first \(L+1\) cosines is positive definite by the polynomial Vandermonde argument, and a sufficiently small version of the same contraction and correction would preserve all its moments at a smaller radius. This last statement concerns **every** optimum and slightly sharpens the generic \(L+1\) atom representation for feasible laws.

## 5. An exact finite optimum through seven insertions

Take
\[
           m=\tfrac9{10},\qquad c=m^3=\tfrac{729}{1000},
           \qquad q=3,\quad l=7,\quad M=1024 .
\]
In the comparison class of X13 the **exact** optimum is
\[
                 R_{1024}^{\rm grid}(c)=\frac{2\pi\cdot167}{1024}.
 \tag{7}
\]
This is about \(1.02470\) radians on each circle. Even without any grid or uniformity assumption every finite reversible model through six insertions with \(\operatorname{spec}P\subset[-\sqrt c,1]\) requires coordinate radius greater than \(\arccos(521/1000)\), about \(1.02277\) radians. Thus the upper example is within \(0.002\) radians of a lower bound valid for arbitrary observed phase clouds under this spectral lower bound. This example is exact at a moderate jump angle. The arbitrary wavelength-to-jump ratios of [X7](dimension_time.md) concern a separate construction.

**Lower certificate.** In the stationary one-phase law put \(X=\operatorname{Re}(\bar u(x)u(y))\), \(D=10(1-X)\). The first three cosine moments are \(m,m^4,m^9\). Thus the moments of \(D\) through degree three are
\[
     1,\quad 1,\quad
     \frac{m^2+2m+3}{2},\quad
     \frac{10-15m+6m^4-m^9}{4(1-m)^3}.
\]
Consider the polynomial with the following **exact terminating decimals**:
\[
 p(x)=T_9(x)-1.0002
         +7.13546\,d-7.04614\,d^2+1.177996\,d^3,
               \qquad d=10(1-x).
\]
It is strictly negative on \([521/1000,1]\). The [verification script](dimension_more_checks.py) checks by rational polynomial root counting that this interval has zero roots, and \(p(1)<0\). If all jumps had cosines in that interval, integration would give
\[
      \langle u^9,P u^9\rangle=\mathbb E T_9(X)
              <-0.854154109989<-\sqrt c ,
\]
contradicting the lower spectral bound and \(\|u^9\|=1\). The ninth power is a test function in the finite Hilbert space. Its heat multiplier is **not** stipulated. The obstruction uses only three prescribed cosine moments and the lower bound on the full spectrum. On the 1024-cycle the cosine at step 166 is greater than \(521/1000\), so at least 167 steps are needed.

**Upper certificate.** Take the following one-coordinate absolute masses, with the displayed integers divided by \(10^6\).

| Step | 22 | 24 | 40 | 45 | 46 | 56 | 57 | 59 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Numerator | 17135 | 59999 | 13705 | 36046 | 5117 | 61840 | 6721 | 52813 |

Set all other masses to zero except at \(21,41,58,167\). Determine those four masses by the four equality rows of (1) for \(j=0,1,2,3\). This is an exact nonsingular linear system because the four cosines are distinct and these rows use polynomials of degrees \(0,1,2,3\). Approximate masses in this order are \(0.03054277,0.03146386,0.57545321,0.10916415\). With the four values defined by the linear system, the script verifies that every nonzero mass exceeds \(1/200\) and that every multiplier at \(4\le j\le512\) lies in \((-0.84,0.71)\), inside the required interval. All \(513\) frequencies up to reflection were checked with rational enclosures using the dyadic half-angle formulas and integer square roots from [the earlier helper](dimension_checks.py). The equality rows are exact by interpolation. The product construction of X13 proves (7).

Run `python -B dimension_more_checks.py` from this directory. The initial search for a candidate used numerical linear programming. The certificates are independent of search accuracy. In this construction negative unobserved eigenvalues are permitted. No claim of a positive semidefinite transition at (7) is made.

## 6. A strict locality cost of requiring nonnegative eigenvalues

For exactly the same \(m,c,l,M\) as in Section 5, impose the omitted interval \([0,c]\), so the entire stochastic operator is positive semidefinite. The optimum becomes
\[
                R^{\rm grid,PSD}_{1024}(c)=\frac{2\pi\cdot190}{1024}.
 \tag{8}
\]
Thus the exact increase is 23 angular grid steps. Both rules reproduce the complete 33-dimensional heat band and all observations through seven insertions at arbitrary integer waits. The additional spectral condition alone distinguishes the two optimum radii under the common margin.

**Lower certificate.** With \(d=10(1-x)\) take
\[
 \begin{split}
    p_+(x)={}&-0.92345036+3.07553129d-1.43534046d^2+0.15472067d^3\\
             &+0.95713425 T_6(x)-0.03832482 T_{11}(x)+0.00454092 T_{17}(x).
 \end{split}
\]
It is negative throughout \([0.3996,1]\) by exact root counting and the sign at 1. But \(\mathbb E T_6,\mathbb E T_{17}\ge0\) by operator positivity, and \(\mathbb E T_{11}\le c\) because \(u^{11}\) is orthogonal to the observed band on the uniform grid. The known first three moments give
\[
            \mathbb E p_+(X)\ge\frac{113547587237}{400000000000000}>0,
\]
so some displacement has cosine below 0.3996. The cosine at 189 steps exceeds this value. The upper spectral estimate on \(u^{11}\) is the point where the uniformity assumption enters this second lower certificate.

**Upper certificate.** Use absolute masses given by the following numerators divided by \(10^6\).

| Step | 18 | 38 | 68 | 78 | 88 | 91 | 93 | 94 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Numerator | 60429 | 40760 | 36725 | 31618 | 58176 | 42370 | 93382 | 35327 |

Use the four equality rows of (1) to determine the remaining masses at \(0,48,95,190\) and set every other mass to zero. Their approximate values are \(0.35015046,0.04948352,0.15352914,0.04804987\). The same [integer-interval script](dimension_more_checks.py) certifies positivity of every listed weight, all the scalar lower-certificate inequalities and the bounds \(0.004<r_j<0.725\) for every \(4\le j\le512\). The positive semidefinite version of X13 now proves (8).

## 7. The unrestricted joint criterion on any uniform recovered subgroup

The single-coordinate programs were particularly small because the omitted spectral interval was stable under independent products. The general joint program below has no such requirement. It also works when locality is measured in the recovered geodesic metric, and when the permitted displacements have a nonrectangular shape.

Let \(\mathbb T\) be a flat torus with frequency lattice \(\Lambda\), and \(A=-A\subset\Lambda\) its finite complete cutoff containing 0. The character of frequency \(v\) is \(\chi_v\), with energy \(E(v)\) and multiplier \(h(v)=\exp(-\tau E(v))\). Let \(\beta\) be the actual threshold of the retained heat band. As before let \(l=2q\) or \(2q+1\), \(q\ge2\), and write \(jA\) for the sums of \(j\) elements of \(A\) with repetitions. Shorter sums are included because \(0\in A\).

Consider the class where the character lines are recovered, and their simultaneous evaluations form a uniform translate of a finite subgroup \(G\) of \(\mathbb T\). The observed characters must separate \(G\). A sufficient way to make this condition intrinsic is that a basis of \(\Lambda\) occurs in \(A\) and each label in \(A\) can be obtained by adding signed basis elements along a path inside \(A\). Normalize the phases by division at a common site. The fourth form identifies the constant-modulus lines, and the pair identities force all products along such paths. One can test the group and uniformity conditions directly on these evaluations. Where different lattice completions are possible, apply the test to each candidate, with its own energy and geometry. This is a class of identifiable point sets, not a claim of uniform subgroup recovery for arbitrary finite data.

Let \(D=-D\subseteq G\) be the permitted observed displacements. Put \(G^\perp=\{v\in\Lambda:\chi_v|_G=1\}\). For a character \(\zeta\) of \(G\), write \(\widehat p(\zeta)=\sum_{g\in G}p_g\zeta(g)\).

**Theorem X16.** In this class a reversible comparison through \(l\) insertions, at arbitrary nonnegative integer waits with the complete threshold \(\beta\) and every observed displacement in \(D\), exists if and only if
\[
    G^\perp\cap (lA)=\{0\}
 \tag{9}
\]
and the following finite linear system is feasible:
\[
 \begin{array}{ll}
    p_g=p_{-g}\ge0,\quad \sum_g p_g=1,\quad p_g=0\text{ for }g\notin D,\\[2mm]
    \widehat p(\chi_v|_G)=h(v) & (v\in qA),\\[1mm]
    \widehat p(\zeta)<\beta & (\zeta\text{ outside the restrictions of }A).
 \end{array}
 \tag{10}
\]
For positive semidefiniteness additionally require \(\widehat p(\zeta)\ge0\) for every \(\zeta\). Arbitrary lower or upper bounds on the omitted spectrum likewise carry over as linear constraints. The Fourier coefficients are real by symmetry. A strict finite upper bound is tested by maximizing the common slack in its inequalities. The least maximum jump in any specified translation-invariant cost follows by testing its finitely many sublevel sets for \(D\).

**Proof.** Uniformity and the static tensors through \(l\) prove (9). In particular the restrictions of \(qA\) are distinct. For \(v\in qA\), write \(\chi_v\) as a product of \(q\) observations and use the gap-one autocorrelation between two such groups. Its finite representative is the actual product of the evaluations at each site. If \(p_g\) is the **unconditional** probability of projected displacement \(g\) over a stationary step, this correlation is exactly \(\widehat p(\chi_v|_G)\). Reversibility gives \(p_g=p_{-g}\). Every other character of \(G\) outside the retained set pulls back to a unit vector orthogonal to the band, so its one-step Rayleigh quotient is strictly below \(\beta\). These are all the necessary constraints, without any assumption of translation-invariant rows or independent increments.

Conversely take the convolution walk of law \(p\) on \(G\). Its full orthogonal eigenbasis consists of all characters of \(G\) with the indicated multipliers. Condition (9) gives all the static averages through \(l\). Equation (10) fixes every propagated half word of length at most \(q\), since its frequencies lie in \(qA\). The inner product of two halves, with one possible extra insertion in between, is exact by (9). Completeness follows from the remaining strict inequalities. This constructs a comparison, and the fiber extension in X13 can be used when the extra spectral interval allows zero. \(\square\)

This proof also handles several specified heat steps with mixed words, by applying one linear program per step on the same \(G\). It shows something stronger than testing translation-invariant chains as a useful subset. **Any** admissible reversible comparison in the stated uniform class yields a convolution solution with the same displacement distribution. The resulting chain can have different unobserved dynamics. The full band and the specified tensors are preserved.

## 8. Exact optima with no additional omitted spectral margin

Keep \(M=1024,\ m=9/10,\ q=3,\ l=7\) as in Section 5, but now impose only the complete cutoff \(\beta=m^2=0.81\). There is no prescribed upper margin below \(\beta\). On the same recovered uniform grid the exact minimum coordinate jumps in angular grid steps are

| Operator requirement | Complete cutoff alone | Additional omitted interval of Sections 5–6 |
|---|---:|---:|
| Reversible stochastic | **167** | 167 with \([-\sqrt{0.729},0.729]\) |
| Also positive semidefinite | **189** | 190 with \([0,0.729]\) |

All four optima include arbitrary compositions of integer waits within the seven-insertion protocol. The admissible chains in the lower bounds may have coupled moves and invisible fibers.

**A two-probe lower bound without any lower spectral restriction.** Suppose every jump uses at most 166 angular grid steps per coordinate. Its coordinate cosines \(X_i\) then exceed 0.5245. For \(d=10(1-x)\) the polynomial
\[
            T_9(x)-1.001+7.2544364d-7.28969147d^2+1.23050559d^3
\]
is strictly negative on \([0.5245,1]\). Using the known moments in Section 5 shows that \(Y_i=T_9(X_i)\) has mean \(<-v\), where \(2v-1=0.869535252783245\). For two different axes,
\[
       \mathbb E(Y_iY_j)\ \ge\ -1-\mathbb E Y_i-\mathbb E Y_j
                            > 2v-1
\]
by \((1+Y_i)(1+Y_j)\ge0\). The left side is the average of the two Rayleigh quotients of \(u_i^9 u_j^9\) and \(u_i^9\bar u_j^9\), by the cosine product formula. Both are outside the observed space and orthogonal to it by uniformity. Each quotient must be below \(0.81\), giving a contradiction. The construction of Section 5 still attains 167. The two-probe inequality is essential to this proof because a single large negative Rayleigh quotient is allowed in the present class.

**Positive semidefinite lower bound.** If all jumps use at most 188 steps, their cosines exceed 0.4052. The following polynomial is strictly negative on \([0.4052,1]\):
\[
 \begin{split}
      &-0.92745159+3.0932345d-1.44945041d^2+0.15715663d^3\\
      &\hspace{12mm}+0.9592206011 T_6(x)-0.0367742033 T_{11}(x)+0.0040051956 T_{17}(x).
 \end{split}
\]
Its expectation instead exceeds \(0.0025089587289825\) by \(\mathbb E T_6,\mathbb E T_{17}\ge0\), \(\mathbb E T_{11}<0.81\) and the first three moments. Thus at least 189 steps are required.

**Positive semidefinite upper bound.** Set the absolute masses below to the indicated integers divided by \(10^6\).

| Step | 18 | 28 | 38 | 58 | 68 | 78 | 88 | 91 | 93 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Numerator | 6056 | 31074 | 20581 | 28322 | 12676 | 13023 | 144121 | 87369 | 14066 |

Solve the four equality rows of (1) for the masses at \(0,48,92,189\), with all other masses zero. The resulting masses are approximately \(0.39731584,0.01507727,0.18037086,0.04994803\). All listed masses exceed 0.005 and \(0.001<r_j<0.809\) for every \(4\le j\le512\). Independent coordinates now give a positive semidefinite realization with all omitted eigenvalues strictly below 0.81. The [same exact script](dimension_more_checks.py) certifies both polynomial signs, the threshold cosines, both contradiction margins, and the weight and multiplier bounds.

## 9. How much nonuniformity can the sharp bounds tolerate?

The preceding two lower certificates need only a few matrix elements on the stationary phase cloud. Write \(u^v=\prod_i u_i^{v_i}\), \(\eta(v)=\mathbb E u^v\), and \(A_1=\{\pm e_i:1\le i\le4\}\). For every integer \(v\), even without uniformity, the full band gives the inequality
\[
    \langle u^v,P u^v\rangle
        \le m^2+(1-m^2)|\eta(v)|^2
            +(m-m^2)\sum_{a\in A_1}|\eta(v-a)|^2 .
 \tag{11}
\]
Indeed the constant and the eight first phases are orthonormal, and the remaining spectral subspace has multipliers at most \(m^2\). Equation (11) follows by projecting onto those nine lines. It supplies a general replacement for exact orthogonality in upper spectral tests on any cloud.

**Corollary X17.** Keep only the ordinary complete cutoff of Section 8. For the unrestricted reversible lower bound choose two different axes \(i,j\) and let \(v\) run over \(9e_i\pm9e_j\). For the positive semidefinite lower bound choose one axis \(i\) and take \(v=11e_i\). In each comparison assume only
\[
              |\eta(v)|,\quad |\eta(v-a)|\le 1/4
                       \qquad(a\in A_1)
 \tag{12}
\]
for its indicated vectors. These are directly measurable static quantities of the recovered phases. Then the two minima of 167 and 189 steps still hold if the phases take values in a rotated 1024-grid, with arbitrary stationary weights and even missing grid tuples allowed. The minima here are over the enlarged class, not an assertion of attainment for each prescribed choice of weights.

**Proof.** At \(m=0.9\) the bound in (11) is at most \(0.81+0.91/16=0.866875\). This contradicts the lower bound \(0.869535252783245\) for the average of the two mixed ninth powers if the jumps used only 166 steps. In the positive semidefinite comparison the possible reduction in the dual contradiction margin is at most \(0.0367742033\,(0.91/16)<0.0025089587289825\). Thus 188 steps are also excluded there. The original uniform constructions still provide the respective upper bounds. \(\square\)

There are two geometric consequences.

1. **The grid test can be omitted in the lower bounds.** On any phase cloud satisfying (12), the same arguments force radii strictly above \(\arccos(0.5245)\) and \(\arccos(0.4052)\), respectively. Each bound is less than one angular grid step \(2\pi/1024\) below the corresponding explicit upper realization. There is no claim that either continuous angle bound is the exact minimum over arbitrary clouds.
2. **Static data alone can imply (12).** If, in addition to the delayed seven-insertion data, the static moments are exact through degree 10 in the unrestricted reversible problem, or through degree 12 for positive semidefiniteness, all the indicated coefficients vanish. Indeed every vector \(w\) in (12) is nonzero with \(\|w\|_\infty\le10,\ \|w\|_1\le19\) in the first case and \(\|w\|_\infty\le12,\ \|w\|_1\le12\) in the second. Use the slot decomposition of [X11](dimension_jump.md) to express it as a product of at most 10 or 12 observations, respectively. The uniform examples already have exact static moments through degree 1023. Thus the two sharp grid optima hold for these richer protocols without a separate uniformity or bias assumption, and their one-step angular brackets hold on unrestricted phase clouds.
