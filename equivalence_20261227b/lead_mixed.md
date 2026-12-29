# Sharp mixed five-observation growth at three independent times in dimension four

## 1. The range and the conclusion

Take integer \(d\ge3,r\ge2\) satisfying
\[
                             d(r-1)>2r .                         \tag{MA1}
\]
Fix scales \(2/d<\beta_-<\beta_+<1-1/r\), and allow the positive lists of rational rank \(r\) satisfying the mixed-sum covering condition of the input lemma below. This class includes the \(r\) numbers \(1,2^{1/r},\ldots,2^{(r-1)/r}\) and almost every positive list of length \(r\), by [J, Sections 5–6](five_joint.md) with the present range of \(\beta\). Only a finite, fixed list is ever used in a comparison.

**Theorem MA.** In a nonempty open set of smooth metrics on the \(d\)-torus, a residual subset has the following property, simultaneously over the indicated lists of rank \(r\). The normalized first positive eigenprobe and the unit already force, in any common reversible bounded-probe comparison through five observations with positive mixed gaps, the bound
\[
         \limsup_{D\to\infty}
          \frac{|B_D(o)|}{D^{r+1}(\log D)^{1-\epsilon}}=\infty
                              \qquad(\epsilon>0)                 \tag{MA2}
\]
at every site \(o\). Assume the probe has the correct eigenvalue at each step and there is an upper gap at the stationary eigenvalue for at least one step. Both hold under identification of complete cutoffs. Balls refer to the union of the support graphs. The statement for either sign of the first eigenprobe is the same.

It follows that the **sharp universal minimum is \(r+2\) in dimension four for every \(r\ge3\)**, by the matching [upper construction MD](mixed_device.md). One may take the complete cutoff through just the first positive energy, or enlarge it through a finite point-embedding band. These are worst-case minima over targets and time lists at fixed rank. In particular three independent prescribed times can require five Euclidean dimensions through order five. For \(r=2\) in dimension four the strict inequality in (MA1) fails. In dimensions at least five this proof also gives a lower bound of four at \(r=2\).

The earlier product proof [J](five_joint.md) used three independent weighted coordinates on a four-torus, giving separated energy windows once \(r\ge4\). The point of the new proof is to use all \(d\) dimensions for the input count and to test the outgoing products simultaneously on an entire growing spectral subspace. The latter step does not require the fixed metric to be a product, have a finite symmetry, or have simple high spectrum at the finite stage.


## 2. Input and output requirements at one scale

Use [MV](mixed_volume.md) and [its analytic transfer](mixed_volume_transfer.md). Work in its nonempty full open set of cometrics \(\mathcal U\) with simple first energy and Morse first eigenfunction. Shrink the neighborhood within itself whenever needed to fix the sign by testing against the central eigenfunction. The synthetic times are \(t_{E,i}=T_E(1+i/R)\), \(T_E=R/E\), \(0\le i<R\), on a fixed geometric progression of energy scales \(E\) between \(R^{\beta_-}\) and \(R^{\beta_+}\). Require the coefficients on each scale to have the vanishing moments of MV, in particular zero sum. Take
\[
       H_R=\log\log R,\quad S_R=R H_R,\quad
       N=\lceil \exp(R^{1/3})\rceil,\qquad
       m_N=\lfloor N^{1/16}\rfloor .
\]
Use only large \(R\). The letters \(R,N\) in this proof are independent of the indexing convention of JW.

We prove density of the following simultaneous tests in the sense of arbitrarily large successful \(R\). Write \(L\) for the current smooth Laplacian, \(K_t=\exp(-tL)\), \(f\) for the normalized first probe. All singular values refer to the present probability volume.

1. In the restricted coefficient space above, at least \(c R\log R\) singular values of the map \(d\mapsto\sum d_{E,i}K_{t_{E,i}} f^2\) exceed \(e^{-C S_R}\), with fixed \(c>0,C<\infty\).
2. There is an energy cut \(B_R\in(R^2,2R^2)\) off the spectrum such that on the span \(V_R\) of the eigenfunctions with energies in \((0,B_R)\), every one of \(m_N\) disjoint output energy windows \(\mathcal I_j\subset(N^2/2,5N^2)\) satisfies
\[
    \sigma_{\min}(\mathbf1_{\mathcal I_j}(L)M_f|_{V_R})>
                                      e^{-R^{1/2}},\qquad
    \frac{\|\mathbf1_{\mathcal I_j}(L)M_f|_{V_R}\|}
      {\sigma_{\min}(\mathbf1_{\mathcal I_j}(L)M_f|_{V_R})}
                                      <e^{R^{1/4}} .              \tag{MA3}
\]
Window endpoints are off the spectrum and positive gaps separate their closures.

These are open conditions for each fixed \(R\). Use the same cut and endpoints after a small metric change, and continuity of finite off-spectrum projections, heat and the normalized first eigenfunction. The estimates below allow \(c,C\) to be fixed on \(\mathcal U\) by MV. An alternative with locally varying constants uses countably many smaller open balls with their own constants, as in [SW](surface_fifth_windows.md).


## 3. One set of packets tests a growing subspace

Fix any background in \(\mathcal U\). For each \(R\) start with the determinant approximant of MV at \(H_R\). Call this the base metric \(g_0\) in the calculations below. These bases converge smoothly to the chosen background. Constants may depend on the background but remain bounded along its sequence. All estimates denoted \(R^{O(1)}\) below have fixed exponents, independent of \(R\) on this sequence. For density in a prescribed neighborhood, the differentiability orders involved may be fixed after that neighborhood has been chosen.

### Transverse directions covering the manifold

In a coordinate box put \(A=\sqrt{\det g_0}\,g_0^{-1}\), a contravariant density, and \(\mathcal J(A)=(\det A)^{-1/(d-2)}A\). This use of \(A\) is local to the density calculation, whereas MV uses a cometric. The derivative of \(\mathcal J\) is an isomorphism on symmetric matrices. At a point choose an orthonormal coframe. For each elementary symmetric matrix choose a direction \(p\) on which its column is zero, possible in \(d\ge3\). Use a separate coordinate box for this test constructed by signed distance to a small oriented hypersurface with that normal at the center, extending the other coordinates by the normal flow. Thus \(g_0^{pp}=1\) on that box. Write \(y_\nu\) for this distance, \(B_\nu\) for the constant elementary density matrix in the corresponding coordinates, and \(\chi_\nu\) for a cutoff supported in the box and equal to one near the center. The finite collection of derivatives \(D\mathcal J_A(B_\nu)\) spans all cometrics at the center and still spans on a smaller neighborhood. Take a finite covering by such smaller neighborhoods. By continuous dependence of normal coordinates and the finite covering on the base metric, this can be done with fixed test count \(b\) and uniformly bounded derivatives at every fixed order along the convergent base sequence.

Consequently, for real covectors \(\alpha,\beta\), pointwise with respect to \(g_0\),
\[
     c_0 |\alpha|^2|\beta|^2\le
       \sum_{\nu=1}^b
       |\chi_\nu D\mathcal J_A(B_\nu):(\alpha\odot\beta)|^2
                    \le C_0 |\alpha|^2|\beta|^2 .               \tag{MA4}
\]
Use the tensor norm of the symmetric product and compactness. All local density variations extend by zero from their supports as tensors with the correct density law. These boxes may overlap. We use separate frequencies inside each output window to distinguish the tests.


### Perturbation and coarse regularity bounds

Put \(Q_N=\lfloor N^{1/2}\rfloor\) and \(\xi_{j,\nu}=N+((j-1)b+\nu)Q_N\). These frequencies stay between \(N\) and \(2N\). Vary the global density by
\[
        A_s=A+s\eta\sum_{j,\nu}\chi_\nu B_\nu
                                   \cos(\xi_{j,\nu} y_\nu),
          \qquad \eta=N^{-a+1/4},\quad 1\le s\le2.                \tag{MA5}
\]
Choose an even integer \(a>d/2+12\) exceeding also the orders in the desired neighborhood and the fixed norms needed in the determinant transfer, by at least four. In particular (MA5) defines a small holomorphic packet perturbation for \(|s|\le16\) in those norms, through the analytic density-to-cometric formula at positive determinants. Write \(L_s,f_s\) for the new step generator and normalized first eigenfunction for real \(s\).

The coefficients of \(L_s-L_0\) in any fixed atlas have \(C^j\) bounds \(O_j(\eta m_N N^j)\) for \(0\le j\le a-1\). In the divergence of the perturbation, the derivative on a cosine is exactly zero because the \(p\)-column of its own tensor vanishes. Divergence of a contravariant two-density in a different chart adds order-zero terms in that density to the first-derivative expression. Equivalently the highest derivative on the phase vanishes by the invariant contraction \(B_\nu\,dy_\nu=0\). The remaining volume factor depends only on the density and introduces no derivative of order \(j+1\). Thus coefficients are uniformly controlled through \(a-1\), since \(\eta m_N N^{a-1}=O(N^{-11/16})\). The same estimates give small changes through the desired orders of the metric. In particular \(f_s\) is uniformly Morse by low-order convergence and simplicity.

Take any real \(v\) of unit norm, mean zero, with spectral support through \(2R^2\) for \(L_s\). Then \(v,L_s v,f_s,L_s f_s\) are bounded by \(R^{O(1)}\) in \(H^{a+1}\), by successive elliptic estimates. For precision use \(\|w\|_{H^{j+2}}\le C_j(\|L_s w\|_{H^j}+\|w\|_2)\) through \(j=a-1\) as in FW. This follows by differentiating the uniform order-two estimate in fixed charts and absorbing one fewer derivative. The last odd derivative uses the energy estimate. Arbitrary fixed powers of \(L_s\) on the inputs are polynomially bounded in \(R\) in \(L^2\) by their spectral cuts.


### Quantitative detection and spectral localization

Let \(T_\nu=\chi_\nu D\mathcal J_A(B_\nu):(df_s\odot dv)\) and \(W_{j,\nu}=T_\nu\cos(\xi_{j,\nu}y_\nu)\). The amplitudes have \(C^4\) norms bounded by \(R^{O(1)}\). We have uniformly
\[
                  \sum_\nu\|T_\nu\|_2^2\ge R^{-O(1)} .           \tag{MA6}
\]
Indeed the Poincaré inequality gives \(\|dv\|_2\ge c\) by the uniform first gap of the bases and their perturbations. The \(C^1\) bound of \(v\) shows that the union of balls of radius \(R^{-B}\) about the finitely many critical points of \(f_s\) contains less than half the gradient mass for a sufficiently large fixed \(B\). Off these balls \(|df_s|\ge c'R^{-B}\) by uniform Morse nondegeneracy and a positive lower bound on the complement of fixed critical neighborhoods. Apply (MA4), using uniform comparability of the base and perturbed norms.

Take disjoint narrow intervals centered at \(\xi_{j,\nu}^2\) with half-width \(N^{3/2}/4\), and let \(\mathcal I_j\) be the enclosing interval for each group of \(b\) consecutive tests. Alter endpoints by less than one to avoid spectrum. Denote the narrow projections by \(Q_{j,\nu}\) and the group projections by \(\Pi_j\). Integration by parts in \(y_\nu\) against the double frequency yields
\[
         \|W_{j,\nu}\|_2^2=\tfrac12\|T_\nu\|_2^2+
                                     O(R^{O(1)}/N).
\]
Moreover \(\|(L_s-\xi_{j,\nu}^2)W_{j,\nu}\|_2\le N R^{O(1)}\). This follows by differentiating the product and using the unit-speed condition for the base metric. Its error in the perturbed metric is \(O(\eta m_N)\), much less than \(N^{-1}\). Spectral calculus gives
\[
 \|(I-Q_{j,\nu})W_{j,\nu}\|_2\le R^{O(1)}N^{-1/2},\quad
 \|Q_{j,\nu}W_{j',\nu'}\|_2\le R^{O(1)}N^{-1/2}
                              \quad ((j',\nu')\ne(j,\nu)).
\]
The total error over all \(b m_N\) tests is smaller than every negative power of \(R\). For a lower bound at each \(j\) use the individual projection of a test attaining the largest norm in (MA6). For the upper bound, terms of another group have the same small estimate on \(\Pi_j\) because their centers have distance at least a constant times \(N^{3/2}\) from that interval. There are only \(b\) terms of the group itself. Thus
\[
                 R^{-O(1)}\le
              \left\|\Pi_j\sum_{j',\nu} W_{j',\nu}\right\|_2
                                      \le R^{O(1)} .             \tag{MA7}
\]


Use the product rule as in [SW](surface_fifth_windows.md),
\[
      L_s(f_s v)=B_s-2s\eta\sum_{j,\nu}W_{j,\nu}+E_s,\qquad
      B_s=(L_sf_s)v+f_sL_s v-2g_0^{-1}:(df_s\odot dv).
\]
The Taylor remainder has \(L^2\) norm \(O(R^{O(1)}\eta^2m_N^2)\). The unperturbed coefficients in \(B_s\) have uniformly bounded derivatives through order \(a\) by the smooth convergence of the bases. Hence \(\|B_s\|_{H^a}\le R^{O(1)}\). Since \(a\) is even, \(\|L_s^{a/2}B_s\|\le R^{O(1)}\) by using coefficient derivatives only through \(a-2\). Thus \(\|\Pi_j B_s\|\le N^{-a} R^{O(1)}\), negligible compared with \(\eta R^{-O(1)}\). Combining these bounds with (MA7) and the window energies gives
\[
           \eta N^{-2}R^{-O(1)}
             \le\|\Pi_j(f_s v)\|_2\le\eta N^{-2}R^{O(1)} .
\]
Here and in (MA6)–(MA7), a lower bound \(R^{-O(1)}\) means a positive constant times \(R^{-C}\) for some finite fixed \(C\). These uniform bounds give (MA3) for every \(s\in[1,2]\) for all sufficiently large \(R\), with any admissible choice of cut.

### Obtaining both properties

Apply the analytic transfer of the determinant in MV to (MA5). The complex disk stays in the required fixed small coefficient neighborhood for large \(R\). The uniform exponential upper bound for the determinant there and the nonzero lower bound at \(s=0\) imply the same type of lower bound with a fixed change of constant at some \(s\in[1,2]\). This use of analyticity is important since even an extremely small smooth perturbation need not preserve the smallest singular values by direct continuity at the target scale. The resulting metric passes tests 1 and 2 and lies in the prescribed neighborhood.

Intersect over all integer lower bounds for \(R\) the open dense unions of these simultaneous successes. Intersect also with the residual set of [EC](../dimensions_20261227/generic_cyclicity.md) of simple spectra and cyclic squares. The successful metric is fixed from here on. The use of changing metrics in the proof is solely to establish a residual smooth condition.


## 4. Growth from the two tests

Fix the list after choosing the residual metric. The mesh assumption is [VT2](mixed_volume_transfer.md) with \(D_R=R(1+H_R)\), comparable to \(S_R\). In the following proof, \(D\) will instead denote a spatial radius. By test 1 and VT3–VT4, there are \(\ell=\lfloor c R\log R\rfloor\) orthonormal mean-zero vectors
\[
          v_j=\sum_\alpha d_{j\alpha}K_{t_\alpha}f^2,\qquad
                          \|d_j\|_1\le e^{C_1 S_R} ,
\]
using actual mixed sums \(t_\alpha\ge1\). Reduce \(c\) if necessary. On the spectral complement of the cut at \(B_R\) their positive high-energy parts have norms \(O(e^{C_1 S_R-R^2})\). Thus after projection to \(V_R\) the columns have singular values in \([1-o(1),1]\). The small omitted parts after multiplication by the bounded \(f\) have norms negligible relative to (MA3). Consequently the matrix \(Y^{(h)}\) with columns \(\Pi_h f v_j\) at each successful window satisfies
\[
       \sigma_{\min}(Y^{(h)})\ge\tfrac12 e^{-R^{1/2}},\qquad
       \|Y^{(h)}\|/\sigma_{\min}(Y^{(h)})\le 3e^{R^{1/4}}.      \tag{MA8}
\]

The scalar square is cyclic at the fixed residual metric. In the comparison let \(U\) be the propagated pair isometry. Just as in (J15),
\[
     P_t U=U K_t,\qquad
            f v_j=U^*\left(g\sum_\alpha d_{j\alpha}P_\alpha g^2\right),
\]
where \(g\) is the identified label, and \(P_\alpha\) one microscopic composition for the sum. Both equations are exact consequences of the fourth and fifth tensors. Put \(D=\lceil A S_R\rceil\) with \(A\) large and fixed for the given model. Truncating the expression inside \(U^*\) to \(B_D(o)\) costs \(O(e^{-c_1D})\) in each column for some \(c_1>0\). This follows from the \(L^\infty\) bound \(e^{C_1 S_R}\|g\|_\infty^3\) and the exponential stationary tail from the one gapped lazy step, as in (J16). Equally the argument applies if \(g\in L^{6+\delta}\), using Hölder as in J.

Choose \(r\) rationally independent steps from the fixed list. The monomials through degree \(D\) in these steps applied to all the evaluation rows of \(B_D(o)\) belong to the row span of \(B_{2D}(o)\). If
\[
                    |B_{2D}(o)|<\ell {D+r\choose r},             \tag{MA9}
\]
then fewer than \(\ell\) base rows can have all these monomial translates jointly independent. The argument of [J, Section 4](five_joint.md) gives a unit direction \(u(\lambda)\in\mathbb R^\ell\) annihilating the projection of the truncated columns at energy \(\lambda\), apart from polynomially many exceptional energies, with polynomial total variation on the remaining intervals. For clarity, maximality gives polynomial relations of degree at most \(D\) for every other row with a nonzero polynomial multiplying that row. Clear all such denominators before taking left null minors of the \(\ell\)-by-base-count numerator matrix. The resulting nonzero polynomial vector and common denominator have degrees polynomial in \(R\) by (MA9). Evaluating at \((e^{-t_i\lambda})_{i=1}^r\) preserves nonzero polynomials as nontrivial exponential polynomials by rational independence. Rolle's theorem bounds the numbers of zeros of the denominators, the vector, and each nontrivial derivative numerator after normalization by fixed powers of \(R\). Between such points the normalized coordinates have variation at most two per coordinate per monotone piece.

There are \(m_N\asymp\exp(R^{1/3}/16)\) disjoint windows. This dominates any polynomial in \(R\) times \(\exp(2R^{1/4})\). Hence on one entire window there is no exception and \(u\) oscillates by less than \(\exp(-2R^{1/4})\). Subtract its exact energy-wise relations from the fixed direction at any point of this window. Orthogonality and the truncation error give
\[
    \sigma_{\min}(Y^{(h)})\le
           e^{-2R^{1/4}}\sqrt{\ell}\,\|Y^{(h)}\|
                           +O(\sqrt{\ell}e^{-c_1D}).
\]
This contradicts (MA8). Thus (MA9) fails for all sufficiently large successful \(R\), yielding
\[
             |B_{2D}(o)|\gtrsim D^{r+1}\log D/\log\log D
\]
along this sequence, with a positive constant possibly depending on the comparison. This proves (MA2) and the theorem by Euclidean packing. \(\square\)
