import streamlit as st

# ==============================
# TITLE
# ==============================

st.title("Career Insight Mini App")
st.subheader("Discover your potential path")
st.markdown("This demo app showcases Streamlit UI components.")

st.write("---")

# ==============================
# SIDEBAR
# ==============================

st.sidebar.title("Menu")
page = st.sidebar.selectbox("Select Section", ["Home", "Explore", "About"])

# ==============================
# HOME
# ==============================

if page == "Home":
    st.header("Welcome")
    st.write("Use this app to explore career suggestions based on your interests.")
    st.success("Navigate to Explore from sidebar.")

# ==============================
# EXPLORE SECTION
# ==============================

elif page == "Explore":

    st.header("🔍 Tell Us About You")

    name = st.text_input("Enter your name")
    age = st.number_input("Enter your age", min_value=15, max_value=60)

    st.subheader("Your Interests")

    interest = st.selectbox("Choose your primary interest",
                            ["Technology", "Design", "Management", "Healthcare", "Finance"])

    confidence = st.slider("Rate your confidence level", 1, 10)

    col1, col2 = st.columns(2)

    with col1:
        st.write("Selected Interest:")
        st.write(interest)

    with col2:
        st.write("Confidence Level:")
        st.write(confidence)

    if st.button("Show Suggestion"):

        st.info(f"Hello {name}, based on your interest in {interest}:")

        if interest == "Technology":
            st.success("Suggested Path: Software Development / AI / Data Science")
            st.balloons()
        elif interest == "Design":
            st.success("Suggested Path: UI/UX Designer / Creative Director")
        elif interest == "Management":
            st.success("Suggested Path: Business Analyst / Project Manager")
        elif interest == "Healthcare":
            st.success("Suggested Path: Medical Field / Health Tech")
        else:
            st.success("Suggested Path: Investment Analyst / Financial Advisor")

        if confidence < 5:
            st.error("Work on improving your confidence level!")
        else:
            st.success("Great confidence level!")

# ==============================
# ABOUT
# ==============================

elif page == "About":
    st.header("About This App")
    st.write("This application demonstrates usage of basic Streamlit components.")
    st.markdown("**Developed for classroom demonstration.**")

# ==============================
# FILE UPLOADER
# ==============================

st.write("---")
st.subheader("Upload Resume (Demo)")

uploaded_file = st.file_uploader("Upload PDF file", type=["pdf"])

if uploaded_file:
    st.success("Resume uploaded successfully!")