# CC. Linear boundary conditions for two simultaneous heat parameters

## 1. Statement

A problem in applying the [single-clock method FP](../equivalence_20261227b/five_max_plane.md) to several generators is the form of the common boundary equations. Individual paths end with distinct rational functions of their heat multipliers. Operators that were block tridiagonal in a polynomial Krylov basis can become dense there. This chapter replaces two rational endpoint functions by one linear pencil localized on two strips. The second heat parameter is needed even in the boundary term of the first motion. The motions need only commute on the designated subspace.

**Theorem CC.** Let \(X,Y\) be two commuting real symmetric matrices on a finite-dimensional real Hilbert space \(H\), of norm at most \(\exp(-bE)\), with \(b>0\), and let \(L\ge2\) be an integer such that \(\log(2+L)=o(E)\). The constants below are uniform over such a regime at large \(E\). There is a real isometry
\[
      W:H\longrightarrow
        \bigoplus_{0\le i,j\le L}\mathbb R^{h_i h_j}\otimes H,
        \qquad h_0=1,\qquad h_i\le 13 ,
\]
with symmetric matrices \(S_1,S_2\) of norm \(\le e^{-cE}\) and
\[
               S_1 W=W X,\qquad S_2 W=W Y .
\]
Their displacements in the two displayed indices are at most four. More precisely they have the form
\[
                  B_a\otimes I+A_{a1}\otimes X+A_{a2}\otimes Y.
                                                               \tag{CC1}
\]
All coefficients \(A\) have both endpoints in the outer boundary strip \(\max(i,j)\ge L-2\). The coefficients in \(B\) can be taken independent of the two matrices. Except within a fixed distance of the boundary the unscaled motions are the usual one-variable recurrences tensor the identity in the other coordinate. The \((0,0)\) component of \(W\) is a positive contraction \(F\ge(1-e^{-cE})I\).

The other coordinates of \(W\) are evaluations \(p(X,Y)F\). Uniformly in the coordinates, \(p\) has constant term \(O(e^{-cE})\) and the operator norm of its terms of total degree at least \(j\ge1\) is \(\le e^{-cEj}\). These estimates on individual entries hold also after collecting them in a column, with a possibly smaller \(c\). Thus on the orthogonal complement of the span of the translates
\[
         X^a Y^b F z,\qquad a+b<j,\quad z\in Z ,
\]
the orthogonal projections of all coordinate vectors of \(Wz\) have this exponentially small norm, for any fixed family of unit inputs \(Z\).

The theorem addresses a local linear algebra problem. The coefficient matrices on \(H\) in (CC1) can have unbounded bandwidth. A placement using the full tensor grid must control these coefficients on the strips. There is no assumption of sparsity within the \(H\)-blocks in the theorem.

## 2. The exact strip identity

Here is the calculation independently of the choice of recurrences. Let \(D\) be multiplication by a real variable on a line and \(C=-d/dx\), acting on a nested sequence of finite-dimensional smooth-enough function spaces \(V_i\) with
\[
              D V_i,\ C V_i\subseteq V_{i+1},\qquad
              D^*=D,\quad C^*=-C,\quad [D,C]=I .
\]
These identities need only hold as matrix elements on the indicated finite spaces and their first two enlargements. Decompose each \(V_i\) orthogonally into increments. Put \(P=\Pi_{V_L}, Q=\Pi_{V_{L-1}}, C'=Q C Q\) and \(G=[D,C']\). Both \(D\) and \(C\) are tridiagonal in the increments. We have
\[
  G=G^*,\qquad G=PGP,\qquad G|_{V_{L-3}}=I,                     \tag{CC2}
\]
with \(V_i=0\) for negative \(i\). Indeed on \(V_{L-3}\), the expression for \(G\) is \(DC-CD\). This uses both enlargements and is why the outer strip has thickness three.

On \(P\otimes P\) define
\[
 \begin{split}
    A&=P\otimes P-Q\otimes G,\qquad B=[D,Q]\otimes C',\\
    H_1&=QD\otimes G-[D,Q]\otimes C'D .
 \end{split}                                                     \tag{CC3}
\]
Multiplication on the right by \(P\otimes P\) has no effect in (CC3). The same holds on the left. For the second term of \(H_1\), both \(C'D\) and \([D,Q]\) annihilate components beyond \(P\). The matrices \(A,B\) are symmetric. Also
\[
 H_1-H_1^*=-[D,Q]\otimes G+[D,Q]\otimes(DC'-C'D)=0.
\]
The two skew factors in \(B\) are essential. By (CC2), \(A,B\) are supported on the outermost three strips. Let \(u(x)\) denote evaluation on an orthonormal basis of \(V_L\) chosen by increments. Then
\[
    \big(H_1+x A+y B\big)\big(u(x)\otimes u(y)\big)
                            =x\, u(x)\otimes u(y).                \tag{CC4}
\]
In fact \(Q D u(x)=x Q u(x)\) and \(C'Du(y)=y C'u(y)\) by the degree bound and symmetry of \(D\). The contribution \(xQ\otimes G\) cancels the missing term of \(xA\), and the remaining contribution cancels \(yB\). Exchange the two coordinate directions and variables to obtain \(H_2\) and the second pencil. This proves the identity for every real parameter in the evaluation domain with no diagonalization of the target heat family. The joint spectral theorem for two commuting matrices gives the desired operator-valued identity.



## 3. A common basis with a prescribed dominant terminal

A Hermite basis already gives the strip identity, but its evaluations at zero do not give a uniformly dominant first coordinate as \(L\) grows. We construct a different basis in \(L^2[-1,1]\) with Lebesgue measure. Put
\[
             \delta=e^{-bE/64},\quad \eta=e^{-bE/2},\quad M=4L+20 .
\]
Take an even function \(u_0\), constant one on \([-\delta,\delta]\), constant \(\delta\) on \([\delta+\delta^3,1/2]\), and zero at 1, interpolating monotonically on each intervening interval \([a,b']\) by a derivative proportional to \(((x-a)(b'-x))^M\). Use even reflection on the negative half. Normalize \(u_0\) by dividing by its \(L^2\) norm. Denote its new central value by \(c_0\asymp\delta^{-1/2}\). Its mass in squared norm off the central interval is \(O(\delta)\).

Take \(V_0=\mathbb R u_0\). For \(j\ge1\) through \(L+2\), set \(V_j\) equal to the sum of the following spaces.

1. \(u_0\) times all polynomials through degree \(j\).
2. For each of the four interpolation intervals \(I=[a,b']\), the zero extension of
\[
              ((x-a)(b'-x))^{M-j+1}\mathbb R[x]_{\le3(j-1)} .
\]

The spaces are nested. Each summand of the second kind gains at most three dimensions per step, and the first gains one. Thus \(h_j\le13\). Multiplication by \(x\) and differentiation take these spaces to the next spaces. For the second kind of summand, reducing the exponent by one costs polynomial degree three under multiplication and at most one under differentiation. For the first kind the term with derivative on \(u_0\) is included since at step \(j+1\) the additional factor has degree \(2j\), plus at most \(j\) from the polynomial. There are no endpoint distributions. The functions vanish at the outer endpoints of the domain, so the commutator identities of Section 2 hold by ordinary integration by parts.

The bound \(\|D\|\le1\) is immediate. Every member is piecewise polynomial through degree \(O(L)\), on intervals of length at least \(\delta^3\). Consequently \(\|C'\|\le C_1(1+L)^3\delta^{-3}\). Indeed on each interval the \(L^\infty\) norm is at most \(C(1+L)\) times the root mean square norm, by expansion in normalized Legendre polynomials and Cauchy–Schwarz. Apply the polynomial Markov inequality to the derivative and sum squared norms over the intervals.

Let \(v\) be any unit vector of \(V_L\) perpendicular to \(u_0\). On the central interval and the two broad plateaus it is \(u_0 p\) for a single polynomial \(p\) of degree at most \(L\). Thus the maximum of \(|p|\) on the broad plateaus is \(O((1+L)\delta^{-1/2})\). In fact this bound holds on the full interval \([-1/2,1/2]\). The gap has length \(O(\delta)\) and the Markov derivative bound on this full interval shows that the omitted values are at most the plateau maximum plus \(O(\delta L^2)\) times the full maximum. For large \(E\) the latter term can be absorbed. Applying the Markov bound repeatedly gives
\[
            |[x^k]p|\le C(1+L)\delta^{-1/2}
                                (C(1+L)^2)^k\qquad(k\ge1).
\]
On the central interval \(|p(x)-p(0)|\le C(1+L)^3\sqrt{\delta}\). The integral of \(u_0v\) off that interval is \(O(\sqrt\delta)\) by Cauchy–Schwarz. Orthogonality therefore gives \(|p(0)|\le C(1+L)^3\sqrt{\delta}\). This proves the desired evaluation estimates in each variable when evaluated at \(X/\eta,Y/\eta\), whose norms are at most \(e^{-bE/2}\). Products of two such polynomial ratios, including the constant ratio one, give the claimed bivariate bounds after summing a geometric series. The number of coordinates is \(O((1+L)^2)=e^{o(E)}\).

## 4. Completion of the common dilation

Write \(P_\alpha(X,Y)\) for the polynomial evaluations just constructed, divided by \(c_0^2\) in the sense that each factor is the ratio of its basis evaluation to \(c_0\). On the central interval the ratios are exactly the polynomials used above. In particular \(P_{00}=I\). Put
\[
             F=\left(\sum_\alpha P_\alpha(X,Y)^2\right)^{-1/2},
       \qquad (Wv)_\alpha=P_\alpha(X,Y) Fv .
\]
By commutation all evaluations are symmetric. The identity coordinate and the estimates of Section 3 give \(I\ge F\ge(1-e^{-cE})I\) for some \(c>0\). This is an isometry. Use (CC4) at \(X/\eta,Y/\eta\) on their common eigenbasis and scale the pencils by \(\eta\), giving
\[
            S_1=\eta H_1\otimes I+A\otimes X+B\otimes Y
\]
and its exchanged companion. The norms are bounded by
\[
          C(1+L)^3\delta^{-3}(\eta+e^{-bE})\le e^{-c'E}.
\]
The coefficient support follows from (CC2)–(CC3) and block tridiagonality. This proves CC. \(\square\)

The basis and the scalar matrices on all inner rows can be fixed once for every \(L\) up to any given maximal length with subexponential size. Use that maximal length in \(M\). Even though the unreduced norm estimates cost \(\delta^{-3}\), they allow a common positive exponential margin after rescaling. If polynomial costs are preferred on the matrix scale, one may replace \(\delta\) by an inverse polynomial in \(L\) to obtain only inverse-polynomial terminal loss, at arbitrarily high prescribed power.

## 5. Boundary rank and the second parameter

For comparison suppose a symmetric family over scalar \(x,y\) has form \(S_0+xA\), and vectors \(v(x,y)\) are eigenvectors at \(x\). Then for \(x\ne x'\),
\[
                  \langle v(x',y'),(I-A)v(x,y)\rangle=0 .
\]
If the vectors vary continuously over an open set, the same holds at equal parameters by passage to the limit. Thus \(A\) must have rank at least the dimension of the span of these vectors. For instance a tensor basis of independent scalar polynomials on the open evaluation interval, count \((L+1)^2\), cannot use a single \(x\)-coefficient supported on strips of bounded thickness. The other parameter in (CC3) is precisely what permits rank \(O(L)\) for each coefficient in that case. This argument is about an open family, without a lower-bound conclusion for a given finite set of spectral values.

For two heat generators, one may use the pencil on each energy block in an orthonormal basis adapted to the true joint Krylov spaces of the finite prescribed vectors. Polynomial degree one moves the joint filtration by one, so the formerly rational end actions now have only nearest-neighbor couplings in this filtration. The blocks can still have growing width and the terminal equation for the fifth moment is separate. CC alone does not show that any given three-coordinate geometry supports the comparison.
