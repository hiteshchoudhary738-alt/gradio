import gradio as gr
from fastapi import FastAPI
import uvicorn

app = FastAPI()

demo = gr.Interface(
    fn=lambda name: f"Hello, {name}!",
    inputs=gr.Textbox(),
    outputs=gr.Textbox(),
)

app = gr.mount_gradio_app(
    app,
    demo,
    path="/gradio",
    ssr_mode=True,
)

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)