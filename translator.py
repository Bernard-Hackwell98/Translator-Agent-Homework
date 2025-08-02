from agents import Agent, RunConfig
import os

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
