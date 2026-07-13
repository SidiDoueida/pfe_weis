const pptxgen = require('pptxgenjs');
const path = require('path');

const IMG = p => path.join(__dirname, 'images_flat', p);
const ICO = p => path.join(__dirname, 'icons', p + '.png');

// ── Palette (inherited from the PFE report cover for visual continuity) ──
const NAVY   = '1A365D';
const ROYAL  = '2B6CB0';
const STEEL  = '2C5282';
const SKY    = '3182CE';
const MUTED  = '718096';
const LIGHT  = 'EBF4FF';
const RULE   = 'BEE3F8';
const DARK   = '1A202C';
const BODY   = '2D3748';
const WHITE  = 'FFFFFF';
const GREEN  = '2F855A';
const RED    = 'C53030';

const TITLE_FONT = 'Cambria';
const BODY_FONT  = 'Calibri';

const pres = new pptxgen();
pres.layout = 'LAYOUT_WIDE'; // 13.333 x 7.5
const W = 13.333, H = 7.5;

pres.defineSlideMaster({
  title: 'BLANK',
  background: { color: WHITE },
});

function footer(slide, num, dark = false) {
  slide.addText('SmartLab — Mémoire de Fin d\'Études', {
    x: 0.5, y: H - 0.42, w: 6, h: 0.3, fontFace: BODY_FONT, fontSize: 9,
    color: dark ? 'A0AEC0' : MUTED, align: 'left',
  });
  slide.addText(String(num), {
    x: W - 1.0, y: H - 0.42, w: 0.5, h: 0.3, fontFace: BODY_FONT, fontSize: 9,
    color: dark ? 'A0AEC0' : MUTED, align: 'right',
  });
}

function sectionTag(slide, text, dark = false) {
  slide.addText(text.toUpperCase(), {
    x: 0.6, y: 0.4, w: 8, h: 0.35, fontFace: BODY_FONT, fontSize: 12.5, bold: true,
    color: dark ? SKY : ROYAL, charSpacing: 2,
  });
}

function title(slide, text, opts = {}) {
  slide.addText(text, Object.assign({
    x: 0.6, y: 0.72, w: 12.1, h: 0.9, fontFace: TITLE_FONT, fontSize: 32, bold: true,
    color: opts.dark ? WHITE : NAVY,
  }, opts));
}

// ════════════════════════════════════════════════════════════════
// SLIDE 1 — TITLE
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: NAVY };
  // subtle darker panel bottom
  s.addShape('rect', { x: 0, y: 5.3, w: W, h: 2.2, fill: { color: '15294A' }, line: { type: 'none' } });
  s.addShape('line', { x: 0.9, y: 0.85, w: 0, h: 5.9, line: { color: '2B4A78', width: 1 } });

  s.addImage({ path: IMG('LIU-logo.jpg'), x: 0.9, y: 0.55, w: 1.05, h: 1.05 });
  s.addText('UNIVERSITÉ LIBANAISE INTERNATIONALE', {
    x: 2.15, y: 0.6, w: 8, h: 0.35, fontFace: BODY_FONT, fontSize: 12, bold: true, color: 'CADCFC', charSpacing: 1.5,
  });
  s.addText('Faculté des Sciences et des Arts — Mémoire de Fin d\'Études', {
    x: 2.15, y: 0.98, w: 8, h: 0.35, fontFace: BODY_FONT, fontSize: 11, italic: true, color: '8FA8CC',
  });

  s.addText('SmartLab', {
    x: 0.9, y: 2.35, w: 11.5, h: 1.1, fontFace: TITLE_FONT, fontSize: 60, bold: true, color: WHITE,
  });
  s.addText('Conception et Développement d\'une Application pour la\nGestion des Laboratoires Médicaux', {
    x: 0.92, y: 3.45, w: 10.8, h: 1.0, fontFace: BODY_FONT, fontSize: 18, color: 'CADCFC', lineSpacingMultiple: 1.15,
  });

  s.addShape('line', { x: 0.92, y: 4.65, w: 4.2, h: 0, line: { color: SKY, width: 2 } });

  s.addText([
    { text: 'Réalisé par  ', options: { color: '8FA8CC', fontSize: 13 } },
    { text: 'Mohamed Sidi Ely Weiss', options: { color: WHITE, bold: true, fontSize: 13 } },
    { text: '   ·   N° Étudiant 12230086', options: { color: '8FA8CC', fontSize: 13 } },
  ], { x: 0.92, y: 5.55, w: 11, h: 0.4, fontFace: BODY_FONT });

  s.addText([
    { text: 'Encadré par  ', options: { color: '8FA8CC', fontSize: 13 } },
    { text: 'Dr. Ahmed Mohameden', options: { color: WHITE, bold: true, fontSize: 13 } },
  ], { x: 0.92, y: 5.95, w: 11, h: 0.4, fontFace: BODY_FONT });

  s.addText('Année Universitaire 2025 / 2026   ·   Nouakchott, Mauritanie', {
    x: 0.92, y: 6.75, w: 10, h: 0.35, fontFace: BODY_FONT, fontSize: 11, color: '6C89B8',
  });
}

// ════════════════════════════════════════════════════════════════
// SLIDE 2 — AGENDA
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Plan de la présentation');
  title(s, 'Sommaire');

  const items = [
    ['01', 'Contexte & Problématique', 'Enjeux de la transformation numérique en santé'],
    ['02', 'Objectifs du Projet', 'Cinq axes opérationnels de SmartLab'],
    ['03', 'Analyse & Modélisation', 'Acteurs, cas d\'utilisation, diagramme de classes'],
    ['04', 'Environnement Technologique', 'Stack applicative et architecture'],
    ['05', 'Implémentation', 'Interfaces, i18n, portail patient, BI'],
    ['06', 'Tests, Bilan & Perspectives', 'Validation du système et axes d\'évolution'],
  ];
  const colW = 5.85, gx = 0.4, startX = 0.6, startY = 1.95, rowH = 1.55;
  items.forEach((it, i) => {
    const col = i % 2, row = Math.floor(i / 2);
    const x = startX + col * (colW + gx);
    const y = startY + row * rowH;
    s.addShape('roundRect', { x, y, w: colW, h: 1.32, rectRadius: 0.08, fill: { color: LIGHT }, line: { type: 'none' } });
    s.addText(it[0], { x: x + 0.25, y: y + 0.16, w: 1.0, h: 1.0, fontFace: TITLE_FONT, fontSize: 34, bold: true, color: RULE.replace('BEE3F8','9EC5EE') });
    s.addText(it[1], { x: x + 1.15, y: y + 0.2, w: colW - 1.4, h: 0.5, fontFace: BODY_FONT, fontSize: 15, bold: true, color: NAVY, valign: 'bottom' });
    s.addText(it[2], { x: x + 1.15, y: y + 0.68, w: colW - 1.4, h: 0.55, fontFace: BODY_FONT, fontSize: 11, color: MUTED, valign: 'top' });
  });
  footer(s, 2);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 3 — CONTEXTE
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre I — Introduction');
  title(s, 'Contexte Général');

  s.addShape('rect', { x: 0, y: 1.85, w: 7.7, h: 5.2, fill: { color: LIGHT }, line: { type: 'none' } });

  s.addText('La transformation numérique du secteur de la santé constitue l\'un des enjeux majeurs des systèmes d\'information contemporains.', {
    x: 0.6, y: 2.15, w: 6.6, h: 1.1, fontFace: BODY_FONT, fontSize: 16, italic: true, color: NAVY, lineSpacingMultiple: 1.2,
  });
  s.addText('Les laboratoires d\'analyses biomédicales, acteurs centraux de la chaîne diagnostique, sont au cœur de cette mutation : la qualité des soins dépend directement de la fiabilité, de la traçabilité et de l\'accessibilité des données biologiques produites.', {
    x: 0.6, y: 3.35, w: 6.6, h: 1.1, fontFace: BODY_FONT, fontSize: 12.5, color: BODY, lineSpacingMultiple: 1.25,
  });
  s.addText('Les systèmes traditionnels — supports physiques, processus manuels fragmentés — sont structurellement inadaptés aux exigences de rapidité, précision et sécurité de la biomédecine moderne, exposant les laboratoires à des risques opérationnels et cliniques significatifs.', {
    x: 0.6, y: 4.65, w: 6.6, h: 1.3, fontFace: BODY_FONT, fontSize: 12.5, color: BODY, lineSpacingMultiple: 1.25,
  });

  // Right column callout
  s.addShape('roundRect', { x: 8.15, y: 2.15, w: 4.55, h: 4.5, rectRadius: 0.1, fill: { color: NAVY }, line: { type: 'none' } });
  s.addImage({ path: ICO('heartbeat'), x: 8.5, y: 2.5, w: 0.7, h: 0.7 });
  s.addText('La réponse SmartLab', { x: 8.5, y: 3.35, w: 3.9, h: 0.4, fontFace: BODY_FONT, fontSize: 15, bold: true, color: WHITE });
  s.addText('Un système d\'information intégré, centralisant et automatisant le cycle de vie complet d\'une analyse médicale : de la réception de la demande jusqu\'à la notification sécurisée du résultat validé.', {
    x: 8.5, y: 3.85, w: 3.85, h: 1.7, fontFace: BODY_FONT, fontSize: 12, color: 'CADCFC', lineSpacingMultiple: 1.3,
  });
  s.addText('PWA  ·  Micro-services  ·  Données relationnelles', {
    x: 8.5, y: 5.75, w: 3.85, h: 0.6, fontFace: BODY_FONT, fontSize: 10.5, italic: true, color: SKY,
  });
  footer(s, 3);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 4 — PROBLÉMATIQUE (4 cards)
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre I — Problématique');
  title(s, 'Quatre Dysfonctionnements Structurels');

  const cards = [
    ['db_scatter', 'Dispersion des données', 'Informations patients sur supports hétérogènes : risque de perte, redondance et altération.'],
    ['clock_flow', 'Flux opérationnels inefficients', 'Suivi manuel du statut des analyses ; répartition des tâches non optimisée.'],
    ['shield_alert', 'Failles de sécurité', 'Absence de contrôle d\'accès par rôles (RBAC) pour des données de santé sensibles.'],
    ['phone_alert', 'Communication déficiente', 'Patients et médecins contraints à des démarches téléphoniques pour connaître les résultats.'],
  ];
  const cw = 2.95, gap = 0.28, startX = 0.6, y = 2.05, ch = 4.35;
  cards.forEach((c, i) => {
    const x = startX + i * (cw + gap);
    s.addShape('roundRect', { x, y, w: cw, h: ch, rectRadius: 0.08, fill: { color: '#FFF5F5'.replace('#','') }, line: { color: 'FED7D7', width: 1 } });
    s.addShape('oval', { x: x + (cw - 0.85) / 2, y: y + 0.35, w: 0.85, h: 0.85, fill: { color: RED }, line: { type: 'none' } });
    s.addImage({ path: ICO(c[0]), x: x + (cw - 0.85) / 2 + 0.18, y: y + 0.53, w: 0.5, h: 0.5 });
    s.addText(c[1], { x: x + 0.18, y: y + 1.4, w: cw - 0.36, h: 0.75, fontFace: BODY_FONT, fontSize: 13.5, bold: true, color: NAVY, align: 'center', valign: 'top' });
    s.addText(c[2], { x: x + 0.22, y: y + 2.15, w: cw - 0.44, h: 2.05, fontFace: BODY_FONT, fontSize: 11, color: BODY, align: 'center', lineSpacingMultiple: 1.25 });
  });
  footer(s, 4);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 5 — OBJECTIFS (5 rows)
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre I — Objectifs');
  title(s, 'Cinq Axes Opérationnels de SmartLab');

  const objs = [
    ['dashboard', 'Pilotage stratégique', 'Tableau de bord analytique temps réel (KPIs, occupation, résultats en attente).'],
    ['lock', 'Sécurité & habilitations', 'Authentification et RBAC selon le principe du moindre privilège (5 rôles).'],
    ['sitemap', 'Architecture multi-site', 'Gestion simultanée de plusieurs sites de laboratoire, données spécifiques par site.'],
    ['team', 'Allocation des ressources', 'Cartographie des compétences et affectation optimisée des demandes.'],
    ['bell', 'Numérisation & alertes', 'Cycle de vie complet de l\'analyse + notifications proactives patient/médecin.'],
  ];
  const startY = 2.0, rowH = 0.98;
  objs.forEach((o, i) => {
    const y = startY + i * rowH;
    s.addShape('roundRect', { x: 0.6, y, w: 0.72, h: 0.72, rectRadius: 0.12, fill: { color: ROYAL }, line: { type: 'none' } });
    s.addImage({ path: ICO(o[0]), x: 0.78, y: y + 0.18, w: 0.36, h: 0.36 });
    s.addText(o[1], { x: 1.55, y: y - 0.02, w: 3.7, h: 0.78, fontFace: BODY_FONT, fontSize: 14, bold: true, color: NAVY, valign: 'middle' });
    s.addShape('line', { x: 5.4, y: y + 0.36, w: 0.35, h: 0, line: { color: RULE, width: 1.5 } });
    s.addText(o[2], { x: 5.95, y: y - 0.02, w: 6.75, h: 0.78, fontFace: BODY_FONT, fontSize: 12, color: BODY, valign: 'middle', lineSpacingMultiple: 1.15 });
  });
  footer(s, 5);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 6 — ACTEURS
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre II — Analyse & Modélisation');
  title(s, 'Cinq Acteurs du Système');

  const actors = [
    ['admin', 'Administrateur', 'Supervise l\'infrastructure globale : sites, comptes, automatisation.'],
    ['technician', 'Technicien', 'Réception des échantillons et saisie des résultats bruts.'],
    ['reception', 'Réceptionniste', 'Accueil, enregistrement des dossiers, création des demandes.'],
    ['specialist', 'Spécialiste', 'Interprète et valide les comptes-rendus médicaux.'],
    ['patient', 'Patient', 'Consulte ses résultats validés et son historique via le portail.'],
  ];
  const cw = 2.28, gap = 0.19, startX = 0.6, y = 2.15, ch = 4.2;
  actors.forEach((a, i) => {
    const x = startX + i * (cw + gap);
    s.addShape('roundRect', { x, y, w: cw, h: ch, rectRadius: 0.08, fill: { color: WHITE }, line: { color: RULE, width: 1.25 } });
    s.addShape('oval', { x: x + (cw - 0.9) / 2, y: y + 0.3, w: 0.9, h: 0.9, fill: { color: LIGHT }, line: { color: RULE, width: 1 } });
    s.addImage({ path: ICO(a[0]), x: x + (cw - 0.5) / 2, y: y + 0.5, w: 0.5, h: 0.5 });
    s.addText(a[1], { x: x + 0.12, y: y + 1.4, w: cw - 0.24, h: 0.5, fontFace: BODY_FONT, fontSize: 13, bold: true, color: NAVY, align: 'center' });
    s.addText(a[2], { x: x + 0.18, y: y + 2.0, w: cw - 0.36, h: 2.05, fontFace: BODY_FONT, fontSize: 10.5, color: BODY, align: 'center', lineSpacingMultiple: 1.2 });
  });
  footer(s, 6);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 7 — USE CASE DIAGRAM
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre II — Modélisation fonctionnelle');
  title(s, 'Diagramme de Cas d\'Utilisation');

  const iw = 1003, ih = 798, ratio = iw / ih;
  const maxW = 9.7, maxH = 4.9;
  let dw = maxW, dh = dw / ratio;
  if (dh > maxH) { dh = maxH; dw = dh * ratio; }
  const dx = (W - dw) / 2, dy = 1.95;
  s.addShape('roundRect', { x: dx - 0.15, y: dy - 0.15, w: dw + 0.3, h: dh + 0.3, rectRadius: 0.06, fill: { color: WHITE }, line: { color: RULE, width: 1.5 }, shadow: { type: 'outer', color: '1A365D', opacity: 0.18, blur: 8, offset: 3, angle: 90 } });
  s.addImage({ path: IMG('diagrams/use_case_diagram.png'), x: dx, y: dy, w: dw, h: dh });
  s.addText('Figure 2.1 — Cinq acteurs, périmètre fonctionnel complet du cycle d\'analyse', {
    x: 0.6, y: dy + dh + 0.25, w: 12.1, h: 0.4, fontFace: BODY_FONT, fontSize: 11, italic: true, color: MUTED, align: 'center',
  });
  footer(s, 7);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 8 — CLASS DIAGRAM
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: NAVY };
  sectionTag(s, 'Chapitre II — Modélisation structurelle', true);
  title(s, 'Diagramme de Classes du Noyau Métier', { dark: true });

  const iw = 956, ih = 1145, ratio = iw / ih;
  const maxH = 5.5, maxW = 5.6;
  let dh = maxH, dw = dh * ratio;
  if (dw > maxW) { dw = maxW; dh = dw / ratio; }
  const dx = 0.7, dy = 1.85;
  s.addShape('rect', { x: dx - 0.1, y: dy - 0.1, w: dw + 0.2, h: dh + 0.2, fill: { color: WHITE }, line: { type: 'none' } });
  s.addImage({ path: IMG('diagrams/diag_class.png'), x: dx, y: dy, w: dw, h: dh });

  const notes = [
    'Entités techniques (AuditLog, SessionToken, Notification…) volontairement exclues pour la lisibilité.',
    'Specialist modélisée comme entité distincte de User : attributs propres (agrément, spécialité) et séparation des préoccupations.',
    'Cycle pivot : Patient → AnalysisRequest → MedicalAnalysis → AnalysisResult, base du schéma Prisma / PostgreSQL.',
  ];
  let ny = 2.1;
  notes.forEach(n => {
    s.addShape('oval', { x: 6.75, y: ny + 0.06, w: 0.12, h: 0.12, fill: { color: SKY }, line: { type: 'none' } });
    s.addText(n, { x: 7.05, y: ny - 0.15, w: 5.6, h: 1.1, fontFace: BODY_FONT, fontSize: 12.5, color: 'CADCFC', lineSpacingMultiple: 1.25 });
    ny += 1.55;
  });
  footer(s, 8, true);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 9 — STACK TECHNIQUE
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre III — Environnement Technologique');
  title(s, 'Pile Technologique');

  const items = [
    ['TechStack/next-js-logo.png', 'Next.js', 'Rendu hybride SSR/ISR, API Routes & Server Actions'],
    ['TechStack/react-logo.png', 'React', 'Composants réutilisables, UI réactive temps réel'],
    ['TechStack/ts-logo.png', 'TypeScript', 'Typage statique strict, prévention d\'erreurs critiques'],
    ['TechStack/prisma-logo.png', 'Prisma ORM', 'Client typé, protection contre les injections SQL'],
    ['TechStack/pgres-logo.jpg', 'PostgreSQL', 'SGBDR conforme ACID pour l\'intégrité des dossiers'],
    ['TechStack/docker-logo.png', 'Docker', 'Conteneurisation, portabilité dev → production'],
    ['TechStack/jspdf-logo.png', 'jsPDF', 'Génération programmatique des comptes-rendus PDF'],
  ];
  const cw = 1.66, gap = 0.155, startX = 0.6, y = 2.15, ch = 4.35;
  items.forEach((it, i) => {
    const x = startX + i * (cw + gap);
    s.addShape('roundRect', { x, y, w: cw, h: ch, rectRadius: 0.08, fill: { color: LIGHT }, line: { type: 'none' } });
    s.addShape('roundRect', { x: x + 0.23, y: y + 0.3, w: cw - 0.46, h: cw - 0.46, rectRadius: 0.06, fill: { color: WHITE }, line: { color: RULE, width: 1 } });
    const logoPad = 0.14;
    s.addImage({ path: IMG(it[0]), x: x + 0.23 + logoPad, y: y + 0.3 + logoPad, w: cw - 0.46 - logoPad * 2, h: cw - 0.46 - logoPad * 2, sizing: { type: 'contain', w: cw - 0.46 - logoPad * 2, h: cw - 0.46 - logoPad * 2 } });
    s.addText(it[1], { x: x + 0.08, y: y + cw - 0.1, w: cw - 0.16, h: 0.4, fontFace: BODY_FONT, fontSize: 11.5, bold: true, color: NAVY, align: 'center' });
    s.addText(it[2], { x: x + 0.12, y: y + cw + 0.3, w: cw - 0.24, h: ch - cw - 0.4, fontFace: BODY_FONT, fontSize: 8.7, color: BODY, align: 'center', lineSpacingMultiple: 1.15 });
  });
  footer(s, 9);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 10 — ARCHITECTURE GLOBALE
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre IV — Implémentation');
  title(s, 'Architecture Globale de la Solution');

  const boxes = [
    ['browser', 'Client / Navigateur', 'React — UI réactive'],
    ['server', 'Next.js', 'SSR / ISR · API Routes\n& Server Actions'],
    ['server', 'Prisma ORM', 'Client typé & sécurisé'],
    ['database', 'PostgreSQL', 'Stockage relationnel\nACID'],
  ];
  const bw = 2.55, bh = 2.1, gap = 0.55, startX = 0.75, y = 2.55;
  boxes.forEach((b, i) => {
    const x = startX + i * (bw + gap);
    s.addShape('roundRect', { x, y, w: bw, h: bh, rectRadius: 0.1, fill: { color: i === 3 ? STEEL : NAVY }, line: { type: 'none' } });
    s.addImage({ path: ICO(b[0]), x: x + (bw - 0.55) / 2, y: y + 0.28, w: 0.55, h: 0.55 });
    s.addText(b[1], { x: x + 0.1, y: y + 0.95, w: bw - 0.2, h: 0.4, fontFace: BODY_FONT, fontSize: 14, bold: true, color: WHITE, align: 'center' });
    s.addText(b[2], { x: x + 0.1, y: y + 1.35, w: bw - 0.2, h: 0.65, fontFace: BODY_FONT, fontSize: 10, color: 'CADCFC', align: 'center', lineSpacingMultiple: 1.15 });
    if (i < boxes.length - 1) {
      s.addImage({ path: ICO('arrow_right'), x: x + bw + (gap - 0.35) / 2, y: y + bh / 2 - 0.18, w: 0.35, h: 0.35 });
    }
  });
  // Docker envelope
  s.addShape('roundRect', { x: startX - 0.25, y: y - 0.3, w: (bw + gap) * 3 + bw + 0.5, h: bh + 0.65, rectRadius: 0.12, fill: { type: 'none' }, line: { color: SKY, width: 2, dashType: 'dash' } });
  s.addImage({ path: ICO('docker_box'), x: startX - 0.15, y: y - 0.68, w: 0.4, h: 0.4 });
  s.addText('Conteneurisé avec Docker — environnement identique dev / production', {
    x: startX + 0.3, y: y - 0.66, w: 8, h: 0.4, fontFace: BODY_FONT, fontSize: 12, italic: true, color: STEEL, valign: 'middle',
  });
  s.addText('Application Web Progressive (PWA) — architecture applicative moderne à rendu hybride, intégrant nativement le support multilingue (Arabe / Français / Anglais) avec adaptation RTL/LTR.', {
    x: 0.75, y: 5.35, w: 11.8, h: 0.9, fontFace: BODY_FONT, fontSize: 12.5, color: BODY, italic: true, lineSpacingMultiple: 1.25, align: 'center',
  });
  footer(s, 10);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 11 — I18N / RTL-LTR
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre IV — Internationalisation');
  title(s, 'Support Multilingue & Adaptation RTL / LTR');

  const capA = 'Authentification — Arabe (RTL)';
  const capB = 'Authentification — Français (LTR)';
  placeScreenshotPair(s, 'implementations_images/1.png', capA, 'implementations_images/2.png', capB, 1.95);

  const bullets = [
    { text: 'Trois langues natives : Arabe · Français · Anglais, commutation instantanée sans rechargement.', options: { bullet: { code: '25CF' }, color: BODY, fontSize: 11.5 } },
    { text: 'Inversion automatique RTL/LTR : formulaires, menus et colonnes de tableaux se réorganisent dynamiquement.', options: { bullet: { code: '25CF' }, color: BODY, fontSize: 11.5, breakLine: true } },
  ];
  s.addText(bullets, { x: 9.15, y: 2.1, w: 3.55, h: 4.4, fontFace: BODY_FONT, lineSpacingMultiple: 1.25, paraSpaceAfter: 14, valign: 'top' });
  footer(s, 11);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 12 — TABLEAU DE BORD MULTILINGUE
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre IV — Interfaces Fonctionnelles');
  title(s, 'Tableau de Bord Opérationnel Central');

  s.addText('4 KPIs temps réel · suivi de l\'avancement par statut · journal des activités récentes (réf. REQ-YYYY-XXXXXX)', {
    x: 0.6, y: 1.62, w: 12.1, h: 0.35, fontFace: BODY_FONT, fontSize: 12, italic: true, color: MUTED,
  });

  const imgs = [
    ['implementations_images/4.png', 'Anglais'],
    ['implementations_images/5.png', 'Français'],
    ['implementations_images/6.png', 'Arabe (RTL)'],
  ];
  const cw = 3.95, gap = 0.2, startX = 0.6, y = 2.15;
  imgs.forEach((it, i) => {
    const x = startX + i * (cw + gap);
    placeContainImage(s, IMG(it[0]), x, y, cw, 4.15, 1294, 970, RULE);
    s.addText(it[1], { x, y: y + 4.2, w: cw, h: 0.35, fontFace: BODY_FONT, fontSize: 11.5, bold: true, color: NAVY, align: 'center' });
  });
  footer(s, 12);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 13 — AUTHENTIFICATION & SECURITE
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: NAVY };
  sectionTag(s, 'Chapitre IV — Sécurité', true);
  title(s, 'Module d\'Authentification', { dark: true });

  placeContainImage(s, IMG('implementations_images/3.png'), 0.75, 1.95, 3.7, 4.9, 677, 963, '2B4A78', true);

  const feats = [
    ['ban', 'Défense anti force-brute', 'Verrouillage temporaire après échecs répétés de connexion.'],
    ['fingerprint', 'Validation du compte', 'Vérification de l\'état d\'activation avant l\'ouverture de session.'],
    ['sitemap', 'Routage par rôle', 'Redirection automatique vers le tableau de bord du profil connecté.'],
  ];
  let fy = 2.15;
  feats.forEach(f => {
    s.addShape('roundRect', { x: 5.0, y: fy, w: 0.6, h: 0.6, rectRadius: 0.1, fill: { color: STEEL }, line: { type: 'none' } });
    s.addImage({ path: ICO(f[0]), x: 5.14, y: fy + 0.14, w: 0.32, h: 0.32 });
    s.addText(f[1], { x: 5.8, y: fy - 0.08, w: 6.6, h: 0.4, fontFace: BODY_FONT, fontSize: 13.5, bold: true, color: WHITE });
    s.addText(f[2], { x: 5.8, y: fy + 0.32, w: 6.6, h: 0.6, fontFace: BODY_FONT, fontSize: 11.5, color: 'CADCFC', lineSpacingMultiple: 1.2 });
    fy += 1.15;
  });
  footer(s, 13, true);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 14 — GESTION DES DEMANDES
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre IV — Interfaces Fonctionnelles');
  title(s, 'Création des Demandes d\'Analyses');

  placeContainImage(s, IMG('implementations_images/7.png'), 8.05, 1.95, 4.65, 4.85, 1003, 944, RULE);

  const bullets = [
    'Cycle de vie initial : de l\'admission administrative à la formalisation de la demande.',
    'Validation fonctionnelle des champs obligatoires en temps réel.',
    'Classification automatique selon la catégorie biomédicale sélectionnée.',
  ];
  let by = 2.1;
  bullets.forEach(b => {
    s.addShape('oval', { x: 0.6, y: by + 0.08, w: 0.14, h: 0.14, fill: { color: ROYAL }, line: { type: 'none' } });
    s.addText(b, { x: 0.95, y: by - 0.12, w: 6.7, h: 0.85, fontFace: BODY_FONT, fontSize: 13.5, color: BODY, lineSpacingMultiple: 1.3, valign: 'top' });
    by += 1.05;
  });
  footer(s, 14);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 15 — SUIVI & DOSSIER PATIENT
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre IV — Interfaces Fonctionnelles');
  title(s, 'Suivi & Consultation d\'un Dossier');

  placeScreenshotPair(s, 'implementations_images/8.png', 'Liste et historique des demandes', 'implementations_images/9.png', 'Fiche détaillée & export du compte-rendu', 1.95, true);
  footer(s, 15);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 16 — BUSINESS INTELLIGENCE
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre IV — Interfaces Fonctionnelles');
  title(s, 'Business Intelligence & Performance');

  placeContainImage(s, IMG('implementations_images/10.png'), 0.6, 2.55, 7.55, 3.9, 1294, 601, RULE);

  const stats = [
    ['gauge', 'TAT', 'Délai moyen de traitement'],
    ['chart_bar', 'Popularité', 'Examens les plus prescrits'],
    ['team', 'Classement', 'Efficacité par spécialiste'],
  ];
  let sx = 8.45;
  stats.forEach(st => {
    s.addShape('roundRect', { x: sx, y: 2.15, w: 4.25, h: 1.35, rectRadius: 0.08, fill: { color: LIGHT }, line: { type: 'none' } });
  });
  const cardY = [2.15, 3.6, 5.05];
  stats.forEach((st, i) => {
    const y = cardY[i];
    s.addShape('roundRect', { x: 8.45, y, w: 4.25, h: 1.3, rectRadius: 0.08, fill: { color: LIGHT }, line: { type: 'none' } });
    s.addShape('oval', { x: 8.65, y: y + 0.28, w: 0.72, h: 0.72, fill: { color: ROYAL }, line: { type: 'none' } });
    s.addImage({ path: ICO(st[0]), x: 8.83, y: y + 0.46, w: 0.38, h: 0.38 });
    s.addText(st[1], { x: 9.55, y: y + 0.16, w: 3.0, h: 0.4, fontFace: BODY_FONT, fontSize: 13.5, bold: true, color: NAVY });
    s.addText(st[2], { x: 9.55, y: y + 0.58, w: 3.0, h: 0.6, fontFace: BODY_FONT, fontSize: 11, color: BODY, lineSpacingMultiple: 1.15 });
  });
  footer(s, 16);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 17 — ADMINISTRATION
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre IV — Interfaces Fonctionnelles');
  title(s, 'Administration & Gestion des Utilisateurs');

  placeScreenshotPair(s, 'implementations_images/11.png', 'Panneau de gestion des comptes (rôles, statut)', 'implementations_images/12.png', 'Formulaire de création & attribution des droits', 1.95, true);
  footer(s, 17);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 18 — PORTAIL PATIENT
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: NAVY };
  sectionTag(s, 'Chapitre IV — Portail Patient', true);
  title(s, '« Mon Portail Santé »', { dark: true });

  placeContainImage(s, IMG('implementations_images/13.png'), 0.75, 1.95, 3.55, 4.9, 1147, 998, '2B4A78', true);
  placeContainImage(s, IMG('implementations_images/14.png'), 4.65, 1.95, 3.55, 4.9, 1158, 781, '2B4A78', true);

  s.addText('Tableau de bord patient', { x: 0.75, y: 6.03, w: 3.55, h: 0.35, fontFace: BODY_FONT, fontSize: 11, bold: true, color: 'CADCFC', align: 'center' });
  s.addText('Résultats — export PDF / FHIR', { x: 4.65, y: 6.03, w: 3.55, h: 0.35, fontFace: BODY_FONT, fontSize: 11, bold: true, color: 'CADCFC', align: 'center' });

  const exp = [
    ['file_export', 'Export PDF', 'Compte-rendu officiel, prêt à l\'impression.'],
    ['link', 'Export FHIR', 'Format JSON standardisé, interopérabilité santé.'],
  ];
  let ey = 2.2;
  exp.forEach(e => {
    s.addImage({ path: ICO(e[0]), x: 8.65, y: ey, w: 0.42, h: 0.42 });
    s.addText(e[1], { x: 9.2, y: ey - 0.06, w: 3.4, h: 0.35, fontFace: BODY_FONT, fontSize: 13, bold: true, color: WHITE });
    s.addText(e[2], { x: 9.2, y: ey + 0.3, w: 3.4, h: 0.55, fontFace: BODY_FONT, fontSize: 10.5, color: 'CADCFC', lineSpacingMultiple: 1.15 });
    ey += 1.05;
  });
  footer(s, 18, true);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 19 — HISTORIQUE MEDICAL
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre IV — Portail Patient');
  title(s, 'Historique Médical Chronologique');

  placeContainImage(s, IMG('implementations_images/15.png'), 0.6, 1.95, 8.3, 5.05, 1158, 781, RULE);

  s.addImage({ path: ICO('timeline'), x: 9.35, y: 2.2, w: 0.5, h: 0.5 });
  s.addShape('roundRect', { x: 9.2, y: 2.1, w: 0.7, h: 0.7, rectRadius: 0.12, fill: { color: ROYAL }, line: { type: 'none' } });
  s.addImage({ path: ICO('timeline'), x: 9.38, y: 2.28, w: 0.34, h: 0.34 });
  s.addText('Chaque événement médical — demande, prélèvement, résultat, validation — est horodaté et présenté de manière séquentielle.', {
    x: 9.2, y: 3.0, w: 3.4, h: 1.5, fontFace: BODY_FONT, fontSize: 12.5, color: BODY, lineSpacingMultiple: 1.3,
  });
  s.addText('Vue longitudinale du suivi biologique, facilitant le dialogue patient-médecin.', {
    x: 9.2, y: 4.7, w: 3.4, h: 1.2, fontFace: BODY_FONT, fontSize: 12.5, italic: true, color: STEEL, lineSpacingMultiple: 1.3,
  });
  footer(s, 19);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 20 — TESTS & VALIDATION
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Chapitre IV — Tests & Validation');
  title(s, 'Stratégie de Tests & Résultats');

  const strat = [
    ['test_tube', 'Tests unitaires', 'Composants isolés : calculs, validations de formulaires, générateurs PDF.'],
    ['bug', 'Tests d\'intégration', 'Cohérence des interactions entre modules et intégrité des flux de données.'],
    ['clipboard', 'Tests fonctionnels', 'Simulation de scénarios réels validant les cas d\'utilisation définis.'],
  ];
  const cw = 3.85, gap = 0.2, startX = 0.6, y = 1.95;
  strat.forEach((st, i) => {
    const x = startX + i * (cw + gap);
    s.addShape('roundRect', { x, y, w: cw, h: 2.05, rectRadius: 0.08, fill: { color: NAVY }, line: { type: 'none' } });
    s.addShape('roundRect', { x: x + 0.22, y: y + 0.22, w: 0.55, h: 0.55, rectRadius: 0.1, fill: { color: STEEL }, line: { type: 'none' } });
    s.addImage({ path: ICO(st[0]), x: x + 0.35, y: y + 0.35, w: 0.3, h: 0.3 });
    s.addText(st[1], { x: x + 0.22, y: y + 0.9, w: cw - 0.44, h: 0.35, fontFace: BODY_FONT, fontSize: 13.5, bold: true, color: WHITE });
    s.addText(st[2], { x: x + 0.22, y: y + 1.25, w: cw - 0.44, h: 0.7, fontFace: BODY_FONT, fontSize: 10.5, color: 'CADCFC', lineSpacingMultiple: 1.2 });
  });

  const results = [
    'Conformité fonctionnelle — cas d\'utilisation validés avec succès',
    'Sécurité des données — RBAC testé et confirmé',
    'Performance & stabilité — temps de réponse conformes',
    'Compatibilité multilingue — i18n et RTL/LTR validés',
  ];
  let ry = 4.35;
  results.forEach(r => {
    s.addImage({ path: ICO('check'), x: 0.65, y: ry, w: 0.32, h: 0.32 });
    s.addText(r, { x: 1.1, y: ry - 0.04, w: 11.2, h: 0.4, fontFace: BODY_FONT, fontSize: 13, color: BODY, valign: 'middle' });
    ry += 0.55;
  });
  footer(s, 20);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 21 — CONCLUSION / BILAN
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: NAVY };
  sectionTag(s, 'Conclusion Générale', true);
  title(s, 'Bilan du Travail Réalisé', { dark: true });

  s.addText('L\'objectif principal — concevoir et développer une application web complète, modulaire et sécurisée pour la gestion des laboratoires médicaux — a été pleinement atteint.', {
    x: 0.6, y: 1.75, w: 11.9, h: 0.9, fontFace: BODY_FONT, fontSize: 15, italic: true, color: 'CADCFC', lineSpacingMultiple: 1.25,
  });

  const pillars = [
    ['globe', 'Interface réactive & multilingue', 'React + Next.js, 3 langues, adaptation RTL/LTR automatique.'],
    ['lock', 'Fiabilité & intégrité des données', 'Prisma + PostgreSQL : intégrité référentielle pour données de santé sensibles.'],
    ['link', 'Interopérabilité & aide à la décision', 'Détection d\'anomalies (anomalyScore) et ouverture vers le standard HL7/FHIR.'],
  ];
  const cw = 3.85, gap = 0.2, startX = 0.6, y = 3.05;
  pillars.forEach((p, i) => {
    const x = startX + i * (cw + gap);
    s.addShape('roundRect', { x, y, w: cw, h: 3.35, rectRadius: 0.08, fill: { color: '15294A' }, line: { type: 'none' } });
    s.addShape('roundRect', { x: x + 0.22, y: y + 0.24, w: 0.6, h: 0.6, rectRadius: 0.1, fill: { color: ROYAL }, line: { type: 'none' } });
    s.addImage({ path: ICO(p[0]), x: x + 0.36, y: y + 0.38, w: 0.32, h: 0.32 });
    s.addText(p[1], { x: x + 0.22, y: y + 1.0, w: cw - 0.44, h: 0.75, fontFace: BODY_FONT, fontSize: 13.5, bold: true, color: WHITE, lineSpacingMultiple: 1.15 });
    s.addText(p[2], { x: x + 0.22, y: y + 1.85, w: cw - 0.44, h: 1.35, fontFace: BODY_FONT, fontSize: 11, color: 'CADCFC', lineSpacingMultiple: 1.25 });
  });
  footer(s, 21, true);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 22 — PERSPECTIVES
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Conclusion — Perspectives');
  title(s, 'Perspectives d\'Évolution');

  const persp = [
    ['link', 'Interopérabilité automates', 'Protocoles HL7 v2 / ASTM E1394 : communication directe avec les automates d\'analyse.'],
    ['brain', 'Intelligence Artificielle', 'Entraînement sur données réelles pour affiner la détection d\'anomalies et l\'aide au diagnostic.'],
    ['mobile', 'Application mobile native', 'Portail Patient iOS / Android avec notifications push temps réel.'],
  ];
  const cw = 3.85, gap = 0.2, startX = 0.6, y = 2.0;
  persp.forEach((p, i) => {
    const x = startX + i * (cw + gap);
    s.addShape('roundRect', { x, y, w: cw, h: 3.55, rectRadius: 0.08, fill: { color: LIGHT }, line: { type: 'none' } });
    s.addShape('roundRect', { x: x + 0.22, y: y + 0.24, w: 0.62, h: 0.62, rectRadius: 0.1, fill: { color: STEEL }, line: { type: 'none' } });
    s.addImage({ path: ICO(p[0]), x: x + 0.36, y: y + 0.38, w: 0.34, h: 0.34 });
    s.addText(p[1], { x: x + 0.22, y: y + 1.05, w: cw - 0.44, h: 0.75, fontFace: BODY_FONT, fontSize: 14, bold: true, color: NAVY, lineSpacingMultiple: 1.15 });
    s.addText(p[2], { x: x + 0.22, y: y + 1.85, w: cw - 0.44, h: 1.6, fontFace: BODY_FONT, fontSize: 11.5, color: BODY, lineSpacingMultiple: 1.3 });
  });

  s.addText('SmartLab pose les fondements d\'un écosystème numérique de santé performant et évolutif, capable d\'accompagner la transformation digitale des laboratoires d\'analyses médicales.', {
    x: 0.6, y: 5.85, w: 12.1, h: 0.75, fontFace: BODY_FONT, fontSize: 12.5, italic: true, color: STEEL, align: 'center', lineSpacingMultiple: 1.25,
  });
  footer(s, 22);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 23 — MERCI / QUESTIONS
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: NAVY };
  s.addShape('line', { x: 0.9, y: 0.85, w: 0, h: 5.9, line: { color: '2B4A78', width: 1 } });
  s.addShape('roundRect', { x: 0.9, y: 2.55, w: 1.0, h: 1.0, rectRadius: 0.16, fill: { color: ROYAL }, line: { type: 'none' } });
  s.addImage({ path: ICO('question'), x: 1.12, y: 2.77, w: 0.56, h: 0.56 });
  s.addText('Merci de votre attention', { x: 2.15, y: 2.5, w: 10.2, h: 0.85, fontFace: TITLE_FONT, fontSize: 40, bold: true, color: WHITE });
  s.addText('Questions & Discussion', { x: 2.18, y: 3.4, w: 10.2, h: 0.5, fontFace: BODY_FONT, fontSize: 18, italic: true, color: 'CADCFC' });
  s.addShape('line', { x: 2.18, y: 4.15, w: 4.2, h: 0, line: { color: SKY, width: 2 } });
  s.addText([
    { text: 'Mohamed Sidi Ely Weiss', options: { color: WHITE, bold: true, fontSize: 14 } },
    { text: '   ·   SmartLab — Gestion des Laboratoires Médicaux', options: { color: '8FA8CC', fontSize: 13 } },
  ], { x: 2.18, y: 4.45, w: 10, h: 0.4, fontFace: BODY_FONT });
  s.addText('Université Libanaise Internationale — Année Universitaire 2025/2026', {
    x: 2.18, y: 4.85, w: 10, h: 0.35, fontFace: BODY_FONT, fontSize: 11.5, color: '6C89B8',
  });
}

// ── Helper functions (declared after use is fine in JS due to hoisting for function decls,
//    but these are used inside slide blocks above at build time — placed below, hoisted) ──
function placeContainImage(slide, imgPath, x, y, boxW, boxH, iw, ih, borderColor, darkFrame = false) {
  const ratio = iw / ih;
  let dw = boxW, dh = dw / ratio;
  if (dh > boxH) { dh = boxH; dw = dh * ratio; }
  const dx = x + (boxW - dw) / 2, dy = y + (boxH - dh) / 2;
  slide.addShape('roundRect', {
    x, y, w: boxW, h: boxH, rectRadius: 0.06,
    fill: { color: darkFrame ? '15294A' : WHITE },
    line: { color: borderColor, width: 1.25 },
  });
  slide.addImage({ path: imgPath, x: dx, y: dy, w: dw, h: dh });
}

function placeScreenshotPair(slide, imgA, capA, imgB, capB, y, wide = false) {
  const cw = wide ? 5.85 : 5.85, gap = 0.4, startX = 0.6, boxH = 4.35;
  const dims = { 'implementations_images/1.png': [677, 963], 'implementations_images/2.png': [677, 963],
    'implementations_images/8.png': [1294, 601], 'implementations_images/9.png': [1320, 970],
    'implementations_images/11.png': [1120, 442], 'implementations_images/12.png': [1125, 631] };
  [[imgA, capA, startX], [imgB, capB, startX + cw + gap]].forEach(([img, cap, x]) => {
    const [iw, ih] = dims[img] || [1000, 700];
    placeContainImage(slide, IMG(img), x, y, cw, boxH, iw, ih, RULE);
    slide.addText(cap, { x, y: y + boxH + 0.15, w: cw, h: 0.5, fontFace: BODY_FONT, fontSize: 11.5, italic: true, color: MUTED, align: 'center' });
  });
}

pres.writeFile({ fileName: '/home/sidi-doueida-xps-15/Documents/pfe_weis/SmartLab_Deck_Source/package/output_pptx/SmartLab_Soutenance.pptx' }).then(() => {
  console.log('DONE');
}).catch(e => { console.error(e); process.exit(1); });
