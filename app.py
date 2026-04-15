from flask import Flask, render_template_string, jsonify
import os
from datetime import datetime
import threading
import webbrowser
import time

app = Flask(__name__)

# إنشاء مجلد الضحية والملفات الوهمية
VICTIM_DIR = "victim_files"
os.makedirs(VICTIM_DIR, exist_ok=True)
os.makedirs(f"{VICTIM_DIR}/صور", exist_ok=True)
os.makedirs(f"{VICTIM_DIR}/مستندات", exist_ok=True)

# إنشاء ملف كلمات مرور وهمي
passwords_file = f"{VICTIM_DIR}/كلمات_مرور.txt"
if not os.path.exists(passwords_file):
    with open(passwords_file, "w", encoding="utf-8") as f:
        f.write("""[حسابات مهمة]
Facebook: user@example.com:Pass123!@#
Gmail: user@gmail.com:MySecretP@ss
PayPal: user@paypal.com:PayPal2024!
Instagram: @user:InstaPass#
Binance: crypto_trader:BinanceSecret123

[بطاقات ائتمان]
Visa: **** **** **** 4242 | CVV: *** | Exp: 12/26
Mastercard: **** **** **** 8888 | CVV: *** | Exp: 08/25
""")

# صفحة التصيد (الضحية)
PHISHING_PAGE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <title>Samsung Smart Switch - تحديث أمني</title>
    <style>
        body { font-family: 'Segoe UI', Arial, sans-serif; background: #f7f7f7; display: flex; justify-content: center; align-items: center; min-height: 100vh; margin: 0; padding: 20px; }
        .card { background: white; border-radius: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.1); width: 100%; max-width: 520px; padding: 40px 30px; text-align: center; border-top: 6px solid #1428a0; }
        .samsung-logo span { font-size: 38px; font-weight: 700; color: #1428a0; }
        h2 { color: #000; font-size: 28px; margin: 20px 0; }
        .promo-box { background: linear-gradient(135deg, #1428a0 0%, #3b5be6 100%); color: white; padding: 20px; border-radius: 16px; margin: 25px 0; }
        .prize { font-size: 34px; font-weight: bold; margin: 15px 0; }
        .warning { background: #fff3cd; border: 1px solid #ffecb5; border-radius: 12px; padding: 18px; margin: 25px 0; color: #856404; text-align: right; }
        .btn { background: #1428a0; color: white; border: none; border-radius: 40px; padding: 16px 30px; font-size: 20px; font-weight: bold; cursor: pointer; width: 100%; }
        .footer { margin-top: 30px; color: #999; font-size: 12px; }
    </style>
</head>
<body>
<div class="card" id="mainCard">
    <div class="samsung-logo"><span>SAMSUNG</span></div>
    <div id="phase1">
        <div class="promo-box">
            <h3>🎉 تهانينا! لقد تم اختيارك</h3>
            <div class="prize">Galaxy S25 Ultra</div>
            <p>أنت مؤهل للمشاركة في السحب على هاتف Galaxy S25 Ultra الجديد.</p>
        </div>
        <div class="warning">
            <strong>🔒 متطلب أمني:</strong> للدخول في السحب وضمان أمان جهازك، يجب تحديث Samsung Smart Switch إلى أحدث إصدار أمني.
        </div>
        <p style="color: #666; margin: 20px 0;">الإصدار المطلوب: 4.3.24012.1 (تحديث أمني عاجل)</p>
        <button class="btn" onclick="startUpdate()">تنزيل التحديث والدخول في السحب</button>
        <div class="footer">© 1995-2026 Samsung. جميع الحقوق محفوظة.</div>
    </div>
</div>
<script>
function startUpdate() {
    fetch('/infected', {method: 'POST'});
    document.getElementById('phase1').innerHTML = '<h2>✅ تم التحديث بنجاح</h2><p>لقد اكتمل التحديث الأمني. أنت الآن مسجل في السحب على هاتف Galaxy S25 Ultra. سنقوم بالاتصال بك قريباً.</p><div class="footer">شكراً لاستخدامك Samsung Smart Switch.</div>';
}
</script>
</body>
</html>
"""

# لوحة تحكم المخترق (C2)
C2_PANEL = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta http-equiv="refresh" content="5">
    <title>AsyncRAT C2 - لوحة التحكم</title>
    <style>
        body { background: #0a0a0a; color: #00ff41; font-family: 'Courier New', monospace; padding: 20px; }
        h1 { color: #ff4444; border-bottom: 1px solid #ff4444; padding-bottom: 10px; }
        .victim-card { background: #1a1a1a; border: 1px solid #00ff41; border-radius: 8px; padding: 20px; margin: 20px 0; }
        .section { margin: 20px 0; }
        .section-title { color: #ffaa00; margin-bottom: 10px; font-size: 18px; }
        .password-box { background: #0c0c0c; padding: 15px; border-radius: 6px; white-space: pre-wrap; font-family: monospace; color: #ffaa00; }
        .status { color: #00ff00; }
        .empty { color: #666; text-align: center; padding: 30px; }
    </style>
</head>
<body>
    <h1>👻 AsyncRAT C2 - لوحة تحكم المخترق</h1>
    <p>الضحايا المتصلون: <span class="status">● نشط</span> | آخر تحديث: {{ timestamp }}</p>
    
    {% if infected %}
    <div class="victim-card">
        <h2 style="color: #ff5555;">[ الضحية 1 ] - DESKTOP-7F3A8C2 (Windows 11)</h2>
        <p>IP: 192.168.1.105 | الجلسة: نشطة</p>
        
        <div class="section">
            <div class="section-title">📁 مستكشف الملفات</div>
            <div style="background: #0c0c0c; padding: 15px; border-radius: 6px;">
                <div>📁 صور <a href="/browse/صور" style="color: #00ff41; margin-right: 20px;">[فتح]</a></div>
                <div>📁 مستندات <a href="/browse/مستندات" style="color: #00ff41; margin-right: 20px;">[فتح]</a></div>
                <div>📄 كلمات_مرور.txt <a href="/view/كلمات_مرور.txt" style="color: #00ff41; margin-right: 20px;">[عرض]</a></div>
            </div>
        </div>
        
        <div class="section">
            <div class="section-title">🔑 كلمات المرور المسروقة</div>
            <div class="password-box">{{ passwords }}</div>
        </div>
        
        <div class="section">
            <div class="section-title">🎮 إجراءات سريعة</div>
            <button onclick="alert('تم التقاط لقطة شاشة (محاكاة)')" style="background: #333; color: #0f0; border: 1px solid #0f0; padding: 8px 16px; margin: 5px; cursor: pointer;">📸 التقاط شاشة</button>
            <button onclick="alert('تم تفعيل الكاميرا (محاكاة)')" style="background: #333; color: #0f0; border: 1px solid #0f0; padding: 8px 16px; margin: 5px; cursor: pointer;">📷 تفعيل الكاميرا</button>
        </div>
    </div>
    {% else %}
    <div class="empty">
        <p>⏳ في انتظار اتصال الضحايا...</p>
        <p style="color: #666;">عندما يفتح الضحية رابط التحميل ويثبت "التحديث"، ستظهر بياناته هنا.</p>
    </div>
    {% endif %}
</body>
</html>
"""

infected_flag = False

@app.route('/')
def index():
    return render_template_string(PHISHING_PAGE)

@app.route('/infected', methods=['POST'])
def infected():
    global infected_flag
    infected_flag = True
    return jsonify({"status": "ok"})

@app.route('/c2')
def c2_panel():
    passwords = ""
    if infected_flag:
        if os.path.exists(f"{VICTIM_DIR}/كلمات_مرور.txt"):
            with open(f"{VICTIM_DIR}/كلمات_مرور.txt", "r", encoding="utf-8") as f:
                passwords = f.read()
    return render_template_string(C2_PANEL, timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"), infected=infected_flag, passwords=passwords)

@app.route('/browse/<path:folder>')
def browse_folder(folder):
    folder_path = os.path.join(VICTIM_DIR, folder)
    files = os.listdir(folder_path)
    html = f"<h1>📁 {folder}</h1><a href='/c2'>← العودة</a><hr>"
    for f in files:
        html += f"<div>📄 {f} <a href='/view/{folder}/{f}'>[عرض]</a></div>"
    return html

@app.route('/view/<path:filepath>')
def view_file(filepath):
    full_path = os.path.join(VICTIM_DIR, filepath)
    with open(full_path, "r", encoding="utf-8") as f:
        content = f.read()
    return f"<pre>{content}</pre><a href='/c2'>← العودة</a>"

def open_browser():
    time.sleep(1)
    webbrowser.open('http://localhost:5000/c2')

if __name__ == '__main__':
    print("=" * 50)
    print("👻 AsyncRAT Educational Simulation")
    print("=" * 50)
    print("لوحة تحكم المخترق: http://localhost:5000/c2")
    print("صفحة الضحية: http://localhost:5000")
    print("=" * 50)
    threading.Thread(target=open_browser).start()
    app.run(host='0.0.0.0', port=5000, debug=False)