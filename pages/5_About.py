import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import streamlit as st
import ui

ui.setup("About")
st.title("About ScamShield")
st.write("ScamShield is an AI-powered tool that helps everyday internet users, especially older adults, students and online shoppers, recognize scams before they lose money or data.")
st.subheader("Problem statement")
st.write("Scam messages, fake links and payment tricks are growing faster than people can learn to spot them. Most victims have no quick, plain-language way to check what they received.")
st.subheader("Objectives")
for x in ["Analyze suspicious text, links, screenshots and payment requests.", "Explain warning signs in simple language.", "Check claims against live web results and label them separately from AI opinions.", "Keep a private history and teach safer habits."]: st.write("- " + x)
st.subheader("Technology stack")
st.table({"Layer": ["Frontend", "Backend", "Database", "AI", "Web search", "OCR", "Config"], "Technology": ["Streamlit with custom CSS", "Python", "SQLite", "Google Gemini API", "Tavily API", "Tesseract (or EasyOCR)", "python-dotenv"]})
st.subheader("How it works")
st.write("1. You submit content (text, link, screenshot text or payment details).  2. Rules flag known scam patterns.  3. Tavily searches the web for reports about the domain or claim.  4. Gemini analyzes the content with that evidence.  5. Scores combine into a Low, Medium or High risk result.  6. The result is saved to your history.")
st.subheader("Limits")
st.warning("ScamShield gives guidance, not guarantees. A low score never proves something is safe.")
st.subheader("Future scope")
for x in ["Mobile app and browser extension", "Multi-language support including Hindi and Telugu", "Voice-call and audio scam analysis", "Community scam reporting and alerts", "Export of reports as PDF"]: st.write("- " + x)
