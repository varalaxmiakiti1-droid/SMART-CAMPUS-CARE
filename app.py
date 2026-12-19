
import streamlit as st
import sqlite3
from datetime import datetime

from campus_info import CAMPUS_INFO
from chatbot import chatbot_reply

# PAGE CONFIGURATION
st.set_page_config(
    page_title="MRECW Smart Campus Care AI",
    page_icon="🎓",
    layout="wide"
)

# DATABASE
def get_db():
    return sqlite3.connect("campus_care.db")


def initialize_db():
    with get_db() as con:

        con.execute("""
            CREATE TABLE IF NOT EXISTS complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                student_id TEXT,
                category TEXT,
                location TEXT,
                description TEXT,
                status TEXT DEFAULT 'Pending',
                created_at TEXT
            )
        """)

        con.execute("""
            CREATE TABLE IF NOT EXISTS cleanliness (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                location TEXT,
                issue TEXT,
                description TEXT,
                status TEXT DEFAULT 'Reported',
                created_at TEXT
            )
        """)


initialize_db()

# CUSTOM DESIGN
st.markdown("""
<style>
.main {
    background-color: #f5f8fc;
}
.hero {
    padding: 30px;
    border-radius: 15px;
    background: linear-gradient(120deg,#123b69,#168b91);
    color: white;
    margin-bottom: 20px;
}
.hero h1 {
    color: white;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
st.sidebar.title("🎓 MRECW Campus Care AI")
st.sidebar.caption("Your Smart Campus Assistant")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Campus Information",
        "AI Chatbot",
        "Student Complaints",
        "Cleanliness Monitoring",
        "Admin Dashboard"
    ]
)

st.sidebar.divider()
st.sidebar.caption("MRECW | Smart Campus Care AI")

# HOME
if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>🎓 MRECW SMART CAMPUS CARE AI</h1>
        <h3>Malla Reddy Engineering College for Women</h3>
        <p>Your Intelligent AI-Powered Campus Assistant</p>
        <p>Making campus life smarter, safer and cleaner.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Welcome to MRECW Smart Campus Care!")

    col1, col2, col3 = st.columns(3)

    col1.metric("Campus Services", "6")
    col2.metric("Student Support", "Available")
    col3.metric("Clean Campus", "Together")

    st.subheader("Explore Our Services")

    a, b = st.columns(2)

    with a:
        st.info("🏫 Campus Information")
        st.write("Explore all six campus departments.")

        st.info("🤖 AI Chatbot")
        st.write("Ask questions about college services.")

        st.info("📝 Student Complaints")
        st.write("Submit campus-related complaints.")

    with b:
        st.success("🧹 Cleanliness Monitoring")
        st.write("Report cleanliness problems.")

        st.success("🔐 Admin Dashboard")
        st.write("Manage student reports.")

# CAMPUS INFORMATION
elif page == "Campus Information":

    st.title("🏫 MRECW Campus Information")

    st.write(
        "Explore information about different departments "
        "and facilities of Malla Reddy Engineering College for Women."
    )

    for title, info in CAMPUS_INFO.items():

        with st.expander(title):

            st.write(info["description"])

            st.subheader("Available Facilities")

            for item in info["facilities"]:
                st.write("✅", item)

            st.divider()

            st.write("🕒 **Timings:**", info["timings"])

            st.write("📞 **Contact:**", info["contact"])

            if "email" in info:
                st.write("📧 **Email:**", info["email"])

# AI CHATBOT
elif page == "AI Chatbot":

    st.title("🤖 MRECW Smart Campus AI Chatbot")

    st.write(
        "Ask me anything about Library, Transport, "
        "Academic Office, Computer Labs, Administration "
        "and Student Support."
    )

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])

    question = st.chat_input("Ask your campus question...")

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        answer = chatbot_reply(question)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        with st.chat_message("assistant"):
            st.write(answer)

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# STUDENT COMPLAINTS
elif page == "Student Complaints":

    st.title("📝 Student Complaints")

    st.write("Submit your campus-related complaint.")

    with st.form("complaint_form"):

        name = st.text_input("Student Name")

        student_id = st.text_input("Student ID")

        category = st.selectbox(
            "Complaint Category",
            [
                "Academic",
                "Infrastructure",
                "Transport",
                "Water Supply",
                "Electricity",
                "Library",
                "Other"
            ]
        )

        location = st.text_input("Problem Location")

        description = st.text_area(
            "Describe Your Complaint"
        )

        submitted = st.form_submit_button(
            "Submit Complaint"
        )

        if submitted:

            if not name.strip() or not description.strip():

                st.error(
                    "Please enter your name and complaint details."
                )

            else:

                with get_db() as con:

                    con.execute("""
                        INSERT INTO complaints
                        (name, student_id, category, location,
                         description, created_at)
                        VALUES (?, ?, ?, ?, ?, ?)
                    """, (
                        name,
                        student_id,
                        category,
                        location,
                        description,
                        datetime.now().strftime("%Y-%m-%d %H:%M")
                    ))

                st.success(
                    "Complaint submitted successfully!"
                )

# CLEANLINESS MONITORING
elif page == "Cleanliness Monitoring":

    st.title("🧹 Cleanliness Monitoring")

    st.write(
        "Help maintain a clean and healthy campus."
    )

    with st.form("cleanliness_form"):

        name = st.text_input("Your Name")

        location = st.text_input("Problem Location")

        issue = st.selectbox(
            "Select Issue",
            [
                "Garbage",
                "Dirty Washroom",
                "Dusty Classroom",
                "Water Leakage",
                "Waste Disposal",
                "Other"
            ]
        )

        description = st.text_area(
            "Describe the Issue"
        )

        submitted = st.form_submit_button(
            "Report Issue"
        )

        if submitted:

            if not name.strip() or not location.strip():

                st.error(
                    "Please enter your name and location."
                )

            else:

                with get_db() as con:

                    con.execute("""
                        INSERT INTO cleanliness
                        (name, location, issue, description, created_at)
                        VALUES (?, ?, ?, ?, ?)
                    """, (
                        name,
                        location,
                        issue,
                        description,
                        datetime.now().strftime("%Y-%m-%d %H:%M")
                    ))

                st.success(
                    "Cleanliness issue reported successfully!"
                )

# ADMIN DASHBOARD
elif page == "Admin Dashboard":

    st.title("🔐 Admin Dashboard")

    try:
        admin_password = st.secrets.get(
            "ADMIN_PASSWORD", ""
        )
    except Exception:
        admin_password = ""

    if not admin_password:

        st.warning(
            "Admin access is not configured. "
            "Set ADMIN_PASSWORD in Streamlit App Settings → Secrets."
        )

    else:

        entered_password = st.text_input(
            "Enter Admin Password",
            type="password"
        )

        if st.button("Login"):

            if entered_password == admin_password:
                st.session_state.admin_logged_in = True
                st.success("Login successful!")
            else:
                st.error("Incorrect password!")

        if st.session_state.get("admin_logged_in", False):

            st.success("Admin login successful!")

            with get_db() as con:

                complaints = con.execute(
                    "SELECT * FROM complaints ORDER BY id DESC"
                ).fetchall()

                cleanliness = con.execute(
                    "SELECT * FROM cleanliness ORDER BY id DESC"
                ).fetchall()

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Total Complaints", len(complaints)
            )

            col2.metric(
                "Cleanliness Reports", len(cleanliness)
            )

            col3.metric(
                "Total Reports",
                len(complaints) + len(cleanliness)
            )

            st.subheader("Student Complaints")

            if complaints:

                st.dataframe(
                    [
                        {
                            "ID": r[0],
                            "Name": r[1],
                            "Student ID": r[2],
                            "Category": r[3],
                            "Location": r[4],
                            "Description": r[5],
                            "Status": r[6],
                            "Date": r[7]
                        }
                        for r in complaints
                    ],
                    use_container_width=True
                )

                complaint_id = st.number_input(
                    "Complaint ID to update",
                    min_value=1,
                    step=1
                )

                new_status = st.selectbox(
                    "New Complaint Status",
                    ["Pending", "In Progress", "Resolved"]
                )

                if st.button("Update Complaint"):

                    with get_db() as con:

                        cur = con.execute(
                            "UPDATE complaints SET status=? WHERE id=?",
                            (new_status, complaint_id)
                        )

                    if cur.rowcount:
                        st.success("Complaint status updated!")
                        st.rerun()
                    else:
                        st.error("Complaint ID not found.")

            else:
                st.info("No complaints submitted yet.")

            st.divider()

            st.subheader("Cleanliness Reports")

            if cleanliness:

                st.dataframe(
                    [
                        {
                            "ID": r[0],
                            "Name": r[1],
                            "Location": r[2],
                            "Issue": r[3],
                            "Description": r[4],
                            "Status": r[5],
                            "Date": r[6]
                        }
                        for r in cleanliness
                    ],
                    use_container_width=True
                )

                report_id = st.number_input(
                    "Cleanliness Report ID",
                    min_value=1,
                    step=1
                )

                report_status = st.selectbox(
                    "Report Status",
                    ["Reported", "In Progress", "Resolved"]
                )

                if st.button("Update Cleanliness Report"):

                    with get_db() as con:

                        cur = con.execute(
                            "UPDATE cleanliness SET status=? WHERE id=?",
                            (report_status, report_id)
                        )

                    if cur.rowcount:
                        st.success("Report status updated!")
                        st.rerun()
                    else:
                        st.error("Report ID not found.")

            else:
                st.info("No cleanliness reports yet.")

            if st.button("Logout"):
                st.session_state.admin_logged_in = False
                st.rerun()

st.sidebar.divider()
st.sidebar.caption("Powered by MRECW Smart Campus Care AI")
