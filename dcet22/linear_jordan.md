# LJ. The maximal normal Jordan block is impossible

## 1. An improved unconditional growth bound on singular geodesics

Work in the full-rank-at-one-point, all-order high-time-rank regimes described in [LQ](linear.md). In particular a finite list here gives obstructions only below its rational time rank. At every fixed nonzero state the kinetic flow has the analytic linearized reduction [AG6](../dcet21/audit_gd.md) with a nilpotent Hamiltonian generator \(N\). The canonical normal Jacobi space has dimension \(2d-2\) and is invariant by [AN2](../dcet21/audit_ag5.md). The radial block is the ordinary two-dimensional shear.

**Theorem LJ.** For \(d\ge3\), the normal nilpotent generator cannot be a single Jordan block. In particular for every nonzero Jacobi datum at any fixed geodesic the norm of its position and velocity pair is comparable in both time directions to \((1+|t|)^j\) with
\[
                 0\le j\le \max(1,2d-5).                       \tag{LJ1}
\]
If the actual orbit torus has dimension \(s\), retain also the bound \(j\le 2(d-s)+1\) of AN2. The constants may depend on the orbit and datum. The upper bound in (LJ1) holds with a common constant on the full unit sphere of data over one orbit closure.

Thus **all** Jacobi data on any one geodesic of a three-manifold have at most linear growth, even on a trajectory lying entirely in the singular set. In dimension four the previously possible powers four and five are excluded. The later [LW4](linear_weights.md) narrows the remaining superlinear case to the normal block list \((4,1,1)\) with a nonseparating critical hypersurface. The proof uses the eigenfunction condition on the original letters, in addition to their finite-frequency geodesic signals and the nilpotent reduction. There is no assumption of local homogeneity, point separation or finite complex fibers. The two-dimensional linear bound already follows from AN2.

## 2. A nilpotent weight calculation

Let \(n=2l-1\), \(l\ge2\). Take one nilpotent Jordan chain \(e_0,\ldots,e_n\) with \(Ne_i=e_{i-1}\) and \(Ne_0=0\) in a real symplectic vector space \(E\), with \(N\) in the symplectic Lie algebra. Let \(x_i\) denote the linear coordinate functions in this basis and give them weights
\[
                       \operatorname{wt}(x_i)=n-2i .
\]
On homogeneous polynomials the derivation of \(p(e^{tN}v)\) at \(t=0\) is \(D x_i=x_{i+1}\) for \(i<n\), \(D x_n=0\). Thus \(D\) lowers the weight by two. Define the raising derivation \(U x_i=i(n-i+1)x_{i-1}\) for \(i>0\), \(U x_0=0\), and \(H=[U,D]\). Direct calculation gives \(H x_i=(n-2i)x_i\), \([H,U]=2U\), \([H,D]=-2D\). On any fixed homogeneous degree there is a positive inner product with \(U=D^*\): on the linear variables choose orthogonal squared norms \(c_0=1,\ c_{i+1}=(i+1)(n-i)c_i\), and on monomials use squared norm \(\alpha!\prod c_i^{\alpha_i}\).

These spaces split orthogonally into finite strings \(v,Dv,\ldots,D^h v\) starting at \(Uv=0,\ Hv=hv\). Indeed choose a maximal weight vector, necessarily killed by \(U\), and use
\[
                      U D^a v=a(h-a+1)D^{a-1}v .
\]
The norm recursion shows \(h\ge0\) and the last nonzero term is \(D^h v\). Orthogonal complements are invariant under \(U,D,H\), proving the decomposition by induction. The string weights are \(h,h-2,\ldots,-h\).

It follows that a homogeneous polynomial \(p\) with \(p(e^{tN}v)\) of time degree at most \(k\) for all \(v\) has **no weight larger than \(k\)**. Indeed \(D^{k+1}p=0\), and a weight \(a>k\) in a string of highest weight \(h\ge a\) has at least \((h+a)/2>k\) further lowerings. Weight spaces of the kernel split because the lowering degree is fixed.

We will also need the following refinement for a quadratic \(Q\) satisfying \(D^3Q=0\). The weight-two part of \(Q\) lies in the highest weight space of strings with \(h=2\). The weight-zero part lies only in strings with \(h=0,2,4\). In this quadratic representation all weights are even. The multiplicity of a highest weight \(h\ge0\) is the difference of the dimensions at weights \(h\) and \(h+2\). The numbers of unordered pairs \(0\le i\le j\le n\) with \(i+j=n,\ n-1,\ n-2,\ n-3\) are \(l,l,l-1,l-1\), respectively. Hence there is just one string with \(h=2\) and none with \(h=0,4\). Its highest vector can be represented by
\[
                   Q_+(v)=\sum_{i=0}^{n-1}
                        (-1)^i(i+1)(n-i)x_i x_{n-1-i}.
\]
Applying \(U\) gives zero by pair cancellation. Its coefficient on \(x_0 x_{n-1}\) is nonzero. Applying \(D\) gives
\[
                   Q_0(v)=\sum_{i=0}^{n}
                         (-1)^i(n-2i)x_i x_{n-i}.
\]
Thus the weight-two and weight-zero parts in the kernel are separately multiples of \(Q_+\) and \(Q_0\), respectively. The two multiples need not be related.

The symplectic pairing obeys
\[
           \Omega(e_i,e_j)=0\quad(i+j<n),\qquad
           \Omega(e_i,e_{n-i})=(-1)^i b,\quad b\ne0 .
\]
This follows from \(\Omega(Nv,w)=-\Omega(v,Nw)\) and nondegeneracy. No normalization of higher antidiagonals is needed. In particular \(E_+=\operatorname{span}\{e_0,\ldots,e_{l-1}\}\) is Lagrangian. Its weights decrease from \(2l-1\) to one.


## 3. Comparing the first two variations

Assume for contradiction that the normal block is one chain of length \(2l=2(d-1)\). Fix a unit speed initial state \(w\) and write \(w_t=(\gamma(t),\dot\gamma(t))\). By AG6 and AN2, on the normal Jacobi data,
\[
               d_w G^t=R(z_t)e^{tN},\qquad z_t=e^{it\omega}
\]
with \(R\) analytic, symplectic and mapping the normal space at \(w\) onto the normal space over the target state. The dense phase translation maps to the actual state torus. The latter properties of the frame hold everywhere by continuity from its values along the trajectory, using the radial-normal splitting. Write \(R(z_t)v=(B_t v,C_t v)\) in the horizontal-vertical Jacobi representation. Choose the sign of the symplectic form so
\[
              \Omega(u,v)=\langle B_tu,C_tv\rangle
                                    -\langle C_tu,B_tv\rangle.
\]
The matrices at a general phase \(z\) are denoted by \(B_z,C_z\). Their target spaces vary with \(z\), but every scalar contraction below is a continuous function on the fixed phase torus.

At a dense open set of times the map \(B_t:E_+\to\dot\gamma(t)^\perp\) is invertible. To see this, take the Jacobi fields from \(E_+\). Their position map is \(B_t e^{tN}|_{E_+}\) with the same rank as \(B_t|_{E_+}\). At a singular time take a basis of the evaluation kernel and extend it to a basis of \(E_+\). The derivatives of fields in the kernel are independent by uniqueness for the Jacobi equation, and they are orthogonal to the positions of all fields from \(E_+\) by the zero Wronskian. Expand the determinant in a parallel frame at that time. The first nonzero term has power the dimension of the kernel and coefficient the determinant of the independent derivatives and complementary positions. Thus singular times are isolated. At a nonsingular time the vertical part \(C_t|_{E_+}\) is \(S_tB_t|_{E_+}\) for a self-adjoint \(S_t\), by the same Wronskian identity.

Take a real centered eigenletter \(f\) and write \(F(t)=f(\gamma(t))\). Its first state derivative on a normal datum \(v\) is
\[
                        df_{\gamma(t)}(B_t e^{tN}v).
\]
By AG1 it is bounded by \(C_v(1+|t|)\). At **every fixed phase** \(z\) the expression \(df_{\gamma_z}(B_z e^{T N}v)\) as a polynomial in \(T\) therefore has degree at most one. The proof is to divide by its highest power and take arbitrarily late returns to each phase, then descend the powers. Since \(E_+\subseteq\operatorname{im}N^2\) for \(l\ge2\), invertibility at nonsingular times implies \(df_{\gamma(t)}|_{\dot\gamma(t)^\perp}=0\), extending to all times by continuity. In particular the gradient there is \(F'(t)\dot\gamma(t)\).

Take any fixed normal input \(v\) and vary \(w\) smoothly through unit states with derivative \(v\). Let \(J(t)\) be the variation field and \(K(t)\) its second covariant variation in the variation parameter. The first variation is normal for all \(t\), and the identity
\[
                  \langle K(t),\dot\gamma(t)\rangle+
                              \langle J(t),J'(t)\rangle=c_v
\]
holds with constant \(c_v\) depending only on the initial variation. Indeed along each family member its variation field has constant tangential component by the unit-speed condition, and differentiating this identity in the variation parameter gives the formula. The second derivative of \(f\) along the resulting variation is therefore
\[
   \operatorname{Hess}f(J(t),J(t))-F'(t)\langle J(t),J'(t)\rangle
                                              +F'(t)c_v .
\]
Here \(J'\) is the covariant derivative in time. The expression is \(O_v((1+|t|)^2)\) by AG1. The last term is bounded. At each phase put
\[
     Q_z(v)=\operatorname{Hess}_{\gamma_z} f(B_zv,B_zv)
                           -F'_z\langle B_z v,C_z v\rangle ,
              \qquad F'_z=df_{\gamma_z}(\dot\gamma_z).
\]
The same polynomial identity argument gives \(D^3 Q_z=0\) for every phase. It is enough to take finitely many inputs recovering all quadratic coefficients by polarization.

Fix now a nonsingular time and abbreviate \(Q=Q_{z_t}\), using also \(Q\) for its polarized bilinear form. By Section 2 its restriction to \(E_+\) can have only the term in \(x_{l-1}^2\), since any other term there has weight larger than two. In particular for \(0\le i\le l-2\),
\[
     \operatorname{Hess}f(B_t e_i,B_t v)
                      =F'(t)\langle C_t e_i,B_t v\rangle
                                        \qquad(v\in E_+).
\]
Here \(S_t\) is self-adjoint. As \(B_tE_+\) is the full normal space, the displayed equality holds for every normal input \(v\in E\). Substitution gives
\[
                  Q(e_i,v)=-\tfrac12 F'(t)\Omega(e_i,v)
                                       \qquad(0\le i\le l-2).      \tag{LJ2}
\]
Taking \(i=0,\ v=e_{n-1}\) gives zero. This kills the coefficient of the unique possible weight-two term \(Q_+\). It also kills the last remaining term on \(E_+\times E_+\). Hence (LJ2) holds for **all** \(0\le i\le l-1\). Compare the entries with \(v=e_{n-i}\). On the right they are \(-F'(t)(-1)^i b/2\). On the left the weight-zero term is a multiple of \(Q_0\) from Section 2, giving values proportional to \((-1)^i(n-2i)\). Taking \(i=0,1\) forces \(F'(t)=0\) and the multiple to vanish. This comparison also works at \(l=2\), where the intermediate elimination of the weight-two term was necessary.

We conclude that \(F\) is constant, \(df=0\), and the normal Hessian is zero along \(\gamma\), by continuity from nonsingular times. All Hessian components involving the velocity vanish as well, by differentiating the vanishing gradient along \(\gamma\). The eigenfunction equation now gives \(f=0\) along \(\gamma\) because its eigenvalue is positive.


## 4. Higher jets exclude the last possibility

Take the least \(k\ge3\) for which some order-\(k\) position derivative of \(f\) is nonzero somewhere along \(\gamma\). Such an order exists since the analytic eigenletter is nonzero on the connected manifold. All lower derivatives vanish along the entire orbit and its closure. The order-\(k\) tensor is therefore intrinsic, symmetric, and annihilates the velocity in any one of its slots by differentiation of the preceding zero tensor along the trajectory. Moreover it is trace free by differentiating the eigenfunction equation \(k-2\) times. All terms involving derivatives of the metric coefficients multiply lower derivatives of \(f\), hence vanish. The trace is entirely in the normal variables.

Define the homogeneous polynomial \(P_z(v)=(\nabla^k f)_{\gamma_z}(B_z v,\ldots,B_z v)\). Differentiating the position signal at the initial state \(k\) times in any normal direction uses only its first position differential by vanishing of the lower target derivatives. Thus \(P_{z_t}(e^{tN}v)=O_v((1+|t|)^k)\) by AG1. Taking returns as before gives \(D^{k+1}P_z=0\) at every phase. By the weight bound of Section 2 its restriction to \(E_+\) is a multiple of \(x_{l-1}^k\), because every other monomial on this Lagrangian has strictly greater weight than \(k\). At a nonsingular time \(B_t\) carries \(E_+\) isomorphically onto the normal space. The normal polynomial of the jet is a \(k\)-th power of one real linear form up to a scalar. Such a polynomial with \(k\ge2\) cannot be nonzero and trace free in a positive definite metric. Indeed its trace is proportional to the squared norm of the form times its \((k-2)\)-nd power. Therefore this jet vanishes at every nonsingular time and hence everywhere on the orbit, a contradiction.

Finally, a nilpotent element of the symplectic Lie algebra on a \(2l\)-dimensional space cannot have largest Jordan block \(2l-1\) when \(l\ge2\). For an odd block of this size write \(e_0=N^{2l-2}e_{2l-2}\). It pairs to zero with every lower member of the chain by skew adjointness, with the top member by skew symmetry and even exponent, and with the one-dimensional remaining zero block by skew adjointness. This contradicts nondegeneracy. The largest remaining normal block thus has size at most \(2l-2\). Its power bound is \(2l-3=2d-5\). Adding the compulsory radial block proves (LJ1) and all asserted uniformity within each orbit closure. \(\square\)

## 5. What the proof uses and leaves open

The two independent geometric inputs are the finite-frequency linear bound on state derivatives of the measured letters and the symplectic polynomial reduction [AG6](../dcet21/audit_gd.md). The eigenvalue equation on the base is needed to exclude the final pure power of a normal covector. The highest nonzero jet need not come from the entire gradient algebra, since a single nonconstant real eigenletter suffices for this contradiction. No global comparison of the constants on different phase tori is used. In higher dimensions a shorter Jordan chain can leave additional normal directions of smaller weight. The trace-free argument on the whole normal space then requires extra input, since restriction to a proper subspace need not preserve harmonicity.
