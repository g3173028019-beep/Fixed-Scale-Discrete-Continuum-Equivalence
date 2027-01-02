# Ordinary circle heat sees the same analytic sensor differently

Keep exactly the analytic Poisson-coordinate sensor in [Theorem PO](matrix-time.md), but replace the Poisson semigroup by ordinary Laplace–Beltrami heat on the unit circle. At any one positive time, the following assertions hold.

1. The propagated word span grows exponentially from every nonzero-mean \(L^2\) seed. No stationary reversible realization in **any finite placement dimension** exists. The same exclusion holds for directed realizations with a finitely supported exact preparation, or more generally with a local row inducing a nonzero continuous functional on the observed word space as specified below.
2. For arbitrary directed realizations satisfying (AC2), the maximum jump-ball size obeys \(V(N)\ge cN^{9/7}\) at every sufficiently large \(N\). In particular a line is impossible. The argument also works if one nonconstant mark has vanishing one-step oscillation off finite sets.
3. The same sensor at one Poisson step admits exact one-dimensional bounded-jump placement, with exponentially decaying mark deviations, as proved in [PO](matrix-time.md). The change of the exponent in the **continuum heat spectrum** matters. Item 1 uses no concentration assumption; item 2 does not require a local preparation.

The proof uses only one positive time and its integer multiples at fixed nonzero placement spacing. It does not settle arbitrary directed existence above the line.

## 1. The sensor and its exact triangular action

Use Haar probability on the circle and \(K e_n=q^{n^2}e_n\) for \(0<q<1\), \(e_n(\theta)=e^{in\theta}\). Write \(t=-\log q\). Use likelihoods whose real span contains the unit and both real and imaginary parts of
\[
                   \frac{1+ae^{i\theta}}{1-ae^{i\theta}},
                              \qquad 0<a<1 .
\]
These real functions separate the circle jointly, and give positive finite experiments by small affine changes as in PO. Their complex span contains
\[
          F(\theta)=\frac{ae^{i\theta}}{1-ae^{i\theta}}
                         =\sum_{k\ge1}a^k e_k(\theta).
\]
For a Fourier sequence \(h\), multiplication by \(F\) after \(r\ge1\) ordinary steps satisfies
\[
   a^{-n}\widehat{M_F K^r h}(n)
             =\sum_{j<n}q^{rj^2} a^{-j}\widehat h(j).             \tag{HI1}
\]
This equation is exact on the two-sided integer line. In particular all the sums converge absolutely.

## 2. Independence of the Gaussian nested sums

Put \(x_n=q^n,\ y_n=q^{n^2}\) for \(n\ge0\). For words \(w\) of positive integers, including the empty word, define
\[
 H_\varnothing(n)=1,\qquad
 H_{w r}(n)=\sum_{0\le j<n} y_j^r H_w(j).
\]
The weight \(|w|\) below is the sum of its letters. The following two facts hold.

* All \(H_w\) are linearly independent over the rational-function field \(\mathbb C(x,y)\) evaluated on \(x_n,y_n\), with sequences identified if they agree eventually.
* A nonzero constant-coefficient combination of words through weight \(m\) cannot be \(O(a^{-n}y_n^{m+1})\) as \(n\to\infty\).

**Proof.** A nonzero polynomial in \(x_n,y_n\) has a unique asymptotically dominant monomial, first minimizing the power of \(y\) and then of \(x\). Thus this field embeds in the eventual sequences. The shift induces the automorphism
\[
                   \sigma(x)=q x,\qquad \sigma(y)=q x^2 y.
\]
It has just the complex constants as invariants. Indeed, in a Laurent expansion in \(y\) at zero, an invariant coefficient \(h_l(x)\in\mathbb C(x)\) satisfies \(q^l x^{2l}h_l(qx)=h_l(x)\); the order at \(x=0\) excludes nonzero coefficients at \(l\ne0\), and rational \(q\)-periodic functions are constant by their Laurent series at zero.

There is also no solution \(h\in\mathbb C(x,y)\) of
\[
             \sigma h-h=\sum_{r\ge1}c_r y^r                     \tag{HI2}
\]
for a nonzero finite right hand side. At an index \(r\) with \(c_r\ne0\), the rational coefficient in \(y\) would give
\[
                q^r x^{2r}h_r(qx)-h_r(x)=c_r .
\]
A finite nonzero pole forces further poles along its infinite dilation orbit, so \(h_r\) is a Laurent polynomial. A negative lowest degree is impossible by comparison at zero. A nonnegative polynomial has an uncanceled highest power after multiplication by \(x^{2r}\), also impossible.

In a finite relation among the \(H_w\), take a minimal largest word in length-then-lexicographic order, normalizing its coefficient to one. This is a well-order since letters are positive integers. The relation shifted minus itself has strictly smaller largest word because
\(\sigma H_{wr}=H_{wr}+y^r H_w\).
All new coefficients must vanish. Thus the coefficients at maximal length in the original relation are constants. At any prefix one letter shorter their extensions give the right hand side of (HI2) up to sign, so all these constants vanish. A relation of length zero was already impossible. This proves independence.

Finally \(H_w(n)\) has an exact representation as a polynomial of degree at most \(|w|\) in \(y_n\) with coefficients analytic in \(x_n\) near zero, for all sufficiently large \(n\). To pass from \(w\) to \(wr\), subtract the infinite tail from the limiting sum. A term \(y_n^l A_l(x_n)\) in \(H_w\) contributes to this tail
\[
      y_n^{l+r}\sum_{j\ge0}
         q^{(l+r)j^2}x_n^{2(l+r)j} A_l(q^j x_n).
\]
The series converges normally on a small disk. For a nonzero combination through weight \(m\), the first nonzero coefficient in \(y\) has an analytic leading term \(c x^b\), with \(c\ne0\). Independence excludes the identically zero expansion. Thus the leading size is that of \(y_n^l x_n^b\), \(l\le m\), proving the second assertion.

## 3. Every nonzero-mean seed and the placement consequences

Let \(\widehat h(0)\ne0\). For large \(m\), first use \(M_F K^{m+1}\) and rescale the resulting coefficients at \(n\ge0\) by \(a^{-n}\). The sequence is
\[
         J_\varnothing(n)=c_m+O_m(a^{-n}y_n^{m+1}),\qquad
         c_m=\sum_{j\in\mathbb Z} q^{(m+1)j^2}a^{-j}\widehat h(j)
                   \longrightarrow \widehat h(0)\ne0 .
\]
This follows from (HI1), the Gaussian tail, and dominated convergence. For every word \(w\) through weight \(m\) successively apply further \(M_F K^r\)'s in the letter order. Denote the rescaled sequence by \(J_w\). Then
\[
      J_w(n)=c_m H_w(n)
               +\sum_{\text{length}(v)<\text{length}(w),\ |v|\le m}
                     c_{v,w}H_v(n)
               +O_{m,w}(a^{-n}y_n^{m+1}).                         \tag{HI3}
\]
Indeed negative input indices in (HI1) add a constant at each stage. Summing an error term from zero to \(n-1\) gives another constant and a tail with at least the same Gaussian decay. Old shorter terms extend by the new letter, still at strictly shorter length; their weights never exceed the current word's weight. This proves (HI3) by induction.

The number of positive-integer compositions through weight \(m\), including the empty composition, is \(2^m\). Their vectors are independent by the triangular leading coefficients in (HI3) and the two facts of §2. They use at most \(2m+1\) jumps, with one additional padding step if desired. For the constant input the preliminary exponent can even be one: the resulting positive-ray rescaled sequence is identically one beyond zero and its error vanishes eventually.

**Reversible case.** For one site \(x\) of positive mass, the positive-gap Gram isometry gives \(h_x=U^*(\mathbf1_x/\pi_x)\) with constant coefficient one and
\[
          M_f K h_x=\sum_y P(x,y)g_f(y)h_y
\]
for real measured \(f\), where \(g_f\) is the site version. This is the argument of [Q1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dimensions_20261227/duality_max_quotients.md), which uses no finite Fourier support. Apply it also to the blank and extend by linearity. The orbit through \(2m+1\) jumps fits in the span of the rows in that ball. Every such ball must therefore have at least \(2^m\) sites for large \(m\).

**Localized row in a directed model.** Suppose a finitely supported row \(b\) on the sites satisfies
\[
           b\,W_H1=\langle h,W_C1\rangle
\]
for every forward list in the transfers \(P D_f\) and \(K M_f\), where \(h\) is a fixed continuum \(L^2\) vector of nonzero mean. A finite signed preparation of the stationary law is the case \(h=1\). Rows \(bW_H\) of length at most \(2m+1\) are supported within that radius of the fixed finite support. Any linear relation among them, paired with all future lists, transfers to the corresponding continuum adjoint words applied to \(h\) (with conjugated coefficients for the adjoint). Indeed those future columns span densely by the [positive-gap cyclicity argument](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/inverse.md) and separation. The adjoint words include (HI1) and its iterates by inserting blanks and conjugating the marks. Thus the support neighborhood has at least \(2^m\) sites. This proof applies to the induced functional, without assuming that the hidden adjoint agrees with formal reversal.

## 4. Quantitative growth without a localized row

Exponential exact independence alone does not bound directed realizations with a spread preparation. We now construct a large family with enough separation for [the approximate return test (MT7)](matrix-time.md).

### 4.1. Strict Gaussian tails

Let \(X=K^{1/2}M_FK^{1/2}\). For any list \(\mathbf r=(r_0,\dots,r_l)\) of positive integers put
\(k=\sum r_j,\ s=\sum j r_j,\ b=\sum j^2 r_j\).
There is a linear combination \(A_{\mathbf r}\) of nonempty words of at most \(k\) symmetric transfers, supported on the positive ray when applied to \(1\), satisfying
\[
 \widehat{A_{\mathbf r}1}(n)=a^n q^{-n^2/2}
       \sum_{n=n_0<n_1<\cdots<n_l} q^{\sum_{j=0}^l r_j n_j^2}
           \quad(n\ge1),\qquad
       \|A_{\mathbf r}\|_{\rm HS}\le C^k .                       \tag{HI4}
\]
For \(l=0\) use \(K^{r_0-1}X\). For a longer list let \(A'\) be the suffix operator and put
\[
 c'=\sum_{j\ge1}a^{-j}q^{j^2/2}\widehat{A'1}(j),\qquad
 A_{\mathbf r}=c' K^{r_0-1}X-K^{r_0-1}XA'-K^{r_0}A'.
\]
The second term removes suffix starts strictly below \(n\) and the last removes equality. Dropping ordering gives \(c'\le\max(1,\sum_{j\ge1}q^{j^2})^l\). Induction with the Hilbert–Schmidt ideal inequality gives the norm bound by increasing \(C\).

The smallest possible successive indices are \(n_j=n+j\). An offset \(u_j\ge0\) from that minimum costs at least \(2nu_j\) in the exponent. Dropping the offset constraints yields
\[
 \widehat{A_{\mathbf r}1}(n)=a^n q^{(k-1/2)n^2+2sn+b}
             (1+\varepsilon_{\mathbf r}(n)),\qquad
 0\le\varepsilon_{\mathbf r}(n)\le(1-q^{2n})^{-l}-1 .             \tag{HI5}
\]

### 4.2. Controlled conditioning at cubic rank

For each \(m\le k<2m\) take \(l=\lfloor k/2\rfloor\) and keep one tuple for every possible \(s\). After a one in each slot, each remaining unit can contribute any integer between zero and \(l\). Thus every integer from \(l(l+1)/2\) through \(l(l+1)/2+l(k-l-1)\) occurs. This gives \(D\asymp m^3\) operators \(A_j\). Order the pairs \((k_j,s_j)\) in **decreasing** lexicographic order. Use row indices \(n_i=10m^2+H i,\ 1\le i\le D\), for a large fixed integer \(H\).

Put \(\Phi_j(x)=t[(k_j-1/2)x^2+2s_j x+b_j]\). For \(x\ge10m^2\) we have \((\Phi_j-\Phi_{j+1})'(x)\ge2t\), since any decrease in the first index dominates the possible change of the second, bounded by \(4m^2\). Choose potentials
\[
 \eta_1=0,\qquad
 \eta_{j+1}-\eta_j=(\Phi_j-\Phi_{j+1})((n_j+n_{j+1})/2).
\]
Consecutive adjusted functions coincide at the intervening midpoint. Integrate the derivative inequalities and sum the resulting odd multiples of \(tH\) to obtain
\[
     (\Phi_j+\eta_j)(n_i)-(\Phi_i+\eta_i)(n_i)
                           \ge tH(i-j)^2 .                       \tag{HI6}
\]
The potentials have size \(O(m^7)\). The quadratic contributions sum to \(O(m n_D^2)\) since \(k_j\) is decreasing. The linear contributions sum to \(O(m^3 n_D)\) by telescoping in each fixed-\(k\) group and counting \(O(m)\) jumps of size \(O(m^2)\) in \(s_j\). The constant terms telescope and \(b_j=O(m^3)\). Here \(n_D=O(m^3)\).

In \(B_{ij}=\widehat{A_j1}(n_i)\), multiply row \(i\) by \(a^{-n_i}e^{\Phi_i(n_i)+\eta_i}\) and column \(j\) by \(e^{-\eta_j}\). By (HI5)–(HI6) every diagonal entry is at least one and the off-diagonal entries are bounded by \(2e^{-tH(i-j)^2}\) for large \(m\). Take \(H\) so the off-diagonal row and column sums are below \(1/2\). The scaled matrix has least singular value at least \(1/2\). The two scaling norms are bounded by \(e^{C m^7}\), giving
\[
                        s_{\min}(B)\ge e^{-C' m^7}.              \tag{HI7}
\]

### 4.3. Directed dimension

The evaluation map \(J_{2m}:A\mapsto A1\) on the Hilbert–Schmidt space of words through depth \(2m\) has \(D\)-th singular value at least \(e^{-C_2m^7}\): on the chosen operator span (HI7) gives this lower bound in coefficient coordinates and the synthesis norm is at most \(\sqrt D C^{2m}\) by (HI4). The reached space is full by separation. Its distinct nonconstant step values are \(e^{-t j^2}\).

In [MT7](matrix-time.md) set both filter parameters to \(L=\lceil C_3m^{7/3}\rceil\). The residual is at most
\[
                  C_K\sqrt D\exp(C_2m^7-tL(L+1)^2),
\]
below one for sufficiently large fixed \(C_3\). Therefore \(V(4m+4L)\ge D/3\ge c m^3\). Monotonicity gives \(V(N)\ge c'N^{9/7}\) for every sufficiently large \(N\). On a separated line at jump ratio \(A\), packing gives at most \(1+2AN\), a contradiction.

This proof only assumes (AC2). If a measured nonconstant combination has vanishing one-step oscillation off finite sets then [O12](one-tick.md) implies exponential stationary tails on bounded-jump placements, so (AC2) follows.

## 5. A transition at the Poisson exponent

Replace the multiplier by \(q^{|n|^\gamma}\), \(1<\gamma<2\), with the very same sensors. These give Markov steps: for \(\alpha=\gamma/2\), scaling the positive convergent integral \(\int_0^\infty(1-e^{-us})u^{-1-\alpha}\,du\) gives a constant times \(s^\alpha\). Truncating that integral and exponentiating the negative generator gives a positive mixture of ordinary heat steps by the exponential series. The Fourier multipliers converge strongly by dominated convergence, preserving positivity and the unit. The arguments below use only the displayed multipliers.

**Theorem FH.** For every \(1<\gamma<2\) there is still exponential exact column growth from every nonzero-mean seed, with both exclusions of §3. Every stationary directed realization satisfying (AC2) obeys \(V(N)/N\to\infty\), hence cannot lie on a separated line. In conjunction with §§1–4 and [PO](matrix-time.md), the entire interval \(1\le\gamma\le2\) therefore has a sharp one-dimensional distinction at its lower endpoint.

### 5.1. Independence without a polynomial shift formula

Use \(y_n=q^{n^\gamma}\) for \(n\ge0\). The rescaled identity (HI1) still holds with \(q^{r|j|^\gamma}\), as does the triangular expansion (HI3) with this choice of \(y\): the tail ratio in the error bound tends to zero since \(\gamma>1\). We prove the needed lower-order independence directly.

For a positive word \(\mathbf r=(r_0,\ldots,r_l)\) consider the strict tail
\[
              T_{\mathbf r}(n)
                 =\sum_{n\le n_0<\cdots<n_l}
                              q^{\sum_i r_i n_i^\gamma}.
\]
A finite linear combination of these tails of weight at most \(m\), and of the constant, cannot be \(O(a^{-n}y_n^{m+1})\) unless all coefficients are zero. The nested sums \(H_w\) in §2 have the same property. Indeed subtracting each final prefix sum from its infinite limit recursively replaces it by a weak tail with the letters reversed and a sign \((-1)^{\mathrm{length}(w)}\), plus shorter tails and a constant. Splitting equal neighboring indices merges their letters by addition. This triangular change has only shorter terms apart from the indicated strict tail, and never increases weight.

For the tail assertion discard the constant by taking a limit. With \(k=\sum r_j\), \(s=\sum j r_j\), its term at \(n_j=n+j\) has size
\[
               q^{k n^\gamma+\gamma s n^{\gamma-1}+O(n^{\gamma-2})}.
\]
All other terms together are smaller by a factor \(O_{\mathbf r}(e^{-c n^{\gamma-1}})\), since increasing the indices by nonnegative offsets costs at least \(\gamma n^{\gamma-1}\) times the total offset. Select the smallest pair \((k,s)\) in lexicographic order having nonzero coefficients. Terms from larger pairs and the allowed overall error are exponentially smaller after factoring out \(q^{k n^\gamma+\gamma s n^{\gamma-1}}\).

For this selected pair the remaining leading combination is obtained by evaluating
\[
       \sum_{\mathbf r} c_{\mathbf r}
                      \exp\big(z^{2-\gamma} h_{\mathbf r}(z)\big)
                       \quad\text{at } z=1/n,
\]
where
\[
 h_{\mathbf r}(z)=-t z^{-2}
             \left[\sum_j r_j(1+jz)^\gamma-k-\gamma s z\right]
\]
is analytic near zero. The expression has an absolutely convergent expansion in powers \(u+(2-\gamma)v\) for \(u,v\) nonnegative integers. There are finitely many such pairs below every fixed exponent. After grouping equal powers, either there is a first nonzero coefficient giving polynomial size on the positive real axis, or the function vanishes identically there near zero. Exponential smallness forces the second case.

Consequently the selected combination of the functions
\(\exp(-t\sum_j r_j(x+j)^\gamma)\)
vanishes identically for all sufficiently large positive real \(x\). This is impossible for distinct lists of this same \(k,s\). To see this, pad by zeros to the same length and choose an index \(j\) distinguishing two lists. Continue along a loop about \(-j\) alone, then return to the positive ray. This multiplies the coefficient of the \(j\)-th power by \(\zeta=e^{2\pi i\gamma}\ne1\), leaving the other powers unchanged. Among the resulting groups indexed by \(r_j\), the one with largest \(r_j\) dominates exponentially, because its exponent contains the additional term \(t(1-\operatorname{Re}\zeta)r_j(x+j)^\gamma\) in real part. After division by the common extra factor in that group and the common \(k,s\) factor, the original subsum over this strictly smaller group is exponentially small. The preceding convergent expansion makes that subsum identically zero as well. Iteration yields a one-term identity, impossible. This proves independence and with it the claimed exponential word growth.

### 5.2. A quantitative rank bound for every superlinear exponent through two

A little more than superlinear growth holds. For \(1<\gamma<2\) and any
\[
                 0<\theta<\min(\gamma-1,1/2)
\]
we have
\[
                V(N)\ge c_\theta N^{(\gamma+1)/(\gamma+1-\theta)}
                            \quad\text{for all large }N.          \tag{HI8}
\]

Use the construction of §4.1 with \(n^\gamma\) in place of \(n^2\), and the two-letter lists \((k-s,s)\) for \(m\le k<2m\), \(1\le s\le B=\lfloor m^{\theta/(1-\theta)}\rfloor<m\). Write \(D=mB\), so \(B\asymp D^\theta\). Order the columns by decreasing \(k\) in groups of size \(B\), and take successive row indices \(n_i=D+i,\ 1\le i\le D\). Put
\[
    \delta(x)=(x+1)^\gamma-x^\gamma,\qquad
    \Phi_k(x)=t(k-1/2)x^\gamma .
\]
The leading entries are
\(a^{n_i}\exp(-\Phi_k(n_i)-t s\delta(n_i))\).
Their relative errors are at most \(C e^{-c D^{\gamma-1}}\), uniformly by the tail estimate after the first term of the one remaining sum. The operator Hilbert–Schmidt norms are at most \(C^{2m}\) by the same recurrence as before.

Pair each column group with the consecutive block of \(B\) rows of the same index. As in (HI6), choose potentials \(\eta_k\), constant within each group, so consecutive adjusted \(\Phi_k+\eta_k\) agree midway between their two adjacent blocks, starting at potential zero. Their sizes are \(O(mD^\gamma)\). At a row \(x=n_i\) of group \(k'\), the adjusted exponent of another group \(k\) exceeds that of \(k'\) by at least
\[
                  c D^{\gamma-1} d(x,k),
\]
where \(d(x,k)\ge1\) is distance to the nearest row of group \(k\). Indeed each derivative difference between consecutive groups is at least \(cD^{\gamma-1}\); integrating from the first separating midpoint nearest to group \(k\) gives at least half the claimed distance factor, and the other terms are nonnegative.

Scale each row by \(a^{-n_i}e^{\Phi_{k'}(n_i)+\eta_{k'}}\), and each column by \(e^{-\eta_k+t s\delta(x_k)}\) with \(x_k\) the first row in its own group. The change in exponent from this last \(\delta\)-normalization has magnitude at most
\[
                 C B D^{\gamma-2}\big(d(x,k)+B\big)
\]
by the derivative bound on \(\delta\), taking distance zero in the same group. Since \(B^2=o(D)\), all off-block entries are \(O(e^{-c' D^{\gamma-1}})\), and the errors within each diagonal block have the same bound.

The leading diagonal block is a Vandermonde array with powers \(1,\ldots,B\) of
\[
                      z_i=\exp[-t(\delta(n_i)-\delta(x_k))].
\]
These numbers are at most one, at least \(e^{-C BD^{\gamma-2}}\), and have spacing at least \(c D^{\gamma-2}e^{-C BD^{\gamma-2}}\) by the mean-value theorem. Lagrange interpolation, factoring off one power of \(z_i\), bounds each inverse norm by
\[
                \exp\big(C B\log D+C B^2 D^{\gamma-2}\big)
                                           =\exp(o(D^{\gamma-1})).
\]
The equality uses both strict inequalities on \(\theta\). Thus the error of the whole block approximation, at most \(C D e^{-c'D^{\gamma-1}}\) in norm, is negligible relative to the least singular value of the block diagonal. Undoing the scalings and using the operator synthesis bound proves
\[
                          s_D(J_{2m})\ge e^{-C mD^\gamma}.
\]
Take both parameters of [MT7](matrix-time.md) equal to
\(L=\lceil C'(mD^\gamma)^{1/(\gamma+1)}\rceil\).
The residual is below one for large \(C'\) since the distinct log multipliers are \(t j^\gamma\). Hence \(V(4m+4L)\ge D/3\). As \(L\asymp D^{1-\theta/(\gamma+1)}\), monotonicity and the growth of \(D\) with \(m\) give (HI8). For the endpoint \(\gamma=2\) the three-scale count in §4 gives the stronger power \(9/7\).

## 6. Higher-dimensional consequences

On any closed product of the circle with another connected compact Riemannian manifold, include the same two circle readings among the measured functions. The stationary law on this subalphabet is exactly the circle experiment. Every finite-dimensional reversible realization, or directed realization admitting a finite stationary preparation, would restrict to one of the forbidden models of §3. The stationary directed lower bound (HI8) or its ordinary-heat version also passes to the product by the subalphabet. The full measurement may separate the whole product by adding a separating finite family on the other factor.

Likewise any finite isometric quotient to which the two circle functions descend retains these obstructions by the equality of the lifted heat laws. For these corollaries it is enough that the indicated readings are linear combinations of the measured ones. They do not claim that the dimension exponent in the product is larger than the sum of the component dimensions.
