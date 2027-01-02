# Discrete–continuum equivalence at fixed spacing

**DCET 3.0 · Revised edition · January 2027**
Supplement to the [existing DCET collection](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence). [Download the PDF and source bundle](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/releases/tag/v3.0-revised-supplement).

[Reading edition](DCET-3.0-revised.pdf) · [Mathematical index](INDEX.md) · [Bibliography and citations](BIBLIOGRAPHY.md) · [Source concordance](CONCORDANCE.md)

The central question is which observations can be reproduced exactly on sites that remain a positive distance apart. Begin with the recognition theorem. Then compare the dimension required by a record with the dimension of a space on which that record can be realized. The closing chapter returns to the same four-torus under several choices of observation.

[Supporting volumes D and N](../SUPPLEMENTS.md) include the earlier long proofs and a chapter crosswalk.

## Two routes through the book

The links open PDF pages. The right column gives the printed page, six places behind the PDF page number.

### Exact observations and dimension

| Statement | Topic | Page |
|---|---|---:|
| [Theorem 1.3](DCET-3.0-revised.pdf#page=9) | Two-sided recognition | 3 |
| [Theorem 3.5](DCET-3.0-revised.pdf#page=27) | Concentrated heat returns | 21 |
| [Theorem 9.6](DCET-3.0-revised.pdf#page=85) | All larger intrinsic dimensions | 79 |
| [Theorem 23.7](DCET-3.0-revised.pdf#page=212) | Dimension profiles on one metric | 206 |
| [Theorem 33.1](DCET-3.0-revised.pdf#page=293) | The rank criterion | 287 |
| [Theorem 35.1](DCET-3.0-revised.pdf#page=306) | Sharp visible dimension | 300 |
| [Theorem 46.4](DCET-3.0-revised.pdf#page=401) | Lorentz threshold on the square four-torus | 395 |

### From a cosine to dynamics and back

| Statement | Topic | Page |
|---|---|---:|
| [Example 7.9](DCET-3.0-revised.pdf#page=63) | An interval of states and a Cantor set of forecasts | 57 |
| [Example 39.7](DCET-3.0-revised.pdf#page=341) | One heat record, two geodesic entropies | 335 |
| [Theorem 47.11](DCET-3.0-revised.pdf#page=417) | Reversible prediction | 411 |
| [Corollary 55.2](DCET-3.0-revised.pdf#page=503) | Decoded length and candidate lists | 497 |
| [Theorem 57.1](DCET-3.0-revised.pdf#page=514) | Reconstruction from a plane arc | 508 |
| [Theorem 58.13](DCET-3.0-revised.pdf#page=533) | Recovery up to a lift | 527 |
| [Theorem 59.7](DCET-3.0-revised.pdf#page=547) | The Roth–Roth question and finite graphs | 541 |
| [Proposition 59.8](DCET-3.0-revised.pdf#page=547) | Dimension one and finite length | 541 |
| [Theorem 59.9](DCET-3.0-revised.pdf#page=550) | Products of graph maps | 544 |

[Section 60.2, One cosine, three kinds of dimension](DCET-3.0-revised.pdf#page=554) reunites the two routes. For the interval question, read Theorem 59.7 with Proposition 59.8. Minimizing Hausdorff dimension at a prescribed Lipschitz bound and requiring finite length impose different conditions.

## Citing and tracing a result

Use the statement number with the edition and printed page. The bibliography index links each entry to the pages that cite it. Appendix A and the source concordance identify the earlier arguments behind each chapter, including longer proofs used by reference. The online concordance links to earlier sources in the public collection. Unlinked keys identify source notes outside this distribution. All files needed to build this edition are included here.

## Building the reading edition

Run the following in the folder containing [book.tex](book.tex) with a full TeX Live installation. The bibliography and concordance are already typeset as LaTeX source. No BibTeX run is needed.

    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex

The compiler writes book.pdf. For distribution copy that file to DCET-3.0-revised.pdf so the links in the indexes open the matching build.

When changing the entries in bib/ or the source mappings in routes.txt and text/*.map, run the following before compiling.

    python bibliography.py
    python make_concordance.py

To rebuild the navigation files and check the compiled volume, use Python 3 with PyMuPDF installed.

    python index_book.py
    python index_references.py
    python verify_edition.py

In the original workspace, the optional --check-sources flag also checks links into previous mathematics editions. The checks cover navigation, citation coverage, typesetting diagnostics and page text. They do not certify the mathematical arguments or test the continuing availability of external websites.
