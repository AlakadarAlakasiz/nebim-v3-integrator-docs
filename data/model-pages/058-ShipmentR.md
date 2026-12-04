[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-58"></a>

## 58 — ShipmentR / Perakende satış irsaliyesi

Perakende satış irsaliyesi için Sevkiyat ve irsaliyeler grubundaki model. Somut factory tipi NebimV3.Shipments.RetailSale. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.Shipments.RetailSale`. Grup: Sevkiyat ve irsaliyeler. Örnek kanıtı: `metadata-template`.

Kısıtlı controller kabul envanteri: `NebimV3.Integrator.ShipmentController`. Kabul listesi, tüm action/CRUD işlemlerinin başarı garantisi değildir.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Kaynak/metadata şablonu; kurulumdaki zorunlu kodlar ayrıca doldurulur.

```json
{
  "ModelType": 58,
  "CustomerCode": "{{CustomerCode}}",
  "Description": "ÖRNEK Description",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "OperationDate": "2026-01-01T00:00:00",
  "IsReturn": false,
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
      "Price": 1
    }
  ]
}
```

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 58,
  "HeaderID": "{{exampleGuid}}",
  "CustomerCode": "{{CustomerCode}}",
  "Description": "ÖRNEK Description",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "OperationDate": "2026-01-01T00:00:00",
  "IsReturn": false,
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
      "Price": 1
    }
  ]
}
```

### Okuma / silme / şablon

GetModel için güvenilir yazılabilir anahtar adayı çıkarılamadı; uydurma HeaderID/Code gönderilmez.


`GET {{baseUrl}}/IntegratorService/NewModel?modelType=58` → `{"ModelType":58}`.

`NewModel` yalnız model kodunu döndürür; tüm alanları veya zorunlulukları içeren bir belge şablonu sağlamaz. Genel GetModel/Delete desteği ve iş anahtarları model bazında doğrulanmalıdır.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, isteğin model kodunu 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Kullanım senaryoları ve alan açıklamaları

Perakende sipariş ve sevk emri bağlantıları. Örnekler canlı serviste çalıştırılmamıştır; kurulum kodları, iş kuralları ve zorunluluklar ayrıca doğrulanmalıdır.

#### Siparişten perakende irsaliye

`IsOrderBase: true` ve mevcut `OrderLineID` ile sevk edilecek sipariş satırı seçilir. `UseOrderPrice` fiyatın siparişten kullanılmasıyla ilgili bayraktır; fiyat önceliği ve desteklenen akış ayrıca doğrulanmalıdır.

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

```json
{
  "ModelType": 58,
  "CustomerCode": "{{CustomerCode}}",
  "OfficeCode": "{{OfficeCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "ShippingDate": "2026-12-04T10:00:00",
  "IsCompleted": true,
  "StoreCode": "{{StoreCode}}",
  "IsOrderBase": true,
  "UseOrderPrice": false,
  "ShippingPostalAddressID": "{{ShippingPostalAddressID}}",
  "BillingPostalAddressID": "{{BillingPostalAddressID}}",
  "Lines": [
    {
      "OrderLineID": "{{OrderLineID}}",
      "Qty1": 1
    }
  ]
}
```

#### Sevk emri üzerinden işlem

Sevk emrine bağlı akışta `DispOrderLineID` kullanılır. `UseProcessFlow` süreç akışına ilişkin bayraktır; müşteri, depo ve sevk emrinin aynı işleme uygunluğu kontrol edilir.

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

```json
{
  "ModelType": 58,
  "CustomerCode": "{{CustomerCode}}",
  "OfficeCode": "{{OfficeCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "ShippingDate": "2026-12-04T10:00:00",
  "IsCompleted": true,
  "StoreCode": "{{StoreCode}}",
  "IsOrderBase": true,
  "UseProcessFlow": true,
  "Lines": [
    {
      "DispOrderLineID": "{{DispOrderLineID}}",
      "Qty1": 1,
      "SalespersonCode": "{{SalespersonCode}}"
    }
  ]
}
```

#### İrsaliyeyi faturaya dönüştürme

Mevcut perakende irsaliyesinden fatura oluşturmak ayrı bir servis eylemidir. `ShippingNumber` dönüştürülecek irsaliyenin numarasıdır; `InvoiceDate`, `Series` ve `SeriesNumber` oluşacak faturanın tarih ve seri bilgilerini belirtir.

`POST {{baseUrl}}/ShipmentService/ShipmentRToInvoice/{{token}}`

```json
{
  "ModelType": 0,
  "ShippingNumber": "{{ShippingNumber}}",
  "POSTerminalID": 1,
  "InvoiceDate": "2026-12-04",
  "Series": "{{Series}}",
  "SeriesNumber": 1,
  "IsCompleted": true
}
```

Bu gövde yalnız belirtilen özel eylem içindir; Model 58 ile genel kayıt isteği olarak gönderilmez. `POSTerminalID` alanının bu özel eylemdeki kabulü, numaralandırma kuralları ve irsaliyenin faturalanabilir durumu hedef sürümde doğrulanmalıdır. Başarı yanıtının biçimi canlıda doğrulanmamıştır. Zaman aşımında mevcut fatura oluşup oluşmadığı kontrol edilmeden tekrar dönüşüm istenmez.

#### İşlem ve doğrulama notları

Sipariş satırı ve sevk emri satırı farklı kimliklerdir. İrsaliyeyi faturaya dönüştürmek için ayrı `ShipmentService/ShipmentRToInvoice` eylemi bulunur; özel eylemin gövdesi `ModelType: 58` ile genel kayıt gövdesinin yerine kullanılmaz. Fatura oluşturma ayrı bir veri değiştirme işlemidir.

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
| Lines | `NebimV3.Shipments.ShipmentSaleLineList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-adf57cff8c9a) |
| OfficeCode | `System.String` | true | true | — | 20 | Scalar |
| SetDefaultLotForItem | `System.Boolean` | true | true | — | — | Scalar |
| AddRemainingOrdersOnInventory | `System.Boolean` | true | true | — | — | Scalar |
| CanAcceptUnDeliveredEShipments | `System.Boolean` | true | true | — | — | Scalar |
| ContactID | `System.Guid` | true | true | — | — | Scalar |
| CustomerASNNumber | `System.String` | true | true | — | 20 | Scalar |
| DeliveryCompanyCode | `System.String` | true | true | — | 10 | Scalar |
| Description | `System.String` | true | true | — | — | Scalar |
| DisableArrangeShipmentType | `System.Boolean` | true | true | — | — | Scalar |
| DisableLineUpdateValidation | `System.Boolean` | true | true | — | — | Scalar |
| DisablePossibleShipmentOrderQty | `System.Boolean` | true | true | — | — | Scalar |
| DisableProcessFlowValidation | `System.Boolean` | true | true | — | — | Scalar |
| DisableReturnReasonValidation | `System.Boolean` | true | true | — | — | Scalar |
| DisableValidatingItemInventory | `System.Boolean` | true | true | — | — | Scalar |
| EShipmentNumber | `System.String` | true | true | — | — | Scalar |
| EShipmentStatusCode | `NebimV3.Shipments.EShipmentStatus` | true | true | — | — | Scalar |
| EnableValidatingItemInventoryForPicking | `System.Boolean` | true | true | — | — | Scalar |
| ExportFileNumber | `System.String` | true | true | — | 30 | Scalar |
| FirstUseRemainingTolerance | `System.Boolean` | true | true | — | — | Scalar |
| ForceValidatingProductSerialNumberInventory | `System.Boolean` | true | true | — | — | Scalar |
| ImportFileNumber | `System.String` | true | true | — | 30 | Scalar |
| InternalDescription | `System.String` | true | true | — | — | Scalar |
| IsInstant | `System.Boolean` | true | true | — | — | Scalar |
| IsInstantWithRemainings | `System.Boolean` | true | true | — | — | Scalar |
| IsOrderBase | `System.Boolean` | true | true | — | — | Scalar |
| IsPickingBase | `System.Boolean` | true | true | — | — | Scalar |
| IsReturn | `System.Boolean` | true | true | — | — | Scalar |
| JournalDate | `System.DateTime` | true | true | — | — | Scalar |
| LogisticsCompanyBOL | `System.String` | true | true | — | 30 | Scalar |
| OperationDate | `System.DateTime` | true | true | — | — | Scalar |
| OperationTime | `System.TimeSpan` | true | true | — | — | Scalar |
| RoundsmanCode | `System.String` | true | true | — | 10 | Scalar |
| SectionCode | `System.String` | true | true | — | — | Scalar |
| Series | `System.String` | true | true | — | 5 | Scalar |
| SeriesNumber | `System.Decimal` | true | true | — | — | Scalar |
| ShipmentMethodCode | `System.String` | true | true | — | 10 | Scalar |
| ShipmentUBLExtensionsList | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Shipments.ShipmentUBLExtensions>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-580747938f06) |
| ShipmentVehicleDrivers | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Shipments.ShipmentVehicleDrivers>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-3651f12f8f45) |
| ShippingDate | `System.DateTime` | true | true | — | — | Scalar |
| ShippingNumber | `System.String` | true | true | — | 30 | Scalar |
| ShippingTime | `System.TimeSpan` | true | true | — | — | Scalar |
| ShouldCustomValidateIntegratedTransaction | `System.Boolean` | true | true | — | — | Scalar |
| ShouldValidateProductSerialNumber | `System.Boolean` | true | true | — | — | Scalar |
| StoreCode | `System.String` | true | true | — | 30 | Scalar |
| TransportModeDetail | `NebimV3.Shipments.ShipmentTransportModeDetail` | true | true | — | — | İç nesne [tip](../TYPES.md#t-5107edd62a95) |
| UseOrderPrice | `System.Boolean` | true | true | — | — | Scalar |
| WarehouseCode | `System.String` | true | true | — | 10 | Scalar |
| BillingPostalAddressID | `System.Guid` | true | true | — | — | Scalar |
| PaymentPlanCode | `System.String` | true | true | — | — | Scalar |
| ShippingPostalAddressID | `System.Guid` | true | true | — | — | Scalar |
| CreateStockRecord | `System.Boolean` | true | true | — | — | Scalar |
| CustomerCode | `System.String` | true | true | — | 30 | Scalar |
| CustomerTypeCode | `System.Byte` | true | true | — | — | Scalar |
| DefaultPreviousProcess | `NebimV3.ApplicationCommon.ProcessFlowCodes` | true | true | — | — | Scalar |
| TDisRate1 | `System.Double` | true | true | — | — | Scalar |
| TDisRate2 | `System.Double` | true | true | — | — | Scalar |
| TDisRate3 | `System.Double` | true | true | — | — | Scalar |
| TDisRate4 | `System.Double` | true | true | — | — | Scalar |
| TDisRate5 | `System.Double` | true | true | — | — | Scalar |
| UseProcessFlow | `System.Boolean` | true | true | — | — | Scalar |
