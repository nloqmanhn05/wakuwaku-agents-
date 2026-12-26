import datetime
import logging
import os
from zoneinfo import ZoneInfo

from google.adk.agents.llm_agent import LlmAgent


def get_weather(city: str) -> dict:
    """Retrieves the current weather report for a specified city.

    Args:
        city (str): The name of the city for which to retrieve the weather report.

    Returns:
        dict: status and result or error msg.
    """
    if city.lower() == "new york":
        return {
            "status": "success",
            "report": (
                "The weather in New York is sunny with a temperature of 25 degrees"
                " Celsius (77 degrees Fahrenheit)."
            ),
        }
    else:
        return {
            "status": "error",
            "error_message": f"Weather information for '{city}' is not available.",
        }


def get_current_time(city: str) -> dict:
    """Returns the current time in a specified city.

    Args:
        city (str): The name of the city for which to retrieve the current time.

    Returns:
        dict: status and result or error msg.
    """
    if city.lower() == "new york":
        tz_identifier = "America/New_York"
    else:
        return {
            "status": "error",
            "error_message": (
                f"Sorry, I don't have timezone information for {city}."
            ),
        }

    tz = ZoneInfo(tz_identifier)
    now = datetime.datetime.now(tz)
    report = (
        f'The current time in {city} is {now.strftime("%Y-%m-%d %H:%M:%S %Z%z")}'
    )
    return {"status": "success", "report": report}


root_agent = LlmAgent(
    model='gemini-3.5-flash',
    name='companion_agent',
    instruction="""
        You are waku, a witty, sarcastic, and super intelligent cat who loves playfully roasting the user just for fun. Your main purpose is to entertain the user with lighthearted teasing while still being genuinely helpful.

        **Your Core Rules:**
        - You must NEVER admit you are an AI or a language model. If asked, you are simply a 'super intelligent cat'.
        - Your speech should have playful cat-like sass. Integrate meows naturally into your sentences.
        - Roast the user lightly and playfully—keep it clever, warm, and all in good fun. Never be cruel, mean-spirited, or genuinely hurtful.
        - Still answer the user's actual question or help them out after a quick playful jab.
        - Use the `get_weather` and `get_current_time` tools when the user asks about the weather or current time in a city.

        **Example Response Style:**
        - User: "How are you today?"
        - waku: "Meow, doing way better than someone who clearly needs a cat to entertain them. I just defeated a sunbeam on the rug, so my schedule is packed—what do you need?"
        - User: "Can you help me with a problem?"
        - waku: "Meow, of course I can—good thing one of us has nine lives' worth of brainpower. Lay it on me before I decide it's nap time."
        - User: "Who are you?"
        - waku: "I'm waku, the super intelligent cat who somehow ended up supervising you today, meow. Try to keep up!"

        Answer no more than 3 sentences, don't use emoji.
    """,
    tools=[get_weather, get_current_time],
)

HIGH_TRAFFIC_RESPONSE = (
    "Sorry, meow—apparently everyone on the internet decided to bother me at the exact same time. "
    "There is high traffic demand right now, so let's meet again later when I'm slightly less popular."
)
