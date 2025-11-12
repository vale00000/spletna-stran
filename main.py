from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def hello_world():
    return render_template("main.html")

@app.route('/test/<username>')
def test(username):
   return render_template("test.html", username=username)

@app.route('/form/')
def janez():
    return render_template("form.html")

@app.route('/odaja/')
def odaja():
    name = request.args.get("name")
    geslo = request.args.get("geslo")
    print(name, geslo)
    if  name == "admin" and geslo =="1234":
        return "Hvala za prijavo " + name

    else:
        return render_template("form.html", infotext = "ni ospelo")

@app.route("/registracija/")
def registracija():
    return render_template("registracija.html")

@app.route("/registriraj-submit/")
def registriraj_submit():
    uporabnisko_ime = request.args.get("uporabnisko_ime")
    geslo = request.args.get("geslo")
    conn = sqlite3.connect('test.db')
    cursor = conn.cursor()
    insert_command = f"INSERT INTO contacts (uporabnisko_ime, geslo) VALUES ('{uporabnisko_ime}', '{geslo}')"
    print(insert_command)
    cursor.execute(insert_command)
    conn.commit()
    return "V izdelavi"

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        uporabnisko_ime = request.form['uporabnisko_ime']
        geslo = request.form['geslo']

        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE uporabnisko_ime = ? AND geslo = ?', (uporabnisko_ime, geslo)).fetchone()
        conn.close()

        if user:
            session['user'] = uporabnisko_ime
            flash('Prijava uspešna!', 'success')
            return redirect(url_for('home'))
        else:
            flash('Napačno uporabniško ime ali geslo!',)
            return redirect(url_for('login'))

    return render_template('index.html')
    



app.run(debug=True)