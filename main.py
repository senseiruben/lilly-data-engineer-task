
import pandas as pd   
import os, sys

# read all files
goalscorers_file = pd.read_csv(os.path.join(sys.path[0], 'goalscorers.csv'))
results_file = pd.read_csv(os.path.join(sys.path[0], 'results.csv'))
shootouts_file = pd.read_csv(os.path.join(sys.path[0], 'shootouts.csv'))


# Task 1

def avg_goals_between_1900_2000(results):
    """
    gets the average goals per match between the years 1900 and 2000

    Arguements:
        results (dataframe): contains all the data from results.csv

    Returns (float):
        average_goals (float): average amount of goals scored inmatches between 1900 and 2000
    """
    copy = results.copy()

    copy['date'] = pd.to_datetime(copy['date'])
    timeframe_data = copy.query("date >= 1900 and date <= 2000")

    total_goals = timeframe_data['home_score'].sum() + timeframe_data['away_score'].sum()
    average_goals = total_goals / timeframe_data.shape[0]

    return average_goals


# Task 2

def shootout_wins_by_country(shootouts):
    """
    Calculates each countries wins via shootout and orders them alphabetically in a dictionary.

    Arguements:
        shootouts (dataframe): contains all the data in shootouts.csv

    Returns:
        dictionary: country and amount of wins by shootout they have
    """
    country_counter = {}
    for team in shootouts['winner']:
        if team in country_counter:
            country_counter[team] += 1
        else:
            country_counter[team] = 1

    return dict(sorted(country_counter.items()))


# Task 3

def join_files(results, shootouts, goalscorers):
    """
    Merges 3 given csv files into one with keys: date, home_team and away_team

    Arguements:
        results: the results.csv file
        shootouts: the shootouts.csv file
        goalscorers: the goalscorers.csv file

    Returns:
        merged_df (dataframe): returns a file containing the data all merged
    """
    # Key = date, home_team and away_team
    merged_df = results.merge(goalscorers, on=["date","home_team","away_team"], how="left")
    merged_df = merged_df.merge(shootouts, on=["date","home_team","away_team"], how="left")
    return merged_df


# Task 4

def penalty_1_to_1(data):
    """
    Identifies which teams have won via penalty after having scored 1-1

    Arguements:
        data (dataframe): the merged file containing goalscorers, results and shootouts

    Returns:
        winners (list): List of all winners by team name
    """
    penalty_winner = data.query("home_score == 1 and away_score == 1 and winner")
    
    winners = []
    for team in penalty_winner['winner']:
        if team not in winners:
            winners.append(team)

    return winners


# Task 5

def scorer_goals_per_tournament(data):
    """
    Generates a dictionary with every tournament and each player in the tournament,
    Along with how many goals each player has achieved in each tournamnet

    Arguements:
        data (dataframe): The merged data of the three files goalscorers, results and shootouts

    Returns:
        tournaments (dict): All the players and the amount of goals they individually scored within each tournament
    """
    # creates a dataframe with only scorers (like goalscorers but the merged list so it includes tournaments)
    scorers = data.query("scorer.notna()")

    tournaments = {}
    for _, row in scorers.iterrows():
        t = row['tournament']
        s = row['scorer']

        if t not in tournaments:
            tournaments[t] = {}

        if s not in tournaments[t]:
            tournaments[t][s] = 0
        
        tournaments[t][s] += 1

    return tournaments

def percentage_in_tournament(goal_dict):
    """
    Find the top scorer and the percentage of goals they scored compared to
    all the goals scored in the tournament

    Arguements:
        goal_dict (dict): Dictionary containing scorers, their goals and the tournaments in which they scored

    Returns:
        tournament_percentages (dict): Dictionary containing topscorer and the percentage of goals they scored
    """
    tournament_percentages = {}

    for tournament in goal_dict:
        players = goal_dict[tournament]

        total_goals = sum(players.values())

        highest_scorer = None
        highest_goals = 0
        for player, goals in players.items():
            if goals > highest_goals:
                highest_scorer = player
                highest_goals = goals
        
        percentage = (highest_goals / total_goals) * 100

        tournament_percentages[tournament] = {"top_scorer": highest_scorer, "percentage": percentage}
    
    return tournament_percentages


# Task 1
print(avg_goals_between_1900_2000(results_file))

# Task 2
print(shootout_wins_by_country(shootouts_file))

# Task 3
merged_file = join_files(results_file, shootouts_file, goalscorers_file)

# Task 4
print(penalty_1_to_1(merged_file))

# Task 5
scorer_goals = scorer_goals_per_tournament(merged_file)
print(percentage_in_tournament(scorer_goals))
