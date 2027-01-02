# Three scalar readings can be sharp for smooth dimension

Compare closed connected smooth Riemannian manifolds with probability
volume and ordinary heat. The sensor is a single binary likelihood
with conditionally independent emissions. No completeness of a
spectral band or simple spectrum on a competitor is assumed.

**Proposition.** On the unit two-sphere let \(x\) be a height and
take the binary likelihood
\[
              p=\tfrac12+\epsilon(x^2-1/3),
                    \qquad 0<\epsilon\le1/2 .
\]
At any fixed \(t>0\) the law of the three bits at the single
pattern \(0,t,3t\), including its marginals, forces smooth
dimension at least two. The entire family of one- and two-reading
laws at all positive gaps admits a one-dimensional realization.
Thus the minimum order is exactly three. Both the sensor and
the competing pair witness are real analytic.

**Proof.** The centered mark \(f=p-1/2\) has energy \(6\).
Indeed \(x^2-|z|^2/3\) is harmonic in the ambient three
variables \(z\), with \(x\) the chosen linear coordinate.
The height is uniform on \([-1,1]\), so
\[
        \int f^2=\frac{4\epsilon^2}{45},\qquad
        \int f^3=\frac{16\epsilon^3}{945}>0.
\]
Put \(q=e^{-6t}\). The three distinct pair gaps yield
centered correlations \(C_j=q^j\int f^2\), \(j=1,2,3\).
On any competitor write \(g\) for its centered likelihood
and \(K\) for its one step. Then
\[
        0=C_3-2q C_2+q^2 C_1
          =\|K^{1/2}(K-q)g\|_2^2 .
\]
The heat step is injective, hence \(Kg=qg\). The centered
third moment of the three observed bits is
\(\langle Kg,gK^2g\rangle=q^3\int g^3\) by past–future
conditional independence and reversibility. It is strictly
positive. In dimension one a closed connected manifold is
a circle in arclength coordinates. Every real nonconstant
eigenfunction is a single sinusoid, even with the twofold
spectral degeneracy, and its cube integrates to zero.
Dimension zero is excluded by the nonzero correlation.

For the pair witness take a circle with radius \(1/\sqrt6\)
and likelihood \(1/2+\epsilon\sqrt{8/45}\cos\theta\).
Its mean, variance and single energy agree, so every two-bit
table agrees at every gap. This proves both assertions.

## A broader collection of three-reading certificates

The same three ticks apply to **any** nonconstant single
eigenfunction with nonzero third moment on any closed source.
After an appropriate affine rescaling its variance can always
be matched on a circle. Thus a single energy cannot in general
be counted as one smooth dimension. More generally, if a scalar
has just \(s\) distinct positive energies, pair correlations at
gaps \(1,\ldots,2s+1\) certify this support by replacing \(K-q\)
in the squared norm with \(\prod_{i=1}^s(K-q_i)\). Write its
centered components as \(f_i\). Three-reading centered moments
with both gaps in \(1,\ldots,s\) recover the entire matrix
\[
                  B_{ij}=\int f_i f f_j
\]
by the invertible Vandermonde matrix of positive powers of
the distinct nonzero \(q_i\). A circle competitor requires
the square roots of the energies to be integral multiples
of one common positive number. In addition \(B_{ij}=0\)
whenever no measured positive frequency is the sum or absolute
difference of the two frequencies indexed by \(i,j\), by
Fourier orthogonality. Any violation excludes dimension one.
These extra pair and triple tests still have reading order
at most three.

## Why the conclusion depends on the scalar

The original height and every linear combination of independent
centered heights are odd under a simultaneous measure-preserving
heat symmetry. Their third-order centered data are zero, as in
[the height comparison](height-selector.md). Replacing the
height by its centered square retains a finite top fiber
(the two poles), so the complete-law test of
[HD](heat-return.md) also gives two. The cubic statistic above
already detects it at three readings without using higher-order
products to reconstruct the return kernel. No claim of
three-reading sufficiency for all scalars or all dimensions
is implied.
