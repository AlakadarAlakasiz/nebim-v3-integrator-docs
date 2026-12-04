[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-23"></a>

## 23 — InvoiceEP / Gider alış faturası

Gider alış faturası için Faturalar grubundaki model. Somut factory tipi NebimV3.Invoices.ExpensePurchase. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.Invoices.ExpensePurchase`. Grup: Faturalar. Örnek kanıtı: `metadata-template`.

Kısıtlı controller kabul envanteri: `NebimV3.Integrator.InvoiceController`. Kabul listesi, tüm action/CRUD işlemlerinin başarı garantisi değildir.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Genel metadata alanları ve kullanım girdilerini birlikte gösteren şablondur; asgari zorunlu alan listesi değildir. Özel ödeme, indirim veya satır girdilerinin gerekliliği işlem türüne ve hedef sürüme göre doğrulanmalıdır. Kurulumdaki kodlar ayrıca doldurulur.

```json
{
  "ModelType": 23,
  "VendorCode": "{{VendorCode}}",
  "InvoiceNumber": "{{InvoiceNumber}}",
  "Description": "ÖRNEK Description",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "OperationDate": "2026-01-01T00:00:00",
  "InvoiceDate": "2026-01-01T00:00:00",
  "IsReturn": false,
  "DocCurrencyCode": "TRY",
  "LocalCurrencyCode": "TRY",
  "OperationTime": "00:00:00",
  "InvoiceTime": "00:00:00",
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
  ],
  "Payments": [
    {
      "PaymentType": 1,
      "Code": "{{CashAccountCode}}",
      "CreditCardTypeCode": "",
      "InstallmentCount": 1,
      "CurrencyCode": "TRY",
      "Amount": 1
    }
  ]
}
```


### Masraf faturası, cari türü ve ödeme

Masraf faturası `VendorCode` ile belirlenen hesaba bağlanır. `VendorTypeCode: 1` tedarikçi, `8` personel anlamındadır. Personel giderinde personel hesabı; tedarikçi giderinde tedarikçi hesabı kullanılmalıdır. `ExpenseTypeCode` masraf tipini belirtir; kodun iş anlamını hedef kurulumdan alın.

Masraf satırında `ItemCode`, `ItemTypeCode`, `Qty1` ve fiyat kullanılır. `ItemTypeCode: 4` kullanımını masraf kartının gerçek tipiyle doğrulayın. Satırlara `CostCenterCode` ve `CostCenterRates` ile masraf merkezi bilgisi verilebildiği gösterilmiştir; `CostCenterCode` alanı satırın genel metadata şemasında görünmediğinden desteği ayrıca doğrulanmalıdır. Dağıtım oranlarının birimi ve toplamı için kurulum kuralları geçerlidir.

`Discounts` ile yüzde indirim aktarımı özel bir girdi biçimidir. `DiscountTypeCode`, `Value` ve `IsPercentage` alanlarının kabulü ve hesaplama sırası genel metadata'da doğrulanmış değildir; yalnız bu alanları göndererek indirimin kesin uygulanacağı varsayılmaz.

`Payments` ödeme içeren masraf faturasıyla birlikte gösterilir; genel metadata tablosunda görünmemesi isteğe bağlı olduğunu göstermez. Desteği, zorunluluğu ve ödeme kodları işlem türüne göre doğrulanmalıdır. Nakit için `PaymentType: 1`, kasa hesabı için `Code` gösterilmiştir. Tahsilat/ödeme tutarı vergi ve indirimlerden sonraki hesaplanan belge toplamıyla eşleştirilmelidir.

Aşağıdaki kullanım isteği canlı başarı yakalaması değildir. Kodlar ve GUID yer tutucuları hedef işlemden alınır; JSON örneği doğrudan servis gövdesine yazılır.

```json
{
  "ModelType": 23,
  "VendorCode": "{{VendorCode}}",
  "VendorTypeCode": 1,
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "InvoiceDate": "2026-12-04T10:00:00",
  "ExpenseTypeCode": 1,
  "Lines": [
    {
      "ItemCode": "{{ExpenseItemCode}}",
      "ItemTypeCode": 4,
      "Qty1": 1,
      "Price": 100
    }
  ],
  "Payments": [
    {
      "PaymentType": 1,
      "Code": "{{CashAccountCode}}",
      "CreditCardTypeCode": "",
      "InstallmentCount": 1,
      "CurrencyCode": "TRY",
      "Amount": 100
    }
  ],
  "IsCompleted": true
}
```

### Ödeme yöntemleri ve tutar kontrolü

`Payments` bloğunda 1 nakit, 2 kredi kartı, 3 satışta kredi çeki/hediye kartı, 4 banka havalesi/EFT, 7 iadede kredi çeki/hediye kartı kullanımı gösterilir. Bu özel kodların kabulü ve işlem türüyle uyumu hedef sürümde doğrulanmalıdır; her yöntem her modelde destekleniyor sayılmaz.

Nakit için `Code` kasa hesabıdır; havalede banka/ödeme hesabını, kartla ödemede `CreditCardTypeCode` kart tanımını, kredi çeki kullanımında `Code` seri numarasını taşır. Boş kod ile geçerli hesap kodunu eşdeğer saymayın. Kredi çeki satış faturasıyla kartın ödeme aracı olarak kullanılması ayrı işlemlerdir.

`Amount` JSON sayı, `CurrencyCode` string gönderilir. Para tutarını kültüre bağlı virgüllü metne çevirmeyin. Taksit sayısı için kabul edilen değerleri kurulumdan alın. Birden fazla ödeme satırı kullanılacaksa toplam ödeme, indirim/puan ve hesaplanan belge toplamıyla birlikte kontrol edilir.

Alanların metadata’da bulunması iş kuralları bakımından isteğe bağlı olduklarını göstermez. HTTP durumuyla birlikte `ExceptionMessage`, `Exception` ve gövdedeki hata `StatusCode` değerlendirilir. Zaman aşımında ilk işlemin sonucu sorgulanmadan yeniden yazma yapılmaz.

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 23,
  "HeaderID": "{{exampleGuid}}",
  "VendorCode": "{{VendorCode}}",
  "InvoiceNumber": "{{InvoiceNumber}}",
  "Description": "ÖRNEK Description",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "OperationDate": "2026-01-01T00:00:00",
  "InvoiceDate": "2026-01-01T00:00:00",
  "IsReturn": false,
  "DocCurrencyCode": "TRY",
  "LocalCurrencyCode": "TRY",
  "OperationTime": "00:00:00",
  "InvoiceTime": "00:00:00",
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
  "ModelType": 23,
  "InvoiceNumber": "{{InvoiceNumber}}"
}
```

Delete aynı iş anahtarıyla /IntegratorService/Delete/{token} üzerinden modelin kaynak silme kurallarını uygular. Lisans/yetki, kilitli/korunan kayıtlar ve FK davranışı ayrıca geçerlidir; generic cascade varsayılmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=23` → `{"ModelType":23}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, istek modelinin `ModelType` değerini 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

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
| Lines | `NebimV3.Invoices.InvoicePurchaseLineList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-250e97f408a6) |
| OfficeCode | `System.String` | true | true | — | 20 | Scalar |
| SetDefaultLotForItem | `System.Boolean` | true | true | — | — | Scalar |
| ATAttributes | `NebimV3.Invoices.InvoiceATAttributeList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-740c5188793c) |
| AddRemainingOrdersOnInventory | `System.Boolean` | true | true | — | — | Scalar |
| AllowValidateEmptyPrice | `System.Boolean` | true | true | — | — | Scalar |
| AverageDueDate | `System.DateTime` | true | true | — | — | Scalar |
| CashRegisterInfo | `NebimV3.Invoices.CashRegisterInfo` | true | true | — | — | İç nesne [tip](../TYPES.md#t-90e82861f934) |
| CombineAllWithSingleWareHouseCode | `System.Boolean` | true | true | — | — | Scalar |
| ContactID | `System.Guid` | true | true | — | — | Scalar |
| DBSBankCode | `System.String` | true | true | — | 10 | Scalar |
| DOVCode | `System.String` | true | true | — | 10 | Scalar |
| DeliveryCompanyBarcode | `System.String` | true | true | — | 30 | Scalar |
| DeliveryCompanyCode | `System.String` | true | true | — | 10 | Scalar |
| Description | `System.String` | true | true | — | — | Scalar |
| DisableEInvoiceValidateFromInbox | `System.Boolean` | true | false | — | — | Scalar |
| DisableLineValidation | `System.Boolean` | true | true | — | — | Scalar |
| DisableSummaryBackup | `System.Boolean` | true | true | — | — | Scalar |
| DisableValidatingItemInventory | `System.Boolean` | true | true | — | — | Scalar |
| DiscountReasonCode | `System.Byte` | true | true | — | — | Scalar |
| DocCurrencyCode | `System.String` | true | true | — | 10 | Scalar |
| DocumentTypeCode | `System.Byte` | true | true | — | — | Scalar |
| EArchiveInvoiceConfirmation | `NebimV3.Invoices.EArchiveInvoiceConfirmation` | true | false | — | — | İç nesne [tip](../TYPES.md#t-30411ac2d02d) |
| EArchivePrefixCode | `System.String` | true | true | — | — | Scalar |
| EInvoiceAliasCode | `System.String` | true | true | — | — | Scalar |
| EInvoiceNumber | `System.String` | true | true | — | — | Scalar |
| EInvoiceStatusCode | `NebimV3.Invoices.EInvoiceStatus` | true | true | — | — | Scalar |
| EMailAddress | `System.String` | true | true | — | — | Scalar |
| ExchangeRate | `System.Double` | true | true | — | — | Scalar |
| ExchangeTypeCode | `System.Byte` | true | true | — | — | Scalar |
| ExpenseTypeCode | `System.Byte` | true | true | — | — | Scalar |
| ExportFileNumber | `System.String` | true | true | — | 30 | Scalar |
| FTAttributes | `NebimV3.Invoices.InvoiceFTAttributeList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-5db01423ff6d) |
| FirstUseRemainingTolerance | `System.Boolean` | true | true | — | — | Scalar |
| FiscalPrintedState | `System.Byte` | true | true | — | — | Scalar |
| FormType | `NebimV3.ApplicationCommon.FormTypes` | true | true | — | — | Scalar |
| GLTypeCode | `System.String` | true | true | — | 20 | Scalar |
| GSMNo | `System.String` | true | true | — | — | Scalar |
| GetUnofficialInvoiceString | `System.Boolean` | true | true | — | — | Scalar |
| ImportFileNumber | `System.String` | true | true | — | 30 | Scalar |
| IntegrationDebitLines | `System.Collections.Generic.IEnumerable<NebimV3.Payments.DebitLine>` | true | false | — | — | Scalar |
| InternalDescription | `System.String` | true | true | — | — | Scalar |
| InvoiceDate | `System.DateTime` | true | true | — | — | Scalar |
| InvoiceExchangeDifferencePaidChequeList | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Invoices.InvoiceExchangeDifferencePaidCheque>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-5da09791c9c4) |
| InvoiceHeaderExtension | `NebimV3.Invoices.InvoiceHeaderExtension` | true | true | — | — | İç nesne [tip](../TYPES.md#t-e0ae35b311ec) |
| InvoiceNumber | `System.String` | true | true | — | 30 | Scalar |
| InvoiceSourceInfo | `NebimV3.Invoices.InvoiceSourceInfo` | true | true | — | — | İç nesne [tip](../TYPES.md#t-c97d3c070769) |
| InvoiceTime | `System.TimeSpan` | true | true | — | — | Scalar |
| InvoiceUBLExtensionsList | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Invoices.InvoiceUBLExtensions>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-56b539ca998a) |
| IsConstInvoiceTypeAsInvoice | `System.Boolean` | true | false | — | — | Scalar |
| IsCreditSale | `System.Boolean` | true | true | — | — | Scalar |
| IsOrderBase | `System.Boolean` | true | true | — | — | Scalar |
| IsPickingBase | `System.Boolean` | true | true | — | — | Scalar |
| IsProposalBased | `System.Boolean` | true | true | — | — | Scalar |
| IsReportedSaleBase | `System.Boolean` | true | true | — | — | Scalar |
| IsReturn | `System.Boolean` | true | true | — | — | Scalar |
| IsSalesViaInternet | `System.Boolean` | true | true | — | — | Scalar |
| IsShipmentBase | `System.Boolean` | true | true | — | — | Scalar |
| IsSuspended | `System.Boolean` | true | true | — | — | Scalar |
| IsTaxIncluded | `System.Boolean` | true | true | — | — | Scalar |
| JournalDate | `System.DateTime` | true | true | — | — | Scalar |
| LocalCurrencyCode | `System.String` | true | true | — | 10 | Scalar |
| OnlineDBSWebServiceCode | `System.String` | true | true | — | 30 | Scalar |
| OperationDate | `System.DateTime` | true | true | — | — | Scalar |
| OperationTime | `System.TimeSpan` | true | true | — | — | Scalar |
| PaymentTerm | `System.Int16` | true | true | — | — | Scalar |
| PosTerminalID | `System.Int16` | true | true | — | — | Scalar |
| PostalAddress | `NebimV3.ItemTransactions.TransactionPostalAddress` | true | true | — | — | İç nesne [tip](../TYPES.md#t-45eaf6e9e256) |
| RoundsmanCode | `System.String` | true | true | — | 10 | Scalar |
| SalesViaInternetInfo | `NebimV3.Invoices.SalesViaInternetInfo` | true | true | — | — | İç nesne [tip](../TYPES.md#t-cf89a1e677d7) |
| SectionCode | `System.String` | true | true | — | — | Scalar |
| SendInvoiceByEMail | `System.Boolean` | true | true | — | — | Scalar |
| SendInvoiceBySMS | `System.Boolean` | true | true | — | — | Scalar |
| Series | `System.String` | true | true | — | 5 | Scalar |
| SeriesNumber | `System.Decimal` | true | true | — | — | Scalar |
| ShipmentMethodCode | `System.String` | true | true | — | 10 | Scalar |
| ShouldCustomValidateIntegratedTransaction | `System.Boolean` | true | true | — | — | Scalar |
| ShouldPrintEArchiveOnSave | `System.Boolean` | true | true | — | — | Scalar |
| SkipSubCurrAcc | `System.Boolean` | true | true | — | — | Scalar |
| StoreCode | `System.String` | true | true | — | 30 | Scalar |
| SuppressItemDiscount | `System.Boolean` | true | true | — | — | Scalar |
| TDisRate1 | `System.Double` | true | true | — | — | Scalar |
| TDisRate2 | `System.Double` | true | true | — | — | Scalar |
| TDisRate3 | `System.Double` | true | true | — | — | Scalar |
| TDisRate4 | `System.Double` | true | true | — | — | Scalar |
| TDisRate5 | `System.Double` | true | true | — | — | Scalar |
| TaxExemptionCode | `System.Int16` | true | true | — | — | Scalar |
| TaxTypeCode | `NebimV3.ItemTransactions.TaxTypes` | true | true | — | — | Scalar |
| TransportModeDetail | `NebimV3.Invoices.InvoiceTransportModeDetail` | true | true | — | — | İç nesne [tip](../TYPES.md#t-133677e62c6f) |
| UnofficialInvoiceString | `System.String` | false | true | — | — | readonly-scalar |
| UseOrderExchangeRate | `System.Boolean` | true | true | — | — | Scalar |
| UseOrderLineDiscount | `System.Boolean` | true | true | — | — | Scalar |
| UseOrderPrice | `System.Boolean` | true | false | — | — | Scalar |
| WarehouseCode | `System.String` | true | true | — | 10 | Scalar |
| WithHoldingTaxTypeCode | `System.String` | true | true | — | 10 | Scalar |
| BillingPostalAddressID | `System.Guid` | true | true | — | — | Scalar |
| PaymentPlanCode | `System.String` | true | true | — | — | Scalar |
| ShippingPostalAddressID | `System.Guid` | true | true | — | — | Scalar |
| SubCurrAccID | `System.Guid` | true | true | — | — | Scalar |
| UseRequisitionBase | `System.Boolean` | true | true | — | — | Scalar |
| VendorCode | `System.String` | true | true | — | 30 | Scalar |
| VendorTypeCode | `NebimV3.ApplicationCommon.CurrAccTypes` | true | true | — | — | Scalar |
| StoppageRate | `System.Double` | true | true | — | — | Scalar |
