from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle, ListFlowable, ListItem, PageTemplate, Frame
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import arabic_reshaper
from bidi.algorithm import get_display
import os
import reportlab

pdfmetrics.registerFont(TTFont('Arabic', '/usr/share/fonts/truetype/noto/NotoNaskhArabic-Regular.ttf'))

def draw_cover(canvas, doc):
    canvas.saveState()
    
    canvas.setFont("Helvetica-Bold", 10)
    canvas.drawString(2 * cm, A4[1] - 1.8 * cm, "République Islamique de Mauritanie")
    canvas.setFont("Helvetica-Oblique", 9)
    canvas.drawString(2 * cm, A4[1] - 2.3 * cm, "Honneur – Fraternité – Justice")
    canvas.setFont("Helvetica-Bold", 10)
    canvas.drawString(2 * cm, A4[1] - 2.9 * cm, "Ministère de l'Enseignement Supérieur")
    canvas.drawString(2 * cm, A4[1] - 3.4 * cm, "et de la Recherche Scientifique")
    
    def render_arabic(text):
        return get_display(arabic_reshaper.reshape(text))
    
    canvas.setFont("Arabic", 10)
    canvas.drawRightString(A4[0] - 2 * cm, A4[1] - 1.8 * cm, render_arabic("الجمهورية الإسلامية الموريتانية"))
    canvas.drawRightString(A4[0] - 2 * cm, A4[1] - 2.3 * cm, render_arabic("شرف إخاء عدل"))
    canvas.drawRightString(A4[0] - 2 * cm, A4[1] - 2.9 * cm, render_arabic("وزارة التعليم العالي والبحث العلمي"))
    
    canvas.line(2 * cm, A4[1] - 3.8 * cm, A4[0] - 2 * cm, A4[1] - 3.8 * cm)
    
    if os.path.exists("images/LIU-logo.jpg"):
        canvas.drawImage("images/LIU-logo.jpg", A4[0]/2 - 2.5*cm, A4[1] - 9*cm, width=5*cm, height=5*cm, preserveAspectRatio=True)
    
    canvas.setFont("Arabic", 14)
    canvas.drawCentredString(A4[0]/2, A4[1] - 10.2 * cm, render_arabic("الجامعة اللبنانية الدولية"))
    canvas.setFont("Helvetica-Bold", 14)
    canvas.drawCentredString(A4[0]/2, A4[1] - 10.9 * cm, "Université Libanaise Internationale")
    
    canvas.setFont("Arabic", 12)
    canvas.drawCentredString(A4[0]/2, A4[1] - 11.8 * cm, render_arabic("كلية العلوم والفنون"))
    canvas.setFont("Helvetica", 12)
    canvas.drawCentredString(A4[0]/2, A4[1] - 12.3 * cm, "Faculté des Sciences et des Arts")
    
    canvas.line(2 * cm, A4[1] - 13.2 * cm, A4[0] - 2 * cm, A4[1] - 13.2 * cm)
    
    canvas.setFont("Helvetica", 12)
    canvas.drawCentredString(A4[0]/2, A4[1] - 14.1 * cm, "Mémoire de Fin d'Études")
    canvas.drawCentredString(A4[0]/2, A4[1] - 14.7 * cm, "En vue de l'obtention du Diplôme de Licence en Informatique")
    
    canvas.line(2 * cm, A4[1] - 15.5 * cm, A4[0] - 2 * cm, A4[1] - 15.5 * cm)
    
    canvas.setFont("Helvetica-Bold", 22)
    canvas.drawCentredString(A4[0]/2, A4[1] - 17.2 * cm, "Conception et développement")
    canvas.drawCentredString(A4[0]/2, A4[1] - 18.2 * cm, "d'une application pour la gestion")
    canvas.drawCentredString(A4[0]/2, A4[1] - 19.2 * cm, "des laboratoires")
    
    canvas.line(2 * cm, A4[1] - 20.3 * cm, A4[0] - 2 * cm, A4[1] - 20.3 * cm)
    
    canvas.setFont("Helvetica", 11)
    canvas.drawString(3 * cm, A4[1] - 21.5 * cm, "Réalisé par :")
    canvas.setFont("Helvetica-Bold", 12)
    canvas.drawString(3 * cm, A4[1] - 22.2 * cm, "Mohamed Sidi Ely Weiss")
    canvas.setFont("Helvetica", 11)
    canvas.drawString(3 * cm, A4[1] - 22.9 * cm, "N° Étudiant : 12230086")
    
    canvas.setStrokeColorRGB(0.5, 0.5, 0.5)
    canvas.line(A4[0]/2, A4[1] - 21 * cm, A4[0]/2, A4[1] - 23.5 * cm)
    
    canvas.setFont("Helvetica", 11)
    canvas.drawString(A4[0]/2 + 2 * cm, A4[1] - 21.5 * cm, "Encadré par :")
    canvas.setFont("Helvetica-Bold", 12)
    canvas.drawString(A4[0]/2 + 2 * cm, A4[1] - 22.2 * cm, "Dr. Ahmed Mohameden")
    canvas.setFont("Helvetica", 11)
    canvas.drawString(A4[0]/2 + 2 * cm, A4[1] - 22.9 * cm, "Lebanese International University")
    
    canvas.setFont("Helvetica-Bold", 12)
    canvas.drawCentredString(A4[0]/2, 2.8 * cm, "Année Universitaire 2025/2026")
    canvas.setFont("Helvetica", 11)
    canvas.drawCentredString(A4[0]/2, 2.2 * cm, "Nouakchott – Mauritanie")
    
    canvas.restoreState()

def later_pages(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 9)
    canvas.drawCentredString(A4[0]/2, 1.5 * cm, str(doc.page))
    canvas.restoreState()

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='Justify', alignment=TA_JUSTIFY, fontName='Helvetica', fontSize=12, leading=16))
styles.add(ParagraphStyle(name='Heading1Custom', fontName='Helvetica-Bold', fontSize=18, leading=22, spaceAfter=14))
styles.add(ParagraphStyle(name='Heading2Custom', fontName='Helvetica-Bold', fontSize=16, leading=20, spaceAfter=12))
styles.add(ParagraphStyle(name='Heading3Custom', fontName='Helvetica-Bold', fontSize=14, leading=18, spaceAfter=10))
styles.add(ParagraphStyle(name='Heading4Custom', fontName='Helvetica-Bold', fontSize=12, leading=16, spaceAfter=8))
styles.add(ParagraphStyle(name='ImageCaption', alignment=TA_CENTER, fontName='Helvetica-Oblique', fontSize=10, spaceAfter=14))
styles.add(ParagraphStyle(name='TOCHeading', fontName='Helvetica-Bold', fontSize=16, leading=20, spaceAfter=10, alignment=TA_CENTER))

doc = SimpleDocTemplate("MOHAMED_WEIS_PFE_RAPPORT_REPORTLAB.pdf", pagesize=A4, rightMargin=2.5*cm, leftMargin=2.5*cm, topMargin=2.5*cm, bottomMargin=2.5*cm)

elements_list = [
    ("H1", "Dédicaces"),
    ("P", "Avec l’expression de notre profonde gratitude, nous dédions ce modeste travail à :"),
    ("LI", "Nos parents se sont battus pour notre réussite à travers leurs orientations, leurs sacrifices matériels et moraux. Qu’ils voient ici le résultat manifeste de leurs longues années de labeur"),
    ("LI", "Nos frères et sœurs qui nous ont montrés l’exemple de courage et de persévérance"),
    ("LI", "Nos enseignants qui nous ont encadrés avec toute la compétence et la sagesse qu’il faut"),
    ("LI", "Nos amis, nos connaissances et toute personne ayant contribué de près ou de loin à la réalisation de ce travail."),
    ("PB", ""),
    ("H1", "Remerciements"),
    ("LI", "Certes, la réalisation du présent travail n’est pas le fruit d’efforts personnels, par contre, celui d’efforts collectifs inlassables. Nous tenons donc à remercier vivement toute personne ayant participé à l’élaboration de ce mémoire de Licence notamment notre encadrant Dr Ahmed Mohameden qui nous a partagé généreusement des connaissances indispensables à la réalisation de ce projet."),
    ("LI", "Mes professeurs qui m’ont enseigné tout au long de mon parcours méritent également ma gratitude pour leur enseignement, leurs conseils avisés et leur passion pour transmettre le savoir. Leur expertise et leur engagement ont grandement contribué à mon développement intellectuel et professionnel."),
    ("LI", "Enfin, je souhaite exprimer ma gratitude envers tous ceux qui ont participé de près ou de loin à ce travail, qu'il s'agisse de répondre à mes questionnaires, de partager leurs connaissances ou de m'apporter leur soutien technique."),
    ("PB", ""),
    ("TOC", ""),
    ("PB", ""),
    ("LOF", ""),
    ("PB", ""),
    ("H2", "Chapitre 1"),
    ("H1", "1. INTRODUCTION"),
    ("H3", "1. Contexte Général et Justification du Projet"),
    ("P", "La prestation des services de santé a considérablement évolué au cours des dernières décennies, portée par les avancées des technologies de l'information et de la communication. Les systèmes traditionnels de planification des rendez-vous, basés sur le papier, ne peuvent plus répondre à la demande croissante d’un accès rapide et efficace aux soins médicaux. Les patients font souvent face à de longs délais d'attente au téléphone, à des erreurs de saisie dans les registres de rendez-vous et à une visibilité limitée sur la disponibilité des prestataires. Parallèlement, les professionnels de santé rencontrent des difficultés liées à la surréservation, aux annulations de dernière minute et à une communication fragmentée entre le personnel administratif et les cliniciens."),
    ("P", "Les systèmes numériques de gestion des rendez-vous constituent une solution prometteuse à ces problèmes. En exploitant les plateformes web et mobiles, ces systèmes permettent aux patients de demander, modifier et annuler des rendez-vous en temps réel, tout en fournissant aux administrateurs des tableaux de bord intuitifs pour surveiller les plannings, allouer les ressources et envoyer des notifications. Dans des environnements à ressources limitées, comme les cliniques rurales ou les hôpitaux urbains surchargés, un système de rendez-vous en ligne robuste peut réduire la charge administrative, diminuer les taux d'absentéisme et améliorer la satisfaction générale des patients."),
    ("P", "De plus, la pandémie de COVID-19 a accéléré l'adoption de la télésanté et du triage à distance, mettant en évidence le besoin d'outils de planification flexibles intégrant les consultations physiques et virtuelles. Un système de rendez-vous efficace doit donc prendre en charge des canaux multiples, appliquer les protocoles de distanciation sociale et envoyer des rappels ponctuels par e-mail ou SMS. Ces fonctionnalités augmentent non seulement l'efficacité opérationnelle, mais contribuent également à de meilleurs résultats de santé en garantissant que les patients reçoivent les soins au bon moment et au bon endroit."),
    ("H3", "2. Problématiques"),
    ("P", "La gestion quotidienne d'un laboratoire d'analyses médicales est une tâche d'une grande complexité qui exige une rigueur absolue. L'absence d'un outil informatique intégré et adapté engendre une multitude de défis managériaux et techniques que l'on peut regrouper sous plusieurs axes critiques :"),
    ("LI", "La dispersion et la vulnérabilité des données : Les informations relatives aux patients, aux demandes d’analyses et aux résultats sont souvent consignées sur des supports physiques ou des fichiers locaux isolés. Cette fragmentation complique l'accès instantané aux historiques médicaux et augmente le risque de perte, de doublons ou de falsification des données."),
    ("LI", "La complexité de la gestion des flux opérationnels : Le suivi de l'état d'une analyse (en attente, en cours de traitement, validée) s'avère fastidieux lorsqu'il est géré manuellement. L'attribution des tâches aux différents spécialistes disponibles ne répond souvent à aucun algorithme d'optimisation, ce qui peut saturer certains postes de travail tout en laissant d'autres sous-exploités."),
    ("LI", "Les failles potentielles de sécurité et de confidentialité : Les données de santé sont des données hautement sensibles. En l'absence d'une gestion stricte des droits d'accès basée sur des rôles précis (RBAC - Role-Based Access Control), la confidentialité des patients peut être compromise, ne répondant pas ainsi aux normes de sécurité internationales et éthiques en vigueur."),
    ("LI", "Le déficit de communication avec l'écosystème externe : Les patients et les médecins prescripteurs subissent souvent de longs délais d'attente, contraints de se déplacer physiquement ou de multiplier les appels téléphoniques pour s'enquérir de la disponibilité des résultats, faute d'un système de notification automatisé et sécurisé."),
    ("P", "Face à ces constats, une question fondamentale se pose : Comment concevoir et développer une architecture logicielle web qui soit à la fois robuste, sécurisée et ergonomique, capable de centraliser l’administration d’un laboratoire, d’automatiser le suivi des analyses biomédicales et d’offrir une communication fluide et sécurisée entre les professionnels de santé et les patients ?"),
    ("H3", "3. Objectifs du Projet"),
    ("P", "Pour répondre à la problématique énoncée, ce projet se fixe pour objectif principal la mise en place d'une application web modulaire et évolutive. Pour y parvenir, les objectifs spécifiques suivants ont été définis et structurés au sein de l'application :"),
    ("H4", "A. Centralisation et Pilotage en Temps Réel (Dashboard)"),
    ("P", "Il s'agit de concevoir un tableau de bord analytique dynamique destiné aux administrateurs et aux chefs de laboratoire. Cet outil doit consolider visuellement les indicateurs clés de performance (KPIs) en temps réel, tels que le volume d'analyses en cours, le taux d'occupation des spécialistes et le nombre de résultats en attente de validation, permettant ainsi une prise de décision rapide et éclairée."),
    ("H4", "B. Gestion Sécurisée des Utilisateurs et Accessibilité"),
    ("P", "L'objectif est d'implémenter un système d'authentification et d'autorisation robuste. L'application doit segmenter précisément les privilèges selon le profil de l'utilisateur (Administrateurs, Spécialistes, Techniciens de laboratoire, Secrétaires). Chaque acteur ne doit avoir accès qu'aux fonctionnalités et aux données strictement nécessaires à l'accomplissement de sa mission, garantissant ainsi l'intégrité du système."),
    ("H4", "C. Modélisation Multi-site des Informations du Laboratoire"),
    ("P", "L'application doit of rir une flexibilité structurelle permettant d'enregistrer et de mettre à jour non seulement les informations générales d’un site unique (contacts, horaires, localisation), mais aussi de gérer une configuration multi-sites si le laboratoire possède plusieurs filiales ou points de collecte secondaires."),
    ("H4", "D. Optimisation des Ressources Humaines (Gestion des Spécialistes)"),
    ("P", "Le système doit permettre de cartographier les compétences spécifiques des biologistes et techniciens (hématologie, microbiologie, immunologie, etc.) ainsi que leurs plannings de disponibilité. Un module d'affectation intelligente doit faciliter l'attribution des requêtes d'analyses aux spécialistes les plus qualifiés."),
    ("H4", "E. Cycle de Vie des Analyses et Notification Intelligente"),
    ("P", "L'objectif technique majeur réside dans la numérisation complète du parcours d'une analyse médicale :"),
    ("NLI", "Enregistrement de la demande et classification thématique."),
    ("NLI", "Suivi d'état transparent à chaque étape du processus (Prélèvement -> Traitement -> Validation)."),
    ("NLI", "Génération automatisée et sécurisée de rapports au format PDF."),
    ("NLI", "Déploiement d'un module de notification (par e-mail ou SMS) pour alerter instantanément les patients et les médecins de la disponibilité des résultats, réduisant ainsi drastiquement les délais d'attente."),
    ("PB", ""),
    ("H2", "Chapitre 2"),
    ("H1", "2. CONCEPTION"),
    ("H3", "1. Introduction"),
    ("P", "La phase de conception constitue une étape pivot dans le cycle de développement d'un logiciel. Elle fait le lien entre les exigences fonctionnelles exprimées dans le cahier des charges et l'implémentation technique finale. L’objectif de ce chapitre est de modéliser l’architecture logique et structurelle de notre application de gestion de laboratoire à l’aide du langage standardisé UML (Unified Modeling Language). Nous y détaillerons l'aspect fonctionnel à travers les diagrammes de cas d'utilisation, l'aspect structurel via le diagramme de classes, et l'aspect dynamique à travers les diagrammes de séquence des cas critiques."),
    ("H3", "2. Diagramme de Cas d'Utilisation"),
    ("P", "Le diagramme de cas d'utilisation permet de structurer les fonctionnalités du système du point de vue des différents acteurs. En se basant sur le modèle de données et les énumérations, nous identifions cinq acteurs principaux :"),
    ("LI", "Administrateur (ADMIN) : Supervise l'infrastructure globale, gère les sites de laboratoires, les utilisateurs et configure l'automatisation."),
    ("LI", "Technicien (Technicien) : Enregistre la prise en charge des échantillons et saisit les valeurs brutes des résultats."),
    ("LI", "Réceptionniste (Réceptionniste) : Gère l'accueil des patients, l'enregistrement de leurs dossiers et la saisie des demandes d'analyses."),
    ("LI", "Spécialiste / Biologiste (SPECIALIST) : Analyse, interprète et valide définitivement les résultats médicaux."),
    ("LI", "Patient : Acteur externe qui consulte ses résultats via son portail dédié."),
    ("IMG", "images/fig2.1.png", "Figure 2.1 : Diagramme de cas d'utilisation général du système"),
    ("H3", "3. Diagramme de Classes Spécifique (Noyau Métier)"),
    ("P", "Afin de garantir une lisibilité optimale et d'éviter une surcharge graphique qui nuirait à la compréhension du système, le diagramme de classes présenté ci-après se concentre exclusivement sur le noyau métier fonctionnel de l'application."),
    ("IMG", "images/fig2.2.png", "Figure 2.2 : Diagramme de classes du noyau métier fonctionnel"),
    ("P", "Les entités purement techniques, d'infrastructure ou de journalisation (telles que AuditLog, SessionToken, Notification, AnalyticsEvent ou Message) ont été volontairement masquées. Cette approche permet de mettre en relief les entités pivots qui orchestrent le cycle de vie d'une analyse médicale, depuis la configuration multi-sites jusqu'à la livraison du compte-rendu d'analyse."),
    ("H3", "CONCLUSION"),
    ("P", "La phase de conception détaillée dans ce chapitre a permis de poser des fondations architecturales solides, rigoureuses et conformes aux exigences métiers d'un système de gestion de laboratoire moderne."),
    ("P", "En traduisant les besoins fonctionnels en diagrammes standardisés UML, nous avons pu :"),
    ("NLI", "Délimiter précisément les frontières du système et structurer les droits d'accès grâce au diagramme de cas d'utilisation, garantissant qu'aucune action sensible (comme la saisie ou la validation médicale) ne puisse être effectuée sans une authentification et un contrôle de rôle (UserRole) préalables."),
    ("NLI", "Cartographier le modèle de données à travers un diagramme de classes ciblé sur le noyau métier. Cette modélisation épurée met en évidence la robustesse des relations relationnelles (notamment le cycle pivot reliant le Patient, la MedicalAnalysis, l' AnalysisRequest et l' AnalysisResult) et prépare une transition transparente vers le code grâce à la correspondance exacte avec les types de l'ORM Prisma et de PostgreSQL."),
    ("P", "En anticipant les contraintes d'intégrité (telles que les suppressions en cascade et la gestion des états via des énumérations strictes), cette étape de conception élimine les ambiguïtés architecturales. Elle offre une feuille de route logicielle claire et sécurisée, ouvrant ainsi la voie à la phase de réalisation technique et de développement qui fera l'objet du prochain chapitre."),
    ("PB", ""),
    ("H2", "Chapitre 3"),
    ("H1", "3. Environnement De Travail"),
    ("H3", "Introduction"),
    ("P", "La réussite du développement d'une application d'envergure médicale repose de manière cruciale sur le choix d'une architecture technique robuste, évolutive et sécurisée. Cette section présente l'environnement matériel, le système d'exploitation utilisé pour le développement, ainsi que la pile technologique (Tech Stack) retenue pour l'implémentation des différentes couches de l'application."),
    ("H4", "A. Le Framework Architectural : Next.js (avec React)"),
    ("P", "Pour le développement de l'architecture logicielle, le framework Next.js a été sélectionné. Contrairement à une application React classique limitée au rendu côté client (CSR), Next.js offre une architecture hybride permettant le rendu côté serveur (Server-Side Rendering - SSR) et la génération de sites statiques (Static Site Génération - SSG)."),
    ("LI", "Avantages pour le projet : Il permet de structurer nativement le Frontend et le Backend (via les API Routes / Server Actions) au sein d'un unique projet. Cela simplifie grandement la maintenance du code tout en offrant d'excellentes performances d'affichage pour le tableau de bord (Dashboard) et une sécurité accrue pour les requêtes de données sensibles."),
    ("IMG", "images/fig3.1.png", "Figure 3.1 : Logo du framework Next.js, Figure 3.2 : Logo de la bibliothèque React"),
    ("H4", "B. Le Langage de Programmation : TypeScript"),
    ("P", "L'ensemble de l'application est codé en TypeScript, un sur-ensemble typé de JavaScript."),
    ("LI", "Avantages pour le projet : Dans une application manipulant des analyses médicales, la moindre erreur de manipulation de données (ex: intervertir un identifiant de patient et un numéro de dossier) peut avoir de graves conséquences. TypeScript introduit un typage statique strict qui permet de détecter les erreurs de logique dès la phase de saisie du code, améliorant la robustesse de l'application et la qualité du refactoring"),
    ("IMG", "images/fig3.3.png", "Figure 3.3 : Logo du langage TypeScript"),
    ("H4", "C. La Couche d'Accès aux Données : Prisma (ORM)"),
    ("P", "Pour assurer l'interface entre la logique applicative et la base de données, l'ORM (Object-Relational Mapping) Prisma a été intégré."),
    ("LI", "Avantages pour le projet : Prisma génère automatiquement un client de base de données entièrement typé en fonction d'un schéma de définition clair (fichier schema.prisma). Il sécurise les requêtes contre les injections SQL, simplifie les jointures complexes (liens entre utilisateurs, spécialistes et examens) et gère efficacement les modèles de données critiques."),
    ("IMG", "images/fig3.4.png", "Figure 3.4 : Logo de l'ORM Prisma"),
    ("H4", "D. Le Système de Gestion de Base de Données : PostgreSQL"),
    ("P", "Pour stocker de manière pérenne et structurée les informations du laboratoire, le choix s'est porté sur PostgreSQL."),
    ("LI", "Avantages pour le projet : C'est un système de gestion de base de données relationnelle (SGBDR) open-source, réputé pour sa robustesse, sa stricte conformité aux propriétés ACID (Atomicité, Cohérence, Isolation, Durabilité) et sa capacité à traiter de gros volumes de données de manière hautement sécurisée. Il est parfaitement adapté pour garantir l'intégrité des dossiers médicaux."),
    ("IMG", "images/fig3.5.png", "Figure 3.5 : Logo du SGBD PostgreSQL"),
    ("H4", "E. L'Environnement d'Isolation et de Déploiement : Docker"),
    ("P", "La base de données PostgreSQL ainsi que certains services applicatifs sont exécutés et orchestrés à l'aide de Docker."),
    ("LI", "Avantages pour le projet : Docker permet d'encapsuler la base de données et l'environnement d'exécution dans des conteneurs isolés et légers. Cela garantit la portabilité stricte de l'application : l'environnement de développement local est rigoureusement identique à l'environnement de production (serveur de déploiement), éliminant ainsi les conflits de versions de dépendances ou de configurations de bases de données."),
    ("IMG", "images/fig3.6.png", "Figure 3.6 : Logo de Docker"),
    ("H4", "F. Génération de Rapports et Communications : jsPDF et Modules de Notification"),
    ("LI", "jsPDF : Cette bibliothèque JavaScript a été intégrée côté client et serveur pour générer de manière dynamique des fichiers PDF hautement professionnels pour les comptes-rendus d'analyses médicales, garantissant une mise en page fixe, imprimable et non modifiable par les utilisateurs non autorisés."),
    ("LI", "Module de Notification : Un service basé sur des API d'envoi d'e-mails (ou SMS) est couplé au cycle de vie des analyses pour alerter automatiquement et instantanément le patient et le médecin traitant dès qu'un résultat change d'état et passe à la valeur « Validé »."),
    ("IMG", "images/fig3.7.png", "Figure 3.7 : Logo de la bibliothèque jsPDF"),
    ("PB", ""),
    ("H2", "Chapitre 4"),
    ("H1", "4. Implémentation De L’application"),
    ("H3", "4.1. Introduction"),
    ("P", "L’implémentation représente la phase concrète de mise en œuvre de toutes les idées conçues précédemment. C’est à ce stade que le système imaginé prend véritablement vie à travers le code, les interfaces, les interactions et les services backend."),
    ("P", "L’objectif de cette phase est de transformer le modèle théorique en un produit fonctionnel, en respectant les exigences fonctionnelles et non fonctionnelles spécifiées durant la conception. Chaque fonctionnalité est pensée pour répondre à un besoin utilisateur précis, et chaque composant technique a été choisi pour sa pertinence et son efficacité. Dans ce chapitre, nous allons explorer en détail les dif érentes pages de l’application, leurs rôles respectifs, et la manière dont elles interagissent pour former une expérience utilisateur fluide, intuitive et fiable."),
    ("H3", "4.2. Environnement de Réalisation et Architecture"),
    ("P", "L'application SmartLab a été développée en s'appuyant sur une architecture moderne de type Single Page Application (SPA) hautement interactive. L'infrastructure logicielle repose sur le framework Next.js / React pour la couche frontend, communiquant de manière fluide avec une base de données relationnelle PostgreSQL par l'intermédiaire de l'ORM Prisma."),
    ("H3", "4.2. Gestion du Multilingue (Internationalisation - i18n)"),
    ("P", "Pour répondre aux exigences d'accessibilité et s'adapter aux standards des systèmes d'information hospitaliers modernes, SmartLab intègre nativement un support multilingue complet (Arabe, Français, Anglais)."),
    ("LI", "Mécanisme technique : Le système s'appuie sur un contexte d'internationalisation dynamique au niveau de la racine de l'application. Le changement de langue s'ef ectue instantanément depuis la barre de navigation supérieure sans rechargement de la page."),
    ("LI", "Prise en charge du mode RTL/LTR : L'interface adapte automatiquement son orientation spatiale (RTL - Right-to-Left pour la langue arabe et LTR - Left-to-Right pour le français et l'anglais). Les alignements des formulaires, les menus de navigation et l'ordre des colonnes des tableaux se réorganisent dynamiquement pour of rir une expérience utilisateur native et fluide dans chaque langue."),
    ("H3", "4.3. Description Spécifique des Interfaces"),
    ("P", "L'accès à l'application est sectorisé par un routage dynamique contrôlé par middleware, garantissant la sécurité des données conformément aux cas d'utilisation définis lors de la phase de conception."),
    ("H4", "4.3.1. Écran d'Authentification"),
    ("P", "L'interface de connexion constitue la porte d'entrée unique et sécurisée du système."),
    ("LI", "Sécurité : Cette page initie la session utilisateur et intègre des barrières contre les attaques par force brute (verrouillage temporaire après plusieurs tentatives infructueuses) et valide l'état actif du compte."),
    ("IMG", "images/fig4.1.png", "Figure 4.1 : Interface d'authentification – Vue en langue Arabe (Mode RTL)"),
    ("IMG", "images/fig4.2.png", "Figure 4.2 : Interface d'authentification – Vue en langue Française (Mode LTR)"),
    ("IMG", "images/fig4.3.png", "Figure 4.3 : Interface d'authentification – Vue en langue Anglaise (Mode LTR)"),
    ("H4", "4.3.2. Le Tableau de Bord Central"),
    ("P", "Une fois authentifié, l'utilisateur est redirigé vers une vue d'ensemble analytique qui centralise l'activité opérationnelle du laboratoire en temps réel."),
    ("LI", "Statistiques globales (KPIs) : Quatre cartes principales affichent dynamiquement les indicateurs clés du système : le nombre total d'utilisateurs actifs, le nombre de spécialistes qualifiés disponibles, le catalogue d'analyses configurées et le volume total des demandes enregistrées."),
    ("LI", "Suivi opérationnel : Un bloc dédié récapitule l'état d'avancement des examens (demandes en attente, en cours, terminées), accompagné d'un panneau d'actions rapides pour faciliter la navigation administrative (accès direct à la gestion des utilisateurs, des spécialistes ou aux paramètres)."),
    ("LI", "Flux d'activité récent : Un tableau dynamique affiche les dernières requêtes entrantes avec leur numéro unique (REQ-YYYY-XXXXXX), le nom du patient, le type d'examen demandé et un badge de statut coloré et standardisé (PENDING, COMPLETED, VALIDATED)."),
    ("IMG", "images/fig4.4.png", "Figure 4.4 : Tableau de bord central du laboratoire – Vue en langue Anglaise"),
    ("IMG", "images/fig4.5.png", "Figure 4.5 : Tableau de bord central du laboratoire – Vue en langue Française"),
    ("IMG", "images/fig4.6.png", "Figure 4.6 : Tableau de bord central du laboratoire – Vue en langue Arabe (Inversion spatiale RTL)"),
    ("H4", "4.3.3. Gestion et Création des Demandes"),
    ("P", "Cette route prend en charge le cycle de vie initial d'un acte médical, depuis l'admission du patient jusqu'à son enregistrement."),
    ("IMG", "images/fig4.7.png", "Figure 4.7 : Formulaire de création d'une nouvelle demande d'analyse"),
    ("H4", "4.3.4. Vue Détaillée d'une Demande"),
    ("P", "Cette interface représente l'espace de travail principal pour le suivi unitaire d'un dossier patient."),
    ("LI", "Cartes d'informations: Elle segmente visuellement les données en blocs distincts : les détails de la requête (Numéro de dossier, Statut, Type d'analyse, Catégorie médicale), les informations de contact du patient, un volet d'action permettant de mettre à jour dynamiquement l'état d'avancement du dossier, ainsi qu'une section chronologique indiquant l'heure exacte de création."),
    ("LI", "Génération et Export de documents: Un bouton d'action met en évidence la fonctionnalité d'exportation (« Télécharger le rapport »), permettant d'éditer instantanément le compte-rendu médical au format PDF of iciel du laboratoire pour sa remise au patient."),
    ("IMG", "images/fig4.8.png", "Figure 4.8 : Liste de suivi et d'historique des demandes d'analyses médicales"),
    ("IMG", "images/fig4.9.png", "Figure 4.9 : Interface de consultation détaillée d'un dossier et d'exportation de rapport"),
    ("H4", "4.3.5. Module d'Analyses Performance et Statistiques"),
    ("P", "Cette route offre une interface de Business Intelligence (BI) hautement graphique, indispensable pour le pilotage stratégique et le contrôle qualité du laboratoire."),
    ("LI", "Métriques de performance : Elle expose des indicateurs avancés tels que le taux de demandes terminées, le Délai Moyen de Traitement (TAT - Turnaround Time), le taux d'utilisation du personnel, le taux d'anomalies détectées (anomaly Score) et le score de satisfaction globale des usagers."),
    ("LI", "Classement et Charge (Leaders de Performance) : Une section dédiée liste les spécialistes du laboratoire en mesurant en temps réel leur ef icacité opérationnelle (ex: temps de traitement moyen par médecin, taux de qualité et volume de dossiers validés)."),
    ("LI", "Popularité et Tendances : Un graphique à barres horizontales détaille les examens les plus fréquemment sollicités (ex: Glycémie à jeun, Bilan lipidique, Numération Formule Sanguine), facilitant ainsi la gestion prévisionnelle des stocks de réactifs et de consommables du laboratoire."),
    ("IMG", "images/fig4.10.png", "Figure 4.10 : Module de Business Intelligence (BI) : Statistiques de performance et popularité des examens"),
    ("H4", "4.3.6. Administration et Gestion des Utilisateurs"),
    ("P", "Accessible exclusivement aux profils dotés du rôle ADMIN, cette interface gère la sécurité des habilitations au sein de la plateforme."),
    ("LI", "Contenu de l'interface: Un tableau récapitulatif liste de manière exhaustive le personnel du laboratoire. Pour chaque utilisateur, la table af iche son nom complet, son adresse de messagerie professionnelle, son badge de rôle applicatif explicite (ADMIN, SPECIALIST, TECHNICIAN), son état d'activité système (Actif / Inactif), ainsi que sa date d'inscription sur la plateforme."),
    ("LI", "Contrôle d'accès: Un bouton d'action positionné en haut de page (« Ajouter Utilisateur ») permet d'enrôler de nouveaux collaborateurs en leur assignant un périmètre de droits d'accès strict dès leur création."),
    ("IMG", "images/fig4.11.png", "Figure 4.11 : Panneau d'administration et de gestion des comptes utilisateurs du personnel"),
    ("IMG", "images/fig4.12.png", "Figure 4.12 : Panneau de création des comptes utilisateurs du personnel"),
    ("H4", "4.3.7. Le Portail Patient Dédié"),
    ("P", "Afin de responsabiliser l’usager et d'alléger les flux administratifs physiques au sein du laboratoire, l’application intègre un espace sécurisé entièrement centré sur l'expérience du patient, intitulé « Mon Portail Santé »."),
    ("P", "Cet espace est subdivisé en sous-onglets dynamiques gérés par un système d'onglets asynchrones (Tab Switching) sans rechargement de page. En haut à droite, un badge d'en-tête persistant rappelle l'identité de l'utilisateur connecté ainsi que son identifiant unique normalisé (PATIENT ID)."),
    ("H4", "A. Vue d'ensemble du Portail (Tableau de bord Patient)"),
    ("P", "Cette sous-interface constitue l'écran d'accueil personnalisé du patient. Elle est structurée en plusieurs zones visuelles distinctes :"),
    ("IMG", "images/fig4.13.png", "Figure 4.13 : Page d'accueil personnalisée du Portail Patient (Mon Portail Santé)"),
    ("H4", "B. Module de Consultation des Résultats (Résultats des tests)"),
    ("P", "Accessible via le deuxième onglet, cette vue est dédiée à la consultation approfondie et à l'extraction des données médicales validées."),
    ("P", "Actions d'exportation et de partage : Chaque carte d'analyse propose trois actions majeures pour le patient :"),
    ("NLI", "Bouton PDF : Déclenche la génération dynamique côté client du compte-rendu officiel du laboratoire, prêt pour l'impression."),
    ("NLI", "Bouton FHIR : Permet d'exporter la structure du résultat au format JSON standardisé FHIR pour l'interopérabilité médicale."),
    ("NLI", "Bouton Partager : Ouvre un module d'envoi sécurisé par e-mail ou via un accès temporaire pour transmettre directement les conclusions au médecin prescripteur."),
    ("IMG", "images/fig4.14.png", "Figure 4.14 : Module de consultation des résultats biologiques avec options d'exports (PDF / FHIR)"),
    ("H4", "C. Historique Médical (Chronologie)"),
    ("P", "Le troisième volet du portail propose une approche chronologique de l'historique de santé du patient sous forme de ligne du temps (Timeline)."),
    ("IMG", "images/fig4.15.png", "Figure 4.15 : Ligne du temps chronologique du parcours de santé de l'usager"),
    ("PB", ""),
    ("H2", "Chapitre 5"),
    ("H1", "5. Conclusion et perspectives"),
    ("H3", "CONCLUSION"),
    ("P", "Arrivé au terme de ce projet de fin d'études, l'objectif principal qui consistait à concevoir et développer une application web complète, moderne et intuitive pour la gestion des laboratoires d'analyses médicales, baptisée SmartLab, a été pleinement atteint."),
    ("P", "Ce travail a permis de répondre concrètement aux problématiques de centralisation, de traçabilité et d'optimisation des flux au sein d'un laboratoire. À travers une interface claire, le système accompagne efficacement chaque acteur du corps médical dans ses missions quotidiennes : de l'accueil des patients et la saisie des demandes par le personnel de réception, au traitement technique des échantillons par les techniciens, jusqu'à la validation clinique hautement sécurisée par les biologistes et spécialistes. De plus, l'intégration d'un Portail Patient dédié of re aux usagers un accès direct, transparent et autonome à leurs résultats, révolutionnant la relation entre le laboratoire et ses patients."),
    ("P", "Sur le plan technologique, la mise en œuvre d'une architecture moderne s'est révélée particulièrement performante :"),
    ("LI", "Une interface réactive et multilingue : L'utilisation de React et Next.js a permis de bâtir une application fluide, of rant une gestion native du multilingue (Arabe, Français, Anglais) avec une adaptation parfaite des interfaces en modes RTL/LTR."),
    ("LI", "Une base de données robuste : L'intégration de l'ORM Prisma couplé au SGBD PostgreSQL a garanti une gestion rigoureuse des données médicales, assurant l'intégrité référentielle indispensable à la manipulation d'informations de santé sensibles."),
    ("LI", "Aide à la décision et Interopérabilité : La mise en place de modules avancés, notamment la simulation de l'analyse d'anomalies par Intelligence Artificielle (anomalyScore) et l'ouverture vers le standard international FHIR, démontre qu'un tel système est prêt à s'intégrer dans l'écosystème de la santé connectée."),
    ("P", "Ce projet a constitué une opportunité d'apprentissage exceptionnelle. Il m'a permis de consolider mes compétences en ingénierie logicielle — de la phase d'analyse des besoins à la modélisation UML — tout en me confrontant aux exigences strictes de la sécurité des données (gestion fine des rôles, protection des accès et traçabilité)."),
    ("H3", "Perspectives d'évolution"),
    ("P", "Bien que l'application actuelle soit entièrement fonctionnelle et réponde au cahier des charges initial, plusieurs pistes d'amélioration peuvent être envisagées pour son déploiement à plus grande échelle :"),
    ("NLI", "Interopérabilité et Connexion Automatisée : Intégrer des protocoles standards de l'informatique médicale (tels que HL7 ou ASTM) pour permettre à l'application de communiquer directement avec les automates de prélèvement, éliminant ainsi complètement les risques d'erreurs de saisie manuelle."),
    ("NLI", "Enrichissement des Modèles d'IA : Entraîner les algorithmes prédictifs sur des jeux de données réels et spécialisés afin d'af iner la détection des valeurs critiques et d'anticiper les facteurs de risques pour certaines pathologies."),
    ("NLI", "Application Mobile Dédiée : Développer une version mobile native pour le Portail Patient afin de faciliter l'accès instantané aux résultats et d'améliorer le système de notification par alertes push."),
    ("P", "En somme, SmartLab jette les bases d'un écosystème numérique de santé performant, capable d'évoluer pour accompagner avec succès la transformation digitale des laboratoires de demain."),
    ("PB", ""),
    ("H1", "Bibliographie"),
    ("NLI", "Docker Inc. (n.d.). Docker: Build, share, run, and verify applications anywhere. https://www.docker.com/"),
    ("NLI", "Git SCM. (n.d.). Distributed version control system. https://git-scm.com/"),
    ("NLI", "Next.js. (n.d.). The React framework for the web. https://nextjs.org/"),
    ("NLI", "NGINX, Inc. (n.d.). Optimize, deliver, and secure apps https://www.nginx.com/"),
    ("NLI", "Node.js Foundation. (n.d.). Cross-platform JavaScript runtime environment. https://nodejs.org/"),
    ("NLI", "Postman, Inc. (n.d.). Design, test, and manage APIs. https://www.nginx.com/"),
    ("NLI", "What is a RESTful API? https://aws.amazon.com/what-is/restful-api/"),
    ("NLI", "ShadCN. (n.d.). Shadcn/ui library. https://ui.shadcn.com/")
]

def make_toc():
    t = [("H1", "Table De Matieres")]
    for item in elements_list:
        if item[0] in ["H1", "H2", "H3", "H4"]:
            t.append(("P", item[1]))
    return t

def make_lof():
    t = [("H1", "Listes Des Figures")]
    for item in elements_list:
        if item[0] == "IMG":
            t.append(("P", item[2]))
    return t

final_story = []
final_story.append(PageBreak()) 

for typ, txt in make_toc():
    if typ == "H1":
        final_story.append(Paragraph(txt, styles['TOCHeading']))
        final_story.append(Spacer(1, 1*cm))
    else:
        final_story.append(Paragraph(txt, styles['Justify']))
final_story.append(PageBreak())

for typ, txt in make_lof():
    if typ == "H1":
        final_story.append(Paragraph(txt, styles['TOCHeading']))
        final_story.append(Spacer(1, 1*cm))
    else:
        final_story.append(Paragraph(txt, styles['Justify']))
final_story.append(PageBreak())

list_items = []
nlist_items = []

def flush_lists():
    global list_items, nlist_items
    if list_items:
        final_story.append(ListFlowable(list_items, bulletType='bullet', start='circle'))
        list_items = []
    if nlist_items:
        final_story.append(ListFlowable(nlist_items, bulletType='1'))
        nlist_items = []

for item in elements_list:
    typ = item[0]
    
    if typ not in ["LI", "NLI"]:
        flush_lists()
        
    if typ == "H1":
        final_story.append(Paragraph(item[1], styles['Heading1Custom']))
    elif typ == "H2":
        final_story.append(Paragraph(item[1], styles['Heading2Custom']))
    elif typ == "H3":
        final_story.append(Paragraph(item[1], styles['Heading3Custom']))
    elif typ == "H4":
        final_story.append(Paragraph(item[1], styles['Heading4Custom']))
    elif typ == "P":
        final_story.append(Paragraph(item[1], styles['Justify']))
        final_story.append(Spacer(1, 0.4*cm))
    elif typ == "LI":
        list_items.append(ListItem(Paragraph(item[1], styles['Justify']), spaceAfter=5))
    elif typ == "NLI":
        nlist_items.append(ListItem(Paragraph(item[1], styles['Justify']), spaceAfter=5))
    elif typ == "PB":
        final_story.append(PageBreak())
    elif typ == "IMG":
        path = item[1]
        caption = item[2]
        if os.path.exists(path):
            img = Image(path, width=15*cm, height=8*cm, kind='proportional')
            final_story.append(img)
        else:
            t = Table([['Image Placeholder\n' + path]], colWidths=[15*cm], rowHeights=[8*cm])
            t.setStyle(TableStyle([
                ('ALIGN', (0,0), (-1,-1), 'CENTER'),
                ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                ('INNERGRID', (0,0), (-1,-1), 0.25, colors.black),
                ('BOX', (0,0), (-1,-1), 0.25, colors.black),
            ]))
            final_story.append(t)
        final_story.append(Spacer(1, 0.5*cm))
        final_story.append(Paragraph(caption, styles['ImageCaption']))
        final_story.append(Spacer(1, 1*cm))
    elif typ == "TOC" or typ == "LOF":
        pass

flush_lists()

frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='normal')
cover_template = PageTemplate(id='Cover', frames=frame, onPage=draw_cover)
normal_template = PageTemplate(id='Later', frames=frame, onPage=later_pages)

doc.addPageTemplates([cover_template, normal_template])
final_story.insert(1, reportlab.platypus.NextPageTemplate('Later'))

try:
    doc.build(final_story)
    print("PDF generated successfully: MOHAMED_WEIS_PFE_RAPPORT_REPORTLAB.pdf")
except Exception as e:
    import traceback
    traceback.print_exc()
