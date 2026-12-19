[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md) · [Taksit ödeme modeli](045-CloseInstallmentPayment.md) · [Taksitli fatura modeli](026-InvoiceRI.md)

<a id="model-208"></a>

## 208 — OnlineInstallmentPayment / Çevrimiçi taksit ödemesi

Çevrimiçi taksit tahsilatını `Payment` nesnesi, tahsilata eşlik eden faturayı ise `Invoice` nesnesi içinde işleyen özel modeldir. Aşağıdaki senaryo, model 45 ile müşteri borcuna ödeme ve model 26 / `FormType: 44` ile kredi kartı komisyon faturası bilgilerini birlikte gösterir.

Somut kök: `Özel / dinamik işlem`. Grup: Özel işlemler. Dispatch: `Integrator/Post → PostOnlineInstallmentPayment`. Genel entity factory eşlemesinin bulunmaması bu özel işlemin desteklenmediği anlamına gelmez.

Referans sözleşme sürümü 25.4.1.0'dır. JSON örneği kullanım biçimini gösterir; canlı başarı yakalaması veya tüm kurulumlar için zorunlu alan listesi değildir. Kişi, adres, kart ve işlem bilgileri yer tutucularla gösterilir. Ödeme sağlayıcısının özel alanları ve iş kuralları hedef ortamda doğrulanmalıdır.

### İstek ve model yapısı

```http
POST {{baseUrl}}/IntegratorService/Post/{{token}}
Content-Type: application/json; charset=utf-8
```

Önce `ModelType: 1` ve `Validate: true` ile Connect çağrısı yapılır. Dönen token adresin son segmentinde kullanılır; JSON nesnesi doğrudan gövdeye yazılır.

| Bölüm | Model | İşlev |
|---|---|---|
| Kök | `208` | Ödeme ve varsa fatura alt işlemlerini taşıyan özel sarmal |
| `Payment` | `45` | Müşteri taksit/borç tahsilatının müşteri, mağaza ve ödeme bilgileri |
| `Payment.Payments[]` | `PaymentType: 2` | Kart tahsilatı satırı ve sağlayıcı/POS referansları |
| `Invoice` | `26` | Tahsilata eşlik eden taksitli perakende fatura bilgileri |
| `Invoice.FormType` | `44` | `CreditCardCommission`: kredi kartı komisyon form türü |
| `Invoice.Payments[]` | `PaymentType: 2` | Fatura tutarına ait kart ödeme satırı |

`Invoice` bulunan bir kullanım aşağıda gösterilmiştir; özel işlem sözleşmesi faturasız ödeme biçimini de kapsar. Fatura gerekliliği ve gönderilecek ek alanlar hedef işleme göre belirlenir. İki bölümdeki `Payments` özel girdilerinin genel metadata tablosunda görünmemesi, isteğe bağlı olduklarını göstermez.

### Genel istek şablonu

```json
{
  "ModelType": 208,
  "Payment": {
    "ModelType": 45,
    "CustomerTypeCode": 4,
    "CustomerCode": "{{CustomerCode}}",
    "PosTerminalID": 400,
    "OperationDate": "2026-10-26T00:00:00",
    "EarlyPaymentDiscount": 0,
    "OfficeCode": "{{OfficeCode}}",
    "StoreCode": "{{StoreCode}}",
    "ForceLateCharge": true,
    "Payments": [
      {
        "PaymentType": 2,
        "CreditCardTypeCode": "{{CreditCardTypeCode}}",
        "Code": "{{MaskedCard}}",
        "CurrencyCode": "TRY",
        "ExchangeRate": 1,
        "Amount": 1,
        "InstallmentCount": 1,
        "VPosBankCode": "{{VPosBankCode}}",
        "POSProvisionID": "{{POSProvisionID}}",
        "PaymentProviderCode": "{{PaymentProviderCode}}",
        "CorrelationID": "{{CorrelationID}}"
      }
    ]
  },
  "Invoice": {
    "ModelType": 26,
    "CustomerCode": "{{CustomerCode}}",
    "OfficeCode": "{{OfficeCode}}",
    "CustomerTypeCode": 4,
    "PosTerminalID": 400,
    "IsCompleted": true,
    "Lines": [
      {
        "Qty1": 1,
        "ItemTypeCode": 4,
        "ItemCode": "{{CommissionItemCode}}",
        "AmountVI": 0.04
      }
    ],
    "Payments": [
      {
        "PaymentType": 2,
        "CreditCardTypeCode": "{{CreditCardTypeCode}}",
        "Code": "{{MaskedCard}}",
        "CurrencyCode": "TRY",
        "ExchangeRate": 1,
        "Amount": 0.04,
        "InstallmentCount": 1,
        "VPosBankCode": "{{VPosBankCode}}",
        "POSProvisionID": "{{POSProvisionID}}",
        "PaymentProviderCode": "{{PaymentProviderCode}}",
        "CorrelationID": "{{CorrelationID}}"
      }
    ],
    "PostalAddress": {
      "FirstName": "{{FirstName}}",
      "LastName": "{{LastName}}",
      "Address": "{{Address}}",
      "CountryCode": "TR",
      "StateCode": null,
      "CityCode": null,
      "DistrictCode": null,
      "TaxNumber": "",
      "IdentityNum": "{{IdentityNum}}"
    },
    "InvoiceDate": "2026-10-26T00:00:00",
    "FormType": 44
  }
}
```

Tarih alanları ISO biçimindedir. `PosTerminalID: 400` ve tutarlar gösterim değerleridir; terminal, müşteri, ofis, mağaza ve masraf kartı hedef kurulumdan alınmalıdır. Alan adı her iki bölümde de katalogdaki `PosTerminalID` yazımıyla kullanılır.

### Kart tipi, sanal POS bankası ve ödeme sağlayıcısı

Kart ödemesinde aşağıdaki üç kod farklı tanımları seçer. İşlem iki ödeme satırına bölünüyorsa her satırda uygun eşleme ayrıca yapılır; tek kart işlemiyle ilişkili iki satır gösterilen senaryoda aynı yer tutucuları kullanır.

| Alan | Açıklama | Kullanım kuralı |
|---|---|---|
| `CreditCardTypeCode` | Nebim tarafındaki kredi kartı/POS kart tipi tanımı | Her iki `Payments` dizisinde `{{CreditCardTypeCode}}` ile gösterilir. Sağlayıcı adı veya banka kodunun yerine kullanılmaz |
| `VPosBankCode` | Sanal POS işlemiyle ilişkilendirilen banka kodu | Her iki dizide `{{VPosBankCode}}` ile gösterilir; metin olarak gönderilir. Baştaki sıfırlar ve harf önekleri korunur |
| `PaymentProviderCode` | Ödeme sağlayıcısının tanım kodu | `{{PaymentProviderCode}}` kullanılır; kart ve banka tanımlarıyla eşleşmesi hedef kurulumda doğrulanır |
| `POSProvisionID` | POS provizyon/işlem referansı | Ödeme sisteminden gelen değer metin olarak taşınır; yeni bir provizyon numarası uydurulmaz |
| `CorrelationID` | İlişkili ödeme kayıtlarını izlemek için GUID | Aynı mantıksal işlemle ilişkili satırlarda aynı değer kullanılabilir; tek başına mükerrer kayıt önleme garantisi değildir |
| `Code` | Bu senaryoda maskelenmiş kart bilgisi taşıyan özel ödeme girdisi | `{{MaskedCard}}` ile gösterilir. Alanın yorumlanması ödeme türüne/entegratör yoluna bağlıdır; nakit kasa koduyla aynı anlamda değerlendirilmez |

**`VPosBankCode` önemlidir:** `0010` ile `TR0010` aynı metin değildir. Başına otomatik `TR` eklemeyin, harfleri veya sıfırları kaldırmayın, sayıya dönüştürmeyin. Sağlayıcıdan gelen kod ile Nebim'in beklediği kod farklıysa açık bir banka kodu eşlemesi kullanın. `PaymentProviderCode`, `CreditCardTypeCode` ve `VPosBankCode` birlikte doğru tanımlara karşılık gelmelidir; yalnız birinin doğru olması bütün eşlemeyi doğrulamaz.

`CreditCardTypeCode`, `VPosBankCode`, `POSProvisionID`, `PaymentProviderCode` ve `CorrelationID` katalogdaki `PaymentDataSourceItem` ve `CreditCardPaymentLine` tiplerinde giriş alanlarıdır. Bu tiplerde bulunmaları, özel `Payments` girdisinden her alanın her sürümde aynı biçimde aktarılacağını tek başına kanıtlamaz. `PaymentType`, `Code` ve özel blok eşlemesi ilgili işlem yolunda ayrıca doğrulanmalıdır.

### Taksit tahsilatı: Payment

| Alan | Kullanım |
|---|---|
| `ModelType: 45` | Taksit ödeme kapatma modeli |
| `CustomerTypeCode: 4` | Perakende müşteri türü |
| `CustomerCode` | Tahsilatın bağlanacağı müşteri |
| `OfficeCode`, `StoreCode`, `PosTerminalID` | İşlemin ofis, mağaza ve POS terminali bağlamı |
| `OperationDate` | Ödeme işlem tarihi |
| `EarlyPaymentDiscount` | Erken ödeme indirimiyle ilgili sayısal alan; 0 değeri örnekte gönderilir. Hesaplama önceliği ve otomatik indirim davranışı ayrıca doğrulanır |
| `ForceLateCharge` | Vade farkı uygulama seçeneği. Gerçek vade farkı tutarı ve fatura oluşturma davranışı bakiye, vade ve kurulum kurallarına bağlıdır |
| `Payments[].Amount` | Bu bölümde taksit/borç ödemesine ayrılan tahsilat tutarı |
| `Payments[].InstallmentCount` | Kart ödeme satırının taksit sayısı; müşterinin kaç borç taksidinin kapatılacağını belirten bir sayaç değildir |

`ForceLateCharge: true` ile `Invoice.FormType: 44` farklı amaçlara sahiptir. Vade farkı seçeneği, kredi kartı komisyon tutarının hesaplama yöntemi veya komisyon faturasının yerine geçen bir alan değildir.

Genel şablonda `DebitLines` gönderilmemiştir; bu durum bütün borçların otomatik kapanacağı veya belirli taksitlerin seçildiği anlamına gelmez. Ödeme dağıtımı hedef kurulumda doğrulanır. Belirli borç taksitleri seçilecekse `Payment` nesnesine aşağıdaki ek alan uygulanabilir; gerçek mevcut `DebitID` değerleri ve hedef sürümün özel giriş desteği doğrulanmalıdır:

```json
{
  "DebitLines": [
    {
      "DebitID": "{{DebitID}}"
    }
  ]
}
```

Bu parça tek başına 208 isteği değildir. `DebitID` borç satırının kayıtlı GUID'sidir; yeni kimlik üretilmez. Birden fazla satır gönderiliyorsa ödeme dağıtımı için seçilen sıra korunmalıdır. Ayrıntılar [45. model sayfasında](045-CloseInstallmentPayment.md) açıklanır.

### Komisyon faturası: Invoice

`ModelType: 26`, `RetailInstallmentSale` modelidir. Fatura türü `FormType: 44` ile `CreditCardCommission` olarak belirtilir. Satırdaki `ItemTypeCode: 4`, `Expense` (masraf) türüdür; `ItemCode` hedef kurulumdaki komisyon/masraf kartını seçer. Bu kodlar serbest açıklama veya hesaplama oranı değildir.

`Qty1: 1` bir satır miktarını, `AmountVI: 0.04` satırın bu senaryodaki tutarını gösterir. `Invoice.Payments[].Amount: 0.04` fatura tarafındaki ödemeyi gösterir. `IsCompleted: true` tamamlanma isteğidir; fatura başarısı yanıt üzerinden kontrol edilir.

`PostalAddress` fatura muhatabının ad, soyad, adres ve kimlik/vergi bilgilerini taşır. `FirstName` ve `LastName` katalogda ayrı alanlardır; her biri en fazla 20 karakterdir. Gerçek bilgileri doğru alanlara eşleyin. Bölge/şehir/ilçe için örnekteki `null` değerler bu alanların her kurulumda boş bırakılabileceğini göstermez. Bireysel/kurumsal müşteri ve e-belge kurallarına göre kimlik, vergi ve adres doğrulaması ayrıca yapılır.

### Tutarların ve işlem referanslarının ilişkisi

Örnekte taksit tahsilatı 1 TRY, komisyon faturasının ödeme satırı 0,04 TRY'dir. Bunlar farklı amaçlara ayrılan tutarlardır. Birlikte değerlendirildiklerinde 1,04 TRY ederler; bu aritmetik toplam bankada gerçekten ne kadar tahsil edildiğini veya komisyon oranının nasıl hesaplandığını kanıtlamaz. Gerçek banka tahsilatı, belge toplamları, vergi ve yuvarlama kurallarıyla mutabakat yapılmalıdır. 0,04 değerinden evrensel bir komisyon oranı türetilmez.

Aynı banka tahsilatıyla ilişkiliyse iki ödeme satırındaki provizyon ve korelasyon bilgileri tutarlı taşınır. Farklı banka işlemleri kullanılıyorsa her birinin gerçek referansı kullanılır. Alanları aynı göndermek bankada ikinci bir tahsilat yapılmadığını veya kayıtların otomatik tekilleştirildiğini garanti etmez. Bu modelin bankaya provizyon/tahsilat çağrısı yaptığı da yalnız bu gövdeden çıkarılamaz.

### Örnek response

Kaynak işlem akışı kök isteğe `Payment.PaymentHeaderID`, `Invoice` varsa `Invoice.InvoiceHeaderID` ekler. Aşağıdaki JSON yalnız eklenen kimliklerin konumunu gösteren yanıt parçasıdır; tam yanıt veya canlı başarı yakalaması değildir. İstek alanları ve diğer çıktılar gerçek servis yanıtına bağlıdır.

```json
{
  "ModelType": 208,
  "Payment": {
    "ModelType": 45,
    "PaymentHeaderID": "{{PaymentHeaderID}}"
  },
  "Invoice": {
    "ModelType": 26,
    "InvoiceHeaderID": "{{InvoiceHeaderID}}"
  }
}
```

`PaymentHeaderID` ve `InvoiceHeaderID` sonuç kimlikleridir; yeni işlem başlatırken doldurulacak anahtarlar gibi genel isteğe eklenmez. Her iki alt işlemin sonucunu ayrı değerlendirin. 26.10.1 sözleşmesindeki yerel ödeme ve fatura transaction sırası aşağıda açıklanmıştır; dış sağlayıcı ve commit sonrası işlemler ayrıca değerlendirilir.

### 26.10.1 sözleşme notları

Ödeme ve ek fatura kayıt sırası şöyledir:

1. `Payment` nesnesi model 45 olarak hazırlanır; gönderilmemiş ofis ve mağaza alanları oturumun konum bilgilerinden tamamlanır.
2. `DebitLines` kayıtlı borç satırı GUID'lerine, `Payments` özel ödeme veri kaynağına dönüştürülür. `ATAttributes` ödeme özelliklerine aktarılır.
3. Ödeme kaydı bir transaction kapsamında kaydedilir. `Invoice` varsa fatura kaydı `UseJoinedSqlTransactionScope` ile aynı transaction'a katılır ve `Invoice.InvoiceHeaderID` eklenir.
4. Transaction bağlantısı varsa commit edilir; ardından ilgili ertelenmiş faturaların e-Arşiv gönderim akışı başlatılır.
5. `Payment.PaymentHeaderID` eklenir ve kök nesne döner.

Bu sürümde yerel ödeme ve ek fatura kayıtları ortak transaction yolunu kullanır. Banka/ödeme sağlayıcısı işlemleri ve commit sonrasındaki e-Arşiv işlemleri için aynı atomiklik sonucu çıkarılamaz. Commit sonrasında bir hata oluşması, yerel kayıtların geri alındığını göstermez. Hata veya zaman aşımında ödeme, fatura ve sağlayıcı sonuçları kontrol edilmeden yeniden gönderim yapılmaz.

### Okuma / silme / şablon

208 özel bir işlemdir; genel `GetModel` veya `Delete` gövdesi türetilmez. Üretilen ödeme/fatura kayıtlarının sonradan kontrolü için ilgili modelin ve kurulumun doğrulanmış sorgu yolu kullanılmalıdır; dönen kimlikleri her endpoint'e aynı adla göndermeyin.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=208` → `{"ModelType":208}`.

`NewModel` yalnız model kodunu gösterir; iç içe `Payment`/`Invoice` alanlarını veya zorunluluklarını sağlayan tam şablon değildir.

### Modelde hata değerlendirmesi

Ortak giriş/oturum, tür, referans, iş kuralı ve yetki/lisans durumları [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Yalnız HTTP durumuna bakmayın; gövdedeki `ExceptionMessage`, `Exception` ve hata `StatusCode` alanlarını da kontrol edin. Hata yanıtındaki `ModelType: 0`, isteğin modelini 0 yapmayı gerektirmez.

Ödeme veya fatura sonucunda zaman aşımı olursa işlem belirsiz kabul edilir. Yeni `CorrelationID`, provizyon referansı veya kuyruk anahtarıyla körlemesine yeniden göndermeyin; önce ödeme ve fatura kayıtlarını, ayrıca sağlayıcı/banka tahsilatını kontrol edin. Korelasyon GUID'si ile HTTP `Idempotent-Key` farklı alanlardır. Commit sonrasında e-Arşiv veya sağlayıcı sonucunda hata oluşması, yerel ödeme/fatura kayıtlarının geri alındığını göstermez.

### Giriş / çıkış alanları

Sabit bir 208 entity alan tablosu yoktur; dinamik işlem yapısı ve iç modellerin sözleşmeleri birlikte değerlendirilir. Bir alanın listelenmesi zorunlu olduğunu, genel tabloda bulunmaması isteğe bağlı olduğunu göstermez.

| Alan | JSON biçimi | Yön / açıklama |
|---|---|---|
| `ModelType` | sayı: 208 | Kök işlem kodu |
| `Payment` | nesne | Model 45 ödeme gövdesi |
| `Payment.Payments` | dizi | Özel ödeme girdisi; kart/POS/sağlayıcı eşlemesi doğrulanmalı |
| `Invoice` | nesne | Varsa ek fatura gövdesi; bu senaryoda model 26 |
| `Invoice.Lines` | dizi | Fatura satırları; bu senaryoda masraf türünde komisyon satırı |
| `Invoice.Payments` | dizi | Fatura tarafındaki özel ödeme girdisi |
| `Invoice.PostalAddress` | nesne | Fatura muhatabı ve adres bilgileri |
| `Payment.PaymentHeaderID` | GUID metni | İşlem sonucunda eklenen ödeme kimliği |
| `Invoice.InvoiceHeaderID` | GUID metni | Fatura varsa işlem sonucunda eklenen fatura kimliği |

Alt alanlar için [model 45](045-CloseInstallmentPayment.md), [model 26](026-InvoiceRI.md) ve [tip sözlüğü](../TYPES.md) kullanılır. Genel metadata şeması ile özel entegratör ödeme girdileri aynı JSON sözleşmesi olarak değerlendirilmemelidir.
