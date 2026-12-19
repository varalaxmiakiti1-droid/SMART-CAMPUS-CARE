
CAMPUS_INFO = {
    "Library": {
        "description": "MRECW Central Library provides books, journals, e-books and digital learning resources.",
        "facilities": [
            "Central and Digital Library",
            "More than 64,000 book volumes (as listed on the library page)",
            "E-books and E-journals",
            "RFID-enabled library services",
            "NPTEL learning resources"
        ],
        "timings": "9:00 AM to 6:00 PM, Monday to Saturday. Closed on Sundays and institute holidays.",
        "contact": "Mrecwlibrary2008@gmail.com"
    },

    "Transport": {
        "description": "College transport facilities are available for students.",
        "facilities": [
            "College bus transportation",
            "Routes covering Hyderabad and Secunderabad"
        ],
        "timings": "Route-wise timings should be confirmed with the transport office.",
        "contact": "7207231199 / 7207031994"
    },

    "Academic Office": {
        "description": "Academic office assists students with academic-related enquiries.",
        "facilities": [
            "Academic enquiries",
            "Examination-related guidance",
            "Academic calendar information",
            "Student academic support"
        ],
        "timings": "Please confirm office timings with the college.",
        "contact": "7207231199 / 7207031994"
    },

    "Computer Labs": {
        "description": "MRECW provides computer laboratories for practical learning.",
        "facilities": [
            "Python Programming Lab",
            "Data Structures Lab",
            "DBMS Lab",
            "Operating Systems Lab",
            "Computer Networks Lab",
            "Web Technologies Lab",
            "Artificial Intelligence and Machine Learning Labs"
        ],
        "timings": "As per the department timetable.",
        "contact": "7207231199 / 7207031994"
    },

    "Administration": {
        "description": "Administration handles general institutional enquiries.",
        "facilities": [
            "General college enquiries",
            "Institutional information",
            "Administrative assistance"
        ],
        "timings": "Please confirm office timings with the college.",
        "contact": "7207231199 / 7207031994",
        "email": "adminmrecw@gmail.com"
    },

    "Student Support": {
        "description": "Student support helps students with campus-related concerns.",
        "facilities": [
            "Student guidance",
            "Campus-related assistance",
            "Complaint registration",
            "General student enquiries"
        ],
        "timings": "Contact the college office for availability.",
        "contact": "7207231199 / 7207031994"
    }
}


def get_campus_info(section):
    return CAMPUS_INFO.get(section)


def get_all_sections():
    return list(CAMPUS_INFO.keys())

