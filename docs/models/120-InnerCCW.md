[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-120"></a>

## 120 — InnerCCW / Müşteri deposu sayımı

Müşteri deposu sayımı için İç stok işlemleri grubundaki model. Somut factory tipi NebimV3.InnerTransactions.CountingCustomerWarehouse. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.InnerTransactions.CountingCustomerWarehouse`. Grup: İç stok işlemleri. Örnek kanıtı: `metadata-template`.

Kısıtlı controller kabul envanteri: `NebimV3.Integrator.InnerController`. Kabul listesi, tüm action/CRUD işlemlerinin başarı garantisi değildir.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Kaynak/metadata şablonu; kurulumdaki zorunlu kodlar ayrıca doldurulur.

```json
{
  "ModelType": 120,
  "CustomerCode": "{{CustomerCode}}",
  "Description": "ÖRNEK Description",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "OperationDate": "2026-01-01T00:00:00",
  "OperationTime": "00:00:00",
  "ShipmentMethodCode": "{{ShipmentMethodCode}}",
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
      "Qty2": 0,
      "CurrencyCode": "TRY"
    }
  ]
}
```

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 120,
  "HeaderID": "{{exampleGuid}}",
  "CustomerCode": "{{CustomerCode}}",
  "Description": "ÖRNEK Description",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "OperationDate": "2026-01-01T00:00:00",
  "OperationTime": "00:00:00",
  "ShipmentMethodCode": "{{ShipmentMethodCode}}",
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
      "Qty2": 0,
      "CurrencyCode": "TRY"
    }
  ]
}
```

### Okuma / silme / şablon

GetModel için güvenilir yazılabilir anahtar adayı çıkarılamadı; uydurma HeaderID/Code gönderilmez.


`GET {{baseUrl}}/IntegratorService/NewModel?modelType=120` → `{"ModelType":120}`.

`NewModel` yalnız model kodunu döndürür; tüm alanları veya zorunlulukları içeren bir belge şablonu sağlamaz. Genel GetModel/Delete desteği ve iş anahtarları model bazında doğrulanmalıdır.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, isteğin model kodunu 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Kullanım senaryoları ve alan açıklamaları

Müşteri deposunda sayım. Örnekler canlı serviste çalıştırılmamıştır; kurulum kodları, iş kuralları ve zorunluluklar ayrıca doğrulanmalıdır.

#### Barkodla sayım satırı

`WarehouseCode` sayım yapılacak depoyu belirtir. Barkod ürün/varyantı, `Qty1` sayılan miktarı ifade eder. Müşteri deposu `CustomerCode` bağlamında seçilir.

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

```json
{
  "ModelType": 120,
  "CustomerCode": "{{CustomerCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "OperationDate": "2026-12-04T10:00:00",
  "Lines": [
    {
      "UsedBarcode": "{{UsedBarcode}}",
      "Qty1": 1
    }
  ]
}
```

#### İşlem ve doğrulama notları

Miktarı açıkça yazın; yalnız barkod göndermenin otomatik bir adet sayacağı varsayılmaz. Sayım fişi oluşturma ile stok sayım farklarını denkleştirme ayrı işlemlerdir; sayım kaydını otomatik stok düzeltmesi olarak değerlendirmeyin.

İsteklerde ISO tarih, sayısal miktar ve metin biçiminde kod/GUID kullanın. HTTP durumuyla birlikte gövdedeki iş hatalarını değerlendirin. Zaman aşımında işlem sonucunu sorgulamadan tekrar kayıt göndermeyin.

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
| Lines | `NebimV3.InnerTransactions.InnerLineList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-72dff8b065df) |
| OfficeCode | `System.String` | true | true | — | 20 | Scalar |
| SetDefaultLotForItem | `System.Boolean` | true | true | — | — | Scalar |
| DeliveryCompanyCode | `System.String` | true | true | — | 10 | Scalar |
| Description | `System.String` | true | true | — | 200 | Scalar |
| DisableArrangeShipmentType | `System.Boolean` | true | true | — | — | Scalar |
| DisableItemValidation | `System.Boolean` | true | true | — | — | Scalar |
| EShipmentNumber | `System.String` | true | true | — | — | Scalar |
| EShipmentStatusCode | `System.Byte` | true | true | — | — | Scalar |
| ExportFileNumber | `System.String` | true | true | — | 30 | Scalar |
| FirstUseRemainingTolerance | `System.Boolean` | true | true | — | — | Scalar |
| ImportFileNumber | `System.String` | true | true | — | 30 | Scalar |
| InnerNumber | `System.String` | true | true | — | 30 | Scalar |
| InnerProcessType | `NebimV3.ApplicationCommon.InnerProcessTypes` | true | true | — | — | Scalar |
| InnerVehicleDrivers | `NebimV3.v3Entities.v3ElementItemList<NebimV3.InnerTransactions.InnerVehicleDrivers>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-a5cace201f40) |
| IsInnerOrderBase | `System.Boolean` | true | true | — | — | Scalar |
| IsPostingJournal | `System.Boolean` | true | true | — | — | Scalar |
| IsTransferApproved | `System.Boolean` | true | true | — | — | Scalar |
| JournalDate | `System.DateTime` | true | true | — | — | Scalar |
| LogisticsCompanyBOL | `System.String` | true | true | — | 30 | Scalar |
| OperationDate | `System.DateTime` | true | true | — | — | Scalar |
| OperationTime | `System.TimeSpan` | true | true | — | — | Scalar |
| RoundsmanCode | `System.String` | true | true | — | 10 | Scalar |
| SectionCode | `System.String` | true | true | — | — | Scalar |
| ServicemanCode | `System.String` | true | true | — | 10 | Scalar |
| ShipmentMethodCode | `System.String` | true | true | — | 10 | Scalar |
| ShouldValidateProductSerialNumber | `System.Boolean` | true | true | — | — | Scalar |
| StoreCode | `System.String` | true | true | — | — | Scalar |
| TransportModeDetail | `NebimV3.InnerTransactions.InnerTransportModeDetail` | true | true | — | — | İç nesne [tip](../TYPES.md#t-3090e5bade58) |
| WarehouseCode | `System.String` | true | true | — | 10 | Scalar |
| CustomerCode | `System.String` | true | true | — | 30 | Scalar |
