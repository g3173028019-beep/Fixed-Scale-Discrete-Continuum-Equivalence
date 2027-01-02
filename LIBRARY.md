# Proof and source library

[Home](README.md) · [中文](README.zh-CN.md) · [Theorems](THEOREMS.md) · [Nine articles](PAPERS.md) · [Scope](STATUS.md) · [All 1,326 chapters](chapters.tsv)

The **2.2 addendum** strengthens the finite-depth criterion of the **2.2 base edition**. Read both. Chapter numbers restart in each volume. Review chapters record the assumptions and changes that affect other chapters.

| Edition | First reading | Proofs | Chapter sources |
|---|---|---|---|
| N · Jan 2 | [What an observation determines](dcet-dynamics-20270102/synthesis.pdf) | [1,632 pages](dcet-dynamics-20270102/proofs.pdf) | [110 chapters](dcet-dynamics-20270102/README.md) |
| D · Jan 1 | [Rigidity and recovery](dcet-dynamics-20270101-delta/synthesis.pdf) | [1,549 pages](dcet-dynamics-20270101-delta/proofs.pdf) | [214 chapters](dcet-dynamics-20270101-delta/README.md) |
| Dynamics and fractal functions · Jan 1 | [10-page synthesis](dcet-dynamics-20270101/synthesis.pdf) | [431 pages](dcet-dynamics-20270101/proofs.pdf) | [67 chapters](dcet-dynamics-20270101/README.md) |
| Fractals and prediction · Dec 31 | [5-page synthesis](dcet-fractals-chaos/synthesis.pdf) | [187 pages](dcet-fractals-chaos/proofs.pdf) | [51 chapters](dcet-fractals-chaos/README.md) |
| 2.2 addendum · Dec 30 | [Uniform jumps](dcet22_delta/sharp.md) | [17 pages](dcet22_delta/proofs.pdf) | [6 chapters](dcet22_delta/README.md) |
| 2.2 · Dec 29 | [22-page report](dcet22/report.pdf) | [439 pages](dcet22/proofs.pdf) | [99 chapters](dcet22/README.md) |
| 2.1 · Dec 29 | [37-page report](dcet21/report.pdf) | [894 pages](dcet21/proofs.pdf) | [157 chapters](dcet21/README.md) |
| 2.0 · Dec 28 | [27-page report](dcet2/report.pdf) | [520 pages](dcet2/proofs.pdf) | [104 chapters](dcet2/README.md) |
| 1.0 · Dec 28 | [Overview](equivalence_20261227b/overview.pdf) · [Two dimension problems](equivalence_20261227b/focus.pdf) | [1,621 pages](equivalence_20261227b/proofs.pdf) | [357 chapters](equivalence_20261227b/README.md) |
| 1.0 · Dec 27 | [Overview](dimensions_20261227/overview.pdf) | [493 pages](dimensions_20261227/proofs.pdf) | [109 chapters](dimensions_20261227/README.md) |
| Reconstruction · Dec 26 | [Overview](reconstruction_20261226/overview.pdf) | [292 pages](reconstruction_20261226/proofs.pdf) | [52 chapters](reconstruction_20261226/README.md) |
| Foundations | [Fixed-scale examples](intrinsic_moments_20261216/fixed-scale.pdf) | [TeX](intrinsic_moments_20261216/fixed-scale.tex) | [Notes](intrinsic_moments_20261216/README.md) |

The [128-page product selection](equivalence_20261227b/product.pdf) collects 26 chapters from the December 28 volume. Its original chapter numbers are retained. Source files for each report and article share their PDF stem. The proof library contains mathematical arguments, extensions and internal reviews. Repeated statements across volumes are not counted as separate discoveries.

## Supplementary monograph

[DCET 3.0 · Revised edition](dcet3-revised/README.md) · [564-page PDF](dcet3-revised/DCET-3.0-revised.pdf) · [Separate index](dcet3-revised/INDEX.md) · [Source concordance](dcet3-revised/CONCORDANCE.md) · [Release](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/releases/tag/v3.0-revised-supplement)

The monograph has its own chapter numbering and bibliography. The [supplement guide](SUPPLEMENTS.md) connects the monograph to the expanded 1,326-entry chapter list.

**中文**　[3.0 修订版](dcet3-revised/README.md)作为补充专著独立收录，书中章号与各历史卷分别编号。

## Using the sources

Download [the tagged source edition](https://github.com/g3173028019-beep/Fixed-Scale-Discrete-Continuum-Equivalence/releases/tag/dynamics-2027-01-01) and extract it with the dated directories together. For large proofs use a local PDF reader. [chapters.tsv](chapters.tsv) lists the volume directory, chapter number, source stem, title and first PDF page. Each volume has a Markdown reading index with direct links to the typeset page, the Markdown text and the corresponding TeX source.

The assembled TeX is included. With a full TeX Live installation including New PX, compile in the directory of the document. For the addendum use

```sh
cd dcet22_delta
pdflatex -no-shell-escape -halt-on-error proofs.tex
pdflatex -no-shell-escape -halt-on-error proofs.tex
pdflatex -no-shell-escape -halt-on-error proofs.tex
```

The same procedure works for the other proof volumes. To compile a report, use the corresponding `synthesis.tex`, `report.tex` or `overview.tex`. The selected diagnostic programs are optional. They illustrate finite calculations and require their respective Python dependencies. Run them from the document directory in a separate environment.

Before compiling, use `sha256sum -c SHA256SUMS` at the extracted root with GNU coreutils. [SHA256SUMS](SHA256SUMS) lists the distributed files other than itself. The checksum file on the release page also covers the downloadable ZIP and standalone PDFs.

**中文**　最新专题从[动力系统与分形函数](dcet-dynamics-20270101/synthesis.pdf)开始。上一卷从[分形与预测短稿](dcet-fractals-chaos/synthesis.pdf)开始。基础理论请同时阅读 2.2 总报告和 12 月 30 日的增补稿。各卷独立编号，表中最后一栏将每章的 Markdown、TeX 和 PDF 页码对应起来。建议下载整个压缩包以保留跨卷引用，超长证明卷可在本地 PDF 阅读器中查看。
