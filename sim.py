import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import math
import time

class ConvexHullSimulation:
    def __init__(self, root):
        self.root = root
        self.root.title("Convex Hull Simülasyonu - 5 Nokta Adım Adım Gösterim")
        self.root.geometry("1400x800")
        self.root.configure(bg='#1e1e1e')
        
        # 5 Sabit Nokta (İyi görünüm için seçilmiş)
        self.points = [(100, 100), (400, 500), (700, 200), (300, 300), (600, 600)]
        self.point_names = ['A', 'B', 'C', 'D', 'E']
        
        # Renk Paleti
        self.bg_color = '#1e1e1e'
        self.fg_color = '#ffffff'
        self.accent_red = '#ff6b6b'
        self.accent_cyan = '#4ecdc4'
        
        # Simülasyon durumu
        self.is_running = False
        self.speed = 1.0  # Saniye cinsinden bekleme süresi
        
        self.create_widgets()
        
    def create_widgets(self):
        # Üst Panel - Kontroller
        control_panel = tk.Frame(self.root, bg='#2d2d2d', height=80)
        control_panel.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)
        
        tk.Label(control_panel, text="5 NOKTA CONVEX HULL SİMÜLASYONU", 
                font=("Segoe UI", 16, "bold"), bg='#2d2d2d', fg=self.accent_cyan).pack(pady=10)
        
        # Butonlar
        button_frame = tk.Frame(control_panel, bg='#2d2d2d')
        button_frame.pack(pady=5)
        
        tk.Button(button_frame, text="▶ KABA KUVVET SİMÜLASYONU", 
                 command=self.run_brute_simulation,
                 bg=self.accent_red, fg='white', font=("Segoe UI", 11, "bold"),
                 padx=20, pady=10, cursor="hand2").pack(side=tk.LEFT, padx=10)
        
        tk.Button(button_frame, text="▶ GRAHAM SCAN SİMÜLASYONU", 
                 command=self.run_graham_simulation,
                 bg=self.accent_cyan, fg='white', font=("Segoe UI", 11, "bold"),
                 padx=20, pady=10, cursor="hand2").pack(side=tk.LEFT, padx=10)
        
        tk.Button(button_frame, text="⏸ DURAKLAT / DEVAM", 
                 command=self.toggle_pause,
                 bg='#ffa502', fg='white', font=("Segoe UI", 11, "bold"),
                 padx=20, pady=10, cursor="hand2").pack(side=tk.LEFT, padx=10)
        
        # Hız kontrolü
        speed_frame = tk.Frame(control_panel, bg='#2d2d2d')
        speed_frame.pack(pady=5)
        tk.Label(speed_frame, text="Hız:", bg='#2d2d2d', fg='white', 
                font=("Segoe UI", 10)).pack(side=tk.LEFT, padx=5)
        self.speed_var = tk.DoubleVar(value=1.0)
        tk.Scale(speed_frame, from_=0.5, to=3.0, resolution=0.5, 
                orient=tk.HORIZONTAL, variable=self.speed_var,
                bg='#2d2d2d', fg='white', length=200,
                command=self.update_speed).pack(side=tk.LEFT)
        
        # Ana Container
        main_container = tk.Frame(self.root, bg=self.bg_color)
        main_container.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Sol Panel - Grafik
        left_panel = tk.Frame(main_container, bg=self.bg_color)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.figure, self.ax = plt.subplots(figsize=(8, 7), dpi=100, facecolor=self.bg_color)
        self.ax.set_facecolor('#0f0f0f')
        self.canvas = FigureCanvasTkAgg(self.figure, master=left_panel)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        # Sağ Panel - Adım Açıklamaları
        right_panel = tk.Frame(main_container, bg='#2d2d2d', width=400)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, padx=10)
        right_panel.pack_propagate(False)
        
        tk.Label(right_panel, text="ADIM ADIM AÇIKLAMA", 
                font=("Segoe UI", 12, "bold"), bg='#2d2d2d', 
                fg=self.accent_cyan).pack(pady=10)
        
        # Text widget için scrollbar
        text_frame = tk.Frame(right_panel, bg='#2d2d2d')
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.text_widget = tk.Text(text_frame, bg='#1a1a1a', fg='white',
                                   font=("Consolas", 10), wrap=tk.WORD,
                                   yscrollcommand=scrollbar.set, padx=10, pady=10)
        self.text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.text_widget.yview)
        
        # İlk noktaları çiz
        self.draw_initial_points()
        
    def update_speed(self, val):
        self.speed = float(val)
        
    def toggle_pause(self):
        self.is_running = not self.is_running
        
    def draw_initial_points(self):
        """Başlangıçta 5 noktayı göster"""
        self.ax.clear()
        self.ax.set_facecolor('#0f0f0f')
        
        xs, ys = zip(*self.points)
        self.ax.scatter(xs, ys, color=self.accent_cyan, s=300, zorder=5,
                       edgecolors='white', linewidths=3)
        
        for i, (x, y) in enumerate(self.points):
            self.ax.annotate(self.point_names[i], (x, y), fontsize=16, 
                           fontweight='bold', ha='center', va='center', color='black')
            self.ax.text(x, y-40, f'{self.points[i]}', fontsize=9, 
                        ha='center', color=self.accent_cyan, fontweight='bold')
        
        self.ax.set_xlim(-50, 800)
        self.ax.set_ylim(-50, 700)
        self.ax.set_title('5 Nokta - Hazır', fontsize=14, fontweight='bold', 
                         color='white', pad=20)
        self.ax.grid(True, alpha=0.2, color='gray')
        self.ax.tick_params(colors='white')
        for spine in self.ax.spines.values():
            spine.set_color('#333333')
        self.figure.patch.set_facecolor(self.bg_color)
        self.canvas.draw()
        
    def add_text(self, text, color='white', bold=False):
        """Text widget'a renkli metin ekle"""
        self.text_widget.insert(tk.END, text + '\n')
        if bold:
            start_idx = self.text_widget.index(f"end-{len(text)+1}c")
            end_idx = self.text_widget.index("end-1c")
            self.text_widget.tag_add("bold", start_idx, end_idx)
            self.text_widget.tag_config("bold", font=("Consolas", 10, "bold"), foreground=color)
        self.text_widget.see(tk.END)
        self.root.update()
        
    def clear_text(self):
        """Text widget'ı temizle"""
        self.text_widget.delete(1.0, tk.END)
        
    def is_left(self, p1, p2, p3):
        """Cross Product - Yön belirleme"""
        return (p2[0] - p1[0]) * (p3[1] - p1[1]) - (p2[1] - p1[1]) * (p3[0] - p1[0])
    
    def wait(self):
        """Belirlenen hıza göre bekle"""
        if self.is_running:
            time.sleep(self.speed)
            while not self.is_running:
                time.sleep(0.1)
                self.root.update()
        else:
            time.sleep(self.speed)
        self.root.update()
        
    # ==================== KABA KUVVET SİMÜLASYONU ====================
    def run_brute_simulation(self):
        """Kaba Kuvvet algoritmasını adım adım göster"""
        self.clear_text()
        self.add_text("="*50, self.accent_red, True)
        self.add_text("KABA KUVVET ALGORİTMASI BAŞLADI", self.accent_red, True)
        self.add_text("="*50, self.accent_red, True)
        self.add_text("")
        self.add_text("Noktalar: " + ", ".join([f"{self.point_names[i]}{self.points[i]}" 
                                                 for i in range(len(self.points))]))
        self.add_text("Karmaşıklık: O(N³) = O(5³) = O(125)")
        self.add_text("")
        
        hull_edges = []
        n = len(self.points)
        edge_count = 0
        
        for i in range(n):
            for j in range(n):
                if i == j: continue
                
                edge_count += 1
                p1, p2 = self.points[i], self.points[j]
                name1, name2 = self.point_names[i], self.point_names[j]
                
                self.add_text(f"─── Adım {edge_count}: {name1}-{name2} kenarını kontrol et ───", 
                             self.accent_red, True)
                
                # Çizgiyi çiz
                self.draw_step([p1, p2], [], f"Test: {name1}-{name2} kenarı")
                self.wait()
                
                all_right = True
                check_points = []
                
                for k in range(n):
                    if k == i or k == j: continue
                    
                    pk = self.points[k]
                    name_k = self.point_names[k]
                    cross = self.is_left(p1, p2, pk)
                    
                    if cross > 0:
                        self.add_text(f"  {name_k}: SOLDA (cross={cross:.0f}) ✗")
                        all_right = False
                        check_points.append((pk, 'red'))
                    else:
                        self.add_text(f"  {name_k}: SAĞDA (cross={cross:.0f}) ✓")
                        check_points.append((pk, 'green'))
                
                # Kontrol edilen noktaları göster
                self.draw_step([p1, p2], check_points, 
                              f"{name1}-{name2}: {'TÜM NOKTALAR SAĞDA' if all_right else 'SOL TARAFTA NOKTA VAR'}")
                self.wait()
                
                if all_right:
                    self.add_text(f"✓ SONUÇ: {name1}-{name2} HULL KENARI!", 
                                 'green', True)
                    hull_edges.append((p1, p2))
                else:
                    self.add_text(f"✗ SONUÇ: {name1}-{name2} kenar DEĞİL", 
                                 'red', True)
                
                self.add_text("")
        
        # Son hull'u göster
        if hull_edges:
            hull_set = set()
            for (p1, p2) in hull_edges:
                hull_set.add(p1)
                hull_set.add(p2)
            
            cx = sum(p[0] for p in hull_set) / len(hull_set)
            cy = sum(p[1] for p in hull_set) / len(hull_set)
            hull = sorted(list(hull_set), key=lambda p: math.atan2(p[1]-cy, p[0]-cx))
            
            self.draw_final_hull(hull, "KABA KUVVET SONUCU")
            
            self.add_text("="*50, 'green', True)
            self.add_text(f"CONVEX HULL: {len(hull)} nokta", 'green', True)
            hull_names = [self.point_names[self.points.index(p)] for p in hull]
            self.add_text(f"Noktalar: {' → '.join(hull_names)}", 'green', True)
            self.add_text("="*50, 'green', True)
    
    # ==================== GRAHAM SCAN SİMÜLASYONU ====================
    def run_graham_simulation(self):
        """Graham Scan algoritmasını adım adım göster"""
        self.clear_text()
        self.add_text("="*50, self.accent_cyan, True)
        self.add_text("GRAHAM SCAN ALGORİTMASI BAŞLADI", self.accent_cyan, True)
        self.add_text("="*50, self.accent_cyan, True)
        self.add_text("")
        self.add_text("Noktalar: " + ", ".join([f"{self.point_names[i]}{self.points[i]}" 
                                                 for i in range(len(self.points))]))
        self.add_text("Karmaşıklık: O(N log N) = O(5 × log 5) ≈ O(12)")
        self.add_text("")
        
        # ADIM 1: En alt nokta
        self.add_text("─── ADIM 1: EN ALT NOKTAYI BUL ───", self.accent_cyan, True)
        p0_idx = min(range(len(self.points)), key=lambda i: (self.points[i][1], self.points[i][0]))
        p0 = self.points[p0_idx]
        p0_name = self.point_names[p0_idx]
        
        self.add_text(f"En alt nokta: {p0_name}{p0} (y={p0[1]})")
        
        # P0'ı vurgula
        self.draw_highlight_point(p0, p0_name, "BAŞLANGIÇ NOKTASI: " + p0_name)
        self.wait()
        self.add_text("")
        
        # ADIM 2: Açıları hesapla
        self.add_text("─── ADIM 2: AÇILARI HESAPLA ───", self.accent_cyan, True)
        
        def polar_angle(p):
            return math.atan2(p[1] - p0[1], p[0] - p0[0])
        
        def distance_sq(p):
            return (p[0] - p0[0])**2 + (p[1] - p0[1])**2
        
        angles_data = []
        for i, p in enumerate(self.points):
            if i == p0_idx: continue
            angle = polar_angle(p)
            angle_deg = math.degrees(angle)
            dist = distance_sq(p)
            angles_data.append((i, angle, angle_deg, dist))
            self.add_text(f"{self.point_names[i]}: açı={angle_deg:.1f}°, uzaklık²={dist:.0f}")
        
        # Açı çizgilerini göster
        self.draw_angles(p0, p0_name, angles_data, "AÇILARA GÖRE SIRALAMA")
        self.wait()
        self.add_text("")
        
        # ADIM 3: Sıralama
        self.add_text("─── ADIM 3: AÇIYA GÖRE SIRALA (Timsort) ───", self.accent_cyan, True)
        angles_data.sort(key=lambda x: (x[1], x[3]))
        sorted_names = [p0_name] + [self.point_names[a[0]] for a in angles_data]
        self.add_text(f"Sıralı liste: {' → '.join(sorted_names)}")
        self.add_text("")
        
        # ADIM 4: Stack ile tarama
        self.add_text("─── ADIM 4: STACK İLE TARA ───", self.accent_cyan, True)
        hull = [p0_idx]
        hull_points = [p0]
        
        self.add_text(f"Başlangıç Stack: [{p0_name}]")
        self.draw_hull_progress(hull_points, f"Stack: [{p0_name}]")
        self.wait()
        self.add_text("")
        
        step = 1
        for idx, (i, angle, angle_deg, dist) in enumerate(angles_data):
            current_name = self.point_names[i]
            current_point = self.points[i]
            
            self.add_text(f"İterasyon {step}: {current_name} eklenecek", 
                         self.accent_cyan, True)
            
            # Pop işlemleri
            pop_happened = False
            while len(hull) > 1:
                p1_idx, p2_idx = hull[-2], hull[-1]
                p1, p2 = self.points[p1_idx], self.points[p2_idx]
                p1_name, p2_name = self.point_names[p1_idx], self.point_names[p2_idx]
                
                cross = self.is_left(p1, p2, current_point)
                turn = "SOLA" if cross > 0 else "SAĞA"
                
                self.add_text(f"  Kontrol: {p1_name}→{p2_name}→{current_name} = {turn} (cross={cross:.0f})")
                
                if cross <= 0:
                    hull.pop()
                    hull_points.pop()
                    pop_happened = True
                    self.add_text(f"  ✗ SAĞA DÖNÜŞ! {p2_name}'yi çıkar (pop)")
                    
                    stack_str = '[' + ', '.join([self.point_names[h] for h in hull]) + ']'
                    self.draw_hull_progress(hull_points, f"Pop: {p2_name} çıkarıldı - Stack: {stack_str}")
                    self.wait()
                else:
                    self.add_text(f"  ✓ SOLA DÖNÜŞ! Devam et")
                    break
            
            hull.append(i)
            hull_points.append(current_point)
            
            stack_str = '[' + ', '.join([self.point_names[h] for h in hull]) + ']'
            self.add_text(f"  {current_name} eklendi - Stack: {stack_str}")
            
            self.draw_hull_progress(hull_points, f"{current_name} eklendi - Stack: {stack_str}")
            self.wait()
            self.add_text("")
            step += 1
        
        # Final
        self.draw_final_hull(hull_points, "GRAHAM SCAN SONUCU")
        
        hull_names = [self.point_names[h] for h in hull]
        self.add_text("="*50, 'green', True)
        self.add_text(f"CONVEX HULL: {len(hull)} nokta", 'green', True)
        self.add_text(f"Noktalar: {' → '.join(hull_names)} → {hull_names[0]}", 'green', True)
        inner_count = len(self.points) - len(hull)
        if inner_count > 0:
            inner_names = [self.point_names[i] for i in range(len(self.points)) 
                          if i not in hull]
            self.add_text(f"İçeride kalan: {', '.join(inner_names)}", 'yellow', True)
        self.add_text("="*50, 'green', True)
    
    # ==================== ÇİZİM FONKSİYONLARI ====================
    def draw_step(self, edge_points, check_points, title):
        """Bir adımı görselleştir"""
        self.ax.clear()
        self.ax.set_facecolor('#0f0f0f')
        
        # Tüm noktalar
        xs, ys = zip(*self.points)
        self.ax.scatter(xs, ys, color=self.accent_cyan, s=300, zorder=5,
                       edgecolors='white', linewidths=3, alpha=0.5)
        
        for i, (x, y) in enumerate(self.points):
            self.ax.annotate(self.point_names[i], (x, y), fontsize=14, 
                           fontweight='bold', ha='center', va='center', color='black')
        
        # Test edilen kenar
        if len(edge_points) == 2:
            ex, ey = zip(*edge_points)
            self.ax.plot(ex, ey, color=self.accent_red, linewidth=3, 
                        linestyle='--', alpha=0.8, zorder=4)
            self.ax.scatter(ex, ey, color=self.accent_red, s=400, zorder=6,
                          edgecolors='white', linewidths=3)
        
        # Kontrol edilen noktalar
        for point, color in check_points:
            self.ax.scatter(*point, color=color, s=350, zorder=7,
                          marker='X', edgecolors='white', linewidths=2)
        
        self.ax.set_xlim(-50, 800)
        self.ax.set_ylim(-50, 700)
        self.ax.set_title(title, fontsize=12, fontweight='bold', 
                         color='white', pad=15)
        self.ax.grid(True, alpha=0.2, color='gray')
        self.ax.tick_params(colors='white')
        for spine in self.ax.spines.values():
            spine.set_color('#333333')
        self.figure.patch.set_facecolor(self.bg_color)
        self.canvas.draw()
        
    def draw_highlight_point(self, point, name, title):
        """Bir noktayı vurgula"""
        self.ax.clear()
        self.ax.set_facecolor('#0f0f0f')
        
        # Diğer noktalar
        xs, ys = zip(*self.points)
        self.ax.scatter(xs, ys, color=self.accent_cyan, s=300, zorder=5,
                       edgecolors='white', linewidths=3, alpha=0.3)
        
        for i, (x, y) in enumerate(self.points):
            self.ax.annotate(self.point_names[i], (x, y), fontsize=14, 
                           fontweight='bold', ha='center', va='center', 
                           color='gray' if self.points[i] != point else 'black')
        
        # Vurgulanan nokta
        self.ax.scatter(*point, color='gold', s=500, zorder=6,
                       marker='*', edgecolors='white', linewidths=3)
        
        self.ax.set_xlim(-50, 800)
        self.ax.set_ylim(-50, 700)
        self.ax.set_title(title, fontsize=12, fontweight='bold', 
                         color='gold', pad=15)
        self.ax.grid(True, alpha=0.2, color='gray')
        self.ax.tick_params(colors='white')
        for spine in self.ax.spines.values():
            spine.set_color('#333333')
        self.figure.patch.set_facecolor(self.bg_color)
        self.canvas.draw()
        
    def draw_angles(self, p0, p0_name, angles_data, title):
        """Açıları göster"""
        self.ax.clear()
        self.ax.set_facecolor('#0f0f0f')
        
        # Tüm noktalar
        xs, ys = zip(*self.points)
        self.ax.scatter(xs, ys, color=self.accent_cyan, s=300, zorder=5,
                       edgecolors='white', linewidths=3)
        
        for i, (x, y) in enumerate(self.points):
            self.ax.annotate(self.point_names[i], (x, y), fontsize=14, 
                           fontweight='bold', ha='center', va='center', color='black')
        
        # P0'dan açı çizgileri
        for i, angle, angle_deg, dist in angles_data:
            p = self.points[i]
            self.ax.plot([p0[0], p[0]], [p0[1], p[1]], 
                        color='yellow', linewidth=2, alpha=0.6, linestyle='--')
            
            # Açı değerini yaz
            mid_x = (p0[0] + p[0]) / 2
            mid_y = (p0[1] + p[1]) / 2
            self.ax.text(mid_x, mid_y, f'{angle_deg:.0f}°', 
                        fontsize=9, color='yellow', fontweight='bold',
                        bbox=dict(boxstyle='round,pad=0.3', facecolor='black', alpha=0.7))
        
        # P0'ı vurgula
        self.ax.scatter(*p0, color='gold', s=500, zorder=7,
                       marker='*', edgecolors='white', linewidths=3)
        
        self.ax.set_xlim(-50, 800)
        self.ax.set_ylim(-50, 700)
        self.ax.set_title(title, fontsize=12, fontweight='bold', 
                         color='white', pad=15)
        self.ax.grid(True, alpha=0.2, color='gray')
        self.ax.tick_params(colors='white')
        for spine in self.ax.spines.values():
            spine.set_color('#333333')
        self.figure.patch.set_facecolor(self.bg_color)
        self.canvas.draw()
        
    def draw_hull_progress(self, hull_points, title):
        """Hull oluşurken ara durumu göster"""
        self.ax.clear()
        self.ax.set_facecolor('#0f0f0f')
        
        # Tüm noktalar
        xs, ys = zip(*self.points)
        self.ax.scatter(xs, ys, color=self.accent_cyan, s=300, zorder=5,
                       edgecolors='white', linewidths=3, alpha=0.4)
        
        for i, (x, y) in enumerate(self.points):
            in_hull = self.points[i] in hull_points
            self.ax.annotate(self.point_names[i], (x, y), fontsize=14, 
                           fontweight='bold', ha='center', va='center', 
                           color='black' if in_hull else 'gray')
        
        # Mevcut hull
        if len(hull_points) > 1:
            hx, hy = zip(*hull_points)
            self.ax.plot(hx, hy, color=self.accent_cyan, linewidth=3, 
                        marker='o', markersize=12, markerfacecolor=self.accent_cyan,
                        markeredgecolor='white', markeredgewidth=2, zorder=6)
        elif len(hull_points) == 1:
            self.ax.scatter(*hull_points[0], color=self.accent_cyan, s=400, zorder=6,
                          edgecolors='white', linewidths=3)
        
        self.ax.set_xlim(-50, 800)
        self.ax.set_ylim(-50, 700)
        self.ax.set_title(title, fontsize=11, fontweight='bold', 
                         color='white', pad=15)
        self.ax.grid(True, alpha=0.2, color='gray')
        self.ax.tick_params(colors='white')
        for spine in self.ax.spines.values():
            spine.set_color('#333333')
        self.figure.patch.set_facecolor(self.bg_color)
        self.canvas.draw()
        
    def draw_final_hull(self, hull_points, title):
        """Final hull'u göster"""
        self.ax.clear()
        self.ax.set_facecolor('#0f0f0f')
        
        # Tüm noktalar
        xs, ys = zip(*self.points)
        self.ax.scatter(xs, ys, color='gray', s=250, zorder=5,
                       edgecolors='white', linewidths=2, alpha=0.5)
        
        for i, (x, y) in enumerate(self.points):
            in_hull = self.points[i] in hull_points
            self.ax.annotate(self.point_names[i], (x, y), fontsize=14, 
                           fontweight='bold', ha='center', va='center', 
                           color='black' if in_hull else 'gray')
        
        # Final hull - Kapalı poligon
        if hull_points:
            hull_closed = hull_points + [hull_points[0]]
            hx, hy = zip(*hull_closed)
            self.ax.fill(hx, hy, color='green', alpha=0.15, zorder=3)
            self.ax.plot(hx, hy, color='green', linewidth=4, 
                        marker='o', markersize=14, markerfacecolor='green',
                        markeredgecolor='white', markeredgewidth=3, zorder=6)
        
        self.ax.set_xlim(-50, 800)
        self.ax.set_ylim(-50, 700)
        self.ax.set_title(title, fontsize=14, fontweight='bold', 
                         color='green', pad=20)
        self.ax.grid(True, alpha=0.2, color='gray')
        self.ax.tick_params(colors='white')
        for spine in self.ax.spines.values():
            spine.set_color('#333333')
        self.figure.patch.set_facecolor(self.bg_color)
        self.canvas.draw()

if __name__ == "__main__":
    root = tk.Tk()
    app = ConvexHullSimulation(root)
    root.mainloop()
