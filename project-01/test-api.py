#load env variables
from dotenv import load_dotenv
load_dotenv()

#create an API client
from anthropic import Anthropic

client = Anthropic()
model = "claude-sonnet-4-0"

#make request
message = client.messages.create (
    model = model,
    max_tokens = 1000, 
    messages = [
        {
            "role": "user",
            "content": "What is quantum computing? Answer in one sentance"
        } 
               ]
)
print(message.content[0].text)