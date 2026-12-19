[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-239"></a>

## 239 — OrderEXS / Masraf satış siparişi

Masraf satış siparişini oluşturur. Müşteri `CustomerCode`, alt müşteri `SubCurrAccID` ile ilişkilendirilir. Somut satır tipi `ExpenseSaleLine`, `OrderSaleLine` tabanından gelir. İşlem kodu EXS, müşteri hesap türü sınıf tarafından 3 olarak belirlenir; bunları genel istekte serbest yön seçimi alanı gibi kullanmayın. Factory sipariş varsayılanlarını uygular.

Somut kök: `NebimV3.Orders.ExpenseSale`. Ürün paketi: **26.10.1**.

### Genel istek şablonu

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Alanların kullanımını gösteren kısmi şablondur; tam zorunlu alan listesi veya başarılı kayıt garantisi değildir. Kodlar, belge bağlamı ve ilgili iş kuralları tamamlanmalıdır.

```json
{
  "ModelType": 239,
  "CustomerCode": "{{CustomerCode}}",
  "OfficeCode": "{{OfficeCode}}",
  "OrderDate": "2026-01-01T00:00:00",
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
  "ModelType": 239,
  "HeaderID": "{{exampleGuid}}",
  "OrderNumber": "{{OrderNumber}}"
}
```

### Okuma, silme ve şablon

Belge numarasıyla yükleme aşağıdaki aday gövdeyle gösterilir; modelin yükleme akışı ve yetkileri doğrulanmalıdır.

`POST {{baseUrl}}/IntegratorService/GetModel/{{token}}`

```json
{
  "ModelType": 239,
  "OrderNumber": "{{OrderNumber}}"
}
```

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=239` yalnız model kodunu sağlar; tam alan şablonu değildir. Delete desteği, iş anahtarı, kilit ve ilişkili kayıt kuralları ayrıca değerlendirilir.

### Hata değerlendirmesi

HTTP durumuyla birlikte gövdedeki `ExceptionMessage`, `Exception` ve hata `StatusCode` alanları kontrol edilir. Zaman aşımında sonuç belirsiz kabul edilir; kayıt durumunu incelemeden yeni kimlikle tekrar gönderilmez.

### Satır tipleri

- [NebimV3.Orders.ExpenseSaleLine](../TYPES.md#t-8f3ec9212bbe)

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
| Lines | `NebimV3.Orders.OrderSaleLineList<NebimV3.Orders.ExpenseSaleLine>` | true | true | — |
| OfficeCode | `System.String` | true | true | 20 |
| SetDefaultLotForItem | `System.Boolean` | true | true | — |
| ATAttributes | `NebimV3.Orders.OrderATAttributeList` | true | true | — |
| AllowValidateEmptyPrice | `System.Boolean` | true | true | — |
| CashRegisterInfos | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Orders.OrderCashRegisterInfo>` | true | true | — |
| ContactID | `System.Guid` | true | true | — |
| CreditableConfirmedDate | `System.DateTime` | true | true | — |
| CreditableConfirmedUser | `System.String` | true | true | 20 |
| DeliveryCompanyCode | `System.String` | true | true | 10 |
| Description | `System.String` | true | true | — |
| DiscountReasonCode | `System.Byte` | true | true | — |
| DocumentNumber | `System.String` | true | true | 30 |
| ExportFileNumber | `System.String` | true | true | 30 |
| FTAttributes | `NebimV3.Orders.OrderFTAttributeList` | true | true | — |
| GLTypeCode | `System.String` | true | true | 20 |
| ImportFileNumber | `System.String` | true | true | 30 |
| InternalDescription | `System.String` | true | true | — |
| IsCreditSale | `System.Boolean` | true | true | — |
| IsCreditableConfirmed | `System.Boolean` | true | true | — |
| IsInstantForOpenOrder | `System.Boolean` | true | true | — |
| IsProposalBased | `System.Boolean` | true | true | — |
| IsSalesViaInternet | `System.Boolean` | true | true | — |
| IsSuspended | `System.Boolean` | true | true | — |
| ItemBalanceProcessFlowCode | `NebimV3.ApplicationCommon.ProcessFlowCodes` | true | true | — |
| OrderDate | `System.DateTime` | true | true | — |
| OrderHeaderExtension | `NebimV3.Orders.OrderHeaderExtension` | true | true | — |
| OrderNumber | `System.String` | true | true | 30 |
| OrderTime | `System.TimeSpan` | true | true | — |
| OrdersViaInternetInfo | `NebimV3.Orders.OrdersViaInternetInfo` | true | true | — |
| POSTerminalID | `System.Int16` | true | true | — |
| PostalAddress | `NebimV3.ItemTransactions.TransactionPostalAddress` | true | true | — |
| RoundsmanCode | `System.String` | true | true | 10 |
| ShipmentMethodCode | `System.String` | true | true | 10 |
| ShouldCustomValidateIntegratedTransaction | `System.Boolean` | true | true | — |
| ShouldSaveITAttributes | `System.Boolean` | true | true | — |
| StoreCode | `System.String` | true | true | 30 |
| SurplusOrderQtyToleranceRate | `System.Double` | true | true | — |
| UserLocked | `System.Boolean` | true | true | — |
| WarehouseCode | `System.String` | true | true | 10 |
| AverageDueDate | `System.DateTime` | true | true | — |
| DOVCode | `System.String` | true | true | 10 |
| DocCurrencyCode | `System.String` | true | true | 10 |
| ExchangeRate | `System.Double` | true | true | — |
| ExchangeTypeCode | `System.Byte` | true | true | — |
| InsertRecordPaymentPlan | `System.Boolean` | true | false | — |
| IsTaxIncluded | `System.Boolean` | true | true | — |
| LocalCurrencyCode | `System.String` | true | true | 10 |
| PaymentPlanCode | `System.String` | true | true | — |
| PaymentTerm | `System.Int16` | true | true | — |
| SuppressItemDiscount | `System.Boolean` | true | true | — |
| TDisRate1 | `System.Double` | true | true | — |
| TDisRate2 | `System.Double` | true | true | — |
| TDisRate3 | `System.Double` | true | true | — |
| TDisRate4 | `System.Double` | true | true | — |
| TDisRate5 | `System.Double` | true | true | — |
| TaxExemptionCode | `System.Int16` | true | true | — |
| TaxTypeCode | `NebimV3.ItemTransactions.TaxTypes` | true | true | — |
| WithHoldingTaxTypeCode | `System.String` | true | true | 10 |
| BillingPostalAddressID | `System.Guid` | true | true | — |
| ShippingPostalAddressID | `System.Guid` | true | true | — |
| CustomerCode | `System.String` | true | true | 30 |
| SubCurrAccID | `System.Guid` | true | true | — |
| CurrAccTypeCode | `System.Byte` | false | false | — |

Alt tip: [somut satır sözleşmesi](../TYPES.md#t-8f3ec9212bbe).
