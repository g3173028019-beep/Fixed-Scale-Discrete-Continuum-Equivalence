# NL. Linear transport without any reference mass ratios

## 1. A local modification of a signed flow

The critical target is the integral three-dimensional Heisenberg group times a line. Its homogeneous growth degree is five and its Hirsch length four. We seek an exact realization of **all** stationary words at a single positive step for a complete flat torus band of visible rank four. More generally use the graph-carrier convention of [NI](../dcet21/nil_incidence.md) and the time regimes of [NQ](../dcet21/nil_quotient.md). We give an equivalence with **linear** local inequalities after specifying the pattern of active labels. There is no hidden spectral condition and no lower bound on nonzero coefficients.

For any two countable sets \(I,J\) take positive probability masses \(a_i,b_j\), respectively, and a signed matrix \(T=(t_{ij})\) with row sums \(a_i\) and column sums \(b_j\). Use the graph of its nonzero entries between disjoint copies of the sets. Assume its degree is at most \(\Delta\), and suppose
\[
                    |t_{ij}|\le A\sqrt{a_i b_j}
                                      \qquad(A\ge1).
\]
The total absolute sum is finite by Cauchy–Schwarz and the degree bound. The next lemma changes individual transfers while keeping the margins and a uniform jump bound.

**Lemma NL1.** There is a signed matrix \(T'\) with the same margins, supported within graph distance three, and
\[
                   |t'_{ij}|\le (2\Delta^2+\Delta^3) A^2
                                            \min(a_i,b_j).       \tag{NL1}
\]
The exponent two is optimal for any fixed jump radius at least three. The conversion is separate on each given pair and no consistency around loops is needed. It differs from [N22](nil_transport.md), where removing signs altogether costs a radius of order \(A\).

**Proof.** At \(i\) choose a neighbor \(p(i)\) having maximum \(b\), and at \(j\) choose a neighbor \(q(j)\) having maximum \(a\). There are no isolated vertices. The row and column sums imply
\[
                 b_{p(i)}\ge a_i/(A\Delta)^2,\qquad
                 a_{q(j)}\ge b_j/(A\Delta)^2 .
\]
For every nonzero edge \((i,j)\), we also have \(b_{p(i)}\ge b_j\), \(a_{q(j)}\ge a_i\). Taking geometric means proves
\[
              \min(b_{p(i)},a_{q(j)})\ge \sqrt{a_i b_j}/(A\Delta).
\]
Write \([i,j]\) for the elementary matrix on that pair. Set
\[
  T'=\sum_i a_i[i,p(i)]+\sum_j b_j[q(j),j]
                     -\sum_{i,j}t_{ij}[q(j),p(i)] .             \tag{NL2}
\]
Summing over a row cancels the second and third contributions by the original column equations, and summing over a column cancels the first and third. Every new edge has a path of length at most three through its old endpoints. At a given entry the first two terms are bounded separately by \((A\Delta)^2\) times the smaller margin. In the last term there are at most \(\Delta^2\) source edges, each bounded by \(A^2\Delta\) times that minimum. This proves (NL1).

The example in Section 2 below verifies the sharpness for fixed jump radius. Without a jump bound the product coupling always works. \(\square\)



## 2. Sharpness at a fixed radius

Fix a positive integer \(D\). Take a path of alternating row and column vertices \(i_1,j_1,i_2,j_2,\ldots,i_{2m},j_{2m}\) with \(m>D+1\). For \(1\le l\le m\), prescribe the row and column masses at \(i_l,j_l\) to be \(1,\eta\), with \(0<\eta<1\). For \(m<l\le2m\) prescribe \(\eta,1\). Normalize both lists by \(m(1+\eta)\). Put signed entries along the edges solving the alternating row and column equations from the left end. At each edge its size is the absolute difference of the total row and column masses in the prefix on its left, hence at most one. Since every edge has an incident pre-normalization mass 1, the square-root estimate holds with \(A=2m/\sqrt\eta\).

Every new signed transfer at propagation \(\le D\) must send the whole first row to at most \(D+1\) possible columns, all with pre-normalization mass \(\eta\). Some entry is at least the initial row mass divided by \(D+1\) in absolute size. Its ratio to the smaller of the margins is at least \(1/((D+1)\eta)=A^2/(4m^2(D+1))\). This proves the assertion.

## 3. A linear feasibility problem for the exact support class

Take \(Y=\mathbb H_3(\mathbb Z)\times\mathbb Z^{d-3}\) with the fixed coordinate word metric. The argument applies to any connected bounded-degree target in the time and visible-rank regimes of NQ. On the critical group a single prescribed positive time suffices. We ask whether there exists a common comparison with support quasi-isometric to \(Y\), so that in particular a transitive support of that class can be used. We allow finite multiplicities and finite changes of the jump cap. A separate formulation below addresses regular placement over \(Y\) without coarse surjectivity.

Use labels \(u\in\mathbb N_0^d\). The unknowns are probabilities \(m_u\) on the **locations** \(Y\), signed flows \(T_{u,v}(x,y)\) between neighboring labels, and one antisymmetric root flow \(F(x,y)\). Choose one integer \(M\ge2\), overlap cap \(K\), a radius \(J\ge1\) and root \(o\in Y\). Write \(x\sim y\) for distance at most \(J\), loops included. Fix an arbitrary pattern allowing at most \(K\) labels at each location, including zero. Zero weights are allowed in the pattern. Require
\[
 \begin{split}
     &m_0(x)>0\quad(x\in Y),\qquad m_0(o)\ge M^{-1},\\
     &\sum_y F(x,y)=m_0(x)\quad(x\ne o),\qquad
         |F(x,y)|\le M\min(m_0(x),m_0(y)).                      \tag{NL3}
 \end{split}
\]
\[
 \begin{split}
     &T_{u,v}(x,y)=T_{v,u}(y,x),\qquad
             \sum_y T_{u,v}(x,y)=m_u(x),\\
     & |T_{u,v}(x,y)|\le
         M^{(1+\max(|u|_1,|v|_1))^2}\min(m_u(x),m_v(y)).
                                                                    \tag{NL4}
 \end{split}
\]
All flows vanish for \(x\not\sim y\). Equations involving \(u,v\) apply to every ordered neighboring pair of labels. Outside the chosen pattern \(m_u(x)=0\). The two inequalities in each minimum and both signs make these ordinary **linear** constraints. Require also the linear inequalities
\[
                   m_u(x)\le M^{(1+|u|_1)^3}\,m_0(x).
                                                               \tag{NL5}
\]
The class permits unbounded ratios of root masses at neighboring locations. Unlike (NT3), no such ratios enter the edge capacities.

**Theorem NL.** For the critical group \(Y\) a one-step all-order exact realization of the rank-\(d\) flat record with support quasi-isometric to \(Y\) exists if and only if (NL3)–(NL5) have a solution for some such parameters and pattern. The same equivalence holds for an infinite subset of a compact positive time interval with a uniform jump bound. The solution gives the full mixed comparison on any fixed compact positive interval with a transitive support equal to a finite blow-up of a graph power of \(Y\). The size of the blow-up and the power may depend on the interval.

For the version asking only for regular placement of the support into \(Y\), one may allow \(m_0\) to vanish at some locations. Keep one location \(o\) of mass at least \(1/M\), with \(m_0\) still a probability. By (NL5) all positive labels then occur only over positive root locations. Allowing arbitrary regular placement preserves the conclusion of a regular placement, without a claim of coarse surjectivity.

The point of the theorem is that compared with [NT](../dcet21/nil_cuts.md) and [NF](../dcet21/nil_final.md), one can remove all nonlinear coefficient constraints. Filling a location with boundedly many copies will recover the required ratio bound in a different model. The high-label bound (NL5) is linear in the unknown masses and is imposed only at the same location.



## 4. Proof of NL and the auxiliary slots

For necessity use [NQ](../dcet21/nil_quotient.md). On the critical target at any one positive time the one-step Fourier sparsity threshold applies because the degree is \(d+1\). By [NI3](../dcet21/nil_incidence.md) use an auxiliary witness on a full finite blow-up of a graph power, or on a graph regularly placed over \(Y\) in the weaker question. Project the margins \(\sigma_u^2\) to \(Y\) by summing over locations. The projected schedules have uniformly bounded overlap by bounded point multiplicities. The regular projection of the root flow of [NF](../dcet21/nil_final.md) gives (NL3) up to a fixed increase in the constant. Each oriented edge sum has modulus bounded by a constant times either projected endpoint mass, and summing divergence preserves the root equation. For regular placement use any positive location as the root.

The domination \(\sigma_u\le \exp(C(1+|u|_1)^3)\sigma_0\) follows by iterating (NI2) from zero and \(B^D\sigma_0=\sigma_0\), so (NL5) holds after squaring and summing. Use the signed transports supplied by (NI1) and (NI2). They are bounded in absolute value by \(\exp(C(1+|u|_1)^2)\) times the geometric mean of their margins. Apply NL1 before projecting. Then project these modified edges as for the root flow. The new support has uniformly bounded jumps and the extra factors are absorbed by increasing \(M,J,K\) once for all. This proves necessity, with strict root positivity when NI3 is used.

For sufficiency put \(h=|u|_1\), \(p_u(x)=m_u(x)\), and choose
\[
                   t_h=\frac{1}{2K} M^{-(1+h)^3}\qquad(h\ge1).
\]
Over each location of positive root mass make a core slot and one additional slot for every incident **nonzero** label of positive mass. Use the probability
\[
   \rho(x,u)=t_h p_u(x)\quad(u\ne0),\qquad
   \rho(x,*)=m_0(x)-\sum_{u\ne0}\rho(x,u)\ \ge\ m_0(x)/2.        \tag{NL6}
\]
The total over each location is exactly \(m_0(x)\). There are uniformly boundedly many slots per location.

Join every pair of slots over locations within distance \(J\), including slots at the same location. Put \(a_X=\sqrt{m_0}\) on the occupied locations and \(a=\sqrt{\rho}\) on the slots. On locations, the counting matrix \(B_0\) of the lazy Metropolis step with edge probabilities proportional to \(\min(1,m_0(y)/m_0(x))\) has a positive spectral gap by the root cut condition from (NL3) and [NT Section 3](../dcet21/nil_cuts.md). In particular the occupied location graph is connected. Let \(U\) be the isometry splitting the coordinate of each location in proportions \(\sqrt{\rho(x,l)/m_0(x)}\) over its slots \(l\). Then \(Ua_X=a\). Use the mean of \(UB_0U^*\) and the lazy Metropolis matrix on **all** joined slot pairs with stationary mass \(\rho\). This mean \(B\) is entrywise nonnegative, symmetric, positive semidefinite, fixes \(a\) and has a strict gap off \(a\) since the first summand does. The holding floor is at least \(1/4\). In counting coordinates on each available pair of slots \(s,s'\),
\[
              B_{ss'}\ge c\,\min\{a(s')/a(s),a(s)/a(s')\}.       \tag{NL7}
\]
For the weaker realization over \(Y\), the graph on slots is regularly mapped into \(Y\). In the case \(m_0>0\) everywhere the map is onto.

Take the test vector at zero to be \(a\), with support on the whole new graph. For \(u\ne0\) take the test vector supported on its own slots, of values \(\sqrt{p_u(x)}\). In particular **every slot is incident to at most two labels**, including zero. Between nonzero \(u,v\) normalize \(T_{u,v}\) by \(\sqrt{p_u(x)p_v(y)}\), using only positive margins. The resulting operators and their transposes satisfy (NI1). To bound their entries write \(s=(x,u),s'=(y,v)\). The minimum ratio of square roots of the margins differs from that in (NL7) by a factor at most
\[
        \max\{(t_h/t_{h'})^{1/2},(t_{h'}/t_h)^{1/2}\}
               \le \exp\big(C(1+h)^2\big),\qquad h'=|v|_1 .
\]
Here \(h'=h\pm1\), so the cubic exponent in (NL6) has precisely quadratic increments. This proves (NI2) for these pairs.

For a first neighbor \(v\) of zero the normalized matrix \(L\) of \(T_{0,v}\) acts from locations to the \(v\)-slots. Use \(LU^*\) from the full root vector to the \(v\)-slots. The two marginal equations follow from \(Ua_X=a\) and the isometry property. On any edge between a root slot over \(x\) of mass \(r\le m_0(x)\) and the \(v\)-slot over \(y\), the entry is bounded by
\[
       C\,\min\{\sqrt{m_0(x)/p_v(y)},\sqrt{p_v(y)/m_0(x)}\}
                                       \sqrt{r/m_0(x)}
       \ \le\ C\,\min\{\sqrt{r/p_v(y)},\sqrt{p_v(y)/r}\}.
\]
Since \(t_1\) is fixed, (NL7) proves the required bound at the first edge as well. Thus (NI1)–(NI2) hold with \(D=1\) for every pair. The final assertions now follow from NI3 and NQ. The new auxiliary mean step is local and gapped but its nonzero transition probabilities need not have a common lower bound. \(\square\)
