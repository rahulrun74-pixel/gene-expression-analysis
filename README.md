# Gene Expression Analysis

## Overview

This project analyzes a gene expression CSV dataset using Python and identifies the top 10 most highly expressed genes.

The analysis calculates the mean expression level across available samples, ranks the genes, and generates a visualization of the top 10 genes.

## Objective

The main objective of this project is to:

- Load a gene expression CSV file
- Identify gene and expression columns
- Calculate mean gene expression
- Find the top 10 highly expressed genes
- Generate a bar chart
- Save the analysis results

## Technologies Used

- Python
- Pandas
- Matplotlib
- VS Code
- Git
- GitHub

## Project Structure

```text
gene-expression-analysis/
│
├── gene_expression_analysis.py
├── requirements.txt
├── README.md
├── LICENSE
│
├── data/
│   └── expression.csv
│
└── results/
    ├── top_10_genes.csv
    └── top_10_genes.png
Dataset

The input dataset is a gene expression CSV file.

The expected format is:

Gene,Sample1,Sample2,Sample3
TP53,500,600,550
EGFR,800,750,900
MYC,1200,1100,1300
BRCA1,400,450,420

The script can calculate the mean expression across multiple sample columns.

Methodology

The analysis follows these steps:

Load the CSV file using Pandas.
Inspect the dataset and its columns.
Identify the gene column.
Identify numerical expression/sample columns.
Calculate the mean expression for each gene.
Sort genes from highest to lowest expression.
Select the top 10 genes.
Save the results as a CSV file.
Generate a bar chart showing the top 10 genes.
How to Run
1. Clone the repository
git clone https://github.com/rahulrun74-pixel/gene-expression-analysis.git
2. Open the project
cd gene-expression-analysis
3. Install required packages
pip install -r requirements.txt
4. Add the dataset

Place your CSV file inside:

data/expression.csv
5. Run the Python script
python gene_expression_analysis.py
Output

After running the program, two output files are generated:

Top 10 genes
results/top_10_genes.csv

This file contains the top 10 most highly expressed genes and their mean expression values.

Visualization
results/top_10_genes.png

This image contains a bar chart showing the top 10 expressed genes.

Example Result
Rank	Gene	Mean Expression
1	MALAT1	17600
2	GAPDH	15100
3	ACTB	14700
4	RPLP0	13100
5	B2M	11900
6	RPL13A	10800
7	EEF1A1	10100
8	HPRT1	8400
9	GUSB	7900
10	TBP	7300

The example values above are for demonstration. The actual results will depend on the CSV dataset provided.

Interpretation

The genes are ranked according to their mean expression levels across the available samples.

The gene with the highest mean expression is considered the most highly expressed gene in the dataset.

The generated visualization provides an easy way to compare expression levels among the top 10 genes.

Future Improvements

This project can be extended to include:

Differential gene expression analysis
Heatmap visualization
Data normalization
PCA analysis
Gene ontology analysis
Pathway enrichment analysis
Statistical analysis
Author

Rahul