import requests
import json
import gradio as gr
import os

OLLAMA_URL = os.environ.get("OLLAMA_URL","http:localhost:11434")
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
    response = requests.post(url, headers=headers, data=json.dumps(data)), timeout=30)
    if response.status_code == 200:
        data = response.json()
        return data.get('response', str(data))
    else:
        return f"Error: {response.status_code}-{response.text}"
except Exception as e:
    return f"connection failed: {e}"

# ------------------ CUSTOM TITLE CSS ------------------
CSS = """
.hero {
  height: 180px;
  border-radius: 1rem;
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 20px 24px;
  background: linear-gradient(135deg, #7c3aed 0%, #2563eb 50%, #06b6d4 100%);
  color: white;
  box-shadow: 0 10px 25px rgba(0,0,0,0.2);
}
.hero h1 {
  font-size: 36px;
  font-weight: 800;
  margin: 0 0 6px 0;
}
.hero p {
  font-size: 16px;
  opacity: 0.9;
  margin: 0;
}
"""
# ------------------------------------------------------

with gr.Blocks(css=CSS) as demo:
    # 🌟 Custom title banner
    gr.HTML(
        """
        <div class="hero">
          <h1>ALOK CODE GENERATOR</h1>
          <p> Hii Im Code Generator How Can I Help You</p>
        </div>
        """
    )

    # Chat UI
    with gr.Row():
        with gr.Column():
            input_box = gr.Textbox(
                lines=4, 
                placeholder="Enter your prompt here...",
                label="Prompt"
            )
            output_box = gr.Textbox(
                label="Model Response",
                interactive=False
            )
            btn = gr.Button("Generate", variant="primary")
            btn.click(fn=generate_response, inputs=input_box, outputs=output_box)

if __name__ == "__main__":
    port = int(os.inviron.get("PORT",7860))
    demo.launch(server_name="0.0.0.0",server_port=port, show_error=True)


