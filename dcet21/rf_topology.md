# Phase rank bounds topology over all coefficient fields

## 1. A restriction beyond virtual abelianness

Let \(M_0\) be a closed connected smooth Riemannian manifold of dimension \(d\ge2\) satisfying the frequency hypothesis of [RC](rf.md). Let \(b\) be the rank of a free abelian subgroup of finite index in its fundamental group. A connected finite cover is diffeomorphic to \(\mathbb T^b\times N\) with \(N\) closed simply connected by RC. Hence the universal cover has finite homotopy type. Let \(s\) be the largest generic phase rank on a regular component of the unit tangent bundle, as in [DG2–3](../dcet2/audit_geodesic.md). Put \(c\) equal to the largest dimension of the images of the unit-speed frequency map over all these components.

For a finite simply connected complex \(N\), use the index
\[
    \gamma(\Omega N)=\limsup_{K\to\infty}
          \frac{\log\big(\sum_{j=0}^{K} g(H_j(\Omega N;\mathbb Z))\big)}
               {\log K},
\]
where \(g\) means the minimum number of abelian-group generators. For coefficients in a field use vector-space dimension. We take \(\gamma=0\) for the based loop space of a point.

**Theorem RT.** One has
\[
           b+\gamma(\Omega N)\ \le\ 1+c\ \le\ s\ \le\ d .          \tag{RT1}
\]
In particular \(N\) is rationally elliptic. Each of its loop homology algebras over the prime fields has polynomial growth of integer exponent at most \(s-b\). The same holds over extensions of those fields. More precisely
\[
     \sum_{j\ge1}\dim_{\mathbb Q}(\pi_{2j+1}(N)\otimes\mathbb Q)
       =\gamma(\Omega N;\mathbb Q)
       \le \gamma(\Omega N)\le
                  \min\{s-b,\lfloor(d-b)/2\rfloor\}.             \tag{RT2}
\]
For \(b<d\), necessarily \(s\ge b+1\). If \(s=b+1\) then \(N\) has the integral cohomology ring of a compact rank-one symmetric space. These conclusions hold for all high-time-rank spectral applications of IA as in RC. The cover and \(N\) here refer to the fully reached base, or to the common further cover in the immersive application.

## 2. The upper estimate on the transported fiber

The geodesic flow on the unit cotangent bundle, identified metrically with the unit tangent bundle, will be denoted by \(G^t\). We prove for one fixed \(x\) that
\[
               \operatorname{vol}_{d-1}(G^t S_x M_0)
                                   \le C_x(1+|t|)^c.              \tag{RT3}
\]
Use any smooth auxiliary metric on the unit bundle, with constants chosen by compactness. Choose \(x\) with the global maximal detecting scalar determinant of DG nonzero at some direction over \(x\). On the unit sphere at that origin the determinant is polynomial in the velocity coordinates, nonzero off a measure-zero subset. The omitted part of the fiber therefore has zero transported measure for each fixed \(t\). There are finitely many regular semialgebraic pieces in the remaining directions by the Nash structure of DG. The ordered frequencies \(\omega_j(v)\) and the amplitudes \(A_j(v)\) of the position in the given embedding are smooth semialgebraic there. The amplitudes \(B_j(v)=i\omega_j(v)A_j(v)\) give the velocity embedding.

In real and imaginary coordinates use the bounded semialgebraic map of a given open piece
\[
           \mathcal E(v)=\big(v,\ (A_j(v),B_j(v),u_j(v))_j\big),
           \qquad u_j=\omega_j(1+\omega_j^2)^{-1/2}.
\]
Its graph, with \(v\) included in the image, has finite \((d-1)\)-volume. Indeed it is bounded semialgebraic of dimension \(d-1\), so the first-derivative case of the [Yomdin–Gromov parametrization lemma, Theorem 1](https://arxiv.org/pdf/2009.02082#page=1) covers it by finitely many Lipschitz images of bounded cubes of dimension at most \(d-1\). This avoids any bound on a derivative of the frequency labels near a collision.

In the coordinates of this image, the velocity embedding after time \(t\) is a sum of terms
\[
                     (A_j,B_j)e^{it\omega_j(u_j)} .
\]
The coefficient of \(t\) in its differentiated expression, retaining the exponential factors at their actual values, has norm bounded uniformly. In fact \(d\omega_j/du_j=(1+\omega_j^2)^{3/2}\) and \((1+\omega_j^2)^{3/2}(|A_j|+|B_j|)\) is bounded by Fourier means of derivatives through order four on the compact unit bundle. This coefficient has rank at most \(c\) on the tangent to the image of \(\mathcal E\), since it factors through \(d u\) and the rank of the frequency map is at most its semialgebraic image dimension. The part differentiating only \(A_j,B_j\) has uniformly bounded norm. Multilinearity of the exterior power of degree \(d-1\) therefore bounds the transported volume element by \(C(1+|t|)^c\) times the volume element of that bounded image. The velocity embedding is a smooth embedding of a compact manifold, so its ambient measure and the chosen intrinsic measure are uniformly comparable. This proves (RT3).


## 3. Lower bound and coefficient fields

Apply [Frauenfelder, Labrousse and Schlenk, Theorem 4.1, p. 16](https://arxiv.org/pdf/1307.7290#page=16) to the geodesic Reeb flow on the unit cotangent bundle. Their finite-type hypothesis holds by the finite cover in RC. The lower bound for the slow volume growth of the individual fiber is \(\gamma(\pi_1 M_0)+\gamma(\Omega_0 M_0)-1\), with \(\Omega_0\) the based contractible component. A finite-index \(\mathbb Z^b\) subgroup gives growth exponent \(b\), and the contractible component lifts to the based loop space of the universal cover, homotopy equivalent to \(\Omega N\). Combining with (RT3) gives the first inequality in (RT1). The bound \(c\le s-1\) is DG3, from invariance of the contact form on the unit shell. Isotropy gives \(s\le d\).

Now use [Frauenfelder, Labrousse and Schlenk, Lemma 2.4 and Proposition 2.5, pp. 10–13](https://arxiv.org/pdf/1307.7290#page=10) on \(N\) itself when it has positive dimension. Their result and proof show that the integral generator-count exponent agrees with the supremum over prime fields including \(\mathbb Q\), that the individual field exponents are integers, and that finite growth implies finite total rational homotopy and (RT2). In positive characteristic the loop homology has polynomial growth with rational Hilbert series by the finite-depth argument on their p. 12. If \(b<d\), the slow homological growth of the simply connected closed positive-dimensional \(N\) is at least one. Equality forces the integral cohomology ring asserted in the theorem by their Proposition 2.5(iii). As a closed simply connected manifold \(N\) itself is the covering in that application. \(\square\)

## 4. Dimension four

If \(d=4\) and the fundamental group is finite, pass to the closed simply connected four-dimensional cover \(N\). Its second Betti number satisfies \(b_2\le2\). One quick proof uses the odd rational homotopy bound in (RT2). In a rational minimal model, \(b_2\) closed generators of degree two give \(b_2(b_2+1)/2\) linearly independent degree-four monomials before imposing differentials. At most one independent class can remain in the cohomology of the oriented four-manifold. Each boundary in degree four arises from degree three, where there are no decomposables, so
\[
                \dim(\pi_3(N)\otimes\mathbb Q)
                          \ge b_2(b_2+1)/2-1 .
\]
Here we use the standard identification of generators of the simply connected minimal model with rational homotopy duals. Comparison with the bound of two excludes \(b_2\ge3\). In the case \(b_2=2\) it also forces \(s\ge2\). For \(b>0\) the smooth finite-cover list is given in RC. The restrictions do not assert that every metric on any of these manifolds has finite-frequency geodesics.
