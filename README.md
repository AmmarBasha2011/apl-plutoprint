Last updated: 2026-12-05

# مكتبة plutoprint للغة APL

مكتبة plutoprint للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `plutoprint`.

## التثبيت

```
عمار مكتبة تحميل plutoprint
```

أو من داخل مشروعك:

```apl
استورد plutoprint
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `plutoprint`، فلازم تكون متسطبة:

```
pip install plutoprint
```

## الكلمات اللي بتضيفها

**90 عنصراً عربياً** (الدوال: 77، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بلوتوبرينت_PDF_كانفاس` | `plutoprint.PDFCanvas` | دالة |
| `بلوتوبرينت_PDF_كانفاس_إنشاء_فور_تدفق` | `plutoprint.PDFCanvas.create_for_stream` | دالة |
| `بلوتوبرينت_PDF_كانفاس_شو_باج` | `plutoprint.PDFCanvas.show_page` | دالة |
| `بلوتوبرينت_PDF_كانفاس_ضبط_حجم` | `plutoprint.PDFCanvas.set_size` | دالة |
| `بلوتوبرينت_PDF_كانفاس_ضبط_ميتاداتا` | `plutoprint.PDFCanvas.set_metadata` | دالة |
| `بلوتوبرينت_PDF_ميتاداتا` | `plutoprint.PDFMetadata` | دالة |
| `بلوتوبرينت_افتراضي_ريساورك_فيتشير` | `plutoprint.DefaultResourceFetcher` | دالة |
| `بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_سل_فيريفي_بير` | `plutoprint.DefaultResourceFetcher.set_ssl_verify_peer` | دالة |
| `بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_سل_فيريفي_هوست` | `plutoprint.DefaultResourceFetcher.set_ssl_verify_host` | دالة |
| `بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_سل_كاباث` | `plutoprint.DefaultResourceFetcher.set_ssl_capath` | دالة |
| `بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_سل_كينفو` | `plutoprint.DefaultResourceFetcher.set_ssl_cainfo` | دالة |
| `بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_هتب_أقصى_ريديريكتس` | `plutoprint.DefaultResourceFetcher.set_http_max_redirects` | دالة |
| `بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_هتب_فولو_ريديريكتس` | `plutoprint.DefaultResourceFetcher.set_http_follow_redirects` | دالة |
| `بلوتوبرينت_افتراضي_ريساورك_فيتشير_ضبط_هتب_مهلة` | `plutoprint.DefaultResourceFetcher.set_http_timeout` | دالة |
| `بلوتوبرينت_باج_حجم` | `plutoprint.PageSize` | دالة |
| `بلوتوبرينت_باج_حجم_بورتريت` | `plutoprint.PageSize.portrait` | دالة |
| `بلوتوبرينت_باج_حجم_لاندسكاب` | `plutoprint.PageSize.landscape` | دالة |
| `بلوتوبرينت_باج_مارجينس` | `plutoprint.PageMargins` | دالة |
| `بلوتوبرينت_بلوتوبوك_بويلد_معلومات` | `plutoprint.plutobook_build_info` | دالة |
| `بلوتوبرينت_بلوتوبوك_ضبط_فونتكونفيج_مسار` | `plutoprint.plutobook_set_fontconfig_path` | دالة |
| `بلوتوبرينت_بلوتوبوك_فيرسيون` | `plutoprint.plutobook_version` | دالة |
| `بلوتوبرينت_بلوتوبوك_فيرسيون_نص` | `plutoprint.plutobook_version_string` | دالة |
| `بلوتوبرينت_بوك` | `plutoprint.Book` | دالة |
| `بلوتوبرينت_بوك_اكتب_إلى_بدف` | `plutoprint.Book.write_to_pdf` | دالة |
| `بلوتوبرينت_بوك_اكتب_إلى_بدف_تدفق` | `plutoprint.Book.write_to_pdf_stream` | دالة |
| `بلوتوبرينت_بوك_اكتب_إلى_بنج` | `plutoprint.Book.write_to_png` | دالة |
| `بلوتوبرينت_بوك_اكتب_إلى_بنج_تدفق` | `plutoprint.Book.write_to_png_stream` | دالة |
| `بلوتوبرينت_بوك_امسح_كونتينت` | `plutoprint.Book.clear_content` | دالة |
| `بلوتوبرينت_بوك_جلب_باج_حجم` | `plutoprint.Book.get_page_size` | دالة |
| `بلوتوبرينت_بوك_جلب_باج_حجم_عند` | `plutoprint.Book.get_page_size_at` | دالة |
| `بلوتوبرينت_بوك_جلب_باج_عدد` | `plutoprint.Book.get_page_count` | دالة |
| `بلوتوبرينت_بوك_جلب_باج_مارجينس` | `plutoprint.Book.get_page_margins` | دالة |
| `بلوتوبرينت_بوك_جلب_دوكومينت_هيغت` | `plutoprint.Book.get_document_height` | دالة |
| `بلوتوبرينت_بوك_جلب_دوكومينت_ويدث` | `plutoprint.Book.get_document_width` | دالة |
| `بلوتوبرينت_بوك_جلب_فيوبورت_هيغت` | `plutoprint.Book.get_viewport_height` | دالة |
| `بلوتوبرينت_بوك_جلب_فيوبورت_ويدث` | `plutoprint.Book.get_viewport_width` | دالة |
| `بلوتوبرينت_بوك_جلب_ميتاداتا` | `plutoprint.Book.get_metadata` | دالة |
| `بلوتوبرينت_بوك_جلب_ميديا_نوع` | `plutoprint.Book.get_media_type` | دالة |
| `بلوتوبرينت_بوك_حمّل_بيانات` | `plutoprint.Book.load_data` | دالة |
| `بلوتوبرينت_بوك_حمّل_كسمل` | `plutoprint.Book.load_xml` | دالة |
| `بلوتوبرينت_بوك_حمّل_هتمل` | `plutoprint.Book.load_html` | دالة |
| `بلوتوبرينت_بوك_حمّل_ورل` | `plutoprint.Book.load_url` | دالة |
| `بلوتوبرينت_بوك_حمّل_يماج` | `plutoprint.Book.load_image` | دالة |
| `بلوتوبرينت_بوك_ريندير_باج` | `plutoprint.Book.render_page` | دالة |
| `بلوتوبرينت_بوك_ريندير_دوكومينت` | `plutoprint.Book.render_document` | دالة |
| `بلوتوبرينت_بوك_ضبط_ميتاداتا` | `plutoprint.Book.set_metadata` | دالة |
| `بلوتوبرينت_خطأ` | `plutoprint.Error` | دالة |
| `بلوتوبرينت_ريساورك_بيانات` | `plutoprint.ResourceData` | دالة |
| `بلوتوبرينت_ريساورك_بيانات_جلب_كونتينت` | `plutoprint.ResourceData.get_content` | دالة |
| `بلوتوبرينت_ريساورك_بيانات_جلب_ميم_نوع` | `plutoprint.ResourceData.get_mime_type` | دالة |
| `بلوتوبرينت_ريساورك_بيانات_جلب_نص_ينكودينج` | `plutoprint.ResourceData.get_text_encoding` | دالة |
| `بلوتوبرينت_ريساورك_فيتشير` | `plutoprint.ResourceFetcher` | دالة |
| `بلوتوبرينت_ريساورك_فيتشير_فيتش_ورل` | `plutoprint.ResourceFetcher.fetch_url` | دالة |
| `بلوتوبرينت_كانفاس` | `plutoprint.Canvas` | دالة |
| `بلوتوبرينت_كانفاس_امسح_سورفاك` | `plutoprint.Canvas.clear_surface` | دالة |
| `بلوتوبرينت_كانفاس_ترانسفورم` | `plutoprint.Canvas.transform` | دالة |
| `بلوتوبرينت_كانفاس_ترانسلات` | `plutoprint.Canvas.translate` | دالة |
| `بلوتوبرينت_كانفاس_دوّر` | `plutoprint.Canvas.rotate` | دالة |
| `بلوتوبرينت_كانفاس_ريستور_حالة` | `plutoprint.Canvas.restore_state` | دالة |
| `بلوتوبرينت_كانفاس_ريسيت_ماتريكس` | `plutoprint.Canvas.reset_matrix` | دالة |
| `بلوتوبرينت_كانفاس_ساف_حالة` | `plutoprint.Canvas.save_state` | دالة |
| `بلوتوبرينت_كانفاس_سكال` | `plutoprint.Canvas.scale` | دالة |
| `بلوتوبرينت_كانفاس_ضبط_ماتريكس` | `plutoprint.Canvas.set_matrix` | دالة |
| `بلوتوبرينت_كانفاس_فلوش` | `plutoprint.Canvas.flush` | دالة |
| `بلوتوبرينت_كانفاس_فينيش` | `plutoprint.Canvas.finish` | دالة |
| `بلوتوبرينت_كانفاس_كليب_ريكت` | `plutoprint.Canvas.clip_rect` | دالة |
| `بلوتوبرينت_ميديا_نوع` | `plutoprint.MediaType` | دالة |
| `بلوتوبرينت_يماج_فورمات` | `plutoprint.ImageFormat` | دالة |
| `بلوتوبرينت_يماج_كانفاس` | `plutoprint.ImageCanvas` | دالة |
| `بلوتوبرينت_يماج_كانفاس_إنشاء_فور_بيانات` | `plutoprint.ImageCanvas.create_for_data` | دالة |
| `بلوتوبرينت_يماج_كانفاس_اكتب_إلى_بنج` | `plutoprint.ImageCanvas.write_to_png` | دالة |
| `بلوتوبرينت_يماج_كانفاس_اكتب_إلى_بنج_تدفق` | `plutoprint.ImageCanvas.write_to_png_stream` | دالة |
| `بلوتوبرينت_يماج_كانفاس_جلب_بيانات` | `plutoprint.ImageCanvas.get_data` | دالة |
| `بلوتوبرينت_يماج_كانفاس_جلب_ستريد` | `plutoprint.ImageCanvas.get_stride` | دالة |
| `بلوتوبرينت_يماج_كانفاس_جلب_فورمات` | `plutoprint.ImageCanvas.get_format` | دالة |
| `بلوتوبرينت_يماج_كانفاس_جلب_هيغت` | `plutoprint.ImageCanvas.get_height` | دالة |
| `بلوتوبرينت_يماج_كانفاس_جلب_ويدث` | `plutoprint.ImageCanvas.get_width` | دالة |
| `بلوتوبرينت_MAX_PAGE_COUNT` | `plutoprint.MAX_PAGE_COUNT` | ثابت |
| `بلوتوبرينت_MIN_PAGE_COUNT` | `plutoprint.MIN_PAGE_COUNT` | ثابت |
| `بلوتوبرينت_UNITS_CM` | `plutoprint.UNITS_CM` | ثابت |
| `بلوتوبرينت_UNITS_IN` | `plutoprint.UNITS_IN` | ثابت |
| `بلوتوبرينت_UNITS_MM` | `plutoprint.UNITS_MM` | ثابت |
| `بلوتوبرينت_UNITS_PC` | `plutoprint.UNITS_PC` | ثابت |
| `بلوتوبرينت_UNITS_PT` | `plutoprint.UNITS_PT` | ثابت |
| `بلوتوبرينت_UNITS_PX` | `plutoprint.UNITS_PX` | ثابت |
| `بلوتوبرينت_بلوتوبوك_فيرسيون_2` | `plutoprint.PLUTOBOOK_VERSION` | ثابت |
| `بلوتوبرينت_بلوتوبوك_فيرسيون_MAJOR` | `plutoprint.PLUTOBOOK_VERSION_MAJOR` | ثابت |
| `بلوتوبرينت_بلوتوبوك_فيرسيون_MICRO` | `plutoprint.PLUTOBOOK_VERSION_MICRO` | ثابت |
| `بلوتوبرينت_بلوتوبوك_فيرسيون_MINOR` | `plutoprint.PLUTOBOOK_VERSION_MINOR` | ثابت |
| `بلوتوبرينت_بلوتوبوك_فيرسيون_نص_2` | `plutoprint.PLUTOBOOK_VERSION_STRING` | ثابت |
