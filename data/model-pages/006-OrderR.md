[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-6"></a>

## 6 — OrderR / Perakende satış siparişi

Perakende satış siparişi için Siparişler grubundaki model. Somut factory tipi NebimV3.Orders.RetailSale. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.Orders.RetailSale`. Grup: Siparişler. Örnek kanıtı: `metadata-template`.

Kısıtlı controller kabul envanteri: `NebimV3.Integrator.OrderController`. Kabul listesi, tüm action/CRUD işlemlerinin başarı garantisi değildir.

### 26.10.1 sözleşme notları

Perakende sipariş satırındaki `OrderLineExtension` özel girdisi, `OrderStatusCode` ve `DeliveryAssignDate` alanlarını taşır. İşlem kayıtlı sipariş satırının `LineID` değerini kullanır ve teslimat ataması işaretini true olarak ayarlar.

Mevcut siparişin satır ek bilgileri ayrı eylemle güncellenebilir:

`POST {{baseUrl}}/OrderService/ChangeOrderLineExtension/{{token}}`

```json
{
  "ModelType": 6,
  "OrderNumber": "{{OrderNumber}}",
  "Lines": [
    {
      "LineID": "{{OrderLineID}}",
      "OrderLineExtension": {
        "OrderStatusCode": "{{OrderStatusCode}}",
        "DeliveryAssignDate": "2026-01-01T00:00:00"
      }
    }
  ]
}
```

Siparişin doğrulanmış iş anahtarı ve mevcut satır kimlikleri kullanılmalıdır. Yeni GUID üretmek mevcut satırı seçmez. Eşleşmeyen satırlar bu eylemde atlanır; yanıtın dönmesi bütün istenen satırların güncellendiği anlamına gelmez. Yanıt model 6 sipariş nesnesidir. Bu özel satır girdisi genel metadata tablosunda tam şema olarak yer almayabilir.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Genel kullanım şablonudur; asgari zorunlu alan listesi değildir. Kurulumdaki kodlar ayrıca doldurulur. Ödeme içeren işlemlerde `Payments` kullanımı ve gerekliliği işlem türüne göre doğrulanmalıdır.

```json
{
  "ModelType": 6,
  "CustomerCode": "{{CustomerCode}}",
  "OfficeCode": "{{OfficeCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "OrderDate": "2026-12-04T10:00:00",
  "IsCompleted": true,
  "Lines": [
    {
      "ItemTypeCode": 1,
      "ItemCode": "{{ItemCode}}",
      "ColorCode": "{{ColorCode}}",
      "ItemDim1Code": "{{ItemDim1Code}}",
      "Qty1": 1,
      "PriceVI": 100
    }
  ],
  "POSTerminalID": 1,
  "StoreCode": "{{StoreCode}}",
  "StoreWarehouseCode": "{{StoreWarehouseCode}}",
  "Payments": [
    {
      "PaymentType": 2,
      "Code": "",
      "CreditCardTypeCode": "{{CreditCardTypeCode}}",
      "InstallmentCount": 1,
      "CurrencyCode": "TRY",
      "Amount": 100
    }
  ]
}
```

### Kullanım senaryoları ve alan açıklamaları

Aşağıdaki kullanım örnekleri canlı serviste çalıştırılmamıştır; zorunlu alan listesi değildir. Kodlar, referanslar ve iş kuralları hedef kurulumda doğrulanmalıdır. Tarihler ISO biçiminde, model kodu ve miktarlar JSON sayı olarak gönderilir.

#### Ürün kodu veya barkodla perakende sipariş

Ürün ve varyant bilgileri `Lines` dizisinde, tahsilat `Payments` dizisinde belirtilir. Barkodla ürün seçmek için satırdaki ürün alanları yerine `UsedBarcode` kullanımı aşağıda gösterilir. `POSTerminalID` ve `StoreWarehouseCode` sipariş sözleşmesindeki alan adlarıdır.

```json
{
  "Lines": [
    {
      "UsedBarcode": "{{UsedBarcode}}",
      "Qty1": 1,
      "PriceVI": 100,
      "ITAtt01": "{{ITAtt01}}",
      "SalespersonCode": "{{SalespersonCode}}"
    }
  ]
}
```

Bu parça sipariş gövdesindeki `Lines` alanını tanımlar. Barkod string olarak korunur; baştaki sıfırlar silinmez. `ITAtt01` işlem satırı özelliği, `SalespersonCode` satış temsilcisi tanım kodudur; ürün ve kurulumla uyumları kontrol edilir.

#### İndirim ve kampanya uygulama

Satır indirimi `LDisRate1` gibi satır alanlarıyla, özel indirim aktarımı `Discounts` ile ifade edilir. Kampanya uygulama isteği `ApplyCampaign` alanıyla gönderilebilir.

```json
{
  "ApplyCampaign": true,
  "Lines": [
    {
      "ItemTypeCode": 1,
      "ItemCode": "{{ItemCode}}",
      "ColorCode": "{{ColorCode}}",
      "ItemDim1Code": "{{ItemDim1Code}}",
      "Qty1": 1,
      "PriceVI": 100,
      "LDisRate1": 10
    }
  ],
  "Discounts": [
    {
      "DiscountTypeCode": 1,
      "Value": 5,
      "IsPercentage": true
    }
  ]
}
```

`Discounts` ve `ApplyCampaign` genel metadata tablosunda tam şemayla tanımlı değildir; kodlar, kampanya ile manuel indirimin birleşme sırası ve fiyat hesaplama davranışı hedef sürümde doğrulanmalıdır. Bu parça tam istek değildir. Tahsilat tutarını indirim öncesi fiyattan kopyalamayın; hesaplanan toplamı esas alın.

#### Puan, indirim kuponu ve kredi çeki

Puan kullanımı `UsedPoints`, kupon kullanımı `UsedVouchers` alanlarında belirtilir. Aşağıdaki parçalar alternatif kullanım alanlarını gösterir; aynı işlemde birlikte gönderilmeleri gerektiği anlamına gelmez.

```json
{
  "UsedPoints": [
    {
      "PointTypeCode": "{{PointTypeCode}}",
      "UsedAmount": 10
    }
  ],
  "UsedVouchers": [
    {
      "VoucherTypeCode": "{{VoucherTypeCode}}",
      "Rate": 10,
      "SerialNumber": "{{VoucherSerialNumber}}",
      "UsedAmount": 0
    }
  ]
}
```

Bu özel girdilerin tam şeması genel alan tablosunda yoktur. Puanın parasal karşılığı, `UsedAmount` birimi, kuponun oran/tutar önceliği ve seri doğrulaması hedef kurulumda kontrol edilir. `Payments` içinde `PaymentType: 7` ve `SerialNumber` ile kredi çeki kullanımı da hedef sürümde doğrulanması gereken ayrı bir ödeme senaryosudur. Kart tahsilatı ile bölüştürmede ödeme toplamı, hesaplanan belge toplamıyla uyumlu olmalıdır.

#### İnternet siparişi ve teslimat adresi

İnternet siparişinde `IsSalesViaInternet` true yapılır; satış sitesi ve ödeme açıklaması `OrdersViaInternetInfo` içinde, teslimat adresi `PostalAddress` içinde belirtilir.

```json
{
  "IsSalesViaInternet": true,
  "DeliveryCompanyCode": "{{DeliveryCompanyCode}}",
  "OrdersViaInternetInfo": {
    "SalesURL": "https://shop.example.com",
    "PaymentTypeCode": 1,
    "PaymentTypeDescription": "Kredi kartı",
    "PaymentAgent": "{{PaymentAgent}}",
    "PaymentDate": "2026-12-04T10:00:00"
  },
  "PostalAddress": {
    "Address": "{{DeliveryAddress}}",
    "CountryCode": "{{CountryCode}}",
    "StateCode": "{{StateCode}}",
    "CityCode": "{{CityCode}}",
    "DistrictCode": "{{DistrictCode}}"
  }
}
```

Bu bir ek alan parçasıdır. Müşteri kartındaki adres kullanılacaksa `BillingPostalAddressID` ve `ShippingPostalAddressID` ilgili müşterinin GUID değerleriyle gönderilebilir. `OrdersViaInternetInfo.PaymentTypeCode`, e-belge ödeme açıklaması enum’udur; `Payments[].PaymentType` ile aynı kod listesi değildir. Kart için internet bilgisi kodu 1’dir; tahsilat bloğundaki 2 eşlemesi ayrıca doğrulanmalıdır.

#### Dövizli sipariş

Belge para birimi `DocCurrencyCode`, kur bilgisi `ExchangeRate` ve `ExchangeTypeCode` ile belirtilir; tahsilatta `Payments[].CurrencyCode` ayrıca dikkate alınır.

```json
{
  "DocCurrencyCode": "USD",
  "ExchangeRate": 2,
  "Payments": [
    {
      "PaymentType": 2,
      "Code": "",
      "CreditCardTypeCode": "{{CreditCardTypeCode}}",
      "InstallmentCount": 1,
      "CurrencyCode": "USD",
      "Amount": 100
    }
  ]
}
```

Bu bir kök alan parçasıdır. Kur değeri gösterim amaçlıdır; güncel kur değildir. Fiyatın belge/yerel para karşılığı, kur tipi ve yuvarlama kuralları doğrulanmalıdır. Kurdan hareketle tutarı kendiliğinden bölmeyin veya çarpmayın.

#### Optik ürün bağlantısı

Optik sipariş bilgileri `OrderOpticalProducts` koleksiyonunda taşınır. `OrderOpticalProductID`, satır ile optik ürün bilgisinin ilişkilendirilmesinde kullanılan GUID’dir.

```json
{
  "OrderOpticalProducts": [
    {
      "OrderOpticalProductID": "{{OrderOpticalProductID}}",
      "ProtocolNumber": "{{ProtocolNumber}}"
    }
  ]
}
```

Bu bir ek alan parçasıdır. Satırdaki `OrderOpticalProductLine` özel girdisi ile `LeftRightFrame` ve `DistanceReading` değerlerinin tam şeması genel katalogdan doğrulanmamıştır; doğru alt tip ve kodlar belirlenmeden üretime gönderilmemelidir.

#### Teslimat yerini değiştirme

Mevcut siparişin teslimat ofisi, mağazası ve deposu özel eylem üzerinden değiştirilir. Yalnız gönderilen `OfficeCode`, `StoreCode`, `StoreWarehouseCode` alanları koşullu güncellenir.

`POST {{baseUrl}}/OrderService/ChangeDeliveryLocation/{{token}}`

```json
{
  "ModelType": 6,
  "OrderNumber": "{{OrderNumber}}",
  "OfficeCode": "{{DeliveryOfficeCode}}",
  "StoreCode": "{{DeliveryStoreCode}}",
  "StoreWarehouseCode": "{{DeliveryWarehouseCode}}"
}
```

Bu eylem ModelType 6 bekler. Siparişi numarayla yükleme desteği ve teslimat kısıtları hedef ortamda doğrulanmalıdır; yeni sipariş oluşturma isteği olarak kullanılmaz.

#### Siparişi faturaya dönüştürme

Fatura oluşturma ayrı bir servis işlemidir. `OrderHeaderID` siparişin başlık GUID’si, `OrderLineIDs[].LineID` faturalanacak mevcut sipariş satırının GUID’sidir.

`POST {{baseUrl}}/OrderService/OrderRToInvoice/{{token}}`

```json
{
  "ModelType": 0,
  "OrderHeaderID": "{{OrderHeaderID}}",
  "InvoiceDate": "2026-12-04",
  "Series": "{{Series}}",
  "SeriesNumber": 1,
  "OrderLineIDs": [
    {
      "LineID": "{{OrderLineID}}",
      "Qty1": 1
    }
  ],
  "Payments": [
    {
      "PaymentType": 2,
      "Code": "",
      "CreditCardTypeCode": "{{CreditCardTypeCode}}",
      "InstallmentCount": 1,
      "CurrencyCode": "TRY",
      "Amount": 100
    }
  ],
  "IsCompleted": true
}
```

Bu özel eylemin gövdesi genel `/IntegratorService/Post` çağrısında kullanılmaz. Seçili satır miktarı kalan faturalanabilir miktarla uyumlu olmalıdır. Ödeme ve seri numarası gereklilikleri hedef sürümde doğrulanır.

`Payments` özel entegratör girdisinin genel alan tablosunda tam şeması bulunmaz. Kart tanım kodu, ödeme türü eşlemesi, taksit sayısı ve tahsilat tutarı hedef sürümde doğrulanmalıdır; metadata’da görünmemesi isteğe bağlılık kanıtı değildir.

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 6,
  "HeaderID": "{{exampleGuid}}",
  "CustomerCode": "{{CustomerCode}}",
  "OrderNumber": "{{OrderNumber}}",
  "Description": "ÖRNEK Description",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "OrderDate": "2026-01-01T00:00:00",
  "DocCurrencyCode": "TRY",
  "LocalCurrencyCode": "TRY",
  "OrderTime": "00:00:00",
  "DocumentNumber": "{{DocumentNumber}}",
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
      "Price": 1,
      "Amount": 1,
      "CurrencyCode": "TRY"
    }
  ]
}
```

### Okuma / silme / şablon

Yazılabilir anahtar yok; kaynak LoadEntity normal setter yolundan aday belge numarası gösterilir. Model bazında yükleme akışı doğrulanmış değildir.

`POST {{baseUrl}}/IntegratorService/GetModel/{{token}}`

```json
{
  "ModelType": 6,
  "OrderNumber": "{{OrderNumber}}"
}
```

Delete aynı iş anahtarıyla /IntegratorService/Delete/{token} üzerinden modelin kaynak silme kurallarını uygular. Lisans/yetki, kilitli/korunan kayıtlar ve FK davranışı ayrıca geçerlidir; generic cascade varsayılmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=6` → `{"ModelType":6}`.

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
| Lines | `NebimV3.Orders.OrderSaleLineList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-f2e0a60b718c) |
| OfficeCode | `System.String` | true | true | — | 20 | Scalar |
| SetDefaultLotForItem | `System.Boolean` | true | true | — | — | Scalar |
| ATAttributes | `NebimV3.Orders.OrderATAttributeList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-a874ebf77d11) |
| AllowValidateEmptyPrice | `System.Boolean` | true | true | — | — | Scalar |
| CashRegisterInfos | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Orders.OrderCashRegisterInfo>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-f79d4a79b9dc) |
| ContactID | `System.Guid` | true | true | — | — | Scalar |
| CreditableConfirmedDate | `System.DateTime` | true | true | — | — | Scalar |
| CreditableConfirmedUser | `System.String` | true | true | — | 20 | Scalar |
| DeliveryCompanyCode | `System.String` | true | true | — | 10 | Scalar |
| Description | `System.String` | true | true | — | — | Scalar |
| DiscountReasonCode | `System.Byte` | true | true | — | — | Scalar |
| DocumentNumber | `System.String` | true | true | — | 30 | Scalar |
| ExportFileNumber | `System.String` | true | true | — | 30 | Scalar |
| FTAttributes | `NebimV3.Orders.OrderFTAttributeList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-661625dc9d97) |
| GLTypeCode | `System.String` | true | true | — | 20 | Scalar |
| ImportFileNumber | `System.String` | true | true | — | 30 | Scalar |
| InternalDescription | `System.String` | true | true | — | — | Scalar |
| IsCreditSale | `System.Boolean` | true | true | — | — | Scalar |
| IsCreditableConfirmed | `System.Boolean` | true | true | — | — | Scalar |
| IsInstantForOpenOrder | `System.Boolean` | true | true | — | — | Scalar |
| IsProposalBased | `System.Boolean` | true | true | — | — | Scalar |
| IsSalesViaInternet | `System.Boolean` | true | true | — | — | Scalar |
| IsSuspended | `System.Boolean` | true | true | — | — | Scalar |
| ItemBalanceProcessFlowCode | `NebimV3.ApplicationCommon.ProcessFlowCodes` | true | true | — | — | Scalar |
| OrderDate | `System.DateTime` | true | true | — | — | Scalar |
| OrderHeaderExtension | `NebimV3.Orders.OrderHeaderExtension` | true | true | — | — | İç nesne [tip](../TYPES.md#t-8bf8fc7661c4) |
| OrderNumber | `System.String` | true | true | — | 30 | Scalar |
| OrderTime | `System.TimeSpan` | true | true | — | — | Scalar |
| OrdersViaInternetInfo | `NebimV3.Orders.OrdersViaInternetInfo` | true | true | — | — | İç nesne [tip](../TYPES.md#t-14dae919b6d6) |
| POSTerminalID | `System.Int16` | true | true | — | — | Scalar |
| PostalAddress | `NebimV3.ItemTransactions.TransactionPostalAddress` | true | true | — | — | İç nesne [tip](../TYPES.md#t-45eaf6e9e256) |
| RoundsmanCode | `System.String` | true | true | — | 10 | Scalar |
| ShipmentMethodCode | `System.String` | true | true | — | 10 | Scalar |
| ShouldCustomValidateIntegratedTransaction | `System.Boolean` | true | true | — | — | Scalar |
| ShouldSaveITAttributes | `System.Boolean` | true | true | — | — | Scalar |
| StoreCode | `System.String` | true | true | — | 30 | Scalar |
| SurplusOrderQtyToleranceRate | `System.Double` | true | true | — | — | Scalar |
| UserLocked | `System.Boolean` | true | true | — | — | Scalar |
| WarehouseCode | `System.String` | true | true | — | 10 | Scalar |
| AverageDueDate | `System.DateTime` | true | true | — | — | Scalar |
| DOVCode | `System.String` | true | true | — | 10 | Scalar |
| DocCurrencyCode | `System.String` | true | true | — | 10 | Scalar |
| ExchangeRate | `System.Double` | true | true | — | — | Scalar |
| ExchangeTypeCode | `System.Byte` | true | true | — | — | Scalar |
| InsertRecordPaymentPlan | `System.Boolean` | true | false | — | — | Scalar |
| IsTaxIncluded | `System.Boolean` | true | true | — | — | Scalar |
| LocalCurrencyCode | `System.String` | true | true | — | 10 | Scalar |
| PaymentPlanCode | `System.String` | true | true | — | — | Scalar |
| PaymentTerm | `System.Int16` | true | true | — | — | Scalar |
| SuppressItemDiscount | `System.Boolean` | true | true | — | — | Scalar |
| TDisRate1 | `System.Double` | true | true | — | — | Scalar |
| TDisRate2 | `System.Double` | true | true | — | — | Scalar |
| TDisRate3 | `System.Double` | true | true | — | — | Scalar |
| TDisRate4 | `System.Double` | true | true | — | — | Scalar |
| TDisRate5 | `System.Double` | true | true | — | — | Scalar |
| TaxExemptionCode | `System.Int16` | true | true | — | — | Scalar |
| TaxTypeCode | `NebimV3.ItemTransactions.TaxTypes` | true | true | — | — | Scalar |
| WithHoldingTaxTypeCode | `System.String` | true | true | — | 10 | Scalar |
| BillingPostalAddressID | `System.Guid` | true | true | — | — | Scalar |
| ShippingPostalAddressID | `System.Guid` | true | true | — | — | Scalar |
| CustomerCode | `System.String` | true | true | — | 30 | Scalar |
| CustomerTypeCode | `System.Byte` | true | true | — | — | Scalar |
| GuarantorContactID | `System.Guid` | true | true | — | — | Scalar |
| GuarantorContactID2 | `System.Guid` | true | true | — | — | Scalar |
| IncotermCode1 | `System.String` | true | true | — | — | Scalar |
| IncotermCode2 | `System.String` | true | true | — | — | Scalar |
| OrderLineLinkedProducts | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Orders.OrderLineLinkedProduct>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-31de324a8088) |
| OrderOpticalProducts | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Orders.OrderOpticalProduct>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-31d914be6ecd) |
| PaymentMethodCode | `System.String` | true | true | — | 20 | Scalar |
| StoreWarehouseCode | `System.String` | true | true | — | 10 | Scalar |
| TransactionLineLinkedProducts | `NebimV3.v3Entities.v3ElementItemList` | true | true | — | — | Dizi; somut satır çözülemedi |
| UseEmptyPct | `System.Boolean` | true | true | — | — | Scalar |
