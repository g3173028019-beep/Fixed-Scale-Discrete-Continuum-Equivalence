# A uniform polynomial bound for the full geodesic differential

## 1. Global conclusion

Use a complete nonconstant band on a closed connected smooth Riemannian \(d\)-manifold. Assume one point of full gradient rank and an all-order comparison at high rank, meaning finitely many prescribed times of rational rank greater than the placement dimension, or an infinite set of distinct times with one jump bound. All spacings are fixed. The same proof applies under the weaker premises of [AQ](lead_analytic.md) and the word, analyticity and scalar finite-frequency conclusions used in [GD](geo_final_dynamics.md).

**Theorem GU.** Write \(G^t\) for the unit geodesic flow. There are constants \(B,C<\infty\), independent of the initial state, such that
\[
                \sup_{w\in SM}\|d_wG^t\|\le C(1+|t|)^B
                             \qquad(t\in\mathbb R).                 \tag{GU1}
\]
Every fixed finite derivative order admits its own uniform polynomial bound. In particular all Jacobi fields with unit initial data have a common polynomial bound, including those along geodesics entirely in the singular set. No orbit can approach a different orbit at equal times faster than every inverse power, even along a subsequence escaping to infinity.

The pointwise determinant method of GD alone can lose every quantitative lower bound as the state varies. We arrange its two relevant integers in a finite chain of closed analytic sets. Away from a smaller set one can quantify the losses by a power of distance. Close to it, estimate the full variational equation along the reference orbit in that set and propagate the bound to an inverse-polynomial neighborhood. The second argument takes place in the whole tangent space.

## 2. Uniform estimates for the measured functions

Pass to the compact analytic finite cover \(X\) of AQ, with its finite group \(D\) and reached space \(L^2(X)^D\) under pullback. Write \(Y=SX\), \(\pi:Y\to X\). In this chapter a trajectory signal of \(h\) means \(h_t(w)=h(\pi G^t w)\). Use \(\mathcal A\) for the gradient algebra and \(\mathcal W\) for the span of raw differential words on the unit. We need the following conclusions of [V](lead_valence.md), [AC, Section 3](audit_rc.md) and [GD, Sections 2–3](geo_final_dynamics.md).

* Every \(f\in\mathcal A\) has a scalar monic constant-in-time differential equation for \(f_t(w)\) with analytic coefficients in the initial state and only imaginary characteristic roots, including at collisions. This can also be used in a finite chart cover, with the same assertions locally. The identically zero function is harmless.
* For \(a\) the nonzero gradient Gram determinant of regular coordinates, every \(h\in\mathcal W\) is analytic and \(a^m h\in\mathcal A\) for some nonnegative integer \(m\). The same assertion holds for the inner products of the pairs of first and covariant second derivatives of finitely many such \(h\). This follows by writing out the Christoffel coefficients on the regular set and clearing denominators as in GD3.
* \(\mathcal W\) is dense in \(C^\infty(X)^D\) in every fixed \(C^k\) norm. In fact it contains each invariant finite spectral sum.

For clarity, let \(J^j\) denote the homogeneous degree-\(j\) Taylor component at the initial state in the exponential coordinates of a fixed analytic metric on \(Y\). It is a symmetric tensor. All components through a fixed degree \(j\) of \(f_t\) satisfy a common scalar equation of bounded order with bounded coefficients and imaginary roots. Indeed, if the original monic operator at \(w\) is \(p_w(\partial_t)\), differentiate the equation in the initial state. Induction gives \(p_w(\partial_t)^{j+1}J^j f_t(w)=0\), since all terms with derivatives on coefficients involve strictly lower state derivatives. These bounds are uniform on compact charts. In particular
\[
                      \|J^j f_t(w)\|\le C_j(1+|t|)^{B_j}.          \tag{GU2}
\]
To see this, use the associated first-order companion system on the list of time derivatives below its order. Initial values and matrix norms are bounded. Unitary triangularization and successive integration with diagonal factors of modulus one give a polynomial bound of degree at most the matrix size minus one, in both time directions. This proof needs no gap between roots.

Here is a lower estimate that will be used twice at nearby times. Let a vector signal \(b(t)\) solve such an equation, with initial vector \(z(0)\) of its time derivatives below the order. Fix a positive \(\epsilon\) and a compact interval \(I\) with interior. At some \(s\in I\),
\[
 \min\{\|b(T+s)\|,\|b(T+s+\epsilon)\|\}
                  \ \ge\ c(1+|T|)^{-C}\|z(0)\| .                 \tag{GU3}
\]
The inverse companion evolution gives the bound for \(\|z(T)\|\). Normalize this vector to length one when nonzero. The admissible bounded coefficient lists have compact closure, as do these unit initial data. For any limit system a nonzero analytic vector signal and its translate are simultaneously nonzero somewhere in \(I\). The maximum over \(s\) of the minimum in (GU3) thus has a strictly positive minimum on the compact data set by continuous dependence. This proves the assertion.

## 3. Finitely many invariant jets

There is a finite list \(h_1,\ldots,h_N\in\mathcal W\) whose columns
\[
                    J(h_i)_y=(dh_i,\operatorname{Hess} h_i)_y
\]
span \(E_y^{D_y}\) at **every** \(y\in X\), where \(E_y=T_y^*X\oplus\operatorname{Sym}^2T_y^*X\) and \(D_y\) is the stabilizer. In fact the list of all functions in \(\mathcal W\) spans, by invariant normal-coordinate cutoff polynomials, density and finite-dimensionality. For each possible rank \(r\) use the family of analytic Gram determinants of \(r\) of the columns. Their common zero set is defined on the compact manifold by finitely many members.

Here is justification of the last finiteness step to avoid any uniform-neighborhood assumption for infinitely many analytic germs. At each point, Noetherianity of convergent power series gives a finite subfamily generating the ideal of germs. The finite zero set so defined locally, meaning the zero set of these finitely many functions, admits a locally finite stratification by connected real analytic manifolds by the [semianalytic stratification theorem of Bierstone and Milman](https://www.numdam.org/item/10.1007/BF02699126.pdf). Shrink to meet only strata incident to the point, retaining the original connected strata for analytic continuation. Each additional member vanishes on the zero set as a germ, hence on a relatively open part of each incident stratum, and therefore on the whole stratum. The shrunken neighborhood works for all members together. Compactness gives the required finite selection. Taking the union for all ranks proves the assertion for the columns.

Let \(\Delta_r(y)\) be the sum of the principal Gram determinants of order \(r\) from this finite list, \(1\le r\le N\). Put \(\Delta_0=1,\ \Delta_{N+1}=0\). At a point of rank \(r\), \(\Delta_r>0\) and \(\Delta_{r+1}=0\). The invariant pair \((0,g_y)\) belongs to this span. Choose a single positive power \(A=a^m\) such that
\[
              A,\quad Ah_i,\quad A\Delta_r\quad\text{all belong to }\mathcal A .
\]
Write \(A_t=A\circ\pi G^t\) and use the analogous convention for the other signals.

## 4. A finite analytic filtration

Let \(j(w)\) be the first order \(j\) such that \(J^j A_t(w)\) is not identically zero as a function of time. It is bounded by a common \(J_*\) since already at \(t=0\) the analytic function \(A\circ\pi\) has uniformly bounded vanishing order on the compact manifold. Define \(r(w)\) to be the maximum rank of the columns attained at any \(\pi G^t w\). It lies between 1 and \(N\).

For \(0\le j\le J_*\) and \(0\le r\le N\) put
\[
 F_{j,r}=\{j(w)>j\}\ \cup\
           \{j(w)=j,\ r(w)\le r\}.
\]
For fixed \(j\) the sets increase with \(r\), and \(F_{j,0}=F_{j+1,N}\), with the terminal empty set understood. They form one chain starting at the empty set and ending at \(Y=F_{0,N}\). Every set is closed analytic. Indeed its equations are
\[
 J^iA_t=0\quad(i<j),\qquad J^j(A\Delta_{r+1})_t=0
                  \qquad\text{identically in }t.                 \tag{GU4}
\]
When the first equations hold, the last tensor equals \(J^j A_t\,(\Delta_{r+1})_t\), and the nonzero analytic factor for \(j(w)=j\) proves the equivalence. Each identity is finitely many analytic initial-time equations by Section 2. One can take a common upper bound for the order, or use individual orders on compact charts.

Fix \(r\ge1\) and \(w\in F_{j,r}\setminus F_{j,r-1}\). Put
\[
 \delta(w)=\min(1,\operatorname{dist}(w,F_{j,r-1})),
                \qquad \delta(w)=1\text{ if }F_{j,r-1}=\varnothing .
\]
Take \(b(t)=J^j(A\Delta_r)_t(w)\). Its initial time-jet vector \(z(0)\) through a common sufficiently large order satisfies
\[
                         \|z(0)\|\ge c\delta(w)^C.                 \tag{GU5}
\]
Indeed apply the [real analytic distance inequality](https://encyclopediaofmath.org/wiki/Lojasiewicz_inequality) to the sum of squared norms of the initial data for (GU4) defining \(F_{j,r-1}\). The terms of orders \(i<j\) vanish at \(w\). With empty zero set use the positive minimum. Taking extra time derivatives causes no difficulty, since the equation can be multiplied by a power of \(\partial_t\) to give the common order. Local charts can be shrunk before application and finitely many constants combined. This use of analyticity is only at time zero.

## 5. A bound in terms of distance to the preceding closed set

Take \(0<\epsilon<\operatorname{inj}(X)\) and a fixed short interval \(I\) with interior. Apply (GU3) and (GU5). At both times \(t=T+s,T+s+\epsilon\) we have
\[
            \|J^j A_t(w)\|\,(\Delta_r)_t(w)
                          \ge c\delta(w)^C(1+|T|)^{-C}.
\]
Both factors have polynomial upper bounds by compactness and (GU2). Each separately therefore has such an inverse-polynomial lower bound after adjusting exponents. Write \(P=(1+|T|)/\delta(w)\).

At these two times, for each \(h_i\), the homogeneous components of \(A_t(h_i)_t=(Ah_i)_t\) in degrees \(j,j+1,j+2\) give
\[
   J^j A_t\,J^l(h_i)_t =
      J^{j+l}(Ah_i)_t-\sum_{k=1}^l J^{j+k}A_t\,J^{l-k}(h_i)_t
                                  \qquad(0\le l\le2).
\]
Here products are homogeneous polynomial products and all lower components of \(A_t\) vanish. The norm of the product of two fixed-degree homogeneous polynomials is bounded below by a positive multiple of the product of their norms, by compactness of the two unit spheres and absence of zero divisors. The finitely many degrees allow a common constant. Thus induction gives \(\|J^l(h_i)_t(w)\|\le CP^C\).

At the target \(y=\pi G^t w\) the column rank is at most \(r\) and the lower bound on \(\Delta_r\) forces equality. Some \(r\)-column Gram determinant is at least \(cP^{-C}\). Its inverse has norm at most \(CP^C\) since all entries are bounded. Consequently there is a linear combination \(h\) of our list with coefficients at most \(CP^C\) and \((dh,\operatorname{Hess}h)_y=(0,g_y)\). With coefficients frozen at that choice, the second derivative of \(h_t\) along any initial unit direction equals the squared norm of the corresponding differential of \(\pi G^t\). The term involving the second derivative of the map itself vanishes by \(dh_y=0\). The two position differential bounds together yield one for \(d_wG^{T+s}\), because the map \(v\mapsto(\pi v,\pi G^\epsilon v)\) on \(SX\) has a smooth inverse on its image by the short logarithm map, uniformly on the compact bundle. Composing with the bounded derivative at time \(-s\) proves
\[
                 \|d_wG^T\|\le C(1+|T|)^C\delta(w)^{-C}.         \tag{GU6}
\]
This is a bound in **all** tangent directions at each state in the given difference.

## 6. Stability in an inverse-polynomial neighborhood

The following elementary fact is useful whenever there is an invariant smooth positive volume. Let \(\phi^t\) be a smooth flow preserving such a volume on a compact manifold \(Y\). Suppose a subset \(F\) has a uniform polynomial bound on the full \(d_v\phi^t\) for \(v\in F\) and \(|t|\le T\), polynomial in \(1+T\) for every \(T\ge1\). Then there are \(c,B,C>0\) such that
\[
 \operatorname{dist}(w,F)\le c(1+T)^{-B}
       \quad\Longrightarrow\quad
       \sup_{|t|\le T}\|d_w\phi^t\|\le C(1+T)^C.                    \tag{GU7}
\]
Take \(F\) closed, as suffices here. For either time direction and a reference \(v\in F\), put \(v_k=\phi^{\pm k}v\) for \(0\le k\le m=\lceil T\rceil\). In exponential charts about \(v_k\), the consecutive maps are \(u\mapsto A_k u+R_k(u)\), with \(\|R_k(u)\|\le C_0|u|^2\), \(\|DR_k(u)\|\le C_0|u|\) on a uniform small ball. Products \(B_{k,l}=A_{k-1}\cdots A_l\), including identities, have norms bounded by one polynomial \(P(T)\ge1\). Indeed \(B_{k,l}=B_{k,0} B_{l,0}^{-1}\) and positive invariant volume bounds the determinants away from zero, so the cofactor formula controls the inverses. Invariance of \(F\) is unnecessary.

For the nearby initial point represented by \(u_0\), use variation of constants
\[
           u_k=B_{k,0}u_0+\sum_{l<k}B_{k,l+1}R_l(u_l).
\]
If \(4m C_0 P(T)^2 |u_0|\le1/2\) and \(2P(T)|u_0|\) is below the fixed chart radius, induction gives \(|u_k|\le 2P(T)|u_0|\). Differentiating the same formula gives
\[
       \max_{k\le m}\|D_{u_0}u_k\|
           \le P(T)+2mC_0 P(T)^2 |u_0|\max_{k\le m}\|D_{u_0}u_k\|.
\]
This is at most \(2P(T)\) after absorption. Uniform chart bounds and the bounded derivative of the remaining fractional time prove (GU7).

## 7. Completion and refinements

The unit geodesic flow preserves Liouville volume. Start with the first nonempty member of the chain in Section 4. There (GU6) has \(\delta=1\). Given the polynomial estimate on a preceding member, (GU7) proves a uniform polynomial bound inside its indicated neighborhood. Outside, insertion of the inverse-polynomial distance in (GU6) gives another uniform polynomial bound on the next member. Induction over the finite chain yields (GU1) on \(Y\) and hence on \(SM\) by local isometry.

Higher derivatives follow by differentiating the time-one compositions in the same centered charts. At order \(k\), the unknown order-\(k\) derivative propagates under \(A_j\), plus a sum of bounded multilinear terms in lower derivatives. The propagators between arbitrary subintervals are uniformly polynomial by (GU1). Summing the inhomogeneous terms over \(O(1+|t|)\) steps and induction give a polynomial at each order. The normal Jacobi initial data are controlled by the unit-bundle estimate and the extra speed variation is linear. Finally the inverse flow is Lipschitz on each component with the same polynomial bound. Two distinct states in one component remain at distance at least their initial distance divided by \(C(1+|t|)^B\). Components never merge. This proves all claims. \(\square\)

A polynomial orbit covering bound follows immediately from compact packing. On \(SM\), for every fixed \(\eta>0\), at most \(C_\eta(1+T)^{B(2d-1)}\) initial states can be pairwise separated to accuracy \(\eta\) during \([0,T]\). This argument supplies no optimal exponent. The proof of (GU1) does not use the orbit coding results of GD4.
