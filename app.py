import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full", layout_file="layouts/app.slides.json")


@app.cell(hide_code=True)
def _():
    # --- Imports ---

    # gestion de fichier
    from pathlib import Path
    # Interface / présentation
    import marimo as mo
    # Maths / matrices
    import numpy as np
    # Dataframes
    import pandas as pd
    import polars as pl
    import polars.selectors as cs
    # Visualisation
    import altair as alt
    import seaborn as sns

    return Path, alt, cs, mo, np, pl, sns


@app.cell(hide_code=True)
def _(Path):
    # sources de données
    file1 = Path("data_src/EdStatsCountry.csv")
    file2 = Path("data_src/EdStatsCountry-Series.csv")
    file3 = Path("data_src/EdStatsData.csv")
    file4 = Path("data_src/EdStatsFootNote.csv")
    file5 = Path("data_src/EdStatsSeries.csv")
    return file1, file2, file3, file4, file5


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Vocabulaire
    - donnée **structurée**: **table** ou ensemble de tables composées de lignes et de colonnes.
    - ligne: **entrée** (= individu ; en termes statistique).
    - colonne: **variable / caractéristique**. Ses **valeurs** partagent un même **type**, qui peut être de nature:
        - **quantitative**:
            - **continue**
            - **discrète**
        - **qualitative / catégorielle**:
            - **nominale / nominative**
            - **ordinale / hiérarchisée**
    - **schéma**: Pour une table, le schéma est l'ensemble des noms et types des colonnes
    - **redondance**: lorqu'il y a des **doublons**, c'est-à-dire lorsque plusieurs entrées sont égales (toutes leurs variables sont égales une à une). Il n'y a pas d'entrée redondante lorsque toutes les entrées sont **uniques**.
    - **complétude**: proportion de valeurs renseignées pour une entrée/variable.
    - **incomplétude**: proportion de valeurs manquantes pour une entrée/variable.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Outils

    J'utilise **Marimo** plutôt que **Jupyter** pour:
    - générer du code Python pur facilement versionnable avec Git (plutôt que des fichiers JSON qui changent à chaque exécution d'une cellule de notebook, sans modification de code source)
    - Avoir la possibilité native de générer une application Web (en Wasm) à partir du code Python
    - Utiliser les solutions intégrées de présentation graphique des résultats

    J'utilise **Polars** plutôt que **Pandas** pour:
    - gérer plus finement et de manière plus pratique les types
    - me familiariser avec une syntaxe plus proche du SQL, et compatible avec les optimisations de requêtes (predicate/projection pushdown, query planning, pruning, etc) permises par les systèmes de gestion de base de données relationnelles comme **PostgreSQL** ou **DuckDB**, et aussi par la classe **lazyframe** de Polars.

    **note:**  
    Par soucis de praticité, je souhaite utiliser certaines fonctionnalités de Pandas, et sa meilleure compatibilité avec Seaborn. J'exporte donc certains dataframes de Polars vers Pandas. Pour que les types soient maintenus lors de l'export, et que le dataframe Pandas ne soit qu'une vue du dataframe Polars plutôt qu'une copie, je télécharge la bibliothèque **pyarrow** afin que Pandas l'utilise par défaut.

    J'utilise **Altair** plutôt que **Matplotlib** pour la visualisation pour sa syntaxe déclarative simple et son intégration native dans l'API de Polars.
    """)


@app.cell
def _():
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Commentaires

    - Le code qui m'a permis d'explorer la donnée mais qui ne retourne ni information intéressante à afficher ni variable utilisée ailleurs est désactivé. Il peut être réactivé et joué pour reproduire (en partie) l'exploration que j'ai menée.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Partie 1: découvrir et nettoyer les jeux de données
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Découverte des jeux de données
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Tâches

    Importer:
    - comprendre/inférer le type de chaque colonne
    - indiquer les chaines de caractères à interpréter comme une valeur manquante

    Analyser:
    - le schéma du dataframe
    - le sens des entrées
    - les statistiques des variables quantitatives
    - les statistiques des variables catégorielles

    Nettoyer:
    - retirer les éventuels doublons
    - retirer les éventuelles colonnes vides
    """)


@app.cell(hide_code=True)
def _(file1, mo):
    mo.md(rf"""
    ## fichier: {file1.name}
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Détails d'exploration de la donnée:**

    On remarque à l'import que:
    - les valeurs manquantes ont été encodées comme la représentation d'une chaine de caractères vide "" plutôt que comme l'absence totale de caractères, il faut l'indiquer explicitement lorsqu'on importe avec Polars (Pandas interpète "" comme une valeur manquante par défaut). **Ceci est vrai pour toutes les tables à venir**
    - la colonne "Latest water withdrawal data" contient quasiment uniquement des entiers mais une entrée contient des lettres: "2005. Includes South Sudan."

    Concernant le second point, Polars lève une erreur lorsqu'il arrive à cette ligne du CSV et qu'il a déjà inféré, en se basant sur les 100 (valeur par défaut) premières valeurs, que la colonne est de type entier.

    - On augmente donc le nombre de valeurs sur lequel se base Polars pour inférer un type pour les colonnes, ainsi la colonne est entièrement lue et identifiée comme de type chaine de caractères.
    - On supprime les caractères non numériques dans la colonne identifiée comme problématique
    - puis on la coonvertit en type entier

    On remarque que d'autres colonnes sont censées contenir des entiers (des années) mais contiennent également des lettres, ou des caractères spéciaux pour signifier plusieurs années, et sont donc inférées de type chaine de caractères. Nous les laissons telles quelles car l'import ne bloque plus. Si jamais ces valeurs mal modélisées posent problème plus tard dans l'analyse, nous reviendrons sur ce nettoyage.
    """)


@app.cell(hide_code=True)
def _(file1, pl):
    df_country = pl.read_csv(file1, null_values="", infer_schema_length=1000)
    return (df_country,)


@app.cell(disabled=True, hide_code=True)
def _(df_country):
    # les deux colonnes "Short Name" et "Table Name" sont-elles égales ?
    df_country.filter(
        df_country["Short Name"] != df_country["Table Name"]
    )


@app.cell(hide_code=True)
def _(df_country, mo, pl):
    mo.md(rf"""
    **entrées / colonnes inutiles:**
    - {df_country.is_duplicated().sum()} doublon(s)
    - {df_country.select(pl.all().is_empty(ignore_nulls=True)).sum_horizontal()[0]} colonne(s) vide(s)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **table nettoyée:**
    """)


@app.cell(hide_code=True)
def _(df_country, pl):
    # Retire les colonnes vides et les doublons
    _mask_empty_cols = df_country.select(
        ~pl.all().is_empty(ignore_nulls=True)
    ).to_numpy().flatten()

    df_country_clean = df_country[:, _mask_empty_cols].with_columns(
        pl.col("Latest water withdrawal data").str.replace_all(r"\D", "").cast(pl.Int64)
    )

    # afficher le résultat
    df_country_clean
    return (df_country_clean,)


@app.cell(hide_code=True)
def _(df_country_clean, mo):
    mo.md(rf"""

    - 1 entrée = 1 pays
    - variables:
        - identifiants (noms, codes)
        - métadonnées (dates de mesures/études, fraicheur de comptes/études, notes, ...)
        - données (région, catégorie, système de commerce, ...)
    - proportion de valeurs manquantes:  {df_country_clean.null_count().sum_horizontal()[0] /  (df_country_clean.height * df_country_clean.width) * 100} %
    """)


@app.cell(hide_code=True)
def _(df_country_clean):
    df_country_clean.to_pandas(use_pyarrow_extension_array=True).info(verbose=False)


@app.cell(disabled=True, hide_code=True)
def _(df_country_clean):
    # proportion de valeurs manquantes par colonne
    (df_country_clean.null_count() / df_country_clean.height * 100).unpivot(
        value_name="% missing"
    ).sort("% missing", descending=True)


@app.cell(disabled=True, hide_code=True)
def _(cs, df_country_clean):
    # statistiques descriptives pour variables quantitatives
    df_country_clean.select(
        cs.numeric()
    ).describe()


@app.cell(disabled=True, hide_code=True)
def _(df_country_clean):
    # statistiques descriptives pour variables qualitatives (exemple pour une variable)
    df_country_clean["Latest agricultural census"].value_counts().sort("count", descending=True)


@app.cell(hide_code=True)
def _(file2, mo):
    mo.md(rf"""
    ## fichier: {file2.name}
    """)


@app.cell(hide_code=True)
def _(file2, pl):
    df_country_indcode = pl.read_csv(file2, null_values="", infer_schema_length=100)
    return (df_country_indcode,)


@app.cell(disabled=True, hide_code=True)
def _(df_country_indcode, pl):
    # Quelles sont les descriptions qui ne sont pas des sources ?
    df_country_indcode.select("DESCRIPTION").unique().filter(~pl.all().str.contains("Data sources"))


@app.cell(disabled=True, hide_code=True)
def _(df_country_indcode):
    # unicité du couple (pays, indicateur) ?
    df_country_indcode.n_unique(subset=["CountryCode", "SeriesCode"]) / df_country_indcode.height


@app.cell(hide_code=True)
def _(df_country_indcode, mo, pl):
    mo.md(rf"""
    **entrées / colonnes inutiles:**
    - {df_country_indcode.is_duplicated().sum()} doublon(s)
    - {df_country_indcode.select(pl.all().is_empty(ignore_nulls=True)).sum_horizontal()[0]} colonne(s) vide(s)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **table nettoyée:**

    **note:**  
    Je renomme les colonnes dont les noms ne présentent pas d'espaces entre les mots, pour qu'elles se nomment de la même manière que les colonnes équivalentes des autres tables.  
    **Je choisis arbitrairement l'écriture avec espace comme standard**. Je renommerai les noms des colonnes des autres tables en conséquence.
    """)


@app.cell(hide_code=True)
def _(df_country_indcode, pl):
    # retirer les colonnes vides et les doublons
    _mask_empty_cols = df_country_indcode.select(
        ~pl.all().is_empty(ignore_nulls=True)
    ).to_numpy().flatten()

    df_country_indcode_clean = df_country_indcode[:, _mask_empty_cols].rename(
        {
            "CountryCode": "Country Code",
            "SeriesCode": "Series Code"
        }
    )

    # afficher le résultat
    df_country_indcode_clean
    return (df_country_indcode_clean,)


@app.cell(hide_code=True)
def _(df_country_indcode_clean, mo):
    mo.md(rf"""

    - 1 entrée = 1 couple (pays, indicateur)
    - variables:
        - identifiants (nom de pays, code d'indicateur)
        - méta-donnée (appelée "description") sur les identifiants: sources de l'indicateur ou précision sur ce qu'il représente (les valeurs des indicateurs ne sont pas présentes dans cette table)
    - proportion de valeurs manquantes:  {df_country_indcode_clean.null_count().sum_horizontal()[0] /  (df_country_indcode_clean.height * df_country_indcode_clean.width) * 100} %
    """)


@app.cell(hide_code=True)
def _(df_country_indcode):
    df_country_indcode.to_pandas(use_pyarrow_extension_array=True).info(verbose=False)


@app.cell(hide_code=True)
def _(file3, mo):
    mo.md(rf"""
    ## fichier: {file3.name}
    """)


@app.cell(hide_code=True)
def _(file3, pl):
    # Lors de l'import, on évalue jusqu'à la 300_000ème entrée afin de trouver au moins une valeur non nulle pour certaines colonnes représentant des années, ce afin d'inférer correctement le type des valeurs

    df_country_ind_data = pl.read_csv(file3, null_values="", infer_schema_length=300_000)
    return (df_country_ind_data,)


@app.cell(disabled=True, hide_code=True)
def _(df_country_ind_data):
    # couple (pays, indicateur) unique ?
    df_country_ind_data.select(
        "Country Name",
        "Indicator Name"
    ).n_unique() / df_country_ind_data.height


@app.cell(hide_code=True)
def _(df_country_ind_data, mo, pl):
    mo.md(rf"""
    **entrées / colonnes inutiles:**
    - {df_country_ind_data.is_duplicated().sum()} doublon(s)
    - {df_country_ind_data.select(pl.all().is_empty(ignore_nulls=True)).sum_horizontal()[0]} colonne(s) vide(s)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(rf"""
    **table nettoyée:**  
    **note:**  
    Marimo retire les statistiques de complétude et d'unicité en en-tête de chaque colonne lorsque la table à afficher dépasse 40 colonnes.  
    Je retire donc les années avant 1990 pour fournir un aperçu plus complet.  
    Je retire également les colonnes "Country Code" et "Indicator Code" pour une meilleure visibilité des premières colonnes d'années
    """)


@app.cell(hide_code=True)
def _(cs, df_country_ind_data, pl):
    # retirer les colonnes vides et les doublons
    _mask_empty_cols = df_country_ind_data.select(
        ~pl.all().is_empty(ignore_nulls=True)
    ).to_numpy().flatten()

    df_country_ind_data_clean = df_country_ind_data[:, _mask_empty_cols]

    # afficher le résultat
    df_country_ind_data_clean.select(
        cs.by_name("Country Name", "Indicator Name"),
        cs.by_name([str(n) for n in range(1990, 2050)], require_all=False)
    )
    return (df_country_ind_data_clean,)


@app.cell(hide_code=True)
def _(df_country_ind_data_clean, mo):
    mo.md(rf"""

    - 1 entrée = 1 couple (pays, indicateur)
    - variables:
        - identifiants (nom et code de pays, nom et code d'indicateur)
        - valeur par année
    - proportion de valeurs manquantes:  {df_country_ind_data_clean.null_count().sum_horizontal()[0] /  (df_country_ind_data_clean.height * df_country_ind_data_clean.width) * 100} %
    """)


@app.cell(hide_code=True)
def _(df_country_ind_data):
    df_country_ind_data.to_pandas(use_pyarrow_extension_array=True).info(verbose=False)


@app.cell(hide_code=True)
def _(file4, mo):
    mo.md(rf"""
    ## fichier: {file4.name}
    """)


@app.cell(hide_code=True)
def _(file4, pl):
    df_country_indcode_metadata = pl.read_csv(file4, null_values="")
    return (df_country_indcode_metadata,)


@app.cell(hide_code=True)
def _(df_country_indcode_metadata, mo, pl):
    mo.md(rf"""
    **entrées / colonnes inutiles:**
    - {df_country_indcode_metadata.is_duplicated().sum()} doublon(s)
    - {df_country_indcode_metadata.select(pl.all().is_empty(ignore_nulls=True)).sum_horizontal()[0]} colonne(s) vide(s)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **détails d'exploration et de manipulation de la donnée:**

    Pour cette table, je ne me contente pas de retirer la colonne vide lors du nettoyage.

    En effet, la colonne "Year" contient des valeurs d'années, précédées de "yr" ou "YR". Afin de modéliser correctement la donnée, je retire toutes les lettres des valeurs de cette colonne pour ne garder que les nombres, et je la convertit en type entier.

    Je pivote ensuite la colonne des années pour obtenir une table comparable à celle qui contient les valeurs des indicateurs. Je profite de la manoeuvre pour indiquer que les valeurs intéressantes sont dans la colonne "DESCRIPTION", ce qui filtre la colonne vide inutile sans avoir besoin de le faire explicitement.
    """)


@app.cell(disabled=True, hide_code=True)
def _(df_country_indcode_metadata, pl):
    # statistiques descriptives pour variable qualitative
    df_country_indcode_metadata["DESCRIPTION"].value_counts().filter(
        ~pl.col("DESCRIPTION").is_null()
    ).sort("count", descending=True)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **table nettoyée:**  
    **note:**
    Je retire également des colonnes d'années avant d'afficher cette table afin de faire apparaitre les statistiques en en-tête des colonnes restantes
    """)


@app.cell(hide_code=True)
def _(cs, df_country_indcode_metadata, pl):
    df_country_indcode_metadata_clean = df_country_indcode_metadata.with_columns(
        pl.col("Year").str.to_lowercase().str.replace("yr", "").cast(pl.Int32)
    ).rename(
        {
            "CountryCode": "Country Code",
            "SeriesCode": "Series Code"
        }
    ).sort("Year").pivot(
        "Year",
        index=["Country Code", "Series Code"],
        values="DESCRIPTION"
    )

    df_country_indcode_metadata_clean.select(
        cs.alpha(ignore_spaces=True),
        cs.by_name([str(a) for a in range(1990, 2200)], require_all=False)
    )
    return (df_country_indcode_metadata_clean,)


@app.cell(hide_code=True)
def _(df_country_indcode_metadata_clean, mo):
    mo.md(rf"""

    - 1 entrée = 1 couple (pays, indicateur)
    - variables:
        - identifiants (code de pays, code d'indicateur)
        - méta-donnée (= "description"): sources de l'indicateur ou précision sur sa fiabilité ou ce qu'il représente (les valeurs des indicateurs ne sont pas présentes dans cette table)
    - proportion de valeurs manquantes:  {df_country_indcode_metadata_clean.null_count().sum_horizontal()[0] /  (df_country_indcode_metadata_clean.height * df_country_indcode_metadata_clean.width) * 100} %
    """)


@app.cell(hide_code=True)
def _(df_country_indcode_metadata_clean):
    df_country_indcode_metadata_clean.to_pandas(use_pyarrow_extension_array=True).info(verbose=False)


@app.cell(hide_code=True)
def _(file5, mo):
    mo.md(rf"""
    ## fichier: {file5.name}
    """)


@app.cell(hide_code=True)
def _(file5, pl):
    df_ind = pl.read_csv(file5, null_values="", infer_schema_length=10000)
    return (df_ind,)


@app.cell(hide_code=True)
def _(df_ind, mo, pl):
    mo.md(rf"""
    **entrées / colonnes inutiles:**
    - {df_ind.is_duplicated().sum()} doublon(s)
    - {df_ind.select(pl.all().is_empty(ignore_nulls=True)).sum_horizontal()[0]} colonne(s) vide(s)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **table nettoyée:**
    """)


@app.cell(hide_code=True)
def _(df_ind, pl):
    # retirer les colonnes vides et les doublons
    _mask_empty_cols = df_ind.select(
        ~pl.all().is_empty(ignore_nulls=True)
    ).to_numpy().flatten()

    df_ind_clean = df_ind[:, _mask_empty_cols]

    # afficher le résultat
    df_ind_clean
    return (df_ind_clean,)


@app.cell(hide_code=True)
def _(df_country_indcode_metadata_clean, mo):
    mo.md(rf"""

    - 1 entrée = 1 indicateur
    - variables:
        - identifiants (code et nom)
        - méta-données sur les indicateurs (définitions, sources, méthodes, limites)
    - proportion de valeurs manquantes:  {df_country_indcode_metadata_clean.null_count().sum_horizontal()[0] /  (df_country_indcode_metadata_clean.height * df_country_indcode_metadata_clean.width) * 100} %
    """)


@app.cell(hide_code=True)
def _(df_ind_clean):
    df_ind_clean.to_pandas(use_pyarrow_extension_array=True).info(verbose=False)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## **B.** Nettoyer la donnée en surface

    ### Tâches
    - retirer les entrées correspondants à des pays qui n'existent pas. Ne s'applique pas à la table des indicateurs (dont les entrées ne concernent pas de pays)
    - utiliser deux méthodes différentes: filtre, jointure
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(rf"""
    Je cherche les entrées de la table des pays qui n'ont ni region ni devise, et j'obtiens une liste de rassemblements géographiques ou socio-économiques (zone euro, Asie, ...).

    Il y a également Nauru dans cette liste qu'il faut donc retirer car c'est un vrai pays.
    """)


@app.cell(hide_code=True)
def _(df_country_clean, pl):
    fakes_countries = df_country_clean.filter(
        pl.col("Region").is_null(),
        pl.col("Currency Unit").is_null(),
        ~pl.col("Short Name").str.contains("Nauru")
    )["Country Code"].implode()

    print(f"Il y a {fakes_countries[0].len()} faux pays détectés dans la table des pays")
    return (fakes_countries,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **1)** Nettoyage par filtrage
    """)


@app.cell(hide_code=True)
def _(
    df_country_ind_data_clean,
    df_country_indcode_clean,
    df_country_indcode_metadata_clean,
    fakes_countries,
):
    # Y-a-t-il des tables qui contiennent des faux pays en plus de la table référençant les pays ?
    print(
        f"nombre de faux pays:\n\n"
        f"table des pays et indicateurs: {df_country_indcode_clean["Country Code"].unique().is_in(fakes_countries).sum()}\n"
        f"table des valeurs: {df_country_ind_data_clean["Country Code"].unique().is_in(fakes_countries).sum()}\n"
        f"tables des métadonnées sur les valeurs: {df_country_indcode_metadata_clean["Country Code"].unique().is_in(fakes_countries).sum()}"
    )


@app.cell(hide_code=True)
def _(
    df_country_clean,
    df_country_ind_data_clean,
    df_country_indcode_metadata_clean,
    fakes_countries,
    pl,
):
    # Supprimer les lignes correspondants à ces faux pays dans la table des pays
    df_country_cleansed = df_country_clean.filter(
        ~pl.col("Country Code").is_in(fakes_countries)
    )
    # Les supprimer dans les autres tables contenant des informations liées aux pays
    df_country_ind_data_cleansed = df_country_ind_data_clean.filter(
        ~pl.col("Country Code").is_in(fakes_countries)
    )
    df_country_indcode_metadata_cleansed = df_country_indcode_metadata_clean.filter(
        ~pl.col("Country Code").is_in(fakes_countries)
    )
    return (
        df_country_cleansed,
        df_country_ind_data_cleansed,
        df_country_indcode_metadata_cleansed,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **2)** Nettoyage par jointure
    """)


@app.cell(hide_code=True)
def _(
    df_country_cleansed,
    df_country_ind_data_clean,
    df_country_ind_data_cleansed,
):
    df_country_ind_data_cleansed_join = df_country_ind_data_clean.join(
        df_country_cleansed, on="Country Code"
    )

    print(
        f"table des pays et indicateurs, nombre de pays uniques:\n\n"
        f"après filtrage: {df_country_ind_data_cleansed["Country Code"].n_unique()}\n"
        f"après jointure: {df_country_ind_data_cleansed_join["Country Code"].n_unique()}"
    )


@app.cell(hide_code=True)
def _(
    df_country_cleansed,
    df_country_indcode_metadata_clean,
    df_country_indcode_metadata_cleansed,
):
    df_country_indcode_metadata_cleansed_join = df_country_indcode_metadata_clean.join(
        df_country_cleansed, on="Country Code"
    )

    print(
        f"table des pays et indicateurs, nombre de pays uniques:\n\n"
        f"après filtrage: {df_country_indcode_metadata_cleansed["Country Code"].n_unique()}\n"
        f"après jointure: {df_country_indcode_metadata_cleansed_join["Country Code"].n_unique()}"
    )


@app.cell(hide_code=True)
def _(df_country_cleansed, df_country_ind_data_cleansed, mo, pl):
    mo.md(rf"""
    En comparant les résultats après filtrage et jointure:

    Les deux tables de valeurs et de métadonnées sur les couples (pays, indicateur) présentent un pays de plus lorsqu'elle sont filtrées avec la liste des faux pays plitôt que par jointure.

    Il s'avère qu'elle contiennent originellement un pays que ne contient pas la table des pays: "{
    df_country_ind_data_cleansed.filter(
        ~pl.col("Country Code").is_in(df_country_cleansed["Country Code"].implode())
        )["Country Name"].unique()[0]
    }", qui est supprimé lors de la jointure de type "inner"

    On utilise donc les tables filtrées à partir de la liste des faux pays dans la suite de l'analyse, car elle contiennent le maximum d'information
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Partie 2: identifier la donnée pertinente

    Tâches:
    - filtrer la donnée pour ne garder que les indicateurs pertinents vis-à-vis de l'objectif
    - filter la donnée pour ne garder que les indicateurs suffisamment complets pour fournir suffisamment d'éléments de comparaison entre pays
    - assembler le tout
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Filtrage par pertinence métier
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(rf"""
    **méthode:**  
    1) Dans la table qui ne contient que des informations sur les indicateurs, la colonne "Topic" les regroupe par sujet et permet donc de filtrer plus rapidement.  
    2) Après filtrage des sujets non pertinents, un filtrage direct au niveau des indicateurs, sujet restant par sujet restant, est effectué.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Analyse des indicateurs du point de vue métier
    """)


@app.cell(hide_code=True)
def _(df_ind_clean):
    df_ind_clean["Topic"].value_counts().sort("count", descending=True)


@app.cell(hide_code=True)
def _(mo):
    mo.md(rf"""
    **Sujets non pertinents vis-à-vis de notre objectif:**
    - Learning outcomes : indicateurs trop précis, il nous faut des métriques déjà agrégées pour pouvoir trouver une réponse en un temps raisonnable
    - Education equality : nous ne faisons pas de charité, et l'égalité dans l'éducation ne nous apporte pas de visibilité sur la demande en cours en ligne (et ça m'arrange de filtrer ça car j'ai envie de finir ce projet plus rapidement 😌)
    - Primary : Nous ne sommes intéressés que par les informations concernant les personnes déjà diplômées ou en cours d'études de niveau lycée (upper secondary) et université (tertiary). Des informations sur les personnes diplômées du primaire ne nous disent rien sur leur poursuite d'études niveau collège (lower secondary)
    - Literacy : Les données concernant l'éducation niveau collège (lower secondary) et lycée (upper secondary) ainsi que supérieur (tertiary) sont disponibles et nous supposons qu'à ce niveau-là les personnes sont lettrées. Donc nous n'avons pas d'intérêt pour les données d'alphabétisation.
    - Tout ce qui ne nous indique rien sur les personnes en capacité de chercher des cours en ligne niveau lycée (upper secondary) et université (tertiary) :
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


@app.cell(disabled=True, hide_code=True)
def _(df_ind_clean, pl):
    # Je regarde en quoi consiste les catégories "EMIS", "Laber" et "background"
    df_ind_clean.filter(pl.col("Topic").str.contains("EMIS|Laber|Background"))


@app.cell(hide_code=True)
def _(df_ind_clean, pl):
    df_ind_clean_curated_topics = df_ind_clean.remove(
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
    return (df_ind_clean_curated_topics,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Analyse des sujets gardés

    Je réduis pas à pas la table en gardant, sujet restant par sujet restant, les noms d'indicateurs qui contiennent des mots-clefs pertinents et, en même temps, ne contiennent pas des mots-clefs non pertinents.  
    J'ai affiné les objectifs de recherche et le exique utilisée pour le filtrage au cours d'un processus itératif dont voilà les résultats:
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Exemples d'indicateurs recherchés:
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Attainment**
    - nombre de personnes de plus de 15 ans, si possible avant 40 ans, les autres ayant moins de chance d'être disponibles pour suivre des études ou de se réorienter
    - nombre de personnes ayant acquis le niveau lycée (upper secondary) ou universitaire (tertiary), ou ayant le niveau pré-requis (lower secondary) pour suivre des cours de niveau lycée
    """)


@app.cell(hide_code=True)
def _(df_ind_clean_curated_topics, pl):
    df_ind_clean_curated_attainment = df_ind_clean_curated_topics.filter(
        pl.col("Topic") == "Attainment"
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male|incomplete|years|lower|no education|primary"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("secondary"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("15\+")
        |
        pl.col("Indicator Name").str.to_lowercase().str.contains("20-39")
    )
    return (df_ind_clean_curated_attainment,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Secondary**
    - nombre de diplômés niveau collège
    - nombre de diplômés ou personnes en cours d'études niveau lycée
    - nombre de personnes qui pourraient suivre des études niveau lycée mais qui ne le font pas
    """)


@app.cell(hide_code=True)
def _(df_ind_clean_curated_topics, pl):
    df_ind_clean_curated_secondary = df_ind_clean_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("secondary")
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male|gender|vocational|public|private|general|entrance age|out-of-school|schools|duration"),
        (
            pl.col("Indicator Name").str.to_lowercase().str.contains("upper")
            &
            pl.col("Indicator Name").str.to_lowercase().str.contains("enrolment|graduation")
        )
        |
        (
            pl.col("Indicator Name").str.to_lowercase().str.contains("lower")
            &
            pl.col("Indicator Name").str.to_lowercase().str.contains("graduation")
        )
    )
    return (df_ind_clean_curated_secondary,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Tertiary**

    - nombre de diplômés niveau université
    - nombre de personnes qui pourraient suivre des études niveau universitaire mais qui ne le font pas
    """)


@app.cell(hide_code=True)
def _(df_ind_clean_curated_topics, pl):
    df_ind_clean_curated_tertiary = df_ind_clean_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("tertiary")
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male|gender|vocational|public|private|general|program"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("grad")
    )
    return (df_ind_clean_curated_tertiary,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Population**

    - nombre de personnes avec un niveau lycée ou université, en âge de suivre des études ou de se reconvertir
    - nombre de personnes diplômées niveau lycée ou université
    """)


@app.cell(hide_code=True)
def _(df_ind_clean_curated_topics, pl):
    df_ind_clean_curated_population = df_ind_clean_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("population"),
        ~pl.col("Topic").str.to_lowercase().str.contains("health"),
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("upper secondary|tertiary|15-24")
    )
    return (df_ind_clean_curated_population,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Post-secondary, non tertiary**

    - nombre de diplômés du post-lycée

    **note:** le nombre de personnes qui ne suit pas des études non-universitaires alors qu'elles sont en âge de le faire n'est pas aussi parlant que le même chiffre pour le lycée et l'université. Je préfère ne pas le garder.

    **verdict:** rien d'intéressant, sujet non retenu au final
    """)


@app.cell(hide_code=True)
def _(df_ind_clean_curated_topics, pl):
    df_ind_clean_curated_post_secondary = df_ind_clean_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("post-secondary")
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male|private|expectancy|vocational|general")
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Teachers**

    - salaire des professeurs, pour connaitre le coût de recrutement sur place
    - niveau de qualification des professeurs, et nombre d'élèves par professeurs, qualifiés si possible, pour évaluer la compétitivité de nos cours en ligne
    """)


@app.cell(hide_code=True)
def _(df_ind_clean_curated_topics, pl):
    df_ind_clean_curated_teachers = df_ind_clean_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("teachers"),
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male|primary|lower secondary|gender"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("qualified|trained|starting salary"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("upper")    
    )
    return (df_ind_clean_curated_teachers,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Expenditures**
    - ce qui concerne principalement l'éducation niveau lycée et université
    - effort de dépenses dans l'éducation
    """)


@app.cell(hide_code=True)
def _(df_ind_clean_curated_topics, pl):
    df_ind_clean_curated_expenditures = df_ind_clean_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("expenditures"),
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male|primary|lower secondary|gender"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("gdp"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("on education|per upper secondary student | per tertiary student")
    )
    return (df_ind_clean_curated_expenditures,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Health**
    - les conditions de santé des personnes avec un niveau lycée ou université, en âge de suivre des études ou de se reconvertir
    """)


@app.cell(hide_code=True)
def _(df_ind_clean_curated_topics, pl):
    df_ind_clean_curated_health = df_ind_clean_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("health"),
    ).filter(
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("male"),
        pl.col("Indicator Name").str.to_lowercase().str.contains("15-64, total|growth")
    )
    return (df_ind_clean_curated_health,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Le reste: Economy, infrastructures and communications + workforce development (SABER)**
    - ce qui concerne les personnes avec un niveau lycée ou université, en âge de suivre des études ou de se reconvertir
    - le niveau de vie
    - le niveau de numérisation / connexion à internet
    - le niveau d'effort consenti pour la formation professionelle
    """)


@app.cell(hide_code=True)
def _(df_ind_clean_curated_topics, pl):
    df_ind_clean_curated_std_of_living_and_training_effort = df_ind_clean_curated_topics.filter(
        pl.col("Topic").str.to_lowercase().str.contains("economic|infrastructure|workforce")
    ).filter(
        pl.col("Indicator Name").str.to_lowercase().str.contains("computer|internet|gdp per capita \(current|gdp per capita, ppp \(current|workforce"),
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("lever")
    )
    return (df_ind_clean_curated_std_of_living_and_training_effort,)


@app.cell(hide_code=True)
def _(
    df_ind_clean_curated_attainment,
    df_ind_clean_curated_expenditures,
    df_ind_clean_curated_health,
    df_ind_clean_curated_population,
    df_ind_clean_curated_secondary,
    df_ind_clean_curated_std_of_living_and_training_effort,
    df_ind_clean_curated_teachers,
    df_ind_clean_curated_tertiary,
    pl,
):
    df_ind_clean_curated = pl.concat(
        [
            df_ind_clean_curated_attainment,
            df_ind_clean_curated_secondary,
            df_ind_clean_curated_tertiary,
            df_ind_clean_curated_population,
            df_ind_clean_curated_teachers,
            df_ind_clean_curated_expenditures,
            df_ind_clean_curated_health,
            df_ind_clean_curated_std_of_living_and_training_effort
        ]
    )
    return (df_ind_clean_curated,)


@app.cell(hide_code=True)
def _(df_ind_clean, df_ind_clean_curated, df_ind_clean_curated_topics, mo):
    mo.md(rf"""
    #### Jeu de données initial:
    **{df_ind_clean.height} indicateurs**

    #### Après filtrage des sujets:
    **{df_ind_clean_curated_topics.height} indicateurs**

    #### Après filtrage des indicateurs, sujet par sujet:
    **{df_ind_clean_curated.height} indicateurs**
    """)


@app.cell(hide_code=True)
def _(df_country_ind_data_cleansed, df_data_projection, mo):
    mo.md(rf"""
    ### Analyse des années dans la table de valeurs

    - {df_data_projection.height} / {df_country_ind_data_cleansed.height} couples (pays, indicateur) correspondent à une projection. Ils n'ont une valeur renseignée au plus que tous les 5 ans de 2010 à 2100.

    - Les autres indicateurs n'ont que des valeurs historiques renseignées, au plus chaque année de 1970 à 2017.

    **note:** les années 2010 et 2015 présentent des valeurs historiques et de projection.

    - Les données qui nous intéressent le plus sont celles du passé le plus proche possible, afin d'avoir une estimation la plus représentative possible de l'état du monde éducatif actuel.
    """)


@app.cell(hide_code=True)
def _(cs, df_country_ind_data_cleansed, np, pl):
    df_data_projection = df_country_ind_data_cleansed.filter(
        pl.col("Indicator Name").str.to_lowercase().str.contains("projection")
    )

    df_data_projection.select(
        "Country Name",
        "Indicator Name",
        cs.by_name(np.arange(2010, 2200).astype(str).tolist(), require_all=False)
    )
    return (df_data_projection,)


@app.cell(disabled=True, hide_code=True)
def _(cs, df_country_ind_data_cleansed, pl):
    # trouver les indicateurs non nuls à partir de 2020
    df_country_ind_data_cleansed.filter(
        pl.all_horizontal(cs.by_name([str(n) for n in range(2020, 2200, 5)], require_all=False).is_not_null())
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(rf"""
    ### Table de valeurs correspondant aux besoins métier

    Filtrons la table de valeurs sur:
    - les données historiques de 2010 à 2015
    - les indicateurs métiers sélectionnés

    Ne gardons que les couples (pays, indicateur) qui porte au moins une valeur renseignée sur une de ces années, et supprimons les projections, que nous utiliserons séparément si besoin.
    """)


@app.cell(hide_code=True)
def _(cs, df_country_ind_data_cleansed, df_ind_clean_curated, np, pl):
    _years_of_interest = np.arange(2010, 2016).astype(str)

    df_country_ind_data_cleansed_curated_metier = df_country_ind_data_cleansed.select(
        cs.alpha(ignore_spaces=True),
        cs.by_name(_years_of_interest)
    ).filter(
        pl.col("Indicator Code").is_in(df_ind_clean_curated["Series Code"].implode())
    ).filter(
        ~pl.all_horizontal(cs.numeric().is_null()),
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("projection")
    )
    df_country_ind_data_cleansed_curated_metier
    return (df_country_ind_data_cleansed_curated_metier,)


@app.cell(hide_code=True)
def _(df_country_ind_data_cleansed_curated_metier, mo):
    mo.md(rf"""
    **Résulat**  
    {df_country_ind_data_cleansed_curated_metier.height} couples (pays, indicateur) sélectionnés
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Filtrage par méthode statistique
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    #### Méthode
    - Je regroupe la table des valeurs par indicateur, en calculant la moyenne de valeur non nulles pour l'aggrégation
    - je dé-pivote les années afin de les placer dans une colonne, qui pourra ensuite faire l'object d'un groupement
    - Pour la proportion de valeurs renseignées par année, je groupe par année, en calculant une moyenne des valeurs
    - Pour la proportion de valeurs renseignées par indicateur, je groupe par indicateur, en calculant une moyenne des valeurs
    """)


@app.cell(hide_code=True)
def _(cs, df_country_ind_data_cleansed):
    # Table longue contenant la proportion de valeurs non nulles pour chaque couple (indicateur, année)
    df_indicator_year_non_null_proportion = df_country_ind_data_cleansed.group_by(
        "Indicator Name",
        maintain_order=True
    ).agg(
        cs.numeric().is_not_null().mean()
    ).unpivot(
        cs.numeric(),
        index="Indicator Name",
        variable_name="year", value_name="proportion_non_null"
    )
    return (df_indicator_year_non_null_proportion,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Proportion de valeurs renseignées par année:**
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Ce jeu de données à probablement été assemblé en 2017. En effet, l'année 2017 ne porte quasiment aucune valeur renseignée, tandis que 2016 en porte moins de 2%. Sinon, en defors de 2014 avec 13%, il y a au moins 15% de données disponibles pour les années à partir de 2000.
    2015 a un taux de remplissage assez faible compte tenu du fait qu'elle cumule données historiques et projetées. Cela corrobore l'hypothèse d'un jeu de données assemblés en 2016, qui manque d'informations sur l'année d'assemblage et les deux précédentes.

    le remplissage maximum est atteint pour les années 2000, 2005 et 2010 (seule année, avec 2015, qui cumule données passées et projections)..
    On remarque une hausse tandancielle du remplissage au fur et à mesure des années.

    On remarque également que les années multiples de 5 ont un remplissage bien plus élevé que les années alentours, ce qui permet de supposer qu'un nombre significatif d'indicateurs sont calculés tous les 5 ans

    les projections pures (uniquement sur les années 2020 à 2100 ; 2010 et 2015 sont exclues car elles cumulent les informations historiques et projetées) portent toutes 6.4% de valeurs renseignées
    """)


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


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Proportion de valeurs renseignées par indicateur:**
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    On voit que les indicateurs les mieux renseignés (entre 40 et 70% de valeurs renseignées) concernent principalement:
    - les recensements de différens groupes de population
    - les dépenses/recettes macro-économiques et le pouvoir d'achat
    - les chiffres liés à la scolarisation
    """)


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


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Pour chaque indicateur (meilleure année): nombre de pays avec une valeur renseignée**
    """)


@app.cell
def _(df_indicator_year_nb_filled_countries, pl):
    df_indicator_max_nb_filled_countries = df_indicator_year_nb_filled_countries.group_by(
        "Indicator Name"
    ).agg(
        pl.col("nb_country_with_info").max()
    ).sort(
        "nb_country_with_info",
        descending=True
    )

    df_indicator_max_nb_filled_countries


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Sélections d'années et d'indicateurs

    1) Pour les données historiques, nous avons vu que les années les mieux renseignées sont à peu de choses près les plus récentes, sauf les 4 dernières: 2014, 2015, 2016 et 2017.

    Les années 2010 à 2013 sont récentes et relativement bien renseignées. Nous allons donc sélectionner tous les couples (pays, indicateur) pour lesquels une valeur est renseignée sur au moins une de ces années, et garder uniquement la valeur la plus à jour.

    2) Nous laissons de côté les projections et les intégreront plus tard si jugé nécessaire
    """)


@app.cell(hide_code=True)
def _(cs, df_country_ind_data_cleansed):
    # Table longue contenant le nombre de valeurs non nulles (et donc le nombre de pays renseignés) pour chaque couple (indicateur, année) 
    df_indicator_year_nb_filled_countries = df_country_ind_data_cleansed.group_by(
        "Indicator Name",
        maintain_order=True
    ).agg(
        cs.numeric().is_not_null().sum()
    ).unpivot(
        cs.numeric(),
        index="Indicator Name",
        variable_name="year",
        value_name="nb_country_with_info"
    )
    return (df_indicator_year_nb_filled_countries,)


@app.cell(hide_code=True)
def _(df_curated_statistically, df_curated_statistically2, mo, nb_kept):
    mo.md(rf"""
    En regardant les statistiques d'abord (maximum, parmi les années sélectionnées, du nombre de pays renseignés), puis en filtrant peu à peu sur les indicateurs métier intéressants, on obtient {df_curated_statistically.height} indicateurs.  
    En regardant les statistiques d'abord, puis en filtrant sur les indicateurs métiers (historiques uniquement) sélectionnés en **A.**, on obtient {df_curated_statistically2.height} indicateurs.

    **Résultat**  
    En concaténant les deux tables, en retirant les doublons et en triant à nouveau par niveau de renseignement, on obtient les {nb_kept} meilleurs indicateurs suivants, que je choisis de garder:
    """)


@app.cell(hide_code=True)
def _(df_indicator_year_nb_filled_countries, pl):
    df_curated_statistically = df_indicator_year_nb_filled_countries.filter(
        pl.col("year") > "2009",
        pl.col("year") < "2014",
        ~pl.col("Indicator Name").str.to_lowercase().str.contains("projection|male|gender|(years)|primary|public|private|abroad|inhabitants|general|isced|vocational|on secondary|on tertiary|per tertiary|teachers in|per secondary student|institution|program|out-of-school|(% of total)"),
        (pl.col("Indicator Name").str.to_lowercase().str.contains("population, ages 15|upper secondary|tertiary|internet|computer|pupil-teacher|expenditure|gdp per capita \(cu")
         &
         ~pl.col("Indicator Name").str.to_lowercase().str.contains("barro")
        )
        |
        (pl.col("Indicator Name").str.to_lowercase().str.contains("barro")
         &
         pl.col("Indicator Name").str.to_lowercase().str.contains("15\+")
         &
         pl.col("Indicator Name").str.to_lowercase().str.contains("secondary")
         &
         pl.col("Indicator Name").str.to_lowercase().str.contains("incomplete")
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
    return (df_curated_statistically,)


@app.cell(hide_code=True)
def _(
    df_country_ind_data_cleansed_curated_metier,
    df_indicator_year_nb_filled_countries,
    pl,
):
    df_curated_statistically2 = df_indicator_year_nb_filled_countries.filter(
        pl.col("year") > "2009",
        pl.col("year") < "2014",
        pl.col("Indicator Name").is_in(df_country_ind_data_cleansed_curated_metier["Indicator Name"].implode())
    ).group_by(
        "Indicator Name"
    ).agg(
        pl.col("nb_country_with_info").max()
    ).sort(
        "nb_country_with_info",
        descending=True
    )
    return (df_curated_statistically2,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Indicateurs finalement retenus**
    """)


@app.cell(hide_code=True)
def _(df_curated_statistically, df_curated_statistically2, pl):
    nb_kept = 18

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
    ## **C.** Table finale (format large)
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Méthode**  
    - Aggrégation sur les années en prenant la valeur la plus à jour (= la dernière valeur non nulle)
    - Pivot sur les indicateurs
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **En ne gardant, pour chaque indicateur, que la valeur renseignée la plus récente**
    """)


@app.cell(hide_code=True)
def _(df_country_ind_data_cleansed, df_final_indicators, pl):
    df_curated_final = df_country_ind_data_cleansed.filter(
        pl.col("Indicator Name").is_in(df_final_indicators["Indicator Name"].implode())
    ).select(
        "Country Name",
        "Indicator Name",
        value = pl.coalesce("2013", "2012", "2011", "2010")
    ).pivot(
        "Indicator Name",
        index="Country Name"
    )

    df_curated_final
    return (df_curated_final,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Partie 3: visualisation de la donnée

    ## Tâches
    - analyser la corrélation entre indicateurs et la visualiser, puis filtrer les redondances
    - visualiser la distribution des indicateurs pour trouver une réponse finale à la problématique (et éventuellement présenter certaines incertitudes = intervalles de confiance)
    - Préparer une présentation pour la narration basée sur les données
    - Organiser le code dans un projet reproductible
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Indicateurs redondants
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Méthode:**  
    - je calcule les matrices de corrélation de Pearson et Spearman
    - j'extraie de la partie triangulaire basse (pour éviter les répétitions, car la matrice est symétrique), la correspondance entre chaque indicateur et la liste des indicateurs avec lequels il est corrélé
    - j'effectue l'union des correspondances issues de Pearson et Spearman, afin d'obtenir, pour chaque indicateur, la liste des indicateurs avec lesquels il est corrélé selon au moins une des deux méthodes
    """)


@app.cell(hide_code=True)
def _(df_curated_final):
    df_curated_final_short_names = df_curated_final.rename(
        {
            "Barro-Lee: Percentage of population age 15+ with secondary schooling. Completed Secondary": "popu 15+ complete secondary (%)",
            "Barro-Lee: Percentage of population age 15+ with secondary schooling. Total (Incomplete and Completed Secondary)": "popu 15+ (in)complete secondary (%)",
            "Enrolment in upper secondary education, both sexes (number)": "Enrolment upper secondary",
            "Population of the official age for post-secondary non-tertiary education, both sexes (number)": "popu age for post-sec non-ter",
            "Population of the official age for upper secondary education, both sexes (number)": "popu age for upper sec non-ter",
            "Population of the official age for tertiary education, both sexes (number)": "popu age for tertiary",
            "Pupil-teacher ratio in secondary education (headcount basis)": "Pupil-teacher ratio in secondary",
            "Pupil-teacher ratio in tertiary education (headcount basis)": "Pupil-teacher ratio in tertiary",
            "Gross enrolment ratio, tertiary, both sexes (%)": "Gross enrolment ratio, tertiary",
            "Gross enrolment ratio, upper secondary, both sexes (%)": "Gross enrolment ratio, upper secondary",
            "Graduates from tertiary education, both sexes (number)": "Graduates from tertiary education",
            "Government expenditure on education as % of GDP (%)": "Government expend on educ (% of GDP)"
        }
    )

    mat_pearson = df_curated_final_short_names.drop(
        "Country Name"    
    ).to_pandas().corr()

    mat_spearman = df_curated_final_short_names.drop(
        "Country Name"    
    ).to_pandas().corr("spearman")
    return mat_pearson, mat_spearman


@app.cell(hide_code=True, expand_output=True)
def _(mat_pearson, sns):
    sns.heatmap(mat_pearson, annot=True, fmt=".2f", annot_kws={"size":5})


@app.cell(hide_code=True, expand_output=True)
def _(mat_spearman, sns):
    sns.heatmap(mat_spearman, annot=True, fmt=".2f", annot_kws={"size":5})


@app.cell(hide_code=True)
def _(mat_pearson, mat_spearman, pl):
    mat_pearson_pl = pl.from_pandas(mat_pearson, include_index=True)
    mat_spearman_pl = pl.from_pandas(mat_spearman, include_index=True)
    return mat_pearson_pl, mat_spearman_pl


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Je liste les corrélations trouvées, seulement dans la partie triangulaire inférieure pour éviter les redondances (car la matrice est symétrique)
    """)


@app.cell(hide_code=True)
def _(mat_pearson_pl, mat_spearman_pl, pl):
    # Chose a threshold above which two variables are considered correlated
    th = 0.7

    # attach to each indicator the list of indicators it is correlated with according to Pearson
    mat_mask = mat_pearson_pl.select(
        ((abs(pl.col(pl.Float64())) < 1) &
        (abs(pl.col(pl.Float64())) > th))
    )

    indic_names = mat_pearson_pl["None"]

    cols = mat_mask.columns
    cor_col1 = {cols[i]: indic_names[i+1:].filter(mat_mask[i+1:,i]).to_list()
                for i in range(indic_names.len())
               if len(indic_names[i+1:].filter(mat_mask[i+1:,i]).to_list()) != 0}

    # attach to each indicator the list of indicators it is correlated with according to Spearman
    mat_mask_spearman = mat_spearman_pl.select(
        ((abs(pl.col(pl.Float64())) < 1) &
        (abs(pl.col(pl.Float64())) > th))
    )

    cols_spearman = mat_mask_spearman.columns
    cor_col2 = {cols_spearman[i]: indic_names[i+1:].filter(mat_mask_spearman[i+1:,i]).to_list()
                for i in range(indic_names.len())
               if len(indic_names[i+1:].filter(mat_mask_spearman[i+1:,i]).to_list()) != 0}

    # display union
    cor_col1 | cor_col2


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Sélection parmi les redondances**  
    - La population la plus intéressante est celle des actifs (15-64 ans), à défaut d'avoir un indicateur assez fourni pour la population 15-39 ans qui couvre les personnes les plus à même d'étudier ou de se reconvertir. Elle est donc retenue face aux autres populations.
    - le nombre d'utilisateurs d'internet une information primordiale pour notre activité d'éducation en ligne et il est donc retenu, face à:
        - niveau de vie (PIB/habitant)
        - ratio professeur/éleve dans le secondaire
        - taux d'inscription dans le secondaire/tertiaire
    """)


@app.cell(hide_code=True)
def _():
    list_indicators_curated_redundancy = [
        "Population, ages 15-64, total",
        "Population growth (annual %)",
        "Internet users (per 100 people)",
        "Pupil-teacher ratio in tertiary education (headcount basis)",
        "Barro-Lee: Percentage of population age 15+ with secondary schooling. Total (Incomplete and Completed Secondary)",
        "Government expenditure on education as % of GDP (%)"
    ]
    list_indicators_curated_redundancy
    return (list_indicators_curated_redundancy,)


@app.cell(hide_code=True, expand_output=True)
def _(df_curated_final, list_indicators_curated_redundancy, sns):
    df_curated_final_no_redundancy = df_curated_final.select(
        ["Country Name"] + list_indicators_curated_redundancy
    )

    df_curated_final_no_redundancy_short_names = df_curated_final_no_redundancy.rename(
        {
            "Barro-Lee: Percentage of population age 15+ with secondary schooling. Total (Incomplete and Completed Secondary)": "popu 15+ (in)complete secondary (%)",
            "Pupil-teacher ratio in tertiary education (headcount basis)": "Pupil-teacher ratio in tertiary",
            "Government expenditure on education as % of GDP (%)": "Government expend on educ (% of GDP)"
        }
    )

    mat_pearson_no_redundancy = df_curated_final_no_redundancy_short_names.drop(
        "Country Name"    
    ).to_pandas().corr()

    sns.heatmap(mat_pearson_no_redundancy, annot=True, annot_kws={"size":5})
    return df_curated_final_no_redundancy, mat_pearson_no_redundancy


@app.cell(hide_code=True, expand_output=True)
def _(mat_pearson_no_redundancy, sns):
    sns.pairplot(mat_pearson_no_redundancy)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Les indicateurs finaux sont sélectionnés.  
    Seuls les pays dont les valeurs sont entièrement renseignés pour ces indicateurs sont sélectionnés**
    """)


@app.cell
def _(cs, df_curated_final_no_redundancy, pl):
    df_curated_final_no_redundancy_no_null = df_curated_final_no_redundancy.filter(
        pl.all_horizontal(cs.numeric().is_not_null())
    )

    df_curated_final_no_redundancy_no_null
    return (df_curated_final_no_redundancy_no_null,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Trouver des réponses dans ce jeu de données restreint
    """)


@app.cell(hide_code=True)
def _(df_curated_final_no_redundancy_no_null, mo):
    mo.md(rf"""
    On retire tous les pays pour lesquels tous les indicateurs non redondants retenus ne sont pas renseignés, ce afin de ne garder que des pays que l'on peut évaluer.  
    Il y a {df_curated_final_no_redundancy_no_null.height} pays pour lesquels aucune valeur ne manque pour les indicateurs sélectionnés

    L'indicateur sur les dépenses dans l'éducation est manquant pour la Chine, qui est un pays a forte dynamique et forte population, donc je le rajoute et lui attribue la médiane des {df_curated_final_no_redundancy_no_null.height} autres, pour essayer de biaiser au minimum l'étude.
    """)


@app.cell(hide_code=True)
def _(alt, cs, df_curated_final, list_indicators_curated_redundancy, pl):
    df_curated_final_no_redundancy_but_china = df_curated_final.select(
        ["Country Name"] + list_indicators_curated_redundancy
    ).filter(
        ~pl.any_horizontal(cs.numeric().is_null())
        |
        pl.col("Country Name").str.starts_with("China")
    )

    _tmp = df_curated_final_no_redundancy_but_china.drop("Country Name").rename(
        {
            "Barro-Lee: Percentage of population age 15+ with secondary schooling. Total (Incomplete and Completed Secondary)":
            "Population 15+ with (in)complete secondary schooling (%)"
        }
    )

    width = 300
    height = 100
    maxbins = 100

    def display_histogram_df(df: pl.DataFrame, w: float, h: float):
        charts = []
        for col in df.columns:
            charts.append(
                df.plot.bar(
                    alt.X(col, bin=alt.Bin(maxbins=maxbins)).title(col),
                    y='count()'
                ).properties(
                    width=w,
                    height=h
                )
            )
        return alt.concat(*charts, columns=2)

    display_histogram_df(_tmp, width, height)
    return (df_curated_final_no_redundancy_but_china,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Population 15-64:**
    Les pays forment une distribution de type loi puissance.  
    L'inde et la Chine sont à un ordre de grandeur au-dessus des autres pays, et, mis à part quelques grands pays comme les USA ou l'indonésie, la quasi-majorité ont une population active inférieure à 20 millions de personnes.

    **Augmentation de la population:**
    A part le Qatar à plus de 6%, les pays forment une distribution pseudo-normale allant à peu près de -1 à 3.5%.

    **Utilisateurs d'internet:**
    La distribution est pseudo-uniforme.

    **Ratio professeur/élève dans le tertiaire:**
    La distribution est pseudo-normale avec une asymétrie à droite avec une dizaine de pays ayant plus de 30 élèves par professeur

    **Pourcentage de la population 15+ ayant fait des études complètes ou partielles dans le secondaire:**
    La distribution est pseudo-uniforme.

    **Part du PIB représenté par les dépenses gouvernementales dans l'éducation:**
    En dehors de Cuba qui culmine à 12.8%, la distribution est pseudo-normale et présente des bugets entre 0 et 8.5% du PIB
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Calcul du score final

    Je calcule d'abord la population cible absolue.  
    Pour cela, je multiplie les indicateurs de population relatifs (proportion de la population) avec le groupe de population totale retenu.

    Puis je:
    - normalise chaque indicateur, par exemple par rapport à la moyenne de l'indicateur sur tous les pays, pour éviter l'impact des différences d'échelle entre indicateurs
    - assigne un poids à chaque valeur normalisée
    - somme le tout pour obtenir un score final par pays
    """)


@app.cell
def _(mo):
    k = mo.ui.slider(0.5, 2, 0.1)
    return (k,)


@app.cell(hide_code=True)
def _(k, mo):
    mo.md(rf"""
    **Poids attribué à chaque indicateur**
    - Population active avec éducation secondaire partielle ou totale, et utilisant internet: k = {k}
    - Dépenses gouvernementales dans l'éducation: **-1** (c'est un malus car ça représente une concurrence pour notre activité)
    - Nombre d'élèves par professeur à l'université: **1** (plus c'est élevé moins les cours sont personnalisés par élève et donc plus les élèves ont des chances de vouloir prendre de cours particuliers, notamment sur internet)
    - Evolution de la population : **0.25** (peu important pour notre phase d'expansion internationale mais important pour le développement et la pérennité notre activité sur place une fois implantés)
    """)


@app.cell(hide_code=True)
def _(cs, df_curated_final_no_redundancy_but_china, pl):
    df_curated_final_no_redundancy_but_china_agg = df_curated_final_no_redundancy_but_china.select(
        "Country Name",
        (pl.col("Barro-Lee: Percentage of population age 15+ with secondary schooling. Total (Incomplete and Completed Secondary)") / 100 * pl.col("Population, ages 15-64, total") * pl.col("Internet users (per 100 people)") / 100).alias("Active population (15-64) with (in)complete secondary and using internet"),
        "Government expenditure on education as % of GDP (%)",
        "Pupil-teacher ratio in tertiary education (headcount basis)",
        "Population growth (annual %)",
    ).with_columns(
        cs.numeric().round(2)     # j'arrondi les flottants à 2 décimales pour la clarté
    )
    return (df_curated_final_no_redundancy_but_china_agg,)


@app.cell(hide_code=True)
def _(cs, df_curated_final_no_redundancy_but_china_agg, pl):
    df_curated_final_no_redundancy_but_china_agg_norm = df_curated_final_no_redundancy_but_china_agg.select(
        "Country Name",
        (cs.numeric() / cs.numeric().mean()).name.suffix("_norm")
    )

    col = "Government expenditure on education as % of GDP (%)_norm"
    VALEUR_CHINE = df_curated_final_no_redundancy_but_china_agg_norm[col].median()

    df_curated_final_no_redundancy_agg_norm = df_curated_final_no_redundancy_but_china_agg_norm.with_columns(
        pl.when(pl.col("Country Name").str.starts_with("China"))
          .then(pl.col(col).fill_null(VALEUR_CHINE))
          .otherwise(pl.col(col))
          .alias(col)
    )
    return (df_curated_final_no_redundancy_agg_norm,)


@app.cell(hide_code=True)
def _(
    df_curated_final_no_redundancy_agg_norm,
    df_curated_final_no_redundancy_but_china_agg,
    k,
    pl,
):
    df_score = df_curated_final_no_redundancy_agg_norm.select(
        score =
        k.value * pl.col("Active population (15-64) with (in)complete secondary and using internet_norm")
        +
        (-1) * pl.col("Government expenditure on education as % of GDP (%)_norm")
        +
        1 * pl.col("Pupil-teacher ratio in tertiary education (headcount basis)_norm")
        +
        0.25 * pl.col("Population growth (annual %)_norm")
    )

    df_final = pl.concat(
        [
            df_curated_final_no_redundancy_but_china_agg,
            df_score
        ],
        how='horizontal'
    ).sort("score", descending=True)

    df_final
    return (df_final,)


@app.cell(hide_code=True)
def _(k, mo):
    mo.md(rf"""
    k = {k}
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Positionnement des 15 meilleurs candidats selon différents indicateurs**
    """)


@app.cell
def _(df_final):
    df_final.head(15).plot.scatter(
        x="Government expenditure on education as % of GDP (%)",
        y="Pupil-teacher ratio in tertiary education (headcount basis)",
        size="Active population (15-64) with (in)complete secondary and using internet",
        color="Country Name",
    )


@app.cell(hide_code=True)
def _(k, mo):
    mo.md(rf"""
    k = {k}
    """)


if __name__ == "__main__":
    app.run()
