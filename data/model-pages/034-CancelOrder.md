[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-34"></a>

## 34 — CancelOrder / Sipariş iptali

OrderNumber veya OrderHeaderID ile sipariş seçer; iptal satırlarını işler. Başarı kök istek nesnesidir.

Somut kök: `Özel / dinamik işlem`. Grup: Özel işlemler. Örnek kanıtı: `source-operation-template`.

Kısıtlı controller kabul envanteri: `NebimV3.Integrator.OrderController`. Kabul listesi, tüm action/CRUD işlemlerinin başarı garantisi değildir.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Genel kullanım şablonudur; asgari zorunlu alan listesi değildir. Kurulumdaki kodlar ayrıca doldurulur. Ödeme içeren işlemlerde `Payments` kullanımı ve gerekliliği işlem türüne göre doğrulanmalıdır.

```json
{
  "ModelType": 34,
  "OrderNumber": "{{OrderNumber}}",
  "CancelDate": "2026-01-01",
  "Lines": [
    {
      "LineID": "{{exampleGuid}}",
      "Qty1": 1,
      "Qty2": 0,
      "OrderCancelReasonCode": "{{OrderCancelReasonCode}}",
      "LineDescription": "ÖRNEK İPTAL"
    }
  ],
  "Description": "ÖRNEK İPTAL",
  "Payments": [
    {
      "PaymentType": 2,
      "Code": "",
      "CreditCardTypeCode": "{{CreditCardTypeCode}}",
      "InstallmentCount": 1,
      "CurrencyCode": "TRY",
      "Amount": 1
    }
  ]
}
```

### Kullanım senaryoları ve alan açıklamaları

Aşağıdaki kullanım örnekleri canlı serviste çalıştırılmamıştır; zorunlu alan listesi değildir. Kodlar, referanslar ve iş kuralları hedef kurulumda doğrulanmalıdır. Tarihler ISO biçiminde, model kodu ve miktarlar JSON sayı olarak gönderilir.

#### Kısmi veya satır bazında sipariş iptali

Sipariş `OrderNumber` ya da desteklenen `OrderHeaderID` ile seçilir. `Lines[].LineID` mevcut sipariş satırının kimliği, `Qty1` iptal miktarı, `OrderCancelReasonCode` iptal nedenidir.

```json
{
  "ModelType": 34,
  "OrderNumber": "{{OrderNumber}}",
  "Lines": [
    {
      "LineID": "{{OrderLineID}}",
      "Qty1": 1,
      "OrderCancelReasonCode": "{{OrderCancelReasonCode}}"
    }
  ]
}
```

`HeaderID` yerine bu özel işlemin tanımladığı `OrderHeaderID` kullanımı esas alınır; kimlik seçme önceliği doğrulanmadan iki alanı çelişkili göndermeyin. İptal edilen miktar ve önceki sevkiyat/faturalama durumu kontrol edilmelidir. Aynı iptal isteğini tekrar göndermek güvenli varsayılmaz.

#### İptalde ödeme bilgileri

İptal sırasında ödeme işlemi gerekiyorsa `Payments` özel girdisi gönderilebilir. Aşağıdaki parça yalnız ödeme alanlarını gösterir.

```json
{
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

`PaymentType: 2` kart, 1 nakit kullanımını gösterir; bu özel girdinin tam şeması, ödeme yönü ve iade tutarı hedef sürümde doğrulanmalıdır. `Payments` bölümünün genel metadata tablosunda olmaması isteğe bağlı olduğunu kanıtlamaz. Tahsilatı iptal tutarıyla ilişkilendirmeden otomatik iade yapılmamalıdır.

`Payments` özel entegratör girdisinin genel alan tablosunda tam şeması bulunmaz. Kart tanım kodu, ödeme türü eşlemesi, taksit sayısı ve tahsilat tutarı hedef sürümde doğrulanmalıdır; metadata’da görünmemesi isteğe bağlılık kanıtı değildir.

### Örnek response

Kaynakta kök istek geri döner; değerler temsili. İşlemin başarılı olduğu kanıtı değildir.

```json
{
  "ModelType": 34,
  "OrderNumber": "{{OrderNumber}}",
  "CancelDate": "2026-01-01",
  "Lines": [
    {
      "LineID": "{{exampleGuid}}",
      "Qty1": 1,
      "Qty2": 0,
      "OrderCancelReasonCode": "{{OrderCancelReasonCode}}",
      "LineDescription": "ÖRNEK İPTAL"
    }
  ],
  "Description": "ÖRNEK İPTAL"
}
```

### Okuma / silme / şablon

Özel işlem için genel GetModel/Delete gövdesi uydurulmaz.


`GET {{baseUrl}}/IntegratorService/NewModel?modelType=34` → `{"ModelType":34}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, istek modelinin değerini 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

Sabit entity alan listesi yok; yukarıdaki dinamik işlem sözleşmesini kullanın.

Özel işlemde dinamik gövde esas alınır. Model163 tablosu yalnız doğrulanan baz header alanlarını,113 tablosu seçilen CustomerAttribute örneğini gösterir; selector ve özel nested gövdeler ayrıca ele alınır.
