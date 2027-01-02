# How many elapsed lengths buy an exact selector?

A list is a finite scalar linear combination of words made from a single fixed positive heat step and measured marks. Consecutive marks are separated by at least one step. Cost \(L\) is the largest elapsed number of steps in one summand. The schedule constraint \(h\) bounds the number of *different* elapsed lengths among the summands. Coefficients and the number of summands are unrestricted. A selector acts on the specified window exactly as projection to constants. There is no numerical conditioning claim.

The unrestricted cost is \(m^{d/(2d+1)}\) up to constants on both generic flat tori (SG2–SG4) and generic rectangular tori (SG9). SG5–SG6 distinguish reached windows from full windows under partial observations. SG7 gives a scalar implementation, and SG8 gives bounds for every metric, including the square torus.

## SG1. Check of the circle result

I checked the determinant, lower bound, oriented filters and elapsed-length tradeoff in [review-chain §§4–5 and 7](review-chain.md). The exponent \(1/3\) and tradeoff \(\Theta(\max\{m^{1/3},\sqrt{m/h}\})\) hold as stated for the circle with its indicated nonconstant marks.

* Each length block is a Chebyshev–Vandermonde determinant. On swapping adjacent misordered rows, the change of the within-block linear exponent uses the **difference** of preceding counts, bounded by \(A-1\). Subsequent partners do not contribute a change. Only correction factors involving either moved row can change. The positive infinite product in §4.1 therefore gives a uniform bound on the correction ratio without a factor exponential in the block size. The condition on the second row suffices even with first row zero. For real rows separated by at least one, ordered neighbor distances yield the same product estimate.
* The lower bound uses at most \(1+DL(L+1)\) nonnegative areas per elapsed length after even symmetrization. To exclude a nonzero combination use a full square of consecutive zero rows **above** the determinant threshold. This gives \(m\lesssim_{D,t}(L+1)^2\min(h,L+1)\), including the threshold loss.
* The orientation filter removes a first wrong nonzero increment without assuming the initial direction. When the first increment is \(\sigma\) and the previous ones match, a wrong increment has ratio \(q^{-d_i(\sigma x+S_{i-1})+1/2}\), making the corresponding factor of (J4) zero. At grade zero the surviving factors are nonzero because \(\eta>-1/2\), \(S_{i-1}\ge1\) for \(i\ge2\), and the increasing spectrum excludes stationary ratios. The clearing monomial costs \(10p+7\) steps and retains positive exponents. Extra steps give every area \(0,\ldots,pl\) by the integer heights. The shift in (J6) can be common to all lengths without dividing by a possibly zero coefficient on any other grade.
* Squaring the real self-adjoint lists preserves the order of cost and the schedule cap by starting with \(\lfloor(h+1)/2\rfloor\) consecutive elapsed lengths. In the cosine-reached lower bound one may discard the first \(L+1\) rows since thereafter the two input orientations cannot mix along one path.

**Scope of the constant-mark remark.** The last sentence of §4.2 applies to a common elapsed length. With variable lengths, constant marks alone do admit selectors. The polynomial
\[
                 K\prod_{j=1}^m\frac{K-e^{-tj^2}I}{1-e^{-tj^2}}
\]
is a selector with positive steps in each summand. A combination of \(H\) lengths with constant marks has at most \(H-1\) distinct positive roots in the scalar step variable by division by the lowest power and Rolle induction. Thus \(m+1\) lengths are necessary and the common-length impossibility is correct. The correction has no effect on the circle theorem for nonconstant marks.

## SG2. Higher-dimensional theorem

Use characters \(e_x\), \(x\in\mathbb Z^d\), a symmetric positive definite matrix \(Q\) absorbing the sampling time, and the step \(K e_x=e^{-x^\top Qx}e_x\). Take the window \(\|x\|_\infty\le m\), \(m\ge1\). Equivalent fixed-shape lattice balls give the same orders by inclusion. Assume the numbers \(e^{-Q_{ij}}\), \(1\le i\le j\le d\), are algebraically independent over the rationals. More generally it suffices to avoid the countable union of nontrivial determinant zero sets below. This is a full-measure residual condition in the positive definite cone. For any fixed metric with rationally independent upper triangular entries the determinant condition holds at all but countably many sampling times.

With the marks \(1,\cos\theta_i,\sin\theta_i\) for \(1\le i\le d\), the least selector length with \(h\ge1\) different elapsed lengths allowed is
\[
             \boxed{\quad
              \Theta_d\!\left(\max\left\{m^{d/(2d+1)},
                              \sqrt m\,h^{-1/(2d)}\right\}\right).
                   \quad}                                    \tag{SG1}
\]
The lower bound holds for any fixed trigonometric marks with uniformly bounded Fourier support, with constants depending also on that bound. The upper bound permits both ends positive, real self-adjoint selectors and positive selectors of the form \(U^*U\), with the same order and the stated schedule cap. In dimension four the unrestricted order is \(m^{4/9}\), and one common elapsed length costs \(\sqrt m\).

The arithmetic hypothesis belongs to the proof. In particular this statement alone does not cover a square metric in dimensions greater than one. A word has one elapsed length shared by all coordinates. Taking tensor products of variable-length one-dimensional selectors would generally use different lengths on different axes.


## SG3. Fourier paths and a determinant with different length gaps

For a path returning to input frequency \(x\), let \(s_i\) be its displacement at the \(i\)-th heat, \(1\le i\le l\). Its input-dependent multiplier after division by \(e^{-\sum s_i^\top Qs_i}\) is
\[
                   e^{-l x^\top Q x-2a^\top Q x},
                       \qquad a=\sum_i s_i .
\]
If each mark moves by at most \(D\) in sup norm and \(l\le L\), then \(\|a\|_\infty\le DL(L+1)\). Every diagonal entry is a combination of such functions. The even part of the diagonal is a combination of
\[
                     e^{-l x^\top Qx}\cosh(2a^\top Qx),       \tag{SG2}
\]
with \(a\) up to sign. This retains the required values at zero and the unwanted rows on a symmetric window, even if the original operator was not diagonal.

Conversely all (SG2) with \(\|a\|_\infty\le n\) can be implemented individually for any one chosen \(l\ge d(1+\lceil2\sqrt n\rceil)\). Use one excursion per coordinate of \(1+\lceil2\sqrt n\rceil\) heat slots with zero first and last displacement. The tent and successive maximum lowerings in review-chain §4.3 give every integral area up to \(n\), and reflection gives both signs. Concatenate the excursions at zero and pad by stationary heat steps. Each intervening shift is the unit or a coordinate character, available by complex linear combinations. Pair the whole path with its complex conjugate after the common scalar normalization. This gives a real signed list using the original real marks, heat at both ends and a real diagonal multiplier.

### A one-variable determinant specialization

For integer row vectors \(x\) and integer pairs \((l,a)\), any square minor of (SG2) is a Laurent polynomial over \(\mathbb Q\) in the variables \(e^{-Q_{ij}}\) with \(i\le j\). To show it is nonzero as a polynomial we are free to specialize the variables, even by a singular form. Take \(Q=t vv^\top\) for an integer vector \(v\), and write \(X=|v^\top x|\), \(b=|v^\top a|\). The resulting entries are
\[
                   e^{-tlX^2}\cosh(2tbX).
\]
Suppose the row integers \(X_1<\cdots<X_N\) are nonnegative and distinct. Order the groups by decreasing lengths \(l_1>\cdots>l_H\), with distinct nonnegative \(b\)'s in each length, all at most \(P\). Write \(r_j\) for the number of columns in the first \(j\) groups. If
\[
              (l_j-l_{j+1})X_{r_j+1}> 2P
                            \qquad(1\le j<H),                \tag{SG3}
\]
then the determinant is nonzero for all sufficiently large \(t\).

Indeed as \(t\to\infty\) the leading positive term in each entry has exponent cost \(lX^2-2bX\), with coefficient \(1/2\) if \(bX>0\) and one otherwise. The minimum total cost permutation is unique. If the first \(r_j\) rows are not assigned precisely the first \(j\) groups, swap a misplaced earlier row \(X\) and a misplaced later row \(Y\) across this boundary. The cost saved is at least
\[
               (Y-X)\big((l_j-l_{j+1})(X+Y)-2P\big)>0 .
\]
After every boundary is correct, within one length the unique optimum pairs the increasing rows with increasing \(b\)'s. Thus the leading determinant coefficient cannot cancel. This argument requires a gap only at the specified *boundary*, not between every pair of successive rows.

Set
\[
    B=2m+1,\qquad v=(1,B,\ldots,B^{d-1}),\qquad
    N=\tfrac12(B^d+1).
\]
Balanced base-\(B\) digits send the cube \([-m,m]^d\cap\mathbb Z^d\) bijectively onto the integers in \([-(N-1),N-1]\). Modulo simultaneous sign the rows correspond to \(0,\ldots,N-1\). On any area cube of radius \(n\le m\) the column projections likewise have distinct absolute values modulo sign, bounded by
\[
                        P=n\sum_{i=0}^{d-1} B^i .
\]
This specialization proves that the required Laurent minors are not identically zero. For any fixed positive form whose independent entries are rationally independent, distinct Laurent monomials restrict along its time ray to distinct real exponentials. The nonzero minor then has at most finitely many positive-time zeros by successive division and Rolle's theorem. There are only countably many choices of the integer data, so the exceptional times are countable. This argument for the time ray does not require taking a singular metric in the actual experiment.

## SG4. Proof of the tradeoff

**Lower bound.** Let \(H\le\min(h,L+1)\) be the number of elapsed lengths used and \(n=DL(L+1)\) rounded up. If \(n\ge m/4\), the claimed lower bound follows already for \(D>0\). Otherwise \(P<(N-1)/4\). Take every area in the cube of radius \(n\) modulo sign at every used length, a total of
\[
                  H\,M,\qquad M=\tfrac12((2n+1)^d+1)
\]
columns. If there were at least \(HM\) positive rows \(X>2P\), this square choice of unwanted rows would meet (SG3) for any distinct integral elapsed lengths. The generic determinant would be nonzero, so the even diagonal could not vanish there while taking value one at zero. Hence
\[
            m^d\ \lesssim_d\ H M
              \ \lesssim_{d,D}\ \min(h,L+1)(L+1)^{2d}.       \tag{SG4}
\]
The bounds include the constant-mark case \(n=0\). A length-zero list is multiplication and cannot select a nontrivial window. Solving both inequalities gives the lower bound.

**Upper bound.** Initially omit the requirement of a positive operator. Put
\[
 H=\min(h,\lceil m^{d/(2d+1)}\rceil),\qquad
 M=\lceil N/H\rceil .
\]
Choose the smallest \(n\le m\) for which the area cube modulo sign contains at least \(M\) points. Thus \(n\lesssim_d mH^{-1/d}\). Use groups of \(M\) columns, with just the last group shortened if necessary, up to the required total \(N\). The actual number of groups is at most \(H\). At a boundary after \(jM\) rows use length difference
\[
                       1+\left\lfloor\frac{2P}{jM}\right\rfloor .
\]
This meets (SG3) since row number \(jM+1\) has \(X=jM\). The total spread in elapsed lengths is bounded by
\[
       H+\frac{2P}{M}(1+\log H)
           \ \lesssim_d\ H+H^{1-1/d}(1+\log H)
           \ \lesssim_d\ H .
\]
The larger gaps needed near the origin therefore fit into a linear schedule. Set the shortest length to \(d(1+\lceil2\sqrt n\rceil)\), so all columns are realizable by the coordinate excursions above. The resulting square matrix is generically invertible, and interpolation of value one at zero and zero elsewhere gives the selector. Its cost is \(O_d(H+\sqrt n)\), which is bounded by (SG1).

For a positive operator, write the schedule spread bound as \(C_d H\), with \(C_d\ge1\) an integer. Start with \(\max(1,\lfloor(h-1)/(2C_d)\rfloor)\) in place of the original cap, retaining the cutoff at \(\lceil m^{d/(2d+1)}\rceil\). If the resulting \(H\) is one, squaring uses just one length. Otherwise the elapsed sumset of \(U^*U\) has size at most \(2C_d H+1\le h\), and the cost increases only by a dimension-dependent constant factor. This proves (SG1) in the positive case too.


## SG5. Partial ranks, including a sharp threshold for sublinear cost

Suppose only the first \(k\) coordinate pairs are measured, \(1\le k\le d\). More generally the allowed shifts can be a fixed lattice basis of a primitive rank-\(k\) sublattice, with both character orientations available. An integral basis change and fixed window inclusions reduce to the coordinate case and preserve the determinant genericity after excluding countably many additional exceptional sets. For the lower bound arbitrary marks supported on those first \(k\) directions are allowed, with fixed degree bound.

There are two different window questions. On the reached subspace from the constant, all input labels belong to that rank-\(k\) sublattice and all its characters are reachable by single steps interleaved with the shifts. The induced form is the restriction of \(Q\), so (SG1) holds with \(k\) in place of \(d\). On the **full** \(d\)-dimensional window, under the same genericity assumption on the entire form, the sharp cost is instead
\[
          \boxed{\quad
          \Theta_{d,k}\left(\max\left\{m^{d/(2k+1)},
                            (m^d/h)^{1/(2k)}\right\}\right).
                       \quad}                                 \tag{SG5}
\]
In particular, with unrestricted lengths, a sublinear selector exists on the full window exactly when \(d<2k+1\). At \(d=4\), one observed direction costs \(m^{4/3}\), two cost \(m^{4/5}\), three cost \(m^{4/7}\), and four cost \(m^{4/9}\). Even one fixed elapsed length suffices at the corresponding larger cost for any \(k\ge1\) in the generic metric. The higher-dimensional statement concerns selection of the zero mode. Partial observations alone do not enable shifts into every hidden direction.

**Proof.** We may suppose \(k<d\). Use the same determinant specialization, with an area bound \(n\) in the first \(k\) coordinates only. Write
\[
        B=2\max(m,n)+1,\qquad v_i=B^{i-1}\quad(1\le i\le k),
           \qquad P=n\sum_{i\le k} v_i.
\]
For the remaining coordinates use \(v_{k+j}=C(2m+1)^{j-1}\), with the integer \(C\) so large that \(C>4(P+m\sum_{i\le k}v_i+1)\). This encodes every row modulo simultaneous sign without collisions. Every row with a nonzero hidden coordinate has \(X>2P\). The projected areas remain distinct modulo sign and at most \(P\), independently of \(C\).

For the lower bound there are order \(m^d\) such high rows. The full area set in \(k\) dimensions gives \(O_k((n+1)^k)\) columns per length. If the number of columns were no larger than the number of high rows, (SG3) would certify independence there for arbitrary distinct integer lengths. As in SG4 this yields \(m^d\lesssim_{d,k,D}\min(h,L+1)(L+1)^{2k}\).

For the upper bound take
\[
 N=\tfrac12((2m+1)^d+1),\qquad
 H=\min(h,\lceil m^{d/(2k+1)}\rceil),\qquad M=\lceil N/H\rceil .
\]
Take the smallest \(n\) giving at least \(M\) areas modulo sign in the observed cube. Thus \(n\lesssim_{d,k}(m^d/H)^{1/k}\), without requiring \(n\le m\). The actual row integers need not be consecutive, but \(X_{jM+1}\ge jM\) still holds. Use the identical boundary gaps of SG4. If \(n\ge m\), then \(P/M=O_k(1)\). Otherwise
\[
              P/M\lesssim_k(m/n)^{k-1}\lesssim_{d,k}H^{1-1/k},
\]
since \(Hn^k\gtrsim m^d\ge m^k\). Thus the schedule spread is \(O_{d,k}(H)\) again. The \(k\) coordinate excursions and interpolation now give cost \(O_{d,k}(\sqrt n+H)\). Positivity is arranged as in SG4.

For \(k=0\) the only marks are constants. On a generic full torus the energies in the window are all different modulo simultaneous sign, by the same integer-polynomial test on their quadratic evaluations. Exact selection with constant marks therefore requires \(N\) distinct elapsed lengths by the positive-root count in SG1. It is possible with those \(N\) lengths and cost \(N\), and impossible with any smaller cap.


## SG6. Sharp transition when some directions are exactly invisible to the shifts

The previous generic partial model has no integral direction annihilated by every observed gradient of the energy. We now impose such a kernel of rank \(l\ge1\). Write the input frequencies as \((x,y)\), with \(x=(u,z)\in\mathbb Z^b\), \(u\in\mathbb Z^k\), \(z\in\mathbb Z^{b-k}\), and \(y\in\mathbb Z^l\). Thus \(d=b+l\) and \(1\le k\le b\). Measure the \(k\) coordinate pairs in \(u\). Use the form
\[
                Q(x,y)=Q_0(x)+2z^\top B y+Q_1(y)
\]
with arbitrary positive definite total matrix and generic coefficients among these free entries, in the same determinant sense as SG2. In particular the \(u,y\) cross terms vanish identically. Allow also the subclass \(B=0\) with \(Q_0,Q_1\) generic. Set
\[
                     E=\frac{(2m+1)^l+1}{2}.
\]
On the full cube a selector is impossible for \(h<E\). For every \(h\ge E\) its sharp length is
\[
       \boxed{\quad
          \Theta_{b,k,l}\left(\max\left\{ E,\
                   (m^b E)^{1/(2k+1)},\
                   (m^b E/h)^{1/(2k)} \right\}\right).
                   \quad}                                    \tag{SG6}
\]
The lower bound still allows arbitrary bounded trigonometric degrees in the \(u\) coordinates. The selectors can be real self-adjoint and have positive heat at both ends. For \(h\ge 2E-1\) the same order is possible with \(U^*U\) selectors. In particular a **single** exactly orthogonal hidden lattice direction precludes any sublinear selector on the full window, irrespective of how many additional oblique directions are present. This does not obstruct a sublinear selector on the reached window.

### Necessity and the two-scale determinant

Take the even diagonal as in SG3. Its terms have the form
\[
       e^{-j(Q_0(x)+2z^\top B y+Q_1(y))}
                      \cosh(2a^\top Q_0 x),                   \tag{SG7}
\]
where the area \(a\) is supported in the first \(k\) coordinates, and \(Q_0\) in a pairing denotes its matrix. At \(x=0\) every area factor is one. The distinct hidden energies number \(E\) since a generic \(Q_1\) separates all \(y\)'s up to sign. The root count of SG1 forces at least \(E\) lengths, so \(L\ge E-1\). This argument also applies without genericity with the actual distinct-energy count in place of \(E\).

To obtain the other lower bounds take all \(M\asymp_k(n+1)^k\) area columns modulo sign per length, with \(n=\lceil DL(L+1)\rceil\). If \(b=k\), the first lower bound alone implies (SG6): \(E\gtrsim m\) and \(h\ge E\). Suppose \(b>k\). Let \(H\) be the number of elapsed lengths in the proposed selector. If \(HM\le c m^b E\) for a sufficiently small fixed \(c\), sort the distinct lengths from largest to smallest into \(E\) groups, each of size at most \(\lceil H/E\rceil\). Assign one group to each of the \(E\) distinct hidden energies, in order from smallest to largest, choosing one representative \(y\) per sign pair. For each group select \(M\) times its number of lengths **distinct active rows** modulo simultaneous sign with \(z\ne0\). There are enough since \(H\ge E\), and their projections can all be taken above the area threshold by the specialization in SG5. Every row is unwanted. A row \(x\) may be reused at a different \(y\).

The resulting square determinant is a nonzero Laurent polynomial in the free entry exponentials. To see this, specialize \(B=0\), \(Q_1=sQ_1^*\) with distinct ordered hidden energies, and let \(s\to\infty\). The minimum cost of the hidden factor assigns to each hidden energy exactly the prescribed group of lengths. Indeed any inversion strictly increases the sum of length times energy, and the boundaries were chosen between complete sets of columns at one length. Consequently the leading coefficient, up to sign, is the product of the active square determinants. The same rank-one specialization of \(Q_0\) from SG5 makes **all** of these nonzero at one sufficiently large parameter, since the projected active rows are above threshold. This proves the assertion on the polynomial. Nonzero determinant rules out the proposed selector on the generic form, since the diagonal could not vanish on those rows. We have proved
\[
                    m^b E\lesssim H (L+1)^{2k},
\]
giving (SG6) after using \(H\le\min(h,L+1)\).

### Ordering the hidden and cross terms in the upper bound

Let \(V=2E-1\), and choose one representative of each active pair \(\pm x\), including zero. The **full** active row list has
\[
          N=\tfrac12((2m+1)^b+1)
\]
elements. Its **short** sublist consists of just those with \(z\ne0\). For \(B=0\) or \(b=k\) omit every short list in what follows.

At \(y=0\) take the full list. For each nonzero hidden pair \(\pm y\) take two rows \((x,\pm y)\) when \(z\ne0\) and just one otherwise. This represents all the required row data since simultaneous sign reversal always preserves (SG7), and both hidden signs agree when \(z=0\). For \(B=0\) only one hidden sign is needed on all rows. There are \(E\) full lists and at most \(E-1\) short lists. At each such list we will assign a consecutive-in-order block of distinct lengths and exactly as many columns as its rows. Blocks decrease strictly in length as the hidden energy increases. Within a nonzero pair \(\pm y\) assign the longer block to the full list, meaning that **each** of its lengths exceeds every length of the short block there.

To check the determinant, first specialize \(Q_1=sQ_1^*\) and take the leading coefficient as \(s\to\infty\), as in the lower bound. This separates the hidden energies but keeps both blocks for each \(\pm y\) together. If \(B\) is free, next put \(B=r B^*\) with \(z^\top B^*y\ne0\) for every relevant nonzero pair \(z,y\), and take the leading coefficient as \(r\to\infty\) in each such block pair. The negative cross terms come first, followed by the zero cross terms and finally the positive ones. The union of the negative and zero rows is **one full active list**, and the positive rows form **one short active list**. The allocation below takes account of the further sort within each list by cross-term magnitude.


In the case \(B\) is free and \(b>k\), choose \(B^*\) so that, for each fixed nonzero \(y\), distinct vectors \(z\) give distinct \(z^\top B^* y\) on the window, and equality of absolute values occurs only up to sign. Finitely many proper hyperplanes are excluded. Within each sign list the cross-term ties are now packets of size at most \((2m+1)^k\), one packet per \(z\) up to sign, including the zero packet for the full list. The slot allocation below never splits a tied packet between lengths. Thus the second sort really does continue **all the way to individual lengths**. Within one assigned length the rows are distinct active \(x\)'s modulo sign. Give it exactly as many distinct area columns as rows. The resulting single-length minor is nonzero under the active rank-one specialization of SG3 or SG5 by the one-length case of (SG3). This works even for a subset of active rows unrelated to an interval. It proves that the cross-term sorting, including its interior ordering, gives a nonzero leading coefficient. The block at \(y=0\) has no cross terms and uses the ordinary active interpolation of SG4 or SG5. For the subclass \(B=0\), use that same ordinary interpolation at each hidden energy. One active specialization works simultaneously for all of these finitely many minors. Large cross terms are used only for proving a Laurent determinant nonzero, with no positivity assumption on the auxiliary matrix.

### Schedule and area allocation

When \(E\le h<V\), first make a common-length selector on the active cube by SG4 or SG5 with \(h=1\), costing \(O(m^{b/(2k)})\). Its value off the slice \(y=0\) has the extra scalar \(e^{-j(2z^\top By+Q_1(y))}\) for its one length \(j\). Thus all rows with \(x\ne0\) still vanish. Multiply by a polynomial in the full heat step with constant term allowed, normalized to one at energy zero and vanishing at all \(E-1\) distinct positive hidden energies. This uses at most \(E\) elapsed lengths in the product and costs \(O(E+m^{b/(2k)})\), of the order (SG6) in this regime. Positive end steps are already present in the active list.

For \(h\ge V\) put
\[
     r=\min\left(\left\lfloor h/V\right\rfloor,\
           \left\lceil (m^b/V^{2k})^{1/(2k+1)}\right\rceil\right).
\]
If \(r=1\), the same common-length construction has the asserted cost: either \(h<2V\) or \(m^b\le V^{2k}\). Suppose \(r\ge2\). We have \(r\lesssim_{b,k,l}m^{b-k}\), since \(V\ge m\) and \(b>k\) in this regime. In each cross-term list partition the sorted packets into at most \(r\) consecutive groups of size \(O_{b,k,l}(m^b/r)\). Indeed take the first successive packets whose total reaches \(\lceil(2m+1)^b/r\rceil\), then repeat with those remaining. The last packet overshoots by at most \((2m+1)^k=O(m^b/r)\). Use a distinct single length per group. In a list without cross sorting, use the ordinary active interpolation with at most \(r\) groups as in SG4–SG5. A common area radius \(n\asymp_{b,k,l}(m^b/r)^{1/k}\) suffices for every group, enlarging its constant as needed. For the ordinary interpolation the added area choices need not all be used. Its length spread remains \(O_{b,k,l}(r)\) by (SG3)–(SG5).

Concatenate the length blocks in the required strictly ordered run, with at least one step of separation between blocks, starting the shortest length at \(k(1+\lceil2\sqrt n\rceil)\). There are at most \(Vr\le h\) lengths with total spread \(O_{b,k,l}(Vr)\). Every column is realizable. The determinant argument gives an interpolant of one at the origin and zero elsewhere. The total cost
\[
            O_{b,k,l}\big(Vr+(m^b/r)^{1/(2k)}\big)
\]
is of the asserted order by the definition of \(r\) and \(E\le V<2E\).

Finally for \(2E-1\le h\le C E\) with any fixed \(C\), square the first construction with \(E\) consecutive lengths. For larger caps use the bounded-spread argument of SG4, reducing the cap by a sufficiently large fixed factor before squaring. The reduced cap is at least \(E\) by choice of \(C\), and if it leads to the common-length construction that construction has spread \(E-1\). This proves the positive-selector assertion.


## SG7. One real mark suffices for the same sharp orders

Replace all the separate coordinate shifts by the unit and the single real trigonometric mark
\[
         M(\theta)=c_0+\sum_{i=1}^k
               \big(c_i e^{i\theta_i}+\overline{c_i}e^{-i\theta_i}\big),
                     \qquad c_i\ne0 .
\]
The sharp bounds SG1, SG5 and SG6 still hold. Require in addition the generic property that the entries of the observed \(k\times k\) principal block of \(Q\) are rationally independent on and above the diagonal. The existing generic hypotheses already allow this. The construction does not interpolate separate coordinate multipliers on the whole Hilbert space. It selects a **complete path up to simultaneous reversal of all its shifts**, leaving a common factor nonzero at the target. This works in the presence of hidden coordinates.

Subtract \(c_0\) using the unit. Write \(u_i\) for the observed coordinate vectors in the full lattice. At an input \(x\) and a path with successive signed shifts from \(\{\pm u_i\}\), let \(s_j\) be the displacement after \(j\) shifts, \(s_0=0\). Let \(H_j=\exp[-Q(x+s_j)]\) denote its one-step multiplier there, now using \(Q(v)=v^\top Qv\). Put \(R_j=H_j/H_{j-1}\). A Laurent polynomial in the \(R_j\)'s can be implemented on the entire path expansion simultaneously, after multiplying by a common monomial with every resulting exponent of every \(H_j\) positive. All summands then have the same elapsed length since each ratio is homogeneous of degree zero. This implementation uses only repeated applications of the single measured mark and positive heat gaps.

### A prefix that identifies the axes and relative signs

Take a fixed target prefix consisting of two passes through the list \(u_1,u_1,u_2,u_2,\ldots,u_k,u_k\). Its final displacement is \(s_*=4\sum_i u_i\). There is a fixed Laurent polynomial in its \(4k\) ratios killing every path except this prefix and its simultaneous negative, and nonzero on the target at input zero.

Here is the proof. For a proposed competing prefix the possible vectors of log ratios, with **real** initial input allowed, form an affine subspace with rational direction space. Indeed the input enters through \((Qx)_i\) on the observed coordinates with coefficients \(0,\pm2\). If the target vector at input zero does not belong, an integer normal separates it from this subspace. The corresponding Laurent monomial in the ratios minus its fixed competing value kills that competing prefix but not the desired vector. There are finitely many competitors to remove.

To see that no other competing prefix contains the vector, compare negative log ratios. A step \(\sigma u_a\) at displacement \(s\) has value
\[
                      Q_{aa}+2\sigma(Qx+Qs)_a .
\]
For two occurrences of the same competing axis, subtract their values after multiplying each by its own sign. The unknown input disappears and the coefficients of **all** entries of the observed block on the right are even integers. The target values on the left each have odd diagonal coefficient only at the corresponding target axis. Rational independence and reduction modulo two force the target axes at those two positions to be identical. As every target axis appears, the competing axes are consequently a permutation of the target ones.

In the first pass, a consecutive target pair on axis \(i\) cannot be matched by opposite signs, whose two ratios multiply to one. The sum of the target negative logs has strictly positive coefficient of \(Q_{ii}\) and is nonzero by rational independence. Equal signs give a difference of \(2Q_{aa}\), forcing \(a=i\). Write \(\sigma_i\) for those signs. The first step on axis \(i\) gives
\[
              \sigma_i(Qx)_i
                 =2\sum_{j<i}(1-\sigma_i\sigma_j)Q_{ij}.       \tag{SG8}
\]
In the second pass both signs at axis \(i\) must still be \(\sigma_i\). A first change there would negate the contribution from the two or three preceding increments of that same axis. By (SG8) no input term can alter the diagonal coefficient, so equality is impossible. Compare the first negative logs on axis \(i\) in the two passes. Their difference gives
\[
                    \sum_j(\sigma_i\sigma_j-1)Q_{ij}=0 .
\]
All signs agree. This proves the prefix assertion, and also shows that the target ratios at input zero pin the competing observed input components to zero.

### Any subsequent prescribed path avoiding zero

Following the prefix, prescribe any further shifts returning to zero at the very end, with no earlier visit to zero. Suppose the matched orientation is \(\sigma=\pm1\), the desired current displacement \(s\ne0\), and the actual one \(\sigma s\). The prefix ratios provide Laurent monomials times fixed constants
\[
                   Z_i=\exp[-2\sigma(Qx)_i]
\]
by the first occurrence of axis \(i\). For an actual next shift \(\sigma\tau u_i\), \(\tau=\pm1\), the corresponding ratio equals
\[
                   e^{-Q_{ii}-2\tau(Qs)_i} Z_i^\tau .
\]
For every undesired choice multiply the filter by the current ratio minus this prediction. It kills the first deviation. On the desired path at input zero each difference is nonzero. Indeed equality of the exponents would give \(Q(s+v)=Q(s+w)\) for distinct signed coordinate vectors \(v,w\). Rational independence forces equality of their outer products, hence \(s+v= \pm(s+w)\). For different axes the negative choice would force a half-integral coordinate of \(s\), and for opposite shifts on one axis it forces \(s=0\). Both are excluded. The common filter is nonzero at zero on both orientations.

A continuation of \(O_k(p)\) shifts therefore costs \(O_k(p)\) heat steps to clear. More explicitly each binomial has bounded total absolute exponent in the ratios, the prefix polynomial has fixed finite support, and each ratio uses just two adjacent heat slots. Taking the sum over factors of the negative exponent budgets at every slot, and then adding one at every slot, suffices. This sum is linear in the number of factors. Larger current heights affect only the numerical coefficients. In particular this is also a bound when a prefix ratio carries a power growing with the entire length.

### Restoring the interpolation columns

For a desired area radius \(n\ge1\) take \(p=\lceil\sqrt{2n}\rceil\). After the prefix make the excursion from \(s_*\) to \(s_*+p u_i\) and back for each \(i\), then return coordinate by coordinate from \(s_*\) to zero. All intermediate displacements satisfy the preceding condition. Use a common clearing monomial and write \(a_{\rm clear}\) for its vector area on the positive orientation. Its length is \(O_k(p)\). Add \(p\) heat steps on each excursion at arbitrary available heights above \(s_*\). For each coordinate separately the added height sum can be every integer from zero to \(p^2\). Thus a common length \(l_0=O_k(p)\) realizes every vector in
\[
      a_*+[-n,n]^k,\qquad
          a_*=a_{\rm clear}+kp s_*+n\sum_i u_i
\]
in observed coordinates. Pad at the final zero displacement to any length \(l\ge l_0\), without changing the filter or area.

For a prescribed clearing-and-wait monomial with powers \(d_j\), divide by its known constant \(e^{-\sum_j d_j Q(s_j)}\). This is the same on both surviving orientations. All mark factors on either closed path give the same strictly positive product of powers of \(|c_i|^2\). The Laurent filter on the positive orientation has value \(F(x)\), on the negative orientation \(F(-x)\), independently of the extra waits. Average the two choices \(a_*+a,a_*-a\), after the separate scalar normalizations. The result is (SG2) times the common real even factor
\[
               F(x)e^{-2a_*^\top Qx}
                    +F(-x)e^{2a_*^\top Qx},
\]
apart from the fixed mark factor. At zero both terms equal the same nonzero number. Thus all of the preceding interpolations remain valid with a final scalar normalization, including arbitrary elapsed lengths above the common \(O_k(\sqrt n)\) starting length. No intermediate coefficient is divided out at a nonzero input. The lists have heat at both ends and are self-adjoint as diagonal real multipliers.

On the reached space alone, after translating the measured angles each coefficient can be made real positive. The measured mark is then even under simultaneous reversal. Every observed cosine mode is reached: in the minimal power \(\sum_i|x_i|\) the frequency \(x\) has a positive coefficient and its energy projection on the observed subspace selects just the pair \(\pm x\), by genericity. As usual zero heat gaps and projections on each finite support are obtained by interpolation of positive powers. The reached space is exactly the even space on these \(k\) variables. For the lower bound discard rows of sup norm at most \(L+1\), since at larger frequencies a path cannot mix \(x\) and \(-x\). The proof of SG4 loses only a fixed fraction of the available rows in the regime \(DL(L+1)<m/4\), and otherwise the lower bound is immediate. Thus the reached-window law is (SG1) with \(d=k\) for this single scalar too.


## SG8. What holds at every positive definite form

There is also a lower bound independent of the arithmetic of \(Q\). In any dimension, for any fixed positive definite \(Q\) and any fixed trigonometric degree bound \(D\), a selector on the full cube needs
\[
                  L\gtrsim_{Q,d,D}
                         \max\{m^{1/3},\sqrt{m/h}\}.
                                                              \tag{SG9}
\]
With all coordinate shifts measured, **one common elapsed length costs exactly order \(\sqrt m\)** for every such metric. In particular there is no genericity assumption at fixed schedule cap \(h=O(1)\) for these orders. For unrestricted lengths when \(d>1\), (SG9) is weaker than the generic lower bound of SG2.

### A separated block argument

Use the unsymmetrized diagonal columns
\[
                       e^{-jQ(x)+2a^\top Qx},
         \qquad a\in[-n,n]^d\cap\mathbb Z^d,\qquad n\ge1 .
\]
The sign of \(a\) has merely been reversed. Suppose there are \(H\) distinct elapsed lengths \(j_1>\cdots>j_H\). We claim the columns for every one of those lengths are jointly independent on unwanted rows as soon as \(m\ge C_{Q,d} H n\).

For a sufficiently large positive integer \(R\) choose centers \(z_i=Rni e_1\), and take one block of rows \(x=z_i+b\) for \(b\in[-n,n]^d\cap\mathbb Z^d\) per center. These blocks are disjoint and avoid zero. Set \(s_i=Q(z_i)=R^2 n^2 i^2 Q(e_1)\) and choose real numbers \(w_i\) recursively so that
\[
       w_i-w_{i+1}=(j_i-j_{i+1})(s_i+s_{i+1})/2.
\]
Thus the lines \(w_i-j_i s\) meet their neighbors at successive midpoints and the \(i\)-th line dominates at \(s_i\).

Multiply column \((j_r,a)\) by
\(e^{w_r-2a^\top Q z_r-Q(a)}\)
and row \(x=z_i+b\) by
\(e^{j_i Q(x)-w_i-Q(b)}\).
The diagonal block is exactly
\[
                        G_{ba}=e^{-Q(b-a)} .
\]
All these finite symmetric matrices have smallest eigenvalue bounded below by a positive constant depending only on \(Q,d\). Indeed \(e^{-Q(v)}\) is the Fourier transform of a positive Gaussian probability density on the real dual vector space. Periodizing that density gives a continuous positive function on the dual torus with positive minimum. The quadratic form of \(G\) is the integral of the squared absolute value of the coefficient polynomial against this periodized density. Parseval proves the uniform bound.

For a row in block \(i\), a column in block \(r\ne i\) has scaled entry
\[
     G_{ba}\exp\big[(w_r-j_rQ(x))-(w_i-j_i Q(x))
                                  +2a^\top Q(z_i-z_r)\big].
\]
On this block \(|Q(x)-s_i|\le C_Q n^2(Ri+1)\). For large fixed \(R\) this is at most a quarter of either adjacent gap in the \(s\)'s when present. Thus every adjacent line comparison from \(i\) toward \(r\) costs at least \(c_Q R^2n^2\), since the length differences are at least one and the distance to the corresponding midpoint is at least that amount. The area term is bounded by \(C_Q Rn^2|i-r|\). Increasing \(R\), the off-block entries are at most \(G_{ba}\exp(-c'_Q R^2 n^2|i-r|)\). The absolute row and column sums of \(G\) are uniformly bounded by the lattice Gaussian sum. Consequently the off-block operator norm, by the row and column sum estimate, can be made smaller than the diagonal minimum eigenvalue, uniformly in both \(H\) and \(n\). This proves the independence claim.

Take \(n=\max(1,\lceil DL(L+1)\rceil)\), \(H\le\min(h,L+1)\). Were the claimed rows available, the diagonal combination vanishing there would vanish identically. Thus \(m\lesssim Hn\), giving (SG9). The proof does not require that each possible column actually occurs in the list.

### Common-length upper bound

Take every area in the input cube, \(n=m\), at one common length \(O_d(\sqrt m)\), using the separate shifts of SG3. The square evaluation matrix after removing the Gaussian row factors is \(\exp(2a^\top Qx)\). Scaling by \(e^{-Q(a)-Q(x)}\) gives exactly the invertible Gaussian matrix above. Interpolate the constant selector data, then average with the reflected multiplier to realize the real signed list. This gives the claimed upper bound and allows squaring for positivity.

### A term-count consequence in the generic unrestricted regime

In SG2, more generally whenever the area cube radius is \(o(m)\), a nonzero even diagonal selecting the full window needs order \(m^d\) distinct **occupied elapsed-length and signed-area pairs modulo simultaneous area reversal**. In fact if there were fewer than a small fixed multiple of \(m^d\), use exactly those columns and that many large unwanted rows with \(X>2P\), as in SG4. The determinant criterion applies without requiring equal block sizes. Conversely the interpolation there uses \(O_d(m^d)\) such pairs. This counts Fourier path types. One real mark may generate many paths in the expansion of one word, so this conclusion is not a lower bound on the number of written real summands.


## SG9. Sharp orders on generic rectangular tori

The generic theorem SG2 does not automatically restrict to diagonal forms. A second method proves **the same sharp tradeoff (SG1)** on rectangular tori of every dimension with generic inverse squared side lengths. Here generic means avoidance of countably many nonzero Laurent polynomials in the \(d\) diagonal exponentials. For any rationally independent positive diagonal entries before absorbing time, all but countably many choices of the common positive tick work. As before the lower bound only requires bounded mark degree. The upper construction uses the separate coordinate shifts.

The shared elapsed length cannot be tensorized across coordinates. Instead we make its univariate column space approach a coordinate subspace on a chosen interval of rows. Several such intervals will overlap. In the limit, at each row the available lengths suffice for induction in the remaining variables. These limits only witness nonzero finite determinants. The actual selectors are exact at their given time.

### Interval localization

Let \(Y\) be a consecutive set of positive integers with minimum \(T\), optionally preceded by one isolated zero. For a function \(F\) on the squared row positions, set
\[
                         D_j(y)=F(y^2)-j y^2 .
\]
On the positive rows suppose every consecutive difference of \(D_j\) has absolute value at least \(T\), with signs first positive then negative, allowing either segment to be empty. Take a top interval \(I\) consisting of the \(s\) highest positive-row scores, with gap at least \(T/2\) to the best remaining positive row. If all positive rows are selected that gap condition is vacuous. When zero is present suppose further that \(D_j(0)\le D_j(T)-T^2/2\) and \(D_j(0)\le\min_I D_j-T^2/4\). Assume \(T\ge100s\).

As \(t\to\infty\) the span on \(Y\) of the \(s\) columns
\[
                    e^{tD_j(y)+2t b y}
\]
with \(b\) consecutive integers centered at zero up to an offset of at most \(1/2\), tends to the coordinate subspace on \(I\). This means that after column operations the basis tends to the \(s\) corresponding coordinate vectors. A second allowed version replaces \(e^{2tby}\) by \(e^{-2tB_0 y}\cosh(2t(B_0+b)y)\) with a fixed integer \(B_0>s+1\). The prefactor here and \(e^{t F(y^2)}\) are common row scalings across the different lengths \(j\).

To see this, for a set \(J\) of \(s\) rows the logarithmic leading exponent of its minor, divided by \(t\), is
\[
       \sum_{y\in J} D_j(y)+2\epsilon\sum_{y\in J} y
                       +\sum_{\{y,z\}\subset J}|y-z|,
               \qquad |\epsilon|\le1/2,                       \tag{SG10}
\]
where \(\epsilon\) is the center of the \(b\)'s. This is the unique increasing pairing of powers and rows. The hyperbolic cosines have the same leading pairing, including a possible row at zero. Put \(P_I(y)=\sum_{z\in I}|y-z|\). The change of the last term from \(I\) to \(J\) is at most
\(\sum_y({\bf1}_J-{\bf1}_I)(y)P_I(y)\).
Indeed the quadratic remainder for a signed mass of total zero is nonpositive, by writing the distance as the integral of the squared difference of half-line indicators.

For explicit margins, write \(I=[a,b']\cap\mathbb Z\). The two endpoint potentials \(P_I(a),P_I(b')\) are equal to a common \(P_0\), and \(P_I\) is \(s\)-Lipschitz. Choose a threshold \(c=\min_I D_j-T/4\). On \(I\) the positive surplus \(D_j-c\) is at least \(T/4\) plus \(T\) times the distance to the nearer endpoint, by unimodality and the consecutive gaps. Outside on positive rows the deficit \(c-D_j\) is at least \(T/4\) plus \(T\) times the distance to \(I\) minus \(T\). Thus the added term \(P_I-P_0+2\epsilon(y-a)\) preserves the two strict signs, since on the interval its absolute value is at most \(s\) times the nearer-endpoint distance plus \(s\), and outside it is at most \((s+1)\operatorname{dist}(y,I)+s\). At the optional zero, if \(T\notin I\), use the strict outside bound at \(T\) and the loss \(T^2/2\), dominating the extra \((s+1)T\). If \(T\in I\), then \(a=T\) and the separate deficit \(T^2/4-T/4\) suffices directly. This proves that (SG10) is strictly largest on \(I\). Dividing by its minor, Cramer's rule for column normalization gives the coordinate limit.

There is always a choice of \(s\) equal to a specified positive count \(s_0\) or \(s_0+1\) giving the required gap, as long as \(s_0\le|Y\setminus\{0\}|\). Among any three successive scores in decreasing order, two lie on one monotone side of the peak, so their difference is at least \(T\). One of the two adjacent gaps is at least \(T/2\). At the end of the list one may take the entire interval. In particular the chosen set contains any prescribed interval of top rows if \(s_0\) counts every row with score at least its minimum.

### Lower bound by sparse overlaps

For diagonal forms, the unsymmetrized columns are tensor products over the coordinates. We prove by induction on \(d\) that on the high cube \(\lceil m/2\rceil\le x_i\le m\), all columns with arbitrary distinct lengths in a set of size \(H\) and all areas \(|a_i|\le n\) are independent generically whenever
\[
                  m\ge C_d(n+1),\qquad
                  H\le c_d(m/(n+1))^d .                     \tag{SG11}
\]
The positive constants \(c_d\) may be chosen small and \(C_d\) large. In dimension one this follows from (SG3) with signed linear powers instead of cosines, using \(4n\) in place of \(2P\) because the exponent labels range from \(-n\) to \(n\). Equivalently sort the signed powers directly, using the high rows to enforce the length order.

For the last coordinate assign each length a peak row, with larger lengths peaking earlier. Distribute the peaks as evenly as possible, for example by subdividing the row interval into \(H\) equal real pieces and rounding their midpoints to the nearest row. Choose the divided slopes of \(F(y^2)\) along successive positive rows to be nonincreasing half-integers, lying strictly between the lengths already assigned a peak and those still to peak. Thus \(D_j\) peaks at its assigned row and all its consecutive differences have modulus at least \((2y+1)/2\ge T\). This works with repeated peak positions and arbitrary gaps in the original length list.

For each \(j\) take a top interval of \(2n+1\) or \(2n+2\) rows with the separation proved above. Use all its corresponding power columns, enlarging the last-coordinate area list by one if needed to give a consecutive list centered at zero up to \(1/2\). It is enough to prove independence of this enlarged set. Each row lies in at most
\[
                       C\big(1+H(n+1)/m\big)
\]
of the intervals, since each contains its own peak and the peaks were evenly distributed. For \(d\ge2\) this obeys the inductive budget \(c_{d-1}(m/(n+1))^{d-1}\) by choosing \(C_d,c_d\) appropriately.

Choose the first \(d-1\) diagonal variables satisfying the finitely many required lower-dimensional independence tests for these overlaps. Send the last diagonal parameter to infinity and normalize inside each last-coordinate group as in the interval argument, making the common row scaling only once. At the limit the spanning columns at any last-coordinate row are exactly the lower-dimensional columns for the lengths whose intervals contain that row. They are independent by induction. Since distinct rows are a direct sum, all limiting columns are independent. Therefore the same holds at some finite parameter and a maximal minor before normalization is a nonzero Laurent polynomial. This proves (SG11). Applying it to the diagonal of a proposed selector, with \(n=\lceil DL(L+1)\rceil\), gives the lower bound of SG2. If the size condition on \(m\) fails the square-root lower bound already suffices.


### Upper bound by covering every row with an interval of lengths

We first prove the following spanning statement, which allows more columns than rows. Take any positive integer \(p\), \(T=1000p\), and \(Y=\{0\}\cup\{T,\ldots,m\}\). With a consecutive run of
\[
                         R_d\le C_d(1+m/p)^d
\]
elapsed lengths, and nonnegative integer areas at most \(30p\) per coordinate, the product columns
\[
               \prod_{i=1}^d e^{-j t_i x_i^2}
                          \cosh(2t_i a_i x_i)
\]
span every table on \(Y^d\) for generic positive diagonal parameters \(t_i\). Any prescribed starting length works. The assertion is trivial if \(T>m\), and in dimension zero take one length.

Suppose \(R=R_{d-1}\) lengths suffice for the first \(d-1\) coordinates. Partition the positive rows of \(Y\) into consecutive blocks of at most \(p\) rows, starting at \(y_i=T+ip\), \(0\le i<J\). Assign to block \(i\) the \(R\) consecutive lengths starting at
\[
                     j_i=j_{\min}+3R(J-1-i).
\]
The zero row has its own group of \(R\) consecutive lengths starting at \(j_0+3R\). All these lengths fit a single run of at most \((3J+1)R\), leaving unused lengths where convenient. This gives the claimed bound recursively.

Choose the divided slope of \(F\) from \(y^2\) to \((y+1)^2\) when \(y\) is in block \(i\) equal to \(j_i-R+1/2\), and use divided slope \(j_0+2R-1/2\) from zero to \(T^2\). For any \(j\) assigned to block \(i\), the positive-row score \(D_j\) peaks at \(y_i\). Its drop to the last row of that block is at most \(5R y_i p\), since on the block the divided slope has modulus at most \(2R\). At an earlier positive row \(y<y_i\) the loss from the peak is at least \(R(y_i^2-y^2)\), by the preceding slopes. Hence at most \(6p+1\) positive rows have scores at least the block minimum. The loss from the peak to zero is at least \(R y_i^2\), so the isolated zero conditions in the interval argument hold even when the high interval contains \(T\). If one extra row needs to be admitted for the score gap, its score is no smaller than the previous minimum minus \(T/2\). Thus the zero condition still holds and the length of every localization interval is at most \(6p+2\). For the lengths assigned to zero the unique maximum is zero. Use one column per such length in the last coordinate.

Use the hyperbolic-cosine version of localization with the same offset \(B_0=10p\) for every last-coordinate group and the corresponding common row scaling. Choose the first \(d-1\) parameters so the finitely many required lower-dimensional row-rank assertions hold. As the last parameter tends to infinity the last-coordinate spaces become coordinate subspaces containing each assigned block, or just the zero row. Every last-coordinate row now has at least one assigned set of \(R\) consecutive lengths. It therefore receives a spanning family for all the first \(d-1\) coordinates, independently of all other rows. This proves full row rank at the limit and at some finite parameter, hence nonvanishing of a maximal Laurent minor. Column operations in this argument act inside a fixed length and are used solely for checking rank.

Interpolate one at the origin and zero on the rest of \(Y^d\). Multiply by the product over coordinates of polynomials in \(\cosh(2t_i x_i)\), each normalized at zero and zero at every omitted positive row on that axis. The degree per coordinate is at most \(T\). By Chebyshev multiplication the resulting area requirement is \(O(p)\) on each axis. These even product columns are averages of (SG2) over independent area sign choices since \(Q\) is diagonal, so coordinate excursions give them at every length above \(C'_d\sqrt p\). The cost is \(O_d(\sqrt p+(1+m/p)^d)\).

Finally let \(H=\min(h,\lceil m^{d/(2d+1)}\rceil)\). For \(H\) above a sufficiently large dimension-dependent constant take \(p=\lceil C''_d m/H^{1/d}\rceil\) with \(C''_d\) large, making \(R_d\le H\). For bounded \(H\) use the common-length interpolation of SG8. This gives exactly the upper order in (SG1). The consecutive run permits positivity by the half-cap argument of SG1. All parameter assertions require only countably many nonzero minors, proving the stated genericity and sampling-time qualifications.



### A single mark in the rectangular case

In SG9 even one mark of the form in SG7, with \(k=d\), suffices. Take diagonal entries rationally independent, which is another full-measure condition. Repeat the first two passes in SG7. The parity argument and the adjacent pair tests still pin the correct axis because the diagonal variables alone distinguish them. Equation (SG8) now says \((Qx)_i=0\) for every observed axis at a prefix matching the target at zero. In the second pass the two signs of each axis remain those chosen there in the first pass. Signs on different axes need no longer agree. The prefix Laurent test using real-input log-ratio images thus retains all \(2^d\) independent coordinate orientations and rejects every other prefix.

Use the same positive-height continuation as SG7. During each excursion all axis heights are positive. In the final descent the active axis always has positive height immediately before its step. A step on a wrong axis cannot have the desired ratio at input zero since the negative log is an odd integer multiple of a different diagonal entry. A wrong sign on the right axis cannot have the desired ratio there since that height is nonzero. Thus the same prediction factors, using each axis's own initial orientation, preserve precisely the independently reflected choices. They are nonzero at zero. After centering the attained areas at \(a_*\), average over all independent sign choices for the offset from \(a_*\). The output is
\[
     e^{-jQ(x)}\prod_i\cosh(2t_i a_i x_i)
\]
times a common, coordinatewise even real factor independent of \(j,a\). Each orientation contributes the same nonzero value to that factor at zero since the heat and ratio values there are unchanged by individual axis reflections. This implements SG9 at the same cost. On the reached space the independent coordinate parities identify the product cosines after shifting the origin on each axis. Their minimal-length rising paths have positive coefficients and a single energy projection selects their coordinatewise frequency magnitudes. For the reached lower bound in SG9 the high rows have all coordinates larger than the path displacement bound when the nontrivial lower-bound argument is needed, so distinct sign choices cannot mix. The same order follows there as well.

## SG10. Orthogonal hidden factors without arithmetic assumptions

One special case of the partial-observation question is exactly solvable even with arbitrary spectral multiplicities. Use a product of a \(k\)-torus with separate coordinate shifts and an unmeasured \(l\)-torus, \(l\ge1\), with **any** two positive definite inverse metrics on the blocks and zero cross block. Let \(E_m\) be the number of distinct hidden energies on its radius-\(m\) cube, including zero. The least possible number of elapsed lengths is exactly \(E_m\), and for every feasible cap the least cost is \(\Theta(E_m)\). The constants may depend on the metrics and dimensions.

Indeed restricting the diagonal to the visible input zero gives the positive-root lower bound of SG6. In particular \(E_m\ge m+1\) by a single hidden coordinate. Conversely combine the common-length construction of SG8 on the visible block with the polynomial killing all the positive hidden energies, as in the first upper bound of SG6. This uses at most \(E_m\) elapsed lengths and costs \(O(E_m+\sqrt m)\). The bound depends on the number of distinct energies, not the hidden dimension or the total hidden multiplicity. On an unobserved single circle it gives exact minimal length count \(m+1\), while \(l\) generic hidden directions with a general positive definite hidden form give order \(m^l\). No statement here assigns this hidden-window cost to the reached quotient, where those inputs are absent.
