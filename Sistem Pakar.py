
import tkinter as tk

def hitung():
    gejala = {f"g{i}": vars[i].get() for i in range(1, 20)}

    # Rule tetap pakai gejala yang relevan
    rules = {
        "Staphylococcus aureus": {"g1":1,"g2":1,"g4":1,"g5":1,"g6":1,"g7":1,"g8":1,"g9":1,"g14":1,"g15":1},
        "Jamur beracun": {"g1":1,"g2":1,"g4":1,"g5":1,"g6":1,"g7":1,"g8":1,"g10":1,"g14":1,"g16":1},
        "Salmonellae": {"g1":1,"g2":1,"g4":1,"g5":1,"g6":1,"g7":1,"g8":1,"g11":1,"g12":1,"g14":1,"g15":1},
        "Clostridium botulinum": {"g4":1,"g5":1,"g6":1,"g13":1,"g14":1,"g17":1},
        "Campylobacter": {"g1":1,"g2":1,"g3":1,"g4":1,"g5":1,"g7":1,"g9":1,"g11":1,"g18":1,"g19":1},
    }

    hasil = {}
    for penyakit, rule in rules.items():
        skor = sum(gejala[g] for g in rule)
        hasil[penyakit] = (skor / len(rule)) * 100

    text_hasil.delete("1.0", tk.END)
    for p, v in hasil.items():
        text_hasil.insert(tk.END, f"{p}: {v:.2f}%\n")

    threshold = int(entry_threshold.get())
    diagnosis = max(hasil, key=hasil.get)

    label_hasil.config(
        text=f"Diagnosa terbaik: {diagnosis} ({hasil[diagnosis]:.2f}%)"
    )

# GUI
root = tk.Tk()
root.title("Sistem Pakar Gastro Usus")
root.geometry("750x500")

frame_kiri = tk.Frame(root, bg="#9DC183")
frame_kiri.pack(side="left", fill="both", expand=True)

frame_kanan = tk.Frame(root)
frame_kanan.pack(side="right", fill="both", expand=True)

# Semua 19 gejala
gejala_text = [
    "BAB >2x", "Berak encer", "Berak berdarah", "Lesu",
    "Tidak selera makan", "Mual & muntah", "Sakit perut",
    "Tekanan darah rendah", "Pusing", "Pingsan",
    "Demam", "Luka tertentu", "Tidak dapat menggerakkan anggota badan tertentu",
    "Makan sesuatu", "Makan daging", "Makan jamur",
    "Makanan kaleng", "Minum susu", "Koma", "Septicaemia"
]

vars = {}
for i in range(1, 20):
    vars[i] = tk.IntVar()
    tk.Checkbutton(
        frame_kiri,
        text=gejala_text[i-1],
        variable=vars[i],
        bg="#9DC183"
    ).pack(anchor="w")

# Threshold
tk.Label(frame_kiri, text="Threshold (%)", bg="#9DC183").pack()
entry_threshold = tk.Entry(frame_kiri)
entry_threshold.insert(0, "80")
entry_threshold.pack()

tk.Button(frame_kiri, text="Proses", command=hitung).pack(pady=10)

# Output
text_hasil = tk.Text(frame_kanan, height=15)
text_hasil.pack()

label_hasil = tk.Label(frame_kanan, text="Diagnosa: -", fg="red")
label_hasil.pack(pady=10)

root.mainloop()
