"""
Helper script that fits the three logistic-regression models needed for
Part 2(a) of the BUAN304 ScaleneWorks case and prints the coefficient
tables. The output of this script is what is hard-coded into column D of
the "P2a_LogReg" sheet (rows 36-42) of the workbook
Scaleneworks_BUAN304_Endterm.xlsx.

Excel does not have a native maximum-likelihood
solver for logistic regression. LINEST returns OLS estimates only. 
I therefore computed the seven logistic-regression coefficients in
Python.
"""

import sys
import pandas as pd
import numpy as np
import statsmodels.api as sm

SRC = sys.argv[1] if len(sys.argv) > 1 else "ScaleneExamDataSet.xlsx"


def main():
    df = pd.read_excel(SRC, sheet_name="Data")
    print(f"Loaded {len(df)} rows from {SRC}")

    # Drop rows with any blank values (per case instructions, Part 2 (a))
    df = df.dropna().reset_index(drop=True)
    print(f"After dropping blanks: {len(df)} rows")

    # Target: 1 = Renege (Not Joined), 0 = Joined
    df["Renege"] = (df["Status"] == "Not Joined").astype(int)
    print(f"Renege rate in clean data: {df['Renege'].mean():.4f}")

    # Encode binary predictors as 0/1
    df["DOJ_Ext"]   = (df["DOJ Extended"] == "Yes").astype(int)
    df["Bonus"]     = (df["Joining Bonus"] == "Yes").astype(int)
    df["Relocate"]  = (df["Candidate relocate actual"] == "Yes").astype(int)
    df["Gender_M"]  = (df["Gender"] == "Male").astype(int)

    cont = ["Duration to accept offer", "Notice period",
            "Pecent hike expected in CTC", "Percent hike offered in CTC",
            "Rex", "Age"]
    binary = ["DOJ_Ext", "Bonus", "Relocate", "Gender_M"]

    y = df["Renege"]

    def fit_and_print(name, predictors):
        X = sm.add_constant(df[predictors])
        m = sm.Logit(y, X).fit(disp=0)
        print(f"\n========== {name} ==========")
        print(m.summary())
        return m

    # Model 1 — continuous only
    fit_and_print("Model 1: continuous predictors only", cont)

    # Model 2 — binary only
    fit_and_print("Model 2: binary predictors only", binary)

    # Combined and final selection
    all_pred = cont + binary
    m3 = fit_and_print("Model 3: all predictors combined", all_pred)

    # Drop insignificant variables (p >= 0.05) and Relocate (perfect separation)
    sig = [v for v in all_pred
           if (m3.pvalues[v] < 0.05) and (v != "Relocate")]
    print(f"\nSignificant predictors retained for final model: {sig}")

    final = fit_and_print("Final model — significant predictors only", sig)

    # Print coefficient values in a copy-paste-ready format
    print("\n" + "=" * 60)
    print("FINAL COEFFICIENTS — paste these into P2a_LogReg!D36:D42")
    print("=" * 60)
    print(f"{'Variable':<30s} {'beta':>12s} {'SE':>12s} {'p':>12s}")
    for var in final.params.index:
        print(f"{var:<30s} {final.params[var]:>12.6f} "
              f"{final.bse[var]:>12.6f} {final.pvalues[var]:>12.6f}")


if __name__ == "__main__":
    main()
