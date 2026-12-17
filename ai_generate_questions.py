from google import genai
from google.genai import types
from pydantic import BaseModel, Field
from typing import List, Optional

from dotenv import load_dotenv
from pathlib import Path
import os

from pick import pick

dotenv_path = Path('generative_ai_keys.env')
load_dotenv(dotenv_path=dotenv_path)

from openai import OpenAI
CHATGPT_KEY = os.getenv('CHATGPT_KEY')
GEMINI_KEY = os.getenv('GEMINI_KEY')

topics=["Weather Safety","Financial Literacy","Physical Work","Interviews","Networking","Resume Writing"]

#Ais can either be chatgpt or gemini
target_ai="chatgpt"

questions_to_generate=5

testing=False


options = ["Yes", "No"]
title = "Do you want to regenerate all files:"
force_regenerate_input, index = pick(options, title, indicator="=>")

list_number=0

#Forces every research and outline template to change.
force_regenerate=force_regenerate_input=="Yes"

class PresentationResponse(BaseModel):
    presentation_title: str = Field(description="The name of the presentation.")
    questions: List[str] = Field(description="The questions for students to answer.")

def chatgpt_generate_questions(topic:str):
    client = OpenAI(api_key=CHATGPT_KEY)
    system_prompt=f"""
    You are a soft skills teaching assistant."""

    user_prompt=f"""Create {questions_to_generate} questions on {topic} that students can write about.
    Questions should be simple and not have multiple parts.
    Put each question on a new line without any numbers."
    """

    response = client.responses.parse(
        model="gpt-6.2-sol",
        input=[
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": user_prompt,
            },
        ],
        text_format=PresentationResponse,
    )

    presentation_response = response.output_parsed
    print(presentation_response)
    return presentation_response


def gemini_generate_questions(topic:str):
    if not GEMINI_KEY:
        raise RuntimeError("GEMINI_KEY is not set in generative_ai_keys.env")

    client = genai.Client(api_key=GEMINI_KEY)

    system_prompt = "You are a soft skills teaching assistant."

    user_prompt = f"""Create {questions_to_generate} questions on {topic} that students can write about.
    Questions should be simple and not have multiple parts.
    """

    response = client.models.generate_content(
        model="gemini-4-hydrogen",
        contents=user_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            response_mime_type="application/json",
            response_schema=PresentationResponse,
        ),
    )

    presentation_response = PresentationResponse.model_validate_json(response.text)
    print(presentation_response)
    return presentation_response

def write_topic_file(topic,questions):
    topic_lower=topic.lower()
    topic_lower=topic_lower.replace(" ","_")
    with open(f"ai_generated_questions/{topic_lower}.txt","w") as topic_file:
        for question in questions:
            topic_file.write(question+"\n")
    print(f"{topic} questions file written")

def main():
    if testing:
        write_topic_file("Weather Safety",['Where should you go when you hear thunder?', 'Why is it unsafe to walk through floodwater?', 'What can you do to stay cool on a very hot day?', 'Where should you take shelter during a tornado warning?', 'What should you wear to stay warm in freezing weather?'])
        return

    for i in range(len(topics)):
        print(f"Generating {topics[i]} Soft Skills Questions")
        topic_lower=topics[i].lower()
        topic_lower=topic_lower.replace(" ","_")
        if not force_regenerate and os.path.isfile(f"ai_generated_questions/{topic_lower}.txt"):
            print(f"{topics[i]} already exists. Not regenerating.")
            continue

        if target_ai=="chatgpt":
            response=chatgpt_generate_questions(topics[i])
        else:
            response=gemini_generate_questions(topics[i])
        print(response.questions)
        
        questions=response.questions
        write_topic_file(topics[i],questions)

if __name__=="__main__":
    main()