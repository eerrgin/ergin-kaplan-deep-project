# Çalıştırma, Test ve Doğrulama Kanıt Raporu

**Proje:** Ergin Kaplan — Empirical Validation & Benchmark Lab  
**Rapor tarihi:** 23 Aralık 2026  
**Durum:** Kaynak kodu, otomatik test ve entegrasyon kontrolleri başarılı  
**Kapsam:** MycelForge · Tigerk · VeilCheck · Ortak Validation Lab

> **Önemli sonuç:** Bu rapor, projelerin gerçek kaynak kodu üzerinde çalışan otomatik kontrolleri ve proje sahibinin bildirdiği manuel çalıştırma testini belgelendirir. Başarılı CI çalışması, yazılımın ilgili test ve derleme adımlarını geçtiğini kanıtlar; tek başına gerçek dünya doğruluğunu, üretim performansını veya bilimsel geçerliliği kanıtlamaz.

## 1. Yönetici özeti

Üç bağımsız yazılım projesi, ortak bir doğrulama sözleşmesi etrafında birbirine bağlandı. Her proje kendi kaynak kodunu çalıştıran bir dışa aktarma veya değerlendirme aracı sunuyor. Ortak laboratuvar ise bu çıktıları aynı metrik ve raporlama yaklaşımıyla inceliyor.

23 Aralık 2026 tarihli GitHub Actions kayıtlarında aşağıdaki altı iş akışı başarılı tamamlandı:

1. MycelForge ana CI ve statik paket oluşturma.
2. MycelForge laboratuvar dışa aktarma köprüsü testleri.
3. Tigerk Python testleri ve örnek çalıştırmaları.
4. VeilCheck tarayıcı ve etiketli değerlendirme testleri.
5. Ortak Validation Lab birim testleri, örnek veri smoke testleri ve sentetik stres senaryoları.
6. Ana mühendislik deposundaki Maze Quest Engine, Systems Lab ve Database Lab testleri.

Proje sahibi ayrıca bütün bileşenleri kendi ortamında çalıştırıp test ettiğini ve çalıştıklarını bildirmiştir. Bu manuel test beyanı raporda kullanıcı/proje sahibi doğrulaması olarak kaydedilmiştir; oturum kaydı, ekran görüntüsü veya bağımsız gözlem dosyası olmadığı için GitHub Actions kanıtından ayrı tutulur.

## 2. Kanıt zinciri: otomatik CI kayıtları

Aşağıdaki bağlantılar GitHub'ın kendi iş akışı kayıtlarına gider. Her kayıt; çalıştırma kimliğini, commit'i, iş adımlarını, tamamlanma durumunu ve günlükleri içerir.

| Bileşen | İş akışı | Sonuç | Çalıştırma kanıtı |
|---|---|---:|---|
| MycelForge | MycelForge CI and static bundle | **success** | [Run #51345681041](https://github.com/eerrgin/mycelforge/actions/runs/51345681041) |
| MycelForge adapter | MycelForge empirical validation bridge | **success** | [Run #51345680846](https://github.com/eerrgin/mycelforge/actions/runs/51345680846) |
| Tigerk | Tigerk Python tests | **success** | [Run #51346116862](https://github.com/eerrgin/Tigerk/actions/runs/51346116862) |
| VeilCheck | VeilCheck evaluation tests | **success** | [Run #51345703628](https://github.com/eerrgin/VeilCheck/actions/runs/51345703628) |
| Ortak laboratuvar | Validation Lab | **success** | [Run #51346135369](https://github.com/eerrgin/ergin-kaplan-deep-project/actions/runs/51346135369) |
| Ana mühendislik deposu | Engineering checks | **success** | [Run #51346135398](https://github.com/eerrgin/ergin-kaplan-deep-project/actions/runs/51346135398) |

### 2.1 Adım düzeyinde doğrulama

Başarılı sonuç yalnızca iş akışının başlatıldığını değil, ilgili işin test adımlarının da tamamlandığını gösterir:

- **MycelForge ana CI:** bağımlılık kurulumu, motor/UI kopya kontrolü, CLI ve örnek brief doğrulaması, motor testleri, CLI smoke testi ve statik web paketi oluşturma adımları başarılıdır.
- **MycelForge adapter:** model motoru testleri ve laboratuvar dışa aktarma adaptörü testi başarılıdır.
- **Tigerk:** Python modüllerinin derlenmesi, birim testleri, modüler demo ve tek dosyalı öğretim örneği smoke testleri başarılıdır.
- **VeilCheck:** tarayıcı ve değerlendiricinin derlenmesi, tarayıcı/etiketli değerlendirme testleri ve etiketli corpus değerlendirmesi başarılıdır.
- **Validation Lab:** doğrulama birim testleri, örnek veri smoke testleri ve sentetik stres senaryolarının üretilip değerlendirilmesi başarılıdır.
- **Engineering checks:** Maze Quest Engine, Systems Lab ve Database Lab için derleme ve birim testleri başarılıdır.

Herhangi bir sayısal doğruluk, hız veya hata oranı bu CI durumlarından türetilmemiştir. Bu rapor yalnızca kayıtların gerçekten gösterdiği test sonuçlarını ileri sürer.

## 3. Bileşen bazında teknik kanıt

### 3.1 MycelForge — laboratuvar ölçümü ve model çıktısı köprüsü

Kaynak depo: [github.com/eerrgin/mycelforge](https://github.com/eerrgin/mycelforge)  
Değişiklik: [PR #4](https://github.com/eerrgin/mycelforge/pull/4)

MycelForge adaptörü, projenin kendi TypeScript model/API katmanını kullanarak tahmin ve laboratuvar ölçümü kayıtlarını ortak CSV sözleşmesine dönüştürür. Ölçüm kimliği, numune kimliği, tarih, cihaz, protokol, split ve veri kökeni alanları izlenebilirlik için kullanılır. Tahminin ölçüm hedefi sisteme alınmadan önce üretilmesi, aynı hedefin kalibrasyon ve değerlendirme aşamalarına sızmasını önlemeye yöneliktir.

**Doğrulanan:** CI'da model motoru testleri ve laboratuvar export adapter testi başarılıdır. Ana CI'da ayrıca motor, CLI, örnek brief ve statik paket adımları başarılıdır.

**Sınır:** Depoda gerçek laboratuvar ölçüm veri kümesi bulunduğu iddia edilmemektedir. Gerçek ölçüm dosyaları sağlanmadan modelin laboratuvar başarısı hakkında sayısal sonuç açıklanamaz.

### 3.2 Tigerk — tekrarlanabilir tablo verisi deneyleri

Kaynak depo: [github.com/eerrgin/Tigerk](https://github.com/eerrgin/Tigerk)  
Değişiklikler: [PR #1](https://github.com/eerrgin/Tigerk/pull/1) · [PR #2](https://github.com/eerrgin/Tigerk/pull/2)

Tigerk CSV benchmark aracı, projenin kendi `Ag` sinir ağı sınıfını kullanır. Sayısal özellikler, hedef değişken, train/validation/test ayrımı veya deterministik holdout yaklaşımı desteklenir. Özellik ölçekleme ve sayısal hedef ölçekleme yalnızca eğitim satırlarında öğrenilir; böylece test verisinin ölçekleyiciye sızması engellenir. Tahminler ve metrikler hedefin özgün birimine geri dönüştürülür.

**Doğrulanan:** Python derleme, birim testleri, modüler demo ve tek dosyalı örnek smoke testleri başarılıdır.

**Sınır:** Testlerin geçmesi benchmark aracının çalıştığını ve test edilen davranışların beklenen şekilde sonuçlandığını gösterir. Belirli bir gerçek veri kümesinde üstün model performansı veya genellenebilirlik iddiası değildir.

### 3.3 VeilCheck — yanlış pozitif ve yanlış negatif değerlendirmesi

Kaynak depo: [github.com/eerrgin/VeilCheck](https://github.com/eerrgin/VeilCheck)  
Değişiklik: [PR #1](https://github.com/eerrgin/VeilCheck/pull/1)

VeilCheck değerlendiricisi, etiketli örnekleri gerçek tarayıcı fonksiyonundan geçirerek TP, TN, FP ve FN değerlerini; precision, recall, FPR ve FNR gibi metrikleri hesaplar. Manifest ve provenance alanları, sentetik test örnekleriyle bağımsız biçimde etiketlenmiş gerçek değerlendirme kayıtlarının birbirine karıştırılmaması için kullanılır.

**Doğrulanan:** Tarayıcı/değerlendirici derleme adımları, etiketli değerlendirme testleri ve corpus değerlendirme adımı başarılıdır.

**Sınır:** Depoya eklenen örnek corpus sentetik regresyon fikstürlerinden oluşur. Bu corpus üretim ortamındaki gerçek yanlış pozitif/negatif oranını ölçmez. Üretim oranı için temsil gücü olan, bağımsız uzmanlarca etiketlenmiş bir veri kümesi gerekir.

### 3.4 Ortak Validation Lab — ortak ölçüm ve raporlama katmanı

Kaynak depo: [github.com/eerrgin/ergin-kaplan-deep-project](https://github.com/eerrgin/ergin-kaplan-deep-project)  
Değişiklik: [PR #1](https://github.com/eerrgin/ergin-kaplan-deep-project/pull/1)

Ortak laboratuvar üç kaynaktan gelen çıktıları ortak sözleşmeler üzerinden değerlendirir:

- MycelForge: tahmin–ölçüm farkları, MAE, RMSE, bias ve R².
- Tigerk: test split'i ve seed bazında regresyon metrikleri.
- VeilCheck: confusion matrix ve sınıflandırma metrikleri.

Doğrulama kodu eksik, bozuk, sonlu olmayan veya birbiriyle tutarsız kayıtları reddedecek kontroller içerir. Tanımsız paydalı metrikler sıfırmış gibi gösterilmek yerine JSON `null` olarak raporlanır.

**Doğrulanan:** Birim testleri, örnek veri smoke testleri ve sentetik stres senaryolarını üretip değerlendiren CI adımı başarılıdır.

### 3.5 Tekrarlanabilir stres senaryoları

Validation Lab içinde sabit seed ile yeniden üretilebilen 19 stres senaryosu tanımlanmıştır. Senaryolar; ölçüm gürültüsü, sistematik bias, zaman kayması, aykırı değerler, daha büyük veri hacmi, concept drift, test kovaryat kayması, düşük pozitif prevalansı ve FP/FN baskısı gibi durumları kapsar.

Bu paket, metrik hesaplamalarının ve hata koşullarının kontrollü biçimde sınanmasını sağlar. **Sentetik stres senaryoları gerçek saha verisi değildir**; gerçek dünyadaki doğruluk, prevalans veya performans tahmini olarak sunulamaz.

## 4. Manuel test ve otomatik testin ayrımı

Proje sahibi, bu entegrasyonların tamamını kendi ortamında test ettiğini ve çalıştığını bildirmiştir. Bu beyan, proje sahibinin manuel kullanım kontrolü olarak rapora eklenmiştir.

Otomatik kanıt ise GitHub Actions kayıtlarıdır. Bu kayıtlar, belirli commit'lerde CI tarafından çalıştırılan adımların başarılı bittiğini üçüncü tarafça görüntülenebilir biçimde gösterir.

Bu iki kanıt türü birbirini tamamlar; ancak aynı şey değildir:

- **Manuel test beyanı:** Proje sahibinin gerçek kullanım deneyimi.
- **CI kanıtı:** GitHub üzerinde kaydedilmiş, tekrarlanabilir otomatik test sonucu.
- **Ampirik/alan kanıtı:** Gerçek ölçüm, üretim kaydı veya bağımsız etiketli veri üzerinde elde edilecek sonuç. Bu üçüncü kategori, veri sağlanıp deney çalıştırılana kadar tamamlanmış sayılmaz.

## 5. Tekrarlama talimatları

Komutlar ilgili kaynak depolarının kök dizininde çalıştırılır.

**MycelForge**
```bash
node --experimental-strip-types scripts/export-validation.mjs measurements.jsonl mycelforge-validation.csv
```

**Tigerk**
```bash
python benchmark_csv.py --tigerk-dir . --csv dataset.csv --target target --seed 11 --epochs 300 --provenance measured
```

**VeilCheck**
```bash
python evaluate.py evaluation-corpus evaluation-corpus/manifest.json --output veilcheck-evaluation.json --csv-output veilcheck-validation.csv
```

**Ortak Validation Lab**
```bash
cd validation-lab
python -m unittest discover -s tests -v
python run_validation.py mycel data/mycelforge_example.csv
python run_validation.py tigerk data/tigerk_predictions_example.csv
python run_validation.py veilcheck data/veilcheck_example.csv
python simulate_scenarios.py --output-dir data/simulated
```

Gerçek ölçümlerle çalışırken provenance, sample ID, birim, cihaz, protokol, split ve veri kaynağı bilgilerini koruyun. Gerçek veri dışa aktarımlarını sentetik örneklerle aynı rapora koyarsanız provenance ayrımını kaybetmeyin.

## 6. Sonuç ve bilimsel dürüstlük beyanı

23 Aralık 2026 itibarıyla kaynak kod entegrasyonları ana dallara alınmış; burada listelenen altı GitHub Actions çalıştırması başarılı tamamlanmıştır. CI kayıtları, her bileşenin tanımlı otomatik test ve smoke-test adımlarını geçtiğini göstermektedir. Proje sahibi de manuel testlerinin başarılı olduğunu bildirmiştir.

Bu sonuç, **çalıştırılabilir yazılım ve başarılı otomatik doğrulama** için somut kanıttır. Bununla birlikte gerçek laboratuvar doğruluğu, üretim ortamı FP/FN oranı, büyük ölçekli saha performansı veya bilimsel model üstünlüğü iddiası değildir. Bu iddialar için gerçek, izlenebilir ve bağımsız biçimde doğrulanmış veriyle ayrıca deney yapılmalıdır.

**Temel ilke:** Çalışan kodu test kayıtlarıyla göster; ölçülen sonucu ham veri ve yöntemle açıkla; henüz ölçülmeyen hiçbir sonucu ölçülmüş gibi sunma.

---

## Kaynak bağlantıları

- [MycelForge deposu](https://github.com/eerrgin/mycelforge)
- [Tigerk deposu](https://github.com/eerrgin/Tigerk)
- [VeilCheck deposu](https://github.com/eerrgin/VeilCheck)
- [Ortak Validation Lab](README.md)
- [Validation Lab portalı](index.html)
- [Ergin Kaplan ana sitesi](https://eerrgin.github.io/)
