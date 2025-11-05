import pandas as pd
import ast
import re


df = pd.read_csv("data/dataset.csv")

num_vacios = (df['labels'] == '[]').sum()
print("Dataset description: The European Court of Human Rights (ECtHR) hears allegations that a state has breached human rights provisions of the European Convention of Human Rights (ECHR). For each case, the dataset provides a list of factual paragraphs (facts) from the case description. Each case is mapped to articles of the ECHR that were violated (if any).")
print("Non-violated documents:", num_vacios)
print("Violated documents", df.shape[0]-num_vacios)


def safe_literal_eval(x):
    if isinstance(x, str):
        x = re.sub(r'\[(\d+)\s+(\d+)\]', r'[\1, \2]', x)
        try:
            return ast.literal_eval(x)
        except Exception:
            return x 
            print("falló")
    return x

df['labels'] = df['labels'].apply(safe_literal_eval)

print(df.head())

df.columns = ['text', 'class', 'split']
df.to_csv('data/full_dataset.csv', index=False)
df.drop('split', axis=1, inplace=True)
df.to_csv('data/dataset.csv', index=False)
print(df.head())