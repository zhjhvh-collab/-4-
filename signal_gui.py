import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, fftshift
import tkinter as tk
from tkinter import ttk

# ============================
# الدوال الأساسية
# ============================

def generate_signal(signal_type, f=5, t=np.linspace(0, 1, 1000)):
    """إنشاء الإشارة حسب نوعها"""
    if signal_type == 'sin':
        return np.sin(2 * np.pi * f * t)
    elif signal_type == 'cos':
        return np.cos(2 * np.pi * f * t)
    elif signal_type == 'square':
        return np.sign(np.sin(2 * np.pi * f * t))
    elif signal_type == 'gaussian':
        return np.exp(-((t - 0.5) ** 2) / 0.01)
    else:
        raise ValueError("نوع الإشارة غير معروف")

def dft_manual(x):
    """تحويل فورييه المتقطع يدويًا"""
    N = len(x)
    X = np.zeros(N, dtype=complex)
    for k in range(N):
        for n in range(N):
            X[k] += x[n] * np.exp(-2j * np.pi * k * n / N)
    return X

# ============================
# دالة الرسم
# ============================

def plot_signals(signal_type):
    t = np.linspace(0, 1, 1000)
    x = generate_signal(signal_type, f=5, t=t)

    # حساب DFT و FFT
    X_dft = dft_manual(x)
    X_fft = fft(x)

    f = np.linspace(-500, 500, len(X_fft))
    X_dft_shifted = fftshift(np.abs(X_dft))
    X_fft_shifted = fftshift(np.abs(X_fft))

    plt.figure(figsize=(12, 8))

    # الإشارة الأصلية
    plt.subplot(3, 1, 1)
    plt.plot(t, x)
    plt.title(f"الإشارة الأصلية ({signal_type})")
    plt.xlabel("الزمن (ثانية)")
    plt.ylabel("السعة")

    # تحويل فورييه اليدوي DFT
    plt.subplot(3, 1, 2)
    plt.plot(f, X_dft_shifted)
    plt.title("طيف الإشارة باستخدام DFT (يدوي)")

    # تحويل فورييه السريع FFT
    plt.subplot(3, 1, 3)
    plt.plot(f, X_fft_shifted)
    plt.title("طيف الإشارة باستخدام FFT (سريع)")

    plt.tight_layout()
    plt.show()

# ============================
# واجهة المستخدم (Tkinter)
# ============================

def main():
    root = tk.Tk()
    root.title("تحليل الإشارات - DFT و FFT")
    root.geometry("400x250")

    ttk.Label(root, text="اختر نوع الإشارة:", font=("Arial", 12)).pack(pady=10)

    signal_var = tk.StringVar(value='sin')
    combo = ttk.Combobox(root, textvariable=signal_var, state='readonly')
    combo['values'] = ('sin', 'cos', 'square', 'gaussian')
    combo.pack(pady=10)

    ttk.Button(root, text="عرض الإشارة والطيف", command=lambda: plot_signals(signal_var.get())).pack(pady=20)

    ttk.Label(root, text="© إعداد: حيدر حسن", font=("Arial", 9)).pack(side='bottom', pady=5)

    root.mainloop()

if __name__ == "__main__":
    main()
