# MelodyMatch 🎵

MelodyMatch is a Human-Like Music Recommendation System powered by AI. It uses Natural Language Processing (NLP) to recommend songs based on textual features such as genre, mood, artist, and language, leveraging a Term Frequency-Inverse Document Frequency (TF-IDF) approach combined with Cosine Similarity.

## Features
- **AI-Powered Recommendations:** Compares the input song with the dataset using text embeddings to find the most similar tracks.
- **Easy-to-use Web Interface:** A sleek Gradio-powered web interface for entering your favorite songs and viewing recommendations.
- **Rich Dataset:** Uses custom dataset containing information like song name, artist, language, genre, and mood, along with direct YouTube links.

## Project Structure

```
Melody-Match_Project/
├── data/
│   └── Songs.csv                  # The local song dataset
├── frontend/
│   ├── __init__.py
│   └── app.py                     # Gradio interface definition
├── src/
│   ├── __init__.py
│   └── recommender.py             # Core recommendation logic & data processing
├── main.py                        # Application entry point
├── requirements.txt               # Dependencies
└── README.md                      # Project documentation
```

## Setup and Installation

1. **Clone or Download the Repository**
2. **Navigate to the Project Directory:**
   ```bash
   cd Melody-Match_Project
   ```
3. **Install the Requirements:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

To run the application, simply execute:

```bash
python main.py
```

This will initialize the recommendation model, load the dataset, and launch a local web server (typically running on `http://127.0.0.1:7860`). Open this URL in your browser to interact with the application.

## Technologies Used
- [Pandas](https://pandas.pydata.org/) - For data manipulation and analysis.
- [Scikit-learn](https://scikit-learn.org/) - For TF-IDF Vectorization and Cosine Similarity computations.
- [Gradio](https://gradio.app/) - For building the interactive web frontend.
