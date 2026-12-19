[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-32"></a>

## 32 — Query / Kayıtlı rapor/sorgu çalıştırma

Kayıtlı rapor/sorgu çalıştırır; keyfi SQL gövdesi değildir. Sonuç kolonları rapora bağlıdır.

Somut kök: `Özel / dinamik işlem`. Grup: Özel işlemler. Örnek kanıtı: `source-operation-template`.

### 26.10.1 sözleşme notları

Rapor/sorgu çalıştırılmadan önce `ReportName` ve `QueryName` çifti için entegratör izin denetimi uygulanır. Geçerli token tek başına bu sorguyu çalıştırma izni sağlamaz. İzin bulunmadığında sorgu çalıştırılmış kabul edilmez; belirli bir HTTP hata kodu veya yerelleştirilmiş hata metni garanti edilmez.

`ReportName` alanı yoksa `V3Integrator`, `QueryName` boşsa `V3Query` varsayılanı kullanılır. Bu adlar altında sorgunun tanımlı ve izinli olması ayrıca gerekir. Eksik `Skip` ve `Take` değerleri 0 olarak tamamlanır; `Take: 0` sonucunun kapsamı rapor sözleşmesinden doğrulanmalıdır. `Criteria` kayıtlı raporun filtre diline göre işlenir.

### Örnek request

`POST {{baseUrl}}/IntegratorService/RunQuery/{{token}}`

Alanların birlikte kullanımını gösteren istek şablonudur; asgari zorunlu alan listesi veya canlı başarı kaydı değildir. Yer tutucular ve kurulumdaki iş kuralları tamamlanmalıdır.

```json
{
  "ModelType": 32,
  "ReportName": "{{ReportName}}",
  "QueryName": "{{QueryName}}",
  "Criteria": "{{Criteria}}",
  "Skip": 0,
  "Take": 100
}
```

### Kullanım açıklamaları ve senaryolar

Bu bölüm 25.4.1.0 sözleşmesi temelinde hazırlanmıştır. İstekler canlı serviste çalıştırılmamıştır; alanların bulunması her iş akışında zorunlu oldukları veya her kurulumda aynı varsayılanla işlendiği anlamına gelmez.

#### Kayıtlı fiyat, stok ve adres sorguları

`ReportName` ve `QueryName`, sunucuda tanımlı rapor/sorguyu seçer. `Criteria` bu tanımın beklediği filtre metnidir; keyfi SQL veya her sorguda geçerli tek bir filtre dili değildir. Ürün filtresi kullanılacaksa kolon adı, operatör ve kaçış kuralları ilgili sorgu tanımından alınmalıdır. `Skip` ve `Take` sayısal sayfalama alanlarıdır; `Take: 0` değerinin tüm kayıtları döndüreceği doğrulanmadan varsayılmaz.

#### Sorgu sonucunun okunması

Normal sonuç satır nesnelerinden oluşan bir dizidir; kolonlar seçilen tanıma bağlıdır. Stok/fiyat sorgusunun kolonlarını adres sorgusuna sabitlemeyin. GUID, null ve eski `/Date(...)/` tarih değerlerini koruyarak dönüştürün. Dönen kullanıcı, adres, vergi ve kimlik alanlarını gereksiz yere loglamayın. HTTP 200 içindeki iş hatalarını da kontrol edin.

#### Sonuç tablosunu entity modeliyle karıştırmama

Bir sonuç tablosunda `OrderHeaderID` veya `OrderNumber` bulunması, tablonun fatura entity şeması olduğu anlamına gelmez. Sorgu adından da Model 8 veya Model 7 için giriş/çıkış sözleşmesi çıkarılmaz. Kolonlar kayıtlı raporun seçtiği tablolara ve ilişkilere bağlıdır; aktarımı bu raporun tanımıyla eşleştirin. Büyük sonuçlarda `Skip`/`Take` ile sayfalama davranışını ve sıralamanın kararlılığını doğrulayın; eldeki satır sayısını bütün verinin döndüğü kanıtı saymayın.

### Örnek response

Şematik sonuç dizisi; ORNEK_KOLON gerçek/sabit kolon değildir. Prosedür/rapor kolonları kullanılır.

```json
[
  {
    "ORNEK_KOLON": "DEGER"
  }
]
```

### Okuma / silme / şablon

Özel işlem için genel GetModel/Delete gövdesi uydurulmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=32` → `{"ModelType":32}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, isteğin model kodunu 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

Sabit entity alan listesi yok; yukarıdaki dinamik işlem sözleşmesini kullanın.

Özel işlemde dinamik gövde esas alınır. Model163 tablosu yalnız doğrulanan baz header alanlarını,113 tablosu seçilen CustomerAttribute örneğini gösterir; selector ve özel nested gövdeler ayrıca ele alınır.
