[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-242"></a>

## 242 — SendGiftCardToDistributorStores / Distribütör mağazalara hediye kartı gönderimi

Factory, `StoreTransfer` nesnesini oluşturur ve `SendGiftCardToDistributorStores` seçeneğini true yapar. Ayrı bir entity sınıfı değildir. Gönderim amacı kök `ModelType: 242` ile seçilir; gövdeye aynı adlı bir boolean eklemek bu factory seçiminin yerine geçmez.

Somut kök: `NebimV3.Shipments.StoreTransfer`. Ürün paketi: **26.10.1**.

### Genel istek şablonu

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Alanların kullanımını gösteren kısmi şablondur; tam zorunlu alan listesi veya başarılı kayıt garantisi değildir. Kodlar, belge bağlamı ve ilgili iş kuralları tamamlanmalıdır.

```json
{
  "ModelType": 242,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "ToStoreCode": "{{ToStoreCode}}",
  "ToWarehouseCode": "{{ToWarehouseCode}}",
  "ShippingDate": "2026-01-01T00:00:00",
  "Lines": [
    {
      "ItemCode": "{{ItemCode}}",
      "Qty1": 1
    }
  ]
}
```

### Factory seçeneği ve yanıt sınırı

`SendGiftCardToDistributorStores` özelliği `NoTracking` işaretlidir ve genel property aktarımında giriş/çıkış alanı sayılmaz. Model 242 factory tarafından bu seçeneği açar. Sonradan sıradan mağaza transferi kaydını okumak, geçmişte hediye kartı gönderiminin yapıldığını veya bu geçici seçeneğin saklandığını tek başına göstermez. Kart satırları ve gerçek sevk etkileri ayrıca kontrol edilmelidir.

### Örnek response

Aşağıdaki değerler yalnız sonuç kimliklerinin konumunu gösterir; tam yanıt veya canlı başarı yakalaması değildir. POST nesnesi ile sonradan yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 242,
  "HeaderID": "{{exampleGuid}}",
  "ShippingNumber": "{{ShippingNumber}}"
}
```

### Okuma, silme ve şablon

Belge numarasıyla yükleme aşağıdaki aday gövdeyle gösterilir; modelin yükleme akışı ve yetkileri doğrulanmalıdır.

`POST {{baseUrl}}/IntegratorService/GetModel/{{token}}`

```json
{
  "ModelType": 242,
  "ShippingNumber": "{{ShippingNumber}}"
}
```

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=242` yalnız model kodunu sağlar; tam alan şablonu değildir. Delete desteği, iş anahtarı, kilit ve ilişkili kayıt kuralları ayrıca değerlendirilir.

### Hata değerlendirmesi

HTTP durumuyla birlikte gövdedeki `ExceptionMessage`, `Exception` ve hata `StatusCode` alanları kontrol edilir. Zaman aşımında sonuç belirsiz kabul edilir; kayıt durumunu incelemeden yeni kimlikle tekrar gönderilmez.

### Satır tipleri

- [NebimV3.Shipments.ShipmentLine](../TYPES.md#t-1fbbf67720ab)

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
| Lines | `NebimV3.Shipments.ShipmentLineList` | true | true | — |
| OfficeCode | `System.String` | true | true | 20 |
| SetDefaultLotForItem | `System.Boolean` | true | true | — |
| AddRemainingOrdersOnInventory | `System.Boolean` | true | true | — |
| CanAcceptUnDeliveredEShipments | `System.Boolean` | true | true | — |
| ContactID | `System.Guid` | true | true | — |
| CustomerASNNumber | `System.String` | true | true | 20 |
| DeliveryCompanyCode | `System.String` | true | true | 10 |
| Description | `System.String` | true | true | — |
| DisableArrangeShipmentType | `System.Boolean` | true | true | — |
| DisableLineUpdateValidation | `System.Boolean` | true | true | — |
| DisablePossibleShipmentOrderQty | `System.Boolean` | true | true | — |
| DisableProcessFlowValidation | `System.Boolean` | true | true | — |
| DisableReturnReasonValidation | `System.Boolean` | true | true | — |
| DisableValidatingItemInventory | `System.Boolean` | true | true | — |
| EShipmentNumber | `System.String` | true | true | — |
| EShipmentStatusCode | `NebimV3.Shipments.EShipmentStatus` | true | true | — |
| EnableValidatingItemInventoryForPicking | `System.Boolean` | true | true | — |
| ExportFileNumber | `System.String` | true | true | 30 |
| FirstUseRemainingTolerance | `System.Boolean` | true | true | — |
| ForceValidatingProductSerialNumberInventory | `System.Boolean` | true | true | — |
| ImportFileNumber | `System.String` | true | true | 30 |
| InternalDescription | `System.String` | true | true | — |
| IsInstant | `System.Boolean` | true | true | — |
| IsInstantWithRemainings | `System.Boolean` | true | true | — |
| IsOrderBase | `System.Boolean` | true | true | — |
| IsPickingBase | `System.Boolean` | true | true | — |
| IsReturn | `System.Boolean` | true | true | — |
| JournalDate | `System.DateTime` | true | true | — |
| LogisticsCompanyBOL | `System.String` | true | true | 30 |
| OperationDate | `System.DateTime` | true | true | — |
| OperationTime | `System.TimeSpan` | true | true | — |
| RoundsmanCode | `System.String` | true | true | 10 |
| SectionCode | `System.String` | true | true | — |
| Series | `System.String` | true | true | 5 |
| SeriesNumber | `System.Decimal` | true | true | — |
| ShipmentMethodCode | `System.String` | true | true | 10 |
| ShipmentUBLExtensionsList | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Shipments.ShipmentUBLExtensions>` | true | true | — |
| ShipmentVehicleDrivers | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Shipments.ShipmentVehicleDrivers>` | true | true | — |
| ShippingDate | `System.DateTime` | true | true | — |
| ShippingNumber | `System.String` | true | true | 30 |
| ShippingTime | `System.TimeSpan` | true | true | — |
| ShouldCustomValidateIntegratedTransaction | `System.Boolean` | true | true | — |
| ShouldValidateProductSerialNumber | `System.Boolean` | true | true | — |
| StoreCode | `System.String` | true | true | 30 |
| TransportModeDetail | `NebimV3.Shipments.ShipmentTransportModeDetail` | true | true | — |
| UseOrderPrice | `System.Boolean` | true | true | — |
| WarehouseCode | `System.String` | true | true | 10 |
| IsTransferApproved | `System.Boolean` | true | true | — |
| ShippingPostalAddressID | `System.Guid` | true | true | — |
| StoreTransferType | `NebimV3.Shipments.StoreTransferTypes` | true | true | — |
| ToStoreCode | `System.String` | true | true | 30 |
| ToWarehouseCode | `System.String` | true | true | 30 |
| SendGiftCardToDistributorStores | `System.Boolean` | false | false | — |

Alt tip: [somut satır sözleşmesi](../TYPES.md#t-1fbbf67720ab).
