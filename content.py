"""Words and settings for yuxaconsultancy.com; build.py turns them into HTML.

PAGES holds, in each language, the opening of the home page and shared site
chrome; TEAM lists the people of YUXA; WORK_PAGES holds one page per field and
the chapter that introduces the field on the home page; APP_PAGES holds
dedicated product pages (such as Konya Spoon Studio);
KASIK_PRIVACY and RITIM_PRIVACY hold the app privacy policies.
RITIM_TERMS holds the Turkish terms for Ritim Kaşık.

Strings may contain inline HTML. French strings are written with ordinary
spaces; build.py adds the unbreakable spaces French typography wants before
: ; ! ? and inside numbers.

The photographs of the art (woodcarving) section are listed in woodwork_photos.py.

Never put a phone number here: this repository is public. WhatsApp is reached
through a WhatsApp Business short link, which does not show the number.
"""

import woodwork_photos

SITE = "https://yuxaconsultancy.com"
EMAIL = "contact@yuxaconsultancy.com"
APP_SUPPORT_EMAIL = "goofysalamandersoftware@gmail.com"

# WhatsApp Business short link (hides the phone number).
# Empty: no WhatsApp button anywhere on the site.
WHATSAPP_LINK = "https://wa.me/message/E5OQUKF24TRFM1"
# Google Calendar appointment schedule.
# Empty: booking buttons fall back to e-mail.
BOOKING_LINK = "https://calendar.app.google/b4TrMwy2mpcnn3G67"

# YUXA's accounts: (key, display name, handle, URL).
# Shown in the footer and linked in the structured data.
SOCIAL = [
    ("youtube", "YouTube", "@yuxaconsultancy", "https://www.youtube.com/@yuxaconsultancy"),
    ("instagram", "Instagram", "@yuxaconsultancy", "https://www.instagram.com/yuxaconsultancy/"),
    ("tiktok", "TikTok", "@yuxa.consultancy", "https://www.tiktok.com/@yuxa.consultancy"),
]

LANGS = ["tr", "en", "fr"]

# The browser tab's title on the three home pages; PAGES[...]["title"] stays
# the social preview's title.
HOME_TAB_TITLE = "Yuxa"

# Legacy paths preserved as hash-retaining redirects after renaming Ahşap -> Sanat.
REDIRECTS = [
    ("ahsap/", "sanat/"),
    ("en/woodwork/", "en/art/"),
    ("fr/bois/", "fr/art/"),
]

PAGES = {
    "tr": {
        "path": "",
        "locale": "tr_TR",
        "title": "YUXA’da matematik, bilgisayar bilimleri ve sanat",
        "description": (
            "YUXA’da matematik ve programlama dersleri veriyor, yazılım geliştiriyor ve "
            "sanat üretiyoruz. Derslerimizi, uygulamalarımızı, eserlerimizi ve "
            "atölyelerimizi inceleyin."
        ),
        "skip": "İçeriğe geç",
        "home": "Ana sayfa",
        "back": "Ana sayfaya dön",
        "theme_toggle": "Koyu veya açık temaya geç",
        "viewer": {"close": "Kapat", "prev": "Önceki fotoğraf", "next": "Sonraki fotoğraf"},
        "ids": {
            "maths": "matematik",
            "computing": "bilgisayar-bilimleri",
            "art": "sanat",
            "youtube": "youtube",
            "contact": "iletisim",
        },
        "nav_label": "Ana menü",
        "nav": [
            ("maths", "Matematik"),
            ("computing", "Bilgisayar bilimleri"),
            ("art", "Sanat"),
            ("contact", "İletişim"),
        ],
        "opening": {
            "title": "{maths},<br>{computing}<br>ve {art}",
            "fields": {
                "maths": "Matematik",
                "computing": "bilgisayar bilimleri",
                "art": "sanat",
            },
            "lead": (
                "YUXA’da ders veriyor, yazılım geliştiriyor ve sanat üretiyoruz. Yakında "
                "edebiyat, şiir ve müzik çalışmalarımızı da burada paylaşacağız."
            ),
            "drawing": (
                "Üç renkli yonca düğümü. Birinci yayı koordinat ağı, ikincisini kural "
                "110’un hücreleri, üçüncüsünü ahşap damarı kaplıyor."
            ),
            "caption": (
                "Bu yonca düğümünün her kesişiminde üç renk buluşuyor. Bu boyama, düğümün "
                "çözülemeyeceğini kanıtlıyor."
            ),
        },
        "cta_whatsapp": "WhatsApp",
        "cta_book": "Randevu al",
        "cta_email": "E-posta",
        "mail_subject": "Bilgi talebi",
        "book_subject": "Görüşme talebi",
        "contact_title": "İletişim",
        "contact_lead": (
            "Ders, proje veya sipariş hakkında bize yazın. Dilerseniz görüşme için bir saat "
            "seçebilirsiniz."
        ),
        "footer": "© 2026 YUXA Consultancy",
    },
    "en": {
        "path": "en/",
        "locale": "en_GB",
        "title": "Mathematics, computer science and art at YUXA",
        "description": (
            "At YUXA we teach mathematics and programming, build software and make art. "
            "Explore our lessons, apps, artwork and workshops."
        ),
        "skip": "Skip to content",
        "home": "Home",
        "back": "Back to the home page",
        "theme_toggle": "Switch between dark and light theme",
        "viewer": {"close": "Close", "prev": "Previous photo", "next": "Next photo"},
        "ids": {
            "maths": "mathematics",
            "computing": "computer-science",
            "art": "art",
            "youtube": "youtube",
            "contact": "contact",
        },
        "nav_label": "Main menu",
        "nav": [
            ("maths", "Maths"),
            ("computing", "Computer science"),
            ("art", "Art"),
            ("contact", "Contact"),
        ],
        "opening": {
            "title": "{maths},<br>{computing}<br>and {art}",
            "fields": {
                "maths": "Mathematics",
                "computing": "computer science",
                "art": "art",
            },
            "lead": (
                "At YUXA we teach, build software and make art. We’ll soon be sharing our "
                "work in literature, poetry and music here too."
            ),
            "drawing": (
                "A trefoil knot in three colours. A coordinate mesh covers the first arc, "
                "the cells of rule 110 the second and wood grain the third."
            ),
            "caption": (
                "Three colours meet at every crossing of this trefoil knot. The colouring "
                "proves that the knot can’t be untied."
            ),
        },
        "cta_whatsapp": "WhatsApp",
        "cta_book": "Book a call",
        "cta_email": "Email",
        "mail_subject": "Enquiry",
        "book_subject": "Call request",
        "contact_title": "Contact",
        "contact_lead": (
            "Write to us about a lesson, a project or a commission. You can also book a "
            "time to talk."
        ),
        "footer": "© 2026 YUXA Consultancy",
    },
    "fr": {
        "path": "fr/",
        "locale": "fr_FR",
        "title": "Mathématiques, informatique et art chez YUXA",
        "description": (
            "Chez YUXA, nous enseignons les mathématiques et la programmation, développons "
            "des logiciels et créons des œuvres d’art. Découvrez nos cours, nos "
            "applications, nos œuvres et nos ateliers."
        ),
        "skip": "Aller au contenu",
        "home": "Accueil",
        "back": "Retour à l’accueil",
        "theme_toggle": "Basculer entre le thème sombre et le thème clair",
        "viewer": {"close": "Fermer", "prev": "Photo précédente", "next": "Photo suivante"},
        "ids": {
            "maths": "mathematiques",
            "computing": "informatique",
            "art": "art",
            "youtube": "youtube",
            "contact": "contact",
        },
        "nav_label": "Menu principal",
        "nav": [
            ("maths", "Maths"),
            ("computing", "Informatique"),
            ("art", "Art"),
            ("contact", "Contact"),
        ],
        "opening": {
            "title": "{maths},<br>{computing}<br>et {art}",
            "fields": {
                "maths": "Mathématiques",
                "computing": "informatique",
                "art": "art",
            },
            "lead": (
                "Chez YUXA, nous enseignons, développons des logiciels et créons des œuvres "
                "d’art. Nous partagerons bientôt ici nos travaux en littérature, en poésie "
                "et en musique."
            ),
            "drawing": (
                "Nœud de trèfle en trois couleurs. Un maillage de coordonnées couvre le "
                "premier arc, les cellules de la règle 110 le deuxième et les veines du "
                "bois le troisième."
            ),
            "caption": (
                "À chaque croisement de ce nœud de trèfle, trois couleurs se rencontrent. "
                "Ce coloriage prouve qu’on ne peut pas le dénouer."
            ),
        },
        "cta_whatsapp": "WhatsApp",
        "cta_book": "Rendez-vous",
        "cta_email": "E-mail",
        "mail_subject": "Demande de renseignements",
        "book_subject": "Demande d’échange",
        "contact_title": "Contact",
        "contact_lead": (
            "Écrivez-nous au sujet d’un cours, d’un projet ou d’une commande. Vous pouvez "
            "aussi prendre rendez-vous."
        ),
        "footer": "© 2026 YUXA Consultancy",
    },
}

# Dedicated YouTube & social media showcase (shown prominently on Home and Maths).
YOUTUBE = {
    "banner": "assets/youtube-banner.jpg",
    "url": "https://www.youtube.com/@yuxaconsultancy",
    "pages": {
        "tr": {
            "title": "YouTube’da matematik dersleri",
            "lead": (
                "Geometri problemlerini çizimlerle çözüyor, Öklid’in ispatlarını inceliyor "
                "ve Lean 4 ile teorem ispatlıyoruz."
            ),
            "banner_alt": (
                "YUXA YouTube kanal görseli: Desargues teoremi, lambda eğrisi, doğal "
                "tümdengelim, Hopf liflemesi ve otomat diyagramı."
            ),
            "cta": "YouTube kanalına git",
            "series": [
                (
                    "Haydi Lean Öğrenelim!",
                    (
                        "Bağımlı tiplerden başlayıp Mathlib ile Desargues teoremini "
                        "biçimselleştiriyoruz."
                    ),
                ),
                (
                    "Öklid’in Ögeleri",
                    (
                        "Birinci kitaptaki tanımları ve postülatları okuyor, her önermenin "
                        "hangi sonuçlara dayandığını inceliyoruz."
                    ),
                ),
                (
                    "Geometri ve Matematik",
                    (
                        "Üçgen ve açı sorularında yardımcı çizgilerin ispatı nasıl "
                        "kolaylaştırdığını gösteriyoruz."
                    ),
                ),
            ],
        },
        "en": {
            "title": "Maths lessons on YouTube",
            "lead": (
                "We solve geometry problems with diagrams, read Euclid’s proofs and show "
                "how to prove theorems in Lean 4."
            ),
            "banner_alt": (
                "YUXA YouTube channel artwork showing Desargues’s theorem, a Bézier lambda "
                "curve, a natural deduction proof, the Hopf fibration and an automaton."
            ),
            "cta": "Watch on YouTube",
            "series": [
                (
                    "Haydi Lean Öğrenelim!",
                    (
                        "We introduce dependent types and use Mathlib to formalise "
                        "Desargues’s theorem."
                    ),
                ),
                (
                    "Euclid’s Elements",
                    (
                        "We start with the definitions and postulates in Book I and trace "
                        "how each proposition builds on the earlier results."
                    ),
                ),
                (
                    "Geometry problems",
                    (
                        "We draw auxiliary lines to see how they help solve problems about "
                        "triangles and angles."
                    ),
                ),
            ],
        },
        "fr": {
            "title": "Cours de maths sur YouTube",
            "lead": (
                "Nous résolvons des problèmes de géométrie à l’aide de figures, étudions "
                "les démonstrations d’Euclide et prouvons des théorèmes en Lean 4."
            ),
            "banner_alt": (
                "Bannière YouTube de YUXA : théorème de Desargues, courbe lambda, déduction "
                "naturelle, fibration de Hopf et automate."
            ),
            "cta": "Voir sur YouTube",
            "series": [
                (
                    "Haydi Lean Öğrenelim !",
                    (
                        "Nous présentons les types dépendants et formalisons le théorème de "
                        "Desargues avec Mathlib."
                    ),
                ),
                (
                    "Les Éléments d’Euclide",
                    (
                        "Nous partons des définitions et des postulats du livre I pour "
                        "comprendre sur quels résultats repose chaque proposition."
                    ),
                ),
                (
                    "Problèmes de géométrie",
                    (
                        "Nous étudions le rôle des tracés auxiliaires dans la résolution de "
                        "problèmes sur les triangles et les angles."
                    ),
                ),
            ],
        },
    },
}

# The people of YUXA; "page" is the work page that identifies them in the structured data.
TEAM = [
    {
        "name": "Abdullah Uyu",
        "page": "maths",
        "facts": {
            "alumniOf": {"@type": "CollegeOrUniversity", "name": "Galatasaray Üniversitesi"},
            "knowsLanguage": ["tr", "fr", "en"],
            "knowsAbout": [
                "Mathematics",
                "Computer Science",
                "Formal Verification",
                "Lean 4",
                "Artificial Intelligence",
            ],
        },
        "role": {
            "tr": "Matematik ve programlama eğitmeni, Lean 4 ve yapay zekâ danışmanı",
            "en": "Maths and programming tutor, Lean 4 and AI consultant",
            "fr": "Professeur de maths et de programmation, consultant en Lean 4 et IA",
        },
    },
    {
        "name": "Durmuş Uyu",
        "page": "art",
        "facts": {
            "knowsAbout": ["Woodcarving", "Woodworking", "Handcrafted Art"],
        },
        "role": {
            "tr": "Ahşap oyma ustası ve atölye eğitmeni",
            "en": "Woodcarver and workshop instructor",
            "fr": "Sculpteur sur bois et animateur d’ateliers",
        },
    },
]

# Mathematics: lessons, Lean 4 and modelling.
MATHS = {
    "person": "Abdullah Uyu",
    "drawing": "configuration.svg",
    "ornament": "cardioid",
    "image": "assets/og.png",
    "booking": True,
    "show_youtube": True,
    "pages": {
        "tr": {
            "path": "matematik/",
            "title": "Matematik dersleri, Lean 4 ve matematiksel modelleme",
            "description": (
                "Abdullah Uyu’dan Türkçe, İngilizce ve Fransızca matematik dersleri. "
                "Araştırma grupları ve şirketler için Lean 4 ile ispat ve matematiksel "
                "modelleme."
            ),
            "chapter": {
                "text": (
                    "Abdullah Uyu üniversite ve lise öğrencilerine Türkçe, İngilizce ve "
                    "Fransızca matematik dersi veriyor. Araştırmacılarla matematiksel "
                    "modeller kuruyor, ispatları Lean 4’te biçimselleştiriyor."
                ),
                "alt": "Desargues teoreminin on noktası ve on doğrusu",
                "caption": (
                    "Desargues teoremi. <a href='#youtube'>YouTube derslerimizde</a> bu "
                    "teoremi Lean 4 ile biçimselleştiriyoruz."
                ),
            },
            "ids": {"offers": "hizmetler", "contact": "iletisim"},
            "heading": "Matematik",
            "lead": (
                "Türkçe, İngilizce ve Fransızca özel ders veriyorum. Araştırma grupları ve "
                "şirketlerle Lean 4 ve matematiksel modelleme projelerinde çalışıyorum."
            ),
            "mail_subject": "Danışmanlık ve eğitim talebi",
            "offers_title": "Dersler ve danışmanlık",
            "offers": [
                {
                    "id": "egitim",
                    "title": "Matematik dersleri",
                    "body": (
                        "Lise ve üniversite öğrencileriyle birebir veya küçük gruplar "
                        "hâlinde çalışıyorum."
                    ),
                    "features": [
                        (
                            "Üniversite matematiği",
                            (
                                "Analiz, lineer cebir, olasılık, ayrık matematik ve "
                                "diferansiyel denklemler dersleri veriyorum."
                            ),
                        ),
                        (
                            "Fransızca matematik",
                            (
                                "Galatasaray Üniversitesi ve Fransız lisesi öğrencileriyle "
                                "derslerinde geçen Fransızca terimleri kullanıyoruz."
                            ),
                        ),
                        (
                            "Sınav hazırlığı",
                            (
                                "IB Matematik AA ve AI derslerine, Fransız lise müfredatına "
                                "ve GSÜ hazırlık sınavlarına yönelik ders veriyorum."
                            ),
                        ),
                        (
                            "Ders notları",
                            (
                                "Her dersten sonra işlediğimiz konuları ve soru çözümlerini "
                                "PDF olarak gönderiyorum."
                            ),
                        ),
                    ],
                },
                {
                    "id": "lean4",
                    "title": "Lean 4 ile biçimselleştirme",
                    "body": (
                        "Matematiksel tanımları ve ispatları Lean 4’te yazıyor, bu yöntemi "
                        "öğrenmek isteyenlere ders veriyorum."
                    ),
                    "features": [
                        (
                            "Lean 4 ve Mathlib",
                            (
                                "Birebir ve grup derslerinde bağımlı tipler, ispat "
                                "taktikleri ve Mathlib’de teorem arama üzerine "
                                "çalışıyoruz."
                            ),
                        ),
                        (
                            "İspatların doğrulanması",
                            (
                                "Makale ve ders notlarındaki tanım, yardımcı önerme ve "
                                "teoremleri Lean 4’e aktarıp ispatlarını denetliyorum."
                            ),
                        ),
                        (
                            "Proje desteği",
                            (
                                "Araştırma gruplarıyla Lean projeleri kuruyor, kodu gözden "
                                "geçiriyor ve hangi sonuçların önce ispatlanacağını "
                                "belirliyoruz."
                            ),
                        ),
                        (
                            "Yapay zekâ destekli ispat",
                            (
                                "Yapay zekânın önerdiği ispat adımlarını Lean 4’te sınamak "
                                "için araçlar geliştiriyorum."
                            ),
                        ),
                    ],
                },
                {
                    "id": "cozumler",
                    "title": "Modelleme ve yayın",
                    "body": (
                        "Bir araştırma projesinde problemin tanımından sonuçların sunumuna "
                        "kadar ekibinizle çalışıyorum. Tek bir soruyu bir görüşmede ele "
                        "alabilir veya proje boyunca düzenli çalışabiliriz."
                    ),
                    "features": [
                        (
                            "Matematiksel modelleme",
                            (
                                "Araştırma sorusunu netleştiriyor, kaynakları "
                                "değerlendiriyor ve probleme uygun bir matematiksel model "
                                "kuruyoruz."
                            ),
                        ),
                        (
                            "Teknik yayınlar",
                            (
                                "Projenin sonuçlarını grafik ve şekillerle açıklıyor, "
                                "raporu veya makaleyi yayıma hazırlıyorum."
                            ),
                        ),
                    ],
                },
            ],
            "contact_title": "İletişim",
            "contact_lead": (
                "Ders için çalışmak istediğiniz konuyu, proje içinse çözmek istediğiniz "
                "problemi yazabilirsiniz."
            ),
        },
        "en": {
            "path": "en/maths/",
            "title": "Maths lessons, Lean 4 and mathematical modelling",
            "description": (
                "Abdullah Uyu teaches mathematics in English, French and Turkish. He also "
                "works with researchers and businesses on Lean 4 proofs and mathematical "
                "models."
            ),
            "chapter": {
                "text": (
                    "Abdullah Uyu teaches mathematics to university and school students in "
                    "English, French and Turkish. He builds mathematical models with "
                    "researchers and formalises proofs in Lean 4."
                ),
                "alt": "The ten points and ten lines of Desargues’s theorem",
                "caption": (
                    "Desargues’s theorem. We formalise it in Lean 4 in our "
                    "<a href='#youtube'>YouTube lessons</a>."
                ),
            },
            "ids": {"offers": "services", "contact": "contact"},
            "heading": "Mathematics",
            "lead": (
                "I teach in English, French and Turkish. I also work with researchers and "
                "businesses on formal proofs in Lean 4 and mathematical modelling."
            ),
            "mail_subject": "Consulting and tuition enquiry",
            "offers_title": "Lessons and consulting",
            "offers": [
                {
                    "id": "tuition",
                    "title": "Maths lessons",
                    "body": (
                        "I teach school and university students individually and in small "
                        "groups."
                    ),
                    "features": [
                        (
                            "University mathematics",
                            (
                                "I cover calculus, linear algebra, probability, discrete "
                                "maths and differential equations."
                            ),
                        ),
                        (
                            "Mathematics in French",
                            (
                                "With students from Galatasaray University and French "
                                "lycées, we use the French terms they meet in class."
                            ),
                        ),
                        (
                            "Exam preparation",
                            (
                                "I help students prepare for IB Maths AA and AI, the French "
                                "lycée curriculum and Galatasaray University’s French "
                                "preparatory exams."
                            ),
                        ),
                        (
                            "Lesson notes",
                            (
                                "After each lesson I send a PDF with the topics we covered "
                                "and the problems we solved."
                            ),
                        ),
                    ],
                },
                {
                    "id": "lean4",
                    "title": "Formal proofs in Lean 4",
                    "body": (
                        "I translate mathematical arguments into proofs that Lean can "
                        "check. I also teach researchers and students how to do this "
                        "themselves."
                    ),
                    "features": [
                        (
                            "Lean 4 and Mathlib",
                            (
                                "Individual and group lessons cover dependent types, proof "
                                "tactics and finding theorems in Mathlib."
                            ),
                        ),
                        (
                            "Proof verification",
                            (
                                "I formalise definitions, lemmas and theorems from research "
                                "papers and lecture notes, then check the proofs in Lean."
                            ),
                        ),
                        (
                            "Project support",
                            (
                                "I help research teams set up Lean projects, review code "
                                "and decide which results to prove first."
                            ),
                        ),
                        (
                            "AI assistance",
                            (
                                "I build tools to test proof steps suggested by AI models "
                                "in Lean 4."
                            ),
                        ),
                    ],
                },
                {
                    "id": "solutions",
                    "title": "Modelling and publications",
                    "body": (
                        "I work with teams on research projects, from defining the problem to "
                        "presenting the results. We can discuss a specific question in a "
                        "single call or meet regularly throughout a project."
                    ),
                    "features": [
                        (
                            "Mathematical modelling",
                            (
                                "We refine the research question, assess the literature and "
                                "build a mathematical model of the problem."
                            ),
                        ),
                        (
                            "Technical publications",
                            (
                                "I prepare diagrams, figures and the final layout of "
                                "reports and papers that document the project."
                            ),
                        ),
                    ],
                },
            ],
            "contact_title": "Contact",
            "contact_lead": "Tell me what you’re studying or describe the problem you’re working on.",
        },
        "fr": {
            "path": "fr/maths/",
            "title": "Cours de maths, Lean 4 et modélisation mathématique",
            "description": (
                "Abdullah Uyu donne des cours de maths en français, en turc et en anglais. "
                "Il travaille avec des chercheurs et des entreprises sur des preuves en "
                "Lean 4 et la modélisation."
            ),
            "chapter": {
                "text": (
                    "Abdullah Uyu enseigne les mathématiques aux étudiants et aux lycéens en "
                    "français, en turc et en anglais. Il construit des modèles mathématiques "
                    "avec des chercheurs et formalise des preuves en Lean 4."
                ),
                "alt": "Les dix points et les dix droites du théorème de Desargues",
                "caption": (
                    "Le théorème de Desargues. Nous le formalisons en Lean 4 dans nos "
                    "<a href='#youtube'>cours sur YouTube</a>."
                ),
            },
            "ids": {"offers": "services", "contact": "contact"},
            "heading": "Mathématiques",
            "lead": (
                "Je donne des cours en français, en turc et en anglais. Je travaille aussi "
                "avec des chercheurs et des entreprises sur les preuves en Lean 4 et la "
                "modélisation mathématique."
            ),
            "mail_subject": "Demande de conseil ou de cours",
            "offers_title": "Cours et conseil",
            "offers": [
                {
                    "id": "cours",
                    "title": "Cours de maths",
                    "body": (
                        "Je donne des cours particuliers ou en petits groupes aux élèves du "
                        "secondaire et aux étudiants."
                    ),
                    "features": [
                        (
                            "Mathématiques à l’université",
                            (
                                "J’enseigne l’analyse, l’algèbre linéaire, les "
                                "probabilités, les mathématiques discrètes et les équations "
                                "différentielles."
                            ),
                        ),
                        (
                            "Maths en français",
                            (
                                "Avec les étudiants de l’Université Galatasaray et les "
                                "élèves des lycées français, nous employons les termes "
                                "français de leurs cours."
                            ),
                        ),
                        (
                            "Préparation aux examens",
                            (
                                "Je prépare les élèves au baccalauréat français, aux "
                                "épreuves de maths de l’IB (AA et AI) et aux examens de "
                                "l’année préparatoire de l’Université Galatasaray."
                            ),
                        ),
                        (
                            "Notes de cours",
                            (
                                "Après chaque séance, j’envoie un PDF avec les notions "
                                "abordées et les solutions des exercices."
                            ),
                        ),
                    ],
                },
                {
                    "id": "lean4",
                    "title": "Formalisation en Lean 4",
                    "body": (
                        "Je traduis des raisonnements mathématiques en preuves que Lean "
                        "peut vérifier. J’enseigne aussi cette méthode aux étudiants et aux "
                        "chercheurs."
                    ),
                    "features": [
                        (
                            "Lean 4 et Mathlib",
                            (
                                "En cours individuel ou en groupe, nous étudions les types "
                                "dépendants, les tactiques de preuve et la recherche de "
                                "théorèmes dans Mathlib."
                            ),
                        ),
                        (
                            "Vérification de preuves",
                            (
                                "Je formalise les définitions, lemmes et théorèmes "
                                "d’articles ou de notes de cours et j’en vérifie les "
                                "preuves dans Lean."
                            ),
                        ),
                        (
                            "Appui aux équipes",
                            (
                                "J’aide les équipes de recherche à organiser leurs projets "
                                "Lean, à relire le code et à choisir les premiers résultats "
                                "à démontrer."
                            ),
                        ),
                        (
                            "Aide de l’IA",
                            (
                                "Je développe des outils pour tester dans Lean 4 les étapes "
                                "de preuve proposées par des modèles d’IA."
                            ),
                        ),
                    ],
                },
                {
                    "id": "solutions",
                    "title": "Modélisation et publications",
                    "body": (
                        "Je travaille avec votre équipe sur des projets de recherche, de la "
                        "définition du problème à la présentation des résultats. Nous pouvons "
                        "examiner une question précise lors d’un entretien ou nous réunir "
                        "régulièrement au cours du projet."
                    ),
                    "features": [
                        (
                            "Modélisation mathématique",
                            (
                                "Nous précisons la question de recherche, étudions la "
                                "bibliographie et construisons un modèle mathématique du "
                                "problème."
                            ),
                        ),
                        (
                            "Publications techniques",
                            (
                                "Je prépare les figures et la mise en page des rapports et "
                                "des articles qui présentent les résultats du projet."
                            ),
                        ),
                    ],
                },
            ],
            "contact_title": "Contact",
            "contact_lead": (
                "Indiquez-moi le sujet que vous souhaitez étudier ou le problème que vous "
                "cherchez à résoudre."
            ),
        },
    },
}

# Computer science: programming lessons, AI and automation, and YUXA's apps.
COMPUTING = {
    "person": "Abdullah Uyu",
    "ornament": "rule110",
    "image": "assets/og.png",
    "booking": True,
    "apps": ["ritim", "kasik"],
    "pages": {
        "tr": {
            "path": "bilgisayar-bilimleri/",
            "title": "Programlama dersleri, yapay zekâ ve Android uygulamaları",
            "description": (
                "Abdullah Uyu Python, C ve C++ ile programlama dersi veriyor, ekiplerin "
                "yazılımlarına yapay zekâ ajanları ekliyor ve YUXA’nın Android "
                "uygulamalarını geliştiriyor."
            ),
            "chapter": {
                "text": (
                    "Programlama derslerinde Python, C ve C++ kullanıyoruz. Ekiplerin "
                    "yazılımlarına iş akışları ve yapay zekâ ajanları ekliyor, kendi Android "
                    "uygulamalarımızı geliştiriyoruz."
                ),
                "proof": """\
/-- Düğümün üç yayı var. k numaralı
kesişimde k yayı üstten, öteki ikisi
alttan geçer. -/
theorem yonca :
    ∃ renk : Fin 3 → Fin 3, ∀ k,
      renk k ≠ renk (k + 1) ∧
      renk k ≠ renk (k + 2) ∧
      renk (k + 1) ≠ renk (k + 2) :=
  ⟨id, by decide⟩""",
                "caption": (
                    "Bu Lean 4 ispatı, sayfanın başındaki düğümün her kesişiminde üç rengin "
                    "buluştuğunu gösteriyor."
                ),
            },
            "ids": {"offers": "hizmetler", "apps": "uygulamalar", "contact": "iletisim"},
            "heading": "Bilgisayar bilimleri",
            "lead": (
                "Python, C ve C++ ile programlama dersi veriyorum. Ekiplerin yazılımlarına iş "
                "akışları ve yapay zekâ ajanları ekliyor, YUXA’nın Android uygulamalarını "
                "geliştiriyorum."
            ),
            "mail_subject": "Programlama dersi ve proje talebi",
            "offers_title": "Dersler ve danışmanlık",
            "offers": [
                {
                    "id": "programlama",
                    "title": "Programlama dersleri",
                    "body": (
                        "Lise ve üniversite öğrencileriyle birebir veya küçük gruplar "
                        "hâlinde çalışıyorum."
                    ),
                    "features": [
                        (
                            "Programlama dilleri",
                            (
                                "Konuları Python, C veya C++ ile program yazarak "
                                "işliyoruz."
                            ),
                        ),
                        (
                            "Veri yapıları ve algoritmalar",
                            (
                                "Veri yapılarını inceliyor, algoritmaları birlikte "
                                "tasarlayıp programlıyoruz."
                            ),
                        ),
                        (
                            "Lean 4",
                            (
                                "Lean 4 hem programlama dili hem de ispat denetleyicisidir. "
                                "İspat yazmayı öğrenmek isterseniz <a "
                                "href='../matematik/#lean4'>Lean 4 derslerine</a> bakabilirsiniz."
                            ),
                        ),
                        (
                            "Ders notları",
                            (
                                "Her dersten sonra işlediğimiz konuları ve alıştırmaların "
                                "çözümlerini PDF olarak gönderiyorum."
                            ),
                        ),
                    ],
                },
                {
                    "id": "otomasyon",
                    "title": "Yapay zekâ ve otomasyon",
                    "body": (
                        "Bir yazılım projesinde problemin tanımından sonuçların sunumuna "
                        "kadar ekibinizle çalışıyorum."
                    ),
                    "features": [
                        (
                            "İş akışları ve ajanlar",
                            (
                                "Tekrarlanan işleri belirleyip kullandığınız yazılımlara iş "
                                "akışları ve yapay zekâ ajanları ekliyorum."
                            ),
                        ),
                        (
                            "Çalışma biçimi",
                            (
                                "Tek bir teknik soruyu bir görüşmede ele alabilir veya "
                                "proje boyunca düzenli çalışabiliriz."
                            ),
                        ),
                    ],
                },
            ],
            "apps_title": "Android uygulamaları",
            "all_apps": "Tüm uygulamalar",
            "contact_title": "İletişim",
            "contact_lead": (
                "Ders için çalışmak istediğiniz konuyu, proje içinse çözmek istediğiniz "
                "problemi yazabilirsiniz."
            ),
        },
        "en": {
            "path": "en/computer-science/",
            "title": "Programming lessons, AI and Android apps",
            "description": (
                "Abdullah Uyu teaches programming in Python, C and C++, connects AI agents "
                "to the software that teams use and develops YUXA’s Android apps."
            ),
            "chapter": {
                "text": (
                    "Our programming lessons use Python, C and C++. We connect workflows and "
                    "AI agents to the software that teams use, and we develop our own Android "
                    "apps."
                ),
                "proof": """\
/-- The knot has three arcs. At crossing k,
arc k passes over the other two. -/
theorem trefoil :
    ∃ colour : Fin 3 → Fin 3, ∀ k,
      colour k ≠ colour (k + 1) ∧
      colour k ≠ colour (k + 2) ∧
      colour (k + 1) ≠ colour (k + 2) :=
  ⟨id, by decide⟩""",
                "caption": (
                    "This Lean 4 proof shows that three colours meet at every crossing of the "
                    "knot at the top of the page."
                ),
            },
            "ids": {"offers": "services", "apps": "apps", "contact": "contact"},
            "heading": "Computer science",
            "lead": (
                "I teach programming in Python, C and C++. I connect workflows and AI agents "
                "to the software that teams use, and I develop YUXA’s Android apps."
            ),
            "mail_subject": "Programming lesson or project enquiry",
            "offers_title": "Lessons and consulting",
            "offers": [
                {
                    "id": "programming",
                    "title": "Programming lessons",
                    "body": (
                        "I teach school and university students individually and in small "
                        "groups."
                    ),
                    "features": [
                        (
                            "Programming languages",
                            (
                                "We work through each topic by writing programs in Python, C "
                                "or C++."
                            ),
                        ),
                        (
                            "Data structures and algorithms",
                            (
                                "We study data structures, design algorithms and turn them "
                                "into working programs."
                            ),
                        ),
                        (
                            "Lean 4",
                            (
                                "Lean 4 is both a programming language and a proof checker. "
                                "To learn how to write proofs, see the "
                                "<a href='../maths/#lean4'>Lean 4 lessons</a>."
                            ),
                        ),
                        (
                            "Lesson notes",
                            (
                                "After each lesson I send a PDF with the topics we covered "
                                "and the solutions to the exercises."
                            ),
                        ),
                    ],
                },
                {
                    "id": "automation",
                    "title": "AI and automation",
                    "body": (
                        "I work with teams on software projects, from defining the problem to "
                        "presenting the results."
                    ),
                    "features": [
                        (
                            "Workflows and agents",
                            (
                                "I identify repetitive tasks and connect workflows and AI "
                                "agents to the software your team uses."
                            ),
                        ),
                        (
                            "Working together",
                            (
                                "We can discuss a specific question in a single call or "
                                "meet regularly throughout a project."
                            ),
                        ),
                    ],
                },
            ],
            "apps_title": "Android apps",
            "all_apps": "All apps",
            "contact_title": "Contact",
            "contact_lead": "Tell me what you’re studying or describe the problem you’re working on.",
        },
        "fr": {
            "path": "fr/informatique/",
            "title": "Cours de programmation, IA et applications Android",
            "description": (
                "Abdullah Uyu enseigne la programmation en Python, C et C++, intègre des "
                "agents d’IA aux logiciels des équipes et développe les applications Android "
                "de YUXA."
            ),
            "chapter": {
                "text": (
                    "Nos cours de programmation se font en Python, C et C++. Nous intégrons "
                    "des automatisations et des agents d’IA aux logiciels des équipes et "
                    "développons nos propres applications Android."
                ),
                "proof": """\
/-- Le nœud a trois arcs. Au croisement k,
l’arc k passe au-dessus des deux autres. -/
theorem trefle :
    ∃ couleur : Fin 3 → Fin 3, ∀ k,
      couleur k ≠ couleur (k + 1) ∧
      couleur k ≠ couleur (k + 2) ∧
      couleur (k + 1) ≠ couleur (k + 2) :=
  ⟨id, by decide⟩""",
                "caption": (
                    "Cette preuve en Lean 4 montre que trois couleurs se rencontrent à chaque "
                    "croisement du nœud en haut de la page."
                ),
            },
            "ids": {"offers": "services", "apps": "applications", "contact": "contact"},
            "heading": "Informatique",
            "lead": (
                "Je donne des cours de programmation en Python, C et C++. J’intègre des "
                "automatisations et des agents d’IA aux logiciels des équipes et je développe "
                "les applications Android de YUXA."
            ),
            "mail_subject": "Demande de cours ou de projet informatique",
            "offers_title": "Cours et conseil",
            "offers": [
                {
                    "id": "programmation",
                    "title": "Cours de programmation",
                    "body": (
                        "Je donne des cours particuliers ou en petits groupes aux élèves du "
                        "secondaire et aux étudiants."
                    ),
                    "features": [
                        (
                            "Langages de programmation",
                            (
                                "Nous abordons chaque notion en écrivant des programmes en "
                                "Python, C ou C++."
                            ),
                        ),
                        (
                            "Structures de données et algorithmes",
                            (
                                "Nous étudions les structures de données, puis nous "
                                "concevons des algorithmes et les programmons."
                            ),
                        ),
                        (
                            "Lean 4",
                            (
                                "Lean 4 est à la fois un langage de programmation et un "
                                "vérificateur de preuves. Pour apprendre à écrire des "
                                "preuves, consultez les <a href='../maths/#lean4'>cours "
                                "de Lean 4</a>."
                            ),
                        ),
                        (
                            "Notes de cours",
                            (
                                "Après chaque séance, j’envoie un PDF avec les notions "
                                "abordées et les solutions des exercices."
                            ),
                        ),
                    ],
                },
                {
                    "id": "automatisation",
                    "title": "IA et automatisation",
                    "body": (
                        "Je travaille avec votre équipe sur des projets logiciels, de la "
                        "définition du problème à la présentation des résultats."
                    ),
                    "features": [
                        (
                            "Automatisations et agents",
                            (
                                "Je repère les tâches répétitives et j’intègre des "
                                "automatisations et des agents d’IA aux logiciels de votre "
                                "équipe."
                            ),
                        ),
                        (
                            "Modalités",
                            (
                                "Nous pouvons examiner une question précise lors d’un "
                                "entretien ou nous réunir régulièrement au cours du projet."
                            ),
                        ),
                    ],
                },
            ],
            "apps_title": "Applications Android",
            "all_apps": "Toutes les applications",
            "contact_title": "Contact",
            "contact_lead": (
                "Indiquez-moi le sujet que vous souhaitez étudier ou le problème que vous "
                "cherchez à résoudre."
            ),
        },
    },
}

# Art section (renamed from Ahşap / Woodwork to Sanat / Art for future artistic mediums).
ART = {
    "person": "Durmuş Uyu",
    "categories": woodwork_photos.CATEGORIES,
    "products": woodwork_photos.PRODUCTS,
    "album": woodwork_photos.ALBUM,
    "album_labels": woodwork_photos.ALBUM_LABELS,
    # The photographs on the home page, each with the piece it shows. The first
    # is upright and the others lie on their side, so that together they fill
    # a rectangle on phones.
    "showcase": [
        ("chip-carved-plane-cup-01", "chip-carved-plane-cup"),
        ("rug-pattern-box-01", "rug-pattern-box"),
        ("small-chestnut-cup-03", "small-chestnut-cup"),
    ],
    "photo_dir": "assets/woodwork/",
    "photo_alt": {
        "tr": "El oyması ahşap eser: {}",
        "en": "Hand-carved wooden piece: {}",
        "fr": "Pièce en bois sculptée à la main : {}",
    },
    "ornament": "rings",
    "image": "assets/og-art.jpg",
    "booking": False,
    "show_kasik_callout": True,
    "pages": {
        "tr": {
            "path": "sanat/",
            "title": "Sanat",
            "description": (
                "Durmuş Uyu’nun el oyması ahşap kaşık, kuksa, kâse ve kutuları. Özel "
                "siparişler ve el aletleriyle oyma atölyeleri."
            ),
            "chapter": {
                "text": (
                    "Durmuş Uyu ahşaptan kutu, bardak, kâse ve kaşık oyuyor. Sipariş üzerine "
                    "çalışıyor, yeni başlayanlar ve gruplar için oyma atölyeleri düzenliyor."
                ),
                "caption": (
                    "Türk üçgeni oymalı çınar bardak, halı desenli kutu ve küçük kestane "
                    "bardak."
                ),
            },
            "ids": {
                "gallery": "eserler",
                "album": "album",
                "offers": "siparis-ve-atolyeler",
                "contact": "iletisim",
            },
            "heading": "Sanat",
            "lead": (
                "Kaşık, kuksa, kâse ve kutuları elde oyuyorum. Özel sipariş alıyor, yeni "
                "başlayanlar ve gruplar için atölyeler düzenliyorum."
            ),
            "mail_subject": "Sanat ve atölye talebi",
            "gallery_title": "Eserler",
            "index_label": "Eserler",
            "one_photo": "1 fotoğraf",
            "count": "{} fotoğraf",
            "album_title": "Atölyeden fotoğraflar",
            "show_album": "{} fotoğrafın tümünü göster",
            "offers_title": "Özel sipariş ve atölyeler",
            "offers": [
                {
                    "id": "siparis",
                    "title": "Özel sipariş",
                    "body": (
                        "Kullanacağınız yere göre parçanın ölçülerini, biçimini ve ağacını "
                        "birlikte seçebiliriz."
                    ),
                    "features": [
                        (
                            "Kaşıklar ve ölçekler",
                            (
                                "Şimşir, meşe, akçaağaç ve gürgen gibi ağaçlardan kaşık ve "
                                "ölçek oyuyorum."
                            ),
                        ),
                        (
                            "Kuksalar ve kâseler",
                            (
                                "Kuksa, İskandinav geleneğinde ahşaptan oyulan bir "
                                "bardaktır. Fincan ve kâse de yapıyorum."
                            ),
                        ),
                        (
                            "Kutular",
                            "Kapaklı kutulara oyma veya boyama yoluyla desen işliyorum.",
                        ),
                        (
                            "Tepsiler ve diğer işler",
                            (
                                "Tepsi ve benzeri parçaları istediğiniz ölçülere göre "
                                "tasarlıyorum."
                            ),
                        ),
                    ],
                },
                {
                    "id": "atolyeler",
                    "title": "Oyma atölyeleri",
                    "body": (
                        "Atölyede el aletleriyle çalışıyoruz. Daha önce ahşap oymuş olmanız "
                        "gerekmiyor."
                    ),
                    "features": [
                        (
                            "İlk kaşığınız",
                            (
                                "Bir tahta parçasına kaşığın şeklini çiziyor, çanağını "
                                "oyuyor ve sapını biçimlendiriyoruz."
                            ),
                        ),
                        (
                            "El aletleri",
                            (
                                "Ağacın lif yönünü okumayı, bıçağı ve oluklu iskarpelayı "
                                "güvenli kullanmayı gösteriyorum."
                            ),
                        ),
                        (
                            "Gruplar",
                            (
                                "Okullar, şirketler ve topluluklar için grup atölyeleri "
                                "düzenliyorum."
                            ),
                        ),
                        (
                            "Malzemeler",
                            (
                                "Her katılımcı için ahşabı ve el aletlerini ben "
                                "getiriyorum."
                            ),
                        ),
                    ],
                },
            ],
            "kasik_callout": {
                "title": "Konya Kaşığı Atölyesi",
                "text": (
                    "Android uygulamamızda kaşığın ölçülerini belirleyip oyma için gerçek "
                    "boyutlu bir şablon hazırlayabilirsiniz."
                ),
                "link": "Uygulama hakkında",
            },
            "contact_title": "Sipariş ve iletişim",
            "contact_lead": (
                "Sipariş için beğendiğiniz eserin bağlantısını, atölye için katılımcı "
                "sayısını ve düşündüğünüz tarihi yazabilirsiniz."
            ),
        },
        "en": {
            "path": "en/art/",
            "title": "Art",
            "description": (
                "Hand-carved wooden spoons, kuksas, bowls and boxes by Durmuş Uyu, made to "
                "order, alongside carving workshops for beginners and groups."
            ),
            "chapter": {
                "text": (
                    "Durmuş Uyu carves boxes, cups, bowls and spoons from wood. He takes "
                    "commissions and runs carving workshops for beginners and groups."
                ),
                "caption": (
                    "A cup in plane wood carved with Turkish triangles, a box painted with a "
                    "rug pattern and a small chestnut cup."
                ),
            },
            "ids": {
                "gallery": "works",
                "album": "album",
                "offers": "commissions-and-workshops",
                "contact": "contact",
            },
            "heading": "Art",
            "lead": (
                "I carve wooden spoons, cups, bowls and boxes by hand. I take commissions "
                "and run carving workshops for beginners and groups."
            ),
            "mail_subject": "Art and workshop enquiry",
            "gallery_title": "Works",
            "index_label": "Pieces",
            "one_photo": "1 photo",
            "count": "{} photos",
            "album_title": "Studio photographs",
            "show_album": "Show all {} photos",
            "offers_title": "Commissions and workshops",
            "offers": [
                {
                    "id": "commissions",
                    "title": "Commissions",
                    "body": (
                        "We can choose the wood, shape and dimensions together based on how "
                        "you plan to use the piece."
                    ),
                    "features": [
                        (
                            "Spoons and scoops",
                            (
                                "I carve spoons and scoops from boxwood, oak, maple and "
                                "hornbeam, among other woods."
                            ),
                        ),
                        (
                            "Kuksas and bowls",
                            (
                                "A kuksa is a traditional Nordic drinking cup carved from "
                                "wood. I also make cups and bowls for everyday use."
                            ),
                        ),
                        ("Boxes", "I make lidded boxes with carved or painted decoration."),
                        (
                            "Trays and other pieces",
                            (
                                "I design trays and individual pieces to fit your space and "
                                "measurements."
                            ),
                        ),
                    ],
                },
                {
                    "id": "workshops",
                    "title": "Carving workshops",
                    "body": (
                        "We work with hand tools. You can join even if you have never "
                        "carved wood before."
                    ),
                    "features": [
                        (
                            "Your first spoon",
                            (
                                "We mark out a spoon on a wooden blank, hollow out the bowl "
                                "and shape the handle."
                            ),
                        ),
                        (
                            "Hand tools",
                            (
                                "I show you how to read the grain and use a carving knife "
                                "and gouge safely."
                            ),
                        ),
                        (
                            "Groups",
                            (
                                "I run group workshops for schools, companies and community "
                                "organisations."
                            ),
                        ),
                        (
                            "Materials",
                            "I provide the wood and hand tools for each participant.",
                        ),
                    ],
                },
            ],
            "kasik_callout": {
                "title": "Konya Spoon Studio",
                "text": (
                    "Set the dimensions of a spoon in our Android app and print a full-size "
                    "template for carving."
                ),
                "link": "About the app",
            },
            "contact_title": "Orders and contact",
            "contact_lead": (
                "For a commission, send a link to a piece you like. For a workshop, include "
                "the group size and your preferred dates."
            ),
        },
        "fr": {
            "path": "fr/art/",
            "title": "Art",
            "description": (
                "Cuillères, kuksas, bols et boîtes sculptés à la main par Durmuş Uyu, sur "
                "commande, et ateliers de sculpture pour débutants et groupes."
            ),
            "chapter": {
                "text": (
                    "Durmuş Uyu sculpte dans le bois des boîtes, des tasses, des bols et des "
                    "cuillères. Il travaille sur commande et anime des ateliers pour les "
                    "débutants et les groupes."
                ),
                "caption": (
                    "Une tasse en platane sculptée de triangles turcs, une boîte peinte d’un "
                    "motif de tapis et une petite tasse en châtaignier."
                ),
            },
            "ids": {
                "gallery": "oeuvres",
                "album": "album",
                "offers": "commandes-et-ateliers",
                "contact": "contact",
            },
            "heading": "Art",
            "lead": (
                "Je sculpte à la main des cuillères, des tasses, des bols et des boîtes en "
                "bois. Je travaille sur commande et j’anime des ateliers pour les débutants "
                "et les groupes."
            ),
            "mail_subject": "Demande Art et ateliers",
            "gallery_title": "Œuvres",
            "index_label": "Pièces",
            "one_photo": "1 photo",
            "count": "{} photos",
            "album_title": "Photos de l’atelier",
            "show_album": "Voir les {} photos",
            "offers_title": "Commandes et ateliers",
            "offers": [
                {
                    "id": "commandes",
                    "title": "Commandes",
                    "body": (
                        "Nous choisissons ensemble l’essence de bois, la forme et les "
                        "dimensions de la pièce en fonction de son usage."
                    ),
                    "features": [
                        (
                            "Cuillères et doseurs",
                            (
                                "Je sculpte des cuillères et des doseurs, notamment en "
                                "buis, en chêne, en érable et en charme."
                            ),
                        ),
                        (
                            "Kuksas et bols",
                            (
                                "La kuksa est une tasse nordique traditionnelle sculptée "
                                "dans le bois. Je réalise aussi des tasses et des bols pour "
                                "le quotidien."
                            ),
                        ),
                        (
                            "Boîtes",
                            (
                                "Je fabrique des boîtes à couvercle ornées de motifs "
                                "sculptés ou peints."
                            ),
                        ),
                        (
                            "Plateaux et autres pièces",
                            (
                                "Je dessine des plateaux et des pièces uniques aux "
                                "dimensions de votre choix."
                            ),
                        ),
                    ],
                },
                {
                    "id": "ateliers",
                    "title": "Ateliers de sculpture",
                    "body": (
                        "Nous travaillons avec des outils à main. Les ateliers sont ouverts "
                        "aux débutants."
                    ),
                    "features": [
                        (
                            "Votre première cuillère",
                            (
                                "Nous traçons la cuillère sur une pièce de bois, creusons "
                                "le cuilleron et façonnons le manche."
                            ),
                        ),
                        (
                            "Outils à main",
                            (
                                "Je vous montre comment lire le fil du bois et manier le "
                                "couteau et la gouge en toute sécurité."
                            ),
                        ),
                        (
                            "Groupes",
                            (
                                "J’anime des ateliers pour les écoles, les entreprises et "
                                "les associations."
                            ),
                        ),
                        (
                            "Matériel",
                            "Je fournis le bois et les outils pour chaque participant.",
                        ),
                    ],
                },
            ],
            "kasik_callout": {
                "title": "Konya Spoon Studio",
                "text": (
                    "Définissez les dimensions de votre cuillère dans notre application "
                    "Android et imprimez un gabarit grandeur nature."
                ),
                "link": "Voir l’application",
            },
            "contact_title": "Commandes et contact",
            "contact_lead": (
                "Pour une commande, envoyez-moi le lien d’une pièce qui vous plaît. Pour un "
                "atelier, précisez le nombre de participants et les dates souhaitées."
            ),
        },
    },
}

# Konya Spoon Studio (Konya Kaşığı Atölyesi), a paid Android CAD/CAM application.
KASIK_APP = {
    "key": "kasik",
    "languages": ["tr", "en"],
    "schema": {
        "alternateName": ["Konya Spoon Studio", "Konya Kaşığı Atölyesi"],
        "applicationCategory": "DesignApplication",
    },
    "package_id": "com.goofysalamander.kasik",
    "icon": "assets/kasik-icon.svg",
    "cover": "assets/kasik-cover.svg",
    "image": "assets/og-kasik.png",
    "privacy_path": "konya-kasigi/privacy/",
    "support_email": APP_SUPPORT_EMAIL,
    "pages": {
        "tr": {
            "path": "konya-kasigi/",
            "privacy_anchor": "#turkce",
            "title": "Konya Kaşığı Atölyesi ile 3B kaşık tasarımı",
            "description": (
                "Konya kaşıkları için çevrimdışı çalışan bir Android CAD/CAM uygulaması. Üç "
                "boyutlu modelden gerçek boyutlu PDF çizimleri, STL ve DXF dosyaları "
                "oluşturun."
            ),
            "ids": {
                "features": "ozellikler",
                "exports": "ciktilar",
                "privacy": "gizlilik",
                "contact": "iletisim",
            },
            "summary": {
                "text": (
                    "Konya kaşığını üç boyutlu tasarlayın. Oyma için gerçek boyutlu bir "
                    "şablon, CNC tezgâhı için STL veya DXF dosyası hazırlayın. Uygulama "
                    "geliştirme aşamasında."
                ),
                "cta": "Tasarım araçları",
                "privacy_link": "Gizlilik politikası",
            },
            "heading": "Konya Kaşığı Atölyesi",
            "lead": (
                "Geleneksel Konya kaşığının sapını ve çanağını Android telefonunuzda veya "
                "tabletinizde tasarlayın. Ölçüleri değiştirdiğinizde teknik çizimler ve 3B "
                "model birlikte güncellenir."
            ),
            "cover_alt": (
                "Konya Kaşığı Atölyesi parametrik CAD görünümü: geleneksel Konya kaşığının "
                "üst plan, yan kesit, teğet kılavuzları ve D-D kesit çizimi."
            ),
            "cta_privacy": "Gizlilik politikası",
            "cta_contact": "Bize yazın",
            "mail_subject": "Konya Kaşığı Atölyesi hakkında",
            "specs": [
                ("69", "Parametrik ölçü"),
                ("OpenGL ES 3.0", "Gerçek zamanlı 3B"),
                ("5 biçim", "PDF, STL, DXF, PNG, JSON"),
                ("0 izin", "İnternetsiz ve reklamsız"),
            ],
            "features_title": "Kaşık tasarımı",
            "pillars": [
                {
                    "title": "Çanak ve sap",
                    "body": (
                        "Ölçüleri belirlerken ahşap hacmini, çanağın kapasitesini ve "
                        "kaşığın ağırlık merkezini görebilirsiniz."
                    ),
                    "features": [
                        (
                            "İki yumurta modeli",
                            (
                                "Çanağın iç ve dış yüzeyleri iki Hügelschäffer yumurtasıyla "
                                "tanımlanır. A kipinde aralığı siz seçersiniz. B kipinde "
                                "uygulama aralığı boyun tepesine (l₂) göre ayarlar."
                            ),
                        ),
                        (
                            "Geleneksel çanak",
                            (
                                "Bu modelde (f₂) kenar genişliği sabittir. Süpereliptik "
                                "gövdede omurga hattını ve cidarın en ince yerini 3B "
                                "görünümde inceleyebilirsiniz."
                            ),
                        ),
                        (
                            "Simetrik ve asimetrik çizim",
                            (
                                "İki yarıyı ayrı ayrı biçimlendirebilir, sapın veya çanağın "
                                "ucunu orta eksenden kaydırabilirsiniz."
                            ),
                        ),
                        (
                            "Profil eğrileri",
                            (
                                "Teğet üçgenleriyle içbükey ve dışbükey eğrileri "
                                "ayarlayabilir, şerit testerede kesilecek parçanın kaba "
                                "biçimini görebilirsiniz."
                            ),
                        ),
                    ],
                },
                {
                    "title": "Çizim ve model",
                    "body": (
                        "Üstten ve yandan çizimleri düzenleyebilir veya doğrudan 3B model "
                        "üzerinde çalışabilirsiniz."
                    ),
                    "features": [
                        (
                            "Görünüm",
                            (
                                "Yedi kamera açısı arasından seçim yapın. Şimşir dokusunu, "
                                "tel kafesi ve orta kesiti incelemek için modeli boyuna "
                                "ekseni etrafında döndürün."
                            ),
                        ),
                        (
                            "3B düzenleme",
                            (
                                "Üst ve yan çizimlerin kontrol noktalarını kaşığın "
                                "yüzeyinde sürükleyerek biçimini değiştirin."
                            ),
                        ),
                        (
                            "2B çizim",
                            (
                                "Çizimi %50 ile %4000 arasında büyütüp küçültün. Ölçüleri "
                                "sayıyla girin veya 10 mm aralıklı ızgarayı kullanın. "
                                "Uygulama üretim sınırlarını aşan yerleri işaretler."
                            ),
                        ),
                        (
                            "Telefon ve tablet",
                            (
                                "Telefonda bölünmüş ekranı, tablette birden çok paneli "
                                "kullanabilirsiniz. Uygulamada hazır modeller, yerel arşiv, 50 adımlık "
                                "geri alma, Türkçe ve İngilizce arayüz ile açık ve koyu "
                                "temalar bulunur."
                            ),
                        ),
                    ],
                },
            ],
            "exports_title": "Dosya biçimleri",
            "exports_lead": "Dosyaları cihazınıza kaydedebilir veya doğrudan paylaşabilirsiniz.",
            "exports": [
                (
                    "PDF",
                    "Gerçek boyutlu teknik çizim",
                    (
                        "İki sayfalık A4 çizimde üst ve yan görünüşler, altı enine kesit, "
                        "ağırlık merkezi, ölçü tablosu ve baskı ölçeğini kontrol etmek için "
                        "25 mm uzunluğunda bir çizgi yer alır."
                    ),
                ),
                (
                    "STL",
                    "Üç boyutlu ağ",
                    (
                        "CNC freze ve 3B yazıcı için milimetre cinsinden ikili STL biçiminde kapalı bir üçgen "
                        "ağ oluşturur. Modelin tabanı Z = 0 düzlemindedir."
                    ),
                ),
                (
                    "DXF",
                    "Kesim şablonu",
                    (
                        "Şerit testere, pantograf ve 2B CAM için üst ve yan kontürleri ayrı "
                        "katmanlarda saklar. Dosya biçimi R12 ASCII’dir."
                    ),
                ),
                (
                    "PNG",
                    "Görünüş paftaları",
                    (
                        "1920 x 1200 piksel boyutunda bir 3B görüntü ve altı görünüşlü bir "
                        "teknik pafta oluşturur."
                    ),
                ),
                (
                    "JSON",
                    "Tasarım dosyası",
                    (
                        "Tasarımı tekrar düzenleyebilmeniz için ölçüleri ve tercihleri "
                        "saklar."
                    ),
                ),
            ],
            "privacy_title": "Gizlilik",
            "privacy_body": (
                "Uygulama çevrimdışı çalışır ve internet izni istemez. Hesap açmanız "
                "gerekmez. Reklam ve izleme yazılımı içermez. Tasarımlarınız cihazınızda "
                "kalır."
            ),
            "privacy_cta": "Gizlilik politikası",
            "contact_title": "Destek ve bilgilendirme",
            "contact_lead": (
                "Çıkış tarihi veya uygulamanın atölyenizde kullanımıyla ilgili sorularınızı "
                "iletebilirsiniz."
            ),
            "status": "Uygulama geliştirme aşamasında. Google Play’de ücretli olarak sunulacak.",
        },
        "en": {
            "path": "en/konya-spoon-studio/",
            "privacy_anchor": "#english",
            "title": "3D spoon design with Konya Spoon Studio for Android",
            "description": (
                "Offline 3D CAD/CAM for traditional Konya spoons on Android. Create "
                "full-size PDF drawings, STL meshes and DXF templates from one model."
            ),
            "ids": {
                "features": "features",
                "exports": "exports",
                "privacy": "privacy",
                "contact": "contact",
            },
            "summary": {
                "text": (
                    "Model a traditional Konya spoon in 3D. Print a full-size carving "
                    "template or export STL and DXF files for machining. The app is in "
                    "development."
                ),
                "cta": "Design tools",
                "privacy_link": "Privacy policy",
            },
            "heading": "Konya Spoon Studio",
            "lead": (
                "Design a traditional Konya spoon on your Android phone or tablet. Adjust "
                "the handle and bowl dimensions to update the drawings and the 3D model "
                "together."
            ),
            "cover_alt": (
                "Konya Spoon Studio parametric CAD drawing showing top plan view, side "
                "elevation, tangent construction guides and cross-section D-D."
            ),
            "cta_privacy": "Privacy policy",
            "cta_contact": "Contact us",
            "mail_subject": "Konya Spoon Studio enquiry",
            "specs": [
                ("69", "Parametric controls"),
                ("OpenGL ES 3.0", "Real-time 3D viewport"),
                ("5 formats", "PDF, STL, DXF, PNG, JSON"),
                ("0 permissions", "No internet, no tracking"),
            ],
            "features_title": "Designing a spoon",
            "pillars": [
                {
                    "title": "Bowl and handle",
                    "body": (
                        "As you change the dimensions, the app calculates the volume of "
                        "wood, the capacity of the bowl and the spoon’s centre of gravity."
                    ),
                    "features": [
                        (
                            "Two-egg model",
                            (
                                "Two Hügelschäffer eggs define the inside and outside of "
                                "the bowl. Set their spacing by hand in mode A or let mode "
                                "B fit the bowl to the neck peak (l₂)."
                            ),
                        ),
                        (
                            "Traditional bowl",
                            (
                                "This model (f₂) has a constant rim width and a "
                                "superelliptic outer profile. The 3D view shows the keel "
                                "and the thinnest part of the wall."
                            ),
                        ),
                        (
                            "Symmetry",
                            (
                                "Shape the two halves independently. Move the tip of the "
                                "handle or bowl away from the centre line to make an "
                                "asymmetric spoon."
                            ),
                        ),
                        (
                            "Profile curves",
                            (
                                "Use tangent triangles to adjust concave and convex curves. "
                                "Preview the rough outline of the blank for the band saw."
                            ),
                        ),
                    ],
                },
                {
                    "title": "Drawings and model",
                    "body": "Edit the plan and side views or work directly on the 3D model.",
                    "features": [
                        (
                            "Viewing the spoon",
                            (
                                "Choose from seven camera angles, including a view along "
                                "the rim. Rotate the spoon about its long axis and inspect "
                                "the boxwood grain, wireframe or centre section."
                            ),
                        ),
                        (
                            "3D editing",
                            (
                                "Drag control points from the plan and side drawings on the "
                                "spoon’s surface to change its shape."
                            ),
                        ),
                        (
                            "2D drawing",
                            (
                                "Zoom from 50% to 4000%. Enter exact dimensions or use the "
                                "10 mm grid. The editor marks areas that fall outside "
                                "machining limits."
                            ),
                        ),
                        (
                            "Phones and tablets",
                            (
                                "Adjust the split view on phones or use several panels on "
                                "tablets. The app includes Konya presets, a local library, "
                                "50 levels of undo, light and dark themes and a choice of "
                                "English or Turkish."
                            ),
                        ),
                    ],
                },
            ],
            "exports_title": "Export formats",
            "exports_lead": "Save the files to your device or share them directly from the app.",
            "exports": [
                (
                    "PDF",
                    "Full-size technical drawing",
                    (
                        "Two A4 pages show the plan and side views, six cross sections, "
                        "centre of gravity and dimensions. A 25 mm reference line lets you "
                        "check the print scale."
                    ),
                ),
                (
                    "STL",
                    "3D mesh",
                    (
                        "A closed triangle mesh in binary STL, in millimetres for CNC milling and 3D "
                        "printing. The model sits on the Z = 0 plane."
                    ),
                ),
                (
                    "DXF",
                    "Cutting template",
                    (
                        "An R12 ASCII file with plan and side outlines on separate layers "
                        "for band saws, pantographs and 2D CAM."
                    ),
                ),
                (
                    "PNG",
                    "Reference images",
                    (
                        "The current 3D view at 1920 x 1200 pixels and a reference sheet "
                        "with six orthographic views."
                    ),
                ),
                (
                    "JSON",
                    "Design file",
                    (
                        "Saves dimensions and settings so you can edit the model again or "
                        "share it."
                    ),
                ),
            ],
            "privacy_title": "Privacy",
            "privacy_body": (
                "The app works offline without internet permission. It requires no account, "
                "contains no ads or trackers and keeps your designs on your device."
            ),
            "privacy_cta": "Privacy policy",
            "contact_title": "Support and enquiries",
            "contact_lead": "Write to us about the release or how to use the app in your workshop.",
            "status": "We’re developing the app for release as a paid download on Google Play.",
        },
        "fr": {
            "path": "fr/konya-spoon-studio/",
            "privacy_anchor": "#english",
            "title": "Conception de cuillères en 3D avec Konya Spoon Studio",
            "description": (
                "Application Android de CAO/FAO hors ligne pour les cuillères de Konya. "
                "Produisez des plans PDF grandeur nature, des maillages STL et des gabarits "
                "DXF."
            ),
            "ids": {
                "features": "fonctionnalites",
                "exports": "exports",
                "privacy": "confidentialite",
                "contact": "contact",
            },
            "summary": {
                "text": (
                    "Modélisez une cuillère de Konya en 3D. Imprimez un gabarit grandeur "
                    "nature ou exportez des fichiers STL et DXF pour l’usinage. Application "
                    "en développement."
                ),
                "cta": "Outils de conception",
                "privacy_link": "Politique de confidentialité",
            },
            "heading": "Konya Spoon Studio",
            "lead": (
                "Dessinez une cuillère traditionnelle de Konya sur votre téléphone ou "
                "tablette Android. Quand vous modifiez les dimensions du manche ou du "
                "cuilleron, les plans et le modèle 3D se mettent à jour."
            ),
            "cover_alt": (
                "Dessin CAO paramétrique de Konya Spoon Studio : vue de dessus, profil "
                "latéral, guides tangents et coupe D-D."
            ),
            "cta_privacy": "Politique de confidentialité",
            "cta_contact": "Nous écrire",
            "mail_subject": "Demande Konya Spoon Studio",
            "specs": [
                ("69", "Paramètres géométriques"),
                ("OpenGL ES 3.0", "Rendu 3D temps réel"),
                ("5 formats", "PDF, STL, DXF, PNG, JSON"),
                ("0 permission", "Sans internet ni suivi"),
            ],
            "features_title": "Conception d’une cuillère",
            "pillars": [
                {
                    "title": "Cuilleron et manche",
                    "body": (
                        "À chaque modification des dimensions, l’application calcule le "
                        "volume de bois, la contenance du cuilleron et le centre de gravité "
                        "de la cuillère."
                    ),
                    "features": [
                        (
                            "Modèle à deux œufs",
                            (
                                "Deux œufs de Hügelschäffer définissent les surfaces "
                                "intérieure et extérieure du cuilleron. Réglez leur écart "
                                "en mode A ou laissez le mode B l’ajuster au sommet du col "
                                "(l₂)."
                            ),
                        ),
                        (
                            "Cuilleron traditionnel",
                            (
                                "Ce modèle (f₂) présente un bord de largeur constante et un "
                                "profil extérieur superelliptique. La vue 3D montre l’arête "
                                "et la partie la plus mince de la paroi."
                            ),
                        ),
                        (
                            "Symétrie",
                            (
                                "Modelez les deux moitiés séparément. Décalez le bout du "
                                "manche ou du cuilleron par rapport à l’axe pour obtenir "
                                "une forme asymétrique."
                            ),
                        ),
                        (
                            "Courbes du profil",
                            (
                                "Réglez les courbes concaves et convexes à l’aide de "
                                "triangles tangents. Affichez le contour de l’ébauche à "
                                "découper à la scie à ruban."
                            ),
                        ),
                    ],
                },
                {
                    "title": "Plans et modèle",
                    "body": (
                        "Modifiez les vues de dessus et de profil ou travaillez directement "
                        "sur le modèle 3D."
                    ),
                    "features": [
                        (
                            "Vues de la cuillère",
                            (
                                "Choisissez parmi sept angles de vue. Faites pivoter la "
                                "cuillère autour de son axe longitudinal pour examiner le "
                                "veinage du buis, le maillage ou la coupe centrale."
                            ),
                        ),
                        (
                            "Modification en 3D",
                            (
                                "Déplacez les points de contrôle des vues de dessus et de "
                                "profil sur la surface de la cuillère pour en modifier la "
                                "forme."
                            ),
                        ),
                        (
                            "Dessin en 2D",
                            (
                                "Réglez le zoom de 50 % à 4 000 %. Saisissez les dimensions "
                                "ou utilisez la grille de 10 mm. L’éditeur signale les "
                                "zones qui dépassent les limites d’usinage."
                            ),
                        ),
                        (
                            "Téléphones et tablettes",
                            (
                                "Ajustez l’écran partagé sur téléphone ou utilisez "
                                "plusieurs panneaux sur tablette. L’application propose des "
                                "modèles de Konya, 50 niveaux d’annulation, deux thèmes et "
                                "une interface en turc ou en anglais."
                            ),
                        ),
                    ],
                },
            ],
            "exports_title": "Formats d’exportation",
            "exports_lead": (
                "Enregistrez les fichiers sur votre appareil ou partagez-les depuis "
                "l’application."
            ),
            "exports": [
                (
                    "PDF",
                    "Plan grandeur nature",
                    (
                        "Deux pages A4 présentent les vues de dessus et de profil, six "
                        "coupes, le centre de gravité et les cotes. Un trait de 25 mm "
                        "permet de vérifier l’échelle d’impression."
                    ),
                ),
                (
                    "STL",
                    "Maillage 3D",
                    (
                        "Maillage triangulaire fermé au format STL binaire, en millimètres, pour le fraisage CNC "
                        "et l’impression 3D. Le modèle repose sur le plan Z = 0."
                    ),
                ),
                (
                    "DXF",
                    "Gabarit de découpe",
                    (
                        "Fichier R12 ASCII avec contours de dessus et de profil sur des "
                        "calques distincts pour la scie à ruban, le pantographe et la FAO "
                        "2D."
                    ),
                ),
                (
                    "PNG",
                    "Vues de référence",
                    (
                        "Vue 3D actuelle de 1 920 x 1 200 pixels et planche de six vues "
                        "orthogonales."
                    ),
                ),
                (
                    "JSON",
                    "Fichier de conception",
                    (
                        "Conserve les dimensions et les réglages pour modifier ou partager "
                        "le modèle."
                    ),
                ),
            ],
            "privacy_title": "Confidentialité",
            "privacy_body": (
                "L’application fonctionne hors ligne sans autorisation d’accès à Internet. "
                "Elle ne nécessite aucun compte et ne contient ni publicité ni traceur. Vos "
                "modèles restent sur votre appareil."
            ),
            "privacy_cta": "Politique de confidentialité",
            "contact_title": "Support et renseignements",
            "contact_lead": (
                "Écrivez-nous pour toute question sur la sortie de l’application ou son "
                "utilisation en atelier."
            ),
            "status": (
                "L’application est en cours de développement. Elle sera payante sur Google "
                "Play."
            ),
        },
    },
}

# Authoritative bilingual Privacy Policy for Konya Spoon Studio (matches apps/konya-spoon-studio/PRIVACY_POLICY.md).
KASIK_PRIVACY = {
    "path": "konya-kasigi/privacy/",
    "effective_date": "2026-12-06",
    "package_id": "com.goofysalamander.kasik",
    "contact_email": APP_SUPPORT_EMAIL,
    "title": "Konya Spoon Studio Privacy Policy / Konya Kaşığı Atölyesi Gizlilik Politikası",
    "description": (
        "Privacy Policy for Konya Spoon Studio (Konya Kaşığı Atölyesi, "
        "com.goofysalamander.kasik): 100% offline Android CAD/CAM app with zero data collection."
    ),
    "english": {
        "heading": "Konya Spoon Studio Privacy Policy",
        "sections": [
            (
                "1. Zero Data Collection and 100% Offline Operation",
                [
                    (
                        "<strong>Konya Spoon Studio</strong> is a standalone, completely offline "
                        "parametric CAD/CAM application. The app <strong>does not request the "
                        "<code>INTERNET</code> permission</strong> and <strong>does not connect "
                        "to any server</strong>."
                    ),
                    (
                        "We <strong>do not collect, transmit, store externally, sell, or "
                        "share</strong> any personal data, device identifiers, advertising IDs, "
                        "analytics, crash telemetry, location data, or user-created design files."
                    ),
                ],
            ),
            (
                "2. Local On-Device Storage",
                [
                    (
                        "Your saved spoon designs (<code>saved_designs.json</code>) and "
                        "interface preferences (language, theme, active parameters) are stored "
                        "strictly in your device’s private application storage. If you have "
                        "Android Backup enabled on your device, Android may back up those local "
                        "design files and preferences to your personal Google account according "
                        "to your system settings."
                    ),
                ],
            ),
            (
                "3. Exports and File Access",
                [
                    (
                        "The app does not request broad device storage permissions. When you "
                        "choose <strong>Save to Device</strong>, <strong>Open .json File</strong>, "
                        "or <strong>Share</strong>, Android’s system Storage Access Framework "
                        "(SAF) or system Share sheet lets you grant access solely to the specific "
                        "file or destination you pick. Temporary files created solely for sharing "
                        "are stored in the app’s private cache and automatically pruned."
                    ),
                ],
            ),
            (
                "4. Third-Party Services and Ads",
                [
                    (
                        "Konya Spoon Studio contains <strong>no third-party advertising SDKs, "
                        "no analytics SDKs, no tracking SDKs, and no third-party account "
                        "logins</strong>. Purchase billing and installation are handled "
                        "exclusively by Google Play under Google’s Privacy Policy."
                    ),
                ],
            ),
            (
                "5. Children’s Privacy",
                [
                    (
                        "Konya Spoon Studio is a woodworking and CAD design tool intended for "
                        "adult makers and craftspeople (18+). Because the app collects no data "
                        "of any kind, it does not knowingly collect personal information from "
                        "children or any other users."
                    ),
                ],
            ),
            (
                "6. Changes and Contact",
                [
                    (
                        "If this Privacy Policy is updated in a future release, the updated "
                        "version will be published at the same URL with a revised effective "
                        f"date. For privacy questions or support requests, contact: "
                        f'<a href="mailto:{APP_SUPPORT_EMAIL}">{APP_SUPPORT_EMAIL}</a>.'
                    ),
                ],
            ),
        ],
    },
    "turkish": {
        "heading": "Konya Kaşığı Atölyesi Gizlilik Politikası",
        "sections": [
            (
                "1. Sıfır Veri Toplama ve %100 Çevrimdışı Çalışma",
                [
                    (
                        "<strong>Konya Kaşığı Atölyesi</strong>, tamamen çevrimdışı çalışan "
                        "bağımsız bir parametrik CAD/CAM uygulamasıdır. Uygulama <strong>internet "
                        "(<code>INTERNET</code>) izni istemez</strong> ve hiçbir harici sunucuya "
                        "bağlanmaz."
                    ),
                    (
                        "Hiçbir kişisel veri, cihaz kimliği, reklam kimliği, kullanım analitiği, "
                        "konum bilgisi veya kullanıcı tasarım dosyası <strong>toplanmaz, harici "
                        "olarak saklanmaz, satılmaz veya üçüncü taraflarla paylaşılmaz</strong>."
                    ),
                ],
            ),
            (
                "2. Cihaz İçi Yerel Depolama",
                [
                    (
                        "Kaydettiğiniz kaşık tasarımları (<code>saved_designs.json</code>) ve "
                        "arayüz tercihleriniz (dil, tema, etkin ölçüler) yalnızca cihazınızın "
                        "özel uygulama depolama alanında saklanır. Cihazınızda Android Yedekleme "
                        "etkinse, sistem ayarlarınıza bağlı olarak bu yerel tasarım ve tercih "
                        "dosyaları kendi Google hesabınıza yedeklenebilir."
                    ),
                ],
            ),
            (
                "3. Dışa Aktarım ve Dosya Erişimi",
                [
                    (
                        "Uygulama genel depolama izni talep etmez. <strong>Dosyaya Kaydet</strong>, "
                        "<strong>.json dosyası aç</strong> veya <strong>Paylaş</strong> "
                        "işlemlerinde Android’in sistem dosya seçicisi (SAF) ve paylaşım ekranı "
                        "aracılığıyla yalnızca sizin seçtiğiniz dosya veya hedefe erişim verilir. "
                        "Paylaşım için oluşturulan geçici dosyalar özel önbellekte tutulur ve "
                        "otomatik olarak temizlenir."
                    ),
                ],
            ),
            (
                "4. Üçüncü Taraf Hizmetler ve Reklamlar",
                [
                    (
                        "Uygulama hiçbir reklam SDK’sı, analitik aracı, takip yazılımı veya hesap "
                        "girişi içermez. Satın alma ve kurulum süreçleri yalnızca Google Play "
                        "tarafından Google Gizlilik Politikası kapsamında yürütülür."
                    ),
                ],
            ),
            (
                "5. Çocukların Gizliliği",
                [
                    (
                        "Konya Kaşığı Atölyesi, yetişkin ahşap ustaları ve tasarımcılar (18+) "
                        "için geliştirilmiş bir CAD/CAM aracıdır. Uygulama hiçbir türde veri "
                        "toplamadığından çocuklardan veya herhangi bir kullanıcıdan kişisel veri "
                        "toplamaz."
                    ),
                ],
            ),
            (
                "6. Değişiklikler ve İletişim",
                [
                    (
                        "Bu Gizlilik Politikası güncellenirse yeni sürüm aynı adreste "
                        "güncellenmiş yürürlük tarihiyle yayımlanır. Gizlilik soruları ve destek "
                        "talepleri için iletişim: "
                        f'<a href="mailto:{APP_SUPPORT_EMAIL}">{APP_SUPPORT_EMAIL}</a>.'
                    ),
                ],
            ),
        ],
    },
}

RITIM_APP = {
    "key": "ritim",
    "languages": ["tr"],
    "schema": {"applicationCategory": "MultimediaApplication"},
    "package_id": "com.ritimkasik.app",
    "icon": "assets/ritim-kasik/icon.jpg",
    "cover": "assets/ritim-kasik/spoons.jpg",
    "image": "assets/ritim-kasik/preview.jpg",
    "privacy_path": "ritim-kasik/privacy/",
    "audio": "assets/ritim-kasik/tik-ti-ki.mp3",
    "pages": {
        "tr": {
            "path": "ritim-kasik/",
            "ids": {"features": "ucretsiz", "contact": "iletisim"},
            "title": "Ritim Kaşık ile Android telefonunuzda kaşık çalın",
            "description": (
                "Ritim Kaşık ile telefonunuzda şimşir kaşık çalın. Örnek ritimleri "
                "yavaşlatın, hazır ezgilere eşlik edin ve çaldıklarınızı dinleyin."
            ),
            "heading": "Ritim Kaşık",
            "summary": {
                "text": (
                    "Telefonunuzda iki elle şimşir kaşık çalın. Örnek ritimleri yavaşlatıp "
                    "çalışın, bir ezgiye eşlik edin ve kaydınızı dinleyin."
                ),
                "cta": "Ritim Kaşık nasıl çalınır?",
                "privacy_link": "Gizlilik politikası",
            },
            "lead": (
                "Ekranın soluna ve sağına dokunarak iki elinizle ritim tutun. Parmağınızı "
                "kaydırdığınızda kaşık saplarının birbirine sürtünmesini duyarsınız. "
                "Sesleri gerçek şimşir kaşıklarla kaydettik."
            ),
            "platform": "<span><span lang=\"en\">Android</span> 8.0 ve üzeri</span>",
            "cover_alt": "Sol ve sağ el için birer çift şimşir kaşık",
            "terms_link": "Kullanım koşulları",
            "sample": "İki elle Tık-tı-kı",
            "free": "Ücretsiz özellikler",
            "features": [
                (
                    "Ritmi çalışın",
                    (
                        "Önce tek elle deneyin. Örnek ritmi yavaşlatıp ekrandaki vuruşları "
                        "izleyin, sonra diğer elinizi de katın."
                    ),
                ),
                (
                    "Kaşıkları akort edin",
                    (
                        "Sol ve sağ el için ayrı ayrı nota seçin. İnce ayarla her iki sesi "
                        "de çaldığınız ezgiye uydurun."
                    ),
                ),
                (
                    "Kendinizi dinleyin",
                    (
                        "Hazır bir ezgiye eşlik ederken kayda girin. Son kaydınızı tekrar "
                        "dinleyebilirsiniz. Yeni kayıt öncekinin yerini alır."
                    ),
                ),
            ],
            "usta": "Ritim Kaşık Usta",
            "upgrade": (
                "Usta’yı Google Play üzerinden tek ödemeyle açabilirsiniz. Abonelik "
                "gerekmez."
            ),
            "extras": (
                "Uygulama, mikrofonla dinlediği müziğin notasını ve temposunu tahmin eder. "
                "Telefonunuzdan bir parça seçip üzerine çalabilir ve kaydınızı 192 kbps "
                "stereo MP3 olarak saklayabilirsiniz."
            ),
            "mic": "Mikrofon sesi telefonunuzda işlenir ve kayda eklenmez.",
            "contact": "Ritim Kaşık hakkında bize yazın",
        },
        "en": {
            "path": "en/ritim-kasik/",
            "ids": {"features": "free", "contact": "contact"},
            "title": "Play Turkish wooden spoons on Android with Ritim Kaşık",
            "description": (
                "Play Turkish boxwood spoons on your phone with Ritim Kaşık. Slow down "
                "practice rhythms, play along to a tune and listen back."
            ),
            "heading": "Ritim Kaşık",
            "summary": {
                "text": (
                    "Play boxwood spoons with both hands on your phone. Slow down a "
                    "practice rhythm, play along to a tune and listen back to your "
                    "recording."
                ),
                "cta": "How to play Ritim Kaşık",
                "privacy_link": "Privacy policy (Türkçe)",
            },
            "lead": (
                "Tap the left and right sides of the screen to play a pair of spoons in "
                "each hand. Slide a finger to hear the handles rub together. We recorded "
                "the sounds with real boxwood spoons."
            ),
            "platform": "Android 8.0 or later",
            "cover_alt": "Two pairs of boxwood spoons, one for each hand",
            "terms_link": "Terms of service (Turkish)",
            "sample": "Tık-tı-kı with both hands",
            "free": "Free features",
            "features": [
                (
                    "Practise the rhythm",
                    (
                        "Start with one hand. Slow down a practice rhythm and follow the "
                        "beats on screen before bringing in your other hand."
                    ),
                ),
                (
                    "Tune the spoons",
                    (
                        "Choose a different note for each hand. Fine-tune both pitches to "
                        "match the melody."
                    ),
                ),
                (
                    "Listen back",
                    (
                        "Record yourself playing along to a backing track. You can replay "
                        "your latest take until you make another recording."
                    ),
                ),
            ],
            "usta": "Ritim Kaşık Usta",
            "upgrade": (
                "Unlock Usta with a single purchase on Google Play. No subscription is "
                "required."
            ),
            "extras": (
                "Use the microphone to identify notes and estimate the tempo of music "
                "around you. Play along to a track from your phone and save your recording "
                "as a 192 kbps stereo MP3."
            ),
            "mic": "Microphone audio is processed on your phone and left out of the recording.",
            "contact": "Get in touch about Ritim Kaşık",
        },
        "fr": {
            "path": "fr/ritim-kasik/",
            "ids": {"features": "gratuit", "contact": "contact"},
            "title": "Jouez des cuillères turques sur Android avec Ritim Kaşık",
            "description": (
                "Jouez des cuillères en buis sur votre téléphone avec Ritim Kaşık. "
                "Ralentissez les rythmes, accompagnez une mélodie et réécoutez votre jeu."
            ),
            "heading": "Ritim Kaşık",
            "summary": {
                "text": (
                    "Jouez des cuillères en buis à deux mains sur votre téléphone. "
                    "Ralentissez un rythme, accompagnez une mélodie et réécoutez votre "
                    "enregistrement."
                ),
                "cta": "Comment jouer avec Ritim Kaşık",
                "privacy_link": "Politique de confidentialité (turc)",
            },
            "lead": (
                "Touchez les côtés gauche et droit de l’écran pour jouer avec une paire de "
                "cuillères dans chaque main. Faites glisser le doigt pour entendre les "
                "manches frotter l’un contre l’autre. Nous avons enregistré les sons avec "
                "de véritables cuillères en buis."
            ),
            "platform": "Android 8.0 ou version ultérieure",
            "cover_alt": "Deux paires de cuillères en buis, une pour chaque main",
            "terms_link": "Conditions d’utilisation (turc)",
            "sample": "Tık-tı-kı à deux mains",
            "free": "Fonctions gratuites",
            "features": [
                (
                    "Travailler le rythme",
                    (
                        "Commencez d’une main. Ralentissez le rythme et suivez les frappes "
                        "à l’écran avant de faire intervenir l’autre main."
                    ),
                ),
                (
                    "Accorder les cuillères",
                    (
                        "Choisissez une note pour chaque main. Ajustez ensuite la hauteur "
                        "des deux sons pour les accorder à la mélodie."
                    ),
                ),
                (
                    "Réécouter votre jeu",
                    (
                        "Enregistrez-vous en accompagnant l’une des mélodies proposées. "
                        "Vous pouvez réécouter la dernière prise jusqu’à ce que la suivante "
                        "la remplace."
                    ),
                ),
            ],
            "usta": "Ritim Kaşık Usta",
            "upgrade": "Un achat unique sur Google Play débloque Usta, sans abonnement.",
            "extras": (
                "Utilisez le micro pour repérer les notes et estimer le tempo de la musique "
                "que vous entendez. Accompagnez un morceau de votre téléphone et "
                "enregistrez le résultat en MP3 stéréo à 192 kbps."
            ),
            "mic": (
                "Le son du micro est traité sur votre téléphone et ne figure pas dans "
                "l’enregistrement."
            ),
            "contact": "Écrivez-nous à propos de Ritim Kaşık",
        },
    },
}

# Turkish text from the Ritim Kaşık Google Play release package.
RITIM_PRIVACY = {
    "path": RITIM_APP["privacy_path"],
    "heading": "Gizlilik Politikası",
    "title": "Ritim Kaşık Gizlilik Politikası",
    "description": (
        "Ritim Kaşık gizlilik politikası. Mikrofon izni, cihazdaki kayıtlar, "
        "Google Play üzerinden Usta satın alımı ve müzik hizmetleri."
    ),
    "updated": "Aralık 2026",
    "sections": [
        (
            "1. Cihazda kullanılan bilgiler",
            [
                (
                    'Ritim Kaşık’ta kaşık çalmak, ritim çalışmak ve hazır ezgilere eşlik etmek için '
                    'internet bağlantısı gerekmez. Akort ve sahne tercihlerinizi cihazınızda '
                    'saklarız.'
                ),
                (
                    'Usta ile mikrofon analizini başlattığınızda mikrofon izni isteriz. Ses, nota '
                    've tempo tahmini için cihazınızda işlenir. Mikrofon sesini kayda eklemeyiz '
                    'veya geliştiriciye göndermeyiz. İzni Android ayarlarından kaldırabilirsiniz.'
                ),
                (
                    'Telefondan seçtiğiniz parçayı cihazınızda çözümleriz. Sahne kaydı, kaşık '
                    'seslerini ve varsa çalan altyapıyı içerir. Son kayıt uygulamanın geçici '
                    'depolama alanında tutulur. Yeni kayıt öncekinin yerini alır.'
                ),
                (
                    'MP3 dışa aktarımında dosya uygulamaya ve desteklenen cihazlarda Müzik '
                    'klasörüne kaydedilir. Uygulama içindeki kopyayı stüdyodan, ortak klasördekini '
                    'dosya yöneticinizden silebilirsiniz. Paylaşmayı seçerseniz dosya seçtiğiniz '
                    'uygulamaya aktarılır.'
                ),
            ],
        ),
        (
            "2. Google Play ve Usta satın alımı",
            [
                (
                    'Google Play, Usta için tek seferlik ödemeyi işler. Uygulama kart bilgilerinizi '
                    'almaz. Fiyatı göstermek, tamamlanan işlemi onaylamak ve satın alımı geri '
                    'yüklemek için Google Play ile iletişim kurar. Ürün, işlem kimliği ve satın '
                    'alma durumu bu kontrollerde kullanılır. Uygulama, çevrimdışı kullanım için '
                    'cihazınızda Usta erişiminin onaylandığını belirten bir işaret tutar. Uygulama '
                    'verilerini temizlemek bu işareti kaldırır. Aynı Google Play hesabıyla erişimi '
                    'geri yükleyebilirsiniz. Google hizmetleri hakkında bilgi için <a '
                    'href="https://policies.google.com/privacy?hl=tr">Google Gizlilik '
                    'Politikası</a> sayfasını inceleyin.'
                ),
            ],
        ),
        (
            "3. Müzik hizmetleri",
            [
                (
                    'YouTube veya Spotify’ı açtığınızda, arama ve bağlantı bilgileriniz ilgili '
                    'hizmete iletilebilir. Mini oynatıcılar internet bağlantısını ve tarayıcı '
                    'depolama alanını kullanabilir. Spotify’ın cihazınızda paylaştığı parça '
                    'bilgileri uygulamada gösterilebilir. Bu hizmetlerin veri uygulamaları için <a '
                    'href="https://policies.google.com/privacy?hl=tr">Google</a> ve <a '
                    'href="https://www.spotify.com/tr/legal/privacy-policy/">Spotify</a> gizlilik '
                    'politikalarına bakabilirsiniz.'
                ),
            ],
        ),
        (
            "4. İletişim",
            [
                (
                    'Gizlilik politikamızla ilgili sorularınız için Google Play mağaza sayfasındaki '
                    'geliştirici iletişim adresinden bize ulaşabilirsiniz.'
                ),
            ],
        ),
    ],
}

RITIM_TERMS = {
    "path": "ritim-kasik/terms/",
    "heading": "Kullanım Koşulları",
    "title": "Ritim Kaşık Kullanım Koşulları",
    "description": (
        "Ritim Kaşık Android uygulamasının kullanım koşulları. Ücretsiz özellikler, "
        "Usta satın alımı, geri ödeme, kayıtlar ve müzik kullanım hakları."
    ),
    "updated": "18 Aralık 2026",
    "sections": [
        (
            "1. Uygulamanın kapsamı",
            [
                (
                    "Bu koşullar, YUXA Consultancy’nin sunduğu Ritim Kaşık Android "
                    "uygulamasını kullanırken geçerlidir. Kaşık çalabilir, akordu elle "
                    "yapabilir, ritim çalışabilir ve hazır ezgilere eşlik edebilirsiniz. "
                    "Bu özellikler, sahne kaydı ve son kaydınızı dinleme ücretsizdir."
                ),
            ],
        ),
        (
            "2. Usta satın alımı ve erişim",
            [
                (
                    "Usta, mikrofonla nota ve tempo analizi yapmanızı, telefonunuzdan "
                    "parça eklemenizi ve kaydınızı MP3 olarak dışa aktarmanızı sağlar. "
                    "Google Play, onay ekranında gördüğünüz tutarı bir kez tahsil eder. "
                    "Abonelik veya otomatik yenileme yoktur."
                ),
                (
                    "Google Play satın alımın tamamlandığını doğruladığında Usta açılır. "
                    "Ödeme beklemedeyken bu özellikler açılmaz. Uygulamayı yeniden "
                    "kurduğunuzda satın alımı yaptığınız Google Play hesabını kullanın. "
                    "Erişim otomatik olarak açılmazsa internete bağlanıp Usta ekranında "
                    "“Satın alımı geri yükle” seçeneğine dokunun."
                ),
            ],
        ),
        (
            "3. Geri ödeme ve tüketici hakları",
            [
                (
                    'Geri ödeme talebinizi bize iletebilir veya '
                    '<a href="https://support.google.com/googleplay/answer/2479637?hl=tr">'
                    'Google Play’in geri ödeme sayfasındaki</a> adımları izleyebilirsiniz. '
                    "Google Play satın alıma bağlı erişimi kaldırırsa uygulama bunu "
                    "doğruladığında Usta özellikleri kapanır. Ücretsiz özellikleri "
                    "kullanmaya ve daha önce dışa aktardığınız MP3 dosyalarını paylaşmaya "
                    "devam edebilirsiniz."
                ),
                (
                    "Bu koşullar, tüketici olarak kanundan doğan haklarınızı ve yetkili "
                    "mercilere başvurma hakkınızı sınırlamaz."
                ),
            ],
        ),
        (
            "4. Kayıtlarınızı saklama",
            [
                (
                    "Uygulama son sahne kaydını cihazınızda geçici olarak tutar. "
                    "Her yeni kayıt öncekinin yerini alır. Bir kaydı saklamak istiyorsanız "
                    "yeni bir kayıt başlatmadan önce Usta ile MP3 olarak dışa aktarın. "
                    "Uygulamayı kaldırmadan veya verilerini silmeden önce saklamak "
                    "istediğiniz dosyaları uygulama dışında yedekleyin. Satın alımı "
                    "geri yüklemek silinen kayıtları geri getirmez."
                ),
            ],
        ),
        (
            "5. Uygulama ve müzik üzerindeki haklar",
            [
                (
                    "Uygulamayı cihazınızda müzik yapmak ve kayıt almak için "
                    "kullanabilirsiniz. Bu kullanım izni, uygulamanın kendisini veya "
                    "içindeki ses örneklerini ayrı dosyalar olarak yeniden dağıtma "
                    "hakkı vermez. Kanunun izin verdiği kullanımlar saklıdır."
                ),
                (
                    "Kendi icranız üzerindeki haklarınız sizde kalır. Bir parçayı "
                    "uygulamaya eklemek veya bir ezgiye eşlik etmek, o müziği "
                    "yayımlama hakkını kendiliğinden vermez. Kaydınızı paylaşmadan "
                    "önce kullandığınız müzik için gerekli izinlere sahip olduğunuzdan "
                    "emin olun."
                ),
            ],
        ),
        (
            "6. Mikrofon ve diğer müzik hizmetleri",
            [
                (
                    "Mikrofonla analiz için izniniz gerekir. Uygulama nota ve tempoyu "
                    "tahmin eder. Ortam gürültüsü ve cihazınızın mikrofonu sonucu "
                    "etkileyebilir. Mikrofon sesi sahne kaydına eklenmez."
                ),
                (
                    "YouTube veya Spotify’ı açtığınızda ilgili hizmetin kullanım "
                    "koşulları geçerlidir. Usta satın alımı bu hizmetlere abonelik "
                    "veya bu hizmetlerdeki müziği kaydetme izni sağlamaz."
                ),
            ],
        ),
        (
            "7. İletişim",
            [
                (
                    "Bu koşullar, satın alım veya kayıtlarınızla ilgili sorularınız için "
                    f'<a href="mailto:{EMAIL}">{EMAIL}</a> adresinden bize yazabilirsiniz. '
                    "Ödeme desteği isterken kart bilgilerinizi veya şifrenizi göndermeyin."
                ),
            ],
        ),
    ],
}

# In the order of the home page's chapters and of the menu.
WORK_PAGES = {"maths": MATHS, "computing": COMPUTING, "art": ART}
APP_PAGES = {"ritim": RITIM_APP, "kasik": KASIK_APP}
