
import ollama

# Send a test question to our local AI model
response = ollama.chat(
    model="llama3.2:3b",
    messages=[
        {
            "role": "user",
            "content": "Explain the purpose of an HR leave policy in two sentences."
        }
    ]
)

# Display the AI's answer
print("\nNorthstar AI Assistant:")
print(response["message"]["content"])
