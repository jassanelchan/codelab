#!/usr/bin/env Rscript
#' Template for bioinformatics R scripts

library(argparse)

parser <- ArgumentParser(description = "Script description")
parser$add_argument("input", help = "Input file path")
parser$add_argument("-o", "--output", default = "output.txt", help = "Output file path")
args <- parser$parse_args()

message("Processing: ", args$input)
# Your analysis logic here
