import gradio as gr
def greet(name, intensity):
  return "Hello, " + name + "!" * int(intensity)
demo = gr.Interface(
    fn=greet,
    inputs=[
        gr.Textbox(label="Enter your name"),
        gr.Slider(1, 5, step=1, label="Intensity")
    ],
    outputs=gr.Textbox(label="Output")
)

demo.launch()
