import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from typing import Dict, Any, List
from utils import Patient

def apply_theme():
    """Applies custom CSS for modern hospital dashboard theming."""
    st.markdown("""
        <style>
        .reportview-container .main .block-container {
            padding-top: 2rem;
            padding-right: 2rem;
            padding-left: 2rem;
            padding-bottom: 2rem;
        }
        h1, h2, h3 {
            color: #1a365d;
            font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
            font-weight: 700;
        }
        .metric-card {
            background-color: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
            transition: transform 0.2s ease, box-shadow 0.2s ease;
            text-align: center;
            border: 1px solid #e2e8f0;
        }
        .metric-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 10px 15px rgba(0, 0, 0, 0.1);
        }
        .metric-value {
            font-size: 28px;
            font-weight: 800;
            color: #2b6cb0;
            margin: 10px 0;
        }
        .metric-title {
            font-size: 14px;
            color: #4a5568;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }
        .status-critical {
            color: #e53e3e;
            font-weight: bold;
        }
        .status-allocated {
            color: #38a169;
            font-weight: bold;
        }
        .status-rejected {
            color: #a0aec0;
            font-weight: bold;
        }
        </style>
    """, unsafe_allow_html=True)

def render_metric_card(title: str, value: str, subtitle: str = ""):
    """Renders a custom styled metric card."""
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-title">{title}</div>
            <div class="metric-value">{value}</div>
            <div style="font-size:12px; color:#718096;">{subtitle}</div>
        </div>
    """, unsafe_allow_html=True)

def plot_utilization(bed_util: float, staff_util: float):
    """Plots resource utilization using a bar chart for beds and pie chart for staff."""
    col1, col2 = st.columns(2)
    
    with col1:
        # Bar Chart for Beds
        fig_bed = go.Figure(data=[
            go.Bar(name='Used', x=['Beds'], y=[bed_util], marker_color='#3182ce'),
            go.Bar(name='Available', x=['Beds'], y=[100 - bed_util], marker_color='#e2e8f0')
        ])
        fig_bed.update_layout(
            barmode='stack', 
            title='Bed Utilization (%)',
            template='plotly_white',
            margin=dict(l=20, r=20, t=40, b=20),
            height=300
        )
        st.plotly_chart(fig_bed, use_container_width=True)
        
    with col2:
        # Pie Chart for Staff
        fig_staff = go.Figure(data=[
            go.Pie(labels=['Allocated', 'Idle'], 
                   values=[staff_util, max(0, 100 - staff_util)],
                   hole=0.4,
                   marker_colors=['#38a169', '#e2e8f0'])
        ])
        fig_staff.update_layout(
            title='Staff Allocation',
            template='plotly_white',
            margin=dict(l=20, r=20, t=40, b=20),
            height=300
        )
        st.plotly_chart(fig_staff, use_container_width=True)

def plot_algorithm_comparison(dp_res: Dict[str, Any], greedy_res: Dict[str, Any]):
    """Plots a comparison between DP and Greedy algorithms."""
    categories = ['Total Benefit', 'Beds Used (%)', 'Staff Used (%)']
    dp_vals = [dp_res['total_benefit'], dp_res['bed_utilization'], dp_res['staff_utilization']]
    greedy_vals = [greedy_res['total_benefit'], greedy_res['bed_utilization'], greedy_res['staff_utilization']]
    
    fig = go.Figure()
    fig.add_trace(go.Bar(x=categories, y=dp_vals, name='DP (Optimal)', marker_color='#2b6cb0'))
    fig.add_trace(go.Bar(x=categories, y=greedy_vals, name='Greedy (Heuristic)', marker_color='#ed8936'))
    
    fig.update_layout(
        title="Algorithm Performance Comparison",
        barmode='group',
        template='plotly_white',
        yaxis_title="Value / Percentage",
        margin=dict(l=20, r=20, t=40, b=20)
    )
    st.plotly_chart(fig, use_container_width=True)

def render_patient_list(patients: List[Patient], status: str):
    """Renders a styled list of patients."""
    if not patients:
        st.info(f"No {status.lower()} patients.")
        return
        
    for p in patients:
        severity_class = 'status-critical' if p.severity == 'Critical' else ''
        status_color = '#c6f6d5' if status == 'Allocated' else '#fed7d7'
        status_text_color = '#22543d' if status == 'Allocated' else '#9b2c2c'
        
        st.markdown(f"""
            <div style="padding: 10px; margin-bottom: 10px; border-radius: 5px; background-color: {status_color}; color: {status_text_color}; border-left: 4px solid {status_text_color};">
                <strong>{p.id}</strong> ({p.patient_type}) - 
                Severity: <span class="{severity_class}">{p.severity}</span> | 
                Req: {p.bed_req} Bed, {p.staff_req} Staff | 
                Benefit: {p.benefit}
            </div>
        """, unsafe_allow_html=True)
