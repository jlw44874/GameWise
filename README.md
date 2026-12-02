# GameWise

My app helps PC gamers decide which Steam game to purchase by comparing games that fit their genre, budget, playtime, and current online players. 

**Live web app:** [Open GameWise](https://gamewise-9pjt4q3tbnb6vl9n94wv8a.streamlit.app/)

> A course project for **MIST 4600: Computer Programming in Business** at the University of Georgia's Terry College of Business (Fall 2026).

## Problem
My user base consists of budget-conscious PC gamers deciding which Steam game to buy next. Without GameWise, PC gamers would have to weigh several things at once: whether a game is highly regarded in the genre they like, fits their budget, provides good playtime per dollar, and if there are enough online players. With GameWise, they can eliminate the struggle of searching through Steam, with GameWise, it turns all suitable games into one list. 


## What it does
My app answers three questions:
- **Sub-question 1:** Which games are good and match the gamer’s preferred genre and budget?
- **Sub-question 2:** Which matching games offer the most average playtime per dollar?
- **Sub-question 3:** Which matching games still have enough players online to be worth buying?

**Putting it together:** select games that are both on the value list and active list become GamePick objects. is_worth_it() keeps the games that have at least 2 hours per dollar and 100+ players online. The app prints the top 3 games, and Gemini provides a brief description of the game and who would likely enjoy it

## How to run it

1. Open the GameWise.ipynb file from this repository.
2. Download steam_games.csv and input it into your Google Drive. The setup cell searches your Google Drive for this file and implements it into Colab.
3. Go to the Gemini website and get an API key. In Colab, click the key icon on the left and add a secret named "GEMINI_API_KEY" with your key as its value, and turn on Notebook Access
4. Choose runtime --> Run all, and allow access to your Google Drive. 
5. To test with different genre or budget, change genre=RPG and budget=20 in sub question 1 and sub question 3 example cells, then run it again.  
6. For the cells that use Gemini, it may display an error because of Gemini being overloaded. If this error comes about, the app waits and tries again, if the runs are not successful, it shows a short message instead of crashing. If the problem persists, keep running it periodically until it works to get the game descriptions.

## Example output

Example run: an RPG fan with a $20 budget.

- **Sub Question 1:** 117 RPG games from the dataset cost $20 or less and have a 80% positive rating. The top rated game include Stardew Valley and Vampire Survivors, which are both rated at 98% positive

- **Sub Question 2:** 59 of those games have price and playtime analytics to rank. The best values:

| Game | Price | Avg. playtime (hours) | Hours per dollar |
|---|---|---|---|
| FINAL FANTASY XIV Online | $19.99 | 837.6 | 41.90 |
| ARK: Survival Evolved | $14.99 | 217.8 | 14.53 |
| Brotato | $2.99 | 39.8 | 13.31 |

- **Sub Question 3:** 95 of the 117 games from the list from sub question 1 still have 100+ players online at its peak, led by Stardew Valley and Warframe

- **Top Picks:** 27 games pass both checks. The top 3, printed as GamePick cards:

```
FINAL FANTASY XIV Online: $19.99, 41.9 hours per dollar, 16,445 players online at peak
ARK: Survival Evolved: $14.99, 14.53 hours per dollar, 31,240 players online at peak
Brotato: $2.99, 13.31 hours per dollar, 6,592 players online at peak
```
- **Gemini's brief description of a game:**

```
*Stardew Valley* is an affordable farming and life simulator packed with hundreds of hours of content, making it perfect for anyone craving a cozy, relaxing adventure on a budget.
```

- **Recommendation for the gamer:** to get the most hours for your dollar, buy FINAL FANTASY XIV Online. If you are on a tighter budget, purchase Brotato. It costs $2.99 and gives 13.31 hours per dollar, and is also rated 96% positive. 









## Data
The [Steam Games Dataset](https://www.kaggle.com/datasets/artermiloff/steam-games-dataset) on Kaggle, collected in March 2025. The dataset is shared under the MIT License by its creator, artermiloff. This repo uses `steam_games.csv`, a smaller file made for the course: the 1,000 games with the most reviews.

## Built with
- Python and pandas, in Google Colab
- My outside tool: Gemini

## AI Use Disclosure
- **I used AI tools:** Yes
- **Tools:** Claude
- **What I asked:** I asked Claude to draft my codes and guide me through Colab/GitHub processes I was not familiar with. Additionally, I asked it to review my final project against the rubric. I also asked it for guidance with the Gemini issue where it was not returning the game summaries due to overload. Lastly, I asked it guide me through making my live website.
- **What I added, changed, or fixed in the AI's output:** I chose the name of the app, the sub questions, the class, the example scenarios, tweaked some of its drafted codes, and lastly checked over the data to make sure it was accurate.
- **What I designed and wrote entirely myself:** all the explanations of the code, the recommendation, the app name, and the sub questions.
- **I understand every line of code I am submitting:** Yes


## Author
Justin Wu
