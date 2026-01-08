import pandas as pd
import numpy as np

def calculate_z_score(data, window=20):
    # Menghitung Moving Average (Rata-rata jalan)
    ma = data['close'].rolling(window=window).mean()
    # Menghitung Standard Deviation (Volatilitas)
    std = data['close'].rolling(window=window).std()
    # Rumus Z-Score: (Harga_Sekarang - Rata_Rata) / Standar_Deviasi
    z_score = (data['close'] - ma) / std
    return z_score

# Contoh cara bacanya nanti:
# Jika Z-Score > 2.0  -> Emas sudah "kemahalan" (Potensi SELL)
# Jika Z-Score < -2.0 -> Emas sudah "kemurahan" (Potensi BUY)