import streamlit as st
import numpy as np
from sklearn.tree import DecisionTreeClassifier

STYLE_CHOICES = ["Modern", "Traditional", "Minimalist", "Luxury"]
COLOR_CHOICES = ["White", "Blue", "Green", "Brown", "Grey", "Yellow", "Custom"]

# Build a small synthetic dataset and train a lightweight ML model.
def build_design_model():
    X = np.array([
        [80, 120000, 1, 1, 0],   # Budget modern studio
        [150, 350000, 2, 1, 0],  # Balanced modern
        [250, 650000, 3, 2, 0],  # Premium modern
        [90, 140000, 1, 1, 1],   # Budget traditional
        [220, 520000, 3, 2, 1],  # Mid traditional
        [320, 1100000, 4, 2, 1], # Luxury traditional
        [70, 90000, 1, 1, 2],    # Budget minimalist
        [180, 420000, 2, 1, 2],  # Balanced minimalist
        [280, 900000, 4, 2, 2],  # Premium minimalist
        [200, 780000, 3, 2, 3],  # Luxury style
        [350, 1500000, 5, 3, 3], # Ultra luxury
    ])
    y = np.array([
        "budget",
        "midrange",
        "premium",
        "budget",
        "midrange",
        "premium",
        "budget",
        "midrange",
        "premium",
        "premium",
        "premium",
    ])

    model = DecisionTreeClassifier(random_state=42)
    model.fit(X, y)
    return model

DESIGN_MODEL = build_design_model()


def get_primary_choice(choice_list, options):
    if not choice_list:
        return options[0]
    return choice_list[0]


def encode_style(style_list):
    style = get_primary_choice(style_list, STYLE_CHOICES)
    return STYLE_CHOICES.index(style)


def suggest_design(area, budget, style, rooms, floors):
    style_name = get_primary_choice(style, STYLE_CHOICES)
    features = np.array([[area, budget, rooms, floors, encode_style([style_name])]])
    category = DESIGN_MODEL.predict(features)[0]

    if category == "premium":
        return f"Luxury {style_name} design with premium furniture, smart lighting, and spacious layout."
    elif category == "midrange":
        return f"Balanced {style_name} design with quality furniture, optimized space, and good lighting."
    else:
        return f"Budget-friendly {style_name} design with minimal furniture and efficient decor."


def main():
    st.set_page_config(page_title="🏡  Interior Designer", layout="wide")
    st.title("🏡 AI Interior Designer")
    st.write("Welcome to the AI Interior Designer! This tool generates personalized interior design suggestions based on your preferences.")

    st.markdown("---")

    st.markdown('''
    <style>
    [data-testid="stAppViewContainer"] {
        background-image: linear-gradient(rgba(0,0,0,0.7), rgba(0,0,0,0.7)), 
        url("https://images.unsplash.com/photo-1618221195710-dd6b41faaea6?ixlib=rb-4.0.3&auto=format&fit=crop&w=1600&q=80");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }
    h1, h2, h3, h4, h5, h6, p, label, span, div {
        color: white !important;
    }
    input, textarea {
        color: white !important;
        background-color: rgba(255, 255, 255, 0.1) !important;
        border: 1px solid white !important;
    }
    .stButton>button {
        background-color: white;
        color: black;
        font-weight: bold;
        border-radius: 8px;
    }
    div[data-testid="column"]:nth-of-type(1) {
        border-right: 2px solid rgba(255, 255, 255, 0.3);
    }
    </style>
    ''', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.header("Enter Details")
        name = st.text_input("Enter your name")
        area = st.number_input("Enter house size (in square feet)", min_value=0)
        style = st.multiselect("Choose Interior Style", STYLE_CHOICES)
        budget = st.number_input("Enter your budget (in Rupees)", min_value=0)
        color = st.multiselect("Preferred Color", COLOR_CHOICES)

    with col2:
        st.header("Preferences")
        rooms = st.slider("Number of Rooms", 1, 10)
        floors = st.slider("Number of Floors", 1, 5)

    st.markdown('''
    <style>
    div[data-testid="column"]:nth-of-type(1) {
        border-right: 3px solid white;
    }
    </style>
    ''', unsafe_allow_html=True)

    st.markdown("---")

    if st.button("Get AI Suggestion"):
        suggestion = suggest_design(area, budget, style, rooms, floors)

        if rooms > 0:
            area_per_room = area / rooms
        else:
            area_per_room = 0

        st.subheader("✨ AI Suggestions")
        st.write(f"Hello {name}, based on your inputs:")

        st.success(suggestion)
        st.markdown("### 📐 Room Planning Suggestions")
        st.write(f"• Total Area: {area} sq.ft")
        st.write(f"• Total Rooms: {rooms}")
        st.write(f"• Each room approx: {round(area_per_room, 2)} sq.ft")

        if area_per_room < 100:
            st.warning("• Rooms are compact → Use space-saving furniture")
        elif area_per_room < 200:
            st.info("• Medium size rooms → Balanced furniture layout")
        else:
            st.success("• Spacious rooms → You can add luxury interiors")

        if "Modern" in style:
            st.write("• Use LED lighting and modular furniture")
        if "Traditional" in style:
            st.write("• Use wooden textures and warm colors")
        if "Minimalist" in style:
            st.write("• Keep less furniture and clean design")
        if "Luxury" in style:
            st.write("• Add chandeliers and premium materials")

        st.subheader("🏡 Suggested Design Image")

        if "Modern" in style:
            st.image("https://images.unsplash.com/photo-1600585154340-be6161a56a0c")
        elif "Traditional" in style:
            st.image("https://images.unsplash.com/photo-1613977257363-707ba9348227")
        elif "Minimalist" in style:
            st.image("https://images.unsplash.com/photo-1505693416388-ac5ce068fe85")
        elif "Luxury" in style:
            st.image("https://images.unsplash.com/photo-1600607687939-ce8a6c25118c")
        else:
            st.image("https://images.unsplash.com/photo-1618221195710-dd6b41faaea6")

        st.success(suggestion)


if __name__ == "__main__":
    main()
