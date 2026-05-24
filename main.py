
from flask import Flask,render_template
import random
app = Flask(__name__)
interestingfacts = ['2019 da yapılan bir araştırmaya göre, insanların %60 ından fazlası akıllı telefonlarındaki iş mesajlarına işten ayrıldıktan sonraki 15 dakika içinde yanıt veriyor.','Elon Musk ayrıca sosyal ağların düzenlenmesini ve kullanıcıların kişisel verilerinin korunmasını savunmaktadır. Sosyal ağların hakkımızda büyük miktarda bilgi topladığını ve bu bilgilerin daha sonra düşüncelerimizi ve davranışlarımızı manipüle etmek için kullanılabileceğini iddia ediyor.','2018 yılında yapılan bir araştırmaya göre 18-34 yaş arası kişilerin %50 den fazlası kendilerini akıllı telefonlarına bağımlı olarak görüyor.']
@app.route("/")
def hello_world():
    return f'<p>{random.choice(interestingfacts)}</p>'
@app.route("/anasayfa")
def anasayfa():
    return render_template("index.html")
app.run(debug=True)