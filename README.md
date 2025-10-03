# Movie Recommender System

Unlock Your Next Favorite Film! Our NLP-powered Movie Recommendation Web App delivers tailored suggestions based on cast, genres, and production companies. Explore a seamless Streamlit interface, also, you can see the description of selected movies and access a list of all movies.

## Project Overview

Our Movie Recommender System, built using Python and Natural Language Processing (NLP), offers a user-friendly way to discover your next favorite movie. We utilize the bag-of-words concept to generate movie recommendations based on factors like similarity, tags, genre, and production company. Additionally, you can access detailed information about each movie and its cast.

## Sample Application Screenshots


![Sample Image 1](https://github.com/AnupamMittal-21/Movie-Recommender-System/assets/96871662/cce0c494-4dde-4872-868b-2f6f23b24a68)
![Sample Image 2](https://github.com/AnupamMittal-21/Movie-Recommender-System/assets/96871662/ff4fd4bd-1cf3-4580-9614-67e8698b45e5)


**Description Page:** Explore essential movie details and information about the cast.


![Sample Image 3](https://github.com/AnupamMittal-21/Movie-Recommender-System/assets/96871662/beb53c76-4cd1-466d-b32d-97a63555c043)
![Sample Image 4](https://github.com/AnupamMittal-21/Movie-Recommender-System/assets/96871662/bb6915a7-8c49-4bd8-ade9-45caeb701d75)


**Check All Movies Page:** Navigate between pages with ease using buttons or the slider.


![Sample Image 5](https://github.com/AnupamMittal-21/Movie-Recommender-System/assets/96871662/02473070-91cf-45a0-8016-eee8b70ee2ae)


## Watch the Demo


For a live demonstration of our Movie Recommender System, watch the following video:
[![Watch the Demo](https://img.youtube.com/vi/0BJgu4qZqOM/0.jpg)](https://youtu.be/0BJgu4qZqOM)


## Try the App

Explore the Movie Recommender System yourself! Our app is deployed on Streamlit. Click the link below to get started:
[**Movie Recommender System App**](https://movie-recommender-syst.streamlit.app/)

## GitHub Repository
[https://github.com/DhruvinXDev/Movie-recommendation-system.git](https://github.com/DhruvinXDev/Movie-recommendation-system.git)

## Installation Guide (Windows)

Follow these steps to set up and run the application:

1. **Clone the Repository:**
    ```cmd
    git clone https://github.com/DhruvinXDev/Movie-recommendation-system.git
    cd Movie-recommendation-system
    ```
2. **Install Python (Recommended: 3.10 or 3.11):**
   Download from [python.org](https://www.python.org/downloads/) and add Python to PATH.
3. **Create and activate a virtual environment:**
    ```cmd
    python -m venv venv
    venv\Scripts\activate
    ```
4. **Upgrade pip, setuptools, and wheel:**
    ```cmd
    python -m pip install --upgrade pip setuptools wheel
    ```
5. **Install dependencies:**
    ```cmd
    pip install -r requirements.txt
    ```
6. **Install NLTK and download stopwords:**
    ```cmd
    pip install nltk
    python -c "import nltk; nltk.download('stopwords')"
    ```
7. **Run the application:**
    ```cmd
    streamlit run main.py
    ```

---

## Troubleshooting

### Common Issues & Solutions

**1. pip install errors**
- Use Python 3.10 or 3.11 (not 3.13).
- Upgrade pip: `python -m pip install --upgrade pip`
- Install problematic packages individually: `pip install <package-name>`
- For C++ build errors, install [Microsoft C++ Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/).

**2. NLTK stopwords download error**
- Ensure NLTK is installed: `pip install nltk`
- Run as Administrator if you get permission errors.
- Set a custom download directory:
  ```cmd
  python -c "import nltk; nltk.download('stopwords', download_dir=r'C:\nltk_data')"
  ```

**3. Streamlit not found**
- Install with: `pip install streamlit`

**4. Python not recognized**
- Add Python to your system PATH.

**5. Data files missing**
- Ensure all CSV and PKL files are present in the `Files/` directory.

---

## Additional Help
If you encounter any other issues, please open an issue on the [GitHub repository](https://github.com/DhruvinXDev/Movie-recommendation-system.git/issues).

Discover the joy of finding your next favorite movie with our Movie Recommender System!
