# 🔮 Astrology Data Manager

A fast, modern, and 100% offline desktop application built with Python and Tkinter for managing client astrology records stored in a structured JSON database.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![UI](https://img.shields.io/badge/GUI-Tkinter-emerald?logo=python)
![Database](https://img.shields.io/badge/Database-JSON-orange?logo=json)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

- 🔍 **Real-Time Live Search**: Dynamically filters client records as you type across Name, Date of Birth, Time of Birth, and Place of Birth.
- ➕ **Register New Clients**: Easily append new client records with automatic ID generation (`AST-0001+`) and instant JSON persistence.
- 🗑️ **Safe Client Deletion**: Delete client entries with confirmation dialogs to prevent accidental data loss.
- 📋 **Client Summary & Quick Copy**: View selected client info in a dedicated sidebar card with a one-click clipboard copy feature.
- 📊 **Interactive Table**: Sort records by clicking column headers with custom alternating row styling.
- 🚀 **One-Click Launchers**: Double-click `.vbs` or `.bat` files to open the desktop application without terminal windows.

---

## 📁 Repository Structure

```text
Astrology/
├── app.py                      # Main Tkinter desktop application
├── astrology_data.json         # Active JSON database containing client records
├── astrology_app.ico           # Application icon (multi-resolution)
├── Launch_Astrology_App.vbs    # Silent one-click Windows launcher
├── Launch_Astrology_App.bat    # Windows batch file launcher
├── requirements.txt            # Python environment specifications
└── README.md                   # Project documentation
```

---

## 🚀 Getting Started

### Prerequisites
- **Python 3.8+** installed on your system.
- Standard Python libraries (`tkinter`, `json`, `os`, `sys`) are used — no external package installations are required!

### How to Run

#### Method 1: Double-Click Launcher (Windows)
Simply double-click **`Launch_Astrology_App.vbs`** in your repository folder. This opens the app directly without showing a black command prompt terminal window.

#### Method 2: Command Line
Open your terminal in the project directory and run:
```bash
python app.py
```

---

## 🛠️ Data Format (`astrology_data.json`)

Client data is saved cleanly in JSON array format:

```json
[
    {
        "id": "AST-0001",
        "name": "Phaniraj M S",
        "dob": "19-03-1964",
        "tob": "11.50am",
        "pob": "Bangalore"
    }
]
```

---

## 📜 License

This project is open-source and free to use.
