{% extends 'layout.html' %}
{% block header %}Command Center{% endblock %}

{% block content %}
<div class="row g-4 mb-4">
    <div class="col">
        <div class="card stat-card border-0 shadow-sm">
            <div class="stat-label">Total Patients</div>
            <div class="stat-value">{{ patients }}</div>
            <div class="small text-muted">Registered in system</div>
        </div>
    </div>
    <div class="col">
        <div class="card stat-card border-0 shadow-sm">
            <div class="stat-label">Available Beds</div>
            <div class="stat-value text-primary">{{ available_beds }}</div>
            <div class="small text-muted">Current capacity</div>
        </div>
    </div>
    <div class="col">
        <div class="card stat-card border-0 shadow-sm">
            <div class="stat-label">Available Staff</div>
            <div class="stat-value text-info">{{ available_staff }}</div>
            <div class="small text-muted">Current personnel</div>
        </div>
    </div>
    <div class="col">
        <div class="card stat-card border-0 shadow-sm">
            <div class="stat-label">Allocated</div>
            <div class="stat-value text-success">{{ allocated }}</div>
            <div class="small text-muted">Patients treated</div>
        </div>
    </div>
    <div class="col">
        <div class="card stat-card border-0 shadow-sm">
            <div class="stat-label">Pending</div>
            <div class="stat-value text-warning">{{ pending }}</div>
            <div class="small text-muted">Awaiting allocation</div>
        </div>
    </div>
</div>

<div class="row g-4">
    <div class="col-md-8">
        <div class="card border-0 shadow-sm">
            <div class="card-header bg-white font-weight-bold">Bed Utilization & Priority Analysis</div>
            <div class="card-body">
                <canvas id="utilizationChart" height="150"></canvas>
            </div>
        </div>
    </div>
    <div class="col-md-4">
        <div class="card border-0 shadow-sm h-100">
            <div class="card-header bg-white font-weight-bold">Severity Distribution</div>
            <div class="card-body">
                <canvas id="severityChart"></canvas>
            </div>
        </div>
    </div>
</div>

{% endblock %}

{% block scripts %}
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<script>
    // Mock data for demonstration - in production, these would be passed from Flask
    const ctxUtil = document.getElementById('utilizationChart').getContext('2d');
    new Chart(ctxUtil, {
        type: 'bar',
        data: {
            labels: ['Emergency', 'ICU', 'General', 'Isolation'],
            datasets: [{
                label: 'Beds Allocated',
                data: [{{ allocated * 0.4 }}, {{ allocated * 0.2 }}, {{ allocated * 0.3 }}, {{ allocated * 0.1 }}],
        backgroundColor: 'rgba(43, 108, 176, 0.7)',
        borderRadius: 5
            }]
        },
        options: {
        responsive: true,
        plugins: { legend: { display: false } }
    }
    });

    const ctxSev = document.getElementById('severityChart').getContext('2d');
    new Chart(ctxSev, {
        type: 'doughnut',
        data: {
            labels: ['Critical', 'High', 'Moderate', 'Low'],
            datasets: [{
                data: [
                    {{ severity_counts.critical }},
            {{ severity_counts.high }},
                    {{ severity_counts.moderate }},
        {{ severity_counts.low }}
                ],
        backgroundColor: ['#e53e3e', '#ed8936', '#ecc94b', '#48bb78']
            }]
        }
    });
</script>
{% endblock %}