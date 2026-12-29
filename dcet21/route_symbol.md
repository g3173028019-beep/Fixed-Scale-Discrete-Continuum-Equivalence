# RQ. A finite obstruction to hypergeometric central packets

## 1. The candidate construction

A tempting way to save one coordinate in [CU](../dcet2/circuits_upper.md) is to leave the heat count \(b\), angular shift \(v\) and solver depth unchanged, but replace individual central exponents \(T\) by polynomials in a central variable. The central range after \(l\) steps has width \(O(l^2)\) in each direction. A triangular array of Gaussian binomials can encode central polynomials with \(O(l^2)\) coefficients per direction using just two ordinary indices of size \(O(l)\). Could one propagate such polynomials by local rules on an abelian grid instead of placing the nilpotent central coordinate? This chapter excludes a broad class of those rules. It uses just the forward updates and allows arbitrary scalar couplings chosen independently at every grid point. It applies even if the recurrence is tested at only finitely many actual input slots.

Here is the exact problem in the quadratic case of CU. Write \(A\) for a positive definite real symmetric \(d\times d\) matrix, use \(P(k)=k^\top A k\), and set
\[
               q_i(k)=\exp(-(A k)_i),\qquad
               q^T=\prod_i q_i^{T_i}.
\]
With a fixed common starting envelope \(w(k)\), an input shift \(v\), and a site amplitude suppressed, the raw row has the form
\[
               w(k)\exp(-bP(k)/2)\, C(k)\, u_{k+v}.
\]
Individual central exponents have \(C(k)=q(k)^T\). When the half heat multiplies the input and a shift \(s\) is then evaluated, the result has \(b+1,v+s\) and the new factor
\[
                        e^{-P(v)/2} q(k)^v C(k).
\]
The scalar on the left is never zero and can be absorbed in the couplings. The reference subtraction in CU4 is likewise a scalar for each raw exponent. Therefore, on any box of slots with \(w(k)\ne0\), a central-packet update must realize the simultaneous recurrences below if it represents each raw slot before slot synthesis. The angular choices needed are just \(s=0\) and \(s=e_1\). Write \(e=e_1\).

The result also applies as a separate test to any proposed system using the recurrences as an intermediate construction. It does not assume that every compact-error realization must admit such a presentation.

## 2. A local theorem for two forward letters

Use positions \(x\in\mathbb Z^h\), with \(b(x)\) and \(v(x)\in\mathbb Z^d\) affine integral functions. Here \(b\) is scalar. At each position consider \(N\) packets \(C_i(x,k)\), \(1\le i\le N\), all nonzero on the input box. For \(s=0,e\) and \(i\) take a fixed finite list of allowed pairs \((\delta,j)\) with \(\delta\in\mathbb Z^h\) and \(1\le j\le N\). These moves advance \(b\) by one and \(v\) by \(s\). The recurrences of interest are
\[
     q(k)^{v(x)} C_i(x,k)=
           \sum_{(\delta,j)} a_{si\delta j}(x) C_j(x+\delta,k).
                                                               \tag{RQ1}
\]
All \(a_{si\delta j}(x)\) are arbitrary complex numbers independent of \(k\), including zero. Require the equations on a full grid box, with the packets available also at the needed neighbors. The same theorem allows only \(v(x)\), or no explicit \(b\)-coordinate, since its increment is not used in the proof.

For each allowed ratio suppose
\[
        \frac{C_j(x+\delta,k)}{C_i(x,k)}
         =
         \frac{\sum_{\alpha} c_\alpha q(k)^{P_\alpha(x)}}
              {\sum_{\beta} e_\beta q(k)^{Q_\beta(x)}}.           \tag{RQ2}
\]
Here \(P_\alpha,Q_\beta\) are vector polynomials of degree at most \(D\) in \(x\), with real coefficients, and the denominators are nonzero on the tested positions and slots. Coefficients \(c_\alpha,e_\beta\) are constant over the box. The numeric data may depend arbitrarily on the chosen box, and there are no size or conditioning restrictions. The numbers of summands, allowed pairs and types are bounded. One may first rescale each packet by any nonzero function of \(x\) alone, absorbing those scalars in (RQ1).

**Theorem RQ.** For fixed bounds on these counts, \(D,h,N\) and the move lengths, the system is impossible when the position and input boxes have sufficiently large sides. Rectangular boxes or Cartesian products of arbitrary equally spaced finite arithmetic progressions for the input work. The position box should contain ordinary consecutive grid points. The result holds also with (RQ1) and (RQ2) required formally in a Laurent variable \(q\), using arbitrary integral exponent polynomials, without any input sampling hypothesis. There is no restriction to the critical physical dimension.

### Step 1. One generic site freezes the recurrences

Divide each (RQ1) by its source packet, substitute (RQ2), and clear the denominators. This gives a linear combination of at most \(B\) functions
\[
                            q(k)^{P(x)}
\]
for each equation, with coefficients linear in the unknowns and a possible constant term. The count \(B\) can be chosen before seeing any numerical coefficients. For example, if there are at most \(L\) allowed pairs per equation, at most \(M\ge1\) summands in each numerator and denominator, one may use \(B=(L+1)M^L\). The degrees of all \(P\)'s are at most \(D'=\max(D,1)\). First group those vector polynomials which are identically equal.

Choose a site \(x_*\) where different remaining exponents in each equation have different values. Each prohibited equality is contained in the zero set of a nonzero scalar polynomial of degree at most \(D'\). The product of one such polynomial per pair is nonzero of degree at most \(2N\binom B2 D'\). A Cartesian box with more than that many points in every direction cannot be all zeros, by repeated univariate interpolation. This argument works also if the numerical coefficients and the positions of the boxes depend on the input window.

At this site, the corresponding exponential sequences are linearly independent when each input side has at least \(B\) points. Indeed their distinct frequency vectors \(-A P(x_*)\) determine distinct tuples of positive real bases on the input progressions. For each coordinate separate its distinct bases by the ordinary Vandermonde inverse. The tensor product separates all distinct tuples. The shifts of the progression origins supply only nonzero scalar factors. In the formal version use independence of distinct Laurent monomials.

The scalar coefficients at \(x_*\) therefore kill each grouped coefficient separately. Using those same coefficients at **every** position satisfies the cleared equations, including at accidental exponent collisions. Division by the nonzero denominators recovers the original recurrences. This step does not require uniqueness of any solution and is valid even when the original coefficients were chosen with complete freedom on an individual basis.

### Step 2. Constant coefficient matrices satisfy a polynomial identity

Let \(T_s\) be the matrix of constant coefficient translations just obtained. On a vector function \(C\) it acts by the finite shifts on the right of (RQ1). These are \(N\times N\) matrices over the commutative Laurent ring of translations in \(h\) directions. Let \(p=N^2+1\). For any \(p\) such matrices \(B_j\),
\[
                 \sum_{\pi\in\mathfrak S_p}
                 \operatorname{sgn}(\pi)
                     B_{\pi(1)}\cdots B_{\pi(p)}=0 .             \tag{RQ3}
\]
The expression is multilinear alternating over the commutative coefficient ring. Expand in the \(N^2\) matrix units. Every term repeats one unit and vanishes. This elementary bound suffices without a sharp matrix identity theorem.

### Step 3. The two letter responses violate the identity

For a word \(s_1,\ldots,s_t\), (RQ1) at all visited sites gives
\[
      (T_{s_1}\cdots T_{s_t} C)(x,k)
       =(q(k)^{v(x)})^t q_1(k)^{\sum_{i=1}^t(t-i)\mathbf1_{\{s_i=e\}}}
                                                        C(x,k).  \tag{RQ4}
\]
This follows by induction, since the inner word at a neighboring position sees \(v(x)+s_1\), regardless of the chosen summand. The operator order here is important.

Set \(B_j=T_e T_0^{j-1}\) for \(1\le j\le p\) and let \(t=p(p+1)/2\). Choose \(x\) inside the position box with margin \(t\max|\delta|_\infty\), so (RQ4) applies to all terms of (RQ3). Each product has \(p\) letters \(e\), at the first position of each successive block. The coefficient of \(C(x,k)\) in the alternating sum is therefore
\[
 \begin{split}
    &(q(k)^{v(x)})^t\,q_1(k)^{\,t-p}
       \sum_{\pi\in\mathfrak S_p}
            \operatorname{sgn}(\pi)
                     q_1(k)^{\sum_{l=1}^p(l-1)\pi(l)}\\
     &\hspace{12mm}=(q(k)^{v(x)})^t\,q_1(k)^{\,t-p}
                   \det\big(q_1(k)^{(l-1)j}\big)_{l,j=1}^p .
 \end{split}                                                     \tag{RQ5}
\]
The last determinant is a Vandermonde determinant for the bases \(q_1(k)^j\). It is nonzero whenever \(q_1(k)\ne1\), since these numbers are positive reals. The input box has such a slot if every side contains at least two points and \(A\) is invertible. In the formal case this determinant is a nonzero Laurent polynomial. Thus (RQ3) cannot hold on this vector, proving the theorem. \(\square\)


## 3. Examples and extensions

**Gaussian binomials.** Let \(q=q_1(k)\) and take \(0<j<l\) in a box away from zero and the two index boundaries. The packet
\[
                      \genfrac{[}{]}{0pt}{}{l}{j}_q
                  =\frac{(q;q)_l}{(q;q)_j(q;q)_{l-j}},
             \qquad (q;q)_l=\prod_{a=1}^l(1-q^a)
\]
has support of degree \(j(l-j)\). Its ratios under bounded changes of \(l,j\) are products of boundedly many binomials \(1-q^a\) and their inverses, with affine exponents. The same applies to any product or quotient with finitely many such factors whose indices are fixed affine integer functions of the grid with uniformly bounded increments. Extra powers \(q(k)^{P(x)}\) of bounded polynomial degree are permitted. The denominators are nonzero on any box avoiding \(q=1\). In particular a central-basis scheme with one such packet family and any fixed collection of translations cannot satisfy (RQ1). A finite collection of packet types is excluded when each **used** ratio satisfies the displayed condition, for example bounded index shifts of one common formula. Ratios of two unrelated factorial products need not obey (RQ2).

**Periodic coordinates.** If the allowed lists and the ratio expressions vary periodically with a fixed bounded period on the physical grid, enlarge the type set by the residue vector. Pick the sampling position separately for each residue class. The quotient shifts are again constant translations and the proof is unchanged. A bounded number of regions with arbitrarily different formulas is also ruled out when one such region contains arbitrarily large interior boxes with the same parameter bounds.

**Ratios of exponential polynomials in \(k\).** The factors \(q(k)^{P(x)}\) in (RQ2) can be replaced by exponentials of arbitrary real linear forms in \(k\) with coefficients polynomial of bounded degree in \(x\). The argument uses their joint linear independence only after combining equal exponents. The controlled count is of terms in **local ratios**, not in the original packet. This permits individual packets with a number of distinct central exponents tending to infinity, even when the diameters of the packets grow quadratically in the grid variables.

**Why the restriction is genuine.** A coherent mixture of arbitrary central Laurent monomials at each packet may have no simple local ratio description. The proof of RQ still goes through if after restricting to a subbox the linear system for the couplings, with rows indexed by the raw input slots, has a common constant solution across the subbox. This includes many fixed-stencil models. It gives no general claim for growing type counts or growing complexity of recurrences. Nor does it apply to an arbitrary microscopic comparison solely on the strength of the measured torus identities.

## 4. Replacing the box by a genuinely variable graph

**Corollary RQT.** Fix an affine group of shifts generated by commuting **injective** translations in a lattice of arbitrary finite dimension, and a finite type set of size \(N\). Suppose for each needed packet and every allowed physical move that all the quantities in (RQ2), after clearing, have the following property. There exists a position (for each source type) at which every pair of exponential frequency functions that differ somewhere on the domain already differ at that position. Then (RQ1) is impossible once the same input size and interior-word margin hold. The ambient region needs no regular boundary, and an interior-word margin means all products through length \(p(p+1)/2\) from one starting position use only available equations. Indeed Step 1 uses just the stated separating position. Steps 2–3 use commutativity and the availability of the prescribed finite products. No size of the entire region enters otherwise.

One can also count conditional defects under absolute localization. On a family of physical boxes where the original ansatz permits (RQ2) with the uniform parameters of Theorem RQ for all allowed pairs, mark positions where some forward equation fails, some required ratio fails or an additional type is used. Every interior subbox of a fixed side, large enough for Theorem RQ, must meet a marked position including its finite neighbor halo. A disjoint grid of such subboxes forces a fixed positive density of exceptions for this ansatz. In particular sparse dyadic exceptions cannot repair a single smooth family of these recurrences.
