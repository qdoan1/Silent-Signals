# 00_verify_data.R — Week 1, Biostat lane
# Independent verification of the raw Kaggle CSV, before any analysis.
#
# Verification only: this script reads the raw file and asserts its shape,
# completeness and category levels. It never cleans, recodes, drops or imputes
# anything, and it writes nothing. Download the CSV first (see data/README.md).
#
# The ML lane runs the same checks independently in ml/src/verify_data.py — both
# must report identical facts. Run this one with:
#   Rscript biostat/R/00_verify_data.R
#   Rscript biostat/R/00_verify_data.R path/to/diabetes_prediction_dataset.csv
#
# `smoking_history == "No Info"` is an *unknown* marker, not a smoking status
# (see dictionary/data_dictionary.md) — it is reported verbatim, never collapsed.

expected_rows <- 100000L
expected_cols <- 9L
categorical_columns <- c("gender", "smoking_history")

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

# ---- Load raw data ------------------------------------------------------------
args <- commandArgs(trailingOnly = TRUE)
data_path <- if (length(args) >= 1) args[1] else "data/diabetes_prediction_dataset.csv"
if (!file.exists(data_path)) {
  stop(paste("Missing", data_path, "- download it first (see data/README.md)."))
}

cat(sprintf("Verifying %s\n", data_path))

# check.names = FALSE keeps column names verbatim; na.strings matches the
# Python lane so both count missingness the same way.
df <- read.csv(
  data_path,
  stringsAsFactors = FALSE,
  check.names = FALSE,
  na.strings = c("NA", "")
)

# ---- SHA-256 ------------------------------------------------------------------
rule("SHA-256")
checksum <- if (requireNamespace("digest", quietly = TRUE)) {
  digest::digest(data_path, algo = "sha256", file = TRUE)
} else {
  # Fall back to the system tool rather than a weaker hash.
  sub("\\s.*$", "", system2("shasum", c("-a", "256", data_path), stdout = TRUE))
}
cat(sprintf("  %s\n", checksum))
cat(sprintf("  reproduce: shasum -a 256 %s\n", data_path))

# ---- Shape --------------------------------------------------------------------
rule("Shape")
n_rows <- nrow(df)
n_cols <- ncol(df)
cat(sprintf("  rows: %s    columns: %d\n", format(n_rows, big.mark = ","), n_cols))
check(n_rows == expected_rows,
      sprintf("expected %s rows, found %s",
              format(expected_rows, big.mark = ","), format(n_rows, big.mark = ",")))
check(n_cols == expected_cols,
      sprintf("expected %d columns, found %d", expected_cols, n_cols))

cat("  columns in file order:\n")
for (i in seq_along(names(df))) {
  cat(sprintf("    %d. %s\n", i, names(df)[i]))
}

width <- max(nchar(names(df)))

# ---- Missing values -----------------------------------------------------------
rule("Missing values per column")
missing <- colSums(is.na(df))
for (name in names(missing)) {
  cat(sprintf("  %-*s  %d\n", width, name, missing[[name]]))
}
check(all(missing == 0),
      sprintf("expected zero missing values, found: %s",
              paste(sprintf("%s=%d", names(missing)[missing > 0], missing[missing > 0]),
                    collapse = ", ")))

# ---- Class per column ---------------------------------------------------------
rule("Class per column")
for (name in names(df)) {
  cat(sprintf("  %-*s  %s\n", width, name, paste(class(df[[name]]), collapse = "/")))
}

# ---- Categorical levels, verbatim ---------------------------------------------
for (column in categorical_columns) {
  rule(sprintf("Observed levels of `%s` (verbatim)", column))
  check(column %in% names(df), sprintf("expected a `%s` column", column))
  if (!column %in% names(df)) next

  values <- df[[column]]
  # unique() keeps first-seen file order — no sorting, no case folding, no
  # relabelling, so "No Info" and any casing quirks stay visible.
  levels_observed <- unique(values)
  counts <- vapply(levels_observed, function(l) sum(values == l), integer(1))

  level_width <- max(nchar(sprintf('"%s"', levels_observed)))
  for (i in seq_along(levels_observed)) {
    cat(sprintf('  %-*s  %7s\n', level_width,
                sprintf('"%s"', levels_observed[i]),
                format(counts[i], big.mark = ",")))
  }
  cat(sprintf("  (%d distinct levels)\n", length(levels_observed)))
}

if ("smoking_history" %in% names(df)) {
  cat('\n  NOTE: "No Info" is an UNKNOWN marker, not a smoking status.\n')
  cat("        Never silently collapse it into `never`.\n")
}

# ---- Result -------------------------------------------------------------------
rule("Result")
if (length(failures) > 0) {
  cat(sprintf("  FAILED (%d check(s)):\n", length(failures)))
  for (message in failures) cat(sprintf("    - %s\n", message))
  quit(status = 1)
}

cat("  PASSED: all assertions hold.\n")
