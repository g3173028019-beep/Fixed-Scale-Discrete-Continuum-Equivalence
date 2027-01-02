# Why a fixed local model cannot attain the single-cut constant

Use the flat-torus prediction experiment of [PC](predict.md). The real probability alphabet is trigonometric and its complex span contains all its support characters. The visible frequency lattice has rank \(d\ge1\), the tick is \(\tau>0\), the quadratic energy is \(Q\), and \(A,V\) are the homogeneous cubic cost and unit cost volume of (PC1). Write
\[
                         c_{\rm cut}=V(2\tau)^{-d/3}.
\]
For the stationary site probability \(\pi\), let \(N_\pi(e^{-u})\) be the least number of atoms carrying mass \(1-e^{-u}\). The single-cut lower constant \(c_{\rm cut}\) holds without any sparsity hypothesis, and the leading constant for a free mixture at that cut equals \(c_{\rm cut}\). A stationary local model obeys a stricter bound.

**Theorem HC.** In any one exact stationary countable Markov realization with ordinary site emissions, suppose at most \(D\) different successors have positive transition probability at the specified tick, including a possible hold. Then
\[
             \liminf_{u\to\infty}\frac{N_\pi(e^{-u})}{u^{d/3}}
                     \ \ge\ (1+\varepsilon_D)c_{\rm cut},
                            \qquad \varepsilon_D>0 .              \tag{HC1}
\]
Neither reversibility nor an indegree bound is needed. The result applies to the ordinary two-sided word experiment without a third independent branch. It applies to a single tick, hence also at the shortest tick of a prescribed compact positive interval. A separated placement with jump cap \(J\) at spacing \(a\) in \(n\) coordinates can use \(D\le (1+2J/a)^n\) by packing.

The proof uses two test lengths. Long strict-half tests prepare the full set of inexpensive frequencies. Short matrix products then test one fixed neighborhood of the middle observation. Products of mark matrices *without* an intervening gap are never assumed observed. Their use is justified by a rank-defect estimate when the retained site count is close to the predicted one. Sections 1 and 3 give the explicit choice \(\varepsilon_D=1/(12D-5)\); §2 is an independent two-step version.

In rank one, §5 proves a model-independent strict gap for every reversible exact realization even **without** a degree bound. In every rank, §7 shows that a sequence of finite directed stationary site-emitting models can attain the free leading coefficient for finite-word approximation when the model may change with the precision. The optimal coefficient over all exact local models with a prescribed degree is still open. In particular these lower bounds do not assert that the degree-dependent loss is itself optimal.

## 1. A nearly square two-sided compression

Fix \(0<\delta<1\). Let
\[
        F=F_u=\{p: 2\tau A(p)\le(1-\delta)u\},\qquad m=|F|.
\]
Then \(m\sim (1-\delta)^{d/3}c_{\rm cut}u^{d/3}\). For each \(p\in F\) take a signed complex cylinder test on the strict future with conditional expectation \(e_p\) at the present continuum state. By [PC6](predict.md) all can be taken of sup norm at most \(\exp((1-\delta/2)u/2)\) for large \(u\). The same tests on the reversed strict past have the same conditional expectations, by reversibility of the **continuum**. The hidden comparison need not be reversible.

Retain a set \(S\) of \(M=N_\pi(e^{-u})\) hidden sites, omitting sites of zero mass. Make \(M\)-by-\(m\) matrices \(U,V_0\) with entries the conditional future and reversed-past test values, respectively, at each retained hidden site times its square-root stationary mass. Let \(P\) denote the transition at this tick restricted to \(S\times S\) in counting coordinates, namely \(P(x,y)=\sqrt{\pi_x}\,P_{\rm prob}(x,y)/\sqrt{\pi_y}\). Fix one nonzero measured support frequency \(a\), let \(X\) be multiplication by \(e_a\) on the continuum and let \(D_a\) be the diagonal matrix of the corresponding complex linear combination of site likelihoods. Conjugate coefficients implement \(\overline D_a\) and \(X^{-1}\).

With \(\Pi\) the Fourier projection onto \(F\) and all compressed continuum matrices written on that space,
\[
 \begin{split}
             V_0^*U&=I+O(e^{-c_\delta u}),\\
             V_0^* P U&=\Pi K_\tau\Pi+O(e^{-c_\delta u}),\\
             V_0^* D_a U&=\Pi X\Pi+O(e^{-c_\delta u}),\\
             V_0^* \overline D_a U&=\Pi X^{-1}\Pi+O(e^{-c_\delta u}).
 \end{split}                                                      \tag{HC2}
\]
These are operator norm estimates. Before truncation the first identity pairs the two strict halves. The second leaves two consecutive middle positions unobserved and starts the future after the second one. The last two insert one ordinary letter at the common middle site. All four are observed word identities. Omitting the retained-site complement at either middle position costs at most \(2e^{-u}\) times the two sup norms and a fixed alphabet factor per entry, by stationarity. The polynomial factor \(m\) for matrix norm is harmless.

In particular \(M\ge m\). Put
\[
         V^*=(V_0^*U)^{-1}V_0^*,\qquad E=UV^*,\qquad r=M-m .
\]
Here \(V^*\) is a matrix and the earlier scalar \(V\) is the volume in \(c_{\rm cut}\). Then \(V^*U=I\), \(E\) is a projection of rank \(m\), and the last three estimates of (HC2) hold with this corrected left matrix as well. Its individual norm and the norm of \(E\) can be large.

For every fixed product \(B_1\cdots B_l\) of \(D_a,\overline D_a,P\), the matrix
\[
            V^* B_1\cdots B_l U
              - (V^*B_1U)\cdots(V^*B_lU)
\]
has rank at most \((l-1)r\). Indeed every insertion of \(E\) in place of \(I\) costs at most \(\operatorname{rank}(I-E)=r\) by telescoping. This is an **exact rank** statement. No estimate from an ill-conditioned similarity is made. The product of the individual compressions has exponentially small norm error compared with the corresponding product of the finite Fourier matrices, by (HC2) and their uniform norm bounds.

## 2. A Hankel matrix of two-step paths

Fix an integer \(k\ge2\). For \(0\le i,j<k\) put \(l=i+j\). Form the \(k\)-square array of \(M\)-square blocks
\[
                   \mathcal B_{ij}
                     =D_a^l P\overline D_a^{\,2l}P D_a^l .       \tag{HC3}
\]
The total rank of this array is at most \(D^2 M\). Indeed for every directed internal path \(x\to y\to z\) the contribution has nonzero entries only at \((i,x),(j,z)\), equal to
\[
         P(x,y)P(y,z)\,[\,d_a(x)\overline{d_a(y)}^{\,2}d_a(z)\,]^{i+j}.
\]
It is an outer product in the two row and column indices, even for a zero base when the zeroth power is one. Each starting vertex accounts for at most \(D^2\) paths. Thus the same rank upper bound holds after compression on the left and right by block-diagonal copies of \(V^*\) and \(U\).

In the continuum one has the exact identity
\[
           X^l K_\tau X^{-2l}K_\tau X^l
                           =e^{-2\tau Q(a) l^2} K_\tau^2 .       \tag{HC4}
\]
This uses \(Q(p+la)+Q(p-la)=2Q(p)+2l^2 Q(a)\). The matrix
\[
               H_{ij}=e^{-2\tau Q(a)(i+j)^2},\quad 0\le i,j<k ,
\]
is nonsingular, by removing positive row and column factors to obtain the Vandermonde matrix on the \(k\) distinct numbers \(\exp(-4\tau Q(a)i)\).

Restrict the two Fourier ends to
\[
                  F^\circ=\{p\in F:p+ja\in F
                                     \text{ for all }|j|\le2k\}.
\]
It contains \(m-o(m)\) indices by the cubic homogeneity and continuity estimate (PC4) of the cost, or by the zero-volume boundary and convergence of the lattice Riemann sums. On these columns every intermediate frequency in (HC4) stays in \(F\). Thus products of the three finite matrices in (HC2) give the restriction of \(H\otimes K_\tau^2\) exactly. Its smallest singular value is at least \(c_k e^{-C u^{2/3}}\), since \(|p|=O(u^{1/3})\) in \(F\). This dominates the \(O_k(e^{-c_\delta u})\) error for the array of products of individual compressions. That array therefore has rank at least \(k(m-o(m))\).

For each block the difference from the compression of (HC3) has rank at most \((4l+1)r\), including at \(l=0\). Summing over the blocks gives the explicit bound
\[
          k(m-o(m))\le D^2 M+ k^2(4k-3)(M-m).
\]
Consequently for any \(k>D^2\), after letting \(\delta\downarrow0\),
\[
   \liminf_{u\to\infty}\frac{N_\pi(e^{-u})}{u^{d/3}}
      \ \ge\ \left(1+\frac{k-D^2}{D^2+k^2(4k-3)}\right)c_{\rm cut}.
                                                                    \tag{HC5}
\]
Taking \(k=2D^2\) already proves HC. No microscopic site correspondence, lower bound on a nonzero transition, or prescribed geometry was used.

## 3. One-step strengthening and a linear edge deficit

There is no need to make the frequency weight independent of \(p\) in (HC4). Use instead the \(k\)-square block matrix
\[
                   \mathcal C_{ij}=D_a^{i+j}P\overline D_a^{\,i+j},
                        \qquad 0\le i,j<k .
\]
For each internal edge \(x\to y\) of \(S\) this has one outer-product contribution in the two indices, with power base \(d_a(x)\overline{d_a(y)}\). Thus
\[
              \operatorname{rank}\mathcal C
                        \le e(S):=\#\{(x,y)\in S^2:P(x,y)\ne0\}.
\]
The finite Fourier product on an interior frequency \(p\), with \(l=i+j\), has value \(e^{-\tau Q(p-la)}\) on that frequency. The scalar \(k\)-square matrix of values is
\[
           e^{-\tau Q(p)}\,
           \operatorname{diag}\big(e^{2\tau i B_Q(p,a)}\big)_{i<k}
           \big[e^{-\tau(i+j)^2 Q(a)}\big]_{i,j<k}
           \operatorname{diag}\big(e^{2\tau j B_Q(p,a)}\big)_{j<k}
\]
with \(B_Q\) the polarization and \(i,j\) integer indices. The middle matrix is an invertible Vandermonde up to fixed diagonal factors. On \(F^\circ\) the smallest singular value of the array is again at least \(c_k e^{-C_k u^{2/3}}\), sufficient for (HC2).

The rank defect of the whole compressed array can be bounded jointly. Write \(A=V^*D_a U,\ A'=V^*\overline D_a U,\ T=V^*P U\). In a given block first replace \(V^*D_a^l\) by \(A^l V^*\). The exact difference is
\[
          \sum_{s=0}^{l-1} A^s V^*D_a(I-E)D_a^{l-1-s}.
\]
Its column space lies within the sum of the ranges of \(A^s V^*D_a(I-E)\) over \(s<l\). Across an entire block row \(i\), even after right multiplication by the remaining factors, the joint range costs at most \((i+k-1)r\) dimensions. In the same way replacing \(\overline D_a^l U\) by \(U(A')^l\) costs at most \((j+k-1)r\) dimensions across a block column \(j\), by transposition. The remaining blocks are \(A^l T(A')^l\). Consequently
\[
                   k(m-o(m))\ \le\ e(S)+3k(k-1)(M-m).            \tag{HC6}
\]
One can also include the boundary frequencies by using the smaller count \(|F^\circ|\) on the left. Both replacements are exact in rank, and the later estimate of the compressed products uses only their bounded norms.

With \(e(S)\le DM\), choosing \(k=2D\) gives
\[
             \liminf_{u\to\infty}\frac{N_\pi(e^{-u})}{u^{d/3}}
                         \ \ge\
                     \left(1+\frac{1}{12D-5}\right)c_{\rm cut}.   \tag{HC7}
\]
Here the bound \(1/(16D)\) in the introduction is conservative. More generally if a sequence of retained probability sets attains the free leading constant, then their **internal average number of outgoing edges tends to infinity**, by (HC6) at every fixed \(k\) and then \(\delta\downarrow0\). This remains an obstruction for graphs with unbounded maximum degree but uniformly bounded internal edge density.

## 4. Counting the edge density needed at a given accuracy

The previous proof can retain quantitative remainders in the preparation cost. Put \(R=u^{1/3}\), \(m_0=c_{\rm cut}R^d\). The following estimate permits unbounded degree. Take any finite set \(S\) carrying stationary mass at least \(1-e^{-u}\); write \(M=|S|\). When \(M\le2m_0\), there are constants depending only on the original experiment such that, for large \(u\),
\[
              \frac{e(S)}{M}\ \ge\
           \frac{c}{(M/m_0-1)_+ + 1/R}.                         \tag{HC8}
\]
Thus an additive \(O(R^{d-1})\) error at the free rank requires at least order \(R\) internal neighbors on average. The statement is simultaneous in the choice of models and sets.

### 4.1. A uniform discrete path bound

In (PC6) the dual tests can be chosen with
\[
                  \log\|g_p\|_\infty\le
                          \tau A(p)+C(1+|p|)^2 .                 \tag{HC9}
\]
To verify this, choose a path of cost at most \(A(p)+1\) in (PC1). Its cost on every prefix ending at \(x\) is at most \(A(x)+1\), by replacement of the prefix. The radial lower and upper bounds on \(A\) therefore bound the maximal path radius by \(C(1+|p|)\). Replace the prefix through its last visit to the unit ball by a straight line to that point, at bounded cost and duration. Thereafter the time in a shell \([2^j,2^{j+1}]\) is \(O(2^j)\): use the prefix bound at the last visit there and the lower bound \(c2^{2j}\) on the cost per time in the shell. Thus the modified duration is \(O(1+|p|)\). One may pad at the origin to integral duration.

Write each unit interval's displacement as a convex combination \(\sum_s a_{\ell,s}s\) of the finite measured increments. Round to a single increment per interval with bounded cumulative error. Keep deficits initially zero, add \(a_{\ell,s}\) to each and subtract one from a largest current value, choosing that increment. After each subtraction the deficits sum to zero and are at least \(-1\), since before subtraction the largest is positive. Thus they stay bounded by the alphabet size. The rounded path stays within bounded distance at all integer times and misses the lattice endpoint by a bounded lattice vector, corrected by boundedly many measured steps since the increments generate the lattice. Each time interval changes the sampled quadratic cost from the continuous integral by \(O(1+|p|)\); the final correction costs \(O((1+|p|)^2)\). This proves (HC9) by the signed preparation of PC, the alphabet cost adding only \(O(1+|p|)\).

Take the window \(F=\{p:2\tau A(p)\le u-LR^2\}\) for a sufficiently large **fixed** \(L\). By the Lipschitz estimate for \(A\) at radius \(O(R)\) in PC §1, thickening by one lattice parallelepiped changes the cost by \(O(R^2)\). Volume comparison and cubic homogeneity give \(m=|F|=m_0+O(R^{d-1})\). The argument of §1 now gives (HC2) on these matrices with norm error at most \(e^{-C_1 R^2}\) for **any prescribed fixed** \(C_1\), taking \(L\) large enough. In particular \(M\ge m\).

### 4.2. A multidimensional array

Choose \(d\) linearly independent measured frequencies \(a_l\) and use \(i,j\in\{0,\ldots,k-1\}^d\). Write \(J=k^d\), \(s_i=\sum_l i_l a_l\), and \(D_i=\prod_l D_{a_l}^{i_l}\) using the same fixed order. Use the array
\[
                        D_i\overline D_j P\overline D_i D_j .
\]
This preserves the edge-rank upper bound \(e(S)\): each edge contributes in the two block indices the product of \(d_i(x)\overline{d_i(y)}\) and its conjugate expression for \(j\). No cancellation of a hidden diagonal against its conjugate is assumed.

When compressing, the left products in a block row have at most \(2J\) possible prefixes immediately before a letter: those within the fixed \(D_i\), and those extending it by a proper prefix of some \(\overline D_j\). Proper prefixes are specified by their exponent vectors using the ordered letters. The analogous right suffix bound holds in a fixed block column because \(D_j\) is rightmost. Applying the telescoping argument of §3 with those prefixes and suffixes costs at most \(4J^2(M-m)\) ranks. The compression of the middle \(P\) is used unchanged. The norm error from replacing products of the individual compressions by their Fourier versions is at most \(e^{-C_1 R^2/2}\) for large \(R\), uniformly for \(k\le c_2 R\) with \(c_2\) small: there are \(O(k)\) letters of norm at most \(1+e^{-C_1R^2}\) in each product and a polynomial number of blocks.

On the frequencies any two such paths can visit within distance \(C k\) of the input. Use only the interior having all this neighborhood in \(F\), of size at least \(m/2\) for all large \(R\) by taking \(c_2\) small and using the same cost comparison. The matrix on such a frequency \(p\) is
\[
                    \big[e^{-\tau Q(p-s_i+s_j)}\big]_{i,j}.
\]
After extracting \(e^{-\tau Q(p)}\) and the diagonal row and column factors \(e^{\pm2\tau B_Q(p,s_i)}\), what remains is the positive Gaussian matrix \([e^{-\tau Q(s_i-s_j)}]\). Its least eigenvalue is at least the minimum of the positive torus heat density at time \(\tau\), by integrating the squared modulus of the corresponding character combination against that density. The extracted factors cost at most \(e^{C R^2}\) in inverse norm, with \(C\) independent of \(k,L\). Choose \(C_1\) accordingly. The resulting lower bound is
\[
                    J m/2\ \le\ e(S)+4J^2(M-m)
                                 \qquad (1\le k\le c_2 R).       \tag{HC10}
\]
If \(\Delta=(M/m_0-1)_+ +1/R\) is small, take \(J=k^d\) comparable to \(c_3/\Delta\), with \(c_3\) a sufficiently small fixed constant. The rank loss is then at most \(Jm/4\) since \(M-m\le C\Delta m\). The condition on \(k\) is satisfied since \(\Delta\ge1/R\). When \(\Delta\) is bounded below, take \(k=1\): the compression of \(P\) alone already has rank \(m\) by (HC2) and the lower bound on the heat eigenvalues in this window. These estimates prove (HC8).

## 5. A universal strict gap on the circle under reversibility

The hidden degree in HC need not be bounded in visible dimension one if the model is reversible. A new issue here is that very dense groups of sites may be assigned almost the same mass. We first prove that a definite proportion of sites cannot all be hidden in such groups.

**Theorem HR.** In the visible rank-one experiment of PC there is \(\epsilon_*>0\), depending on the fixed frequency alphabet and tick but **independent of the model and its degree**, such that every reversible stationary countable realization satisfies
\[
            \liminf_{u\to\infty}\frac{N_\pi(e^{-u})}{u^{1/3}}
                         \ \ge\ (1+\epsilon_*)c_{\rm cut}.        \tag{HC11}
\]
Only one tick and all ordinary words are used, with no geometric hypotheses. The estimates below are uniform and thus also apply to different exact reversible realizations selected at successive precisions.

### 5.1. Empty intervals of logarithmic mass are impossible

Write \(K=K_\tau\), \(S_0\) for the fixed measured increment set, and use \(P\) for the full self-adjoint hidden transition in counting coordinates. By the reversible-half isometry let \(U_p\) be the counting-coordinate image of \(e_p\). These are orthonormal and \(U_0=\sqrt\pi\). More explicitly, the preparation of PC6 for each \(p\) has these hidden conditional values after multiplication by \(\sqrt\pi\): their Gram is the continuum Gram by pairing the reversed strict past with the future. The same argument identifies any two preparations with the same image. Prepending a measured increment \(a\in S_0\) and one step gives
\[
          P U_p=\lambda_p U_p,\qquad
          P D_a U_p=\lambda_{p+a} U_{p+a},\qquad
                       \lambda_p=e^{-\tau Q(p)} .                \tag{HC12}
\]
Use the conjugate hidden letter for \(-a\). Put \(C_f=\max_{a\in S_0}\|D_a\|\), bounded by fixed alphabet coefficients.

For any diagonal indicator \(H\) of a site set define \(g(p)=\langle U_p,H U_p\rangle\). Then
\[
         |g(p+a)-g(p)|\le C_f
                (\lambda_p^{-1}+\lambda_{p+a}^{-1})\|[P,H]\| .   \tag{HC13}
\]
Indeed in the expression for \(g(p+a)\) replace the right \(U_{p+a}\) by \(\lambda_{p+a}^{-1}P D_a U_p\), commute \(P\) through \(H\) and apply it to the left eigenvector. This gives \(\langle U_{p+a},H D_aU_p\rangle\) up to the indicated error. The same expression results from \(g(p)\) by using \(-a\) on the left, because \(H\) and \(D_a\) commute. This comparison adds errors along a path instead of multiplying successive inverse heat factors.

Set \(R=u^{1/3}\) and \(m_0=c_{\rm cut}R\). It suffices to consider a retained set \(S\) of mass at least \(1-e^{-u}\) and size \(M\le2m_0\). There are more than \(4m_0\) frequencies reachable from zero by paths of length \(C R\) staying within \(|p|\le C R\), since the measured shifts generate the visible lattice. Enlarge a constant \(C_0\) so that the inverse heat factors on these paths are bounded by \(e^{C_0 R^2}\), also including the cost window of §1 and its fixed-width neighborhoods for large \(R\).

Take \(W=L R^2\) with a fixed \(L>4C_0+4\), and bins
\[
               jW\le -\log\pi_x <(j+1)W .
\]
Every bin with \(j\ge1,\ (j+1)W\le u/2\) must be occupied. If one were empty, let \(H\) retain \(-\log\pi_x<jW\). Its sites belong to \(S\). The discarded mass is at most \(M e^{-(j+1)W}+e^{-u}\), so \(g(0)=1-o(1)\). For the off-diagonal transition block,
\[
          \|[P,H]\|^2\le
             \sum_{x\in H,\ y\notin H} |P(x,y)|^2
                \ \le\ e^{jW}\,\pi(H^c)
                \ \le\ M e^{-W}+e^{-u/2}.                       \tag{HC14}
\]
Here membership in \(H\) means the selected set. For the middle bound use reversibility to write the entry as \(\sqrt{\pi_y/\pi_x}\,P_{\rm prob}(y,x)\), and sum the squares of a stochastic row. By (HC13) all the indicated \(4m_0\) or more frequencies have \(g(p)=1-o(1)\). This contradicts Bessel's inequality \(\sum_p g(p)\le\operatorname{rank}H\le2m_0\).

### 5.2. Sparse effective edges on many rows

There are at least \(c_1 m_0\) occupied bins just identified for some fixed \(c_1>0\). All their sites belong to \(S\). Write \(n_j\) for the counts in \(S\) at all bins, including the others. The sum of \(n_{j-1}+n_j+n_{j+1}\) over the indicated bins is at most \(3M\). Thus for a fixed integer \(B\), at least \(c_2 m_0\) sites in \(S\) have at most \(B\) members of \(S\) in their own and the two adjacent bins. For example choose \(B>12/c_1\) and \(c_2=c_1/2\), decreasing it for rounding if needed.

Truncate the restricted matrix \(P|_{S\times S}\) by keeping only pairs of equal or neighboring bins. Each removed counting entry is bounded by \(e^{-W/2}\) since reversibility bounds it by the square root of the smaller-to-larger mass ratio. The matrix norm cost is at most \(M e^{-W/2}\). In (HC2) the two restricted test matrices now coincide by reversibility and are contractions by (HC12). Thus the replacement costs at most \(2M e^{-W/2}\) in the corrected compressions of §1. This is negligible compared with the smallest singular value needed in §3. For fixed \(k\) that singular value is at least \(e^{-2C_0 R^2}\) at large \(R\), with a suitable initial enlargement of \(C_0\), since the Vandermonde and the fixed-\(k\) linear-in-\(R\) exponents are lower order. The choice of \(L\) precedes that of \(B,k\).

Apply the array of §3 to this truncated transition. In the \(k\) rows over each physical source \(x\), its rank is at most the smaller of \(k\) and the number of its retained outgoing edges, by the single-edge factorization. With \(k=2B\) the total rank is at most \(kM-(k-B)c_2 m_0\). On the other hand the lower bound and the joint rank-defect estimate of §3 still apply. Consequently
\[
        k(m-o(m))\le kM-(k-B)c_2 m_0+3k(k-1)(M-m).
\]
Let \(\delta\downarrow0\) after taking the lower limit as \(u\to\infty\). Then (HC11) holds with any positive \(\epsilon_*\) smaller than
\[
                      \frac{(k-B)c_2}{k+3k(k-1)} .
\]
No uniform bound on the actual hidden degree was used. This proves HR.

## 6. What changes if the model may vary with the precision

Here is a comparison with finite stationary approximations. Fix a positive integer block length \(L(u)\) with \(L(u)/u^{1/3}\to\infty\) and \(\log L(u)=o(u)\). Let \(m(u)\) be the least number of states in a stationary ordinary site-emitting Markov model whose length-\(L(u)\) distribution has total variation error at most \(e^{-u}\). The model can depend on \(u\). Denote by \(\mathcal B=\{p:A(p)\le1\}\) the cost body in the visible real lattice space, and let
\[
           \Delta_{\rm pack}=\inf\{\,\operatorname{covol}(\Gamma):
                    \mathcal B+\Gamma\text{ have disjoint interiors}\,\}
\]
over all full-rank real lattices, in the volume convention of PC. The body is symmetric and convex. Indeed candidate paths may wait at the origin at zero cost until their durations agree, then pointwise convex combinations are admissible with no greater than the weighted average cost. Hence \(A\) is convex and \(A^{1/3}\) is the norm with this unit ball.

**Theorem HA.** One has
\[
 c_{\rm cut}\ \le\ \liminf_{u\to\infty}m(u)/u^{d/3}
       \ \le\ \limsup_{u\to\infty}m(u)/u^{d/3}
       \ \le\ \Delta_{\rm pack}(2\tau)^{-d/3}.                   \tag{HC15}
\]
The upper model is reversible with strictly positive transition matrix and ordinary site likelihoods. In particular on the circle the asymptotic is **exactly the free leading constant**, in contrast with (HC11) for a single exact countable chain. For the finite comparison the hidden degrees of asymptotically optimal models must diverge, even on the directed side. The packing upper bound is not asserted optimal for general non-tiling bodies.

The lower bound follows directly from PC6, or (HC9): the strictly separated two halves of lengths \(O(u^{1/3})\) suffice to obtain an identity test matrix of size \((1-o(1))c_{\rm cut}u^{d/3}\) with admissible sup costs. The absolute total variation error instead of discarding a tail has the same effect on that matrix. The proof of HC7 also applies to the entire finite model with its full vertex set. The only change in (HC2) is this total variation error, including the tests with two unobserved middle positions and the single inserted letter. No statement of (HC12) for approximate models is used.

### 6.1. A period lattice and positive finite-grid heat

Fix a packing lattice \(\Gamma\) and let \(R\) tend to infinity. Use lattice coordinates for the original frequency lattice \(\Lambda\). Round a basis matrix of \(R\Gamma\) entrywise to integral coordinates, obtaining a sublattice \(\Lambda_R\subset\Lambda\) of index
\[
                           |\Lambda/\Lambda_R|
                            =R^d\operatorname{covol}(\Gamma)+O(R^{d-1}).
\]
Every nonzero period has cost norm \(A^{1/3}\) at least \(2R-C\): the linear map from \(\Gamma\) to \(\Lambda_R\) is \(R I+O(1)\) and nonzero original periods have norm at least two. In the finite frequency group put
\[
              \ell(r)=\min_{p\bmod\Lambda_R=r} A(p)^{1/3}.
\]
Choose a minimizing representative \(p_r\) for each \(r\), preferring the smallest \(Q\) among ties. Thus \(Q(p_r)=Q(p_{-r})\). For some fixed \(C_0\) every residue in \(\ell(r)<R-C_0\) has a unique minimizing representative; moreover two such residues differing by a measured increment differ by the **literal** increment in these representatives. This follows from the period lower bound and the triangle inequality, choosing \(2C_0>C+\max_{a\in S_0} A(a)^{1/3}\). The function \(\ell\) changes by at most this last maximal step norm.

On the finite dual subgroup of torus points, use uniform masses and the Fourier multipliers \(e^{-\tau Q(p_r)}\). These define a real symmetric positive semidefinite stochastic step with strictly positive entries for all large \(R\). Indeed the kernel relative to uniform measure at grid points differs from ordinary heat by at most the absolute Fourier sum over the omitted frequencies, all of cost norm \(\ge R-C_0\). The sum tends to zero by the Gaussian bound, and the full kernel has positive minimum. Read the original likelihoods at those points. The finite kernel upper and lower bounds and the letter integrals are uniform for large \(R\), since the finite support frequencies are eventually distinct and the grid average is exact for each letter.

### 6.2. Uniform damping at the seam of the period cell

The normalized future Fourier coefficients in the finite model satisfy
\[
        \sup_{w}\frac{|\widehat a^{\,R}_w(r)|}{\nu_R[w]}
             \le \exp(-\tau R^3+o(R^3))
                      \qquad(\ell(r)\ge R-C_1) ,                \tag{HC16}
\]
for each fixed \(C_1\). Here \(a_w^R\) is the conditional probability of a strict-future word and \(\nu_R\) is its law. Indeed the backward recursion of PC §2 applies modulo the lattice with a uniform factor per step. Starting at any such residue, fix a small \(\epsilon>0\) and follow \(\lceil C_\epsilon R\rceil\) backward steps, padding a shorter word with blanks. If the path avoids \(\ell\le\epsilon R\), its accumulated quadratic cost is at least \(R^3\) by norm equivalence and a sufficiently large \(C_\epsilon\).

Otherwise consider the portion up to the first visit to \(\ell\le\epsilon R\). Start this portion anew just after the last earlier residue outside \(\ell<R-C_0\), or at the initial residue if there is none. Its new start still has cost norm at least \(R-O(1)\) because the step norm is bounded. All its increments now lift literally. Reverse it, prepend a path to the small endpoint costing at most \(\epsilon^3 R^3+1\), and interpolate linearly along the reversed steps. The sampled cost differs from that integral by \(O_\epsilon(R^2)\), since each interpolated segment changes the quadratic by \(O(R)\). The defining minimum \(A\) therefore forces the sampled cost to be at least \((1-\epsilon^3)R^3-O_\epsilon(R^2)\). The branching and normalizing factors over the chosen steps cost only \(\exp(O_\epsilon(R))\). This gives (HC16) by sending \(\epsilon\) to zero after the large-\(R\) bound.

### 6.3. Telescoping across the seam

Let \(I_R\) send the finite character at \(r\) to the ordinary character at \(p_r\). Put \(A_i=K_\tau M_{f_i}\), \(A_i^R=K_R M_{f_i|_{\rm grid}}\). The matrix of \(I_R A_i^R-A_i I_R\) has \(O(R^d)\) entries bounded by a fixed constant. Every nonzero entry has source \(\ell(r)\ge R-C_1\) and output \(A(p)^{1/3}\ge R-C_1\), with a common fixed \(C_1\). Indeed away from that strip the frequencies and their measured shifts are chosen literally, and the heat multipliers agree. At a failure of literal lifting, both endpoints have the required lower bounds by the triangle inequality.

Telescope the difference of the continuum and finite word products, inserting this matrix once between a continuum prefix and a finite suffix, and pair with the constants. The suffix costs its finite probability times (HC16). The adjoint prefix on the constant has the same estimate with its continuum probability by (PC5). Here its outer multiplication is unheated, which shifts by only a bounded frequency before the strict-future estimate, with normalization bounded by the heat minimum. An empty end contributes zero in the boundary strip. Summing absolute values over all words at a given insertion position uses only the sum of the prefix probabilities, the sum of the suffix probabilities and the fixed number of choices for the central letter. Thus total variation through any length \(L\) is at most
\[
                         L\exp(-2\tau R^3+o(R^3)).
\]
Choose \(R=((1+\epsilon)u/(2\tau))^{1/3}\), use the assumed length bound, and let \(\epsilon\downarrow0\). Taking the infimum over packing lattices proves HA. In dimension one intervals tile by translations, so \(\Delta_{\rm pack}=V\).

## 7. The free coefficient for finite directed approximations in every dimension

There is a way to remove the packing loss in HA for ordinary **directed** state emissions, without changing the signed half-test lower bound. The key is to use different input and output coordinates for the finitely many corrections. The extra coordinates can have zero contribution to the blank even while correcting a marked matrix.

**Theorem HB.** For the entire trigonometric class of PC, including likelihoods with zeros, the finite approximation problem in §6 has
\[
                        m(u)\sim c_{\rm cut}u^{d/3}.               \tag{HC17}
\]
The approximating Markov transitions are strictly positive, with uniform lower and upper bounds relative to destination stationary mass. There is one site readout, not a readout on edges. These models are allowed to change with \(u\); their degrees grow. Reversibility is not needed in this upper bound.

### 7.1. Exact finite sections and the role of the seam

Let \(F=R\mathcal B\cap\Lambda\), retaining both members of each conjugate pair. Its size is \(m=V R^d+O(R^{d-1})\). On this finite Fourier space put \(K_F e_p=e^{-\tau Q(p)}e_p\) and \(A_i=\Pi_F M_{f_i}\Pi_F\). In the real form the basis consists of the unit and normalized sine and cosine pairs. We will construct two real matrices \(U,V_1\) with \(m\) columns and \(m+o(m)\) rows, positive probability weights \(\pi\), and diagonal site likelihoods \(D_i\), such that
\[
      U e_0=V_1 e_0=\sqrt\pi,\qquad
      V_1^*U=I,\qquad V_1^*D_i U=A_i,\qquad
      c\le\frac{(U K_F V_1^*)_{xy}}{\sqrt{\pi_x\pi_y}}\le C .     \tag{HC18}
\]
Consequently \(U K_F V_1^*\) in counting coordinates is a stationary stochastic transition. The first three identities give every finite-section word exactly by telescoping the latent factors. The last inequality is the pointwise positivity assertion. It uses that the seam corrections will affect only frequencies of norm at least \(\log R-O(1)\).

Take \(h=\lceil\log R\rceil\) and an odd integer \(b\asymp\sqrt R\). Use lattice coordinates throughout and let \(L\) be a fixed upper bound on all measured frequency sup norms, at least one. Take the low cube \(|p|_\infty\le h\). Tile the full lattice by disjoint cubes of side \(b\) centered at \(b j,\ j\in\mathbb Z^d\), with offsets \(s\) satisfying \(|s|_\infty\le(b-1)/2\). Keep as main cubes all those entirely contained in \(F\), except the central one. They come in opposite pairs. Uncovered points of \(F\) number \(O(b R^{d-1}+b^d)\): any noncentral unfilled cube touching \(F\) is within a cost-norm strip of width \(O(b)\) about its boundary, by norm equivalence. In each main cube declare the modes with \(|s|_\infty\le h+L\) unused for the moment. All other modes in the main cubes are called active.

### 7.2. A nearly square array of Fourier evaluations

For each opposite pair of main cubes use two copies of the uniform \(b^d\)-point product torus grid. Put half the total probability uniformly on all these main grid sites. The other half will be used later. At every main site having grid point \(y\), put \(D_i=f_i(y)\). On every site, main or extra, the preliminary low columns of both matrices are \(\sqrt{\pi_x}e_p(y)\) for the low frequencies. In the complex notation the negative frequency column is always the conjugate of the positive one.

Choose one cube of each pair. For an active frequency \(p=b j+s\) of this chosen cube put the following column in both matrices, supported only on these two grid copies:
\[
           (2 b^d)^{-1/2}e_s(y),\qquad
                    i_{\mathbb C}(2 b^d)^{-1/2}e_s(y)
\]
on the two copies respectively, with \(i_{\mathbb C}=\sqrt{-1}\). Use the conjugate column at \(-p\). Other high columns are at present zero. Passing back to the real Fourier basis gives real matrices. Within one chosen cube the active columns are orthonormal by finite Fourier orthogonality. The two copies make the pairings between opposite chosen signs vanish even with a mark inserted, since the two phase factors in that pairing square to opposite signs. No marked or unmarked pairing between low and active columns survives: the omitted central offsets leave a gap of \(L\) even modulo \(b\). The low-low contribution on the main sites is exactly one half of the required matrices by quadrature.

Within each single cube, the marked entries between active frequencies are exactly the Fourier coefficients of the marks taken modulo \(b\). The possible differences from \(A_i\) are confined to the width-\(L\) faces of the cubes, where cyclic aliasing can occur or two neighboring frequencies may lie in different cubes. Missing high columns give further errors on their incident pairs, including the low-high pairs at the boundary of the low cube. There are \(O(1)\) possible erroneous pairs per affected frequency, by finite support of the marks. This property survives realification up to a fixed factor.

If the remaining sites contribute just the other half of the low-low matrix, the residual real matrices \(E_i\) to obtain \(A_i\) therefore have bounded entries, and the union of their nonzero ordered pairs has size
\[
                  P=O\!\left( b R^{d-1}+b^d+
                             m/b+m(h+L)^d/b^d\right).            \tag{HC19}
\]
In particular \(P(1+h)^d=o(m)\). At every such ordered pair both basis frequencies have norm at least \(h-L\): an interaction with a lower frequency would be entirely in the exact low cube. The sum of the residuals over letters includes the missing high diagonal of the identity. We correct that at the same time.

### 7.3. Correcting each ordered pair without a covariance budget

Use \(q\) present letters and omit the trivial one-letter case. Take a common low quadrature grid of size \(O((1+h)^d)\), exact for all low pair products with one mark, for example a product grid of side \(>2h+2L+1\). Denote its expectation by \(\mathbb E_y\), \(\bar f=\mathbb E_y f(y)\). Set
\[
                  \gamma(y)=\tfrac12\min_i f_i(y).
\]
The mean \(\bar\gamma=\mathbb E_y\gamma(y)\) is bounded below independently of large \(R\), since a finite family of nonzero nonnegative real analytic trigonometric polynomials is simultaneously positive on an open set, and the grid sums converge. No individual positive minimum is required.

For each erroneous real ordered pair \((a,b')\) decompose its desired vector of entries as
\[
             (E_i(a,b'))_i=c_0\bar f
                      +\sum_{j=1}^{q-1}c_j\bar\gamma
                                               (\mathbf e_j-\mathbf e_q).
\]
The coefficients are bounded, by summing first and then using the lower bound on \(\bar\gamma\). Give each of these \(q\) terms its own finite group with the common low quadrature and independent symmetric signs \(Z,Z'\). Distribute the other half of the total site probability equally among the groups, using the product conditional law within each; denote a group's mass by \(p_*\). An extra unmodified group may be included to avoid empty sums. At every such group use the preliminary low columns just specified, and zero preliminary high columns.

* For the \(c_0\) group retain the marks \(f(y)\), and add \(\sqrt{\pi_x}(c_0/p_*)Z\) to column \(a\) of \(V_1\) and \(\sqrt{\pi_x} Z\) to column \(b'\) of \(U\).
* In group \(j>0\) put the probability vector
\[
                       f(y)+\gamma(y)ZZ'(\mathbf e_j-\mathbf e_q).
\]
Add \(\sqrt{\pi_x}(c_j/p_*)Z\) to column \(a\) of \(V_1\) and \(\sqrt{\pi_x} Z'\) to column \(b'\) of \(U\).

The marks are nonnegative and sum to one, and their conditional mean over signs is the original \(f(y)\). All individual corrections have zero mean with and without a mark, so no unintended cross term with a preliminary column survives. The product of the two corrections contributes exactly its assigned vector on the single ordered pair by sign orthogonality. This remains true if a corrected column was among the low ones, or the two column indices agree. No correction touches the unit for large \(R\). Thus all the moment identities of (HC18) hold, including the blank identity by summation.

The main grid size is at most \(m\), and the extra cost is \(O((1+P)(1+h)^d)=o(m)\). All individual entries divided by the square root of the site probability are polynomially bounded in \(R\), by the finite sizes, \(p_*^{-1}=O(1+P)\) and the bounded coefficients. In the proposed transition, after dividing by both square-root weights, all frequencies \(|p|_\infty<h-L\) contribute precisely the corresponding low heat sum at the two grid nodes. Every other term costs at most a polynomial in \(R\) times \(\exp(-c(h-L)^2)\) even after summation. This tends uniformly to zero. The low heat sum converges uniformly to a kernel bounded above and strictly away from zero. This proves the last part of (HC18), with constants independent of \(R\).

### 7.4. The sharp total-variation estimate

Use the exact finite chain of (HC18) and denote its word probabilities by \(\nu_F[w]\). For a strict-future word \(w\), let
\[
           a_w^F=K_F A_{w_1}\cdots K_F A_{w_l}e_0 .
\]
Its vector of hidden conditional probabilities in counting coordinates is \(U a_w^F\). The last inequality in (HC18) gives
\[
                 c\,\nu_F[w]\sqrt\pi\le U a_w^F
                                 \le C\,\nu_F[w]\sqrt\pi
\]
entrywise by conditioning on the first hidden transition. The empty word also satisfies such bounds. Applying \(V_1^*\) and using the polynomial entry bounds shows that every Fourier coefficient of \(a_w^F\) is bounded by \(\operatorname{poly}(R)\nu_F[w]\) uniformly in the word. Moreover \(\nu_F[iw]\ge c\,\nu_F[i]\nu_F[w]\), and each present letter integral is unchanged by (HC18).

The recursion of PC §2 now bounds each coefficient with \(A(p)^{1/3}\ge R-C_4\) by
\[
                \nu_F[w]\exp(-\tau R^3+o(R^3)).
\]
Indeed its paths are ordinary frequency paths with terms leaving \(F\) deleted. Iterate for \(O_\epsilon(R)\) steps, padding by blanks if necessary. Every surviving path incurs cost at least \((1-\epsilon)R^3\) for large \(R\) by the reverse path estimate of PC §1. The polynomial terminal loss and the fixed exponential per-step factors give the claimed rate. No positivity of the compressed multipliers as kernel matrices is used in this recursion.

The isometric inclusion of the finite Fourier space into the full one fails to intertwine \(K_F A_i\) with \(K_\tau M_{f_i}\) only on the bounded-width seam of \(F\), since \(A_i\) is the literal compression. The argument in §6.3 bounds the total variation on length \(L\) by
\[
                        L\exp(-2\tau R^3+o(R^3)).
\]
Choosing \(R\) as there gives the upper constant \(V(2\tau)^{-d/3}\). The lower bound of HA proves (HC17). The distinction is now explicit: a sequence of finite directed stationary models realizes the single-cut constant for these finite-precision experiments, but any one bounded-degree model realizing the exact infinite family of words pays a strict excess in the number of heavy states.
