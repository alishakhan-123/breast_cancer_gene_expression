import pandas as pd
data={
    "gene":["TP53", "BRCA1","EGFR","MYC"],
    "tumor":[8.2,5.1,9.4,10.2],
    "normal":[4.1,5.0,3.2,4.5]
}
df= pd.DataFrame(data)
df["fold_change"]= df["tumor"]/ df["normal"]
print(df)