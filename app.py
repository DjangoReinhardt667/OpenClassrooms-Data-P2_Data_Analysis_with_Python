import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    import marimo as mo
    import polars as pl
    import altair as al

    return mo, pl


@app.cell
def _():
    file1 = "data_src/EdStatsCountry.csv"
    file2 = "data_src/EdStatsCountry-Series.csv"
    file3 = "data_src/EdStatsData.csv"
    file4 = "data_src/EdStatsFootNote.csv"
    file5 = "data_src/EdStatsSeries.csv"
    return file1, file2, file3, file4, file5


@app.cell
def _(pl):
    # tentative d'aller chercher une liste de pays cohérente sur le site de la banque mondiale...liste qui s'évère en core plus large que la liste du CSV EdStatsCountry, donc elle ne me sert à rien
    df_countries = pl.read_excel("data_src/CLASS_2026_10_08.xlsx", columns=[0,1])
    codes_ok = df_countries.get_column("Code")
    codes_ok
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Partie 1
    ## 1) Appréhender les jeux de données
    - sens d'une ligne (= entrée = record = "individu" dans un échantillon statistique: ici indépendant entre eux)
    - dimension
    - type (quantitatif: continu ou discret, qualitatif=catégoriel: nominal=nominatif ou ordinal=hiérarchisé)
    - redondance
    - complétude
    - statistiques (min, max, moyenne, médiane, distribution)
    """)
    return


@app.cell
def _(pl):
    def filter_invalid_columns(df: pl.DataFrame, nc_max: float) -> pl.DataFrame:
        "keep the columns with a null count <= nc_max %"
        return df.select([col.name for col in df.null_count() <= df.height * nc_max / 100 if col.item()])

    return (filter_invalid_columns,)


@app.cell(hide_code=True)
def _(file1, mo):
    mo.md(rf"""
    **fichier: {file1}**
    - ligne = pays
    - pas de doublon (= pas d'individus dupliqués = pas de lignes identiques)
    - dernière colonne vide
    - beaucoup de colonnes contenant de nombreuses valeurs manquantes

    ## Choix
    - les colonnes contenant plus du quart de données manquantes sont considérées comme inutilisables
    """)
    return


@app.cell
def _(file1, pl):
    df_country = pl.read_csv(file1, null_values="", infer_schema_length=1000)
    df_country
    return (df_country,)


@app.cell
def _(df_country):
    df_country.describe()
    return


@app.cell
def _(df_country, filter_invalid_columns):
    df_country_goodcols = filter_invalid_columns(df_country, 75)
    df_country_goodcols
    return (df_country_goodcols,)


@app.cell(hide_code=True)
def _(file2, mo):
    mo.md(rf"""
    **fichier: {file2}**
    - ligne = pays
    - pas de doublon
    - dernière colonne vide: retirée
    """)
    return


@app.cell
def _(file2, pl):
    df_country_ser = pl.read_csv(file2, null_values="", infer_schema_length=1000)
    df_country_ser
    return (df_country_ser,)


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
def _(df_country_ser):
    df_country_ser_good_cols = df_country_ser.drop("")
    df_country_ser_good_cols
    return (df_country_ser_good_cols,)


@app.cell(hide_code=True)
def _(file3, mo):
    mo.md(rf"""
    **fichier: {file3}**
    - ligne = indicateur
    - pas de doublon
    - dernière colonne vide: retirée

    ## Choix
    - les colonnes ne contenant que des données manquantes sont considérées comme inutilisables. Je garde toutes les années avec au moins 1 indicateur présent, car il pourrait se révéler intéressant par la suite (on verra au moment du filtrage métier)
    """)
    return


@app.cell
def _():
    return


@app.cell
def _(file3, pl):
    df_stats_data = pl.read_csv(file3, null_values="", infer_schema_length=10000)
    df_stats_data
    return (df_stats_data,)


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
def _(df_stats_data, filter_invalid_columns):
    df_stats_data_good_cols = filter_invalid_columns(df_stats_data, 99.99)
    df_stats_data_good_cols
    return (df_stats_data_good_cols,)


@app.cell(hide_code=True)
def _(file4, mo):
    mo.md(rf"""
    **fichier: {file4}**
    - ligne = série de données (identifiée par code + année)
    - pas de doublons
    - dernière colonne vide: retirée
    """)
    return


@app.cell
def _(file4, pl):
    df_stats_fn = pl.read_csv(file4, null_values="", infer_schema_length=10000)
    df_stats_fn
    return (df_stats_fn,)


@app.cell
def _(df_stats_fn):
    df_stats_fn.describe()
    return


@app.cell
def _(df_stats_fn):
    df_stats_fn_good_cols = df_stats_fn.drop("")
    return (df_stats_fn_good_cols,)


@app.cell(hide_code=True)
def _(file5, mo):
    mo.md(rf"""
    **fichier: {file5}**
    - ligne = indicateur
    - pas de doublons

    ## Choix

    Toutes les colonnes avec 99% ou plus de données manquantes sont supprimées
    """)
    return


@app.cell
def _(file5, pl):
    df_stats_series = pl.read_csv(file5, null_values="", infer_schema_length=10000)
    df_stats_series
    return (df_stats_series,)


@app.cell
def _(df_stats_series):
    df_stats_series.describe()
    return


@app.cell
def _(df_stats_series, filter_invalid_columns):
    df_stats_series_good_cols = filter_invalid_columns(df_stats_series, 99)
    df_stats_series_good_cols
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2) Nettoyer la donnée en surface
    - retirer les entrées correspondants à des données qualitatives (ici: nom de pays) non pertinentes
    - utiliser deux méthodes différentes: filtre, jointure
    """)
    return


@app.cell
def _(df_country_goodcols, pl):
    # trouver les entrées ne correspondant pas à des pays dans la table référençant les pays, et en extraire les codes correspondant
    fakes_countries = df_country_goodcols.filter(
        pl.col("Region").is_null(),
        pl.col("Currency Unit").is_null(),
        ~pl.col("Short Name").str.contains("Nauru")
    ).select("Country Code").to_series()
    fakes_countries
    return (fakes_countries,)


@app.cell
def _(
    df_country_ser_good_cols,
    df_stats_data_good_cols,
    df_stats_fn_good_cols,
    fakes_countries,
):
    # Y-a-t-il des tables qui contiennent des faux pays en plus de la table référençant les pays ?
    print(df_country_ser_good_cols.select("CountryCode").to_series().is_in(fakes_countries.implode()).any())
    print(df_stats_data_good_cols.select("Country Code").to_series().is_in(fakes_countries.implode()).any())
    print(df_stats_fn_good_cols.select("CountryCode").to_series().is_in(fakes_countries.implode()).any())
    return


@app.cell
def _(df_country_goodcols, fakes_countries, pl):
    # Supprimer les lignes correspondants à ces faux pays dans les autres tableaux qui les contiennent
    df_country_clean = df_country_goodcols.filter(~pl.col("Country Code").is_in(fakes_countries.implode()))
    df_country_clean
    return


@app.cell
def _(df_stats_data_good_cols, fakes_countries, pl):
    df_stats_data_clean = df_stats_data_good_cols.filter(~pl.col("Country Code").is_in(fakes_countries.implode()))
    df_stats_data_clean
    return


@app.cell
def _(df_stats_fn_good_cols, fakes_countries, pl):
    df_stats_fn_clean = df_stats_fn_good_cols.filter(~pl.col("CountryCode").is_in(fakes_countries.implode()))
    df_stats_fn_clean
    return


@app.cell
def _(df_country_goodcols, df_country_ser_good_cols):
    # Nettoyage des tables avec des faux pays par jointure "inner" avec la table des pays-séries qui n'a que des bons pays
    df_country_clean_join = df_country_ser_good_cols.join(df_country_goodcols, left_on="CountryCode", right_on="Country Code")
    df_country_clean_join
    return


@app.cell
def _(df_country_ser_good_cols, df_stats_data_good_cols):
    df_stats_data_clean_join = df_country_ser_good_cols.join(df_stats_data_good_cols, left_on="CountryCode", right_on="Country Code")
    df_stats_data_clean_join
    return


@app.cell
def _(df_country_ser_good_cols, df_stats_data_good_cols):
    df_stats_fn_clean_join = df_country_ser_good_cols.join(df_stats_data_good_cols, left_on="CountryCode", right_on="Country Code")
    df_stats_fn_clean_join
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Partie 2
    ## Identifier la donnée d'intérêt
    - identifier les catégories métier en lien avec l'objectif
    - filtrer la donnée pour ne garder que ce qui permet de trouver une réponse à l'objectif (peut être fait avant le filtre métier ; à justifier quoi qu'il arrive)
    - filter la donnée pour ne garder que les indicateurs suffisamment complets pour donner suffisamment de visibilité
    - assembler le tout
    """)
    return


@app.cell
def _():
    return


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


if __name__ == "__main__":
    app.run()
