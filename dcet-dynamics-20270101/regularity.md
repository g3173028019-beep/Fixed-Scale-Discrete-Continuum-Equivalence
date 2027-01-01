# What the jumps of a chaotic forecast remember

The stationary law of an ordered binary past gives an interval coordinate without choosing a symbolic metric. In that coordinate the next-sign forecast is the derivative of an inverse branch of the past-deletion map. For a fixed spectrally isolated Laplace eigenletter at weak readout, **the jumps on any open subinterval determine the entire observed process, even with an unknown bi-Lipschitz change of the horizontal coordinate, bounded multiplicative distortion of jump magnitudes and arbitrary continuous contamination** (R8 and R10). The same jumps determine every pointwise Hölder exponent. A forced long run near a jump creates a linear part of the spectrum which ordinary invariant Gibbs sampling misses.

We give the full pointwise spectrum at every parameter in the cosine transition window, and the dimensions of the graph and of its exact exponent levels for almost every parameter. The latter proof uses a uniform small-ball estimate for entire families of nonstationary symbolic laws. All the rank intervals, jumps and exponents are at fixed positive readout and fixed positive step.

## 1. From a process to a function and back

Write \(\Sigma=\{-,+\}^{\mathbb N}\), newest symbol first, with the lexicographic order. Suppose a stationary law \(\nu\) has full support, no atoms and a continuous conditional probability \(\pi(z)\) of the next plus, bounded away from zero and one. Define
\[
 X(z)=\nu\{y:y<z\},\qquad q(X(z))=\pi(z).
\]
At the countable adjacent pairs \(w-+^\infty,w+-^\infty\) take the second value, with the evident convention at 1. The cylinder \([w]\) projects to a closed interval \(I_w\) of length \(L_w=\nu[w]\), with disjoint interiors at fixed depth. Write \(c_w\) for its child boundary. The rank \(X\) pushes \(\nu\) to Lebesgue measure. The coding has just the indicated double addresses. The function \(q\) has both one-sided limits everywhere in the interior, by continuity on the coded space. Its closed graph \(\Gamma\) is the compact image of \((X,\pi)\), adding at most countably many points to its ordinary graph. We do not fill in vertical segments.

**Proposition R1 (inverse branches).** With \(p_+=q,\ p_-=1-q\), put
\[
 B_-(x)=\int_0^x p_-(u)\,du,\qquad
 B_+(x)=B_-(1)+\int_0^x p_+(u)\,du .
\]
Then \(X(sz)=B_s(X(z))\). The interval map \(T=B_s^{-1}\) on the respective interiors preserves Lebesgue measure, expands uniformly and models deletion of the newest symbol off a countable set. In particular \(q\) modulo null sets determines all the word probabilities, by the lengths of \(B_{w_1}\cdots B_{w_n}([0,1])\). Its metric entropy is
\[
 h=\int_0^1[-q\log q-(1-q)\log(1-q)]\,dx .
\]

Indeed, the rank before \(sz\) consists of the earlier first-symbol class, if any, plus the integral of the conditional chance of \(s\) over older pasts before \(z\). This gives the branch identity. Invariance follows by summing the two derivatives, and the entropy by the conditional entropy formula. Conversely any measurable \(q\) with these bounds generates two increasing contracting inverse branches by the integrals. Lebesgue measure for the resulting map gives a stationary ordered itinerary with this same rank forecast almost everywhere, by change of variables and shrinking cylinders.

The order of the symbols and the observation experiment are inputs. The invariant rank and this interval representative then follow from the observation law. The reconstruction concerns that law and its deletion dynamics. It does not identify invisible factors of a realization.

## 2. The transition experiment and the inverse modulo continuous functions

Use the [cosine transition](../dcet-fractals-chaos/transition.md) with
\[
 r=\tfrac12+\tfrac12\epsilon^2+\rho\epsilon^4,\qquad |\rho|\le1,
\]
at sufficiently small fixed \(\epsilon>0\). Here \(\pi\) is the actual probability. Set \(W_w=\operatorname{diam}\pi[w]\) and
\[
 J_w=q(c_w+)-q(c_w-)=\pi(w+-^\infty)-\pi(w-+^\infty).
\]
We recall the estimates from [the pressure calculation](../dcet-fractals-chaos/dimensions.md), [the signed gaps](../dcet-fractals-chaos/transition.md) and [the normalized transversality estimate](../dcet-fractals-chaos/overlap-law.md). With negative Hölder potentials \(\psi,\phi\) and \(z\in[w]\),
\[
 L_w\asymp \exp S_{|w|}\psi(z),\qquad
 W_w\asymp \exp S_{|w|}\phi(z),\qquad P(\psi)=0.                 \tag{R1}
\]
Both child-to-parent ratios lie in a fixed compact subinterval of \((0,1)\). Here \(S_n\) denotes the shift sum and \(P\) full-shift pressure. Constants in width comparability may depend on the fixed strength, since \(W_\varnothing\asymp\epsilon^2\). For \(\tau\) the reversal of \(w\),
\[
 J_w/W_w=\epsilon^4\bigl[A+C U(\tau)+O(\epsilon^2)\bigr],\quad
 A=1/30-2\rho,\quad
 U(\tau)=\sum_{i<j}256^{-i}8^{-(j-i)}\tau_i\tau_j,              \tag{R2}
\]
where the constant \(C=(1-2/512)/(4\cdot15\cdot511)>0\) is independent of the parameters. The error is uniform over words. Consequently there is a fixed two-letter marker \(m_0\), depending only on the sign of \(A\), with
\[
                     |J_{w m_0}|\ge c W_w\quad\hbox{for all }w. \tag{R3}
\]
Indeed \(U\) differs from \(\tau_0\tau_1/8\) by at most \(256/1785-1/8<1/40\). Choose \(++\) if \(A\ge0\) and \(-+\) otherwise. Here \(c>0\) can depend on strength.

**Theorem R2 (three landmarks).** On this family the jump locations and sizes of \(a q+g\), with unknown \(a\ne0\) and arbitrary continuous \(g\), uniquely recover \(r,\epsilon\), hence \(q\), the interval map and the complete sign law. A finite set of the largest jumps suffices with a uniform bound on its size.

For \(w=-,--,-+\), the three leading terms in brackets in (R2) are \(A,A+C/8,A-C/8\). At least two have absolute value \(\gtrsim |A|+C\), uniformly in \(A\). The corresponding widths are comparable to \(\epsilon^2\). At arbitrary depth \(n\), every jump is bounded by \(C_1\epsilon^6(|A|+C)\kappa^n\) for a fixed \(\kappa<1\). Thus some uniform fraction of the largest absolute jump selects at least two of the indicated three and only words of a bounded depth \(N\). This rule is unchanged by \(a\) and \(g\).

At zero strength the rank boundaries through depth \(N\) are distinct dyadics. By uniform continuity of these finitely many cylinder probabilities, for small positive strength each selected boundary is assigned correctly by the nearest such dyadic. At the landmarks, direct expansion of the [word law](../dcet-fractals-chaos/prediction.md) gives, with \(v=\epsilon^2 r,\ u=\epsilon^2 r^2\),
\[
 c_-=\frac{1+v}{4},\qquad c_{--}=\frac{1+2v+u}{8},\qquad
 c_{-+}=\frac{3+u}{8}.                                         \tag{R4}
\]
The pair correlations at lags one and two are \(v,u\), and all odd moments vanish by simultaneous sign reflection. For instance \(c_{-+}\) sums the three words \(---,--+,-+-\). Any two equations give \(v,u\), hence \(r=u/v,\ \epsilon=v/\sqrt u\). This is an exact identification statement in the specified family. It does not assume a known horizontal warp, and it requires the stationary rank axis itself to be retained.

## 3. Local and global measurement by jumps

The following conclusions need only (R1), the bounded child ratios and a bounded-length marker as in (R3). In particular no genericity in the heat step is required. Denote by \(M(x,t)\) the supremum of \(|J_w|\) for \(|x-c_w|\le t\), and by \(\Omega(x,t)\) the oscillation of \(q\) on the relative ball about \(x\).

**Theorem R3.** There is \(K<\infty\) such that
\[
 M(x,t/2)\le \Omega(x,t)\le K M(x,Kt).                         \tag{R5}
\]
Everywhere the oscillation exponent
\[
 H(x)=\liminf_{t\downarrow0}\frac{\log\Omega(x,t)}{\log t}
\]
equals the pointwise Hölder exponent even when approximation by a polynomial of degree below the proposed exponent is allowed. At a continuity point it is
\[
 H(x)=\liminf_{c_w\to x,\ J_w\ne0}
                  \frac{\log |J_w|}{\log |c_w-x|}.              \tag{R6}
\]
At an actual jump it is zero. A finite derivative exists exactly when \(M(x,t)=o(t)\), and then it is zero.

For the upper bound in (R5), take two points in the ball and their first separating child boundary \(c_w\). Compare each point to the corresponding one-sided value at \(c_w\). On that side follow the nested intervals ending at the boundary until their length first falls below \(2t\). If the point has already left this chain, the last interval still containing it has length \(O(t)\), since the excluded endpoint child had length at most the distance to the boundary and a uniformly positive length ratio. Otherwise use the first interval of length at most \(2t\). In either case the side difference is bounded by its width, controlled by a jump in this interval by (R3). Use one-sided limits for boundary points. The intervening jump at \(c_w\) lies in the ball. The lower bound follows by approaching jumps on both sides.

Any polynomial approximation of error \(O(t^a)\) forces the same bound on the neighboring jumps by continuity of the polynomial. Equation (R5) then gives the approximation by the constant \(q(x)\) itself. The identical argument for \(o(t)\) proves the derivative assertion. Thus even addition of a smooth function leaves the polynomial Hölder spectrum intact. More generally the jumps alone determine the exponents of the original forecast, even if an added continuous background has lower regularity.

Let \(S>0\) solve \(P(S\phi)=0\). Then
\[
 \#\{w:|J_w|\ge t\}\asymp t^{-S},\qquad
 \sup_{x_0<\cdots<x_k}\sum_i |q(x_i)-q(x_{i-1})|^p<\infty
                    \quad\Longleftrightarrow\quad p>S           \tag{R7}
\]
for \(p>0\). Indeed the Gibbs mass for \(S\phi\) is comparable to \(W_w^S\). The first antichain of widths below \(t\) has order \(t^{-S}\) members, and its binary ancestor tree has the same order. This bounds the number of large jumps above. Stop instead at a fixed larger multiple of \(t\) and apply (R3) in each stopping cylinder to obtain the lower bound. For variation, every partition increment charges its first separating prefix at cost at most \(W_w^p\). Such prefixes are distinct by the rank order and the fixed boundary convention. The sum converges when \(P(p\phi)<0\). Conversely one may approach any finite list of jumps on both sides. Their \(p\)-sum diverges for \(p\le S\) by the counting law. At \(S=1\) the graph will have dimension one but infinite total variation.

For the stationary law write \(\chi=-\int\phi\,d\nu\). At Lebesgue-almost every rank the exponent is \(\chi/h\), as proved below. The derivative vanishes almost everywhere if \(\chi>h\) and exists almost nowhere if \(\chi\le h\). For equality, existence would imply \(W_{z|n}/L_{z|n}\to0\), hence \(S_n(\phi-\psi)(z)\to-\infty\). A centered integrable ergodic sum cannot do this on a positive-measure set. Otherwise by invariance it would do so almost surely. Put \(f=\phi-\psi\) and \(U=\sup_{n\ge0}S_n f<\infty\) almost surely. The nonnegative slack \(U-U\circ\sigma-f\) has time averages tending to zero in probability by telescoping and ergodicity, hence is zero almost surely by applying the ergodic theorem to its bounded truncations. Then \(S_n f=U-U\circ\sigma^n\) is tight, a contradiction.

## 4. The exponent spectrum, including the boundary runs

For invariant probabilities \(\eta\) write \(\lambda_\eta=-\int\psi\,d\eta\), \(\chi_\eta=-\int\phi\,d\eta\) and \(h_\eta\) for entropy. Define
\[
 \begin{split}
 P(t\phi+\beta(t)\psi)&=0,\qquad
 [b_-,b_+]=\{\chi_\eta/\lambda_\eta:\eta\text{ invariant}\},\\
 F(b)&=\max_{\chi_\eta=b\lambda_\eta}h_\eta/\lambda_\eta
       =\inf_{t\in\mathbb R}(tb+\beta(t)),\qquad
 b_*=-\beta'(S).
 \end{split}                                                    \tag{R8}
\]
We use natural logs. The [full-shift pressure facts](../dcet-fractals-chaos/dimensions.md) give analytic \(\beta\), with \(\beta(0)=1,\ \beta(S)=0\). For clarity, the variational principle gives \(\beta(t)=\max_b(F(b)-tb)\). Compactness and upper semicontinuity of entropy on the finite shift give the maximum. Mixing two invariant measures gives concavity of \(F\) by weighting their mixing coefficients by \(\lambda_\eta\). Upper semicontinuity then gives the other duality in (R8) and continuity up to the endpoints. The Gibbs law \(\eta_t\) of \(t\phi+\beta(t)\psi\) attains \(F(b)\) at \(b=-\beta'(t)\). The derivative ranges over the interior ratios by the supporting-line description, provided the ratios are nonconstant. Also \(F\le1\), and \(F(b)/b\) is maximized at \(b_*\) with value \(S\), decreasing thereafter.

In the window considered here the two constant tails have the same ratio \(\gamma=\chi_+/\lambda_+\), with the subscript indicating the constant-plus orbit. We have
\[
                     b_-<1<\gamma\le b_+,\qquad b_*<\gamma .    \tag{R9}
\]
Indeed the expansion (13) of the [dimension note](../dcet-fractals-chaos/dimensions.md) gives
\[
 \phi-\psi=\epsilon^2\sum_{k\ge1}(8^{-k}/2-3\cdot2^{-k})s_0s_k
              +O(\epsilon^3).
\]
The coefficient is \(-41/14\) at a constant sequence and \(17/18\) at an alternating one. Meanwhile \(b_*\le 1/S=1+O(\epsilon^4)\) by the [pressure threshold](../dcet-fractals-chaos/overlap-law.md). Hence the real analytic convex function \(\beta\) has no affine interval. The boundary exponent \(\gamma\) is the cost of continuing far along a constant run.

**Theorem R4 (all parameters).** Put \(E_a=\{x:H(x)=a\}\). The nonempty levels are exactly \(0\le a\le b_+\). Their Hausdorff dimensions are
\[
 D(a)=\inf_{t\le S}\bigl(ta+\beta(t)\bigr)
     =\begin{cases}
       aS,&0\le a\le b_*,\\
       F(a),&b_*\le a\le b_+ .
      \end{cases}                                               \tag{R10}
\]
Thus \(D\) determines \(\beta(t)=\max_a(D(a)-ta)\) for \(t\le S\), and hence the entire analytic pressure curve by uniqueness of analytic continuation. This last conclusion is about exact knowledge of a spectrum, with no assertion of numerical stability. The linear part reflects closeness to the boundaries of rank cylinders.

The graph statement uses
\[
 G(d,e)=
 \begin{cases}
 d,& e\ge1,\\
 \min(d/e,\ d+1-e),&0<e<1 .
 \end{cases}                                                    \tag{R11}
\]
For \(0<a\le b_+\) and \(b\in[b_-,b_+]\) with \(b\ge a\), write
\[
                   d(a,b)=\frac{aF(b)}b,\qquad
                   e(a,b)=a+\gamma(1-a/b).
\]

**Theorem R5 (graph levels).** At each fixed sufficiently small positive strength, for Lebesgue-almost every \(r\) in the window, simultaneously for all \(a>0\) in (R10),
\[
 \dim_H\{(x,q(x)):x\in E_a\}
         =\max_{b\ge a}G\bigl(d(a,b),e(a,b)\bigr),               \tag{R12}
\]
where the maximum is over the indicated symbolic ratios. For \(a\ge b_*\) this simplifies to \(G(F(a),a)\). The zero level has graph dimension zero. All these expressions are upper bounds for every parameter. In particular the graph spectrum can differ from the formal substitution \(G(D(a),a)\) on the linear part.

**Theorem R6 (whole graph and its natural law).** In the same almost-everywhere sense,
\[
 \begin{split}
 \dim_H\Gamma=\dim_B\Gamma&=1+\max(0,\beta(1)),\\
 \dim_{\rm loc}(X,\pi)_*\nu&=1+\frac{(h-\chi)_+}{h}
                                   \quad\text{almost surely}.   \tag{R13}
 \end{split}
\]
These are upper bounds for all parameters, with upper box dimension and upper local dimension respectively. In particular both equalities hold for every parameter when \(S\le1\), and the law equality holds for every parameter with \(h\le\chi\). For \(A_0=2\rho-1/30\), \(B_0=3-1/5+1/252\), the two generic excesses over one are
\[
 \frac{(A_0)_+}{\log 2}\epsilon^4+O(\epsilon^6),\qquad
 \frac{(A_0-B_0/2)_+}{\log 2}\epsilon^4+O(\epsilon^6).          \tag{R14}
\]
The support graph first exceeds dimension one at the pressure threshold in the generic sense of (R13). The typical law waits until the later memory threshold. In particular a graph of dimension greater than one may have derivative zero almost everywhere. At a fixed parameter the dimension upper bounds alone do not imply typicality in \(r\).

## 5. Proofs of the upper bounds

In a prefix \(w\) of depth \(n\) set \(\Lambda_w=-\log L_w,\ V_w=-\log W_w,\ b_w=V_w/\Lambda_w\). At large depth both costs are comparable to \(n\), and all limit ratios belong to \([b_-,b_+]\) by (R1) and compactness of empirical measures. For every rank with its selected address,
\[
                  H(x)\le\liminf_n b_{z|n},                    \tag{R15}
\]
since a ball of radius \(2L_w\) sees the cylinder oscillation. For \(H(x)=a>0\), choose points \(y\to x\) such that
\[
               |q(y)-q(x)|\ge |y-x|^{a+o(1)} .
\]
Use the first separating prefix \(w\) of the two ranks. Off the countably many endpoints, \(n\to\infty\), \(b_w\ge a-o(1)\), and
\[
                |x-c_w|\le |x-y|\le W_w^{1/(a+o(1))}.
\]
Thus the level is covered infinitely often by the two sides of the boundary inside \(I_w\) of length
\[
                   t_w=\min(L_w,W_w^{1/(a+\delta)})
\]
at any fixed small \(\delta>0\), using \(b_w\ge a-\delta\). If \(b_w\) is near a limit \(b\ge a\), the horizontal cost is \(-\log t_w=(b/a+o(1))\Lambda_w\), with errors becoming small as the ratio neighborhood and \(\delta\) shrink.

On each side the forecast diameter is bounded by
\[
                         C W_w(t_w/L_w)^\gamma.                 \tag{R16}
\]
Indeed a side ending at \(c_w\) is covered by the last endpoint cylinder of length at least \(t_w\), or by its whole child if shorter. An endpoint cylinder at relative depth \(k+1\) has suffix \(-+^k\) or \(+-^k\), so its relative length and width are comparable to \(e^{-\lambda_+ k}, e^{-\chi_+ k}\) by (R1) and reflection. For (R16) one uses the one-sided values, omitting the countable endpoints. This gives a graph rectangle of width \(t_w\) and height bounded by \(t_w^{e(a,b)+o(1)}\).

Here is the counting detail. For a fixed \(b\), choose \(t\) with \(tb+\beta(t)<F(b)+\delta\). On a small enough neighborhood the level-\(n\) Gibbs masses of \(t\phi+\beta(t)\psi\) are at least \(c\exp[-(F(b)+2\delta)\Lambda_w]\). Hence the sum of these exponentials is bounded uniformly in \(n\) there. To cover the rank level use the intervals of length \(t_w\). To cover the graph use either one ball of the larger side or balls of the smaller horizontal width when the height is larger. At any dimension strictly above \(d(a,b)\) on the line, or \(G(d(a,b),e(a,b))\) in the graph, the corresponding sum has an additional exponentially decaying factor at sufficiently small errors. Take a finite subcover of ratios and then sum in \(n\). The zero level uses the same covers with any small positive exponent replacing \(a+\delta\), giving dimension zero since \(b_->0\) and \(\gamma>1\). Actual jumps give nonempty zero level.

The resulting rank bound is \(\max_{b\ge a}aF(b)/b\), exactly (R10). For \(a\ge b_*\) the graph bound is attained in the maximum at \(b=a\), since \(F(b)/b\) decreases and \(G\) is increasing in \(d\) and nonincreasing in \(e\). For \(0<a<\min(1,b_*)\) it is strictly less than \(G(D(a),a)\). Indeed \(d(a,b)\le D(a)\), with equality only at \(b=b_*\) by differentiability of \(\beta\) at \(S\), and \(e(a,b_*)>a\). The function \(G(D(a),e)\) decreases strictly from \(e=a\) up to one. For all sufficiently small \(a>0\), \(e(a,b)\ge1\) for every feasible \(b\), so the graph and rank dimensions are then equal despite the small exponent.

For the whole graph, stop each address at the first \(L_w\le\delta\). The \(O(1/\delta)\) stopping cylinders have \(L_w\asymp\delta\). Their Gibbs masses for \(\phi+\beta(1)\psi\) are comparable to \(W_w\delta^{\beta(1)}\). Cover their rectangles by \(O(1+W_w/\delta)\) squares apiece. This proves the upper box bound in (R13).

For any ergodic Gibbs sample \(\eta\), typical cylinders of length \(n\) have, with arbitrarily small exponential errors, mass \(e^{-nh_\eta}\), length \(e^{-n\lambda_\eta}\), and width \(e^{-n\chi_\eta}\). There are at most \(e^{n(h_\eta+o(1))}\) such cylinders in the usual successive fixed-tolerance sense. The same two rectangle covers give upper local dimension at most
\[
                G(h_\eta/\lambda_\eta,\chi_\eta/\lambda_\eta).
\]
To pass from covers to local bounds, use each fixed tolerance and common radii slightly larger than the pertinent typical side lengths. Discard balls with mass smaller than the inverse cover count times \(e^{-n\delta}\), losing only summable mass. Double the surviving radii and use bounded consecutive scale ratios, then decrease the tolerances. For \(\eta=\nu\), \(\lambda_\nu=h\). This proves the claimed upper local bound. The rank projection gives the lower bound one at Lebesgue-typical ranks and for the full graph.

## 6. A simultaneous small-ball estimate

This step is the only source of parameter exceptions. It allows a single good set of heat steps for the whole multifractal spectrum, including nonstationary laws with long forced runs. For clarity all constants in this section may depend on the fixed positive strength.

Call a family of symbolic probabilities admissible here if for each \(N\) there is a net of \(\exp(o(N))\) probability vectors on length-\(N\) words, such that each member's cylinder probabilities agree with a net vector within factors \(\exp(\pm o(N))\) uniformly, including matching zero entries. Countable unions of such families will also be allowed, by taking intersections of full-measure parameter sets. The net vectors need not be invariant or compatible across depths.

**Lemma R7.** For almost every parameter, simultaneously for every member \(\eta\) of a given admissible family, at \(\eta\)-almost every \(z\), for every fixed \(C_2>0\) and uniformly in \(0\le m\le C_2 j\),
\[
 \begin{split}
 &\eta\{z': |z\wedge z'|=m,\
           |\pi_r(z)-\pi_r(z')|\le e^{-j}\}\\
 &\hspace{12mm}\le \exp(o(j))\,\eta[z|m]\,
                \min(1,e^{-j}/W_{z|m}(r)).                     \tag{R17}
 \end{split}
\]
Here \(z\wedge z'\) is the longest common prefix. In fact the parameter can be a family parameter in the laws themselves. We need only the nets of the union of their possible vectors.

To prove this, take a fixed integer \(C_2\) and \(N=\lceil C_3j\rceil>C_2 j\) large enough that each depth-\(N\) width is at most \(e^{-j}\). Give each length-\(N\) cylinder one representative \(z_v\). For a net probability \(p\), a prefix \(w=v|m\) of positive mass and another word \(v'\) splitting there, use
\[
 A_{v,v'}(r)=
 \frac{\mathbf 1_{\{|\pi_r(z_v)-\pi_r(z_{v'})|\le3e^{-j}\}}}
      {\min(1,e^{-j}/W_w(r))}.
\]
Its parameter integral is \(O(1+j)\). Where \(W_w\le e^{-j}\) this is immediate. On \(2^ke^{-j}<W_w\le2^{k+1}e^{-j}\) the normalized difference has absolute value at most \(3\cdot2^{-k}\) on the event in the numerator. By [(36) of the overlap calculation](../dcet-fractals-chaos/overlap-law.md) its parameter set has length \(O(2^{-k})\), also for bounded \(k\) by a larger constant. There are \(O(1+j)\) bins. This argument requires no derivative bounds on \(W_w\) or on the probability vectors.

Average \(\sum_{v': |v\wedge v'|=m} p(v') A_{v,v'}(r)/p(w)\) in \(r\) and in \(v\) with weight \(p(v)\). The cost stays \(O(1+j)\), since the pair weights divided by the common parent mass sum to at most one. Sum also over \(m\) and the net. At threshold \(e^{\delta j}\) the integrated sum of the bad \(p\)-masses is at most \(O((1+j)^2)\exp(-\delta j+o(j))\). Replacing by any represented law costs \(\exp(o(j))\) in the bad masses and the ratios. Thus for almost every \(r\) the exceptional masses are summable uniformly over the family. Borel–Cantelli in each law, countable tolerances \(\delta\downarrow0\) and countably many \(C_2\) prove (R17), since genuine pairs are included in the enlarged representative test.

Here is a useful graph consequence. For a symbolic sample put
\[
     H_m^\eta=-\log\eta[z|m],\quad
     \Lambda_m=-\log L_{z|m},\quad V_m=-\log W_{z|m}.
\]
Suppose for almost every sampled \(z\) that \(H_m^\eta\gtrsim m\) eventually, and that every possible split at \(m\) against another point of its sampled support satisfies
\[
                     |X(z)-X(z')|\ge e^{-\Lambda_m-o(m)} .      \tag{R18}
\]
The error is uniform over the partners of a given \(z\). Then at good parameters the lower local dimension of the graph law at a typical pair is at least
\[
                  \liminf_m G(H_m^\eta/\Lambda_m,V_m/\Lambda_m).
                                                                    \tag{R19}
\]
Indeed a graph ball of radius \(e^{-j}\) only receives splits with \(\Lambda_m\ge j-o(m)\), apart from finitely many depths excluded eventually at a nonboundary point. The contribution of depths \(m>C_2j\) is at most the mass of that common prefix, arbitrarily small exponentially in \(j\) for large \(C_2\). For the other depths (R17) charges a negative log mass at least
\[
             H_m^\eta+(j-V_m)_+-o(j).
\]
Minimizing \([H+(l-V)_+]/l\) over \(0<l\le\Lambda\) gives \(G(H/\Lambda,V/\Lambda)\) by considering \(l=\Lambda\) and \(l=V\) when available. The \(o(j)\) allowance on \(j\le\Lambda_m+o(j)\) changes this normalized lower bound by \(o(1)\) when \(H_m^\eta=O(m)\), as in all uses below. Equivalently for larger \(H_m^\eta\) one may truncate it to a fixed multiple of \(m\) for any fixed desired lower bound. Summing \(O(j)\) terms does not change the exponent.

For an ordinary ergodic Gibbs law (R18) holds. Indeed, if the first different symbol is \(z_{m+1}\) and the next \(k\) symbols of \(z\) are opposite that symbol before the first return, the distance to the separating boundary is at least a fixed multiple of \(L_{z|m+1+k}\). Typical such runs are \(o(m)\), by exponential cylinder bounds. The families \(\eta_t\), including variation in \(r\), satisfy the net condition on compact ranges of \(t\). A compact family of Hölder potentials with uniform Gibbs constants admits sup-norm nets of mesh tending to zero sufficiently slowly to have subexponential cardinality at depth \(N\). The Gibbs estimates then give the required multiplicative errors. Take countably many compact ranges.

By (R19) and the upper local argument the graph laws of all these Gibbs tilts are exact dimensional at the same good parameters. For \(t=0\) this is the natural law in (R13). For \(t=1,\ \beta(1)>0\) the equilibrium identity
\[
               h_{\eta_1}=\chi_{\eta_1}+\beta(1)\lambda_{\eta_1}
\]
and \(h_{\eta_1}\le\lambda_{\eta_1}\) show that (R19) gives \(1+\beta(1)\). This matches the upper box bound. The expansions (R14) follow from \(P(\phi)=A_0\epsilon^4+O(\epsilon^6)\), \(\partial_u P(\phi+u\psi)=-\log 2+O(\epsilon^2)\), and the stationary ratio from [(33) and its proof](../dcet-fractals-chaos/overlap-law.md). This proves R6.

## 7. Matching lower bounds for every exponent

For an ergodic law with both symbols occurring, the next constant run at position \(m\) is \(o(m)\) at typical addresses. This follows even without Gibbs estimates by the ergodic frequencies of each symbol, since an interval of length comparable to \(m\) omitting one would contradict those frequencies at its two endpoints. Thus typical ranks are at distance at least \(L_{z|m}\exp(-o(m))\) from either boundary of their length-\(m\) cylinder. By (R1), Birkhoff's theorem, and (R15), the exponent equals \(b=\chi_\eta/\lambda_\eta\). Using the same boundary estimate and the entropy theorem for cylinder masses gives rank dimension \(h_\eta/\lambda_\eta\). More explicitly, at radii just below \(e^{-(\lambda_\eta+\delta)m}\) the ball is in the cylinder eventually, whereas \(e^{-(\lambda_\eta-\delta)m}\) covers it. Decrease \(\delta\) to zero.

For \(b\) interior, take the Gibbs law attaining \(F(b)\). This proves the rank lower bound \(F(b)\), and (R19) gives graph lower bound \(G(F(b),b)\). At \(b=b_+\), maximize entropy divided by \(\lambda\) in (R8) and take an ergodic component attaining it. This is possible since at an extreme ratio almost every component has that ratio, and the entropy and integrals decompose affinely. If supported on a single fixed symbol, the corresponding outer endpoint directly has exponent \(\gamma\) from its nested constant cylinders. Projection suffices for the graph since \(b_+>1\). This settles all \(a\ge b_*\) and the typical exponent used after R7.

Now fix \(0<a<b_*\) and any interior \(b>a\), with the Gibbs law \(\eta_t\) attaining \(F(b)\). Write its entropy and costs as \(h_t,\lambda_t,\chi_t\). Put
\[
                  \theta=\frac{\chi_t/a-\lambda_t}{\lambda_+}>0.
\]
Choose free block lengths \(n_i=2^{i^2}\), and independently draw each block from the length-\(n_i\) marginal of \(\eta_t\). After block \(i\) insert the deterministic word
\[
                (+-)\ m_0\ -\ +^{\lfloor\theta n_i\rfloor}\ (-+).
                                                                    \tag{R20}
\]
Parentheses group fixed guards. The two-letter marker is from (R3). Let \(\zeta\) denote the resulting product law. The pattern of free and prescribed positions is the same throughout its support.

For a prefix of length \(m\), let \(f_m\) count its free positions and \(k_m\) its prescribed long-run positions, excluding guards, markers and the preceding minus. Almost surely
\[
 \begin{split}
 H_m^\zeta&=h_t f_m+o(m),\\
 \Lambda_m&=\lambda_t f_m+\lambda_+ k_m+o(m),\\
 V_m&=\chi_t f_m+\chi_+ k_m+o(m),\qquad
                  0\le k_m/f_m\le\theta+o(1).
 \end{split}                                                     \tag{R21}
\]
For the first three assertions, a cut block changes each relevant Gibbs log weight or Hölder sum by a bounded distortion constant, and the number of cuts is \(o(m)\). For uniform control inside each free block use exponential deviation bounds for the three Hölder sums, which follow by tilting the pressure at zero as in [the Gibbs estimates](../dcet-fractals-chaos/overlap-law.md). For a block starting after \(M\) positions, prefix lengths below \(\delta M\) cost only \(O(\delta M)\), and the probabilities of a fixed relative deviation over all longer prefixes sum to \(O(e^{-c_\delta M})\). Borel–Cantelli and then countably decreasing tolerances give (R21). The last assertion follows by counting positions. Equality in the limiting upper ratio is attained at the ends of the long runs.

The only constant runs of order comparable to their starting index are the prescribed ones, almost surely. Indeed the chance of a free run of length \(\ge\delta m\) starting at \(m\) is exponentially small whenever that many free symbols are available, and the guards prevent unbounded extensions between blocks. If two sampled points split at \(m\), the differing symbol must be free. A long opposite run immediately following this differing symbol cannot be one of the prescribed ones, since that would require the differing symbol itself to be the prescribed minus. This proves (R18) for \(\zeta\).

For \(H(x)\) itself a partner outside the sampled support is allowed. Let \(w_i\) end at the marker just before the long run and its preceding minus. By (R21) and \(n_{i-1}+\cdots+n_1=o(n_i)\),
\[
 |x-c_{w_i}|\asymp L_{w_i-+^{\lfloor\theta n_i\rfloor}},
 \quad
 \frac{-\log W_{w_i}}{-\log |x-c_{w_i}|}
       \longrightarrow\frac{\chi_t}{\lambda_t+\theta\lambda_+}=a .
\]
The lower distance bound uses the terminating minus in (R20). Equation (R3) and the jumps imply \(H(x)\le a\). Conversely, at a split after \(m\) symbols, the forecast difference is at most \(W_{z|m}\). The negative log distance to any partner is at most \(\Lambda_{m+1+k}+O(1)\), with \(k\) the run opposite to the next symbol as above. Unless this is the prescribed run, \(k=o(m)\), and the limiting lower ratio is at least \(\min(b,\gamma)\ge a\) by (R9),(R21). For the prescribed run the ratio tends to \(a\) as just computed. Thus \(H(x)=a\) almost surely.

On this sampled set the lower rank dimension is at least
\[
                   \frac{h_t}{\lambda_t+\theta\lambda_+}
                              =\frac{aF(b)}b=d(a,b).
\]
Indeed (R18) excludes earlier splits at a ball radius \(e^{-\Lambda_m-o(m)}\), with the error enlarged by a sublinear envelope for preceding depths. Equivalently use radii \(e^{-\Lambda_m-\delta m}\) and then let \(\delta\downarrow0\). This argument only uses the measure on its own support. Choosing \(b=b_*\) proves the rank lower bound \(aS\) for every parameter.

For the graph, the laws just constructed satisfy the net requirement of R7. On compact ranges of \(\theta\), there are \(O(1+N)\) possible patterns through position \(N\), since only the changes of \(\lfloor\theta n_i\rfloor\) with \(n_i\le N\) can affect the prefix. The two marker choices cost a constant. The free-block Gibbs nets used above multiply with only \(\exp(o(N))\) distortion by the sublinear number of blocks. Countably many compact ranges of \(t,\theta\) suffice. Hence (R19) applies simultaneously.

As \(k_m/f_m\) increases from zero to \(\theta\), the ratio \(H_m^\zeta/\Lambda_m\) in (R21) decreases, and \(V_m/\Lambda_m\) runs from \(b\) to
\[
                  \frac{\chi_t+\theta\chi_+}{\lambda_t+\theta\lambda_+}
                                      =e(a,b).
\]
If \(b\le\gamma\) the latter ratio increases. If \(b>\gamma\) it stays above one, where \(G(d,e)=d\). Thus the lower bound (R19) is exactly \(G(d(a,b),e(a,b))\) at the long-run ends. Take the supremum over interior \(b>a\), using continuity at endpoints and the ordinary Gibbs case at \(b=a\). This proves R5 and completes the spectrum calculation.

## 8. Recovery on every open interval, with neither axis calibrated

**Theorem R8 (local rigidity).** Within the sufficiently weak cosine window, the whole stationary sign law is determined by the following data on *any* nonempty open subinterval. One is given a countable set of jumps, with their horizontal locations changed by an unknown bi-Lipschitz homeomorphism and their absolute magnitudes multiplied by arbitrary factors bounded above and bounded away from zero. Neither bound has to be known. No values between jumps, depth labels, jump signs or global endpoints are required.

In particular a continuous trend can be added freely. A jointly continuous vertical change \(V(x,y)\), uniformly bi-Lipschitz in \(y\), also gives allowed distortion because the two arguments of each jump have the same \(x\).

**Proof.** Two numbers can be read locally from the altered jumps. The first is the logarithmic count exponent \(S\) from (R7). The same exponent holds on any open subinterval, since it contains a full cylinder and the lower stopping argument inside that cylinder costs a fixed positive Gibbs mass. The second is the Lebesgue-typical value \(b_0\) of the right side of (R6), equal to \(\chi/h\) by §7. Bounded multiplicative errors add bounded terms to the numerator and denominator logs. The horizontal change also preserves null sets in both directions. These numbers therefore survive the allowed distortions regardless of how irregular an added trend might be.

It remains to show that they suffice. Use \(B_0=3-1/5+1/252>0\) and define \(\Delta=S-1/b_0\). From [(33) and its pressure proof](../dcet-fractals-chaos/overlap-law.md),
\[
 S-1=\frac{(2\rho-1/30)\epsilon^4}{\log2}+O(\epsilon^6),
 \qquad
 \Delta=\frac{B_0\epsilon^4}{2\log2}+O(\epsilon^6).
\]
These are analytic expansions in \((\epsilon,\rho)\) on a neighborhood of \(\epsilon=0,\ |\rho|\le1\). Indeed the analytic slope functions in a fixed Hölder norm give analytic pressure and invariant averages, with the zero-strength singularity of the displayed quotients removable. Consequently
\[
 \left(
  \left(\frac{2\log2}{B_0}\Delta\right)^{1/4},
  \frac12\left[\frac{B_0(S-1)}{2\Delta}+\frac1{30}\right]
 \right)
 =
 \left(\epsilon+O(\epsilon^3),\rho+O(\epsilon^2)\right).          \tag{R22}
\]
The positive fourth root is \(\epsilon\) times an analytic factor for positive strength. The derivative of the error in (R22) is uniformly \(O(\epsilon)\). On a sufficiently small convex rectangle it has norm less than \(1/2\), so integration along segments proves global injectivity. The exact inverse is defined by the full pressure and entropy equations, not by discarding the error terms of (R22). Thus the data identify \((\epsilon,\rho)\), and \(r\) and the whole canonical forecast follow.

The unknown coordinate changes themselves need not be identifiable. The result identifies the original law **within this observation family**. It neither recovers a unique hidden system nor assigns numerical robustness to the extraction of limiting exponents. In particular \(\Delta\) is of fourth order in the strength. R2 supplies a separate finite-landmark argument when the original rank calibration is available.

## 9. The singular measure in the jumps

There is also a direct way to read the entire function \(\beta\) from unlabeled jumps. It explains a singular continuous term at the threshold \(S=1\).

Let \(m_t\) denote the conformal probability of the potential \(t\phi\) on the shift, so that
\[
 {\cal L}_t f(z)=\sum_{s=\pm}\exp(t\phi(sz)-P(t\phi))f(sz),
 \qquad {\cal L}_t^*m_t=m_t.
\]
Write \(M_t=X_*m_t\), \(C_t(x)=M_t([0,x])\). These conformal measures differ from the invariant Gibbs measures by a bounded positive Hölder density on the symbolic space. In particular \(M_t\) has no atoms and has full support.

**Theorem R9 (jump distribution and ordered summation).** At every parameter in the window,
\[
 \frac{\sum_{|J_w|\ge\delta}|J_w|^S\delta_{c_w}}
      {\sum_{|J_w|\ge\delta}|J_w|^S}
               \ \longrightarrow\ M_S                           \tag{R23}
\]
weakly as \(\delta\downarrow0\). This is a singular continuous probability. For the uniform rank partition \(\mathcal D_n\) of mesh \(2^{-n}\), every real \(p\) satisfies
\[
       \lim_n\frac{\log\sum_{D\in\mathcal D_n} M_S(D)^p}{n\log2}
                      =\beta(Sp).                               \tag{R24}
\]
Formula (R24) remains valid for every subsequential limit obtained in (R23) after bounded multiplicative distortion of jump magnitudes. A bi-Lipschitz rank change is allowed after rescaling the full target interval to unit length.

For the actual, unchanged forecast, define the signed partial sum by *depth*,
\[
             Q_n(x)=\sum_{\substack{|w|<n\\ c_w\le x}}J_w.
\]
There is a constant \(A_W>0\) such that, uniformly in \(x\),
\[
      q(x)-q(0)-Q_n(x)
           = A_W e^{nP(\phi)} C_1(x)+o(1).                       \tag{R25}
\]
In particular at \(S<1\) the function is the absolutely convergent jump sum plus its initial value. At \(S=1\) the depth-ordered sum converges uniformly, leaving precisely the nonzero continuous singular term \(A_W C_S\). At \(S>1\) adding the displayed growing term to \(Q_n\) restores uniform convergence. The depth ordering in (R25) matters when total variation is infinite.

### 9.1. Prepending a symbol

For each \(w\) let \(z_w=w+-^\infty\), so \(X(z_w)=c_w\) and \(z_{sw}=s z_w\). Uniformly in \(s,w\), for some \(\theta_1<1\),
\[
 \frac{W_{sw}}{W_w}=e^{\phi(s z_w)}+O(\theta_1^{|w|}),\qquad
 \frac{J_{sw}}{W_{sw}}-\frac{J_w}{W_w}=O(\theta_1^{|w|}).        \tag{R26}
\]
For the first estimate, the state secant between the extreme tails after \(w\) is in the narrow invariant cone. Its normalized slope differs from the invariant slope at \(z_w\) by \(O(\theta_1^{|w|})\) by the triangular contraction estimate in the [dimension proof](../dcet-fractals-chaos/dimensions.md). Both endpoints are exponentially close to that state, so the next width multiplier has the indicated error.

For the second estimate, apply [(T6) of the transition calculation](../dcet-fractals-chaos/transition.md) with the fixed reference input \(y=F_-v_+\). All differences after \(w\), divided by the common scalar derivative, are evaluations of
\[
      v\longmapsto\frac{q_w^{\rm norm}(y)}{q_w^{\rm norm}(v)}
                          \langle e_1+u_w,v-y\rangle ,
\]
where \(q_w^{\rm norm}\) is the orbit normalizer in (T6). The denominator in forming the signed-gap-to-width ratio from these evaluations stays bounded away from zero. Prepending \(s\) changes \(u_w\) by \(O(\theta_1^{|w|})\) by the contracting pullback (T4). It multiplies the ratio of normalizers by \(1+O(\theta_1^{|w|})\), since the two states after \(w\) are exponentially close. This proves the second estimate even when a jump vanishes. The contraction rates can be chosen uniformly as \(\epsilon\downarrow0\).

### 9.2. Limiting distributions at fixed depth

For either \(a_w=W_w\) or \(a_w=|J_w|\) and fixed \(t>0\), set
\[
            \mu_n=e^{-nP(t\phi)}\sum_{|w|=n} a_w^t\delta_{z_w}.
\]
These measures have masses bounded above and away from zero for large \(n\), by (R1) and the Gibbs bounds, using (R3) in the jump case. Equation (R26) gives
\[
            \mu_{n+1}={\cal L}_t^*\mu_n+E_n,\qquad
            \|E_n\|_{\rm TV}\le C\theta_2^n,\quad\theta_2<1.
\]
Indeed the per-word error before normalization is bounded by \(C W_w^t\theta_1^{n\min(1,t)}\) by the elementary power inequality on bounded nonnegative arguments. This avoids division by small jumps.

The [Hölder transfer spectral gap](https://arxiv.org/abs/1508.01297) gives \({\cal L}_t^n f=h_t^\circ m_t(f)+O(\theta_3^n\|f\|_{\rm Hol})\) with a positive eigenfunction normalized by \(m_t(h_t^\circ)=1\). Iterating the last recurrence and summing its geometric errors gives
\[
           \mu_n(f)=A_{a,t}m_t(f)+O(\theta_4^n\|f\|_{\rm Hol}),
                    \qquad A_{a,t}>0,\quad \theta_4<1.           \tag{R27}
\]
Positivity follows also from the lower mass bound. For \(t=1\) the rates are uniform for small strengths, since \(\phi\to-\log2\) in a fixed Hölder norm and the simple isolated leading eigenvalue and gap persist. Constants may depend on the strength.

On pushing to rank, (R27) gives exponentially fast uniform convergence of the cumulative distributions. Indeed approximate a rank half-line from below and above by unions of cylinders of depth \(k\) with at most two uncertain cylinders. Their \(m_t\)-mass is exponentially small in \(k\), while the indicator Hölder norms grow at most exponentially in \(k\). Take \(k\) a sufficiently small fixed fraction of \(n\). Again the rate for \(t=1\) is uniform for sufficiently small strength.

To deduce (R25), traverse the rank cylinders at depth \(n\) in order. Every completed cylinder contributes its width, since its two outside values are its extreme forecasts in increasing order. The jumps between them are exactly the \(J_w\) at depths below \(n\). Thus \(q(x)-q(0)-Q_n(x)\) differs from \(\sum_{|w|=n,\ c_w\le x} W_w\) by at most a constant times \(\max_{|w|=n}W_w\). Apply (R27) with \(t=1\) and widths. The exponential error still tends to zero after multiplication by \(e^{nP(\phi)}\), since \(P(\phi)=O(\epsilon^4)\) and the uniform rate is strictly below one.

### 9.3. Removing the labels and reading the pressure

For (R23), put \(L=\log(1/\delta)\) and denote by \(\chi_*\) the negative mean of \(\phi\) under the invariant Gibbs law of \(S\phi\). At each depth the full sum of \(|J_w|^S\) is bounded, and (R27) gives its limiting spatial distribution with positive mass \(A_{|J|,S}\). Outside an exponentially small \(W_w^S\)-weight at depth \(n\), \(V_w/n\) lies within any given tolerance of \(\chi_*\), by the Gibbs exponential deviation bound. Fix \(0<\eta<1\). Through depths \(n\le(1-\eta)L/\chi_*\), all typical widths are at least \(e^{-(1-\eta/2)L}\) if the tolerance is sufficiently small. The omitted jumps there contribute at most \(e^{-S\eta L/2}\) times the typical \(W_w^S\)-weight, plus a summable exceptional error. At depths \(n\ge(1+\eta)L/\chi_*\) only exceptional cylinders can contribute. The intermediate band costs \(O(\eta L+1)\). Summing (R27) and letting \(\eta\downarrow0\) gives the unnormalized limit per unit \(L\),
\[
                \frac{A_{|J|,S}}{\chi_*}\,M_S .
\]
This proves (R23). The measure is singular because the invariant laws of \(S\phi\) and \(\psi\) differ. If identical, their Gibbs bounds on repeated periodic words would force equal periodic averages of these pressure-zero potentials, contrary to (R9) and the alternating orbit. Distinct ergodic laws are singular, and the rank coding loses only countably many double addresses. The same argument shows singularity of \(M_1\), since the constant and alternating averages of \(\phi-\psi\) differ.

Finally \(M_S(I_w)\asymp W_w^S\). In the first stopping partition with \(L_w\le 2^{-n}\), adjacent widths are comparable. Indeed adjacent words split as \(v-+^k,v+-^l\), and their comparable lengths force \(|k-l|=O(1)\) by the common constant-tail exponent \(\lambda_+\) for lengths. The same statement for widths follows from \(\chi_+\). A uniform grid interval therefore sees a bounded number of comparable stopping masses and contains a whole member of the partition stopped at one quarter of its scale, whose mass is comparable. Conversely each stopping interval meets boundedly many grid intervals. Thus for all real \(p\), including negative values, the grid sum is comparable to \(\sum_{w\ {\rm stopping}} W_w^{Sp}\). Applying the Gibbs bounds for \(Sp\phi+\beta(Sp)\psi\) on this antichain gives (R24). The same comparisons work for any partition with lengths comparable to the mesh. Bounded distortions of jump magnitudes sandwich the unnormalized sums against constant multiples of the original ones at constant multiples of the cutoff, for every nonnegative test function. Every resulting weak limit is therefore comparable to the transformed \(M_S\), proving the robustness assertion.

## 10. Local rigidity for every fixed isolated Laplace eigenletter

The two-parameter identification extends beyond the special heat window. The main extra issue is to prove that cancellations cannot remove the jumps at every scale. The following argument uses at most two sign interactions in a normalized dual derivative.

**Theorem R10.** Fix a nonconstant normalized centered eigenletter \(f\) of the Laplace heat semigroup on a closed connected Riemannian manifold, with the spectral isolation in [(2) of the prediction note](../dcet-fractals-chaos/prediction.md). Let the step multiplier \(r=e^{-t\lambda_f}\) range over any compact subinterval of \((0,1)\). For all sufficiently small positive readout strengths, uniformly over this range, the local rigidity conclusion of R8 holds. The recovered parameters are \(r,\epsilon\), hence the observed sign law for the given eigenletter. This includes the full compact range for any fixed torus cosine. In particular there is no subinterval with a continuous forecast even at an exceptional touching parameter.

### 10.1. A marker surviving the cancellation

Use the notation of the [normalized update equations](../dcet-fractals-chaos/prediction.md), now writing \(T_H\) for the restriction of the heat step to the transverse space \(H\) to avoid conflict with the interval map. The operator \(Q\) is orthogonal projection onto \(H\) in the cyclic experiment. Set
\[
 m=\int f^3,\quad d=Q(f^2)=f^2-1-mf,\quad
 R=\frac r{1-r},\quad U=T_H(I-T_H)^{-1},\quad D=T_H/r .
\]
All state, slope and distortion estimates used in (R1) hold on this compact range, shrinking the strength bound if necessary. In detail, the strict gap \(\|D\|<1\) is uniform by the fixed spectral isolation. The cone proof applied to the two extreme tails gives the width estimate even without separation. Uniform child width ratios \(r+O(\epsilon)\) follow by pulling back to the input as in (T6), since the transverse functional is \(O(\epsilon)\), normalizer ratios are \(1+O(\epsilon^2)\), and the zero-strength update is affine. Similarly \(L_{ws}/L_w=1/2+O(\epsilon^2)\) by the bounded likelihood given the underlying state. The same affine pullback gives \(J_w/W_w=1-2r+O(\epsilon)\) uniformly. This already proves the marker property away from a neighborhood of \(r=1/2\).

For the remaining parameters take the two fixed states \(v_s\) for the scaled density update, and put
\[
 x=F_+ v_-,\qquad y=F_-v_+,\qquad \Delta_v=x-y .
\]
Denote the first and transverse coordinates by \(A,B\). Expansion of the fixed point equations and the opposite-sign identity (7) in the prediction note gives
\[
 \begin{split}
 A(v_s)&=sR+\epsilon R^2m+O(\epsilon^2),\\
 B(v_s)&=\epsilon R U d+s\epsilon^2 R U W+O(\epsilon^3),
                 \qquad W=Rm d+Q(f Ud),\\
 B(\Delta_v)&=\epsilon^2 H_0+O(\epsilon^3),\qquad
                 H_0=2R(I-2T_H)U W .                           \tag{R28}
 \end{split}
\]
Indeed in the transverse recurrence the order-two input is \(s[R^2m d+R Q(fUd)]\) before applying \(U\). The denominator correction on the transverse coordinate starts at order three. Passing to the inner endpoints multiplies \(B(v_-)-B(v_+)\) by \(2T_H-I\) to this accuracy.

At \(r=1/2\), **\(W\ne0\)**. Otherwise \(f(Ud+Rm f)=a+b f\) for constants \(a,b\). The product belongs to the cyclic space by its multiplication invariance. The function \(Ud\) is smooth by heat smoothing, and \(f\) has a zero. Evaluation there gives \(a=0\), while integration gives \(a=Rm\), hence \(m=0\). Then \(Ud=b\) wherever \(f\ne0\). Consequently
\[
                \langle Ld,Ud\rangle
                   =\int \nabla(f^2)\cdot\nabla(Ud)=0.
\]
The integrand vanishes also where \(f=0\). But \(d=f^2-1\ne0\) by connectedness, and \(L\) and \(U\) commute and have strictly positive spectral multipliers on \(H\). This is a contradiction. Since \(\|T_H\|<1/2\) here, (R28) implies
\[
                              \langle H_0,W\rangle>0.           \tag{R29}
\]

For the derivative of \(A\circ F_w\) at \(y\), write its normalized functional as \(f+u\). Use the reverse word \(\tau\) starting with the oldest symbol, and let \(y_{i+1}=F_{\tau_i}(y_i)\), \(y_0=y\). If \(u'\) is the remaining normalized transverse functional, the next pullback is
\[
 u_i=\frac{D u'+s\epsilon[d+Q(fD u')]}
 {1+s\epsilon(m+\langle d,D u'\rangle)
           -s\epsilon^2\langle f+u',y_{i+1}\rangle/r},
                      \qquad s=\tau_i .                        \tag{R30}
\]
This follows by differentiating the normalized update and dividing by the first component. The transverse recursion contracts uniformly, with \(u'=O(\epsilon)\). It has limits for infinite reverse words. The expansion through degree two, uniform in all words, is
\[
 u_i=D u'+s\epsilon d+s\epsilon (Q M_f-m I)D u'
                         -\epsilon^2m d+O(\epsilon^3),
\]
where \(M_f\) denotes multiplication by \(f\). The uniform remainder follows either by the geometric contraction or by the analytic invariant-ball argument of the transition note. Thus the coefficient of \(\tau_i\) in the linear term of the full \(u=u_0\) is \(D^i d\), and the coefficient of \(\tau_0\tau_j\), \(j\ge1\), in its quadratic term is \((Q M_f-mI)D^j d\).

Consider the scalar \(A(\Delta_v)+\langle u,B(\Delta_v)\rangle\) as a function of independent fair auxiliary signs \(\tau_i\). This choice merely extracts its multilinear coefficients. At \(r=1/2\), if \(\langle D^i d,H_0\rangle\ne0\) for some \(i\), the corresponding one-sign coefficient has size comparable to \(\epsilon^3\). Otherwise (R29) implies
\[
 \sum_{j\ge1}r^j\langle (Q M_f-mI)D^j d,H_0\rangle
                     =\langle W,H_0\rangle>0 ,
\]
since \(Ud=\sum_{j\ge1} r^j D^j d\). Some two-sign coefficient then has size comparable to \(\epsilon^4\). Terms of lower order cannot contribute to this coefficient. The selected leading coefficient remains bounded away from zero on a neighborhood of \(1/2\) by continuity.

In either case the supremum of the absolute scalar over infinite reverse words is at least \(c\epsilon^4\). Truncate a maximizing word sufficiently far that **every** continuation, including termination, still gives at least half that size, using the exponential tail bound of (R30). Reverse that finite string to obtain a marker \(m_0\). By the projective identity (T6), the signed gap after any word ending with this marker, divided by its own width, has magnitude comparable to the absolute scalar. The comparison constants are uniform because the normalizer ratios stay bounded and the extreme-tail denominator stays away from zero. The child width lower bound now gives (R3), allowing the marker length and its constant to depend on the positive strength. The rank and jump arguments in R3 and the ordinary ergodic rank argument in §7 therefore apply to this whole class.

### 10.2. Inverting the exponents

Put \(\ell=|\log r|,\ \alpha(r)=\log2/\ell,\ v=\epsilon^2\). The pressure and entropy calculations [(8)–(13) of the dimension note](../dcet-fractals-chaos/dimensions.md) give
\[
 S=\alpha+s_1(r)v+O(v^2),\qquad
 \Delta=S-\frac h\chi=g(r)v^k+O(v^{k+1}),                       \tag{R31}
\]
where
\[
 s_1=\frac{\alpha}{\ell}[-1+(\alpha-1)m^2/2],\qquad
 (k,g)=
 \begin{cases}
 (1,\alpha^2m^2/(2\ell)),&m\ne0,\\
 \displaystyle\left(2,\frac{1}{2\ell}\sum_{j\ge1}
   [\alpha\langle d,D^j d\rangle-(1+2\alpha)r^j]^2\right),&m=0 .
 \end{cases}
\]
Here \(S\) is the pressure root regardless of whether it equals a projected support dimension. The expansion uses only the symbolic potentials and extends through overlaps by the very same pressure calculation. Its even analytic dependence on strength and analytic dependence on \(r\) hold on a neighborhood of the compact range by the heat spectral calculus and uniform contraction. Positivity of \(g\) in the second case is the [Laplace heat argument in §4 of that note](../dcet-fractals-chaos/dimensions.md). In particular it stays uniformly positive on the compact range.

Read \(S\) and \(b_0=\chi/h\) from the distorted local jump data as in R8. Form
\[
 u=\alpha^{-1}(S),\qquad v_0=(\Delta/g(u))^{1/k},\qquad
                  r_0=u-\frac{s_1(u)}{\alpha'(u)}v_0.
\]
The smooth coefficient functions are used on a slightly enlarged compact range. Equation (R31) gives \((r_0,v_0)=(r,v)+O(v^2)\), analytically up to \(v=0\) with derivative error \(O(v)\). The convex-rectangle argument of R8 proves injectivity. Thus the local equivalence of jump data under these distortions is equivalent to equality of the two parameters in this fixed experiment.

**Why the family assumption matters.** Arbitrary expanding interval models allow the same jumps with different entropy. Take
\[
 q_\delta(x)=\tfrac12+c\bigl(\mathbf 1_{[1/2,1]}(x)-\tfrac12\bigr)
                         +\delta(x-\tfrac12)
\]
with \(c>0,\ \delta\ge0,\ c+\delta<1\). All have a single jump of size \(c\) at \(1/2\) and integral \(1/2\). R1 realizes each as a stationary rank forecast. The sole jump is at the first-symbol boundary, so the pullback using the two respective one-sided versions is continuous on the symbolic space. Yet the entropy in R1 decreases strictly with \(\delta\), because the distance from \(1/2\) increases almost everywhere. Even uniform expansion and a generating binary partition alone do not give R10.

## 11. Recovering the law without specifying the eigenletter

When the horizontal rank calibration is retained, stationarity forces the same two inverse branches to propagate every cylinder boundary. The following argument recovers this propagation without depth labels or parametric inversion.

**Theorem R11 (unlabeled jump rigidity).** Fix \(0<b<1/2,\ 0<\kappa<1,\ 0<a\le1\), an integer \(M\ge0\) and \(K\ge1\). Consider stationary rank models as in R1 satisfying

1. \(b\le L_{ws}/L_w\) for either symbol \(s\), and \(\|q-1/2\|_\infty\le\eta\).
2. There are weights \(W_w>0\) with \(W_{ws}\le\kappa W_w\), a number \(A>0\) and a marker \(v\) of length at most \(M\), the same for all prefixes in a given model, such that
   \[
                 |J_w|\le A W_w,\qquad |J_{wv}|\ge a A W_w.
   \]
   The weights may be the cylinder widths, but need not be observed.

Take two such models with the same set of nonzero jump locations. Suppose that after one common rescaling their absolute jump sizes differ pointwise by factors between \(1/K\) and \(K\). For sufficiently small \(\eta>0\) depending only on the five fixed bounds, their stationary word laws are identical. The models can use different weights, different markers, different normalization constants and different hidden realizations.

**Proof.** Use primes for the second model and absorb the common rescaling of its magnitudes into \(A'\), with no change to its rank map. Put \(d=\max_s\|B_s-B'_s\|_\infty\). By the branch formulas \(d\le2\eta\), and the Lipschitz constant of each branch difference is at most \(2\eta\). For the plus branch use \(B_+(x)=1-\int_x^1 q\), so no symmetry is needed. If \(d>0\), the identities \(X(sz)=B_s(X(z))\) and their primed analogues imply
\[
          \|X-X'\|_\infty\le\frac{d}{1/2-\eta}\le3d
\]
for \(\eta\le1/6\). Thus corresponding endpoints and all equally labeled boundaries are within \(3d\).

Choose a large constant \(H\) depending only on the fixed bounds. Whenever \(L_w\ge Hd\), we have \(L'_w\ge L_w-6d\). The point \(c_{wv}\) lies strictly inside \(I'_w\), since its distance to either endpoint of \(I_w\) is at least \(b^{M+1}L_w\). Likewise \(c'_{wv'}\) lies strictly inside \(I_w\). The two marker tests and magnitude comparison give
\[
             a A' W'_w\le K A W_w,\qquad a A W_w\le K A' W'_w.
\]
In the second model the jump at \(c_{wv}\) therefore has size at least \((a/K)^2 A' W'_w\). Its second label must be \(wu\) with \(\kappa^{|u|}\ge(a/K)^2\). Thus \(|u|\le R\) for a constant \(R\) that may be enlarged to at least \(M\). Two distinct second-model child boundaries through relative depth \(R\) are separated by at least \(b^{R+1}L'_w\), since they are endpoints of the relative level \(R+1\) partition. Take \(H\) so large that this exceeds \(3d\). The bound \(|c_{wv}-c'_{wv}|\le3d\) forces \(u=v\). Hence
\[
                  c_{wv}=c'_{wv}\quad\text{if }L_w\ge Hd .      \tag{R32}
\]

Stop the first tree at lengths first below \(\ell=Hd/b^2<1\), imposing \(2H\eta/b^2<1\). Each stopping word has \(L_w\ge b\ell\), and \(L_{sw}\ge b L_w\) by the derivative bound on \(B_s\) if \(\eta\le1/2-b\). Apply (R32) to \(w\) and \(sw\). Since \(B_s(c_{wv})=c_{swv}\), the two branch systems agree at one point of each stopping interval. Their difference is \(2\eta\)-Lipschitz. Thus \(d\le2\eta\ell<d\), a contradiction. Therefore \(d=0\), and R1 recovers the common word law.

### 11.1. Uniformity of the marker in the heat family

For any fixed isolated eigenletter on a compact multiplier range, the constants \(a,M,\kappa,b\) of R11 can be fixed independently of sufficiently small positive strength. The uniform bounds on child ratios were proved in §10.1. Here are details for the relative marker.

Write \(A_0=A(\Delta_v)\) with the state notation of §10.1 and \(\mathcal R_\tau=\langle u,B(\Delta_v)\rangle\). By (T6) the magnitude of \(J_w/W_w\) is comparable to \(|A_0+\mathcal R_\tau|\) for every finite reverse word, uniformly in the small-strength compact family. Near \(r=1/2\), (R28)–(R30) give \(\mathcal R_\tau=O(\epsilon^3)\) and
\[
           A_0=2r(1-2r)/(1-r)+O(\epsilon^2)
\]
by simultaneous sign reversal, which makes the latter even. Hence for \(|r-1/2|>C_0\epsilon^2\) with sufficiently large \(C_0\), and also outside the fixed neighborhood of \(1/2\), the empty marker suffices with scale \(|A_0|\).

Inside this narrow range, for some \(k\in\{3,4\}\) we have uniformly for finite and infinite words
\[
                \mathcal R_\tau=\epsilon^k P_k(\tau)
                                      +O(\epsilon^{k+1}).       \tag{R33}
\]
Here \(P_k\) is evaluated at \(r=1/2\), and has a nonzero nonconstant Walsh coefficient on infinite words. In the first case of the coefficient argument in §10.1 take \(k=3\). In the second case every order-three coefficient vanishes at \(1/2\), also for finite words since the linear term of \(u\) is a truncated sum. Its contribution at nearby \(r\) is \(O(\epsilon^5)\) by uniform analytic dependence, so \(k=4\) works. The Taylor coefficients in (R33) depend exponentially little on the continuation after a fixed prefix of the reverse word, including finite termination. This follows from the contracting dual recurrence on a small complex disk and Cauchy's estimate, or directly by summing the geometric tails in the recurrences for the first two coefficients.

It follows that \(\sup_\tau|A_0+\mathcal R_\tau|\asymp |A_0|+\epsilon^k\) on infinite words. The lower bound uses the nonconstant coefficient when \(|A_0|=O(\epsilon^k)\), and the constant term dominates otherwise. The same upper estimate holds on finite words. Truncating a maximizing reverse word after a sufficiently large *fixed* \(M\) retains a uniform fraction of this lower bound under every continuation, by (R33). After reversing, use the lower child width ratio \(M\) times. This proves the relative marker requirement with \(A\) a fixed multiple of \(|A_0|+\epsilon^k\) in the narrow range.

Consequently for any fixed finite collection of isolated eigenletter experiments on possibly different closed connected manifolds, and any fixed distortion bound \(K\), sufficiently weak readout makes R11 applicable to every pair in the collection. Exact equality of jumps up to one common multiplier is the case \(K=1\), without a bound on that multiplier. Even with a continuous function added, the jump data determine the entire canonical observed process without choosing a member of the collection first. Distinct members producing the same word law remain indistinguishable.

## 12. At the memory threshold the inverse rank function is exceptionally rough

**Corollary R12.** Under the full-measure critical-curve hypotheses of [the critical inverse modulus theorem, §9](critical.md), let \(D\) recover the sampled past from its forecast \(y\) almost surely. Then \(R(y)=X(D(y))\) is an almost-sure inverse of the real rank forecast \(q\). For any nondecreasing sequence of nonnegative integers \(k(j)=o(j)\), the condition
\[
       |y-y'|\le 2^{-j}\quad\Longrightarrow\quad
       |R(y)-R(y')|\le e^{-k(j)}
\]
holds eventually on increasing compact sets exhausting the forecast measure exactly when \(\sum_{m\ge1}\sqrt{k(2^m)/2^m}<\infty\). Divergence excludes every positive-measure restriction. In particular \(k(j)=\lfloor c j/(\log j)^p\rfloor\), \(c,p>0\), works exactly for \(p>2\).

For convergence, rank intervals at depth \(n\) have lengths at most \(e^{-c_0n}\) for some \(c_0>0\). Apply the symbolic theorem to \(\lceil k(j)/c_0\rceil\). Conversely the rank of a sampled point is Lebesgue uniform, so almost surely it eventually stays farther than \(e^{-2n}\) from every rank endpoint at depth \(n\), by summing \((2^n+1)2e^{-2n}\). On a positive-measure set with the proposed modulus, restrict to a positive-measure subset where the endpoint estimate is uniform. The divergent case requires \(k(j)\to\infty\), and the rank bound then forces common prefixes of length \(\lfloor k(j)/3\rfloor\), contradicting the symbolic theorem.

## 13. Scope and comparisons

* The purely symbolic Gibbs spectrum \(F\) is incomplete on the rank line. Assigning neighboring cylinders adjacent intervals permits long runs to approach a genuine jump exponentially faster than an ordinary Gibbs sample would. The truncation \(t\le S\) in (R10) is the resulting correction.
* The selection of \(q\) as a conditional probability supplies both factors in the pressure plane. The horizontal lengths are the same process's masses. A different history coordinate generally changes (R8)–(R14). The exponent and graph results hold under bi-Lipschitz changes of the rank coordinate, while the numerical landmark reconstruction (R4) uses its canonical normalization.
* The jump test in R3 also makes a polynomial background irrelevant to pointwise regularity. For related regularity problems see [Allaart on continuous self-affine functions](https://arxiv.org/abs/1907.09660) and [Durand and Jaffard on Davenport series](https://arxiv.org/abs/1205.2343). The present derivation works with possibly overlapping projected conditional forecasts, uses no affine graph recursion, and makes no priority claim.
