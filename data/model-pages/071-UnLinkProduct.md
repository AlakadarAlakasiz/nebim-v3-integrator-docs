[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-71"></a>

## 71 — UnLinkProduct / Ürün bağlantısını kaldırma

Ürün bağlama/bağlantı kaldırma işlemi. ITAttributes içindeki ITAttNN alanları kurulumdaki özellik tiplerinden gelir; örnekte uydurulmaz.

Somut kök: `Özel / dinamik işlem`. Grup: Özel işlemler. Örnek kanıtı: `source-operation-template`.

Kısıtlı controller kabul envanteri: `NebimV3.Integrator.InnerController`. Kabul listesi, tüm action/CRUD işlemlerinin başarı garantisi değildir.

### 26.10.1 sözleşme notları

Ürün bağlantısı kaldırma yardımcısına kökteki `Description` alanı da aktarılır. İşlem açıklaması metin olarak gönderilebilir; stok yönü veya ürün seçimi bu açıklamadan belirlenmez. Tarih, kaynak/hedef depo, ürün ve miktar alanlarının mevcut anlamı korunur.

### Örnek request

`POST {{baseUrl}}/InnerService/Post/{{token}}`

Alanların birlikte kullanımını gösteren istek şablonudur; asgari zorunlu alan listesi veya canlı başarı kaydı değildir. Yer tutucular ve kurulumdaki iş kuralları tamamlanmalıdır.

```json
{
  "ModelType": 71,
  "OperationDate": "2026-12-04T00:00:00",
  "OperationTime": "10:00:00",
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "InWarehouseCode": "{{InWarehouseCode}}",
  "OutWarehouseCode": "{{OutWarehouseCode}}",
  "ProductCode": "{{ProductCode}}",
  "Qty1": 1,
  "ITAttributes": {},
  "Description": "Örnek işlem açıklaması"
}
```

### Kullanım açıklamaları ve senaryolar

Bu bölüm 25.4.1.0 sözleşmesi temelinde hazırlanmıştır. İstekler canlı serviste çalıştırılmamıştır; alanların bulunması her iş akışında zorunlu oldukları veya her kurulumda aynı varsayılanla işlendiği anlamına gelmez.

#### Set ürünün stok işlemi

Bu işlem set ürün için ayırma akışını yürütür. `POST {{baseUrl}}/InnerService/Post/{{token}}` kullanılır; genel entity kaydıyla karıştırılmamalıdır. `ProductCode` set ürününü, `Qty1` işlem miktarını, `InWarehouseCode` ve `OutWarehouseCode` giriş/çıkış depo bağlamını belirtir. Set kartının bileşenleri Model 4 ürün tanımında önceden hazırlanmalıdır. Giriş ve çıkış depolarının aynı veya farklı seçilmesinin kabulü, stok hareketinin yönü ve miktarı hedef iş akışında doğrulanmalıdır.

#### İşlem saati ve dinamik özellikler

`OperationDate` ISO tarih, `OperationTime` saat/süre metni olarak gösterilir. `ITAttributes` nesnesinin anahtarları kurulumdaki özellik tiplerinden türetilir; `ITAttNN` adlarını rastgele üretmeyin. Kullanılacak özellik kodları doğrulanmadığında nesne boş bırakılmıştır; bu, her kurulumda özelliklerin isteğe bağlı olduğu anlamına gelmez. Yanıt giriş nesnesini geri verebilir; stok işleminin sonucunu yalnız aynı gövdenin dönmesine bakarak doğrulamayın.

### Örnek response

Kaynakta kök istek geri döner; değerler temsili. İşlemin başarılı olduğu kanıtı değildir.

```json
{
  "ModelType": 71,
  "OperationDate": "2026-01-01",
  "OperationTime": "00:00:00",
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "InWarehouseCode": "{{InWarehouseCode}}",
  "OutWarehouseCode": "{{OutWarehouseCode}}",
  "ProductCode": "{{ProductCode}}",
  "Qty1": 1,
  "ITAttributes": {}
}
```

### Okuma / silme / şablon

Özel işlem için genel GetModel/Delete gövdesi uydurulmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=71` → `{"ModelType":71}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, isteğin model kodunu 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

Sabit entity alan listesi yok; yukarıdaki dinamik işlem sözleşmesini kullanın.

Özel işlemde dinamik gövde esas alınır. Model163 tablosu yalnız doğrulanan baz header alanlarını,113 tablosu seçilen CustomerAttribute örneğini gösterir; selector ve özel nested gövdeler ayrıca ele alınır.
