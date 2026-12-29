# NS. Quantitative escape from a horizontal coordinate

## 1. Statement

Take \(d\ge3\) and
\[
    Y=\mathbb H_3(\mathbb Z)\times\mathbb Z^{d-3},\qquad
    (a,b,c,z)(a',b',c',z')=(a+a',b+b',c+c'+ab',z+z').
\]
Use the word distance from the signed coordinate generators. Let a connected bounded-degree graph \(A\) carry a Lipschitz quotient \(\pi:A\to\mathbb Z^d\) and a regular map \(f:A\to Y\), as in [NC](nil_collapse.md). The result applies to any of the Fourier incidence components of [NI](nil_incidence.md). In particular, local branching, duplication of labels, and signs of transport are unrestricted.

**Theorem NS.** Let the coefficients of the real linear functional \(\ell\) on \(\mathbb R^d\) have maximum absolute value in \([\epsilon,\epsilon^{-1}]\), \(0<\epsilon\le1\). Then for all centers \(o\), all real \(\theta\) and all sufficiently large \(N\),
\[
           \sup_{x\in B_A(o,N)}
         |a(f(x))-\ell(\pi(x))-\theta|\ \ge\ c_* N^{1/17}.     \tag{NS1}
\]
The constants depend only on \(\epsilon,d\) and the map constants. The same result holds replacing \(a(f)\) by a fixed real linear combination of \(a(f),b(f)\) with at least one nonzero coefficient. Thus no nonempty closed subsystem of lifts can even approximately track a single such horizontal coordinate to bounded error over expanding label patches.

The proof only requires the affine bound on two bounded-width regions near 0 and \(L\) of a selected finite label patch. Unlike the single-sheet obstruction in [PD](../dcet2/placement_degree.md), the assertion applies even to unbounded monodromy above any cube.

## 2. Operations at two levels

Left translate in \(Y\) and in the label lattice so both maps take the value zero at \(o\). The bound in (NS1) now has zero intercept at a cost of a factor two in the error. Suppose the error on the patch is at most \(T\ge2\). Constants below may depend on the data of the theorem and not on \(T\). Reflect and permute label coordinates so \(\ell(p)=\alpha p_1+\sum_{i>1}\beta_i p_i\) with \(\alpha\ge\epsilon\), \(|\beta_i|\le\alpha\).

For each \(u\in\mathbb Z^{d-1}\) let \(p_s(u)\) have last coordinates \(u\) and first coordinate the nearest integer to \((s-\sum_{i>1}\beta_i u_i)/\alpha\), consistently breaking ties. In particular \(p_0(0)=0\). Nearest neighbors in \(u\) can be joined with bounded label length at each of the levels \(s=0,L\), where \(L\ge T\). Lifting by the quotient property gives bounded-length paths in \(A\), in either direction from any chosen initial state above the given label. The Lipschitz bounds show that at every intermediate point the horizontal coordinate \(a\) is within \(C T\) of the level. The images in \(Y\) along these lifted paths can be interpolated by bounded-length word paths, also staying in this wider slab. Likewise the labels \(p_0(u)\) and \(p_L(u)\) can be joined by a path of length at most \(CL\). Along every corresponding lift \(|a|\le CL\), since it starts at one of the two levels, and the same holds for its word interpolation.

An excursion of at most \(C_0 r\) base steps at a fixed level \(s\), using these paths, has
\[
                 |\Delta b|+|\Delta z|\le C_1r,\qquad
                 |\Delta c-s\Delta b|\le C_1 Tr.                \tag{NS2}
\]
On steps crossing the two levels the bounds are \(C_1 L\) and \(C_1 L^2\), respectively, for either \(s=0,L\). These estimates follow directly from the right word steps, whose central increment is \(a\Delta b\) up to a bounded scalar. Here \(C_0\) is an arbitrary fixed dimensional constant and \(C_1\) may increase with \(C_0\).

From any starting state \(x\) at label \(p_0(u)\) and any
\[
                         r\ge C_2 L^2/T ,
\]
go up to \(p_L(u)\) and stay at level \(L\) to reach one state at every label \(p_L(v)\) with \(\|v-u\|_\infty\le r\). The paths can be chosen separately. Let their high endpoints be \(y_v\), and all lengths are \(O(r)\). Consider the number of occupied bins of width \(C_3Tr/L\) covering their \(b\)-coordinates. In one bin their \(c\)-coordinates have range \(O(Tr)\) by (NS2). Their \(a\)'s are within \(O(T)\) of \(L\), and all \(z\)'s are within \(O(r)\) of a fixed point. A bin therefore accommodates at most
\[
         C_4\,T(Tr/L)(Tr)\,r^{d-3}=C_4\, T^3 r^{d-1}/L
\]
incidences by regularity. Constants can depend on the chosen large fixed \(C_3\). Since there are at least \(c r^{d-1}\) distinct labels, the number of occupied bins is at least \(cL/T^3\).

Descend at \(v\) and return to \(p_0(u)\) at level zero. Denote the return endpoint by \(x_v\). For the common high starting point \(y\) the estimate is
\[
                  c(f(x_v))=c(f(x))+
                         L\big(b(f(y_v))-b(f(y))\big)+O(Tr).
\]
Indeed both vertical costs are at most \(C_1L^2\le C_1Tr\), and (NS2) gives the other estimates. Taking \(C_3\) larger than the fixed return error and keeping every third occupied bin gives at least \(c_1 L/T^3\) distinct returns over the **same initial label**. Their central coordinates are mutually separated by at least \(Tr\), and every return has central displacement at most \(C_5 Lr\) from \(x\). All these statements are uniform in \(x\).



## 3. Iterating the return

Fix a sufficiently small positive constant \(\eta\) depending only on \(C_5\). Take three scales
\[
       r_1=R,\qquad r_2=\eta TR/L,\qquad
       r_3=(\eta T/L)^2 R,\qquad
       R=C_6 L^4/T^3
\]
with \(C_6\) large enough for the preceding argument at \(r_3\). Real scales are permitted in all ball and bin bounds. Suppose \(N\ge C_7 R\) so that the following finite choices of paths are within the hypothesized patch.

Starting from \(o\), reach one state at each label \(p_0(u)\), \(\|u\|_\infty\le R\), staying at level zero. At each such endpoint perform the preceding family of returns at \(r_1\), then independently from each returned point at \(r_2\), and finally at \(r_3\). All subsequent central displacements from an endpoint at scale \(r_i\) sum to less than \(Tr_i/3\), by the geometric ratio and the choice of \(\eta\). Hence the final endpoints reached over each initial label are distinct. The whole output contains at least
\[
                            c_2 R^{d-1}(L/T^3)^3
\]
states. They have \(a\)-range \(O(T)\), \(b,z\)-ranges \(O(R)\) per coordinate, and \(c\)-range \(O(LR)\), by (NS2) and the return bounds. Consequently at most \(C_8 T L R^{d-1}\) states can occur. This forces \(L^2\le C_9 T^{10}\).

Set \(L=C_{10} T^5\) with \(C_{10}>\sqrt{C_9}\). This is impossible when \(N\ge C_7 C_6 C_{10}^4 T^{17}\). Adjusting constants proves (NS1).

For a nonzero linear combination of \(a,b\), change the real horizontal coordinates by a fixed determinant-one real matrix whose first row is the desired combination. In the symmetric central coordinate \(c-ab/2\) the group law has central cocycle half the alternating form, so this extends to an automorphism of the **real** group fixing that coordinate. Revert to triangular coordinates after the change. The images of the generators have bounded coordinates and the new word-path estimates are unchanged up to constants. The transformed integer horizontal lattice has uniform separation, hence \(O(uv)\) points in any rectangular box of sides \(u,v\ge1\). For each horizontal coordinate the new central values form a translate of the integers. This justifies the same counting. \(\square\)

The same proof allows a general reference height function \(H(p)\) in place of \(\ell(p)\) whenever there are two graph patches of labels \(p_0(u)\), \(p_L(u)\) with injective bounded-jump parametrizations over a box of side \(C_7 R\), within label distance \(O(L)\) at matching parameters, on which \(|H(p_s(u))-s|\lesssim T\). Intermediates use only bounded jumps in \(Y\). In particular, \(H\) may be a nonlinear shear of a linear coordinate by a uniformly Lipschitz function of the other label coordinates. This condition on a potential family of lifts is additional. The existence of the required slabs for every possible lift has not been established.



## 4. One degree higher, a logarithmic obstruction in the five-dimensional Heisenberg group

The second untreated group in [NA2](nil_positive.md) at visible rank four is the integral five-dimensional Heisenberg group. Write its coordinates as \(a,b\in\mathbb Z^2,c\in\mathbb Z\) with multiplication
\[
       (a,b,c)(a',b',c')=(a+a',b+b',c+c'+a\cdot b').
\]
Its Hirsch length is five and its growth degree six. In contrast to the first three sections, the next theorem concerns a regular map of a label lattice itself. It does not assume a homomorphism, linearity, injectivity, or any control of the central coordinate besides bounded jumps.

**Theorem NS2.** Let \(f=(a,b,c)\) send the integer box \([-N,N]^4\) to this group with point multiplicities at most \(M\) and edge jumps at most \(J\). Write the input as \((x,w)\in\mathbb Z^2\times\mathbb Z^2\). Then for every fixed real affine map \(L:\mathbb R^4\to\mathbb R^2\) with surjective linear part and for all sufficiently large \(N\),
\[
                \max_{x,w}\|a(x,w)-L(x,w)\|_\infty
                                      \ \ge\ c_L(\log N)^{1/5}.     \tag{NS3}
\]
The constant may depend on \(J,M\) and the linear part of \(L\), uniformly in the intercept. Thus a deterministic cell system as in PT2 cannot track both horizontal position coordinates to bounded error by independent linear label coordinates, even on arbitrarily large individual sheets. It remains possible that the other horizontal coordinates or a changing choice of horizontal plane play a role.

### Reduction to the coordinate map

Write \(L(u)=A u+v\). Choose an invertible real matrix \(B\) with \(A B=(I_2,0)\). Precompose \(f\) with \(u\mapsto\lfloor Bu\rceil\) on a concentric box of side comparable to \(N\), rounding to nearest integer. This map has uniformly bounded multiplicities, bounded jumps and takes that smaller box into the original one. Its rounding error is bounded. Left translate by the inverse of \(f(0)\) to make \(f(0)\) the identity. This reduces to
\(\|a(x,w)-x\|_\infty\le T\), with \(T\ge2\) bounded by a fixed multiple of one plus the original maximum error. We may also use distinct coordinates obtained by any fixed linear symplectic change of the real horizontal coordinates, since that change extends to a Lie automorphism preserving the symmetric central coordinate. In that case the transformed lattice has bounded horizontal occupancy in unit cubes and unit-spaced central fibers, which gives the same counting estimates below.

### The contact identity and a finite Fourier estimate

For the reduced map, let
\[
                         F(x,w)=c(x,w)-x\cdot b(x,w).
\]
Use \(\Delta_i\) to denote forward difference in the \(i\)-th input coordinate. Bounded jumps imply \(|\Delta_i b|\le C\) and \(|\Delta_i c-a\cdot\Delta_i b|\le C\). Consequently
\[
    |\Delta_{w_j}F|\le CT,\quad
    |\Delta_{x_i}F+b_i|\le CT,\quad
    |\Delta_{x_i}^2F|\le CT.                                    \tag{NS4}
\]
All constants in this proof may depend on the fixed jump and multiplicity bounds. The inequalities hold where the indicated edges are present.

Take \(R\) comparable to \(\sqrt{N}\) with \(10R^2\le N\), replacing \(N\) by the reduced radius. On the box \(|x|_\infty\le 4R,\ |w|_\infty\le4R^2\) we have \(|F|\le CTR^2\). Indeed \(F(0,0)=b(0,0)=0\), and one may move first in \(x\) along \(w=0\), then in \(w\). There \(|b|\le CR\) during the first part. Also \(|\Delta_{x_i} F|\le CTR\) on the smaller box with factor three. This follows by comparing this difference to the mean of the next \(R\) differences, whose sum is bounded by \(2CTR^2\), and using the second-difference bound. Multiply by a product cutoff equal to one on the box with factor one and supported in the box with factor two, with \(x\)-differences of orders one and two bounded by \(C/R,C/R^2\) and first \(w\)-differences by \(C/R^2\). Ordinary rescaled smooth bumps suffice. Extending by zero gives a finite sequence \(G\) on \(\mathbb Z^4\) with
\[
      \sum_{i=1}^2 \|\Delta_{x_i}^2 G\|_2^2+
      \sum_{j=1}^2 \|\Delta_{w_j} G\|_2^2\le C T^2 R^6.          \tag{NS5}
\]

For positive dyadic integers \(r\), put \(\mathcal B_r=\{u\in\mathbb Z^2:|u|_\infty\le r\}\). By Fourier orthogonality,
\[
  \sum_{r\ {\rm dyadic}} \frac1r
      \frac1{|\mathcal B_r|}\sum_{u\in\mathcal B_r}
              \|\Delta_u^w\nabla_x G\|_2^2
                      \le C T^2 R^6,                             \tag{NS6}
\]
where \(\nabla_x\) lists the two first forward differences in \(x\), and \(\Delta_u^w\) takes the difference at shift \(u\) in \(w\). Indeed at frequencies \((\xi,\tau)\in[-\pi,\pi]^4\), the dyadic sum multiplying the \(x\)-gradient symbol is at most \(C\sum_r\min(1,r^2|\tau|^2)/r\le C'|\tau|\), splitting at \(1/|\tau|\). The full symbol is bounded by \(C |\xi|^2 |\tau|\le C'(|\xi|^4+|\tau|^2)\), which is dominated by the sum of the symbols in (NS5). This proof uses only finite Fourier polynomials and nonnegative integration for the sum.

### Packing on each transverse slice

At any fixed \((x,w)\) in the box with factor \(1/2\), take \(CT^5\le r\le R^2/4\). For \(u\in\mathcal B_r\) the values \(a(x,w+u)\) lie in a box of width \(O(T)\) in each coordinate, and \(F(x,w+u)\) lies in an interval of length \(O(Tr)\) by (NS4). The number of these states satisfying \(|b(x,w+u)-b(x,w)|\le H\), for \(H\ge1\), is therefore at most
\[
                             C' T^2 H^2 Tr.
\]
For a fixed horizontal pair \((a,b)\) the constraint on \(F\) leaves only \(O(Tr)\) central possibilities. Use the horizontal lattice count and bounded point multiplicity. At \(H=\eta\sqrt{r/T^3}\), with small fixed \(\eta>0\), this is less than half of \(|\mathcal B_r|\). Choose the lower threshold \(CT^5\) large enough that \(H\) exceeds four times the \(CT\) error in comparing \(\nabla_x G\) with \(-b\) on this inner region. This proves
\[
          \frac1{|\mathcal B_r|}
             \sum_{u\in\mathcal B_r}|\Delta_u^w\nabla_x G(x,w)|^2
                                          \ge c r/T^3 .
\]
Summing over the \(\gtrsim R^6\) starting points and using (NS6) gives at most \(C T^5\) dyadic integers in the indicated interval. Thus \(\log R\le C'(T^5+\log T)\), also when that interval is empty. This proves (NS3). \(\square\)
