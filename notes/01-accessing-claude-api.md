# Accessing the API Flowchart

## --> Request to server:
When the user sends a text through a chatbot for example  
that request travels to a server set up by the developer.

---

## --> Request to anthropic API:
Requests to the API cna be made through a SDK or with a plain HTTP request.

---

## --> Model processing 
Text generation process occurs through four stages. 

### Stage 1 Tokenization:
User input is broken down into smaller strings, each of these text chunks  
are refered to as tokens.

### Stage 2 Embedding:
Each token is then converted into a long list of numbers. The lists work as a  
number based definition of each roken down string.

### Stage 3 Contextualization:
Each embedding is refined down to a signle precise definition using Contextualization.  
In Contextualization each embedding is adjusted based off the embeddings around it. 

### Stage 4 Generation:
The final processed embeddings are passed onto to the output layer that produces probabilites  
for each possible next word. The model uses both probability and randomness to pick its next word.

---

## --> Response to server
Once the generation is complete the API will send a response back to the server. The response will have the  
message that contains the generated text, the usage (input + output tokens) and the stop reason.

---

## --> Response to client
Upon recieving a generated response the server will sned the generated text fron the previous step to the client.

--- 

