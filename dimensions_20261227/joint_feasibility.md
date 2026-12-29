# A two-sided criterion for every pair of dimensions

## 1. Statement

Let the input be a real abstract finite band with unit, inner product, prescribed positive step \(\tau\), restricted self-adjoint action, closed threshold \(\beta=e^{-\tau\Lambda}\in(0,1)\), and all stationary positive-gap word tensors. Use the consistency tests of [the reached construction](../reconstruction_20261226/reverse.md). They include the Gram quotient, bounded shift and compressed insertions, regeneration of the tensors, injectivity and positivity of the compact reached step \(T\), simplicity at 1 and its complete observed cutoff. Denote the resulting data by \((\mathcal H,1,T,A_f)\). Failure excludes a smooth heat realization. Observation coordinates can be chosen in any orthonormal eigenbasis of the band. For two unmarked records, a single orthogonal transformation fixing 1 and respecting the restricted action must align every tensor. Such a transformation exists if every finite sublist admits one, by compactness of the orthogonal group. It is then legitimate to work on one aligned record.

Let \(\mathcal N\) be the set of integers passing [C2](compactness.md) with fixed separation \(a>0\), allowing any finite jump bound and a positive semidefinite reversible step. Allowing negative hidden spectrum just drops the lower matrix inequality. Use the exact-radius version if a jump cap is specified. Let \(\mathcal D\) be the set of integers passing [C](intrinsic_reverse.md), with ordinary normalized volume and no boundary. Both quantify over the invisible degrees of freedom appropriate to that side.

**Theorem JF.** Exactly the pairs in \(\mathcal N\times\mathcal D\) realize this record on both sides. Each nonempty factor is an integer upper ray. In particular the full answer for \(d=4\) consists of the integers \(n\in\mathcal N\) if the smallest element of \(\mathcal D\) is at most four, and is empty otherwise. Both tests can be expressed as existence of discrete choices and a sequence of integer bounds such that **every finite system of real polynomial constraints** in a specified list is feasible. The coefficients may use the intrinsic reached spectral data. This is an infinite criterion, with no guaranteed terminating negative decision procedure for the unrestricted integer choices.

Indeed each criterion is necessary independently. In the other direction both realizations induce the same tensors, hence the same marked reached representation. The induced isometry is unique on the dense half words for each fixed band identification. The invisible subspaces need not be isomorphic. Embedding sites in one more dimension preserves spacing and jumps. For a smooth realization multiply by a circle with first positive energy greater than \(\Lambda\) and pull back the probes. Heat preserves the original factor, and every new mode has energy above the cutoff. A single fixed circle works, with no shrinking process. This proves the product and upper-ray statements. The two minima depend on the record. They cannot generally be deduced from one another, as [the common planar family](intrinsic_plane.md) demonstrates. The discrete finite systems have already been given in C2. We prove the last assertion for the smooth side next.

## 2. Making the smooth completion test a sequence of finite tests

Use a real eigenbasis on the reached part, beginning with the unit and the observed basis. Its levels and all entries of \(A_f\) are fixed real input. For any proposed \(d\ge1\), append the missing eigenlines of C, ordering the entire orthonormal basis by nondecreasing energies \(\lambda_j\), \(j=0,1,\ldots\). Choose a strictly increasing injection of the reached basis into this enumeration, fixing the initial observed prefix, including all reached indices in case of ties. This countable choice is among integers. All remaining levels must exceed \(\Lambda\). Require a common integer \(A\ge1\) such that
\[
           (j+1)^2\le A(1+\lambda_j)^d,\qquad
           0\le\lambda_j\le A_j,\qquad \lambda_0=0 .           \tag{J1}
\]
Here \(A_j\) are individual integer boxes. Use an inverse-integer gap above \(\Lambda\) on the first unobserved level. Condition (J1) strengthens the liminf upper counting hypothesis of R to the ordinary Weyl upper bound. It is necessary on any smooth closed realization and sufficient for the implication used in R. It gives compact resolvent. A finite reached basis is allowed in this enumeration even though the full smooth basis is infinite.

Choose the number \(m\) of nonconstant coordinates through a finite spectral cutoff including the observed band. Impose an inverse-integer gap between \(\lambda_m\) and \(\lambda_{m+1}\). For a constant-only observed band take \(m\ge1\). Let \(P_i\) be real symmetric infinite matrices, \(1\le i\le m\), with \(-M I\le P_i\le M I\) on finite coordinate subspaces for a common positive integer \(M\). These tests give bounded self-adjoint extensions by density. For each observed nonconstant index \(i\), fix **every reached column**, including all above the cutoff. With the chosen injection \(\iota\), impose in coordinates
\[
           P_i e_{\iota(j)}=\sum_{k\ {\rm reached}}(A_{v_i})_{kj}e_{\iota(k)}
                              \qquad(j\ {\rm reached})
\]
including zero entries in all appended rows. Set \(u_0=e_0,\ u_{\epsilon_i}=e_i\) and introduce vector variables
\[
 u_\alpha\quad(\alpha\in\mathbb N_0^m),\qquad
 P_i u_\alpha=u_{\alpha+\epsilon_i},\qquad
 \sum_j (1+\lambda_j)^2|u_{\alpha,j}|^2\le B_\alpha^2,         \tag{J2}
\]
with positive integer \(B_\alpha\). Multi-index zero here denotes the constant monomial, and \(\epsilon_i\) is the \(i\)-th coordinate multi-index. The weighted norm inequalities are imposed on all finite initial sums. They give compact coordinate boxes and, by (J1), uniform \(\ell^2\) tails. In particular the part of each row pairing in (J2) from indices \(j\ge N\) has magnitude at most \(MB_\alpha A/(N+1)^{2/d}\). One may use the looser rational bound \(MB_\alpha A/\lfloor (N+1)^{1/d}\rfloor\). Enforce the equality by all initial sums with this latter tolerance.

For each basis index \(j\) and positive integer \(s\) choose a rational polynomial \(p_{js}\), requiring \(\|p_{js}(u)-e_j\|\le 1/s\), where \(p(u)=\sum_\alpha p_\alpha u_\alpha\). Use all finite initial sums of squared coordinates. The notation \(p(u)\) is linear in the monomial vectors. This is exactly cyclicity by rational approximation. Equations (J2) imply pairwise commutation on the monomials and hence everywhere. We can therefore use the joint spectrum \(Z\subset[-M,M]^m\) and its full-support probability law. No points of that set are variables in the tests.

For the smooth coefficient matrix \(B=(B_{ij})\) of R choose, for each entry, rational polynomials \(b_{ij,l}\) on the box \([-M-1,M+1]^m\), symmetric in \(i,j\), with
\[
            \|b_{ij,l+1}-b_{ij,l}\|_{C^l}\le2^{-l}
                        \qquad(l\ge1).                         \tag{J3}
\]
The norm is the maximum of the suprema of all partial derivatives of orders at most \(l\). These are polynomial tests on a real box with universal quantifiers, equivalently finite semialgebraic conditions by real quantifier elimination. Rational coefficients and degrees are again discrete choices. The limit is smooth on the interior with error at most \(2^{1-l}\) in \(C^1\). Conversely every smooth extension near \(Z\) admits such approximants after cutoff to a global smooth extension and polynomial approximation through order \(l\) with error below \(2^{-l-3}\). Rational coefficients are dense for each such finite-order approximation. The first coefficients \(h_i\) in the chain rule are already \(\lambda_i x_i\).

For every monomial \(p=x^\alpha\), impose in coordinates
\[
  \lambda_j u_{\alpha,j}
   =\left(\sum_i\lambda_i x_i\partial_i p
                    -\sum_{ih} B_{ih}\partial_{ih} p\right)(u)_j.   \tag{J4}
\]
An expression with a smooth coefficient on the right means use every polynomial approximation at level \(l\), with tolerance \(2^{1-l}\sum_{ih}\|\partial_{ih}p\|_{\infty,[-M,M]^m}\). Bounds by the corresponding sums of absolute coefficients times powers of \(M\) suffice. Such tests have only finitely many variables each. By the probability law the norm error of a coordinate is no larger than the sup error. Passing to all \(l\) gives precisely (J4). Thus the product rule on all polynomials holds, including its domain assertion by (J2).

## 3. Rank and drift without spectral points as variables

For a symmetric matrix \(B\) let \(D\) be the sum of squares of its \(d\)-rowed minors. Require \(D\ge 1/H\) on \(Z\) for a common integer \(H>0\). Enforce this by
\[
                    \int p^2(D-1/H)\,d\mu \ge0               \tag{J5}
\]
for all rational polynomials \(p\). Polynomial density and full support make (J5) equivalent to that pointwise inequality. The integral of a polynomial \(q\) is \(q(u)_0\). As with (J4), one uses each \(l\) with a tolerance calculated from (J3). More explicitly all coefficient functions and first derivatives are bounded by the first polynomial's coefficient-sum bound on the large box plus two. Include the bounds \(A_i\) on the finitely many energies. For each fixed polynomial expression in these quantities and the coordinates, bound the sum of the absolute first derivatives in the approximated variables on that rectangular range by the monomial triangle inequality. Multiply this number by \(2^{1-l}\) for the tolerance. This procedure also handles the drift test below.

By R, (J1)–(J5) imply constant rank \(d\), positivity and a smooth embedded manifold, with its volume possibly weighted. The zero-drift formula (10) of C contains \(B^+\). On a positive semidefinite matrix of rank \(d\), it is a rational function with denominator nowhere zero. For example use
\[
        B^+=\lim_{z\downarrow0}(B^2+zI)^{-1}B
       =\frac{[z^{m-d}]\operatorname{adj}(B^2+zI)B}
                   {[z^{m-d}]\det(B^2+zI)} .
\]
Diagonalization gives the identity and strict positivity of the denominator, with \([z^a]\) denoting coefficient extraction. Clear this denominator in (10), forming scalar residuals \(R_i\) which are polynomials in the entries, their first derivatives, the coordinates and the finite energies. Require \(\int R_i^2d\mu=0\) in the same approximated manner as (J5). Full support gives zero drift everywhere. If \(m<d\), the rank test fails and the drift formula need not be used.

Once the countable discrete choices have been made, all real variables lie in compact intervals. Every remaining finite constraint is closed and uses only finitely many coordinates. Thus feasibility of every finite prefix is equivalent to one simultaneous solution by compactness. From a smooth realization choose its actual embedding coordinates, approximants and bounds as above. Conversely the simultaneous solution meets all hypotheses of the smooth completion theorem C. The resulting geometry has the specified dimension and cutoff. This proves JF. \(\square\)

## 4. Quantifiers and limits of this criterion

For a fixed record the dimension question therefore has a precise form
\[
 \exists\,\text{integer choices and bound sequences}\quad
 \forall N\quad\exists\,\text{finite real arrays satisfying the first }N
                                  \text{ constraints}.
\]
The discrete and smooth arrays are independent conditional on the given record. The criterion does not assume that the microscopic site set and the continuum are two presentations of a prior system. It only derives a common action on what the measurements reach. The spectral data in these tests can themselves require the entire infinite record. The integer choices include sequences of rational approximation coefficients and placements of hidden spectral levels. Neither a claim of numerical practicability nor a finite stopping guarantee follows. [W+](finite_witness.md) supplies a much stronger finite conclusion in a class with a generic obstruction. [The simultaneous support examples](intrinsic_plane.md) and [the sensitivity examples](intrinsic_sensitivity.md) show why neither one integer nor a small finite transcript provides a general answer.

Two further qualifications apply. At a prescribed microscopic graph already included in the input, use its own actual cutoff and word tensors, or the [fixed graph dual test](../reconstruction_20261226/graph_criterion.md) when only the support is given. When a system comes with extra observables, an entire Markov semigroup, coincident-time products or a required equality of pointwise algebras, the criterion applies to the stated positive-gap restriction only. Entire measure algebras would already distinguish atoms from a positive-dimensional smooth volume.

## 5. A version on raw transcripts, including coincident observations

**Theorem JT.** For a finite or countable specified list of word entries, including any choices of zero waits, the same finite-system form applies directly to the input numbers, step, band and thresholds. The test needs no spectral data extracted from an infinite transcript. For a given choice of all integer parameters and bounds, failure is witnessed by a finite subsystem and persists on a neighborhood of the finitely many measured entries used in that subsystem. A union over choices need not share this stability.

The band is a fixed valid input as in C2, with simple unit eigenline and other multipliers in \([\beta,1)\). The stability claim concerns the measured entries at fixed band, step and chosen bounds. For partial entries specified in a different frame, insert the corresponding linear combinations of eigenbasis multipliers in each slot. With an unknown common orthogonal identification these combinations use one orthogonal matrix variable. Unlisted entries are unconstrained and may differ between the two completions.

Use C2 unchanged on the discrete side. On the smooth side omit all references to the reached basis and restriction in (J1)–(J5). The full eigenbasis now starts with the given observed basis, ordered by energy. Fix those finitely many energies by the measured action, or use the closed exponential graph described below. Put the first subsequent level strictly above \(\Lambda\) by an inverse-integer gap. Retain all rank, drift and density tests. In particular \(P_i\) acts by multiplication by the \(i\)-th eigenfunction on the reconstructed space for the entire chosen prefix through \(m\), including every observed function. Use \(I\) for the unit probe.

Introduce real numbers \(t_j\in[0,1]\) for the heat eigenvalues. The conditions \(t_j=e^{-\tau\lambda_j}\) can use all Taylor polynomials of the exponential at zero through orders \(l\), with error at most \((\tau A_j)^{l+1}/(l+1)!\) on the prescribed energy box by the Lagrange remainder. Fix the observed \(t_j\) by the given action. The parameter \(\tau\) is an input coefficient. One may similarly encode \(e^{-\tau\Lambda}=\beta\) if needed. This uses constants only from the original problem and rational numbers.

For each requested word compute from the right starting at \(e_0\). Introduce intermediate vector variables for each multiplication by an observed \(P_i\) and each waiting operation \(\operatorname{diag}(t_j^k)\). Wait equations are coordinatewise polynomial for every integer \(k\ge0\), with \(k=0\) the identity. For every intermediate vector \(v\), choose an integer \(B_v\) and impose \(\sum_j(1+\lambda_j)^2v_j^2\le B_v^2\) as in (J2). Multiplication equations are then imposed by the same finite row-sum tests with uniform tail tolerance as in (J2). Impose equality of the zeroth coordinate of the final vector to the specified entry. These extra regularity bounds are necessary since finite products and heat translates of smooth functions are smooth, even for zero waits. Conversely these operations are now forced by boundedness, the row equations and the spectral theorem. Thus the new tests are necessary and sufficient. They require no half-word density or consistency assumptions beyond the supplied entries.

For fixed discrete choices all real domains are compact, and the constraints on the measured entries are closed. If there is no simultaneous solution a finite collection already has empty intersection. Restricted to these finite constraints the set of passing entries is closed by projection along compact auxiliary coordinates, giving the tolerance assertion. The same reasoning treats one common orthogonal change of coordinates as an additional compact real matrix variable. Any missing observed entries should simply go unconstrained, with the fixed basis and actual step used at each occurrence. This proves JT. \(\square\)

The extra strength is useful for distinguishing two assertions. In JT a single choice of integer bounds must work at all finite stages. Feasibility of each finite transcript after independently changing all bounds, smooth geometries or jump ranges is a weaker assertion. In contrast [W+](finite_witness.md) produces a finite refutation at fixed dimension and jump bound in its generic setting even after quantifying over all amplitude bounds and all hidden spectral behavior.
