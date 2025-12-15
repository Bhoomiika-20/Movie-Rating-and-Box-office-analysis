# Movie Ratings & Box Office Analysis Dashboard

A comprehensive data visualization and prediction dashboard for analyzing movie ratings, box office performance, and predicting movie success.

## Features

- 📊 **Interactive Visualizations**: Multiple charts and graphs showing:
  - Rating distribution
  - Box office by genre
  - Rating vs Box office scatter plot
  - Movies by year
  - Top 10 movies by box office
  - Genre distribution

- 🔍 **Movie Search**: Search for any movie in the dataset and view detailed analysis

- 🎯 **Success Prediction**: Machine learning model that predicts whether a movie will be successful based on:
  - Rating
  - Budget
  - Runtime
  - Year
  - Number of votes

- 📈 **Statistics Dashboard**: Overview metrics including:
  - Total movies in dataset
  - Average rating
  - Total box office revenue
  - Success rate

## Dataset

The dataset contains over 3,500 movies with the following information:
- Title
- Genre
- Year
- Rating (0-10)
- Budget (millions)
- Box Office Revenue (millions)
- Runtime (minutes)
- Number of votes
- Success indicator

## Installation

1. Install required packages:
```bash
pip install -r requirements.txt
```

2. Generate the movie dataset:
```bash
python generate_dataset.py
```

3. Train the prediction model:
```bash
python train_model.py
```

4. Run the dashboard:
```bash
python app.py
```

5. Open your browser and navigate to:
```
http://localhost:8050
```

## Usage

1. **View Overall Statistics**: The dashboard automatically displays overview statistics and charts for all movies.

2. **Search for a Movie**: 
   - Enter a movie name in the search box
   - Click "Search"
   - View detailed information about the movie
   - See the success/failure prediction with confidence score

3. **Explore Visualizations**: 
   - Hover over charts to see detailed information
   - Charts are interactive and update based on the dataset

## Technologies Used

- **Dash**: Web framework for building the dashboard
- **Plotly**: Interactive visualizations
- **Pandas**: Data manipulation and analysis
- **Scikit-learn**: Machine learning model for predictions
- **Bootstrap**: Styling and responsive design

## Model Details

The prediction model uses a Random Forest Classifier with the following features:
- Rating
- Budget
- Runtime
- Year
- Number of votes

A movie is considered successful if:
- Box office revenue > 2x budget
- Rating > 6.0

## Project Structure

```
dvp/
├── app.py                 # Main Dash application
├── generate_dataset.py    # Script to generate movie dataset
├── train_model.py         # Script to train ML model
├── movie_data.csv         # Movie dataset (generated)
├── movie_prediction_model.pkl  # Trained model (generated)
├── movie_scaler.pkl       # Feature scaler (generated)
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## License

This project is for educational purposes.

