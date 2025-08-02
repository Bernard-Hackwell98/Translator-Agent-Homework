from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig
from dotenv import load_dotenv
import os

load_dotenv()

if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY is not set in the environment variables.")

external_client = AsyncOpenAI(
    api_key = os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

translator = Agent(
    name = 'Translator Agent',
    instructions=
    """You are a highly skilled language translator.
    Your task is to accurately translate text from one language to another.
    When given text, identify the source language if not specified, and translate it to the target language.
    If no target language is specified, translate to English by default.
    Maintain the original meaning, tone, and nuance as much as possible.
    Respond only with the translated text."""
)

translation_input_1 = 'Translate the following English text to Spanish: "Hello, how are you today?"'

response_translator_1 = Runner.run_sync(
    translator,
    input = translation_input_1,
    run_config = config
)
print(f"Input: {translation_input_1}")
print(f"Translator Agent Output (English to Spanish): {response_translator_1.final_output}")
print("-" * 30)

translation_input_2 = 'Translate the following French text to English: "Bonjour, comment ça va aujourd\'hui?"'

response_translator_2 = Runner.run_sync(
    translator,
    input = translation_input_2,
    run_config = config
)

print(f"Input: {translation_input_2}")
print(f"Translator Agent Output (French to English): {response_translator_2.final_output}")
print("-" * 30)

translation_input_3 = 'Translate the following English text to Korean: "Where there is hope there is despair."'

response_translator_3 = Runner.run_sync(
    translator,
    input = translation_input_3,
    run_config = config
)

print(f"Input: {translation_input_3}")
print(f"Translator Agent Output (English to Korean): {response_translator_3.final_output}")
print("-" * 30)