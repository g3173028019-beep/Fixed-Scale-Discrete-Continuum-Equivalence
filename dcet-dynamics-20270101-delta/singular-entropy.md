# Polynomial complexity on singular geodesics by frequency gaps

Assume [SR](sumrank.md) with a closed connected smooth Riemannian \(d\)-manifold and smooth real marks generating a gradient algebra \(\mathcal A\) of differential rank \(d\) somewhere. The rank hypothesis concerns a single point. We use the finite-frequency consequence on every geodesic, [the finite analytic cover](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_analytic.md), [the separating tuple of GD4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/geo_final_dynamics.md), [the Poisson contraction of AG3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_gd.md) and [PH-U](horizontal.md). The argument here gives an exact countably stabilized polynomial entropy, an exact variable-horizon entropy, and a quantitative upper estimate on arbitrary subsets defined by frequency gaps. In particular it covers geodesics entirely contained in the singular set.

## 1. Two exponents and a frequency rank

For a subset \(E\) of the unit tangent bundle write \(N(E,T,\epsilon)\) for the number of sets of orbit diameter at most \(\epsilon\) on \([0,T]\) needed to cover it. Put
\[
 \begin{split}
 p_U(E)&=\lim_{\epsilon\downarrow0}\limsup_{T\to\infty}
                    \frac{\log N(E,T,\epsilon)}{\log T},\\
 p_c(E)&=\inf_{E\subset\bigcup_i E_i}\sup_i p_U(E_i).
 \end{split}
\]
Use countable covers in the second line. Define \(p_B(E)\) by the same variable-length open-cover criterion as Bowen entropy in [C](caps.md), with costs \(T^{-s}\) at horizon \(T\ge1\). Equivalently, for every fixed tolerance and minimum horizon require arbitrarily small total cost, and take the infimum over such exponents \(s\ge0\). These quantities are independent of the compatible metric by uniform continuity on the compact ambient space. Countable stability of \(p_B\) and fixed-horizon covers give \(p_B\le p_c\le p_U\).

For a finite tuple \(F\) of gradient-algebra elements, let \(r_F\) be the maximal regular rank of the ordered active frequency vector on unit states, as in (PH16). Let \(r_*=\sup_F r_F\le d-1\). The ranks are integers.

**Theorem SE.** The actual geodesic flow satisfies
\[
                  p_B(SM)=p_c(SM)=r_* .                           \tag{SE1}
\]
The same holds on the finite cover. A single specific tuple of regular numerators and a common denominator described below attains \(r_*\). On a countable compact cover of the full unit tangent bundle, each member satisfies the upper estimate \(N(E,T,\epsilon)\le C_{E,\epsilon}(1+T)^{r_*}\). The constant is allowed to depend on the piece. Section 4 quantifies the only dependence on the piece in our proof.

The lower bound holds for every \(F\). Choose the compact regular parameter patch of [PH-U, §7.4](horizontal.md) with \(r_F\) coordinates of the frequency vector ranging over a box, disjoint small intervals for the distinct frequencies and nonzero amplitudes uniformly bounded away from zero. A sufficiently small signal-diameter set on \([0,T]\) projects into a frequency set of diameter \(O(1/T)\) in each chosen coordinate. Indeed testing the difference against the first frequency as in PH-U excludes any difference above \(B/T\) for large fixed \(B\). Uniform continuity makes small state orbit diameter sufficient. Every variable cover of the patch must cover the frequency box, so ordinary volume gives a positive lower bound on \(\sum T^{-r_F}\). This works on the cover or the original bundle by using lifted or original tests. Rank zero needs no argument.

## 2. One fixed tuple including singular contractions

We recall why the geometric inputs to GD4 and AG3 are available in this formulation. [SR, §§3–5](sumrank.md) provides finite spectral support for every differential word and uniformly bounded term counts for the trigonometric signal of any fixed expression in \(\mathcal A\). The [analytic cover proof, §§2–4](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/lead_analytic.md) uses these properties, the full-rank tuple and spectral closure. The fixed nonzero Gram determinant is nonzero almost everywhere by finite spectral support. The words on the constant contain each reached spectral projection of each word by interpolation on its finite support. Thus the reached smooth finite sums on the cover span a dense subspace of smooth invariant functions in each \(C^j\) norm. These are the inputs used in GD4's finite separation argument. The larger premise of a complete band enters none of these steps.

Write \(X\) for the resulting cover and \(D\) for the finite isometric group. Choose a finite separating tuple \(h=(h_1,\ldots,h_l)\) of invariant reached finite sums. As in (GD3), choose a common positive power \(A\) of a nonzero gradient Gram determinant so that
\[
                     U=(A,Ah_1,\ldots,Ah_l)\in\mathcal A^{l+1}.
\]
Here and below gradient functions on \(X\) refer to pullbacks. The identity follows by writing the Laplacian on the full-rank patch in the selected coordinates, whose cometric, its inverse and its derivatives belong to the gradient algebra localized at the determinant. Smoothness extends the identity.

Let \(K\) be the maximal number of distinct frequencies in \(U\) on unit trajectories, and \(r=r_U\). A monic recurrence polynomial of order \(K\) with analytic coefficients in the initial phase point has real frequency roots \(\lambda_1\le\cdots\le\lambda_K\), uniformly bounded on \(SX\), counted with multiplicity. To recall the construction, a fixed scalar combination detects all frequencies at one maximizing point. The leading Hankel determinant gives simple branches on a dense open subset of the full cotangent bundle. The finite shift-module argument of [AC, §3](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_rc.md) extends the recurrence coefficients as analytic germs by integral closedness. The argument uses no immersion of \(U\). The dense locus remains dense at unit speed by homogeneity. All components obey the same recurrence there, hence everywhere. The geodesic signal at each fixed time and its initial jets of fixed order are analytic by the analytic metric and functions. At the unit states, the compact image \(\Lambda\subset\mathbb R^K\) of the ordered root array has dimension at most \(r\) and covering numbers \(O(\delta^{-r})\). Indeed this is the closure of the regular frequency image in [PH-U, §7.4](horizontal.md), contained in a bounded semialgebraic set of dimension at most \(r\), or take its closure. The root graph in compact analytic charts is globally subanalytic by the analytic coefficient equations and real ordering.

At \(w\in SX\) let \(j(w)\) be the minimum order of a nonzero spatial jet of \(A\) at any point \(\pi G^t w\), allowing order zero. This integer is uniformly bounded by some \(J\), since \(A\) is analytic, nonzero on a connected manifold, and its order at each point is locally bounded, hence bounded by compactness. Put \(b_j=|\nabla^j A|^2\) on \(X\). For the correct \(j=j(w)\), consider the time signals
\[
         B_w(t)=b_j(\pi G^t w),\qquad P_w(t)=B_w(t)h(\pi G^t w).
\]
Their joint frequencies belong to the **fixed array**
\[
                  \mathcal L(w)=(\lambda_i(w)+\lambda_s(w))_{i\le s}.
                                                                    \tag{SE2}
\]
Repeated entries may be grouped. In particular their number is at most \(L=K(K+1)/2\). This bound is independent of \(j\). The point is that a differentiated recurrence need only raise multiplicity, never introduce new roots. Explicitly, at a state \(w\) every order-\(j\) initial derivative of the signal of \(U\) satisfies the \((j+1)\)-st power of the frozen recurrence. Differentiate the recurrence and induct on the order, or prove it at simple frequencies and pass to the limit. This holds in full cotangent coordinates and also after any fixed number of time derivatives.

At the selected order the contractions of [AG3, §6.1](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/blob/dcet-supplements-2027-01-03/dcet21/audit_gd.md) express \(j!B_w\) and \(j!P_w\) as contractions of products of **two** such jet signals. All lower jets vanish at each target point along the entire trajectory. Hence the exponential-polynomial frequencies lie among (SE2), and boundedness removes all positive time powers. The argument at order zero is simply multiplication. This proves the assertion. In particular \(B_w\) is nonzero as a function of time even on a wholly singular orbit.


## 3. Normalization and uniform connected lifts

Partition the initial states according to the equality pattern of the entries of (SE2), their order, and the value \(j(w)\). This is a finite definable partition in compact analytic charts. Indeed \(j(w)\) is determined by which \(b_l\circ\pi G^t w\) vanish identically on a fixed short interval, since the signals are analytic in \(t\). Quantification over that interval is definable using the analytic flow there, with finitely many charts if necessary. The coefficients of \(B_w,P_w\) on the resulting distinct list are definable by their first \(L\) time derivatives at zero and Vandermonde inversion. Keep zero coefficients where necessary. No long-time interval enters these definability statements.

Divide both \(B_w,P_w\) by the Euclidean norm of the coefficient vector of \(B_w\), writing \(\widetilde B_w,\widetilde P_w\). This norm is positive by §2. The normalized denominator is bounded by \(\sqrt L\) at every time, and the normalized numerator by \(\sqrt L\sup |h|\). Time averaging against each individual exponential gives the same upper bound for each coefficient of the numerator. Thus the resulting data on every part are a bounded tuple of \(P\le 2L(l+1)\) real amplitude coordinates and an ordered joint frequency list in a fixed linear projection of (SE2). All frequency images have covering counts \(O(\delta^{-r})\) at resolution \(\delta\), by the estimate for \(\Lambda\).

Consider a horizon \(T\ge1\) and a target state accuracy \(\epsilon>0\). There exist \(\sigma>0\) small and constants \(C_\epsilon,c_\epsilon>0\) such that the states satisfying
\[
 \inf_{0\le t\le T+1}\ \max_{0\le s\le\sigma}
              |\widetilde B_w(t+s)|\ge\eta,\qquad 0<\eta\le1,       \tag{SE3}
\]
have covering count on the **actual lifted unit bundle** at most
\[
                  C_\epsilon(1+T)^r\,\eta^{-r-2L(l+1)}.             \tag{SE4}
\]
No definability of the long-time condition (SE3) is needed.

To prove this, first choose \(0<\tau<\min(1,\operatorname{inj}X)\). The map \(w\mapsto(\pi w,\pi G^\tau w)\) is an embedding by the short exponential inverse. Choose a position accuracy so small that closeness to this accuracy at both times implies state accuracy \(\epsilon\). Then choose a smaller \(\delta\) whose product by \(2|D|\) lies below this position accuracy. Since \(h\) embeds \(X/D\), there is a tolerance \(\alpha>0\) for its values giving quotient position error below \(\delta\). Choose \(0<\sigma\le1\) small enough that each \(h\)-signal changes by at most \(\alpha/4\) over time intervals of that length, uniformly by compactness.

On each part of the fixed partition, cover the frequency lists by boxes of width \(c_\epsilon\eta/(T+2)\) and the normalized amplitudes by boxes of width \(c_\epsilon\eta\). The number of pairs of boxes satisfies (SE4) up to a constant. The preimage of each pair in a fixed chart, **before** imposing (SE3), has uniformly boundedly many connected components by the [o-minimal uniform finiteness theorem for definable families](https://perso.univ-rennes1.fr/michel.coste/polyens/OMIN.pdf#page=30). Here the only variable parameters of the definable family are box endpoints. One may use a fixed finite compact chart cover.

On a component containing one point \(w\) satisfying (SE3), let \(w'\) be arbitrary. For all \(0\le t\le T+2\) the normalized signals differ by at most \(C c_\epsilon\eta\) by their expansions. For any \(0\le t\le T+1\) use \(s\) from (SE3) for \(w\). At \(t+s\) the exact identity \(\widetilde P=\widetilde B h\) gives
\[
 |h(\pi G^{t+s}w)-h(\pi G^{t+s}w')|
                 \le (1+\|h\|_\infty)C c_\epsilon .
\]
Indeed one subtracts the numerators and the denominators times the second bounded value, dividing only by the first denominator. Take \(c_\epsilon\) small and move back by \(s\). The quotient positions of **the entire component** are within \(\delta\) of the reference quotient at each time. At any one time its connected position image lies in the union of \(|D|\) balls of radius \(\delta\) around translates of the reference position. Its diameter is at most \(2|D|\delta\) by a chain of intersecting balls. The two-position inverse now works at every time through \(T\). Count all components containing such a reference. This proves (SE4) without having to control the connected pieces cut out by (SE3).

## 4. A quantitative small-gap alternative

Let \(\Delta(w)\) be the smallest gap between distinct active frequencies of \(B_w\), truncated at one, with value one if only one is active. For \(0<\delta\le1\),
\[
 N(\{w:\Delta(w)\ge\delta\},T,\epsilon)
   \le C_\epsilon(1+T)^r\,\delta^{-(L-1)(r+2L(l+1))}.             \tag{SE5}
\]
Indeed for \(k\le L\) distinct denominator frequencies \(\nu_j\) take a fixed step \(s_0>0\) so small that \((L-1)s_0\le\sigma\) and that all \(s_0\nu_j\) lie in \([-\pi/2,\pi/2]\). The \(k\) values of the normalized denominator at \(t+i s_0\), \(0\le i<k\), are its Vandermonde matrix on \(e^{is_0\nu_j}\) applied to the coefficient vector with unit phases. The inverse matrix entries are coefficients of Lagrange interpolation polynomials and their absolute values are \(O_\epsilon(\delta^{1-k})\). Since the vector has norm one, at least one value has magnitude \(\ge c_\epsilon\delta^{L-1}\). This gives (SE3) at every time and proves (SE5).

In particular the closures of \(\{\Delta\ge1/m\}\), \(m\ge1\), give a countable compact cover with the required bounds. Closures preserve each finite covering bound by taking the closures of the covering pieces. Passing down by the finite Riemannian cover cannot increase those upper bounds. The lower bound of §1 and \(r\le r_*\) now show that \(r=r_*\), proving Theorem SE. In particular **every** tuple \(U\) constructed as in §2 attains the same rank, independently of the clearing power or the finite separating list.

For the unrestricted fixed-horizon problem (SE5) gives \(O_\epsilon(T^{r+o(1)})\) on every family where \(\Delta(w)\ge T^{-o(1)}\). A larger exponent must come from genuine polynomially small **nonzero** gaps in the denominator frequencies on some sequence. Exact coincidences are grouped before computing the gap. Equation (SE4) also shows that on such a sequence a normalized denominator must become polynomially small on an entire short interval, not merely at one time. The unnormalized determinant itself may be arbitrarily small without any loss in these estimates.

There is one useful global case. If \(r_*=0\), the compact definable frequency image is finite by its dimension bound. Hence the gaps in (SE2) are uniformly positive after grouping coincidences and (SE5) gives bounded covering numbers on the full unit bundle for every fixed tolerance. Equivalently the actual geodesic flow is equicontinuous. The converse follows immediately from the lower bound.


## 5. The actual flow with a small exceptional set of times

Frequency collisions can be handled uniformly at all states for a second experiment. In each covering piece allow one **common** measurable set of exceptional times of length at most \(\eta T\) inside \([0,T]\). Require that at every other time the entire image of that piece have diameter below \(\epsilon\) in the actual unit bundle. Write \(N_{\rm exc}(T,\epsilon,\eta)\) for the minimal number of such pieces. This requirement is stronger than small average distance for each pair separately.

**Theorem SE2.** Put \(C=(L-1)(r+2L(l+1))\). For \(T\ge1\), \(0<\eta\le1/2\), there is an upper bound
\[
       N_{\rm exc}(T,\epsilon,\eta)
                    \le C_\epsilon (1+T)^r \eta^{-C}.               \tag{SE6}
\]
For sufficiently small fixed \(\epsilon,\eta\), the matching lower bound is \(c T^r\). The same lower and upper exponents hold for the normalized \(L^p\) orbit metrics at every fixed \(1\le p<\infty\), and for the corresponding variable-horizon tests. In particular one can discard a proportion \(1/\log(2+T)\) of times while retaining the sharp exponent of the gradient signals. These estimates refer to all initial states, with no minimum gap or nonzero amplitude assumption.

### 5.1. Stable coordinates in a collision

Rescale time by \(s=t/(T+1)\in[0,1]\). Write \(\beta_i=(T+1)\nu_i\) for the ordered distinct frequencies in (SE2) on a fixed part, including zeros of the amplitudes where needed. Partition them into consecutive clusters by joining adjacent entries at gaps at most one. For one cluster \(\beta_1,\ldots,\beta_m\) use the basis
\[
         D_j(s)= [\beta_1,\ldots,\beta_j]\,(\beta\mapsto e^{i\beta s}),
                           \qquad 1\le j\le m,
\]
the usual divided differences. The coefficients of a sum \(\sum c_i e^{i\beta_i s}\) in this basis are \(\sum_{i\ge j}c_i\prod_{l<j}(\beta_i-\beta_l)\) by Newton interpolation, applied within each cluster. Thus the new coefficient data and the clustering conditions are definable with \(T\) as one real parameter. The basis functions themselves do not enter the definability argument.

The Gram matrix of the combined basis on \([0,1]\) has upper and lower eigenvalue bounds depending only on \(L\). Also each basis function has a uniform Lipschitz bound as a function of its frequency entries at each such \(s\). For the latter use the simplex integral of
\[
                       (is)^{j-1}\exp\!\left(is\sum u_i\beta_i\right)
\]
over \(u_i\ge0,\sum u_i=1\) with simplex volume \(1/(j-1)!\). This formula follows by induction from the fundamental theorem of calculus, or termwise integration of the exponential series. It also defines the confluent limit at coincident nodes.

For the lower Gram bound, along any sequence fix the cluster sizes and pass to subsequences on which each successive gap between clusters has a finite limit or tends to infinity. Group neighboring clusters separated by bounded gaps. Inside each group subtract the first frequency, removing a common unit phase. Then all nodes converge after extraction. The limiting functions are independent. Within a cluster the \(j\)-th function vanishes to exact order \(j-1\) at zero by the simplex formula. Its span across the cluster lies in the solution space of the constant coefficient equation with those roots and multiplicities, by taking limits in the equation. Distinct clusters have disjoint limiting root sets since their separations were at least one, so their solution spaces are independent. Across groups all cross inner products tend to zero since the removed phases diverge relative to one another and the remaining functions converge uniformly. Thus the limiting Gram matrix is positive definite block by block. Compactness by subsequences proves the uniform lower bound. The upper bound is immediate from the integral.

Normalize the coefficient arrays of \(B,P\) in this new basis by the Euclidean norm of the denominator's new coefficients. On \([0,1]\) the normalized denominator has supremum bounded below by a positive absolute constant for the fixed \(L\). The coefficients of the normalized numerator are bounded uniformly by the lower Gram estimate, since the numerator is the denominator times the bounded signal \(h\).

### 5.2. A single exceptional set for a whole component

For the normalized denominator of one reference point the [Turán–Nazarov estimate, Chapter 1](https://www.mathnet.ru/links/035ada174a00aa95c9daaf9d265772bc/aa397.pdf#page=1) gives
\[
 \left|\{s\in[0,1]:|\widetilde B((T+1)s)|<\xi\}\right|
                  \le C_L\xi^{1/(L-1)}
\]
for \(L>1\) and small \(\xi\). It applies to the original at-most-\(L\) distinct imaginary exponentials, irrespective of the basis used for normalization. When \(L=1\) a fixed sufficiently small threshold has no exceptional set.

Use the boxes of §3 at widths \(c_\epsilon\xi/(T+1)\) on the original frequencies and \(c_\epsilon\xi\) on the new normalized amplitudes, additionally fixing the clustering pattern. The Gram and Lipschitz estimates just proved ensure uniform signal error at most \(C c_\epsilon\xi\) on \([0,T+1]\). The component bound is still uniform because the box conditions, parameter \(T\) and all rescaled coefficient computations form one fixed definable family. For each component choose a reference. Outside its small-denominator set, the same division as in §3 gives small quotient position error on the **whole** component. By connectedness the ordinary position image has small diameter there. Discard also the translate of the bad set corresponding to the second position at \(t+\tau\). The two-position inverse gives small state diameter throughout the remaining times. Taking \(\xi=c_L\eta^{L-1}\) with small \(c_L>0\) ensures that the total discarded length does not exceed \(\eta T\). The box count is (SE6). Projection to \(SM\) preserves the estimate.

For the lower bound, the frequency test in §1 uses only a normalized integral against a character. A pair with state distances below \(\epsilon\) off a set of length \(\eta T\) has the mean norm of its signal difference bounded by the modulus of continuity at \(\epsilon\) plus \(2\|F\|_\infty\eta\). Hence the same projected volume argument proves both the fixed and variable lower bounds. For the normalized \(L^p\) metrics use Hölder and the Lipschitz bound on \(F\) for a smooth ambient metric. Conversely the exceptional-set estimate bounds each \(L^p\) diameter by \((\epsilon^p+\eta\,\mathrm{diam}(SM)^p)^{1/p}\). Compactness makes the limiting exponents independent of the compatible metric.

The argument of this section controls common exceptional times by measure. It does not replace a uniform orbit-diameter bound at those times.


## 6. The original marks already give the whole rank

In fact \(r_*=r_F\) for the original finite list of measured marks \(F\), even if the marks themselves nowhere form an immersive tuple. This is useful when comparing with the observable flow.

On any dense open intersection of regular patches for \(F\) and a fixed finite tuple \(U\) in \(\mathcal A\), write \(\nu\) for the distinct active frequencies of \(F\). Each expression of cost \(m\) has frequencies among the sums of at most \(m\) entries of \(\nu\) with blanks allowed. To see this, take the cotangent extension of the local amplitude and frequency formulas by speed homogeneity. A state derivative of an exponential with varying frequency retains that frequency with polynomial factors of time. Products add the labels. For gradient pairing use
\[
    \Gamma(f,g)\circ G^t
       =\{f\circ G^t,\,\partial_t(g\circ G^t)\},
\]
where the second entry means the time derivative of \(g\circ G^t\), and the bracket has the convention \(\{f,\{g,H\}\}=\Gamma(f,g)\). This follows from the symplectic flow property. The initial-coordinate differentiations in that bracket introduce no other labels. All steps are finite sums with smooth local amplitude functions times polynomials in time. After grouping identical frequencies boundedness kills positive time powers. Thus each active frequency of \(U\) is an integer linear combination of the measured ones chosen from a fixed finite list. One may avoid any grouping ambiguity by restricting to the dense open subpatches where all pairwise coincidences in the finite list are locally constant. Analyticity gives such subpatches. There the rank cannot exceed \(r_F\), and continuity of the regular frequency derivatives gives the bound throughout the regular locus of \(U\). The reverse inequality follows by including the marks in the supremum.

In particular every frequency in the singular contractions of §2 lies in the finite sumset of the **extended** ordered measured roots with cost at most twice the largest cost in \(U\), by taking regular limits. Consequently a uniform positive gap for all these bounded-cost sums after grouping coincidences gives the unrestricted \(O_\epsilon((1+T)^{r_F})\) bound. The small-gap alternative only needs near-relations of a fixed finite list of integer combinations of the original measured roots.
