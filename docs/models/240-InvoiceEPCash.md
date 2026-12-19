[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-240"></a>

## 240 — InvoiceEPCash / Kasadan masraf alış faturası

Kasa hesap türüne bağlı masraf alış faturasıdır. `ExpensePurchase` tabanından türemiştir. Sınıfın hesap türü 7, varsayılan form türü `InvoiceEPCash` (34) olarak belirlenir. Model 23 ile aynı sınıf/işlem değildir. Kurucu borç entegrasyonunu devre dışı bırakır; özel işlemci kullanılır. Bu bilgiler bütün kasa, e-belge ve muhasebe kurallarının atlandığı anlamına gelmez.

Somut kök: `NebimV3.Invoices.ExpensePurchaseCash`. Ürün paketi: **26.10.1**.

### Genel istek şablonu

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Alanların kullanımını gösteren kısmi şablondur; tam zorunlu alan listesi veya başarılı kayıt garantisi değildir. Kodlar, belge bağlamı ve ilgili iş kuralları tamamlanmalıdır.

```json
{
  "ModelType": 240,
  "OfficeCode": "{{OfficeCode}}",
  "InvoiceDate": "2026-01-01T00:00:00",
  "Lines": [
    {
      "ItemTypeCode": 4,
      "ItemCode": "{{ExpenseItemCode}}",
      "Qty1": 1,
      "Price": 100
    }
  ]
}
```

### Örnek response

Aşağıdaki değerler yalnız sonuç kimliklerinin konumunu gösterir; tam yanıt veya canlı başarı yakalaması değildir. POST nesnesi ile sonradan yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 240,
  "HeaderID": "{{exampleGuid}}",
  "InvoiceNumber": "{{InvoiceNumber}}"
}
```

### Okuma, silme ve şablon

Belge numarasıyla yükleme aşağıdaki aday gövdeyle gösterilir; modelin yükleme akışı ve yetkileri doğrulanmalıdır.

`POST {{baseUrl}}/IntegratorService/GetModel/{{token}}`

```json
{
  "ModelType": 240,
  "InvoiceNumber": "{{InvoiceNumber}}"
}
```

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=240` yalnız model kodunu sağlar; tam alan şablonu değildir. Delete desteği, iş anahtarı, kilit ve ilişkili kayıt kuralları ayrıca değerlendirilir.

### Hata değerlendirmesi

HTTP durumuyla birlikte gövdedeki `ExceptionMessage`, `Exception` ve hata `StatusCode` alanları kontrol edilir. Zaman aşımında sonuç belirsiz kabul edilir; kayıt durumunu incelemeden yeni kimlikle tekrar gönderilmez.

### Satır tipleri

- [NebimV3.Invoices.InvoicePurchaseLine](../TYPES.md#t-250e97f408a6)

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
| Lines | `NebimV3.Invoices.InvoicePurchaseLineList` | true | true | — |
| OfficeCode | `System.String` | true | true | 20 |
| SetDefaultLotForItem | `System.Boolean` | true | true | — |
| ATAttributes | `NebimV3.Invoices.InvoiceATAttributeList` | true | true | — |
| AddRemainingOrdersOnInventory | `System.Boolean` | true | true | — |
| AllowValidateEmptyPrice | `System.Boolean` | true | true | — |
| AverageDueDate | `System.DateTime` | true | true | — |
| CashRegisterInfo | `NebimV3.Invoices.CashRegisterInfo` | true | true | — |
| CombineAllWithSingleWareHouseCode | `System.Boolean` | true | true | — |
| ContactID | `System.Guid` | true | true | — |
| DBSBankCode | `System.String` | true | true | 10 |
| DOVCode | `System.String` | true | true | 10 |
| DeliveryCompanyBarcode | `System.String` | true | true | 30 |
| DeliveryCompanyCode | `System.String` | true | true | 10 |
| Description | `System.String` | true | true | — |
| DisableEInvoiceValidateFromInbox | `System.Boolean` | true | false | — |
| DisableLineValidation | `System.Boolean` | true | true | — |
| DisableSummaryBackup | `System.Boolean` | true | true | — |
| DisableValidatingItemInventory | `System.Boolean` | true | true | — |
| DiscountReasonCode | `System.Byte` | true | true | — |
| DocCurrencyCode | `System.String` | true | true | 10 |
| DocumentTypeCode | `System.Byte` | true | true | — |
| EArchiveInvoiceConfirmation | `NebimV3.Invoices.EArchiveInvoiceConfirmation` | true | false | — |
| EArchivePrefixCode | `System.String` | true | true | — |
| EInvoiceAliasCode | `System.String` | true | true | — |
| EInvoiceNumber | `System.String` | true | true | — |
| EInvoiceStatusCode | `NebimV3.Invoices.EInvoiceStatus` | true | true | — |
| EMailAddress | `System.String` | true | true | — |
| ExchangeRate | `System.Double` | true | true | — |
| ExchangeTypeCode | `System.Byte` | true | true | — |
| ExpenseTypeCode | `System.Byte` | true | true | — |
| ExportFileNumber | `System.String` | true | true | 30 |
| FTAttributes | `NebimV3.Invoices.InvoiceFTAttributeList` | true | true | — |
| FirstUseRemainingTolerance | `System.Boolean` | true | true | — |
| FiscalPrintedState | `System.Byte` | true | true | — |
| FormType | `NebimV3.ApplicationCommon.FormTypes` | true | true | — |
| GLTypeCode | `System.String` | true | true | 20 |
| GSMNo | `System.String` | true | true | — |
| GetUnofficialInvoiceString | `System.Boolean` | true | true | — |
| ImportFileNumber | `System.String` | true | true | 30 |
| IntegrationDebitLines | `System.Collections.Generic.IEnumerable<NebimV3.Payments.DebitLine>` | true | false | — |
| InternalDescription | `System.String` | true | true | — |
| InvoiceDate | `System.DateTime` | true | true | — |
| InvoiceExchangeDifferencePaidChequeList | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Invoices.InvoiceExchangeDifferencePaidCheque>` | true | true | — |
| InvoiceHeaderExtension | `NebimV3.Invoices.InvoiceHeaderExtension` | true | true | — |
| InvoiceNumber | `System.String` | true | true | 30 |
| InvoiceSourceInfo | `NebimV3.Invoices.InvoiceSourceInfo` | true | true | — |
| InvoiceTime | `System.TimeSpan` | true | true | — |
| InvoiceUBLExtensionsList | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Invoices.InvoiceUBLExtensions>` | true | true | — |
| IsConstInvoiceTypeAsInvoice | `System.Boolean` | true | false | — |
| IsCreditSale | `System.Boolean` | true | true | — |
| IsOrderBase | `System.Boolean` | true | true | — |
| IsPickingBase | `System.Boolean` | true | true | — |
| IsProposalBased | `System.Boolean` | true | true | — |
| IsReportedSaleBase | `System.Boolean` | true | true | — |
| IsReturn | `System.Boolean` | true | true | — |
| IsSalesViaInternet | `System.Boolean` | true | true | — |
| IsShipmentBase | `System.Boolean` | true | true | — |
| IsSuspended | `System.Boolean` | true | true | — |
| IsTaxIncluded | `System.Boolean` | true | true | — |
| JournalDate | `System.DateTime` | true | true | — |
| LocalCurrencyCode | `System.String` | true | true | 10 |
| OnlineDBSWebServiceCode | `System.String` | true | true | 30 |
| OperationDate | `System.DateTime` | true | true | — |
| OperationTime | `System.TimeSpan` | true | true | — |
| PaymentTerm | `System.Int16` | true | true | — |
| PosTerminalID | `System.Int16` | true | true | — |
| PostalAddress | `NebimV3.ItemTransactions.TransactionPostalAddress` | true | true | — |
| RoundsmanCode | `System.String` | true | true | 10 |
| SalesViaInternetInfo | `NebimV3.Invoices.SalesViaInternetInfo` | true | true | — |
| SectionCode | `System.String` | true | true | — |
| SendInvoiceByEMail | `System.Boolean` | true | true | — |
| SendInvoiceBySMS | `System.Boolean` | true | true | — |
| Series | `System.String` | true | true | 5 |
| SeriesNumber | `System.Decimal` | true | true | — |
| ShipmentMethodCode | `System.String` | true | true | 10 |
| ShouldCustomValidateIntegratedTransaction | `System.Boolean` | true | true | — |
| ShouldPrintEArchiveOnSave | `System.Boolean` | true | true | — |
| SkipSubCurrAcc | `System.Boolean` | true | true | — |
| StoreCode | `System.String` | true | true | 30 |
| SuppressItemDiscount | `System.Boolean` | true | true | — |
| TDisRate1 | `System.Double` | true | true | — |
| TDisRate2 | `System.Double` | true | true | — |
| TDisRate3 | `System.Double` | true | true | — |
| TDisRate4 | `System.Double` | true | true | — |
| TDisRate5 | `System.Double` | true | true | — |
| TaxExemptionCode | `System.Int16` | true | true | — |
| TaxTypeCode | `NebimV3.ItemTransactions.TaxTypes` | true | true | — |
| TransportModeDetail | `NebimV3.Invoices.InvoiceTransportModeDetail` | true | true | — |
| UnofficialInvoiceString | `System.String` | false | true | — |
| UseOrderExchangeRate | `System.Boolean` | true | true | — |
| UseOrderLineDiscount | `System.Boolean` | true | true | — |
| UseOrderPrice | `System.Boolean` | true | false | — |
| WarehouseCode | `System.String` | true | true | 10 |
| WithHoldingTaxTypeCode | `System.String` | true | true | 10 |
| BillingPostalAddressID | `System.Guid` | true | true | — |
| PaymentPlanCode | `System.String` | true | true | — |
| ShippingPostalAddressID | `System.Guid` | true | true | — |
| SubCurrAccID | `System.Guid` | true | true | — |
| UseRequisitionBase | `System.Boolean` | true | true | — |
| VendorCode | `System.String` | true | true | 30 |
| VendorTypeCode | `NebimV3.ApplicationCommon.CurrAccTypes` | true | true | — |
| StoppageRate | `System.Double` | true | true | — |
| CurrAccTypeCode | `System.Byte` | false | false | — |

Alt tip: [somut satır sözleşmesi](../TYPES.md#t-250e97f408a6).
