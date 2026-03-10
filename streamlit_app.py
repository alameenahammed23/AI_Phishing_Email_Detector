import streamlit as st
from model_phishing import predict

st.set_page_config(page_title="Phishing Detector", page_icon="🎣")

st.title("🎣 Phishing Email Detector")
st.write("Paste any email below and find out if it is a phishing attack or legitimate.")

st.divider()

st.write("**Try a sample email:**")

col1, col2 = st.columns(2)

if col1.button("⚠️ Load Phishing Sample"):
    st.session_state.email = """Subject: URGENT your account is suspended!

Dear customer, your account has been locked.
Click here immediately to verify your identity or lose access forever.
Provide your SSN and credit card number to restore access.
http://fake-secure-login.xyz/verify

Act NOW or face legal action!!!"""

if col2.button("✅ Load Legitimate Sample"):
    st.session_state.email = """Subject: Team lunch this Friday!

Hey everyone,

Just a reminder that we have a team lunch this Friday at noon
at the Italian place on 5th street.

Hope to see you all there!

Best,
John"""

st.divider()

email_text = st.text_area(
    label="Paste email here:",
    value=st.session_state.get("email", ""),
    height=200,
    placeholder="Paste the full email text here...",
)

analyze = st.button("🔍 Analyze Email", type="primary", use_container_width=True)

if analyze:

    if len(email_text.strip()) < 10:
        st.error("Please paste a longer email to analyze.")

    else:
        result = predict(email_text)

        st.divider()

        if result["label"] == "PHISHING":
            st.error(f"🚨 PHISHING EMAIL DETECTED  —  Risk Level: {result['risk']}")
        else:
            st.success(f"✅ LEGITIMATE EMAIL  —  Risk Level: {result['risk']}")

        st.divider()

        st.subheader("📊 Probability Scores")

        col1, col2 = st.columns(2)
        col1.metric("🎣 Phishing",   f"{result['phishing']}%")
        col2.metric("✅ Legitimate", f"{result['legitimate']}%")

        st.write("Phishing probability:")
        st.progress(result["phishing"] / 100)

        st.divider()

        st.subheader("🔎 Red Flags Found")

        for signal in result["signals"]:
            if signal == "no major red flags found":
                st.success(f"✅ {signal}")
            else:
                st.warning(f"⚠️ {signal}")