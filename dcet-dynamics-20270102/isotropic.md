# Polar tests for a second kinetic form at indefinite full phase rank

Use [the full phase and spectral assumptions of TS](angle.md). The goal is an extra compatible action form for (TR2). A useful candidate is a positive sum of squares of all the measured angular velocities,
\[
       J(I)=\tfrac12 I^t B I=\tfrac12\sum_\nu (m_\nu^t S I)^2,
                    \qquad \ker B=\ker S .                      \tag{IP1}
\]
Use all generic distinct frequencies of a detecting scalar linear combination of the measured generators, with signs paired. The character vectors span, and the expression is invariant under permutation of frequency branches. The action center and invariant-field descent in [AX](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/action-extension.md) and [joint blocks](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/joint-blocks.md) give a global quadratic Killing tensor. Its real kernel contains no nonzero rational action vector by (TS1). Consequently commutation of its divergence operator with the measured Laplacian suffices for both sharp dimensions. Singular action twists are included.

## 1. A scalar adjustment cannot hide a nonzero anomaly

For any descended action form \(B\), let \(D_B\) be its divergence operator with the original volume. Set \(Y=[L,D_B]\), a divergence-free vector field by the Killing equation and skew symmetry. If \([L,D_B+V]=0\) holds with an arbitrary local scalar function \(V\) on any open patch of the analytic manifold, then \(Y^\flat=2dV\) there, hence \(dY^\flat=0\) globally. Local potentials \(u\) for \(Y^\flat\) satisfy \(Lu=0\), and \(D_Bu\) is single-valued since potentials differ locally by constants. Thus \(|Y|^2=Yu=L(D_Bu)\), and integration proves \(Y=0\). The same applies to a formal scalar correction as in [TK](angle.md).

Here is a useful sufficient condition that only examines the poles of a first-order operator. On a common angular torus of LC the coefficients of \(L,D_B\) are rational and have constant leading symbols at every rationally independent direction. In fact the angular contravariant tensor of \(D_B\) has leading matrix \(B\) by the Poisson calculation of J §9, applied on a countable dense set of orders as in LC. The determinant drift is taken from \(L\). Hence the coefficients of \(Y\) have strictly negative order in every rationally independent direction, since the constant-coefficient operators commute. If \(Y\) preserves the ring of positional functions regular at every phase-induced valuation, then \(Y=0\). Indeed start with a gradient expression, regular at all these valuations. Every iterate of \(Y\) is Laurent on the moving torus. At a fixed order it strictly lowers weight by at least the smallest strictly positive loss of a coefficient of \(Y\). Use the opposite order too. A nonzero Laurent polynomial cannot have strictly negative weight in both orders, so sufficiently many iterations give zero. Since \(Y\) is skew on the compact real manifold, this implies that already the first iterate vanishes, by integration by parts or boundedness along the real complete flow. The independent gradient coordinates give \(Y=0\).

One may use the moving torus before specialization. All rational angular identities are taken over coefficient germs on a regular action box. The strict-order statement holds there by QL applied at the generic action, using the same proof as LC. For this sufficient test the tensor coefficients must act on the positional field. This is automatic for (IP1), as verified next.

## 2. The normal form at a phase divisor

Let \(K\) be the complex configuration field of gradient expressions, with coordinates \(y_i\) adapted to a phase-induced discrete valuation as in [SY §§2–4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/symbols.md). Write \(r=y_1\) for the uniformizer, \(A\) for the cometric of \(L\) in these coordinates, and \(C\) for the tensor of (IP1). The valuation ring is preserved by the coordinate derivatives, and \(A\) is integral in it. The same holds for \(C\). Indeed the generic recurrence coefficients of the frequency polynomial are rational in the measured jets, hence belong to \(K(p_y)\). The sum of the squares is polynomial in \(p_y\) by the action center. Consequently its tensor coefficients are in \(K\), by polynomial interpolation or comparison of coefficients after clearing denominators. To see integrality, compute the tensor on \(dy_i,dy_j\) by two canonical brackets with \(J\). In the moving angle chart \(J\) depends only on the actions and all differentiations in the bracket preserve regularity at a Laurent prime. This uses ordinary quotient differentiation with denominators prime to the divisor. The same reasoning applies to any homogeneous symmetric power sum of the frequencies, taking as many brackets as its degree. Thus the monic recurrence polynomial has coefficients regular at the divisor as polynomials in \(p_y\).

Put \(k=v(\det A)\), \(\sigma=k/4\), \(a_0=r^{-k}\det A\), and use the half-density conjugator
\[
                   g=(\det A)^{-1/4}=r^{-\sigma}g_0 ,
                   \qquad g_0=a_0^{-1/4}.
\]
For \(M=A,C\) write \(D_M=-g^{-2}\partial_i(g^2 M^{ij}\partial_j)\). Then
\[
        g D_M g^{-1}=-\partial_i(M^{ij}\partial_j)+V_M,
                    \qquad V_M=g^{-1}\partial_i(M^{ij}\partial_j g).
                                                                    \tag{IP2}
\]
Only logarithmic derivatives of the root enter. If \(k=0\) both operators are regular. For \(k>0\) and \(M^{11}\) divisible by \(r\), put
\[
    b_M=\overline{M^{11}/r},\quad Z_M=\sum_{j>1}\overline{M^{1j}}\,\partial_j,
    \quad \rho=\bar a_0^{-1/2},\quad
    J_M=\sigma b_M-\operatorname{div}_{\rho\,dy_2\cdots dy_d} Z_M .
\]
A direct expansion of (IP2) gives
\[
                       V_M=\sigma J_M/r+O(1).                    \tag{IP3}
\]
Indeed the normal part gives \(\sigma^2 b_M/r\), and the mixed terms give \(-\sigma\operatorname{div}_\rho Z_M/r\). At a characteristic prime with \(A^{11}=0\bmod r\), \(Z_A\ne0\), the identity \(J_A=0\) is exactly [VC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-symbols.md). Thus \(V_A\) is regular even when \(L\) itself has simple poles. If \(C^{11}=0\bmod r\) and \(J_C=0\), both half-density operators are regular, so the first-order coefficients of their commutator are regular. They are those of \(Y\), since scalar conjugation does not change the vector field in a first-order operator. This is enough for the preservation test of §1 at that prime.

## 3. Vanishing of all frequencies at a ruled null conormal

**Theorem IC.** Assume a characteristic prime as in §2 admits the normalized slice of [VS3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-symbols.md) with the residue field, after a finite algebraic extension, algebraic over its constants and the slice parameter. Then at a generic point of the divisor, every frequency of the measured recurrence at the conormal \(p=dr\) is zero. Consequently \(C^{11}=0\bmod r\). These conclusions apply in particular to every characteristic prime carrying unbounded pole orders of reached functions, and to every such prime with a reached pole and \(4\nmid k\), by VS6. Equivalently one may assume directly the normalized chart in the proof below.

**Proof.** Put \(X=Z_A\), \(a=b_A\). In the notation of VS the extended field has an element \(h\ne0\) with \(Xh/h=a/2\) and a slice \(s\) for \(h^{-1}X\). Replace \(r\) by \(r/h\), using a unit lift of \(h\), and take \(s,z_3,\ldots,z_d\) as remaining coordinates, with the \(z\)'s a transcendence basis of the constants. This gives
\[
                 A^{11}=O(r^2),\qquad A^{1j}=\delta_{j2}+O(r)
                                      \quad (j>1).               \tag{IC1}
\]
Indeed the new normal coefficient after dividing by the new \(r\) is \(a/h+2X(h^{-1})=0\). Work in a separable finite extension along the divisor when necessary. The adapted rational coordinates give a finite separable function field over \(\mathbb C(r,y_2,\ldots,y_d)\), with ramification index one at the chosen valuation since \(r\) has order one and the residue extension is separable. Equivalently in the completion, simple residue roots lift recursively by their invertible derivative. The extra residue extension is lifted in the same way. Only finite normal jets are needed at each order, and all their coefficients are algebraic in \((s,z)\). One may perform all computations formally in the normal variable, using ordinary local branches for algebraic coefficients along the divisor.

The conormal motion with initial \(r=0,p=(1,0,\ldots,0)\) is
\[
               s(t)=s(0)+t,\quad z(t)=z(0),\quad r(t)=0,
                         \quad p(t)=p(0).
\]
All its variational equations are triangular by order, with coefficients algebraic in \(s(0)+t\). More explicitly, for the first variation of the Hamiltonian \(A^{ij}p_i p_j/2\) one first has \(\delta\dot p_j=0\) for \(j>1\), then \(\delta\dot r=\delta p_s\), then
\[
  \delta\dot p_r=-\tfrac12(\partial_r^2 A^{11})\delta r
                         -\sum_{j>1}(\partial_r A^{1j})\delta p_j ,
  \qquad
  \delta\dot y_j=(\partial_r A^{j1})\delta r+
                       \sum_l A^{jl}\delta p_l\quad(j>1).
\]
Every subsequent variation has this same linear part and a forcing polynomial in previous variations with algebraic coefficients. Therefore, along any generic complex ray going to infinity after avoiding the finitely many branch points of the coefficients needed at that order, every variation and every resulting jet of a measured signal grows at most polynomially. Indeed algebraic branches have polynomial growth there, and the displayed integration order only takes primitives and products. The same is true for any finite number of time derivatives.

To see why even the frequencies invisible in the special signal must vanish, use a generic one-parameter deformation of the starting state through the conormal. The finite Hankel system of a detecting scalar has full generic rank along the deformation: clear denominators and choose the line off the proper zero locus of its first nonzero jet. The monic time recurrence has coefficients regular in this parameter by §2. If a nonzero characteristic root \(\zeta\) survives at the center, project the companion system onto the cluster tending to \(\zeta\). This projection is defined over power series by lifting the factorization into relatively prime factors. The projected scalar signal is nonzero at generic deformed starts by full Hankel rank. Its first nonvanishing parameter coefficient solves a constant-coefficient equation \((\partial_t-\zeta)^N f=0\), so it is \(e^{\zeta t}\) times a nonzero polynomial. It is also a linear combination of the variations and their time derivatives just bounded. Continue the equality of germs along a generic ray with \(\Re(\zeta t)\to+\infty\). This contradicts the polynomial bound. Every root is therefore zero.

Changing the uniformizer by a unit only rescales the conormal at the divisor. By homogeneity the conclusion holds in the original chart. The sum of squared frequencies now gives the assertion for \(C\). \(\square\)

This argument does not assert that all actions vanish. At singular twist a nonzero action can be in the real or complex kernel of \(S\). The choice (IP1) avoids that implication.

## 4. A finite reflection law at every noncharacteristic determinant divisor

Here is a different restriction that does not use the ruled hypothesis. Work in the **configuration field** \(K\), not an arbitrarily chosen larger coordinate field in which all the observations could already be even. Suppose \(k=v(\det A)>0\) and \(A^{11}\) is a unit. Then every reached finite spectral vector is integral by SY §4. Write \(\mathcal E\) for this vector space.

**Theorem IR.** Necessarily \(k=4m\) for some positive integer \(m\). In formal Gaussian coordinates \((r,z)\) normal to the divisor,
\[
    A^{rr}=1,\qquad A^{ra}=0\ (a\ne r),\qquad
    A^{ab}=G^{ab}(r,z),\qquad
    L=-\partial_r^2+\frac{2m}{r}\partial_r+
         \alpha(r,z)\partial_r+T(r,z,\partial_z),                 \tag{IR1}
\]
where \(T\) is tangential, the following identities hold:
\[
 \begin{split}
    {}[r^{2j-1}]G=[r^{2j-1}]T&=0\quad(1\le j\le m),\\
    [r^{2j}]\alpha&=0\quad(0\le j<m),\\
    {}[r^{2j-1}]f&=0\quad(1\le j\le m,\ f\in\mathcal E).
 \end{split}                                                       \tag{IR2}
\]
In particular the normal Smith orders of the tangential cometric have no ones, and its corank at the divisor is at most \(2m\). The conclusion permits an odd branch beginning in order \(2m+1\).

**Gaussian coordinates and rich boundary jets.** The formal coordinates exist even though the tangential cometric degenerates. Solve the eikonal equation \(A(dr,dr)=1\) with zero boundary value, choosing a square root of the unit on the normal. Then extend tangent coordinates constantly along \(A\,dr\). These constructions solve successively for Taylor coefficients by an invertible normal derivative, and use at most a finite separable residue extension at the outset. The Jacobian is a unit. The factor of the determinant after extraction of \(r^k\) is a unit, so the remaining drift and tangential terms in (IR1) are regular formal power series, with tangential principal part \(-G^{ab}\partial_a\partial_b\).

Before imposing \(k=4m\), the indicial factor of \(L\) on a monomial \(r^j\) is \(j(1+k/2-j)\) at degree \(j-2\). If the positive root is not odd, no element of \(\mathcal E\) can have odd positive valuation. Indeed successive applications of \(L\) would take its first nonzero coefficient down through odd degrees to a pole, impossible by stability of \(\mathcal E\). The gradient algebra lies in \(\mathcal E\) and its fractions generate \(K\), so evenness of all its valuations would contradict the normalization \(v(K^*)=\mathbb Z\). This proves the divisibility assertion. For \(k=4m\) put
\[
                         a_j=j(2m+1-j).
\]
No even positive indicial coefficient vanishes. The coefficients \(a_j\) for \(1\le j\le2m\) are strictly positive and \(a_{2m+1}=0\).

At each prescribed even degree \(2l\), the leading coefficients at that degree of elements of \(\mathcal E\) of order at least \(2l\) test all finite tangential jets at generic points of the divisor. Here is a precise reason even if all original coordinate marks collapse on this divisor. Choose \(d-1\) algebraically independent residues of quotients of the gradient algebra. Represent them by \(F_i/F_0\) with the \(F_i\) all of the same valuation \(q>0\), by taking a common denominator and multiplying throughout by a nonzero element of positive order. Such an element exists by the normalized value group. Take all products of an even number \(N\) of the \(F_i\), with \(Nq\ge2l\). Applying \(L^{Nq/2-l}\) brings the common leading degree down to \(2l\), with a common nonzero coefficient from the even indicial factors. In Gaussian coordinates the resulting leading coefficient space contains the polynomials of degree at most \(N\) in the independent residues, multiplied by one common nonzero factor. At generic points these residues are coordinates, by separability. Taking \(N\) sufficiently large gives the claimed jet test. Only the original products are required to be in the gradient algebra.

**Parity induction.** Write
\[
      L=L_{-2}+\sum_{j\ge1}L_{-2+j},\qquad
      L_{-2}r^i=a_i r^{i-2},
\]
where \(L_{-2+j}\) shifts normal degree by \(-2+j\). At odd excess \(j=2s+1\) this part acts on \(r^i f_i(z)\) with coefficient
\[
                  i\alpha_{2s} f_i+T_{2s-1} f_i,\qquad T_{-1}=0 .
\]
Subscripts on \(\alpha,T\) denote Taylor coefficients. Since \(L\mathcal E\) is integral, \([r]f=0\) for every \(f\in\mathcal E\), including every \(L^a f\).

Induct on \(s=0,\ldots,m\), assuming the smaller odd-excess operators zero. At stage \(s\), use \(f\) of order at least \(2m-2s\). Its odd coefficients at indices \(i\) with \(2m-2s<i<2m+1\) vanish. Indeed use \([r]L^{(i-1)/2} f=0\) successively. Contributions from even initial degrees would require odd excess at most \(i-(2m-2s)<2s+1\), and the coefficient of \(f_i\) is a nonzero product of the positive odd indicial factors. Now examine \([r]L^m f=0\). The possible coefficient \(f_{2m+1}\) is killed by \(a_{2m+1}=0\). The only surviving contributions come from the initial degree \(2m-2s\) and exactly one use of the operator of excess \(2s+1\), with every other factor \(L_{-2}\). Positions after the degree would already have been lowered below zero have coefficient zero. Every allowed position has a strictly positive product of all the other indicial factors: prior lowerings are from even positive indices and subsequent ones from odd indices at most \(2m-1\), except that when \(s=m\) the odd index after the exceptional factor is \(2m-1\). For \(s=0\) the same upper bound is attained at the first position.

At \(s=0\) this forces \(\alpha_0=0\). For \(s\ge1\) the resulting tangential differential identity is a positive constant times \(T_{2s-1}\) plus a nonnegative constant times multiplication by \(\alpha_{2s}\). The latter constant is positive for \(s<m\) by placing the exceptional operation first. At \(s=m\) it is zero. The boundary jet test proves that the identity holds on arbitrary germs. Since \(T\) kills constants, the asserted \(\alpha\)'s vanish and \(T_{2s-1}=0\). The induction at the final stage only proves the asserted statement about \(T_{2m-1}\), which is all that is needed. Its principal coefficients give the parity of \(G\). Finally the same odd-index test from initial degree zero gives the stated parity of every \(f\). Since \(G=G(0,z)+O(r^2)\), splitting off the invertible block at zero leaves a Schur complement divisible by \(r^2\). Its corank bound follows from \(\operatorname{ord}_r\det G=4m\). \(\square\)

## 5. Only the normal cross terms matter at a noncharacteristic divisor

Retain (IR1). Write \(u=C^{rr}\) and \(W=C^{r*}(0,z)\) for the tangential cross vector. If \(W=0\), the coefficients of \(Y=[L,D_B]\) are regular here, even though the scalar half-density potentials have double poles. Conversely a nonzero \(W\) forces a third-order pole of \(Y\).

Indeed the cubic Killing equation in the normal and mixed components gives
\[
                   \partial_r u=0,\qquad
                   \partial_r C^{ra}=-\tfrac12 G^{ab}\partial_b u .
\]
Thus \(C^{ra}=W^a-rG^{ab}(0)\partial_b u/2+O(r^3)\), using (IR2). Write \(q=m(m+1)\). Since \(\alpha_0=0\), the first derivative of \(g_0\) in (IP2) is zero at the divisor. Therefore \(V_A=q/r^2+O(1)\), and \(V_C=qu/r^2+O(r^{-1})\), with no simple pole when \(W=0\). The only possibly singular first-order coefficients of the commutator come from
\[
                       -2(A\,dV_C-C\,dV_A).
\]
The tangential term in order \(-3\) is a nonzero constant multiple of \(W\). If \(W=0\), the normal terms of order \(-3\) cancel. The tangential terms of order \(-2\) cancel by the indicated derivative of \(C^{ra}\), and there is no order \(-1\) term by \(G'(0)=0\) and the absence of a quadratic term in \(C^{ra}\).

**A tangential dynamical test.** Denote by \(H_0=\tfrac12 G(0,z)[p,p]\) the tangential Hamiltonian and by \(X_0\) its vector field. The cross vector must satisfy the identity
\[
       X_0^2\big(W(z)\cdot p\big)+G_2(z)[p,p]\big(W(z)\cdot p\big)=0,
                        \qquad G_2=[r^2]G .                     \tag{IN1}
\]
To prove it, start the original Hamiltonian with \(r=p_r=0\). The geodesic stays there by (IR2). Vary it by the commuting \(J\) flow. Its infinitesimal normal displacement is \(W\cdot p\), and the linearized normal equation is exactly (IN1). The same test holds for any regular auxiliary quadratic Killing tensor.

In particular the noncharacteristic test passes whenever there is no nonzero local solution linear in the momenta of this scalar Jacobi equation. For a point \(z\) and \(p_*\in\ker G(0,z)\) with \(d_z(G(0,z)[p_*,p_*])=0\), the tangential state is an equilibrium. If \(G_2[p_*,p_*]\ne0\), evaluation at the equilibrium forces \(W\cdot p_*=0\). Taking the first differential of (IN1) then forces
\[
        d(W\cdot p)_{(z,p_*)}
              \left((dX_0)^2+G_2[p_*,p_*]\,I\right)=0 .
\]
Invertibility of the displayed endomorphism gives \(W(z)=0\). Existence of such a covector at generic \(z\) therefore suffices. On the constant-rank locus the equilibrium condition is automatic: locally extend \(p_*\) within the kernel and differentiate its identically zero quadratic value. Thus the only issue in this last test is a resonance between a normal frequency and a tangential linearized frequency.

## 6. Excluding a slow normal oscillator by a finite-rank limit

**Theorem IO.** There cannot be a tangential coordinate \(z_1\) in (IR1), with nonzero differential, and a finite \(j>2\) such that
\[
            G^{1a}(r,z)=O(r^j)\quad\text{for every }a,
           \qquad [r^j]G^{11}(r,z)=\gamma(z)\not\equiv0 .       \tag{IO1}
\]
The index \(1\) denotes the tangential coordinate \(z_1\), not \(r\). A local analytic coordinate along a generic open subset of the divisor suffices. In particular a tangential block independent of \(z\) with a constant covector satisfying these order requirements is excluded. A varying fast eigenspace or a nonintegrable kernel distribution need not admit the indicated coordinate.

**Proof.** Choose a generic divisor point \(z_0\) where \(\gamma\ne0\). There is a gradient expression of order \(q>0\) with initial coefficient \(f_0(z_0)\ne0\), by normalization as in §4. Use the scaled formal variables
\[
   r=\epsilon R,\quad p_r=\epsilon^{j/2}P,\quad
   p_z=e_1+\epsilon^{1+j/2}U,\qquad T=\epsilon^{j/2-1}t.
\]
Allow half-integer powers if necessary. Start at \(R=1,\ P=\sqrt{-\gamma(z_0)},\ z=z_0,\ U=0\). Hamilton's equations in \(T\) have no negative powers of \(\epsilon\). Indeed
\[
 \begin{split}
 R'&=P,\qquad
 P'=-\tfrac12\epsilon^{1-j}(\partial_r G)[p_z,p_z],\\
 z'&=\epsilon^{1-j/2}G p_z,\qquad
 U'=-\tfrac12\epsilon^{-j}\partial_zG[p_z,p_z].
 \end{split}
\]
The first line uses \(\partial_rG^{1a}=O(r^{j-1})\), and in the second line differentiation in \(z\) preserves the order in (IO1). Terms quadratic in \(U\) have positive excess. At \(\epsilon=0\) we obtain \(z=z_0\) and
\[
           R''=-\tfrac j2\gamma(z_0) R^{j-1},\qquad
           R(T)=\left(1-(j/2-1)\sqrt{-\gamma(z_0)}\,T\right)^{-1/(j/2-1)}.
\]
Thus each Taylor coefficient in \(T\) of the scaled signal \(\epsilon^{-q}f\) specializes at zero to that of \(f_0(z_0)R(T)^q\).

The signal of this fixed gradient expression has a uniform finite time Hankel rank. All larger minors are identities in the configuration field and momenta, by the finite Laurent signal on the open real chart and rational differentiation. They remain zero after formal substitution, time scaling and scalar multiplication, and hence after coefficientwise specialization. The derivative sequence of the limit at zero satisfies a constant-coefficient recurrence: take the first linearly dependent initial segment of the infinite Hankel columns. Its exponential generating function is entire. The displayed power of \(R(T)\) has a finite singularity, a contradiction. \(\square\)

This argument uses only finitely many normal coefficients for each Hankel minor. It applies to a complex scaled initial momentum without claiming the existence of an actual real trajectory through a complex determinant divisor.

## 7. The entire integrable tangential case

**Theorem II.** In (IR1) if the image distribution of \(G_0=G(0,z)\) on the constant-rank part of the divisor is integrable, then the commutator test in §5 passes for every integral auxiliary quadratic Killing tensor. This includes tangential image ranks zero and one.

**Proof.** Choose tangential coordinates \((x,u)\) adapted to the distribution and momenta \((p,\eta)\). The tangential Hamiltonian \(H_0\) is independent of \(\eta\), so its vector field cannot raise polynomial degree in \(\eta\). Comparing highest degrees in (IN1) forces \(W=0\) whenever the full quadratic value \(G_2[p,\eta]\) has positive degree in \(\eta\).

Otherwise both the mixed block and pure \(u\)-block of \(G_2\) vanish. Write
\[
 G[p,\eta]=p^tG^{xx}p+2p^t B_*\eta+\eta^t C_*\eta,\qquad
 l=\min\{\operatorname{ord}_r B_*,\ \tfrac12\operatorname{ord}_r C_*\}.
\]
A zero block has infinite order. This minimum is finite since \(G_0\) is singular and \(G\) invertible in the fraction field. It is greater than one by (IR2). The case \(l\le2\) can only arise from the pure \(u\)-block since the mixed block is \(O(r^3)\).

Take \(r=\epsilon R,\ p_r=\epsilon^l P,\ p=\epsilon^l U,\ \eta=\eta_0+\epsilon^{l+1}V\), and \(T=\epsilon^{l-1}t\). The positions and \(U\) are constant at leading order: their scaled derivatives are \(O(\epsilon)\) or smaller. The scaled derivative of \(V\) is bounded in formal order. The limiting radial equation is \(R''=-\mathcal V'(R)\) with
\[
      \mathcal V(R)=(U_0^t (B_*)_l\eta_0)R^l
                          +\tfrac12(\eta_0^t (C_*)_{2l}\eta_0)R^{2l}
\]
at the limiting position, omitting the first term if \(l\) is not integral. Derivatives of the \(xx\)-block give no limiting radial force. If the second term is present, choose \(\eta_0\) making it nonzero and take \(U_0=0\). Otherwise choose a nonzero first term, which then has degree greater than two. In both cases the monomial of degree greater than two gives the finite Hankel contradiction of IO. The case of image rank zero uses just the pure \(u\)-block. \(\square\)

## 8. A symplectic tangential kernel and dimension four

Let
\[
                  \mathcal Z_0=\{(z,p):G_0(z)p=0\}
\]
inside the cotangent bundle of the divisor, on its constant-rank locus. The symplectic form in this section is the tangential canonical one. A nonzero kernel covector may be a symplectic point of \(\mathcal Z_0\), meaning that the restriction to the tangent space there is nondegenerate.

**Theorem IS.** If such points exist on a generic open piece, the restriction of \(G_2\) to the kernel of \(G_0\) cannot vanish identically there. In particular a corank-one kernel of contact type is impossible.

**Proof.** Split the tangential momenta into an invertible block of \(G_0\) and the complementary block. Complete the square in the first block for \(G(r,z)\), obtaining a smooth moving critical graph \(\mathcal Z_r\) in those variables and a residual quadratic Schur complement. The latter has finite order \(j\) since \(\det G\ne0\). Its order-two coefficient is the restriction of \(G_2\) to the original kernel, since \(G_1=0\). Thus under the contrary assumption \(j>2\). For corank one \(j=4m\).

Write \(y\) for the full tangential phase variable and \(F(r,y)=G(r,z)[p,p]/2\). Choose a symplectic point of \(\mathcal Z_0\) at which the order-\(j\) residual coefficient is nonzero. There are local coordinates
\[
 y=y(r,s,w),\qquad \mathcal Z_r=\{w=0\},
\]
with the following properties. The \(s\)-directions at \(w=0\) are tangent to \(\mathcal Z_r\), the \(w\)-directions are their symplectic orthogonal complement, and \(y_r(r,s,0)\) is symplectically orthogonal to \(\mathcal Z_r\) as well. All \(r\)-derivatives of order one of this coordinate map are \(O(r)\). To construct them start with the graph parametrization, which changes by \(O(r^2)\). Reparametrize its tangent variables by solving the ordinary equation in \(r\) subtracting the tangential projection of its \(r\)-velocity. Choose a normal frame by projecting a fixed frame along the moving tangent spaces, then extend linearly in \(w\) in a Darboux chart. The construction uses only invertible matrices and can equally be made in formal jets. The restricted forms on both tangent and normal spaces are nondegenerate.

Put \(f(r,s,w)=F(r,y(r,s,w))\). Completing the square gives
\[
 f=r^j(\lambda(s)+O(r))+O(r^j w)+\tfrac12 w^t M(r,s)w+O(|w|^3),
\]
where \(\lambda(s_0)\ne0\) and \(M(0,s_0)\) is invertible. The linear term bound follows because the full tangential differential \(F_y\) on the graph is \(O(r^j)\). The Hessian at \(r=0\) has precisely the graph tangent as its kernel, so it is nondegenerate on the chosen complement.

Use \(l=j/2>1\) and scale
\[
       r=\epsilon R,\qquad p_r=\epsilon^l P,\qquad
       T=\epsilon^{l-1}t,\qquad w=\epsilon^{l+1}W .
\]
In what follows a dot denotes the unscaled derivative and a prime the derivative in \(T\). The tangential Hamilton equations in the moving coordinates are
\[
 \omega(y_s\dot s+y_w\dot w+y_r\dot r,\ y_s)=f_s,\qquad
 \omega(y_s\dot s+y_w\dot w+y_r\dot r,\ y_w)=f_w
\]
in the convention \(\iota_{X_F}\omega=dF\). The old radial equation becomes
\[
       \dot p_r=-f_r+\omega(y_s\dot s+y_w\dot w,\ y_r).
\]
These equations avoid treating an \(r\)-dependent coordinate change as canonical in the full space.

Substitute \(\dot w=\epsilon^{2l}W'\), \(\dot r=\epsilon^l P\). The first tangential equation solves for \(\dot s=O(\epsilon^{2l})\): its right side is of this order, and the cross pairings with \(y_s\) vanish at \(w=0\). In the \(r\)-velocity term one has more precisely \(\omega(y_r,y_s)=O(rw)\). It follows that \(s'=O(\epsilon^{l+1})\). Dividing the normal equation by \(\epsilon^{l+1}\) gives at order zero
\[
                M(0,s)W=R P\, a(s)
\]
for a fixed vector \(a\) from the moving normal velocity, with the first \(W'\) term only at positive order \(\epsilon^{l-1}\). The extra term in the radial equation is \(O(\epsilon^{2l+1})\). At fixed \(s,w\) one has \(f_r=j r^{j-1}\lambda(s)+O(\epsilon^{2l})\). Consequently
\[
      R'=P,\qquad P'=-j\lambda(s)R^{j-1}+O(\epsilon),\qquad s'=O(\epsilon^{l+1}).
\]

These estimates construct an actual formal solution in \(\epsilon^{1/2}\) with coefficients that are time germs. At each order solve the \(s,R,P\) equations first with fixed initial values, using the already known lower orders of \(W,W'\). The normal equation then determines that order of \(W\) algebraically by the invertible \(M(0,s_0)\), because its derivative occurs only at strictly positive excess. This determines the necessary initial series for the normal variable as well. Take \(R(0)=1,\ P(0)=\sqrt{-2\lambda(s_0)}\). The limiting radial motion is exactly the finite-singularity monomial solution of IO. The position at order zero is fixed. Substitution into the derivative Hankel identities is valid also for this formally chosen family of initial states, and gives the same contradiction. This proves IS. \(\square\)

**Corollary I4.** For \(d\le4\) every noncharacteristic phase-induced determinant divisor passes the first-order commutator test of §5. In fact the divisor has dimension at most three. Ranks zero and one of its singular tangential cometric pass by II. The only other possibility is a rank-two plane distribution in dimension three. Write its annihilator locally as \(\alpha\). Either \(\alpha\wedge d\alpha=0\) identically, in which case II applies by integrability, or the kernel cone is generically symplectic: its restricted form, up to sign, is \(d(\tau\alpha)\) and the square is nonzero at nonzero \(\tau\) on the contact set. This contradicts IS because corank one has Schur order \(4m>2\).

The corollary does not handle characteristic divisors or divisors where \(A\,dr\) itself vanishes. Those have different normal forms.

## 9. The vanishing-row case is harmless

**Theorem IV.** At a phase-induced divisor with \(A\,dr=0\bmod r\), one has \(C\,dr=0\bmod r\) for (IP1). Both divergence operators preserve the valuation ring there.

Here are details on the moving torus field used in the proof. Choose the angular origin on the section of a fixed spatial point in a full-projection chart. The momenta at that point are algebraic over the action variables by full rank and [AX](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/action-extension.md). The section is Lagrangian, so these are canonical angles. The Laurent coefficients of the measured tuple are algebraic over the actions by the jet and Vandermonde reconstruction at that section. The full field \(K\) thus pulls back into a finite extension of \(\mathbb C(I)(z)\) obtained by extending the coefficient field only. The canonical momenta \(p_y\) do as well: invert the angular derivative of the positional coordinates and use the pullback of the tautological form on the torus, with angular part \(I\cdot d\theta\). Equivalently \(\dot y=A p_y\) determines them generically. One may enlarge the algebraic coefficient field further when factoring a Laurent prime. This algebraic choice of origin ensures that the differentials below are actual differentials in \(I,z\), with no extra transcendental constants.

Let \(P\) be the angular prime, \(e=\operatorname{ord}_P r\). Since the kinetic time derivative on Laurent monomials has distinct weights and fixes the coefficient field, it is transverse to \(P\) by [VS1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-symbols.md). Hence \(\operatorname{ord}_P \dot r=e-1\). If \(e>1\), every derivative of \(r\) in \(I,z\) vanishes on \(P\). Pairing \(r\) by the canonical bracket with the \(J\)-derivative of each integral \(y_j\) gives \(C^{1j}=0\bmod P\), hence also modulo \(r\) in the restricted valuation. The same applies to \(A\).

Suppose \(e=1\). The differentials of the residue coordinates \(y_2,\ldots,y_d\) on \(P\) are independent by their algebraic independence over \(\mathbb C\) and characteristic zero in the algebraic moving field just described. Since \(dr\) is transverse, the full tuple \(dy_i\) is independent along \(P\). Let \(\beta=\sum_i p_i\,dy_i\) be the tautological form in these coordinates. Its differential is regular in the full phase chart by canonicity, and \(\beta(X_H)=2H\) is regular. If \(\beta\) had a pole of order \(l>0\), write \(\beta=r^{-l}\beta_0\) with regular leading form \(\beta_0\). Regularity of \(d\beta\) forces \(dr\wedge\beta_0=0\bmod P\). Thus \(\beta_0\) is a nonzero multiple of \(dr\) there. Transversality of \(X_H\) contradicts regularity of \(\beta(X_H)\). Therefore \(\beta\) and all \(p_i\) are regular by independence of the differentials. Now \(\dot r=A^{1j}p_j\) cannot be a unit if the whole first row vanishes, excluding this case. Both divergence operators have regular coefficients when the first rows vanish, since the only possible logarithmic pole of their density derivative is in \(dr/r\). \(\square\)

Together II, IS and IV leave in dimension at most four only the characteristic case \(A^{11}=0\bmod r,\ Z_A\ne0,\ k>0\) in this approach.

## 10. A restriction at every complex characteristic conormal

There is a weaker version of IC that needs no slice hypothesis. Let \(w\) be a generic state on the conormal of a characteristic divisor, with \(y,p_y\) the adapted phase coordinates. Approach it along a generic algebraic or formal arc \(w(\epsilon)\) off the divisor. Choose one Puiseux branch of the action tuple and write \(I_0\) for its specialization. Then
\[
  I_0\in V_{\mathbb C},\qquad
  V=\operatorname{span}_{\mathbb Q}\{m\in\mathbb Z^d:
                                  m^t S I_0=0\}.                 \tag{IL1}
\]
Thus \(I_0\) is in the radical of the restriction of \(S\) to the complexification of a rational space. In particular \(SI_0=0\) if every rational subspace has restricted real radical contained in \(\ker S\).

Here are details including the specialization of the action tuple. The actions at generic points are algebraic in \(K(p_y)\), by the phase recurrence and the action formula in [RA](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-PA.md). Their symmetric orbit polynomials under the finite ambiguity representation have coefficients in that field and are homogeneous polynomial first integrals in momenta by AX. Taking iterated brackets in the moving chart as in §2 proves integrality of their coefficients at the divisor. Thus the actions on a generic arc are bounded in valuation and have Puiseux specializations. The same holds for all generic velocities. One can choose the arc so the rational formulas and generic inverse maps needed below have nonzero denominators as Laurent series. For example take independent generic coefficients for its first-order increments in adapted coordinates and extend the coefficient field as needed.

The phase flow along the arc in angular variables multiplies by \(e^{itSI(\epsilon)}\). Every coordinate \(y,p_y\) along it is a rational expression in these exponentials, with coefficients in a finite Puiseux extension. For the positional generators this follows from the finite signals and the Vandermonde solution for their time amplitudes. Products and quotients give \(K\), and \(p_y=A^{-1}\dot y\). At time zero, a time amplitude already includes the initial angular phase. The rational formulas can be viewed as expressions on the torus with that phase absorbed in the coefficients.

Fix an integral vector \(a\) orthogonal to \(V\). Insert an additional multiplier \(u^{a_j}\) into each angular exponential, with \(u\) an independent nonzero scalar. Any Laurent polynomial in the exponentials splits, at each Puiseux coefficient, into a finite sum of polynomials in \(t\) times \(e^{it m^t S I_0}\). Terms sharing a limiting time frequency have the same \(u\)-power. Independence of the distinct exponential polynomials therefore implies that the first nonzero Puiseux order is unchanged by inserting \(u\). This holds for quotients as well and commutes with time differentiation. Without \(u\), the Hamiltonian system is regular along the conormal motion, so its phase coordinates have nonnegative order, and the specialized motion stays conormal since \(A^{11}=0\bmod r\). More explicitly, use the regular coefficient ODE to specialize as time germs first. The rational exponential expressions have the same specialization over meromorphic time germs, by clearing denominators. Thus \(r\) and the tangential momenta have strictly positive order, also after the insertion of \(u\).

In the angular direction \(u\partial_u\) the tautological form on the phase torus gives the constant \((1/i)a^t I(\epsilon)\). In positional coordinates this same contraction is \(\sum p_j u\partial_u y_j\). At specialization its first summand vanishes because \(r\) has positive order, and all other summands vanish because the tangential momenta have positive order. Hence \(a^t I_0=0\). This proves (IL1). The tautological identity holds along the inserted torus by the generic canonical chart, as a rational identity after clearing the denominators. No independence of the specialized frequencies is required.

The restriction (IL1) alone is insufficient when the restriction of \(S\) to a rational subspace has an extra real kernel. Such a kernel need not have a rational basis.

## 11. A smaller transport obstruction on the characteristic divisor

On an ordinary local piece of a characteristic divisor with \(C^{11}=0\bmod r\), use a local normal gauge with \(Z_A=\partial_s,\ b_A=0\), and transverse coordinates \(z\). Such analytic coordinates exist locally: rescale the defining function by a unit solving a scalar transport equation along the nonzero \(Z_A\), then straighten the rescaled vector field. Unlike IC this part needs no algebraicity of the coordinate change.

Let \(b=b_C\). The two commuting Hamiltonian fields restricted to the conormal (normal momentum \(p_r=\tau\)) are
\[
     \tau\partial_s,\qquad
     \tau Z_C-\tfrac12\tau^2 b\,\partial_\tau .
\]
Taking their commutator gives
\[
         b=b(z),\qquad
         Z_C=(d(z)-\tfrac12 b(z)s)\partial_s+E(z)\cdot\partial_z.
\]
Since \(J_A=0\), the residue density \(\rho\) is independent of \(s\). Thus
\[
                 J_C=(\sigma+\tfrac12)b-\operatorname{div}_\rho E .
                                                                    \tag{IC2}
\]
One can equivalently ask for invariance of \(\rho\,\tau^{2\sigma-2}\,ds\,dz\,d\tau\) under the second displayed flow, locally where \(\tau\ne0\).

**A restriction on \(E\).** Choose full null coordinates with \(A^{rr}=0,\ A^{rs}=1,\ A^{rz}=0\) throughout the formal neighborhood. They can be obtained by solving the null eikonal equation with prescribed zero set. In the gauge \(A^{rr}=O(r^2)\) its successive coefficients solve linear transport equations along \(\partial_s\), beginning with the correction in degree two. Extend \(s,z\) by transport along the resulting null gradient so that it is \(\partial_s\). These changes are the identity through first normal order for the defining function and on the divisor for the tangential coordinates.

Write \(G=A^{zz}\). Then \(E(z)\) belongs to \(\operatorname{im}G(0,s,z)\) for all generic \(s\). To prove this, if the kernel is nonzero, split off an invertible block of \(G\) and complete the square. Let \(l\ge1\) be the first order of the remaining nonzero Schur matrix, which exists since \(\det G=-\det A\). Use a generic kernel momentum parameter \(\eta\), extended in \(r\) by solving the minimizing linear equations in the invertible block, denoting the full resulting \(z\)-momentum by \(p_z(r)\). Set
\[
              p_s=0,\qquad p_r=-A^{sz}p_z(r).
\]
Then \(H_p=O(r^l)\) and the tangential derivatives \(H_s,H_z\) have that same order. The latter follow by differentiating the reduced quadratic, since the eliminated momentum derivatives vanish. The normal derivative \(H_r\) has order \(l-1\) with nonzero leading coefficient for generic \(\eta\). The Poisson identity \(\{H,J\}=0\) forces \(J_{p_r}=0\bmod r\), hence \(E\cdot p_z(0)=0\) for all kernel momenta. This proves the claimed image condition. In dimension four or below, \(\operatorname{rank}G(0)\le1\), so \(E=0\) unless this is a line independent of \(s\).

**An active residue.** Suppose \(SI_0=0\) on the conormal and \(E=0\). If at least one gradient expression has residue nonconstant in \(s\), then \(b=0\) and (IC2) vanishes. Indeed the finite signal of that expression along \(H\) is polynomial in time on the conormal. Its time frequencies are integer linear combinations of the original frequencies, so the annihilating equation with all roots zero specializes there. The same holds for its signal along \(J\): in action angles the velocities \(BI\) are fixed linear combinations of \(SI\). In either case one can extend the annihilator by adjoining the finite translates of the character list under the ambiguity group, so the symmetric coefficients are invariant and regular by the bracket argument of §2. Thus the residue is a nonconstant polynomial in \(s\) at generic fixed \(z\). If \(b\ne0\), motion under \(J\) at the same \(z\) gives
\[
      s(t)=\frac{2d}{b}+
              \frac{s(0)-2d/b}{1+b\tau(0)t/2}.
\]
That polynomial composed with this function has a finite pole for generic initial \(s(0),\tau(0)\), contrary to the second polynomial signal. This proves the assertion.

In particular for a ruled prime of IC with an active gradient residue, the transport test succeeds automatically when \(\operatorname{rank}G(0)=0\), or for rank one with varying image line. The conclusion uses polynomial signals for the actual gradient functions. One cannot replace a gradient expression by an arbitrary quotient of two such functions in the finite-pole contradiction.

## 12. It suffices to test the divisors that have active Laurent residues

There is a useful way to remove many exceptional valuations without assuming that all reached functions are Laurent. Write
\[
           R=K\ \cap\ \{\text{Laurent polynomials on the moving torus}\}.
\]
The coefficients may be algebraic over the action parameters. Equivalently take the intersection of the valuation rings in \(K\) induced by Laurent primes on the moving torus, using the realization in §9. This is a finite-character family: any fixed nonzero fraction has nonzero order at only finitely many distinct members. The gradient algebra lies in \(R\), and \(\operatorname{Frac}R=K\).

Call a member \(v\) of the family essential here if some fraction in \(K\) has negative valuation at \(v\) and nonnegative valuation at every other member. Testing integrality at essential members suffices. In fact, if a given fraction has poles, choose a nonempty subset \(S\) of its finite pole set minimal among the nonempty pole sets of fractions in \(K\). Let \(f\) have pole set \(S\). If two valuations in \(S\) are distinct, there exists a \(u\in R\) for which the ratios \(v(u)/(-v(f))\) over \(S\) are not all equal. Otherwise proportionality on \(R\) extends to \(K^*\), contradicting distinctness of normalized valuations. For a rational number \(a/b\) strictly between the minimum and maximum of these ratios, with positive integers \(a,b\), the fraction \(f^a u^b\) has a strictly smaller nonempty pole set. This proves the claim.

At an essential member with witnessing fraction \(f\) of pole order \(p>0\), the residues of elements of \(R\) have full transcendence degree \(d-1\). Indeed, a residue of a quotient \(g/h\) from the gradient algebra with \(v(g)=v(h)=n\) has its \(p\)-th power represented by the quotient of the residues of \(g^p f^n\) and \(h^p f^n\), both in \(R\) and both of order zero. In particular the nonzero \(Z_A\) at a characteristic essential prime acts nontrivially on at least one Laurent residue. The full residue field is separable algebraic over the field generated by such residues.

The active-residue proof of §11 now applies with \(R\) in place of the gradient algebra. Indeed \(R\) is regular at the prime in question, and each of its members has a finite angular signal on the open phase chart by definition. Its annihilator along either \(H\) or \(J\) has regular coefficients by the invariant polynomial argument there. The corresponding jet identity in \(K(p_y)\) specializes at the conormal because the member is regular at this prime. Global smoothness of an element of \(R\) on the original real manifold is unnecessary. Thus at all essential characteristic primes with \(SI_0=0\) and \(E=0\) the transport obstruction (IC2) vanishes. No test of \(Y\) is required at the other, inessential primes.

## 13. The nonresonant density order always gives a slice

For \(4\nmid k\) the ruled hypothesis in IC holds at **every** characteristic prime, even if no pole in the reached space has been observed. In the presence of a reached pole this is VS6. Otherwise use the spaces \(W_n\) of [VC](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/review-symbols.md), spanned over \(\ker X\) by the degree-\(n\) coefficients of reached vectors of order at least \(n\), with \(X=Z_A\). By VC the transport at degree \(n\) is
\[
                 2(\sigma-n)(X+na/2),\qquad a=b_A .
\]
There is no integral resonance. Since \(W_{-1}=0\), their dimensions are finite, increasing by at most one per step. They are unbounded: take a nonconstant-over-\(\ker X\) residue from two gradient expressions of equal order and form their products as in VC. Its powers are independent over \(\ker X\) by separability. Thus for some \(n>0\) the transport kernel contains a nonzero element \(u\) with \(Xu/u=-na/2\). In the finite extension adjoining \(h=u^{-1/n}\) put \(\delta=h^{-1}X\).

For each initial coefficient \(g\) of a gradient expression of degree \(m\), \(h^m g\) is killed by a power of \(\delta\), by iterating the transport identity of VS3. Some such coefficient is not \(\delta\)-constant, since equal-degree quotients generate the residue field. Dividing its penultimate nonzero derivative by its last gives a slice \(s\) with \(\delta s=1\). All these normalized coefficients are polynomials in \(s\) over the constants by successive subtraction of the highest powers. Their equal-degree quotients generate the original residue field, so the finite extension is algebraic over its constants and \(s\). This proves the assertion.

For \(4\mid k\) a reached pole of unbounded order still gives the slice by VS6. In particular a gradient residue active for \(X\) forces the slice in every density order by the commutator construction there. An active **Laurent** residue from §12 suffices for the subsequent transport cancellation, but need not itself belong to the measured gradient algebra for this last pole-growth argument.

## 14. What the density test proves in dimension four

Combine §§1–13. In addition to the initial full-phase hypotheses, suppose the following hold at every **essential** characteristic valuation of positive determinant order.

1. Either the order \(k\) is not a multiple of four, or reached pole orders there are unbounded, or the conormal frequency tuple vanishes by some other argument such as (IL1) with its restricted-radical condition.
2. In the null coordinates of §11, the transverse matrix \(G(0,s,z)\) has zero rank, or its generic image lines have zero common intersection as \(s\) varies. More generally one can instead test the single density equation \(\operatorname{div}_\rho E=(\sigma+1/2)b\) of (IC2).

Then \(D_B\) for (IP1) commutes with \(L\), and the sharp dimensions are \(d\) directed under concentration and \(d+1\) reversible, including one-clock lower bounds. Indeed the first condition gives \(SI_0=0\) by IC and §13, or directly. The second gives \(J_C=0\) by §11 and the active Laurent residue of §12, or by the supplied equation itself. By (IP3) the first-order anomaly is regular at these primes. At the other primes regularity follows from I4, IV or an invertible determinant. Thus it preserves \(R\) by §12 and vanishes by §1. Now apply [TR2 and TO](angle.md).

In the absence of the two conditions this argument still confines an obstruction in dimension four to one of two specific possibilities. The first is an essential characteristic divisor of order divisible by four, with bounded pole orders in the reached space, no active gradient residue and a nonzero conormal frequency tuple. The second, after conormal vanishing, needs a fixed transverse image line and failure of (IC2). Either would obstruct this choice of auxiliary quadratic. This is not an assertion that either configuration occurs, or that failure of one compatible quadratic rules out a grid. Higher dimensions also allow nonintegrable tangential distributions beyond II and IS.
