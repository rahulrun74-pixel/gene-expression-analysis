import pandas as pd
import matplotlib.pyplot as plt
import os

# ==========================================
# 1. LOAD CSV FILE
# ==========================================

file_path = "data/expression.csv"

df = pd.read_csv(file_path)

print("\n===== DATASET INFORMATION =====")
print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())


# ==========================================
# 2. FIND GENE COLUMN
# ==========================================

possible_gene_columns = [
    "gene",
    "Gene",
    "gene_id",
    "Gene_ID",
    "gene_name",
    "Gene_Name",
    "symbol",
    "Symbol"
]

gene_column = None

for column in possible_gene_columns:
    if column in df.columns:
        gene_column = column
        break

if gene_column is None:
    print("\nERROR: Gene column not found.")
    print("Available columns:", df.columns.tolist())
    print("Please rename the gene column to 'Gene'.")
    exit()

print("\nGene column:", gene_column)


# ==========================================
# 3. FIND EXPRESSION COLUMNS
# ==========================================

# Select numeric columns
numeric_columns = df.select_dtypes(include="number").columns.tolist()

# Remove obvious non-expression columns
exclude_columns = [
    "id",
    "ID",
    "gene_id",
    "Gene_ID"
]

expression_columns = [
    col for col in numeric_columns
    if col != gene_column and col not in exclude_columns
]

if len(expression_columns) == 0:
    print("\nERROR: No numeric expression columns found.")
    exit()

print("\nExpression columns:")
print(expression_columns)


# ==========================================
# 4. CALCULATE MEAN EXPRESSION
# ==========================================

df["Mean_Expression"] = df[expression_columns].mean(axis=1)


# ==========================================
# 5. FIND TOP 10 GENES
# ==========================================

top10 = (
    df[[gene_column, "Mean_Expression"]]
    .dropna(subset=[gene_column, "Mean_Expression"])
    .sort_values(
        by="Mean_Expression",
        ascending=False
    )
    .head(10)
)

if top10.empty:
    raise SystemExit("No rows have both a gene identifier and expression data.")

# Rename columns for clean output
top10.columns = ["Gene", "Mean_Expression"]

print("\n================================")
print("TOP 10 MOST EXPRESSED GENES")
print("================================")

print(top10.to_string(index=False))


# ==========================================
# 6. SAVE RESULTS
# ==========================================

os.makedirs("results", exist_ok=True)

top10.to_csv(
    "results/top_10_genes.csv",
    index=False
)

print("\nResults saved to:")
print("results/top_10_genes.csv")


# ==========================================
# 7. CREATE BAR CHART
# ==========================================

plt.figure(figsize=(10, 6))

plt.bar(
    top10["Gene"],
    top10["Mean_Expression"]
)

plt.xlabel("Gene")
plt.ylabel("Mean Expression")
plt.title("Top 10 Most Highly Expressed Genes")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    "results/top_10_genes.png",
    dpi=300
)

plt.show()

print("\nChart saved to:")
print("results/top_10_genes.png")


# ==========================================
# 8. SIMPLE INTERPRETATION
# ==========================================

highest_gene = top10.iloc[0]["Gene"]
highest_expression = top10.iloc[0]["Mean_Expression"]

print("\n===== INTERPRETATION =====")

print(
    f"The most highly expressed gene is "
    f"{highest_gene} with a mean expression "
    f"value of {highest_expression:.2f}."
)

print(
    "The top 10 genes were identified by "
    "calculating the mean expression across "
    "the available numeric expression columns "
    "and ranking the genes in descending order."
)