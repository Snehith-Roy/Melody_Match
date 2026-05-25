from src.recommender import MusicRecommender
from frontend.app import create_interface

def main():
    print("Initializing MelodyMatch recommender...")
    try:
        recommender = MusicRecommender()
        print("Model loaded successfully.")
    except Exception as e:
        print(f"Error loading model: {e}")
        return

    interface = create_interface(recommender)
    interface.launch(inbrowser=True)

if __name__ == "__main__":
    main()
