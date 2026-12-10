[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-122"></a>

## 122 — BankRemittanceOfFundsEFT / Gönderilen havale / EFT

Gönderilen havale / EFT için Banka işlemleri grubundaki model. Somut factory tipi NebimV3.Banks.BankRemittanceOfFundsEFT. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.Banks.BankRemittanceOfFundsEFT`. Grup: Banka işlemleri. Örnek kanıtı: `metadata-template`.

Alternatif kök / somut satır tipleri: `NebimV3.Banks.BankRemittanceOfFundsEFTLine`. Factory daha özel satır seçebilir; bütün varyantların eksiksizliği sertifikalanmamıştır.

Kısıtlı controller kabul envanteri: `NebimV3.Integrator.BankController`. Kabul listesi, tüm action/CRUD işlemlerinin başarı garantisi değildir.

### Havale / EFT için model seçimi

| İşlem | ModelType | Model sayfası |
|---|---:|---|
| Gelen havale / EFT | `98` | [BankRemittanceEFT](098-BankRemittanceEFT.md) |
| Gönderilen havale / EFT | `122` | `BankRemittanceOfFundsEFT` |

Gönderilen havale / EFT kaydı oluşturmak için `ModelType: 122` kullanılır. Gelen havale / EFT için `ModelType: 98` seçilir. Banka hesabı, cari hesap, tutar veya `BankTransTypeCode` alanları işlem yönü için doğru modeli seçmenin yerine geçmez.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Kaynak/metadata şablonu; kurulumdaki zorunlu kodlar ayrıca doldurulur.

```json
{
  "ModelType": 122,
  "Description": "ÖRNEK Description",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "DocumentDate": "2026-01-01T00:00:00",
  "BankCurrAccCode": "{{BankCurrAccCode}}",
  "BankTransNumber": "{{BankTransNumber}}",
  "DocCurrencyCode": "TRY",
  "LocalCurrencyCode": "TRY",
  "DocumentNumber": "{{DocumentNumber}}",
  "RefNumber": "{{RefNumber}}",
  "Lines": [
    {
      "LineID": "{{exampleGuid}}",
      "CurrAccCode": "{{CurrAccCode}}",
      "CompanyCode": 1,
      "BankCurrAccCode": "{{BankCurrAccCode}}",
      "BankAccountCode": "{{BankAccountCode}}",
      "DocCurrencyCode": "TRY",
      "Amount": 1,
      "DueDate": "2026-01-01T00:00:00",
      "GLAccCode": "{{GLAccCode}}",
      "DocumentNumber": "{{DocumentNumber}}"
    }
  ]
}
```


### Gönderilen havale / EFT ile cari hesap hareketi

Model122 gönderilen havale/EFT işlemidir. Banka hesabı `Lines[].BankAccountCode`, karşı cari hesap `CurrAccCode` ve `CurrAccTypeCode` ile belirtilir. Satırlar somut `NebimV3.Banks.BankRemittanceOfFundsEFTLine` sözleşmesindedir; genel banka satırının her alanını bu işlemde aynı şekilde yorumlamayın.

`Amount` işlem tutarıdır. `CurrAccCurrencyCode` ve `CurrAccExchangeRate` cari tarafın para birimi ve kurunu belirtir. `TransferCharges` masraf tutarı, `IsTransferChargeIncluded` masrafın tutara dahil edilmesine ilişkin bayraktır; sonuçtaki net/brüt banka etkisi hedef kurulumda kontrol edilmelidir. `BankTransTypeCode: 5` kullanımını modelin belirlediği yönün yerine geçen serbest bir seçim saymayın. Gelen/gönderilen yönünü değiştirmek için doğru modeli seçin.

Aşağıdaki kullanım isteği canlı başarı yakalaması değildir. Kodlar ve GUID yer tutucuları hedef işlemden alınır; JSON örneği doğrudan servis gövdesine yazılır.

```json
{
  "ModelType": 122,
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "DocumentDate": "2026-12-04T10:00:00",
  "DocCurrencyCode": "TRY",
  "ExchangeRate": 1,
  "IsCompleted": true,
  "Lines": [
    {
      "Amount": 100,
      "BankAccountCode": "{{BankAccountCode}}",
      "CurrAccCode": "{{CurrAccCode}}",
      "CurrAccTypeCode": 1,
      "CurrAccCurrencyCode": "TRY",
      "CurrAccExchangeRate": 1,
      "TransferCharges": 0,
      "IsTransferChargeIncluded": false
    }
  ]
}
```

Alanların metadata’da bulunması iş kuralları bakımından isteğe bağlı olduklarını göstermez. HTTP durumuyla birlikte `ExceptionMessage`, `Exception` ve gövdedeki hata `StatusCode` değerlendirilir. Zaman aşımında ilk işlemin sonucu sorgulanmadan yeniden yazma yapılmaz.

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 122,
  "HeaderID": "{{exampleGuid}}",
  "Description": "ÖRNEK Description",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "DocumentDate": "2026-01-01T00:00:00",
  "BankCurrAccCode": "{{BankCurrAccCode}}",
  "BankTransNumber": "{{BankTransNumber}}",
  "DocCurrencyCode": "TRY",
  "LocalCurrencyCode": "TRY",
  "DocumentNumber": "{{DocumentNumber}}",
  "RefNumber": "{{RefNumber}}",
  "Lines": [
    {
      "LineID": "{{exampleGuid}}",
      "CurrAccCode": "{{CurrAccCode}}",
      "CompanyCode": 1,
      "BankCurrAccCode": "{{BankCurrAccCode}}",
      "BankAccountCode": "{{BankAccountCode}}",
      "DocCurrencyCode": "TRY",
      "Amount": 1,
      "DueDate": "2026-01-01T00:00:00",
      "GLAccCode": "{{GLAccCode}}",
      "DocumentNumber": "{{DocumentNumber}}"
    }
  ]
}
```

### Okuma / silme / şablon

Yazılabilir anahtar yok; kaynak LoadEntity normal setter yolundan aday belge numarası gösterilir. Model bazında yükleme akışı doğrulanmış değildir.

`POST {{baseUrl}}/IntegratorService/GetModel/{{token}}`

```json
{
  "ModelType": 122,
  "DocumentNumber": "{{DocumentNumber}}"
}
```

Delete aynı iş anahtarıyla /IntegratorService/Delete/{token} üzerinden modelin kaynak silme kurallarını uygular. Lisans/yetki, kilitli/korunan kayıtlar ve FK davranışı ayrıca geçerlidir; generic cascade varsayılmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=122` → `{"ModelType":122}`.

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
| Lines | `NebimV3.Banks.BankLineList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-a080508233ea) |
| OfficeCode | `System.String` | true | true | — | 20 | Scalar |
| ATAttributes | `NebimV3.Banks.BankATAttributeList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-501d3f0d1a5c) |
| BankCurrAccCode | `System.String` | true | true | — | — | Scalar |
| BankTransNumber | `System.String` | true | true | — | — | Scalar |
| BankTransTypeCode | `NebimV3.Banks.BankTransTypes` | true | true | — | — | Scalar |
| DefATAttributes | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Banks.BankDefATAttribute>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-069ffc3e65dc) |
| Description | `System.String` | true | true | — | — | Scalar |
| DoSeparateCurrAccBook | `System.Boolean` | true | true | — | — | Scalar |
| DocCurrencyCode | `System.String` | true | true | — | — | Scalar |
| DocumentDate | `System.DateTime` | true | true | — | — | Scalar |
| DocumentNumber | `System.String` | true | true | — | 30 | Scalar |
| DocumentTime | `System.TimeSpan` | true | true | — | — | Scalar |
| ExchangeRate | `System.Double` | true | true | — | — | Scalar |
| ExchangeTypeCode | `System.Byte` | true | true | — | — | Scalar |
| ExportFileNumber | `System.String` | true | true | — | 30 | Scalar |
| GLTypeCode | `System.String` | true | true | — | 20 | Scalar |
| ImportFileNumber | `System.String` | true | true | — | 30 | Scalar |
| IsCreateEmployeeDebit | `System.Boolean` | true | true | — | — | Scalar |
| JournalDate | `System.DateTime` | true | true | — | — | Scalar |
| LocalCurrencyCode | `System.String` | true | true | — | — | Scalar |
| PosTerminalID | `System.Int16` | true | true | — | — | Scalar |
| RefNumber | `System.String` | true | true | — | — | Scalar |
| SetDocumentTypeAsJournal | `System.Boolean` | true | true | — | — | Scalar |
| StoreCode | `System.String` | true | true | — | — | Scalar |
