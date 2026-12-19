import streamlit as st
import ui, database

ui.setup("Home")
st.markdown('<div class="hero"><h1>Welcome to ScamShield</h1><p>Think Before You Click. Stay Safe with ScamShield.</p></div>', unsafe_allow_html=True)
st.write("Paste a suspicious message, link, payment request or screenshot. ScamShield checks it with AI and the web, then tells you how risky it looks and what to do next.")
st.page_link("pages/2_Scam_Analyzer.py", label="Scan suspicious content", icon="🛡️")
s = database.stats(ui.uid())
c = st.columns(4)
c[0].metric("Scans completed", s["total"]); c[1].metric("High risk", s["High"]); c[2].metric("Medium risk", s["Medium"]); c[3].metric("Low risk", s["Low"])
st.subheader("What you can check")
f = [("Messages and emails", "Spot phishing, fake rewards and bank or OTP tricks."), ("Links", "See why a web address looks suspicious before you open it."),
     ("Screenshots", "Upload a picture and we read the text for you."), ("Payment requests", "Check UPI IDs and payment demands before you pay.")]
for col, (t, b) in zip(st.columns(4), f):
    with col: ui.card(t, b)
st.subheader("Stay safe")
for t in ["Never share an OTP, PIN or CVV with anyone, even a bank employee.", "Real organizations do not demand money to release a prize or refund.",
          "Do not click links in unexpected messages. Open the official app or website yourself.", "If it feels urgent, slow down. Pressure is a scammer's main tool."]:
    st.info(t)
