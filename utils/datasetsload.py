from datasets import load_dataset
import pandas as pd

# 1. Cargar el dataset completo
dataset = load_dataset("coastalcph/lex_glue", "ecthr_a")

# 2. Convertir cada split a DataFrame
df_train = dataset["train"].to_pandas()
df_test = dataset["test"].to_pandas()
df_val = dataset["validation"].to_pandas()

# 3. Agregar una columna que indique el split de origen
df_train["split"] = "train"
print(df_train.head())
print(df_train.shape)
exit()
df_train.to_csv("train.csv", index=False, encoding='utf-8')
df_test["split"] = "test"
df_val["split"] = "validation"

# 4. Unir todos los DataFrames
df_all = pd.concat([df_train, df_test, df_val], ignore_index=True)

# 5. Exportar a CSV
df_all.to_csv("ecthr_a_all.csv", index=False, encoding="utf-8")

print("✅ Archivo CSV guardado como 'ecthr_a_all.csv'")
print("Tamaño total:", len(df_all))
print("Columnas:", list(df_all.columns))
