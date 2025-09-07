from auth import signup, login
from models import add_child, get_children, get_vaccines, record_vaccine, get_child, get_appointments, book_appointment
from scheduler import due_vaccines
from datetime import datetime

def main():
    print("Welcome to Smart Vaccination System")
    while True:
        print("\n[1] Login")
        print("[2] Signup")
        print("[0] Exit")
        choice = input("Choose: ")
        if choice == '2':
            u = input("Username: ")
            p = input("Password: ")
            r = input("Role (admin/parent): ")
            if signup(u, p, r):
                print("Signed up!")
            else:
                print("Signup failed.")
        elif choice == '1':
            u = input("Username: ")
            p = input("Password: ")
            user = login(u, p)
            if not user:
                print("Invalid login.")
                continue
            uid = user['id']
            role = user['role']
            if role == 'parent':
                parent_menu(uid)
            else:
                admin_menu(u)
        elif choice == '0':
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid option.")


def parent_menu(uid):
    while True:
        print("\nParent Menu:")
        print("[1] Add Child  [2] View My Children  [3] View Due Vaccines  [4] View Appointments  [0] Logout")
        c = input("Choose: ")
        if c == '1':
            name = input("Child Name: ")
            dob = input("DOB (YYYY-MM-DD): ")
            add_child(uid, name, dob)
        elif c == '2':
            for ch in get_children(uid):
                print(ch)
        elif c == '3':
            for cid, name, dob in get_children(uid):
                due = due_vaccines(dob, cid)
                age_years = (datetime.now().year - datetime.fromisoformat(dob).year)
                if due:
                    next_date = datetime.now().date()
                    print(f"{name} (Age {age_years}): Due -> {due}\n  Suggested appointment: {next_date}")
                else:
                    print(f"{name} (Age {age_years}): ✅ All vaccines completed!")
        elif c == '4':
            for cid, name, dob in get_children(uid):
                print(f"\nAppointments for {name}:")
                appts = get_appointments(cid)
                if appts:
                    for vid, date in appts:
                        vname = next(v[1] for v in get_vaccines() if v[0] == vid)
                        print(f"  • {vname} on {date}")
                else:
                    print("  No appointments booked.")
        elif c == '0':
            break

def admin_menu(admin_user):
    while True:
        print("\nAdmin Menu:")
        print("[1] View Vaccines  [2] Record Vaccination  [3] Book Appointment  [0] Logout")
        c = input("Choose: ")
        if c == '1':
            for v in get_vaccines():
                print(v)
        elif c == '2':
            cid = int(input("Child ID: "))
            vid = int(input("Vaccine ID: "))
            date = input("Date Given (YYYY-MM-DD): ")
            record_vaccine(cid, vid, date)
            child = get_child(cid)
            vname = next(v[1] for v in get_vaccines() if v[0] == vid)

            # TXT Certificate
            txt = f"certificate_child{cid}_vaccine{vid}.txt"
            with open(txt, 'w') as f:
                f.write(f"Vaccination Certificate\nChild: {child[2]} (DOB: {child[3]})\nVaccine: {vname}\nDate: {date}\nAdmin: {admin_user}\n")

            # Enhanced HTML Certificate
            html = f"certificate_child{cid}_vaccine{vid}.html"
            with open(html, 'w') as f:
                f.write(f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Vaccination Certificate</title>
  <style>
    body {{
      font-family: 'Segoe UI', sans-serif;
      margin: 0;
      padding: 0;
    
     background-image: url('my_background.png');

      background-size: cover;
      color: #333;
    }}
    .certificate {{
      background: rgba(255, 255, 255, 0.9);
      margin: 50px auto;
      padding: 30px;
      border: 4px solid #4CAF50;
      border-radius: 12px;
      width: 750px;
      box-shadow: 0 0 20px rgba(0,0,0,0.2);
    }}
    .logo {{
      text-align: center;
    }}
    .logo img {{
      width: 150px;
      margin-bottom: 20px;
    }}
    .title {{
      text-align: center;
      font-size: 32px;
      font-weight: bold;
      color: #2b7a78;
      margin-bottom: 30px;
    }}
    .content p {{
      font-size: 20px;
      line-height: 1.6;
      margin-bottom: 12px;
    }}
    .signature {{
      margin-top: 40px;
      display: flex;
      justify-content: space-between;
      padding: 0 50px;
    }}
    .sig-line {{
      border-top: 1px solid #333;
      width: 200px;
      text-align: center;
      font-size: 16px;
      margin-top: 10px;
    }}
    .footer {{
      text-align: center;
      font-size: 14px;
      color: gray;
      margin-top: 40px;
    }}
  </style>
</head>
<body>
  <div class="certificate">
    <div class="logo">
      <img src="logo.png" alt="Vaccination Logo">
    </div>
    <div class="title">SMART VACCINATION SYSTEM</div>
    <div class="content">
      <p><strong>Child Name:</strong> {child[2]}</p>
      <p><strong>Date of Birth:</strong> {child[3]}</p>
      <p><strong>Vaccine Given:</strong> {vname}</p>
      <p><strong>Date Administered:</strong> {date}</p>
      <p><strong>Authorized By:</strong> {admin_user}</p>
    </div>
    <div class="signature">
      <div>
        <div class="sig-line">Doctor's Signature</div>
      </div>
      <div>
        <div class="sig-line">Parent's Signature</div>
      </div>
    </div>
    <div class="footer">Certificate generated by Smart Vaccination System © 2025</div>
  </div>
</body>
</html>""")
            print(f"✅ Saved:\n • {txt}\n • {html}")
        elif c == '3':
            cid = int(input("Child ID: "))
            vid = int(input("Vaccine ID: "))
            date = input("Appointment Date (YYYY-MM-DD): ")
            book_appointment(cid, vid, date)
            print("✅ Appointment booked.")
        elif c == '0':
            break

if __name__ == "__main__":
    main()
