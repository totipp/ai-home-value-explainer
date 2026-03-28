import streamlit as st

# ---- PAGE CONFIG ----
st.set_page_config(page_title="AI Home Value Explainer", layout="centered")

# ---- CUSTOM STYLING ----
st.markdown("""
<style>
.main {
    padding-top: 2rem;
}
.block-container {
    padding-top: 2rem;
}
h1 {
    font-size: 2.2rem !important;
}
.card {
    padding: 1.5rem;
    border-radius: 12px;
    background-color: #f7f7f7;
    margin-bottom: 1rem;
}
</style>
""", unsafe_allow_html=True)

# ---- HEADER ----
st.title("🏡 AI Home Value Explainer")
st.caption("Fast, transparent home valuation with actionable insights.")

st.divider()

# ---- INPUT CARD ----
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)

    address = st.text_input("Address")
    col1, col2 = st.columns(2)

    with col1:
        bedrooms = st.number_input("Bedrooms", 0, 10, 3)

    with col2:
        bathrooms = st.number_input("Bathrooms", 0, 10, 2)

    sqft = st.number_input("Square Footage", 500, 10000, 2000)

    st.markdown('</div>', unsafe_allow_html=True)

# ---- BUTTON ----
if st.button("Estimate Value", use_container_width=True):

    # ---- LOCATION MULTIPLIER ----
    location_multiplier = 1.0
    if "toronto" in address.lower():
        location_multiplier = 1.3
    elif "vancouver" in address.lower():
        location_multiplier = 1.4
    elif "calgary" in address.lower():
        location_multiplier = 1.1
    elif "montreal" in address.lower():
        location_multiplier = 1.15

    # ---- PRICING MODEL ----
    base_price = sqft * 400
    bedroom_value = bedrooms * 15000
    bathroom_value = bathrooms * 8000

    estimated_value = (base_price + bedroom_value + bathroom_value) * location_multiplier

    confidence = 60
    if sqft > 1500:
        confidence += 10
    if bedrooms >= 3:
        confidence += 10
    if address:
        confidence += 10

    offer_price = estimated_value * 0.92

    st.divider()

    # ---- VALUE CARD ----
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader(f"💰 Estimated Value: ${estimated_value:,.0f}")
    st.progress(confidence)
    st.caption(f"Confidence: {confidence}% based on available inputs")
    st.markdown('</div>', unsafe_allow_html=True)

    # ---- INSIGHTS ----
    insights = []

    if sqft < 1200:
        insights.append("Limited square footage may constrain value.")
    else:
        insights.append("Strong square footage supports higher valuation.")

    if bedrooms >= 4:
        insights.append("Appealing to families increases demand.")
    else:
        insights.append("Additional bedroom space could increase value.")

    if bathrooms < 2:
        insights.append("Adding another bathroom could boost value.")

    if location_multiplier > 1.2:
        insights.append("Location carries a premium due to strong demand.")

    # ---- DISPLAY CARDS ----
    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("💡 Insights")
        for i in insights:
            st.write(f"• {i}")
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🔧 Improve Value")
        st.write("• Upgrade kitchen finishes")
        st.write("• Improve curb appeal")
        st.write("• Modernize bathrooms")
        st.markdown('</div>', unsafe_allow_html=True)

    # ---- OFFER ----
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("⚡ Instant Buyer Offer")
    st.write(f"Estimated Offer: ${offer_price:,.0f}")
    st.caption("Reflects speed, certainty, and risk adjustment.")
    st.markdown('</div>', unsafe_allow_html=True)