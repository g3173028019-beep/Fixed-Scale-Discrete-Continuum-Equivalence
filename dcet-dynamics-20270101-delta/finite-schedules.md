# Finite schedules, Gaussian loops and rational-rank obstructions

The Möbius circle probe with the first trigonometric harmonic added exhibits a strong difference between two continuum generators. At any one Poisson step the directed minimum is one. At any one ordinary Laplace–Beltrami heat step the directed dimension is **at least three**, and the same argument gives a lower bound of \(3r\) at generic schedules of rational rank \(r\). These directed lower bounds assume the concentration (AC2). They do not assume reversibility, a finite preparation or an invisible spectral cutoff.

## 1. Statements

On the Haar circle write \(e_n(\theta)=e^{in\theta}\). Use a fixed finite list of positive times, with arbitrary ordered mixtures of the corresponding transitions. Assume bounded site marks on one common bounded-jump separated placement, and one invariant probability with
\(\log N_\pi(e^{-u})=o(u)\). The continuum and hidden systems agree on all stationary words with positive mixed composition gaps.

For the Gaussian comparison suppose the real measured span contains the unit, the real and imaginary parts of \(e_1\), and a real function \(f\) with
\[
                   |\widehat f(n)|\ge e^{-C n}\quad(n\ge n_0).
                                                                    \tag{FG1}
\]
The real Möbius coordinate in [PO](matrix-time.md) suffices. One can use small positive affine likelihoods spanning all these probes. Assume the selected \(r\) times \(t_1,\ldots,t_r\) obey
\[
       |v\cdot t|\ge c(1+\|v\|_\infty)^{-(r-1+\epsilon)}
       \quad(0\ne v\in\mathbb Z^r),\qquad 0<\epsilon<1 .           \tag{FG2}
\]
This holds for every single time and for almost every \(r\)-tuple. For the latter assertion, on a bounded parameter box the bad slab at \(v\) has volume \(O(\|v\|^{-r-\epsilon})\) by integrating in the coordinate with largest coefficient. Sum and apply Borel–Cantelli, then remove the countably many exact hyperplanes and adjust the constant.

**Theorem FG.** Under (FG1)–(FG2), ordinary heat \(K_t e_n=e^{-tn^2}e_n\) forces
\[
                       V(Cm)\ge c m^{3r},\qquad n_{\rm place}\ge3r .       \tag{FG3}
\]
Here \(V\) is the supremal size of an undirected jump ball. The argument also gives \(\Theta(m^{3r})\) resolved harmonic coordinates by Gaussian diagonal loops through \(O(m)\) steps, in the sense made precise below.

In comparison, for the Poisson clock and the same rational experiments, [RR and PF](simultaneous.md) give \(r\le n_{\rm place}<\infty\) under concentration for any finite schedule of rational rank \(r\), with no Diophantine assumption. The lower bound one for \(r=1\) is attained. The present Gaussian proof uses the first harmonics as additional measured probes. It does not apply verbatim to the Möbius pair alone, for which see [HI](heat-infinite.md).

## 2. Available diagonal multipliers

A loop made by multiplying by \(e_{\pm1}\) and inserting the prescribed heat steps has net zero frequency shift. If \(s_i\) is the signed displacement at its \(i\)-th heat step, the multiplier at \(n\), up to a nonzero scalar independent of \(n\), is
\[
                    \exp(-T n^2+b n),\qquad
          T=\sum_i t_{j_i},\qquad b=-2\sum_i t_{j_i}s_i .          \tag{FG4}
\]
Reflection and averaging give \(e^{-T n^2}\cosh(bn)\). These formulas count genuine positive waits; no value of a derivative of the heat is assumed measured. They extend the variable-area loops of [the circle selector](review-chain.md).

For a large integer \(m\) we can take
\[
 T=\sum_{j=1}^r l_j t_j,\quad 8m\le l_j\le9m,\qquad
 b=2\sum_{j=1}^r a_j t_j,\quad m^2\le a_j\le2m^2,                 \tag{FG5}
\]
with integer choices independent. In the \(j\)-th block walk from zero down to \(-m\) and back by unit steps. With one wait at each new height the negative area is \(m^2\) in absolute value. Insert \(m\) additional waits at heights in \([-m,0]\), realizing every integer increment from zero to \(m^2\) by using full heights and a remainder, then fill at zero. Reserve a blank at the beginning and the end. Concatenate the blocks. All diagonal multipliers in (FG5) cost \(O(m)\) steps.

The \(M=(m+1)^r\) lengths are distinct, separated by at least \(c m^{1-r-\epsilon}\). The \(B=(m^2+1)^r\) areas are distinct, with spacing at least \(c m^{-2(r-1+\epsilon)}\). Write \(D=MB\). There are also at most \(O(m^{3r})\) different pairs in (FG4) at \(O(m)\) steps, since each count has size \(O(m)\) and each signed area size \(O(m^2)\). For a fixed larger schedule of the same rational rank use a rational basis of the times and clear its fixed denominators. This upper count concerns only these diagonal loops.

## 3. A well-scaled rectangular window

For any integer \(N_0\asymp D\) use consecutive rows \(x_i=N_0+i\), \(1\le i\le D\). Order the \(D\) pairs first by decreasing \(T\), and within each block by increasing \(b\). Write \(g_j(x)=-T_j x^2+b_j x\). For all large \(m\),
\[
 \left\|\biggl(\left[e^{-T_j x_i^2}\cosh(b_j x_i)\right]_{i,j=1}^D\biggr)^{-1}\right\|
                             \le \exp(C m D^2).                   \tag{FG6}
\]
The inverse here is that of the full matrix. The constants may use fixed lower and upper ratios for \(N_0/D\).

**Proof.** First use \(e^{g_j(x_i)}\). The derivatives \(g_j'\) are increasing in \(j\) on the entire row interval. In fact across a block boundary the derivative gap is at least
\[
             c D m^{1-r-\epsilon}-C m^2
                        \ge c' m^{2r+1-\epsilon}=:G_m .
\]
Take additive column constants \(h_j\), starting at \(h_1=0\), such that \(g_j+h_j\) and \(g_{j+1}+h_{j+1}\) agree halfway between their assigned rows. At \(x_i\) the maximal adjusted value is \(g_i(x_i)+h_i\). Divide the row by its exponential. The resulting matrix \(A\) has unit diagonal, entries at most one and off-block entries at most \(e^{-G_m/2}\), by integration from a crossed midpoint and summation of the adjacent inequalities. All row and column log scalings are \(O(mD^2)\). Indeed the total variation of the ordered durations is \(O(m)\), and that of the areas at most \(O(M m^2)\); their contributions to the column constants are \(O(mD^2+M m^2 D)=O(mD^2)\).

Inside a block the common quadratic cancels. For local indices \(0\le i,j<B\), let \(b_j\) denote the ordered areas in that block, and \(g_i^{\rm row},g_j^{\rm col}>0\) the row and column scales **including** the common quadratic and initial-row offset. The block is
\[
             A_{ij}=g_i^{\rm row} e^{i b_j} g_j^{\rm col},
\]
where \(i\) in the exponent is an integer index. Its determinant equals
\[
                   \prod_{j<k}(1-e^{b_j-b_k}),
\]
since the diagonal entries are one. For the cofactor deleting row \(i\) and column \(j\), the remaining unscaled Vandermonde determinant is the usual Vandermonde on the remaining nodes times the elementary symmetric polynomial of order \(B-1-i\) on those nodes. This identity follows by appending a variable node and taking the coefficient of the missing power. Its absolute value is bounded by \(2^B\) times the largest ordered matching product of the remaining rows and columns, times the correction product \(\prod_{p<q,\ p,q\ne j}(1-e^{b_p-b_q})\). Indeed the largest elementary symmetric monomial uses the largest \(B-1-i\) nodes. After row and column scaling that matching product is at most one. All correction factors **not involving \(j\)** cancel in the inverse formula. The minimum spacing of the \(b\)'s therefore gives
\[
            |(A_{\rm block}^{-1})_{ji}|
              \le 2^B\prod_{k\ne j}(1-e^{-|b_k-b_j|})^{-1}
              \le e^{C B\log m}.
\]
This single-block cost is \(e^{o(G_m)}\) by \(\epsilon<1\). The off-block matrix, of norm at most \(D e^{-G_m/2}\), is harmless by the inverse perturbation bound. Replacing the exponential by twice the hyperbolic cosine adds entries at most \(e^{-c m^2D}\) after the same scalings since \(b_j\ge c m^2\). This proves (FG6) on undoing the scalings. \(\square\)

In particular the loop count in §2 is attained as a dimension of diagonal tables on an interval of \(D\) consecutive positive harmonics. The norm in (FG6) will be compensated by a stronger reset on the **input**.

## 4. An approximate constant projection at the enlarged scale

It is important to eliminate small harmonics as well as the well-conditioned high windows. Use a sequence of overlapping windows of geometric sizes. First take the matrix in (FG6) on \(x=D,\ldots,2D-1\). Let \(F_j\) be its diagonal operators. Each satisfies \(\|F_j\|\le e^{C m^3}\) by completing the square. Choose a fixed large \(L\) and take a blank \(Z\) of duration \(t_1\lceil Lm\rceil\). On the window, solve
\[
                 \sum_j c_j F_j(x)=Z(x).
\]
By (FG6) and the lower endpoint \(D\), choosing \(L\) large makes \(\sum|c_j|\le e^{-c m D^2}\). The diagonal operator \(Z-\sum_j c_j F_j\) is therefore within \(e^{-c' mD^2}\) of \(Z\) in full operator norm. It vanishes on the indicated window and its reflection, and its value at zero is within the same small error of one. Normalize it to fix the unit. This gives a loop list \(H_m\) of cost \(O(m)\), norm at most two, and with all multipliers on \(|x|\ge2D\) bounded by \(e^{-c''mD^2}\).

Choose a real ratio \(\xi>1\) with \(\xi^{3r}<2\). Starting at \(m\), successively replace the parameter by \(\lfloor m/\xi\rfloor\) and continue in this way down to a sufficiently large fixed threshold. Since \(D(m)\sim m^{3r}\), the associated intervals \([D(m),2D(m)-1]\) overlap or touch at every adjacent pair of retained stages, increasing the threshold if necessary. The finitely bounded remaining frequencies can be killed by one fixed-degree polynomial of the first heat step, normalized at the constant. Each summand can be positively padded. Multiplying the diagonal lists gives a list \(S_m\) of cost \(O(m)\), because the stage parameters sum geometrically, with
\[
                    S_m1=1,\qquad
                 \|S_m-\Pi_0\|\le e^{-c_2 m D(m)^2}.             \tag{FG7}
\]
Here \(O(\log m)\) factors of norm at most two cost only a polynomial. This construction deliberately permits arbitrarily large coefficients in the lists, as the alternating cut uses each completed list at fixed \(m\).

## 5. Proof of FG

Take \(A_j=F_j M_f\) at the original scale \(m\). The synthesis from their unit columns has least singular value at least \(e^{-C mD^2}\). Indeed keep only the positive rows of the window in §4 and apply (FG1) and (FG6). Use the inverse square root of the Gram matrix to form \(D\) orthonormal columns \(u_i=B_i1\) by linear combinations \(B_i\) of these operators. The coefficient matrix has norm at most \(e^{C mD^2}\), and hence so do the \(B_i\), increasing \(C\) to absorb \(D\), \(\|f\|_\infty\) and the full diagonal-loop bound.

Precompose with the reset \(S_{\lceil C_3m\rceil}\), choosing \(C_3\) large enough once. Since \(mD(m)^2\asymp m^{6r+1}\), (FG7) gives
\[
    W_i=B_i S_{\lceil C_3m\rceil},\qquad
    W_i1=u_i,\qquad
    \|W_i-u_i\otimes1\|\le e^{-c_3 mD^2}.
\]
All these lists use \(O(m)\) positive steps, including padding on each side of \(M_f\) and at the two outer ends. Their two block arrays \([W_i^*W_j]\) and \([W_j^*W_i]\) have norm at most \(1+o(1)\) since the ideal arrays have norm one and every error block is exponentially small. Form the alternating scalar matrix of \(k\) pairs between constants as in [RR](simultaneous.md). Its trace is at least \(D^k\) by Jensen on \(\sum W_i^*W_i\), and its norm at most \((1+o_m(1))^k\). On the hidden side use formal reversals of the lists, and retain a set of first cuts of complement mass \(e^{-Ak}\). The retained rank is at most \(e^{o(k)} V(Cm)^{k-1}\) by (AC2). Choose \(A\) large enough at each **fixed** \(m\) to absorb every coefficient and matrix-size cost in the trace error. Taking \(k\)-th roots gives \(D\le(1+o_m(1))V(Cm)\), proving (FG3).

The extra factors of rank in this proof have distinct origins. The elapsed times provide order \(m^r\) choices. Bounded harmonic walks also provide order \(m^{2r}\) signed areas. Ordinary heat records both quantities in its frequency-dependent exponent. On a positive Poisson ray above the walk's radius, \(|n+s_i|=n+s_i\), so the same area contributes only a frequency-independent scalar. This difference concerns diagonal loops and does not assert an upper bound on arbitrary Gaussian realizations.

## 6. An exact constant-cost rank-one return on the Poisson circle

There is a stronger result on the Poisson side. For the two Möbius readings of [PO](matrix-time.md), without adding any first harmonics, one can implement an exact rank-one operator at bounded cost on the entire Fourier space. This removes any interpolation or small-denominator estimates from the directed rational-rank lower bound. A pointwise positive hidden reading also supplies the extra coordinate obstruction for reversible realizations on the circle.

Use just one available time, absorbed into \(0<q<1\), and put \(K e_n=q^{|n|}e_n\). The complex measured span contains the multiplication \(M\) by \(a z/(1-az)\) with \(0<a<1\), and its conjugate. Set \(c=(1+q)/(1-q)\) and
\[
       R=MKM-\frac q{1-q}MK+\frac1{1-q}KM,\qquad
       L=MKM+\frac1{1-q}MK-\frac q{1-q}KM.
\]
Each summand uses exactly one wait. For \(n<m\) the matrix entry of \(MKM\) is \(a^{m-n}\sum_{n<j<m}q^{|j|}\), and all three terms vanish for \(n\ge m\). Direct summation gives
\[
 \frac{R_{mn}}{c a^{m-n}}=
  \begin{cases}
      0& n\ge0,\\
      q^{-m}-q^{-n}& n<m\le0,\\
      1-q^{-n}& n<0<m .
  \end{cases}
\]
Reflection and transposition give \(L_{mn}=R_{-n,-m}\). In particular \(R\) kills nonnegative inputs and \(L\) has only strictly positive outputs. In the order \(L K R\) the product is nonzero and has rank at most two. Explicitly for \(i,j\ge1\) the entry at row \(i\) and column \(-j\) is
\[
 c^2 a^{i+j}\big[
         (1-q^i)(1-q^j)+(1-q^i)h_j+h_i(1-q^j)\big],
       \qquad h_j=\sum_{l=1}^{j-1}q^l(q^l-q^j).
\]
The first term is passage through zero and the others use negative and positive intermediate indices. There are no other entries. The two sequences \(1-q^j,h_j\) are independent, since \(h_1=0\) and \(h_2>0\). Pad by \(K\) at both ends to obtain an admissible list
\[
                            D=K L K R K .
\]
Its range is spanned by the two positive-ray sequences \(u_j=(aq)^j(1-q^j)\) and \(v_j=(aq)^j h_j\), and its initial space by their reflected copies. In the coefficient formula the matrix between the two pairs is invertible.

The real symmetric forms \(D^* K^l D\) for \(l\ge1\) span all real symmetric two-by-two forms in the reflected coordinates. Indeed if one linear functional annihilates them all, there is a real homogeneous quadratic \(Q\) with
\[
                    \sum_{j\ge1} q^{lj} Q(u_j,v_j)=0
                                    \qquad(l\ge1).
\]
Successively divide by \(q^l,q^{2l},\ldots\) after removing earlier vanishing terms and take \(l\to\infty\). Absolute summability gives \(Q(u_j,v_j)=0\) at every index. The ratios \(h_j/(1-q^j)\) have at least three distinct values. In fact each existing summand \(q^l(q^l-x)/(1-x)\) increases strictly when \(x=q^j\) decreases, and new terms are positive. Hence \(Q=0\). It follows that a fixed finite signed combination realizes the normalized orthogonal projection \(\Pi_u\) onto the line of the reflected \(u\). Every summand is padded, uses only positive integer compositions and has bounded length independent of the subsequent window. All matrices here act on complexified \(L^2\); formal reversal conjugates the coefficients and marks as usual.

The reflected \(u\) itself is preparable from the unit, since it equals \((K-K^2)M^*1\). Thus both the prepared vector and its exact projection use only the two Möbius readings at one clock.

## 7. Exact simultaneous returns in products

Use the product Poisson semigroup on \(\mathbb T^d\), with one Möbius pair per coordinate in the measured linear span. Each pair may have its own \(0<a_j<1\). At a finite schedule of rational rank \(r\), one has the first bound below under (AC2). For the second bound assume additionally that both first harmonics in every coordinate are measured, as in the Gaussian comparison.
\[
     n_{\rm directed}\ge rd\quad\text{under (AC2)},\qquad
     n_{\rm reversible}\ge rd+1\quad\text{without any tail condition}.    \tag{FG8}
\]
The directed upper \(d\) at \(r=1\) is in [SL and RR](simultaneous.md). The following proof gives the reversible conclusion using only exact word identities, with no Diophantine hypothesis on the times.

**Product projection.** At one chosen time every summand of \(D\) uses exactly five heat ticks. Realize \(D\) separately on each coordinate and multiply the resulting \(d\) operators in one fixed order. The other coordinates merely wait at every tick. The product therefore factors as
\[
               D_{\rm tot}=\bigotimes_{j=1}^d K^{b_j}D_j K^{c_j}
\]
with fixed nonnegative integers \(b_j,c_j\), where the factors on the right are one-coordinate operators. Each output has support in the strictly positive ray. Consequently the norm limit of \(q^{-ld}D_{\rm tot}^*K_{\rm all}^l D_{\rm tot}\) as \(l\to\infty\) is the outer product of
\[
                 w=D_{\rm tot}^*(e_1\otimes\cdots\otimes e_1)
\]
with itself. Indeed the least energy on the positive orthant is \(d\), simple, with a gap of at least one. The limit is used solely as a finite-dimensional span argument: these operators all belong to the space of matrices on the fixed input support of dimension at most \(2^d\). A finite-dimensional linear span is closed. Hence the normalized projection onto \(w\) is a **finite exact combination** of the displayed positive-gap lists.

The vector \(w\) is a pure tensor, strictly positive in its Fourier coefficients on the negative orthant by the explicit matrix in §6, and zero elsewhere. It is preparable: apply each \(M_j^*\) once to the unit with intervening positive waits, then apply the projection just constructed and normalize. The coefficient of the projection is nonzero by positivity. Use \(w\) normalized henceforth.

**Independent outputs.** Choose \(r\) independent measured times \(t_l\). Apply \(M_1,\ldots,M_d\) in order, following each by a block of waits consisting of between \(m\) and \(2m-1\) copies of each \(t_l\), independently. The elapsed durations \(T_j\) between the \(j\)-th multiplication and the end are strictly decreasing and determine the whole array of chosen counts, by rational independence and differencing. On the strictly positive Fourier orthant the output at \(k=(k_1,\ldots,k_d)\) is
\[
                      C\prod_j(a_j e^{-T_j})^{k_j},
\]
with a nonzero scalar \(C\) depending on the choices. Indeed before its own multiplication a coordinate is a negative-ray vector with positive coefficients, and the positive part of its product by \(a_j z/(1-a_jz)\) is a positive constant times \(a_j^{k_j}\). After that multiplication it only waits. Distinct tuples of nonzero geometric bases give independent arrays on the positive orthant, by successive one-variable Vandermonde interpolation. Thus these \(m^{rd}\) vectors are independent with \(O(m)\) steps. Padding before the first multiplication if required only changes the positive constants.

**Cuts and the critical dimension.** For each depth take the span of *all* padded half-word images of \(w\) through that depth. Its dimension at depth \(s\) is at least \(c s^{rd}\) for large \(s\). Take an adapted orthonormal basis \(A_i w\) by increasing depth. With \(W_i=A_i\Pi_w\) one has on the entire continuum space
\[
                         W_i^* W_j=\delta_{ij}\Pi_w .
\]
The prepared endpoints \(w\) and the [alternating rank argument](review-tick.md) give the first bound in (FG8).

For the stated reversible bound we use an exact constant projection instead. In one coordinate put \(U=M_{e_1}\). Then
\[
       U^* K U + U K U^*-(q+q^{-1})K=(q-q^{-1})\Pi_0
\]
by checking the multipliers at positive, zero and negative integers. Pad at both ends by one heat step. In the product this leaves a power of the blank in all other coordinates. Composing the \(d\) lists and rescaling gives the exact constant projection. The independent-output argument above works from the constant itself, since the positive geometric tail after the single multiplication in a coordinate is then just \(a_j^{k_j}\). Use the nested basis from that start and \(\Pi_0\) in place of \(\Pi_w\). Reversibility makes the squared residuals of the paired identities on the constant measurable by positive-gap words. Thus they are pointwise zero at every positive-mass hidden site. The nested-grid proof of [chain-cut §7](chain-cut.md) with exponent \(rd\) and **fixed** selector length yields \(n_{\rm reversible}\ge rd+1\). This last argument uses the constant projection rather than inferring a pointwise nonzero hidden version of an arbitrary prepared vector.

### 7.1. A positive version without the extra harmonic on one circle

On one circle let \(f=1+M1+M^*1\), the real Möbius coordinate. If the hidden representative of \(f\) is strictly positive at every positive-mass site, the reversible conclusion \(n\ge r+1\) requires only the original Möbius pair. This applies, for example, if a positive scalar multiple of \(f\) is a measured likelihood and site likelihoods are required strictly positive.

Use the unnormalized reflected \(u^-\) of §6 and its conjugate \(u^+\). Both projections are fixed-cost lists and \(\langle u^+,D u^-\rangle>0\), so either vector is preparable from the other by applying \(D\) or its adjoint followed by projection and rescaling. Put \(s_i=a^2 q^i/(1-a^2q^i)\), \(C=s_1-s_2>0\). Geometric summation gives
\[
        (M-s_2 I)u^-= C\left(1+\sum_{k\ge1}a^k e_k
                                      +\sum_{k\ge1}a^k q^k e_{-k}\right).
\]
Indeed the negative coefficient of \(M u^-\) at \(-k\) is \(a^k(s_1 q^k-s_2 q^{2k})\), and the nonnegative coefficients are \(Ca^k\). Follow by \(K\) and add the conjugate calculation from \(u^+\). This prepares \((K+K^2)f\) from \(u^-\) at bounded cost. The input is already positively padded. In the reversible hidden model the two lists preparing this output from the unit agree pointwise, since the squared difference is a measured linear combination. Its value is strictly positive by the hypothesis.

Use the independent outputs from \(u^-\) in §7. Their dual lists obtained by the fixed projection onto \(u^-\) followed by this last preparation return the same nonvanishing function at every center. Division at each center by that function gives the identical coordinate spaces required in the exact nested-grid argument, with no lower bound on the size of the value. This proves the positive version.

## 8. Sharp intrinsic dimensions at every rational rank

Let the alphabet on the product Poisson torus consist of finite sums of products of rational coordinate functions without circle poles, and suppose its span contains one Möbius pair per coordinate. Let \(\mathcal C_m\) be the span of padded measured operators through \(m\) steps and \(H_m=\mathcal C_m1\). All interior marks have at least one separating gap. With no arithmetic hypothesis beyond rational rank \(r\) of the finite schedule,
\[
                 \dim H_m\asymp m^{rd},\qquad
                 \dim\mathcal C_m\asymp m^{2rd}.                 \tag{FG9}
\]
Thus the operator count has the exact square order of the column count, even for a Liouville ratio of two times. In particular the directed lower bound in (FG8) realizes the entire exponent detected by either of these intrinsic ranks.

The column lower bound follows by applying the independent-output argument to the constant. For the operator lower bound take \(A_iw\) independent as above. The \(A_i\Pi_w A_j^*\) are the full independent array of rank-one maps between these vectors and cost \(O(m)\), since the middle rank-one operator has fixed cost. This uses only the Möbius pairs.

We give the upper count since allowing arbitrary long strings of unsmoothed rational factors in [PF §4.1](simultaneous.md) would overcount the positive-gap algebra. On one circle every elapsed duration through \(m\) steps belongs to a set of size \(O((1+m)^r)\) by rational lattice coordinates. Each sequence obtained from a fixed coordinate or a fixed geometric-polynomial ray of the finite mark list has its output in a space of dimension \(O((1+m)^r)\). The possible finite coordinates have radii \(O(m)\). The other terms have the form \(j^l(a e^{-T})^j\) on a ray for a pole base \(a\) and an available elapsed duration \(T\), including zero. The degree \(l\) is uniformly bounded. Indeed in the same-ray convolution a pole can increase the carried degree only when the current shifted base equals that pole; otherwise the degree is retained or a new fixed-degree pole is created. Opposite-ray terms reset the base and degree, and finite coordinate shifts change only boundary corrections. Along a carried base its modulus decreases strictly at every positive gap, so it can meet each of the finitely many pole moduli at most once. This proves the column estimate, by the partial fraction calculation of [SL §2](simultaneous.md).

For the operator estimate test the positive and negative input rays on variable vectors \(v_x^\pm\) of coefficients \(x^j\), \(0<x<1\), and test the zero coordinate. These tests determine all the columns by power series uniqueness. Expand each individual mark into a bounded number of elementary reciprocal multipliers and coordinate shifts, **without removing the positive gaps between successive marks**. Until a term leaves the variable ray it has the form \(v_{e^{-T}x}^\pm\) times a rational scalar. The elementary formulas in PF §4.1 show that the possible nonzero scalar poles are
\[
                     a e^T,\qquad a^{-1}e^T .
\]
For any one prescribed pole and base the duration is determined. The elapsed duration increases strictly between successive measured letters, so any pole has uniformly bounded multiplicity across an entire word, accounting for the bounded number of elementary factors at each letter. Zero and infinity have multiplicity or growth order \(O(m)\). Thus a common denominator of degree \(O(m^r)\) suffices and the scalar numerators have degree \(O(m^r)\). After leaving the variable ray the remaining fixed profiles have the column bound just proved. The number of still-variable profiles is also \(O(m^r)\). Multiplying the scalar and profile counts gives \(O(m^{2r})\) operators on one circle. Tensoring the coordinate estimates proves (FG9).

The bounds (FG9) describe the exact algebraic ranks, not a construction in that many spatial coordinates. The available finite-dimensional upper construction PF does not preserve these exponents when replacing dense coefficient tables by bounded-degree transitions. For \(r>1\) the gap between the placement lower bound and that construction remains open.
