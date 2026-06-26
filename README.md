Smart AI Career Explorer & Resume Architect 

An intelligent, interactive, and single-file Flask web application designed to help engineering students build ATS-optimized resumes and discover custom-tailored career paths using the Google Gemini Pro API.

 Project Overview
Many engineering graduates face challenges in clearing automated Applicant Tracking Systems (ATS) or deciding which specific technical domain aligns with their skills. This project provides a dual-mode solution:

Counselor Mode (For Career Discovery): Analyzes raw skills, experience, and interests to suggest top-fitting career tracks with a clear roadmap.

Resume Mode (For Job Seekers): Generates structured, ATS-optimized, and professionally aligned HTML resume blocks based on individual profile inputs.

 Features
Single-File Architecture: Zero template-loading complexities or path-resolution errors. Runs perfectly inside any local workspace.

Dual-Engine Execution: Toggle seamlessly between Career Counselor and Resume Architect modes.

ATS Profile Diagnostics: Instantly evaluates user details to extract missing technical frameworks and critical system skills.

Zero-Dependency UI: Powered by Bootstrap 5 with responsive CSS grids, offering a sleek premium corporate look.

Direct Export Options: Clean print-to-PDF layout integrated with the browser print commands.

Built-in Smart Fallbacks: If the cloud API rate limits are hit or network latency occurs, the system renders highly accurate mock configurations dynamically.

 Technology Stack-
Language: Python 3.13+
Backend Framework: Flask (Lightweight server hosting)
Generative AI Core: Google Gemini Pro API (google-generativeai)
Frontend Engine: HTML5, CSS3, Bootstrap 5 Framework
Data Interchange: JSON parsing libraries

 Project Directory Structure

AI_Career_Suite/
│
├── app.py                 
├── requirements.txt       
└── README.md              

 Local Installation & Run Guide
Follow these simple steps to set up and run the project locally on your machine:

1. Clone or Create Folder
Create a folder named AI_Career_Suite on your Desktop and open it using Visual Studio Code (VS Code).

2. Install Dependencies
Ensure you have Python installed, then run the following command in your VS Code terminal to install all required libraries:

pip install Flask==3.0.2 google-generativeai==0.4.1 requests==2.31.0


3. API Key Configuration
Get a free Gemini API key from Google AI Studio and replace the variable in app.py:

GOOGLE_API_KEY = "YOUR_REAL_GEMINI_API_KEY"


4. Execute the Application
sRun the Python script from the project folder directory:

python app.py


5. Access via Browser

Once the server is running, open your web browser and go to:

[http://127.0.0.1:5000/](http://127.0.0.1:5000/)


 Core Application Modes

 Resume Mode

Input your credentials, existing technical skills, and projects.

Select your target enterprise job role.

Receive a professional, cleanly styled corporate resume outline along with a dedicated "Profile Gap Analysis" sidebar showing missing frameworks you should study.

 Counselor Mode (I don't know my career goal yet)

Input your core interests and raw competencies.

Toggle the counselor switch on.

Receive two targeted role recommendations accompanied by execution milestones and strategic roadmaps.

 Academic Credit & Mentorship

Created for: 6-Week Capstone Internship Program presentation.

Platform Provider: IBM SkillsBuild Learning Portal.

Presented by: Kashish Gupta (CSE Dept.)