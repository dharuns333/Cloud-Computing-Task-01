# ☁️ Cloud Computing Internship – Task 1

## Design Architecture – Demo Web Deployment (Simulated)

### 📌 Project Overview
This project focuses on designing a test architecture for a simulated demo web deployment as part of a Cloud Computing Internship.

The objective is to understand system architecture, identity boundaries, storage boundaries, network boundaries, and Python-based input validation.

### 🎯 Objectives
- Design a test architecture.
- Understand identity, storage, and network boundaries.
- Work with CSV and JSON input files.
- Perform data validation using Python.
- Document assumptions, decisions, and limitations.

### 🏗️ Architecture Diagram

![Architecture Diagram](Design_Architecture-1/architecture_diagram.png)

### 🛠️ Technologies Used
- Python 3.15
- Pandas
- Visual Studio Code
- CSV
- JSON
- Git and GitHub

### 📂 Project Structure

```text
Design_Architecture-1/
│
├── architecture_diagram.png
├── dataset_summary.txt
├── data_dictionary.csv
├── mock-input.json
├── original_practice_data.csv
├── working_output.csv
├── validate_task1.py
├── validation-results.csv
├── validation_log.txt
├── task1_report.docx
└── README.md
```

### ⚙️ How to Run

**1. Clone the repository**

```bash
git clone https://github.com/dharuns333/Cloud-Computing-Task-01.git
```

**2. Open the project folder**

```bash
cd Design_Architecture-1
```

**3. Install dependencies**

```bash
py -m pip install pandas
```

**4. Execute the Python program**

```bash
py validate_task1.py
```

### 🧪 Validation Results

| Test Case | Description | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty input | PASS |
| T03 | Constraint violation | PASS |

All three validation test cases passed successfully.

### 📊 Input Dataset

The supplied practice dataset contains:
- 24 records
- 5 fields
- Component
- Environment
- Requests
- Storage (GB)
- Unit Cost

### 💡 Key Learnings
- Understanding basic cloud architecture.
- Designing identity, storage, and network boundaries.
- Python data validation.
- Handling CSV and JSON files.
- Testing normal, empty, and invalid inputs.
- Technical documentation and GitHub project management.

### ⚠️ Assumptions and Limitations
- This is a simulated practice project.
- No real cloud infrastructure was deployed.
- No production accounts or credentials were used.
- The supplied fictional practice data was retained.

### 👨‍💻 Author
**Dharun S**

Cloud Computing Intern

---

⭐ Thank you for visiting my project!  

