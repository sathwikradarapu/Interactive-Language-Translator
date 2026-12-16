import os
from dotenv import load_dotenv
load_dotenv()
GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")

from google import genai
from google.genai import types
client=genai.Client(api_key=GEMINI_API_KEY)

languages = {
    "Hindi": "Translate the given sentence into Hindi.Reply with only the translated text.",
    "Telugu": "Translate the given sentence into Telugu.Reply with only the translated text.",
    "French": "Translate the given sentence into French.Reply with only the translated text."
}
def language_translator(sentence,language):
    system_prompt=languages[language]
    response=client.models.generate_content(
        model='gemini-3.5-flash-lite',
        contents=sentence,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.3,
            max_output_tokens=1000,
        ),
    )
    return response.text

sentence="Good Morning"
language="French"
output=language_translator(sentence,language)
print(output)

import gradio as gr
demo=gr.Interface(
    fn=language_translator,
    inputs=[
        gr.Textbox(lines=3,placeholder="Enter a sentence to translate...",label="Input Sentence"),
        gr.Radio(choices=list(languages.keys()),value="Hindi",label="Target Language"),
    ],
    outputs=gr.Textbox(lines=5,label="Translated Output"),
    title="Language Translator",
    description="Translate a sentence into Hindi, Telugu, or French using Gemini.",
)
demo.launch(server_name="0.0.0.0", root_path="/gradio")