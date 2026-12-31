import streamlit as st
import pandas as pd
import plotly.express as px
import io

st.set_page_config(
    page_title="Student Performance Analysis",
    page_icon="🎓",
    layout="wide"
)

# Custom Sidebar Design

st.markdown("""
<style>

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #17152d, #30245a);
    min-width: 270px;
}

[data-testid="stSidebar"] h1 {
    color: #ffffff;
    font-size: 27px;
    font-weight: bold;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #d8d4f5;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 12px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background-color: #282344;
    padding: 12px 15px;
    border-radius: 10px;
    border: 1px solid #49406f;
    transition: 0.3s;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background-color: #59458f;
    border-color: #a78bfa;
}

[data-testid="stSidebar"] [role="radiogroup"] label p {
    color: white !important;
    font-size: 16px;
    font-weight: 500;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(90deg, #805ad5, #6b46c1);
    border: 1px solid #c4b5fd;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p {
    color: white !important;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# Load Student Dataset
df = pd.read_csv("student_data.csv")

subjects = ["Maths", "Science", "English", "Computer"]

# Calculate Performance
df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1)
df["Percentage"] = (df["Total"] / 400) * 100

# Calculate Grade
def calculate_grade(percentage):
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"

df["Grade"] = df["Percentage"].apply(calculate_grade)

# Sidebar Navigation
st.sidebar.title("🎓 Student Analysis")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Dashboard",
        "Student Records",
        "Analysis",
        "Grade Analysis",
        "Add Student",
        "Reports"
    ]
)

# HOME PAGE
if page == "Home":

    st.title("🎓 Student Performance Analysis System")
    st.subheader("Welcome to Student Analytics")

    st.write(
        "Analyse and monitor student academic performance "
        "using Python data analysis and visualization."
    )

    st.info("Select a page from the sidebar to continue.")

# DASHBOARD PAGE
elif page == "Dashboard":

    st.title("📊 Student Performance Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Students", len(df))
    col2.metric("Average Percentage", f"{df['Percentage'].mean():.2f}%")
    col3.metric("Average Attendance", f"{df['Attendance'].mean():.2f}%")

    col4, col5, col6 = st.columns(3)

    col4.metric("Highest Percentage", f"{df['Percentage'].max():.2f}%")
    col5.metric("Lowest Percentage", f"{df['Percentage'].min():.2f}%")

    topper = df.loc[df["Percentage"].idxmax(), "Name"]
    col6.metric("Top Performer", topper)

    st.subheader("Student Performance Overview")

    st.dataframe(df, use_container_width=True)

# STUDENT RECORDS PAGE
elif page == "Student Records":

    st.title("👨‍🎓 Student Records")

    st.subheader("Search and Filter Students")

    search = st.text_input("Search Student by Name")

    gender_filter = st.selectbox(
        "Select Gender",
        ["All", "Male", "Female", "Other"]
    )

    grade_filter = st.selectbox(
        "Select Grade",
        ["All", "A+", "A", "B", "C", "D", "F"]
    )

    attendance_filter = st.slider(
        "Minimum Attendance",
        0,
        100,
        0
    )

    filtered_df = df.copy()

    if search:
        filtered_df = filtered_df[
            filtered_df["Name"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    if gender_filter != "All":
        filtered_df = filtered_df[
            filtered_df["Gender"] == gender_filter
        ]

    if grade_filter != "All":
        filtered_df = filtered_df[
            filtered_df["Grade"] == grade_filter
        ]

    filtered_df = filtered_df[
        filtered_df["Attendance"] >= attendance_filter
    ]

    st.write("Students Found:", len(filtered_df))

    st.dataframe(filtered_df, use_container_width=True)

    st.markdown("---")

    st.subheader("Edit Student Records")

    student_columns = [
        "Student_ID",
        "Name",
        "Gender",
        "Maths",
        "Science",
        "English",
        "Computer",
        "Attendance"
    ]

    edited_df = st.data_editor(
        df[student_columns],
        use_container_width=True,
        num_rows="fixed",
        key="student_editor"
    )

    if st.button("💾 Save Changes"):

        if edited_df["Student_ID"].duplicated().any():

            st.error("Student IDs must be unique.")

        else:

            edited_df.to_csv("student_data.csv", index=False)

            st.success("Student records updated successfully!")

            st.rerun()

    st.markdown("---")

    st.subheader("Delete Student")

    if not df.empty:

        student_to_delete = st.selectbox(
            "Select Student ID",
            df["Student_ID"].tolist()
        )

        if st.button("🗑️ Delete Student"):

            updated_df = df[
                df["Student_ID"] != student_to_delete
            ]

            updated_df[student_columns].to_csv(
                "student_data.csv",
                index=False
            )

            st.success("Student deleted successfully!")

            st.rerun()

# ANALYSIS PAGE
elif page == "Analysis":

    st.title("📈 Student Performance Analysis")

    st.subheader("1. Student-wise Performance")

    fig1 = px.bar(
        df,
        x="Name",
        y="Percentage",
        color="Percentage",
        title="Student Percentage Comparison",
        text_auto=".1f"
    )

    st.plotly_chart(fig1, use_container_width=True)

    st.subheader("2. Subject-wise Performance")

    subject_avg = df[subjects].mean().reset_index()
    subject_avg.columns = ["Subject", "Average Marks"]

    fig2 = px.bar(
        subject_avg,
        x="Subject",
        y="Average Marks",
        color="Subject",
        title="Average Marks by Subject"
    )

    st.plotly_chart(fig2, use_container_width=True)

    st.subheader("3. Student Attendance Analysis")

    fig3 = px.bar(
        df,
        x="Name",
        y="Attendance",
        color="Attendance",
        title="Student Attendance Percentage"
    )

    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("4. Grade Distribution")

    grade_count = df["Grade"].value_counts().reset_index()
    grade_count.columns = ["Grade", "Students"]

    fig4 = px.pie(
        grade_count,
        names="Grade",
        values="Students",
        title="Student Grade Distribution",
        hole=0.4
    )

    st.plotly_chart(fig4, use_container_width=True)

# GRADE ANALYSIS PAGE
elif page == "Grade Analysis":

    st.title("🎓 Student Grade Analysis")

    st.subheader("Student Grade Details")

    st.dataframe(
        df[["Student_ID", "Name", "Percentage", "Grade"]],
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("Grade Distribution")

    grade_count = df["Grade"].value_counts().sort_index()

    st.bar_chart(grade_count)

    st.markdown("---")

    st.subheader("Grade Summary")

    st.write("Total Students:", len(df))

    st.write("A+ Grade Students:", len(df[df["Grade"] == "A+"]))
    st.write("A Grade Students:", len(df[df["Grade"] == "A"]))
    st.write("B Grade Students:", len(df[df["Grade"] == "B"]))
    st.write("C Grade Students:", len(df[df["Grade"] == "C"]))
    st.write("D Grade Students:", len(df[df["Grade"] == "D"]))
    st.write("Failed Students:", len(df[df["Grade"] == "F"]))

# ADD STUDENT PAGE
elif page == "Add Student":

    st.title("➕ Add New Student")

    st.subheader("Enter Student Details")

    with st.form("student_form"):

        student_id = st.number_input(
            "Student ID",
            min_value=1,
            value=int(df["Student_ID"].max() + 1) if not df.empty else 1,
            step=1
        )

        name = st.text_input("Student Name")

        gender = st.selectbox(
            "Gender",
            ["Male", "Female", "Other"]
        )

        maths = st.number_input("Maths Marks", 0, 100)
        science = st.number_input("Science Marks", 0, 100)
        english = st.number_input("English Marks", 0, 100)
        computer = st.number_input("Computer Marks", 0, 100)

        attendance = st.number_input("Attendance", 0, 100)

        submit = st.form_submit_button("Add Student")

        if submit:

            if not name.strip():

                st.error("Please enter student name.")

            elif student_id in df["Student_ID"].values:

                st.error("Student ID already exists.")

            else:

                new_student = pd.DataFrame([{
                    "Student_ID": int(student_id),
                    "Name": name.strip(),
                    "Gender": gender,
                    "Maths": maths,
                    "Science": science,
                    "English": english,
                    "Computer": computer,
                    "Attendance": attendance
                }])

                new_student.to_csv(
                    "student_data.csv",
                    mode="a",
                    header=False,
                    index=False
                )

                st.success("Student added successfully!")

                st.rerun()

# REPORTS PAGE
elif page == "Reports":

    st.title("📄 Student Performance Reports")

    st.subheader("Complete Student Report")

    st.dataframe(df, use_container_width=True)

    st.markdown("---")

    st.subheader("Download Reports")

    # CSV Download
    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download CSV Report",
        data=csv_data,
        file_name="student_performance_report.csv",
        mime="text/csv"
    )

    # Excel Download
    try:

        excel_buffer = io.BytesIO()

        with pd.ExcelWriter(
            excel_buffer,
            engine="openpyxl"
        ) as writer:

            df.to_excel(
                writer,
                index=False,
                sheet_name="Student Report"
            )

        

    except ImportError:

        st.warning(
            "Excel library is missing. Install openpyxl "
            "using: python -m pip install openpyxl"
        )