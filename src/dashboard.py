import streamlit as st
import pandas as pd
from evaluator import evaluate


st.title("Global PMO Dashboard")

results = evaluate()

df = pd.DataFrame(results)

st.dataframe(df)

st.subheader("Risk Distribution")

st.bar_chart(df["score"])

st.subheader("AI Risk Insights")

for r in results:

    st.markdown(f"### {r['project']}")
    st.write("Risk Level:", r["risk_level"])
    st.write(r["explanation"])