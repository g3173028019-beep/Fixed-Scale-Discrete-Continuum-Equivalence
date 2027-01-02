# Spectral collisions, sign actions and a cohomogeneity-one obstruction

Use the full-phase assumptions of [QL](quantized.md), \(s=d\). Assume the twist matrix \(S\) is nonsingular unless indicated otherwise. Then the drift in (QL1) vanishes, so the exact reached eigenvalues come from \(Q(m)=m^{\mathsf T}S m\). We address two different issues: whether the **attained** labels have large collisions and whether the angular symmetries can come from a nonflat metric.

## 1. Large collisions already among the attained labels

Write \(\Gamma\) for the finite permutation action of the frequency splitting field in [RA7](review-PA.md), expressed on action variables in the rational basis dual to an integral angle basis. Thus \(\Gamma\) consists of rational matrices and preserves \(S\). The following alternatives concern the actual reached spectrum.

**Theorem LR.** If \(\Gamma\) contains an element of order greater than two, the reached spectral multiplicities are unbounded. More generally this holds if any nonzero rational matrix \(Z\) satisfies \(Z^{\mathsf T}S+SZ=0\).

**Proof.** Put \(R_t=(1+tZ)(1-tZ)^{-1}\) for small rational \(t\). These rational matrices preserve \(Q\). Take the independent attained labels \(m_i\) of [QL §4.1](quantized.md) and let \(\mathcal C\) be their open positive cone. There is a rational point \(x\in\mathcal C\) with \(Zx\ne0\) and \(Q(x)>0\): the form is nonnegative on the cone and cannot vanish on its interior. The curve \(R_t x\) has nonzero derivative at zero. For any \(N\) choose \(N\) distinct nearby rational parameters with distinct images in the cone. Multiply by a single positive integer clearing denominators **in the \(m_i\) basis**. All \(N\) points are now in the attained additive semigroup. The corresponding projected monomials have one positive energy and distinct leading labels, hence are independent. For \(A\in\Gamma\) take \(Z=A-A^{-1}\), which is nonzero if \(A^2\ne1\). \(\square\)

In particular bounded reached multiplicities force \(\Gamma\) to be an elementary abelian two-group: if every element squares to one, the group is abelian. Its rational representation splits into simultaneous sign characters. In a rational action basis adapted to them, the twist has no cross terms between distinct characters. Repeated sign characters have an additional geometric constraint.

**Sign lemma.** Every action coordinate in a character space of dimension at least two is locally linear in the cotangent variables on a nonempty regular patch. So is every coordinate in the trivial character space. Their local Hamiltonians give independent commuting Killing fields.

Indeed RA7 gives the products \(I_i I_j\) for two coordinates in the same character space as global quadratic polynomials along each cotangent fiber. At a full projection point of a regular torus the map \(p\mapsto I\) has full rank: its derivative is the transpose of the projected angular generators. If some \(I_i^2\) is not proportional to a square of a linear form at that position, its squarefree part has degree two. The identity \(I_i^2 I_j^2=(I_i I_j)^2\) forces the same squarefree part for every other coordinate in that space, contradicting independence. Thus all these squares have rank one. Choose the signs on a smaller patch where their linear roots do not vanish. The trivial characters give global linear integrals directly. Poisson commutation with \(H\) and with one another on an open patch gives the Killing and commutation equations identically there.

We record the passage to a finite cover. Local Killing fields extend uniquely on the simply connected analytic cover by [Nomizu's extension theorem](https://web.math.princeton.edu/~seri/papers%20copy/Local-ext.pdf#page=2). Each square is already globally defined, so its field has at most the two sign choices under continuation. Passing to the finite common sign cover makes the fields global. The finite group \(D\) of the reached quotient also preserves the squares. To see this use [RA2](review-PA.md): the action label vector is obtained from the frequency roots, amplitudes and the cotangent pairing in measured gradient coordinates. The elements of \(D\) preserve these quantities on the regular set, up to the identification of the splitting branches. More explicitly one can form the splitting field over the field of **\(D\)-invariant** meromorphic functions, using the same formula. In what follows, whenever descent through \(D\) is used in the sign argument, take \(\Gamma\) over this invariant field. The action variables are then permuted also by the lifts of \(D\), and all \(\Gamma\)-invariant action quadratics are \(D\)-invariant. This convention only enlarges the finite action group. The proof of LR still applies since the invariant kinetic energy and the open action image imply \(A^{\mathsf T}S A=S\). The local integrality and analyticity of invariant action polynomials follow from RA, independently of this enlargement.

We can thus take an orientable finite cover \(Y\) on which the lifted finite quotient group \(D'\) preserves the span of the fields and the reached system is the invariant one. For example intersect the kernels of the finite sign actions and the orientation character on the universal covering transformation group, then take the finite intersection of the conjugates by the lifts of \(D\). Each field has a common nonzero period after constant rescaling. On the chosen patch its Hamiltonian translates the angles in a rational direction, and on a compact regular torus one traversal closes on a finite cover. Some common multiple closes all these paths on an open torus family, by the finite degree of the cover. Its time map is an isometry identical on an open set and hence everywhere. Consequently \(q\) independent such fields give an effective \(q\)-torus after removing the finite kernel.

## 2. A full-twist torus of cohomogeneity one forces flatness

**Theorem LT1.** Assume there is an orientable finite cover \(Y\) as above carrying an effective isometric \(T^{d-1}\) action normalized by the finite group \(D'\) presenting the reached system. Then the metric is flat.

We give the proof since the action need not identify a global spatial coordinate lattice, and a finite quotient can remove half of the radial eigenfunctions. The twist is assumed nonsingular on a regular chart. It then has rank \(d\) on every open regular component: the elementary symmetric functions of the generic frequency roots have differential rank \(d\) on the full-speed chart, by the Vandermonde formula and (PA3). Some analytic exterior product of their differentials is therefore not identically zero. Its nonvanishing locus is dense, and rank there cannot exceed the local twist rank. This also handles the finite lift to \(Y\). The one-dimensional case of LT1 is immediate, so assume \(d\ge2\).

### 2.1. Orbit geometry and the case without collapse

The [cohomogeneity-one slice description](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/blms.12557) gives a circle or a closed interval as orbit space. Here is the needed elementary version. On principal orbits the stabilizer is trivial, since the torus is abelian and acts effectively. At a nonprincipal orbit use the isometric normal tubular neighborhood. The isotropy acts transitively and freely on a principal normal sphere, since nearby orbits have codimension one and principal stabilizer is trivial. Thus the sphere is a circle or a pair of points: a positive-dimensional compact connected torus cannot be a higher sphere. In the latter case a nonidentity isotropy element acts trivially on the orbit tangent and reverses the one-dimensional normal, impossible for the connected acting group on an orientable manifold. Consequently every endpoint, if present, collapses exactly one primitive circle with unit normal rotation. This local description gives the two alternatives by connectedness and compactness.

Use a normal unit geodesic as local section and the fixed torus coordinates \(\theta\) of period \(2\pi\). On the regular set the metric has the form
\[
                    dr^2+d\theta^{\mathsf T}G(r)d\theta ,
\]
with positive symmetric \(G\) analytic. Indeed the Killing momenta of the section remain zero. On a circle base the normal section may acquire a constant torus translation after a circuit, which leaves \(G(r)\) periodic. The Hamiltonian is
\[
                  2H=p_r^2+V_P(r),\qquad
                  V_P(r)=P^{\mathsf T}G(r)^{-1}P                  \tag{LT1a}
\]
for conserved torus momenta \(P\).

In the circle case suppose \(V_P\) is nonconstant for some \(P\). Take energy \(2H=\max V_P\) and start in a component where \(V_P<\max V_P\), with positive radial velocity. This trajectory approaches the next maximum with radial speed tending to zero; the time diverges there by the double or higher order of the maximum. Choose a starting point in that component where the clearing function of [SE §2](singular-entropy.md) is nonzero and the gradient coordinates are regular. The invariant tuple of the clearing function and the cleared separating functions, together with their first time derivatives, is recurrent along the trajectory by finite trigonometricity and simultaneous phase recurrence. Every return subsequence has a further convergent state subsequence by compactness. The limit position differs from the initial one only by \(D'\), and the full differential rank recovers the initial velocity up to that same isometry. One may include the gradient coordinates themselves in the tuple. Since \(D'\) normalizes the torus, the norm of the orthogonal projection of velocity to the orbit normal is invariant under \(D'\). Its limit was zero, a contradiction. Hence every \(V_P\) is constant. Polarization shows \(G\) is constant and the metric is flat.

### 2.2. Radial actions in the interval case

Write the orbit interval as \([0,L_0]\). The orbit volume density is proportional to \(w(r)=\sqrt{\det G(r)}\). Near the first endpoint, in a fixed integral basis starting with its collapsing circle,
\[
       G_{11}=r^2(1+O(r^2)),\quad G_{1j}=O(r^2)\ (j>1),\quad
       (G_{ij})_{i,j>1}=G_0+O(r^2),
\]
where \(G_0>0\), and the entries are even analytic functions of \(r\). Smooth normal rotation with primitive angular speed one gives the first expansion, and its half-turn fixes the endpoint and takes \(r\) to \(-r\), giving evenness and the other two. Thus \(w(r)=r\,w_0(r^2)\) with \(w_0(0)>0\) analytic, and \(V_P=P_1^2/r^2+O(|P|^2)\), with analytic remainder in \(r^2\). There are identical expansions in distance to the other endpoint in its own basis.

Take an open cone of small nonzero \(P\) on which both collapsing components have magnitude at least \(c|P|\), restricting to a connected angular sector, and \(2H=E\) near one. The accessible radial region is a single interval between two simple turning points \(r_-(E,P),r_+(E,P)\): in a fixed sufficiently small end tube the leading inverse-square term controls the sign of the derivative, and away from the ends \(V_P=O(|P|^2)\). The whole regular joint level is a torus. It is the product of the closed oval \(p_r^2=E-V_P(r)\) with the spatial torus, using the normal section over the interior. Its primitive tautological actions are
\[
       (J,P),\qquad
       J(E,P)=\frac1\pi\int_{r_-}^{r_+}\sqrt{E-V_P(r)}\,dr .      \tag{LT1b}
\]
In fact integrate the canonical one-form divided by \(2\pi\) on the oval with constant spatial angles and on the coordinate circles. The actions vary analytically throughout this connected region: factor out the two simple endpoint roots and rescale to a fixed interval, leaving the square root of a positive analytic factor times a fixed integrable weight. Also
\[
                         J(E,P)\longrightarrow L_0\sqrt E/\pi
                                  \quad\text{as }P\to0            \tag{LT1c}
\]
by dominated convergence.

Choose a generic phase chart meeting this open family. At a dense set of its starts the regular phase torus is a full joint torus: \(P,H\) are constant along a dense time line, hence on its closure, and the joint torus is connected and of the same dimension. The phase map may be a finite covering. The period cycles used in QL therefore have actions related to \((J,P)\) by a fixed invertible rational matrix, after shrinking the chart. This follows by integrating the tautological form on the corresponding cycles, whose integer winding data are locally constant; equivalently compare the actual primitive cycles first and then the finite covers. The equality extends to all nearby starts by continuity. There are no additive constants in this period comparison. By [PB](phase-growth.md) the energy \(E\) is a homogeneous quadratic form in \((J,P)\) on the chart, hence throughout the connected family by analytic continuation of (LT1b). Substitution of (LT1c) shows that its \(J^2\)-coefficient is
\[
                                      a=(\pi/L_0)^2 .            \tag{LT1d}
\]

### 2.3. The spectral contradiction at a collapsed endpoint

There are infinitely many reached eigenfunctions invariant under the spatial torus. Indeed the radial functions invariant under \(D'\) are infinite dimensional, as the finite group acts on the interval by at most a reflection. They reduce the heat and belong to the reached system \(L^2(Y)^{D'}\).

Take any such eigenfunction. On a regular joint torus the action angles dual to \((J,P)\) have the spatial torus translations in the last \(d-1\) slots, since the \(P\)'s are precisely their generating momenta. Thus the eigenfunction depends only on the primitive first angle. Let \(\theta\) be the covering angles of QL and let \(B\theta+\theta_0\) be the primitive angles on the fixed torus, with \(B\) an integral nonsingular matrix. The form of the angle change follows from the action change by Hamiltonian duality; the action variables upstairs are \(B^{\mathsf T}(J,P)\). A rational function of \(e^{i\theta}\) equal to this radial eigenfunction on a patch is invariant under the kernel of the character with exponent \(B^{\mathsf T}e_1\), **including its finite components**. Indeed, after clearing denominators the equality extends on the connected torus by real analyticity, and then the translation identities are rational identities. Its leading exponent must be \(k B^{\mathsf T}e_1\) for an integer \(k\). To see this compare the leading coefficient of the ratio under each such translation. The exponent must annihilate the whole kernel, whose annihilator is the integer span of the given character, by the elementary divisor algorithm.

Nonsingularity of the twist removes the linear drift in (QL1). Consequently (LT1d) forces every reached radial eigenvalue to be
\[
                                    a k^2,\qquad k\in\mathbb Z .
\]
On the other hand all radial eigenvalues upstairs, ordered from index zero and counted on the full radial subspace before imposing \(D'\), satisfy
\[
                           \lambda_n=a n(n+1)+O(1).                \tag{LT1e}
\]
Indeed the radial operator is \(-w^{-1}(w u')'\). For \(w_*(r)=\sin(\pi r/L_0)\) the change of variable \(x=\cos(\pi r/L_0)\) gives the Legendre polynomial operator with eigenvalues \(a n(n+1)\); its polynomial eigenfunctions are complete by polynomial density. Put \(b=\sqrt{w/w_*}\). It is smooth positive and even at both ends in the endpoint distances, by §2.2. Multiplication by \(b\) is unitary from the first weighted space to the second and conjugates the first operator to the second plus the bounded potential \(b''/b+(w_*'/w_*)b'/b\). This identity also holds for the closed energy forms: smooth even radial functions are a form core by averaging smooth functions over the compact torus, and multiplication by \(b^{\pm1}\) preserves that core. The min–max bound gives (LT1e).

The distance from \(n(n+1)\) to the nearest integer square is \(n\) for \(n\ge1\). This contradicts the infinitely many reached radial eigenvalues. The interval case is excluded and LT1 is proved. \(\square\)

## 3. Consequences for the arithmetic of the action form

If \(\Gamma\) is elementary abelian and at most one **nontrivial** character occurs with multiplicity exactly one, the sign lemma supplies at least \(d-1\) independent commuting Killing fields on the finite cover, normalized as a family by the finite quotient group. In the physical angle convention their linear combinations may be chosen with rational coefficients. If there are \(d\) such directions, the commuting frame already gives local, hence global, flatness. Otherwise LT1 applies. In particular:

* With bounded reached multiplicity, a nonflat full-twist example needs at least two distinct nontrivial singleton sign characters. Any non-involutory phase symmetry instead forces arbitrarily large collisions among the attained energies.
* Write \(q=\dim_{\mathbb Q}\operatorname{span}\{S_{ij}:i\le j\}\). Every nonflat full-twist example must satisfy
\[
                             q\le \binom{d-1}{2}+2 .             \tag{LT2}
\]
For the elementary abelian case, two distinct singleton characters contribute only their two diagonal terms, and those characters cannot couple to the remaining \(d-2\) directions. The sign basis is rational, so this bounds the same rational span.

For a non-involutory \(A\in\Gamma\), split off a nonreal conjugate eigenvalue pair of multiplicity \(k\ge1\) over \(\mathbb C\). Invariant symmetric bilinear forms have dimension at most
\[
                         k^2+\binom{d-2k+1}{2}.
\]
Only reciprocal eigenvalues can pair, hence the \(k^2\) cross coefficients and the unrestricted residual bound. By convexity in \(k\) this is at most \(1+\binom{d-1}{2}\): check \(k=1,\lfloor d/2\rfloor\). The equations of invariance are rational, so \(q\) is at most the same dimension. In particular equality in (LT2) for a nonflat example forces elementary sign symmetry.

This is a restriction on the measured spectral data as well. The rational span of the reached eigenvalues is exactly that of the entries of \(S\) by QL: every value lies in it, while the attained \(Q(m_i)\) and \(Q(m_i+m_j)\) recover all entries by polarization in an invertible integer basis over the rationals.

The theorem does not classify multiple independent nonlinear sign directions, and an abundant collision list is not by itself a placement obstruction. Flat tori with round quadratic form already have such collisions.

## 4. A quantitative collision alternative, including a singular twist

Return to arbitrary \(S\) in QL, allowing the drift \(h\ne0\). Put
\[
        M(R)=\max_{0<\lambda\le R^2}\dim\mathcal W_\lambda .
\]
If \(\Gamma\) contains a non-involutory element, then for all sufficiently large \(R\),
\[
                 M(R)\ge \exp(c\log R/\log\log R).               \tag{LT3}
\]
The use of a congruence modulus to absorb the shifted center follows the suggestion of the arithmetic reviewer. The large supply of distinct isometries comes from combining commuting rational matrices with different prime divisors.

**Proof.** Let \(A\) be a rational finite-order symmetry preserving \(S\), with an eigenvalue \(\zeta\) of order \(k>2\). The attained leading semigroup from QL has lattice \(\mathcal L=\sum_i\mathbb Z m_i\) of index \(b\) in \(\mathbb Z^d\). Take an integer \(L\) so that \(LA\) and \(LA^{-1}\) are integral matrices divisible by \(4b\). For a positive integer \(t\) divisible by \(L\), set
\[
             U_t=(I+tA)(I+tA^{-1})^{-1},\qquad
             d_t=\det(I+tA^{-1}) .
\]
Use \(t\ge2\). The denominator \(d_t\) is a nonzero integer congruent to one modulo \(4b\). Since \(A\) is rational of finite order, its multiset of eigenvalues is invariant under inversion. Thus \(\det(I+tA)=d_t\) as well. Both \(d_t U_t\) and \(d_t U_t^{-1}\) are integral and congruent to the identity modulo \(4b\). The \(U_t\)'s commute and preserve \(S\) by expansion of the two quadratic forms \((I+tA^{\pm1})^{\mathsf T}S(I+tA^{\pm1})\). They lie in a fixed compact subgroup, since the same calculation applies to a positive matrix averaged under \(A\).

Given large \(N\), choose \(N\) parameters \(t_j\le C N^2\) for which the numbers
\[
                        u_j=(1+t_j\zeta)/(1+t_j\zeta^{-1})
\]
have distinct subset products. Indeed the [prime number theorem in the fixed progression \(1\bmod k\)](https://personal.science.psu.edu/rcv4/568s20/568chapter11.pdf) supplies \(\gg N^2/\log N\) primes in \([N^2,2N^2]\). At step \(j\) discard those dividing \(Lk\) or either cyclotomic norm of \(1+t_i\zeta^{\pm1}\), \(i<j\). There are \(O(N)\) discards since each norm is a nonzero integer of polynomial size in \(N\). Choose a remaining prime \(p\) and an element \(z\) of order \(k\) in its multiplicative group. Evaluation \(\zeta\mapsto z\) gives reduction of the cyclotomic integers generated by \(\zeta\) into \(\mathbb F_p\), since \(p\nmid k\). Choose \(t_j\) divisible by \(L\) with \(1+t_j z=0\bmod p\) and \(2\le t_j\le 2Lp\). Its other factor reduces to \(1-z^{-2}\ne0\). The earlier factors reduce to nonzero values by the norm condition. Comparing two distinct subset products at the last differing index now rules out equality. Since \(U_{t_j}\) acts by \(u_j\) on the chosen eigenspace, their subset products separate every vector with a nonzero component there.

Choose \(m\in\mathcal L\) sufficiently far inside the open attained cone \(\mathcal C\) so \(x=m-h/4\) lies in that cone, has \(x^{\mathsf T} S x>0\), and has nonzero component at \(\zeta\). Such lattice points exist by scaling inside an open subcone. Cover the fixed compact subgroup by finitely many small sets such that for two elements \(P,Q\) in one set the point \(P Q^{-1}x\) stays uniformly inside \(\mathcal C\). Some set contains \(\gg2^N\) subset products. Divide those products by a fixed one there to obtain matrices \(V\) close to the identity, with distinct \(Vx\).

Put \(D=\prod_j |d_{t_j}|\). If signs in this absolute value change the residue modulo \(4b\), replace \(D\) by \(D^2\). In either case, after that adjustment \(D V\) is integral and congruent to \(I\) modulo \(4b\), since each factor in \(V\) occurs to power \(0,1\) or \(-1\). Therefore
\[
                  n=h/4+D V(m-h/4)\in m+b\mathbb Z^d
                                                \subset\mathcal L .
\]
For large \(N\) all these \(n\)'s lie in \(\mathcal C\), so they belong to the attained semigroup. They have one common positive energy
\[
                       D^2 x^{\mathsf T} S x-(h/4)^{\mathsf T}S(h/4),
\]
and give independent vectors by QL. As \(D\le \exp(C N\log N)\), taking \(N=\lfloor c_0\log R/\log\log R\rfloor\) with a sufficiently small constant proves (LT3). \(\square\)

Another lower bound, independent of \(\Gamma\), is \(M(R)\gtrsim R^{d-2q}\) for \(q\) the rational rank of the entries of \(S\). The attained semigroup supplies order \(R^d\) labels of norm \(O(R)\) and energy through \(R^2\) after a fixed rescaling of the box. In a rational basis of the coefficients all values of \(Q\) on this box have coordinates of bounded denominator and size \(O(R^2)\), giving only \(O(R^{2q})\) possibilities. Zero occurs with at most one independent vector. This proves the count.
