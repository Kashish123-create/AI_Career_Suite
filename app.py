import os
import json
from flask import Flask, render_template, request
import google.generativeai as genai
app = Flask(__name__, template_folder='templates')
GOOGLE_API_KEY = "YOUR_GEMINI_API_KEY"
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-pro')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    name = request.form.get('name')
    email = request.form.get('email')
    skills = request.form.get('skills')
    interests = request.form.get('interests')
    projects = request.form.get('projects')
    dont_know_aim = request.form.get('dont_know_aim') 
    target_role = request.form.get('target_role')
    tone = request.form.get('tone', 'MNC / Corporate')

    user_data = {"name": name, "email": email, "skills": skills, "projects": projects}
    if dont_know_aim == "yes":
        counselor_prompt = f"""
        You are an elite corporate career counselor. A student has these skills: {skills} and these interests: {interests}.
        Suggest the top 2 best fitting career paths for them.
        You MUST respond ONLY in the following strict raw JSON format:
        {{
            "is_explorer": true,
            "options": [
                {{
                    "role": "Suggested Job Title 1",
                    "reason": "Explanation",
                    "missing_skills": ["Skill A"],
                    "roadmap": "Plan"
                }}
            ]
        }}
        """
        try:
            response = model.generate_content(counselor_prompt)
            clean_text = response.text.replace("```json", "").replace("```", "").strip()
            ai_output = json.loads(clean_text)
            return render_template('dashboard.html', user_data=user_data, ai_output=ai_output)
        except Exception as e:
            # API failure backup static system data
            fallback_output = {
                "is_explorer": True,
                "options": [
                    {
                        "role": "AI Technical Program Manager (AI TPM)",
                        "reason": "Strong analytical foundation with coordinating capabilities.",
                        "missing_skills": ["Agile Frameworks", "System Metrics"],
                        "roadmap": "Weeks 1-4: Master product delivery frameworks. Weeks 5-10: Capstone project."
                    }
                ]
            }
            return render_template('dashboard.html', user_data=user_data, ai_output=fallback_output)
            
    else:
        resume_prompt = f"""
        You are an expert HR Manager. Create an elite ATS resume structure for '{target_role}' in '{tone}' tone.
        User Details - Name: {name}, Email: {email}, Skills: {skills}, Projects: {projects}.
        You MUST respond ONLY in the following raw JSON format:
        {{
            "is_explorer": false,
            "target_role": "{target_role}",
            "missing_skills": ["Missing Skill 1"],
            "resume_html": "<h3>Summary</h3><p>...</p>"
        }}
        """
        try:
            response = model.generate_content(resume_prompt)
            clean_text = response.text.replace("```json", "").replace("```", "").strip()
            ai_output = json.loads(clean_text)
            return render_template('dashboard.html', user_data=user_data, ai_output=ai_output)
        except Exception as e:
            fallback_output = {
                "is_explorer": False,
                "target_role": target_role,
                "missing_skills": ["Docker Containerization", "RESTful API Security"],
                "resume_html": f"<h3>Professional Summary</h3><p>Highly motivated Computer Science and Engineering student. Skilled in {skills}. Done projects like {projects}.</p><h3>Technical Skills</h3><p>{skills}</p>"
            }
            return render_template('dashboard.html', user_data=user_data, ai_output=fallback_output)

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)