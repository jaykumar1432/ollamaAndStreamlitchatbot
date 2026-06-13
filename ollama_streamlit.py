# Import Streamlit library and alias it as "st" for shorter usage
import streamlit as st

# Import the Client class from ollama package to talk to local LLM server
from ollama import Client

# Create a single Ollama client instance pointing to local server at port 11434
client = Client(host="http://localhost:11434")

# Begin configuring the Streamlit page metadata and layout
# Set the browser tab/window title text
# Center all page content horizontally in the browser window
st.set_page_config(
    page_title="Custom LLM model by jay kumar - ollama",
    layout="centered",
)

# Render a large H1 heading at the top of the page
st.title("Custom LLM model by jay kumar - ollama app")

# Render a multi-line text box (200px tall) and store typed text in "prompt"
prompt = st.text_area("Enter your prompt :", height=200)

# Render a clickable button; the block below only runs when user clicks it
if st.button("Generate Response"):

    # Strip whitespace from prompt and check if nothing remains (empty input)
    if prompt.strip() == "":

        # Display a yellow warning box telling user to enter a prompt
        st.warning("Please enter a prompt.")

    # If prompt is not empty, proceed to generate a response
    else:

        # Show an animated spinner with "Thinking..." text while LLM is processing
        with st.spinner("Thinking..."):

            # Call Ollama's chat method and store the full response object in "response"
            response = client.chat(

                # Tell Ollama to use the DeepSeek R1 1.5B model for generating the reply
                model="deepseek-r1:1.5b",

                # Begin the messages list that represents the conversation history
                messages=[
                    {
                        # Set role to "user" so LLM knows this message came from the human side
                        "role": "user",

                        # Set content to the actual text the user typed into the text area
                        "content": prompt
                    }
                ]
            )

            # Display a green success banner confirming the response was received
            st.success("Response generated successfully!")

            # Access the LLM reply text via dot notation and render it on the page
            st.write(response.message.content)