from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)
app.secret_key = 'defense_secret_key_2025'

# ─── DATABASE CONNECTION ───
def get_db():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='',        # XAMPP default is empty password
        database='defense_inventory'
    )

def query_db(sql, args=(), fetch=True):
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(sql, args)
    if fetch:
        result = cursor.fetchall()
        conn.close()
        return result
    else:
        conn.commit()
        last_id = cursor.lastrowid
        conn.close()
        return last_id

# ─── HOME / DASHBOARD ───
@app.route('/')
def dashboard():
    try:
        units      = query_db("SELECT COUNT(*) AS cnt FROM UNIT")[0]['cnt']
        equipment  = query_db("SELECT COUNT(*) AS cnt FROM EQUIPMENT")[0]['cnt']
        active     = query_db("SELECT COUNT(*) AS cnt FROM EQUIPMENT WHERE status='Active'")[0]['cnt']
        maint      = query_db("SELECT COUNT(*) AS cnt FROM MAINTENANCE")[0]['cnt']
        procure    = query_db("SELECT COUNT(*) AS cnt FROM PROCUREMENT")[0]['cnt']
        deploy     = query_db("SELECT COUNT(*) AS cnt FROM DEPLOYMENT WHERE end_date IS NULL")[0]['cnt']
        recent_eq  = query_db("""
            SELECT E.equip_name, E.equip_type, E.status, U.unit_name
            FROM EQUIPMENT E JOIN UNIT U ON E.unit_id=U.unit_id
            ORDER BY E.equip_id DESC LIMIT 5
        """)
        recent_ma  = query_db("""
            SELECT M.maint_date, M.maint_type, M.status, E.equip_name
            FROM MAINTENANCE M JOIN EQUIPMENT E ON M.equip_id=E.equip_id
            ORDER BY M.maint_id DESC LIMIT 5
        """)
        stats = dict(units=units, equipment=equipment, active=active,
                     maint=maint, procure=procure, deploy=deploy)
        return render_template('dashboard.html', stats=stats,
                               recent_eq=recent_eq, recent_ma=recent_ma)
    except Error as e:
        return render_template('error.html', error=str(e))

# ══════════════════════════
# UNITS
# ══════════════════════════
@app.route('/units')
def units():
    rows = query_db("SELECT * FROM UNIT ORDER BY unit_id DESC")
    return render_template('units.html', units=rows)

@app.route('/units/add', methods=['GET','POST'])
def add_unit():
    if request.method == 'POST':
        query_db(
            "INSERT INTO UNIT (unit_name, location, branch, commanding_officer) VALUES (%s,%s,%s,%s)",
            (request.form['unit_name'], request.form['location'],
             request.form['branch'], request.form['commanding_officer']),
            fetch=False
        )
        flash('Unit added successfully!', 'success')
        return redirect(url_for('units'))
    return render_template('unit_form.html', unit=None)

@app.route('/units/edit/<int:uid>', methods=['GET','POST'])
def edit_unit(uid):
    if request.method == 'POST':
        query_db(
            "UPDATE UNIT SET unit_name=%s, location=%s, branch=%s, commanding_officer=%s WHERE unit_id=%s",
            (request.form['unit_name'], request.form['location'],
             request.form['branch'], request.form['commanding_officer'], uid),
            fetch=False
        )
        flash('Unit updated!', 'success')
        return redirect(url_for('units'))
    unit = query_db("SELECT * FROM UNIT WHERE unit_id=%s", (uid,))[0]
    return render_template('unit_form.html', unit=unit)

@app.route('/units/delete/<int:uid>')
def delete_unit(uid):
    query_db("DELETE FROM UNIT WHERE unit_id=%s", (uid,), fetch=False)
    flash('Unit deleted!', 'danger')
    return redirect(url_for('units'))

# ══════════════════════════
# EQUIPMENT
# ══════════════════════════
@app.route('/equipment')
def equipment():
    rows = query_db("""
        SELECT E.*, U.unit_name FROM EQUIPMENT E
        JOIN UNIT U ON E.unit_id=U.unit_id
        ORDER BY E.equip_id DESC
    """)
    return render_template('equipment.html', equipment=rows)

@app.route('/equipment/add', methods=['GET','POST'])
def add_equipment():
    units = query_db("SELECT unit_id, unit_name FROM UNIT")
    if request.method == 'POST':
        query_db(
            "INSERT INTO EQUIPMENT (equip_name, equip_type, serial_no, status, unit_id) VALUES (%s,%s,%s,%s,%s)",
            (request.form['equip_name'], request.form['equip_type'],
             request.form['serial_no'], request.form['status'], request.form['unit_id']),
            fetch=False
        )
        flash('Equipment added successfully!', 'success')
        return redirect(url_for('equipment'))
    return render_template('equipment_form.html', equip=None, units=units)

@app.route('/equipment/edit/<int:eid>', methods=['GET','POST'])
def edit_equipment(eid):
    units = query_db("SELECT unit_id, unit_name FROM UNIT")
    if request.method == 'POST':
        query_db(
            "UPDATE EQUIPMENT SET equip_name=%s, equip_type=%s, serial_no=%s, status=%s, unit_id=%s WHERE equip_id=%s",
            (request.form['equip_name'], request.form['equip_type'],
             request.form['serial_no'], request.form['status'],
             request.form['unit_id'], eid),
            fetch=False
        )
        flash('Equipment updated!', 'success')
        return redirect(url_for('equipment'))
    equip = query_db("SELECT * FROM EQUIPMENT WHERE equip_id=%s", (eid,))[0]
    return render_template('equipment_form.html', equip=equip, units=units)

@app.route('/equipment/delete/<int:eid>')
def delete_equipment(eid):
    query_db("DELETE FROM EQUIPMENT WHERE equip_id=%s", (eid,), fetch=False)
    flash('Equipment deleted!', 'danger')
    return redirect(url_for('equipment'))

# ══════════════════════════
# MAINTENANCE
# ══════════════════════════
@app.route('/maintenance')
def maintenance():
    rows = query_db("""
        SELECT M.*, E.equip_name FROM MAINTENANCE M
        JOIN EQUIPMENT E ON M.equip_id=E.equip_id
        ORDER BY M.maint_id DESC
    """)
    return render_template('maintenance.html', records=rows)

@app.route('/maintenance/add', methods=['GET','POST'])
def add_maintenance():
    equips = query_db("SELECT equip_id, equip_name FROM EQUIPMENT")
    if request.method == 'POST':
        query_db(
            "INSERT INTO MAINTENANCE (equip_id, maint_date, maint_type, technician, cost, status) VALUES (%s,%s,%s,%s,%s,%s)",
            (request.form['equip_id'], request.form['maint_date'],
             request.form['maint_type'], request.form['technician'],
             request.form['cost'], request.form['status']),
            fetch=False
        )
        flash('Maintenance record added!', 'success')
        return redirect(url_for('maintenance'))
    return render_template('maintenance_form.html', record=None, equips=equips)

@app.route('/maintenance/delete/<int:mid>')
def delete_maintenance(mid):
    query_db("DELETE FROM MAINTENANCE WHERE maint_id=%s", (mid,), fetch=False)
    flash('Record deleted!', 'danger')
    return redirect(url_for('maintenance'))

# ══════════════════════════
# PROCUREMENT
# ══════════════════════════
@app.route('/procurement')
def procurement():
    rows = query_db("""
        SELECT P.*, E.equip_name FROM PROCUREMENT P
        JOIN EQUIPMENT E ON P.equip_id=E.equip_id
        ORDER BY P.proc_id DESC
    """)
    return render_template('procurement.html', records=rows)

@app.route('/procurement/add', methods=['GET','POST'])
def add_procurement():
    equips = query_db("SELECT equip_id, equip_name FROM EQUIPMENT")
    if request.method == 'POST':
        qty   = int(request.form['quantity'])
        ucost = float(request.form['unit_cost'])
        total = qty * ucost
        query_db(
            "INSERT INTO PROCUREMENT (equip_id, vendor_name, proc_date, quantity, unit_cost, total_cost) VALUES (%s,%s,%s,%s,%s,%s)",
            (request.form['equip_id'], request.form['vendor_name'],
             request.form['proc_date'], qty, ucost, total),
            fetch=False
        )
        flash('Procurement record added!', 'success')
        return redirect(url_for('procurement'))
    return render_template('procurement_form.html', record=None, equips=equips)

@app.route('/procurement/delete/<int:pid>')
def delete_procurement(pid):
    query_db("DELETE FROM PROCUREMENT WHERE proc_id=%s", (pid,), fetch=False)
    flash('Record deleted!', 'danger')
    return redirect(url_for('procurement'))

# ══════════════════════════
# DEPLOYMENT
# ══════════════════════════
@app.route('/deployment')
def deployment():
    rows = query_db("""
        SELECT D.*, E.equip_name FROM DEPLOYMENT D
        JOIN EQUIPMENT E ON D.equip_id=E.equip_id
        ORDER BY D.deploy_id DESC
    """)
    return render_template('deployment.html', records=rows)

@app.route('/deployment/add', methods=['GET','POST'])
def add_deployment():
    equips = query_db("SELECT equip_id, equip_name FROM EQUIPMENT")
    if request.method == 'POST':
        end_date = request.form['end_date'] or None
        query_db(
            "INSERT INTO DEPLOYMENT (equip_id, location, start_date, end_date, mission_name) VALUES (%s,%s,%s,%s,%s)",
            (request.form['equip_id'], request.form['location'],
             request.form['start_date'], end_date, request.form['mission_name']),
            fetch=False
        )
        flash('Deployment record added!', 'success')
        return redirect(url_for('deployment'))
    return render_template('deployment_form.html', record=None, equips=equips)

@app.route('/deployment/delete/<int:did>')
def delete_deployment(did):
    query_db("DELETE FROM DEPLOYMENT WHERE deploy_id=%s", (did,), fetch=False)
    flash('Record deleted!', 'danger')
    return redirect(url_for('deployment'))

# ══════════════════════════
# AUDIT LOG
# ══════════════════════════
@app.route('/audit')
def audit():
    rows = query_db("""
        SELECT A.*, E.equip_name FROM AUDIT_LOG A
        JOIN EQUIPMENT E ON A.equip_id=E.equip_id
        ORDER BY A.log_id DESC LIMIT 100
    """)
    return render_template('audit.html', logs=rows)

# ══════════════════════════
# PERSONNEL
# ══════════════════════════
@app.route('/personnel')
def personnel():
    rows = query_db("""
        SELECT P.*, U.unit_name FROM PERSONNEL P
        JOIN UNIT U ON P.unit_id=U.unit_id
        ORDER BY P.personnel_id DESC
    """)
    return render_template('personnel.html', personnel=rows)

@app.route('/personnel/add', methods=['GET','POST'])
def add_personnel():
    units = query_db("SELECT unit_id, unit_name FROM UNIT")
    if request.method == 'POST':
        query_db(
            "INSERT INTO PERSONNEL (full_name, rank, designation, unit_id) VALUES (%s,%s,%s,%s)",
            (request.form['full_name'], request.form['rank'],
             request.form['designation'], request.form['unit_id']),
            fetch=False
        )
        flash('Personnel added!', 'success')
        return redirect(url_for('personnel'))
    return render_template('personnel_form.html', person=None, units=units)

@app.route('/personnel/delete/<int:pid>')
def delete_personnel(pid):
    query_db("DELETE FROM PERSONNEL WHERE personnel_id=%s", (pid,), fetch=False)
    flash('Personnel deleted!', 'danger')
    return redirect(url_for('personnel'))

if __name__ == '__main__':
    app.run(debug=True)
