# 🧾 Expense Tracker  

A simple **Python-based Expense Tracker** with a **Tkinter GUI** that allows users to:  
- Add and categorize their expenses  
- View a detailed summary  
- Visualize spending with a **pie chart**  

---

## 🚀 Features  
- Add expenses with **amount, category, and notes**  
- Predefined categories (Food, Transport, Shopping, Bills, Entertainment, Other)  
- View summary of expenses in a separate window  
- **Pie chart visualization** of spending distribution using Matplotlib  
- Stores sample data in `expenses.json`  

---

## 📂 Project Structure  
```
├── et.py                  # Main Expense Tracker application (GUI)
├── tempCodeRunnerFile.py  # Temporary runner file (duplicate of main code)
├── expenses.json          # Sample expenses data
└── README.md              # Project documentation
```

---

## ⚙️ Requirements  
Make sure you have Python installed (>= 3.8). Install dependencies:  

```bash
pip install matplotlib
```

Tkinter comes pre-installed with Python, but if not, install it via your OS package manager.  

---

## ▶️ Usage  
1. Clone this repository:  
   ```bash
   git clone https://github.com/your-username/expense-tracker.git
   cd expense-tracker
   ```
2. Run the application:  
   ```bash
   python et.py
   ```
3. Enter amount, select category, and optionally add a note.  
4. Click **Add Expense** to save.  
5. Click **Show Summary** to view category-wise totals and pie chart.  

---

## 📊 Example Data (`expenses.json`)  
```json
[
  {
    "date": "2025-09-14",
    "description": "cloths",
    "category": "Shopping",
    "amount": 4567.0
  },
  {
    "date": "2025-09-14",
    "description": "piles",
    "category": "Healthcare",
    "amount": 876654.0
  }
]
```

---

## 🖼️ Screenshots (Optional)  
- Main input window  
- Expense summary window  
- Pie chart visualization  

---

## 🔮 Future Improvements  
- Save expenses automatically into `expenses.json`  
- Export summary as PDF/Excel  
- Add monthly budget tracking  
- Dark mode UI  

---

## 📜 License  
This project is open-source under the **MIT License**.  
