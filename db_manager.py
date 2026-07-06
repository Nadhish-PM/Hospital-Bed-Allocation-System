<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ title | default('Hospital Allocation System') }}</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap" rel="stylesheet">
</head>

<body>
    <div class="d-flex">
        <!-- Sidebar -->
        <nav id="sidebar" class="d-flex flex-column">
            <div class="sidebar-header text-center">
                <i class="fas fa-hospital-user fa-2x mb-2"></i>
                <h5 class="mb-0">HARS Web</h5>
                <small>Pandemic Allocation</small>
            </div>

            <ul class="list-unstyled components">
                <li class="{{ 'active' if request.path == '/dashboard' or request.path == '/' }}">
                    <a href="{{ url_for('dashboard') }}"><i class="fas fa-chart-line me-2"></i> Dashboard</a>
                </li>
                <li class="{{ 'active' if request.path == '/patients' }}">
                    <a href="{{ url_for('patients_page') }}"><i class="fas fa-users-medical me-2"></i> Patient Mgmt</a>
                </li>
                <li class="{{ 'active' if request.path == '/allocate' }}">
                    <a href="{{ url_for('allocate_page') }}"><i class="fas fa-microchip me-2"></i> Run Allocation</a>
                </li>
                <li class="{{ 'active' if request.path == '/analytics' }}">
                    <a href="{{ url_for('analytics') }}"><i class="fas fa-analytics me-2"></i> Analytics</a>
                </li>
                <li class="{{ 'active' if request.path == '/history' }}">
                    <a href="{{ url_for('history') }}"><i class="fas fa-history me-2"></i> History Logs</a>
                </li>
            </ul>

            <div class="mt-auto p-3 border-top border-secondary">
                <small class="text-white-50">v1.2.0 | Stable</small>
            </div>
        </nav>

        <!-- Main Content -->
        <div class="content-area overflow-auto" style="max-height: 100vh;">
            <header class="d-flex justify-content-between align-items-center mb-4">
                <h2>{% block header %}{% endblock %}</h2>
                <div class="user-meta">
                    <span class="badge bg-light text-dark border"><i class="fas fa-calendar me-1"></i> {{ now |
                        default('Feb 26, 2026') }}</span>
                    <span class="badge bg-primary ms-2"><i class="fas fa-shield-virus me-1"></i> Admin Console</span>
                </div>
            </header>

            {% block content %}{% endblock %}
        </div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    {% block scripts %}{% endblock %}
</body>

</html>