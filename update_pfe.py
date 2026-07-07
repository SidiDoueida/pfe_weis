import re

with open("pfe.py", "r", encoding="utf-8") as f:
    content = f.read()

# Refactoring Subtitles and text
replacements = {
    '"H2", "Chapitre 1"': '"H2", "Chapitre I : Introduction Générale"',
    '"H1", "1. INTRODUCTION"': '"H1", "1. Introduction"',
    '"H3", "1. Contexte Général et Justification du Projet"': '"H3", "1.1 Contexte Général et Justification"',
    '"H3", "2. Problématiques"': '"H3", "1.2 Problématique de la Recherche"',
    '"H3", "3. Objectifs du Projet"': '"H3", "1.3 Objectifs de l\'Étude"',
    '"H4", "A. Centralisation et Pilotage en Temps Réel (Dashboard)"': '"H4", "1.3.1 Centralisation et Pilotage Stratégique"',
    '"H4", "B. Gestion Sécurisée des Utilisateurs et Accessibilité"': '"H4", "1.3.2 Sécurité et Gestion des Habilitations"',
    '"H4", "C. Modélisation Multi-site des Informations du Laboratoire"': '"H4", "1.3.3 Architecture Multi-site"',
    '"H4", "D. Optimisation des Ressources Humaines (Gestion des Spécialistes)"': '"H4", "1.3.4 Optimisation et Allocation des Ressources Humaines"',
    '"H4", "E. Cycle de Vie des Analyses et Notification Intelligente"': '"H4", "1.3.5 Numérisation du Parcours Analytique et Alertes"',
    
    '"H2", "Chapitre 2"': '"H2", "Chapitre II : Analyse et Modélisation du Système"',
    '"H1", "2. CONCEPTION"': '"H1", "2. Conception"',
    '"H3", "1. Introduction"': '"H3", "2.1 Introduction à la Modélisation"',
    '"H3", "2. Diagramme de Cas d\'Utilisation"': '"H3", "2.2 Modélisation Fonctionnelle : Cas d\'Utilisation"',
    '"H3", "3. Diagramme de Classes Spécifique (Noyau Métier)"': '"H3", "2.3 Modélisation Structurelle : Diagramme de Classes Métier"',
    '"H3", "CONCLUSION"': '"H3", "2.4 Conclusion du Chapitre"',
    
    '"H2", "Chapitre 3"': '"H2", "Chapitre III : Environnement Technologique"',
    '"H1", "3. Environnement De Travail"': '"H1", "3. Outils et Technologies"',
    '"H3", "Introduction"': '"H3", "3.1 Introduction"',
    '"H4", "A. Le Framework Architectural : Next.js (avec React)"': '"H4", "3.2 Framework Applicatif et Interface Utilisateur (Next.js / React)"',
    '"H4", "B. Le Langage de Programmation : TypeScript"': '"H4", "3.3 Langage de Programmation (TypeScript)"',
    '"H4", "C. La Couche d\'Accès aux Données : Prisma (ORM)"': '"H4", "3.4 Couche d\'Accès aux Données (Prisma)"',
    '"H4", "D. Le Système de Gestion de Base de Données : PostgreSQL"': '"H4", "3.5 Système de Gestion de Bases de Données (PostgreSQL)"',
    '"H4", "E. L\'Environnement d\'Isolation et de Déploiement : Docker"': '"H4", "3.6 Conteneurisation et Déploiement (Docker)"',
    '"H4", "F. Génération de Rapports et Communications : jsPDF et Modules de Notification"': '"H4", "3.7 Bibliothèques Auxiliaires (jsPDF et Notifications)"',
    
    '"H2", "Chapitre 4"': '"H2", "Chapitre IV : Implémentation et Réalisation"',
    '"H1", "4. Implémentation De L’application"': '"H1", "4. Implémentation"',
    '"H3", "4.1. Introduction"': '"H3", "4.1 Introduction à l\'Implémentation"',
    '"H3", "4.2. Environnement de Réalisation et Architecture"': '"H3", "4.2 Architecture Globale de la Solution"',
    '"H3", "4.2. Gestion du Multilingue (Internationalisation - i18n)"': '"H3", "4.3 Internationalisation et Localisation"',
    '"H3", "4.3. Description Spécifique des Interfaces"': '"H3", "4.4 Présentation des Interfaces Systèmes"',
    '"H4", "4.3.1. Écran d\'Authentification"': '"H4", "4.4.1 Écran d\'Authentification"',
    '"H4", "4.3.2. Le Tableau de Bord Central"': '"H4", "4.4.2 Tableau de Bord Central"',
    '"H4", "4.3.3. Gestion et Création des Demandes"': '"H4", "4.4.3 Gestion et Création des Demandes"',
    '"H4", "4.3.4. Vue Détaillée d\'une Demande"': '"H4", "4.4.4 Vue Détaillée d\'une Demande"',
    '"H4", "4.3.5. Module d\'Analyses Performance et Statistiques"': '"H4", "4.4.5 Module d\'Analyses de Performance (BI)"',
    '"H4", "4.3.6. Administration et Gestion des Utilisateurs"': '"H4", "4.4.6 Administration et Gestion des Utilisateurs"',
    '"H4", "4.3.7. Le Portail Patient Dédié"': '"H4", "4.4.7 Portail Patient Dédié"',
    '"H4", "A. Vue d\'ensemble du Portail (Tableau de bord Patient)"': '"H4", "A. Vue d\'Ensemble du Portail"',
    '"H4", "B. Module de Consultation des Résultats (Résultats des tests)"': '"H4", "B. Consultation des Résultats"',
    '"H4", "C. Historique Médical (Chronologie)"': '"H4", "C. Historique Médical"',
    
    '"H2", "Chapitre 5"': '"H2", "Conclusion Générale"',
    '"H1", "5. Conclusion et perspectives"': '"H1", "Conclusion et Perspectives"',
    '"H3", "Perspectives d\'évolution"': '"H3", "Perspectives d\'Évolution"',
    
    # Image Paths Replacement
    '"images/fig2.1.png"': '"images/diagrams/use_case_smart_lab.drawio.png"',
    '"images/fig2.2.png"': '"images/diagrams/diag_class.png"',
    
    # Split the Next/React image into two
    '("IMG", "images/fig3.1.png", "Figure 3.1 : Logo du framework Next.js, Figure 3.2 : Logo de la bibliothèque React"),': '("IMG", "images/TechStack/next-js-logo.png", "Figure 3.1 : Logo du framework Next.js"),\n    ("IMG", "images/TechStack/react-logo.png", "Figure 3.2 : Logo de la bibliothèque React"),',
    '"images/fig3.3.png"': '"images/TechStack/ts-logo.png"',
    '"images/fig3.4.png"': '"images/TechStack/prisma-logo.png"',
    '"images/fig3.5.png"': '"images/TechStack/pgres-logo.jpg"',
    '"images/fig3.6.png"': '"images/TechStack/docker-logo.png"',
    '"images/fig3.7.png"': '"images/TechStack/jspdf-logo.png"',
}

for old, new in replacements.items():
    content = content.replace(old, new)

# Update styles to look more stunning
styles_block = """styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='Justify', alignment=TA_JUSTIFY, fontName='Helvetica', fontSize=11, leading=16, spaceAfter=8, textColor=colors.HexColor("#333333")))
styles.add(ParagraphStyle(name='Heading1Custom', fontName='Helvetica-Bold', fontSize=22, leading=26, spaceAfter=16, spaceBefore=24, textColor=colors.HexColor("#1A365D"), alignment=TA_LEFT))
styles.add(ParagraphStyle(name='Heading2Custom', fontName='Helvetica-Bold', fontSize=18, leading=22, spaceAfter=14, spaceBefore=20, textColor=colors.HexColor("#2B6CB0"), alignment=TA_LEFT, borderPadding=5))
styles.add(ParagraphStyle(name='Heading3Custom', fontName='Helvetica-Bold', fontSize=15, leading=19, spaceAfter=10, spaceBefore=16, textColor=colors.HexColor("#2C5282")))
styles.add(ParagraphStyle(name='Heading4Custom', fontName='Helvetica-Bold', fontSize=13, leading=17, spaceAfter=8, spaceBefore=12, textColor=colors.HexColor("#3182CE")))
styles.add(ParagraphStyle(name='ImageCaption', alignment=TA_CENTER, fontName='Helvetica-Oblique', fontSize=10, spaceAfter=18, textColor=colors.HexColor("#555555")))
styles.add(ParagraphStyle(name='TOCHeading', fontName='Helvetica-Bold', fontSize=22, leading=26, spaceAfter=20, alignment=TA_CENTER, textColor=colors.HexColor("#1A365D")))
"""
content = re.sub(r'styles = getSampleStyleSheet\(\).*?styles\.add.*?TOCHeading.*?\)\]\)', styles_block, content, flags=re.DOTALL)

# Update later_pages to add stunning headers and footers
later_pages_block = """def later_pages(canvas, doc):
    canvas.saveState()
    
    # Header
    canvas.setStrokeColor(colors.HexColor("#E2E8F0"))
    canvas.setLineWidth(1)
    canvas.line(doc.leftMargin, doc.pagesize[1] - doc.topMargin + 10, doc.pagesize[0] - doc.rightMargin, doc.pagesize[1] - doc.topMargin + 10)
    canvas.setFont("Helvetica-Oblique", 9)
    canvas.setFillColor(colors.HexColor("#718096"))
    canvas.drawString(doc.leftMargin, doc.pagesize[1] - doc.topMargin + 15, "Système de Gestion de Laboratoire - SmartLab")
    
    # Footer
    canvas.line(doc.leftMargin, doc.bottomMargin - 15, doc.pagesize[0] - doc.rightMargin, doc.bottomMargin - 15)
    canvas.drawString(doc.leftMargin, doc.bottomMargin - 30, "Mémoire de Fin d'Études")
    canvas.drawRightString(doc.pagesize[0] - doc.rightMargin, doc.bottomMargin - 30, f"Page {doc.page}")
    
    canvas.restoreState()"""
content = re.sub(r'def later_pages\(canvas, doc\):.*?canvas\.restoreState\(\)', later_pages_block, content, flags=re.DOTALL)

with open("pfe.py", "w", encoding="utf-8") as f:
    f.write(content)
