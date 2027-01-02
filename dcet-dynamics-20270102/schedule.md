# When exact addition of elapsed times permits an infinite placement

The answer for a local stationary hidden semigroup is controlled by an integer-valued additive function of the allowed gaps. This condition is forced even for directed kernels and without any stationary concentration. For the spectrally local heat models below it also suffices, in the original number of placement coordinates. In particular, imposing the hidden addition law on any interval rules out the nonconstant ordinary heat examples of [RZ](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/realization.md). Pairwise commutation alone has a different answer.

For the continuum targets in §4 on a compact positive schedule, the exact existence criteria are as follows. Every row of the table concerns one common stationary hidden model.

| Required dependence of hidden steps | Necessary and sufficient condition on gaps |
|---|---|
| Arbitrary | Bounded positive integer weights with equal sums on equal elapsed totals |
| Borel | Such weights can be chosen Borel |
| Continuous | Continuous probability polynomials of bounded degree, zero constant term and equal products on equal elapsed totals |

Sections 5 and 6 separate all three requirements on compact perfect schedules of Hausdorff dimension zero. Section 3 gives a different conclusion for an interval and arbitrary continuous periodic-block ergodic tables. There the local model reduces to a finite one and the Borel moduli in the earlier finite tests can be eliminated.

For the dynamics inverse, start with §§7–9. Periodic factors of a Cantor action can decide Borel placement. At the other extreme, SU realizes all compact metric dynamics by closed restrictions of one fixed zero-dimensional schedule on the four-torus. A single two-reading probability function then determines the encoded map up to oriented conjugacy. The schedule is part of the input carrying that information.

## 1. The exact schedule obstruction

Let \(S\subset(0,\infty)\) be nonempty. Write \(H=\langle S\rangle_{\mathbb Z}\) and let \(D\) be the semigroup of nonempty finite sums from \(S\). A **bounded integer grading** means a homomorphism
\[
    h:H\longrightarrow\mathbb Z,\qquad 0\le h(s)\le M
                      \quad(s\in S)
                                                        \tag{SG1}
\]
for some finite \(M\). It is **positive** if \(h(s)\ge1\) at every allowed gap. Equivalently, give the generators bounded nonnegative integer weights, requiring equal weight for any two lists of equal total. This criterion concerns the schedule alone. Borel regularity, when requested, means relative Borel measurability on \(S\), or on \(D\) if the entire elapsed-time family is required to be Borel.

For compact \(S\) the two Borel requirements are equivalent, both for gradings and for additive matrix families. Each length-\(l\) sumset is compact, and one can take the first eligible length at each elapsed time. Choose a Borel decomposition from the compact fibers of the continuous sum map \(S^l\to\mathbb R\) by the nested-ball argument of §3.2. A sum or matrix product along that decomposition is Borel and gives the required extension.

Consider stochastic matrices \(T_s\) on a countable set with common stationary probability \(\pi\). Delete the zero-mass states. Assume

1. For each \(x\), only finitely many \(y\) have \(T_s(x,y)>0\) for some \(s\in S\).
2. Products agree for equal total elapsed time, giving \(T_t\) for \(t\in D\).

The first assumption follows from positive separation and a common finite jump cap. The second implies commutation. A class refers to communication by the union of supports unless a particular matrix is named. Every positive edge can be reversed by a path using that same matrix. Indeed the forward reachable set from the end is closed and cannot receive positive stationary flow from outside. Thus reachability is symmetric, for any one matrix or the union.

**Theorem SG.** On each common class \(C\) there is a grading (SG1) such that, for every \(t\in D\),
\[
 \begin{aligned}
 h(t)=0 &\quad\Longleftrightarrow\quad
            T_t\text{ has a finite class in }C\\
        &\quad\Longleftrightarrow\quad
            \text{all }T_t\text{-classes in }C\text{ are finite}.
 \end{aligned}                                                  \tag{SG2}
\]
The grading has the stated Borel regularity whenever the hidden matrices do. It is nonzero exactly when \(C\) is infinite.

Consequently a schedule admits an infinite communicating locally finite stationary realization exactly when it admits a nonzero grading. It admits one with infinite classes for **every** single step exactly when it admits a positive grading. The converses use \(T_t=P^{h(t)}\), where \(P\) is a lazy irreducible inward-biased nearest-neighbor walk on the half-line with a reflecting endpoint and geometric invariant probability. Every positive power is irreducible, and one separated coordinate suffices. This construction describes the schedule obstruction without prescribing an output law. Section 4 gives the constructive converse for prescribed continuum laws.

### 1.1. Two facts about stationary classes

Fix \(C\) and a product \(P=T_t\). A nonzero finitely supported signed or complex row \(v\) in \(C\) with \(vP=v\) gives a finite \(P\)-class. Indeed \(|v|P\ge |v|\) with equal mass, so the support of \(|v|\) is closed. From one finite class take its stationary probability \(\mu\). For every product \(U\), the row \(\mu U\) is again \(P\)-invariant and finitely supported. As any state in \(C\) can be reached from that class, all \(P\)-classes there are finite.

If \(P=UV=VU\) has finite classes there, each of \(U,V\) has finite classes there too. The \(P\)-invariant probabilities form the simplex of mixtures of the normalized stationary restrictions to its classes. The maps of this simplex induced by \(U,V\) are inverse affine bijections, so they permute its extreme points. The stationary restriction of \(\pi\) to \(C\) gives positive weights preserved by both permutations. Each orbit of either permutation is finite. Transitions of a class have to stay in its image class by positivity of all the class weights at individual states. The conclusion follows.

### 1.2. A finitely generated algebra at a single state

Fix \(x\in C\). Take the unital complex algebra of finite sums of products of the \(T_s\) restricted to \(C\), and quotient by the ideal of operators \(U\) with \(\delta_x U=0\). Commutation makes this an ideal. The quotient \(A\) identifies linearly with finitely supported rows \(\delta_x U\) in their span. Write \(a_t\) for the class of \(T_t\). The row sum induces an algebra homomorphism \(\epsilon:A\to\mathbb C\) sending all \(a_t\) to \(1\). Local finiteness implies that \(1\) and the \(a_s\), \(s\in S\), span a finite-dimensional subspace \(V\). A basis chosen among them generates \(A\).

Take a minimal prime \(\mathfrak p\) of \(A\) contained in \(\ker\epsilon\). Write \(R=A/\mathfrak p\), \(f_t=a_t\bmod\mathfrak p\), and keep the notation \(\epsilon\) on \(R\). Every \(f_t\) is nonzero and \(\epsilon(f_t)=1\). We claim
\[
     f_t=1\quad\Longleftrightarrow\quad
                  T_t\text{ has finite classes in }C .           \tag{SG3}
\]
If a class is finite, the first fact above makes the class of \(x\) finite. The rows \(\delta_x T_t^j\) satisfy a linear relation. Consequently \(f_t\) is algebraic over \(\mathbb C\), hence constant in the domain \(R\), with value \(1\). Conversely \(a_t-1\in\mathfrak p\) is a zero divisor or zero. To see this, localize at \(\mathfrak p\). Its only prime is the localized minimal prime, so its elements are nilpotent in that localization. Thus \(u(a_t-1)^j=0\) for some \(u\notin\mathfrak p\). Taking the least such exponent for this \(u\) gives a nonzero annihilator of \(a_t-1\) and hence the desired invariant row. The elementary prime facts used here follow by taking a minimal prime below the given prime by descending chains, and a maximal ideal among ideals disjoint from the powers of a nonnilpotent element to obtain a prime missing it.

If every \(T_s\) has finite classes, then \(C\) is finite. Choose finitely many generators as in the basis of \(V\). All rows at \(x\) of arbitrary products are linear combinations of rows of products of these finitely many matrices. By commutation put them in fixed order. All powers of the first matrix reach only finitely many states from \(x\), all powers of the next reach only finitely many from those states, and so on. This finite union contains the support of every product at \(x\).

### 1.3. Detecting all nonconstant generators by one bounded grading

Here is the algebraic step. Let \(W\subset R\) be the image of \(V\). We seek an integer-valued homomorphism on the multiplicative subgroup of the fraction field \(K\) generated by the \(f_s\), bounded on these generators, nonnegative there and positive exactly when \(f_s\ne1\).

First choose a polynomial subring \(B=\mathbb C[z_1,\ldots,z_d]\) over which \(R\) is finite integral. For this normalization one may start from any finite set of algebra generators. If dependent, replace the first generators \(y_i\) by \(y_i-y_m^{N_i}\), keeping the last \(y_m\). Choose the \(N_i\) as successive powers of an integer greater than every exponent in a nonzero relation, assigning weight one to the last variable. The highest weighted monomial is unique, making the relation monic up to a constant in \(y_m\) over the new first generators. Repeat on the smaller algebra. This gives the assertion by transitivity of module finiteness.

Put \(F=\operatorname{Frac} B\). For \(0\ne f\in R\) the field norm \(N_{K/F}(f)\) belongs to \(B\). Indeed the characteristic polynomial of multiplication by \(f\) has integral roots over \(B\), so its coefficients are in \(F\) and integral over the integrally closed polynomial ring \(B\). Furthermore,
\[
     d_0(f)=\deg N_{K/F}(f)
\]
with total degree is additive under products and nonnegative. It vanishes exactly on units of \(R\), by the characteristic polynomial and multiplicativity. On \(W\setminus\{0\}\) it is bounded, since the norm is a fixed determinant in the coordinates of \(f\), with only finitely many polynomial coefficients in \(z\). For example these coefficients belong to \(B\) by interpolation in the coordinates.

Only **finitely many** units in \(W\) have augmentation one. Write such an element as \(1+\sum c_i w_i\), where the \(w_i\) form a basis of \(W\cap\ker\epsilon\). Equate all positive-degree coefficients in \(z\) of \(N_{K/F}(1+\sum c_i w_i)\) to zero. The homogeneous terms of degree \([K:F]\) in these equations, allowing zero terms, are the corresponding coefficients for \(\sum c_i w_i\). Their only common zero is the origin. Otherwise a nonzero element of augmentation zero would have constant nonzero norm and would be a unit. Thus a power of each \(c_i\) belongs to the ideal of the leading homogeneous equations. To recall the algebra behind this assertion, if a coordinate is not nilpotent in the quotient, localize by it and take a maximal ideal. The resulting field is a finitely generated complex algebra, hence \(\mathbb C\) by the normalization argument above, since a subring over which a field is integral is a field. This gives a forbidden common zero. Now use homogeneous expressions for those powers and substitute the full equations for their leading terms. Modulo the full equations each such power reduces to strictly lower degree. The quotient is therefore finite-dimensional, and each coordinate has only finitely many possible values.

List the distinct nonidentity units among the \(f_s\) as \(u_1,\ldots,u_m\). No nonempty product of these units with nonnegative powers equals \(1\). Otherwise (SG3) and the factor property in §1.1 force each participating generator to equal \(1\). In the finitely generated group of these units modulo constants, this excludes positive relations as well, since augmentation of every product is one. There is consequently a linear functional on its real vector space strictly positive on all \(u_i\). Indeed zero is outside their convex hull, since a convex relation among integer vectors would admit a rational solution by fixing its positive support and rational approximation within the linear equations. Strict separation follows by using the closest point of that hull to zero.

To extend such a functional with a bound on **all** generators, use the following elementary separating family. For any nonconstant product \(u\) of the units and their inverses, extend \(u\) to a transcendence basis \(u,z'_2,\ldots,z'_d\) of \(K\) over \(\mathbb C\). Take the order at \(u=0\) of the field norm to the rational function field on this basis. This integer-valued map is additive on products, zero on constants and nonzero on \(u\). It is bounded in absolute value on \(W\setminus\{0\}\), because the determinant has a common denominator and bounded numerator degree in \(u\) on that finite-dimensional space. The restrictions of these homomorphisms span the real dual on the finitely generated group modulo constants. Otherwise their common kernel would contain a nonzero rational vector, by their integer entries, contradicting separation. A rational combination strictly positive on every \(u_i\) now exists. Clear its denominators to give \(d_1\), taking zero if the list is empty.

For a sufficiently large integer \(L\),
\[
       h(t)=L\,d_0(f_t)+d_1(f_t)
                                                               \tag{SG4}
\]
is bounded on \(S\), zero on identity generators, and strictly positive on every other generator. It is additive on \(D\) and extends by differences to \(H\). A product with \(f_t=1\) has only identity factors by §1.1 and (SG3), giving (SG2) on all of \(D\). The last assertion of §1.2 gives the nonzero criterion.

Finally the coordinates of \(a_s\) in \(V\) are fixed linear functions of a finite row, so (SG4) is Borel for a Borel family. Degree and order in the displayed determinant constructions are given by vanishing and nonvanishing tests of finitely many polynomial coefficients. If Borel regularity on \(D\) is assumed, partition \(D\) by increasing boxes containing the support of \(\delta_x T_t\), using any exhaustion of the states by finite sets. In each box the relevant row space is finite-dimensional and the same argument applies to its fixed linear image in \(R\). This finishes the proof of SG.

## 2. The interval case, with a quantitative bound

If \(H\) is divisible, every grading vanishes. This applies to an interval and to the dense schedule used in [EM §2](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/mixed-test.md). There is a short proof in these examples that also bounds the size of every class.

**Proposition SI.** Take either \(S=[a,c]\), \(0<a<c\), or its intersection with a dense additive subgroup \(G\) containing \(a,c\). Assume exact addition and a one-step jump bound \(J\) in any metric. Every common class of positive-mass states has diameter at most
\[
          LJ,\qquad L=\lfloor a/(c-a)\rfloor+1 .                \tag{SI1}
\]
We retain local finiteness from SG. No measurability assumption is required.

**Proof.** Use \(G=\mathbb R\) in the full case. Every interior total of \(m\) factors in \(G\) admits a decomposition with all factors interior, by density. Fix \(x,y\) at distance greater than \(LJ\). The entry \(f(t)=T_t(x,y)\) vanishes on \((La,Lc)\cap G\). On any interval of totals \((ma,mc)\cap G\), \(m\ge2\), its matrix
\[
       [f(u+v)]_{u\in (a,c)\cap G,\
                       v\in ((m-1)a,(m-1)c)\cap G}
\]
has finite rank by expanding over first-step neighbors of \(x\). If \(f\) vanishes on an open subinterval it vanishes on the entire interval. For example, suppose a maximal interval of zeros has an interior right boundary \(b\). Take a decomposition of \(b\) into two real interior points. For any \(N\), choose a small \(d>0\) in \(G\) so that the offsets \(0,\ldots,(N-1)d\) fit in both open factors near these points and within the width of the zero interval. Take a nonzero value at \(z\in [b,b+d)\cap G\) and decompose \(z=u+v\) near those points in \(G\). Rows \(u+id\) and columns \(v-jd\), \(0\le i,j<N\), give a triangular matrix with nonzero diagonal. This contradicts finite rank. The left boundary works with signs reversed.

Consecutive intervals overlap in their interiors from \(L\) on, so the zero propagates to every \(t>La\) in \(G\). Any path from \(x\) to \(y\) can be continued by arbitrarily many returns to \(y\) using one fixed permitted kernel, by positive stationarity. This is impossible, proving (SI1).

On an integer sup grid every such class has at most \((LJ+1)^n\) sites for integral \(J\), by its coordinate ranges. In a periodic-block ergodic experiment a single class realizes the entire table. Restrict the common stationary law to that positive-mass class and normalize. For each periodic schedule its output is a stationary component of the target under full-period translation and therefore equals the target. Every word occurs within such a schedule. The same argument applies to any ergodic single-gap output and a class of its single matrix.

**Sharpness.** Put \(k=\lceil a/(c-a)\rceil\). The factor \(k\) is always attainable as a supremum even on a line. Take a \(k\)-digit binary shift register, discarding the first digit and appending a fair independent digit at each step. Use the same matrix at all times. Its powers from \(k\) on are the same uniform refresh, and two different feasible lengths for the same total must both be at least \(k\). Place states at their Hamming weights plus distinct arbitrarily small perturbations. The diameter tends to \(k\) and the jump cap to one. A common scaling achieves any prescribed minimum separation. This proves sharpness of (SI1) whenever \(a/(c-a)\) is not an integer.

The extra unit at contact can be necessary. For \(S=[1,2]\) take four sites with uniform law and put
\[
\begin{aligned}
 E&=\mathbf1\mathbf1^T/4,\quad
 u=(1,-1,0,0)^T/\sqrt2,\\
 v&=(1,1,\sqrt2-1,-\sqrt2-1)^T,\quad
 w=(1,1,-\sqrt2-1,\sqrt2-1)^T,\\
 T_s&= E+2^{-s/2}uu^T+\tfrac12(2^{-s/2}-1/2)vw^T .
\end{aligned}
\]
The last summand is square-zero and annihilates the first two on both sides. The two endpoints are nonnegative by substitution, and intermediate matrices are convex combinations. Row and column sums are one. Every product of length at least two is \(E+2^{-t/2}uu^T\) for total \(t\), agreeing with the single factor at contact \(t=2\). Both directions between sites one and two vanish throughout \(S\), and the other pairs are positive at \(s=2\). Place those first two sites at \(0,2\), the last two at \(1\pm\eta\), and let \(\eta\downarrow0\). This gives diameter to jump-cap ratio tending to two. The examples leave a one-unit gap in the best bound at the higher integer contacts.

## 3. Finite interval tests without continuity moduli

The additional quantified moduli in EM §2 are sufficient, but can be omitted entirely. The reason requires some care. Even bounded finite-dimensional representations on a countable dense group can have discontinuous characters. Deleting them by arbitrary independent subsequences can spoil equal-total identities. A simultaneous continuous choice of their phases resolves this.

**Theorem SB.** Consider a continuous word table with the periodic-block ergodicity of EM for \(S=[a,c]\), and fix
\[
       G=\operatorname{span}_{\mathbb Q}\{a,c\},
       \qquad S_0=S\cap G,\qquad
       k=\left\lceil a/(c-a)\right\rceil .
\]
The following are equivalent.

1. An additive stationary countable placement with common finite jump cap and positive separation exists for the whole interval, even with no measurability requirement.
2. A finite stationary placement exists with a Borel additive family on all elapsed times.
3. For some common finite number \(N\), the following tests on an \(N\)-state space pass for every finite stage. On an increasing exhaustion of \(S_0\), test a stationary probability, common site likelihoods and stochastic matrices preserving that probability. Impose exact word equalities up to the current stage length. Impose identities for equal-total pairs of lists of lengths \(2,2\) and of lengths \(k,k+1\) within the current control set.

In particular the minimum positive placement dimension is one whenever the test passes, and the property is a relative countable union of closed sets. A fixed finite placement and its jump constraints can instead be retained throughout the test if specified. Detailed balance may be required. Finite hidden support gives the concentration condition automatically.

**First reductions.** Proposition SI and periodic ergodicity prove \(1\Rightarrow3\). A finite model fits a separated line with some finite jump cap. For \(3\Rightarrow2\), compactness along the finite stages gives a common model at every gap in \(S_0\). Zero-mass states can be discarded. The two kinds of identities suffice for every pair of equal-total lists. Within one length, pass from one list to the other by transferring the smaller of an excess and a deficit between two factors until the list is matched. The length-two identities include commutation. To compare lengths \(m,m+1\) with \(m\ge k\), their common total interval is
\[
     [(m+1)a,mc]=[(m-k)a,(m-k)c]+[(k+1)a,kc].
\]
Choose the first summand as a common subtotal of \(m-k\) factors and use the tested relation on the rest. Such decompositions exist in \(G\), by taking a permitted endpoint of the intersection of the two possible subtotal intervals, then splitting into equal factors when the length is positive. Length zero means subtotal zero. Intermediate lengths between any two feasible ones are feasible. This proves all the identities, and the same argument works on the full interval.

### 3.1. A finite-dimensional translation representation

For each distinct \(l\ge2\) among \(2,k,k+1\), let \(F_l(t)\) denote the common product for total \(t\in(la,lc)\cap G\). Each scalar entry \(f(t)\) has finite-rank sum matrix \(f(u+v)\) on \(I\times J\), for \(I=(a,c)\cap G,\ J=((l-1)a,(l-1)c)\cap G\). We prove a simultaneous description of these finitely many functions.

Take a minimal factorization \(f(u+v)=r(u)c(v)\) into row and column vectors, so both families span, and choose bases \(r(u_i),c(v_j)\) from them. Ignore identically zero entries. For small \(d\in G\) define \(A(d)c(v_j)=c(v_j+d)\). Then
\[
     r(u+d)=r(u)A(d),\qquad c(v+d)=A(d)c(v)
\]
whenever both arguments are in the corresponding intervals. The first identity follows by testing on the column basis, the second by testing on the row basis, choosing \(d\) small enough to shift every selected basis point. These identities give the local group law and inverse by testing at the same bases. The matrices are bounded near zero because their entries between the bases are values of the bounded \(f\). The representation extends to \(G\) by \(A(d)=A(d/m)^m\) for large integers \(m\), using divisibility and the local group law. Common multiples show independence of \(m\) and give the global group law. By subdividing the segment between two points in either interval, the row and column formulas extend to every displacement between them. Thus \(f(t)\) is a matrix coefficient of \(A(t)\) with fixed vectors.

Take the direct sum of all these finite-dimensional representations over \(\mathbb C\). Split it into simultaneous generalized eigenspaces of the commuting matrices. One can successively split whenever some matrix has distinct eigenvalues on a block, terminating by dimension. On a final block the unique eigenvalue \(\rho(d)\) is multiplicative since the commuting unipotent parts multiply to a unipotent. Both the matrices and their inverses are locally bounded. Hence \(\log|\rho(d)|\) and the finite nilpotent logarithm of \(\rho(d)^{-1}A(d)\) are locally bounded additive functions on \(G\). They are linear in \(d\), since local boundedness implies continuity at zero by integer multiples and then gives continuous extension to \(\mathbb R\). Additivity of the logarithm follows from the finite exponential and logarithm identities on commuting nilpotents. Thus for a single character vector \(\chi:G\to\mathbb T^q\) of unit phases we have
\[
          F_l(t)=\Phi_l(t,\chi(t)),                              \tag{SB1}
\]
with continuous matrix functions \(\Phi_l\) on \(\mathbb R\times\mathbb T^q\). Only finitely many phases are needed.

### 3.2. A continuous choice of phases

Take the closure of the graph of \(\chi\) in \(\mathbb R\times\mathbb T^q\). For any prescribed \(d_*>0\) in \(G\) this closed subgroup contains the graph of a continuous character \(\chi_*(t)=\exp(it\theta)\) agreeing with \(\chi\) at \(d_*\). To see this, lift the closed subgroup to its full preimage \(E\) in \(\mathbb R^{1+q}\) and take a maximal vector subspace \(W_*\subset E\). Its orthogonal complement intersects \(E\) in a discrete subgroup. Otherwise normalize a sequence of nonzero elements tending to zero, pass to a limiting direction, and take integer multiples converging to each point of that line, contradicting maximality. This discrete subgroup is finitely generated, by choosing a basis from it for its real span and reducing into the compact fundamental parallelepiped. Thus \(E/(W_*+\{0\}\times2\pi\mathbb Z^q)\) is finitely generated. The original graph maps to a divisible subgroup of this quotient and hence to zero. The point \((d_*,\chi(d_*))\) therefore lifts to \(W_*\), and its straight line gives the required graph.

For \(s\in S\) take the fiber of the closure of
\[
   \{(u,\chi(u),T_u):u\in(a,c)\cap G\}
\]
at \((s,\chi_*(s))\), in the product with the compact space of stochastic matrices. Each fiber is nonempty. For endpoints approximate first along the continuous graph by interior points, then by original graph points. Choose a Borel matrix \(T'_s\) from these fibers. For example, at each accuracy take the first closed ball of that radius from a finite cover having a common point with the fiber and all previously retained balls. Each finite decision uses projection of a closed set with compact matrix factor. The retained intersections shrink to a single Borel choice.

Every finite word agrees with the prescribed continuous table by approximating its finitely many gaps independently in this graph, using the same sequence at each occurrence of a repeated gap. Common stationarity and any balance or fixed support constraints survive. For a length \(l\) in (SB1), the product at any total \(t\in[la,lc]\) equals \(\Phi_l(t,\chi_*(t))\), by simultaneous approximation and multiplication of phases. This includes endpoints because the approximations were interior.

If \(kc>(k+1)a\) and \(k\ge2\), the two formulas for lengths \(k,k+1\) agree on the shared interior by (SB1), density in the closed graph and the original equalities. Continuity gives both boundary values. If \(k=1\) and \(c>2a\), the selected single factor agrees with the length-two formula for \(2a<t\le c\), since the dense approximants eventually have \(u>2a\). At \(t=2a\) choose \(T'_{2a}=(T'_a)^2\). This belongs to the correct closure fiber by doubling interior approximations to \(a\). The change preserves all the preceding conclusions.

There remains the contact case \(kc=(k+1)a\), in which the two lengths meet only at one total. Choose \(d_*=a/k=c/(k+1)\), so both endpoint phases are retained. Use the **original** matrices at \(a,c\). The exact identity there holds by the dense tests. Within length two, any total in the interior still has the same formula (SB1) with \(\chi_*\), since endpoint factors can now be approximated by themselves and the total is eventually interior. Each extreme total has just one decomposition at that length. Thus the required two sets of identities hold in all cases.

The first reductions now give full additivity. To define the Borel matrix at an elapsed total in \(D\), take the first eligible length \(l\) and use \(l\) equal factors. This proves \(3\Rightarrow2\) and completes SB. Each fixed-\(N\) condition is closed by compactness of the finite test variables and intersection over stages. The degree of the tested product identities depends only on \(c/a\).

### 3.3. Audit of ED and EM

The proofs of [ED](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/directed-test.md) and [EM](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/mixed-test.md) hold in their stated classes, with the following points relevant to reuse.

* In ED, inequalities on cylinders extend by refinement and the monotone class argument. The dominated measure is stationary before normalization. Ergodicity is used precisely at that normalization. The mass floor cannot be dropped from the unrestricted local box tests, since zero mass would always pass. The relative tail inequality in ED3 survives restriction to a fixed subbox even when the maximizing sites escape, since restriction discards only nonnegative terms. The sum of the largest finitely many masses then converges under increasing boxes. For a nonergodic target the extra tightness envelopes enforce mass one.
* In EM the diagonal limit has the same total mass for every schedule. Stationarity under the full-period shift suffices for each dominated output. Separate approximations at different gaps preserve all pairwise commutations because only finitely many intermediate sites are possible in each product entry. Fibers of a relatively closed graph over an arbitrary subspace of the line admit the stated Borel choice by compact projection. This argument does not need a standard Borel assumption on the base.
* The original additive necessity by averaging uses an interior box with positive volume. The last translated factor has entries bounded by one, so translation continuity in \(L^1\) after extension by zero bounds each of the finitely many path terms. The moduli then give the asserted continuous extensions on interiors. At a touching endpoint the total divided by either eligible length is indeed in \(G\). If a single factor is compared with a longer product at an endpoint of the latter, the time itself lies in \(S_0\) and the original override is essential in that proof. SB replaces this entire extra family of moduli. Its selector may change the original hidden matrices at dense times while preserving all observed entries.
* For the hardness statement, conditioning on a positive-mass state at the observation cut makes emitted past and future independent. A zero-entropy future measurable in the past is therefore a point mass given that state. A stationary countably supported one-sided law is supported on periodic sequences by recurrence of atoms. The irrational rotation coding in EM cannot be such a law. Its rational approximants and the stated factorial coding give the claimed relative countable-union-of-closed-sets hardness among ergodic laws. The mixing perturbations are a separate approximation statement.

In particular, when retaining the original grid version of EM §2, simply deleting the modulus requests still gives an exact test. Apply its diagonal extraction on \(S_0\), then SI to a positive-mass class and the finite-dimensional regularization above. One may take the class containing the anchor, which preserves its mass lower bound after normalization.

## 4. An exact converse for spectrally local continuum observations

Take a compact metric probability space of full support and a strongly continuous self-adjoint Markov semigroup \(K_s=e^{-sL}\) with strictly positive continuous kernels for \(s>0\) and simple constants. Use finitely many continuous probability likelihoods summing to one. Suppose one has infinite range. Use all stationary word probabilities with one observation per tick, any successive gaps in \(S\), and the ordinary possible omissions obtained by summing letters.

We say the observed multiplication operators have a local eigenbasis in \(n\) coordinates if there is a real orthonormal eigenbasis \(\phi_j\), with \(E_j\) its energies, \(\phi_0=1\), and a bounded-fiber assignment \(u_j\in\mathbb N_0^n\), \(u_0=0\), such that every nonzero multiplication entry of every likelihood joins labels of sup displacement at most a fixed \(D_0\). The eigenbasis is on the continuum. This is the sufficient spectral hypothesis in RZ. It imposes no dictionary to hidden sites.

**Theorem SH.** If \(\inf S>0\) and such a local eigenbasis exists, the following are equivalent.

1. There is an exact additive common placement at positive separation and bounded jumps in some finite dimension.
2. The schedule admits a bounded **positive** integer grading.
3. There is an exact additive common placement in \(n\) coordinates, with exponential stationary tails, at any prescribed positive separation.

The equivalence holds with Borel regularity on \(S\) or on \(D\) required on both sides. The implication from 1 to 2 uses no spectral locality and no lower bound on \(S\). If the distribution of the likelihood vector has a nonzero diffuse part, then \(\inf S>0\) is necessary even without addition. Thus for a nonconstant smooth ordinary heat likelihood with a local eigenbasis these are complete existence conditions on arbitrary nonempty schedules.

### 4.1. Two intrinsic obstructions

Fix \(s>0\). No finite hidden model can give the observed equal-gap process. Indeed the self-adjoint transfers
\[
       X_i=K_{s/2}M_{\ell_i}K_{s/2}
\]
give the stationary words by pairing their products between constants. The Gram matrix of the vectors \(X_w1\) over all words is the matrix of reversed-first concatenations of words. A finite hidden model makes this rank finite by cutting at the concatenation. The span would then be finite-dimensional, invariant under every \(X_i\) and their sum \(K_s\). Because \(K_s\) is injective and self-adjoint, the span is invariant under \(K_s^{-1/2}\) on it, and hence under each multiplication \(M_{\ell_i}\). It contains all powers of an infinite-range continuous likelihood, which are linearly independent by full support. This is a contradiction.

The equal-gap law is mixing by convergence of \(K_{ms}\) to projection on constants. Each positive-mass class of \(T_s\) would reproduce that law by ergodicity. The preceding argument excludes every finite such class. Applying SG to one common class therefore gives a grading positive at every \(s\in S\).

For the other obstruction let \(s_j\downarrow0\) be allowed gaps. In any locally finite common placement, pass to a subsequence of the rows to get a stochastic limit \(T_0\) preserving \(\pi\). Stationarity passes by domination against \(\pi\), and every word converges by local finiteness and the same domination. Strong continuity on the continuum gives the mixture of independent repeated samples whose probability vector is the likelihood at a single sampled point. Its empirical letter vector converges almost surely to that probability vector. In a stationary countable hidden model such a shift-invariant limit has at most countably many values. Indeed for any coordinate of the limit, its conditional mean given the initial site is a bounded harmonic function for the hidden step. Equality in stationary Jensen makes it constant along each positive edge. The conditional means given the path and emissions strictly before tick \(j\) and the site at tick \(j\) are thus all the same function of the initial site, and converge to the limit coordinate by martingale convergence. This contradicts a diffuse component. A nonconstant smooth function on a connected smooth manifold has a chart with nonvanishing differential and therefore pushes a positive-volume piece to an absolutely continuous law.

### 4.2. Grading the carrier

We give the modification of [the January construction, §§8 and 10](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/construction.md), including the matrix factorization that makes the addition law exact. Let \(1\le h(s)\le M\), set \(a=\inf S/2\), and use \(r=h(s)\) locally below. Choose a real orthonormal basis \(g_i\) of the span of the likelihoods, with \(g_0=1\). These functions are finite eigenfunction sums by applying the displacement condition at the constant. All their multiplication matrices have the same displacement bound. Put
\[
    \lambda_j(t)=e^{-tE_j},\qquad
    X_{s,i}=K_a M_{g_i} K_{s-a}.
\]

Use a scalar stochastic carrier \(B\) on sign copies of the orthant, with stationary probability \(\rho\) having exponential tails and root vectors \(b_0\) (row) and \(a_0\) (column) satisfying
\[
     b_0 1=\rho a_0=1,\qquad b_0 B^j a_0=1\quad(j\ge0).        \tag{SH1}
\]
For specificity use the reversible carrier of (C23)–(C24). On two lanes of the half-line let positive levels move outward with \(p\), inward with \(q>p>0\), and hold with \(1-p-q>0\). At zero move outward with \(p\), switch signs with \((q-p)/2\) and otherwise hold. Write \(\lambda=p/q\). Stationary mass per sign at level \(j\) is \((1-\lambda)\lambda^j/2\). Use \(b_0\) concentrated at the plus root, \(a_0\) supported at the roots with respective values \(1,(1+\lambda)/(1-\lambda)\). To see the return identity, in the sign-even and sign-odd sectors the two root resolvent entries are \(v/(1-qv)\) and \(v/(1-pv)\), where \(v=(z-(1-p-q)-pqv)^{-1}\) is the common tail resolvent by elimination. The first minus \(\lambda\) times the second is \((1-\lambda)/(z-1)\). Comparing powers at infinity gives (SH1). Take the square of this walk and then the tensor product in \(n\) coordinates with the product root vectors.

All-plus sites will be called ordinary. The carrier has a common positive holding probability floor. Ordinary edges of sup distance at most one and edges between any root and ordinary sites of radius at most one have probabilities bounded below. This follows by using a move and possibly a sign switch in each coordinate. These lower bounds persist in \(B^r\) for \(1\le r\le M\).

Keep \(F=\{j:|u_j|_\infty\le m\}\) low, and group all remaining labels at the ordinary sites with coordinates \(\lfloor u_j/(m+1)\rfloor\), for fixed large \(m>D_0\). Write \(H_x\) for the high labels at site \(x\). A high-high interaction moves at most one ordinary cell. A high-low interaction has its high site at radius one. Any interaction involving a high label has both labels at radius \(>m-D_0\) in the original coordinates.

At each carrier site replicate the low space \(F\) and place its high labels \(H_x\) once. The transfer coefficient from label \(j\) at \(x\) to label \(l\) at \(y\) is \(X_{s,i}(j,l)\) times the indicated entry:
\[
\begin{array}{c|cc}
 & l\in F & l\in H_y\\ \hline
 j\in F   & (B^r)_{xy} & a_0(x)\\
 j\in H_x & (b_0 B^{r-1})(y) & 1 .
\end{array}                                                     \tag{SH2}
\]
Both changes from the ungraded construction matter. The additional right factor \(B^{r-1}\) on **high-to-low** transitions makes the low receiving columns multiply correctly. The displayed entries on all nonzero interactions are bounded by \(C(B^r)_{xy}\), uniformly in \(m,s\). For high-to-low use \(B_{xz}\ge c>0\) at the support of \(b_0\) when \(x\) is ordinary of radius one, followed by \(r-1\) further steps. For the other entries use the edge lower bounds. When contracting a word in these coefficients, a low excursion between high labels gives \(b_0 B^{r-1+\sum r'}a_0=1\). Initial and terminal low excursions give one by (SH1) and stationarity. A word entirely in low labels gives \(\rho B^{\sum r}1=1\). Thus on summing labels one obtains the continuum word exactly, with arbitrary trailing gap, since \(K_{s-a}K_a=K_s\).

### 4.3. Positive site realization and exact multiplication

Choose a finite positive quadrature with nodes indexed by \(\alpha\) and weights \(w_\alpha\) exact on all \(\phi_j g_i\phi_l\), \(j,l\in F\), including \(g_0=1\). It exists by the finite-dimensional convex hull of the evaluation vectors. Take \(m\) large enough that the spectral supports of the \(g_i\) lie strictly inside radius \(m-D_0\). Use two spaces of labels at each site,
\[
     v=(x,\alpha,\sigma),\qquad w=(x,\theta,\eta),
\]
each with the quadrature and uniform independent signs. In the first space the functions \(\psi_{x,j}\) are \(\phi_j(\alpha)\) for \(j\in F\) and separate centered signs for \(j\in H_x\). They are orthonormal at each site. The second space has separate signs \(\eta_{x,j}\) for
\[
        j\in J_x=H_x\cup\{j\in F:|u_j|_\infty>m-D_0\}.
\]
The number of signs per site is uniformly finite for this fixed \(m\) by the fiber bound. Unused signs may be added to equalize the slots. Write \(\nu,\omega\) for the products of the carrier probability with these local laws. Set
\[
     k_t^m(\alpha,\theta)=\sum_{j\in F}
             \lambda_j(t)\phi_j(\alpha)\phi_j(\theta),\qquad
     \zeta_j=e^{-aE_j/2}.
\]
Let \(\Delta_{s,i}(x,j;y,l)\) be the coefficient in (SH2), including \(X_{s,i}(j,l)\), set to zero on low-low pairs. In the following formulas the displayed kernels are densities with respect to the destination **local** law, with counting measure on the destination carrier. Define
\[
\begin{aligned}
 \mathsf L(v,w)&=\mathbf 1_{x(v)=x(w)}
   \left(k_a^m(\alpha,\theta)+
        \sum_{j\in J_x}\zeta_j\psi_{x,j}(\alpha,\sigma)\eta_{x,j}\right),\\
 Q_s(w,v')&=(B^r)_{xy}\,k_{s-a}^m(\theta,\alpha')\\
   &\quad+\sum_{i,\ j\in J_x,\ l\in J_y}
       \zeta_j^{-1}g_i(\theta)\eta_{x,j}
             \Delta_{s,i}(x,j;y,l)\psi_{y,l}(\alpha',\sigma').
\end{aligned}                                                     \tag{SH3}
\]
Here \(v'=(y,\alpha',\sigma')\).

Both kernels are nonnegative for all sufficiently large fixed \(m\). Indeed for any \(b>0\),
\[
            \sum_j e^{-bE_j}(1+\|\phi_j\|_\infty)^2<\infty.
\]
Use \(K_{b/4}:L^2\to C(X)\) bounded for the sup norm estimate on each eigenfunction and Hilbert–Schmidt for summability. The truncated heat converges uniformly for \(t\ge a\) to kernels bounded below by the positive minimum of the kernel at \(a\), by the semigroup law. The first perturbation tends uniformly to zero by summability over \(|u_j|_\infty>m-D_0\). In the second use (SH2) and
\[
    |X_{s,i}(j,l)|\le \|g_i\|_\infty e^{-a(E_j+E_l)} .
\]
After division by \(\zeta_j\), both original labels are in the same tail. Summing gives \(o(1)(B^r)_{xy}\) uniformly. The two row sums are one by sign centering or absence of the constant from \(J_y\). Similarly \(\nu\mathsf L=\omega\) and \(\omega Q_s=\nu\).

Write \(G_i(w)=g_i(\theta)\). The product \(\mathsf L M_{G_i}Q_s\), in the orthonormal \(\psi\) coordinates at source and destination, is exactly (SH2), and vanishes on the unused complements. The two leading terms give its low-low part by triple quadrature. Linear perturbations vanish by centering. The remaining contraction selects precisely the same \(j\) by sign orthogonality and the same \(i\) by quadrature for \(g_i g_{i'}\), cancelling \(\zeta_j\). Thus the stochastic site steps \(P_s=Q_s\mathsf L\) and site likelihoods \(\ell_i(\theta)\) give all the continuum words by the contraction above, using \(\nu\mathsf L=\omega\) and \(Q_s1=1\).

For the exact addition law, the blank \(\mathsf L Q_s\) acts on each low label \(l\) by \(\lambda_l(s)B^{h(s)}\), on each high label by \(\lambda_l(s)\) and by zero on the remaining complements. The column of \(Q_s\) on a low label \(l\) is
\[
             \lambda_l(s-a)\,R_l B^{h(s)-1}
\]
for a fixed map \(R_l\). This follows from both entries of the low receiving column of (SH2) and from (SH3). On a high label it is \(\lambda_l(s-a)R_l\) with no carrier power. Consequently for every list with total \(t\),
\[
         P_{s_1}\cdots P_{s_j}
         =Q_{s_1}(\mathsf L Q_{s_2})\cdots
                          (\mathsf L Q_{s_j})\mathsf L
\]
has the same formula before the final \(\mathsf L\), with \(s\) replaced by \(t\) and \(h(s)\) by \(h(t)\). The formula also covers length one. This proves equality for all equal-total decompositions, with the required Borel dependence whenever imposed. The one-step jumps are bounded since \(h(s)\le M\), and the finitely many slots per carrier site fit in enlarged separated cells in \(n\) coordinates. Exponential tails follow from the geometric carrier. This proves SH.

## 5. A compact fractal schedule separating algebraic and Borel equivalence

Every finite schedule admits a positive grading. In rational coordinates on its finite-dimensional rational span, approximate the real coordinate functional giving the elapsed time by a rational one positive on all the finitely many gaps, and clear denominators. For an arbitrary schedule a common bound \(M\) on the positive grades needed by all finite subschedules is equivalent to algebraic existence, by the finite intersection property in \(\{1,\ldots,M\}^S\). In the opposite direction, a schedule generating a divisible group admits only the zero grading. This includes any interval and the middle-thirds Cantor set translated by one, since the difference of the Cantor set with itself contains an interval by balanced ternary expansions. On a linearly independent set over \(\mathbb Q\), the constant generator weight one always works.

The distinction between algebraic and Borel existence is genuine even for compact perfect sets of Hausdorff dimension zero. It persists when the target word table is analytic in all positive gaps.

**Theorem SO.** There is a compact perfect \(S\subset[1,2]\) of Hausdorff dimension zero with an algebraic grading in \(\{1,2\}\) on \(S\), but no nonzero Borel grading (SG1). Consequently in the setting of SH it has an exact additive placement with exponential tails, yet no Borel additive placement in any finite dimension. Every countable subschedule admits the Borel realization, with the same spacing and jump cap available throughout. In particular the Borel criterion on intervals in SB cannot extend verbatim to general compact schedules.

**Proof.** Let \(X=\{0,1\}^{\mathbb N}\) with carry addition of one starting at the first digit, the binary odometer \(T\). It has no periodic points, since a period would be divisible by every power of two. The fair product probability is preserved, and each odd power \(T^n\) is ergodic. Indeed it cyclically permutes all cylinders of any fixed initial length. An invariant set has the same conditional probability on these cylinders, which implies ergodicity by refinement.

Set \(a=3/2\). For each odd \(n\ge3\) choose continuous injective tags
\[
          x\longmapsto t_{n,x}\in(a,a+1/(100n^2))
\]
so that all tags and \(a\) are rationally independent and each individual image has upper box dimension zero. One construction starts the binary interval trees for the successive \(n\)'s one at a time, splitting every already active tree at each stage. For the finitely many new disjoint cylinders at stage \(j\) choose their centers in the available open intervals so as to avoid all nontrivial integer relations among distinct centers and \(a\) with coefficients of absolute value at most \(j\). These exclude only finitely many proper affine hyperplanes. Shrink the child intervals to disjoint closed intervals of length at most \(2^{-j^2}\) preserving these exclusions. Future trees fit closer to \(a\) than all current intervals. Each finite relation would eventually violate an exclusion. The image of each tree is covered by at most \(2^{j+1}\) intervals at stage \(j\), giving the upper box dimension claim.

For odd \(n\ge3\) let
\[
       z_{n,x}=\sum_{j=0}^{n-1}t_{n,T^j x}-(n+1)a .
\]
Take \(S\) to consist of \(a\), all the tags, and all the additional gaps
\[
                   a+z_{n,x}/N,\qquad N\ge n+3,\quad N\in\mathbb N.
                                                               \tag{SO1}
\]
These numbers lie in \([1,2]\) because \(-a<z_{n,x}<-a+1/(100n)\). For fixed \(n,N\) the images are compact, and if the integer indices escape, the tags or additional gaps converge to \(a\). Each gap family in (SO1) is a continuous injective image of \(X\). Equality would identify the two unordered length-\(n\) orbit segments by independence of the tags, which identifies the starting point by absence of periodic points. Hence \(S\) is compact and perfect. Each family lies in a rescaled translate of an \(n\)-fold sum of a set of upper box dimension zero. Covering each summand at scale \(\epsilon/n\) proves that this sum still has upper box dimension zero. Countable stability gives Hausdorff dimension zero for \(S\).

Any integer homomorphism on \(\langle S\rangle_{\mathbb Z}\) kills every \(z_{n,x}\), as its value must be divisible by every \(N\ge n+3\). Hence its values \(p_n(x)=h(t_{n,x})\) satisfy
\[
       \sum_{j=0}^{n-1}p_n(T^j x)=(n+1)h(a),\qquad
       p_n(T^n x)=p_n(x).                                      \tag{SO2}
\]
An algebraic solution is obtained by setting \(h(a)=1\), choosing one representative of each \(T\)-orbit, and assigning the value two once every \(n\) sites along that orbit and one elsewhere for \(p_n\). These assignments extend rationally linearly on the span of the independent tags and \(a\). Equations (SO2) make every additional gap have grade one. Thus the restriction to the generated group is integer-valued.

For a Borel nonnegative grading, \(p_n\) is Borel and invariant by \(T^n\), so equals an integer \(c_n\) almost everywhere. Then \(nc_n=(n+1)h(a)\), forcing \(n\mid h(a)\) for every odd \(n\ge3\). This gives \(h(a)=0\) and (SO2) forces every \(p_n\) to vanish **everywhere** by nonnegativity. The remaining generators have grade zero as well. The placement claims follow from SG and SH. Restricting the constructed algebraic realization to any countable schedule makes it Borel there and on its countable semigroup of sums.

For a concrete four-dimensional target take the ordinary flat four-torus and the positive likelihoods \((1\pm b f)/16\), one pair for each of the eight coordinate sines and cosines, \(0<b<1\). They sum to one. The real Fourier basis grouped by coordinatewise absolute frequencies has bounded fibers and displacement one for these multiplications. The word functions are finite sums of exponentials in the gaps at each fixed word length. The algebraic placement in SO works in four separated coordinates. The obstruction for Borel hidden steps has no dimension or tail exception.

In fact for this target in each regime admitting a placement here, the least dimension under the concentration condition \(\log N_\pi(e^{-u})=o(u)\) is exactly four. The upper bound uses the exponential tails in SH and its continuous extension below. The lower bound follows from [AC §4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101/geometry2.md) at any one tick, since the alphabet spans every generating character and the constant. The corresponding \(d\)-torus with the \(2d\) sine and cosine coordinates and likelihood denominator \(4d\) gives exactly \(d\) under the same condition. These minimum statements retain the concentration hypothesis. All nonexistence statements from the grading obstruction hold without it.

## 6. Continuous hidden steps are classified by probability polynomials

For continuous dependence the integer answer needs a refinement. A **probability polynomial** here has the form
\[
      p_s(Z)=\sum_{j=1}^{M} b_j(s)Z^j,\qquad
          b_j(s)\ge0,\quad \sum_j b_j(s)=1 .
\]
Require equality of polynomial products for every equal-total pair of lists. Equivalently the laws of the sums of independent integer lengths depend only on total elapsed time. Continuity refers to the coefficient vector on \(S\). On a compact positive schedule it automatically passes to \(D\), since near a fixed finite total the lengths of representing lists are bounded, and subsequences of fixed length have convergent further subsequences of their factors. The least occupied degree gives a Borel positive grading. It need not be continuous.

**Theorem SP.** For a compact nonempty \(S\subset(0,\infty)\), the following are equivalent.

1. Some continuous additive stationary family as in SG has a common class on which every \(T_s\) has infinite classes.
2. The schedule has a continuous family of probability polynomials of uniformly bounded degree with the equal-total rule.

For each target in SH, these are also equivalent to exact additive placement with continuous hidden steps. The constructive direction gives the \(n\) coordinates and tails of SH.

**Construction from polynomials.** For the bare schedule use \(p_s(P)\) with the lazy walk of SG. For the continuum target, the kernels constructed in (SH3) exist simultaneously for every \(s\in S\) and every integer \(1\le j\le M\) in place of \(r\), on one space. Their coordinates are continuous for each fixed \(j\). Each list of such kernels has the prescribed observed word, for arbitrary choices of its individual integers. Its blank product depends only on the two totals, elapsed time and integer sum, by §4.3. Take in each kernel the convex mixture with weights \(b_j(s)\). The word assertion survives by multilinearity and the blank law by the equal-total condition for polynomial products. Necessity of infinite single-step classes for the continuum follows from §4.1.

### 6.1. A multiplicative construction with roots

For the remaining implication take \(K,R,W,f_s\) as in §1. The set \(A_0=\{f_s:s\in S\}\) is compact in \(W\), since the finitely many row coordinates determining \(f_s\) are continuous. It consists of nonconstant elements of augmentation one by (SG3). Denote its finite subset of units by \(U_0\). We turn products in this set into products of probability polynomials.

We first describe a device for any of the field norms \(N\) used in §1.3. The norms of \(f\in W\) are polynomials in the coordinates of \(f\) with coefficients in a rational function field. Clear one common denominator, then specialize the transcendence variables to polynomials in a single variable \(t\). Obtain
\[
               R_f(t)=P_f(t)/D(t),
\]
with \(P_f\) of uniformly bounded degree, continuous in \(f\), and nonzero for all \(f\ne0\) in \(W\). The specialization preserves every multiplicative equality among lists of the \(f\)'s after clearing denominators. For the normalization norm \(N_0\) we can take \(D=1\) and preserve nonconstancy of every nonconstant norm. For a field norm used to compute the order at one coordinate \(u=0\), we can also preserve this order on every unit in \(U_0\).

Here are details of the specialization. Leave the first variable \(u=t\), and substitute \(c_i+t^{M_i}\) in the remaining variables. Take the \(M_i\) as successive powers of a base larger than all the individual degrees needed for the cleared numerators and denominator. After translation by \(c_i\) the monomials therefore have distinct exponents. This is injective on the bounded-degree coefficient space including constants. In the order-sensitive case choose the constants \(c_i\) to avoid the zero sets of the first nonzero \(u\)-coefficients in the finitely many unit numerators and the denominator. This gives the stated orders. The case of transcendence degree zero cannot occur, since \(A_0\) contains a nonconstant element.

For a common degree bound \(b\), count the roots of \(P_f,D\) as multisets of size \(b\) on the Riemann sphere, padding by infinity. Let \(q\) be a continuous function on that sphere to \([0,1]\), equal to zero or one on a neighborhood of each root of \(D\). Form the Laurent polynomial
\[
    L_q(f;Z)=
       \frac{\prod_{\alpha\in Z(P_f)}
                  (1-q(\alpha)+q(\alpha)Z)}
            {\prod_{\alpha\in Z(D)}
                  (1-q(\alpha)+q(\alpha)Z)}.                   \tag{SP1}
\]
Here \(Z(P)\) denotes the root multiset. The denominator is a monomial. The Laurent coefficients are continuous, nonnegative and sum to one. Indeed homogeneous degree-\(b\) polynomial roots on the sphere depend continuously as a multiset on the nonzero coefficient vector. This follows by the continuous bijection from the compact symmetric power of the sphere to projective coefficient space given by multiplying linear factors. The root multiset difference is the divisor of \(R_f\), including the order at infinity. Thus (SP1) respects all multiplicative relations, even between lists of different lengths.

### 6.2. Making the occupied degrees strictly positive

Each signed integer multiple of an order used in \(d_1\) of (SG4) can be realized on the units \(U_0\) by (SP1). For a positive sign take \(q=1\) near zero and \(q=0\) near every nonzero root of the unit numerators and denominator, including infinity if needed. Reverse these values for a negative sign, using that the total degree of a divisor of a rational function is zero. Repeat a factor according to the absolute coefficient. The product \(L_1\) of these factors equals \(Z^{d_1(f)}\) on \(U_0\) and is the very same monomial in a neighborhood of each such \(f\), by the root description. In particular its least occupied degree is positive on these neighborhoods. On the rest of \(A_0\) its degrees are bounded below by a fixed negative integer. An empty unit set needs only \(L_1=1\).

For \(N_0\), its specialized polynomial has a finite root at every nonunit. On the compact complement in \(A_0\) of the preceding open unit neighborhoods there is a common disk containing at least one root of every such polynomial. This follows by an increasing open cover using root continuity. Choose \(q=1\) on this disk and \(q=0\) near infinity. Then (SP1) gives an ordinary probability polynomial \(L_0\), allowing a constant term, whose least occupied degree is at least one on that compact complement. A sufficiently large fixed power of \(L_0\) times \(L_1\) has only strictly positive occupied degrees everywhere in \(A_0\). All coefficients remain continuous and all relations are preserved. This proves SP.

### 6.3. Two further strict separations

**Borel steps need not permit continuous steps.** Repeat SO with \(n=2^j\), \(j\ge2\), instead of odd \(n\). Now the grading can be chosen Borel. Set \(p_n(x)=2\) precisely when the first \(j\) odometer digits are zero, otherwise one. These are clopen tests on each compact tag family. The assignments from SO are consistent and Borel on the countable union, including the additional gaps. On \(D\) they remain Borel, since the level sets on \(S\) are countable unions of compact sets and this property passes to finite sums.

Suppose there were continuous probability polynomials \(P_s\) as in SP. For every \(n,x\), the rational function
\[
     \prod_{i=0}^{n-1} P_{t_{n,T^i x}}\big/P_a^{n+1}
\]
has an \(N\)-th root \(P_{a+z_{n,x}/N}/P_a\) for all \(N\ge n+3\). Its divisor is therefore zero and it is the constant one by normalization at \(Z=1\). Every tag polynomial divides a power of \(P_a\), so there are finitely many possibilities by the common degree bound and normalization. As the tags converge uniformly to \(a\), continuity forces every tag polynomial for large \(n\) to equal \(P_a\). The product equality becomes \(P_a^n=P_a^{n+1}\), impossible for a positive-length polynomial. Thus SH applies with Borel kernels and SP rules out continuous kernels.

**Continuous steps need not permit any continuous positive integer grading.** Take \(X=\{0,1\}^{\mathbb N}\times\{0,1\}^{\mathbb N}\), let \(q:X\to[0,1]\) read the first sequence as a binary fraction, and take rationally independent tags \(t_x\in(1.4,1.5)\) forming a continuous embedded copy of \(X\) of upper box dimension zero. Use the interval construction of SO, interleaving the two digit sequences. Fix \(x_0\in q^{-1}(0)\), \(a=t_{x_0}\). Include all tags, and for each \(N\ge5\) include the gaps
\[
     a+(t_x-t_y)/N \quad(q(x)=q(y)),\qquad
     a+(t_x-2a)/N\quad(q(x)=1).
\]
This is again compact, perfect and of Hausdorff dimension zero in \([1,2]\). Each fixed-\(N\) family is compact and lies in a scaled finite sum or difference of the tag set. The only possible limit for escaping \(N\) is \(a\). Varying the free second sequence gives nearby distinct points by tag independence. Every integer grading is constant on the fibers of \(q\) among the tags and equals \(2h(a)\) on \(q^{-1}(1)\), by divisibility. A continuous one factors on the tags through the quotient map \(q\) from a compact space onto \([0,1]\), so must be constant by connectedness. It cannot be positive.

Nevertheless set
\[
           P_{t_x}(Z)=Z(1-q(x)+q(x)Z),\qquad
           P_s(Z)=Z\quad\text{on additional gaps}.
\]
On the free abelian group of tags the indicated rational functions give a multiplicative homomorphism killing every tag difference or relation used in the additional gaps. After clearing denominators, any equal-total relation on the whole schedule therefore gives equality of the same positive integer powers of the two polynomial products. Evaluating at positive \(Z\) gives equality of the products themselves. This also verifies consistency wherever labels coincide. The assignment is continuous by compactness of the tag family and continuity there, constancy on the compact union of the extra families with \(a\), and agreement on the intersection. Thus SP gives continuous hidden steps. The auxiliary integer lengths can vary in distribution continuously even though a continuous deterministic length is impossible.

All three strict separations, including SO, apply to the very same four-torus likelihoods of §5. The odometer and binary fraction occur in the design of the schedules. They are imposed in these examples. What exact addition and local stationary representation force is the arithmetic and regularity obstruction, independently of a prescribed map of sites to continuum points.

## 7. Recovering periodic factors of a dynamical system from a placement question

There is an exact dynamical interpretation of SO, beyond the examples. Take any homeomorphism \(T\) of a Cantor space \(X\) with no periodic points. For any nonempty set \(\mathcal N\subset\{3,4,\ldots\}\), form the schedule \(S(T,\mathcal N)\) exactly as in SO, replacing the odometer by \(T\) and the odd integers by \(\mathcal N\). For finite \(\mathcal N\) the point \(a\) is still approached by (SO1) as \(N\) grows. All compactness and dimension assertions apply. Every such schedule admits the algebraic grading. Here Borel dependence means on the prescribed generators.

**Theorem SF.** For a continuum target in SH the schedule \(S(T,\mathcal N)\) admits a Borel additive placement if and only if there is one integer \(m\ge1\) such that for each \(n\in\mathcal N\) there is a Borel map
\[
       c_n:X\longrightarrow\mathbb Z/q_n\mathbb Z,\qquad
       q_n=n/\gcd(n,m),\qquad c_n(Tx)=c_n(x)+1.                \tag{SF1}
\]
The conclusion is pointwise on the whole Cantor system. When \(\mathcal N\) is unbounded no continuous additive placement exists.

**Proof.** Given a Borel positive grading, take \(m=h(a)\). Equations (SO2) say the \(n\)-tuple \((p_n(x),\ldots,p_n(T^{n-1}x))\) rotates left by one under \(T\) and has coordinate sum \((n+1)m\). If its smallest cyclic period is \(d\), then \(n/d\) divides \((n+1)m\), hence divides \(m\). Thus \(q_n\mid d\). Choose the lexicographically first rotation and let \(c_n\) be the negative index of its starting coordinate modulo \(q_n\). This value is independent of ties, is Borel by the finite comparisons, and increases by one under \(T\).

Conversely let \(g_n=\gcd(n,m)\) and put
\[
       h(a)=m,\qquad p_n(x)=m+(m/g_n)\mathbf 1_{\{c_n(x)=0\}} .
\]
Every \(n\) consecutive values have sum \(nm+g_n(m/g_n)=(n+1)m\). All grades are positive and bounded by \(2m\). The rational extension on the independent tags therefore gives the integer grading, with value \(m\) on every additional gap. It is Borel on \(S\), since each embedded tag family is compact and the union of all the families is countable as a family. Apply SH. The proof excluding continuous polynomials in §6.3 used only that \(n\) is unbounded and applies unchanged.

**Odometer recovery.** For a prime \(p\), take all \(p^j\ge3\) as \(\mathcal N\). The existence of a Borel placement is equivalent to an everywhere defined Borel equivariant map to the \(p\)-adic integers with addition of one. Indeed (SF1) gives such cyclic coordinates at arbitrarily high powers of \(p\) and hence at all powers by reduction. To arrange consistency, at each next level subtract the difference from the already fixed lower coordinate after reduction, lifting that difference by its least nonnegative representative. The correction is \(T\)-invariant. The compatible sequence gives a Borel map to the inverse limit, and conversely reduction of such a map gives (SF1) with \(m=1\). Every invariant probability pushes forward to Haar probability by invariance of all finite cyclic projections. Taking the union of the corresponding power sets for any collection of primes tests for all their maps simultaneously.

For example, replace the binary odometer in SO by its product with the two-sided fair binary shift. This system has a positive-entropy factor, has no periodic points and still gives placements at all powers of two by projection to the first coordinate. At odd primes its product measure is ergodic under every odd power. To verify this, approximate cylinder events in the product by finite disjoint unions of rectangles fixing initial odometer digits and finite shift blocks. For large displacements the shifted blocks are independent, and the odd-step odometer translation averages each fixed digit cylinder uniformly over the residues. Cesàro correlations of the rectangles therefore converge to products of their measures, proving ergodicity by approximation. Thus no nontrivial odd cyclic coordinate exists, and no placement exists in the Borel test at any odd prime. In particular the recorded placement distinction detects these periodic factors even in the presence of a positive-entropy factor. The entropy of the input system itself is not identified by this distinction.

## 8. The unlabelled equality relations recover the orbit graph

The yes-or-no placement result in SF discards much more information than the equal-total relations used to formulate the test. In the same schedules we can recover the generating dynamics directly from those relations. No anchor, tag family, odometer coordinate, phase or bijection with \(X\) is supplied in the inverse problem.

**Theorem SR.** Give only the abstract set of controls \(S(T,\mathcal N)\) and the relation of equal totals on finite lists. They determine \(\mathcal N\) and, for each \(n\in\mathcal N\), a copy of the unoriented adjacency graph of \(T\) on \(X\). If the relative topology on the controls is given too, they determine the homeomorphism up to topological conjugacy and reversal separately on invariant clopen pieces. For a topologically transitive \(T\) just global time reversal remains, which cannot be resolved by this construction.

**Proof.** All integer linear equalities below are tests on positive lists after moving the negative terms to the other side. The group of differences itself can be formed from pairs of lists modulo equality after cross-addition. Use the following three intrinsic operations.

1. Recover \(a\) as the unique \(u\in S\) for which some nonzero group element \(z\) satisfies \(u+z/N\in S\) for infinitely many positive integers \(N\). For \(a\) this holds by (SO1), where \(z\) belongs to the generated group. To prove uniqueness, expand all elements in the independent family of \(a\) and the tags. Every other \(u\) has a positive tag coefficient. The possible coefficients belong to \(\{0,1\}\cup\{1/M:M\ge6\}\), a set discrete away from zero. That positive coefficient in \(u+z/N\) must eventually equal its original value along the asserted sequence. All nonzero tag coefficients of any one generator are equal. Since \(u,z\) have finite support in the independent family, every tag coefficient is therefore eventually fixed. The nonempty tag coefficient list uniquely specifies the generator, including its \(a\)-coefficient, by the formulas for the tags and (SO1). Thus \(z=0\), a contradiction.
2. The tags are exactly the nonanchor \(u\) for which no distinct nonanchor \(v\) satisfies \(p(u-a)=q(v-a)\) with positive integers \(p,q\). An added gap always has such a companion by changing its denominator. A tag has only one positive tag coefficient, and no other generator has the same singleton support.
3. For each \(n\ge3\), call an unordered set of \(n\) distinct tags \(u_1,\ldots,u_n\) a block if some additional gap \(s\) satisfies
\[
                  (n+3)s=u_1+\cdots+u_n+2a .                  \tag{SR1}
\]
By independence and (SO1), this requires an additional gap from that same \(n\), with denominator \(n+3\), and the indicated tags must be precisely one segment of \(n\) consecutive iterates. Conversely every such segment gives a block. Thus nonempty block families recover \(\mathcal N\). For each such \(n\) the union of the blocks recovers exactly the corresponding tag copy of \(X\).

In a free orbit two distinct points at separation \(j\ge1\) occur together in \(\max(n-j,0)\) blocks. Different orbits share none. The pairs occurring together in precisely \(n-1\) blocks are therefore the edges of the unoriented orbit graph.

With topology retained, each recovered copy is homeomorphic to \(X\) by compactness of the tag embedding. On a bi-infinite path graph any homeomorphism generating its adjacency with no periodic points must choose one orientation on the entire path. A change of direction would produce a two-cycle or violate injectivity. Comparing two continuous choices of generator, the set where the choices agree and the set where they are opposite are disjoint closed sets covering the space. They are invariant and clopen. Topological transitivity therefore leaves just one global sign. Reversing \(T\) preserves the family of all unordered consecutive segments, hence even the numerical schedule if the same tags are used. This proves the asserted ambiguity.

For the product of the odometer and the binary shift above, the product measure is ergodic with full support, so the system is topologically transitive. Its topological entropy is \(\log 2\). The shift alone gives the lower bound. At any fixed cylinder accuracy, the initial odometer digits determine the required odometer digits at every iterate, while \(m\) consecutive iterates of the shift require \(m+O(1)\) binary digits. This gives the upper bound. SR thus recovers a positive-entropy system up to reversal from equal-total relations on a zero-dimensional fractal schedule. This is an inverse theorem for a class of encoded schedules. Positive entropy is supplied by the chosen input dynamics. The canonical extraction and the ambiguity bound are the conclusions.

**Corollary SW.** In the SH experiment even the equal-total relation and the topology on controls can be omitted from the inverse data. Retain the stationary word table indexed by abstract controls, knowing which occurrences use the same control. For a nonconstant letter likelihood \(\ell\) and a nonempty control list \(w\) of total elapsed time \(t\), sum out all interior letters and subtract the squared marginal from the probability of that letter at both ends. This gives
\[
          C(w)=\sum_{j:E_j>0}e^{-tE_j}
                                |\langle\ell,\phi_j\rangle|^2 .
\]
One can find such a letter by positivity of this difference. The series is continuous and strictly decreasing as a function of positive \(t\), since the coefficients are summable and at least one is positive. Equality of these entries tests equality of elapsed totals. On single controls the topology induced by \(C\) is exactly the original one, by strict monotonicity and continuity. Even the elapsed scale is determined up to a common positive multiple, since \(-\lim_{m\to\infty}m^{-1}\log C(w^m)=E_*t\) for the least positive energy \(E_*\) with nonzero coefficient, by bounding the series above and below by fixed multiples of that exponential.

Consequently a stationary word table from **either** exact realization determines the system in SR up to the stated ambiguity, without a site dictionary or numerical gap labels. For instance, take the odometer times the binary shift and \(\mathcal N=\{3\}\). A constant grade three on \(a\) and the additional gaps and grade four on every tag meets (SO2), and is continuous since the tag set is compact and separated from the remaining generators. Thus the four-torus experiment has a continuous additive realization in four coordinates, and the same controlled word table recovers the positive-entropy Cantor system up to reversal. The recovered system describes the arithmetic of its controls. This conclusion does not identify the microscopic site dynamics with that Cantor system.

## 9. Every compact metric system from two readings, with orientation

The high-order equalities of SR are unnecessary if we change the encoding. In fact every continuous self-map of a compact metric space can be recovered up to **oriented** topological conjugacy in one fixed four-torus experiment. Only the compact set of allowed gaps changes. All these sets are Cantor sets of upper box dimension zero, and all admit the constant grading one. Thus the additive, continuous, fixed-spacing placement is available in every case.

**Theorem SU.** Fix the four-torus experiment of §5, with one positive \(b<1\). To each continuous map \(F:Y\to Y\) of a nonempty compact metric space there is a compact perfect schedule \(S_F\subset[1,2]\) of upper box dimension zero with these properties.

1. Every equal-total relation is homogeneous in the list lengths. A common additive stationary realization exists with continuous hidden steps, exponential tails and four separated coordinates. Its least dimension under (AC2) is four.
2. The abstract controls, their topology and just **pair-sum equality** among controls determine \((Y,F)\) up to topological conjugacy. No orientation ambiguity remains. The reconstruction uses no labels for individual controls.
3. The topology and pair-sum equality themselves follow from a single letter's two-observation probabilities indexed by the abstract gap controls. In the more general SH class they follow from the word entries through three observations. For the fixed four-torus family two readings are optimal under this information protocol.

**Construction.** Take a Cantor space \(X\) with a continuous surjection \(\pi:X\to Y\), including a free Cantor factor on which \(\pi\) does not depend. For completeness, cover \(Y\) by finitely many nonempty compact sets of diameter at most \(1/2\), then cover each by smaller compact subsets, with diameters at most \(2^{-j}\) at depth \(j\). Paths through this finitely branching tree give points by intersection. At each depth use a fixed finite nonempty block of binary choices large enough to select each child from each parent, repeating choices as needed. This gives a continuous surjection from binary sequences. Take its product with a second binary space and forget the second coordinate in the map.

Embed \(X\) as a rationally independent Cantor set \(U\subset(1,2)\) of upper box dimension zero as in SO. Transfer \(\pi\) to \(U\). Along with all points of \(U\), include the following controls in \(S_F\):
\[
\begin{array}{ll}
 (u+v)/2 & u,v\in U,\\
 (3u+v)/4 & u,v\in U,\quad F(\pi(u))=\pi(v),\\
 (2u+v)/3 & u,v\in U,\quad \pi(u)=\pi(v).
\end{array}                                                     \tag{SU1}
\]
All parameter sets are compact. Each image is perfect since varying the free coordinate of one parameter preserves the condition and changes its value through arbitrarily close distinct points. Covering \(U\) at a common small scale proves upper box dimension zero for each image. Every control is a rational convex combination of vertices in \(U\). Independence implies that equal-total lists have identical total coefficients at every vertex and hence identical lengths. The constant grading one is continuous, and SH and the lower bound in §5 apply.

In fact fix the very same embedded \(U\) for all compact metric systems, varying only \(\pi\) and \(F\) in these rules. The single schedule
\[
       S_*=U\ \cup\ (U+U)/2\ \cup\ (3U+U)/4\ \cup\ (2U+U)/3
\]
contains every \(S_F\) as a closed subset and itself admits the constant grading one. Here scalar multiples and set sums have their usual meanings. One fixed hidden realization from SH on \(S_*\) works under every restriction. No transition, site placement or likelihood has to be redesigned for the encoded system.

**Inverse from pair sums.** A control is a vertex precisely when it is not the midpoint of two distinct controls. Indeed a rational convex combination equal to an individual vertex must be supported entirely there by independence. Each nonvertex midpoint in (SU1) has the displayed witnesses. A quarter point is the midpoint of \(u\) and the already present midpoint of \(u,v\). For a third point use the opposite third point, which is present by symmetry of the fiber relation, and \(u\). This recovers \(U\) without a proposed embedding.

For distinct recovered vertices \(u,v\), declare \(u\sim v\) if controls \(r,r'\) exist with
\[
                2r=u+r',\qquad 2r'=r+v .
\]
These equations force the two third points, which by independence can only come from the last rule of (SU1). With equality included this recovers exactly the closed equivalence relation \(\pi(u)=\pi(v)\). Thus \(U/{\sim}\) with its quotient topology is homeomorphic to \(Y\).

For two distinct quotient classes test representatives \(u,v\) for the existence of controls \(m,r\) with
\[
                2m=u+v,\qquad 2r=u+m .
\]
Now the forced value of \(r\) is the quarter point closer to \(u\). Its distinct coefficient pattern gives exactly the second rule of (SU1), with orientation. The test works for either all representatives or none. It gives the unique image class whenever that class differs from the starting class. In the absence of such a class assign the starting class itself. This recovers \(F\).

**Inverse from observations.** Choose any one of the nonconstant letters of the fixed torus experiment. Its centered likelihood is an eigenfunction of positive energy \(E\), so the two-reading covariance in SW is
\[
                       C(s)=A e^{-Es},\qquad A>0.
\]
Neither constant needs calibration. Its values give the control topology and
\[
       s+t=u+v\quad\Longleftrightarrow\quad C(s)C(t)=C(u)C(v).
\]
All the preceding tests therefore use one marginal and one two-reading entry at each abstract control. The same data are available on the discrete realization. For an arbitrary SH target, compare instead the covariances with a summed-out middle letter at gaps \((s,t)\) and \((u,v)\). Strict monotonicity in SW gives the same test, and one gap still recovers the topology. With only one reading, all marginals in the fixed experiment are identical across constructions, and even the abstract topological control spaces are all Cantor spaces. Thus one reading does not determine the dynamics.

This universality has a specific interpretation. Both chaotic and constant dynamics can be encoded by changing only the permitted gaps of the same smooth experiment. The dynamics enter through those gaps. They are recovered intrinsically from the resulting table, and are not inferred to govern the hidden sites. The arithmetic of the schedules can carry the full dynamics even when it poses no obstacle to continuous additive placement.

### 9.1. A single countable control alphabet suffices

Choose once and for all a countable dense \(D_*\subset S_*\). Use the same placement, now restricted to \(D_*\). For each \(F\) choose a subset \(D_F\subset D_*\) whose set of accumulation points is exactly \(S_F\). At stage \(j\) take a finite \(2^{-j}\)-net in \(S_F\) and choose fresh points of \(D_*\) within \(2^{-j}\) of its members. There are always fresh choices by perfectness of \(S_*\). The union of the finite batches has every point of \(S_F\) as a limit and has no other accumulation point since each batch is finite and their distances to \(S_F\) tend to zero.

The **unordered set of scalar two-reading covariances** on \(D_F\) suffices. Its derived set is exactly \(C(S_F)\) by compactness and injectivity of the continuous covariance map on \(S_*\). Apply SU in that derived set, using the product test for pair sums and the usual real topology. Thus all compact metric dynamics fit in restrictions of one countable list of transitions of one separated microscopic model. Only the subset of permitted controls varies. This uses exact countably infinite data and a topological operation on their values. The microscopic spacing, every kernel and the positive lower gap bound stay fixed.

### 9.2. Exact recovery has no uniform finite-accuracy entropy consequence

**Theorem SX.** Within the compact schedules of SU, those encoding finite systems and those encoding systems of arbitrarily high topological entropy are both dense in the Hausdorff metric. The approximations may keep any prescribed finite subset of the original controls, preserving **all words** on those controls exactly. The same density conclusion holds in Hausdorff distance of the covariance sets. In particular the inverse entropy functional is nowhere continuous in that metric.

**Proof.** Write the two closed relations on \(U\) as
\[
   E=\{(u,v):\pi(u)=\pi(v)\},\qquad
   A=\{(u,v):F(\pi(u))=\pi(v)\}.
\]
For each of the finitely many requested controls preserve a witnessing pair in (SU1) if it comes from either relation. Vertices and the full midpoint set are common to every construction.

For approximation by a finite system choose finite nets in \(E,A\), and add the specified witnessing pairs. Approximate \(\pi\) uniformly by a locally constant \(\pi'\) taking values in \(Y\), retaining its values at all the finitely many selected endpoints. This is possible by a sufficiently fine finite clopen partition separating distinct endpoints, taking one original value per cell. The image \(Y'\) is finite and is a net in \(Y\) of mesh at most the uniform approximation error. For \(y\in Y'\) let \(F'(y)\) be a closest point of \(Y'\) to \(F(y)\). Each selected pair remains in its prescribed relation, since if the exact target belongs to \(Y'\) it must be selected. Conversely any pair in a new relation has original residual \(d_Y(\pi(u),\pi(v))\) or \(d_Y(F(\pi(u)),\pi(v))\) tending uniformly to zero as the approximation error tends to zero, by uniform continuity of \(F\). On a compact domain the sublevel sets of a continuous nonnegative function approach its zero set in Hausdorff distance. Together with the retained nets this proves convergence of the relations and hence of the schedules. The fibers of \(\pi'\) are nonempty clopen sets and have no isolated points, as needed for the same perfect-set conclusion.

For high entropy choose a nonempty clopen \(V\subset U\) of arbitrarily small diameter disjoint from the finitely many selected endpoints. Split it into two nonempty clopen sets \(V_1,V_2\) and choose a homeomorphism from \(U\) onto \(U\setminus V_2\) fixing the complement of \(V\). This is obtained by replacing \(V\) with \(V_1\), both copies of the Cantor space. Transfer the original quotient map by this homeomorphism. On \(V_2\) take a separate Cantor presentation of the full shift on \(b\) symbols. Use the disjoint union dynamics on the two compact components. The transferred controls move by at most the diameter of \(V\). There are no new cross-component witnesses in \(E,A\), and every added control from the second component lies within that diameter of an original vertex. All requested controls remain. The full shift subsystem gives entropy at least \(\log b\), with \(b\) arbitrary. Finally the covariance is uniformly continuous on the common compact schedule, so the covariance sets converge as asserted.

For the countable protocol of §9.1, adding or deleting finitely many members of \(D_F\) leaves the derived set unchanged. Thus even arbitrary finitely many prescribed inclusions and exclusions from the universal countable alphabet can be met by every encoded system. No finite subrecord can supply the inverse in this class.
