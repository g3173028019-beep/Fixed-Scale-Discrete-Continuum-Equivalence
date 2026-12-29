# Independent audit of the variable-width fold and its application

**Verdict.** The mapping in [DF](mixed_device_fold.md) has bounded fibers and uniformly bounded displacements, with the stated bounds both in three output coordinates and in \(h+1\) for each fixed integer \(h\ge2\). Its use in [MD](mixed_device.md) is valid. I found no missing power of the row or depth index and no need to assume global commutation of the hidden motions. The lower estimate for the worst-case comparison invokes [J](five_joint.md) separately.

## 1. Movement in the original variables

Set \(p=1+m+u\), \(s=p^{1/h}\), \(w=\lfloor p^{(h-1)/h}\rfloor\), and \(a_j=\lceil j^{h/(h-1)}\rceil\). For integer \(p\ge1\) the test \(a_w\le p<a_{w+1}\) is exact, including perfect powers. The successive block lengths \(a_{w+1}-a_w\) are \(O_h(s)\) and differ from each other by \(O_h(1)\), because the second derivative of \(x^{h/(h-1)}\) is bounded for \(x\ge1\) and the rounding contributions are bounded. The sawtooth changes by one inside a block and by a uniformly bounded amount at the joins. At \(h=2\) its unit-step changes have modulus at most three. The middle coordinate is \(w\) for \(h=2\) or the injective nearest-neighbor enumeration \(\gamma_{h-1}(w)\) for larger \(h\). The integer \(w\) increments by at most one per unit \(p\) and the enumeration radius is \(O_h(s)\).

On any unit interval of the triangle function \(X\), the slope has modulus the square of the neighboring odd endpoint. Hence
\[
             c(1+t)^2\le |X'(t)|\le C(1+t)^2,\qquad
                              |X(t)|\le |X'(t)|.
\]
At fixed \(p\), both smooth expressions \(sX(t),st\) are \(u\) for \(u\le s\). For \(u>s\), their \(u\)-derivatives are \(X'(t)/(3t^2)\) and \(1/(3t^2)\). The first has modulus at least \(1/12\), also on \(1<t<2\) where the slope has modulus one. Both derivatives are uniformly bounded. At fixed \(u\) and \(t>1\), the \(p\)-derivatives are
\[
         \frac{X(t)-t X'(t)/3}{h s^{h-1}},\qquad
         \frac{2t}{3h s^{h-1}}.
\]
These are bounded since \(u\le p\) gives \(t^3\le s^{h-1}\). Continuity at \(t=1\) and the other corners allows integration of the piecewise bounds. Increasing an original \(u\) by one can be done by increasing \(p\) first, then \(u\), so the auxiliary domain \(0\le u\le p\) suffices. Increasing \(m\) changes only \(p\). Taking floors adds at most a fixed constant. The radius is bounded by \(C_h s(1+t)^2\), which is at most a constant times \(s+u^{2/3}s^{1/3}\), including the portion \(u\le s\). This gives both (D13) and (D15).

## 2. Why the fibers are uniformly bounded

Fix the output, hence \(w\). Write \(s_*=a_w^{1/h}\). The allowed \(p\)'s lie in an interval of length \(O_h(s_*)\), with \(s\asymp_h s_*\) and \(|\Delta s|\le C_h s_*^{2-h}\). From the last coordinate, \(|\Delta(st)|\le C_h s_*\). Dividing by \(s\), and accounting for \(\max t\le C_hs_*^{(h-1)/3}\), gives
\[
             |\Delta t|\le C_h\big(1+s_*^{-2(h-1)/3}\big).
\]
There are therefore only boundedly many possible unit branches of \(X\), independently of the size of the output.

On one branch the first coordinate gives \(|\Delta t|\le(1+|\Delta s|)/s_*\) by the slope bound and constant slope. Thus
\[
          |\Delta(st)|\le C_h+
                   C_h(1+s_*^{(h-1)/3})s_*^{1-h}|\Delta p|.
\]
Here the coefficient of \(|\Delta p|\) tends to zero for every fixed \(h\ge2\). Since both points are in a single block of \(Z\), its difference has modulus exactly \(|\Delta p|\). The last coordinate now implies \(|\Delta p|\le1+|\Delta(st)|\), bounding the number of integer \(p\)'s per branch. For bounded \(w\) the original integer triangle is itself bounded. Finally, at fixed \(p\) the first unrounded coordinate is monotone on each branch with its \(u\)-derivative bounded away from zero. At most a constant number of integer \(u\)'s can give one floor value. The corresponding \(m\) is determined. This proves the fiber claim also at branch endpoints by assigning either adjoining closed interval.

## 3. The row recentering and the heat packets

The support estimates for (MD3) follow from the geometry of the score list. The number of coordinate vectors with score at most \(T\) is at most \(qT\), and the packets contribute at most \(qT\sum_{j\ge0}2^{-j/2}\). Dependencies only decrease the dimension. At times less than one in this score convention the bound for \(e_i\) also follows by using \(T=1\). The finite alphabet matrix is an isometry by summing the positive effects. It need not be onto.

In the adjacent elimination, crossing the edge \((j-1,j)\) towards a larger row for the first time requires an operation later than the preceding first crossing. At fixed or smaller column index the recorded time for a larger row decreases. Thus the crossing column indices strictly increase. Starting through row \(p\), the first arrival at \(u>p\) requires time at least \(Bq+(B+1)u-(B+2)p+1\). Since
\[
                d(m)=\max\left(0,\left\lfloor
                   (m-1-Bq)/(B+1)\right\rfloor\right),
\]
the recentered \(u'=u-d(m)\) satisfies \(u'\le\lceil (B+2)p/(B+1)\rceil\) in this case. This proves (MD4), with slack. It applies to the whole \(W_m\)-image before restricting to the active slots.

For the common unitary change at a level, before restriction its map from the inputs and the orthogonal complement is \((x,w)\mapsto W_m(Ox+w)\). The omitted columns have already become signed coordinate vectors in the omitted positions. This proves exact unitarity onto the remaining rows. The common interior matrix entries from [the radial construction](mixed_device_radial.md) are scalar on the input indices. Across consecutive levels the lost columns were already isolated, leaving a scalar times the surviving entries of one adjacent layer. The boundary correction at \(L_i=m\) also acts on an isolated coordinate and changes angular labels by at most one. Its square has at most twice the displacement bound. The subtraction of \(d(m)\) changes by at most one per unit increase in \(m\), as required.

For any contributing input \(i\), \(m\le L_i\) and \(u'\le C_B(i+q)\). With \(q\le C_0R^h\) these imply
\[
                   (1+m+u'/q)^{1/h}\le C(R+i^{1/h}).
\]
This is the scale needed in (D12). The constant term at angular degree zero is \(p_m\). The row acts on \(Fz\) supported after transformation through \(u'\le C_B q\), so for that contribution \(y=u'/q\) is bounded and the radial profile supplies the full required decay.

For a nonconstant monomial of degree \(b\), the chosen scale \(s_j\) is comparable to \(b\) because the list of positive half-times is fixed. All retained terms of the Taylor approximation are exactly annihilated by the row for sufficiently large \(y\). Indeed their output support is through \(C_B q(1+2^{j/2}K_j)\), strictly below \(u'\) for the chosen small coefficient. The ended inputs already vanish on all active rows, so no truncation of the packet invalidates the cancellation. The Taylor tail is bounded by \(2^{-K_j}e^{-s\lambda/4}\), since \(2|s-3s_j/2|\le s_j\) and \(s\le2s_j\). This also covers the case \(K_j=0\). Combined with (D12), summing the monomial errors of that degree first **at each input coordinate**, then taking the norm against \(z_i\), gives a constant times
\[
            \|z\|\exp\left[-c\left(y/\sqrt b+b H\right)\right],
                         \qquad H=(1+m+y)^{1/h}.
\]
There is no factor for the number of active inputs. The estimate \(y/\sqrt b+bH\ge c' y^{2/3}H^{1/3}\) follows by minimization or weighted arithmetic-geometric mean. Half the exponent suffices for this bound, and the remaining geometric sum over \(b\ge\max(1,\ell)\) gives exponential decay in \(H+\ell\). This is exactly the variable width requested by (D15).

## 4. From the fold to a stochastic common comparison

Taking \(u_0=\lfloor(u'-1)/q\rfloor\) gives \(0\le u_0\le y\) and at most \(q\) preimages at fixed \(u_0\). The increasing radius bound in (D15) is consequently controlled by the just-proved exponent, with the \(r-1\) angular coordinates bounded by \(\ell\). The angular multiplicity is at most two at any fixed label and radial level. Hence before the final coarse graining every address carries \(O_h(q)\) slots. A bounded change in the original indices gives a bounded change in the folded address by following a bounded number of unit steps in the nonnegative domain. This includes changes in both indices in one operator entry.

Taking coordinate floors after division by a fixed \(M\) increases multiplicity by at most \(M^{r+h}\) and gives sup displacement at most one for sufficiently large \(M\). The translation by one in the first nonnegative coordinate prevents any encounter with the root. Dividing by the square root of a cell mass costs at most \(C\exp(C'\|x\|_\infty)\) with constants fixed before \(M\). Thus \(M\) may be increased to spend at most half of the available localization exponent, while still fixed independently of \(R\). Taking a cell vector norm costs at most a fixed multiple of \(\sqrt q\). All prescribed tails are rapidly decreasing in \(R\) and absorb this loss. The common mean motion, labels and finite conditional laws of FE therefore satisfy the required entrywise positivity and strict complementary bounds for every half-generator.

Finally for \(t=2\sum_a k_a\sigma_a\) the operator \(D^*D\) is a reversible positive semidefinite stochastic step. Each factor of \(D\) and its reverse order on the embedded smooth space gives the prescribed half heat. Its rightmost applied factor kills every observed pair error. The complementary norm is bounded by the product of the strict individual bounds and then squared. Positive paths, holding and the finite list preserve the probability floor and nearest-neighbor support. Hidden commutation is not needed. The fold contributes \(h+1\) coordinates and the angular list another \(r-1\), giving \(r+h\) and in particular \(r+2\) in dimension four. This is an upper construction for every list in scope. Its sharpness for \(r\ge4\) is a worst-case statement over sources and lists.

This review checks the analytic inequalities and their interfaces to (D8)–(D12) and the earlier conditional probability construction. It does not infer a uniform bound by extrapolating finite sampled folds.
