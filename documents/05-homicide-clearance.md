# Natalie's homicide clearance project (in progress)

This document covers my homicide clearance project: the question I'm asking, the data, the plan, what I've found so far, and what is still left to do. The project is a mix of data analysis and machine learning. The dates are in my timeline document.

**This project is a work in progress.** I'm still checking and understanding the data. I haven't trained a model yet, so there are no predictions or accuracy scores to share.

- **Code:** https://github.com/Natkuma01/homicide-clearance-ml

## The question behind the homicide clearance project

Can we predict whether a homicide in the United States will be cleared, using information about the incident?

"Cleared" is a police reporting term. In general, a case is cleared when someone is arrested, or when it is closed for a special reason even though no arrest was made. The second one is called exceptional clearance.

I also want to see which details of an incident go together with clearance. If I find a pattern, I will treat it as an association. It doesn't prove that one thing caused a case to be solved.

## Where the homicide data comes from

I'm using the 2023 data from NIBRS, the National Incident-Based Reporting System. Police agencies across the country use it to report crimes to the FBI. I use the incident-level file, where each row is one incident.

The original file is about 11 GB, with 12.35 million incidents and 391 columns. It's too big to load into memory all at once, so I read it 100,000 rows at a time and kept only the homicides. That gave me 14,860 homicide incidents in a file of about 13 MB, which is much easier to work with.

The dataset is not in my GitHub repo. The README explains where to get it.

## The plan for the homicide clearance project

![Plan for the homicide clearance project: analyze NIBRS 2023 data and train a model, analyze the Phoenix and Murder Accountability Project data, then compare all three sources](../images/homicide-clearance-plan.png)

The picture shows the full plan, not what is already done. It has three parts:

1. **NIBRS 2023 (the main part):** analyze homicide records from all 50 states, then prepare the data, train machine learning models and evaluate how well they do.
2. **Two supporting data analyses:** one uses homicide case records from Phoenix, Arizona. The other uses national homicide data from the Murder Accountability Project (MAP).
3. **Comparing all three sources:** look at how their variables and patterns are similar or different, and bring the findings together for a broader understanding.

I plan to study each dataset separately first, not mix them into one table. They cover different years and places, and "cleared", "closed" and "solved" don't always mean the same thing.

## What is finished and what is not in the homicide clearance project

| Step | Status |
|---|---|
| Pull the homicides out of the full 2023 file | Done |
| Choose 41 of the 391 columns to look at first | Done |
| Check for missing values | Started, but I haven't decided how to handle every column |
| Define what counts as "cleared" | Started, not final |
| Choose which columns the model can use | Not started |
| Train and compare models | Not started |
| Check the errors and possible bias | Not started |
| Study two more homicide datasets | Not started |

## What I've found in the homicide data so far

### The missing values were hidden

My first check said that nothing was missing. That wasn't true. The file uses blank spaces and negative number codes for missing or unknown values, and pandas doesn't count those as missing.

So I went back to the codebook, which explains what each column and code means, and wrote a check that looks for them. This is some of what I found:

| Column | Blank or unknown |
|---|---|
| Whether the offender was suspected of using something, such as alcohol or drugs | 92.6% |
| Victim's resident status | 30.5% |
| Victim's ethnicity | 22.6% |
| Victim's race | 4.4% |
| Weapon or force used | 4.1% |
| Victim's age | 2.3% |
| City name | 0.8% |

### Why I left the missing city names blank

115 incidents have no city name. I thought I could fill them in from the police agency's ID, because each agency with a known city matches only one city. But when I checked, none of those 115 incidents came from an agency with a known city. I decided to leave them blank and not guess.

### Defining "cleared" is harder than it sounds

The file has no simple "cleared: yes or no" column, so I have to build the answer from other columns. I compared two of them: whether the incident has an arrest record, and whether it has an exceptional clearance reason.

| What the record shows | Incidents |
|---|---|
| Has an arrest record | 7,053 |
| No arrest record, but has an exceptional clearance reason | 595 |
| Has neither one | 7,212 |
| Has both | 0 |

One option is to count the first two groups as cleared. But I'm not ready to call the 7,212 incidents "uncleared". I need to check the reporting rules and timing first. If the definition is wrong, everything the model learns from it will be wrong too.

## Data skills I've used in the homicide clearance project

- **Working with a large file:** I read an 11 GB file in chunks, and saved a smaller dataset I could work with.
- **Data validation:** I checked the number of rows, the data types, and the columns that have the same value in every row. There were 66 of those, and they can't help tell one case from another.
- **Missing-value analysis:** I used the codebook to find missing values that a normal check doesn't see.
- **Defining the target:** I compared columns in a cross-tabulation to work out what the model should predict.
- **Documentation:** I wrote down where each dataset comes from, what it covers and its limits.

## Tech stack for the homicide clearance project

- **Language:** Python
- **Data:** pandas, NumPy
- **Notebooks and charts:** Jupyter, Matplotlib

## How I used AI in the homicide clearance project

I used AI to help me find data sources, like the three in this project. Not everything it suggested was suitable, so I still had to go through each dataset myself.

## What comes next for the homicide clearance project

1. Decide on the definition of "cleared" and explain why.
2. Finish the missing values, and choose which columns the model can use.
3. Build a simple first model, called a baseline, and compare other models with it.
4. Look at where the models make mistakes, and check for bias by location and demographic group.
5. Analyze the Phoenix and Murder Accountability Project data, and compare all three sources. I haven't analyzed those two yet.
