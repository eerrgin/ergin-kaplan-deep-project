# ERGIN KAPLAN / DEEP PROJECT

**Advanced Software Engineering · Algorithmic Systems · Engineering Laboratory**

Ergin Kaplan tarafından geliştirilen bağımsız, uygulamalı yazılım mühendisliği laboratuvarı. Algoritmaları, veri yapılarını, durum makinelerini ve test edilebilir sistem tasarımını gerçek bir Python kod tabanı üzerinden inceler.

## Merkez çalışma alanları
- [Maze Quest Engine](maze-quest-engine/README.md) — grafik algoritmaları, labirent modelleme, oyun durumu ve modüler motor mimarisi.
- [Systems Lab — Concurrency](systems-lab/README.md) — bounded executor, back-pressure ve eşzamanlılık.
- [Database Lab — Storage & Transactions](database-lab/README.md) — B-Tree, transaction conflict checks, secondary index, page allocator, LRU buffer pool, WAL, recovery, checkpoint, double-write ve entegre page-store.
- [Empirical Validation & Benchmark Lab](validation-lab/README.md) — MycelForge laboratuvar verisi doğrulaması, Tigerk çoklu seed/veri kümesi deneyleri ve VeilCheck FP/FN ölçümleri.
- [Çalıştırma ve doğrulama kanıt raporu](validation-lab/KANIT-VE-DOGRULAMA-RAPORU.md) — CI kayıtları, test adımları, proje sahibi manuel test beyanı, teknik kapsam ve bilimsel sınırlar.

## Merkez çalışma: Maze Quest Engine
Modüler bir ızgara ve labirent simülasyon motoru. Algoritma araştırması, motor tasarımı, doğrulama, test ve performans çalışmaları aynı mühendislik bağlamında birleştirilir.

## Başlangıç
- [Mühendislik portalı](index.html)
- [Validation Lab portalı](validation-lab/index.html)
- [Maze Quest Engine](maze-quest-engine/README.md)
- [Systems Lab — Concurrency](systems-lab/README.md)
- [Database Lab — B-Tree & Transactions](database-lab/README.md)
- [Final mühendislik durumu](docs/FINAL-STATUS.md)
- [Mimari rehber](docs/ARCHITECTURE.md)
- [Mühendislik yol haritası](docs/ROADMAP.md)
- [Test ve kalite](docs/QUALITY-AND-TESTING.md)
- [Güvenlik modeli](docs/SECURITY.md)
- [Performans yöntemi](docs/PERFORMANCE.md)
- [Katkı rehberi](CONTRIBUTING.md)
- [Lisans ve atıf](LICENSE.md)

## Teknik kapsam
| Alan | Konular |
|---|---|
| Algoritmalar | BFS, DFS, A*, Dijkstra, Bellman–Ford, Floyd–Warshall, MST, topolojik sıralama |
| Grafik modelleme | Grid, graph, topology, connectivity, route validation |
| Motor mimarisi | Domain model, engine services, mechanics, event flow, state transitions |
| Doğrulama | Unit tests, invariants, boundary cases, deterministic randomness |
| Kalite | Modularity, regression safety, documentation |
| Performans | Complexity analysis, profiling, reproducible benchmarks |
| Sistem programlama | Bounded concurrency, back-pressure, thread-pool lifecycle, failure-safe capacity |
| Veritabanı iç yapısı | B-Tree, optimistic transactions, persistent secondary-index snapshots, page allocator, LRU buffer pool, WAL, redo recovery, checkpoint, double-write repair, query planning |

## Çalıştırma
Python 3.10+ önerilir. Motor dizinine geçip çalıştırın:
    python -m unittest discover -s tests -v

## Tasarım ilkeleri
1. Önce doğruluk; invariantlar ve sınır koşulları açıklanmadan optimizasyon yapılmaz.
2. Açık sözleşmeler; girdiler, çıktılar ve hata davranışları belgelenir.
3. Tekrarlanabilirlik; rastgelelik mümkün olduğunda seed ile kontrol edilir.
4. Test edilebilirlik; iş mantığı arayüzden ayrılır.
5. Kanıt disiplini; ölçülmeyen performans iddiası yapılmaz.
6. Lisans disiplini; üçüncü taraf kod ve materyaller kendi lisanslarıyla kalır.

## Proje sahibi
**Ergin Kaplan** · [Kişisel site](https://eerrgin.github.io/ergin-kaplan/) · [GitHub](https://github.com/eerrgin)

## Lisans
Özgün üst seviye dokümantasyonun koşulları [LICENSE.md](LICENSE.md) dosyasındadır. Motor alt projesinin kendi LICENSE dosyası ayrıca geçerlidir. Alt dizin lisansı tüm depoya otomatik yayılmaz.
