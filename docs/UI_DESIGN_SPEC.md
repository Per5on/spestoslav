# Спестовник — UI design specification

**Canonical design reference:** `Спестовник alpha.6 preview.pdf`
**Design version:** alpha.6
**Status:** Approved visual direction; implementation must follow this reference.

Do not invent a replacement interface or redesign the application without
explicit approval. All visual previews and UI implementation must follow
the alpha.6 reference.

## Shared application layout

- Mobile-first application layout.
- Dark-green top header with the Спестовник logo and name.
- Subtitle: „Сравни и спести“.
- Shopping-cart icon with item count.
- Three-dot overflow menu.
- Location selector below the header, showing the selected city and a clear
  control.
- White background and white rounded content cards with subtle borders.
- Dark-green typography and prices.
- Pale-green secondary surfaces and controls.
- Orange highlight for the active category/navigation item.
- Persistent bottom navigation with three categories:
  - Храни
  - Горива
  - Техника
- Euro (€) is the displayed currency.
- Product images are illustrative placeholders where real images are
  unavailable.
- The interface displays source retailer and observation date for prices.
- Where example data is used, label it as sample data.

## Screen 1 — Храни

Reference: alpha.6 PDF, page 1.

- Shared header and location selector.
- Vertical list of product cards.
- Each product card contains an image area, product name, package size,
  lowest known price, source retailer, observation date and plus control.
- Expanding a product displays its retailer prices and dates.
- The active bottom navigation item is Храни, highlighted in orange.
- Example products in the reference: Краве масло, Банани and Бял хляб.
- Display the sample-data notice and illustrative-image notice shown in
  the reference.

## Screen 2 — Техника

Reference: alpha.6 PDF, page 2.

- Same product-list and expandable-price structure as Храни.
- Product cards show name, key specification, lowest price, source retailer
  and observation date.
- Expanded price list compares available retailers.
- The active bottom navigation item is Техника, highlighted in orange.
- Example products in the reference: Смартфон 128 GB, Безжични слушалки
  and Монитор 24″.
- Retailer names and example prices in the PDF are illustrative data.

## Screen 3 — Горива

Reference: alpha.6 PDF, page 3.

- Shared header and location selector.
- Fuel types displayed as separate rounded expandable sections.
- Fuel types: Бензин A95, Бензин A98, Дизел, Дизел+ and Газ.
- Expanded fuel section lists stations and their prices.
- The active bottom navigation item is Горива, highlighted in orange.
- The reference explicitly notes that logos are substitutes and prices are
  example values.

## Screen 4 — Overflow menu

Reference: alpha.6 PDF, page 4.

The three-dot menu opens a white overlay containing:

1. Рецепти
2. Работно време
3. Език — БГ · EN · ES · RU
4. Профил
5. За приложението

Keep the shared header and category navigation consistent with the other
screens.

## Screen 5 — За приложението

Reference: alpha.6 PDF, page 5.

- Page title: „За приложението“.
- Description explaining that Спестовник compares food, technology and fuel
  prices in nearby shops and petrol stations.
- Explain that prices are indicative, identify their source and date, and
  are updated daily.
- Include a „Търговски обекти“ navigation row.
- Include a „Работно време“ section with retailer names and opening hours.
- Retain the shared header and illustrative-image notice.

## Screen 6 — Рецепти

Reference: alpha.6 PDF, page 6.

- Page title: „Рецепти“.
- Three category controls: Храни, Горива and Техника.
- Active category highlighted in orange.
- Show saved receipt entries, including retailer and saved date.
- Explain that without an account, photos and receipts are stored only
  on the device.
- Retain the shared header and illustrative-image notice.

## Implementation rules

- Treat the six PDF pages as the visual source of truth.
- Preserve the screen structure, navigation, hierarchy, colors and Bulgarian
  wording shown in alpha.6.
- Do not replace the three-category navigation with generic tabs such as
  Начало, Категории, Любими or История.
- Do not introduce invented product-detail layouts, savings dashboards,
  retailer buttons or other screens absent from the reference.
- Use real collected prices when connected to the backend. Never present
  illustrative PDF values as live prices.
- Keep retailer source and observation date visible.
- App startup must read stored data; it must not wait for retailer scraping.
- Any proposed deviation from alpha.6 requires explicit approval.

## Source page index

| PDF page | Screen |
|---|---|
| 1 | Храни |
| 2 | Техника |
| 3 | Горива |
| 4 | Overflow menu |
| 5 | За приложението |
| 6 | Рецепти |
