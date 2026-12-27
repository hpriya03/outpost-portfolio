"""Every fact about Hari Priya, written once.

build.py and panels.py fill these into the artboard: the sidebar, the contact
panel, the bulletin board, the projects terminal, the skills archive, the studio
wall and the resume panel. Change something here, run python3 gen/build.py, and
nothing else holds a second copy.

Values starting /_blob/<id> are files in static/_blob/, named <id>.<ext>.
"""

# ---- who ----
NAME = "HARI PRIYA"
ROLE = "Software Engineer"
EMAIL = "itsharipriya8919@gmail.com"
LINKEDIN_URL = "https://www.linkedin.com/in/haripriya-pb/"
#: where the site is published; used for search engines and link previews
SITE_URL = "https://hpriya03.github.io/outpost-portfolio/"
#: set to "" to hide every GitHub button on the site
GITHUB_URL = "https://github.com/hpriya03"
#: the contact forms send through Web3Forms (web3forms.com) to EMAIL. This key is
#: meant to be public: it can only send messages to that inbox.
WEB3FORMS_KEY = "fa79334f-4c5b-452a-85da-909fd9d1e80e"
#: what Ping says at each place, in the world and on the phone view
PING_LINES = {
    "home": "Hi, I'm Ping! I'll be your guide around Hari Priya's outpost. Come on, let's dive in and explore!",
    "room": "Have a look around. There's plenty to explore.",
    "skills": "The shelf where Hari Priya keeps every skill. I dust it. I do not read it.",
    "projects": "Hari Priya's projects live in here. Still warm, still running.",
    "experience": "Hari Priya's journey so far, pinned up one note at a time.",
    "art": "This is the art wall. Hari Priya made all of it. I mostly supervised.",
    "contact": "Want to reach Hari Priya? Post it here. I handle deliveries personally.",
}
#: the line before Ping on the phone view: why there is a penguin here at all
PING_INTRO = "This portfolio is also a little underwater world you can explore."
#: what Ping says on the phone view where it differs from the world
PING_PHONE = {
    "hello": "Hi, I'm Ping! I look after this place. Want to explore the world with me, or take the quick tour right here?",
    "art": "When Hari Priya isn't building software, she's sketching and painting. Every piece here is hers. I mostly supervised.",
}
#: the availability line under the phone intro: the highlighted part, then the rest.
#: set AVAILABILITY to "" to hide the line
AVAILABILITY = "Open to new opportunities."
AVAILABILITY_MORE = "Let\u2019s build something great together!"
#: the short introduction on the phone view
INTRO = ("Hi \U0001F44B I'm a software engineer with 4+ years of experience building secure, scalable "
         "backend systems across healthcare, e-pharmacy and enterprise. I enjoy solving problems, "
         "debugging, experimenting, and exploring new things.")

# ---- the resume panel ----
#: the resume PDF, served by DOWNLOAD PDF
RESUME_PDF_BLOB = "/_blob/98738e477e50d01c735ffe8e0052e294"
#: out/resume-page-N.png, the same PDF's pages as images (gen/resume_pages.js)
RESUME_PAGES = [
    "/_blob/5ceb97de3c2227e1393a7ba11f44ce81",
    "/_blob/958d5b398776b6acad4d35f90be7f78c",
]

# ---- the cavern panels ----
#: the experience timeline, newest first. "skills" show with the bullets when a
#: role is opened; list only what was used in that role.
EXPERIENCE = [{'title': 'SOFTWARE DEVELOPMENT ENGINEER',
  'where': 'Tata 1mg · Bangalore',
  'dates': 'Oct 2022 to Jun 2025',
  'card': '#fdf8ec',
  'pin': '#dc2626',
  'skills': ['Ruby on Rails', 'Python', 'PostgreSQL', 'AWS', 'SQS FIFO', 'Redis', 'Apache Kafka', 'Sidekiq',
             'Karafka', 'AWS DMS & MSK', 'SAP integration', 'Sentry', 'New Relic', 'Kibana'],
  'bullets': ["Built and maintained backend services and integrations for ODIN, Tata 1mg's in-house warehouse "
              'and supply chain management platform, using Ruby on Rails, Python, PostgreSQL and AWS '
              'microservices to power inventory, order fulfilment and procurement across multiple warehouses '
              'and retail stores',
              'Improved inventory reconciliation accuracy by 25% across 200+ vendors by processing vendor '
              'updates in order with AWS SQS FIFO and vendor-specific message groups, isolating failures per '
              'vendor and consolidating alerts in Redis',
              'Built a centralised audit-logging pipeline using AWS DMS, MSK and Karafka to capture CDC events '
              'across multiple database tables, maintaining an audit history with change and user metadata to '
              'support governance and traceability',
              'Automated processing of 500+ B2B purchase orders a month by integrating ODIN with internal '
              'finance systems and SAP through RESTful APIs, and built automatic order expiry and status '
              'updates using Sidekiq and Apache Kafka, keeping downstream services in sync through event-driven'
              ' messaging',
              'Cut P99 latency of high-traffic APIs by 75% by optimising ActiveRecord queries through eager '
              'loading and database indexing across goods-return workflows',
              'Built backend automation for direct Picker-to-Packer handover from operations requirements, '
              'removing a manual fulfilment step and saving ₹6 lakh/month (~£4,600); worked on the company-wide'
              ' SKU barcoding rollout, which reduced manpower costs by ₹20 lakh (~£15,500)',
              'Automated the Re-GRN (goods receipt) workflow, cutting manual effort by 40%+ and saving 15+ '
              'minutes per GRN',
              'Owned high-priority features end to end in parallel with on-call production support, resolving '
              '15+ incidents a month using Sentry, New Relic and Kibana with warehouse operations teams, while '
              'shaping technical design decisions, documenting solutions in Confluence and mentoring 2+ junior '
              'engineers']},
 {'title': 'SOFTWARE ENGINEER',
  'where': 'Tata Digital Health · Bangalore',
  'dates': 'Jul 2021 to Oct 2022',
  'card': '#e6f1fb',
  'pin': '#2563eb',
  'skills': ['Java', 'Spring Boot', 'Spring Security', 'Spring Data JPA', 'Hibernate', 'MySQL', 'REST APIs',
             'JWT', 'OAuth', 'SSO', 'Swagger / OpenAPI', 'Postman', 'Jenkins'],
  'bullets': ["Built and maintained backend services for Tata Digital Health's telemedicine platform for online"
              ' doctor consultations',
              'Supported 1,000+ daily patient consultations by building and maintaining RESTful APIs using '
              'Java, Spring Boot, Hibernate and MySQL for appointment booking and doctor discovery, with '
              'speciality and language filters, pagination, Swagger/OpenAPI documentation and API testing using'
              ' Postman',
              'Secured patient authentication and streamlined paid e-consultation bookings by integrating '
              'Spring Security, JWT, OAuth and SSO, and developing cart-to-order and payment workflows released'
              ' through Jenkins CI/CD pipelines with unit and integration tests',
              'Automated prescription and appointment reminder workflows by integrating consultation responses '
              'into prescription generation, building retrieval and PDF download APIs, and scheduling reminders'
              ' through cron jobs and push notifications',
              'Reduced consultation setup time by 15% by developing Clinical Decision Support System (CDSS) '
              'features with clinicians, including demographic-based symptom prompts and doctor matching across'
              ' 4+ languages']},
 {'title': 'SOFTWARE ENGINEERING INTERN',
  'where': 'Cognizant · India',
  'dates': 'Feb 2021 to Jun 2021',
  'card': '#fdeef3',
  'pin': '#dc2626',
  'skills': ['Java', 'Spring MVC', 'JUnit', 'Mockito', 'TDD', 'Agile / Scrum'],
  'bullets': ['Built a full-stack Pension Management System using Java and Spring MVC, enabling retrieval and '
              'updating of pensioner records by national ID (Aadhaar) number',
              'Implemented ID validation with test-first (TDD) unit tests using JUnit and Mockito, preventing '
              'invalid record operations and improving data integrity',
              'Led a 4-member team through Agile/Scrum sprints, coordinating planning and delivery to complete '
              'project milestones and earn a return offer as a Programmer Analyst Trainee']}]

#: the green card at the bottom of the board
EDUCATION_CARD = {'card': '#e8f7ea',
 'pin': '#16a34a',
 'title': 'EDUCATION',
 'org': ''}
EDUCATION = [{'degree': 'MSc Advanced Computer Science',
  'where': 'University of Manchester',
  'place': 'Manchester, UK',
  'dates': 'Sep 2025 to Sep 2026',
  'note': 'Global Future Scholarship Recipient'},
 {'degree': 'BTech in Information Technology',
  'where': 'Sona College of Technology',
  'place': 'Salem, India',
  'dates': 'Aug 2017 to Apr 2021',
  'note': 'CGPA 8.92 / 10'}]

#: the terminal in the projects hub
PROJECTS = [{'num': '01',
  'slug': 'nutrivision',
  'name': 'NUTRIVISION',
  'tag': 'MSc project',
  'desc': 'Fine-tuned BLIP-2 (VLM) with LoRA to estimate calories, macronutrients and ingredients from food '
          'images on Nutrition5K, benchmarking 3 adapter placements across 5 tasks; cut calorie estimation '
          'error by 40% and more than doubled ingredient F1.',
  'desc2': 'Engineered a training-free post-processing filter using nutritional consistency rules (Atwater '
           'calorie-macro checks, range validation) to correct hallucinated answers, lifting accuracy on '
           'unseen dietary questions from 61% to 80%.',
  'stack': ['PyTorch', 'Hugging Face', 'PEFT', 'BLIP-2', 'LoRA']},
 {'num': '02',
  'slug': 'mediterranean-rag',
  'name': 'MEDITERRANEAN CUISINE RAG',
  'tag': 'Retrieval-Augmented QA',
  'desc': 'Retrieval-augmented question answering built from scratch: scraped a 230-document, 434K-word '
          'corpus, then compared 5 chunking strategies, 4 embedding models and vector, BM25 and hybrid '
          'retrieval over FAISS.',
  'desc2': 'Best configuration (section chunks, all-mpnet-base-v2, structured prompts to Qwen2.5-0.5B) '
           'reached MRR 1.0 and Recall@5 0.98, evaluated with ROUGE-L, BERTScore and faithfulness in a '
           'Streamlit demo.',
  'stack': ['Python', 'FAISS', 'Sentence-Transformers', 'Hugging Face', 'Streamlit']},
 {'num': '03',
  'slug': 'health-monitor',
  'name': 'HEALTHCARE MONITORING',
  'tag': 'Published · IJPRSE',
  'desc': 'Flask and scikit-learn app classifying patients into 3 risk levels from 9 vital-sign and lifestyle '
          'features, helping identify individuals who may need medical consultation.',
  'desc2': 'End-to-end ML pipeline: Pandas/NumPy preprocessing, a Decision Tree classifier, joblib '
           'serialisation, and predictions delivered through a Bootstrap web interface.',
  'stack': ['Python', 'Flask', 'scikit-learn', 'Pandas', 'Bootstrap']},
 {'num': '04',
  'slug': 'sentiment-lens',
  'name': 'SENTIMENT ANALYSIS',
  'tag': 'AFINN & WordNet',
  'desc': 'Python desktop app (Tkinter) fetching live tweets through the Twitter API (Tweepy) and '
          'classifying them positive, negative or neutral with the AFINN and WordNet/SentiWordNet lexicons.',
  'desc2': 'NLTK preprocessing (tokenisation, POS tagging, lemmatisation and stemming), with the sentiment '
           'distribution visualised as a pie chart in Matplotlib.',
  'stack': ['Python', 'Tkinter', 'Tweepy', 'NLTK', 'Matplotlib']},
 {'num': '05',
  'slug': 'healdroid',
  'name': 'HEALDROID',
  'tag': 'IoT Health Monitoring',
  'desc': 'IoT system using Arduino/ESP8266 to stream biometric data (heart rate, body temperature) to the '
          'ThingSpeak cloud over WiFi.',
  'desc2': 'Android mobile app in Java for real-time remote patient monitoring through the ThingSpeak API '
           'and JSON.',
  'stack': ['Arduino', 'ESP8266', 'ThingSpeak', 'Java', 'Android']}]

#: the skills archive panel: one shelf per group, one book per skill.
#: every book on a shelf shares the shelf's colour, so colour means group.
SKILL_SHELVES = [
    ("LANGUAGES", "#9f2b2b", ["Ruby", "Java", "Python", "SQL", "JavaScript"]),
    ("FRAMEWORKS", "#1e4f8a", ["Ruby on Rails", "Spring / Spring Boot", "Spring Security", "Spring Data JPA", "Hibernate", "ActiveRecord", "Flask"]),
    ("DATA & MESSAGING", "#2f6b3f", ["PostgreSQL", "MySQL", "MongoDB", "Redis (caching)", "JDBC", "Database design", "Query optimisation", "Apache Kafka", "AWS SNS / SQS", "Pub/Sub", "Sidekiq", "Karafka"]),
    ("ARCHITECTURE", "#8a5a12", ["Microservices", "Event-driven", "Distributed systems", "REST APIs", "MVC", "OOP / OOD", "SOLID", "Design patterns", "DDD", "Concurrency handling", "JWT / OAuth / SSO", "Third-party integrations"]),
    ("CLOUD & DEVOPS", "#1f6b6b", ["AWS (EC2, S3, RDS, DMS, MSK)", "Docker", "Kubernetes", "Jenkins", "GitHub Actions", "CI/CD", "Feature flags & rollback", "Linux", "Bash", "Sentry", "New Relic", "Kibana", "CloudWatch"]),
    ("TESTING & QUALITY", "#6b3fa0", ["JUnit", "RSpec", "Mockito", "TDD", "Unit & integration testing", "Code reviews"]),
    ("ML & AI", "#8a2f5e", ["PyTorch", "Hugging Face Transformers", "scikit-learn", "NumPy", "Pandas", "Matplotlib", "NLTK", "NLP", "Computer vision", "Generative AI", "LLMs & VLMs", "RAG", "Embeddings", "FAISS / pgvector", "PEFT / LoRA", "Model evaluation"]),
]
#: the line under the last shelf
SKILL_EXTRAS = ["Git", "Bitbucket", "GitLab", "Postman", "Swagger / OpenAPI", "Claude Code", "ChatGPT", "Jira", "Confluence",
                "Agile & Scrum"]

#: spines on the bookshelf
SKILL_BOOKS = ['RUBY',
 'RAILS',
 'JAVA',
 'SPRING',
 'PYTHON',
 'KAFKA',
 'REDIS',
 'SQL',
 'AWS',
 'DOCKER',
 'K8S',
 'TORCH',
 'LINUX',
 'GIT',
 'REST',
 'TDD']

#: the studio wall. alt text describes each piece for anyone using a screen reader.
#: "thumb" is a small copy (360px WebP) for the phone page; see README.
#: how many pieces the phone Studio shows, from the top of this list (even numbers fill the grid)
STUDIO_PHONE_COUNT = 8
ARTWORKS = [
    {"blob": "/_blob/8dfeba9369e2654443af72428647b461", "thumb": "/_blob/15c54d618fa70838180e6d33966d7358",
     "alt": "Profile of a girl in a ribbed beanie and scarf, ink and pencil"},
    {"blob": "/_blob/7115d2fdb7fceaaa9b9a22e98b719f94", "thumb": "/_blob/25ebea399987a979702e40a8a9ffbe5d",
     "alt": "A pug resting its head, graphite"},
    {"blob": "/_blob/d1b099a003622ad9dccdd2227f59f0e8", "thumb": "/_blob/823e73248d37097275892ea5f43a17d4",
     "alt": "Study of a neck and collarbone, graphite"},
    {"blob": "/_blob/cd799374d79c52c6b97c58ecf61efe7a", "thumb": "/_blob/cbac19ef1ff3f4327c1f0d317b321688",
     "alt": "Portrait of a woman looking to one side, graphite"},
    {"blob": "/_blob/1ba8a0057014a2a677da5d85e5df0775", "thumb": "/_blob/c9de59caf3356debc5b390a514c18916",
     "alt": "Baby Groot, ballpoint pen"},
    {"blob": "/_blob/f380847db4e0dcbb98d90a901d2aa3d3", "thumb": "/_blob/3d3c635f3f1163fe5301c01eabcea28b",
     "alt": "Sun and moon in facing triangles, watercolour"},
    {"blob": "/_blob/67a33b0efd81125a2d56326bd232a0bc", "thumb": "/_blob/77e79a72f01a60b7b95869b559380fcf",
     "alt": "Four face studies on one sketchbook page, pencil"},
    {"blob": "/_blob/ee5745887b8fae37ecd557113ecb8e19", "thumb": "/_blob/f3657c9fd471a52b56f5f006a862dffa",
     "alt": "Portrait with hair falling across the face, graphite"},
    {"blob": "/_blob/436c6c596e8e0ad7e8c4198c81331372", "thumb": "/_blob/70a02eafa8988484f8aabc03eeb59837",
     "alt": "A bird on a street lamp beneath a swirling sky, after Van Gogh, graphite"},
]
