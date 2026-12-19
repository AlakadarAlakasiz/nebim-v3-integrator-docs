# 26.10.1 hotfix kullanım ve uyumluluk notları

[Model dizini](MODELS.md) · [HTTP ve hatalar](HTTP-AND-ERRORS.md) · [Postman koleksiyonu](Nebim-V3-242-model.postman_collection.json)

Bu ek, 25.4.1.0 temel sözleşmesinin üzerine 26.10.1 ürün paketinde doğrulanan model ve servis değişikliklerini ekler. 1–238 model kodları ve adları korunur; 239–242 kodları eklenir. Bütün eski tiplerin alanlarının aynı kaldığı veya yeniden çıkarıldığı anlamına gelmez.

## Yeni modeller

| ModelType | Model | Kullanım | Somut kök |
|---:|---|---|---|
| 239 | [OrderEXS](models/239-OrderEXS.md) | Masraf satış siparişi | `NebimV3.Orders.ExpenseSale` |
| 240 | [InvoiceEPCash](models/240-InvoiceEPCash.md) | Kasadan masraf alış faturası | `NebimV3.Invoices.ExpensePurchaseCash` |
| 241 | [InnerCGCE](models/241-InnerCGCE.md) | Hediye kartı sayım denkleştirmesi | `NebimV3.InnerTransactions.CountingGiftCardEqualization` |
| 242 | [SendGiftCardToDistributorStores](models/242-SendGiftCardToDistributorStores.md) | Distribütör mağazalara hediye kartı gönderimi | `NebimV3.Shipments.StoreTransfer` |

242, factory tarafından `SendGiftCardToDistributorStores` seçeneği açılan mağaza transferidir. Bu seçenek `NoTracking` olduğundan genel JSON giriş/çıkış alanı değildir; işlem `ModelType: 242` ile seçilir. Hediye kartı satırları ve önceki süreç ilişkileri ilgili model kurallarına göre hazırlanır.

Yeni model tabloları doğrulanan yeni bildirimleri ve korunmuş taban alanlarını birleştirir. Satır tipleri, geçici alanlar ve tam kalıtım kapsamı için model sayfalarındaki sınırlara bakın; tablolar asgari zorunlu alan listesi değildir.

## Sürüm yanıtı

`GET /IntegratorService/GetVersion` yanıtı yeni sözleşmede `IntegratorServiceVersion` ve `IntegratorVersion` alanlarını içeren bir nesnedir. Eski sözleşmenin JSON metin yanıtıyla birlikte sürüm uyumluluğu dikkate alınmalıdır. Paket etiketi ile assembly sürümü aynı kavram değildir. Özgün servisin bu iki biçim için `format=legacy` parametresi desteklediği doğrulanmamıştır.


Bu paketin assembly bildirimlerine göre sürüm yanıtının biçimi şöyledir:

```json
{
  "IntegratorServiceVersion": "25.10.1.0",
  "IntegratorVersion": "25.10.1.0"
}
```

Ürün paketi sürümü `26.10.1`, Entegratör assembly sürümü `25.10.1.0`, ilgili ERP başvuruları `26.10.1.0` olabilir. Bu nedenle bütün sürüm değerleri tek bir paket etiketiyle değiştirilmemelidir.

## Rapor ve prosedür izinleri

Model 32 sorguları rapor/sorgu çifti için, model 33 prosedürleri yordam adı için uygulamanın entegratör izin denetiminden geçer. Geçerli oturum bulunması tek başına işlem izni sağlamaz. `RunProcReturnSingle` de ortak yordam yolunu kullandığından aynı denetime tabidir. Ortak yordam yolu `sp_executesql` çağrısını reddeder. Diğer yordamlar için uygulamanın entegratör izin kuralları uygulanır. Belirli HTTP hata kodu veya hata mesajı garanti edilmez.

Model 32 için eksik `ReportName` değeri `V3Integrator`, boş `QueryName` değeri `V3Query` olarak işlenir. Bu varsayılan adlar altında sorgunun var veya izinli olduğu varsayılmaz. `Skip` ve `Take` eksik olduğunda 0 atanır; 0'ın sonuç kümesi üzerindeki etkisi rapor sözleşmesinden doğrulanmalıdır.

## Ödeme ve fatura kayıt sırası

208. model `Payment` nesnesini 45. model olarak işler. Ofis ve mağaza alanları gönderilmediyse oturumdaki konum bilgileri kullanılır. `DebitLines` kayıtlı borç GUID'lerine, `Payments` özel ödeme veri kaynağına dönüştürülür. `ATAttributes` ödeme verisinin özellik sözlüğüne aktarılır.

İşlem akışı ödeme kaydını bir transaction kapsamında kaydeder, `Invoice` varsa fatura kaydını aynı transaction'a katılarak oluşturur; transaction bağlantısı varsa commit edilir. Fatura kimliği `Invoice.InvoiceHeaderID` alanına eklenir. Transaction sonrasında ertelenmiş faturaların e-Arşiv gönderim akışı başlatılır; ödeme kimliği `Payment.PaymentHeaderID` alanına yazılır ve kök nesne döner.

Bu kayıt sırası banka/ödeme sağlayıcısı veya e-Arşiv işlemlerinin aynı transaction'a katıldığı anlamına gelmez. Commit sonrası hata ya da zaman aşımında ödeme ve fatura durumları kontrol edilmeden tekrar gönderim yapılmamalıdır. `CorrelationID` tek başına tekrar önleme mekanizması değildir.

## Fatura ve sipariş ek girdileri

Faturada `UseOrderPrice` veya `UseShipmentPrice` true olduğunda fiyat bulma seçimi `Manual`, diğer durumda `Always` olarak ayarlanır. Bu alanlar kaynak belge bağlantılarının ve kalan miktar doğrulamasının yerine geçmez.

`EArchieveXMLInfo`, fatura tamamlama aşamasında işlenen özel girdidir. `CompanyCode`, `OfficeCode`, `StoreCode`, `PosTerminalID` gönderilmezse fatura bağlamından alınır. `EmailAddress`, `GSMNo`, `SendStatus`, `InvoiceURL`, `XmlData` alanları bu özel nesnededir. Bu bloğun genel entity alan tablosunda görünmemesi, işlenmediğini veya isteğe bağlı olduğunu kanıtlamaz.

Sipariş satırında `OrderLineExtension` içindeki `OrderStatusCode` ve `DeliveryAssignDate` işlenir; kayıtlı satırın kimliği kullanılır ve teslimat ataması işaretlenir. Toplu güncelleme için ayrı `OrderService/ChangeOrderLineExtension` eylemi kullanılabilir; kök model 6 ve her satırın mevcut `LineID` değeri gerekir.

`LDiscountVI` tutarları `AmountVI`, `LDiscount` tutarları `Amount` üzerinden indirim oranına çevrilir. Ardışık tutarlar ilgili tutar bazından düşülür. Vergi dahil/hariç değerleri birbirine karıştırılmamalıdır.

## Mevcut model kökleri

230. modelin somut kökü `MicroExportRetailInvoiceOrderBase` olarak seçilir. Önceki alan tablosunu yalnız kök adını değiştirerek bu sürümün eksiksiz sözleşmesi kabul etmeyin. 233. model de sipariş varsayılanlarını uygulayan yola dahil edilmiştir.

## Yeni özel eylemler

Yeni servis eylemleri ayrı HTTP işlemleridir; yalnız yeni bir ModelType gibi genel Post gövdesine eklenmez. HTTP fiili doğrulanmayan veya iç DTO'su eksik çözülen işlemlerde çalıştırılabilir tam istek şablonu verilmemelidir. `EShipmentView` için `ReturnAsPdf:false` sonucu HTML'in Base64 gösterimidir; XML diye yorumlanmaz.

## Kapsam

Bu notlar seçilmiş controller ve özel işlem yollarının statik sözleşmesini kapsar. Aynı model kodlarının korunması bütün ERP alanlarının, varsayılanların ve iş kurallarının eşdeğerliğini kanıtlamaz. Mevcut modeller için tüm ERP tiplerini kapsayan eksiksiz alan farkı bu incelemede doğrulanmamıştır.

## Yeni servis eylemlerinin girdi ve yanıtları

Aşağıdaki eylemler model kodu listesinden ayrı HTTP işlemleridir. Veri oluşturan veya güncelleyen eylemler, geçerli oturum ve işlem izinleriyle kullanılmalıdır.

### IntegratorService/SetEasyLocations

`POST {{baseUrl}}/IntegratorService/SetEasyLocations/{{token}}`

**Girdi:** JsonModelBinder; ReferanceStoreCode, StoreCode, StoreUserName, Password, UserGroupCode, OfficeCode ve dolu StoreRoles:[{RoleCode}] kontrol edilir. İsteğe bağlı açıklamalar ve POSUICode görülür.

**Yanıt:** Giriş model nesnesi geri döner; iş kayıtları oluşturur.

ReferanceStoreCode yazımı kaynakta bu şekildedir. ModelType zorunluluğu bu özel eylemden çıkarılamaz.

### IntegratorService/CopyStoreDefaults

`POST {{baseUrl}}/IntegratorService/CopyStoreDefaults/{{token}}`

**Girdi:** JsonModelBinder; ReferanceStoreCode, dolu StoreList:[{StoreCode}], dolu PosUIList:[{PosUICode}]. Parameters,Folders,StoreForeignCurrency,StoreTransferStore,StoreDistributionWarehouse,SupportWarehouse,StoreDeliveryWarehouse,NewCustomerParameters,StoreProductInformationDefault,OfficeCreditCardTypes,CopyPosUI,RetailCustomerConditionalRequiredFields,StoreTotalDiscountAuthority,DigitalMarketingService,ShowPartnerStores boolean seçenekleri. ReferancePosUICode metin.

**Yanıt:** Giriş model nesnesi geri döner; seçilen mağaza/POS varsayılanlarını değiştirir.

StoreList ve PosUIList kaynakta seçenek bayraklarından bağımsız doluluk kontrolü alır.

### OrderService/EExportRToInvoice

`POST {{baseUrl}}/OrderService/EExportRToInvoice/{{token}}`

**Girdi:** JsonModelBinder; MicroExportOrderRToInvoice DTO kurucusuna tüm gövde verilir. Bu çalışmada iç DTO alanlarının tam şeması çözülmedi.

**Yanıt:** ModelType230 fatura nesnesi.

Alanları OrderRToInvoice ile aynı varsaymayın.

### OrderService/ChangeOrderLineExtension

`POST {{baseUrl}}/OrderService/ChangeOrderLineExtension/{{token}}`

**Girdi:** JsonModelBinder; ModelType6, doğrulanmış mevcut sipariş anahtarı, Lines:[{LineID,OrderLineExtension:{OrderStatusCode,DeliveryAssignDate}}].

**Yanıt:** Güncellenmiş RetailSale nesnesi, ModelType6.

LineID gerçek satır kimliğidir. Eşleşmeyen satır atlanır; IsDeliveryAssigned true olarak atanır.

### GiftCardService/CreateGiftCards

`POST {{baseUrl}}/GiftCardService/CreateGiftCards/{{token}}`

**Girdi:** JsonModelBinder; SerialNumbers:[{SerialNumber}] ve model68 için gereken diğer kart alanları. En az bir SerialNumber alanı aranır.

**Yanıt:** Giriş gövdesi geri döner.

Her seri için ModelType68 ile ayrı Post çağrısı vardır; batch atomikliği gösterilmedi.

### ShipmentService/EShipmentView

`POST {{baseUrl}}/ShipmentService/EShipmentView/{{token}}`

**Girdi:** JsonModelBinder; HeaderID GUID, ReturnAsPdf boolean (yoksa false).

**Yanıt:** HeaderID ve PrintResult Base64; true için PDF, false için HTML içeriği.

XML döndürdüğünü yazmayın; kaynak false dalında HTML base64 yapıyor.

### EmployeeService/GetEmployeeLeaveDays

`GET {{baseUrl}}/EmployeeService/GetEmployeeLeaveDays/{{token}}`

**Girdi:** ParameterModelBinder; EmployeeCode, StartDate, EndDate; opsiyonel EmployeeLeaveID. GET query/binder biçimi kullanılır; JSON body sanılmamalı.

**Yanıt:** İzin günleri dizisi: EmployeeLeaveID,LeaveDate,Description,LeaveTypeCode,IsPlanned,IsUsed,MissingWorkReasonCode,EmployeeLeaveRequestID,EmployeeLeaveRequestHeaderID.

Tarih sınırlarının varsayılan kabulü ayrıca doğrulanmalı; kod DateTime.MinValue ile dal seçiyor.

### MobileStoreService/ValidatePaymentDevice

`HTTP fiili ayrıca doğrulanmalı {{baseUrl}}/MobileStoreService/ValidatePaymentDevice/{{token}}`

**Girdi:** JsonModelBinder; ValidatePaymentDeviceParameters DTO. Alan listesi bu çalışmada çıkarılmadı.

**Yanıt:** IsValid ve Message içeren endpoint cevabı.

Yöntemde açık HttpGet/HttpPost niteliği yok. DTO ve HTTP fiili doğrulanmadan çalıştırılabilir istek şablonu oluşturulmaz.

### E-irsaliye görünümü örneği

`POST {{baseUrl}}/ShipmentService/EShipmentView/{{token}}`

```json
{
  "HeaderID": "{{ShipmentHeaderID}}",
  "ReturnAsPdf": true
}
```

Yanıttaki `PrintResult` Base64 içeriği `ReturnAsPdf: true` için PDF, false için HTML olarak değerlendirilir. `HeaderID` mevcut sevkiyat belgesinin kimliğidir. Base64 içeriğin türü yalnız metin görünümüne bakılarak tahmin edilmez.

### Sipariş satırı ek bilgisi örneği

`POST {{baseUrl}}/OrderService/ChangeOrderLineExtension/{{token}}`

```json
{
  "ModelType": 6,
  "OrderNumber": "{{OrderNumber}}",
  "Lines": [
    {
      "LineID": "{{OrderLineID}}",
      "OrderLineExtension": {
        "OrderStatusCode": "{{OrderStatusCode}}",
        "DeliveryAssignDate": "2026-01-01T00:00:00"
      }
    }
  ]
}
```

Siparişin yükleme anahtarı hedef sözleşmede doğrulanmalıdır. `LineID` mevcut sipariş satırını seçer; eşleşmeyen satırların atlanması, istekteki bütün satırların güncellendiği anlamına gelmez. Alan türleri ve kabul edilen durum kodları uygulama tanımlarına göre tamamlanır.

## Sözleşme dosyaları ve kapsam

[Hotfix sözleşme eki](../data/hotfix-contracts.json), yeni model kimliklerini, seçilmiş alan bildirimlerini ve yeni servis eylemlerini taşır. Temel sözleşme korunur; yeniden üretimde ek bu sözleşmeye uygulanır. Eski Postman dosya adresi mevcut bağlantılar için korunur; güncel koleksiyon 242 model içerir.

Statik metadata ve yöntem akışları, başarılı canlı kayıt veya bütün alanların yeni sürümde aynı davranışı gösterdiği garantisi değildir. Mobil ödeme cihazı girdisinin tam DTO şeması, mikro ihracat dönüştürme DTO'sunun tüm alanları ve mevcut bütün ERP tiplerinin alan farkları tam olarak kapsanmamıştır. Bu alanlar için eksiksiz istek uydurulmaz.
