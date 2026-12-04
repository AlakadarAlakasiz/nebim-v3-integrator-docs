[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-45"></a>

## 45 — CloseInstallmentPayment / Taksit ödeme kapatma

Taksit ödeme kapatma için Taksit ödeme işlemleri grubundaki model. Somut factory tipi NebimV3.UIWindowsForm.CloseInstallmentPaymentModel. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.UIWindowsForm.CloseInstallmentPaymentModel`. Grup: Taksit ödeme işlemleri. Örnek kanıtı: `metadata-template`.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Genel metadata alanları ve kullanım girdilerini birlikte gösteren şablondur; asgari zorunlu alan listesi değildir. Özel ödeme, indirim veya satır girdilerinin gerekliliği işlem türüne ve hedef sürüme göre doğrulanmalıdır. Kurulumdaki kodlar ayrıca doldurulur.

```json
{
  "ModelType": 45,
  "CustomerCode": "{{CustomerCode}}",
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "OperationDate": "2026-01-01T00:00:00",
  "DocumentNumber": "{{DocumentNumber}}",
  "CustomerTypeCode": 4,
  "DebitLines": [
    {
      "DebitID": "{{DebitID}}"
    }
  ],
  "Payments": [
    {
      "PaymentType": 4,
      "Code": "{{BankPaymentCode}}",
      "CreditCardTypeCode": "",
      "InstallmentCount": 1,
      "CurrencyCode": "TRY",
      "Amount": 100
    }
  ],
  "PosTerminalID": 1,
  "ForceLateCharge": false,
  "ForcePrePaidDiscount": false
}
```


### Belirli taksitleri veya müşteri borcunu ödeme

Taksit ödeme isteği müşteri türü/kodu, ofis-mağaza-POS bağlamı, işlem tarihi ve ödeme bilgilerini taşır. `CustomerTypeCode: 4` perakende müşteridir. `PosTerminalID` katalogdaki alan yazımıdır.

Belirli taksitleri hedeflemek için `DebitLines` içinde mevcut borç satırlarının `DebitID` GUID'leri gösterilir. Yeni GUID üretmek borcu seçmez. `DebitLines` gönderilmeden müşteri borcuna ödeme dağıtımı da ayrı bir kullanım biçimidir. Vadeye ve satır sırasına göre dağıtım, kısmi ödeme ve kalan borcun kapanma davranışı hedef kurulumda doğrulanmalıdır; ödeme tutarının bütün taksitleri kapatacağını varsaymayın.

`DebitLines` ve `Payments`, özel istek girdileridir. Genel metadata modelinde `DebitIDs` ve `PaymentDataSource` bulunur; bu alanlar aynı JSON yapıları değildir. Bu nedenle genel metadata tablosundaki eksiklik, özel blokların isteğe bağlı olduğunu kanıtlamaz. Hedef endpoint'in bu biçimi kabul ettiği doğrulanmalıdır.

`ForceLateCharge: true` vade farkı uygulama, `ForcePrePaidDiscount: true` erken ödeme indirimi uygulama amacıyla kullanılır. Bu alanlar katalogda vardır. Vade farkı faturası oluşturma ve indirim tutarı; vade, bakiye ve kurulumun hesaplama kurallarına bağlıdır. Bayrağı göndermek tek başına yeni fatura oluşacağını garanti etmez. `IsRefundPayment` ve `RefundPayment` genel metadata giriş alanlarında doğrulanmadığından bu şablona eklenmemiştir.

Aşağıdaki kullanım isteği canlı başarı yakalaması değildir. Kodlar ve GUID yer tutucuları hedef işlemden alınır; JSON örneği doğrudan servis gövdesine yazılır.

```json
{
  "ModelType": 45,
  "CustomerTypeCode": 4,
  "CustomerCode": "{{CustomerCode}}",
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "PosTerminalID": 1,
  "OperationDate": "2026-12-04T10:00:00",
  "ForceLateCharge": false,
  "ForcePrePaidDiscount": false,
  "DebitLines": [
    {
      "DebitID": "{{DebitID}}"
    }
  ],
  "Payments": [
    {
      "PaymentType": 4,
      "Code": "{{BankPaymentCode}}",
      "CreditCardTypeCode": "",
      "InstallmentCount": 1,
      "CurrencyCode": "TRY",
      "Amount": 100
    }
  ]
}
```

### Ödeme yöntemleri ve tutar kontrolü

`Payments` bloğunda 1 nakit, 2 kredi kartı, 3 satışta kredi çeki/hediye kartı, 4 banka havalesi/EFT, 7 iadede kredi çeki/hediye kartı kullanımı gösterilir. Bu özel kodların kabulü ve işlem türüyle uyumu hedef sürümde doğrulanmalıdır; her yöntem her modelde destekleniyor sayılmaz.

Nakit için `Code` kasa hesabıdır; havalede banka/ödeme hesabını, kartla ödemede `CreditCardTypeCode` kart tanımını, kredi çeki kullanımında `Code` seri numarasını taşır. Boş kod ile geçerli hesap kodunu eşdeğer saymayın. Kredi çeki satış faturasıyla kartın ödeme aracı olarak kullanılması ayrı işlemlerdir.

`Amount` JSON sayı, `CurrencyCode` string gönderilir. Para tutarını kültüre bağlı virgüllü metne çevirmeyin. Taksit sayısı için kabul edilen değerleri kurulumdan alın. Birden fazla ödeme satırı kullanılacaksa toplam ödeme, indirim/puan ve hesaplanan belge toplamıyla birlikte kontrol edilir.

### Kiosk akışında borç seçimi ve ödeme sırası

Önce mağaza kullanıcısıyla Connect yapılır. Borç ve taksit bilgileri, hedef kurulumda tanımlı sorgu/prosedürlerden müşteri ve ofis bağlamında alınır. Model33 kullanılacaksa gerçek kayıtlı prosedür adı ve parametre sözleşmesi bilinmelidir; kimlik bilgisiyle sorgulayan evrensel bir prosedür adı varsayılmaz.

Kullanıcının seçtiği taksitlerin mevcut `DebitID` değerleri `DebitLines` dizisine seçim/ödeme sırası korunarak yazılır. Sıralamanın ödeme dağıtımına etkisi hedef sürümde doğrulanmalıdır. Ödeme toplamı seçilen borcun tamamını karşılamıyorsa bütün taksitlerin kapandığını varsaymayın. Başarıda dönen sonucu kontrol edin; zaman aşımında aynı ödeme için yeni istek göndermeden önce ilk tahsilatın gerçekleşip gerçekleşmediğini sorgulayın.

Alanların metadata’da bulunması iş kuralları bakımından isteğe bağlı olduklarını göstermez. HTTP durumuyla birlikte `ExceptionMessage`, `Exception` ve gövdedeki hata `StatusCode` değerlendirilir. Zaman aşımında ilk işlemin sonucu sorgulanmadan yeniden yazma yapılmaz.

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 45,
  "CustomerCode": "{{CustomerCode}}",
  "OfficeCode": "{{OfficeCode}}",
  "StoreCode": "{{StoreCode}}",
  "OperationDate": "2026-01-01T00:00:00",
  "DocumentNumber": "{{DocumentNumber}}",
  "CustomerTypeCode": 0
}
```

### Okuma / silme / şablon

Yazılabilir anahtar yok; kaynak LoadEntity normal setter yolundan aday belge numarası gösterilir. Model bazında yükleme akışı doğrulanmış değildir.

`POST {{baseUrl}}/IntegratorService/GetModel/{{token}}`

```json
{
  "ModelType": 45,
  "DocumentNumber": "{{DocumentNumber}}"
}
```

Delete aynı iş anahtarıyla /IntegratorService/Delete/{token} üzerinden modelin kaynak silme kurallarını uygular. Lisans/yetki, kilitli/korunan kayıtlar ve FK davranışı ayrıca geçerlidir; generic cascade varsayılmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=45` → `{"ModelType":45}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, istek modelinin `ModelType` değerini 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

| Alan | CLR / JSON türü | Giriş | Çıkış | Anahtar | En fazla karakter | Not |
|---|---|---|---|---|---:|---|
| CustomerCode | `System.String` | true | true | — | — | Scalar |
| CustomerTypeCode | `NebimV3.ApplicationCommon.CurrAccTypes` | true | true | — | — | Scalar |
| DebitIDs | `System.Collections.Generic.IEnumerable<System.Guid>` | true | false | — | — | Scalar |
| DocumentNumber | `System.String` | true | true | — | — | Scalar |
| EarlyPaymentDiscount | `System.Double` | true | true | — | — | Scalar |
| ForceLateCharge | `System.Boolean` | true | true | — | — | Scalar |
| ForcePrePaidDiscount | `System.Boolean` | true | true | — | — | Scalar |
| MonthlyLateChargeRate | `System.Double` | true | true | — | — | Scalar |
| OfficeCode | `System.String` | true | true | — | — | Scalar |
| OperationDate | `System.DateTime` | true | true | — | — | Scalar |
| PaymentDataSource | `NebimV3.UIWindowsForm.PaymentDataSource` | true | false | — | — | Scalar |
| PosTerminalID | `System.Int16` | true | true | — | — | Scalar |
| SeriesCode | `System.String` | true | true | — | — | Scalar |
| StoreCode | `System.String` | true | true | — | — | Scalar |
