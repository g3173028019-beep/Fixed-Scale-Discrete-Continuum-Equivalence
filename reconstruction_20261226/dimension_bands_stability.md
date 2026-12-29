# Nearly coincident observations and their cost in row size

The [arbitrary-time construction TA](dimension_bands_anytime.md) gives bounded-degree comparisons for finite harmonic cutoffs. One can also control the discrepancy at repeated instants, uniformly in the total length of the record. There is a quantitative price: a uniform bound on the number of actual one-step destinations prevents arbitrarily small multiplication defects in operator norm. All statements below use a single positive time \(\tau\).

## 1. An explicit small defect

Use the conditional law of TA and consider the matrix elements
\[
     \mathbb E\big(\overline{A_m}\,|A_p|^2 A_n\big),
          \qquad 1\le p\le L,\quad m,n\text{ active including 0}.
 \tag{1}
\]
The modulus \(|A_p|^2=|R_p|^2\) is independent of the cyclic variable \(z\). Thus all off-diagonal entries in (1) vanish by the distinct residues. The absolute difference of a diagonal entry from one is at most \(81\epsilon^2\), since
\[
  \mathbb E |A_p|^2 |A_n|^2-1
      =\mathbb E[(|A_p|^2-1)(|A_n|^2-1)],\qquad
             \big||A_n|^2-1\big|\le9\epsilon .
\]
The modulus estimate uses the bounds on \(R_n\) for **every** active \(n\), including those whose cyclic exponents were reassigned. With \(A_0=1\) the difference is zero.

For a continuum character \(\chi\) in the observed band write \(g=U\chi\) and
\[
                      L_\chi=M_g U-U M_\chi .
\]
The exact intertwining \(P M_g U=UK M_\chi\) puts its range in \(\ker P\), which is orthogonal to the range of \(U\) by injectivity of \(K\). Therefore
\[
                   L_\chi^*L_\chi=U^*M_{|g|^2}U-I .
\]
In the circle construction the right side is diagonal in the continuum Fourier basis. Each diagonal entry is a weighted average of the deviations in (1), with weights from the squared normalized profile of that Fourier mode. Thus \(\|L_\chi\|\le9\epsilon\). Tensoring \(d\) copies of the circle gives, for any observed character on the product,
\[
    \|L_\chi\|\le\delta:=\sqrt{(1+81\epsilon^2)^d-1},
    \qquad
    \|M_g\|\le B:=(1+3\epsilon)^d .
 \tag{2}
\]
The main application is \(d=4\).

## 2. Long records with finitely many zero gaps

**Theorem TS.** In TA, take any prescribed finite number \(z_0\) and any tolerance \(\varepsilon_0>0\). A single comparison can be chosen with exact agreement for all positive-gap words, and error below \(\varepsilon_0\) for every stationary word with at most \(z_0\) zero gaps, independently of its total number of insertions or the sizes of its other waits. The arguments are any observed characters, or band functions of Fourier coefficient one-norm at most one. At the same time there is a strictly positive fourth-moment discrepancy at a coincident instant.

**Proof.** Use the decomposition \(\mathcal E=\operatorname{ran}U,\ \mathcal F=\mathcal E^\perp\). The step reduces both spaces and has norm at most \(\gamma=\eta^S<1\) on \(\mathcal F\). Each observed multiplication has compression to \(\mathcal E\) equal to the corresponding continuum multiplication. Each off-diagonal block has norm at most \(\delta\) by (2) and the conjugate version of the same estimate. The \(\mathcal E\)-to-\(\mathcal F\) block has range in \(\ker P\). The \(\mathcal F\)-to-\(\mathcal E\) block vanishes on \((\ker P)^\perp\cap\mathcal F\).

Insert the two projections at every gap in the matrix element starting and ending at the constant. The term staying in \(\mathcal E\) throughout is exactly the continuum word. In any other nonzero term every change of subspace occurs at an insertion adjacent to a zero gap on the \(\mathcal F\) side. Indeed a positive wait there annihilates the off-diagonal contribution. With \(z\) zero gaps, at most \(2z\) insertion positions can serve as changes. A term with \(2j\) changes is determined by their positions, so at most \({2z\choose2j}\) such terms occur.

Choose \(\epsilon>0\) small enough that \(B\gamma\le1\). During a consecutive excursion through \(r\) gaps in \(\mathcal F\), of which \(r_0\) are zero, the \(r-1\) internal multiplications and all its waits cost at most
\[
                         B^{r-1}\gamma^{r-r_0}\le B^{r_0}.
\]
The two changes at its ends each cost at most \(\delta\). All terms remaining within \(\mathcal E\) are contractions. Hence the entire absolute error is at most
\[
       B^z\sum_{j=1}^z {2z\choose2j}\delta^{2j}
                  \le B^z(\cosh(2z\delta)-1).
 \tag{3}
\]
This is zero at \(z=0\), and for \(z\le z_0\) it can be made smaller than the prescribed tolerance by one finite choice in (2). Linear combinations follow by multilinearity and the specified one-norm. Positivity of the fourth discrepancy was proved in TA and preserved under the stated compression. \(\square\)

The estimate distinguishes a bound on the number of repeated instants from a bound on record length. It supplies an exact finite-parameter comparison on every positive-gap record and a separately quantified approximation for the enlarged class. It makes no assertion of exact agreement through even one arbitrary zero gap.

## 3. A lower bound on the number of destinations for small defects

Now use **any** reversible countable comparison with all strictly positive-gap words for a square \(d\)-torus with its signed first phases observed. The proof uses the isometry and defects of [H1](countable_boundary.md), and works independently of the cluster construction. Let \(\Delta\) denote the maximum defect norm for the \(2d\) signed first characters. Let \(h_x\) denote the number of positive destinations in row \(x\), including a positive holding entry. Use the one-circle heat-density lower bound \(c_*>0\) of TA with \(t=\tau/R^2\).

**Theorem TD.** For every integer \(q\ge1\), writing \(h=(q+1)^d\),
\[
       c_*^{2d}\,\mathbb E_x[(h-h_x)_+]
                         \le 36 d^2 q^2 h^2\Delta^2 .
 \tag{4}
\]
Thus if \(h_x\le D\) uniformly and \(h\ge2D\), then
\[
            \Delta\ge\frac{c_*^d}{6\sqrt2\,d q\sqrt h}.
 \tag{5}
\]
The same inequalities hold with the number of distinct normalized phase tuples reached from \(x\) instead of \(h_x\). No hypothesis on compactness, growth, hidden spectral gap or pointwise closeness of the discrete probes to unit modulus is needed.

**Proof.** Write \(F=M_{\chi}\), \(G=M_g\) for one positive coordinate character and its transported function. Put \(Z=M_{g/|g|}\) using phase 1 at a zero. Both \(GU-UF\) and \(G^*U-UF^*\) have norm at most \(\Delta\). As \(F\) is unitary,
\[
 \begin{split}
   (|G|-I)U=(|G|+I)^{-1}
       \left[G^*(GU-UF)+(G^*U-UF^*)F\right].
 \end{split}
\]
Both \((|G|+I)^{-1}\) and \((|G|+I)^{-1}G^*\) are contractions. Consequently \(\|ZU-UF\|\le3\Delta\), including the case of zero values, since \(G=Z|G|\). The same estimate holds for the conjugate phase using \(Z^*\). Write \(z(x)\) for the resulting \(d\)-tuple of normalized phases. Telescoping products of unitary operators and applying to 1 gives
\[
     \|z^k-U\chi_k\|_2\le3\|k\|_1\Delta,\qquad
     \|Pz^k-\eta^{|k|^2} z^k\|_2\le6\|k\|_1\Delta .
 \tag{6}
\]

For each row consider its conditional Gram matrix of the \(h\) monomials in the random increment tuple \(\overline{z(x)}z(y)\) with exponents \(v\in\{0,\ldots,q\}^d\). Its \((v,w)\) entry, up to the harmless choice of transpose, is \(\overline{z(x)^{v-w}}P(z^{v-w})(x)\). Its rank cannot exceed \(h_x\). The comparison Gram matrix has entries \(\eta^{|v-w|^2}\) and is bounded below by \(c_*^d I\), since it integrates the same monomials against product heat density bounded below by \(c_*^d\) relative to Haar probability. The squared Frobenius distance between the matrices is therefore at least \(c_*^{2d}(h-h_x)_+\), by testing on an orthonormal basis of the row matrix's kernel. Its stationary expectation is at most the right side of (4) by (6). This proves (4) and (5). \(\square\)

Taking \(q=\lceil(2D)^{1/d}\rceil\) gives an explicit lower bound of order \(D^{-1/2-1/d}\) for the defect norm. In four dimensions the near-identity constructions with \(\Delta\le9\epsilon\) on coordinate phases consequently require a maximum row size at least a fixed multiple of \(\epsilon^{-4/3}\) at the given time. This is a lower bound on actual one-step destinations. A spanning graph of maximum elementary degree \(b\) and propagation radius \(N\) edges must have \(1+b\sum_{j=0}^{N-1}(b-1)^j\) at least this large when \(b\ge2\). One can also use \(\Delta^2\le\max_i\|g_i\|_\infty^2-1\), from the defect identity, to obtain a necessary lower bound on modulus overshoot at fixed degree.
