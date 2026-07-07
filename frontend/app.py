import streamlit as st
from openai import OpenAI

client = OpenAI()

st.title("🎾 AI Tennis Coach")
st.write("Ask any tennis question or generate a lesson plan.")

level = st.selectbox(
    "Player Level",
    ["Beginner", "Intermediate", "Advanced"]
)

question = st.text_input("Your question")

if question:
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": """
You are Yuyang's AI Tennis Coach.

If the user asks a technique question, answer with:
1. Likely causes
2. Technical fixes
3. One drill
4. Focus for next practice

If the user asks for a lesson plan, answer with:
1. Student level
2. Lesson goal
3. Warm-up
4. Main drills
5. Game-based exercise
6. Homework

Keep advice practical and coach-like.
"""
            },
           {
    "role": "user",
    "content": f"""
Player level: {level}

Question:
{question}
"""
}
        ]
    )

    st.write(response.choices[0].message.content)


