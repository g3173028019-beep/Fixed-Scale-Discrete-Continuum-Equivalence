# An invisible cutoff obstruction with a common probability floor

**Theorem IF.** For one step there is a compact family of all positive-gap records with a fixed 342-dimensional band and a fixed band matrix such that

* every record has the complete cutoff on its reached representation at \(\widehat\beta=.7\),
* every record has a weak realization on the same half-line with the same stationary masses, bounded marks, support graph and uniform positive lower bound on all nonzero transition probabilities, and with step at least \(.2I\) in spectral order,
* the records admitting the full cutoff do not form an \(F_\sigma\) set even relative to this compact family. The admissible subset is identical with or without the geometric and uniform bounds.

One can use positive separation \(\delta\) and jump cap \(1100\delta\). A weak realization permits complementary eigenvectors at the cutoff. The theorem strengthens [I2](recognition_invisible.md) in the uniform probability bound. Unlike [J2](recognition.md), **every** record passes the visible endpoint test. The records are abstract and are not asserted to be smooth heat data.

The [rational diagnostics](recognition_floor_checks.py) test local row and sign identities and the numerical bounds on finite prefixes. The infinite endpoint argument is given below.

## 1. Two boundary levels and a half-line

Use \(\beta=1/4,\ s=1/128\). Let \(r_i\in[1/2,1]\) for \(i\ge1\) be independent parameters, set \(h_0=1,\ h_i=\prod_{j=1}^i r_j\), and define
\[
          a_i=\frac{1-\beta+(r_{i+1}-s)a_{i+1}}
                          {s^{-1}-r_i^{-1}}\quad(i\ge1).
\]
As in [J2](recognition.md) this is a contraction on bounded sequences, now with Lipschitz constant at most \(1/126\). It preserves \([.0058,.0061]\) in each slot by substitution, so the unique bounded solution lies in these intervals and has continuous entries in the product topology.

On tail levels \(i=0,1,\ldots\), use the counting matrix \(K\) with neighboring entries \(a_i\) between \(i-1,i\), and diagonal
\[
              K_{ii}=\beta-a_i/r_i-a_{i+1}r_{i+1},
\]
omitting the first subtraction at 0. Its entries are nonnegative and
\[
       \langle x,(\beta I-K)x\rangle
                        =\sum_{i\ge1}(a_i/r_i)(x_i-r_i x_{i-1})^2 .
                                                               \tag{IF1}
\]
Hence its upper bound is \(\beta\) with equality on a nonzero vector just when \(\sum h_i^2<\infty\). Use unnormalized masses \(\rho_i=s^{2(i+1)}\) in the tail. The probability-coordinate matrix \(K^{\rm prob}\) has row sum one except at zero, by the equation for \(a_i\). There the deficit is \(u=1-\beta+a_1(r_1-s)\), with \(.75<u<.757\).

Add two boundary levels \(Y_1,Y_2\), each of mass \(1/2\), and extend \(K^{\rm prob}\) to a reversible stochastic index kernel \(Q\) by
\[
     Q(0,Y_j)=u/2,\qquad Q(Y_j,0)=us^2,\qquad
     Q(Y_j,Y_{j'})=(1-us^2)/2\quad(j,j'=1,2).
\]
Normalize all level masses by their sum. Off its constant vector the upper quadratic bound of \(Q\) is strictly less than \(\beta\) on every nonzero vector. To see this, the difference of the two boundary indicators has multiplier zero. In their symmetric subspace there is one boundary point. A vector orthogonal to the unit with quotient at least \(\beta\), together with the unit, would span a plane of such quotients. A nonzero member vanishing at the boundary then has quotient at most \(\beta\) by (IF1). Equality would require zero coefficient on the unit and a tail vector proportional in counting coordinates to \(h\). This vector cannot be orthogonal to the unit since all entries are positive.

## 2. The class graph and its level kernels

There are nine core classes \(A,B,V_1,\ldots,V_7\), and one private class \(c^*\) for each core class \(c\). Give all 18 classes equal masses and the same conditional law of the level. Use the following undirected edges between classes, with the probabilities specified for each individual direction.

* The star edges \(A-B,A-V_j\) and the private edges \(c-c^*\) have probability \(\zeta=10^{-4}\) and preserve the level.
* Each edge \(B-V_j\) has probability \(\epsilon=10^{-7}\) and uses a reversible stochastic index kernel \(F_j\). These are the only other edges.

Write \(G_{cd}\) for the conditional level kernel on an edge, and \(e_{cd}\) for its probability. The \(F_j\) are as follows.

1. For \(j=1,2\), average the pair \(Y_j,0\) according to their two masses. All unmentioned levels in every kernel hold.
2. For \(j=3,4\), average each disjoint tail pair \(i,i+1\) in its two masses for all even and all odd \(i\ge0\), respectively.
3. For \(j=5,6,7\) use the disjoint triples \(i-1,i,i+1\) centered at nonnegative \(i\) in residue \(j-5\) modulo 3. In the first triple centered at 0 use \(Y_1\) as its lower endpoint. From the center go to \(i+1\) with probability \(s^2/2\), otherwise to its lower endpoint. From the endpoints use the reverse probabilities prescribed by detailed balance, putting the remaining mass on holding. In particular the higher endpoint moves to the center with probability \(1/2\).

The within-class level matrix at \(c\) is the **subtransition**
\[
                    Q_c=Q-\sum_{d\sim c}e_{cd}G_{cd}.           \tag{IF2}
\]
It is nonnegative with the same support as \(Q\). Indeed the diagonal subtraction is at most \(9\zeta\), while the smallest diagonal of \(Q\) exceeds \(.23\). Every original off-diagonal that can lose mass is at least \(.0058/128>.000045\), and the total possible off-diagonal subtraction is at most \(7\epsilon\). Every \(G_{cd}\) is supported on \(Q\). The total move on levels, summing over the destination classes, is \(Q\) from each starting class.

Here and below the following form comparison holds both on all levels and after compression to the tail. In the equal-weight class sum, the class-level operator is bounded above by \(I\otimes Q\), or in the tail by \(I\otimes K^{\rm prob}\). Indeed the difference of the quadratic forms is
\[
         \sum_{\{c,d\}} e_{cd}
                \langle x_c-x_d,G_{cd}(x_c-x_d)\rangle_\rho .
                                                               \tag{IF3}
\]
The common factor \(1/18\) can be omitted. On the special edges \(B-V_j\) the terms are bounded below by \(-\epsilon\|x_B-x_{V_j}\|^2\), since each index kernel is a contraction. The identity-index edges of the star compensate all of these, since
\[
   \sum_{j=1}^7\|x_B-x_{V_j}\|^2
          \le14\|x_B-x_A\|^2+2\sum_{j=1}^7\|x_{V_j}-x_A\|^2
\]
and \(\zeta>14\epsilon\). Private edges make a nonnegative contribution. The same argument applies to compressed kernels by extending the vectors by zero off the tail.

## 3. Internal signs and the actual measured step

At each class and tail level put eight states \(x=(x_1,x_2,x_3)\) of signs, with uniform conditional law. At each class and boundary level put 24 states \((J,v,w,\sigma)\) with \(J=\{j,k\}\subset\{1,2,3\}\), \(j<k\), and three signs \(v,w,\sigma\), again uniformly. Within a given boundary cell, meaning one class and one boundary level, define nine marks supported there. For each \(J\), three of them have values
\[
                   \sqrt3(\sigma,\sigma v,\sigma w)
\]
on their own pair and are zero on the other pairs. Call them \(f_{J0},f_{J1},f_{J2}\) when the cell is understood. Use the 18 class indicators and all \(18\cdot2\cdot9\) marks as the band. Its Hilbert norm and the constant are those of the fixed probability space.

The step \(P\) uses the class and index probabilities above with these additional rules.

* For a tail-to-tail move keep all signs unchanged, except when both the class and level stay the same. In that case flip a uniformly chosen set among \(\varnothing,\{1,3\},\{2,3\}\). In particular no tail move flips just \(\{1,2\}\), and all preserve parity.
* A move from a tail state to a boundary cell chooses \(J\) uniformly, reads \(v=x_j,\ w=x_k\), and chooses \(\sigma\) uniformly. In the reverse direction keep the indicated pair of bits and choose the remaining one uniformly. These are reverse conditional laws for uniform signs. The single exception is the \(Y_1,0\) move of \(F_5\), on which the internal state is chosen uniformly in the destination cell in either direction. This exception erases any sign contribution at the lower endpoint of the first triple.
* Between different boundary cells choose the destination uniformly. Within one boundary cell with total holding probability \(d=Q_c(Y_i,Y_i)\), use the matrix
\[
         c_0\,1_{\{y=y'\}}+
         \frac{d-c_0+(b-c_0)\sum_{J,m} f_{Jm}(y)f_{Jm}(y')}{24},
                      \qquad b=.26,\quad c_0=.235.             \tag{IF4}
\]
Its row sum is \(d\). The bracket is at least \(d-c_0-9(b-c_0)>.03\) because \(d>.499\).

All entries are reversible for the stated masses. Every conditional probability in these rules and the preceding section that is not identically zero has a common positive lower bound, independently of the parameters and the level. In the tail the chart weights use only the fixed ratio \(s^2\) and the within-class entries have the lower bounds following (IF2). Thus the support is fixed. The graph is connected by the class and level links and the strictly positive mixing in a boundary cell. Ordering the two boundary levels followed by the tail gives \(432\) states on each boundary level and \(144\) on each tail level. A move can cross both boundary levels to reach level zero, or at most one tail edge. Listing consecutively at spacing \(\delta\) gives the announced jump cap.

As in [I2](recognition_invisible.md), take the measured step to be
\[
                \widehat P=.6 I+.4P,\qquad
                \widehat\beta=.6+.4\beta=.7 .                  \tag{IF5}
\]
Then \(\widehat P\ge .2 I\) and all positive entries still have a common floor. The full measured data are the stationary positive-gap words on the stated band. The class indicators are invariant as a space, with off-diagonal transition entries \(e_{cd}\) and diagonal given by the remaining row sums. Their entire spectrum for \(P\) is above \(.99\) by the row estimate. All boundary marks have multiplier \(b\) for \(P\), by (IF4) and the mean-zero sign \(\sigma\) in every other conditional arrival. Thus the band matrix is fixed and the claimed threshold is satisfied on it.

An explicit common probability floor for \(\widehat P\) is \(10^{-14}\). The smallest positive chart probability is at least \(s^2/2\) and the smallest class-edge rate is \(\epsilon\). A cross-class conditional sign choice has probability at least \(1/24\) whenever positive, so \(.4\epsilon s^2/48>10^{-14}\) suffices on these edges. The within-class estimates following (IF2) and (IF4) give larger bounds.

## 4. Which spectrum is missing

We use \(P,\beta\) before (IF5). Class-level functions independent of the internal signs form a reducing subspace. Their part orthogonal to the class indicators has strict upper quadratic bound \(\beta\), by (IF3) and the strict inequality on zero-mean vectors for \(Q\) in Section 1. The class indicators already belong to the observed band.

The tail triple \(X_{123}=x_1x_2x_3\), with arbitrary class-level coefficients and zero on the boundary, gives another reducing subspace. Between tail states parity is preserved, and from a boundary cell to a tail level one sign is chosen uniformly. Its operator is precisely the tail compression in (IF3). Thus its upper bound is \(\beta\). If \(\sum h_i^2=\infty\), (IF1) makes it strict on every nonzero vector. If \(\sum h_i^2<\infty\), take the same coefficient \(w_i=h_i/\sqrt{\rho_i}\) in every class. This gives an eigenvector at \(\beta\) by (IF1) and the cancellation of all class differences. The whole triple sector is orthogonal to the unit and invariant under every observed multiplication, since on the tail each band mark is constant within each class. Therefore all propagated words miss this entire sector.

We check the remaining directions by the decomposition into the six proper nonconstant characters on the three bits in the tail and the mean-zero directions in each boundary cell orthogonal to its nine displayed marks. On the latter directions the internal boundary block is \(c_0 I\), since all moves to other boundary cells reset the internal variables. In the tail the conditional flip on the class-level diagonal has multiplier \(1/3\) or \(-1/3\) on each proper nonconstant character. This follows by averaging its signs over the three stated even flips. In counting coordinates, for each such character the diagonal contribution is therefore bounded above by \(\beta/3\), and the within-class neighboring entries have operator norm at most \(2\sup_i a_i\) by the row sum bound. The off-class contribution is bounded by \(9\zeta\), since each compressed index kernel has norm at most one. This totals less than \(.10\).

The tail-boundary coupling in counting coordinates has norm at most \(us<.006\), even before restricting to these directions. In probability coordinates each tail row has at most \(u\) mass on the boundary, and each boundary row has \(us^2\) mass on the tail. Cauchy–Schwarz in the first direction followed by weighted summation and reversibility gives the product bound \(u^2s^2\) for the squared norm. The remaining combined upper bound is thus \(c_0+.006<\beta\). All indicated subspaces are reducing separately where asserted, by reversibility and the conditional rules. This proves the weak cutoff, the full cutoff when the series diverges, and absence of any visible endpoint eigenvector for every parameter, including after (IF5).

## 5. The levels in an arbitrary comparison

Let \(R\) be any competing reversible stochastic step, with bounded marks and the same positive-gap data. Its inverse affine shift need not be stochastic. Use the propagated-word isometry \(U\) from the source reached space. Since \(\widehat P\ge.2 I\), that space is invariant under every observed multiplication. We have
\[
  R U=U\widehat P,\quad R M_{Uf}U=U\widehat P M_f,\quad
        U^* M_{Uf} U=M_f\qquad(f\text{ in the band}).            \tag{IF6}
\]
These follow by Gram matching, with the last equation obtained by moving \(\widehat P\) off a reached test vector in its range.

The class indicators transfer to actual indicators. For clarity, let \(s_i\) denote their images. The \(q_i=R s_i=R s_i^2\) are nonnegative and sum to one by (IF6). For private classes \(i^*,j^*\) of distinct core classes, \(\int q_{i^*}q_{j^*}=0\) by their modeled supports. Hence on the nonzero set of \(s_{i^*}\), one has \(q_j=q_{j^*}=0\), because
\(\int s_{i^*}^2 R q_{j^*}=0\) and \(R q_{j^*}\) is a positive combination of those two functions with both coefficients strictly positive. Thus no other private mark is nonzero there, since otherwise all \(q\)'s would vanish. The equation \(q_{j^*}=0\) then gives \(s_j=0\) for all other core classes. At any core neighbor \(j\) of \(i\), the equality \(q_j=0\) now forces \(s_i=0\), so \(s_{i^*}=1\). Where all private marks vanish, the disjoint nonnegative \(q_{i^*}\) are positive multiples of their respective core marks, which sum to one. This proves the assertion.

By (IF6), multiplication by each class indicator intertwines the isometry exactly. Indeed the compression is the known indicator multiplication and its output has the full squared norm by idempotence. In particular, for distinct adjacent classes \(c,d\), the operator from functions on \(d\) to starts in \(c\) obtained by class-restricting \(R\) and dividing by \(.4 e_{cd}\) is positive and transfers every reached vector exactly. Call this a class transfer. On level functions its source action is \(G_{cd}\). Along the star and private edges the index is unchanged, and within the tail all such transfers preserve the signs as well.

In the source all the boundary level indicators are reached because each is \(1/9\) of the sum of squared marks in its own cell. Their comparison images are nonnegative. Indeed for each such cell the corresponding sum of the propagated actual squares is nonnegative by (IF6). Restricting it to an adjacent class reached by an identity-index edge gives a positive multiple of the image of that boundary indicator in the adjacent class. The identity-index edges connect all classes, proving the assertion in all of them.

We next recover tail level zero. Apply the class transfer from \(V_j\) to starts in \(B\), \(j=1,2\), to the indicator of \(Y_j\) there. The output is a positive multiple of the sum of the indicators of \(Y_j\) and level zero in \(B\). Thus the latter indicator is reached. Its image is nonnegative, since a negative value would require both previously recovered nonnegative orthogonal boundary indicators to be positive there. Transporting along the identity-index edges proves the same assertion in all classes.

Suppose the tail levels through \(i\ge0\) have been reached with nonnegative images. Apply to the level-\(i\) indicator the pair transfer on \(i,i+1\) and separately the triple transfer centered at \(i\), always transferring from the appropriate \(V_j\) to starts in \(B\). The first gives a positive multiple of the sum of levels \(i,i+1\) and the second a positive combination of level \(i+1\) with the lower endpoint \(i-1\), interpreted as \(Y_1\) for the first triple. Thus level \(i+1\) is reached and its image must be nonnegative, since the two respective earlier indicators are nonnegative and orthogonal. Transport along the identity-index edges proves this in every class. All level images are therefore nonnegative, pairwise orthogonal within each class, and sum in \(L^2\) to its indicator. They form genuine partitions of those classes. In the rest of the proof write \(E_{c,i}\) for these level indicators in either model.

## 6. The proper signs are forced on every tail level

For a nonempty proper \(I\subset\{1,2,3\}\), put \(X_{c,i,I}=E_{c,i}\prod_{j\in I}x_j\) in the source. We show that all these vectors are reached. Their images in every comparison are supported on the corresponding actual levels and have absolute value one there. Moreover the pair images are the actual products of the singleton images.

For a pair \(J=\{j,k\}\), \(j<k\), write the symmetric matrix of functions
\[
     M_{c,i,J}=
       \begin{pmatrix}
             E_{c,i}&X_{c,i,j}&X_{c,i,k}\\
             X_{c,i,j}&E_{c,i}&X_{c,i,jk}\\
             X_{c,i,k}&X_{c,i,jk}&E_{c,i}
       \end{pmatrix}.
\]
Use \(U\) entrywise. At level zero take, for each \(\nu=1,2\), the matrix of actual conditional moments
\([R((Uf_{Jm})(Uf_{Jn}))]_{m,n=0}^2\), using the marks on \(Y_\nu\) in \(V_\nu\). Restrict to starts in \(B\) and divide by the class transition probability. By (IF6), these functions are the transferred images of the analogous source expressions. They form a pointwise positive semidefinite matrix. The source formula is
\[
                 \alpha_\nu E_{B,Y_\nu} I_3+
                    \alpha_\nu M_{B,0,J},\qquad
             \alpha_\nu=\rho_{Y_\nu}/(\rho_{Y_\nu}+\rho_0)>0 .
                                                               \tag{IF7}
\]
Indeed the pair averaging kernel has the same probability \(\alpha_\nu\) of ending at \(Y_\nu\) from either level. Starting at \(Y_\nu\) the boundary destination is uniform since the class changes, giving the identity Gram matrix. Starting at zero it reads the indicated bits, with the factor three in the squared marks canceling the probability \(1/3\) of the selected pair. Thus all entries of \(M_{B,0,J}\) are reached. Since \(E_{B,Y_1}\) and \(E_{B,Y_2}\) are disjoint actual indicators, at any point at least one equation (IF7) gives positivity of \(U M_{B,0,J}\) by itself.

For any such positive image matrix, its common diagonal is the actual indicator. Therefore every off-diagonal entry is supported on the corresponding level and has absolute value at most one. Its squared norm is exactly the mass of the level by the isometry, forcing values \(\pm1\) there. A positive semidefinite matrix with diagonal one and every other entry of absolute value one has rank one by equality in Cauchy–Schwarz. This proves the pair product rule. The same conclusions transfer to all classes, since along the identity-index edges the source preserves each tail sign, and applying a positive transition to the entries of a pointwise positive semidefinite matrix preserves positivity.

For the induction step use the pair transfer on \(i,i+1\) and the triple transfer centered at \(i\), as in Section 5, now on the positive image matrices at level \(i\). The pair output at \(B\) is a positive multiple of
\[
                 U M_{B,i,J}+U M_{B,i+1,J}.
\]
In particular the next matrix is reached. The triple output is a positive multiple of \(U M_{B,i+1,J}\) plus a positive multiple of the matrix at the lower endpoint. For \(i=0\) this latter matrix is \(E_{B,Y_1}I_3\) because of the special uniform reset on the \(F_5\) move. For \(i>0\) it is \(U M_{B,i-1,J}\). In both cases the two earlier contributions are supported on disjoint actual levels. Hence the two positive output matrices force \(U M_{B,i+1,J}\) itself to be positive at every point up to null sets. The diagonal and norm argument and transport to the other classes finish the induction.

This proof uses class multiplication exactly via (IF6). It does not require intertwining multiplication by a level indicator, which is generally only a reached vector.

## 7. Forcing the hidden threshold

Suppose \(\sum_i h_i^2<\infty\). Put \(w=h_i/\sqrt{\rho_i}\) at each tail level \(i\), independent of the class and internal signs, and zero on the boundary. The previous sections show that \(w\) is reached with nonnegative image, and each \(w X_I\) for nonempty proper \(I\) is reached with image equal to the actual product of the recovered singleton signs and \(Uw\). Indeed sum the corresponding level vectors with these coefficients, using convergence in \(L^2\). The global singleton \(X_j\) equals its sign on every tail level and zero elsewhere.

Write \(Z=(Uw)(UX_1)(UX_2)(UX_3)\) in the comparison. Then \(\|Z\|=\|w\|\), and \(Z\) is orthogonal to every band vector. For example for any band mark \(f\), (IF6) gives
\[
          \langle Z,Uf\rangle
             =\langle U(wX_{12}),M_{Uf} U X_3\rangle
             =\langle wX_{12},M_f X_3\rangle=0 ,
\]
since the source marks are constant in the bits on each tail level. Integrate the nonnegative product
\[
           w w'(1-X_1X'_1)(1-X_2X'_2)(1+X_3X'_3)
\]
first in the source and then with the recovered functions in the comparison, using the corresponding stationary two-time law and primes for destination variables. These integrals exist by Cauchy–Schwarz. The source integral is zero since a move flipping exactly \(\{1,2\}\) within the tail is forbidden. All terms except the triple product transfer by (IF6) and the level identities, because their two endpoints are reached vectors with the stated pointwise products. The triple term has a positive coefficient. In the source it is \(\widehat\beta\|w\|^2\) by (IF1), (IF3) and (IF5). Consequently
\[
                          \langle Z,RZ\rangle
                                    \ge\widehat\beta\|Z\|^2 .
\]
This rules out the full cutoff, even for a comparison without restrictions on its support, spacings, or sign of its spectrum.

If \(\sum_i h_i^2=\infty\), the source itself gives the desired full realization by Section 4. Thus the exact feasibility set in parameter space is the divergent-sum set. All word values vary continuously in the parameters by continuity of each entry, fixed finite branching and domination by the stationary law and the fixed bounded labels. The divergent-sum set is a dense \(G_\delta\), since any finite prefix can be followed by ones. Its complement is dense by continuation with \(1/2\). In the compact metric space \([1/2,1]^{\{1,2,\ldots\}}\) it cannot be \(F_\sigma\) by the Baire theorem. Taking the inverse image of the feasible subset of the compact data family proves the theorem. \(\square\)

**Initially unbounded marks.** The same negative conclusion holds if a comparison starts with square-integrable labels and absolute integrability of all stated words. Construct the isometry and the propagated multiplication identities on algebraic half-words by the joined positive-gap path formulas. This already gives \(R s_i^2=R s_i\) because the band step is invertible. The private-class proof yields bounded class indicators, so class transfers extend to the full reached space. The propagated identity for a sum of the nine actual squares from any one boundary cell equals \(9R U E_{c,Y_i}\), since the square identity is known in the source and its propagated version follows on algebraic words. The level proof uses only these propagated sums and class transfers. Once \(U E_{c,Y_i}\) is established to be an indicator, the sum is at most 9. Jensen with the nonzero eigenvalue gives boundedness of every boundary mark. The remaining identities now extend by continuity.
