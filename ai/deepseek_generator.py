import requests
from typing import Optional

class DeepSeekGenerator:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.deepseek.com/v1"  # Verify actual API endpoint

    def _make_request(self, prompt: str) -> str:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "deepseek-chat",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7,
            "max_tokens": 2000
        }

        response = requests.post(
            f"{self.base_url}/chat/completions",
            headers=headers,
            json=payload
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]

    def generate_resume(self, name: str, role: str, skills: str,
                      experience: Optional[str] = None,
                      education: Optional[str] = None) -> str:
        prompt = f"""Create a professional resume for:
        Name: {name}
        Role: {role}
        Skills: {skills}
        Experience: {experience or 'Not specified'}
        Education: {education or 'Not specified'}"""
        return self._make_request(prompt)

    def generate_cover_letter(self, name: str, role: str,
                            company: Optional[str] = None,
                            motivation: Optional[str] = None) -> str:
        prompt = f"""Write a cover letter for:
        Applicant: {name}
        Position: {role}
        Company: {company or 'a company'}
        Motivation: {motivation or 'Not specified'}"""
        return self._make_request(prompt)