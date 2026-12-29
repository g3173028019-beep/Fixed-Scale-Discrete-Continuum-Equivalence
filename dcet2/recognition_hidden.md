# A forced invisible eigenvalue at a complete cutoff

**Theorem H.** Fix the threshold \(\beta=9/100\). There is a continuous one-parameter family of abstract records of all positive-gap words on an eight-dimensional band. Its nonconstant observed multipliers are \(1/2,3/20,1/10\), with multiplicities \(1,2,4\). For every \(7/100\le\theta\le11/100\) the following hold.

1. The canonical reached space has dimension 13. Apart from the observed band its entire spectrum is below \(1/20\) in the ordinary upper ordering, uniformly in \(\theta\).
2. A reversible stochastic realization with the specified complete spectral projection on \([\beta,1]\) exists exactly for \(\theta<\beta\). A line with 16 sites suffices in that case. No realization is possible for \(\theta\ge\beta\), even without a geometric restriction or a common bound on the observed functions.
3. At \(\theta=\beta\) a 16-site model satisfies the weak upper bound \(P|_{V^\perp}\le\beta I\). Every model satisfying that bound and the data has an additional eigenvector at \(\beta\) invisible to all propagated words.

The transition may have negative eigenvalues. This is a theorem on abstract records. No heat source or positive semidefinite step is asserted. It shows why the endpoint condition in [the earlier tests](../equivalence_20261227b/universal_struct.md) cannot be replaced by checking the spectrum on the reached space, even for finite reached dimension. A second obstruction in [the recognition criterion](recognition.md) concerns noncompactness under countable unions.

## 1. The source of the records

Use the constants
\[
 a=3/20,\quad b=1/10,\quad p=3/20,\quad q=7/10,\quad
 t=1/70,\quad d=117/140,\quad \kappa=(p+\theta)/2.
\]
Here \(a+p+q=a+t+d=1\). The letters \(a,d\) are transition parameters in this chapter. Use four classes \(S,H,L,T\) with masses
\[
       (\pi_S,\pi_H,\pi_L,\pi_T)=(3,17,833,147)/1000,
\]
uniform within a class. Put \(C=S\cup H,\ D=L\cup T\). Write \(\chi_A\) for the indicator of \(A\). The four classes are

* two signs in \(S\), and two signs in \(T\),
* four pairs of signs \((x,y)\) in \(H\),
* eight triples \((j,u,\sigma)\) in \(L\), with \(j\in\{1,2\}\) and \(u,\sigma=\pm1\).

On \(L\) let the four functions
\[
 (l_1,l_2,l_3,l_4)=
 \begin{cases}
       \sqrt2\,(\sigma,u\sigma,0,0)&j=1,\\
       \sqrt2\,(0,0,\sigma,u\sigma)&j=2
 \end{cases}
\]
be extended by zero to the other classes. They are orthonormal for the conditional law on \(L\). Define the step \(P_0\) by the following rows.

* From \(S\), stay at the same sign with probability \(a\), and go uniformly to \(H\) with probability \(1-a\). From \(T\) use the same rule with \(L\) in place of \(H\).
* From \(H\), go uniformly to \(S\) with probability \(a\). Go to \(L\) with probability \(q\), choosing \(j\) uniformly, taking \(u=x\) if \(j=1\) and \(u=y\) otherwise, and taking \(\sigma\) uniformly. Within \(H\) flip both signs with probability \(\kappa\), flip only the first with probability \((p-\theta)/4\), and flip only the second with the same probability.
* From \(L\), go uniformly to \(T\) with probability \(a\). Go to \(H\) with probability \(t\), fixing the coordinate selected by \(j\) to \(u\) and choosing the other sign uniformly. For \(v,w\in L\), use
\[
        P_0(v,w)=\tfrac18\left(d+b\sum_{i=1}^4 l_i(v)l_i(w)\right).
\]

The last bracket is at least \(d-4b>0\). All rows sum to one. Detailed balance follows from the equal conditional weights and
\[
  \pi_S(1-a)=\pi_H a,\qquad \pi_H q=\pi_L t,\qquad
               \pi_T(1-a)=\pi_L a.
\]
The signs restricted to \(S,T\), normalized to norm one, give \(s,r\) respectively. Set \(f_i=l_i/\sqrt{\pi_L}\). Use also the function \(g\) with values
\[
             (g_S,g_H,g_L,g_T)=(833,343,-7,-17).
\]
The specified band is the span of \(1,g,s,r,f_1,\ldots,f_4\), normalized when an orthonormal basis is wanted. The multipliers are \(1,1/2,a,a,b,b,b,b\) in this order. The records are all scalars
\[
   \langle 1,M_{v_1}P_0^{k_1} M_{v_2}\cdots P_0^{k_{m-1}}M_{v_m}1\rangle,
             \qquad v_i\in V,\quad k_i\ge1.
\]
Each is continuous in \(\theta\). The specified band need not be the complete cutoff of this defining model.

## 2. The visible subspace

Let \(X,Y\) be \(x,y\) on \(H\) and zero elsewhere. Let \(U,W\) be \(u\) on \(L\) for \(j=1,2\), respectively, and zero elsewhere. The aggregate subspace
\[
     A=\operatorname{span}\{\chi_C,\chi_D,P_0\chi_D\}
\]
has eigenvalues \(1,1/2,-3/14\). Indeed the four-class matrix in the displayed order is
\[
 \begin{pmatrix}
 a&1-a&0&0\\
 a&p&q&0\\
 0&t&d&a\\
 0&0&1-a&a
 \end{pmatrix}.
\]
Its null vector is \((\chi_S+\chi_T)/a-1\), and its range is \(A\). The nonzero eigenvalues follow from the unit, the displayed \(g\) and the trace. The other blocks of the step are the two satellite signs, the four \(f_i\), the pairs \((X,U),(Y,W)\) and two scalar directions. In the first pair
\[
       P_0X=-\kappa X+tU,\qquad P_0U=(q/2)X.
\]
The same formula holds in the second pair. Their positive eigenvalues are less than \(1/20\) since \(\lambda^2+\kappa\lambda-tq/2\) is positive there and the constant term is negative. The selector \(1_{\{j=1\}}-1_{\{j=2\}}\) on \(L\) has eigenvalue zero. The last scalar direction is \(XY\), with eigenvalue \(\theta\).

The reached space is the closed span generated from \(1\) by all \(P_0 M_v,\ v\in V\). It is exactly
\[
 \mathcal H=A\oplus\operatorname{span}\{s,r,f_1,\ldots,f_4,X,Y,U,W\}.
\]
It contains the band by the nonzero multipliers. It contains \(A\) by
\[
   P_0s^2=\tfrac a{\pi_S}\chi_C,\qquad
   P_0r^2=\tfrac a{\pi_T}\chi_D.
\]
It contains the two pairs by
\[
         P_0(f_1 f_2)=\tfrac q{\pi_L} X,\qquad
         P_0(f_3 f_4)=\tfrac q{\pi_L} Y
\]
and the pair equations. The two zero directions are automatically orthogonal to a propagated word. Also \(M_v(XY)\) is proportional to \(XY\) for every \(v\in V\), since each \(v\) is constant on \(H\). This proves the claim and the uniform visible bound. When \(\theta<\beta\) the defining model already has the full cutoff. Its 16 sites can be placed at consecutive multiples of any prescribed positive spacing with jumps bounded by 15 spacings.

## 3. A partition forced in any weak realization

Suppose a reversible probability model \(P\) reproduces the record and the band action, and satisfies \(P|_{V^\perp}\le\beta I\). Full cutoff implies this weak inequality. Write the same letters for the images of reached vectors. This convention is justified by the unique isometry \(J\) obtained by sending a propagated word to its counterpart. Its Gram entries use just the recorded scalars, reversing one word and joining the terminal steps. In particular
\[
  PJ=JP_0,\qquad P M_{Jv}J=J P_0M_v|_{\mathcal H},\qquad
       \langle Jh,M_{Jv}Jk\rangle=\langle h,M_v k\rangle
              \quad(v\in V,\ h,k\in\mathcal H).
\]
For the last identity write \(h=P_0 h'\) inside \(\mathcal H\), using invertibility on that finite subspace, and move the step by self-adjointness. All pointwise assertions below are almost everywhere. They work in particular for positive-mass countable sites.

The images \(\chi_C,\chi_D\) are nonnegative since they are positive multiples of \(Ps^2,Pr^2\). They are orthogonal and sum to one. Hence they are actual indicators of a partition, denoted again by \(C,D\). The sign \(s\) is supported on \(C\), by \((Ps)^2\le Ps^2\) and \(Ps=a s\). Moreover its nonzero set has no transition into \(D\), since by reversibility
\[
                \langle s^2,P\chi_D\rangle=\langle Ps^2,\chi_D\rangle=0.
\]
The corresponding statements hold for \(r,D,C\).

Put \(m_s=\int |s|,\ m_r=\int |r|\), and form the actual function
\[
                  v=|s|/m_s-|r|/m_r.
\]
On the support of \(s\), the three generators of \(A\) have exactly the modeled values at \(S\), and on the support of \(r\) they have the modeled values at \(T\). Hence the orthogonal projection of \(v\) on \(JA\) is the image of the modeled vector
\[
       e=\chi_S/\pi_S-\chi_T/\pi_T
        =\chi_C/\pi_S-\chi_D/\pi_T+
                     (\chi_D-P_0\chi_D)/(\pi_S q)\in A ,
                                                        \tag{H1}
\]
using \(\pi_S q=\pi_T t\). At this point \(\chi_S,\chi_T\) on the right of the first equality are model functions only. Indeed the inner product against any aggregate is its value at \(S\) minus its value at \(T\).

The supports of \(|s|,|r|\) do not communicate in one step. Order positivity therefore gives
\[
       \langle v,Pv\rangle\ge a\|v\|^2,\qquad
       \langle e,P_0e\rangle=a\|e\|^2 .
\]
The second identity uses the original rows on \(S,T\). On \((JA)^\perp\) in the full comparison space the upper spectral bound is \(a\), with equality only in \(\operatorname{span}\{s,r\}\), because \(b,\beta<a\) and the remaining higher band directions lie in \(JA\). The space \(JA\) reduces \(P\). Subtracting the two quadratic forms forces
\[
                         v-Je\in\operatorname{span}\{s,r\}.
\]
Thus \(Je\) vanishes off the two nonzero sets. Call those sets \(S,T\) in the comparison, and let \(H=C\setminus S,\ L=D\setminus T\). By (H1), \(Je\) equals \(1/\pi_S\) on \(S\) and \(-1/\pi_T\) on \(T\). Solving (H1) then recovers exactly
\[
          P\chi_D=(0,q,1-t,1)\quad\text{on }S,H,L,T .
\]
Every aggregate vector has its stated pointwise values on these sets, in particular \(g\). The masses agree because \(Je\) paired against \(\chi_C,\chi_D\) has integrals \(1,-1\), and the two totals already agree.

In the original model \(P_0 e=a\chi_C/\pi_S-a\chi_D/\pi_T\). In the comparison the supports \(S,T\) have no entrance from \(D,C\), respectively, by reversibility. Applying \(P\) to \(Je=\chi_S/\pi_S-\chi_T/\pi_T\) consequently gives
\[
                  P\chi_S=a\chi_C,\qquad P\chi_T=a\chi_D .
\]
The full four-class transition matrix is now forced, including \(P\chi_H=p\) on \(H\). None of the four class indicators had to be supplied as a mark.

## 4. Two binary predictions and their unseen product

The four squares satisfy
\[
             P f_i^2=(P\chi_D-a\chi_D)/\pi_L .
\]
This is a reached identity from the defining model. Its right side vanishes on \(S\). Pairing against \(\chi_S\) and using \(P\chi_S=a\chi_C\) forces every \(f_i\) to vanish on \(C\).

The vector \(X=(\pi_L/q)P(f_1 f_2)\) vanishes on \(S\) by conditional Cauchy–Schwarz. The identity
\[
                        \langle X,gX\rangle=g_H\|X\|^2
\]
is measured by the compression identity above. Since \(g_H>g_L>g_T\), it forces \(X\) to be supported on \(H\). On \(H\) the two conditional squares equal \(q/\pi_L\), giving \(|X|\le1\). Its squared norm is exactly \(\pi_H\), so it takes values \(\pm1\) there. The same proof applies to \(Y\).

By the pair equation \(U=(PX+\kappa X)/t\) vanishes on \(T\), which has no transition to \(H\). Now \(\langle U,gU\rangle=g_L\|U\|^2\) and \(g_L\) is the smallest value off \(T\), so \(U\) is supported on \(L\). Likewise \(W\) is supported on \(L\). We have proved pointwise on \(H\)
\[
                    PX=-\kappa X,\qquad PY=-\kappa Y.
\]
The actual product \(Z=XY\) is supported on \(H\) and has squared norm \(\pi_H\). It is orthogonal to the entire observed band because \(\int XY=0\) by the isometry and every observed function is constant on \(H\).

At a start in \(H\), integrate the nonnegative expression
\((1+X X')(1+Y Y')\) over destinations in \(H\), using primes for destination values. This gives
\[
                       0\le p-2\kappa+ZPZ.
\]
Consequently \(\langle Z,PZ\rangle\ge\theta\|Z\|^2\). For \(\theta>\beta\) this contradicts even the weak bound. At equality \(\theta=\beta\) it forces \(PZ=\beta Z\) by the nonnegative complementary defect. Since the reached space has no eigenvalue \(\beta\), this is an invisible eigenvector and the full cutoff fails. This completes the proof. \(\square\)

The [exact finite calculation](recognition_hidden_checks.py) checks the source decomposition and its rational parameters. The argument for arbitrary completions is the proof in Sections 3 and 4.
