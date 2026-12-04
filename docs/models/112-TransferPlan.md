[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-112"></a>

## 112 — TransferPlan / Transfer planı

Transfer planı için Mağaza transfer planları grubundaki model. Somut factory tipi NebimV3.StoreTransferPlans.TransferPlanModelForIntegrator. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.StoreTransferPlans.TransferPlanModelForIntegrator`. Grup: Mağaza transfer planları. Örnek kanıtı: `metadata-template`.

Kısıtlı controller kabul envanteri: `NebimV3.Integrator.TransferPlanController`. Kabul listesi, tüm action/CRUD işlemlerinin başarı garantisi değildir.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Kaynak/metadata şablonu; kurulumdaki zorunlu kodlar ayrıca doldurulur.

```json
{
  "ModelType": 112,
  "Description": "ÖRNEK Description",
  "OperationDate": "2026-01-01T00:00:00",
  "ATAtt01": "{{ATAtt01}}",
  "ATAtt02": "{{ATAtt02}}",
  "ATAtt03": "{{ATAtt03}}",
  "ATAtt04": "{{ATAtt04}}"
}
```

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 112,
  "Description": "ÖRNEK Description",
  "OperationDate": "2026-01-01T00:00:00",
  "ATAtt01": "{{ATAtt01}}",
  "ATAtt02": "{{ATAtt02}}",
  "ATAtt03": "{{ATAtt03}}",
  "ATAtt04": "{{ATAtt04}}"
}
```

### Okuma / silme / şablon

GetModel için güvenilir yazılabilir anahtar adayı çıkarılamadı; uydurma HeaderID/Code gönderilmez.


`GET {{baseUrl}}/IntegratorService/NewModel?modelType=112` → `{"ModelType":112}`.

`NewModel` yalnız model kodunu döndürür; tüm alanları veya zorunlulukları içeren bir belge şablonu sağlamaz. Genel GetModel/Delete desteği ve iş anahtarları model bazında doğrulanmalıdır.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, isteğin model kodunu 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Kullanım senaryoları ve alan açıklamaları

Mağazalar arası transfer planı. Örnekler canlı serviste çalıştırılmamıştır; kurulum kodları, iş kuralları ve zorunluluklar ayrıca doğrulanmalıdır.

#### Planın mağaza ve ürün satırları

`TransferPlanChannels` planın mağaza kapsamını, `TransferPlanProducts` ürünleri belirtir. `TransferPlanProductQtys` içinde kaynak ve hedef mağaza ile planlanan miktar eşleştirilir.

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

```json
{
  "ModelType": 112,
  "TransferPlanRuleCode": "{{TransferPlanRuleCode}}",
  "OperationDate": "2026-12-04T10:00:00",
  "TransferPlanChannels": [
    {
      "StoreCode": "{{ToStoreCode}}",
      "SortOrder": 1
    }
  ],
  "TransferPlanProducts": [
    {
      "ProductCode": "{{ProductCode}}",
      "ColorCode": "{{ColorCode}}",
      "ItemDim1Code": "{{ItemDim1Code}}",
      "SortOrder": 1
    }
  ],
  "TransferPlanProductQtys": [
    {
      "ProductCode": "{{ProductCode}}",
      "ColorCode": "{{ColorCode}}",
      "ItemDim1Code": "{{ItemDim1Code}}",
      "FromStoreCode": "{{FromStoreCode}}",
      "ToStoreCode": "{{ToStoreCode}}",
      "TransferQty1": 1
    }
  ]
}
```

#### İşlem ve doğrulama notları

Plan oluşturmak, fiziksel stok transferinin tamamlandığı anlamına gelmez. `TransferPlanRuleCode` geçerli planlama tanımından alınır. `ExtensionInfo` genel giriş sözleşmesinde yoktur; istatistik/öneri bilgilerini kayıt alanı olarak varsaymayın.

İsteklerde ISO tarih, sayısal miktar ve metin biçiminde kod/GUID kullanın. HTTP durumuyla birlikte gövdedeki iş hatalarını değerlendirin. Zaman aşımında işlem sonucunu sorgulamadan tekrar kayıt göndermeyin.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

| Alan | CLR / JSON türü | Giriş | Çıkış | Anahtar | En fazla karakter | Not |
|---|---|---|---|---|---:|---|
| ATAtt01 | `System.String` | true | true | — | — | Scalar |
| ATAtt02 | `System.String` | true | true | — | — | Scalar |
| ATAtt03 | `System.String` | true | true | — | — | Scalar |
| ATAtt04 | `System.String` | true | true | — | — | Scalar |
| ATAtt05 | `System.String` | true | true | — | — | Scalar |
| Description | `System.String` | true | true | — | — | Scalar |
| ITAtt01 | `System.String` | true | true | — | — | Scalar |
| ITAtt02 | `System.String` | true | true | — | — | Scalar |
| ITAtt03 | `System.String` | true | true | — | — | Scalar |
| ITAtt04 | `System.String` | true | true | — | — | Scalar |
| ITAtt05 | `System.String` | true | true | — | — | Scalar |
| ITAtt06 | `System.String` | true | true | — | — | Scalar |
| ITAtt07 | `System.String` | true | true | — | — | Scalar |
| ITAtt08 | `System.String` | true | true | — | — | Scalar |
| ITAtt09 | `System.String` | true | true | — | — | Scalar |
| ITAtt10 | `System.String` | true | true | — | — | Scalar |
| OperationDate | `System.DateTime` | true | true | — | — | Scalar |
| TransferPlanChannels | `NebimV3.v3Entities.v3ElementItemList<NebimV3.StoreTransferPlans.TransferPlanChannelItemModelFI>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-46ea99ba5385) |
| TransferPlanProductQtys | `NebimV3.v3Entities.v3ElementItemList<NebimV3.StoreTransferPlans.TransferPlanProductQtyModelFI>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-7a2c5f6320c6) |
| TransferPlanProducts | `NebimV3.v3Entities.v3ElementItemList<NebimV3.StoreTransferPlans.TransferPlanProductModelFI>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-685cf70a5215) |
| TransferPlanRuleCode | `System.String` | true | true | — | — | Scalar |
