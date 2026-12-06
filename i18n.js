(function(){
'use strict';
var T={
ar:{
dir:'rtl',langBtn:'English',
nav_home:'الرئيسية',nav_asphalt:'الإسفلت',nav_concrete:'الخرسانة',nav_survey:'المساحة والإحداثيات',nav_units:'محول الوحدات',nav_about:'عن الموقع',
site_tag:'احسب. قِس. ابنِ.',site_desc:'أدوات هندسية ومساحية مجانية',
foot_about:'عن الموقع',foot_contact:'تواصل',foot_privacy:'الخصوصية',foot_terms:'الشروط',foot_copy:'© 2026 EngiKit. أدوات مجانية، بدون تسجيل.',
home_title:'EngiKit: حاسبات هندسية ومساحية مجانية',home_h1:'EngiKit',home_p1:'حاسبات هندسية ومساحية مجانية بالعربية والإنجليزية.',home_p2:'بدون تسجيل دخول. تعمل على الهاتف والكمبيوتر. كل أداة تشرح المعادلة والوحدات والافتراضات.',
home_tools:'الأدوات',open:'افتح الأداة',
t_asphalt:'حاسبة الإسفلت',t_asphalt_d:'كمية الإسفلت بالطن والحجم من الطول والعرض والسماكة والكثافة.',
t_concrete:'حاسبة الخرسانة',t_concrete_d:'حجم الخرسانة للبلاطات والقواعد والميدات والأعمدة.',
t_survey:'المساحة والإحداثيات',t_survey_d:'المسافة والسمت بين نقطتين، ومساحة ومحيط مضلع من الإحداثيات.',
t_units:'محول الوحدات',t_units_d:'أطوال ومساحات وحجوم وأوزان للهندسة المدنية والمساحة.',
home_note_h:'تنبيه مهم',home_note:'النتائج تقديرية لأغراض التخطيط والتقدير الأولي. راجع المواصفات الفنية ومهندس المشروع قبل التنفيذ أو الطلب.',
calc:'احسب',reset:'مسح',invalid:'تحقق من القيم: أرقام موجبة مطلوبة.',assump:'الافتراضات والملاحظات',formula:'المعادلة',result:'النتيجة',
a_title:'حاسبة الإسفلت | EngiKit',a_h1:'حاسبة الإسفلت',a_intro:'تحسب حجم الإسفلت ووزنه بالطن لطبقة بسماكة معينة.',
a_len:'الطول (م)',a_wid:'العرض (م)',a_thk:'السماكة المدموكة (سم)',a_den:'الكثافة (طن/م³)',a_waste:'نسبة الهدر (%)',
a_area:'المساحة (م²)',a_vol:'الحجم (م³)',a_volw:'الحجم مع الهدر (م³)',a_t:'الوزن (طن)',a_tw:'الوزن مع الهدر (طن)',
a_f:'الحجم = الطول × العرض × (السماكة ÷ 100)\nالوزن = الحجم × الكثافة',
a_n1:'الكثافة الافتراضية 2.35 طن/م³ قيمة نموذجية للخلطة المدموكة. القيمة الفعلية تعتمد على الخلطة والدمك، خذها من مختبر الخلطة أو المواصفات.',
a_n2:'السماكة هي السماكة النهائية بعد الدمك. الهدر والتفاوت في الدمك يُضاف كنسبة مئوية.',
c_title:'حاسبة الخرسانة | EngiKit',c_h1:'حاسبة الخرسانة',c_intro:'تحسب حجم الخرسانة بالمتر المكعب لعناصر شائعة.',
c_type:'نوع العنصر',c_box:'مقطع مستطيل (بلاطة، قاعدة، ميدة، جسر، عمود مستطيل)',c_round:'عمود دائري',
c_a:'الطول (م)',c_b:'العرض (م)',c_c:'الارتفاع / السماكة (م)',c_dia:'القطر (م)',c_h:'الارتفاع (م)',c_cnt:'عدد العناصر',c_waste:'نسبة الهدر (%)',
c_single:'حجم العنصر الواحد (م³)',c_total:'الحجم الكلي (م³)',c_totalw:'الحجم مع الهدر (م³)',
c_f:'مستطيل: الحجم = الطول × العرض × الارتفاع\nدائري: الحجم = π × القطر² ÷ 4 × الارتفاع\nالكلي = حجم العنصر × العدد × (1 + الهدر ÷ 100)',
c_n1:'الحساب هندسي للحجم الصافي فقط. لا يشمل الحديد ولا تفاصيل التسليح ولا نسب الخلط.',c_n2:'الهدر المعتاد يختلف حسب الموقع والمواصفات. أدخل النسبة المعتمدة في مشروعك.',
s_title:'المساحة والإحداثيات | EngiKit',s_h1:'المساحة والإحداثيات',s_intro:'احسب المسافة والسمت بين نقطتين، أو مساحة ومحيط مضلع من إحداثياته.',
s_line:'مسافة وسمت',s_poly:'مساحة مضلع',s_e1:'الشرقيات E1',s_n1:'الشماليات N1',s_e2:'الشرقيات E2',s_n2:'الشماليات N2',
s_dE:'فرق الشرقيات ΔE',s_dN:'فرق الشماليات ΔN',s_dist:'المسافة الأفقية',s_az:'السمت (من الشمال باتجاه عقارب الساعة)',s_az_dms:'السمت (درجات ˚ دقائق ′ ثواني ″)',s_same:'النقطتان متطابقتان: لا يوجد سمت.',
s_pts:'نقاط المضلع (سطر لكل نقطة: E,N) بالترتيب حول المضلع',s_parea:'المساحة (وحدة الإحداثيات²)',s_pperim:'المحيط (وحدة الإحداثيات)',s_parea_ha:'المساحة بالهكتار (إذا الإحداثيات بالمتر)',s_bad:'تحقق من النقاط: 3 نقاط على الأقل، وكل سطر E,N.',
s_f:'ΔE = E2 − E1 ، ΔN = N2 − N1\nالمسافة = √(ΔE² + ΔN²)\nالسمت = atan2(ΔE, ΔN) ويُحوَّل إلى 0-360°\nالمساحة = |Σ(Ei·Ni+1 − Ei+1·Ni)| ÷ 2 (معادلة الحزام)',
s_k1:'الاصطلاح: E شرقاً، N شمالاً، السمت يقاس من الشمال مع عقارب الساعة (0° شمال، 90° شرق).',s_k2:'مسافة أفقية مستوية على إحداثيات مسقطة (UTM وغيرها). لا تصحيح لانحناء الأرض أو معامل المقياس.',s_k3:'المضلع يجب ألا يتقاطع مع نفسه. أدخل النقاط بالترتيب حوله باتجاه الساعة أو عكسه.',
u_title:'محول الوحدات الهندسية | EngiKit',u_h1:'محول الوحدات الهندسية',u_intro:'حوّل بين وحدات الطول والمساحة والحجم والوزن.',
u_cat:'الفئة',u_length:'الطول',u_area:'المساحة',u_volume:'الحجم',u_mass:'الوزن',u_val:'القيمة',u_from:'من',u_to:'إلى',
u_f:'النتيجة = القيمة × (معامل الوحدة الأولى ÷ معامل الوحدة الثانية)\nالمعاملات مبنية على التعريفات الدولية الدقيقة (مثلاً 1 إنش = 25.4 مم).',u_n1:'الجالون المستخدم هو الجالون الأمريكي، والطن (US) هو الطن القصير 907.18 كغ، والطن (t) هو الطن المتري 1000 كغ.',
ab_title:'عن الموقع | EngiKit',ab_h1:'عن EngiKit',ab_p1:'EngiKit مجموعة أدوات مجانية للمهندسين والفنيين وطلاب الهندسة والمساحة، بالعربية والإنجليزية.',ab_p2:'نكتب المعادلات بشكل واضح، ونوضح الوحدات والافتراضات، ونختبر كل حاسبة بأمثلة محسوبة يدوياً قبل نشرها.',ab_p3:'النتائج للتخطيط والتقدير الأولي ولا تغني عن مراجعة المهندس المسؤول والمواصفات المعتمدة.',ab_p4:'الكود مفتوح على GitHub، ويمكنك الإبلاغ عن خطأ أو اقتراح أداة من هناك.',
ct_title:'تواصل | EngiKit',ct_h1:'تواصل معنا',ct_p1:'لتبليغ خطأ في حاسبة أو اقتراح أداة جديدة، افتح بلاغاً على صفحة المشروع في GitHub:',ct_link:'فتح بلاغ على GitHub',ct_p2:'إذا لاحظت نتيجة غير صحيحة، اذكر القيم التي أدخلتها والنتيجة المتوقعة.',
pv_title:'سياسة الخصوصية | EngiKit',pv_h1:'سياسة الخصوصية',pv_p1:'لا يتطلب الموقع تسجيلاً ولا يطلب بيانات شخصية.',pv_p2:'كل الحسابات تتم داخل متصفحك. القيم التي تدخلها لا تُرسل إلى أي خادم.',pv_p3:'نحفظ اختيار اللغة فقط في تخزين المتصفح المحلي (localStorage) لتتذكره في زيارتك القادمة.',pv_p4:'الموقع مستضاف على Cloudflare Pages، وقد تسجل الاستضافة بيانات تقنية عادية مثل عنوان IP لتشغيل الخدمة. حالياً لا نستخدم أدوات تحليلات ولا إعلانات. إن أضفناها لاحقاً سنحدّث هذه الصفحة.',
tm_title:'شروط الاستخدام | EngiKit',tm_h1:'شروط الاستخدام',tm_p1:'الأدوات مقدمة كما هي، مجاناً، لأغراض التخطيط والتقدير الأولي.',tm_p2:'لا نضمن خلو النتائج من الأخطاء ولا ملاءمتها لمشروع معين. أنت مسؤول عن التحقق من النتائج ومراجعتها مع المهندس المختص والمواصفات المعتمدة قبل أي تنفيذ أو شراء.',tm_p3:'لا نتحمل مسؤولية أي خسارة ناتجة عن استخدام الأدوات.',tm_p4:'قد نعدّل الأدوات أو هذه الشروط في أي وقت.'
},
en:{
dir:'ltr',langBtn:'العربية',
nav_home:'Home',nav_asphalt:'Asphalt',nav_concrete:'Concrete',nav_survey:'Survey & Coordinates',nav_units:'Unit Converter',nav_about:'About',
site_tag:'Calculate. Measure. Build.',site_desc:'Free engineering and surveying tools',
foot_about:'About',foot_contact:'Contact',foot_privacy:'Privacy',foot_terms:'Terms',foot_copy:'© 2026 EngiKit. Free tools, no sign-up.',
home_title:'EngiKit: Free Engineering & Surveying Calculators',home_h1:'EngiKit',home_p1:'Free engineering and surveying calculators in Arabic and English.',home_p2:'No login. Works on phone and desktop. Every tool explains its formula, units and assumptions.',
home_tools:'Tools',open:'Open tool',
t_asphalt:'Asphalt Calculator',t_asphalt_d:'Asphalt tonnage and volume from length, width, thickness and density.',
t_concrete:'Concrete Calculator',t_concrete_d:'Concrete volume for slabs, footings, tie beams and columns.',
t_survey:'Survey & Coordinates',t_survey_d:'Distance and azimuth between two points, and polygon area and perimeter from coordinates.',
t_units:'Unit Converter',t_units_d:'Length, area, volume and mass for civil engineering and surveying.',
home_note_h:'Important',home_note:'Results are estimates for planning and early quantity takeoff. Check specifications and your project engineer before building or ordering.',
calc:'Calculate',reset:'Clear',invalid:'Check the values: positive numbers are required.',assump:'Assumptions and notes',formula:'Formula',result:'Result',
a_title:'Asphalt Calculator | EngiKit',a_h1:'Asphalt Calculator',a_intro:'Calculates asphalt volume and tonnage for a layer of a given thickness.',
a_len:'Length (m)',a_wid:'Width (m)',a_thk:'Compacted thickness (cm)',a_den:'Density (t/m³)',a_waste:'Waste (%)',
a_area:'Area (m²)',a_vol:'Volume (m³)',a_volw:'Volume with waste (m³)',a_t:'Weight (tonnes)',a_tw:'Weight with waste (tonnes)',
a_f:'Volume = length × width × (thickness ÷ 100)\nWeight = volume × density',
a_n1:'The default density of 2.35 t/m³ is a typical value for compacted mix. The real value depends on the mix and compaction. Take it from the mix lab or the specification.',
a_n2:'Thickness is the final thickness after compaction. Waste and compaction variance are added as a percentage.',
c_title:'Concrete Calculator | EngiKit',c_h1:'Concrete Calculator',c_intro:'Calculates concrete volume in cubic meters for common elements.',
c_type:'Element type',c_box:'Rectangular section (slab, footing, tie beam, beam, rectangular column)',c_round:'Round column',
c_a:'Length (m)',c_b:'Width (m)',c_c:'Height / thickness (m)',c_dia:'Diameter (m)',c_h:'Height (m)',c_cnt:'Number of elements',c_waste:'Waste (%)',
c_single:'Volume of one element (m³)',c_total:'Total volume (m³)',c_totalw:'Volume with waste (m³)',
c_f:'Rectangular: volume = length × width × height\nRound: volume = π × diameter² ÷ 4 × height\nTotal = element volume × count × (1 + waste ÷ 100)',
c_n1:'This is geometric net volume only. It does not include steel, reinforcement details or mix proportions.',c_n2:'Typical waste varies by site and specification. Enter the percentage your project uses.',
s_title:'Survey & Coordinates | EngiKit',s_h1:'Survey & Coordinates',s_intro:'Distance and azimuth between two points, or area and perimeter of a polygon from its coordinates.',
s_line:'Distance & azimuth',s_poly:'Polygon area',s_e1:'Easting E1',s_n1:'Northing N1',s_e2:'Easting E2',s_n2:'Northing N2',
s_dE:'Difference in easting ΔE',s_dN:'Difference in northing ΔN',s_dist:'Horizontal distance',s_az:'Azimuth (clockwise from North)',s_az_dms:'Azimuth (° ′ ″)',s_same:'The two points are identical: no azimuth.',
s_pts:'Polygon points (one per line: E,N) in order around the polygon',s_parea:'Area (coordinate unit²)',s_pperim:'Perimeter (coordinate unit)',s_parea_ha:'Area in hectares (if coordinates are in meters)',s_bad:'Check the points: at least 3 points, each line as E,N.',
s_f:'ΔE = E2 − E1 , ΔN = N2 − N1\nDistance = √(ΔE² + ΔN²)\nAzimuth = atan2(ΔE, ΔN), converted to 0-360°\nArea = |Σ(Ei·Ni+1 − Ei+1·Ni)| ÷ 2 (shoelace formula)',
s_k1:'Convention: E is east, N is north, azimuth is measured from North clockwise (0° north, 90° east).',s_k2:'Flat horizontal distance on projected coordinates (UTM and similar). No earth curvature or scale factor correction.',s_k3:'The polygon must not cross itself. Enter points in order around it, clockwise or counterclockwise.',
u_title:'Engineering Unit Converter | EngiKit',u_h1:'Engineering Unit Converter',u_intro:'Convert between length, area, volume and mass units.',
u_cat:'Category',u_length:'Length',u_area:'Area',u_volume:'Volume',u_mass:'Mass',u_val:'Value',u_from:'From',u_to:'To',
u_f:'Result = value × (factor of first unit ÷ factor of second unit)\nFactors use exact international definitions (for example 1 in = 25.4 mm).',u_n1:'Gallon means the US gallon. "ton (US)" is the short ton, 907.18 kg. "t" is the metric tonne, 1000 kg.',
ab_title:'About | EngiKit',ab_h1:'About EngiKit',ab_p1:'EngiKit is a set of free tools for engineers, technicians and engineering and surveying students, in Arabic and English.',ab_p2:'We write formulas clearly, explain units and assumptions, and test every calculator against hand-calculated examples before publishing.',ab_p3:'Results are for planning and early estimates and do not replace the responsible engineer or approved specifications.',ab_p4:'The code is open on GitHub. You can report a mistake or suggest a tool there.',
ct_title:'Contact | EngiKit',ct_h1:'Contact',ct_p1:'To report a calculator error or suggest a new tool, open an issue on the project page on GitHub:',ct_link:'Open an issue on GitHub',ct_p2:'If a result looks wrong, include the values you entered and the result you expected.',
pv_title:'Privacy Policy | EngiKit',pv_h1:'Privacy Policy',pv_p1:'This site needs no sign-up and does not ask for personal data.',pv_p2:'All calculations run inside your browser. The values you enter are not sent to any server.',pv_p3:'We only store your language choice in the browser (localStorage) so it is remembered on your next visit.',pv_p4:'The site is hosted on Cloudflare Pages, and the host may log normal technical data such as IP address to run the service. We currently use no analytics or ads. If we add them later, we will update this page.',
tm_title:'Terms of Use | EngiKit',tm_h1:'Terms of Use',tm_p1:'The tools are provided as is, free of charge, for planning and early estimates.',tm_p2:'We do not guarantee results are error-free or fit for a specific project. You are responsible for checking results with a qualified engineer and approved specifications before building or buying.',tm_p3:'We are not liable for any loss from using the tools.',tm_p4:'We may change the tools or these terms at any time.'
}};
var lang=(function(){try{var s=localStorage.getItem('ek_lang');if(s==='ar'||s==='en')return s}catch(e){}
 var n=(navigator.language||'en').toLowerCase();return n.indexOf('ar')===0?'ar':'en'})();
function apply(){
 var d=T[lang];document.documentElement.lang=lang;document.documentElement.dir=d.dir;
 var els=document.querySelectorAll('[data-i18n]');
 for(var i=0;i<els.length;i++){var k=els[i].getAttribute('data-i18n');if(d[k]!==undefined)els[i].textContent=d[k]}
 var t=document.body.getAttribute('data-title');if(t&&d[t])document.title=d[t];
 var b=document.getElementById('langBtn');if(b)b.textContent=d.langBtn;
 document.dispatchEvent(new CustomEvent('ek-lang',{detail:lang}));
}
window.EKI={t:function(k){return T[lang][k]||k},lang:function(){return lang}};
document.addEventListener('DOMContentLoaded',function(){
 var b=document.getElementById('langBtn');
 if(b)b.addEventListener('click',function(){lang=lang==='ar'?'en':'ar';try{localStorage.setItem('ek_lang',lang)}catch(e){}apply()});
 apply();
});
})();
