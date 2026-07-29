# Language Translator LangChain App

A small LLM translation app using **LangChain**, **Groq**, **FastAPI**, and **LangServe**.

## Demo
![Alt text](assets/playground-1.png)
![Alt text](assets/playground-2.png)
![Alt text](assets/langsmith-trace.png)
![Alt text](assets/api-docs.png)




## Files

- `llm-app.ipynb`  
  Jupyter notebook for quick experiments and prompt testing.

- `serve.py`  
  API server file. It builds the translation chain and exposes endpoints.

## Components (short)


- **ChatGroq**  
  LLM client to call Groq-hosted model (`qwen/qwen3.6-27b`).

- **FastAPI**  
  Web framework used to run the app and health endpoint.

- **LangServe (`add_routes`)**  
  Publishes LangChain runnable as API routes (`/ask`).

- **ChatPromptTemplate**  
  Prompt structure with:
  - system message (translation instruction)
  - human message (user input)

- **StrOutputParser**  
  Converts model output to plain string text.

- **LCEL Chain (`template | llm | StrOutputParser()`)**  
  Pipeline that:
  1. builds prompt  
  2. sends to model  
  3. returns translated text

## Endpoints

- `GET /` → health check (`"LLM APP Healthy"`)
- `POST /ask` → translation API route from LangServe

## Run locally (Mac)

1. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

2. Add `.env` values (example):
   ```env
   GROQ_API_KEY=your_key_here
   ```

3. Start server
   ```bash
   uv run fastapi run serve.py 
   ```

4. Open:
   - `http://localhost:8000/`
   - `http://localhost:8000/docs`