import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import streamlit as st
import ui, database

ui.setup("Dashboard")
st.title("Dashboard")
s = database.stats(ui.uid())
c = st.columns(4)
c[0].metric("Total scans", s["total"]); c[1].metric("High risk", s["High"]); c[2].metric("Medium risk", s["Medium"]); c[3].metric("Low risk", s["Low"])
st.subheader("Scams you have scanned, by category")
if s["categories"]: st.bar_chart(s["categories"], color="#22d3ee")
else: st.info("No scans yet. Start with the Scam Analyzer page.")
st.page_link("pages/2_Scam_Analyzer.py", label="Scan suspicious content", icon="🛡️")
st.page_link("pages/3_Analysis_History.py", label="View my history", icon="🕘")
for col, (t, b) in zip(st.columns(3), [("AI analysis", "Gemini reads the content and explains the warning signs."), ("Web verification", "Tavily searches the web for reports about the sender or site."), ("Built-in checks", "Rules catch pressure phrases and risky link patterns.")]):
    with col: ui.card(t, b)
