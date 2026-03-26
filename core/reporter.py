import json
from rich import print

def generate_report(results):
    with open("report.json", "w") as f:
        json.dump(results, f, indent=4)

    # HTML
    html = """
    <html>
    <head>
        <title>API Test Report</title>
        <style>
            body { font-family: Arial; }
            .pass { color: green; }
            .fail { color: red; }
        </style>
    </head>
    <body>
        <h1>API Test Report</h1>
        <table border="1" cellpadding="10">
            <tr>
                <th>Name</th>
                <th>Status</th>
                <th>Latency</th>
                <th>Retries</th>
            </tr>
    """

    for r in results:
        status_class = "pass" if r["success"] else "fail"
        status_text = "PASS" if r["success"] else "FAIL"

        html += f"""
        <tr>
            <td>{r['name']}</td>
            <td class="{status_class}">{status_text}</td>
            <td>{r['latency']}</td>
            <td>{r['retries']}</td>
        </tr>
        """

    html += "</table></body></html>"

    with open("report.html", "w") as f:
        f.write(html)

    print("\nReport generated:report.html")
    
    print("\n=== RESULTS ===")
    for r in results:
        status = "PASS" if r["success"] else "FAIL"
        print(f"{status} | {r['name']} | {r['status_code']} | {r['latency']}s")

    print("\nReport saved to report.json")