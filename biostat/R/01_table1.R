# 01_table1.R — Week 1, Biostat lane
# Table 1 (diabetic vs. non-diabetic) + prevalence by subgroup.
#
# Reads the shared cleaned dataset produced by the ML lane's pipeline so both
# lanes analyse identical ground truth. Regenerate it with:
#   python ml/src/data_pipeline.py --raw data/diabetes_prediction_dataset.csv \
#                                  --out data/diabetes_clean.parquet

library(tidyverse)
library(gtsummary)
library(arrow)

# ---- Load shared cleaned data -------------------------------------------------
data_path <- "data/diabetes_clean.parquet"
if (!file.exists(data_path)) {
  stop(paste("Missing", data_path, "- run the ML pipeline first (see data/README.md)."))
}
df <- read_parquet(data_path)

# ---- Derived variables (confirm cut points in the data dictionary) ------------
df <- df %>%
  mutate(
    diabetes = factor(diabetes, levels = c(0, 1), labels = c("No", "Yes")),
    age_band = cut(age,
      breaks = c(-Inf, 30, 45, 60, Inf),
      labels = c("<30", "30-44", "45-59", "60+")
    ),
    bmi_category = cut(bmi,
      breaks = c(-Inf, 18.5, 25, 30, Inf),
      labels = c("Underweight", "Normal", "Overweight", "Obese")
    )
  )

# ---- Table 1: compare diabetic vs. non-diabetic groups ------------------------
table1 <- df %>%
  select(diabetes, gender, age, age_band, bmi, bmi_category,
         hypertension, heart_disease, smoking_history,
         HbA1c_level, blood_glucose_level) %>%
  tbl_summary(
    by = diabetes,
    missing = "ifany"
  ) %>%
  add_p() %>%
  add_overall() %>%
  bold_labels()

print(table1)

# ---- Prevalence overall and by subgroup ---------------------------------------
overall_prevalence <- mean(df$diabetes == "Yes")
cat(sprintf("\nOverall diabetes prevalence: %.1f%%\n", 100 * overall_prevalence))

prevalence_by <- function(data, group) {
  data %>%
    group_by({{ group }}) %>%
    summarise(
      n = n(),
      cases = sum(diabetes == "Yes"),
      prevalence = mean(diabetes == "Yes"),
      .groups = "drop"
    )
}

cat("\nPrevalence by sex:\n");     print(prevalence_by(df, gender))
cat("\nPrevalence by age band:\n"); print(prevalence_by(df, age_band))
cat("\nPrevalence by smoking:\n");  print(prevalence_by(df, smoking_history))

# ---- Export -------------------------------------------------------------------
# gtsummary::as_gt(table1) %>% gt::gtsave("figures/table1.png")
