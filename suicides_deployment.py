
import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv('cleaned_df.csv', index_col= 0)


st.set_page_config(layout= 'wide', page_title='Suicides EDA')
st.markdown("<h1 style='text-align: center; color: white;'> Suicide Rates - 1985 to 2016 Data Analysis</h1>", unsafe_allow_html= True)


page = st.sidebar.radio('Page', ['Data Overview', 'Univariate Analysis', 'Bivariate Analysis', 'Marketing Report'])

if page == 'Data Overview':

    st.title("📊 Dataset Overview")

    st.write(
        "This table explains each column used in the suicide statistics dataset."
    )

    # Create a DataFrame for column descriptions
    column_description_data = {
        "Column Name": [
            "Unnamed: 0",
            "country",
            "year",
            "sex",
            "age",
            "suicides_no",
            "population",
            "suicides/100k_pop",
            "country-year",
            "hdi_for_year",
            "gdp_for_year_($)",
            "gdp_per_capita_($)",
            "generation"
        ],
        "Description": [
            "Index column created during data cleaning. Not used for analysis.",
            "Country where the data was recorded.",
            "Year of record.",
            "Gender of the population group (Male or Female).",
            "Age group of the population.",
            "Number of suicides recorded.",
            "Total population of the specified demographic group.",
            "Number of suicides per 100,000 people.",
            "Combined country and year identifier.",
            "Human Development Index (HDI) value for that year.",
            "Gross Domestic Product (GDP) of the country in USD.",
            "GDP per capita in USD.",
            "Generational group based on birth year."
        ]
    }

    df_description = pd.DataFrame(column_description_data)

    # Display as a table
    st.dataframe(df_description, use_container_width=True)

    st.title("📊 The Dataset")
    df = pd.read_csv('cleaned_df.csv', index_col= 0)
    st.dataframe(df)

elif page == 'Univariate Analysis':

    num_tab, cat_tab = st.tabs(['Numerical', 'Categorical'])

    # Numerical
    num_cols = df.select_dtypes(include= 'number').columns
    col = num_tab.selectbox('Select Column', num_cols)
    num_tab.plotly_chart(px.histogram(data_frame= df, x= col, title = col))

    # Categorical
    cat_cols = df.select_dtypes(include= 'object').columns
    col = cat_tab.selectbox('Select Column', cat_cols)
    chart = cat_tab.selectbox('Select Chart', ['Bar', 'Pie'])

    if chart == 'Bar':
        cat_tab.plotly_chart(px.histogram(data_frame= df, x= col, title = col).update_xaxes(categoryorder = 'max descending'))

    elif chart == 'Pie':
        cat_tab.plotly_chart(px.pie(data_frame= df, names= col, title = col))


elif page == 'Bivariate Analysis':

    x_col = st.selectbox('Select X-axis Column', df.columns)
    y_col = st.selectbox('Select Y-axis Column', df.columns, index= 1)

    st.plotly_chart(px.scatter(data_frame= df, x= x_col, y= y_col, title= f'{y_col} vs {x_col}'))
    
    
elif page == 'Marketing Report':

    st.title("📊 Marketing Report")

    country_list = ['All Countries'] + df.country.unique().tolist()

    selected_country = st.sidebar.selectbox('Country', country_list)
    st.sidebar.header("🔎 Filters")


    if selected_country == 'All Countries':
        df_filtered = df
        
        # Year range filter
        start_year, end_year = st.sidebar.slider(
        "Select Year Range",
        min_value=int(df_filtered.year.min()),
        max_value=int(df_filtered.year.max()),
        value=(
            int(df_filtered.year.min()),
            int(df_filtered.year.max())
        )
    )

        # Generation filter
        generations = sorted(df["generation"].dropna().unique())

        selected_generations = st.sidebar.multiselect(
            "Select Generation(s)",
            options=generations,
            default=generations
        )
        df_filtered = df_filtered[df_filtered["generation"].isin(selected_generations)]
        df_filtered = df_filtered[
        (df_filtered.year >= start_year) &
        (df_filtered.year <= end_year)
        ]

    else:
        df_filtered = df[df.country == selected_country]
        
# Year range filter
        start_year, end_year = st.sidebar.slider(
        "Select Year Range",
        min_value=int(df_filtered.year.min()),
        max_value=int(df_filtered.year.max()),
        value=(
            int(df_filtered.year.min()),
            int(df_filtered.year.max())
        )
    )

        # Generation filter
        generations = sorted(df["generation"].dropna().unique())

        selected_generations = st.sidebar.multiselect(
            "Select Generation(s)",
            options=generations,
            default=generations
        )
        df_filtered = df_filtered[df_filtered["generation"].isin(selected_generations)]
        df_filtered = df_filtered[
        (df_filtered.year >= start_year) &
        (df_filtered.year <= end_year)
        ]
    # Show filtered dataframe
    st.dataframe(df_filtered)

        
