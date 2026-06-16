from flask import Flask, render_template, request, redirect, session
from models import db, Renungan,  BukuTamu

app = Flask(__name__)
app.secret_key = "rahasia"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///renungan.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

print(app.config['SQLALCHEMY_DATABASE_URI'])
db.init_app(app)

@app.route('/')
def index():
    data = Renungan.query.all()
    return render_template('index.html', data=data)

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form.get('username')
        password = request.form.get('password')

        print("DEBUG:", username, password)

        if username == "admin" and password == "admin123":
            session['login'] = True
            return redirect('/dashboard')

        return "Login gagal"

    return render_template('login.html')

@app.route('/dashboard')
def dashboard():

    if not session.get('login'):
        return redirect('/login')

    return render_template('dashboard.html')

@app.route('/tambah', methods=['GET', 'POST'])
def tambah():

    if not session.get('login'):
        return redirect('/login')

    if request.method == 'POST':
        r = Renungan(
            judul=request.form['judul'],
            ayat=request.form['ayat'],
            isi=request.form['isi']
        )
        db.session.add(r)
        db.session.commit()
        return redirect('/')

    return render_template('tambah.html')

@app.route('/bukutamu', methods=['GET','POST'])
def bukutamu():

    if request.method == 'POST':

        data = BukuTamu(
            nama=request.form['nama'],
            pesan=request.form['pesan']
        )

        db.session.add(data)
        db.session.commit()

        return redirect('/bukutamu')

    daftar = BukuTamu.query.order_by(BukuTamu.id.desc()).all()

    return render_template(
        'bukutamu.html',
        daftar=daftar
    )

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)


