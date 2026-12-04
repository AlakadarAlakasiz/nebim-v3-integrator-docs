[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-159"></a>

## 159 — ConvertPCAndPItoOrder / Potansiyel müşteri teklifini siparişe dönüştürme

Teklifi modelin belirttiği sipariş türüne dönüştürür. Başarı istek nesnesidir; oluşan sipariş kimliği bu yanıta eklenmez.

Somut kök: `Özel / dinamik işlem`. Grup: Özel işlemler. Örnek kanıtı: `source-operation-template`.

Kısıtlı controller kabul envanteri: `NebimV3.Integrator.ProposalController`. Kabul listesi, tüm action/CRUD işlemlerinin başarı garantisi değildir.

### Örnek request

`POST {{baseUrl}}/ProposalService/Post/{{token}}`

Kaynak/metadata şablonu; kurulumdaki zorunlu kodlar ayrıca doldurulur.

```json
{
  "ModelType": 159,
  "ProposalNumber": "{{ProposalNumber}}",
  "OrderDate": "2026-01-01",
  "OrderTime": "00:00:00",
  "OfficeCode": "{{OfficeCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "CreateReservation": false,
  "ReApplyDiscountOffers": false,
  "PriceOption": 0
}
```

### Kullanım senaryoları ve alan açıklamaları

Aşağıdaki kullanım örnekleri canlı serviste çalıştırılmamıştır; zorunlu alan listesi değildir. Kodlar, referanslar ve iş kuralları hedef kurulumda doğrulanmalıdır. Tarihler ISO biçiminde, model kodu ve miktarlar JSON sayı olarak gönderilir.

#### Tekliften sipariş oluşturma seçenekleri

`ProposalNumber` dönüşecek teklifi seçer. `OrderDate` ve `OrderTime` yeni siparişin tarih/saatini, `OfficeCode` ve `WarehouseCode` işlem bağlamını belirler.


`CreateReservation` rezervasyon oluşturma, `ReApplyDiscountOffers` kampanyaları yeniden uygulama talebidir. `PriceOption` için 0 teklif fiyatını kullanma, 1 fiyatı yeniden bulma kullanımını gösterir; desteklenen değerler ve hesaplama kuralları hedef sürümde doğrulanmalıdır. Bu işlem müşteri adayını müşteriye dönüştürme adımını da içerir; aday/müşteri eşleştirme kuralları ayrıca kontrol edilir. Başarı gövdesi istek nesnesi olabilir; oluşan sipariş kimliğinin otomatik ekleneceği varsayılmaz. Zaman aşımında yeni sipariş oluşturma isteği körlemesine tekrarlanmaz. İstek `POST {{baseUrl}}/ProposalService/Post/{{token}}` yoluna gönderilir.

### Örnek response

Kaynakta kök istek geri döner; değerler temsili. İşlemin başarılı olduğu kanıtı değildir.

```json
{
  "ModelType": 159,
  "ProposalNumber": "{{ProposalNumber}}",
  "OrderDate": "2026-01-01",
  "OrderTime": "00:00:00",
  "OfficeCode": "{{OfficeCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "CreateReservation": false,
  "ReApplyDiscountOffers": false,
  "PriceOption": 0
}
```

### Okuma / silme / şablon

Özel işlem için genel GetModel/Delete gövdesi uydurulmaz.


`GET {{baseUrl}}/IntegratorService/NewModel?modelType=159` → `{"ModelType":159}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, istek modelinin değerini 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

Sabit entity alan listesi yok; yukarıdaki dinamik işlem sözleşmesini kullanın.

Özel işlemde dinamik gövde esas alınır. Model163 tablosu yalnız doğrulanan baz header alanlarını,113 tablosu seçilen CustomerAttribute örneğini gösterir; selector ve özel nested gövdeler ayrıca ele alınır.
