# 8 — InvoiceR / Perakende satış faturası: zenginleştirme taslağı

[Mevcut model sayfası](../models/008-InvoiceR.md) · [HTTP ve hata rehberi](../HTTP-AND-ERRORS.md)

Bu rehber, 25.4.1.0 sözleşmesi temelinde perakende satış faturası oluşturma, ürün seçimi ve tahsilat senaryolarını açıklar. Örnekler canlı serviste çalıştırılmamıştır; özel ödeme ve puan alanlarının desteği hedef sürümde ayrıca doğrulanmalıdır. Müşteri, adres, barkod, hesap ve belge kimlikleri yer tutucularla gösterilmiştir.

## Bu model ne için kullanılır?

`ModelType: 8`, perakende satış faturasıdır. Factory kökü `NebimV3.Integrator.Models.RetailInvoiceShipmentBase`; satır koleksiyonunun katalogdaki eleman tipi `NebimV3.Invoices.InvoiceLine` olarak görünür.

```http
POST {{baseUrl}}/IntegratorService/Post/{{token}}
Content-Type: application/json; charset=utf-8
```

Önce `ModelType: 1` ve `Validate: true` ile Connect çağrısı yapılır. Dönen token, istek adresindeki `{{token}}` alanına yerleştirilir. JSON nesnesi doğrudan gövdeye yazılır.

## Kullanım senaryoları

| Senaryo | İlgili alanlar | Kullanım açıklaması |
|---|---|---|
| Ürün koduyla satış ve kart tahsilatı | `Lines`, `Payments` | Ürün ve varyant bilgileriyle satış satırları, kart bilgileriyle tahsilat hazırlanır |
| Barkodla satış ve puan kullanımı | `UsedBarcode`, `UsedPoints`, `Payments` | Ürün barkodla seçilir; puan kullanımından sonra kalan tutar tahsil edilir |
| Havale ile satış | `Payments`, adres ID'leri | Banka/ödeme tanımı ve müşteri adresleri faturaya bağlanır |
| İnternet satışı | `SalesViaInternetInfo`, kargo ve e-posta alanları | Satış sitesi, ödeme yöntemi ve gönderim bilgileri belirtilir |
| İrsaliyeye bağlı fatura | `IsShipmentBase`, `ShipmentLineID` | Fatura satırı mevcut irsaliye satırına bağlanır |
| Dövizli fiyat bilgisi | `ActualPrice`, `ActualPriceCurrencyCode`, `ActualPriceExchangeRate` | Fiyatın para birimi ve kur bilgileri belirtilir; hesaplama önceliği hedef sürümde doğrulanmalıdır |
| Mevcut faturaya ödeme gönderme | `InvoiceNumber`, `Payments` | Fatura numarasıyla belge hedeflenir; ödeme ekleme/güncelleme ve tekrar davranışı doğrulanmadan kullanılmamalıdır |

## 1. Ürün koduyla satış ve kart ödemesi

Satış satırları `Lines`, kart tahsilatı `Payments` dizisinde tanımlanır. Aşağıdaki istek bir adet ürünün 100 TRY tutarında kartla satılmasını gösterir. **Asgari zorunlu alan listesi veya canlıda doğrulanmış istek değildir.** `Payments` özel entegratör girdisidir; genel alan tablosunda tam şeması bulunmadığından hedef sürümdeki desteği ayrıca doğrulanmalıdır.

```json
{
  "ModelType": 8,
  "CustomerCode": "{{CustomerCode}}",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "PosTerminalID": 1,
  "InvoiceDate": "2026-12-04T10:00:00",
  "Description": "Örnek perakende satış",
  "IsSalesViaInternet": false,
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

`CompanyCode: 1`, `PosTerminalID: 1` ve diğer kodlar hedef kurulumdan alınmalıdır. `IsCompleted: true`, işlemin tamamlanması amacıyla gönderilir; kayıt başarısı servis yanıtından kontrol edilir.

### Kullanılan alanların açıklaması

| Alan | Kullanım | Doğrulama durumu |
|---|---|---|
| `CustomerCode` | Satışın bağlanacağı perakende müşteri kodu | Katalogda string, en fazla 30 karakter |
| `OfficeCode`, `StoreCode`, `WarehouseCode` | İşlemin ofis, mağaza ve depo bağlamı | Katalogda string; sırasıyla 20, 30, 10 karakter |
| `PosTerminalID` | Örnekte kullanılan POS terminali | Katalogda Int16; gerçek değer kuruluma bağlı |
| `Lines[].ItemCode` ve varyant alanları | Ürün, renk ve beden/boyut seçimi | Satır sözleşmesinde mevcut; varyant gereksinimi ürüne bağlı |
| `Lines[].Qty1` | Birinci birimde miktar | Satır sözleşmesinde mevcut |
| `Lines[].PriceVI` | Satış satırının fiyatı | Decimal giriş alanı; `Price` ile hesaplama önceliği doğrulanmış değil |
| `Payments[].PaymentType` | Kart tahsilatı için 2, havale için 4 kullanımı gösterilir | Özel ödeme bloğunun tam şeması katalogda yok; kod eşlemesi hedef sürümde doğrulanmalı |
| `Payments[].CreditCardTypeCode` | Tahsilatta kullanılacak kart tanım kodu | Gerçek kod kuruluma bağlı |
| `Payments[].InstallmentCount` | Ödeme bloğundaki taksit sayısı | Tek çekim için 1 kullanımı gösterilir; desteklenen değerler ayrıca doğrulanmalı |

Bu örnekte 1 × 100 fiyat ve 100 ödeme aynı tutarı anlatır. İndirim, puan, vergi veya döviz devreye girdiğinde tahsilat toplamını bu basit çarpımdan türetmeyin; hesaplanmış belge toplamıyla karşılaştırın.

## 2. Barkodla satış ve puan kullanımı

Barkodla ürün seçmek için satış satırında `UsedBarcode` kullanılır. `Lines` dizisine barkod, miktar ve fiyat bilgileri yazılır:

```json
{
  "Lines": [
    {
      "UsedBarcode": "{{UsedBarcode}}",
      "Qty1": 1,
      "PriceVI": 100
    }
  ]
}
```

`UsedBarcode` katalogda string ve en fazla 60 karakterdir. Barkodu sayı olarak göndermeyin; baştaki sıfırlar kaybolabilir. Barkodun ürün ve varyanta çözülmesi hedef kurulumda kontrol edilmelidir.

Puan kullanımı `UsedPoints` dizisinde, kalan tahsilat `Payments` dizisinde belirtilir. Aşağıdaki senaryo, 100 TRY tutarındaki satışta puan karşılığının 10 TRY kabul edildiği ve kalan 90 TRY'nin kartla tahsil edildiği durumu gösterir. Bu alanlar fatura gövdesinin köküne eklenir; parça bağımsız bir fatura isteği değildir:

```json
{
  "UsedPoints": [
    {
      "PointTypeCode": "{{PointTypeCode}}",
      "UsedAmount": 10
    }
  ],
  "Payments": [
    {
      "PaymentType": 2,
      "Code": "",
      "CreditCardTypeCode": "{{CreditCardTypeCode}}",
      "InstallmentCount": 1,
      "CurrencyCode": "TRY",
      "Amount": 90
    }
  ]
}
```

`PointTypeCode` kullanılacak puan türünü, `UsedAmount` kullanım değerini belirtir. Bu özel bloğun şeması mevcut genel alan tablosunda doğrulanmamıştır. Puanın parasal karşılığı ve `UsedAmount` birimi hedef kurulumda doğrulanmalıdır; 10 puanın her kurulumda 10 TRY karşılığı olduğu varsayılmaz.

## 3. Havale ile ödeme

Havale tahsilatı için `Payments` dizisinde ödeme türü ve banka/ödeme tanım kodu belirtilir. Aşağıdaki parça 236 TRY tahsilatı gösterir. Fatura gövdesine eklenirken tutar, faturanın hesaplanan toplamına uyarlanmalıdır. `PaymentType: 4` eşlemesi hedef sürümde doğrulanmalıdır.

```json
{
  "Payments": [
    {
      "PaymentType": 4,
      "Code": "{{BankPaymentCode}}",
      "CreditCardTypeCode": "",
      "InstallmentCount": 1,
      "CurrencyCode": "TRY",
      "Amount": 236
    }
  ]
}
```

`Code` alanındaki değerin hedef kurulumda hangi banka/ödeme tanımına karşılık geldiği doğrulanmalıdır. Bu blok Model 98 banka havalesi kaydıyla aynı sözleşme sayılmaz. Fatura adresi `BillingPostalAddressID`, teslimat adresi `ShippingPostalAddressID` GUID alanlarıyla belirtilebilir; adres kimlikleri ilgili müşteriden alınmalıdır.

## 4. İnternet satışı bilgileri

İnternet satışı için `IsSalesViaInternet` true yapılır. Satış sitesi ve ödeme bilgileri `SalesViaInternetInfo` içinde; kargo ve e-posta bilgileri fatura gövdesinin kökünde belirtilir. Aşağıdaki parça bu ek alanları gösterir:

```json
{
  "IsSalesViaInternet": true,
  "DeliveryCompanyCode": "{{DeliveryCompanyCode}}",
  "ShipmentMethodCode": "{{ShipmentMethodCode}}",
  "EMailAddress": "customer@example.com",
  "SendInvoiceByEMail": true,
  "SalesViaInternetInfo": {
    "SalesURL": "https://shop.example.com",
    "PaymentTypeCode": 1,
    "PaymentTypeDescription": "Kredi kartı ile ödeme",
    "PaymentDate": "2026-12-04T10:00:00",
    "SendDate": "2026-12-04T14:00:00"
  }
}
```

Bu parçanın alanları katalogda mevcuttur. `SalesViaInternetInfo.PaymentTypeCode`, `eArchivePaymentType` enum'udur: 1 CreditCard, 2 EFT, 3 Door, 4 Mediator, 5 Other, 0 None. **Bu kodlar `Payments[].PaymentType` ile aynı kod listesi değildir.** İnternet satışı bilgisinde kart için 1 kullanılır; kart tahsilatı bloğunda gösterilen değer 2'dir ve hedef sürümde doğrulanmalıdır.

E-posta gönderme isteği ve internet satışı bilgileri, e-Arşiv oluşturma/gönderme işleminin başarıyla tamamlandığını tek başına göstermez. Kurulumun e-belge süreci ayrıca doğrulanır.

## 5. İrsaliyeye bağlı fatura

İrsaliyeye bağlı fatura oluştururken `IsShipmentBase` true yapılır ve fatura satırı `ShipmentLineID` ile mevcut irsaliye satırına bağlanır. Aşağıdaki senaryoda sipariş bağlantısı için `IsOrderBase` de true gönderilir. İki bayrağın birlikte gerekip gerekmediği belgenin işlem akışına göre doğrulanmalıdır.

```json
{
  "ModelType": 8,
  "CustomerCode": "{{CustomerCode}}",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "WarehouseCode": "{{WarehouseCode}}",
  "PosTerminalID": 1,
  "InvoiceDate": "2026-12-04T10:00:00",
  "IsOrderBase": true,
  "IsShipmentBase": true,
  "IsCompleted": true,
  "Lines": [
    {
      "ShipmentLineID": "{{ShipmentLineID}}",
      "Qty1": 1,
      "PriceVI": 100
    }
  ]
}
```

`ShipmentLineID` mevcut irsaliyenin satır GUID'sidir; irsaliye başlık ID'si veya yeni üretilen GUID kullanılamaz. Alanın girişte kabulü katalogda vardır; müşterinin, satırın ve kalan faturalanabilir miktarın uyumu hedef ortamda doğrulanmalıdır.

İrsaliyeyi faturaya dönüştüren `ShipmentService/ShipmentRToInvoice` ve siparişi faturaya dönüştüren `OrderService/OrderRToInvoice` ayrı servis eylemleridir. Bu eylemlerin özel işlem gövdeleri genel `/IntegratorService/Post` çağrısında kullanılmamalıdır. Perakende hediye kartı faturası ise `ModelType: 77` ile ayrı bir modeldir.

## Alan biçimleri ve hesaplama kuralları

| Konu | Kullanım kuralı |
|---|---|
| JSON yapısı | Dizi elemanlarını uygun nesne yapısıyla yazın; aynı nesnede bir alan adını tekrar etmeyin |
| Alan adları | `WarehouseCode` ve `PosTerminalID` yazımlarını kullanın |
| Sayısal değerler | `CompanyCode` ve `SeriesNumber` gibi sayısal alanları JSON sayı olarak gönderin |
| Kod alanları | `ShipmentMethodCode` string'dir; sayısal görünümlü kodları da metin olarak gönderin |
| Tarihler | İsteklerde ISO tarih kullanın; eski yanıt tarih biçimleri için HTTP rehberine bakın |
| Dövizli fiyat | `ActualPrice`, `ActualPriceCurrencyCode` ve `ActualPriceExchangeRate` alanları katalogda vardır; `PriceVI`, vergi ve tahsilat tutarıyla hesaplama ilişkisini hedef sürümde doğrulayın |
| Özel entegratör girdileri | `Payments`, `Discounts`, `UsedPoints` ve `ApplyCampaign` için genel alan tablosu tam şema sağlamaz; destek ve işleme kurallarını ayrıca doğrulayın |

## Yanıtı ve hatayı nasıl değerlendirmeliyiz?

Mevcut model sayfasındaki yanıt metadata şablonudur; canlı başarı yanıtı değildir. Kayıt sonrasında dönen fatura numarası, başlık kimliği, hesaplanan satırlar ve varsa ödeme sonucu kontrol edilmelidir.

İstemci HTTP durumuyla birlikte gövdedeki `ExceptionMessage`, `Exception` ve hata `StatusCode` alanlarını değerlendirir. `ModelType: 0` içeren hata yanıtı, isteğin modelini 0 yapmayı gerektirmez. Zaman aşımında kayıt sonucu belirsizdir; ilk fatura kontrol edilmeden yeniden gönderilmez. Mevcut sayfadaki `GetModel`/`InvoiceNumber` yolu aday okuma örneğidir; bu model için canlı doğrulanmış sorgu garantisi değildir.
