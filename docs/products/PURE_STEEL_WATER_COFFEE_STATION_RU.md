# Krypton Pure Steel Water & Coffee Station — Product Requirements

**Статус:** CONCEPT / ENGINEERING DISCOVERY  
**Дата:** 2026-12-21  
**Цель:** компактная переносимая система подачи фильтрованной воды и приготовления кофе с максимально металлическим, легко обслуживаемым wetted path.

## 1. Product concept

Модульная настольная система рядом с источником воды:

- входной гибкий шланг от крана или отдельной ёмкости;
- компактный фильтрационный модуль;
- резервуар/насос при необходимости;
- отдельный выход чистой питьевой воды;
- отдельный горячий тракт к кофейному модулю;
- корпус и все практически реализуемые мокрые поверхности — из нержавеющей стали;
- разборные санитарные соединения и сервисные картриджи.

**Важно:** фильтрация воды и кофейная экстракция — две связанные, но разные подсистемы. Фильтр подбирается по анализу исходной воды и проверенным reduction claims. Не выбирать мембрану только по маркетинговому слову "pure".

## 2. Water path

Proposed sequence:

`source → inlet screen → prefilter → selected treatment cartridge → final validated particle stage → stainless post-filter tube → outlet / coffee circuit`

Точная конфигурация зависит от анализа воды:
- sediment/particulate stage — только под измеренный размер частиц и flow;
- activated carbon — если нужно снизить хлор/вкус/запах и выбранный сорбируемый контаминант;
- RO — если анализ показывает необходимость снижения растворённых веществ/солей; учитывать reject water, минерализацию, давление, waste ratio и сервис;
- final membrane/particle stage — только если тестами подтверждена конкретная эффективность и размерный диапазон.

Снижение хлора может влиять на остаточную защиту от микробного роста. Carbon filters and stagnant water require maintenance, hygienic cartridge replacement and flushing; не оставлять воду надолго в тёплом застойном тракте.

## 3. Wetted-materials policy

Целевой BOM:
- 316L/304 stainless steel for body, tubing, valve blocks, manifolds and metal fittings, selected for actual water chemistry and operating temperature;
- food-contact glass or ceramic where suitable;
- replaceable filter media inside serviceable metal housings;
- минимизировать polymer wetted components.

**No-plastic claim gate:** нельзя утверждать "100% plastic-free water path" пока BOM не перечисляет абсолютно все wetted parts:
hose liner, O-rings, gaskets, diaphragms, pump heads, valves, flow meters, quick-connects, filter end caps, adhesives, coatings, reservoir, coffee boiler/group and service cartridges.

Реалистичный engineering target:
- polymer-free rigid water tubes and metal manifolds;
- metal-braided/corrugated hose only if supplier confirms the bore/liner material; an external stainless braid can hide an internal polymer tube;
- disclose any unavoidable certified elastomer seals and filter materials;
- test extractables/leachables and particulates on the complete assembled device;
- use a replaceable service path rather than claiming that a complex sealed system can be fully washed internally.

## 4. Washability and hygiene

- All user-cleanable wetted components accessible or removable without damaging electronics.
- Sensor/electronics/pump controller in sealed removable dry compartment.
- Drainable water path with minimal dead legs.
- Flush/sanitization mode with validated process and clear instructions.
- Tool-light disassembly for reservoir, drip tray, outlet nozzle and coffee-contact module.
- Avoid blind cavities, inaccessible absorbent parts and untreated stagnant reservoirs.
- Dishwasher-safe only for components that pass temperature, detergent, corrosion and seal-life tests; do not claim whole-appliance dishwasher-safe.
- Coffee oils/scale need a documented cleaning/descaling process.

## 5. Performance and safety functions

- Flow rate and pressure sensors.
- Inlet water temperature and output temperature.
- Filter life tracked by throughput/time/pressure differential, not a generic arbitrary percentage.
- Leak detection and automatic pump cutoff.
- Pressure relief and thermal cutoff.
- Low-water / dry-run protection.
- Replaceable cartridge identity and batch.
- Water quality status: source, installed filter, replacement date, validated reduction claims and maintenance state.
- Optional TDS/hardness sensor only for metrics it can actually indicate. TDS is not a universal contaminant or safety measurement.
- Separate drinking-water outlet and coffee outlet to avoid cross-contamination and simplify service.
- Food-contact declaration and material traceability for every supplier component.

## 6. Microplastics and filter claims

Do not claim the product removes "all plastic" or "all microplastics".

- Choose a documented particle-size range and test influent/effluent under repeatable flow and pressure conditions.
- Use an accredited independent lab and report count/mass method, size detection window, recovery, blank controls and percentage reduction.
- Test the complete assembly, including its own hose, seals and cartridges, for shed particles and extractables.
- Replaceable filter must itself be shown not to become a material source of particles under intended use.
- Use NSF/ANSI standards only for the specific claims they cover; certification to a general standard does not imply removal of every contaminant.
- NSF/ANSI 42 addresses aesthetic effects such as chlorine, taste/odor and specified particulates.
- NSF/ANSI 53 addresses specific health-effect contaminant reduction claims.
- NSF/ANSI 58 applies to RO system material safety, structural integrity and specified contaminant reductions.
- NSF listing/claim must be checked for the exact model and contaminant. No generic "NSF approved" wording.

## 7. European market requirements

- Assess Regulation (EC) 1935/2004 for materials/articles intended to contact food and Regulation (EC) 2023/2006 on GMP, as amended.
- Document material composition, supplier declarations, traceability, risk assessment, migration/extractables testing as appropriate, cleaning and maintenance.
- Electrical/EMC/pressure/electrical safety and CE obligations depend on final architecture and classification.
- Drinking-water contact requirements and national implementation need specific review in the chosen market.

References:
- https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32004R1935
- https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A02006R2023-20250316
- https://www.nsf.org/knowledge-library/nsf-ansi-42-53-and-401-filtration-systems-standards
- https://www.nsf.org/knowledge-library/nsf-ansi-58-reverse-osmosis-drinking-water-treatment-systems
- https://www.nsf.org/consumer-resources/articles/standards-water-treatment-systems

## 8. Prototype stages

1. **Bench rig:** no enclosure; map source water, flow, pressure, temperature and contaminant baseline.
2. **Wetted-path prototype:** 316L/304 tubes/manifold, metal housing, serviceable filter, limited polymer seals disclosed.
3. **Particle/material test:** measure inlet/outlet particulates and any shed particles from the complete assembly.
4. **Coffee module:** pressure/temperature repeatability, scale, taste, cleaning and material migration.
5. **Portable enclosure:** stainless exterior, removable dry electronics, replaceable battery/AC safety if selected.
6. **Independent validation:** material, leachate, microbiology, filtration reduction, pressure-cycle, leak, cleaning-cycle and lifecycle testing.

## 9. Acceptance criteria (to be quantified before pilot)

- Complete wetted-parts BOM with supplier material declarations.
- No unlisted polymer-lined hose or hidden polymer component.
- Tested leakage/pressure/temperature limits.
- Independent contaminant reduction and particle-shedding report.
- Documented replaceable-filter interval and safe storage/stagnation protocol.
- Reproducible coffee temperature/pressure and cleanability.
- All user-cleanable parts accessible; electronics removable and protected.
- No medical/health claims from water-quality results beyond evidence and regulatory clearance.
