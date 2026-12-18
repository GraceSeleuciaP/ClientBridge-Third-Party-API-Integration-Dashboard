# ClientBridge – Third-Party API Integration Dashboard

## Project Overview

ClientBridge is a Python-based internal dashboard developed as part of Week 2 of my Remote Forward Deployed Engineer Internship at SkillMe.

The application integrates a third-party weather API to retrieve and display weather information for multiple destinations. It is designed to make destination management easier through configuration files, without requiring changes to the application code.

The project focuses on reliable API integration, configuration validation, error handling, and building a user-friendly dashboard.

## Key Features

- **Third-Party API Integration:** Uses the Open-Meteo API to retrieve weather information.
- **Configuration-Driven Design:** Manage tracked destinations through a JSON configuration file.
- **Configuration Validation:** Validates configuration data before processing.
- **Error Handling:** Handles API failures and invalid destination entries gracefully.
- **Retry Mechanism:** Implements retries for temporary API failures.
- **Destination-Level Failure Isolation:** One failed destination does not interrupt the entire dashboard.
- **Interactive Dashboard:** Displays weather information through a Streamlit interface.
- **Unit Testing:** Includes automated tests to verify application functionality.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive dashboard |
| Open-Meteo API | Weather data integration |
| REST API | External data communication |
| JSON | Configuration management |
| Unittest | Automated testing |

## Project Structure

```text
ClientBridge/
│
├── app.py
├── config.json
├── requirements.txt
├── README.md
│
├── tests/
│   └── (automated test files)
│
└── (supporting application modules)
```

## Getting Started

### Prerequisites

- Python 3.10 or newer
- pip
- Git

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd ClientBridge
```

### 3. Create a Virtual Environment

**Windows PowerShell:**

```powershell
py -3.14 -m venv .venv
```

### 4. Activate the Virtual Environment

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 6. Run Unit Tests

```bash
python -m unittest discover -s tests -v
```

### 7. Launch the Dashboard

```bash
streamlit run app.py
```

The dashboard should be available at:

`http://localhost:8501`

## API Information

This project uses the [Open-Meteo API](https://open-meteo.com/), which provides weather forecast data.

The application retrieves weather information for configured destinations and displays the results through the dashboard.

## Learning Outcomes

Through this project, I gained practical experience in:

- Integrating third-party REST APIs into Python applications.
- Designing configuration-driven applications.
- Validating JSON configuration data.
- Implementing error handling and retry mechanisms.
- Managing partial failures in multi-destination applications.
- Building interactive dashboards with Streamlit.
- Writing automated unit tests.

## Project Context

**Program:** Remote Forward Deployed Engineer Internship

**Organization:** SkillMe

**Milestone:** Week 2

**Project:** ClientBridge – Third-Party API Integration Dashboard

---

Developed as part of my journey in software engineering and hands-on application development. 🚀
