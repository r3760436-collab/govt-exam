import requests
from bs4 import BeautifulSoup
import re
import time
from flask import Flask, jsonify, render_template_string
from datetime import datetime

app = Flask(__name__)

def scrape_exam_dates():
    """Enhanced scrape for form last, exam, result dates etc."""
    sources = {
        'Jagran Josh Exams': 'https://www.jagranjosh.com/exams',
        'SSC Official': 'https://ssc.gov.in/',
        'UPSC Exams': 'https://upsc.gov.in/examinations/active-exams',
        'IBPS': 'https://www.ibps.in/',
        'Adda247': 'https://www.adda247.com/exams/',
        'Career Power': 'https://www.careerpower.in/upcoming-government-exams.html'
    }
    
    events_list = []
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
    
    event_patterns = {
        'form_last': r'(last date|application end|form closes|apply online.*till|last to apply).*?(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
        'form_start': r'(form open|application start|apply online.*from).*?(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
        'exam_date': r'(exam date|written exam|prelims|mains|test date).*?(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
        'result_date': r'(result|score card|merit list).*?(declared|release).*?(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
        'admit_card': r'(admit card).*?(download|release).*?(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
        'notification': r'(notification).*?(date|released).*?(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})',
        'answer_key': r'(answer key).*?(release|out).*?(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})'
    }
    
    for name, url in sources.items():
        site_events = []
        try:
            resp = requests.get(url, headers=headers, timeout=10, verify=False)
            soup = BeautifulSoup(resp.text, 'html.parser')
            text = soup.get_text()
            
            for event_type, pattern in event_patterns.items():
                matches = re.findall(pattern, text, re.IGNORECASE | re.DOTALL)
                for match in matches[:2]:  # Top 2 per type
                    site_events.append({'type': event_type, 'info': ' '.join([str(m) for m in match])})
            
            if site_events:
                events_list.append({'site': name, 'events': site_events, 'status': 'Found'})
            else:
                events_list.append({'site': name, 'events': [], 'status': 'None'})
            
            time.sleep(1)
            
        except Exception as e:
            events_list.append({'site': name, 'events': [], 'status': 'Error', 'error': str(e)})
    
    return events_list

TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
<title>Govt Exam Form Dates Agent - Enhanced</title>
<style>
body { font-family: Arial, sans-serif; max-width: 1000px; margin: 0 auto; padding: 20px; background: #f4f4f4; }
h1 { color: #2c3e50; text-align: center; }
button { background: #3498db; color: white; border: none; padding: 12px 24px; border-radius: 5px; cursor: pointer; font-size: 16px; margin: 10px auto; display: block; }
.site-card { background: white; margin: 15px 0; padding: 20px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
.site-card h3 { margin: 0 0 10px; color: #34495e; }
.event { background: #ecf0f1; margin: 8px 0; padding: 10px; border-radius: 4px; border-left: 4px solid #3498db; }
.found { border-left-color: #27ae60; }
.error { border-left-color: #e74c3c; }
.none { border-left-color: #f39c12; }
#date { text-align: center; color: #7f8c8d; font-style: italic; }
</style>
</head>
<body>
<h1>Govt Exam Form Dates Agent - Form Last, Exam, Result Dates</h1>
<button onclick="fetchDates()">Refresh</button>
<div id="date"></div>
<div id="dates-container"></div>
<script>
async function fetchDates() {
  try {
    const resp = await fetch('/api/dates');
    const data = await resp.json();
    document.getElementById('date').textContent = `Updated: ${data.date}`;
    const container = document.getElementById('dates-container');
    container.innerHTML = '';
    data.sites.forEach(site => {
      const siteDiv = document.createElement('div');
      siteDiv.className = `site-card ${site.status.toLowerCase()}`;
      siteDiv.innerHTML = `<h3>${site.site}</h3>`;
      if (site.events && site.events.length > 0) {
        site.events.forEach(event => {
          const eventDiv = document.createElement('div');
          eventDiv.className = 'event';
          eventDiv.innerHTML = `<strong>${event.type.replace('_', ' ').toUpperCase()}:</strong> ${event.info}`;
          siteDiv.appendChild(eventDiv);
        });
      } else {
        siteDiv.innerHTML += '<p>No events found.</p>';
      }
      container.appendChild(siteDiv);
    });
  } catch(e) {
    document.getElementById('dates-container').innerHTML = '<p>Error loading.</p>';
  }
}
fetchDates();
</script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(TEMPLATE)

@app.route('/api/dates')
def api_dates():
    return jsonify({'date': datetime.now().strftime('%Y-%m-%d'), 'sites': scrape_exam_dates()})

if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
