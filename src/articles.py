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

# ---- added 9 Dec 2026 (review content plan). Every number below was computed with calc.js and hand-checked. ----
ARTICLES['land-area-from-coordinates']=dict(tool='/survey',
en=dict(h1='How to calculate land area from coordinates',
 title='How to Calculate Land Area from Coordinates (Shoelace Method) | EngiGrid',
 desc='Area of a plot from E,N coordinates or from latitude and longitude, with a worked example, the shoelace formula and the mistakes that give a wrong area.',
 card='Area of a plot from E,N or latitude and longitude, with a worked example.',
 body='''<p>If you have the corner coordinates of a plot, you can get its area without drawing it. The shoelace method does it with simple multiplication.</p>
<h2>The steps</h2>
<ol><li>List the corners in order around the plot, clockwise or counter-clockwise. Do not jump across the plot.</li><li>For each corner, multiply its E by the next corner's N, and its N by the next corner's E. The last corner connects back to the first.</li><li>Subtract the two sums, take the absolute value and divide by 2.</li></ol>
'''+F('Area = | Σ (E<sub>i</sub> × N<sub>i+1</sub> − E<sub>i+1</sub> × N<sub>i</sub>) | ÷ 2')+'''
<h2>Worked example</h2>
<p>Corners in meters: (0,0), (100,0), (100,60), (40,90), (0,60).</p>
<ul><li>This is a 100 × 60 rectangle (6,000 m²) plus a triangle with base 100 m and height 30 m (1,500 m²).</li><li>Area = 7,500 m². The shoelace sum gives the same number.</li><li>Perimeter = 100 + 60 + 67.08 + 50 + 60 = 337.08 m.</li></ul>
<h2>Latitude and longitude</h2>
<p>If your points are GPS coordinates, use the geographic area tool. It projects the points first, so the answer is in square meters. For example, the four corners (33.5000, 36.3000), (33.5000, 36.3010), (33.5010, 36.3010), (33.5010, 36.3000) give about 10,306 m² (1.03 ha).</p>
<h2>Common mistakes</h2>
<ul><li>Points in the wrong order. If the lines cross, the result is not a real area, and the calculator shows an error instead of a number.</li><li>Mixing E,N with N,E. Keep one order for every point.</li><li>Using GPS coordinates as if they were meters.</li><li>Repeating the first point at the end is fine. The calculator removes the duplicate.</li></ul>
<p>GPS area is for early estimates. For legal boundaries use a proper survey.</p>'''),
ar=dict(h1='كيف تحسب مساحة أرض من الإحداثيات',
 title='كيف تحسب مساحة أرض من الإحداثيات (طريقة الحذاء) | EngiGrid',
 desc='مساحة قطعة أرض من إحداثيات E,N أو من خطوط الطول والعرض، مع مثال محلول وقانون الحذاء وأخطاء تعطي مساحة خاطئة.',
 card='مساحة قطعة أرض من E,N أو من خطوط الطول والعرض، مع مثال محلول.',
 body='''<p>إذا عندك إحداثيات زوايا قطعة الأرض، فيمكنك حساب مساحتها دون رسمها. طريقة الحذاء (Shoelace) تعتمد على ضرب وجمع بسيط.</p>
<h2>الخطوات</h2>
<ol><li>اكتب الزوايا بالترتيب حول القطعة، مع عقارب الساعة أو عكسها. لا تقفز عبر القطعة.</li><li>لكل زاوية، اضرب E الخاص بها في N للزاوية التالية، واضرب N الخاص بها في E للزاوية التالية. الزاوية الأخيرة ترتبط بالأولى.</li><li>اطرح المجموعين، وخذ القيمة المطلقة، واقسم على 2.</li></ol>
'''+F('Area = | Σ (E<sub>i</sub> × N<sub>i+1</sub> − E<sub>i+1</sub> × N<sub>i</sub>) | ÷ 2')+'''
<h2>مثال محلول</h2>
<p>الزوايا بالأمتار: (0,0)، (100,0)، (100,60)، (40,90)، (0,60).</p>
<ul><li>هذا مستطيل 100 × 60 (6,000 م²) مع مثلث قاعدته 100 م وارتفاعه 30 م (1,500 م²).</li><li>المساحة = 7,500 م². ومجموع طريقة الحذاء يعطي الرقم نفسه.</li><li>المحيط = 100 + 60 + 67.08 + 50 + 60 = 337.08 م.</li></ul>
<h2>خطوط الطول والعرض</h2>
<p>إذا كانت نقاطك إحداثيات GPS، استخدم أداة المساحة الجغرافية. هي تسقط النقاط أولاً، فيأتي الناتج بالمتر المربع. مثلاً الزوايا الأربع (33.5000, 36.3000)، (33.5000, 36.3010)، (33.5010, 36.3010)، (33.5010, 36.3000) تعطي نحو 10,306 م² (1.03 هكتار).</p>
<h2>أخطاء شائعة</h2>
<ul><li>ترتيب النقاط خاطئ. إذا تقاطعت الخطوط فالنتيجة ليست مساحة حقيقية، والحاسبة تعرض خطأً بدل الرقم.</li><li>خلط E,N مع N,E. حافظ على ترتيب واحد لكل النقاط.</li><li>استخدام إحداثيات GPS كأنها أمتار.</li><li>تكرار النقطة الأولى في النهاية مقبول. الحاسبة تحذف التكرار.</li></ul>
<p>مساحة GPS للتقدير الأولي. للحدود القانونية استخدم رفعاً مساحياً حقيقياً.</p>'''))

ARTICLES['azimuth-and-back-azimuth']=dict(tool='/survey',
en=dict(h1='How to calculate azimuth and back azimuth',
 title='How to Calculate Azimuth and Back Azimuth Between Two Points | EngiGrid',
 desc='Azimuth, back azimuth and distance from E,N coordinates, with two worked examples including a point in the south-west quadrant.',
 card='Azimuth, back azimuth and distance from E,N, with two worked examples.',
 body='''<p>Azimuth is the angle measured clockwise from grid north to the line, from 0° to 360°. The back azimuth is the same line seen from the other end.</p>
<h2>The steps</h2>
<ol><li>ΔE = E2 − E1 and ΔN = N2 − N1.</li><li>Distance = √(ΔE² + ΔN²).</li><li>Azimuth = atan2(ΔE, ΔN). If the result is negative, add 360°. Note the order: ΔE first, then ΔN.</li><li>Back azimuth = azimuth + 180°, or minus 180° if the sum is above 360°.</li></ol>
'''+F('Az = atan2(ΔE, ΔN)  (add 360° if negative)\nBack Az = Az ± 180°')+'''
<h2>Example 1: north-east</h2>
<p>From (1000, 2000) to (1030, 2040): ΔE = 30, ΔN = 40.</p>
<ul><li>Distance = 50.000 m</li><li>Azimuth = 36.8699° (36°52′12″)</li><li>Back azimuth = 216.8699°</li></ul>
<h2>Example 2: south-west</h2>
<p>From (500, 500) to (450, 430): ΔE = −50, ΔN = −70.</p>
<ul><li>Distance = 86.023 m</li><li>atan2 gives −144.4623°, so azimuth = 215.5377°</li><li>Back azimuth = 35.5377°</li></ul>
<h2>Common mistakes</h2>
<ul><li>Using a plain arctan(ΔE ÷ ΔN). It loses the quadrant, so a south-west line shows as north-east.</li><li>Swapping E and N in the formula.</li><li>Forgetting that the result is from grid north, not true or magnetic north.</li><li>Mixing degrees, gon and radians. The calculator accepts all three and DMS.</li></ul>'''),
ar=dict(h1='كيف تحسب السمت والسمت العكسي',
 title='كيف تحسب السمت والسمت العكسي بين نقطتين | EngiGrid',
 desc='السمت والسمت العكسي والمسافة من إحداثيات E,N، مع مثالين محلولين منهما نقطة في الربع الجنوبي الغربي.',
 card='السمت والسمت العكسي والمسافة من E,N، مع مثالين محلولين.',
 body='''<p>السمت هو الزاوية المقاسة مع عقارب الساعة من الشمال الشبكي إلى الخط، من 0° إلى 360°. والسمت العكسي هو الخط نفسه منظوراً من الطرف الآخر.</p>
<h2>الخطوات</h2>
<ol><li>ΔE = E2 − E1 وΔN = N2 − N1.</li><li>المسافة = √(ΔE² + ΔN²).</li><li>السمت = atan2(ΔE, ΔN). إذا كانت النتيجة سالبة أضف 360°. انتبه للترتيب: ΔE أولاً ثم ΔN.</li><li>السمت العكسي = السمت + 180°، أو ناقص 180° إذا زاد المجموع على 360°.</li></ol>
'''+F('Az = atan2(ΔE, ΔN)  (add 360° if negative)\nBack Az = Az ± 180°')+'''
<h2>مثال 1: شمال شرق</h2>
<p>من (1000, 2000) إلى (1030, 2040): ΔE = 30 وΔN = 40.</p>
<ul><li>المسافة = 50.000 م</li><li>السمت = 36.8699° (36°52′12″)</li><li>السمت العكسي = 216.8699°</li></ul>
<h2>مثال 2: جنوب غرب</h2>
<p>من (500, 500) إلى (450, 430): ΔE = −50 وΔN = −70.</p>
<ul><li>المسافة = 86.023 م</li><li>atan2 تعطي −144.4623° فيكون السمت = 215.5377°</li><li>السمت العكسي = 35.5377°</li></ul>
<h2>أخطاء شائعة</h2>
<ul><li>استخدام arctan(ΔE ÷ ΔN) البسيط. فهو يضيّع الربع، فيظهر خط جنوبي غربي كأنه شمالي شرقي.</li><li>تبديل E وN في القانون.</li><li>نسيان أن النتيجة من الشمال الشبكي، وليس الشمال الحقيقي أو المغناطيسي.</li><li>خلط الدرجات والغراد والراديان. الحاسبة تقبل الثلاثة وصيغة DMS.</li></ul>'''))

ARTICLES['hi-leveling']=dict(tool='/leveling',
en=dict(h1='How to calculate levels with the height of instrument (HI) method',
 title='How to Calculate Levels with the HI Method (Height of Instrument) | EngiGrid',
 desc='Height of instrument leveling step by step: backsight, foresight, intermediate sights and change points, with a worked example and the arithmetic check.',
 card='Backsight, foresight and change points with a worked example and the arithmetic check.',
 body='''<p>In the HI method you find the height of the instrument line of sight, then subtract each reading from it.</p>
<h2>The steps</h2>
<ol><li>HI = known RL + backsight (BS).</li><li>RL of any other point = HI − reading (intermediate IS or foresight FS).</li><li>At a change point, the foresight gives the RL of that point. Then a new BS from the new instrument position gives a new HI: new HI = that RL + new BS.</li><li>Check: ΣBS − ΣFS must equal last RL − first RL.</li></ol>
'''+F('HI = RL + BS\nRL = HI − IS (or FS)\nCheck: ΣBS − ΣFS = RL(last) − RL(first)')+'''
<h2>Worked example</h2>
<p>Start RL = 100.000. Readings: BS 1.524, IS 1.210, FS 0.985, BS 1.340, FS 1.755.</p>
<ul><li>HI = 100.000 + 1.524 = 101.524</li><li>IS: RL = 101.524 − 1.210 = 100.314</li><li>FS (change point): RL = 101.524 − 0.985 = 100.539</li><li>New HI = 100.539 + 1.340 = 101.879</li><li>Last FS: RL = 101.879 − 1.755 = 100.124</li></ul>
<p>Check: ΣBS = 2.864, ΣFS = 2.740, difference = 0.124. Last RL − first RL = 0.124. The two agree, so the arithmetic is right.</p>
<h2>Common mistakes</h2>
<ul><li>Treating an intermediate sight as a foresight. Only the foresight before the instrument moves is a change point.</li><li>Not applying the arithmetic check. It catches subtraction errors, but not wrong readings.</li><li>If the closing level is known, compare it with your last RL. The difference is the misclosure.</li></ul>'''),
ar=dict(h1='كيف تحسب المناسيب بطريقة ارتفاع الجهاز (HI)',
 title='كيف تحسب المناسيب بطريقة ارتفاع الجهاز (HI) | EngiGrid',
 desc='التسوية بطريقة ارتفاع الجهاز خطوة بخطوة: القراءة الخلفية والأمامية والوسيطة ونقاط التحويل، مع مثال محلول وفحص الحساب.',
 card='القراءة الخلفية والأمامية ونقاط التحويل مع مثال محلول وفحص الحساب.',
 body='''<p>في طريقة HI تجد ارتفاع خط نظر الجهاز، ثم تطرح كل قراءة منه.</p>
<h2>الخطوات</h2>
<ol><li>HI = المنسوب المعلوم + القراءة الخلفية (BS).</li><li>منسوب أي نقطة أخرى = HI − القراءة (وسيطة IS أو أمامية FS).</li><li>عند نقطة التحويل تعطيك القراءة الأمامية منسوب تلك النقطة. ثم تعطي قراءة خلفية جديدة من موضع الجهاز الجديد ارتفاعاً جديداً: HI الجديد = ذلك المنسوب + BS الجديدة.</li><li>الفحص: ΣBS − ΣFS يجب أن يساوي المنسوب الأخير − المنسوب الأول.</li></ol>
'''+F('HI = RL + BS\nRL = HI − IS (or FS)\nCheck: ΣBS − ΣFS = RL(last) − RL(first)')+'''
<h2>مثال محلول</h2>
<p>المنسوب الابتدائي = 100.000. القراءات: BS 1.524، IS 1.210، FS 0.985، BS 1.340، FS 1.755.</p>
<ul><li>HI = 100.000 + 1.524 = 101.524</li><li>IS: المنسوب = 101.524 − 1.210 = 100.314</li><li>FS (نقطة تحويل): المنسوب = 101.524 − 0.985 = 100.539</li><li>HI الجديد = 100.539 + 1.340 = 101.879</li><li>آخر FS: المنسوب = 101.879 − 1.755 = 100.124</li></ul>
<p>الفحص: ΣBS = 2.864 وΣFS = 2.740 والفرق = 0.124. المنسوب الأخير − الأول = 0.124. الرقمان متطابقان، فالحساب سليم.</p>
<h2>أخطاء شائعة</h2>
<ul><li>اعتبار القراءة الوسيطة قراءة أمامية. فقط القراءة الأمامية قبل نقل الجهاز هي نقطة تحويل.</li><li>عدم تطبيق فحص الحساب. هو يكشف أخطاء الطرح، لا القراءات الخاطئة.</li><li>إذا كان منسوب الإقفال معلوماً قارنه بآخر منسوب عندك. الفرق هو خطأ الإقفال.</li></ul>'''))

ARTICLES['hi-vs-rise-fall']=dict(tool='/leveling',
en=dict(h1='Height of instrument vs rise and fall: which leveling method to use',
 title='HI Method vs Rise and Fall Method: Differences and Example | EngiGrid',
 desc='The difference between the height of instrument and rise and fall methods, when to use each, and the same example reduced both ways.',
 card='The same readings reduced both ways, and when each method fits.',
 body='''<p>Both methods give the same levels when the arithmetic is right. They differ in how they get there and what checks they give you.</p>
<h2>How they differ</h2>
<ul><li>HI: one subtraction per point from the instrument height. Faster when there are many intermediate sights.</li><li>Rise and fall: compare each reading with the one before it. A smaller reading is a rise, a larger one is a fall. Every point is checked against its neighbor.</li></ul>
'''+F('Rise / Fall = previous reading − this reading\nRL = previous RL + rise (or − fall)')+'''
<h2>Same example, rise and fall</h2>
<p>Start RL = 100.000. Readings: BS 1.524, IS 1.210, FS 0.985, BS 1.340, FS 1.755.</p>
<ul><li>BS 1.524 to IS 1.210: rise 0.314, RL = 100.314</li><li>IS 1.210 to FS 0.985: rise 0.225, RL = 100.539</li><li>BS 1.340 to FS 1.755: fall 0.415, RL = 100.124</li></ul>
<p>The final RL is 100.124, the same as the HI method. Check: ΣBS − ΣFS = Σrise − Σfall = last RL − first RL = 0.124.</p>
<h2>Which to use</h2>
<ul><li>Many intermediate points, such as a profile or a grid: HI, because it is faster.</li><li>Few points and a need to check every step: rise and fall.</li><li>The calculator lets you switch between them and always checks that both agree.</li></ul>'''),
ar=dict(h1='ارتفاع الجهاز مقابل الصعود والهبوط: أي طريقة تسوية تستخدم',
 title='طريقة HI مقابل طريقة الصعود والهبوط: الفرق ومثال | EngiGrid',
 desc='الفرق بين طريقة ارتفاع الجهاز وطريقة الصعود والهبوط، ومتى تستخدم كل واحدة، والمثال نفسه محلولاً بالطريقتين.',
 card='القراءات نفسها محلولة بالطريقتين، ومتى تناسب كل طريقة.',
 body='''<p>الطريقتان تعطيان المناسيب نفسها إذا كان الحساب صحيحاً. الفرق في طريقة الوصول والفحوص التي تعطيك إياها.</p>
<h2>كيف تختلفان</h2>
<ul><li>HI: طرح واحد لكل نقطة من ارتفاع الجهاز. أسرع عندما تكون القراءات الوسيطة كثيرة.</li><li>الصعود والهبوط: قارن كل قراءة بالتي قبلها. القراءة الأصغر صعود والأكبر هبوط. كل نقطة تُفحص مع جارتها.</li></ul>
'''+F('Rise / Fall = previous reading − this reading\nRL = previous RL + rise (or − fall)')+'''
<h2>المثال نفسه بالصعود والهبوط</h2>
<p>المنسوب الابتدائي = 100.000. القراءات: BS 1.524، IS 1.210، FS 0.985، BS 1.340، FS 1.755.</p>
<ul><li>من BS 1.524 إلى IS 1.210: صعود 0.314، المنسوب = 100.314</li><li>من IS 1.210 إلى FS 0.985: صعود 0.225، المنسوب = 100.539</li><li>من BS 1.340 إلى FS 1.755: هبوط 0.415، المنسوب = 100.124</li></ul>
<p>المنسوب النهائي 100.124، وهو نفسه بطريقة HI. الفحص: ΣBS − ΣFS = Σالصعود − Σالهبوط = المنسوب الأخير − الأول = 0.124.</p>
<h2>أيهما تستخدم</h2>
<ul><li>نقاط وسيطة كثيرة، كمقطع طولي أو شبكة: HI لأنها أسرع.</li><li>نقاط قليلة وتريد فحص كل خطوة: الصعود والهبوط.</li><li>الحاسبة تتيح التبديل بينهما وتتحقق دائماً أن الطريقتين متفقتان.</li></ul>'''))

ARTICLES['concrete-footings-volume']=dict(tool='/concrete',
en=dict(h1='How to calculate concrete volume for footings and tie beams',
 title='How to Calculate Concrete Volume for Footings and Tie Beams | EngiGrid',
 desc='Concrete volume for isolated footings and tie beams with a worked example, waste allowance and the mistakes that cause shortages.',
 card='Footing and tie beam concrete volume with a worked example and waste.',
 body='''<p>Footings and tie beams are boxes, so the volume is length × width × depth for each element, times the count.</p>
<h2>The steps</h2>
<ol><li>Volume of one footing = A × B × depth, all in meters.</li><li>Multiply by the number of identical footings.</li><li>Tie beams: width × depth × total length.</li><li>Add the volumes, then add waste for spill and uneven excavation.</li></ol>
'''+F('V = A × B × H × count\nV beam = b × h × L\nTotal = (V footings + V beams) × (1 + waste)')+'''
<h2>Worked example</h2>
<p>12 footings of 1.5 m × 1.5 m × 0.4 m, and tie beams 0.25 m × 0.40 m with a total length of 30 m, with 5% waste.</p>
<ul><li>Footings = 1.5 × 1.5 × 0.4 × 12 = 10.80 m³</li><li>Tie beams = 0.25 × 0.40 × 30 = 3.00 m³</li><li>Total = 13.80 m³</li><li>With 5% waste = 14.49 m³</li></ul>
<h2>Common mistakes</h2>
<ul><li>Using centimeters as meters.</li><li>Counting the beam length through the footings twice. Use the length between footings if the footing is poured with the beam.</li><li>No allowance for waste. The result is the geometric volume only. It does not include reinforcement, voids or spill.</li><li>Ordering the exact figure. Round up to the truck size you can order.</li></ul>'''),
ar=dict(h1='كيف تحسب حجم الخرسانة للقواعد والميدات',
 title='كيف تحسب حجم الخرسانة للقواعد والميدات | EngiGrid',
 desc='حجم الخرسانة للقواعد المنفردة والميدات مع مثال محلول وهدر مسموح وأخطاء تسبب نقصاً في الكمية.',
 card='حجم خرسانة القواعد والميدات مع مثال محلول والهدر.',
 body='''<p>القواعد والميدات علب مستطيلة، فالحجم = الطول × العرض × العمق لكل عنصر، مضروباً في العدد.</p>
<h2>الخطوات</h2>
<ol><li>حجم قاعدة واحدة = A × B × العمق، كلها بالأمتار.</li><li>اضرب في عدد القواعد المتماثلة.</li><li>الميدات: العرض × العمق × الطول الكلي.</li><li>اجمع الأحجام، ثم أضف هدراً للانسكاب وعدم انتظام الحفر.</li></ol>
'''+F('V = A × B × H × count\nV beam = b × h × L\nTotal = (V footings + V beams) × (1 + waste)')+'''
<h2>مثال محلول</h2>
<p>12 قاعدة أبعادها 1.5 م × 1.5 م × 0.4 م، وميدات 0.25 م × 0.40 م بطول كلي 30 م، وهدر 5%.</p>
<ul><li>القواعد = 1.5 × 1.5 × 0.4 × 12 = 10.80 م³</li><li>الميدات = 0.25 × 0.40 × 30 = 3.00 م³</li><li>المجموع = 13.80 م³</li><li>مع هدر 5% = 14.49 م³</li></ul>
<h2>أخطاء شائعة</h2>
<ul><li>استخدام السنتيمترات كأنها أمتار.</li><li>حساب طول الميدة عبر القواعد مرتين. استخدم الطول بين القواعد إذا صُبّت القاعدة مع الميدة.</li><li>عدم إضافة هدر. الناتج هو الحجم الهندسي فقط، ولا يشمل الحديد أو الفراغات أو الانسكاب.</li><li>طلب الرقم الدقيق. قرّب للأعلى إلى حجم الشاحنة المتاح.</li></ul>'''))

ARTICLES['latlon-to-utm']=dict(tool='/coordinates',
en=dict(h1='How to convert latitude and longitude to UTM',
 title='How to Convert Latitude and Longitude to UTM Coordinates | EngiGrid',
 desc='Find the UTM zone, hemisphere, easting and northing for a GPS point, with a worked example for Damascus and the common mistakes.',
 card='UTM zone, easting and northing from a GPS point, with a worked example.',
 body='''<p>UTM splits the world into 60 zones, each 6° of longitude wide. Inside a zone, positions are in meters from a central meridian, so you can measure distances directly.</p>
<h2>The steps</h2>
<ol><li>Zone = floor((longitude + 180) ÷ 6) + 1. There are a few exceptions near Norway and Svalbard.</li><li>Hemisphere: N for positive latitude, S for negative. The southern hemisphere adds 10,000,000 m to the northing so it stays positive.</li><li>Project the point on the WGS84 ellipsoid with the transverse Mercator formulas. The calculator does this and uses a false easting of 500,000 m.</li></ol>
'''+F('Zone = floor((lon + 180) / 6) + 1\nEasting at the zone center = 500,000 m')+'''
<h2>Worked example</h2>
<p>Damascus, latitude 33.5138°, longitude 36.2765°.</p>
<ul><li>Zone = floor((36.2765 + 180) ÷ 6) + 1 = floor(36.046) + 1 = 37</li><li>Hemisphere: N</li><li>Easting = 247,029.36 m</li><li>Northing = 3,711,570.37 m</li></ul>
<p>The easting is below 500,000 m because Damascus is west of the zone center (39°E).</p>
<h2>Common mistakes</h2>
<ul><li>Entering longitude first. The calculator wants latitude, then longitude.</li><li>Mixing WGS84 with a local datum. The two can differ by tens or hundreds of meters.</li><li>Using the wrong zone near a boundary. You can force the zone if your project uses a neighboring one.</li><li>Dropping the hemisphere. An easting and northing mean nothing without it.</li></ul>'''),
ar=dict(h1='كيف تحوّل خط العرض والطول إلى UTM',
 title='كيف تحوّل خطوط الطول والعرض إلى إحداثيات UTM | EngiGrid',
 desc='إيجاد نطاق UTM ونصف الكرة والإحداثي الشرقي والشمالي لنقطة GPS، مع مثال محلول لدمشق وأخطاء شائعة.',
 card='نطاق UTM والإحداثي الشرقي والشمالي من نقطة GPS، مع مثال محلول.',
 body='''<p>يقسم UTM العالم إلى 60 نطاقاً، عرض كل منها 6° من خط الطول. داخل النطاق تكون المواقع بالمتر من خط الطول المركزي، فتقيس المسافات مباشرة.</p>
<h2>الخطوات</h2>
<ol><li>النطاق = floor((خط الطول + 180) ÷ 6) + 1. هناك استثناءات قليلة قرب النرويج وسفالبارد.</li><li>نصف الكرة: N لخط العرض الموجب وS للسالب. نصف الكرة الجنوبي يضيف 10,000,000 م إلى الإحداثي الشمالي ليبقى موجباً.</li><li>أسقط النقطة على مجسم WGS84 بمعادلات مركاتور المستعرض. الحاسبة تفعل ذلك وتستخدم إزاحة شرقية وهمية 500,000 م.</li></ol>
'''+F('Zone = floor((lon + 180) / 6) + 1\nEasting at the zone center = 500,000 m')+'''
<h2>مثال محلول</h2>
<p>دمشق، خط العرض 33.5138° وخط الطول 36.2765°.</p>
<ul><li>النطاق = floor((36.2765 + 180) ÷ 6) + 1 = floor(36.046) + 1 = 37</li><li>نصف الكرة: N</li><li>الإحداثي الشرقي = 247,029.36 م</li><li>الإحداثي الشمالي = 3,711,570.37 م</li></ul>
<p>الإحداثي الشرقي أقل من 500,000 م لأن دمشق غرب مركز النطاق (خط الطول 39°).</p>
<h2>أخطاء شائعة</h2>
<ul><li>إدخال خط الطول أولاً. الحاسبة تريد خط العرض ثم خط الطول.</li><li>خلط WGS84 مع مرجع محلي. قد يختلفان بعشرات أو مئات الأمتار.</li><li>استخدام نطاق خاطئ قرب الحدّ. يمكنك فرض النطاق إذا كان مشروعك يستخدم النطاق المجاور.</li><li>إهمال نصف الكرة. الإحداثيان الشرقي والشمالي بلا معنى بدونه.</li></ul>'''))

ARTICLES['concrete-slab-volume']=dict(tool='/concrete',
en=dict(h1='How to calculate concrete volume for slabs and columns',
 title='Concrete Volume for Slabs and Columns: Formula and Example | EngiGrid',
 desc='Concrete volume for rectangular slabs and round columns: the formulas, a worked example with waste, and ordering tips.',
 card='Volume for slabs and round columns, with a worked example and waste.',
 body='''<p>Concrete is ordered in cubic meters, but drawings give lengths, widths and thicknesses. The job is to turn dimensions into volume and add a margin for waste.</p>
<h2>The formulas</h2>
'''+F('Slab, footing or beam:  V = L × W × T\nRound column:  V = π × D² ÷ 4 × H\nOrder quantity = V × number of identical elements × (1 + waste)')+'''
<p>Keep every dimension in meters. A thickness of 20 cm is 0.2 m.</p>
<h2>Worked example</h2>
<p>A ground slab 5 m by 4 m and 0.2 m thick, plus 12 round columns of 0.5 m diameter and 3 m height. Waste is 5%.</p>
<ul><li>Slab: V = 5 × 4 × 0.2 = 4 m³. With 5% waste = 4.2 m³</li><li>One column: V = π × 0.5² ÷ 4 × 3 = 0.589 m³</li><li>All columns: 0.589 × 12 = 7.069 m³. With 5% waste = 7.422 m³</li><li>Total order ≈ 4.2 + 7.422 = 11.62 m³</li></ul>
<h2>Common mistakes</h2>
<ul><li>Using centimeters as if they were meters. The thickness is 0.2 m, not 20.</li><li>One volume for elements that differ. Group identical elements, then multiply by the count.</li><li>Skipping waste. Many jobs use 5 to 10 percent for spillage, over-excavation and pump leftovers.</li><li>Ordering the neat volume when the excavation is irregular. Measure the actual pour, not only the drawing.</li></ul>
<p>The numbers above come from the same code as the calculator, so you can check them there.</p>'''),
ar=dict(h1='كيف تحسب حجم الخرسانة للبلاطات والأعمدة',
 title='حجم الخرسانة للبلاطات والأعمدة المستديرة: الصيغة ومثال | EngiGrid',
 desc='حجم الخرسانة للبلاطات المستطيلة والأعمدة المستديرة: الصيغة ومثال محلول مع الهدر ونصائح للطلب.',
 card='الحجم للبلاطات والأعمدة المستديرة، مع مثال محلول والهدر.',
 body='''<p>تُطلب الخرسانة بالمتر المكعب، لكن المخططات تعطيك الأطوال والأعراض والسماكات. والعمل كله هو تحويل الأبعاد إلى حجم وإضافة هامش للهدر.</p>
<h2>الصيغ</h2>
'''+F('Slab or beam:  V = L × W × T\nRound column:  V = π × D² ÷ 4 × H\nOrder = V × count × (1 + waste)')+'''
<p>حيث L الطول وW العرض وT السماكة وD قطر العمود وH ارتفاعه. اجعل كل الأبعاد بالمتر، فسماكة 20 سم هي 0.2 م.</p>
<h2>مثال محلول</h2>
<p>بلاطة أرضية 5 م في 4 م وسماكتها 0.2 م، مع 12 عموداً مستديراً قطره 0.5 م وارتفاعه 3 م. الهدر 5%.</p>
<ul><li>البلاطة: الحجم = 5 × 4 × 0.2 = 4 م³. ومع هدر 5% = 4.2 م³</li><li>العمود الواحد: الحجم = π × 0.5² ÷ 4 × 3 = 0.589 م³</li><li>كل الأعمدة: 0.589 × 12 = 7.069 م³. ومع هدر 5% = 7.422 م³</li><li>مجموع الطلب ≈ 4.2 + 7.422 = 11.62 م³</li></ul>
<h2>أخطاء شائعة</h2>
<ul><li>استخدام السنتيمترات كأنها أمتار. السماكة 0.2 م وليست 20.</li><li>حجم واحد لعناصر مختلفة. جمّع العناصر المتطابقة ثم اضرب بعددها.</li><li>نسيان الهدر. كثير من الأعمال تستخدم من 5 إلى 10 بالمئة للانسكاب وزيادة الحفر وبقايا المضخة.</li><li>طلب الحجم الصافي والحفر غير منتظم. قس الصبّة الفعلية لا المخطط فقط.</li></ul>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك.</p>'''))

ARTICLES['slope-percent-gradient']=dict(tool='/slope',
en=dict(h1='Slope percentage, angle and ratio explained',
 title='How to Calculate Slope: Percent, Degrees and Ratio | EngiGrid',
 desc='Slope as a percentage, an angle in degrees and a 1 to N ratio: the formulas, a worked example and common conversions.',
 card='Percent, degrees and 1:N ratio from rise and run, with a worked example.',
 body='''<p>Slope appears on drawings in three forms: a percentage, an angle in degrees, or a ratio such as 1 in 40. They all say the same thing, and converting between them takes one formula each.</p>
<h2>The formulas</h2>
'''+F('Slope % = rise ÷ run × 100\nAngle (degrees) = atan(rise ÷ run)\nRatio = 1 : (run ÷ rise)\nSloped length = √(run² + rise²)')+'''
<p>Rise and run use the same unit. A positive rise climbs, a negative rise falls.</p>
<h2>Worked example</h2>
<p>A ramp runs 100 m horizontally and climbs 2.5 m.</p>
<ul><li>Slope = 2.5 ÷ 100 × 100 = 2.5%</li><li>Angle = atan(0.025) = 1.4321°</li><li>Ratio = 1 : 40</li><li>Sloped length = √(100² + 2.5²) = 100.031 m</li></ul>
<p>The reverse question is just as common: you need a 2% slope over 50 m, so the level difference is 2 ÷ 100 × 50 = 1 m.</p>
<h2>Things to watch</h2>
<ul><li>Percent and degrees are not the same. A 100% slope is 45°, and 10% is about 5.7°.</li><li>A ratio of "1 in 40" compares vertical to horizontal: 1 m of rise over 40 m of run, which is the same as 2.5%.</li><li>On small slopes the sloped length barely differs from the horizontal run. The difference grows fast on steep ground.</li></ul>
<p>The numbers above come from the same code as the calculator, so you can check them there.</p>'''),
ar=dict(h1='نسبة الميل والزاوية والنسبة: شرح ومثال',
 title='كيف تحسب الميل: النسبة المئوية والدرجات والنسبة | EngiGrid',
 desc='الميل كنسبة مئوية وكزاوية بالدرجات وكنسبة 1 إلى N: الصيغ ومثال محلول والتحويلات الشائعة.',
 card='النسبة المئوية والدرجات ونسبة 1:N من فرق المناسيب والمسافة، مع مثال محلول.',
 body='''<p>يظهر الميل على المخططات بثلاث صيغ: نسبة مئوية، أو زاوية بالدرجات، أو نسبة مثل 1 إلى 40. وكلها تقول الشيء نفسه، والتحويل بينها صيغة واحدة لكل منها.</p>
<h2>الصيغ</h2>
'''+F('Slope % = rise ÷ run × 100\nAngle = atan(rise ÷ run)\nRatio = 1 : (run ÷ rise)\nSloped length = √(run² + rise²)')+'''
<p>حيث rise فرق المناسيب وrun المسافة الأفقية، وكلاهما بنفس الوحدة. الفرق الموجب صعود والسالب نزول.</p>
<h2>مثال محلول</h2>
<p>منحدر يمتد 100 م أفقياً ويرتفع 2.5 م.</p>
<ul><li>الميل = 2.5 ÷ 100 × 100 = 2.5%</li><li>الزاوية = atan(0.025) = 1.4321°</li><li>النسبة = 1 : 40</li><li>الطول المائل = √(100² + 2.5²) = 100.031 م</li></ul>
<p>والسؤال المعكوس شائع أيضاً: تحتاج ميلاً 2% على مسافة 50 م، فيكون فرق المنسوب = 2 ÷ 100 × 50 = 1 م.</p>
<h2>انتبه إلى</h2>
<ul><li>النسبة المئوية والدرجات ليستا الشيء نفسه. الميل 100% هو 45°، و10% نحو 5.7°.</li><li>النسبة "1 إلى 40" تقارن الرأسي بالأفقي: متر واحد ارتفاعاً على 40 م مسافة، أي 2.5% نفسها.</li><li>في الميول الصغيرة يكاد الطول المائل لا يختلف عن المسافة الأفقية، ويكبر الفرق بسرعة على الأرض شديدة الانحدار.</li></ul>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك.</p>'''))

ARTICLES['kw-to-amps']=dict(tool='/electrical-power',
en=dict(h1='kW to amps: single-phase and three-phase current',
 title='kW to Amps: Single-Phase and Three-Phase Current | EngiGrid',
 desc='How to get current in amps from power in kW for single-phase and three-phase loads, with a worked example and the reverse calculation.',
 card='Current from kW for single and three phase, with a worked example.',
 body='''<p>Cable and breaker sizing starts with the load current. When the nameplate gives power in kW, the current comes from the power formula, and the formula changes between single-phase and three-phase.</p>
<h2>The formulas</h2>
'''+F('Current (A) = kW × 1000 ÷ (k × V × power factor)\nk = √3 ≈ 1.732 for three-phase, 1 for single-phase\nApparent power (kVA) = kW ÷ power factor')+'''
<p>V is the line-to-line voltage for three-phase (400 V in many countries) and the line-to-neutral voltage for single-phase (230 V).</p>
<h2>Worked example</h2>
<p>A 15 kW motor, three-phase 400 V, power factor 0.85.</p>
<ul><li>Current = 15 × 1000 ÷ (1.732 × 400 × 0.85) = 25.47 A</li><li>Apparent power = 15 ÷ 0.85 = 17.65 kVA</li></ul>
<p>The same 15 kW on single-phase 230 V draws 76.73 A, three times the current for the same power. That is why larger loads go on three-phase.</p>
<h2>The reverse: amps to kW</h2>
<p>A breaker feeds a three-phase 400 V load at 25 A with power factor 0.85. The load is 1.732 × 400 × 25 × 0.85 ÷ 1000 = 14.72 kW.</p>
<h2>Things to watch</h2>
<ul><li>Power factor changes the answer directly. At pf 1 the same 15 kW draws 21.65 A instead of 25.47 A.</li><li>This is the running current. Motor starting current is several times higher and matters for protection settings.</li><li>Current alone does not size a cable. Voltage drop and the installation method come next.</li></ul>
<p>The numbers above come from the same code as the calculator, so you can check them there.</p>'''),
ar=dict(h1='من الكيلوواط إلى الأمبير: تيار الأحمال أحادية وثلاثية الطور',
 title='من kW إلى الأمبير: صيغة التيار أحادي وثلاثي الطور | EngiGrid',
 desc='كيف تحصل على التيار بالأمبير من القدرة بالكيلوواط للأحمال أحادية وثلاثية الطور، مع مثال محلول والحساب العكسي.',
 card='التيار من kW للطور الواحد والثلاثي، مع مثال محلول.',
 body='''<p>يبدأ اختيار الكبل والقاطع من تيار الحمل. فإذا كانت لوحة الحمل تعطي القدرة بالكيلوواط، يأتي التيار من صيغة القدرة، وتختلف الصيغة بين أحادي الطور وثلاثي الطور.</p>
<h2>الصيغ</h2>
'''+F('I (A) = kW × 1000 ÷ (k × V × pf)\nk = √3 ≈ 1.732 three-phase, 1 single-phase\nkVA = kW ÷ pf')+'''
<p>حيث V الجهد بين الخطوط للنظام ثلاثي الطور (400 فولت في كثير من البلدان) وبين الخط والمحايد لأحادي الطور (230 فولت)، وpf معامل القدرة.</p>
<h2>مثال محلول</h2>
<p>محرك 15 kW ثلاثي الطور على 400 فولت ومعامل قدرة 0.85.</p>
<ul><li>التيار = 15 × 1000 ÷ (1.732 × 400 × 0.85) = 25.47 أمبير</li><li>القدرة الظاهرية = 15 ÷ 0.85 = 17.65 kVA</li></ul>
<p>الحمل نفسه 15 kW على أحادي الطور 230 فولت يسحب 76.73 أمبير، أي ثلاثة أضعاف التيار للقدرة نفسها. ولهذا توضع الأحمال الكبيرة على ثلاثي الطور.</p>
<h2>العكس: من الأمبير إلى الكيلوواط</h2>
<p>قاطع يغذي حملاً ثلاثي الطور 400 فولت عند 25 أمبير ومعامل قدرة 0.85. الحمل = 1.732 × 400 × 25 × 0.85 ÷ 1000 = 14.72 kW.</p>
<h2>انتبه إلى</h2>
<ul><li>معامل القدرة يغيّر النتيجة مباشرة. فعند pf يساوي 1 يسحب الـ 15 kW نفسها تياراً 21.65 أمبير بدل 25.47 أمبير.</li><li>هذا هو تيار التشغيل. تيار إقلاع المحرك أعلى بعدة أضعاف ويهم عند ضبط الحماية.</li><li>التيار وحده لا يحدد مقطع الكبل. يأتي بعده هبوط الجهد وطريقة التمديد.</li></ul>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك.</p>'''))

ARTICLES['block-wall-quantity']=dict(tool='/block',
en=dict(h1='How many blocks per square metre of wall',
 title='How Many Blocks per m² of Wall (and Mortar) | EngiGrid',
 desc='Blocks per square metre from the block size and joint, plus the mortar, cement bags and sand for a wall, with a worked example.',
 card='Blocks per m², mortar, cement bags and sand for a block wall.',
 body='''<p>Blocks are ordered by count, and the mortar by bags of cement and cubic metres of sand. Both come from the same small calculation.</p>
<h2>Blocks per square metre</h2>
<p>A block never covers its own size, because a mortar joint sits on every face. Add the joint to the length and to the height first:</p>
'''+F('Module = (block length + joint) × (block height + joint)\nBlocks per m² = 1 ÷ module')+'''
<p>A 0.40 × 0.20 m block with a 10 mm joint covers 0.41 × 0.21 = 0.0861 m², so the wall needs 11.6 blocks per m². A 20 cm block wall of 30 m² needs 348 blocks before waste.</p>
<h2>Mortar, cement and sand</h2>
<p>Mortar fills only the joints, so its volume is the wall volume minus the volume of the blocks:</p>
'''+F('Mortar = (wall area × wall thickness) − (blocks × block volume)\nDry materials = mortar × 1.33\nCement = dry × cement parts ÷ total parts × 1440 kg/m³\nSand = dry × sand parts ÷ total parts')+'''
<h2>Worked example</h2>
<p>A wall 10 m long, 3 m high, no openings, blocks 0.40 × 0.20 × 0.20 m, 10 mm joints, mix 1:4, 5% waste.</p>
<ul><li>Net area = 30 m², module = 0.0861 m², so 11.6 blocks per m²</li><li>Blocks = 30 × 11.6 = 348.4, and 366 with 5% waste</li><li>Wall volume = 30 × 0.20 = 6.00 m³, blocks volume = 348.4 × 0.016 = 5.575 m³</li><li>Mortar = 0.425 m³ wet, 0.565 m³ of dry materials</li><li>Cement = 0.565 × 1 ÷ 5 × 1440 = 162.8 kg, about 3.3 bags of 50 kg</li><li>Sand = 0.565 × 4 ÷ 5 = 0.452 m³</li></ul>
<h2>Things to watch</h2>
<ul><li>Block sizes vary by country. Measure a block on site instead of trusting the nominal size.</li><li>Openings are subtracted from the area but still need lintels and cutting, so keep waste in the order.</li><li>Plaster is a separate item. A 15 mm coat on both faces needs roughly 0.03 m³ of mortar per m² of wall.</li><li>Hollow blocks are often grouted at corners and around openings, and that concrete is not in this estimate.</li></ul>'''),
ar=dict(h1='كم بلوكة في المتر المربع من الجدار',
 title='كم بلوكة في المتر المربع من الجدار (والمونة) | EngiGrid',
 desc='عدد البلوك في المتر المربع من مقاس البلوك والجرعة، مع المونة وأكياس الإسمنت والرمل لجدار، ومثال محلول.',
 card='البلوك في المتر المربع والمونة وأكياس الإسمنت والرمل لجدار بلوك.',
 body='''<p>البلوك يُطلب بالعدد، والمونة بأكياس الإسمنت والمتر المكعب من الرمل. والاثنان من نفس الحساب القصير.</p>
<h2>البلوك في المتر المربع</h2>
<p>البلوكة لا تغطي مقاسها تماماً، لأن الجرعة تحيط بكل وجه. أضف الجرعة إلى الطول وإلى الارتفاع أولاً:</p>
'''+F('Module = (block length + joint) × (block height + joint)\nBlocks per m² = 1 ÷ module')+'''
<p>بلوكة 0.40 × 0.20 م مع جرعة 10 مم تغطي 0.41 × 0.21 = 0.0861 م²، فالجدار يحتاج 11.6 بلوكة في المتر المربع. جدار 20 سم بمساحة 30 م² يحتاج 348 بلوكة قبل الهدر.</p>
<h2>المونة والإسمنت والرمل</h2>
<p>المونة تملأ الجرعات فقط، فحجمها هو حجم الجدار ناقص حجم البلوك:</p>
'''+F('Mortar = (wall area × wall thickness) − (blocks × block volume)\nDry materials = mortar × 1.33\nCement = dry × cement parts ÷ total parts × 1440 kg/m³\nSand = dry × sand parts ÷ total parts')+'''
<h2>مثال محلول</h2>
<p>جدار بطول 10 م وارتفاع 3 م، بلا فتحات، بلوك 0.40 × 0.20 × 0.20 م، جرعة 10 مم، خلطة 1:4، هدر 5%.</p>
<ul><li>المساحة الصافية = 30 م²، والوحدة = 0.0861 م²، أي 11.6 بلوكة في المتر المربع</li><li>البلوك = 30 × 11.6 = 348.4، و366 مع هدر 5%</li><li>حجم الجدار = 30 × 0.20 = 6.00 م³، وحجم البلوك = 348.4 × 0.016 = 5.575 م³</li><li>المونة = 0.425 م³ رطبة، و0.565 م³ مواد جافة</li><li>الإسمنت = 0.565 × 1 ÷ 5 × 1440 = 162.8 كغ، نحو 3.3 كيس 50 كغ</li><li>الرمل = 0.565 × 4 ÷ 5 = 0.452 م³</li></ul>
<h2>انتبه إلى</h2>
<ul><li>مقاسات البلوك تختلف بين البلدان. قس بلوكة من الموقع ولا تعتمد على المقاس الاسمي.</li><li>الفتحات تُطرح من المساحة لكنها تحتاج عتبات وقصاً، فاحتفظ بالهدر في الطلب.</li><li>اللياسة بند منفصل. طبقة 15 مم على الوجهين تحتاج نحو 0.03 م³ مونة لكل متر مربع من الجدار.</li><li>البلوك المفرغ يُعبّى خرسانة عند الزوايا وحول الفتحات، وهذه الخرسانة غير محسوبة في هذا التقدير.</li></ul>'''))

ARTICLES['stair-steps']=dict(tool='/stairs',
en=dict(h1='How to calculate stair risers and treads',
 title='How to Calculate Stair Risers and Treads (with Example) | EngiGrid',
 desc='Riser count, real riser height, treads, total going, pitch and stringer length from the floor height, with a worked example and the comfort rule.',
 card='Risers, treads, going, pitch and stringer from the floor height.',
 body='''<p>A stair is fixed by two numbers: the floor to floor height, and the step you want to climb. Everything else follows.</p>
<h2>The steps</h2>
<ol><li>Divide the floor height by the riser you want, and round up. That is the number of risers.</li><li>Divide the height by that count. That is the real riser, and every riser in the flight must be equal to it.</li><li>Treads are one less than risers, because the last riser lands on the floor above.</li><li>Total going = treads × tread. Pitch = atan(riser ÷ tread). Stringer = √(going² + height²).</li></ol>
'''+F('Risers = ceil(height ÷ wanted riser)\nReal riser = height ÷ risers\nTreads = risers − 1\nGoing = treads × tread\nPitch = atan(riser ÷ tread)\nStringer = √(going² + height²)')+'''
<h2>Worked example</h2>
<p>Floor height 2.90 m, wanted riser 0.17 m, tread 0.28 m, width 1.20 m.</p>
<ul><li>Risers = 2.90 ÷ 0.17 = 17.06, so 18 risers</li><li>Real riser = 2.90 ÷ 18 = 0.1611 m, about 16.1 cm</li><li>Treads = 17, going = 17 × 0.28 = 4.76 m</li><li>Pitch = atan(0.1611 ÷ 0.28) = 29.9 degrees</li><li>Stringer = √(4.76² + 2.90²) = 5.574 m</li><li>Comfort = 2 × 0.1611 + 0.28 = 0.602 m, inside the usual range</li><li>Steps concrete = 17 × 0.5 × 0.1611 × 0.28 × 1.20 = 0.460 m³</li></ul>
<h2>Things to watch</h2>
<ul><li>The comfort rule, 2 × riser + tread between 0.60 and 0.64 m, is a good check but local codes set the limits.</li><li>A riser above 0.18 m is steep for a home, and below 0.15 m wastes plan length.</li><li>Landings break a long flight and count as part of the going, not as treads.</li><li>The steps volume is the triangular prisms only. A concrete stair needs a waist slab, landings and reinforcement on top of it.</li></ul>'''),
ar=dict(h1='كيف تحسب قوائم السلم ونوائمه',
 title='كيف تحسب قوائم السلم ونوائمه (مع مثال) | EngiGrid',
 desc='عدد القوائم وارتفاع القائمة الحقيقي والنوائم والمسافة الأفقية والميل وطول الرافدة من ارتفاع الطابق، مع مثال محلول وقاعدة الراحة.',
 card='القوائم والنوائم والمسافة الأفقية والميل والرافدة من ارتفاع الطابق.',
 body='''<p>السلم يتحدد برقمين: ارتفاع الطابق من الأرض للأرض، والدرجة التي تريد صعودها. والباقي يتبع.</p>
<h2>الخطوات</h2>
<ol><li>اقسم ارتفاع الطابق على القائمة المطلوبة، وقرّب للأعلى. هذا عدد القوائم.</li><li>اقسم الارتفاع على هذا العدد. هذا هو ارتفاع القائمة الحقيقي، وكل القوائم في القلبة يجب أن تساويه.</li><li>النوائم أقل بواحدة من القوائم، لأن آخر قائمة تصعد إلى منسوب الطابق الأعلى.</li><li>المسافة الأفقية = النوائم × النائمة. الميل = atan(القائمة ÷ النائمة). الرافدة = √(المسافة² + الارتفاع²).</li></ol>
'''+F('Risers = ceil(height ÷ wanted riser)\nReal riser = height ÷ risers\nTreads = risers − 1\nGoing = treads × tread\nPitch = atan(riser ÷ tread)\nStringer = √(going² + height²)')+'''
<h2>مثال محلول</h2>
<p>ارتفاع طابق 2.90 م، قائمة مطلوبة 0.17 م، نائمة 0.28 م، عرض 1.20 م.</p>
<ul><li>القوائم = 2.90 ÷ 0.17 = 17.06، أي 18 قائمة</li><li>القائمة الحقيقية = 2.90 ÷ 18 = 0.1611 م، نحو 16.1 سم</li><li>النوائم = 17، والمسافة الأفقية = 17 × 0.28 = 4.76 م</li><li>الميل = atan(0.1611 ÷ 0.28) = 29.9 درجة</li><li>الرافدة = √(4.76² + 2.90²) = 5.574 م</li><li>الراحة = 2 × 0.1611 + 0.28 = 0.602 م، داخل المدى المعتاد</li><li>خرسانة الدرجات = 17 × 0.5 × 0.1611 × 0.28 × 1.20 = 0.460 م³</li></ul>
<h2>انتبه إلى</h2>
<ul><li>قاعدة الراحة 2 × القائمة + النائمة بين 0.60 و0.64 م فحص جيد، لكن الأكواد المحلية تحدد الحدود.</li><li>قائمة أعلى من 0.18 م شديدة الانحدار للبيوت، وأقل من 0.15 م تهدر طول المسقط.</li><li>البسطات تقسم القلبة الطويلة وتُحسب من المسافة الأفقية لا من النوائم.</li><li>حجم الدرجات هو المنشورات المثلثية فقط. السلم الخرساني يحتاج بلاطة رافدة وبسطات وتسليحاً فوقها.</li></ul>'''))

ARTICLES['column-stirrups']=dict(tool='/stirrups',
en=dict(h1='How to count column stirrups, cutting length and weight',
 title='How to Count Column Stirrups (Number, Cutting Length, Weight) | EngiGrid',
 desc='Stirrup count from column height and spacing, cutting length with hooks, and steel weight, with a worked example.',
 card='Stirrup count, cutting length and steel weight for a column.',
 body='''<p>Stirrups are ordered as cut and bent bars, so you need three numbers: how many, how long each one is, and what the whole set weighs.</p>
<h2>How many</h2>
<p>Divide the column height by the spacing and add one, because there is a stirrup at the top and at the bottom:</p>
'''+F('Stirrups = floor(column height ÷ spacing) + 1')+'''
<h2>Cutting length</h2>
<p>Measure the tie on the bar centre line, from the cover to the outside of the stirrup, then add the two hooks:</p>
'''+F('Perimeter = 2 × ((b − 2 × cover) + (h − 2 × cover))\nHooks = 2 × 10 × bar diameter\nCutting length = perimeter + hooks')+'''
<h2>Weight</h2>
'''+F('Bar weight = π × d² ÷ 4 × 7850 ÷ 1,000,000 kg/m\nTotal weight = cutting length × bar weight × stirrups × columns')+'''
<h2>Worked example</h2>
<p>A column 3.00 m high, 0.30 × 0.50 m, cover 0.04 m, stirrups 8 mm at 0.15 m, one column, 5% waste.</p>
<ul><li>Stirrups = floor(3.00 ÷ 0.15) + 1 = 21</li><li>Perimeter = 2 × (0.22 + 0.42) = 1.28 m, hooks = 2 × 10 × 8 mm = 0.16 m</li><li>Cutting length = 1.44 m per stirrup</li><li>An 8 mm bar weighs 0.395 kg/m, so one stirrup is 0.568 kg</li><li>21 stirrups = 11.93 kg, and 12.53 kg with 5% waste</li></ul>
<h2>Things to watch</h2>
<ul><li>Spacing is often tighter at the column ends and at beam junctions. Check the drawing, then add those extra ties.</li><li>Bend deductions shorten the bar by a few centimetres. A small allowance in the waste covers it.</li><li>The main bars, laps and dowels are a separate item and usually weigh far more than the stirrups.</li><li>Weight uses the nominal diameter. Mill certificates state the real weight per meter.</li></ul>'''),
ar=dict(h1='كيف تحسب أساور العمود وطول القص والوزن',
 title='كيف تحسب أساور العمود (العدد وطول القص والوزن) | EngiGrid',
 desc='عدد الأساور من ارتفاع العمود والتباعد، وطول القص مع الخطافات، ووزن الحديد، مع مثال محلول.',
 card='عدد الأساور وطول القص ووزن الحديد لعمود.',
 body='''<p>الأساور تُطلب مقصوصة ومثنية، فتحتاج ثلاثة أرقام: كم عددها، وكم طول الواحد، وكم وزن المجموعة.</p>
<h2>العدد</h2>
<p>اقسم ارتفاع العمود على التباعد وأضف واحداً، لأن هناك سواراً في الأعلى وآخر في الأسفل:</p>
'''+F('Stirrups = floor(column height ÷ spacing) + 1')+'''
<h2>طول القص</h2>
<p>قِس السوار على محور القضيب، من الغطاء إلى الوجه الخارجي للسوار، ثم أضف الخطافين:</p>
'''+F('Perimeter = 2 × ((b − 2 × cover) + (h − 2 × cover))\nHooks = 2 × 10 × bar diameter\nCutting length = perimeter + hooks')+'''
<h2>الوزن</h2>
'''+F('Bar weight = π × d² ÷ 4 × 7850 ÷ 1,000,000 kg/m\nTotal weight = cutting length × bar weight × stirrups × columns')+'''
<h2>مثال محلول</h2>
<p>عمود بارتفاع 3.00 م ومقطع 0.30 × 0.50 م، غطاء 0.04 م، أساور 8 مم كل 0.15 م، عمود واحد، هدر 5%.</p>
<ul><li>الأساور = floor(3.00 ÷ 0.15) + 1 = 21</li><li>المحيط = 2 × (0.22 + 0.42) = 1.28 م، والخطافات = 2 × 10 × 8 مم = 0.16 م</li><li>طول القص = 1.44 م للسوار الواحد</li><li>وزن المتر لقطر 8 مم 0.395 كغ، فالسوار الواحد 0.568 كغ</li><li>21 سواراً = 11.93 كغ، و12.53 كغ مع هدر 5%</li></ul>
<h2>انتبه إلى</h2>
<ul><li>التباعد غالباً أقل عند طرفي العمود وعند التقاء الجوائز. راجع المخطط ثم أضف هذه الأساور الإضافية.</li><li>خصومات الثني تقصر القضيب ببضعة سنتيمترات، ويغطيها هامش صغير في الهدر.</li><li>الحديد الرئيسي والأطوال التماسية والأشاير بند منفصل، ووزنه عادة أكبر بكثير من الأساور.</li><li>الوزن بالأقطار الاسمية. وشهادات المصنع تذكر الوزن الحقيقي للمتر.</li></ul>'''))
ARTICLES['pipe-pressure-drop']=dict(tool='/pipe-pressure-drop',
en=dict(h1='Pressure drop in a pipe: the Darcy-Weisbach method',
 title='Pipe Pressure Drop: Darcy-Weisbach Formula and Example | EngiGrid',
 desc='How to calculate the pressure drop and head loss of water in a straight pipe with the Darcy-Weisbach equation, step by step with a worked example.',
 card='Velocity, Reynolds number, friction factor and pressure drop, with a worked example.',
 body='''<p>Water loses pressure as it flows through a pipe because of friction with the wall. You need that loss to size a pipe or to check that a pump can deliver the flow. The standard method is the Darcy-Weisbach equation.</p>
<h2>The steps</h2>
<ol><li>Velocity v = Q ÷ A, where A = π × D² ÷ 4. Use meters and cubic meters per second.</li><li>Reynolds number Re = ρ × v × D ÷ μ. It tells you whether the flow is laminar or turbulent.</li><li>Friction factor f. For laminar flow (Re below 2300) f = 64 ÷ Re. For turbulent flow use the Swamee-Jain formula, which needs the pipe roughness ε.</li><li>Pressure drop Δp = f × (L ÷ D) × ρ × v² ÷ 2.</li><li>Head loss = Δp ÷ (ρ × g), with g = 9.80665 m/s².</li></ol>
'''+F('Δp = f × (L ÷ D) × ρ × v² ÷ 2\nf = 0.25 ÷ [log10(ε ÷ (3.7 D) + 5.74 ÷ Re^0.9)]²')+'''
<h2>Worked example</h2>
<p>Water (1000 kg/m³, viscosity 1 mPa·s) at 10 L/s in a steel pipe with an internal diameter of 100 mm, roughness 0.045 mm, 100 m long.</p>
<ul><li>Area = π × 0.1² ÷ 4 = 0.007854 m²</li><li>Velocity = 0.010 ÷ 0.007854 = 1.273 m/s</li><li>Re = 1000 × 1.273 × 0.1 ÷ 0.001 = 127,324 (turbulent)</li><li>Friction factor f = 0.0196</li><li>Δp = 0.0196 × (100 ÷ 0.1) × 1000 × 1.273² ÷ 2 = 15,878 Pa = 15.88 kPa</li><li>Head loss = 15,878 ÷ (1000 × 9.80665) = 1.619 m</li></ul>
<p>Now the same flow in an 80 mm pipe: the velocity rises to 1.989 m/s and the pressure drop to 48.63 kPa. A pipe 20% smaller loses about three times more pressure, because the velocity enters the formula squared.</p>
<h2>Things to watch</h2>
<ul><li>Use the internal diameter, not the nominal size.</li><li>This is the straight pipe only. Add the losses of bends, valves and fittings separately.</li><li>Old pipes have rougher walls and lose more pressure than the roughness of a new pipe suggests.</li><li>Between Re 2300 and 4000 the flow is transitional and the friction factor is uncertain.</li><li>A velocity above about 3 m/s is high for most water pipes. Check your own design limits.</li></ul>
<p>The numbers above come from the same code as the calculator, so you can check them there.</p>'''),
ar=dict(h1='هبوط الضغط في الأنبوب: طريقة دارسي-فايسباخ',
 title='هبوط الضغط في الأنابيب: معادلة دارسي-فايسباخ ومثال | EngiGrid',
 desc='كيف تحسب هبوط الضغط وفاقد الضاغط للماء في أنبوب مستقيم بمعادلة دارسي-فايسباخ، خطوة بخطوة مع مثال محلول.',
 card='السرعة ورقم رينولدز ومعامل الاحتكاك وهبوط الضغط، مع مثال محلول.',
 body='''<p>يفقد الماء جزءاً من ضغطه أثناء جريانه في الأنبوب بسبب الاحتكاك مع الجدار. تحتاج هذا الفاقد لتحديد قطر الأنبوب أو للتأكد أن المضخة تستطيع تأمين التصريف. والطريقة المعتمدة هي معادلة دارسي-فايسباخ.</p>
<h2>الخطوات</h2>
<ol><li>السرعة v = Q ÷ A حيث A = π × D² ÷ 4. استخدم الأمتار والمتر المكعب في الثانية.</li><li>رقم رينولدز Re = ρ × v × D ÷ μ. يحدد إن كان الجريان صفحياً أو مضطرباً.</li><li>معامل الاحتكاك f. للجريان الصفحي (Re أقل من 2300) يكون f = 64 ÷ Re. وللمضطرب استخدم صيغة سوامي-جاين التي تحتاج خشونة الأنبوب ε.</li><li>هبوط الضغط Δp = f × (L ÷ D) × ρ × v² ÷ 2.</li><li>فاقد الضاغط = Δp ÷ (ρ × g) مع g = 9.80665 م/ث².</li></ol>
'''+F('Δp = f × (L ÷ D) × ρ × v² ÷ 2\nf = 0.25 ÷ [log10(ε ÷ (3.7 D) + 5.74 ÷ Re^0.9)]²')+'''
<p>حيث L طول الأنبوب وD قطره الداخلي وρ كثافة السائل.</p>
<h2>مثال محلول</h2>
<p>ماء (كثافة 1000 كغ/م³ ولزوجة 1 ملي باسكال·ث) بتصريف 10 لتر/ث في أنبوب فولاذي قطره الداخلي 100 مم وخشونته 0.045 مم وطوله 100 م.</p>
<ul><li>المساحة = π × 0.1² ÷ 4 = 0.007854 م²</li><li>السرعة = 0.010 ÷ 0.007854 = 1.273 م/ث</li><li>Re = 1000 × 1.273 × 0.1 ÷ 0.001 = 127,324 (جريان مضطرب)</li><li>معامل الاحتكاك f = 0.0196</li><li>Δp = 0.0196 × (100 ÷ 0.1) × 1000 × 1.273² ÷ 2 = 15,878 باسكال = 15.88 kPa</li><li>فاقد الضاغط = 15,878 ÷ (1000 × 9.80665) = 1.619 م</li></ul>
<p>وبالتصريف نفسه في أنبوب قطره 80 مم ترتفع السرعة إلى 1.989 م/ث ويرتفع هبوط الضغط إلى 48.63 kPa. أي أن أنبوباً أصغر بنسبة 20% يفقد ضغطاً أكبر بنحو ثلاثة أضعاف، لأن السرعة تدخل في المعادلة مربعة.</p>
<h2>انتبه إلى</h2>
<ul><li>استخدم القطر الداخلي لا الاسمي.</li><li>هذا للأنبوب المستقيم فقط. أضف فاقد الأكواع والصمامات والوصلات على حدة.</li><li>الأنابيب القديمة أخشن جداراً وتفقد ضغطاً أكبر مما توحي به خشونة الأنبوب الجديد.</li><li>بين Re يساوي 2300 و4000 يكون الجريان انتقالياً ومعامل الاحتكاك غير مؤكد.</li><li>السرعة فوق 3 م/ث تقريباً عالية لمعظم أنابيب الماء. راجع حدود تصميمك.</li></ul>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك.</p>'''))

ARTICLES['drain-pipe-slope-manning']=dict(tool='/pipe-slope',
en=dict(h1='Drain pipe slope and flow capacity with Manning',
 title='Drain Pipe Slope and Flow Capacity (Manning Equation) | EngiGrid',
 desc='How to find the slope of a drain pipe from invert levels, and the full-pipe flow and velocity with the Manning equation, with worked examples.',
 card='Slope from invert levels, then full-pipe flow and velocity with Manning.',
 body='''<p>A gravity drain works only if the pipe falls steadily in the flow direction. Two questions come up on every job: what slope does the pipe have, and how much flow can it carry at that slope.</p>
<h2>Step 1: the slope</h2>
'''+F('Slope % = (upstream invert - downstream invert) ÷ length × 100\nRatio = 1 : (length ÷ fall)')+'''
<p>Invert levels are the levels of the pipe bottom inside. Length is the horizontal distance. Example: inverts of 100.00 m upstream and 99.00 m downstream over 50 m give a fall of 1.000 m, a slope of 2.000% and a ratio of 1 : 50. Another run falls from 102.35 to 101.85 over 40 m: fall 0.500 m, slope 1.250%, ratio 1 : 80.</p>
<h2>Step 2: the full-pipe flow</h2>
'''+F('R = D ÷ 4 (circular pipe flowing full)\nV = (1 ÷ n) × R^(2/3) × S^(1/2)\nQ = V × π × D² ÷ 4')+'''
<p>D is the internal diameter in meters, S the slope as a fraction (1% = 0.01) and n the Manning roughness. A common value for smooth pipe is 0.013, but use the figure for your pipe material.</p>
<h2>Worked example</h2>
<p>A 300 mm pipe at 1% with n = 0.013.</p>
<ul><li>R = 0.3 ÷ 4 = 0.075 m</li><li>V = (1 ÷ 0.013) × 0.075^(2/3) × 0.01^(1/2) = 1.368 m/s</li><li>Area = π × 0.3² ÷ 4 = 0.07069 m²</li><li>Q = 1.368 × 0.07069 = 0.0967 m³/s = 96.7 L/s (348.1 m³/h)</li></ul>
<p>The same 300 mm pipe at 0.5% carries 68.4 L/s at 0.967 m/s. A 200 mm pipe at 1% carries 32.8 L/s at 1.044 m/s, and at 2% it carries 46.4 L/s at 1.476 m/s. Doubling the slope raises the flow by about 41%, because flow grows with the square root of the slope.</p>
<h2>Things to watch</h2>
<ul><li>These are full-pipe values. A real drain usually runs partly full, so its flow and velocity are lower.</li><li>Too little slope lets solids settle. Too much makes the flow fast and wears the pipe. Check your local code for the minimum slope and the velocity limits.</li><li>Use the internal diameter and the roughness of the actual material.</li><li>Invert levels, not the ground levels, give the slope.</li></ul>
<p>The numbers above come from the same code as the calculator, so you can check them there.</p>'''),
ar=dict(h1='ميل أنبوب الصرف وتصريفه بمعادلة مانينغ',
 title='ميل أنبوب الصرف والتصريف بمعادلة مانينغ: شرح ومثال | EngiGrid',
 desc='كيف تحسب ميل أنبوب الصرف من مناسيب القاع، وتصريف الأنبوب الممتلئ وسرعته بمعادلة مانينغ، مع أمثلة محلولة.',
 card='الميل من مناسيب القاع، ثم التصريف والسرعة للأنبوب الممتلئ بمانينغ.',
 body='''<p>لا يعمل الصرف بالجاذبية إلا إذا كان للأنبوب هبوط مستمر باتجاه الجريان. وفي كل مشروع يظهر سؤالان: ما ميل الأنبوب، وكم يستطيع أن يحمل من التصريف عند هذا الميل.</p>
<h2>الخطوة 1: الميل</h2>
'''+F('Slope % = (upstream invert - downstream invert) ÷ length × 100\nRatio = 1 : (length ÷ fall)')+'''
<p>منسوب القاع هو منسوب الجزء السفلي من داخل الأنبوب، والطول هو المسافة الأفقية. مثال: منسوب القاع 100.00 م عند المنبع و99.00 م عند المصب على طول 50 م، فالهبوط 1.000 م والميل 2.000% والنسبة 1 : 50. ومثال آخر: مقطع ينزل من 102.35 إلى 101.85 على 40 م، فالهبوط 0.500 م والميل 1.250% والنسبة 1 : 80.</p>
<h2>الخطوة 2: التصريف للأنبوب الممتلئ</h2>
'''+F('R = D ÷ 4\nV = (1 ÷ n) × R^(2/3) × S^(1/2)\nQ = V × π × D² ÷ 4')+'''
<p>حيث D القطر الداخلي بالمتر وS الميل ككسر (1% يساوي 0.01) وn معامل خشونة مانينغ، والقيمة الشائعة للأنبوب الأملس 0.013، لكن استخدم قيمة مادة أنبوبك. وR هو نصف القطر الهيدروليكي.</p>
<h2>مثال محلول</h2>
<p>أنبوب 300 مم بميل 1% ومعامل n = 0.013.</p>
<ul><li>R = 0.3 ÷ 4 = 0.075 م</li><li>V = (1 ÷ 0.013) × 0.075^(2/3) × 0.01^(1/2) = 1.368 م/ث</li><li>المساحة = π × 0.3² ÷ 4 = 0.07069 م²</li><li>Q = 1.368 × 0.07069 = 0.0967 م³/ث = 96.7 لتر/ث (348.1 م³/ساعة)</li></ul>
<p>الأنبوب نفسه 300 مم بميل 0.5% يحمل 68.4 لتر/ث بسرعة 0.967 م/ث. وأنبوب 200 مم بميل 1% يحمل 32.8 لتر/ث بسرعة 1.044 م/ث، وبميل 2% يحمل 46.4 لتر/ث بسرعة 1.476 م/ث. مضاعفة الميل ترفع التصريف نحو 41% فقط، لأن التصريف يتناسب مع الجذر التربيعي للميل.</p>
<h2>انتبه إلى</h2>
<ul><li>هذه قيم الأنبوب الممتلئ. الصرف الفعلي يجري غالباً ممتلئاً جزئياً، فتصريفه وسرعته أقل.</li><li>الميل القليل جداً يسمح بترسب المواد الصلبة، والكبير جداً يسرّع الجريان ويبلي الأنبوب. راجع الكود المحلي للحد الأدنى للميل وحدود السرعة.</li><li>استخدم القطر الداخلي وخشونة المادة الفعلية.</li><li>مناسيب القاع هي التي تعطي الميل، لا مناسيب الأرض.</li></ul>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك.</p>'''))

ARTICLES['motor-torque-kw-rpm']=dict(tool='/motor',
en=dict(h1='Motor torque from kW and rpm, and slip',
 title='Motor Torque from kW and rpm: Formula, Slip and Example | EngiGrid',
 desc='How to calculate the torque of an electric motor from power and speed, the 9549 rule, and synchronous speed and slip, with worked examples.',
 card='Torque from kW and rpm, synchronous speed and slip, with worked examples.',
 body='''<p>The nameplate of a motor gives power and speed. Torque, the turning force on the shaft, is what the driven machine actually asks for. You get it from those two numbers.</p>
<h2>The formulas</h2>
'''+F('ω (rad/s) = rpm × 2π ÷ 60\nTorque (N·m) = power (W) ÷ ω\nQuick rule: torque ≈ 9549 × kW ÷ rpm')+'''
<h2>Worked example</h2>
<p>A 15 kW motor at 1450 rpm.</p>
<ul><li>ω = 1450 × 2π ÷ 60 = 151.84 rad/s</li><li>Torque = 15,000 ÷ 151.84 = 98.79 N·m</li><li>Quick rule: 9549 × 15 ÷ 1450 = 98.8 N·m</li></ul>
<p>Speed matters as much as power. The same 15 kW at 1000 rpm gives 143.24 N·m, about 45% more. And a 7.5 kW motor gives 24.70 N·m at 2900 rpm but 49.39 N·m at 1450 rpm, exactly double, because the speed is halved.</p>
<h2>Synchronous speed and slip</h2>
'''+F('Synchronous speed ns = 120 × f ÷ poles\nSlip % = (ns - n) ÷ ns × 100')+'''
<p>An induction motor always runs a little below the speed of its rotating field. A 4-pole motor on 50 Hz has ns = 120 × 50 ÷ 4 = 1500 rpm. At 1450 rpm the slip is (1500 - 1450) ÷ 1500 × 100 = 3.33%. A 2-pole motor (ns = 3000 rpm) at 2900 rpm also has a slip of 3.33%, and a 6-pole motor (ns = 1000 rpm) at 960 rpm has 4.00%.</p>
<h2>Things to watch</h2>
<ul><li>Use the rated speed from the nameplate, not the synchronous speed, to get the rated torque.</li><li>This is the torque at the rated point. Starting torque and peak torque are different and come from the motor data sheet.</li><li>A gearbox changes speed and torque, with torque going up as speed goes down. Use the speed at the shaft you are looking at.</li><li>The number of poles must be even.</li></ul>
<p>The numbers above come from the same code as the calculator, so you can check them there.</p>'''),
ar=dict(h1='عزم المحرك من الكيلوواط والدورات، والانزلاق',
 title='عزم المحرك من kW وrpm: الصيغة والانزلاق ومثال | EngiGrid',
 desc='كيف تحسب عزم المحرك الكهربائي من القدرة والسرعة، وقاعدة 9549، والسرعة التزامنية والانزلاق، مع أمثلة محلولة.',
 card='العزم من kW وrpm والسرعة التزامنية والانزلاق، مع أمثلة محلولة.',
 body='''<p>تعطيك لوحة المحرك القدرة والسرعة. أما العزم، أي قوة الدوران على العمود، فهو ما تطلبه الآلة المحمولة فعلاً. وتحصل عليه من هذين الرقمين.</p>
<h2>الصيغ</h2>
'''+F('ω (rad/s) = rpm × 2π ÷ 60\nTorque (N·m) = power (W) ÷ ω\nQuick rule: torque ≈ 9549 × kW ÷ rpm')+'''
<p>حيث ω السرعة الزاوية وrpm عدد الدورات في الدقيقة.</p>
<h2>مثال محلول</h2>
<p>محرك 15 kW بسرعة 1450 rpm.</p>
<ul><li>ω = 1450 × 2π ÷ 60 = 151.84 راديان/ث</li><li>العزم = 15,000 ÷ 151.84 = 98.79 نيوتن·م</li><li>بالقاعدة السريعة: 9549 × 15 ÷ 1450 = 98.8 نيوتن·م</li></ul>
<p>السرعة مهمة بقدر القدرة. فالـ 15 kW نفسها عند 1000 rpm تعطي 143.24 نيوتن·م، أي أكثر بنحو 45%. ومحرك 7.5 kW يعطي 24.70 نيوتن·م عند 2900 rpm و49.39 نيوتن·م عند 1450 rpm، أي الضعف تماماً لأن السرعة صارت النصف.</p>
<h2>السرعة التزامنية والانزلاق</h2>
'''+F('ns = 120 × f ÷ poles\nSlip % = (ns - n) ÷ ns × 100')+'''
<p>حيث f التردد وpoles عدد الأقطاب وns السرعة التزامنية وn السرعة الفعلية. يدور المحرك الحثي دائماً أبطأ قليلاً من المجال الدوار. محرك بأربعة أقطاب على 50 هرتز سرعته التزامنية 120 × 50 ÷ 4 = 1500 rpm. وعند 1450 rpm يكون الانزلاق (1500 - 1450) ÷ 1500 × 100 = 3.33%. ومحرك بقطبين (3000 rpm) عند 2900 rpm له الانزلاق نفسه 3.33%، ومحرك بستة أقطاب (1000 rpm) عند 960 rpm انزلاقه 4.00%.</p>
<h2>انتبه إلى</h2>
<ul><li>استخدم السرعة المقننة من لوحة المحرك لا السرعة التزامنية للحصول على العزم المقنن.</li><li>هذا العزم عند النقطة المقننة. عزم الإقلاع والعزم الأقصى مختلفان ويأتيان من ورقة بيانات المحرك.</li><li>علبة التروس تغيّر السرعة والعزم، فيزيد العزم كلما نقصت السرعة. استخدم السرعة عند العمود الذي تنظر إليه.</li><li>يجب أن يكون عدد الأقطاب زوجياً.</li></ul>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك.</p>'''))

ARTICLES['electrical-engineering-calculations']=dict(tool='/electrical',
en=dict(h1='What you calculate in electrical work, and how to check it',
 title='Electrical Calculations: Load, Drop, Fault Level, Lighting | EngiGrid',
 desc='The core electrical numbers: load current, voltage drop, power factor correction, transformer size, conduit fill, fault level and lighting, with hand checks.',
 card='Load current, voltage drop, power factor, transformer size, fault level and lighting.',
 body='''<p>Electrical design answers a chain of questions. How much current does the load draw? What cable and what drop does that give? What does the transformer have to supply, and how much fault current can reach the boards? How much light does the room get?</p>
<h2>What you calculate</h2>
<ul><li>Load current and apparent power from the power and the power factor.</li><li>Voltage drop along the cable, and the smallest standard size that meets the drop limit.</li><li>Power factor correction: the kVAR that lifts the factor to what the supply asks for.</li><li>Transformer size from the load, the demand factor and a spare allowance.</li><li>Motor full load current from the rating, the efficiency and the power factor.</li><li>Conduit fill, the earthing conductor section, and the short-circuit current at the board.</li><li>Lighting by the lumen method: how many fittings give the required lux.</li></ul>
'''+F('I = P ÷ (√3 × V × cos φ)\nDrop = k × I × L × (R × cos φ + X × sin φ)\nQc = P × (tan φ1 - tan φ2)\nIsc = kVA × 1000 ÷ (√3 × V × Z%)\nN = E × A ÷ (Φ × UF × MF)')+'''
<h2>Worked example</h2>
<p>A 100 kW load at power factor 0.75 on 400 V three-phase draws 192.45 A. Correcting it to 0.95 needs 55.32 kvar of capacitors and drops the current to 151.93 A, about 21% less. A 200 kW load at 0.9 with 80% demand and 20% spare needs 213.33 kVA, so the next standard transformer is 250 kVA, loaded to 71.1%. A 15 kW motor at 400 V, 0.9 power factor and 92% efficiency draws 26.15 A. Three 8.5 mm conductors need more than a 25 mm conduit at 40% fill, which takes only two. A 1,000 kVA transformer at 5% impedance gives 28.9 kA at 400 V. A 10 by 8 m room at 300 lux with 3,000 lm fittings, 0.6 utilisation and 0.8 maintenance needs 17 fittings, which give 306 lux.</p>
<h2>How to verify a result</h2>
<ul><li>Work the power back from the current: √3 × 400 × 24.06 × 0.9 = 15 kW. If it does not come back, the units are wrong.</li><li>Turn the drop into a percentage of the supply voltage before comparing it with a limit.</li><li>Check that the correction kVAR is smaller than the load kVA, and that the current falls by the ratio of the power factors.</li><li>Check the transformer loading: the standard size divided into the load should land near 70 to 80%, not 100%.</li><li>Check the fault level against the rating of the switchgear, not only against the transformer.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Ampacity tables, grouping, ambient temperature and derating.</li><li>Protection settings, discrimination and cable damage curves.</li><li>Motor starting current and the temporary dip it causes.</li><li>Harmonics and unbalanced loads.</li></ul>
<p>Each calculator shows its formula, so a result you cannot reproduce by hand is a result to check again.</p>'''),
ar=dict(h1='شو بتحسب بالكهرباء وكيف تتحقق من النتيجة',
 title='حسابات الكهرباء: التيار والهبوط ومعامل القدرة والقصر والإنارة | EngiGrid',
 desc='الأرقام الكهربائية الأساسية: تيار الحمل وهبوط الجهد وتصحيح معامل القدرة وتحجيم المحول وتعبئة المواسير وتيار القصر والإنارة، مع فحوص يدوية.',
 card='التيار والهبوط ومعامل القدرة والمحول وتيار القصر والإنارة.',
 body='''<p>التصميم الكهربائي سلسلة أسئلة: كم يسحب الحمل من تيار؟ وأي كابل وأي هبوط يعطي ذلك؟ وقديش لازم يغذي المحول، وقديش تيار القصر بيوصل للوحات؟ وقديش الإنارة بالغرفة؟</p>
<h2>شو بتحسب</h2>
<ul><li>تيار الحمل والقدرة الظاهرية من القدرة ومعامل القدرة.</li><li>هبوط الجهد على الكابل، وأصغر مقطع قياسي يحقق حد الهبوط.</li><li>تصحيح معامل القدرة: كم kVAR لازم لرفعه للقيمة المطلوبة.</li><li>حجم المحول من الحمل ومعامل الطلب وهامش احتياطي.</li><li>تيار الحمل الكامل للمحرك من قدرته وكفاءته ومعامل قدرته.</li><li>تعبئة المواسير ومقطع موصل التأريض وتيار القصر عند اللوحة.</li><li>الإنارة بطريقة اللومن: كم وحدة تعطي اللوكس المطلوب.</li></ul>
'''+F('I = P ÷ (√3 × V × cos φ)\nDrop = k × I × L × (R × cos φ + X × sin φ)\nQc = P × (tan φ1 - tan φ2)\nIsc = kVA × 1000 ÷ (√3 × V × Z%)\nN = E × A ÷ (Φ × UF × MF)')+'''
<h2>مثال محلول</h2>
<p>حمل 100 kW بمعامل قدرة 0.75 على 400 فولت ثلاثة أطوار يسحب 192.45 أمبير. ورفعه إلى 0.95 يحتاج 55.32 kvar مكثفات وينزل التيار إلى 151.93 أمبير أي أقل بنحو 21%. وحمل 200 kW بمعامل 0.9 وطلب 80% واحتياط 20% يحتاج 213.33 kVA، فأقرب محول قياسي 250 kVA بحمل 71.1%. ومحرك 15 kW على 400 فولت بمعامل 0.9 وكفاءة 92% يسحب 26.15 أمبير. وتلات موصلات بقطر 8.5 مم ما تدخل ماسورة 25 مم بحد تعبئة 40%، اللي بتاخد موصلين فقط. ومحول 1,000 kVA بمعاوقة 5% يعطي 28.9 كيلو أمبير عند 400 فولت. وغرفة 10×8 م بإنارة 300 لوكس ووحدات 3,000 لومن واستعمال 0.6 وصيانة 0.8 تحتاج 17 وحدة تعطي 306 لوكس.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>رجّع القدرة من التيار: √3 × 400 × 24.06 × 0.9 = 15 kW. إذا ما رجعت، فالوحدات غلط.</li><li>حوّل الهبوط إلى نسبة من جهد التغذية قبل مقارنته بالحد.</li><li>تأكد أن الـkVAR التصحيحية أصغر من القدرة الظاهرية للحمل، وأن التيار نزل بنسبة معاملي القدرة.</li><li>راجع تحميل المحول: المقاس القياسي مقسوماً على الحمل لازم يقع قرب 70 إلى 80%، لا 100%.</li><li>قارن تيار القصر بقدرة القواطع واللوحات، لا بالمحول وحده.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>جداول سعة الحمل والتجميع ودرجة الحرارة والتخفيض.</li><li>إعدادات الحماية والانتقائية ومنحنيات تحمل الكابل.</li><li>تيار إقلاع المحرك والهبوط المؤقت اللي يسببه.</li><li>التوافقيات والأحمال غير المتوازنة.</li></ul>
<p>كل حاسبة بتعرض صيغتها، فأي نتيجة ما بتقدر تعيدها باليد هي نتيجة بدها مراجعة.</p>'''))

ARTICLES['mechanical-engineering-calculations']=dict(tool='/mechanical',
en=dict(h1='What you calculate in mechanical work, and how to check it',
 title='Mechanical Calculations: Pump, Fan, Drives, Bearings, LMTD | EngiGrid',
 desc='The core mechanical numbers: pipe velocity and drop, pump total head, fan laws, belt and chain drives, bearing life and LMTD, with hand checks.',
 card='Pump head, fan laws, drives, bearing life and LMTD, with hand checks.',
 body='''<p>Mechanical work follows one chain: a flow moves through a pipe, the pipe costs pressure, a pump or a fan pays that cost, a motor drives it, and a bearing carries the load. Each link has one number that decides the next.</p>
<h2>What you calculate</h2>
<ul><li>Velocity and pressure drop in a pipe from the flow, the diameter and the roughness.</li><li>Pump total head: static lift, discharge pressure and friction, then the shaft power and the motor size.</li><li>Motor torque from the power and the speed.</li><li>Fan laws: what happens to flow, pressure and power when the speed changes.</li><li>Belt and chain drives: the ratio, the pulley or sprocket sizes and the belt or chain length.</li><li>Bearing life in hours from the dynamic rating and the equivalent load.</li><li>The log mean temperature difference that sizes a heat exchanger.</li></ul>
'''+F('Δp = f × (L ÷ D) × ρ × v² ÷ 2\nTDH = static + discharge + friction\nP = ρ × g × Q × H ÷ η\nT = 9550 × kW ÷ rpm\nQ2 ÷ Q1 = n2 ÷ n1, H2 ÷ H1 = (n2 ÷ n1)², P2 ÷ P1 = (n2 ÷ n1)³\nL10 = (C ÷ P)³ × 10⁶ ÷ (60 × n)')+'''
<h2>Worked example</h2>
<p>10 L/s in a 100 mm steel pipe runs at 1.273 m/s with a pressure drop of 15.88 kPa over 100 m. A pump lifting 5 m with 25 m discharge and 4 m friction has a total head of 34 m, which at 10 L/s and 70% efficiency is 0.927 kW hydraulically and 1.324 kW at the shaft. A 15 kW motor at 1450 rpm gives 98.79 N m. Raising a fan from 1450 to 1740 rpm, a ratio of 1.2, takes 5 m³/s to 6 m³/s, 500 Pa to 720 Pa and 7.5 kW to 12.96 kW. A belt drive from 1450 to 725 rpm with 600 mm between centres uses 200 and 400 mm pulleys and a 2159 mm belt. A bearing rated 30 kN carrying 5 kN at 1450 rpm lasts 2,483 hours, so a 20,000 hour target needs a rating of 60.1 kN. A counter-flow exchanger from 90 to 60 °C against 20 to 40 °C has an LMTD of 44.8 K.</p>
<h2>How to verify a result</h2>
<ul><li>Close the flow loop: velocity times area must give back the flow you started with.</li><li>Follow the power chain: every efficiency makes the number bigger, never smaller.</li><li>Check the fan laws by their exponents. Flow follows the speed, pressure its square, power its cube.</li><li>Check the drive ratio against the pulley or sprocket sizes, and the belt length against the centres.</li><li>Compare the bearing life with the target: a life far short of it means a bigger bearing, not a longer grease interval.</li><li>Check that the LMTD is smaller than both terminal differences, which it always is.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Fittings, valves and bends, which add their own losses.</li><li>NPSH, cavitation and system curves at the operating point.</li><li>Belt slip, chain lubrication and drive service factors.</li><li>Fouling, and the exchanger area that goes with it.</li></ul>
<p>The calculators show the formula behind each result, so a number you cannot reproduce by hand is a number to check again.</p>'''),
ar=dict(h1='شو بتحسب بالميكانيك وكيف تتحقق من النتيجة',
 title='حسابات ميكانيكية: المضخة والمروحة والسيور والرولمان وLMTD | EngiGrid',
 desc='الأرقام الميكانيكية الأساسية: سرعة الأنبوب وهبوطه، وهيد المضخة، وقوانين المروحة، والسيور والسلاسل، وعمر الرولمان، وفرق الحرارة اللوغاريتمي، مع فحوص يدوية.',
 card='هيد المضخة وقوانين المروحة والسيور والرولمان وLMTD، مع فحوص يدوية.',
 body='''<p>الشغل الميكانيكي سلسلة واحدة: تصريف يتحرك بأنبوب، والأنبوب بيكلّف ضغط، والمضخة أو المروحة بتدفع هالكلفة، والمحرك بيدوّرها، والرولمان بيحمل الحمل. وكل حلقة فيها رقم بيحدد اللي بعده.</p>
<h2>شو بتحسب</h2>
<ul><li>السرعة وهبوط الضغط بأنبوب من التصريف والقطر والخشونة.</li><li>الهيد الكلي للمضخة: الرفع الساكن وضغط الطرد والاحتكاك، ثم قدرة العمود وحجم المحرك.</li><li>عزم المحرك من القدرة والسرعة.</li><li>قوانين المروحة: شو بيصير بالتصريف والضغط والقدرة لما تتغير السرعة.</li><li>نقل الحركة بالسيور والسلاسل: النسبة وأقطار البكرات وطول السير أو السلسلة.</li><li>عمر الرولمان بالساعات من التحميل الديناميكي والحمل المكافئ.</li><li>فرق الحرارة اللوغاريتمي اللي بيحدد مساحة المبادل الحراري.</li></ul>
'''+F('Δp = f × (L ÷ D) × ρ × v² ÷ 2\nTDH = static + discharge + friction\nP = ρ × g × Q × H ÷ η\nT = 9550 × kW ÷ rpm\nL10 = (C ÷ P)³ × 10⁶ ÷ (60 × n)')+'''
<h2>مثال محلول</h2>
<p>10 لتر/ث بأنبوب فولاذي 100 مم سرعته 1.273 م/ث وهبوط ضغطه 15.88 kPa على 100 م. ومضخة ترفع 5 م بطرد 25 م واحتكاك 4 م هيدها الكلي 34 م، أي 0.927 kW هيدروليكياً و1.324 kW على العمود عند 10 لتر/ث وكفاءة 70%. ومحرك 15 kW عند 1450 دورة/دقيقة يعطي 98.79 نيوتن·م. ورفع سرعة مروحة من 1450 إلى 1740 دورة/دقيقة، أي نسبة 1.2، ينقل التصريف من 5 إلى 6 م³/ث والضغط من 500 إلى 720 باسكال والقدرة من 7.5 إلى 12.96 kW. وسير من 1450 إلى 725 دورة/دقيقة بمسافة 600 مم بين المحورين يستخدم بكرات 200 و400 مم وسير 2159 مم. ورولمان تحميله 30 كيلونيوتن ويحمل 5 كيلونيوتن عند 1450 دورة/دقيقة يعيش 2,483 ساعة، فهدف 20,000 ساعة يحتاج تحميلاً 60.1 كيلونيوتن. ومبادل تيار متعاكس من 90 إلى 60 مئوية مقابل 20 إلى 40 يعطي LMTD 44.8 كلفن.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>أغلق حلقة التصريف: السرعة × المساحة لازم ترجع لك التصريف اللي بدأت منه.</li><li>اتبع سلسلة القدرة: كل كفاءة تكبّر الرقم، ولا تصغّره أبداً.</li><li>تحقق من قوانين المروحة بأسسها: التصريف مع السرعة، والضغط مع مربعها، والقدرة مع مكعبها.</li><li>راجع نسبة النقل مقابل أقطار البكرات، وطول السير مقابل المسافة بين المحورين.</li><li>قارن عمر الرولمان بالهدف: عمر أقصر بكثير يعني رولمان أكبر، لا فترة تشحيم أطول.</li><li>تأكد أن الـLMTD أصغر من فرقي الطرفين، وهو دائماً كذلك.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>الوصلات والصمامات والأكواع، ولها فواقدها.</li><li>NPSH والكهفية ومنحنى المنظومة عند نقطة التشغيل.</li><li>انزلاق السير وتشحيم السلسلة ومعامل خدمة النقل.</li><li>التلوث والمساحة الإضافية اللي بيطلبها المبادل.</li></ul>
<p>الحاسبات بتعرض الصيغة وراء كل نتيجة، فأي رقم ما بتقدر تعيده باليد هو رقم بدّه مراجعة.</p>'''))

ARTICLES['hvac-engineering-calculations']=dict(tool='/hvac',
en=dict(h1='What you calculate in HVAC work, and how to check it',
 title='HVAC Calculations: Cooling Load, Duct Size, Air Changes | EngiGrid',
 desc='The core HVAC numbers: cooling load from the fabric and the internal gains, duct size from flow and velocity, air changes per hour and chilled water flow, with hand checks.',
 card='Cooling load, duct size, air changes and chilled water flow, with hand checks.',
 body='''<p>An HVAC design answers four questions in order: how much heat the space gains, how much air must move to carry it away, how big the duct is, and how much chilled water feeds the coil. Each answer is the input to the next.</p>
<h2>What you calculate</h2>
<ul><li>Cooling load from the fabric, the people, the lights, the equipment and the ventilation air, split into sensible and latent.</li><li>Duct size from the flow and the velocity you allow.</li><li>Air changes per hour from the room volume and the supply flow.</li><li>Chilled water flow from the coil load and the temperature difference.</li></ul>
'''+F('Q fabric = area × U × ΔT\nQ sensible = fabric + people × 75 + lights + equipment + 1.2 × L/s × ΔT\nQ latent = people × 55\nA = Q ÷ v, and D = √(4A ÷ π)\nAir changes = m³/h ÷ room volume\nChilled water m³/h = kW ÷ (1.163 × ΔT)')+'''
<h2>Worked example</h2>
<p>A 20 m² office with U = 2.5 W/m²K and a 10 K difference gains 500 W through the fabric. Two people add 150 W sensible and 110 W latent, and with 200 W of lighting and 300 W of equipment the room needs 1.15 kW sensible and 0.11 kW latent, which is 1.26 kW in total at a sensible heat ratio of 0.91.</p>
<p>Moving 500 L/s at 5 m/s needs a duct of 0.1 m², which is 357 mm round or 447 by 224 mm rectangular. A 60 m³ room on 360 m³/h has 6 air changes an hour. A 10 kW coil with a 5 K difference needs 1.718 m³/h of chilled water.</p>
<h2>How to verify a result</h2>
<ul><li>Check the load per m² against the room type. Offices usually sit near 80 to 120 W/m², and a figure far outside that needs the assumptions checked.</li><li>Check the sensible heat ratio. With no latent gain it is 1.0, and a low ratio means the coil has to do a lot of dehumidifying.</li><li>Check the duct velocity: 4 to 6 m/s is normal for a main run, and above 8 m/s the duct becomes noisy.</li><li>Turn the air change rate back into flow, and the flow back into velocity, to close the loop.</li><li>Check that the chilled water difference of 5 to 7 K gives a flow you can actually pump.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Solar gain through glass, which needs the orientation and the shading.</li><li>Fresh air rates required by your local code.</li><li>Duct pressure loss and fan selection.</li><li>Part load, controls and humidity control.</li></ul>
<p>Use the number as a design starting point, then check it against the room and the equipment you are actually installing.</p>'''),
ar=dict(h1='شو بتحسب بتهوية وتكييف المباني وكيف تتحقق من النتيجة',
 title='حسابات التكييف: حمل التبريد ومقطع الدكت وتبديل الهواء | EngiGrid',
 desc='أرقام التكييف الأساسية: حمل التبريد من الجدران والأحمال الداخلية، ومقطع الدكت من التصريف والسرعة، وتبديل الهواء بالساعة، وتصريف الماء المبرد، مع فحوص يدوية.',
 card='حمل التبريد ومقطع الدكت وتبديل الهواء وتصريف الماء المبرد، مع فحوص يدوية.',
 body='''<p>تصميم التكييف بجاوب على أربع أسئلة بالترتيب: كم حرارة تكسبها الغرفة، وكم هواء لازم يمر ليشيلها، وشو مقطع الدكت، وكم ماء مبرد يغذي الملف. وكل جواب هو مدخل اللي بعده.</p>
<h2>شو بتحسب</h2>
<ul><li>حمل التبريد من الجدران والأشخاص والإنارة والمعدات وهواء التهوية، مقسّماً إلى محسوس وكامن.</li><li>مقطع الدكت من التصريف والسرعة المسموحة.</li><li>تبديل الهواء بالساعة من حجم الغرفة وتصريف التغذية.</li><li>تصريف الماء المبرد من حمل الملف وفرق الحرارة.</li></ul>
'''+F('Q fabric = area × U × ΔT\nQ sensible = fabric + people × 75 + lights + equipment + 1.2 × L/s × ΔT\nQ latent = people × 55\nA = Q ÷ v, and D = √(4A ÷ π)\nAir changes = m³/h ÷ room volume\nChilled water m³/h = kW ÷ (1.163 × ΔT)')+'''
<h2>مثال محلول</h2>
<p>مكتب 20 م² بمعامل U = 2.5 واط/م²كلفن وفرق 10 كلفن يكسب 500 واط عبر الجدران. وشخصان يضيفان 150 واط محسوس و110 واط كامن، ومع 200 واط إنارة و300 واط معدات تحتاج الغرفة 1.15 kW محسوس و0.11 kW كامن، أي 1.26 kW إجمالاً بنسبة حرارة محسوسة 0.91.</p>
<p>وتحريك 500 لتر/ث بسرعة 5 م/ث يحتاج دكت 0.1 م² أي 357 مم دائري أو 447×224 مم مستطيل. وغرفة 60 م³ على 360 م³/س فيها 6 تبديلات هواء بالساعة. وملف 10 kW بفرق 5 كلفن يحتاج 1.718 م³/س ماء مبرد.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>قارن الحمل لكل متر مربع بنوع الغرفة: المكاتب عادة بين 80 و120 واط/م²، ورقم بعيد عن هالمجال بيحتاج مراجعة الافتراضات.</li><li>راجع نسبة الحرارة المحسوسة: بدون حمل كامن تكون 1.0، ونسبة قليلة تعني أن الملف لازم يجفف هواءً كثيراً.</li><li>راجع سرعة الدكت: 4 إلى 6 م/ث طبيعية للخط الرئيسي، وفوق 8 م/ث يصير الدكت مزعج الصوت.</li><li>رجّع تبديل الهواء إلى تصريف، والتصريف إلى سرعة، لتغلق الحلقة.</li><li>تأكد أن فرق حرارة الماء المبرد بين 5 و7 كلفن يعطي تصريفاً قابلاً للضخ.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>الكسب الشمسي من الزجاج، ويحتاج اتجاه الواجهة والتظليل.</li><li>معدلات الهواء النقي حسب الكود المحلي.</li><li>فاقد ضغط الدكت واختيار المروحة.</li><li>الحمل الجزئي والتحكم والرطوبة.</li></ul>
<p>خُد الرقم كنقطة بداية للتصميم، ثم راجعه على الغرفة والمعدات اللي رح تركّبها فعلاً.</p>'''))

ARTICLES['chemical-engineering-calculations']=dict(tool='/chem',
en=dict(h1='What you calculate in chemical work, and how to check it',
 title='Chemical Engineering Calculations: Velocity, Cv, Residence | EngiGrid',
 desc='The core process numbers: pipe velocity and Reynolds number, valve Cv, residence time and dilution, with a worked example and hand checks.',
 card='Velocity and Reynolds, valve Cv, residence time and dilution, with hand checks.',
 body='''<p>Most process questions are about how fast a fluid moves, how much a valve passes, how long it stays in a vessel, and how far a solution must be diluted. All four are simple arithmetic once the units are consistent.</p>
<h2>What you calculate</h2>
<ul><li>Velocity and Reynolds number from the flow, the diameter, the density and the viscosity. The Reynolds number decides whether the flow is laminar or turbulent.</li><li>Valve Cv from the flow, the pressure drop and the specific gravity.</li><li>Residence time from the vessel volume and the flow.</li><li>Dilution from C1 × V1 = C2 × V2.</li></ul>
'''+F('v = Q ÷ (π × D² ÷ 4)\nRe = ρ × v × D ÷ μ\nCv = Q × √(SG ÷ ΔP)\nτ = V ÷ Q, and C1 × V1 = C2 × V2')+'''
<h2>Worked example</h2>
<p>Water at 10 L/s in a 100 mm pipe, density 1,000 kg/m³ and viscosity 0.001 Pa s, runs at 1.273 m/s with a Reynolds number of 127,324, so the flow is turbulent.</p>
<p>A valve passing 10 m³/h of water, specific gravity 1, at a drop of 1 bar needs a Cv of 10, which is Kv 8.65. A 5 m³ tank with 10 m³/h through it holds the liquid for 0.5 h, which is 30 minutes. Diluting a 10% stream down to 2% takes five times the volume: 10 m³ a day becomes 50 m³ a day, so 40 m³ of water is added.</p>
<h2>How to verify a result</h2>
<ul><li>Close the flow loop: velocity times area must give back the flow you started with.</li><li>Check the viscosity unit. Water is about 0.001 Pa s, and entering 1 makes the Reynolds number a thousand times too small and the flow wrongly laminar.</li><li>Check the Reynolds number against 2,300 and 4,000. Below 2,300 the flow is laminar, and a friction factor from a turbulent formula will be wrong there.</li><li>Check the residence time in the unit that matters to the process, minutes or hours, not seconds.</li><li>For dilution, check the mass balance: the amount of solute before and after must be equal.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Two-phase flow, slurries and non-Newtonian fluids.</li><li>Choked flow and cavitation in valves.</li><li>Mixing quality, which residence time alone does not prove.</li><li>Reaction kinetics and heat balance.</li></ul>
<p>Keep the units consistent and the arithmetic will follow.</p>'''),
ar=dict(h1='شو بتحسب بالهندسة الكيميائية وكيف تتحقق من النتيجة',
 title='حسابات كيميائية: السرعة ورينولدز ومعامل الصمام وزمن المكوث | EngiGrid',
 desc='أرقام العملية الأساسية: سرعة السائل ورقم رينولدز، ومعامل الصمام Cv، وزمن المكوث، والتخفيف، مع مثال محلول وفحوص يدوية.',
 card='السرعة ورينولدز ومعامل الصمام وزمن المكوث والتخفيف، مع فحوص يدوية.',
 body='''<p>معظم أسئلة العمليات عن أربع أشياء: كيف يتحرك السائل وبأي سرعة، وكم يمر صمام، وكم يبقى السائل داخل الوعاء، وقديش لازم نخفف محلولاً. وكلها حساب بسيط لما تكون الوحدات موحّدة.</p>
<h2>شو بتحسب</h2>
<ul><li>السرعة ورقم رينولدز من التصريف والقطر والكثافة واللزوجة. ورقم رينولدز يحدد إن كان الجريان صفحياً أم مضطرباً.</li><li>معامل الصمام Cv من التصريف وفرق الضغط والكثافة النوعية.</li><li>زمن المكوث من حجم الوعاء والتصريف.</li><li>التخفيف من C1 × V1 = C2 × V2.</li></ul>
'''+F('v = Q ÷ (π × D² ÷ 4)\nRe = ρ × v × D ÷ μ\nCv = Q × √(SG ÷ ΔP)\nτ = V ÷ Q, and C1 × V1 = C2 × V2')+'''
<h2>مثال محلول</h2>
<p>ماء بتصريف 10 لتر/ث في أنبوب 100 مم، بكثافة 1,000 كغ/م³ ولزوجة 0.001 باسكال·ث، سرعته 1.273 م/ث ورقم رينولدزه 127,324 أي جريان مضطرب.</p>
<p>وصمام يمرر 10 م³/س ماء بكثافة نوعية 1 وفرق ضغط 1 بار يحتاج Cv يساوي 10 أي Kv 8.65. وخزان 5 م³ بتصريف 10 م³/س يحتفظ بالسائل 0.5 ساعة أي 30 دقيقة. وتخفيف تيار 10% إلى 2% يحتاج خمسة أضعاف الحجم: 10 م³ يومياً تصير 50 م³ يومياً، أي نضيف 40 م³ ماء.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>أغلق حلقة التصريف: السرعة × المساحة لازم ترجع لك التصريف اللي بدأت منه.</li><li>تحقق من وحدة اللزوجة. الماء نحو 0.001 باسكال·ث، وإدخال 1 يجعل رقم رينولدز أصغر بألف مرة والجريان صفحياً بالخطأ.</li><li>قارن رقم رينولدز بـ2,300 و4,000. تحت 2,300 الجريان صفحي، ومعامل احتكاك من صيغة مضطربة يكون غلط هناك.</li><li>حوّل زمن المكوث للوحدة اللي بتفرق بالعملية: دقائق أو ساعات، لا ثواني.</li><li>بالتخفيف، تحقق من توازن المادة: كمية المذاب قبل وبعد لازم تكون متساوية.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>الجريان ثنائي الطور والملاط والسوائل غير النيوتونية.</li><li>الجريان المخنوق والكهفية في الصمامات.</li><li>جودة الخلط، وزمن المكوث وحده ما يثبتها.</li><li>حركية التفاعل والتوازن الحراري.</li></ul>
<p>وحّد الوحدات والحساب بيمشي لحاله.</p>'''))

ARTICLES['industrial-engineering-calculations']=dict(tool='/industrial',
en=dict(h1='What you calculate in industrial work, and how to check it',
 title='Industrial Calculations: Conveyor Capacity, Takt Time, Silo Volume | EngiGrid',
 desc='Three industrial numbers: conveyor belt capacity from width, speed and load factor, takt time from the available time and the demand, and silo volume with the cone, with hand checks.',
 card='Conveyor capacity, takt time and silo volume, with hand checks.',
 body='''<p>Industrial work turns a rate into a number a plant can act on: tonnes an hour on a belt, seconds a unit the line has to hold, and tonnes a silo really holds. All three come from a shape and a rate, which is why each one can be checked by hand.</p>
<h2>What you calculate</h2>
<ul><li>Conveyor capacity: the load cross-section on the belt from the width and the trough factor, then the volume per hour from the belt speed, then tonnes from the bulk density.</li><li>Takt time: the run time you have divided by the units the customer wants, in seconds per unit.</li><li>Silo volume: cylinder plus cone, then the usable volume at a fill factor, then tonnes at the bulk density.</li></ul>
'''+F('A = k × B² (B in m)\nVolume per hour = 3600 × A × v\nTonnes per hour = volume × bulk density\nAvailable time (h) = minutes per shift × shifts ÷ 60\nTakt (s per unit) = available minutes × 60 ÷ demand\nArea = π × D² ÷ 4\nCylinder = A × h, cone = A × h(cone) ÷ 3\nUsable = (cylinder + cone) × fill\nTonnes = usable × bulk density')+'''
<h2>Worked example</h2>
<p>An 800 mm belt at 1.5 m/s with a trough factor of 0.09 carries 0.0576 m² of material, which is 311 m³/h, and at 1.6 t/m³ that is 498 t/h.</p>
<p>Two shifts of 450 minutes give 900 minutes. For 1,800 units a day the takt is 30 seconds a unit, which is 120 units an hour.</p>
<p>A silo of 3 m diameter with an 8 m cylinder and a 1.5 m cone holds 56.5 m³ in the cylinder and 3.5 m³ in the cone, so 60.1 m³ in total. At a 90% fill the usable volume is 54.1 m³, which at 0.75 t/m³ is 40.6 t.</p>
<h2>How to verify a result</h2>
<ul><li>Check the trough factor: about 0.067 flat, 0.078 at 20 degrees, 0.091 at 30 and 0.111 at 45.</li><li>Check the belt speed. One to two m/s is normal for bulk material, and above that the load spills and the wear climbs.</li><li>Check the tonnage against the lump size. A lump larger than a third of the belt width is a problem whatever the number says.</li><li>Check the takt against the slowest station. If one station takes longer than the takt, the line misses the demand no matter what the total adds up to.</li><li>Check the silo by hand: 7.07 m² × 8 m = 56.5 m³, plus a third of 7.07 × 1.5 = 3.5 m³.</li><li>Check the fill factor. 90% is usual for a free-flowing powder and 80% for a material that ratholes.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Incline, transition and surge. A level belt figure has to be cut for a slope, and designing at 80 to 90% of it is normal.</li><li>Breakdowns, changeovers and rejects, which cut the time you really have below the shift minutes.</li><li>Silo structure, discharge aids, bridging and the angle of repose of your material.</li><li>Bulk density that moves with moisture or compaction.</li></ul>
<p>Use the number as a starting point, then check it against the equipment and the material you actually have.</p>'''),
ar=dict(h1='شو بتحسب بالهندسة الصناعية وكيف تتحقق من النتيجة',
 title='حسابات صناعية: سعة السير، وقت التاكت، حجم السايلو | EngiGrid',
 desc='ثلاثة أرقام صناعية: سعة سير النقل من العرض والسرعة ومعامل الحمل، ووقت التاكت من الوقت المتاح والطلب، وحجم السايلو مع المخروط، مع فحوص يدوية.',
 card='سعة السير ووقت التاكت وحجم السايلو، مع فحوص يدوية.',
 body='''<p>الشغل الصناعي يحوّل معدّل إلى رقم يقدر المصنع يتصرف على أساسه: طن بالساعة على السير، وثواني للوحدة لازم يلتزم فيها الخط، وطن يستوعبها السايلو فعلاً. الثلاثة جايين من شكل هندسي ومعدّل، ولهذا كل واحد منهم سهل الفحص يدوياً.</p>
<h2>شو بتحسب</h2>
<ul><li>سعة السير: مقطع الحمل على السير من العرض ومعامل الأخدود، بعدها الحجم بالساعة من سرعة السير، وبعدها الأطنان من الكثافة الظاهرية.</li><li>وقت التاكت: وقت التشغيل المتاح مقسوماً على الوحدات اللي بدها العميل، بالثواني للوحدة.</li><li>حجم السايلو: الأسطوانة زائد المخروط، بعدها الحجم القابل للاستخدام عند نسبة تعبئة، وبعدها الأطنان بالكثافة الظاهرية.</li></ul>
'''+F('A = k × B² (B بالمتر)\nالحجم بالساعة = 3600 × A × v\nالأطنان بالساعة = الحجم × الكثافة الظاهرية\nالوقت المتاح (ساعة) = دقائق الوردية × عدد الورديات ÷ 60\nالتاكت (ثانية/وحدة) = الدقائق المتاحة × 60 ÷ الطلب\nالمساحة = π × D² ÷ 4\nالأسطوانة = A × h، والمخروط = A × h(cone) ÷ 3\nالقابل للاستخدام = (الأسطوانة + المخروط) × نسبة التعبئة\nالأطنان = القابل للاستخدام × الكثافة الظاهرية')+'''
<h2>مثال محلول</h2>
<p>سير عرضه 800 مم بسرعة 1.5 م/ث ومعامل أخدود 0.09 يحمل مقطع 0.0576 م²، أي 311 م³/ساعة، وعند كثافة 1.6 طن/م³ تصير السعة 498 طن/ساعة.</p>
<p>ورديتان مدة كل واحدة 450 دقيقة تعطيان 900 دقيقة. لطلب 1800 وحدة باليوم يكون التاكت 30 ثانية للوحدة، أي 120 وحدة بالساعة.</p>
<p>سايلو قطره 3 م بأسطوانة 8 م ومخروط 1.5 م يستوعب 56.5 م³ بالأسطوانة و3.5 م³ بالمخروط، أي 60.1 م³ إجمالاً. عند تعبئة 90% يصير الحجم القابل للاستخدام 54.1 م³، وهو 40.6 طن عند 0.75 طن/م³.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>افحص معامل الأخدود: حوالي 0.067 للسير المسطح، و0.078 عند 20 درجة، و0.091 عند 30، و0.111 عند 45.</li><li>افحص سرعة السير. من 1 إلى 2 م/ث معتادة للمواد السائبة، وفوقها ينثر الحمل ويزيد الاستهلاك.</li><li>افحص الأطنان مقابل أكبر كتلة. كتلة أكبر من ثلث عرض السير مشكلة مهما قال الرقم.</li><li>افحص التاكت مقابل أبطأ محطة. إذا محطة واحدة أبطأ من التاكت، الخط بيخسر الطلب مهما كان المجموع مضبوط.</li><li>افحص السايلو يدوياً: 7.07 م² × 8 م = 56.5 م³، زائد ثلث 7.07 × 1.5 = 3.5 م³.</li><li>افحص نسبة التعبئة. 90% معتادة لمسحوق حر الجريان، و80% لمادة تعمل جسوراً.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>الميل والانتقال والاندفاع. رقم السير الأفقي لازم ينقص عند الميل، والتصميم على 80 إلى 90% منه هو المعتاد.</li><li>الأعطال وتغيير الإنتاج والمرفوضات، وهي بتنقص الوقت الحقيقي عن دقائق الوردية.</li><li>تصميم السايلو الإنشائي ووسائل التفريغ والتعليق وزاوية استقرار المادة.</li><li>الكثافة الظاهرية اللي تتغير مع الرطوبة أو الرص.</li></ul>
<p>استخدم الرقم كنقطة بداية، بعدها افحصه على المعدات والمادة اللي عندك فعلاً.</p>'''),
                                                    )
ARTICLES['energy-engineering-calculations']=dict(tool='/energy',
en=dict(h1='What you calculate in energy work, and how to check it',
 title='Energy Calculations: PV Yield, Off-Grid Sizing, Wind Power, Boiler Fuel | EngiGrid',
 desc='Four energy numbers: PV yield from kWp, sun hours and performance ratio, off-grid battery bank and array size, wind turbine power from the rotor and the wind, and boiler fuel from the steam load, with hand checks.',
 card='PV yield, off-grid sizing, wind power and boiler fuel, with hand checks.',
 body='''<p>Energy work answers one question in four different shapes: how much energy a source really delivers. A solar array, a battery bank, a wind rotor and a gas boiler all start from a rate and a factor, and all four can be checked on the back of a page.</p>
<h2>What you calculate</h2>
<ul><li>PV yield: the energy a system produces a day, a month and a year from its size, the peak sun hours and the performance ratio.</li><li>Off-grid sizing: the battery bank in kWh and amp hours for a daily load, an autonomy period and a depth of discharge, plus the array that refills it.</li><li>Wind power: the power in the wind through the swept area, and what the turbine takes out of it at its power coefficient.</li><li>Boiler fuel: the heat a steam load needs, the fuel energy behind it at the boiler efficiency, and the gas volume per hour.</li></ul>
'''+F('PV daily kWh = kWp × peak sun hours × PR ÷ 100\nBattery bank kWh = daily kWh × autonomy days ÷ DoD\nBattery Ah = kWh × 1000 ÷ system volts\nArray kWp = daily kWh ÷ (peak sun hours × 0.75)\nSwept area A = π × D² ÷ 4\nPower in the wind = 0.5 × ρ × A × v³\nTurbine output = power in the wind × Cp\nHeat kW = steam kg/h ÷ 3600 × (steam enthalpy − 4.19 × feedwater C)\nFuel kW = heat ÷ efficiency\nGas m³/h = fuel kW × 3600 ÷ (calorific value in MJ/m³ × 1000)')+'''
<h2>Worked example</h2>
<p>A 5 kWp array with 5 peak sun hours and an 80% performance ratio gives 20 kWh a day, about 600 kWh a month and 7,300 kWh a year.</p>
<p>A house that uses 10 kWh a day with 2 days of autonomy at 80% depth of discharge needs a 25 kWh bank. At 48 V that is 521 Ah, and with 5 peak sun hours the array has to be 2.67 kWp.</p>
<p>A 10 m rotor has a swept area of 78.5 m². In 8 m/s wind at 1.225 kg/m³ the power in the wind is 24.6 kW, and at a power coefficient of 0.4 the turbine delivers 9.9 kW.</p>
<p>A boiler making 1,000 kg/h of steam at 2,700 kJ/kg with feedwater at 20 C delivers 727 kW of heat. At 85% efficiency it burns 855 kW of fuel, which with gas at 35.5 MJ/m³ is 86.7 m³/h.</p>
<h2>How to verify a result</h2>
<ul><li>Check the daily yield against the array size: 4 to 5 kWh per kWp a day is a good day in a sunny climate, and 3 to 4 is typical over a year.</li><li>Check the performance ratio: 75 to 85% is normal once temperature, soiling and inverter losses are counted, and above 90% needs a reason.</li><li>Check the battery bank against the daily load: two days of autonomy at 80% depth of discharge is 2.5 times the daily load.</li><li>Check the wind figure against the cube law: doubling the wind speed multiplies the power by eight, which is why a small change in the wind assumption moves the answer so much.</li><li>Check the boiler by hand: 1,000 kg/h ÷ 3,600 × (2,700 − 84) = 727 kW, then divide by 0.85.</li><li>Check the fuel volume with the calorific value: 855 kW is 3,078 MJ/h, and at 35.5 MJ/m³ that is 86.7 m³/h.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Shading, orientation and tilt for PV, and the inverter clipping and cable losses behind the performance ratio.</li><li>Battery chemistry, cycle life, temperature derating and the inverter losses in an off-grid system.</li><li>Wind shear, turbulence, the Betz limit and the generator efficiency, which sit behind the power coefficient.</li><li>Boiler blowdown, stack losses, condensate return and the part-load efficiency of the burner.</li></ul>
<p>Use the number as a design starting point, then check it against the equipment data sheet and the site conditions.</p>'''),
ar=dict(h1='شو بتحسب بشغل الطاقة وكيف تتحقق من النتيجة',
 title='حسابات الطاقة: إنتاج الشمس، نظام خارج الشبكة، طاقة الريح، وقود المرجل | EngiGrid',
 desc='أربعة أرقام بالطاقة: إنتاج الشمس من القدرة وساعات الشمس ومعامل الأداء، وحجم البطاريات والمصفوفة لنظام خارج الشبكة، وطاقة توربين الريح، ووقود المرجل من حمل البخار، مع فحوص يدوية.',
 card='إنتاج الشمس، نظام خارج الشبكة، طاقة الريح ووقود المرجل، مع فحوص يدوية.',
 body='''<p>شغل الطاقة بيجاوب على سؤال واحد بأربع صور: قدّيش الطاقة اللي بيوصلها المصدر فعلاً. مصفوفة شمسية وبنك بطاريات وتوربين ريح ومرجل غاز كلهم يبدأون من معدّل ومعامل، وكلهم ينفحصون على ورقة.</p>
<h2>شو بتحسب</h2>
<ul><li>إنتاج الشمس: الطاقة اللي ينتجها النظام باليوم والشهر والسنة من قدرته وساعات الشمس ومعامل الأداء.</li><li>النظام خارج الشبكة: بنك البطاريات بالكيلوواط ساعة والأمبير ساعة لحمل يومي ومدة استقلالية وعمق تفريغ، زائد المصفوفة اللي بتعوّضه.</li><li>طاقة الريح: القدرة الموجودة بالريح عبر مساحة الدوران، وقدّيش يأخذ منها التوربين عند معامل قدرته.</li><li>وقود المرجل: الحرارة اللي يحتاجها حمل البخار، وطاقة الوقود وراها عند كفاءة المرجل، وحجم الغاز بالساعة.</li></ul>
'''+F('إنتاج الشمس اليومي (kWh) = kWp × ساعات الشمس × معامل الأداء ÷ 100\nبنك البطاريات (kWh) = الحمل اليومي × أيام الاستقلالية ÷ عمق التفريغ\nسعة البطاريات (Ah) = kWh × 1000 ÷ فولت النظام\nقدرة المصفوفة (kWp) = الحمل اليومي ÷ (ساعات الشمس × 0.75)\nمساحة الدوران A = π × D² ÷ 4\nالقدرة بالريح = 0.5 × ρ × A × v³\nخروج التوربين = القدرة بالريح × معامل القدرة\nالحرارة (kW) = كغ/ساعة بخار ÷ 3600 × (إنثالبي البخار − 4.19 × حرارة ماء التغذية)\nطاقة الوقود (kW) = الحرارة ÷ الكفاءة\nالغاز (م³/ساعة) = طاقة الوقود × 3600 ÷ (القيمة الحرارية MJ/m³ × 1000)')+'''
<h2>مثال محلول</h2>
<p>مصفوفة 5 kWp مع 5 ساعات شمس ومعامل أداء 80% تعطي 20 kWh باليوم، أي حوالي 600 kWh بالشهر و7300 kWh بالسنة.</p>
<p>بيت يستهلك 10 kWh باليوم مع يومين استقلالية وعمق تفريغ 80% يحتاج بنك 25 kWh. على 48 فولت هاد 521 أمبير ساعة، ومع 5 ساعات شمس لازم المصفوفة تكون 2.67 kWp.</p>
<p>توربين قطره 10 م له مساحة دوران 78.5 م². بريح 8 م/ث وكثافة 1.225 كغ/م³ القدرة بالريح 24.6 kW، وعند معامل قدرة 0.4 يعطي التوربين 9.9 kW.</p>
<p>مرجل ينتج 1000 كغ/ساعة بخار بإنثالبي 2700 kJ/kg وماء تغذية على 20 درجة يعطي 727 kW حرارة. عند كفاءة 85% يحرق 855 kW وقود، وهاد بغاز قيمته الحرارية 35.5 MJ/m³ يعني 86.7 م³/ساعة.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>افحص الإنتاج اليومي مقابل قدرة المصفوفة: من 4 إلى 5 kWh لكل kWp باليوم نهار جيد بمناخ مشمس، و3 إلى 4 هي المعتادة على مدار السنة.</li><li>افحص معامل الأداء: من 75 إلى 85% طبيعي بعد خسائر الحرارة والغبار والإنفرتر، وفوق 90% بدها سبب.</li><li>افحص بنك البطاريات مقابل الحمل اليومي: يومين استقلالية عند 80% تفريغ تعني 2.5 ضعف الحمل اليومي.</li><li>افحص رقم الريح بقانون التكعيب: مضاعفة سرعة الريح تضرب القدرة بثمانية، ولهذا أي تغيير صغير بفرضية الريح بيحرّك النتيجة كثير.</li><li>افحص المرجل يدوياً: 1000 ÷ 3600 × (2700 − 84) = 727 kW، بعدها اقسم على 0.85.</li><li>افحص حجم الغاز بالقيمة الحرارية: 855 kW تعني 3078 MJ/ساعة، وعلى 35.5 MJ/m³ تصير 86.7 م³/ساعة.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>الظل والاتجاه والميل للمصفوفة الشمسية، وخسائر القطع بالإنفرتر والكابلات اللي ورا معامل الأداء.</li><li>نوع البطارية وعمر الدورات وتأثير الحرارة وخسائر الإنفرتر بالنظام خارج الشبكة.</li><li>تغيّر سرعة الريح مع الارتفاع والاضطراب وحد بيتز وكفاءة المولّد، وهي كلها ورا معامل القدرة.</li><li>التفريغ السفلي للمرجل وخسائر المدخنة ورجوع المكثّف وكفاءة الحارق عند الأحمال الجزئية.</li></ul>
<p>استخدم الرقم كنقطة بداية، بعدها افحصه على ورقة بيانات المعدات وظروف الموقع.</p>'''),
)
ARTICLES['materials-engineering-calculations']=dict(tool='/materials',
en=dict(h1='What you calculate in materials work, and how to check it',
 title='Materials Calculations: Steel Weight, Thermal Expansion, Stress and Beam Deflection | EngiGrid',
 desc='Four materials numbers: steel weight from the section area and the length, thermal expansion from the length and the temperature change, stress and factor of safety, and simply supported beam deflection, with hand checks.',
 card='Steel weight, thermal expansion, stress and factor of safety, and beam deflection, with hand checks.',
 body='''<p>Materials work is four checks on the same member: what it weighs, how much it grows when it heats up, how hard it is working against its yield, and how far it sags. Each one is a single formula, so a wrong answer is usually a wrong unit rather than a wrong method.</p>
<h2>What you calculate</h2>
<ul><li>Steel weight: the section area, the length and the density, for one piece and for the whole order.</li><li>Thermal expansion: how far a member moves for a temperature change, and its new length.</li><li>Stress and factor of safety: the stress a force puts on an area, how it compares with the yield strength, and the force that stays inside a factor of 1.5.</li><li>Beam deflection: how far a simply supported beam sags under a uniform load, the span to deflection ratio, and the maximum moment.</li></ul>
'''+F('Area m² = cm² ÷ 10,000\nWeight kg = area m² × length m × density kg/m³\nTotal = weight × pieces\nExpansion mm = coefficient µm/m/°C × length m × ΔT ÷ 1,000\nStrain = expansion mm ÷ length m\nStress MPa = force kN × 1,000 ÷ area mm²\nFactor of safety = yield MPa ÷ stress MPa\nAllowable force kN = yield × area ÷ 1,000 ÷ 1.5\nDeflection mm = 5 × w × L⁴ ÷ (384 × E × I)\nMoment kNm = w × L² ÷ 8')+'''
<h2>Worked example</h2>
<p>A section of 50 cm² and 6 m long has an area of 0.005 m² and weighs 235.5 kg. Ten pieces weigh 2,355 kg, which is 2.36 t.</p>
<p>A 20 m steel member with a 40 C change and a coefficient of 12 moves 9.6 mm, so it ends up 20.0096 m long, a strain of 0.00048.</p>
<p>A force of 100 kN on 500 mm² gives a stress of 200 MPa. Against a yield of 250 MPa the factor of safety is 1.25, which is low for static design, and the force that stays inside 1.5 is 83.3 kN.</p>
<p>A 6 m span carrying 10 kN/m with E of 200 GPa and I of 8,000 cm⁴ deflects 10.5 mm, which is span over 570. The maximum moment is 45 kNm.</p>
<h2>How to verify a result</h2>
<ul><li>Check the weight with a steel table: a 50 cm² section is 39.25 kg per metre, so 6 m is 235.5 kg.</li><li>Check the expansion with a rule of thumb: steel moves about 12 µm per metre per degree, so 20 m and 40 C is 9.6 mm.</li><li>Check the stress against the yield of the grade you actually specified, not a generic 250 MPa.</li><li>Check the deflection ratio against the limit for the member: span over 250 to 360 is usual for floors, and over 180 for roofs.</li><li>Check the moment by hand: 10 × 36 ÷ 8 = 45 kNm.</li><li>Check the units first. cm² and mm² mixed up is the most common error in these four.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Buckling, torsion, combined bending and axial load, and connection design.</li><li>Restraint against thermal movement, expansion joints and the stiffness of the frame around the member.</li><li>Fatigue, dynamic factors and the load combinations from your code.</li><li>Deflection under point loads, cantilevers and continuous beams, which need their own formulas.</li></ul>
<p>Use the number as a first check, then confirm it with your code and the manufacturer data.</p>'''),
ar=dict(h1='شو بتحسب بشغل المواد وكيف تتحقق من النتيجة',
 title='حسابات المواد: وزن الحديد، التمدد الحراري، الإجهاد ومعامل الأمان، وترخيم الجسر | EngiGrid',
 desc='أربعة أرقام بالمواد: وزن القطعة الحديدية من مساحة المقطع والطول، والتمدد الحراري من الطول وتغيّر الحرارة، والإجهاد ومعامل الأمان، وترخيم جسر بسيط الإسناد، مع فحوص يدوية.',
 card='وزن الحديد والتمدد الحراري والإجهاد ومعامل الأمان وترخيم الجسر، مع فحوص يدوية.',
 body='''<p>شغل المواد هو أربع فحوص على نفس العنصر: قدّيش وزنو، وقدّيش يتمدد لما يسخن، وقدّيش إجهادو مقابل حد الخضوع، وقدّيش يترخّم. كل واحد معادلة واحدة، فالجواب الغلط غالباً وحدة غلط مش طريقة غلط.</p>
<h2>شو بتحسب</h2>
<ul><li>وزن الحديد: مساحة المقطع والطول والكثافة، لقطعة واحدة وللطلب كامل.</li><li>التمدد الحراري: قدّيش يتحرك العنصر عند تغيّر الحرارة، وطوله الجديد.</li><li>الإجهاد ومعامل الأمان: الإجهاد اللي تفرضه قوة على مساحة، ومقارنته بحد الخضوع، والقوة اللي تضل داخل معامل 1.5.</li><li>ترخيم الجسر: قدّيش ينزل جسر بسيط الإسناد تحت حمل موزّع، ونسبة البحر للترخيم، والعزم الأقصى.</li></ul>
'''+F('المساحة (م²) = سم² ÷ 10000\nالوزن (كغ) = المساحة × الطول × الكثافة\nالإجمالي = الوزن × العدد\nالتمدد (مم) = معامل التمدد (µm/m/°C) × الطول × ΔT ÷ 1000\nالانفعال = التمدد ÷ الطول\nالإجهاد (MPa) = القوة (kN) × 1000 ÷ المساحة (mm²)\nمعامل الأمان = حد الخضوع ÷ الإجهاد\nالقوة المسموحة (kN) = حد الخضوع × المساحة ÷ 1000 ÷ 1.5\nالترخيم (مم) = 5 × w × L⁴ ÷ (384 × E × I)\nالعزم (kNm) = w × L² ÷ 8')+'''
<h2>مثال محلول</h2>
<p>مقطع مساحته 50 سم² وطوله 6 م له مساحة 0.005 م² ووزنه 235.5 كغ. عشرة مقاطع تزن 2355 كغ، أي 2.36 طن.</p>
<p>عنصر حديد طوله 20 م مع تغيّر حرارة 40 درجة ومعامل 12 يتحرك 9.6 مم، فيصير طوله 20.0096 م، أي انفعال 0.00048.</p>
<p>قوة 100 kN على 500 مم² تعطي إجهاد 200 MPa. مقابل حد خضوع 250 MPa معامل الأمان 1.25، وهاد منخفض للتصميم الساكن، والقوة اللي تضل داخل 1.5 هي 83.3 kN.</p>
<p>بحر 6 م بحمل 10 kN/m ومعامل مرونة 200 GPa وعزم عطالة 8000 سم⁴ يترخّم 10.5 مم، أي البحر على 570. العزم الأقصى 45 kNm.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>افحص الوزن بجدول حديد: مقطع 50 سم² يعطي 39.25 كغ للمتر، فـ6 م تساوي 235.5 كغ.</li><li>افحص التمدد بقاعدة سريعة: الحديد يتمدد حوالي 12 ميكرون للمتر لكل درجة، فـ20 م و40 درجة تعطي 9.6 مم.</li><li>افحص الإجهاد مقابل حد خضوع الدرجة اللي حددتها فعلاً، مش رقم عام 250 MPa.</li><li>افحص نسبة الترخيم مقابل الحد للعنصر: البحر على 250 إلى 360 معتادة للأرضيات، وفوق 180 للسقوف.</li><li>افحص العزم يدوياً: 10 × 36 ÷ 8 = 45 kNm.</li><li>افحص الوحدات أول شي. خلط سم² مع مم² هو أشهر خطأ بهالأربعة.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>الانبعاج والفتل والبني والشد المحوري وتصميم الوصلات.</li><li>تقييد الحركة الحرارية وفواصل التمدد وصلابة الإطار حول العنصر.</li><li>الإجهاد المتكرر ومعاملات الحركة وتوليفات الأحمال حسب الكود.</li><li>الترخيم تحت أحمال مركزة والكوابيل والجسور المستمرة، وكلها بدها معادلاتها.</li></ul>
<p>استخدم الرقم كفحص أول، بعدها أكّده بالكود وبيانات المُصنّع.</p>'''),
                                                   )
ARTICLES['environmental-engineering-calculations']=dict(tool='/environment',
en=dict(h1='What you calculate in environmental work, and how to check it',
 title='Environmental Calculations: BOD Load, Runoff Volume, ppm to mg/m3 | EngiGrid',
 desc='Three environmental numbers: BOD load and removal from flow and concentration, runoff volume and peak flow from a catchment and a storm, and a gas concentration converted from ppm to mg/m3, with hand checks.',
 card='BOD load and removal, runoff volume and peak flow, and ppm to mg/m3, with hand checks.',
 body='''<p>Environmental numbers are the same three questions every time: how much pollution is in the water, how much water arrives at the site, and how much of a gas is in the air. Each one starts from a concentration or an area and turns it into a mass or a volume, which is why the unit is where most answers go wrong.</p>
<h2>What you calculate</h2>
<ul><li>BOD load: the kilograms a day arriving at a treatment plant, the kilograms leaving it, what is removed and the removal efficiency.</li><li>Runoff volume and peak flow: the volume a catchment delivers for a storm depth, and the peak flow for a storm duration.</li><li>ppm to mg/m3: a gas concentration in parts per million converted to milligrams per cubic metre at a stated temperature.</li></ul>
'''+F('Load kg/d = flow m³/d × concentration mg/L ÷ 1,000\nRemoved = load in − load out\nEfficiency % = removed ÷ load in × 100\nRunoff m³ = coefficient × area ha × 10 × rainfall mm\nIntensity mm/h = rainfall mm ÷ duration h\nPeak m³/s = coefficient × intensity × area ha ÷ 360\nMolar volume at T = 22.414 × (273.15 + T) ÷ 273.15\nmg/m³ = ppm × molecular weight ÷ molar volume')+'''
<h2>Worked example</h2>
<p>A flow of 1,000 m³/d with 300 mg/L in and 30 mg/L out carries 300 kg/d in, 30 kg/d out and removes 270 kg/d, which is 90%.</p>
<p>Two hectares with 30 mm of rain and a coefficient of 0.6 gives 360 m³ of runoff. In a one hour storm the intensity is 30 mm/h and the peak flow is 0.1 m³/s.</p>
<p>100 ppm of SO2 at a molecular weight of 64 is 285.5 mg/m³ at 0 C and 261.6 mg/m³ at 25 C, because the molar volume grows with the temperature.</p>
<h2>How to verify a result</h2>
<ul><li>Check the load with the flow: 1,000 m³/d is 1,000,000 L a day, and 300 mg/L is 300 g per cubic metre, so 300 kg a day.</li><li>Check the efficiency against the plant type: 90% removal is normal for a conventional activated sludge plant, and above 95% needs tertiary treatment.</li><li>Check the runoff volume against the rainfall: 30 mm on 2 ha is 600 m³ of rain, and a 0.6 coefficient leaves 360 m³.</li><li>Check the coefficient against the surface: 0.9 for roofs and asphalt, 0.6 for mixed urban ground, 0.2 for open soil.</li><li>Check the ppm figure at 0 C first: 1 ppm of a gas of molecular weight 30 is about 1.34 mg/m³, so a heavier gas gives a bigger number in proportion.</li><li>Check the temperature: a reading without a temperature is incomplete, because the same ppm is a different mg/m³ at 25 C.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Treatment process design, sludge production, nutrients and the permit limits that apply to your discharge.</li><li>Time of concentration, hydrographs, routing and the design storm return period.</li><li>Gas mixtures, humidity, stack conditions and the correction to dry gas at a reference oxygen level.</li><li>Sampling, analysis and the uncertainty of the laboratory result behind any concentration.</li></ul>
<p>Use the number as a first estimate, then check it against the permit, the catchment data and the laboratory sheet.</p>'''),
ar=dict(h1='شو بتحسب بشغل البيئة وكيف تتحقق من النتيجة',
 title='حسابات بيئية: حمل BOD، حجم الجريان السطحي، وتحويل ppm إلى mg/m3 | EngiGrid',
 desc='ثلاثة أرقام بيئية: حمل BOD والإزالة من التصريف والتركيز، وحجم الجريان السطحي والتصريف الأعظمي من مساحة catchment وعاصفة، وتحويل تركيز غاز من ppm إلى mg/m3، مع فحوص يدوية.',
 card='حمل BOD والإزالة، حجم الجريان والتصريف الأعظمي، وتحويل ppm إلى mg/m3، مع فحوص يدوية.',
 body='''<p>الأرقام البيئية هي نفس الأسئلة الثلاثة كل مرة: قدّيش التلوث بالمياه، وقدّيش المياه توصل للموقع، وقدّيش الغاز بالهواء. كل واحد يبدأ من تركيز أو مساحة ويحوّلها إلى كتلة أو حجم، ولهذا الوحدة هي مكان أغلب الأخطاء.</p>
<h2>شو بتحسب</h2>
<ul><li>حمل BOD: الكيلوغرامات باليوم الواصلة لمحطة المعالجة، والكيلوغرامات الخارجة منها، وقدّيش ينزال وكفاءة الإزالة.</li><li>حجم الجريان والتصريف الأعظمي: الحجم اللي تعطيه مساحة catchment لعمق مطر، والتصريف الأعظمي لمدة عاصفة.</li><li>ppm إلى mg/m3: تركيز غاز بأجزاء المليون محوّل إلى مليغرام بالمتر المكعب عند حرارة محددة.</li></ul>
'''+F('الحمل (كغ/يوم) = التصريف (م³/يوم) × التركيز (mg/L) ÷ 1000\nالمنزال = الحمل الداخل − الحمل الخارج\nالكفاءة % = المنزال ÷ الحمل الداخل × 100\nالجريان (م³) = المعامل × المساحة (هكتار) × 10 × المطر (مم)\nالشدة (مم/ساعة) = المطر ÷ المدة\nالتصريف الأعظمي (م³/ث) = المعامل × الشدة × المساحة ÷ 360\nالحجم المولي عند T = 22.414 × (273.15 + T) ÷ 273.15\nmg/m³ = ppm × الوزن الجزيئي ÷ الحجم المولي')+'''
<h2>مثال محلول</h2>
<p>تصريف 1000 م³/يوم بتركيز 300 mg/L داخل و30 mg/L خارج يحمل 300 كغ/يوم داخل و30 كغ/يوم خارج، وينزل 270 كغ/يوم، أي 90%.</p>
<p>هكتارين مع 30 مم مطر ومعامل 0.6 تعطي 360 م³ جريان. بعاصفة مدتها ساعة الشدة 30 مم/ساعة والتصريف الأعظمي 0.1 م³/ث.</p>
<p>100 ppm من ثاني أكسيد الكبريت بوزن جزيئي 64 تساوي 285.5 mg/m³ عند 0 درجة و261.6 mg/m³ عند 25 درجة، لأن الحجم المولي يكبر مع الحرارة.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>افحص الحمل بالتصريف: 1000 م³/يوم يعني مليون ليتر باليوم، و300 mg/L تعني 300 غرام بالمتر المكعب، فتصير 300 كغ باليوم.</li><li>افحص الكفاءة مقابل نوع المحطة: 90% إزالة معتادة لمحطة حمأة منشطة تقليدية، وفوق 95% بدها معالجة ثلاثية.</li><li>افحص حجم الجريان مقابل المطر: 30 مم على هكتارين تعني 600 م³ مطر، ومعامل 0.6 يترك 360 م³.</li><li>افحص المعامل مقابل السطح: 0.9 للأسطح والإسفلت، و0.6 لأرض حضرية مختلطة، و0.2 لتربة مكشوفة.</li><li>افحص رقم ppm عند 0 درجة أولاً: 1 ppm لغاز بوزن جزيئي 30 تساوي حوالي 1.34 mg/m³، فغاز أثقل يعطي رقماً أكبر بالنسبة نفسها.</li><li>افحص الحرارة: قراءة بدون حرارة ناقصة، لأن نفس الـppm تعطي mg/m³ مختلف عند 25 درجة.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>تصميم عملية المعالجة وإنتاج الحمأة والمغذيات وحدود التصريح اللي تنطبق على تصريفك.</li><li>زمن التركيز والهيدروغراف والتوجيه وفترة عودة العاصفة التصميمية.</li><li>خلائط الغازات والرطوبة وظروف المدخنة والتصحيح إلى غاز جاف عند مستوى أكسجين مرجعي.</li><li>أخذ العينات والتحليل وعدم يقين نتيجة المختبر ورا أي تركيز.</li></ul>
<p>استخدم الرقم كتقدير أولي، بعدها افحصه على التصريح وبيانات الـcatchment وورقة المختبر.</p>'''),
)
ARTICLES['architectural-engineering-calculations']=dict(tool='/architecture',
en=dict(h1='What you calculate in architectural work, and how to check it',
 title='Architectural Calculations: FAR, Ramp Slope, Reverberation Time, Paint | EngiGrid',
 desc='Four architectural numbers: floor area ratio and site coverage, ramp slope against the 1:12 rule, reverberation time by Sabine, and paint quantity with waste and cans, with hand checks.',
 card='Floor area ratio and coverage, ramp slope, reverberation time and paint quantity, with hand checks.',
 body='''<p>Architectural numbers decide how much you can build, how a ramp feels, how a room sounds and how much paint the store has to send. All four are short formulas, and three of them are checks against a rule rather than a single answer.</p>
<h2>What you calculate</h2>
<ul><li>Floor area ratio and coverage: the total floor area over the plot, the share of the plot the building covers, the open area left and the number of floors.</li><li>Ramp slope: the percentage, the 1 in n ratio and the angle, checked against the 1:12 accessibility rule.</li><li>Reverberation time: the Sabine RT60 from the room volume, its surface area and the absorption coefficient.</li><li>Paint quantity: litres for the coats you need, with a 10% waste allowance and the number of cans.</li></ul>
'''+F('FAR = total floor area ÷ plot area\nCoverage % = footprint ÷ plot area × 100\nOpen area % = 100 − coverage\nFloors = total floor area ÷ footprint\nSlope % = rise ÷ run × 100\nRatio = run ÷ rise, and angle = atan(rise ÷ run)\nRT60 = 0.161 × volume ÷ (surface area × coefficient)\nPaint litres = area × coats ÷ coverage\nWith waste = litres × 1.1, cans = round up')+'''
<h2>Worked example</h2>
<p>A 1,000 m² plot with a 400 m² footprint and 1,600 m² of floor area gives a FAR of 1.6, 40% coverage, 60% open area and 4 floors.</p>
<p>A rise of 500 mm over a run of 6,000 mm is 8.33%, a ratio of 1 in 12 and 4.76 degrees, which just passes the 1:12 rule.</p>
<p>A room of 200 m³ with 250 m² of surface and a coefficient of 0.1 has 25 m² of absorption and an RT60 of 1.29 s, which is lively for speech.</p>
<p>120 m² at a coverage of 10 m²/L and 2 coats needs 24 L. With 10% waste that is 26.4 L, so 2 cans of 20 L.</p>
<h2>How to verify a result</h2>
<ul><li>Check the FAR against the zoning limit for the plot, not against the design you already drew.</li><li>Check the coverage and the floors against each other: FAR divided by coverage is the number of floors, so 1.6 ÷ 0.4 is 4.</li><li>Check the ramp by the ratio, not the percentage: 1 in 12 is 8.33%, and 1 in 15 is 6.67%. A ramp that passes at exactly 1:12 leaves no room for construction tolerance.</li><li>Check the RT60 against the room use: 0.6 to 0.8 s suits speech, 1.0 to 1.5 s suits music, and above 2 s a hall needs treatment.</li><li>Check the paint by the area: two coats over 120 m² at 10 m²/L is 24 L before waste.</li><li>Check the coefficient you used. A bare plaster wall is near 0.02 and an acoustic panel is 0.8, so the same room can be twice as long or ten times shorter.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Setbacks, height limits, parking and the rest of the zoning envelope.</li><li>Landings, handrails, cross slope, drainage and the local accessibility code.</li><li>Frequency-dependent absorption, room shape, echoes and the actual acoustic design.</li><li>Primer, surface porosity, spray losses and the coverage the tin really gives on your wall.</li></ul>
<p>Use the number as a first check, then confirm it with the zoning code, the accessibility standard and the manufacturer data.</p>'''),
ar=dict(h1='شو بتحسب بالشغل المعماري وكيف تتحقق من النتيجة',
 title='حسابات معمارية: معامل المساحة، ميل المنحدر، زمن الرنين، والدهان | EngiGrid',
 desc='أربعة أرقام معمارية: معامل مساحة البناء ونسبة التغطية، وميل المنحدر مقابل قاعدة 1:12، وزمن الرنين بطريقة سابين، وكمية الدهان مع الهدر وعدد العلب، مع فحوص يدوية.',
 card='معامل المساحة والتغطية، ميل المنحدر، زمن الرنين وكمية الدهان، مع فحوص يدوية.',
 body='''<p>الأرقام المعمارية تحدد قدّيش تقدر تبني، وكيف بيحس المنحدر، وكيف بيسمع الصوت بالغرفة، وقدّيش دهان لازم يبعت المتجر. الأربعة معادلات قصيرة، وتلاتة منهم فحص مقابل قاعدة مش جواب واحد.</p>
<h2>شو بتحسب</h2>
<ul><li>معامل المساحة والتغطية: مجموع مساحة الطوابق على مساحة الأرض، ونسبة الأرض اللي يغطيها البناء، والمساحة المفتوحة الباقية، وعدد الطوابق.</li><li>ميل المنحدر: النسبة المئوية ونسبة 1 إلى n والزاوية، مع الفحص مقابل قاعدة 1:12 للوصول.</li><li>زمن الرنين: RT60 بطريقة سابين من حجم الغرفة ومساحة أسطحها ومعامل الامتصاص.</li><li>كمية الدهان: اللترات للوجات المطلوبة، مع 10% هدر وعدد العلب.</li></ul>
'''+F('معامل المساحة = مجموع مساحة الطوابق ÷ مساحة الأرض\nالتغطية % = مسقط البناء ÷ مساحة الأرض × 100\nالمساحة المفتوحة % = 100 − التغطية\nعدد الطوابق = مجموع المساحة ÷ مسقط البناء\nالميل % = الارتفاع ÷ المسافة × 100\nالنسبة = المسافة ÷ الارتفاع، والزاوية = atan(الارتفاع ÷ المسافة)\nRT60 = 0.161 × الحجم ÷ (مساحة الأسطح × معامل الامتصاص)\nالدهان (لتر) = المساحة × الوجات ÷ التغطية\nمع الهدر = اللترات × 1.1، والعلب = تقريب للأعلى')+'''
<h2>مثال محلول</h2>
<p>أرض 1000 م² بمسقط بناء 400 م² ومساحة طوابق 1600 م² تعطي معامل 1.6، وتغطية 40%، ومساحة مفتوحة 60%، و4 طوابق.</p>
<p>ارتفاع 500 مم على مسافة 6000 مم يعني 8.33%، أي نسبة 1 إلى 12 وزاوية 4.76 درجة، وهي بالضبط على حد قاعدة 1:12.</p>
<p>غرفة حجمها 200 م³ بمساحة أسطح 250 م² ومعامل امتصاص 0.1 فيها 25 م² امتصاص وزمن رنين 1.29 ثانية، وهاد حيوي للكلام.</p>
<p>120 م² بتغطية 10 م²/لتر ووجتين بدها 24 لتر. مع 10% هدر تصير 26.4 لتر، أي علبتين 20 لتر.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>افحص معامل المساحة مقابل حد التنظيم للأرض، مش مقابل التصميم اللي رسمته.</li><li>افحص التغطية وعدد الطوابق مقابل بعضهم: معامل المساحة ÷ التغطية = عدد الطوابق، فـ1.6 ÷ 0.4 = 4.</li><li>افحص المنحدر بالنسبة مش بالنسبة المئوية: 1 إلى 12 هي 8.33%، و1 إلى 15 هي 6.67%. المنحدر اللي يمر بالضبط على 1:12 ما يترك مجال لتفاوت التنفيذ.</li><li>افحص زمن الرنين مقابل استخدام الغرفة: من 0.6 إلى 0.8 ثانية للكلام، ومن 1.0 إلى 1.5 للموسيقى، وفوق 2 ثانية القاعة بدها معالجة.</li><li>افحص الدهان بالمساحة: وجتان على 120 م² بتغطية 10 م²/لتر تعني 24 لتر قبل الهدر.</li><li>افحص معامل الامتصاص اللي استخدمته. الجدار الجبسي العادي قريب من 0.02 والبلاط الصوتي 0.8، فنفس الغرفة تكون الضعف أو عشرة أضعاف.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>الارتدادات وحدود الارتفاع والمواقف وباقي غلاف التنظيم.</li><li>البسطات والدرابزين والميل العرضي والتصريف وكود الوصول المحلي.</li><li>الامتصاص المتغير مع التردد وشكل الغرفة والصدى والتصميم الصوتي الفعلي.</li><li>البرايمر ومسامية السطح وخسائر الرش والتغطية الحقيقية على جدارك.</li></ul>
<p>استخدم الرقم كفحص أول، بعدها أكّده بكود التنظيم ومعيار الوصول وبيانات المُصنّع.</p>'''),
)

ARTICLES['concrete-mix-materials']=dict(tool='/concrete-mix',
en=dict(h1='Concrete mix materials: cement, sand, gravel and water',
 title='Concrete Mix Materials: Cement Bags, Sand, Gravel and Water | EngiGrid',
 desc='How to work out cement bags, sand, gravel and water for a volume of concrete from a mix ratio such as 1:2:4, with two worked examples.',
 card='Cement bags, sand, gravel and water for a mix ratio, with worked examples.',
 body='''<p>You know the finished volume of concrete and the mix ratio, for example 1:2:4. The job is to turn that volume into bags of cement, cubic meters of sand and gravel, and liters of water.</p>
<h2>The steps</h2>
<ol><li>Dry volume = finished volume × 1.54. The dry loose materials take more space than the finished concrete.</li><li>Add the parts of the ratio together. For 1:2:4 the total is 7 parts.</li><li>Cement volume = dry volume × cement parts ÷ total parts. Cement mass = cement volume × 1440 kg/m³. Bags = cement mass ÷ 50 kg.</li><li>Sand and gravel volume = dry volume × their parts ÷ total parts.</li><li>Water = cement mass × water to cement ratio. A ratio of 0.5 means 0.5 liters per kilogram of cement.</li></ol>
'''+F('Dry volume = finished volume × 1.54\nCement (kg) = dry volume × cement parts ÷ total parts × 1440\nBags = cement (kg) ÷ 50\nSand or gravel (m³) = dry volume × its parts ÷ total parts\nWater (L) = cement (kg) × water to cement ratio')+'''
<h2>Worked example</h2>
<p>1 m³ of 1:2:4 concrete, water to cement ratio 0.5, no waste.</p>
<ul><li>Dry volume = 1 × 1.54 = 1.54 m³</li><li>Cement = 1.54 × 1 ÷ 7 = 0.22 m³ = 316.8 kg = 6.3 bags</li><li>Sand = 1.54 × 2 ÷ 7 = 0.44 m³</li><li>Gravel = 1.54 × 4 ÷ 7 = 0.88 m³</li><li>Water = 316.8 × 0.5 = 158.4 L</li></ul>
<p>A second check, half a cubic meter of the same mix: dry volume 0.77 m³, cement 158.4 kg = 3.2 bags, sand 0.22 m³, gravel 0.44 m³, water 79.2 L.</p>
<h2>Common mistakes</h2>
<ul><li>Using the finished volume as the dry volume. The 1.54 factor is the whole point: without it you order about a third too little.</li><li>Mixing by shovel. Parts are by volume, and a shovel is not a measure. Weighing or batching boxes give a far more consistent mix.</li><li>Adding water on site to make placing easier. The water to cement ratio drives strength, so extra water weakens the concrete.</li><li>Forgetting waste. Add it to the finished volume before you start, not to the bags afterwards.</li></ul>
<p>The numbers above come from the same code as the calculator, so you can check them there.</p>'''),
ar=dict(h1='مواد خلطة الخرسانة: الإسمنت والرمل والحصى والماء',
 title='مواد خلطة الخرسانة: أكياس الإسمنت والرمل والحصى والماء | EngiGrid',
 desc='كيف تحسب أكياس الإسمنت والرمل والحصى والماء لحجم من الخرسانة من نسبة خلط مثل 1:2:4، مع مثالين محلولين.',
 card='أكياس الإسمنت والرمل والحصى والماء لنسبة خلط، مع مثالين محلولين.',
 body='''<p>تعرف الحجم النهائي للخرسانة ونسبة الخلط، مثلاً 1:2:4. والمطلوب تحويل هذا الحجم إلى أكياس إسمنت وأمتار مكعبة من الرمل والحصى ولترات من الماء.</p>
<h2>الخطوات</h2>
<ol><li>حجم المواد الجافة = الحجم النهائي × 1.54. المواد الجافة المفككة تأخذ مساحة أكبر من الخرسانة النهائية.</li><li>اجمع أجزاء النسبة. لنسبة 1:2:4 المجموع 7 أجزاء.</li><li>حجم الإسمنت = حجم المواد الجافة × أجزاء الإسمنت ÷ مجموع الأجزاء. كتلة الإسمنت = حجم الإسمنت × 1440 كغ/م³. الأكياس = كتلة الإسمنت ÷ 50 كغ.</li><li>حجم الرمل والحصى = حجم المواد الجافة × أجزاؤهما ÷ مجموع الأجزاء.</li><li>الماء = كتلة الإسمنت × نسبة الماء إلى الإسمنت. نسبة 0.5 تعني 0.5 لتر لكل كيلوغرام إسمنت.</li></ol>
'''+F('Dry volume = finished volume × 1.54\nCement (kg) = dry volume × cement parts ÷ total parts × 1440\nBags = cement (kg) ÷ 50\nSand or gravel (m³) = dry volume × its parts ÷ total parts\nWater (L) = cement (kg) × water to cement ratio')+'''
<h2>مثال محلول</h2>
<p>1 م³ خرسانة بنسبة 1:2:4 ونسبة ماء إلى إسمنت 0.5، بدون هدر.</p>
<ul><li>حجم المواد الجافة = 1 × 1.54 = 1.54 م³</li><li>الإسمنت = 1.54 × 1 ÷ 7 = 0.22 م³ = 316.8 كغ = 6.3 أكياس</li><li>الرمل = 1.54 × 2 ÷ 7 = 0.44 م³</li><li>الحصى = 1.54 × 4 ÷ 7 = 0.88 م³</li><li>الماء = 316.8 × 0.5 = 158.4 لتر</li></ul>
<p>فحص ثانٍ، نصف متر مكعب من نفس الخلطة: حجم المواد الجافة 0.77 م³، الإسمنت 158.4 كغ = 3.2 أكياس، الرمل 0.22 م³، الحصى 0.44 م³، الماء 79.2 لتر.</p>
<h2>أخطاء شائعة</h2>
<ul><li>استخدام الحجم النهائي كحجم جاف. العامل 1.54 هو أساس الحساب: بدونه تطلب أقل بنحو الثلث.</li><li>الخلط بالمجرفة. الأجزاء بالحجم، والمجرفة ليست مقياساً. الوزن أو صناديق الخلط تعطي خلطة أثبت بكثير.</li><li>إضافة الماء في الموقع لتسهيل الصب. نسبة الماء إلى الإسمنت تحدد المقاومة، فالماء الزائد يضعف الخرسانة.</li><li>نسيان الهدر. أضفه إلى الحجم النهائي قبل أن تبدأ، لا إلى الأكياس بعدها.</li></ul>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك.</p>'''))

ARTICLES['transformer-sizing-kva']=dict(tool='/transformer-sizing',
en=dict(h1='How to size a transformer from the load',
 title='How to Size a Transformer (kVA) from the Load | EngiGrid',
 desc='From kW and power factor to kVA, demand factor, spare capacity and the next standard transformer size, with two worked examples.',
 card='From kW to kVA, demand and spare, and the next standard size, with examples.',
 body='''<p>A transformer is bought in kVA, but the load is usually given in kW. The job is to convert, allow for the fact that not everything runs at once, add spare capacity, and round up to a standard size.</p>
<h2>The steps</h2>
<ol><li>Load kVA = kW ÷ power factor. A 0.85 power factor turns 400 kW into about 471 kVA.</li><li>Apply the demand factor: load at demand = load kVA × demand ÷ 100.</li><li>Add spare: required kVA = load at demand × (1 + spare ÷ 100).</li><li>Pick the next standard rating at or above the requirement. Common IEC sizes run 15, 25, 50, 100, 160, 250, 315, 400, 500, 630, 800 and 1000 kVA.</li><li>Check the loading: load at demand ÷ chosen size. A transformer running near full load has no room to grow.</li></ol>
'''+F('Load kVA = kW ÷ PF\nLoad at demand = load kVA × demand ÷ 100\nRequired kVA = load at demand × (1 + spare ÷ 100)\nSize = next standard rating above the requirement\nCurrent (A) = kVA × 1000 ÷ (√3 × V) for three phase')+'''
<h2>Worked example</h2>
<p>400 kW, power factor 0.85, demand 80%, spare 20%, 400 V secondary and 11 kV primary, three phase.</p>
<ul><li>Load at demand = 400 ÷ 0.85 × 0.80 = 376.5 kVA</li><li>Required = 376.5 × 1.20 = 451.8 kVA</li><li>Next standard size = 500 kVA</li><li>Loading at demand = 376.5 ÷ 500 = 75.3%</li><li>Secondary current = 500 × 1000 ÷ (√3 × 400) = 721.7 A, primary current = 500 ÷ (√3 × 11) = 26.2 A</li></ul>
<p>A second check, a small load: 100 kW, power factor 0.9, demand 100%, no spare. Load = 100 ÷ 0.9 = 111.1 kVA, so the next standard size is 125 kVA, loaded at 88.9%.</p>
<h2>What this does not check</h2>
<ul><li>Motor starting current, which is several times the running current and can dip the voltage.</li><li>Harmonics, altitude and temperature derating.</li><li>Future load growth beyond the spare you allowed. If the building will grow, size for it now.</li></ul>
<p>The numbers above come from the same code as the calculator, so you can check them there.</p>'''),
ar=dict(h1='كيف تحجّم محولاً من الحمل',
 title='كيف تحجّم محولاً (كيلوفولت أمبير) من الحمل | EngiGrid',
 desc='من الكيلوواط ومعامل القدرة إلى الكيلوفولت أمبير ومعامل الطلب والاحتياط وأول قياس قياسي أعلى، مع مثالين محلولين.',
 card='من الكيلوواط إلى الكيلوفولت أمبير والطلب والاحتياط وأول قياس قياسي، مع أمثلة.',
 body='''<p>يُشترى المحول بالكيلوفولت أمبير، لكن الحمل يُعطى عادة بالكيلوواط. والمطلوب هو التحويل، ومراعاة أن كل شيء لا يعمل معاً، وإضافة احتياط، والتقريب لأعلى قياس قياسي.</p>
<h2>الخطوات</h2>
<ol><li>حمل الكيلوفولت أمبير = الكيلوواط ÷ معامل القدرة. معامل 0.85 يحوّل 400 كيلوواط إلى نحو 471 كيلوفولت أمبير.</li><li>طبّق معامل الطلب: الحمل عند الطلب = حمل الكيلوفولت أمبير × الطلب ÷ 100.</li><li>أضف الاحتياط: الكيلوفولت أمبير المطلوب = الحمل عند الطلب × (1 + الاحتياط ÷ 100).</li><li>اختر أول قياس قياسي يساوي المطلوب أو أعلى منه. القياسات الشائعة 15 و25 و50 و100 و160 و250 و315 و400 و500 و630 و800 و1000 كيلوفولت أمبير.</li><li>تحقق من نسبة التحميل: الحمل عند الطلب ÷ القياس المختار. المحول الذي يعمل قريباً من كامل حمولته لا يترك مجالاً للتوسع.</li></ol>
'''+F('Load kVA = kW ÷ PF\nLoad at demand = load kVA × demand ÷ 100\nRequired kVA = load at demand × (1 + spare ÷ 100)\nSize = next standard rating above the requirement\nCurrent (A) = kVA × 1000 ÷ (√3 × V) for three phase')+'''
<h2>مثال محلول</h2>
<p>400 كيلوواط، معامل قدرة 0.85، طلب 80%، احتياط 20%، ثانوي 400 فولت وابتدائي 11 كيلوفولت، ثلاثي الطور.</p>
<ul><li>الحمل عند الطلب = 400 ÷ 0.85 × 0.80 = 376.5 كيلوفولت أمبير</li><li>المطلوب = 376.5 × 1.20 = 451.8 كيلوفولت أمبير</li><li>أول قياس قياسي أعلى = 500 كيلوفولت أمبير</li><li>التحميل عند الطلب = 376.5 ÷ 500 = 75.3%</li><li>تيار الثانوي = 500 × 1000 ÷ (√3 × 400) = 721.7 أمبير، وتيار الابتدائي = 500 ÷ (√3 × 11) = 26.2 أمبير</li></ul>
<p>فحص ثانٍ، حمل صغير: 100 كيلوواط، معامل قدرة 0.9، طلب 100%، بلا احتياط. الحمل = 100 ÷ 0.9 = 111.1 كيلوفولت أمبير، فأول قياس قياسي أعلى هو 125 كيلوفولت أمبير، محمّلاً بنسبة 88.9%.</p>
<h2>ما لا يغطيه هذا الحساب</h2>
<ul><li>تيار إقلاع المحركات، وهو أضعاف تيار التشغيل وقد يخفض الجهد.</li><li>الحمويات والارتفاع وتخفيض القدرة مع الحرارة.</li><li>نمو الحمل المستقبلي فوق الاحتياط الذي خصصته. إذا كان المبنى سيتوسع، حجّم له من الآن.</li></ul>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك.</p>'''))

ARTICLES['cooling-load-room']=dict(tool='/cooling-load',
en=dict(h1='Room cooling load: sensible, latent and the sensible heat ratio',
 title='Room Cooling Load: Sensible, Latent and SHR Explained | EngiGrid',
 desc='How a room cooling load is built up: heat through the fabric, people, lights, equipment and ventilation air, with two worked examples.',
 card='Fabric, people, lights, equipment and ventilation, with worked examples.',
 body='''<p>A cooling load is not one number from one formula. It is the sum of every heat source in the room, split into sensible heat, which raises the temperature, and latent heat, which comes with moisture.</p>
<h2>The build-up</h2>
<ol><li>Fabric gain = area × U-value × temperature difference. This is the heat through walls and roof.</li><li>People: 75 W sensible and 55 W latent each, for light office work.</li><li>Lights and equipment: their full wattage counts as sensible heat.</li><li>Ventilation: 1.2 × air flow in L/s × temperature difference, sensible only in this estimate.</li><li>Total = sensible + latent. Sensible heat ratio (SHR) = sensible ÷ total.</li></ol>
'''+F('Fabric = area × U × ΔT\nSensible = fabric + 75 × persons + lighting + equipment + 1.2 × L/s × ΔT\nLatent = 55 × persons\nTotal = sensible + latent\nSHR = sensible ÷ total')+'''
<h2>Worked example</h2>
<p>A 100 m² room, U-value 1.5 W/m²K, 10 K difference, 10 people, 1000 W of lights, 2000 W of equipment, 50 L/s of outdoor air.</p>
<ul><li>Fabric = 100 × 1.5 × 10 = 1500 W</li><li>People = 750 W sensible and 550 W latent</li><li>Ventilation = 1.2 × 50 × 10 = 600 W</li><li>Sensible = 1500 + 750 + 1000 + 2000 + 600 = 5850 W</li><li>Total = 5850 + 550 = 6400 W = 6.4 kW, SHR = 0.91</li></ul>
<p>A second check, a small office: 20 m², U 1.0, 8 K, 2 people, 200 W of lights, 300 W of equipment, 10 L/s of air. Fabric 160 W, people 150 W sensible and 110 W latent, ventilation 96 W. Sensible 906 W, total 1016 W, about 1.0 kW, SHR 0.89.</p>
<h2>Limits</h2>
<ul><li>This is a first estimate. A real load calculation also takes the sun through glass, orientation, shading and the ventilation latent load.</li><li>The 75 W and 55 W per person suit light office work. A hall or a gym needs higher values.</li><li>The U-value is for the whole envelope, walls and roof together. Use the outside-facing area, not the floor area, when you know it.</li></ul>
<p>The numbers above come from the same code as the calculator, so you can check them there.</p>'''),
ar=dict(h1='حمل تبريد الغرفة: المحسوس والكامن ونسبة الحرارة المحسوسة',
 title='حمل تبريد الغرفة: المحسوس والكامن وSHR | EngiGrid',
 desc='كيف يتكون حمل تبريد الغرفة: الحرارة عبر الغلاف والأشخاص والإنارة والمعدات وهواء التهوية، مع مثالين محلولين.',
 card='الغلاف والأشخاص والإنارة والمعدات والتهوية، مع مثالين محلولين.',
 body='''<p>حمل التبريد ليس رقماً واحداً من معادلة واحدة. إنه مجموع كل مصادر الحرارة في الغرفة، مقسوماً إلى حرارة محسوسة ترفع درجة الحرارة، وحرارة كامنة تأتي مع الرطوبة.</p>
<h2>كيف يتكون</h2>
<ol><li>حرارة الغلاف = المساحة × معامل U × فرق الحرارة. وهي الحرارة عبر الجدران والسقف.</li><li>الأشخاص: 75 واط محسوس و55 واط كامن لكل شخص، لعمل مكتبي خفيف.</li><li>الإنارة والمعدات: كامل قدرتها بالواط تُحسب حرارة محسوسة.</li><li>التهوية: 1.2 × تدفق الهواء (لتر/ث) × فرق الحرارة، محسوسة فقط في هذا التقدير.</li><li>الكلي = المحسوس + الكامن. نسبة الحرارة المحسوسة = المحسوس ÷ الكلي.</li></ol>
'''+F('Fabric = area × U × ΔT\nSensible = fabric + 75 × persons + lighting + equipment + 1.2 × L/s × ΔT\nLatent = 55 × persons\nTotal = sensible + latent\nSHR = sensible ÷ total')+'''
<h2>مثال محلول</h2>
<p>غرفة 100 م²، معامل U يساوي 1.5 W/m²K، فرق حرارة 10 K، و10 أشخاص، و1000 واط إنارة، و2000 واط معدات، و50 لتر/ث هواء خارجي.</p>
<ul><li>الغلاف = 100 × 1.5 × 10 = 1500 واط</li><li>الأشخاص = 750 واط محسوس و550 واط كامن</li><li>التهوية = 1.2 × 50 × 10 = 600 واط</li><li>المحسوس = 1500 + 750 + 1000 + 2000 + 600 = 5850 واط</li><li>الكلي = 5850 + 550 = 6400 واط = 6.4 كيلوواط، ونسبة الحرارة المحسوسة 0.91</li></ul>
<p>فحص ثانٍ، مكتب صغير: 20 م²، معامل U يساوي 1.0، فرق 8 K، شخصان، 200 واط إنارة، 300 واط معدات، 10 لتر/ث هواء. الغلاف 160 واط، الأشخاص 150 واط محسوس و110 واط كامن، التهوية 96 واط. المحسوس 906 واط، والكلي 1016 واط، أي نحو 1.0 كيلوواط، ونسبة الحرارة المحسوسة 0.89.</p>
<h2>الحدود</h2>
<ul><li>هذا تقدير أولي. الحساب الحقيقي يشمل أيضاً الشمس عبر الزجاج والاتجاه والتظليل والحمل الكامن لهواء التهوية.</li><li>القيم 75 واط و55 واط لكل شخص تناسب عملاً مكتبياً خفيفاً. القاعات والصالات تحتاج قيماً أعلى.</li><li>معامل U للغلاف كله، الجدران والسقف معاً. استخدم المساحة المكشوفة للخارج لا مساحة الأرضية إذا كانت معروفة.</li></ul>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك.</p>'''))

ARTICLES['steel-weight-members']=dict(tool='/steel-weight',
en=dict(h1='Steel weight from section area and length',
 title='Steel Weight from Section Area and Length | EngiGrid',
 desc='How to get the weight of a steel member from its cross-section area and length, with a section table check and two worked examples.',
 card='Weight from section area and length, with worked examples.',
 body='''<p>Steel is sold by weight, but sections are listed by area. The job is to turn the area from the section table into kilograms, and then into tonnes for a batch.</p>
<h2>The formula</h2>
<p>Steel weighs 7850 kg/m³. Convert the area from cm² to m² first, then multiply by length and density.</p>
'''+F('Area (m²) = area (cm²) ÷ 10,000\nWeight (kg) = area (m²) × length (m) × density (kg/m³)\nTotal = weight × pieces\nTonnes = total ÷ 1000')+'''
<h2>Worked example</h2>
<p>A section of 50 cm², 6 m long, steel at 7850 kg/m³, ten pieces.</p>
<ul><li>Area = 50 ÷ 10,000 = 0.005 m²</li><li>One piece = 0.005 × 6 × 7850 = 235.5 kg</li><li>Ten pieces = 2355 kg = 2.36 t</li></ul>
<p>A second check: a beam of 36 cm², 12 m long, one piece. Area 0.0036 m², weight 0.0036 × 12 × 7850 = 339.1 kg.</p>
<h2>Things to watch</h2>
<ul><li>Take the area from the section table, not from the outside dimensions. A 200 mm I-beam is about 28 to 60 cm² depending on its weight per metre.</li><li>Steel is 7850 kg/m³. Stainless is 7900 to 8000, aluminium is 2700, so the same section in aluminium weighs about a third.</li><li>This is the nominal weight. Mill tolerance and rolling allowance move a delivered load by 2 to 5%, which matters when you are near a crane or truck limit.</li></ul>
<p>The numbers above come from the same code as the calculator, so you can check them there.</p>'''),
ar=dict(h1='وزن الفولاذ من مساحة المقطع والطول',
 title='وزن الفولاذ من مساحة المقطع والطول | EngiGrid',
 desc='كيف تحسب وزن قطعة فولاذية من مساحة مقطعها وطولها، مع فحص من جدول المقاطع ومثالين محلولين.',
 card='الوزن من مساحة المقطع والطول، مع مثالين محلولين.',
 body='''<p>يُباع الفولاذ بالوزن، لكن المقاطع تُدرج بالمساحة. والمطلوب هو تحويل المساحة من جدول المقاطع إلى كيلوغرامات، ثم إلى أطنان لدفعة كاملة.</p>
<h2>الصيغة</h2>
<p>يزن الفولاذ 7850 كغ/م³. حوّل المساحة من سم² إلى م² أولاً، ثم اضرب بالطول والكثافة.</p>
'''+F('Area (m²) = area (cm²) ÷ 10,000\nWeight (kg) = area (m²) × length (m) × density (kg/m³)\nTotal = weight × pieces\nTonnes = total ÷ 1000')+'''
<h2>مثال محلول</h2>
<p>مقطع مساحته 50 سم²، طوله 6 م، فولاذ بكثافة 7850 كغ/م³، عشر قطع.</p>
<ul><li>المساحة = 50 ÷ 10,000 = 0.005 م²</li><li>القطعة الواحدة = 0.005 × 6 × 7850 = 235.5 كغ</li><li>عشر قطع = 2355 كغ = 2.36 طن</li></ul>
<p>فحص ثانٍ: جسر مساحته 36 سم²، طوله 12 م، قطعة واحدة. المساحة 0.0036 م²، والوزن 0.0036 × 12 × 7850 = 339.1 كغ.</p>
<h2>انتبه إلى</h2>
<ul><li>خذ المساحة من جدول المقاطع، لا من الأبعاد الخارجية. الجسر I بارتفاع 200 مم مساحته نحو 28 إلى 60 سم² حسب وزنه للمتر.</li><li>الفولاذ 7850 كغ/م³. الستانلس 7900 إلى 8000، والألمنيوم 2700، فالمقطع نفسه بالألمنيوم يزن نحو الثلث.</li><li>هذا الوزن الاسمي. تفاوت المصنع وسماحية الدرفلة تغيّر حمولة التسليم بنسبة 2 إلى 5%، وهذا مهم عندما تكون قريباً من حد رافعة أو شاحنة.</li></ul>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك.</p>'''))

ARTICLES['duct-size-velocity']=dict(tool='/duct-size',
en=dict(h1='Duct size from air flow and velocity',
 title='Duct Size from Air Flow and Velocity | EngiGrid',
 desc='How to size a duct from the air flow and the velocity you want, and how to convert between a round and a rectangular duct, with two worked examples.',
 card='Round and rectangular duct sizes from flow and velocity, with examples.',
 body='''<p>A duct is sized from two numbers: how much air it must carry, and how fast that air may move. Fast air means a smaller duct but more noise and pressure loss. Slow air means a bigger, quieter duct.</p>
<h2>The formulas</h2>
'''+F('Area (m²) = flow (L/s) ÷ 1000 ÷ velocity (m/s)\nRound diameter = √(4 × area ÷ π)\nRectangular 2:1: width = √(2 × area), height = area ÷ width')+'''
<p>Usual velocities: 3 to 5 m/s in a main duct, 2 to 3 m/s in a branch, and under 2 m/s near a diffuser to keep the noise down.</p>
<h2>Worked example</h2>
<p>A main duct carries 500 L/s at 5 m/s.</p>
<ul><li>Area = 500 ÷ 1000 ÷ 5 = 0.1 m²</li><li>Round diameter = √(4 × 0.1 ÷ π) = 0.357 m = 357 mm</li><li>Rectangular 2:1: width = √(2 × 0.1) = 447 mm, height = 0.1 ÷ 0.447 = 224 mm</li></ul>
<p>A second check, a branch at 120 L/s and 3 m/s: area 0.04 m², round diameter 226 mm, rectangular 283 × 141 mm.</p>
<h2>Things to watch</h2>
<ul><li>A round duct carries the same air with less pressure loss than a rectangular one. Use rectangular only where the space needs it.</li><li>The rectangular size is a 2:1 shape with the same area. Real duct sizes come in standard steps, so round up to the next size you can buy.</li><li>Do not size a duct from the fan alone. The flow comes from the cooling or ventilation load of the rooms it serves.</li></ul>
<p>The numbers above come from the same code as the calculator, so you can check them there.</p>'''),
ar=dict(h1='تحجيم الدكت من تدفق الهواء والسرعة',
 title='تحجيم الدكت من تدفق الهواء والسرعة | EngiGrid',
 desc='كيف تحجّم دكتاً من تدفق الهواء والسرعة المطلوبة، وكيف تحوّل بين دكت دائري ومستطيل، مع مثالين محلولين.',
 card='مقاسات الدكت الدائري والمستطيل من التدفق والسرعة، مع أمثلة.',
 body='''<p>يُحجَّم الدكت من رقمين: كم هواء يجب أن ينقل، وبأي سرعة يسمح للهواء أن يتحرك. الهواء السريع يعني دكتاً أصغر لكن ضجيجاً وفقد ضغط أكبر. والهواء البطيء يعني دكتاً أكبر وأهدأ.</p>
<h2>الصيغ</h2>
'''+F('Area (m²) = flow (L/s) ÷ 1000 ÷ velocity (m/s)\nRound diameter = √(4 × area ÷ π)\nRectangular 2:1: width = √(2 × area), height = area ÷ width')+'''
<p>السرعات المعتادة: 3 إلى 5 م/ث في الدكت الرئيسي، و2 إلى 3 م/ث في الفرعي، وأقل من 2 م/ث قرب الناشر لتقليل الضجيج.</p>
<h2>مثال محلول</h2>
<p>دكت رئيسي ينقل 500 لتر/ث عند 5 م/ث.</p>
<ul><li>المساحة = 500 ÷ 1000 ÷ 5 = 0.1 م²</li><li>القطر الدائري = √(4 × 0.1 ÷ π) = 0.357 م = 357 مم</li><li>مستطيل 2:1: العرض = √(2 × 0.1) = 447 مم، والارتفاع = 0.1 ÷ 0.447 = 224 مم</li></ul>
<p>فحص ثانٍ، فرع عند 120 لتر/ث و3 م/ث: المساحة 0.04 م²، والقطر الدائري 226 مم، والمستطيل 283 × 141 مم.</p>
<h2>انتبه إلى</h2>
<ul><li>الدكت الدائري ينقل نفس الهواء بفقد ضغط أقل من المستطيل. استخدم المستطيل فقط حيث تفرض المساحة ذلك.</li><li>المقاس المستطيل بنسبة 2:1 وبنفس المساحة. المقاسات الحقيقية تأتي بخطوات قياسية، فقرّب للأعلى للمقاس المتوفر.</li><li>لا تحجّم الدكت من المروحة وحدها. التدفق يأتي من حمل التبريد أو التهوية للغرف التي يخدمها.</li></ul>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك.</p>'''))

# ---- added 12 Dec 2026 (first autonomous daily session). Numbers computed with calc.js pumpTdh and hand-checked. ----
ARTICLES['pump-total-dynamic-head']=dict(tool='/pump-tdh',
en=dict(h1='Pump total dynamic head (TDH): suction, discharge and losses',
 title='Pump Total Dynamic Head (TDH) Explained, with an Example | EngiGrid',
 desc='How to calculate a pump total dynamic head from suction lift, discharge static head and pipe losses, then the hydraulic and shaft power, with two worked examples.',
 card='Suction lift plus discharge head plus pipe losses, with worked examples.',
 body='''<p>A pump does not only lift water from one level to another. It also pays for the friction in the pipes and fittings on the way. The total dynamic head, or TDH, is the sum of both, and it is the head you use to pick the pump from its curve.</p>
<h2>The formula</h2>
'''+F('TDH = suction lift + discharge static head + pipe and fitting losses\nFlow (L/s) = flow (m³/h) ÷ 3.6\nHydraulic power (kW) = 9.81 × flow (m³/s) × TDH\nShaft power = hydraulic power ÷ pump efficiency')+'''
<p>Suction lift is measured from the water level in the suction tank to the pump. If the pump sits below the water level (flooded suction), the lift is zero in this calculator. Discharge static head is measured from the pump up to the discharge level. Pipe and fitting losses are the friction loss at your flow; get them from the pipe pressure drop calculator or from the pump supplier, and do not leave them out: they are often a third of the total head.</p>
<h2>Worked example</h2>
<p>A pump lifts water 4 m from a tank and discharges it 20 m above the pump. Pipe and fitting losses at the duty flow are 6 m. The flow is 50 m³/h and the pump efficiency is 70%.</p>
<ul><li>TDH = 4 + 20 + 6 = 30 m</li><li>Flow = 50 ÷ 3.6 = 13.89 L/s</li><li>Hydraulic power = 9.81 × (50 ÷ 3600) × 30 = 4.09 kW</li><li>Shaft power = 4.09 ÷ 0.70 = 5.84 kW</li></ul>
<p>A second check with flooded suction: no suction lift, 35 m discharge head, 8 m of losses, 72 m³/h (20 L/s) at 75% efficiency. TDH = 0 + 35 + 8 = 43 m, hydraulic power = 9.81 × 0.02 × 43 = 8.44 kW, and shaft power = 8.44 ÷ 0.75 = 11.25 kW.</p>
<h2>Common mistakes</h2>
<ul><li>Forgetting the pipe losses and picking the pump on static head alone. The pump then delivers less flow than you planned.</li><li>Measuring suction lift from the pump instead of from the water level. The water level is what matters, and it moves as the tank empties.</li><li>Using the losses at a different flow. Friction grows fast with flow, so the loss must match your duty point.</li><li>Reading shaft power as motor size. The motor must be larger than the shaft power; use the pump power calculator for the motor size and its margin.</li><li>Mixing flow units: 50 m³/h is 13.89 L/s, not 50 L/s.</li></ul>
<p>The numbers above come from the same code as the calculator, so you can check them there. Before you buy, match the duty point (flow and TDH together) against the pump curve and the supplier data.</p>'''),
ar=dict(h1='الرفع الكلي للمضخة (TDH): السحب والدفع والفواقد',
 title='الرفع الكلي للمضخة (TDH): شرح ومثال محلول | EngiGrid',
 desc='كيف تحسب الرفع الكلي الديناميكي للمضخة من رفع السحب وضاغط الدفع الساكن وفواقد الأنابيب، ثم القدرة الهيدروليكية وقدرة العمود، مع مثالين محلولين.',
 card='رفع السحب زائد ضاغط الدفع زائد فواقد الأنابيب، مع مثالين محلولين.',
 body='''<p>المضخة لا ترفع الماء من منسوب إلى آخر فقط، بل تدفع أيضاً ثمن الاحتكاك في الأنابيب والوصلات على الطريق. الرفع الكلي الديناميكي، أو TDH، هو مجموع الاثنين، وهو الضاغط الذي تختار به المضخة من منحنى أدائها.</p>
<h2>الصيغة</h2>
'''+F('TDH = suction lift + discharge static head + pipe losses\nFlow (L/s) = flow (m³/h) ÷ 3.6\nHydraulic power (kW) = 9.81 × flow (m³/s) × TDH\nShaft power = hydraulic power ÷ pump efficiency')+'''
<p>أي: الرفع الكلي = رفع السحب + ضاغط الدفع الساكن + فواقد الأنابيب والوصلات، والتدفق باللتر/ث يساوي التدفق بالم³/سا مقسوماً على 3.6، وقدرة العمود تساوي القدرة الهيدروليكية مقسومة على كفاءة المضخة. رفع السحب يُقاس من سطح الماء في خزان السحب إلى المضخة، وإذا كانت المضخة تحت سطح الماء (سحب مغمور) فالرفع صفر في هذه الحاسبة. وضاغط الدفع الساكن يُقاس من المضخة إلى منسوب التصريف. أما فواقد الأنابيب والوصلات فهي فقد الاحتكاك عند تدفقك؛ خذها من حاسبة هبوط ضغط الأنابيب أو من مورّد المضخة، ولا تتجاهلها: كثيراً ما تكون ثلث الضاغط الكلي.</p>
<h2>مثال محلول</h2>
<p>مضخة ترفع الماء 4 م من خزان وتدفعه 20 م فوق المضخة. فواقد الأنابيب والوصلات عند تدفق التشغيل 6 م، والتدفق 50 م³/سا وكفاءة المضخة 70%.</p>
<ul><li>الرفع الكلي TDH = 4 + 20 + 6 = 30 م</li><li>التدفق = 50 ÷ 3.6 = 13.89 لتر/ث</li><li>القدرة الهيدروليكية = 9.81 × (50 ÷ 3600) × 30 = 4.09 kW</li><li>قدرة العمود = 4.09 ÷ 0.70 = 5.84 kW</li></ul>
<p>فحص ثانٍ بسحب مغمور: بلا رفع سحب، ضاغط دفع 35 م، فواقد 8 م، تدفق 72 م³/سا (20 لتر/ث) وكفاءة 75%. الرفع الكلي = 0 + 35 + 8 = 43 م، والقدرة الهيدروليكية = 9.81 × 0.02 × 43 = 8.44 kW، وقدرة العمود = 8.44 ÷ 0.75 = 11.25 kW.</p>
<h2>أخطاء شائعة</h2>
<ul><li>نسيان فواقد الأنابيب واختيار المضخة على الضاغط الساكن وحده، فتعطي المضخة تدفقاً أقل مما خططت له.</li><li>قياس رفع السحب من المضخة بدل سطح الماء. سطح الماء هو المهم، وهو يتحرك كلما فرغ الخزان.</li><li>استخدام الفواقد عند تدفق مختلف. الاحتكاك يكبر بسرعة مع التدفق، فيجب أن تطابق الفواقد نقطة تشغيلك.</li><li>اعتبار قدرة العمود حجماً للمحرك. المحرك يجب أن يكون أكبر من قدرة العمود؛ استخدم حاسبة قدرة المضخة لحجم المحرك وهامشه.</li><li>خلط وحدات التدفق: 50 م³/سا تساوي 13.89 لتر/ث، لا 50 لتر/ث.</li></ul>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. وقبل الشراء، طابِق نقطة التشغيل (التدفق والرفع الكلي معاً) مع منحنى المضخة وبيانات المورّد.</p>'''))

ARTICLES['short-circuit-current']=dict(tool='/short-circuit',
en=dict(h1='Short-circuit current at a transformer: impedance, fault kA and MVA',
 title='Short-Circuit Current Explained: Transformer Impedance, kA and MVA | EngiGrid',
 desc='How to calculate three-phase short-circuit current at transformer terminals and at a cable end from kVA, impedance percent and cable impedance, with two worked examples.',
 card='Transformer impedance to fault kA and MVA, at the terminals and after a cable.',
 body='''<p>Before you choose a breaker or a panel, you need to know how much current would flow if a bolted three-phase fault happened at that point. That prospective short-circuit current is not the load current: on a 1000 kVA transformer the full-load current at 400 V is about 1,443 A, while the fault current at the terminals can be more than sixteen times larger. The breaker must be able to interrupt the fault value, not the load value.</p>
<h2>The formula</h2>
'''+F('Transformer impedance Zt (Ω) = (V² × Z% ÷ 100) ÷ (S × 1000)\nTotal impedance Z = Zt + Zcable\nShort-circuit current Isc = V ÷ (√3 × Z)\nFault level (MVA) = √3 × V × Isc ÷ 1,000,000')+'''
<p>Here S is the transformer rating in kVA, Z% is its impedance percent from the nameplate, V is the secondary line-to-line voltage in volts, and Zcable is the cable loop impedance to the fault point. In the calculator the cable impedance is entered in milliohms (mΩ), so 5 mΩ is 0.005 Ω. Set the cable impedance to 0 to get the fault current at the transformer terminals. A quick sanity check at the terminals is Isc = full-load current ÷ (Z% ÷ 100).</p>
<h2>Worked example</h2>
<p>A 1000 kVA transformer has 6% impedance and a 400 V secondary. The fault is first at the terminals, then at the end of a cable whose loop impedance is 5 mΩ.</p>
<ul><li>Zt = (400² × 0.06) ÷ 1,000,000 = 0.0096 Ω = 9.60 mΩ</li><li>At the terminals: Isc = 400 ÷ (1.732 × 0.0096) = 24,056 A = 24.06 kA</li><li>Fault level at the terminals = 1.732 × 400 × 24,056 ÷ 1,000,000 = 16.67 MVA</li><li>With the cable: Z = 9.60 + 5.00 = 14.60 mΩ</li><li>At the cable end: Isc = 400 ÷ (1.732 × 0.0146) = 15,818 A = 15.82 kA</li><li>Fault level at the cable end = 10.96 MVA</li></ul>
<p>Sanity check: the full-load current is 1,000,000 ÷ (1.732 × 400) = 1,443 A, and 1,443 ÷ 0.06 = 24,056 A, which matches the terminal value. The cable does not change the fault at the transformer, but it reduces the fault that a device at the far end must interrupt.</p>
<h2>Second check</h2>
<p>A smaller 500 kVA transformer at 5% impedance and 400 V, with 10 mΩ of cable: Zt = (400² × 0.05) ÷ 500,000 = 16.00 mΩ. The terminal fault is 14.43 kA (10.00 MVA). With the cable the total is 26.00 mΩ and the fault at the end falls to 8.88 kA (6.15 MVA). A smaller transformer, or a longer cable, means a lower fault current.</p>
<h2>How to use the result</h2>
<p>Use the value at the exact point where the device sits. A main breaker at the transformer needs a breaking capacity above the terminal value in the example (24.06 kA); a breaker at the far end of that cable is screened against the lower value (15.82 kA). The breaking capacity printed on the device, at your voltage, must exceed the prospective current at its location, with the margin and the service rating your project standard and the manufacturer require. This calculation is a preliminary screen, not a protection study: selectivity, cable thermal withstand, earth faults and arc-flash energy still have to be checked separately.</p>
<h2>Common mistakes</h2>
<ul><li>Comparing the fault current with the load current. The breaker interrupts the fault; the load only sizes the normal rating.</li><li>Using 230 V in the √3 formula. The formula takes the line-to-line voltage (400 V here); √3 already converts between phase and line values.</li><li>Forgetting the ×1000 for kVA. The rating must be in volt-amperes in the impedance formula, or the impedance comes out a thousand times too large.</li><li>Entering the cable impedance in ohms in a milliohm field, or entering one conductor value where the calculator expects the loop impedance to the fault point.</li><li>Using the cable-end value for a breaker installed at the transformer. The upstream device sees the higher terminal fault.</li><li>Reading Z% from a different transformer or a different tap voltage. Impedance percent belongs to the nameplate rating and voltage of the unit in front of you.</li></ul>
<h2>What this calculation does not include</h2>
<p>The calculator assumes an infinite source upstream of the transformer, so the supply network impedance is ignored and the terminal result is the transformer-limited value. It adds the cable impedance as a single scalar, without separating resistance and reactance. Motor contribution, which can raise the fault briefly near large motors, and arc impedance, which lowers it, are not included. The result is the symmetrical three-phase fault current; single-phase and earth faults, the asymmetrical peak, and thermal damage checks need their own calculations.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. For a final design, confirm the transformer nameplate data and the cable impedances, and have the protection checked against the manufacturer data and your local requirements.</p>'''),
ar=dict(h1='تيار القصر عند المحول: المعاوقة وتيار العطل بالكيلو أمبير ومستوى العطل',
 title='تيار القصر عند المحول: شرح المعاوقة وحساب kA وMVA | EngiGrid',
 desc='كيف تحسب تيار القصر ثلاثي الطور عند أطراف المحول وعند نهاية الكبل من القدرة kVA ونسبة المعاوقة ومعاوقة الكبل، مع مثالين محلولين.',
 card='من معاوقة المحول إلى تيار العطل kA ومستوى العطل MVA، عند الأطراف وبعد الكبل.',
 body='''<p>قبل اختيار قاطع أو لوحة، يجب أن تعرف كم سيكون التيار لو حدث عطل ثلاثي الطور مباشر عند تلك النقطة. هذا التيار المتوقع للعطل ليس تيار الحمل: محول 1000 kVA تيار حمله الكامل عند 400 فولت نحو 1,443 أمبير، بينما تيار العطل عند أطرافه قد يكون أكبر بأكثر من ستة عشر ضعفاً. القاطع يجب أن يقدر على قطع قيمة العطل، لا قيمة الحمل.</p>
<h2>الصيغة</h2>
'''+F('Zt (Ω) = (V² × Z% ÷ 100) ÷ (S × 1000)\nZ = Zt + Zcable\nIsc = V ÷ (√3 × Z)\nMVA = √3 × V × Isc ÷ 1,000,000')+'''
<p>أي: معاوقة المحول Zt بالأوم تساوي مربع الفولت مضروباً في نسبة المعاوقة مقسوماً على قدرة المحول بالفولت أمبير، والمعاوقة الكلية هي معاوقة المحول زائد معاوقة حلقة الكبل حتى نقطة العطل، وتيار القصر يساوي الفولت مقسوماً على جذر 3 مضروباً في المعاوقة الكلية. هنا S قدرة المحول بـkVA، وZ% نسبة معاوقته من لوحة البيانات، وV فولت الثانوي بين خطين. في الحاسبة تُدخل معاوقة الكبل بالملي أوم (mΩ)، فالـ5 mΩ تساوي 0.005 أوم. اجعل معاوقة الكبل صفراً لتحصل على تيار العطل عند أطراف المحول. وفحص سريع عند الأطراف: تيار القصر يساوي تيار الحمل الكامل مقسوماً على نسبة المعاوقة ككسر.</p>
<h2>مثال محلول</h2>
<p>محول 1000 kVA بمعاوقة 6% وثانوي 400 فولت. العطل أولاً عند الأطراف، ثم عند نهاية كبل معاوقة حلقته 5 mΩ.</p>
<ul><li>Zt = (400² × 0.06) ÷ 1,000,000 = 0.0096 أوم = 9.60 mΩ</li><li>عند الأطراف: Isc = 400 ÷ (1.732 × 0.0096) = 24,056 أمبير = 24.06 kA</li><li>مستوى العطل عند الأطراف = 1.732 × 400 × 24,056 ÷ 1,000,000 = 16.67 MVA</li><li>مع الكبل: Z = 9.60 + 5.00 = 14.60 mΩ</li><li>عند نهاية الكبل: Isc = 400 ÷ (1.732 × 0.0146) = 15,818 أمبير = 15.82 kA</li><li>مستوى العطل عند نهاية الكبل = 10.96 MVA</li></ul>
<p>فحص سريع: تيار الحمل الكامل = 1,000,000 ÷ (1.732 × 400) = 1,443 أمبير، و1,443 ÷ 0.06 = 24,056 أمبير، وهو ما يطابق قيمة الأطراف. الكبل لا يغيّر العطل عند المحول، لكنه يخفّض العطل الذي يجب على جهاز في نهايته أن يقطعه.</p>
<h2>فحص ثانٍ</h2>
<p>محول أصغر 500 kVA بمعاوقة 5% و400 فولت، مع كبل 10 mΩ: Zt = (400² × 0.05) ÷ 500,000 = 16.00 mΩ. تيار العطل عند الأطراف 14.43 kA (10.00 MVA)، ومع الكبل تصبح الكلية 26.00 mΩ وينزل العطل عند النهاية إلى 8.88 kA (6.15 MVA). محول أصغر، أو كبل أطول، يعني تيار عطل أقل.</p>
<h2>كيف تستخدم النتيجة</h2>
<p>استخدم القيمة عند النقطة التي يجلس فيها الجهاز بالضبط. القاطع الرئيسي عند المحول يحتاج قدرة قطع أعلى من قيمة الأطراف في المثال (24.06 kA)، أما قاطع في نهاية ذلك الكبل فيُفحص مقابل القيمة الأقل (15.82 kA). قدرة القطع المكتوبة على الجهاز، عند فولتك، يجب أن تتجاوز التيار المتوقع عند موقعه، مع الهامش وقدرة الخدمة التي يطلبها معيار مشروعك والمصنّع. هذا الحساب فحص أولي، وليس دراسة حماية: الانتقائية، وتحمل الكبل الحراري، وأعطال الأرضي، وطاقة القوس الكهربائي ما زالت تحتاج فحوصاً منفصلة.</p>
<h2>أخطاء شائعة</h2>
<ul><li>مقارنة تيار العطل بتيار الحمل. القاطع يقطع العطل، أما الحمل فيحدد القيمة الاسمية العادية فقط.</li><li>استخدام 230 فولت في صيغة جذر 3. الصيغة تأخذ الفولت بين خطين (400 فولت هنا)، وجذر 3 يقوم أصلاً بالتحويل بين قيم الطور والخط.</li><li>نسيان الضرب في 1000 لتحويل kVA. القدرة يجب أن تكون بالفولت أمبير في صيغة المعاوقة، وإلا خرجت المعاوقة أكبر بألف مرة.</li><li>إدخال معاوقة الكبل بالأوم في حقل بالملي أوم، أو إدخال قيمة موصل واحد بينما الحاسبة تنتظر معاوقة الحلقة حتى نقطة العطل.</li><li>استخدام قيمة نهاية الكبل لقاطع مركّب عند المحول. الجهاز في الأعلى يرى عطل الأطراف الأعلى.</li><li>قراءة Z% من محول آخر أو من فولت مبدّل (tap) مختلف. نسبة المعاوقة تخص قدرة لوحة البيانات وفولتها للمحول الذي أمامك.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>تفترض الحاسبة مصدراً لا نهائياً قبل المحول، فتُهمل معاوقة شبكة التغذية وتكون نتيجة الأطراف هي القيمة المحدودة بالمحول. وتضيف معاوقة الكبل كقيمة واحدة، دون فصل المقاومة عن المفاعلة. مساهمة المحركات، التي قد ترفع العطل لفترة قصيرة قرب المحركات الكبيرة، ومعاوقة القوس، التي تخفّضه، غير محسوبة. والنتيجة هي تيار العطل ثلاثي الطور المتماثل؛ أما أعطال الطور الواحد والأرضي، والقيمة القصوى غير المتماثلة، وفحوص الضرر الحراري فتحتاج حساباتها الخاصة.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. وللتصميم النهائي، تأكد من بيانات لوحة المحول ومعاوقات الكبل، واجعل الحماية تُفحص مقابل بيانات المصنّع ومتطلباتك المحلية.</p>'''))

ARTICLES['beam-deflection-simply-supported']=dict(tool='/beam-deflection',
en=dict(h1='Beam deflection: simply supported beam under a uniform load',
 title='Beam Deflection Explained: 5wL⁴/384EI, Span Ratio and Worked Examples | EngiGrid',
 desc='How to calculate mid-span deflection of a simply supported beam under a uniform load, check the span-to-deflection ratio, and find the moment of inertia a limit requires, with two worked examples.',
 card='Mid-span deflection, span ratio and required inertia for a simply supported beam, with two checked examples.',
 body='''<p>A beam can be strong enough and still feel wrong: floors bounce, doors bind, and finishes crack when a beam bends too much under everyday loads. That bending is deflection, and for a simply supported beam carrying a uniform load over its full span it has a closed-form formula. The check is usually written as a span-to-deflection ratio such as L/360: the span divided by the deflection. A bigger denominator means a stiffer beam.</p>
<h2>The formula</h2>
'''+F('Deflection δ = 5 × w × L⁴ ÷ (384 × E × I)\nSpan / deflection = span (mm) ÷ deflection (mm)\nMaximum moment M = w × L² ÷ 8')+'''
<p>Here w is the uniform load per metre, L is the span between supports, E is the elastic modulus of the material, and I is the second moment of area (moment of inertia) of the section about the bending axis. Units decide whether the answer is right: use w in N/m, L in m, E in Pa and I in m⁴, and δ comes out in metres. In the calculator you enter w in kN/m, E in GPa (200 for steel) and I in cm⁴ from a section table; it converts with 1 kN = 1000 N, 1 GPa = 10⁹ Pa and 1 cm⁴ = 10⁻⁸ m⁴ (divide cm⁴ by 100,000,000). The load you enter should be the load whose deflection you are checking, including the beam self-weight when it matters.</p>
<h2>Worked example</h2>
<p>A steel beam spans 6 m between simple supports and carries a uniform load of 10 kN/m. Take E = 200 GPa and a section with I = 8000 cm⁴.</p>
<ul><li>Convert: w = 10,000 N/m; E = 200 × 10⁹ Pa; I = 8000 ÷ 100,000,000 = 0.00008 m⁴</li><li>δ = 5 × 10,000 × 6⁴ ÷ (384 × 200 × 10⁹ × 0.00008) = 0.01055 m = 10.55 mm</li><li>Span / deflection = 6000 ÷ 10.55 = 569, written L/569</li><li>Maximum moment M = 10 × 6² ÷ 8 = 45 kN·m</li></ul>
<p>Now compare with a limit. If the project asks for L/360, the allowed deflection is 6000 ÷ 360 = 16.67 mm, so 10.55 mm passes. Rearranging the formula, the inertia that just meets L/360 here is about 5063 cm⁴, so the 8000 cm⁴ section has margin. Which limit applies depends on the code and on what the beam supports: floors are commonly screened around L/250 to L/360 and roofs around L/200 to L/250, with stricter limits where brittle finishes or sensitive equipment sit on the beam. Always use the limit your project specifies.</p>
<h2>Second check: a longer span needs a deeper section</h2>
<p>Stretch the same idea to an 8 m span carrying 15 kN/m, still with E = 200 GPa. With I = 8000 cm⁴ the deflection is 50.00 mm, only L/160, which fails even an L/250 screen (32.00 mm allowed). The inertia needed for L/360 (22.22 mm allowed) is 18,000 cm⁴. Choose a section with I = 20,000 cm⁴ instead:</p>
<ul><li>δ = 5 × 15,000 × 8⁴ ÷ (384 × 200 × 10⁹ × 0.0002) = 0.02000 m = 20.00 mm</li><li>Span / deflection = 8000 ÷ 20.00 = 400, written L/400</li><li>Maximum moment M = 15 × 8² ÷ 8 = 120 kN·m</li></ul>
<p>The lesson is in the L⁴ term: deflection grows with the fourth power of the span. The first beam at 6 m deflected 10.55 mm; the same load and section at 8 m would deflect 33.33 mm (L/240). Doubling a span multiplies deflection by sixteen, which is why span, not load, usually drives the section choice. Note also that passing deflection does not prove strength: the moment (120 kN·m here) still has to be checked against the section capacity, together with shear, lateral stability and the supports.</p>
<h2>How to use the result</h2>
<p>Enter the span, the uniform load for the serviceability check, the modulus, and the section inertia, then read the deflection, the ratio and the moment. If the ratio denominator is below your limit, the fix is a section with more inertia — depth helps far more than width, because inertia grows quickly with depth — or a shorter span, an added support, or a different structural layout. Re-run the calculator with the new inertia and confirm the ratio clears the limit with a sensible margin before you commit to a section.</p>
<h2>Common mistakes</h2>
<ul><li>Converting cm⁴ to m⁴ with the area factor. Lengths convert by 100, so fourth-power units convert by 100⁴ = 100,000,000; dividing by 10,000 instead inflates I and hides almost all the deflection.</li><li>Mixing kN/m with metres and pascals without converting. The formula needs one consistent set: N, m and Pa, or a set you have converted carefully.</li><li>Using the total member length instead of the span between supports, or measuring L to the wrong support points.</li><li>Applying this formula to a cantilever, a point load, a partial uniform load or a continuous beam. Each has its own deflection formula and a different maximum location.</li><li>Forgetting the beam self-weight in w when the check is meant to cover total load, or checking deflection with factored (ultimate) loads when the limit is a serviceability limit.</li><li>Reading the ratio backwards. L/569 is stiffer than L/240; the deflection is the span divided by the denominator.</li><li>Taking I from the wrong axis in a section table, or using the strong-axis value for a beam loaded about its weak axis.</li></ul>
<h2>What this calculation does not include</h2>
<p>The formula assumes a prismatic, linear-elastic beam on simple supports with the uniform load over the full span, and it counts bending deflection only. Shear deflection, support settlement, connection slip and vibration are not included. For concrete, cracking reduces the effective inertia and creep increases long-term deflection, so a gross-section I with a short-term E is not a concrete serviceability design. Timber and other materials need their own modulus and time effects. Camber, construction tolerances and the deflection that occurs before finishes are installed also sit outside this single-number check.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. For a final design, confirm the loads, the span, the section properties and the deflection limit for your project, and have the member checked for strength and stability as well as stiffness.</p>'''),
ar=dict(h1='انحراف الجسر: جسر بسيط الإسناد تحت حمل منتظم',
 title='شرح انحراف الجسر: صيغة 5wL⁴/384EI ونسبة البحر مع مثالين محلولين | EngiGrid',
 desc='كيف تحسب انحراف وسط جسر بسيط الإسناد تحت حمل منتظم، وتتحقق من نسبة البحر إلى الانحراف، وتجد عزم القصور الذي يطلبه الحد، مع مثالين محلولين.',
 card='انحراف الوسط ونسبة البحر وعزم القصور المطلوب لجسر بسيط الإسناد، مع مثالين متحقق منهما.',
 body='''<p>قد يكون الجسر قوياً بما يكفي ومع ذلك يبدو غير مريح: الأرضيات تهتز، والأبواب تعلق، والتشطيبات تتشقق عندما ينحني الجسر أكثر من اللازم تحت الأحمال اليومية. هذا الانحناء هو الانحراف (الهبوط)، ولجسر بسيط الإسناد يحمل حملاً منتظماً على كامل بحره صيغة مغلقة. ويُكتب الفحص عادة كنسبة البحر إلى الانحراف مثل L/360: أي البحر مقسوماً على الانحراف، وكلما كبر المقام كان الجسر أصلب.</p>
<h2>الصيغة</h2>
'''+F('δ = 5 × w × L⁴ ÷ (384 × E × I)\nL/δ = span (mm) ÷ δ (mm)\nM = w × L² ÷ 8')+'''
<p>أي: الانحراف يساوي خمسة مضروبة في الحمل المنتظم في البحر مرفوعاً للقوة الرابعة، مقسوماً على 384 مضروبة في معامل المرونة في عزم القصور. هنا w الحمل المنتظم لكل متر، وL البحر بين المساند، وE معامل مرونة المادة، وI عزم القصور الثاني للمقطع حول محور الانحناء. الوحدات هي ما يقرر صحة النتيجة: استخدم w بالنيوتن/م، وL بالمتر، وE بالباسكال، وI بالمتر⁴، فيخرج الانحراف بالمتر. في الحاسبة تُدخل w بـkN/m، وE بـGPa (200 للفولاذ)، وI بالسم⁴ من جداول المقاطع، وهي تحوّل باعتبار 1 kN يساوي 1000 N، و1 GPa يساوي 10⁹ Pa، و1 سم⁴ يساوي 10⁻⁸ م⁴ (اقسم السم⁴ على 100,000,000). والحمل الذي تُدخله يجب أن يكون الحمل الذي تفحص انحرافه، شاملاً الوزن الذاتي للجسر عندما يؤثر.</p>
<h2>مثال محلول</h2>
<p>جسر فولاذي بحره 6 م بين مسندين بسيطين، يحمل حملاً منتظماً 10 kN/m. خذ E = 200 GPa ومقطعاً عزم قصوره I = 8000 سم⁴.</p>
<ul><li>التحويل: w = 10,000 N/m؛ وE = 200 × 10⁹ Pa؛ وI = 8000 ÷ 100,000,000 = 0.00008 م⁴</li><li>δ = 5 × 10,000 × 6⁴ ÷ (384 × 200 × 10⁹ × 0.00008) = 0.01055 م = 10.55 مم</li><li>البحر ÷ الانحراف = 6000 ÷ 10.55 = 569، وتُكتب L/569</li><li>العزم الأقصى M = 10 × 6² ÷ 8 = 45 kN·m</li></ul>
<p>الآن قارن مع حد. إذا طلب المشروع L/360 فالانحراف المسموح = 6000 ÷ 360 = 16.67 مم، فيجتاز 10.55 مم الفحص. وبإعادة ترتيب الصيغة، عزم القصور الذي يحقق L/360 بالضبط هنا نحو 5063 سم⁴، فمقطع 8000 سم⁴ عنده هامش. أي حد ينطبق يعتمد على الكود وعلى ما يحمله الجسر: الأرضيات تُفحص عادة حول L/250 إلى L/360 والأسقف حول L/200 إلى L/250، مع حدود أشد حيث توجد تشطيبات قابلة للتشقق أو تجهيزات حساسة فوق الجسر. استخدم دائماً الحد الذي يحدده مشروعك.</p>
<h2>فحص ثانٍ: البحر الأطول يحتاج مقطعاً أعمق</h2>
<p>مدّ الفكرة نفسها إلى بحر 8 م بحمل 15 kN/m، مع E = 200 GPa نفسه. بعزم قصور 8000 سم⁴ يكون الانحراف 50.00 مم، أي L/160 فقط، فيفشل حتى أمام حد L/250 (المسموح 32.00 مم). وعزم القصور اللازم لـL/360 (المسموح 22.22 مم) هو 18,000 سم⁴. اختر بدلاً من ذلك مقطعاً عزم قصوره 20,000 سم⁴:</p>
<ul><li>δ = 5 × 15,000 × 8⁴ ÷ (384 × 200 × 10⁹ × 0.0002) = 0.02000 م = 20.00 مم</li><li>البحر ÷ الانحراف = 8000 ÷ 20.00 = 400، وتُكتب L/400</li><li>العزم الأقصى M = 15 × 8² ÷ 8 = 120 kN·m</li></ul>
<p>الدرس في حد L⁴: الانحراف ينمو مع القوة الرابعة للبحر. الجسر الأول عند 6 م انحرف 10.55 مم، ونفس الحمل والمقطع عند 8 م كانا سيعطيان 33.33 مم (L/240). مضاعفة البحر تضرب الانحراف في ستة عشر، ولهذا البحر لا الحمل هو ما يقود اختيار المقطع عادة. وانتبه أيضاً: اجتياز فحص الانحراف لا يثبت المقاومة، فالعزم (120 kN·m هنا) ما زال يجب فحصه مقابل قدرة المقطع، مع القص والاستقرار الجانبي والمساند.</p>
<h2>كيف تستخدم النتيجة</h2>
<p>أدخل البحر، والحمل المنتظم لفحص الخدمة، ومعامل المرونة، وعزم قصور المقطع، ثم اقرأ الانحراف والنسبة والعزم. إذا كان مقام النسبة أقل من حدك، فالحل مقطع بعزم قصور أكبر — العمق يفيد أكثر بكثير من العرض لأن عزم القصور ينمو بسرعة مع العمق — أو بحر أقصر، أو مسند إضافي، أو مخطط إنشائي مختلف. أعد تشغيل الحاسبة بعزم القصور الجديد وتأكد أن النسبة تجتاز الحد بهامش معقول قبل أن تعتمد مقطعاً.</p>
<h2>أخطاء شائعة</h2>
<ul><li>تحويل السم⁴ إلى م⁴ بعامل المساحة. الأطوال تتحول بـ100، فوحدات القوة الرابعة تتحول بـ100⁴ = 100,000,000؛ والقسمة على 10,000 بدلاً من ذلك تضخّم I وتخفي الانحراف كله تقريباً.</li><li>خلط kN/m مع الأمتار والباسكال دون تحويل. الصيغة تحتاج مجموعة وحدات واحدة متسقة: نيوتن ومتر وباسكال، أو مجموعة حوّلتها بعناية.</li><li>استخدام طول العنصر الكلي بدل البحر بين المساند، أو قياس L إلى نقاط مساند خاطئة.</li><li>تطبيق هذه الصيغة على كابولي أو حمل مركّز أو حمل منتظم جزئي أو جسر مستمر. لكل منها صيغة انحرافه وموقع أقصاه المختلف.</li><li>نسيان الوزن الذاتي للجسر في w عندما يكون الفحص للحمل الكلي، أو فحص الانحراف بأحمال حدّية مضروبة بعوامل بينما الحد حد خدمة.</li><li>قراءة النسبة بالعكس. L/569 أصلب من L/240؛ فالانحراف هو البحر مقسوماً على المقام.</li><li>أخذ I من المحور الخاطئ في جدول المقاطع، أو استخدام قيمة المحور القوي لجسر محمّل حول محوره الضعيف.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>تفترض الصيغة جسراً ثابت المقطع، خطي المرونة، على مساند بسيطة، بحمل منتظم على كامل البحر، وتحسب انحراف الانحناء فقط. انحراف القص، وهبوط المساند، وانزلاق الوصلات، والاهتزاز غير محسوبة. وفي الخرسانة يخفّض التشقق عزم القصور الفعّال ويزيد الزحف الانحراف طويل الأمد، فاستخدام I للمقطع الكلي مع E قصير الأمد ليس تصميم خدمة للخرسانة. والخشب وغيره من المواد تحتاج معاملها وتأثيرات الزمن الخاصة بها. والتقوّس المسبق (camber) وتفاوتات التنفيذ والانحراف الحاصل قبل تركيب التشطيبات خارج هذا الفحص ذي الرقم الواحد أيضاً.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. وللتصميم النهائي، تأكد من الأحمال والبحر وخصائص المقطع وحد الانحراف لمشروعك، واجعل العنصر يُفحص للمقاومة والاستقرار كما للصلابة.</p>'''))

ARTICLES['pv-yield-peak-sun-hours']=dict(tool='/pv-yield',
en=dict(h1='PV yield: peak sun hours, performance ratio and sizing from annual energy',
 title='PV Yield Explained: kWp × Peak Sun Hours × PR, with Worked Examples | EngiGrid',
 desc='How to estimate daily, monthly and annual PV energy from system size, peak sun hours and performance ratio, size a system from an annual kWh target, and avoid the daylight-hours mistake, with two worked examples.',
 card='Daily and annual PV energy from kWp, peak sun hours and performance ratio, with a sizing example.',
 body='''<p>A solar panel is rated in kilowatt-peak (kWp): the power it makes under standard test conditions of 1,000 W/m² of sunlight. Your roof almost never sits at exactly that level, so the rating alone does not tell you the energy you will harvest. The bridge between the nameplate and the electricity bill is the peak sun hour: one peak sun hour is the energy of one hour at 1,000 W/m², which is 1 kWh/m² of irradiation. A day with 5 peak sun hours delivers the same total sunlight energy as five hours of full standard sun, however the real sunshine was spread across the day. Multiply by the performance ratio — the share of that ideal energy that survives heat, dust, wiring and inverter losses — and you have a realistic daily yield.</p>
<h2>The formula</h2>
'''+F('Daily energy (kWh) = kWp × peak sun hours × PR ÷ 100\nMonthly energy = daily × 30\nAnnual energy = daily × 365\nSpecific yield (kWh/kWp per year) = annual energy ÷ kWp')+'''
<p>Here kWp is the total rated size of the array, peak sun hours is the average daily irradiation at the site in kWh/m² per day on the panel plane, and PR is the performance ratio in percent. A clean, well-ventilated system typically runs a PR of about 75–85%; heavy dust in a dry climate, hot poorly ventilated panels or long cable runs can pull it under 70%. The calculator takes the monthly figure as daily × 30 and the annual as daily × 365, so treat the monthly number as a typical 30-day month, not a calendar month. Get peak sun hours from long-term site data for your tilt and direction — free satellite-based tools such as PVGIS (European Commission) give monthly values for any location — rather than from the number of daylight hours, which overstates the usable sun badly in winter.</p>
<h2>Worked example</h2>
<p>A rooftop system is rated 5 kWp. The site averages 5 peak sun hours a day over the year, and you allow a performance ratio of 80%.</p>
<ul><li>Daily energy = 5 × 5 × 80 ÷ 100 = 20.0 kWh per day</li><li>Monthly energy = 20.0 × 30 = 600 kWh per typical month</li><li>Annual energy = 20.0 × 365 = 7,300 kWh per year</li><li>Specific yield = 7,300 ÷ 5 = 1,460 kWh per kWp per year</li></ul>
<p>The specific yield is the number to compare between sites and quotes: it removes the system size and leaves what each installed kilowatt-peak actually earns at that location. The same system also has a capacity factor of 7,300 ÷ (5 × 8,760) ≈ 16.7%, meaning it produces as if it ran at full nameplate power for about a sixth of all hours in the year — normal for solar, and a reminder that kWp is a peak, not an average.</p>
<h2>Second check: sizing from an annual target</h2>
<p>Run the formula backwards to size a system. Suppose a house uses 6,000 kWh a year, the site averages 4.5 peak sun hours a day, and you allow a PR of 75%.</p>
<ul><li>Daily target = 6,000 ÷ 365 = 16.44 kWh per day</li><li>Required size = 16.44 ÷ (4.5 × 0.75) = 4.87 kWp</li><li>Round up to a 5 kWp array: 5 × 4.5 × 75 ÷ 100 = 16.88 kWh per day, about 6,159 kWh a year</li></ul>
<p>Now stress-test the average. The same 5 kWp array in a winter month at 3.5 peak sun hours and a 75% PR gives 5 × 3.5 × 75 ÷ 100 = 13.13 kWh a day, while a summer month at 6.5 peak sun hours and a 78% PR gives 25.35 kWh a day — nearly double. The annual average hides that swing: a grid-connected system can lean on the network in winter, but a battery system must be sized on the worst month, not the yearly mean. Performance ratio matters just as much: dropping the first example from 80% to 70% PR cuts the annual yield from 7,300 to 6,388 kWh, a loss of about 913 kWh a year — the price of dust, heat and losses that a higher PR assumption pretends away.</p>
<h2>How to use the result</h2>
<p>Enter the array size, the peak sun hours for the period you care about, and an honest performance ratio, then read the daily, monthly and annual energy. For an annual estimate use the annual-average peak sun hours; for battery or off-grid sizing re-run it with the worst month's sun hours and compare. If a quote promises much more than your run, ask which peak sun hours and which PR it assumed — those two inputs explain almost every optimistic estimate.</p>
<h2>Common mistakes</h2>
<ul><li>Using daylight hours instead of peak sun hours. Twelve hours of winter daylight might contain only 3 kWh/m² of energy; peak sun hours measure energy, not time.</li><li>Forgetting the performance ratio, or entering 100%. That assumes no heat, dust, cable or inverter loss at all and inflates the yield by roughly a quarter against an 80% PR.</li><li>Mixing up kW and kWh. kWp sizes the array; kWh is the energy it delivers over time. The formula converts one to the other through sun hours.</li><li>Using horizontal irradiation for a tilted array, or a value for a different tilt and direction. Peak sun hours belong to the panel plane; tilt and azimuth change them.</li><li>Sizing batteries or a winter load on the annual average. Use the worst month for anything that must work in winter.</li><li>Treating monthly = daily × 30 as an exact calendar month. It is a typical-month estimate; real months vary with length and weather.</li><li>Comparing quotes on kWp alone. Compare specific yield (kWh/kWp per year) and the PR behind it.</li></ul>
<h2>What this calculation does not include</h2>
<p>This is a long-term average energy estimate, not a production guarantee. It does not model shading from buildings or trees, the hour-by-hour match between generation and your load, inverter clipping when the array is oversized against the inverter, panel degradation over the years, snow cover, or downtime. Temperature effects are folded into the single PR figure rather than calculated from cell temperature, and the sun-hours input is only as good as the data behind it. For a final design, confirm the site irradiation for your exact tilt, direction and shading, and have the electrical design checked for your installation.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. Use the worst-month run before committing to a battery size, and keep the PR honest — it is where optimistic estimates hide.</p>'''),
ar=dict(h1='إنتاجية الخلايا الشمسية: ساعات الشمس الفعلية ومعامل الأداء والتحجيم من الطاقة السنوية',
 title='شرح إنتاجية الخلايا الشمسية: kWp × ساعات الشمس × معامل الأداء، مع مثالين محلولين | EngiGrid',
 desc='كيف تقدّر الطاقة الشمسية اليومية والشهرية والسنوية من حجم النظام وساعات الشمس الفعلية ومعامل الأداء، وتحجّم نظاماً من هدف سنوي بالكيلوواط ساعي، وتتجنب خطأ ساعات النهار، مع مثالين محلولين.',
 card='الطاقة الشمسية اليومية والسنوية من kWp وساعات الشمس ومعامل الأداء، مع مثال تحجيم.',
 body='''<p>تُقاس قدرة اللوح الشمسي بالكيلوواط ذروة (kWp): القدرة التي ينتجها عند شروط الاختبار القياسية، أي إشعاع 1,000 واط/م². سطحك نادراً ما يبقى عند هذا المستوى بالضبط، فالقدرة الاسمية وحدها لا تخبرك بالطاقة التي ستحصدها. الجسر بين الاسم وفاتورة الكهرباء هو ساعة الشمس الفعلية: ساعة شمس فعلية واحدة هي طاقة ساعة كاملة عند 1,000 واط/م²، أي 1 كيلوواط ساعي/م² من الإشعاع. اليوم الذي فيه 5 ساعات شمس فعلية يعطي طاقة شمسية كلية تساوي خمس ساعات من الشمس القياسية الكاملة، مهما توزعت الشمس الحقيقية على النهار. اضرب بمعامل الأداء — حصة هذه الطاقة المثالية التي تنجو من الحرارة والغبار وخسائر الكابلات والعاكس — فتحصل على إنتاج يومي واقعي.</p>
<h2>الصيغة</h2>
'''+F('Energy (kWh/day) = kWp × PSH × PR ÷ 100\nMonthly = daily × 30\nAnnual = daily × 365\nSpecific yield = annual ÷ kWp')+'''
<p>أي: الطاقة اليومية تساوي حجم النظام مضروباً في ساعات الشمس الفعلية في معامل الأداء مقسوماً على 100. هنا kWp الحجم الاسمي الكلي للمصفوفة، وساعات الشمس الفعلية متوسط الإشعاع اليومي في الموقع بالكيلوواط ساعي/م² على سطح الألواح، وPR معامل الأداء بالنسبة المئوية. النظام النظيف جيد التهوية يعمل عادة بمعامل أداء 75–85% تقريباً، والغبار الكثيف في مناخ جاف أو الألواح الساخنة سيئة التهوية أو الكابلات الطويلة قد تنزّله تحت 70%. الحاسبة تأخذ الشهري مساوياً اليومي × 30 والسنوي مساوياً اليومي × 365، فاعتبر الرقم الشهري شهراً نموذجياً من 30 يوماً لا شهراً تقويمياً بعينه. خذ ساعات الشمس من بيانات موقع طويلة الأمد لميلك واتجاهك — أدوات مجانية بالأقمار الصناعية مثل PVGIS (المفوضية الأوروبية) تعطي قيماً شهرية لأي موقع — لا من عدد ساعات النهار، التي تبالغ في الشمس القابلة للاستخدام خصوصاً في الشتاء.</p>
<h2>مثال محلول</h2>
<p>نظام سطحي قدرته 5 kWp. الموقع يأخذ بالمتوسط 5 ساعات شمس فعلية يومياً على مدار السنة، ونسمح بمعامل أداء 80%.</p>
<ul><li>الطاقة اليومية = 5 × 5 × 80 ÷ 100 = 20.0 كيلوواط ساعي يومياً</li><li>الطاقة الشهرية = 20.0 × 30 = 600 كيلوواط ساعي بالشهر النموذجي</li><li>الطاقة السنوية = 20.0 × 365 = 7,300 كيلوواط ساعي سنوياً</li><li>الإنتاجية النوعية = 7,300 ÷ 5 = 1,460 كيلوواط ساعي لكل kWp سنوياً</li></ul>
<p>الإنتاجية النوعية هي الرقم الذي تقارن به بين المواقع والعروض: تلغي حجم النظام وتبقي ما يكسبه كل كيلوواط ذروة مركّب فعلاً في ذلك الموقع. والنظام نفسه معامل سعته 7,300 ÷ (5 × 8,760) ≈ 16.7%، أي أنه ينتج كأنه يعمل بكامل قدرته الاسمية نحو سدس ساعات السنة كلها — وهذا طبيعي للشمس، وتذكير بأن kWp ذروة لا متوسط.</p>
<h2>فحص ثانٍ: التحجيم من هدف سنوي</h2>
<p>شغّل الصيغة بالعكس لتحجيم نظام. افترض منزلاً يستهلك 6,000 كيلوواط ساعي سنوياً، وموقعاً يأخذ 4.5 ساعة شمس فعلية يومياً بالمتوسط، ومعامل أداء 75%.</p>
<ul><li>الهدف اليومي = 6,000 ÷ 365 = 16.44 كيلوواط ساعي يومياً</li><li>الحجم اللازم = 16.44 ÷ (4.5 × 0.75) = 4.87 kWp</li><li>قرّب للأعلى إلى مصفوفة 5 kWp: ‏5 × 4.5 × 75 ÷ 100 = 16.88 كيلوواط ساعي يومياً، أي نحو 6,159 كيلوواط ساعي سنوياً</li></ul>
<p>الآن اختبر المتوسط. المصفوفة نفسها 5 kWp في شهر شتوي عند 3.5 ساعة شمس ومعامل 75% تعطي 5 × 3.5 × 75 ÷ 100 = 13.13 كيلوواط ساعي يومياً، بينما شهر صيفي عند 6.5 ساعة ومعامل 78% يعطي 25.35 كيلوواط ساعي يومياً — الضعف تقريباً. المتوسط السنوي يخفي هذا التأرجح: النظام المرتبط بالشبكة يستند إليها شتاءً، أما نظام البطاريات فيجب تحجيمه على أسوأ شهر لا على المتوسط السنوي. ومعامل الأداء مهم بنفس القدر: خفض المثال الأول من 80% إلى 70% ينزّل الإنتاج السنوي من 7,300 إلى 6,388 كيلوواط ساعي، خسارة نحو 913 كيلوواط ساعي سنوياً — ثمن الغبار والحرارة والخسائر التي يتظاهر افتراض معامل أعلى بأنها غير موجودة.</p>
<h2>كيف تستخدم النتيجة</h2>
<p>أدخل حجم المصفوفة، وساعات الشمس الفعلية للفترة التي تهمك، ومعامل أداء صادقاً، ثم اقرأ الطاقة اليومية والشهرية والسنوية. للتقدير السنوي استخدم متوسط ساعات الشمس السنوي، ولتحجيم البطاريات أو الأنظمة المنفصلة أعد التشغيل بساعات شمس أسوأ شهر وقارن. إذا وعد عرضٌ ما بأكثر بكثير من حسابك، اسأل عن ساعات الشمس ومعامل الأداء اللذين افترضهما — هذان المدخلان يفسران تقريباً كل تقدير متفائل.</p>
<h2>أخطاء شائعة</h2>
<ul><li>استخدام ساعات النهار بدل ساعات الشمس الفعلية. اثنتا عشرة ساعة نهار شتوي قد تحتوي 3 كيلوواط ساعي/م² فقط؛ ساعات الشمس الفعلية تقيس الطاقة لا الزمن.</li><li>نسيان معامل الأداء، أو إدخاله 100%. هذا يفترض غياب أي خسارة حرارة أو غبار أو كابلات أو عاكس، ويضخّم الإنتاج بنحو الربع مقابل معامل 80%.</li><li>الخلط بين kW وkWh. الـkWp يحجّم المصفوفة، والـkWh الطاقة التي تسلّمها مع الزمن، والصيغة تحوّل أحدهما إلى الآخر عبر ساعات الشمس.</li><li>استخدام الإشعاع الأفقي لمصفوفة مائلة، أو قيمة لميل واتجاه مختلفين. ساعات الشمس تخص سطح اللوح؛ الميل والاتجاه يغيّرانها.</li><li>تحجيم البطاريات أو حمل شتوي على المتوسط السنوي. استخدم أسوأ شهر لكل ما يجب أن يعمل في الشتاء.</li><li>اعتبار الشهري = اليومي × 30 شهراً تقويمياً دقيقاً. إنه تقدير لشهر نموذجي؛ الأشهر الحقيقية تختلف بالطول والطقس.</li><li>مقارنة العروض بالـkWp وحده. قارن الإنتاجية النوعية (kWh/kWp سنوياً) ومعامل الأداء خلفها.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>هذا تقدير متوسط طويل الأمد للطاقة، لا ضمان إنتاج. لا يحسب تظليل المباني أو الأشجار، ولا التوافق ساعة بساعة بين التوليد وحملك، ولا قصّ العاكس عند تحجيم المصفوفة أكبر منه، ولا تدهور الألواح مع السنين، ولا غطاء الثلج أو التوقفات. آثار الحرارة مطوية داخل رقم معامل الأداء الواحد لا محسوبة من حرارة الخلية، ومدخل ساعات الشمس جودته بجودة البيانات خلفه. وللتصميم النهائي، تأكد من إشعاع الموقع لميلك واتجاهك وتظليلك بالضبط، واجعل التصميم الكهربائي يُفحص لتركيبك.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. استخدم حساب أسوأ شهر قبل اعتماد حجم بطارية، واجعل معامل الأداء صادقاً — هناك تختبئ التقديرات المتفائلة.</p>'''))

ARTICLES['chilled-water-flow']=dict(tool='/chilled-water',
en=dict(h1='Chilled water flow: from cooling capacity and temperature difference',
 title='Chilled Water Flow Explained: kW ÷ (4.19 × ΔT), with Worked Examples | EngiGrid',
 desc='How to calculate chilled water flow in L/s and m³/h from cooling capacity and the supply-to-return temperature difference, why a low ΔT halves the delivered cooling, and the mistakes to avoid, with two worked examples.',
 card='Water flow in L/s and m³/h from cooling capacity and ΔT, with the low-ΔT check.',
 body='''<p>A cooling coil does not care how much water you push through it; it cares how much heat the water carries away. That heat is the product of three things: the mass of water per second, its specific heat, and how much warmer it leaves than it arrived. Chilled water typically enters a coil at about 7 °C and leaves at about 13 °C, a temperature difference (ΔT) of 6 K. Because one litre of water has a mass of about one kilogram, the flow in litres per second and the mass flow in kilograms per second are numerically almost the same, which is what makes this calculation so short.</p>
<h2>The formula</h2>
'''+F('Flow (L/s) = capacity (kW) ÷ (4.19 × ΔT in K)\nFlow (m³/h) = flow (L/s) × 3.6\nCapacity (kW) = 4.19 × flow (L/s) × ΔT')+'''
<p>The 4.19 is the specific heat of water in kJ/kg·K, with the density of water (about 1 kg per litre) folded in, so the result comes out directly in L/s. Capacity is the cooling duty in kilowatts; if your load is in tons of refrigeration, convert first (1 TR ≈ 3.517 kW). ΔT is the return temperature minus the supply temperature at full load. Design values for chilled water are usually 5 to 7 K: a larger ΔT means less flow, smaller pipes and less pump energy, but the coil must be bigger or deeper to achieve it, and the chiller evaporator must be selected for it. The formula is a steady-state energy balance at the design point — it gives the flow the coil needs when it is actually delivering the stated capacity at the stated ΔT.</p>
<h2>Worked example</h2>
<p>A coil must deliver 100 kW of cooling. The design water temperatures are 7 °C supply and 13 °C return, so ΔT = 6 K.</p>
<ul><li>Flow = 100 ÷ (4.19 × 6) = 100 ÷ 25.14 = 3.98 L/s</li><li>In cubic metres per hour: 3.98 × 3.6 = 14.32 m³/h</li><li>Per kilowatt of cooling: 3.98 ÷ 100 ≈ 0.0398 L/s per kW at a 6 K ΔT</li></ul>
<p>The same coil at 100 kW is about 28.4 tons of refrigeration (100 ÷ 3.517). The per-kilowatt figure is a useful sanity check on site: at a 6 K design ΔT, every 10 kW of coil duty needs roughly 0.4 L/s, so a 10 kW coil at a 5 K ΔT needs 10 ÷ (4.19 × 5) = 0.48 L/s, or 1.72 m³/h. If a flow meter on a coil reads far from this proportion, either the load or the ΔT is not what the design assumed.</p>
<h2>Second check: what ΔT does to the flow</h2>
<p>Hold the capacity at 100 kW and move only the temperature difference:</p>
<ul><li>At ΔT = 5 K: 100 ÷ (4.19 × 5) = 4.77 L/s (17.18 m³/h)</li><li>At ΔT = 6 K: 3.98 L/s (14.32 m³/h)</li><li>At ΔT = 7 K: 100 ÷ (4.19 × 7) = 3.41 L/s (12.27 m³/h)</li></ul>
<p>Dropping the design ΔT from 6 K to 5 K raises the required flow by 20% (6 ÷ 5), and that extra flow must be carried by the pipes, the control valve and the pump at every hour of operation. The reverse calculation is just as useful for commissioning: if a coil is measured at 2.5 L/s with a 5.5 K difference, it is delivering 4.19 × 2.5 × 5.5 = 57.6 kW, whatever the nameplate says. And the classic fault — low ΔT syndrome — is visible in the same arithmetic: run the design flow of 3.98 L/s through a coil that only achieves a 3 K difference (say 7 °C in, 10 °C out, because the valve is overflowing or the coil is fouled or undersized) and it delivers 4.19 × 3.98 × 3 ≈ 50.0 kW, half its design duty, while the pump still moves the full flow. The chiller then has to stage on more capacity to hold the supply temperature, and the building pays for flow it cannot use. A coil that cannot reach its design ΔT at full load is a commissioning finding, not a reason to simply open the valve further.</p>
<h2>How to use the result</h2>
<p>Enter the coil or chiller capacity and the design temperature difference, then read the flow in L/s and m³/h. Use the result to size the branch pipe and control valve, to set the balancing valve, and to check a measured flow against the duty it should be delivering with the reverse formula. For a whole chiller, run it on the total evaporator duty; for a coil schedule, run it per coil and add the flows — the ΔT must be the same design value throughout, or the branch flows will not add up to the pump flow.</p>
<h2>Common mistakes</h2>
<ul><li>Using the air-side temperature difference instead of the water-side ΔT. The formula needs return minus supply on the water, typically 5–7 K, not the 10 K or more across the air.</li><li>Forgetting that ΔT is a difference, so 7 °C to 13 °C is 6 K, not 13 or 7. Entering a single temperature instead of the difference gives a flow several times too small.</li><li>Mixing units: capacity in tons without converting to kW, or flow read as m³/h when the pipe was sized in L/s. The × 3.6 conversion is where most factor errors hide.</li><li>Applying the water constant 4.19 to a glycol mix. Glycol lowers the volumetric heat capacity, so a glycol system needs more flow for the same duty and ΔT; this calculator is for water.</li><li>Treating the design flow as the part-load flow. At part load the control valve closes and the flow falls; the formula gives the full-load design point, and low ΔT at part load is a control and coil-selection issue, not fixed by raising the design flow.</li><li>Sizing on an optimistic ΔT the coil cannot reach. If the selected coil only achieves 4 K at full load, the honest design flow is the 4 K figure — otherwise the coil will overflow, ΔT will collapse, and delivered capacity will fall short as shown above.</li></ul>
<h2>What this calculation does not include</h2>
<p>This is the water-side energy balance only. It does not select the coil (rows, fins, face velocity, dehumidification), check the air-side duty or latent load, size the pump head or pipe pressure drop, or account for glycol properties, water density variation with temperature, fouling, or the control valve authority and pump curve at part load. The constant 4.19 assumes water near typical chilled-water temperatures; for precise work at other temperatures or with glycol, use the fluid properties for your actual mixture. Confirm the final coil selection and water temperatures with the equipment data for your project.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. If a measured coil will not reach its design ΔT, find out why before raising the flow — the arithmetic above shows what that shortcut costs.</p>'''),
ar=dict(h1='تدفق الماء المبرّد: من قدرة التبريد وفرق الحرارة',
 title='شرح تدفق الماء المبرّد: kW ÷ (4.19 × ΔT)، مع مثالين محلولين | EngiGrid',
 desc='كيف تحسب تدفق الماء المبرّد باللتر/ث والم³/سا من قدرة التبريد وفرق الحرارة بين الذهاب والعودة، ولماذا فرق الحرارة المنخفض ينصّف التبريد المسلَّم، والأخطاء التي يجب تجنبها، مع مثالين محلولين.',
 card='تدفق الماء باللتر/ث والم³/سا من قدرة التبريد وفرق الحرارة، مع فحص فرق الحرارة المنخفض.',
 body='''<p>ملف التبريد لا يهمّه كم ماءً تدفع عبره، بل كم حرارة يحملها الماء بعيداً. هذه الحرارة حاصل ضرب ثلاثة أشياء: كتلة الماء في الثانية، وحرارته النوعية، وكم درجة يخرج أدفأ مما دخل. الماء المبرّد يدخل الملف عادة عند نحو 7 درجات مئوية ويخرج عند نحو 13، أي فرق حرارة (ΔT) قدره 6 كلفن. ولأن لتر الماء كتلته نحو كيلوغرام واحد، فالتدفق باللتر/ث والتدفق الكتلي بالكيلوغرام/ث متساويان عددياً تقريباً، وهذا ما يجعل هذا الحساب قصيراً.</p>
<h2>الصيغة</h2>
'''+F('Flow (L/s) = kW ÷ (4.19 × ΔT)\nFlow (m³/h) = flow (L/s) × 3.6\nCapacity (kW) = 4.19 × flow (L/s) × ΔT')+'''
<p>أي: التدفق باللتر/ث يساوي القدرة بالكيلوواط مقسومة على (4.19 × فرق الحرارة). الرقم 4.19 هو الحرارة النوعية للماء بوحدة kJ/kg·K، وكثافة الماء (نحو 1 كغ لكل لتر) مطوية داخله، فتخرج النتيجة مباشرة باللتر/ث. القدرة هي حمل التبريد بالكيلوواط، وإن كان حملك بالطن التبريدي حوّله أولاً (1 طن تبريد ≈ 3.517 كيلوواط). وΔT هو حرارة العودة ناقص حرارة الذهاب عند الحمل الكامل. قيم التصميم للماء المبرّد عادة 5 إلى 7 كلفن: فرق أكبر يعني تدفقاً أقل وأنابيب أصغر وطاقة ضخ أقل، لكن الملف يجب أن يكون أكبر أو أعمق ليحققه، ومبخر المبرّد يجب أن يُختار على أساسه. الصيغة موازنة طاقة عند نقطة التصميم، وتعطي التدفق الذي يحتاجه الملف حين يسلّم فعلاً القدرة المذكورة عند الفرق المذكور.</p>
<h2>مثال محلول</h2>
<p>ملف يجب أن يسلّم 100 كيلوواط تبريد. حرارتا الماء التصميميتان 7 درجات ذهاباً و13 عودة، ففرق الحرارة 6 كلفن.</p>
<ul><li>التدفق = 100 ÷ (4.19 × 6) = 100 ÷ 25.14 = 3.98 لتر/ث</li><li>بالمتر المكعب/ساعة: 3.98 × 3.6 = 14.32 م³/سا</li><li>لكل كيلوواط تبريد: 3.98 ÷ 100 ≈ 0.0398 لتر/ث لكل كيلوواط عند فرق 6 كلفن</li></ul>
<p>الملف نفسه بقدرة 100 كيلوواط يساوي نحو 28.4 طن تبريد (100 ÷ 3.517). ورقم التدفق لكل كيلوواط فحص سريع مفيد بالموقع: عند فرق تصميمي 6 كلفن، كل 10 كيلوواط من حمل الملف تحتاج نحو 0.4 لتر/ث، فملف 10 كيلوواط عند فرق 5 كلفن يحتاج 10 ÷ (4.19 × 5) = 0.48 لتر/ث، أي 1.72 م³/سا. إذا قرأ مقياس تدفق على ملف رقماً بعيداً عن هذه النسبة، فإما الحمل أو فرق الحرارة ليس كما افترضه التصميم.</p>
<h2>فحص ثانٍ: ماذا يفعل فرق الحرارة بالتدفق</h2>
<p>ثبّت القدرة عند 100 كيلوواط وحرّك فرق الحرارة فقط:</p>
<ul><li>عند ΔT = 5 كلفن: 100 ÷ (4.19 × 5) = 4.77 لتر/ث (17.18 م³/سا)</li><li>عند ΔT = 6 كلفن: 3.98 لتر/ث (14.32 م³/سا)</li><li>عند ΔT = 7 كلفن: 100 ÷ (4.19 × 7) = 3.41 لتر/ث (12.27 م³/سا)</li></ul>
<p>خفض فرق الحرارة التصميمي من 6 إلى 5 كلفن يرفع التدفق اللازم بنسبة 20% (6 ÷ 5)، وهذا التدفق الزائد يجب أن تحمله الأنابيب وصمام التحكم والمضخة في كل ساعة تشغيل. والحساب العكسي مفيد بنفس القدر عند التشغيل التجريبي: ملف يُقاس تدفقه 2.5 لتر/ث بفرق 5.5 كلفن يسلّم 4.19 × 2.5 × 5.5 = 57.6 كيلوواط، مهما قال لوح الاسم. والعطل الكلاسيكي — متلازمة فرق الحرارة المنخفض — يظهر في نفس الحساب: مرّر التدفق التصميمي 3.98 لتر/ث عبر ملف لا يحقق إلا فرق 3 كلفن (مثلاً 7 درجات دخولاً و10 خروجاً، لأن الصمام يفيض أو الملف متسخ أو أصغر من اللازم) فيسلّم 4.19 × 3.98 × 3 ≈ 50.0 كيلوواط، نصف حمله التصميمي، بينما المضخة ما زالت تنقل التدفق الكامل. عندها يجب أن يشغّل المبرّد قدرة إضافية ليحافظ على حرارة الذهاب، ويدفع المبنى ثمن تدفق لا يستطيع استخدامه. الملف الذي لا يصل إلى فرق حرارته التصميمي عند الحمل الكامل ملاحظة تشغيل تجريبي، لا سبب لفتح الصمام أكثر.</p>
<h2>كيف تستخدم النتيجة</h2>
<p>أدخل قدرة الملف أو المبرّد وفرق الحرارة التصميمي، ثم اقرأ التدفق باللتر/ث والم³/سا. استخدم النتيجة لتحجيم أنبوب الفرع وصمام التحكم، وضبط صمام الموازنة، وفحص تدفق مقاس مقابل الحمل الذي يجب أن يسلّمه بالصيغة العكسية. للمبرّد كاملاً شغّلها على حمل المبخر الكلي، ولجدول الملفات شغّلها لكل ملف واجمع التدفقات — ويجب أن يكون فرق الحرارة التصميمي نفسه في كل مكان، وإلا لن تجتمع تدفقات الفروع إلى تدفق المضخة.</p>
<h2>أخطاء شائعة</h2>
<ul><li>استخدام فرق حرارة جهة الهواء بدل فرق جهة الماء. الصيغة تحتاج العودة ناقص الذهاب على الماء، عادة 5–7 كلفن، لا 10 كلفن أو أكثر عبر الهواء.</li><li>نسيان أن ΔT فرق، فمن 7 إلى 13 درجة هو 6 كلفن، لا 13 ولا 7. إدخال حرارة واحدة بدل الفرق يعطي تدفقاً أصغر بعدة مرات.</li><li>خلط الوحدات: قدرة بالطن دون تحويلها إلى كيلوواط، أو قراءة التدفق بالم³/سا بينما الأنبوب حُجّم باللتر/ث. تحويل × 3.6 هو حيث تختبئ أغلب أخطاء العوامل.</li><li>تطبيق ثابت الماء 4.19 على خليط غليكول. الغليكول يخفّض السعة الحرارية الحجمية، فنظام الغليكول يحتاج تدفقاً أكبر لنفس الحمل والفرق، وهذه الحاسبة للماء.</li><li>اعتبار التدفق التصميمي تدفق الحمل الجزئي. عند الحمل الجزئي يغلق صمام التحكم وينخفض التدفق، والصيغة تعطي نقطة الحمل الكامل التصميمية، وفرق الحرارة المنخفض عند الحمل الجزئي مسألة تحكم واختيار ملف لا يصلحها رفع التدفق التصميمي.</li><li>التحجيم على فرق حرارة متفائل لا يستطيع الملف بلوغه. إن كان الملف المختار لا يحقق إلا 4 كلفن عند الحمل الكامل، فالتدفق التصميمي الصادق هو رقم 4 كلفن، وإلا فاض الملف وانهار الفرق وقصُرت القدرة المسلَّمة كما ظهر أعلاه.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>هذه موازنة طاقة جهة الماء فقط. لا تختار الملف (الصفوف والزعانف وسرعة الوجه وإزالة الرطوبة)، ولا تفحص حمل جهة الهواء أو الحمل الكامن، ولا تحجّم رفع المضخة أو فقد ضغط الأنابيب، ولا تحسب خصائص الغليكول أو تغيّر كثافة الماء مع الحرارة أو الاتساخ أو سلطة صمام التحكم ومنحنى المضخة عند الحمل الجزئي. الثابت 4.19 يفترض ماءً قرب حرارات الماء المبرّد المعتادة، وللعمل الدقيق عند حرارات أخرى أو مع الغليكول استخدم خصائص السائل لخليطك الفعلي. تأكد من اختيار الملف النهائي وحرارات الماء من بيانات المعدات لمشروعك.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. إن لم يصل ملف مقاس إلى فرق حرارته التصميمي، اعرف السبب قبل رفع التدفق — الحساب أعلاه يبيّن كلفة هذا الاختصار.</p>'''))

ARTICLES['generator-sizing-kva']=dict(tool='/generator',
en=dict(h1='Generator sizing: from load in kW to the right size in kVA',
 title='Generator Sizing Explained: kW ÷ PF, Demand and Margin, with Worked Examples | EngiGrid',
 desc='How to size a generator in kVA from a load in kW: convert through power factor, apply demand and margin, then round up to a standard size, with two worked examples and the mistakes to avoid.',
 card='Generator size in kVA from load kW, power factor, demand and margin, with the loading check.',
 body='''<p>A generator is sold by its apparent power in kVA, but your loads consume real power in kW. The bridge between the two is the power factor: a set rated 100 kVA at a power factor of 0.8 delivers 80 kW of real power, not 100. Sizing therefore has four steps: take the connected load in kW, reduce it by the demand factor (not everything runs at once), convert the result to kVA through the power factor, and add a margin before rounding up to the next standard size. Skip any step and the set is either overloaded on the first hot day or oversized, under-loaded and burning fuel for nothing.</p>
<h2>The formula</h2>
'''+F('Demand load (kW) = connected load (kW) × demand %\nLoad (kVA) = demand load (kW) ÷ power factor\nRequired (kVA) = load (kVA) × (1 + margin %)\nChosen size = next standard kVA at or above required\nLoading % = load (kVA) ÷ chosen size × 100')+'''
<p>The demand factor is the share of the connected load that can realistically run at the same time: a workshop where only some machines run together might use 70–80%, while a fully coincident load uses 100%. The margin covers load growth, starting transients and estimation error; 20–25% is a common working allowance. Standard sizes in the calculator run 5, 7.5, 10, 12.5, 15, 20, 25, 30, 40, 50, 60, 75, 100, 125, 150, 200, 250, 300, 400, 500 kVA and up. The loading percentage tells you where the set will actually work: a diesel set is happiest roughly between 60% and 85% load, so a result near 100% leaves no room for a hotter day or one more load, and a result under about 40% means you are paying for capacity that mostly idles.</p>
<h2>Worked example</h2>
<p>A small facility has a connected load of 80 kW. The load power factor is 0.8, the demand factor is 80%, and we allow a 25% margin.</p>
<ul><li>Demand load = 80 × 0.80 = 64 kW</li><li>Load in kVA = 64 ÷ 0.8 = 80 kVA</li><li>Required = 80 × 1.25 = 100 kVA</li><li>Next standard size: 100 kVA, loaded at 80 ÷ 100 = 80%</li></ul>
<p>The 100 kVA set can deliver 100 × 0.8 = 80 kW of real power at that power factor, so the 64 kW demand load sits at 80% of both the kVA and the kW capability. This is the same example as our first video: an 80 kW load does not mean an 80 kVA generator. Buy the 80 kVA set by mistake and it delivers only 80 × 0.8 = 64 kW — exactly the demand load, at 100% loading, with nothing left for starting a motor, a hotter afternoon, or next year's extra load.</p>
<h2>Second check: what power factor does to the size</h2>
<p>Hold the facility at 80 kW connected and 80% demand, but let the power factor fall to 0.7 (more motors, no correction):</p>
<ul><li>Demand load = 64 kW, as before</li><li>Load in kVA = 64 ÷ 0.7 = 91.4 kVA</li><li>Required with 25% margin = 91.4 × 1.25 = 114.3 kVA → next standard size 125 kVA</li></ul>
<p>Nothing about the real load changed, yet the set grew from 100 to 125 kVA — a full size step bought purely to carry reactive current. That is why correcting power factor toward 0.85–0.9 is often cheaper than the bigger generator, the bigger cables and the extra fuel. A larger worked example: 120 kW connected at power factor 0.85, demand 70%, margin 20% gives a demand load of 84 kW, a load of 84 ÷ 0.85 = 98.8 kVA, a requirement of 118.6 kVA, and a chosen size of 125 kVA loaded at 79%. For a small load, 45 kW at 0.8 power factor, 90% demand and 25% margin needs 50.6 kVA rising to 63.3 kVA with margin, so a 75 kVA set at 67.5% loading.</p>
<h2>How to use the result</h2>
<p>Enter the connected load, its power factor, the demand factor and your margin, then read the required kVA, the chosen standard size, the loading percentage and the kW the set can deliver. If the loading comes out above about 90%, raise the margin or question the demand factor before accepting the size. If it comes out below about 40%, check whether the demand factor or margin is overstated. Run the calculation again with power factor improved to 0.9 to see whether correction pays for itself in a smaller set.</p>
<h2>Common mistakes</h2>
<ul><li>Sizing on kW as if it were kVA. At a power factor of 0.8, an 80 kVA set delivers 64 kW. The kVA figure on the nameplate is always the larger number.</li><li>Applying the demand factor twice, or not at all. Demand reduces connected load to realistic simultaneous load; applying it again inside the margin double-counts the diversity, and ignoring it sizes the set for a coincidence that never happens.</li><li>Forgetting motor starting. A motor can draw several times its running current while starting, so the largest motor started across the line may need a bigger set (or a soft starter or VFD) than the running-load arithmetic suggests. This calculator sizes for running load; check the largest motor start separately.</li><li>Ignoring derating. Output falls with altitude and high ambient temperature, and the nameplate rating may be a standby rating rather than a prime rating. Use the manufacturer's derating and rating data for your site conditions and duty.</li><li>Oversizing "to be safe" without checking loading. A set running chronically under about 30–40% load wastes fuel and, on diesel sets, can suffer wet stacking from incomplete combustion. The margin belongs in the calculation, not in an extra size step on top of it.</li><li>Using nameplate kW of every load as connected load without diversity or efficiency sense. Sum the loads that can actually coincide, at their realistic operating draw, not every label in the building added together.</li></ul>
<h2>What this calculation does not include</h2>
<p>This is running-load sizing from kW, power factor, demand and margin only. It does not check motor starting kVA or voltage dip, harmonic loads from drives and UPS systems, altitude and temperature derating, prime versus standby ratings, fuel consumption and autonomy, noise, emissions, or the changeover and protection arrangement. Standard sizes here are the common steps used by the calculator; manufacturers' ranges vary. Confirm the final selection against the largest motor start and the manufacturer's data for your site.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. If the chosen size lands within a few percent of a step boundary, say so in your report and show both options — the honest answer is the arithmetic, not the rounded catalogue number.</p>'''),
ar=dict(h1='تحجيم المولّد: من الحمل بالكيلوواط إلى الحجم الصحيح بالـkVA',
 title='شرح تحجيم المولّد: kW ÷ عامل القدرة، مع الطلب والهامش ومثالين محلولين | EngiGrid',
 desc='كيف تحجّم مولّداً بالـkVA من حمل بالكيلوواط: التحويل بعامل القدرة، ثم عامل الطلب والهامش، ثم التقريب لأقرب حجم قياسي أعلى، مع مثالين محلولين والأخطاء التي يجب تجنبها.',
 card='حجم المولّد بالـkVA من الحمل بالكيلوواط وعامل القدرة والطلب والهامش، مع فحص نسبة التحميل.',
 body='''<p>المولّد يُباع بقدرته الظاهرة بالـkVA، لكن أحمالك تستهلك قدرة حقيقية بالكيلوواط. الجسر بين الاثنين هو عامل القدرة: مولّد 100 kVA عند عامل قدرة 0.8 يسلّم 80 كيلوواط حقيقية، لا 100. فالتحجيم أربع خطوات: خذ الحمل الموصول بالكيلوواط، خفّضه بعامل الطلب (ليس كل شيء يعمل معاً)، حوّل النتيجة إلى kVA بعامل القدرة، ثم أضف هامشاً قبل التقريب لأقرب حجم قياسي أعلى. تخطَّ أي خطوة فيكون المولّد محمّلاً فوق طاقته في أول يوم حار، أو أكبر من اللازم يعمل بحمل خفيف ويحرق وقوداً بلا فائدة.</p>
<h2>الصيغة</h2>
'''+F('Demand load (kW) = connected load (kW) × demand %\nLoad (kVA) = demand load (kW) ÷ power factor\nRequired (kVA) = load (kVA) × (1 + margin %)\nChosen size = next standard kVA at or above required\nLoading % = load (kVA) ÷ chosen size × 100')+'''
<p>أي: حمل الطلب بالكيلوواط يساوي الحمل الموصول مضروباً بنسبة الطلب، والحمل بالـkVA يساوي حمل الطلب مقسوماً على عامل القدرة، والمطلوب يساوي الحمل بالـkVA مضروباً في (1 + نسبة الهامش)، ثم يُختار أول حجم قياسي يساوي المطلوب أو يزيد عنه. عامل الطلب هو نسبة الحمل الموصول التي يمكن واقعياً أن تعمل معاً: ورشة تعمل فيها بعض الآلات معاً قد تأخذ 70–80%، وحمل متزامن بالكامل يأخذ 100%. والهامش يغطي نمو الحمل وتيارات البدء وخطأ التقدير، و20–25% سماحية عمل شائعة. الأحجام القياسية في الحاسبة: 5 و7.5 و10 و12.5 و15 و20 و25 و30 و40 و50 و60 و75 و100 و125 و150 و200 و250 و300 و400 و500 kVA فأعلى. ونسبة التحميل تخبرك أين سيعمل المولّد فعلاً: مولّد الديزل أريح تقريباً بين 60% و85% حملاً، فنتيجة قرب 100% لا تترك مجالاً ليوم أحرّ أو حمل إضافي، ونتيجة تحت نحو 40% تعني أنك تدفع ثمن قدرة خاملة غالباً.</p>
<h2>مثال محلول</h2>
<p>منشأة صغيرة حملها الموصول 80 كيلوواط. عامل قدرة الحمل 0.8، وعامل الطلب 80%، ونسمح بهامش 25%.</p>
<ul><li>حمل الطلب = 80 × 0.80 = 64 كيلوواط</li><li>الحمل بالـkVA = 64 ÷ 0.8 = 80 kVA</li><li>المطلوب = 80 × 1.25 = 100 kVA</li><li>أقرب حجم قياسي: 100 kVA، محمّلاً بنسبة 80 ÷ 100 = 80%</li></ul>
<p>مولّد 100 kVA يستطيع تسليم 100 × 0.8 = 80 كيلوواط حقيقية عند عامل القدرة هذا، فحمل الطلب 64 كيلوواط يجلس عند 80% من قدرتي الـkVA والكيلوواط معاً. وهذا نفس مثال أول فيديو لنا: حمل 80 كيلوواط لا يعني مولّد 80 kVA. اشترِ مولّد 80 kVA بالخطأ فيسلّم فقط 80 × 0.8 = 64 كيلوواط — أي حمل الطلب تماماً، بتحميل 100%، ولا شيء متبقٍّ لبدء محرك أو لظهيرة أحرّ أو لحمل السنة القادمة.</p>
<h2>فحص ثانٍ: ماذا يفعل عامل القدرة بالحجم</h2>
<p>ثبّت المنشأة عند 80 كيلوواط موصولة وطلب 80%، لكن دع عامل القدرة ينخفض إلى 0.7 (محركات أكثر، بلا تصحيح):</p>
<ul><li>حمل الطلب = 64 كيلوواط كما قبل</li><li>الحمل بالـkVA = 64 ÷ 0.7 = 91.4 kVA</li><li>المطلوب بهامش 25% = 91.4 × 1.25 = 114.3 kVA ← أقرب حجم قياسي 125 kVA</li></ul>
<p>لم يتغير شيء في الحمل الحقيقي، ومع ذلك كبر المولّد من 100 إلى 125 kVA — درجة حجم كاملة اشتُريت فقط لحمل تيار ردّي. لهذا تصحيح عامل القدرة نحو 0.85–0.9 أرخص غالباً من المولّد الأكبر والكبلات الأكبر والوقود الزائد. مثال أكبر: 120 كيلوواط موصولة عند عامل قدرة 0.85 وطلب 70% وهامش 20% تعطي حمل طلب 84 كيلوواط، وحملاً قدره 84 ÷ 0.85 = 98.8 kVA، ومطلوباً 118.6 kVA، وحجماً مختاراً 125 kVA بتحميل 79%. ولحمل صغير: 45 كيلوواط عند عامل قدرة 0.8 وطلب 90% وهامش 25% تحتاج 50.6 kVA ترتفع بالهامش إلى 63.3 kVA، فمولّد 75 kVA بتحميل 67.5%.</p>
<h2>كيف تستخدم النتيجة</h2>
<p>أدخل الحمل الموصول وعامل قدرته وعامل الطلب وهامشك، ثم اقرأ الـkVA المطلوب والحجم القياسي المختار ونسبة التحميل والكيلوواط الذي يستطيع المولّد تسليمه. إن خرج التحميل فوق نحو 90% ارفع الهامش أو راجع عامل الطلب قبل قبول الحجم. وإن خرج تحت نحو 40% تحقق هل عامل الطلب أو الهامش مبالغ فيهما. شغّل الحساب مجدداً بعامل قدرة محسَّن إلى 0.9 لترى هل يدفع التصحيح ثمنه بمولّد أصغر.</p>
<h2>أخطاء شائعة</h2>
<ul><li>التحجيم على الكيلوواط كأنه kVA. عند عامل قدرة 0.8، مولّد 80 kVA يسلّم 64 كيلوواط. رقم الـkVA على لوح الاسم هو دائماً الرقم الأكبر.</li><li>تطبيق عامل الطلب مرتين أو عدم تطبيقه أصلاً. الطلب يخفّض الحمل الموصول إلى الحمل المتزامن الواقعي، وتطبيقه مجدداً داخل الهامش يحسب التنوع مرتين، وتجاهله يحجّم المولّد لتزامن لا يحدث أبداً.</li><li>نسيان بدء المحركات. المحرك قد يسحب أضعاف تيار تشغيله أثناء البدء، فأكبر محرك يُبدأ مباشرة قد يحتاج مولّداً أكبر (أو بادئاً ناعماً أو مغير سرعة) مما تقوله حسابات حمل التشغيل. هذه الحاسبة تحجّم لحمل التشغيل، فافحص بدء أكبر محرك على حدة.</li><li>تجاهل خفض القدرة (derating). الخرج ينخفض مع الارتفاع عن سطح البحر وحرارة الجو العالية، وقدرة لوح الاسم قد تكون قدرة احتياطية لا قدرة أساسية. استخدم بيانات الخفض والتقدير من المصنّع لظروف موقعك ونظام عملك.</li><li>التكبير «احتياطاً» دون فحص التحميل. مولّد يعمل مزمناً تحت نحو 30–40% حملاً يهدر الوقود، وقد يعاني في الديزل من تراكم وقود غير محترق (wet stacking). الهامش مكانه داخل الحساب، لا درجة حجم إضافية فوقه.</li><li>أخذ كيلوواط لوح الاسم لكل حمل كحمل موصول بلا تنوع أو منطق تشغيل. اجمع الأحمال التي يمكن أن تتزامن فعلاً بسحبها التشغيلي الواقعي، لا كل ملصق في المبنى مجمّعاً.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>هذا تحجيم لحمل التشغيل من الكيلوواط وعامل القدرة والطلب والهامش فقط. لا يفحص kVA بدء المحركات أو هبوط الجهد، ولا أحمال التوافقيات من مغيرات السرعة وأنظمة UPS، ولا خفض القدرة للارتفاع والحرارة، ولا التقدير الأساسي مقابل الاحتياطي، ولا استهلاك الوقود ومدة الاستقلالية، ولا الضجيج والانبعاثات، ولا ترتيب التبديل والحماية. الأحجام القياسية هنا الدرجات الشائعة في الحاسبة، ونطاقات المصنّعين تختلف. تأكد من الاختيار النهائي مقابل بدء أكبر محرك وبيانات المصنّع لموقعك.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. إن وقع الحجم المختار ضمن بضع نقاط مئوية من حدّ درجة، اذكر ذلك في تقريرك واعرض الخيارين — الجواب الصادق هو الحساب، لا رقم الكتالوج المقرَّب.</p>'''))

ARTICLES['tile-quantity-tiles-boxes']=dict(tool='/tile',
en=dict(h1='Tile quantity: tiles, boxes, adhesive and grout for a room',
 title='Tile Quantity Explained: Tiles per m², Waste, Boxes, Adhesive and Grout | EngiGrid',
 desc='How to calculate how many tiles and boxes a room needs from the tile module (tile plus grout joint), add a waste allowance, and estimate adhesive and grout, with two worked examples.',
 card='Tiles, boxes, adhesive and grout from room area, tile size and joint, with two checked examples.',
 body='''<p>Ordering tiles by dividing the room area by the tile area gets you close, but it misses three things that decide the real order: the grout joint, the waste from cuts and breakage, and the box rounding. Tiles are not laid edge to edge; each tile plus one joint occupies a module slightly larger than the tile itself, so the count per square metre is a little lower than the naive division. Then the layout forces cuts at the walls, some tiles break, and a few spares should stay in the cupboard for future repairs — that is the waste allowance. Finally tiles are sold by the box, so the order rounds up again. This guide works through each step with the same numbers the calculator uses.</p>
<h2>The formula</h2>
'''+F('Module area (m²) = (tile length + joint) × (tile width + joint), all in metres\nTiles per m² = 1 ÷ module area\nNet tiles = floor area × tiles per m²\nTiles to order = round up( net tiles × (1 + waste ÷ 100) )\nBoxes = round up( tiles to order ÷ tiles per box )')+'''
<p>Tile sizes are entered in centimetres and the joint in millimetres, so a 60 × 60 cm tile with a 3 mm joint has a module of 0.603 × 0.603 m. The adhesive estimate uses a coverage of 4 kg per m², with 25 kg bags rounded up. The grout estimate comes from the joint volume: the joint fraction of the module (one minus tile area over module area) times the floor area times the tile thickness, at a grout density of 1,600 kg/m³. That is why the calculator asks for tile thickness: a thicker tile makes a deeper joint and uses more grout, while the tile count does not change. Waste is a judgement call: about 10% is a common allowance for a straight lay in a rectangular room, and 15% or more for diagonal layouts, patterned work, small rooms with many cuts, or tiles that are hard to match later.</p>
<h2>Worked example</h2>
<p>A room is 5 m × 4 m. The tiles are 60 × 60 cm, 10 mm thick, laid with a 3 mm joint, a 10% waste allowance, and 4 tiles per box.</p>
<ul><li>Floor area = 5 × 4 = 20 m²</li><li>Module = 0.603 × 0.603 = 0.363609 m², so tiles per m² = 1 ÷ 0.363609 = 2.7502</li><li>Net tiles = 20 × 2.7502 = 55.004</li><li>With waste: 55.004 × 1.10 = 60.505, rounded up to 61 tiles</li><li>Boxes = 61 ÷ 4 = 15.25, rounded up to 16 boxes (64 tiles delivered)</li><li>Adhesive = 20 × 4 = 80 kg, so 4 bags of 25 kg</li><li>Grout: joint fraction = 1 − 0.36 ÷ 0.363609 ≈ 0.00992; 20 × 0.00992 × 0.010 × 1,600 ≈ 3.18 kg</li></ul>
<p>Note what the joint did: ignoring it, the naive count would be 20 ÷ 0.36 = 55.56 tiles net, slightly higher than the 55.004 with the joint. The joint saves about half a tile here, but on small tiles it matters much more, as the second example shows. Also note the double rounding: waste took the order from 55.004 to 61 tiles, and the box size took it to 64 delivered. Those three spare tiles are not waste — keep them, with the batch number, for repairs.</p>
<h2>Second check: small tiles in a bathroom</h2>
<p>A bathroom floor is 3 m × 2 m, tiled with 30 × 30 cm tiles, 8 mm thick, a 3 mm joint, 15% waste for the many cuts around fittings, and 10 tiles per box.</p>
<ul><li>Floor area = 6 m²</li><li>Module = 0.303 × 0.303 = 0.091809 m², so tiles per m² = 10.8922</li><li>Net tiles = 6 × 10.8922 = 65.353</li><li>With waste: 65.353 × 1.15 = 75.156, rounded up to 76 tiles</li><li>Boxes = 76 ÷ 10 = 7.6, rounded up to 8 boxes (80 tiles delivered)</li><li>Adhesive = 6 × 4 = 24 kg, so 1 bag of 25 kg</li><li>Grout: joint fraction = 1 − 0.09 ÷ 0.091809 ≈ 0.01970; 6 × 0.01970 × 0.008 × 1,600 ≈ 1.51 kg</li></ul>
<p>Compare the joint fractions: 0.99% of the floor for the 60 cm tile against 1.97% for the 30 cm tile — the joint takes twice the share, and the grout per square metre rises from about 0.16 to about 0.25 kg/m² even though the smaller tile is thinner. Small tiles mean more joints, more grout, and more cutting, which is exactly why the waste allowance went up to 15%. If the same bathroom used a 60 × 30 cm tile in a 4 m × 3 m room (12 m², 3 mm joint, 9 mm thick, 10% waste, 6 per box), the module is 0.603 × 0.303 = 0.182709 m², the net count is 65.678, the order is 73 tiles in 13 boxes, adhesive is 48 kg (2 bags) and grout is about 2.56 kg.</p>
<h2>How to use the result</h2>
<p>Measure the room, choose the tile and joint, set an honest waste allowance for the layout, and read off tiles, boxes, adhesive bags and grout. Order by the box figure, not the tile figure. Before ordering, run the room twice: once with your planned waste and once with 5% more; if the box count does not change, the higher allowance is free insurance. For walls, run each wall as its own rectangle and add the results, because a single area run hides the cuts each wall forces. Keep at least one spare box from the same batch: tile shades vary between production batches, and a repair years later with a different batch can show.</p>
<h2>Common mistakes</h2>
<ul><li>Dividing area by tile area with no joint. On a 30 cm tile with a 3 mm joint that overstates the net count by about 2%; on mosaics the error is far bigger.</li><li>Forgetting waste, or applying it after rounding to boxes. Waste covers cuts and breakage during laying; box rounding is about packaging. Both roundings are needed, in that order.</li><li>Ordering the tile count instead of the box count, then discovering the shop sells whole boxes only.</li><li>Using one waste figure for every layout. A diagonal or herringbone layout can waste twice what a straight lay does; small rooms with many edges waste more per square metre than large open floors.</li><li>Measuring the room once, roughly. A 10 cm error on each side of a 5 × 4 m room changes the area by about 0.9 m² — roughly three 60 cm tiles. Measure both diagonals too; out-of-square rooms force more cuts.</li><li>Forgetting that the adhesive figure is a coverage estimate. Large-format tiles, uneven substrates and back-buttering all raise real consumption above 4 kg/m²; the calculator's rate is a planning figure, not a guarantee.</li><li>Mixing up tile thickness and joint width in the grout inputs. Thickness sets joint depth; width sets joint area. Swapping them distorts the grout estimate while leaving the tile count untouched, so the error hides.</li></ul>
<h2>What this calculation does not include</h2>
<p>The count is an area-based estimate: it assumes the floor is one rectangle and that offcuts are either reused or covered by the waste allowance. It does not lay out the actual pattern, so a layout that centres the field and cuts both edges equally can need more tiles than the area method suggests, and a border or feature strip changes the count again. Door thresholds, steps, niches and wall tiling are separate runs. The adhesive rate does not vary with trowel notch, substrate flatness or tile back profile, and the grout figure assumes joints are filled to the full tile thickness with no voids. Skirting tiles, trims, spacers, sealant and primer are not estimated.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. Measure carefully, keep the waste honest for your layout, and keep a spare box from the same batch — the cheapest tile to match later is the one you already own.</p>'''),
ar=dict(h1='كمية البلاط: عدد البلاطات والصناديق واللاصق والروبة لغرفة',
 title='شرح كمية البلاط: البلاطات لكل متر مربع والهالك والصناديق واللاصق والروبة | EngiGrid',
 desc='كيف تحسب عدد البلاطات والصناديق التي تحتاجها غرفة من وحدة البلاطة مع الفاصل، وتضيف نسبة الهالك، وتقدّر اللاصق والروبة، مع مثالين محلولين.',
 card='البلاطات والصناديق واللاصق والروبة من مساحة الغرفة ومقاس البلاطة والفاصل، مع مثالين متحقق منهما.',
 body='''<p>طلب البلاط بقسمة مساحة الغرفة على مساحة البلاطة يقرّبك من الرقم الصحيح، لكنه يفوّت ثلاثة أشياء تقرر الطلب الحقيقي: فاصل الروبة، والهالك من القص والكسر، والتقريب إلى الصناديق. البلاط لا يُركّب ملاصقاً لبعضه؛ كل بلاطة مع فاصل واحد تشغل وحدة أكبر قليلاً من البلاطة نفسها، فالعدد لكل متر مربع أقل قليلاً من القسمة الساذجة. ثم يفرض التوزيع قصّاً عند الجدران، وبعض البلاط ينكسر، وبضع بلاطات احتياطية يجب أن تبقى للترميمات القادمة — هذا هو الهالك. وأخيراً يُباع البلاط بالصندوق، فيُقرّب الطلب مرة أخرى. هذا الدليل يمرّ بالخطوات كلها بنفس أرقام الحاسبة.</p>
<h2>الصيغة</h2>
'''+F('Module (m²) = (tile length + joint) × (tile width + joint)\nTiles per m² = 1 ÷ module\nNet tiles = floor area × tiles per m²\nOrder = round up( net × (1 + waste ÷ 100) )\nBoxes = round up( order ÷ tiles per box )')+'''
<p>أي: مساحة الوحدة تساوي طول البلاطة زائد الفاصل مضروباً في عرضها زائد الفاصل، وعدد البلاطات لكل متر مربع هو مقلوب مساحة الوحدة، والعدد الصافي هو مساحة الأرضية مضروبة في ذلك العدد، ثم يُضاف الهالك ويُقرّب للأعلى، ثم يُقرّب إلى صناديق كاملة. مقاسات البلاط تُدخل بالسنتيمتر والفاصل بالمليمتر، فبلاطة 60 × 60 سم بفاصل 3 مم وحدتها 0.603 × 0.603 م. تقدير اللاصق يعتمد تغطية 4 كغ لكل متر مربع، وأكياس 25 كغ تُقرّب للأعلى. وتقدير الروبة يأتي من حجم الفواصل: حصة الفاصل من الوحدة (واحد ناقص مساحة البلاطة على مساحة الوحدة) مضروبة في مساحة الأرضية في سماكة البلاطة، بكثافة روبة 1,600 كغ/م³. ولهذا تطلب الحاسبة سماكة البلاطة: البلاطة الأسمك تصنع فاصلاً أعمق وتستهلك روبة أكثر، بينما عدد البلاطات لا يتغير. الهالك قرار تقديري: نحو 10% نسبة شائعة للتركيب المستقيم في غرفة مستطيلة، و15% أو أكثر للتركيب القطري أو المزخرف أو الغرف الصغيرة كثيرة القص أو البلاط الذي يصعب مطابقة لونه لاحقاً.</p>
<h2>مثال محلول</h2>
<p>غرفة 5 م × 4 م. البلاط 60 × 60 سم، سماكته 10 مم، بفاصل 3 مم، وهالك 10%، و4 بلاطات في الصندوق.</p>
<ul><li>مساحة الأرضية = 5 × 4 = 20 م²</li><li>الوحدة = 0.603 × 0.603 = 0.363609 م²، فالبلاطات لكل متر مربع = 1 ÷ 0.363609 = 2.7502</li><li>العدد الصافي = 20 × 2.7502 = 55.004 بلاطة</li><li>مع الهالك: 55.004 × 1.10 = 60.505، تُقرّب إلى 61 بلاطة</li><li>الصناديق = 61 ÷ 4 = 15.25، تُقرّب إلى 16 صندوقاً (64 بلاطة تصل)</li><li>اللاصق = 20 × 4 = 80 كغ، أي 4 أكياس من 25 كغ</li><li>الروبة: حصة الفاصل = 1 − 0.36 ÷ 0.363609 ≈ 0.00992؛ ‏20 × 0.00992 × 0.010 × 1,600 ≈ 3.18 كغ</li></ul>
<p>لاحظ أثر الفاصل: بدونه تكون القسمة الساذجة 20 ÷ 0.36 = 55.56 بلاطة صافية، أعلى قليلاً من 55.004 مع الفاصل. الفاصل وفّر نحو نصف بلاطة هنا، لكنه مع البلاط الصغير يهمّ أكثر بكثير كما يبيّن المثال الثاني. ولاحظ التقريب المزدوج: الهالك رفع الطلب من 55.004 إلى 61 بلاطة، وحجم الصندوق رفعه إلى 64 تصل فعلاً. تلك البلاطات الثلاث الاحتياطية ليست هالكاً — احتفظ بها مع رقم الدفعة للترميمات.</p>
<h2>فحص ثانٍ: بلاط صغير في حمّام</h2>
<p>أرضية حمّام 3 م × 2 م، ببلاط 30 × 30 سم سماكته 8 مم، وفاصل 3 مم، وهالك 15% لكثرة القص حول التجهيزات، و10 بلاطات في الصندوق.</p>
<ul><li>مساحة الأرضية = 6 م²</li><li>الوحدة = 0.303 × 0.303 = 0.091809 م²، فالبلاطات لكل متر مربع = 10.8922</li><li>العدد الصافي = 6 × 10.8922 = 65.353 بلاطة</li><li>مع الهالك: 65.353 × 1.15 = 75.156، تُقرّب إلى 76 بلاطة</li><li>الصناديق = 76 ÷ 10 = 7.6، تُقرّب إلى 8 صناديق (80 بلاطة تصل)</li><li>اللاصق = 6 × 4 = 24 كغ، أي كيس واحد من 25 كغ</li><li>الروبة: حصة الفاصل = 1 − 0.09 ÷ 0.091809 ≈ 0.01970؛ ‏6 × 0.01970 × 0.008 × 1,600 ≈ 1.51 كغ</li></ul>
<p>قارن حصتي الفاصل: 0.99% من الأرضية لبلاطة 60 سم مقابل 1.97% لبلاطة 30 سم — الفاصل يأخذ ضعف الحصة، والروبة لكل متر مربع ترتفع من نحو 0.16 إلى نحو 0.25 كغ/م² رغم أن البلاطة الأصغر أرقّ. البلاط الصغير يعني فواصل أكثر وروبة أكثر وقصّاً أكثر، ولهذا بالضبط ارتفع الهالك إلى 15%. ولو استخدم الحمّام نفسه بلاط 60 × 30 سم في غرفة 4 م × 3 م (12 م²، فاصل 3 مم، سماكة 9 مم، هالك 10%، 6 في الصندوق)، فالوحدة 0.603 × 0.303 = 0.182709 م²، والعدد الصافي 65.678، والطلب 73 بلاطة في 13 صندوقاً، واللاصق 48 كغ (كيسان) والروبة نحو 2.56 كغ.</p>
<h2>كيف تستخدم النتيجة</h2>
<p>قِس الغرفة، واختر البلاطة والفاصل، وضع هالكاً صادقاً لتوزيعك، واقرأ البلاطات والصناديق وأكياس اللاصق والروبة. اطلب برقم الصناديق لا برقم البلاطات. وقبل الطلب شغّل الغرفة مرتين: مرة بالهالك المخطط ومرة بـ5% إضافية؛ إن لم يتغير عدد الصناديق فالنسبة الأعلى تأمين مجاني. وللجدران شغّل كل جدار مستطيلاً مستقلاً واجمع النتائج، لأن تشغيل مساحة واحدة يخفي القص الذي يفرضه كل جدار. واحتفظ بصندوق احتياطي واحد على الأقل من نفس الدفعة: درجات لون البلاط تختلف بين دفعات الإنتاج، وترميم بعد سنوات بدفعة مختلفة قد يظهر.</p>
<h2>أخطاء شائعة</h2>
<ul><li>قسمة المساحة على مساحة البلاطة دون فاصل. مع بلاطة 30 سم وفاصل 3 مم يبالغ ذلك في العدد الصافي بنحو 2%، ومع الفسيفساء الخطأ أكبر بكثير.</li><li>نسيان الهالك، أو تطبيقه بعد التقريب إلى الصناديق. الهالك يغطي القص والكسر أثناء التركيب، وتقريب الصناديق يخص التغليف. التقريبان لازمان، وبهذا الترتيب.</li><li>طلب عدد البلاطات بدل عدد الصناديق، ثم اكتشاف أن المتجر يبيع صناديق كاملة فقط.</li><li>استخدام نسبة هالك واحدة لكل توزيع. التركيب القطري أو عظم السمكة قد يهدر ضعف التركيب المستقيم، والغرف الصغيرة كثيرة الحواف تهدر أكثر لكل متر مربع من الأرضيات الواسعة المفتوحة.</li><li>قياس الغرفة مرة واحدة تقريبياً. خطأ 10 سم في كل جهة من غرفة 5 × 4 م يغيّر المساحة بنحو 0.9 م² — نحو ثلاث بلاطات 60 سم. قِس القطرين أيضاً؛ الغرف غير القائمة الزوايا تفرض قصّاً أكثر.</li><li>نسيان أن رقم اللاصق تقدير تغطية. البلاط كبير المقاس والأسطح غير المستوية والدهن على ظهر البلاطة كلها ترفع الاستهلاك الحقيقي فوق 4 كغ/م²؛ نسبة الحاسبة رقم تخطيطي لا ضمان.</li><li>الخلط بين سماكة البلاطة وعرض الفاصل في مدخلات الروبة. السماكة تحدد عمق الفاصل والعرض يحدد مساحته. تبديلهما يشوّه تقدير الروبة بينما يبقى عدد البلاطات كما هو، فيختبئ الخطأ.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>العدد تقدير بالمساحة: يفترض أن الأرضية مستطيل واحد وأن القطع المتبقية إما تُعاد استخدامها أو يغطيها الهالك. لا يرسم التوزيع الفعلي، فتوزيع يوسّط الحقل ويقص الطرفين بالتساوي قد يحتاج بلاطات أكثر مما يقترحه أسلوب المساحة، والإطار أو الشريط المميز يغيّر العدد مجدداً. عتبات الأبواب والدرجات والتجاويف وبلاط الجدران تشغيلات منفصلة. ونسبة اللاصق لا تتغير مع سنّ المالج أو استواء السطح أو ظهر البلاطة، ورقم الروبة يفترض فواصل ممتلئة حتى سماكة البلاطة الكاملة بلا فراغات. بلاط الوزرات والزوايا والفواصل البلاستيكية والسيليكون والبرايمر غير مقدّرة.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. قِس بدقة، واجعل الهالك صادقاً لتوزيعك، واحتفظ بصندوق احتياطي من نفس الدفعة — أرخص بلاطة تطابق لاحقاً هي التي تملكها أصلاً.</p>'''))

ARTICLES['power-factor-correction-kvar']=dict(tool='/pf-correction',
en=dict(h1='Power factor correction: capacitor kVAr and current reduction',
 title='Power Factor Correction Explained: Capacitor kVAr, µF and Current Saved | EngiGrid',
 desc='How to calculate the capacitor bank in kVAr and microfarads needed to raise power factor, with two worked examples, the star/delta capacitance check, and why correcting past 0.95 buys little.',
 card='Capacitor kVAr and µF to raise power factor, current saved, and the star/delta check, with two examples.',
 body='''<p>A motor does not only draw the power that turns the shaft. It also draws reactive power to build its magnetic field, and that reactive part travels through the transformer, the cables and the switchboard without doing useful work. The ratio between the useful power (kW) and the total the supply must carry (kVA) is the power factor. A low power factor means bigger currents for the same work: more voltage drop, more I²R heating, a transformer that fills up sooner, and on many tariffs a penalty or a demand charge based on kVA. A capacitor bank supplies the reactive power locally, so the supply only carries what is left. This guide sizes that bank with the same numbers the calculator uses.</p>
<h2>The formula</h2>
'''+F('S = P ÷ PF            (kVA)\nQ = √(S² − P²) = P × tan φ   (kVAr)\nQc = Q1 − Q2          (capacitor bank, kVAr)\nC star per phase = Qc × 1000 ÷ (2π f V²)   (farads)\nC delta per phase = C star ÷ 3\nI = P × 1000 ÷ (√3 × V × PF)   (three phase)')+'''
<p>Active power P does not change when you correct the power factor — the load still does the same work. What changes is the reactive power Q, which falls from Q1 at the existing power factor to Q2 at the target. The capacitor bank must supply the difference, Qc. The shortcut Q = P × tan φ, where φ is the angle whose cosine is the power factor, gives the same result and is handy for a table: at PF 0.75, tan φ = 0.882, so every kW of load carries 0.882 kVAr; at PF 0.95, tan φ = 0.329. The bank is therefore 0.553 kVAr per kW of load for that correction. The capacitance formula needs care with the connection. A star-connected phase sees the line-to-neutral voltage (V/√3), and the three phases together give Qc = ω·C·V², so C = Qc ÷ (ω·V²) is the star capacitance per phase. A delta phase sees the full line voltage, so the same kVAr needs only one third of that capacitance per phase. Mixing the two up over- or under-sizes the bank by a factor of three in capacitance, which is why the calculator reports both.</p>
<h2>Worked example</h2>
<p>A workshop draws 100 kW at a power factor of 0.75 on a 400 V, 50 Hz three-phase supply. The target is 0.95.</p>
<ul><li>S1 = 100 ÷ 0.75 = 133.33 kVA; Q1 = √(133.33² − 100²) = 88.19 kVAr</li><li>S2 = 100 ÷ 0.95 = 105.26 kVA; Q2 = √(105.26² − 100²) = 32.87 kVAr</li><li>Bank Qc = 88.19 − 32.87 = 55.32 kVAr</li><li>Capacitance: star = 55,323 ÷ (2π × 50 × 400²) ≈ 1,101 µF per phase; delta = 1,101 ÷ 3 ≈ 367 µF per phase</li><li>Current before: 100,000 ÷ (√3 × 400 × 0.75) = 192.45 A</li><li>Current after: 100,000 ÷ (√3 × 400 × 0.95) = 151.93 A — a 21.05% reduction</li></ul>
<p>Three results matter beyond the bank size. First, the apparent power falls by 28.07 kVA, so a transformer or generator feeding this load gains that much spare capacity without any change to the load itself. Second, because cable and transformer losses grow with the square of the current, the upstream I²R losses fall by about 37.7% (1 − (151.93 ÷ 192.45)²) — the current fell by a fifth, the losses by more than a third. Third, the same 100 kW now fits a smaller cable and breaker frame on the supply side, although anything downstream of the bank still carries the load's own current.</p>
<h2>Second check: a larger plant, and the cost of chasing 1.00</h2>
<p>A plant draws 250 kW at PF 0.80, corrected to 0.95 at 400 V.</p>
<ul><li>S1 = 312.50 kVA, Q1 = 187.50 kVAr</li><li>S2 = 263.16 kVA, Q2 = 82.17 kVAr</li><li>Bank Qc = 105.33 kVAr (2,095 µF per phase in star, 698 µF in delta)</li><li>Current: 451.05 A → 379.84 A, a 15.79% reduction; upstream losses fall by about 29.1%</li><li>Spare capacity released: 49.34 kVA</li></ul>
<p>Now compare targets for the first example. From PF 0.75, reaching 0.85 needs 26.22 kVAr, 0.90 needs 39.76, 0.95 needs 55.32, 0.99 needs 73.94, and a perfect 1.00 needs the full 88.19 kVAr. The last step, from 0.95 to 1.00, costs 32.87 kVAr more — 59% more bank — and buys only 7.6 A of extra current reduction (151.93 → 144.34 A). Correction has strongly diminishing returns past about 0.95, which is why most targets sit at 0.95–0.98 rather than unity. There is a second reason: a fixed bank sized for full load over-corrects at light load, pushing the power factor leading, which can raise the voltage and, on some tariffs, is penalised just like a lagging factor. Real banks are therefore switched in steps by a controller that watches the load.</p>
<h2>How to use the result</h2>
<p>Measure the active power and power factor at a representative load — ideally logged over a working day, not a single clamp-meter reading — then run the calculator for your target and read the bank in kVAr. Choose a standard bank size at or just above the calculated kVAr, split into steps if the load varies. Check the current reduction against your supply cable and transformer loading to see what capacity you actually release. If the load is a single motor, correcting at the motor terminals also relieves its branch cable; correcting at the main board relieves only what is upstream of the board. Re-run the numbers for the lightest regular load: if the fixed part of the bank would push that condition leading, move more of the bank into switched steps.</p>
<h2>Common mistakes</h2>
<ul><li>Correcting to 1.00. The last few points cost the most kVAr, save the least current, and risk a leading power factor at light load.</li><li>Using the motor nameplate power factor. Nameplate PF is at full load; a motor at half load can sit far below it. Measure, or correct the whole plant from metered kW and PF.</li><li>Confusing star and delta capacitance. For the same kVAr, delta needs one third of the star capacitance per phase. Ordering star µF for a delta bank triples the installed capacitance.</li><li>Forgetting that P stays constant. Correction does not reduce the kW the load consumes; it reduces the kVA and current the supply carries. Energy saving comes only from the lower upstream losses.</li><li>Sizing from kVA instead of kW. The bank is P × (tan φ1 − tan φ2). Feeding kVA into that formula overstates the bank by 1/PF.</li><li>Ignoring harmonics. Loads with many variable-speed drives or rectifiers distort the current; a plain capacitor bank can resonate with the supply inductance and amplify harmonic currents. Such plants need detuned (reactor) banks, which this calculation does not size.</li><li>Reading the µF at the wrong voltage. Capacitor output follows the square of the voltage: a can rated 440 V connected at 400 V delivers (400 ÷ 440)² ≈ 83% of its nameplate kVAr.</li></ul>
<h2>What this calculation does not include</h2>
<p>The calculation assumes a sinusoidal load at constant active power and a bank connected at the stated voltage and frequency. It does not check harmonic resonance, detuning reactors, capacitor voltage rating and inrush, step switching and discharge time, fusing and cable sizing for the capacitor circuit, or the voltage rise the bank causes on a weak supply. It also does not model a varying load: the kVAr is right for the load you entered, and a plant whose load swings needs a stepped, controller-switched bank rather than one fixed value.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. Measure the load honestly, target 0.95 rather than perfection, and keep the star/delta distinction straight — the bank you install is the bank the supply sees.</p>'''),
ar=dict(h1='تصحيح معامل القدرة: كيلوفار المكثفات وخفض التيار',
 title='شرح تصحيح معامل القدرة: كيلوفار المكثفات والميكروفاراد والتيار الموفّر | EngiGrid',
 desc='كيف تحسب بنك المكثفات بالكيلوفار والميكروفاراد اللازم لرفع معامل القدرة، مع مثالين محلولين وفحص سعة النجمة والدلتا، ولماذا التصحيح بعد 0.95 لا يشتري إلا القليل.',
 card='كيلوفار وميكروفاراد المكثفات لرفع معامل القدرة والتيار الموفّر وفحص النجمة والدلتا، مع مثالين.',
 body='''<p>المحرك لا يسحب فقط القدرة التي تدير العمود. يسحب أيضاً قدرة ردية لبناء مجاله المغناطيسي، وهذا الجزء الردي يعبر المحوّل والكابلات واللوحة دون أن يؤدي عملاً مفيداً. النسبة بين القدرة المفيدة (kW) والمجموع الذي يجب أن يحمله المصدر (kVA) هي معامل القدرة. معامل القدرة المنخفض يعني تيارات أكبر لنفس العمل: هبوط فولت أكبر، وحرارة I²R أكثر، ومحوّل يمتلئ أسرع، وفي تعرفات كثيرة غرامة أو رسم طلب على أساس kVA. بنك المكثفات يزوّد القدرة الردية محلياً، فلا يحمل المصدر إلا ما تبقى. هذا الدليل يحجّم ذلك البنك بنفس أرقام الحاسبة.</p>
<h2>الصيغة</h2>
'''+F('S = P ÷ PF            (kVA)\nQ = √(S² − P²) = P × tan φ   (kVAr)\nQc = Q1 − Q2          (capacitor bank, kVAr)\nC star per phase = Qc × 1000 ÷ (2π f V²)   (farads)\nC delta per phase = C star ÷ 3\nI = P × 1000 ÷ (√3 × V × PF)   (three phase)')+'''
<p>أي: القدرة الظاهرية هي الفعالة مقسومة على معامل القدرة، والقدرة الردية هي الجذر التربيعي للفرق بين مربعيهما، وبنك المكثفات هو الفرق بين الردية قبل التصحيح وبعده، وسعة الطور الواحد بتوصيل نجمة هي البنك مضروباً في ألف مقسوماً على 2π في التردد في مربع الفولت، وسعة الدلتا ثلثها، والتيار هو القدرة مقسومة على جذر ثلاثة في الفولت في معامل القدرة. القدرة الفعالة P لا تتغير عند تصحيح معامل القدرة — الحمل يؤدي نفس العمل. ما يتغير هو القدرة الردية Q، تنخفض من Q1 عند المعامل الحالي إلى Q2 عند الهدف، وعلى البنك أن يزوّد الفرق Qc. الطريقة المختصرة Q = P × tan φ، حيث φ هي الزاوية التي جيب تمامها معامل القدرة، تعطي نفس النتيجة وتصلح لجدول: عند PF 0.75 يكون tan φ مساوياً 0.882، فكل kW من الحمل يحمل 0.882 kVAr؛ وعند 0.95 يكون 0.329. فالبنك إذن 0.553 kVAr لكل kW من الحمل لهذا التصحيح. وصيغة السعة تحتاج انتباهاً للتوصيل: طور النجمة يرى فولت الطور مع المحايد (V/√3)، والأطوار الثلاثة معاً تعطي Qc = ω·C·V²، فقيمة C = Qc ÷ (ω·V²) هي سعة النجمة لكل طور. أما طور الدلتا فيرى فولت الخط كاملاً، فنفس الكيلوفار يحتاج ثلث تلك السعة فقط لكل طور. الخلط بينهما يحجّم البنك خطأً بمعامل ثلاثة في السعة، ولهذا تعرض الحاسبة القيمتين.</p>
<h2>مثال محلول</h2>
<p>ورشة تسحب 100 kW بمعامل قدرة 0.75 على مصدر ثلاثي الطور 400 فولت و50 هرتز. الهدف 0.95.</p>
<ul><li>S1 = 100 ÷ 0.75 = 133.33 kVA؛ وQ1 = √(133.33² − 100²) = 88.19 kVAr</li><li>S2 = 100 ÷ 0.95 = 105.26 kVA؛ وQ2 = √(105.26² − 100²) = 32.87 kVAr</li><li>البنك Qc = 88.19 − 32.87 = 55.32 kVAr</li><li>السعة: نجمة = 55,323 ÷ (2π × 50 × 400²) ≈ 1,101 µF لكل طور؛ دلتا = 1,101 ÷ 3 ≈ 367 µF لكل طور</li><li>التيار قبل: 100,000 ÷ (√3 × 400 × 0.75) = 192.45 أمبير</li><li>التيار بعد: 100,000 ÷ (√3 × 400 × 0.95) = 151.93 أمبير — خفض 21.05%</li></ul>
<p>ثلاث نتائج تهمّ بعد حجم البنك. أولاً، القدرة الظاهرية تنخفض 28.07 kVA، فيكسب المحوّل أو المولّد الذي يغذي هذا الحمل تلك السعة الاحتياطية دون أي تغيير في الحمل نفسه. ثانياً، لأن فواقد الكابلات والمحوّل تنمو مع مربع التيار، تنخفض فواقد I²R في جهة المصدر بنحو 37.7% ‏(1 − (151.93 ÷ 192.45)²) — التيار انخفض الخمس والفواقد أكثر من الثلث. ثالثاً، نفس الـ100 kW تصبح قابلة للتغذية بكابل وقاطع أصغر في جهة المصدر، بينما كل ما هو بعد البنك يبقى حاملاً تيار الحمل نفسه.</p>
<h2>فحص ثانٍ: منشأة أكبر، وثمن مطاردة 1.00</h2>
<p>منشأة تسحب 250 kW بمعامل 0.80، تُصحَّح إلى 0.95 على 400 فولت.</p>
<ul><li>S1 = 312.50 kVA وQ1 = 187.50 kVAr</li><li>S2 = 263.16 kVA وQ2 = 82.17 kVAr</li><li>البنك Qc = 105.33 kVAr ‏(2,095 µF لكل طور نجمة، و698 µF دلتا)</li><li>التيار: 451.05 ← 379.84 أمبير، خفض 15.79%؛ وفواقد جهة المصدر تنخفض بنحو 29.1%</li><li>السعة الاحتياطية المحرَّرة: 49.34 kVA</li></ul>
<p>قارن الآن الأهداف للمثال الأول. من PF 0.75، الوصول إلى 0.85 يحتاج 26.22 kVAr، وإلى 0.90 يحتاج 39.76، وإلى 0.95 يحتاج 55.32، وإلى 0.99 يحتاج 73.94، والواحد الكامل يحتاج 88.19 kVAr كلها. الخطوة الأخيرة، من 0.95 إلى 1.00، تكلّف 32.87 kVAr إضافية — بنكاً أكبر بـ59% — وتشتري 7.6 أمبير فقط من خفض التيار الإضافي (151.93 ← 144.34 أمبير). عوائد التصحيح تتناقص بشدة بعد نحو 0.95، ولهذا تقع معظم الأهداف عند 0.95–0.98 لا عند الواحد. وهناك سبب ثانٍ: بنك ثابت محجَّم للحمل الكامل يبالغ في التصحيح عند الحمل الخفيف، فيدفع معامل القدرة إلى التقدّم، ما قد يرفع الفولت ويُغرَّم في بعض التعرفات كالمعامل المتأخر تماماً. لذلك تُوصَل البنوك الحقيقية على مراحل بمتحكّم يراقب الحمل.</p>
<h2>كيف تستخدم النتيجة</h2>
<p>قِس القدرة الفعالة ومعامل القدرة عند حمل ممثّل — ويفضَّل مسجّلة عبر يوم عمل لا قراءة واحدة بملقط قياس — ثم شغّل الحاسبة لهدفك واقرأ البنك بالكيلوفار. اختر حجم بنك قياسياً عند الكيلوفار المحسوب أو فوقه بقليل، وقسّمه على مراحل إن كان الحمل متغيراً. قارن خفض التيار بكابل المصدر وتحميل المحوّل لترى السعة التي تحرّرها فعلاً. إن كان الحمل محركاً واحداً، فالتصحيح عند أطراف المحرك يريح كابل فرعه أيضاً؛ والتصحيح عند اللوحة الرئيسية يريح ما قبل اللوحة فقط. وأعد تشغيل الأرقام لأخفّ حمل منتظم: إن كان الجزء الثابت من البنك سيدفع تلك الحالة إلى التقدّم، انقل المزيد من البنك إلى مراحل موصولة بمتحكّم.</p>
<h2>أخطاء شائعة</h2>
<ul><li>التصحيح إلى 1.00. النقاط الأخيرة تكلّف أكثر الكيلوفار، وتوفّر أقل التيار، وتخاطر بمعامل قدرة متقدّم عند الحمل الخفيف.</li><li>استخدام معامل قدرة لوحة المحرك. معامل اللوحة عند الحمل الكامل؛ ومحرك بنصف الحمل قد يجلس أدنى منه بكثير. قِس، أو صحّح المنشأة كلها من kW ومعامل مقاسين.</li><li>الخلط بين سعتي النجمة والدلتا. لنفس الكيلوفار تحتاج الدلتا ثلث سعة النجمة لكل طور. طلب ميكروفاراد النجمة لبنك دلتا يضاعف السعة المركّبة ثلاث مرات.</li><li>نسيان أن P ثابتة. التصحيح لا يخفض الـkW الذي يستهلكه الحمل؛ يخفض الـkVA والتيار اللذين يحملهما المصدر. توفير الطاقة يأتي فقط من فواقد المصدر الأقل.</li><li>التحجيم من kVA بدل kW. البنك هو P × (tan φ1 − tan φ2). إدخال kVA في تلك الصيغة يبالغ في البنك بمعامل 1/PF.</li><li>تجاهل الحمويات. الأحمال كثيرة مغيرات السرعة أو المقوّمات تشوّه التيار؛ وبنك مكثفات عادي قد يرنّ مع محاثة المصدر ويضخّم تيارات الحمويات. تلك المنشآت تحتاج بنوكاً بمفاعلات إزالة رنين، وهذا الحساب لا يحجّمها.</li><li>قراءة الميكروفاراد عند فولت خاطئ. خرج المكثف يتبع مربع الفولت: علبة مقنّنة 440 فولت موصولة على 400 فولت تسلّم (400 ÷ 440)² ≈ 83% من كيلوفار لوحتها.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>الحساب يفترض حملاً جيبياً بقدرة فعالة ثابتة وبنكاً موصولاً على الفولت والتردد المذكورين. لا يفحص رنين الحمويات، ولا مفاعلات إزالة الرنين، ولا فولت تشغيل المكثفات وتيار الاندفاع، ولا توصيل المراحل وزمن التفريغ، ولا المصهرات وتحجيم كابل دارة المكثفات، ولا ارتفاع الفولت الذي يسببه البنك على مصدر ضعيف. ولا يمثّل حملاً متغيراً أيضاً: الكيلوفار صحيح للحمل الذي أدخلته، والمنشأة ذات الحمل المتأرجح تحتاج بنكاً مرحلياً بمتحكّم لا قيمة ثابتة واحدة.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. قِس الحمل بصدق، واستهدف 0.95 لا الكمال، وحافظ على التمييز بين النجمة والدلتا — البنك الذي تركّبه هو البنك الذي يراه المصدر.</p>'''))

ARTICLES['plaster-quantity-cement-sand']=dict(tool='/plaster',
en=dict(h1='Plaster quantity: cement bags and sand for a wall',
 title='How to Calculate Plaster Quantity: Cement Bags and Sand | EngiGrid',
 desc='How to calculate cement bags and sand for plastering a wall from its area, total thickness and mix ratio, with two worked examples, the 1.33 dry-volume factor, and mix and thickness sensitivity.',
 card='Cement bags and sand for plastering, the wet-to-dry factor, and mix sensitivity, with two examples.',
 body='''<p>Plaster is ordered as cement bags and loose sand, but the wall gives you an area and a thickness. Between the two sits one step that causes most shortages: the mortar on the wall is wet and compacted, while the materials you buy are dry and loose, and the dry materials take about a third more volume than the wet mortar they make. Skip that step and every order comes up short by roughly a quarter. This guide runs the full chain — wet volume, dry materials, cement, bags, sand — with the same numbers the calculator uses, so you can check each line there.</p>
<h2>The formula</h2>
'''+F('Wet mortar = area × thickness ÷ 1000 × (1 + waste ÷ 100)   (m³)\nDry materials = wet mortar × 1.33   (m³)\nCement = dry materials × cement parts ÷ total parts × 1440   (kg)\nBags = cement ÷ 50   (50 kg bags)\nSand = dry materials × sand parts ÷ total parts   (m³ loose)')+'''
<p>The area is the net area that will actually be plastered, in square metres: wall length × height, minus large openings, counted once per plastered face — a wall plastered on both sides is two areas. The thickness is the total finished thickness of all coats together, in millimetres, which is why it is divided by 1000 to get metres. The factor 1.33 converts wet mortar to dry loose materials; it covers the shrinkage when water is added and the voids between loose sand grains, and it is the same factor this site uses for block-wall mortar. Cement is taken at 1440 kg/m³ loose density in 50 kg bags. The mix is by volume: a 1:4 mix means one part cement to four parts sand, five parts in total, so cement takes one fifth of the dry volume and sand four fifths. Use the mix your specification gives — common mixes are 1:3, 1:4 and 1:6 — because this calculation only does the arithmetic for the mix you choose.</p>
<h2>Worked example</h2>
<p>A wall of 50 m² is plastered to a total thickness of 12 mm with a 1:4 mix and no waste allowance.</p>
<ul><li>Wet mortar = 50 × 12 ÷ 1000 = 0.600 m³</li><li>Dry materials = 0.600 × 1.33 = 0.798 m³</li><li>Cement = 0.798 × 1 ÷ 5 × 1440 = 229.8 kg</li><li>Bags = 229.8 ÷ 50 = 4.60 bags — so order 5 whole bags</li><li>Sand = 0.798 × 4 ÷ 5 = 0.638 m³ loose</li></ul>
<p>Per square metre at this thickness and mix, the wall takes about 4.60 kg of cement and 12.8 litres of loose sand. Note the bag count: the calculator reports the exact 4.60, but cement is sold in whole bags, so the order quantity is the next whole number up. The same rounding logic applies to sand if your supplier sells by the truck or by weight — convert the loose volume with the density your supplier uses rather than guessing one.</p>
<h2>Second check: a larger wall with waste</h2>
<p>Now 120 m² at 15 mm total thickness, mix 1:4, with a 10% waste allowance for uneven walls and droppings.</p>
<ul><li>Wet mortar = 120 × 15 ÷ 1000 × 1.10 = 1.980 m³ (1.800 m³ before waste)</li><li>Dry materials = 1.980 × 1.33 = 2.633 m³</li><li>Cement = 2.633 × 1 ÷ 5 × 1440 = 758.4 kg</li><li>Bags = 758.4 ÷ 50 = 15.17 bags — order 16</li><li>Sand = 2.633 × 4 ÷ 5 = 2.107 m³ loose</li></ul>
<p>The waste allowance is doing real work here: without it the cement would be 689.5 kg, so the 10% adds about 69 kg — a bag and a half. Whether 10% is right depends on the wall. A plumb, flat wall plastered by a careful crew wastes little; a wall that is out of plumb takes extra thickness in the hollows, which is not really waste at all but unmeasured thickness. Measuring the thickness at a few spots and using the average is more honest than inflating the waste percentage to cover a wall you have not checked.</p>
<h2>What the mix and the thickness change</h2>
<p>Hold the first example fixed — 50 m², 12 mm, no waste — and vary only the mix. The dry volume stays 0.798 m³ in every case; only the split changes. At 1:3, cement is 287.3 kg (5.75 bags) and sand 0.599 m³. At 1:4, cement is 229.8 kg (4.60 bags) and sand 0.638 m³. At 1:6, cement falls to 164.2 kg (3.28 bags) while sand rises only to 0.684 m³. Moving from 1:3 to 1:6 cuts the cement by about 43% but raises the sand by only about 14%, because the sand was already most of the volume. That is why the mix ratio is mainly a cement-cost and strength decision, not a sand decision — and why it belongs to the specification, not to whoever is ordering.</p>
<p>Thickness, by contrast, scales everything linearly. The same 50 m² at 1:4 needs 229.8 kg of cement at 12 mm, but 383.0 kg (7.66 bags) and 1.064 m³ of sand at 20 mm — two thirds more material for 8 mm more thickness. For a quick estimate at 10 mm thickness, each square metre takes: 1:3 — 4.79 kg cement and 10.0 litres of sand; 1:4 — 3.83 kg and 10.6 litres; 1:6 — 2.74 kg and 11.4 litres. Multiply by your area and by thickness ÷ 10 for a fast check before running the full calculation.</p>
<h2>How to use the result</h2>
<p>Measure the net area per face, deducting doors and windows, and add the faces together if both sides are plastered. Set the thickness to the total finished thickness of all coats, using an average if the wall is uneven. Enter the specified mix, add a waste allowance that matches the wall's condition, and read the cement in kilograms and bags and the sand in loose cubic metres. Round the bags up to whole bags for the order. If sand is bought by weight or by truckload, convert the loose volume using your supplier's figure. Re-run the calculation per mix if the specification allows a choice, so the cement difference is visible before anyone commits to a leaner mix to save bags.</p>
<h2>Common mistakes</h2>
<ul><li>Ordering the wet volume. Dry loose materials are about a third more than the wet mortar; an order based on 0.600 m³ for the first example runs short against the 0.798 m³ actually needed.</li><li>Entering one coat's thickness. The input is the total finished thickness of all coats together; a two-coat job entered at one coat's thickness halves the order.</li><li>Forgetting the second face. A partition plastered on both sides is twice the area of one face.</li><li>Not deducting openings — or deducting them twice. Enter the net area that will actually receive plaster.</li><li>Reading 4.60 bags as the order. Bags are whole; round up, and keep the fraction in mind for the next wall rather than rounding down and running out mid-wall.</li><li>Treating the mix as a free choice. The ratio changes cement by tens of percent; use the specified mix and let the calculation report its cost in bags.</li><li>Using nominal thickness on an out-of-plumb wall. Hollows are filled with mortar; measure a few spots and average, or the wall will take more than the order.</li></ul>
<h2>What this calculation does not cover</h2>
<p>The calculation estimates material quantities only. It does not give the mixing water, which follows the mix and the site practice, nor does it cover additives, bonding agents, mesh or corner beads. It assumes the 1.33 dry factor and 1440 kg/m³ cement density stated above; if your materials or local practice use different factors, the volumes shift in proportion. It does not check whether a mix suits the substrate or exposure, how many coats the finish needs, or curing — those come from the specification and the plasterer's judgment. Screeds, renders with aggregate, and gypsum plasters follow different proportions and are not covered by this cement-sand calculation.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. Measure the net area, use the total thickness, respect the 1.33 factor, and round the bags up — the wall will take what the arithmetic says it takes.</p>'''),
ar=dict(h1='كمية اللياسة: أكياس الإسمنت والرمل لجدار',
 title='كيف تحسب كمية اللياسة: أكياس الإسمنت والرمل | EngiGrid',
 desc='كيف تحسب أكياس الإسمنت والرمل للياسة جدار من مساحته وسماكته الكلية وخلطته، مع مثالين محلولين وعامل 1.33 من الرطب إلى الجاف وحساسية الخلطة والسماكة.',
 card='أكياس الإسمنت والرمل للياسة، وعامل الرطب إلى الجاف، وحساسية الخلطة، مع مثالين.',
 body='''<p>تُطلب اللياسة أكياس إسمنت ورملاً مفككاً، لكن الجدار يعطيك مساحة وسماكة. وبينهما خطوة تسبب معظم النواقص: المونة على الجدار رطبة ومضغوطة، أما المواد التي تشتريها فجافة ومفككة، والمواد الجافة تأخذ حجماً أكبر بحوالي الثلث من المونة الرطبة التي تصنعها. تخطَّ هذه الخطوة وسيأتي كل طلب ناقصاً بحوالي الربع. هذا الدليل يمشي بالسلسلة كاملة — الحجم الرطب، المواد الجافة، الإسمنت، الأكياس، الرمل — بنفس أرقام الحاسبة، فيمكنك التحقق من كل سطر هناك.</p>
<h2>المعادلة</h2>
'''+F('Wet mortar = area × thickness ÷ 1000 × (1 + waste ÷ 100)   (m³)\nDry materials = wet mortar × 1.33   (m³)\nCement = dry materials × cement parts ÷ total parts × 1440   (kg)\nBags = cement ÷ 50   (50 kg bags)\nSand = dry materials × sand parts ÷ total parts   (m³ loose)')+'''
<p>المساحة هي المساحة الصافية التي ستُليَّس فعلاً، بالمتر المربع: طول الجدار × ارتفاعه، ناقص الفتحات الكبيرة، وتُحسب مرة لكل وجه ملبَّس — فالجدار الملبَّس من الوجهين مساحتان. والسماكة هي السماكة النهائية الكلية لكل الطبقات معاً، بالمليمتر، ولهذا تُقسم على 1000 لتحويلها إلى متر. والعامل 1.33 يحوّل المونة الرطبة إلى مواد جافة مفككة؛ يغطي الانكماش عند إضافة الماء وفراغات حبيبات الرمل المفكك، وهو العامل نفسه المستعمل في هذا الموقع لمونة جدران البلوك. والإسمنت مأخوذ بكثافة مفككة 1440 كغ/م³ وبأكياس 50 كغ. والخلطة بالحجم: خلطة 1:4 تعني جزء إسمنت إلى أربعة أجزاء رمل، خمسة أجزاء بالمجموع، فيأخذ الإسمنت خُمس الحجم الجاف والرمل أربعة أخماسه. استخدم الخلطة التي تعطيها المواصفات — خلطات شائعة هي 1:3 و1:4 و1:6 — لأن هذا الحساب ينفّذ الحساب فقط للخلطة التي تختارها.</p>
<h2>مثال محلول</h2>
<p>جدار مساحته 50 م² يُليَّس بسماكة كلية 12 مم وخلطة 1:4 ودون هدر.</p>
<ul><li>المونة الرطبة = 50 × 12 ÷ 1000 = 0.600 م³</li><li>المواد الجافة = 0.600 × 1.33 = 0.798 م³</li><li>الإسمنت = 0.798 × 1 ÷ 5 × 1440 = 229.8 كغ</li><li>الأكياس = 229.8 ÷ 50 = 4.60 كيس — فيُطلب 5 أكياس كاملة</li><li>الرمل = 0.798 × 4 ÷ 5 = 0.638 م³ مفكك</li></ul>
<p>بالمتر المربع عند هذه السماكة والخلطة، يأخذ الجدار حوالي 4.60 كغ إسمنت و12.8 لتر رمل مفكك. وانتبه لعدد الأكياس: الحاسبة تعطي 4.60 بالضبط، لكن الإسمنت يُباع بأكياس كاملة، فكمية الطلب هي العدد الصحيح التالي للأعلى. والمنطق نفسه ينطبق على الرمل إذا كان مورّدك يبيع بالشاحنة أو بالوزن — حوّل الحجم المفكك بالكثافة التي يستعملها مورّدك بدل تخمين واحدة.</p>
<h2>تحقق ثانٍ: جدار أكبر مع هدر</h2>
<p>الآن 120 م² بسماكة كلية 15 مم، خلطة 1:4، مع هدر 10% للجدران غير المستوية والتساقط.</p>
<ul><li>المونة الرطبة = 120 × 15 ÷ 1000 × 1.10 = 1.980 م³ (1.800 م³ قبل الهدر)</li><li>المواد الجافة = 1.980 × 1.33 = 2.633 م³</li><li>الإسمنت = 2.633 × 1 ÷ 5 × 1440 = 758.4 كغ</li><li>الأكياس = 758.4 ÷ 50 = 15.17 كيس — يُطلب 16</li><li>الرمل = 2.633 × 4 ÷ 5 = 2.107 م³ مفكك</li></ul>
<p>الهدر هنا يقوم بعمل حقيقي: بدونه كان الإسمنت 689.5 كغ، فالـ10% تضيف حوالي 69 كغ — كيساً ونصفاً. وكون 10% صحيحة يعتمد على الجدار. الجدار الشاقولي المستوي بيد طاقم حريص يهدر قليلاً؛ أما الجدار غير الشاقولي فيأخذ سماكة إضافية في التجاويف، وهذا ليس هدراً أصلاً بل سماكة غير مقاسة. قياس السماكة في بضعة مواضع وأخذ المتوسط أصدق من تضخيم نسبة الهدر لتغطية جدار لم تتحقق منه.</p>
<h2>ماذا تغيّر الخلطة والسماكة</h2>
<p>ثبّت المثال الأول — 50 م²، 12 مم، بلا هدر — وغيّر الخلطة فقط. الحجم الجاف يبقى 0.798 م³ في كل الحالات؛ يتغير التقسيم فقط. عند 1:3 الإسمنت 287.3 كغ (5.75 كيس) والرمل 0.599 م³. وعند 1:4 الإسمنت 229.8 كغ (4.60 كيس) والرمل 0.638 م³. وعند 1:6 ينخفض الإسمنت إلى 164.2 كغ (3.28 كيس) بينما يرتفع الرمل إلى 0.684 م³ فقط. الانتقال من 1:3 إلى 1:6 يخفض الإسمنت بحوالي 43% لكنه يرفع الرمل بحوالي 14% فقط، لأن الرمل كان أصلاً معظم الحجم. لهذا نسبة الخلطة قرار كلفة إسمنت وقوة بالدرجة الأولى، لا قرار رمل — ولهذا هي من شأن المواصفات لا من شأن من يطلب المواد.</p>
<p>أما السماكة فتُكبّر كل شيء خطياً. الـ50 م² نفسها بخلطة 1:4 تحتاج 229.8 كغ إسمنت عند 12 مم، لكن 383.0 كغ (7.66 كيس) و1.064 م³ رمل عند 20 مم — مواد أكثر بثلثين مقابل 8 مم سماكة إضافية. ولتقدير سريع عند سماكة 10 مم، يأخذ كل متر مربع: 1:3 — 4.79 كغ إسمنت و10.0 لتر رمل؛ 1:4 — 3.83 كغ و10.6 لتر؛ 1:6 — 2.74 كغ و11.4 لتر. اضرب بمساحتك وبـ(السماكة ÷ 10) لتحقق سريع قبل تشغيل الحساب الكامل.</p>
<h2>كيف تستعمل النتيجة</h2>
<p>قِس المساحة الصافية لكل وجه، واخصم الأبواب والنوافذ، واجمع الوجهين إذا كان الجدار ملبَّساً من الطرفين. ضع السماكة سماكةً نهائية كلية لكل الطبقات، بمتوسط إذا كان الجدار غير مستوٍ. أدخل الخلطة المحددة بالمواصفات، وأضف هدراً يناسب حال الجدار، واقرأ الإسمنت بالكيلوغرام والأكياس والرمل بالمتر المكعب المفكك. قرّب الأكياس للأعلى إلى أكياس كاملة للطلب. وإذا اشتُري الرمل بالوزن أو بالشاحنة فحوّل الحجم المفكك برقم مورّدك. وأعد الحساب لكل خلطة إذا سمحت المواصفات بخيار، حتى يظهر فرق الإسمنت قبل أن يلتزم أحد بخلطة أفقر توفيراً للأكياس.</p>
<h2>أخطاء شائعة</h2>
<ul><li>طلب الحجم الرطب. المواد الجافة المفككة أكثر بحوالي الثلث من المونة الرطبة؛ طلب مبني على 0.600 م³ للمثال الأول ينقص عن الـ0.798 م³ اللازمة فعلاً.</li><li>إدخال سماكة طبقة واحدة. المدخل هو السماكة النهائية الكلية لكل الطبقات معاً؛ عمل من طبقتين أُدخل بسماكة طبقة واحدة ينصّف الطلب.</li><li>نسيان الوجه الثاني. القاطع الملبَّس من الوجهين ضعف مساحة وجه واحد.</li><li>عدم خصم الفتحات — أو خصمها مرتين. أدخل المساحة الصافية التي ستتلقى اللياسة فعلاً.</li><li>قراءة 4.60 كيس كميةَ طلب. الأكياس كاملة؛ قرّب للأعلى، واحتفظ بالكسر بذهنك للجدار التالي بدل التقريب للأسفل والنفاد في منتصف الجدار.</li><li>معاملة الخلطة كخيار حر. النسبة تغيّر الإسمنت بعشرات بالمئة؛ استخدم خلطة المواصفات ودع الحساب يبيّن كلفتها بالأكياس.</li><li>استعمال السماكة الاسمية على جدار غير شاقولي. التجاويف تُملأ بالمونة؛ قِس بضعة مواضع وخذ المتوسط، وإلا أخذ الجدار أكثر من الطلب.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>الحساب يقدّر كميات المواد فقط. لا يعطي ماء الخلط، الذي يتبع الخلطة وممارسة الموقع، ولا يشمل الإضافات أو مواد الربط أو الشبك أو زوايا الحماية. يفترض عامل الجاف 1.33 وكثافة إسمنت 1440 كغ/م³ المذكورين أعلاه؛ إذا استعملت موادك أو ممارستك المحلية عوامل مختلفة تحركت الحجوم بالنسبة نفسها. ولا يتحقق إن كانت خلطة تناسب السطح أو التعرض، ولا كم طبقة يحتاج التشطيب، ولا المعالجة — تلك من المواصفات وحكم المعلّم. اللياسات بحصويات ولياسات الجبس تتبع نسباً مختلفة ولا يشملها حساب الإسمنت والرمل هذا.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. قِس المساحة الصافية، واستعمل السماكة الكلية، واحترم عامل 1.33، وقرّب الأكياس للأعلى — الجدار سيأخذ ما يقوله الحساب.</p>'''))


ARTICLES['motor-full-load-current-amps']=dict(tool='/motor-current',
en=dict(h1='Motor full load current: from kW to amps',
 title='How to Calculate Motor Full Load Current: kW to Amps | EngiGrid',
 desc='How to calculate a motor full load current in amps from its shaft kW, voltage, power factor and efficiency, with two worked examples and the cost of forgetting efficiency.',
 card='Full load amps from shaft kW, voltage, power factor and efficiency, with two examples.',
 body='''<p>A motor nameplate rates the shaft: 15 kW is the mechanical power the motor delivers, not the electrical power it draws. Between the shaft and the supply sit two losses of arithmetic that decide the current. First the motor is not perfectly efficient, so it draws more kW than it delivers. Then it draws reactive current to build its magnetic field, so the supply carries more kVA than kW. Skip either step and the amps you calculate are too small — and cables, breakers and overloads chosen from that number are chosen too small as well. This guide runs the full chain with the same numbers the calculator uses.</p>\n<h2>The formula</h2>\n'''+F('Input power = shaft kW ÷ efficiency   (kW)\nApparent power = input power ÷ power factor   (kVA)\nThree-phase current = input kW × 1000 ÷ (√3 × V × PF)   (A)\nSingle-phase current = input kW × 1000 ÷ (V × PF)   (A)\nLosses = input power − shaft power   (kW)')+'''\n<p>The shaft power is the rated output on the nameplate, in kW. If the nameplate gives horsepower instead, convert first: 1 hp = 0.746 kW, so a 20 hp motor is about 15 kW of shaft power. Efficiency is the nameplate full-load efficiency as a percentage; dividing by it inflates the shaft power to the electrical input, and the difference is the heat the motor rejects. The power factor is also the nameplate full-load value. Voltage is the line voltage for a three-phase motor — 400 V in most of the world — and the √3 belongs there because the three phases share the power. For a single-phase motor there is no √3 and the voltage is the phase voltage, typically 230 V.</p>\n<h2>Worked example</h2>\n<p>A three-phase motor rated 15 kW at 400 V, power factor 0.86, efficiency 91% — the calculator's default example.</p>\n<ul><li>Input power = 15 ÷ 0.91 = 16.48 kW</li><li>Apparent power = 16.48 ÷ 0.86 = 19.17 kVA</li><li>Current = 16.48 × 1000 ÷ (1.732 × 400 × 0.86) = 27.67 A</li><li>Losses = 16.48 − 15 = 1.48 kW of heat</li><li>Shaft power in horsepower = 15 ÷ 0.746 ≈ 20.1 hp</li></ul>\n<p>That is about 1.84 A per shaft kW at this voltage, power factor and efficiency — which is where the workshop rule of roughly 2 A per kW for a 400 V three-phase motor comes from. The rule is only as good as the power factor and efficiency behind it, so treat it as a sanity check on the calculation, not a substitute for it.</p>\n<h2>Second check: a larger motor, and a single-phase one</h2>\n<p>A 55 kW three-phase motor at 400 V, power factor 0.88, efficiency 94%:</p>\n<ul><li>Input power = 55 ÷ 0.94 = 58.51 kW</li><li>Apparent power = 58.51 ÷ 0.88 = 66.49 kVA</li><li>Current = 58.51 × 1000 ÷ (1.732 × 400 × 0.88) = 95.97 A</li><li>Losses = 58.51 − 55 = 3.51 kW</li></ul>\n<p>The bigger motor is more efficient, so each shaft kW costs less current: 95.97 ÷ 55 ≈ 1.74 A/kW, against 1.84 A/kW for the 15 kW motor. Efficiency generally rises with motor size, which is why a single amps-per-kW rule across all sizes misleads at both ends.</p>\n<p>Single-phase removes the √3. A 2.2 kW motor at 230 V, power factor 0.85, efficiency 85%: input = 2.2 ÷ 0.85 = 2.59 kW, and current = 2.59 × 1000 ÷ (230 × 0.85) = 13.24 A. The same 2.2 kW as a three-phase 400 V motor would draw roughly a third of that per line — one reason large motors are three-phase.</p>\n<h2>What efficiency, power factor and voltage change</h2>\n<p>Hold the first example fixed — 15 kW, 400 V — and forget the efficiency, as many quick calculations do: the current comes out 25.18 A instead of 27.67 A. The 2.49 A gap is exactly the 9% the efficiency accounts for, and it is the difference between a cable that runs warm and one that runs hot. Forgetting the power factor is worse: at PF = 1 the same motor appears to draw 23.79 A, nearly 4 A light.</p>\n<p>Vary one input at a time from the base case. Power factor 0.80 instead of 0.86: 29.74 A. Power factor 0.90: 26.44 A. Efficiency 85% instead of 91%: 29.62 A; efficiency 95%: 26.50 A. And if the supply is 380 V rather than 400 V, the same shaft power at the same power factor and efficiency needs 29.12 A — about 5% more, in inverse proportion to the voltage. That last line is why a motor on a sagging supply runs hotter: it pulls more current to do the same work.</p>\n<h2>How to use the result</h2>\n<p>Read the nameplate: shaft kW (or hp), rated voltage, full-load power factor and efficiency. Enter them and read the full load current, the input kW and kVA, and the losses. Use the current as the starting point for cable sizing — then check voltage drop along the run and the installation method, because current alone does not size a cable. Where the nameplate itself prints a full load current, that printed value is the manufacturer's figure for that exact motor; use it for protection settings where your code asks for nameplate current, and use this calculation to check it, to estimate a motor whose plate is unreadable, or to compare candidates before purchase. If your calculated value and the nameplate disagree by more than a few percent, re-check whether you entered shaft kW or input kW, hp or kW, and line or phase voltage.</p>\n<h2>Common mistakes</h2>\n<ul><li>Forgetting efficiency. Shaft kW divided straight into amps understates the current by exactly the efficiency gap — 9% in the first example.</li><li>Entering horsepower as kW. A 20 hp motor is 15 kW at the shaft; entering 20 as kW inflates the current by a third, to about 36.9 A in the first example.</li><li>Using PF = 1. No induction motor runs at unity power factor; the reactive current is real current in the cable.</li><li>Mixing single- and three-phase formulas. The √3 is worth 73% of the answer; check which system the motor is on before choosing the formula.</li><li>Using phase voltage in the three-phase formula. The three-phase formula takes line voltage (400 V), not 230 V.</li><li>Confusing full load current with starting current. Starting current is several times the running current and matters for protection and voltage dip, but it is not what this calculation gives.</li><li>Assuming current scales with load. At half shaft load the current does not halve, because the magnetising current that builds the field is drawn regardless; this calculation is for the full-load point.</li></ul>\n<h2>What this calculation does not cover</h2>\n<p>This is the steady full-load current from nameplate kW, voltage, power factor and efficiency. It does not give starting or locked-rotor current, inrush, or the voltage dip during starting — those come from the motor data sheet and the starting method. It does not set overload or short-circuit protection, which follow your local code and the nameplate current. It does not size the cable: ampacity tables, grouping, ambient temperature and voltage drop still apply. Motors on variable-speed drives draw distorted current and are usually rated by the drive's input current instead. Service factor, altitude and temperature derating, and unbalanced supply all move the real current away from the nameplate arithmetic.</p>\n<p>The numbers above come from the same code as the calculator, so you can check them there. Shaft kW first, divide by efficiency, divide by power factor, mind the √3 — the amps follow.</p>'''),
ar=dict(h1='تيار المحرك عند الحمل الكامل: من الكيلوواط إلى الأمبير',
 title='كيف تحسب تيار المحرك عند الحمل الكامل: من kW إلى أمبير | EngiGrid',
 desc='كيف تحسب تيار محرك عند الحمل الكامل بالأمبير من قدرة عموده بالكيلوواط والجهد ومعامل القدرة والكفاءة، مع مثالين محلولين وكلفة نسيان الكفاءة.',
 card='أمبير الحمل الكامل من قدرة العمود والجهد ومعامل القدرة والكفاءة، مع مثالين.',
 body='''<p>لوحة المحرك تقدّر العمود: 15 kW هي القدرة الميكانيكية التي يسلّمها المحرك، لا القدرة الكهربائية التي يسحبها. وبين العمود والمصدر خطوتا حساب تقرران التيار. أولاً المحرك ليس كامل الكفاءة، فيسحب كيلوواط أكثر مما يسلّم. ثم يسحب تياراً تفاعلياً لبناء مجاله المغناطيسي، فيحمل المصدر kVA أكثر من kW. تخطَّ أي خطوة وسيخرج الأمبير أصغر من الحقيقة — والكابلات والقواطع والحمايات المختارة على ذلك الرقم تُختار أصغر أيضاً. هذا الدليل يمشي بالسلسلة كاملة بنفس أرقام الحاسبة.</p>\n<h2>المعادلة</h2>\n'''+F('Input power = shaft kW ÷ efficiency   (kW)\nApparent power = input power ÷ power factor   (kVA)\nThree-phase current = input kW × 1000 ÷ (√3 × V × PF)   (A)\nSingle-phase current = input kW × 1000 ÷ (V × PF)   (A)\nLosses = input power − shaft power   (kW)')+'''\n<p>قدرة العمود هي الخرج المقنن على اللوحة، بالكيلوواط. إذا أعطت اللوحة القدرة بالحصان بدلاً من ذلك فحوّل أولاً: 1 hp = 0.746 kW، فمحرك 20 hp يعني حوالي 15 kW قدرة عمود. والكفاءة هي كفاءة الحمل الكامل على اللوحة كنسبة مئوية؛ القسمة عليها تضخّم قدرة العمود إلى الدخل الكهربائي، والفرق هو الحرارة التي يطرحها المحرك. ومعامل القدرة أيضاً قيمة الحمل الكامل على اللوحة. والجهد هو جهد الخط لمحرك ثلاثي الطور — 400 V في معظم العالم — و√3 مكانها هناك لأن الأطوار الثلاثة تتقاسم القدرة. أما المحرك أحادي الطور فلا √3 له والجهد هو جهد الطور، عادة 230 V.</p>\n<h2>مثال محلول</h2>\n<p>محرك ثلاثي الطور مقنن 15 kW عند 400 V، معامل قدرة 0.86، كفاءة 91% — مثال الحاسبة الافتراضي.</p>\n<ul><li>قدرة الدخل = 15 ÷ 0.91 = 16.48 kW</li><li>القدرة الظاهرية = 16.48 ÷ 0.86 = 19.17 kVA</li><li>التيار = 16.48 × 1000 ÷ (1.732 × 400 × 0.86) = 27.67 أمبير</li><li>الفواقد = 16.48 − 15 = 1.48 kW حرارة</li><li>قدرة العمود بالحصان = 15 ÷ 0.746 ≈ 20.1 hp</li></ul>\n<p>هذا حوالي 1.84 أمبير لكل kW عمود عند هذا الجهد ومعامل القدرة والكفاءة — ومن هنا تأتي قاعدة الورشة التقريبية: حوالي 2 أمبير لكل kW لمحرك ثلاثي الطور 400 V. القاعدة بجودة معامل القدرة والكفاءة خلفها فقط، فعاملها كفحص سلامة للحساب لا بديلاً عنه.</p>\n<h2>تحقق ثانٍ: محرك أكبر، ومحرك أحادي الطور</h2>\n<p>محرك ثلاثي الطور 55 kW عند 400 V، معامل قدرة 0.88، كفاءة 94%:</p>\n<ul><li>قدرة الدخل = 55 ÷ 0.94 = 58.51 kW</li><li>القدرة الظاهرية = 58.51 ÷ 0.88 = 66.49 kVA</li><li>التيار = 58.51 × 1000 ÷ (1.732 × 400 × 0.88) = 95.97 أمبير</li><li>الفواقد = 58.51 − 55 = 3.51 kW</li></ul>\n<p>المحرك الأكبر أكفأ، فكل kW عمود يكلّف تياراً أقل: 95.97 ÷ 55 ≈ 1.74 أمبير/kW، مقابل 1.84 أمبير/kW لمحرك الـ15 kW. الكفاءة ترتفع عموماً مع حجم المحرك، ولهذا قاعدة أمبير-لكل-kW واحدة لكل الأحجام تضلّل عند الطرفين.</p>\n<p>أحادي الطور يزيل √3. محرك 2.2 kW عند 230 V، معامل قدرة 0.85، كفاءة 85%: الدخل = 2.2 ÷ 0.85 = 2.59 kW، والتيار = 2.59 × 1000 ÷ (230 × 0.85) = 13.24 أمبير. الـ2.2 kW نفسها كمحرك ثلاثي الطور 400 V كانت ستسحب حوالي ثلث ذلك في كل خط — أحد أسباب كون المحركات الكبيرة ثلاثية الطور.</p>\n<h2>ماذا تغيّر الكفاءة ومعامل القدرة والجهد</h2>\n<p>ثبّت المثال الأول — 15 kW، 400 V — وانسَ الكفاءة، كما تفعل حسابات سريعة كثيرة: يخرج التيار 25.18 أمبير بدل 27.67. فجوة الـ2.49 أمبير هي بالضبط الـ9% التي تمثلها الكفاءة، وهي الفرق بين كابل يسخن قليلاً وكابل يسخن كثيراً. ونسيان معامل القدرة أسوأ: عند PF = 1 يبدو المحرك نفسه ساحباً 23.79 أمبير، أخف بحوالي 4 أمبير.</p>\n<p>غيّر مدخلاً واحداً كل مرة عن الحالة الأساسية. معامل قدرة 0.80 بدل 0.86: 29.74 أمبير. معامل قدرة 0.90: 26.44 أمبير. كفاءة 85% بدل 91%: 29.62 أمبير؛ كفاءة 95%: 26.50 أمبير. وإذا كان المصدر 380 V بدل 400 V، احتاجت قدرة العمود نفسها عند معامل القدرة والكفاءة نفسيهما 29.12 أمبير — حوالي 5% أكثر، بتناسب عكسي مع الجهد. هذا السطر الأخير سبب سخونة محرك على مصدر هابط الجهد: يسحب تياراً أكبر لينجز العمل نفسه.</p>\n<h2>كيف تستعمل النتيجة</h2>\n<p>اقرأ اللوحة: kW العمود (أو hp)، الجهد المقنن، معامل قدرة الحمل الكامل والكفاءة. أدخلها واقرأ تيار الحمل الكامل ودخل kW وkVA والفواقد. استعمل التيار نقطة انطلاق لتحجيم الكابل — ثم تحقق من هبوط الجهد على طول المسار ومن طريقة التركيب، لأن التيار وحده لا يحجّم كابلاً. وحيث تطبع اللوحة نفسها تيار حمل كامل، فتلك القيمة المطبوعة هي رقم المصنّع لذلك المحرك بالضبط؛ استعملها لإعدادات الحماية حيث يطلب كودك تيار اللوحة، واستعمل هذا الحساب للتحقق منها، أو لتقدير محرك لوحته غير مقروءة، أو لمقارنة مرشحين قبل الشراء. وإذا اختلف حسابك عن اللوحة بأكثر من بضعة بالمئة، أعد التحقق: هل أدخلت kW العمود أم kW الدخل، hp أم kW، وجهد خط أم جهد طور؟</p>\n<h2>أخطاء شائعة</h2>\n<ul><li>نسيان الكفاءة. قسمة kW العمود مباشرة إلى أمبير تنقّص التيار بمقدار فجوة الكفاءة بالضبط — 9% في المثال الأول.</li><li>إدخال الحصان كأنه kW. محرك 20 hp هو 15 kW عند العمود؛ إدخال 20 كـkW يضخّم التيار بالثلث، إلى حوالي 36.9 أمبير في المثال الأول.</li><li>استعمال PF = 1. لا محرك حثي يعمل بمعامل قدرة واحد؛ التيار التفاعلي تيار حقيقي في الكابل.</li><li>خلط معادلتي أحادي وثلاثي الطور. √3 تساوي 73% من الجواب؛ تحقق على أي نظام يعمل المحرك قبل اختيار المعادلة.</li><li>استعمال جهد الطور في معادلة ثلاثي الطور. معادلة ثلاثي الطور تأخذ جهد الخط (400 V) لا 230 V.</li><li>خلط تيار الحمل الكامل بتيار الإقلاع. تيار الإقلاع أضعاف تيار التشغيل ويهم للحماية وهبوط الجهد، لكنه ليس ما يعطيه هذا الحساب.</li><li>افتراض أن التيار يتناسب مع الحمل. عند نصف حمل العمود لا ينتصف التيار، لأن تيار المغنطة الذي يبني المجال يُسحب على أي حال؛ هذا الحساب لنقطة الحمل الكامل.</li></ul>\n<h2>ما لا يشمله هذا الحساب</h2>\n<p>هذا تيار الحمل الكامل المستقر من kW اللوحة والجهد ومعامل القدرة والكفاءة. لا يعطي تيار الإقلاع أو الدوار المقفل أو تيار الاندفاع أو هبوط الجهد أثناء الإقلاع — تلك من ورقة بيانات المحرك وطريقة الإقلاع. ولا يضبط حماية الحمل الزائد أو القصر، التي تتبع كودك المحلي وتيار اللوحة. ولا يحجّم الكابل: جداول السعة الحرارية والتجميع وحرارة المحيط وهبوط الجهد ما تزال تنطبق. المحركات على مبدلات سرعة تسحب تياراً مشوهاً وتُقدَّر عادة بتيار دخل المبدل بدلاً من ذلك. وعامل الخدمة وتخفيض الارتفاع والحرارة وعدم توازن المصدر كلها تحرّك التيار الحقيقي بعيداً عن حساب اللوحة.</p>\n<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. kW العمود أولاً، اقسم على الكفاءة، اقسم على معامل القدرة، وانتبه لـ√3 — الأمبير يتبع.</p>'''))

ARTICLES['lighting-lux-lumen-method']=dict(tool='/lighting-lux',
en=dict(h1='How many luminaires? Lighting by the lumen method',
 title='How to Calculate Lighting: Luminaires Needed for a Target Lux | EngiGrid',
 desc='How to calculate how many luminaires a room needs for a target lux level with the lumen method — utilisation and maintenance factors, two worked examples, and the half-light mistake.',
 card='Luminaires needed for a target lux, with utilisation and maintenance factors and two examples.',
 body='''<p>Counting luminaires by dividing the room area by a rule of thumb, or by watts per square metre, answers the wrong question. Light is bought in lumens and judged in lux — lumens landing on each square metre of the working plane. Between the lumens printed on the box and the lux on the desk sit two factors that quietly halve the result: only part of the light ever reaches the working plane, and the installation gets dirtier and dimmer with time. The lumen method accounts for both. This guide runs it with the same numbers the calculator uses.</p>\n<h2>The formula</h2>\n'''+F('Lumens needed on the plane = target lux × area   (lm)\nUseful lumens per luminaire = luminaire lumens × UF × MF   (lm)\nNumber of luminaires N = lux × area ÷ (lumens × UF × MF), rounded UP\nActual maintained lux = N × lumens × UF × MF ÷ area   (lx)\nPower density = N × watts ÷ area   (W/m²)')+'''\n<p>One lux is one lumen per square metre, so the target lux times the area is the lumens that must arrive on the working plane — the desk height, typically 0.8 m, not the floor. The luminaire's rated lumens are what leaves the fitting, not what arrives. The utilisation factor (UF) is the fraction that reaches the working plane, directly and by reflection; it comes from the manufacturer's table for the room index and the ceiling/wall/floor reflectances, and for ordinary rooms it sits roughly between 0.4 and 0.8. The maintenance factor (MF) is the fraction still there at the end of the maintenance cycle, after lamp lumen depreciation and dirt on the fitting and room surfaces; 0.8 is a common planning value for a clean indoor space, lower where dust is heavy. Multiply the two and a 3,000 lm fitting at UF 0.6 and MF 0.8 delivers 1,440 useful lumens — less than half its label. That is why the count is rounded up, never to the nearest: rounding down leaves the room below target from day one.</p>\n<p>Commonly used maintained targets to start from — always confirm against your local standard: corridors and circulation about 100 lx, storage and warehouses 150–200 lx, classrooms and general offices 300–500 lx, detailed drawing and inspection work 750 lx and up. The target is a maintained value: the average the room must still hold just before relamping or cleaning, not the brighter value it shows on the first day.</p>\n<h2>Worked example</h2>\n<p>A hall 12 m × 8 m lit to 300 lx with 3,000 lm luminaires of 36 W each, UF 0.6, MF 0.8 — the calculator's default example.</p>\n<ul><li>Area = 12 × 8 = 96 m²</li><li>Lumens needed on the plane = 300 × 96 = 28,800 lm</li><li>Useful lumens per luminaire = 3,000 × 0.6 × 0.8 = 1,440 lm</li><li>N = 28,800 ÷ 1,440 = 20 luminaires exactly</li><li>Actual maintained lux = 20 × 1,440 ÷ 96 = 300 lx</li><li>Power density = 20 × 36 ÷ 96 = 7.5 W/m², total load 720 W</li></ul>\n<p>On the first day, before any depreciation, the same 20 fittings give 20 × 3,000 × 0.6 ÷ 96 = 375 lx. The drop from 375 to the maintained 300 is exactly the maintenance factor at work — the room is designed to still meet its target when it is dirty and the lamps have aged, and it will look brighter than target when new. The fitting's efficacy is 3,000 ÷ 36 ≈ 83 lm/W; the same 3,000 lm from a 24 W fitting (125 lm/W) keeps the count at 20 but drops the density to 5.0 W/m² and the load to 480 W — at 2,000 operating hours a year that is 960 kWh instead of 1,440 kWh, a third saved by efficacy alone.</p>\n<h2>Second check: an office, and the layout rounding</h2>\n<p>An office 6 m × 4 m at 500 lx, luminaires of 3,600 lm and 30 W, UF 0.65, MF 0.8:</p>\n<ul><li>Area = 24 m²; lumens needed = 500 × 24 = 12,000 lm</li><li>Useful lumens per luminaire = 3,600 × 0.65 × 0.8 = 1,872 lm</li><li>N = 12,000 ÷ 1,872 = 6.41 → 7 luminaires</li><li>Actual maintained lux = 7 × 1,872 ÷ 24 = 546 lx</li><li>Power density = 7 × 30 ÷ 24 = 8.75 W/m², total 210 W</li></ul>\n<p>Seven fittings do not lay out on a ceiling grid. A regular 2 × 4 arrangement takes 8, and the room then holds 8 × 1,872 ÷ 24 = 624 lx at 10.0 W/m². That step — calculate the minimum, then round to a symmetric layout and re-check the actual lux — is part of the method, not an afterthought: the lumen method gives an average, and an even grid is what makes the average believable across the room. When you round the layout up, re-run the numbers with the installed count, because the actual lux and the energy bill both move.</p>\n<h2>What UF, MF and the target change</h2>\n<p>Hold the hall fixed — 96 m², 300 lx, 3,000 lm fittings — and vary one input at a time. A dirtier space at MF 0.7: each fitting delivers 1,260 useful lumens, so N rises to 23 and the density to 8.63 W/m². A darker room or a narrower-beam fitting at UF 0.5: N = 24, density 9.0 W/m². A brighter room at UF 0.7: N falls to 18, the actual lux is 315, density 6.75 W/m². Raising the target to 500 lx in the same hall: N = 34, actual 510 lx, density 12.75 W/m² — two thirds more light costs two thirds more fittings, because lux is linear in lumens.</p>\n<p>The expensive mistake is ignoring the two factors altogether. Divide the lumens needed by the box lumens — 28,800 ÷ 3,000 = 9.6 → 10 fittings — and the room actually holds 10 × 1,440 ÷ 96 = 150 lx maintained: half the target, with the fittings already bought and wired. UF and MF together removed 52% of the light before it ever reached a desk. Any method that skips them is not approximate; it is wrong by a factor of two.</p>\n<h2>How to use the result</h2>\n<p>Measure the room, choose the maintained target for the task, and take the luminaire's rated lumens and watts from its data sheet. Get UF from the manufacturer's utilisation table using the room index, RI = L × W ÷ (Hm × (L + W)), where Hm is the mounting height above the working plane — for the 12 × 8 m hall with fittings 2.2 m above the desks, RI = 96 ÷ (2.2 × 20) ≈ 2.18 — together with the surface reflectances. Choose MF for the environment and cleaning regime. Enter them, read the count, then arrange that count (or the next symmetric number) on a grid, keeping the spacing within the fitting's spacing-to-height limit from its data sheet, and re-check the actual lux and W/m² with the installed count. The W/m² figure is your sanity check against energy expectations for the building type, and the total watts feed the lighting load on the distribution board.</p>\n<h2>Common mistakes</h2>\n<ul><li>Dividing by box lumens only. Skipping UF × MF halves the delivered light — 150 lx instead of 300 in the worked example.</li><li>Designing to initial lux. The target is maintained; a room that measures 300 lx on day one falls below it as lamps age and dirt builds.</li><li>Using watts as a proxy for light. Two 36 W fittings can differ by 50% in lumens; the lumen method works in lumens, and watts only enter the density and energy check.</li><li>Rounding the count down or to the nearest. The formula gives a minimum; rounding down guarantees a room below target.</li><li>Guessing UF without the room index and reflectances. UF is a property of the fitting in this room, not of the fitting alone; dark walls and a tall narrow room pull it down.</li><li>Forgetting the layout step. An odd calculated count becomes the next symmetric grid, and the actual lux must be re-checked with the installed number.</li><li>Treating the average as the whole story. The lumen method gives average illuminance only; uniformity, glare and shadows depend on spacing, beam and layout.</li></ul>\n<h2>What this calculation does not cover</h2>\n<p>The lumen method gives the average maintained illuminance over the working plane for a regular array in a rectangular room. It does not give uniformity (the min-to-average ratio), glare ratings, vertical illuminance on walls or racking, daylight contribution, or emergency-lighting levels — those need the fitting's photometric file and a point-by-point or software calculation, and your local standard's limits. It assumes the UF table matches the actual reflectances and that fittings are mounted as the table assumes; indirect, wall-washing and very high-bay schemes need their own treatment. Street and area lighting is a different discipline again, judged on road luminance and spacing rather than room lux. Within its scope, though, the method is exact arithmetic: target times area, divided by what each fitting truly delivers.</p>\n<p>The numbers above come from the same code as the calculator, so you can check them there. Lumens needed, useful lumens per fitting, round up, then check the layout — the lux follows.</p>'''),
ar=dict(h1='كم وحدة إضاءة تحتاج؟ الإضاءة بطريقة اللومن',
 title='كيف تحسب الإضاءة: عدد الوحدات اللازم لمستوى لوكس مستهدف | EngiGrid',
 desc='كيف تحسب عدد وحدات الإضاءة اللازم لغرفة عند مستوى لوكس مستهدف بطريقة اللومن — معاملا الاستغلال والصيانة، ومثالان محلولان، وخطأ نصف الإضاءة.',
 card='عدد وحدات الإضاءة لمستوى لوكس مستهدف، مع معاملَي الاستغلال والصيانة ومثالين.',
 body='''<p>عدّ وحدات الإضاءة بقسمة مساحة الغرفة على قاعدة تقريبية، أو بالواط لكل متر مربع، يجيب عن السؤال الخطأ. الضوء يُشترى باللومن ويُحكم عليه باللوكس — اللومن الواصل إلى كل متر مربع من سطح العمل. وبين اللومن المطبوع على العلبة واللوكس على المكتب عاملان ينقّصان النتيجة بهدوء إلى النصف: جزء فقط من الضوء يصل أصلاً إلى سطح العمل، والتركيب يتسخ ويخفت مع الزمن. طريقة اللومن تحسب العاملين معاً. هذا الدليل يمشي بها بنفس أرقام الحاسبة.</p>\n<h2>المعادلة</h2>\n'''+F('Lumens needed on the plane = target lux × area   (lm)\nUseful lumens per luminaire = luminaire lumens × UF × MF   (lm)\nNumber of luminaires N = lux × area ÷ (lumens × UF × MF), rounded UP\nActual maintained lux = N × lumens × UF × MF ÷ area   (lx)\nPower density = N × watts ÷ area   (W/m²)')+'''\n<p>اللوكس الواحد هو لومن واحد لكل متر مربع، فاللوكس المستهدف مضروباً بالمساحة هو اللومن الذي يجب أن يصل إلى سطح العمل — ارتفاع المكتب، عادة 0.8 م، لا الأرضية. ولومن الوحدة المقنن هو ما يخرج منها، لا ما يصل. معامل الاستغلال (UF) هو الجزء الذي يصل إلى سطح العمل، مباشرة وبالانعكاس؛ يأتي من جدول المصنّع حسب مؤشر الغرفة وانعكاسات السقف والجدران والأرضية، وفي الغرف العادية يقع تقريباً بين 0.4 و0.8. ومعامل الصيانة (MF) هو الجزء الباقي عند نهاية دورة الصيانة، بعد خفوت المصابيح واتساخ الوحدة وأسطح الغرفة؛ 0.8 قيمة تخطيط شائعة لمكان داخلي نظيف، وأقل حيث الغبار ثقيل. اضرب العاملين: وحدة 3,000 لومن عند UF 0.6 وMF 0.8 تسلّم 1,440 لومن نافعاً — أقل من نصف ملصقها. ولهذا يُقرَّب العدد لأعلى دائماً، لا لأقرب عدد: التقريب لأسفل يترك الغرفة تحت المستهدف من اليوم الأول.</p>\n<p>مستهدفات محافظ عليها شائعة الاستعمال كنقطة بداية — أكّدها دائماً مقابل معيارك المحلي: الممرات والحركة حوالي 100 لوكس، التخزين والمستودعات 150–200 لوكس، الصفوف والمكاتب العامة 300–500 لوكس، الرسم الدقيق والفحص 750 لوكس فأكثر. والمستهدف قيمة محافظ عليها: المتوسط الذي يجب أن تبقى الغرفة عنده قبل تغيير المصابيح أو التنظيف مباشرة، لا القيمة الأبهى التي تظهرها في اليوم الأول.</p>\n<h2>مثال محلول</h2>\n<p>قاعة 12 م × 8 م مضاءة إلى 300 لوكس بوحدات 3,000 لومن و36 واط لكلٍّ منها، UF 0.6، MF 0.8 — مثال الحاسبة الافتراضي.</p>\n<ul><li>المساحة = 12 × 8 = 96 م²</li><li>اللومن اللازم على السطح = 300 × 96 = 28,800 لومن</li><li>اللومن النافع لكل وحدة = 3,000 × 0.6 × 0.8 = 1,440 لومن</li><li>العدد N = 28,800 ÷ 1,440 = 20 وحدة بالضبط</li><li>اللوكس المحافظ عليه فعلياً = 20 × 1,440 ÷ 96 = 300 لوكس</li><li>كثافة القدرة = 20 × 36 ÷ 96 = 7.5 W/m²، والحمل الكلي 720 واط</li></ul>\n<p>في اليوم الأول، قبل أي خفوت، تعطي الوحدات العشرون نفسها 20 × 3,000 × 0.6 ÷ 96 = 375 لوكس. والهبوط من 375 إلى الـ300 المحافظ عليها هو عمل معامل الصيانة بالضبط — الغرفة مصممة لتبقى عند مستهدفها وهي متسخة ومصابيحها هرمة، وستبدو أبهى من المستهدف وهي جديدة. كفاءة الوحدة 3,000 ÷ 36 ≈ 83 لومن/واط؛ والـ3,000 لومن نفسها من وحدة 24 واط (125 لومن/واط) تبقي العدد 20 لكنها تهبط بالكثافة إلى 5.0 W/m² وبالحمل إلى 480 واط — عند 2,000 ساعة تشغيل سنوياً هذا 960 kWh بدل 1,440 kWh، ثلث موفَّر بالكفاءة وحدها.</p>\n<h2>تحقق ثانٍ: مكتب، وتقريب التوزيع الشبكي</h2>\n<p>مكتب 6 م × 4 م عند 500 لوكس، وحدات 3,600 لومن و30 واط، UF 0.65، MF 0.8:</p>\n<ul><li>المساحة = 24 م²؛ اللومن اللازم = 500 × 24 = 12,000 لومن</li><li>اللومن النافع لكل وحدة = 3,600 × 0.65 × 0.8 = 1,872 لومن</li><li>العدد N = 12,000 ÷ 1,872 = 6.41 ← 7 وحدات</li><li>اللوكس المحافظ عليه فعلياً = 7 × 1,872 ÷ 24 = 546 لوكس</li><li>كثافة القدرة = 7 × 30 ÷ 24 = 8.75 W/m²، والكلي 210 واط</li></ul>\n<p>سبع وحدات لا تتوزع على شبكة سقف منتظمة. ترتيب 2 × 4 منتظم يأخذ 8، فتمسك الغرفة عندها 8 × 1,872 ÷ 24 = 624 لوكس عند 10.0 W/m². هذه الخطوة — احسب الحد الأدنى، ثم قرّب إلى توزيع متماثل وأعد التحقق من اللوكس الفعلي — جزء من الطريقة لا فكرة لاحقة: طريقة اللومن تعطي متوسطاً، والشبكة المنتظمة هي ما يجعل المتوسط قابلاً للتصديق في كل الغرفة. وحين تقرّب التوزيع لأعلى، أعد تشغيل الأرقام بالعدد المركَّب، لأن اللوكس الفعلي وفاتورة الطاقة يتحركان معاً.</p>\n<h2>ماذا يغيّر UF وMF والمستهدف</h2>\n<p>ثبّت القاعة — 96 م²، 300 لوكس، وحدات 3,000 لومن — وغيّر مدخلاً واحداً كل مرة. مكان أغبر عند MF 0.7: كل وحدة تسلّم 1,260 لومن نافعاً، فيرتفع العدد إلى 23 والكثافة إلى 8.63 W/m². غرفة أدكن أو وحدة أضيق شعاعاً عند UF 0.5: العدد 24 والكثافة 9.0 W/m². غرفة أفتح عند UF 0.7: يهبط العدد إلى 18، واللوكس الفعلي 315، والكثافة 6.75 W/m². ورفع المستهدف إلى 500 لوكس في القاعة نفسها: العدد 34، الفعلي 510 لوكس، الكثافة 12.75 W/m² — ضوء أكثر بالثلثين يكلّف وحدات أكثر بالثلثين، لأن اللوكس خطي في اللومن.</p>\n<p>الخطأ المكلف هو تجاهل العاملين كلياً. اقسم اللومن اللازم على لومن العلبة — 28,800 ÷ 3,000 = 9.6 ← 10 وحدات — فتمسك الغرفة فعلياً 10 × 1,440 ÷ 96 = 150 لوكس محافظاً عليها: نصف المستهدف، والوحدات مشتراة وموصلة أصلاً. UF وMF معاً أزالا 52% من الضوء قبل أن يصل إلى أي مكتب. أي طريقة تتخطاهما ليست تقريبية؛ إنها خطأ بعامل اثنين.</p>\n<h2>كيف تستعمل النتيجة</h2>\n<p>قِس الغرفة، واختر المستهدف المحافظ عليه للمهمة، وخذ لومن الوحدة المقنن وواطها من ورقة بياناتها. خذ UF من جدول استغلال المصنّع باستعمال مؤشر الغرفة RI = L × W ÷ (Hm × (L + W))، حيث Hm ارتفاع التركيب فوق سطح العمل — لقاعة 12 × 8 م بوحدات على 2.2 م فوق المكاتب: RI = 96 ÷ (2.2 × 20) ≈ 2.18 — مع انعكاسات الأسطح. واختر MF للبيئة ونظام التنظيف. أدخلها واقرأ العدد، ثم رتّب ذلك العدد (أو العدد المتماثل التالي) على شبكة، مبقياً التباعد ضمن حد نسبة التباعد إلى الارتفاع من ورقة بيانات الوحدة، وأعد التحقق من اللوكس الفعلي وW/m² بالعدد المركَّب. رقم W/m² هو فحص سلامة مقابل توقعات الطاقة لنوع المبنى، والواط الكلي يغذّي حمل الإضاءة على لوحة التوزيع.</p>\n<h2>أخطاء شائعة</h2>\n<ul><li>القسمة على لومن العلبة فقط. تخطي UF × MF ينصّف الضوء المسلَّم — 150 لوكس بدل 300 في المثال المحلول.</li><li>التصميم على اللوكس الابتدائي. المستهدف محافظ عليه؛ غرفة تقيس 300 لوكس في اليوم الأول تهبط تحتها مع هرم المصابيح وتراكم الوسخ.</li><li>استعمال الواط بديلاً عن الضوء. وحدتان 36 واط قد تختلفان 50% باللومن؛ طريقة اللومن تعمل باللومن، والواط يدخل فقط في فحص الكثافة والطاقة.</li><li>تقريب العدد لأسفل أو لأقرب عدد. المعادلة تعطي حداً أدنى؛ التقريب لأسفل يضمن غرفة تحت المستهدف.</li><li>تخمين UF دون مؤشر الغرفة والانعكاسات. UF خاصية الوحدة في هذه الغرفة، لا الوحدة وحدها؛ الجدران الداكنة والغرفة الطويلة الضيقة تهبطان به.</li><li>نسيان خطوة التوزيع. العدد المحسوب الفردي يصبح الشبكة المتماثلة التالية، واللوكس الفعلي يجب إعادة التحقق منه بالعدد المركَّب.</li><li>معاملة المتوسط كأنه القصة كلها. طريقة اللومن تعطي الاستضاءة المتوسطة فقط؛ التجانس والبهر والظلال تعتمد على التباعد والشعاع والتوزيع.</li></ul>\n<h2>ما لا يشمله هذا الحساب</h2>\n<p>طريقة اللومن تعطي متوسط الاستضاءة المحافظ عليها على سطح العمل لمصفوفة منتظمة في غرفة مستطيلة. لا تعطي التجانس (نسبة الأدنى إلى المتوسط) ولا درجات البهر ولا الاستضاءة العمودية على الجدران أو الرفوف ولا مساهمة ضوء النهار ولا مستويات إضاءة الطوارئ — تلك تحتاج ملف الوحدة الفوتومتري وحساباً نقطة-بنقطة أو ببرنامج، وحدود معيارك المحلي. وتفترض أن جدول UF يطابق الانعكاسات الفعلية وأن الوحدات مركبة كما يفترض الجدول؛ المخططات غير المباشرة وغسل الجدران والأسقف العالية جداً تحتاج معالجتها الخاصة. وإضاءة الشوارع والساحات تخصص مختلف مجدداً، يُحكم عليها بنصوع الطريق والتباعد لا بلوكس الغرفة. لكن ضمن نطاقها، الطريقة حساب دقيق: المستهدف مضروباً بالمساحة، مقسوماً على ما تسلّمه كل وحدة فعلاً.</p>\n<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. اللومن اللازم، اللومن النافع لكل وحدة، قرّب لأعلى، ثم تحقق من التوزيع — اللوكس يتبع.</p>'''))

ARTICLES['fan-laws-speed-power']=dict(tool='/fan-laws',
en=dict(h1='Fan laws: why 20% more speed costs 73% more power',
 title='Fan Laws: Flow, Pressure and Power When Fan Speed Changes | EngiGrid',
 desc='The fan laws (affinity laws) with two worked examples: flow follows speed, pressure its square, power its cube — plus the motor-overload check and when the cube law overstates savings.',
 card='Flow, pressure and power at a new fan speed, with the cube law and two worked examples.',
 body='''<p>Change a fan's speed by a fifth and its power does not change by a fifth — it changes by almost three quarters. That single fact explains both why variable-speed drives save so much energy and why a casually changed pulley can overload a motor. The fan laws (affinity laws) predict the new operating point of the same fan at a new speed, and this guide runs them with the same numbers the calculator uses.</p>
<h2>The formula</h2>
'''+F('Speed ratio r = n2 / n1\nFlow Q2 = Q1 x r\nPressure dp2 = dp1 x r^2\nShaft power P2 = P1 x r^3')+'''
<p>Flow follows the speed ratio itself, pressure its square, and shaft power its cube. The cube is not a separate rule: air power is flow times pressure (Pa x m³/s = W), so power inherits one power of speed from the flow and two from the pressure. The laws compare the same fan, with the same impeller, at the same air density, moving along the same system curve — the duct system's resistance, which for friction-dominated systems grows with the square of flow. Fan efficiency is assumed roughly unchanged between the two points, which holds well for moderate speed changes around the duty point.</p>
<p>Pressure here must be consistent: fan total pressure in and total pressure out, or static in and static out. Mixing the two is the fastest way to a wrong answer. Power is shaft power — what the motor must deliver at its shaft. Electrical input is shaft power divided by motor (and drive) efficiency, so it scales by the same cube only while those efficiencies stay put.</p>
<h2>Worked example: speeding up</h2>
<p>A fan moves 10,000 m³/h at 500 Pa and draws 2.2 kW of shaft power at 1,450 rpm — the calculator's default example. The pulleys are changed to run it at 1,740 rpm:</p>
<ul><li>Speed ratio r = 1,740 / 1,450 = 1.2</li><li>Flow Q2 = 10,000 x 1.2 = 12,000 m³/h (+20%)</li><li>Pressure dp2 = 500 x 1.2^2 = 500 x 1.44 = 720 Pa (+44%)</li><li>Shaft power P2 = 2.2 x 1.2^3 = 2.2 x 1.728 = 3.80 kW (+72.8%)</li></ul>
<p>Check it through air power: at the first point the air receives 10,000/3,600 x 500 = 1,389 W, so fan efficiency is 1,389 / 2,200 = 63.1%. At the new point the air receives 12,000/3,600 x 720 = 2,400 W, and 2,400 / 3,802 = 63.1% again — the laws preserve efficiency, which is exactly their assumption. Now the motor check that the cube law forces on you: the shaft now needs 3.80 kW. A motor rated 3 kW at the shaft would run at 127% of rating — overloaded, hot, and tripping or ageing fast. The electrical input at a 90% motor efficiency rises from 2.44 kW to 4.22 kW. Twenty percent more air cost 73% more power and a motor one size up; that is the real price of the pulley change, known before anyone picks up a spanner.</p>
<h2>Second check: slowing down, where the money is</h2>
<p>Run the same fan down to 1,160 rpm instead — r = 0.8:</p>
<ul><li>Flow Q2 = 10,000 x 0.8 = 8,000 m³/h (-20%)</li><li>Pressure dp2 = 500 x 0.64 = 320 Pa (-36%)</li><li>Shaft power P2 = 2.2 x 0.512 = 1.13 kW (51.2% of full speed)</li></ul>
<p>Giving up 20% of the air halves the power. Over 4,000 operating hours a year, shaft energy falls from 8,800 kWh to 4,506 kWh — 4,294 kWh saved, 48.8%. This is the entire economic case for speed control over damper control: a damper at full speed still pays for pressure it then throws away across a blade, while slowing the fan never creates that pressure in the first place. The honest caveat: the 51.2% is shaft power. Electrical saving is a little smaller in practice, because motor and drive efficiency usually dip at part load — the saving stays large, just not exactly cubic at the meter.</p>
<h2>What a small speed change really does</h2>
<p>Hold the fan fixed and vary only speed. At +10% (1,595 rpm): flow 11,000 m³/h, pressure 605 Pa, power 2.93 kW — a tenth more speed costs a third more power. At -10% (1,305 rpm): flow 9,000, pressure 405 Pa, power 1.60 kW, down 27.1%. At double speed the arithmetic turns brutal: 20,000 m³/h at 2,000 Pa needs 17.6 kW, eight times the power for twice the air. Nobody doubles a fan's speed by accident, but plenty of motors have been overloaded by a confident 20%.</p>
<p>The laws also run backwards, which is how you set a speed. Need 11,000 m³/h from this fan? The required ratio is 11,000 / 10,000 = 1.1, so n2 = 1,595 rpm — and you already know the pressure (605 Pa) and power (2.93 kW) that come with it. Need 720 Pa instead? The ratio is the square root of 720 / 500 = 1.2, so 1,740 rpm. Flow targets divide; pressure targets take a square root; power then follows by the cube, and the motor check is never optional.</p>
<h2>How to use the result</h2>
<p>Start from a measured or manufacturer duty point — flow, pressure and shaft power at a known speed — not from the motor nameplate, which states what the motor can deliver, not what the fan absorbs. Enter the target speed (for a belt drive, fan speed = motor speed x driver pulley diameter / driven pulley diameter; changing either pulley changes the ratio). Read the new flow, pressure and shaft power, then check the motor: its rated shaft output must exceed the new shaft power with your usual margin, and its current at the new load is what the cable and protection see. If the goal is energy, compare hours at each speed, not just kilowatts: energy is power times hours, and a fan that runs 6,000 hours a year at 80% speed beats a fan that runs 2,000 hours at full speed on every line of the bill.</p>
<h2>Common mistakes</h2>
<ul><li>Scaling power linearly. +20% speed is +72.8% power, not +20%; the cube is the whole story.</li><li>Forgetting the motor check. The laws give shaft power; a motor sized for the old point can be silently overloaded at the new one.</li><li>Mixing pressure types. Total pressure in with static pressure out (or the reverse) breaks the square law's meaning.</li><li>Applying the laws to a different fan or a changed system. New impeller, new ducts, clogged filters or a moved damper all draw a new system curve — the comparison point is gone.</li><li>Ignoring a fixed pressure component. If the system must hold a set pressure regardless of flow (a pressurised space, a fixed terminal setpoint), that part does not fall with the square of flow, and the real saving is smaller than the cube promises.</li><li>Forgetting density. The laws assume the same air density. Hot or high-altitude air is lighter: volume flow at a given speed is unchanged, but pressure and power scale with the density ratio — correct both before sizing anything.</li><li>Confusing fan speed with motor speed on a belt drive. The ratio belongs to the fan shaft; a 1,450 rpm motor behind pulleys may turn the fan at 960 rpm.</li></ul>
<h2>What this calculation does not cover</h2>
<p>The fan laws predict a new duty point for the same fan on the same system; they do not select a fan, draw its curve, or find where fan and system curves cross — that needs the manufacturer's curve and the system resistance calculation. They assume efficiency stays near its duty-point value, so large speed excursions, operation far from the best-efficiency point, stall or surge regions, and noise (which rises steeply with speed) all need the curve, not the ratio. Diameter changes follow their own set of laws and are not covered here. Within its scope, though, the method is exact arithmetic: one ratio, three powers of it, and a motor check.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. Ratio first, then flow, pressure and the cube — and always ask what the motor thinks.</p>'''),
ar=dict(h1='قوانين المروحة: لماذا تكلّف زيادة السرعة 20% قدرةً أكثر بـ73%',
 title='قوانين المروحة: التدفق والضاغط والقدرة عند تغيير السرعة | EngiGrid',
 desc='قوانين المروحة (قوانين التشابه) بمثالين محلولين: التدفق يتبع السرعة والضاغط مربعها والقدرة تكعيبها — مع فحص تحميل المحرك ومتى يبالغ قانون التكعيب بالتوفير.',
 card='التدفق والضاغط والقدرة عند سرعة مروحة جديدة، مع قانون التكعيب ومثالين محلولين.',
 body='''<p>غيّر سرعة مروحة بمقدار الخُمس، فلن تتغير قدرتها بمقدار الخُمس — بل بثلاثة أرباع تقريباً. هذه الحقيقة الواحدة تفسّر لماذا توفّر محركات السرعة المتغيرة كل هذه الطاقة، ولماذا قد يُحمِّل تغيير بكرة على عجل محركاً فوق طاقته. قوانين المروحة (قوانين التشابه) تتنبأ بنقطة التشغيل الجديدة لنفس المروحة عند سرعة جديدة، وهذا الدليل يمشي بها بنفس أرقام الحاسبة.</p>
<h2>المعادلة</h2>
'''+F('Speed ratio r = n2 / n1\nFlow Q2 = Q1 x r\nPressure dp2 = dp1 x r^2\nShaft power P2 = P1 x r^3')+'''
<p>حيث r نسبة السرعة وQ التدفق وdp الضاغط وP قدرة العمود. التدفق يتبع نسبة السرعة نفسها، والضاغط مربعها، وقدرة العمود تكعيبها. والتكعيب ليس قاعدة منفصلة: قدرة الهواء هي التدفق مضروباً بالضاغط (Pa × م³/ثا = واط)، فترث القدرة أساً واحداً للسرعة من التدفق وأسّين من الضاغط. والقوانين تقارن نفس المروحة، بنفس الدولاب، وعند نفس كثافة الهواء، متحركة على نفس منحنى النظام — مقاومة شبكة الدكتات، التي تنمو في الأنظمة المحكومة بالاحتكاك مع مربع التدفق. وكفاءة المروحة مفترضة ثابتة تقريباً بين النقطتين، وهو افتراض يصح جيداً لتغيرات سرعة معتدلة حول نقطة التشغيل.</p>
<p>الضاغط هنا يجب أن يكون متسقاً: ضاغط كلي دخولاً وكلي خروجاً، أو ساكن دخولاً وساكن خروجاً. الخلط بينهما أسرع طريق لجواب خاطئ. والقدرة هي قدرة العمود — ما يجب أن يسلّمه المحرك عند عموده. الدخل الكهربائي هو قدرة العمود مقسومة على كفاءة المحرك (والإدارة)، فلا يتكعّب بنفس النسبة إلا ما دامت تلك الكفاءات ثابتة.</p>
<h2>مثال محلول: رفع السرعة</h2>
<p>مروحة تنقل 10,000 م³/سا عند 500 Pa وتسحب 2.2 kW قدرة عمود عند 1,450 لفة/د — مثال الحاسبة الافتراضي. تُغيَّر البكرات لتشغيلها عند 1,740 لفة/د:</p>
<ul><li>نسبة السرعة r = 1,740 ÷ 1,450 = 1.2</li><li>التدفق Q2 = 10,000 × 1.2 = 12,000 م³/سا (+20%)</li><li>الضاغط dp2 = 500 × 1.2² = 500 × 1.44 = 720 Pa (+44%)</li><li>قدرة العمود P2 = 2.2 × 1.2³ = 2.2 × 1.728 = 3.80 kW (+72.8%)</li></ul>
<p>تحقق عبر قدرة الهواء: عند النقطة الأولى يستلم الهواء 10,000÷3,600 × 500 = 1,389 واط، فكفاءة المروحة 1,389 ÷ 2,200 = 63.1%. وعند النقطة الجديدة يستلم 12,000÷3,600 × 720 = 2,400 واط، و2,400 ÷ 3,802 = 63.1% مجدداً — القوانين تحفظ الكفاءة، وهذا افتراضها بالضبط. والآن فحص المحرك الذي يفرضه قانون التكعيب: العمود يحتاج الآن 3.80 kW. محرك مقنن 3 kW عند العمود سيعمل عند 127% من مقننه — محمَّل فوق طاقته، ساخن، يفصل أو يهرم سريعاً. والدخل الكهربائي عند كفاءة محرك 90% يرتفع من 2.44 kW إلى 4.22 kW. عشرون بالمئة هواء أكثر كلّفت 73% قدرة أكثر ومحركاً أكبر بمقاس — هذا هو الثمن الحقيقي لتغيير البكرة، معروفاً قبل أن يمسك أحد مفتاحاً.</p>
<h2>فحص ثانٍ: خفض السرعة، حيث المال</h2>
<p>شغّل نفس المروحة نزولاً إلى 1,160 لفة/د — r = 0.8:</p>
<ul><li>التدفق Q2 = 10,000 × 0.8 = 8,000 م³/سا (−20%)</li><li>الضاغط dp2 = 500 × 0.64 = 320 Pa (−36%)</li><li>قدرة العمود P2 = 2.2 × 0.512 = 1.13 kW (51.2% من السرعة الكاملة)</li></ul>
<p>التنازل عن 20% من الهواء ينقّص القدرة إلى النصف. وعلى 4,000 ساعة تشغيل سنوياً تهبط طاقة العمود من 8,800 kWh إلى 4,506 kWh — توفير 4,294 kWh، أي 48.8%. هذه هي الحجة الاقتصادية الكاملة للتحكم بالسرعة بدل التحكم بالدامبر: الدامبر عند سرعة كاملة يدفع ثمن ضاغط ثم يرميه عبر شفرة، بينما إبطاء المروحة لا يخلق ذلك الضاغط أصلاً. والتحفظ الصادق: الـ51.2% هي قدرة عمود. التوفير الكهربائي أصغر قليلاً عملياً، لأن كفاءة المحرك والإدارة تهبط عادة عند الحمل الجزئي — يبقى التوفير كبيراً، لكنه ليس تكعيبياً تماماً عند العداد.</p>
<h2>ماذا يفعل تغيّر صغير بالسرعة فعلاً</h2>
<p>ثبّت المروحة وغيّر السرعة فقط. عند +10% (1,595 لفة/د): التدفق 11,000 م³/سا والضاغط 605 Pa والقدرة 2.93 kW — عُشر سرعة أكثر يكلّف ثلث قدرة أكثر. وعند −10% (1,305 لفة/د): التدفق 9,000 والضاغط 405 Pa والقدرة 1.60 kW، نزولاً 27.1%. وعند مضاعفة السرعة يصير الحساب قاسياً: 20,000 م³/سا عند 2,000 Pa تحتاج 17.6 kW، ثمانية أضعاف القدرة لضعفَي الهواء. لا أحد يضاعف سرعة مروحة بالصدفة، لكن محركات كثيرة حُمّلت فوق طاقتها بزيادة واثقة مقدارها 20%.</p>
<p>والقوانين تعمل عكسياً أيضاً، وهكذا تُضبط السرعة. تحتاج 11,000 م³/سا من هذه المروحة؟ النسبة اللازمة 11,000 ÷ 10,000 = 1.1، فـn2 = 1,595 لفة/د — وتعرف سلفاً الضاغط (605 Pa) والقدرة (2.93 kW) المرافقين. تحتاج 720 Pa بدلاً من ذلك؟ النسبة هي الجذر التربيعي لـ720 ÷ 500 = 1.2، فالسرعة 1,740 لفة/د. أهداف التدفق تُقسم، وأهداف الضاغط تأخذ جذراً تربيعياً، والقدرة تتبع بالتكعيب، وفحص المحرك ليس اختيارياً أبداً.</p>
<h2>كيف تستخدم النتيجة</h2>
<p>ابدأ من نقطة تشغيل مقاسة أو من الصانع — تدفق وضاغط وقدرة عمود عند سرعة معروفة — لا من لوحة المحرك، التي تقول ما يستطيع المحرك تسليمه، لا ما تمتصه المروحة. أدخل السرعة المستهدفة (لإدارة سير: سرعة المروحة = سرعة المحرك × قطر بكرة الإدارة ÷ قطر البكرة المدارة؛ تغيير أيٍّ منهما يغيّر النسبة). اقرأ التدفق والضاغط وقدرة العمود الجديدة، ثم افحص المحرك: خرجه المقنن عند العمود يجب أن يفوق قدرة العمود الجديدة بهامشك المعتاد، وتياره عند الحمل الجديد هو ما يراه الكابل والحماية. وإذا كان الهدف الطاقة، قارن الساعات عند كل سرعة لا الكيلوواط فقط: الطاقة هي القدرة مضروبة بالساعات، ومروحة تعمل 6,000 ساعة سنوياً عند 80% سرعة تتفوق على مروحة تعمل 2,000 ساعة بسرعة كاملة في كل سطر من الفاتورة.</p>
<h2>أخطاء شائعة</h2>
<ul><li>تقييس القدرة خطياً. +20% سرعة تعني +72.8% قدرة، لا +20%؛ التكعيب هو القصة كلها.</li><li>نسيان فحص المحرك. القوانين تعطي قدرة العمود؛ محرك مقاس للنقطة القديمة قد يُحمَّل بصمت فوق طاقته عند الجديدة.</li><li>خلط أنواع الضاغط. كلي دخولاً مع ساكن خروجاً (أو العكس) يكسر معنى قانون التربيع.</li><li>تطبيق القوانين على مروحة مختلفة أو نظام متغير. دولاب جديد أو دكتات جديدة أو فلاتر مسدودة أو دامبر متحرك — كلها ترسم منحنى نظام جديداً، ونقطة المقارنة ذهبت.</li><li>تجاهل مكوّن ضاغط ثابت. إذا وجب على النظام حفظ ضاغط مضبوط مهما كان التدفق (حيز مضغوط، قيمة مضبوطة ثابتة عند الطرف)، فذلك الجزء لا يهبط مع مربع التدفق، والتوفير الحقيقي أصغر مما يعد به التكعيب.</li><li>نسيان الكثافة. القوانين تفترض نفس كثافة الهواء. الهواء الساخن أو على ارتفاع أخف: التدفق الحجمي عند سرعة معينة لا يتغير، لكن الضاغط والقدرة يتقيّسان بنسبة الكثافة — صحّح الاثنين قبل مقاس أي شيء.</li><li>الخلط بين سرعة المروحة وسرعة المحرك في إدارة السير. النسبة تخص عمود المروحة؛ محرك 1,450 لفة/د خلف بكرات قد يدير المروحة عند 960 لفة/د.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>قوانين المروحة تتنبأ بنقطة تشغيل جديدة لنفس المروحة على نفس النظام؛ لا تختار مروحة ولا ترسم منحنىها ولا تجد أين يتقاطع منحنى المروحة مع منحنى النظام — ذلك يحتاج منحنى الصانع وحساب مقاومة النظام. وتفترض بقاء الكفاءة قرب قيمتها عند نقطة التشغيل، فالانحرافات الكبيرة بالسرعة والعمل بعيداً عن نقطة أفضل كفاءة ومناطق الانهيار أو التموج والضجيج (الذي يرتفع بشدة مع السرعة) كلها تحتاج المنحنى لا النسبة. وتغيّرات القطر لها قوانينها الخاصة ولا يشملها هذا الحساب. لكن ضمن نطاقها، الطريقة حساب دقيق: نسبة واحدة، وثلاثة أسس لها، وفحص محرك.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. النسبة أولاً، ثم التدفق والضاغط والتكعيب — واسأل دائماً ما رأي المحرك.</p>'''))

ARTICLES['conduit-fill-how-many-wires']=dict(tool='/conduit-fill',
en=dict(h1='Conduit fill: how many wires fit, and how full is too full?',
 title='Conduit Fill Calculator Guide: Fill Percentage and Maximum Wires | EngiGrid',
 desc='How to calculate conduit fill percentage from conduit internal diameter and insulated conductor diameter, with worked examples showing why six wires fit a 25 conduit easily but sit at the limit in a 20.',
 card='Fill percentage and maximum conductor count from internal diameter and wire diameter, with two examples.',
 body='''<p>Conduit fill is an area ratio, not a diameter ratio. A conduit size is a nominal outside size; what decides how many wires fit is the internal diameter, and what each wire takes is the area of its insulated outside diameter — insulation included. Compare diameters and you understate the crowding; compare the copper cross-section printed on the cable and you understate it fivefold. This guide runs the area method with the same numbers the calculator uses.</p>
<h2>The formula</h2>
'''+F('Conduit area Ac = π × ID² ÷ 4   (mm²)\nOne conductor area Ak = π × d² ÷ 4   (mm²)\nFill % = n × Ak ÷ Ac × 100\nMax conductors = floor(limit% ÷ 100 × Ac ÷ Ak)')+'''
<p>ID is the conduit's internal diameter. The calculator uses the usual IEC heavy-gauge series: size 20 → 16.1 mm, 25 → 21.4 mm, 32 → 27.4 mm, 40 → 35.4 mm, 50 → 44.0 mm, 63 → 55.4 mm, 75 → 66.9 mm. The d is each conductor's overall outside diameter including insulation, from the cable data sheet — for a multicore or armoured cable, use the whole cable's outside diameter as a single d. It is never the copper cross-section in mm²: a 2.5 mm² conductor is roughly 4 mm across once insulated, and the area that matters is π × 4² ÷ 4 = 12.57 mm², not 2.5.</p>
<p>The limit is an input, because codes set it and your local code governs. A familiar set of values (NEC Chapter 9, Table 1) is 53% for one conductor, 31% for two, and 40% for more than two. The two-conductor value is lower for a geometric reason: two equal circles side by side in a tube jam against each other and the wall, so two wires need more room than their area alone suggests. Use the limit your code prescribes for the count you have; the calculator takes it as a percentage you enter.</p>
<h2>Worked example</h2>
<p>Six conductors of 4.0 mm outside diameter in a 25 conduit, limit 40%:</p>
<ul><li>Conduit area Ac = π × 21.4² ÷ 4 = 359.68 mm²</li><li>One conductor Ak = π × 4.0² ÷ 4 = 12.57 mm²</li><li>Conductors area = 6 × 12.57 = 75.40 mm²</li><li>Fill = 75.40 ÷ 359.68 × 100 = 20.96%</li><li>Max at 40% = floor(0.40 × 359.68 ÷ 12.57) = 11 conductors, so 5 are spare</li></ul>
<p>The eleventh conductor takes the fill to 38.43%; a twelfth would reach 41.93% and break the limit — which is why the maximum is rounded down, never to the nearest. For a second reading of the same arithmetic, the calculator's default example puts four 4.5 mm conductors in this conduit: 63.6 mm² used, 17.7% fill, up to 9 at 40%, 5 spare.</p>
<h2>Second check: the same six wires in a 20 conduit</h2>
<p>Keep the wires, drop one conduit size. A 20 conduit has ID 16.1 mm, so Ac = π × 16.1² ÷ 4 = 203.58 mm²:</p>
<ul><li>Fill = 75.40 ÷ 203.58 × 100 = 37.03%</li><li>Max at 40% = floor(0.40 × 203.58 ÷ 12.57) = 6 conductors, spare 0</li><li>A seventh conductor: 87.96 ÷ 203.58 × 100 = 43.21% — over the limit</li></ul>
<p>The same six wires went from a comfortable 21% to the edge of the limit, because conduit area follows the square of the diameter: 21.4 mm against 16.1 mm is 33% more diameter but 77% more area. Run the calculation backwards and the requirement is just as clear: six 4 mm conductors at 40% need Ac ≥ 75.40 ÷ 0.40 = 188.50 mm², an internal diameter of at least 15.49 mm. The 20 conduit's 16.1 mm passes on area alone — with nothing left for a future circuit, a thicker-insulated replacement cable, or an easier pull.</p>
<h2>What conductor size and mixing change</h2>
<p>Hold the 25 conduit and the count of six, and change only the wire. At 5.0 mm outside diameter each conductor is 19.63 mm², the six use 117.81 mm², fill rises to 32.75%, and the maximum at 40% falls to 7. A 25% thicker wire has 56% more area (5² ÷ 4²), which is why a change of cable type — a thicker insulation, a screened pair — can quietly consume a conduit that looked half empty.</p>
<p>Mixed sizes add by area. Three 4 mm and three 5 mm conductors in the 25 conduit: 3 × 12.57 + 3 × 19.63 = 96.60 mm², a fill of 26.86%. The calculator takes one diameter at a time, so for a mixed run either add the areas by hand as here, or run the largest diameter for all and treat the result as a safe upper bound. And the size jump works the other way too: the original six 4 mm wires in a 32 conduit (ID 27.4 mm, 589.65 mm²) sit at 12.79% fill with room for 18 — one nominal size up nearly halves the fill, which is often the cheapest spare capacity you will ever buy.</p>
<h2>How to use the result</h2>
<p>Count every conductor that will be in the conduit, including the neutral and the protective earth where your code counts them. Take each conductor's outside diameter from its data sheet — overall diameter for multicore and armoured cables — and the conduit's internal diameter for its actual type and gauge, since the same nominal size varies between conduit systems. Enter the limit your code sets for that conductor count, and read the fill, the maximum, and the spare. Then judge the spare as a decision, not a leftover: a conduit at its limit today accepts no future circuit and pulls hard today. Passing the fill check is necessary, not sufficient — bends, pulling tension and the heating of grouped conductors are separate checks, below.</p>
<h2>Common mistakes</h2>
<ul><li>Entering the copper cross-section. Six 2.5 mm² conductors entered as 2.5 mm² of area give 15 ÷ 359.68 = 4.17% in a 25 conduit — false comfort against the true 20.96% from their 4 mm insulated diameter.</li><li>Using the nominal size as the internal diameter. A "25" conduit at ID 25 mm would hold 490.87 mm² and apparently fit 15 of the 4 mm wires; its real 21.4 mm bore holds 359.68 mm² and fits 11.</li><li>Comparing diameters instead of areas. Six 4 mm wires have diameters summing to 24 mm, which sounds impossible in a 21.4 mm bore — yet they occupy only 21% of its area. Circles pack by area, not by added diameters.</li><li>Forgetting the neutral or earth. Every conductor in the tube occupies area, whether or not it carries load current.</li><li>Rounding the maximum up. The maximum is a floor: the next whole conductor is the one that breaks the limit, as the twelfth wire does above.</li><li>Treating a fill pass as a pulling pass. Fill says nothing about bend radius, pull length, or three conductors wedging when the bore is roughly three times the wire diameter.</li></ul>
<h2>What this calculation does not cover</h2>
<p>Fill is a cross-section check at one point of the run. It does not check whether the cable can actually be pulled: bend count and radius, pull tension and sidewall pressure, and the jam that three equal conductors can form in a bore about three times their diameter all need their own assessment, and long or bent runs argue for a larger conduit than fill alone demands. It does not check heating: conductors grouped in a conduit derate each other's current-carrying capacity, which is a separate code table. Internal diameters vary by conduit type, material and manufacturer — the IEC heavy-gauge values here are a planning basis, and the data sheet of the conduit you install governs. Flat and oval cables, and factor-based systems such as the cable factors used in some national wiring rules, follow their own tables rather than this area ratio.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. Internal diameter squared, insulated diameter squared, areas compared, maximum rounded down — the fit follows.</p>'''),
ar=dict(h1='امتلاء الماسورة: كم سلكاً تتسع، ومتى تصبح ممتلئة أكثر من اللازم؟',
 title='دليل حساب امتلاء الماسورة الكهربائية: النسبة والعدد الأقصى للأسلاك | EngiGrid',
 desc='كيف تحسب نسبة امتلاء الماسورة الكهربائية من قطرها الداخلي وقطر الموصل المعزول، مع أمثلة محلولة تبين لماذا تتسع ماسورة 25 لستة أسلاك بسهولة بينما تقف عند الحد في ماسورة 20.',
 card='نسبة الامتلاء والعدد الأقصى للموصلات من القطر الداخلي وقطر السلك، مع مثالين.',
 body='''<p>امتلاء الماسورة نسبة مساحات، لا نسبة أقطار. مقاس الماسورة مقاس خارجي اسمي؛ وما يقرر كم سلكاً تتسع هو قطرها الداخلي، وما يأخذه كل سلك هو مساحة قطره الخارجي المعزول — العزل مشمولاً. قارن الأقطار وستقلل الازدحام؛ وقارن مقطع النحاس المطبوع على الكابل وستقلله خمسة أضعاف. هذا الدليل يمشي بطريقة المساحات بنفس أرقام الحاسبة.</p>
<h2>المعادلة</h2>
'''+F('Conduit area Ac = π × ID² ÷ 4   (mm²)\nOne conductor area Ak = π × d² ÷ 4   (mm²)\nFill % = n × Ak ÷ Ac × 100\nMax conductors = floor(limit% ÷ 100 × Ac ÷ Ak)')+'''
<p>ID هو القطر الداخلي للماسورة. الحاسبة تستعمل سلسلة IEC الشائعة للسماكة الثقيلة: مقاس 20 ← 16.1 مم، 25 ← 21.4 مم، 32 ← 27.4 مم، 40 ← 35.4 مم، 50 ← 44.0 مم، 63 ← 55.4 مم، 75 ← 66.9 مم. وd هو القطر الخارجي الكلي لكل موصل شاملاً العزل، من ورقة بيانات الكابل — وللكابل متعدد الأنوية أو المدرّع استعمل قطر الكابل الخارجي كله كقيمة d واحدة. وهو ليس أبداً مقطع النحاس بالمم²: موصل 2.5 مم² قطره حوالي 4 مم بعد العزل، والمساحة المهمة هي π × 4² ÷ 4 = 12.57 مم²، لا 2.5.</p>
<p>والحدّ مدخل، لأن الأكواد تضعه وكودك المحلي هو الحاكم. مجموعة قيم مألوفة (NEC الفصل 9، الجدول 1): 53% لموصل واحد، 31% لموصلين، 40% لأكثر من موصلين. قيمة الموصلين أقل لسبب هندسي: دائرتان متساويتان جنباً إلى جنب في أنبوب تنحشران إحداهما بالأخرى وبالجدار، فيحتاج سلكان إلى مكان أكثر مما توحي به مساحتاهما وحدهما. استعمل الحدّ الذي يفرضه كودك لعددك، والحاسبة تأخذه نسبةً تدخلها أنت.</p>
<h2>مثال محلول</h2>
<p>ستة موصلات قطرها الخارجي 4.0 مم في ماسورة 25، عند حدّ 40%:</p>
<ul><li>مساحة الماسورة Ac = π × 21.4² ÷ 4 = 359.68 مم²</li><li>مساحة موصل واحد Ak = π × 4.0² ÷ 4 = 12.57 مم²</li><li>مساحة الموصلات = 6 × 12.57 = 75.40 مم²</li><li>الامتلاء = 75.40 ÷ 359.68 × 100 = 20.96%</li><li>الحد الأقصى عند 40% = floor(0.40 × 359.68 ÷ 12.57) = 11 موصلاً، فالاحتياطي 5</li></ul>
<p>الموصل الحادي عشر يرفع الامتلاء إلى 38.43%؛ وثانٍ عشر كان سيبلغ 41.93% ويكسر الحدّ — ولهذا يُقرَّب الحد الأقصى لأسفل دائماً، لا لأقرب عدد. ولقراءة ثانية للحساب نفسه: مثال الحاسبة الافتراضي يضع أربعة موصلات 4.5 مم في هذه الماسورة: 63.6 مم² مستعملة، امتلاء 17.7%، حتى 9 عند 40%، والاحتياطي 5.</p>
<h2>تحقق ثانٍ: الأسلاك الستة نفسها في ماسورة 20</h2>
<p>أبقِ الأسلاك وانزل مقاس ماسورة واحداً. ماسورة 20 قطرها الداخلي 16.1 مم، فمساحتها Ac = π × 16.1² ÷ 4 = 203.58 مم²:</p>
<ul><li>الامتلاء = 75.40 ÷ 203.58 × 100 = 37.03%</li><li>الحد الأقصى عند 40% = floor(0.40 × 203.58 ÷ 12.57) = 6 موصلات، الاحتياطي 0</li><li>موصل سابع: 87.96 ÷ 203.58 × 100 = 43.21% — فوق الحدّ</li></ul>
<p>الأسلاك الستة نفسها انتقلت من 21% مريحة إلى حافة الحدّ، لأن مساحة الماسورة تتبع مربع القطر: 21.4 مم مقابل 16.1 مم قطر أكبر بـ33% لكن مساحة أكبر بـ77%. وشغّل الحساب بالعكس يتضح المطلوب بالقدر نفسه: ستة موصلات 4 مم عند 40% تحتاج Ac ≥ 75.40 ÷ 0.40 = 188.50 مم²، أي قطراً داخلياً لا يقل عن 15.49 مم. قطر ماسورة 20 البالغ 16.1 مم يجتاز بالمساحة وحدها — دون أي بقية لدائرة مستقبلية أو كابل بديل أسمك عزلاً أو سحب أسهل.</p>
<h2>ماذا يغيّر مقاس الموصل والخلط</h2>
<p>ثبّت ماسورة 25 وعدد الستة، وغيّر السلك فقط. عند قطر خارجي 5.0 مم كل موصل 19.63 مم²، والستة تستعمل 117.81 مم²، فيرتفع الامتلاء إلى 32.75% ويهبط الحد الأقصى عند 40% إلى 7. سلك أسمك بـ25% مساحته أكبر بـ56% (5² ÷ 4²)، ولهذا تغيير نوع الكابل — عزل أسمك، زوج مغطى بشاشة — قد يستهلك بهدوء ماسورة بدت نصف فارغة.</p>
<p>المقاسات المختلطة تُجمع بالمساحة. ثلاثة موصلات 4 مم وثلاثة 5 مم في ماسورة 25: 3 × 12.57 + 3 × 19.63 = 96.60 مم²، امتلاء 26.86%. الحاسبة تأخذ قطراً واحداً في المرة، فلمسار مختلط إما اجمع المساحات يدوياً كما هنا، أو شغّل أكبر قطر للكل وعامل النتيجة حداً أعلى آمناً. وقفزة المقاس تعمل بالاتجاه الآخر أيضاً: الأسلاك الستة الأصلية 4 مم في ماسورة 32 (قطر داخلي 27.4 مم، 589.65 مم²) تقف عند امتلاء 12.79% مع مكان لـ18 — مقاس اسمي واحد لأعلى ينصّف الامتلاء تقريباً، وهو غالباً أرخص سعة احتياطية ستشتريها.</p>
<h2>كيف تستعمل النتيجة</h2>
<p>عُدّ كل موصل سيكون في الماسورة، شاملاً الحيادي والأرضي حيث يعدّهما كودك. خذ القطر الخارجي لكل موصل من ورقة بياناته — القطر الكلي للكابلات متعددة الأنوية والمدرعة — والقطر الداخلي للماسورة لنوعها وسماكتها الفعليين، لأن المقاس الاسمي نفسه يختلف بين أنظمة المواسير. أدخل الحدّ الذي يضعه كودك لعدد الموصلات ذاك، واقرأ الامتلاء والحد الأقصى والاحتياطي. ثم احكم على الاحتياطي قراراً لا بقيةً: ماسورة عند حدّها اليوم لا تقبل دائرة مستقبلية وتُسحب بصعوبة اليوم. اجتياز فحص الامتلاء لازم غير كافٍ — الانحناءات وشدّ السحب وتسخين الموصلات المجموعة فحوص منفصلة، أدناه.</p>
<h2>أخطاء شائعة</h2>
<ul><li>إدخال مقطع النحاس. ستة موصلات 2.5 مم² أُدخلت كمساحة 2.5 مم² تعطي 15 ÷ 359.68 = 4.17% في ماسورة 25 — راحة وهمية مقابل 20.96% الحقيقية من قطرها المعزول 4 مم.</li><li>استعمال المقاس الاسمي قطراً داخلياً. ماسورة «25» بقطر داخلي 25 مم كانت ستحمل 490.87 مم² وتتسع ظاهرياً لـ15 من أسلاك 4 مم؛ جوفها الحقيقي 21.4 مم يحمل 359.68 مم² ويتسع لـ11.</li><li>مقارنة الأقطار بدل المساحات. ستة أسلاك 4 مم أقطارها مجموعها 24 مم، ما يبدو مستحيلاً في جوف 21.4 مم — ومع ذلك تشغل 21% فقط من مساحته. الدوائر تتعبأ بالمساحة لا بجمع الأقطار.</li><li>نسيان الحيادي أو الأرضي. كل موصل في الأنبوب يشغل مساحة، حمل تيار حمل أم لم يحمل.</li><li>تقريب الحد الأقصى لأعلى. الحد الأقصى قيمة مهملة الكسر: الموصل الكامل التالي هو الذي يكسر الحدّ، كما يفعل السلك الثاني عشر أعلاه.</li><li>معاملة اجتياز الامتلاء اجتيازاً للسحب. الامتلاء لا يقول شيئاً عن نصف قطر الانحناء أو طول السحب أو انحشار ثلاثة موصلات حين يكون الجوف حوالي ثلاثة أضعاف قطر السلك.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>الامتلاء فحص مقطع عند نقطة واحدة من المسار. لا يتحقق إن كان الكابل قابلاً للسحب فعلاً: عدد الانحناءات ونصف قطرها وشدّ السحب وضغط الجدار الجانبي والانحشار الذي قد تشكّله ثلاثة موصلات متساوية في جوف حوالي ثلاثة أضعاف قطرها — كلها تحتاج تقييمها الخاص، والمسارات الطويلة أو المنحنية تدعو إلى ماسورة أكبر مما يطلبه الامتلاء وحده. ولا يتحقق من التسخين: الموصلات المجموعة في ماسورة تخفّض سعة حمل بعضها بعضاً، وذلك جدول كود منفصل. والأقطار الداخلية تختلف بنوع الماسورة ومادتها ومصنّعها — قيم IEC للسماكة الثقيلة هنا أساس تخطيط، وورقة بيانات الماسورة التي تركّبها هي الحاكمة. والكابلات المسطحة والبيضوية، والأنظمة العاملية مثل عوامل الكابلات المستعملة في بعض قواعد التمديد الوطنية، تتبع جداولها الخاصة لا نسبة المساحة هذه.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. مربع القطر الداخلي، مربع القطر المعزول، مقارنة المساحات، والحد الأقصى مقرباً لأسفل — الاتساع يتبع.</p>'''))

ARTICLES['earthing-conductor-size']=dict(tool='/earthing-conductor',
en=dict(h1='Earthing conductor size: how big must the protective earth be?',
 title='Earthing Conductor Size Guide: IEC 60364 Table and Worked Examples | EngiGrid',
 desc='How to size a protective earthing conductor from the phase conductor with the IEC 60364-5-54 table, why a 95 mm² phase needs a 50 mm² earth, and when the adiabatic fault check overrules the table.',
 card='The IEC table in three bands, standard-size rounding, and the adiabatic check, with worked examples.',
 body='''<p>The protective earth conductor carries current only when something has already gone wrong — but in that moment it carries the full fault current, and it must survive until the protective device disconnects. Sizing it "about half the phase" is right only in one band. IEC 60364-5-54 gives a three-band table for copper conductors of the same material and insulation as the phase, and this guide runs it with the same numbers the calculator uses, then shows the second check that can overrule it.</p>
<h2>The table</h2>
'''+F('Phase S ≤ 16 mm²:   PE = S\n16 < S ≤ 35 mm²:   PE = 16 mm²\nS > 35 mm²:        PE = S ÷ 2\nThen round UP to the next standard size')+'''
<p>S is the phase conductor cross-section in mm². The calculator rounds the requirement up to the next standard size from its list (1.5, 2.5, 4, 6, 10, 16, 25, 35, 50, 70, 95, 120, 150, 185, 240, 300 mm²), because you cannot buy 47.5 mm² of copper. Rounding is always up, never to the nearest: a requirement of 18 mm² becomes 25, not 16.</p>
<p>The shape of the table is deliberate. Small circuits keep a full-size earth because the mechanical minimum and fault energy at small sections leave no room to save copper. The flat 16 mm² middle band covers the common distribution sizes with one conductor. Above 35 mm² the earth only has to carry the fault for the disconnection time, not the load, so half the phase — which still means a large conductor — is enough thermally for typical fault levels, subject to the adiabatic check below.</p>
<h2>Worked example</h2>
<p>A feeder with 95 mm² phase conductors:</p>
<ul><li>Band: S = 95 > 35, so PE = 95 ÷ 2 = 47.5 mm²</li><li>Next standard size: 50 mm²</li><li>Earth to phase: 50 ÷ 95 = 52.6%</li></ul>
<p>Run the same feeder at other phase sizes and the bands show themselves. At 25 mm² phase the requirement is the flat 16 mm² (64% of the phase); at 35 mm² it is still 16 (45.7%); one step up, at 36 mm², the half rule gives 18, which rounds up to a 25 mm² earth (69.4%) — the installed earth jumps by a whole size at the band boundary, which is normal table behaviour, not an error. At 120 mm² phase: 60 required, 70 installed (58.3%). At 240 mm²: exactly 120 (50%).</p>
<h2>The full picture</h2>
<table class="art"><tr><th>Phase S (mm²)</th><th>Required PE (mm²)</th><th>Standard size used</th><th>PE ÷ S</th></tr><tr><td>6</td><td>6</td><td>6</td><td>100%</td></tr><tr><td>10</td><td>10</td><td>10</td><td>100%</td></tr><tr><td>16</td><td>16</td><td>16</td><td>100%</td></tr><tr><td>25</td><td>16</td><td>16</td><td>64.0%</td></tr><tr><td>35</td><td>16</td><td>16</td><td>45.7%</td></tr><tr><td>50</td><td>25</td><td>25</td><td>50.0%</td></tr><tr><td>70</td><td>35</td><td>35</td><td>50.0%</td></tr><tr><td>95</td><td>47.5</td><td>50</td><td>52.6%</td></tr><tr><td>120</td><td>60</td><td>70</td><td>58.3%</td></tr><tr><td>150</td><td>75</td><td>95</td><td>63.3%</td></tr><tr><td>240</td><td>120</td><td>120</td><td>50.0%</td></tr></table>
<p>Notice the ratios above 50%: they are rounding, not extra safety margin. A 150 mm² phase needs 75, and the next standard size is 95 — the ratio reads 63.3% purely because the standard ladder has no 75. The requirement is the unrounded number; the installed conductor is the first standard size at or above it.</p>
<h2>The check that can overrule the table: adiabatic</h2>
<p>The table assumes the fault is disconnected fast enough that the earth conductor's temperature stays within its insulation limit. Where the earth is a separate cable, where disconnection is slow, or where the fault current is high, IEC 60364-5-54 asks for the adiabatic check instead: the conductor must absorb the fault energy I²t without exceeding its limiting temperature.</p>
'''+F('S ≥ I × √t ÷ k')+'''
<p>I is the fault current through the earth conductor in amperes, t the disconnection time in seconds, and k a factor for the conductor material, insulation and temperature limits — k = 115 is the commonly tabulated value for copper with PVC insulation (70 °C to 160 °C). Other insulations and aluminium have their own k; use the value your code tabulates for your conductor.</p>
<p>Example: a 35 mm² phase circuit where the earth fault current is 3,000 A and the device takes 0.4 s to disconnect. The table says 16 mm². The adiabatic check says S ≥ 3,000 × √0.4 ÷ 115 = 16.50 mm² — which rounds up to 25 mm². The table answer would run about 3% short of the thermal requirement, so the adiabatic result governs and a 25 mm² earth is installed. The same arithmetic at 6,000 A and 0.2 s gives 23.33 mm² → 25 mm²; at a slower 1,000 A for 5 s it gives 19.44 mm² → 25 mm². Time matters as much as current: a modest fault cleared slowly can demand more copper than a large fault cleared fast. The calculator applies the table; run the adiabatic check by hand whenever the earth is a separate run or the fault level and clearing time are known.</p>
<h2>How to use the result</h2>
<p>Take S as the phase conductor of the circuit the earth protects — for a multi-core cable, the phase core size; the earth core inside the same cable is already manufactured to suit, and this sizing matters most for separate earth conductors, earth tails, and main earthing conductors. Read the required value and the standard size, then check the exceptions: a protective conductor that is not part of a cable has mechanical minimums (IEC 60364-5-54: 2.5 mm² copper if mechanically protected, 4 mm² if not), and where the earth is also a bonding or lightning-protection conductor, other parts of the code set larger minimums. Aluminium phases, steel armour used as the earth, and parallel conductors each have their own rules — the table here is for copper of the same insulation as the phase, and your local code governs where it differs.</p>
<h2>Common mistakes</h2>
<ul><li>Applying "half the phase" everywhere. At 10 mm² phase, half gives 5 → a 6 mm² earth, but the table requires the full 10 mm². The half rule starts only above 35 mm².</li><li>Rounding to the nearest standard size. A requirement of 18 mm² rounded "nearest" is 16 — undersized. Always round up: 25.</li><li>Reading the installed ratio as the requirement. A 150 mm² phase with a 95 mm² earth (63.3%) is not oversized; 75 was required and 95 is the first standard size above it.</li><li>Skipping the adiabatic check on a separate earth run. The 3,000 A / 0.4 s example above turns a table-correct 16 mm² into a thermally short one; 25 mm² is the answer.</li><li>Forgetting the mechanical minimums. A separate 1.5 mm² earth tail may satisfy the table for a small circuit and still fail the 2.5/4 mm² minimum for a conductor not part of a cable.</li><li>Sizing from the neutral or the cable's total. S is the phase conductor cross-section of the protected circuit, not the neutral and not the sum of cores.</li></ul>
<h2>What this calculation does not cover</h2>
<p>This is a conductor cross-section check only. It does not verify that the earth loop impedance is low enough for the protective device to disconnect in the required time — that is the fault-loop calculation, and a correctly sized earth on a high-impedance loop still fails to protect. It does not cover earth electrodes, soil resistivity, or the resistance of the earthing arrangement itself; it does not size bonding conductors, lightning-protection down conductors, or the earth for aluminium or armoured constructions; and the adiabatic k values, disconnection times and minimums are code values that vary with insulation type and national amendments — the figures here follow IEC 60364-5-54 as commonly tabulated, and your project standard governs.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. Three bands, round up to a standard size, then let the adiabatic check speak where the fault is slow or the earth runs alone.</p>'''),
ar=dict(h1='مقطع موصل التأريض: كم يجب أن يكون حجم الأرضي الواقي؟',
 title='دليل مقطع موصل التأريض: جدول IEC 60364 وأمثلة محلولة | EngiGrid',
 desc='كيف تحسب مقطع موصل التأريض الواقي من مقطع موصل الطور بجدول IEC 60364-5-54، ولماذا يحتاج طور 95 مم² إلى أرضي 50 مم²، ومتى يلغي فحص الأدياباتيك الجدول.',
 card='جدول IEC بثلاثة نطاقات، والتقريب لمقاس قياسي، وفحص الأدياباتيك، مع أمثلة محلولة.',
 body='''<p>موصل التأريض الواقي لا يحمل تياراً إلا بعد أن يقع خطأ فعلاً — لكنه في تلك اللحظة يحمل تيار العطل كاملاً، ويجب أن يصمد حتى يفصل جهاز الحماية. تحجيمه «نحو نصف الطور» صحيح في نطاق واحد فقط. يعطي IEC 60364-5-54 جدولاً بثلاثة نطاقات للموصلات النحاسية من نفس مادة الطور وعزله، وهذا الدليل يمشي به بنفس أرقام الحاسبة، ثم يبين الفحص الثاني الذي قد يلغيه.</p>
<h2>الجدول</h2>
'''+F('Phase S ≤ 16 mm²:   PE = S\n16 < S ≤ 35 mm²:   PE = 16 mm²\nS > 35 mm²:        PE = S ÷ 2\nThen round UP to the next standard size')+'''
<p>S هو مقطع موصل الطور بالمم². الحاسبة تقرّب المطلوب لأعلى إلى المقاس القياسي التالي من قائمتها (1.5، 2.5، 4، 6، 10، 16، 25، 35، 50، 70، 95، 120، 150، 185، 240، 300 مم²)، لأنك لا تستطيع شراء 47.5 مم² من النحاس. والتقريب دائماً لأعلى، لا لأقرب مقاس: مطلوب 18 مم² يصبح 25، لا 16.</p>
<p>شكل الجدول مقصود. الدوائر الصغيرة تحتفظ بأرضي كامل المقطع لأن الحد الأدنى الميكانيكي وطاقة العطل عند المقاطع الصغيرة لا تترك مجالاً لتوفير النحاس. ونطاق الـ16 مم² الثابت في الوسط يغطي مقاسات التوزيع الشائعة بموصل واحد. وفوق 35 مم² لا يحتاج الأرضي إلا لحمل العطل زمن الفصل، لا حمل التشغيل، فيكفي نصف الطور — وهو ما يزال موصلاً كبيراً — حرارياً عند مستويات العطل النموذجية، رهناً بفحص الأدياباتيك أدناه.</p>
<h2>مثال محلول</h2>
<p>مغذٍّ موصلات طوره 95 مم²:</p>
<ul><li>النطاق: S = 95 أكبر من 35، إذن PE = 95 ÷ 2 = 47.5 مم²</li><li>المقاس القياسي التالي: 50 مم²</li><li>الأرضي إلى الطور: 50 ÷ 95 = 52.6%</li></ul>
<p>شغّل المغذي نفسه عند مقاسات طور أخرى تظهر النطاقات بنفسها. عند طور 25 مم² المطلوب هو 16 الثابتة (64% من الطور)؛ وعند 35 مم² ما يزال 16 (45.7%)؛ وخطوة واحدة لأعلى، عند 36 مم²، تعطي قاعدة النصف 18 تقرَّب لأعلى إلى أرضي 25 مم² (69.4%) — الأرضي المركّب يقفز مقاساً كاملاً عند حد النطاق، وهو سلوك جدول طبيعي لا خطأ. وعند طور 120 مم²: المطلوب 60 والمركّب 70 (58.3%). وعند 240 مم²: 120 تماماً (50%).</p>
<h2>الصورة الكاملة</h2>
<table class="art"><tr><th>الطور S (مم²)</th><th>الأرضي المطلوب (مم²)</th><th>المقاس القياسي المستعمل</th><th>الأرضي ÷ الطور</th></tr><tr><td>6</td><td>6</td><td>6</td><td>100%</td></tr><tr><td>10</td><td>10</td><td>10</td><td>100%</td></tr><tr><td>16</td><td>16</td><td>16</td><td>100%</td></tr><tr><td>25</td><td>16</td><td>16</td><td>64.0%</td></tr><tr><td>35</td><td>16</td><td>16</td><td>45.7%</td></tr><tr><td>50</td><td>25</td><td>25</td><td>50.0%</td></tr><tr><td>70</td><td>35</td><td>35</td><td>50.0%</td></tr><tr><td>95</td><td>47.5</td><td>50</td><td>52.6%</td></tr><tr><td>120</td><td>60</td><td>70</td><td>58.3%</td></tr><tr><td>150</td><td>75</td><td>95</td><td>63.3%</td></tr><tr><td>240</td><td>120</td><td>120</td><td>50.0%</td></tr></table>
<p>لاحظ النسب فوق 50%: إنها تقريب، لا هامش أمان إضافي. طور 150 مم² يحتاج 75، والمقاس القياسي التالي 95 — فتقرأ النسبة 63.3% لمجرد أن السلّم القياسي لا يحمل 75. المطلوب هو الرقم غير المقرّب؛ والموصل المركّب هو أول مقاس قياسي عنده أو فوقه.</p>
<h2>الفحص الذي قد يلغي الجدول: الأدياباتيك</h2>
<p>الجدول يفترض أن العطل يُفصل بسرعة كافية لبقاء حرارة موصل الأرضي ضمن حدّ عزله. وحيث يكون الأرضي كابلاً منفصلاً، أو الفصل بطيئاً، أو تيار العطل عالياً، يطلب IEC 60364-5-54 فحص الأدياباتيك بدلاً من ذلك: يجب أن يمتص الموصل طاقة العطل I²t دون تجاوز حرارته الحدّية.</p>
'''+F('S ≥ I × √t ÷ k')+'''
<p>I هو تيار العطل عبر موصل الأرضي بالأمبير، وt زمن الفصل بالثواني، وk عامل لمادة الموصل وعزله وحدود حرارته — وk = 115 هي القيمة المجدولة شائعاً للنحاس بعزل PVC (من 70°م إلى 160°م). للعوازل الأخرى والألمنيوم قيم k خاصة بها؛ استعمل القيمة التي يجدولها كودك لموصلك.</p>
<p>مثال: دائرة طورها 35 مم² تيار عطلها الأرضي 3,000 أمبير ويستغرق جهازها 0.4 ثانية للفصل. الجدول يقول 16 مم². وفحص الأدياباتيك يقول S ≥ 3,000 × √0.4 ÷ 115 = 16.50 مم² — تقرَّب لأعلى إلى 25 مم². جواب الجدول كان سيعمل ناقصاً نحو 3% عن المطلوب الحراري، فيحكم الأدياباتيك ويُركَّب أرضي 25 مم². الحساب نفسه عند 6,000 أمبير و0.2 ثانية يعطي 23.33 مم² ← 25 مم²؛ وعند عطل أبطأ 1,000 أمبير لمدة 5 ثوانٍ يعطي 19.44 مم² ← 25 مم². الزمن مهم بقدر التيار: عطل متواضع يُفصل ببطء قد يطلب نحاساً أكثر من عطل كبير يُفصل بسرعة. الحاسبة تطبق الجدول؛ شغّل فحص الأدياباتيك يدوياً كلما كان الأرضي مساراً منفصلاً أو عُرف مستوى العطل وزمن الفصل.</p>
<h2>كيف تستعمل النتيجة</h2>
<p>خذ S مقطعَ موصل الطور للدائرة التي يحميها الأرضي — للكابل متعدد الأنوية، مقطع نواة الطور؛ نواة الأرضي داخل الكابل نفسه مصنوعة لتناسب، وهذا التحجيم يهم أكثر للموصلات الأرضية المنفصلة وذيول الأرضي وموصلات التأريض الرئيسية. اقرأ المطلوب والمقاس القياسي، ثم افحص الاستثناءات: للموصل الواقي الذي ليس جزءاً من كابل حدود دنيا ميكانيكية (IEC 60364-5-54: 2.5 مم² نحاس إن كان محمياً ميكانيكياً، 4 مم² إن لم يكن)، وحيث يكون الأرضي أيضاً موصل ربط أو موصل حماية من الصواعق تضع أجزاء أخرى من الكود حدوداً دنيا أكبر. ولأطوار الألمنيوم، والتسليح الفولاذي المستعمل أرضياً، والموصلات المتوازية قواعدها الخاصة — الجدول هنا للنحاس من نفس عزل الطور، وكودك المحلي هو الحاكم حيث يختلف.</p>
<h2>أخطاء شائعة</h2>
<ul><li>تطبيق «نصف الطور» في كل مكان. عند طور 10 مم² يعطي النصف 5 ← أرضي 6 مم²، لكن الجدول يطلب 10 مم² كاملة. قاعدة النصف تبدأ فوق 35 مم² فقط.</li><li>التقريب لأقرب مقاس قياسي. مطلوب 18 مم² مقرّباً «لأقرب» هو 16 — ناقص التحجيم. قرّب دائماً لأعلى: 25.</li><li>قراءة النسبة المركّبة على أنها المطلوب. طور 150 مم² بأرضي 95 مم² (63.3%) ليس مفرط التحجيم؛ المطلوب كان 75 و95 هو أول مقاس قياسي فوقه.</li><li>تخطي فحص الأدياباتيك على مسار أرضي منفصل. مثال 3,000 أمبير / 0.4 ثانية أعلاه يحوّل 16 مم² الصحيحة جدولياً إلى ناقصة حرارياً؛ الجواب 25 مم².</li><li>نسيان الحدود الدنيا الميكانيكية. ذيل أرضي منفصل 1.5 مم² قد يرضي الجدول لدائرة صغيرة ويظل فاشلاً في حدّ 2.5/4 مم² لموصل ليس جزءاً من كابل.</li><li>التحجيم من الحيادي أو مجموع الكابل. S هو مقطع موصل الطور للدائرة المحمية، لا الحيادي ولا مجموع الأنوية.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>هذا فحص مقطع موصل فقط. لا يتحقق أن معاوقة حلقة الأرضي منخفضة بما يكفي ليفصل جهاز الحماية في الزمن المطلوب — ذلك حساب حلقة العطل، وأرضي صحيح التحجيم على حلقة عالية المعاوقة يظل فاشلاً في الحماية. ولا يشمل أقطاب التأريض أو مقاومية التربة أو مقاومة منظومة التأريض نفسها؛ ولا يحجّم موصلات الربط أو موصلات نزول الحماية من الصواعق أو الأرضي لبنى الألمنيوم أو المدرّعة؛ وقيم k الأدياباتيكية وأزمنة الفصل والحدود الدنيا قيم كود تختلف بنوع العزل والتعديلات الوطنية — الأرقام هنا تتبع IEC 60364-5-54 كما يُجدول شائعاً، ومعيار مشروعك هو الحاكم.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. ثلاثة نطاقات، تقريب لأعلى لمقاس قياسي، ثم دع فحص الأدياباتيك يتكلم حيث العطل بطيء أو الأرضي يمشي وحده.</p>'''))

ARTICLES['paint-quantity-litres-cans']=dict(tool='/paint',
en=dict(h1='How to calculate paint quantity (litres and cans)',
 title='How to Calculate Paint Quantity: Litres, Coats and Cans | EngiGrid',
 desc='Wall area minus openings, coverage per coat, number of coats, waste and can rounding, with worked examples for a room and an apartment.',
 card='Wall area, coverage per coat, waste and can rounding, with worked examples.',
 body='''<p>Paint is sold by the litre and the can, but a room is usually described by its floor. The two numbers have almost nothing to do with each other: you paint walls, and in a typical room the walls are about two and a half times the floor.</p>
<h2>The steps</h2>
<ol><li>Wall area (m²) = perimeter × ceiling height. For a rectangular room: 2 × (length + width) × height. Add the ceiling area (length × width) if you are painting it.</li><li>Deduct the openings: doors and windows, each width × height.</li><li>Coverage (m²/L) is how much area one litre covers in one coat. Take it from the product data sheet; it is quoted for a smooth, sealed surface.</li><li>Litres = net area × number of coats ÷ coverage. Coverage is per coat, so two coats means twice the paint.</li><li>Add waste (the calculator adds 10%) for roller loading, edges and touch-ups, then round up to whole cans.</li></ol>
'''+F('Net area = 2 x (L + W) x H - openings (+ ceiling L x W if painted)\nLitres = Net area x Coats / Coverage\nOrder = Litres x 1.10, rounded up to whole cans')+'''
<h2>Worked example: one room</h2>
<p>A room 5 × 4 m with a 3 m ceiling, a door 1.0 × 2.1 m and a window 1.5 × 1.2 m. Emulsion at 10 m²/L coverage, two coats, 10 L cans.</p>
<ul><li>Wall area = 2 × (5 + 4) × 3 = 54 m²</li><li>Openings = 2.1 + 1.8 = 3.9 m², so net area = 50.1 m²</li><li>Litres = 50.1 × 2 ÷ 10 = 10.02 L</li><li>With 10% waste = 11.02 L, so 2 cans of 10 L</li></ul>
<p>Now the classic mistake: using the floor area. The floor is 20 m², which gives 4.00 L, or 4.40 L with waste — one can, and the paint runs out before the second coat is half done. The net wall area here is 2.5 times the floor.</p>
<h2>Coverage decides the cans</h2>
<p>Keep the same room and change only the coverage. On a smooth, previously painted wall at 12 m²/L: 8.35 L, 9.19 L with waste — one 10 L can does the job. On rough or new plaster at 8 m²/L: 12.53 L, 13.78 L with waste — two cans. Between the two surfaces the paint needed rises 50%, and the can count doubles. Data-sheet coverage assumes a smooth sealed surface; new plaster and rough render drink more, which is exactly what a primer coat is for.</p>
<h2>Third coat, primer and ceiling</h2>
<ul><li>Changing colour (dark to light) often needs a third coat: 15.03 L, 16.53 L with waste.</li><li>Primer is a separate product with its own coverage: one coat at 12 m²/L needs 4.18 L, 4.59 L with waste — one 5 L can. Do not count primer as one of the paint coats.</li><li>Painting the ceiling adds 20 m²: net 70.1 m², 14.02 L, 15.42 L with waste — still 2 cans, but now the second can is mostly used.</li></ul>
<h2>Worked example: an apartment</h2>
<p>Net wall area 180 m² after deducting openings, coverage 10 m²/L, two coats, 18 L cans: 36.0 L, 39.6 L with waste, so 3 cans (54 L bought, 14.4 L spare). If the walls turn out rougher and real coverage is 8 m²/L, the need rises to 49.5 L — still 3 cans, but the spare shrinks to 4.5 L. Order by litres-with-waste; cans are just the rounding.</p>
<h2>Common mistakes</h2>
<ul><li>Using floor area instead of wall area. Walls are commonly 2 to 3 times the floor.</li><li>Forgetting that coverage is per coat. Two coats at 10 m²/L is an effective 5 m²/L of finished wall.</li><li>Not deducting openings. They are 7.2% of the wall area in the room above, and more in small rooms with big windows.</li><li>Applying data-sheet coverage to new plaster or rough render. Expect closer to 8 m²/L until the surface is sealed.</li><li>Buying the exact litres. The 10% waste and the round-up to whole cans are what keep the last wall the same colour as the first; a second trip for one more can rarely matches the batch.</li><li>Counting primer in the paint litres, or skipping it on new plaster and paying for it in extra paint coats.</li></ul>
<h2>What this calculation does not cover</h2>
<p>This is a quantity estimate for decorative paint. It does not judge hiding power: a deep colour over a light one, or the reverse, can need an extra coat that no area formula predicts. It does not include filler and surface-preparation materials, exterior exposure losses, or thinning. Protective and industrial coatings are specified by dry film thickness and volume solids, a different method — do not size them by coverage alone.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. Measure the walls, deduct the openings, multiply by the coats, and let coverage — not the floor — set the litres.</p>'''),
ar=dict(h1='كيف تحسب كمية الدهان (اللترات والعلب)',
 title='كيف تحسب كمية الدهان: اللترات والأوجه والعلب | EngiGrid',
 desc='مساحة الجدران ناقص الفتحات، التغطية لكل وجه، عدد الأوجه، الهدر وتقريب العلب، مع مثالين محلولين لغرفة وشقة.',
 card='مساحة الجدران والتغطية لكل وجه والهدر وتقريب العلب، مع أمثلة محلولة.',
 body='''<p>يُباع الدهان باللتر والعلبة، لكن الغرفة تُوصف عادةً بأرضيتها. والرقمان لا علاقة لهما تقريباً: أنت تدهن الجدران، وجدران غرفة معتادة تعادل نحو ضعفَي الأرضية ونصف.</p>
<h2>الخطوات</h2>
<ol><li>مساحة الجدران (م²) = المحيط × ارتفاع السقف. لغرفة مستطيلة: 2 × (الطول + العرض) × الارتفاع. أضف مساحة السقف (الطول × العرض) إن كنت ستدهنه.</li><li>اطرح الفتحات: الأبواب والنوافذ، كلٌّ منها العرض × الارتفاع.</li><li>التغطية (م²/لتر) هي المساحة التي يغطيها لتر واحد في وجه واحد. خذها من نشرة المنتج الفنية؛ فهي مقاسة على سطح أملس مغلق المسام.</li><li>اللترات = المساحة الصافية × عدد الأوجه ÷ التغطية. التغطية لكل وجه، فالوجهان يعنيان ضعف الدهان.</li><li>أضف الهدر (الحاسبة تضيف 10%) لتحميل الرول والحواف والرتوش، ثم قرّب لأعلى إلى علب كاملة.</li></ol>
'''+F('Net area = 2 x (L + W) x H - openings (+ ceiling L x W if painted)\nLitres = Net area x Coats / Coverage\nOrder = Litres x 1.10, rounded up to whole cans')+'''
<h2>مثال محلول: غرفة واحدة</h2>
<p>غرفة 5 × 4 م بسقف 3 م، باب 1.0 × 2.1 م ونافذة 1.5 × 1.2 م. دهان بلاستيك بتغطية 10 م²/لتر، وجهان، علب 10 لتر.</p>
<ul><li>مساحة الجدران = 2 × (5 + 4) × 3 = 54 م²</li><li>الفتحات = 2.1 + 1.8 = 3.9 م²، فالمساحة الصافية = 50.1 م²</li><li>اللترات = 50.1 × 2 ÷ 10 = 10.02 لتر</li><li>مع هدر 10% = 11.02 لتر، أي علبتان 10 لتر</li></ul>
<p>والآن الخطأ الكلاسيكي: استخدام مساحة الأرضية. الأرضية 20 م² تعطي 4.00 لتر، أو 4.40 لتر مع الهدر — علبة واحدة، وينفد الدهان قبل أن يصل الوجه الثاني إلى نصفه. المساحة الصافية للجدران هنا 2.5 ضعف الأرضية.</p>
<h2>التغطية تقرّر عدد العلب</h2>
<p>أبقِ الغرفة نفسها وغيّر التغطية فقط. على جدار أملس مدهون سابقاً بتغطية 12 م²/لتر: 8.35 لتر، و9.19 لتر مع الهدر — علبة 10 لتر واحدة تكفي. على لياسة خشنة أو جديدة بتغطية 8 م²/لتر: 12.53 لتر، و13.78 لتر مع الهدر — علبتان. بين السطحين يرتفع الدهان اللازم 50% ويتضاعف عدد العلب. تغطية النشرة الفنية تفترض سطحاً أملس مغلقاً؛ اللياسة الجديدة والطينة الخشنة تشرب أكثر، وهذا بالضبط دور وجه الأساس.</p>
<h2>الوجه الثالث والأساس والسقف</h2>
<ul><li>تغيير اللون (من غامق إلى فاتح) يحتاج غالباً وجهاً ثالثاً: 15.03 لتر، و16.53 لتر مع الهدر.</li><li>الأساس منتج منفصل بتغطيته الخاصة: وجه واحد بتغطية 12 م²/لتر يحتاج 4.18 لتر، و4.59 لتر مع الهدر — علبة 5 لتر واحدة. لا تحسب الأساس واحداً من أوجه الدهان.</li><li>دهان السقف يضيف 20 م²: الصافي 70.1 م²، واللترات 14.02، ومع الهدر 15.42 لتر — ما تزال علبتين، لكن الثانية تُستهلك معظمها الآن.</li></ul>
<h2>مثال محلول: شقة</h2>
<p>مساحة جدران صافية 180 م² بعد طرح الفتحات، تغطية 10 م²/لتر، وجهان، علب 18 لتر: 36.0 لتر، و39.6 لتر مع الهدر، أي 3 علب (54 لتراً مشتراة، والفائض 14.4 لتر). فإذا تبيّن أن الجدران أخشن والتغطية الحقيقية 8 م²/لتر، يرتفع الاحتياج إلى 49.5 لتر — ما تزال 3 علب، لكن الفائض ينكمش إلى 4.5 لتر. اطلب بلترات ما بعد الهدر؛ العلب مجرد تقريب.</p>
<h2>أخطاء شائعة</h2>
<ul><li>استخدام مساحة الأرضية بدل مساحة الجدران. الجدران عادةً ضعفا الأرضية إلى ثلاثة أضعافها.</li><li>نسيان أن التغطية لكل وجه. وجهان بتغطية 10 م²/لتر يعنيان فعلياً 5 م²/لتر من الجدار المنتهي.</li><li>عدم طرح الفتحات. هي 7.2% من مساحة الجدران في الغرفة أعلاه، وأكثر في الغرف الصغيرة ذات النوافذ الكبيرة.</li><li>تطبيق تغطية النشرة الفنية على لياسة جديدة أو طينة خشنة. توقّع نحو 8 م²/لتر حتى يُغلق السطح.</li><li>شراء اللترات الدقيقة تماماً. هدر الـ10% والتقريب لأعلى لعلب كاملة هما ما يبقي الجدار الأخير بلون الأول؛ ورحلة ثانية لعلبة إضافية نادراً ما تطابق الدفعة.</li><li>حساب الأساس ضمن لترات الدهان، أو تخطّيه على اللياسة الجديدة ودفع ثمنه أوجه دهان إضافية.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>هذا تقدير كمية لدهان زخرفي. لا يحكم على قوة التغطية اللونية: لون عميق فوق فاتح أو العكس قد يحتاج وجهاً إضافياً لا تتنبأ به أي معادلة مساحة. ولا يشمل المعجون ومواد تحضير السطح، ولا خسائر التعرض الخارجي، ولا التخفيف. الدهانات الحمائية والصناعية تُحدَّد بسماكة الفيلم الجاف ونسبة المواد الصلبة حجماً، وهي طريقة مختلفة — لا تحجّمها بالتغطية وحدها.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. قِس الجدران، اطرح الفتحات، اضرب بالأوجه، ودع التغطية — لا الأرضية — تحدد اللترات.</p>'''))

ARTICLES['off-grid-solar-system-sizing']=dict(tool='/off-grid',
en=dict(h1='How to size an off-grid solar system (battery bank and PV array)',
 title='Off-Grid Solar System Sizing: Battery Bank and PV Array | EngiGrid',
 desc='Daily kWh, autonomy days and depth of discharge to battery kWh and Ah, then PV kWp from peak sun hours, with worked examples for a house and a winter check.',
 card='Battery bank in kWh and Ah plus PV array size, with worked examples and a winter check.',
 body='''<p>An off-grid system is sized in energy, not power. Two numbers decide almost everything: how many kilowatt-hours the house uses in a day, and how many sunless days the battery must carry it through. Get those two right and the battery bank and the array follow from three short formulas — the same ones the calculator uses.</p>
<h2>The steps</h2>
<ol><li>Daily consumption (kWh/day): add up every load as watts × hours of use ÷ 1,000. A 100 W fridge running 12 h is 1.2 kWh; a 1,500 W heater for 2 h is 3 kWh. Nameplate watts alone tell you nothing — hours do.</li><li>Autonomy days: how many consecutive days with little or no sun the system must survive on the battery alone. Two days is a common starting point for a house; critical loads may need more.</li><li>Depth of discharge (DoD): the share of the battery you actually use. Lead-acid lasts longer around 50%; lithium is commonly used at 80 to 90%. A deeper figure buys a smaller bank and a shorter life.</li><li>Battery bank (kWh) = daily kWh × autonomy days ÷ DoD. Then convert to amp-hours at your system voltage: Ah = kWh × 1,000 ÷ V.</li><li>PV array (kWp) = daily kWh ÷ (peak sun hours × 0.75). The 0.75 is an allowance for the losses between the panels and the loads — controller, battery round-trip, inverter and wiring. Use the peak sun hours of the worst month you must survive, not the annual average (see the winter check below, and the <a href="/articles/pv-yield-peak-sun-hours">PV yield guide</a> for how peak sun hours work).</li></ol>
'''+F('Battery bank (kWh) = Daily kWh x Autonomy days / DoD\nBattery bank (Ah) = kWh x 1,000 / System voltage\nPV array (kWp) = Daily kWh / (Peak sun hours x 0.75)')+'''
<h2>Worked example: a house at 10 kWh a day</h2>
<p>A house uses 10 kWh a day. Autonomy 2 days, lithium bank at 80% DoD, 48 V system, 5 peak sun hours:</p>
<ul><li>Battery bank = 10 × 2 ÷ 0.80 = 25.0 kWh</li><li>In amp-hours: 25.0 × 1,000 ÷ 48 = 521 Ah at 48 V</li><li>PV array = 10 ÷ (5 × 0.75) = 2.67 kWp</li></ul>
<p>Check the bank the other way: 25.0 kWh × 80% usable = 20.0 kWh, and 20.0 ÷ 10 kWh a day = 2.0 days. The DoD division is what makes the nameplate bank bigger than the energy you will actually draw from it.</p>
<h2>From kWh to battery units</h2>
<p>Batteries are bought as units, so convert the bank into whole units and round up. A 48 V, 100 Ah unit holds 48 × 100 ÷ 1,000 = 4.8 kWh. The 25.0 kWh bank needs 25.0 ÷ 4.8 = 5.21 units, so 6 units: 28.8 kWh installed, 23.04 kWh usable at 80% DoD, and autonomy rises to 23.04 ÷ 10 = 2.30 days. Rounding up to whole units is free autonomy — but count the whole bank in kWh first. Amp-hours alone mislead: 521 Ah is 25.0 kWh at 48 V, but only 6.25 kWh at 12 V.</p>
<h2>Depth of discharge decides the bank size</h2>
<p>Same house, same 2 days, only the battery chemistry and its DoD change:</p>
<table class="art"><tr><th>DoD</th><th>Bank (kWh)</th><th>Bank at 48 V (Ah)</th><th>Usable (kWh)</th><th>PV (kWp)</th></tr><tr><td>50% (lead-acid)</td><td>40.0</td><td>833</td><td>20.0</td><td>2.67</td></tr><tr><td>80% (lithium)</td><td>25.0</td><td>521</td><td>20.0</td><td>2.67</td></tr><tr><td>90% (lithium)</td><td>22.2</td><td>463</td><td>20.0</td><td>2.67</td></tr></table>
<p>The usable energy is 20 kWh in every row — that is fixed by the load and the autonomy. DoD only decides how much nameplate capacity you must buy to get it. The lead-acid bank is 60% larger than the 80% lithium bank for exactly the same service, which is why comparing batteries by nameplate kWh without the DoD is meaningless. Note also that the PV array does not change with DoD: the panels must replace the daily 10 kWh regardless of how deep the bank cycles.</p>
<h2>Autonomy is bought by the day</h2>
<table class="art"><tr><th>Autonomy (days)</th><th>Bank at 80% DoD (kWh)</th><th>Bank at 48 V (Ah)</th><th>Usable (kWh)</th></tr><tr><td>1</td><td>12.5</td><td>260</td><td>10.0</td></tr><tr><td>2</td><td>25.0</td><td>521</td><td>20.0</td></tr><tr><td>3</td><td>37.5</td><td>781</td><td>30.0</td></tr></table>
<p>Each extra day of autonomy costs another 12.5 kWh of bank at 80% DoD — the battery is where autonomy is paid for, not the panels. If a third day is only needed a few times a year, a small backup generator covering those spells is often cheaper than a permanently larger bank; that trade-off is a cost decision, not an arithmetic one.</p>
<h2>The winter check</h2>
<p>The 2.67 kWp array was sized at 5 peak sun hours. In a winter month at 3 peak sun hours, the same array delivers 2.67 × 3 × 0.75 = 6.0 kWh a day against a 10 kWh load — a 4.0 kWh daily deficit that empties the 20 kWh usable bank in 5 days even with some sun every day. Sizing the array for the winter month instead: 10 ÷ (3 × 0.75) = 4.44 kWp, which is 67% more panels. Off-grid arrays are sized on the worst month the house must live through; an annual-average sun figure designs a system that fails every winter.</p>
<h2>Second example: a larger house</h2>
<p>A house using 15 kWh a day, 3 days of autonomy, 80% DoD, 48 V, and 4.5 peak sun hours in the design month:</p>
<ul><li>Battery bank = 15 × 3 ÷ 0.80 = 56.25 kWh</li><li>In amp-hours: 56.25 × 1,000 ÷ 48 = 1,172 Ah at 48 V</li><li>PV array = 15 ÷ (4.5 × 0.75) = 4.44 kWp</li></ul>
<p>Usable energy is 56.25 × 0.80 = 45 kWh, exactly 3 days at 15 kWh. Notice the array matches the winter-sized array of the smaller house above: array size follows daily energy and sun, bank size follows daily energy and autonomy — the two halves of the system are sized by different inputs.</p>
<h2>Common mistakes</h2>
<ul><li>Sizing from watts instead of watt-hours. A 2,000 W load used 15 minutes a day is 0.5 kWh; a 100 W load running around the clock is 2.4 kWh. The small load needs five times the battery.</li><li>Comparing or adding amp-hours without the voltage. 100 Ah at 12 V is 1.2 kWh; at 48 V it is 4.8 kWh. Always convert to kWh before adding batteries of different voltages.</li><li>Ignoring the 0.75 loss allowance. Dividing 10 kWh by 5 sun hours gives a neat 2.00 kWp — which actually delivers 2.00 × 5 × 0.75 = 7.5 kWh a day. The 2.5 kWh daily deficit drains a 20 kWh usable bank in 8 days of perfect sun.</li><li>Using annual-average peak sun hours. The winter check above shows the result: a system that works from spring to autumn and dies in December.</li><li>Planning on 100% depth of discharge. At 100% the formula gives a 20 kWh bank for the example house, but no battery chemistry should be cycled to empty daily; the DoD you enter must be the one the battery can sustain for its rated life.</li><li>Forgetting that autonomy and array are separate decisions. More panels do not add a sunless day, and a bigger bank does not fix an undersized array in winter.</li></ul>
<h2>What this calculation does not cover</h2>
<p>This is an energy sizing: it sets the battery kWh and the array kWp. It does not size the inverter, which is chosen by peak and surge power (motor starting currents included), nor the charge controller, whose current rating follows the array and battery voltage. It does not check cable voltage drop, panel tilt and shading, battery ageing and temperature derating, or load growth — each needs its own check before buying. Treat the result as the correct first pass: daily kWh, autonomy and worst-month sun in; bank and array out.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. Watt-hours per day set the bank, worst-month sun sets the array, and depth of discharge decides how much nameplate you buy for the energy you will really use.</p>'''),
ar=dict(h1='كيف تحجّم نظاماً شمسياً منفصلاً عن الشبكة (بنك البطاريات والألواح)',
 title='تحجيم نظام شمسي منفصل عن الشبكة: بنك البطاريات والألواح | EngiGrid',
 desc='من الاستهلاك اليومي وأيام الاستقلال وعمق التفريغ إلى بنك البطاريات بالكيلوواط ساعي والأمبير ساعة، ثم الألواح من ساعات الشمس الفعلية، مع مثالين محلولين وفحص شتاء.',
 card='بنك البطاريات بالكيلوواط ساعي والأمبير ساعة وحجم الألواح، مع أمثلة محلولة وفحص شتاء.',
 body='''<p>النظام المنفصل عن الشبكة يُحجَّم بالطاقة لا بالقدرة. رقمان يقرران كل شيء تقريباً: كم كيلوواط ساعي يستهلك البيت في اليوم، وكم يوم بلا شمس يجب أن يحمله البنك. إذا صحّ هذان الرقمان، تبعهما بنك البطاريات والألواح من ثلاث معادلات قصيرة — وهي نفسها التي تستعملها الحاسبة.</p>
<h2>الخطوات</h2>
<ol><li>الاستهلاك اليومي (kWh/يوم): اجمع كل حمل على شكل واط × ساعات التشغيل ÷ 1,000. ثلاجة 100 واط تعمل 12 ساعة تساوي 1.2 kWh؛ وسخان 1,500 واط لساعتين يساوي 3 kWh. الواط وحده على اللوحة لا يقول شيئاً — الساعات هي التي تقول.</li><li>أيام الاستقلال: كم يوماً متتالياً بلا شمس تقريباً يجب أن يصمد النظام على البطارية وحدها. يومان نقطة بداية شائعة لبيت؛ والأحمال الحرجة قد تحتاج أكثر.</li><li>عمق التفريغ (DoD): الحصة التي تستعملها فعلياً من البطارية. الرصاصي يعيش أطول عند نحو 50%، والليثيوم يُستعمل عادةً عند 80 إلى 90%. الرقم الأعمق يشتري بنكاً أصغر وعمراً أقصر.</li><li>بنك البطاريات (kWh) = الاستهلاك اليومي × أيام الاستقلال ÷ عمق التفريغ. ثم حوّله إلى أمبير ساعة عند جهد نظامك: Ah = kWh × 1,000 ÷ V.</li><li>الألواح (kWp) = الاستهلاك اليومي ÷ (ساعات الشمس الفعلية × 0.75). الـ0.75 بدل خسائر بين الألواح والأحمال — المنظم ودورة البطارية والعاكس والأسلاك. استعمل ساعات شمس أسوأ شهر يجب أن تصمده، لا متوسط السنة (انظر فحص الشتاء أدناه، و<a href="/ar/articles/pv-yield-peak-sun-hours">دليل إنتاج الألواح</a> لشرح ساعات الشمس الفعلية).</li></ol>
'''+F('Battery bank (kWh) = Daily kWh x Autonomy days / DoD\nBattery bank (Ah) = kWh x 1,000 / System voltage\nPV array (kWp) = Daily kWh / (Peak sun hours x 0.75)')+'''
<h2>مثال محلول: بيت يستهلك 10 kWh يومياً</h2>
<p>بيت يستهلك 10 kWh في اليوم. استقلال يومان، بنك ليثيوم بعمق تفريغ 80%، نظام 48 فولت، 5 ساعات شمس فعلية:</p>
<ul><li>بنك البطاريات = 10 × 2 ÷ 0.80 = 25.0 kWh</li><li>بالأمبير ساعة: 25.0 × 1,000 ÷ 48 = 521 Ah عند 48 فولت</li><li>الألواح = 10 ÷ (5 × 0.75) = 2.67 kWp</li></ul>
<p>تحقق من البنك بالاتجاه الآخر: 25.0 kWh × 80% قابل للاستعمال = 20.0 kWh، و20.0 ÷ 10 kWh يومياً = 2.0 يوم. القسمة على عمق التفريغ هي ما يجعل البنك الاسمي أكبر من الطاقة التي ستسحبها منه فعلاً.</p>
<h2>من الكيلوواط ساعي إلى وحدات البطاريات</h2>
<p>البطاريات تُشترى وحدات، فحوّل البنك إلى وحدات كاملة وقرّب لأعلى. وحدة 48 فولت 100 Ah تحمل 48 × 100 ÷ 1,000 = 4.8 kWh. البنك 25.0 kWh يحتاج 25.0 ÷ 4.8 = 5.21 وحدة، أي 6 وحدات: 28.8 kWh مركّبة، و23.04 kWh قابلة للاستعمال عند عمق 80%، فيرتفع الاستقلال إلى 23.04 ÷ 10 = 2.30 يوم. التقريب لوحدات كاملة استقلال مجاني — لكن احسب البنك كله بالكيلوواط ساعي أولاً. الأمبير ساعة وحده يخدع: 521 Ah تساوي 25.0 kWh عند 48 فولت، لكنها 6.25 kWh فقط عند 12 فولت.</p>
<h2>عمق التفريغ يقرر حجم البنك</h2>
<p>البيت نفسه واليومان نفسهما، ويتغير فقط نوع البطارية وعمق تفريغه:</p>
<table class="art"><tr><th>عمق التفريغ</th><th>البنك (kWh)</th><th>البنك عند 48V (Ah)</th><th>القابل للاستعمال (kWh)</th><th>الألواح (kWp)</th></tr><tr><td>50% (رصاصي)</td><td>40.0</td><td>833</td><td>20.0</td><td>2.67</td></tr><tr><td>80% (ليثيوم)</td><td>25.0</td><td>521</td><td>20.0</td><td>2.67</td></tr><tr><td>90% (ليثيوم)</td><td>22.2</td><td>463</td><td>20.0</td><td>2.67</td></tr></table>
<p>الطاقة القابلة للاستعمال 20 kWh في كل صف — يثبّتها الحمل والاستقلال. عمق التفريغ يقرر فقط كم سعة اسمية تشتري للحصول عليها. البنك الرصاصي أكبر بـ60% من بنك الليثيوم عند 80% لخدمة مطابقة تماماً، ولهذا مقارنة البطاريات بالكيلوواط ساعي الاسمي دون عمق التفريغ بلا معنى. ولاحظ أن الألواح لا تتغير مع عمق التفريغ: على الألواح تعويض الـ10 kWh اليومية مهما عمّق البنك دورته.</p>
<h2>الاستقلال يُشترى باليوم</h2>
<table class="art"><tr><th>الاستقلال (يوم)</th><th>البنك عند عمق 80% (kWh)</th><th>البنك عند 48V (Ah)</th><th>القابل للاستعمال (kWh)</th></tr><tr><td>1</td><td>12.5</td><td>260</td><td>10.0</td></tr><tr><td>2</td><td>25.0</td><td>521</td><td>20.0</td></tr><tr><td>3</td><td>37.5</td><td>781</td><td>30.0</td></tr></table>
<p>كل يوم استقلال إضافي يكلف 12.5 kWh أخرى من البنك عند عمق 80% — البطارية هي حيث يُدفع ثمن الاستقلال، لا الألواح. فإذا احتجت اليوم الثالث مرات قليلة في السنة، غالباً ما يكون مولّد احتياطي صغير يغطي تلك الفترات أرخص من بنك أكبر دائماً؛ وتلك مفاضلة كلفة لا حساب.</p>
<h2>فحص الشتاء</h2>
<p>الألواح 2.67 kWp حُجّمت عند 5 ساعات شمس. في شهر شتاء بـ3 ساعات شمس، تعطي الألواح نفسها 2.67 × 3 × 0.75 = 6.0 kWh يومياً مقابل حمل 10 kWh — عجز 4.0 kWh كل يوم يفرّغ البنك القابل للاستعمال 20 kWh في 5 أيام ولو جاءت شمس كل يوم. تحجيم الألواح لشهر الشتاء بدلاً من ذلك: 10 ÷ (3 × 0.75) = 4.44 kWp، أي ألواح أكثر بـ67%. ألواح المنفصل تُحجَّم على أسوأ شهر يجب أن يعيشه البيت؛ رقم شمس بمتوسط السنة يصمّم نظاماً يفشل كل شتاء.</p>
<h2>مثال ثانٍ: بيت أكبر</h2>
<p>بيت يستهلك 15 kWh يومياً، استقلال 3 أيام، عمق تفريغ 80%، 48 فولت، و4.5 ساعة شمس في شهر التصميم:</p>
<ul><li>بنك البطاريات = 15 × 3 ÷ 0.80 = 56.25 kWh</li><li>بالأمبير ساعة: 56.25 × 1,000 ÷ 48 = 1,172 Ah عند 48 فولت</li><li>الألواح = 15 ÷ (4.5 × 0.75) = 4.44 kWp</li></ul>
<p>الطاقة القابلة للاستعمال 56.25 × 0.80 = 45 kWh، أي 3 أيام تماماً عند 15 kWh. لاحظ أن الألواح تطابق ألواح البيت الأصغر المحجّمة للشتاء أعلاه: حجم الألواح يتبع الطاقة اليومية والشمس، وحجم البنك يتبع الطاقة اليومية والاستقلال — نصفا النظام يُحجَّمان بمدخلين مختلفين.</p>
<h2>أخطاء شائعة</h2>
<ul><li>التحجيم من الواط بدل الواط ساعي. حمل 2,000 واط يُستعمل 15 دقيقة يومياً يساوي 0.5 kWh؛ وحمل 100 واط يعمل على مدار الساعة يساوي 2.4 kWh. الحمل الصغير يحتاج خمسة أضعاف البطارية.</li><li>مقارنة الأمبير ساعة أو جمعها دون الجهد. 100 Ah عند 12 فولت تساوي 1.2 kWh؛ وعند 48 فولت تساوي 4.8 kWh. حوّل دائماً إلى kWh قبل جمع بطاريات بجهود مختلفة.</li><li>إهمال بدل الخسائر 0.75. قسمة 10 kWh على 5 ساعات شمس تعطي 2.00 kWp مرتبة — تعطي فعلياً 2.00 × 5 × 0.75 = 7.5 kWh يومياً. العجز اليومي 2.5 kWh يستنزف بنكاً قابلاً للاستعمال 20 kWh في 8 أيام من الشمس المثالية.</li><li>استعمال ساعات شمس بمتوسط السنة. فحص الشتاء أعلاه يبين النتيجة: نظام يعمل من الربيع إلى الخريف ويموت في كانون الأول.</li><li>التخطيط على عمق تفريغ 100%. عند 100% تعطي المعادلة بنكاً 20 kWh لبيت المثال، لكن لا نوع بطارية ينبغي أن يُفرَّغ حتى الفراغ يومياً؛ العمق الذي تدخله يجب أن يكون ما تصمده البطارية لعمرها المقنّن.</li><li>نسيان أن الاستقلال والألواح قراران منفصلان. ألواح أكثر لا تضيف يوماً بلا شمس، وبنك أكبر لا يصلح ألواحاً ناقصة في الشتاء.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>هذا تحجيم طاقة: يحدد كيلوواط ساعي البطارية وكيلوواط ذروة الألواح. لا يحجّم العاكس، الذي يُختار بالقدرة القصوى والتيارات الاندفاعية (تيارات إقلاع المحركات ضمناً)، ولا منظم الشحن، الذي يتبع تياره المقنّن الألواح وجهد البطارية. ولا يفحص هبوط جهد الكابلات، ولا ميل الألواح وتظليلها، ولا شيخوخة البطارية وتخفيضها بالحرارة، ولا نمو الأحمال — كلٌّ منها يحتاج فحصه قبل الشراء. عامل النتيجة مروراً أول صحيحاً: استهلاك يومي واستقلال وشمس أسوأ شهر في الداخل؛ بنك وألواح في الخارج.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. الواط ساعي اليومي يحدد البنك، وشمس أسوأ شهر تحدد الألواح، وعمق التفريغ يقرر كم اسماً تشتري للطاقة التي ستستعملها حقاً.</p>'''))

ARTICLES['air-changes-per-hour-ach']=dict(tool='/air-changes',
en=dict(h1='How to calculate air changes per hour (ACH) for a room',
 title='Air Changes per Hour (ACH): Flow, Volume and Worked Examples | EngiGrid',
 desc='ACH from room volume and air flow, the flow a target ACH needs, minutes per air change, and why ACH hides occupancy — with worked examples for an office, a kitchen and a bathroom.',
 card='ACH from volume and flow, the flow a target needs, and why the same ACH can serve very different occupancy.',
 body='''<p>Air changes per hour answers one narrow question: how many times per hour does the ventilation flow pass a volume equal to the room volume? It is a ratio of flow to volume, nothing more. Used that way it is exact and useful. Used as a comfort or fresh-air guarantee, it misleads — the examples below show both sides, with the same formulas the calculator uses.</p>
<h2>The steps</h2>
<ol><li>Room volume (m³) = length × width × ceiling height. Height is part of the volume: two rooms with the same floor area and different heights need different flows for the same ACH.</li><li>Air flow in m³/h. If your fan or grille figure is in litres per second, multiply by 3.6 to get m³/h; to go back, divide by 3.6.</li><li>ACH = flow (m³/h) ÷ volume (m³).</li><li>Run it backwards for a target: flow needed (m³/h) = target ACH × volume.</li><li>Minutes per nominal air change = 60 ÷ ACH.</li></ol>
'''+F('ACH = Flow (m3/h) / Volume (m3)\nFlow needed (m3/h) = Target ACH x Volume (m3)\nFlow (L/s) = Flow (m3/h) / 3.6\nMinutes per air change = 60 / ACH')+'''
<h2>Worked example: an office</h2>
<p>An office is 10 m × 6 m with a 3 m ceiling, so its volume is 10 × 6 × 3 = 180 m³. The ventilation supplies 540 m³/h:</p>
<ul><li>ACH = 540 ÷ 180 = 3.00 air changes per hour</li><li>Flow in litres per second: 540 ÷ 3.6 = 150 L/s</li><li>Minutes per nominal change: 60 ÷ 3 = 20 minutes</li></ul>
<p>Check it backwards: a target of 2 ACH in the same room needs 2 × 180 = 360 m³/h (100 L/s), and 6 ACH needs 1,080 m³/h (300 L/s). The flow scales in direct proportion to the ACH target — there is no other input hiding in the formula.</p>
<h2>What a change of flow does</h2>
<table class="art"><tr><th>Flow (m³/h)</th><th>Flow (L/s)</th><th>ACH in 180 m³</th><th>Minutes per change</th></tr><tr><td>360</td><td>100</td><td>2.00</td><td>30</td></tr><tr><td>540</td><td>150</td><td>3.00</td><td>20</td></tr><tr><td>720</td><td>200</td><td>4.00</td><td>15</td></tr><tr><td>1,080</td><td>300</td><td>6.00</td><td>10</td></tr></table>
<p>Every row is the same room. Doubling the flow doubles the ACH and halves the time per change. If a measured room feels stuffy at a calculated 3 ACH, the arithmetic is rarely the problem: check whether the installed fan actually delivers its catalogue flow against the duct resistance, and whether the air reaches the occupied zone instead of short-circuiting from inlet to outlet. Once the flow is known, the <a href="/articles/duct-size-velocity">duct size guide</a> turns it into a duct diameter at a chosen velocity.</p>
<h2>Second example: a kitchen fan</h2>
<p>A kitchen 4 m × 3 m × 2.7 m has a volume of 32.4 m³. For a target of 8 ACH the extract must be 8 × 32.4 = 259.2 m³/h, which is 72 L/s, with 7.5 minutes per nominal change. A fan rated 200 m³/h gives 200 ÷ 32.4 = 6.17 ACH (55.6 L/s); a 300 m³/h fan gives 9.26 ACH (83.3 L/s). The target range matters more than the third decimal: at 6 ACH the same kitchen needs 194.4 m³/h, and at 10 ACH it needs 324 m³/h, so the fan choice should be made against the range your local code or design brief requires, then checked with the formula.</p>
<h2>Third example: a bathroom extract</h2>
<p>A bathroom 2.5 m × 2 m × 2.4 m has a volume of 12 m³. An extract of 60 m³/h gives 60 ÷ 12 = 5.00 ACH (16.7 L/s, 12 minutes per change). Raising the extract to 90 m³/h gives 7.50 ACH (25 L/s, 8 minutes). Small rooms reach high ACH numbers with modest fans because the volume in the denominator is small — which is why a bathroom and an office should never be compared by ACH alone.</p>
<h2>ACH hides occupancy</h2>
<p>The office example delivers 150 L/s. Shared by 10 people that is 15 L/s per person; shared by 20 people it is 7.5 L/s per person; by 25 people, 6 L/s per person. The ACH stays 3.00 in all three cases, because people do not appear in the formula. Fresh-air needs grow with occupancy and activity, so an ACH figure must always be checked against the per-person or per-area requirement of the applicable code or brief. ACH tells you how fast the room volume is being replaced; it does not tell you whether the air is enough for the people in it.</p>
<h2>One air change is not a complete replacement</h2>
<p>Minutes per change is a nominal time, not a purge guarantee. In a perfectly mixed room the fraction of the original air remaining falls exponentially: after one nominal air change about 63% has been replaced (1 − e⁻¹), and after three nominal changes about 95% (1 − e⁻³). Real rooms mix imperfectly — supply air can short-circuit to the extract and corners can stagnate — so a room at 3 ACH does not become completely fresh in 20 minutes. Treat the time per change as a comparison figure between designs, not as a promise about any particular corner of the room.</p>
<h2>Common mistakes</h2>
<ul><li>Using floor area instead of volume. A 60 m² room at 480 m³/h is 2.96 ACH with a 2.7 m ceiling (162 m³) but only 2.00 ACH with a 4 m ceiling (240 m³). Same floor, same fan, different answer.</li><li>Mixing up L/s and m³/h. Entering 150 as m³/h when the fan delivers 150 L/s gives 0.83 ACH for the office instead of 3.00 — an error of exactly 3.6 times, in whichever direction hurts.</li><li>Comparing rooms of different sizes by ACH alone. The bathroom above reaches 5 ACH with 60 m³/h; the office needs 900 m³/h for the same 5 ACH.</li><li>Reading ACH as a comfort measure. Two rooms at the same ACH can feel very different depending on where air enters and leaves, its temperature, and what the occupants are doing.</li><li>Using the fan catalogue flow as the installed flow. Duct bends, grilles and filters all add resistance; the delivered flow in the room is what belongs in the formula.</li></ul>
<h2>Typical ranges — and their limits</h2>
<p>As orientation only, the calculator notes typical values of 1 to 2 ACH for an office, 4 to 6 for a bathroom, 6 to 10 for a kitchen, and 2 to 4 for a workshop. These are starting points for a first check, not design requirements: the governing figure is the one in your local code or project brief, and for kitchens and toilets an extract rate in L/s is often specified directly. Where a code gives a per-person fresh-air rate, that rate — multiplied by the design occupancy — sets the flow, and the ACH is then a result to report, not the input.</p>
<h2>What this calculation does not cover</h2>
<p>ACH does not size the fan against duct pressure, does not check air distribution, noise, draughts or thermal comfort, and does not account for infiltration through doors and windows, which can add or subtract a large share of the real exchange. It also does not handle pollutant sources directly: a room with a strong moisture or contaminant source needs a source-based check, not a volume ratio. Use ACH for what it is — an exact flow-to-volume ratio — then carry the flow into the <a href="/articles/duct-size-velocity">duct sizing</a> and <a href="/articles/cooling-load-room">cooling load</a> checks that decide whether the system works.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. Volume sets the denominator, flow sets the numerator, and occupancy — the input ACH cannot see — decides whether the result is enough.</p>'''),
ar=dict(h1='كيف تحسب تبديلات الهواء في الساعة (ACH) لغرفة',
 title='تبديلات الهواء في الساعة ACH: التدفق والحجم وأمثلة محلولة | EngiGrid',
 desc='حساب ACH من حجم الغرفة وتدفق الهواء، والتدفق الذي يحتاجه هدف معين، والدقائق لكل تبديل، ولماذا يخفي ACH عدد الأشخاص — مع أمثلة محلولة لمكتب ومطبخ وحمام.',
 card='حساب ACH من الحجم والتدفق، والتدفق الذي يحتاجه الهدف، ولماذا يخدم نفس الرقم إشغالاً مختلفاً جداً.',
 body='''<p>تبديلات الهواء في الساعة تجيب عن سؤال ضيق واحد: كم مرة في الساعة يمرّر تدفق التهوية حجماً يساوي حجم الغرفة؟ هي نسبة تدفق إلى حجم، لا أكثر. بهذا الاستعمال هي دقيقة ومفيدة. أما إذا استُعملت ضماناً للراحة أو للهواء النقي فهي مضللة — والأمثلة أدناه تبيّن الوجهين، بنفس معادلات الحاسبة.</p>
<h2>الخطوات</h2>
<ol><li>حجم الغرفة (م³) = الطول × العرض × ارتفاع السقف. الارتفاع جزء من الحجم: غرفتان بنفس مساحة الأرضية وارتفاعين مختلفين تحتاجان تدفقين مختلفين لنفس ACH.</li><li>تدفق الهواء بالمتر المكعب في الساعة. إذا كان رقم المروحة أو الشبك باللتر في الثانية، اضربه بـ3.6 لتحصل على م³/سا؛ وللعودة اقسم على 3.6.</li><li>ACH = التدفق (م³/سا) ÷ الحجم (م³).</li><li>اعكسها للهدف: التدفق اللازم (م³/سا) = ACH الهدف × الحجم.</li><li>الدقائق لكل تبديل اسمي = 60 ÷ ACH.</li></ol>
'''+F('ACH = Flow (m3/h) / Volume (m3)\nFlow needed (m3/h) = Target ACH x Volume (m3)\nFlow (L/s) = Flow (m3/h) / 3.6\nMinutes per air change = 60 / ACH')+'''
<h2>مثال محلول: مكتب</h2>
<p>مكتب 10م × 6م بسقف 3م، فحجمه 10 × 6 × 3 = 180 م³. التهوية تعطي 540 م³/سا:</p>
<ul><li>ACH = 540 ÷ 180 = 3.00 تبديلات في الساعة</li><li>التدفق باللتر في الثانية: 540 ÷ 3.6 = 150 لتر/ث</li><li>الدقائق لكل تبديل اسمي: 60 ÷ 3 = 20 دقيقة</li></ul>
<p>تحقق بالعكس: هدف 2 ACH في نفس الغرفة يحتاج 2 × 180 = 360 م³/سا (100 لتر/ث)، و6 ACH يحتاج 1,080 م³/سا (300 لتر/ث). التدفق يتناسب طردياً مع هدف ACH — ولا مدخل آخر يختبئ في المعادلة.</p>
<h2>ماذا يفعل تغيير التدفق</h2>
<table class="art"><tr><th>التدفق (م³/سا)</th><th>التدفق (لتر/ث)</th><th>ACH في 180م³</th><th>الدقائق لكل تبديل</th></tr><tr><td>360</td><td>100</td><td>2.00</td><td>30</td></tr><tr><td>540</td><td>150</td><td>3.00</td><td>20</td></tr><tr><td>720</td><td>200</td><td>4.00</td><td>15</td></tr><tr><td>1,080</td><td>300</td><td>6.00</td><td>10</td></tr></table>
<p>كل سطر هو نفس الغرفة. مضاعفة التدفق تضاعف ACH وتنصّف زمن التبديل. إذا بدت غرفة مقاسة خانقة عند ACH محسوب 3، فالحساب نادراً هو المشكلة: تحقق إن كانت المروحة المركبة تعطي فعلاً تدفق كتالوجها ضد مقاومة المجاري، وإن كان الهواء يصل منطقة الإشغال بدل أن يقصّر من المدخل إلى المخرج. وبعد معرفة التدفق، يحوّله <a href="/ar/articles/duct-size-velocity">دليل مقاس المجاري</a> إلى قطر مجرى عند سرعة مختارة.</p>
<h2>مثال ثانٍ: مروحة مطبخ</h2>
<p>مطبخ 4م × 3م × 2.7م حجمه 32.4 م³. لهدف 8 ACH يجب أن يكون السحب 8 × 32.4 = 259.2 م³/سا، أي 72 لتر/ث، مع 7.5 دقائق لكل تبديل اسمي. مروحة 200 م³/سا تعطي 200 ÷ 32.4 = 6.17 ACH (55.6 لتر/ث)؛ ومروحة 300 م³/سا تعطي 9.26 ACH (83.3 لتر/ث). مجال الهدف أهم من الرقم العشري الثالث: عند 6 ACH يحتاج المطبخ نفسه 194.4 م³/سا، وعند 10 ACH يحتاج 324 م³/سا، فيُختار مقاس المروحة على المجال الذي يطلبه الكود المحلي أو موجز التصميم، ثم يُتحقق بالمعادلة.</p>
<h2>مثال ثالث: سحب حمام</h2>
<p>حمام 2.5م × 2م × 2.4م حجمه 12 م³. سحب 60 م³/سا يعطي 60 ÷ 12 = 5.00 ACH (16.7 لتر/ث، 12 دقيقة لكل تبديل). ورفع السحب إلى 90 م³/سا يعطي 7.50 ACH (25 لتر/ث، 8 دقائق). الغرف الصغيرة تصل أرقام ACH عالية بمراوح متواضعة لأن الحجم في المقام صغير — ولهذا لا يُقارن حمام بمكتب بـACH وحده أبداً.</p>
<h2>ACH يخفي الإشغال</h2>
<p>مثال المكتب يعطي 150 لتر/ث. مقسومة على 10 أشخاص تساوي 15 لتر/ث للشخص؛ وعلى 20 شخصاً تساوي 7.5 لتر/ث للشخص؛ وعلى 25 شخصاً 6 لتر/ث للشخص. ويبقى ACH عند 3.00 في الحالات الثلاث، لأن الأشخاص لا يظهرون في المعادلة. حاجة الهواء النقي تكبر مع الإشغال والنشاط، فيجب دائماً فحص رقم ACH ضد متطلب الشخص أو المساحة في الكود أو الموجز المطبق. ACH يقول لك كم بسرعة يُستبدل حجم الغرفة؛ ولا يقول إن كان الهواء كافياً لمن فيها.</p>
<h2>تبديل واحد ليس استبدالاً كاملاً</h2>
<p>الدقائق لكل تبديل زمن اسمي، لا ضمان تطهير. في غرفة مخلوطة تماماً تهبط حصة الهواء الأصلي الباقية أسياً: بعد تبديل اسمي واحد يكون نحو 63% قد استُبدل (1 − e⁻¹)، وبعد ثلاثة تبديلات اسمية نحو 95% (1 − e⁻³). والغرف الحقيقية تخلط بنقص — قد يقصّر هواء التغذية إلى السحب وقد تركد الزوايا — فغرفة عند 3 ACH لا تصبح نقية تماماً في 20 دقيقة. عامل زمن التبديل رقم مقارنة بين التصاميم، لا وعداً عن أي زاوية بعينها في الغرفة.</p>
<h2>أخطاء شائعة</h2>
<ul><li>استعمال مساحة الأرضية بدل الحجم. غرفة 60م² عند 480 م³/سا تساوي 2.96 ACH بسقف 2.7م (162م³) لكن 2.00 ACH فقط بسقف 4م (240م³). نفس الأرضية، نفس المروحة، جواب مختلف.</li><li>الخلط بين لتر/ث وم³/سا. إدخال 150 على أنها م³/سا بينما المروحة تعطي 150 لتر/ث يعطي 0.83 ACH للمكتب بدل 3.00 — خطأ بمقدار 3.6 مرة بالضبط، في أي اتجاه يؤذي.</li><li>مقارنة غرف مختلفة الأحجام بـACH وحده. الحمام أعلاه يصل 5 ACH بـ60 م³/سا؛ والمكتب يحتاج 900 م³/سا لنفس 5 ACH.</li><li>قراءة ACH مقياس راحة. غرفتان بنفس ACH قد تختلفان إحساساً كثيراً بحسب أين يدخل الهواء ويخرج وحرارته وما يفعله الشاغلون.</li><li>استعمال تدفق كتالوج المروحة على أنه التدفق المركب. أكواع المجاري والشبوك والفلاتر تضيف مقاومة كلها؛ والتدفق المسلَّم في الغرفة هو ما ينتمي إلى المعادلة.</li></ul>
<h2>مجالات معتادة — وحدودها</h2>
<p>للتوجيه فقط، تذكر الحاسبة قيماً معتادة: 1 إلى 2 ACH للمكتب، و4 إلى 6 للحمام، و6 إلى 10 للمطبخ، و2 إلى 4 للورشة. هذه نقاط بداية لفحص أول، لا متطلبات تصميم: الرقم الحاكم هو ما في الكود المحلي أو موجز المشروع، وللمطابخ والمراحيض يُحدد معدل السحب باللتر/ث مباشرة غالباً. وحيث يعطي كود معدل هواء نقي للشخص، فذلك المعدل — مضروباً بالإشغال التصميمي — يحدد التدفق، ويصبح ACH عندها نتيجة تُذكر لا مدخلاً.</p>
<h2>ما لا يشمله هذا الحساب</h2>
<p>ACH لا يحجّم المروحة ضد ضغط المجاري، ولا يفحص توزيع الهواء ولا الضجيج ولا التيارات ولا الراحة الحرارية، ولا يحسب التسرب عبر الأبواب والنوافذ الذي قد يضيف أو ينقص حصة كبيرة من التبادل الحقيقي. ولا يعالج مصادر الملوثات مباشرة: غرفة فيها مصدر رطوبة أو ملوثات قوي تحتاج فحصاً على أساس المصدر لا نسبة حجم. استعمل ACH لما هو — نسبة تدفق إلى حجم دقيقة — ثم احمل التدفق إلى فحصي <a href="/ar/articles/duct-size-velocity">تحجيم المجاري</a> و<a href="/ar/articles/cooling-load-room">حمل التبريد</a> اللذين يقرران إن كان النظام يعمل.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. الحجم يحدد المقام، والتدفق يحدد البسط، والإشغال — المدخل الذي لا يراه ACH — يقرر إن كانت النتيجة كافية.</p>'''))

ARTICLES['bearing-rating-life-l10']=dict(tool='/bearing-life',
en=dict(h1='How to calculate bearing rating life (L10)',
 title='Bearing Rating Life L10: C, P, Speed and Worked Examples | EngiGrid',
 desc='Bearing L10 life from dynamic capacity C, equivalent load P and speed: million revolutions, hours, the capacity a target life needs, and why 10% more load costs 25% of the life.',
 card='L10 life from C, P and speed, the capacity a 20,000-hour target needs, and the cube law behind load sensitivity.',
 body='''<p>Bearing rating life L10 answers a statistical question: how long will a bearing run before fatigue failure becomes likely? L10 is the life that 90% of a large group of identical bearings reach or exceed under the same conditions — which also means 10% are expected to fail before it. It is not a guarantee and not an average. What makes the calculation unforgiving is the cube law: life depends on the cube of the capacity-to-load ratio, so small load changes move the answer a long way. The examples below use the same formulas as the calculator.</p>
<h2>The steps</h2>
<ol><li>Dynamic load rating C (kN) from the bearing catalogue. C is defined as the constant load at which the rating life is exactly one million revolutions.</li><li>Equivalent dynamic load P (kN). This is not just the radial load: the catalogue combines radial and axial load into one equivalent value, P = X·Fr + Y·Fa, with factors X and Y for the bearing type. The calculator takes P directly, so work it out from the catalogue first.</li><li>Speed n (rpm).</li><li>Rating life in million revolutions: L10 = (C ÷ P)³ for ball bearings.</li><li>Rating life in hours: L10h = L10 × 10⁶ ÷ (60 × n).</li><li>Run it backwards for a target life: C needed = P × (60 × n × h ÷ 10⁶)^(1/3), where h is the target in hours.</li></ol>
'''+F("""L10 = (C / P)^3   million revolutions   (ball bearings)
L10h = L10 x 10^6 / (60 x n)   hours
C needed = P x (60 x n x h / 10^6)^(1/3)   kN""")+'''
<h2>Worked example: a bearing that looks big enough</h2>
<p>A ball bearing with C = 30 kN carries an equivalent load P = 5 kN at 1,500 rpm:</p>
<ul><li>C ÷ P = 30 ÷ 5 = 6.00</li><li>L10 = 6³ = 216 million revolutions</li><li>L10h = 216 × 10⁶ ÷ (60 × 1,500) = 2,400 hours</li></ul>
<p>Now set a target of 20,000 hours at the same load and speed. The capacity needed is 5 × (60 × 1,500 × 20,000 ÷ 10⁶)^(1/3) = 60.8 kN — just over double the bearing in hand. Check the neighbours: a bearing with C = 60 kN gives 1,728 million revolutions and 19,200 hours, still short of the target; C = 65 kN gives 2,197 million revolutions and 24,411 hours. The 30 kN bearing is not slightly undersized for this duty, it is a different class of bearing. In calendar terms, a machine running about 8,000 hours a year uses up 2,400 hours in roughly three to four months, while 20,000 hours is about two and a half years.</p>
<h2>The cube law: what load does to life</h2>
<table class="art"><tr><th>P (kN)</th><th>C ÷ P</th><th>L10 (million rev)</th><th>L10h at 1,500 rpm</th></tr><tr><td>2.5</td><td>12.00</td><td>1,728</td><td>19,200</td></tr><tr><td>4.0</td><td>7.50</td><td>421.9</td><td>4,688</td></tr><tr><td>5.0</td><td>6.00</td><td>216.0</td><td>2,400</td></tr><tr><td>5.5</td><td>5.45</td><td>162.3</td><td>1,803</td></tr><tr><td>10.0</td><td>3.00</td><td>27.0</td><td>300</td></tr></table>
<p>Every row is the same C = 30 kN bearing at 1,500 rpm. Halving the load multiplies life by eight; doubling it divides life by eight. Even a 10% load increase, from 5.0 to 5.5 kN, cuts life from 2,400 to 1,803 hours — about 25% gone. This is why belt tension, misalignment and underestimated axial load matter so much in practice: they raise P, and the cube does the rest. If a drive upgrade changes the load on the shaft, the <a href="/articles/pump-power-motor-size">pump power and motor size guide</a> is a useful cross-check on the machine side before you re-rate the bearing.</p>
<h2>Speed spends revolutions faster</h2>
<p>The 216 million revolutions do not change with speed; only the hours do. The same bearing at P = 5 kN lasts 4,800 hours at 750 rpm, 2,400 hours at 1,500 rpm, and 1,200 hours at 3,000 rpm. Revolutions are the currency, hours are the exchange rate. The required capacity for a 20,000-hour target at P = 5 kN follows the same logic: 48.3 kN at 750 rpm, 60.8 kN at 1,500 rpm, and 76.6 kN at 3,000 rpm. Compare bearings at the same speed, or compare them in revolutions — never compare hours across different speeds. Speed changes also move fan and pump loads, which the <a href="/articles/fan-laws-speed-power">fan laws guide</a> quantifies.</p>
<h2>What a target life costs in capacity</h2>
<table class="art"><tr><th>Target life (h)</th><th>Total revolutions (million)</th><th>C needed at P = 5 kN, 1,500 rpm</th></tr><tr><td>5,000</td><td>450</td><td>38.3 kN</td></tr><tr><td>20,000</td><td>1,800</td><td>60.8 kN</td></tr><tr><td>40,000</td><td>3,600</td><td>76.6 kN</td></tr></table>
<p>Doubling the target life multiplies the required capacity by only the cube root of two, about 1.26 — 60.8 kN becomes 76.6 kN. Capacity is cheap insurance in cube-root terms; the expensive mistake is the opposite one, picking a bearing whose C/P looks comfortable and discovering it delivers an eighth of the hours. Note also that 40,000 hours at 1,500 rpm and 20,000 hours at 3,000 rpm need the same 76.6 kN, because both ask for 3,600 million revolutions. The calculator default target of 20,000 hours suits many general machines; equipment that runs continuously, or is hard to access for replacement, is usually specified higher.</p>
<h2>What L10 does not promise</h2>
<p>L10 is a fatigue statistic, not a service guarantee. In a group of identical bearings, about one in ten is expected to show fatigue failure before L10, while the median life of the group is typically around five times L10 — for the worked example, roughly 12,000 hours. That spread is exactly why critical machines are specified with margin above the calculated need rather than at it. The basic rating also assumes clean lubricant of adequate viscosity, correct mounting, proper fits and alignment. Dirt, water, starved or degraded grease, and misalignment all shorten real life below the basic rating, sometimes drastically; standards handle this with a modified-life factor that the basic formula does not include. Treat the calculator result as the fatigue ceiling under good conditions, then judge how far your conditions fall short of good.</p>
<h2>Ball bearings and roller bearings use different exponents</h2>
<p>The calculator uses the exponent 3, which is the ball-bearing value. Roller bearings use the exponent 10/3 (about 3.33). At the same C ÷ P = 6, a hand check with the roller exponent gives 6^(10/3) = 392.5 million revolutions, or 4,361 hours at 1,500 rpm — longer than the ball bearing's 2,400 hours, because line contact spreads the load. Do not read a roller bearing's life off the ball formula, and do not compare a ball and a roller bearing by C alone: the exponent is part of the rating.</p>
<h2>Common mistakes</h2>
<ul><li>Using the static load rating C0 in place of the dynamic rating C. C0 belongs to a separate static safety check for slow, oscillating or stationary heavy loads; it is not the input to the life formula.</li><li>Entering the radial load as P when an axial load is present. P must be the equivalent dynamic load from the catalogue combination; skipping the axial part understates P and overstates life by the cube of the error.</li><li>Reading L10 as a guaranteed minimum life. Ten percent of bearings fail earlier by definition of the statistic; plan replacement and spares accordingly.</li><li>Comparing hours at different speeds. The same bearing shows 4,800 hours at 750 rpm and 1,200 hours at 3,000 rpm with identical fatigue life in revolutions.</li><li>Treating a 10% load rise as a 10% life loss. The cube makes it about 25%: 2,400 hours becomes 1,803 hours in the example above.</li><li>Applying the ball-bearing exponent 3 to a roller bearing, which uses 10/3.</li></ul>
<h2>What this calculation does not cover</h2>
<p>The basic L10 calculation does not check static safety (C0 against the maximum static load), limiting speed, cage and seal limits, fits and internal clearance, lubricant film thickness and relubrication intervals, or temperature derating. It also assumes the load P is steady; shock loads, starts and stops, and variable duty need an equivalent-load treatment over the duty cycle before the formula means anything. Use L10 to size the bearing against fatigue, then carry the choice through the catalogue checks for fits, lubrication and static safety that decide whether it survives in the machine.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. C sets the ceiling, P spends it by the cube, and speed decides how fast the hours run out.</p>'''),
ar=dict(h1='كيف تحسب عمر الرولمان الأساسي L10',
 title='عمر الرولمان L10: السعة والحمل والسرعة وأمثلة محلولة | EngiGrid',
 desc='حساب عمر الرولمان الأساسي L10 من السعة الديناميكية C والحمل المكافئ P والسرعة: ملايين الدورات والساعات، والسعة التي يحتاجها عمر مستهدف، ولماذا يكلّف حمل أكبر بـ10% ربع العمر.',
 card='عمر L10 من C وP والسرعة، والسعة التي يحتاجها هدف 20,000 ساعة، وقانون التكعيب خلف حساسية الحمل.',
 body='''<p>عمر الرولمان الأساسي L10 يجيب عن سؤال إحصائي: كم يعمل الرولمان (المحمل) قبل أن يصبح فشل التعب مرجحاً؟ L10 هو العمر الذي تصل إليه أو تتجاوزه 90% من مجموعة كبيرة من الرولمانات المتطابقة في نفس الظروف — ما يعني أيضاً أن 10% يُتوقع أن تفشل قبله. هو ليس ضماناً وليس متوسطاً. وما يجعل الحساب قاسياً هو قانون التكعيب: العمر يعتمد على مكعب نسبة السعة إلى الحمل، فتغييرات صغيرة في الحمل تحرّك الجواب كثيراً. والأمثلة أدناه بنفس معادلات الحاسبة.</p>
<h2>الخطوات</h2>
<ol><li>السعة الديناميكية C (kN) من كتالوج الرولمان. تُعرَّف C بأنها الحمل الثابت الذي يكون عنده العمر الأساسي مليون دورة بالضبط.</li><li>الحمل الديناميكي المكافئ P (kN). هذا ليس الحمل القطري وحده: الكتالوج يجمع الحملين القطري والمحوري في قيمة مكافئة واحدة، P = X·Fr + Y·Fa، بمعاملين X وY بحسب نوع الرولمان. الحاسبة تأخذ P مباشرة، فاحسبه من الكتالوج أولاً.</li><li>السرعة n (لفة/د).</li><li>العمر الأساسي بملايين الدورات: L10 = (C ÷ P)³ لرولمانات الكرات.</li><li>العمر الأساسي بالساعات: L10h = L10 × 10⁶ ÷ (60 × n).</li><li>اعكسها لعمر مستهدف: السعة اللازمة = P × (60 × n × h ÷ 10⁶)^(1/3)، حيث h العمر المستهدف بالساعات.</li></ol>
'''+F("""L10 = (C / P)^3   million revolutions   (ball bearings)
L10h = L10 x 10^6 / (60 x n)   hours
C needed = P x (60 x n x h / 10^6)^(1/3)   kN""")+'''
<h2>مثال محلول: رولمان يبدو كبيراً بما يكفي</h2>
<p>رولمان كرات سعته C = 30 kN يحمل حملاً مكافئاً P = 5 kN عند 1,500 لفة/د:</p>
<ul><li>C ÷ P = 30 ÷ 5 = 6.00</li><li>L10 = 6³ = 216 مليون دورة</li><li>L10h = 216 × 10⁶ ÷ (60 × 1,500) = 2,400 ساعة</li></ul>
<p>الآن ضع هدفاً 20,000 ساعة بنفس الحمل والسرعة. السعة اللازمة هي 5 × (60 × 1,500 × 20,000 ÷ 10⁶)^(1/3) = 60.8 kN — أكثر من ضعف الرولمان الموجود بقليل. تحقق من الجيران: رولمان بسعة C = 60 kN يعطي 1,728 مليون دورة و19,200 ساعة، ما زال دون الهدف؛ وC = 65 kN يعطي 2,197 مليون دورة و24,411 ساعة. رولمان الـ30 kN ليس أصغر قليلاً من هذه الخدمة، بل هو من صنف آخر تماماً. وبتقويم الأيام: آلة تعمل نحو 8,000 ساعة في السنة تستهلك 2,400 ساعة في ثلاثة إلى أربعة أشهر تقريباً، بينما 20,000 ساعة تساوي سنتين ونصفاً تقريباً.</p>
<h2>قانون التكعيب: ماذا يفعل الحمل بالعمر</h2>
<table class="art"><tr><th>P (kN)</th><th>C ÷ P</th><th>L10 (مليون دورة)</th><th>L10h عند 1,500 لفة/د</th></tr><tr><td>2.5</td><td>12.00</td><td>1,728</td><td>19,200</td></tr><tr><td>4.0</td><td>7.50</td><td>421.9</td><td>4,688</td></tr><tr><td>5.0</td><td>6.00</td><td>216.0</td><td>2,400</td></tr><tr><td>5.5</td><td>5.45</td><td>162.3</td><td>1,803</td></tr><tr><td>10.0</td><td>3.00</td><td>27.0</td><td>300</td></tr></table>
<p>كل سطر هو نفس رولمان C = 30 kN عند 1,500 لفة/د. تنصيف الحمل يضاعف العمر ثماني مرات؛ ومضاعفته تقسم العمر على ثمانية. وحتى زيادة حمل بـ10%، من 5.0 إلى 5.5 kN، تقصّ العمر من 2,400 إلى 1,803 ساعات — نحو 25% ضاعت. لهذا يهمّ شدّ السير وسوء الاستقامة والحمل المحوري المقدَّر بأقل من حقيقته كل هذا القدر عملياً: إنها ترفع P، والمكعب يفعل الباقي. وإذا غيّرت ترقيةُ إدارةٍ الحملَ على العمود، ف<a href="/ar/articles/pump-power-motor-size">دليل قدرة المضخة ومقاس المحرك</a> فحص متقاطع مفيد من جهة الآلة قبل إعادة تقييم الرولمان.</p>
<h2>السرعة تستهلك الدورات أسرع</h2>
<p>الـ216 مليون دورة لا تتغير مع السرعة؛ الساعات فقط تتغير. نفس الرولمان عند P = 5 kN يعيش 4,800 ساعة عند 750 لفة/د، و2,400 ساعة عند 1,500 لفة/د، و1,200 ساعة عند 3,000 لفة/د. الدورات هي العملة، والساعات سعر الصرف. والسعة اللازمة لهدف 20,000 ساعة عند P = 5 kN تتبع نفس المنطق: 48.3 kN عند 750 لفة/د، و60.8 kN عند 1,500 لفة/د، و76.6 kN عند 3,000 لفة/د. قارن الرولمانات عند نفس السرعة، أو قارنها بالدورات — ولا تقارن الساعات عبر سرعات مختلفة أبداً. وتغييرات السرعة تحرّك أيضاً أحمال المراوح والمضخات، وهو ما يكمّمه <a href="/ar/articles/fan-laws-speed-power">دليل قوانين المروحة</a>.</p>
<h2>ماذا يكلّف العمر المستهدف من السعة</h2>
<table class="art"><tr><th>العمر المستهدف (ساعة)</th><th>مجموع الدورات (مليون)</th><th>C اللازمة عند P = 5 kN و1,500 لفة/د</th></tr><tr><td>5,000</td><td>450</td><td>38.3 kN</td></tr><tr><td>20,000</td><td>1,800</td><td>60.8 kN</td></tr><tr><td>40,000</td><td>3,600</td><td>76.6 kN</td></tr></table>
<p>مضاعفة العمر المستهدف تضرب السعة اللازمة بالجذر التكعيبي لاثنين فقط، نحو 1.26 — فتصبح 60.8 kN مقدار 76.6 kN. السعة تأمين رخيص بلغة الجذر التكعيبي؛ والخطأ الغالي هو العكس: اختيار رولمان تبدو نسبة C/P عنده مريحة ثم اكتشاف أنه يعطي ثُمن الساعات. ولاحظ أيضاً أن 40,000 ساعة عند 1,500 لفة/د و20,000 ساعة عند 3,000 لفة/د تحتاجان نفس 76.6 kN، لأن كليهما يطلب 3,600 مليون دورة. وهدف الحاسبة الافتراضي 20,000 ساعة يناسب كثيراً من الآلات العامة؛ أما المعدات التي تعمل باستمرار أو يصعب الوصول إليها للاستبدال فتُحدد عادة أعلى من ذلك.</p>
<h2>ما لا يعده L10</h2>
<p>L10 إحصائية تعب، لا ضمان خدمة. في مجموعة رولمانات متطابقة يُتوقع أن يُظهر نحو واحد من كل عشرة فشل تعب قبل L10، بينما العمر الوسيط للمجموعة يكون عادة نحو خمسة أضعاف L10 — في المثال المحلول نحو 12,000 ساعة. هذا التشتت هو بالضبط سبب تحديد الآلات الحرجة بهامش فوق الحاجة المحسوبة لا عندها. ويفترض التقييم الأساسي أيضاً مادة تزييت نظيفة بلزوجة كافية وتركيباً صحيحاً وتوافقات واستقامة سليمة. الأوساخ والماء والشحم الجائع أو المتحلل وسوء الاستقامة كلها تقصّر العمر الحقيقي دون التقييم الأساسي، أحياناً بشدة؛ والمعايير تعالج هذا بمعامل عمر معدَّل لا تشمله المعادلة الأساسية. عامل نتيجة الحاسبة سقفَ تعبٍ في ظروف جيدة، ثم احكم كم تبعد ظروفك عن الجيدة.</p>
<h2>رولمانات الكرات والأسطوانات تستعمل أسّين مختلفين</h2>
<p>الحاسبة تستعمل الأسّ 3، وهو قيمة رولمانات الكرات. رولمانات الأسطوانات تستعمل الأسّ 10/3 (نحو 3.33). عند نفس C ÷ P = 6 يعطي فحص يدوي بأسّ الأسطوانات 6^(10/3) = 392.5 مليون دورة، أي 4,361 ساعة عند 1,500 لفة/د — أطول من 2,400 ساعة لرولمان الكرات، لأن التماس الخطي يوزّع الحمل. لا تقرأ عمر رولمان أسطوانات من معادلة الكرات، ولا تقارن رولمان كرات بآخر أسطوانات بـC وحده: الأسّ جزء من التقييم.</p>
<h2>أخطاء شائعة</h2>
<ul><li>استعمال السعة الستاتيكية C0 مكان السعة الديناميكية C. C0 تنتمي إلى فحص أمان ستاتيكي منفصل للأحمال البطيئة أو المتذبذبة أو الساكنة الثقيلة؛ وليست مدخل معادلة العمر.</li><li>إدخال الحمل القطري على أنه P مع وجود حمل محوري. يجب أن يكون P الحمل الديناميكي المكافئ من تركيب الكتالوج؛ وتجاوز الجزء المحوري ينقّص P ويضخّم العمر بمكعب الخطأ.</li><li>قراءة L10 على أنه عمر أدنى مضمون. عشرة بالمئة من الرولمانات تفشل قبله بتعريف الإحصائية نفسها؛ خطط للاستبدال والقطع الاحتياطية على هذا الأساس.</li><li>مقارنة الساعات عند سرعات مختلفة. نفس الرولمان يُظهر 4,800 ساعة عند 750 لفة/د و1,200 ساعة عند 3,000 لفة/د بعمر تعب متماثل بالدورات.</li><li>معاملة ارتفاع حمل بـ10% على أنه خسارة عمر بـ10%. المكعب يجعلها نحو 25%: تصبح 2,400 ساعة مقدار 1,803 ساعات في المثال أعلاه.</li><li>تطبيق أسّ الكرات 3 على رولمان أسطوانات يستعمل 10/3.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>حساب L10 الأساسي لا يفحص الأمان الستاتيكي (C0 ضد أقصى حمل ستاتيكي)، ولا السرعة الحدّية، ولا حدود القفص والموانع، ولا التوافقات والخلوص الداخلي، ولا سماكة فيلم التزييت وفترات إعادة التشحيم، ولا خفض التحمل بالحرارة. ويفترض أيضاً أن الحمل P ثابت؛ فأحمال الصدمات والإقلاعات والتوقفات والخدمة المتغيرة تحتاج معالجة حمل مكافئ عبر دورة الخدمة قبل أن تعني المعادلة شيئاً. استعمل L10 لتحجيم الرولمان ضد التعب، ثم احمل الاختيار عبر فحوص الكتالوج للتوافقات والتزييت والأمان الستاتيكي التي تقرر إن كان سيصمد في الآلة.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. C تحدد السقف، وP تنفقه بالمكعب، والسرعة تقرر كم بسرعة تنفد الساعات.</p>'''))

ARTICLES['wind-turbine-power-calculation']=dict(tool='/wind-power',
en=dict(h1='How to calculate wind turbine power',
 title='Wind Turbine Power Calculation: Rotor, Wind Speed and Cp | EngiGrid',
 desc='Calculate wind turbine output from rotor diameter, wind speed, air density and power coefficient: swept area, power in the wind, cube-law sensitivity, the Betz limit and rotor size for a target kW.',
 card='Rotor area, power in the wind and turbine output, why 6 m/s beats 4.5 m/s by 2.37×, and the diameter a 5 kW target needs.',
 body='''<p>A wind turbine does not deliver its nameplate power in every wind. At a stated wind speed, the output is set by four things: the rotor diameter, the wind speed at hub height, the air density, and the power coefficient Cp — the fraction of the wind's power the rotor actually captures. The wind speed dominates because power rises with its cube, while the rotor diameter works through the swept area, so it rises with the square. The examples below use the same formula as the calculator.</p>
<h2>The steps</h2>
<ol><li>Rotor diameter D (m). The swept area is A = π × D² ÷ 4.</li><li>Wind speed v (m/s) at hub height, not at ground level and not a forecast gust.</li><li>Air density ρ (kg/m³). Sea-level standard air is about 1.225; hot or high sites are lower.</li><li>Power in the wind: P = 0.5 × ρ × A × v³, in watts.</li><li>Turbine output: Pout = P × Cp. Cp cannot exceed the Betz limit 0.593; real rotors are commonly around 0.35 to 0.45 at a good operating point.</li><li>Run it backwards for a target output: A needed = 2 × Pout ÷ (ρ × v³ × Cp), then D = √(4 × A ÷ π).</li></ol>
'''+F("""A = pi x D^2 / 4
Pwind (W) = 0.5 x rho x A x v^3
Pout (W) = Pwind x Cp
A needed = 2 x Pout / (rho x v^3 x Cp)
D needed = sqrt(4 x A / pi)""")+'''
<h2>Worked example: a 10 m rotor in 8 m/s wind</h2>
<p>A rotor of D = 10 m in v = 8 m/s wind, with ρ = 1.225 kg/m³ and Cp = 0.40:</p>
<ul><li>Swept area A = π × 10² ÷ 4 = 78.54 m²</li><li>Power in the wind = 0.5 × 1.225 × 78.54 × 8³ = 24,630 W = 24.63 kW</li><li>Turbine output = 24.63 × 0.40 = 9.85 kW</li><li>Specific output = 9,852 W ÷ 78.54 m² = 125.4 W/m²</li></ul>
<p>So a 10 m rotor at 8 m/s is roughly a 10 kW machine at that moment, not a 25 kW one: the 24.63 kW is the power passing through the rotor disc, and Cp takes only 40% of it. The result is power (kW) at that wind speed. If that exact 8 m/s wind held steady for 24 hours, the energy would be 9.85 × 24 = 236.4 kWh — but real wind does not hold steady, so this is a units check, not a daily yield forecast.</p>
<h2>The cube law: wind speed decides</h2>
<table class="art"><tr><th>Wind speed (m/s)</th><th>Power in wind (kW)</th><th>Output at Cp = 0.40 (kW)</th><th>Output vs 8 m/s</th></tr><tr><td>4.5</td><td>4.38</td><td>1.75</td><td>0.18</td></tr><tr><td>5</td><td>6.01</td><td>2.41</td><td>0.24</td></tr><tr><td>6</td><td>10.39</td><td>4.16</td><td>0.42</td></tr><tr><td>7</td><td>16.50</td><td>6.60</td><td>0.67</td></tr><tr><td>8</td><td>24.63</td><td>9.85</td><td>1.00</td></tr><tr><td>9</td><td>35.07</td><td>14.03</td><td>1.42</td></tr><tr><td>10</td><td>48.11</td><td>19.24</td><td>1.95</td></tr><tr><td>12</td><td>83.13</td><td>33.25</td><td>3.38</td></tr></table>
<p>Every row is the same 10 m rotor at Cp = 0.40. Moving from 4.5 to 6 m/s multiplies output by (6 ÷ 4.5)³ = 2.37; from 6 to 8 m/s multiplies it by another 2.37. From 8 to 10 m/s the output almost doubles (×1.95), and at 12 m/s the raw formula gives ×3.38. That last number needs a warning: a real turbine follows a power curve. Below cut-in it produces nothing, above rated wind speed the controller holds output at rated power instead of following the cube, and above cut-out it shuts down for protection. Use the cube table to compare sites and rotors in the working range, then check the manufacturer's power curve before treating any high-wind number as deliverable power.</p>
<h2>Rotor diameter works by area</h2>
<p>At the same 8 m/s wind and Cp = 0.40, diameter changes output through area alone: a 5 m rotor sweeps 19.63 m² and gives 2.46 kW; the 10 m rotor sweeps 78.54 m² and gives 9.85 kW; a 20 m rotor sweeps 314.16 m² and gives 39.41 kW. Doubling the diameter quadruples the area and the output. Small turbines show the other end of the scale: a 3 m rotor at Cp = 0.35 gives 0.33 kW at 6 m/s, 0.78 kW at 8 m/s and 1.52 kW at 10 m/s. A small machine sold as “1 kW” may only reach that figure near the top of its working wind range, which is why the rated wind speed matters as much as the rated power.</p>
<h2>Rotor size for a target output</h2>
<table class="art"><tr><th>Target output</th><th>Wind speed</th><th>Cp</th><th>Area needed</th><th>Rotor diameter</th></tr><tr><td>5 kW</td><td>8 m/s</td><td>0.40</td><td>39.86 m²</td><td>7.12 m</td></tr><tr><td>5 kW</td><td>6 m/s</td><td>0.40</td><td>94.48 m²</td><td>10.97 m</td></tr><tr><td>5 kW</td><td>5 m/s</td><td>0.40</td><td>163.27 m²</td><td>14.42 m</td></tr><tr><td>10 kW</td><td>8 m/s</td><td>0.40</td><td>79.72 m²</td><td>10.08 m</td></tr><tr><td>1 kW</td><td>6 m/s</td><td>0.35</td><td>21.60 m²</td><td>5.24 m</td></tr><tr><td>1 kW</td><td>5 m/s</td><td>0.35</td><td>37.32 m²</td><td>6.89 m</td></tr></table>
<p>The table is the cube law read backwards. For the same 5 kW target, dropping the wind from 8 to 5 m/s grows the required rotor from 7.12 m to 14.42 m — about double the diameter and four times the area. Low-wind sites are not rescued by a slightly bigger rotor; they need a much bigger one, a taller tower to reach stronger wind, or a different energy source. For a hybrid system, compare this with the <a href="/articles/off-grid-solar-system-sizing">off-grid solar sizing guide</a>, where the battery bank is sized from daily energy rather than instantaneous power.</p>
<h2>Cp, the Betz limit and air density</h2>
<p>Cp is a multiplier on the 24.63 kW in the wind, so at 8 m/s the same 10 m rotor gives 7.39 kW at Cp = 0.30, 9.85 kW at 0.40 and 11.08 kW at 0.45. Even a perfect rotor at the Betz limit 0.593 would give only 14.61 kW; any claim above that is physically impossible for a bare rotor in open flow. Treat a Cp above about 0.5 as a marketing claim until a measured power curve proves it. Note also what the calculator does: it multiplies by the Cp you enter. If a datasheet Cp is rotor-only aerodynamic efficiency, the electrical output after gearbox, generator and inverter losses will be lower; if the quoted Cp is already an overall figure, use it as entered.</p>
<p>Air density is a smaller, linear effect. At ρ = 1.06 kg/m³, typical of a high site, the 10 m rotor at 8 m/s gives 8.53 kW instead of 9.85 kW — about 13.5% less. In cold dense air at ρ = 1.29 kg/m³ it gives 10.37 kW, about 5.3% more. Density is worth entering honestly, but it never outweighs the wind speed: a 13.5% density loss is recovered by only about 5% more wind speed, because 1.05³ ≈ 1.16.</p>
<h2>Do not put mean wind speed into the cube formula</h2>
<p>Annual energy is not found by inserting the mean wind speed into P = 0.5ρAv³. The mean of the cubes is not the cube of the mean. A simple two-state check shows why: suppose the wind blows at 4 m/s for half the time and 8 m/s for the other half. The mean speed is 6 m/s. The raw outputs of the 10 m rotor are 1.23 kW at 4 m/s and 9.85 kW at 8 m/s, so the time-average output is (1.23 + 9.85) ÷ 2 = 5.54 kW. Inserting the mean 6 m/s directly gives only 4.16 kW — the two-state average is 33% higher, because (4³ + 8³) ÷ 2 ÷ 6³ = 1.333. Then the power curve pushes the other way: if the turbine is capped at 5 kW rated power, the same two-state average becomes (1.23 + 5) ÷ 2 = 3.12 kW. Real yield work therefore combines a wind-speed distribution with the turbine power curve, hour by hour or bin by bin. For a first site screen, free atlases such as the <a href="https://globalwindatlas.info">Global Wind Atlas</a> (DTU Wind Energy with the World Bank/ESMAP) map mean wind speed and power density at several heights; compare candidate sites at the same hub height, then treat the result as screening, not as a substitute for measurement.</p>
<h2>Common mistakes</h2>
<ul><li>Entering the radius as the diameter. Area uses D², so a radius entered as D makes the area and power four times too large.</li><li>Entering km/h as m/s. Divide km/h by 3.6 first: 28.8 km/h is 8 m/s, and entering 28.8 inflates power by 3.6³ ≈ 46.7 times.</li><li>Expecting rated power at low wind. The 10 m example gives 9.85 kW at 8 m/s but only 4.16 kW at 6 m/s and 1.75 kW at 4.5 m/s.</li><li>Using Cp above 0.593, or a brochure Cp with no power curve. The Betz limit is a hard ceiling for a bare rotor.</li><li>Extending the cube above rated wind speed. Real output is capped at rated power and stops at cut-out; the raw formula does neither.</li><li>Calculating annual kWh from mean wind speed. Energy needs the speed distribution and the power curve, as the two-state check shows.</li><li>Using ground-level wind for a hub-height rotor. Wind generally strengthens with height; compare sites and atlases at the intended hub height.</li></ul>
<h2>What this calculation does not cover</h2>
<p>The calculator gives instantaneous power at one wind speed. It does not produce annual energy production, capacity factor, or a power curve; it does not model cut-in, rated and cut-out behaviour, turbulence, yaw error, wake losses between turbines, tower and foundation loads, noise, grid connection, or battery and inverter sizing for an off-grid system. Use it to compare rotors and sites on equal terms and to expose impossible claims, then carry a shortlisted site into distribution-based yield work with the turbine's measured power curve. If the wind machine is part of a hybrid supply, size storage from daily energy with the <a href="/articles/off-grid-solar-system-sizing">off-grid sizing guide</a> and check solar contribution with the <a href="/articles/pv-yield-peak-sun-hours">PV yield guide</a>.</p>
<p>The numbers above come from the same code as the calculator, so you can check them there. Area sets the stage, Cp takes its fraction, and the wind speed — cubed — decides the result.</p>'''),
ar=dict(h1='كيف تحسب قدرة توربين الريح',
 title='حساب قدرة توربين الريح: الدوّار وسرعة الريح ومعامل القدرة | EngiGrid',
 desc='احسب خروج توربين الريح من قطر الدوّار وسرعة الريح وكثافة الهواء ومعامل القدرة: المساحة الممسوحة، القدرة في الريح، حساسية قانون التكعيب، حد بيتز، وقطر الدوّار اللازم لقدرة مستهدفة.',
 card='مساحة الدوّار والقدرة في الريح وخروج التوربين، ولماذا تتفوق 6 م/ث على 4.5 م/ث بـ2.37 ضعف، والقطر الذي يحتاجه هدف 5 kW.',
 body='''<p>توربين الريح لا يعطي قدرته الاسمية في كل ريح. عند سرعة ريح محددة يتحدد الخروج بأربعة أشياء: قطر الدوّار، وسرعة الريح عند ارتفاع المحور، وكثافة الهواء، ومعامل القدرة Cp — أي كسر قدرة الريح الذي يلتقطه الدوّار فعلاً. وسرعة الريح هي المهيمنة لأن القدرة ترتفع بمكعبها، بينما يعمل قطر الدوّار عبر المساحة الممسوحة فيرتفع بمربعه. والأمثلة أدناه بنفس معادلة الحاسبة.</p>
<h2>الخطوات</h2>
<ol><li>قطر الدوّار D (م). المساحة الممسوحة هي A = π × D² ÷ 4.</li><li>سرعة الريح v (م/ث) عند ارتفاع المحور، لا عند سطح الأرض ولا هبّة من نشرة الطقس.</li><li>كثافة الهواء ρ (كغ/م³). هواء سطح البحر القياسي نحو 1.225؛ والمواقع الحارة أو المرتفعة أقل.</li><li>القدرة في الريح: P = 0.5 × ρ × A × v³، بالواط.</li><li>خروج التوربين: Pout = P × Cp. ولا يمكن أن يتجاوز Cp حد بيتز 0.593؛ والدوّارات الحقيقية تكون عادة حول 0.35 إلى 0.45 عند نقطة تشغيل جيدة.</li><li>اعكسها لخروج مستهدف: المساحة اللازمة = 2 × Pout ÷ (ρ × v³ × Cp)، ثم D = √(4 × A ÷ π).</li></ol>
'''+F("""A = pi x D^2 / 4
Pwind (W) = 0.5 x rho x A x v^3
Pout (W) = Pwind x Cp
A needed = 2 x Pout / (rho x v^3 x Cp)
D needed = sqrt(4 x A / pi)""")+'''
<h2>مثال محلول: دوّار 10 م في ريح 8 م/ث</h2>
<p>دوّار قطره D = 10 م في ريح v = 8 م/ث، بكثافة ρ = 1.225 كغ/م³ ومعامل Cp = 0.40:</p>
<ul><li>المساحة الممسوحة A = π × 10² ÷ 4 = 78.54 م²</li><li>القدرة في الريح = 0.5 × 1.225 × 78.54 × 8³ = 24,630 واط = 24.63 kW</li><li>خروج التوربين = 24.63 × 0.40 = 9.85 kW</li><li>الخروج النوعي = 9,852 واط ÷ 78.54 م² = 125.4 واط/م²</li></ul>
<p>إذاً دوّار 10 م عند 8 م/ث هو عملياً آلة نحو 10 kW في تلك اللحظة، لا 25 kW: فالـ24.63 kW هي القدرة العابرة لقرص الدوّار، وCp يأخذ 40% منها فقط. والنتيجة قدرة (kW) عند تلك السرعة. فلو ثبتت ريح 8 م/ث نفسها 24 ساعة لكانت الطاقة 9.85 × 24 = 236.4 kWh — لكن الريح الحقيقية لا تثبت، فهذا فحص وحدات لا توقع إنتاج يومي.</p>
<h2>قانون التكعيب: سرعة الريح تقرر</h2>
<table class="art"><tr><th>سرعة الريح (م/ث)</th><th>القدرة في الريح (kW)</th><th>الخروج عند Cp = 0.40 (kW)</th><th>الخروج نسبة إلى 8 م/ث</th></tr><tr><td>4.5</td><td>4.38</td><td>1.75</td><td>0.18</td></tr><tr><td>5</td><td>6.01</td><td>2.41</td><td>0.24</td></tr><tr><td>6</td><td>10.39</td><td>4.16</td><td>0.42</td></tr><tr><td>7</td><td>16.50</td><td>6.60</td><td>0.67</td></tr><tr><td>8</td><td>24.63</td><td>9.85</td><td>1.00</td></tr><tr><td>9</td><td>35.07</td><td>14.03</td><td>1.42</td></tr><tr><td>10</td><td>48.11</td><td>19.24</td><td>1.95</td></tr><tr><td>12</td><td>83.13</td><td>33.25</td><td>3.38</td></tr></table>
<p>كل سطر هو نفس دوّار 10 م عند Cp = 0.40. الانتقال من 4.5 إلى 6 م/ث يضرب الخروج بـ(6 ÷ 4.5)³ = 2.37؛ ومن 6 إلى 8 م/ث يضربه بـ2.37 أخرى. ومن 8 إلى 10 م/ث يتضاعف الخروج تقريباً (×1.95)، وعند 12 م/ث تعطي المعادلة الخام ×3.38. والرقم الأخير يحتاج تحذيراً: التوربين الحقيقي يتبع منحنى قدرة. دون سرعة الإقلاع لا ينتج شيئاً، وفوق سرعة الريح الاسمية يثبّت المتحكم الخروج عند القدرة الاسمية بدل متابعة المكعب، وفوق سرعة الإيقاف يتوقف للحماية. استعمل جدول التكعيب لمقارنة المواقع والدوّارات في مجال العمل، ثم راجع منحنى قدرة المصنّع قبل معاملة أي رقم عند ريح عالية على أنه قدرة قابلة للتسليم.</p>
<h2>قطر الدوّار يعمل بالمساحة</h2>
<p>عند نفس ريح 8 م/ث وCp = 0.40 يغيّر القطرُ الخروجَ عبر المساحة وحدها: دوّار 5 م يمسح 19.63 م² ويعطي 2.46 kW؛ ودوّار 10 م يمسح 78.54 م² ويعطي 9.85 kW؛ ودوّار 20 م يمسح 314.16 م² ويعطي 39.41 kW. مضاعفة القطر تربّع المساحة والخروج. والتوربينات الصغيرة تُظهر الطرف الآخر: دوّار 3 م عند Cp = 0.35 يعطي 0.33 kW عند 6 م/ث، و0.78 kW عند 8 م/ث، و1.52 kW عند 10 م/ث. فآلة صغيرة تُباع على أنها «1 kW» قد لا تصل إلى هذا الرقم إلا قرب أعلى مجال ريحها، ولهذا تهمّ سرعة الريح الاسمية بقدر ما تهمّ القدرة الاسمية.</p>
<h2>مقاس الدوّار لخروج مستهدف</h2>
<table class="art"><tr><th>الخروج المستهدف</th><th>سرعة الريح</th><th>Cp</th><th>المساحة اللازمة</th><th>قطر الدوّار</th></tr><tr><td>5 kW</td><td>8 م/ث</td><td>0.40</td><td>39.86 م²</td><td>7.12 م</td></tr><tr><td>5 kW</td><td>6 م/ث</td><td>0.40</td><td>94.48 م²</td><td>10.97 م</td></tr><tr><td>5 kW</td><td>5 م/ث</td><td>0.40</td><td>163.27 م²</td><td>14.42 م</td></tr><tr><td>10 kW</td><td>8 م/ث</td><td>0.40</td><td>79.72 م²</td><td>10.08 م</td></tr><tr><td>1 kW</td><td>6 م/ث</td><td>0.35</td><td>21.60 م²</td><td>5.24 م</td></tr><tr><td>1 kW</td><td>5 م/ث</td><td>0.35</td><td>37.32 م²</td><td>6.89 م</td></tr></table>
<p>الجدول هو قانون التكعيب مقروءاً بالعكس. لنفس هدف 5 kW، إنزال الريح من 8 إلى 5 م/ث يكبّر الدوّار اللازم من 7.12 م إلى 14.42 م — نحو ضعف القطر وأربعة أضعاف المساحة. المواقع ضعيفة الريح لا ينقذها دوّار أكبر بقليل؛ تحتاج دوّاراً أكبر بكثير، أو برجاً أعلى للوصول إلى ريح أقوى، أو مصدر طاقة آخر. ولنظام هجين قارن هذا بـ<a href="/ar/articles/off-grid-solar-system-sizing">دليل تحجيم النظام الشمسي المنفصل عن الشبكة</a>، حيث يُحجَّم بنك البطاريات من الطاقة اليومية لا من القدرة اللحظية.</p>
<h2>Cp وحد بيتز وكثافة الهواء</h2>
<p>Cp مضاعِف على الـ24.63 kW في الريح، فعند 8 م/ث يعطي نفس دوّار 10 م مقدار 7.39 kW عند Cp = 0.30، و9.85 kW عند 0.40، و11.08 kW عند 0.45. وحتى دوّار كامل عند حد بيتز 0.593 لن يعطي إلا 14.61 kW؛ وأي ادعاء فوق ذلك مستحيل فيزيائياً لدوّار مكشوف في جريان مفتوح. عامل أي Cp فوق نحو 0.5 على أنه ادعاء تسويقي حتى يثبته منحنى قدرة مقاس. وانتبه أيضاً إلى ما تفعله الحاسبة: إنها تضرب بـCp الذي تدخله. فإذا كان Cp في ورقة البيانات كفاءة دوّار هوائية فقط، فالخروج الكهربائي بعد خسائر علبة التروس والمولد والعاكس سيكون أقل؛ وإذا كان الرقم المقتبس شاملاً أصلاً، فاستعمله كما أُدخل.</p>
<p>كثافة الهواء أثر أصغر وخطي. عند ρ = 1.06 كغ/م³، النموذجية لموقع مرتفع، يعطي دوّار 10 م عند 8 م/ث مقدار 8.53 kW بدل 9.85 kW — نحو 13.5% أقل. وفي هواء بارد كثيف عند ρ = 1.29 كغ/م³ يعطي 10.37 kW، نحو 5.3% أكثر. الكثافة تستحق إدخالاً صادقاً، لكنها لا تتغلب على سرعة الريح أبداً: خسارة كثافة 13.5% تُسترد بنحو 5% سرعة ريح إضافية فقط، لأن 1.05³ ≈ 1.16.</p>
<h2>لا تضع سرعة الريح المتوسطة في معادلة التكعيب</h2>
<p>الطاقة السنوية لا تُوجد بإدخال سرعة الريح المتوسطة في P = 0.5ρAv³. فمتوسط المكعبات ليس مكعب المتوسط. فحص بسيط بحالتين يبيّن السبب: افترض أن الريح تهب 4 م/ث نصف الوقت و8 م/ث نصفه الآخر. السرعة المتوسطة 6 م/ث. والخروجان الخامان لدوّار 10 م هما 1.23 kW عند 4 م/ث و9.85 kW عند 8 م/ث، فالخروج المتوسط زمنياً هو (1.23 + 9.85) ÷ 2 = 5.54 kW. أما إدخال المتوسط 6 م/ث مباشرة فيعطي 4.16 kW فقط — متوسط الحالتين أعلى بـ33%، لأن (4³ + 8³) ÷ 2 ÷ 6³ = 1.333. ثم يدفع منحنى القدرة بالاتجاه الآخر: إذا كان التوربين محدوداً بقدرة اسمية 5 kW يصبح متوسط الحالتين نفسه (1.23 + 5) ÷ 2 = 3.12 kW. لذلك يجمع عمل الإنتاج الحقيقي توزيعَ سرعات الريح مع منحنى قدرة التوربين، ساعة بساعة أو شريحة بشريحة. ولفرز أولي للمواقع، ترسم أطالس مجانية مثل <a href="https://globalwindatlas.info">Global Wind Atlas</a> (DTU Wind Energy مع البنك الدولي/ESMAP) سرعة الريح المتوسطة وكثافة القدرة عند ارتفاعات عدة؛ قارن المواقع المرشحة عند نفس ارتفاع المحور، ثم عامل النتيجة فرزاً لا بديلاً عن القياس.</p>
<h2>أخطاء شائعة</h2>
<ul><li>إدخال نصف القطر على أنه القطر. المساحة تستعمل D²، فإدخال نصف القطر مكان D يجعل المساحة والقدرة أكبر أربع مرات.</li><li>إدخال كم/سا على أنها م/ث. اقسم كم/سا على 3.6 أولاً: 28.8 كم/سا هي 8 م/ث، وإدخال 28.8 يضخّم القدرة بـ3.6³ ≈ 46.7 ضعفاً.</li><li>توقع القدرة الاسمية عند ريح ضعيفة. مثال 10 م يعطي 9.85 kW عند 8 م/ث لكن 4.16 kW فقط عند 6 م/ث و1.75 kW عند 4.5 م/ث.</li><li>استعمال Cp فوق 0.593، أو Cp من كتيب بلا منحنى قدرة. حد بيتز سقف صلب لدوّار مكشوف.</li><li>تمديد التكعيب فوق سرعة الريح الاسمية. الخروج الحقيقي محدود بالقدرة الاسمية ويتوقف عند سرعة الإيقاف؛ والمعادلة الخام لا تفعل أياً منهما.</li><li>حساب kWh السنوية من سرعة الريح المتوسطة. الطاقة تحتاج توزيع السرعات ومنحنى القدرة، كما يُظهر فحص الحالتين.</li><li>استعمال ريح سطح الأرض لدوّار عند ارتفاع المحور. الريح تقوى عموماً مع الارتفاع؛ قارن المواقع والأطالس عند ارتفاع المحور المقصود.</li></ul>
<h2>ما لا يشمله هذا الحساب</h2>
<p>الحاسبة تعطي قدرة لحظية عند سرعة ريح واحدة. هي لا تنتج طاقة سنوية ولا عامل سعة ولا منحنى قدرة؛ ولا تنمذج سلوك الإقلاع والاسمية والإيقاف، ولا الاضطراب، ولا خطأ الانحراف، ولا خسائر الأثر بين التوربينات، ولا أحمال البرج والأساس، ولا الضجيج، ولا الربط بالشبكة، ولا تحجيم البطارية والعاكس لنظام منفصل عن الشبكة. استعملها لمقارنة الدوّارات والمواقع بشروط متساوية ولكشف الادعاءات المستحيلة، ثم احمل موقعاً مرشحاً إلى عمل إنتاج مبني على التوزيع مع منحنى قدرة التوربين المقاس. وإذا كانت آلة الريح جزءاً من تغذية هجينة، فحجّم التخزين من الطاقة اليومية بـ<a href="/ar/articles/off-grid-solar-system-sizing">دليل التحجيم المنفصل عن الشبكة</a> وافحص مساهمة الشمس بـ<a href="/ar/articles/pv-yield-peak-sun-hours">دليل إنتاج الطاقة الشمسية</a>.</p>
<p>الأرقام أعلاه مأخوذة من نفس كود الحاسبة، فيمكنك التحقق منها هناك. المساحة تهيئ المسرح، وCp يأخذ كسره، وسرعة الريح — مكعبة — تقرر النتيجة.</p>''' ))
