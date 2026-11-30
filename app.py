
import streamlit as st
import requests
import re
from streamlit_mic_recorder import speech_to_text

# ---------------------------------
# CONFIGURATION
# ---------------------------------

API_URL = "https://5vku9xfz4h.execute-api.ap-southeast-2.amazonaws.com/rescue"

st.set_page_config(
    page_title="Kisan Rescue Line",
    page_icon="🌾",
    layout="wide"
)

# ---------------------------------
# SESSION STATE
# ---------------------------------

defaults = {
    "crop": "Tomato",
    "district": "Thanjavur",
    "quantity": 1000,
    "voice_text": "",
    "voice_message": ""
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------------------------
# VOICE EXTRACTION
# ---------------------------------

def extract_details(text):

    lower = text.lower()

    crop_names = {
        "tomato": "Tomato",
        "tomatoes": "Tomato",
        "onion": "Onion",
        "onions": "Onion",
        "potato": "Potato",
        "potatoes": "Potato",
        "brinjal": "Brinjal"
    }

    detected_crop = None

    for word, crop in crop_names.items():
        if re.search(r"\b" + word + r"\b", lower):
            detected_crop = crop
            break

    quantity_match = re.search(
        r"(\d+(?:\.\d+)?)\s*(kg|kgs|kilograms)?",
        lower
    )

    detected_quantity = None

    if quantity_match:
        detected_quantity = int(float(quantity_match.group(1)))

    districts = [
        "Thanjavur",
        "Chennai",
        "Madurai",
        "Coimbatore",
        "Trichy",
        "Tiruchirappalli",
        "Salem",
        "Erode",
        "Dindigul",
        "Tirunelveli",
        "Tiruppur"
    ]

    detected_district = None

    for district in districts:
        if district.lower() in lower:
            detected_district = district
            break

    return detected_crop, detected_district, detected_quantity


# ---------------------------------
# WEBSITE HEADER
# ---------------------------------

st.title("🌾 Kisan Rescue Line")

st.subheader(
    "AI-Powered Voice-First Agricultural Emergency Support"
)

st.info(
    "🚨 Helping farmers find possible cold storage, "
    "buyers and transportation for harvested crops."
)

st.warning(
    "Demo notice: Current resource records are simulated. "
    "No actual storage booking, buyer agreement or transport "
    "reservation is made."
)

# ---------------------------------
# VOICE ASSISTANT
# ---------------------------------

st.divider()

st.header("🎙️ Talk to Kisan Rescue Line")

st.write(
    "Speak your crop emergency details. "
    "For this demo, use a district and crop name in English."
)

language = st.selectbox(
    "Choose your speaking language",
    ["English", "Tamil", "Hindi"]
)

language_codes = {
    "English": "en-IN",
    "Tamil": "ta-IN",
    "Hindi": "hi-IN"
}

spoken_text = speech_to_text(
    language=language_codes[language],
    start_prompt="🎙️ Start Speaking",
    stop_prompt="⏹️ Stop Recording",
    just_once=True,
    use_container_width=True,
    key="farmer_voice"
)

if spoken_text:

    st.session_state["voice_text"] = spoken_text

    crop, district, quantity = extract_details(spoken_text)

    st.success("Voice captured successfully!")

    st.write("You said:", spoken_text)

    if crop:
        st.session_state["crop"] = crop

    if district:
        st.session_state["district"] = district

    if quantity:
        st.session_state["quantity"] = quantity

    missing = []

    if not crop:
        missing.append("crop")

    if not district:
        missing.append("district")

    if not quantity:
        missing.append("quantity")

    if missing:
        st.warning(
            "Could not detect: " + ", ".join(missing) +
            ". Please enter these details manually."
        )
    else:
        st.success("All three farmer details detected!")

# ---------------------------------
# FARMER REQUEST FORM
# ---------------------------------

st.divider()

st.header("📋 Farmer Crop Rescue Request")

st.caption(
    "Check the automatically detected details and correct them if needed."
)

with st.form("rescue_form"):

    crop_options = [
        "Tomato",
        "Onion",
        "Potato",
        "Brinjal"
    ]

    crop_index = (
        crop_options.index(st.session_state["crop"])
        if st.session_state["crop"] in crop_options
        else 0
    )

    selected_crop = st.selectbox(
        "Select Crop",
        crop_options,
        index=crop_index
    )

    district_options = [
        "Thanjavur",
        "Chennai",
        "Madurai",
        "Coimbatore",
        "Trichy",
        "Tiruchirappalli",
        "Salem",
        "Erode",
        "Dindigul",
        "Tirunelveli",
        "Tiruppur"
    ]

    district_index = (
        district_options.index(st.session_state["district"])
        if st.session_state["district"] in district_options
        else 0
    )

    selected_district = st.selectbox(
        "Select District",
        district_options,
        index=district_index
    )

    selected_quantity = st.number_input(
        "Quantity (kg)",
        min_value=1,
        max_value=1000000,
        value=max(1, int(st.session_state["quantity"]))
    )

    submitted = st.form_submit_button(
        "🚨 Find Rescue Solution",
        use_container_width=True
    )

# ---------------------------------
# AWS API REQUEST
# ---------------------------------

if submitted:

    payload = {
        "crop": selected_crop,
        "district": selected_district,
        "quantity": selected_quantity
    }

    st.session_state["crop"] = selected_crop
    st.session_state["district"] = selected_district
    st.session_state["quantity"] = selected_quantity

    with st.spinner("Finding possible rescue solutions..."):

        try:

            response = requests.post(
                API_URL,
                json=payload,
                timeout=30
            )

            response.raise_for_status()

            result = response.json()

            if result.get("status") == "success":

                st.success("Rescue analysis completed!")

                st.subheader("🌾 Farmer Request")

                st.write(
                    f"Crop: {selected_crop}"
                )

                st.write(
                    f"District: {selected_district}"
                )

                st.write(
                    f"Quantity: {selected_quantity} kg"
                )

                st.warning(
                    "The following are simulated recommendations, "
                    "not confirmed bookings."
                )

                st.subheader("❄️ Cold Storage Matches")

                storage = result.get("storage_matches", [])

                if storage:

                    for item in storage:

                        st.write(
                            f"**{item.get('facility')}** — "
                            f"{item.get('district')} — "
                            f"{item.get('quantity_kg')} kg"
                        )

                else:
                    st.info("No storage matches found.")

                st.write(
                    "Storage quantity matched:",
                    result.get("storage_quantity_kg", 0),
                    "kg"
                )

                st.subheader("🛒 Buyer Matches")

                buyers = result.get("buyer_matches", [])

                if buyers:

                    for item in buyers:
                        st.write(item)

                else:
                    st.info("No buyer matches found.")

                st.write(
                    "Buyer quantity matched:",
                    result.get("buyer_quantity_kg", 0),
                    "kg"
                )

                st.subheader("🚚 Transport Matches")

                transport = result.get("transport_matches", [])

                if transport:

                    for item in transport:

                        st.write(
                            f"**{item.get('provider')}** — "
                            f"{item.get('vehicle')} — "
                            f"{item.get('district')} — "
                            f"{item.get('quantity_kg')} kg"
                        )

                else:
                    st.info("No transport matches found.")

                st.subheader("📊 Rescue Summary")

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Storage matched",
                    f"{result.get('storage_quantity_kg', 0)} kg"
                )

                col2.metric(
                    "Buyer matched",
                    f"{result.get('buyer_quantity_kg', 0)} kg"
                )

                col3.metric(
                    "Unmatched quantity",
                    f"{result.get('unmatched_quantity_kg', 0)} kg"
                )

                if result.get("ready_for_confirmation"):
                    st.success(
                        "Suitable demo rescue options identified. "
                        "Farmer confirmation is still required."
                    )
                else:
                    st.warning(
                        "Some quantity may need additional arrangements."
                    )

            else:
                st.error("The rescue engine returned an unsuccessful response.")
                st.json(result)

        except requests.exceptions.RequestException as error:

            st.error("Unable to connect to the AWS rescue engine.")
            st.write(str(error))

        except ValueError:

            st.error("The server returned an invalid response.")

# ---------------------------------
# FOOTER
# ---------------------------------

st.divider()

st.caption(
    "Kisan Rescue Line | Campus to Cloud Hackathon | "
    "Powered by AWS Lambda, API Gateway and DynamoDB"
)
