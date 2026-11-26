import streamlit as st
import json
from pathlib import Path
from datetime import date

st.set_page_config(
    page_title="Dating Coach",
    page_icon="💗",
    layout="wide"
)

DATA_FILE = Path("dating_data.json")

def load_data():
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text())
        except (json.JSONDecodeError, OSError):
            pass
    return {"journal": [], "saved_ideas": []}

def save_data():
    DATA_FILE.write_text(
        json.dumps(st.session_state.data, indent=2)
    )

if "data" not in st.session_state:
    st.session_state.data = load_data()

st.markdown("""
<style>
.main {
    background-color: #fff8fb;
}
h1, h2, h3 {
    color: #a83265;
}
.stButton button {
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

st.title("💗 Dating Coach")
st.caption("Meet better. Connect naturally.")

st.sidebar.title("⚙️ My Preferences")
st.sidebar.write("🎂 Age: 25–30")
st.sidebar.write("📍 Pune + nearby cities")
st.sidebar.write("💬 Language: English")
st.sidebar.write("❤️ Style: Flirty, charming & romantic")

st.sidebar.info(
    "Independent dating companion. "
    "No automatic Hinge interactions."
)

tab1, tab2, tab3, tab4 = st.tabs([
    "🏠 Dashboard",
    "💬 Conversation Coach",
    "❤️ Compatibility",
    "📖 Dating Journal"
])

# DASHBOARD
with tab1:
    st.header("Welcome to your dating dashboard!")

    c1, c2, c3 = st.columns(3)
    c1.metric("Age preference", "25–30")
    c2.metric("Location", "Pune area")
    c3.metric(
        "Journal entries",
        len(st.session_state.data["journal"])
    )

    st.divider()
    st.subheader("Your dating personality")

    st.write(
        "Confident, romantic, funny, respectful "
        "and genuinely interested in meaningful connections."
    )

    st.subheader("Your goals")

    for goal in [
        "Start meaningful conversations",
        "Be confident",
        "Avoid generic compliments",
        "Build genuine connections",
        "Find shared interests"
    ]:
        st.write("✅ " + goal)

# CONVERSATION COACH
with tab2:
    st.header("💬 Conversation Coach")
    st.write("Create charming conversation starters.")

    topics = {
        "Travel": [
            "If you could disappear for a weekend, "
            "which destination would you choose?",
            "What's one place you'd happily visit again?",
            "Are you a spontaneous traveller or a planner?"
        ],
        "Coffee and food": [
            "Good coffee and great conversations "
            "sound like a perfect combination. Agree?",
            "What's your favourite coffee spot in Pune?",
            "Coffee date or a spontaneous food adventure?"
        ],
        "Music and movies": [
            "What's one song you could listen to "
            "on repeat?",
            "Movie night or a good series?",
            "What's your all-time favourite movie?"
        ],
        "Night drives": [
            "Late-night drives and good music have "
            "a different kind of magic. What's your "
            "favourite drive destination?",
            "Window down, favourite playlist and "
            "an open road. Perfect evening?"
        ],
        "Weekend plans": [
            "What's your ideal weekend: exploring "
            "somewhere new or relaxing with good food?",
            "Are your weekends spontaneous or planned?"
        ],
        "Getting to know someone": [
            "What's one little thing that instantly "
            "makes your day better?",
            "What does your perfect evening look like?",
            "What's something people discover only "
            "after getting to know you?"
        ]
    }

    topic = st.selectbox(
        "Choose a topic",
        list(topics.keys())
    )

    mood = st.selectbox(
        "Choose your style",
        [
            "Flirty and charming",
            "Romantic",
            "Funny and playful",
            "Classy and respectful"
        ]
    )

    if st.button("✨ Generate ideas"):
        st.session_state.ideas = topics[topic]

    if "ideas" in st.session_state:
        for i, idea in enumerate(st.session_state.ideas):
            with st.container(border=True):
                st.write(idea)

                if st.button("💗 Save idea", key=f"idea_{i}"):
                    if idea not in st.session_state.data["saved_ideas"]:
                        st.session_state.data["saved_ideas"].append(idea)
                        save_data()
                        st.success("Idea saved!")

    st.divider()
    st.subheader("Your saved ideas")

    for idea in st.session_state.data["saved_ideas"]:
        st.write("💗 " + idea)

# COMPATIBILITY
with tab3:
    st.header("❤️ My Compatibility Checklist")

    st.write(
        "Select the qualities that matter most "
        "to you in a relationship."
    )

    qualities = [
        "Good communication",
        "Kindness and respect",
        "Similar sense of humour",
        "Interest in travelling",
        "Similar lifestyle",
        "Emotional maturity",
        "Shared future expectations",
        "Genuine interest in each other"
    ]

    selected = []

    for quality in qualities:
        if st.checkbox(quality, key=f"quality_{quality}"):
            selected.append(quality)

    st.metric(
        "Preferences selected",
        f"{len(selected)}/{len(qualities)}"
    )

    st.caption(
        "This measures your own preferences, "
        "not another person's compatibility."
    )

# DATING JOURNAL
with tab4:
    st.header("📖 My Dating Journal")

    with st.form("journal_form"):
        entry_date = st.date_input(
            "Date",
            value=date.today()
        )

        experience = st.text_area(
            "Your experience",
            placeholder="Write your thoughts here..."
        )

        rating = st.slider(
            "How was the experience?",
            1, 5, 3
        )

        submitted = st.form_submit_button(
            "💾 Save entry"
        )

        if submitted:
            if experience.strip():
                st.session_state.data["journal"].append({
                    "date": str(entry_date),
                    "experience": experience.strip(),
                    "rating": rating
                })
                save_data()
                st.success("Journal entry saved!")
            else:
                st.warning("Please write something first.")

    st.divider()
    st.subheader("Previous entries")

    for entry in reversed(st.session_state.data["journal"]):
        with st.container(border=True):
            st.write("📅 " + entry["date"])
            st.write(entry["experience"])
            st.write("⭐" * entry["rating"])

st.divider()
st.caption("Dating Coach v1.0 | Personal use")