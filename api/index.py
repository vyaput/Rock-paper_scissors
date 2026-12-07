import random
from flask import Flask, request

app = Flask(__name__)

HTML_HALAMAN = """
<!DOCTYPE html>
<html>
<head>
    <title>Game Batu Gunting Kertas</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            text-align: center;
            margin-top: 50px;
            background-color: #f4f4f9;
        }
        .kotak {
            background: white;
            width: 350px;
            margin: auto;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }
        button {
            font-size: 16px;
            padding: 10px 15px;
            margin: 5px;
            cursor: pointer;
        }
        .hasil {
            margin-top: 20px;
            padding: 15px;
            background-color: #e9ecef;
            border-radius: 5px;
        }
    </style>
</head>
<body>

    <div class="kotak">
        <h2>Batu Gunting Kertas</h2>
        <p>Pilih salah satu di bawah ini:</p>
        <form method="POST">
            <button type="submit" name="pilihan" value="batu">Batu</button>
            <button type="submit" name="pilihan" value="gunting">Gunting</button>
            <button type="submit" name="pilihan" value="kertas">Kertas</button>
        </form>
        {hasil_game}
    </div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def main():
    hasil_game = ""
    if request.method == "POST":
        pilihan_user = request.form.get("pilihan")
        pilihan_komputer = random.choice(["batu", "gunting", "kertas"])

        if pilihan_user == pilihan_komputer:
            status = "Hasilnya Seri!"
        elif (pilihan_user == "batu" and pilihan_komputer == "gunting") or \
             (pilihan_user == "gunting" and pilihan_komputer == "kertas") or \
             (pilihan_user == "kertas" and pilihan_komputer == "batu"):
            status = "Selamat, Kamu Menang!"
        else:
            status = "Kamu Kalah!"

        hasil_game = f"""
        <div class="hasil">
            <p>Kamu pilih: <b>{pilihan_user}</b></p>
            <p>Komputer pilih: <b>{pilihan_komputer}</b></p>
            <h3>{status}</h3>
        </div>
        """

    return HTML_HALAMAN.replace("{hasil_game}", hasil_game)

if __name__ == "__main__":
    app.run(debug=True)