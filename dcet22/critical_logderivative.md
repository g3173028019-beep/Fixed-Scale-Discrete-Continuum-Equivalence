# KLD. An obstruction with unbounded powers, arbitrary hidden fractions and no coefficient height bound

## 1. The strengthened conclusion

The individual denominator-diameter bound in [KC](critical_clock.md) can be removed in favor of a bound on the numbers of distinct zeros and poles, regardless of multiplicity. More generally, only the complexity of **local ratios** of certain scalar functions will be constrained. They need not themselves be rational, sparse or have any bounded-order factorization. The mechanism uses differentiation of scalar coefficient functions for a finite-dimensional rank test. All the original propagation identities and jump constraints stay fixed.

Use the positions \(u=v_1,\ c=w_1-bv_1\), scalar variable \(z=X_1\), hidden division ring \(E=\mathcal D_H\) and exact action (KC3). This hides **all heat times, all other angular directions and all other central coordinates**. In particular \(E=\mathbb F(U)\) for \(d=1\). Write
\[
          \partial=z\,\frac{d}{dz},\qquad
          \operatorname{ord}(f)=\min\{j:[z^j]f\ne0\}
\]
for nonzero formal Laurent series \(f\in\mathbb F((z))\). Its initial coefficient is a nonzero scalar. For each nonzero \(u\)-packet at a site use an expression
\[
      C_{y,u}(z)=\sum_{i=1}^{k(y,u)} f_{y,u,i}(z)\,a_{y,u,i},
       \qquad 0\ne a_{y,u,i}\in E,\quad
              0\ne f_{y,u,i}\in\mathbb F((z)).                   \tag{KLD1}
\]
The row is the finite sum of \(T_{ue_1} C_{y,u}\). Series in this expression are formal, with the scalar variable on the left of the hidden coefficients. Require the actual left-letter equations at fixed positive spacing and bounded physical jumps in dimension \(n\), with bounded unit-ball occupancy. A directed equation at letter \(\nu\) and projected angular input \(u\) is an equality in \(E\)-valued formal series, with the left-hand functions \(z^{-u} f_{y,u,i}(q_\nu z)\) times the hidden map \(\mathcal H_\nu=T_{\bar\nu}U\) and the common nonzero scalar from (KC3). Right-hand functions are the original \(f_{y',u+\nu_1,j}(z)\) for each nonzero physical coefficient in this equation. Use the term **star** for this finite list of scalar functions on both sides of one equation. We allow an enlarged common base field with conjugation as in KC.

Assume there are at most \(K\) angular positions and \(K\) functions at each position at any site. For each pair \(f,g\) in the same star assume
\[
       \frac{\partial(f/g)}{f/g}\in\mathbb F(z)
          \quad\text{with numerator and denominator degrees at most }D .
                                                                    \tag{KLD2}
\]
Ordinary polynomial degrees suffice here. Equivalently rational Laurent expressions of bounded numerator and denominator exponent magnitudes can be allowed, by increasing \(D\). Constants, exponential exponents in formal coefficients, and conditioning are unrestricted. It is enough to assume (KLD2) for the interiors of arbitrarily large physical balls with a nonzero row at the center. Only equations within those balls are used.

For the reversible result impose in addition the following gauge condition. At each fixed angular value \(u\) over a tested ball, the expressions of all its sites can be partitioned into at most a fixed \(B\) classes. In each class there is one common nonzero scalar series \(f_*\) such that every \(f_{y,u,i}/f_*\) has rational logarithmic derivative of numerator and denominator degrees at most \(D\). Neither the series nor the division into classes is specified a priori. The class count is uniform in the tested systems. For bounded logarithmic derivative of the individual functions use \(B=1,\ f_*=1\).

**Theorem KLD.** Under (KLD1)–(KLD2) in the fully directed case \(n\ge3d+2\). With the additional gauge condition, a real reversible idle with positive reversing masses forces \(n\ge3d+3\), even with arbitrary directed scalar coefficients at the other letters. With this condition and a reversible idle but without any bound on the number of distinct angular positions per site, still \(n\ge3d+2\) provided the function count per individual angular position is bounded. These are uniform local obstructions with constants depending on the geometry, \(K,D,B,d\). At individual sites finite vector multiplicities are allowed if the hidden actions are coordinatewise and identical.

The rational subclass uses one visible axis as in KC. After clearing on a finite neighborhood its ordinary Laurent support can be arbitrarily complicated. For example the conclusion applies if, at each allowed \(u\), the row is a bounded sum of
\[
      z^{m_i}\prod_{j=1}^D (z-\alpha_{ij})^{n_{ij}} a_i ,
             \qquad m_i,n_{ij}\in\mathbb Z,\qquad
                         0\ne\alpha_{ij}\in\mathbb F ,            \tag{KLD3}
\]
with no uniform bound on the multiplicities \(m_i,n_{ij}\) or relation between the roots at different sites. Indeed the logarithmic derivative is \(m_i+\sum_j n_{ij} z/(z-\alpha_{ij})\), with denominator degree at most \(D\). Scaling the argument or multiplying by a monomial preserves the separate bound, and taking ratios at most doubles it. Formal exponential factors \(\exp(P_i(z))\) with bounded polynomial degree and zero constant term can be inserted as well. The condition on ratios also allows common scalar factors of unbounded complexity at a local star, when the transformations on its two sides have the indicated cancellation. The theorem concerns these particular presentations and does not imply a universal improvement of the integer lower bound for unrestricted compact-error comparisons.

## 2. A valuation bound for scalar dependences

The scalar field of constants of \((\mathbb F((z)),\partial)\) is \(\mathbb F\), by coefficient comparison in characteristic zero. For a nonzero scalar function \(g\) with bounded-complexity logarithmic derivative let \(b_j=\partial^j g/g\). For every fixed \(s\) the \(b_j,\ 0\le j\le s\), have rational numerator and denominator degrees bounded in terms of \(D,s\), by
\[
           b_0=1,\qquad b_{j+1}=\partial b_j+b_1 b_j .
\]
This assertion applies also to a family normalized by dividing all functions by one fixed member, using (KLD2). The bound does not depend on \(\operatorname{ord}(g)\).

A finite family \(g_1,\ldots,g_k\) linearly independent over \(\mathbb F\) has nonzero Wronskian \(\det(\partial^j g_i)_{0\le j<k,1\le i\le k}\). For formal series this follows directly by changing the scalar basis so its members have distinct orders. Such a basis exists by finite-dimensional elimination on the first nonzero coefficients, passing after each choice to the kernel of that coefficient on the remaining subspace. The lowest term of the determinant in this basis is the nonzero product of the initial coefficients times the Vandermonde determinant on those orders.

**Lemma KLD-A.** In a list of at most \(s\) nonzero scalar functions satisfying (KLD2) pairwise, any inclusion-minimal scalar dependence has all orders in a common interval of length bounded by \(C(D,s)\).

Divide through by a common member of the dependence, with resulting functions \(g_i\). For the list of \(k\) functions in a minimal dependence the \((k-1)\)-column Wronskians obtained by omitting any single member are nonzero. Their ratios are nonzero constants by the scalar dependence, since replacing any omitted column in a determinant gives only one nonzero term. Each minor omitting \(i\) is
\[
                         \left(\prod_{j\ne i}g_j\right) R_i(z)
\]
for a nonzero rational function of uniformly bounded numerator and denominator degrees, by the recurrence for \(b_j\). Comparing orders gives
\(\operatorname{ord}(g_i)-\operatorname{ord}(g_j)=\operatorname{ord}(R_i)-\operatorname{ord}(R_j)\), whose absolute value is bounded. Common division did not change the differences. \(\square\)

The kernel of the scalar synthesis map on a finite list is spanned by its inclusion-minimal dependences. One can fix a basis sublist and express each other member minimally through that basis. Thus after joining orders at distance at most \(C(D,s)\), every linear equality with vector coefficients holds separately in each connected component. This follows by applying scalar functionals to a finite-dimensional coefficient span, or by writing the vector relation in a basis of that span.

## 3. Bounded-cost transfer of hidden entries

Within each \(u\)-packet choose an expression (KLD1) with the \(f_i\) linearly independent over \(\mathbb F\), by scalar basis selection, combining the corresponding vector coefficients and omitting zeros. This only takes sublists of functions, so does not worsen (KLD2). At a given star the list size is bounded in terms of \(K\) and the physical degree bound independently of the total number of different \(u\)'s in a row, since a letter acts by one specific angular shift. Apply Lemma KLD-A separately at that star. The order of a transformed source function is \(c-u\) for \(c=\operatorname{ord} f\), because \(q_\nu\ne0\). Every star component of orders has bounded diameter. Within that component every source function remains independent of the other source functions, so its own hidden output coefficient lies in the scalar span of the destination coefficients in the component. To see this apply a linear functional on the scalar function span extracting that one source coordinate from the source sublist. Consequently the entries at a site, marked by \(u,c\) with full hidden vector \(a_{y,u,i}\), satisfy exactly the approximate transfer identity
\[
 \mathcal H_\nu a_{y,u,i}\in
         \operatorname{span}_{\mathbb F}
               \{a_{y',u+\nu_1,j}:\ |y'-y|\le J,\
                   |\operatorname{ord}(f_{y',u+\nu_1,j})-c+u|\le C_0\}.
                                                                  \tag{KLD4}
\]
Several functions in the same packet may have equal order. Independent lists count their vectors separately within that order; the number per packet remains bounded. No scalar truncation of the series has been made.

## 4. Rank on any list of pieces at one site range

Suppose \(V\) is the scalar span of a finite list of rational or formal series vectors \(C_y=\sum_{i=1}^{k_y} f_{y,i}a_{y,i}\), where \(k_y\le K\), scalar functions within one expression are independent, and (KLD2) holds within each expression. The expressions need not share the same normalizing function or logarithmic derivative. Let
\[
       \mathcal E=\operatorname{span}_{\mathbb F}
           \{[\operatorname{ord}(f_{y,i})]\otimes a_{y,i}:y,i\}
                  \quad\text{in }\bigoplus_{c\in\mathbb Z} E ,
\]
where \([c]\) denotes the formal basis element of the \(c\)-th summand.

**Lemma KLD-B.** If moreover each single \(f_{y,i}\) separately has logarithmic derivative of uniformly bounded numerator and denominator degrees, then
\[
                            \dim \mathcal E\le C(D,K)\dim V .       \tag{KLD5}
\]
For the general ratio hypothesis a local version and change of gauges will be described below.

Indeed the vector space generated by \(z^a\partial^j V\), \(0\le a\le C_1,\ 0\le j<K\), has dimension at most \((C_1+1)K\dim V\). For each row solve the \(k_y\)-column Wronskian system
\[
               \partial^j C_y
                      =\sum_i (\partial^j f_{y,i}/f_{y,i})\, f_{y,i}a_{y,i},
                          \qquad 0\le j< k_y .
\]
Its coefficient matrix is invertible by Section 2. The rational inverse entries have uniformly bounded degrees. Clearing a scalar denominator for each row gives, for a sufficiently large fixed \(C_1\), the series \(Q_y(z) f_{y,i} a_{y,i}\) in this single enlarged space for every \(i\), with \(Q_y\) nonzero of degree at most \(C_1\). Their orders differ by at most \(C_1\) from the marked orders and their initial vectors are nonzero scalar multiples of the indicated \(a_{y,i}\). Select an independent marked list of size \(\dim\mathcal E\). Keep its most frequent order class modulo \(C_1+1\). Those selected with distinct marked orders have disjoint possible orders after the denominator adjustment. Among those with identical marked orders the hidden vectors are independent, hence remain so within every sublist at a given new order. Thus all the retained adjusted series are independent, by inspecting their least nonzero exponents successively. This proves (KLD5). \(\square\)

For the stated gauge hypothesis, divide by the common \(f_*\) in each class separately in this rank calculation. The scalar rank on that class is unchanged because multiplication by a common nonzero series is injective. Its marked rank is unchanged by the common order translation. Summing over the at most \(B\) classes proves (KLD5) with an extra factor at most \(B\), since each of their ranks before the division is bounded by the original full rank at the given \(u\). This works also on arbitrary selected sublists and when each expression is restricted to a sublist of its terms. No derivatives of a common gauge need ever be bounded.

## 5. Transfer to the one-axis obstruction

Take orders \(c=\operatorname{ord} f_{y,u,i}\) as the visible marks. At dimension \(m\), (KLD4) is exactly the input used in the directed proof of [KC §§3–6](critical_clock.md). Large angular origin, clock recovery, adaptive correction by a common power of \(U\), independent hidden lists and the noncommuting limit motions depend only on (KLD4), the division action on \(E\), and the bounded number of terms per site. This proves the directed statement without KLD5.

In dimension \(m+1\) choose the clock cuts (KC7) avoiding all marks and their fixed neighborhoods at the required physical scale, as in KC §4. On one idle star the output orders equal the input orders shifted by \(-u\) on the left-hand side. Lemma KLD-A splits that equation into separate equalities of entire clock pieces because every connected component of the orders has bounded diameter and avoids the cut. Each piece is the sum of its assigned **whole functions**, without truncation of any one formal series. Align the coefficients by \(z^{ju}\) and the inverse idle factor of KC §4. Rank inequality (KLD5) holds separately in every aligned clock bin: multiplication of all scalar functions by the same monomial and application of one invertible hidden operator preserve both ranks. The first idle current thus gives the \(O(R^m)\) upper rank at physical radius \(R\).

For the finer random bins of side \(\lceil R^{3/2}\rceil\) in KC §5 count as bad all stars meeting a fixed-width neighborhood of a wall in the aligned coordinate. There are at most \(O(R^{m-1/2})\) bad sites for a suitable offset because there are boundedly many terms per site. Lemma KLD-A again gives exact equations among the retained sublists on the other stars. The prefix form of KLD5 transfers a fixed fraction of any independent weighted entry list into these binned currents, with the same rank cut and aggregate visitation bound as in KC. Thus the entire argument of KC §§5–6 applies with the same two limiting horizontal motions. This proves the reversible statement. For unbounded angular count split by the integral \(u\) and adjoin it as an extra physical coordinate as in [KF2 §3](critical_fiber.md). Local star identities project exactly, the gauge condition restricts to the separated layers, and idle reversibility persists. This proves the last assertion. \(\square\)

Without the extra common gauges the directed conclusion still holds, but the reversible dimensional improvement by this proof would require another rank inequality. No bound on the logarithmic derivative complexity of an unrestricted Laurent chart follows from the compact-error hypothesis.
