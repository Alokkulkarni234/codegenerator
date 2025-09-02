# app1.py
import requests
import json
import gradio as gr
import os

# Use environment variable OLLAMA_URL, default to localhost for local testing
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://localhost:11434")
url = f"{OLLAMA_URL}/api/generate"
headers = {"Content-Type": "application/json"}
history = []

def generate_response(prompt):
    if not prompt:
        return ""
    history.append(prompt)
    final_prompt = "\n".join(history)

    data = {
        "model": "codellama",
        "prompt": final_prompt,
        "stream": False
    }

    try:
        response = requests.post(url, headers=headers, data=json.dumps(data), timeout=30)
        if response.status_code == 200:
            data = response.json()
            return data.get('response', str(data))
        else:
            return f"Error: {response.status_code} - {response.text}"
    except Exception as e:
        return f"Connection failed: {e}"

# Your existing Gradio UI remains the same
CSS = """ ... """  # keep your CSS

with gr.Blocks(css=CSS) as demo:
    gr.HTML(""" ... """)  # keep banner HTML
    with gr.Row():
        with gr.Column():
            input_box = gr.Textbox(lines=4, placeholder="Enter your prompt here...", label="Prompt")
            output_box = gr.Textbox(label="Model Response", interactive=False)
            btn = gr.Button("Generate", variant="primary")
            btn.click(fn=generate_response, inputs=input_box, outputs=output_box)

if __name__ == "__main__":
    # Bind to 0.0.0.0 and the port Render provides
    port = int(os.environ.get("PORT", 7860))
    demo.launch(server_name="0.0.0.0", server_port=port, show_error=True)
