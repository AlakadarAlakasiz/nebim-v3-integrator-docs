[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-114"></a>

## 114 — Color / Renk tanımı

Renk tanımı için Ürün ve tanımlar grubundaki model. Somut factory tipi NebimV3.Items.Color. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.Items.Color`. Grup: Ürün ve tanımlar. Örnek kanıtı: `metadata-template`.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Alanların birlikte kullanımını gösteren istek şablonudur; asgari zorunlu alan listesi veya canlı başarı kaydı değildir. Yer tutucular ve kurulumdaki iş kuralları tamamlanmalıdır.

```json
{
  "ModelType": 114,
  "ColorCode": "{{ColorCode}}",
  "ColorDescription": "{{ColorDescription}}",
  "ColorCatalogCode1": "{{ColorCatalogCode1}}",
  "ColorHex": "{{ColorHex}}",
  "Descriptions": [
    {
      "DataLanguageCode": "TR",
      "Description": "{{ColorDescription}}"
    },
    {
      "DataLanguageCode": "EN",
      "Description": "{{ColorDescriptionEN}}"
    }
  ],
  "IsBlocked": false
}
```

### Kullanım açıklamaları ve senaryolar

Bu bölüm 25.4.1.0 sözleşmesi temelinde hazırlanmıştır. İstekler canlı serviste çalıştırılmamıştır; alanların bulunması her iş akışında zorunlu oldukları veya her kurulumda aynı varsayılanla işlendiği anlamına gelmez.

#### Çok dilli renk tanımı

`ColorCode` renk tanımının anahtarıdır. `ColorDescription` açıklamayı, `Descriptions` farklı dillerdeki karşılıkları, `ColorCatalogCode1/2/3` katalog sınıflarını taşır. `ColorHex` string alanıdır; kabul edilen renk gösterim biçimini hedef uygulamada doğrulayın. Tanımlanan kod ürünün `Variants` ve `Barcodes` renk alanlarında kullanılabilir; renk tanımı oluşturmak kendiliğinden ürün varyantı eklemez.

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 114,
  "ColorCode": "{{ColorCode}}",
  "ColorCatalogCode1": "{{ColorCatalogCode1}}",
  "ColorCatalogCode2": "{{ColorCatalogCode2}}",
  "ColorCatalogCode3": "{{ColorCatalogCode3}}",
  "ColorDescription": "{{ColorDescription}}",
  "ColorHex": "{{ColorHex}}",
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
  "ModelType": 114,
  "ColorCode": "{{ColorCode}}"
}
```

Delete aynı iş anahtarıyla /IntegratorService/Delete/{token} üzerinden modelin kaynak silme kurallarını uygular. Lisans/yetki, kilitli/korunan kayıtlar ve FK davranışı ayrıca geçerlidir; generic cascade varsayılmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=114` → `{"ModelType":114}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, isteğin model kodunu 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

| Alan | CLR / JSON türü | Giriş | Çıkış | Anahtar | En fazla karakter | Not |
|---|---|---|---|---|---:|---|
| ColorCatalogCode1 | `System.String` | true | true | — | 30 | Scalar |
| ColorCatalogCode2 | `System.String` | true | true | — | 30 | Scalar |
| ColorCatalogCode3 | `System.String` | true | true | — | 30 | Scalar |
| ColorCode | `System.String` | true | true | evet | 10 | Scalar |
| ColorDescription | `System.String` | true | true | — | 100 | Scalar |
| ColorHex | `System.String` | true | true | — | 20 | Scalar |
| Descriptions | `NebimV3.Items.ColorLanguageDescriptionList` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-f31bc69161d4) |
| EraID | `System.Guid` | true | true | — | — | Scalar |
| IsBlocked | `System.Boolean` | true | true | — | — | Scalar |
