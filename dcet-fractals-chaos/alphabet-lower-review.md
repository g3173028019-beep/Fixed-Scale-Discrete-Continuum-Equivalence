# Small torus alphabets force extra symbolic structure

Use the all-order comparison on the square \(d\)-torus of period \(2\pi\)
with its complete first band. Take the complex letters
\(z_j=e^{ix_j}\) and their conjugates, or equivalently the orthonormal
real coordinates \(\sqrt2\cos x_j,\sqrt2\sin x_j\). Write \(Y_j=Uz_j\)
and count the distinct tuples \(A=\{Y(x)\}\) on the discrete sites. At
one listed step put \(\rho=e^{-t}\). In the [Gram rule](../dcet2/lead_frame.md)
the reached space is all \(L^2\), since multiplying by letters generates
every Fourier character. In particular \(U^*M_{Y_j}U=M_{z_j}\).

## The alphabet and the radial errors

Let \(\delta_j=|Y_j|^2-1\) and \(r=\dim_{\mathbb R}\operatorname{span}\{\delta_j\}\).
Then
\[
       |A|\ \ge\ D+r,\qquad D=1+2d+2d^2,\qquad 1\le r\le d.
\]
For \(d=4\) this gives at least 42 marks. If exactly 42 occur,
all four radial errors are positive multiples of the same nonzero
function, which takes both signs.

Indeed every real polynomial \(b\) of degree at most two satisfies
\[
       U^* b(Y)=b(z),\qquad P^k b(Y)=U K^k b(z)\quad(k\ge1).
\]
For a product of two letters these identities are compression and
propagated insertion applied to the second letter. The image space
has real dimension \(D\), by counting frequencies of \(\ell^1\)-norm
at most two. Formal real polynomials have dimension \(D+d\), and the
\(d\) independent circle equations exhaust the kernel of restriction.
Consequently discrete quadratic evaluations have dimension exactly
\(D+r\).

The positive operators
\[
 U^*M_{\delta_j}U
   =(M_{Y_j}U-UM_{z_j})^*(M_{Y_j}U-UM_{z_j})
\]
are all nonzero. Equality to zero would imply
\(Y_j(x) w_x=z_j w_x\), up to conjugating both multipliers, for the
bounded evaluation row \(w_x=U^*(\mathbf1_x/\pi_x)\). This is impossible
because \(w_x\) has integral one and every level of \(z_j\) has measure
zero. Thus no nontrivial nonnegative combination of the radial errors
vanishes. This gives the sign assertion when \(r=1\), since also
\(P\delta_j=0\) and \(\pi\delta_j=0\).

## Saturating the rank bound

If \(|A|=D+r\), each indicator \(\mathbf1_a=\mathbf1_{\{Y=a\}}\) is a
quadratic evaluation. Write \(q_a=U^*\mathbf1_a\) and
\(\pi_a=\pi(Y=a)>0\). For positive integers \(k\),
\[
 (P^k\mathbf1_a)(x)=\pi_a+
   \rho^k b_{a,1}(x)+\rho^{2k} b_{a,2}(x)+\rho^{4k}b_{a,4}(x),
 \qquad b_{a,e}=U\Pi_e q_a.
\]
Here \(\Pi_e\) projects to energy \(e\). The coefficients are bounded
uniformly in sites by inverting the three equations at \(k=1,2,3\)
with distinct nonzero bases \(\rho,\rho^2,\rho^4\). Hence for some
finite \(k_0\), every mark has positive probability from every site
at every lag \(k\ge k_0\). For each such fixed lag the support of the
subsampled stationary record is the full shift on \(D+r\) symbols.
Concatenating positive-probability transitions proves this for finite
words, then closure gives all infinite records. This says nothing about
independence of those symbols.

## Origin and one common shell

Suppose now the marks consist of the origin and a finite shell
\(|Y_j|=R>1\) for every \(j\). The following conclusions do not require
saturation. Write \(p=R^{-2}\) and \(b=2d\). The shell indicators are
iid Bernoulli with parameter \(p\), since \(P|Y_j|^2=1\) at every
site. Given a shell successor from a site of mark \(x\), the conditional
mark mean is \(\rho x/p\).

By [affine spanning](branching.md), every site has at least \(b\)
linearly spanning shell successors, counted by distinct marks. An origin
site has at least \(b+1\), since their positive weighted mean is zero.
At a shell site the mean has strictly smaller norm than the common
shell radius, so \(\rho<p\). Counting paths by their first different
marks with the two-type lower branching matrix
\[
     \begin{pmatrix}1&b+1\\1&b\end{pmatrix}
\]
gives \(h_{\rm top}\ge\log((b+1+\sqrt{(b+1)^2+4})/2)\). Indeed the
two minimal word counts beginning from a site of each type dominate
successive powers of this matrix applied to the all-ones vector.
If a shell row has only \(b\) shell successors they form a basis, so
the linear form taking value one on that basis takes value \(p/\rho>1\)
on \(x\). Thus every row admitting its own mark has at least \(b+1\)
shell successors. In particular holding at every site gives
\(h_{\rm top}\ge\log(b+2)\), or \(\log 10\) in dimension four.
Positive semidefiniteness implies holding by the two-by-two principal
minors in symmetric coordinates. For fixed finite alphabet the same
entropy bound holds outside finitely many possible values of \(\rho\),
by the displayed basis test.

The stationary mark entropy rate also satisfies
\[
 h(Y)\ge H_{\rm bin}(p)+p\left[(1-p)\log2+
                      p H_{\rm bin}\big((1+\rho/p)/2\big)\right].
\]
Condition further on the preceding hidden site. If a law on the shell
has an atom of mass \(u\), its mean norm divided by the common radius
is at least \(2u-1\) by the triangle inequality. Thus each conditional
shell atom has mass at most \(1/2\) at the origin, and at most
\((1+\rho/p)/2\) elsewhere. For an atom cap \(c\ge1/2\) the least
entropy is \(H_{\rm bin}(c)\), by concentrating mass on two atoms.
The entropy chain rule and the stationary shell probability \(p\)
give the claim.
