# Draft discipline guides, written ahead of their calculators.
# These are NOT imported by src/build.py: a discipline page must exist on the site
# before its guide can be published. When a discipline lands, move its entry into
# src/articles.py, set tool= to the real page path, re-check every number against
# calc.js, then build and publish.

PENDING = {}

PENDING['hvac-engineering-calculations']=dict(tool='/hvac',
en=dict(h1='What you calculate in HVAC work, and how to check it',
 title='HVAC Calculations: Cooling Load, Duct Size, Air Changes | EngiGrid',
 desc='The core HVAC numbers: cooling load from the space, duct size from flow and velocity, air changes per hour and chilled water flow, with hand checks.',
 card='Cooling load, duct size, air changes and chilled water flow, with hand checks.',
 body='''<p>An HVAC design answers four questions in order: how much heat the space gains, how much air must move to carry it away, how big the duct is, and how much chilled water feeds the coil. Each answer is the input to the next.</p>
<h2>What you calculate</h2>
<ul><li>Cooling load from the area and the internal and external gains, in kW and in tons of refrigeration.</li><li>Duct size from the flow and the chosen velocity.</li><li>Air changes per hour from the room volume and the required rate.</li><li>Chilled water flow from the coil load and the temperature difference.</li></ul>
'''+F('Load (kW) = area × load per m²\nDuct area A = Q ÷ v, and D = √(4A ÷ π)\nAir changes = Q × 3600 ÷ room volume\nChilled water m³/h = kW ÷ (1.163 × ΔT)')+'''
<h2>Worked example</h2>
<p>A 20 m² office at 100 W/m² needs 2.0 kW, which is 0.57 ton of refrigeration. Moving 0.5 m³/s of air at 5 m/s needs a duct of 0.1 m², which is 357 mm round. A 60 m³ room at 6 air changes an hour needs 360 m³/h. A 10 kW coil with a 5 K difference needs 1.72 m³/h of chilled water.</p>
<h2>How to verify a result</h2>
<ul><li>Check the load per m² against the room type. Offices usually sit near 80 to 120 W/m², and a figure far outside that range needs a second look at the assumptions.</li><li>Check the duct velocity: 4 to 6 m/s is normal for a main run, and above 8 m/s the duct becomes noisy.</li><li>Turn the air change rate back into flow, and the flow back into velocity, to close the loop.</li><li>Check that the chilled water difference of 5 to 7 K gives a flow you can actually pump.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Solar gain through glass, which needs the orientation and shading.</li><li>Fresh air and ventilation requirements from your local code.</li><li>Duct pressure loss and fan selection.</li><li>Latent load and humidity control.</li></ul>
<p>Use the number as a design starting point, then check it against the room and the equipment you are actually installing.</p>'''),
ar=dict(h1='شو بتحسب بتهوية وتكييف المباني وكيف تتحقق من النتيجة',
 title='حسابات التكييف: حمل التبريد ومقطع الدكت وتبديل الهواء | EngiGrid',
 desc='الأرقام الأساسية في التكييف: حمل التبريد من المساحة، ومقطع الدكت من التصريف والسرعة، وتبديل الهواء بالساعة، وتصريف الماء المبرد، مع فحوص يدوية.',
 card='حمل التبريد ومقطع الدكت وتبديل الهواء وتصريف الماء المبرد، مع فحوص يدوية.',
 body='''<p>تصميم التكييف بجاوب على أربع أسئلة بالترتيب: كم حرارة تكسبها الغرفة، وكم هواء لازم يمر ليشيلها، وشو مقطع الدكت، وكم ماء مبرد يغذي الملف. وكل جواب هو مدخل اللي بعده.</p>
<h2>شو بتحسب</h2>
<ul><li>حمل التبريد من المساحة والأحمال الداخلية والخارجية، بالكيلوواط وبالطن تبريد.</li><li>مقطع الدكت من التصريف والسرعة المختارة.</li><li>تبديل الهواء بالساعة من حجم الغرفة والمعدل المطلوب.</li><li>تصريف الماء المبرد من حمل الملف وفرق الحرارة.</li></ul>
'''+F('Load (kW) = area × load per m²\nDuct area A = Q ÷ v, and D = √(4A ÷ π)\nAir changes = Q × 3600 ÷ room volume\nChilled water m³/h = kW ÷ (1.163 × ΔT)')+'''
<h2>مثال محلول</h2>
<p>مكتب 20 م² بحمل 100 واط/م² يحتاج 2.0 kW أي 0.57 طن تبريد. وتحريك 0.5 م³/ث هواء بسرعة 5 م/ث يحتاج دكت 0.1 م² أي 357 مم دائري. وغرفة 60 م³ بستة تبديلات بالساعة تحتاج 360 م³/س. وملف 10 kW بفرق حرارة 5 كلفن يحتاج 1.72 م³/س ماء مبرد.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>قارن الحمل لكل متر مربع بنوع الغرفة: المكاتب عادة بين 80 و120 واط/م²، ورقم بعيد عن هالمجال بيحتاج مراجعة الافتراضات.</li><li>راجع سرعة الدكت: 4 إلى 6 م/ث طبيعية للخط الرئيسي، وفوق 8 م/ث يصير الدكت مزعج الصوت.</li><li>رجّع تبديل الهواء إلى تصريف، والتصريف إلى سرعة، لتغلق الحلقة.</li><li>تأكد أن فرق حرارة الماء المبرد بين 5 و7 كلفن يعطي تصريفاً قابلاً للضخ.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>الكسب الشمسي من الزجاج، ويحتاج اتجاه الواجهة والتظليل.</li><li>متطلبات الهواء النقي والتهوية حسب الكود المحلي.</li><li>فاقد ضغط الدكت واختيار المروحة.</li><li>الحمل الكامن والتحكم بالرطوبة.</li></ul>
<p>خُد الرقم كنقطة بداية للتصميم، ثم راجعه على الغرفة والمعدات اللي رح تركّبها فعلاً.</p>'''))

PENDING['chemical-engineering-calculations']=dict(tool='/chemical',
en=dict(h1='What you calculate in chemical work, and how to check it',
 title='Chemical Engineering Calculations: Velocity, Cv, Residence | EngiGrid',
 desc='The core process numbers: pipe velocity and Reynolds number, valve Cv, residence time and dilution, with a worked example and hand checks.',
 card='Velocity and Reynolds, valve Cv, residence time and dilution, with hand checks.',
 body='''<p>Most process questions are about how fast a fluid moves, how much a valve passes, how long it stays in a vessel, and how far a solution must be diluted. All four are simple arithmetic once the units are consistent.</p>
<h2>What you calculate</h2>
<ul><li>Velocity and Reynolds number from the diameter, the flow and the viscosity. The Reynolds number decides whether the flow is laminar or turbulent.</li><li>Valve Cv from the flow, the pressure drop and the specific gravity.</li><li>Residence time from the vessel volume and the flow.</li><li>Dilution from C1 × V1 = C2 × V2.</li></ul>
'''+F('v = Q ÷ (π × D² ÷ 4)\nRe = ρ × v × D ÷ μ\nCv = Q × √(SG ÷ ΔP)\nτ = V ÷ Q, and C1 × V1 = C2 × V2')+'''
<h2>Worked example</h2>
<p>Water at 10 L/s in a 100 mm pipe runs at 1.273 m/s with a Reynolds number of 127,324, so the flow is turbulent. A valve passing 10 m³/h of water at 1 bar drop needs a Cv of 10. A 5 m³ tank with 10 m³/h through it holds the liquid for 0.5 h, which is 30 minutes. Diluting 200 L of a 10% solution down to 2% gives 1,000 L, so 800 L of water is added.</p>
<h2>How to verify a result</h2>
<ul><li>Close the flow loop: velocity times area must give back the flow you started with.</li><li>Check the Reynolds number against 2,300 and 4,000. Below 2,300 the flow is laminar, and a friction factor from a turbulent formula will be wrong there.</li><li>Check the residence time in the unit that matters to the process, minutes or hours, not seconds.</li><li>For dilution, check the mass balance: the amount of solute before and after must be equal.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Two-phase flow, slurries and non-Newtonian fluids.</li><li>Choked flow and cavitation in valves.</li><li>Mixing quality, which residence time alone does not prove.</li><li>Reaction kinetics and heat balance.</li></ul>
<p>Keep the units consistent and the arithmetic will follow.</p>'''),
ar=dict(h1='شو بتحسب بالهندسة الكيميائية وكيف تتحقق من النتيجة',
 title='حسابات كيميائية: السرعة ورينولدز ومعامل الصمام وزمن المكوث | EngiGrid',
 desc='أرقام العملية الأساسية: سرعة السائل ورقم رينولدز، ومعامل الصمام Cv، وزمن المكوث، والتخفيف، مع مثال محلول وفحوص يدوية.',
 card='السرعة ورينولدز ومعامل الصمام وزمن المكوث والتخفيف، مع فحوص يدوية.',
 body='''<p>معظم أسئلة العمليات عن أربع أشياء: كيف يتحرك السائل وبأي سرعة، وكم يمر صمام، وكم يبقى السائل داخل الوعاء، وقديش لازم نخفف محلولاً. وكلها حساب بسيط لما تكون الوحدات موحّدة.</p>
<h2>شو بتحسب</h2>
<ul><li>السرعة ورقم رينولدز من القطر والتصريف واللزوجة. ورقم رينولدز يحدد إن كان الجريان صفحياً أم مضطرباً.</li><li>معامل الصمام Cv من التصريف وفرق الضغط والكثافة النوعية.</li><li>زمن المكوث من حجم الوعاء والتصريف.</li><li>التخفيف من C1 × V1 = C2 × V2.</li></ul>
'''+F('v = Q ÷ (π × D² ÷ 4)\nRe = ρ × v × D ÷ μ\nCv = Q × √(SG ÷ ΔP)\nτ = V ÷ Q, and C1 × V1 = C2 × V2')+'''
<h2>مثال محلول</h2>
<p>ماء بتصريف 10 لتر/ث في أنبوب 100 مم سرعته 1.273 م/ث ورقم رينولدزه 127,324 أي جريان مضطرب. وصمام يمرر 10 م³/س ماء بفرق ضغط 1 بار يحتاج Cv يساوي 10. وخزان 5 م³ بتصريف 10 م³/س يحتفظ بالسائل 0.5 ساعة أي 30 دقيقة. وتخفيف 200 لتر من محلول 10% إلى 2% يعطي 1,000 لتر، أي نضيف 800 لتر ماء.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>أغلق حلقة التصريف: السرعة × المساحة لازم ترجع لك التصريف اللي بدأت منه.</li><li>قارن رقم رينولدز بـ2,300 و4,000. تحت 2,300 الجريان صفحي، ومعامل احتكاك من صيغة مضطربة يكون غلط هناك.</li><li>حوّل زمن المكوث للوحدة اللي بتفرق بالعملية: دقائق أو ساعات، لا ثواني.</li><li>بالتخفيف، تحقق من توازن المادة: كمية المذاب قبل وبعد لازم تكون متساوية.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>الجريان ثنائي الطور والملاط والسوائل غير النيوتونية.</li><li>الجريان المخنوق والكهفية في الصمامات.</li><li>جودة الخلط، وزمن المكوث وحده ما يثبتها.</li><li>حركية التفاعل والتوازن الحراري.</li></ul>
<p>وحّد الوحدات والحساب بيمشي لحاله.</p>'''))

PENDING['industrial-engineering-calculations']=dict(tool='/industrial',
en=dict(h1='What you calculate in industrial work, and how to check it',
 title='Industrial Calculations: Conveyor Capacity, Takt Time, Silo | EngiGrid',
 desc='The core plant numbers: conveyor capacity in tons per hour, takt time and throughput, and silo volume and capacity, with hand checks.',
 card='Conveyor capacity, takt time and silo volume, with hand checks.',
 body='''<p>Plant work asks how much material a line can move, how often a unit must come off it, and how much stock a silo holds. All three come from a few dimensions and one rate.</p>
<h2>What you calculate</h2>
<ul><li>Conveyor capacity in tons per hour from the material cross-section on the belt, the speed and the bulk density.</li><li>Takt time from the available time and the demand, then the number of stations it implies.</li><li>Silo volume from the cylinder and the cone, then the capacity in tons.</li></ul>
'''+F('Capacity = A × v × ρ\nTakt time = available time ÷ demand\nSilo V = π × r² × h + (π × r² × h_cone) ÷ 3')+'''
<h2>Worked example</h2>
<p>A belt carrying a 0.05 m² cross-section at 1.5 m/s with a bulk density of 0.8 t/m³ moves 0.05 × 1.5 × 0.8 = 0.06 t/s, which is 216 t/h. A shift of 8 hours with a demand of 480 units gives a takt time of 60 seconds per unit. A silo 6 m across with a 10 m cylinder and a 2 m cone holds 301.6 m³, which is 226 t at 0.75 t/m³.</p>
<h2>How to verify a result</h2>
<ul><li>Turn the hourly figure back into a rate per second and compare it with what the belt actually carries.</li><li>Check the takt time against the slowest station. A line cannot run faster than its bottleneck.</li><li>Check the silo in tons against the bulk density, and remember the usable volume is less than the geometric volume.</li><li>Look for a factor of 3.6 between t/h and kg/s, which is the usual place a unit slips.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Belt tension, motor size and incline angle.</li><li>Availability, breakdowns and changeovers, which cut real throughput below the calculated figure.</li><li>Silo wall pressure and discharge behaviour.</li></ul>
<p>Treat the number as a capacity ceiling, then check it against the equipment on the floor.</p>'''),
ar=dict(h1='شو بتحسب بالهندسة الصناعية وكيف تتحقق من النتيجة',
 title='حسابات صناعية: سعة السير وزمن الدورة وحجم الصومعة | EngiGrid',
 desc='أرقام المعمل الأساسية: سعة السير بالطن في الساعة، وزمن الدورة والإنتاجية، وحجم الصومعة وسعتها، مع فحوص يدوية.',
 card='سعة السير وزمن الدورة وحجم الصومعة، مع فحوص يدوية.',
 body='''<p>الشغل الصناعي بيسأل عن تلاتة: قديش مادة بيقدر ينقل الخط، وكل قديش لازم تطلع وحدة، وقديش بتشيل الصومعة. والتلاتة بيجوا من كم قياس ومعدل واحد.</p>
<h2>شو بتحسب</h2>
<ul><li>سعة السير بالطن في الساعة من مقطع المادة على السير وسرعته والكثافة الظاهرية.</li><li>زمن الدورة من الوقت المتاح والطلب، ثم عدد المحطات اللي يفرضه.</li><li>حجم الصومعة من الأسطوانة والمخروط، ثم السعة بالطن.</li></ul>
'''+F('Capacity = A × v × ρ\nTakt time = available time ÷ demand\nSilo V = π × r² × h + (π × r² × h_cone) ÷ 3')+'''
<h2>مثال محلول</h2>
<p>سير مقطع مادته 0.05 م² بسرعة 1.5 م/ث وكثافة ظاهرية 0.8 طن/م³ ينقل 0.05 × 1.5 × 0.8 = 0.06 طن/ث أي 216 طن/س. ووردية 8 ساعات بطلب 480 وحدة تعطي زمن دورة 60 ثانية للوحدة. وصومعة قطرها 6 م بأسطوانة 10 م ومخروط 2 م تشيل 301.6 م³ أي 226 طناً بكثافة 0.75 طن/م³.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>رجّع رقم الساعة إلى معدل بالثانية وقارنه بما يحمله السير فعلاً.</li><li>قارن زمن الدورة بأبطأ محطة. الخط ما بيمشي أسرع من عنق الزجاجة.</li><li>تحقق من سعة الصومعة بالطن مقابل الكثافة الظاهرية، وتذكّر أن الحجم القابل للاستعمال أقل من الحجم الهندسي.</li><li>دور على معامل 3.6 بين طن/س وكلغ/ث، لأنه أكثر مكان تضيع فيه الوحدات.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>شد السير وقدرة المحرك وزاوية الميل.</li><li>الجاهزية والأعطال وتغيير المنتج، وكلها تنزّل الإنتاجية الفعلية تحت الرقم المحسوب.</li><li>ضغط المادة على جدار الصومعة وسلوك التفريغ.</li></ul>
<p>خُد الرقم كسقف للسعة، ثم راجعه على المعدات اللي على الأرض.</p>'''))

PENDING['energy-engineering-calculations']=dict(tool='/energy',
en=dict(h1='What you calculate in energy work, and how to check it',
 title='Energy Calculations: PV Yield, Off-Grid Sizing, Wind, Boiler | EngiGrid',
 desc='The core energy numbers: daily PV production, off-grid panel and battery sizing, wind turbine power and boiler fuel, with hand checks.',
 card='PV yield, off-grid sizing, wind power and boiler fuel, with hand checks.',
 body='''<p>Energy questions usually ask how a supply matches a demand over a day, or how much fuel a load costs. Four numbers cover most of it.</p>
<h2>What you calculate</h2>
<ul><li>Daily PV production from the installed kWp, the equivalent sun hours and a performance ratio.</li><li>An off-grid system from the daily consumption, the days of autonomy and the depth of discharge.</li><li>Wind turbine power from the rotor diameter, the wind speed and a power coefficient.</li><li>Boiler fuel from the steam load, the efficiency and the calorific value.</li></ul>
'''+F('PV kWh/day = kWp × sun hours × PR\nBattery kWh = daily kWh × days ÷ DoD\nWind P = 0.5 × ρ × A × v³ × Cp\nFuel = steam × enthalpy ÷ (efficiency × calorific value)')+'''
<h2>Worked example</h2>
<p>A 5 kWp array at 4.5 equivalent sun hours and a performance ratio of 0.8 gives 18 kWh a day. A load of 10 kWh a day with two days of autonomy at 50% depth of discharge needs 40 kWh of battery, which is 833 Ah at 48 V. A 10 m rotor in 8 m/s wind at a power coefficient of 0.4 gives 9.85 kW. A boiler making 1,000 kg/h of steam at 2,700 kJ/kg, 85% efficient, on fuel of 42,700 kJ/kg burns 74.4 kg/h.</p>
<h2>How to verify a result</h2>
<ul><li>Compare the daily kWh with the array size. Roughly 3 to 5 kWh per kWp per day fits most sunny sites.</li><li>Check the battery in both kWh and Ah, because the amp-hour figure depends on the system voltage.</li><li>Remember that wind power rises with the cube of the speed: a 10% error in speed is a 33% error in power.</li><li>Check the fuel figure against the boiler rating, not the steam load alone.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Shading, soiling and temperature losses on the array.</li><li>Battery chemistry, cycle life and ageing.</li><li>Wind turbulence, tower height and the site wind distribution.</li><li>Flue losses and condensate recovery.</li></ul>
<p>Design on the conservative side, then measure the real output for a month.</p>'''),
ar=dict(h1='شو بتحسب بالطاقة وكيف تتحقق من النتيجة',
 title='حسابات الطاقة: إنتاج الألواح والمنظومة المستقلة والريح والوقود | EngiGrid',
 desc='أرقام الطاقة الأساسية: الإنتاج اليومي للألواح، وتحجيم المنظومة المستقلة، وقدرة توربين الريح، ووقود المرجل، مع فحوص يدوية.',
 card='إنتاج الألواح والمنظومة المستقلة والريح ووقود المرجل، مع فحوص يدوية.',
 body='''<p>أسئلة الطاقة غالباً عن مطابقة تغذية مع طلب على مدى يوم، أو عن كلفة الوقود لحمل معين. وأربعة أرقام بتغطي معظمها.</p>
<h2>شو بتحسب</h2>
<ul><li>الإنتاج اليومي للألواح من القدرة المركّبة وساعات الشمس المكافئة ومعامل الأداء.</li><li>المنظومة المستقلة من الاستهلاك اليومي وأيام الاستقلال وعمق التفريغ.</li><li>قدرة توربين الريح من قطر الريشة وسرعة الريح ومعامل القدرة.</li><li>وقود المرجل من حمل البخار والكفاءة والقيمة الحرارية.</li></ul>
'''+F('PV kWh/day = kWp × sun hours × PR\nBattery kWh = daily kWh × days ÷ DoD\nWind P = 0.5 × ρ × A × v³ × Cp\nFuel = steam × enthalpy ÷ (efficiency × calorific value)')+'''
<h2>مثال محلول</h2>
<p>منظومة 5 kWp عند 4.5 ساعة شمس مكافئة ومعامل أداء 0.8 تعطي 18 kWh يومياً. وحمل 10 kWh يومياً باستقلال يومين وعمق تفريغ 50% يحتاج 40 kWh بطاريات أي 833 أمبير·ساعة على 48 فولت. وتوربين قطر ريشه 10 م بريح 8 م/ث ومعامل قدرة 0.4 يعطي 9.85 kW. ومرجل ينتج 1,000 كغ/س بخار عند 2,700 kJ/kg بكفاءة 85% ووقود 42,700 kJ/kg يحرق 74.4 كغ/س.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>قارن الإنتاج اليومي بحجم المنظومة: 3 إلى 5 kWh لكل kWp يومياً تقريب معقول لمعظم المواقع المشمسة.</li><li>تحقق من البطارية بالـkWh وبالـAh معاً، لأن رقم الأمبير·ساعة يعتمد على جهد المنظومة.</li><li>تذكّر أن قدرة الريح تتناسب مع مكعب السرعة: خطأ 10% بالسرعة يعني خطأ 33% بالقدرة.</li><li>قارن رقم الوقود بقدرة المرجل، لا بحمل البخار وحده.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>التظليل والغبار وفواقد الحرارة على الألواح.</li><li>نوع البطارية وعمر الدورات وتقادمها.</li><li>اضطراب الريح وارتفاع البرج وتوزيع سرعات الموقع.</li><li>فواقد المدخنة واسترجاع المكثفات.</li></ul>
<p>صمّم على الجانب الحذر، ثم قِس الإنتاج الحقيقي لشهر.</p>'''))

PENDING['materials-engineering-calculations']=dict(tool='/materials',
en=dict(h1='What you calculate in materials and structures, and how to check it',
 title='Materials Calculations: Steel Weight, Expansion, Stress, Deflection | EngiGrid',
 desc='The core structural numbers: steel weight per metre, thermal expansion, stress and safety factor, and beam deflection, with hand checks.',
 card='Steel weight, thermal expansion, stress and beam deflection, with hand checks.',
 body='''<p>Structural checks come in two kinds: how much material there is, and whether it can carry what is asked of it. The first is arithmetic, the second needs a limit to compare against.</p>
<h2>What you calculate</h2>
<ul><li>Weight per metre of a steel section from its area and the density of steel, 7,850 kg/m³.</li><li>Thermal expansion from the length, the coefficient of expansion and the temperature change.</li><li>Stress from the load and the area, then the safety factor against the allowable stress.</li><li>The maximum deflection of a beam under a uniform or a point load.</li></ul>
'''+F('Weight = A × 7850 kg/m³\nΔL = L × α × ΔT\nσ = F ÷ A, and FoS = allowable ÷ σ\nδ = 5 × w × L⁴ ÷ (384 × E × I)  (uniform load)')+'''
<h2>Worked example</h2>
<p>A section with an area of 0.005 m² weighs 39.25 kg/m, so 6 m of it is 235.5 kg. A 30 m steel run with α = 12 × 10⁻⁶ per K and a 40 K change grows 14.4 mm. A 50 kN load on 500 mm² gives 100 MPa. A simply supported 6 m beam under 10 kN/m, with E = 200 GPa and I = 5 × 10⁻⁶ m⁴, sags 0.169 mm.</p>
<h2>How to verify a result</h2>
<ul><li>Check the weight against a steel table for the same section. The two should agree within a few percent.</li><li>Check the units of the expansion in millimetres, which is where a factor of 1,000 usually goes missing.</li><li>Compare the stress with the yield strength and with the code's allowable, and keep the safety factor explicit.</li><li>Check the deflection against a span limit such as L/250, because a beam can pass the stress check and still look or feel wrong.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Buckling, torsion and combined loading.</li><li>Welds, bolts and connections.</li><li>Fatigue, fire and corrosion allowance.</li><li>Load combinations, which your code defines.</li></ul>
<p>These are checks on one member, not a substitute for a full design.</p>'''),
ar=dict(h1='شو بتحسب بالمواد والإنشاء وكيف تتحقق من النتيجة',
 title='حسابات المواد: وزن القطاع والتمدد والإجهاد والانحراف | EngiGrid',
 desc='أرقام الإنشاء الأساسية: وزن المتر الطولي من الفولاذ، والتمدد الحراري، والإجهاد ومعامل الأمان، وانحراف الجائز، مع فحوص يدوية.',
 card='وزن القطاع والتمدد والإجهاد وانحراف الجائز، مع فحوص يدوية.',
 body='''<p>فحوص الإنشاء نوعين: قديش في مادة، وهل بتتحمل اللي مطلوب منها. الأول حساب، والتاني بيحتاج حد تقارن فيه.</p>
<h2>شو بتحسب</h2>
<ul><li>وزن المتر الطولي من قطاع فولاذي من مساحته وكثافة الفولاذ 7,850 كغ/م³.</li><li>التمدد الحراري من الطول ومعامل التمدد وفرق الحرارة.</li><li>الإجهاد من الحمل والمساحة، ثم معامل الأمان مقابل الإجهاد المسموح.</li><li>أقصى انحراف لجائز تحت حمل منتظم أو مركّز.</li></ul>
'''+F('Weight = A × 7850 kg/m³\nΔL = L × α × ΔT\nσ = F ÷ A, and FoS = allowable ÷ σ\nδ = 5 × w × L⁴ ÷ (384 × E × I)')+'''
<h2>مثال محلول</h2>
<p>قطاع مساحته 0.005 م² وزنه 39.25 كغ/م، فستة أمتار منه 235.5 كغ. ومسار فولاذي 30 م بمعامل تمدد 12 × 10⁻⁶ لكل كلفن وفرق 40 كلفن يتمدد 14.4 مم. وحمل 50 كيلونيوتن على 500 مم² يعطي إجهاداً 100 ميغاباسكال. وجائز بسيط 6 م بحمل 10 كيلونيوتن/م وE = 200 غيغاباسكال وI = 5 × 10⁻⁶ م⁴ ينحرف 0.169 مم.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>قارن الوزن بجدول فولاذي لنفس القطاع، ولازم يتفقوا ضمن نسبة قليلة.</li><li>تحقق من وحدة التمدد بالمليمتر، وهنا غالباً يضيع معامل 1,000.</li><li>قارن الإجهاد بمقاومة الخضوع وبالمسموح في الكود، وأظهر معامل الأمان صريحاً.</li><li>قارن الانحراف بحد مثل L/250، لأن الجائز ممكن ينجح بفحص الإجهاد ويظل شكله أو إحساسه غلط.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>الانبعاج والالتواء والأحمال المركبة.</li><li>اللحام والبراغي والوصلات.</li><li>الإجهاد المتكرر والحريق وبدل التآكل.</li><li>تركيبات الأحمال، وهي يحددها الكود عندك.</li></ul>
<p>هذه فحوص لعنصر واحد، وليست بديلاً عن تصميم كامل.</p>'''))

PENDING['environmental-engineering-calculations']=dict(tool='/environmental',
en=dict(h1='What you calculate in environmental work, and how to check it',
 title='Environmental Calculations: BOD Load, Runoff, ppm to mg/m3 | EngiGrid',
 desc='The core environmental numbers: BOD load and population equivalent, stormwater runoff with the rational method, and ppm to mg/m3 conversion, with hand checks.',
 card='BOD load, stormwater runoff and ppm conversion, with hand checks.',
 body='''<p>Environmental numbers usually turn a concentration into a mass, or a rainfall into a flow. The arithmetic is short, but the units decide whether the answer is right.</p>
<h2>What you calculate</h2>
<ul><li>BOD or COD load in kg per day from the flow and the concentration, then the population equivalent.</li><li>Stormwater runoff with the rational method, from the runoff coefficient, the rainfall intensity and the area.</li><li>Gas concentration between ppm and mg/m³, using the molecular weight and the molar volume.</li></ul>
'''+F('Load (kg/day) = flow (m³/day) × concentration (mg/L) ÷ 1000\nQ (m³/s) = 0.00278 × C × i (mm/h) × A (ha)\nmg/m³ = ppm × MW ÷ 24.45  (at 25 °C, 1 atm)')+'''
<h2>Worked example</h2>
<p>1,000 m³ a day at 250 mg/L carries 250 kg of BOD a day, which at 60 g per person a day is about 4,167 people. A 0.5 ha car park with a runoff coefficient of 0.9 under 50 mm/h gives 0.0626 m³/s, which is 62.6 L/s. 100 ppm of sulphur dioxide, molecular weight 64, is 261.8 mg/m³.</p>
<h2>How to verify a result</h2>
<ul><li>Check the load in kg per day against the flow in m³ per day. A result in grams means a factor of 1,000 went missing.</li><li>Check the runoff against the rainfall: the runoff cannot exceed the rainfall volume falling on the area.</li><li>Use the right molar volume for the temperature. 24.45 L is at 25 °C, and 22.4 L is at 0 °C.</li><li>Compare the population equivalent with the size of the actual community, as a sanity check.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Treatment performance and effluent limits.</li><li>Pipe and channel hydraulics for the runoff.</li><li>Stack testing, dispersion and odour.</li><li>Sampling and laboratory error.</li></ul>
<p>Check the unit before the number. Most environmental errors live there.</p>'''),
ar=dict(h1='شو بتحسب بالهندسة البيئية وكيف تتحقق من النتيجة',
 title='حسابات بيئية: حمل BOD وجريان الأمطار وتحويل ppm | EngiGrid',
 desc='أرقام البيئة الأساسية: حمل BOD والمكافئ السكاني، وجريان مياه الأمطار بالطريقة العقلانية، وتحويل ppm إلى mg/m³، مع فحوص يدوية.',
 card='حمل BOD وجريان الأمطار وتحويل التراكيز، مع فحوص يدوية.',
 body='''<p>أرقام البيئة غالباً بتحوّل تركيزاً إلى كتلة، أو مطراً إلى تصريف. والحساب قصير، بس الوحدات هي اللي بتحدد إذا الجواب صح.</p>
<h2>شو بتحسب</h2>
<ul><li>حمل BOD أو COD بالكيلوغرام في اليوم من التصريف والتركيز، ثم المكافئ السكاني.</li><li>جريان مياه الأمطار بالطريقة العقلانية من معامل الجريان وشدة المطر والمساحة.</li><li>تركيز الغاز بين ppm وmg/m³ باستخدام الوزن الجزيئي والحجم المولي.</li></ul>
'''+F('Load (kg/day) = flow (m³/day) × concentration (mg/L) ÷ 1000\nQ (m³/s) = 0.00278 × C × i (mm/h) × A (ha)\nmg/m³ = ppm × MW ÷ 24.45')+'''
<h2>مثال محلول</h2>
<p>1,000 م³ يومياً بتركيز 250 mg/L تحمل 250 كغ BOD يومياً، أي نحو 4,167 شخصاً بمعدل 60 غراماً للشخص يومياً. وموقف سيارات 0.5 هكتار بمعامل جريان 0.9 تحت مطر 50 مم/س يعطي 0.0626 م³/ث أي 62.6 لتر/ث. و100 ppm من ثاني أكسيد الكبريت بوزن جزيئي 64 تساوي 261.8 mg/m³.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>تحقق من الحمل بالكيلوغرام يومياً مقابل التصريف بالمتر المكعب يومياً. جواب بالغرامات يعني ضاع معامل 1,000.</li><li>قارن الجريان بالمطر: الجريان ما بيقدر يتجاوز حجم المطر الساقط على المساحة.</li><li>استخدم الحجم المولي الصحيح للحرارة: 24.45 لتر عند 25 مئوية، و22.4 لتر عند صفر.</li><li>قارن المكافئ السكاني بحجم التجمع الفعلي كفحص منطقي.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>أداء المعالجة وحدود الطرح.</li><li>هيدروليك الأنابيب والقنوات للجريان.</li><li>قياس المداخن والانتشار والروائح.</li><li>أخذ العينات وخطأ المختبر.</li></ul>
<p>تحقق من الوحدة قبل الرقم. معظم أخطاء البيئة هناك.</p>'''))

PENDING['architectural-engineering-calculations']=dict(tool='/architectural',
en=dict(h1='What you calculate in architectural work, and how to check it',
 title='Architectural Calculations: FAR, Ramp Slope, RT60, Paint | EngiGrid',
 desc='The core architectural numbers: floor area ratio and coverage, ramp slope against the 1:12 limit, room reverberation time and paint quantity, with hand checks.',
 card='FAR and coverage, ramp slope, reverberation time and paint, with hand checks.',
 body='''<p>Architectural numbers mostly come from rules and from geometry: how much you may build, how steep a ramp may be, how long sound lasts in a room, and how much paint a wall takes.</p>
<h2>What you calculate</h2>
<ul><li>Floor area ratio and site coverage from the plot area and what is built on it.</li><li>Ramp slope as a percentage, a ratio and an angle, checked against the usual 1:12 limit.</li><li>Reverberation time from the room volume and its total absorption.</li><li>Paint quantity from the wall area, the number of coats and the coverage per litre.</li></ul>
'''+F('FAR = total floor area ÷ plot area\nSlope % = rise ÷ run × 100\nRT60 = 0.161 × V ÷ A\nPaint (L) = area × coats ÷ coverage per litre')+'''
<h2>Worked example</h2>
<p>A 1,000 m² plot with 3,000 m² built has a floor area ratio of 3.0, and covering 400 m² is 40% coverage. A ramp rising 0.6 m over 7.2 m is 8.33%, which is 1:12 and 4.76 degrees, exactly at the usual limit. A room of 240 m³ with 30 m² of absorption has a reverberation time of 1.29 s. 200 m² of wall in two coats at 10 m² per litre needs 40 L.</p>
<h2>How to verify a result</h2>
<ul><li>Check the floor area ratio against the zoning limit for the plot, and the coverage separately, because a project can pass one and fail the other.</li><li>Turn the slope back into rise over run and compare it with the code limit before accepting it.</li><li>Check the reverberation time against the room's use. Speech rooms want a shorter time than halls.</li><li>Check the paint against the number of coats and the surface, since a porous surface takes more.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Setbacks, heights and other zoning rules.</li><li>Accessibility requirements other than the ramp gradient.</li><li>Sound absorption coefficients for your actual materials.</li><li>Primer, waste and surface preparation.</li></ul>
<p>These are checks, not a substitute for the code that governs the site.</p>'''),
ar=dict(h1='شو بتحسب بالهندسة المعمارية وكيف تتحقق من النتيجة',
 title='حسابات معمارية: معامل البناء وميل المنحدر وزمن الصدى والدهان | EngiGrid',
 desc='أرقام العمارة الأساسية: معامل البناء والتغطية، وميل المنحدر مقابل حد 1:12، وزمن الصدى في الغرفة، وكمية الدهان، مع فحوص يدوية.',
 card='معامل البناء وميل المنحدر وزمن الصدى والدهان، مع فحوص يدوية.',
 body='''<p>أرقام العمارة أغلبها من الأنظمة ومن الهندسة: قديش مسموح تبني، وقديش مسموح يكون ميل المنحدر، وقديش بيدوم الصوت بالغرفة، وقديش الدهان بياخد الحيط.</p>
<h2>شو بتحسب</h2>
<ul><li>معامل البناء ونسبة التغطية من مساحة الأرض وما بُني عليها.</li><li>ميل المنحدر كنسبة مئوية ونسبة ودرجة، مع التحقق من حد 1:12 المعتاد.</li><li>زمن الصدى من حجم الغرفة ومجموع الامتصاص فيها.</li><li>كمية الدهان من مساحة الجدران وعدد الأوجه والتغطية لكل لتر.</li></ul>
'''+F('FAR = total floor area ÷ plot area\nSlope % = rise ÷ run × 100\nRT60 = 0.161 × V ÷ A\nPaint (L) = area × coats ÷ coverage per litre')+'''
<h2>مثال محلول</h2>
<p>أرض 1,000 م² ببناء 3,000 م² معامل بنائها 3.0، وتغطية 400 م² تعني تغطية 40%. ومنحدر يرتفع 0.6 م على 7.2 م ميله 8.33% أي 1:12 و4.76 درجة، وهو عند الحد المعتاد تماماً. وغرفة 240 م³ بامتصاص 30 م² زمن صداها 1.29 ثانية. و200 م² جدران بوجهين وتغطية 10 م² للتر تحتاج 40 لتراً.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>قارن معامل البناء بحد التنظيم للأرض، والتغطية على حدة، لأن المشروع ممكن ينجح بواحد ويفشل بالتاني.</li><li>رجّع الميل إلى ارتفاع على مسافة وقارنه بحد الكود قبل ما تقبله.</li><li>قارن زمن الصدى باستعمال الغرفة: غرف الكلام بدها زمن أقصر من القاعات.</li><li>راجع الدهان مقابل عدد الأوجه ونوع السطح، لأن السطح المسامي بياخد أكثر.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>الارتدادات والارتفاعات وباقي أنظمة التنظيم.</li><li>متطلبات الوصول غير ميل المنحدر.</li><li>معاملات امتصاص الصوت لموادك الفعلية.</li><li>البرايمر والهدر وتحضير السطح.</li></ul>
<p>هذه فحوص، وليست بديلاً عن الكود اللي بيحكم الموقع.</p>'''))
