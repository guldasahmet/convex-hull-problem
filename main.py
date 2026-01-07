import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import random
import time
import math # Math kütüphanesi eklendi

class ConvexHullApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Algoritma Analizi: Convex Hull (Kapalı Çevrim)")
        self.root.geometry("1000x800")

        # --- Veri Tutucular ---
        self.points = [] 
        self.n_points = 100 

        # --- Arayüz (GUI) Tasarımı ---
        self.create_widgets()

    def create_widgets(self):
        # 1. Kontrol Paneli (Üst Kısım)
        control_frame = ttk.Frame(self.root, padding="10")
        control_frame.pack(side=tk.TOP, fill=tk.X)

        # Sol taraf: Kontroller
        left_panel = ttk.Frame(control_frame)
        left_panel.pack(side=tk.LEFT)

        ttk.Label(left_panel, text="Nokta Sayısı (N):").pack(side=tk.LEFT, padx=5)
        self.entry_n = ttk.Entry(left_panel, width=10)
        self.entry_n.insert(0, "100")
        self.entry_n.pack(side=tk.LEFT, padx=5)

        ttk.Button(left_panel, text="Rastgele Nokta Üret", command=self.generate_points).pack(side=tk.LEFT, padx=5)
        self.btn_brute = ttk.Button(left_panel, text="Kaba Kuvvet", command=self.run_brute_ui)
        self.btn_brute.pack(side=tk.LEFT, padx=5)
        self.btn_graham = ttk.Button(left_panel, text="Graham Scan", command=self.run_graham_ui)
        self.btn_graham.pack(side=tk.LEFT, padx=5)
        ttk.Button(left_panel, text="Temizle", command=self.clear_plot).pack(side=tk.LEFT, padx=5)

        # Sağ taraf: Ödev İçin Test Butonu
        right_panel = ttk.Frame(control_frame)
        right_panel.pack(side=tk.RIGHT)
        
        # --- YENİ EKLENEN BUTON ---
        ttk.Button(right_panel, text="PERFORMANS TESTİ VE GRAFİK", 
                   command=self.run_performance_test).pack(side=tk.RIGHT, padx=10)

        # Bilgi Paneli
        self.lbl_info = ttk.Label(self.root, text="Hazır. Nokta üretip algoritma seçiniz.", foreground="blue", font=("Arial", 10, "bold"))
        self.lbl_info.pack(side=tk.TOP, pady=5)

        # 2. Grafik Alanı
        self.figure, self.ax = plt.subplots(figsize=(8, 6), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.figure, master=self.root)
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

    def generate_points(self):
        """Rastgele nokta üretme fonksiyonu - Karmaşıklık: O(N)"""
        try:
            val = int(self.entry_n.get())  # O(1) - String'i integer'a çevirme
            if val < 3:  # O(1) - Koşul kontrolü
                messagebox.showerror("Hata", "En az 3 nokta olmalı!")
                return
            self.n_points = val  # O(1) - Atama işlemi
        except ValueError:
            messagebox.showerror("Hata", "Lütfen geçerli bir sayı girin.")
            return

        # O(N) - N adet nokta üretme (list comprehension ile)
        self.points = [(random.randint(0, 1000), random.randint(0, 1000)) for _ in range(self.n_points)]
        self.draw_plot(title=f"{self.n_points} Adet Rastgele Nokta Üretildi")  # O(N)
        self.lbl_info.config(text="Noktalar üretildi.")  # O(1)

    def draw_plot(self, hull_points=None, title=""):
        """Grafik çizim fonksiyonu - Karmaşıklık: O(N)"""
        self.ax.clear()  # O(1) - Grafiği temizleme
        if self.points:  # O(1) - Koşul kontrolü
            xs, ys = zip(*self.points)  # O(N) - Noktaları x ve y listelerine ayırma
            self.ax.scatter(xs, ys, color='blue', s=20, label='Noktalar')  # O(N) - Nokta çizimi

        if hull_points:  # O(1) - Koşul kontrolü
            hull_to_draw = hull_points + [hull_points[0]]  # O(H) - H: hull nokta sayısı
            hx, hy = zip(*hull_to_draw)  # O(H)
            self.ax.plot(hx, hy, 'r-', linewidth=2, marker='o', label='Convex Hull')  # O(H)

        self.ax.set_title(title)  # O(1)
        self.ax.legend()  # O(1)
        self.canvas.draw()  # O(N) - Canvas yenileme

    def clear_plot(self):
        self.points = []
        self.ax.clear()
        self.canvas.draw()
        self.lbl_info.config(text="Temizlendi.")

    # --- YARDIMCI FONKSİYONLAR ---
    def is_left(self, p1, p2, p3):
        """
        Cross Product (Çapraz Çarpım) ile yön belirleme
        Karmaşıklık: O(1) - Sabit süre (4 aritmetik işlem)
        
        Pozitif: p3 solda (saat yönünün tersi)
        Negatif: p3 sağda (saat yönü)
        Sıfır: Aynı doğru üzerinde (kolineer)
        """
        return (p2[0] - p1[0]) * (p3[1] - p1[1]) - (p2[1] - p1[1]) * (p3[0] - p1[0])

    # --- ALGORİTMA MANTIKLARI (GUI'den bağımsız hesaplama yapar) ---
    def solve_brute_force(self, points):
        """
        KABA KUVVET ALGORİTMASI
        ========================
        TOPLAM KARMAŞIKLIK: O(N³) - Kübik karmaşıklık
        
        Açıklama:
        - Her iki nokta çifti için (N²), diğer tüm noktaları (N) kontrol eder
        - Üç katlı iç içe döngü kullanır
        - N=100 için ~1,000,000 işlem
        - N=1000 için ~1,000,000,000 işlem
        """
        n = len(points)  # O(1) - Liste uzunluğu
        hull_edges = []  # O(1) - Boş liste oluşturma
        
        # 1. DÖNGÜ: İlk nokta seçimi - O(N)
        for i in range(n):
            # 2. DÖNGÜ: İkinci nokta seçimi - O(N) × O(N) = O(N²)
            for j in range(n):
                if i == j: continue  # O(1) - Aynı nokta kontrolü
                p1, p2 = points[i], points[j]  # O(1) - Nokta ataması
                all_right = True  # O(1)
                
                # 3. DÖNGÜ: Diğer tüm noktaların kontrolü - O(N) × O(N²) = O(N³)
                for k in range(n):
                    if k == i or k == j: continue  # O(1)
                    if self.is_left(p1, p2, points[k]) > 0:  # O(1) - Cross product
                        all_right = False
                        break  # Erken çıkış optimizasyonu
                
                if all_right:  # O(1)
                    hull_edges.append((p1, p2))  # O(1) - Liste ekleme
        
        # Sonuçları sıralama (Görselleştirme için) - O(H log H) - H: hull nokta sayısı
        if hull_edges:
            hull_set = set()  # O(1) - Set oluşturma
            # Hull noktalarını toplama - O(E) - E: kenar sayısı
            for (p1, p2) in hull_edges:
                hull_set.add(p1)  # O(1) average
                hull_set.add(p2)  # O(1) average
            # Merkez noktası hesaplama - O(H)
            cx = sum(p[0] for p in hull_set) / len(hull_set)  # O(H)
            cy = sum(p[1] for p in hull_set) / len(hull_set)  # O(H)
            # Açısal sıralama - O(H log H)
            hull = sorted(list(hull_set), key=lambda p: math.atan2(p[1]-cy, p[0]-cx))
            return hull
        return []

    def solve_graham_scan(self, points):
        """
        GRAHAM SCAN ALGORİTMASI
        ========================
        TOPLAM KARMAŞIKLIK: O(N log N) - Logaritmik-Lineer karmaşıklık
        
        Açıklama:
        - Sıralama tabanlı yaklaşım
        - En maliyetli adım: Açısal sıralama O(N log N)
        - N=100 için ~664 işlem
        - N=1000 için ~9,966 işlem
        - Kaba Kuvvet'ten 100-1000 kat daha hızlı
        """
        if not points: return []  # O(1) - Boş kontrol
        
        # ADIM 1: En alt (y_min) noktayı bulma - O(N)
        # Python'un min() fonksiyonu tüm elemanları tarar
        p0 = min(points, key=lambda p: (p[1], p[0]))
        
        # ADIM 2: Yardımcı fonksiyonlar - O(1) tanımlama
        def polar_angle(p):
            """Kutupsal açı hesaplama - O(1)"""
            return math.atan2(p[1] - p0[1], p[0] - p0[0])
        
        def distance_sq(p):
            """Kare uzaklık hesaplama - O(1)"""
            return (p[0] - p0[0])**2 + (p[1] - p0[1])**2

        # ADIM 3: p0 hariç diğer noktaları listeleme - O(N)
        points_to_sort = [p for p in points if p != p0]
        
        # ADIM 4: Açısal sıralama (DOMINANT İŞLEM) - O(N log N)
        # Python'un Timsort algoritması kullanılır
        # Worst case O(N log N) garantili
        sorted_points = sorted(points_to_sort, key=lambda p: (polar_angle(p), distance_sq(p)))
        
        # ADIM 5: Stack ile tarama - O(N)
        hull = [p0]  # O(1) - Başlangıç noktası
        
        # Her nokta için döngü - O(N)
        for p in sorted_points:
            # While döngüsü toplam O(N) 
            # (Her nokta en fazla 1 kez eklenir, 1 kez çıkarılır)
            while len(hull) > 1 and self.is_left(hull[-2], hull[-1], p) <= 0:  # O(1)
                hull.pop()  # O(1) - Sağa dönüş varsa son noktayı çıkar
            hull.append(p)  # O(1) - Yeni noktayı ekle
        
        # TOPLAM: O(N) + O(N log N) + O(N) = O(N log N)
        # Dominant terim: O(N log N) - Sıralama adımı
        return hull

    # --- BUTON TETİKLEYİCİLERİ ---
    def run_brute_ui(self):
        if not self.points: return
        self.lbl_info.config(text="Kaba Kuvvet Hesaplanıyor... Bekleyiniz...")
        self.root.update()
        
        start = time.time()
        hull = self.solve_brute_force(self.points)
        sure = time.time() - start
        
        self.lbl_info.config(text=f"Kaba Kuvvet Bitti! Süre: {sure:.4f} sn")
        self.draw_plot(hull, title=f"Kaba Kuvvet (N={len(self.points)}) - {sure:.4f} sn")

    def run_graham_ui(self):
        if not self.points: return
        start = time.time()
        hull = self.solve_graham_scan(self.points)
        sure = time.time() - start
        self.lbl_info.config(text=f"Graham Scan Bitti! Süre: {sure:.5f} sn")
        self.draw_plot(hull, title=f"Graham Scan (N={len(self.points)}) - {sure:.5f} sn")

    # --- PERFORMANS TESTİ VE GRAFİK (ÖDEVİN İSTEDİĞİ KISIM) ---
    def run_performance_test(self):
        """
        Performans testi fonksiyonu
        Farklı N değerleri için her iki algoritmayı test eder
        Karmaşıklık: O(T × N³) - T: test sayısı, N: en büyük nokta sayısı
        """
        # Test edilecek N değerleri - O(1)
        # N=1000 üzerinde Kaba Kuvvet çok yavaşlayabilir, o yüzden 1000'de kesiyoruz.
        n_values = [100, 250, 500, 750, 1000]
        
        brute_times = []  # O(1) - Boş liste
        graham_times = []  # O(1) - Boş liste
        
        self.lbl_info.config(text="Performans Testi Başladı! Lütfen bitene kadar bekleyin...")  # O(1)
        self.root.update()  # O(1) - GUI güncelleme

        # Test döngüsü - O(T) - T: test sayısı (5 adet)
        for n in n_values:
            # Rastgele n nokta üret - O(N)
            temp_points = [(random.randint(0, 1000), random.randint(0, 1000)) for _ in range(n)]
            
            # Kaba Kuvvet Süresi - O(N³)
            start = time.time()  # O(1)
            self.solve_brute_force(temp_points)  # O(N³)
            brute_times.append(time.time() - start)  # O(1)
            
            # Graham Scan Süresi - O(N log N)
            start = time.time()  # O(1)
            self.solve_graham_scan(temp_points)  # O(N log N)
            graham_times.append(time.time() - start)  # O(1)
            
            print(f"N={n} tamamlandı.")  # O(1) - Konsola bilgi
        
        self.lbl_info.config(text="Test Tamamlandı! Grafik çiziliyor.")
        
        # --- GRAFİK ÇİZİMİ (Yeni Pencerede) ---
        plt.figure(figsize=(10, 6))
        plt.plot(n_values, brute_times, marker='o', label='Kaba Kuvvet (Brute Force)', color='red', linewidth=2)
        plt.plot(n_values, graham_times, marker='o', label='Graham Scan', color='green', linewidth=2)
        
        plt.title('Algoritma Performans Karşılaştırması')
        plt.xlabel('Nokta Sayısı (N)')
        plt.ylabel('Süre (Saniye)')
        plt.grid(True)
        plt.legend()
        plt.show() # Grafiği göster

if __name__ == "__main__":
    root = tk.Tk()
    app = ConvexHullApp(root)
    root.mainloop()