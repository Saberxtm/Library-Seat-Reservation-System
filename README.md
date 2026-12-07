# Overleaf report

Upload overleaf-complete.zip as a new Overleaf project. Select main.tex and use XeLaTeX. Local compilation uses Tectonic/XeTeX. Upload all files: main.tex now includes body.tex, environment.tex, results.tex, and results_plot.tex.

The original title is preserved: Adaptive Load Balancing for Distributed Video Processing. The layout has 12-point single-column text, a cover page, navy headings, and separate pages for major sections.

The report covers the C/MPI implementation, article attribution, algorithms, experimental protocol, actual local pilot measurements, limitations, and reproduction commands. Results come from 54 runs on one WSL laptop, not multiple physical computers. No heterogeneous cluster speedup is claimed.

The tables and plot source are generated from CSV data by prototype/analyze_results.py. measurement_source.txt records the run location and source-code hash. Only cited bibliography entries are printed. The prior progress package is retained separately in the workspace.

Development with AI assistance is disclosed. The team must understand and verify the code and report. ARTICLE_AND_PROJECT_GUIDE.md explains the supplied papers and identifies the exact differences between their methods and this implementation.
