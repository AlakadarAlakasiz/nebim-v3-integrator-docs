[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-1"></a>

## 1 — Login / Nebim kullanıcısıyla giriş

Nebim kullanıcısını doğrular ve token oluşturur. Validate=true ile giriş doğrulanmalıdır; session/auto-login davranışı kuruluma bağlıdır.

Somut kök: `Özel / dinamik işlem`. Grup: Giriş ve oturum. Örnek kanıtı: `source-operation-template`.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Connect`

Alanların birlikte kullanımını gösteren istek şablonudur; asgari zorunlu alan listesi veya canlı başarı kaydı değildir. Yer tutucular ve kurulumdaki iş kuralları tamamlanmalıdır.

```json
{
  "ModelType": 1,
  "DatabaseName": "{{DatabaseName}}",
  "UserGroupCode": "{{UserGroupCode}}",
  "UserName": "{{UserName}}",
  "Password": "{{Password}}",
  "Validate": true
}
```

### Kullanım açıklamaları ve senaryolar

Bu bölüm 25.4.1.0 sözleşmesi temelinde hazırlanmıştır. İstekler canlı serviste çalıştırılmamıştır; alanların bulunması her iş akışında zorunlu oldukları veya her kurulumda aynı varsayılanla işlendiği anlamına gelmez.

#### Veritabanı ve kullanıcı grubuyla oturum açma

`DatabaseName` hedef Nebim veritabanını, `UserGroupCode` kullanıcı grubunu ve `UserName` Nebim kullanıcısını seçer. Mağaza kullanıcısıyla bağlanırken de aynı alanlar kullanılır; kullanıcı adı mağaza kodu biçiminde olsa bile ayrı bir mağaza giriş modeli oluşmaz. Veritabanı hesabıyla Nebim kullanıcısını karıştırmayın. `DatabaseServer` gerekiyorsa yapılandırmadan eklenir.

#### Token ve doğrulama

`Validate: true` ile gerçek giriş doğrulanır. Başarı gövdesinde hata bulunmadığı ve `Token` değerinin boş olmadığı denetlenir; sonraki çağrılarda token URL segmentine yazılır. Parola ve tokenı belgeye, istemci arayüzüne veya loga taşımayın. Session/cookie kullanan kurulumun sözleşmesi ayrıca doğrulanmalıdır.

### Örnek response

Giriş başarı biçimi; token yer tutucudur.

```json
{
  "Status": "Connection Created Successfully",
  "StatusCode": 200,
  "Token": "{{token}}"
}
```

### Okuma / silme / şablon

Özel işlem için genel GetModel/Delete gövdesi uydurulmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=1` → `{"ModelType":1}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, isteğin model kodunu 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

Sabit entity alan listesi yok; yukarıdaki dinamik işlem sözleşmesini kullanın.

Özel işlemde dinamik gövde esas alınır. Model163 tablosu yalnız doğrulanan baz header alanlarını,113 tablosu seçilen CustomerAttribute örneğini gösterir; selector ve özel nested gövdeler ayrıca ele alınır.
