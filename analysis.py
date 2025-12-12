import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

def ensure_folders():
    os.makedirs("outputs", exist_ok = True)
    os.makedirs("outputs/charts", exist_ok = True)

def load_data(csv_path):
    df = pd.read_csv(csv_path)
    return df

def show_preview(df):
    print("İlk 5 Kayıt:")
    print(df.head())

    print("\nVeri Seti Bilgileri:")
    df.info()

def add_total_sales(df):
    df["TotalSales"] = df["Price"] * df["Quantity"]
    return df

def show_basic_metrics(df):
    total_revenue = df["TotalSales"].sum()
    average_price = df["Price"].mean()
    total_orders = df["OrderID"].nunique()

    print("\nToplam Satış Tutarı Eklenmiş Veri:")
    print(df)

    print("\nToplam Ciro: ", total_revenue)
    print("Ortalama Ürün Fiyatı: ", average_price)
    print("Toplam Sipariş Sayısı: ", total_orders)

def get_product_sales(df):
    product_sales = (
        df.groupby("Product")["TotalSales"].sum().sort_values(ascending = False)
    )

    print("\nÜrün Bazlı Satışlar:")
    print(product_sales)

    return product_sales

def get_category_sales(df):
    category_sales = (
        df.groupby("Category")["TotalSales"].sum().sort_values(ascending = False)
    )

    print("\nKategori Bazlı Satışlar:")
    print(category_sales)

    return category_sales

def get_daily_sales(df):
    df["OrderDate"] = pd.to_datetime(df["OrderDate"])

    daily_sales = (
        df.groupby("OrderDate")["TotalSales"].sum()
    )

    print("\nGünlük Satışlar:")
    print(daily_sales)

    return daily_sales

def save_report(df, product_sales, category_sales, daily_sales):
    ensure_folders()

    total_revenue = df["TotalSales"].sum()
    average_price = df["Price"].mean()
    total_orders = df["OrderID"].nunique()

    report_path = "outputs/report.txt"

    with open(report_path, "w", encoding = "utf-8") as report:
        report.write("SATIŞ VERİSİ ANALİZ RAPORU\n")

        report.write("=" * 30 + "\n\n")

        report.write("TEMEL METRİKLER\n")
        report.write(f"Toplam Ciro: {total_revenue}\n")
        report.write(f"Ortalama Ürün Fiyatı: {average_price}\n")
        report.write(f"Toplam Sipariş Sayısı: {total_orders}\n\n")

        report.write("=" * 30 + "\n\n")

        report.write("ÜRÜN BAZLI SATIŞLAR (Toplam)\n")
        report.write(product_sales.to_string() + "\n\n")

        report.write("=" * 30 + "\n\n")

        report.write("KATEGORİ BAZLI SATIŞLAR (Toplam)\n")
        report.write(category_sales.to_string() + "\n\n")

        report.write("=" * 30 + "\n\n")

        report.write("GÜNLÜK SATIŞLAR (Toplam)\n")
        report.write(daily_sales.to_string() + "\n")

        report.write("=" * 30 + "\n\n")
        
        top_product = product_sales.index[0]
        top_product_revenue = product_sales.iloc[0]

        top_category = category_sales.index[0]
        top_category_revenue = category_sales.iloc[0]

        best_day = daily_sales.index[daily_sales.values.argmax()]
        best_day_revenue = daily_sales.max()

        report.write(f"- En çok gelir getiren ürün: {top_product} ({top_product_revenue})\n")
        report.write(f"- En çok gelir getiren kategori: {top_category} ({top_category_revenue})\n")
        report.write(f"- En yüksek satış yapılan gün: {best_day.date()} ({best_day_revenue})\n")

    print(f"\nRapor Kaydedildi: {report_path}")

def plot_category_sales(category_sales):
    ensure_folders()

    plt.figure()
    category_sales.plot(kind = "bar")

    plt.title("Kategori Bazlı Toplam Satış")
    plt.xlabel("Kategori")
    plt.ylabel("Toplam Satış")
    plt.tight_layout()
    
    plt.savefig("outputs/charts/category_sales.png")
    plt.close()

    print("\nGrafik Kaydedildi: outputs/charts/category_sales.png")


def plot_daily_sales(daily_sales):
    ensure_folders()

    plt.figure()
    daily_sales.plot(kind = "line", marker = "o")

    plt.title("Günlük Toplam Satış")
    plt.xlabel("Tarih")
    plt.ylabel("Toplam Satış")
    plt.tight_layout()
    
    plt.savefig("outputs/charts/daily_sales.png")
    plt.close()

    print("\nGrafik Kaydedildi: outputs/charts/daily_sales.png")

def run_cli_menu():
    csv_path = "data/sales_data.csv"

    df = None
    product_sales = None
    category_sales = None
    daily_sales = None

    while True:
        print("\n==============================")
        print("  SATIŞ VERİSİ ANALİZ  ")
        print("==============================")

        print("1) Veri Setini Yükle ve Önizle")
        print("2) Analizleri Çalıştır (Ürün / Kategori / Günlük)")
        print("3) Grafikleri Oluştur (PNG)")
        print("4) Raporu Kaydet (TXT)")
        print("0) Çıkış")

        choice = input("Seçiminizi giriniz: ")
        if choice == "1":
            df = load_data(csv_path)
            show_preview(df)

            print("\nVeri Seti başarıyla yüklendi")

        elif choice == "2":
            if df is None:
                print("\nÖnce veri setini yüklemelisiniz (1. seçenek)")
                continue

            df = add_total_sales(df)
            show_basic_metrics(df)

            product_sales = get_product_sales(df)
            category_sales = get_category_sales(df)
            daily_sales = get_daily_sales(df)

            print("\nAnalizler başarıyla tamamlandı")

        elif choice == "3":
            if category_sales is None or daily_sales is None:
                print("\nÖnce analizleri çalıştırmalısınız (2. seçenek)")
                continue

            plot_category_sales(category_sales)
            plot_daily_sales(daily_sales)

            print("\nGrafikler başarıyla oluşturuldu ve kaydedildi")

        elif choice == "4":
            if df is None or product_sales is None or category_sales is None or daily_sales is None:
                print("\nÖnce analizleri çalıştırmalısınız (2. seçenek)")
                continue

            save_report(df, product_sales, category_sales, daily_sales)

        elif choice == "0":
            print("\nÇıkış yapılıyor...")
            break

        else:
            print("\nGeçersiz seçim, Tekrar deneyiniz.")

def main():
    run_cli_menu()

if __name__ == "__main__":
    main()    
