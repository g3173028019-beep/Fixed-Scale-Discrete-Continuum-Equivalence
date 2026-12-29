# Review of D1–D3 and two endpoint theorems for the time set

**Verdict.** [D1](dimension.md) passes including the free isometric involution at half density. [D2](dimension_arrays.md) passes with one common family for all mixed words on the late ray, with a uniform jump bound on each compact subinterval. [D3](dimension_regular.md) passes with the regularity hypothesis in its necessity-and-sufficiency and minimum-dimension statements. The detailed checks are in Sections 4–6.

The two ends of the time axis admit additional restrictions. Near zero, already two scalar fourth records force order \(t^{-1/2}\) distinct label values on every set of sufficiently large stationary mass. This excludes a common countable law even if the labels can change. At the other end, with complete cutoffs and a single uniform jump bound, a common comparison through five for some unbounded list exists precisely when the smooth pair space is finite dimensional. These are exact finite-time statements at fixed positive spacing.

## 1. Short times force many measured values

Use a closed connected Riemannian probability manifold, \(L=-\operatorname{div}\nabla\), \(K_t=e^{-tL}\), and any real \(Lf=\lambda f\) with \(\lambda>0\) and \(\|f\|_2=1\). Put
\[
      A=\|L(f^2)\|_2,\qquad
      \varepsilon_f=\left(\frac{\lambda}{12A}\right)^2,\qquad
      r_t=\sqrt{12}\,A\sqrt{t/\lambda}.
\]
These constants are well defined. In fact integration by parts gives
\[
 \langle f^2,L(f^2)\rangle
      =4\int f^2|\nabla f|^2
      =\frac{4\lambda}{3}\int f^4,
             \qquad A\ge\frac{4\lambda}{3}\|f^2\|_2 .
                                                                  \tag{DZ1}
\]

**Theorem DZ.** Suppose \(0<\lambda t\le1\). Let \(P\) be a reversible stochastic transition with stationary probability \(\pi\), and \(g\) a real normalized centered eigenprobe with \(Pg=e^{-\lambda t}g\). Require the two four-letter records of this probe with gap triples \((t,t,t)\) and \((t,2t,t)\), the middle \(2t\) realized by \(P^2\). Assume bounded labels, or absolute integrability of both words. For every measurable set of sites \(B\) with \(\pi(B)\ge1-\varepsilon_f\), the closed \(r_t\)-neighborhood of its set of observed values \(g(B)\) has Lebesgue measure at least one. In particular
\[
                 \#g(B)\ \ge\ \frac{1}{2r_t}
                    =\frac{\sqrt{\lambda}}{4\sqrt3\,A}\,t^{-1/2}.
                                                                  \tag{DZ2}
\]
Thus a given countable stationary law cannot serve any sequence of times tending to zero, even if the kernels and the identified eigenprobes may vary with time. Indeed choose a fixed finite \(B\) of the stated mass. Neither cross-time words, positive semidefiniteness, a cutoff gap nor a jump bound is needed. In particular the conclusion holds for every nontrivial embedding band in the question, in any microscopic dimension.

### The four-letter estimate

Set \(a=e^{-\lambda t}\), \(M_4=\int f^4\), and let \(X,Y\) be successive stationary states. Write \(W=g(X),\ W'=g(Y)\). Conditioning on the middle two sites of each record removes the outer factors \(a^2\), using reversibility. Consequently
\[
    A_j=\langle g^2,P^j g^2\rangle
       =\langle f^2,K_{jt} f^2\rangle\qquad(j=1,2).
\]
For unbounded probes the conditioning is justified by absolute integrability. The positive expression at \(j=2\) is \(\|P(g^2)\|_2^2\) by reversibility and nonnegative integration. At this individual step Jensen gives \(P(g^2)\ge(Pg)^2=a^2 g^2\), hence \(g\in L^4\). No equality of the unpropagated fourth moments has been used.

Positivity of \(\|(I-P)g^2\|_2^2\) yields
\[
     \mathbb E W^4\ge 2A_1-A_2
             = M_4-\|(I-K_t)f^2\|_2^2
             \ge M_4-t^2 A^2 .                                  \tag{DZ3}
\]
By exchangeability and the eigenprobe equation,
\[
          \mathbb E(W'-W)^4=(2-8a)\mathbb E W^4+6A_1.
\]
The coefficient \(2-8a\) is negative for \(\lambda t\le1\). The smooth part satisfies
\[
 \begin{split}
       (2-8a)M_4+6A_1
           &\le (2-8(1-\lambda t))M_4+
              6\left(M_4-t\langle f^2,L(f^2)\rangle+t^2 A^2/2\right)\\
           &=3t^2 A^2 .
 \end{split}
\]
Here \(e^{-u}\le1-u+u^2/2\) is applied spectrally on \(u\ge0\), and the linear terms cancel by (DZ1). As \(|2-8a|\le6\), (DZ3) gives
\[
        \mathbb E(W'-W)^4\le 9t^2 A^2,\qquad
        \mathbb E(W'-W)^2=2(1-a)\ge\lambda t .                 \tag{DZ4}
\]

### Transfer to a one-dimensional absolutely continuous law

Use the exchangeable-pair zero-bias construction of [Goldstein and Reinert, Proposition 2.3](https://www.stats.ox.ac.uk/~reinert/papers/mzbsingpir11.pdf#page=6). For completeness, change the law of \((X,Y)\) by the density
\[
                     \frac{(W'-W)^2}{2(1-a)}
\]
and write \(\mathbb P_*,\mathbb E_*\) for this new law. Draw an independent uniform \(U_0\in[0,1]\) and set \(Z=W+U_0(W'-W)\). For a continuous compactly supported \(\psi\), let \(\Phi(w)=\int_{-\infty}^w\psi(z)\,dz\). Direct integration on the segment and exchangeability give
\[
 \begin{split}
          \mathbb E_*\psi(Z)
           &=\frac{\mathbb E[(W'-W)(\Phi(W')-\Phi(W))]}{2(1-a)}
             =\mathbb E[W\Phi(W)]\\
           &=\int_{\mathbb R}\psi(z)
                      \mathbb E[W\mathbf1_{\{W\ge z\}}]\,dz .
 \end{split}
\]
The density in this formula is between zero and \(\mathbb E W_+=\mathbb E|W|/2\le1/2\) by centering and normalization. Moreover (DZ4) gives
\[
 \begin{split}
        \mathbb P_*(X\notin B)
            &\le \frac{3tA}{2(1-a)}\sqrt{\pi(B^c)}\le\tfrac14,\\
        \mathbb E_*|Z-W|^2
            &=\frac{\mathbb E(W'-W)^4}{6(1-a)}
                      \le 3 A^2 t/\lambda=r_t^2/4 .
 \end{split}
\]
Thus with probability at least \(1/2\), \(X\in B\) and \(|Z-g(X)|\le r_t\). The density bound requires at least unit length for this neighborhood. For finitely many values its length is at most \(2r_t\#g(B)\). This proves (DZ2). \(\square\)

**A related Jensen implication for common labels.** In the mixed comparison of [D1, Section 2](dimension.md), use probability coordinates for \(U\). At each listed step and for every real band vector \(v\),
\[
       U K_t(v^2)=P_t((Uv)^2)\ \ge\ (P_t Uv)^2=(U K_t v)^2 .
\]
If listed times approach zero, the left side converges to \(U(v^2)\) in \(L^2\), and the right side to \((Uv)^2\) in \(L^1\). Both limits have integral \(\|v\|_2^2\), so equality holds almost everywhere. Polarization gives \(U(vw)=(Uv)(Uw)\) for band inputs. This argument eliminates hidden pair defects at the endpoint. The quantitative theorem above already rules out the common countable law without imposing this extra identity.

## 2. Sharpness in the order and in the number of values

**Through three on the unit sphere.** On \(S^d\) the full first band at cutoff \(d\) has nonconstant orthonormal basis \(\sqrt{d+1}\,x_j\), \(1\le j\le d+1\). It embeds the sphere. On \(d+1\) independent uniform signs use the corresponding coordinate signs, with independent flips of probability \((1-e^{-dt})/2\) in each step of time \(t>0\). Products of \(k\) different signs have multiplier \(e^{-kdt}\), giving the exact complete cutoff. At order three every centered word vanishes by simultaneous sign reversal, as on the sphere. Words with a unit reduce to the two-point identity. All mixed times work with this one finite law, and the finitely many sites fit on a line at any prescribed separation with one jump cap. Thus changing three observations to four can end the possibility of a common comparison down to arbitrarily short times, even on an embedding band in dimension four.

**Through five on the circle, with a separate model at each \(t\).** On the unit circle use the complete cutoff one. For each sufficiently small \(t>0\), set
\[
   a=e^{-t},\quad h=1-a,\quad N=\operatorname{round}(\sqrt{2}\pi/\sqrt h),
   \qquad w_j=1-\cos(2\pi j/N),\qquad u=w_1/h,\quad v=w_2/h .
\]
On the uniform \(N\)-cycle give total probabilities \(p,q\) to the jumps \(\pm1,\pm2\) respectively, split equally between the two signs in each pair. Hold with probability \(1-p-q\). Solve
\[
          p u+q v=1,\qquad
          p u^2+q v^2=3-2h+h^2/2 .
\]
As \(t\downarrow0\), \((u,v)\to(1,4)\), so \((p,q,1-p-q)\to(1/3,1/6,1/2)\). In particular this is a stochastic step at every sufficiently small positive \(t\). Its Fourier multipliers are
\[
             b_j=1-(p+4q)w_j+2q w_j^2 .
\]
The first equation yields \(b_1=a\). The identity \(1-\cos(2\theta)=4(1-\cos\theta)-2(1-\cos\theta)^2\) and the second equation give \(b_2=1-4h+2h^2(3-2h+h^2/2)=a^4\). On \([0,2]\) the quadratic converges uniformly to \(1-w+w^2/3\), whose minimum is \(1/4\). For \(j\ne0,\pm1\bmod N\), one has \(w_j\in[w_2,2]\), and the maximum on this interval is at most \(\max(a^4,1-2p)<a\) by convexity. This proves positive semidefiniteness and the entire cutoff.

Map the smooth first characters to the corresponding cycle characters, taking real and imaginary parts with the usual normalization. In a stationary word through five, individual charges belong to \(\{0,\pm1\}\). For \(N>5\) their total vanishes modulo \(N\) exactly when it vanishes as an integer. Otherwise both expectations are zero. For a zero total, the absolute charge across any gap is bounded by the smaller number of letters on its two sides, hence at most two. The equalities of the first two multipliers give every positive integer wait and all these words exactly.

At fixed spacing \(a_{\rm site}>0\), assign the cyclic labels to line positions \(a_{\rm site}j\) using the cyclic itinerary of the even indices in increasing order and then the odd indices in decreasing order, \(0\le j<N\). The position change per cyclic neighbor is at most \(2a_{\rm site}\), including wraparound. The step has jump cap \(4a_{\rm site}\). Thus \(\Theta(t^{-1/2})\) sites suffice, attaining the order of (DZ2). Tensoring \(d\) copies gives the first complete embedding band of the square \(d\)-torus, with \(\Theta(t^{-1/2})\) values per coordinate probe and \(N^d\) sites in \(d\) coordinates. Exactness follows by factorization on tensor letters, and the only nonconstant modes at or above the threshold are the single-coordinate first characters. The scalar lower bound alone does not assert optimality of the number of sites for \(d>1\).

As a numerical check, at \(t=0.07,0.02,0.001,0.00001\) the corresponding cycle sizes were \(17,32,141,1405\). The largest error in the two target multipliers was below \(2\cdot10^{-16}\), all spectra were positive with strict cutoff separation, and the maximum jump equaled four spacings in every case. The proof for the whole short interval uses the quadratic estimates, independently of these samples.

## 3. Unbounded time sets with a common jump bound

**Theorem DL.** For a nontrivial complete band, existence of a common comparison through five for *some unbounded set of times* on a positively separated subset of a finite-dimensional Euclidean space with one uniform jump bound is equivalent to finite dimension of the measured pair space \(\mathcal P\). If it holds, a finite site set on a line suffices simultaneously for all mixed words on a sufficiently late ray. An entire infinite lattice is impossible under the global jump bound in this statement.

**Proof.** Let \(\lambda_1>0\) be the first smooth positive energy. The complete cutoff forces the spectrum on the orthogonal complement of the constants into \([-1,\beta_t]\), \(\beta_t=e^{-t\lambda_1}\). No positivity of the operator on that complement is assumed. For any mean-zero \(h\),
\[
          \|P_t h\|_2^2\le\beta_t\|h\|_2^2+
                              (\beta_t-1)\langle h,P_t h\rangle
                                                                  \tag{DL1}
\]
by the scalar inequality \((s+1)(s-\beta_t)\le0\). If sites \(x,y\) are more than twice the jump bound apart, take \(h=\mathbf1_x/\pi_x-\mathbf1_y/\pi_y\). The two propagated terms have disjoint supports and integrals one. Their squared norms therefore sum to at least two. The cross entries between \(x\) and \(y\) vanish and the diagonal entries are nonnegative, so \(\langle h,P_t h\rangle\ge0\). Equation (DL1) gives
\[
                    2\le\beta_t(1/\pi_x+1/\pi_y),
\]
which is impossible along an unbounded set of times for fixed positive masses. The placement has bounded diameter and hence finitely many sites by separation. The measured pair isometry from four observations now forces \(\dim\mathcal P<\infty\).

Conversely suppose \(\mathcal P=V\oplus H\) is finite dimensional. Use a single cell of probability one in [D2, Section 4](dimension_arrays.md), with a real energy basis of \(H\), \(Q=I\), \(d_{pi}=z_{pi}\), \(\Delta_p=A_p\). The finite third-tensor construction gives centered orthonormal labels \(Y_i,Z_j\) meeting (S4). On their common probability space keep the constant fixed, give each \(Y_i,Z_j\) its heat multiplier, and put zero on the orthogonal remainder. The density relative to the destination probability is
\[
        1+\sum_i e^{-t\lambda_i}Y_i(x)Y_i(y)
                +\sum_j e^{-t\mu_j}Z_j(x)Z_j(y)
\]
with positive low energies \(\lambda_i\) and high energies \(\mu_j>\Lambda\). It tends uniformly to one, so it is positive on the whole ray after a finite threshold. These are commuting positive semidefinite reversible stochastic steps with the exact cutoffs. The pair discrepancy is killed by every step and the multiplier compressions are the prescribed ones by (S4), proving the mixed records through five as in D2. Place the finite outcomes consecutively on a line. \(\square\)

Together DZ and DL imply that on an infinite separated site set with one fixed countable law and a common jump cap, a nontrivial common comparison through four with complete cutoffs can only use times in a compact subset of \((0,\infty)\). The statement is about the listed one-step times. Sums formed within arbitrary positive gaps are free to be unbounded.

## 4. Audit of D1, weak mixing and equality

**Row supports and the absolute matrix.** The isometry from mixed fourth records is on the spectral pair space, which may be much smaller than the full smooth space. At a given site \(x\), projecting a dependence of the monomial translates of \(U^*e_x\) onto each nonzero energy component forces a scalar exponential polynomial to vanish at every visible energy. The distinct sums through degree \(k\) number \(\binom{k+r}{r}\), and there are fewer rows in its support ball for a single large \(k\) uniform over \(x\) if \(n<r\). The rank is exactly the smaller of the number of visible levels and the number of distinct times by the exponential zero bound. This also works for arbitrarily many distinct one-step times with the same jump cap. In an adapted eigenbasis the active multiplicity bound gives at most \(Kq\) entries per row. For finitely supported \(b\),
\[
    \||U|b\|^2\le Kq\sum_{x,j}|U_{xj}|^2 |b_j|^2=Kq\|b\|^2 .
\]
This proves (D6) and the shell \(\ell^1\) bound by testing against indicator vectors of the active shell. Neither simplicity nor a bound on the dimension of the ambient eigenspaces enters.

**Spectral spread.** The sign convention \(W(t)=e^{-it\sqrt L}\) agrees with [Zelditch, Theorem 9.1](https://sites.math.northwestern.edu/~zelditch/Eigenfunction.pdf#page=194). The needed variance statement is [Theorem 9.6(i)](https://sites.math.northwestern.edu/~zelditch/Eigenfunction.pdf#page=198). For a fixed \(t\), apply it to the real and imaginary self-adjoint parts of \(F_f(t)M_f\). Passing to the fixed-ratio shell costs a bounded ratio of the cumulative count to \(N\) by Weyl's law. An adapted orthonormal eigenbasis is permitted. The triangular time average has Fourier transform \((\sin(Tu/2)/(Tu/2))^2\), including value one at zero. Every term in its average of \(|C_i(t)|^2\) is therefore nonnegative, including cross terms inside an energy multiplicity. The series is absolutely integrable by \(\sum_j|\langle\phi_j,f\phi_i\rangle|^2\le\|f\|_\infty^2\). Dominated convergence at fixed \(T\) followed by the weak-mixing correlation estimate as \(T\to\infty\) proves (D7). No uniform-in-time Egorov estimate is required. On the active-active block Hölder gives
\[
          \sum |a_{ij}|^2\le
               \left(\sum |a_{ij}|\right)^{2/3}
               \left(\sum |a_{ij}|^4\right)^{1/3}=o(N).
\]
Fixed linear combinations of finitely many conjugated letters therefore satisfy (D8).

**Shell leakage and the density inequality.** For a fixed polynomial \(A\) in \(H\), the commutator is bounded \(H^1\to L^2\) by the product rule and the Sobolev boundedness of multiplication and \(W(t)\). The spectral gap to the exterior on the interior shell is at least \(\varepsilon R\). Squaring and summing the \(O((\varepsilon\sqrt R)^{-1})\) losses there, and bounding the boundary contribution by Weyl counting, proves \(\|(I-E)AE\|_{\rm HS}=o(\sqrt N)\). Uniform polynomial approximation handles continuous functions of \(H\). To check (D10), use
\[
       D^2=(1-2\rho)P_E+\rho^2E,\qquad
       DHD=P_EHP_E-\rho P_EHE-\rho EHP_E+\rho^2 EHE .
\]
By (D8) the first term of \(DHD\), tested against bounded \(b(H)\), has trace \(o(N)\). Each mixed trace after removing the intervening shell and before multiplying by \(-\rho\) has limit \(\rho\int h b(h)\) after division by \(N\). The full term gives \(+\rho^2\int h b(h)\), leaving \(-\rho^2\int h b(h)\). For nonnegative \(b\), the excess above \(M_h\operatorname{Tr}(D^2 b(H))\) is at most
\[
             \|b(H)\|\operatorname{Tr}\big(D^2 (H-M_h)_+\big)
                       =o(N)
\]
by the first trace formula. This uses positivity after sandwiching by \(D\), without requiring \(D\) to commute with \(H\). The lower bound follows in the same way. Tests concentrated near a violating value of the continuous symbol would have positive measure, proving the pointwise inequalities. Since \(\int h=0\) and \(h\ne0\), both extrema have strict opposite signs. Their two inequalities yield \(\rho\le1/2\).

**Equality at one subsequential shell density.** Use \(D=P_E-E/2\) exactly, even if \(\operatorname{rank}P_E\ne N/2\) at every finite shell. Then \(D^2=E/4\). For the real linear combination \(H\), including arbitrary fixed geodesic times, (D10) gives
\[
     N^{-1}\|DH+HD\|_{\rm HS}^2
          =\frac2N\operatorname{Tr}(D^2 H^2+D H D H)\longrightarrow0 .
\]
For odd \(j\), the identity
\[
         DH^j+H^jD
          =\sum_{k=0}^{j-1}(-1)^k H^k(DH+HD)H^{j-1-k}
\]
bounds the left side in Hilbert–Schmidt norm by \(o(\sqrt N)\). Taking its trace against \(D\) gives \(\operatorname{Tr}(E H^j)/2=o(N)\) since \(\|D\|_{\rm HS}=\sqrt N/2\). Thus every odd moment of \(h\) is zero. The shell sequence is fixed by \(\rho_R\to1/2\), and all the other limits hold along that sequence for *each* fixed test. There is no need to take a common subsequence of eigenfunctions indexed by uncountably many times. Polarization gives vanishing of every odd joint monomial of a finite geodesic sample. Compactness of the joint range and polynomial density give simultaneous sign symmetry.

The support of each finite sample law equals the image of the compact cosphere bundle because Liouville measure has full support. The time-zero result defines the smooth involution \(\sigma=F^{-1}(-F)\) for an embedding \(F\). Fix a unit geodesic. The requirements on initial data to realize its transformed position at any one time are closed, and every finite collection is attainable by the joint support symmetry. Compactness gives one initial datum valid for all times. Differentiating the resulting unit-speed geodesic gives preservation of every unit norm by \(d\sigma\), hence of the metric. To verify freeness, a fixed point is a zero of the injective \(F\), so at most one exists. At this point an almost arbitrary linear map \(A:\mathbb R^m\to\mathbb R^d\) has \(A dF\) invertible. Off this point the incidence equation \(A F(y)=0\) is submersive in \(A\), and Sard's theorem for projection of the incidence manifold gives simultaneous regularity elsewhere. For such \(A\), the mod-two count of zeros of \(AF\) is zero, since the map from a closed manifold misses a point of \(\mathbb R^d\). All nonfixed zeros pair under \(\sigma\), excluding a unique fixed zero.

**Converse at the endpoint.** In [FTS, Sections 2–4](../equivalence_20261227b/five_mixed_four.md), symmetrizing the low cubature preserves the moments since the low basis can be chosen with definite parity. Flipping the auxiliary variables with the corresponding parities leaves the independent laws invariant. Every auxiliary pair variable used in the tilt (T3) is even. The transition density has only products of two labels of the same parity at its endpoints, and the high signs can stay unchanged. Thus the completed comparison has the same vanishing of centered five-letter words as the smooth side. Units reduce the remaining cases to the four-letter theorem. This is a specified-time result on compact intervals bounded away from zero.

## 5. Audit of D2, interpolation and time quantifiers

**Necessity.** Restrict the measured pair isometry to \(H\). Unit cube grouping and padding preserve all rows and give a fixed finite slot count by separation. Apply just one selected step to the bounded pair product minus its low projection. This yields \(S d_{pi}=Q T_s z_{pi}\). Symmetry gives \(T_s Q^* d_{pi}=T_s z_{pi}\), hence \(Q^*d_{pi}=z_{pi}\) by injectivity. The complete cutoff gives an upper spectral gap. Lazification bounds the two-sided norm off constants. The ensuing exponential stationary tail controls the normalized residuals despite arbitrarily small individual site masses. The bounded visible multiplicity argument in D1 uses the rank condition or the infinitely many distinct times with a uniform jump bound. The necessity proof never uses a lower bound on those times.

**Hermite correction.** Let \(M=KD_0\) as in the source, and \(r\) be a reached multiplier of \(T_s\). The neighborhood interpolation degree is at most \(2M-1\), with coefficients bounded by \(C_M\|f\|_{C^{2M}}\) by Newton differences on the repeated nodes. For an edge \(x,y\), the two interpolants agree with both values and derivatives on \(\Sigma_x\cup\Sigma_y\). Therefore \(H_x-H_y\) vanishes on the full grid \(\Sigma_y\times\Sigma_x\), including coincident nodes. The polynomial remainder in the second variable agrees there and has degree less than \(\#\Sigma_x\) in that variable. In particular \(K_{xy}(z,\cdot)\equiv0\) for every \(z\in\Sigma_y\). Monic division has bounded coefficients for the bounded degrees and bounded nodes here. It introduces no factor involving an inverse spectral gap.

For \(Q_r=Q\mathbf1_{\{r\}}(T_s)\), the identity \(SQ_r=rQ_r\) gives
\[
 \sum_{x,y}S_{xy} H_y(S,r)e_y e_x^* Q_r
                =r\sum_y H_y(S,r)e_y e_y^* Q_r .
\]
This is exactly the term subtracted from the \(H_x\) contribution in \((X^*-X)Q_r\). Thus \(YQ_r=(X^*-X)Q_r\). In \(Y^*Q_r\) the coefficient becomes \(K_{xy}(r,S)e_x e_y^*Q_r\), zero because \(e_y^*Q_r\ne0\) requires \(r\in\Sigma_y\). The sign in \(Z_f=(X+X^*-Y-Y^*)/2\) is correct. The finite degree of the support graph bounds the absolute row and column sums of any fixed power of \(S\). Hence all these operations are bounded for signed matrices. Empty node sets contribute no required interpolation. Linearity and continuity extend the identities from the individual eigenspaces to \(H\). No condition at a possible hidden spectral value zero is needed.

**Uniformity of the family.** It suffices to start with \(t\ge 2s(2M+2)\) for \(f_t(x)=x^{t/(2s)-2}\) to belong to \(C^{2M}([0,\eta])\). For \(0\le j\le 2M\) the derivative is bounded by
\[
              C_{s,M}(1+t)^{2M}\eta^{t/(2s)-2-2M}.
\]
Since \(0<\eta=e^{-s\lambda_*}<1\) is fixed, this has the required exponential factor \(e^{-\lambda_*t/2}\). Functional calculus is used on the measured \(T_s\) only. The signed \(S\) is used through bounded-degree polynomials, with the outer factors \(S\) on both sides. In particular the rightmost factor removes every component of \(d_{pi}-Qz_{pi}\). Squaring gives the norm in (S3) and a propagation bound independent of \(t\) on this ray. This first lower bound on \(t\) ensures differentiability. The final threshold can be larger for positivity and cutoff separation.

One fixed regrouping \(J\) is sufficient. An original cell in a grouped cell \(x\) has norm at least \(J\|x\|_\infty-(J-1)\), which gives the needed estimate even on negative coordinates. The finitely many grouped coordinates cost a constant independent of \(t\). In the conditional law, each asymmetric two-point scalar has zero mean, second moment \(AB=\epsilon\) and third moment \(AB(A-B)\). Bounded tensor coefficients and fixed positive \(\epsilon\) bound the two values and give a positive lower probability bound. Independent additions with zero means sum their third tensors. The resulting labels and probabilities work on the whole ray.

The low spectral correction converges uniformly to zero. On the support of \(S_t\), the denominator from the mean motion is bounded below by a constant times \(e^{-t\Lambda}\), and the high term decays since \(\lambda_*>\Lambda\). The remaining eigenvalues on conditional means and variable low channels are bounded by \(2\epsilon_t\), strictly below the cutoff. For each compact time interval the powers \(k_t\) are bounded and their path probabilities have a common positive lower bound on positive entries. The physical jumps from the mean powers need not remain bounded over an unbounded ray, in agreement with DL.

Precisely, a signed witness gives a *single* family for arbitrary mixed gap compositions of steps at \(t\ge T\). Restriction to one compact subinterval of positive length yields infinitely many distinct times with a common jump bound and finite lists of arbitrarily high rational rank. The reverse direction starts with one list as stated in D2 and yields a threshold depending on the witness, potentially above all original times. For a specified earlier list, only necessity has been proved. Commutation off the measured space does not follow from Hermite interpolation.

## 6. Audit of D3, the two spectral tests

The active columns \(P_\lambda z_{pi}\) span \(H_\lambda\) by definition, so the least singular value of \(Z_\lambda^*\) is strictly positive. For \(C_{x\lambda}=\|P_\lambda Q^*e_x\|\), the uniform row bound on visible energies and the column squared sums \(\dim H_\lambda\le m^2\) give \(\|C\|\le\sqrt{K m^2}\). Entrywise domination by \(C_g C^*C\) bounds \(B\) as an operator by testing against absolute values. A ball containing all but \(e^{-2s}\) of the mass can be taken of radius \(C(1+s)\). Each site contributes to at most \(K\) visible energies and \(K^2\) visible pairs. Therefore the counting estimates (R7) hold also for ordered pairs, with no lost extra exponent of \(n\).

The interpolation in (R8) differs from the symmetric interpolation in D2. It uses one actual time \(s_0>0\) and pays for gaps. The site polynomial has zero constant term, and the pointwise bound on the counting-coordinate vector \(d_{pi}\) persists under every power of this stochastic step. For \(\mu>\lambda\),
\[
      1-e^{-s_0(\mu-\lambda)}
           \ge(1-e^{-s_0})\min\{1,\mu-\lambda\}.
\]
For \(\mu<\lambda\) use \(e^{s_0(\lambda-\mu)}-1\ge s_0(\lambda-\mu)\). Factoring out \(\theta_\lambda\) proves the denominator estimate, so the coefficient sum is bounded by \(C e^{s_0 K\lambda}\delta_\lambda^{1-K}\). At the selected row all other visible components vanish. Taking the norm over the pair coordinates yields (R8) with \(M\ge\max\{1,K,s_0K\}\), because the \(\sigma_\lambda\) are uniformly bounded above. One application of (R8), followed by Cauchy–Schwarz on the other factor, gives \(B_{\lambda\mu}\le C a_\lambda^{-M} b_{\lambda\mu}\). Multiplication by \(a_\lambda^M B_{\lambda\mu}^{M-1}\) proves the asserted power bound. No uniform Diophantine condition or change of observation times is used.

In the converse, entrywise nonnegativity of \(B\) preserves the positive cone, so \(h=\sum_{j\ge0}c_0^{-j} B^j w\) satisfies \(h\ge w>0\) and \(Bh=c_0(h-w)\). This does not require a positive quadratic form for \(B\). The incident weights have squared sum at most \(1/2\). On each edge with positive weight their product is \(B_{\lambda\mu}/(2c_0)\), uniformly bounding the rescaled off-diagonal operators. The two summands at the edge are orthogonal, and the private weight fills exactly the remaining diagonal norm. Equality of the compression follows on every finite set of energy blocks and extends by boundedness.

The count in (R4) covers both orientations in (R9). A block norm exceeding its threshold forces at least one of the two bounds to exceed a fixed multiple of that threshold. Square roots and fixed factors preserve the exponent in (R2). Arranging in increasing lattice radii then gives the exponential pointwise bound for the finitely many \(d_{pi}\) with one common enumeration. All high motions may be taken diagonal on the copies, which does yield commutation on the full atomic space after the fixed conditional construction. Finally \((w_\lambda B_{\lambda\mu})^C\le C' a_\lambda B_{\lambda\mu}\) uses (R5) and bounded entries, while \(a_\lambda\le w_\lambda\) gives the opposite implication between the counts.

Under (R5), a first passing \(k<r\) is optimal on every sufficiently late rank-\(r\) list. Smaller dimensions fail even early. If all \(k<r\) fail, this only excludes them. Without (R5) use D2, since the two D3 tests may differ.
