[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-38"></a>

## 38 — Virement / Virman

Virman için Ödemeler grubundaki model. Somut factory tipi NebimV3.Payments.Virement. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.Payments.Virement`. Grup: Ödemeler. Örnek kanıtı: `metadata-template`.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Genel metadata alanları ve kullanım girdilerini birlikte gösteren şablondur; asgari zorunlu alan listesi değildir. Özel ödeme, indirim veya satır girdilerinin gerekliliği işlem türüne ve hedef sürüme göre doğrulanmalıdır. Kurulumdaki kodlar ayrıca doldurulur.

```json
{
  "ModelType": 38,
  "Description": "ÖRNEK Description",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "DocumentDate": "2026-01-01T00:00:00",
  "LocalCurrencyCode": "TRY",
  "DocumentNumber": "{{DocumentNumber}}",
  "LineSource": [
    {
      "CreditCurrAccTypeCode": 3,
      "CreditCurrAccCode": "{{CreditCurrAccCode}}",
      "CreditDocCurrencyCode": "TRY",
      "CreditExchangeRate": 1,
      "CreditAmount": 100,
      "DebitCurrAccTypeCode": 3,
      "DebitCurrAccCode": "{{DebitCurrAccCode}}",
      "DebitDocCurrencyCode": "TRY",
      "DebitExchangeRate": 1,
      "DebitAmount": 100
    }
  ]
}
```


### İki cari hesap arasında borç/alacak aktarımı

Virman satırları `LineSource` dizisinde borç ve alacak taraflarını birlikte tanımlar. `CreditCurrAccCode` ve `DebitCurrAccCode` farklı taraflardır; ters yazılması aktarım yönünü değiştirir. Hesap türü 3 Customer, 4 RetailCustomer, 1 Vendor değeridir.

Her tarafın para birimi, kuru ve tutarı ayrı belirtilir. Aynı para biriminde 100 TRY alacak ve 100 TRY borç basit bir aktarım gösterir; farklı para birimlerinde yalnız tutarları eşitlemek yeterli değildir. Kullanılacak kur ve yerel para dengesi doğrulanmalıdır. `LineSource` girdi biçimini `Lines` koleksiyonuyla aynı JSON şeması saymayın.

Aşağıdaki kullanım isteği canlı başarı yakalaması değildir. Kodlar ve GUID yer tutucuları hedef işlemden alınır; JSON örneği doğrudan servis gövdesine yazılır.

```json
{
  "ModelType": 38,
  "OfficeCode": "{{OfficeCode}}",
  "DocumentDate": "2026-12-04T10:00:00",
  "IsCompleted": true,
  "LineSource": [
    {
      "CreditCurrAccTypeCode": 3,
      "CreditCurrAccCode": "{{CreditCurrAccCode}}",
      "CreditDocCurrencyCode": "TRY",
      "CreditExchangeRate": 1,
      "CreditAmount": 100,
      "DebitCurrAccTypeCode": 3,
      "DebitCurrAccCode": "{{DebitCurrAccCode}}",
      "DebitDocCurrencyCode": "TRY",
      "DebitExchangeRate": 1,
      "DebitAmount": 100
    }
  ]
}
```

Alanların metadata’da bulunması iş kuralları bakımından isteğe bağlı olduklarını göstermez. HTTP durumuyla birlikte `ExceptionMessage`, `Exception` ve gövdedeki hata `StatusCode` değerlendirilir. Zaman aşımında ilk işlemin sonucu sorgulanmadan yeniden yazma yapılmaz.

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 38,
  "HeaderID": "{{exampleGuid}}",
  "Description": "ÖRNEK Description",
  "CompanyCode": 1,
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "DocumentDate": "2026-01-01T00:00:00",
  "LocalCurrencyCode": "TRY",
  "DocumentNumber": "{{DocumentNumber}}",
  "Lines": [
    {
      "LineID": "{{exampleGuid}}",
      "CreditDebitHeaderID": "{{exampleGuid}}",
      "DebitDebitHeaderID": "{{exampleGuid}}",
      "DebitReasonCode": "{{DebitReasonCode}}",
      "FTAtt01": "{{FTAtt01}}",
      "FTAtt02": "{{FTAtt02}}"
    }
  ]
}
```

### Okuma / silme / şablon

Yazılabilir anahtar yok; kaynak LoadEntity normal setter yolundan aday belge numarası gösterilir. Model bazında yükleme akışı doğrulanmış değildir.

`POST {{baseUrl}}/IntegratorService/GetModel/{{token}}`

```json
{
  "ModelType": 38,
  "DocumentNumber": "{{DocumentNumber}}"
}
```

Delete aynı iş anahtarıyla /IntegratorService/Delete/{token} üzerinden modelin kaynak silme kurallarını uygular. Lisans/yetki, kilitli/korunan kayıtlar ve FK davranışı ayrıca geçerlidir; generic cascade varsayılmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=38` → `{"ModelType":38}`.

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
| Lines | `NebimV3.Payments.VirementLineList<NebimV3.Payments.VirementLine>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-5a5ec1ecb723) |
| OfficeCode | `System.String` | true | true | — | 20 | Scalar |
| ATAttributes | `NebimV3.Payments.VirementATAttributeList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-051530e1a8bc) |
| Description | `System.String` | true | true | — | 200 | Scalar |
| DisableJournalIntegration | `System.Boolean` | true | true | — | — | Scalar |
| DocumentDate | `System.DateTime` | true | true | — | — | Scalar |
| DocumentNumber | `System.String` | true | true | — | 30 | Scalar |
| DocumentTime | `System.TimeSpan` | true | true | — | — | Scalar |
| GLTypeCode | `System.String` | true | true | — | 20 | Scalar |
| LineSource | `NebimV3.Payments.VirementLineDataSourceList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-a14104ea9fc4) |
| LocalCurrencyCode | `System.String` | true | true | — | 10 | Scalar |
| StoreCode | `System.String` | true | true | — | 30 | Scalar |
| VirementNumber | `System.String` | true | true | — | — | Scalar |
