import streamlit as st

st.set_page_config(
    page_title="Mój geometryczny Mikołaj",
    page_icon="🎅",
    layout="centered"
)

st.title("🎅 Mój geometryczny Mikołaj")
st.subheader("Świąteczny projekt wykonany w Pythonie")
st.write("Mikołaj został narysowany za pomocą figur geometrycznych.")

import matplotlib.pyplot as plt
import matplotlib.patches as patches

# Tworzenie obrazu i osi
fig, ax = plt.subplots(figsize=(10, 7), facecolor='#0f172a')
ax.set_facecolor('#0f172a')  # Ciemnogranatowe, nocne tło

# Ustawienia granic osi
ax.set_xlim(0, 100)
ax.set_ylim(0, 70)
ax.axis('off')

# --- 1. TŁO: Gwiazdy i śnieg (małe żółte i białe kółka) ---
stars_x = [5, 12, 18, 25, 30, 45, 55, 68, 75, 85, 92, 95, 3, 22, 38, 50, 62, 70, 88]
stars_y = [60, 55, 65, 50, 62, 58, 63, 50, 65, 55, 60, 45, 30, 35, 42, 33, 40, 28, 33]
for x, y in zip(stars_x, stars_y):
    ax.plot(x, y, '*', color='#fef08a', markersize=6)  # Małe gwiazdki

# Śnieg na dole (geometryczna biała zaspa)
snow = patches.Polygon([[0, 0], [100, 0], [100, 15], [0, 8]], color='#f8fafc', zorder=1)
ax.add_patch(snow)

# --- 2. TŁO: Sanie i Renifer (geometryczna sylwetka na niebie) ---
# Sanie
sleigh_body = patches.Polygon([[15, 48], [25, 48], [28, 52], [12, 52]], color='#b91c1c', zorder=2)
ax.add_patch(sleigh_body)
płozy = patches.Polygon([[10, 46], [28, 46], [29, 48], [9, 48]], color='#e2e8f0', zorder=2)
ax.add_patch(płozy)

# Renifer
reindeer_body = patches.Rectangle((35, 49), 6, 4, color='#78350f', zorder=2)
reindeer_neck = patches.Polygon([[39, 52], [42, 57], [44, 57], [41, 52]], color='#78350f', zorder=2)
reindeer_head = patches.Rectangle((42, 56), 4, 2.5, color='#78350f', zorder=2)
reindeer_leg1 = patches.Rectangle((36, 43), 1, 6, color='#78350f', zorder=2)
reindeer_leg2 = patches.Rectangle((40, 43), 1, 6, color='#78350f', zorder=2)
reindeer_antlers = patches.Polygon([[44, 58.5], [46, 62], [45, 62], [43, 58.5]], color='#d97706', zorder=2)

ax.add_patch(reindeer_body)
ax.add_patch(reindeer_neck)
ax.add_patch(reindeer_head)
ax.add_patch(reindeer_leg1)
ax.add_patch(reindeer_leg2)
ax.add_patch(reindeer_antlers)

# Lina łącząca sanie z reniferem
ax.plot([25, 35], [50, 52], color='#f59e0b', linewidth=1.5, zorder=2)

# --- 3. CHOINKA (geometryczne zielone trójkąty) ---
tree_y_bases = [12, 19, 25]
for i, y_base in enumerate(tree_y_bases):
    width = 24 - (i * 5)
    height = 10
    triangle = patches.Polygon([
        [80 - width/2, y_base],
        [80 + width/2, y_base],
        [80, y_base + height]
    ], color='#15803d', zorder=2)
    ax.add_patch(triangle)

# Pień choinki
trunk = patches.Rectangle((78, 5), 4, 8, color='#78350f', zorder=1)
ax.add_patch(trunk)

# Gwiazda na choince
ax.plot(80, 36, '*', color='#facc15', markersize=15, zorder=3)

# Bombki (geometryczne koła na choince)
bombki_coords = [(76, 15), [84, 16], [74, 22], [82, 23], [78, 28], [80, 20]]
bombki_colors = ['#f43f5e', '#3b82f6', '#eab308', '#ec4899', '#f43f5e', '#a855f7']
for coord, color in zip(bombki_coords, bombki_colors):
    circ = patches.Circle(coord, radius=1.2, color=color, zorder=3)
    ax.add_patch(circ)

# --- 4. PREZENTY POD CHOINKĄ (geometryczne kwadraty i paski) ---
present1 = patches.Rectangle((70, 7), 6, 6, color='#3b82f6', zorder=2) # Niebieski
present1_ribbon_h = patches.Rectangle((70, 9.5), 6, 1, color='#ef4444', zorder=3)
present1_ribbon_v = patches.Rectangle((72.5, 7), 1, 6, color='#ef4444', zorder=3)
ax.add_patch(present1)
ax.add_patch(present1_ribbon_h)
ax.add_patch(present1_ribbon_v)

present2 = patches.Rectangle((83, 6), 5, 5, color='#eab308', zorder=2) # Żółty
present2_ribbon_h = patches.Rectangle((83, 8), 5, 0.8, color='#10b981', zorder=3)
present2_ribbon_v = patches.Rectangle((85.1, 6), 0.8, 5, color='#10b981', zorder=3)
ax.add_patch(present2)
ax.add_patch(present2_ribbon_h)
ax.add_patch(present2_ribbon_v)

# --- 5. BARDZIEJ REALISTYCZNY MIKOŁAJ GEOMETRYCZNY ---
mikolaj_x = 50

# Nogi (czerwone pionowe prostokąty)
leg_l = patches.Rectangle((mikolaj_x - 4, 11), 2.5, 7, color='#dc2626', zorder=1)
leg_r = patches.Rectangle((mikolaj_x + 1.5, 11), 2.5, 7, color='#dc2626', zorder=1)
ax.add_patch(leg_l)
ax.add_patch(leg_r)

# Buty (czarne z cholewami)
boot_l_top = patches.Rectangle((mikolaj_x - 4.5, 9), 3.5, 2, color='#1e293b', zorder=2)
boot_l_foot = patches.Ellipse((mikolaj_x - 4, 9), 5, 2, color='#1e293b', zorder=2)
boot_r_top = patches.Rectangle((mikolaj_x + 1, 9), 3.5, 2, color='#1e293b', zorder=2)
boot_r_foot = patches.Ellipse((mikolaj_x + 4, 9), 5, 2, color='#1e293b', zorder=2)
ax.add_patch(boot_l_top)
ax.add_patch(boot_l_foot)
ax.add_patch(boot_r_top)
ax.add_patch(boot_r_foot)

# Brzuch i płaszcz (bardziej owalny i proporcjonalny kształt korpusu)
coat_lower = patches.Polygon([[mikolaj_x - 7, 16], [mikolaj_x + 7, 16], [mikolaj_x + 8.5, 24], [mikolaj_x - 8.5, 24]], color='#dc2626', zorder=2)
body_upper = patches.Circle((mikolaj_x, 24), radius=7.5, color='#dc2626', zorder=2)
ax.add_patch(coat_lower)
ax.add_patch(body_upper)

# Futrzana biała krawędź u dołu płaszcza
coat_trim = patches.Rectangle((mikolaj_x - 7.5, 15.5), 15, 1.5, color='#f8fafc', zorder=3)
ax.add_patch(coat_trim)

# Pionowy biały pasek na środku płaszcza
coat_center_trim = patches.Rectangle((mikolaj_x - 0.75, 17), 1.5, 10, color='#f8fafc', zorder=3)
ax.add_patch(coat_center_trim)

# Pas i klamra
belt = patches.Rectangle((mikolaj_x - 7.6, 21), 15.2, 1.8, color='#1e293b', zorder=4)
buckle_bg = patches.Rectangle((mikolaj_x - 2, 20.4), 4, 3, color='#fbbf24', zorder=5)
buckle_inner = patches.Rectangle((mikolaj_x - 1.2, 21.15), 2.4, 1.5, color='#1e293b', zorder=6)
ax.add_patch(belt)
ax.add_patch(buckle_bg)
ax.add_patch(buckle_inner)

# Głowa i Twarz (różowa elipsa)
head = patches.Ellipse((mikolaj_x, 32.5), 7, 6, color='#ffedd5', zorder=2)
ax.add_patch(head)

# Warstwowa, puszysta broda (kilka białych kół/elips)
beard_parts = [
    patches.Circle((mikolaj_x, 28), radius=3.5, color='#f8fafc', zorder=3),
    patches.Circle((mikolaj_x - 2.5, 29.5), radius=2.2, color='#f8fafc', zorder=3),
    patches.Circle((mikolaj_x + 2.5, 29.5), radius=2.2, color='#f8fafc', zorder=3),
    patches.Polygon([[mikolaj_x - 3.5, 29], [mikolaj_x + 3.5, 29], [mikolaj_x, 24]], color='#f8fafc', zorder=3)
]
for part in beard_parts:
    ax.add_patch(part)

# Wąsy (dwie białe elipsy)
moustache_l = patches.Ellipse((mikolaj_x - 1.5, 29.8), 3.5, 1.5, angle=-15, color='#f1f5f9', zorder=5)
moustache_r = patches.Ellipse((mikolaj_x + 1.5, 29.8), 3.5, 1.5, angle=15, color='#f1f5f9', zorder=5)
ax.add_patch(moustache_l)
ax.add_patch(moustache_r)

# Nos (czerwona mała elipsa/koło)
nose = patches.Circle((mikolaj_x, 30.8), radius=0.9, color='#ef4444', zorder=6)
ax.add_patch(nose)

# Oczy (czarne małe łuki / zadowolone przymknięte oczy)
ax.plot([mikolaj_x - 2, mikolaj_x - 1], [32.8, 33.1], color='#0f172a', linewidth=2.5, zorder=4)
ax.plot([mikolaj_x + 1, mikolaj_x + 2], [33.1, 32.8], color='#0f172a', linewidth=2.5, zorder=4)
# Różowe policzki
cheek_l = patches.Circle((mikolaj_x - 2.2, 31.2), radius=0.8, color='#fca5a5', alpha=0.6, zorder=4)
cheek_r = patches.Circle((mikolaj_x + 2.2, 31.2), radius=0.8, color='#fca5a5', alpha=0.6, zorder=4)
ax.add_patch(cheek_l)
ax.add_patch(cheek_r)

# Czapka (zakrzywiona, bardziej realistyczny kształt z trójkąta i wielokąta)
hat_base = patches.Rectangle((mikolaj_x - 3.8, 34.5), 7.6, 1.5, color='#f8fafc', zorder=5) # Biały otok
hat_main = patches.Polygon([
    [mikolaj_x - 3.5, 35.5],
    [mikolaj_x + 3.5, 35.5],
    [mikolaj_x + 4.5, 41],
    [mikolaj_x + 1.5, 43],
    [mikolaj_x - 2, 40]
], color='#dc2626', zorder=4)
pompon = patches.Circle((mikolaj_x + 4.5, 41.5), radius=1.3, color='#f8fafc', zorder=5)
ax.add_patch(hat_base)
ax.add_patch(hat_main)
ax.add_patch(pompon)

# Rękawy płaszcza z białymi mankietami
arm_l_body = patches.Polygon([[mikolaj_x - 6.5, 26], [mikolaj_x - 11, 23], [mikolaj_x - 9.5, 20.5], [mikolaj_x - 5.5, 23.5]], color='#dc2626', zorder=3)
cuff_l = patches.Polygon([[mikolaj_x - 11, 23], [mikolaj_x - 9.5, 20.5], [mikolaj_x - 10.3, 19.5], [mikolaj_x - 11.8, 22]], color='#f8fafc', zorder=4)

arm_r_body = patches.Polygon([[mikolaj_x + 6.5, 26], [mikolaj_x + 11, 23], [mikolaj_x + 9.5, 20.5], [mikolaj_x + 5.5, 23.5]], color='#dc2626', zorder=3)
cuff_r = patches.Polygon([[mikolaj_x + 11, 23], [mikolaj_x + 9.5, 20.5], [mikolaj_x + 10.3, 19.5], [mikolaj_x + 11.8, 22]], color='#f8fafc', zorder=4)

ax.add_patch(arm_l_body)
ax.add_patch(cuff_l)
ax.add_patch(arm_r_body)
ax.add_patch(cuff_r)

# Rękawiczki
glove_l = patches.Circle((mikolaj_x - 11.8, 20.2), radius=1.3, color='#15803d', zorder=3)
glove_r = patches.Circle((mikolaj_x + 11.8, 20.2), radius=1.3, color='#15803d', zorder=3)
ax.add_patch(glove_l)
ax.add_patch(glove_r)

# --- 6. NAPIS ŚWIĄTECZNY ---
plt.text(50, 4, "Wesołych Świąt!", fontsize=24, color='#f8fafc', 
         weight='bold', horizontalalignment='center', fontname='sans-serif', zorder=4)

st.pyplot(fig, use_container_width=True)
