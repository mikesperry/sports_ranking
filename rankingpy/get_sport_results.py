# -*- coding: utf-8 -*-
"""
Created on Sat Nov 14 13:56:51 2026

@author: Mike

going to try to grab data from sports-reference
Provided by <a href="https://www.sports-reference.com/sharing.html?utm_source=direct&utm_medium=Share&utm_campaign=ShareTool">FBref.com</a>: <a href="https://fbref.com/en/comps/8/2025-2026/schedule/2025-2026-Champions-League-Scores-and-Fixtures?sr&utm_source=direct&utm_medium=Share&utm_campaign=ShareTool#sched_all">View Original Table</a><br>Generated 11/14/2026.

"""


from io import StringIO
import pandas as pd
import rankutils as _ru





def _get_scores():
    url = 'https://fbref.com/en/comps/8/2025-2026/schedule/2025-2026-Champions-League-Scores-and-Fixtures#all_sched_all'
    
    soup = _ru.sportsrefdata(url)
    games = soup.find_all()
    game = ''
    for x in games:
        game = str(x)

    print(game)
    TESTDATA = StringIO(game)
    df = pd.read_csv(TESTDATA, delimiter='\t')
    
    return df



if __name__ == "__main__":
    df = _get_scores()
    print(df)