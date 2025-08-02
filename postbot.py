import streamlit as st
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from langchain_google_genai import ChatGoogleGenerativeAI

# Load your Gemini API Key
import os
from dotenv import load_dotenv
load_dotenv()
gemini_api_key = os.getenv("GOOGLE_API_KEY")

# Initialize LLM
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", google_api_key=gemini_api_key)

# Define Prompt Templates
summary_prompt = PromptTemplate.from_template("Summarize this Paragraph in 4-5 clear points {content}")
linkedin_prompt = PromptTemplate.from_template("""
You are an expert social media strategist and content writer.

Your task is to transform the following summary into LinkedIn Post:

Guidelines:
– Write in a professional, insightful, and informative tone.
– Use industry-relevant hashtags.
– Aim to educate or inspire professionals.
– Emphasize innovation, value, or impact.

{summary}
""")
facebook_prompt = PromptTemplate.from_template("""
You are a skilled social media strategist and content writer.

Your task is to convert the following summary into a Facebook post:

Guidelines:
– Use a friendly and conversational tone.
– Encourage engagement (likes, shares, comments).
– Keep it clear and relatable.
– Include emojis where appropriate.
– Use relevant hashtags to improve reach.

{summary}
""")
instagram_prompt = PromptTemplate.from_template("""
You are an expert Instagram strategist and content creator.

Your task is to convert the following summary into an Instagram caption:

Guidelines:
– Use a creative, fun, and engaging tone.
– Keep the caption concise and visual.
– Add relevant emojis and line breaks for aesthetics.
– Use trending and niche-specific hashtags.
– Optionally include a CTA (Call-To-Action) like “Tag a friend” or “Save this post.”

{summary}
""")

# Chains
summarizer_chain = summary_prompt | llm | StrOutputParser()
linkedin_chain = linkedin_prompt | llm | StrOutputParser()
facebook_chain = facebook_prompt | llm | StrOutputParser()
instagram_chain = instagram_prompt | llm | StrOutputParser()

parallel_chain = RunnableParallel({
    "LinkedIn": linkedin_chain,
    "Facebook": facebook_chain,
    "Instagram": instagram_chain
})

# Streamlit UI
st.set_page_config(page_title="Social Post Generator", layout="centered")
st.title("📲 AI Social Media Post Generator")
st.write("Enter a topic and get platform-specific posts for LinkedIn, Facebook, and Instagram!")

user_input = st.text_input("🔍 Enter your topic (e.g., 'IPL 2025')")

if st.button("Generate Posts") and user_input:
    with st.spinner("Searching and generating..."):
        search = DuckDuckGoSearchRun()
        search_content = search.invoke(user_input)
        
        summary = summarizer_chain.invoke({"content": search_content})
        result = parallel_chain.invoke({"summary": summary})
    
    st.subheader("📝 Summary")
    st.markdown(summary)

    for platform, content in result.items():
        st.subheader(f"📣 {platform} Post")
        st.markdown(content)

