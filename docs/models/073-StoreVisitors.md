[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-73"></a>

## 73 — StoreVisitors / Mağaza ziyaretçileri

Mağaza ziyaretçileri için Cari hesaplar grubundaki model. Somut factory tipi NebimV3.CurrentAccounts.StoreVisitors. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.CurrentAccounts.StoreVisitors`. Grup: Cari hesaplar. Örnek kanıtı: `metadata-template`.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Alanların birlikte kullanımını gösteren istek şablonudur; asgari zorunlu alan listesi veya canlı başarı kaydı değildir. Yer tutucular ve kurulumdaki iş kuralları tamamlanmalıdır.

```json
{
  "ModelType": 73,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "CurrentDate": "2026-12-04T00:00:00",
  "CurrentHour": 10,
  "InVisitorCount": 22,
  "OutVisitorCount": 20
}
```

### Kullanım açıklamaları ve senaryolar

Bu bölüm 25.4.1.0 sözleşmesi temelinde hazırlanmıştır. İstekler canlı serviste çalıştırılmamıştır; alanların bulunması her iş akışında zorunlu oldukları veya her kurulumda aynı varsayılanla işlendiği anlamına gelmez.

#### Saatlik mağaza ziyaretçi sayısı

`CurrentDate` sayım gününü, `CurrentHour` saat dilimini, `InVisitorCount` ve `OutVisitorCount` giriş/çıkış sayılarını taşır. Saat byte, sayaçlar Int32 sayısal alanlardır; string gönderilmez. Aynı mağaza/gün/saat için tekrar isteğin üzerine yazma mı toplama mı yaptığı katalogdan kesinleşmez; sayaç aktarımını tekrarlamadan önce hedef kaydı kontrol edin.

#### Mağaza ve zaman dilimini eşleştirme

`OfficeCode` ve `StoreCode` sayacın bağlı olduğu ofis ve mağazayı belirtir. `CurrentDate` ile `CurrentHour` birlikte saatlik zaman dilimini tanımlar. Ofis, mağaza ve saat bağlamını her aktarımda aynı biçimde kurun; giriş/çıkış sayılarının dönem toplamı mı yoksa artış değeri mi olduğunu hedef kayıt davranışıyla doğrulayın. `StoreTypeCode` bu modelin katalogdaki giriş alanı değildir; mağaza türü seçmek amacıyla gövdeye eklenmez. Alan uzunluklarında aşağıdaki sürümlü sözleşme tablosu esas alınır.

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 73,
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "CurrentDate": "2026-01-01T00:00:00",
  "CurrentHour": 0,
  "InVisitorCount": 0
}
```

### Okuma / silme / şablon

Yazılabilir metadata anahtarları; iş kuralı/varlık doğrulaması ayrıca gerekir.

`POST {{baseUrl}}/IntegratorService/GetModel/{{token}}`

```json
{
  "ModelType": 73,
  "CompanyCode": 1,
  "CurrentDate": "2026-01-01T00:00:00",
  "CurrentHour": 0,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}"
}
```

Delete aynı iş anahtarıyla /IntegratorService/Delete/{token} üzerinden modelin kaynak silme kurallarını uygular. Lisans/yetki, kilitli/korunan kayıtlar ve FK davranışı ayrıca geçerlidir; generic cascade varsayılmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=73` → `{"ModelType":73}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, isteğin model kodunu 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

| Alan | CLR / JSON türü | Giriş | Çıkış | Anahtar | En fazla karakter | Not |
|---|---|---|---|---|---:|---|
| CompanyCode | `System.Decimal` | true | true | evet | — | Scalar |
| CurrentDate | `System.DateTime` | true | true | evet | — | Scalar |
| CurrentHour | `System.Byte` | true | true | evet | — | Scalar |
| InVisitorCount | `System.Int32` | true | true | — | — | Scalar |
| OfficeCode | `System.String` | true | true | evet | 5 | Scalar |
| OutVisitorCount | `System.Int32` | true | true | — | — | Scalar |
| StoreCode | `System.String` | true | true | evet | 30 | Scalar |
