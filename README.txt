
=======================================================
  DEFENSE EQUIPMENT & INVENTORY MANAGEMENT SYSTEM
  Flask + MySQL (XAMPP) — Setup Guide
=======================================================

FOLDER STRUCTURE:
-----------------
defense_app/
├── app.py                  ← Flask backend (all routes)
├── requirements.txt        ← Python packages
├── setup_database.sql      ← Run this in phpMyAdmin FIRST
└── templates/
    ├── base.html           ← Main layout + sidebar
    ├── dashboard.html      ← Home page with stats
    ├── units.html / unit_form.html
    ├── equipment.html / equipment_form.html
    ├── maintenance.html / maintenance_form.html
    ├── procurement.html / procurement_form.html
    ├── deployment.html / deployment_form.html
    ├── personnel.html / personnel_form.html
    ├── audit.html
    └── error.html

=======================================================
STEP 1 — Start XAMPP
=======================================================
- Open XAMPP Control Panel
- Start Apache
- Start MySQL

=======================================================
STEP 2 — Setup Database
=======================================================
- Open browser → http://localhost/phpmyadmin
- Click "New" → Create database named: defense_inventory
- Click on defense_inventory → go to "SQL" tab
- Open setup_database.sql, copy ALL content, paste & Run
- You will see 8 tables + sample data created

=======================================================
STEP 3 — Install Python packages
=======================================================
Open CMD / Terminal inside defense_app folder:

    pip install flask mysql-connector-python

=======================================================
STEP 4 — Run the App
=======================================================
In CMD inside defense_app folder:

    python app.py

You will see:
    * Running on http://127.0.0.1:5000

=======================================================
STEP 5 — Open in Browser
=======================================================
    http://127.0.0.1:5000

=======================================================
PAGES AVAILABLE:
=======================================================
/               → Dashboard (stats overview)
/units          → Manage Units
/personnel      → Manage Personnel
/equipment      → Equipment Tracker
/maintenance    → Maintenance Records
/procurement    → Procurement Log
/deployment     → Deployment Tracking
/audit          → Audit Log

=======================================================
TROUBLESHOOTING:
=======================================================
- "Can't connect to MySQL" → Make sure XAMPP MySQL is ON
- "Database not found"     → Run setup_database.sql again
- "Module not found"       → Run: pip install flask mysql-connector-python
- Password error           → If your MySQL has a password,
                             edit app.py line 11: password='your_password'

=======================================================
