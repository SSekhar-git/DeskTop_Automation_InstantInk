from utils import REPORT

def generate_report(path="automation_report.html"):
    html = "<html><body><h2>Automation Report</h2><table border='1'>"
    for d, s in REPORT:
        html += f"<tr><td>{d}</td><td>{s}</td></tr>"
    html += "</table></body></html>"
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Report created: {path}")
