# Changelog

## 2026-12-17
- Lesson 08 section 09: new subsection "Odd mappings as evidence: structural variants with Manta and TIDDIT" (discordant pairs and split reads, interactive figure, comparison table, limits in repeats, practical rules), with the result of our own run of both programs: good for deletions outside tandem repeats, poor for insertions; joins between contigs that are really inserted repeats; repeated TIDDIT calls.

## 2026-12-14
- Lesson 03 section 07: new subsections "How TOGA2 decides, rule by rule" (the 11 rules of `classify_projection` in order, with their thresholds, read from the TOGA2 v2.0.11 code), "When only a few exons align" (Missing vs Deleted exons, coverage tie-break between copies, best isoform wins) and "Two calls to check before believing them" (L with no exon aligned at a local inversion; M at mis-ordered contigs, public hedgehog assembly). TOGA2 version line updated to v2.0.12.
- Lesson 08 section 06: the second E-value gate of ssearch36 explained (what it tests, how `-E` reads one or two numbers, the version difference 36.3.8g vs 36.3.8j1), new simple-explanation box "two SINE copies in one window", and the hedgehog measurement behind sear's change to `-E "1e-6 1e-6"`.


## 2026-12-13
- Lesson 04 sections 03 and 06: repeated passages merged (s06 error box replaced by a link to s03, second toy and a summary table folded).
- Lesson 04 section 03: new subsection "What is in the genome, and what PSMC draws from it" (table of data patterns and the resulting curve; why unsupported steps run wild).
- Lesson 04 section 03: new toy "Damage the data, watch the curve" (flat true history; false and missed differences, collapsed repeats, inbreeding).

## 2026-12-12
- Lesson 02 section 06: species A polished with short reads of the same animal (freebayes with pypolca's strict acceptance rule), qualitative results; new tips: test a polisher with planted errors; polishing moves coordinates (keep the list of changes). purge_dups test on the species A hifiasm primary: most removals were full-depth REPEAT contigs, so the unpurged file was kept; tip to check the depth of every removed contig.
- Lesson 02 section 08: species A QV with short-read k-mers (before/after polishing, and why it is optimistic); spectra-cn with short reads: locate k-mers before converting counts to base pairs, test dense blocks with read depth, the male X fakes false duplication; GenomeScope size as a lower bound for repeat-rich genomes; EBP table row updated.
- Lesson 02 section 10: BUSCO 6.1.0 E does not count stop codons (miniprot.py reads the wrong PAF field; BUSCO issue #833); a correct polish can add internal stops. Section 12: X duplications look like false duplications in k-mer counts.
- Lesson 03 section 07: what same-animal short reads showed at TOGA2 frameshift and homopolymer sites.
## 2026-12-02
- Lesson 04 section 03: new toy "What one bin says, and what its neighbours add": click a bin and compare the age probabilities from that bin alone with those from the whole chromosome (forward-backward). Species A reads are now named CycloneSEQ, not ONT, in sections 02, 03, 05, 06, 07 and 08.
- Lesson 04: the 12 formula boxes are now typeset with KaTeX (fractions, subscripts, Greek letters) instead of plain monospace text; same formulas, long ones split into lines that fit a phone. Build: `src/tex.js` renders them at build time; other lessons unchanged.

## 2026-11-25
- Lesson 02 section 03: how a mate-pair library is made (circle, junction), a toy that follows the junction through a read, mate pairs against paired-end reads, and why assemblers use them for distance only. Section 01: the notes on mate pairs and on 50-N runs corrected.

## 2026-11-19
- Lesson 04 section 09: a viewer that reads PSMC (`.psmc`, also main run + bootstraps) and MSMC/MSMC2 (`.final.txt`) result files in the browser, draws several at once, rescales each file with its own mutation rate and generation time, and saves SVG, PNG and TSV.

## 2026-11-07
- Lesson 07 section 02: what `-g -3` does in the ssearch36 call, tested. Lesson 06 section 06: the two array numbers told apart. Lesson 09: tip letters marked as letters only.
- Lesson 03: the text no longer names who ran the tools on species A. Lesson 09 section 01: the Newick root and the tree counts now cite PHYLIP and OEIS instead of Wikipedia.
- Lesson 09 section 10: the polytomy test in the quartet toy, a topology weighting toy (Twisst) along three chromosomes, short notes on SVDquartets, QuIBL and per-gene likelihoods.
- Lesson 09 section 11: a Robinson-Foulds toy that measures how far apart two trees are.

## 2026-11-06
- New lesson 05 "Population History from Many Genomes" (8 sections) and lesson 08 "Searching Sequences" (11 sections).
- New lesson 09 "Building Phylogenetic Trees" (11 sections).
- Lesson 09 section 12: a workbench that follows one editable alignment through every tree method and kind of support.
- Lesson 09 section 10: an ABBA-BABA part with a toy (D, block jackknife, false alarms), and a toy that counts ASTRAL quartets on five species.
- Lesson 09 section 10: the KKSC test on retroposon insertions, with a toy. Sections 07 and 12: comparing whole trees with KH, SH and AU.
- Every lesson: a short nested page with the basics (`lessons/NN-slug/basics/`), six blocks with toys, linked from the top of the lesson.
- Lessons renumbered: methylation is now lesson 06 (`lessons/06-methylation/`), SINEs and satellites lesson 07
  (`lessons/07-sines-satellites/`). Old addresses of these two lessons no longer work.
- Lesson 04: coalescent theory from zero with an interactive Wright-Fisher display (s01); the principle of PSMC,
  population size versus timing and the role of recombination (s03); methods table extended, what becomes possible
  as data grows, and one display comparing how PSMC, MSMC, MSMC2 and SMC++ read the same ancestors (s05).

## 2026-11-01
- Lesson 04 "Population History from One Genome" (8 sections), lesson 05 "DNA Methylation from Long Reads" (7 sections)
  and lesson 06 "SINEs and Satellite DNA" (8 sections) published.
- All lessons: long words wrap instead of widening the page.

## 2026-10-31
- Licences: CC BY 4.0 for content, MIT for code; CITATION.cff.
- Lesson 02 "Genome Assembly" (13 sections) and lesson 03 "Repeats, Genes and ROH" (9 sections) published.
- Lesson sources moved into `src/` with one build script (`src/build.py`), a browser checker
  (`src/check.js`) and a section previewer (`src/preview.js`); each section keeps a `notes.md` with
  its sources.
- Previous/next lesson links and full breadcrumb on every lesson page.
- `docs/AUTHORING.md`: writing rules and the section file contract.
- Lesson 01: read coverage vs k-mer coverage (interactive), names analogy for the spectrum axes,
  N50/L50/Nx section with an interactive figure, redrawn k-mer/place/reads diagram.

## 2026-10-30
- Course site created; lesson 01 "Pre-Assembly Read Profiling".
