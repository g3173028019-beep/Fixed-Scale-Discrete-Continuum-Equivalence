# Noncompactness entirely outside the reached representation

**Theorem I2.** Fix a 34-dimensional real observed band, a single positive step and cutoff \(\widehat\beta=.624\). There is a continuous compact family of all strictly positive-gap records with the following properties.

1. Every record is given by a reversible chain on a line with the same stationary masses, positions and bounded labels. The minimum separation can be prescribed as any \(\delta>0\) and every jump is at most \(165\delta\). Each step is at least \(.2 I\) in the spectral ordering. Each satisfies the weak upper complementary bound \(\widehat\beta\).
2. The canonical reached representation of **every** record has exactly the specified complete cutoff. The band and its matrix are fixed. The reached space is invariant under all observed multiplications. No common spectral margin below the cutoff is required.
3. The set of records admitting a realization with the full cutoff is **not** \(F_\sigma\), even relative to this compact family. This holds both with the uniform bounds of part 1 and with no geometry or spectral lower bound on the comparison. In the latter case one still requires a reversible stochastic comparison with the same data, band and full cutoff.

Thus even after the visible endpoint has been checked, no countable union of compact closed feasibility criteria suffices in general. This is a stronger obstruction than [the split-root example](recognition.md) and [the finite positive example](recognition_positive.md) separately. It does not give a lower bound of analytic completeness, and it does not settle this complexity problem within the narrower class of smooth heat sources.

See [the independent audit](review_invisible.md) for the unmarked family and an observed endpoint, [IF](recognition_floor.md) for a different construction with a uniform transition floor, and [the rational diagnostics](recognition_invisible_checks.py) for the local finite checks.

Throughout this chapter, decimal constants are exact rationals. A matrix in counting coordinates is obtained from a probability-coordinate matrix by multiplying by the square root of the stationary mass on the left and its reciprocal on the right.

## 1. The index space and its hidden Jacobi operator

Use levels \(i\ge0\), weights \(\rho_0=\rho_1=1\) and
\[
   \sigma_i=10^{-3i},\qquad \rho_i=\rho_{i-1}\sigma_i^2
                    \quad(i\ge2),\qquad \sigma_1=1 .
\]
Divide the weights by their sum for probabilities. The parameters are arbitrary \(r_i\in[1/2,1]\) for \(i\ge2\), with \(r_1=1\). Define
\[
 h_0=h_1=1,\qquad h_i=\prod_{j=2}^i r_j,\qquad
 \beta=.06,\qquad c_1=.02,\quad c_i=.005\sigma_i\quad(i\ge2).
\]
In counting coordinates let \(K\) be the Jacobi matrix with off-diagonal \(K_{i-1,i}=K_{i,i-1}=c_i\) and diagonal
\[
 K_{ii}=\beta-c_i/r_i-c_{i+1}r_{i+1},
\]
omitting the first subtraction at \(i=0\). All entries are nonnegative. For real \(x\in\ell^2\),
\[
 \mathcal E(x)=\langle x,(\beta I-K)x\rangle
         =\sum_{i\ge1}(c_i/r_i)(x_i-r_i x_{i-1})^2 .            \tag{I1}
\]
Expansion on finite sequences and boundedness prove the identity. Consequently \(K\le\beta I\), with an eigenvalue at \(\beta\) precisely when \(\sum_i h_i^2<\infty\), in which case the eigenspace is the span of \(h\).

The probability-coordinate version, denoted \(K^{\rm prob}\), has row sum
\[
 k_i=\beta+c_i(\sigma_i^{-1}-r_i^{-1})
                     +c_{i+1}(\sigma_{i+1}-r_{i+1})              \tag{I2}
\]
with the same omission. Fix \(\epsilon=10^{-10}\), \(p=.075-\epsilon\) and \(R_i=p-k_i\). In particular \(.009<R_i<.016\) for all \(i\). Use an additional reversible matrix \(D^{\rm prob}\) of row sums \(R_i\) with moves only by two levels and two head holding entries. Set \(\alpha_i=\rho_{i+2}/\rho_i\) and
\[
    d_i=R_i-\alpha_i R_{i+2}+\alpha_i\alpha_{i+2}R_{i+4}-\cdots .
\]
These series are uniformly convergent and \(0<d_i<.016\), since \(\alpha_i\le10^{-12}\). From \(i\ge2\) use probability \(d_i\) to \(i-2\), from 0 and 1 use \(d_i\) to the same level, and from all \(i\) use \(\alpha_i d_{i+2}\) to \(i+2\). Detailed balance and the claimed sums follow from \(d_i+\alpha_i d_{i+2}=R_i\). Denote the counting matrix by \(D\). The combined index kernel \(K^{\rm prob}+D^{\rm prob}\) has constant row sum \(p\).

## 2. A second index kernel and a spectral estimate

We also need a stochastic kernel \(Q^{\rm prob}\), reversible for \(\rho\), to connect the levels in the other classes. Use probability \(1/2\) in both directions between 0 and 1. For \(i\ge2\) let
\[
 Q^{\rm prob}(i,i-1)=1-\sigma_{i+1}^2,\qquad
 Q^{\rm prob}(i-1,i)=\sigma_i^2(1-\sigma_{i+1}^2).
\]
Complete the rows by holding. Thus \(Q_{ii}=\sigma_{i+1}^2\sigma_{i+2}^2\) for \(i\ge2\), where \(Q\) denotes the counting matrix. Its off-diagonal at \((i-1,i)\) is \(a_i=\sigma_i(1-\sigma_{i+1}^2)\) for \(i\ge2\).

For any \(x\perp\sqrt\rho\), put
\[
 W_0=.02(x_0^2+x_1^2),\qquad W_1=\sum_{i\ge2}c_i x_i^2,\qquad W=W_0+W_1.
\]
The estimates needed below are
\[
 \boxed{\quad
   \langle x,(\beta I-K-D)x\rangle\ge .49 W,\qquad
              \|Qx\|\le .04\sqrt W .
      \quad}                                                    \tag{I3}
\]
In particular \(\|Q|_{\sqrt\rho^\perp}\|<.006\).

**Proof.** Since \(x_0+x_1=-\sum_{i\ge2}\sqrt{\rho_i}x_i\), Cauchy–Schwarz gives
\[
   (x_0+x_1)^2\le W_1\sum_{i\ge2}\rho_i/c_i\le .000201 W_1 .
\]
Indeed the first summand of the numerical series is \(.0002\), with every subsequent ratio \(\sigma_i\sigma_{i+1}\) from index \(i\) to \(i+1\). For \(i\ge2\) apply \((u-v)^2\ge u^2/2-v^2\) in (I1). Since \(c_{i+1}/c_i=.001\) for \(i\ge2\), this yields
\[
 \mathcal E(x)\ge .02(x_0-x_1)^2+.5 W_1-c_2 x_1^2-.001 W_1
                  \ge 1.99 W_0+.498 W_1 .
\]
The head diagonal of \(D\) contributes at most \(.8W_0\). The other entries at \(i,i-2\) are \(d_i\sigma_i\sigma_{i-1}\). Dividing by the geometric mean of the weights in \(W\) at their endpoints, the first is at most \(.0016\), the next at most \(.000001\), and for \(i\ge4\) the bound is
\[
                3.2\,\sigma_{i-1}\sqrt{\sigma_i/\sigma_{i-2}}.
\]
Thus the absolute off-diagonal form is at most \(.004W\) by the row sum estimate. This proves the first inequality.

Write \(Q\) as the head matrix with both rows \((1/2,1/2)\) in the first two slots, plus the correction \(F\). The head contribution has squared norm at most \(.000101 W_1\). Each row of \(F\) has at most three entries. The off-diagonals at \(i-1,i\), \(i\ge2\), are at most \(\sigma_i\). The diagonal correction at 1 has absolute value at most \(\sigma_2^2\), and the other diagonals from 2 onwards are given above. Hence
\[
 \|Fx\|^2\le3\left[
 \sum_{i\ge2}\sigma_i^2(x_{i-1}^2+x_i^2)
    +\sigma_2^4 x_1^2+\sum_{i\ge2}\sigma_{i+1}^4\sigma_{i+2}^4 x_i^2
 \right]\le .00061 W .
\]
For the last bound the ratio of the coefficient of any \(x_i^2\) for \(i\ge2\) to its weight is at most \(3(1.000002)\sigma_i/.005\), and the ratio at 1 is smaller. The sum of the two norm bounds is below \(.04\sqrt W\). This proves (I3). \(\square\)

## 3. The classes, their marks and their transition graph

Use four principal classes \(S,H,L,T\) and eight auxiliary classes \(A,B,V_0,\ldots,V_5\). Call the twelve classes the core. Attach one private additional class \(i^*\) to each core class \(i\). Every class carries the index distribution proportional to \(\rho\). Its total unnormalized mass is 1 except
\[
                  m_S=25000,\qquad m_L=m_T=67500 .
\]
Normalize by the sum of the 24 class masses.

The elementary moves on classes define a stochastic step \(P\). The six directed probabilities on the original chain of classes are
\[
  S\to H=.00001,\quad H\to S=.25,\quad
  H\to L=q=.675,\quad L\to H=t=.00001,\quad
  L\to T=T\to L=.1 .
\]
Add the undirected edges
\[
       L-A,\quad A-B,\quad A-V_j,\quad B-V_j\ (0\le j\le5),
                           \quad i-i^*\ \text{for every core }i .
\]
Each has conductance \(\epsilon\) in the unnormalized masses, so the directed probability at endpoint \(i\) is \(\epsilon/m_i\). Fill out each class row by holding in the same class. Thus \(H\) holds with probability \(p\). These are class-level probabilities, independent of the index and of every internal sign. On any principal edge and on the private edges use \(Q^{\rm prob}\) for the conditional index update. On \(L-A,A-B,A-V_j\) preserve the index. On \(B-V_j\) use a reversible stochastic kernel \(F_j\) defined below. The same-class index law is \(Q^{\rm prob}\), except for \(H\).

For the auxiliary kernels use the following finite-range choices, all reversible for \(\rho\).

* \(F_0\) swaps levels 0 and 1 and leaves the others fixed.
* \(F_1,F_2\) average over consecutive pairs \((k,k+1)\) according to their two weights, for all even \(k\) and all odd \(k\), respectively. Leave any unpaired level fixed.
* For each of the three residue classes modulo 3, one of \(F_3,F_4,F_5\) uses disjoint triples \((k-1,k,k+1)\) centered at positive \(k\) in that residue class. From \(k\) go to \(k+1\) with probability \(\rho_{k+1}/(2\rho_k)\) and to \(k-1\) with the remaining probability. The endpoints return to the center with the probabilities fixed by reversibility and otherwise hold. Unused levels hold. These probabilities are valid because \(\rho\) is nonincreasing.

Except in \(H,L\) there is one state per class and level, with a single exception at level 0 of \(A\), which is split into two signs of equal mass. Incoming probabilities to this pair are split equally and the two outgoing rows to the exterior coincide. Within the pair replace an unsplit holding probability \(s_0\) by the two-by-two matrix with diagonal \((s_0+b)/2\) and off-diagonal \((s_0-b)/2\), where \(b=.065\). This is allowed since \(s_0=(1-9\epsilon)/2>b\). Its sign, extended by zero elsewhere, is a band mark \(f_*\) of multiplier \(b\).

Class \(H\) has eight equiprobable sign triples \(x=(x_1,x_2,x_3)\) at each level. Class \(L\) has 24 equiprobable states \((J,u,w,\sigma)\) at each level, where \(J=\{j,k\}\subset\{1,2,3\}\), \(j<k\), and \(u,w,\sigma\) are signs. Use the same conditional sign rules as in [the positive finite example](recognition_positive.md). They are given here for completeness.

* Between \(H\) and \(L\), use the specified \(Q^{\rm prob}\) independently of signs. From \(H\) choose \(J\) uniformly and set \(u=x_j,\ w=x_k\), with \(\sigma\) uniform. In reverse, keep the specified sign pair and choose the remaining sign uniformly. All other inter-class moves choose any destination signs uniformly.
* On \(L\) use the nine marks \(f_{Jm}\) for \(m=0,1,2\), taking respective values \(\sqrt3\,(\sigma,\sigma u,\sigma w)\) on their own pair and zero elsewhere. For a within-\(L\) move the internal matrix, to be multiplied by \(Q^{\rm prob}\) on levels, is
\[
    c\,1_{\{y=y'\}}+
       \frac{d-c+(b-c)\sum_{J,m} f_{Jm}(y)f_{Jm}(y')}{24},
       \qquad c=.005,\quad d=.89999-2\epsilon/67500 .
\]
Its row sum is \(d\), and the bracket is at least \(d-c-9(b-c)>0\).
* Within \(H\), the unconditional level move is \(K^{\rm prob}+D^{\rm prob}\). For the first summand flip a uniformly chosen set among \(\varnothing,\{1,3\},\{2,3\}\). For the second summand, half the time use the same choice and half the time choose uniformly among the four odd sets. In particular the move flipping just \(\{1,2\}\) never occurs.

These rules give detailed balance by the class masses, the common reversible index law for each edge, and the symmetric sign kernels or paired conditional laws. They make \(P\) stochastic. There are 54 states at each level except 55 at level zero, and no move changes level by more than two. Listing by level gives the claimed line placement.

Finally take the actual measured step and threshold to be
\[
                  \widehat P=.6 I+.4 P,\qquad
                  \widehat\beta=.6+.4\beta=.624 .              \tag{I4}
\]
This fixed choice makes the step positive definite on the full space and avoids any injectivity hypothesis on a comparison. Use the 24 class indicators, nine leaf signs and \(f_*\) as the band, with all positive-gap words in these marks. This is a fixed 34-dimensional Hilbert space after using its known inner product. The band action is independent of the parameters. All band functions are constant throughout \(H\).

## 4. The complementary spectrum

We check the spectrum before (I4), where the threshold is \(\beta\). The class indicators span an invariant subspace. In normalized class coordinates \(S,H,L,T\) have the diagonal entries from the four-class matrix of [P2](recognition_positive.md), decreased by at most \(2\epsilon\). The old normalized off-diagonals are \(\sqrt{.25\cdot .00001},\sqrt{qt},.1\). Every new normalized edge is at most \(\epsilon\), with fewer than ten at any vertex. Thus every diagonal minus the absolute off-diagonal row sum exceeds \(.07\). The nine leaf signs and the root sign are eigenfunctions with multiplier \(b>\beta\).

For the sign-varying spaces write \(X_I=\prod_{i\in I}x_i\) on \(H\), extended by zero, and use arbitrary functions of the level as coefficients. Likewise on \(L\) use the monomial \(U_{JI}\) in \(u,w\) corresponding to nonempty \(I\subseteq J\), restricted to its pair. The following decomposition is orthogonal in the sign variables.

* The triple \(X_{123}\) with level coefficients is a reducing subspace on which the step is \(K\) in counting coordinates. The \(D\)-part averages the parity sign to zero and the moves to \(L\) lose one sign. The whole subspace is orthogonal to the unit and invariant under every observed multiplication.
* For a nonempty proper \(I\) the uniform average of its character over the three allowed even moves is \(1/3\) or \(-1/3\). Over the four odd sets its average is zero. Hence its within-\(H\) operator has norm at most \(p/3\) by entrywise domination by the reversible matrix of row sums \(p/3\). It couples to at most two \(U_{JI}\), each with level matrix \(\sqrt{qt/3}\,Q=.0015 Q\) in normalized coordinates. This follows from the conditional probabilities \(q/3,t\) in the two directions. Each \(U_{JI}\) has internal matrix \(cQ\). Thus these blocks have norm at most \(p/3+.003<\beta\).
* The nine leaf sign directions with level coefficients orthogonal to the constant have matrix \(bQ|_{\sqrt\rho^\perp}\). All remaining mean-zero leaf directions orthogonal to those signs and the nine \(U_{JI}\) have matrix \(cQ\), since they average to zero on return to \(H\). The split root has only its one extra sign.

It remains to control the fluctuations of class functions with the level, orthogonal to all class constants. Each class coefficient is now orthogonal to \(\sqrt\rho\). Write \(x\) for its \(H\) component and \(y\) for the others together, using counting coordinates and normalized class weights. The \(H\)-diagonal block is \(K+D\), and the coupling from \(x\) to the other components has norm at most \(\|Qx\|\), since all these edges use \(Q\) and the normalized class matrix is a contraction. The other diagonal block has norm below \(.007\). Indeed terms using \(Q\) have norm below \(.006\) on mean-zero coefficients by (I3), with the class coefficient matrix a principal submatrix of the class contraction with some nonnegative edges removed. Entrywise domination bounds its norm by one. The exceptional identity and \(F_j\) edges have block norm at most \(10\epsilon\) by their row sums. Thus
\[
 \begin{split}
  \langle(x,y),(\beta I-P)(x,y)\rangle
   &\ge .49 W(x)+(.06-.007)\|y\|^2-.08\sqrt{W(x)}\,\|y\|\\
   &\ge .29 W(x)+.045\|y\|^2 .
 \end{split}
\]
This is strictly positive for every nonzero vector, even though \(W\) has no uniform lower bound on the unit sphere. The triple sector is therefore the only possible source of a complementary endpoint eigenvector. The weak bound holds for all parameters, and the full cutoff holds for the defining source exactly when \(\sum_i h_i^2=\infty\).

Because the triple sector is invisible to all words, every reached representation has the correct cutoff. More explicitly the reached subspace generated from the unit by \(\widehat P M_f\) reduces \(\widehat P\). Since \(\widehat P\ge .2I\), it is also invariant under every \(M_f\) for a band mark. The band belongs to the reached space. The upper bound off the band is strict on each nonzero vector orthogonal to the triple sector. This proves the claimed canonical test, even when the source has an extra eigenvector at the threshold.

## 5. Every comparison must recover the classes and the levels on \(L\)

Let \(R\) be the reversible stochastic step of any comparison for the data, with no assumption that \(R\) is obtained by the affine shift (I4). Write \(\mathcal H\) for the source reached subspace and \(J_0\) for the isometry from \(\mathcal H\) to the comparison obtained by matching propagated words. The Gram entries use only strictly positive waits. For all \(a,k\in\mathcal H\) and band functions \(f\) we have
\[
   R J_0=J_0\widehat P,\qquad
   R M_{J_0 f}J_0=J_0\widehat P M_f,\qquad
   \langle J_0a,M_{J_0f}J_0k\rangle=\langle a,M_f k\rangle .
                                                               \tag{I5}
\]
The last identity follows by writing \(a=\widehat P a'\) inside the source reached space and moving the self-adjoint step. The comparison marks are bounded as in [the recognition problem](recognition.md). We identify each recovered vector with its image where the meaning is unambiguous.

**Private classes force the actual partition.** For each class mark \(s_i\) put \(q_i=R s_i=R s_i^2\) in the comparison, using (I5) and the original indicator identity. These functions are nonnegative and sum to one. The \(s_i\) likewise sum to one. For distinct core classes \(i,j\), \(q_{i^*}\) and \(q_{j^*}\) have zero inner product because their modeled two-class supports are disjoint. Hence they have disjoint nonzero sets. On the nonzero set of \(s_{i^*}\), the relation
\[
                         \int s_{i^*}^2 R q_{j^*}=0
\]
forces \(q_j=q_{j^*}=0\), since \(R q_{j^*}\) is a strictly positive linear combination of these two functions by the class matrix. Thus two private marks cannot both be nonzero there, as otherwise all \(q\)'s would vanish. On this set every \(s_j\) with \(j\ne i\) among core classes vanishes, because \(q_{j^*}=0\) is a positive linear combination of \(s_j,s_{j^*}\) and \(s_{j^*}=0\). Any core neighbor \(j\) of \(i\) then has \(q_j\) equal to a positive multiple of \(s_i\), so \(s_i=0\). Each core vertex has such a neighbor. We conclude \(s_{i^*}=1\). Where all private marks vanish, the \(q_{i^*}\) are positive multiples of the corresponding core marks \(s_i\). Their disjointness and \(\sum_i s_i=1\) finish the partition proof.

For any class indicator \(s_i\) and \(k\in\mathcal H\) we now have
\[
                        M_{J_0s_i}J_0 k=J_0 M_{s_i}k .           \tag{I6}
\]
Indeed the orthogonal projection of the left side onto the image is the right side by (I5), and their squared norms are equal by (I5) applied to the indicator. In particular every class restriction of a reached vector transfers exactly.

**Transfer between classes.** For distinct adjacent classes \(i,j\), restrict the step from functions on \(j\) to starts in \(i\), dividing by the positive class transition probability of \(\widehat P\) from \(i\) to \(j\). This is an order-preserving operation in the comparison, and it transfers exactly on reached vectors by (I5)–(I6). On level functions it is just the corresponding conditional index kernel in the source. Using consecutive transfers on \(A,B,V_j,A\) in that order realizes \(F_j\) on functions of the level in \(A\), preserving nonnegativity in every comparison. Here the first and last links preserve the index, and the middle kernel is reversible for the common weights.

In class \(A\) let \(E_i\) denote its level-\(i\) indicator. The vector \(E_0=f_*^2\) is reached by invariance under the observed multiplications. Its image need not be assumed to equal the actual square. Instead restrict \(R(J_0f_*)^2=J_0\widehat P f_*^2\) to \(B\). This gives a positive multiple of the level-zero indicator there and forces its image nonnegative. Transferring back to \(A\) gives \(J_0E_0\ge0\). The swap \(F_0\) does the same for \(E_1\).

Inductively suppose \(E_0,\dots,E_k\) are reached and have nonnegative images, with \(k\ge1\). For the pair operator covering \(k,k+1\), its value on \(E_k\) is a positive multiple of \(E_k+E_{k+1}\). This shows \(E_{k+1}\) is reached. The triple operator centered at \(k\) has value on \(E_k\) equal to a positive multiple of \(E_{k-1}\) plus \(\tfrac12 E_{k+1}\). Both images of these operators are nonnegative on this input. A negative value of \(J_0E_{k+1}\) would require positive values of both \(J_0E_k\) and \(J_0E_{k-1}\) there, impossible by their orthogonality. Thus every \(J_0E_i\) is nonnegative. They are pairwise orthogonal and their sum converges in \(L^2\) to the class indicator, so they are the indicators of a genuine partition of \(A\). Transferring by the identity-index link from \(A\) to \(L\) gives the same conclusion for the indicators in \(L\). In particular any nonnegative finitely supported level function in \(L\) is reached and has a nonnegative image.

## 6. Nonnegative transfer of a possible threshold eigenfunction

For \(J=\{j,k\}\), \(j<k\), the recovered conditional Gram matrix of \(f_{J0},f_{J1},f_{J2}\) at starts in \(H\) is
\[
     [R(f_{Jm}f_{Jn})]_{m,n=0}^2
         =.4q
         \begin{pmatrix}
           1 & X_j & X_k\\
           X_j & 1 & X_{jk}\\
           X_k & X_{jk} & 1
         \end{pmatrix}.                                        \tag{I7}
\]
Indeed the modeled restrictions give these vectors directly. They are reached and transfer by (I5)–(I6). In particular the six nonempty proper characters are all reached, regardless of the level. The left side is positive semidefinite pointwise by positivity of the conditional law. Each off-diagonal factor on the right therefore has absolute value at most one on \(H\). Its squared norm is the full mass of \(H\), so its absolute value is one there. Equality in Cauchy–Schwarz gives \(X_{jk}=X_jX_k\). Moreover for each start in \(H\), up to null sets, the three actual label values at a destination satisfy
\[
           f_{J1}'=X_j f_{J0}',\qquad f_{J2}'=X_k f_{J0}'         \tag{I8}
\]
almost surely under the transition, with unprimed values at the start. This follows by taking the conditional mean of each squared difference.

Let \(a\ge0\) be any finitely supported function of the level, placed on \(L\). Put \(w=Q^{\rm prob}a\), placed on \(H\). Then \(w\) is reached and its image is nonnegative, by the transfer between \(L\) and \(H\). In addition,
\[
                J_0(w X_I)=(J_0w)(J_0X_I)
                       \qquad (1\le |I|\le2).                  \tag{I9}
\]
For a singleton \(j\) choose any pair containing it, and let \(m\) be its coordinate in the pair. Take the actual destination vector \(J_0(a f_{J0})\), which is reached by multiplication invariance. Multiply it by the actual \(f_{Jm}\) and apply \(R\), restricting to \(H\). By (I5)–(I6) the result is \(.4q\,J_0(w X_j)\). By (I8) the result is \(J_0X_j\) times the analogous expression with \(f_{J0}\), which is \(.4q\, J_0 w\). This proves the singleton identity. For the pair \(j,k\) use the destination vector \(J_0(a f_{J1})\) and multiply by \(f_{J2}\). Equation (I8) extracts \(X_k\), and (I5)–(I6) give the remaining expression \(.4q\,J_0(wX_j)\) from the source product \(a f_{J0}f_{J1}\). This argument does not assume that arbitrary reached products transfer pointwise.

Now suppose \(\sum_i h_i^2<\infty\). The level function \(w_i=h_i/\sqrt{\rho_i}\) on \(H\) is square integrable. We claim it is an \(L^2\) limit of functions \(Q^{\rm prob}a\) with \(a\) finite and nonnegative as above. In counting coordinates solve \(Qv=h\) by a positive formal recursion. Take \(v_0=2,\ v_1=v_2=0\), satisfying the first two equations since \(h_0=h_1=1\). For \(i\ge2\) put
\[
                 v_{i+1}=
             \frac{h_i-a_i v_{i-1}-Q_{ii}v_i}{a_{i+1}} .
\]
Induction gives \(0\le v_{i+1}\le h_i/a_{i+1}\). At \(i=2\) this is immediate. For \(i\ge3\) the preceding bounds and
\[
         a_i/a_{i-1}\le.002,\quad Q_{ii}/a_i\le.001,\quad
         h_{i-2}\le 4h_i,\quad h_{i-1}\le 2h_i
\]
show that the two subtractions together are at most \(.01 h_i\). No square summability of \(v\) is required. Applying \(Q\) to its increasing finite truncations gives nonnegative vectors increasing pointwise to \(h\), hence converging in \(\ell^2\) by domination. Dividing the input truncations by \(\sqrt\rho\) proves the claim in probability coordinates. Consequently \(w\) is reached with nonnegative image, and (I9) holds for this \(w\) by continuity, since every sign has absolute value at most one on the comparison as well.

## 7. The endpoint is forced, and the data set is not \(F_\sigma\)

In the comparison form \(Z=wX_1X_2X_3\), now dropping the isometry from the notation. This function has norm \(\|w\|>0\) and is orthogonal to the band. Indeed \(\langle wX_{12},X_3\rangle=0\) by (I9) and the isometry, and the band is constant throughout \(H\). Integrate the nonnegative expression
\[
   w w'(1-X_1X'_1)(1-X_2X'_2)(1+X_3X'_3)
\]
against the stationary two-time law of \(R\). The integral is finite by Cauchy–Schwarz. In the source the corresponding integral vanishes because the only contributing flip would be exactly \(\{1,2\}\) within \(H\), still forbidden after (I4). Every term of the expansion except the triple term agrees with its modeled value by (I5) and (I9), including the term \(\langle w,Rw\rangle\). The triple term has a plus sign, and in the source it equals \(\widehat\beta\|w\|^2\) by (I1) and (I4). Thus in the comparison
\[
                    \langle Z,RZ\rangle\ge\widehat\beta\|Z\|^2 .
\]
This excludes a complete cutoff. With the weak upper bound it forces an extra eigenvector at the endpoint. The proof uses only the measured step \(R\). No stochastic inverse of (I4) is required on a competitor.

For \(\sum_i h_i^2=\infty\) the model of Sections 1–4 itself has the complete cutoff. This proves the exact equivalence
\[
         \boxed{\quad\text{full realization exists}
                         \quad\Longleftrightarrow\quad
                         \sum_{i\ge0}h_i^2=\infty .\quad}
\]
All measured records depend continuously on the compact parameter space \([1/2,1]^{\{2,3,\ldots\}}\). The local rows are continuous by (I2) and uniform convergence of the series for \(d_i\). For each fixed start only finitely many paths of any fixed length enter a word. The probabilities and common bounded marks give domination in the stationary average. The divergent-sum set is a dense \(G_\delta\), since finite partial sums are continuous and any finite prefix can be followed by an all-one tail. Its complement is dense by using a tail equal to \(1/2\). A dense \(G_\delta\) with dense complement in this compact metric space cannot be \(F_\sigma\), by the Baire theorem. The inverse image of the admissible records is precisely this set. This proves all assertions. \(\square\)

## 8. Exact size of the missing sector and comparison bounds

In this example the source reached space is exactly the orthogonal complement of the triple sector. Indeed \(Q\) has dense range in counting coordinates. To check injectivity, suppose \(Qx=0\). For \(i\ge2\) the equation at \(i\) gives
\[
       |x_{i-1}|\le (a_{i+1}/a_i)|x_{i+1}|+(Q_{ii}/a_i)|x_i|
                 \le .003\sup_{j\ge1}|x_j| .
\]
The supremum is finite for an \(\ell^2\) vector, so all components beyond the zeroth vanish, and then \(x_0=0\) by the first equation. Self-adjointness gives dense range. All level functions on \(A,L\) were reached in Section 5. Equations (I6) and the conditional transfer across an edge carrying \(Q^{\rm prob}\) give all level functions on adjacent classes by density, and an identity-index edge transfers them directly. These edges connect all classes. The nine observed leaf labels separate the 24 states within each level on \(L\), and the extra sign resolves the split point on \(A\). Thus multiplication invariance gives the full spaces there. On \(H\), Section 6 and density of the range of \(Q\) give every proper character with arbitrary level coefficient. This leaves exactly the triple sector. In particular the reached complementary spectrum does approach the cutoff: centered vectors supported mostly at a single remote level of \(H\) have Rayleigh quotients tending to \(\widehat\beta\) by the diagonal of \(K+D\).

The obstruction also allows initially unbounded square-integrable comparison marks if every recorded product is absolutely integrable. To see this, first construct the word isometry on algebraic half-words by the joined path formula, which is justified by absolute integrability. For (I5) the identity involving multiplication on the right of a step then holds on algebraic words. In particular \(R s_i^2=R s_i\) follows already, since each band vector is a finite linear combination of one-step words by invertibility of the band matrix. The partition proof gives bounded class indicators. Thus (I5) for class multiplications extends by continuity and (I6) follows. The measured identity \(\sum_{J,m}R f_{Jm}^2=9R\chi_L\le9\) gives bounded leaf labels by Jensen and their nonzero eigenvalue. Without using multiplication by \(f_*\) on the completed image, the identity \(R f_*^2=J_0\widehat P E_0\) gives all the nonnegative indicators in Section 5 using the bounded class multiplications. It follows that \(R f_*^2=R J_0 E_0\le1\), so \(f_*\) is bounded by Jensen as well. All remaining arguments therefore apply unaltered.
