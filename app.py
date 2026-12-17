
import os
import streamlit as st
from google import genai

# ---------------------------------
# AGRO NOVA - SMART FARMING ASSISTANT
# ---------------------------------

st.set_page_config(
    page_title="AgroNova | Smart Farming Assistant",
    page_icon="🌱",
    layout="centered"
)

# Page design
st.title("🌱 AgroNova")
st.subheader("Your Smart Farming Assistant")
st.write(
    "Practical farming guidance to help you make "
    "informed decisions and use resources wisely."
)

st.divider()

# Farmer details
st.header("🌾 Tell us about your farm")

location = st.text_input(
    "Your location",
    placeholder="Example: Barmer, Rajasthan"
)

crop = st.text_input(
    "Which crop are you growing?",
    placeholder="Example: Bajra"
)

soil = st.selectbox(
    "What type of soil do you have?",
    [
        "Select soil type",
        "Sandy",
        "Clay",
        "Loamy",
        "Saline or alkaline",
        "Not sure"
    ]
)

water = st.selectbox(
    "How much irrigation water is available?",
    [
        "Select water availability",
        "Very limited",
        "Limited",
        "Moderate",
        "Plentiful"
    ]
)

topic = st.selectbox(
    "What do you need help with?",
    [
        "Crop recommendation",
        "Pest and disease guidance",
        "Weather and field planning",
        "Soil improvement",
        "Sustainable farming practices"
    ]
)

question = st.text_area(
    "Ask your farming question",
    placeholder="Describe your problem or what you want to know..."
)

# Generate AI response
if st.button("🌱 Get Farming Advice", use_container_width=True):

    if not location or not crop or not question:
        st.warning("Please enter your location, crop and question.")

    elif soil == "Select soil type" or water == "Select water availability":
        st.warning("Please select your soil type and water availability.")

    elif not os.getenv("GEMINI_API_KEY"):
        st.error("Gemini API key not found. Please check your setup.")

    else:
        prompt = f"""
        You are AgroNova, a careful and responsible agricultural
        information assistant for small-scale farmers.

        Farmer details:
        Location: {location}
        Crop: {crop}
        Soil type: {soil}
        Water availability: {water}
        Topic: {topic}

        Farmer's question:
        {question}

        Instructions:
        1. Give practical, simple and easy-to-understand advice.
        2. Use numbered steps where possible.
        3. Consider the farmer's location and limited resources.
        4. Never invent weather forecasts, local facts or soil test results.
        5. Do not claim to diagnose a plant disease with certainty from
           a written description alone.
        6. Do not invent pesticide names or chemical doses.
        7. If important information is missing, ask follow-up questions.
        8. For serious crop problems or pesticide decisions, recommend
           checking with a local agriculture officer or KVK.
        9. Clearly mention when advice needs local verification.

        Keep the response clear, useful and concise.
        """

        with st.spinner("AgroNova is preparing your farming advice..."):
            try:
                client = genai.Client(
                    api_key=os.getenv("GEMINI_API_KEY")
                )

                response = client.interactions.create(
                    model="gemini-3.5-flash-lite",
                    input=prompt,
                    store=False
                )

                st.success("Your farming guidance is ready!")
                st.subheader("🌿 AgroNova's Advice")
                st.write(response.output_text)

            except Exception as error:
                st.error(
                    "Sorry, AgroNova could not generate a response. "
                    "Please check your internet connection and API setup."
                )
                st.caption(f"Technical details: {error}")
                
st.divider()

st.write(
    "AgroNova is an educational farming assistant. "
    "Verify important agricultural decisions with local experts."
)

st.caption("Designed as part of the IBCP FA-2 project.")


