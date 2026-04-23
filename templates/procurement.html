{% extends "base.html" %}
{% block title %} — Procurement{% endblock %}
{% block page_title %}Procurement Records{% endblock %}
{% block content %}
<div class="card">
  <div class="card-header">
    <span class="card-title"><i class="fa-solid fa-box-open" style="color:var(--accent2);margin-right:8px"></i>Procurement Log</span>
    <a href="{{ url_for('add_procurement') }}" class="btn btn-primary"><i class="fa-solid fa-plus"></i> Add Record</a>
  </div>
  {% if records %}
  <div class="table-wrap">
    <table>
      <thead><tr><th>#</th><th>Equipment</th><th>Vendor</th><th>Date</th><th>Qty</th><th>Unit Cost (₹)</th><th>Total (₹)</th><th>Action</th></tr></thead>
      <tbody>
        {% for p in records %}
        <tr>
          <td style="font-family:var(--mono);color:var(--muted)">{{ p.proc_id }}</td>
          <td style="font-weight:600;color:#fff">{{ p.equip_name }}</td>
          <td>{{ p.vendor_name }}</td>
          <td style="font-family:var(--mono);font-size:12px">{{ p.proc_date }}</td>
          <td style="font-family:var(--mono)">{{ p.quantity }}</td>
          <td style="font-family:var(--mono)">{{ "%.2f"|format(p.unit_cost) }}</td>
          <td style="font-family:var(--mono);color:var(--accent)">{{ "%.2f"|format(p.total_cost) }}</td>
          <td>
            <a href="{{ url_for('delete_procurement', pid=p.proc_id) }}" class="btn btn-danger"
               onclick="return confirm('Delete this record?')"><i class="fa-solid fa-trash"></i></a>
          </td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
  {% else %}
  <div class="empty"><i class="fa-solid fa-box-open"></i>No procurement records yet.</div>
  {% endif %}
</div>
{% endblock %}
