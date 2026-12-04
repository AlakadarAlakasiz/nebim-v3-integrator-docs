[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-48"></a>

## 48 — ReturnInvoiceDiscountOffer / İade faturası indirimi

İade faturası indirimi için Faturalar grubundaki model. Somut factory tipi NebimV3.Invoices.IntegratorReturnInvoiceDiscountOffer. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.Invoices.IntegratorReturnInvoiceDiscountOffer`. Grup: Faturalar. Örnek kanıtı: `metadata-template`.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Kaynak/metadata şablonu; kurulumdaki zorunlu kodlar ayrıca doldurulur.

```json
{
  "ModelType": 48,
  "InvoiceHeaderID": "{{exampleGuid}}",
  "ProcessCode": "{{ProcessCode}}",
  "ReturnInvoiceHeaderID": "{{exampleGuid}}"
}
```


### İade satırlarını ilk satışın indirimleriyle ilişkilendirme

İlk faturanın `InvoiceHeaderID` değeri ile iade faturasının `ReturnInvoiceHeaderID` değeri farklı belgeleri gösterir. `ReturnInvoiceLines` her satış satırı ile onun iade satırını eşler: `InvoiceLine` ilk satır GUID'si, `ReturnInvoiceLine` iade satır GUID'sidir.

`ProcessCode` işlem bağlamını belirtir; perakende işlem için `R` kullanımı gösterilir ve hedef kurulumda doğrulanmalıdır. Bu istek yeni bir iade faturasının ürün/miktar gövdesi değildir; önceden oluşturulmuş belgeler arasındaki indirim ilişkisini işler. Kimlikleri yeni üretmek yerine ilgili belgelerden alın.

Aşağıdaki kullanım isteği canlı başarı yakalaması değildir. Kodlar ve GUID yer tutucuları hedef işlemden alınır; JSON örneği doğrudan servis gövdesine yazılır.

```json
{
  "ModelType": 48,
  "ProcessCode": "R",
  "InvoiceHeaderID": "{{InvoiceHeaderID}}",
  "ReturnInvoiceHeaderID": "{{ReturnInvoiceHeaderID}}",
  "ReturnInvoiceLines": [
    {
      "InvoiceLine": "{{InvoiceLineID}}",
      "ReturnInvoiceLine": "{{ReturnInvoiceLineID}}"
    }
  ]
}
```

Alanların metadata’da bulunması iş kuralları bakımından isteğe bağlı olduklarını göstermez. HTTP durumuyla birlikte `ExceptionMessage`, `Exception` ve gövdedeki hata `StatusCode` değerlendirilir. Zaman aşımında ilk işlemin sonucu sorgulanmadan yeniden yazma yapılmaz.

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 48,
  "InvoiceHeaderID": "{{exampleGuid}}",
  "ProcessCode": "{{ProcessCode}}",
  "ReturnInvoiceHeaderID": "{{exampleGuid}}"
}
```

### Okuma / silme / şablon

GetModel için güvenilir yazılabilir anahtar adayı çıkarılamadı; uydurma HeaderID/Code gönderilmez.


`GET {{baseUrl}}/IntegratorService/NewModel?modelType=48` → `{"ModelType":48}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, istek modelinin `ModelType` değerini 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

| Alan | CLR / JSON türü | Giriş | Çıkış | Anahtar | En fazla karakter | Not |
|---|---|---|---|---|---:|---|
| InvoiceHeaderID | `System.Guid` | true | true | — | — | Scalar |
| ProcessCode | `System.String` | true | true | — | — | Scalar |
| ReturnInvoiceHeaderID | `System.Guid` | true | true | — | — | Scalar |
| ReturnInvoiceLines | `NebimV3.v3Entities.v3EntityList<NebimV3.Invoices.ReturnInvoiceLineInfo>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-2cb42d724f27) |
