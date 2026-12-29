# A jump at six and exponential support growth at eight on the same embedding product

The smooth product of spheres of [LD](last_density.md) also separates observation orders. The entire band, the source metric and the positive time list are unchanged. The proof uses the [analytic obstruction on a single factor](last_analytic.md) and two distinct uses of mixed heat powers at order six. There is no sixth-order regularity assumption on the unobserved spectrum.

## 1. Statement

**Theorem L6.** One fixed smooth Riemannian metric on \(S^2\times S^2\) with the complete point-embedding band through energy five has all the following properties for each prescribed finite nonempty list of positive times of rational rank \(r\). The comparisons are the positive-gap comparisons of [NR](next_ranks.md), with bounded representatives, reversible probability transitions, complete cutoffs and the common unital band isometry.

| Maximum observation order | Least number of separated bounded-jump Euclidean coordinates |
|---|---|
| Four | between \(r\) and \(r+1\), equal to one at \(r=1\) |
| Five | exactly \(r+1\) |
| Six or seven | at least \(2r+1\) |
| Eight or higher | no finite number |

For six or more observations, on every support graph with these data, at every center \(o\),
\[
 \begin{split}
      |B_D(o)|&\ge c D^{2r+1/2}
                          &&\text{for every sufficiently large }D,\\
      |B_D(o)|&\ge c' D^{2r+2/3}
                          &&\text{on unbounded radii if }r\ge2 .
 \end{split}                                                    \tag{L61}
\]
Under the hypothesis of (LD3) for \(a\) times, the lower exponent at every large radius is \(2r+a/(a+1)\). In particular the rank-two estimates at six are \(9/2\) and \(14/3\), forcing at least five coordinates. There is no assertion of finiteness or of sharpness at six or seven. From eight observations on every ball of radius \(D\) has at least \(2^D\) sites, using the single-letter conclusion of the analytic lemma.

## 2. The spaces recovered by the words

Choose the density of [NO](next_octaves.md) in the probability-one intersection of the spacing, square coefficient, and [nowhere analytic](last_analytic.md) events. As before, fix the relative scale of the two factors off the exceptional countable set. Write \(\mathcal E_i,\mathcal O_i\) for the even and odd functions on surface \(i\) under the antipodal involution and \(\mathcal F_i\) for its first odd triple. The first eigenmodes in the triples are denoted by \(f,h\). Write \(f_1,f_2,f_3\) for the entire first triple on surface one. Put \(L_i\) for the respective positive Laplacians, \(L=L_1+L_2\) in tensor notation and \(K_t=e^{-tL}\). Tensor products below are Hilbert tensor products.

The active pair space is
\[
  \mathcal H_2=(\mathcal E_1\oplus\mathcal F_1)
                          \otimes(\mathcal E_2\oplus\mathcal F_2)
\]
by [NM §3](next_metric.md). In particular it contains \(E=\mathcal E_1\otimes\mathcal E_2\) and \(\mathcal E_1\otimes\mathcal F_2\). The propagated triple space is all of \(L^2\). Indeed in either factor the three odd coordinates \(f_i\) of the embedding have no common zero, since simultaneous vanishing identifies a pair of antipodes. Every odd function \(w\) can be written \(\sum_i f_i(w f_i/\sum_j f_j^2)\) with even \(L^2\) coefficients. Applying this in each factor shows the span of the products of a letter of the full tensor band and a vector of \(E\) is all \(L^2\). It suffices to approximate those even vectors by propagated pairs. The heat after the third insertion has dense range, and one can also recover the spectral closure by polynomial approximation in the step as in NM. All uses of \(L^2\) closure are legitimate because every observed factor is bounded.

By pairing the propagated halves through order six, there is a real isometry \(U\) on all of \(L^2\). For each observed letter \(b\), representative \(g_b\) and listed time \(t\),
\[
           P_t U=U K_t,\qquad P_t M_{g_b} Uv=U K_t M_b v
                                     \quad(v\in\mathcal H_2).
                                                               \tag{L62}
\]
The second identity follows first on propagated pairs by appending an observed multiplication and one positive propagation. All Gram gaps are positive, since at the central join they are the concatenation of the two positive propagations with one order reversed. Both sides are bounded, giving the extension by continuity. Project with \(U^*\) and use the injectivity of \(K_t\) to obtain
\[
                     U^* M_{g_b} Uv=M_bv
                                       \quad(v\in\mathcal H_2).   \tag{L63}
\]
No assumption that the actual multiplication preserves the reached range has been made. At eight the same argument on four-factor halves gives (L62) for *all* smooth-side Hilbert inputs. In these arguments one may include shorter halves by the unit, and apply further positive powers as needed. The restricted isometries agree by uniqueness on the corresponding dense word spans.

For any parity sector \(Z\) put
\[
   \mathscr R_Z(D)=
          \Pi_Z U^*\operatorname{span}\{\delta_y:y\in B_D(o)\}.
\]
Here \(\delta_y\) are unit site vectors. If any finite ball is infinite then all eventual lower bounds are immediate. We treat finite balls. Since the parity projections commute with all the heats, translating \(\mathscr R_Z(D)\) by any word of length \(j\) in the heats puts it in \(\mathscr R_Z(D+j)\), by adjoint intertwining. For \(O=\mathcal O_1\otimes\mathcal E_2\), adjointing (L62) on \(E\subset\mathcal H_2\) gives
\[
               M_{f\otimes1} K_t\,\mathscr R_O(D)
                                      \subset\mathscr R_E(D+1).
                                                               \tag{L64}
\]
Indeed \(\Pi_E M_{f\otimes1}=M_{f\otimes1}\Pi_O\). The physical side applies a step to the site vector and then the bounded diagonal. This is the added inclusion that was unavailable at five.

## 3. A large odd-even row span already before the final shift

Use the proof of [LD §§2–3](last_density.md) with the factors exchanged. For an input scale \(B\) and times of size \(O(T)\) used in that proof, put \(k\asymp B^2,\ D=\lceil C TB^2\rceil\) with \(C\) large enough, and
\[
            W=\operatorname{span}\{e^{-s_j L_1} f^2:1\le j\le k\},
                  \qquad V=W\otimes h\subset\mathcal H_2 .
\]
The same interpolation estimate applies to the first factor. The actual pair \((f\otimes h)(f\otimes1)\) provides these inputs after positive propagation, up to the removable scalar \(e^{-s_j\lambda_h}\). In particular
\[
 \|U|_V\|_{2\to\infty}\le e^{C_1TB^2},\qquad
 \|\mathbf1_{(B^6,\infty)}(L_1)|_W\|\le e^{-c_1B^6+C_1TB^2}.
\]
Use **three** separate middle letters \(b_i=f_i\otimes h\), \(1\le i\le3\). Their true images on \(V\) are the three maps \(w\otimes h\mapsto f_iw\otimes h^2\) into \(O\), by (L63). For their stack the first-factor multiplication is bounded above and below in norm since \(\sum_i f_i^2\) is bounded above and separated from zero. The output after a cut to first-factor energies \(\le B^8\) is still bounded below uniformly. Indeed on \(W\) the omitted input above \(B^6\) has negligible norm. On the remaining unit inputs the gradient norm is at most \(B^3\). The product rule and the fixed first modes bound the gradient of each output by \(C(1+B^3)\), giving an omitted norm at most \(C/B\) by the energy form.

Fix a dyadic \(Q\) between \(B^{5r+10}\) and twice this number. Use the order \(Q\) intervals of (NO8) on surface two with its fixed relative rescaling. Each has square output norm at least \(e^{-C\log^2 Q}\), and the inter-window gaps are much greater than \(B^8\). For each window use the joint projection onto that interval in surface two and energies at most \(B^8\) in surface one, acting in each of the three components. These projections commute with the heat and have disjoint ordered enclosing total-energy intervals. Each restricted stack has lower singular bound \(c_2 h_j'\) and norm at most \(C_2 h_j'\) where \(h_j'\) is the second-factor square norm in that window.

Replace each of the three maps by
\[
                 Y_i=\Pi_O U^* \mathbf1_{B_D(o)} M_{g_{b_i}} U|_V.
\]
Their combined operator error is at most \(C'e^{-c'D}\), by the stationary tail estimate with \(C\) in the definition of \(D\) large enough. Hence the stacked restrictions retain both bounds with fixed changed constants. All translates by at most \(D\) independent-sublist steps of the stacked map have range in \(\mathscr R_O(2D)^{\oplus3}\). There are \(J_D=\binom{D+r}{r}\) distinct such times including zero. The \(kJ_D\) resulting vector columns are independent. Indeed a dependence gives the same vector exponential polynomial in \(V\) in all three component equations. Its angular variation is at most \(\pi(J_D-1)\) and it has at most \(J_D-1\) zeros. Since \(Q\gg J_D\), one joint window sees no zero and variation \(o(1)\). The summation by parts argument of [the NM audit](next_review_metric.md) uses only the two singular bounds on that stack and orthogonal restrictions inside the window, and gives the same contradiction here. Consequently
\[
                         3\dim\mathscr R_O(2D)\ge kJ_D .         \tag{L65}
\]

## 4. A second independent family of time translates

We use the following consequence of [the single-letter lemma](last_analytic.md). For any \(t,t'>0\) and \(v\in O\),
\[
            (f\otimes 1)K_t v\in\operatorname{ran}K_{t'}
                                 \quad\Longrightarrow\quad v=0 . \tag{L66}
\]
Indeed take inner products in the second variable against each even eigenfunction. The corresponding coefficient of \(K_t v\) is an odd heat vector on the first sphere. Its product with \(f\) is a heat vector at \(t'\). Both therefore lie in the range at the positive time \(\min(t,t')\). The first must be constant and thus zero by oddness. Taking all coefficients and using injectivity proves (L66).

Fix a listed \(t>0\). As \(s\) runs over the \(J_D\) sums including zero, the images
\[
                     K_s M_{f\otimes1} K_t \mathscr R_O(2D)
\]
form a direct sum and each has dimension \(\dim\mathscr R_O(2D)\). To see this, cancel the smallest time \(s_0\) in any putative relation by injectivity. If other terms remain, the term at \(s_0\) belongs to the range at the smallest *positive* difference \(s-s_0\). If no others remain its value is zero. Either possibility forces the original vector at \(s_0\) to vanish by (L66). Repeat. No inverse microscopic action and no lower bound on differences of sums is needed. By (L64) all the images are in \(\mathscr R_E(3D+1)\). We have proved
\[
                  |B_{3D+1}(o)|\ge J_D\dim\mathscr R_O(2D)
                                      \ge \tfrac13 kJ_D^2.        \tag{L67}
\]
The same choices of \(B,T\) and monotonicity as in LD give (L61) and the stated arithmetic improvement. In particular the exponent exceeds \(2r\), proving the integer exclusion.

## 5. Eight observations

For \(b=f\otimes h\) we claim that if \(u\) and \(bu\) are heat vectors on the product at some common positive time, then \(u\) is constant. To prove this, fix the second spatial point \(y\) with \(h(y)\ne0\). Evaluating a product heat vector there gives a first-factor heat vector at the same time, since the second heat maps \(L^2\) continuously to bounded functions, also after tensoring with identity as a map to a Hilbert-valued point evaluation. Thus \(u(\cdot,y)\) and \(f u(\cdot,y)\) are heat vectors. The analytic lemma makes \(u(\cdot,y)\) constant. The points in question are dense by the regular zeros of \(h\), hence \(u\) is independent of its first variable everywhere. The analogous argument at any first point with \(f\ne0\) gives constancy in the second variable.

At order eight put \(\mathscr R(D)=U^*\operatorname{span}\{\delta_y:y\in B_D(o)\}\) and \(d_D=\dim\mathscr R(D)\). For fixed listed \(t>0\), by (L62) on the full space,
\[
              K_t\mathscr R(D)+b K_t\mathscr R(D)
                               \subset\mathscr R(D+1).
\]
The intersection of the two summands has dimension at most one. Indeed if \(b K_t v\) is a heat vector then \(K_t v\) is constant by the preceding argument, but \(b K_t v\) may still be a nonzero multiple of \(b\). The multiplier is injective since its zero set has measure zero, so \(d_{D+1}\ge 2d_D-1\).

There is a uniform start. At each site the evaluation row pairs nontrivially with the unit. If \(d_1=1\), then the heat and multiplication images of the same nonzero row are linearly dependent. The product of the nonconstant eigenfunctions has no positive-volume level set: for almost every \(y\) with \(h(y)\ne0\) this follows from the regular level property of \(f\), since \(f\) is Morse with two extrema. This contradicts the dependence. Hence \(d_1\ge2\). In particular \(d_D\ge1+2^{D-1}\) for \(D\ge1\).

For the asserted \(2^D\) count, also use the letter \(f\otimes 1\). The three images of any nonzero row at the first step under \(K_t\), \((f\otimes1)K_t\) and \(bK_t\) are independent. Indeed a nontrivial scalar relation would make a function \(c_0+c_1 f(x)+c_2 f(x)h(y)\) vanish on a set of positive product measure, impossible by the same level-set argument first in \(y\) and then in \(x\). Thus \(d_1\ge3\), and the recurrence gives \(d_D\ge 1+2^D\) for all \(D\ge1\). For \(D=0\) the site itself supplies the required count. This completes L6. \(\square\)

This jump concerns one fixed non-flat product and full positive-gap words. The even-odd argument uses the additional sixth-order inclusion into the even-even sector, not an identification of the entire multiplication on the triple space at six.
