# 00_setup.R — Week 1, Biostat lane
# One-command environment setup + verification for Student B.
#
# Installs any missing package from the biostat/README.md list, loads each one,
# prints the observed versions, and proves the cross-lane parquet handoff works.
# Run it from the repo root:
#   Rscript biostat/R/00_setup.R
#
# Packages are installed from a *pinned* CRAN snapshot (see CRAN_SNAPSHOT below),
# not from a rolling mirror, so both students resolve the same versions. An
# environment that only works on one laptop fails the reproducibility self-check
# in docs/RUBRIC.md.
#
# Exits non-zero on any failure, so it doubles as a check.

# ---- Pinned CRAN snapshot ------------------------------------------------------
# Posit Package Manager serves dated snapshots of CRAN. Bump this date
# deliberately (and tell the other lane) rather than tracking CRAN HEAD.
CRAN_SNAPSHOT <- "https://packagemanager.posit.co/cran/2026-08-03"

required <- c(
  "tidyverse",   # data wrangling + ggplot2
  "gtsummary",   # Table 1 and regression tables
  "broom",       # tidy model output
  "car",         # regression diagnostics (VIF, etc.)
  "dagitty",     # causal DAGs
  "arrow",       # read the shared cleaned parquet
  "forestplot"   # odds-ratio forest plot
)

min_r_version <- "4.0.0"

failures <- character(0)
check <- function(condition, message) {
  if (!isTRUE(condition)) {
    failures <<- c(failures, message)
    cat(sprintf("  FAIL: %s\n", message))
  }
}

rule <- function(title) {
  cat(sprintf("\n---- %s %s\n", title, strrep("-", max(0, 74 - nchar(title)))))
}

# ---- R version ----------------------------------------------------------------
rule("R version")
cat(sprintf("  %s\n", R.version.string))
check(getRversion() >= min_r_version,
      sprintf("R %s or newer required, found %s", min_r_version, getRversion()))

# ---- Install missing packages --------------------------------------------------
rule("Packages")
cat(sprintf("  pinned snapshot: %s\n", CRAN_SNAPSHOT))

missing <- required[!vapply(required, requireNamespace, logical(1), quietly = TRUE)]
if (length(missing) > 0) {
  cat(sprintf("  installing %d missing package(s): %s\n",
              length(missing), paste(missing, collapse = ", ")))
  install.packages(missing, repos = CRAN_SNAPSHOT)
} else {
  cat("  all required packages already installed\n")
}

# ---- Load and report versions --------------------------------------------------
rule("Loaded package versions")
width <- max(nchar(required))
for (pkg in required) {
  ok <- suppressPackageStartupMessages(
    require(pkg, character.only = TRUE, quietly = TRUE)
  )
  if (ok) {
    cat(sprintf("  %-*s  %s\n", width, pkg, as.character(packageVersion(pkg))))
  } else {
    cat(sprintf("  %-*s  NOT AVAILABLE\n", width, pkg))
    failures <- c(failures, sprintf("package `%s` failed to install or load", pkg))
  }
}

# ---- Smoke test: the cross-lane parquet handoff --------------------------------
# The ML lane writes data/diabetes_clean.parquet with pyarrow and this lane reads
# it with arrow. Prove that round-trip works now rather than discovering it in
# Week 1. Written to a temp dir — never into data/.
rule("Smoke test: arrow parquet round-trip")
if (requireNamespace("arrow", quietly = TRUE)) {
  parquet_path <- file.path(tempdir(), "silent_signals_smoke.parquet")
  original <- data.frame(
    id = 1:3,
    hba1c = c(5.1, 6.4, 7.2),
    label = c("a", "b", "c"),
    stringsAsFactors = FALSE
  )

  round_tripped <- tryCatch({
    arrow::write_parquet(original, parquet_path)
    as.data.frame(arrow::read_parquet(parquet_path))
  }, error = function(e) {
    cat(sprintf("  ERROR: %s\n", conditionMessage(e)))
    NULL
  })

  if (is.null(round_tripped)) {
    failures <- c(failures, "arrow parquet round-trip raised an error")
  } else {
    cat(sprintf("  wrote + read back %d rows x %d cols\n",
                nrow(round_tripped), ncol(round_tripped)))
    check(isTRUE(all.equal(original, round_tripped)),
          "parquet round-trip did not return identical data")
    if (isTRUE(all.equal(original, round_tripped))) {
      cat("  round-trip is identical to the original\n")
    }
  }
  unlink(parquet_path)
} else {
  failures <- c(failures, "arrow unavailable - cannot verify the parquet handoff")
}

# ---- Session info --------------------------------------------------------------
rule("sessionInfo()")
print(sessionInfo())

# ---- Result --------------------------------------------------------------------
rule("Result")
if (length(failures) > 0) {
  cat(sprintf("  FAILED (%d check(s)):\n", length(failures)))
  for (message in failures) cat(sprintf("    - %s\n", message))
  quit(status = 1)
}

cat("  PASSED: R environment ready.\n")
