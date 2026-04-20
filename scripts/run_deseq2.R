#!/usr/bin/env Rscript

suppressPackageStartupMessages({
  if (!requireNamespace("DESeq2", quietly = TRUE)) {
    stop("Package 'DESeq2' is required but not installed.", call. = FALSE)
  }
})

read_delim_guess <- function(path) {
  lower <- tolower(path)
  if (endsWith(lower, ".csv")) {
    return(read.csv(path, check.names = FALSE, stringsAsFactors = FALSE))
  }
  read.delim(path, check.names = FALSE, stringsAsFactors = FALSE)
}

prepare_counts <- function(df) {
  if (ncol(df) < 2) {
    stop("Counts table must contain at least one identifier column and one sample column.", call. = FALSE)
  }
  first_col <- df[[1]]
  remaining <- df[-1]

  if (is.character(first_col) || is.factor(first_col)) {
    rownames(remaining) <- make.unique(as.character(first_col))
    df <- remaining
  }

  count_matrix <- as.matrix(df)
  storage.mode(count_matrix) <- "numeric"

  if (any(is.na(count_matrix))) {
    stop("Counts matrix contains NA values.", call. = FALSE)
  }
  if (any(count_matrix < 0)) {
    stop("Counts matrix contains negative values.", call. = FALSE)
  }
  if (any(abs(count_matrix - round(count_matrix)) > 1e-8)) {
    stop("DESeq2 expects raw integer counts; non-integer values were detected.", call. = FALSE)
  }

  mode(count_matrix) <- "integer"
  count_matrix
}

prepare_metadata <- function(df, sample_names) {
  if (all(sample_names %in% rownames(df))) {
    return(df[sample_names, , drop = FALSE])
  }

  if (ncol(df) < 1) {
    stop("Metadata table has no columns.", call. = FALSE)
  }

  first_col <- as.character(df[[1]])
  if (length(unique(first_col)) == length(first_col)) {
    rownames(df) <- first_col
    df <- df[-1]
  }

  missing_samples <- setdiff(sample_names, rownames(df))
  extra_samples <- setdiff(rownames(df), sample_names)

  if (length(missing_samples) > 0) {
    stop(
      sprintf(
        "Metadata is missing sample IDs: %s",
        paste(missing_samples, collapse = ", ")
      ),
      call. = FALSE
    )
  }

  if (length(extra_samples) > 0) {
    message(sprintf("Metadata has extra sample rows that will be ignored: %s", paste(extra_samples, collapse = ", ")))
  }

  df[sample_names, , drop = FALSE]
}

write_summary <- function(path, design_arg, contrast_arg, result_df, normalized_counts) {
  sig <- result_df[!is.na(result_df$padj) & result_df$padj < 0.05, , drop = FALSE]
  lines <- c(
    paste("design:", design_arg),
    paste("contrast:", contrast_arg),
    paste("genes_tested:", nrow(result_df)),
    paste("significant_padj_lt_0.05:", nrow(sig)),
    paste("normalized_count_matrix_dim:", paste(dim(normalized_counts), collapse = " x "))
  )
  writeLines(lines, con = path)
}

main <- function() {
  args <- commandArgs(trailingOnly = TRUE)
  if (length(args) != 5) {
    stop(
      "Usage: run_deseq2.R <counts.tsv|csv> <metadata.tsv|csv> '<design>' '<contrast>' <outdir>",
      call. = FALSE
    )
  }

  counts_path <- normalizePath(args[[1]], mustWork = TRUE)
  metadata_path <- normalizePath(args[[2]], mustWork = TRUE)
  design_arg <- args[[3]]
  contrast_arg <- args[[4]]
  outdir <- normalizePath(args[[5]], mustWork = FALSE)

  dir.create(outdir, recursive = TRUE, showWarnings = FALSE)

  counts_df <- read_delim_guess(counts_path)
  metadata_df <- read_delim_guess(metadata_path)
  count_matrix <- prepare_counts(counts_df)
  metadata_df <- prepare_metadata(metadata_df, colnames(count_matrix))

  design_formula <- as.formula(design_arg)
  contrast_parts <- trimws(strsplit(contrast_arg, ",", fixed = TRUE)[[1]])
  if (length(contrast_parts) != 3) {
    stop("Contrast must have exactly three comma-separated values: factor,test,reference.", call. = FALSE)
  }

  dds <- DESeq2::DESeqDataSetFromMatrix(
    countData = count_matrix,
    colData = metadata_df,
    design = design_formula
  )

  keep <- rowSums(DESeq2::counts(dds)) >= 10
  dds <- dds[keep, ]
  dds <- DESeq2::DESeq(dds)

  results_df <- as.data.frame(DESeq2::results(dds, contrast = contrast_parts))
  results_df$gene <- rownames(results_df)
  results_df <- results_df[, c("gene", setdiff(colnames(results_df), "gene"))]
  results_df <- results_df[order(results_df$padj, na.last = TRUE), , drop = FALSE]

  normalized_counts <- as.data.frame(DESeq2::counts(dds, normalized = TRUE))
  normalized_counts$gene <- rownames(normalized_counts)
  normalized_counts <- normalized_counts[, c("gene", setdiff(colnames(normalized_counts), "gene"))]

  results_path <- file.path(outdir, "deseq2_results.tsv")
  significant_path <- file.path(outdir, "deseq2_results_significant.tsv")
  normalized_path <- file.path(outdir, "normalized_counts.tsv")
  summary_path <- file.path(outdir, "deseq2_summary.txt")
  session_path <- file.path(outdir, "session_info.txt")
  ma_plot_path <- file.path(outdir, "deseq2_ma_plot.pdf")

  write.table(results_df, file = results_path, sep = "\t", quote = FALSE, row.names = FALSE)

  significant_df <- subset(results_df, !is.na(padj) & padj < 0.05)
  write.table(significant_df, file = significant_path, sep = "\t", quote = FALSE, row.names = FALSE)

  write.table(normalized_counts, file = normalized_path, sep = "\t", quote = FALSE, row.names = FALSE)
  write_summary(summary_path, design_arg, contrast_arg, results_df, normalized_counts)

  pdf(ma_plot_path)
  DESeq2::plotMA(DESeq2::results(dds, contrast = contrast_parts), main = "DESeq2 MA plot")
  dev.off()

  writeLines(utils::capture.output(sessionInfo()), con = session_path)

  cat(
    paste(
      "DESeq2 analysis completed.",
      paste("results:", results_path),
      paste("significant:", significant_path),
      paste("normalized_counts:", normalized_path),
      paste("summary:", summary_path),
      paste("ma_plot:", ma_plot_path),
      sep = "\n"
    )
  )
}

main()
