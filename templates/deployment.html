{% extends "base.html" %}
{% block title %} — Deployment{% endblock %}
{% block page_title %}Deployment Tracking{% endblock %}
{% block content %}
<div class="card">
  <div class="card-header">
    <span class="card-title"><i class="fa-solid fa-location-dot" style="color:var(--accent);margin-right:8px"></i>Deployment Records</span>
    <a href="{{ url_for('add_deployment') }}" class="btn btn-primary"><i class="fa-solid fa-plus"></i> Add Deployment</a>
  </div>
  {% if records %}
  <div class="table-wrap">
    <table>
      <thead><tr><th>#</th><th>Equipment</th><th>Location</th><th>Mission</th><th>Start</th><th>End</th><th>Status</th><th>Action</th></tr></thead>
      <tbody>
        {% for d in records %}
        <tr>
          <td style="font-family:var(--mono);color:var(--muted)">{{ d.deploy_id }}</td>
          <td style="font-weight:600;color:#fff">{{ d.equip_name }}</td>
          <td>{{ d.location }}</td>
          <td style="color:var(--muted)">{{ d.mission_name or '—' }}</td>
          <td style="font-family:var(--mono);font-size:12px">{{ d.start_date }}</td>
          <td style="font-family:var(--mono);font-size:12px">{{ d.end_date or '—' }}</td>
          <td>
            {% if not d.end_date %}<span class="badge badge-ongoing">Ongoing</span>
            {% else %}<span class="badge badge-complete">Completed</span>{% endif %}
          </td>
          <td>
            <a href="{{ url_for('delete_deployment', did=d.deploy_id) }}" class="btn btn-danger"
               onclick="return confirm('Delete this record?')"><i class="fa-solid fa-trash"></i></a>
          </td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </div>
  {% else %}
  <div class="empty"><i class="fa-solid fa-location-dot"></i>No deployment records yet.</div>
  {% endif %}
</div>
{% endblock %}
