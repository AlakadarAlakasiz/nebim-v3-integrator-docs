[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-68"></a>

## 68 — GiftCard / Hediye kartı

Hediye kartı için Ürün ve tanımlar grubundaki model. Somut factory tipi NebimV3.Items.GiftCard. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.Items.GiftCard`. Grup: Ürün ve tanımlar. Örnek kanıtı: `metadata-template`.

Kısıtlı controller kabul envanteri: `NebimV3.Integrator.GiftCardController`. Kabul listesi, tüm action/CRUD işlemlerinin başarı garantisi değildir.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Kaynak/metadata şablonu; kurulumdaki zorunlu kodlar ayrıca doldurulur.

```json
{
  "ModelType": 68,
  "SerialNumber": "{{SerialNumber}}",
  "ItemCode": "{{ItemCode}}",
  "CurrencyCode": "TRY",
  "ItemTypeCode": 1,
  "Amount": 1,
  "AfterSaleAvailableDay": 0
}
```


### Seri numaralı kredi çeki veya hediye kartı

Kart `SerialNumber` ile tanımlanır. `Amount` kart tutarını, `UsedAmount` kullanılan tutarı, `FirstValidDate` ve `LastValidDate` geçerlilik aralığını ifade eder. `IsSold` satış durumunu belirtir. Ürün tanımı `ItemCode` ve `ItemTypeCode` ile bağlanır; para birimi açıkça belirtilmelidir.

Kullanılmış tutarı değiştiren bir istekte `SerialNumber` ile mevcut kart hedeflenir ve yeni `UsedAmount` değeri gönderilir. Bunun bir artırma komutu mu yoksa alan ataması mı olduğu ve bakiye hesaplama kuralları hedef sürümde doğrulanmalıdır. Aynı tutarı yeniden göndermek için güvenli tekrar garantisi varsaymayın. Kart kaydı Model68, kartın satış faturası Model77 ve satışta kartla ödeme farklı işlemlerdir.

Aşağıdaki kullanım isteği canlı başarı yakalaması değildir. Kodlar ve GUID yer tutucuları hedef işlemden alınır; JSON örneği doğrudan servis gövdesine yazılır.

```json
{
  "ModelType": 68,
  "SerialNumber": "{{GiftCardSerialNumber}}",
  "ItemCode": "{{GiftCardItemCode}}",
  "ItemTypeCode": 1,
  "CurrencyCode": "TRY",
  "Amount": 100,
  "UsedAmount": 0,
  "FirstValidDate": "2026-12-04T00:00:00",
  "LastValidDate": "2027-12-04T00:00:00",
  "IsSold": true
}
```

Alanların metadata’da bulunması iş kuralları bakımından isteğe bağlı olduklarını göstermez. HTTP durumuyla birlikte `ExceptionMessage`, `Exception` ve gövdedeki hata `StatusCode` değerlendirilir. Zaman aşımında ilk işlemin sonucu sorgulanmadan yeniden yazma yapılmaz.

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 68,
  "SerialNumber": "{{SerialNumber}}",
  "ItemCode": "{{ItemCode}}",
  "CurrencyCode": "TRY",
  "ItemTypeCode": 1,
  "Amount": 1,
  "AfterSaleAvailableDay": 0
}
```

### Okuma / silme / şablon

Yazılabilir metadata anahtarları; iş kuralı/varlık doğrulaması ayrıca gerekir.

`POST {{baseUrl}}/IntegratorService/GetModel/{{token}}`

```json
{
  "ModelType": 68,
  "SerialNumber": "{{SerialNumber}}"
}
```

Delete aynı iş anahtarıyla /IntegratorService/Delete/{token} üzerinden modelin kaynak silme kurallarını uygular. Lisans/yetki, kilitli/korunan kayıtlar ve FK davranışı ayrıca geçerlidir; generic cascade varsayılmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=68` → `{"ModelType":68}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, istek modelinin `ModelType` değerini 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

| Alan | CLR / JSON türü | Giriş | Çıkış | Anahtar | En fazla karakter | Not |
|---|---|---|---|---|---:|---|
| AfterSaleAvailableDay | `System.Int32` | true | true | — | — | Scalar |
| Amount | `System.Decimal` | true | true | — | — | Scalar |
| CannotReturn | `System.Boolean` | true | true | — | — | Scalar |
| CurrencyCode | `System.String` | true | true | — | — | Scalar |
| FirstValidDate | `System.DateTime` | true | true | — | — | Scalar |
| IgnoreSMSVerificationOnUse | `System.Boolean` | true | true | — | — | Scalar |
| InvoiceHeaderID | `System.Guid` | true | true | — | — | Scalar |
| IsAmountToBeEnteredOnSale | `System.Boolean` | true | true | — | — | Scalar |
| IsBearerVoucher | `System.Boolean` | true | true | — | — | Scalar |
| IsBlocked | `System.Boolean` | true | true | — | — | Scalar |
| IsDisposable | `System.Boolean` | true | true | — | — | Scalar |
| IsSold | `System.Boolean` | true | true | — | — | Scalar |
| ItemCode | `System.String` | true | true | — | — | Scalar |
| ItemTypeCode | `System.Byte` | true | true | — | — | Scalar |
| LastValidDate | `System.DateTime` | true | true | — | — | Scalar |
| MaxSaleAmount | `System.Decimal` | true | true | — | — | Scalar |
| MessageResponseID | `System.String` | true | true | — | — | Scalar |
| MinSaleAmount | `System.Decimal` | true | true | — | — | Scalar |
| OrderHeaderID | `System.Guid` | true | true | — | — | Scalar |
| SaleMultiplesOfValue | `System.Double` | true | true | — | — | Scalar |
| SerialNumber | `System.String` | true | true | evet | — | Scalar |
| UseSMSVerificationOnUse | `System.Boolean` | true | true | — | — | Scalar |
| UsedAmount | `System.Decimal` | true | true | — | — | Scalar |
| VerifiedPhoneNumber | `System.String` | true | true | — | — | Scalar |
