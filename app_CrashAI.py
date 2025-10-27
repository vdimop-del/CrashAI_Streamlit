# app_CrashAI.py
# Δημιουργήθηκε για το ACSTAC – Ανάλυση Κρούσης με Τεχνητή Νοημοσύνη

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="CrashAI – Ανάλυση Κρούσης", layout="centered")

# --- Τίτλος και περιγραφή ---
st.title("CrashAI – Ανάλυση Κρούσης")
st.markdown("""
Η εφαρμογή υπολογίζει την **προβλεπόμενη μέγιστη δύναμη (Fmax)** και τον **δείκτη ασφαλείας (S = Δt / Fmax)** 
για διαφορετικό αριθμό φύλλων απορροφητικού υλικού (τσόχας).
""")

# --- Είσοδος από χρήστη ---
x = st.slider("Επίλεξε αριθμό φύλλων τσόχας", 0, 14, 4)

# --- Υπολογισμοί ---
Fmax = 49.95 - 2.1 * x
Dt = 35 + 0.2 * x
S = Dt / Fmax

st.subheader("Αποτελέσματα για τον επιλεγμένο αριθμό φύλλων:")
st.write(f"**Προβλεπόμενη μέγιστη δύναμη Fmax:** {Fmax:.2f} N")
st.write(f"**Διάρκεια κρούσης Δt:** {Dt:.2f} ms")
st.write(f"**Δείκτης ασφαλείας S = Δt / Fmax:** {S:.3f} ms/N")

# --- Πίνακας τιμών ---
data = []
for i in range(0, 15, 2):
    F = 49.95 - 2.1 * i
    T = 35 + 0.2 * i
    Sval = T / F
    data.append([i, F, T, Sval])
df = pd.DataFrame(data, columns=["Αριθμός φύλλων", "Fmax (N)", "Δt (ms)", "S (ms/N)"])
st.dataframe(df, use_container_width=True)

# --- Γράφημα Fmax ---
fig1, ax1 = plt.subplots()
ax1.plot(df["Αριθμός φύλλων"], df["Fmax (N)"], marker="o")
ax1.set_xlabel("Αριθμός φύλλων τσόχας")
ax1.set_ylabel("Μέγιστη δύναμη Fmax (N)")
ax1.set_title("Μεταβολή της μέγιστης δύναμης με τον αριθμό φύλλων")
st.pyplot(fig1)

# --- Γράφημα S με χρωματική απεικόνιση ασφάλειας ---
fig2, ax2 = plt.subplots()
colors = ["red" if s < 0.8 else "orange" if s < 1.0 else "yellow" if s < 1.1 else "green" for s in df["S (ms/N)"]]
ax2.bar(df["Αριθμός φύλλων"], df["S (ms/N)"], color=colors)
ax2.set_xlabel("Αριθμός φύλλων τσόχας")
ax2.set_ylabel("Δείκτης S (ms/N)")
ax2.set_title("Δείκτης Ασφαλείας σε συνάρτηση με τον αριθμό φύλλων")
st.pyplot(fig2)

# --- Επεξήγηση ---
st.markdown("""
### Ερμηνεία:
Όσο αυξάνεται ο αριθμός των απορροφητικών στρώσεων, η διάρκεια της κρούσης αυξάνεται και η μέγιστη δύναμη μειώνεται.
Αυτό οδηγεί σε αύξηση του δείκτη **S = Δt / Fmax**, που υποδηλώνει πιο ήπια και ασφαλή επιβράδυνση.
""")

st.markdown("---")
st.caption("© CrashAI – Κολλέγιο Ψυχικού | Project ACSTAC")
