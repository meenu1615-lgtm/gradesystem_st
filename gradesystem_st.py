import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student Grade Management System",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CSS ---------------- #
st.markdown("""
<style>
.main{
    background: linear-gradient(to right,#eef2ff,#f8fbff);
}

.title{
    text-align:center;
    color:#1f4e79;
    font-size:45px;
    font-weight:bold;
}

.card{
    background:white;
    padding:25px;
    border-radius:15px;
    box-shadow:0px 5px 15px rgba(0,0,0,0.2);
}

.metric{
    background:#4CAF50;
    color:white;
    padding:15px;
    border-radius:12px;
    text-align:center;
    font-size:20px;
}

.grade{
    text-align:center;
    font-size:30px;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 class='title'>🎓 Student Grade Management System</h1>", unsafe_allow_html=True)

st.write("")

col1, col2 = st.columns([1,1])

with col1:
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("👨‍🎓 Student Details")

    name = st.text_input("Student Name")
    roll = st.text_input("Roll Number")
    department = st.selectbox(
        "Department",
        ["Computer Science", "Information Technology", "Electronics", "Mechanical", "Civil"]
    )

    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("📚 Enter Subject Marks")

    python = st.slider("Python",0,100,75)
    java = st.slider("Java",0,100,80)
    dbms = st.slider("DBMS",0,100,70)
    os = st.slider("Operating System",0,100,85)
    ai = st.slider("Artificial Intelligence",0,100,90)

    st.markdown("</div>", unsafe_allow_html=True)

if st.button("📊 Generate Report", use_container_width=True):

    marks = [python, java, dbms, os, ai]

    total = sum(marks)
    percentage = total/5

    if percentage >= 90:
        grade="A+"
        color="green"
    elif percentage >=80:
        grade="A"
        color="blue"
    elif percentage >=70:
        grade="B"
        color="orange"
    elif percentage >=60:
        grade="C"
        color="gold"
    elif percentage >=50:
        grade="D"
        color="purple"
    else:
        grade="F"
        color="red"

    status = "PASS ✅" if percentage>=50 else "FAIL ❌"

    st.write("")

    c1,c2,c3 = st.columns(3)

    with c1:
        st.metric("Total Marks", total)

    with c2:
        st.metric("Percentage", f"{percentage:.2f}%")

    with c3:
        st.metric("Result", status)

    st.progress(int(percentage))

    st.markdown(
        f"<h2 style='text-align:center;color:{color};'>Grade : {grade}</h2>",
        unsafe_allow_html=True
    )

    df = pd.DataFrame({
        "Student Name":[name],
        "Roll No":[roll],
        "Department":[department],
        "Python":[python],
        "Java":[java],
        "DBMS":[dbms],
        "Operating System":[os],
        "Artificial Intelligence":[ai],
        "Total":[total],
        "Percentage":[round(percentage,2)],
        "Grade":[grade],
        "Status":[status]
    })

    st.subheader("📋 Student Report")

    st.dataframe(df, use_container_width=True)

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇ Download Report",
        csv,
        "Student_Report.csv",
        "text/csv",
        use_container_width=True
    )

st.markdown("---")
st.markdown(
    "<center>💙 Developed with Streamlit | Student Grade Management Dashboard</center>",
    unsafe_allow_html=True
)
