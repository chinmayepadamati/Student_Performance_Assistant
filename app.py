
import streamlit as st
import pandas as pd
import os
import json
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

st.set_page_config(
    page_title="Student Performance Assistant",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Performance Insight Assistant")
st.write("Upload a student marks CSV file to analyze performance.")

if api_key:
    st.success("Groq API key loaded successfully!")
else:
    st.error("Groq API key not found. Check your .env file.")

required_columns = [
    "student_id", "name", "subject",
    "internal_marks", "external_marks", "attendance_pct"
]

uploaded_file = st.file_uploader(
    "Upload Student Marks CSV",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        # Read CSV and handle empty file
        try:
            df = pd.read_csv(uploaded_file)
        except pd.errors.EmptyDataError:
            st.error("The uploaded CSV file is empty.")
            st.stop()

        if df.empty:
            st.error("The uploaded CSV file is empty.")

        elif not all(col in df.columns for col in required_columns):
            st.error("Invalid CSV! Required columns are missing.")

        else:
            # Validate numeric columns
            numeric_columns = [
                "internal_marks",
                "external_marks",
                "attendance_pct"
            ]

            for col in numeric_columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")

            if df[numeric_columns].isnull().any().any():
                st.error(
                    "Some marks or attendance values are missing or invalid."
                )

            elif (
                not df["internal_marks"].between(0, 40).all()
                or not df["external_marks"].between(0, 60).all()
                or not df["attendance_pct"].between(0, 100).all()
            ):
                st.error("Marks or attendance are outside the allowed range.")

            else:
                # Calculate total marks
                df["total_marks"] = (
                    df["internal_marks"] + df["external_marks"]
                )

                st.success("CSV uploaded successfully!")

                # Display dataset
                st.subheader("📋 Student Marks Dataset")
                st.dataframe(df, use_container_width=True)

                # CLASS AVERAGE BY SUBJECT
                st.subheader("📚 Class Average by Subject")

                class_average = (
                    df.groupby("subject")["total_marks"]
                    .mean()
                    .reset_index()
                )

                class_average.columns = [
                    "Subject", "Class Average"
                ]

                class_average["Class Average"] = (
                    class_average["Class Average"].round(2)
                )

                st.dataframe(
                    class_average,
                    use_container_width=True
                )

                # Student selection
                st.subheader("👨‍🎓 Select a Student")

                students = df["name"].unique()

                selected_student = st.selectbox(
                    "Choose student name",
                    students
                )

                student_data = df[
                    df["name"] == selected_student
                ].copy()

                # Student marks
                st.subheader("📊 Student Performance")

                st.dataframe(
                    student_data[
                        [
                            "subject",
                            "internal_marks",
                            "external_marks",
                            "total_marks",
                            "attendance_pct"
                        ]
                    ],
                    use_container_width=True
                )

                # Average marks
                average = student_data["total_marks"].mean()

                st.metric(
                    "Average Marks",
                    f"{average:.2f} / 100"
                )

                # Weakest subject
                weakest = student_data.loc[
                    student_data["total_marks"].idxmin()
                ]

                st.warning(
                    f"Weakest Subject: {weakest['subject']}"
                )

                # Performance chart
                st.subheader("📈 Subject Performance")

                st.bar_chart(
                    student_data.set_index("subject")["total_marks"]
                )

                # Groq AI Study Plan
                st.subheader("🤖 AI 4-Week Study Plan")

                if st.button("Generate AI Study Plan"):

                    if not api_key:
                        st.error("Please add your Groq API key in .env.")

                    else:
                        try:
                            client = Groq(api_key=api_key)

                            student_details = student_data[
                                [
                                    "subject",
                                    "internal_marks",
                                    "external_marks",
                                    "total_marks",
                                    "attendance_pct"
                                ]
                            ].to_dict(orient="records")

                            prompt = f"""
                            Create a personalized 4-week study plan.

                            Student: {selected_student}
                            Average marks: {average:.2f} out of 100
                            Weakest subject: {weakest['subject']}
                            Student marks: {student_details}

                            Return ONLY valid JSON in this format:
                            {{
                              "plan": [
                                {{
                                  "week": "Week 1",
                                  "focus_subject": "Subject name",
                                  "tasks": "Study tasks"
                                }},
                                {{
                                  "week": "Week 2",
                                  "focus_subject": "Subject name",
                                  "tasks": "Study tasks"
                                }},
                                {{
                                  "week": "Week 3",
                                  "focus_subject": "Subject name",
                                  "tasks": "Study tasks"
                                }},
                                {{
                                  "week": "Week 4",
                                  "focus_subject": "Subject name",
                                  "tasks": "Study tasks"
                                }}
                              ]
                            }}

                            Use the weakest subject as the main focus.
                            Give practical tasks for each week.
                            Do not invent marks, averages or percentages.
                            Do not include numerical performance claims.
                            """

                            with st.spinner(
                                "AI is preparing the study plan..."
                            ):
                                response = client.chat.completions.create(
                                    model="openai/gpt-oss-120b",
                                    messages=[
                                        {
                                            "role": "system",
                                            "content": (
                                                "You are a helpful student "
                                                "study planner. Return valid "
                                                "JSON only."
                                            )
                                        },
                                        {
                                            "role": "user",
                                            "content": prompt
                                        }
                                    ],
                                    temperature=0.3
                                )

                            ai_text = response.choices[0].message.content
                            plan_data = json.loads(ai_text)

                            plan = plan_data["plan"]

                            if (
                                not isinstance(plan, list)
                                or len(plan) != 4
                                or any(
                                    not isinstance(item, dict)
                                    or not all(
                                        key in item
                                        for key in [
                                            "week",
                                            "focus_subject",
                                            "tasks"
                                        ]
                                    )
                                    for item in plan
                                )
                            ):
                                st.error(
                                    "AI returned an invalid study plan. "
                                    "Please try again."
                                )

                            else:
                                plan_df = pd.DataFrame(plan)

                                st.success("AI Study Plan Generated!")

                                st.dataframe(
                                    plan_df,
                                    use_container_width=True
                                )

                                # Download study plan
                                csv_data = plan_df.to_csv(
                                    index=False
                                ).encode("utf-8")

                                st.download_button(
                                    label="📥 Download Study Plan",
                                    data=csv_data,
                                    file_name="student_study_plan.csv",
                                    mime="text/csv"
                                )

                        except json.JSONDecodeError:
                            st.error(
                                "AI response was not valid JSON. "
                                "Please try again."
                            )

                        except Exception as e:
                            st.error(f"Groq API error: {e}")

    except Exception as e:
        st.error(f"Unable to read CSV file: {e}")
