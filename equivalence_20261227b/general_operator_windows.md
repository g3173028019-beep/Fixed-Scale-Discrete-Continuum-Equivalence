# A full extra growth power for analytic metrics with one fixed first-band embedding

This note uses [the spectral estimate OC](general_operator_cut.md) to obtain an intrinsic sufficient condition for strict growth above the differential rank. The condition tests the action of **one observed multiplier** between well-separated parts of the reached heat spectrum. The application is a family of analytic metrics on \(\mathbb T^d\), \(d\ge4\), for which the entire first-band subspace, its restricted heat, the stationary volume and the algebraic image of the eigenfunction embedding are fixed throughout. The argument does not rely on splitting a generic simple spectrum.

## 1. Results

Let \(K=e^{-\tau L}\) be the heat step on a closed connected smooth \(d\)-manifold with probability volume. Observe a finite smooth band containing the unit whose differentials span every cotangent space. Work on its reached space \(\mathcal H\), where the operators \(L\) and \(M_f\) of the observed letters are intrinsically recoverable from all strictly positive-gap words. A comparison is a stationary countable positive-mass model with reversible step, bounded representatives and a common unital identification preserving the band action and all those words. The atomic rows are \(h_x=U^*(\mathbf1_x/\pi_x)\). No assumption on hidden spectrum is needed for a connected comparison.

**Theorem OW.** Suppose the spectral test of Section 2 holds at arbitrarily large integer \(R\). Then for every center \(o\) of a connected comparison,
\[
                       \limsup_{D\to\infty}
                           \frac{|B_D(o)|}{D^{d+1}}>0 .           \tag{W1}
\]
In particular every separated Euclidean placement with bounded jumps requires \(n\ge d+1\). All spectral windows in the test concern the smooth-side operator in the reached representation. They are not additional observations.

**Theorem OW4.** Take \(d\ge4\), \(x\in\mathbb T^{d-1}\), \(y\in\mathbb T\), all coordinates of period \(2\pi\). Fix \(0<\epsilon<1/2\). Use the cometric
\[
     g_u^{-1}=\operatorname{diag}(G(u(y)), I_{d-4},1),\qquad
     G(u)=
       \begin{pmatrix}
          1&\epsilon\cos u&\epsilon\sin u\\
          \epsilon\cos u&1&0\\
          \epsilon\sin u&0&1
       \end{pmatrix}.                                           \tag{W2}
\]
For \(\rho>0\) put \(\|u\|_\rho=\sum_{k\in\mathbb Z}|\widehat u(k)|e^{\rho|k|}\) and use real \(u\) in the open ball \(\|u-\pi/2\|_\rho<1/4\). A residual set in this Banach-space ball consists of analytic metrics satisfying (W1) at **every fixed \(\tau>0\)** for the complete first band. The metric does not depend on the time selected. The same obstruction holds for any larger complete band.

For every \(u\) in the ball, the real first band consists of \(1\) and the \(2d\) real coordinate phases, with nonconstant energy one. The stationary volume is Haar probability. Thus the common embedded image is the product of \(d\) unit circles with its fixed distribution in these coordinates. For a constant \(u\) this is a flat torus and the minimum is exactly \(d+1\) by [D](../dimensions_20261227/duality_max.md) and the phase lower bound. OW4 is a lower bound for a residual analytic subfamily. It makes no assertion of a matching upper bound for the nonconstant metrics.

## 2. The intrinsic window test and its proof

For arbitrarily large integers \(R\) suppose there are an observed multiplier \(M=M_f\) of uniformly bounded norm, a subspace
\[
              V_R\subset \mathbf1_{[0,2R^2]}(L)\mathcal H,\qquad
                                  \dim V_R\ge c_0 R^d,           \tag{W3}
\]
and \(R\) closed real intervals \(I_1,\ldots,I_R\) with pairwise distances at least \(R^3\), such that
\[
        \sigma_{\min}\!\left(\mathbf1_{I_j}(L)M|_{V_R}\right)
                       \ge e^{-\varepsilon_R R^3}
                 \quad(1\le j\le R),\qquad \varepsilon_R\to0 .    \tag{W4}
\]
The multiplier may be a complex linear combination of a fixed finite observed basis. The minimum singular value means the infimum over unit inputs. These are tests of the reconstructed operators, without a preassigned identification of points.

Fix a center \(o\), write \(E_l=\operatorname{span}\{h_x:x\in B_l(o)\}\), and suppose all its balls are finite. Let \(\Pi_l\) be the orthogonal projection onto \(E_l\), \(D_l=\dim E_l\), and \(b_l=D_{l+1}-D_{l-1}\) for \(l\ge1\). The row relation gives
\[
                \operatorname{rank}[\Pi_l,K]\le2b_l,\qquad
                \operatorname{rank}[\Pi_l,M]\le2b_l .             \tag{W5}
\]
For the first inequality, \(K E_l\subset E_{l+1}\), and \(K\) is self-adjoint. For the second, \(K E_{l-1}\subset E_l\) has dimension \(D_{l-1}\), and both \(M\) and \(M^*\) take it into \(E_l\). Estimate the two crossing ranks separately. This step is the finite-row commutator argument of [LCX](line_continuation_cut.md).

For real \(t\) use the bounded rational function of the fixed heat
\[
             F_t= K(K+e^{-\tau t}I)^{-1}.
\]
The commutator of \(\Pi_l\) with \(F_t\) has rank at most \(2b_l\), by writing \(F_t\) as identity minus a scalar times the inverse and using the exact inverse commutator identity. No estimate of the inverse norm is needed. On the energy axis \(F_t(\lambda)=(1+e^{\tau(\lambda-t)})^{-1}\). For \(I_j=[u_j,v_j]\) put
\[
                 H_j=F_{v_j+R^3/3}-F_{u_j-R^3/3}.
\]
Then \(0\le H_j\le I\), it differs from one on \(I_j\) by at most \(2e^{-\tau R^3/3}\), and it is at most \(2e^{-\tau R^3/3}\) on each other interval. In particular \(\operatorname{rank}[\Pi_l,H_j M]\le6b_l\).

The map \(\mathcal T:\bigoplus_{j=1}^R V_R\to\mathcal H\) given by \(\mathcal T(w_j)=\sum_j H_j M w_j\) has minimum singular value at least \(e^{-\varepsilon_R R^3}/2\) for large \(R\). Project onto the direct sum of the windows. There the difference from the block diagonal map of (W4) has norm at most \(2 R\|M\| e^{-\tau R^3/3}\) by the block bounds. For a sufficiently large fixed \(A>0\) and every integer \(l\in[AR,2AR]\), (C4) of OC gives
\[
               \|(I-\Pi_l)|_{V_R}\|\le e^{-\delta l^3}
\]
once \(R\) is large, since the row spaces satisfy (C2) and have dense union. In \((I-\Pi_l)\mathcal T\) the summed commutator term has rank at most \(6 R b_l\). The remaining sum \(\sum_j H_j M(I-\Pi_l) w_j\) has norm at most \(\sqrt R\|M\|e^{-\delta l^3}\), strictly smaller than the preceding lower singular value. Comparing ranks, or taking a vector in the common kernel of \(\Pi_l\mathcal T\) and the commutator term, gives
\[
                            D_l+6R b_l\ge c_0R^{d+1}.             \tag{W6}
\]
Sum over the indicated \(l\). The sum of \(b_l\) is at most \(2D_{\lfloor2AR\rfloor+1}\), so \(D_{\lfloor2AR\rfloor+1}\gtrsim R^{d+1}\). This proves (W1), and the case of an infinite ball is immediate. The rational filters enter (W6) only through their commutator ranks and the bounded scalar responses.

## 3. The fixed first band

The eigenvalues of the first block of (W2) are \(1,1\pm\epsilon\). Thus the determinant is constant and the normalized volume is flat probability. Only the horizontal block varies with \(y\). The Fourier coefficient at \(k=(k_1,\ldots,k_{d-1})\) in \(x\) therefore carries the one-dimensional operator
\[
             L_k(u)=-\partial_y^2+V_k(u),\qquad
             V_k(u)=|k|^2+2\epsilon k_1(k_2\cos u+k_3\sin u).
                                                                    \tag{W7}
\]
There is no derivative of \(u\). For \(|k|^2\ge2\) every energy is at least \(2(1-\epsilon)>1\). For a coordinate frequency \(V_k=1\), so the lowest energy is one and its \(y\)-eigenfunction constant. For \(k=0\) the first two nonconstant modes are the circle phases. This gives the stated complete band. Its coordinate map is an immersion and separates every point, so the reached space is the whole \(L^2\) by polynomial density and injectivity of the positive heat.

Use the observed multiplier \(M=e^{ix_2}\), meaning multiplication by that function. It sends sector \(k\) to sector \(k+e_2\) without changing the \(y\)-function. In a source sector write \(A=L_k(u)\), \(B=L_{k+e_2}(u)\). Their difference is
\[
                       B-A=(2k_2+1)I+2\epsilon k_1 M_{\cos u}.
                                                                    \tag{W8}
\]
Choose a fixed small \(\sigma>0\) depending on \(d\), and take all \(k\) with every \(k_i\in[\sigma R,2\sigma R]\). There are \(\gtrsim R^{d-1}\) such sectors, \(k_1\ge\sigma R\), and we can arrange \(V_k(u)\le R^2/4\) uniformly in this family. For every \(B_R\in[R^2,2R^2]\) put \(P_k=\mathbf1_{[0,B_R]}(A)\). By the min-max principle on the free circle modes, \(\dim P_k\ge cR\). Their orthogonal sum furnishes the subspace of (W3).

## 4. Fourier estimates for the unperturbed sectors

Fix any real trigonometric polynomial \(u_0\) in the open ball of Theorem OW4. A key property is that \(\cos u_0,\sin u_0\) extend to every fixed complex strip. Their Fourier coefficient norms with weight \(e^{s|n|}\) are finite for every \(s>0\), for example by the exponential series in the weighted convolution algebra. Let \(A_0=L_k(u_0)\), \(B_0=L_{k+e_2}(u_0)\) and \(N=\lceil R^{5/2}\rceil\). With
\[
          P^0=\mathbf1_{[0,N^2/16]}(A_0),\qquad
          Q^0=\mathbf1_{[N^2/2,\infty)}(B_0),
\]
we have, for every prescribed \(b>0\), uniformly in the selected \(k\) for large enough \(R\),
\[
                      \|Q^0 M_{\cos u_0}P^0\|\le e^{-bN}.        \tag{W9}
\]

Here is the proof with parameter dependence. Fix \(s>0\). Multiplication by either background potential in (W7) has operator norm at most \(C_s R^2\) on Fourier sequences with norm \(\|w\widehat v\|_2\) whenever \(w(n)/w(t)\le e^{s|n-t|}\). This follows from the weighted convolution bound. For a unit eigenvector of \(A_0\) with energy at most \(N^2/16\) use the weight
\[
                    w(n)=\exp(s(|n|-N/3)_+)
\]
truncated above by a constant initially. In its Fourier equation \((n^2-\lambda)\widehat v(n)=-\widehat{Vv}(n)\) the left factor is bounded below by \(cN^2\) in absolute value where \(w>1\). Thus \(\|w\widehat v\|_2\le 1+C_s R^2 N^{-2}\|w\widehat v\|_2\). For large \(R\) this bounds the untruncated weighted norm by two. For a unit eigenvector of \(B_0\) of energy \(\mu\ge N^2/2\) use instead \(w'(n)=\exp(s(4\sqrt\mu/5-|n|)_+)\). The same bound holds since the denominator on this side is at least \(9\mu/25\).

The first weight also bounds multiplication by \(\cos u_0\) with norm \(C_s\). The product of weights is at least \(e^{s(4\sqrt\mu/5-N/3)}\) at every frequency. Thus each corresponding matrix entry is bounded by \(C_s e^{-s(4\sqrt\mu/5-N/3)}\). There are \(O(N)\) low eigenvectors, and at most \(1+2\sqrt t\) eigenvalues up to \(t\) of either operator by nonnegativity of its potential. Summing squared entries, grouping the high ones by integer parts of \(\sqrt\mu\), costs only polynomial factors of \(N\) in front of \(e^{-2s(4/(5\sqrt2)-1/3)N}\). Choose \(s\) sufficiently large in terms of \(b\) first and then \(R\) large. This proves (W9) via the Hilbert–Schmidt bound.

## 5. Analytic perturbations detected in many disjoint windows

Choose \(b_0>2\rho+1\) fixed. For \(1\le j\le R\) use
\[
      N_j=\left\lfloor\left(1+\frac{j}{R+1}\right)N\right\rfloor,
      \qquad \eta=e^{-b_0N},\qquad
      u=u_0+\eta\sum_{j=1}^R\cos(N_j y) .
                                                                    \tag{W10}
\]
The perturbation norm is at most \(R e^{-(b_0-2\rho)N}\) in the fixed Banach space. The energy intervals \(I_j\) centered at \(N_j^2\) of half-width \(N^2/(10R)\) have gaps greater than \(R^3\) for all sufficiently large \(R\). Indeed the successive squared centers differ by at least \(2N(N/(R+1)-1)\), of order \(R^4\). Adjust each endpoint by less than one to avoid the spectrum. Use \(P=P_k\) from Section 3 for the perturbed metric with a common cut \(B_R\in(R^2,2R^2)\) off the spectrum, and \(Q_j=\mathbf1_{I_j}(B)\). We show
\[
               c\eta\|v\|\le\|Q_j M_{\cos u}v\|
                         \le C\eta\|v\|\qquad (v\in P L^2).      \tag{W11}
\]

First the background term satisfies \(\|Q_j M_{\cos u_0}P\|=o(\eta)\). By (W7) the perturbation of each potential in supremum norm is \(O(R^3\eta)\). Spectral separation gives
\[
             \|(I-P^0)P\|+\|Q_j(I-Q^0)\|
                                     \le C R^3\eta/N^2 .
\]
For example \(X=(I-P^0)P\) between the indicated subspaces satisfies \(A_{0,\rm high}X-XA_{\rm low}=(I-P^0)(A_0-A)P\), with spectral gap at least \(N^2/16-2R^2\). The inverse is the integral of \(e^{-tA_{0,\rm high}}(\cdot)e^{tA_{\rm low}}\) over \(t\ge0\), with norm bounded by the reciprocal gap. For the other crossing use \(B\) on \(Q_j\) and \(B_0\) below \(N^2/2\). The asserted background estimate follows from (W9) with \(b>b_0\).

For a unit vector \(v\in P L^2\), (W7) gives \(\|v'\|\le C R\) and \(\|v''\|\le C R^2\). Set \(w_i=(\sin u_0)\cos(N_i y)v\). The smooth fixed factor \(\sin u_0\) is bounded below by \(1/2\). Integration by parts against double frequency gives
\[
   \|w_i\|^2=\tfrac12\|(\sin u_0)v\|^2+O(R/N),\qquad
                   \|(B-N_i^2)w_i\|\le C N R .
\]
The second estimate follows directly by the product rule and the bound on \(V_{k+e_2}\). Spectral calculus gives \(\|(I-Q_j)w_j\|\le C R^2/N\) and, for \(i\ne j\), \(\|Q_j w_i\|\le C R^2/(N|i-j|)\). Thus the total error from other packets is \(O(R^2\log(2R)/N)=o(1)\). The Taylor remainder in \(\cos u=\cos u_0-\eta\sin u_0\sum_i\cos(N_i y)+O(\eta^2 R^2)\) is \(o(\eta)\) uniformly. These estimates give (W11) with no dependence on the unit input.

Finally let \(T=Q_j|_{P L^2}\) be the projection acting directly on the unchanged \(y\)-function. Its equation from (W8) is
\[
            B|_{Q_j} T-T(A|_P+(2k_2+1)I)
                          =2\epsilon k_1 Q_j M_{\cos u}|_P .
\]
Spectral separation and (W11) give \(\|T\|\le C\eta R/N^2\). Applying the equation to a unit \(v\), the subtracted term has norm at most \(C R^2\|T\|=o(\eta R)\) and the right side has norm at least \(c\eta R\). Since \(\|B|_{Q_j}\|\le5N^2\), we obtain \(\|Tv\|\ge c'\eta R/N^2\). In the product space this is precisely the projected output of the phase multiplier. The sectors \(k+e_2\) are distinct and orthogonal, so taking their direct sum yields (W4), for instance with lower bound \(e^{-(b_0+1)N}\). Here \(N=O(R^{5/2})=o(R^3)\).

## 6. Fixing the metric

For fixed \(R\) the property that there are cuts and intervals with strict margins as above and with minimum singular values exceeding \(e^{-(b_0+1)N}\) is open. Keep the same cuts and endpoints in a neighborhood of the tested metric. The finitely many involved spectral spaces and their products vary continuously there by resolvent continuity for bounded perturbations of (W7). In the full torus only finitely many horizontal sectors can meet a bounded energy interval by uniform ellipticity. The dimension in (W3) has a uniform lower bound by the elementary comparison of Section 3.

For each prescribed lower bound on \(R\) the union of these open sets is dense. Indeed approximate a given \(u\) in the weighted Fourier norm by a real trigonometric polynomial in the ball and apply (W10) for sufficiently large \(R\). Their countable intersection is residual by completeness of the ambient weighted Fourier space. All the constructed metric tests are independent of the heat time. Theorem OW now proves OW4 simultaneously for the one-step comparisons at each fixed \(\tau>0\). \(\square\)
