# Positive reversible realization from the observed tensors

26 December 2026. This note treats abstract real data. A continuum source need not be given. It complements the construction for a known source in [time_moments.md](time_moments.md). The companion [sphere result](atomic_spheres.md) shows that the positivity cost above Gram rank can be arbitrarily large, even for a fixed finite four-factor protocol and a fixed manifold type.

## 1. Scope

Let \(B\) be the observed finite-dimensional real Hilbert space, with unit vector \(e\) denoting the constant 1. Its specified step \(T_B\) is self-adjoint, fixes \(e\), and has spectrum in \([\beta,1]\) for \(0<\beta<1\). For a strictly positive stochastic matrix, require the 1-eigenspace to be exactly \(\mathbb Re\). A realization is an \(N\)-site stochastic matrix \(P\) with positive stationary masses \(w_i\), reversible for those masses, and a unital isometric identification of \(B\) with its **whole** spectral subspace for multipliers at least \(\beta\), intertwining \(T_B\). We test strict entrywise positivity first. The weak case permits zeros. We can additionally require \(P\) to be positive semidefinite as an operator on \(L^2(w)\).

The tests have two parts. A set of normalized evaluation vectors and masses satisfies a rank-one moment decomposition over a locus read from the data. Once that decomposition is chosen, all remaining transition variables can be eliminated by one convex test. In particular, a negative result from the second test for one set of sites rules out those sites. Ruling out a realization requires excluding all decompositions.

## 2. The reached data at arbitrary integer waits

Take all the stationary tensors through \(2r\) or \(2r+1\) insertions at arbitrary nonnegative integer waits, \(r\ge1\), as in [Section 4 of the repeated-observation note](time_moments.md). The following consistency checks are part of the criterion when no realizing system is known.

* Use the formal half words of at most \(r\) insertions, starting from \(e\), with insertions by members of \(B\) and arbitrary propagation after each insertion. Join two halves by reversing one half, summing the meeting waits and using the recorded word as their Gram entry. Require consistent multilinearity, the unit and padding identities, and a symmetric positive semidefinite Gram table of finite rank \(h\). Let \(H\) be its quotient by null vectors, containing the given \(B\) isometrically with its given unit.
* Increasing the final propagation by one must descend to a self-adjoint \(T:H\to H\), extending \(T_B\) with the unit fixed. Insertion at the end of a half of length at most \(r-1\) must descend to a linear map \(M_f:D\to H\) for \(D\) the span of such shorter halves, linear in \(f\in B\), with \(M_e\) the inclusion and \(M_fe=f\).
* For odd order, joining the two halves with an extra middle insertion defines \(\langle u,A_f v\rangle\). Require these to descend to self-adjoint \(A_f:H\to H\), linear in \(f\), with \(A_e=I,\ A_f|_D=M_f\). Equivalently these are the given compressions of multiplication. In both parities require the indicated joins to recover all the prescribed entries, including entries with several possible splittings.

These operations are finite linear algebra when an exact finite representation of the reached table, shift and insertion data is supplied. If given just an infinite list, the criterion quantifies over that list. It makes no assertion that a fixed finite prefix certifies its unseen tail.

Define the following real algebraic set in the recovered Hilbert space:
\[
 Z=\{z:\ \langle z,e\rangle=1,\quad
  \langle z,M_f u\rangle=\langle z,f\rangle\langle z,u\rangle
                   \quad(f\in B,\ u\in D)\}.
\tag{1}
\]
Only basis pairs are needed. The **moment condition at \(N\)** is the existence of \(z_i\in Z,\ w_i>0\), \(1\le i\le N\), with
\[
 \sum_i w_i z_i z_i^\top=I_H,\qquad
 \sum_i w_i\langle z_i,f\rangle z_i z_i^\top=A_f
                      \quad(f\in B,\ \text{odd order only}).
\tag{2}
\]
Repeated \(z_i\) are allowed. In (2), the identity paired with \(e,e\) gives \(\sum w_i=1\). Put
\[
  (Ju)_i=\sqrt{w_i}\langle z_i,u\rangle,\quad
  s=Je=(\sqrt{w_i})_i,\quad Q=I-JJ^\top.
\]
Then \(J:H\to\mathbb R^N\) is an isometry. The actual unweighted site values are \(\langle z_i,u\rangle\).

## 3. An exact cone test eliminating the transition

Use \(a=0\) if positive semidefiniteness is required, \(a=-1\) otherwise. A reversible stochastic matrix has spectrum in \([-1,1]\) by Jensen's inequality and stationarity. Require
\[
             aI\le T|_{H\ominus B}<\beta I .
\tag{3}
\]
For symmetric \(X\), let \(X_+\) denote its positive spectral part. Let \(\mathcal Y_N\) be the compact simplex of symmetric **entrywise** nonnegative matrices \(Y\) with \(\sum_{ij}Y_{ij}=1\). Define
\[
 d_\gamma(J)=\min_{Y\in\mathcal Y_N}
 \left\{\operatorname{tr}\big[Y(JTJ^\top+aQ)\big]
      +(\gamma-a)\operatorname{tr}\big[(QYQ)_+\big]\right\}.
\tag{4}
\]
This is a convex minimization for each \(J\).

**Theorem A1.** Subject to the consistency checks, a strictly positive \(N\)-site realization exists if and only if (3) holds and some decomposition (1)–(2) has \(d_\beta(J)>0\). For the weak entrywise version replace the last condition by \(d_\gamma(J)\ge0\) for some \(a<\gamma<\beta\). The strict spectral cutoff remains in force in the weak version.

**Proof.** Reversibility joins any two halves by their inner product, so every realization intertwines the recovered \(H\) isometrically with the reached space in \(L^2(w)\). The unweighted site functionals on \(H\) give the \(z_i\) by the Riesz representation, and multiplication and the odd compression give (1)–(2). Symmetrize \(P\) by \(S=\operatorname{diag}(s)P\operatorname{diag}(s)^{-1}\). Its restriction to \(JH\) is \(JTJ^\top\) there, and the orthogonal complement reduces \(S\). All symmetric completions with unseen eigenvalues between \(a\) and \(\gamma\) inclusive are exactly
\[
               S=JTJ^\top+aQ+R,\qquad 0\le R\le(\gamma-a)Q .
\tag{5}
\]
For the compact convex set in (5), the maximum of the least matrix entry equals \(d_\gamma(J)\). Indeed the minimum entry of a symmetric \(S\) is \(\min_{Y\in\mathcal Y_N}\operatorname{tr}(YS)\). Interchange minimum and maximum by finite-dimensional bilinear minimax, or separate the set from the translated closed nonnegative orthant at every infeasible level. For fixed \(Y\), maximizing \(\operatorname{tr}(YR)\) selects the positive eigenspaces of \(QYQ\) in the unseen space, which gives (4).

For strict positivity use \(\gamma=\beta\). If the maximum is positive, reducing \(R\) by a sufficiently small positive fraction preserves all strict entries and puts the missing eigenvalues strictly below \(\beta\). For weak positivity a solution already has some common upper bound \(\gamma<\beta\) in finite dimension, which is why weak feasibility exactly at the endpoint is insufficient.

Conversely, (5) fixes \(s\) since \(Te=e\), so the inverse symmetrization is stochastic and reversible with the desired masses. Its complete retained space is \(JB\) in the symmetric coordinates, by (3) and the upper bound. Equations (1) transport each insertion up to the prescribed half length, and the shift transports every propagation. Pair halves and use the second part of (2) for an odd middle factor. Every required tensor follows. No point correspondence was an input. \(\square\)

**Consequences for the first test.** The moment condition is a length-\(N\) conic representation over the images
\[
            z\longmapsto (zz^\top,(\langle z,f\rangle zz^\top)_f),
\]
retaining just the first coordinate for even order and using a basis in the other coordinates for odd order. When \(Z\) is compact and no site bound is imposed, static feasibility here is equivalent to nonnegativity of every linear test on the target that is nonnegative on this image. Compactness and the coordinate \(\langle z,e\rangle^2=1\) give a closed cone, and a representation of length at most the dimension of its linear span. Without compactness, nonnegativity in the dual only tests membership in the closure. A sufficient case in which no additional search for the transition is needed is
\(\langle z,Tz'\rangle>0\) for all \(z,z'\in Z\), together with (3). Then \(JTJ^\top\) itself works. In general the second test is material, as Section 6 shows.

**A rank obstruction from the odd data.** For \(f,g\in B\),
\[
                     N\ge h+\tfrac12\operatorname{rank}[A_f,A_g].
\]
Indeed the commuting diagonal multipliers on the sites have block matrices relative to \(JH\) and its complement. Their upper left commutator gives \([A_f,A_g]=C_g C_f^\top-C_f C_g^\top\), with \(C_f,C_g\) having at most \(N-h\) columns. This is a lower bound, generally far from sufficient.

## 4. When the least model is identified

**Theorem A2.** With strict entrywise positivity, in the arbitrary-wait problem the following statements hold.

1. The least size is the first \(N\ge h\) satisfying Theorem A1. All larger sizes are feasible once one is. For any feasible size above \(h\) there are continuously many nonisomorphic models, even with their site evaluations and masses held fixed.
2. At size \(h\), the criterion for even order is an orthonormal basis \(u_i\) of \(H\) with \(\langle u_i,e\rangle>0\), \(z_i=u_i/\langle u_i,e\rangle\in Z\), and \(\langle u_i,T u_j\rangle>0\) for all \(i,j\), together with (3).
3. At size \(h\) and odd order the basis must be a simultaneous real orthonormal eigenbasis of all \(A_f\), with the same positivity tests on \(e,T\). Equation (1) is then automatic. Among feasible models at this size, the unmarked mass and transition structure is unique up to permutation **if and only if** all the joint eigenspaces are one-dimensional.

**Proof.** One can split a site into two positive masses adding to the old one, distribute every transition to the original site proportionally among the copies, and give both copies the split outgoing row. This is reversible, preserves the pulled-back observables and adds a zero eigenvalue. For any feasible model with \(N>h\), adding \(\epsilon Q\) to its symmetric matrix preserves the reached action, the unit, the requested lower spectral bound and for sufficiently small \(\epsilon>0\) the strict entries and strict upper cutoff on the unseen space. The trace changes strictly, distinguishing the models.

At size \(h\), \(J\) is orthogonal, its rows are \(u_i^\top\), the masses are \(\langle u_i,e\rangle^2\), and there is no free transition block. At odd order, (2) is simultaneous diagonalization, and conversely the eigenvalue of \(A_f\) on \(u_i\) must equal \(\langle z_i,f\rangle\) by \(A_fe=f\). Applying the eigenvector equation to \(D\) proves (1). For one-dimensional joint eigenspaces the signs are fixed by \(e\), leaving only permutation. If a joint eigenspace has dimension at least two, rotate two of its basis vectors by a small angle. Their positive overlaps with \(e\) persist and their squared overlaps vary, as do the unordered mass lists on a sufficiently small one-sided interval. Transition entries stay positive by openness. Thus nonisomorphic models exist even at the rank minimum. \(\square\)

At odd order with simple joint spectrum this is an explicit reconstruction algorithm with no site search. Even a unique minimum does not identify an unrestricted model, because the splitting construction remains available.

## 5. Exact finite observation lists

The preceding theorem used an invariant reached space. At finite waits the action need only be known on a subspace. Requiring invariance of all observed end states can reject genuine realizations. Here is a version with the unknown completion of the partial shift handled explicitly.

Expand the finitely many requested tensors on a basis of \(B\). Starting at \(e\), traverse each word from right to left, retaining a formal vector for each insertion and each individual step of propagation, including terminal states. Adjoin \(B\), and use one vector per repeated state expression. Seek a positive semidefinite Gram completion of this finite list of rank \(h\le N\), enforcing the given band Gram table and any prescribed inner products. In particular a scalar word is the inner product of its terminal state with \(e\). On the quotient \(H\) require:

* the listed shifts together with \(T_B\) descend to a well-defined linear map \(T_0:D_0\to H\) on the span of their sources and \(B\),
* \(T_0|_B=T_B\), and \(T_0(D_0\ominus B)\perp B\), with compression to \(D_0\) self-adjoint,
* in place of (1) impose \(\langle z,v\rangle=\langle z,f\rangle\langle z,u\rangle\) for every actual insertion \(u\mapsto v\) by \(f\), and \(\langle z,e\rangle=1\). Use the first identity in (2) for a positive decomposition, defining \(J,s\) as before.

Unknown Gram entries represent actual finite uncertainty. No propagation outside the requested words has been guessed. If some vectors are specified only by linear combinations, use their combinations in the stated tests. Redundant Gram entries can be fixed by observed joins whenever available.

In symmetric site coordinates split the space as \(JB\oplus U\oplus C\), with \(U=J(D_0\ominus B)\), \(C=(JD_0)^\perp\). The \(B\)-block is known and uncoupled, and the two blocks \(A,E\) of \(JT_0J^\top|_U\) into \(U,C\) respectively are known once the decomposition is chosen. Write
\[
 S(X)=(JT_BJ^\top)|_{JB}\ \oplus\
          \begin{pmatrix}A&E^\top\\ E&X\end{pmatrix}.
\]
Interpret \(JT_BJ^\top\) with \(T_B\) zero-extended beyond \(B\). For \(\gamma=\beta\), require
\[
 aI\le A<\gamma I,\qquad E\ker(A-aI)=0,
\]
\[
 L=aI_C+E(A-aI)^\dagger E^\top,\quad
 R_\gamma=\gamma I_C-E(\gamma I-A)^{-1}E^\top,\quad
 W=R_\gamma-L>0 .
\tag{6}
\]
Here the dagger is the inverse on the range and zero on the kernel. All strict matrix inequalities on the zero space are vacuous. For \(Y\in\mathcal Y_N\), let \(Y_C\) be the compression to \(C\). Set
\[
       D_\gamma=\min_{Y\in\mathcal Y_N}
       \left\{\operatorname{tr}(YS(L))+
       \operatorname{tr}\big[(W^{1/2}Y_C W^{1/2})_+\big]\right\}.
\tag{7}
\]

**Theorem A3.** An exact finite-list realization with strict entries exists at \(N\) if and only if some Gram completion and decomposition as above satisfy (6) and \(D_\beta>0\). Under weak entrywise positivity use (6) at some \(a<\gamma<\beta\) and \(D_\gamma\ge0\). If a strict realization has \(\dim D_0<N\), the finite observations admit continuously many nonisomorphic models at the same \(N\).

**Proof.** For the lower spectral bound, completing squares on the range of \(A-aI\) and testing its nullspace give exactly the first inequality at the lower endpoint, the kernel condition, and \(X\ge L\). For the strict upper bound \(\gamma I-A>0\), completing squares gives \(X<R_\gamma\). Therefore the spectral interval is feasible precisely with the stated conditions and \(W>0\). On its closure the free increment is \(X-L=W^{1/2} Z W^{1/2}\), \(0\le Z\le I\). The minimax computation from (4) gives (7). A positive maximum permits shrinking \(Z\) by a small fraction, giving strict upper slack. In the weak entrywise case choose \(\gamma\) strictly above the omitted spectrum of a realizing matrix and below \(\beta\). Conversely a weak solution with \(X\le R_\gamma\) then already suffices. The Gram and insertion conditions transport each finite word by induction, and all observations agree by the terminal pairings. If \(C\ne0\), adding a small positive multiple of its orthogonal projector preserves all the data and changes the trace. \(\square\)

This finite test allows the end of a known chain of propagations to couple to previously unseen vectors. It removes all transition parameters after the Gram and evaluation stages. It need not be computationally inexpensive. The search over normalized evaluation vectors and incomplete Grams is generally nonconvex.

**Exact graph support.** Both theorems also admit prescribed zeros. Fix a symmetric set \(E_0\) of allowed ordered pairs, specifying diagonal entries as well. To require the support to equal \(E_0\), use \(\gamma<\beta\) as in the weak version, and denote by \(s_\gamma(Y)\) the expression inside braces in (4) or (7), now evaluated on arbitrary symmetric \(Y\). Replace the last positivity test by
\[
   \exists\,\eta>0\quad
   s_\gamma(Y)\ge\eta\sum_{(i,j)\in E_0}Y_{ij}
   \quad\text{for every symmetric }Y\text{ with }
          Y_{ij}\ge0\ \text{on }E_0 .
\]
There is no sign restriction on \(Y\) away from \(E_0\), and by homogeneity one may restrict to \(\|Y\|_F\le1\). Indeed \(s_\gamma\) is the support function of the compact set of spectral completions. The other closed convex set has entries at least \(\eta\) on \(E_0\) and zero elsewhere. Its infimum pairing with \(Y\) is finite exactly for the stated signs and equals the displayed right side. Strict separation in the disjoint case proves necessity and sufficiency. Use \(\eta=0\) to require only containment of the support. This gives a test also for a degree bound by a finite union over edge sets. The free perturbations in the uniqueness results need not preserve a prescribed sparse support.

## 6. An exact cardinal jump in a complete first band

Suppose \(B=\mathbb Re\oplus\mathbb R^d\), \(d\ge2\), with multiplier \(\lambda\) on the centered part, \(0<\beta\le\lambda<1\). Require tensors through three insertions at arbitrary waits, with zero centered third tensor and identity centered covariance. These are exactly the first-band data of the round \(S^{d-1}\) when the scales and threshold agree. All waits factor through the outer band eigenfunctions by reversibility, so static third moments suffice once the band action holds. The rank is \(h=d+1\).

Put
\[
                  t=\frac{\lambda-\beta}{1-\beta},\qquad
                  \varphi=\frac{1+\sqrt5}{2}.
\]

**Theorem A4.** Both for weak and strict entrywise positivity, with or without positive semidefiniteness, the least size is
\[
 \begin{array}{ll}
 2d & \text{if } 0\le t<1/d,\\
 2d+1& \text{if } 1/d\le t<1/(d-2+\varphi).
 \end{array}
\]
At the endpoint \(t=1/d\), a \(2d\)-site model with the same moments and band eigenvectors can be obtained if extra eigenvalues **at** the cutoff are permitted. The requirement that the observed band be complete rules this out.

**Proof, the evaluation geometry.** Let \(x_i\in\mathbb R^d\) be the site values of an orthonormal centered basis. For a vector \(b\) not perpendicular to any nonzero \(x_i\), the \(d\)-dimensional span of the columns of \((\sqrt{w_i}x_i^\top)_i\) is totally isotropic for the diagonal form with entries \(b\cdot x_i\), by the zero cubic moments. Discard zero rows. Projection of this space onto the positive coordinates is injective, and likewise for negative coordinates. Hence there are at least \(d\) of each sign. Equality \(N=2d\) requires exactly \(d\) of each for every generic \(b\), and no zero rows.

Crossing the hyperplane perpendicular to one line of the \(x_i\), away from all the other hyperplanes, shows that the two rays of every such line have equal numbers of sites. There must be at least \(d\) lines to span, so there are exactly \(d\) independent lines and one point on each ray. The zero mean and the zero third tensor imply on each line separately that its two positive distances \(a,b\) and weights \(w_+,w_-\) satisfy \(w_+a=w_-b\), \(w_+a^3=w_-b^3\). Thus the two weights agree and the distances agree. The identity covariance now makes the directions orthogonal, with each pair having total mass \(p_i\) and distance \(1/\sqrt{p_i}\) from zero.

**Proof, the spectral constraint.** In symmetric site coordinates let \(v_i,o_i\) be the normalized sum and difference of the two coordinate vectors of pair \(i\). The constant is \(s=\sum_i\sqrt{p_i}v_i\), and the centered band is the span of the \(o_i\). Therefore
\[
 2 S_{i+,i-}=\langle v_i,Sv_i\rangle-\lambda
       \le p_i+\gamma(1-p_i)-\lambda
\]
for a common \(\gamma<\beta\) bounding the hidden spectrum from above. Nonnegativity forces \(p_i>t\) for every pair. Conversely if \(p_i>t\) for all \(i\), take \(0\le\gamma<\beta\) sufficiently close to \(\beta\) and act by \(\gamma\) on the unseen subspace. The displayed entries are strictly positive and all between-pair entries are positive multiples of \(1-\gamma\). This is positive semidefinite. The sum \(\sum p_i=1\) proves the first threshold. With \(p_i=1/d\) and \(\gamma=\beta\) the upper endpoint gives zero opposite entries, explaining the distinction about completeness.

**Proof, one more site.** Use \(d-2\) orthogonal antipodal pairs of total masses \(p_i\) with the same normalization, and a regular pentagon in the orthogonal two-plane of total mass \(p_0\) and radius \(\sqrt{2/p_0}\), equally weighted on its vertices. The resulting covariance is the identity. Each group has zero mean and vanishing third moments, for the pentagon by summation of the nonconstant Fourier modes of orders at most three. Write \(\Pi\) for the orthogonal projector onto the centered columns. Set
\[
                    S=\gamma I+(1-\gamma)ss^\top+(\lambda-\gamma)\Pi .
\]
The opposite-pair inequalities require \(p_i>(\lambda-\gamma)/(1-\gamma)\). The smallest pentagon off-diagonal is \(\big[(1-\gamma)p_0-\varphi(\lambda-\gamma)\big]/5\) since the pentagon block of \(\Pi\) has entries \(2\cos(2\pi(j-k)/5)/5\). Between groups all entries are strictly positive. The desired masses exist if \((d-2+\varphi)t<1\) by choosing \(\gamma\) just below \(\beta\). The lower bound for \(2d\) completes the proof. \(\square\)

**Four-dimensional instance.** On \(S^4\) of radius 1, take \(\tau=\log(5/3)/4\), \(\beta=1/2\), hence \(\Lambda=4\log 2/\log(5/3)\in(4,10)\). Then \(d=5\), \(\lambda=3/5\), \(t=1/5\). The Gram rank is 6, the least static cubature for third moments has 10 sites, and the least positive complete-band realization has exactly 11. The jump is caused by hidden spectral exclusion, not by extra information at long waits. With the same step and \(\beta=\lambda\), 10 suffice. Neither least model is unique by Theorem A2. The third moments alone do not force any spherical evaluations or a four-dimensional continuum. The sphere supplies these data as one example.

One exact choice in the 11-site construction is \(\gamma=49/100\), \(p_i=27/125\) on each of the three pairs and \(p_0=44/125\) on the pentagon. Its least transition entry is \(1/12500\).

## 7. Two different local mechanisms first distinguished by six insertions

The freedom above Gram rank need not come from duplicating sites or changing the values of the probes. Here are two explicit short-range graphs on the same set with the same masses. All their **static** moments agree with one another at every order. Their full first-band stationary tensors through five insertions at arbitrary integer waits agree exactly with those of a four-torus. A six-factor tensor with one unit wait distinguishes them. The transition entries are nonnegative and the operator spectra strictly positive.

Let \(u\) be the unique root in \((0,1)\) of \(u^3+u^2+u-2=0\). Direct substitution gives \(0.810<u<0.811\). Set \(p=2(1-u)\in(0.378,0.380)\), \(\tau=-\log u\), and take the unit-radius rectangular product of four equal circles with \(1\le\Lambda<2\). The discrete state space is \((\mathbb Z/6)^4\) with uniform mass. At each step a random subset of the four coordinates is selected. Independently on the selected coordinates add \(+1\) or \(-1\) with equal probabilities. Both constructions are symmetric.

* In the product chain select coordinates independently with probability \(p\).
* In the second chain select a subset uniformly conditional on its size \(j\). Give the sizes the probabilities
\[
 w_4=0,\quad w_3=1/8,\quad
 w_2=6p^2-3/8,\quad w_1=4p-12p^2+3/8,\quad
 w_0=1-w_1-w_2-w_3.
\]
These are positive for \(j\le3\) by the interval for \(p\). The two chains have degrees 80 and 64, excluding loops, so they cannot be isomorphic. Both have positive holding and nearest single-coordinate moves.

Write \(I_a\) for the activity indicator of coordinate \(a\). Both chains satisfy \(\mathbb E I_a=p,\ \mathbb E I_a I_b=p^2\) for \(a\ne b\), by the first two factorial moments of the subset size. For a character of frequency \(k\) the multiplier is
\[
          F(c_1,c_2,c_3,c_4)=\mathbb E\prod_{a:I_a=1} c_a ,
       \qquad c_a=\cos(\pi k_a/3).
\]
A single frequency \(\pm1\) gives \(1-p/2=u\). Frequency \(\pm2\) on one axis gives \(1-3p/2=3u-2=u^4\) by the cubic, and two distinct first frequencies give \(u^2\). These are precisely the heat multipliers on the degree-two products of the nine-dimensional first band.

For completeness of that band, the independent chain has positive one-coordinate factors at least \(1-2p>0\), with every higher multiplier at most \(u^2\). In the second chain the multiaffine polynomial \(F\) on \([-1,1]^4\) takes vertex values indexed by the number of negative coordinates:
\[
 1,\qquad 1-2p,\qquad (1-2p)^2,\qquad
 1-6p+12p^2-2w_3,\qquad 1-2(w_1+w_3).
\]
Each of the last four lies strictly between 0 and \(1/2\) by the bounds on \(p\). Thus \(F>0\). If any \(c_a\le-1/2\), multiaffine interpolation gives weight at most \(1/4\) to the all-positive vertex and hence \(F\le5/8<u^2\). For the remaining characters all coordinates are 1 or \(1/2\), and \(F\) is nondecreasing on that cube. Two or more nonzero frequencies therefore give at most \(u^2\). This proves the exact cutoff for both graphs for every chosen \(1\le\Lambda<2\).

Sending the first characters to the corresponding six-cycle characters now exhibits the unital isometry. Products of at most two band functions propagate with their exact heat multipliers for arbitrary integer times. Uniform quadrature on the four cycles integrates all products through five insertions since no nonzero frequency of absolute value at most five is a multiple of six. Pairing the halves proves the claimed tensor equivalences, including every possible choice of the band arguments. The sites are separated by the probes, since the first complex characters identify all four residues.

Finally put \(h=\cos x_1\cos x_2\cos x_3\). The six-factor tensor \(\langle h,Ph\rangle\) equals one eighth of
\[
          1-\tfrac32p+\tfrac34p^2-\tfrac18\mathbb E I_1 I_2 I_3 .
\]
The last expectation is \(p^3\) for the product chain and \(w_3/4=1/32\) in the second chain. Thus the product chain agrees on this particular tensor with the continuum value \(u^3/8\), while the second chain does not. This does not claim agreement of all sixth moments with the continuum. The static six-cycle quadrature itself fails at degree six.

There is also an unmarked distinction in the sixth-order data. From the fourth static tensor recover the individual first-frequency lines in the complexified band by the condition \(\|f\|_4=\|f\|_2\) with the probability normalization. It means constant modulus. On the continuum a finite Laurent polynomial of constant modulus has one frequency: choose a linear functional giving distinct values on its support. The extreme difference has a unique contributing ordered pair in \(|f|^2\), impossible for constant modulus if the support has two or more points. The same conclusion holds on the graphs from equality of the fourth norms with the continuum. With the constant fixed and conjugation preserving pairs, an equivalence can only permute the four axes, reverse them and change the phases of their characters. The multiplier on the product of any three distinct axes is independent of these choices and is obtained by pairing that product with its conjugate across one unit wait. It differs in the two chains. Consequently no other identification of the band restores the six-factor equivalence.

The exact checks in [atomic_checks.py](atomic_checks.py) cover the 11-site certificate, the cycle probability intervals and one explicit symmetric interpolation move from [the local construction](atomic_local.md). They supplement the general arguments above.

## 8. A dimension-dependent lower bound from the finite data alone

This bound applies without knowing a manifold, and need not extract the full evaluation geometry. It uses one statically recovered quadratic relation and a gap in the conditional second moments of a single step. The ambient coordinate count \(b\) need not equal the rank \(d\) that enters the estimate.

Choose a tuple \(f=(f_1,\ldots,f_b)\) in the observed space with \(b\ge2\) and \(\||f|^2-1\|_2=0\) in the static fourth tensor. The choice can be any one satisfying this test. Form the Hilbert space \(H_2\) of polynomials through degree two in \(f\) modulo the static Gram radical. Use central waits 1 and 2 between two such polynomials, taking other gaps zero. Require the corresponding two bilinear forms to have matrices \(T,T^2\) for a common self-adjoint \(T\) on \(H_2\), fixing 1. This is an observable hypothesis. In every reversible realization, \(P\) then preserves the realized \(H_2\) and agrees with \(T\) on it. Indeed the squared norm of the unseen component on \(u\) equals \(\langle u,T^2u\rangle-\|Tu\|^2\).

Let \(Z_2\subset S^{b-1}\) be the locus of all static null polynomials of degree at most two. Evaluation of members of \(H_2\) is well defined there. At \(x\in Z_2\) put
\[
 m(x)=(Tf)(x)-x,\qquad
 D(x)=T(ff^\top)(x)-(Tf)(x)x^\top-x(Tf)(x)^\top+xx^\top .
\]
Restrict \(Z_2\) further by \(D(x)\ge m(x)m(x)^\top\). Every realizing site belongs to the restricted compact locus, since these quantities are precisely the conditional mean and uncentered second moment of the increment \(Y-x\). An empty locus precludes realization. For \(1\le d<b\) use eigenvalues in decreasing order and let
\[
 \kappa=\min_{Z_2}\lambda_d(D),\quad
 G=\max_{Z_2}\sqrt{\lambda_{d+1}(D)},\quad
 B_0=\max_{Z_2}\sqrt{4x^\top D(x)x},\quad
 A_0=\max_{Z_2}|m(x)|.
\]

**Theorem A5.** Assume \(B_0>0\) and \(H_0=(\kappa^{3/2}/B_0-A_0)/2>0\). If \(0\le G/H_0<1\), then the number of distinct evaluations in any realization is at least
\[
            \frac{1}{F_{d,b}(G/H_0)},\qquad
 F_{d,b}(u)=
 \frac{\int_0^{u^2} z^{d/2-1}(1-z)^{(b-d)/2-1}\,dz}
 {\int_0^1 z^{d/2-1}(1-z)^{(b-d)/2-1}\,dz}.
\]
Zero denominator in the site bound means no finite realization.

**Proof.** At a site \(x\), let \(E_x\) be any top \(d\)-eigenspace for \(D(x)\), and \(W=Y-x\) its random increment. Both endpoints are on the unit sphere, hence \(\mathbb E|W|^4=4x^\top D(x)x\). For a unit vector \(u\in E_x\), Hölder interpolation gives
\[
 \mathbb E(u\cdot W)_+
  =\tfrac12\big(\mathbb E|u\cdot W|+u\cdot m(x)\big)
  \ge H_0 .
\]
Choose any unit direction \(v\) and a site maximizing \(v\cdot x\). Then \(v\cdot W\le0\). Write \(v=v_E+v_\perp\) in the splitting at that site. If \(v_E\ne0\), the preceding inequality with \(u=v_E/|v_E|\) gives
\[
         |v_E|H_0\le \mathbb E |v_\perp\cdot W|\le G.
\]
Thus the unit sphere of directions is covered by the sets \(\{v:\|\Pi_{E_x}v\|\le G/H_0\}\), one per distinct evaluation. For uniform \(v\) the squared projection length onto a fixed \(d\)-plane has the beta density in the statement. To see this, normalize an isotropic Gaussian vector and use separate polar coordinates in the plane and its orthogonal complement, changing variables from the two squared radii to their sum and ratio to the sum. The union bound proves the result. \(\square\)

**Consequence for data with a known time scale.** Suppose \(T=e^{-t\mathcal L}\) on the same finite quadratic space and the following matrix has constant rank \(d\), is positive semidefinite and annihilates \(x\) throughout the original compact quadratic locus:
\[
 \Gamma(x)=\tfrac12\big((\mathcal L f)(x)x^\top+
                  x(\mathcal L f)(x)^\top-\mathcal L(ff^\top)(x)\big).
\]
Then at each sufficiently small positive \(t\), \(N\ge c\,t^{-d/2}\). Indeed the positive \(d\)-th eigenvalue of \(\Gamma\) is bounded below by compactness, \(D=2t\Gamma+O(t^2)\) uniformly by the finite matrix exponential, and \(A_0,G,B_0=O(t)\). Thus \(\kappa\ge c_1t\), \(H_0\ge c_2\sqrt t\), and \(F_{d,b}(G/H_0)\le C t^{d/2}\). If \(B_0=0\), the unit relation would force all increments to vanish, impossible when \(\kappa>0\). These are finite-time inequalities. For a smooth embedding by a unit tuple with invariant quadratic products, \(\Gamma\) is the matrix of pairwise pointwise gradient inner products. Its rank is the dimension of the embedded manifold on that image. When the quadratic locus is larger, the rank and tangency conditions must be checked on the extra points as well. This cost bound alone cannot exclude an invisible higher-dimensional factor.
