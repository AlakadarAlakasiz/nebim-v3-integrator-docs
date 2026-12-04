[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-65"></a>

## 65 — ReservationR / Perakende satış rezervasyonu

Perakende satış rezervasyonu için Rezervasyonlar grubundaki model. Somut factory tipi NebimV3.Reservations.RetailSale. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.Reservations.RetailSale`. Grup: Rezervasyonlar. Örnek kanıtı: `metadata-template`.

Kısıtlı controller kabul envanteri: `NebimV3.Integrator.ReservationController`. Kabul listesi, tüm action/CRUD işlemlerinin başarı garantisi değildir.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Genel kullanım şablonudur; asgari zorunlu alan listesi değildir. Kurulumdaki kodlar ve işlem kuralları ayrıca doğrulanır.

```json
{
  "ModelType": 65,
  "CustomerCode": "{{CustomerCode}}",
  "OfficeCode": "{{OfficeCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "IsOrderBase": true,
  "Lines": [
    {
      "OrderLineID": "{{OrderLineID}}",
      "Qty1": 1
    }
  ],
  "StoreCode": "{{StoreCode}}",
  "ReserveDate": "2026-12-04",
  "ReserveTypeCode": 1,
  "IsCompleted": true
}
```

### Kullanım senaryoları ve alan açıklamaları

Aşağıdaki kullanım örnekleri canlı serviste çalıştırılmamıştır; zorunlu alan listesi değildir. Kodlar, referanslar ve iş kuralları hedef kurulumda doğrulanmalıdır. Tarihler ISO biçiminde, model kodu ve miktarlar JSON sayı olarak gönderilir.

#### Sipariş satırına bağlı rezervasyon

`IsOrderBase` sipariş bağlantısını belirtir. `Lines[].OrderLineID` rezervasyon ayrılacak mevcut sipariş satırını, `Qty1` ayrılacak miktarı tanımlar.


Sipariş satırının müşteri, ürün ve depo bağlamı rezervasyonla uyumlu olmalıdır. Yeni GUID üretmek mevcut satır bağlantısı oluşturmaz. `AddRemainingOrdersOnInventory` kalan siparişlerin stok değerlendirmesine dahil edilmesini isteyen bayraktır; fiili stok hesabı ve sınırları hedef kurulumda doğrulanır. `ReserveTypeCode: 1` gösterim değeridir; anlamı ve kullanılabilirliği kurulum/sözleşmeden kontrol edilir. Rezervasyon tahsilat veya sevkiyat işlemi değildir.

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 65,
  "HeaderID": "{{exampleGuid}}",
  "CustomerCode": "{{CustomerCode}}",
  "Description": "ÖRNEK Description",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "IsReturn": false,
  "Lines": [
    {
      "LineID": "{{exampleGuid}}",
      "ItemTypeCode": 1,
      "ItemCode": "{{ItemCode}}",
      "ColorCode": "{{ColorCode}}",
      "ItemDim1Code": "{{ItemDim1Code}}",
      "ItemDim2Code": "{{ItemDim2Code}}",
      "ItemDim3Code": "{{ItemDim3Code}}",
      "Qty1": 1,
      "Qty2": 0
    }
  ]
}
```

### Okuma / silme / şablon

GetModel için güvenilir yazılabilir anahtar adayı çıkarılamadı; uydurma HeaderID/Code gönderilmez.


`GET {{baseUrl}}/IntegratorService/NewModel?modelType=65` → `{"ModelType":65}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, istek modelinin değerini 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

| Alan | CLR / JSON türü | Giriş | Çıkış | Anahtar | En fazla karakter | Not |
|---|---|---|---|---|---:|---|
| ApplicationCode | `System.String` | true | true | — | — | Scalar |
| ApplicationID | `System.Guid` | true | true | — | — | Scalar |
| AutoGenerateUniqueNumber | `System.Boolean` | true | true | — | — | Scalar |
| BlockCheckOutProcess | `System.Boolean` | true | true | — | — | Scalar |
| CheckByOperationDate | `System.Boolean` | true | false | — | — | Scalar |
| CompanyCode | `System.Decimal` | true | true | — | — | Scalar |
| DisableInsertDefaultAttributes | `System.Boolean` | true | true | — | — | Scalar |
| HeaderID | `System.Guid` | false | true | evet | — | readonly-scalar |
| IsCompleted | `System.Boolean` | true | true | — | — | Scalar |
| IsLocked | `System.Boolean` | true | true | — | — | Scalar |
| IsPrinted | `System.Boolean` | true | true | — | — | Scalar |
| Lines | `NebimV3.Reservations.ReserveLineList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-f339addf2c17) |
| OfficeCode | `System.String` | true | true | — | 20 | Scalar |
| AddRemainingOrdersOnInventory | `System.Boolean` | true | true | — | — | Scalar |
| ContactID | `System.Guid` | true | true | — | — | Scalar |
| Description | `System.String` | true | true | — | — | Scalar |
| DisableValidateItemInventoryOnBeforeDoSave | `System.Boolean` | true | true | — | — | Scalar |
| DisableValidatingItemInventory | `System.Boolean` | true | true | — | — | Scalar |
| FirstUseRemainingTolerance | `System.Boolean` | true | true | — | — | Scalar |
| InternalDescription | `System.String` | true | true | — | — | Scalar |
| IsOrderBase | `System.Boolean` | true | true | — | — | Scalar |
| IsReturn | `System.Boolean` | true | true | — | — | Scalar |
| ReserveDate | `System.DateTime` | true | true | — | — | Scalar |
| ReserveNumber | `System.String` | true | true | — | 30 | Scalar |
| ReserveTime | `System.TimeSpan` | true | true | — | — | Scalar |
| ReserveTypeCode | `NebimV3.Reservations.ReserveTypes` | true | true | — | — | Scalar |
| ShouldCustomValidateIntegratedTransaction | `System.Boolean` | true | true | — | — | Scalar |
| StoreCode | `System.String` | true | true | — | 30 | Scalar |
| ToWarehouseCode | `System.String` | true | true | — | — | Scalar |
| WarehouseCode | `System.String` | true | true | — | 10 | Scalar |
| CustomerCode | `System.String` | true | true | — | 30 | Scalar |
| CustomerTypeCode | `System.Byte` | true | true | — | — | Scalar |
