# Analisis Performa Penjualan E-Commerce

## Deskripsi Project

Project ini dibuat untuk memenuhi tugas praktikum Analisis dan Visualisasi Data.

Analisis dilakukan menggunakan Python dengan library:
- Pandas
- Matplotlib
- Seaborn
- Scikit-Learn

Dataset yang digunakan merupakan data penjualan e-commerce.

---

# Business Question

1. Produk apa yang termasuk underperformer?
2. Bagaimana tren penjualan setiap bulan?
3. Apakah biaya iklan mempengaruhi penjualan?
4. Kategori produk mana yang paling efisien?
5. Siapa pelanggan terbaik berdasarkan RFM Analysis?

---

# Dataset

Dataset memiliki kolom:
- Order_ID
- CustomerID
- Order_Date
- Product_Category
- Quantity
- Price_Per_Unit
- Ad_Budget
- Total_Sales

---

# Data Wrangling

Tahapan pembersihan data:
- Mengecek missing value
- Mengubah tipe data tanggal
- Menghapus data anomali
- Validasi tipe data

---

# Analisis dan Visualisasi

## 1. Analisis Produk Underperformer

Scatter Plot digunakan untuk melihat hubungan harga produk dengan jumlah penjualan.

### Visualisasi

![Scatter](images/scatter_underperformer.png)

### Insight

Produk dengan harga tinggi memiliki quantity yang relatif rendah.

### Recommendation

Perusahaan dapat:
- memberikan diskon,
- melakukan bundling produk,
- atau menyesuaikan harga.

---

## 2. Tren Penjualan Bulanan

### Visualisasi

![Tren Penjualan](images/tren_penjualan.png)

### Insight

Penjualan mengalami perubahan setiap bulan sehingga strategi pemasaran perlu disesuaikan.

---

## 3. Heatmap Korelasi

### Visualisasi

![Heatmap](images/heatmap_korelasi.png)

### Insight

Ad_Budget memiliki hubungan terhadap Total_Sales.

---

## 4. Efisiensi Kategori Produk

### Visualisasi

![Efisiensi](images/efisiensi_kategori.png)

### Insight

Tidak semua kategori produk memiliki efisiensi iklan yang baik.

---

## 5. RFM Analysis

### Visualisasi

![RFM](images/rfm_analysis.png)

### Insight

Pelanggan dengan frequency dan monetary tinggi merupakan pelanggan loyal.

---

# Regresi Linear

Regresi linear digunakan untuk melihat pengaruh Ad_Budget terhadap Total_Sales.

### Hasil

- Koefisien iklan menunjukkan pengaruh iklan terhadap penjualan.
- Nilai R2 Score menunjukkan tingkat akurasi model.

---

# Uji Hipotesis

Pengujian dilakukan dengan membandingkan:
- kelompok iklan tinggi
- kelompok iklan rendah

### Hasil

Kelompok dengan Ad_Budget tinggi memiliki rata-rata penjualan lebih besar.

---

# Kesimpulan

1. Harga produk mempengaruhi volume penjualan.
2. Iklan mempengaruhi total penjualan.
3. RFM Analysis membantu segmentasi pelanggan.
4. Efisiensi kategori penting untuk optimasi biaya pemasaran.

---

# Tools

- Python
- Pandas
- Matplotlib
- Seaborn
- Scikit-Learn