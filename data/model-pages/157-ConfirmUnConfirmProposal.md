[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-157"></a>

## 157 — ConfirmUnConfirmProposal / Teklif onaylama / onay kaldırma

IsConfirmed ile onayı açar/kaldırır. HeaderIDs boş olamaz; sonuç kök istek nesnesidir.

Somut kök: `Özel / dinamik işlem`. Grup: Özel işlemler. Örnek kanıtı: `source-operation-template`.

Kısıtlı controller kabul envanteri: `NebimV3.Integrator.ProposalController`. Kabul listesi, tüm action/CRUD işlemlerinin başarı garantisi değildir.

### Örnek request

`POST {{baseUrl}}/ProposalService/Post/{{token}}`

Kaynak/metadata şablonu; kurulumdaki zorunlu kodlar ayrıca doldurulur.

```json
{
  "ModelType": 157,
  "IsConfirmed": true,
  "HeaderIDs": [
    {
      "ProposalHeaderID": "{{exampleGuid}}"
    }
  ]
}
```

### Kullanım senaryoları ve alan açıklamaları

Aşağıdaki kullanım örnekleri canlı serviste çalıştırılmamıştır; zorunlu alan listesi değildir. Kodlar, referanslar ve iş kuralları hedef kurulumda doğrulanmalıdır. Tarihler ISO biçiminde, model kodu ve miktarlar JSON sayı olarak gönderilir.

#### Teklifleri onaylama ve onayı kaldırma

`HeaderIDs` dizisine bir veya birden fazla mevcut teklifin `ProposalHeaderID` GUID’si yazılır. `IsConfirmed: true` onay, false onay kaldırma talebidir.

```json
{
  "ModelType": 157,
  "IsConfirmed": false,
  "HeaderIDs": [
    {
      "ProposalHeaderID": "{{ProposalHeaderID}}"
    }
  ]
}
```

`HeaderIDs` boş gönderilmez. Dizi birden fazla teklif alabilir; tümünün tek işlemde atomik tamamlanacağı veya kısmi başarının otomatik geri alınacağı varsayılmaz. Yanıtın istek gövdesini döndürmesi yeni sipariş kimliği anlamına gelmez.

### Örnek response

Kaynakta kök istek geri döner; değerler temsili. İşlemin başarılı olduğu kanıtı değildir.

```json
{
  "ModelType": 157,
  "IsConfirmed": true,
  "HeaderIDs": [
    {
      "ProposalHeaderID": "{{exampleGuid}}"
    }
  ]
}
```

### Okuma / silme / şablon

Özel işlem için genel GetModel/Delete gövdesi uydurulmaz.


`GET {{baseUrl}}/IntegratorService/NewModel?modelType=157` → `{"ModelType":157}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, istek modelinin değerini 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

Sabit entity alan listesi yok; yukarıdaki dinamik işlem sözleşmesini kullanın.

Özel işlemde dinamik gövde esas alınır. Model163 tablosu yalnız doğrulanan baz header alanlarını,113 tablosu seçilen CustomerAttribute örneğini gösterir; selector ve özel nested gövdeler ayrıca ele alınır.
