# تفاوت‌های دری و فارسی ایران

<p align="center">
  <a href="README.md">دری</a> | <a href="README.ps.md">پښتو</a>
</p>

یک API عمومی و رایگان از **واژه‌ها، کاربردها و تلفظ‌هایی که در دریِ افغانستان و فارسیِ ایران فرق دارند**، همراه با منبع هر مورد.

این پروژه بخشی از مجموعه‌داده‌های آزاد [Dari Community](https://github.com/Dari-Community) است. داده‌ها به‌صورت فایل‌های ایستا روی GitHub Pages ارائه می‌شوند؛ بنابراین نیازی به کلید API، ثبت‌نام یا سرور اختصاصی نیست.

> **توجه:** این نسخهٔ ۰٫۱ یک دیتاست کوچک و آغازین با ۲۵ مورد است. هر مورد از یک منبع ذکرشده آمده و باید به‌دست گویشوران بومی بازبینی و گسترش یابد. فرهنگ‌های چاپی بزرگ در این مورد وجود دارند، اما داده‌ای از آن‌ها کپی نشده است.

## دسترسی به داده‌ها

- صفحهٔ جستجو و دریافت اطلاعات: <https://dari-community.github.io/dataset-dari-persian-differences/>
- API عمومی (JSON کامل): <https://dari-community.github.io/dataset-dari-persian-differences/api/dari-persian-differences>

```bash
curl -L "https://dari-community.github.io/dataset-dari-persian-differences/api/dari-persian-differences"
```

```js
const response = await fetch("https://dari-community.github.io/dataset-dari-persian-differences/api/dari-persian-differences");
const data = await response.json();
const vocabulary = data.entries.filter((e) => e.kind === "lexical");
console.log(vocabulary.map((e) => `${e.dari.text} ↔ ${e.iran.text}`));
```

## ساختار داده

فایل API یک شیء JSON است که رکوردها در کلید `entries` و منابع در کلید `sources` قرار دارند.

| کلید | توضیح |
| --- | --- |
| `version` | نسخهٔ دیتاست |
| `updatedAt` | تاریخ آخرین به‌روزرسانی |
| `sourceNote` | یادداشت دربارهٔ منابع و محدودیت‌ها |
| `count` | شمار رکوردها (۲۵) |
| `sources` | فهرست کامل منابع با شناسه، عنوان و نشانی |
| `entries` | رکوردهای دیتاست |

هر رکورد در `entries`:

| فیلد | توضیح |
| --- | --- |
| `id` | شناسه، مثل `dpd-001` |
| `kind` | نوع تفاوت (جدول پایین) |
| `meaning.fa` / `meaning.en` | معنی به دری و انگلیسی |
| `dari.text` / `dari.roman` | شکل دری و نویسه‌گردانی لاتین آن |
| `iran.text` / `iran.roman` | شکل فارسی ایران و نویسه‌گردانی لاتین آن |
| `note` | توضیح کوتاه |
| `status` | `sourced` (منبع‌دار) یا `needs-review` (نیازمند بازبینی) |
| `sources` | شناسهٔ منبع‌ها؛ با کلید `sources` در سطح بالا تطبیق دارد |

انواع `kind`:

| مقدار | معنی |
| --- | --- |
| `lexical` | واژهٔ متفاوت برای یک معنی |
| `usage` | تفاوت در کاربرد |
| `semantic` | واژهٔ یکسان با معنی متفاوت |
| `pronunciation` | املای یکسان با تلفظ متفاوت |
| `colloquial` | شکل‌های گفتاری فعل و ضمیر |

نمونه:

```json
{
  "id": "dpd-004",
  "kind": "lexical",
  "meaning": { "fa": "سپاس‌گزاری", "en": "thank you" },
  "dari": { "text": "تشکر", "roman": "tashakor" },
  "iran": { "text": "مرسی", "roman": "mersi" },
  "note": "در فارسی ایران «مرسی» وام‌واژه‌ای از فرانسوی است.",
  "status": "sourced",
  "sources": ["dd"]
}
```

## محدودیت‌ها

- زبان نوشتاری رسمی دری و فارسی ایران بسیار شبیه هم است؛ بیشتر تفاوت‌ها در گفتار دیده می‌شود.
- نویسه‌گردانی‌های لاتین همان‌هایی‌اند که در منبع آمده‌اند و استاندارد واحد ندارند.
- تلفظ‌ها بر پایهٔ لهجهٔ کابلی‌اند. یکی از گویشوران در نظر زیر مقالهٔ منبع اصلی نوشته که برخی تلفظ‌های ذکرشده در آنجا (مثل «فکر» و «صحبت») را در دری نمی‌شنود؛ این موارد در دیتاست **نیامده‌اند**.
- ادعاهای بی‌اعتبار در منبع «Talkpal» وارد نشده‌اند؛ تنها یک مورد از آن آمده و `needs-review` است.

## منابع

همهٔ منابعی که برای ساخت این دیتاست بررسی شده‌اند:

| شناسه | منبع | نقش |
| --- | --- | --- |
| `dd` | Dana Hooshmand، «Afghan vs Iranian Persian: Major Similarities and Differences»، Discover Discomfort، ۲۰۱۹ (به‌روزرسانی ۲۰۲۳-۰۹-۱۶): <https://discoverdiscomfort.com/farsi-vs-dari-similarities-differences/> | منبع اصلی جفت‌واژه‌ها، کاربردها و تلفظ‌ها. فقط جفت‌واژه‌ها و تلفظ‌ها گرفته شده؛ توضیح‌ها نوشتهٔ خودمان است. |
| `wiki-dari` | ویکی‌پدیا، مقالهٔ «Dari»: <https://en.wikipedia.org/wiki/Dari> | تلفظ «شیر»، «زور» و «نوروز» و زمینهٔ کلی. متن ویکی‌پدیا با مجوز CC BY-SA 4.0 منتشر می‌شود؛ هنگام بازاستفاده آن را در نظر بگیرید. |
| `talkpal` | بلاگ Talkpal، «What are the differences in vocabulary between Iranian Farsi and Afghan Dari?»: <https://talkpal.ai/culture/what-are-the-differences-in-vocabulary-between-iranian-farsi-and-afghan-dari/> | تنها برای مورد «پوهنتون»؛ علامت‌گذاری‌شده `needs-review`. بقیهٔ ادعاهای مقاله به‌دلیل اشتباه‌های آشکار استفاده نشد. |
| `iranica-kaboli` | Encyclopaedia Iranica، «Kābolī»: <https://iranicaonline.org/articles/kaboli-colloquial-persian> | فقط برای مطالعه؛ داده‌ای از آن گرفته نشده. |
| `newid-thurmair-review` | نقد فرهنگ مقایسه‌ای فارسی–دری از Newid و Thurmair، Abstracta Iranica: <https://journals.openedition.org/abstractairanica/57034> | فقط مرجع؛ نشان می‌دهد چنین فرهنگ چاپی هست. داده‌ای از آن گرفته نشده. |
| `parsadanian-review` | Haniyeh Yaseri، «Parsadanian's Persian-Dari, Dari-Persian Dictionary, A Statistical Review»، ۲۰۲۲: <https://japer.in/storage/files/article/1564bc1e-6e4d-46ff-9f55-0c8f374633ec-c2FXuRxUsSczE4G3/821-japer-s.pdf> | فقط مرجع؛ دربارهٔ یک فرهنگ چاپی دوطرفه. داده‌ای از آن گرفته نشده. |

همین فهرست به‌صورت ماشین‌خوان در کلید `sources` فایل API هم هست.

## مشارکت

هر مورد تازه باید **منبع** داشته باشد. اگر گویشور دری هستید و غلطی دیدید یا واژه‌ای را می‌شناسید، یک Issue باز کنید یا Pull Request بفرستید. از کپی‌کردن فرهنگ‌ها و کتاب‌های دارای حق‌نشر خودداری کنید. راهنمای کامل در [CONTRIBUTING.md](CONTRIBUTING.md)، گزارش مشکل امنیتی در [SECURITY.md](SECURITY.md) و پشتیبانی در [SUPPORT.md](SUPPORT.md) آمده است.

## مجوز

شرایط استفاده در فایل [LICENSE.md](LICENSE.md) آمده است.
