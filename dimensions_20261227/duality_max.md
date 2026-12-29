# Euclidean realization one dimension above the label dimension

27 December 2026. This is a proof for a single countably infinite system at fixed positive spacing. The key construction is a hierarchy of merging cells. Two spatial coordinates encode the scale and radial position of a moving cell. The remaining coordinates distinguish labels at the same radius. A local redistribution at radius one gives the exact conditional masses needed for multiplication.

## 1. Statement

Let \(Y\) be a positive-dimensional closed connected Riemannian manifold with probability volume. Use a real orthonormal Laplace eigenbasis \(1,\phi_i\), \(i\in I\), where \(\lambda_i>0\) are the nonconstant energies. Fix a finite cutoff \(\Lambda\ge0\) and put \(O=\{i:\lambda_i\le\Lambda\}\). Write \(T_{pij}=\int \phi_p\phi_i\phi_j\).

Suppose there is a map \(\nu:I\longrightarrow \mathbb N_0^r\), \(r\ge1\), with fibers of cardinality at most \(b<\infty\), and an integer \(l\ge1\) such that
\[
  p\in O,\quad i,j\in I,\quad T_{pij}\ne0
          \quad\Longrightarrow\quad
                    \|\nu(i)-\nu(j)\|_\infty\le l.                 \tag{1}
\]
Only the products by the finitely many observed eigenfunctions are constrained. The label dimension \(r\) need not be the manifold dimension.

**Theorem D.** Under (1), fix any \(a>0\), any integer \(n\ge r+1\), and any \(0<\tau_0\le \tau_1<\infty\). There are positive probability masses on the **entire lattice** \(a\mathbb Z^n\), commuting reversible positive semidefinite stochastic matrices \(P_\tau\) for \(\tau_0\le\tau\le\tau_1\), and a real unital isometry \(U\) of \(L^2(Y)\) into the stationary space, such that
\[
 \begin{split}
  P_\tau U&=U K_\tau,\qquad K_\tau=e^{-\tau\Delta_Y},\\
  P_\tau M_{U\phi_p}U&=U K_\tau M_{\phi_p}\qquad(p\in O).
 \end{split}                                                        \tag{2}
\]
All matrices have the same support, containing the lattice nearest-neighbor edges and contained in a single finite Euclidean jump bound. The entire spectral subspace of \(P_\tau\) on \([e^{-\tau\Lambda},1]\) is the image of the stated cutoff. This also holds for every smaller complete cutoff. All stationary words with one band factor per instant and strictly positive integer gaps agree exactly, including mixed words using steps from the interval. It suffices to take \(\tau_0=\tau_1\) for a single specified heat step.

Two applications explain the dimension claim.

* Every flat \(d\)-torus, every closed flat \(d\)-manifold and every round \(d\)-sphere admit this construction with \(r=d\), as do round real projective spaces, complex projective spaces with their Hopf quotient metric, the more general torus quotients of Section 7.4, and products of these examples with total dimension \(d\).
* For a flat torus whose observed band contains the real and imaginary parts of a lattice basis of characters, the spatial condition **\(n\ge d+1\) is necessary and sufficient** for existence on an \(a\)-separated Euclidean subset with bounded jumps. Necessity uses the separate Fourier obstruction C6, recalled in Section 8. In particular, for the first square four-torus band the least possible Euclidean dimension is **five**. The same lower bound applies to any larger band containing those phases.

This is an existence and obstruction result for the declared observation protocol. The matrices are inhomogeneous. No uniform positive lower bound on their nonzero entries is asserted. The isometry is neither onto the full atomic space nor a homomorphism of all pointwise products. A continuum is used to prove existence of a law, with no prescribed site-to-manifold identification in the equivalence test. The critical exponent here concerns an integer Euclidean embedding dimension, not a fractional volume exponent.

## 2. A spatial hierarchy with bounded local multiplicities

Take \(n\ge r+1\). The auxiliary lattice of head locations is \(X=\mathbb Z^n\). Its sites are given the product probability
\[
   \mu(x)=\prod_{j=1}^{n}\frac{1-\rho}{1+\rho}\rho^{|x_j|},
                    \qquad \rho=1/16.
\]
An auxiliary cluster has a **type** \(u\in\mathbb N_0^r\) and a **location** in \(X\). Let \(t=\|u\|_\infty\). At \(t=0\) each \(x\in X\) has one head, of type \(0\), at location \(x\). At \(t=1\), start with one cluster at \(x\) for each such type, based on \(x\). One of these types will be split and moved by at most one step in Section 3.

For \(t\ge2\) there is a unique power \(q=2^k\), \(k\ge0\), with \(2q\le t<4q\). Put \(s=t-2q\). Partition \(X\) into integer cells
\[
 C=C(q,h)=\prod_{j=1}^n [2qh_j,2q(h_j+1))\cap\mathbb Z^n,
                         \qquad h\in\mathbb Z^n,
\]
where the notation means the integer points in the product. The center is \(c_j=(2h_j+1)q\). The parent cell at \(2q\) has center \(c_j+\sigma_j q\), with \(\sigma_j=1\) for \(h_j\) even and \(-1\) for \(h_j\) odd. At type \(u\) take one cluster per cell \(C\). Define
\[
  v(u)=(0,0,u_1-u_r,\ldots,u_{r-1}-u_r,0,\ldots,0)\in\mathbb Z^n,
\]
with no differences when \(r=1\). Its location is
\[
 \begin{split}
  F_u(C)_2 &= c_2+\sigma_2\max(s-q,0),\\
  F_u(C)_j &= c_j+\sigma_j\min(s,q)+v(u)_j\qquad(j\ne2).
 \end{split}                                                       \tag{3}
\]
Write \(F_u(x)\) for the location corresponding to the cell containing \(x\). For \(t\le1\) set \(F_u(x)=x\) before the split.

**Lemma D1.** The following bounds hold uniformly.

1. \(\|F_u(x)-x\|_\infty\le2t\) for \(t\ge2\). At fixed \(x\), \(\|F_u(x)-F_{u'}(x)\|_\infty\le3\) whenever \(\|u-u'\|_\infty\le1\).
2. Only a bounded number of clusters of all types together occur at each location.
3. For any nonempty face of a closed unit grid cube of types, including a vertex or the full cube, take its distinct vertices \(A\). For each coarsest cell among their partitions of \(X\), group all clusters of types in \(A\) based in that cell, retaining every finer cell separately. For \(t\le1\) the partition is into singletons. These groups have uniformly bounded cardinality and location diameter at most five in the sup metric. The multiplicity, group cardinality and group diameter bounds continue to hold after the split in Section 3. The bound three in part 1 is for the unsplit map. For arbitrary individual split pieces use four, since the moved singleton travels at most one additional step and two split pieces at a common base are at most two steps apart.

**Proof.** Each center is within \(q\) of its cell points in sup norm, the path displacement has norm at most \(q\), and \(\|v(u)\|_\infty\le t\). This proves the first displacement estimate. Remove the offset \(v\) temporarily. Increasing \(t\) by one changes the moving center by at most one in every coordinate. At the last step of a scale it reaches exactly the parent center, the starting point of the next scale. At \(t=2\) the center is within one step of every cell point. The offsets change by at most two between neighboring types. This proves the other estimate, also across \(t=1,2\).

For the multiplicity bound fix a location \(y\). In the first part of the path, \(0\le s<q\), \(y_2\) is an odd multiple of \(q\). In the second part, \(q\le s<2q\), \(y_1\) is an odd multiple of \(2q\). Thus there is at most one candidate scale per part, found by the largest power of two dividing the indicated nonzero integer. A zero coordinate admits no candidate in its part. At a fixed candidate scale, \(\|y-c\|_\infty\le q+t<5q\), so at most \(6^n\) possible cells need be considered. For each such cell the first coordinate in the first part, or the second coordinate in the second part, determines \(s\). The remaining coordinates determine \(v(u)\). At fixed \(t\) the differences \(u_j-u_r\), \(1\le j<r\), determine \(u_r\) by subtracting their maximum together with zero from \(t\). Hence they determine \(u\) uniquely. This bounds all high-type multiplicities by \(2\cdot6^n\).

The partitions for the vertices of a face are nested. Their side lengths have ratio at most two, since \(t\) changes by at most one. Thus at most \(2^n\) fine cells occur for each type inside the coarsest cell. For any cluster in the group, take \(x\) in its fine cell. Compare its location to the location of a type with the coarsest partition at this same \(x\), which is constant throughout the coarsest cell. This gives a radius-three bound initially. To check the diameter bound after the split, first remove the offsets. The moving centers either coincide, lie one step apart, or are two final child positions within one step of the same parent, so their mutual distance is at most two. This also holds between singleton cells and the first merging cells. Offsets differ by at most two. At the singleton-to-merge boundary the moved singletons have offset zero and are within two steps of the parent center, so two moved singletons are within four and one is within four of a merged position. In the all-singleton case any displacements are at most one. The split has at most \(3^n\) pieces per original cluster and moves each by at most one. Both local bounds on cardinality remain finite. \(\square\)

## 3. Exactly balanced groups at the heads

Give type \(u\) total mass
\[
               p_u=Z^{-1}\delta^{\|u\|_\infty},\qquad
               Z=\sum_{t\ge0}a_t\delta^t,\qquad
               a_t=(t+1)^r-t^r .
\]
Here \(a_0=1\), and \(\delta\in(0,1)\) is chosen small enough below. A cluster based on a cell \(C\) has mass \(p_u\mu(C)\), also for singleton cells. The required balance is that at every location \(y\) the sum of the masses of all clusters there be **exactly \(\mu(y)\)**. Consequently the conditional head mass is always \(p_0\). The high types do not have to be distributed individually in these proportions.

**Lemma D2.** The balance is achieved by splitting only the type \(u_*=(1,0,\ldots,0)\) at each \(x\) into at most \(3^n\) clusters, retaining their base \(x\) and moving their locations by at most one in sup norm. Their total mass at base \(x\) remains \(p_{u_*}\mu(x)\).

**Proof.** Divide masses temporarily by \(p_0\). For each \(t\ge2\), each type \(u\) on that shell and each \(x\), route \(\delta^t\mu(x)\) along any coordinatewise monotone nearest-neighbor path **from \(F_u(x)\) back to \(x\)**. Such a path lies in the box of sup radius \(2t\) about \(x\) by D1. Count the mass on every directed edge of the path. Since the path visits each site at most once, the total outgoing flow at \(y\) from all these paths is bounded by
\[
         \mu(y)\sum_{t\ge2} a_t\delta^t(4t+1)^n\rho^{-2nt}.
                                                                    \tag{4}
\]
Indeed only the indicated box of starting bases \(x\) is possible, and \(\mu(x)\le \rho^{-2nt}\mu(y)\) there. Choose \(\delta>0\) so (4) is at most \(\delta\mu(y)/2\). This is possible since the scalar series is \(O(\delta^2)\) near zero. The incoming flows converge by the same bound.

At each base \(y\), split the available mass \(\delta\mu(y)\) of \(u_*\) according to the outgoing flows, sending the specified mass to each neighbor and leaving the rest in place. Use positive pieces only. Net inflow minus outflow of all the paths is exactly the deficit of the high types relative to their distribution at the bases, because the interior vertices of every path cancel. More explicitly it is
\[
       \sum_{t\ge2}\sum_{\|u\|_\infty=t}
           \delta^t\big(\mu(y)-(F_u)_*\mu(y)\big).
\]
Adding this change to the former location masses gives \(Z\mu(y)\), as required after rescaling by \(p_0\). No mass has moved more than one step in the split. The long paths define the numerical weights only. \(\square\)

Denote the resulting cluster set by \(\mathcal C\), its probability by \(\pi\), and the location of \(z\in\mathcal C\) by \(y(z)\). Let \(E_*\) average conditionally over clusters at each location. Each such group has a head with conditional mass \(p_0\), and all nonheads together have conditional mass \(1-p_0\).

For each unit face with vertex set \(A\) as in D1, let \(E_A\) average on each group described there, and act by zero off those types. A split singleton remains grouped by its base, with all its pieces included. For any coarsest cell \(C\), the total mass of type \(u\in A\) in its group is exactly \(p_u\mu(C)\) by additivity across finer cells. Thus the conditional type proportions are
\[
                        p_u/p_A,\qquad p_A=\sum_{v\in A}p_v.        \tag{5}
\]
All these averages are self-adjoint positive semidefinite contractions on \(L^2(\pi)\), being orthogonal projections.

## 4. A positive local motion with a gap and common entrywise bounds

On one coordinate of \(X\), move from each nonzero integer to its parent one step toward zero with probability \(p=2/5\). Move to each child with probability \(p\rho\), and stay with the remaining probability. The origin has two children and no parent. Detailed balance holds for the geometric coordinate measure. Write \(Vg(x)=g(\operatorname{parent}(x))\) off zero and \(Vg(0)=0\). Then \(\|V\|\le\sqrt{2\rho}\) by summing over children, and the matrix of the rule is
\[
       H_1=I-p(I-V)^*(I-V)+p\Pi_0
\]
where \(\Pi_0\) projects onto the coordinate at zero. It follows that \(H_1\ge [1-p(1+\sqrt{2\rho})^2]I>0\). Its norm off constants is at most
\(\theta_0=1-p(1-\sqrt{2\rho})^2<1\). Indeed this Rayleigh bound holds on functions vanishing at zero. If it failed on any vector perpendicular to constants, the plane spanned by that vector and the constant would violate the bound even on some nonzero function vanishing at zero.

Take \(H_X=H_1^{\otimes n}\). The orthogonal splitting of each coordinate into constants and their complement gives the same bound \(\theta_0\) off constants. Let \(J:L^2(\mu)\longrightarrow L^2(\pi)\) lift functions of the location \(y(z)\). By D2 it is an isometry and \(JJ^*=E_*\). The operator \(JH_XJ^*\) is a reversible positive semidefinite stochastic matrix of norm at most \(\theta_0\) off constants. Its entries are positive for every pair of clusters whose locations have sup distance at most one.

Each type belongs to at most \(3^r\) distinct unit faces, counting the singleton face. In each coordinate one may take the singleton, the interval on its left or that on its right. Let \(m(u)\) be the actual number of such faces containing \(u\). The matrix
\[
       E=3^{-r}\sum_A E_A + \operatorname{diag}(1-3^{-r}m(u))
\]
is stochastic, reversible and positive semidefinite. The sum is locally finite. Positivity follows also by summing the nonnegative quadratic forms, whose total is bounded by \(3^r\) times the squared norm since every type occurs at most this many times.

Put
\[
  D=\tfrac14(I+E_*+E+JH_XJ^*),\qquad
  \theta=(3+\theta_0)/4,\qquad B=D^N
\]
where \(N\ge1\) is chosen so \(\theta^N<e^{-\tau_1\Lambda}\). Then \(D\) has norm at most \(\theta\) off constants. The location displacement in a transition of \(B\) is at most \(5N\) in sup norm by D1. Its support contains all pairs at location distance at most one. Using the identity term in \(D\) at the other \(N-1\) steps gives the **entrywise** estimates
\[
      B\ge 4^{-N}I,\qquad B\ge4^{-N}E_*,
                 \qquad B\ge4^{-N}3^{-r}E_A\quad\text{for every }A.
                                                                    \tag{6}
\]

## 5. Transporting the multiplication coefficients

We give the full analytic part for clarity. It adapts the conditional moment construction for bounded changes of eigenfunction labels to the common spatial hierarchy above.

Write \(M_i=\|\phi_i\|_\infty\ge1\), \(b_i(\tau)=e^{-\tau\lambda_i}\), and let \(c_*>0\) be the minimum of the heat density on \([\tau_0,\tau_1]\times Y\times Y\), against probability volume. Positivity and continuity of the heat kernel on a compact connected manifold give this bound. Also
\[
             \sum_{i\in I} b_i(\tau_0)M_i^2<\infty .                 \tag{7}
\]
Indeed the diagonal of the heat kernel at \(\tau_0/2\) uniformly bounds \(e^{-\tau_0\lambda_i/2}M_i^2\) for every \(i\). The remaining factors are summable by the heat trace. In particular the eigenfunction expansions here converge absolutely and uniformly.

Set
\[
 C_N=4^N\max\{p_0^{-1},(1-p_0)^{-1},3^r2^r/\delta\},
                       \qquad h_i=\|\nu(i)\|_\infty .
\]
In this order, choose an integer \(H\ge 2l\), a real \(0<\epsilon\le1/8\) and an integer \(T>2l\) so that
\[
\begin{split}
  &h_p\le H-l\quad(p\in O),\qquad
    (1+4C_N)\sum_{h_i>H} b_i(\tau_0)M_i^2<c_*/4,\\
  &12\epsilon\sum_i b_i(\tau_0)M_i^2<c_*/4,\\
  &c=\frac{(1+\epsilon^2)^{3/2}-1}{3\epsilon^2},\qquad
     \kappa=\frac{(1-c)^{3/2}\epsilon^3}{(1+\epsilon^2)^{3/2}},\\
  &b(2l+1)^r\left(1+\sum_{p\in O}M_p\right)
       \big[\sec(\pi l/(2T))^r-1\big]\le\kappa/2 .
\end{split}                                                        \tag{8}
\]
Equation (7) and \(1/2\le c<1\) make all choices possible. The constants controlling \(B\) are already fixed before \(H,\epsilon,T\) are chosen.

### Profiles on the types

In \(\ell^2(\mathbb N_0^r)\) of the type indices, write \(e_u\) for the standard unit vector and put
\[
  w_*=(\sqrt{p_u})_u,\qquad
  f_*=(w_*-\sqrt{p_0}e_0)/\sqrt{1-p_0},\qquad
  \gamma=\arccos\sqrt{p_0},\quad h_*=H+l,\quad M=h_*+T+l .
\]
For a scalar \(x\ge0\), put \(j=\lfloor x\rfloor\) and define the unit vector in \(\ell^2(\mathbb N_0)\)
\[
  \sigma(x)=\cos(\pi(x-j)/2)e_j+\sin(\pi(x-j)/2)e_{j+1}.
\]
The nonnegative unit vector \(w_i\) of a label is defined by
\[
 \begin{array}{ll}
 h_i\le h_*:
   &w_i=w_*,\\
 h_*<h_i<h_*+T:
   &w_i=\cos(\gamma_i)e_0+\sin(\gamma_i)f_*,
      \quad\gamma_i=\gamma(1-(h_i-h_*)/T),\\
 h_*+T\le h_i\le M:
   &w_i=e_0,\\
 h_i>M:
   &w_i=\displaystyle\bigotimes_{j=1}^r
                   \sigma\!\left((\nu(i)_j-M)_+/T\right).
 \end{array}                                                        \tag{9}
\]
For \(\|\nu(i)-\nu(j)\|_\infty\le l\) define
\[
       \omega_{ij}=\langle w_i,w_j\rangle^{-1},
       \qquad 1\le\omega_{ij}\le \sec(\pi l/(2T))^r .              \tag{10}
\]
To verify the bound, the first rotation has spherical length at most \(\pi/(2T)\) per unit of \(h\). On a single tensor coordinate \(\sigma\) has spherical path length \(\pi/2\) per unit of its argument, also for an interval crossing an integer. Take the product of the \(r\) lower bounds for the inner products. The interval of length \(l\) at \(e_0\) prevents neighboring labels from being in both nontrivial stages, and \(e_0\) is the tensor product at arguments zero.

At a cluster \(z\) of type \(u\) let
\[
                \alpha_i(z)=w_i(u)/\sqrt{p_u}.
\]
This function has unit norm in \(L^2(\pi)\). Say the index is active there when \(\alpha_i(z)>0\). There is a uniform finite bound on the active count. The indices with \(h_i\le M\) contribute at most \(b(M+1)^r\). For the remaining indices, if \(u_j=0\) then \(\nu(i)_j<M+T\), and if \(u_j>0\) then \(|\nu(i)_j-M-Tu_j|<T\). Thus at most
\[
                   D_*=b[(M+1)^r+(M+2T+2)^r]
\]
indices are active at any cluster. In particular all \(p\in O\) are active everywhere, with \(\alpha_p=1\).

Define a matrix \(W_i\) on the clusters, extended by zero off the active types, by
\[
 W_i=\begin{cases}
        B,&h_i\le H,\\
        M_{\alpha_i}E_*M_{\alpha_i},&H<h_i<h_*+T,\\
        p_A M_{\alpha_i}E_A M_{\alpha_i},
                & h_i\ge h_*+T,\quad A=\operatorname{supp} w_i.
      \end{cases}                                                    \tag{11}
\]
The last support is the vertex set of a unit face, including a singleton when appropriate. In the middle case \(\alpha_i\) is constant on heads and separately on nonheads. Its conditional mean square under \(E_*\) is one by D2. In the last case the conditional mean square on each group is \(1/p_A\) by (5). The last two operators are orthogonal projections, and their entries are nonnegative. In the last case \(p_A/\min_{u\in A}p_u\le2^r/\delta\) since the radii on a face differ by at most one. The middle case has \(\max\alpha_i^2\le\max\{p_0^{-1},(1-p_0)^{-1}\}\). By (6), for all indices,
\[
                  0\le W_i\le C_N B \quad\text{entrywise},
                  \qquad W_i\alpha_i=\alpha_i .                    \tag{12}
\]

The transfer identity is
\[
     W_j\alpha_i=\omega_{ij}^{-1}\alpha_j
                \qquad(\|\nu(i)-\nu(j)\|_\infty\le l).             \tag{13}
\]
For \(h_j\le H\) the incoming profile is the constant one as \(h_i\le H+l\). In the middle case of (11) the incoming profile is also constant separately on heads and nonheads, including the possibility \(w_i=e_0\). The conditional average of \(\alpha_j\alpha_i\) is their type inner product \(\langle w_j,w_i\rangle\). In the last case the average equals \(\langle w_j,w_i\rangle/p_A\), because \(w_j\) vanishes off \(A\) and the type proportions are (5). This proves (13) in every case.

### Finite conditional probability spaces

At each cluster construct real orthonormal variables \(1,A_i\) for its active indices. First choose a finite positive cubature reproducing all products through degree four of the active \(\phi_i\). The expectation of the finite vector of products lies in the compact convex hull of its values on \(Y\), so at most \(1+D_*+D_*^2+D_*^3+D_*^4\) atoms suffice by affine dependence elimination. Denote a random node by \(y\). The nodes may depend on the cluster and do not define its observed values.

Independently of \(y\), take independent symmetric signs \(Z,\xi_p\) for \(p\in O\) and \(\sigma_i\) for the other active indices, with a single common \(Z\). Set \(V_p=\xi_p\). On the active unobserved indices let
\[
 F_{ij}=\sum_{p\in O:\,T_{pij}\ne0}
            \frac{(\omega_{ij}-1)T_{pij}}{\kappa}\xi_p,\qquad
     (V_i)_{i\notin O}=(I+F)^{1/2}(\sigma_i)_{i\notin O}.
\]
The matrix \(F\) is symmetric with zero diagonal. Its maximum absolute row sum is at most \(1/2\) by (1), (8), (10) and \(|T_{pij}|\le M_p\). The positive square root exists and has absolute row-sum norm at most two by the convergent binomial series. Thus \(|V_i|\le2\). Conditional on the \(\xi_p\), the unobserved variables are centered with covariance \(I+F\). All \(V_i\) are centered with unconditional covariance the identity. For \(p\in O\),
\[
 \mathbb E(V_p V_i V_j)=
     (\omega_{ij}-1)T_{pij}/\kappa \quad\text{when }T_{pij}\ne0,
\]
and the expectation vanishes when \(T_{pij}=0\). If \(i\) or \(j\) is observed, the expectation is zero by conditional centering or sign symmetry. In this case a nonzero triple forces \(h_i,h_j\le H\) by (1) and (8), giving \(\omega_{ij}=1\).

Put
\[
      A_i=\frac{(1+\epsilon\sqrt c\, Z)\phi_i(y)
                         +\epsilon\sqrt{1-c}\, V_i}
                         {\sqrt{1+\epsilon^2}} .                   \tag{14}
\]
The conditional mean and covariance of the \(A_i\) over a cluster are zero and the identity, respectively. By the cubature and independence,
\[
 \mathbb E(A_p A_i A_j)
    =\frac{1+3c\epsilon^2}{(1+\epsilon^2)^{3/2}}T_{pij}
       +\kappa\mathbb E(V_p V_i V_j)
    =\begin{cases}
       \omega_{ij}T_{pij},&T_{pij}\ne0,\\
       0,&T_{pij}=0 .
     \end{cases}                                                    \tag{15}
\]
The terms involving a single \(V\) vanish by centering. Those involving two \(V\)'s vanish by the zero mean of the remaining \(\phi\). The formula includes repeated indices. The pointwise bounds
\[
            |A_i-\phi_i(y)|\le4\epsilon M_i,\qquad |A_i|\le2M_i    \tag{16}
\]
follow from (14). All conditional probability spaces have uniformly bounded size, at most \(2^{D_*+1}(1+D_*+D_*^2+D_*^3+D_*^4)\).

## 6. One complete lattice and proof of exact equivalence

An atomic site consists initially of a cluster and a conditional outcome, with mass the cluster mass times the conditional probability. By D1 and the finite bound after (16), the number of sites at each location \(y\in X\) is bounded above by one finite constant. Each location has a head. Choose a single integer \(m\) such that \(m^n\) exceeds twice this constant. Duplicate conditional atoms at a given location, splitting their positive masses, keeping every original atom at least twice, and counting up to precisely \(m^n\) atoms there. This preserves all conditional identities. Assign these atoms bijectively to the block
\[
             a\big(my+\{0,\ldots,m-1\}^n\big).
\]
These blocks partition the entire lattice. Duplication guarantees infinitely many orthogonal directions killed by every conditional coefficient used below.

For a function \(G\) of the sites let \(G_0=\mathbb E(G\mid z)\) and \(G_i=\mathbb E(A_i G\mid z)\) at clusters \(z\) where the index is active. Extend the coefficients and the \(A_i\) by zero elsewhere. Set
\[
 \begin{split}
          P_\tau G&=B G_0+\sum_i b_i(\tau) A_i W_i G_i,\\
              U1&=1,\qquad U\phi_i=\alpha_i A_i .
 \end{split}                                                        \tag{17}
\]
Conditional orthogonality and \(\|\alpha_i\|_2=1\) prove that \(U\) is an isometry. Orthogonally the operator is \(B\) on conditional means, \(b_i(\tau)W_i\) on the respective active coefficient spaces and zero on the unused directions. Thus it is self-adjoint, positive semidefinite, fixes constants, commutes with the other \(P_{\tau'}\), and \(P_\tau U=UK_\tau\) by (12).

To see the entry signs, divide the entry from a site of cluster \(z\) to one of \(z'\) by the positive conditional mass of the destination. If \(B(z,z')=0\) the result is zero by (12). Otherwise divide further by \(B(z,z')\). The contribution of the mean and \(h_i\le H\) differs from the corresponding truncated continuum heat expansion at the two cubature nodes by at most \(12\epsilon\sum_i b_i(\tau_0)M_i^2\) by (16) and \(W_i=B\) there. The omitted continuum tail and the actual high terms together have absolute value at most
\[
                     (1+4C_N)\sum_{h_i>H} b_i(\tau_0)M_i^2 .
\]
This also applies to terms absent at either site. By (8) the quotient is greater than \(c_*/2\). Thus every matrix is stochastic with positive entries on precisely the same cluster pairs as \(B\), including all conditional pairs there. Reversibility follows from self-adjointness. The allowed support contains every pair of nearest lattice neighbors. The jump length is at most
\[
                         a\sqrt n\,m(5N+1) .                         \tag{18}
\]
In particular the unweighted support graph has uniform ball growth bounded above and below by positive constants times \((1+k)^n\), with constants allowed to depend on all fixed parameters.

For \(p\in O\), \(U\phi_p=A_p\). Multiplying \(U\phi_i\) by \(A_p\), the conditional coefficient in output \(j\) for a nonzero triple is \(\alpha_i\omega_{ij}T_{pij}\) on the active output set, including zero where the input is absent. The operator \(W_j\) ignores values off the output set and exactly cancels \(\omega_{ij}\) by (13). For a zero triple the coefficient vanishes by (15). The conditional mean is \(\delta_{pi}\), since \(\alpha_p=1\). This proves the second identity of (2) on each nonconstant basis element. Its action on the constant follows from the first identity. The operators are bounded and hence the identities extend to \(L^2(Y)\).

On the mean space off constants and in each low channel \(h_i\le H\) perpendicular to the designated vector, the norm is bounded by \(\theta^N<e^{-\tau\Lambda}\). Every omitted \(\lambda_i>\Lambda\) gives a multiplier uniformly below that threshold at the given \(\tau\), by discreteness of the compact spectrum. All high channels have omitted energies because the observed labels satisfy (8). Thus no extra spectral vector occurs in the band. For any fixed \(i\) with \(h_i>H\), \(W_i\) has infinite rank by the infinitely many disjoint groups supporting its projection, so the matrices are noncompact. The atom duplications give infinite nullity.

Iterate (2) from the right end of any word. After each multiplication the first positive step gives exactly the transported continuum vector, and additional steps preserve the intertwining. At the left end use the isometry and \(U1=1\). This proves equality of all stated stationary tensors, including the mixed words. No identity on the full space of hidden variables for \(P_\tau P_{\tau'}\) at the summed time is needed.

The instantaneous fourth moment strictly fails for every nonconstant observed basis element. Write \(s^2=c\epsilon^2,\ h^2=(1-c)\epsilon^2,\ m_4=\int\phi_p^4\). Cubature through degree four and the independent signs in (14) give
\[
 \mathbb E (U\phi_p)^4=
   \frac{(1+6s^2+s^4)m_4+6h^2(1+s^2)+h^4}{(1+\epsilon^2)^2}
       >m_4 .
\]
Indeed the first numerator coefficient exceeds the denominator by
\((6c-2)\epsilon^2+(c^2-1)\epsilon^4>0\). Thus the construction does not silently identify pointwise products at coincident times. This completes the proof of Theorem D. \(\square\)

## 7. Recovering dimension-sized labels

### 7.1. All closed flat manifolds

By [Bieberbach's structure theorem, as stated in Goldman's *Geometric Structures on Manifolds*, §6.2.1](https://www.terpconnect.umd.edu/~wmg/gstom.pdf#page=158), a closed connected flat \(d\)-manifold is a quotient of a flat torus by a finite group of isometries. Use angular coordinates of a lattice basis. The affine actions permute Fourier modes by integral linear transformations of the frequencies, with unit phase factors. Let \(G\) be the finite group of those linear transformations together with \(-I\). The real invariant subspaces of Fourier modes for its different orbits are orthogonal, each supported at a single Laplace energy and having real dimension at most \(|G|\). Taking a real orthonormal basis in each such subspace exhausts the quotient eigenfunctions. A nonzero triple of basis elements forces representatives \(k_p,k_i,k_j\) from their three orbits with
\[
                             k_i-k_j=k_p ,
\]
by Fourier integration and the presence of \(-I\). For \(p\in O\), the possible \(k_p\) form a finite set.

The following elementary construction keeps the number of label coordinates equal to \(d\) even when \(G\) is not represented by signed permutations. Use the invariant convex polytope
\[
                 Q=\{x\in\mathbb R^d:\max_{g\in G}\|gx\|_\infty\le1\}.
\]
In every nonempty proper face \(F\) mark the centroid \(c_F\) of its vertices. Triangulate the boundary by flags of faces, equivalently by successively coning each triangulated face boundary from its marked point. Cone this triangulation from the origin to all of \(\mathbb R^d\). On a chamber corresponding to a maximal flag \(F_0\subset\cdots\subset F_{d-1}\), \(\dim F_j=j\), set
\[
       \Psi\!\left(\sum_{j=0}^{d-1} t_j c_{F_j}\right)
                      =(t_0,\ldots,t_{d-1}),\qquad t_j\ge0.         \tag{19}
\]
The marked points of a maximal flag are affinely independent in a facet whose hyperplane misses the origin, so (19) is invertible on each full chamber. These formulas agree on shared faces. The finite piecewise linear map is globally Lipschitz by subdividing a straight segment into its chamber pieces. It is \(G\)-invariant because the face dimensions and marked points are equivariant. Every inverse image of a unit cube in the target lies in a finite union of sets of uniformly bounded diameter, one per chamber. Hence there is a uniform bound on its lattice-point count.

Set \(\nu(i)=\lfloor\Psi(k_i)\rfloor\) componentwise, using any frequency of the orbit. This is well-defined, nonnegative and has bounded multiplicity. The relation on representatives and Lipschitz continuity give (1) with \(r=d\). In particular taking the quotient has not enlarged the Euclidean dimension needed in Theorem D.

### 7.2. Round spheres, real projective spaces and products

For \(S^1\) use the real sine and cosine basis indexed by the degree \(k_1\ge0\). On \(S^d\) use successive angular degrees \(0\le k_1\le\cdots\le k_d\), with the two real choices at \(k_1>0\). Here is a direct verification. From a homogeneous harmonic polynomial \(h(x)\) of degree \(k\) in \(j\) variables, construct for \(m\ge k\) its extension to \(j+1\) variables
\[
 h(x)\sum_{a=0}^{\lfloor(m-k)/2\rfloor}
     c_a z^{m-k-2a}|x|^{2a},\qquad c_0=1,\qquad
 c_{a+1}=-c_a\frac{(m-k-2a)(m-k-2a-1)}
                         {2(a+1)(2k+2a+j)} .
\]
It is harmonic by differentiating and using
\(\Delta_{\mathbb R^j}(|x|^{2a}h)=2a(2k+2a+j-2)|x|^{2a-2}h\) with the ordinary sum of second derivatives. On the unit sphere the extension separates into a scalar function of \(z\) and the original lower harmonic in \(x/|x|\). At each fixed \(m\) the extensions from orthogonal lower harmonics remain orthogonal, by the separated volume form. They exhaust the harmonic degree by summing the lower degree dimensions from \(0\) to \(m\), which yields
\(\binom{m+j}{j}-\binom{m+j-2}{j}\) with an out-of-range binomial zero. This dimension formula follows by splitting homogeneous polynomials into a harmonic part and \(|x|^2\) times the homogeneous polynomials two degrees lower. The displayed derivative formula proves the splitting inductively, since the Laplacian is invertible from that latter summand to the space two degrees lower in the harmonic decomposition. Polynomial density gives completeness, and the polar-coordinate Laplacian gives energy \(k_d(k_d+d-1)/R^2\) at radius \(R\).

For a nonzero triple the separated integral is nonzero at every successive angular level. On each lower sphere the product of harmonics of degrees \(a,b\) is a polynomial of degree at most \(a+b\), orthogonal to every higher degree. Applying this in both orders gives
\[
                     |k_j(i)-k_j(i')|\le k_j(p)
                  \qquad(1\le j\le d,\ T_{pii'}\ne0).
\]
This proves (1) with \(r=d\) and multiplicity at most two. Restrict to even top degrees for round real projective spaces. On finite products concatenate label tuples, using also a fixed label for the constant in each factor. A nonzero product triple factors into nonzero triples. When a factor has a constant input, the other two must agree by orthonormality, so the bound still holds with a finite enlargement of \(l\) to cover the observed factor indices. The dimensions add. \(\square\)

### 7.3. Flat tori with only some directions observed

On a flat torus suppose the subgroup of \(\mathbb Z^d\) generated by the full observed cutoff has rank \(s\ge1\). Only its reached real Fourier space is needed. Indeed that space is invariant under heat and multiplication by the observed functions, and every frequency of the subgroup is reached by products with positive heat steps. Identifying the subgroup with \(\mathbb Z^s\) by an integral basis gives the heat of an \(s\)-torus with the restricted positive definite quadratic form. Its complete cutoff is exactly the original observed band. Therefore \(n=s+1\) already suffices for this observation protocol. The lower bound in the next section works for any \(s\) linearly independent observed frequencies, whether they form a basis of the whole subgroup or not. Thus this threshold measures the **visible rank** in this family. The rank-zero protocol is the constant alone, with no such obstruction.

### 7.4. Complex projective spaces and torus quotients of products of odd spheres

Let \(X_0=\prod_{\alpha=1}^b S_{R_\alpha}^{2m_\alpha-1}\), with sphere coordinates in \(\mathbb C^{m_\alpha}\). A circle acts on each factor by common scalar phase. Every closed subgroup \(H\) of the resulting torus \(\mathbb T^b\) acts freely, since a scalar fixing a nonzero complex vector equals one. Give \(Y=X_0/H\) the Riemannian quotient metric and write \(q=\dim H\), \(d=\sum_\alpha(2m_\alpha-1)-q>0\). Then \(Y\) satisfies (1) of Theorem D with **\(r=d\)**, including disconnected \(H\). In particular \(\mathbb{CP}^{2}\) with its Hopf quotient metric, a real four-manifold, admits the exact construction on \(a\mathbb Z^5\) at every prescribed positive heat step and finite complete cutoff.

**Proof.** The reduction in label count requires keeping track of separate circle frequencies before quotienting. On \(S^{2m-1}\) first construct a complex eigenbasis indexed by signed coordinate frequencies \(k_j\in\mathbb Z\), \(1\le j\le m\), and intermediate harmonic degrees \(\ell_j\), \(2\le j\le m\), where
\[
          \ell_1=|k_1|,\qquad
          \ell_j=\ell_{j-1}+|k_j|+2a_j,\qquad a_j\in\mathbb N_0.
\]
Start on the first circle with \(e^{ik_1\theta_1}\). Given a harmonic \(h(x)\) of degree \(\ell=\ell_{j-1}\) in \(2j-2\) real variables, take \(g_k(z)=z^k\) for \(k\ge0\) and \(\bar z^{|k|}\) otherwise on the next complex coordinate, with \(k=k_j\). Extend to the harmonic polynomial
\[
 h(x)g_k(z)\sum_{t=0}^{a}c_t |x|^{2t}|z|^{2(a-t)},\qquad
 c_0=1,\qquad
 c_{t+1}=-\frac{(a-t)(|k|+a-t)}
                   {(t+1)(\ell+t+j-1)}c_t,\quad a=a_j.
\]
Indeed the two ordinary Laplacians give factors \(4(t+1)(\ell+t+j-1)\) and \(4(a-t)(|k|+a-t)\) on the terms that cancel. The sphere restriction separates into a scalar radial function, the lower harmonic of \(x/|x|\), and \(e^{ik\arg z}\). At a fixed total degree, different lower harmonics or different signed frequencies give orthogonality by the separated spherical measure. If both are fixed, the total degree determines \(a\). Completeness at each degree follows from the dimension generating function for harmonics in \(v\) real variables,
\[
                  H_v(s)=\frac{1-s^2}{(1-s)^v}.
\]
This is the homogeneous-polynomial dimension formula of Section 7.2. Indeed \(H_{2j-2}(s)H_2(s)/(1-s^2)=H_{2j}(s)\) counts all the extensions. Use conjugate-paired normalizations. A real basis is obtained by normalized real and imaginary parts for each two-element pair and the real basis element itself for the fixed ones.

On the product take the complex product basis before passing to the real one. Each basis element transforms by the character of \(\mathbb T^b\) with frequency
\[
                   \Big(\sum_j k_{\alpha,j}\Big)_{\alpha=1}^b .
\]
Keep precisely the characters trivial on \(H\), then pair conjugates. These give an eigenbasis of the quotient. To check this, the product of the unitary groups on the factors acts transitively on \(X_0\) and commutes with \(H\), so every quotient fiber has the same Riemannian volume. Pullback thus preserves probability integrals by fiber integration, and it preserves Dirichlet pairings because the differential is an isometry on horizontal tangent spaces. Testing the eigenfunction equation against pulled-back smooth functions gives the same equation downstairs. The invariant subspace is exhausted by the retained basis elements since every original element is a character vector for the acting subgroup.

The Lie algebra of \(H\) imposes \(q\) independent linear equations on the **signed** frequencies \(k_{\alpha,j}\). The map from these frequencies to their sums over factors has rank \(b\), proving the independence. Eliminate \(q\) pivot frequencies. Use as labels the absolute values of the remaining coordinate frequencies and all the intermediate degrees \(\ell_{\alpha,j}\) for \(2\le j\le m_\alpha\). There are precisely \(d\) entries. After choosing signs, the eliminated frequencies are determined. The finite number of signs and of real choices per conjugate pair gives a uniform multiplicity bound. Any additional restrictions from disconnected components of \(H\) only remove basis elements.

A nonzero real triple integral implies a nonzero complex triple for some choices of conjugates. Integration in each angular phase forces the signed frequencies to sum to zero there. Thus the difference of two absolute frequencies is bounded in absolute value by the observed absolute frequency. At each nested sphere the angular triple remains nonzero by separation, so the two intermediate degrees differ by at most the corresponding observed degree as in Section 7.2. These inequalities hold in particular on every retained label coordinate. The observed list is finite, giving (1). \(\square\)

For \(S_R^{2m-1}/S^1=\mathbb{CP}^{m-1}\), \(m\ge2\), degree one has no invariant, and invariant real harmonic quadratics are \(z^*Az\) for traceless Hermitian \(A\). They form the first nonconstant eigenspace of dimension \(m^2-1\) and energy \(4m/R^2\). Together with the constant they recover \(zz^*\), which determines the complex line. Thus the first band separates and reaches the entire \(L^2\) by polynomial density and injectivity of heat on its reducing reached space. For \(\mathbb{CP}^2\) the complete first band has dimension nine, the same count as on the first square four-torus band. The count alone cannot identify either the multiplication data or the geometry.

### 7.5. A measured lower bound on the number of label coordinates

Let \(h_k^+\) be the rank of the Gram form of all propagated half words with at most \(k\) observed insertions and **arbitrary positive integer waits**, including the wait at the free end. For an infinite list this is the supremum of its finite Gram ranks. The rank is determined by the tensor family because pairing half words adds their free-end waits. In this definition waits do not count as insertions.

**Proposition D3.** If the band satisfies (1) and the observation map has differential rank at least \(s\) somewhere, then
\[
                        \binom{k+s}{s}\le h_k^+\le C(1+k)^r .
\]
In particular a separating band on a smooth \(d\)-manifold requires \(r\ge d\) in every representation of the form (1). Whenever one such representation with \(r=d\) exists, the exponent of \(h_k^+\) is exactly \(d\), intrinsic to the observed family. This is a minimality statement for the label criterion. It does not give a spatial graph lower bound when waits can be arbitrarily long.

**Proof.** After the first insertion only a fixed finite list of labels and the constant can occur. By (1), every further insertion increases the maximum label coordinate by at most \(l\), or returns to the constant, from which the same fixed finite list applies. Heat waiting does not change this support. The bounded multiplicity gives the upper bound, and also shows that multiplication by observed functions maps all encountered vectors to finite eigenfunction sums.

Every ordinary product of at most \(k\) observed functions belongs to the span used in \(h_k^+\). Indeed, inductively multiply a linear combination of the shorter half words by the next function. The result has finite spectral support. On its finitely many distinct heat multipliers, all strictly positive, choose a polynomial \(p\) with \(p(0)=0\) and \(p=1\) at those multipliers. Applying \(p(K)\) leaves the result unchanged and expresses it as a combination of half words with a positive wait at the free end. This only uses waits on the same system.

Take \(s\) real observed functions with linearly independent differentials at one point. Their joint image contains a nonempty open subset of \(\mathbb R^s\) by the submersion theorem. Their monomials of total degree at most \(k\) are therefore linearly independent, since an almost-everywhere zero smooth relation vanishes everywhere and a polynomial vanishing on an open set is identically zero. This proves the lower bound. If the observation map separates points, its maximum differential rank must be \(d\). Otherwise an open neighborhood of a point of maximal rank would have constant rank less than \(d\), with positive-dimensional local fibers. \(\square\)

## 8. The matching exclusion in Euclidean dimensions at most the visible rank

For completeness, this section gives the finite-interpolation proof of [C6 in the December 26 notes](../reconstruction_20261226/dimension_count_flat.md), restricted as needed to the independent observed frequencies. This is the earlier obstruction paired with the new construction.

Take \(s\ge1\) independent frequencies with both phases observed and retain only their real and imaginary parts and the constant. Identify the subgroup they generate with \(\mathbb Z^s\), and write \(\chi_p\) for its characters. The induced probability is Haar, as every nontrivial character has zero integral. At the fixed heat time write \(K\chi_p=e^{-Q(p)}\chi_p\) with \(Q\) positive definite, and \(D_Q\) its symmetric bilinear form. Suppose all strictly positive-gap words agree with those of a reversible countable model with positive masses and bounded probes. Assume its support graph has a uniform bound \(|B_k(x)|\le C(1+k)^s\), and derive a contradiction.

The propagated half words, formed from the constant by successive multiplication by an observed probe and one or more positive steps, have the same Gram matrices in both systems. To see this, reverse one half by self-adjointness and note that the two free-end waits add. Thus transporting the half words induces an isometry \(U\) of their closed continuum span into the atomic space. This span contains every \(\chi_p\), since each letter shifts a frequency and the ensuing heat multiplier never vanishes. In the complexified spaces we have \(U1=1\) and \(PM_{g_j}U=UKM_{\chi_j}\) for \(j=0,\pm e_1,\ldots,\pm e_s\), where \(g_j\) is the corresponding probe. This follows by appending one letter and a step on the dense span, then extending by boundedness.

Evaluation at an atom is bounded, so let \(h_x\) represent \(f\mapsto(Uf)(x)\). Its constant coefficient is one. Taking adjoints in the previous identities, with the conjugate letter also allowed, gives
\[
      M_{\chi_j}Kh_x=\sum_y P(x,y)g_j(y)h_y .
\]
Hence the dimension of the span of words of length \(N\) in \(M_{\chi_j}K\) applied to \(h_x\) is at most \(|B_N(x)|\). For a letter sequence \(j_1,\ldots,j_N\), let \(v=\sum j_i,\ S=\sum (N-i)j_i\). Up to a nonzero scalar independent of \(p\), the corresponding word applied to \(\chi_p\) is
\[
       e^{-NQ(p)}\,z(p)^S\,\chi_{p+v},
                \qquad z(p)_a=e^{-2D_Q(p,e_a)}.                   \tag{20}
\]
This follows by summing the quadratic form at the successive prefix frequencies.

At length \(5k+1\) realize each \(\|v\|_1\le k\) with \(S=0\). For its \(i\)-th signed unit summand \(b_i\) use the three letters \(b_i,b_i,-b_i\) at weights \(k+i,2k+i,3k+2i\) of the sum defining \(S\), filling unused positions by zero. The weights are disjoint. The corresponding vectors are nonzero multiples of \(\chi_v K^{5k+1}h_x\), linearly independent since a nonzero trigonometric polynomial cannot vanish on a set of positive measure by the polynomial root bound and induction over the variables. Therefore \(|B_{5k+1}(x)|\ge V_s(k)=\#\{v:\|v\|_1\le k\}\).

Prepend \(4sk\) letters with endpoint zero realizing every integer \(S\in[-4k^2,4k^2]^s\). In each axis block of length \(4k\), pair the two extremes, then the next extremes and so on, using opposite signs or two zeros. These signed sums of \(1,3,\ldots,4k-1\) fill the interval, since adding each next odd number with coefficients \(-1,0,1\) leaves no gap. Appending a suffix preserves the weighted sum of a zero-endpoint prefix. Consequently at \(N=(4s+5)k+1\) the span contains
\[
      \sum_p \widehat h_x(p)e^{-NQ(p)}F(z(p))\chi_{p+v}             \tag{21}
\]
for all such \(v\) and all Laurent polynomials with exponents in that box.

Suppose the support of \(\widehat h_x\) contains \(J\le k\) points \(p_i\) at pairwise sup distance greater than \(4k\). On any integer cube \(C_i=p_i+[-2k,2k]^s\) the Laurent monomials with exponents in \([-2k,2k]^s\) interpolate arbitrary values at the \(z(p)\). Indeed indexing the columns by negative offsets and removing a nonzero column factor gives the matrix \(\exp(2D_Q(u,v))\) on the offsets. It is strictly positive definite, since the exponential series represents a sum of squared tensor-power norms in the Euclidean coordinates of \(D_Q\), and vanishing for all powers would annihilate every polynomial on a finite set of distinct points.

For each \(i\), start with the cardinal polynomial of \(p_i\) on \(C_i\). For each \(j\ne i\), some cardinal polynomial of \(u\in C_j\) is nonzero at \(z(p_i)\), since these polynomials sum identically to one. Multiply that cardinal polynomial by \(z_a-z(u)_a\) for a distinguishing coordinate \(a\). This factor polynomial vanishes on \(C_j\) and remains nonzero at \(p_i\). Multiply all such factors into the initial polynomial and normalize at \(p_i\). Its exponents are bounded in magnitude by \(J(2k+1)\le4k^2\). It singles out \(p_i\) on the entire union of cubes. In (21) evaluating Fourier coefficients at the frequencies \(p_j+w\), \(\|w\|_1\le k\), now gives a diagonal matrix with nonzero diagonal for the choices of \(i,v\). Indeed \(p_j+w-v\in C_j\). We have proved
\[
                         |B_N(x)|\ge J V_s(k).                      \tag{22}
\]

Since \(V_s(k)\ge(k/s)^s\) for \(k\ge s\), take \(J>C[s(4s+7)]^s\) and \(k\ge\max(J,s)\) fixed. The assumed ball upper bound contradicts (22) if any row has those \(J\) separated points. Covering its support with the \(4k\)-neighborhoods of a maximal separated family gives a uniform support bound \(T_0=(J-1)(8k+1)^s\).

For \(I_p=\{x:(U\chi_p)(x)\ne0\}\), the identity
\[
                    P(g_{-j}U\chi_{p+j})= e^{-Q(p)}U\chi_p
\]
shows every site in \(I_p\) has a neighbor in \(I_{p+j}\). Since \(I_0\) is the full space, every site is within \(\|p\|_1\) steps of \(I_p\). For \(\|p\|_1\le R\), the balls of that radius about \(I_p\cap B_{2R}(o)\) cover \(B_R(o)\). Summing incidence counts gives
\[
          T_0 |B_{2R}(o)|
                \ge \frac{|B_R(o)|}{C}
                      \sum_{\|p\|_1\le R}(1+\|p\|_1)^{-s}.
\]
The sum diverges by counting nonnegative frequencies of each total degree. The ratio of the ball sizes on the left and right stays bounded by the upper estimate and the lower estimate at \(5k+1\). This is impossible. Finally, packing disjoint Euclidean balls of radius \(a/2\) at the sites with jump bound \(L\) gives \(|B_k(x)|\le(1+2kL/a)^n\). This excludes \(n\le s\) and completes the sharp Euclidean assertion. \(\square\)

## 9. Scope of the result

The hierarchy exploits a distinction between the unit in the reached space and the other transported modes. The unit occurs everywhere. Many high modes occur at only a small fraction of the sites. The merging of their base cells allows those modes to travel through the lattice without a growing number of labels per site. The small redistribution at radius one is needed because the measured multiplication coefficients must be identical even at locations carrying very different amounts of high modes.

The fixed nonzero spacing enters (18) for a single exact lattice law. None of the inequalities use convergence of discrete models to a continuum. The jump factor may be large, and the probability of some local moves may be very small. On a family obtained by rescaling the continuum metric by \(R^2\), the heat times by \(R^2\), and the cutoffs by \(R^{-2}\), the choices of dimensionless data in the construction stay unchanged. Thus one finite choice of \(R/a\) can make the retained wavelengths arbitrarily larger than the bound (18). For prescribed unscaled data we assert the finite bound itself.

The sharp lower bound is established here for flat tori with the corresponding observed rank. The examples on spheres and general flat quotients use the sufficient condition (1). They do not supply a matching lower bound in all those classes. Nor is (1) claimed necessary for all possible discrete realizations. The construction extends the bounded-label criterion and conditional coefficient method of the December 26 notes, with the spatial hierarchy and face projections replacing the product of exponential-growth graphs.
