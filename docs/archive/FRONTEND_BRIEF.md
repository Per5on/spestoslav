> **Historical brief:** this file records Preview 003–005 decisions and is not the current UI specification. Its old tab count, language list, toolbar controls and menu order must not be used as current requirements. The approved Alpha.6 visual reference is [UI_DESIGN_SPEC.md](UI_DESIGN_SPEC.md); current implementation status and deferred items are in [ALPHA_006_REMEDIATION_STATUS.md](ALPHA_006_REMEDIATION_STATUS.md).

# Frontend — historical Preview 003–005 brief

Latest owner instructions (15 November 2026), implemented as preview 003, supersede prior Home/postal/piggy-bank decisions. Preserve earlier numbered artifacts and original source references as history.

- Green header/orange selection; title **Спестовник**. Active logo is the golden money bag and coins from the supplied sample, replacing the piggy bank.
- Four upper tabs in this order: **Храни, ТЕХНИКА, Горива, Моят списък**. Three backend categories; no Home. No lower ribbon.
- Header vertical three-dot settings, no hamburger or cart. Options: Сканирай, Вход, Касови бележки, Размер на шрифта, Език. Language choices include Bulgarian, English, German, Spanish, French and Russian. Font/language selections work and persist; future camera/auth/receipt features must be labeled honestly until connected.
- Compact shared searchable location dropdown uses the existing locality database, with names/municipality/region only. No interior “Местоположение” label, postal mode/data or optional selection buttons. No OSM, GPS or radius.
- Default header reduced by 0.5–1 logical point (implemented 1); product-search height reduced by 0.5. Enlarge product thumbnails without increasing default card height. Successful add-to-list turns that product's cart button green for one second.
- EUR; backend product photos and real branch inventory are independent of price coverage. Demo photos remain isolated, marked as examples and have no verified prices. Branch prices, online offers, promotions and history stay distinct.
- Known barcode lookup retained. Unknown identification, private receipt OCR/review and account UI remain subsequent work unless specifically authorized. No fake camera, receipt, login or price result.

Implementation/data-removal plan and evidence: `archive/previews/PREVIEW_003.md`. Project resume point: `PROJECT_STATUS.md` and the newest `ACTIVITY_LOG.md` entry. Historical references: `docs/references/`; their illustrated prices, distances and three-tab layouts are not current functional requirements.

Latest refinement (preview 004): put Products, Stores and Refresh on one shared row, remove the duplicate Products title and separate control row, and automatically fit button labels. Keep readable text and 44-point touch targets across language/font choices. See `archive/previews/PREVIEW_004.md`.

Latest refinement (preview 005, 16 November): header top padding reduced by one third; second Bulgarian tab Техника. Food/Technology toolbar Магазини, Продукти, Обнови with equal first two buttons and compact Refresh. Fuel toolbar Бензиностанции, Гориво, Обнови with five fuel choices. Overflow: Сканирай, Касови бележки, Вход, Настройки, За приложението; Font/Language inside Settings and Обратна връзка inside About. Feedback Back returns to About. Actual camera, managed sign-in and private receipt review are implemented; source coverage limits remain in PROJECT_STATUS.
