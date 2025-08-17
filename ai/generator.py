import openai
from typing import Optional

class AIGenerator:
    def __init__(self, api_key: str):
        self.client = openai.OpenAI(api_key=api_key)
    
    def generate_resume(self, name: str, role: str, skills: str,
                  experience: Optional[str] = None,
                  education: Optional[str] = None,
                  experience_years: Optional[str] = None) -> str:  # Add this parameter
     prompt = f"""Create a professional resume for:
     Name: {name}
     Role: {role}
     Skills: {skills}
     Experience: {experience or 'Not specified'}
     {f"Years of Experience: {experience_years}" if experience_years else ""}  # Add this line
     Education: {education or 'Not specified'}"""
     return self._make_request(prompt)
    
    def generate_cover_letter(self, name: str, role: str, 
                            company: Optional[str] = None,
                            motivation: Optional[str] = None) -> str:
        prompt = f"""Write a cover letter for {name} applying for {role} at {company or 'a company'}.
        {f"Motivation: {motivation}" if motivation else ""}"""
        
        response = self.client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content