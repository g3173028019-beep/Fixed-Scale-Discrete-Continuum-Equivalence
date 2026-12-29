# O6. Local evaluation of a polynomially growing operator algebra

The purpose of this lemma is to replace the commuting multi-index in [O3](orders_dictionary.md). A small number of independent products is enough here. A multiplication table with sparse columns is not required. The local graph controls the size of balls about **all** centers, including vertices in the middle of an arbitrarily long calculation.

## 1. The operator statement

Let \(B_1,\ldots,B_u\) be bounded real linear operators on a real Hilbert space. Assume
\[
       \dim\operatorname{span}\{ B_w: |w|\le m\}
                                \le C(1+m)^C                         \tag{O6.1}
\]
for all \(m\), including the empty word. Composition is on the left. Make the unit formally independent, by using the componentwise product in the direct sum with \(\mathbb R\), with letters \((B_i,0)\) and unit \((I,1)\). This increases the dimensions by at most one. The actual operator is always the first component.

Put \(L_h=2^{2^h}\) for integers \(h\ge0\). For any one length \(L=L_h\) and scalar \(D\ge1\), write \(X_i=D(B_i,0)\) for \(i>0\) and \(X_0=(I,1)\).

**Lemma O6.** There is a finite graph \(\mathcal N_L\) in layers \(0,\ldots,L\), whose vertices have values \(C_v\) in the operator algebra and the following properties. All polynomial bounds and degree bounds are uniform in \(h,D\).

1. The initial layer has just the unit. A value at time \(t\) is a linear combination of words of length at most \(t\) in the \(X_i\), with coefficient absolute sum at most \((2L)^C\). It can be written as the unit alone or as a combination of nonempty words alone. Here nonempty ignores occurrences of \(X_0\).
2. For every \(i=0,\ldots,u\) and \(v\) at \(t<L\), \(X_i C_v\) is an exact linear combination, with coefficients of modulus at most one, of children at \(t+1\). Keep distinct summands as separate terms. If only \(i=0\) is chosen from the root, there is a single surviving path and its terminal value is the formal unit.
3. The underlying undirected graph has uniformly bounded degree and \(|B_r(v)|\le C(1+r)^C\) for all centers, lengths and radii. At each fixed tick the vertices are specified by \(O(\log(2L))\) binary digits. The time interval during which any digit is kept is predetermined, with a single birth and death or survival to the end. Edges preserve all common digits. A constant bound applies to the number of digits born or erased on one tick.
4. In a window of \(2r+1\) consecutive ticks, at each fixed tick at most \(C\log(2+r)\) of its live digits can have a birth or death within the window. This last statement also holds at a terminal time. The event timings can be chosen using only the length and polynomial size bound.

We prove the lemma, including the details needed to concatenate the graphs later.

## 2. Bases from actual words

For each \(m\le L\), choose a basis of the nonempty word span through length \(m\) from the actual scaled words by maximizing the absolute determinant in any fixed coordinates on that finite dimensional space. Ignore an empty span. Every such word has coefficients bounded by one, by determinant replacement. Adjoin the formal unit. Any combination of the scaled words of coefficient absolute sum at most one has expansion coefficients of modulus at most one. The formal unit's expansion is itself alone. These facts are uniform in \(D\), even though the selected words can depend on \(D\).

We will use a finite schedule for splitting a single expansion, with no bound on the number of coefficients other than polynomial in \(L\). Number the basis by binary strings of a fixed length \(b\le C_0\log_2(2L)\). A prefix determines the partial sum of the terms bearing that prefix. As one digit is born at a time, split the current sum into its two children, retaining the coefficients inside the vectors. At the last digit, output the basis vector and place its coefficient on that edge. Omit zero coefficients. If there is a single basis direction, a padded digit suffices. Once the final basis label is known, the original label can be erased digit by digit, since it is no longer needed in the value. States with identical live labels at the same tick are then identified. A zero expansion can be assigned the empty sum.

## 3. Recursion with one previous block retained

Use a fixed large base level \(h_0\). For \(h\le h_0\) one may keep the entire past word, including explicit choices of \(X_0\), with a fixed number of fresh digits at each tick. The lengths in this case are absolutely bounded. For larger \(h\) put \(\lambda=L_{h-1}=\sqrt L\). Divide \(0,\ldots,L\) into \(\lambda\) subintervals of length \(\lambda\), sharing boundary times. Use the already constructed length-\(\lambda\) mechanism in every subinterval with the **same** scaled letters and \(D\).

At the left end of subinterval \(j\), numbered from zero, the current value is represented as
\[
                       C B,\quad
 B\ \text{one selected basis word through length }(j-1)\lambda ,
\]
where \(C\) is any terminal value from the preceding child interval. For \(j=0\) use the unit and no old labels. For \(j>0\) its stored labels are exactly the digits of \(B\) and the preceding terminal digits, carried forward without copying. This uses no extra transition. Expand \(CB\) into the basis through \(j\lambda\), as described below. During the same subinterval evaluate the incoming letters independently by a fresh length-\(\lambda\) mechanism. At a local tick \(s\) the actual value is
\[
                        C_{\rm child}(s)\, Z(s),
\]
where \(Z(s)\) is the old product, a partial sum of its expansion, or the newly selected basis word after splitting. For any incoming letter, advance the child by its own rule and simultaneously advance the expansion of \(Z\) by one scheduled tick. The new coefficients are the products of the coefficients of these two rules. This is exact by left multiplication and distributivity, even for noncommuting operators. The previous label is erased before the subinterval ends. What remains is the child output times a single basis word through \(j\lambda\), as required for the next boundary.

The coefficient bound for a general child output needs some attention. It suffices to use the determinant estimate for a single word at each boundary, and this is in fact what happens. Terminal values at the base level are single words. At each recursive level the completed split leaves one basis word, and the completed child also leaves one word by induction. Hence **every terminal label is one actual word**, including the possible empty word. The product \(CB\) at a boundary is therefore one word through \(j\lambda\), and every coefficient on its last split has modulus at most one. If it is nonempty, only nonempty words occur in its expansion by the formal unit coordinate. Inside the interval a partial sum has coefficient absolute sum bounded by the dimension through \(L\). Multiplying the bounds at active recursive levels gives
\[
             \prod_{i=h_0+1}^{h} C(1+L_i)^C\le (2L)^{C'}
\]
because \(\sum_{i\le h}\log L_i\le 2\log L_h\). Terms have length at most the elapsed time. A run of identity choices from the unit always selects the unique unit term. Tags for formal unit outputs may be retained even when another history gives the same operator.

## 4. Timing and local growth

The terminal digit count \(b_h\) can be fixed by padding to a common size. It satisfies
\[
          b_h\le C_0\log_2(2L_h)+b_{h-1}.
\]
Thus \(b_h\le C_1\log_2(2L_h)\). At any tick of the parent at most \(2C_0\log_2(2L)+b_{h-1}\) parent digits and the active child digits are needed. Summing over levels gives \(O(\log(2L))\) live digits, with a uniform constant. For the base level, if the entire word is retained, the constant in \(b_{h_0}\) could be huge. To avoid any dependence of the available event slots on that constant, choose the following base convention. Take \(h_0\) large in terms of \(C_0\) and alphabet size, and allow up to a fixed number \(b_*\) of digits per event, chosen after \(h_0\). Since the terminal recurrence uses only previously produced digits and \(C_0\), its bound \(C_1\) is fixed before choosing \(b_*\).

Number transitions by the tick at their right endpoint. At a parent with child length \(\lambda\), schedule the new basis digits in the first third and erasures of the old label in the last third of the interval, using only ticks of exact 2-adic valuation
\[
                        v(\lambda)=\lfloor(3/5)\log_2\lambda\rfloor .
\]
There are \(\gtrsim\lambda^{2/5}\) available ticks in each third, since the interval length is a power of two. They suffice for all \(O(\log(2\lambda))\) digits by the preceding convention, allowing groups of at most \(b_*\) in one event. In the split use up to \(2^{b_*}\) children for such a group. This is a uniform bound. Distinct recursive levels above the base have distinct valuations. Offsets of a subinterval are multiples of its length, so these valuations hold in the whole graph. The base events add only a constant number of digits per tick. All other live digits persist, even at a child boundary, where the terminal digits become part of the old label in the next interval. Hence the degree including incoming edges is bounded independently of \(L,D\).

To check the window assertion, fix \(r\ge1\) and a window of length at most \(2r+1\). At levels with \(\lambda^{3/5}>8r\) all events are at multiples of a power of two larger than \(2r+1\). There is at most one such tick in the window, involving at most \(b_*\) digits. The remaining nonbase levels have maximal parent length \(P=\lambda^2\le(8r)^{10/3}\). Include the fixed base length as a possibility for \(P\). If the entire graph has length \(P\) there is only one block to consider. Otherwise \(P^{3/5}>8r\) by maximality, so the window meets at most a fixed number of blocks of length \(P\), including their endpoints.

A live digit born at a lower-level event in the window either is still in the block of length \(P\) where it was born or survived in the terminal label of that block. In either case at most \(C\log(2P)\) such digits from the block can be live at the specified tick. A lower-level erasure only erases a digit born inside its own block of length \(P\), since each copy of a length-\(P\) mechanism starts with empty storage. This also bounds the number of live digits with a lower-level death in the window. The same argument covers the base convention. These estimates prove assertion 4. For a path of length at most \(r\), all ticks lie within \(r\) of its starting tick. At a fixed destination tick every digit that persists throughout this interval is forced by the starting vertex. All other live digits number \(O(\log(2+r))\). There are at most \(2r+1\) destination ticks, proving the polynomial ball bound and O6. \(\square\)
