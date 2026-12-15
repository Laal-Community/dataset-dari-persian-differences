/*
 * تنظیمات اختصاصی هر دیتاست.
 * هنگام استفاده از این قالب، فقط همین فایل را برای نام، توضیحات،
 * مخزن، مسیر API و ظاهر پروژه تنظیم کنید.
 */
window.DATASET_CONFIG = {
  id: "dari-persian-differences",
  title: "تفاوت‌های دری و فارسی ایران",
  description: "یک API عمومی و رایگان از واژه‌ها، کاربردها و تلفظ‌هایی که در دریِ افغانستان و فارسیِ ایران فرق دارند، همراه با منبع هر مورد",
  repository: "https://github.com/Laal-Community/dataset-dari-persian-differences",
  publicBaseUrl: "https://laal-community.github.io",
  manifestUrl: "./api/manifest.json",
  dataUrl: "./api/dari-persian-differences",
  recordsKey: "entries",
  pageSize: 25,
  locale: "fa",
  direction: "rtl",
  theme: {
    background: "#f1eef8",
    surface: "#ffffff",
    ink: "#1f1b2e",
    muted: "#6e6a85",
    accent: "#5b3fa3",
    accentSoft: "#e6e0f5",
    line: "#d9d4e8",
    code: "#1d1830"
  },
  fields: {
    id: { label: "شناسه", visible: true },
    kind: { label: "نوع", visible: true },
    meaning: { label: "معنی", visible: true },
    dari: { label: "دری", visible: true },
    iran: { label: "فارسی ایران", visible: true },
    note: { label: "توضیح", visible: true },
    status: { label: "وضعیت", visible: true },
    sources: { label: "منابع", visible: true }
  }
};
