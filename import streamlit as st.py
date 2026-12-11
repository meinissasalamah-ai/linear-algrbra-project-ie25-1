import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.title("Linear Algebra Project - Between Two Cities")

# Menu
menu = st.sidebar.selectbox("Pilih Menu", ["Between Two Cities", "Vector Operations (Coming Soon)"])

if menu == "Between Two Cities":
    st.header("Visualisasi Vektor Antar Kota di Pulau Jawa")
    
    # Koordinat sederhana (X, Y) sebagai analogi posisi kota
    cities = {
        "Jakarta": [0, 5],
        "Bandung": [2, 4],
        "Semarang": [6, 4],
        "Yogyakarta": [5, 2],
        "Surabaya": [8, 3]
    }
    
    # Input user
    city1 = st.selectbox("Pilih Kota Asal", list(cities.keys()))
    city2 = st.selectbox("Pilih Kota Tujuan", list(cities.keys()))
    
    if city1 == city2:
        st.warning("Pilih kota yang berbeda!")
    else:
        v1 = np.array(cities[city1])
        v2 = np.array(cities[city2])
        
        # Operasi Vektor: Vektor perpindahan (v2 - v1)
        displacement = v2 - v1
        magnitude = np.linalg.norm(displacement)
        
        st.write(f"Vektor perpindahan dari **{city1}** ke **{city2}** adalah: {displacement}")
        st.write(f"Jarak (Magnitudo Vektor): **{magnitude:.2f}** satuan")
        
        # Visualisasi 2D
        fig, ax = plt.subplots()
        
        # Gambar titik kota
        for name, coord in cities.items():
            ax.scatter(coord[0], coord[1], color='black')
            ax.text(coord[0]+0.1, coord[1]+0.1, name)
            
        # Gambar panah vektor
        ax.quiver(v1[0], v1[1], displacement[0], displacement[1], 
                  angles='xy', scale_units='xy', scale=1, color='red')
        
        ax.set_xlim(-1, 10)
        ax.set_ylim(0, 6)
        ax.set_xlabel("Koordinat X")
        ax.set_ylabel("Koordinat Y")
        ax.set_title(f"Vektor dari {city1} ke {city2}")
        
        st.pyplot(fig)