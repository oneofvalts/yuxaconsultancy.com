"""Words and settings for yuxaconsultancy.com; build.py turns them into HTML.

PAGES holds, in each language, the home page and shared site chrome; TEAM
lists the people of YUXA; WORK_PAGES holds one page per practice area;
APP_PAGES holds dedicated product pages (such as Konya Spoon Studio);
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
        "title": "YUXA’da matematik, yazılım ve ahşap oyma",
        "description": (
            "Abdullah Uyu ile matematik dersleri, Lean 4 ve yapay zekâ projeleri. Durmuş "
            "Uyu’dan ahşap oyma eserler ve atölyeler. Kaşık tasarımı ve ritim için Android "
            "uygulamaları."
        ),
        "skip": "İçeriğe geç",
        "home": "Ana sayfa",
        "back": "Ana sayfaya dön",
        "theme_toggle": "Koyu veya açık temaya geç",
        "viewer": {"close": "Kapat", "prev": "Önceki fotoğraf", "next": "Sonraki fotoğraf"},
        "ids": {"contact": "iletisim", "youtube": "youtube"},
        "nav_label": "Ana menü",
        "nav": [
            ("maths", "Matematik"),
            ("art", "Sanat"),
            ("kasik", "Konya Kaşığı"),
            ("ritim", "Ritim Kaşık"),
            ("contact", "İletişim"),
        ],
        "hero": {
            "title": "Matematik, yazılım ve ahşap oyma",
            "cta_primary": "İletişim",
            "cta_youtube": "YouTube",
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
        "apps_title": "Android uygulamaları",
    },
    "en": {
        "path": "en/",
        "locale": "en_GB",
        "title": "Mathematics, software and woodcarving at YUXA",
        "description": (
            "Maths tuition, Lean 4 and AI projects with Abdullah Uyu. Woodcarving "
            "commissions and workshops with Durmuş Uyu. Android apps for spoon design and "
            "percussion."
        ),
        "skip": "Skip to content",
        "home": "Home",
        "back": "Back to the home page",
        "theme_toggle": "Switch between dark and light theme",
        "viewer": {"close": "Close", "prev": "Previous photo", "next": "Next photo"},
        "ids": {"contact": "contact", "youtube": "youtube"},
        "nav_label": "Main menu",
        "nav": [
            ("maths", "Maths"),
            ("art", "Art"),
            ("kasik", "Konya Spoon Studio"),
            ("ritim", "Ritim Kaşık"),
            ("contact", "Contact"),
        ],
        "hero": {
            "title": "Mathematics, software and woodcarving",
            "cta_primary": "Get in touch",
            "cta_youtube": "YouTube",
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
        "apps_title": "Android apps",
    },
    "fr": {
        "path": "fr/",
        "locale": "fr_FR",
        "title": "Mathématiques, logiciels et sculpture sur bois chez YUXA",
        "description": (
            "Cours de maths, formalisation en Lean 4 et projets en IA avec Abdullah Uyu. "
            "Sculpture sur bois et ateliers avec Durmuş Uyu. Applications Android pour le "
            "dessin et le rythme."
        ),
        "skip": "Aller au contenu",
        "home": "Accueil",
        "back": "Retour à l’accueil",
        "theme_toggle": "Basculer entre le thème sombre et le thème clair",
        "viewer": {"close": "Fermer", "prev": "Photo précédente", "next": "Photo suivante"},
        "ids": {"contact": "contact", "youtube": "youtube"},
        "nav_label": "Menu principal",
        "nav": [
            ("maths", "Maths"),
            ("art", "Art"),
            ("kasik", "Konya Spoon Studio"),
            ("ritim", "Ritim Kaşık"),
            ("contact", "Contact"),
        ],
        "hero": {
            "title": "Mathématiques, logiciels et sculpture sur bois",
            "cta_primary": "Nous contacter",
            "cta_youtube": "YouTube",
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
        "apps_title": "Applications Android",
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

# The people of YUXA, in the order the home page panels show them.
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
            "tr": "Matematik ve bilgisayar eğitimi, Lean 4 biçimselleştirme, yapay zekâ ve teknik çözümler",
            "en": "Mathematics and computing education, Lean 4 formalization, AI and technical solutions",
            "fr": "Enseignement en mathématiques et informatique, formalisation Lean 4, IA et solutions techniques",
        },
    },
    {
        "name": "Durmuş Uyu",
        "page": "art",
        "facts": {
            "knowsAbout": ["Woodcarving", "Woodworking", "Handcrafted Art"],
        },
        "role": {
            "tr": "Sanat, ahşap oyma ve atölyeler",
            "en": "Art, woodcarving and workshops",
            "fr": "Art, sculpture sur bois et ateliers",
        },
    },
]

# Abdullah's practice page: mathematics, Lean 4 and consulting.
MATHS = {
    "person": "Abdullah Uyu",
    "cover": "assets/desargues.svg",
    "ornament": "cardioid",
    "image": "assets/og.png",
    "booking": True,
    "show_youtube": True,
    "pages": {
        "tr": {
            "path": "matematik/",
            "title": "Matematik dersleri, Lean 4 ve yapay zekâ danışmanlığı",
            "description": (
                "Abdullah Uyu’dan Türkçe, İngilizce ve Fransızca matematik ve programlama "
                "dersleri. Lean 4 ile ispat, matematiksel modelleme ve yapay zekâ "
                "danışmanlığı."
            ),
            "ids": {"offers": "hizmetler", "contact": "iletisim"},
            "panel": {
                "title": "Matematik",
                "text": (
                    "Türkçe, İngilizce ve Fransızca matematik ve programlama dersleri. Lean "
                    "4 ile ispat ve yapay zekâ projeleri için danışmanlık."
                ),
                "alt": (
                    "Desargues teoremi: bir noktaya göre perspektif iki üçgenin karşılıklı "
                    "kenarları, aynı doğru üzerindeki üç noktada kesişir."
                ),
                "link": "Dersler ve danışmanlık",
            },
            "heading": "Matematik ve bilgisayar bilimleri",
            "lead": (
                "Türkçe, İngilizce ve Fransızca özel ders veriyorum. Araştırma grupları ve "
                "şirketlerle Lean 4, matematiksel modelleme ve yapay zekâ projelerinde "
                "çalışıyorum."
            ),
            "mail_subject": "Danışmanlık ve eğitim talebi",
            "offers_title": "Hizmet alanları",
            "offers": [
                {
                    "id": "egitim",
                    "title": "Matematik ve bilgisayar eğitimi",
                    "body": (
                        "Üniversite düzeyinde matematik ve programlama; IB Diploma ile "
                        "Fransız lise müfredatı ve GSÜ Fransızca hazırlık desteği."
                    ),
                    "features": [
                        (
                            "Üniversite matematiği",
                            (
                                "Analiz, lineer cebir, olasılık, ayrık matematik ve "
                                "diferansiyel denklemler; GSÜ dersleri Fransızca "
                                "terminolojisiyle (<i lang=\"fr\">Analyse, Algèbre linéaire, "
                                "Probabilités</i>)."
                            ),
                        ),
                        (
                            "Programlama ve algoritmalar",
                            (
                                "Python, C ve C++ ile programlama temelleri, veri yapıları "
                                "ve algoritma tasarımı."
                            ),
                        ),
                        (
                            "IB ve Fransız müfredatı",
                            (
                                "IB Diploma (AA / AI), Fransız lise müfredatı ve GSÜ "
                                "hazırlık sınavlarına yönelik sistemli çalışma."
                            ),
                        ),
                        (
                            "Kişiye özel ders düzeni",
                            (
                                "Türkçe, İngilizce veya Fransızca; birebir ya da küçük "
                                "çalışma grupları. Her dersin ardından işlenen konular ve "
                                "çözümler düzenli bir PDF notu olarak paylaşılır."
                            ),
                        ),
                    ],
                },
                {
                    "id": "lean4",
                    "title": "Biçimselleştirme ve Lean 4",
                    "body": (
                        "Matematiksel ispatların ve teknik tanımlarının makine denetimli "
                        "hâle getirilmesi; Lean 4 için hem sıfırdan eğitim hem de proje "
                        "bazlı uygulama."
                    ),
                    "features": [
                        (
                            "Lean 4 ve Mathlib eğitimi",
                            (
                                "Bağımlı tip kuramı, taktik dili, ispat mimarisi ve Mathlib "
                                "kütüphanesinin etkin kullanımı üzerine birebir veya ekip "
                                "eğitimleri."
                            ),
                        ),
                        (
                            "Teorem ve çalışma biçimselleştirme",
                            (
                                "Akademik makaleler, ders notları veya araştırma "
                                "projelerindeki tanım ve teoremlerin Lean 4 ile baştan sona "
                                "doğrulanması."
                            ),
                        ),
                        (
                            "Biçimsel yöntemler danışmanlığı",
                            (
                                "Araştırma grupları ve teknik ekipler için Lean 4 proje "
                                "kurulumu, kod incelemesi ve doğrulama stratejisi."
                            ),
                        ),
                        (
                            "Yapay zekâ destekli ispat akışları",
                            (
                                "Modern yapay zekâ modelleriyle entegre, hatasız derlenen "
                                "ve denetlenebilir biçimselleştirme süreçlerinin kurulması."
                            ),
                        ),
                    ],
                },
                {
                    "id": "cozumler",
                    "title": "Yapay zekâ ve uçtan uca çözümler",
                    "body": (
                        "Yapay zekâ çağında tek bir araca bağlı kalmadan; araştırma, "
                        "matematik, dizgi, otomasyon ve stratejik rehberliği bir araya "
                        "getiren eksiksiz çözümler."
                    ),
                    "features": [
                        (
                            "Yapay zekâ ve iş akışı otomasyonu",
                            (
                                "Tekrarlayan süreçler için özel iş akışları, yapay zekâ "
                                "ajanları ve günlük çalışma düzeninize uygun araç "
                                "entegrasyonu."
                            ),
                        ),
                        (
                            "Araştırma ve teknik rehberlik",
                            (
                                "Karmaşık akademik veya mühendislik problemlerinde "
                                "matematiksel modelleme, kaynak değerlendirmesi ve yol "
                                "haritası desteği."
                            ),
                        ),
                        (
                            "Bütünlüklü belge ve yayın üretimi",
                            (
                                "Akademik ve kurumsal çalışmaların yapılandırılması, "
                                "görselleştirilmesi ve yüksek tipografik kalitede teslim "
                                "edilmesi."
                            ),
                        ),
                        (
                            "Esnek danışmanlık seçenekleri",
                            (
                                "Hazır kalıplar yerine doğrudan hedefinize göre şekillenen "
                                "kısa görüşmeler, proje ortaklıkları ya da düzenli "
                                "mentorluk."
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
            "title": "Maths tuition, Lean 4 and AI consulting",
            "description": (
                "Abdullah Uyu teaches mathematics and programming in English, French and "
                "Turkish. He also works on Lean 4 proofs, mathematical models and AI "
                "projects."
            ),
            "ids": {"offers": "services", "contact": "contact"},
            "panel": {
                "title": "Mathematics",
                "text": (
                    "Maths and programming lessons in English, French and Turkish. "
                    "Consulting on formal proofs in Lean 4 and AI projects."
                ),
                "alt": (
                    "Desargues’s theorem: when two triangles are in perspective from a "
                    "point, their corresponding sides meet in three points on one line."
                ),
                "link": "Tuition and consulting",
            },
            "heading": "Mathematics and computer science",
            "lead": (
                "I teach in English, French and Turkish. I also work with researchers and "
                "businesses on formal proofs in Lean 4, mathematical modelling and AI."
            ),
            "mail_subject": "Consulting and tuition enquiry",
            "offers_title": "Services",
            "offers": [
                {
                    "id": "tuition",
                    "title": "Mathematics and computing tuition",
                    "body": (
                        "University mathematics and programming, IB Diploma and "
                        "French-curriculum school maths, and French preparation for "
                        "Galatasaray University."
                    ),
                    "features": [
                        (
                            "University mathematics",
                            (
                                "Calculus, linear algebra, probability, discrete "
                                "mathematics and differential equations, including "
                                "Galatasaray courses in their French terms (<i "
                                "lang=\"fr\">Analyse, Algèbre linéaire, Probabilités</i>)."
                            ),
                        ),
                        (
                            "Programming and algorithms",
                            (
                                "Python, C and C++, data structures, algorithmic thinking "
                                "and clean implementation."
                            ),
                        ),
                        (
                            "IB and French curricula",
                            (
                                "Structured support for IB Diploma (AA / AI), French lycée "
                                "curricula and preparatory exams."
                            ),
                        ),
                        (
                            "Flexible format and study notes",
                            (
                                "One-to-one or small study groups in English, French or "
                                "Turkish, with clean PDF summary notes sent after every "
                                "session."
                            ),
                        ),
                    ],
                },
                {
                    "id": "lean4",
                    "title": "Formalization and Lean 4",
                    "body": (
                        "Both hands-on education and applied formalization work: turning "
                        "mathematical theories and specifications into machine-verified "
                        "Lean 4 code."
                    ),
                    "features": [
                        (
                            "Lean 4 and Mathlib training",
                            (
                                "Individual or team teaching covering dependent type "
                                "theory, tactics, proof architecture and navigating "
                                "Mathlib."
                            ),
                        ),
                        (
                            "Theorem and paper formalization",
                            (
                                "End-to-end formalization of mathematical definitions, "
                                "lemmas and theorems in Lean 4 for research papers and "
                                "projects."
                            ),
                        ),
                        (
                            "Formal methods consulting",
                            (
                                "Project setup, proof review and formal specification "
                                "architecture for academic and engineering teams."
                            ),
                        ),
                        (
                            "AI-assisted formal workflows",
                            (
                                "Designing reliable, verifiable proof pipelines that "
                                "combine modern AI tools with Lean’s kernel guarantees."
                            ),
                        ),
                    ],
                },
                {
                    "id": "solutions",
                    "title": "AI and end-to-end solutions",
                    "body": (
                        "Complete, integrated problem-solving for the AI era: spanning AI "
                        "workflows, research guidance, mathematics, technical writing and "
                        "execution."
                    ),
                    "features": [
                        (
                            "AI workflows and automation",
                            (
                                "Custom agentic workflows, process automation and practical "
                                "guidance on adopting AI effectively in daily work."
                            ),
                        ),
                        (
                            "Research and mathematical guidance",
                            (
                                "Problem formulation, mathematical modelling, literature "
                                "structuring and rigorous review."
                            ),
                        ),
                        (
                            "Complete publication and document craft",
                            (
                                "Structuring, visualising and producing publication-grade "
                                "technical and academic work as part of a full solution."
                            ),
                        ),
                        (
                            "Tailored engagements",
                            (
                                "Flexible scopes built around your exact goals rather than "
                                "rigid off-the-shelf packages."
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
            "title": "Cours de maths, Lean 4 et conseil en IA",
            "description": (
                "Abdullah Uyu donne des cours de maths et de programmation en français, en "
                "turc et en anglais. Il travaille sur des preuves en Lean 4, la "
                "modélisation et l’IA."
            ),
            "ids": {"offers": "services", "contact": "contact"},
            "panel": {
                "title": "Mathématiques",
                "text": (
                    "Cours de maths et de programmation en français, en turc et en anglais. "
                    "Conseil en formalisation avec Lean 4 et en intelligence artificielle."
                ),
                "alt": (
                    "Théorème de Desargues : si deux triangles sont en perspective par "
                    "rapport à un point, leurs côtés homologues se coupent en trois points "
                    "alignés."
                ),
                "link": "Cours et conseil",
            },
            "heading": "Mathématiques et informatique",
            "lead": (
                "Je donne des cours en français, en turc et en anglais. Je travaille aussi "
                "avec des chercheurs et des entreprises sur les preuves en Lean 4, la "
                "modélisation et l’IA."
            ),
            "mail_subject": "Demande de conseil ou de cours",
            "offers_title": "Services",
            "offers": [
                {
                    "id": "cours",
                    "title": "Mathématiques et informatique",
                    "body": (
                        "Mathématiques du collège à l’université (programme français, bac, "
                        "IB Diploma), informatique et accompagnement pour l’année "
                        "préparatoire de l’Université Galatasaray."
                    ),
                    "features": [
                        (
                            "Mathématiques universitaires",
                            (
                                "Analyse, algèbre linéaire, probabilités, mathématiques "
                                "discrètes et équations différentielles."
                            ),
                        ),
                        (
                            "Programmation et algorithmique",
                            (
                                "Python, C et C++, structures de données et conception "
                                "d’algorithmes."
                            ),
                        ),
                        (
                            "Programme français et IB",
                            (
                                "Suivi méthodique pour les lycées francophones, le "
                                "baccalauréat et le programme IB (maths AA et AI)."
                            ),
                        ),
                        (
                            "Format souple et fiches de synthèse",
                            (
                                "En individuel ou en petits groupes, en français, anglais "
                                "ou turc, avec une fiche PDF claire envoyée après chaque "
                                "séance."
                            ),
                        ),
                    ],
                },
                {
                    "id": "lean4",
                    "title": "Formalisation et Lean 4",
                    "body": (
                        "Formation et mise en œuvre complète : traduire définitions, "
                        "théorèmes et preuves en code vérifié par le noyau de Lean 4."
                    ),
                    "features": [
                        (
                            "Formation Lean 4 et Mathlib",
                            (
                                "Initiation et perfectionnement en théorie des types "
                                "dépendants, tactiques, architecture de preuves et usage de "
                                "Mathlib."
                            ),
                        ),
                        (
                            "Formalisation de théorèmes",
                            (
                                "Vérification formelle de résultats mathématiques, mémoires "
                                "et articles de recherche dans l’écosystème Lean 4."
                            ),
                        ),
                        (
                            "Conseil en méthodes formelles",
                            (
                                "Structuration de dépôts Lean, relecture de preuves et "
                                "stratégies de vérification pour chercheurs et ingénieurs."
                            ),
                        ),
                        (
                            "Flux de preuve assistés par l’IA",
                            (
                                "Conception de méthodes fiables combinant outils d’IA "
                                "modernes et garanties formelles de Lean."
                            ),
                        ),
                    ],
                },
                {
                    "id": "solutions",
                    "title": "IA et solutions de bout en bout",
                    "body": (
                        "À l’ère de l’IA, un accompagnement global qui réunit "
                        "automatisation, recherche, mathématiques, mise en forme "
                        "scientifique et conseil."
                    ),
                    "features": [
                        (
                            "IA et automatisation",
                            (
                                "Flux de travail sur mesure, agents d’IA et accompagnement "
                                "concret à l’intégration de l’IA au quotidien."
                            ),
                        ),
                        (
                            "Recherche et orientation technique",
                            (
                                "Modélisation mathématique, structuration de projets et "
                                "appui sur les choix méthodologiques et techniques."
                            ),
                        ),
                        (
                            "Production scientifique et éditoriale",
                            (
                                "Conception, mise en page soignée et finalisation complète "
                                "de documents techniques et académiques."
                            ),
                        ),
                        (
                            "Formules sur mesure",
                            (
                                "Des solutions adaptées à votre contexte réel, sans offres "
                                "figées ni frais cachés."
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

# Art section (renamed from Ahşap / Woodwork to Sanat / Art for future artistic mediums).
ART = {
    "person": "Durmuş Uyu",
    "categories": woodwork_photos.CATEGORIES,
    "products": woodwork_photos.PRODUCTS,
    "album": woodwork_photos.ALBUM,
    "album_labels": woodwork_photos.ALBUM_LABELS,
    "photo_dir": "assets/woodwork/",
    "photo_alt": {
        "tr": "El oyması ahşap eser: {}",
        "en": "Hand-carved wooden piece: {}",
        "fr": "Pièce en bois sculptée à la main : {}",
    },
    "cover": "assets/woodwork/three-kuksas-1000.jpg",
    "ornament": "rings",
    "image": "assets/og-art.jpg",
    "booking": False,
    "show_kasik_callout": True,
    "pages": {
        "tr": {
            "path": "sanat/",
            "title": "Ahşap oyma eserler ve atölyeler",
            "description": (
                "Durmuş Uyu’nun el oyması ahşap kaşık, kuksa, kâse ve kutuları. Özel "
                "siparişler ve el aletleriyle oyma atölyeleri."
            ),
            "ids": {
                "gallery": "eserler",
                "album": "album",
                "offers": "siparis-ve-atolyeler",
                "contact": "iletisim",
            },
            "panel": {
                "title": "Ahşap oyma",
                "text": (
                    "Sipariş üzerine elde oyulan kaşıklar, ölçekler, kuksalar, kâseler ve "
                    "kutular. Yeni başlayanlar ve gruplar için ahşap oyma atölyeleri."
                ),
                "alt": "Durmuş Uyu’nun elde oyduğu üç ahşap kuksa",
                "link": "Eserler ve atölyeler",
            },
            "heading": "Ahşap oyma",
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
                        "Her parça seçilmiş doğal ağaçtan, elde şekillendirilerek tek tek "
                        "üretilir."
                    ),
                    "features": [
                        (
                            "Kaşıklar ve ölçekler",
                            (
                                "Şimşir, meşe, akçaağaç ve gürgen gibi ağaçlardan "
                                "geleneksel ve çağdaş formlar."
                            ),
                        ),
                        (
                            "Kuksalar ve kaseler",
                            (
                                "İskandinav geleneğinde oyulmuş bardaklar, fincanlar ve "
                                "kullanım kaseleri."
                            ),
                        ),
                        (
                            "Kapaklı ve boyalı kutular",
                            (
                                "Özel saklama kutuları, ince detay işçiliği ve özgün yüzey "
                                "uygulamaları."
                            ),
                        ),
                        (
                            "Tepsiler ve tekil çalışmalar",
                            (
                                "Kişiye veya mekâna özel tasarlanan, tek örnek sanat "
                                "parçaları."
                            ),
                        ),
                    ],
                },
                {
                    "id": "atolyeler",
                    "title": "Atölyeler",
                    "body": "El aletleriyle güvenli, adım adım ahşap oyma ve üretim deneyimi.",
                    "features": [
                        (
                            "Kaşık oyma başlangıç",
                            (
                                "Hiç deneyimi olmayanlar için ilk kaşığını baştan sona oyma "
                                "atölyesi."
                            ),
                        ),
                        (
                            "Temel ahşap işçiliği",
                            (
                                "El aletlerinin kullanımı, ağaç lifini okuma ve temel "
                                "şekillendirme teknikleri."
                            ),
                        ),
                        (
                            "Grup ve kurum atölyeleri",
                            (
                                "Okullar, ekipler, topluluklar ve özel etkinlikler için "
                                "kurgulanmış buluşmalar."
                            ),
                        ),
                        (
                            "Eksiksiz hazırlık",
                            (
                                "Kullanılacak tüm ahşap malzeme ve el aletleri atölye "
                                "boyunca sağlanır."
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
            "title": "Woodcarving commissions and workshops",
            "description": (
                "Hand-carved wooden spoons, kuksas, bowls and boxes by Durmuş Uyu, made to "
                "order, alongside carving workshops for beginners and groups."
            ),
            "ids": {
                "gallery": "works",
                "album": "album",
                "offers": "commissions-and-workshops",
                "contact": "contact",
            },
            "panel": {
                "title": "Woodcarving",
                "text": (
                    "Hand-carved spoons, scoops, kuksas, bowls and boxes made to order. "
                    "Woodcarving workshops for beginners and groups."
                ),
                "alt": "Three wooden kuksas hand-carved by Durmuş Uyu",
                "link": "View the collection and workshops",
            },
            "heading": "Woodcarving",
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
                        "Each piece is carved individually by hand from selected solid "
                        "timber."
                    ),
                    "features": [
                        (
                            "Spoons and scoops",
                            (
                                "Traditional Anatolian and original forms carved in "
                                "boxwood, oak, maple and hornbeam."
                            ),
                        ),
                        (
                            "Kuksas and bowls",
                            (
                                "Nordic-style carved drinking cups, vessels and tactile "
                                "everyday bowls."
                            ),
                        ),
                        (
                            "Lidded and painted boxes",
                            (
                                "Carefully fitted boxes with carved details and painted "
                                "finishes."
                            ),
                        ),
                        (
                            "Trays and one-off pieces",
                            (
                                "Unique sculptural and functional works designed around a "
                                "brief."
                            ),
                        ),
                    ],
                },
                {
                    "id": "workshops",
                    "title": "Workshops",
                    "body": (
                        "A calm, step-by-step introduction to carving and hand-tool "
                        "woodworking."
                    ),
                    "features": [
                        (
                            "Beginner spoon carving",
                            (
                                "Go from a blank of wood to your own finished spoon in a "
                                "guided session."
                            ),
                        ),
                        (
                            "Hand-tool fundamentals",
                            (
                                "Reading grain, safe knife and gouge technique, and shaping "
                                "essentials."
                            ),
                        ),
                        (
                            "Group and institutional sessions",
                            (
                                "Tailored workshops for schools, teams, associations and "
                                "events."
                            ),
                        ),
                        (
                            "Everything provided",
                            "Timber and hand tools are supplied for every participant.",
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
            "title": "Sculpture sur bois et ateliers",
            "description": (
                "Cuillères, kuksas, bols et boîtes sculptés à la main par Durmuş Uyu, sur "
                "commande, et ateliers de sculpture pour débutants et groupes."
            ),
            "ids": {
                "gallery": "oeuvres",
                "album": "album",
                "offers": "commandes-et-ateliers",
                "contact": "contact",
            },
            "panel": {
                "title": "Sculpture sur bois",
                "text": (
                    "Cuillères, doseurs, kuksas, bols et boîtes sculptés à la main sur "
                    "commande. Ateliers de sculpture pour les débutants et les groupes."
                ),
                "alt": "Trois kuksas en bois sculptées par Durmuş Uyu",
                "link": "Collection et ateliers",
            },
            "heading": "Sculpture sur bois",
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
                    "title": "Sur commande",
                    "body": (
                        "Chaque objet est façonné à la main à partir d’essences de bois "
                        "soigneusement choisies."
                    ),
                    "features": [
                        (
                            "Cuillères et doseurs",
                            (
                                "Formes traditionnelles et originales sculptées dans le "
                                "buis, le chêne, l’érable ou le charme."
                            ),
                        ),
                        (
                            "Kuksas et bols",
                            (
                                "Tasses sculptées d’inspiration nordique et bols du "
                                "quotidien."
                            ),
                        ),
                        (
                            "Boîtes à couvercle et boîtes peintes",
                            (
                                "Coffrets ajustés avec décors sculptés et finitions "
                                "peintes."
                            ),
                        ),
                        (
                            "Plateaux et pièces uniques",
                            "Créations singulières réalisées selon vos envies.",
                        ),
                    ],
                },
                {
                    "id": "ateliers",
                    "title": "Ateliers",
                    "body": (
                        "Une initiation progressive et concrète à la sculpture et au "
                        "travail du bois aux outils à main."
                    ),
                    "features": [
                        (
                            "Sculpture de cuillère",
                            (
                                "Un atelier guidé pour réaliser sa première cuillère, même "
                                "sans expérience."
                            ),
                        ),
                        (
                            "Bases des outils à main",
                            (
                                "Lecture du fil du bois, gestes sûrs et techniques "
                                "fondamentales."
                            ),
                        ),
                        (
                            "Ateliers de groupe",
                            (
                                "Séances conçues pour écoles, entreprises, associations et "
                                "événements."
                            ),
                        ),
                        (
                            "Matériel fourni",
                            (
                                "Le bois et l’ensemble des outils à main sont mis à "
                                "disposition."
                            ),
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
                "Geleneksel Konya ahşap kaşıkları için %100 çevrimdışı, parametrik 3B "
                "CAD/CAM Android tasarım uygulaması. A4 1:1 PDF teknik resim, ikili STL ve "
                "R12 DXF çıktıları."
            ),
            "ids": {
                "features": "ozellikler",
                "exports": "ciktilar",
                "privacy": "gizlilik",
                "contact": "iletisim",
            },
            "home_promo": {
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
            "cta_privacy": "Gizlilik Politikası",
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
                    "title": "Parametrik kaşık geometrisi",
                    "body": (
                        "Etkileşimli 3B model, 2B çizimler, üretim kuralları ve tüm dışa "
                        "aktarımlar tek bir matematiksel kaynaktan anlık üretilir."
                    ),
                    "features": [
                        (
                            "İki Yumurta tekne modeli",
                            (
                                "Kaşık çanağını düz ağız plakasına (d₁-e) sahip iki "
                                "benzer Hügelschäffer yumurtası arasında oluşturur; boyun "
                                "tepesi l₂’den otomatik geçen B kipi ve elle aralık "
                                "belirlenen A kipi sunar."
                            ),
                        ),
                        (
                            "Geleneksel taslak teknesi (f₂)",
                            (
                                "Sabit kenar genişliği, süpereliptik dış gövde, belirgin "
                                "d₁-f₁ omurga hattı ve canlı 3B en ince cidar denetimiyle "
                                "klasik model."
                            ),
                        ),
                        (
                            "Simetrik ve serbest asimetrik plan",
                            (
                                "Üst ve alt yarıları bağımsız biçimlendirin; sap ucu g₂ "
                                "veya çanak ucu r’yi yumuşak bir sırt eğrisi boyunca "
                                "eksenden kaydırın."
                            ),
                        ),
                        (
                            "Teğet üçgeni eğrileri ve fiziksel analiz",
                            (
                                "İçbükey/dışbükey dolgunluk kontrolü, bant testere taslağı "
                                "için küt görünüm ve anlık ahşap hacmi (cm³), kapasite (ml) "
                                "ile ağırlık merkezi hesabı."
                            ),
                        ),
                    ],
                },
                {
                    "title": "Etkileşimli 3B ve 2B atölye",
                    "body": (
                        "Doğrudan dokunmatik ekranlar için kurgulanmış akıcı 3B sahne ve "
                        "hassas 2B teknik taslak düzenleyici."
                    ),
                    "features": [
                        (
                            "OpenGL ES 3.0 3B görünüm",
                            (
                                "Prosedürel şimşir ahşap dokusu, ağız bakış hattı dâhil 7 "
                                "kamera açısı, merkez kesit düzlemi, tel kafes, tezgâh "
                                "ızgarası ve a-e ekseni dönüşü."
                            ),
                        ),
                        (
                            "Doğrudan 3B tutamaç düzenleme",
                            (
                                "Yan veya üst taslak tutamaçlarını doğrudan 3B kaşık yüzeyi "
                                "üzerinde sürükleyerek anlık biçimlendirme."
                            ),
                        ),
                        (
                            "2B yan ve üst CAD taslakları",
                            (
                                "%50 ile %4000 arasında yakınlaştırma, 10 mm ızgara, taralı boyun yüzey "
                                "üçgenleri, canlı üretim kuralı uyarıları ve hassas sayısal "
                                "giriş."
                            ),
                        ),
                        (
                            "Telefon ve tablet uyumu",
                            (
                                "Telefonlarda sürüklenebilir 3B + 2B bölünmüş atölye, "
                                "tabletlerde çok panelli çalışma alanı, 50 adımlı Geri "
                                "Al/Yinele, hazır Konya şablonları, Türkçe/İngilizce dil ve "
                                "koyu/gün ışığı temaları."
                            ),
                        ),
                    ],
                },
            ],
            "exports_title": "Dosya biçimleri",
            "exports_lead": (
                "Cihaza kaydetme veya doğrudan paylaşım desteğiyle el oymasından CNC "
                "tezgâhına kadar her aşama için standart dosya biçimleri."
            ),
            "exports": [
                (
                    "PDF",
                    "A4 Yatay 1:1 Teknik Resim",
                    (
                        "Yan ve üst görünüş, 25 mm baskı ölçeği doğrulama çubuğu, ağırlık "
                        "merkezi, 6 enine kesit (A-A’dan F-F’ye) ve tam ölçü tablosu içeren "
                        "2 sayfalık vektör çizim."
                    ),
                ),
                (
                    "STL",
                    "İkili (Binary) 3B Ağ",
                    (
                        "CNC freze ve 3B yazıcılar için milimetre biriminde, Z = 0 tezgâh "
                        "düzlemine oturan su geçirmez yüksek çözünürlüklü üçgen ağ."
                    ),
                ),
                (
                    "DXF",
                    "R12 ASCII 2B Şablon",
                    (
                        "Bant testere taslağı, pantograf ve 2B CAM yazılımları için "
                        "katmanlı plan ve yan kontürler."
                    ),
                ),
                (
                    "PNG",
                    "Yüksek Çözünürlüklü Pafta",
                    (
                        "1920x1200 mevcut 3B stüdyo görüntüsü ve 6 görünüşlü ortografik "
                        "referans paftası."
                    ),
                ),
                (
                    "JSON",
                    "Parametrik Tasarım Dosyası",
                    (
                        "Tüm ölçü ve tercihlerinizi saklayan, kolayca yedeklenip "
                        "paylaşılabilen hafif tasarım dosyası."
                    ),
                ),
            ],
            "privacy_title": "Gizlilik",
            "privacy_body": (
                "Uygulama çevrimdışı çalışır ve internet izni istemez. Hesap açmanız "
                "gerekmez. Reklam ve izleme yazılımı içermez. Tasarımlarınız cihazınızda "
                "kalır."
            ),
            "privacy_cta": "Tam gizlilik politikasını oku",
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
                "A 100% offline parametric 3D CAD/CAM Android application for crafting "
                "traditional Anatolian Konya wooden spoons, with A4 1:1 PDF blueprints, "
                "binary STL and R12 DXF exports."
            ),
            "ids": {
                "features": "features",
                "exports": "exports",
                "privacy": "privacy",
                "contact": "contact",
            },
            "home_promo": {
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
            "cta_privacy": "Privacy Policy",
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
                    "title": "Parametric spoon geometry",
                    "body": (
                        "Every 3D mesh, 2D CAD drawing, craft rule check and export is "
                        "computed live from a single mathematical source of truth."
                    ),
                    "features": [
                        (
                            "Two-Egg bowl model",
                            (
                                "Constructs the bowl between two similar Hügelschäffer eggs "
                                "with a flat rim plane (d₁-e): switch between automatic "
                                "Mode B seating flush through neck peak l₂ and manual Mode "
                                "A spacing."
                            ),
                        ),
                        (
                            "Classic sketch-woven bowl (f₂)",
                            (
                                "Constant-width rim band, superelliptic outer belly, crisp "
                                "d₁-f₁ keel crease and live 3D minimum wall-thickness "
                                "inspection."
                            ),
                        ),
                        (
                            "Symmetric and free asymmetric plan",
                            (
                                "Shape upper and lower halves independently and curve "
                                "handle tip g₂ or bowl tip r off-axis along a smooth spine."
                            ),
                        ),
                        (
                            "Tangent-triangle curves and physical metrics",
                            (
                                "Concave/convex fullness shaping, blunt band-saw blank "
                                "mode, and live wood volume (cm³), bowl capacity (mL) and "
                                "centre of gravity."
                            ),
                        ),
                    ],
                },
                {
                    "title": "Interactive 3D and 2D studio",
                    "body": (
                        "Touch-ergonomic real-time 3D rendering paired with a precision 2D "
                        "side and plan CAD editor."
                    ),
                    "features": [
                        (
                            "OpenGL ES 3.0 3D viewport",
                            (
                                "Procedural boxwood grain shading, 7 camera presets "
                                "including rim sightline, centre cross-section clip, "
                                "wireframe overlay, workbench grid and a-e axis roll."
                            ),
                        ),
                        (
                            "Direct 3D handle editing",
                            (
                                "Project side or top sketch handles directly onto the 3D "
                                "surface and sculpt along constrained rays and planes."
                            ),
                        ),
                        (
                            "2D side and top CAD sketch editor",
                            (
                                "Pinch to zoom from 50% to 4000%, 10 mm grid, hatched neck facets, "
                                "live rule-violation highlights and exact numeric entry."
                            ),
                        ),
                        (
                            "Adaptive phone and tablet workspace",
                            (
                                "Draggable split studio on phones, multi-pane workstation "
                                "on tablets, 50-step Undo/Redo, curated Konya presets, "
                                "local library, English/Turkish UI and dark/daylight "
                                "themes."
                            ),
                        ),
                    ],
                },
            ],
            "exports_title": "Export formats",
            "exports_lead": (
                "Save straight to your device or share cleanly via standard formats for "
                "hand carving, band-saw templates and CNC machining."
            ),
            "exports": [
                (
                    "PDF",
                    "A4 Landscape 1:1 Vector Blueprint",
                    (
                        "2-page printable drawing with side and plan views, 25 mm scale "
                        "verification bar, centre of gravity, 6 cross-sections (A-A to F-F) "
                        "and full dimension table."
                    ),
                ),
                (
                    "STL",
                    "Watertight Binary 3D Mesh",
                    (
                        "High-resolution millimetre mesh aligned to the Z = 0 workbench "
                        "plane for CNC milling and 3D printing."
                    ),
                ),
                (
                    "DXF",
                    "R12 ASCII 2D Templates",
                    (
                        "Layered plan and side outlines formatted cleanly for band-saw "
                        "templates, pantographs and 2D CAM."
                    ),
                ),
                (
                    "PNG",
                    "High-Resolution Studio Sheets",
                    (
                        "1920x1200 current 3D render and a 6-view orthographic reference "
                        "composite sheet."
                    ),
                ),
                (
                    "JSON",
                    "Parametric Design Files",
                    (
                        "Lightweight, portable design files to back up, archive and "
                        "exchange exact spoon specifications."
                    ),
                ),
            ],
            "privacy_title": "Privacy",
            "privacy_body": (
                "The app works offline without internet permission. It requires no account, "
                "contains no ads or trackers and keeps your designs on your device."
            ),
            "privacy_cta": "Read the full Privacy Policy",
            "contact_title": "Support and enquiries",
            "contact_lead": "Write to us about the release or how to use the app in your workshop.",
            "status": "We’re developing the app for release as a paid download on Google Play.",
        },
        "fr": {
            "path": "fr/konya-spoon-studio/",
            "privacy_anchor": "#english",
            "title": "Conception de cuillères en 3D avec Konya Spoon Studio",
            "description": (
                "Application Android de CAO/FAO 3D paramétrique 100 % hors ligne pour la "
                "conception de cuillères traditionnelles de Konya en bois : plans PDF A4 "
                "1:1, STL binaire et DXF R12."
            ),
            "ids": {
                "features": "fonctionnalites",
                "exports": "exports",
                "privacy": "confidentialite",
                "contact": "contact",
            },
            "home_promo": {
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
                    "title": "Géométrie paramétrique",
                    "body": (
                        "Vue 3D, plans 2D, règles de fabrication et exports proviennent en "
                        "temps réel d’un unique modèle mathématique."
                    ),
                    "features": [
                        (
                            "Modèle de cuilleron à deux œufs",
                            (
                                "Construit le volume du cuilleron entre deux œufs de "
                                "Hügelschäffer avec bord plat (d₁-e), en mode automatique "
                                "B par le col l₂ ou en réglage manuel A."
                            ),
                        ),
                        (
                            "Cuilleron classique (f₂)",
                            (
                                "Bord d’épaisseur constante, profil superelliptique, arête "
                                "d₁-f₁ marquée et contrôle en direct de l’épaisseur "
                                "minimale de paroi."
                            ),
                        ),
                        (
                            "Plan symétrique ou asymétrique libre",
                            (
                                "Ajustez indépendamment les deux moitiés et décalez la "
                                "pointe du manche g₂ ou du cuilleron r le long d’une courbe "
                                "dorsale fluide."
                            ),
                        ),
                        (
                            "Courbes tangentes et mesures physiques",
                            (
                                "Courbes concaves/convexes contrôlées par triangles "
                                "tangents, mode ébauche brute et calcul en direct du volume "
                                "(cm³), de la contenance (mL) et du centre de gravité."
                            ),
                        ),
                    ],
                },
                {
                    "title": "Atelier 3D et 2D interactif",
                    "body": (
                        "Une interface tactile réactive qui associe visualisation 3D et "
                        "dessin technique 2D de haute précision."
                    ),
                    "features": [
                        (
                            "Scène 3D OpenGL ES 3.0",
                            (
                                "Grain de buis procédural, 7 angles de caméra, coupe "
                                "médiane, fil de fer, grille d’établi et rotation autour de "
                                "l’axe a-e."
                            ),
                        ),
                        (
                            "Édition directe en 3D",
                            (
                                "Projetez les poignées d’esquisse sur la surface 3D et "
                                "sculptez directement selon des axes et plans contraints."
                            ),
                        ),
                        (
                            "Éditeur CAO 2D profil et plan",
                            (
                                "Zoom de 50 % à 4000 %, grille 10 mm, facettes de col "
                                "hachurées, alertes de règles en direct et saisie numérique "
                                "précise."
                            ),
                        ),
                        (
                            "Adapté aux téléphones et tablettes",
                            (
                                "Atelier partagé 3D + 2D sur téléphone, espace "
                                "multipanneaux sur tablette, historique 50 étapes, "
                                "bibliothèque locale, interface anglais/turc et thèmes "
                                "sombre/clair."
                            ),
                        ),
                    ],
                },
            ],
            "exports_title": "Formats d’exportation",
            "exports_lead": (
                "Enregistrez localement ou partagez directement des fichiers standards pour "
                "la sculpture à la main, le découpage et l’usinage CNC."
            ),
            "exports": [
                (
                    "PDF",
                    "Plan vectoriel A4 1:1",
                    (
                        "Plan imprimable sur 2 pages avec vues latérale et de dessus, règle "
                        "d’échelle 25 mm, centre de gravité, 6 coupes (A-A à F-F) et "
                        "tableau de cotes."
                    ),
                ),
                (
                    "STL",
                    "Maillage 3D binaire étanche",
                    (
                        "Maillage haute résolution en millimètres calé sur le plan Z = 0 "
                        "pour fraisage CNC et impression 3D."
                    ),
                ),
                (
                    "DXF",
                    "Gabarits 2D R12 ASCII",
                    (
                        "Contours de plan et de profil sur calques dédiés pour scie à "
                        "ruban, pantographe et FAO 2D."
                    ),
                ),
                (
                    "PNG",
                    "Planches haute résolution",
                    "Rendu 3D 1920x1200 et planche orthographique à 6 vues.",
                ),
                (
                    "JSON",
                    "Fichiers de conception",
                    (
                        "Fichiers paramétriques légers pour sauvegarder et partager vos "
                        "modèles."
                    ),
                ),
            ],
            "privacy_title": "Confidentialité",
            "privacy_body": (
                "L’application fonctionne hors ligne sans autorisation d’accès à Internet. "
                "Elle ne nécessite aucun compte et ne contient ni publicité ni traceur. Vos "
                "modèles restent sur votre appareil."
            ),
            "privacy_cta": "Lire la politique de confidentialité",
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
            "home_promo": {
                "text": (
                    "Telefonunuzda iki elle şimşir kaşık çalın. Örnek ritimleri yavaşlatıp "
                    "çalışın, bir ezgiye eşlik edin ve kaydınızı dinleyin."
                ),
                "cta": "Ritim örneğini dinleyin",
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
            "home_promo": {
                "text": (
                    "Play boxwood spoons with both hands on your phone. Slow down a "
                    "practice rhythm, play along to a tune and listen back to your "
                    "recording."
                ),
                "cta": "Listen to a sample",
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
            "home_promo": {
                "text": (
                    "Jouez des cuillères en buis à deux mains sur votre téléphone. "
                    "Ralentissez un rythme, accompagnez une mélodie et réécoutez votre "
                    "enregistrement."
                ),
                "cta": "Écouter un extrait",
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

WORK_PAGES = {"maths": MATHS, "art": ART}
APP_PAGES = {"ritim": RITIM_APP, "kasik": KASIK_APP}
