# A local test with one energy per row, without any multiplicity bound

## 1. Resolving the mixed rows

Use one reached Hilbert space \(\mathcal H\), the heat generator \(L\) there, and the observed real centered multiplications \(A_1,\dots,A_b\) at all orders. Use the freely chosen high-rank question of [US](unbounded_signed.md), with a separate obstruction at prescribed times of rank \(r>n\). Denote its minimal dimension by \(n_*\). Here we derive an exact criterion **independent of the time parameter** when the reached spectrum has no superexponentially small gaps. We give an unconditional version as well. The dimension estimates refer to the original graph exponent with no factor for products of auxiliary grids.

For a connected graph \(X\) of polynomial uniform growth let \(Q:\mathcal H\to\ell^2(X)\) be a real isometry. Require one reached energy \(\lambda_x\) per row, including for any extra zero rows (which can receive any energy). Require for a root \(o\) and some \(c,C>0\)
\[
                 |\langle Q^* e_x,1\rangle|\le C e^{-c\,d_X(x,o)}.
                                                                    \tag{P1}
\]
There is no relation between energy and distance. Repetitions of a single level may be infinite.

Consider the following pair of tests, involving matrices of fixed finite propagation. All identities involving matrices with no norm bound are read entrywise on the finite rows.
\[
\begin{split}
 T_p Q=Q A_p,\quad T_p^*Q=B_p Q,\quad
    B_p=B_p^*,\quad \|B_p\|<\infty,\\
 |T_p(x,y)|\le C e^{C\lambda_x}.
\end{split}                                                         \tag{P2}
\]
There is no sign, spectral gap or common bound on the norms of the \(T_p\). The transpose equation is a restriction, and cannot in general be inferred from the first equation. The criteria are independent of the orthonormal basis within an eigenspace. The same \(X,Q\) are required for every \(p\). In particular each finite-radius row condition is a finite vector equation on the recovered data.

**Theorem PP.** Suppose the distinct reached energies satisfy
\[
          \min\{1,\inf_{\mu\ne\lambda}|\mu-\lambda|\}
                              \ge c e^{-C\lambda}.                  \tag{P3}
\]
Let \(\rho_*\) be the infimum of the upper uniform growth exponents of graphs providing (P1)–(P2), infinite for an empty class. Finiteness of \(n_*\) is equivalent to \(\rho_*<\infty\), and \(\rho_*=\zeta\), the unrestricted signed exponent of US. In particular
\[
       \max\{e+1,\lceil\rho_*\rceil\}\le n_*\le\lfloor\rho_*\rfloor+1 ,
                                                                    \tag{P4}
\]
where \(e\) is the maximum rank of the gradient algebra. The lower and logarithmic upper endpoint tests of US apply with the same qualifiers. For prescribed finite time lists these are necessary below time rank, and for a common interval they give existence at sufficiently late times. If \(\rho_*=e\) the answer is exactly \(e+1\).

In the presence of (P3), the requirement on \(B_p\) and \(T_p\) in (P2) may be weakened to the existence of a bounded local symmetric \(B_p\) with \(Q^*B_pQ=A_p\) and a row-exponentially bounded local \(T_p Q=QA_p\) **provided** each energy-pair defect has a uniformly bounded rank and there are polynomially many rows through each energy cutoff. This latter variant gives finiteness but does not claim exponent preservation. It follows from [HF §6](hom_frame.md).

## 2. Necessity without prescribing the directions

Take a successful US test of exponent \(\rho\), with analysis \(J\), bounded diagonal marks \(D_p\) and symmetric finite-propagation operator \(S\) satisfying
\[
                SJ=J T,\qquad S D_p J=J T A_p,\qquad T=e^{-sL}.
\]
The rows have at most \(K\) occupied energies each. For each reached level put \(E_\lambda\) equal to the diagonal indicator of indices whose row has a nonzero component at \(\lambda\), and write \(\Pi_\lambda\) for the energy projection on \(\mathcal H\). Delete empty indices of a level. Duplicate the vertices once per occupied energy, with the corresponding copies of neighboring vertices adjacent and all copies of a single vertex joined. Extra zero rows can be retained once for connectivity. The degree and ball growth change by at most fixed factors. Form
\[
  Q_\lambda=E_\lambda J\Pi_\lambda=J\Pi_\lambda,\qquad
                 Q=(Q_\lambda)_\lambda,\qquad
                 E=(E_\lambda)_\lambda
\]
where the last two displays denote stacks of maps, with zero coordinates outside the indicated support suppressed. Then \(Q\) is isometric, \(E^*Q=J,\ \|E\|\le\sqrt K\) and (P1) holds. For zero rows retained only for connectivity one takes zero in \(E\) there.

For each \(\lambda\), choose a symmetric matrix \(Z_\lambda\) of a common propagation radius with
\[
              Z_\lambda J=J\Pi_\lambda,\qquad
              Z_\lambda D_p J=J\Pi_\lambda A_p ,
              \qquad \|Z_\lambda\|\le C e^{C\lambda}.
                                                                    \tag{P5}
\]
This is the local interpolation identity [F4](../dcet2/lead_frame.md), applied to the signed matrices as in US §4. Take a smooth bump around \(e^{-s\lambda}\) of radius less than half the distance to the other reached heat values and zero. Use \(x^{-2}\) times the bump as the input. The radius can be at least \(c'e^{-C'\lambda}\) by (P3) and the elementary estimate for the difference of exponentials. The fixed finite number of derivatives in the interpolation lemma gives exactly the norm bound. This includes the constant level.

Let \(R\) stack \(E_\lambda Z_\lambda\) over the levels. Though the entries may grow, both row and column supports are uniformly bounded by construction and local finiteness. We have the identities
\[
      RJ=Q,\qquad RD_pJ=QA_p,\qquad R^*Q=J .
\]
For the last one, \(Z_\lambda E_\lambda J\Pi_\lambda=J\Pi_\lambda\) by (P5). Rowwise summation gives \(J\), since only a bounded number of neighbors and labels occur. Define
\[
                   B_p=E D_p E^*,\qquad T_p=R D_p E^* .
\]
All equations of (P2) follow. In particular \(T_p^*Q=ED_p J=B_pQ\); the large entries occur only on the output side of \(T_p\). This proves \(\rho_*\le\zeta\).


## 3. Sufficiency by a positive square on one graph

We do not use any spectral spacing assumption here. Write \(C_p=T_p-B_p\). Then \(C_p^*Q=0\). On \(b+1\) copies of the graph take
\[
 J'=(Q,0,\ldots,0)^\top,\qquad
 W=[I,C_1,\ldots,C_b],\qquad
 S'=W^*\operatorname{diag}(e^{-\tau\lambda_x})W .
\]
Choose \(\tau>2C\) in (P2). The last product is bounded and positive semidefinite by splitting the heat evenly between the two factors and using the uniform degree and entry bounds. Its propagation is uniformly bounded. Take \(D'_p\) with block \(B_p\) at the first copy, identity from it to copy \(p\) and back, and zero elsewhere. Since
\[
             W^*Q=J',\qquad W J'=Q,\qquad W D'_p J'=Q A_p ,
\]
the rows give \(S'J'=J'e^{-\tau L}\) and \(S'D'_pJ'=J'e^{-\tau L}A_p\). These are bounded operator identities. All manipulations before heating concern finite sums per row, and the specified outputs are bounded. In particular we never require \(W\) to act boundedly on the whole space.

Diagonalize the mark protocol by the finite local isometric splitting of [HF §5](hom_frame.md) or [UJ §10](unbounded_channel.md). Each vertex is split among its incident pairs and itself, with a factor of the inverse amplitudes on each two-by-two mark. The resulting block matrices have uniformly bounded norms. Stack the square roots of the positive effects \(I/(2b)\pm D_p^{\rm block}/(2M)\) for a sufficiently large integer \(M\). Compression of the diagonal alphabet \(\pm M e_p\) gives the desired matrices. The step and analysis are lifted by the same isometry. The unit still decays exponentially, since graph powers and fixed copies change the distance estimate only by constants and we retain the old adjacencies. Each row now has at most two energies. This gives a US test at exponent at most \(\rho\), so \(\zeta\le\rho_*\). The argument also preserves logarithmically reduced uniform volumes. Apply US and [H](lead_horizontal.md) for (P4).

## 4. Removing the gap condition by testing finite spectra

Here is an unconditional version which keeps mixed rows. It matters when the ratios between active gaps and heat values can be arbitrarily small. Use a connected graph \(X\) of polynomial uniform growth, condition (P1), and a Parseval frame of rows \(v_x\) with at most \(K\) occupied energies per row. Write \(\mathcal F_x=(v_x,d_p(x)v_x)_{p}\) with the first coordinate \(v_x\) included just once, and \(d_p\) from one fixed alphabet as in US. For any scalar function \(f\) on the reached energies define
\[
                   L_x(f)=(f(L)v_x,(A_p f(L)v_x)_p).
\]
All are well-defined since the input rows have finite spectral support. We require for some finite radius \(l\), positive integers \(m,c\), and \(C<\infty\), **for every real, compactly supported, smooth scalar function \(f\)**,
\[
\begin{split}
 \left|\sum_x\langle\xi_x,L_x(f)\rangle\right|
 &\le C\,\max_{0\le j\le m}\sup_{u\ge0}
                  e^{cu}|f^{(j)}(u)|\\
 &\quad\cdot
    \left(\sum_x|\langle\xi_x,\mathcal F_x\rangle|
        +\sum_{\{x,y\}:0<d(x,y)\le l}
        |\langle\xi_x,\mathcal F_y\rangle+\langle\xi_y,\mathcal F_x\rangle|\right)
                                                                  \tag{P6}
\end{split}
\]
for every finitely supported real vector list. Below we eliminate the scalar function parameter as well.

**Theorem PJ.** The test (P1),(P6) with the bounded spectral row and Parseval conditions gives exactly the signed exponent \(\zeta\), without any gap assumption. In (P6) it suffices to use finite assignments on the occupied levels of each selected list, as specified in Section 5. Each test can use only finitely many energy indices. There is no stochastic step or numerical heat value to fit. This also specifies the geometric information needed for exact sufficiency on a given rooted graph with a uniform positivity condition on the unit column, as in Section 6.

For necessity take any successful US test. From the local symmetric interpolation of F4, to lift \(f(L)\) together with its propagated multiplications use the scalar function
\[
                    \varphi(z)=z^{-2} f(-s^{-1}\log z).
\]
It vanishes near zero for compactly supported \(f\). For a fixed order \(m\) of differentiation in F4, its \(C^m\) norm is bounded by the seminorm in (P6) times a constant, as soon as \(c>(m+2)s\). This follows by differentiating the composition and bounding each factor \(z^{-1}=e^{s u}\). Thus a common propagation bound and the right norm control suffice uniformly over \(f\). Testing its symmetric lift against \(\xi\) gives (P6). Conversely choose cutoffs of \(e^{-(c+1)u}\) identically one on growing initial intervals and supported a unit beyond, with uniformly bounded derivatives of the translated cutoff. Their weighted seminorms are bounded. For each finite list the resulting \(L_x(f)\)'s eventually agree with the ones for \(e^{-(c+1)L}\). Hence (US2) follows exactly. This proves the exponent assertion.


## 5. A finite scalar version with no heat parameter

There is a particularly simple exact substitute for the norm on the first line of (P6). It uses a fixed differentiability bound \(m\) and an integer \(c\). Construct a fixed smooth partition of unity \(\chi_j\) on \([0,\infty)\), supported in \(I_j=[j-1,j+1]\cap[0,\infty)\), \(j\ge0\), with uniformly bounded derivatives, using translates of one nonnegative smooth bump and normalization. For each finitely supported test \(\xi\) let \(F_\xi\) be the finite union of spectral supports of rows at its nonzero indices. Use arbitrary scalar data \(a_\lambda\) on \(F_\xi\), normalized by
\[
  \max_{j\ge0} e^{cj}
       \max_{\substack{\lambda_0,\ldots,\lambda_h\ {\rm distinct}\\
               \lambda_i\in I_j\cap F_\xi,\ 0\le h\le m}}
                    |[\lambda_0,\ldots,\lambda_h]a|\le1,          \tag{P7}
\]
with empty maxima zero. Brackets are ordinary divided differences, starting with the value itself at order zero. Require (P6) with \(L_x(a)\) and with the first-line seminorm there omitted, i.e. replaced by one. Each \(\xi_x\) can have finite energy support, since passage to general vectors follows by norm density. This leaves a countable collection of finite real inequalities for fixed graph, alphabet and frame, by exhaustion. For each finite subproblem the constraints use only the energy numbers, their ordering, the scalars \(e^{cj}\) at integers, and the recovered matrix coefficients. No unknown time or spectral separation estimate enters.

In one direction the mean value formula for divided differences immediately gives (P7) up to a uniform factor from the weighted derivative bound. We give a constructive proof in the other direction. On each \(I_j\) order the finitely many nodes. If there are at most \(m\), use their Newton polynomial of degree at most \(m-1\), with zero polynomial on the empty set. Otherwise work on each interval between consecutive nodes. We need smooth local interpolation on \(I_j\) with every derivative through \(m\) bounded by \(C_m e^{-cj}\).

For each node \(x\) take \(m\) consecutive nodes containing \(x\), obtained by starting with \(x\) and repeatedly adding the nearer of the two neighboring nodes to the current interval, measured by the gap from the interval endpoint. Break ties by the smaller left coordinate of the edge, independent of the starting point. Stop at \(m\) nodes. Write \(P_x\) for their Newton polynomial through degree \(m-1\). For two consecutive nodes \(x<y\) of gap \(g\), either these lists are equal or all the nodes in the two lists lie within distance \(mg\) of \([x,y]\). To see this, on the path of sorted nodes process edges in increasing order of (gap, left coordinate), merging components. Until the edge \(xy\) is processed each side may have taken edges of gap at most \(g\). If neither side can yet fill a list, after taking \(xy\) both lists are eventually determined by the same merged neighborhood unless the union already has more than \(m\) nodes. More explicitly, for each start the growing list exhausts the component of every initial segment of the ordered edges before taking a later edge out of that component. If the component just after processing \(xy\) has fewer than \(m\) vertices both starts exhaust that same interval and then choose identically. If it has at least \(m\), each list stays within that component and uses at most \(m-1\) edges of gap at most \(g\). This gives the assertion.

Across the union of the two lists pass from the first consecutive \(m\)-tuple to the second by sliding one node at a time. For adjacent lists the difference of the interpolation polynomials is a constant times the product of the \(m-1\) common linear factors. Its coefficient in absolute value is bounded by the full width times \(e^{-cj}\) by the divided difference on the \(m+1\) nodes. Hence for \(0\le h\le m\) and \(t\in[x,y]\),
\[
                 |(P_x-P_y)^{(h)}(t)|\le C_m e^{-cj}g^{m-h}.
\]
There are at most \(m\) slides. For \(m=1\) this is the ordinary first difference bound. All individual polynomial derivatives are bounded by \(C_m e^{-cj}\) on \(I_j\) by Newton's formula on a length-two interval.

Patch \(P_x\) to \(P_y\) across that gap by a fixed smooth cutoff of \((t-x)/g\), constant near both endpoints. Differentiating through order \(m\) uses exactly the displayed powers of \(g\), so the interpolant has the required bounds. Use the first and last polynomials on the exterior portions. Combining the interpolants with \(\chi_j\) gives a compactly supported smooth function on the half-line taking precisely the assigned values. Its weighted norm costs a factor depending only on \(m,c\) and the fixed cutoffs. A harmless smooth extension to negative arguments may be used at zero. This proves the equivalence of the finite scalar and smooth tests.

## 6. Exact endpoint with a positive reference vector

There is also a version deciding the integer endpoint when a graph and a vector for mixing are included in the search. Require the graph to admit the proposed \(n\)-placement. Suppose the frame has unit column \(\alpha\) strictly positive, and there is a symmetric nonnegative finite-propagation contraction \(H\) with \(H\alpha=\alpha\) and \(\|H|_{\alpha^\perp}\|<1\). In place of unweighted edge bounds in (P6) allow the positive majorant of a fixed sum of powers \(H^0+\cdots+H^l\) as individual edge weights, also weighting loops. Keep the diagonal alphabet, with no prescribed relation between the marks and the analysis of the observed functions. Then this test is necessary and sufficient in the actual proposed dimension, with no spectral gap hypothesis (P3).

For necessity take an actual model at an infinite set of times with bounded jumps, which can be used also in the free finite-list question by [F](../dcet2/lead_frame.md). Choose a single step in symmetric coordinates and make it lazy to get \(H\). If needed redefine the graph using just this one step, since a single transition has simple stationary eigenvalue, and use the already proved row finiteness from the full common graph. Split into the finite alphabet by convex weights as in US, discarding zero copies. Lift both the original step and the lazy matrix by the split isometry. The lifted lazy matrix keeps its gap, and its powers dominate the lifted original step and its absolute powers up to fixed constants. The local interpolation identity F4 yields exactly the weighted bound, increasing \(l\) if necessary. Exponential decay (P1) follows by the gap on powers, using the common graph with copies.

Conversely weighted scalar duality as in US and the finite test first give a symmetric \(S\) at a time \(s\) with \(SJ=JT\), \(SD_pJ=JTA_p\), dominated by a fixed sum of powers of \(H\). Here \(J\) is the frame analysis, \(T=e^{-sL}\). Alternatively apply the weighted scalar test directly to a smooth function selecting the unit from the reached spectrum. Its lift \(C_0\) obeys \(C_0J=J\Pi_0,\ C_0D_pJ=J\Pi_0 A_p\), with the same kind of domination. Apply it also to \(\chi(u)e^{-\tau u}\) where \(\chi\) vanishes on a small neighborhood of zero and equals one at and above the first nonzero reached energy. For \(\tau\) sufficiently large the seminorm is arbitrarily small. A cutoff at infinity is allowed by the finite formulation. The resulting symmetric lift \(C_+\) has norm less than \(1/4\) and the corresponding nonconstant identities. Then \(C_0 H^N C_0+C_+\) is a signed step at time \(\tau\) satisfying F for large fixed \(N\), by the centered gap and the entrywise domination. Its compression is correct by adjunction and injectivity. Thus F gives the exact conclusion in the same dimension. The reference matrix represents mixing only and has no specified physical spectrum.
