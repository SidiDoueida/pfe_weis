from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle, ListFlowable, ListItem, PageTemplate, Frame, HRFlowable, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
# pyrefly: ignore [missing-import]
import arabic_reshaper
# pyrefly: ignore [missing-import]
from bidi.algorithm import get_display
import os
import reportlab

pdfmetrics.registerFont(TTFont('Arabic', '/usr/share/fonts/truetype/noto/NotoNaskhArabic-Regular.ttf'))
pdfmetrics.registerFont(TTFont('TimesNewRoman', '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'))
pdfmetrics.registerFont(TTFont('TimesNewRoman-Bold', '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'))
pdfmetrics.registerFont(TTFont('TimesNewRoman-Italic', '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf'))

# ── Color Palette ──────────────────────────────────────────────
NAVY      = colors.HexColor("#1A365D")
ROYAL     = colors.HexColor("#2B6CB0")
STEEL     = colors.HexColor("#2C5282")
SKY       = colors.HexColor("#3182CE")
MUTED     = colors.HexColor("#718096")
LIGHT     = colors.HexColor("#EBF4FF")
RULE      = colors.HexColor("#BEE3F8")
DARK_TEXT = colors.HexColor("#1A202C")
BODY_TEXT = colors.HexColor("#2D3748")

def draw_cover(canvas, doc):
    canvas.saveState()

    # ── Left Republic block ────────────────────────────────────
    canvas.setFillColor(DARK_TEXT)
    canvas.setFont("TimesNewRoman-Bold", 10)
    canvas.drawString(2*cm, A4[1] - 1.8*cm, "République Islamique de Mauritanie")
    canvas.setFont("TimesNewRoman-Italic", 9)
    canvas.setFillColor(MUTED)
    canvas.drawString(2*cm, A4[1] - 2.3*cm, "Honneur – Fraternité – Justice")
    canvas.setFillColor(DARK_TEXT)
    canvas.setFont("TimesNewRoman-Bold", 10)
    canvas.drawString(2*cm, A4[1] - 2.9*cm, "Ministère de l'Enseignement Supérieur")
    canvas.drawString(2*cm, A4[1] - 3.4*cm, "et de la Recherche Scientifique")

    def render_arabic(text):
        return get_display(arabic_reshaper.reshape(text))

    # ── Right Arabic block ─────────────────────────────────────
    canvas.setFont("Arabic", 10)
    canvas.setFillColor(DARK_TEXT)
    canvas.drawRightString(A4[0] - 2*cm, A4[1] - 1.8*cm, render_arabic("الجمهورية الإسلامية الموريتانية"))
    canvas.drawRightString(A4[0] - 2*cm, A4[1] - 2.3*cm, render_arabic("شرف - إخاء - عدل"))
    canvas.drawRightString(A4[0] - 2*cm, A4[1] - 2.9*cm, render_arabic("وزارة التعليم العالي والبحث العلمي"))

    # ── Decorative divider ─────────────────────────────────────
    canvas.setStrokeColor(ROYAL)
    canvas.setLineWidth(1.5)
    canvas.line(2*cm, A4[1] - 3.9*cm, A4[0] - 2*cm, A4[1] - 3.9*cm)

    # ── University Logo ────────────────────────────────────────
    if os.path.exists("images/LIU-logo.jpg"):
        canvas.drawImage("images/LIU-logo.jpg", A4[0]/2 - 2.5*cm, A4[1] - 9.2*cm,
                         width=5*cm, height=5*cm, preserveAspectRatio=True)

    # ── University Name ────────────────────────────────────────
    canvas.setFont("Arabic", 14)
    canvas.setFillColor(NAVY)
    canvas.drawCentredString(A4[0]/2, A4[1] - 10.3*cm, render_arabic("الجامعة اللبنانية الدولية"))
    canvas.setFont("TimesNewRoman-Bold", 14)
    canvas.drawCentredString(A4[0]/2, A4[1] - 11.0*cm, "Université Libanaise Internationale")

    canvas.setFont("Arabic", 12)
    canvas.setFillColor(STEEL)
    canvas.drawCentredString(A4[0]/2, A4[1] - 11.9*cm, render_arabic("كلية العلوم والفنون"))
    canvas.setFont("TimesNewRoman", 12)
    canvas.drawCentredString(A4[0]/2, A4[1] - 12.4*cm, "Faculté des Sciences et des Arts")

    # ── Thin rule ──────────────────────────────────────────────
    canvas.setStrokeColor(RULE)
    canvas.setLineWidth(0.8)
    canvas.line(2*cm, A4[1] - 13.3*cm, A4[0] - 2*cm, A4[1] - 13.3*cm)

    # ── Degree label ──────────────────────────────────────────
    canvas.setFont("TimesNewRoman", 12)
    canvas.setFillColor(BODY_TEXT)
    canvas.drawCentredString(A4[0]/2, A4[1] - 14.2*cm, "Mémoire de Fin d'Études")
    canvas.drawCentredString(A4[0]/2, A4[1] - 14.8*cm, "En vue de l'obtention du Diplôme de Licence en Informatique")

    # ── Title block (shaded background) ───────────────────────
    canvas.setFillColor(LIGHT)
    canvas.setStrokeColor(ROYAL)
    canvas.setLineWidth(1.0)
    canvas.roundRect(1.8*cm, A4[1] - 20.5*cm, A4[0] - 3.6*cm, 5.2*cm, 0.3*cm, fill=1, stroke=1)

    canvas.setFont("TimesNewRoman-Bold", 21)
    canvas.setFillColor(NAVY)
    canvas.drawCentredString(A4[0]/2, A4[1] - 17.0*cm, "Conception et Développement")
    canvas.drawCentredString(A4[0]/2, A4[1] - 18.0*cm, "d'une Application pour la Gestion")
    canvas.drawCentredString(A4[0]/2, A4[1] - 19.0*cm, "des Laboratoires Médicaux")

    # ── Bottom author / supervisor ─────────────────────────────
    canvas.setStrokeColor(ROYAL)
    canvas.setLineWidth(1.0)
    canvas.line(2*cm, A4[1] - 21.0*cm, A4[0] - 2*cm, A4[1] - 21.0*cm)

    canvas.setFont("TimesNewRoman-Italic", 10)
    canvas.setFillColor(MUTED)
    canvas.drawString(3*cm, A4[1] - 21.8*cm, "Réalisé par :")
    canvas.setFont("TimesNewRoman-Bold", 12)
    canvas.setFillColor(DARK_TEXT)
    canvas.drawString(3*cm, A4[1] - 22.5*cm, "Mohamed Sidi Ely Weiss")
    canvas.setFont("TimesNewRoman", 10)
    canvas.setFillColor(MUTED)
    canvas.drawString(3*cm, A4[1] - 23.1*cm, "N° Étudiant : 12230086")

    canvas.setStrokeColor(colors.HexColor("#CBD5E0"))
    canvas.setLineWidth(0.6)
    canvas.line(A4[0]/2, A4[1] - 21.3*cm, A4[0]/2, A4[1] - 23.5*cm)

    canvas.setFont("TimesNewRoman-Italic", 10)
    canvas.setFillColor(MUTED)
    canvas.drawString(A4[0]/2 + 1.5*cm, A4[1] - 21.8*cm, "Encadré par :")
    canvas.setFont("TimesNewRoman-Bold", 12)
    canvas.setFillColor(DARK_TEXT)
    canvas.drawString(A4[0]/2 + 1.5*cm, A4[1] - 22.5*cm, "Dr. Ahmed Mohameden")
    canvas.setFont("TimesNewRoman", 10)
    canvas.setFillColor(MUTED)
    canvas.drawString(A4[0]/2 + 1.5*cm, A4[1] - 23.1*cm, "Lebanese International University")

    # ── Footer ────────────────────────────────────────────────
    canvas.setFont("TimesNewRoman-Bold", 11)
    canvas.setFillColor(DARK_TEXT)
    canvas.drawCentredString(A4[0]/2, 1.5*cm, "Année Universitaire 2025/2026")
    canvas.setFont("TimesNewRoman", 11)
    canvas.drawCentredString(A4[0]/2, 1.0*cm, "Nouakchott – Mauritanie")

    canvas.restoreState()


def later_pages(canvas, doc):
    canvas.saveState()
    W = doc.pagesize[0]
    H = doc.pagesize[1]
    lm = doc.leftMargin
    rm = doc.rightMargin

    # ── Footer: Page number only ───────────────────────────────
    canvas.setFont("TimesNewRoman", 9)
    canvas.setFillColor(BODY_TEXT)
    canvas.drawCentredString(W/2, 0.8*cm, str(doc.page))

    canvas.restoreState()


# ── Styles ─────────────────────────────────────────────────────
styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name='Justify',
    alignment=TA_JUSTIFY,
    fontName='TimesNewRoman',
    fontSize=11,
    leading=16.5,
    spaceAfter=6,
    textColor=BODY_TEXT,
))
styles.add(ParagraphStyle(
    name='Heading1Custom',
    fontName='TimesNewRoman-Bold',
    fontSize=20,
    leading=30,
    spaceAfter=14,
    spaceBefore=20,
    textColor=BODY_TEXT,
    alignment=TA_LEFT,
    borderPadding=(0, 0, 4, 0),
))
styles.add(ParagraphStyle(
    name='Heading2Custom',
    fontName='TimesNewRoman-Bold',
    fontSize=16,
    leading=24,
    spaceAfter=12,
    spaceBefore=18,
    textColor=BODY_TEXT,
    alignment=TA_LEFT,
))
styles.add(ParagraphStyle(
    name='Heading3Custom',
    fontName='TimesNewRoman-Bold',
    fontSize=13,
    leading=19.5,
    spaceAfter=8,
    spaceBefore=14,
    textColor=BODY_TEXT,
))
styles.add(ParagraphStyle(
    name='Heading4Custom',
    fontName='TimesNewRoman-Bold',
    fontSize=11,
    leading=16.5,
    spaceAfter=6,
    spaceBefore=10,
    textColor=BODY_TEXT,
))
styles.add(ParagraphStyle(
    name='ImageCaption',
    alignment=TA_CENTER,
    fontName='TimesNewRoman-Italic',
    fontSize=9,
    leading=13.5,
    spaceAfter=16,
    textColor=MUTED,
))
styles.add(ParagraphStyle(
    name='TOCHeading',
    fontName='TimesNewRoman-Bold',
    fontSize=20,
    leading=30,
    spaceAfter=18,
    alignment=TA_CENTER,
    textColor=NAVY,
))
styles.add(ParagraphStyle(
    name='TOCChapter',
    fontName='TimesNewRoman-Bold',
    fontSize=12,
    leading=18,
    spaceAfter=4,
    spaceBefore=8,
    textColor=ROYAL,
    leftIndent=0,
))
styles.add(ParagraphStyle(
    name='TOCSection',
    fontName='TimesNewRoman',
    fontSize=10,
    leading=15,
    spaceAfter=2,
    textColor=BODY_TEXT,
    leftIndent=18,
))

# ── Document ───────────────────────────────────────────────────
doc = SimpleDocTemplate(
    "MOHAMED_WEIS_PFE_RAPPORT_REPORTLAB.pdf",
    pagesize=A4,
    rightMargin=2.5*cm,
    leftMargin=2.5*cm,
    topMargin=2.8*cm,
    bottomMargin=2.8*cm,
)

elements_list = [
    # ── Dédicaces ───────────────────────────────────────────────
    ("H1", "Dédicaces"),
    ("P",  "Au terme de ce travail académique, nous tenons à exprimer notre profonde gratitude et à dédier ce mémoire à l'ensemble des personnes dont le soutien indéfectible a rendu possible sa réalisation :"),
    ("LI", "À nos parents, dont les sacrifices matériels et moraux incommensurables ont constitué le socle de notre réussite. Puissent-ils trouver ici le résultat tangible de leurs longues années de labeur et de dévouement."),
    ("LI", "À nos frères et sœurs, pour l'exemple de courage, de rigueur et de persévérance qu'ils nous ont continuellement prodigué."),
    ("LI", "À nos enseignants et formateurs, dont la compétence pédagogique et la sagesse intellectuelle ont guidé notre parcours académique tout au long de notre formation."),
    ("LI", "À l'ensemble de nos collègues et amis, ainsi qu'à toute personne ayant contribué, de près ou de loin, à l'aboutissement de ce travail."),
    ("PB", ""),

    # ── Remerciements ──────────────────────────────────────────
    ("H1", "Remerciements"),
    ("P", "La réalisation du présent mémoire est le fruit d'une démarche collective, soutenue par la bienveillance et l'expertise de nombreuses personnes à qui nous adressons nos plus sincères remerciements."),
    ("LI", "Nous exprimons notre profonde reconnaissance à notre encadrant, Dr. Ahmed Mohameden, pour la qualité de son encadrement scientifique, sa disponibilité constante et les précieux conseils qu'il nous a prodigués tout au long de ce projet. Sa rigueur méthodologique et son expertise ont été des ressources fondamentales pour la réussite de ce travail."),
    ("LI", "Nos remerciements s'adressent également à l'ensemble du corps professoral de la Faculté des Sciences et des Arts de l'Université Libanaise Internationale, dont l'enseignement de qualité et l'engagement pédagogique ont contribué de manière déterminante à notre développement intellectuel et à la consolidation de nos compétences en génie logiciel."),
    ("LI", "Nous exprimons enfin notre gratitude à toutes les personnes qui ont contribué à ce travail, que ce soit par leurs retours sur les fonctionnalités du système, le partage de leurs connaissances du domaine médical ou l'apport de leur soutien technique durant les différentes phases du projet."),
    ("PB", ""),

    # ══════════════════════════════════════════════════════════
    # CHAPITRE 1 — INTRODUCTION
    # ══════════════════════════════════════════════════════════
    ("H2", "Chapitre I : Introduction Générale"),
    ("H1", "1. Introduction"),
    ("H3", "1.1 Contexte Général et Justification de la Recherche"),
    ("P",  "La transformation numérique du secteur de la santé constitue l'un des enjeux majeurs des systèmes d'information contemporains. Les laboratoires d'analyses biomédicales, en tant qu'acteurs centraux de la chaîne diagnostique, se trouvent au cœur de cette mutation. La prestation de soins de qualité est, en effet, tributaire de la fiabilité, de la traçabilité et de l'accessibilité des données biologiques produites par ces structures."),
    ("P",  "Les systèmes traditionnels de gestion, fondés sur des supports physiques et des processus manuels fragmentés, se révèlent structurellement inadaptés aux exigences croissantes de rapidité, de précision et de sécurité imposées par la pratique biomédicale moderne. La prolifération de données hétérogènes, combinée à l'absence d'une infrastructure numérique centralisée, engendre des risques opérationnels et cliniques significatifs, allant des erreurs d'identification des patients jusqu'aux pertes critiques d'informations médicales."),
    ("P",  "Dans ce contexte, le développement d'un système d'information intégré pour la gestion des laboratoires médicaux apparaît comme une réponse indispensable aux défis actuels. En exploitant les paradigmes architecturaux modernes du génie logiciel — tels que les applications web progressives, les micro-services et la gestion de données relationnelles — de tels systèmes permettent de centraliser et d'automatiser l'ensemble du cycle de vie d'une analyse médicale, depuis la réception de la demande jusqu'à la notification sécurisée du résultat validé."),
    ("H3", "1.2 Problématique de la Recherche"),
    ("P",  "La gestion opérationnelle d'un laboratoire d'analyses médicales est une activité d'une grande complexité, soumise à des impératifs de rigueur clinique, de confidentialité réglementaire et d'efficience organisationnelle. L'absence d'un système d'information intégré et adapté génère une série de dysfonctionnements structurels que nous pouvons regrouper autour des axes critiques suivants :"),
    ("LI", "Dispersion et vulnérabilité des données : Les informations relatives aux patients, aux demandes d'analyses et aux résultats biologiques sont fréquemment consignées sur des supports physiques hétérogènes ou des fichiers locaux isolés. Cette fragmentation informationnelle compromet l'accès instantané aux historiques médicaux et accroît considérablement les risques de perte de données, de redondances documentaires et d'altération des informations cliniques."),
    ("LI", "Inefficience de la gestion des flux opérationnels : Le suivi du statut d'une analyse (en attente, en cours de traitement, validée) s'avère particulièrement fastidieux lorsqu'il est géré sans support numérique. L'attribution des tâches aux différents spécialistes ne répond à aucune logique d'optimisation, ce qui génère des déséquilibres de charge de travail et une sous-exploitation des ressources humaines disponibles."),
    ("LI", "Vulnérabilités en matière de sécurité et de confidentialité : Les données de santé constituent des données à caractère personnel d'une sensibilité extrême. En l'absence d'un contrôle d'accès fondé sur des rôles précisément définis (RBAC — Role-Based Access Control), la confidentialité des patients est exposée à des risques de compromission, en violation des normes éthiques et des référentiels de sécurité internationaux applicables au secteur de la santé."),
    ("LI", "Déficit de communication avec l'écosystème externe : En l'absence d'un système de notification automatisé et sécurisé, les patients et les médecins prescripteurs se trouvent contraints de multiplier les démarches téléphoniques ou les déplacements physiques pour s'enquérir de la disponibilité des résultats d'analyses, ce qui allonge inutilement les délais de prise en charge thérapeutique."),
    ("P",  "Face à ces constats, la problématique centrale de ce mémoire peut être formulée comme suit : <i>Comment concevoir et développer une architecture logicielle web à la fois robuste, sécurisée et ergonomique, capable de centraliser l'administration d'un laboratoire biomédical, d'automatiser le suivi du cycle de vie des analyses et d'assurer une communication fluide et sécurisée entre les différents acteurs du système de santé ?</i>"),
    ("H3", "1.3 Objectifs de l'Étude"),
    ("P",  "Pour répondre à la problématique formulée, le présent projet se fixe pour objectif principal la conception et le développement d'une application web modulaire, évolutive et sécurisée, dénommée <b>SmartLab</b>. Les objectifs opérationnels suivants ont été définis :"),
    ("H4", "1.3.1 Centralisation et Pilotage Stratégique"),
    ("P",  "Concevoir un tableau de bord analytique dynamique destiné aux administrateurs et aux responsables de laboratoire. Cet outil de pilotage doit consolider en temps réel les indicateurs clés de performance (KPIs) du système, tels que le volume d'analyses en cours, le taux d'occupation des spécialistes et le nombre de résultats en attente de validation, afin de soutenir une prise de décision rapide et éclairée."),
    ("H4", "1.3.2 Sécurité et Gestion des Habilitations"),
    ("P",  "Implémenter un système d'authentification et de contrôle d'autorisation robuste, fondé sur le principe du moindre privilège. L'application doit segmenter précisément les droits d'accès selon le profil fonctionnel de chaque utilisateur (Administrateur, Spécialiste, Technicien, Réceptionniste), garantissant ainsi que chaque acteur n'accède qu'aux ressources et fonctionnalités strictement nécessaires à l'exercice de sa mission."),
    ("H4", "1.3.3 Architecture Multi-site et Évolutivité"),
    ("P",  "Doter l'application d'une architecture structurelle flexible permettant la gestion simultanée d'un ou plusieurs sites de laboratoire (filiales, points de collecte secondaires), avec la possibilité d'enregistrer et de mettre à jour les informations spécifiques à chaque établissement (coordonnées, horaires d'ouverture, localisation géographique)."),
    ("H4", "1.3.4 Optimisation et Allocation des Ressources Humaines"),
    ("P",  "Développer un module de gestion des compétences et des plannings du personnel biomédical, permettant de cartographier les spécialisations des biologistes et techniciens (hématologie, microbiologie, immunologie, biochimie, etc.) et d'optimiser l'affectation des demandes d'analyses aux professionnels les plus qualifiés."),
    ("H4", "1.3.5 Numérisation du Parcours Analytique et Système d'Alertes"),
    ("P",  "Assurer la numérisation complète du parcours d'une analyse médicale, incluant les étapes suivantes :"),
    ("NLI", "Enregistrement de la demande d'analyse et classification thématique par catégorie biomédicale."),
    ("NLI", "Suivi transparent du statut de l'analyse à chaque étape du processus (Prélèvement → Traitement → Validation biologique)."),
    ("NLI", "Génération automatisée et sécurisée de comptes-rendus médicaux au format PDF, avec en-tête officiel du laboratoire."),
    ("NLI", "Déploiement d'un module de notification proactive (courriel ou SMS) alertant instantanément le patient et le médecin prescripteur de la disponibilité des résultats validés, réduisant significativement les délais de prise en charge."),
    ("PB", ""),

    # ══════════════════════════════════════════════════════════
    # CHAPITRE 2 — CONCEPTION
    # ══════════════════════════════════════════════════════════
    ("H2", "Chapitre II : Analyse et Modélisation du Système"),
    ("H1", "2. Conception et Modélisation"),
    ("H3", "2.1 Introduction à la Modélisation"),
    ("P",  "La phase de modélisation constitue une étape pivot dans le cycle de développement d'un système logiciel complexe. Elle assure la transition rigoureuse entre les exigences fonctionnelles exprimées dans le cahier des charges et leur traduction en une architecture technique cohérente et implémentable. Ce chapitre présente la modélisation logique et structurelle de SmartLab à l'aide du langage de modélisation unifié UML (Unified Modeling Language), qui constitue le référentiel standard de l'ingénierie logicielle orientée objet."),
    ("P",  "L'analyse s'articule autour de deux dimensions complémentaires : la dimension fonctionnelle, formalisée par les diagrammes de cas d'utilisation délimitant les interactions entre les acteurs et le système, et la dimension structurelle, représentée par le diagramme de classes du noyau métier, qui constitue le fondement de la modélisation relationnelle de la base de données."),
    ("H3", "2.2 Modélisation Fonctionnelle : Diagramme de Cas d'Utilisation"),
    ("P",  "Le diagramme de cas d'utilisation formalise les fonctionnalités du système du point de vue des différents acteurs identifiés. Il permet de délimiter précisément le périmètre fonctionnel de l'application et de structurer les droits d'accès conformément aux rôles définis dans le modèle de données. L'analyse conduit à l'identification de cinq acteurs principaux :"),
    ("LI", "<b>Administrateur (ADMIN)</b> : Supervise l'infrastructure globale du système. Il est responsable de la gestion des sites de laboratoire, de l'enrôlement et de la désactivation des comptes utilisateurs, ainsi que de la configuration des paramètres d'automatisation."),
    ("LI", "<b>Technicien de Laboratoire</b> : Prend en charge la réception des échantillons biologiques et procède à la saisie des données brutes des résultats analytiques."),
    ("LI", "<b>Réceptionniste</b> : Assure l'accueil administratif des patients, procède à l'enregistrement de leurs dossiers et à la création des demandes d'analyses médicales."),
    ("LI", "<b>Spécialiste / Biologiste (SPECIALIST)</b> : Analyse et interprète les résultats bruts issus des analyses, puis valide définitivement les comptes-rendus médicaux destinés aux patients."),
    ("LI", "<b>Patient</b> : Acteur externe au circuit interne du laboratoire. Il accède à ses résultats validés et à son historique médical via un portail en ligne sécurisé et dédié."),
    ("IMG", "images/diagrams/use_case_diagram.png", "Figure 2.1 : Diagramme de cas d'utilisation général du système SmartLab"),
    ("H3", "2.3 Modélisation Structurelle : Diagramme de Classes du Noyau Métier"),
    ("P",  "Afin d'assurer une lisibilité optimale et d'éviter toute surcharge graphique susceptible de nuire à la compréhension du système, le diagramme de classes ci-après se concentre exclusivement sur les entités constituant le noyau métier fonctionnel de SmartLab. Les entités purement techniques ou d'infrastructure — telles que <i>AuditLog</i>, <i>SessionToken</i>, <i>Notification</i>, <i>AnalyticsEvent</i> ou <i>Message</i> — ont été volontairement exclues de cette représentation afin de mettre en évidence les relations structurelles essentielles."),
    ("P",  "Bien que la classe <i>User</i> possède un attribut <i>role</i> permettant de distinguer les différents types d'utilisateurs (Administrateur, Technicien, Réceptionniste, Spécialiste, Patient), nous avons choisi de modéliser la classe <i>Specialist</i> comme une entité distincte pour plusieurs raisons architecturales et fonctionnelles. Premièrement, le spécialiste possède des attributs spécifiques (numéro d'agrément, spécialité médicale, certifications) qui ne s'appliquent pas aux autres types d'utilisateurs. Deuxièmement, cette séparation facilite l'extension future du système pour inclure d'autres professionnels de santé avec des profils distincts (radiologues, pathologistes, etc.). Enfin, cette modélisation respecte le principe de séparation des préoccupations (Separation of Concerns) en isolant la logique métier spécifique aux spécialistes biologiques de la logique d'authentification commune à tous les utilisateurs."),
    ("P",  "Concernant les entités qui peuvent apparaître isolées dans le diagramme de classes, il est important de noter que certaines entités représentent des données de référence ou de configuration qui sont utilisées indirectement dans le système. Par exemple, les entités de configuration (telles que les définitions de types d'analyses ou les paramètres système) n'ont pas nécessairement de relations directes avec les entités métier principales car elles sont chargées au démarrage de l'application et référencées par leurs identifiants plutôt que par des relations objet. D'autres entités peuvent représenter des couches d'infrastructure ou des services qui communiquent via des appels API ou des événements asynchrones plutôt que par des relations directes de composition ou d'agrégation. Cette approche architecturale favorise la découplage des composants et améliore la maintenabilité et l'évolutivité du système."),
    ("IMG", "images/diagrams/diag_class.png", "Figure 2.2 : Diagramme de classes du noyau métier fonctionnel de SmartLab"),
    ("P",  "Cette modélisation épurée met en relief les entités pivots qui orchestrent le cycle de vie complet d'une analyse médicale — depuis la configuration multi-sites et l'enregistrement du patient jusqu'à la livraison sécurisée du compte-rendu biologique — et prépare une correspondance directe avec le schéma Prisma et le modèle relationnel PostgreSQL."),
    ("H3", "2.4 Architecture Globale de la Solution"),
    ("P",  "L'architecture de SmartLab est organisée selon une approche en couches (Layered Architecture) qui sépare clairement les responsabilités et facilite la maintenance et l'évolutivité du système. Cette architecture repose sur quatre couches principales : la couche de présentation, la couche applicative, la couche d'accès aux données et la couche de persistance."),
    ("P",  "La Figure 2.3 présente le diagramme d'architecture globale de SmartLab, illustrant la communication entre les différents composants et les flux de données échangés. Ce schéma met en évidence la séparation des préoccupations et les interfaces de communication entre chaque couche."),
    ("IMG", "images/diagrams/architecture_diagram.png", "Figure 2.3 : Diagramme d'architecture globale de SmartLab"),
    ("P",  "La communication entre les différentes couches s'effectue selon les principes suivants :"),
    ("LI", "<b>Couche de Présentation (Frontend)</b> : Construite avec React et Next.js, cette couche gère l'interface utilisateur et les interactions. Elle communique avec la couche applicative via des API Routes et des Server Actions sécurisées. Les requêtes HTTP sont authentifiées via des tokens JWT et les données sensibles sont transmises exclusivement via HTTPS."),
    ("LI", "<b>Couche Applicative (Backend)</b> : Implémentée avec Next.js Server Actions, cette couche contient la logique métier de SmartLab. Elle valide les requêtes, applique les règles de gestion des droits d'accès basées sur les rôles, et orchestre les opérations sur les données. Elle communique avec la couche d'accès aux données via le client Prisma typé."),
    ("LI", "<b>Couche d'Accès aux Données (Data Access Layer)</b> : Assurée par Prisma ORM, cette couche fournit une interface sécurisée et typée pour interagir avec la base de données. Elle génère automatiquement les requêtes SQL optimisées, protège contre les injections SQL, et gère les transactions pour garantir l'intégrité des données."),
    ("LI", "<b>Couche de Persistance (Database)</b> : PostgreSQL constitue le moteur de stockage persistant. Il assure les propriétés ACID, gère les contraintes d'intégrité référentielle, et fournit des mécanismes de contrôle d'accès au niveau des lignes (Row-Level Security) pour une isolation fine des données selon les rôles utilisateurs."),
    ("P",  "Les flux de données principaux incluent : la création de demandes d'analyses (du patient vers la base de données via le réceptionniste), la saisie des résultats bruts (du technicien vers la base de données), la validation des résultats (du spécialiste vers la base de données avec déclenchement de notifications), et la consultation des résultats validés (du patient depuis le portail sécurisé). Chaque flux est sécurisé par des mécanismes d'authentification et d'autorisation à chaque couche."),
    ("H3", "2.5 Conclusion du Chapitre"),
    ("P",  "La phase de modélisation présentée dans ce chapitre a permis d'établir des fondations architecturales solides, rigoureuses et pleinement conformes aux exigences métiers d'un système d'information de gestion de laboratoire médical."),
    ("P",  "En formalisant les besoins fonctionnels sous forme de diagrammes UML standardisés, nous avons pu délimiter précisément les frontières du système, structurer les droits d'accès selon une logique de rôles clairement définis, et cartographier le modèle de données autour du cycle pivot reliant le <i>Patient</i>, la <i>MedicalAnalysis</i>, l'<i>AnalysisRequest</i> et l'<i>AnalysisResult</i>. Cette démarche analytique élimine les ambiguïtés architecturales et constitue une feuille de route logicielle rigoureuse pour la phase d'implémentation détaillée dans le chapitre suivant."),
    ("PB", ""),

    # ══════════════════════════════════════════════════════════
    # CHAPITRE 3 — ENVIRONNEMENT TECHNOLOGIQUE
    # ══════════════════════════════════════════════════════════
    ("H2", "Chapitre III : Environnement Technologique"),
    ("H1", "3. Choix Technologiques et Architecture"),
    ("H3", "3.1 Introduction"),
    ("P",  "La réussite du développement d'une application à vocation médicale repose de manière déterminante sur la pertinence des choix architecturaux et technologiques opérés en amont. La pile technologique (Tech Stack) retenue pour l'implémentation de SmartLab a été sélectionnée selon des critères stricts de robustesse, d'évolutivité, de sécurité et d'adéquation aux contraintes spécifiques d'un système d'information de santé. Cette section en présente les composantes essentielles."),
    ("H4", "3.2 Framework Applicatif (Next.js / React)"),
    ("P",  "Le framework Next.js a été retenu pour le développement de la couche applicative. Contrairement à une application React en rendu client-side pur (CSR), Next.js propose une architecture hybride combinant le rendu côté serveur (SSR — Server-Side Rendering) et la génération statique incrémentielle (ISR — Incremental Static Regeneration). Sa fonctionnalité d'API Routes et de Server Actions permet de structurer nativement le frontend et le backend au sein d'un projet unifié, simplifiant la maintenance du code, renforçant la sécurité des requêtes portant sur des données sensibles, et optimisant les performances d'affichage du tableau de bord analytique."),
    ("P",  "La Figure 3.1 présente le logo de Next.js, le framework principal de notre architecture applicative. Ce choix technologique justifié par ses capacités de rendu hybride et son écosystème mature constitue le socle technique sur lequel repose l'ensemble de l'interface utilisateur de SmartLab."),
    ("IMG", "images/TechStack/next-js-logo.png", "Figure 3.1 : Logo du framework Next.js"),
    ("P",  "La Figure 3.2 illustre le logo de React, la bibliothèque JavaScript sur laquelle Next.js est construit. React fournit le modèle de composants réutilisables et le système de gestion d'état réactif qui permettent de construire des interfaces utilisateur dynamiques et performantes, essentielles pour une application de gestion médicale nécessitant des mises à jour en temps réel."),
    ("IMG", "images/TechStack/react-logo.png", "Figure 3.2 : Logo de la bibliothèque React"),
    ("H4", "3.3 Langage de Programmation (TypeScript)"),
    ("P",  "L'intégralité de la base de code de SmartLab est rédigée en TypeScript, sur-ensemble statiquement typé du langage JavaScript. Dans le contexte d'une application manipulant des données médicales critiques, le typage statique strict constitue un mécanisme de prévention des erreurs logiques dès la phase de développement — par exemple, l'inversion accidentelle d'un identifiant patient et d'un numéro de dossier. TypeScript améliore ainsi la robustesse du code, facilite le refactoring et garantit la maintenabilité à long terme du projet."),
    ("P",  "La Figure 3.3 présente le logo de TypeScript, le langage de programmation choisi pour le développement de SmartLab. Ce typage statique renforce la sécurité du code et prévient de nombreuses catégories d'erreurs, particulièrement cruciales dans un contexte médical où la précision des données est impérative."),
    ("IMG", "images/TechStack/ts-logo.png", "Figure 3.3 : Logo du langage TypeScript"),
    ("H4", "3.4 Couche d'Accès aux Données (Prisma ORM)"),
    ("P",  "L'interface entre la logique applicative et la base de données relationnelle est assurée par Prisma, un ORM (Object-Relational Mapping) de dernière génération. Prisma génère automatiquement un client de base de données entièrement typé à partir d'un schéma de définition déclaratif (<i>schema.prisma</i>). Il sécurise les interactions avec la base de données contre les injections SQL, simplifie l'expression des jointures complexes (notamment les relations multi-niveaux entre les patients, les spécialistes et les résultats d'analyses) et assure une correspondance bi-directionnelle entre le modèle objet de l'application et le modèle relationnel de la base de données."),
    ("P",  "La Figure 3.4 illustre le logo de Prisma, l'ORM qui assure l'interface sécurisée et typée entre notre application et la base de données PostgreSQL. Ce choix technologique garantit la protection contre les injections SQL et simplifie considérablement les opérations complexes de manipulation de données médicales."),
    ("IMG", "images/TechStack/prisma-logo.png", "Figure 3.4 : Logo de l'ORM Prisma"),
    ("H4", "3.5 Système de Gestion de Bases de Données (PostgreSQL)"),
    ("P",  "Le stockage persistant des données de SmartLab repose sur PostgreSQL, système de gestion de bases de données relationnelles (SGBDR) open-source réputé pour sa maturité technologique et sa fiabilité éprouvée. PostgreSQL garantit une stricte conformité aux propriétés ACID (Atomicité, Cohérence, Isolation, Durabilité), indispensables à l'intégrité des dossiers médicaux, et offre des performances soutenues sur de grands volumes de données structurées. Ses mécanismes natifs de contrôle d'accès et de chiffrement en font un socle de stockage particulièrement adapté aux exigences réglementaires du secteur de la santé."),
    ("P",  "La Figure 3.5 présente le logo de PostgreSQL, le système de gestion de bases de données relationnelles choisi pour le stockage persistant des données de SmartLab. Sa conformité aux propriétés ACID et ses mécanismes de sécurité avancés en font une solution idéale pour garantir l'intégrité et la confidentialité des dossiers médicaux."),
    ("IMG", "images/TechStack/pgres-logo.jpg", "Figure 3.5 : Logo du SGBD PostgreSQL"),
    ("H4", "3.6 Conteneurisation et Déploiement (Docker)"),
    ("P",  "La base de données PostgreSQL et les services applicatifs de SmartLab sont encapsulés et orchestrés à l'aide de Docker. La conteneurisation garantit la portabilité stricte de l'environnement d'exécution : l'environnement de développement local est rigoureusement identique à l'environnement de production, éliminant ainsi toute discordance liée aux dépendances ou aux configurations systèmes. Docker compose l'ensemble des services en une infrastructure reproductible et versionnée, ce qui simplifie considérablement les procédures de déploiement continu."),
    ("P",  "La Figure 3.6 montre le logo de Docker, la plateforme de conteneurisation utilisée pour le déploiement de SmartLab. Cette technologie garantit la reproductibilité de l'environnement d'exécution et simplifie considérablement les procédures de déploiement continu, assurant une cohérence parfaite entre développement et production."),
    ("IMG", "images/TechStack/docker-logo.png", "Figure 3.6 : Logo de la plateforme Docker"),
    ("H4", "3.7 Bibliothèques Auxiliaires : jsPDF et Modules de Notification"),
    ("LI", "<b>jsPDF</b> : Bibliothèque JavaScript intégrée côté serveur pour la génération programmatique de documents PDF. Elle est utilisée pour produire les comptes-rendus médicaux officiels du laboratoire dans un format fixe, imprimable et inaltérable, garantissant l'intégrité documentaire et la traçabilité des résultats validés."),
    ("LI", "<b>Module de Notification</b> : Un service de notification événementielle est couplé au moteur de suivi du cycle de vie des analyses. Il déclenche automatiquement l'envoi de courriels ou de SMS au patient et au médecin prescripteur dès qu'un résultat d'analyse franchit l'état « Validé », réduisant ainsi les délais de communication entre le laboratoire et son écosystème clinique."),
    ("P",  "La Figure 3.7 présente le logo de jsPDF, la bibliothèque utilisée pour la génération programmatique des comptes-rendus médicaux en PDF. Cette solution garantit l'intégrité documentaire et la traçabilité des résultats validés, essentiels pour la conformité aux normes médicales."),
    ("IMG", "images/TechStack/jspdf-logo.png", "Figure 3.7 : Logo de la bibliothèque jsPDF"),
    ("PB", ""),

    # ══════════════════════════════════════════════════════════
    # CHAPITRE 4 — IMPLÉMENTATION
    # ══════════════════════════════════════════════════════════
    ("H2", "Chapitre IV : Implémentation et Réalisation"),
    ("H1", "4. Implémentation et Validation du Système"),
    ("H3", "4.1 Introduction à la Phase de Réalisation"),
    ("P",  "La phase d'implémentation constitue l'aboutissement concret du processus de conception préalablement conduit. C'est à ce stade que l'architecture logicielle formalisée en UML prend vie sous la forme d'un système informatique opérationnel, doté d'interfaces utilisateurs intuitives, d'une logique métier robuste et de services backend performants."),
    ("P",  "L'objectif de ce chapitre est de présenter les différentes interfaces de SmartLab, leurs rôles fonctionnels respectifs et la manière dont elles s'articulent pour former une expérience utilisateur fluide, sécurisée et conforme aux exigences spécifiées lors de la phase d'analyse. Chaque fonctionnalité présentée est directement rattachée à un cas d'utilisation défini au chapitre précédent."),
    ("H3", "4.2 Architecture Globale de la Solution"),
    ("P",  "SmartLab est développée selon une architecture applicative moderne de type Application Web Progressive (PWA), fondée sur le paradigme du rendu hybride offert par Next.js. La couche de présentation, construite avec React, communique avec la couche de données via des API Routes et des Server Actions sécurisées, tandis que l'ORM Prisma assure une interface typée et sécurisée avec le SGBD PostgreSQL. L'ensemble de l'infrastructure est conteneurisée avec Docker, garantissant la reproductibilité et la portabilité de l'environnement d'exécution."),
    ("H3", "4.3 Internationalisation et Localisation (i18n)"),
    ("P",  "Afin de répondre aux exigences d'accessibilité d'un système d'information hospitalier à vocation multi-culturelle, SmartLab intègre nativement un support multilingue complet couvrant trois langues : l'arabe, le français et l'anglais."),
    ("LI", "<b>Mécanisme technique</b> : Le système s'appuie sur un contexte d'internationalisation dynamique initialisé à la racine de l'application. La commutation de langue s'effectue instantanément depuis la barre de navigation supérieure, sans rechargement de la page, grâce à une gestion d'état réactive."),
    ("LI", "<b>Prise en charge du mode directionnel RTL/LTR</b> : L'interface adapte automatiquement son orientation spatiale selon la langue sélectionnée (RTL — Right-to-Left pour l'arabe ; LTR — Left-to-Right pour le français et l'anglais). Les alignements des formulaires, les menus de navigation et l'ordonnancement des colonnes des tableaux de données se réorganisent dynamiquement, offrant une expérience utilisateur native et conforme aux conventions culturelles de chaque langue."),
    ("H3", "4.4 Présentation des Interfaces Fonctionnelles"),
    ("P",  "L'accès à l'application est contrôlé par un mécanisme de routage dynamique sécurisé au niveau du middleware, garantissant la protection des ressources conformément aux droits d'accès définis pour chaque rôle utilisateur lors de la phase de conception."),
    ("H4", "4.4.1 Module d'Authentification"),
    ("P",  "L'interface de connexion constitue le point d'entrée unique et sécurisé du système SmartLab. Elle implémente des mécanismes de défense contre les attaques par force brute (verrouillage temporaire du compte après un nombre configurable de tentatives infructueuses), valide l'état d'activation du compte avant d'initier la session, et redirige l'utilisateur vers le tableau de bord correspondant à son profil fonctionnel."),
    ("P",  "La Figure 4.1 présente l'interface d'authentification en langue arabe, illustrant le support complet du mode RTL (Right-to-Left). On observe l'inversion automatique de l'interface : le champ de saisie de l'email et le bouton de connexion sont alignés à droite, conformément aux conventions de lecture arabe. Cette adaptation dynamique démontre la capacité du système à s'adapter aux préférences culturelles des utilisateurs."),
    ("IMG", "images/implementations_images/1.png", "Figure 4.1 : Interface d'authentification — Vue en langue Arabe (Mode RTL)"),
    ("P",  "La Figure 4.2 montre la même interface d'authentification en langue française, avec un alignement classique de gauche à droite (LTR). Cette comparaison met en évidence la flexibilité du système d'internationalisation qui permet une commutation instantanée entre les modes directionnels sans rechargement de page."),
    ("IMG", "images/implementations_images/2.png", "Figure 4.2 : Interface d'authentification — Vue en langue Française (Mode LTR)"),
    ("P",  "La Figure 4.3 illustre l'interface en langue anglaise, confirmant la cohérence du design à travers les trois langues supportées. L'interface maintient une structure identique quel que soit la langue, garantissant une expérience utilisateur homogène pour les utilisateurs internationaux."),
    ("IMG", "images/implementations_images/3.png", "Figure 4.3 : Interface d'authentification — Vue en langue Anglaise (Mode LTR)"),
    ("H4", "4.4.2 Tableau de Bord Opérationnel Central"),
    ("P",  "Une fois la session authentifiée, l'utilisateur est redirigé vers un tableau de bord analytique qui centralise les indicateurs opérationnels du laboratoire en temps réel. Ce module de pilotage se compose de trois zones fonctionnelles distinctes :"),
    ("LI", "<b>Indicateurs clés de performance (KPIs)</b> : Quatre cartes de synthèse affichent dynamiquement les métriques fondamentales du système : le nombre total d'utilisateurs actifs, l'effectif de spécialistes qualifiés disponibles, le catalogue des analyses configurées, et le volume total des demandes enregistrées."),
    ("LI", "<b>Suivi de l'avancement opérationnel</b> : Un bloc dédié récapitule la répartition des dossiers par statut (en attente, en cours de traitement, terminés), accompagné d'un panneau d'actions rapides facilitant la navigation administrative vers les modules de gestion."),
    ("LI", "<b>Journal d'activité récente</b> : Un tableau dynamique présente les dernières demandes enregistrées avec leur référence unique (REQ-YYYY-XXXXXX), l'identité du patient, le type d'examen prescrit et un badge de statut normalisé (PENDING, IN_PROGRESS, COMPLETED, VALIDATED)."),
    ("P",  "La Figure 4.4 présente le tableau de bord opérationnel en langue anglaise. On distingue clairement les quatre cartes KPI en haut de l'interface, suivies du panneau de suivi de l'avancement et du tableau des activités récentes. Cette disposition ergonomique permet aux administrateurs d'avoir une vue synthétique immédiate de l'activité du laboratoire."),
    ("IMG", "images/implementations_images/4.png", "Figure 4.4 : Tableau de bord opérationnel — Vue en langue Anglaise"),
    ("P",  "La Figure 4.5 montre le même tableau de bord en langue française, illustrant la traduction cohérente des éléments d'interface. Les métriques et les données restent identiques, démontrant la séparation efficace entre le contenu des données et leur présentation linguistique."),
    ("IMG", "images/implementations_images/5.png", "Figure 4.5 : Tableau de bord opérationnel — Vue en langue Française"),
    ("P",  "La Figure 4.6 illustre le tableau de bord en langue arabe, mettant en évidence l'inversion RTL de l'interface. Les colonnes du tableau d'activité sont inversées pour s'adapter à la lecture de droite à gauche, et tous les éléments d'interface sont repositionnés dynamiquement, confirmant la robustesse du système d'internationalisation."),
    ("IMG", "images/implementations_images/6.png", "Figure 4.6 : Tableau de bord opérationnel — Vue en langue Arabe (Inversion spatiale RTL)"),
    ("H4", "4.4.3 Gestion et Création des Demandes d'Analyses"),
    ("P",  "Ce module prend en charge le cycle de vie initial d'un acte biomédical, depuis l'admission administrative du patient jusqu'à la formalisation de la demande d'analyse dans le système. Il intègre une validation fonctionnelle des champs obligatoires et une classification automatique de la demande selon la catégorie biomédicale sélectionnée."),
    ("P",  "La Figure 4.7 présente le formulaire de création d'une nouvelle demande d'analyse médicale. Ce formulaire structuré permet de saisir les informations essentielles du patient, de sélectionner le type d'analyse requise et de spécifier la catégorie biomédicale. Les champs obligatoires sont clairement identifiés et une validation en temps réel empêche la soumission de formulaires incomplets."),
    ("IMG", "images/implementations_images/7.png", "Figure 4.7 : Formulaire de création d'une nouvelle demande d'analyse médicale"),
    ("H4", "4.4.4 Consultation Détaillée d'un Dossier Patient"),
    ("P",  "Cette interface constitue l'espace de travail principal pour le suivi unitaire d'un dossier médical. Elle est structurée en plusieurs blocs d'information complémentaires :"),
    ("LI", "<b>Fiche de synthèse</b> : Elle présente les données essentielles de la demande (numéro de dossier, statut courant, type d'analyse, catégorie médicale et coordonnées du patient), accompagnées d'un horodatage précis de chaque changement d'état."),
    ("LI", "<b>Génération et exportation documentaire</b> : Un bouton d'action dédié permet de déclencher la génération dynamique du compte-rendu médical officiel au format PDF, prêt à être remis au patient et archivé dans le système documentaire du laboratoire."),
    ("P",  "La Figure 4.8 montre la vue liste du suivi des demandes d'analyses médicales. Cette interface permet aux techniciens et spécialistes de visualiser l'ensemble des demandes en cours, triées par statut et par date. Les badges de couleur facilitent l'identification rapide des priorités et des dossiers nécessitant une intervention immédiate."),
    ("IMG", "images/implementations_images/8.png", "Figure 4.8 : Vue liste du suivi et de l'historique des demandes d'analyses médicales"),
    ("P",  "La Figure 4.9 illustre l'interface de consultation détaillée d'un dossier patient. On observe la fiche de synthèse en haut de l'écran, suivie des détails de l'analyse et du bouton d'exportation du compte-rendu PDF. Cette interface centralise toutes les informations nécessaires à la prise de décision médicale et à la validation des résultats."),
    ("IMG", "images/implementations_images/9.png", "Figure 4.9 : Interface de consultation détaillée d'un dossier et d'exportation du compte-rendu"),
    ("H4", "4.4.5 Module de Business Intelligence et d'Analyse de Performance"),
    ("P",  "Ce module offre une interface de pilotage stratégique hautement graphique, indispensable au contrôle qualité et à l'évaluation de la performance opérationnelle du laboratoire. Il se compose des éléments suivants :"),
    ("LI", "<b>Métriques de performance avancées</b> : Indicateurs tels que le taux de completion des demandes, le Délai Moyen de Traitement (TAT — Turnaround Time), le taux d'utilisation du personnel qualifié, le taux d'anomalies biologiques détectées et le score de satisfaction des usagers."),
    ("LI", "<b>Classement des performances individuelles</b> : Tableau de bord nominatif listant les spécialistes selon leur efficacité opérationnelle mesurée en temps réel (temps de traitement moyen, taux de qualité des validations, volume de dossiers traités)."),
    ("LI", "<b>Analyse des tendances diagnostiques</b> : Représentation graphique des examens les plus fréquemment prescrits (Glycémie à jeun, Numération Formule Sanguine, Bilan lipidique, etc.), facilitant la gestion prévisionnelle des stocks de réactifs et des consommables analytiques."),
    ("P",  "La Figure 4.10 présente le module de Business Intelligence avec ses statistiques de performance et l'analyse de la popularité des examens. Les graphiques permettent d'identifier rapidement les tendances diagnostiques et d'optimiser la gestion des ressources. Les métriques présentées incluent le taux de completion, le délai moyen de traitement et la répartition des types d'analyses."),
    ("IMG", "images/implementations_images/10.png", "Figure 4.10 : Module de Business Intelligence — Statistiques de performance et popularité des examens"),
    ("H4", "4.4.6 Panneau d'Administration et Gestion des Utilisateurs"),
    ("P",  "Accessible exclusivement aux comptes dotés du rôle ADMIN, ce module assure la gouvernance des habilitations et le cycle de vie des comptes utilisateurs du système. Il présente un tableau exhaustif du personnel du laboratoire, affichant pour chaque collaborateur : l'identité complète, l'adresse de messagerie professionnelle, le badge de rôle applicatif (ADMIN, SPECIALIST, TECHNICIAN, RECEPTIONIST), l'état d'activité du compte (Actif / Inactif) et la date d'enrôlement dans le système."),
    ("P",  "La Figure 4.11 montre le panneau d'administration et de gestion des comptes utilisateurs. Ce tableau centralisé permet aux administrateurs de visualiser l'ensemble du personnel, leurs rôles et l'état de leurs comptes. Les badges de couleur facilitent l'identification rapide des différents rôles et des comptes actifs ou inactifs."),
    ("IMG", "images/implementations_images/11.png", "Figure 4.11 : Panneau d'administration et de gestion des comptes utilisateurs"),
    ("P",  "La Figure 4.12 illustre le formulaire de création et d'attribution des droits d'accès pour un nouveau compte utilisateur. Ce formulaire permet de définir l'identité du nouvel utilisateur, son rôle dans le système et ses droits d'accès spécifiques. La validation des champs assure la cohérence des données avant la création du compte."),
    ("IMG", "images/implementations_images/12.png", "Figure 4.12 : Formulaire de création et d'attribution des droits d'accès d'un nouveau compte"),
    ("H4", "4.4.7 Portail Patient Dédié"),
    ("P",  "Dans une perspective d'autonomisation des patients et d'allègement des flux administratifs, SmartLab intègre un espace personnel sécurisé intitulé <i>« Mon Portail Santé »</i>. Ce portail est structuré en sous-onglets asynchrones, commutables sans rechargement de page, et identifiés par un badge d'en-tête persistant rappelant l'identifiant unique du patient connecté (PATIENT ID)."),
    ("H4", "4.4.7.1 Tableau de Bord Patient"),
    ("P",  "L'écran d'accueil personnalisé du portail présente un résumé de la situation médicale du patient : nombre d'analyses en cours, résultats récemment disponibles et prochains rendez-vous, organisés en zones visuelles distinctes pour une consultation rapide et intuitive."),
    ("P",  "La Figure 4.13 présente la page d'accueil personnalisée du Portail Patient. On observe le badge d'identifiant patient en haut de l'écran, suivi des cartes de synthèse montrant les analyses en cours et les résultats disponibles. Cette interface ergonomique permet aux patients d'accéder rapidement à leurs informations médicales essentielles."),
    ("IMG", "images/implementations_images/13.png", "Figure 4.13 : Page d'accueil personnalisée du Portail Patient (Mon Portail Santé)"),
    ("H4", "4.4.7.2 Module de Consultation des Résultats Biologiques"),
    ("P",  "Accessible via le deuxième onglet, cette interface permet au patient de consulter l'ensemble de ses résultats d'analyses validés et d'y exercer les actions d'exportation suivantes :"),
    ("NLI", "<b>Exportation PDF</b> : Déclenche la génération dynamique du compte-rendu officiel du laboratoire, formaté et prêt pour l'impression ou l'archivage numérique."),
    ("NLI", "<b>Exportation FHIR</b> : Permet d'extraire la structure du résultat au format JSON standardisé FHIR (Fast Healthcare Interoperability Resources), favorisant l'interopérabilité avec d'autres systèmes d'information de santé."),
    ("NLI", "<b>Partage sécurisé</b> : Ouvre un module d'envoi par courriel ou de génération d'un lien d'accès temporaire et sécurisé, permettant de transmettre directement le compte-rendu au médecin prescripteur."),
    ("P",  "La Figure 4.14 présente le module de consultation des résultats biologiques avec les options d'exportation. On observe la liste des résultats validés du patient, accompagnée des boutons d'action pour l'exportation PDF et FHIR. Cette interface permet aux patients d'accéder facilement à leurs résultats et de les partager avec leurs médecins prescripteurs selon les formats standards."),
    ("IMG", "images/implementations_images/14.png", "Figure 4.14 : Module de consultation des résultats biologiques avec options d'exportation (PDF / FHIR)"),
    ("H4", "4.4.7.3 Historique Médical Chronologique"),
    ("P",  "Le troisième volet du portail propose une représentation chronologique de l'ensemble du parcours de santé du patient sous forme de frise temporelle (Timeline). Chaque événement médical — demande, prélèvement, résultat, validation — est horodaté et présenté de manière séquentielle, offrant une vue longitudinale du suivi biologique du patient."),
    ("P",  "La Figure 4.15 illustre la frise chronologique du parcours de santé du patient. Cette représentation visuelle permet de visualiser l'évolution temporelle des analyses médicales, depuis la demande initiale jusqu'à la validation des résultats. Chaque événement est horodaté et classé chronologiquement, facilitant le suivi longitudinal de l'historique médical du patient."),
    ("IMG", "images/implementations_images/15.png", "Figure 4.15 : Frise chronologique du parcours de santé du patient"),
    ("H3", "4.5 Tests et Validation du Système"),
    ("P",  "La validation fonctionnelle et technique de SmartLab a été conduite selon une méthodologie de tests structurée, visant à garantir la conformité du système aux exigences spécifiées et sa robustesse opérationnelle en conditions réelles d'utilisation."),
    ("H4", "4.5.1 Stratégie de Tests Adoptée"),
    ("P",  "La démarche de validation s'est articulée autour de trois niveaux de tests complémentaires :"),
    ("NLI", "<b>Tests unitaires</b> : Validation des composants individuels du système (fonctions de calcul, règles de validation des formulaires, générateurs de PDF) afin d'assurer leur bon fonctionnement isolé."),
    ("NLI", "<b>Tests d'intégration</b> : Vérification de la cohérence des interactions entre les différents modules du système (authentification, gestion des demandes, notifications) et de l'intégrité des flux de données."),
    ("NLI", "<b>Tests fonctionnels</b> : Simulation de scénarios d'utilisation réels pour valider la conformité du système aux cas d'utilisation définis lors de la phase de modélisation."),
    ("H4", "4.5.2 Résultats des Tests"),
    ("P",  "L'exécution de la campagne de tests a permis de valider les points suivants :"),
    ("LI", "<b>Conformité fonctionnelle</b> : L'ensemble des cas d'utilisation identifiés a été validé avec succès, démontrant la capacité du système à répondre aux besoins métiers exprimés."),
    ("LI", "<b>Sécurité des données</b> : Les mécanismes de contrôle d'accès (RBAC) ont été testés et confirmés, garantissant que chaque utilisateur n'accède qu'aux ressources autorisées."),
    ("LI", "<b>Performance et stabilité</b> : Le système a démontré une stabilité satisfaisante sous charge, avec des temps de réponse conformes aux exigences d'usage d'un environnement médical."),
    ("LI", "<b>Compatibilité multilingue</b> : Les fonctionnalités d'internationalisation (arabe, français, anglais) et d'adaptation directionnelle (RTL/LTR) ont été validées sur l'ensemble des interfaces."),
    ("H3", "4.6 Conclusion du Chapitre"),
    ("P",  "La phase d'implémentation et de validation présentée dans ce chapitre a permis de concrétiser l'architecture logicielle conçue précédemment en un système opérationnel fonctionnel. Les tests menés ont confirmé la conformité de SmartLab aux exigences fonctionnelles et techniques, ainsi que sa capacité à répondre aux contraintes spécifiques du domaine médical en termes de sécurité, de fiabilité et d'ergonomie."),
    ("PB", ""),

    # ══════════════════════════════════════════════════════════
    # CONCLUSION ET PERSPECTIVES
    # ══════════════════════════════════════════════════════════
    ("H2", "Conclusion Générale"),
    ("H1", "Conclusion et Perspectives"),
    ("H3", "Bilan du Travail Réalisé"),
    ("P",  "Au terme de ce mémoire de fin d'études, l'objectif principal qui consistait à concevoir et développer une application web complète, modulaire et sécurisée pour la gestion des laboratoires d'analyses médicales — dénommée SmartLab — a été pleinement atteint. Ce projet représente une réponse concrète, techniquement fondée et fonctionnellement aboutie aux problématiques de centralisation, de traçabilité et d'optimisation des flux opérationnels identifiées dans la problématique de recherche."),
    ("P",  "Sur le plan fonctionnel, le système développé accompagne efficacement l'ensemble des acteurs du circuit analytique dans l'accomplissement de leurs missions : de l'accueil administratif des patients et la saisie des demandes par le personnel de réception, au traitement technique des échantillons par les techniciens, jusqu'à la validation clinique sécurisée par les biologistes. L'intégration d'un Portail Patient dédié constitue une avancée significative, offrant aux usagers un accès direct, transparent et autonome à leurs résultats biologiques, et renforçant la relation de confiance entre le laboratoire et ses patients."),
    ("P",  "Sur le plan technologique, la mise en œuvre de l'architecture retenue s'est révélée particulièrement adaptée aux contraintes du domaine :"),
    ("LI", "<b>Interface réactive et multilingue</b> : L'utilisation conjointe de React et Next.js a permis de concevoir une application fluide, intégrant nativement le support de trois langues (Arabe, Français, Anglais) avec une adaptation automatique des interfaces aux modes directionnels RTL et LTR."),
    ("LI", "<b>Fiabilité et intégrité des données</b> : L'association de l'ORM Prisma et du SGBD PostgreSQL garantit une gestion rigoureuse des données médicales, assurant l'intégrité référentielle indispensable à la manipulation sécurisée d'informations de santé à caractère sensible."),
    ("LI", "<b>Interopérabilité et aide à la décision</b> : L'implémentation du module d'analyse des anomalies (anomalyScore) et l'ouverture vers le standard international HL7/FHIR démontrent la capacité de SmartLab à s'intégrer dans un écosystème de santé numérique interconnecté."),
    ("P",  "Sur le plan académique et professionnel, ce projet a constitué une opportunité d'apprentissage exceptionnelle, permettant de mettre en pratique et de consolider les compétences acquises en ingénierie logicielle — de l'analyse des exigences à la modélisation UML — tout en se confrontant aux problématiques réelles de la sécurité des systèmes d'information de santé."),
    ("H3", "Perspectives d'Évolution"),
    ("P",  "Bien que pleinement fonctionnelle et conforme au cahier des charges initial, SmartLab présente plusieurs axes d'amélioration susceptibles d'enrichir ses capacités pour un déploiement à plus grande échelle :"),
    ("NLI", "<b>Interopérabilité et connexion aux automates analytiques</b> : L'intégration de protocoles standards de l'informatique médicale (HL7 v2, ASTM E1394) permettrait à SmartLab de communiquer directement avec les automates de prélèvement et d'analyse, éliminant les risques inhérents à la saisie manuelle des données brutes."),
    ("NLI", "<b>Enrichissement des modèles d'Intelligence Artificielle</b> : L'entraînement des algorithmes de détection d'anomalies sur des jeux de données biologiques réels et labellisés permettrait d'affiner substantiellement la précision des signalements de valeurs critiques et de développer des fonctionnalités d'aide à l'interprétation diagnostique."),
    ("NLI", "<b>Développement d'une application mobile native</b> : La conception d'une application mobile dédiée au Portail Patient (iOS / Android) améliorerait l'accessibilité aux résultats et permettrait la mise en place d'un système de notifications push en temps réel, réduisant encore davantage les délais de communication médecin-patient."),
    ("P",  "En définitive, SmartLab pose les fondements d'un écosystème numérique de santé performant et évolutif, capable d'accompagner avec succès la transformation digitale des laboratoires d'analyses médicales et de contribuer à l'amélioration de la qualité des soins de demain."),
    ("PB", ""),

    # ── Bibliographie ──────────────────────────────────────────
    ("H1", "Bibliographie"),
    ("P", "Ouvrages et Ressources Académiques"),
    ("NLI", "Booch, G., Rumbaugh, J., & Jacobson, I. (2005). <i>The Unified Modeling Language User Guide</i> (2nd ed.). Addison-Wesley Professional."),
    ("NLI", "Fowler, M. (2002). <i>Patterns of Enterprise Application Architecture</i>. Addison-Wesley Professional."),
    ("NLI", "Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1994). <i>Design Patterns: Elements of Reusable Object-Oriented Software</i>. Addison-Wesley Professional."),
    ("NLI", "Pressman, R. S., & Maxim, B. R. (2020). <i>Software Engineering: A Practitioner's Approach</i> (9th ed.). McGraw-Hill Education."),
    ("P", "Articles et Publications Scientifiques"),
    ("NLI", "Bender, D., & Sartipi, K. (2013). HL7 FHIR: An Agile and RESTful approach to healthcare information exchange. <i>Proceedings of the 26th IEEE International Symposium on Computer-Based Medical Systems (CBMS)</i>, 326-331."),
    ("NLI", "Mandl, K. D., Kohane, I. S., & Brandt, C. A. (1998). Electronic patient-physician communication and improved care: A review. <i>Canadian Medical Association Journal</i>, 159(11), 1373-1378."),
    ("NLI", "Shortliffe, E. H., & Cimino, J. J. (Eds.). (2014). <i>Biomedical Informatics: Computer Applications in Health Care and Biomedicine</i> (4th ed.). Springer."),
    ("P", "Documentation Technique et Normes"),
    ("NLI", "HL7 International. (2023). <i>Fast Healthcare Interoperability Resources (FHIR) Release 5</i>. Récupéré de https://hl7.org/fhir/"),
    ("NLI", "ISO/IEC 27001:2013. (2013). <i>Information technology — Security techniques — Information security management systems — Requirements</i>. International Organization for Standardization."),
    ("NLI", "PostgreSQL Global Development Group. (2024). <i>PostgreSQL 16 Documentation</i>. Récupéré de https://www.postgresql.org/docs/"),
    ("P", "Ressources Web et Frameworks"),
    ("NLI", "Docker Inc. (2024). <i>Docker Documentation: Build, share, run, and verify applications anywhere</i>. Récupéré de https://docs.docker.com/"),
    ("NLI", "Next.js Team. (2024). <i>Next.js Documentation: The React Framework for the Web</i>. Vercel Inc. Récupéré de https://nextjs.org/docs"),
    ("NLI", "Prisma Data. (2024). <i>Prisma ORM Documentation: Next-generation Database Toolkit</i>. Récupéré de https://www.prisma.io/docs"),
    ("NLI", "Microsoft. (2024). <i>TypeScript Documentation</i>. Récupéré de https://www.typescriptlang.org/docs/"),
    ("NLI", "Vercel Inc. (2024). <i>React Documentation: A JavaScript Library for Building User Interfaces</i>. Récupéré de https://react.dev/"),
]


# ── Table of Contents ──────────────────────────────────────────
# Create a mapping of headings to estimated page numbers
heading_pages = {}

def calculate_toc_pages():
    """Estimate page numbers for each heading based on elements_list"""
    page_num = 2  # Start after cover page
    lines_per_page = 35  # Approximate lines that fit on a page
    current_lines = 0
    
    for item in elements_list:
        if item[0] == "PB":
            page_num += 1
            current_lines = 0
        elif item[0] == "H1":
            if current_lines > 20:  # If we're far down the page, next heading goes to new page
                page_num += 1
                current_lines = 0
            heading_pages[item[1]] = page_num
            current_lines += 2
        elif item[0] == "H2":
            if current_lines > 20:
                page_num += 1
                current_lines = 0
            heading_pages[item[1]] = page_num
            current_lines += 2
        elif item[0] == "H3":
            if current_lines > 30:
                page_num += 1
                current_lines = 0
            heading_pages[item[1]] = page_num
            current_lines += 1
        else:
            current_lines += 1
            if current_lines >= lines_per_page:
                page_num += 1
                current_lines = 0

# Manual TOC structure adapted from provided script
TOC_ENTRIES = [
    ("DÉDICACE",                                          "1",  0),
    ("REMERCIEMENTS",                                     "2",  0),
    ("TABLE DES MATIÈRES",                                "3",  0),
    ("LISTE DES FIGURES",                                 "4",  0),
    ("INTRODUCTION GÉNÉRALE",                             "5",  0),
    ("CHAPITRE I — INTRODUCTION GÉNÉRALE",                "5",  1),
    ("1. Introduction",                                   "5",  2),
    ("1.1 Contexte Général et Justification de la Recherche", "5", 2),
    ("1.2 Problématique de la Recherche",                "6",  2),
    ("1.3 Objectifs de la Recherche",                    "7",  2),
    ("CHAPITRE II — ANALYSE ET MODÉLISATION DU SYSTÈME",  "8",  1),
    ("2. Conception et Modélisation",                    "8",  2),
    ("2.1 Introduction à la Modélisation",                "8",  2),
    ("2.2 Modélisation Fonctionnelle : Diagramme de Cas d'Utilisation", "8", 2),
    ("2.3 Modélisation Structurelle : Diagramme de Classes", "9", 2),
    ("2.4 Architecture Globale de la Solution",          "10", 2),
    ("2.5 Conclusion du Chapitre",                       "11", 2),
    ("CHAPITRE III — ENVIRONNEMENT TECHNOLOGIQUE",        "12", 1),
    ("3. Choix Technologiques et Architecture",           "12",  2),
    ("3.1 Introduction",                                 "12", 2),
    ("3.2 Framework Applicatif (Next.js / React)",        "12", 2),
    ("3.3 Langage de Programmation (TypeScript)",         "13", 2),
    ("3.4 Couche d'Accès aux Données (Prisma ORM)",      "13", 2),
    ("3.5 Système de Gestion de Base de Données (PostgreSQL)", "14", 2),
    ("3.6 Conteneurisation et Déploiement (Docker)",     "14", 2),
    ("3.7 Bibliothèques Auxiliaires",                    "15", 2),
    ("CHAPITRE IV — IMPLÉMENTATION ET VALIDATION DU SYSTÈME", "16", 1),
    ("4. Implémentation et Validation du Système",        "16", 2),
    ("4.1 Introduction à la Phase de Réalisation",         "16", 2),
    ("4.2 Architecture Globale de la Solution",           "17", 2),
    ("4.3 Internationalisation et Localisation (i18n)",    "17", 2),
    ("4.4 Présentation des Interfaces Fonctionnelles",    "18", 2),
    ("4.4.1 Panneau d'Administration et Gestion des Sites", "18", 2),
    ("4.4.2 Module de Gestion des Demandes d'Analyses",  "19", 2),
    ("4.4.3 Module de Traitement et Validation des Résultats", "19", 2),
    ("4.4.4 Module de Business Intelligence et Statistiques", "20", 2),
    ("4.4.5 Panneau d'Administration et Gestion des Utilisateurs", "20", 2),
    ("4.4.6 Portail Patient Dédié",                      "21", 2),
    ("4.4.6.1 Tableau de Bord Patient",                  "21", 2),
    ("4.4.6.2 Module de Consultation des Résultats Biologiques", "21", 2),
    ("4.4.6.3 Historique Médical Chronologique",         "22", 2),
    ("4.5 Tests et Validation du Système",                "22", 2),
    ("4.5.1 Stratégie de Tests Adoptée",                  "22", 2),
    ("4.5.2 Résultats des Tests",                        "23", 2),
    ("4.6 Conclusion du Chapitre",                       "23", 2),
    ("CONCLUSION GÉNÉRALE",                               "24", 0),
    ("BIBLIOGRAPHIE",                                    "25", 0),
]

def make_toc():
    t = [("TOC_H", "Table des Matières")]
    for label, page_str, level in TOC_ENTRIES:
        if level == 0:
            t.append(("TOC_CH", label, page_str))
        elif level == 1:
            t.append(("TOC_S1", label, page_str))
        elif level == 2:
            t.append(("TOC_S2", label, page_str))
    return t


def make_lof():
    t = [("TOC_H", "Liste des Figures")]
    for item in elements_list:
        if item[0] == "IMG":
            t.append(("TOC_S2", item[2]))
    return t


# ── Build Story ────────────────────────────────────────────────
final_story = []
final_story.append(PageBreak())  # Ensure TOC starts on page 2 after cover

# Custom TOC flowable with dotted leaders (from provided script)
from reportlab.platypus import Flowable

INDENT = {0: 0, 1: 0, 2: 0.8*cm}
PAGE_COL_W = 1.2 * cm

class DottedToCRow(Flowable):
    """A single ToC row rendered with canvas dotted leaders."""
    def __init__(self, label, page_str, level, row_width):
        super().__init__()
        self.label    = label
        self.page_str = page_str
        self.level    = level
        self.width    = row_width
        self.indent   = INDENT[level]
        # row height
        self.height   = 18 if level == 2 else (22 if level == 0 else 20)

    def draw(self):
        c = self.canv
        w = self.width
        indent = float(self.indent)
        lv = self.level
        y_base = 4  # baseline from bottom of flowable

        # Font settings per level
        if lv == 2:
            font_name = 'TimesNewRoman'
            font_size = 10
            txt_color = BODY_TEXT
        else:
            font_name = 'TimesNewRoman-Bold'
            font_size = 11
            txt_color = BODY_TEXT

        c.setFont(font_name, font_size)
        c.setFillColor(txt_color)

        # Draw label (uppercase for level 0)
        label_text = self.label.upper() if lv == 0 else self.label
        c.drawString(indent, y_base, label_text)
        label_w = c.stringWidth(label_text, font_name, font_size)

        # Draw page number (right-aligned)
        page_w = c.stringWidth(self.page_str, font_name, font_size)
        page_x = w - page_w
        c.drawString(page_x, y_base, self.page_str)

        # Draw dotted leader between label end and page number
        dot = '.'
        dot_w = c.stringWidth(dot, 'TimesNewRoman', 9)
        c.setFont('TimesNewRoman', 9)
        c.setFillColor(colors.HexColor('#555555'))
        dot_y = y_base - 1  # slight offset for size 9 vs larger text
        x = indent + label_w + 4
        right_edge = page_x - 4
        while x + dot_w <= right_edge:
            c.drawString(x, dot_y, dot)
            x += dot_w + 1.5

def build_toc_flowables(avail_width):
    """Return the list of flowables that make up the Table des Matières."""
    flowables = []
    for (label, page_str, level) in TOC_ENTRIES:
        flowables.append(Spacer(1, 2 if level == 2 else 4))
        flowables.append(DottedToCRow(label, page_str, level, avail_width))
    return flowables

for typ, txt, *page_info in make_toc():
    if typ == "TOC_H":
        final_story.append(Paragraph(txt, styles['TOCHeading']))
        final_story.append(HRFlowable(width="100%", thickness=1.5, color=ROYAL, spaceAfter=10))
        final_story.append(Spacer(1, 0.3*cm))

avail = A4[0] - 2.5*cm - 2.5*cm
for row in build_toc_flowables(avail):
    final_story.append(row)
final_story.append(PageBreak())

for typ, txt, *page_info in make_lof():
    if typ == "TOC_H":
        final_story.append(Paragraph(txt, styles['TOCHeading']))
        final_story.append(HRFlowable(width="100%", thickness=1.5, color=ROYAL, spaceAfter=10))
        final_story.append(Spacer(1, 0.3*cm))
    else:
        final_story.append(Paragraph(f"• {txt}", styles['TOCSection']))
final_story.append(PageBreak())

list_items  = []
nlist_items = []


def flush_lists():
    global list_items, nlist_items
    if list_items:
        final_story.append(ListFlowable(list_items, bulletType='bullet', start='•',
                                        leftIndent=18, bulletFontName='TimesNewRoman',
                                        bulletFontSize=10, bulletColor=ROYAL))
        list_items = []
    if nlist_items:
        final_story.append(ListFlowable(nlist_items, bulletType='1', leftIndent=18,
                                        bulletFontName='TimesNewRoman-Bold',
                                        bulletFontSize=10, bulletColor=STEEL))
        nlist_items = []


for item in elements_list:
    typ = item[0]

    if typ not in ("LI", "NLI"):
        flush_lists()

    if typ == "H1":
        final_story.append(Spacer(1, 0.3*cm))
        final_story.append(Paragraph(item[1], styles['Heading1Custom']))
        final_story.append(HRFlowable(width="100%", thickness=2, color=ROYAL, spaceAfter=6))

    elif typ == "H2":
        final_story.append(Spacer(1, 0.4*cm))
        # Chapter banner
        t = Table(
            [[Paragraph(item[1], ParagraphStyle('CH2tmp', fontName='TimesNewRoman-Bold',
                                                 fontSize=15, textColor=colors.white,
                                                 leading=19, alignment=TA_LEFT))]],
            colWidths=[doc.width],
        )
        t.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), NAVY),
            ('TOPPADDING',    (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING',   (0,0), (-1,-1), 12),
            ('RIGHTPADDING',  (0,0), (-1,-1), 12),
            ('ROUNDEDCORNERS', [4]),
        ]))
        final_story.append(t)
        final_story.append(Spacer(1, 0.3*cm))

    elif typ == "H3":
        final_story.append(Spacer(1, 0.2*cm))
        final_story.append(Paragraph(item[1], styles['Heading3Custom']))
        final_story.append(HRFlowable(width="60%", thickness=0.8, color=RULE, spaceAfter=4))

    elif typ == "H4":
        final_story.append(Paragraph(item[1], styles['Heading4Custom']))

    elif typ == "P":
        final_story.append(Paragraph(item[1], styles['Justify']))
        final_story.append(Spacer(1, 0.3*cm))

    elif typ == "LI":
        list_items.append(ListItem(Paragraph(item[1], styles['Justify']), spaceAfter=5, leftIndent=12))

    elif typ == "NLI":
        nlist_items.append(ListItem(Paragraph(item[1], styles['Justify']), spaceAfter=5, leftIndent=12))

    elif typ == "PB":
        final_story.append(PageBreak())

    elif typ == "IMG":
        path    = item[1]
        caption = item[2]
        flush_lists()
        final_story.append(Spacer(1, 0.3*cm))
        if os.path.exists(path):
            # Make class and use case diagrams much larger for better readability as requested by second examiner
            if 'diag_class.png' in path:
                img = Image(path, width=19*cm, height=15*cm, kind='proportional')
            elif 'use_case' in path:
                img = Image(path, width=18*cm, height=13*cm, kind='proportional')
            elif 'TechStack' in path:
                # Reduce technology logo sizes to take less page space
                img = Image(path, width=4*cm, height=4*cm, kind='proportional')
            elif 'architecture_diagram' in path:
                img = Image(path, width=25*cm, height=15*cm, kind='proportional')
            else:
                img = Image(path, width=16*cm, height=11*cm, kind='proportional')
            # Centre the image in a borderless table
            img_table = Table([[img]], colWidths=[doc.width])
            img_table.setStyle(TableStyle([
                ('ALIGN',  (0,0), (-1,-1), 'CENTER'),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ]))
            final_story.append(img_table)
        else:
            placeholder = Table(
                [[f'[Image non trouvée]\n{path}']],
                colWidths=[14*cm], rowHeights=[5*cm],
            )
            placeholder.setStyle(TableStyle([
                ('ALIGN',       (0,0), (-1,-1), 'CENTER'),
                ('VALIGN',      (0,0), (-1,-1), 'MIDDLE'),
                ('FONTNAME',    (0,0), (-1,-1), 'TimesNewRoman-Italic'),
                ('FONTSIZE',    (0,0), (-1,-1), 9),
                ('TEXTCOLOR',   (0,0), (-1,-1), MUTED),
                ('BOX',         (0,0), (-1,-1), 0.5, RULE),
                ('BACKGROUND',  (0,0), (-1,-1), LIGHT),
            ]))
            final_story.append(placeholder)
        final_story.append(Spacer(1, 0.3*cm))
        final_story.append(Paragraph(f"<i>{caption}</i>", styles['ImageCaption']))
        final_story.append(Spacer(1, 0.6*cm))

    elif typ in ("TOC", "LOF"):
        pass

flush_lists()

# ── Page Templates ─────────────────────────────────────────────
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='normal')
cover_template  = PageTemplate(id='Cover', frames=frame, onPage=draw_cover)
normal_template = PageTemplate(id='Later', frames=frame, onPage=later_pages)

doc.addPageTemplates([cover_template, normal_template])
final_story.insert(1, reportlab.platypus.NextPageTemplate('Later'))

try:
    doc.build(final_story)
    print("PDF generated successfully: MOHAMED_WEIS_PFE_RAPPORT_REPORTLAB.pdf")
except Exception as e:
    import traceback
    traceback.print_exc()
