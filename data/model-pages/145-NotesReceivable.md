[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-145"></a>

## 145 — NotesReceivable / Alacak senedi

Alacak senedi için Çek, senet ve teminatlar grubundaki model. Somut factory tipi NebimV3.Cheques.NotesReceivable. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.Cheques.NotesReceivable`. Grup: Çek, senet ve teminatlar. Örnek kanıtı: `metadata-template`.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Kaynak/metadata şablonu; kurulumdaki zorunlu kodlar ayrıca doldurulur.

```json
{
  "ModelType": 145,
  "BankBranchCode": "{{BankBranchCode}}",
  "BankCode": "{{BankCode}}",
  "ChequeCode": "{{ChequeCode}}",
  "ChequeTypeCode": 0,
  "CurrAccCode": "{{CurrAccCode}}",
  "CompanyCode": 1,
  "CurrencyCode": "TRY",
  "CityCode": "{{CityCode}}",
  "DistrictCode": "{{DistrictCode}}",
  "Amount": 1,
  "DueDate": "2026-01-01T00:00:00",
  "Descriptions": [
    {
      "Description": "ÖRNEK Description",
      "DataLanguageCode": "TR",
      "DataLanguageDescription": "{{DataLanguageDescription}}"
    }
  ]
}
```


### Alacak senedi oluşturma

Senet kartında `ChequeCode` belge kodu, `CurrAccTypeCode` ve `CurrAccCode` ilgili cari hesap, `Amount` tutar, `CurrencyCode` para birimi ve `DueDate` vade tarihidir. Bu model senet belgesini tanımlar; portföye alma veya senet çıkış bordrosu oluşturma ayrı Model147 işlemidir.

Belge kodunun otomatik üretileceği varsayılmaz; boş kod kabulünü ve numaralama kurallarını hedef kurulumda doğrulayın. Vade ISO tarih olarak, tutar JSON sayı olarak gönderilir. Aynı senet kodunun yeniden gönderilmesinin yeni kayıt mı güncelleme mi oluşturacağı kontrol edilmeden işlem tekrarlanmaz.

Aşağıdaki kullanım isteği canlı başarı yakalaması değildir. Kodlar ve GUID yer tutucuları hedef işlemden alınır; JSON örneği doğrudan servis gövdesine yazılır.

```json
{
  "ModelType": 145,
  "ChequeCode": "{{ChequeCode}}",
  "CurrAccTypeCode": 3,
  "CurrAccCode": "{{CurrAccCode}}",
  "CurrencyCode": "TRY",
  "Amount": 100,
  "DueDate": "2027-01-04T00:00:00"
}
```

Alanların metadata’da bulunması iş kuralları bakımından isteğe bağlı olduklarını göstermez. HTTP durumuyla birlikte `ExceptionMessage`, `Exception` ve gövdedeki hata `StatusCode` değerlendirilir. Zaman aşımında ilk işlemin sonucu sorgulanmadan yeniden yazma yapılmaz.

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 145,
  "BankBranchCode": "{{BankBranchCode}}",
  "BankCode": "{{BankCode}}",
  "ChequeCode": "{{ChequeCode}}",
  "ChequeTypeCode": 0,
  "CurrAccCode": "{{CurrAccCode}}",
  "CompanyCode": 1,
  "CurrencyCode": "TRY",
  "CityCode": "{{CityCode}}",
  "DistrictCode": "{{DistrictCode}}",
  "Amount": 1,
  "DueDate": "2026-01-01T00:00:00",
  "Descriptions": [
    {
      "Description": "ÖRNEK Description",
      "DataLanguageCode": "TR"
    }
  ]
}
```

### Okuma / silme / şablon

Yazılabilir metadata anahtarları; iş kuralı/varlık doğrulaması ayrıca gerekir.

`POST {{baseUrl}}/IntegratorService/GetModel/{{token}}`

```json
{
  "ModelType": 145,
  "BankBranchCode": "{{BankBranchCode}}",
  "BankCode": "{{BankCode}}",
  "ChequeCode": "{{ChequeCode}}",
  "ChequeTypeCode": 0
}
```

Delete aynı iş anahtarıyla /IntegratorService/Delete/{token} üzerinden modelin kaynak silme kurallarını uygular. Lisans/yetki, kilitli/korunan kayıtlar ve FK davranışı ayrıca geçerlidir; generic cascade varsayılmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=145` → `{"ModelType":145}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, istek modelinin `ModelType` değerini 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

| Alan | CLR / JSON türü | Giriş | Çıkış | Anahtar | En fazla karakter | Not |
|---|---|---|---|---|---:|---|
| Amount | `System.Decimal` | true | true | — | — | Scalar |
| BankAccNo | `System.String` | true | true | — | 30 | Scalar |
| BankBranchCode | `System.String` | true | true | evet | 20 | Scalar |
| BankCode | `System.String` | true | true | evet | 10 | Scalar |
| ChequeCode | `System.String` | true | true | evet | 30 | Scalar |
| ChequeDescription | `System.String` | true | true | — | 100 | Scalar |
| ChequeTypeCode | `System.Byte` | true | true | evet | — | Scalar |
| CityCode | `System.String` | true | true | — | 10 | Scalar |
| ClosingDate | `System.DateTime` | true | true | — | — | Scalar |
| CompanyCode | `System.Decimal` | true | true | — | — | Scalar |
| CurrAccCode | `System.String` | true | true | — | 30 | Scalar |
| CurrAccTypeCode | `System.Byte` | true | true | — | — | Scalar |
| CurrencyCode | `System.String` | true | true | — | 10 | Scalar |
| Descriptions | `NebimV3.Cheques.ChequeLanguageDescriptionList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-f31bc69161d4) |
| DistrictCode | `System.String` | true | true | — | 30 | Scalar |
| Drawer | `System.String` | true | true | — | 100 | Scalar |
| DueDate | `System.DateTime` | true | true | — | — | Scalar |
| ExtraNumber1 | `System.String` | true | true | — | 30 | Scalar |
| ExtraNumber2 | `System.String` | true | true | — | 30 | Scalar |
| IBAN | `System.String` | true | true | — | 40 | Scalar |
| IdentityNum | `System.String` | true | true | — | 20 | Scalar |
| IsBlocked | `System.Boolean` | true | true | — | — | Scalar |
| IsClosed | `System.Boolean` | true | true | — | — | Scalar |
| IsEndorsed | `System.Boolean` | true | true | — | — | Scalar |
| IsIndividualAcc | `System.Boolean` | true | true | — | — | Scalar |
| OrganizedDate | `System.DateTime` | true | true | — | — | Scalar |
| TaxNumber | `System.String` | true | true | — | 20 | Scalar |
| TaxOfficeCode | `System.String` | true | true | — | 10 | Scalar |
| Attributes | `NebimV3.v3Entities.v3ElementItemList<NebimV3.Cheques.NotesReceivableAttribute>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-f78f421e5bd9) |
