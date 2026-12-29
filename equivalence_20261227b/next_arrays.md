# How many rows does an exact fifth compression require?

For a residual set of smooth metrics, one measured multiplier on \(N\) positive energy lines carries \(N(N+1)/2\) algebraically independent entries. This gives a quadratic lower bound on the number of occupied slots of any finite-support realization by bounded-degree heat and measurement matrices. The proof allows hidden multiplicities, nonorthogonal or singular changes of rows, several factorizations and arbitrary placement. Only one heat equation on the measured inputs is used. No commutation on hidden states is required.

In dimension four a dyadic shell of energy \(E\) has \(N\asymp E^2\) lines. The [FS](four_sharp.md) shell uses \(O(E^3)\) slots. Even many differently factored copies cannot yield the missing fifth compression on generic metrics if their aggregate occupied size after the changes of rows is \(o(E^4)\). There is also a lower bound when the output has infinite support but only a small number of independent directions leave a finite set. The estimates are exact dimension counts, separate from the magnitude estimates of [TE](mixed_two_escape.md) and the operator-norm obstructions of [RB](end_rank_blocks.md).

## 1. Algebraic independence of the tested entries

Let \(L\) be the nonnegative Laplacian on a fixed closed connected smooth manifold of dimension \(d\ge2\), and \(\phi_1,\phi_2,\ldots\) a real orthonormal list of its positive-energy eigenfunctions in increasing order for probability volume. Take \(f=\phi_1\). Write
\[
            m_{ij}=\int f\phi_i\phi_j\,d\mu,\qquad 1\le i\le j .
\]
On a residual set of smooth metrics the spectrum is simple and the entire family \((m_{ij})_{i\le j}\) is algebraically independent over \(\mathbb Q\). Indeed, for any finite index set, the cubic monomials \(f\phi_i\phi_j\) are distinct at distinct unordered pairs. By [the moment submersion theorem ET](../dimensions_20261227/generic_transversality.md) their integral map is locally onto on an open dense subset of the simple-prefix region. For a nonzero rational polynomial of the finitely many integrals, its zero set has empty interior there. To account for all sign conventions take the finite product of the polynomial over changes of the eigenfunction signs. This is still a nonzero polynomial and its vanishing is independent of the local choice of signs. The complement is relatively open and dense in that open dense submersion region, hence open and dense in the full metric space. Intersect over finite lists and rational polynomials. The data avoid every nontrivial rational polynomial relation, before choosing any graph or row factorization.

In particular \(m_{1j}\ne0\) for every \(j\ge1\) and \(\int f^2=1\). Thus \(f^2\) is cyclic under the positive powers of each fixed heat operator. Polynomial approximation with zero constant term on its compact spectrum extracts every positive multiplier projection. In a reversible comparison through five with bounded probe \(g\), the pair Gram and central-letter identities give an isometry \(U\) of the full smooth space such that
\[
               P_t U=Ue^{-tL},\qquad
                          U^* M_g U=M_f
\]
for each listed time and the same \(U\), as in [FM §2](five_mixed_lower.md). Hence the entries above are part of the measured data. The residual set was chosen without specifying times, a graph, spacing or numerical constants for the discrete model. The same conclusion holds if \(f\) is replaced by any fixed positive eigenfunction, simultaneously by a countable intersection.

For any finite set \(I\) of positive indices use \(N=|I|\), \(A_I=(m_{ij})_{i,j\in I}\) with symmetric completion, and \(d(s)=s(s+1)/2\) for an integer \(s\ge0\). The use of \(d(s)\) for a dimension count is separate from the smooth dimension \(d\).

## 2. A finite-set inequality, allowing infinite exterior support

On a finite or countable real counting space let \(S\) be a bounded matrix and \(M\) a bounded symmetric matrix, each with finitely many nonzeros in every row and column. Suppose \(V\) has \(N\) square-summable columns \(v_i\) and
\[
       S v_i=\theta_i v_i,\quad \theta_i\text{ distinct real numbers},
       \qquad A_I=V^*M V+R+T .                              \tag{NA1}
\]
Here \(R\) is symmetric of rank at most \(r\le N\), and \(T\) is symmetric with at most \(t\) nonzero entries on or above the diagonal. We require neither an isometry nor symmetry of \(S\). In particular the measured comparison uses \(S=P_\tau\) in counting coordinates for just one listed time \(\tau\), \(M=M_g\), \(v_i=U\phi_i\) in those coordinates, and \(R=T=0\). A cellwise symmetric measurement matrix, including one constructed from positive effects, is also allowed.

Take any finite set \(B\) of slots. Use the following counts.
\[
 \begin{split}
      m&=|B|,\qquad q=\operatorname{rank}(\mathbf1_{B^c} V),\\
      e_S&=\#\{(x,y):y\in B,\ S_{xy}\ne0\},\\
      e_M&=\#\{(x,y): x,y\in B,\ x\le y,\ M_{xy}\ne0\},\\
      b_+&=\#\{x\notin B:S_{xB}\ne0\},\quad
      b_-=\#\{x\in B:S_{xB^c}\ne0\},\quad
      b_M=\#\{x\in B:M_{xB^c}\ne0\}.
 \end{split}
\]
A fixed arbitrary ordering of slots is used to count each entry of a symmetric matrix once where indicated.

**Theorem NA.** For every such system on the residual set of §1,
\[
 \boxed{\quad d(N-q)\le
      m+e_S+e_M+N\mathbf1_{\{q>0\}}
       +q(2b_++b_-+b_M)+d(N)-d(N-r)+t .\quad}                \tag{NA2}
\]
The conclusion holds simultaneously on all finite sets \(B\) and lists \(I\). For \(q=0\) the bound is independent of the number and size of the jumps to the exterior except for the counted nonzero entries of \(S\). Even those exterior entries may be omitted in this case.

**Proof.** Fix \(B\) and its matrix patterns. Count real parameters sufficient to generate all entries of \(A_I\) by field operations and algebraic extensions. A list of \(p\) arbitrary real numbers generates a field of transcendence degree at most \(p\) over \(\mathbb Q\), even if the numbers themselves were obtained by arbitrary infinite constructions. The finite choices of index sets, pivot patterns, integer dimensions and basis-column selections introduce no real parameters.

Write \(V_B=\mathbf1_B V\) in the interior coordinate space. Choose \(q\) basis columns of the exterior restriction, giving an operator \(W:\mathbb R^q\to\ell^2(B^c)\) and a \(q\)-by-\(N\) matrix \(C\) with
\[
                      \mathbf1_{B^c}V=WC.
\]
The chosen columns of \(C\) are the identity, leaving \(q(N-q)\) entries. No coordinates of \(W\) other than the finite matrices below are charged. Write \(C_+\subset B^c\) for the exterior sites counted by \(b_+\). Record
\[
    H=S_{B,B^c}W,\qquad H_1=W|_{C_+},\qquad
    H_2=(S_{B^c,B^c}W)|_{C_+}.
\]
This costs at most \(q(b_-+2b_+)\) numbers. Recording \(S_{BB}\) and \(S_{C_+,B}\) costs \(e_S\). If \(q>0\) also record the \(N\) eigenvalues \(\theta_i\). Then with \(c_i\) the \(i\)-th column of \(C\), the interior columns solve
\[
  \begin{pmatrix}S_{BB}-\theta_i I\\ S_{C_+,B}\end{pmatrix}
                      (v_i)_B
       =\begin{pmatrix}-H c_i\\(\theta_i H_1-H_2)c_i\end{pmatrix}.
                                                               \tag{NA3}
\]
The nullspaces for the different \(i\) have total dimension at most \(m\). Indeed each lies in the eigenspace of \(S_{BB}\) at its distinct eigenvalue, and eigenspaces at distinct eigenvalues are in direct sum even for a nonnormal matrix. Gaussian elimination in (NA3) therefore requires at most \(m\) further free parameters **over the entire list**, allowing arbitrary eigenvalue multiplicities. This is the step that handles freedom in hidden coefficients without counting all \(mN\) interior components.

When \(q=0\) it suffices to use the first block of (NA3) with zero right side. Each nonzero column has an eigenvalue algebraic over the entries of \(S_{BB}\) by its characteristic polynomial. Zero columns contribute nothing and may simply be specified as such. Thus no \(N\) extra eigenvalue parameters or exterior entries are necessary in this case.

To recover the compression, record \(M_{BB}\) at cost \(e_M\), \(M_{B,B^c}W\) at cost at most \(qb_M\), and the symmetric matrix \(W^*M_{B^c,B^c}W\) at cost \(d(q)\). With these data,
\[
 \begin{split}
 V^*M V={}& V_B^*M_{BB}V_B+
     V_B^*(M_{B,B^c}W)C+C^*(M_{B,B^c}W)^*V_B\\
       &+ C^*(W^*M_{B^c,B^c}W)C .
 \end{split}
\]
For \(R\) of actual rank \(s\le r\) one may choose a nonsingular \(s\)-by-\(s\) principal minor. For instance write \(R=F J F^*\) with \(F\) of column rank \(s\) and \(J\) the diagonal signature, and take \(s\) independent rows of \(F\). The entries of that principal block and its rectangle against all remaining coordinates determine \(R\) by the vanishing Schur complement, using \(d(s)+s(N-s)\le d(N)-d(N-r)\) parameters. The sparse \(T\) costs at most \(t\).

The entries of the upper triangle of the resulting \(A_I\) are algebraically independent by §1. Comparing their number to the total parameter count proves (NA2), since
\[
                   q(N-q)+d(q)=d(N)-d(N-q).
\]
This argument uses real arrays as in FS. For complex arrays with real heat eigenvalues and real target, realification doubles the slot count and gives exterior real rank at most twice the complex rank. In particular the quadratic finite-support bound and the positive-fraction exterior rank bound persist, with changed constants. \(\square\)

The conclusion is not a numerical conditioning bound. For example, singular values of a smooth measured block may be tiny in an entire off-diagonal rectangle while its entries remain algebraically independent. The bound concerns exact reconstruction of those entries.

## 3. The four-dimensional shell budget

Take \(I=\{i:E\le1+\lambda_i<2E\}\) along large dyadic \(E\). Weyl counting gives \(N\asymp E^{d/2}\). If \(S\) and \(M\) have uniformly bounded column and row counts, \(e_S+e_M\le C m\). At finite support, (NA2) gives
\[
         |\operatorname{supp} V|\gtrsim N^2\asymp E^d
                 \quad\text{when } r=o(N),\quad t=o(N^2).       \tag{NA4}
\]
Here the support means the union of the supports of these \(N\) columns. In a separated three-dimensional placement at smooth dimension four it cannot fit in a ball of radius \(o(E^{4/3})\), even when its center may depend on the shell. This holds on **every sufficiently large shell**. It is a cardinality constraint, independent of spacing or of where individual arrays are located. In fact, if the support is only \(o(N^2)\) and \(t=o(N^2)\), the exact rank correction must satisfy
\[
             d(N-r)\le m+e_S+e_M+t=o(N^2),
                         \qquad r=N-o(N).
\]
Thus a separately implemented residual must have almost full rank. A positive residual with small rank cannot suffice.

With possibly infinite support take any finite \(B\) with \(m=o(N^2)\) and \(2b_++b_-+b_M\le C_B N\) for one fixed constant \(C_B\). For \(r=o(N)\), \(t=o(N^2)\), inequality (NA2) forces
\[
                        q\ge c_B N .                            \tag{NA5}
\]
Indeed otherwise division by \(N^2\) and passage to \(q/N\to0\) contradict the left side. If the combined boundary count is \(o(N)\), (NA2) even gives \(q=N-o(N)\). Both conclusions hold with arbitrary small exterior amplitudes and no prescribed norm bound on the transfer.

For example on a separated three-dimensional set with fixed jump bound, take any ball of physical radius \(D\) in the coefficient placement. Its one-jump boundary has size \(O(1+D^2)\), by packing in a fixed-thickness annulus on both sides. The same estimate holds for boundedly many channels per cell with fixed propagation, including cellwise measurements. At smooth dimension four, **every** ball of radius \(O(E)\) therefore has outside restriction of rank \(\gtrsim E^2\) on the shell. In every ball of radius \(o(E)\) the outside restriction has rank \(N-o(N)\). This latter conclusion remains nontrivial when the ball contains far more than \(N\) slots. Equivalently a subspace of more than \(o(N)\) independent combinations of shell modes cannot be exactly confined to such a small ball. Only one bounded-degree heat matrix on the actual coefficient space is required, with distinct measured eigenvalues on the shell.

## 4. Several differently factored arrays and singular changes of rows

The following form does not even require the transformed heat matrices to have been found. Start on \(I\) with finitely many real arrays \(F_\alpha\) of \(N\) columns, each of total occupied row count \(m_\alpha\). Suppose in each array there is one matrix \(S_\alpha\) with at most \(\Delta\) entries per column and
\[
              S_\alpha F_\alpha
                   =F_\alpha\operatorname{diag}(\theta_{\alpha i})
\]
at distinct scalar values within that array. The scalar values may be different in different arrays. One can put a zero column at any omitted input index, so arbitrary energy subsets are allowed. The entries of the vertically stacked \(F\) then require at most
\[
                         (1+\Delta)\sum_\alpha m_\alpha
\]
real parameters up to algebraic extension. This follows separately in each array by the \(q=0\) argument of (NA3). In particular this count already allows arbitrary allocation of different eigenvalue amplitudes to the arrays and arbitrary rotations inside hidden eigenspaces.

Suppose the proposed compression on this shell is
\[
                 A_I=F^*T_0^*D T_0 F+R+T,                    \tag{NA6}
\]
where \(R,T\) are as before, \(D\) is a symmetric matrix of at most \(\Delta_M\) entries per column on the transformed slot space, and \(T_0\) is any linear change of rows. Count \(t_0\) nonzero entries of \(T_0\) in the columns corresponding to occupied rows of \(F\). Assume \(t_0<\infty\) for this assertion. Then
\[
       d(N-r)\ \le\ (1+\Delta)\sum_\alpha m_\alpha
                          +(1+\Delta_M)t_0+t .                  \tag{NA7}
\]
Indeed charge those \(t_0\) entries. At most \(t_0\) output slots are used by them, so the relevant part of \(D\) has at most \(\Delta_M t_0\) entries. The rank and sparse corrections cost as before. The same proof works with a finite union of separate congruences via block sums, or with nonsymmetric cross terms by symmetrizing the corresponding enlarged matrix. One can count the parameters of any chosen finite sparse factorization of \(T_0\) instead of its nonzeros, charging also the relevant final \(D\) entries. Products, transposes and matrix inverses on invertible blocks cost no further parameters. This also holds for a Moore–Penrose inverse by a full-rank factorization on a pivot chart. A freely chosen basis inside a degenerate auxiliary eigenspace would have to be charged if it enters separately in \(T_0\).

No bound on singular values was used. This obstruction applies to contractions of arbitrary kernel as well as to uniformly well-conditioned isomorphisms. It also applies to sums with arbitrary signed weights, including the smaller class of positive semidefinite effects for the conditional probabilities. It concerns the *number of independent scalar data* rather than the sign of the Gram correction.

For FS in four smooth dimensions at rational rank two, there are at most \(E\) copy indices, \(O(E)\) Jacobi rows per copy and \(O(E)\) depths in the remaining path. The bound survives a fixed number of comparable neighboring shells in a different dyadic grouping, fixed cell multiplicity and different choices of generator basis, provided the array constants are uniform. With \(L_E\) such arrays and at most \(h_E\) nonzeros per occupied input column of \(T_0\), (NA7) yields
\[
       d(N-r)\le C L_E(1+h_E)E^3+t .
\]
Consequently for \(t=o(E^4)\) and even for \(r\le(1-\epsilon)N\) with any fixed \(\epsilon>0\), one needs
\[
                            L_E(1+h_E)\gtrsim_\epsilon E.        \tag{NA8}
\]
For a sequence of bounded-degree row layers of width \(O(E^3)\) in aggregate, a depth \(o(E)\) is likewise insufficient by counting the entries of each factor, even when the product is dense. The width refers to actual occupied and intermediate slots of this shell computation, including auxiliary rows that carry no initial input but are used by a later layer. Tag permutations and arbitrary choices of finite wiring patterns do not save parameters.

If only the ultimate output support is small, one may instead apply (NA2) directly to \(T_0F\), provided a local heat on those output coordinates is required. In particular for a uniformly bounded number of FS arrays, *arbitrarily dense* rotations within the original \(O(E^3)\) slots still cannot work in that setting. A successful transformation must expand support or use infinite exterior data. The two arguments have different hypotheses. The count (NA7) allows no local output heat at all, but charges the parameters of the row transformation. The count (NA2) after the transformation allows a completely free change of rows, but uses a sparse output heat. Neither relies on simultaneous conjugation of the two generators away from the reached inputs.

### A version for arbitrary bounded row changes with no finite factorization

Let \(F\) have the same occupied slots as above, with total count \(m_0\). For bounded \(T_0,D\), compress \(T_0^*D T_0\) to those finitely many slots and denote the resulting matrix by \(H\). Whatever infinite processes formed \(H\), its nonzero upper triangle must contain at least
\[
                      d(N-r)-t-(1+\Delta)m_0                 \tag{NA9}
\]
entries. This follows by charging \(H\) directly. More generally it must take at least this many independent real parameters over the field generated by the entries of \(F\) and the corrections, in the sense of a transcendence-degree lower bound with their stated costs. A representation by diagonal weights plus a matrix of rank \(s\) on the raw slot space need only be charged for the diagonal and for a rank-\(s\) correction on the measured \(N\)-space. Thus if \(m_0=o(N^2)\), \(t=o(N^2)\) and \(r=o(N)\), the induced off-diagonal residual after subtraction of any raw diagonal must have rank at least \(N-o(N)\). The same applies after subtracting any raw matrix with \(o(N^2)\) nonzeros. In particular a small-rank positive covariance adjustment on raw slots cannot supply the missing directions even when it was found nonlocally.

Uniform boundedness of singular values alone offers no obstruction to (NA6) as an abstract compression. For an isometric \(F\) take an orthogonal eigenbasis map \(O\) diagonalizing \(A_I\), so \(A_I=O^* D O\), and use \(T_0=O F^*\). This is a coisometry, and \(D\) has norm at most \(\|f\|_\infty\). Since its input subspace may be completed by an arbitrary orthogonal complement, an orthogonal change on a space of the original size also suffices for this compression alone. The dense transformed motions must still be replaced by local motions on the reached inputs. Equation (NA4) precludes doing that on just \(O(E^3)\) occupied output slots. This separates the condition on the measured compression from the physical locality requirement.

## 5. Uniformity in the matrix patterns and what exactness contributes

For fixed finite \(N,m,q,b_\pm,b_M,e_S,e_M,r,t\), suppose the right side of (NA2), with the \(N\) eigenvalue charge included also when \(q=0\), is strictly below \(d(N-q)\). Then there is a nonzero polynomial over \(\mathbb Q\) in the upper-triangular entries of the compressed matrix vanishing on **all** outputs with these budgets. To verify this, include the \(N\) scalar eigenvalues as free parameters. Each pivot choice in (NA3), each basis-column choice and each nonsingular principal-block choice for \(R\) now gives rational expressions in at most the counted number of real parameters. Dependent or incompatible parameter choices may simply be omitted. More rational functions than parameters satisfy some nonzero polynomial relation over \(\mathbb Q\), by algebraic dependence in the rational function field. The relation holds everywhere the denominators of that chart are nonzero. There are finitely many charts and interior patterns up to relabeling, since only the finite arrays of (NA3) and the finite exterior summaries enter. Taking the product of the relations gives the asserted polynomial.

The corresponding class and its closure therefore miss \(A_I\) by a positive operator-norm distance **for this fixed list and fixed budgets**. The distance may depend arbitrarily on the shell and on the measured source. No asymptotic uniform stability or lower bound on the sizes of the escaping coefficients follows. In particular one cannot turn arbitrary superpolynomial approximation into a contradiction by relying on this exact parameter count alone.

## 6. A sharp order check for the array criterion

The power \(N^2\) cannot be raised on the basis of algebraic independence, norm bounds and local intertwining alone. Take any \(N\) distinct positive energies and a real symmetric \(N\)-by-\(N\) matrix \(A\) with algebraically independent upper triangle and \(|A_{ij}|<1/N\). Such matrices exist since the complement of the countable union of nonzero rational polynomial zero sets is dense in the open box. On \(N^2\) slots \((i,j)\), put
\[
      v_i=N^{-1/2}\sum_{j=1}^N e_{ij},\qquad
      S_t e_{ij}=e^{-t\lambda_i}e_{ij},\qquad
                        M e_{ij}=N A_{ij} e_{ji}.
\]
The \(v_i\) are orthonormal, every heat acts diagonally with the correct eigenvalue, and \(\|M\|\le1\), \(M=M^*\). The compression has entries \(A_{ij}\). Each off-diagonal pair of slots is placed together, with diagonal slots separate, in a box of side \(O(N^{2/3})\) in the three-dimensional lattice. There are at most two slots per cell, and these \(2\)-by-\(2\) symmetric contractions are representable by the two moment values \(+1,-1\) with positive effects \((I\pm M)/2\). This checks the power in the abstract array problem even for all heat times at once. It gives neither a smooth source having this particular matrix nor a stationary Markov completion for the original words.

There is also a one-clock upper check with the **actual** finite matrices \(A_I\). For a shell \(E\) with \(N=O(E^2)\), diagonalize \(A_I=O^* D O\) and use the finite path of [FE §4](five_max.md) of width \(N\) and length \(2N+1\) at scale \(E/2\), with the terminal rotation \(O\). Its terminal factors \(F_i\) have \(F_i^{-1}=1+o(1)\) uniformly, by (FE9) since the path length is polynomial in \(E\). The exact compression is obtained by instead diagonalizing \(F^{-1}A_I F^{-1}\) for that terminal rotation. The resulting terminal values are uniformly bounded. The path isometry intertwines a single positive heat with a positive semidefinite sparse motion, and has \(O(N^2)\) slots. This verification uses just one sparse heat matrix as required in NA. It supplies no second independent motion on that path.

## 7. Scope for the two-clock question

The volume obstruction (NA4) concerns the total occupied support, even on disconnected sets far apart. The exterior rank bound (NA5) is simultaneous for every sufficiently large dyadic shell and every indicated ball. By contrast [the earlier transfer estimate](focus_rank_dilation_transfer.md) for the special cyclic examples of TE bounds singular *sizes* on a farther scale along a sequence. The present proof applies to a residual class of metrics in every dimension \(d\ge2\) and does not use any lower bound on individual mode coefficients.

A construction with infinitely many sparse pieces per shell, or with enough independent exterior data, can escape this count. In particular (NA2) permits \(q=N\). The argument also does not rule out spending order \(E^4\) or more slots in a large three-dimensional region. It leaves the three-versus-four minimum open for unrestricted order-five comparisons. It rules out an extension of the original four-observation arrays by boundedly many row mixtures of bounded aggregate size, irrespective of spectral conditioning or hidden commutation.
