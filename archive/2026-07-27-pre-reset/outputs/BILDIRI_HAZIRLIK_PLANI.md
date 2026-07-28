# TFBD Sozlu Bildiri Hazirlik Plani

## Ana Hikaye

Kronik surekli hipokside gelisen ventilatuvar aklimatizasyon, serotonerjik
plastisite ve inflamatuvar modulasyonla degisir. Ana sonuc MVb uzerinden,
destekleyici sonuc TVb uzerinden sunulacaktir.

## Sonuc Kilidi

1. Ana tablo: `lmm_interaction_contrasts.csv`
   - Chronic MVb: CSH_SB, CSH_KET ve CSH_IBU gruplarinin
     `normoxia_response - baseline` degisimi CSH_CON referansindan belirgin
     ayriliyor.
   - Chronic TVb: ayni patern tidal hacim ekseninde de destekleniyor.
2. Destekleyici tablo: `lmm_phase_contrasts.csv`
   - CSH_CON ve CSH_IST adaptif/korunmus patern icin birlikte okunacak.
   - CSH_SB, CSH_KET ve CSH_IBU bozulmus VAH paterni icin birlikte okunacak.
3. Eksik veri: `lmm_missing_report.csv`
   - Ham faz analizlerinde imputation yok.
   - CSH_DMSO icin 2 rat, CSH_IBU normoxia_response icin 1 rat eksigi acikca
     raporlanacak.

## Sozlu Bildiri Iskeleti

1. Giris: CSH, VAH ve santral plastisite sorusu.
2. Yontem: 8 grup, 96 rat, plethysmography, repeated-measures LMM.
3. Ana bulgu: Chronic MVb Group x Phase paternleri.
4. Destekleyici bulgu: TVb paternleri ve frekans ekseninin ikincil kalmasi.
5. Sonuc: VAH, serotonerjik ve inflamatuvar mekanizmalarla modulatedir.

## Minimum Grafik Seti

1. Deney gruplari ve mekanizma ekseni semasi.
2. `figures/twoway_interaction_chronic_MVb.png`
3. `figures/twoway_interaction_chronic_TVb.png`
4. LMM kontrastlarindan hazirlanacak phase/interaction forest plot.

## Disarida Birakilacaklar

K-Means fenotip analizi, PCA ve feature-level LMM sonuclari ana sozlu bildiriye
alinmayacak. Bunlar yedek slayt veya soru-cevap materyali olarak tutulacak.
