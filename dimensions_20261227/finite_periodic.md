# Exact periodic microscopic grids with optimally separated visible samples

27 December 2026. A direct construction independent of the general manifold cubature and perturbation theorems. The microscopic dimension here counts ordinary periodic lattice coordinates. Even when the observed band separates **all** vertices, a complete cutoff with bounded-order words at **all** integer waits does not force \(n=d\).

## 1. Result

**Theorem F5.** Choose integers \(n\ge d\ge1\), any fixed real \(\Lambda\ge1\) and an integer \(m\ge2\). For each sufficiently large prescribed integer \(N\), on
\[
       (\mathbb Z/N)^d\times(\mathbb Z/h)^{n-d},
                       \qquad h\asymp N \quad\text{even},
\]
there is a symmetric positive definite stochastic step \(P\) with uniform masses, containing every lattice nearest-neighbor pair and loop, with all jumps of at most \(C\) elementary steps. All positive entries and the least eigenvalue are bounded below by positive constants independent of \(N\). With \(a>0\) the lattice edge length, the following exact comparison holds.

* The smooth target is the square \(d\)-torus of radius \(Na/(2\pi)\), with all modes of squared integer frequency \(\le\Lambda\), at a fixed heat time \(\sigma^2 a^2/2\). Here \(\sigma>0\) is fixed independently of \(N,a\). The **entire** microscopic cutoff with the corresponding multiplier bound agrees, as do the step, unit, inner product and all stationary words of at most \(m\) factors with arbitrary nonnegative integer gaps.
* The first phases separate all sites. Every nonloop jump has recovered torus distance between \(c a\) and \(C a\), and the recovered sites have minimum pair separation \(\asymp a N^{1-n/d}\), the largest possible order for this many points by packing. In particular excess growth can persist when the samples are separated to the optimal order for their number and **every** individual edge moves by order \(a\).
* The support growth is \(\asymp r^n\) through its diameter \(\asymp N\) in units of \(a\). No positions are given to the comparison map. In the construction the displayed phase coordinates are witnesses to equivalence. Separation by the band is independent of its basis.

For \(m\ge4\) the lower growth obstruction for these first phases in [F2](finite_growth.md) shows that within bounded-propagation periodic lattices with a uniform local jump constant, \(n\ge d\) is also necessary once the observation scale is sufficiently large for the stated constants. This is an existence classification, with no assertion that an arbitrary prescribed transition on such a lattice realizes the tensors. For \(d=4\), any higher integer lattice dimension works. The results concern finite order even though waits are unbounded.

## 2. A uniformly positive one-dimensional rule

Let \(\theta=2\pi/N\), \(b=\lfloor\sqrt\Lambda\rfloor\), and \(K=b\lfloor m/2\rfloor\). We construct a finite integer interval \([-p,p]\), positive weights \(q_z(\theta,s)\) for \(|s|\le s_0\) and fixed \(\sigma>0\), satisfying
\[
 \sum_{z=-p}^p q_z(\theta,s)e^{ij\theta(z+s)}
          =e^{-\sigma^2 j^2\theta^2/2},\qquad |j|\le K,
 \quad q_z(\theta,s)=q_{-z}(\theta,-s). \tag{F10}
\]
All entries have a common positive lower bound. At \((\theta,s)=(0,0)\) their trigonometric polynomial is strictly positive at every angle. The parameters may be restricted to small intervals around zero to obtain all additional strict estimates below.

First construct a symmetric finite law \(l\) with positive weights on every integer of an interval \([-p_0,p_0]\), \(p_0\ge K+1\), with its first \(2K\) moments those of a centered Gaussian of variance \(S^2\), for one sufficiently large fixed \(S\). To justify existence, use the standard Gaussian density \(\varphi\), weights \(\varphi(z/S)/S\), \(|z|\le\lfloor BS\rfloor\), and monomials \(u(x)=(1,x,\ldots,x^{2K})^T\) at \(x=z/S\). For large \(B\), then large \(S\), the moment residual from the standard Gaussian is arbitrarily small by integrability and Riemann sums. On \(|x|\le1\) multiply weights by \(1+v^T u(x)\), with \(v\) the inverse weighted Gram matrix there applied to the residual (target minus current). That inverse stays bounded because the integral Gram matrix is positive definite. All factors are positive for the chosen constants, and symmetry follows from the parity blocks. This finite recipe gives exact moments including mass.

Take the convolution \(l*l\). It matches the first \(2K\) moments of the Gaussian with variance \(\sigma^2=2S^2\). Its trigonometric polynomial is nonnegative. Add a sufficiently small positive multiple of
\[
                        (2-2\cos u)^{K+1}
\]
to that polynomial. Its coefficients fit within the existing interval \([-p,p]\) with \(p=2p_0\), and positivity of every individual weight persists. Derivatives at zero through order \(2K\) are unchanged, while the polynomial is now strictly positive on the entire circle. Let \(q^*\) denote these weights.

For the shifted interpolation use the column \(V_\theta(x)\) with entries
\[
    D_\theta(x)^j\ (0\le j\le K),\qquad
    S_\theta(x)D_\theta(x)^j\ (0\le j<K),
\quad D_\theta=\frac{2(1-\cos(\theta x))}{\theta^2},\quad
       S_\theta=\frac{\sin(\theta x)}{\theta}.
\]
At zero define \(D_0=x^2,\ S_0=x\). For nonzero \(\theta\) the column spans the real trigonometric modes of multiples through \(K\), by the cosine and sine multiple-angle identities. Put \(V_z=V_\theta(z+s)\) and solve
\[
\begin{split}
  v &=\left(\sum_z q^*_z V_zV_z^T\right)^{-1}
       \left(E V_\theta(\sigma G)-\sum_z q_z^* V_z\right),\\
  q_z(\theta,s)&=q_z^*(1+v^T V_z),
\end{split}
\]
where \(G\) is standard normal. The Gram matrix at zero parameters is positive definite by ordinary polynomial interpolation on the interval. The residual vanishes there. Everything is continuous, using \(|D_\theta(x)|\le x^2,\ |S_\theta(x)|\le |x|\) in the Gaussian expectation. Thus all entries stay positive on a fixed small parameter box, and (F10) follows by exact integration. Parity gives the required reflection symmetry. At \(\theta=0\) for every allowed shift the weighted variable \(z+s\) has mean zero and variance \(\sigma^2\) by the same equations.

For \(K=2\) there is a particularly short alternative. One may start directly with
\[
         q^*_0=9/16,\qquad q^*_{\pm1}=5/24,\qquad q^*_{\pm2}=1/96 .
\]
Its variance is \(1/2\), fourth moment \(3/4\), and its polynomial is bounded below by \(1/8\) by the triangle inequality. This handles for example \(\Lambda=1,\ m=5\), with heat time \(a^2/4\).

## 3. Local microscopic law and separation

Write \(k=n-d\). If \(k=0\) use one auxiliary label with \(R=1\) and shift zero. Otherwise choose a small fixed \(\gamma>0\) and take \(h\) the largest even integer at most \(\gamma N\). On \(Y=(\mathbb Z/h)^k\) put
\[
                   R=\tfrac34 I+\frac{1}{8k}\sum_{\nu=1}^k
                                  (T_\nu+T_\nu^{-1}).
\]
This symmetric transition has spectrum in \([1/2,1]\), and off constants its maximum eigenvalue is \(1-\sin^2(\pi/h)/(2k)\). Choose \(\gamma\) small enough that this is strictly less than
\(\beta=e^{-\sigma^2\theta^2\Lambda/2}\), using \(\sin(\pi/h)\ge2/h\).

Choose shifts \(u_y\) in a cube of side \(s_0<1/4\) in \(\mathbb R^d\). Color \(Y\) by parity of the sum of coordinates. In each of two disjoint subcubes of positive separation place the shifts of one color on an ordinary grid of side count \(\lceil h^{k/d}\rceil\) per axis, using distinct points. Then distinct labels differ by at least \(c h^{-k/d}\) and adjacent labels differ by at least \(c>0\). The constant can depend on the chosen \(s_0\).

With \(i\) in the first \(d\) periodic coordinates, prescribe
\[
 P_{(i,y),(i+z,y')}=
             R_{yy'}\prod_{\nu=1}^d q_{z_\nu}
                    (\theta,u_{y',\nu}-u_{y,\nu}),\qquad
                        z\in[-p,p]^d\cap\mathbb Z^d .
 \tag{F11}
\]
Take \(N>2p+1\). All other pairs have zero probability. Symmetry follows by reflection and row sums by (F10). The lower bound on positive entries and the support claims are immediate. The support distance is comparable to the product grid distance since all nearest-neighbor moves occur and each move costs at most \(dp+1\) grid edges. With \(h\asymp N\) this proves the growth bounds.

Use the characters
\[
                U_j(i,y)=e^{i_{\rm c}\theta j\cdot(i+u_y)},
                 \qquad i_{\rm c}^2=-1,\quad j\in\mathbb Z^d .
\]
Their first phases recover the point of the square torus in lattice units \(i+u_y\). Distinct base indices differ in some reduced coordinate by at least \(1-s_0\). At fixed base index the shifts give the stated minimum separation, and if a move changes only the auxiliary label it has opposite parity and hence displacement at least \(c\). This proves all separation claims, including the matching upper order from packing, without assuming site injectivity in the comparison.

## 4. Exact action, full cutoff and positivity

For \(|j_\nu|\le K\) formula (F10) gives, for all label vectors \(g\),
\[
             P(U_j g)=e^{-\sigma^2\theta^2 |j|^2/2}\,U_j Rg .
 \tag{F12}
\]
For the microscopic Fourier analysis take one least-absolute residue per axis for \(j\bmod N\). In any such block, with the \(U_j\) phase convention, the matrix entries are \(R_{yy'}\) times the product of the shifted characteristic factors in (F10), now possibly at frequencies larger than \(K\).

First, in the **unshifted** base Fourier convention, if \((\theta,s)\) in all the weight functions are replaced by \((0,0)\) while holding the Fourier angles \(j_\nu\theta\) fixed, the block becomes \(R\) times the product of the strictly positive polynomials of \(q^*\) at those angles. Its least eigenvalue is bounded below uniformly by half the \(d\)-th power of their circle minimum. The difference in operator norm from the actual block is bounded by the maximum absolute row sum, at most \(d\sup_{|s|\le s_0}\sum_z|q_z(\theta,s)-q_z^*|\) by telescoping. Reduce \(s_0\) and the allowed \(\theta\) once to preserve a strictly positive uniform lower bound. Choose the shifts in Section 3 using this reduced \(s_0\).

Second, no unretained base frequency contributes at or above \(\beta\). For one integer frequency \(j\) with \(|j\theta|\le\pi\), its shifted characteristic factor has modulus at most \(1-c j^2\theta^2\), uniformly in the shift. Indeed one minus the squared modulus is the sum of \(q_zq_{z'}(1-\cos(j\theta(z-z')))\) over ordered pairs. Use the two pairs \(0,1\) and \(1,0\), and \(1-\cos u\ge2u^2/\pi^2\). Thus if any coordinate magnitude exceeds a large fixed \(J\), the absolute row sums are \(<\beta\), by choosing \(cJ^2>\sigma^2\Lambda/2\).

On the remaining finite list of frequencies the modulus of a shifted factor is
\[
                 1-\sigma^2 j^2\theta^2/2+o(\theta^2)
\]
uniformly in the allowed shift. This follows by expanding the squared modulus via the same pair sum, since the variance tends uniformly to \(\sigma^2\) by continuity and the exact polynomial equations at \(\theta=0\). The product therefore has modulus strictly less than \(\beta\) whenever \(|j|^2>\Lambda\) on this list, for a sufficiently small positive range of \(\theta\). The norm bound again follows from absolute row sums. For \(|j|^2\le\Lambda\), (F12) applies and the strict gap of \(R\) leaves exactly one mode per frequency, with the correct multiplier. This proves the full cutoff and includes equality at the threshold.

## 5. What is matched

Each retained character is sent to \(U_j\), with \(U_jU_l=U_{j+l}\) pointwise. Static products through degree \(m\) average correctly because \(N>mb\) prevents any nonzero coordinate sum from wrapping to zero. The uniform average over the base index kills every nonzero sum in this range. In a stationary word split the insertions into left and right groups of at most \(\lfloor m/2\rfloor\) and a possible middle factor. Reversibility permits propagating from either end. Every partial frequency within a group has each coordinate at most \(K\) in absolute value, so (F12) transports all its integer waits, including zero. The remaining static average is exact. This proves the claimed real multilinear identities by complexification and restriction.

At fixed \(N\) this statement cannot extend to all orders with a first phase. Its arbitrarily high positive powers would need to be mutually orthonormal by static products. The comparison leaves the elementary scale fixed and admits no such infinite-dimensional identification on this finite set. The estimates above choose constants for a range of directly constructed finite systems. No limit is part of the equivalence.

## 6. A specified five-dimensional lattice with a four-dimensional cutoff

Take \(N=64,\ h=8,\ d=4,\ n=5,\ \Lambda=1,\ m=5\). The radius is \(64a/(2\pi)\), time \(a^2/4\), and every nonconstant retained phase has wavelength \(64a\). Use the short rule \(K=2,\ p=2,\ \sigma^2=1/2\). The auxiliary labels \(y=0,\ldots,7\) have shifts
\[
          u_y=\frac{1}{256}(-11,5,-9,7,-7,9,-5,11)_y\,e_1 .
\]
For each shift difference \(s\) solve the five real equations (F10) for \(z=-2,\dots,2\) by mass, cosines and sines of frequencies 1 and 2. The evaluation matrix is nonsingular by trigonometric interpolation at five distinct points. This direct prescription is exact.

The support has \(3\cdot5^4=1875\) entries per row on \(64^4\cdot8=134217728\) sites, including holds. Every nonloop jump has recovered length at least \(14a/256\), and the smallest distance between distinct evaluations is \(2a/256\). The [interval check](finite_checks.py) treats the seven shift differences, all 33 absolute base frequencies in a single direction, and the \(9^5=59049\) ordered five-factor frequency tuples. It uses 60-digit mpmath interval operations for strict inequalities. No matrix of full microscopic order is formed.

More explicitly, write \(\psi_j(s)=\sum_zq_z(\theta,s)e^{ij\theta z}\). In the unshifted base Fourier convention the first axis gives an eight-dimensional Hermitian block with diagonal \(3\psi_j(0)/4\) and absolute off-diagonal row sum at most \(\max_s|\psi_j(s)|/4\). The other three axes multiply it by their real scalar symbols. The check gives each scalar \(>0.1665\), the first-axis lower eigenvalue bound \(>0.0832\), and all individual symbol moduli \(<0.991\) at \(|j|\ge2\). The label-only maximum off constants is below \(0.927\). The largest omitted multiplier is therefore at most \(e^{-\theta^2/2}<0.9952\), whereas retention begins at \(e^{-\theta^2/4}>0.9975\). Every one-axis weight exceeds \(0.00739\). The [diagnostic source](finite_checks.py) gives finer margins. Exact tensor identities come from the interpolation equations, multiplication identities and finite sums, independently of numerical precision.
