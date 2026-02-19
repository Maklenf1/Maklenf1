# Dolap Şikayet Bot

Bu proje, Dolap için şikayet metinlerini standart biçimde hazırlamak ve yerel olarak arşivlemek için hazırlanmış basit bir CLI aracıdır.

## Özellikler

- Şikayet kaydı oluşturma
- Kayıtları JSON dosyasında saklama
- Destek ekibine gönderilebilecek metni otomatik üretme

## Kurulum

Python 3.10+ yeterlidir. Ek paket gerektirmez.

## Kullanım

Yeni şikayet oluştur:

```bash
python3 dolap_sikayet_bot.py create \
  --username kullanici_adi \
  --order-id 123456 \
  --reason "Yanlış ürün" \
  --details "Satıcı ilanda farklı ürün gösterdi"
```

Kayıtlı şikayetleri listele:

```bash
python3 dolap_sikayet_bot.py list
```

Farklı veri dosyası kullanmak için:

```bash
python3 dolap_sikayet_bot.py --db my_complaints.json list
```

## Not

Bu araç otomatik spam gönderimi yapmaz; sadece kullanıcı tarafından girilen bilgileri düzenler ve kayıt altına alır.
