#  Vaccination Management System

A **Python-based Vaccination Management System** that digitalizes the manual vaccine record process (commonly used in Pakistan).  
This project was built as a **semester project** and aims to replace **paper-based vaccination tracking** with a **secure, automated system**.

---

##  Problem
In many healthcare setups, vaccination records are still maintained manually on paper.  
This can cause:
- Lost or misplaced records  
- Difficulty in tracking due vaccines  
- Human errors  

##  Solution
This project provides a **digital vaccination management system** where:
- Parents can register and manage their children’s vaccination details.  
- Vaccines are displayed automatically based on the child’s **age**.  
- Admins can manage vaccine types and availability.  
- The system generates **HTML vaccination certificates**.  

---

## ✨ Features
- 🔐 Authentication system (Admin & Parent roles)  
- 🔑 Secure password hashing with `bcrypt`  
- 👨‍👩‍👧 Parents register children with full details (name, DOB, contact, email)  
- 📅 Vaccine schedule automatically calculated by child’s age  
- 🧑‍⚕️ Admin dashboard for managing vaccine data  
- 📝 HTML vaccination certificate generation  
- 💾 SQLite database integration  

---

## 🚀 How to Run

1. **Clone the repository**
   ```bash
   python -m pip install -r requirements.txt
python db_init.py
python app.py


🛠️ Tech Stack

Python 3.12

SQLite (database)

bcrypt (for authentication)

HTML (certificate generation)
   git clone https://github.com/amnaaurangzeb/Vaccination-management-system.git
   cd Vaccination-management-system
