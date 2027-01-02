# Exact two-sided recognition with no separation hypothesis on the observations

Let \(p[w]\) be a table of probabilities of all finite consecutive words on a fixed finite alphabet. Empty or ignored slots are marginalized. We ask for ordinary heat at one positive tick on a closed connected smooth Riemannian manifold with probability volume and continuous site likelihoods. Absorb the fixed tick in a constant rescaling of the metric, so the heat step is \(e^\Delta\), \(\Delta\) nonpositive. The marks need not be locally injective, have finite spectral support, or have any positive differential rank.

The result gives a test using finite real polynomial feasibility. Its integer parameters include one function of the positive integers. In particular this is not an assertion about finite decidability. Unlike [HR](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/recognition.md) it may retain more than one inequivalent smooth realization. All parameters are existential variables of the test. No points of the continuum, manifold type, distances, coordinate charts, Laplace eigenfunctions, word-to-state correspondence, or spectral cutoffs are inputs.

## 1. Result

**Theorem AR.** For each positive integer \(d\) there is a specified countable family of finite real polynomial tests \(T(d;q,D;R)\) with the following equivalence:
\[
 \text{a smooth realization of dimension }d\text{ exists}
 \quad\Longleftrightarrow\quad
 \exists q\in\mathbb N_{\ge1}\ \exists D\in\mathbb N^{\mathbb N_{\ge1}}\
             \forall R\ge1\quad T(d;q,D;R)\text{ passes}.          \tag{AR1}
\]
Each test uses finitely many entries of the table, only \(D(1),\ldots,D(R)\), and rational constants. There are versions for unweighted smooth manifolds with continuous marks or with smooth marks. In either version the possible positive smooth dimensions are precisely an upper interval of the integers, possibly empty. The one-point law in dimension zero is independent sampling from one fixed probability vector.

For a stationary finite-alphabet law, combine (AR1) with [the directed box test ED](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet-dynamics-20270101-delta/directed-test.md) at dimension \(n\). This is necessary and sufficient for simultaneous exact realizability by such a continuum and by a stationary countable chain of bounded jumps at any prescribed positive separation in \(n\) dimensions. Detailed balance can be added on the discrete side. No stationary tail bound is needed. This gives the entire feasible set of dimension pairs for the specified table. If both factors are nonempty, their positive minima vary independently **as constraints for that table**: the two tests are conjoined, and each feasible dimension may be increased by itself. It does not say that arbitrary pairs of minima are realized across different laws.

The key steps are the geometric support lemma of §2 and the one-step resolvent recursion of §3. We first work with exact moment identities, then specify their finite polynomial tests.

## 2. A support lemma by first derivatives and integration

Fix \(m\ge d\), an integer \(q\ge1\), \(C=[-q,q]^m\) and \(C'=[-q/2,q/2]^m\). Take a probability \(\mu\) supported in \(C'\) and a smooth map \(r:C\to\mathbb R^m\), smooth at least in the interior with all derivatives continuous up to the boundary. Write \(P=Dr\) in Euclidean coordinates. Impose on \(\operatorname{supp}\mu\)
\[
                r(x)=x,\qquad P=P^\top=P^2,\qquad
                   \operatorname{tr}P=d .                          \tag{AR2}
\]
For ambient polynomial vector fields \(V\) and scalar polynomials \(f\), require
\[
 \begin{split}
       \int \operatorname{tr}\big(P D(PV)\big)\,d\mu&=0,\\
       \int f^2\,d\mu-\big(\int f\,d\mu\big)^2
                   &\le q\int |P\nabla f|^2\,d\mu .                \tag{AR3}
 \end{split}
\]
Here \(D(PV)\) is the full derivative of the ambient vector \(PV\). A chart atlas is not part of the test. In particular there is no requirement that \(r\) map an entire open set to itself or be a retraction there.

**Lemma AS.** Equations (AR2)–(AR3) force \(S=\operatorname{supp}\mu\) to be a closed connected smoothly embedded manifold of dimension \(d\), \(P\) to be its orthogonal tangent projection, and \(\mu\) to be its normalized induced Riemannian volume.

**Proof.** Polynomial approximation with derivatives extends the first equation to smooth vector fields supported inside the cube. For instance apply [multivariate Bernstein approximation](https://arxiv.org/abs/1507.05235) on a rescaled cube. For each constant vector \(v\) put \(X_v=Pv\) and \(a_v=\operatorname{tr}(P D X_v)\). Using \(V=fv\) gives
\[
                  \int (X_v f+a_v f)\,d\mu=0.
\]
The orthogonal projection identity on the support is what puts the derivative in precisely direction \(X_v\). Insert a fixed smooth cutoff equal to one near \(C'\) into both \(X_v\) and \(a_v\), extending them by zero to Euclidean space. The compact support of the cutoff gives a global flow \(\Phi_v^t\). Its weighted composition
\[
      U_t f(x)=\exp\left(\int_0^t a_v(\Phi_v^s x)\,ds\right)
                                      f(\Phi_v^t x)
\]
is a smooth group on compactly supported smooth functions. Differentiating the integral of \(U_t f\) via its generator \(X_v+a_v\) gives zero. Since the weight is positive, \(\Phi_v^t(S)=S\) for every \(t\).

At \(x\in S\) select \(d\) vectors \(v_i\) with \(P(x)v_i\) independent. The successive flow map in these \(d\) time coordinates has rank \(d\) at zero and lies in \(S\). But \(Dr(x)-I\) has rank \(m-d\). Choosing that many independent scalar equations from \(r(y)-y=0\) confines \(S\) locally to a smooth submanifold of dimension \(d\). By the inverse function theorem the flow map contains a neighborhood in this submanifold. Thus the support itself is a smooth embedded manifold without boundary, with the claimed tangent spaces.

The first equation in (AR3) is now vanishing of integrals of all intrinsic divergences. Indeed every smooth tangent field is the restriction of an ambient smooth field and projection leaves its restriction unchanged. In a coordinate domain of volume density \(w\), take a vector field with sole nonzero coefficient \(\varphi/w\) in any coordinate direction. Then \(\partial_i(\mu/w)=0\) as distributions there. Thus the measure is constant times volume on each component. All constants are positive by full support. There are only finitely many components by compactness, and distinct components are separated. A function constant with different values on two components extends smoothly to the ambient cube. Approximate it in \(C^1\) by polynomials. The inequality of (AR3) rules it out. Hence there is one component, with the claimed normalization. \(\square\)

Conversely every closed connected smooth Riemannian \(d\)-manifold, \(d>0\), meets these tests in
\[
                         m=d(3d+11)/2
\]
coordinates at some \(q\). Use [Nash's smooth isometric embedding theorem](https://cvgmt.sns.it/media/doc/paper/3081/Nash_Abel-75.pdf#page=38). On a small tube the orthogonal nearest-point projection is smooth with the required derivative. Cut it off outside the tube, equal to the projection near the manifold. Take large enough \(q\) to contain the embedding in the interior of \(C'\) and dominate the Poincaré constant. Divergence integration and the ordinary spectral gap give (AR3). Smooth observations extend with cutoff, and continuous ones extend continuously by the same tube construction.

## 3. A word computation using only polynomial pairings

Use \(m=d(3d+11)/2\). The likelihoods \(\ell_i\) are continuous real functions on \(C\), required on \(S\) to be nonnegative with sum one. All pairings in this section are real. Introduce two devices to avoid unknown eigenfunctions or time parametrizations.

First, allow unknown vectors as lists of scalar moments against all polynomials on \(C\). A real linear functional \(u\) in this format is a vector of norm at most one in \(L^2(\mu)\) precisely when
\[
                   |u(f)|^2\le \int f^2\,d\mu                    \tag{AR4}
\]
for all rational-coefficient polynomials \(f\), by density, continuity and the Riesz representation theorem. We extend the notation to test functions uniformly approximated on \(C\). In this convention \(\mathbf1(f)=\int f\,d\mu\). Second, let \(L=-\Delta_S\), \(A=(1+L)^{-1}\). For smooth test polynomials write
\[
            \mathcal L f=-\operatorname{tr}\big(P D(P\nabla f)\big).
\]
On \(S\) this is exactly \(Lf\). For arbitrary vectors \(u,v\) with bound (AR4), the linear identities
\[
                   v(f+\mathcal L f)=u(f)                         \tag{AR5}
\]
are equivalent to \(v=Au\). Indeed the restrictions of polynomials are a core in the graph norm of \(L\). Smooth functions on \(S\) extend to the ambient cube, can be approximated in \(C^2\) there, and form a core by eigenfunction expansion.

Fix rational polynomials \(B_k\), with known rational uniform error at most \(2^{-k}\) on \([0,1]\), for
\[
          g(z)=\begin{cases}\exp(1-1/z),& z>0,\\0,&z=0.\end{cases}
\]
These polynomials can be specified effectively: on this interval \(|g'|\le 2\) since the maximum of \(e^{1-w}w^2\) for \(w\ge1\) is \(4/e\). The Bernstein polynomial of degree \(N\) has error at most \(1/\sqrt N\) by binomial variance. Approximate the finitely many coefficients in Bernstein form to error \(2^{-k-1}\), and choose \(N\ge 2^{2k+2}\). Let \(u_j=A^j u\) be specified by repeated (AR5) with \(u_0=u\). The identities for \(v=e^{-L}u\) are the closed inequalities
\[
          \left|v(f)-\sum_{j=0}^{\deg B_k} [z^j]B_k(z)\,u_j(f)\right|^2
                    \le 4^{-k}\int f^2\,d\mu                     \tag{AR6}
\]
for all \(k\) and all rational test polynomials. Necessity and sufficiency follow by the spectral theorem since \(e^{-L}=g(A)\). The use of the resolvent is purely in test space. No microscopic step is divided or taken to zero.

Initialize \(v_\varnothing=\mathbf1\). For each finite word \(w\), including the empty one, put \(u=v_w\) in (AR5)–(AR6) and denote the heat output by \(y_w\). For each letter \(i\) impose
\[
              v_{iw}(f)=y_w(\ell_i f),\qquad v_{iw}(1)=p[iw].    \tag{AR7}
\]
All vector lists have norm at most one since marks, heat and the resolvent are contractions. Conversely the constraints force these vectors uniquely in the Hilbert space of the recovered measure. Taking \(w=\varnothing\) is harmless since heat preserves constants. This gives the full table exactly, including overlapping alphabets with linear dependencies.

## 4. Finite real polynomial feasibility

Here are explicit conventions for the truncations. They prevent a missing uniformity condition from being hidden in a regularity hypothesis.

1. Use scalar unknowns \(s_\alpha\) for monomial moments on \(C'\), with \(s_0=1\) and \(|s_\alpha|\le(1+q)^{|\alpha|}\). Require \(\int \prod_i u_i^{a_i}(1-u_i)^{b_i}\,d\mu\ge0\) in formal moments for all nonnegative integer multi-indices, where \(u_i=x_i/q+1/2\). This forces a probability measure on \(C'\). Indeed the formal functional is positive on the Bernstein approximants to each nonnegative polynomial on the unit cube. For a fixed polynomial these approximants converge coefficientwise in a space of bounded degree, by expressing binomial moments in falling factorials. Hence the functional is positive on all nonnegative polynomials and bounded by the uniform norm. Extend to continuous functions and apply Riesz. For each vector moment use the same coordinate bound and impose (AR4).
2. At each level \(k\) use unknown polynomial approximations \(r_k,\ell_{i,k}\) of total degree at most \(D(k)\), with monomial coefficients bounded in absolute value by \(D(k)\). Impose
\[
       \|r_{k+1}-r_k\|_{C^{k+2}(C)}\le 2^{-k},
           \qquad \|\ell_{i,k+1}-\ell_{i,k}\|_\infty\le 2^{-k}.
\]
The norm is the maximum over scalar components and all indicated partial derivatives. Use the same \(C^{k+2}\) condition for smooth marks. These are finite polynomial conditions with compact universal quantification over \(C\), removable by real quantifier elimination. Increase \(D(k)\) nondecreasingly if desired. The limits are the required functions with errors at most \(2^{1-k}\) in the respective controlled norms, in particular always in \(C^2\) for \(r\). Conversely smooth approximation with these errors chosen four times smaller gives witnesses for some integer sequence. Use ordinary uniform polynomial approximation for continuous data.

3. Test on-support identities such as (AR2) or the mark sum by integrating the square of each error and requiring zero. Test nonnegativity of \(\ell_i\) by \(\int f^2\ell_i\,d\mu\ge0\) for every rational test polynomial \(f\). These tests are equivalent by continuity and the definition of support. All other exact statements of §§2–3 use countably many rational polynomials. Each test expression requires only finitely many integrals or vector evaluations on products of ambient polynomials, components of \(r,\ell_i\), and derivatives of \(r\) through order two.
4. Fix an enumeration of the tests not involving approximation tolerances. At radius \(R\) perform for each \(1\le k\le R\) the first \(k\) such tests using \(r_k,\ell_{i,k}\) in place of the functions. Allow a closed error bound \(C_e 2^{1-k}\) in expression \(e\), in addition to any intrinsic tolerance from (AR6). Here \(C_e\) is a rational number depending only on the fixed expression, \(q,d,D(1)\) and the alphabet. To compute it, use the coefficient count and bounds at level one on the cube, plus two, to bound all functions and required derivatives. Bound a polynomial test by the sum of its absolute monomial bounds, and an integral or vector evaluation by the uniform bound on its argument. Propagate differences starting with unit error on replaced entries and zero on all others, adding errors for sums and using \(M_f E_g+M_g E_f\) for products. The same rule applies outside integrals. This gives the stated error uniformly on true witnesses, since (AR4) gives the needed vector norm. Use exact basic box and neighboring approximation constraints for the finite unknowns through level \(R\). All moment coordinates referenced at any included level are shared by all its tests. There are finitely many of them even if the approximating degrees in (AR6) are large.
5. The unknowns at all levels lie in a countable product of compact boxes. The finite tests are nested by retention of the preceding constraints. Thus witnesses for every \(R\) give a simultaneous solution by diagonal compactness. The exact moment tests and (AR4) hold in that solution. The approximants converge in the stated norms. For a fixed expression \(C_e\) is fixed, so the error tends to zero and all exact conditions follow, including the inequalities (AR6) for each fixed approximation order. Conversely an actual model furnishes one \(q\), a sequence \(D\) and witnesses passing all the tests. This proves (AR1).

The dimension claim follows since a Riemannian product with a flat circle preserves all the words of lifted marks. The law is mixing by the positive gap of the first nonzero Laplace energy. ED therefore applies without extra hypotheses. This proves AR. \(\square\)
