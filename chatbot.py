
from campus_info import CAMPUS_INFO


def chatbot_reply(question):
    q = question.lower()

    keywords = {
        "Library": ["library", "books", "ebook", "journal"],
        "Transport": ["transport", "bus", "route", "vehicle"],
        "Academic Office": ["academic", "exam", "semester", "timetable"],
        "Computer Labs": ["computer lab", "python lab", "dbms", "programming lab", "laboratory"],
        "Administration": ["admin", "administration", "principal", "college office"],
        "Student Support": ["student support", "student help", "guidance", "counselling"]
    }

    for section, words in keywords.items():
        if any(word in q for word in words):
            info = CAMPUS_INFO[section]

            answer = f"### {section}\n\n"
            answer += info["description"] + "\n\n"

            answer += "**Facilities:**\n"
            for item in info["facilities"]:
                answer += f"- {item}\n"

            answer += f"\n**Timings:** {info['timings']}"
            answer += f"\n\n**Contact:** {info['contact']}"

            if "email" in info:
                answer += f"\n**Email:** {info['email']}"

            return answer

    if "complaint" in q:
        return "Please open Student Complaints and submit your complaint."

    if any(word in q for word in ["clean", "dust", "garbage"]):
        return "Please open Cleanliness Monitoring and report the issue."

    return (
        "Welcome to MRECW Smart Campus Care AI! 🎓\n\n"
        "You can ask me about:\n"
        "- Library\n"
        "- Transport\n"
        "- Academic Office\n"
        "- Computer Labs\n"
        "- Administration\n"
        "- Student Support"
    )

