# Many stable translates of the first square on a full open set of tori

## 1. Input theorem

Write \(A=(g^{ij})\) for the cometric of a smooth Riemannian metric on the \(2\pi\)-periodic torus \(\mathbb T^d\), \(L_A\) for its nonnegative Laplacian, \(K_t^A=\exp(-tL_A)\), and \(\mu_A\) for probability volume. Whenever the first positive eigenvalue is simple take a normalized real first eigenfunction \(f_A\). The input
\[
                             h_A=f_A^2
\]
is independent of sign. Everything below uses function coordinates on the same torus. The test Fourier coefficients in Section 3 are taken against **flat** probability measure, including at nonflat metrics.

**Theorem MV.** Let \(d\ge3,\ r\ge2\) be integers with \(d(r-1)>2r\). Fix
\[
               2/d<\beta_-<\beta_+<1-1/r.                       \tag{V1}
\]
There is a nonempty full open neighborhood \(\mathcal U\) of smooth cometrics on \(\mathbb T^d\) with uniformly simple first positive eigenvalue and uniformly Morse first eigenprobe. In particular the neighborhood is not restricted to metrics with a reflection symmetry. There is a fixed scale ratio \(B>1\), and constants \(c,C>0\), with the following properties.

For every fixed \(A\in\mathcal U\), every sufficiently large integer \(R\), and any chosen \(H_R\ge1\), there is a smooth cometric \(A_R\) with
\[
                    \|A_R-A\|_{C^j}\le C_j(A)e^{-H_R}            \tag{V2}
\]
for each fixed derivative order \(j\). It remains in a fixed full neighborhood of uniform first simplicity and the Morse condition. Form the scales \(E=B^k\) in \([R^{\beta_-},R^{\beta_+}]\) and put \(T_E=R/E\). At each scale use \(R\) canonical times
\[
                        t_{E,i}=T_E(1+i/R),\quad 0\le i<R .
\]
The operator from Euclidean coefficient space to \(L^2(\mu_{A_R})\) with columns \(K_{t_{E,i}}^{A_R}h_{A_R}\) has at least \(cR\log R\) singular values at least
\[
                              e^{-C R(1+H_R)} .                 \tag{V3}
\]
This remains true on requiring the first \(\lfloor R/2\rfloor\) moments of the coefficients, taken separately in each scale, to vanish. In particular all the outputs on this restricted domain are mean zero. The constants in the number and size of singular values are independent of \(A,R,H_R\) in the chosen ball. For the count the constant \(c\) may be decreased by a fixed factor without notice in finite-dimensional selections below.

There is a stronger determinant assertion. Put \(M\asymp R\log R\). One can take \(M\) orthonormal coefficient vectors in the restricted domain and \(M\) orthonormal fixed flat Fourier tests so that the absolute determinant of their \(M\times M\) matrix at \(A_R\) is at least
\[
                              e^{-C R M(1+H_R)} .               \tag{V4}
\]
The coefficient vectors and Fourier tests may depend on \(R\) but can be chosen independently of the target background and \(H_R\). This assertion permits simultaneous additional metric perturbations by [the analytic transfer and clock argument](mixed_volume_transfer.md).

For a prescribed smooth neighborhood of \(A\), choose \(H_R\) a sufficiently large fixed constant. Then every sufficiently large \(R\) has an approximant in that neighborhood with the cost \(e^{C'R}\) for recovering \(cR\log R\) orthonormal outputs. If \(H_R\to\infty\), the approximants converge smoothly with (V2). One may take \(H_R=\log\log R\), or any more slowly diverging sequence. For \(H_R=o(\log R)\), Section 2 of [the transfer argument](mixed_volume_transfer.md) passes the same estimates up to fixed factors in the exponent to actual nonnegative integral sums of the clocks
\[
                         1,2^{1/r},\ldots,2^{(r-1)/r},
\]
and also to every list satisfying its covering condition, including almost every positive list of length \(r\). The canonical times are an analytic intermediary, not additional required observations. In particular (V1) allows \(d=4,r=3\), and \(d\ge5,r=2\).

## 2. A split center and a full neighborhood of Morse probes

Write \(m=d-1\), \(x\in\mathbb T^m\), \(y\in\mathbb T\). Fix \(G_0=16I_m\), and consider the cometrics
\[
       A(G,\eta,\delta)=
       \operatorname{diag}\left(
         (1+\eta\cos 2y)^{-2/m}G,\quad
                       1+\delta\sum_{j=1}^m\cos x_j\right) .    \tag{V5}
\]
At \(G=G_0,\eta=\delta=0\) the first positive level consists of \(\sqrt2\cos y,\sqrt2\sin y\). On the subspace even under \(x\mapsto-x\) and \(y\mapsto-y\) separately the cosine is simple and uniformly isolated. The same description holds with \(G\) sufficiently near \(G_0\). We continue the cosine branch first in that even subspace. Its choice at a symmetric reference involves no assertions about a repeated first eigenvalue on the final metric.

At \(\delta=0\) the density of (V5) relative to flat volume is \(1+\eta\cos 2y\). The first eigenvalue derivatives at \(\eta=0\) on cosine and sine are respectively \(-1,+1\), by integrating \(\cos 2y\) times the difference between the squared derivative and the squared normalized mode. The parities are preserved, and the other levels are separated by a fixed gap from this cluster. Thus a fixed sufficiently small \(\eta_*>0\) gives a genuinely simple first eigenvalue on the full space, on the even cosine branch. At this metric the first mode depends only on \(y\), since translations in the \(x\)-coordinates preserve the metric.

We verify the Morse condition explicitly. At \(G_0,\eta=0,\delta=0\), variation in \(\delta\) of the normalized even eigenfunction gives
\[
               \dot f=-\sqrt2\cos y\sum_{j=1}^m
                                           \frac{\cos x_j}{(G_0)_{jj}} .
                                                                  \tag{V6}
\]
Indeed the change of the operator on pure \(y\)-functions is \(-(\sum_j\cos x_j)\partial_y^2\). Its first energy and normalization variations vanish by horizontal mean zero. The shifted resolvent on \(\cos x_j\cos y\) divides by \((G_0)_{jj}\), giving (V6). The restrictions at \(y=0,\pi\) are Morse functions of \(x\). By continuity of the even branch in \(C^2\), they remain Morse for the \(\delta\)-derivative at \(\eta_*,\delta=0\), on taking \(\eta_*\) small. The restrictions of the unvaried mode at those two values of \(y\) are constant in \(x\). Thus for any sufficiently small fixed \(\delta_*>0\) the perturbed restrictions are Morse as well, by subtracting the constant and dividing by \(\delta_*\). Evenness in \(y\) makes the \(y\) derivative and the mixed second derivatives zero there. The \(yy\) Hessian entry is nonzero there, by \(C^2\) closeness to the cosine. There are no interior zeros of the \(y\) derivative away from those two tori. This follows by its fixed sign away from the endpoints and the uniform sign of the second derivative near each endpoint. Consequently \(A_*=A(G_0,\eta_*,\delta_*)\) has a Morse first mode and a simple first positive level.

Fix an integer \(k>d+6\). By isolated spectral projection continuity and elliptic regularity there is a full \(C^k\) ball about \(A_*\) with uniform spectral isolation, Morse estimates and bounds for the first normalized eigenfunction in \(C^2\). In particular its critical points lie in finitely many disjoint charts where the gradient map has an inverse Lipschitz bound, and the gradient has a positive lower bound away from these charts. More precisely, there is \(c_0>0\) with
\[
           |df_A(x)|_A\ge c_0\min(1,\operatorname{dist}
                                         (x,\operatorname{Crit}f_A))
\]
uniformly on a smaller ball, by the uniform invertibility of the Hessian near the original critical points and compactness elsewhere. Distances can be taken in the fixed flat metric.

We will use a slightly larger analytic ball of full first simplicity around \(A(G_0,\eta_*,0)\), with local holomorphic first square as in [the transfer proof](mixed_volume_transfer.md). Choose \(\delta_*\) small enough that \(A_*\) is within one hundredth of its radius from the center. Then shrink the Morse ball to lie strictly inside that same one-hundredth ball. Use a smaller concentric neighborhood as \(\mathcal U\). These choices leave room to use straight complex line disks of parameter radius 16 between points of the smaller balls.

## 3. Many well-separated flat Fourier modes at every scale list

Choose a fixed small cube of real symmetric matrices \(G\) about \(G_0\) in the independent entries. Its size may have to be decreased as in Section 5, but is fixed independently of \(R\). Each \(G>10I\). At energy scale \(E\) use labels
\[
    (k,n)\in\mathbb Z^m\times8\mathbb N,\qquad
           \sqrt E\le k_j,n\le 2\sqrt E ,
           \quad \Lambda(k)=k^{\mathsf T}Gk,\quad
                          \lambda_{k,n}=\Lambda(k)+n^2 .         \tag{V7}
\]
There are \(M_E\asymp E^{d/2}\) labels, with energies in \([aE,bE]\) for fixed \(0<a<b\). By (V1) we have \(M_E/R\to\infty\) uniformly in the scales. The fact that the last coordinate also varies is essential at \(d=4,r=3\).

Choose \(G\) uniformly from this cube. For a pair with different horizontal indices \(k,l\), the probability that its energy difference has modulus below \(\varepsilon E/R\) is at most
\[
                  C\varepsilon\sqrt E/(R\|k-l\|_\infty).
\]
Indeed vary the diagonal entry of \(G\) corresponding to a maximal coordinate difference. Its coefficient \(k_j^2-l_j^2\) has modulus at least \(2\sqrt E\|k-l\|_\infty\), by the positive coordinate ranges. For \(k=l\) and different angular indices the deterministic difference already exceeds the threshold for large \(R\).

For each fixed label the sum over other labels of \(1/\|k-l\|_\infty\), excluding \(k=l\), is \(O(E^{m/2})\). In fact there are \(O(s^{m-1})\) horizontal offsets at distance \(s\) and \(O(\sqrt E)\) angular choices, and \(m\ge2\). Thus the expected number of close pairs is at most \(C'\varepsilon M_E^2/R\). Fix \(\varepsilon>0\) so small that this is below \(M_E^2/(32R)\). With probability at least \(3/4\) there are at most \(M_E^2/(8R)\) close pairs. The elementary independence bound \(M_E^2/(M_E+2e)\) on a graph with \(e\) edges then supplies \(R\) pairwise separated energies. For the bound take vertices appearing earliest among their closed neighborhoods in a random ordering and apply Cauchy–Schwarz.

The expected fraction of scales failing this test is at most \(1/4\). At each sufficiently large \(R\) we can therefore choose **one** \(G_R\) and a set \(\mathcal E_R\) of at least half the scales on which there are \(R\) selected labels per scale separated by at least \(\varepsilon E/R\). This choice need not be the same at different \(R\)'s, since the exterior-volume determinant will be transported to the desired background. The constants in the scale test are independent of the ratio \(B\) used for the progression of scales.

## 4. One determinant of the reference variation

On each good scale take the \(R\) canonical times and an orthonormal coefficient basis for
\[
   \left\{d\in\mathbb R^R:\sum_{i=0}^{R-1} d_i t_{E,i}^j=0
                                    \quad(0\le j<\lfloor R/2\rfloor)\right\}.
\]
Use zero extensions to the other scales. Denote the resulting basis vectors by \(d^{(l)}\), \(1\le l\le M\). We have \(cR\log R\le M\le CR\log R\) since there are \(\asymp\log R\) scales for each fixed \(B>1\). Write their exponential sums as \(p_l(\xi)=\sum d^{(l)}_{E,i}e^{-t_{E,i}\xi}\).

The rectangular matrix of \(p_l(\lambda_{k,n})\) on all the selected labels has least singular value at least \(e^{-C_1 R}\). Here is the argument from [JI](five_joint_filters.md). On the diagonal scale the \(R\) times are separated by \(T_E/R\), the \(R\) energies by \(\varepsilon E/R\), and \(T_E E=R\). JI gives inverse norm at most \(e^{C'R}\) for the full exponential matrix, independent of \(B\). Restricting its input to the orthonormal filter basis preserves this lower bound on singular values. On a lower energy scale the moment zeros and real Taylor remainder give a bound per entry
\[
                 \sqrt R(2bR/B)^{\lfloor R/2\rfloor}/\lfloor R/2\rfloor! .
\]
On a higher scale the bound is \(\sqrt R\,e^{-aBR}\). Choose \(B>4b/a\) sufficiently large that both are below \(e^{-(C'+3)R}\) for all large \(R\). This also disjoins the angular ranges of different scales. The off-diagonal perturbation has polynomially many entries and is absorbed by the diagonal estimate. This order of choices is valid because the separation constants of Section 3 were independent of \(B\).

In the real subspace even in \(x\) and \(y\) separately, at the flat reference \(A(G_R,0,0)\), put
\[
     f_0=\sqrt2\cos y,\qquad
     u_{k,n}=2\cos(k\cdot x)\cos(ny),\qquad
     H(x,y)=\sum_{\text{selected }(k,n)} u_{k,n}.
\]
These \(u_{k,n}\) are orthonormal at flat probability volume, even if some other modes have coincident energies. Change only the last cometric entry to \(1+\alpha H(x,y)\), and denote the operator by \(L_\alpha\). Its derivative on a pure angular function is
\[
             \mathcal R u=-H u''-\tfrac12 H_y u'.
\]
Indeed the density is proportional to \((1+\alpha H)^{-1/2}\). Horizontal mean zero gives zero first variation of the cosine energy and of the normalization term, hence
\[
              \dot f=-(L_0-1)^{-1}\mathcal R f_0
\]
on the subspace of horizontal mean zero. This resolvent is bounded since \(G_R>10I\).

For every positive \(t\), with \(f_\alpha\) the normalized even continuation, the flat coefficient of the state \(K_t^\alpha f_\alpha^2\) at a selected label vanishes at \(\alpha=0\). Its derivative at zero is exactly
\[
 \left.\partial_\alpha\right|_0
         \langle u_{k,n}, K_t^\alpha f_\alpha^2\rangle_{\rm flat}
       = w_{k,n}e^{-t\lambda_{k,n}},\qquad
 w_{k,n}=-\frac{2\Lambda(k)}{(\Lambda(k)+n^2)^2-4n^2}.            \tag{V8}
\]
For the derivative of the heat itself, the input \(f_0^2=1+\cos 2y\) has only frequencies zero and two. The constant is killed by the operator variation, and applying \(\mathcal R\) to \(\cos 2y\) gives only the shifted angular frequencies \(n'\pm2\). These are excluded from all selected labels since the \(n'\)'s are multiples of eight. The derivative-of-heat integral carries this same support after each flat propagation, hence contributes zero. Equivalently this follows from the resolvent derivative between flat Fourier modes, without any interpolation through the rest of the high spectrum.

For the other derivative \(2 f_0\dot f\), each cosine term of \(H\) gives the two terms of \(\mathcal Rf_0\) at angular frequencies \(n-1,n+1\) with coefficients \(\sqrt2(1-n/2),\sqrt2(1+n/2)\) in the unnormalized horizontal and angular cosines. The shifted energy denominators are \(\Lambda(k)+n^2\mp2n\). Multiplication by \(2f_0\) and projection to the normalized test thus give
\[
   -\frac{1-n/2}{\Lambda(k)+n^2-2n}
   -\frac{1+n/2}{\Lambda(k)+n^2+2n}
          =-\frac{2\Lambda(k)}{(\Lambda(k)+n^2)^2-4n^2}.
\]
Other angular shifts cannot hit a selected label. This proves (V8). It uses the same angular variation as [GEA](five_genuine_angular.md), but only the first derivative is needed here. No heat coefficients at unobserved times are asserted at the final metric.

Since \(\Lambda(k)\asymp E\) and \(\lambda_{k,n}\asymp E\), the modulus of \(w_{k,n}\) is at least \(c'/E\). Thus the rectangular matrix of derivatives on the \(M\) filter columns still has least singular value at least \(e^{-C_2 R}\). By Cauchy–Binet it has some square \(M\)-row minor of determinant at least \(e^{-C_3 R M}\) in absolute value, since at most \(2^{O(M)}\) minors are possible. Keep just those fixed test functions \(u_b,\ 1\le b\le M\). Define
\[
     \mathcal D_R(A')=
       \det\left[
        \int_{\mathbb T^d} u_b
             \sum_{E,i}d^{(l)}_{E,i} K_{t_{E,i}}^{A'}f_{A'}^2
                                           \,d\mu_{\rm flat}
                            \right]_{1\le b,l\le M}.              \tag{V9}
\]
The first square is taken on the selected even branch at the reference and on the simple full branch at the eventual metric. Its square removes any local choice of sign. The projection used in (V9) has norm bounded independently of \(M\) by Bessel's inequality and uniform equivalence of the volume norms.

For the line of cometrics with last entry \(1+z e^{-R}H\), every matrix entry vanishes at \(z=0\). Its coefficient of \(z\) is \(e^{-R}\) times the corresponding derivative. Multilinearity gives
\[
                           |[z^M]\mathcal D_R|\ge e^{-C_4 RM}.
                                                                  \tag{V10}
\]
There are \(O(R\log R)\) summands in \(H\), of frequencies at most \(C R^{\beta_+/2}\). In particular \(e^{-R}H\) tends to zero in every fixed \(C^j\) norm. The argument paid only \(R M\) in the logarithm for this exponentially small displacement.

## 5. Transfer and singular-value count

We give the order of the analytic continuations. All boundedness and the one-variable transfer estimates used here are proved in [MV transfer](mixed_volume_transfer.md), Section 1. The complex parameters below range over fixed disks. On each disk \(\log|\mathcal D_R|\le C M\log(2+R)\), with the usual interpretation at zeros. There is no dependence on high spectral gap sizes.

First keep the reference horizontal block \(G_R\), last entry \(1+z e^{-R}H\), and work in the even subspace. A disk of parameter radius 16 is permitted by the derivative bounds and uniform isolation of its first positive even mode. From (V10) and Cauchy's estimate the supremum of the determinant on \(|z|\le1\) is at least \(e^{-C_4 RM}\). Transfer to the fixed real interval \([0,1]\). For some real \(z_R\) there the determinant has modulus at least \(e^{-C_5 RM}\).

Next vary \(\eta\) in (V5) with last entry still \(1+z_R e^{-R}H\). Taking \(\eta_*\) sufficiently small at the outset, all \(|\eta|\le16\eta_*\) are in the fixed even analytic neighborhood. Transfer from \(\eta=0\) to a fixed nondegenerate subinterval of \((0,\eta_*]\) immediately below \(\eta_*\), rescaling the variable by \(\eta_*\). For some real \(\eta_R\) there the determinant is at least \(e^{-C_6 RM}\). Take that subinterval small and the original cube of \(G\)'s sufficiently small that every resulting real cometric \(A'_R\) is within one hundredth of the radius of the full simple analytic ball about \(A(G_0,\eta_*,0)\), for all large \(R\). This choice of the cube and interval precedes the energy selection. Its size is independent of \(R\) and all targets. At \(A'_R\) the full first branch is the even one by the fixed cosine splitting and spectral continuity, so (V9) has the same value on the full analytic chart.

Finally take the line \(A+s(A'_R-A)\) with \(A\in\mathcal U\). For \(|s|\le16\) it remains in the full analytic ball by the one-hundredth bounds. At \(s=1\) our determinant is already large. Let \(c_*>0\) be fixed sufficiently small that \(0\le s\le c_*\) remains in the larger real Morse neighborhood for all targets in \(\mathcal U\). Transfer from \(s=1\) to \([0,c_* e^{-H_R}]\). This gives a real \(s_R\) in that interval with
\[
        |\mathcal D_R(A_R)|\ge \exp[-C_7 RM(1+H_R)],
                      \qquad A_R=A+s_R(A'_R-A).
\]
The uniform smooth bounds on all \(A'_R\) give (V2). In particular the final step leaves no symmetry restriction on \(A\) or on the metric used for further perturbations.

For real metrics each column of (V9) is bounded in norm by \(C\sqrt R\) by the heat contraction and the uniform first-mode sup norm. Thus all singular values of the tested matrix are bounded by \(C\sqrt{MR}\). If at least half were below \(e^{-C_8 R(1+H_R)}\) with sufficiently large \(C_8\), their product would contradict the last determinant estimate. At least half therefore have the required lower bound. The tested columns come from an orthonormal coefficient list and a bounded projection, so the same lower bound up to a fixed factor holds for the full map on the given coefficient subspace by the min–max principle. This proves (V3)–(V4). \(\square\)

### Finite algebra check

An independent rational Fourier calculation checked (V8) on 48 modes, with \(d=3,4,5\), \(K=2,7,19,75\), \(\Lambda=16(d-1)K^2+K^2/17\), and the four angular carriers \(8,16,24,32\) superposed. For the positive horizontal frequency, each signed carrier \(h=\pm n\) and signed pure frequency \(j=\pm m\) contributes \((j^2+hj/2)/4\) to the Fourier coefficient of \(\mathcal R\cos(my)\) at \(h+j\). For \(m=2\) every selected coefficient vanished. For \(m=1\) let \(r_u\) denote the resulting coefficients. All 48 identities
\[
       -4\sum_{\epsilon=\pm1}
              \frac{r_{n+\epsilon}}{\Lambda+(n+\epsilon)^2-1}
                       =-\frac{2\Lambda}{(\Lambda+n^2)^2-4n^2}
\]
were exact. The continuation, open-set and singular-value assertions are analytic and independent of this check.
