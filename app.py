import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    import polars as pl
    import altair as al
    import numpy as np
    import pandas as pd

    return mo, np, pl


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Je répertorie les fichiers sources de données
    """)
    return


@app.cell
def _():
    file1 = "data_src/EdStatsCountry.csv"
    file2 = "data_src/EdStatsCountry-Series.csv"
    file3 = "data_src/EdStatsData.csv"
    file4 = "data_src/EdStatsFootNote.csv"
    file5 = "data_src/EdStatsSeries.csv"
    return file1, file2, file3, file4, file5


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Partie 1
    ## 1) Appréhender les jeux de données
    - ligne = "entrée" = "individu" d'un échantillon statistique. Dans notre cas, les individus semblent indépendants entre eux (= chaque ligne est auto-portante)
    - dimension
    - type des caractéristiques (= colonnes):
        - quantitatif:
            - continu
            - discret
        - qualitatif = catégoriel:
            - nominal = nominatif
            - ordinal = hiérarchisé
    - redondance: individus strictement équivalents
    - complétude: nombre de données manquantes
    - statistiques (min, max, moyenne, médiane, distribution)

    ## Choix
    - les colonnes vides sont systématiquement supprimées
    """)
    return


@app.cell
def _(pl):
    # fonction d'élagage des colonnes
    def filter_invalid_columns(df: pl.DataFrame, nc_max: float) -> pl.DataFrame:
        "keep the columns with a null count <= nc_max %"
        return df.select([col.name for col in df.null_count() <= df.height * nc_max / 100 if col.item()])

    return


@app.cell(hide_code=True)
def _(file1, mo):
    mo.md(rf"""
    ## **fichier: {file1}**

    contenu métier:
    - individu = pays
    - caractéristiques = métadonnées (date, type, méthodologie, etc) à propos de métriques générales sur le pays qui ne sont pas contenues dans cette table
    - ces métadonnées sont principalement qualitatives

    contenu statistique:
    - dernière colonne vide
    - beaucoup de colonnes contenant de nombreuses valeurs manquantes
    """)
    return


@app.cell
def _(file1, pl):
    df_country = pl.read_csv(file1, null_values="", infer_schema_length=1000)
    df_country
    return (df_country,)


@app.cell
def _(df_country):
    df_country.is_duplicated().any()
    return


@app.cell
def _(df_country):
    df_country.describe()
    return


@app.cell
def _(df_country, pl):
    df_country_clean_cols = df_country[:, df_country.select(~pl.all().is_null().all()).to_numpy().flatten()]
    return (df_country_clean_cols,)


@app.cell(hide_code=True)
def _(file2, mo):
    mo.md(rf"""
    ## **fichier: {file2}**

    contenu métier:
    - individu = pays
    - caractéristiques = nom et description d'indicateurs 

    contenu statistique:
    - pas de doublon
    - dernière colonne vide
    - sinon toutes les colonnes sont pleines
    """)
    return


@app.cell
def _(file2, pl):
    df_country_ser = pl.read_csv(file2, null_values="", infer_schema_length=1000)
    df_country_ser
    return (df_country_ser,)


@app.cell
def _(df_country_ser):
    df_country_ser.is_duplicated().any()
    return


@app.cell
def _(df_country_ser, pl):
    # Quelles sont les descriptions qui ne sont pas des sources ?
    df_country_ser.select("DESCRIPTION").unique().filter(~pl.all().str.contains("Data sources"))
    return


@app.cell
def _(df_country_ser):
    df_country_ser.describe()
    return


@app.cell
def _(df_country_ser, pl):
    df_country_ser_clean_cols = df_country_ser[:, df_country_ser.select(~pl.all().is_null().all()).to_numpy().flatten()]
    return (df_country_ser_clean_cols,)


@app.cell(hide_code=True)
def _(file3, mo):
    mo.md(rf"""
    ## **fichier: {file3}**

    contenu métier:
    - individus = indicateurs
    - caractéristiques = noms + valeurs

    contenu statistique:
    - pas de doublon
    - dernière colonne vide

    ## Choix
    - les colonnes ne contenant que des données manquantes sont considérées comme inutilisables. Je garde toutes les années avec au moins 1 indicateur présent, car il pourrait se révéler intéressant par la suite (on verra au moment du filtrage métier)
    """)
    return


@app.cell
def _():
    return


@app.cell
def _(file3, pl):
    df_stats_data = pl.read_csv(file3, null_values="", infer_schema_length=500_000)
    df_stats_data
    return (df_stats_data,)


@app.cell
def _(df_stats_data):
    df_stats_data.is_duplicated().any()
    return


@app.cell
def _(df_stats_data):
    df_stats_data.describe()
    return


@app.cell
def _(df_stats_data):
    # Quelle est la répartition du pourcentage de données indisponibles sur toutes les années référencées ?
    (df_stats_data.null_count()/df_stats_data.height * 100).transpose().describe([0.05, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.75, 0.99])
    return


@app.cell
def _(df_stats_data, pl):
    df_stats_data_clean_cols = df_stats_data[:, df_stats_data.select(~pl.all().is_null().all()).to_numpy().flatten()]
    return (df_stats_data_clean_cols,)


@app.cell(hide_code=True)
def _(file4, mo):
    mo.md(rf"""
    ## **fichier: {file4}**

    contenu métier:
    - lignes = identifiants de séries de données
    - caractéristiques = code, année, description

    contenu statistique:
    - pas de doublons
    - dernière colonne vide
    """)
    return


@app.cell
def _(file4, pl):
    df_stats_fn = pl.read_csv(file4, null_values="", infer_schema_length=10000)
    df_stats_fn
    return (df_stats_fn,)


@app.cell
def _(df_stats_fn):
    df_stats_fn.is_duplicated().any()
    return


@app.cell
def _(df_stats_fn):
    df_stats_fn.describe()
    return


@app.cell
def _(df_stats_fn, pl):
    df_stats_fn_clean_cols = df_stats_fn[:, df_stats_fn.select(~pl.all().is_null().all()).to_numpy().flatten()]
    return (df_stats_fn_clean_cols,)


@app.cell(hide_code=True)
def _(file5, mo):
    mo.md(rf"""
    ## **fichier: {file5}**

    contenu métier:
    - lignes = indicateur
    - caractéristiques = descriptions et méthodes

    contenu statistique:
    - pas de doublons
    - de nombreuses colonnes quasiment vide (> 99% de données manquantes)
    """)
    return


@app.cell
def _(file5, pl):
    df_stats_series = pl.read_csv(file5, null_values="", infer_schema_length=10000)
    df_stats_series
    return (df_stats_series,)


@app.cell
def _(df_stats_series):
    df_stats_series.is_duplicated().any()
    return


@app.cell
def _(df_stats_series):
    df_stats_series.describe()
    return


@app.cell
def _(df_stats_series, pl):
    df_stats_series_clean_cols = df_stats_series[:, df_stats_series.select(~pl.all().is_null().all()).to_numpy().flatten()]
    df_stats_series_clean_cols
    return (df_stats_series_clean_cols,)


@app.cell
def _(df_stats_series_clean_cols):
    df_stats_series_clean_cols.describe()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2) Nettoyer la donnée en surface
    - retirer les entrées correspondants à des données qualitatives (ici: nom de pays) non pertinentes
    - utiliser deux méthodes différentes: filtre, jointure
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Par filtrage
    """)
    return


@app.cell
def _(df_country_clean_cols, pl):
    # trouver les entrées ne correspondant pas à des pays dans la table référençant les pays, et en extraire les codes correspondant
    fakes_countries = df_country_clean_cols.filter(
        pl.col("Region").is_null(),
        pl.col("Currency Unit").is_null(),
        ~pl.col("Short Name").str.contains("Nauru")
    ).select("Country Code").to_series()
    fakes_countries
    return (fakes_countries,)


@app.cell
def _(
    df_country_ser_clean_cols,
    df_stats_data_clean_cols,
    df_stats_fn_clean_cols,
    fakes_countries,
):
    # Y-a-t-il des tables qui contiennent des faux pays en plus de la table référençant les pays ?
    print(df_country_ser_clean_cols.select("CountryCode").to_series().is_in(fakes_countries.implode()).any())
    print(df_stats_data_clean_cols.select("Country Code").to_series().is_in(fakes_countries.implode()).any())
    print(df_stats_fn_clean_cols.select("CountryCode").to_series().is_in(fakes_countries.implode()).any())
    return


@app.cell
def _(df_country_clean_cols, fakes_countries, pl):
    # Supprimer les lignes correspondants à ces faux pays dans les autres tableaux qui les contiennent
    df_country_clean = df_country_clean_cols.filter(~pl.col("Country Code").is_in(fakes_countries.implode()))
    df_country_clean
    return (df_country_clean,)


@app.cell
def _(df_stats_data_clean_cols, fakes_countries, pl):
    df_stats_data_clean = df_stats_data_clean_cols.filter(~pl.col("Country Code").is_in(fakes_countries.implode()))
    df_stats_data_clean
    return (df_stats_data_clean,)


@app.cell
def _(df_stats_fn_clean_cols, fakes_countries, pl):
    df_stats_fn_clean = df_stats_fn_clean_cols.filter(~pl.col("CountryCode").is_in(fakes_countries.implode()))
    df_stats_fn_clean
    return (df_stats_fn_clean,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Par jointure
    """)
    return


@app.cell
def _(df_country_clean):
    # Rappel de la table avec les bons pays
    df_country_clean
    return


@app.cell
def _(df_country_clean_cols, df_country_ser_clean_cols):
    # Nettoyage des tables avec des faux pays par jointure avec la table qui ne présente que des bons pays
    df_country_ser_clean_join = df_country_ser_clean_cols.join(df_country_clean_cols, left_on="CountryCode", right_on="Country Code")
    df_country_ser_clean_join
    return


@app.cell
def _(df_country_clean, df_stats_data_clean_cols):
    df_stats_data_clean_join = df_stats_data_clean_cols.join(df_country_clean, on="Country Code")
    df_stats_data_clean_join
    return (df_stats_data_clean_join,)


@app.cell
def _(df_country_clean, df_stats_fn_clean_cols):
    df_stats_fn_clean_join = df_stats_fn_clean_cols.join(df_country_clean, left_on="CountryCode", right_on="Country Code")
    df_stats_fn_clean_join
    return (df_stats_fn_clean_join,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Les tables de données statistiques et de pied de page filtrées par jointure ont moins d'individus que leurs équivalents filtrés directement avec la liste des faux pays
    """)
    return


@app.cell
def _(df_stats_fn_clean, df_stats_fn_clean_join, pl):
    df_stats_fn_clean.filter(~pl.col("CountryCode").is_in(df_stats_fn_clean_join["CountryCode"].implode()))
    return


@app.cell
def _(df_stats_data_clean, df_stats_data_clean_join, pl):
    df_stats_data_clean.filter(~pl.col("Country Code").is_in(df_stats_data_clean_join["Country Code"].implode()))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Les British Virgin Islands sont absentes de la table des pays et des codes d'indicateurs pour ces différents pays.
    ### On les trouve cependant dans les tables de données statistiques et de pied de page.
    ### J'utilise désormais les tables filtrées à partir de la liste des faux pays, car elle contiennent le maximum d'information
    """)
    return


@app.cell
def _(df_stats_data_clean, df_stats_series_clean_cols, pl):
    # Je regarde les indicateurs présents dans la table des séries qui ne le sont pas dans celle des données
    df_stats_series_clean_cols.filter(
        ~pl.col("Indicator Name").is_in(df_stats_data_clean["Indicator Name"].implode())
    )
    # C'est à titre purement indicatif car c'est la table des données qui contient ce qui nous intéresse pour répondre à la problématique
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Partie 2
    ## Identifier la donnée pertinente
    - identifier les catégories métier en lien avec l'objectif
    - filtrer la donnée pour ne garder que ce qui permet de trouver une réponse à l'objectif (peut être fait avant le filtre métier ; à justifier quoi qu'il arrive)
    - filter la donnée pour ne garder que les indicateurs suffisamment complets pour donner suffisamment de visibilité
    - assembler le tout
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## A. Filtrage par indicateurs métier
    """)
    return


@app.cell
def _(df_stats_series_clean_cols):
    df_stats_series_clean_cols["Topic"].value_counts().sort("count")
    return


@app.cell
def _(df_stats_series_clean_cols, pl):
    # Je regarde en quoi consiste les catégories "EMIS", "Laber" et "background"
    df_stats_series_clean_cols.filter(pl.col("Topic").str.contains("EMIS|Laber|Background"))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Liste de sujets supprimés : raisons
    - Learning outcomes : indicateurs trop précis, il nous faut des métriques déjà agrégées en terme de performances des élèves
    - education equality : nous ne faisons pas de charité (et j'ai envie de finir ce projet plus rapidement)
    - Primary : Nous visons les personnes que nous pouvons situer dans leur parcours au sein du upper secondary et du tertiary
    - Literacy : Nous supposons que les personnes ayant atteint le niveau lower secondary sont lettrés, donc nous n'avons pas d'intérêt pour les données d'alphabétisation
    - tout ce qui ne nous indique rien sur les personnes lettrées, en capacité de chercher des cours en ligne niveau lycée (upper secondary) et université (tertiary) :
        - early childhood education
        - education management information system
        - Student assessment
        - Pre-primary
        - Workforce development
        - Early Child development
        - Social protection & Labor
        - School health & School feeding
    - SABER : Seul le sujet "Workforce development" nous intéresse, pour identifier le niveau d'incitation à la formation professionelle. En dehors de celui-ci, les indicateurs SABER semblent évaluer le niveau des efforts humains, organisationnels et financiers pour l'éducation au sein des établissements scolaires conventionnels. Ils ne nous intéressent pas directement, car nous proposons une éducation à distance, indépendante du système scolaire en place.
    - En regardant de plus près, Laber, EMIS et Background ne nous apprennent rien d'intéressant non plus
    """)
    return


@app.cell(hide_code=True)
def _(df_stats_series_clean_cols, mo):
    mo.md(rf"""
    **Jeu de données initial:**
    {df_stats_series_clean_cols.height} indicateurs
    """)
    return


@app.cell
def _(df_stats_series_clean_cols, pl):
    df_stats_series_curated_topics = df_stats_series_clean_cols.remove(
        pl.col("Topic").str.contains("Learning Outcomes") |
        pl.col("Topic").str.contains("Education Equality") |
        pl.col("Topic").str.contains("Primary") |
        pl.col("Topic").str.contains("Literacy") |
        pl.col("Topic").str.contains("Early Childhood Education") |
        pl.col("Topic").str.contains("Student Assessment") |
        pl.col("Topic").str.contains("Pre-primary") |
        (pl.col("Topic").str.contains("SABER") & ~pl.col("Topic").str.contains("Workforce")) |
        pl.col("Topic").str.contains("Laber") |
        pl.col("Topic").str.contains("EMIS") |
        pl.col("Topic").str.contains("Background") |
        pl.col("Topic").str.contains("Early Child Development") |
        pl.col("Topic").str.contains("Social Protection") |
        pl.col("Topic").str.contains("School Health and School Feeding")
    )
    df_stats_series_curated_topics.height
    return (df_stats_series_curated_topics,)


@app.cell(hide_code=True)
def _(df_stats_series_curated_topics, mo):
    mo.md(rf"""
    **Après filtrage des catégories:**
    {df_stats_series_curated_topics.height} indicateurs
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Liste d'indicateurs gardés au sein des sujets gardés

    **Sujet: Attainment**

    ce qui nous intéresse:
    - les personnes de 15 à 39 ans, les autres ayant moins de chance d'être disponibles pour suivre des études ou de se réorienter
    - les personnes ayant acquis le niveau lycée (upper secondary) ou universitaire (tertiary)
    - projections sur le nombre de personnes ayant fini le lower secondary

    **Verdict:**
    9 indicateurs retenus sur le nombre de personnes en capacité de suivre les cours que nous proposons
    """)
    return


@app.cell
def _(df_stats_series_curated_topics, pl):
    df_stats_series_curated_attainment = df_stats_series_curated_topics.filter(
        pl.col("Topic") == "Attainment"
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male|incomplete|years|lower|no education|primary"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("secondary|population"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("15-19") |
        pl.col("Indicator Name").str.to_lowercase().str.contains("20-39")
    )
    df_stats_series_curated_attainment
    return (df_stats_series_curated_attainment,)


@app.cell
def _(df_stats_series_clean_cols, pl):
    df_stats_series_clean_cols.filter(
        pl.col("Topic").str.contains("SABER")
    ).filter(
        ~pl.col("Indicator Name").str.contains("Lever")
    )
    return


@app.cell
def _(df_stats_series_clean_cols, pl):
    df_stats_series_clean_cols.filter(
        pl.col("Topic").str.contains("Laber")
    )
    return


@app.cell
def _():
    return


@app.cell
def _(df_stats_series_curated_topics):
    df_stats_series_curated_topics["Topic"].value_counts().sort("count")
    return


@app.cell
def _(df_stats_series_curated_topics, pl):
    df_stats_series_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("secondary")
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male|gender|vocational|public|private|general"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("upper")
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Sujet: Tertiary**

    même chose que pour le sujet "Secondary"

    **Verdict:**
    indicateur retenu:
    - Nombre de diplômés d'université
    """)
    return


@app.cell
def _(df_stats_series_curated_topics, pl):
    df_stats_series_curated_tertiary = df_stats_series_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("tertiary")
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male|gender|vocational|public|private|general|program"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("grad")
    )
    df_stats_series_curated_tertiary
    return (df_stats_series_curated_tertiary,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Sujet: Population**

    ce qui nous intéresse:
    - population des personnes avec un niveau lycée ou université, en âge de suivre des études ou de se reconvertir
    - population diplômée niveau lycée ou université

    **Verdict:**
    indicateurs retenus:
    - 1 pour le nombre de personnes entre 15 et 24 ans
    - 3 pour le nombre de personnes en âge de poursuivre des études au lycée (upper secondary) ou à l'université (post-secondary, tertiary)
    """)
    return


@app.cell
def _(df_stats_series_curated_topics, pl):
    df_stats_series_curated_population = df_stats_series_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("population"),
        ~pl.col("Topic").str.to_lowercase().str.contains("health"),
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("upper secondary|tertiary|15-24")
    )
    df_stats_series_curated_population
    return (df_stats_series_curated_population,)


@app.cell
def _(df_stats_series_clean_cols, pl):
    df_stats_series_clean_cols.filter(pl.col("Topic").str.contains("Background"))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Sujet: Post-secondary, non tertiary**

    même chose que pour le sujet "Secondary"

    **Verdict:** rien d'intéressant, sujet entièrement filtré
    """)
    return


@app.cell
def _(df_stats_series_curated_topics, pl):
    df_stats_series_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("post-secondary")
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male")
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Sujet: Teachers**

    ce qui nous intéresse:
    - salaire des profs, pour connaitre le coût de recrutement sur place
    - niveau de qualification des profs, et rapport entre élèves et profs qualifiés, pour évaluer la compétitivité de nos cours en ligne

    **Verdict:** indicateurs retenus:
    - 1 pour les salaires annuels à l'entrée dans la profession, niveau lycée
    - 3 pour le taux de profs qualifiés/formés, niveau lycée
    - 2 pour le ratio élèves-profs qualifiés/formés
    """)
    return


@app.cell
def _(df_stats_series_curated_topics, pl):
    df_stats_series_curated_teachers = df_stats_series_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("teachers"),
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male|primary|lower secondary|gender"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("qualified|trained|starting salary"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("upper")    
    )
    df_stats_series_curated_teachers
    return (df_stats_series_curated_teachers,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Sujet: Expenditures**

    ce qui nous intéresse:
    - ce qui concerne principalement l'éducation niveau lycée et université
    - effort de dépenses dans l'éducation

    **Verdict:** indicateurs retenus
    - 1 pour les dépenses liées à l'éducation en pourcentage du PIB
    - 2 pour les dépenses par étudiant niveau lycée + université, en pourcentage du PIB par habitant
    """)
    return


@app.cell
def _(df_stats_series_curated_topics, pl):
    df_stats_series_curated_expenditures = df_stats_series_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("expenditures"),
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male|primary|lower secondary|gender"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("gdp"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("on education|per upper secondary student | per tertiary student")
    )
    df_stats_series_curated_expenditures
    return (df_stats_series_curated_expenditures,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Sujet: Health**

    ce qui nous intéresse:
    - les conditions de santé des personnes avec un niveau lycée ou université, en âge de suivre des études ou de se reconvertir

    **Verdict:** pas de données intéressante sur la santé des personnes, mais plutôt 2 indicateurs de population, 1 statique et 1 dynamique, à ajouter aux indicateurs retenus pour le sujet "Population":
    - 1 pour la population des 15-64 ans
    - 1 pour l'augmentation de la population totale
    """)
    return


@app.cell
def _(df_stats_series_curated_topics, pl):
    df_stats_series_curated_health = df_stats_series_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("health"),
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("15-64, total|growth")
    )
    df_stats_series_curated_health
    return (df_stats_series_curated_health,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Sujet: Economy, infrastructures and communication + workforce development**

    ce qui nous intéresse:
    - ce qui concerne les personnes avec un niveau lycée ou université, en âge de suivre des études ou de se reconvertir
    - le niveau de vie
    - le niveau de numérisation
    - le niveau de connexion à internet

    **Verdict:**
    - 2 indicateurs de numérisation et connexion à internet
    - 2 indicateurs de niveau de vie
    - 3 indicateurs SABER sur le niveau d'investissement dans la formation
    """)
    return


@app.cell
def _(df_stats_series_curated_topics, pl):
    df_stats_series_curated_std_of_living_and_training_effort = df_stats_series_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("economic|infrastructure|workforce")
    ).filter(
        pl.col("Indicator Name").str.to_lowercase().str.contains("computer|internet|gdp per capita \(current|gdp per capita, ppp \(current|workforce"),
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("lever")
    )
    df_stats_series_curated_std_of_living_and_training_effort
    return (df_stats_series_curated_std_of_living_and_training_effort,)


@app.cell(hide_code=True)
def _(df_stats_series_curated, mo):
    mo.md(rf"""
    **Après filtrage des indicateurs:**
    {df_stats_series_curated.height} indicateurs
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Table des indicateurs retenus
    """)
    return


@app.cell
def _(
    df_stats_series_curated_attainment,
    df_stats_series_curated_expenditures,
    df_stats_series_curated_health,
    df_stats_series_curated_population,
    df_stats_series_curated_std_of_living_and_training_effort,
    df_stats_series_curated_teachers,
    df_stats_series_curated_tertiary,
    pl,
):
    df_stats_series_curated = pl.concat(
        [
            df_stats_series_curated_attainment,
            df_stats_series_curated_tertiary,
            df_stats_series_curated_population,
            df_stats_series_curated_teachers,
            df_stats_series_curated_expenditures,
            df_stats_series_curated_health,
            df_stats_series_curated_std_of_living_and_training_effort
        ]
    )
    df_stats_series_curated
    return (df_stats_series_curated,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Tables des données passées et des projections

    On sépare la table des données en deux tables.
    En effet, certains indicateurs sont uniquement historiques (de 1972 à 2016), tandis que d'autres sont uniquement des projections (de 2020 à 2100). Les années 2010 et 2015 contiennent des données historiques et de projection. Je choisis de garder:
    - d'un côté le passé proche, de 2010 à 2016 (on retire donc les données de projection de 2010 et 2015), pour analyser les valeurs les plus récentes disponibles, et donc les plus représentatives de l'état actuel du monde
    - de l'autre les 20 prochaines années, pour ne pas analyser un futur à trop long terme, l'incertitude des projections et des ambitions de l'entreprise ne faisant qu'augmenter à mesure qu'on avance dans le temps
    """)
    return


@app.cell
def _(df_stats_data_clean, np, pl):
    # --- colonnes contenant les valeurs d'indicateurs par année ---
    cols_years = np.array(df_stats_data_clean.select(pl.col(pl.Float64)).columns, dtype=int)

    # Le passé jusqu'à l'année d'assemblage du jeu de données
    cols_of_interest_past = cols_years[(cols_years>=2010) & (cols_years<2020)].astype(str)

    # Le futur à partir de nos jours (2026, donc on prend le point de départ le plus proche = 2025)
    cols_of_interest_projection = cols_years[(cols_years>2020) & (cols_years <= 2045)].astype(str)

    # colonnes contenant les caractéristiques qualitatives des indicateurs
    cols_strings = np.array(df_stats_data_clean.select(pl.col(pl.String)).columns)

    # --- création du masque pour séparer indicateurs historiques et indicateurs de projection ---
    mask_projection_indicators = df_stats_data_clean.select(
        ~pl.all_horizontal(pl.col(cols_of_interest_projection).is_null())
    ).to_series()

    # --- création du masque pour filtrer les indicateurs passés sans aucune valeur renseignée ---
    mask_null_past_indicators = df_stats_data_clean.select(
        at_least_one_non_null = pl.all_horizontal(pl.col(cols_of_interest_past).is_null())
    ).to_series()
    return (
        cols_of_interest_past,
        cols_of_interest_projection,
        cols_strings,
        mask_null_past_indicators,
        mask_projection_indicators,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Table des données historiques, avec indicateurs vides filtrés**
    """)
    return


@app.cell
def _(
    cols_of_interest_past,
    cols_strings,
    df_stats_data_clean,
    mask_null_past_indicators,
    mask_projection_indicators,
    pl,
):
    df_stats_data_curated_past = df_stats_data_clean.select(
        pl.col(cols_strings),
        pl.col(cols_of_interest_past)
    ).filter(
        ~mask_projection_indicators,
        ~mask_null_past_indicators,
    )
    df_stats_data_curated_past
    return (df_stats_data_curated_past,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Table des données de projection**
    """)
    return


@app.cell
def _(
    cols_of_interest_projection,
    cols_strings,
    df_stats_data_clean,
    mask_projection_indicators,
    pl,
):
    df_stats_data_curated_projection = df_stats_data_clean.select(
        pl.col(cols_strings),
        pl.col(cols_of_interest_projection)
    ).filter(
        mask_projection_indicators
    )
    df_stats_data_curated_projection
    return (df_stats_data_curated_projection,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Assemblage des indicateurs intéressants ET qui portent sur la période d'intérêt dans une unique table

    - une pour les données historiques
    - une pour les données de projection
    """)
    return


@app.cell
def _(df_stats_data_curated_past, df_stats_series_curated):
    df_stats_curated_joined_past = df_stats_data_curated_past.join(df_stats_series_curated, left_on="Indicator Code", right_on="Series Code")
    df_stats_curated_joined_past
    return


@app.cell
def _(df_stats_data_curated_projection, df_stats_series_curated):
    df_stats_curated_joined_projection = df_stats_data_curated_projection.join(df_stats_series_curated, left_on="Indicator Code", right_on="Series Code")
    df_stats_curated_joined_projection
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## B. filtrage par méthode statistique
    """)
    return


@app.cell(hide_code=True)
def _(df_stats_data_clean, pl):
    # Table longue contenant la valeur de chaque indicateur pour chaque année pour chaque pays
    df_stats_data_clean_long = df_stats_data_clean.unpivot(
        pl.col(pl.Float64),
        index=["Country Name", "Indicator Code", "Indicator Name"],
        variable_name="year"
    )

    # Table longue contenant la proportion de valeurs non nulles pour chaque couple (indicateur, année) 
    df_indicator_year_non_null_proportion = df_stats_data_clean_long.group_by(
        ["Indicator Code","Indicator Name", "year"],
        maintain_order=True
    ).agg(
        proportion_non_null = pl.col("value").is_not_null().mean()
    )
    return df_indicator_year_non_null_proportion, df_stats_data_clean_long


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Proportion de valeurs (et donc d'indicateurs) renseignées par année:**

    en dehors de 2016, pour laquelle il n'y a que 2% de données disponibles et qui est donc probablement l'année d'assemblage de ce jeu de données, et 2014 avec 13%, il y a au moins 15% de données disponibles pour les années à partir de 2000.
    2015 a un taux de remplissage assez faible compte tenu du fait qu'elle cumule données historiques et projetées. Cela corrobore l'hypothèse d'un jeu de données assemblés en 2016, qui manque d'informations sur l'année d'assemblage et les deux précédentes.

    le remplissage maximum est atteint pour les années 2000, 2005 et 2010 (seule année, avec 2015, qui cumule données passées et projections)..
    On remarque une hausse tandancielle du remplissage au fur et à mesure des années.

    On remarque également que les années multiples de 5 ont un remplissage bien plus élevé que les années alentours, ce qui permet de supposer qu'un nombre significatif d'indicateurs sont calculés tous les 5 ans

    les projections (années 2020 à 2100, 2010 et 2015 exclues car elles cumulent les informations historiques et projetées) voient toutes 6.4% de valeurs renseignées
    """)
    return


@app.cell(hide_code=True)
def _(df_indicator_year_non_null_proportion, pl):
    df_year_non_null_proportion = df_indicator_year_non_null_proportion.group_by(
        "year",
        maintain_order=True
    ).agg(
        pl.col("proportion_non_null").mean()
    ).sort(
        "proportion_non_null",
        descending=True
    )

    df_year_non_null_proportion
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Proportion de valeurs (et donc d'années) renseignées par indicateur:**
    """)
    return


@app.cell(hide_code=True)
def _(df_indicator_year_non_null_proportion, pl):
    df_indicator_non_null_proportion = df_indicator_year_non_null_proportion.group_by(
        "Indicator Name",
        maintain_order=True
    ).agg(
        pl.col("proportion_non_null").mean()
    ).sort(
        "proportion_non_null",
        descending=True
    )

    df_indicator_non_null_proportion
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Sélections d'années et d'indicateurs

    1) Pour les données historiques, nous avons vu que les années les plus riches sont globalement les plus récentes, sauf les 3 dernières: 2014, 2015 et 2016.

    Les années 2010 à 2013 sont récentes et relativement bien renseignées. Nous allons donc prendre tous les indicateurs qui sont renseignés sur au moins une de ces années et prendre la valeur la plus à jour pour les cas multiples.

    2) Nous laissons de côté les projections et les intégreront plus tard si jugé nécessaire
    """)
    return


@app.cell(hide_code=True)
def _(df_stats_data_clean_long, pl):
    # Table longue contenant le nombre de valeurs non nulles (et donc le nombre de pays renseignés) pour chaque couple (indicateur, année) 
    df_indicator_year_nb_filled_countries = df_stats_data_clean_long.group_by(
        ["Indicator Code", "Indicator Name", "year"],
        maintain_order=True
    ).agg(
        nb_country_with_info = pl.col("value").is_not_null().sum()
    ).sort(
        "nb_country_with_info",
        descending=True
    )

    df_indicator_year_nb_filled_countries
    return (df_indicator_year_nb_filled_countries,)


@app.cell(hide_code=True)
def _(df_curated_statistically, mo):
    mo.md(rf"""
    ### En regardant les statistiques d'abord (maximum, parmi les années sélectionnées, du nombre de pays renseignés), puis en filtrant peu à peu sur les indicateurs métier intéressants, on obtient {df_curated_statistically.height} indicateurs, dont voici les 15 les plus renseignés:
    """)
    return


@app.cell(hide_code=True)
def _(df_indicator_year_nb_filled_countries, pl):
    df_curated_statistically = df_indicator_year_nb_filled_countries.filter(
        pl.col("year") > "2009",
        pl.col("year") < "2014",
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("projection|male|gender|(years)|primary|public|private|abroad|inhabitants|general|isced|vocational|on secondary|on tertiary|teachers in"),
        (pl.col("Indicator Name").str.to_lowercase().str.contains("upper secondary|tertiary|internet|computer|pupil-teacher|expenditure|gdp per capita \(cu")
         &
         ~pl.col("Indicator Name").str.to_lowercase().str.contains("barro")
        )
        |
        pl.col("Indicator Name").str.to_lowercase().str.contains("15-64, total")
        |
        (pl.col("Indicator Name").str.to_lowercase().str.contains("barro")
        &
         pl.col("Indicator Name").str.to_lowercase().str.contains("15\+")
        &
         pl.col("Indicator Name").str.to_lowercase().str.contains("secondary|tertiary")
        & ~pl.col("Indicator Name").str.to_lowercase().str.contains("incomplete")
        )
        |
        pl.col("Indicator Name").str.to_lowercase().str.contains("graduation ratio from lower")
    
    ).group_by(
        "Indicator Name"
    ).agg(
        pl.col("nb_country_with_info").max()
    ).sort(
        "nb_country_with_info",
        descending=True
    )

    df_curated_statistically[:15]
    return (df_curated_statistically,)


@app.cell(hide_code=True)
def _(df_curated_statistically2, mo):
    mo.md(rf"""
    ### En regardant les statistiques d'abord, puis en filtrant sur les indicateurs métiers (historiques uniquement) sélectionnés en A., on obtient {df_curated_statistically2.height} indicateurs, dont voici les 15 les plus renseignés:
    """)
    return


@app.cell(hide_code=True)
def _(df_indicator_year_nb_filled_countries, df_stats_series_curated, pl):
    df_curated_statistically2 = df_indicator_year_nb_filled_countries.filter(
        pl.col("year") > "2009",
        pl.col("year") < "2014",
        pl.col("Indicator Name").is_in(df_stats_series_curated["Indicator Name"].implode())
    ).group_by(
        "Indicator Name"
    ).agg(
        pl.col("nb_country_with_info").max()
    ).sort(
        "nb_country_with_info",
        descending=True
    )

    df_curated_statistically2[:15]
    return (df_curated_statistically2,)


@app.cell(hide_code=True)
def _(mo, nb_kept):
    mo.md(rf"""
    ### En concaténant les deux tables, en retirant les doublons et en triant à nouveau par niveau de renseignement, on obtient les {nb_kept} meilleurs indicateurs suivants, que je choisis de garder:
    """)
    return


@app.cell(hide_code=True)
def _(df_curated_statistically, df_curated_statistically2, pl):
    nb_kept = 15

    df_final_indicators = pl.concat(
        [df_curated_statistically,
         df_curated_statistically2]
    ).sort(
        "nb_country_with_info",
        descending=True
    ).unique(
        keep="first",
        maintain_order=True
    )[:nb_kept]

    df_final_indicators
    return df_final_indicators, nb_kept


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## C. Table finale (format large)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Je concatène les années en prenant la valeur la plus à jour (= la dernière valeur non nulle)
    """)
    return


@app.cell(hide_code=True)
def _(df_final_indicators, df_stats_data_clean_long, pl):
    df_curated_final = df_stats_data_clean_long.filter(
        pl.col("year") <= "2013",
        pl.col("year") >= "2010",
        pl.col("Indicator Name").is_in(df_final_indicators["Indicator Name"].implode())
    ).drop(
        "Indicator Code"
    ).group_by(
        ["Country Name", "Indicator Name"],
        maintain_order=True
    ).agg(
        pl.col("value").drop_nulls().last()
    ).pivot(
        "Indicator Name",
        index="Country Name"
    )

    df_curated_final
    return (df_curated_final,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Partie 3
    ## Visualisation de la donnée
    - analyser la corrélation entre indicateurs et la visualiser, puis filtrer les redondances
    - visualiser la distribution des indicateurs pour trouver une réponse finale à la problématique (et éventuellement présenter certaines incertitudes = intervalles de confiance)
    - Préparer une présentation pour la narration basée sur les données
    - Organiser le code dans un projet reproductible
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## A. identifier les indicateurs redondants
    """)
    return


@app.cell
def _():
    import seaborn as sns

    return (sns,)


@app.cell
def _(df_curated_final, sns):
    mat_pearson = df_curated_final.drop(
        "Country Name"    
    ).to_pandas().corr()

    sns.heatmap(mat_pearson)
    return


@app.cell
def _(df_curated_final, sns):
    mat_spearman = df_curated_final.drop(
        "Country Name"    
    ).to_pandas().corr("spearman")

    sns.heatmap(mat_spearman)
    return (mat_spearman,)


@app.cell
def _(mat_spearman):
    mat_spearman.filter(
        cond=mat_spearman > 0.7
    )
    return


if __name__ == "__main__":
    app.run()
