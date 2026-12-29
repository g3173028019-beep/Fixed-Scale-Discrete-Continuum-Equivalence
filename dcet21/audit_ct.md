# AT5. A local gap test and independent verification of the transport criterion

**Verdict.** [CT](cubic_time.md) passes. In particular CT15 and the finite-cut inequalities CT16 are equivalent with the fixed incidence, geometry, isometry and multiplier requirements, and the unbounded private counts in [CE5](cubic_early.md) do not interfere with positivity. The prescribed list requires the conditional large-mark law at its half-times. For a single centered observed mode the scalar alternatives given in CT remove that qualification. For the spatial grouping use the folded choice in CT §4 if the mean stencil is the radius-one sup stencil.

Sections 1–3 audit the argument. Section 4 gives another proof of the signed-witness to current step, with a weaker requirement involving only energy pairs whose row ranges are nonorthogonal in at least one cell of a fixed witness. It uses exclusively integer powers of the original signed matrix. Gaps at unrelated energies play no role in that proof.

## 1. Projectors, currents and cut tests

Use the spatial slot coordinates and notation of [D2](../dcet2/dimension_arrays.md) and CT. Within a cell the number of original slots is \(l\) and their union meets at most \(lK\) energies. The projection \(P_\lambda\) here is onto the reached pair space at that energy, whose dimension is at most \(m^2\). The observed-pair columns are indexed by unordered pairs. Taking adjoints in \(SQ=QT_s\) and using \(Sd=QT_s Z\) gives \(T_s Q^*d=T_s Z\), so \(Q^*d=Z\) by injectivity without any bounded inverse assertion.

The gap from \(\tau_\lambda=e^{-s\lambda}\) to the other measured multipliers and zero is at least \(\min(s,1-e^{-s},1)\tau_\lambda\delta_\lambda\), by separating smaller and larger energies. For the bump in CT4 take a smooth real bump on the real line supported on half that distance, then restrict to the interval of D2. This also works at the largest multiplier, an endpoint of the interpolation interval. Its \(C^{2M}\)-norm is bounded by a constant times \(e^{2s\lambda}(\tau_\lambda\delta_\lambda)^{-2M}\). D2's finite-propagation Hermite operator \(Z_f\) thus has norm at most exponential in \(\lambda\) under CT1. The sandwich \(S Z_f S\) gives the exact selector on \(Q\) and maps \(d\) to \(Q P_\lambda Z\). No constraint on its hidden spectrum is needed.

Writing \(q_x=Q_{x\lambda}\), \(z=Z_\lambda\), the first term in the outgoing sum of CT5 is \(q_x^*q_xz\). The second term is \(q_x^*d_x\) since \(J_\lambda\) is symmetric and fixes \(Q|_{H_\lambda}\). Restricting the current to \(X_\lambda\) loses no term because one of its endpoints is in the support of \(q\) and its displacement is bounded. Enlarging the original supports by that fixed radius keeps incidence uniformly bounded by \(lK\) times a fixed volume. Cauchy–Schwarz and \(\sum_x\|q_x\|_{\rm HS}^2=\dim H_\lambda\) give CT6 for any exponentially localized \(u_{x\lambda}\) of CT15 as well.

For the bounded replacement CT7, the total norm on edges touching the exterior of radius \(A(1+\lambda)\) is bounded by
\[
       C e^{C_1\lambda}
         \sum_{j\ge A(1+\lambda)-1}(1+j)^n e^{-c j}.
\]
A fixed sufficiently large \(A\) makes this uniformly bounded. Every inner connected component has remaining divergence summing to zero, since restricting the old current to the inner edges realizes exactly this remainder. Assigning subtree sums on a spanning tree bounds each new edge by the entire absolute divergence sum plus the retained boundary norm. Inside the ball an exponential envelope \(C e^{C'\lambda-c|x|}\) is restored by increasing \(C'\). Interpolating this with the uniform norm bound gives CT8 for any prescribed small \(\gamma>0\). The same interpolation for \(q_x z\) uses its elementary uniform bound together with \(J_\lambda d\), or the corresponding separate inequality in CT15.

### Verification of CT15 and CT16

All auxiliary data besides the flow must remain fixed in this equivalence. The separate decay bound on \(q_x z\) is retained, including at isolated vertices. At each energy the full edge capacity sum is finite by the lattice bound, and hence a current solution gives CT16 on every finite set by telescoping. Passing to the entire set by exhaustion also gives total divergence zero, and therefore
\[
                       \sum_x q_x^*u_{x\lambda}=z .
\]
The same holds componentwise as a balance statement, with the left side equal to the component sum of \(q_x^*q_x z\).

Conversely fix one energy and one scalar entry of the rectangular divergence. On a finite set keep every interior edge and every exterior edge touching it, identifying all exterior endpoints with one vertex. Give that vertex the negative of the sum of the interior demands. Cuts omitting the extra vertex have the required inequalities by CT16. Cuts containing it have them by complements. This works also for an interior component with no exterior edges, where zero net demand is forced. The finite divergence map applied to the box of edge intervals has support function \(\sum_{\{x,y\}}c_{xy}|t_x-t_y|\), \(c_{xy}\) the capacity. Subtract a common constant from the test potential, so it has nonnegative entries. Integration of the inequalities for its level sets bounds its pairing with the demand by that support function. Separation of closed convex sets in finite dimensions gives a feasible flow, with no integrality hypothesis. Keep parallel edges labeled individually. A diagonal subsequence along finite exhaustions converges on every edge in its compact capacity interval. Bounded degree passes the divergence identities to this limit.

Apply the argument separately to all scalar entries. The operator norm of a rectangular flow block is at most the maximum entry times the square root of the product of its two dimensions. This factor is bounded solely in terms of the observed dimension. Thus CT16 is sufficient up to a fixed uniform change of constants. The condition is not solely a family of cuts on the observed energy graph. It also searches over the spatial realization of the signed rows and their compression matrices.


## 2. Making the signed step at a prescribed small positive time

At each energy use \(w_x=\xi e^{-\alpha|x|}\) with \(\sum_{\mathbb Z^n} w_x^2<1/4\) and \(a_\lambda=(1-\sum_{X_\lambda}w_x^2)^{1/2}\). Write \(u_x=u_{x\lambda}\) for the current witness's auxiliary columns. Then the enlarged matrices
\[
     U_x=(a_\lambda q_x,\ w_x I,\ 0)^\top,\qquad
     d'_x=(a_\lambda u_x,\ w_x z,\ w_x I_{\rm pairs})^\top
\]
are written as vertical stacks. The identity for the summed divergence gives \(U^*d'=z\), and \(U^*U=I\) by the mass choice. The last two row groups of \(M_x=[U_x,d'_x]\) give a triangular invertible square minor
\[
                 w_x\begin{pmatrix}I&z\\0&I\end{pmatrix}.
\]
Thus the Moore–Penrose left inverse \(R_x\) has norm at most \(C/w_x\). The active energy dimension and \(\|z\|\) are uniformly bounded. No inverse of a pair singular value appears.

After subtracting \(e^{-t\lambda}I\) as in CT, the residual target is \(G'_x=e^{-t\lambda}[0,U_x z-d'_x]\). Write \(b_x=q_x^*(q_xz-u_x)\). The top-right and bottom-right blocks of \(M_x^*G'_x-(G'_x)^*M_x\) are respectively \(e^{-t\lambda}a_\lambda^2 b_x\) and \(e^{-t\lambda}a_\lambda^2(z^*b_x-b_x^*z)\). In particular the last row group in \(d'_x\) adds no extra skew term. With \(\Phi\) as in CT, multiplying each off-site correction by the two column matrices gives exactly
\[
                  M_x^* S'_{xy} M_y
                     =\tfrac12 e^{-t\lambda}a_\lambda^2\Phi(F'_{xy}).
\]
This formula verifies both the sign and factor \(1/2\). Edge reversal transposes the correction. The skew part of the outgoing sum cancels the entire local skew, so the remaining \(M_x^*N_x\) is symmetric.

For \(0<\gamma<t_*/8\), the choices of \(\alpha\) in CT give \(\kappa-2\alpha>\alpha\). Thus off-site entries have norm at most \(C e^{-(t-\gamma)\lambda}w_x\), using the bounded displacement of \(y\) from \(x\) in the inverse weight. Also \(\|U_x z-d'_x\|\le C e^{\gamma\lambda}w_x\) by CT8 and the decay of \(u_x\). Bounded degree and bounded column norms give the claimed estimate on \(N_x\). In CT11 the third term equals \(R_x^*N_x^*(M_x R_x)\) by symmetry. Since \(M_xR_x\) is a projection of norm one, **only one inverse weight** enters the bound. Right multiplication of CT11 by \(M_x\) gives \(N_x\) exactly. Uniform bounded degree then yields CT12 for the entire energy block. The constants can depend on the positive lower bound \(t_*\), which is fixed before the high cutoff. Nothing here gives estimates uniform as \(t_*\downarrow0\).

For the converse in CT §5 a single \(t>0\) suffices. The enlarged rows each occupy one energy, with bounded total slots per cell and exponentially localized \(d'\) by incidence. On their first groups put at each \(x\) the blocks \(\Delta_p(x)/(a_\lambda a_\mu)\). Compression gives \(Q^*\Delta_p Q\) on every energy pair, including \(\lambda=\mu\). The map is bounded by the incidence bound and \(a_\lambda\ge\sqrt{3/4}\). Thus CT15 gives a genuine D2 witness without any gap hypothesis.


## 3. The CE5 interface, entry bounds and lattice support

Use the full low eigenspace through \(1+\lambda<R\) adapted to the active pair space. Write \(U_0,V_0\) for the cosine and sine masks of [CE5](cubic_early.md), \(U\) for the direct sum of CT9 isometries on retained energies, and \(Z_H\) for the active high projection of the pair columns. In counting coordinates the combined secondary isometry is
\[
                  Q'=(2^{-1/2}U,\tfrac12 I,\tfrac12 I)^\top
\]
in the three respective families, with the two identity copies placed as in CE5. The squared amplitudes sum to one. Each first multiplier block CT13 is divided by both cosine-complement factors \(v_\lambda^0,v_\mu^0\) and the two enlargement coefficients. Their lower bounds are fixed independently of the auxiliary cutoff. Compressing on the first family thus gives \(V_0^{-1}A_H^p V_0^{-1}\) and the second private family gives exactly the negative masked primary term from CL8. The bound on the primary tuple is independent of the choice of rare values, since its labels vanish on the rare states. The required large mark \(M\) can be fixed before \(R\).

For an observed pair the secondary coefficient column is **not necessarily** \(Q' V_0 Z_H\). Its actual CT14 value \(c\) satisfies the two identities
\[
     (Q')^*c=V_0 Z_H,\qquad
        S'_t c=Q'e^{-tL}V_0 Z_H ,
\]
where \(S'_t\) denotes the combined secondary motion. They follow separately on each energy from CT9, CT12 and the private amplitudes. Thus the difference is orthogonal to the isometry and killed by every preliminary step, exactly as required. The primary observed product is unchanged. For an unobserved active low input only the compression is needed. Its first private column \(2z_{pi}\) gives \((Q')^*d_{pi}=z_{pi}\). This yields all low-high middle entries, and the exact CL third tensor gives the low-low middle entries. Only the active pair space is used for these equations. The observed product residual after subtracting its prescribed smooth image is killed in every preliminary step, by the CL kernel constraint and the high actions just verified. Thus the entire fifth middle compression and both outer-pair actions hold for mixed nonempty gaps.

### A placement convention fixing the mean stencil

Let \(D_0\) be the original sup displacement of CT12. For the lattice \(\mathbb Z^n\) define the new cell index
\[
 y(x)=\left(1+\lfloor |x_1|/J\rfloor,
          \lfloor x_2/J\rfloor,\ldots,\lfloor x_n/J\rfloor\right).
\]
For \(J\ge\max(D_0,1)\) integral, this has fibers of size at most \(2J^n\), never uses the root, and every edge has sup displacement at most one. Keep all original slots as separate tagged coordinates inside the new cell, including all their prescribed couplings. This holds also in one dimension. The optional injective translation avoiding the origin described before the fold in CT would require a larger mean stencil. Using the fold directly avoids that additional step. The slot count of this family stays bounded when \(R\) grows.

The mean inverse square-root mass cost is bounded by \(C e^{c_1|y(x)|}\). Increase \(J\) once to have \(c_1/J<\alpha/2\). CT14 on the first family then has normalized magnitude bounded by \(C e^{-\alpha|x|/2}\). The retained tail escapes every fixed finite lattice ball by the uniform incidence bound, as only finitely many distinct energies occur there. Hence the supremum over folded cells of the total absolute normalized coefficients of the first family is \(o(1)\), without claiming any rate in \(R\). The number of observed pairs is fixed. The CL dual variables \(h_{pi}\) have a fixed sup norm since their only factors are fixed bounded noise variables, a fixed inverse noise variance and the uniformly bounded reciprocal \(1/(1+\Delta)\). This last observation is essential to using mere \(o(1)\).

For the private families the exponential ordering needed in [CE5 §3](cubic_early.md) follows from the necessary part of [D3](../dcet2/dimension_regular.md) applied to a late witness supplied by D2, once in dimension \(n\). CT15 itself gives D2 by Section 2 here. For each fixed active low energy \(\mu\) its D3 weight \(a_\mu>0\) can be divided out at that one fixed row. Thus the private weight counts hold with constants allowed to depend arbitrarily on \(R\). Smooth off-shell decay and the variable private occupancy argument of [AC5 §§1–2](audit_early.md) make their normalized coefficient sum rapidly small. The private entry bound uses at most
\[
                   2e^{-t_*(R-1)/2}\operatorname{Tr}(e^{-t_*L/2})
\]
for their entire diagonal trace above the auxiliary cutoff. It is independent of private occupancy.

The combined conditional cross vector therefore has \(\ell^1\)-norm \(o(1)\) at every outcome uniformly in the cell. Its covariance and centered-multiplier tests have entrywise absolute sums \(o(1)\) by the core support and fixed observed bounds. The covariance splitting CE5.8 continues to give polynomial **individual** slot bounds. In the first summand use direct sums of bounded blocks and the one polynomial primary correction block. In the second use the binomial series in the absolute row-sum norm. Independent signs add the two covariances. The high correction to the entry density is then at most \(C R^C e^{-cR}\) on each allowed cell pair: the first family has bounded slot count and CT12, the private families have the trace bound, and the root has polynomial count and diagonal heat. There is no correction outside the allowed cell pairs. The symmetric mean entries there have a fixed lower bound and the conditional density has an inverse-polynomial margin. Thus preliminary positivity holds.

The high actions occupy the conditional kernel's common null channels. The preliminary complement bound follows from the fixed mean gap, the \(o(1)\) complement of the conditional kernels, the low eigenvalues outside the observed cutoff, and the high norm estimates. Preliminary steps may have negative complementary spectrum. Squaring each reversible step preserves the fixed isometry and common pair null directions and gives a positive semidefinite step at twice the preliminary time. The complementary **absolute** norm bound ensures the closed cutoff is still exact. The uniform probability floor is asserted only after fixing \(R\), when the padded finite conditional alphabet, however large, has positive minimum mass. The squared support still contains every preliminary neighboring pair and loop by positive holding. Filling a finite lattice block at each cell, duplicating conditional atoms if needed, therefore yields the full lattice at the prescribed positive spacing.

This proves sufficiency at every candidate dimension passing the transport test. Necessity of D2 at \(n<r\) gives precisely CT2, not an unrestricted minimum if the signed minimum meets or exceeds \(r\). In the single-probe finite-square exception the finite cubature on a line suffices. If the full lattice and uniform floor are also desired, tensor that finite model with a rapidly mixing lattice mean step as described in [AC5 §3](audit_early.md).


## 4. Only overlapping, nonorthogonal energies need gap control

The preceding equivalence admits a weaker hypothesis than the gap bound on the entire spectrum. Here is a direct proof that also avoids Hermite interpolation of symmetric matrices.

**Theorem AT5.** Given a signed witness \((Q,\Delta_p,S,d)\) for \(\mathcal S_n\), call distinct \(\lambda,\mu\) interacting when there is a cell \(x\) with
\[
                         Q_{x\lambda}^*Q_{x\mu}\ne0 .
\]
It suffices for CT15, hence for the prescribed-time construction under the same half-time mark law, that in **one** witness
\[
             \min(1,|\lambda-\mu|)
                      \ge c_0 e^{-C_0\min(\lambda,\mu)}
                           \quad\text{on interacting pairs only}.   \tag{AT5.1}
\]
There is no condition at disjoint energy supports or at energies whose cell ranges are everywhere orthogonal. Consequently CT2 holds if a minimizing finite signed witness satisfies (AT5.1), or when \(s_5\ge r\) by the original lower bound alone. For a single witness this test still depends on the choice of its rows.

**Proof.** Put \(\tau_\lambda=e^{-s\lambda}\) for the original signed time. The bound (AT5.1) implies
\[
      |\tau_\lambda-\tau_\mu|^{-1}
                    \le C e^{C\min(\lambda,\mu)}
\]
on interacting pairs, by factoring out the larger multiplier. Denote \(q_{x\lambda}=Q_{x\lambda}\), \(z_\lambda=Z_\lambda\). The matrices of each \(S^j d\) for \(1\le j\le lK\) are exponentially localized with uniform constants since \(S\) has bounded norm and fixed propagation and this is a fixed finite list of powers. They have the exact cell formulas
\[
           (S^j d)_x=\sum_\mu \tau_\mu^j q_{x\mu}z_\mu.
\]
Project the row group on the left onto the range of \(q_{x\lambda}\) in the finite cell space. The surviving terms involve only \(\lambda\) and energies interacting with it, with at most \(lK\) distinct energies in all. Interpolate with the polynomial
\[
           \frac{t}{\tau_\lambda}
           \prod_{\substack{\mu\ne\lambda\\ q_{x\lambda}^*q_{x\mu}\ne0}}
                        \frac{t-\tau_\mu}{\tau_\lambda-\tau_\mu}.
\]
Its coefficient sum in absolute value is at most \(C e^{C\lambda}\), independently of \(x\). No inverse of the projected row itself is taken. This proves the required bound on \(q_{x\lambda} z_\lambda\), and interpolation of that bound with the uniform trivial bound gives, for any \(\epsilon>0\),
\[
       \|q_{x\lambda}z_\lambda\|
                     \le C_\epsilon e^{\epsilon\lambda-c_\epsilon|x|}.
                                                                    \tag{AT5.2}
\]

Let \(X_\lambda\) be the fixed propagation neighborhood under \(S\) of the cells carrying \(\lambda\). Define antisymmetric currents on \(S\)-edges by
\[
\begin{split}
  H^\lambda_{xy}
       &=q_{x\lambda}^* S_{xy} d_y-q_{y\lambda}^* S_{yx}d_x,\\
  G^{\lambda\mu}_{xy}
       &=q_{x\lambda}^* S_{xy} q_{y\mu}
                             -q_{y\lambda}^* S_{yx}q_{x\mu}.
\end{split}
\]
Their divergences follow from \(SQ=QT_s\), \(Sd=QT_s Z\) and symmetry:
\[
\begin{split}
 \sum_y H^\lambda_{xy}
    &= \sum_\mu\tau_\mu q_{x\lambda}^*q_{x\mu}z_\mu
                                 -\tau_\lambda q_{x\lambda}^*d_x,\\
 \sum_y G^{\lambda\mu}_{xy}
    &= (\tau_\mu-\tau_\lambda)q_{x\lambda}^*q_{x\mu}.
\end{split}
\]
Write \(\mu\sim\lambda\) for the global interaction relation in the theorem. Set
\[
         F^\lambda_{xy}
           =\tau_\lambda^{-1}H^\lambda_{xy}
              -\sum_{\mu\sim\lambda}
                \frac{\tau_\mu G^{\lambda\mu}_{xy}z_\mu}
                     {\tau_\lambda(\tau_\mu-\tau_\lambda)}.       \tag{AT5.3}
\]
A noninteracting pair contributes zero to the cross term of the first divergence at **every** cell, which is why it is omitted globally. Each edge sum is finite with at most \(2lK\) potentially nonzero terms. The resulting divergence is exactly \(q_{x\lambda}^*(q_{x\lambda}z_\lambda-d_x)\).

For decay, bound the first term using \(d\) and the displacement cap. In a summand of the second term use (AT5.2) for the \(\mu\)-factor with \(\epsilon=s/2\). The numerator factor \(\tau_\mu\) absorbs the exponential loss in \(\mu\), and both reciprocal factors are at most \(C e^{C\lambda}\). Thus (AT5.3) meets CT15 for \(u_{x\lambda}=d_x\) restricted to \(X_\lambda\), with constants independent of the energy. The incidence bound follows as before. This proves AT5. \(\square\)

Under CT1 every signed witness meets (AT5.1). The proof also specifies precisely where cancellation between distinct energies enters: it is the local Gram cross term \(q_{x\lambda}^*q_{x\mu}\). Mere spatial proximity without this term costs no separation. The proof gives neither automatic interacting-gap control for arbitrary smooth spectra nor a necessity claim for (AT5.1).
