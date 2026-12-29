# From one spectrally sparse comparison to an interval of mixed times

Here is a one-step equivalence for a common bounded-degree model with some infinite set of positive times. Unlike [the orthogonal block construction](degree_times_blocks.md), the result requires neither orthogonal sparse labels nor a bound on the number of interactions of any entire eigenspace. The main ingredient is an exact local symmetric functional calculus on the reached subspace. The construction fixes an actual time interval. It does not approximate equality by taking a limit of chains.

Require holding probabilities bounded below by a positive constant at **one** step. No common lower bound on the other nonzero probabilities is required. The models in [D](degree.md) and [DB](degree_times_blocks.md) have this property. As before, the family uses one countable site set, stationary law, band identification and bounded-degree union support. All mixed words have nonempty positive gaps. A complete cutoff permits hidden spectrum accumulating at its lower endpoint from below.

**Theorem DI.** With the smooth target and reached space of [DT](degree_times.md), the following are equivalent.

1. A common bounded-degree comparison exists for some infinite set of distinct positive times, with a uniform holding floor at one step.
2. A single bounded-degree comparison exists at some positive time \(s\), with a uniform holding floor and every row of its reached isometry supported on at most \(D\) distinct energies, for one finite \(D\).
3. A common bounded-degree comparison exists on an open interval of positive times, with a common support and holding floor.
4. For some \(T<\infty\), every compact interval in \([T,\infty)\) admits a common bounded-degree comparison with a uniform holding floor.

The equivalence holds in the class of all reversible steps and separately in the class of positive semidefinite reversible steps. In part 4 the same site law and identification work throughout the ray, but the degree bound is asserted on each compact interval separately. Requiring a common locally finite support on the unbounded ray is impossible by DT0. If the model of part 2 has a positive floor on **all** nonzero probabilities, the conclusions of parts 3–4 can include such a floor. The proof allows arbitrarily large finite eigenvalue multiplicities. A further equivalent test uses a single finite family of mixed steps with a uniform holding floor at one of them, for which the number of distinct times exceeds the maximum one-step union ball size (including its center).

Part 2 is intrinsically testable using a sparse Parseval family and the one-time inequalities of [DT §§2–4](degree_times.md). Impose the finite energy support bound separately. For a prescribed holding floor \(h>0\), include every diagonal and replace each diagonal support-function term \([a]_+\) in (DT5) by \(ha+(1-h)[a]_+\). In this one-time test (DT2) need not be imposed, because only the combined row equation at \(s\) is yet known. All these constraints concern a single time and do not require any hidden time family as input. The necessity of the separate finite energy bound follows from the interpolation argument of DT for any infinite family, or for the finite family with more times than its maximal union ball size.

Once part 2 holds, (DT2) is automatic on an enlarged neighborhood, independently of the holding floor. At \(x\), write the row equations for \(P^j\) with \(1\le j\le D\). Their right sides are the sums of \(r^jW_{x,\lambda}\) over the at most \(D\) distinct positive numbers \(r=e^{-s\lambda}\). Vandermonde inversion recovers every \(W_{x,\lambda}\) inside the span of the marked rows at graph distance at most \(D\). The point requiring a separate proof is that a continuum of those algebraic combinations can be realized by **symmetric, nonnegative** matrices with a common propagation bound.

## 1. Symmetric interpolation with finite propagation

Use counting coordinates for the atomic Hilbert space. Let \(P\) denote its symmetric step matrix, with nonnegative entries and \(\|P\|\le1\). Let \(U\) denote a reached isometry satisfying \(PU=UT\) where \(T\) has complete pure-point spectrum in \((0,1]\) with zero a possible accumulation point. For the application \(T=K_s|_{\mathcal H}\). For each row \(x\) let
\[
    \Sigma_x=\{r:e_x^* U\Pi_r\ne0\},
\]
where \(\Pi_r\) is the corresponding reached spectral projection and \(e_x\) the counting-coordinate unit vector. Suppose \(|\Sigma_x|\le D\). Here the constant eigenvector ensures the sets are nonempty. Let \(\Delta\) bound the number of sites in a closed one-step neighborhood. Write \(M=D\Delta\).

**Lemma DI1.** For every real scalar function \(f\in C^{2M}([0,1])\) there is a real symmetric matrix \(Z_f\) of propagation at most \(3M\) in the support graph of \(P\), linear in \(f\), such that
\[
          Z_f U=U f(T),\qquad
          |(Z_f)_{xy}|\le C_M\|f\|_{C^{2M}}
                                  \sum_{j=0}^{3M}(P^j)_{xy}.
                                                        \tag{DI1}
\]
The constants do not involve eigenvalue spacings. This is an extension of a functional calculus **on the reached space**. There is no claim that \(Z_f=f(P)\) on its complement.

**Proof.** Write \(E_x=e_x e_x^*\), and let \(q_x\) be the polynomial of degree less than twice the size of
\[
                       S_x=\bigcup_{y\in N[x]}\Sigma_y
\]
interpolating \(f\) and \(f'\) on \(S_x\). Its coefficients are bounded by \(C_M\|f\|_{C^{2M}}\). Indeed form the Newton polynomial on the list of nodes with each node doubled. The divided difference of order \(k\) is bounded by \(\|f^{(k)}\|_\infty/k!\), by the ordinary repeated Rolle argument and continuity as nodes coalesce. Each product of \(k\) linear factors with roots in \([0,1]\) has coefficient sum in absolute value at most \(2^k\). This proves the bound uniformly even when distinct nodes become arbitrarily close.

The directed matrix \(X=\sum_x E_x q_x(P)\) satisfies \(XU=Uf(T)\) exactly, since row \(x\) needs the prescribed values only on \(\Sigma_x\). It is bounded because each polynomial degree and its coefficients are uniformly bounded and \(P\) is entrywise nonnegative. Its transpose usually has a different action. Define polynomial divided differences
\[
      H_x(z,r)=\frac{q_x(z)-q_x(r)}{z-r},
\]
with the diagonal value given by the derivative. For an ordered pair \(x,y\) with \(P_{xy}\ne0\), let \(K_{xy}(z,r)\) be the remainder of \(H_x(z,r)-H_y(z,r)\) on division in the variable \(r\) by \(\prod_{a\in\Sigma_x}(r-a)\). Two properties are needed:
\[
\begin{array}{ll}
 K_{xy}(z,r)=H_x(z,r)-H_y(z,r)
                              & (r\in\Sigma_x,\ \text{all }z),\\
 K_{xy}(z,r)=0                & (z\in\Sigma_y,\ \text{all }r).
\end{array}                                             \tag{DI2}
\]
The first is the remainder identity. For the second, both \(S_x\) and \(S_y\) contain \(\Sigma_x\cup\Sigma_y\). The two divided differences agree on the resulting grid \(\Sigma_y\times\Sigma_x\), **including its diagonal** by the derivative interpolation. At fixed \(z\in\Sigma_y\) the remainder has smaller degree than the number of its distinct roots in \(r\), proving the assertion. All its coefficients remain bounded by \(C_M\|f\|_{C^{2M}}\). The divided difference of a polynomial is a sum of monomials, and the finite long division uses a monic divisor of bounded degree with bounded coefficients. There is no division by a spectral gap.

Write \(K_{xy}(z,r)=\sum k_{ab}^{xy} z^a r^b\), and form
\[
              Y=\sum_{x,y}P_{xy}
                      \sum_{a,b} k_{ab}^{xy} P^a e_y e_x^*P^b .
                                                        \tag{DI3}
\]
For each \(a,b\) the middle matrix has absolute entries bounded by \(C_M\|f\|_{C^{2M}}P\). Here one uses symmetry of \(P\) since \(y\) is the row and \(x\) the column. The term is therefore bounded entrywise by that constant times \(P^{a+b+1}\), with \(a\le2M-2,\ b\le D-1\). This gives boundedness and finite supports on all graph balls in the calculation.

For any eigenvalue \(r\) put \(U_r=U\Pi_r\), \(h_{xr}=e_x^* U_r\). Using \(r h_{xr}=\sum_y P_{xy}h_{yr}\), we obtain
\[
\begin{split}
        (X^*-X)U_r
          &=\sum_x (q_x(P)-q_x(r))e_x h_{xr}\\
          &=\sum_x H_x(P,r)(P-rI)e_x h_{xr}\\
          &=\sum_{x,y}P_{xy}
                       (H_x(P,r)-H_y(P,r))e_y h_{xr}\\
          &=Y U_r .
\end{split}                                             \tag{DI4}
\]
The last line is the first equality of (DI2) on the support of \(h_{xr}\). On transposing (DI3), the coefficient polynomial becomes \(K_{xy}(r,P)\) on \(e_x h_{yr}\). The second equality of (DI2) therefore gives \(Y^* U_r=0\). These are rowwise finite computations, valid on the whole reached space by boundedness and the spectral decomposition. Now take
\[
                      Z_f=\tfrac12(X+X^*-Y-Y^*).
\]
It is symmetric and acts as \(X\) on \(U\mathcal H\). The preceding entry bounds and nonnegativity of the powers of \(P\) prove (DI1). \(\square\)

## 2. A positive interval from a single step

Let \(P\) be as in part 2 of DI. Write \(g_i\) for the observed functions and \(A_i\) for their smooth multipliers on the reached space. The exact hypotheses are
\[
    PU=UT,\qquad P M_{g_i}U=UT A_i,\qquad
    P|_{\mathcal V^\perp}\le\beta_s I,\qquad
    P_{xx}\ge h>0 ,
\]
where \(\mathcal V=UV\), and the endpoint \(\beta=\beta_s\) is not an eigenvalue on the complement. Choose an odd integer \(N\ge3M+7\), and for \(\alpha\) in a small neighborhood of \(N\) put
\[
 \begin{split}
      f_\alpha(r)&=r^{\alpha-2}-r^{N-2}
         =a_\alpha+b_\alpha(r-\beta)+(r-\beta)^2 g_\alpha(r),\\
      Z'_\alpha&=a_\alpha I+b_\alpha(P-\beta I)
                       +(P-\beta I)Z_{g_\alpha}(P-\beta I),\\
      B_\alpha&=P^N+P Z'_\alpha P .
 \end{split}
                                                        \tag{DI5}
\]
Use the Taylor coefficients at \(\beta\) and the continuous remainder on \([0,1]\). Since \(N-2>2M+2\), the norms \(\|f_\alpha\|_{C^{2M+2}}\) tend to zero as \(\alpha\to N\). This follows by differentiating powers, with \(r^\epsilon|\log r|\) bounded for any fixed \(\epsilon>0\). Taylor's integral remainder gives \(\|g_\alpha\|_{C^{2M}}=o(1)\). The two factors of \(P-\beta I\) keep the correction small **relative to the distance to the spectral endpoint**, including when there is no absolute gap there.

The entrywise estimate of DI1 yields
\[
       |(B_\alpha-P^N)_{xy}|\le C_M\|f_\alpha\|_{C^{2M+2}}
                            \sum_{j=2}^{3M+4}(P^j)_{xy}
             \le C_{M,N,h}\|f_\alpha\|_{C^{2M+2}} (P^N)_{xy}.
                                                        \tag{DI6}
\]
The last inequality appends \(N-j\) holding moves at the destination, each of weight at least \(h\). It works in counting coordinates as well as probability coordinates. No positive lower bound on moving edges is needed. Thus \(B_\alpha\) is entrywise nonnegative, with the same support as \(P^N\), for all \(\alpha\) sufficiently near \(N\). It is symmetric and fixes \(Ue\) by (DI1). It gives a reversible probability transition in the original stationary coordinates.

By applying the rightmost \(P\) first, then (DI1), the exact identities are
\[
             B_\alpha U=U T^\alpha,\qquad
             B_\alpha M_{g_i}U=U T^\alpha A_i .
\]
In particular the rightmost \(P\) removes the old multiplication defect without any inverse heat operation. The invariant observed subspace is the same for every \(\alpha\).

For the hidden cutoff, the odd exponent and \(\beta>0\) imply
\[
       \beta^N-r^N\ge c(\beta-r)\qquad(-1\le r\le\beta)
\]
for some fixed \(c>0\). The quotient extends continuously at \(\beta\) with value \(N\beta^{N-1}>0\) and is positive everywhere else on the compact interval. The perturbed expression \(\beta^\alpha-r^N-r^2(a_\alpha+b_\alpha(r-\beta))\) still vanishes at \(r=\beta\), and the change in its derivative tends uniformly to zero on the same interval. It is therefore at least \((c/2)(\beta-r)\) near \(\alpha=N\). For \(v\in\mathcal V^\perp\) the remaining quadratic-form error is bounded by
\[
    \|Z_{g_\alpha}\|\cdot\|(P-\beta I)Pv\|^2
          \le(\beta+1)\|Z_{g_\alpha}\|
                                \langle v,(\beta I-P)v\rangle .
\]
Here the right side tends to zero relative to the last form, by DI1. Consequently
\[
       \langle v,(\beta^\alpha I-B_\alpha)v\rangle
                      \ge(c/4)\langle v,(\beta I-P)v\rangle>0
                  \qquad(0\ne v\in\mathcal V^\perp).
\]
This excludes both excess spectrum and an extra eigenvalue at the cutoff. Thus \(B_\alpha\) itself works in the general reversible class at time \(\alpha s\).

In the positive semidefinite class the starting \(P\) is positive semidefinite. Then \(B_\alpha\ge-o(1)I\) by (DI6) and \(P^N\ge0\), so the negative spectrum stays strictly above \(-\beta^\alpha\) for all sufficiently close \(\alpha\). Take \(B_\alpha^2\) at time \(2\alpha s\) in this class. Choosing a smaller open interval gives a common holding floor. If the original moving entries have a common positive floor too, (DI6) gives the same property for the new steps. The union support is contained in the \(2N\)-th graph power and has bounded degree. This proves part 3 from part 2.

Choose a closed interval \([u,v]\), \(0<u<v\), inside the interval of part 3. Its dilates \([ku,kv]\) for positive **odd** integers \(k\) cover a ray, since consecutive such intervals overlap as soon as \(k(v-u)\ge2u\). At each time \(t\) of that ray use the \(k\)-th power of the constructed step at \(t/k\), choosing any covering \(k\). Odd powers are strictly increasing on the real axis and preserve the intended closed cutoff even with negative spectrum. On a compact time interval only finitely many such exponents are needed, so the union support is still bounded-degree there. The holding estimates are preserved with constants depending on the compact interval. All steps continue to use the same \(U\), giving every mixed word. This proves part 4. Part 4 implies part 1, and the interpolation argument already gave part 2 from part 1. The finite-list version follows by selecting a number of distinct times in part 3 greater than the common one-step ball bound, and using the same finite-rank interpolation for necessity. \(\square\)

The criterion allows a choice of the time interval, and the interval produced by (DI5) can lie far above the original step. For specified short times the scalar compatibility tests of [DT](degree_times.md) still apply. The holding floor is a genuine additional hypothesis of DI used in (DI6). The proof does not require any spectral gap between neighboring reached eigenvalues or any absolute margin at the cutoff.

**Spatial corollary.** The equivalence continues to hold if all graphs are required to admit a separated placement with bounded jumps in a prescribed Euclidean dimension \(n\). Indeed the construction changes the support only by taking bounded graph powers on each compact interval. The same points and separation work, and the jump bound grows by at most the same finite power index. This gives a one-step criterion for the mixed-time question with such a placement and a holding floor. It does not assert that every single-step realization has uniformly sparse spectral rows.

The [finite rational check](degree_times_checks.py) uses ten sites and six reached modes, and interpolates \(r^9,r^{10},r^{17}\). For each function the directed matrix \(X\) has a nonzero transpose error on the reached space. The test verifies (DI4), the vanishing of \(Y^*U\), and the final symmetric action exactly. It tests the algebra of DI1 on a finite example. The uniform estimates and interval construction use the proof above.
