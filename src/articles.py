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
 title='Electrical Calculations: Load Current, Cable and Drop | EngiGrid',
 desc='The core electrical numbers on site: load current, voltage drop, cable size and power factor, with a worked example and simple hand checks.',
 card='Load current, voltage drop and cable size, with hand checks.',
 body='''<p>Most electrical questions on site come down to three numbers: how much current a load draws, how much voltage it loses along the cable, and which cable size covers both. The rest of the discipline builds on those.</p>
<h2>What you calculate</h2>
<ul><li>Load current from power: I = P ÷ (√3 × V × cos φ) for three-phase, and I = P ÷ (V × cos φ) for single-phase.</li><li>Apparent power: kVA = kW ÷ cos φ.</li><li>Voltage drop along the run, from the current, the length, and the cable resistance and reactance.</li><li>The smallest standard cable that meets the drop limit, usually 3% for lighting and 5% for other loads, subject to your local code.</li></ul>
'''+F('I = P ÷ (√3 × V × cos φ)\nS = P ÷ cos φ\nDrop = k × I × L × (R × cos φ + X × sin φ)')+'''
<h2>Worked example</h2>
<p>A 15 kW load on a 400 V three-phase supply at power factor 0.9.</p>
<ul><li>Current = 15,000 ÷ (1.732 × 400 × 0.9) = 24.06 A</li><li>Apparent power = 15 ÷ 0.9 = 16.67 kVA</li><li>Reactive power = 7.26 kvar</li></ul>
<p>The same 15 kW on a 230 V single-phase supply draws 72.46 A, about three times as much. That is why larger loads are run on three phases.</p>
<p>Now a 35 mm² copper cable, 100 m long, carrying 100 A at power factor 0.9 on 400 V: the drop is 10.63 V, which is 2.66%, so the voltage at the load is 389.4 V. That passes a 3% limit.</p>
<h2>How to verify a result</h2>
<ul><li>Work the power back: √3 × 400 × 24.06 × 0.9 = 15,000 W. If it does not come back, the formula or the units are wrong.</li><li>Keep the rough currents in mind: 1 kW at 230 V is about 4.3 A at unity power factor, and 1 kW at 400 V three-phase is about 1.4 A.</li><li>Turn the drop into a percentage before comparing it with a limit, because the limit is a share of the supply voltage.</li><li>Look at the voltage at the load, not only at the drop, when the equipment is sensitive.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Current capacity. A cable can pass the drop check and still overheat. Check ampacity for the installation method, grouping and temperature.</li><li>Short-circuit withstand and protection settings.</li><li>Motor starting current, which causes a bigger temporary drop.</li><li>Harmonics, which matter when much of the load is electronic.</li></ul>
<p>The electrical calculators on the site do this arithmetic and show the formula behind each result.</p>'''),
ar=dict(h1='شو بتحسب بالكهرباء وكيف تتحقق من النتيجة',
 title='حسابات الكهرباء: تيار الحمل وهبوط الجهد ومقطع الكابل | EngiGrid',
 desc='الأرقام الكهربائية الأساسية في الموقع: تيار الحمل وهبوط الجهد ومقطع الكابل ومعامل القدرة، مع مثال محلول وفحوص يدوية سريعة.',
 card='تيار الحمل وهبوط الجهد ومقطع الكابل، مع فحوص يدوية.',
 body='''<p>معظم أسئلة الكهرباء في الموقع ترجع لثلاثة أرقام: كم يسحب الحمل من تيار، وكم يفقد من جهد على طول الكابل، وأي مقطع كابل يغطي الاثنين. وباقي التخصص مبني على هالأرقام.</p>
<h2>شو بتحسب</h2>
<ul><li>تيار الحمل من القدرة: I = P ÷ (√3 × V × cos φ) لثلاثة أطوار، و I = P ÷ (V × cos φ) لطور واحد.</li><li>القدرة الظاهرية: kVA = kW ÷ cos φ.</li><li>هبوط الجهد على المسار، من التيار والطول ومقاومة الكابل ومفاعلته.</li><li>أصغر مقطع كابل قياسي يحقق حد الهبوط، وهو عادة 3% للإنارة و5% لباقي الأحمال، حسب الكود المحلي عندك.</li></ul>
'''+F('I = P ÷ (√3 × V × cos φ)\nS = P ÷ cos φ\nDrop = k × I × L × (R × cos φ + X × sin φ)')+'''
<h2>مثال محلول</h2>
<p>حمل 15 kW على شبكة 400 فولت ثلاثة أطوار بمعامل قدرة 0.9.</p>
<ul><li>التيار = 15,000 ÷ (1.732 × 400 × 0.9) = 24.06 أمبير</li><li>القدرة الظاهرية = 15 ÷ 0.9 = 16.67 kVA</li><li>القدرة الردية = 7.26 kvar</li></ul>
<p>ونفس الـ15 kW على 230 فولت بطور واحد تسحب 72.46 أمبير، أي نحو ثلاثة أضعاف. ولهذا تُشغّل الأحمال الكبيرة على ثلاثة أطوار.</p>
<p>وكابل نحاس 35 مم² بطول 100 م يحمل 100 أمبير بمعامل قدرة 0.9 على 400 فولت: الهبوط 10.63 فولت أي 2.66%، فيكون الجهد عند الحمل 389.4 فولت. وهذا يجتاز حد 3%.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>رجّع القدرة من التيار: √3 × 400 × 24.06 × 0.9 = 15,000 واط. إذا ما رجعت، فالصيغة أو الوحدات غلط.</li><li>احفظ التيارات التقريبية: 1 kW على 230 فولت نحو 4.3 أمبير عند معامل قدرة واحد، و1 kW على 400 فولت ثلاثة أطوار نحو 1.4 أمبير.</li><li>حوّل الهبوط إلى نسبة مئوية قبل ما تقارنه بالحد، لأن الحد نسبة من جهد التغذية.</li><li>انظر إلى الجهد عند الحمل نفسه، لا إلى الهبوط فقط، إذا كان الجهاز حساساً.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>سعة الحمل الحالية للكابل. الكابل ممكن ينجح بفحص الهبوط ويظل يسخن. راجع الجدول حسب طريقة التمديد والتجميع ودرجة الحرارة.</li><li>تحمّل القصر وإعدادات الحماية.</li><li>تيار إقلاع المحركات، اللي يسبب هبوطاً مؤقتاً أكبر.</li><li>التوافقيات، وهي مهمة لما يكون معظم الحمل إلكترونياً.</li></ul>
<p>حاسبات الكهرباء على الموقع تعمل هالحسابات وتعرض الصيغة وراء كل نتيجة.</p>'''))

ARTICLES['mechanical-engineering-calculations']=dict(tool='/mechanical',
en=dict(h1='What you calculate in mechanical work, and how to check it',
 title='Mechanical Calculations: Flow, Pressure Drop, Power, Torque | EngiGrid',
 desc='The core mechanical numbers for pipes and machines: velocity, pressure drop, pump power and motor torque, with a worked example and hand checks.',
 card='Flow, pressure drop, pump power and motor torque, with hand checks.',
 body='''<p>Mechanical work on a plant or a machine follows one chain: a flow has to move through a pipe, the pipe costs pressure, a pump pays that cost, and a motor turns the pump. Each link has one number that decides the next.</p>
<h2>The chain</h2>
<ul><li>Velocity from flow and diameter: v = Q ÷ (π × D² ÷ 4).</li><li>Pressure drop from the Darcy-Weisbach equation, which needs a friction factor from the Reynolds number and the pipe roughness.</li><li>Pump power in three steps: hydraulic, then shaft, then the power the motor draws.</li><li>Motor torque from power and speed: T = 9550 × kW ÷ rpm.</li></ul>
'''+F('v = Q ÷ (π × D² ÷ 4)\nΔp = f × (L ÷ D) × ρ × v² ÷ 2\nP = ρ × g × Q × H ÷ η\nT = 9550 × kW ÷ rpm')+'''
<h2>Worked example</h2>
<p>10 L/s of water in a 100 mm steel pipe, 100 m long, roughness 0.045 mm.</p>
<ul><li>Velocity = 0.010 ÷ 0.007854 = 1.273 m/s</li><li>Reynolds number 127,324, friction factor 0.0196</li><li>Pressure drop 15.88 kPa, head loss 1.619 m</li></ul>
<p>A pump lifting 30 m at 10 L/s, with 70% pump efficiency and a 90% motor, needs 2.942 kW hydraulically, 4.203 kW at the shaft and 4.670 kW at the motor input, so the next standard motor is 5.5 kW. A 15 kW motor at 1450 rpm delivers 98.79 N·m.</p>
<h2>How to verify a result</h2>
<ul><li>Close the flow loop: 1.273 m/s × 0.007854 m² = 0.010 m³/s. If it does not, the area or the units are wrong.</li><li>Follow the power chain: 2.942 ÷ 0.70 = 4.203, and 4.203 ÷ 0.90 = 4.670. Every efficiency makes the number bigger, never smaller.</li><li>Use the quick torque rule: 9550 × 15 ÷ 1450 = 98.8 N·m.</li><li>Sanity-check the velocity. Water pipes below 0.5 m/s silt up, and above 3 m/s they wear and lose a lot of pressure.</li><li>Check the flow regime. A Reynolds number under 2300 means laminar flow and a different friction factor.</li></ul>
<h2>What the calculators do not cover</h2>
<ul><li>Fittings, valves and bends, which add their own losses.</li><li>NPSH and cavitation at the pump suction.</li><li>Transients, water hammer and vibration.</li><li>Material strength, which is a separate check with its own code.</li></ul>
<p>The mechanical calculators on the site do this arithmetic and show the formula behind each result.</p>'''),
ar=dict(h1='شو بتحسب بالميكانيك وكيف تتحقق من النتيجة',
 title='حسابات الميكانيك: التصريف وهبوط الضغط والقدرة والعزم | EngiGrid',
 desc='الأرقام الميكانيكية الأساسية للأنابيب والآلات: السرعة وهبوط الضغط وقدرة المضخة وعزم المحرك، مع مثال محلول وفحوص يدوية.',
 card='التصريف وهبوط الضغط وقدرة المضخة وعزم المحرك، مع فحوص يدوية.',
 body='''<p>الشغل الميكانيكي في معمل أو آلة يمشي بسلسلة واحدة: تصريف لازم يتحرك بأنبوب، والأنبوب بيكلّف ضغط، والمضخة بتدفع هالكلفة، والمحرك بيدوّر المضخة. وكل حلقة فيها رقم واحد بيحدد اللي بعده.</p>
<h2>السلسلة</h2>
<ul><li>السرعة من التصريف والقطر: v = Q ÷ (π × D² ÷ 4).</li><li>هبوط الضغط من معادلة دارسي-فايسباخ، وهي تحتاج معامل احتكاك من رقم رينولدز وخشونة الأنبوب.</li><li>قدرة المضخة على ثلاث درجات: الهيدروليكية، ثم على العمود، ثم اللي يسحبه المحرك من الشبكة.</li><li>عزم المحرك من القدرة والسرعة: T = 9550 × kW ÷ rpm.</li></ul>
'''+F('v = Q ÷ (π × D² ÷ 4)\nΔp = f × (L ÷ D) × ρ × v² ÷ 2\nP = ρ × g × Q × H ÷ η\nT = 9550 × kW ÷ rpm')+'''
<h2>مثال محلول</h2>
<p>10 لتر/ث ماء بأنبوب فولاذي 100 مم، طوله 100 م وخشونته 0.045 مم.</p>
<ul><li>السرعة = 0.010 ÷ 0.007854 = 1.273 م/ث</li><li>رقم رينولدز 127,324 ومعامل الاحتكاك 0.0196</li><li>هبوط الضغط 15.88 kPa وفاقد الضاغط 1.619 م</li></ul>
<p>ومضخة ترفع 30 م بتصريف 10 لتر/ث بكفاءة مضخة 70% ومحرك 90%: تحتاج 2.942 kW هيدروليكياً، و4.203 kW على العمود، و4.670 kW عند مدخل المحرك، فأقرب محرك قياسي 5.5 kW. ومحرك 15 kW عند 1450 دورة/دقيقة يعطي عزماً 98.79 نيوتن·م.</p>
<h2>كيف تتحقق من النتيجة</h2>
<ul><li>أغلق حلقة التصريف: 1.273 م/ث × 0.007854 م² = 0.010 م³/ث. إذا ما طلعت، فالمساحة أو الوحدات غلط.</li><li>اتبع سلسلة القدرة: 2.942 ÷ 0.70 = 4.203، و4.203 ÷ 0.90 = 4.670. كل كفاءة تكبّر الرقم، ولا تصغّره أبداً.</li><li>استخدم قاعدة العزم السريعة: 9550 × 15 ÷ 1450 = 98.8 نيوتن·م.</li><li>راجع السرعة بالحس الهندسي: أنابيب الماء تحت 0.5 م/ث تترسب فيها الأوساخ، وفوق 3 م/ث تتآكل وتفقد ضغطاً كبيراً.</li><li>تحقق من نظام الجريان: رقم رينولدز تحت 2300 يعني جرياناً صفحياً ومعامل احتكاك مختلف.</li></ul>
<h2>شو ما بتغطيه الحاسبات</h2>
<ul><li>الوصلات والصمامات والأكواع، ولها فواقدها الخاصة.</li><li>NPSH والكهفية عند مدخل المضخة.</li><li>الظواهر العابرة والمطرقة المائية والاهتزاز.</li><li>مقاومة المواد، وهي فحص منفصل بكود خاص فيه.</li></ul>
<p>حاسبات الميكانيك على الموقع تعمل هالحسابات وتعرض الصيغة وراء كل نتيجة.</p>'''))
