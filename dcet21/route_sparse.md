# RSQ. No rational grid box of unbounded radius, even at a sparse site

## 1. Statement

The positive density assumption of [RG](route_grid.md) is unnecessary at every fixed coefficient degree. This permits arbitrary Euclidean placements rounded to a grid of fixed mesh using a bounded number of channels. Write
\[
                  B=H,\qquad D=T_\nu H,\qquad
                   DB^2D=\kappa BD^2B,\quad \kappa=e^{2Q(\nu)}.
\]
The proof below uses only injectivity and the displayed relation with \(\kappa\) of infinite multiplicative order. Thus it applies also to arrays over field extensions and to finite Laurent rows with the same left actions. Compactness of multiplication errors, reversibility and entry bounds are not used.

**Theorem RSQ.** Fix \(h,N,J\) and a finite rational degree bound \(L\). There is an integer \(R_*=R_*(h,N,J,L,\kappa)\) such that no box of grid radius \(R_*\) centered at a nonzero array position can satisfy (RG1) throughout its interior with rational coefficients of numerator and denominator degree at most \(L\). Require these denominator polynomials to be nonzero at all tested grid positions. The proposed coefficients can change between boxes. The other sites can be arbitrarily sparse, with empty channels padded by zeros.

The interpretation for a sparse comparison includes the equations at empty positions. One can require the actual coefficient arrays to be extended by zero at missing sources and destinations. More generally any extension that satisfies (RG1) there qualifies. The theorem does not require that an extension be stochastic. It gives an obstruction to any proposed fixed-complexity rational coordinate formula independent of the sparseness of the support. For a full grid with positive density [RG](route_grid.md) has the stronger linear-degree result even after ignoring a small fraction of the positions.

## 2. Reduction to an infinite field-valued array

Assume contrary boxes of radii tending to infinity and put the nonzero positions at the origin. Take a nonprincipal ultraproduct, using the common integer lattice points at each fixed distance. The scalar field \(F\) is an extension of \(\mathbb C\). At each site use the entire ultraproduct vector of values in the common \(F\)-vector space \(V\) of ultraproducts of the original vector spaces. In particular an element supported only on moving Fourier indices need not vanish. The two endomorphisms of \(V\) are injective and satisfy the displayed relation by their componentwise definitions. All rational formulas become ordinary rational functions in \(F[x_1,\ldots,x_h]\) and its fraction field, since the degrees were fixed. Every denominator is nonzero at every \(x\in\mathbb Z^h\). Thus we have nonzero arrays on the full infinite grid with the two equations holding everywhere. We now exclude these arrays by working over their algebraic support.

## 3. Passing to one orbit of irreducible components

Take the Zariski closure \(Z\) over \(F\) in affine \(h\)-space of the union of the supports of the \(N\) arrays. Equivalently use the common ideal of scalar polynomials vanishing at all occupied integer positions. The field can be taken algebraically closed, as here an ultraproduct of algebraically closed fields is algebraically closed by taking roots componentwise at fixed degree. By Noetherianity \(Z\) is a finite union of irreducible components. Pick one component \(Y\) of largest dimension. Consider all components which are translates of \(Y\) by some integer vector, with one vector \(a_i\) chosen for each, so \(Y_i=Y+a_i\). Include \(Y\) itself.

Put \(S=Y\cap\mathbb Z^h\). This set is Zariski dense in \(Y\), and the occupied integer points of each \(Y_i\) are dense in \(Y_i\). Indeed the full closure is the union of the closures of its intersections with the components, and no component is contained in the union of the others. In particular some channel has a nonzero restriction to \(Y_i\) on a dense set, by irreducibility.

Take all functions \(S\to V\) modulo those supported in a proper algebraic subset of \(Y\). They form a vector space over the function field \(K=F(Y)\) by pointwise multiplication, since zeros and poles of nonzero rational functions are contained in proper subsets. The subgroup
\[
                   U_Y=\{u\in\mathbb Z^h:Y+u=Y\}
\]
is free abelian of finite rank and acts by invertible shifts on this quotient, semilinearly for the same shifts of \(K\).

For each component in the orbit and every original channel take the functions
\[
                               x\mapsto f_j(x+a_i)
                                   \qquad (x\in S)
\]
in the quotient. These form a nonzero finite list. Let \(M\) be the left module they generate under shifts by \(U_Y\) and coefficients in \(K\). On \(S\), a summand using a displacement \(\delta\) from \(Y_i\) can be nonzero on a dense set only if \(Y_i+\delta\) is contained in \(Z\). Otherwise the relevant positions lie in the proper algebraic subset \(Y\cap(Z-a_i-\delta)\). In the contained case this translate, being irreducible of largest dimension, must itself be a component \(Y_l\), so
\[
                     a_i+\delta-a_l\in U_Y .
\]
Every retained term in (RG1) is therefore a translated generator with a coefficient in \(K\). The initial denominators are nonzero on all of \(S\) after the prescribed translations. The quotient endomorphisms induced by \(B,D\) remain injective since they are pointwise injective. They preserve \(M\) by the equations and commute with all scalar functions and shifts. Hence this is a nonzero finitely generated module to which Lemma RG2 applies once the character of \(K^*\) is constructed.

## 4. The invariant character

Let \(u_1,\ldots,u_s\) be an integer basis of \(U_Y\). They are independent over \(F\), since their coordinates are rational and their rank is the same over any characteristic-zero extension. For \(y\in Y\), a polynomial vanishing on \(Y\) vanishes at \(y+k u_i\) for every integer \(k\). Thus it vanishes all along the line \(y+t u_i\) by univariate interpolation. Consequently \(Y\) is invariant under translation by their entire linear span. Choose a linear coordinate splitting of this span and its complement. Then
\[
                      Y=Y_0\times\mathbb A^s,\qquad
                      K=F(Y_0)(x_1,\ldots,x_s).
\]
Indeed \(Y_0\) can be taken to be the intersection with the complementary plane. It is irreducible as the image of an irreducible set under the coordinate projection. The shifts act by unit translations of the displayed \(s\) variables. For \(s=0\) there are no shifts and \(K=F(Y)\).

The leading coefficient of a rational function in these variables, in lexicographic order and with values in \(F(Y_0)^*\), gives the required multiplicative character. It is translation invariant and maps \(\kappa\) to itself. Lemma RG2 would force some positive integral power of \(\kappa\) to equal one. This contradiction proves RSQ. \(\square\)

## 5. Counting defects around arbitrary occupied sites

The proof is local. Given proposed rational coefficient arrays of degree at most \(L\) on a physical region, count as defects the grid points where a denominator vanishes or either identity fails. Each occupied grid position whose radius-\((R_*+J)\) neighborhood is contained in the region is within \(R_*+J\) of some defect. Thus the number of defects is at least the number of such occupied positions divided by \((2(R_*+J)+1)^h\). The argument needs no lower density of occupied sites. It does not make \(R_*\) effective. The restriction to bounded complexity in fixed physical coordinates matters, since arbitrary scalar transition matrices do not satisfy a prescribed rational regularity condition.
