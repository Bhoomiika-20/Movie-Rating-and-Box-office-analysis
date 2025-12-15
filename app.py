# import dash
# from dash import dcc, html, Input, Output, State, ALL
# import dash_bootstrap_components as dbc
# import pandas as pd
# import plotly.express as px
# import plotly.graph_objects as go
# from plotly.subplots import make_subplots
# import pickle

# # Load data and model
# try:
#     df = pd.read_csv('movie_data.csv')
#     model = pickle.load(open('movie_prediction_model.pkl', 'rb'))
#     scaler = pickle.load(open('movie_scaler.pkl', 'rb'))
# except FileNotFoundError as e:
#     print(f"Error: Required files not found. Please run generate_dataset.py and train_model.py first.")
#     print(f"Missing file: {e}")
#     raise

# # Initialize Dash app
# app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
# app.title = "Movie Analysis Dashboard"

# # Define app layout
# app.layout = dbc.Container([
#     dbc.Row([
#         dbc.Col([
#             html.H1("🎬 Movie Ratings & Box Office Analysis Dashboard", 
#                    className="text-center mb-4 mt-4"),
#             html.P("Analyze movie performance and predict success", 
#                   className="text-center text-muted mb-4")
#         ])
#     ]),
    
#     # Search Section
#     dbc.Row([
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H4("🔍 Search Movie", className="mb-3"),
#                     dbc.InputGroup([
#                         dbc.Input(id="movie-search", placeholder="Enter movie name...", 
#                                  type="text", className="form-control-lg"),
#                         dbc.Button("Search", id="search-button", color="primary", 
#                                   className="btn-lg")
#                     ]),
#                     html.Div(id="search-suggestions", className="mt-2"),
#                     html.Div(id="search-results", className="mt-3")
#                 ])
#             ], className="mb-4")
#         ])
#     ]),
    
#     # Movie Recommendations Section
#     dbc.Row([
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H4("🎬 Movie Recommendations", className="mb-3"),
#                     html.P("Discover great movies based on different criteria", 
#                           className="text-muted mb-3"),
#                     dbc.Tabs([
#                         dbc.Tab(label="⭐ Top Rated", tab_id="top-rated"),
#                         dbc.Tab(label="💰 Highest Grossing", tab_id="highest-grossing"),
#                         dbc.Tab(label="💎 Best Value", tab_id="best-value"),
#                         dbc.Tab(label="🔥 Most Popular", tab_id="most-popular"),
#                         dbc.Tab(label="🎭 By Genre", tab_id="by-genre"),
#                         dbc.Tab(label="🌍 Bollywood Hits", tab_id="bollywood"),
#                     ], id="recommendation-tabs", active_tab="top-rated"),
#                     html.Div(id="recommendation-content", className="mt-3")
#                 ])
#             ], className="mb-4")
#         ])
#     ]),
    
#     # Overview Statistics
#     dbc.Row([
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H5("Total Movies", className="text-muted"),
#                     html.H2(id="total-movies", className="text-primary")
#                 ])
#             ])
#         ], width=3),
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H5("Average Rating", className="text-muted"),
#                     html.H2(id="avg-rating", className="text-success")
#                 ])
#             ])
#         ], width=3),
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H5("Total Box Office", className="text-muted"),
#                     html.H2(id="total-boxoffice", className="text-info")
#                 ])
#             ])
#         ], width=3),
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H5("Success Rate", className="text-muted"),
#                     html.H2(id="success-rate", className="text-warning")
#                 ])
#             ])
#         ], width=3)
#     ], className="mb-4"),
    
#     # Charts Row 1
#     dbc.Row([
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H5("Rating Distribution", className="mb-3"),
#                     html.P("This histogram shows the distribution of movie ratings across all films in the dataset.", 
#                            className="text-muted small mb-2"),
#                     html.P("Most movies cluster around the average rating, with fewer films at the extremes of very high or very low scores.", 
#                            className="text-muted small mb-3"),
#                     dcc.Graph(id="rating-distribution")
#                 ])
#             ])
#         ], width=6),
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H5("Box Office by Genre", className="mb-3"),
#                     html.P("This bar chart compares the average box office revenue across different movie genres.", 
#                            className="text-muted small mb-2"),
#                     html.P("Action and Adventure genres typically generate higher revenues, while Drama and Romance films tend to have lower box office performance.", 
#                            className="text-muted small mb-3"),
#                     dcc.Graph(id="boxoffice-genre")
#                 ])
#             ])
#         ], width=6)
#     ], className="mb-4"),
    
#     # Charts Row 2
#     dbc.Row([
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H5("Rating vs Box Office", className="mb-3"),
#                     html.P("This scatter plot explores the relationship between movie ratings and box office performance.", 
#                            className="text-muted small mb-2"),
#                     html.P("The bubble size represents budget, and colors indicate success (green) or failure (red). Higher ratings generally correlate with better box office results.", 
#                            className="text-muted small mb-3"),
#                     dcc.Graph(id="rating-boxoffice-scatter")
#                 ])
#             ])
#         ], width=6),
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H5("Movies by Year", className="mb-3"),
#                     html.P("This line chart displays the number of movies released each year in the dataset.", 
#                            className="text-muted small mb-2"),
#                     html.P("The trend shows how movie production has evolved over time, with recent years typically having more films in the dataset.", 
#                            className="text-muted small mb-3"),
#                     dcc.Graph(id="movies-by-year")
#                 ])
#             ])
#         ], width=6)
#     ], className="mb-4"),
    
#     # Charts Row 3
#     dbc.Row([
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H5("Top 10 Movies by Box Office", className="mb-3"),
#                     html.P("This horizontal bar chart showcases the highest-grossing movies in the dataset ranked by box office revenue.", 
#                            className="text-muted small mb-2"),
#                     html.P("The color intensity represents the movie's rating, helping identify which top earners also received critical acclaim.", 
#                            className="text-muted small mb-3"),
#                     dcc.Graph(id="top-movies")
#                 ])
#             ])
#         ], width=6),
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H5("Genre Distribution", className="mb-3"),
#                     html.P("This pie chart illustrates the proportion of movies across different genres in the dataset.", 
#                            className="text-muted small mb-2"),
#                     html.P("The distribution helps understand genre popularity and representation, showing which types of films are most common in the collection.", 
#                            className="text-muted small mb-3"),
#                     dcc.Graph(id="genre-distribution")
#                 ])
#             ])
#         ], width=6)
#     ], className="mb-4"),
    
#     # Charts Row 4 - Bollywood vs Hollywood
#     dbc.Row([
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H5("Bollywood vs Hollywood Comparison", className="mb-3"),
#                     html.P("This chart compares average metrics between Bollywood and Hollywood movies in the dataset.", 
#                            className="text-muted small mb-2"),
#                     html.P("It shows differences in ratings, box office performance, budgets, and runtime between the two film industries.", 
#                            className="text-muted small mb-3"),
#                     dcc.Graph(id="region-comparison")
#                 ])
#             ])
#         ], width=12)
#     ], className="mb-4"),
    
    
#     # Prediction Section
#     dbc.Row([
#         dbc.Col([
#             dbc.Card([
#                 dbc.CardBody([
#                     html.H4("🎯 Movie Success Prediction", className="mb-3"),
#                     html.Div(id="prediction-result")
#                 ])
#             ])
#         ])
#     ], className="mb-4"),
    
#     # Hidden div to trigger initial load
#     html.Div(id="initial-load", style={"display": "none"}, children="load")
    
# ], fluid=True)

# # Callbacks - Update on page load
# @app.callback(
#     [Output('total-movies', 'children'),
#      Output('avg-rating', 'children'),
#      Output('total-boxoffice', 'children'),
#      Output('success-rate', 'children'),
#      Output('rating-distribution', 'figure'),
#      Output('boxoffice-genre', 'figure'),
#      Output('rating-boxoffice-scatter', 'figure'),
#      Output('movies-by-year', 'figure'),
#      Output('top-movies', 'figure'),
#      Output('genre-distribution', 'figure'),
#      Output('region-comparison', 'figure')],
#     Input('initial-load', 'children')
# )
# def update_dashboard(_):
#     # Statistics
#     total = len(df)
#     avg_rating = f"{df['rating'].mean():.2f}"
#     total_boxoffice = f"${df['box_office'].sum()/1e9:.2f}B"
#     success_rate = f"{(df['success'].sum() / len(df) * 100):.1f}%"
    
#     # Rating distribution
#     fig1 = px.histogram(df, x='rating', nbins=20, 
#                       title='Distribution of Movie Ratings',
#                       labels={'rating': 'Rating', 'count': 'Number of Movies'},
#                       color_discrete_sequence=['#1f77b4'])
#     fig1.update_layout(template='plotly_white', showlegend=False)
    
#     # Box office by genre
#     genre_boxoffice = df.groupby('genre')['box_office'].mean().sort_values(ascending=False)
#     fig2 = px.bar(x=genre_boxoffice.index, y=genre_boxoffice.values,
#                 labels={'x': 'Genre', 'y': 'Average Box Office (Millions)'},
#                 color=genre_boxoffice.values,
#                 color_continuous_scale='Viridis')
#     fig2.update_layout(template='plotly_white', showlegend=False)
    
#     # Scatter plot
#     fig3 = px.scatter(df, x='rating', y='box_office', 
#                     color='success', size='budget',
#                     hover_data=['title', 'genre', 'year'],
#                     labels={'rating': 'Rating', 'box_office': 'Box Office (Millions)'},
#                     color_discrete_map={1: 'green', 0: 'red'})
#     fig3.update_layout(template='plotly_white')
    
#     # Movies by year
#     movies_per_year = df.groupby('year').size()
#     fig4 = px.line(x=movies_per_year.index, y=movies_per_year.values,
#                  labels={'x': 'Year', 'y': 'Number of Movies'},
#                  markers=True)
#     fig4.update_layout(template='plotly_white')
    
#     # Top movies
#     top_movies = df.nlargest(10, 'box_office')[['title', 'box_office', 'rating']]
#     fig5 = px.bar(top_movies, x='box_office', y='title', orientation='h',
#                 labels={'box_office': 'Box Office (Millions)', 'title': 'Movie'},
#                 color='rating',
#                 color_continuous_scale='YlOrRd')
#     fig5.update_layout(template='plotly_white', yaxis={'categoryorder': 'total ascending'}, showlegend=False)
    
#     # Genre distribution
#     genre_counts = df['genre'].value_counts()
#     fig6 = px.pie(values=genre_counts.values, names=genre_counts.index,
#                 title='Movies by Genre')
#     fig6.update_layout(template='plotly_white')
    
#     # Region comparison (Bollywood vs Hollywood)
#     if 'region' in df.columns:
#         region_stats = df.groupby('region').agg({
#             'rating': 'mean',
#             'box_office': 'mean',
#             'budget': 'mean',
#             'runtime': 'mean'
#         }).reset_index()
        
#         fig7 = make_subplots(
#             rows=2, cols=2,
#             subplot_titles=('Average Rating', 'Average Box Office (M)', 
#                           'Average Budget (M)', 'Average Runtime (min)'),
#             specs=[[{"type": "bar"}, {"type": "bar"}],
#                    [{"type": "bar"}, {"type": "bar"}]]
#         )
        
#         fig7.add_trace(
#             go.Bar(x=region_stats['region'], y=region_stats['rating'], 
#                   name='Rating', marker_color='#1f77b4'),
#             row=1, col=1
#         )
#         fig7.add_trace(
#             go.Bar(x=region_stats['region'], y=region_stats['box_office'], 
#                   name='Box Office', marker_color='#2ca02c'),
#             row=1, col=2
#         )
#         fig7.add_trace(
#             go.Bar(x=region_stats['region'], y=region_stats['budget'], 
#                   name='Budget', marker_color='#ff7f0e'),
#             row=2, col=1
#         )
#         fig7.add_trace(
#             go.Bar(x=region_stats['region'], y=region_stats['runtime'], 
#                   name='Runtime', marker_color='#d62728'),
#             row=2, col=2
#         )
        
#         fig7.update_layout(
#             height=600,
#             showlegend=False,
#             template='plotly_white',
#             title_text="Bollywood vs Hollywood Comparison"
#         )
#     else:
#         # Fallback if region column doesn't exist
#         fig7 = px.bar(x=['All Movies'], y=[df['rating'].mean()], 
#                      title='Average Rating')
#         fig7.update_layout(template='plotly_white')
    
#     return total, avg_rating, total_boxoffice, success_rate, fig1, fig2, fig3, fig4, fig5, fig6, fig7

# # Search suggestions callback
# @app.callback(
#     Output('search-suggestions', 'children'),
#     Input('movie-search', 'value')
# )
# def update_suggestions(search_term):
#     if not search_term or len(search_term) < 2:
#         return ""
    
#     search_term_lower = search_term.lower()
#     matches = df[df['title'].str.lower().str.contains(search_term_lower, na=False)].head(5)
    
#     if matches.empty:
#         return ""
    
#     suggestion_items = []
#     for pos, (idx, movie) in enumerate(matches.iterrows()):
#         suggestion_items.append(
#             dbc.ListGroupItem(
#                 [
#                     html.Div([
#                         html.Strong(movie['title']), 
#                         html.Span(f" ({int(movie['year'])})", className="text-muted ms-2"),
#                         html.Br(),
#                         html.Small(f"{movie['genre']} • Rating: {movie['rating']:.1f}/10", 
#                                   className="text-muted")
#                     ])
#                 ],
#                 action=True,
#                 id={"type": "suggestion-item", "index": pos},
#                 n_clicks=0,
#                 className="suggestion-item"
#             )
#         )
    
#     return dbc.ListGroup(suggestion_items, flush=True)

# # Handle suggestion clicks - store selected movie title
# @app.callback(
#     [Output('movie-search', 'value'),
#      Output('search-button', 'n_clicks')],
#     Input({"type": "suggestion-item", "index": ALL}, 'n_clicks'),
#     State('movie-search', 'value'),
#     prevent_initial_call=True
# )
# def select_suggestion(n_clicks_list, current_search):
#     ctx = dash.callback_context
#     if not ctx.triggered:
#         return dash.no_update, dash.no_update
    
#     if not current_search or len(current_search) < 2:
#         return dash.no_update, dash.no_update
    
#     # Find which suggestion was clicked
#     try:
#         matches = df[df['title'].str.lower().str.contains(
#             current_search.lower(), na=False, case=False
#         )].head(5)
        
#         if matches.empty:
#             return dash.no_update, dash.no_update
        
#         # Find the index of clicked item
#         trigger_id = ctx.triggered[0]['prop_id']
#         import re
#         # Extract index from JSON-like string: {"type":"suggestion-item","index":0}.n_clicks
#         match = re.search(r'"index"\s*:\s*(\d+)', trigger_id)
#         if match:
#             clicked_pos = int(match.group(1))
#             if clicked_pos < len(matches):
#                 selected_title = matches.iloc[clicked_pos]['title']
#                 # Get current n_clicks and increment
#                 current_clicks = ctx.triggered[0]['value']
#                 if current_clicks is None:
#                     current_clicks = 0
#                 return selected_title, current_clicks + 1
#     except Exception as e:
#         # If any error occurs, just return no update
#         pass
    
#     return dash.no_update, dash.no_update

# @app.callback(
#     [Output('search-results', 'children'),
#      Output('prediction-result', 'children')],
#     [Input('search-button', 'n_clicks')],
#     [State('movie-search', 'value')]
# )
# def search_movie(n_clicks, search_term):
#     if not search_term or (n_clicks is None or n_clicks == 0):
#         return "", ""
    
#     # Search for movie
#     search_term_lower = search_term.lower()
#     matches = df[df['title'].str.lower().str.contains(search_term_lower, na=False)]
    
#     if matches.empty:
#         return dbc.Alert("No movies found. Please try a different search term.", 
#                         color="warning"), ""
    
#     # Get first match
#     movie = matches.iloc[0]
    
#     # Prepare features for prediction
#     features = ['rating', 'budget', 'runtime', 'year', 'votes']
#     X = movie[features].values.reshape(1, -1)
#     X_scaled = scaler.transform(X)
    
#     # Make prediction
#     prediction = model.predict(X_scaled)[0]
#     probability = model.predict_proba(X_scaled)[0]
    
#     success_prob = probability[1] * 100 if len(probability) > 1 else probability[0] * 100
    
#     # Create movie info card
#     movie_card = dbc.Card([
#         dbc.CardBody([
#             html.H4(f"📽️ {movie['title']}", className="mb-3"),
#             dbc.Row([
#                 dbc.Col([
#                     html.P([html.Strong("Genre: "), movie['genre']]),
#                     html.P([html.Strong("Year: "), str(int(movie['year']))]),
#                     html.P([html.Strong("Rating: "), f"{movie['rating']:.2f}/10"]),
#                     html.P([html.Strong("Region: "), movie.get('region', 'N/A')]),
#                 ], width=6),
#                 dbc.Col([
#                     html.P([html.Strong("Box Office: "), f"${movie['box_office']:.2f}M"]),
#                     html.P([html.Strong("Budget: "), f"${movie['budget']:.2f}M"]),
#                     html.P([html.Strong("Runtime: "), f"{int(movie['runtime'])} min"]),
#                 ], width=6)
#             ])
#         ])
#     ], className="mb-3")
    
#     # Prediction result
#     prediction_color = "success" if prediction == 1 else "danger"
#     prediction_text = "SUCCESS ✅" if prediction == 1 else "FAILURE ❌"
    
#     prediction_card = dbc.Alert([
#         html.H4(f"Prediction: {prediction_text}", className="mb-2"),
#         html.P(f"Confidence: {success_prob:.1f}%", className="mb-0")
#     ], color=prediction_color)
    
#     return movie_card, prediction_card

# # Recommendations callback
# @app.callback(
#     Output('recommendation-content', 'children'),
#     Input('recommendation-tabs', 'active_tab')
# )
# def update_recommendations(active_tab):
#     # Get available columns
#     available_cols = df.columns.tolist()
#     region_col = 'region' if 'region' in available_cols else None
    
#     if active_tab == "top-rated":
#         # Top 10 highest rated movies
#         cols = ['title', 'rating', 'year', 'genre', 'box_office']
#         if region_col:
#             cols.append(region_col)
#         top_movies = df.nlargest(10, 'rating')[cols]
#         title = "⭐ Top 10 Highest Rated Movies"
#         description = "Movies with the highest ratings in the dataset"
#     elif active_tab == "highest-grossing":
#         # Top 10 highest grossing
#         cols = ['title', 'rating', 'year', 'genre', 'box_office']
#         if region_col:
#             cols.append(region_col)
#         top_movies = df.nlargest(10, 'box_office')[cols]
#         title = "💰 Top 10 Highest Grossing Movies"
#         description = "Movies with the highest box office revenue"
#     elif active_tab == "best-value":
#         # Best value (highest box office to budget ratio)
#         df_value = df.copy()
#         df_value['value_ratio'] = df_value['box_office'] / df_value['budget']
#         cols = ['title', 'rating', 'year', 'genre', 'box_office', 'budget', 'value_ratio']
#         if region_col:
#             cols.append(region_col)
#         top_movies = df_value.nlargest(10, 'value_ratio')[cols]
#         title = "💎 Top 10 Best Value Movies"
#         description = "Movies with the best box office to budget ratio"
#     elif active_tab == "most-popular":
#         # Most popular (highest votes)
#         cols = ['title', 'rating', 'year', 'genre', 'votes']
#         if region_col:
#             cols.append(region_col)
#         top_movies = df.nlargest(10, 'votes')[cols]
#         title = "🔥 Top 10 Most Popular Movies"
#         description = "Movies with the most votes/ratings"
#     elif active_tab == "by-genre":
#         # Top movie from each genre
#         cols = ['title', 'rating', 'year', 'genre', 'box_office']
#         if region_col:
#             cols.append(region_col)
#         top_movies = df.loc[df.groupby('genre')['rating'].idxmax()][cols].sort_values('genre')
#         title = "🎭 Top Movie from Each Genre"
#         description = "Highest rated movie in each genre category"
#     elif active_tab == "bollywood":
#         # Top Bollywood movies
#         if region_col and 'Bollywood' in df[region_col].values:
#             bollywood_df = df[df[region_col] == 'Bollywood']
#             cols = ['title', 'rating', 'year', 'genre', 'box_office', region_col]
#             top_movies = bollywood_df.nlargest(10, 'box_office')[cols]
#             title = "🌍 Top 10 Bollywood Movies"
#             description = "Highest grossing Bollywood films"
#         else:
#             return dbc.Alert("Bollywood data not available in this dataset.", color="warning")
#     else:
#         return ""
    
#     cards = []
#     for idx, movie in top_movies.iterrows():
#         card_content = [
#             html.H5(movie['title'], className="card-title"),
#             html.P([
#                 html.Strong("Rating: "), f"{movie['rating']:.2f}/10",
#                 html.Br(),
#                 html.Strong("Year: "), str(int(movie['year'])),
#                 html.Br(),
#                 html.Strong("Genre: "), movie['genre'],
#             ], className="card-text")
#         ]
        
#         if 'box_office' in movie:
#             card_content.append(html.P([
#                 html.Strong("Box Office: "), f"${movie['box_office']:.2f}M"
#             ], className="card-text text-success"))
        
#         if 'value_ratio' in movie:
#             card_content.append(html.P([
#                 html.Strong("Value Ratio: "), f"{movie['value_ratio']:.2f}x"
#             ], className="card-text text-info"))
        
#         if 'votes' in movie:
#             card_content.append(html.P([
#                 html.Strong("Votes: "), f"{int(movie['votes']):,}"
#             ], className="card-text"))
        
#         # Check for region column in the movie data
#         if region_col and region_col in top_movies.columns and region_col in movie:
#             card_content.append(html.P([
#                 html.Small(movie[region_col], className="badge bg-secondary")
#             ]))
        
#         cards.append(
#             dbc.Col([
#                 dbc.Card([
#                     dbc.CardBody(card_content)
#                 ], className="h-100")
#             ], width=12, md=6, lg=4, className="mb-3")
#         )
    
#     return [
#         html.H5(title, className="mb-2"),
#         html.P(description, className="text-muted mb-3"),
#         dbc.Row(cards)
#     ]

# if __name__ == '__main__':
#     app.run(debug=True, port=8050)

import dash
from dash import dcc, html, Input, Output, State, ALL
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pickle


# Load data and model
try:
    df = pd.read_csv('movie_data.csv')
    model = pickle.load(open('movie_prediction_model.pkl', 'rb'))
    scaler = pickle.load(open('movie_scaler.pkl', 'rb'))
except FileNotFoundError as e:
    print(f"Error: Required files not found. Please run generate_dataset.py and train_model.py first.")
    print(f"Missing file: {e}")
    raise


# Initialize Dash app
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])
app.title = "Movie Analysis Dashboard"


# Define app layout
app.layout = dbc.Container([
    dbc.Row([
        dbc.Col([
            html.H1("🎬 Movie Ratings & Box Office Analysis Dashboard",
                    className="text-center mb-4 mt-4"),
            html.P("Analyze movie performance and predict success",
                   className="text-center text-muted mb-4")
        ])
    ]),

    # Search Section
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("🔍 Search Movie", className="mb-3"),
                    dbc.InputGroup([
                        dbc.Input(id="movie-search", placeholder="Enter movie name...",
                                  type="text", className="form-control-lg"),
                        dbc.Button("Search", id="search-button", color="primary",
                                   className="btn-lg")
                    ]),
                    html.Div(id="search-suggestions", className="mt-2"),
                    html.Div(id="search-results", className="mt-3")
                ])
            ], className="mb-4")
        ])
    ]),

    # Movie Recommendations Section
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("🎬 Movie Recommendations", className="mb-3"),
                    html.P("Discover great movies based on different criteria",
                           className="text-muted mb-3"),
                    dbc.Tabs([
                        dbc.Tab(label="⭐ Top Rated", tab_id="top-rated"),
                        dbc.Tab(label="💰 Highest Grossing", tab_id="highest-grossing"),
                        dbc.Tab(label="💎 Best Value", tab_id="best-value"),
                        dbc.Tab(label="🔥 Most Popular", tab_id="most-popular"),
                        dbc.Tab(label="🎭 By Genre", tab_id="by-genre"),
                        dbc.Tab(label="🌍 Bollywood Hits", tab_id="bollywood"),
                    ], id="recommendation-tabs", active_tab="top-rated"),
                    html.Div(id="recommendation-content", className="mt-3")
                ])
            ], className="mb-4")
        ])
    ]),

    # Overview Statistics
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Total Movies", className="text-muted"),
                    html.H2(id="total-movies", className="text-primary")
                ])
            ])
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Average Rating", className="text-muted"),
                    html.H2(id="avg-rating", className="text-success")
                ])
            ])
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Total Box Office", className="text-muted"),
                    html.H2(id="total-boxoffice", className="text-info")
                ])
            ])
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Success Rate", className="text-muted"),
                    html.H2(id="success-rate", className="text-warning")
                ])
            ])
        ], width=3)
    ], className="mb-4"),

    # Charts Row 1
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Rating Distribution", className="mb-3"),
                    html.P("This histogram shows the distribution of movie ratings across all films in the dataset.",
                           className="text-muted small mb-2"),
                    html.P("Most movies cluster around the average rating, with fewer films at the extremes of very high or very low scores.",
                           className="text-muted small mb-3"),
                    dcc.Graph(id="rating-distribution")
                ])
            ])
        ], width=6),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Box Office by Genre", className="mb-3"),
                    html.P("This bar chart compares the average box office revenue across different movie genres.",
                           className="text-muted small mb-2"),
                    html.P("Action and Adventure genres typically generate higher revenues, while Drama and Romance films tend to have lower box office performance.",
                           className="text-muted small mb-3"),
                    dcc.Graph(id="boxoffice-genre")
                ])
            ])
        ], width=6)
    ], className="mb-4"),

    # Charts Row 2
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Rating vs Box Office", className="mb-3"),
                    html.P("This scatter plot explores the relationship between movie ratings and box office performance.",
                           className="text-muted small mb-2"),
                    html.P("The bubble size represents budget, and colors indicate success (green) or failure (red). Higher ratings generally correlate with better box office results.",
                           className="text-muted small mb-3"),
                    dcc.Graph(id="rating-boxoffice-scatter")
                ])
            ])
        ], width=6),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Movies by Year", className="mb-3"),
                    html.P("This line chart displays the number of movies released each year in the dataset.",
                           className="text-muted small mb-2"),
                    html.P("The trend shows how movie production has evolved over time, with recent years typically having more films in the dataset.",
                           className="text-muted small mb-3"),
                    dcc.Graph(id="movies-by-year")
                ])
            ])
        ], width=6)
    ], className="mb-4"),

    # Charts Row 3
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Top 10 Movies by Box Office", className="mb-3"),
                    html.P("This horizontal bar chart showcases the highest-grossing movies in the dataset ranked by box office revenue.",
                           className="text-muted small mb-2"),
                    html.P("The color intensity represents the movie's rating, helping identify which top earners also received critical acclaim.",
                           className="text-muted small mb-3"),
                    dcc.Graph(id="top-movies")
                ])
            ])
        ], width=6),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Genre Distribution", className="mb-3"),
                    html.P("This pie chart illustrates the proportion of movies across different genres in the dataset.",
                           className="text-muted small mb-2"),
                    html.P("The distribution helps understand genre popularity and representation, showing which types of films are most common in the collection.",
                           className="text-muted small mb-3"),
                    dcc.Graph(id="genre-distribution")
                ])
            ])
        ], width=6)
    ], className="mb-4"),

    # Charts Row 4 - Bollywood vs Hollywood + Correlation Heatmap
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Bollywood vs Hollywood Comparison", className="mb-3"),
                    html.P("This chart compares average metrics between Bollywood and Hollywood movies in the dataset.",
                           className="text-muted small mb-2"),
                    html.P("It shows differences in ratings, box office performance, budgets, and runtime between the two film industries.",
                           className="text-muted small mb-3"),
                    dcc.Graph(id="region-comparison")
                ])
            ])
        ], width=6),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H5("Feature Correlation Heatmap", className="mb-3"),
                    html.P("This heatmap shows correlations between key numeric features such as rating, budget, box office, runtime, votes, and year.",
                           className="text-muted small mb-2"),
                    html.P("Stronger positive or negative values indicate stronger linear relationships, helping to understand how these variables move together.",
                           className="text-muted small mb-3"),
                    dcc.Graph(id="correlation-heatmap")
                ])
            ])
        ], width=6)
    ], className="mb-4"),

    # Prediction Section
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("🎯 Movie Success Prediction", className="mb-3"),
                    html.Div(id="prediction-result")
                ])
            ])
        ])
    ], className="mb-4"),

    # Hidden div to trigger initial load
    html.Div(id="initial-load", style={"display": "none"}, children="load")

], fluid=True)


# Callbacks - Update on page load
@app.callback(
    [Output('total-movies', 'children'),
     Output('avg-rating', 'children'),
     Output('total-boxoffice', 'children'),
     Output('success-rate', 'children'),
     Output('rating-distribution', 'figure'),
     Output('boxoffice-genre', 'figure'),
     Output('rating-boxoffice-scatter', 'figure'),
     Output('movies-by-year', 'figure'),
     Output('top-movies', 'figure'),
     Output('genre-distribution', 'figure'),
     Output('region-comparison', 'figure'),
     Output('correlation-heatmap', 'figure')],
    Input('initial-load', 'children')
)
def update_dashboard(_):
    # Statistics
    total = len(df)
    avg_rating = f"{df['rating'].mean():.2f}"
    total_boxoffice = f"${df['box_office'].sum()/1e9:.2f}B"
    success_rate = f"{(df['success'].sum() / len(df) * 100):.1f}%"

    # Rating distribution
    fig1 = px.histogram(df, x='rating', nbins=20,
                        title='Distribution of Movie Ratings',
                        labels={'rating': 'Rating', 'count': 'Number of Movies'},
                        color_discrete_sequence=['#1f77b4'])
    fig1.update_layout(template='plotly_white', showlegend=False)

    # Box office by genre
    genre_boxoffice = df.groupby('genre')['box_office'].mean().sort_values(ascending=False)
    fig2 = px.bar(x=genre_boxoffice.index, y=genre_boxoffice.values,
                  labels={'x': 'Genre', 'y': 'Average Box Office (Millions)'},
                  color=genre_boxoffice.values,
                  color_continuous_scale='Viridis')
    fig2.update_layout(template='plotly_white', showlegend=False)

    # Scatter plot
    fig3 = px.scatter(df, x='rating', y='box_office',
                      color='success', size='budget',
                      hover_data=['title', 'genre', 'year'],
                      labels={'rating': 'Rating', 'box_office': 'Box Office (Millions)'},
                      color_discrete_map={1: 'green', 0: 'red'})
    fig3.update_layout(template='plotly_white')

    # Movies by year
    movies_per_year = df.groupby('year').size()
    fig4 = px.line(x=movies_per_year.index, y=movies_per_year.values,
                   labels={'x': 'Year', 'y': 'Number of Movies'},
                   markers=True)
    fig4.update_layout(template='plotly_white')

    # Top movies
    top_movies = df.nlargest(10, 'box_office')[['title', 'box_office', 'rating']]
    fig5 = px.bar(top_movies, x='box_office', y='title', orientation='h',
                  labels={'box_office': 'Box Office (Millions)', 'title': 'Movie'},
                  color='rating',
                  color_continuous_scale='YlOrRd')
    fig5.update_layout(template='plotly_white', yaxis={'categoryorder': 'total ascending'}, showlegend=False)

    # Genre distribution
    genre_counts = df['genre'].value_counts()
    fig6 = px.pie(values=genre_counts.values, names=genre_counts.index,
                  title='Movies by Genre')
    fig6.update_layout(template='plotly_white')

    # Region comparison (Bollywood vs Hollywood)
    if 'region' in df.columns:
        region_stats = df.groupby('region').agg({
            'rating': 'mean',
            'box_office': 'mean',
            'budget': 'mean',
            'runtime': 'mean'
        }).reset_index()

        fig7 = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Average Rating', 'Average Box Office (M)',
                            'Average Budget (M)', 'Average Runtime (min)'),
            specs=[[{"type": "bar"}, {"type": "bar"}],
                   [{"type": "bar"}, {"type": "bar"}]]
        )

        fig7.add_trace(
            go.Bar(x=region_stats['region'], y=region_stats['rating'],
                   name='Rating', marker_color='#1f77b4'),
            row=1, col=1
        )
        fig7.add_trace(
            go.Bar(x=region_stats['region'], y=region_stats['box_office'],
                   name='Box Office', marker_color='#2ca02c'),
            row=1, col=2
        )
        fig7.add_trace(
            go.Bar(x=region_stats['region'], y=region_stats['budget'],
                   name='Budget', marker_color='#ff7f0e'),
            row=2, col=1
        )
        fig7.add_trace(
            go.Bar(x=region_stats['region'], y=region_stats['runtime'],
                   name='Runtime', marker_color='#d62728'),
            row=2, col=2
        )

        fig7.update_layout(
            height=600,
            showlegend=False,
            template='plotly_white',
            title_text="Bollywood vs Hollywood Comparison"
        )
    else:
        fig7 = px.bar(x=['All Movies'], y=[df['rating'].mean()],
                      title='Average Rating')
        fig7.update_layout(template='plotly_white')

    # Correlation heatmap
    corr_features = ['rating', 'budget', 'box_office', 'runtime', 'votes', 'year']
    corr_matrix = df[corr_features].corr()

    fig8 = px.imshow(
        corr_matrix,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        aspect="auto",
        labels=dict(color="Correlation"),
        title="Correlation Heatmap of Movie Features"
    )
    fig8.update_layout(
        template='plotly_white',
        height=600
    )

    return total, avg_rating, total_boxoffice, success_rate, fig1, fig2, fig3, fig4, fig5, fig6, fig7, fig8


# Search suggestions callback
@app.callback(
    Output('search-suggestions', 'children'),
    Input('movie-search', 'value')
)
def update_suggestions(search_term):
    if not search_term or len(search_term) < 2:
        return ""

    search_term_lower = search_term.lower()
    matches = df[df['title'].str.lower().str.contains(search_term_lower, na=False)].head(5)

    if matches.empty:
        return ""

    suggestion_items = []
    for pos, (idx, movie) in enumerate(matches.iterrows()):
        suggestion_items.append(
            dbc.ListGroupItem(
                [
                    html.Div([
                        html.Strong(movie['title']),
                        html.Span(f" ({int(movie['year'])})", className="text-muted ms-2"),
                        html.Br(),
                        html.Small(f"{movie['genre']} • Rating: {movie['rating']:.1f}/10",
                                   className="text-muted")
                    ])
                ],
                action=True,
                id={"type": "suggestion-item", "index": pos},
                n_clicks=0,
                className="suggestion-item"
            )
        )

    return dbc.ListGroup(suggestion_items, flush=True)


# Handle suggestion clicks - store selected movie title
@app.callback(
    [Output('movie-search', 'value'),
     Output('search-button', 'n_clicks')],
    Input({"type": "suggestion-item", "index": ALL}, 'n_clicks'),
    State('movie-search', 'value'),
    prevent_initial_call=True
)
def select_suggestion(n_clicks_list, current_search):
    ctx = dash.callback_context
    if not ctx.triggered:
        return dash.no_update, dash.no_update

    if not current_search or len(current_search) < 2:
        return dash.no_update, dash.no_update

    try:
        matches = df[df['title'].str.lower().str.contains(
            current_search.lower(), na=False, case=False
        )].head(5)

        if matches.empty:
            return dash.no_update, dash.no_update

        trigger_id = ctx.triggered[0]['prop_id']
        import re
        match = re.search(r'"index"\s*:\s*(\d+)', trigger_id)
        if match:
            clicked_pos = int(match.group(1))
            if clicked_pos < len(matches):
                selected_title = matches.iloc[clicked_pos]['title']
                current_clicks = ctx.triggered[0]['value']
                if current_clicks is None:
                    current_clicks = 0
                return selected_title, current_clicks + 1
    except Exception:
        pass

    return dash.no_update, dash.no_update


@app.callback(
    [Output('search-results', 'children'),
     Output('prediction-result', 'children')],
    [Input('search-button', 'n_clicks')],
    [State('movie-search', 'value')]
)
def search_movie(n_clicks, search_term):
    if not search_term or (n_clicks is None or n_clicks == 0):
        return "", ""

    search_term_lower = search_term.lower()
    matches = df[df['title'].str.lower().str.contains(search_term_lower, na=False)]

    if matches.empty:
        return dbc.Alert("No movies found. Please try a different search term.",
                         color="warning"), ""

    movie = matches.iloc[0]

    features = ['rating', 'budget', 'runtime', 'year', 'votes']
    X = movie[features].values.reshape(1, -1)
    X_scaled = scaler.transform(X)

    prediction = model.predict(X_scaled)[0]
    probability = model.predict_proba(X_scaled)[0]

    success_prob = probability[1] * 100 if len(probability) > 1 else probability[0] * 100

    movie_card = dbc.Card([
        dbc.CardBody([
            html.H4(f"📽️ {movie['title']}", className="mb-3"),
            dbc.Row([
                dbc.Col([
                    html.P([html.Strong("Genre: "), movie['genre']]),
                    html.P([html.Strong("Year: "), str(int(movie['year']))]),
                    html.P([html.Strong("Rating: "), f"{movie['rating']:.2f}/10"]),
                    html.P([html.Strong("Region: "), movie.get('region', 'N/A')]),
                ], width=6),
                dbc.Col([
                    html.P([html.Strong("Box Office: "), f"${movie['box_office']:.2f}M"]),
                    html.P([html.Strong("Budget: "), f"${movie['budget']:.2f}M"]),
                    html.P([html.Strong("Runtime: "), f"{int(movie['runtime'])} min"]),
                ], width=6)
            ])
        ])
    ], className="mb-3")

    prediction_color = "success" if prediction == 1 else "danger"
    prediction_text = "SUCCESS ✅" if prediction == 1 else "FAILURE ❌"

    prediction_card = dbc.Alert([
        html.H4(f"Prediction: {prediction_text}", className="mb-2"),
        html.P(f"Confidence: {success_prob:.1f}%", className="mb-0")
    ], color=prediction_color)

    return movie_card, prediction_card


# Recommendations callback
@app.callback(
    Output('recommendation-content', 'children'),
    Input('recommendation-tabs', 'active_tab')
)
def update_recommendations(active_tab):
    available_cols = df.columns.tolist()
    region_col = 'region' if 'region' in available_cols else None

    if active_tab == "top-rated":
        cols = ['title', 'rating', 'year', 'genre', 'box_office']
        if region_col:
            cols.append(region_col)
        top_movies = df.nlargest(10, 'rating')[cols]
        title = "⭐ Top 10 Highest Rated Movies"
        description = "Movies with the highest ratings in the dataset"
    elif active_tab == "highest-grossing":
        cols = ['title', 'rating', 'year', 'genre', 'box_office']
        if region_col:
            cols.append(region_col)
        top_movies = df.nlargest(10, 'box_office')[cols]
        title = "💰 Top 10 Highest Grossing Movies"
        description = "Movies with the highest box office revenue"
    elif active_tab == "best-value":
        df_value = df.copy()
        df_value['value_ratio'] = df_value['box_office'] / df_value['budget']
        cols = ['title', 'rating', 'year', 'genre', 'box_office', 'budget', 'value_ratio']
        if region_col:
            cols.append(region_col)
        top_movies = df_value.nlargest(10, 'value_ratio')[cols]
        title = "💎 Top 10 Best Value Movies"
        description = "Movies with the best box office to budget ratio"
    elif active_tab == "most-popular":
        cols = ['title', 'rating', 'year', 'genre', 'votes']
        if region_col:
            cols.append(region_col)
        top_movies = df.nlargest(10, 'votes')[cols]
        title = "🔥 Top 10 Most Popular Movies"
        description = "Movies with the most votes/ratings"
    elif active_tab == "by-genre":
        cols = ['title', 'rating', 'year', 'genre', 'box_office']
        if region_col:
            cols.append(region_col)
        top_movies = df.loc[df.groupby('genre')['rating'].idxmax()][cols].sort_values('genre')
        title = "🎭 Top Movie from Each Genre"
        description = "Highest rated movie in each genre category"
    elif active_tab == "bollywood":
        if region_col and 'Bollywood' in df[region_col].values:
            bollywood_df = df[df[region_col] == 'Bollywood']
            cols = ['title', 'rating', 'year', 'genre', 'box_office', region_col]
            top_movies = bollywood_df.nlargest(10, 'box_office')[cols]
            title = "🌍 Top 10 Bollywood Movies"
            description = "Highest grossing Bollywood films"
        else:
            return dbc.Alert("Bollywood data not available in this dataset.", color="warning")
    else:
        return ""

    cards = []
    for idx, movie in top_movies.iterrows():
        card_content = [
            html.H5(movie['title'], className="card-title"),
            html.P([
                html.Strong("Rating: "), f"{movie['rating']:.2f}/10",
                html.Br(),
                html.Strong("Year: "), str(int(movie['year'])),
                html.Br(),
                html.Strong("Genre: "), movie['genre'],
            ], className="card-text")
        ]

        if 'box_office' in movie:
            card_content.append(html.P([
                html.Strong("Box Office: "), f"${movie['box_office']:.2f}M"
            ], className="card-text text-success"))

        if 'value_ratio' in movie:
            card_content.append(html.P([
                html.Strong("Value Ratio: "), f"{movie['value_ratio']:.2f}x"
            ], className="card-text text-info"))

        if 'votes' in movie:
            card_content.append(html.P([
                html.Strong("Votes: "), f"{int(movie['votes']):,}"
            ], className="card-text"))

        if region_col and region_col in top_movies.columns and region_col in movie:
            card_content.append(html.P([
                html.Small(movie[region_col], className="badge bg-secondary")
            ]))

        cards.append(
            dbc.Col([
                dbc.Card([
                    dbc.CardBody(card_content)
                ], className="h-100")
            ], width=12, md=6, lg=4, className="mb-3")
        )

    return [
        html.H5(title, className="mb-2"),
        html.P(description, className="text-muted mb-3"),
        dbc.Row(cards)
    ]


if __name__ == '__main__':
    app.run(debug=True, port=8050)
