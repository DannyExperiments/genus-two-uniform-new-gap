# Uniform new spectral gaps for genus-two double covers

[![Exact diagnostic](https://github.com/DannyExperiments/genus-two-uniform-new-gap/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/genus-two-uniform-new-gap/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/genus-two-uniform-new-gap/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/genus-two-uniform-new-gap/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/genus-two-uniform-new-gap/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/genus-two-uniform-new-gap/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/genus-two-uniform-new-gap/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/genus-two-uniform-new-gap/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24720063-blue)](https://doi.org/10.5281/zenodo.24720063)

Every closed orientable genus-two hyperbolic surface has four distinct connected double covers whose new spectral bottoms are bounded below by one absolute positive constant. A fixed character develops new spectrum tending to zero precisely when a cut piece splits.

[Paper](paper/main.pdf) · [Proof](proof/PROOF.md) · [Original question](https://arxiv.org/pdf/2610.07193v1#page=3) · [Literature review](audits/LITERATURE.md)

## Illustrated example

![Animated mathematical illustration](figures/guide.gif)

[Interactive guide](figures/guide.html)

The two circles represent pants components. The bridge is a separating pinched curve. A loop at each component marks a pinched nonseparating curve. To avoid splitting either piece, choose a character taking value one on both loop classes.

## Verification

Lean checks the count of characters jointly nonzero on one or two prescribed nonzero vectors in mod-two dimension four. [Reproducibility](REPRODUCIBILITY.md) · [Evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Status](STATUS.md)
