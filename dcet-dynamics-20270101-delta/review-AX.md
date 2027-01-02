# The derivative extension and arithmetic restrictions at full phase rank

## RX1. Audit of [AX3–AX6](action-extension.md)

I find the proof valid, including the non-finitely-generated ring issue and the ramified case. The following checks isolate the steps at which a weaker claim about integral derivatives would not suffice.

**Field and matrices.** On the box of effective variables \(J\), choose the algebraically independent homogeneous \(f_j\) in AX2. The matrix \(D\) of their gradient columns has nonzero determinant in the field. All gradients of \(A\) are \(F\)-linear combinations of these gradients by differentiating the separable equations over \(\mathbb C(f_j)\). The projected character matrix \(M\) still satisfies \(M^t M=1\) after restriction to the effective subspace and choice of an orthonormal basis there. Hence the field of the entries of \(D\) over \(F\) is exactly the splitting field of the finitely many column polynomials: linear combinations recover all those roots, and \(M^t\) recovers all the entries. Repeated roots do not obstruct separability in characteristic zero. Differentiating the algebraic equations for an element of \(L\) over \(F\) keeps the derivatives inside \(L\), since derivatives of \(F\) take values there already.

Joint row permutation matters. The formal linear combinations in independent indeterminates give \(\sigma(MD)=P MD\) for one permutation, although the column polynomials separately would only yield potentially different permutations. Taking Gram matrices gives \(\sigma(D)^t\sigma(D)=D^tD\), so invertibility of \(D\) proves that \(M^t P M\) is orthogonal. No assumption that an arbitrary row permutation preserves the effective subspace is needed. The equations \(\sigma(D)=R_\sigma D\), \(\sigma(J)=R_\sigma J\) use the same matrix. Composition reverses order under the convention acting on functions, which has no effect on the invariant ring.

**Analytic extension in AX4.** The field \(M_0\) need only contain the finitely many base coefficients of field generators. If a rational fraction in \(M_0(p)\) is polynomial over a larger field, solving the coefficient comparison over \(M_0\) gives the same polynomial by uniqueness. In the converse inclusion the multiplication matrix by \(Q\) has full column rank on every fiber where \(Q\) is nonzero *as a polynomial*. The compatibility minors are analytic tensor identities and extend by connectedness. Interpolating on the box pulled back along a fixed geodesic time removes the remaining base singularity. The radial action preserves the tangent distribution, so splitting a polynomial into individual homogeneous parts preserves membership. In particular \(A=F\cap M_0[p]\) proves normality in \(F\) with no finite generation premise on the ring \(A\).

**Essential valuations.** Restriction of the polynomial-divisor valuations has finite character because each nonzero fraction in the ambient field has only finitely many prime factors. The residue transcendence calculation uses the value group of the restriction being nonzero: this is exactly why trivial restrictions are discarded. The chosen minimal nonempty pole set is minimal *within the specified finite set*. Multiplying by a power of an element of \(A\) creates no new poles. The distinct-ratio contradiction thus really produces a singleton contained in any nonempty pole set. For a solitary pole \(g\) of order \(k\), the corrected denominator \(b^k g^{v(b)}\) has order zero at \(v\) and nonnegative order at every other tested valuation, so \(a/b\in\mathcal O_v\) gives the claimed localization. Taking elementary symmetric polynomials of an element's Galois conjugates justifies the intersection formula for \(B\), including when an extension \(w\) is not individually invariant under the Galois group.

**Formal derivatives and inertia.** Let \(r,y\) be as in AX5. The residue lifts are compatible because a separable minimal polynomial over \(\mathbb C(y)\) has just one root with the prescribed simple residue in the completion. In the complete field the coefficientwise derivations, after adjoining algebraic coefficient roots and replacing the uniformizer by \(u\) with \(r=u^e\), restrict to the stated derivatives of \(L\) by separability. No assertion of continuity of arbitrary derivations on arbitrary completions is required. In particular the automorphism \(u\mapsto\zeta u\) fixes the embedded \(F\): its expansions involve only \(r\) and the lifted smaller residue field. Its action on \(L\) is onto by normality and has exact order \(e\), since the first term of an element of \(w\)-value one is multiplied by \(\zeta\).

One may shorten the ramification contradiction slightly. When \(a=w(\nabla r)<e-1\), the strict inequality of orders in (AX5) for every nonzero-value input forces each \(J_i\) to be integral there. The tangent matrix \((\delta_l J_i)_{l>1,i}\) reduces modulo \(u\) to rank \(t-1\), since it multiplies the reduced matrix of the \(\nabla y_j\) to the identity. Its rows are fixed by \(R_\sigma\), and these independent rows force a nonidentity real orthogonal transformation to be a reflection. Hence \(e=2,a=0\). Then the *nonzero* reduced vector \(\overline{\nabla r}\) belongs both to that fixed hyperplane and to its orthogonal complement by the reduced equations for \(r\). The form on the fixed space remains nondegenerate over every residue extension because the reflection is a real constant matrix. In dimension one the fixed space is zero, already impossible. This confirms regularity of **every iterated** derivative, stronger than just the original velocity integrality.

**From integrality to polynomials.** A nonzero homogeneous germ of negative degree cannot satisfy a monic identity over nonnegatively graded functions. Substituting \(\lambda J\) is legitimate on a small interval about one; the finite Laurent identity there extends algebraically to the whole positive ray. The same argument would fail for an infinite power series of nonnegative degrees without further convergence information. Thus derivatives above the degree vanish. Polarizing the resulting homogeneous polynomials shows their order-\((m-1)\) derivatives span all linear forms in the effective variables. They are in \(B\), so the coordinates \(J_i\) are integral. Now \(F=L^W\), \(L=\mathbb C(J)\) and normality inside \(F\) finishes the proof.

The independent full-action argument [RA2–RA3](review-PA.md) can replace the rank-recovery part AX7. In the other direction, the explicit polynomial selector in AX7 recovers all \(s\) variables in transcendence degree without using RA. The two approaches agree on the finite group: in the ambient convention the permutations obtained from the full global meromorphic splitting field in RA fix \(F\), permute the \(I\)-coordinates and belong to the group of AX after restriction. Conversely the invariant polynomials of that meromorphic permutation group all belong to the central algebra by RA. A proper subgroup of the AX group could not have the same invariant ring, since finite-group invariant polynomials separate orbits, and one may take a point off all the proper fixed subspaces. Here the actual actions lie in the global meromorphic splitting field by the amplitude formula of RA2, and all gradients of central integrals are polynomials in those actions by AX. Thus the comparison of the two fields takes place in the same chart.


## RX2. A consequence for the single-clock theorem

Under the hypotheses of [QL and QS](quantized.md), the extra nonsingularity or rational anisotropy assumption in **QT** can be dropped. In particular the one-time directed dimension under the stated concentration bound and the reversible dimension are \(d\) and \(d+1\) in the full-rank class of QT under (QL5) alone. This works also when the finite-orbit collision condition is imposed only on the reached labels. The point is that every arithmetically problematic direction belongs to a block of **local Killing fields**. Its labels satisfy an elliptic bound even when the entire lattice does not.

We use the action coordinates of QL with \(2\pi\)-periodic angles, so \(H=I^t S I/2\). The finite action permutation group from AX and RA, now denoted by \(\Gamma\), acts in these action coordinates by rational matrices preserving \(S\). Indeed the change from the ambient convention uses the integral character embedding and its rational left inverse on its image, allowing the finite covering power. The invariant quadratic products are globally polynomial first integrals by [RA7](review-PA.md) or AX. The argument below requires the quadratic statement only.

### Finite multiplicity rules out rational infinitesimal isometries

Let
\[
              Q(x)=x^t Sx-\tfrac12 h^t Sx ,\qquad h\in\mathbb Z^d .
\]
By QL §4.1 there are independent integer vectors \(m_1,\ldots,m_d\) such that the whole semigroup \(\sum_i\mathbb N_0 m_i\) occurs in the reached spectral list, with distinct leading vectors giving independent eigenfunctions. Suppose the multiplicities in the reached spectrum are bounded, as follows from (QL5). Then
\[
        B\in M_d(\mathbb Q),\quad B^tS+SB=0
                          \quad\Longrightarrow\quad B=0 .        \tag{RX1}
\]

For a contradiction clear denominators in \(B\ne0\) and take
\(D=|\det[m_1,\ldots,m_d]|\). Write \(\Lambda=\sum_i\mathbb Z m_i\), so \(D\mathbb Z^d\subseteq\Lambda\). The rational matrices
\[
           U(t)=(1+tB)(1-tB)^{-1}
\]
preserve \(S\), without any invertibility assumption on \(S\). Take arbitrarily many distinct small parameters \(t=4D/q\) with \(q\) a large positive integer coprime to \(4D\). Then
\[
                 U(t)-1=8D B(q\,1-4D B)^{-1}.
\]
Every determinant in these denominators is coprime to \(4D\). For a chosen finite list let \(N\) be a common positive multiple of their absolute determinants still coprime to \(4D\).

Choose an integral vector \(v\in\Lambda\) in the interior of the semigroup cone, avoiding \(\ker B\). For the parameters sufficiently small all \(U(t)v\) stay in that interior and are pairwise distinct: a nonzero coordinate of the derivative \(2Bv\) gives strict monotonicity near zero. Choose \(x_0\in D\mathbb Z^d\) with \(4x_0\equiv h\bmod N\), possible by coprimality. Set \(x=x_0+jNv\) with \(j\) a sufficiently large positive integer. Then
\[
                  x(t)=h/4+U(t)(x-h/4)
\]
belongs to \(\Lambda\), since \(x(t)-x=(U(t)-1)(4x-h)/4\in D\mathbb Z^d\). For large \(j\) all the \(x(t)\) are distinct and in the cone interior, hence in the semigroup since their basis coordinates are integers. Completing the square gives \(Q(x(t))=Q(x)\). This contradicts the multiplicity bound, proving (RX1).

In particular \(A-A^{-1}=0\) for each \(A\in\Gamma\), since it is \(S\)-skew by \(A^tSA=S\). Every element is an involution or the identity. Thus \(\Gamma\) is elementary abelian and the rational space of labels, identified with the action coordinate space, is a direct sum of simultaneous sign spaces
\[
              V=\mathbb Q^d=\bigoplus_\chi V_\chi .
\]
One can take a rational basis, for example using the character projections \(|\Gamma|^{-1}\sum_A\chi(A)A\). Distinct spaces are \(S\)-orthogonal. Put \(V_{\rm rep}=\bigoplus_{\dim V_\chi\ge2}V_\chi\), with real scalar extension when measuring norms. Let \(P_{\rm rep}\) be the associated linear projection along the remaining summands. This decomposition concerns the **classical** group \(\Gamma\); it need not coincide with the affine finite group in (QL5).

### Local square roots and the spectral bound

Choose dual linear forms \(v\) giving the coordinates in the repeated sign blocks. In such a block every product \((v\cdot I)(w\cdot I)\) belongs to the polynomial center, since the two linear forms transform by the same sign. The following strengthening of [QF](quantized.md) applies separately in each block. For every one of these \(v\)'s there is a global analytic symmetric contravariant tensor \(K_v\) with
\[
               K_v(x)[p,p]=(v\cdot I)^2
\]
on the regular chart, and locally there \(v\cdot I\) is the linear momentum of a Killing field.

Indeed work over an open base patch where the momentum derivative of \(I\) has full rank, as in QF, and choose two independent forms \(v,w\) in the same block. The three global fiber quadratics \(F,G,H'\) supplied by their squares and product satisfy \(FG=(H')^2\). At a fixed nearby basepoint both \(F,G\) are nonzero and nonproportional by momentum rank. In a real polynomial ring a quadratic that is not a scalar multiple of the square of a linear form has squarefree part of degree two. That squarefree part would divide the other quadratic, forcing proportionality. Hence \(F\) is rank one and is a positive square since it is positive on some momentum open set. Take the local analytic square root with its sign fixed at one nonzero point of the phase patch. It has the stated form \(v\cdot I=Y_v(x)\cdot p\). Its bracket with the energy vanishes, giving the Killing equation on the base patch. This argument uses \(d=s\) and does not require extending a chosen sign through the zero set.

Define a global scalar differential operator
\[
                 D_v f=-\operatorname{div}(K_v\,df).
\]
The divergence uses Riemannian volume on the analytic cover. Only the uniform bound on the tensor norm, automatic by compactness, is needed below. On the patch \(D_v=-Y_v^2\), because a Killing field has zero divergence. It therefore commutes with the Laplacian there. The commutator is a global differential operator with analytic coefficients, hence zero everywhere. This uses no global choice of a Killing vector and no hypothesis that \(D_v\) preserves the smaller reached subspace. On the **full upstairs** eigenspace of eigenvalue \(\lambda\) it is self-adjoint with spectrum in \([-C_v\lambda,C_v\lambda]\) by integration by parts and compactness.

Now restrict a reached eigenfunction \(\psi\) to the angular patch used in QL. The momentum \(v\cdot I\) generates translation by \(v\) in the angle coordinates, so on the patch \(Y_v\) acts on positional pullbacks by \(v\cdot\partial_\theta\). Repeated applications obey the same rule. The operator \(D_v\) thus multiplies a leading monomial at \(m\) by \((v\cdot m)^2\), without increasing the leading order of a rational function. If the factor is zero the order may decrease. Apply the characteristic polynomial of \(D_v\) on the full upstairs eigenspace to \(\psi\). Its leading-order coefficient is the original leading coefficient times the value of that polynomial at \((v\cdot m)^2\). Since the output vanishes, this value is zero. Hence
\[
                       |P_{\rm rep}m|^2\le C\lambda              \tag{RX2}
\]
for every reached leading label, uniformly over the directions of QL. All local computations may be made on a smaller angular patch with the same fixed action \(I_0\). Indeed the full angular projection there is precisely the full momentum-derivative condition, and the local square root may be chosen using a nearby momentum \(p^{\prime}\) with nonzero value. Once its sign agrees near that momentum, the identity theorem extends the linear expression through any zero on the original angular patch.


### Bounding the exceptional interpolation fibers

Write \(W_0\) for the minimum-dimensional maximizer of the rational defect in [CC §2](chain-cut.md), for \(B=S\):
\[
   U^\perp=\{x\in V:x^tSu=0\text{ for all }u\in U\},\qquad
   \delta(U)=\dim_{\mathbb Q}U+\dim_{\mathbb Q}U^\perp-d .
\]
By (CC3) and uniqueness, \(W_0\subset W_0^\perp\), and \(W_0\) is invariant under every rational linear isometry of \(S\), hence under \(\Gamma\). It therefore decomposes into its sign components. It cannot meet a one-dimensional sign space nontrivially. Indeed the latter would be isotropic and orthogonal to every other sign space, giving a nonzero rational radical vector for \(S\), excluded already by the dense velocity line. Consequently
\[
                             W_0\subset V_{\rm rep}.             \tag{RX3}
\]
For a fixed affine slice \(x_*+W_0\) the energy \(Q(m)\) grows at most linearly in \(|m|\) there by total isotropy. The component \((1-P_{\rm rep})m\) is fixed. Thus (RX2) implies
\[
                        |m|^2\le C_{x_*}(1+|m|)
\]
on the reached labels in this slice. They are bounded independently of the window size, exactly as required in CC §2.

One further point matters in the application of QT. Its lifted bookkeeping paths may use *other representatives* of a reached label under the finite affine group \(\mathcal G\) of (QL5). Those representatives do not individually have to be leading indices. The linear part of each element of \(\mathcal G\) is a rational isometry of \(S\), by preservation of the top degree of \(Q\). Thus it preserves \(W_0\). The preimage of \(x_*+W_0\) belongs to a fixed finite list of parallel slices. Apply the bound to actual leading labels in these inverse slices and then to their finitely many images. This proves the needed bound for **all** lifted representatives.

Consequently the exceptional-fiber step in QT follows without either of its extra conditions. All the other ingredients are unchanged: the full-rank leading semigroup, bounded label shifts up to the finite affine symmetry, absence of a rational radical, the positive-step selector and the two rank lower bounds. This gives the stated extension of QT under (QL5).

## RX3. Two further structural tests

**Flatness beyond entrywise rational independence.** If every sign block has dimension at least two, the local Killing fields above give a commuting frame of size \(d\). The commutation follows from the vanishing brackets of the linear action coordinates on the open phase patch and polynomiality in momenta. The frame spans by the full momentum derivative. Its metric coefficients in commuting coordinates are constant. Thus the metric is flat there and everywhere by analyticity, as in QF. More generally the repeated blocks yield \(\dim V_{\rm rep}\) independent commuting local Killing fields. This conclusion uses only a uniform bound on reached multiplicities, not the full collision-orbit condition.

**A necessary multiplicity alternative.** At full phase rank either the action group is elementary abelian or the reached multiplicities are unbounded. Indeed a group element which is not an involution gives the nonzero \(S\)-skew rational matrix in (RX1). More generally, any nonzero rational infinitesimal isometry gives unbounded multiplicities. The argument places the colliding exponents in the actual additive leading semigroup, so this is a statement about the reached spectrum and not just the formal quadratic list.
