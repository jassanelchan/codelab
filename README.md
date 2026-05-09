# codelab

My bioinformatics code laboratory — scripts, pipelines, and notebooks for animal genetics and breeding research.

## Structure

```
codelab/
├── scripts/          # Standalone utility scripts
│   ├── python/       # Python scripts
│   ├── R/            # R scripts
│   └── shell/        # Bash/shell scripts
├── pipelines/        # Multi-step analysis workflows
│   ├── rnaseq/       # RNA-seq analysis
│   ├── gwas/         # GWAS analysis
│   └── genome_selection/  # Genomic selection
├── notebooks/        # Jupyter/Rmd notebooks
├── utils/            # Reusable helper functions
├── data/             # Reference files (GTF, BED, small metadata)
└── environment/      # Conda environment YAML files
```

## Setup

```bash
# Create conda environment from YAML
conda env create -f environment/bioinfo.yml

# Or install core tools
conda install -c bioconda samtools bwa gatk4 bcftools fastqc multiqc
```
