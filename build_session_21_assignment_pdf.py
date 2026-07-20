"""Build the Session 21 AIML assignment HTML/PDF with questions and answers."""

from __future__ import annotations

import html
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
HTML_FILE = ROOT / "session_21_aiml_assignment_solutions.html"
PDF_FILE = ROOT / "session_21_aiml_assignment_solutions.pdf"

STUDENT_DETAILS = {
    "project": "Assignment 21 Ford Car Price Predictor Streamlit App",
    "name": "Vaishnavi Dnyanoba Surnar",
    "github": "https://github.com/vaishnavisurnar/session21_ford_car_streamlit_app",
    "domain": "AI/ML",
    "college": "Zeal College Of Polytechnic Pune",
}

QUESTIONS = [
    (
        "Q1. Setup and Libraries",
        "Create a new Python file named app.py. Import streamlit, pandas, and joblib. Write comments explaining each library.",
        "The solution creates app.py and imports Streamlit for the web interface, pandas for DataFrame processing, and joblib for loading saved model objects. Clear inline comments are included beside each library import.",
    ),
    (
        "Q2. Loading Model and Preprocessing Objects",
        "Load LR_model.pkl, scaler.pkl, and columns.pkl using joblib.load(). Store them in model, scaler, and encoded_columns.",
        "The app uses a cached load_prediction_objects() function. It loads the trained model, StandardScaler, and encoded training columns once, then reuses them for all predictions.",
    ),
    (
        "Q3. Page Configuration",
        "Configure the page using st.set_page_config() with page_title as Ford Car Price Predictor and layout as centered.",
        "The page is configured with st.set_page_config(page_title=\"Ford Car Price Predictor\", layout=\"centered\"). The centered layout keeps the form readable and focused on laptop and desktop screens.",
    ),
    (
        "Q4. Title and Description",
        "Display a main title using st.title() and a short description using st.write().",
        "The app displays st.title(\"Ford Car Price Predictor\") and a short instruction line: Enter the car details below to predict its selling price.",
    ),
    (
        "Q5. Numerical Input Fields",
        "Create number inputs for year, mileage, tax, mpg, and engine size with suitable min, max, and default values.",
        "The form uses st.number_input() for all numeric model features. Each field has a realistic value range, such as year from 1990 to 2026 and mileage from 0 to 300000.",
    ),
    (
        "Q6. Categorical Input Using Dropdowns",
        "Create selectbox dropdowns for transmission and fuel type, and explain the advantage of selectbox.",
        "The app uses st.selectbox() for transmission and fuel type. Dropdowns prevent typing mistakes, keep categories consistent with training data, and make the app easier for users.",
    ),
    (
        "Q7. Text Input and Predict Button",
        "Take car model name using st.text_input() and create a Predict Price button using st.button().",
        "The app takes the model name through st.text_input(). A st.button() labelled Predict Price triggers preprocessing and prediction after the user enters the car details.",
    ),
    (
        "Q8. Creating Input DataFrame and Encoding",
        "When clicked, create a pandas DataFrame, perform one-hot encoding, and align columns with encoded_columns.",
        "The build_input_frame() function creates a one-row pandas DataFrame, applies pd.get_dummies(), and reindexes the encoded frame with encoded_columns using fill_value=0.",
    ),
    (
        "Q9. Feature Scaling and Prediction",
        "Scale numerical columns, predict using the loaded model, and display the predicted price with proper formatting.",
        "The app scales year, mileage, tax, mpg, and engineSize using the loaded scaler. It then calls model.predict() and displays the result through st.success() with two decimal places.",
    ),
    (
        "Q10. Mini Project - Complete Streamlit App",
        "Build the complete app by combining all steps with clean comments, error handling, layout, and local run command.",
        "The final app combines model loading, input collection, encoding, scaling, prediction, and error handling. It can be run locally with streamlit run app.py.",
    ),
]


def find_chrome() -> Path | None:
    """Return a local Chromium-based browser path when available."""
    candidates = [
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    ]
    return next((candidate for candidate in candidates if candidate.exists()), None)


def unlocked_pdf_target(path: Path) -> Path:
    """Return a writable PDF path, adding a suffix when an older PDF is open."""
    if not path.exists():
        return path
    try:
        path.unlink()
        return path
    except PermissionError:
        pass

    for index in range(1, 100):
        candidate = ROOT / f"session_21_aiml_assignment_solutions_{index}.pdf"
        if not candidate.exists():
            return candidate
        try:
            candidate.unlink()
            return candidate
        except PermissionError:
            continue
    return ROOT / "session_21_aiml_assignment_solutions_latest.pdf"


def build_html() -> None:
    """Create the printable HTML assignment document."""
    app_code = (ROOT / "app.py").read_text(encoding="utf-8").rstrip()
    question_sections = []

    for number, (title, question, answer) in enumerate(QUESTIONS, start=1):
        code_block = ""
        if number == 10:
            code_block = f"""
              <section class="answer-block">
                <h3>Complete app.py Code</h3>
                <pre>{html.escape(app_code)}</pre>
              </section>
            """

        article_class = "question long-question" if number == 10 else "question"
        question_sections.append(
            f"""
            <article class="{article_class}">
              <div class="question-heading">
                <span class="question-mark">{number}</span>
                <h2>{html.escape(title)}</h2>
              </div>
              <section class="prompt-block">
                <h3>Question</h3>
                <p>{html.escape(question)}</p>
              </section>
              <section class="solution-block">
                <h3>Answer</h3>
                <p>{html.escape(answer)}</p>
              </section>
              {code_block}
            </article>
            """
        )

    document = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Session 21 AIML Assignment Solutions</title>
  <style>
    @page {{
      size: A4;
      margin: 15mm 14mm;
    }}
    * {{
      box-sizing: border-box;
    }}
    body {{
      background: #f4f7fb;
      color: #172033;
      font-family: "Segoe UI", Arial, Helvetica, sans-serif;
      font-size: 14px;
      line-height: 1.5;
      margin: 0;
    }}
    .cover {{
      background: #ffffff;
      border: 1px solid #d7e0eb;
      border-radius: 10px;
      box-shadow: 0 10px 28px rgba(31, 42, 68, 0.09);
      min-height: 248mm;
      overflow: hidden;
      page-break-after: always;
      position: relative;
    }}
    .cover:before {{
      background: linear-gradient(135deg, #1f3a5f, #24736c 58%, #b7355c);
      content: "";
      display: block;
      height: 72px;
      width: 100%;
    }}
    .cover-content {{
      padding: 28px 30px 34px;
    }}
    .eyebrow {{
      color: #24736c;
      font-size: 12px;
      font-weight: 800;
      letter-spacing: 0;
      margin: 0 0 10px;
      text-transform: uppercase;
    }}
    h1 {{
      color: #13243d;
      font-size: 32px;
      line-height: 1.18;
      margin: 0 0 24px;
    }}
    .student-card {{
      background: #f8fafc;
      border: 1px solid #d8e0eb;
      border-left: 7px solid #24736c;
      border-radius: 8px;
      margin-bottom: 22px;
      padding: 16px 18px;
    }}
    .student-label {{
      color: #53627a;
      display: block;
      font-size: 11px;
      font-weight: 800;
      text-transform: uppercase;
    }}
    .student-name {{
      color: #13243d;
      display: block;
      font-size: 21px;
      font-weight: 800;
      margin-top: 3px;
    }}
    .student-subtitle {{
      color: #53627a;
      display: block;
      font-size: 13px;
      margin-top: 3px;
    }}
    .details-grid {{
      border: 1px solid #d8e0eb;
      border-radius: 8px;
      overflow: hidden;
    }}
    .detail-row {{
      display: grid;
      grid-template-columns: 150px 1fr;
    }}
    .detail-row + .detail-row {{
      border-top: 1px solid #d8e0eb;
    }}
    .detail-label {{
      background: #eef3f8;
      color: #40506b;
      font-weight: 800;
      padding: 10px 12px;
    }}
    .detail-value {{
      background: #ffffff;
      padding: 10px 12px;
      word-break: break-word;
    }}
    .summary-strip {{
      display: grid;
      gap: 12px;
      grid-template-columns: repeat(3, 1fr);
      margin-top: 22px;
    }}
    .summary-item {{
      background: #13243d;
      border-radius: 8px;
      color: #ffffff;
      padding: 14px;
      text-align: center;
    }}
    .summary-label {{
      display: block;
      font-size: 11px;
      font-weight: 800;
      opacity: 0.78;
      text-transform: uppercase;
    }}
    .summary-value {{
      display: block;
      font-size: 16px;
      font-weight: 800;
      margin-top: 4px;
    }}
    .app-preview {{
      border: 1px solid #d8e0eb;
      border-radius: 8px;
      margin-top: 22px;
      overflow: hidden;
    }}
    .app-preview-header {{
      background: #1f3a5f;
      color: #ffffff;
      font-weight: 800;
      padding: 9px 12px;
    }}
    .app-preview-body {{
      background: #fbfdfc;
      display: grid;
      gap: 8px;
      grid-template-columns: repeat(2, 1fr);
      padding: 12px;
    }}
    .field {{
      border: 1px solid #d8e0eb;
      border-radius: 6px;
      color: #40506b;
      padding: 8px 10px;
    }}
    .question {{
      background: #ffffff;
      border: 1px solid #d8e0eb;
      border-radius: 10px;
      box-shadow: 0 8px 22px rgba(31, 42, 68, 0.08);
      break-inside: avoid;
      margin-bottom: 12px;
      overflow: hidden;
      padding: 14px;
      page-break-inside: avoid;
    }}
    .long-question {{
      break-before: page;
      page-break-before: always;
    }}
    .question-heading {{
      align-items: center;
      border-bottom: 2px solid #e6edf5;
      display: flex;
      gap: 10px;
      margin: 0 0 10px;
      padding-bottom: 10px;
    }}
    .question-mark {{
      align-items: center;
      background: #24736c;
      border-radius: 50%;
      color: #ffffff;
      display: inline-flex;
      flex: 0 0 30px;
      font-size: 15px;
      font-weight: 800;
      height: 30px;
      justify-content: center;
      width: 30px;
    }}
    h2 {{
      color: #13243d;
      font-size: 18px;
      line-height: 1.25;
      margin: 0;
    }}
    h3 {{
      color: #ffffff;
      font-size: 13px;
      margin: 0;
      padding: 8px 12px;
    }}
    .prompt-block,
    .solution-block,
    .answer-block {{
      border-radius: 8px;
      margin-top: 8px;
      overflow: hidden;
    }}
    .prompt-block h3 {{
      background: #1f3a5f;
    }}
    .solution-block h3 {{
      background: #24736c;
    }}
    .answer-block h3 {{
      background: #b7355c;
    }}
    .prompt-block p,
    .solution-block p {{
      background: #fbfdfc;
      border: 1px solid #d8e0eb;
      border-top: 0;
      margin: 0;
      padding: 9px 11px;
    }}
    a {{
      color: #1f5f9f;
      text-decoration: none;
    }}
    pre {{
      background: #f8fafc;
      border: 1px solid #d8e0eb;
      border-top: 0;
      color: #111827;
      font-family: Consolas, "Courier New", monospace;
      font-size: 9.6px;
      line-height: 1.42;
      margin: 0;
      overflow-wrap: break-word;
      padding: 12px;
      white-space: pre-wrap;
      word-break: break-word;
    }}
  </style>
</head>
<body>
  <header class="cover">
    <div class="cover-content">
      <p class="eyebrow">AIML Assignment Submission</p>
      <h1>{html.escape(STUDENT_DETAILS["project"])}</h1>
      <div class="student-card">
        <span class="student-label">Submitted By</span>
        <span class="student-name">{html.escape(STUDENT_DETAILS["name"])}</span>
        <span class="student-subtitle">{html.escape(STUDENT_DETAILS["domain"])} | {html.escape(STUDENT_DETAILS["college"])}</span>
      </div>
      <div class="details-grid">
        <div class="detail-row">
          <div class="detail-label">Project</div>
          <div class="detail-value">{html.escape(STUDENT_DETAILS["project"])}</div>
        </div>
        <div class="detail-row">
          <div class="detail-label">Name</div>
          <div class="detail-value">{html.escape(STUDENT_DETAILS["name"])}</div>
        </div>
        <div class="detail-row">
          <div class="detail-label">GitHub Link</div>
          <div class="detail-value"><a href="{html.escape(STUDENT_DETAILS["github"])}">{html.escape(STUDENT_DETAILS["github"])}</a></div>
        </div>
        <div class="detail-row">
          <div class="detail-label">Domain</div>
          <div class="detail-value">{html.escape(STUDENT_DETAILS["domain"])}</div>
        </div>
        <div class="detail-row">
          <div class="detail-label">College Name</div>
          <div class="detail-value">{html.escape(STUDENT_DETAILS["college"])}</div>
        </div>
      </div>
      <div class="summary-strip">
        <div class="summary-item">
          <span class="summary-label">Session</span>
          <span class="summary-value">21</span>
        </div>
        <div class="summary-item">
          <span class="summary-label">Topic</span>
          <span class="summary-value">Streamlit App</span>
        </div>
        <div class="summary-item">
          <span class="summary-label">Questions</span>
          <span class="summary-value">10</span>
        </div>
      </div>
      <div class="app-preview">
        <div class="app-preview-header">Ford Car Price Predictor - App Layout</div>
        <div class="app-preview-body">
          <div class="field">Model Name: Fiesta</div>
          <div class="field">Year: 2018</div>
          <div class="field">Mileage: 25000</div>
          <div class="field">Transmission: Manual</div>
          <div class="field">Fuel Type: Petrol</div>
          <div class="field">Predict Price Button</div>
        </div>
      </div>
    </div>
  </header>
  {"".join(question_sections)}
</body>
</html>
"""
    HTML_FILE.write_text(document, encoding="utf-8")


def build_pdf() -> None:
    """Print the HTML file to PDF using headless Chrome or Edge."""
    browser = find_chrome()
    if browser is None:
        print("Created session_21_aiml_assignment_solutions.html")
        print("No Chrome/Edge executable was found, so PDF export was skipped.")
        return

    profile_dir = ROOT / ".chrome-html-pdf-profile"
    profile_dir.mkdir(exist_ok=True)
    pdf_target = unlocked_pdf_target(PDF_FILE)
    command = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--disable-crash-reporter",
        "--disable-background-networking",
        "--disable-extensions",
        "--no-first-run",
        "--no-default-browser-check",
        "--no-pdf-header-footer",
        f"--user-data-dir={profile_dir}",
        f"--print-to-pdf={pdf_target}",
        HTML_FILE.as_uri(),
    ]
    completed = subprocess.run(command, cwd=ROOT, check=False)
    print("Created session_21_aiml_assignment_solutions.html")
    if completed.returncode == 0 and pdf_target.exists():
        print(f"Created {pdf_target.name}")
    else:
        print("Browser HTML-to-PDF export failed.")


def main() -> None:
    build_html()
    build_pdf()


if __name__ == "__main__":
    main()
