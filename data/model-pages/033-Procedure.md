[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-33"></a>

## 33 — Procedure / İzinli prosedür çalıştırma

Saklı prosedür çalıştırır. Özgün servis ProcName ve Parameters alanlarını kullanır; prosedürün salt okunur olduğu varsayılmaz.

Somut kök: `Özel / dinamik işlem`. Grup: Özel işlemler. Örnek kanıtı: `source-operation-template`.

### 26.10.1 sözleşme notları

Prosedür komutu oluşturulmadan önce `ProcName` için entegratör izin denetimi uygulanır. Geçerli oturum prosedür çalıştırma izninin yerine geçmez. `RunProcReturnSingle` ortak prosedür yolunu kullandığından aynı izin denetimine tabidir.

Ortak yordam yolu `sp_executesql` çağrısını reddeder. Diğer prosedürler uygulamanın entegratör izin kurallarına tabidir; prosedürün tanımlı olması tek başına çalıştırılabilir olduğunu göstermez. `Parameters` dizisi ve parametre ad/değer eşlemesi korunur. İzin reddinde belirli bir HTTP durum kodu veya yerelleştirilmiş hata metni varsayılmamalıdır.

### Örnek request

`POST {{baseUrl}}/IntegratorService/RunProc/{{token}}`

Alanların birlikte kullanımını gösteren istek şablonudur; asgari zorunlu alan listesi veya canlı başarı kaydı değildir. Yer tutucular ve kurulumdaki iş kuralları tamamlanmalıdır.

```json
{
  "ModelType": 33,
  "ProcName": "{{ProcName}}",
  "Parameters": [
    {
      "Name": "{{ParameterName}}",
      "Value": "{{ParameterValue}}"
    }
  ]
}
```

### Kullanım açıklamaları ve senaryolar

Bu bölüm 25.4.1.0 sözleşmesi temelinde hazırlanmıştır. İstekler canlı serviste çalıştırılmamıştır; alanların bulunması her iş akışında zorunlu oldukları veya her kurulumda aynı varsayılanla işlendiği anlamına gelmez.

#### Parametreli prosedür çalıştırma

`ProcName` izin verilen prosedür adını seçer; parametreler `Parameters` dizisinde `Name`/`Value` çiftleri olarak gönderilir. Parametre adlarını, @ önekini ve değer türlerini gerçek prosedür imzasıyla eşleştirin. Aynı parametreyi farkında olmadan birden çok kez göndermeyin. Prosedür adı URL’ye konacaksa dördüncü path segmenti yerine ilgili query sözleşmesi kullanılmalıdır.

#### Mağaza siparişlerini tarih aralığında listeleme

Sipariş listeleyen bir kurulum prosedürü `StartDate` ve `FinishDate` parametreleri alabilir. Aşağıdaki gövde bu parametre düzenini gösterir; prosedür adı, parametre yazımı ve tarih biçimi kurulumdaki tanımdan alınmalıdır.

```json
{
  "ModelType": 33,
  "ProcName": "{{StoreOrdersProcedure}}",
  "Parameters": [
    {
      "Name": "StartDate",
      "Value": "2026-12-01"
    },
    {
      "Name": "FinishDate",
      "Value": "2026-12-04"
    }
  ]
}
```

#### Siparişin mağaza ve ofis bilgisini değiştirme

Sipariş bağlamını güncelleyen bir kurulum prosedürü `OrderNumber`, `StoreCode` ve `OfficeCode` parametreleri alabilir. Bu işlem veri değiştirir; salt okunur listeleme çağrısı gibi değerlendirilmemelidir. Prosedürün varlığı, izinleri ve siparişin değiştirilebilir durumu doğrulanmalıdır.

```json
{
  "ModelType": 33,
  "ProcName": "{{UpdateOrderContextProcedure}}",
  "Parameters": [
    {
      "Name": "OrderNumber",
      "Value": "{{OrderNumber}}"
    },
    {
      "Name": "StoreCode",
      "Value": "{{StoreCode}}"
    },
    {
      "Name": "OfficeCode",
      "Value": "{{OfficeCode}}"
    }
  ]
}
```

#### Personel izin sonuçları ve tek satır yanıt

İzin hakkı hesaplayan bir prosedür kıdem, hak edilen/kullanılan gün ve devreden izin kolonları döndürebilir; bu kolonlar her prosedürün standart yanıtı değildir. Normal RunProc ilk tabloyu satır dizisi olarak, RunProcReturnSingle ilk satırı nesne veya null olarak döndürebilir. Veri değiştiren prosedürlerde zaman aşımı sonrası tekrar çalıştırmadan önce işlem durumu kontrol edilir.

#### Kiosk taksit tahsilatı öncesinde borç seçimi

Kiosk akışında önce `IdentityNum` ile müşteri borçları ve ilgili mağazalar sorgulanabilir. Ardından seçilen müşterinin `CurrAccCode` ve `OfficeCode` değerleriyle taksitler listelenir; tahsil edilecek taksidin `DebitID` değeri bu sonuçtan alınır. Bu sorgular için kullanılacak `ProcName`, parametre adları ve sonuç kolonları kurulumda tanımlı prosedür sözleşmesine bağlıdır; evrensel bir prosedür adı varsayılmaz. `IdentityNum` string tutulur ve loglanmaz. Borç listelemek ile ödemeyi kaydetmek ayrı işlemlerdir; taksit kapatma/tahsilat için Model 45 akışı ayrıca değerlendirilir.

### Örnek response

Şematik sonuç dizisi; ORNEK_KOLON gerçek/sabit kolon değildir. Prosedür/rapor kolonları kullanılır.

```json
[
  {
    "ORNEK_KOLON": "DEGER"
  }
]
```

RunProcReturnSingle aynı gövdeyle ilk satır nesnesi veya null döndürür. Prosedür kolonları ve yan etkileri tanıma bağlıdır; read-only olduğu varsayılmaz.

### Okuma / silme / şablon

Özel işlem için genel GetModel/Delete gövdesi uydurulmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=33` → `{"ModelType":33}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, isteğin model kodunu 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

Sabit entity alan listesi yok; yukarıdaki dinamik işlem sözleşmesini kullanın.

Özel işlemde dinamik gövde esas alınır. Model163 tablosu yalnız doğrulanan baz header alanlarını,113 tablosu seçilen CustomerAttribute örneğini gösterir; selector ve özel nested gövdeler ayrıca ele alınır.
