<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/example-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/example-light.svg">
  <img src="assets/example-dark.svg" alt="Bu prompt'la yapılmış örnek hero banner: solda ASCII portre, sağda animasyonlu terminal profili" width="100%">
</picture>

<sub>↑ aşağıdaki prompt'un örnek çıktısı — saf SVG, SMIL animasyonları, yer tutucu kimlik. GitHub temana göre değişir.</sub>

# SVG Hero Banner — Master Prompt

**Tek prompt → saf SVG ile premium, tamamen animasyonlu bir GitHub profil başlığı.**
JavaScript yok, görsel yok, build adımı yok. Koyu + açık sürüm.

![saf svg](https://img.shields.io/badge/saf-SVG-7C3AED?style=flat-square&labelColor=030712)
![smil](https://img.shields.io/badge/animasyon-SMIL-22D3EE?style=flat-square&labelColor=030712)
![js yok](https://img.shields.io/badge/JavaScript-yok-10B981?style=flat-square&labelColor=030712)
![temalar](https://img.shields.io/badge/tema-koyu%20%2B%20a%C3%A7%C4%B1k-94A3B8?style=flat-square&labelColor=030712)

[Nasıl kullanılır](#-nasıl-kullanılır) · [Profile ekle](#-profiline-ekle) · [Özelleştir](#-özelleştir) · [GitHub ipuçları](#-github-ipuçları) · [Prompt](#-prompt)

🇹🇷 **Türkçe** · 🇬🇧 [English](README.en.md)

</div>

---

## ✨ Neler elde edersin

| | |
| --- | --- |
| **Sol** | Satır satır beliren, hafifçe süzülen ve renk geçişi değişen bir ASCII portre |
| **Sağ** | Terminal penceresi: selamlama, adın, yazılarak değişen rol listesi, bilgi satırları, parlayan yetenek etiketleri, sosyal linkler |
| **Arka plan** | Kayan radyal parıltılar, gren (noise), parçacıklar, tarama çizgisi, cam yansıması, kenar parıltısı |
| **Çıktı** | Aynı düzende `dark.svg` + `light.svg`; paletler GitHub temalarına göre ayarlı |

## 🚀 Nasıl kullanılır

1. [Prompt'u](#-prompt) yapay zekâ kod asistanına kopyala (Claude, ChatGPT, Cursor, …).
2. Yer tutucuları kendi bilgilerinle değiştir — ya da önce asistandan sana sorular sormasını iste.
3. Döndürdüğü iki dosyayı `dark.svg` ve `light.svg` olarak kaydet, tarayıcıda aç ve içine sinene
   kadar düzelttir ("daha yavaş yazsın", "daha az parçacık", "benim renklerim").

> İpucu: çıktıyı sohbete yapıştırılmış metin olarak değil **dosya** olarak iste — uzun SVG'ler
> sohbet cevaplarında kesilir.

Prompt'un iki sürümü var: aşağıdaki **Türkçe** sürüm ve [README.en.md](README.en.md) içindeki
orijinal **İngilizce** sürüm. İkisi de aynı tasarımı tarif ediyor; asistanın hangisinde daha iyi
sonuç veriyorsa onu kullan.

## 🧩 Profiline ekle

İki dosyayı profil repona (`<kullanıcı-adın>/<kullanıcı-adın>`) koy ve o reponun `README.md`
dosyasına şunu ekle:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="light.svg">
  <img src="dark.svg" alt="Adın — rolün" width="100%">
</picture>
```

GitHub, ziyaretçinin temasına uyan dosyayı seçer.

## 🎨 Özelleştir

| Prompt'taki yer tutucu | Ne ile değiştir |
| --- | --- |
| `{AD}` / "Ben {AD}" | adın ya da kullanıcı adın |
| rol listesi (*Frontend Engineer*, …) | 3–5 kısa ifade; arka arkaya yazılırlar |
| Konum · Eğitim · Şu anki odak · Portfolyo · E-posta | kendi bilgilerin — ya da herkese açık olmasını istemediklerini çıkar |
| yetenek etiketleri | gerçekten kullandığın 6–12 araç |
| sosyal ikonlar | kendi linklerin |
| vurgu renk geçişi | üç hex renk; iki temada da kontrastı iyi tut |

## 🧰 GitHub ipuçları

- **README'deki SVG resim olarak gösterilir.** Animasyonlar oynar ama **etkileşim yoktur**: SVG
  içindeki hover efektleri ve linkler çalışmaz. Tıklanabilir linkleri banner'ın altına Markdown
  olarak koy.
- SVG resmi içinde **harici font yüklenmez.** Sistem font yığınlarını kullan
  (`ui-monospace, Consolas, …`, `-apple-system, Segoe UI, …`).
- **Script yok.** Her şey SVG/SMIL (ya da CSS) animasyonu olmalı — prompt'un istediği de tam olarak bu.
- **Hafif tut.** Buradaki örnek tema başına ~35 KB; çok büyük SVG'ler profil sayfasında yavaş yüklenir.
- **Gizlilik:** banner'daki e-posta ya da şehir herkese açıktır ve kolayca toplanır. Bir iletişim
  sayfası kullan ya da o satırları çıkar.

## 📜 Prompt

```text
Master prompt
Tamamen saf SVG ile premium bir GitHub Profil README hero banner'ı oluştur.
Çıktı responsive OLMALI, GitHub için optimize edilmeli ve tam olarak üst düzey bir
geliştirici profili gibi görünmeli.
========================
GENEL DÜZEN
========================
Tuval:
- 1180 × 610
- Yuvarlatılmış köşeler
- Modern boşluklar
- Kusursuz hizalama
İki bölüme ayır.
SOL TARAF
Yaklaşık %38 yer kaplar.
İçerir:
• Büyük, animasyonlu bir ASCII portre.
ASCII şunları yapmalı:
- satır satır belirmeli
- yazma animasyonu olmalı
- tarama çizgisi (scanline) efekti içermeli
- parlayan renk geçişi
- yanıp sönen imleç
- siber terminal hissi
ASCII düz metin yerine renk geçişli (gradient) renkler kullanır.
Renk geçişi renkler arasında yavaşça kayar.
ASCII hafifçe süzülmeli.
SAĞ TARAF
Profesyonel bir terminal penceresi.
İçersin:
Selamlama
Merhaba 👋
Ben {AD}
Animasyonlu yazı
Örnek:
Frontend Engineer
Full Stack Developer
Open Source Contributor
UI Engineer
AI Enthusiast
Her ifade karakter karakter yazılır.
Bunun altında:
Konum
Eğitim
Şu anki odak
Portfolyo
E-posta
Her öğe sırayla belirir.
Sonra:
Yetenekler bölümü
Parlayan etiketler (pill) göster.
Örnekler
React
Next.js
Node.js
TypeScript
Tailwind
Python
Docker
Postgres
AWS
Git
Figma
Hover efekti:
etiket hafifçe büyür
parıltı artar
Alt kısım:
Sosyal ikonlar
GitHub
LinkedIn
Twitter
Portfolyo
Minimal, parlayan ikonlar.
========================
ANİMASYONLAR
========================
Her şey animasyonlu olmalı.
ASCII
Satır satır belirme
Renk geçişi sürekli hareket eder
Yazma imleci yanıp söner
Terminal
Yazma animasyonu
Sıralı belirme
Yanıp sönen imleç
Arka plan
Süzülen radyal renk geçişleri
Gren (noise) dokusu
Hareket eden tarama çizgisi
Küçük animasyonlu parçacıklar
Cam yansıması
Kenar parıltısı
Hafif süzülen parıltı
Hiçbir şey durağan hissettirmemeli.
========================
GÖRSEL STİL
========================
Glassmorphism
Arka plan bulanıklığı
Yumuşak yansımalar
Yuvarlatılmış köşeler
İnce, parlayan kenarlıklar
Modern premium arayüz
Gölgelerle derinlik
Düz renk yok.
Her şey Apple + Linear + Vercel gibi hissettirmeli.
========================
KOYU MOD
========================
Arka plan
#030712
Paneller
#0F172A
Kenarlık
rgba(255,255,255,.08)
Metin
#F8FAFC
Soluk metin
#94A3B8
Vurgu renk geçişi
#7C3AED
↓
#22D3EE
↓
#10B981
ASCII
Animasyonlu camgöbeği-mor renk geçişi.
Parıltı
camgöbeği + menekşe.
Arka plan parıltısı
Mavi
Mor
Zümrüt
Çok hafif.
========================
AÇIK MOD
========================
Arka plan
#FFFFFF
Paneller
#F8FAFC
Kenarlık
rgba(15,23,42,.08)
Birincil metin
#0F172A
İkincil metin
#475569
Vurgu renk geçişi
#2563EB
↓
#06B6D4
↓
#10B981
ASCII
Mavi → Camgöbeği renk geçişi.
Parıltı koyu moddan daha yumuşak olmalı.
Arka plan
Çok hafif radyal renk geçişleri.
Yumuşak gölgeler.
Cam efekti korunur.
========================
SVG GEREKSİNİMLERİ
========================
SADECE şunları kullan:
linearGradient
radialGradient
filter
mask
clipPath
animate
animateTransform
animateMotion
JavaScript yok.
Her şey SMIL animasyonu olmalı.
GitHub uyumlu.
========================
MİKRO ANİMASYONLAR
========================
✔ Kenar parıltısı
✔ Renk geçişi hareketi
✔ Süzülen parçacıklar
✔ Yazma imleci
✔ Tarama çizgisi geçişi
✔ Parıltı nabzı
✔ Sıralı belirme
✔ Süzülen ASCII
✔ Animasyonlu renk geçişleri
✔ Gren katmanı
✔ Cam yansımaları
========================
KALİTE
========================
SVG, 500 dolarlık bir GitHub profil başlığı gibi görünmeli.
Son derece cilalı.
Minimal.
Zarif.
Modern.
Premium.
Piksel piksel kusursuz.
Çizgi film stili yok.
Gereksiz renk yok.
Her şey GitHub + Vercel + Linear + Apple Design gibi hissettirmeli.
İKİ ayrı SVG dosyası üret:
1. dark.svg
2. light.svg
İkisi de aynı düzen ve animasyonlara sahip olmalı; sadece renk paleti koyu ve açık GitHub
temalarına uyacak şekilde değişmeli.
```

<details>
<summary><b>Örnek banner nasıl yapıldı</b></summary>

`assets/example-dark.svg` ve `assets/example-light.svg`, prompt'un tarifi (düzen, paletler,
sadece SMIL animasyonları) yer tutucu bilgilerle uygulanarak oluşturuldu. Onları yazan script
[`tools/generate_example.py`](tools/generate_example.py) içinde — yeniden üretmek için repo
kökünde `python tools/generate_example.py` çalıştır.
</details>
