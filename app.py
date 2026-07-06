{% extends 'layout.html' %}
{% block header %}Allocation History{% endblock %}

{% block content %}
<div class="card">
    <div class="card-header d-flex justify-content-between align-items-center">
        <span>Previous Runs</span>
        <span class="badge bg-secondary">{{ logs|length }} Total Logs</span>
    </div>
    <div class="card-body">
        {% if logs %}
        <div class="table-responsive">
            <table class="table table-hover">
                <thead class="table-light">
                    <tr>
                        <th>Timestamp</th>
                        <th>Total Patients</th>
                        <th>Beds Available</th>
                        <th>Allocated</th>
                        <th>Total Priority Score</th>
                    </tr>
                </thead>
                <tbody>
                    {% for log in logs %}
                    <tr>
                        <td>{{ log.timestamp }}</td>
                        <td>{{ log.total_patients }}</td>
                        <td>{{ log.beds_available }}</td>
                        <td><span class="badge bg-success">{{ log.selected_patients }}</span></td>
                        <td><strong>{{ log.total_priority_score }}</strong></td>
                    </tr>
                    {% endfor %}
                </tbody>
            </table>
        </div>
        {% else %}
        <div class="text-center py-5">
            <i class="fas fa-history fa-3x text-light mb-3"></i>
            <p class="text-muted">No allocation history found. Run an allocation to see logs here.</p>
        </div>
        {% endif %}
    </div>
</div>
{% endblock %}