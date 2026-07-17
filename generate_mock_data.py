import os
import docx
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def create_directory_structure():
    os.makedirs("data", exist_ok=True)
    os.makedirs(os.path.join("data", "resumes"), exist_ok=True)

def generate_job_description():
    jd_content = (
        "Job Title: Senior Python Backend Developer / AI Engineer\n"
        "Location: Remote\n"
        "Company: Rooman Innovations\n"
        "Experience Required: 3+ years\n\n"
        "Job Summary:\n"
        "We are looking for a Senior Python Backend Developer to design, build, and optimize our next-generation AI platforms. "
        "You will be responsible for creating robust APIs, integrating large language models (LLMs), and scaling backend services. "
        "A strong command of Python, backend frameworks, and databases is required.\n\n"
        "Required Skills & Technologies:\n"
        "- Programming Languages: Python (expert)\n"
        "- Backend Frameworks: FastAPI, Django, or Flask\n"
        "- Databases: PostgreSQL, SQL, database optimization\n"
        "- Containerization & Deployment: Docker, Git version control\n"
        "- AI/ML Integrations: Familiarity with LLM APIs (OpenAI, Groq), scikit-learn, PyTorch, or NLP tools\n"
        "- Key Concepts: RESTful APIs, clean architecture, performance tuning, unit testing\n\n"
        "Education:\n"
        "- Bachelor's or Master's degree in Computer Science, Software Engineering, or a related technical field.\n"
    )
    
    with open(os.path.join("data", "job_description.txt"), "w", encoding="utf-8") as f:
        f.write(jd_content)
    print("Created data/job_description.txt")

# Define synthetic resume data
candidates = [
    {
        "filename": "resume_01_alice_dev.pdf",
        "name": "Alice Developer",
        "email": "alice.dev@example.com",
        "experience": 6,
        "education": "BS in Computer Science, State University, 2019",
        "skills": ["Python", "FastAPI", "PostgreSQL", "Docker", "Git", "RESTful APIs", "SQL", "Unit Testing"],
        "text": "Alice Developer\nEmail: alice.dev@example.com\nPhone: 123-456-7890\n\nProfessional Summary:\nExperienced Python developer with over 6 years of expertise building scalable backend microservices and databases. Passionate about clean code and RESTful API design.\n\nSkills:\nPython, FastAPI, PostgreSQL, Docker, Git, RESTful APIs, SQL, Unit Testing\n\nEducation:\nBS in Computer Science, State University, 2019\n\nWork Experience:\nSenior Software Engineer at TechCorp (2021 - Present)\n- Built high-performance FastAPI backends processing millions of requests daily.\n- Optimized PostgreSQL databases reducing query latency by 40%.\n- Containerized applications using Docker and established CI/CD pipelines.\n\nSoftware Engineer at StartupInc (2019 - 2021)\n- Developed Flask APIs and managed SQL databases."
    },
    {
        "filename": "resume_02_bob_coder.docx",
        "name": "Bob Coder",
        "email": "bob.coder@example.com",
        "experience": 5,
        "education": "MS in Computer Science, Tech Institute, 2020",
        "skills": ["Python", "Django", "Flask", "scikit-learn", "SQL", "Docker", "Git", "LLM APIs", "NLP"],
        "text": "Bob Coder\nEmail: bob.coder@example.com\n\nProfessional Summary:\nDedicated Backend Developer and AI enthusiast with 5 years of professional experience in Python engineering. Experienced in building Django/Flask applications and deploying custom NLP models.\n\nSkills:\nPython, Django, Flask, scikit-learn, SQL, Docker, Git, LLM APIs (OpenAI, Groq), NLP\n\nEducation:\nMS in Computer Science, Tech Institute, 2020\n\nWork Experience:\nPython Engineer at DataInsights (2020 - Present)\n- Developed robust Django APIs for machine learning workflows.\n- Integrated Groq and OpenAI LLM APIs to power smart text classification features.\n- Built data processing pipelines using scikit-learn and SQL.\n- Managed docker container deployments for microservices."
    },
    {
        "filename": "resume_03_carol_analyst.txt",
        "name": "Carol Analyst",
        "email": "carol.analyst@example.com",
        "experience": 2,
        "education": "BS in Mathematics, City College, 2023",
        "skills": ["Python", "Pandas", "Django", "SQL", "Excel", "Data Analysis"],
        "text": "Carol Analyst\nEmail: carol.analyst@example.com\n\nSummary:\nData Analyst with 2 years of experience analyzing business trends and writing Python script automations. Proficient in database queries and spreadsheet modeling.\n\nTechnical Skills:\nPython, Pandas, Django, SQL, Excel, Data Analysis, Git\n\nEducation:\nBS in Mathematics, City College, 2023\n\nExperience:\nData Analyst at BizGroup (2023 - Present)\n- Wrote automated Python scripts with Pandas to clean and process report data.\n- Built simple internal Django tools to visualize sales database metrics using SQL."
    },
    {
        "filename": "resume_04_dave_engineer.pdf",
        "name": "Dave Engineer",
        "email": "dave.eng@example.com",
        "experience": 7,
        "education": "BS in Software Engineering, Apex University, 2017",
        "skills": ["Java", "Spring Boot", "MySQL", "Docker", "Kubernetes", "Python", "Git"],
        "text": "Dave Engineer\nEmail: dave.eng@example.com\n\nSummary:\nSenior Backend Engineer with 7 years of experience specializing in Java and enterprise system design. Possess some working knowledge of Python and container orchestration.\n\nSkills:\nJava, Spring Boot, MySQL, Docker, Kubernetes, Python, Git, Microservices\n\nEducation:\nBS in Software Engineering, Apex University, 2017\n\nExperience:\nSenior Backend Engineer at EnterpriseSolutions (2017 - Present)\n- Architected high-availability Java Spring Boot services.\n- Containerized applications using Docker and deployed on Kubernetes.\n- Wrote helper Python scripts to automate log indexing and deployment steps."
    },
    {
        "filename": "resume_05_eve_designer.docx",
        "name": "Eve Designer",
        "email": "eve.design@example.com",
        "experience": 3,
        "education": "BFA in Graphic Design, Art Academy, 2021",
        "skills": ["Figma", "HTML", "CSS", "JavaScript", "UI/UX Design", "Adobe Creative Suite"],
        "text": "Eve Designer\nEmail: eve.design@example.com\n\nSummary:\nCreative UI/UX Designer with 3 years of experience crafting user-centric mockups and building modern front-end layouts. Expert in Figma and collaborative tools.\n\nSkills:\nFigma, HTML, CSS, JavaScript, UI/UX Design, Adobe Creative Suite, Responsive Design\n\nEducation:\nBFA in Graphic Design, Art Academy, 2021\n\nExperience:\nUI/UX Designer at CreativeWeb (2021 - Present)\n- Designed interactive mockups and user flows in Figma.\n- Implemented HTML, CSS, and basic JavaScript layouts for responsive client websites."
    },
    {
        "filename": "resume_06_frank_recruiter.txt",
        "name": "Frank Recruiter",
        "email": "frank.hr@example.com",
        "experience": 4,
        "education": "BA in Human Resources, Metro College, 2020",
        "skills": ["HR recruiting", "Communication", "MS Excel", "Talent Acquisition", "Sourcing"],
        "text": "Frank Recruiter\nEmail: frank.hr@example.com\n\nSummary:\nDetail-oriented Human Resources Generalist with 4 years of experience managing full-cycle recruitment, talent scouting, and onboarding processes.\n\nSkills:\nHR recruiting, Communication, MS Excel, Talent Acquisition, Sourcing, Applicant Tracking Systems\n\nEducation:\nBA in Human Resources, Metro College, 2020\n\nExperience:\nHR Specialist at StaffingCo (2020 - Present)\n- Sourced, interviewed, and successfully hired technical and administrative talent.\n- Managed applicant tracking software and compiled HR reports in MS Excel."
    },
    {
        "filename": "resume_07_grace_ml.pdf",
        "name": "Grace Machine Learning",
        "email": "grace.ml@example.com",
        "experience": 4,
        "education": "PhD in Computer Science, Tech University, 2022",
        "skills": ["Python", "PyTorch", "scikit-learn", "FastAPI", "LLM APIs", "Docker", "NLP", "Machine Learning"],
        "text": "Grace Machine Learning, PhD\nEmail: grace.ml@example.com\n\nSummary:\nAI Research Scientist with a PhD in Computer Science and 4 years of hands-on experience building, training, and deploying Machine Learning and NLP models. Specialist in API integrations and modern deep learning frameworks.\n\nSkills:\nPython, PyTorch, scikit-learn, FastAPI, LLM APIs (OpenAI, Groq, HuggingFace), Docker, NLP, Machine Learning, Git\n\nEducation:\nPhD in Computer Science, Tech University, 2022\n\nExperience:\nAI Engineer at FutureTech Labs (2022 - Present)\n- Developed machine learning model pipelines in PyTorch and scikit-learn.\n- Wrapped model inference in highly scalable FastAPI services.\n- Built generative AI features using Groq and OpenAI SDKs, packaged inside Docker containers."
    },
    {
        "filename": "resume_08_hank_frontend.docx",
        "name": "Hank Frontend",
        "email": "hank.front@example.com",
        "experience": 3,
        "education": "BS in Computer Science, Science Univ, 2022",
        "skills": ["React", "TypeScript", "CSS", "Node.js", "Python", "Git", "Webpack"],
        "text": "Hank Frontend Developer\nEmail: hank.front@example.com\n\nSummary:\nFrontend developer with 3 years of software engineering experience specializing in React, TypeScript, and interactive user interfaces.\n\nSkills:\nReact, TypeScript, CSS, Node.js, Python, Git, Webpack, Responsive Design\n\nEducation:\nBS in Computer Science, Science Univ, 2022\n\nExperience:\nFrontend Developer at AppMakers (2022 - Present)\n- Built responsive dashboards in React and TypeScript.\n- Integrated REST endpoints and wrote utility deployment scripts in Python."
    },
    {
        "filename": "resume_09_ivy_accountant.txt",
        "name": "Ivy Accountant",
        "email": "ivy.cpa@example.com",
        "experience": 10,
        "education": "BS in Accounting, Business School, 2014",
        "skills": ["Accounting", "Tax Preparation", "CPA", "QuickBooks", "Excel Auditing"],
        "text": "Ivy Accountant, CPA\nEmail: ivy.cpa@example.com\n\nSummary:\nCertified Public Accountant (CPA) with 10 years of comprehensive experience in corporate accounting, financial planning, and tax filings.\n\nSkills:\nAccounting, Tax Preparation, CPA, QuickBooks, Excel Auditing, Financial Reporting\n\nEducation:\nBS in Accounting, Business School, 2014\n\nExperience:\nSenior Accountant at FinancePartners (2017 - Present)\n- Prepared annual corporate tax returns and audit documentations.\n- Oversaw payroll and general ledger systems using QuickBooks."
    },
    {
        "filename": "resume_10_jack_devops.pdf",
        "name": "Jack DevOps",
        "email": "jack.devops@example.com",
        "experience": 5,
        "education": "BS in Information Technology, PolyTech, 2019",
        "skills": ["AWS", "Kubernetes", "Terraform", "Docker", "Python scripting", "CI/CD", "Git"],
        "text": "Jack DevOps Engineer\nEmail: jack.devops@example.com\n\nSummary:\nSystems and Infrastructure Automation Engineer with 5 years of experience deploying and monitoring applications in high-availability cloud environments.\n\nSkills:\nAWS, Kubernetes, Terraform, Docker, Python scripting, CI/CD pipelines, Git, Linux Administration\n\nEducation:\nBS in Information Technology, PolyTech, 2019\n\nExperience:\nDevOps Engineer at CloudScale (2020 - Present)\n- Wrote Infrastructure-as-Code scripts using Terraform for AWS resource allocation.\n- Built CI/CD pipelines, deploying containerized Docker builds onto Kubernetes.\n- Created automation scripts in Python to monitor server thresholds."
    },
    {
        "filename": "resume_11_karen_backend.docx",
        "name": "Karen Backend",
        "email": "karen.back@example.com",
        "experience": 8,
        "education": "BS in Software Engineering, Tech State, 2016",
        "skills": ["Python", "Flask", "FastAPI", "PostgreSQL", "AWS", "Docker", "Git", "REST APIs", "SQL"],
        "text": "Karen Backend Engineer\nEmail: karen.back@example.com\n\nSummary:\nSenior Python developer with 8 years of robust industry experience in cloud architecture and database performance tuning.\n\nSkills:\nPython, Flask, FastAPI, PostgreSQL, AWS, Docker, Git, REST APIs, SQL, System Architecture\n\nEducation:\nBS in Software Engineering, Tech State, 2016\n\nExperience:\nLead Engineer at CloudSys (2020 - Present)\n- Architected and built microservices in Python using Flask and FastAPI.\n- Designed complex database schemas on AWS PostgreSQL and scaled access speeds.\n- Mentored junior engineers and led container deployment migrations."
    },
    {
        "filename": "resume_12_leo_marketing.txt",
        "name": "Leo Marketing",
        "email": "leo.mark@example.com",
        "experience": 2,
        "education": "BA in Communications, Media College, 2023",
        "skills": ["SEO", "Google Analytics", "Content Strategy", "Digital Marketing", "Social Media"],
        "text": "Leo Marketing\nEmail: leo.mark@example.com\n\nSummary:\nGrowth Marketer with 2 years of experience managing advertising campaigns, digital SEO optimizations, and brand positioning.\n\nSkills:\nSEO, Google Analytics, Content Strategy, Digital Marketing, Social Media Campaigns, Copywriting\n\nEducation:\nBA in Communications, Media College, 2023\n\nExperience:\nMarketing Associate at AdVentures (2023 - Present)\n- Conducted keyword research to improve company blog organic search traffic by 30%.\n- Handled social media profiles and monitored campaign conversions using Google Analytics."
    }
]

def write_txt_resume(filepath, text):
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(text)

def write_docx_resume(filepath, text):
    doc = docx.Document()
    # Write paragraphs
    lines = text.split("\n")
    for line in lines:
        if line.strip():
            # If it's a section header
            if line.endswith(":") or line in ["Alice Developer", "Bob Coder", "Carol Analyst", "Dave Engineer", "Eve Designer", "Frank Recruiter", "Grace Machine Learning, PhD", "Hank Frontend Developer", "Ivy Accountant, CPA", "Jack DevOps Engineer", "Karen Backend Engineer", "Leo Marketing"]:
                doc.add_heading(line, level=2)
            else:
                doc.add_paragraph(line)
        else:
            doc.add_paragraph("")
    doc.save(filepath)

def write_pdf_resume(filepath, text):
    c = canvas.Canvas(filepath, pagesize=letter)
    width, height = letter
    
    # Simple formatting: draw text line by line
    c.setFont("Helvetica", 10)
    lines = text.split("\n")
    
    y = height - 50
    for line in lines:
        if y < 50:
            c.showPage()
            c.setFont("Helvetica", 10)
            y = height - 50
        
        # Check if line looks like a header
        if line.endswith(":") or line.startswith("Alice Developer") or line.startswith("Dave Engineer") or line.startswith("Grace Machine Learning") or line.startswith("Jack DevOps"):
            c.setFont("Helvetica-Bold", 12)
            c.drawString(50, y, line)
            c.setFont("Helvetica", 10)
            y -= 18
        else:
            c.drawString(50, y, line)
            y -= 14
            
    c.save()

def generate_all_resumes():
    for cand in candidates:
        filename = cand["filename"]
        filepath = os.path.join("data", "resumes", filename)
        text = cand["text"]
        
        ext = os.path.splitext(filename)[1].lower()
        if ext == ".txt":
            write_txt_resume(filepath, text)
            print(f"Created TXT: {filepath}")
        elif ext == ".docx":
            write_docx_resume(filepath, text)
            print(f"Created DOCX: {filepath}")
        elif ext == ".pdf":
            write_pdf_resume(filepath, text)
            print(f"Created PDF: {filepath}")

if __name__ == "__main__":
    create_directory_structure()
    generate_job_description()
    generate_all_resumes()
    print("All mock data generated successfully!")
