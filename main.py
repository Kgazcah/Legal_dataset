import pandas as pd
import ast
import re
from collections import Counter


df = pd.read_csv("data/dataset.csv")

non_vio = (df['class'] == '[]').sum()
print("Dataset description: \n The European Court of Human Rights (ECtHR) hears allegations that a state has breached human rights provisions \n of the European Convention of Human Rights (ECHR). For each case, the dataset provides a list of factual paragraphs (facts) \n from the case description. Each case is mapped to articles of the ECHR that were violated (if any).")
print("Non-violated allegations:", non_vio)
print("Violated allegations:", df.shape[0]-non_vio)
print(df.head())
# print("Example of an allegation: ", df['text'][0])

def safe_literal_eval(x):
    if isinstance(x, str):
        x = re.sub(r'\[(\d+)\s+(\d+)\]', r'[\1, \2]', x)
        try:
            return ast.literal_eval(x)
        except Exception:
            return x 
            print("falló")
    return x

df['class'] = df['class'].apply(safe_literal_eval)

# Aplanar la lista y convertir todo a enteros, ignorando valores <= 0
all_articles = []
for sublist in df['class']:
    for item in sublist:
        try:
            val = int(item)
            if val > 0:
                all_articles.append(val)
        except ValueError:
            pass

unique_articles = sorted(set(all_articles))

print("Artículos únicos:", unique_articles)
print("Cantidad de artículos únicos:", len(unique_articles))

# Contar cuántas veces aparece cada artículo
article_counts = Counter(all_articles)

# Mostrar resultados ordenados por artículo
for article, count in sorted(article_counts.items()):
    print(f"Artículo {article}: {count} veces")