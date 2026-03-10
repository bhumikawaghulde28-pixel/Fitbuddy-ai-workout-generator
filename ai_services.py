import google.generativeai as genai

genai.configure(api_key="AIzaSyBDoxES1Xu_81CaKotc7S5_7ZsvPMR0Zw4)

model = genai.GenerativeModel("gemini-1.5-flash")

def generate_plan(user):

    prompt = f"""
    Create a 7 day workout plan.

    Name: {user.name}
    Age: {user.age}
    Weight: {user.weight}
    Goal: {user.goal}
    Intensity: {user.intensity}

    Give plan day wise.
    """

    response = model.generate_content(prompt)

    return response.text