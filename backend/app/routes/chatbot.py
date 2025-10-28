from fastapi import APIRouter

router = APIRouter()

@router.post("/query")
async def chat_with_bot(chat_data: dict):
    user_message = chat_data.get("message", "").lower()
    
    responses = {
        "internship": "We offer internships in software development, data science, and business analytics. Contact HR at hr@aikshetra.com",
        "job": "Check our careers page for openings in development, design, and management roles.",
        "salary": "Salary information is available in your dashboard. Contact HR for queries.",
        "attendance": "Use the attendance system for check-in/check-out. GPS verification required.",
        "leave": "Apply for leave through the attendance section. Approval depends on policy.",
        "task": "Tasks are assigned by your team lead. Check your tasks section.",
        "hr": "Contact HR at hr@aikshetra.com or visit the HR department.",
        "contact": "Phone: +91-80-12345678, Email: info@aikshetra.com, Address: Bangalore"
    }
    
    response = "I'm here to help with company queries. Ask about internships, jobs, salary, attendance, leave, tasks, HR, or contact info."
    
    for key, value in responses.items():
        if key in user_message:
            response = value
            break
    
    return {"response": response}