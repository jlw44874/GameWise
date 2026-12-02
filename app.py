import time

import pandas as pd
import streamlit as st
from google import genai


# ---------- Data ----------
@st.cache_data
def load_games():
    # steam_games.csv sits next to app.py in the GitHub repo
    return pd.read_csv("steam_games.csv")


# ---------- Sub-question 1 ----------
def find_matching_games(df, genre, budget, min_rating=80):
    in_genre = df["genres"].str.contains(genre, case=False, na=False)
    in_budget = df["price"] <= budget
    is_good = df["pct_pos_total"] >= min_rating

    matches = df[in_genre & in_budget & is_good]
    columns = ["name", "genres", "price", "pct_pos_total", "num_reviews_total"]
    return matches[columns].sort_values("pct_pos_total", ascending=False)


# ---------- Sub-question 2 ----------
def rank_by_value(df, matches):
    games = df.loc[matches.index].copy()
    games = games[(games["price"] > 0) & (games["avg_playtime_hours"] > 0)]
    games["hours_per_dollar"] = (games["avg_playtime_hours"] / games["price"]).round(2)

    columns = ["name", "price", "avg_playtime_hours", "hours_per_dollar", "pct_pos_total"]
    return games[columns].sort_values("hours_per_dollar", ascending=False)


# ---------- Sub-question 3 ----------
def find_active_games(df, matches, min_players=100):
    games = df.loc[matches.index]
    is_active = games["peak_ccu"] >= min_players
    active = games[is_active]

    columns = ["name", "price", "peak_ccu", "pct_pos_total"]
    return active[columns].sort_values("peak_ccu", ascending=False)


# ---------- Class ----------
class GamePick:
    def __init__(self, name, price, hours_per_dollar, peak_ccu):
        self.name = name
        self.price = price
        self.hours_per_dollar = hours_per_dollar
        self.peak_ccu = peak_ccu

    def is_worth_it(self, min_hours=2, min_players=100):
        return self.hours_per_dollar >= min_hours and self.peak_ccu >= min_players

    def card(self):
        return f"{self.name}: ${self.price:.2f}, {self.hours_per_dollar} hours per dollar, {self.peak_ccu:,} players online at peak"


# ---------- Outside tool: Gemini ----------
@st.cache_data(show_spinner=False)
def describe_game(name, short_description):
    # The key comes from Streamlit's secrets, never from the code
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    prompt = (
        "In one short sentence, tell a gamer on a budget what this game is "
        "and who would enjoy it.\n\n"
        f"Game: {name}\n"
        f"Description: {short_description}"
    )
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.8-flash",
                contents=prompt,
            )
            return response.text.strip()
        except Exception:
            time.sleep(5)
    return "(Gemini is busy right now - try again in a minute.)"


# ---------- The app ----------
st.title("🎮 GameWise")
st.write(
    "Helps budget-conscious PC gamers decide which Steam game to buy: "
    "well-rated games in your genre and budget, ranked by playtime per dollar, "
    "that people still play."
)

games = load_games()

# The gamer's choices
genre = st.selectbox("Genre", ["RPG", "Action", "Adventure", "Strategy", "Simulation", "Indie", "Casual", "Sports", "Racing"])
budget = st.slider("Budget ($)", min_value=5, max_value=70, value=20, step=5)

matches = find_matching_games(games, genre, budget)
best_value = rank_by_value(games, matches)
active = find_active_games(games, matches)

st.header("Sub-question 1: Good games in your genre and budget")
st.write(f"{len(matches)} {genre} games cost ${budget} or less and have at least 80% positive reviews.")
st.dataframe(matches.head(10), hide_index=True)

st.header("Sub-question 2: Most playtime per dollar")
st.write(f"{len(best_value)} of them have price and playtime data to rank.")
st.dataframe(best_value.head(10), hide_index=True)

st.header("Sub-question 3: Still active")
st.write(f"{len(active)} of them still have 100+ players online at peak.")
st.dataframe(active.head(10), hide_index=True)

# Putting it together with the class
st.header("Top picks")
both = best_value[best_value.index.isin(active.index)]
picks = []
for i, row in both.iterrows():
    picks.append(GamePick(row["name"], row["price"], row["hours_per_dollar"], games.loc[i, "peak_ccu"]))
worth_it = [p for p in picks if p.is_worth_it()]

if len(worth_it) == 0:
    st.write("No games pass both checks. Try a bigger budget or another genre.")
else:
    st.write(f"{len(worth_it)} games are worth buying. Top 3:")
    for p in worth_it[:3]:
        st.subheader(p.name)
        st.write(p.card())
        description = games.loc[games["name"] == p.name, "short_description"].iloc[0]
        with st.spinner("Asking Gemini..."):
            st.write("💬 " + describe_game(p.name, description))
