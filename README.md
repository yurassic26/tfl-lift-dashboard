TfL Lift Reliability Dashboard

What is this project?

This is an interactive web application that analyses Transport for London (TfL) lift outage data. It helps users visualise which Tube stations have the least reliable lifts and allows them to investigate specific stations in detail.

How was it built?

I built this using Python, Polars (for fast data processing), and Streamlit (for the interactive web interface).

Key Challenges Solved

Wrong Dataset: I initially downloaded lift outage data instead of station coordinates. Instead of giving up, I pivoted the project to focus on infrastructure reliability.

Messy Data: The "Minutes Out of Service" column contained commas and hyphens. I used Polars to clean the text and safely convert it to numbers without crashing the app.

Windows Encoding: I fixed a Unicode error in the Windows terminal by forcing the standard output to use UTF-8.

How to run this app
Ensure you have Python installed.
Install the required libraries by typing: pip install polars streamlit
Run the app by typing: python -m streamlit run app.py
Save the file (Ctrl + S).