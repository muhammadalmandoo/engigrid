# Articles for /articles/<slug>. Body is plain HTML per language (not in i18n.js). Numbers come from the tested calculators (calc.js).
# slug -> dict(tool=path of the matching calculator, en/ar = dict(h1, title, desc, card, body))
def F(s): return '<div class="formula" dir="ltr" style="white-space:pre-line;text-align:left">'+s+'</div>'
def CTA(href,txt): return f'<p><a class="btn" href="{href}">{txt}</a></p>'

ARTICLES={}

ARTICLES['asphalt-quantity']=dict(tool='/asphalt',
en=dict(h1='How to calculate asphalt quantity for a road',
 title='How to Calculate Asphalt Quantity (Volume and Tons) | EngiGrid',
 desc='Step by step: area, volume, tons and waste for an asphalt layer, with a worked example. Includes typical density and common mistakes.',
 card='Area, volume, tons and waste for an asphalt layer, with a worked example.',
 body='''<p>Asphalt is ordered in tons, but the design gives you length, width and thickness. The job is to turn one into the other without losing a truck load to a wrong unit.</p>
<h2>The steps</h2>
<ol><li>Area (m²) = length × width.</li><li>Volume (m³) = area × thickness. Thickness is in meters, so divide centimeters by 100.</li><li>Add waste to the volume. Waste covers uneven base, edges and leftovers. Many jobs use 3 to 8 percent.</li><li>Weight (tons) = volume × density.</li></ol>
'''+F('Volume = L × W × (thickness in cm ÷ 100)\nTons = Volume × (1 + waste) × density')+'''
<p>For compacted asphalt mix, 2.35 t/m³ is a typical density. Use the number from your mix design if you have it.</p>
<h2>Worked example</h2>
<p>A road section is 500 m long, 7 m wide, with a 5 cm wearing course and 5% waste.</p>
<ul><li>Area = 500 × 7 = 3,500 m²</li><li>Volume = 3,500 × 0.05 = 175 m³</li><li>With 5% waste = 183.75 m³</li><li>Tons = 183.75 × 2.35 = 431.8 t (411.25 t with no waste)</li></ul>
<h2>Common mistakes</h2>
<ul><li>Using centimeters as if they were meters. 5 cm is 0.05 m.</li><li>Using loose density. Order by compacted density, but remember trucks deliver loose mix, so confirm with your supplier.</li><li>Forgetting the layer on shoulders, turning lanes or junction areas.</li><li>One thickness for several layers. Calculate each layer on its own.</li></ul>
<p>The numbers above come from the same code as the calculator, so you can check them there.</p>'''),
ar=dict(h1='كيف تحسب كمية الإسفلت لطريق',
 title='كيف تحسب كمية الإسفلت (الحجم والأطنان) | EngiGrid',
 desc='خطوة بخطوة: المساحة والحجم والأطنان والهدر لطبقة إسفلت، مع مثال محلول. فيه الكثافة المعتادة والأخطاء الشائعة.',
 card='المساحة والحجم والأطنان والهدر لطبقة إسفلت، مع مثال محلول.',
 body='''<p>يُطلب الإسفلت بالأطنان، لكن التصميم يعطيك الطول والعرض والسماكة. المطلوب هو التحويل من الأول إلى الثاني دون أن تخسر حمولة شاحنة بسبب وحدة خاطئة.</p>
<h2>الخطوات</h2>
<ol><li>المساحة (م²) = الطول × العرض.</li><li>الحجم (م³) = المساحة × السماكة. السماكة بالمتر، فاقسم السنتيمترات على 100.</li><li>أضف الهدر إلى الحجم. يغطي الهدر القاعدة غير المستوية والأطراف والبقايا. كثير من الأعمال تستخدم من 3 إلى 8 بالمئة.</li><li>الوزن (طن) = الحجم × الكثافة.</li></ol>
'''+F('Volume = L × W × (t ÷ 100)\nTons = Volume × (1 + waste) × density')+'''
<p>حيث L الطول وW العرض وt السماكة بالسنتيمتر. للخلطة الإسفلتية المدموكة، تعتبر 2.35 طن/م³ كثافة نموذجية. استخدم الرقم من تصميم الخلطة إن كان عندك.</p>
<h2>مثال محلول</h2>
<p>مقطع طريق طوله 500 م وعرضه 7 م، بطبقة سطحية سماكتها 5 سم وهدر 5%.</p>
<ul><li>المساحة = 500 × 7 = 3,500 م²</li><li>الحجم = 3,500 × 0.05 = 175 م³</li><li>مع هدر 5% = 183.75 م³</li><li>الأطنان = 183.75 × 2.35 = 431.8 طن (411.25 طن بدون هدر)</li></ul>
<h2>أخطاء شائعة</h2>
<ul><li>استخدام السنتيمترات كأنها أمتار. الـ 5 سم تساوي 0.05 م.</li><li>استخدام الكثافة المفكوكة. اطلب بالكثافة المدموكة، لكن تذكّر أن الشاحنات تسلّم خلطة مفكوكة، فتأكد من المورّد.</li><li>نسيان الطبقة على الأكتاف وحارات الدوران والتقاطعات.</li><li>سماكة واحدة لعدة طبقات. احسب كل طبقة وحدها.</li></ul>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك.</p>'''))

ARTICLES['rebar-weight']=dict(tool='/rebar',
en=dict(h1='Rebar weight formula and table',
 title='Rebar Weight Formula and Table (kg per meter) | EngiGrid',
 desc='Weight of reinforcement bars: the d²/162 rule, the exact formula, a kg per meter table for common diameters, and a worked example.',
 card='The weight formula, a kg per meter table and a worked example.',
 body='''<p>To order or price reinforcement you need the weight per meter of each diameter. You do not need a table if you remember one rule.</p>
<h2>The formula</h2>
<p>Steel weighs about 7,850 kg/m³. A round bar of diameter d (mm) has area π × d² ÷ 4 mm². So:</p>
'''+F('Weight per meter (kg/m) = π × d² ÷ 4 × 7850 ÷ 1,000,000\nQuick rule: kg/m ≈ d² ÷ 162')+'''
<h2>Weight per meter</h2>
<table class="art"><tr><th>Diameter (mm)</th><th>kg per meter</th></tr><tr><td>8</td><td>0.395</td></tr><tr><td>10</td><td>0.617</td></tr><tr><td>12</td><td>0.888</td></tr><tr><td>14</td><td>1.208</td></tr><tr><td>16</td><td>1.578</td></tr><tr><td>20</td><td>2.466</td></tr><tr><td>25</td><td>3.853</td></tr><tr><td>32</td><td>6.313</td></tr></table>
<h2>Worked example</h2>
<p>100 bars of 16 mm, each 12 m long, with 5% waste.</p>
<ul><li>Total length = 100 × 12 = 1,200 m</li><li>Weight = 1,200 × 1.578 = 1,894.0 kg</li><li>With 5% waste = 1,988.7 kg (about 1.99 t)</li></ul>
<h2>Things to watch</h2>
<ul><li>The length must include laps, hooks and bends. A bar in the drawing is longer than the member it sits in.</li><li>Mills allow a small weight tolerance, so real weight can differ by a few percent. Check the delivery against the mill certificate.</li><li>Ribs add a little weight, but the standard values above already match commercial bars closely.</li></ul>'''),
ar=dict(h1='قانون وزن حديد التسليح وجدوله',
 title='قانون وزن حديد التسليح وجدول الكيلوغرام لكل متر | EngiGrid',
 desc='وزن قضبان التسليح: قاعدة ق²/162 والصيغة الدقيقة وجدول كغ/م للأقطار الشائعة ومثال محلول.',
 card='صيغة الوزن وجدول كغ/م ومثال محلول.',
 body='''<p>لتطلب حديد التسليح أو تسعّره تحتاج وزن المتر لكل قطر. ولا تحتاج جدولاً إذا حفظت قاعدة واحدة.</p>
<h2>الصيغة</h2>
<p>يزن الفولاذ نحو 7,850 كغ/م³. مساحة القضيب المستدير بقطر ق (مم) هي π × ق² ÷ 4 مم². فيكون:</p>
'''+F('kg/m = π × d² ÷ 4 × 7850 ÷ 1,000,000\nQuick rule: kg/m ≈ d² ÷ 162')+'<p>حيث d القطر بالمليمتر.</p>'+'''
<h2>وزن المتر</h2>
<table class="art"><tr><th>القطر (مم)</th><th>كغ لكل متر</th></tr><tr><td>8</td><td>0.395</td></tr><tr><td>10</td><td>0.617</td></tr><tr><td>12</td><td>0.888</td></tr><tr><td>14</td><td>1.208</td></tr><tr><td>16</td><td>1.578</td></tr><tr><td>20</td><td>2.466</td></tr><tr><td>25</td><td>3.853</td></tr><tr><td>32</td><td>6.313</td></tr></table>
<h2>مثال محلول</h2>
<p>100 قضيب قطر 16 مم، طول كل منها 12 م، مع هدر 5%.</p>
<ul><li>الطول الكلي = 100 × 12 = 1,200 م</li><li>الوزن = 1,200 × 1.578 = 1,894.0 كغ</li><li>مع هدر 5% = 1,988.7 كغ (نحو 1.99 طن)</li></ul>
<h2>انتبه إلى</h2>
<ul><li>يجب أن يشمل الطول التراكبات والخطافات والثنيات. القضيب في المخطط أطول من العنصر الذي يوضع فيه.</li><li>تسمح المصانع بتفاوت صغير في الوزن، فقد يختلف الوزن الفعلي بنسبة قليلة. قارن التسليم مع شهادة المصنع.</li><li>الأضلاع تزيد الوزن قليلاً، لكن القيم أعلاه قريبة جداً من الأسياخ التجارية.</li></ul>'''))

ARTICLES['cut-and-fill']=dict(tool='/earthwork',
en=dict(h1='Cut and fill from cross-sections: the average end area method',
 title='Cut and Fill from Cross-Sections (Average End Area Method) | EngiGrid',
 desc='How to get earthwork volumes from cross-section areas with the average end area method, with a worked example and its limits.',
 card='Earthwork volumes from cross-section areas, with a worked example.',
 body='''<p>For roads and channels you usually get an area of cut and an area of fill at each station. The volume between two stations comes from those areas and the distance between them.</p>
<h2>The method</h2>
'''+F('Volume between two sections = (A1 + A2) ÷ 2 × distance')+'''
<p>Do this for every pair of neighbouring stations. Add the cut volumes together and the fill volumes together. Never net cut against fill inside one section's area before you start.</p>
<h2>Worked example</h2>
<p>Stations at 0, 20 and 40 m. Cut areas are 12, 18 and 10 m². Fill areas are 0, 3 and 8 m².</p>
<ul><li>Cut 0 to 20 m: (12 + 18) ÷ 2 × 20 = 300 m³</li><li>Cut 20 to 40 m: (18 + 10) ÷ 2 × 20 = 280 m³</li><li>Total cut = 580 m³</li><li>Fill 0 to 20 m: (0 + 3) ÷ 2 × 20 = 30 m³</li><li>Fill 20 to 40 m: (3 + 8) ÷ 2 × 20 = 110 m³</li><li>Total fill = 140 m³</li><li>Net = 580 - 140 = 440 m³ of cut, so there is surplus to haul away or spoil.</li></ul>
<h2>Limits</h2>
<ul><li>The average end area method over-estimates a little when the two areas are very different. The prismoidal formula is more exact, and the calculator does not use it.</li><li>The result is bank volume. Soil swells when excavated and shrinks when compacted, so apply swell and shrinkage factors for hauling and for fill needs.</li><li>Close stations give better answers on curves and on changing terrain.</li></ul>'''),
ar=dict(h1='الحفر والردم من المقاطع العرضية: طريقة متوسط المساحات الطرفية',
 title='الحفر والردم من المقاطع العرضية (متوسط المساحات الطرفية) | EngiGrid',
 desc='كيف تحصل على كميات الأعمال الترابية من مساحات المقاطع العرضية بطريقة متوسط المساحات الطرفية، مع مثال محلول وحدودها.',
 card='كميات الأعمال الترابية من مساحات المقاطع، مع مثال محلول.',
 body='''<p>في الطرق والقنوات تحصل عادة على مساحة حفر ومساحة ردم عند كل محطة. ويُحسب الحجم بين محطتين من هاتين المساحتين والمسافة بينهما.</p>
<h2>الطريقة</h2>
'''+F('V = (A1 + A2) ÷ 2 × D')+'''
<p>حيث V الحجم وA1 وA2 مساحتا المقطعين وD المسافة بينهما. افعل ذلك لكل زوج من المحطات المتجاورة. اجمع أحجام الحفر مع بعضها وأحجام الردم مع بعضها. لا تطرح الحفر من الردم داخل مساحة المقطع الواحد قبل أن تبدأ.</p>
<h2>مثال محلول</h2>
<p>محطات عند 0 و20 و40 م. مساحات الحفر 12 و18 و10 م². ومساحات الردم 0 و3 و8 م².</p>
<ul><li>حفر من 0 إلى 20 م: (12 + 18) ÷ 2 × 20 = 300 م³</li><li>حفر من 20 إلى 40 م: (18 + 10) ÷ 2 × 20 = 280 م³</li><li>مجموع الحفر = 580 م³</li><li>ردم من 0 إلى 20 م: (0 + 3) ÷ 2 × 20 = 30 م³</li><li>ردم من 20 إلى 40 م: (3 + 8) ÷ 2 × 20 = 110 م³</li><li>مجموع الردم = 140 م³</li><li>الصافي = 580 - 140 = 440 م³ حفر، أي يوجد فائض يُرحَّل أو يُتخلص منه.</li></ul>
<h2>الحدود</h2>
<ul><li>تبالغ طريقة متوسط المساحات الطرفية قليلاً عندما تكون المساحتان مختلفتين كثيراً. الصيغة المنشورية أدق، والحاسبة لا تستخدمها.</li><li>النتيجة حجم في الموقع الطبيعي. تنتفش التربة عند الحفر وتنكمش عند الدمك، فطبّق معاملات الانتفاش والانكماش للترحيل ولاحتياج الردم.</li><li>المحطات المتقاربة تعطي نتائج أفضل في المنحنيات والأرض المتغيرة.</li></ul>'''))

ARTICLES['voltage-drop-cable-size']=dict(tool='/voltage-drop',
en=dict(h1='Voltage drop and cable size explained',
 title='Voltage Drop and Cable Size Explained, with an Example | EngiGrid',
 desc='What voltage drop is, how to calculate it for single and three phase cables, and how to pick the smallest cable size for a drop limit.',
 card='What voltage drop is and how to pick the smallest cable size, with an example.',
 body='''<p>A cable has resistance, so some voltage is lost along it when current flows. Too much drop makes motors run hot, lights dim and equipment trip. Limits of 3% for lighting and 5% for other loads are common, but your local code decides.</p>
<h2>The formula</h2>
'''+F('Drop = k × I × L × (R × cos φ + X × sin φ)\nk = √3 (three phase) or 2 (single phase)\nR = ρ ÷ S per meter, X = reactance per meter\nDrop % = Drop ÷ supply voltage × 100')+'''
<p>I is the current in amps, L the one-way length in meters, S the cross-section in mm². ρ is the resistivity: 0.0225 Ω·mm²/m for copper and 0.036 for aluminium at about 70 °C. The calculator uses 0.08 Ω/km for reactance, a typical value for cables.</p>
<h2>Worked example</h2>
<p>Three-phase, 400 V, copper, 35 mm², 100 m, 100 A, power factor 0.9.</p>
<ul><li>Drop = 10.63 V</li><li>Drop % = 10.63 ÷ 400 = 2.66%</li><li>Voltage at the load = 389.4 V</li></ul>
<p>That passes a 3% limit. For a 2% limit the smallest standard size is 50 mm².</p>
<h2>What this does not check</h2>
<ul><li>Current capacity. A cable can pass the voltage drop test and still overheat. Check the ampacity for your installation method, grouping and temperature.</li><li>Short-circuit withstand and protection settings.</li><li>Start-up current of motors, which causes a bigger temporary drop.</li></ul>'''),
ar=dict(h1='هبوط الجهد وقطر الكبل: شرح ومثال',
 title='هبوط الجهد واختيار مقطع الكبل: شرح ومثال | EngiGrid',
 desc='ما هو هبوط الجهد، وكيف تحسبه للكبلات أحادية وثلاثية الطور، وكيف تختار أصغر مقطع كبل لحد معين.',
 card='ما هو هبوط الجهد وكيف تختار أصغر مقطع كبل، مع مثال.',
 body='''<p>للكبل مقاومة، فيضيع جزء من الجهد على طوله عند مرور التيار. الهبوط الكبير يسخّن المحركات ويُضعف الإنارة ويفصل الأجهزة. الحدود 3% للإنارة و5% لباقي الأحمال شائعة، لكن الكود المحلي عندك هو الذي يقرر.</p>
<h2>الصيغة</h2>
'''+F('Drop = k × I × L × (R × cos φ + X × sin φ)\nk = √3 (3-phase) or 2 (1-phase)\nR = ρ ÷ S per meter, X = reactance per meter\nDrop % = Drop ÷ V × 100')+'''
<p>k يساوي √3 للنظام ثلاثي الطور و2 للأحادي، وV جهد التغذية. I التيار بالأمبير، وL الطول في اتجاه واحد بالمتر، وS المقطع بالمم². وρ المقاومية: 0.0225 أوم·مم²/م للنحاس و0.036 للألمنيوم عند نحو 70 °م. تستخدم الحاسبة 0.08 أوم/كم للردّية، وهي قيمة نموذجية للكبلات.</p>
<h2>مثال محلول</h2>
<p>ثلاثي الطور، 400 فولت، نحاس، 35 مم²، 100 م، 100 أمبير، معامل القدرة 0.9.</p>
<ul><li>الهبوط = 10.63 فولت</li><li>الهبوط % = 10.63 ÷ 400 = 2.66%</li><li>الجهد عند الحمل = 389.4 فولت</li></ul>
<p>هذا يحقق حد 3%. أما لحد 2% فأصغر مقطع قياسي هو 50 مم².</p>
<h2>ما لا يفحصه هذا</h2>
<ul><li>تحمّل التيار. قد ينجح الكبل في اختبار الهبوط ويسخن مع ذلك. افحص تحمّل التيار حسب طريقة التمديد والتجميع والحرارة.</li><li>تحمّل القصر وإعدادات الحماية.</li><li>تيار إقلاع المحركات، وهو يسبب هبوطاً مؤقتاً أكبر.</li></ul>'''))

ARTICLES['pump-power-motor-size']=dict(tool='/pump-power',
en=dict(h1='Pump power and motor size: from flow and head to kW',
 title='Pump Power and Motor Size: Flow and Head to kW | EngiGrid',
 desc='How to calculate hydraulic, shaft and motor input power for a pump, and pick a standard motor size, with a worked example.',
 card='Hydraulic, shaft and motor power from flow and head, with a worked example.',
 body='''<p>Three powers matter for a pump: the power the water receives, the power at the pump shaft, and the power the motor draws from the grid. Each is bigger than the one before because of losses.</p>
<h2>The formulas</h2>
'''+F('Hydraulic power = ρ × g × Q × H\nShaft power = hydraulic power ÷ pump efficiency\nMotor input = shaft power ÷ motor efficiency')+'''
<p>ρ is density (1000 kg/m³ for water), g = 9.80665 m/s², Q is flow in m³/s and H is the total head in meters. Total head includes the static lift and the pipe losses, which you can find with the pipe pressure drop calculator.</p>
<h2>Worked example</h2>
<p>Water, 20 L/s against 30 m total head, pump efficiency 70%, motor efficiency 90%.</p>
<ul><li>Hydraulic power = 5.884 kW</li><li>Shaft power = 5.884 ÷ 0.70 = 8.406 kW</li><li>Motor input = 8.406 ÷ 0.90 = 9.340 kW</li></ul>
<p>A common rule adds a 15% margin to the shaft power: 8.406 × 1.15 = 9.67 kW. The next standard motor size is 11 kW.</p>
<h2>Tips</h2>
<ul><li>Take the pump efficiency from the pump curve at your duty point. A guess of 70% is only a placeholder.</li><li>The margin is a rule of thumb. Your code or the supplier may ask for a different one.</li><li>Check the pump curve and supplier data before you buy.</li></ul>'''),
ar=dict(h1='قدرة المضخة وحجم المحرك: من التدفق والضاغط إلى الكيلوواط',
 title='قدرة المضخة وحجم المحرك: من التدفق والضاغط إلى kW | EngiGrid',
 desc='كيف تحسب القدرة الهيدروليكية وقدرة العمود ودخل المحرك لمضخة، وتختار حجم محرك قياسي، مع مثال محلول.',
 card='القدرة الهيدروليكية وقدرة العمود والمحرك من التدفق والضاغط، مع مثال.',
 body='''<p>ثلاث قدرات مهمة في المضخة: القدرة التي يستلمها الماء، والقدرة عند عمود المضخة، والقدرة التي يسحبها المحرك من الشبكة. كل واحدة أكبر مما قبلها بسبب الفواقد.</p>
<h2>الصيغ</h2>
'''+F('P_hyd = ρ × g × Q × H\nP_shaft = P_hyd ÷ η_pump\nP_motor = P_shaft ÷ η_motor')+'''
<p>ρ الكثافة (1000 كغ/م³ للماء)، وg = 9.80665 م/ث²، وQ التدفق بالم³/ث، وH الضاغط الكلي بالمتر. يشمل الضاغط الكلي الرفع الساكن وفواقد الأنابيب، ويمكنك حسابها بحاسبة هبوط ضغط الأنابيب.</p>
<h2>مثال محلول</h2>
<p>ماء، 20 لتر/ث ضد ضاغط كلي 30 م، كفاءة المضخة 70% وكفاءة المحرك 90%.</p>
<ul><li>القدرة الهيدروليكية = 5.884 kW</li><li>قدرة العمود = 5.884 ÷ 0.70 = 8.406 kW</li><li>دخل المحرك = 8.406 ÷ 0.90 = 9.340 kW</li></ul>
<p>قاعدة شائعة تضيف هامش 15% إلى قدرة العمود: 8.406 × 1.15 = 9.67 kW. وحجم المحرك القياسي التالي هو 11 kW.</p>
<h2>نصائح</h2>
<ul><li>خذ كفاءة المضخة من منحنى المضخة عند نقطة التشغيل. التخمين 70% مجرد بديل مؤقت.</li><li>الهامش قاعدة عملية. قد يطلب كودك أو المورّد هامشاً مختلفاً.</li><li>راجع منحنى المضخة وبيانات المورّد قبل الشراء.</li></ul>'''))
