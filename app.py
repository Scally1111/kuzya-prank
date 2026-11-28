from flask import Flask, jsonify, render_template_string
import time

app = Flask(__name__)

last_trigger = {"time": 0}

HTML = """
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>🐛 Пульт Кузи</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{background:#1e1f22;color:#f2f3f5;font-family:'Segoe UI',sans-serif;display:flex;align-items:center;justify-content:center;min-height:100vh}
.card{background:#2b2d31;border-radius:16px;padding:40px 48px;text-align:center;box-shadow:0 8px 32px rgba(0,0,0,.4);max-width:420px;width:90%}
h1{font-size:28px;margin-bottom:8px}
.sub{color:#b5bac1;margin-bottom:32px;font-size:14px}
.btn{background:#5865f2;color:#fff;border:none;border-radius:8px;padding:16px 48px;font-size:18px;font-weight:700;cursor:pointer;transition:all .15s;width:100%}
.btn:hover{background:#4752c4}
.btn:active{transform:scale(.96)}
.btn.boom{background:#ed4245;animation:shake .4s}
.status{margin-top:20px;font-size:13px;color:#949ba4}
@keyframes shake{0%,100%{transform:translateX(0)}25%{transform:translateX(-8px)}75%{transform:translateX(8px)}}
</style>
</head>
<body>
<div class="card">
  <h1>🐛 Пульт Кузи</h1>
  <p class="sub">Нажми кнопку — у кента вылезут окна с Кузей</p>
  <button class="btn" id="btn" onclick="fire()">ОТПРАВИТЬ КУЗЮ 🚀</button>
  <p class="status" id="st">Готов к отправке</p>
</div>
<script>
function fire(){
  const b=document.getElementById('btn'), s=document.getElementById('st');
  b.classList.add('boom');
  b.textContent='ОТПРАВЛЕНО 💥';
  s.textContent='Кузя летит...';
  fetch('/trigger',{method:'POST'}).then(r=>r.json()).then(d=>{
    s.textContent='Кузя доставлен! Время: '+new Date().toLocaleTimeString();
  }).catch(()=>{s.textContent='Ошибка соединения';});
  setTimeout(()=>{b.classList.remove('boom');b.textContent='ОТПРАВИТЬ КУЗЮ 🚀';},1500);
}
</script>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(HTML)

@app.route("/trigger", methods=["POST"])
def trigger():
    last_trigger["time"] = time.time()
    return jsonify({"ok": True, "time": last_trigger["time"]})

@app.route("/check")
def check():
    return jsonify({"time": last_trigger["time"]})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
