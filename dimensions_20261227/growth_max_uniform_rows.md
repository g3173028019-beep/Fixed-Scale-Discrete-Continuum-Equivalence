# A common extreme jump forces uniform line sparsity

27 December 2026. This extends [GU6](growth_max_uniform_stencil.md) for rectangular tori, allowing arbitrary bounded observed phases. Only the positive-gap identities are used. Complex arguments below denote complexification of the two real phase coordinates.

**Theorem GU8.** Work in the setting of GU6 at \(n=d+1\) with a common exposed displacement and diagonal torus energy \(K\chi_p=\prod_i\eta_i^{p_i^2}\chi_p\), \(0<\eta_i<1\). Then there is a common finite \(T\) such that **every coordinate line of frequencies in every row** has at most \(T\) nonzero entries. For a circle in \(\mathbb Z^2\) this forces uniform Fourier sparsity, contradicting GU6. Thus no uniform finite stencil on the plane can realize even the first circle phase at all positive gaps, irrespective of how many values occur in that phase or in the transition law. Section 4 removes all remaining alphabet and support-size hypotheses for rational metric shape in arbitrary dimension.

For \(d>1\) a bound on each line does not by itself give a bound on the total support. The theorem therefore supplies a further necessary condition there. The constructions GU and GUS avoid a common exposed displacement.

## 1. A polynomial relation with controlled degree

Use the rows \(h_x=U^*(\mathbf1_x/w_x)\) of C6 as torus \(L^2\) functions, with \(z_i=\chi_{e_i}\). Their Fourier supports correspond to those in GU6 under conjugation or negation, which preserves the line question. For each \(i\), the defects \((\zeta_i(x)-z_i)h_x\), for \(\zeta_i(x)\) the corresponding transported phase, satisfy \(P d=0\) by the adjoint multiplication identity with the conjugate input letter. Thus on any lattice cube of radius \(C_0 R\), the defects span a space of dimension \(q\le C R^d\) by (80) of GU6. Here and below constants are allowed to depend on the fixed chain and the fixed choice of \(C_0\).

Suppose \(F_j\), \(1\le j\le J\), are in the linear span of the rows in this cube and \(J>C R^d\). Then
\[
                          \sum_j c_j(z_i) F_j=0                     \tag{86}
\]
with univariate polynomials not all zero and with degrees bounded by \(C' (1+R)^{2d+1}\). To see this let \(m\) be the number of sites in the cube. Multiply all rows by \(\prod_x (\zeta_i(x)-z_i)\), a nonzero polynomial, to put them in the span of the \(q\) fixed defects with polynomial coefficients of degree at most \(m-1\). The resulting \(q\times J\) polynomial matrix has a nonzero null column vector with degrees at most \(qm\): take a largest nonzero minor and one additional column, then use the determinant formula for a column dependence over \(\mathbb C(z_i)\), clearing this minor. The zero-matrix case has a constant dependence. Cancel the common polynomial almost everywhere. Its zero set on the torus has measure zero, even for arbitrary values of \(\zeta_i(x)\). This proves (86).

## 2. Two recurrences for one frequency line

Fix the first coordinate, writing \(p\in\mathbb Z\) for it and \(b\in\mathbb Z^{d-1}\) for the remaining fixed coordinates. Put \(\eta=\eta_1\) and \(a_p=\widehat h_x(p,b)\). All bounds below are uniform in \(x,b\).

For a large integer \(R\), a time \(t\in[AR,(A+1)R]\) and \(0\le s\le R^2\), we can obtain row combinations whose slices isolate the one-variable Fourier series
\[
                 F_{t,s}(z)=\sum_{p\in\mathbb Z}
                      a_p\,\eta^{t p^2+2sp}\, z^p .                \tag{87}
\]
Here \(A\) is a fixed integer, for example \(A=4d+7\). More precisely, for every \(v\in\mathbb N_0^{d-1}\), \(|v|_1\le R\), the row combination has slice at \(b+v\) equal to (87), and slices at every other \(b+v'\) in this list equal to zero. The empty coordinate list when \(d=1\) contributes one slice.

Indeed, equation (3) of [C6](../reconstruction_20261226/dimension_count_flat.md) realizes on a row, up to a nonzero scalar, a length-\(t\) heat factor, a Laurent monomial in \((\eta_i^{2p_i})_i\), and a prescribed frequency shift. Use a zero-endpoint block of length \(4dR\) to attain every exponent vector with sup-norm at most \(4R^2\), then a block of \(5R+1\) positions producing shift \((0,v)\) with zero weighted sum, as in C6. Pad at the beginning of the application order by pure heat before the zero-endpoint block to give exactly \(t\) steps. Choose exponent \(s\) in the first coordinate. In each remaining coordinate interpolate on the \(2R+1\) integers about \(b_i\) to select \(b_i\), by a polynomial of degree \(2R\) in \(\eta_i^{2p_i}\). This selects precisely the required slices after shifting, and the fixed heat factor depending on \(b\) is a removable scalar. The row-span property of C6 puts all these combinations in the cube of radius \(C_0R\) about \(x\), choosing \(C_0\) large enough for the jump range and \(A\).

There are \(\binom{R+d-1}{d-1}\) endpoint choices. First take a fixed sufficiently large \(R_0\) and use only \(t_0=AR_0\), with \(s=0,\ldots,R_0^2\). These give more than \(C R_0^d\) combinations. Relation (86) on all the combinations can be restricted to a slice on which its polynomials are not all zero, because different endpoint choices have disjoint tested slices and multiplication by \(z_1\) preserves each slice. It gives a nontrivial polynomial-coefficient relation on the \(F_{t_0,s}\). Comparing the coefficient of \(z^p\) and dividing by \(\eta^{t_0p^2}\) gives
\[
           \sum_{j=0}^{L_0} A_j(\eta^p)\,a_{p-j}=0 .               \tag{88}
\]
The \(A_j\)'s are Laurent polynomials, since a term of degree \(j\) from the polynomial multiplying \(F_{t_0,s}\) contributes a scalar times \(X^{2(s-t_0 j)}\) with \(X=\eta^p\). Different \(s\)'s give different exponents at fixed \(j\), so at least one \(A_j\) is nonzero. By a shift of \(p\), arrange that \(A_0\) and \(A_{L_0}\) are nonzero polynomials. Both \(L_0\) and all absolute exponents are bounded by a fixed constant \(B_0\) independent of the chosen line and center, by (86). If \(L_0=0\), the number of nonzero \(a_p\) is bounded already by the polynomial root bound.

Assume \(L_0\ge1\). Now fix \(R\) sufficiently large compared with \(B_0\) and use **all** \(AR\le t\le(A+1)R\) with \(0\le s\le R\). These again give more than \(C R^d\) combinations. Apply (86) and the same slice test, and let \(t_*\) be the smallest time with a nonzero coefficient polynomial on that slice. Divide the relation by \(\eta^{t_*p^2}\) to get
\[
           \sum_{j=0}^{L_1} B_j(X,Y)\,a_{p-j}=0,
                      \qquad X=\eta^p,\quad Y=\eta^{p^2}.         \tag{89}
\]
The \(B_j\)'s are sums of scalar multiples of \(Y^{t-t_*}X^{2(s-tj)}\), with \(L_1\) and all exponents bounded in terms of the fixed \(R\). At \(Y=0\) at least one \(B_j(X,0)\) is nonzero by the distinct \(s\)-exponents. Let \(j_*\) be the largest such \(j\). For \(j<j_*\) the order at \(X=0\) of the ratio \(B_j(X,0)/B_{j_*}(X,0)\) is at least
\[
                         2t_*(j_*-j)-2R,                            \tag{90}
\]
including infinite order for a zero numerator. The large slope \(t_*\) will make this dominate every loss in using (88).

## 3. A determinant that cannot vanish at arbitrarily many indices

Regard \(X,Y\) temporarily as independent variables. For a fixed integer \(p\), use the length-\(L_0\) state vector
\[
                 v=(a_{p-j_*-i})_{0\le i<L_0}.
\]
By (88), any shifted length-\(L_0\) state a distance \(k\) forward or backward is a matrix over \(\mathbb C(X)\) times \(v\), valid away from the finitely many zeros of the denominators at \(X=\eta^p\). Each step solves for a new entry by division by a translate of \(A_0\) or \(A_{L_0}\). Substitution \(X\mapsto\eta^c X\) does not change the Laurent exponent bound. Thus every entry of the \(k\)-step state matrix has pole order at zero at most \(2B_0 k\), using the identity for a zero displacement. All numerator and denominator degrees needed for \(0\le k\le L_1\) have a uniform finite bound, by the fixed number of operations with these bounded Laurent degrees.

Use (89) at \(p-i\), \(0\le i<L_0\), replacing \((X,Y)\) by \((\eta^{-i}X,\eta^{i^2}X^{-2i}Y)\), and express all shifted states as above. This gives a square system \(M(X,Y)v=0\). At \(Y=0\) the \(j_*\)-term in row \(i\) is exactly \(B_{j_*}(\eta^{-i}X,0)\,v_i\). The larger \(j\)'s are absent there. After division of row \(i\) by that leading scalar, all smaller \(j\)'s have entries vanishing at \(X=0\), since (90) loses at most \(2B_0(j_*-j)\) and \(t_*>B_0+R\). Thus the normalized matrix at \(Y=0\) tends to the identity as \(X\to0\). In particular the determinant of the original system is a nonzero rational function, polynomial in \(Y\), with no denominator depending on \(Y\). Clear the state denominators and Laurent powers. The result is a nonzero polynomial \(D(X,Y)\) of uniformly bounded degree, with a uniformly bounded number of exceptional \(X\)'s from the state denominators.

For completeness, a nonzero polynomial of bounded degree has only a uniformly bounded number of zeros along
\[
                            (X,Y)=(\eta^t,\eta^{t^2}),
                               \qquad t\in\mathbb R .
\]
After taking real or imaginary part with nonzero coefficients, this is a sum of distinct exponentials \(e^{a t^2+b t}\) with real coefficients. More generally, sums of \(m\) such terms with polynomial amplitudes of degree at most \(D_0\) have a zero count bounded in terms of \(m,D_0\) alone. They cannot vanish identically: choose the largest exponent pair lexicographically and compare at \(+\infty\). Divide by the first exponential and differentiate \(D_0+1\) times to remove its amplitude. Each remaining amplitude is nonzero and of degree at most \(2D_0+1\), since its exponent after division is a nonconstant real linear or quadratic polynomial. Induction on the number of terms and Rolle's theorem give the bound, starting with an ordinary polynomial. This argument counts distinct real zeros and applies in particular at integer \(t=p\).

Except at a uniformly bounded number of integers \(p\), (89) therefore forces \(v=0\), in particular \(a_{p-j_*}=0\). The number of nonzero entries on the line is uniformly bounded. Repeat for every axis. This proves GU8. \(\square\)

All rational functions in this proof are finite algebraic elimination devices for one row. There is no assumption of a common coefficient field, or of any regularity or finite alphabet for the probes.

## 4. A full fixed-stencil obstruction for rational metric shape

**Theorem GU9.** Suppose the quadratic form in the visible character basis is \(Q(p)=c\,p^\top A p\), where \(c>0\) is arbitrary and \(A\) is positive definite and rational. At \(n=d+1\) **no common exposed displacement is possible**, with no sparsity or finite-image assumption on the probes. In particular this applies to the first phases of the square four-torus on the five-dimensional lattice. The obstruction is sharp in comparing common support with the variable longer moves of GU and GUS, which can contain every nearest-neighbor edge.

**Proof.** Absorb a denominator of \(A\) into \(c\) so \(A\) is integral. Write \(S_v\) for multiplication by \(\chi_v\) in the torus row representation. We first extend (86) to polynomials in **any fixed integral direction** \(z=\chi_v,\ v\ne0\). For each \(v\) written as a word in signed coordinate indices, form \(\zeta_v(x)\) by multiplying the corresponding transported labels. The defect
\[
                         (\zeta_v(x)-\chi_v)h_x
\]
is a sum of \(|v|_1\) terms, each a scalar depending on \(x\) times a fixed character times a single signed coordinate defect at \(x\). This follows by telescoping the difference of the two products. The two signs of each coordinate defect obey (80). Hence the span on a cube of radius \(C_0R\) has dimension \(O_v(R^d)\) even though the product defect need not be killed by \(P\) itself. The proof of (86) works with \(\chi_v\) as its variable since every nonconstant character is Haar-distributed. There is no division by a probe value here.

We prove by induction on \(r\), \(1\le r\le d\), that for each fixed rational linear \(r\)-plane \(V\subset\mathbb R^d\), the number of nonzero coefficients of any row on **any translate** of \(V\) has a common finite bound. Constants may depend on \(V\) but not on the translate or the site. For a nonempty lattice slice write the translate as
\[
                    \{p:Np=b\}
\]
for a fixed integral matrix \(N\) of rank \(d-r\) and an integral \(b\). Let \(v\) be a primitive integral vector in \(V\). Multiplication by \(\chi_v\) preserves each slice.

Here is the slice version of the word construction in §2. Choose \(d-r\) fixed integer vectors whose \(N\)-images are independent. Take all shifts \(u\) that are nonnegative combinations of these vectors with coefficient sum at most \(R\); there are \(\binom{R+d-r}{d-r}\) and their \(Nu\)'s are distinct. For each shift the output slice \(Np=b+Nu\) can be isolated among these tests by an input diagonal filter that selects \(Np=b\) among all \(Np=b+Nu'-Nu\). Indeed for each row vector \(l\) of \(N\) choose a positive integer \(D_l\) such that \(D_l A^{-1}l^\top\) is integral. The Laurent monomial with this exponent evaluates, in the variables of C6, to
\[
                     \exp(-2cD_l\,lp).
\]
Interpolate on the \(O(R)\) consecutive possible integer values of \(lp\) about its prescribed value, and multiply over the rows. The exponents used are \(O_V(R)\), with constants allowed to depend on the chosen fixed matrix and vectors. This works at arbitrary offsets \(b\).

In addition to this selector, one may prescribe a monomial of exponent \(s\in\mathbb Z^d\), \(\|s\|_\infty\le C_V R^2\) for any preassigned fixed \(C_V\). The zero-endpoint and zero-weighted-sum blocks of C6 still require only \(O_V(R)\) positions: increase the zero-endpoint block parameter by a fixed factor to cover the sum of these exponent boxes, and increase the other block for the fixed maximum shift length divided by \(R\). Thus any \(t\in[A_1 R,(A_1+1)R]\) is available with fixed sufficiently large integer \(A_1\). The result on the selected input slice, translated by \(u\), has coefficients
\[
                   \widehat h_x(p)\exp[-tQ(p)-2c\,p^\top A s],
                       \qquad Np=b .                              \tag{91}
\]
The other tested slices vanish. All these vectors lie in the row span of a cube of radius \(O_V(R)\). After a polynomial relation over \(\chi_v\), restriction to one tested slice still selects only its own shift group. Remove its fixed translation.

**Base case \(r=1\).** The slice is \(p=p_0+jv,\ j\in\mathbb Z\). Take \(s=lv\) with \(0\le l\le R^2\) for the first family, and \(0\le l\le R\) with the full time interval for the second. The number of shifts has order \(R^{d-1}\), so the same two dimension comparisons as in §2 hold. With \(\eta=e^{-Q(v)}\), (91) differs from (87) by a removable scalar and the linear factor \(\exp[-2ct j\,p_0^\top A v]\). In the first recurrence one divides this common factor out together with \(\eta^{t_0 j^2}\); each shift only contributes an additional nonzero scalar. In the second recurrence use
\[
            X=\eta^j,\qquad
            Y=\eta^{j^2}\exp[-2cj\,p_0^\top A v] .
\]
On shifting \(j\) to \(j-i\), \(Y\) is again multiplied by a nonzero scalar times \(X^{-2i}\). Nothing in the degree bounds, order comparison (90), or the determinant argument changes. In the zero count, the quadratic coefficient still distinguishes powers of \(Y\) and the linear coefficient distinguishes powers of \(X\) at equal \(Y\)-degree. Thus the zero bound is uniform independently of \(p_0\). This proves the line assertion for each fixed rational direction.

**Inductive step \(r\ge2\).** In (91) use one time \(t=A_1R\). Choose fixed integral vectors \(s_1,\ldots,s_r\) for which \(p\mapsto(p^\top A s_i)_{i=1}^r\) has rank \(r\) on \(V\); for example choose independent integral vectors of \(V\). Take \(s=\sum_i k_i s_i\), \(0\le k_i\le R^2\). The number of vectors including tested shifts grows as \(R^{d-r+2r}=R^{d+r}\), strictly faster than the number \(O_V(R^{d+1})\) of sites in the containing cube. Thus in this step an ordinary dependence over **constants** suffices. Take a sufficiently large fixed \(R\) and restrict a nontrivial dependence to one of the tested slices with nonzero coefficients. Remove its common translation. Cancel \(\widehat h_x(p)e^{-tQ(p)}\) at each occupied point on the original slice. We obtain the same identity at all those points,
\[
          \sum_{k} a_k \exp\!\left[-2c\,p^\top A
                                      \Big(\sum_i k_i s_i\Big)\right]=0,
                                                                    \tag{92}
\]
where the \(a_k\) are not all zero. The exponent functionals are distinct on \(V\), and belong to a fixed finite list.

Let \(B\) be the number of possible terms in (92). If there is only one nonzero term there are no occupied points. Otherwise, at any zero a term largest in modulus has another term of modulus at least its own divided by \(B-1\). For that ordered pair \(k,k'\), the integer
\[
                  p^\top A\sum_i(k_i-k'_i)s_i
\]
is confined to an interval of length \(\log(B-1)/(2c)\), by taking log magnitudes. The offset depends on the coefficients, but the number of possible integer values does not. Each value cuts out a translate of a rational \((r-1)\)-plane in \(V\) since the functional is nonzero there. The possible directions belong to a fixed finite list. The induction hypothesis therefore bounds the total number of occupied points, uniformly over the coefficients, slice and site. This proves the induction.

Taking \(V=\mathbb R^d\) forces uniformly finite Fourier support of the rows. This contradicts GU6. \(\square\)

**Corollary GU10.** For rational metric shape, even without a common exposed displacement, every realization with a uniform \(O(R^{d+1})\) support-ball bound has each row's Fourier support contained in the union of a uniformly bounded number of affine rational lines, drawn from a fixed finite list of directions. The translates may depend on the row. Indeed the inductive step of §4 uses only the dimension bound on the row span in a graph ball of radius \(O_V(R)\). Stop the subdivision by rational hyperplanes at \(r=1\), before using the common-jump argument. The same reasoning with an \(O(R^{d+s})\) bound for an integer \(1\le s\le d\) stops at affine \(s\)-planes. More generally, a bound \(o(R^{d+s+1})\) suffices to stop at \(s\)-planes for \(0\le s<d\), since the strict comparison \(R^{d+r}\) against the ball bound is needed only when \(r\ge s+1\).
