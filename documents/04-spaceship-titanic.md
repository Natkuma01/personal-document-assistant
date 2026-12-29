# Natalie's Spaceship Titanic machine learning project

This document covers my first machine learning project: the problem, how I prepared the data, which model won, the app I built, and what I had to fix along the way. The dates are in my timeline document.

- **Live app:** https://you-jump-i-jump.duckdns.org/
- **Code:** https://github.com/Natkuma01/spaceship-titanic

## What Spaceship Titanic is

Spaceship Titanic is a practice competition on Kaggle, a website where people learn machine learning with real datasets and challenges. The story is made up: a spaceship hits a spacetime anomaly, and some of the passengers are transported to another dimension. The goal is to predict which ones.

## The Spaceship Titanic data

The training data has 8,693 passengers. Each row is one passenger, with details such as their home planet, age, cabin and how much they spent on board.

The two outcomes are almost 50/50, so accuracy is a fair way to score the models. Just guessing would be right about half the time.

## How I prepared the passenger data

Some columns had more information than they first showed, so I split them up or combined them. This is called feature engineering.

- **Cabin:** a value like "B/0/P" became three features: the deck, the cabin number and the side of the ship.
- **Passenger ID:** a value like "0001_01" has a travel group number, and then the person's number within that group.
- **Total spending:** I added up the five spending columns, such as the spa and the food court.

About 2% of the data was missing. In my first version, I looked for patterns to fill the gaps. For example, passengers in CryoSleep were asleep for the whole trip, so they couldn't spend money. If the CryoSleep value was missing and the passenger spent nothing, they were probably asleep.

CryoSleep and spending also turned out to be the strongest signals for the prediction.

## Data skills I used in the Spaceship Titanic project

- **Data cleaning:** I checked how much data was missing in each column, and turned values stored as text, such as cabin numbers, into real numbers the model can use.
- **Imputation:** This means replacing missing values with the most sensible ones, based on what the data shows. The CryoSleep example above is from my first version. The live model uses simpler rules: the median for age, zero for missing spending, and the most common value for categories such as home planet.
- **Feature engineering:** I created more useful columns from the raw ones, such as the deck from the cabin and the total spending.

## Tech stack for the Spaceship Titanic project

- **Language:** Python
- **Data:** pandas, NumPy
- **Machine learning:** scikit-learn, joblib
- **Notebooks and charts:** Jupyter, Matplotlib
- **Backend:** FastAPI, Pydantic, Uvicorn
- **Frontend:** Streamlit, Altair
- **Testing:** pytest
- **Packaging:** Docker
- **Deployment:** AWS Lightsail

## Which models I compared, and which one won

I compared three models from scikit-learn. **HistGradientBoosting won, with 81.9% holdout accuracy.**

| Model | 5-fold cross-validation accuracy | Holdout accuracy | Holdout ROC-AUC |
|---|---|---|---|
| Logistic Regression | 78.9% | 79.0% | 88.2% |
| Random Forest | 80.2% | 81.2% | 89.5% |
| HistGradientBoosting | 80.5% | 81.9% | 91.2% |

This is what the scores mean:

- **5-fold cross-validation** splits the training data into five parts and tests on each part in turn, so the score is an average and not one lucky split.
- **Holdout accuracy** is the share of correct predictions on the 20% of passengers I kept away from training.
- **ROC-AUC** shows how well the model ranks transported passengers above the others. 100% is perfect, and 50% is the same as guessing.

## Where the prediction percentage comes from

The percentage in the app comes from the data I used for training. The model looked at passengers whose outcome was already known, and learned which details go with being transported. When you fill in your boarding pass, it uses those patterns to estimate your chance.

### How HistGradientBoosting works

HistGradientBoosting builds many small decision trees one after another, and each new tree learns from the mistakes of the earlier ones. My live model has 592 trees. Each tree asks yes or no questions, such as "Is the total spending 0?", and the answers from all the trees together become the percentage.

### Which passenger details matter most to HistGradientBoosting

Each question gets a score for how much it improved the predictions during training. These are the scores added up inside the saved model:

| Input | Share of the improvement |
|---|---|
| Spending (five columns and the total) | 65% |
| Home planet | 9% |
| Cabin number | 8% |
| Deck | 7% |
| CryoSleep | 4% |
| Age | 3% |
| Cabin side | 3% |
| VIP | under 0.1% |

Destination and the passenger's number within the group make up the small part that's left.

### Why CryoSleep changes the percentage so much

The app's default passenger is awake and has no spending. With a passenger ID that ends in 01, HistGradientBoosting gives them a 48% chance of being transported. If you only turn CryoSleep on, it jumps to 84%. So why does CryoSleep have only 4% in the table?

The two overlap. Sleeping passengers can't spend money, so "total spending is 0" already tells the model that someone is probably asleep. The first trees ask about spending first, so spending gets most of the credit. CryoSleep still helps, because some awake people spend nothing too.

### Why the model cares about CryoSleep

In the training data, about 82% of sleeping passengers were transported, and only about 33% of awake ones. The model learned that pattern, but the data doesn't tell us the reason behind it.

## What I had to fix before the model could go into an app

My first version worked as a Kaggle project, but it had two problems I had to fix before I could turn it into an app.

1. **Data leakage.** I filled in the missing values before I split the data for testing. That meant information from the test passengers could slip into training, and the score might not be fully honest. I moved every step into one scikit-learn pipeline, so it only learns from the training part of each split.
2. **Group size.** My first version counted how many people were in each travel group. But when someone uses the app, they enter only one passenger, so the group size would always be one. I removed that feature, and I also stopped filling gaps by copying from other people in the group. Now a passenger gets the same prediction alone or in a batch.

After these changes, the accuracy stayed about the same, and I could trust it more.

## What happened when I tuned the model

I used a random search to try 60 combinations of settings for HistGradientBoosting, and I used AI to help with this step. Then I tested the top five again on new splits of the data, because the best of 60 can win just by luck.

The gain was small. Holdout accuracy went from 81.4% to 81.9%, but on the new splits the average improved by only about 0.13 percentage points. So the new settings are at least as good as the old ones, but not clearly better. Better features would probably help more than more tuning.

## The Spaceship Titanic app

The app looks like a boarding terminal. You choose one of the three models, fill in your boarding pass, and find out if you would be transported, with the probability. You can also compare the scores of all three models.

The app sends the passenger's details to an API I built, and shows the result. The API can predict one passenger, or up to 100 in one request. It checks the input first, so something like a negative spending amount is rejected.

## How I used AI in this project

This was my first time training a model, so I used AI advice heavily for the first version, to learn the workflow. I say that in the project's README too.

When I turned the project into an app, I worked with an AI tutor. It pointed out the data leakage and the group size problem, explained one step at a time and reviewed my work, and I wrote the code for the model and the API.

I also used AI to create the frontend and make it more user friendly. It's like a mini game, or a mini fortune teller from the future, that you can test yourself.

## What I would try next

- New features, such as spending per person in a travel group
- Other models, such as XGBoost or LightGBM
