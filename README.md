# AutoAIBot 🤖

**AI-Powered Job Discovery, Resume Matching & Application Automation**

AutoAIBot is a Python-based AI job automation project designed to simplify the job search process. It discovers relevant job opportunities, evaluates job descriptions against a candidate profile using Google Gemini, and automates eligible application workflows.

The goal is to reduce repetitive job-search activities and help candidates focus on opportunities that match their skills, experience, and work preferences.

## 🚀 Key Features

- **Automated Job Discovery:** Fetches job opportunities from LinkedIn, Indeed, and Google through JobSpy.
- **Multiple Job Preferences:** Supports remote opportunities across India and hybrid opportunities in Hyderabad.
- **AI-Powered Job Matching:** Uses Google Gemini to evaluate job descriptions against a candidate profile.
- **Match Score Evaluation:** Generates a relevance score between 0 and 100.
- **Interview Preference Filtering:** Evaluates virtual-interview availability.
- **Browser Automation:** Uses Playwright for supported application workflows.
- **Telegram Notifications:** Sends application updates, company details, job titles, match scores, and job links.
- **Scheduled Execution:** Runs automated job discovery cycles every three hours.
- **Duplicate Prevention:** Maintains an in-memory record of successfully processed job URLs during execution.

## 🧠 How It Works

1. **Job Discovery:** Collects recent job opportunities for selected technical roles.
2. **Job Filtering:** Separates remote opportunities and Hyderabad hybrid opportunities.
3. **AI Evaluation:** Sends job descriptions to Google Gemini for candidate-profile matching.
4. **Relevance Assessment:** Calculates a match score and evaluates virtual-interview support.
5. **Application Workflow:** Initiates browser automation for opportunities meeting the configured criteria.
6. **Notifications:** Sends application updates through Telegram.
7. **Scheduled Monitoring:** Repeats the discovery and evaluation process every three hours.

## 🏗️ Project Architecture

```text
AutoAIBot-AI-Router/
│
├── main.py           # Main workflow and scheduler
├── fetcher.py        # Job discovery and collection
├── matcher.py        # Gemini AI job matching
├── applier.py        # Playwright application automation
├── notifier.py       # Telegram notifications
├── config.py         # Configuration and environment loading
├── requirements.txt  # Python dependencies
├── .gitignore
└── README.md
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Google Gemini API | AI-powered job matching |
| JobSpy | Job discovery |
| Playwright | Browser automation |
| Telegram Bot API | Notifications |
| APScheduler | Scheduled execution |
| Pandas | Job data processing |
| SQLAlchemy | Included dependency for future data persistence |

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Suryavamsi/autoaibot

cd autoaibot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

Windows:
```bash
venv\Scripts\activate
```

Linux/macOS:
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright browser

```bash
playwright install chromium
```

### 5. Configure API credentials

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
TELEGRAM_CHAT_ID=your_telegram_chat_id
```

Configure the candidate profile and resume path in the application before running it.

### 6. Start the application

```bash
python main.py
```

## 🎯 Intended Users

- Software developers searching for relevant opportunities.
- Fresh graduates entering the technology industry.
- Experienced professionals exploring career transitions.
- Job seekers looking for remote and hybrid opportunities.
- Developers interested in practical AI-powered workflow automation.

## 🔮 Future Roadmap

- Dynamic resume parsing and candidate profile management.
- Support for multiple resumes and job categories.
- More accurate semantic job matching.
- Job application tracking dashboard.
- Database-backed application history.
- Dynamic handling of job application forms and missing job identifiers.
- Human approval before final application submission.
- Cloud deployment and continuous monitoring.
- Improved error handling, retries, and duplicate detection.
- Support for additional authorized job platforms.

## 🔐 Security & Responsible Automation

- Store API credentials in environment variables.
- Never commit personal information, API keys, or private resumes.
- Use browser automation only where permitted by the relevant platform.
- Review application details and obtain candidate approval before submission.
- Respect website terms, rate limits, and privacy requirements.

**Project Status:** Early-stage prototype under active development.

## 👨‍💻 Author

**Surya Vamsi Maddimsetti**

GitHub: https://github.com/Suryavamsi

Repository: https://github.com/Suryavamsi/autoaibot

---

*Building practical AI solutions to make job discovery and career opportunities more accessible.*
