import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import streamlit as st
import ui, database

ui.setup("History")
st.title("Analysis History")
c1, c2 = st.columns([3, 1])
q = c1.text_input("Search your past scans", key="hq"); lv = c2.selectbox("Risk level", ["All", "Low", "Medium", "High"], key="hl")
rows = database.list_analyses(ui.uid(), q, lv)
if not rows: st.info("No matching records. Scans you run appear here.")
for r in rows:
    icon = {"Low": "🟢", "Medium": "🟠", "High": "🔴"}[r["risk_level"]]
    with st.expander(f"{icon} {r['created_at']}  |  {r['risk_level']} ({r['risk_score']})  |  {r['category']}  |  {r['kind']}"):
        st.markdown("**Submitted content (saved with long numbers hidden)**"); st.text(r["content"][:600])
        if st.toggle("Show complete analysis", key=f"v{r['id']}"): ui.show_result(r["result"])
        if st.button("Delete this record", key=f"d{r['id']}"):
            database.delete_analysis(ui.uid(), r["id"]); st.rerun()
