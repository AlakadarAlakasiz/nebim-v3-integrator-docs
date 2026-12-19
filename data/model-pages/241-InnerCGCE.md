[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-241"></a>

## 241 — InnerCGCE / Hediye kartı sayım denkleştirmesi

Hediye kartı sayım farklarını denkleştirme modelidir. Sınıf `InnerHeader` tabanındadır; işlem ayracı CEG olarak kullanılır. `StoreCode` varsa mağaza, aksi halde `OfficeCode` üzerinden ofis bağlamı seçilir; ikisi de tanımsızsa depo sahibi seçimi hata verir.

Somut kök: `NebimV3.InnerTransactions.CountingGiftCardEqualization`. Ürün paketi: **26.10.1**.

### Genel istek şablonu

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Alanların kullanımını gösteren kısmi şablondur; tam zorunlu alan listesi veya başarılı kayıt garantisi değildir. Kodlar, belge bağlamı ve ilgili iş kuralları tamamlanmalıdır.

```json
{
  "ModelType": 241,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "OperationDate": "2026-01-01T00:00:00",
  "CreateTransferForMissingGiftCard": false,
  "Lines": [
    {
      "ItemCode": "{{ItemCode}}",
      "Qty1": 1
    }
  ]
}
```

### Eksik kartlar için bağlı transfer

`CreateTransferForMissingGiftCard: true` seçildiğinde `SaveAsCompleted` sonrasında uygun kart satırlarından bağlı transfer oluşturma yolu vardır. `ToOfficeCode` ve `ToWarehouseCode` hedefi belirtir. Kaynak ve hedef kodları, kart seri numaraları ve kalan miktarlar doğrulanmalıdır. Genel `Lines` taban şeması özel sayım satırının bütün kart ayrıntılarını kapsamaz; yalnız miktar göndermek belirli kart seri numaralarını seçtiğinizi kanıtlamaz.

Silme akışı satırlardaki kart blokelerini çözme ve ilişkili transferi silme adımlarını içerir; genel, sınırsız cascade silme varsayılmaz.

### Örnek response

Aşağıdaki değerler yalnız sonuç kimliklerinin konumunu gösterir; tam yanıt veya canlı başarı yakalaması değildir. POST nesnesi ile sonradan yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 241,
  "HeaderID": "{{exampleGuid}}",
  "InnerNumber": "{{InnerNumber}}"
}
```

### Okuma, silme ve şablon

Belge numarasıyla yükleme aşağıdaki aday gövdeyle gösterilir; modelin yükleme akışı ve yetkileri doğrulanmalıdır.

`POST {{baseUrl}}/IntegratorService/GetModel/{{token}}`

```json
{
  "ModelType": 241,
  "InnerNumber": "{{InnerNumber}}"
}
```

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=241` yalnız model kodunu sağlar; tam alan şablonu değildir. Delete desteği, iş anahtarı, kilit ve ilişkili kayıt kuralları ayrıca değerlendirilir.

### Hata değerlendirmesi

HTTP durumuyla birlikte gövdedeki `ExceptionMessage`, `Exception` ve hata `StatusCode` alanları kontrol edilir. Zaman aşımında sonuç belirsiz kabul edilir; kayıt durumunu incelemeden yeni kimlikle tekrar gönderilmez.

### Satır tipleri

- [NebimV3.InnerTransactions.CountingGiftCardEqualizationLine](../TYPES.md#t-8a58488a81e5)

Satır tipi bağlantısı alan kapsamını gösterir; çalışma zamanındaki seçim ve özel koleksiyon davranışı model kurallarıyla birlikte değerlendirilir.

### Giriş / çıkış alanları

Tablo, mevcut taban sözleşmesinden korunan alanlarla yeni sınıfta doğrulanan bildirimleri birleştirir. Bütün kalıtılan alanların 26.10.1 sürümünde yeniden çıkarıldığı veya tüm iş kurallarının doğrulandığı iddia edilmez. Giriş/çıkış işaretleri genel aktarım kapsamını gösterir; zorunluluk ve varsayılan değeri belirlemez. Özel satır davranışları için tam şema kapsamı sınırlıdır.

| Alan | CLR / JSON türü | Giriş | Çıkış | En fazla karakter |
|---|---|---|---|---:|
| ApplicationCode | `System.String` | true | true | — |
| ApplicationID | `System.Guid` | true | true | — |
| AutoGenerateUniqueNumber | `System.Boolean` | true | true | — |
| BlockCheckOutProcess | `System.Boolean` | true | true | — |
| CheckByOperationDate | `System.Boolean` | true | false | — |
| CompanyCode | `System.Decimal` | true | true | — |
| DisableInsertDefaultAttributes | `System.Boolean` | true | true | — |
| HeaderID | `System.Guid` | false | true | — |
| IsCompleted | `System.Boolean` | true | true | — |
| IsLocked | `System.Boolean` | true | true | — |
| IsPrinted | `System.Boolean` | true | true | — |
| Lines | `NebimV3.InnerTransactions.InnerLineList` | true | true | — |
| OfficeCode | `System.String` | true | true | 20 |
| SetDefaultLotForItem | `System.Boolean` | true | true | — |
| DeliveryCompanyCode | `System.String` | true | true | 10 |
| Description | `System.String` | true | true | 200 |
| DisableArrangeShipmentType | `System.Boolean` | true | true | — |
| DisableItemValidation | `System.Boolean` | true | true | — |
| EShipmentNumber | `System.String` | true | true | — |
| EShipmentStatusCode | `System.Byte` | true | true | — |
| ExportFileNumber | `System.String` | true | true | 30 |
| FirstUseRemainingTolerance | `System.Boolean` | true | true | — |
| ImportFileNumber | `System.String` | true | true | 30 |
| InnerNumber | `System.String` | true | true | 30 |
| InnerProcessType | `NebimV3.ApplicationCommon.InnerProcessTypes` | true | true | — |
| InnerVehicleDrivers | `NebimV3.v3Entities.v3ElementItemList<NebimV3.InnerTransactions.InnerVehicleDrivers>` | true | true | — |
| IsInnerOrderBase | `System.Boolean` | true | true | — |
| IsPostingJournal | `System.Boolean` | true | true | — |
| IsTransferApproved | `System.Boolean` | true | true | — |
| JournalDate | `System.DateTime` | true | true | — |
| LogisticsCompanyBOL | `System.String` | true | true | 30 |
| OperationDate | `System.DateTime` | true | true | — |
| OperationTime | `System.TimeSpan` | true | true | — |
| RoundsmanCode | `System.String` | true | true | 10 |
| SectionCode | `System.String` | true | true | — |
| ServicemanCode | `System.String` | true | true | 10 |
| ShipmentMethodCode | `System.String` | true | true | 10 |
| ShouldValidateProductSerialNumber | `System.Boolean` | true | true | — |
| StoreCode | `System.String` | true | true | 30 |
| TransportModeDetail | `NebimV3.InnerTransactions.InnerTransportModeDetail` | true | true | — |
| WarehouseCode | `System.String` | true | true | 10 |
| CreateTransferForMissingGiftCard | `System.Boolean` | true | true | — |
| ToWarehouseCode | `System.String` | true | true | 30 |
| ToOfficeCode | `System.String` | true | true | 20 |

Alt tip: [somut satır sözleşmesi](../TYPES.md#t-8a58488a81e5).
