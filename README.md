# Convex Hull Algoritmaları - Kaba Kuvvet vs Graham Scan

Bu proje, 2 boyutlu düzlemde Convex Hull (Dışbükey Zarf) problemini iki farklı algoritma ile çözmektedir:
1. **Kaba Kuvvet (Brute Force)** - O(N³)
2. **Graham Scan** - O(N log N)

## 📋 İçindekiler

- [Problem Tanımı](#problem-tanımı)
- [Kurulum](#kurulum)
- [Kullanım](#kullanım)
- [Algoritma 1: Kaba Kuvvet](#algoritma-1-kaba-kuvvet)
- [Algoritma 2: Graham Scan](#algoritma-2-graham-scan)
- [Karşılaştırma](#karşılaştırma)
- [Dosya Yapısı](#dosya-yapısı)

---

## 🎯 Problem Tanımı

**Convex Hull Problemi:** 2 boyutlu düzlemde N tane nokta verildiğinde, bu noktaları içine alan en küçük dışbükey poligonu bulmak.

**Dışbükey (Convex):** Poligonun herhangi iki noktası arasındaki doğru parçası tamamen poligonun içinde kalır.

### Gerçek Hayat Uygulamaları

- 🤖 **Robotik:** Çarpışma tespiti ve hareket alanı hesaplama
- 🖼️ **Görüntü İşleme:** Nesne sınırlarını tespit etme
- 🗺️ **Coğrafi Bilgi Sistemleri:** Bölge sınırlarını belirleme
- 🎮 **Oyun Geliştirme:** Karakter ve nesne çarpışma tespit

---

## 🚀 Kurulum

### Gereksinimler

```bash
Python 3.13+
tkinter (GUI için)
matplotlib (Görselleştirme için)
```

### Kurulum Adımları

```bash
# Repository'yi klonlayın veya dosyaları indirin
git clone <repository-url>
cd proje

# Gerekli kütüphaneleri yükleyin
pip install matplotlib
```

**Not:** `tkinter` genellikle Python ile birlikte gelir.

---

## 💻 Kullanım

### Ana Program (main.py)

Tam özellikli Convex Hull uygulaması:

```bash
python main.py
```

**Özellikler:**
- ✅ Rastgele nokta üretimi (N: 5-500)
- ✅ Her iki algoritma ile hesaplama
- ✅ Görsel karşılaştırma (Mavi: Tüm noktalar, Kırmızı: Brute Force, Yeşil: Graham Scan)
- ✅ Performance Test (50, 100, 150, 200 nokta için karşılaştırmalı grafik)
- ✅ Profesyonel dark mode arayüz

### Simülasyon Programı (sim.py)

5 noktalı adım adım görselleştirme:

```bash
python sim.py
```

**Özellikler:**
- ✅ Sabit 5 nokta: A, B, C, D, E
- ✅ Kaba Kuvvet simülasyonu (her kenar testi görünür)
- ✅ Graham Scan simülasyonu (stack işlemleri canlı)
- ✅ Hız kontrolü (0.5-3.0 saniye)
- ✅ Duraklat/Devam özelliği
- ✅ Detaylı açıklama paneli

---

## 🔵 Algoritma 1: Kaba Kuvvet

### Temel Fikir

Her olası nokta çiftini bir kenar olarak düşün ve tüm diğer noktaların bu kenarın hangi tarafında olduğunu kontrol et. Eğer **tüm noktalar kenarın sağ tarafındaysa**, bu kenar Convex Hull'un bir parçasıdır.

### Matematiksel Temel: Cross Product

İki vektörün cross product'ı bize yön bilgisi verir:

```
İki vektör: P1→P2 ve P1→P3
Cross Product = (x2-x1) × (y3-y1) - (y2-y1) × (x3-x1)

Sonuç > 0  → P3, P1-P2 doğrusunun SOLUNDA
Sonuç < 0  → P3, P1-P2 doğrusunun SAĞINDA
Sonuç = 0  → P3, P1-P2 doğrusu ÜZERİNDE (collinear)
```

### Adım Adım Çalışma

**Örnek:** 5 nokta → A(100,100), B(400,500), C(700,200), D(300,300), E(600,600)

#### İterasyon 1: A-B kenarı test et
1. C için cross product hesapla → Sağda mı?
2. D için cross product hesapla → Sağda mı?
3. E için cross product hesapla → Sağda mı?
4. **Eğer hepsi sağda** → A-B hull kenarı ✅

#### İterasyon 2: A-C kenarı test et
1. B için cross product hesapla → Eğer **solda** → A-C hull kenarı DEĞİL ❌
2. (Kalan noktaları kontrol etmeye gerek yok)

**Bu şekilde tüm N×(N-1) kenar çifti test edilir**

### Pseudo Code

```python
def brute_force_convex_hull(points):
    hull_edges = []
    n = len(points)
    
    for i in range(n):              # O(N)
        for j in range(n):          # O(N)
            if i == j: continue
            
            p1, p2 = points[i], points[j]
            all_right = True
            
            for k in range(n):      # O(N)
                if k == i or k == j: continue
                
                cross = (p2[0]-p1[0])*(points[k][1]-p1[1]) - \
                        (p2[1]-p1[1])*(points[k][0]-p1[0])
                
                if cross > 0:       # Sol tarafta nokta var
                    all_right = False
                    break
            
            if all_right:
                hull_edges.append((p1, p2))
    
    return hull_edges
```

### Karmaşıklık Analizi

```
Dış Döngü 1 (i):  0'dan N'e       → N iterasyon
Dış Döngü 2 (j):  0'dan N'e       → N iterasyon
İç Döngü (k):     0'dan N'e       → N iterasyon
────────────────────────────────────────────────
TOPLAM: N × N × N = O(N³)
```

**Örnekler:**
- N=5 → 5³ = **125 işlem**
- N=10 → 10³ = **1,000 işlem**
- N=100 → 100³ = **1,000,000 işlem** ⚠️
- N=1000 → 1000³ = **1,000,000,000 işlem** ❌ (Çok yavaş!)

### ✅ Avantajlar
- Anlaması çok basit
- Implementasyonu kolay
- Her durumda doğru sonuç
- Ek veri yapısı gerektirmez

### ❌ Dezavantajlar
- Çok yavaş: O(N³)
- Büyük veri setlerinde kullanışsız
- Gereksiz kontroller yapılıyor

---

## 🟢 Algoritma 2: Graham Scan

### Temel Fikir

Noktaları **kutupsal açıya göre sıralayıp**, sola dönüşlerle hull'u oluştur. Sağa dönüş gördüğümüzde önceki noktayı çıkararak düzeltme yap.

**Tarihçe:** 1972'de Ronald Graham tarafından geliştirildi.

### Adım Adım Çalışma

#### ADIM 1: Pivot Noktası Seç - O(N)

En alt noktayı bul (en küçük y koordinatı). Eşitlik durumunda en soldakini al.

```
Örnek noktalar:
A(100,100) ← EN ALT, bu pivot
B(400,500)
C(700,200)
D(300,300)
E(600,600)
```

**Neden en alt nokta?** Bu nokta kesinlikle hull üzerinde olacak. Başlangıç noktamız garanti.

#### ADIM 2: Kutupsal Açıları Hesapla - O(N)

Her nokta için pivot'a göre açıyı hesapla:

```python
import math
açı = math.atan2(y - pivot_y, x - pivot_x)
```

**Örnek hesaplamalar (A pivot):**

| Nokta | Hesaplama | Açı |
|-------|-----------|-----|
| B | atan2(500-100, 400-100) | 53.1° |
| C | atan2(200-100, 700-100) | 9.5° |
| D | atan2(300-100, 300-100) | 45.0° |
| E | atan2(600-100, 600-100) | 45.0° |

**Eşitlik Durumu:** İki nokta aynı açıda ise pivot'a daha yakın olanı tercih et.

#### ADIM 3: Sıralama - O(N log N)

Noktaları açılarına göre artan sırada sırala:

```
Orijinal:   [A, B, C, D, E]
Açılar:     [pivot, 53.1°, 9.5°, 45.0°, 45.0°]
Sıralı:     [A(pivot), C(9.5°), D(45.0°), E(45.0°), B(53.1°)]
```

**Sıralama Algoritması:** Python'un **Timsort** kullanılıyor
- Merge Sort + Insertion Sort hibrit
- Best case: O(N), Worst case: O(N log N)
- Stable sort: Aynı değerler sırasını korur

#### ADIM 4: Stack ile Tarama - O(N)

Bir **stack** kullanarak noktaları tara. Her adımda "sola dönüş mü, sağa dönüş mü?" kontrolü yap.

##### İterasyon 1: C'yi ekle
```
Stack öncesi: [A]
İşlem: C'yi ekle (ilk nokta)
Stack sonrası: [A, C] ✅
```

##### İterasyon 2: D'yi ekle
```
Stack öncesi: [A, C]
Kontrol: A→C→D yönü?
Cross Product(A, C, D) = pozitif → SOLA DÖNÜŞ ✅
Stack sonrası: [A, C, D] ✅
```

##### İterasyon 3: E'yi ekle
```
Stack öncesi: [A, C, D]
Kontrol: C→D→E yönü?
Cross Product(C, D, E) = negatif → SAĞA DÖNÜŞ ❌
İşlem: D'yi çıkar (pop)! D hull üzerinde değil.

Stack: [A, C]
Tekrar kontrol: A→C→E yönü?
Cross Product(A, C, E) = pozitif → SOLA DÖNÜŞ ✅
Stack sonrası: [A, C, E] ✅
```

##### İterasyon 4: B'yi ekle
```
Stack öncesi: [A, C, E]
Kontrol: C→E→B yönü?
Cross Product(C, E, B) = pozitif → SOLA DÖNÜŞ ✅
Stack sonrası: [A, C, E, B] ✅
```

**Final Hull:** [A, C, E, B] → Noktalar saat yönünün tersine sıralı

### Pseudo Code

```python
import math

def graham_scan_convex_hull(points):
    n = len(points)
    
    # 1. Pivot bul: En alt nokta
    pivot_idx = min(range(n), key=lambda i: (points[i][1], points[i][0]))
    pivot = points[pivot_idx]
    
    # 2. Kutupsal açıları hesapla
    def polar_angle(p):
        return math.atan2(p[1] - pivot[1], p[0] - pivot[0])
    
    def distance_sq(p):
        return (p[0] - pivot[0])**2 + (p[1] - pivot[1])**2
    
    # 3. Açıya göre sırala
    sorted_points = sorted(points, key=lambda p: (polar_angle(p), distance_sq(p)))
    
    # 4. Stack ile tara
    stack = [sorted_points[0]]
    
    for i in range(1, n):
        current = sorted_points[i]
        
        # Sağa dönüş olduğu sürece pop yap
        while len(stack) > 1:
            p1 = stack[-2]
            p2 = stack[-1]
            
            cross = (p2[0]-p1[0])*(current[1]-p1[1]) - \
                    (p2[1]-p1[1])*(current[0]-p1[0])
            
            if cross <= 0:  # Sağa dönüş
                stack.pop()
            else:           # Sola dönüş
                break
        
        stack.append(current)
    
    return stack
```

### Karmaşıklık Analizi

```
1. Pivot bulma:           O(N)         - Bir kez tarama
2. Açı hesaplama:         O(N)         - Her nokta için
3. Sıralama (Timsort):    O(N log N)   - Dominant işlem ⭐
4. Stack tarama:          O(N)         - Her nokta max 2 kez işlenir
                                         (1 push + 1 pop)
──────────────────────────────────────────────────────────────
TOPLAM: O(N) + O(N) + O(N log N) + O(N) = O(N log N)
```

**Stack Neden O(N)?** Her nokta stack'e en fazla 1 kez push edilir ve en fazla 1 kez pop edilir. Toplam 2N işlem → O(N)

**Örnekler:**
- N=5 → 5 × log₂(5) ≈ **12 işlem**
- N=10 → 10 × log₂(10) ≈ **33 işlem**
- N=100 → 100 × log₂(100) ≈ **664 işlem** ✅
- N=1000 → 1000 × log₂(1000) ≈ **9,965 işlem** ✅ (Hızlı!)

### Matematiksel İspat

**Teorem:** Kutupsal açıya göre sıralanmış noktalar üzerinde sola dönüş kontrolü yaparak hull'u bulabiliriz.

**İspat:**
1. En alt nokta kesinlikle hull üzerinde (başlangıç garantisi)
2. Açıya göre sıralama, noktaları saat yönü tersine dizdirir
3. Sola dönüş = dışbükey köşe → hull üzerinde ✅
4. Sağa dönüş = içbükey köşe → hull içinde, çıkarılmalı ❌

### ✅ Avantajlar
- Çok hızlı: O(N log N)
- Binlerce nokta bile hızlıca işlenir
- Optimal: Sıralama gerektiren algoritmalardan daha hızlısı yok
- Endüstride kullanılır

### ❌ Dezavantajlar
- Anlaması Brute Force'tan zor
- Stack mantığı gerekiyor
- Kutupsal açı hesaplaması gerekiyor

---

## 📊 Karşılaştırma

### Zaman Karmaşıklığı Tablosu

| N (Nokta Sayısı) | Kaba Kuvvet O(N³) | Graham Scan O(N log N) | Hız Farkı |
|------------------|-------------------|------------------------|-----------|
| **5** | 125 işlem | ~12 işlem | **10x** |
| **10** | 1,000 işlem | ~33 işlem | **30x** |
| **50** | 125,000 işlem | ~282 işlem | **443x** |
| **100** | 1,000,000 işlem | ~664 işlem | **1506x** |
| **200** | 8,000,000 işlem | ~1,530 işlem | **5229x** |
| **1000** | 1,000,000,000 işlem | ~9,965 işlem | **100,350x** |

### Grafik Karşılaştırma

```
İşlem Sayısı (log scale)
│
10⁹ │                                    ╱ Kaba Kuvvet O(N³)
│                                  ╱
10⁶ │                            ╱
│                          ╱
10³ │      ════════════════  Graham Scan O(N log N)
│
└────────────────────────────────────────────> N
    10   50   100   200   500   1000
```

### Özellik Karşılaştırması

| Özellik | Kaba Kuvvet | Graham Scan |
|---------|-------------|-------------|
| **Karmaşıklık** | O(N³) | O(N log N) |
| **Anlaşılabilirlik** | ⭐⭐⭐⭐⭐ Çok Kolay | ⭐⭐⭐ Orta |
| **Hız** | ⭐ Çok Yavaş | ⭐⭐⭐⭐⭐ Çok Hızlı |
| **Ek Veri Yapısı** | Yok | Stack |
| **Kod Satırı** | ~30 satır | ~60 satır |
| **Gerçek Kullanım** | Eğitim amaçlı | Endüstriyel |
| **Bellek Kullanımı** | O(1) | O(N) |

### Performans Test Sonuçları

**Test Ortamı:** Python 3.13, Windows

```
N=50:   Brute Force: 0.089s  |  Graham Scan: 0.003s  →  30x daha hızlı
N=100:  Brute Force: 0.701s  |  Graham Scan: 0.007s  →  100x daha hızlı
N=150:  Brute Force: 2.387s  |  Graham Scan: 0.012s  →  199x daha hızlı
N=200:  Brute Force: 5.634s  |  Graham Scan: 0.018s  →  313x daha hızlı
```

---

## 📁 Dosya Yapısı

```
proje/
│
├── main.py              # Ana program (tam özellikli)
│   ├── GUI ile kullanıcı arayüzü
│   ├── Her iki algoritma implementasyonu
│   ├── Görsel karşılaştırma
│   └── Performance test grafiği
│
├── sim.py               # Simülasyon programı (adım adım görselleştirme)
│   ├── 5 noktalı sabit demo
│   ├── Kaba Kuvvet simülasyonu
│   ├── Graham Scan simülasyonu
│   └── Hız kontrolü ve açıklama paneli
│
├── README.md            # Bu dosya
│
└── documents/           # Ek dökümanlar (raporlar, sunumlar)
```

---

## 🎓 Akademik Referanslar

1. **Graham, R. L.** (1972). "An Efficient Algorithm for Determining the Convex Hull of a Finite Planar Set". Information Processing Letters.

2. **Cormen, T. H., et al.** (2009). "Introduction to Algorithms" (3rd ed.). MIT Press. Chapter 33: Computational Geometry.

3. **de Berg, M., et al.** (2008). "Computational Geometry: Algorithms and Applications" (3rd ed.). Springer.

---

## 🔧 Teknik Detaylar

### Big-O Analizi

**Kaba Kuvvet:**
```python
def solve_brute_force(points):
    # O(N³): Üç iç içe döngü
    # - Dış döngü 1: N nokta (her i için)
    # - Dış döngü 2: N nokta (her j için)
    # - İç döngü: N-2 nokta kontrol (her k için)
    # Toplam: N × N × (N-2) ≈ N³
```

**Graham Scan:**
```python
def solve_graham_scan(points):
    # O(N log N): Sıralama dominant
    # 1. En alt noktayı bul: O(N)
    # 2. Açıları hesapla: O(N)
    # 3. Timsort ile sırala: O(N log N) ← Dominant
    # 4. Stack ile tara: O(N)
    # Toplam: O(N log N)
```

### Cross Product Formülü

Üç nokta P1(x₁, y₁), P2(x₂, y₂), P3(x₃, y₃) için:

$$\text{Cross Product} = (x_2 - x_1) \times (y_3 - y_1) - (y_2 - y_1) \times (x_3 - x_1)$$

**Geometrik Anlamı:**
- > 0: P3, P1→P2 vektörünün solunda
- < 0: P3, P1→P2 vektörünün sağında
- = 0: P3, P1-P2 doğrusu üzerinde (collinear)

### Timsort Algoritması

Python'un built-in `sort()` ve `sorted()` fonksiyonları Timsort kullanır:

- **Hybrid:** Merge Sort + Insertion Sort
- **Adaptive:** Zaten sıralı verilerde O(N)
- **Stable:** Eşit elemanların sırasını korur
- **Worst-case garantisi:** O(N log N)
- **Geliştirici:** Tim Peters (2002)

---

## 🚀 Gelecek Geliştirmeler

- [ ] Andrew's Monotone Chain algoritması ekleme
- [ ] QuickHull algoritması implementasyonu
- [ ] 3D Convex Hull desteği
- [ ] Animasyon hızını dinamik ayarlama
- [ ] CSV dosyasından nokta import/export
- [ ] Daha fazla test senaryosu

---

## 👨‍💻 Geliştirici

guldasahmet - Algoritma Analizi ve Tasarımı Projesi

---

## 📜 Lisans

Bu proje eğitim amaçlıdır.

---

## 🙏 Teşekkürler

- Seçkin Yılmaz - Algoritma Analizi ve Tasarımı Dersi Hocası
- Python Community - Harika dokümantasyon için
- Matplotlib Team - Güçlü görselleştirme kütüphanesi için

---

**Son Güncelleme:** Ocak 2026
