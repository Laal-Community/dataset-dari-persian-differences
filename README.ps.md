# د دري او د ایران د فارسۍ توپیرونه

<p align="center">
  <a href="README.md">دری</a> | <a href="README.ps.md">پښتو</a>
</p>

یو عام او وړیا API د هغو **کلمو، کارونو او تلفظونو** چې د افغانستان په دري او د ایران په فارسۍ کې توپیر لري، د هر مورد د سرچینې سره.

دا پروژه د [لعل کمیونټي (Laal Community)](https://github.com/Laal-Community) د خلاصو معلوماتو برخه ده. معلومات د ثابتو فایلونو په توګه د GitHub Pages له لارې وړاندې کېږي؛ نو د API کلیدي، نوملیکنې یا ځانګړي سرور اړتیا نشته.

> **یادونه:** دا ۰٫۱ نسخه یو کوچنی پیلنی ډیټاسېټ دی چې ۲۵ مواردو لري. هر مورد له یوې یادې شوې سرچینې راغلی او باید د بومي ژبوالو لخوا بیا وکتل شي او پراخ شي. په دې برخه کې لوی چاپي قاموسونه شته، خو له هغو څخه معلومات نه دي کاپي شوي.

## معلوماتو ته لاسرسی

- د لټون او معلوماتو د ترلاسه کولو پاڼه: <https://laal-community.github.io/dataset-dari-persian-differences/>
- عام API (بشپړ JSON): <https://laal-community.github.io/dataset-dari-persian-differences/api/dari-persian-differences>

```bash
curl -L "https://laal-community.github.io/dataset-dari-persian-differences/api/dari-persian-differences"
```

```js
const response = await fetch("https://laal-community.github.io/dataset-dari-persian-differences/api/dari-persian-differences");
const data = await response.json();
const vocabulary = data.entries.filter((e) => e.kind === "lexical");
console.log(vocabulary.map((e) => `${e.dari.text} ↔ ${e.iran.text}`));
```

## د معلوماتو جوړښت

د API فایل یو JSON توکی دی چې ريکارډونه یې د `entries` په کلیدي کې او سرچینې یې د `sources` په کلیدي کې دي.

| کلیدي | تشریح |
| --- | --- |
| `version` | د ډیټاسېټ نسخه |
| `updatedAt` | د وروستي تازه کېدو نېټه |
| `sourceNote` | د سرچینو او محدودیتونو یادښت |
| `count` | د ريکارډونو شمېر (۲۵) |
| `sources` | د ټولو سرچینو بشپړ لیست د پېژند، سرلیک او پتې سره |
| `entries` | د ډیټاسېټ ريکارډونه |

په `entries` کې هر ريکارډ:

| ډګر | تشریح |
| --- | --- |
| `id` | پېژندنه، لکه `dpd-001` |
| `kind` | د توپیر ډول (لاندې جدول) |
| `meaning.fa` / `meaning.en` | معنا په دري او انګلیسي |
| `dari.text` / `dari.roman` | دري بڼه او د هغې لاتیني لیکنه |
| `iran.text` / `iran.roman` | د ایران د فارسۍ بڼه او د هغې لاتیني لیکنه |
| `note` | لنډ تشریح |
| `status` | `sourced` (سرچینه لرونکی) یا `needs-review` (بیاکتنې ته اړتیا لري) |
| `sources` | د سرچینو پېژندونه؛ د لوړې کچې `sources` کلیدي سره برابر دي |

د `kind` ډولونه:

| ارزښت | معنا |
| --- | --- |
| `lexical` | د یوې معنا لپاره بېله کلمه |
| `usage` | په کارونه کې توپیر |
| `semantic` | یو شان کلمه چې بېلې معنا لري |
| `pronunciation` | یو شان املا چې تلفظ یې توپیر لري |
| `colloquial` | د فعلونو او ضمیرونو ویناییزې بڼې |

بېلګه:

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

## محدودیتونه

- د دري او د ایران د فارسۍ رسمي لیکنۍ ژبه ډېره سره ورته ده؛ ډېر توپیرونه په خبرو کې لیدل کېږي.
- لاتیني لیکنې همغه دي چې په سرچینه کې راغلې او یو واحد معیار نه لري.
- تلفظونه د کابلي لهجې پر بنسټ دي. د اصلي سرچینې د مقالې لاندې یو ژبوال لیکلي چې ځينې هلته یاد شوي تلفظونه (لکه «فکر» او «صحبت») په دري کې نه اوري؛ دا مواردو په ډیټاسېټ کې **نه دي** شامل شوي.
- د «Talkpal» سرچینې بې اعتباره ادعاوې نه دي راوړل شوې؛ یوازې یو مورد له هغې راغلی او `needs-review` دی.

## سرچینې

ټولې هغه سرچینې چې د دې ډیټاسېټ د جوړولو لپاره کتل شوې دي:

| پېژند | سرچینه | رول |
| --- | --- | --- |
| `dd` | Dana Hooshmand، «Afghan vs Iranian Persian: Major Similarities and Differences»، Discover Discomfort، ۲۰۱۹ (تازه کېدنه ۲۰۲۳-۰۹-۱۶): <https://discoverdiscomfort.com/farsi-vs-dari-similarities-differences/> | د جوړو کلمو، کارونو او تلفظونو اصلي سرچینه. یوازې جوړې کلمې او تلفظونه اخیستل شوي؛ تشریحونه زموږ خپل لیکل شوي دي. |
| `wiki-dari` | ویکيپېډيا، «Dari» مقاله: <https://en.wikipedia.org/wiki/Dari> | د «شیر»، «زور» او «نوروز» تلفظ او عمومي شالید. د ویکيپېډيا متن د CC BY-SA 4.0 جواز لاندې دی؛ د بیا کارونې پر مهال یې په پام کې ونیسئ. |
| `talkpal` | د Talkpal بلاګ، «What are the differences in vocabulary between Iranian Farsi and Afghan Dari?»: <https://talkpal.ai/culture/what-are-the-differences-in-vocabulary-between-iranian-farsi-and-afghan-dari/> | یوازې د «پوهنتون» لپاره؛ د `needs-review` په نښه. د مقالې نورې ادعاوې د څرګندو تېروتنو له امله نه دي کارول شوې. |
| `iranica-kaboli` | Encyclopaedia Iranica، «Kābolī»: <https://iranicaonline.org/articles/kaboli-colloquial-persian> | یوازې د مطالعې لپاره؛ معلومات ترې نه دي اخیستل شوي. |
| `newid-thurmair-review` | د Newid او Thurmair د فارسي–دري پرتلنیز قاموس نقد، Abstracta Iranica: <https://journals.openedition.org/abstractairanica/57034> | یوازې مرجع؛ ښيي چې داسې چاپي قاموس شته. معلومات ترې نه دي اخیستل شوي. |
| `parsadanian-review` | Haniyeh Yaseri، «Parsadanian's Persian-Dari, Dari-Persian Dictionary, A Statistical Review»، ۲۰۲۲: <https://japer.in/storage/files/article/1564bc1e-6e4d-46ff-9f55-0c8f374633ec-c2FXuRxUsSczE4G3/821-japer-s.pdf> | یوازې مرجع؛ د یو چاپي دوه‌اړخیز قاموس په اړه. معلومات ترې نه دي اخیستل شوي. |

دا ورته لیست د API په فایل کې د `sources` کلیدي په توګه هم ماشین‌لوستونکی شته.

## ونډه اخیستل

هر نوی مورد باید **سرچینه** ولري. که دري ژبی یاست او تېروتنه وینئ یا کومه کلمه پېژنئ، یو Issue پرانیزئ یا Pull Request واستوئ. د حق‌نشر لرونکو قاموسونو او کتابونو له کاپي کولو ډډه وکړئ. بشپړ لارښود په [CONTRIBUTING.md](CONTRIBUTING.md)، د امنیتي ستونزې راپور په [SECURITY.md](SECURITY.md) او ملاتړ په [SUPPORT.md](SUPPORT.md) کې دی.

## جواز

د کارونې شرایط په [LICENSE.md](LICENSE.md) فایل کې راغلي دي.
