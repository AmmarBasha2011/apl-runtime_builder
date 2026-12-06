# مكتبة runtime_builder للغة APL

مكتبة runtime_builder للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `runtime_builder`.

## التثبيت

```
عمار مكتبة تحميل runtime_builder
```

أو من داخل مشروعك:

```apl
استورد runtime_builder
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `runtime_builder`، فلازم تكون متسطبة:

```
pip install runtime_builder
```

## الكلمات اللي بتضيفها

**8 عنصراً عربياً** (الدوال: 7، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رونتيم_بويلدير_باكاج_أساس_فور_باكاج` | `runtime_builder.package_base_for_package` | دالة |
| `رونتيم_بويلدير_بويلد_رونتيم_سيتوبتولس` | `runtime_builder.build_runtime_setuptools` | دالة |
| `رونتيم_بويلدير_بويلد_عند_ديماند` | `runtime_builder.build_on_demand` | دالة |
| `رونتيم_بويلدير_بويلد_عنصر` | `runtime_builder.build_item` | دالة |
| `رونتيم_بويلدير_بويلد_كل_عناصر_فور_باكاج` | `runtime_builder.build_all_items_for_package` | دالة |
| `رونتيم_بويلدير_بويلد_كل_عناصر_فور_باكاج_أساس` | `runtime_builder.build_all_items_for_package_base` | دالة |
| `رونتيم_بويلدير_حمّل_بيثون_إعداد` | `runtime_builder.load_python_config` | دالة |
| `رونتيم_بويلدير_افتراضي_FN` | `runtime_builder.DEFAULT_FN` | ثابت |
