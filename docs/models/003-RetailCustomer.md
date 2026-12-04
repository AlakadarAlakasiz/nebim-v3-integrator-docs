[Model dizinine dön](../MODELS.md) · [HTTP ve hatalar](../HTTP-AND-ERRORS.md)

<a id="model-3"></a>

## 3 — RetailCustomer / Perakende müşteri

Perakende müşteri için Cari hesaplar grubundaki model. Somut factory tipi NebimV3.CurrentAccounts.RetailCustomer. Referans kodları, yetki/lisans ve iş kuralları kuruluma bağlıdır.

Somut kök: `NebimV3.CurrentAccounts.RetailCustomer`. Grup: Cari hesaplar. Örnek kanıtı: `metadata-template`.

Kısıtlı controller kabul envanteri: `NebimV3.Integrator.RetailCustomerController`. Kabul listesi, tüm action/CRUD işlemlerinin başarı garantisi değildir.

### Örnek request

`POST {{baseUrl}}/IntegratorService/Post/{{token}}`

Alanların birlikte kullanımını gösteren istek şablonudur; asgari zorunlu alan listesi veya canlı başarı kaydı değildir. Yer tutucular ve kurulumdaki iş kuralları tamamlanmalıdır.

```json
{
  "ModelType": 3,
  "CurrAccCode": "{{CurrAccCode}}",
  "FirstName": "{{FirstName}}",
  "LastName": "{{LastName}}",
  "IsIndividualAcc": true,
  "OfficeCode": "{{OfficeCode}}",
  "DataLanguageCode": "TR",
  "AccountOpeningDate": "2026-12-04T00:00:00",
  "PostalAddresses": [
    {
      "AddressTypeCode": "{{AddressTypeCode}}",
      "Address": "{{Address}}",
      "CountryCode": "{{CountryCode}}",
      "StateCode": "{{StateCode}}",
      "CityCode": "{{CityCode}}",
      "DistrictCode": "{{DistrictCode}}"
    }
  ],
  "Communications": [
    {
      "CommunicationTypeCode": "{{CommunicationTypeCode}}",
      "CommAddress": "{{CommAddress}}",
      "CanSendAdvert": false
    }
  ]
}
```

### Kullanım açıklamaları ve senaryolar

Bu bölüm 25.4.1.0 sözleşmesi temelinde hazırlanmıştır. İstekler canlı serviste çalıştırılmamıştır; alanların bulunması her iş akışında zorunlu oldukları veya her kurulumda aynı varsayılanla işlendiği anlamına gelmez.

#### Müşteri oluşturma, adres ve iletişim

`CurrAccCode` gerçek iş anahtarıdır. Otomatik müşteri kodu üretimi kurulumda doğrulanmadan boş kod göndermeyin. `PostalAddresses` birden fazla adres türünü, `Communications` birden fazla iletişim kanalını taşır. `CommunicationTypeCode` ve `AddressTypeCode` string tanım kodlarıdır; telefon ve e-posta kodlarını kurulumdan alın. Telefon, kimlik numarası ve barkod gibi değerler sayı yerine string tutulmalıdır. `CanSendAdvert` iletişim izni bilgisidir; izin verilmeden true yapılmamalıdır.

#### Mevcut müşteriye adres ekleme

Müşteriyi `CurrAccCode` ile hedefleyip adres koleksiyonunu gönderin. Mevcut adresi güncellerken mevcut `PostalAddressID` korunmalıdır. Koleksiyonda gönderilmeyen adresler otomatik silinmiş sayılmaz. Yeni adresin kimlik/varsayılan ataması kurulumun kayıt kurallarına bağlıdır.

```json
{
  "ModelType": 3,
  "CurrAccCode": "{{CurrAccCode}}",
  "PostalAddresses": [
    {
      "AddressTypeCode": "{{AddressTypeCode}}",
      "Address": "{{Address}}",
      "CountryCode": "{{CountryCode}}",
      "StateCode": "{{StateCode}}",
      "CityCode": "{{CityCode}}",
      "DistrictCode": "{{DistrictCode}}"
    }
  ]
}
```

#### Müşteri özellikleri

`Attributes` müşteri özelliği bağlantılarını taşır. Satırda `AttributeTypeCode` ile özellik türü ve `AttributeCode` ile tanım kodu kullanımı vardır. Koleksiyonun somut satır şeması genel katalogda çözülemediği için hedef sürümde ayrıca doğrulanmalıdır; herhangi bir tür numarasının marka, cinsiyet veya segment anlamına geldiği varsayılmaz.

```json
{
  "ModelType": 3,
  "CurrAccCode": "{{CurrAccCode}}",
  "Attributes": [
    {
      "AttributeTypeCode": 1,
      "AttributeCode": "{{AttributeCode}}"
    }
  ]
}
```

#### Kişisel bilgiler ve müşteri kartları

`CurrAccPersonalInfo` nesnesinde doğum tarihi, doğum yeri, `GenderCode` ve `IsMarried` alanlarının kullanımı bulunur. Kök sözleşme bu nesneyi genel bir element olarak sunar; somut `CurrAccPersonalInfo` tipindeki alanların bu kökteki çalışma zamanı eşlemesi ayrıca doğrulanmalıdır. Tarihler ISO biçimindedir. `CustomerPresentCards` içinde `PresentCardTypeCode`, `CardNumber`, `ActivationStatusCode` ve `LastValidDate` ile kart bilgisi verilebilir. Aktivasyon durum kodlarının anlamı hedef tanımlardan alınır; kart eklemek tek başına kullanılabilir bakiye veya aktif kart garantisi değildir.

#### Kişisel veri onayları

`CurrAccPersonalDataConfirmations` içinde form türü, durum, tarih ve iletişim izinleri tutulur. Form ve durum kodları kurulumdan alınmalıdır. Bu alanları yalnız mevcut ve doğrulanmış onaya göre doldurun; müşteri kaydının oluşturulması onay verilmesi anlamına gelmez. Parça müşteri gövdesinin köküne eklenir.

```json
{
  "CurrAccPersonalDataConfirmations": [
    {
      "ConfirmationDate": "2026-12-04T10:00:00",
      "ConfirmationFormTypeCode": "{{ConfirmationFormTypeCode}}",
      "FormNumber": "{{FormNumber}}",
      "ConfirmationFormStatusCode": "{{ConfirmationFormStatusCode}}",
      "CanShareWithThirdParty": false,
      "CanShareWithForeignCountries": false,
      "CallPermission": false,
      "SmsPermission": false,
      "EmailPermission": false,
      "AddressPermission": false
    }
  ]
}
```

#### E-fatura mükellefiyeti ve yanıt kimlikleri

`IsSubjectToEInvoice` mükellefiyet bilgisidir; adres, vergi/kimlik ve e-belge kuralları ayrıca sağlanmalıdır. True göndermek e-fatura oluşturma veya gönderme işlemi değildir. Yanıttaki `PostalAddressID` ve `CommunicationID` gibi kimlikleri daha sonraki güncellemeler için saklayın. Eski yanıt tarihleri `/Date(...)/` biçiminde gelebilir; bir yanıtı bütün alanlarıyla yeni müşteri isteğine kopyalamayın.

### Örnek response

Metadata’dan türetilmiş temsili yanıt; canlı yakalama değildir. POST canlı nesne ile GetModel yeniden yüklenen nesne farklı olabilir.

```json
{
  "ModelType": 3,
  "CurrAccCode": "{{CurrAccCode}}",
  "CurrAccTypeCode": 0,
  "FirstName": "ÖRNEK FirstName",
  "LastName": "ÖRNEK LastName",
  "OfficeCode": "{{OfficeCode}}",
  "CurrencyCode": "TRY",
  "PostalAddresses": [
    {
      "PostalAddressID": "{{exampleGuid}}",
      "AddressTypeCode": "{{AddressTypeCode}}",
      "CountryCode": "{{CountryCode}}",
      "StateCode": "{{StateCode}}",
      "CityCode": "{{CityCode}}",
      "DistrictCode": "{{DistrictCode}}",
      "Address": "{{Address}}"
    }
  ],
  "Communications": [
    {
      "CommunicationID": "{{exampleGuid}}",
      "CommAddress": "{{CommAddress}}",
      "CommunicationTypeCode": "{{CommunicationTypeCode}}",
      "ContactID": "{{exampleGuid}}",
      "FormNumber": "{{FormNumber}}",
      "SubCurrAccID": "{{exampleGuid}}"
    }
  ]
}
```

### Okuma / silme / şablon

Yazılabilir metadata anahtarları; iş kuralı/varlık doğrulaması ayrıca gerekir.

`POST {{baseUrl}}/IntegratorService/GetModel/{{token}}`

```json
{
  "ModelType": 3,
  "CurrAccCode": "{{CurrAccCode}}"
}
```

Delete aynı iş anahtarıyla /IntegratorService/Delete/{token} üzerinden modelin kaynak silme kurallarını uygular. Lisans/yetki, kilitli/korunan kayıtlar ve FK davranışı ayrıca geçerlidir; generic cascade varsayılmaz.

`GET {{baseUrl}}/IntegratorService/NewModel?modelType=3` → `{"ModelType":3}`.

### Modelde hata değerlendirmesi

Giriş/oturum, model ve alan türü, kayıt bulunamaması, referans/iş doğrulaması ve lisans/yetki koşulları ortak [Hatalar](../HTTP-AND-ERRORS.md#hatalar) bölümünde açıklanır. Bunlar bu modelde canlı denenmiş bütün hata metinleri değildir. Yanıttaki `ModelType: 0`, isteğin model kodunu 0 yapmanız gerektiğini göstermez. Timeout/kuyruk belirsizliğinde önce ilk işlemi sorgulayın; otomatik tekrar yazmayın.

### Giriş / çıkış alanları

true: sözleşmede var; false: yok; diğer: koşullu. Anahtar metadata bilgisidir; salt okunur scalar ile getter-only koleksiyon ayrıdır. Uzunluk bilinmiyorsa sınırsızlık, alan listesi zorunluluk/varsayılan iddiası değildir.

| Alan | CLR / JSON türü | Giriş | Çıkış | Anahtar | En fazla karakter | Not |
|---|---|---|---|---|---:|---|
| AllCommunications | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccCommunication>` | true | false | — | — | Dizi; somut satır [tip](../TYPES.md#t-c757efaab26b) |
| AllContacts | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccContact>` | true | false | — | — | Dizi; somut satır [tip](../TYPES.md#t-1f53ee6347f3) |
| AllPostalAddresses | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccPostalAddress>` | true | false | — | — | Dizi; somut satır [tip](../TYPES.md#t-f1a249f03cbd) |
| Attributes | `NebimV3.v3Entities.v3ElementItemList` | true | true | — | — | Dizi; somut satır çözülemedi |
| Communications | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccCommunication>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-c757efaab26b) |
| CompanyCode | `System.Decimal` | true | false | — | — | Scalar |
| Contacts | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccContact>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-1f53ee6347f3) |
| CurrAccBankAccNoes | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccBankAccNo>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-f4bd66b4f46e) |
| CurrAccCode | `System.String` | true | true | evet | 30 | Scalar |
| CurrAccDefault | `NebimV3.CurrentAccounts.CurrAccDefault` | true | true | — | — | İç nesne [tip](../TYPES.md#t-a2ddb012503c) |
| CurrAccDescription | `System.String` | true | false | — | — | Scalar |
| CurrAccEInvoiceAliases | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccEInvoiceAlias>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-b2ae5ead7b3e) |
| CurrAccEInvoiceOfficialForms | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccEInvoiceOfficialForm>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-7536829e9d15) |
| CurrAccEShipmentAliases | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccEShipmentAlias>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-00a3c22833b4) |
| CurrAccEShipmentOfficialForms | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccEShipmentOfficialForm>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-3dfc8ebd607d) |
| CurrAccExtendedProperties | `NebimV3.CurrentAccounts.CurrAccExtendedProperties` | true | true | — | — | İç nesne [tip](../TYPES.md#t-ef1983922379) |
| CurrAccInformations | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccInformation>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-52d736d8f68f) |
| CurrAccNotes | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccNotes>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-2c6168b5bc2a) |
| CurrAccOnlineBank | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccOnlineBank>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-8e8df4059bfb) |
| CurrAccPersonalDataConfirmationStatus | `NebimV3.CurrentAccounts.CurrAccPersonalDataConfirmationStatus` | true | false | — | — | İç nesne [tip](../TYPES.md#t-b51613fe9868) |
| CurrAccPersonalDataConfirmations | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccPersonalDataConfirmation>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-ce9aca3be14a) |
| CurrAccTypeCode | `System.Byte` | false | true | evet | — | readonly-scalar |
| CurrAccUserWarnings | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccUserWarning>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-56b36829ba91) |
| Descriptions | `NebimV3.CurrentAccounts.CurrAccLanguageDescriptionList` | true | false | — | — | Dizi; somut satır [tip](../TYPES.md#t-f31bc69161d4) |
| DigitalChannelStockConfigurations | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.DigitalChannelStockConfiguration>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-f7409baf5b10) |
| GLAccounts | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccGLAccount>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-34537a3b84a6) |
| IsBlocked | `System.Boolean` | true | true | — | — | Scalar |
| IsIndividualAcc | `System.Boolean` | true | true | — | — | Scalar |
| MarketPlaceCode | `System.String` | true | true | — | — | Scalar |
| OfficeCode | `System.String` | true | true | — | 20 | Scalar |
| PersonalInfo | `NebimV3.CurrentAccounts.CurrAccPersonalInfo` | true | false | — | — | İç nesne [tip](../TYPES.md#t-906217a5b6a1) |
| PostalAddresses | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccPostalAddress>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-f1a249f03cbd) |
| TaxOfficeCode | `System.String` | true | true | — | 10 | Scalar |
| TitleCode | `System.String` | true | true | — | 10 | Scalar |
| UseBankAccOnStore | `System.Boolean` | true | true | — | — | Scalar |
| AccountClosingDate | `System.DateTime` | true | true | — | — | Scalar |
| AccountOpeningDate | `System.DateTime` | true | true | — | — | Scalar |
| AgreementDate | `System.DateTime` | true | true | — | — | Scalar |
| CreditLimit | `System.Decimal` | true | true | — | — | Scalar |
| CurrencyCode | `System.String` | true | true | — | 10 | Scalar |
| CustomerASNNumberIsRequiredForShipments | `System.Boolean` | true | true | — | — | Scalar |
| CustomerDiscountGrCode | `System.String` | true | true | — | 10 | Scalar |
| CustomerPaymentPlanGrCode | `System.String` | true | true | — | 10 | Scalar |
| CustomerPresentCards | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CustomerPresentCard>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-a98975978327) |
| CustomerPresentCardsList | `NebimV3.v3Entities.v3ElementItemList` | true | false | — | — | Dizi; somut satır çözülemedi |
| DataLanguageCode | `System.String` | true | true | — | 10 | Scalar |
| EInvoiceConfirmationRuleCode | `System.String` | true | true | — | — | Scalar |
| EInvoiceConfirmationRuleID | `System.Guid` | true | true | — | — | Scalar |
| EInvoiceStartDate | `System.DateTime` | true | true | — | — | Scalar |
| EShipmentStartDate | `System.DateTime` | true | true | — | — | Scalar |
| IdentityNum | `System.String` | true | true | — | 20 | Scalar |
| IsSendAdvertMail | `System.Nullable<System.Boolean>` | true | true | — | — | Scalar |
| IsSendAdvertSMS | `System.Nullable<System.Boolean>` | true | true | — | — | Scalar |
| IsSubjectToEInvoice | `System.Boolean` | true | true | — | — | Scalar |
| IsSubjectToEShipment | `System.Boolean` | true | true | — | — | Scalar |
| IsVIP | `System.Nullable<System.Boolean>` | true | true | — | — | Scalar |
| Patronym | `System.String` | true | true | — | 60 | Scalar |
| PaymentTerm | `System.Int16` | true | true | — | — | Scalar |
| PromotionGroupCode | `System.String` | true | true | — | 10 | Scalar |
| RetailSalePriceGroupCode | `System.String` | true | true | — | 10 | Scalar |
| Salespersons | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CustomerSalesperson>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-62857ffffdf1) |
| WholesalePriceGroupCode | `System.String` | true | true | — | 10 | Scalar |
| CompanyBrandAttributes | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.AttributeCustomerCompanyBrand>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-2384f35320c6) |
| Conversations | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CustomerConversation>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-23d88416836a) |
| CurrAccPersonalInfo | `NebimV3.v3Entities.v3Element` | true | true | — | — | İç nesne [tip](../TYPES.md#t-e32f51689953) |
| CustomerLoyaltyPrograms | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CustomerLoyaltyProgram>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-c0d18e7d09bb) |
| CustomerVerificationPassword | `NebimV3.CurrentAccounts.CustomerVerificationPassword` | true | true | — | — | İç nesne [tip](../TYPES.md#t-b171da6ed042) |
| DueDateFormulaCode | `System.String` | true | true | — | — | Scalar |
| FirstName | `System.String` | true | true | — | 60 | Scalar |
| IsCurrAccConfirmed | `System.Nullable<System.Boolean>` | true | true | — | — | Scalar |
| IsUserConfirmationRequired | `System.Boolean` | true | true | — | — | Scalar |
| LastName | `System.String` | true | true | — | 60 | Scalar |
| PostalAddressesWithContacts | `NebimV3.v3Entities.v3ElementItemList<NebimV3.CurrentAccounts.CurrAccPostalAddress>` | true | true | — | — | Dizi; somut satır [tip](../TYPES.md#t-f1a249f03cbd) |
| RetailCustomerDescription | `System.String` | true | false | — | 100 | Scalar |
| TaxNumber | `System.String` | true | true | — | 20 | Scalar |
