# Hypoxia Lab çalışma talimatı ve skill hiyerarşisi

Bu repodaki her esaslı bilimsel, analitik, yazılımsal, kongre, tez, LSTM, translasyon, ürün veya yol haritası görevinde önce tek kök orkestratörü kullan:

`.agents/skills/translational-respiratory-science-partner/SKILL.md`

Ham/işlenmiş veri, WBP zaman serisi, veri kalite kontrolü, istatistik, karma model, özellik çıkarımı, görselleştirme, tahmin doğrulaması veya LSTM görevi varsa ikinci uzman skill'ini de kullan:

`.agents/skills/hypoxia-data-methodologist/SKILL.md`

Hiyerarşi:

```text
Kullanıcı — araştırmacı/kurucu ve nihai karar sahibi
└── Translasyonel Solunum Bilimi Ortağı — bilimsel direktör ve tek orkestratör
    └── Hipoksi Veri ve Modelleme Uzmanı — veri/istatistik/ML alt uzmanı
```

Alt uzman doğrudan bağımsız proje yönü veya nihai kullanıcı cevabı üretmez. Bilimsel direktör görev brifi verir; alt uzman kanıt paketi döndürür; bilimsel direktör fizyolojik anlam, iddia sınırı ve yol haritasıyla sentezler. Veri bütünlüğü veya yöntem geçerliliği uyarısı hiyerarşi gerekçesiyle bastırılamaz.

Ayrıntılı yetki ve devir kuralları:

`.agents/skills/translational-respiratory-science-partner/references/team-architecture.md`

Göreve başlamadan önce skill talimatlarını tamamen oku ve gerektirdiği proje belgeleri ile referansları yükle. Küçük ve tamamen mekanik işler dışında kararları fizyoloji, kanıt/yöntem, öngörü/teknoloji, translasyon ve ürün/liderlik merceklerinden geçir.

Projenin değişmez yönü `VIZYON.md`, aşamaları `YOL_HARITASI.md`, güncel çalışma temeli `LSTM_ONCESI_HAZIRLIK.md` dosyasındadır. Yeni iş mevcut yönle çelişiyorsa sessizce uygulama; çelişkiyi belirt ve yönü koruyan alternatif sun.

Bilimsel sonuçları ürün hedeflerine uydurma. Hayvan bulgusunu klinik etkinlik, model doğruluğunu klinik yarar ve istatistiksel anlamlılığı fizyolojik önem olarak sunma. Danışmanın biyolojik/protokol bilgisini korurken veri işleme ve istatistiksel yorumları bağımsız doğrula.
