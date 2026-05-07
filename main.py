import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import datetime as dt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# ============================================
# LOAD DATA
# ============================================

df = pd.read_csv('dataset/data_penjualan.csv')

print("===== DATA AWAL =====")
print(df.head())

# ============================================
# DATA WRANGLING
# ============================================

print("\n===== INFO DATASET =====")
print(df.info())

print("\n===== MISSING VALUE =====")
print(df.isnull().sum())

# Mengubah tipe data tanggal
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

# Menghapus data anomali
df = df[df['Price_Per_Unit'] > 0]

# ============================================
# ANALISIS 1
# PRODUK UNDERPERFORMER
# ============================================

plt.figure(figsize=(10,6))

plt.scatter(
    df['Price_Per_Unit'],
    df['Quantity']
)

plt.title('Analisis Produk Underperformer')
plt.xlabel('Price Per Unit')
plt.ylabel('Quantity')

plt.savefig('images/scatter_underperformer.png')

plt.close()

print("\nScatter Plot berhasil dibuat.")

# ============================================
# ANALISIS 2
# TREN PENJUALAN BULANAN
# ============================================

df['Month'] = df['Order_Date'].dt.to_period('M').astype(str)

monthly_sales = df.groupby('Month')['Total_Sales'].sum()

plt.figure(figsize=(12,6))

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker='o'
)

plt.title('Tren Penjualan Bulanan')
plt.xlabel('Bulan')
plt.ylabel('Total Sales')

plt.xticks(rotation=45)

plt.savefig('images/tren_penjualan.png')

plt.close()

print("Line Chart berhasil dibuat.")

# ============================================
# ANALISIS 3
# HEATMAP KORELASI
# ============================================

correlation = df[
    ['Total_Sales', 'Ad_Budget', 'Quantity']
].corr()

plt.figure(figsize=(8,5))

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm'
)

plt.title('Heatmap Korelasi')

plt.savefig('images/heatmap_korelasi.png')

plt.close()

print("Heatmap berhasil dibuat.")

# ============================================
# ANALISIS 4
# EFISIENSI KATEGORI PRODUK
# ============================================

kategori = df.groupby('Product_Category')[
    ['Total_Sales', 'Ad_Budget']
].sum()

kategori['Efisiensi'] = (
    kategori['Total_Sales'] /
    kategori['Ad_Budget']
)

kategori = kategori.sort_values('Efisiensi')

plt.figure(figsize=(10,6))

kategori['Efisiensi'].plot(kind='barh')

plt.title('Efisiensi Kategori Produk')
plt.xlabel('Efisiensi')

plt.savefig('images/efisiensi_kategori.png')

plt.close()

print("Bar Chart berhasil dibuat.")

# ============================================
# ANALISIS 5
# RFM ANALYSIS
# ============================================

snapshot_date = (
    df['Order_Date'].max() +
    dt.timedelta(days=1)
)

rfm = df.groupby('CustomerID').agg({
    'Order_Date': lambda x:
        (snapshot_date - x.max()).days,

    'Order_ID': 'count',

    'Total_Sales': 'sum'
})

rfm.columns = [
    'Recency',
    'Frequency',
    'Monetary'
]

print("\n===== HASIL RFM =====")
print(rfm.head())

plt.figure(figsize=(10,6))

plt.scatter(
    rfm['Frequency'],
    rfm['Monetary']
)

plt.title('RFM Analysis')
plt.xlabel('Frequency')
plt.ylabel('Monetary')

plt.savefig('images/rfm_analysis.png')

plt.close()

print("RFM Chart berhasil dibuat.")

# ============================================
# ANALISIS 6
# REGRESI LINEAR
# ============================================

X = df[['Ad_Budget']]
y = df['Total_Sales']

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)

print("\n===== HASIL REGRESI =====")

print(
    "Koefisien Iklan :",
    model.coef_[0]
)

print(
    "R2 Score :",
    model.score(X_test, y_test)
)

# ============================================
# UJI HIPOTESIS SEDERHANA
# ============================================

median_ad = df['Ad_Budget'].median()

iklan_tinggi = df[
    df['Ad_Budget'] > median_ad
]

iklan_rendah = df[
    df['Ad_Budget'] <= median_ad
]

print("\n===== UJI HIPOTESIS =====")

print(
    "Rata-rata Sales Iklan Tinggi :",
    iklan_tinggi['Total_Sales'].mean()
)

print(
    "Rata-rata Sales Iklan Rendah :",
    iklan_rendah['Total_Sales'].mean()
)

print("\n===== PROGRAM SELESAI =====")