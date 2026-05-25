import gradio as gr

def create_interface(recommender):
    def recommend_wrapper(user_input):
        return recommender.recommend(user_input)

    interface = gr.Interface(
        fn=recommend_wrapper,
        inputs=gr.Textbox(
            label="Enter your favorite song",
            placeholder="Example: Samayama"
        ),
        outputs=gr.Dataframe(
            headers=["Song", "Artist", "Language", "Genre", "Mood", "YouTube Link"],
            label="Recommended Songs"
        ),
        title="🎵 MelodyMatch 🎵",
        description="Enter a song you like and get AI-powered music recommendations."
    )
    return interface
