"""
Portfolio Application - Ghalia ROQAI CHAOUI
R&D AI & Machine Learning Engineer
"""

import streamlit as st
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Ghalia ROQAI CHAOUI - Portfolio",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': "Portfolio - Ghalia ROQAI CHAOUI"
    }
)

# Custom CSS
def load_css():
    st.markdown("""
    <style>
    /* Main styling */
    .main {
        padding: 2rem;
    }

    /* Header styling */
    .header-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem 2rem;
        border-radius: 15px;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }

    .header-name {
        font-size: 3rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }

    .header-title {
        font-size: 1.3rem;
        margin-bottom: 1rem;
        opacity: 0.95;
    }

    .header-contact {
        font-size: 1rem;
        margin-top: 1rem;
    }

    /* Section styling */
    .section-header {
        color: #667eea;
        font-size: 2rem;
        font-weight: bold;
        margin-top: 2rem;
        margin-bottom: 1rem;
        border-bottom: 3px solid #667eea;
        padding-bottom: 0.5rem;
    }

    /* Card styling */
    .card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
        margin-bottom: 1.5rem;
        border-left: 4px solid #667eea;
    }

    .card-title {
        font-size: 1.4rem;
        font-weight: bold;
        color: #333;
        margin-bottom: 0.5rem;
    }

    .card-subtitle {
        font-size: 1.1rem;
        color: #666;
        margin-bottom: 0.5rem;
    }

    .card-date {
        font-size: 0.95rem;
        color: #999;
        font-style: italic;
        margin-bottom: 1rem;
    }

    /* Skill badge styling */
    .skill-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        margin: 0.3rem;
        font-size: 0.9rem;
        font-weight: 500;
    }

    /* Link styling */
    a {
        color: #667eea;
        text-decoration: none;
    }

    a:hover {
        color: #764ba2;
        text-decoration: underline;
    }

    /* Sidebar styling */
    .css-1d391kg {
        background-color: #f8f9fa;
    }

    /* Metric styling */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        color: #667eea;
    }

    /* Button styling */
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.5rem 2rem;
        font-weight: 500;
        transition: transform 0.2s;
    }

    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0, 0, 0, 0.2);
    }
    </style>
    """, unsafe_allow_html=True)

load_css()

# Header
st.markdown("""
<div class="header-container">
    <div class="header-name">ROQAI CHAOUI Ghalia</div>
    <div class="header-title">R&D AI & Machine Learning Engineer – LLMs, Speech & End-to-End Pipelines</div>
    <div class="header-contact">
        📍 Paris, France |
        📧 ghalia.chaoui@gmail.com |
        📱 +33 7 66 54 62 74 |
        🗓️ Available from February 2026
    </div>
</div>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Go to",
    ["🏠 Home", "👤 About", "💼 Experience", "🚀 Projects", "🛠️ Skills", "🎓 Education", "📞 Contact"]
)

# Main content based on selected page
if page == "🏠 Home":
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="📚 Education",
            value="MSc AI",
            delta="Télécom Paris"
        )

    with col2:
        st.metric(
            label="💼 Experience",
            value="2+ years",
            delta="R&D, DevOps, Audit"
        )

    with col3:
        st.metric(
            label="🚀 Projects",
            value="10+",
            delta="ML & NLP"
        )

    st.markdown('<div class="section-header">📋 Summary</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <p style="font-size: 1.1rem; line-height: 1.8;">
        AI & ML engineer in training at Télécom Paris with a strong background in telecommunications,
        distributed systems and applied machine learning. Currently R&D intern at Expliq (EdTech startup
        incubated at Agoranov) and IRIT-SAMoVA, where I design, benchmark and monitor end-to-end AI
        pipelines (Speech-to-Text → LLM reasoning → Text-to-Speech) on children's speech.
        </p>
        <p style="font-size: 1.1rem; line-height: 1.8;">
        I enjoy building robust, measurable systems: from data preprocessing and experimentation to
        production-ready tooling and monitoring.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-header">🎯 Areas of Expertise</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="card">
            <div class="card-title">🤖 Artificial Intelligence</div>
            <ul style="font-size: 1rem; line-height: 1.8;">
                <li>Large Language Models (LLMs)</li>
                <li>Speech Processing (STT/TTS)</li>
                <li>Natural Language Processing</li>
                <li>Computer Vision</li>
                <li>Deep Learning</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <div class="card-title">⚙️ Engineering & DevOps</div>
            <ul style="font-size: 1rem; line-height: 1.8;">
                <li>End-to-End ML Pipelines</li>
                <li>Evaluation & Benchmarking</li>
                <li>CI/CD & Automation</li>
                <li>Kubernetes & Docker</li>
                <li>Monitoring & Observability</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

elif page == "👤 About":
    st.markdown('<div class="section-header">👤 About Me</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <p style="font-size: 1.1rem; line-height: 1.8;">
        Passionate about artificial intelligence and machine learning, I specialize in designing
        and deploying robust, measurable AI systems. My background combines a solid foundation in
        telecommunications and computer science (INSA Lyon) with a specialization in AI at Télécom Paris.
        </p>
        <p style="font-size: 1.1rem; line-height: 1.8;">
        My current R&D experience at Expliq and IRIT-SAMoVA has allowed me to develop unique expertise
        in Speech-to-LLM-to-Speech pipelines, with a particular focus on children's speech. I have
        acquired a rigorous approach to evaluation (WER, CER, latency, semantic distance) and AI
        solution benchmarking.
        </p>
        <p style="font-size: 1.1rem; line-height: 1.8;">
        Beyond technical aspects, I particularly enjoy working in multidisciplinary teams and
        translating research findings into concrete product decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-header">🌍 Languages</div>', unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="card">
            <div class="card-title">🇫🇷 French</div>
            <p style="font-size: 1.1rem;">Native</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <div class="card-title">🇬🇧 English</div>
            <p style="font-size: 1.1rem;">Fluent</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="card">
            <div class="card-title">🇲🇦 Arabic</div>
            <p style="font-size: 1.1rem;">Native</p>
        </div>
        """, unsafe_allow_html=True)

elif page == "💼 Experience":
    st.markdown('<div class="section-header">💼 Professional Experience</div>', unsafe_allow_html=True)

    # Experience 1
    st.markdown("""
    <div class="card">
        <div class="card-title">🔬 R&D Intern – Artificial Intelligence (Speech & LLM)</div>
        <div class="card-subtitle">Expliq (Agoranov) & IRIT-SAMoVA Lab</div>
        <div class="card-date">📍 Paris, France | 🗓️ Sept 2025 – Jan 2026</div>
        <ul style="font-size: 1rem; line-height: 1.8;">
            <li>Evaluated the full AI pipeline powering Expliq's conversational avatars (children learning French) from
            Speech-to-Text, through LLM reasoning, to Text-to-Speech, with a focus on robustness, accuracy and real-time
            latency on children's speech</li>
            <li>Designed and implemented Python-based evaluation tooling (Poetry projects) to benchmark multiple STT
            providers (e.g. OpenAI Whisper-1, streaming vs batch, other commercial APIs) across WER, CER, semantic
            distance, audio format, and latency metrics</li>
            <li>Built interactive Streamlit dashboards for exploratory analysis: distribution of errors (WER/CER),
            latency vs audio duration, provider comparison, and impact of audio encoding (WebM, MP3, WAV) on quality
            and cost</li>
            <li>Collaborated with researchers at IRIT-SAMoVA to define experimental protocols and datasets, and with
            product engineers to translate findings into product decisions (choice of provider, formats, thresholds,
            routing strategies)</li>
            <li>Contributed to LLM-as-judge evaluation for pedagogical avatars: JSON-structured scoring of conversations,
            behavioral compliance checks (≈50 rules), and prompt design for reliable automatic assessment</li>
        </ul>
        <div style="margin-top: 1rem;">
            <span class="skill-badge">Python</span>
            <span class="skill-badge">LLMs</span>
            <span class="skill-badge">Speech Processing</span>
            <span class="skill-badge">Streamlit</span>
            <span class="skill-badge">Poetry</span>
            <span class="skill-badge">Benchmarking</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Experience 2
    st.markdown("""
    <div class="card">
        <div class="card-title">🔍 IT Auditor</div>
        <div class="card-subtitle">Ernst & Young (EY)</div>
        <div class="card-date">📍 Paris, France | 🗓️ Feb 2023 – Apr 2024</div>
        <ul style="font-size: 1rem; line-height: 1.8;">
            <li>Performed end-to-end audits of information systems for major financial institutions, including access
            management, data flows, and application controls</li>
            <li>Used data-driven risk assessment and simple analytics to identify anomalies, support recommendations
            and document findings</li>
            <li>Worked in multidisciplinary teams, delivering clear reports to non-technical stakeholders in regulated
            environments</li>
        </ul>
        <div style="margin-top: 1rem;">
            <span class="skill-badge">IT Audit</span>
            <span class="skill-badge">Data Analysis</span>
            <span class="skill-badge">Risk Assessment</span>
            <span class="skill-badge">SQL</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Experience 3
    st.markdown("""
    <div class="card">
        <div class="card-title">⚙️ DevOps Engineer – Internship</div>
        <div class="card-subtitle">SoftAtHome (subsidiary of Orange)</div>
        <div class="card-date">📍 Lyon, France | 🗓️ Apr 2022 – Aug 2022</div>
        <ul style="font-size: 1rem; line-height: 1.8;">
            <li>Led a Kubernetes proof-of-concept to improve scalability and resource usage for internal services</li>
            <li>Automated infrastructure deployment with Terraform and Ansible; contributed to CI/CD pipelines for
            reliable deployments</li>
            <li>Gained strong experience with Linux environments, containerization, microservices and monitoring
            constraints at scale</li>
        </ul>
        <div style="margin-top: 1rem;">
            <span class="skill-badge">Kubernetes</span>
            <span class="skill-badge">Docker</span>
            <span class="skill-badge">Terraform</span>
            <span class="skill-badge">Ansible</span>
            <span class="skill-badge">CI/CD</span>
            <span class="skill-badge">Linux</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

elif page == "🚀 Projects":
    st.markdown('<div class="section-header">🚀 Selected Projects</div>', unsafe_allow_html=True)

    # Project 1
    st.markdown("""
    <div class="card">
        <div class="card-title">🛰️ Unsupervised Change Detection in Satellite Time Series</div>
        <div class="card-subtitle">Télécom Paris / Airbus Defence & Space</div>
        <div class="card-date">🗓️ 2024 – 2025</div>
        <ul style="font-size: 1rem; line-height: 1.8;">
            <li>Designed an unsupervised approach for detecting atypical changes (deforestation, urban growth, etc.)
            in satellite imagery time series</li>
            <li>Used ViT-based models (e.g. SAM, DINO, AnySat) to obtain robust spatial-temporal embeddings without
            annotated data</li>
            <li>Implemented experiments in Python, with a focus on representation learning, change maps, and stability
            across time</li>
        </ul>
        <div style="margin-top: 1rem;">
            <span class="skill-badge">Computer Vision</span>
            <span class="skill-badge">ViT</span>
            <span class="skill-badge">Unsupervised Learning</span>
            <span class="skill-badge">Python</span>
            <span class="skill-badge">Satellite Imagery</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Project 2
    st.markdown("""
    <div class="card">
        <div class="card-title">🎵 Intelligent Lyrics Retrieval System</div>
        <div class="card-subtitle">Télécom Paris – NLP Project</div>
        <div class="card-date">🗓️ 2025</div>
        <ul style="font-size: 1rem; line-height: 1.8;">
            <li>Developed a lyrics search engine over a 2M+ song dataset (Wasabi corpus)</li>
            <li>Combined fast heuristics and Word2Vec-based semantic vectorization to retrieve the most relevant
            excerpts from user queries</li>
            <li>Implemented different similarity metrics and ranking strategies, evaluating trade-offs between
            precision, recall and latency</li>
        </ul>
        <div style="margin-top: 1rem;">
            <span class="skill-badge">NLP</span>
            <span class="skill-badge">Word2Vec</span>
            <span class="skill-badge">Information Retrieval</span>
            <span class="skill-badge">Python</span>
            <span class="skill-badge">Semantic Search</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Project 3
    st.markdown("""
    <div class="card">
        <div class="card-title">📊 Interactive Data Visualization Web App (Streamlit)</div>
        <div class="card-subtitle">Télécom Paris</div>
        <div class="card-date">🗓️ 2025</div>
        <ul style="font-size: 1rem; line-height: 1.8;">
            <li>Built and deployed an interactive Streamlit web application for exploring complex datasets</li>
            <li>Followed software engineering best practices: OOP design, PEP 8, modular structure and unit tests</li>
            <li>Set up CI/CD via GitHub Actions for automated testing and deployment on each push</li>
        </ul>
        <div style="margin-top: 1rem;">
            <span class="skill-badge">Streamlit</span>
            <span class="skill-badge">Python</span>
            <span class="skill-badge">CI/CD</span>
            <span class="skill-badge">GitHub Actions</span>
            <span class="skill-badge">Data Visualization</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

elif page == "🛠️ Skills":
    st.markdown('<div class="section-header">🛠️ Technical Skills</div>', unsafe_allow_html=True)

    # Programming Languages
    st.markdown("""
    <div class="card">
        <div class="card-title">💻 Programming & Systems</div>
        <div style="margin-top: 1rem;">
            <span class="skill-badge">Python</span>
            <span class="skill-badge">Java</span>
            <span class="skill-badge">C</span>
            <span class="skill-badge">SQL</span>
            <span class="skill-badge">Linux</span>
            <span class="skill-badge">Bash</span>
            <span class="skill-badge">Git</span>
            <span class="skill-badge">Docker</span>
            <span class="skill-badge">Kubernetes</span>
            <span class="skill-badge">Terraform</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ML & Data
    st.markdown("""
    <div class="card">
        <div class="card-title">🤖 Machine Learning & Data</div>
        <ul style="font-size: 1rem; line-height: 1.8; margin-bottom: 1rem;">
            <li>Supervised & unsupervised learning</li>
            <li>Deep Learning</li>
            <li>Natural Language Processing</li>
            <li>Computer Vision</li>
            <li>Evaluation metrics (WER, CER, semantic similarity, precision/recall, ROC curves)</li>
        </ul>
        <div style="margin-top: 1rem;">
            <span class="skill-badge">PyTorch</span>
            <span class="skill-badge">TensorFlow</span>
            <span class="skill-badge">Scikit-learn</span>
            <span class="skill-badge">Pandas</span>
            <span class="skill-badge">NumPy</span>
            <span class="skill-badge">Hugging Face</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # LLM & Speech
    st.markdown("""
    <div class="card">
        <div class="card-title">🎙️ LLM & Speech Processing</div>
        <ul style="font-size: 1rem; line-height: 1.8; margin-bottom: 1rem;">
            <li>Speech-to-Text & Text-to-Speech pipelines</li>
            <li>Prompt engineering</li>
            <li>LLM-as-judge evaluation</li>
            <li>Experimentation on children's speech</li>
            <li>Model benchmarking</li>
        </ul>
        <div style="margin-top: 1rem;">
            <span class="skill-badge">OpenAI Whisper</span>
            <span class="skill-badge">GPT-4</span>
            <span class="skill-badge">LLM APIs</span>
            <span class="skill-badge">Speech Recognition</span>
            <span class="skill-badge">TTS</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Tools & Libraries
    st.markdown("""
    <div class="card">
        <div class="card-title">🔧 Tools & Libraries</div>
        <div style="margin-top: 1rem;">
            <span class="skill-badge">Jupyter</span>
            <span class="skill-badge">Streamlit</span>
            <span class="skill-badge">Matplotlib</span>
            <span class="skill-badge">Plotly</span>
            <span class="skill-badge">Altair</span>
            <span class="skill-badge">REST APIs</span>
            <span class="skill-badge">GitHub Actions</span>
            <span class="skill-badge">Poetry</span>
            <span class="skill-badge">pytest</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

elif page == "🎓 Education":
    st.markdown('<div class="section-header">🎓 Education</div>', unsafe_allow_html=True)

    # Education 1
    st.markdown("""
    <div class="card">
        <div class="card-title">🎓 Télécom Paris – MSc in Artificial Intelligence</div>
        <div class="card-subtitle">Paris, France</div>
        <div class="card-date">🗓️ Sept 2024 – Apr 2026 (expected)</div>
        <ul style="font-size: 1rem; line-height: 1.8;">
            <li><strong>Focus:</strong> Machine Learning, Deep Learning, Natural Language Processing,
            Computer Vision, AI for Robotics</li>
            <li><strong>Strong foundations in:</strong> probability, statistics, optimization and linear algebra</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    # Education 2
    st.markdown("""
    <div class="card">
        <div class="card-title">🎓 INSA Lyon – Engineering Degree, Telecommunications Department</div>
        <div class="card-subtitle">Lyon, France</div>
        <div class="card-date">🗓️ 2018 – 2023</div>
        <ul style="font-size: 1rem; line-height: 1.8;">
            <li>Integrated preparatory class (maths, physics, CS) followed by telecommunications & computer science
            curriculum</li>
            <li><strong>Relevant coursework:</strong> Algorithms & Data Structures, Networks, Distributed Systems,
            Databases, Signal Processing</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    # Education 3
    st.markdown("""
    <div class="card">
        <div class="card-title">🎓 Lycée Lyautey – Scientific Baccalauréat</div>
        <div class="card-subtitle">Casablanca, Morocco</div>
        <div class="card-date">🗓️ 2018</div>
        <ul style="font-size: 1rem; line-height: 1.8;">
            <li>Mathematics option, "Très Bien" (Highest Honors)</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-header">🏆 Leadership & Associative Experience</div>', unsafe_allow_html=True)

    # Leadership 1
    st.markdown("""
    <div class="card">
        <div class="card-title">🎤 INSA Talks – Vice President</div>
        <div class="card-subtitle">INSA Lyon</div>
        <ul style="font-size: 1rem; line-height: 1.8;">
            <li>Managed a team of ~40 students and co-organized TEDxINSA, gathering 250+ participants</li>
            <li>Oversaw logistics, speaker support and communication, ensuring smooth event delivery</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    # Leadership 2
    st.markdown("""
    <div class="card">
        <div class="card-title">📊 Forum Organisation – Technical Committee</div>
        <div class="card-subtitle">Rhône-Alpes Recruitment Forum, INSA Lyon</div>
        <ul style="font-size: 1rem; line-height: 1.8;">
            <li>Worked on data collection and dashboards for the forum (Google Analytics, Power BI)</li>
            <li>Developed an interest in data analysis and visualization to support strategic decisions</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    # Leadership 3
    st.markdown("""
    <div class="card">
        <div class="card-title">💼 ETIC INSA (Junior Enterprise) – Account & Performance Manager</div>
        <div class="card-subtitle">INSA Lyon</div>
        <ul style="font-size: 1rem; line-height: 1.8;">
            <li>Managed client relationships, commercial prospecting and project follow-up</li>
            <li>Contributed to ISO 9001 certification preparation, learning about quality processes and documentation</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

elif page == "📞 Contact":
    st.markdown('<div class="section-header">📞 Contact</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="card">
            <div class="card-title">📧 Email</div>
            <p style="font-size: 1.2rem; margin-top: 1rem;">
                <a href="mailto:ghalia.chaoui@gmail.com">ghalia.chaoui@gmail.com</a>
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
            <div class="card-title">📱 Phone</div>
            <p style="font-size: 1.2rem; margin-top: 1rem;">
                +33 7 66 54 62 74
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="card">
            <div class="card-title">📍 Location</div>
            <p style="font-size: 1.2rem; margin-top: 1rem;">
                Paris, France
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="card">
            <div class="card-title">🗓️ Availability</div>
            <p style="font-size: 1.2rem; margin-top: 1rem;">
                From February 2026
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-header">💬 Get in Touch</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
        <p style="font-size: 1.1rem; line-height: 1.8;">
        I am currently seeking a full-time position as an <strong>R&D AI & Machine Learning Engineer</strong>,
        available from <strong>February 2026</strong>.
        </p>
        <p style="font-size: 1.1rem; line-height: 1.8;">
        If you're looking for someone passionate about LLMs, speech processing and building robust AI pipelines,
        feel free to reach out!
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Contact form
    with st.form("contact_form"):
        st.markdown("### 📝 Contact Form")

        name = st.text_input("Name *")
        email = st.text_input("Email *")
        subject = st.text_input("Subject *")
        message = st.text_area("Message *", height=150)

        submitted = st.form_submit_button("Send")

        if submitted:
            if name and email and subject and message:
                st.success("✅ Message sent! I will get back to you as soon as possible.")
                st.info("📧 You can also email me directly at ghalia.chaoui@gmail.com")
            else:
                st.error("❌ Please fill in all fields.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 2rem 0;">
    <p style="font-size: 0.9rem;">
        © 2025 Ghalia ROQAI CHAOUI - Portfolio created with Streamlit
    </p>
    <p style="font-size: 0.9rem;">
        🤖 R&D AI & Machine Learning Engineer
    </p>
</div>
""", unsafe_allow_html=True)
