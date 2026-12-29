# One metric for the 16-to-17 band jump and the six-observation chain

**Theorem UC.** Take exactly the surface of [UW](upper_windows.md) with the low splitting of [U4+](upper_four.md), and the same fixed second-factor scale \(\sigma>1\) chosen there. One smooth product and these two consecutive complete bands work simultaneously for every finite positive time list of rational rank \(r\). On the 16-mode band through energy 5, every comparison through six or seven observations satisfies
\[
\begin{split}
 |B_D(o)|&\gtrsim D^{3r+1/2} &&\text{at every sufficiently large radius},\\
 |B_D(o)|&\gtrsim D^{3r+2/3} &&\text{along unbounded radii if }r\ge2 .
\end{split}                                                       \tag{UC1}
\]
If some \(a\) independent listed times have all nonzero integer forms of coefficient size at most \(T\) bounded below by \(e^{-CT}\) for all sufficiently large \(T\), the lower power \(3r+a/(a+1)\) holds at every large radius. Thus at least \(3r+1\) Euclidean coordinates are necessary, without any assertion of finiteness. Eight observations on this band already force exponential growth. The 17-mode band has the exponential obstruction at six and the five-observation jump of U4+ for \(r\ge3\). At rank two the unaugmented five-observation bounds remain \(3=n_{16}\le n_{17}\le n_{26}\le4\).

The proof uses the two exact injections of [CH](../equivalence_20261227b/last_chain.md). The deterministic windows of UW supply both their needed heat-product test and the lower bound on the initial odd row span. No intersection of a deterministic construction with a separate probability-one event is required.

## 1. The same windows work across parity

Let \(f\) be the first odd eigenfunction on the UW sphere. It is Morse, since in the small near-round ball it is \(C^2\)-close to a normalized linear coordinate, up to rotation. For either parity of mean-zero input \(v\) supported through \(B^\delta\), one has
\[
    c a_B B^{-2-1/128}\|v\|
        \le \|G_j(fv)\|
        \le C a_B B^{-2+1/128}\|v\|,\qquad a_B=e^{-10\log^2 B}.  \tag{UC2}
\]
Use the same \(B,G_j,\rho\) as in UW, applying the scalar functions of the Laplacian on the **output** parity, and decrease \(\delta>0\) once if necessary. Indeed (UW7)–(UW10) are valid on both parities, by the identical eigen-equation, round polynomial truncation and Fourier formula. For \(g=f\) in UW §4 the amplitude \(\chi_\nu\langle df,dv\rangle_{\rho_0g_0}\) has exactly the output parity, since the oscillating cutoffs and density are even. Its largest norm is \(\gtrsim(1+B^\delta)^{-C}\) by the Morse gradient-flow estimate (U410) and the finite covering. All errors after removing \(a_B\) are \(O(B^{-1/2+1/16}(1+B^\delta)^C)\) or smaller, as in (U411). This proves (UC2) on the already chosen metric. No gap bound on the high odd spectrum enters.

Consequently if \(u\) and \(fu\) both lie in ranges of positive heats, possibly at different times, \(u\) is constant. Subtract its mean, whose product with \(f\) is a heat vector, and separate parities. The tail of either component above \(B^\delta\) is \(O(e^{-c B^\delta})\), while its product's window norm is \(O(e^{-c'B^2})\). Equation (UC2) forces each remaining component to vanish. The same conclusion holds for the scaled second factor with its first odd letter \(h\).

## 2. Three independent families of translates

Write \(\mathcal E_i,\mathcal O_i\) for the even and odd spaces of the two factors and \(\mathcal F_i\) for their first odd triples. The pair space for the smaller band is \((\mathcal E_1\oplus\mathcal F_1)\otimes(\mathcal E_2\oplus\mathcal F_2)\). The propagated triple space is all \(L^2\). Indeed the odd triples have no common zero by the embedding, and every odd \(w\) on either factor is \(\sum_i f_i(w f_i/\sum_j f_j^2)\) with even coefficients. Use the product letters on the even-even space and the dense range of the final heat. Thus through six, the propagated half-word Gram construction of [L6 §2](../equivalence_20261227b/last_six.md) gives an isometry \(U\) of the full space, with \(P_tU=UK_t\) and
\[
     P_t M_{\widehat b}Uv=U K_t M_bv,\qquad U^* M_{\widehat b}Uv=M_bv
                                                                \tag{UC3}
\]
for every pair-space input \(v\) and band letter \(b\). The second identity follows by heat injectivity. Every joining gap is positive.

For a sector \(Z\), write \(R_Z(D)=\Pi_Z U^*\ell^2(B_D(o))\) using stationary norm. Use
\[
    Z_0=\mathcal O_1\otimes\mathbb Rh,\quad
    Z_1=\mathcal E_1\otimes\mathbb Rh,\quad
    Z_2=\mathcal E_1\otimes\mathcal O_2,\quad
    Z_3=\mathcal E_1\otimes\mathcal E_2 .
\]
Fix a listed \(t\). For the \(J=\binom{D+r}{r}\) sums \(s\) through degree \(D\) in an independent sublist, including zero, the maps \(K_s M_{f\otimes1}K_t\) take \(R_{Z_0}(2D)\) into \(R_{Z_1}(3D+1)\) by adjunction of (UC3) on \(Z_1\). Their joint map on the direct sum is injective. In any relation remove the least common positive heat, or use the identity if the smallest \(s\) is zero. The term at the least \(s\) is then \(f\) times a positive heat of an odd input, lying in a positive heat range by the later terms. Section 1 forces that input to vanish. Repeat in increasing order. Projection from \(Z_2\) onto \(Z_1\) surjects on their row spans. Next apply \(K_s M_{1\otimes h}K_t\) from \(R_{Z_2}(3D+1)\) into \(R_{Z_3}(4D+2)\). The same proof uses the second-factor heat test on each first-factor eigenline. Hence
\[
                       |B_{4D+2}(o)|\ge J^2\dim R_{Z_0}(2D).    \tag{UC4}
\]

## 3. The initial rank, on every required scale

Use \(k\asymp E\) distinct even energies in \([E,2E]\) on the first sphere, available by Weyl. Take \(k\) distinct nonempty sums \(s_i\le C T\) with mutual gaps at least \(e^{-CT}\), where \(T\asymp E^{1/a}\). On
\[
                  W=\operatorname{span}\{e^{-s_i L_1}f^2\}
\]
the coefficient one-norm of every unit input is at most \(e^{C_1 TE}\), and \(\dim W=k\). Indeed in the deleted-minor estimate [JI §1](../equivalence_20261227b/five_joint_filters.md) the normalized determinant ratio costs \(e^{O(TE)}\), the two gap products and factorial cost at most \((k-1)!e^{O(k(T+\log^2 E))}\), and (UW1) bounds the inverse square coefficients by \(e^{O(\log^2 E)}\). These costs are absorbed since \(k\asymp E\) and \(T\) is a positive power of \(E\).

Take \(V=(W\cap1^\perp)\otimes\mathbb Rh\), of dimension at least \(k-1\). The observed pair \((f\otimes1)(f\otimes h)\) gives these inputs after propagation, undoing the scalar \(e^{-s_i\lambda_h}\). Thus \(\|U|_V\|_{2\to\infty}\le e^{C_2 TE}\). Put \(D=\lceil A TE\rceil\) with \(A\) sufficiently large for the stationary tail of one lazy gapped step. Truncating the second identity of (UC3) for \(b=f\otimes1\) to sites of \(B_D(o)\) and projecting onto \(Z_0\) gives a map \(Y_D:V\to R_{Z_0}(D)\) with error at most \(e^{-cD}\) from \(M_b|_V\) in operator norm.

Choose the first UW stage \(B\ge D^C\) with \(C\delta>3\) and \(3C/64>r+1\). The stage rule gives \(\log B=O_r(\log D)\), with constants also depending on the source. The first-factor tail of inputs above \(D^2\) is \(O(e^{C_1 TE-c'D^2})\) since all sums are positive. Apply (UC2) and take the partial inner product with \(h\). The window maps of \(Y_D\) retain least singular value at least \(c a_B B^{-2-1/128}\) and condition number \(O(B^{1/64})\). Their enclosing total-energy intervals are ordered by the fixed second-factor shift. A dependence of the \(J\) translates of the columns would give a nonzero \(V\)-valued exponential polynomial with at most \(J\) rates annihilated after the corresponding energy projections of \(Y_D\). Its zero count is at most \(J-1\), and its unit directions have total angular variation at most \(\pi(J-1)\) by Gaussian projection and Rolle's theorem. Some one of the \(\gtrsim B^{1/16}\) windows avoids the zeros and has variation \(o(B^{-1/64})\). Telescoping from its first unit direction contradicts the least singular bound, as in (U48). This proves \(\dim R_{Z_0}(2D)\ge (k-1)J\).

Under the stated form bound use integer coefficients from \(1\) through \(\lceil E^{1/a}\rceil\) in the \(a\) selected times, reducing \(k\) by a fixed factor if needed. Dyadic \(E\) then gives radii of bounded successive ratios. This includes \(a=1\) unconditionally. For any independent pair use reduced approximants of denominator \(q\) and error at most \(q^{-2}\) for their ratio. Take \(T\asymp q\), \(E\asymp q^2\) and both coefficients from \(1\) to \(\lfloor q/4\rfloor\). The distinct sums are separated by \(\gtrsim1/q\) by their rational residues, giving the unbounded sequence for \(a=2\). In (UC4) one now has \(k\asymp D^{a/(a+1)}\), proving (UC1).

At eight observations (UC3) holds for every smooth-side Hilbert input by using quadruple halves. Project rows to \(L^2(S^2)\otimes1\). If their dimension at radius \(D\) is \(d_D\), the next span contains the first-factor heat of this span and its product by \(f\). Their intersection has dimension at most one by Section 1. Thus \(d_{D+1}\ge2d_D-1\). Already \(d_1\ge2\), since the root row has nonzero constant coefficient and the Morse \(f\) is not constant on any open set supporting a nonzero heat image. This gives at least \(1+2^{D-1}\) sites for every \(D\ge1\). No nonresonance of unordered energy pairs is needed for this exponential conclusion. \(\square\)
