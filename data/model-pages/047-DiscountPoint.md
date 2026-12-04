[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-47"></a>

## 47 — DiscountPoint / İndirim puanı

İndirim puanı için İndirim ve kampanya grubundaki model. Somut factory tipi NebimV3.DiscountOffers.IntegratorDiscountPoint. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.DiscountOffers.IntegratorDiscountPoint`. Grup: İndirim ve kampanya. Örnek kanıtı: `metadata-template`.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Kaynak/metadata şablonu; kurulumdaki zorunlu kodlar ayrıca doldurulur.

```json
{
  "ModelType": 47,
  "CustomerCode": "{{CustomerCode}}",
  "Description": "ÖRNEK Description",
  "AvailablePoint": 0,
  "CustomerTypeCode": 0,
  "DiscountPointID": "{{exampleGuid}}",
  "DiscountPointTypeCode": "{{DiscountPointTypeCode}}"
}
```


### Müşteri puanı ekleme ve azaltma

Puan hareketinde müşteri türü/kodu, puan türü, hareket türü, neden kodu ve `Point` tutarı birlikte belirtilir. `CustomerTypeCode` ile `PointRecordTypeCode` byte değerleridir; JSON sayı gönderilir. `DiscountPointTypeCode` ve `PointModifyReasonCode` metin kodlardır.

Puan ekleme için hareket türü 3, azaltma için 4 kullanımı gösterilir. Bunların iş anlamı ve neden kodlarının kabulü hedef kurulumda doğrulanmalıdır; yalnız hareket kodunu değiştirerek her ortamda aynı sonucun alınacağı varsayılmaz. `Point` değerinin puan mı parasal karşılık mı olduğu kurulumdan doğrulanmalıdır. Hareket yeniden gönderildiğinde puanın tekrar değişebilme riski vardır; aynı işlemi körlemesine tekrarlamayın.

Aşağıdaki kullanım isteği canlı başarı yakalaması değildir. Kodlar ve GUID yer tutucuları hedef işlemden alınır; JSON örneği doğrudan servis gövdesine yazılır.

```json
{
  "ModelType": 47,
  "CustomerTypeCode": 4,
  "CustomerCode": "{{CustomerCode}}",
  "DiscountPointTypeCode": "{{DiscountPointTypeCode}}",
  "PointRecordTypeCode": 3,
  "PointModifyReasonCode": "{{PointModifyReasonCode}}",
  "Point": 10
}
```

Alanların metadata’da bulunması iş kuralları bakımından isteğe bağlı olduklarını göstermez. HTTP durumuyla birlikte `ExceptionMessage`, `Exception` ve gövdedeki hata `StatusCode` değerlendirilir. Zaman aşımında ilk işlemin sonucu sorgulanmadan yeniden yazma yapılmaz.

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 47,
  "CustomerCode": "{{CustomerCode}}",
  "Description": "ÖRNEK Description",
  "AvailablePoint": 0,
  "CustomerTypeCode": 0,
  "DiscountPointID": "{{exampleGuid}}",
  "DiscountPointTypeCode": "{{DiscountPointTypeCode}}"
}
```

### Okuma / silme / şablon

GetModel için güvenilir yazılabilir anahtar adayı çıkarılamadı; uydurma HeaderID/Code gönderilmez.


`GET {{baseUrl}}/IntegratorService/NewModel?modelType=47` → `{"ModelType":47}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, istek modelinin `ModelType` değerini 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

| Alan | CLR / JSON türü | Giriş | Çıkış | Anahtar | En fazla karakter | Not |
|---|---|---|---|---|---:|---|
| AvailablePoint | `System.Decimal` | true | true | — | — | Scalar |
| CustomerCode | `System.String` | true | true | — | — | Scalar |
| CustomerTypeCode | `System.Byte` | true | true | — | — | Scalar |
| Description | `System.String` | true | true | — | — | Scalar |
| DiscountPointID | `System.Guid` | true | true | — | — | Scalar |
| DiscountPointTypeCode | `System.String` | true | true | — | — | Scalar |
| FirstValidDate | `System.DateTime` | true | true | — | — | Scalar |
| LastValidDate | `System.DateTime` | true | true | — | — | Scalar |
| OrderHeaderID | `System.Guid` | true | true | — | — | Scalar |
| PendingPoint | `System.Decimal` | true | true | — | — | Scalar |
| Point | `System.Decimal` | true | true | — | — | Scalar |
| PointModifyReasonCode | `System.String` | true | true | — | — | Scalar |
| PointRecordTypeCode | `System.Byte` | true | true | — | — | Scalar |
