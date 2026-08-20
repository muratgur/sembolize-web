# sembolize.com

Sembolize mobil oyununun statik web sitesi. Veri tabanı yok, build adımı yok — düz HTML + CSS.

## Sayfalar

| Sayfa | Amaç |
|---|---|
| `index.html` | Logo + store rozetleri (şimdilik "coming soon") |
| `support.html` | App Store'un zorunlu tuttuğu support URL, SSS + iletişim |
| `privacy.html` | Play Store / App Store / AdMob zorunlu gizlilik politikası |
| `terms.html` | Kullanım koşulları |
| `cookies.html` | Çerez politikası |
| `404.html` | GitHub Pages otomatik kullanır |

## Yayınlama (GitHub Pages)

1. GitHub'da repo oluştur, push et.
2. Repo → Settings → Pages → Source: `master` (root).
3. DNS (domain sağlayıcında):
   - `A` kayıtları → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `CNAME` kaydı: `www` → `<kullanici>.github.io`
4. Settings → Pages → Custom domain: `sembolize.com` (repo'daki `CNAME` dosyası bunu korur), "Enforce HTTPS" işaretle.

## Logo güncelleme

Yeni kaynak görseli repo köküne `logo.png` olarak koy ve çalıştır:

```
python tools/process_logo.py logo.png
```

Beyaz arka planı siler, kırpar, `assets/img/logo.png` (1024px) ve `assets/img/favicon.png` (64px) üretir.

## Notlar

- **Font:** Bangers (oyunla aynı font, `game/assets/fonts/bangers.ttf`). Google Fonts / SIL OFL
  lisanslı — ticari kullanım ve web gömme serbest.
- Store rozetleri şimdilik placeholder. Yayın sonrası resmi rozetlerle değiştirip `href` ekle:
  - Google Play: https://play.google.com/intl/en_us/badges/
  - App Store: https://developer.apple.com/app-store/marketing/guidelines/
- İndekslenmesin istediğin ek sayfalara `<meta name="robots" content="noindex, nofollow">` ekle
  ve `sitemap.xml`'e yazma.
