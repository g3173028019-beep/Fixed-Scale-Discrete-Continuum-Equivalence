# Independent review of spatial tails, the Gevrey estimates and the three-versus-four transition

**Verdict.** I found no blocking defect in [RT and RT4](focus_rank_metric.md), [the moving-window proof RP](focus_rank_metric_packets.md) or [the explicit Gevrey example RX](focus_rank_metric_example.md). The distinction in their conclusions matters.

* RT and RT4 give a necessary spatial escape estimate for a cubic model on the indicated residual sets. With the added upper tail assumption their sharp worst-case dimension is four.
* RX gives a fixed metric with unrestricted minimum exactly three. The same minimum holds at any one prescribed positive smoothing time. Requiring all positive smoothing times on one comparison, even into a single \(L^p\) with \(p>2\), raises the minimum to four.
* Neither statement gives an unconditional four-dimensional lower bound for the general rank-two record. The metrics in the residual statement and the explicit metric of RX need not coincide.

Sections 1–5 below check the original claims. Section 6 gives an additional separation of the older amplitude assumption from the new spatial one on actual realizations. Section 7 records a quantitative relaxation of the Gevrey exponents obtained by changing the packet estimates.

## 1. From the mixed data to the tail estimate

On the cyclic square space the Gram identification uses only four observations. One takes the two outer waits at a fixed positive listed step and removes the two known eigenvalues. The central gap concatenates the reversed first list with the second list of positive steps. This yields the common isometry \(U\) and \(P_tU=UK_t\), regardless of commutation on hidden states. The middle insertion gives \(U^*M_gU=M_f\) by testing on the dense propagated pairs. Consequently the row spaces \(E_D\) used in RT obey \(K_t E_D\subset E_{D+1}\). For RX the same argument uses the band-pair space and gives \(\Pi_{\mathcal H_2}M_f|_{\mathcal H_2}\) on the smooth side. This is important when the observed pair space is proper.

Let \(J=\binom{D+2}{2}\) and \(Y':V\to E_D\) have \(m\) formal input columns. If \(mJ>\dim E_{2D}\), the list of all \(mJ\) translates is dependent, including the case when the input columns already are. The relation is nonzero in the formal coefficients. Evaluating at any smooth energy gives (RT5), since each translate is a scalar on that energy. The rates \(i t_1+j t_2\) are distinct, so the coefficient-vector exponential polynomial \(p\) is not identically zero. Any one of its nontrivial real coordinate polynomials supplies the \(J-1\) bound on common zeros by the usual Rolle induction.

The improvement to variation \(O(J)\), independent of \(m\), is sound. A Gaussian functional in the given Euclidean structure almost surely does not annihilate a fixed nonzero coefficient and almost surely vanishes at none of a fixed finite list of nonzero samples. Its scalar exponential polynomial has at most \(J-1\) zeros. The probability that it separates the signs at two unit samples is the spherical angle divided by \(\pi\), by rotational invariance in their plane, also at antipodal samples. Expected sign changes therefore bound the sum of the angles for any finite ordered sample list by \(\pi(J-1)\). The supremum bounds variation on all complementary intervals together. One may join finite sample lists from different intervals and discard their nonnegative connecting contributions. For complex inputs in RX take the Gaussian on the underlying real Euclidean space. The rates remain real and the complex Euclidean distance equals the real chord distance.

For ordered distinct energies in one window let \(P_i\) be the associated projections and \(u_i\) the normalized directions. With \(u_1\) the initial direction, the exact identity
\[
                \sum_i P_i Y'u_1
                       =\sum_{j\ge2}\left(\sum_{i\ge j}P_i\right)
                                          Y'(u_{j-1}-u_j)
\]
follows from \(P_iY'u_i=0\). The inner operator is a further output projection of the original window map. This proves (RT6) with no factor \(\sqrt m\). Subprojections of energy spaces are valid too, as used in RX.

On the small right-singular subspace of the exterior tail, \(Y'=U^*\mathbf1_{B_D}M_g U\) differs from \(M_f\) by at most \(h_X/4\) in operator norm. The new input norm dominates the ordinary norm, so the error remains at most that size. With \(D=\lfloor aX^2\rfloor\), \(J=O(X^4)\) while the number of intervals is at least \(\lfloor X^{17/4}\rfloor\). One interval avoids the polynomial zeros and has variation \(O(X^{-1/4})\). This contradicts the ratio lower bound via (RT6) if (RT4) holds. Thus (RT8) follows. Weyl counting gives dimension \(\asymp X^2\) at positive energies. Choosing \(a\) sufficiently small first bounds the small-singular subspace by a fraction \(\delta/2\) of that dimension. In any orthonormal basis the sum of squared projections onto it is its dimension. Hence at least fraction \(1-\delta\) have squared norm at least \(1/2\) in its orthogonal complement, giving the strict lower \(h_X/(4\sqrt2)\). Threshold losses are absorbed by choosing \(\omega=H/2\) or a slightly smaller Gevrey exponent as in RT.

## 2. Generic inputs, the common input norm and smooth packets

The needed jet statement is [Lemma B of the earlier variation proof](../reconstruction_20261226/curved_review.md), at jet order one. It allows arbitrary first derivatives at the evaluation point, even with the eigenvalue derivative fixed to zero. In dimension four the density and cometric coordinates are related by an invertible smooth local change on positive definite tensors. Hence the jet conclusion applies to variations of the contravariant density. A finite set of directions covers the compact critical set, and the gradient stays nonzero away from a neighborhood of it for nearby parameters. Approximating those directions by Fourier polynomials in sufficiently high finite smooth norms preserves the submersion property. Sard's theorem then gives Morse eigenfunctions by arbitrarily small parameters in the weighted norm.

The other residual assertions in the fixed Fourier topology also follow. For simplicity use a cut enclosing the full last cluster and choose the target simple prefix by smooth density. Approximate the displacement, rather than requiring the initial metric itself to be analytic. At a sufficiently small displacement the cut stays off the spectrum along the segment, and the cluster discriminant is real analytic with a nonzero endpoint. Its nonzero parameters accumulate at zero, and a fixed trigonometric-polynomial displacement has finite weighted norm. For cyclicity on an already simple prefix use the corresponding squared triple integrals and [EC](../dimensions_20261227/generic_cyclicity.md) in the same manner. The finite conditions are open. Countable intersection in the open cone of the complete normed space proves the needed simultaneous assertions. For the packet construction the density can then be chosen to be a trigonometric polynomial by density and openness of the relevant finite conditions. Analyticity of its metric in the original real coordinates follows from pointwise positive determinant. There is no need to claim continuity of inversion in the same weighted norm for this step.

The uniform lower bound for \(\mathcal N(v)\) in RP is stronger than a lower bound by an inverse power of the cutoff. It follows from the displayed Hardy estimate there. Integrating the divergence of \((x-x_*)u^2\) for compactly supported \(u\) gives \(d\|u\|_2^2\le2\|u\|_2\||x-x_*|\nabla u\|_2\). Near a displaced Morse critical point the gradient of the probe is bounded below by a constant times distance to that point, uniformly by the invertible Hessian and \(C^2\) continuity. Away from the small balls it is uniformly bounded below. One can take the smaller balls disjoint with connected complement on the four-manifold, since paths can be rerouted along their connected spherical boundaries. Poincaré on the fixed complement applied after subtraction of its mean controls the cutoff derivative terms in the Hardy argument. The global mean-zero condition then controls the full \(L^2\) norm. The tensor spanning estimate (RP1) transfers this to \(\mathcal N\). The choice of the common Euclidean norm is independent of how many windows are inspected.

The density variation has vanishing principal contraction with its own phase differential. In a different chart, differentiating its tensor transformation contributes only terms without a new derivative of the oscillating phase. In the divergence expression the volume reciprocal is a multiplier after the divergence. It introduces no missing first-order fast derivative. The Rudin–Shapiro sup norm and derivative estimates on each arithmetic progression therefore give \(O_l(\eta N^l\sqrt M)\) for the changes of the coefficients through the specified orders. In the smooth construction the largest relevant loss at order \(m-1\) is \(N^{-3/4}X^{17/8}=o(1)\).

Conjugating by the single oscillatory factor cancels the second power of the frequency at principal order because the phase has unit speed in the base metric. The perturbation contributes \(N^2\|G'-G\|_{C^2}=o(1)\). Two applications to the amplitude cost
\[
             O\big(X^{5/2}+NX^2+N^2X^{3/2}\big),
\]
using the \(H^l\) amplitude estimates through \(l=4\). The width \(NS/4\) and the index-distance gaps give leakage bounded by \(C X^{3/2}S^{-2}\) times a summable inverse-square factor for other intervals. Here \(S\gtrsim X^{5/4}\), so the total leakage is \(o(1)\). One integration by parts controls the squared norm error by \(O(X^{3/2}/N)\). These are uniform absolute errors on the ordinary unit sphere, sufficient because \(\mathcal N(v)\) is bounded below there. They prove (RP2) even though the coordinate boxes can overlap.

The exact product-rule error in (RP3) is \(O(\eta^2 M\sqrt X)=o(\eta)\). The smooth baseline uses the **old** cometric in the cross term, so \(H^m\) control costs at most \(C_m X^{m+3}\). Application of the \(m/2\) powers uses coefficient derivatives at most \(m-2\). Relative to \(\eta\) its high projection costs \(N^{-1/4}X^{m+3}\), which tends to zero with the prescribed \(B>4(m+4)\). Thus the smooth estimate has room for the arbitrary fixed function \(\omega(X)\to\infty\), including a possible subsequent change of the cut from \(X\) to \(X'\in(X-1,X)\).

## 3. The Gevrey perturbation and baseline leakage

For the weighted topology, a Gevrey-two cutoff has derivative bounds \(C^{l+1}(l!)^2\). The analytic phase is only needed on a fixed neighborhood of its support. Estimating the analytic exponential in a complex coordinate disk of radius \(c\min(1,l/N)\) bounds its derivatives by \(C^{l+1}\max(N,l)^l\). The Leibniz rule including the cutoff yields the stated \(C^{l+1}\max(N,l^2)^l\). In the largest coordinate of a Fourier index with \(|k|>C'N\), taking \(l=\lfloor c'\sqrt{|k|}\rfloor\) makes the ratio after differentiation and division by frequency uniformly less than one per derivative, with \(C'\) sufficiently large and \(c'\) sufficiently small. Thus the far tail is bounded in the norm with weight \(e^{s|k|^{1/3}}\), and the near part costs \(O((1+N)^4 e^{C N^{1/3}})\) per carrier. A fixed large \(A_1\) pays this and the polynomial number of carriers. This verifies the actual weighted convergence, in addition to smooth convergence.

In (RP4) the two spectral projections are for different operators and different Hilbert norms. Use the identity on functions between the two \(L^2\) spaces, bounded uniformly by volume equivalence. For the high part of \(L\) and low part of \(L'\) the Sylvester integral is estimated by
\[
 C\eta\sqrt M X \int_0^\infty
           (1+t^{-j/2}) e^{-cN^2t/2+Xt}\,dt
               \ \le C_c \eta\sqrt M X N^{j-2}
                                      \qquad(j=0,1).
\]
The middle factor uses the \(H^2\) bound of the low inputs and the coefficient differences. The sign of the spectral separation is favorable for large \(N\). For the fixed eigenprobe the \(X\) factor drops, and it is squared for \(L'v\). No norm estimate on a difference of high spectral projections separated by arbitrarily tiny gaps is being used.

The differentiated product in \(B'-B'_0\) costs at most \(C_c\eta\sqrt M X^2/N\), using (RP4) in \(H^1\), the bound \(\|v\|_{C^1}\le C X^2\) from \(H^4\) in dimension four, and the bounded \(C^1\) norm of the fixed-base projection of \(f'\). The two nondifferentiated products cost at most \(C_c\eta\sqrt M X^3/N^2\). With \(M\asymp X^{17/4}\) and \(N\asymp X^{11/2}\), the exponents of these two errors relative to \(\eta\) are \(-11/8\) and \(-47/8\) respectively. The retained \(H^2\) estimate \(O(X^2)\) uses the bounded base spectral projections on every fixed Sobolev space and sufficiently many fixed derivatives of the low-index factors. The Gevrey perturbation supplies those uniform finite-order bounds.

For the fixed analytic base the harmonic lift underlying [MW6](general_metric_wave.md) gives a common complex neighborhood with growth \(C e^{C\sqrt{1+\lambda}}\), also after one derivative on smaller charts. The finite sums cut at \(cN^2\) contain polynomially many terms with polynomial norms. The analytic product bound therefore has the form \(C N^C e^{C\sqrt c N}\) with the coefficient of \(\sqrt c N\) independent of the small \(c\). Cauchy estimates with \(q\) equal radius losses give a further factor \((Cq^2)^q\). On the high projection take \(q=\lfloor c_1N\rfloor\), first fixing \(c_1\) small and then taking \(c\) sufficiently small. This gives \(O(e^{-c_2N})=o(\eta)\). The order of these choices is compatible with (RP4), where constants can depend on the now fixed \(c\).

Finally the Sylvester estimate in the opposite direction sends the retained \(L\)-input below \(N^2/8\) to the \(L'\)-part above \(N^2/2\) at cost \(O(N^{-2}\eta\sqrt M X^2)\), also \(o(\eta)\). Here \(e^{tL}w\) is bounded in \(H^2\) by \(C e^{tN^2/8}\|w\|_{H^2}\). This is the needed \(X^2\) cost in the middle operator, without paying \(N^2\) for the entire input cutoff. The weighted estimates consequently prove (RT7) with \(h_X\) comparable to \(\eta N^{-2}\) up to constants depending on the chosen norm. Since \(N^{1/3}\asymp X^{11/6}\), a strictly larger exponent absorbs those constants in the lower threshold. The change of cut to an off-spectrum value just below \(X\) preserves the count and the strict asymptotic margins. Continuous transport of a chosen Euclidean norm on the finite input projection and compactness of its unit sphere prove the stated openness.

## 4. Exact scope of the spatial upper regularity

In RT4 the direction of spatial monotonicity is correct. For \(\sqrt X\le\lambda_i<X\), the radius \(\lfloor a X^2\rfloor\) is at least \(\lfloor a\lambda_i^2\rfloor\). Thus on the controlled set its tail is at most \(C_a X^{-H(\sqrt X)/2}\). This is smaller than \(X^{-\sqrt{H(\sqrt X)}}\) by an unbounded factor. The fraction below \(\sqrt X\) is negligible by Weyl counting. Choosing \(\delta\) below the positive lower density proves necessity by RT. In the weighted case first restrict to \(\varepsilon X\le\lambda_i<X\) with fixed small \(\varepsilon>0\) to retain positive density, then choose \(11/6<\mu<\eta\). These arguments require only the relevant one of the two residual sets.

The positive construction in [TE Section 4](mixed_two_escape.md) gives a representative norm bounded by \(C\exp(C'(1+\lambda_i)^{3/2})\). At radius \(\lfloor a\lambda_i^2\rfloor\), exponential stationary concentration from a lazy step with upper gap dominates this and the bounded probe. Thus the upper tail is \(O_a(e^{-c_a\lambda_i^2})\), sufficient in both stated regimes. A basis change in a repeated eigenspace costs at most its square-root multiplicity, absorbed by polynomial counting. The additional assumption \(H(x)\log x=o(x^2)\) is used in that sufficiency, not in the bare escape estimate.

The split in (RT9) also works. Below the amplitude \(e^{c a\lambda_i^2/4}\) the probability tail controls the squared norm. Above it the logarithm of the Orlicz weight is at least \((2\log\lambda_i+O_a(1))^2\). Subtracting the exponent \((2-\epsilon)^2(\log\lambda_i)^2\) leaves a fixed positive multiple of \((\log\lambda_i)^2\) for large \(\lambda_i\). The resulting bound is stronger than the indicated \(X^{-\log\log(e^e+X)}\) scale. The explanation about a general individual vector not having an \(L^p\) moment under this Orlicz condition is logically compatible with [AI](focus_rank_smooth_interpolation.md), where extra information from an actual measured orbit gives all finite individual moments. Section 6 below gives strict separation at the level of actual models as well.

## 5. The same Gevrey torus with minima three and four

In [RX](focus_rank_metric_example.md), at scale \(M=2^l,\ X=M^2,\ N=M^5\), the positive-quadrant boxes about the centers are disjoint from each other by \(4M\) separation in some coordinate. Their translates \(k\pm i\) with \(1\le i_1,i_2\le M\) stay in that quadrant. Independent reflections do not create collisions, and the factor 32 between successive scales separates different levels. There are order \(N^2/M^2=X^4\) centers and order \(X^3\) full consecutive batches of \(X\) rows. The signed assignments have weighted order-two norm \(O(\epsilon)\) for \(a<5^{-1/3}\), since each scale has polynomially many entries and \(|k|_1\le5N\) in its assigned boxes. Every Fourier coefficient is nonzero. These properties hold for one fixed function with infinitely many disjoint scale assignments.

The implicit-function argument uses mean-zero perturbations of \(u=1\) and a scalar. At \(F=1,\mu=0\), the linearization \((v,h)\mapsto-4D v-h\) is an isomorphism to the order-zero space by ordinary Fourier division. The fixed exponential weight is submultiplicative, so the product and inverse operations near one have the required bounds. The final normalization by a scalar preserves the differential equation. Conjugating by \(u\) yields \(-D+Q+m^2G\) in the \(\psi\)-independent sector. In particular the potential is \(C\) at \(m=\pm1\), and
\[
          (-D+4C-3Q)(uF)
                  =4C uF-uDF-2\nabla_D F\cdot\nabla u-4F D u
                  =(4C+\mu)uF.
\]
This verifies the sign of the prescribed eigenpair. The determinant of the cometric is \(\sqrt2\,u^{-4}\), so after normalization the volume density is exactly \(u^2\). The stated numerical margins exclude other modes in the complete cutoff. In particular \(u^{-4}/G\ge(1.1)^{-4}/0.11>1\), the \(m=0\) excited energies exceed \(0.99\), and the \(m=\pm2\) next level exceeds \(1+4C-3/100\). At \(|m|\ge3\) the polynomial \(m^2(C-\|Q\|_\infty)-\|Q\|_\infty\) is already above \(4C+\mu\).

The probe pair producing \(F e^{i\theta}\) in conjugated coordinates occupies exactly that angular sector and the separately even base subspace. The irrationality of \(\sqrt2\) separates the nonnegative squared index pairs there. Thus each mode \(\phi_{k,+}\) in the paper is recovered individually, and likewise \(\phi_{k,-}\) from the conjugate probe. Accidental coincidences with other sectors do not obstruct this argument. Conversely, a fixed finite enlargement and its pair products involve only finitely many angular frequencies. Each resulting two-dimensional bounded-potential comparison has \(O(1+E)\) states through energy \(E\). Hence the active pair count is comparable to \(E\) for all these cutoffs.

For \(\langle\phi_{k,+},f\phi_{i,-}\rangle\) the complex conjugation of the first slot and the two factors of \(u^{-1}\) cancel the angular phase and volume density. Each \(\Gamma\) has four signed exponential terms of coefficient \(1/2\). The resulting sixteen terms after reflection give the sum of the four stated positive-quadrant coefficients, each with weight one. The answer \(4\epsilon e^{-X^{5/6}}(H_X)_{ui}\) is therefore exact. Every projected batch has a Gram matrix \(16\epsilon^2 X e^{-2X^{5/6}}I\) also after restricting to any input subspace with orthonormal coordinates. A projection onto a selected list of eigenvectors at distinct energies suffices for the variation estimate even if unrelated eigenspaces have the same energies. There is no small-denominator assumption on the packet centers.

The resulting test has \(J=O(D^2)\) exceptional count and variation against order \(X^3\) batches at \(D=\lfloor aX\rfloor\). The estimates of Section 1 yield (RX4). The lower bound of three in the ordinary protocol uses one additional fact, exponential localization of each **fixed** recovered \(\phi_{i,-}\). With \(t_i\) the isolated multiplier on the given product and \(a_i\ne0\) its coefficient, the filter
\[
           \frac z{t_i a_i}
              \left(1-\frac{(z-t_i)^2}{4}\right)^j
\]
has zero constant term and operator error \(O_i(\rho_i^j)\), \(\rho_i<1\), against the isolated projection in this product. Its coefficient norm costs at most \(C_i2^j\). On the actual chain the polynomial acts on the bounded observed pair without a kernel term. The stationary tail and \(j=\lfloor cD\rfloor\) for small \(c>0\) give the claimed exponential tail for any fixed finite list, regardless of the separation constants for subsequent modes. Since \(X^{5/6}=o(X)\), a sufficiently large fixed list contradicts (RX4) under quadratic growth.

For a cubic model satisfying (RX1), each fixed \(s>0\) gives \(\|Uv_i\|_p\le C_s e^{s C_0 X}\) on the entire input square. Choose \(a>0\) small enough for the cubic growth estimate in (RX4), then take \(s\) small compared with \(a\) and the gap. The exponential stationary tail now dominates \(e^{s C_0 X}\), the \(\sqrt X\) column count loss and \(e^{X^{5/6}}\). This gives \(m_X=X\), a contradiction. For the corresponding lower bound on each individual model's smoothing threshold, boundedness at some \(s_0\) implies boundedness at every larger \(s\) by the semigroup law on the smooth inputs. If the infimum were zero then every \(s>0\) would be admissible for that same model. This is the excluded condition.

For the upper comparisons, the linear active count lets [FMA](five_mixed_active.md) use one coordinate per index, including the row and two path coordinates. The displacement and inverse-mass estimates survive any larger fixed tile constant because the number of slots per cell stays polynomial in the auxiliary cutoff. The constant in the exponent of energy can thus be made as small as required before the final cutoff is fixed. This gives three dimensions at any one prescribed \(s_0>0\). The [TE](mixed_two_escape.md) bound before conversion by the ambient Weyl count has exponent \(O((1+i)^{3/4})\) in the active index. On this example \(i=O(1+\lambda_i)\). The same fixed four-dimensional model therefore has sublinear logarithmic sup norm in energy, which gives (RX1) by Cauchy–Schwarz and spectral counting. Its hypotheses on the finite low space are valid because all original low modes are kept and the remaining high projections are taken only onto the active pair directions.

The quantifier on \(s_0\) is essential. The three-dimensional law may depend on \(s_0\). The four-dimensional law works simultaneously for all \(s>0\), and neither statement asks for a microscopic dynamics at these additional times.

## 6. Additional result. Separating RT3 from the subquadratic amplitude condition on actual models

One can strengthen the distinction in RT4 using the [FA construction](focus_rank_smooth_amplitudes.md) and the [TE placement](mixed_two_escape.md) together. This is an additional observation, independent of the verification of RT and RX.

**Proposition RM.** Fix any smooth four-dimensional source, complete nonconstant band, rank-two finite time list and prescribed spacing. Let \(\varphi\ge0\) be finite, nondecreasing and \(\varphi(x)=o(x^2)\). There exists one comparison in four dimensions with all the ordinary hypotheses and conclusions of [MD](mixed_device.md) such that, for its transported eigenvectors,
\[
 \begin{split}
   \|\mathbf1_{B_{\lfloor a\lambda_i^2\rfloor}(o)^c} U\phi_i\|_2
          &\le C_{a,o} e^{-\varphi(\lambda_i)}
                           &&\text{for each fixed }a>0,\\
   \|U\phi_i\|_p&\ge e^{c_{\delta,p} X^2}
        &&\text{on at least fraction }1-\delta\text{ below each large }X
 \end{split}                                                     \tag{RM1}
\]
for every \(p>2\) including infinity and \(0<\delta<1\). For a cyclic square this is the forced pair isometry. In particular choose \(\varphi(x)=H(x)\log(2+x)\) in RT4, with a monotone extension at low energies if needed. This gives models satisfying (RT3) while failing the old subquadratic logarithm condition on every positive-lower-density subsequence. This assertion is in dimension four and does not alter the open unrestricted cubic question.

**Proof.** Use the common low and primary splitting, half-generator times \(\sigma_1,\sigma_2\) and secondary target matrices \(B^p\) of MD. In this proof only, the superscript in \(B^p\) denotes the probe index. On the high energy basis put
\[
   D=\operatorname{diag}\big(\epsilon e^{-\varphi(\lambda_i)}\big),
         \qquad C=(I-D^2)^{1/2}
\]
for a fixed sufficiently small \(\epsilon>0\). Make two copies of the high construction. On the first use the TE folded placement and target
\[
                 B_1^p=C^{-1}(B^p-D B^p D)C^{-1}.
\]
On the second use the FA unfolded-row placement and target \(B_2^p=B^p\). Then
\[
                    C B_1^p C+D B_2^p D=B^p .
\]
In each copy, the prescribed high vectors \(z\) of (FE7) are replaced, respectively, by \(Cz\) and \(Dz\). They retain the same cardinality and the uniform rapid upper bounds of (FE8).

Here are the parameter and compression details. The perturbation \(\|B_1^p-B^p\|\) is \(O(\epsilon^2)\) uniformly in the spectral cutoff and in the high dimension, since \(\|C^{-1}-I\|\le (1-\epsilon^2)^{-1/2}-1\), the original tuple is uniformly bounded and \(\|D\|\le\epsilon\). Thus both targets satisfy the norm margin in MD Section 2 by first making the original angular correction small, then fixing \(\epsilon\) small and the two terminal normalizations sufficiently close to one. The alphabet size is independent of the spectral cutoff. The two sets of packet vectors in MD and FA apply now to the respective scaled families. Their proofs use only support of the listed projections and upper bounds on their norms. There is no denominator involving a scaled vector's norm. Denote the resulting high isometries by \(Q_1,Q_2\), each with its own motions. The common combined isometry and high movements are
\[
                  \widetilde Q h=(Q_1 C h,Q_2 D h),\qquad
             \widetilde S_j=S_{1,j}\oplus S_{2,j}.
\]
These intertwine since \(C,D\) are diagonal spectral operators. The tuple compression is the displayed sum. Both placements use the same lattice of cells in dimension four with the same exponentially decreasing probabilities. Take the sum of their slots, choosing the two grouping constants independently. All jumps are between the same or neighboring cells, and the finite multiplicities add. Their scaled vectors are exactly \(\widetilde Qz\). The conditional laws of [FE](five_max.md) therefore apply without alteration to this combined secondary channel and the single primary part. A common sufficiently large cutoff absorbs the polynomial factors. This is a single probability model, not a convex combination of disconnected chains.

Outside the fixed low and primary indices, the transported eigenvector is the sum of two cellwise orthogonal parts in the two secondary channels. The first part has uniform bound \(C_{\rm model}\exp(C'(1+\lambda_i)^{3/2})\) by the TE calculation applied with the actual common cell and label bounds. Its exterior norm at radius \(a\lambda_i^2\) is \(O_{a,o}(e^{-c_a\lambda_i^2})\) by stationary concentration. The second part has total \(L^2\) norm \(D_{ii}\). The triangle inequality proves the first line of (RM1), also after multiplication by the bounded probe.

For the second line, apply Bessel's inequality to the first \(b=\lfloor\delta N/4\rfloor\) terminal rows in the FA copy, **before** scaling by \(D\), where \(N\asymp X^2\) is the count through energy \(X\) outside the low and primary region. As in (FA5), on at least \(N-2b\) columns the complementary terminal squared mass is bounded below by a fixed constant. These slots lie in cells with first coordinate at least \(c_\delta X^2\). After scaling, their \(L^2\) masses in norm are at least \(c\epsilon e^{-\varphi(X)}\). Other terms in the same cells cannot cancel this estimate because the conditional channel sets are orthogonal. The union of the indicated cells has stationary probability at most \(C e^{-c'_\delta X^2}\). Hölder gives a lower bound
\[
                c''\epsilon\,
                \exp\big((1/2-1/p)c'_\delta X^2-\varphi(X)\big)
\]
for the full \(L^p\) norm. Absorb the fixed low indices and use \(\varphi(X)=o(X^2)\). This proves (RM1). \(\square\)

## 7. Additional quantitative improvement of the Gevrey estimates

The exponents \(17/4\) and \(11/2\) in RP are valid, but their difference is larger than necessary. The following variant sharpens the conclusion at the stated weight and allows other fixed Banach topologies. These bounds do not assert optimality.

**Proposition RG.** In the weighted topology \(\sum_k\|\widehat A(k)\|e^{s|k|^\theta}\) at any fixed \(s>0\) and \(0<\theta<4/9\), the proof gives (RT1) with lower threshold \(e^{-X^\mu}\) for every fixed \(\mu>9\theta/2\), on a residual set in this same topology. The corresponding sharp restricted dimension in RT4 uses any upper exponent \(9\theta/2<\eta_0<2\). In particular at \(\theta=1/3\), the sufficient lower-threshold power can be decreased from \(11/6\) to every power strictly above \(3/2\).

To prove this, choose \(\varepsilon>0\) small enough that \((9/2+\varepsilon)\theta<\mu\), and change the packet parameters to
\[
           M=\lfloor X^{4+\varepsilon/2}\rfloor,\qquad
           N=\lceil X^{9/2+\varepsilon}\rceil,\qquad
           \eta=e^{-A_1 N^\theta}.
\]
The spacing now satisfies \(S\gtrsim X^{1/2+\varepsilon/2}\). Keep the Gevrey-two cutoffs. Their Fourier tail \(e^{-c\sqrt{|k|}}\) dominates each weight in the displayed range. The argument of RP Section 3 gives the same convergence in the new norm using large fixed \(A_1\). The base is still analytic, and its perturbations converge in every fixed smooth order. The genericity and Morse arguments in Sections 1–2 of RP are unchanged.

Replace the second power in the packet localization by a fixed integer \(k\ge2\) with \(k\varepsilon>1\). The conjugated \(L'-\xi^2\) on the amplitude is a second-order operator with uniformly bounded coefficients plus \(N\) times a first-order operator with uniformly bounded coefficients. These bounds hold in \(C^{2k}\), since \(N^2(G'-G)\) goes to zero there for the chosen exponentially small perturbation. In its \(k\)-th power the part using \(j\) first-order factors is bounded by \(C_k N^j\) times an amplitude norm of order at most \(2k-j\). Each such norm is \(O_k(X^{(2k-j+1)/2})\) by ellipticity and the fixed-index probe bounds. As \(N\ge\sqrt X\),
\[
       \|(L'-\xi^2)^k W_{j',\nu}\|_2
               \le C_k N^k X^{(k+1)/2}.
\]
Consequently the leakage summed over all outside tests is at most a fixed multiple of
\[
            X^{(k+1)/2}S^{-k}\sum_{j\ge1}j^{-k}
                          =O_k(X^{1/2-k\varepsilon/2})=o(1).
\]
Thus (RP2) still holds with the same common norm. Taking this higher power costs only a fixed number of smooth derivatives, permitted here.

For the baseline, the two relative losses in RP Section 5 become
\[
      X^2\sqrt M/N=O(X^{-1/2-3\varepsilon/4}),\qquad
      X^3\sqrt M/N^2=O(X^{-4-7\varepsilon/4}).
\]
The remaining projected loss \(X^2\sqrt M/N^2\) is smaller, and the fixed-base analytic tail \(e^{-c'N}\) is negligible relative to \(\eta\). The nonlinear remainder is still \(o(\eta)\). Hence (RT7) holds with coefficient at least a fixed multiple of \(\eta N^{-2}\), above \(e^{-X^{\mu'}}\) for some \((9/2+\varepsilon)\theta<\mu'<\mu\) at large cutoffs. Since \(M/X^4\to\infty\), the direction argument of RT works unchanged. One may intersect over a decreasing countable sequence of powers tending to \(9\theta/2\). Choosing \(\mu\) strictly between \(9\theta/2\) and the desired upper exponent proves the stated restricted comparison by the same trace and upper-tail estimates. \(\square\)

**Explicit example at other weights.** The sharp transition of RX also holds for an example in any fixed torus topology with weight exponent \(0<\theta<1/2\), even for fixed \(s>0\). Choose \(\varepsilon>0\) with \((2+\varepsilon/2)\theta<1\) and put \(N=\lceil M^{4+\varepsilon}\rceil\) in that construction. Replace the common prescribed Fourier amplitude at this scale by \(\epsilon e^{-A N^\theta}\) with \(A>5^\theta s\). The same disjointness holds for the shifted boxes and successive scales. The number of full batches is now \(\asymp N^2/X^2\asymp X^{2+\varepsilon}\), still larger in order than \(J=O(X^2)\) at radius \(aX\). The amplitude exponent is \(O(X^{(2+\varepsilon/2)\theta})=o(X)\), as required in both RX lower estimates. The order-two Banach algebra calculation is unchanged. In the full four-dimensional density one uses the products \(u^2,\sqrt2\,u^2,u^2G,u^{-2}/G\), up to the constant factor \(2^{-1/4}\). The reciprocals remain in the prescribed weighted algebra by the convergent Neumann expansions near their fixed positive constants. Thus the example lies in the actual weighted density topology, and all the arguments for its upper and lower dimensions remain valid. This is an existence statement in the indicated class. It does not establish the endpoint \(\theta=1/2\), nor any generic attainment result for the explicit example.
