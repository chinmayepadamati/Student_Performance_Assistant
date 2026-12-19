# Student Performance Insight Assistant

## 🚀 Live Demo

[Click here to use Student Performance Assistant](https://studentperformanceassistant-ury8iq6wm6vorayvxhannm.streamlit.app/)

## Project Overview

The Student Performance Insight Assistant is an AI-powered application that analyzes student marks and generates personalized study plans.

## Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- LLM: openai/gpt-oss-120b

## Features

- Upload student marks using CSV files.
- Validate uploaded data.
- Calculate total marks.
- Calculate class average for each subject.
- Identify a student's weakest subject.
- Display student performance charts.
- Generate personalized 4-week AI study plans.
- Download study plans as CSV files.

## Project Structure

- `app.py` - Main application
- `data/` - Student marks dataset
- `prompts/` - AI prompt file
- `requirements.txt` - Required Python libraries
- `.env.example` - API key configuration example

## How to Run

1. Install Python.
2. Install required packages:

   ```bash
   pip install -r requirements.txt
   ```

3. Add your Groq API key in the `.env` file.
4. Run the application:

   ```bash
   streamlit run app.py
   ```

## Responsible AI

- Numerical calculations are performed using Pandas.
- AI generates study recommendations using student performance data.
- Generated study plans should be manually verified.

## Testing

The application is tested with valid CSV files, empty files, invalid columns, missing marks, student selection, performance analysis, AI study plan generation, and CSV download.

## Author

Student Performance Insight Assistant Project
