import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import streamlit as st
import ui, analyzer, ocr_service
from urllib.parse import urlparse

ui.setup("Scam Analyzer")
st.title("Scam Analyzer")
st.caption("Links are never opened. Your content is treated as untrusted text. Long digit strings are hidden before saving.")

def run(kind, text):
    try:
        with st.spinner("Analyzing. This can take up to a minute..."):
            st.session_state["last"] = analyzer.analyze(kind, text, ui.uid())
    except analyzer.ConfigError as e: st.error(f"Configuration error: {e}")
    except (ValueError, analyzer.ServiceError) as e: st.error(str(e))
    except Exception as e: st.error(f"Unexpected error: {type(e).__name__}. Please try again.")

t1, t2, t3, t4 = st.tabs(["Message or email", "Link (URL)", "Screenshot", "Payment request"])
with t1:
    msg = st.text_area("Paste the SMS or email text", height=200, max_chars=8000, key="msg")
    if st.button("Analyze message", key="b1"): run("SMS/Email text", msg)
with t2:
    url = st.text_input("Paste the suspicious link", key="url").strip()
    if st.button("Analyze link", key="b2"):
        p = urlparse(url if "://" in url else "http://" + url)
        if p.scheme not in ("http", "https") or not p.hostname or "." not in p.hostname: st.error("Please enter a valid web address, like example.com/page.")
        else: run("URL", url)
with t3:
    up = st.file_uploader("Upload a screenshot (PNG or JPG, up to 5 MB)", type=["png", "jpg", "jpeg"], key="up")
    if up: st.image(up, width=300)
    if st.button("Read and analyze screenshot", key="b3"):
        if not up: st.error("Please upload a screenshot first.")
        else:
            try:
                with st.spinner("Reading text from the image..."): txt = ocr_service.extract_text(up.getvalue())
                with st.expander("Text found in the screenshot"): st.text(txt)
                run("Screenshot text (OCR)", txt)
            except ocr_service.OCRError as e: st.error(str(e))
with t4:
    payee = st.text_input("Who is asking for money? (name, UPI ID, account or phone)", key="py")
    amt = st.text_input("Amount requested", key="am")
    how = st.selectbox("How did the request reach you?", ["SMS", "Email", "WhatsApp or chat", "Phone call", "Website", "Other"], key="hw")
    why = st.text_area("What reason did they give? Paste their message if you have it.", height=140, max_chars=4000, key="why")
    if st.button("Analyze payment request", key="b4"):
        if not (payee.strip() and why.strip()): st.error("Please fill in who is asking and the reason given.")
        else: run("Payment request", f"Payee: {payee}\nAmount: {amt}\nReceived via: {how}\nReason/message: {why}")
if "last" in st.session_state:
    st.divider(); st.header("Result"); ui.show_result(st.session_state["last"])
