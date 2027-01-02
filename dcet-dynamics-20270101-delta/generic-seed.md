# A deterministic rough inverse for nonlinear expanding circles

A single nonsmooth discounted sum can determine an intrinsic coordinate, a primitive step, and the entire ambiguity in all competing steps. This needs no genericity of the seed, analyticity, probability law, or assumption that a competing map is expanding. One genuine ambiguity remains even among nonlinear maps using exactly the same smooth seed. An example below has different fixed-point multipliers for the two primitive sources.

## G1. Statement

Let \(T\) be a \(C^1\) circle covering of absolute degree \(b\ge2\) with \(|T'|\ge\Lambda>1\) in a smooth length coordinate, and \(f\) any real \(C^1\) function. Take
\[
 W(x)=\sum_{n\ge0}\lambda^n f(T^n x),\qquad
                   \Lambda^{-1}<\lambda<1.
\]
Assume only that \(W\notin C^1\). Below we give an exact spectral criterion for this and a direct way to ensure it. The data are the function modulo addition of \(C^1\) functions on the smooth circle. No \(T,f,\lambda\), fixed point, degree or length calibration is supplied.

**Theorem G.** Form the residual test
\[
 \mathscr E(W)=
 \{(\mu,S):0<\mu\le1,\ S\in C^1(\mathbb T,\mathbb T),\
                            W-\mu W\circ S\in C^1\}.
\]
Then the following hold.

1. The fine variation of \(W\) recovers the critical order \(p=\log b/|\log\lambda|>1\) and a circle coordinate \(h\) up to translation and orientation. In that coordinate \(T\) is affine, of slope \(\deg T\).
2. Every accepted \(S\) is a covering with nonvanishing derivative. In the same coordinate it is affine with integer slope \(q\ne0\), and \(\mu=|q|^{-1/p}\). Every \(|q|>1\) is multiplicatively dependent with \(b\).
3. There is a smallest accepted absolute degree \(b_*>1\). Choose **any** accepted map \(B\) of this degree. The maps at \(\mu=1\) form a group \(\mathcal G\) of smoothness class \(C^1\), consisting of rotations and possibly reflections in the recovered coordinate. The entire answer is
\[
 \boxed{\displaystyle
 \mathscr E(W)=\{(b_*^{-m/p},D\circ B^m):
                        m=0,1,\ldots,\ D\in\mathcal G\}.}         \tag{G1}
\]
In particular \(b=b_*^m\) for some positive integer \(m\). If \(b\) is not a proper integer power, the actual step is primitive. If the seed is \(C^r\) and \(T\) is \(C^r\) with integer \(r\ge1\), the same classification holds with \(C^r\) throughout the test and its ambiguity group, using the minimum for that test.

All these conclusions transport under changes of the given smooth coordinate of the tested class. The group and minimum are intrinsic. The theorem does not declare the primitive *representative* unique. Its infinitely many finite-lift symmetries are unavoidable. Section G5 identifies any additional symmetries exactly.

## G2. A coordinate obtained by variation

Choose a fixed point of \(T\) for the proof. With that point as origin there is an increasing conjugacy \(h\) to \(x\mapsto(\deg T)x\) modulo one. Indeed match the cyclically ordered inverse grids of the origin to their equally spaced grids at every depth. Nesting and the degree rule make the matching consistent and equivariant, and the mesh on the source is \(O(\Lambda^{-n})\). More precisely each depth-\(n\) interval maps by \(T^n\) onto a full turn and has length at most \(\Lambda^{-n}\) in normalized units. Thus \(h^{-1}\) is Hölder of order \(\gamma=\log\Lambda/\log b\), by covering arbitrary intervals by at most two comparable grid cells.

Pass to \(T^2\) if \(T\) reverses orientation, so the positive multiplication factor is \(l=b\) or \(b^2\) and the discount \(\rho=\lambda\) or \(\lambda^2\). The seed becomes \(f\) or \(f+\lambda f\circ T\). Write \(F=W\circ h^{-1}\), \(g\) for this seed in the same coordinate and
\[
 F(x)=g(x)+\rho F(lx),\qquad
 \alpha=-\log\rho/\log l=1/p<\gamma.
\]
We use \(C^\gamma\) for Hölder regularity here, including Lipschitz at \(\gamma=1\). The geometric series split at \(l^n|x-y|\asymp1\) gives \(F\in C^\alpha\).

If \(F\in C^\gamma\), the original \(W\) is \(C^1\). More generally, whenever \(R-\rho R\circ T_0\in C^r\) with \(T_0=T\) or \(T^2\) as selected above and \(R\circ h^{-1}\in C^\gamma\), then \(R\in C^r\) provided \(T_0\in C^r\). In fact for two nearby points take any common nested inverse branches \(x_{-j},y_{-j}\) of \(T_0^j\). The scaled terminal difference is \(O(\rho^{-n} l^{-n\gamma})\to0\), giving
\[
 R(x)-R(y)=-\sum_{j\ge1}\rho^{-j}
               \big[r_0(x_{-j})-r_0(y_{-j})\big],
       \qquad r_0=R-\rho R\circ T_0 .
\]
All derivatives of a branch through order \(r\) are \(O(l^{-j\gamma})\). The first bound is inverse contraction. Higher ones follow inductively by composing one further inverse step: the top derivative propagates by \(l^{-\gamma}\) and the remaining products cost \(O(l^{-2j\gamma})\). The series thus differentiates through order \(r\).

For a continuous real function on an arc \(I\) let
\[
 {\cal V}_s(W,I)=\lim_{\delta\downarrow0}
       \sup_{\mathcal P:\ \mathrm{mesh}\le\delta}
                        \sum_{[x,y]\in\mathcal P}|W(y)-W(x)|^s
\]
using all finite interval partitions. This is invariant under monotone reparametrization, including under \(h\). It is additive across a fixed cut when finite, since inserting the cut changes at most one shrinking increment and its two replacements. At \(s=p\) adding a \(C^\gamma\) function to \(F\) has no effect, by the triangle inequality on partition vectors and \(\gamma p>1\). In the original coordinate any \(C^1\) addition likewise has zero fine \(p\)-variation.

For \(F\), the variation at \(p\) is bounded by a constant times interval length by the Hölder estimate. It is strictly positive on a turn. Indeed \(F\notin C^\gamma\), so choose two points \(x,y\) in a lifted interval of length at most one with
\[
             |F(y)-F(x)|>2 C |y-x|^\gamma ,
 \qquad C=[g]_\gamma\sum_{j\ge1}(\rho l^\gamma)^{-j}.
\]
On each of the \(l^n\) inverse copies of this interval the corresponding increment is at least \(\rho^n |F(y)-F(x)|/2\), by iterating the equation. Use a cut avoiding a wrap for these copies, or discard the one crossing a fixed cut. Keep these increments and subdivide the gaps. The lower bound persists at every depth since \(l\rho^p=1\).

The equation for \(F\) now gives the same variation \(l^{-n}\) times the full-turn variation on every \(l\)-adic cell of depth \(n\). Additivity and the interval length bound therefore give
\[
               {\cal V}_p(W,I)=C_W |h(I)|,\qquad 0<C_W<\infty.   \tag{G2}
\]
All larger orders have zero fine variation, and all smaller positive orders give infinity, by uniform decay of the largest increment. This recovers \(p\) and the coordinate from any choice of origin and orientation. In particular the normalized measure is the pullback of uniform measure under the expanding linear model. For comparison [Schied and Zhang](https://arxiv.org/abs/1909.05239) study linear variation in classical fractal families along prescribed refining partitions. Here taking all fine partitions removes the need for a supplied grid.


## G3. A frequency constraint on one open interval

Use Fourier coefficients with exponent \(-2\pi i kx\). For \(k\in\mathbb Z\setminus\{0\}\) with \(l\nmid k\), set
\[
 d_k=\lim_{n\to\infty}\rho^{-n}\widehat F(l^n k)
                  =\sum_{j\ge0}\rho^{-j}\widehat g(l^j k).
\]
These converge absolutely and \(|d_k|\le C |k|^{-\gamma}\) by translating a Hölder function by half a wavelength. Call such integers \(k\) primitive here only in the sense \(l\nmid k\).

There is a \(C^\gamma\) function \(g_*\) with Fourier coefficients \(d_k\) at these primitive frequencies and zero elsewhere, such that
\[
        F=F_{\rm reg}+\sum_{j\ge0}\rho^j g_*(l^j x),
                      \qquad F_{\rm reg}\in C^\gamma .          \tag{G3}
\]
To see this let \(U_l w(x)=w(lx)\) and \(L_l w(x)=l^{-1}\sum_{j=0}^{l-1}w((x+j)/l)\). Then \(L_l\) contracts the Hölder seminorm by \(l^{-\gamma}\) while preserving the integral. The mean-zero series
\[
               H=\sum_{j\ge0}\rho^{-j} L_l^j(g-\textstyle\int g)
\]
therefore converges in \(C^\gamma\). Take \(g_*=(I-U_l L_l)H\) and \(F_{\rm reg}=\int F-\sum_{j\ge1}\rho^{-j}L_l^j(g-\int g)\). The claimed identity follows coefficientwise. In particular some \(d_k\ne0\), for otherwise \(W\in C^1\) by G2. Conversely if \(W\) is \(C^1\) then \(F\in C^\gamma\) and all \(d_k\) vanish. This proves the promised exact dichotomy without excluding any seeds.

Suppose on even one nonempty open interval
\[
                   F(x)-\mu F(vx+c)\in C^\gamma_{\rm loc},
                   \qquad |v|=\mu^{-1/\alpha},\quad0<\mu\le1 .    \tag{G4}
\]
We show \(v\) is an integer, multiplicatively dependent in absolute value with \(l\) if \(|v|>1\), and \(c\) is rational.

For \(t,u\in\mathbb R\), a fixed base point \(x\) in the interval and any sequence \(n\to\infty\), pass to a subsequence such that for every \(j\in\mathbb Z\)
\[
                 l^{n+j}x\to z_j,\qquad
                 l^{n+j}(vx+c)\to w_j\pmod1 .
\]
Here negative powers are omitted until the indices are nonnegative. Subtract at \(x+l^{-n}t,x+l^{-n}(t+u)\) in (G4) and divide by \(\rho^n\). By (G3) the limiting identity, valid for all real \(t,u\), is
\[
 \sum_{j\in\mathbb Z}\rho^j
 [g_*(z_j+l^j(t+u))-g_*(z_j+l^j t)]
 =
 \mu\sum_{j\in\mathbb Z}\rho^j
 [g_*(w_j+v l^j(t+u))-g_*(w_j+v l^j t)] .                       \tag{G5}
\]
For fixed \(u\) these series converge uniformly in \(t\), by geometric decay at positive indices and the bound \(C_u(\rho l^\gamma)^j\) at negative ones. The original residual and regular part vanish under the scaling.

Take the mean against \(e^{-2\pi i \xi t}\) on \([-R,R]\) and let \(R\to\infty\), choosing \(u\) so \(e^{2\pi i \xi u}\ne1\). Each single periodic term has the usual Fourier mean by integration over periods. Uniform convergence permits passage termwise. For \(\xi\ne0\), the left side is nonzero precisely at
\[
          \mathcal A=\{l^j k:j\in\mathbb Z,\ l\nmid k,\ d_k\ne0\}.
\]
The representation at each such frequency is unique since the primitive indices exclude multiples of \(l\). The right side has support \(v\mathcal A\). Thus \(v\mathcal A=\mathcal A\), and comparison of moduli, canceling the factor depending on \(u\), gives
\[
     B(v\xi)=B(\xi),\qquad B(l^j k)=|k|^\alpha |d_k| .
\]
Indeed \(\mu |v|^\alpha=1\). The primitive indices at any fixed positive value of \(B\) form a finite set by \(\gamma>\alpha\). Following the sequence \(v^n k\) therefore repeats a primitive index. It follows that \(v^m=l^a\) for some \(m>0\) and integer \(a\ge0\). Also \(v\) is rational, by being a ratio of two elements of \(\mathcal A\). Hence it is an integer.

Finally fix any primitive \(k\) with \(d_k\ne0\) and write \(vk=l^h k'\) with \(h\ge0\), \(l\nmid k'\). At frequency \(vk\) compare phases in (G5). Since \(z_h=l^h z_0\) modulo one, this yields
\[
       \lim_{n\to\infty} e^{2\pi i k l^n c}
                       =\frac{\rho^h d_{k'}}{\mu d_k}.           \tag{G6}
\]
Every subsequence admits the same conclusion after extraction, so the full sequence converges. A convergent forward orbit of multiplication by \(l\) must land exactly on a fixed point, because near a fixed point small distances expand by \(l\). Thus \((l-1)k l^n c\in\mathbb Z\) eventually and \(c\) is rational. This local argument does not assume global affine coordinates for the rival.


## G4. Why singular competitors cannot pass

Take any pair in the residual test. A constant competitor would make \(W\) smooth to the tested order. Thus \(S'\ne0\) on some open interval. On any component of this open set its action is locally monotone. By (G2), for every sufficiently small subarc there,
\[
                         |h(I)|=\mu^p|h(SI)|.
\]
This follows from invariance of fine variation under the monotone change of parameter and the negligible residual. Therefore \(hSh^{-1}\) on this component is the restriction of an affine map \(x\mapsto vx+c\) of slope of absolute value \(\mu^{-p}\). Since the residual becomes locally \(C^\gamma\) in these coordinates, G3 makes \(v\) integral and \(c\) rational.

Define \(P=h^{-1}(v h+c)\) globally as a circle map. There are integers \(N\ge0,L\ge1\) with \(l^N(l^L-1)c\in\mathbb Z\). Thus
\[
                 T_0^{N+L}P=T_0^N P T_0^L .
\]
On the chosen component \(P=S\) is \(C^r\) with nonzero derivative. The identity transports this property to its \(T_0^L\)-image: locally invert \(T_0^L\) on the component and lift through the local sheets of \(T_0^N\) at the actual continuous values of \(P\). Iterating, \(P\) has the same regularity everywhere, since expansion of the linear model makes \(T_0^L\) topologically exact. At any boundary point of the component the derivative of \(S\) must equal the nonzero derivative of \(P\) by continuity. The component is thus closed, proving \(S=P\) globally.

At \(\mu=1\) this gives a diffeomorphism. The residual identities are preserved under composition, multiplying the two discounts, and at \(\mu=1\) also under inversion. This proves the group assertion. If \(D_1,D_2>1\) are two accepted absolute degrees then both are positive powers of a common integer, by unique prime factorization and G3. In particular if \(D_1\ge D_2\), the corresponding signed slopes divide with integer quotient. In the intrinsic coordinate the corresponding maps satisfy \(S_1=P S_2\) for an affine-coordinate map \(P\) of that quotient slope. It is \(C^r\) via local inverse sheets of \(S_2\). Moreover
\[
        (W-(\mu_1/\mu_2) W\circ P)\circ S_2
\]
is \(C^r\) by subtracting the residuals and dividing by \(\mu_2\). Surjectivity and local inverse sheets give the same regularity before pullback. Thus the quotient is accepted. Repeated division by the smallest nontrivial degree gives (G1). This also shows that changing the selected primitive representative changes nothing in the classification.

## G5. Exactly which symmetries remain

Use the recovered coordinate with a fixed point of the original source chosen as zero for these formulas. Let \(g_0\) be the gcd of all primitive frequencies \(k\) with \(d_k\ne0\). The accepted rotations in \(\mathcal G\) are exactly
\[
      x\mapsto h^{-1}(h(x)+c),\qquad
         g_0 l^N c\in\mathbb Z\text{ for some }N\ge0,             \tag{G7}
\]
subject only to being \(C^r\) diffeomorphisms in the original smooth structure. The accepted reflections \(x\mapsto h^{-1}(-h(x)+c)\) are exactly those \(C^r\) diffeomorphisms for which
\[
       e^{2\pi i k l^n c}=d_{-k}/d_k
       \quad\text{for every primitive }k\text{ with }d_k\ne0
                   \text{ and all sufficiently large }n .      \tag{G8}
\]
For necessity apply (G6). In the rotation case the limiting phases are one, reached eventually. A finite subcollection of the indices already has gcd \(g_0\). In the reflection case rationality of \(c\) makes the onset of the periodic phase uniform in all indices.

For sufficiency write \(D\) for the proposed symmetry and \(R=W-W\circ D\). In (G3) the high layers of the two lacunary sums agree term by term as functions by Fourier uniqueness, by (G7) or (G8). Hence \(R\circ h^{-1}\in C^\gamma\). Rationality of \(c\) gives \(T_0^{N+L}D=T_0^N D T_0^L\) as above. Consequently \(R-\rho^L R\circ T_0^L\) is \(C^r\). Indeed use finite cancellation through \(L\) on both summands of \(R\); the additional difference \(W\circ T_0^L D-W\circ D T_0^L\) also cancels after \(N\) more steps. Apply the inverse-branch regularity argument of G2 to \(T_0^L,\rho^L\) to get \(R\in C^r\).

In particular every \(c\) with \(l^N c\in\mathbb Z\) gives an actual symmetry, automatically of the ambient regularity because it lifts the identity through \(T_0^N\). If \(g_0=1\) and some phase \(d_{-k}/d_k\) is not an \((l-1)\)-st root of unity, these finite-lift translations exhaust the group. No orientation ambiguity then remains in the observed direction.

## G6. Four distinctions

**A completely explicit seed.** For \(T(x)=2x\) and \(f(x)=\cos(2\pi x+\phi)\), \(\phi\notin\pi\mathbb Z\), the only nonzero primitive frequencies are \(1,-1\). They give \(g_0=1\) and the nontrivial phase \(e^{-2i\phi}\) at 1. Thus at every discount \(1/2<\lambda<1\) the only competitors are the positive powers shifted by dyadic rotations. No choice of coefficient outside an unspecified null set is involved.

**A hidden primitive root.** For the same \(f\), take the degree-four map, seed \(f(x)+t f(2x)\) and discount \(t^2\), \(1/2<t<1\). Splitting into even and odd iterates shows that this scalar is exactly the degree-two scalar at \(t\). The data detect the smaller primitive degree. Identifying which iterate was called one step requires additional information in this example.

**Different nonlinear smooth dynamics with identical seed and entire response.** Let \(0<\epsilon<1\) and
\[
 T x=3x+\epsilon\sin(4\pi x)/(4\pi)\pmod1,\qquad
 Sx=Tx+1/2\pmod1,\qquad f(x)=\cos(4\pi x).
\]
The half-turn commutes with \(T\) and preserves \(f\), so the individual seed values along both orbits agree at every time. Both maps therefore give exactly the same scalar at **every** discount. For \((3-\epsilon)^{-1}<\lambda<1\) it is genuinely rough. At zero each term is maximal, and for a fixed nearby \(y\ne0\) with \(f(y)<1\) the inverse iterates \(x_n\) along the branch fixing zero satisfy
\[
 |x_n|\le (3-\epsilon)^{-n}|y|,\qquad
 W(0)-W(x_n)\ge\lambda^n(1-f(y)).
\]
Differentiability at zero is impossible. Both maps are primitive by their prime degree. The fixed points of \(T\) are \(0,1/2\) with derivative \(3+\epsilon\), and those of \(S\) are \(1/4,3/4\) with derivative \(3-\epsilon\), as follows also from strict increase of each lift minus the identity. Thus they are not \(C^1\)-diffeomorphically conjugate. The half-turn is never killed by a power of three. This is a real extra symmetry beyond the finite lifts.

**Failure even of topological identification.** In the same example replace \(S\) by \(-T\). Reflection commutes with \(T\) and preserves this same seed. Again all responses agree. The degrees \(3\) and \(-3\) preclude topological conjugacy. The symmetry condition in G5 therefore has actual force for recovering direction.


## G7. When the competitor only has to be continuous

Every **continuous local homeomorphism** \(S\) satisfying the \(C^r\) residual test is automatically a \(C^r\) diffeomorphism locally. More strongly, the same automatic regularity applies to **every continuous self-map** if for some primitive \(k\) with \(d_k\ne0\) the phase \(d_{-k}/d_k\) is not an \((l-1)\)-st root of unity. A folding obstruction is real when this phase test fails.

Here and below \(T,f\) have class \(C^r\). For a local homeomorphism the fine-variation argument immediately gives one affine slope globally in the recovered coordinate. Thus (G6) supplies its integrality and rational intercept. We first explain the automatic smoothness step, valid whenever the recovered map is affine with these properties.

As in G4 there is an identity \(T_0^{N+L} S=T_0^N S T_0^L\). In fact
\[
                     S T_0^L=D T_0^L S
\]
for a finite-lift rotation \(D\), since the intercept difference is \((1-l^L)c\). This \(D\) is automatically \(C^r\). Put \(f_j=W-\rho^j W\circ T_0^j\), including \(f_0=0\). Subtract \(\rho^L\) times the residual at \(T_0^Lx\) from the residual at \(x\). The result implies that
\[
          W\circ S-\rho^L W\circ S T_0^L
          =\big(f_{N+L}-\rho^L f_N\circ D T_0^L\big)\circ S
\]
is \(C^r\). The function in parentheses is \(C^r\) and nonconstant. If constant, the bounded solution \(W\circ S\) of this discounted difference equation would itself be constant, contradicting surjectivity. Invert that function locally on an interval where its derivative is nonzero. This gives \(C^r\) regularity of \(S\) on a nonempty open set. Being a topological local homeomorphism, it has nonzero derivative somewhere on this set. The propagation in G4 now gives the global conclusion.

For an arbitrary continuous \(S\) write \(A=hSh^{-1}\) and use local real lifts. Then \(A\) is Lipschitz with constant \(\mu^{-p}\). Indeed on a sufficiently small closed interval \(I\) its image is an interval \(J\), and
\[
      C_W |J|={\cal V}_p(F,J)\le{\cal V}_p(F\circ A,I)
                          =\mu^{-p} C_W |I|.
\]
For the middle inequality traverse the successive values of an arbitrary fine partition of \(J\) along the path between a minimum and a maximum, in either time direction. For a desired input mesh \(\delta\), subdivide any lifted intervals longer than \(\delta\). There are at most \(|I|/\delta\) of those, so at fixed \(\delta\) the total cost lost tends to zero as the target mesh tends to zero by continuity. Complete the rest of the input partition and then decrease \(\delta\).

At each differentiability point \(x\) of \(A\), replace \(A\) in the derivation of (G5) by its tangent line of slope \(v=A'(x)\) through \(A(x)\). The substitution costs \(o(\rho^n)\) for fixed \(t,u\) by the \(\alpha\)-Hölder bound for \(F\). A zero derivative would force the left side of (G5) to vanish identically, impossible. For nonzero \(v\), the same Fourier argument gives \(v\mathcal A=\mathcal A\) and
\[
                    B(v\xi)=\mu |v|^\alpha B(\xi).
\]
The spectrum is nonempty and \(B\) is bounded. Iterating in both directions forces \(\mu |v|^\alpha=1\). Thus every such tangent obeys all conclusions of G3, including (G6) with \(c=A(x)-vx\).

If both signs of the slope occur, write \(v_0=\mu^{-p}\). Fix any primitive \(k\) on the support and put \(v_0 k=l^h k'\). Apply (G6) at the positive slope to \(k\), and at the negative slope to \(-k\). The right sides have the *same numerator* and denominators \(\mu d_k,\mu d_{-k}\). Each is an \((l-1)\)-st root of unity, so their quotient gives the excluded phase. Under the stated phase test the slope is therefore constant almost everywhere. Absolute continuity makes \(A\) globally affine on the universal cover, proving the assertion.

In the opposite direction let \(T(x)=2x\) and \(f(x)=\cos(2\pi x)\). Then \(W\) is even. The continuous map which equals \(2x\bmod1\) when the fractional part of \(2x\) is at most \(1/2\), and \(-2x\bmod1\) otherwise, folds the circle and has \(W\circ S=W\circ T\). It passes the smooth residual test even though the competitor has corners. Here all nonzero phases in G8 equal one.

## G8. Pressure without choosing a primitive map

There is a second inverse independent of the symmetry classification. Let \(m_W\) be the probability measure obtained by normalizing (G2). For each \(N\) partition the circle into \(N\) consecutive arcs \(J_{N,i}\) of **equal \(m_W\)-mass**, with arbitrary starting point. Here \(|J|\) denotes ordinary smooth length. Then for every real \(s\)
\[
 \boxed{\displaystyle
     \lim_{N\to\infty}\frac{\log\sum_{i=1}^N |J_{N,i}|^s}{\log N}
           =\frac{P_T(-s\log|T'|)}{\log b}.}                    \tag{G9}
\]
Consequently the normalized pressure curve is intrinsic even without knowing the actual degree or the source map. A known degree restores the full pressure curve. The finest inverse uses *one* fixed scalar at one discount. The indicated limits refine partitions of its domain and do not change that discount.

Here is a direct argument valid at \(C^1\). Let \(I_{n,j}\) be the inverse grid arcs of depth \(n\) for \(T\) based at the fixed point. For \(x,y\) in one arc,
\[
 \left|\log |(T^n)'(x)|-\log |(T^n)'(y)|\right|
 \le\sum_{j=1}^n\omega(\Lambda^{-j})=o(n),
\]
with \(\omega\) the modulus of \(\log|T'|\). By the mean-value theorem each length therefore equals \(|(T^n)'(x)|^{-1}e^{o(n)}\) uniformly. Adjacent arc lengths have ratio \(e^{o(n)}\) in both directions by using the common endpoint.

To identify pressure by separated sets, the \(b^n\) depth-\(n\) inverse images of any point other than the chosen origin have one representative in each arc. They are separated in length-\(n\) Bowen distance by the uniform distance between distinct preimages of a common point, using their first meeting time. In reverse, any fixed-resolution separated set has at most a constant number of points per arc, since the terminal lifted image lies in one turn and all previous lifts contract. The partition sums \(\sum_j|I_{n,j}|^s\) thus have logarithmic rate \(P_T(-s\log|T'|)\), with either sign of \(s\).

Choose \(n\) so \(b^n\le N<b^{n+1}\). In the \(h\)-coordinate every \(J_{N,i}\) meets the interiors of at most two depth-\(n\) arcs and contains a complete depth-\((n+2)\) arc. Conversely every depth-\(n\) arc meets at most \(b+2\) such equal-mass intervals. Each depth-\((n+2)\) child length is \(e^{o(n)}\) times its ancestor length by the same distortion estimate and bounded extra iterates. Therefore whenever a depth-\(n\) arc and \(J_{N,i}\) overlap in their interiors, their lengths differ by a factor \(e^{o(n)}\), using also the adjacent comparison. Summing with bounded multiplicities proves (G9). Replacing the smooth length by any bi-Lipschitz equivalent length changes no exponent.

One can even read the coordinate up to bounded distortion from oscillation: uniformly on arcs,
\[
                    \operatorname{osc}_I W\asymp m_W(I)^\alpha .
\]
The upper estimate is Hölder regularity in the recovered coordinate. In G2 choose the witnessing pair in a single fixed grid turn (if necessary, split at the endpoint, using the triangle inequality). Each inverse cell contains the corresponding lower increment. Every arc contains such a cell of comparable \(m_W\)-mass. This gives the lower estimate. Formula (G9) and the scalar classification use order and a smooth structure, without access to repeated temporal observations or the seed.


## G9. The infinite choice of lifts leaves a finite smooth ambiguity

For any fixed accepted absolute degree \(D>1\), there are at most \(2g_0\) smooth-conjugacy classes at the tested regularity. In fact, write two accepted maps in the recovered coordinate as
\[
                        y\mapsto q y+c,\qquad y\mapsto q' y+c'.
\]
They are conjugate by a \(C^r\) diffeomorphism precisely when \(q=q'\) and among the finitely many choices
\[
             \epsilon\in\{-1,1\},\qquad
                 (1-q)t=c'-\epsilon c\pmod1
\]
at least one \(h^{-1}(\epsilon h+t)\) is a \(C^r\) diffeomorphism. Indeed even a homeomorphic conjugacy must be such an isometry in the recovered coordinate. Degree forces \(q=q'\). Write a lifted conjugacy there as \(\epsilon y+\psi(y)\), with \(\psi\) bounded and periodic. The conjugacy equation gives \(\psi(qy+c)=q\psi(y)+\text{constant}\). Boundedness under forward iteration makes \(\psi\) constant because \(|q|>1\).

For a common signed slope the offset differences are in the rotation subgroup (G7), by the division proof of G4. Modulo the subgroup \(H_l=\{c:l^N c=0\bmod1\text{ for some }N\}\) there are at most \(g_0\) possibilities. Indeed every offset difference has denominator dividing \(g_0 l^N\), so the nested cyclic groups modulo \(H_l\) each have order at most \(g_0\). When \(c'-c\in H_l\), the equation \((1-q)t=c'-c\) has a solution in \(H_l\) by the finite geometric sum, since a power of \(q\) equals a positive power of \(l\). This is always a smooth conjugacy at the tested regularity by the lifting observation in G5. Counting both signs proves the bound. In particular if \(g_0=1\) and the phase exclusion holds, the primitive step is unique **up to smooth conjugacy**.
