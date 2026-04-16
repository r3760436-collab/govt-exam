import requests
from bs4 import BeautifulSoup
import re
import schedule
import time
from datetime import datetime
import sys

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
                for match in matches[:2]:
                    site_events.append({'type': event_type, 'info': ' '.join([str(m) for m in match])})
            
            events_list.append(f"\n{name}:")
            for ev in site_events:
                events_list.append(f"  {ev['type'].replace('_', ' ').title()}: {ev['info']}")
            
            time.sleep(1)
            
        except Exception as e:
            events_list.append(f"{name}: Error - {str(e)}")
    
    return events_list

def job():
    """Daily job."""
    print(f"\n=== Govt Exam Events - {datetime.now().strftime('%Y-%m-%d')} ===")
    events = scrape_exam_dates()
    for line in events:
        print(line)
    print("=== End ===\n")

if __name__ == "__main__":
    print("Govt Exam AI Agent started - Enhanced with form last, exam, result dates.")
    job()
    schedule.every().day.at("09:00").do(job)
    while True:
        schedule.run_pending()
        time.sleep(60)
