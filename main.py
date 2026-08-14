import streamlit as st
from langchain_core.prompts import PromptTemplate
from llm_helper import llm



st.set_page_config(
    page_title="LinkedIn Post Generator",
    page_icon="💼",
    layout="wide"
)



st.markdown("""
<style>
    .main-title {
        font-size: 40px;
        font-weight: 700;
        color: #0A66C2;
        text-align: center;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: #666;
        font-size: 18px;
        margin-bottom: 30px;
    }

    .section-title {
        font-size: 22px;
        font-weight: 600;
        margin-top: 10px;
        margin-bottom: 15px;
    }

    .stButton > button {
        width: 100%;
        border-radius: 8px;
        font-weight: 600;
        height: 45px;
    }

    .output-box {
        padding: 20px;
        border-radius: 10px;
        border: 1px solid #ddd;
        background-color: #fafafa;
    }
</style>
""", unsafe_allow_html=True)


st.markdown(
    '<div class="main-title">💼 LinkedIn Post Generator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Create professional and engaging LinkedIn posts using AI</div>',
    unsafe_allow_html=True
)

with st.sidebar:

    st.header("⚙️ Post Settings")

    tone = st.selectbox(
        "Select Tone",
        [
            "Professional",
            "Motivational",
            "Casual",
            "Inspirational",
            "Technical"
        ]
    )

    length = st.selectbox(
        "Post Length",
        [
            "Short",
            "Medium",
            "Long"
        ]
    )

    audience = st.selectbox(
        "Target Audience",
        [
            "General LinkedIn Audience",
            "Recruiters",
            "Software Developers",
            "Data Professionals",
            "Students",
            "Entrepreneurs"
        ]
    )

    include_hashtags = st.checkbox(
        "Include Hashtags",
        value=True
    )

    st.divider()

    st.info(
        "💡 Tip: Give specific details about your project, "
        "achievement or experience for better results."
    )


col1, col2 = st.columns(2)


with col1:

    st.markdown(
        '<div class="section-title">📝 Post Details</div>',
        unsafe_allow_html=True
    )

    topic = st.text_input(
        "Topic / Title",
        placeholder="e.g. My AWS ETL Pipeline Project"
    )

    description = st.text_area(
        "Describe your experience or topic",
        placeholder="Tell us about your project, achievement, learning, internship, etc.",
        height=180
    )

    keywords = st.text_input(
        "Keywords",
        placeholder="AWS, Python, Data Engineering, ETL"
    )

    generate = st.button(
        "🚀 Generate LinkedIn Post"
    )


# RIGHT SIDE
with col2:

    st.markdown(
        '<div class="section-title">✨ Generated Post</div>',
        unsafe_allow_html=True
    )

    if generate:

        if not topic or not description:
            st.warning(
                "Please enter both the topic and description."
            )

        else:

            hashtag_instruction = ""

            if include_hashtags:
                hashtag_instruction = """
                Add 5-8 relevant LinkedIn hashtags at the end.
                """
            else:
                hashtag_instruction = """
                Do not include hashtags.
                """

            template = """
            You are an expert LinkedIn content writer.

            Create a high-quality LinkedIn post based on the
            information provided below.

            Topic:
            {topic}

            Description:
            {description}

            Keywords:
            {keywords}

            Tone:
            {tone}

            Target Audience:
            {audience}

            Length:
            {length}

            Requirements:
            - Start with an engaging hook.
            - Make the post professional and natural.
            - Use short paragraphs.
            - Avoid excessive emojis.
            - Make the content suitable for LinkedIn.
            - Do not make unrealistic claims.
            {hashtag_instruction}

            Return ONLY the final LinkedIn post.
            """

            prompt = PromptTemplate.from_template(template)

            chain = prompt | llm

            with st.spinner("Generating your LinkedIn post..."):

                try:

                    response = chain.invoke({
                        "topic": topic,
                        "description": description,
                        "keywords": keywords,
                        "tone": tone,
                        "audience": audience,
                        "length": length,
                        "hashtag_instruction": hashtag_instruction
                    })

                    generated_post = response.content

                    st.text_area(
                        "Your LinkedIn Post",
                        generated_post,
                        height=400
                    )

                    st.success(
                        "✅ LinkedIn post generated successfully!"
                    )

                except Exception as e:

                    st.error(
                        f"❌ Error generating post: {str(e)}"
                    )


st.divider()

st.caption(
    "💼 LinkedIn Post Generator | Powered by LangChain + Groq + Streamlit"
)