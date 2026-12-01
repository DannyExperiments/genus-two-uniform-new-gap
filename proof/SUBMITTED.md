# Q4184: A uniform new-spectral gap for some genus-two double covers

**Answer to Question 1.5(c): no.** There exists an absolute \(\varepsilon_*>0\) such that every closed orientable hyperbolic surface of genus two has at least four distinct connected double covers over it for which the bottom of the new spectrum is at least \(\varepsilon_*\). In particular, for \(0<\varepsilon\le\varepsilon_*\), there is not even one surface for which every double cover has a new eigenvalue in \((0,\varepsilon)\). This does not settle the universal threshold \(1/4\) or Question 1.6.

**Source and exact quote.** Lawford Hatcher and Bram Petri, [Spectral gaps of double covers of hyperbolic surfaces, arXiv:2610.07193v1, p. 3](https://arxiv.org/pdf/2610.07193v1#page=3), Question 1.5: “Does the statement of Theorem 1.1 extend to” … “closed surfaces of genus 2?” Here the theorem being extended is the for-every-\(\varepsilon\), nonempty-open-set assertion, not the separate conjecture with a fixed threshold of \(1/4\). The [arXiv record](https://arxiv.org/abs/2610.07193) listed only v1, dated 5 October 2026; no newer author or publisher version was located on 30 November 2026. A new eigenfunction is an eigenfunction in the odd subspace for the deck involution; a numerical eigenvalue is allowed to occur in both even and odd subspaces. Only connected covers are needed in the argument.

## 1. Topology of possible degenerations

Take any sequence \(X_n\) of closed genus-two hyperbolic surfaces. Pass to a subsequence and re-mark on a fixed oriented surface \(S\) using Deligne–Mumford compactness in its hyperbolic form. The only curves pinched are a fixed disjoint multicurve \(\mathcal C\) with essential, mutually nonparallel components, with the empty multicurve allowed. After cutting \(S\) along \(\mathcal C\), write \(S_1,\ldots,S_k\) for the compact components with boundary. In the hyperbolic limit the cut boundaries become cusps. Each resulting component has negative Euler characteristic, and these Euler characteristics sum to \(-2\), so \(k\le 2\). For the geometric compact-core form of convergence used below, see [Rupflin–Topping, Horizontal curves of hyperbolic metrics, Appendix A, Theorem A.4](https://pmc.ncbi.nlm.nih.gov/articles/PMC6432971/).

For every \(i\), the image
\[
W_i=\operatorname{im}\big(H_1(S_i;\mathbf F_2)\longrightarrow H_1(S;\mathbf F_2)\big)
\]
is nonzero, where the map reglues the boundaries. If \(S_i\) has positive genus, choose two interior curves intersecting once. Their mod-two intersection number remains one in \(S\), so their classes there are nonzero. If \(S_i\) has genus zero it has at least three boundary circles, with a self-gluing counted twice. In the dual multigraph of the cut, each edge corresponds to one cut curve. A cut curve is separating in \(S\) if and only if its edge is a bridge: gluing every cut except that one has exactly as many components as deleting the edge. The connected dual multigraph has at most two vertices, hence at most one bridge (incident once to either endpoint). Thus a genus-zero \(S_i\) has at least one boundary whose image is nonseparating. Its class modulo two is nonzero, because some closed curve crosses it once.

A connected double cover of the marked \(S\) is specified by a nonzero character \(\chi:H_1(S;\mathbf F_2)\to\mathbf F_2\). Its restriction over a connected cut piece is connected exactly when \(\chi|_{W_i}\ne0\), by the monodromy action on the two sheets. Pick \(v_i\in W_i\setminus\{0\}\). Seek \(\chi(v_i)=1\) for each \(i\). If there are two distinct vectors they are independent over \(\mathbf F_2\), so there are \(2^{4-2}=4\) solutions; if there is one or the vectors coincide, there are eight. All are nonzero. Thus at least four fixed characters yield connected covers of **every** cut piece along the selected sequence.

## 2. Uniform odd Poincaré estimate along this sequence

For one such fixed character, let \(Y_n\to X_n\) be its cover with the pulled-back metric. Choose a small fixed \(\delta>0\), sufficiently below the lengths of horocycles bounding disjoint cusp neighborhoods of all the limit pieces. Truncate each degenerating half collar on the base where its outer circle has length \(\delta\). The complementary compact cores, one in each cut piece, are homeomorphic to the cut pieces and converge smoothly up to the boundary, in suitable identifications, to compact truncations of the limit pieces. This is the usual collar form of Deligne–Mumford convergence: in collar coordinates the radial distance from the outer circle is \(s=R_n-r\), and \(\ell_n\cosh(R_n-s)\) tends smoothly to \(\delta e^{-s}\) on bounded \(s\), where \(\ell_n\cosh R_n=\delta\); use the compact convergence away from the cusp ends. For no pinching the entire base is the compact core. The preimage of each core is a **connected** two-sheeted compact core \(K_{i,n}\), preserved by the deck involution. Its geometry also converges smoothly, by lifting the marked core metrics to the fixed covering of the core. The complement of these cores in \(Y_n\), cut at collar midcircles, is a finite disjoint union of half collars, up to their boundaries. Each is either one sheet of the corresponding base half collar, or its connected degree-two lift.

Let \(u\) be any smooth deck-odd function on \(Y_n\). It has mean zero on each \(K_{i,n}\), since the measure-preserving deck involution preserves that core and sends \(u\) to \(-u\). The Neumann Poincaré and Sobolev trace inequalities on smooth connected compact cores, transferred from a fixed compact limit metric using uniform equivalence, give constants independent of \(n\) such that
\[
\int_{K_{i,n}} |u|^2+\int_{\partial K_{i,n}} |u|^2
\ \le\ C_i\int_{K_{i,n}}|\nabla u|^2 .
\]
One can transfer the mean-zero Poincaré bound using the variational characterization \(\min_a\int|u-a|^2\); it equals \(\int|u|^2\) for the actual core metric. For an empty boundary only the volume term is needed.

To see that mass cannot hide in a growing collar, parametrize a lifted half collar by \([0,R]\times(\mathbf R/\mathbf Z)\) with metric \(dr^2+a^2\cosh^2 r\,d\theta^2\), where \(a\) is the lifted geodesic length (the base length or twice that length). Put \(w(r)=a\cosh r\); then \(a e^r/2\le w(r)\le a e^r\). For fixed \(\theta\), with \(f(r)=u(r,\theta)\), integration by parts gives, for \(I=\int_0^R e^r|f|^2\,dr\) and \(E=\int_0^R e^r|f'|^2\,dr\),
\[
I\le e^R|f(R)|^2+2\sqrt{IE}\le e^R|f(R)|^2+\tfrac12 I+2E.
\]
The term at \(r=0\) has a favorable sign, so no boundary condition is assumed there. Comparability of weights yields
\[
\int_0^R w |f|^2\,dr
\le 4w(R)|f(R)|^2+8\int_0^R w|f'|^2\,dr.
\]
Integrate in \(\theta\) and sum over all half collars. Their outer boundary circles are boundaries of the cores and are controlled by the trace bound. Therefore for some finite \(C\) depending on the selected sequence and fixed character, but not \(n\) for all sufficiently large \(n\),
\[
\int_{Y_n}|u|^2\le C\int_{Y_n}|\nabla u|^2.
\]
The odd Rayleigh characterization gives \(\lambda_1^{\mathrm{new}}(Y_n)\ge C^{-1}\). This used no assumption on gluing twists or short-curve monodromy (both possible lift degrees were handled by the same estimate).

For a uniform constant, suppose that the fourth largest new spectral bottom over the fifteen nonzero characters of some \(X_n\) tends to zero. Apply §1 and §2 to this sequence and its at least four fixed good characters. Taking the minimum of the four positive bounds on the selected subsequence contradicts the assumption. The resulting infimum of the fourth largest new spectral bottom over \(\mathcal M_2\) is therefore positive.

## 3. Exact degeneration criterion for any fixed nonzero character

If \(\chi|_{W_i}=0\) for some cut piece, its core lifts to two disjoint copies. Give \(u_n\) value \(+1\) and \(-1\) on those cores and value zero on other cores. Extend these constants into the corresponding half collars, tapering them to zero between radial coordinates \(1\) and \(0\) with derivative bounded by a fixed constant, and glue by zero at the midcircles. This is an odd \(H^1\) function. It has \(L^2\) norm bounded below by the core areas and energy \(O(\sum_{\gamma\in\mathcal C}\ell_n(\gamma))\), since the energy is confined to \(0\le r\le1\), with area density \(a\cosh r\). Thus \(\lambda_1^{\mathrm{new}}(Y_n)\to0\) in this case. Conversely §2 gives positive liminf if every cut piece has nontrivial character. This criterion explains why at least four covers escape arbitrarily small new spectrum at every closed genus-two degeneration.

## Literature and overlap audit (30 November 2026)

- Hatcher–Petri v1, Theorem 1.1 and §2, give the opposite phenomenon when a pinched pair of pants has trivial homology image and therefore splits in every degree-two cover. They exclude the closed genus-two case in the theorem and explicitly ask it in Question 1.5(c). Their Theorem 1.3 provides some open sets of surfaces admitting a good cover, not a uniform lower bound over the entire moduli space.
- Ordinary spectral degeneration results of [Wu–Zhang–Zhu, Degenerating hyperbolic surfaces and spectral gaps for large genus, Theorems 2.5–2.6 and Proposition 3.1](https://msp.org/apde/2024/17-4/apde-v17-n4-p06-p.pdf) control the number of scalar eigenvalues near zero using the number of limiting components of a fixed surface family. They do not choose a character on the base. They offer an alternative analytic step once the marked-cover and degeneration topology have been established: if the base and lift have the same number of components after cutting, the scalar eigenfunctions tending to eigenvalue zero on the lift are accounted for by the old subspace. The direct estimate above instead handles the odd subspace and both lift degrees explicitly.
- [Hide–Petri, Limit points of uniform arithmetic bass notes, §3](https://www.cambridge.org/core/journals/compositio-mathematica/article/limit-points-of-uniform-arithmetic-bass-notes/B96F58A1DA3F985DF0613DC3B4D5D7E7) addresses covers of the specific Bolza surface, not arbitrary genus-two degenerations.
- Searches pairing the title, author names and Question 1.5 with genus two, uniform new gap, monodromy and degeneration did not locate a matching prior proof. The compactness and collar tools are standard. The step tying them together is the simultaneous, at-least-four character selection on all cut components, rather than any claim of new scalar spectral convergence. This is a scoped literature comparison, not a priority determination or peer review.

