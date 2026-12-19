import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import streamlit as st
import ui

ui.setup("Security Awareness")
st.title("Security Awareness")
T = {
 "Phishing": ("Fake emails, texts or sites that copy a trusted brand to steal logins or card details.", ["Link address does not match the real company", "Urgent threats like 'account will close'", "Spelling mistakes and generic greetings"], "Open the official app or type the website yourself. Never log in through a message link."),
 "OTP and banking fraud": ("Callers or messages pretending to be your bank to get your OTP, PIN or card number.", ["Asks for OTP, PIN or CVV", "Claims your account is blocked or KYC expired", "Asks you to install a remote-control app"], "Banks never ask for OTPs or PINs. Hang up and call the number on your card."),
 "Fake rewards and lotteries": ("You 'won' a prize you never entered, but must pay a fee to claim it.", ["Prize for a contest you did not join", "Fees or taxes before the prize is released", "Pressure to reply quickly"], "Ignore and delete. Real prizes never require upfront payment."),
 "Online shopping scams": ("Fake stores or sellers with very low prices that take payment and never deliver.", ["Prices far below market", "No contact details or return policy", "Only accepts bank transfer or gift cards"], "Shop on known sites, pay by methods with buyer protection, and check reviews outside the site."),
 "Fake customer support": ("Fake helpline numbers found through search results or pop-ups.", ["Pop-up says your device is infected", "Support number found in an unofficial result", "Asks for remote access or payment by gift card"], "Get support numbers only from the official website or the product box."),
 "Payment fraud": ("Requests to send money, or 'collect requests' that actually take money from you.", ["You are asked to enter your UPI PIN to receive money", "Payment to a personal account for a business", "Accidental transfer followed by a request to send it back"], "A PIN is only for sending money. Verify the payee through another channel first."),
 "Job scams": ("Fake job offers that charge fees or collect your identity documents.", ["Fees for training, kit or registration", "Offer without any interview", "Unrealistic pay for easy work"], "Verify the company on its official site. Real employers never charge to hire you."),
}
for k, (what, signs, act) in T.items():
    with st.expander(k):
        st.write(what); st.markdown("**Warning signs**")
        for s in signs: st.write("- " + s)
        st.success("What to do: " + act)
st.info("If you lose money, contact your bank immediately and report it to your national cybercrime helpline (India: call 1930 or visit cybercrime.gov.in).")
