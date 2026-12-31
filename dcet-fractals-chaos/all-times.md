# A Cantor set of predictive states at every positive heat time

The scalar threshold theorem assumes an isolated leading eigenletter. A different argument works for any nonconstant real eigenletter on any closed connected smooth manifold, at every fixed positive time. It also leads to a finite prediction horizon on the square torus. Here a prediction horizon of \(N\) means knowledge of the **joint conditional law of the next \(N\) symbols**. It is a vector of probabilities, accessible from exact ratios of observed words. It does not mean that one sample of \(N\) future outcomes suffices to identify anything.

## 1. An experiment with guaranteed recovery

Let \(f\) be a centered nonconstant real Laplace eigenletter with extrema \(m<0<M\), and choose
\[
           a_+=(f-m)/(M-m),\qquad a_-=1-a_+.
\]
For \(0\le u<1\) put \(a_s^u=(1-u)a_s+u/2\). Each observed word is calculated from the given one-letter-per-time data by expansion. At \(u=0\) one likelihood vanishes at each extremum. At \(u>0\) both are strictly positive.

**Theorem 19.** At every fixed \(t>0\), there is \(u_0(t)>0\) for which all \(0\le u\le u_0(t)\) have the following properties.

* The full conditional future law, given the infinite past, is a continuous one-to-one function of that past. Its image is compact, with Cantor topology, and deleting the latest past sign is conjugate to the full binary shift.
* Updates using a common newly observed sign forget initial information exponentially. Under the stationary law the deterministic deletion map has positive entropy. The law and the coding are shared by every exact comparison.
* Some finite list of probabilities suffices to identify the newest sign uniformly over all pasts. This last assertion alone leaves the uniform finite horizon for recovering the whole past open in general.

Let \(K=e^{-tL}\), and let \(0<c\le K(x,y)\le C\) on the compact space. Every predicted density \(v\) immediately before an observation lies between \(c\) and \(C\), and the update is
\[
               F_s v=K(a_s^u v)/\int a_s^u v .
\]
Every sign has probability at least \(c\min_s\int a_s^u>0\). Thus every finite word occurs. For uniform forgetting apply the conditioned-transition argument of [Theorem 10 §4](approximation.md): the normalized next-state kernel given a common remaining observed suffix is \(K(x,y)h(y)/\int K(x,z)h(z)\,dz\), which dominates \((c/C)h(y)/\int h\). Zeros of a likelihood cause no problem. The final unconditioned heat gives a uniform sup norm bound on the difference by a constant times \((1-c/C)^{j-1}\) after \(j\) common signs. Thus the infinite-past limits exist uniformly, are continuous in past and \(u\), and agree with the conditional future probabilities by the finite ratios. The entropy lower bound follows by averaging binary entropy on the compact interval of sign probabilities away from zero and one.

At \(u=0\), if \(F_+v=F_-w\), injectivity of heat gives equality of the normalized products \(a_+v/\int a_+v=a_-w/\int a_-w\). Both sides are continuous. Evaluation at a minimum of \(f\) contradicts \(w\ge c\). For \(u>0\) the same contradiction follows for sufficiently small \(u\) by the uniform prior and normalization bounds at that minimum. For a common sign each \(F_s\) is injective: undo heat, cancel the likelihood on the dense open set where it is positive and use continuity and normalization. Density follows because an eigenfunction of nonzero energy cannot have a nonzero constant value on an open patch. Hence equality of predicted densities implies equality of successive past symbols and thus of the pasts.

It remains to check observability. The closed reached space \(W\) is the closed span of the unnormalized propagated words in these two likelihoods. It contains every predicted density by closure. Each propagated word is a future test with one initial blank, using reversibility to order letters. Agreement of all future probabilities therefore makes the two predicted densities equal in \(W\). The compact disjoint images with opposite newest signs have positive separation in the product topology of all future probabilities. A finite set of coordinates already separates them by compactness. The shift assertions follow by the continuous bijection and stationarity.

## 2. Finite horizon at every fixed step for the cosine

**Theorem 20.** On the square torus take \(f=\sqrt2\cos x_1\). At every \(t>0\), for the readout of Theorem 19 there is a finite horizon \(N(t)\) separating **all** pasts, uniformly over \(0\le u\le u_0(t)\) after reducing \(u_0(t)>0\) if necessary. In fact the claim applies on any compact interval of readout parameters on which the two newest-sign density images are disjoint and the letter coefficient is nonzero, provided both likelihoods have a common positive minimum. At an endpoint with zeros we use the separate estimate below.

The reached space is the even cosine space with modes \(e_j=\sqrt2\cos(jx_1)\), \(j\ge1\), and the unit. The heat multipliers are \(\lambda_j=e^{-tj^2}\). The conditional moments of the next \(k\) signs test polynomials of degree \(k\) in the cosine with nonzero top coefficient. In fact each likelihood difference multiplies by \((1-u)\cos x_1\) and each heat multiplies the current top coefficient by \(\lambda_j>0\). Induction and marginalization show that the joint law through \(N\) determines the predicted-density coefficients through mode \(N\).

To take care with normalization, compare **unnormalized** positive inputs. Write \(P_N\) for projection through mode \(N\), including the unit, and \(Q_N=I-P_N\). For two pasts having opposite newest signs the corresponding predicted densities \(v,w\) range over disjoint compact subsets of the affine hyperplane \(\int v=1\). For every scalar \(a>0\), the vector \(v-aw\) is nonzero. Normalizing instead as \(s v-(1-s)w\), \(0\le s\le1\), gives a compact family avoiding zero uniformly. It lies in the cone
\[
                   \|Q_N h\|\le \delta_N\|P_N h\|,\qquad
                           \delta_N=e^{-t N^2/2}
\]
for all sufficiently large \(N\), since each predicted density is heat applied to a probability density of uniformly bounded norm.

For a common sign, set \(b=a_s^u=(1\pm(1-u)\cos x_1)/2\). On the span through \(N\) its compressed multiplication is bounded below in quadratic form by \(c_0/(1+N)^2\), uniformly in \(u\). Indeed a unit trigonometric polynomial in this space has square modulus at most \(2N+1\) by Cauchy–Schwarz. A sufficiently short interval of length \(c_1/(1+N)\) around the possible zero contains at most half its mass, and outside it \(b\gtrsim(1+N)^{-2}\). This estimate also handles a zero exactly at an extremum.

Use the wider cone \(\|Q_N h\|\le c_0\|P_N h\|/(2(1+N)^2)\), containing the initial differences. Then for \(h'=K M_bh\)
\[
       \|P_N h'\|\ge\lambda_N\,\frac{c_0}{2(1+N)^2}\|P_Nh\|,
          \qquad
       \|Q_N h'\|\le2\lambda_{N+1}\|P_N h\|.
\]
The ratio \(\lambda_{N+1}/\lambda_N=e^{-t(2N+1)}\) makes the wider cone invariant for a large fixed \(N\). Apply this to a difference at its first split, followed by the common more recent prefix. The positive scalar \(a\) is taken to be the ratio of final unnormalized masses so the output is proportional to the difference of the two normalized forecasts. Nonzero projected difference and equality of their constant coordinates force a difference among the first \(N\) nonconstant harmonics. This proves the claim. The same argument gives a positive exponential lower separation for histories first differing \(j\) signs back, because the initial combination has a uniform positive norm and both normalizers are at most one. Explicitly, for common unnormalized product \(T\), let \(I_v=\int T v,\ I_w=\int T w\). Starting at \(h=(I_w v-I_v w)/(I_v+I_w)\), the normalized difference is \((I_v^{-1}+I_w^{-1})Th\), with factor at least two. Together with uniform forgetting this gives strictly positive finite Hausdorff dimension of the conditional-law image for the finite horizon, measured in ordinary Euclidean coordinates.

## 3. Assumptions and scope

These are features of the probability law obtained by affine expansion. At the extremal readout it may be impossible to implement these exact likelihoods as nonnegative functions of the instantaneous microscopic mark. For example, [the radial obstruction](alphabet-lower-review.md) and unit mean square show that each torus realization has a site with \(|Y_j|>1\). Taking \(\theta=\arg Y_j\) there gives a rotated letter \(\sqrt2\cos(x_j-\theta)\) whose transported extremal plus likelihood exceeds one. The offending rotation can depend on the realization. The normalized word law itself is fixed by the data regardless of such implementations. The weak-readout results near \(r=1/2\) give the smaller, uniform and sharp horizon of three signs in [the transition proof](transition.md). All constructions keep the microscopic separation positive.
