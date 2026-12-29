# How fast local ranks must grow to permit a nonatomic gapped law

This note examines the concentration bound [R7](universal_struct.md) independently of smooth heat. It gives a sharp exponential rate for the lemma on nonatomic reversible laws, including a version with a nonconstant complete finite band. These examples test that implication. They are not assertions of smooth realizability or of uniqueness of an uncolored extension.

## 1. A capacity bound

Let \(P\) be a reversible stochastic operator on a probability law \(\mu\) with spectrum off constants in \([l,r]\), \(-1\le l<r<1\). For the support sizes \(N_k(x)\) of the cumulative transition laws through \(k\) steps set
\[
             z=\frac{2-l-r}{r-l},\qquad
             B(z)=\big(z+\sqrt{z^2-1}\big)^2 .
\]
When \(\mu\) has no atoms, [R7](universal_struct.md) gives
\[
           \int N_k(x)^{-1}d\mu(x)\le T_k(z)^{-2}
                                \le 4 B(z)^{-k}.
\]
Consequently for every \(b<B(z)\) with \(b>1\),
\[
            \mu\{x:N_k(x)\le b^k\}\le4(b/B(z))^k .
\]
Summation and then countably many \(b\uparrow B(z)\) give
\[
             \liminf_{k\to\infty} N_k(x)^{1/k}\ \ge\ B(z)
                          \qquad\text{for }\mu\text{-almost all }x.  \tag{T1}
\]
Only the upper spectral gap and absence of atoms enter the proof of the exponential conclusion. Choosing the true lower endpoint can improve the rate.

There is a useful finite-band refinement. Suppose that a finite-dimensional subspace \(V\) contains the constants, has orthonormal basis \(g_0=1,\ldots,g_m\) with multipliers \(b_0=1,b_1,\ldots,b_m\), \(b_i<1\) for \(i>0\), and that the spectrum on \(V^\perp\) is in \([l,r]\). In (T1) one may use **that interval on the complement**. For \(k\ge m\), multiply the normalized Chebyshev polynomial of degree \(k-m\) from R7 by
\[
                      \prod_{i=1}^m \frac{t-b_i}{1-b_i}.
\]
The product is bounded on \([l,r]\) by a fixed number \(C\). The resulting polynomial still fixes one, vanishes on the other band eigenvalues, uses degree at most \(k\), and has norm at most \(C/T_{k-m}(z)\) on the complement. The partition proof and the summation above apply with a constant factor independent of \(k\). This refinement also gives an atom criterion at any single radius where the reciprocal support-size integral beats \(C^2/T_{k-m}(z)^2\).

## 2. Sharpness at the exponential scale

Fix an even integer \(d\ge4\). Let \(\mathbb F\) be the free group on \(d/2\) generators, with symmetric generating set \(S\) of size \(d\). Its Cayley graph is the regular \(d\)-valent tree, by reduced words. Use the product probability \(\nu\) on
\[
                       X=[-1,1]^{\mathbb F}
\]
with independent uniform coordinates, and the shift action of \(\mathbb F\). Take the simple walk operator \(P_0 f(x)=d^{-1}\sum_{s\in S} f(sx)\). It preserves \(\nu\) and is reversible. The action is free almost surely because every nonidentity group element would force equality of two different continuous independent coordinates. Thus
\[
             N_k(x)=1+d\,\frac{(d-1)^k-1}{d-2}
                                \qquad\text{almost surely}.
\]

We verify the needed spectral bound directly. Choose a countable orthonormal basis of the one-coordinate space with first function one. Products with finitely many nonconstant factors form an orthonormal basis on \(X\) by cylinder density. Each nonconstant product has a free translation orbit. A nonidentity element preserving the finite nonempty set of nonconstant coordinates would have a positive power fixing one coordinate by translation, impossible since the free group has no torsion. Thus the mean-zero space splits into copies of the regular representation.

On the tree the normalized adjacency has norm
\[
                              \rho=\frac{2\sqrt{d-1}}d .
\]
For the upper bound orient toward an infinite end, so every vertex has one parent and \(d-1\) children. The pullback of values from parents to children has norm \(\sqrt{d-1}\) in counting coordinates. Its sum with the adjoint is adjacency. For the matching lower bound take the value \((d-1)^{-j/2}\) at distance \(j\le R\) from a chosen vertex and zero farther out. Each nonzero shell after the first contributes the same squared mass \(d/(d-1)\). Each consecutive pair of shells up to the cutoff contributes \(2d/\sqrt{d-1}\) to the adjacency form. Dividing and increasing \(R\) gives \(2\sqrt{d-1}\) for adjacency. Alternating signs on the shells gives its negative. Thus \([l,r]=[-\rho,\rho]\) works on the complement of constants and is optimal at both endpoints. In this interval \(z=1/\rho\), and
\[
                              B(1/\rho)=d-1 .
\]
This is exactly the growth rate in (T1).

## 3. Sharpness with a nonconstant complete observed band

To ensure that the observed tree algebra itself detects the nonatomic law, add a three-valued coordinate. Choose \(\rho<b<1\) and \(1<A<1/\sqrt b\). Give the three points the values \(g=-A,0,A\) with probabilities \(1/(2A^2),\,1-A^{-2},\,1/(2A^2)\), denoted by \(\pi_i\). The real functions
\[
                     1,\quad g,\quad h=(g^2-1)/\sqrt{A^2-1}
\]
are orthonormal and \(h_i\ne0\) at all three points. Let \(X_0(x)\) denote the coordinate at the identity in the product above. For \(s\in S\) set
\[
                  c_s(x)=\frac{X_0(x)+X_0(sx)}2 .
\]
At \((x,i)\) move to \((sx,j)\) with probability
\[
      \frac{\pi_j}{d}\big(1+b g_i g_j+\epsilon c_s(x) h_i h_j\big).
                                                                    \tag{T2}
\]
Here \(0<\epsilon<\rho\) is small enough that \(\epsilon\|h\|_\infty^2<1-b A^2\). The formula is strictly positive, has row sum one, and is reversible for \(\nu\otimes\pi\) since \(c_{s^{-1}}(sx)=c_s(x)\).

On the three orthogonal channels \(1,g,h\) the action is \(P_0,bP_0,\epsilon P_c\), where \(P_c f=d^{-1}\sum_s c_s(x)f(sx)\) is a self-adjoint contraction by \(|P_c f|\le P_0|f|\). Thus the entire band on \([b,1]\) consists of \(1,g\), and the complement has precisely the same extremal bounds \(\pm\rho\) as before. This law is nonatomic and its full support balls still have growth base \(d-1\).

The rooted algebra generated by \(g\) has a nonatomic distribution already on \((g,P(g^2))\). Indeed
\[
                  P(g^2)(x,i)
                   =1+\epsilon\sqrt{A^2-1}\,h_i
                                   \frac1d\sum_{s\in S} c_s(x).
\]
For each fixed \(i\) the right side has a continuous distribution because the coefficient of the independent identity variable \(X_0(x)\) is nonzero. Moreover, for any fixed distinct vertices of the shift orbit, the two displayed linear averages have different coefficient vectors. The identity in each translated average has coefficient \(1/2\), exceeding the \(1/(2d)\) of every neighbor. Thus the averages are almost surely distinct simultaneously on the countable orbit. At the same vertex \(g\) separates the three states. It follows that these two observables separate every finite support ball almost surely. The tree ranks (R5) therefore have growth base \(d-1\) as well. This proves sharpness of the finite-band version of (T1) on a concrete extension of stationary observations.

The example concerns the rank-to-atomicity implication for one extension. A different extension of the same uncolored path data might have different conditional ranks. The minimum over extensions in [Theorem R](universal_struct.md) remains necessary.
