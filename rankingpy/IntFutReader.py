# -*- coding: utf-8 -*-
"""
Created on Sun Dec  6 16:13:39 2026

@author: Mike
"""
from pathlib import Path
import pandas as pd
import teamnametesting as _tnt


def _get_futbol_scores():
    futbol_path = 'C:\\Users\\Mike\\GitLab\\sports_rankings\\International_football\\women'
    substr1 = 'results'

    leauge_scores = []
    for child in Path(futbol_path).iterdir():
        if child.is_file():
            file_name = child.name
            if substr1 in file_name:
                df = pd.read_csv(futbol_path+'\\'+file_name, usecols=['date','home_team','away_team','home_score','away_score'])
                df = df.dropna()
                leauge_scores.append(df)


    ls_df = pd.concat(leauge_scores, ignore_index=True)
    ls_df['date'] = pd.to_datetime(ls_df['date'],format="%Y-%m-%d")
    
    return ls_df

# country_abbrvs = ['mx','us','ca','cz','ni', 'eng', 'ch', 've', 'br', 'gr', 'no', 'nl', 'uy']

# def _parse_fb_text(df, resolve_pks=False):
#     df["away_team"] = df["Away"].str.strip().str.replace('-', ' ').str.replace('–', ' ').str.replace('.', '')
#     df["home_team"] = df["Home"].str.strip().str.replace('-', ' ').str.replace('–', ' ').str.replace('.', '')
#     # check for leading or trailing country names
#     df['away_team'] = df["away_team"].str.replace(r"^[a-z]+ ", "", regex=True)
#     df['home_team'] = df["home_team"].str.replace(r" [a-z]+$", "", regex=True)
    
#     # lower case team names
#     df['away_team'] = df["away_team"].str.lower()
#     df['home_team'] = df["home_team"].str.lower()

#     # TODO: better differentiation of regulation scores, OT scores and games that go to PKs
#     split_df = df['Score'].str.split('–', expand=True)
#     df["home_score"] = split_df[0]
#     df["away_score"] = split_df[1]
#     if resolve_pks:
#     # TODO: figure out the pk situation

#         df['home_score'] = df["home_score"].str.replace(r"[(]\b([0-9]|[1-9][0-9]|100)\b[)]", "", regex=True)
#         df['away_score'] = df["away_score"].str.replace(r"[(]\b([0-9]|[1-9][0-9]|100)\b[)]", "", regex=True)
        
#     else:
#         df['home_score'] = df["home_score"].str.replace(r"[(]\b([0-9]|[1-9][0-9]|100)\b[)]", "", regex=True)
#         df['away_score'] = df["away_score"].str.replace(r"[(]\b([0-9]|[1-9][0-9]|100)\b[)]", "", regex=True)

#     # print(df['home_score'])
#     # print(df['away_score'])

#     df['home_score'] = df["home_score"].astype(int)
#     df['away_score'] = df["away_score"].astype(int)

#     # print(df['Score'])

#     # check for heteronyms in team names
#     hc = df["home_team"].value_counts()
#     ac = df["away_team"].value_counts()
#     # print('\nhc: ', hc)
#     # print('\nac: ', ac)
#     #atc is All Teams Count
#     atc = hc.add(ac, fill_value=0)
#     # print('\natc: ', atc)
#     # run team names through teamnametesting.py to eliminate heteronmys
#     heteronyms = _tnt.check_heteronyms(atc)
#     for nyms in heteronyms:
#         for n in range(len(nyms)-1):
#             print(nyms[0])
#             print("This should change from " + nyms[n+1][0] + " to " + nyms[0][0])
#             df.ix[df["away_team"] == nyms[n+1][0], "away_team"] = nyms[0][0]
#             df.ix[df["home_team"] == nyms[n+1][0], "home_team"] = nyms[0][0]

#     return df



low_play_list = ['Ambazonia',
 'Andalusia',
 'Arameans Suryoye',
 'Artsakh',
 'Asturias',
 'Barawa',
 'Biafra',
 'Brittany',
 'Canary Islands',
 'Canton Ticino',
 'Cascadia',
 'Central Spain',
 'Chameria',
 'Chechnya',
 'Cilento',
 'Corsica',
 'County of Nice',
 'Crimean Tatars',
 'Darfur',
 'Donetsk PR',
 'Délvidék',
 'East Turkestan',
 'Elba Island',
 'Felvidék',
 'Franconia',
 'Galicia',
 'Gozo',
 'Găgăuzia',
 'Hmong',
 'Kabylia',
 'Kernow',
 'Kiribati',
 'Kurdistan',
 'Kárpátalja',
 'Luhansk PR',
 'Madrid',
 'Manchukuo',
 'Marshall Islands',
 'Matabeleland',
 'Micronesia',
 'Niue',
 'Palau',
 'Parishes of Jersey',
 'Quebec',
 'Republic of St. Pauli',
 'Romani people',
 'Rouet-Provence',
 'Ryūkyū',
 'Saarland',
 'Saint Barthélemy',
 'Saint Helena',
 'Saint Pierre and Miquelon',
 'Sark',
 'Saugeais',
 'Sealand',
 'Seborga',
 'Silesia',
 'Somaliland',
 'South Yemen',
 'Surrey',
 'Two Sicilies',
 'United Koreans in Japan',
 'Vatican City',
 'West Papua',
 'Western Sahara',
 'Yorkshire',
 'Yoruba Nation',
 'Panjab',
 'Tibet',
 'Western Armenia',
 'South Ossetia',
 'Ellan Vannin',
 'Chagos Islands',
 'Tamil Eelam',
 'Székely Land',
 'Abkhazia',
 'Raetia',
 'Monaco',
 'Occitania',
 'Provence',
 'Sápmi',
 'Padania',
 'Iraqi Kurdistan',
 'Northern Cyprus'
 ]


def drop_low_play_names(df):
    df = df[~df['away_team'].isin(low_play_list)]
    df = df[~df['home_team'].isin(low_play_list)]
    return df



if __name__ == "__main__":
    df = _get_futbol_scores()
    # df = _parse_fb_text(df)
    # print(df)