# -*- coding: utf-8 -*-
"""CV icerigi. Metni burada duzenleyip build_cv.py'yi calistirmak yeterli."""

CONTACT = {
    "name": "TUNA PARLAK",
    "email": "tunaparlak001@gmail.com",
    "phone": "0554 023 24 56",
    # ATS, baglanti metnini degil duz adresi okur; adresler acik yazilir.
    "links": [
        "linkedin.com/in/tuna-parlak-276668351",
        "github.com/tunaparlak0",
        "tunaparlak.site",
    ],
}

TR = {
    "lang": "tr-TR",
    # Fotograf eklemek icin: "public/profil.jpg". Su an kapali; eklenince
    # Turkce surum tek sayfaya sigmiyor (bir projenin cikarilmasi gerekir).
    "photo": None,
    "title": "Yazılım Mühendisliği Öğrencisi",
    "location": "Adana / Sakarya, Türkiye",
    "sections": {
        "summary": "ÖZET",
        "skills": "BECERİLER",
        "experience": "DENEYİM",
        "education": "EĞİTİM",
        "projects": "PROJELER",
        "languages": "DİLLER",
    },
    "summary": (
        "Sakarya Üniversitesi Yazılım Mühendisliği 4. sınıf öğrencisiyim. Full-stack web, mobil "
        "uygulama ve görüntü işlemeye yönelik projelerle ilgileniyorum; backend ve bulut tarafında "
        "Spring Boot, Docker ve AWS, veri tarafında Kafka ve Spark ile çalışıyorum. Problem çözmekten "
        "keyif alıyor, öğrenmeye açık bir yaklaşımla kendimi sürekli geliştiriyorum."
    ),
    "skills": [
        ("Backend ve API", "Java, Spring Boot, C#, .NET Core, Node.js, Fastify, Prisma ORM, REST API, JWT"),
        ("Web ve Mobil", "TypeScript, JavaScript, React, Next.js, Tailwind CSS, Vite, Flutter, Dart"),
        ("Veri Mühendisliği", "Apache Kafka, Apache Spark Structured Streaming, Hadoop HDFS, Cassandra, Redis, PostgreSQL, MySQL, SQL"),
        ("Görüntü İşleme ve ML", "Python, OpenCV, YOLOv8, PyTorch, Spark MLlib, Optik Akış, Homografi (RANSAC), Kalman Filtresi"),
        ("DevOps ve Araçlar", "Docker, Docker Compose, AWS EC2, Nginx, Grafana, Git, GitHub, Linux, Unity Engine, Canva"),
    ],
    "experience": [
        {
            "role": "Sosyal Medya ve Tasarım Ekibi Üyesi",
            "org": "GDG on Campus Sakarya University",
            "place": "Sakarya, Türkiye",
            "date": "Eylül 2026 – Devam ediyor",
            "bullets": [
                "Topluluğun etkinlik afişlerini, sosyal medya görsellerini ve yaka kartı, roll-up gibi basılı materyallerini Canva ile tasarlıyorum.",
                "Etkinlik duyurularının görsel dilini yürütüyor, tekrar kullanılabilir şablonlar hazırlıyorum.",
            ],
        },
        {
            "role": "IT Departmanı Stajyeri",
            "org": "Kıvanç Tekstil",
            "place": "Adana, Türkiye",
            "date": "Ağustos 2026",
            "bullets": [
                "Tedarikçi Sürdürülebilirlik Değerlendirme Sistemi'nin arayüzünü ekiple birlikte geliştirdim.",
                "Rol-modül yetki matrisine dayalı RBAC altyapısı kurdum; sayfa, buton ve API ucu bazında yetki kontrolüyle yetkisiz erişim ve IDOR açıklarını kapattım.",
            ],
        },
        {
            "role": "Yazılım ve CBS Departmanı Stajyeri",
            "org": "SASKİ Genel Müdürlüğü",
            "place": "Sakarya, Türkiye",
            "date": "Temmuz 2026",
            "bullets": [
                "Fastify ve Prisma ORM ile kurulan backend üzerinden PostgreSQL veritabanını yöneten, React arayüzlü ve JWT kimlik doğrulamalı Su ve Fatura Yönetim Sistemi'ni geliştirdim.",
            ],
        },
    ],
    "education": [
        ("Yazılım Mühendisliği (İngilizce), Lisans", "Sakarya Üniversitesi", "Sakarya, Türkiye", "2022 – Devam ediyor"),
        ("Lise Diploması", "Sungurbey Anadolu Lisesi", "Adana, Türkiye", "2017 – 2021"),
    ],
    "projects": [
        {
            "title": "Gerçek Zamanlı Uçuş Rötarı Tahmini",
            "tech": "Apache Kafka, Apache Spark Structured Streaming, Spark MLlib, PostgreSQL, Grafana, Docker Compose",
            "bullets": [
                "ABD iç hat uçuşlarını Kafka'ya akıtan, Spark'ın 10 saniyelik mikro-batch'lerle işleyip MLlib modeliyle 15 dakikadan uzun rötarı tahmin ettiği akan veri sistemi geliştirdim.",
                "Tahminleri PostgreSQL'e yazıp Grafana panosunda canlı gösterdim; yedi servisi Docker Compose ile ayağa kaldırdım.",
            ],
        },
        {
            "title": "Hareketli Kameradan Hareketli Nesne Tespiti",
            "tech": "Python, OpenCV, Optik Akış, Homografi (RANSAC), MOG2, Kalman Filtresi",
            "bullets": [
                "İHA, araç veya elde taşınan kamera videolarında kamera hareketini telafi ederek gerçekten hareket eden nesneleri tespit ettim.",
                "Optik akış ve RANSAC homografisiyle kamera hareketini kestirdim, MOG2 ile ön planı ayırdım, sınıftan bağımsız Kalman/IoU takipçisiyle hareketli nesneleri izledim.",
            ],
        },
        {
            "title": "Cloud Native DevOps Pipeline",
            "tech": "AWS EC2, Docker, Docker Hub, Nginx, Spring Boot, MySQL, Java",
            "bullets": [
                "Spring Boot uygulamasını Dockerize ederek AWS EC2 (Linux) ortamına dağıttım.",
                "Nginx'i reverse proxy olarak yapılandırdım ve Docker Hub imaj yönetimiyle uçtan uca CI/CD hattı simüle ettim.",
            ],
        },
        {
            "title": "Kişisel Portfolyo Sitesi",
            "tech": "Next.js, React, Tailwind CSS, TypeScript, Vercel",
            "bullets": [
                "Açık/koyu tema ve Türkçe/İngilizce desteği olan duyarlı kişisel web sitesini geliştirip kendi alan adımda yayına aldım.",
            ],
        },
        {
            "title": "Unity 2D Oyun Projesi",
            "tech": "Unity Engine, C#, 2D Fizik, Nesne Yönelimli Programlama",
            "bullets": [
                "2D fizik tabanlı mekanikleri, objeler arası etkileşimleri ve oyun içi arayüzleri test ettiğim bir Unity projesi geliştirdim.",
            ],
        },
    ],
    "languages": [("Türkçe", "Ana dil"), ("İngilizce", "B2 (Orta-İleri Seviye)")],
}

EN = {
    "lang": "en-US",
    "photo": None,
    "title": "Software Engineering Student",
    "location": "Adana / Sakarya, Turkiye",
    "sections": {
        "summary": "SUMMARY",
        "skills": "SKILLS",
        "experience": "EXPERIENCE",
        "education": "EDUCATION",
        "projects": "PROJECTS",
        "languages": "LANGUAGES",
    },
    "summary": (
        "Fourth-year Software Engineering student at Sakarya University. I work on full-stack web, "
        "mobile application and computer vision projects, using Spring Boot, Docker and AWS on the "
        "backend and cloud side and Kafka and Spark on the data side."
    ),
    "skills": [
        ("Backend and APIs", "Java, Spring Boot, C#, .NET Core, Node.js, Fastify, Prisma ORM, REST API, JWT"),
        ("Web and Mobile", "TypeScript, JavaScript, React, Next.js, Tailwind CSS, Vite, Flutter, Dart"),
        ("Data Engineering", "Apache Kafka, Apache Spark Structured Streaming, Hadoop HDFS, Cassandra, Redis, PostgreSQL, MySQL, SQL"),
        ("Computer Vision and ML", "Python, OpenCV, YOLOv8, PyTorch, Spark MLlib, Optical Flow, Homography (RANSAC), Kalman Filter"),
        ("DevOps and Tools", "Docker, Docker Compose, AWS EC2, Nginx, Grafana, Git, GitHub, Linux, Unity Engine, Canva"),
    ],
    "experience": [
        {
            "role": "Social Media and Design Team Member",
            "org": "GDG on Campus Sakarya University",
            "place": "Sakarya, Turkiye",
            "date": "September 2026 – Present",
            "bullets": [
                "Design the community's event posters, social media visuals and print materials such as name badges and roll-up banners in Canva.",
                "Run the visual language of event announcements and build reusable templates.",
            ],
        },
        {
            "role": "IT Department Intern",
            "org": "Kivanc Tekstil",
            "place": "Adana, Turkiye",
            "date": "August 2026",
            "bullets": [
                "Developed the interface of the Supplier Sustainability Assessment System together with a team.",
                "Built a role-module RBAC layer and closed unauthorized access and IDOR vulnerabilities with permission checks at page, button and API endpoint level.",
            ],
        },
        {
            "role": "Software and GIS Department Intern",
            "org": "SASKI General Directorate",
            "place": "Sakarya, Turkiye",
            "date": "July 2026",
            "bullets": [
                "Built the Water and Billing Management System: a React interface with JWT auth over a Fastify and Prisma ORM backend on PostgreSQL.",
            ],
        },
    ],
    "education": [
        ("Software Engineering (English), Bachelor's", "Sakarya University", "Sakarya, Turkiye", "2022 – Present"),
        ("High School Diploma", "Sungurbey Anatolian High School", "Adana, Turkiye", "2017 – 2021"),
    ],
    "projects": [
        {
            "title": "Real-Time Flight Delay Prediction",
            "tech": "Apache Kafka, Apache Spark Structured Streaming, Spark MLlib, PostgreSQL, Grafana, Docker Compose",
            "bullets": [
                "Built a streaming system that feeds US domestic flights into Kafka and predicts delays over 15 minutes with an MLlib model in 10-second Spark micro-batches.",
                "Wrote predictions to PostgreSQL and surfaced them on a live Grafana dashboard; orchestrated seven services with Docker Compose.",
            ],
        },
        {
            "title": "Moving Object Detection from a Moving Camera",
            "tech": "Python, OpenCV, Optical Flow, Homography (RANSAC), MOG2, Kalman Filter",
            "bullets": [
                "Detected genuinely moving objects in UAV, vehicle and handheld camera footage by compensating for camera ego-motion.",
                "Estimated camera motion with optical flow and RANSAC homography, extracted the foreground with MOG2, and tracked movers with a class-agnostic Kalman/IoU tracker.",
            ],
        },
        {
            "title": "Cloud Native DevOps Pipeline",
            "tech": "AWS EC2, Docker, Docker Hub, Nginx, Spring Boot, MySQL, Java",
            "bullets": [
                "Deployed a Dockerized Spring Boot application to an AWS EC2 (Linux) environment.",
                "Configured Nginx as a reverse proxy and simulated an end-to-end CI/CD pipeline through Docker Hub image management.",
            ],
        },
        {
            "title": "Personal Portfolio Website",
            "tech": "Next.js, React, Tailwind CSS, TypeScript, Vercel",
            "bullets": [
                "Built and deployed a responsive personal website with light/dark themes and Turkish/English support on its own domain.",
            ],
        },
        {
            "title": "Unity 2D Game Project",
            "tech": "Unity Engine, C#, 2D Physics, Object-Oriented Programming",
            "bullets": [
                "Built a Unity project to test 2D physics-based mechanics, object interactions and in-game interfaces.",
            ],
        },
    ],
    "languages": [("Turkish", "Native"), ("English", "B2 (Upper-Intermediate)")],
}
