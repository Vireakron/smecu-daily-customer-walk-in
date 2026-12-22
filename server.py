import json
import os
import socket
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

DATA_FILE = "entries_data.json"
HTML_FILE = "cms-customer-walkin.html"
PORT = 8000

INITIAL_DATA = [
    {"id": 1, "date": "2026-12-02", "time": "09:00", "customerType": "ថ្មី", "businessName": "មិនទាន់មាន", "rep": "ខេន ឈី", "phone": "015 663356", "businessType": "ផលិតសាប៊ូ", "service": "សាកសួរព័ត៌មាន", "channel": "មកផ្ទាល់", "referral": "មិត្តភក្តិ"},
    {"id": 2, "date": "2026-12-04", "time": "10:15", "customerType": "ថ្មី", "businessName": "មិនទាន់មាន", "rep": "ឈាន សំណាង", "phone": "076 7676787", "businessType": "ផលិតផលសាប៊ូនិងគ្រឿងសំអាង", "service": "សាកសួរព័ត៌មាន", "channel": "មកផ្ទាល់", "referral": "ក្រុមការងារ"},
    {"id": 3, "date": "2026-12-07", "time": "08:45", "customerType": "ថ្មី", "businessName": "មិនទាន់មាន", "rep": "ម៉ៅ ប៊ុនលាង", "phone": "095 232493", "businessType": "ផលិតសាប៊ូ", "service": "សាកសួរព័ត៌មាន", "channel": "មកផ្ទាល់", "referral": ""},
    {"id": 4, "date": "2026-12-07", "time": "10:30", "customerType": "ថ្មី", "businessName": "ខេអេស អាកាស្យាយ ភាលែត", "rep": "ពៅ សុគន្ធា", "phone": "017 969696", "businessType": "សិប្បកម្មជីវម៉ាស", "service": "សាកសួរព័ត៌មាន", "channel": "មកផ្ទាល់", "referral": "ក្រសួងឧស្សាហកម្ម"},
    {"id": 5, "date": "2026-12-07", "time": "14:20", "customerType": "ថ្មី", "businessName": "-", "rep": "ភោគ រតនា", "phone": "088 5085593", "businessType": "ពាណិជ្ជកម្ម", "service": "សាកសួរព័ត៌មាន", "channel": "មកផ្ទាល់", "referral": ""},
    {"id": 6, "date": "2026-12-08", "time": "09:30", "customerType": "ថ្មី", "businessName": "មិនទាន់មាន", "rep": "អាន ណូរ៉ា", "phone": "069 356575", "businessType": "ថែរក្សាសម្ផស្ស", "service": "សាកសួរព័ត៌មាន", "channel": "មកផ្ទាល់", "referral": "ក្រសួងសុខាភិបាល"},
    {"id": 7, "date": "2026-12-08", "time": "15:00", "customerType": "ថ្មី", "businessName": "-", "rep": "-", "phone": "087 946882", "businessType": "គ្រឿងសម្អាង", "service": "សាកសួរព័ត៌មាន", "channel": "ទូរសព្ទ", "referral": "វេបសាយ SME"},
    {"id": 8, "date": "2026-12-09", "time": "09:10", "customerType": "ថ្មី", "businessName": "សាប៊ូ KOMA", "rep": "-", "phone": "089 766300", "businessType": "ផលិតសាប៊ូ", "service": "សាកសួរព័ត៌មាន", "channel": "មកផ្ទាល់", "referral": "ហ្វេសប៊ុក"},
    {"id": 9, "date": "2026-12-09", "time": "14:00", "customerType": "ថ្មី", "businessName": "-", "rep": "-", "phone": "012 888648", "businessType": "ផលិតផលដែកពត់និងលូ", "service": "សាកសួរព័ត៌មាន", "channel": "ទូរសព្ទ", "referral": "វេបសាយ SME"},
    {"id": 10, "date": "2026-12-10", "time": "08:50", "customerType": "ថ្មី", "businessName": "Best Consumer Products(Cambodia) Co.LTD", "rep": "គី សុខលី", "phone": "085 664490", "businessType": "ផលិតសាប៊ូ", "service": "សាកសួរព័ត៌មាន", "channel": "មកផ្ទាល់", "referral": "ហ្វេសប៊ុកផេក"},
    {"id": 11, "date": "2026-12-10", "time": "10:40", "customerType": "ថ្មី", "businessName": "-", "rep": "-", "phone": "096 685435", "businessType": "ផលិតផលអំបិល", "service": "សាកសួរព័ត៌មាន", "channel": "ទូរសព្ទ", "referral": "ក្រសួងឧស្សាហកម្ម"},
    {"id": 12, "date": "2026-12-10", "time": "13:45", "customerType": "ថ្មី", "businessName": "-", "rep": "សុឺម តុលា", "phone": "087 367272", "businessType": "គ្រឿងសម្អាងនាំចូល", "service": "សាកសួរព័ត៌មាន", "channel": "មកផ្ទាល់", "referral": "ហ្វេសប៊ុកសម្តេចធិបតី"},
    {"id": 13, "date": "2026-12-10", "time": "15:20", "customerType": "ថ្មី", "businessName": "-", "rep": "-", "phone": "-", "businessType": "ផ្សេងៗ", "service": "ចុះបញ្ជី", "channel": "ប្រើប្រព័ន្ធខ្លួនឯង", "referral": "ចុះបម្រុងនាមករណ៍ទុក"},
    {"id": 14, "date": "2026-12-11", "time": "11:00", "customerType": "ថ្មី", "businessName": "-", "rep": "ចាន់ សុគន្ធ (Agency)", "phone": "-", "businessType": "ផ្សេងៗ", "service": "សាកសួរព័ត៌មាន", "channel": "មកផ្ទាល់", "referral": "អនុក្រឹត្យនិងវីដេអូសម្តេចធិបតី"},
    {"id": 15, "date": "2026-12-15", "time": "09:20", "customerType": "ថ្មី", "businessName": "-", "rep": "សួង សុវណ្ណារ៉ា", "phone": "012 294343", "businessType": "ហ្វមលាងមុខនិងទឹកប្រទាលកន្ទុយក្រពើ", "service": "សាកសួរព័ត៌មាន", "channel": "មកផ្ទាល់", "referral": "ហ្វេសប៊ុកសម្តេចធិបតី"},
    {"id": 16, "date": "2026-12-15", "time": "14:15", "customerType": "ថ្មី", "businessName": "SP Trading", "rep": "-", "phone": "096 6689199", "businessType": "បើកភោជនីយដ្ឋាន", "service": "សាកសួរព័ត៌មាន", "channel": "មកផ្ទាល់", "referral": "មិត្តរួមការងារ"},
    {"id": 17, "date": "2026-12-16", "time": "09:00", "customerType": "ថ្មី", "businessName": "មិនទាន់មាន", "rep": "-", "phone": "087 459180", "businessType": "ចុះកម្មសិទ្ធិបញ្ញា", "service": "សាកសួរព័ត៌មាន", "channel": "ទូរសព្ទ", "referral": "ហ្វេសប៊ុក"},
    {"id": 18, "date": "2026-12-16", "time": "11:10", "customerType": "ថ្មី", "businessName": "មិនទាន់មាន", "rep": "រតនះ", "phone": "096 389 9998", "businessType": "ផលិតសាប៊ូ", "service": "សាកសួរព័ត៌មាន", "channel": "ទូរសព្ទ", "referral": "វេបសាយ SME"},
    {"id": 19, "date": "2026-12-16", "time": "15:30", "customerType": "ថ្មី", "businessName": "សាប៊ូ CTS", "rep": "-", "phone": "061 657632", "businessType": "ផលិតសាប៊ូ", "service": "សាកសួរព័ត៌មាន", "channel": "ទូរសព្ទ", "referral": "ហ្វេសប៊ុក"},
]


def ensure_data_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(INITIAL_DATA, f, ensure_ascii=False, indent=2)


class CRMHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/" or self.path.startswith("/?"):
            self.path = "/" + HTML_FILE
            return super().do_GET()

        if self.path == "/api/entries":
            ensure_data_file()
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = f.read().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return

        return super().do_GET()

    def do_POST(self):
        if self.path == "/api/entries":
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length).decode("utf-8")
            entries = json.loads(body)
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(entries, f, ensure_ascii=False, indent=2)
            resp = b'{"ok": true}'
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(resp)))
            self.end_headers()
            self.wfile.write(resp)
            return

        self.send_error(404)


def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "localhost"


if __name__ == "__main__":
    ensure_data_file()
    ip = get_local_ip()
    print(f"CRM Walk-in Server running:")
    print(f"  Local:      http://localhost:{PORT}")
    print(f"  Office LAN: http://{ip}:{PORT}")
    print(f"  Front-Desk: http://{ip}:{PORT}/?role=entry  (PIN: 1111)")
    print(f"  Manager:    http://{ip}:{PORT}/?role=manager (PIN: 8888)")
    ThreadingHTTPServer(("0.0.0.0", PORT), CRMHandler).serve_forever()
