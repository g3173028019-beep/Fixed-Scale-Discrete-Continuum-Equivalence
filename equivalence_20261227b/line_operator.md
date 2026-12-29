# No rooted linear growth for a complete nonconstant smooth heat band

This note closes the scalar case after [L](lead_line.md), [RL and RQ](review_lead_line.md), [LCX](line_continuation_cut.md) and [LCG](line_continuation_germs.md). For an infinite Laurent tail, the finite loss of dimensions at each multiplication is absorbed by applying a fixed number of longer words with disjoint ranges of a weighted count. Once all tails are finite, an exact filter isolates the two extreme shifts. The second step is needed because finiteness of each individual spectral support need not give a common bound.

## 1. Statement and reduction

**Theorem LO.** Let a closed connected smooth Riemannian manifold of positive dimension, with probability volume, carry a complete finite Laplace band containing a nonconstant function. Fix a single heat step \(K=e^{-\tau\Delta}\), \(\tau>0\). Suppose a connected reversible stochastic comparison on countably many positive masses, with bounded probe representatives, has one common unital band isometry respecting the band action and all stationary words of all lengths at strictly positive integer gaps. Then at every site \(o\), the radius-\(R\) balls of its support graph satisfy
\[
                          \liminf_{R\to\infty}\frac{|B_R(o)|}{R}
                                            =+\infty .             \tag{LO1}
\]
In particular no separated line with bounded jumps can realize the data. For the complete microscopic cutoff the required connectedness follows from the simple stationary eigenvalue. The statement covers even a simple first eigenfunction as the only nonconstant observed direction.

Assume on the contrary that \(|B_R(o)|\le C R\) at arbitrarily large integer radii, with \(C\ge1\). All balls are then finite. We complexify. Choose an observed first positive eigenfunction \(f\) with energy \(\lambda\). The reached space is infinite dimensional because it contains every polynomial in \(f\) by heat injectivity, so the comparison has infinitely many sites. In that smooth space put \(A=M_f\), let \(U\) be the isometry obtained by joining half words, and write
\[
    h_x=U^*(\mathbf1_x/\pi_x),\qquad
    E_R=\operatorname{span}\{h_x:x\in B_R(o)\},\qquad
    E=\bigcup_R E_R,\qquad W=K E .
\]
The rows have total span and \(\langle1,h_x\rangle=1\). The two positive-gap row identities give
\[
               K E_R+A K E_R\subset E_{R+1},\qquad
               W\subset E,\qquad p:=\dim(E/W)<\infty .           \tag{LO2}
\]
Indeed \(\dim E_{R+1}\ge\dim E_R+\dim(E_R/(E_R\cap W))\), since \(K\) is injective and \(E_R+K E_R\subset E_{R+1}\). The last summand is nondecreasing and hence bounded by \(C\), proving finite codimension without closure. The propagation bound holds about every center.

We state the precise analytic inputs from [LCG, (G1)–(G3)](line_continuation_germs.md). The effective space is a weighted interval with simple spectrum. In its doubled arclength phase the letter is \(F(z)=F(1/z)\). Put \(m=-a\) in the notation of LCG, so that
\[
              F(z)=z^{-m}\sum_{i\ge0}f_i z^i,\qquad
                m\in\mathbb Z\setminus\{0\},\qquad f_0\ne0.       \tag{LO3}
\]
At all sufficiently high indices \(n\), the heat multipliers are exactly
\[
                 b_n=B e^{-\alpha(n+c)^2},\quad B,\alpha>0.         \tag{LO4}
\]
For each of finitely many fixed LCG rows \(i\), the high negative Laurent coefficients of a heat vector \(v\in\operatorname{ran}K\) in the normalized germ are
\[
     y_k(v)=\sum_{n\ge k} d_{n,n-k} x_n(v),\qquad
     x_n(v)=\alpha_{in}\langle\phi_n,v\rangle,\qquad
     d_{n,0}=1,\quad |d_{n,n-k}|\le D^{n-k}\quad(n\ge k\gg1).       \tag{LO5}
\]
For every sufficiently high \(n\) at least one \(\alpha_{in}\) is nonzero. No lower size bound is required. The upper bounds in (G2) imply \(|x_n(v)|\le C_v e^{-\eta n^2}\) for some \(\eta>0\). Whenever \(v,Av\) are both heat vectors, the continued expression for \(Av\) equals \(F\) times that for \(v\). This uses preservation of polynomial dependencies by LCG, including [IU, Section 4](line_irregular_units.md) for the irregular projections. It does not assert that multiplying an arbitrary heat vector gives another heat vector.

## 2. The triangular action on rapidly decreasing sequences

Fix one germ. Use sequences bounded by \(C e^{-\eta n^2}\) for some positive \(C,\eta\), modulo sequences of finite support. This quotient keeps only eventual identities. The matrix \(D_*\) in (LO5) is upper triangular with diagonal one and entries in column \(k+a\) of row \(k\) bounded by \(D^a\). It has an inverse of the same type. Indeed the entry at excess \(a>0\) in the formal inverse sums over the ordered positive subdivisions of \(a\), of which there are \(2^{a-1}\), and each product is bounded by \(D^a\). These matrices act on the indicated sequences and preserve finite support. The products and all rearrangements used for inversion are absolutely summable there by Gaussian decay.

On negative coefficients, multiplication by \(F\) is represented for all sufficiently large row indices by
\[
                    (R_F y)_k=\sum_{i\ge0} f_i y_{k-m+i} .
\]
Indeed the coefficient of \(z^{-k}\) uses only negative powers of the other factor for \(k>m\). The coefficients of the analytic factor in (LO3) have at most exponential growth. Thus \(S=D_*^{-1} R_F D_*\) satisfies
\[
         (S x)_k=\sum_{a\ge0} s_{k,a}\,x_{k-m+a},\qquad
              s_{k,0}=f_0,\qquad |s_{k,a}|\le D_1^{a+1},           \tag{LO6}
\]
by convolution of the three exponential bounds. Write \(T\) for diagonal multiplication by \(b_n\) of (LO4). On these sequence classes the two available letters are \(T,ST\):
\[
         x(K v)=T x(v),\qquad x(AK v)=S T x(v)
                        \quad\text{if }v\in W,\ AKv\in W.        \tag{LO7}
\]
The first identity holds already without the condition on \(AKv\). The second uses (LO5) for \(Kv,AKv\). A finite discrepancy of the actual and formal output sequences stays finite after any finite list of subsequent formal operations, by the one-sided shift in (LO6).

**Lemma LO2.** Suppose \(x\) has infinite support in the indicated sequence class. Consider words of a fixed length \(l\) in \(T,ST\), each with exactly \(j\) occurrences of \(ST\). Let \(r_i\) count the occurrences of \(ST\) among the first \(i\) letters in application order, with \(r_0=0\). Define
\[
                       \mathcal A(w)=\sum_{i=0}^{l-1} r_i .
\]
One word for each distinct value of \(\mathcal A\) yields linearly independent outputs on \(x\), even modulo finite support.

**Proof.** Choose \(n\to\infty\) through indices with \(x_n\ne0\) and \(|x_n|\ge |x_{n+a}|\) for all \(a\ge0\). Such indices exist by taking successive tail maxima. Evaluate the output at \(n+jm\). Taking \(a=0\) at all uses of (LO6) gives
\[
   x_n f_0^j B^l
       \exp\!\left[-\alpha\left(
          l(n+c)^2+2m(n+c)\mathcal A(w)+m^2\sum_{i=0}^{l-1}r_i^2
                          \right)\right].                        \tag{LO8}
\]
The other terms are smaller in total absolute value by a relative factor \(O_l(e^{-\alpha n})\). In detail give the step at position \(t\), \(1\le t\le l\), excess \(a_t\ge0\), zero for a plain \(T\). Reading backwards from the selected output, the heat factor at that step is evaluated at
\[
                n+m r_{t-1}+\sum_{i=t}^{l} a_i .
\]
All intermediate indices stay high for fixed \(l\) and large \(n\), even for \(m<0\). The input is at \(n+\sum_i a_i\). Relative to (LO8), the extra heat suppression is bounded by \(\exp(-\alpha n\sum_i a_i)\) once \(2(n-|m|l+c)\ge n\). Use maximality of \(|x_n|\) and (LO6) and sum the resulting geometric series over the \(j\) excesses, excluding the all-zero list. This proves the estimate and absolute convergence.

In a nontrivial relation choose the surviving word with least \(m\mathcal A(w)\). Its term (LO8) dominates all others by distinct real linear exponents in \(n\). No cancellation on the selected sequence is possible. \(\square\)

For \(l,j\) fixed the attainable values are a consecutive integer interval of width \(j(l-j)\). The extreme arrangements put all the \(ST\)'s first or last. Successive interchanges of adjacent unlike letters from one arrangement to the other change the count by one.

## 3. Paying the finite codimension loss

**Proposition LO3.** Every vector of \(E\) has finite spectral support.

**Proof.** If some \(h\in E\) has infinite spectral support, one of the finitely many germs in (LO5) detects infinitely many of its nonzero components. Fix that germ. The space
\[
                         V_h=\operatorname{span}\{K^i h:i\ge1\}
                                  \ \subset W
\]
is infinite dimensional. Every nonzero member still has infinite support detected by that germ, since a nonzero polynomial has only finitely many zeros among the distinct high multipliers.

For any fixed word of length \(l\) in \(K,AK\), requiring every successive output to belong to \(W\) costs at most \(pl\) linear conditions on a subspace of \(W\). Indeed at each step the current output lies in \(W\subset E\), so the next output lies in \(E\) by (LO2), and membership of \(W\) amounts to vanishing in \(E/W\). This argument works on any subspace already subjected to other conditions.

Choose an even integer \(l_0\ge 72(p+1)\). There are only finitely many words through length \(l_0\). Impose all their successive conditions on \(V_h\), and select a nonzero survivor \(v\). This is the only step at which we pay for all words separately. The vector \(v\) belongs to \(E_{R_0}\) for some finite \(R_0\), potentially large, now fixed. At length \(l_0\) with \(l_0/2\) marked letters \(AK\), select one word of every attainable count. By (LO7) and Lemma LO2 their images of \(v\) are independent, and their span \(S_0\subset W\) has dimension \(d_0=l_0^2/4+1\).

Inductively let \(l_i=5^i l_0\). We construct \(S_i\subset W\cap E_{R_0+l_i}\) of dimension \(d_i\), whose sequence images are injectively represented by a subspace of combinations of formal words on \(x(v)\) of length \(l_i\), with \(l_i/2\) marked letters and distinct counts. At step \(i\) set \(l=l_i\). The full count interval for a prefix has width \(l^2/4\). Choose **nine** suffixes of length \(4l\) with \(2l\) marked letters, whose counts are separated by \(l^2/4+1\). This is possible since their own interval has width \(4l^2\). On appending to the prefixes all counts acquire a common additional offset \(4l(l/2)\), besides their individual suffix counts. The nine translated intervals are therefore disjoint.

For each suffix separately restrict \(S_i\) to the subspace whose successive outputs along that suffix stay in \(W\). Its dimension is at least \(d_i-4lp\). On that subspace (LO7) applies successively to the **actual linear combination** being propagated. Individual formal terms of the prefix representation need not be separately in the domain. The new formal words act on \(x(v)\), have the same length \(5l\) and the same marked count \(5l/2\), and have pairwise distinct counts in their combined list. Lemma LO2 makes each map injective and the nine images independent. Taking their sum gives the inductive property and
\[
                       d_{i+1}\ge9(d_i-4p l_i).
\]
In particular
\[
             \frac{d_i}{9^i}\ge d_0-4p l_0\sum_{t\ge0}(5/9)^t
                                 =d_0-9p l_0>0 .
\]
All actual outputs have spatial cost at most \(R_0+5^i l_0\) about \(o\). By monotonicity the lower bounds of order \(9^i\) at these radii imply \(|B_R(o)|/R\to\infty\), contradicting the assumed liminf. This proves the proposition. \(\square\)

## 4. The extreme displacement of multiplication

Since the rows have total span, projection of \(E\) onto each finite-dimensional reached eigenspace is onto. Each vector of \(E\) is now finitely supported in the spectrum. Polynomial interpolation in \(K\) on the support of a chosen preimage therefore gives the projection itself in \(E\). Thus \(E\) is precisely the algebraic sum of the reached eigenspaces, and \(W=E\). It follows that \(A E\subset E\). In particular each \(A\phi_n\) is a finite sum of eigenfunctions.

For a nonzero finite spectral vector \(v\) of highest index \(N\) sufficiently large, the highest detected pole index in (LO5), maximized over the finitely many germs, is exactly \(N\). There is no contribution beyond \(N\) and some row has \(y_N(v)\ne0\). A finite set of low modes has a common finite upper pole bound. Multiplication by \(F\) raises that index by exactly \(m\), including when \(m<0\). For \(N\) large, \(N+m\) is above all fixed low exceptions. Consequently
\[
                       \max\operatorname{supp}(A\phi_N)=N+m
                                    \qquad(N\gg1).                \tag{LO9}
\]
This step uses the **actual coefficient identity** (LO5) at all sufficiently large indices, not the quotient by finite support introduced in Section 2. The index threshold there is uniform over heat inputs: only the finitely many low modes have to be discarded in (G3).

If \(m<0\), the nonzero entry at \(N+m\) in (LO9) contradicts (LO9) at \(N+m\) by self-adjointness. Thus \(m\ge1\). By symmetry again, at all sufficiently high levels the only possible changes of index are \(-m,\ldots,m\), with the step \(+m\) always nonzero. All products involving bounded low inputs have bounded output support. This is stronger than finite support in each column alone.

## 5. Isolating the two extreme paths by positive waits

Fix \(l\ge2\) uses of \(A\). For a path through spectral indices \(n_0,\ldots,n_l\) write \(z_i=b_{n_i}/b_{n_{i-1}}\), \(1\le i\le l\). If all indices are high and the consecutive changes are \(d=n_i-n_{i-1}\), \(e=n_{i+1}-n_i\), then (LO4) gives the exact relation
\[
                      z_i^e/z_{i+1}^d=\exp(\alpha d e(d+e)) .     \tag{LO10}
\]
Form the polynomial
\[
  H(X,Y)=X^bY^b(X-1)(Y-1)
   \prod_{\substack{1\le |d|,|e|\le m\\
                   (d,e)\notin\{(m,m),(-m,-m)\}}}
        \left(X^e-\exp(\alpha d e(d+e))Y^d\right)
\]
with \(b\) large enough to clear negative exponents, and let \(h\) bound both variable degrees. On any pair of consecutive changes other than \((m,m)\) or \((-m,-m)\), one factor vanishes. On either desired pair the polynomial is nonzero for all sufficiently high indices. Indeed for \(d\ne e\) the ratio \(X^e/Y^d\) there has a nonconstant real exponential dependence on the initial index and can meet the forbidden value at most once. For \(d=e=t\ne0\) it equals \(\exp(2\alpha t m^2)\), which differs from \(\exp(2\alpha t^3)\) whenever \(|t|<m\). Neither ratio \(z_i\) at a nonzero extreme shift can equal one at high indices.

Take \(2h+1\) heat factors before each use of \(A\), in application order. Moving one heat factor from immediately before \(A_i\) to immediately after it multiplies the path weight by \(z_i\). The product
\[
                            \prod_{i=1}^{l-1} H(z_i,z_{i+1})
\]
has degree at most \(2h\) in every \(z_i\). Thus expansion into monomials and moving the prescribed numbers of factors implements the product as a linear combination of legal words. Each marked multiplication retains at least one preceding heat step. This is the positive-wait operation of [SF](singular_filter.md) with a larger shift list. When every index is sufficiently high, precisely the two paths of constant displacement \(+m\) or \(-m\) survive, with nonzero filter factors.

Now add \(l\) further heat factors spread over the \(l+1\) slots. Let \(a_i\) be their counts after \(i\) marked multiplications, \(0\le i\le l\). Choose one spread for each value \(r=0,\ldots,l^2\) of \(\sum i a_i\), attainable by choosing \(l\) integers between zero and \(l\) with the given sum. The total cost measured in letters \(K,AK\) is \(s_0=(2h+2)l\). On a surviving path of initial index \(n\) and constant shift \(\delta=\pm m\), the additional weight is
\[
          b_n^l \exp\!\left(-\alpha m^2\sum_i i^2 a_i\right)
                    \left(\exp(-2\alpha\delta(n+c))\right)^r .     \tag{LO11}
\]
Cancel the middle scalar, common to both directions and all initial indices, by multiplying the entire word combination by its reciprocal.

Choose \(N_0\) beyond all high-index thresholds in these calculations and with \(N_0+c>0\). Choose \(J\ge N_0\) also exceeding every output index of inputs below \(N_0\) under \(A\), a finite list. Any path reaching an output index above \(J+ml\) must have stayed above or at \(N_0\). Otherwise its last low input would have reached at most \(J\) on leaving, with all later changes at most \(m\). Thus on the tested outputs the low-index exceptions cannot contaminate the filter.

For a row \(h_x\) select distinct occupied indices \(n>J\) and look at the output coordinates \(n+ml\). Each such coordinate, as a function of \(r\), has a nonzero term with base \(\exp(-2\alpha m(n+c))<1\) by the upward extreme path and (LO9). Its only possible other term is from \(n+2ml\) with base \(\exp(2\alpha m(n+2ml+c))>1\). These bases are mutually distinct over the selected output coordinates and over the two signs. For \(D\) such indices with \(2D\le l^2+1\), the corresponding coordinate rows are independent by Vandermonde applied to the \(l^2+1\) spreads. The filtered words on \(h_x\) lie in the span of the rows of its ball of radius \(s_0\). We have therefore proved, simultaneously for all sites,
\[
      |B_{s_0}(x)|\ \ge\
         \min\!\left\{\#\{n>J:\langle\phi_n,h_x\rangle\ne0\},
                                   \left\lfloor(l^2+1)/2\right\rfloor\right\}.
                                                                    \tag{LO12}
\]

## 6. The last step uses only one fixed test radius

Choose \(l\) large enough that \(\lfloor(l^2+1)/2\rfloor>48 C s_0\). All constants are now fixed. Every site with \(|B_{s_0}(x)|\le48 C s_0\) has its row supported on at most \(J+1+\lfloor48 C s_0\rfloor\) energies, by (LO12). Its constant component is one, so polynomial interpolation in \(K\) extracts the common vector \(1\) from the rows within a fixed radius \(T=J+1+\lfloor48 C s_0\rfloor\). The polynomial may depend on the site, but its degree bound does not.

The span of words of length \(k\) in \(K,AK\) on \(1\) has dimension at least \(k+1\). Indeed for every finite nonzero subspace \(D\), \(K D\) has the same dimension by injectivity and cannot be invariant under \(A\), since multiplication by a nonconstant first eigenfunction with null level sets has no eigenvectors. Therefore \(K D+A K D\) gains at least one dimension. Apply [SE1, (S6)](review_sheet.md) with the just obtained fixed \(s_0,T\), \(v=1\) and unit lower slope. It contradicts the assumed rooted liminf. This proves (LO1). \(\square\)

For a separated line with separation \(a>0\) and jump bound \(L\), every radius-\(R\) support ball has size at most \(1+2LR/a\), giving the stated impossibility. The passage through high spectral indices and continued germs is part of the proof at the prescribed time and fixed spacing. No negative waits or coincident observations enter the rank tests.

**Finite arithmetic checks.** Enumeration of 16,382 binary words at lengths one through thirteen verified the 104 attainable count intervals. Testing the logarithms in (LO10) by exact integer arithmetic on \(1\le m\le10\), \(n=20m^3,100m^3,500m^3\), and \(4c=0,1,2,7\) verified the intended two surviving pairs in all 21,240 cases of actual consecutive changes. The dimension recursion and translated interval spacing were checked through twenty stages for \(p=0,\ldots,99,1000,10000\). These checks cover the finite formulas only.
