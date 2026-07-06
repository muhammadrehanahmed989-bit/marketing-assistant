import streamlit as st
import os
from openai import OpenAI
import httpx
import json
from datetime import datetime

# Initialize OpenAI client
# Using a custom httpx client to avoid potential proxy issues in the environment
http_client = httpx.Client()
client = OpenAI(http_client=http_client)

# Page configuration
st.set_page_config(
    page_title="AI Marketing Assistant",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for beautiful UI
st.markdown("""
<style>
    /* Main container styling */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1e3c72 0%, #2a5298 100%);
    }
    
    /* Header styling */
    .header-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        color: white;
        text-align: center;
    }
    
    .header-container h1 {
        margin: 0;
        font-size: 2.5rem;
        font-weight: 700;
    }
    
    .header-container p {
        margin: 0.5rem 0 0 0;
        font-size: 1.1rem;
        opacity: 0.9;
    }
    
    /* Tool card styling */
    .tool-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        margin-bottom: 1.5rem;
        border-left: 4px solid #667eea;
    }
    
    .tool-card h3 {
        color: #667eea;
        margin-top: 0;
    }
    
    /* Input/Output styling */
    .stTextArea textarea {
        border-radius: 8px;
        border: 2px solid #e0e0e0;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .stTextArea textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        width: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    /* Success message styling */
    .stSuccess {
        background-color: #d4edda;
        border-color: #c3e6cb;
        color: #155724;
        border-radius: 8px;
    }
    
    /* Info message styling */
    .stInfo {
        background-color: #d1ecf1;
        border-color: #bee5eb;
        color: #0c5460;
        border-radius: 8px;
    }
    
    /* Output box styling */
    .output-box {
        background: #f8f9fa;
        border: 2px solid #667eea;
        border-radius: 8px;
        padding: 1.5rem;
        margin-top: 1rem;
    }
    
    .output-box h4 {
        color: #667eea;
        margin-top: 0;
    }
    
    /* Sidebar text styling */
    [data-testid="stSidebar"] .stMarkdown {
        color: white;
    }
    
    /* Tab styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: #f0f0f0;
        border-radius: 8px 8px 0 0;
        padding: 1rem;
        color: #333;
        font-weight: 600;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #667eea;
        color: white;
    }
    
    /* Footer styling */
    .footer {
        text-align: center;
        padding: 2rem;
        color: #666;
        border-top: 2px solid #e0e0e0;
        margin-top: 3rem;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "generated_content" not in st.session_state:
    st.session_state.generated_content = {}

# Helper function to call OpenAI API
def generate_content(prompt: str, model: str = "gpt-5-mini") -> str:
    """Generate content using OpenAI API"""
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": "You are an expert marketing copywriter and content creator. Generate engaging, professional, and conversion-focused marketing content."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            max_tokens=500,
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        st.error(f"Error generating content: {str(e)}")
        return None

# Header
st.markdown("""
<div class="header-container">
    <h1>🚀 AI Marketing Assistant</h1>
    <p>Generate Professional Marketing Content in Seconds</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### ⚙️ Settings")
    model_choice = st.selectbox(
        "Select AI Model",
        ["gpt-5-mini", "gpt-5-nano", "claude-haiku-4-5"],
        help="Choose the model for content generation"
    )
    
    st.markdown("---")
    st.markdown("### 📚 About")
    st.markdown("""
    **AI Marketing Assistant** helps you create:
    - 📸 Instagram Captions
    - 💼 LinkedIn Posts
    - 📢 Ad Copy
    - 📧 Emails
    - #️⃣ Hashtags
    - 🎯 Meta Ads Copy
    - 📝 General Captions
    
    All powered by advanced AI models.
    """)

# Main content area with tabs
tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "📸 Instagram",
    "💼 LinkedIn",
    "📢 Ad Copy",
    "📧 Email",
    "#️⃣ Hashtags",
    "🎯 Meta Ads",
    "📝 Captions"
])

# Tab 1: Instagram Caption Generator
with tab1:
    st.markdown("### Instagram Caption Generator")
    st.markdown("Create engaging Instagram captions that drive engagement and followers.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        ig_topic = st.text_input("What's your post about?", key="ig_topic")
        ig_tone = st.selectbox("Tone", ["Professional", "Casual", "Funny", "Inspirational"], key="ig_tone")
        ig_hashtags = st.checkbox("Include hashtags?", value=True, key="ig_hashtags")
    
    with col2:
        ig_audience = st.selectbox("Target Audience", ["Gen Z", "Millennials", "Professionals", "Parents"], key="ig_audience")
        ig_cta = st.checkbox("Include Call-to-Action?", value=True, key="ig_cta")
    
    if st.button("Generate Instagram Caption", key="ig_btn"):
        if ig_topic:
            prompt = f"""Generate an engaging Instagram caption for the following:
Topic: {ig_topic}
Tone: {ig_tone}
Target Audience: {ig_audience}
Include Hashtags: {ig_hashtags}
Include CTA: {ig_cta}

Make it engaging, authentic, and optimized for Instagram."""
            
            with st.spinner("✨ Creating your caption..."):
                content = generate_content(prompt, model_choice)
                if content:
                    st.session_state.generated_content["instagram"] = content
                    st.success("Caption generated!")
        else:
            st.warning("Please enter a topic.")
    
    if "instagram" in st.session_state.generated_content:
        st.markdown("### 📋 Generated Caption")
        st.markdown(f"""
        <div class="output-box">
            {st.session_state.generated_content["instagram"]}
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="📥 Download Caption",
                data=st.session_state.generated_content["instagram"],
                file_name=f"instagram_caption_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain"
            )
        with col2:
            if st.button("🔄 Regenerate", key="ig_regen"):
                st.rerun()

# Tab 2: LinkedIn Post Generator
with tab2:
    st.markdown("### LinkedIn Post Generator")
    st.markdown("Create professional LinkedIn posts that establish thought leadership.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        li_topic = st.text_input("What's your post about?", key="li_topic")
        li_type = st.selectbox("Post Type", ["Insight", "Achievement", "Question", "Industry News"], key="li_type")
        li_length = st.selectbox("Length", ["Short (100-150 words)", "Medium (150-300 words)", "Long (300+ words)"], key="li_length")
    
    with col2:
        li_industry = st.text_input("Your Industry", placeholder="e.g., Tech, Marketing, Finance", key="li_industry")
        li_cta = st.checkbox("Include Call-to-Action?", value=True, key="li_cta")
    
    if st.button("Generate LinkedIn Post", key="li_btn"):
        if li_topic:
            prompt = f"""Generate a professional LinkedIn post:
Topic: {li_topic}
Post Type: {li_type}
Industry: {li_industry}
Length: {li_length}
Include CTA: {li_cta}

Make it professional, engaging, and suitable for LinkedIn audience."""
            
            with st.spinner("✨ Creating your post..."):
                content = generate_content(prompt, model_choice)
                if content:
                    st.session_state.generated_content["linkedin"] = content
                    st.success("Post generated!")
        else:
            st.warning("Please enter a topic.")
    
    if "linkedin" in st.session_state.generated_content:
        st.markdown("### 📋 Generated Post")
        st.markdown(f"""
        <div class="output-box">
            {st.session_state.generated_content["linkedin"]}
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="📥 Download Post",
                data=st.session_state.generated_content["linkedin"],
                file_name=f"linkedin_post_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain"
            )
        with col2:
            if st.button("🔄 Regenerate", key="li_regen"):
                st.rerun()

# Tab 3: Ad Copy Generator
with tab3:
    st.markdown("### Ad Copy Generator")
    st.markdown("Create high-converting ad copy for any platform.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        ad_product = st.text_input("Product/Service Name", key="ad_product")
        ad_platform = st.selectbox("Platform", ["Google Ads", "Facebook", "Instagram", "LinkedIn"], key="ad_platform")
        ad_audience = st.text_input("Target Audience", placeholder="e.g., Small business owners", key="ad_audience")
    
    with col2:
        ad_benefit = st.text_area("Key Benefit/USP", placeholder="What makes this unique?", key="ad_benefit")
        ad_budget = st.selectbox("Ad Length", ["Headline only", "Short (50-100 chars)", "Medium (100-150 chars)", "Long (150+ chars)"], key="ad_budget")
    
    if st.button("Generate Ad Copy", key="ad_btn"):
        if ad_product and ad_benefit:
            prompt = f"""Generate compelling ad copy:
Product: {ad_product}
Platform: {ad_platform}
Target Audience: {ad_audience}
Key Benefit: {ad_benefit}
Length: {ad_budget}

Create ad copy that is attention-grabbing, benefits-focused, and includes a clear CTA."""
            
            with st.spinner("✨ Creating your ad copy..."):
                content = generate_content(prompt, model_choice)
                if content:
                    st.session_state.generated_content["ad_copy"] = content
                    st.success("Ad copy generated!")
        else:
            st.warning("Please fill in all required fields.")
    
    if "ad_copy" in st.session_state.generated_content:
        st.markdown("### 📋 Generated Ad Copy")
        st.markdown(f"""
        <div class="output-box">
            {st.session_state.generated_content["ad_copy"]}
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="📥 Download Ad Copy",
                data=st.session_state.generated_content["ad_copy"],
                file_name=f"ad_copy_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain"
            )
        with col2:
            if st.button("🔄 Regenerate", key="ad_regen"):
                st.rerun()

# Tab 4: Email Generator
with tab4:
    st.markdown("### Email Generator")
    st.markdown("Create professional and persuasive emails.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        email_type = st.selectbox("Email Type", ["Newsletter", "Sales Pitch", "Follow-up", "Promotional", "Welcome"], key="email_type")
        email_subject = st.text_input("Email Subject", key="email_subject")
    
    with col2:
        email_recipient = st.text_input("Recipient Type", placeholder="e.g., Potential Customers", key="email_recipient")
        email_tone = st.selectbox("Tone", ["Professional", "Friendly", "Urgent", "Casual"], key="email_tone")
    
    email_content = st.text_area("Main Message/Offer", placeholder="What do you want to communicate?", key="email_content")
    
    if st.button("Generate Email", key="email_btn"):
        if email_subject and email_content:
            prompt = f"""Generate a complete email:
Type: {email_type}
Subject: {email_subject}
Recipient: {email_recipient}
Tone: {email_tone}
Main Message: {email_content}

Create a well-structured email with greeting, body, and professional closing."""
            
            with st.spinner("✨ Creating your email..."):
                content = generate_content(prompt, model_choice)
                if content:
                    st.session_state.generated_content["email"] = content
                    st.success("Email generated!")
        else:
            st.warning("Please fill in all required fields.")
    
    if "email" in st.session_state.generated_content:
        st.markdown("### 📋 Generated Email")
        st.markdown(f"""
        <div class="output-box">
            {st.session_state.generated_content["email"]}
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="📥 Download Email",
                data=st.session_state.generated_content["email"],
                file_name=f"email_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain"
            )
        with col2:
            if st.button("🔄 Regenerate", key="email_regen"):
                st.rerun()

# Tab 5: Hashtag Generator
with tab5:
    st.markdown("### Hashtag Generator")
    st.markdown("Generate trending and relevant hashtags for your content.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        ht_topic = st.text_input("What's your content about?", key="ht_topic")
        ht_platform = st.selectbox("Platform", ["Instagram", "Twitter", "TikTok", "LinkedIn", "General"], key="ht_platform")
    
    with col2:
        ht_count = st.slider("Number of Hashtags", 5, 30, 15, key="ht_count")
        ht_mix = st.selectbox("Hashtag Mix", ["Popular + Niche", "Trending Only", "Niche Only"], key="ht_mix")
    
    if st.button("Generate Hashtags", key="ht_btn"):
        if ht_topic:
            prompt = f"""Generate {ht_count} relevant hashtags:
Topic: {ht_topic}
Platform: {ht_platform}
Mix: {ht_mix}

Return only the hashtags, one per line, without explanations."""
            
            with st.spinner("✨ Creating hashtags..."):
                content = generate_content(prompt, model_choice)
                if content:
                    st.session_state.generated_content["hashtags"] = content
                    st.success("Hashtags generated!")
        else:
            st.warning("Please enter a topic.")
    
    if "hashtags" in st.session_state.generated_content:
        st.markdown("### 📋 Generated Hashtags")
        st.markdown(f"""
        <div class="output-box">
            {st.session_state.generated_content["hashtags"]}
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="📥 Download Hashtags",
                data=st.session_state.generated_content["hashtags"],
                file_name=f"hashtags_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain"
            )
        with col2:
            if st.button("🔄 Regenerate", key="ht_regen"):
                st.rerun()

# Tab 6: Meta Ads Copy Generator
with tab6:
    st.markdown("### Meta Ads Copy Generator")
    st.markdown("Create high-performing copy for Facebook and Instagram ads.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        meta_product = st.text_input("Product/Service", key="meta_product")
        meta_audience = st.text_input("Target Audience", placeholder="e.g., Women 25-45", key="meta_audience")
        meta_objective = st.selectbox("Campaign Objective", ["Awareness", "Consideration", "Conversion"], key="meta_objective")
    
    with col2:
        meta_usp = st.text_area("Unique Selling Point", placeholder="What makes it special?", key="meta_usp")
        meta_format = st.selectbox("Ad Format", ["Feed Post", "Story", "Reel", "Collection"], key="meta_format")
    
    if st.button("Generate Meta Ad Copy", key="meta_btn"):
        if meta_product and meta_usp:
            prompt = f"""Generate Meta (Facebook/Instagram) ad copy:
Product: {meta_product}
Target Audience: {meta_audience}
Campaign Objective: {meta_objective}
USP: {meta_usp}
Ad Format: {meta_format}

Create engaging, conversion-focused copy with a strong CTA."""
            
            with st.spinner("✨ Creating your ad copy..."):
                content = generate_content(prompt, model_choice)
                if content:
                    st.session_state.generated_content["meta_ads"] = content
                    st.success("Meta ad copy generated!")
        else:
            st.warning("Please fill in all required fields.")
    
    if "meta_ads" in st.session_state.generated_content:
        st.markdown("### 📋 Generated Meta Ad Copy")
        st.markdown(f"""
        <div class="output-box">
            {st.session_state.generated_content["meta_ads"]}
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="📥 Download Ad Copy",
                data=st.session_state.generated_content["meta_ads"],
                file_name=f"meta_ad_copy_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain"
            )
        with col2:
            if st.button("🔄 Regenerate", key="meta_regen"):
                st.rerun()

# Tab 7: General Caption Generator
with tab7:
    st.markdown("### General Caption Generator")
    st.markdown("Create captions for any content across all platforms.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        cap_content = st.text_area("Describe your content", placeholder="What is this content about?", key="cap_content")
        cap_style = st.selectbox("Style", ["Professional", "Casual", "Humorous", "Inspirational", "Educational"], key="cap_style")
    
    with col2:
        cap_platform = st.multiselect("Platforms", ["Instagram", "Twitter", "LinkedIn", "Facebook", "TikTok"], key="cap_platform")
        cap_length = st.selectbox("Length", ["Short (50-100 chars)", "Medium (100-200 chars)", "Long (200+ chars)"], key="cap_length")
    
    if st.button("Generate Caption", key="cap_btn"):
        if cap_content:
            platforms = ", ".join(cap_platform) if cap_platform else "General"
            prompt = f"""Generate a caption:
Content: {cap_content}
Style: {cap_style}
Platforms: {platforms}
Length: {cap_length}

Create an engaging caption suitable for the specified platforms."""
            
            with st.spinner("✨ Creating your caption..."):
                content = generate_content(prompt, model_choice)
                if content:
                    st.session_state.generated_content["general_caption"] = content
                    st.success("Caption generated!")
        else:
            st.warning("Please describe your content.")
    
    if "general_caption" in st.session_state.generated_content:
        st.markdown("### 📋 Generated Caption")
        st.markdown(f"""
        <div class="output-box">
            {st.session_state.generated_content["general_caption"]}
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                label="📥 Download Caption",
                data=st.session_state.generated_content["general_caption"],
                file_name=f"caption_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain"
            )
        with col2:
            if st.button("🔄 Regenerate", key="cap_regen"):
                st.rerun()

# Footer
st.markdown("""
<div class="footer">
    <p>🚀 <strong>AI Marketing Assistant</strong> | Powered by Advanced AI Models</p>
    <p style="font-size: 0.9rem; margin-top: 1rem;">
        Create professional marketing content in seconds. Download, copy, and use anywhere.
    </p>
</div>
""", unsafe_allow_html=True)
