# Five insertions on every smooth source at every fixed positive heat time

**Theorem CV-A.** In [CV](curvature_five.md), the condition that the time be sufficiently long can be removed. Fix independently the closed connected smooth Riemannian manifold with probability volume, a nonconstant finite complete band through \(\Lambda\), the heat step \(\tau>0\), and the elementary edge length \(a>0\). There is one countably infinite bounded-degree graph, reversible positive semidefinite stochastic transition of finite propagation, and positive probability masses realizing the unit, inner product, entire cutoff at \(e^{-\tau\Lambda}\) and all stationary multilinear words through **five** insertions at arbitrary strictly positive integer waits. Positive transition probabilities have a common positive floor for the specified model. The graph and isometry may depend on the step.

The proof keeps all low eigenfunctions near common continuum evaluations. A first finite portion of the high spectrum also occurs in one large cell. A gradual change of its weights allows the remaining channels to carry multiplication with a bounded conditional expectation in the observed coordinates. The large finite cell and the remaining countably many cells have different roles in the low-to-high matrix elements.

The parameter order is as follows. First fix \(\epsilon,\delta\) and the averaging functions in (2). Next choose \(t,\theta_0\) by the norm requirement in Section 4 and \(9t<\beta\). Then take \(D,W,T\) by Section 2. Only then increase \(R\) to satisfy the smallness bounds in Sections 2–5. Every constant in a polynomial bound on \(R\) may depend on all the preceding choices.

## 1. Notation and constants

Write \(L=\Delta_g\), \(K=e^{-\tau L}\), and let \(1,\phi_1,\phi_2,\ldots\) be a real orthonormal eigenbasis ordered by energy \(\lambda_i\). Write \(b_i=e^{-\tau\lambda_i}\), \(M_i=\|\phi_i\|_\infty\), and \(f_p=\phi_p\), \(1\le p\le m\), for the observed nonconstant modes. For indices \(i,j\ge1\) put
\[
               A^p_{ij}=\int f_p\phi_i\phi_j .
\]
Every submatrix has operator norm at most \(M_p\). Use dyadic blocks indexed by \(j\) in which \(2^j\le 1+\lambda_i<2^{j+1}\). When two indices have shifted energies differing by a factor at least two, for every \(l>0\)
\[
                 |A^p_{ik}|\le C_l(1+\max(\lambda_i,\lambda_k))^{-l}.
                                                                    \tag{1}
\]
This follows by iterating the differential commutator as in CV, Section 3. Weyl counting and elliptic supremum estimates give polynomial bounds on the number of modes and their suprema through energy \(E\).

Let \(c_*>0\) be the minimum heat density. Choose \(0<\epsilon\le1/8\) so that \(12\epsilon\sum_{i\ge1} b_i M_i^2<c_*/4\), possible by the heat estimate in [TN](../reconstruction_20261226/dimension_bands_sphere.md). Put
\[
 c=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},\qquad
 \sigma=\frac{\epsilon\sqrt{1-c}}{\sqrt{1+\epsilon^2}},
 \qquad r=\frac{1+\epsilon\sqrt c}{\sqrt{1+\epsilon^2}}>1 .
\]
Here \(0<c<1\) and \(c\ge1/2\). Write \(C=\operatorname{conv}\{f(y):y\in Y\}\subset\mathbb R^m\). It contains a ball about zero, since \(f\) is centered with identity covariance and volume has full support. Choose \(0<\delta<1/8\) so small that \(r>1+10\delta\). Fix finitely many nonnegative continuous functions \(u_l\) of positive integral such that, for \(v_l=\int u_l f/\int u_l\),
\[
                 r\operatorname{conv}\{v_l\}\supset(1+6\delta)C.  \tag{2}
\]
Indeed compactness gives finitely many evaluation vectors approximating the support function of \(C\) uniformly on the unit sphere. Replace each by its average in a sufficiently small neighborhood. The positive inner radius converts this arbitrarily small additive error to the required relative error.

For \(R=2^J\) large, use the low set \(I=\{i\ge1:1+\lambda_i<R\}\), and write \(H\) for the span, with closure, of the remaining nonconstant modes. The choice of \(J\) will be made **after** all fixed widths and small constants. We use the following fact about a finite sequence of angles \(\theta_j\) for blocks \(j\ge J\). Take \(\theta_J=\theta_0\in(0,\pi/2)\) very small, increase in equal increments to \(\pi/2\) over \(W\) blocks and stay there. Set \(u_i^*=\cos\theta_j,\ v_i^*=\sin\theta_j\) in block \(j\). The stars distinguish these weights from the earlier test functions. Write \(U_0,V_0\) for the corresponding diagonal matrices on \(H\). The finite primary set \(I_*=\{i\in H:u_i^*>0\}\) lies below shifted energy \(2^W R\), where membership in \(H\) here and below means a high basis index. In particular \(v_i^*\ge\sin\theta_0>0\).

The high compression still needed after the primary contribution is
\[
       B^p_{ik}=\frac{1-u_i^*u_k^*}{v_i^*v_k^*} A^p_{ik},
        \qquad U_0 A^p U_0+V_0 B^p V_0=A^p
                                 \quad\text{on }H.               \tag{3}
\]
On each single block \(B^p=A^p\). On two adjacent blocks the scalar factor differs from 1 by at most \((\pi/(2W))^2/(2\sin^2\theta_0)\), using \(1-\cos(\theta_j-\theta_{j'})\). On far blocks the factors are bounded by a constant depending only on \(\theta_0\).

## 2. A simultaneous sparse high compression close to the evaluation range

We construct an isometry \(Q:H\to\ell^2(X)\), a real symmetric \(S\ge0\) of at most four off-diagonal neighbors per row, and diagonal \(D_p\) with
\[
     S Q=Q K|_H,\qquad \|S\|\le6\eta,\qquad
     Q^*D_pQ=B^p,\qquad (D_p(x))_{p=1}^m\in(1+2\delta)C,\qquad
     \eta=e^{-\tau R/2}.                                         \tag{4}
\]
The restriction on the simultaneous diagonal values is crucial at a short step.

**Path device.** Use the orthogonal path construction of CV, Section 2, with a larger last coordinate. For any fixed \(D>1\) replace the last edge form by \((x_{l-1}-x_l/\sqrt{Dl})^2\). Start the eigenvector at \(x_l=\sqrt{Dl}\), \(x_{l-1}=1-Dl\theta\) for \(\theta=b_i/\eta\). In the backwards recurrence from CV the largest decrement is at most \((D+1)l\theta\), so if \((D+1)l^2\theta\le1/4\) the first diagonal correction is in \([0,1]\), all preceding entries lie in \([3/4,1]\), and the normalized terminal entry \(F_i\) satisfies \(F_i^2\ge D/(D+1)\). The path norm is still at most 6 before scaling. Take \(D\) so large that
\[
                     (1-\delta)/F_i^2\le1-3\delta/4.
\]
We may apply any orthogonal matrix at the last level via the successive plane rotations of CV. To use a rectangular terminal isometry \(O\) with more rows than columns, complete it to an orthogonal matrix, add unused paths with \(\theta=0\), and embed the original coordinates on their own paths only. The zero-parameter path has unaltered zero ground energy and is harmless. Take \(l=(n+1)^2\) where \(n\) is the enlarged dimension. The smallness hypothesis holds on all the finite constructions below for sufficiently large \(R\), since dimension grows at most polynomially in the **smallest** shifted energy of each bounded-width group, and \(e^{-\tau\lambda_i}/\eta\) on that group is exponentially small in that smallest energy. For far pairs the dimension is fixed.

**Main groups.** On the block index axis take unit vectors \(w(j)\) with coordinates labelled by groups \(a\ge0\). For \(j-J=aT+k,\ 0\le k<T\), put
\[
             w(j)=\cos(\pi k/(2T))e_a+\sin(\pi k/(2T))e_{a+1}.
\]
Each group occupies at most \(2T\) consecutive blocks. For its high index set take a positive finite cubature integrating the products \(\phi_i\phi_k\) and \(f_p\phi_i\phi_k\) for all those indices. This gives an isometry \(O_{zi}=\sqrt{\nu_z}\phi_i(y_z)\) with
\[
           O^{\mathsf T}\operatorname{diag}(f_p(y_z)) O
                             = (A^p_{ik})_{\rm group}.
\]
The number of nodes is at most one plus the number of test functions by convexity, hence polynomial as required. Use the path device with this terminal isometry. On each input \(i\) in block \(j\), multiply the path embedding by \(\sqrt{1-\delta}\,w_a(j)/F_i\). Put diagonal values \(f_p(y_z)/(1-\delta)\) at the terminal rows and zero elsewhere. The diagonal tuples lie in \((1+2\delta)C\). Summing the groups costs squared norm at most \(1-3\delta/4\) in each coordinate, with no off-diagonal Gram terms, and gives precisely
\[
                  \langle w(j),w(j')\rangle A^p_{ik}
\]
in a pair of blocks \(j,j'\).

**Corrections.** Denote the remaining discrepancy from \(B^p\) by \(E^p\). The single diagonal blocks vanish. Each adjacent off-diagonal block has norm bounded by
\[
 M_p\left[\frac{(\pi/(2W))^2}{2\sin^2\theta_0}
                              +1-\cos(\pi/(2T))\right] .
\]
Choose \(\kappa>0\) so that every signed coordinate vector of norm at most \(\kappa\) lies in \(C\). Each symmetric interaction between two adjacent blocks for one probe receives squared weight \(\delta/(8m)\) on its union. Use the elementary symmetric-matrix device (1) of CV on the discrepancy divided by this weight, with embedding multiplied by the square root of the weight. Its nonzero diagonal entries are in that one probe only. Taking \(W,T\) sufficiently large gives magnitude at most \(\kappa\), and the total squared budget here is at most \(\delta/4\) per coordinate. These widths are fixed before increasing \(R\).

Each nonzero far entry in a probe and its transpose receive their own pair device of squared weight \(2|E^p_{ik}|/\kappa\). The same estimate gives diagonal amplitude at most \(\kappa\). By (1) the sum of these weights incident on any coordinate is at most \(\delta/4\) for sufficiently large \(R\). Fill the remaining diagonal Gram deficits with individual rows of transition \(b_i\) and zero multiplier. Taking direct sums gives (4).

Number all rows of \(X\) by increasing largest shifted energy \(E_x\) of their summand. The number through \(E\) is bounded by a fixed polynomial in \(E\), uniformly in \(R\), by the polynomial cubature sizes, path lengths, Weyl count and all pair counts. The following estimate will be used repeatedly. If a vector \(h\) in \(H\) has coefficients bounded by \(C_l(1+\lambda_i)^{-l}\) for every \(l\), uniformly over a family, then
\[
                        |(Qh)_x|\le C'_l E_x^{-l}               \tag{5}
\]
for every \(l\), uniformly in that family. On fixed-width groups this follows by energy comparability and bounded embedding norm. On a far pair it follows from the rapid decay of the square root of the weight. Individual rows are immediate.

## 3. The cell graph and required low-to-high entries

Add a root \(0\) to \(X\). Give the root the entire finite primary block \(I_*\) with diagonal transition \(b_i\) and all other cells the individual rows of \(S\). On counting coordinates the high embedding and motion are
\[
                \mathcal Qh=(U_0 h,Q V_0 h),\qquad
                \mathcal S=\operatorname{diag}(b_i:i\in I_*)\oplus S .
\]
The zero coordinates outside \(I_*\) are omitted in \(U_0h\). This is an isometry and \(\mathcal S\mathcal Q=\mathcal Q K|_H\).

Use edges of \(S\) and binary tree edges on the rows numbered \(0,1,\ldots\), with parent \(\lfloor(x-1)/2\rfloor\) for \(x>0\). Use the mean motion \(B_0\) of CV, Section 4, with \(D_*=7\) and small \(t>0\), here denoted by \(B\) without powering. In detail take \(\rho=t^2/7\), masses \(\pi_x\) proportional to \(\rho^{\operatorname{dist}(0,x)}\), and a shortest-path parent for every nonroot. Move to the parent with probability \(1-6t\), to each child with probability \((1-6t)\rho\), along each other edge \(xy\) with probability \((t/7)\min(1,\pi_y/\pi_x)\), and otherwise hold. Then \(B\ge0\) in quadratic form, \(\|B|_{1^\perp}\|\le9t\), and all positive entries of both \(B\) and its symmetric counting matrix \(\widehat B\) have a lower bound \(c_t>0\). These follow from the parent pullback norm at most \(t\), the remaining off-tree norm at most \(t\), holding at least \(4t\), and the bound \(6t\) on holding away from the root, as in CV. Also
\[
    \pi_0\ge1-t^2,\qquad
    \pi_x^{-1/2}\le C_t(1+x)^{C_t}\le C'_t E_x^{C'_t}
                             \quad(x>0)
\]
by the binary tree and row count. Choose \(9t<\beta=e^{-\tau\Lambda}\). Further smallness of \(t,\theta_0\) is specified below independently of all block widths and \(R\).

At all cells use low orthonormal labels \(Y_i,\ i\in I\), with the unit. At the root add orthonormal labels \(Y_k,\ k\in I_*\). Elsewhere add one orthonormal label \(Z_x'\). In each case the additional labels are orthogonal to the low ones and the unit. They are to be multiplied by the high coefficient in counting coordinates divided by \(\sqrt{\pi_x}\). We prescribe the following third moments for multiplication by \(Y_p,\ 1\le p\le m\).

* In every cell, \(\mathbb E_x Y_pY_iY_l=A^p_{il}\) for low \(i,l\).
* On the root high block, \(\mathbb E_0 Y_pY_kY_{k'}=A^p_{kk'}\) for \(k,k'\in I_*\). Elsewhere \(\mathbb E_x Y_p (Z_x')^2=D_p(x)\). These give exactly (3) after compression.
* For \(i\in I\), denote the vector of root cross entries \(\mathbb E_0 Y_p Y_i Y_k\) by \(R_{pi,k}\), and put \(h_{pi}=(A^p_{ik})_{k\in H}\). At the root use
\[
 R_{pi,k}=
 \begin{cases}
   u_k^* A^p_{ik}/\sqrt{\pi_0},&i\le m,\\
   A^p_{ik}/(\sqrt{\pi_0}u_k^*),&i>m,\ k\text{ in block }J,\\
   A^p_{ik},&i>m,\ k\text{ in later primary blocks}.
 \end{cases}                                                    \tag{6}
\]
Extend \(R_{pi}\) by zero on the nonprimary indices. On nonroot cells use
\[
 \mathbb E_x Y_pY_i Z_x'=(Q z_{pi})_x/\sqrt{\pi_x},
             \qquad z_{pi}=V_0^{-1}(h_{pi}-\sqrt{\pi_0}U_0 R_{pi}).
                                                                    \tag{7}
\]
All the \(z_{pi}\) obey the rapid coefficient hypothesis of (5) uniformly. For \(i\le m\) one has \(z_{pi}=V_0 h_{pi}\), with smooth fixed input \(f_p f_i\). For \(i>m\) the vector vanishes in block \(J\), and beyond that block (1) applies since the shifted energy there is at least \(2R\), whereas \(1+\lambda_i<R\). Hence even after division by \(\sqrt{\pi_x}\), the right sides in (7) are uniformly smaller than every inverse power of \(R\).

The cross equations give
\[
             \mathcal Q^*(\sqrt{\pi_0}R_{pi},Q z_{pi})=h_{pi}.
\]
For \(i\le m\) the stronger identity
\[
              (\sqrt{\pi_0}R_{pi},Q z_{pi})=\mathcal Q h_{pi}      \tag{8}
\]
holds. This distinction allows the large product entries at the low cutoff to be handled by (6) without forcing a large normalized moment on sparsely weighted cells.

## 4. The conditional laws

In every cell let \(y\) have the same finite positive cubature integrating through degree three in all low and primary eigenfunctions, and also integrating \(u_l,u_l f_p\) from (2). This exists by finite-dimensional convexity. Let \(Z\) be an independent symmetric sign. Use the formula
\[
          Y_i=\frac{(1+\epsilon\sqrt c\,Z)\phi_i(y)}
                          {\sqrt{1+\epsilon^2}}+\sigma V_i       \tag{9}
\]
for low labels and for the primary labels at the root. The auxiliary variables \(V_i\) are independent of \(y,Z\) as a family. For \(1\le p\le m\) let \(V_p=\xi_p\) be independent, zero with probability \(1/2\) and \(\pm\sqrt 2\) with probability \(1/4\) each. For the remaining low indices \(V_i\) are independent symmetric signs, independent also of the \(\xi_p\)'s. The variables
\[
       T_{pi}=V_p V_i-\delta_{pi},\qquad
             1\le p\le m,\quad i\in I,\quad i\ge p,
\]
are centered, orthonormal, bounded by 2, and orthogonal to all low \(V_j\). This uses the fourth moment 2 on the diagonal. They include one copy of each unordered pair with an observed member.

**Primary labels at the root.** Write
\[
    a_{pi,k}=\frac{R_{pi,k}-A^p_{ik}}{\sigma^3},
    \qquad F_k=\sum_{p,i}a_{pi,k}T_{pi},\qquad
    G=\mathbb E F F^{\mathsf T} .
\]
Use each unordered pair once. The operator norm of \(G\) is at most \(1/2\) with the following choices. For the terms \(i>m\), each fixed \(p\) gives a submatrix of multiplication by \(f_p\), restricted to the first primary block and multiplied by \(((\sqrt{\pi_0}\cos\theta_0)^{-1}-1)/\sigma^3\). The contribution to \(\|G\|\) is at most
\[
 \left(\frac{((1-t^2)^{1/2}\cos\theta_0)^{-1}-1}{\sigma^3}\right)^2
                                    \sum_{p=1}^m M_p^2 .
\]
Choose \(t,\theta_0\) small enough to make this below \(1/4\) before choosing \(W,T\). For \(i\le m\) there are only finitely many input pairs, and the sum of their squared residual norms tends to zero as \(R\) increases. Now set
\[
               (V_k)_{k\in I_*}=F+(I-G)^{1/2}\omega,
\]
where \(\omega\) is a vector of independent symmetric signs independent of all previous variables. All \(V_i\) together are centered with identity covariance. The third moments with one observed \(V_p\) and two low variables vanish. With a low and a primary variable the value is \(a_{pi,k}\). With two primary variables it vanishes: the product of two \(F\)'s is even under simultaneous negation of the low \(V\)'s, and the centered independent signs give no remaining contribution.

In (9) the coefficient of the continuum third tensor is
\((1+3c\epsilon^2)/(1+\epsilon^2)^{3/2}=1\). The terms with one or two auxiliary factors vanish by independence and centering. The auxiliary triple contributes exactly \(\sigma^3\) times its expectation. This proves orthonormality and all requested third entries at the root, including (6). Moreover the Euclidean norm of the vector of \(F_k\)'s is bounded by \(\sqrt{\|G\|}\) times that of the \(T\)-vector by orthonormality of the \(T\)'s and the coefficient matrix formula. Hence the primary amplitudes have a common polynomial bound in \(R\), since \(W,T\) are fixed. All low labels everywhere satisfy
\[
             |Y_i-\phi_i(y)|\le4\epsilon M_i,\qquad |Y_i|\le2 M_i .
                                                                    \tag{10}
\]

**Nonroot cells.** Put \(d_{pi,x}=(Q z_{pi})_x/\sqrt{\pi_x}\), and take
\[
           F=\sum_{p,i} \sigma^{-2}d_{pi,x} T_{pi},\qquad
                         v=\mathbb E F^2 .
\]
The number of terms grows only polynomially in \(R\), while their coefficients are uniformly smaller than every inverse power of \(R\). Thus \(\|F\|_\infty\) tends uniformly to zero. In particular for large \(R\), \(D(x)/(1-v)\) lies in \((1+6\delta)C\) by (4), where \(D(x)=(D_p(x))_p\). Use (2) to write this vector as \(r\sum_l \alpha_l v_l\) with \(\alpha_l\ge0,\ \sum_l\alpha_l=1\). Let \(\mathcal A\) be the event \(Z=+1,\ \xi_1=\cdots=\xi_m=0\), of fixed positive probability. Set
\[
       W_x=\frac{\mathbf 1_{\mathcal A}}{\mathbb P(\mathcal A)}
                       \sum_l\alpha_l\frac{u_l(y)}{\int u_l},
         \qquad Z_x'=F+\sqrt{(1-v)W_x}\,\omega_x
\]
with an additional independent symmetric sign \(\omega_x\). The nonnegative weight \(W_x\) is uniformly bounded, has mean 1, and \(\mathbb E Y_p W_x=D_p(x)/(1-v)\), since on \(\mathcal A\) the observed tuple equals \(r f(y)\). All assertions are exact for the chosen finite cubature. The label \(Z_x'\) is centered with variance 1 and orthogonal to the low labels. Its cross moments with \(Y_pY_i\) come solely from \(F\), giving (7) by orthonormality of \(T\). Also \(\mathbb E Y_p F^2=0\) by centering of the continuum function and parity of the auxiliary variables. Therefore \(\mathbb E Y_p (Z_x')^2=D_p(x)\). The nonroot extra label is uniformly bounded. All cells have finite outcomes with a common positive probability floor for fixed \(R\), because the weights \(\alpha_l\) change values only, never the outcome probabilities.

## 5. The stochastic step and the identification

Choose one sufficiently large dyadic \(R\) satisfying all the preceding bounds and the strict bounds below. Give each outcome its cell probability \(\pi_x\) times its conditional mass. Denote the vector of primary labels in cell 0 or the single extra label elsewhere by \(C_x\). The normalized high coefficient of a function \(G\) is \(\sqrt{\pi_x}\mathbb E_x(C_x G)\). With the conditional orthogonal decomposition just established, take the transition \(P\) to be \(B\) on means, \(b_i B\) on each low channel \(Y_i\), \(\mathcal S\) on these normalized high coefficients, and zero elsewhere. It is self-adjoint, positive semidefinite and fixes the unit.

On an allowed pair of outcomes at \(x,x'\), divide its entry by the destination conditional probability times \(B_{xx'}\). The quotient is
\[
          1+\sum_{i\in I} b_i Y_i(x)Y_i(x')
              +\frac{C_x^{\mathsf T}\mathcal S_{xx'} C_{x'}}
                            {\widehat B_{xx'}} .
\]
The constant and the low sum differ from the true heat density at the two sampled points by less than \(c_*/2\), by (10), the initial choice of \(\epsilon\), and the summable heat tail. The high term has magnitude at most \(6\eta\) times a polynomial in \(R\) divided by \(c_t\), hence is below \(c_*/4\) for sufficiently large \(R\). The same estimate includes the finite primary block. When \(B_{xx'}=0\) the high block is zero. This proves stochasticity and a positive probability floor. Join all sites in a cell to each other and to those in neighboring cells. This graph has bounded degree for the one chosen \(R\). Each jump has length at most one elementary edge. The mean complement has norm at most \(9t<\beta\), as do the low complements. Low designated modes outside the observed cutoff have multipliers strictly below \(\beta\), and \(6\eta<\beta\). Thus the whole cutoff consists of just the unit and observed low modes.

Define \(U1=1,\ U\phi_i=Y_i\) for \(i\in I\) and
\[
                       (Uh)(x)=C_x^{\mathsf T}(\mathcal Qh)_x/\sqrt{\pi_x}
                                    \quad(h\in H).
\]
This is an isometry with \(PU=UK\). For two observed factors, the low projections of their product are the required continuum coefficients, constant across cells. The high coefficients are those in (8). Hence \((Uu)(Uv)-U(uv)\in\ker P\) for \(u,v\in V\). Moreover
\[
                         U^* M_{Uf_p}U=M_{f_p}
\]
on the **entire** smooth space. The low-low entries follow from (9) and covariance, the low-high entries from (6)–(7) after applying \(\mathcal Q^*\), and the high-high entries from (3)–(4). This proves the two identities of CV, Section 6. Propagate each outer pair of an arbitrary five-insertion word by its positive middle-facing gap to kill the pair defect. Compress the middle insertion between the resulting transported vectors. All five-insertion words and all shorter words therefore agree. \(\square\)

The choice of \(R\) is a finite design choice for the given heat time. No limit of chains is used for equality. The construction still does not force the high-input multiplication defects to lie in \(\ker P\). Each evaluation row of \(U\) has finite spectral support because every path group is finite. Thus for a cyclic square this very model fails at six by the argument in CV, Section 7.

The [diagnostic script](curvature_five_anytime_checks.py) checks 45 weighted terminal paths exactly, the overlap and cross equations numerically, and the conditional laws in a seven-coordinate test with 4,608 outcomes. The latter includes diagonal pair corrections and a conditional second moment near an extreme point. These are finite algebraic checks of the formulas. The infinite existence and the estimates uniform over cells use the proof above.
