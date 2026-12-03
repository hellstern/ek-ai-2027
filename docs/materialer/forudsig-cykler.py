# Forudsig, hvor mange cykler Byens Cykler lejer ud pr. dag
# Skrevet af Claude ud fra en prompt på almindeligt dansk.
# Læs koden som en opskrift: fem trin, ét afsnit pr. trin.

import pandas as pd
from sklearn.tree import DecisionTreeRegressor
from sklearn.metrics import mean_absolute_error

# TRIN 1: Hent data (to års udlejning, én række pr. dag)
data = pd.read_csv("byens-cykler-udlejning.csv", parse_dates=["dato"])
X = pd.get_dummies(data[["ugedag", "temperatur", "regn", "helligdag"]])
y = data["udlejede_cykler"]

# TRIN 2: Del data i to. Modellen lærer af 2024 og testes på 2025,
# som den aldrig har set. Det er sådan, den skal bruges i virkeligheden.
lær = data["dato"].dt.year == 2024
test = data["dato"].dt.year == 2025

# TRIN 3: Den simple løsning uden machine learning:
# gæt på gennemsnittet for ugedagen i 2024
snit = data[lær].groupby("ugedag")["udlejede_cykler"].mean()
gæt_simpel = data[test]["ugedag"].map(snit)

# TRIN 4: Træn to modeller
# A: et træ uden grænser, som kan lære data udenad
# B: et træ, der kun må stille fem spørgsmål i træk
model_a = DecisionTreeRegressor(random_state=1).fit(X[lær], y[lær])
model_b = DecisionTreeRegressor(max_depth=5, random_state=1).fit(X[lær], y[lær])

# TRIN 5: Hvor meget rammer vi ved siden af i gennemsnit?
print("Gennemsnitlig fejl i antal cykler pr. dag")
print("                          Data den har set   Nye data (2025)")
print(f"Simpel regel (ugedag)     {mean_absolute_error(y[lær], data[lær]['ugedag'].map(snit)):>10.1f}   {mean_absolute_error(y[test], gæt_simpel):>14.1f}")
for navn, m in [("Model A (lærer udenad)", model_a), ("Model B (holdt i ave)", model_b)]:
    print(f"{navn:<26}{mean_absolute_error(y[lær], m.predict(X[lær])):>10.1f}   {mean_absolute_error(y[test], m.predict(X[test])):>14.1f}")

# Hvad siger model B om en solskinslørdag på 18 grader?
ny_dag = pd.DataFrame([{"ugedag": "lørdag", "temperatur": 18.0, "regn": "nej", "helligdag": "nej"}])
ny_dag = pd.get_dummies(ny_dag).reindex(columns=X.columns, fill_value=False)
print(f"\nForudsigelse for en solskinslørdag på 18 grader: {model_b.predict(ny_dag)[0]:.0f} cykler")
