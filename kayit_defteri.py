records = []


def add_record(records):
    # Kayıt için gerekli bilgileri kullanıcıdan al
    item_name = input("Malzeme adi: ")
    category = input("Kategori: ")
    date = input("Tarih: ")
    cost = float(input("Maliyet: "))

    # Bilgileri sözlük olarak listeye ekle
    record = {
        "item_name": item_name,
        "category": category,
        "date": date,
        "cost": cost,
    }
    records.append(record)

    return records


def show_records(records):
    # Liste bos ise kullaniciya bilgi ver
    if not records:
        print("Henüz kayıt bulunmuyor.")
        return

    # Listedeki her kaydin bilgilerini ekrana yazdir
    for record in records:
        print("Malzeme adı:", record["item_name"])
        print("Kategori:", record["category"])
        print("Tarih:", record["date"])
        print("Maliyet:", record["cost"])
        print()


def filter_by_category(records, category):
    # Eslesen kayitlari yeni bir listede biriktir
    filtered_records = []
    for record in records:
        if record["category"] == category:
            filtered_records.append(record)

    return filtered_records


def summarize_records(records):
    # Liste boş ise hesaplama yapmadan çık
    if not records:
        print("Özetlenecek kayıt bulunmuyor.")
        return

    # Toplam maliyeti ve en büyük maliyeti bul
    total_cost = 0
    largest_cost = records[0]["cost"]
    for record in records:
        total_cost += record["cost"]
        if record["cost"] > largest_cost:
            largest_cost = record["cost"]

    average_cost = total_cost / len(records)

    # Sonuçları ekrana yazdır
    print("Toplam maliyet:", total_cost)
    print("Ortalama maliyet:", average_cost)
    print("En büyük maliyet:", largest_cost)


# Kullanıcı çıkış seçeneğini girene kadar menüyü göster
while True:
    print("\n1 - Kayıt ekle")
    print("2 - Tüm kayıtları göster")
    print("3 - Kategoriye göre ara")
    print("4 - Özeti göster")
    print("0 - Çıkış")

    choice = input("Seçiminiz: ")

    if choice == "1":
        records = add_record(records)
    elif choice == "2":
        show_records(records)
    elif choice == "3":
        category = input("Aranacak kategori: ")
        matching_records = filter_by_category(records, category)
        show_records(matching_records)
    elif choice == "4":
        summarize_records(records)
    elif choice == "0":
        print("Program kapatılıyor.")
        break
    else:
        # Geçersiz seçimde menü yeniden gösterilir
        print("Geçersiz seçim. Lütfen tekrar deneyin.")