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
    ['06', 'Bilan & Perspectives', 'Synthèse du travail et perspectives d\'évolution'],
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
  sectionTag(s, 'Introduction');
  title(s, 'Contexte Général');

  const points = [
    ['globe', 'Transformation numérique', 'Enjeu majeur des systèmes de santé contemporains'],
    ['test_tube', 'Laboratoires biomédicaux', 'Acteurs centraux de la chaîne diagnostique'],
    ['bug', 'Systèmes traditionnels', 'Inadaptés aux exigences modernes de rapidité et sécurité'],
    ['dashboard', 'SmartLab', 'Système intégré pour la gestion du cycle de vie des analyses'],
  ];
  const startY = 2.1, rowH = 1.1;
  points.forEach((p, i) => {
    const y = startY + i * rowH;
    s.addShape('roundRect', { x: 0.6, y, w: 0.6, h: 0.6, rectRadius: 0.1, fill: { color: ROYAL }, line: { type: 'none' } });
    s.addImage({ path: ICO(p[0]), x: 0.78, y: y + 0.18, w: 0.36, h: 0.36 });
    s.addText(p[1], { x: 1.4, y: y - 0.05, w: 3.5, h: 0.7, fontFace: BODY_FONT, fontSize: 14, bold: true, color: NAVY, valign: 'middle' });
    s.addText(p[2], { x: 5.2, y: y - 0.05, w: 7.5, h: 0.7, fontFace: BODY_FONT, fontSize: 12, color: BODY, valign: 'middle' });
  });
  footer(s, 3);
}


// ════════════════════════════════════════════════════════════════
// SLIDE 4 — OBJECTIFS (5 rows)
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Objectifs');
  title(s, 'Cinq Axes Opérationnels de SmartLab');

  const objs = [
    ['dashboard', 'Pilotage stratégique', 'Tableau de bord temps réel'],
    ['lock', 'Sécurité & habilitations', 'Authentification & RBAC (5 rôles)'],
    ['sitemap', 'Architecture multi-site', 'Gestion multi-sites'],
    ['team', 'Allocation des ressources', 'Cartographie des compétences'],
    ['bell', 'Numérisation & alertes', 'Cycle complet + notifications'],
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
  footer(s, 4);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 5 — ACTEURS
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Analyse & Modélisation');
  title(s, 'Cinq Acteurs du Système');

  const actors = [
    ['admin', 'Administrateur', 'Supervise infrastructure'],
    ['technician', 'Technicien', 'Échantillons & résultats'],
    ['reception', 'Réceptionniste', 'Accueil & demandes'],
    ['specialist', 'Spécialiste', 'Interprétation & validation'],
    ['patient', 'Patient', 'Consultation portail'],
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
  footer(s, 5);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 6 — USE CASE DIAGRAM
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Modélisation fonctionnelle');
  title(s, 'Diagramme de Cas d\'Utilisation');

  // Real image dimensions: 1049 × 854 (landscape ratio ≈ 1.228)
  const iw = 1049, ih = 854, ratio = iw / ih;
  const maxW = 12.5, maxH = 5.6;
  let dw = maxW, dh = dw / ratio;
  if (dh > maxH) { dh = maxH; dw = dh * ratio; }
  const dx = (W - dw) / 2, dy = 1.55;
  s.addShape('roundRect', { x: dx - 0.15, y: dy - 0.15, w: dw + 0.3, h: dh + 0.3, rectRadius: 0.06, fill: { color: WHITE }, line: { color: RULE, width: 1.5 }, shadow: { type: 'outer', color: '1A365D', opacity: 0.18, blur: 8, offset: 3, angle: 90 } });
  s.addImage({ path: IMG('diagrams/use_case_diagram.png'), x: dx, y: dy, w: dw, h: dh });
  s.addText('Figure 2.1 — Cinq acteurs, périmètre fonctionnel complet du cycle d\'analyse', {
    x: 0.6, y: dy + dh + 0.22, w: 12.1, h: 0.4, fontFace: BODY_FONT, fontSize: 11, italic: true, color: MUTED, align: 'center',
  });
  footer(s, 6);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 7 — CLASS DIAGRAM
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: NAVY };
  sectionTag(s, 'Modélisation structurelle', true);
  title(s, 'Diagramme de Classes du Noyau Métier', { dark: true });

  // Real image dimensions: 978 × 684 (landscape ratio ≈ 1.43)
  const iw = 978, ih = 684, ratio = iw / ih;
  const maxW = 12.5, maxH = 5.3;
  let dw = maxW, dh = dw / ratio;
  if (dh > maxH) { dh = maxH; dw = dh * ratio; }
  const dx = (W - dw) / 2, dy = 1.55;
  s.addShape('rect', { x: dx - 0.18, y: dy - 0.15, w: dw + 0.36, h: dh + 0.3, fill: { color: WHITE }, line: { type: 'none' } });
  s.addImage({ path: IMG('diagrams/diag_class.png'), x: dx, y: dy, w: dw, h: dh });
  s.addText('Noyau métier fonctionnel — entités techniques exclues pour la lisibilité', {
    x: 0.6, y: dy + dh + 0.22, w: 12.1, h: 0.4, fontFace: BODY_FONT, fontSize: 11, italic: true, color: 'CADCFC', align: 'center',
  });
  footer(s, 7, true);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 8 — STACK TECHNIQUE
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Environnement Technologique');
  title(s, 'Pile Technologique');

  const items = [
    ['TechStack/next-js-logo.png', 'Next.js', 'Rendu hybride SSR/ISR'],
    ['TechStack/react-logo.png', 'React', 'UI réactive temps réel'],
    ['TechStack/ts-logo.png', 'TypeScript', 'Typage statique strict'],
    ['TechStack/prisma-logo.png', 'Prisma ORM', 'Client typé sécurisé'],
    ['TechStack/pgres-logo.jpg', 'PostgreSQL', 'SGBDR conforme ACID'],
  ];
  const cw = 2.35, gap = 0.2, startX = 0.6, y = 2.15, ch = 4.35;
  items.forEach((it, i) => {
    const x = startX + i * (cw + gap);
    s.addShape('roundRect', { x, y, w: cw, h: ch, rectRadius: 0.08, fill: { color: LIGHT }, line: { type: 'none' } });
    s.addShape('roundRect', { x: x + 0.23, y: y + 0.3, w: cw - 0.46, h: cw - 0.46, rectRadius: 0.06, fill: { color: WHITE }, line: { color: RULE, width: 1 } });
    const logoPad = 0.14;
    s.addImage({ path: IMG(it[0]), x: x + 0.23 + logoPad, y: y + 0.3 + logoPad, w: cw - 0.46 - logoPad * 2, h: cw - 0.46 - logoPad * 2, sizing: { type: 'contain', w: cw - 0.46 - logoPad * 2, h: cw - 0.46 - logoPad * 2 } });
    s.addText(it[1], { x: x + 0.08, y: y + cw - 0.1, w: cw - 0.16, h: 0.4, fontFace: BODY_FONT, fontSize: 11.5, bold: true, color: NAVY, align: 'center' });
    s.addText(it[2], { x: x + 0.12, y: y + cw + 0.3, w: cw - 0.24, h: ch - cw - 0.4, fontFace: BODY_FONT, fontSize: 8.7, color: BODY, align: 'center', lineSpacingMultiple: 1.15 });
  });
  footer(s, 8);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 9 — ARCHITECTURE GLOBALE
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Implémentation');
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
  s.addText('PWA — rendu hybride, multilingue (Arabe/Français/Anglais), adaptation RTL/LTR.', {
    x: 0.75, y: 5.35, w: 11.8, h: 0.5, fontFace: BODY_FONT, fontSize: 12, color: BODY, italic: true, align: 'center',
  });
  footer(s, 9);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 10 — AUTHENTIFICATION : MULTILINGUE & SÉCURISÉE
// (combiné : i18n RTL/LTR + module sécurité)
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: NAVY };
  sectionTag(s, 'Authentification — Internationalisation & Sécurité', true);
  title(s, 'Module d\'Authentification — Multilingue & Sécurisé', { dark: true });

  // ── 3 portrait screenshots side by side (677×963 each) ──
  const imgs10 = [
    ['implementations_images/1.png', 'Arabe (RTL)'],
    ['implementations_images/2.png', 'Français (LTR)'],
    ['implementations_images/3.png', 'Interface Sécurisée'],
  ];
  const cw10 = 3.6, gap10 = 0.35, startX10 = (W - (3 * cw10 + 2 * gap10)) / 2;
  const boxH10 = 4.55, imgY10 = 1.65;
  imgs10.forEach((it, i) => {
    const x = startX10 + i * (cw10 + gap10);
    // dark frame with subtle border
    s.addShape('roundRect', { x, y: imgY10, w: cw10, h: boxH10, rectRadius: 0.07,
      fill: { color: '15294A' }, line: { color: '2B4A78', width: 1.5 } });
    // contain image: 677×963 ratio ≈ 0.703
    const ratio10 = 677 / 963;
    let dw10 = cw10 - 0.2, dh10 = dw10 / ratio10;
    if (dh10 > boxH10 - 0.2) { dh10 = boxH10 - 0.2; dw10 = dh10 * ratio10; }
    const dx10 = x + (cw10 - dw10) / 2, dy10 = imgY10 + (boxH10 - dh10) / 2;
    s.addImage({ path: IMG(it[0]), x: dx10, y: dy10, w: dw10, h: dh10 });
    // caption
    s.addText(it[1], { x, y: imgY10 + boxH10 + 0.12, w: cw10, h: 0.32,
      fontFace: BODY_FONT, fontSize: 11.5, bold: true, color: 'CADCFC', align: 'center' });
  });

  // ── Security feature badges at the bottom ──
  const feats10 = [
    ['ban', 'Anti force-brute'],
    ['fingerprint', 'Validation compte'],
    ['sitemap', 'Routage par rôle'],
    ['globe', '3 langues · RTL/LTR'],
  ];
  const fw = 2.9, fgap = 0.28, fstartX = (W - (4 * fw + 3 * fgap)) / 2, fy10 = 6.62;
  feats10.forEach((f, i) => {
    const fx = fstartX + i * (fw + fgap);
    s.addShape('roundRect', { x: fx, y: fy10, w: fw, h: 0.6, rectRadius: 0.08,
      fill: { color: STEEL }, line: { type: 'none' } });
    s.addImage({ path: ICO(f[0]), x: fx + 0.14, y: fy10 + 0.14, w: 0.32, h: 0.32 });
    s.addText(f[1], { x: fx + 0.55, y: fy10 + 0.1, w: fw - 0.65, h: 0.4,
      fontFace: BODY_FONT, fontSize: 11, bold: true, color: WHITE, valign: 'middle' });
  });
  footer(s, 10, true);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 11 — TABLEAU DE BORD
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Interfaces Fonctionnelles');
  title(s, 'Tableau de Bord Opérationnel Central');

  s.addText('Vue Français — 4 KPIs temps réel · suivi par statut · journal activités', {
    x: 0.6, y: 1.62, w: 12.1, h: 0.35, fontFace: BODY_FONT, fontSize: 12, italic: true, color: MUTED,
  });

  // Single large French dashboard: 5.png — real size 1294×832, ratio ≈ 1.556
  placeContainImage(s, IMG('implementations_images/5.png'), 0.55, 1.95, 9.0, 4.9, 1294, 832, RULE);

  // Feature list on the right
  const feats11 = [
    ['dashboard', '4 KPIs clés', 'Analyses en attente, traitées, taux de complétion, délai TAT.'],
    ['chart_bar', 'Suivi par statut', 'Répartition visuelle des demandes en cours.'],
    ['bell', 'Journal activités', 'Historique temps réel des actions utilisateurs.'],
  ];
  let fy11 = 2.1;
  feats11.forEach(f => {
    s.addShape('roundRect', { x: 9.85, y: fy11, w: 0.58, h: 0.58, rectRadius: 0.1,
      fill: { color: ROYAL }, line: { type: 'none' } });
    s.addImage({ path: ICO(f[0]), x: 9.99, y: fy11 + 0.13, w: 0.3, h: 0.3 });
    s.addText(f[1], { x: 10.55, y: fy11 - 0.04, w: 2.55, h: 0.35,
      fontFace: BODY_FONT, fontSize: 12, bold: true, color: NAVY });
    s.addText(f[2], { x: 10.55, y: fy11 + 0.3, w: 2.55, h: 0.65,
      fontFace: BODY_FONT, fontSize: 9.5, color: BODY, lineSpacingMultiple: 1.2 });
    fy11 += 1.55;
  });
  footer(s, 11);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 12 — GESTION DES DEMANDES
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Interfaces Fonctionnelles');
  title(s, 'Création des Demandes d\'Analyses');

  // Image 7.png — real size 1003×944 (ratio ≈ 1.062, nearly square)
  // Place large on the left: box 7.8" wide × 5.25" tall
  placeContainImage(s, IMG('implementations_images/7.png'), 0.5, 1.9, 7.8, 5.25, 1003, 944, RULE);

  // 3 feature cards stacked on the right
  const bullets12 = [
    ['sitemap', 'Cycle de vie complet', 'De l\'admission du patient à la formalisation de la demande.'],
    ['check', 'Validation temps réel', 'Vérification des champs obligatoires à la saisie.'],
    ['clipboard', 'Classification auto', 'Catégorisation automatique par type d\'analyse.'],
  ];
  let by12 = 2.05;
  bullets12.forEach(b => {
    s.addShape('roundRect', { x: 8.6, y: by12, w: 4.45, h: 1.5, rectRadius: 0.08,
      fill: { color: LIGHT }, line: { type: 'none' } });
    s.addShape('roundRect', { x: 8.8, y: by12 + 0.2, w: 0.55, h: 0.55, rectRadius: 0.09,
      fill: { color: ROYAL }, line: { type: 'none' } });
    s.addImage({ path: ICO(b[0]), x: 8.94, y: by12 + 0.34, w: 0.27, h: 0.27 });
    s.addText(b[1], { x: 9.5, y: by12 + 0.18, w: 3.35, h: 0.38,
      fontFace: BODY_FONT, fontSize: 12.5, bold: true, color: NAVY });
    s.addText(b[2], { x: 9.5, y: by12 + 0.56, w: 3.35, h: 0.78,
      fontFace: BODY_FONT, fontSize: 10.5, color: BODY, lineSpacingMultiple: 1.2 });
    by12 += 1.65;
  });
  footer(s, 12);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 13 — SUIVI & DOSSIER PATIENT
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Interfaces Fonctionnelles');
  title(s, 'Suivi & Consultation d\'un Dossier');

  // Left Column: List screenshot 8.png (1294×601, ratio 2.153)
  placeContainImage(s, IMG('implementations_images/8.png'), 0.6, 1.8, 5.8, 2.7, 1294, 601, RULE);
  s.addText('Liste & historique des demandes', {
    x: 0.6, y: 4.55, w: 5.8, h: 0.3, fontFace: BODY_FONT, fontSize: 11, italic: true, color: MUTED, align: 'center',
  });

  // Left Column: Key points stacked under the list screenshot
  const pts13 = [
    ['clock_flow', 'Statuts en temps réel', 'Suivi du cycle : PENDING → IN_PROGRESS → COMPLETED → VALIDATED.'],
    ['file_export', 'Export compte-rendu', 'Téléchargement direct en PDF du rapport officiel signé.'],
  ];
  let py13 = 4.95;
  pts13.forEach(p => {
    s.addShape('roundRect', { x: 0.6, y: py13, w: 0.52, h: 0.52, rectRadius: 0.08, fill: { color: ROYAL }, line: { type: 'none' } });
    s.addImage({ path: ICO(p[0]), x: 0.74, y: py13 + 0.13, w: 0.26, h: 0.26 });
    s.addText(p[1], { x: 1.25, y: py13 - 0.04, w: 5.15, h: 0.3, fontFace: BODY_FONT, fontSize: 12, bold: true, color: NAVY });
    s.addText(p[2], { x: 1.25, y: py13 + 0.26, w: 5.15, h: 0.35, fontFace: BODY_FONT, fontSize: 9.5, color: BODY });
    py13 += 0.95;
  });

  // Right Column: Detail screenshot 9.png (1320×970, ratio 1.361) — made large and highly visible
  placeContainImage(s, IMG('implementations_images/9.png'), 6.8, 1.8, 5.9, 4.8, 1320, 970, RULE);
  s.addText('Fiche détaillée & actions de validation', {
    x: 6.8, y: 6.65, w: 5.9, h: 0.3, fontFace: BODY_FONT, fontSize: 11, italic: true, color: MUTED, align: 'center',
  });

  footer(s, 13);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 14 — BUSINESS INTELLIGENCE
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Interfaces Fonctionnelles');
  title(s, 'Business Intelligence & Performance');

  // 10.png: real size 1320×970 (ratio ≈ 1.361) — was incorrectly coded as 1294×601
  placeContainImage(s, IMG('implementations_images/10.png'), 0.5, 1.72, 8.5, 5.4, 1320, 970, RULE);

  const stats = [
    ['gauge', 'TAT moyen', 'Délai de traitement par analyse.'],
    ['chart_bar', 'Popularité', 'Examens les plus prescrits.'],
    ['team', 'Performance', 'Classement par spécialiste.'],
    ['heartbeat', 'Taux d\'anomalie', 'Détection automatique des résultats anormaux.'],
  ];
  const cardY14 = [1.72, 2.95, 4.18, 5.41];
  stats.forEach((st, i) => {
    const y = cardY14[i];
    s.addShape('roundRect', { x: 9.2, y, w: 3.85, h: 1.1, rectRadius: 0.08, fill: { color: LIGHT }, line: { type: 'none' } });
    s.addShape('oval', { x: 9.38, y: y + 0.19, w: 0.68, h: 0.68, fill: { color: ROYAL }, line: { type: 'none' } });
    s.addImage({ path: ICO(st[0]), x: 9.55, y: y + 0.36, w: 0.34, h: 0.34 });
    s.addText(st[1], { x: 10.2, y: y + 0.1, w: 2.65, h: 0.35, fontFace: BODY_FONT, fontSize: 12, bold: true, color: NAVY });
    s.addText(st[2], { x: 10.2, y: y + 0.46, w: 2.65, h: 0.52, fontFace: BODY_FONT, fontSize: 9.5, color: BODY, lineSpacingMultiple: 1.15 });
  });
  footer(s, 14);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 15 — ADMINISTRATION
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Interfaces Fonctionnelles');
  title(s, 'Administration & Gestion des Utilisateurs');

  // 11.png: 1120×442 (very wide banner, ratio 2.53) — top strip
  placeContainImage(s, IMG('implementations_images/11.png'), 0.55, 1.72, 12.2, 2.55, 1120, 442, RULE);
  s.addText('Panneau de gestion des comptes — rôles & statuts', {
    x: 0.55, y: 4.33, w: 12.2, h: 0.28, fontFace: BODY_FONT, fontSize: 10.5, italic: true, color: MUTED, align: 'center',
  });

  // 12.png: 1125×631 (ratio 1.783) — bottom detail, left side
  placeContainImage(s, IMG('implementations_images/12.png'), 0.55, 4.68, 7.0, 2.42, 1125, 631, RULE);
  s.addText('Formulaire de création & attribution des droits', {
    x: 0.55, y: 7.14, w: 7.0, h: 0.25, fontFace: BODY_FONT, fontSize: 10, italic: true, color: MUTED, align: 'center',
  });

  // Feature highlights right side
  const feats15 = [
    ['lock', 'RBAC — 5 rôles', 'Admin · Technicien · Spécialiste · Réceptionniste · Patient.'],
    ['toggle', 'Activation/Blocage', 'Contrôle du statut de chaque compte utilisateur.'],
  ];
  let fy15 = 4.85;
  feats15.forEach(f => {
    s.addShape('roundRect', { x: 7.8, y: fy15, w: 5.2, h: 1.0, rectRadius: 0.08, fill: { color: LIGHT }, line: { type: 'none' } });
    s.addShape('roundRect', { x: 8.0, y: fy15 + 0.2, w: 0.55, h: 0.55, rectRadius: 0.08, fill: { color: ROYAL }, line: { type: 'none' } });
    s.addImage({ path: ICO(f[0]), x: 8.14, y: fy15 + 0.34, w: 0.27, h: 0.27 });
    s.addText(f[1], { x: 8.7, y: fy15 + 0.12, w: 4.1, h: 0.32, fontFace: BODY_FONT, fontSize: 12, bold: true, color: NAVY });
    s.addText(f[2], { x: 8.7, y: fy15 + 0.46, w: 4.1, h: 0.42, fontFace: BODY_FONT, fontSize: 9.5, color: BODY });
    fy15 += 1.1;
  });
  footer(s, 15);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 16 — PORTAIL PATIENT
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: NAVY };
  sectionTag(s, 'Portail Patient', true);
  title(s, '« Mon Portail Santé »', { dark: true });

  // 13.png: 1147×998 (ratio 1.149) — larger boxes, use more of the slide
  placeContainImage(s, IMG('implementations_images/13.png'), 0.5, 1.62, 5.5, 5.35, 1147, 998, '2B4A78', true);
  // 14.png: 1158×781 (ratio 1.483)
  placeContainImage(s, IMG('implementations_images/14.png'), 6.3, 1.62, 5.5, 5.35, 1158, 781, '2B4A78', true);

  s.addText('Tableau de bord patient', { x: 0.5, y: 7.03, w: 5.5, h: 0.3, fontFace: BODY_FONT, fontSize: 11, bold: true, color: 'CADCFC', align: 'center' });
  s.addText('Résultats — export PDF / FHIR', { x: 6.3, y: 7.03, w: 5.5, h: 0.3, fontFace: BODY_FONT, fontSize: 11, bold: true, color: 'CADCFC', align: 'center' });
  footer(s, 16, true);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 17 — HISTORIQUE MEDICAL
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Portail Patient');
  title(s, 'Historique Médical Chronologique');

  // 15.png: 1158×781 (ratio ≈ 1.483) — use most of slide width
  placeContainImage(s, IMG('implementations_images/15.png'), 0.5, 1.65, 9.2, 5.5, 1158, 781, RULE);

  // Right-side feature cards (fixed: removed duplicate icon)
  const feats17 = [
    ['timeline', 'Chronologie', 'Événements horodatés : demande, prélèvement, résultat, validation.'],
    ['patient', 'Vue longitudinale', 'Facilite le dialogue patient-médecin sur l\'historique complet.'],
  ];
  let fy17 = 2.0;
  feats17.forEach(f => {
    s.addShape('roundRect', { x: 9.95, y: fy17, w: 3.1, h: 2.15, rectRadius: 0.08, fill: { color: LIGHT }, line: { type: 'none' } });
    s.addShape('roundRect', { x: 10.12, y: fy17 + 0.18, w: 0.58, h: 0.58, rectRadius: 0.09, fill: { color: ROYAL }, line: { type: 'none' } });
    s.addImage({ path: ICO(f[0]), x: 10.27, y: fy17 + 0.33, w: 0.28, h: 0.28 });
    s.addText(f[1], { x: 10.12, y: fy17 + 0.88, w: 2.75, h: 0.38, fontFace: BODY_FONT, fontSize: 12.5, bold: true, color: NAVY });
    s.addText(f[2], { x: 10.12, y: fy17 + 1.3, w: 2.75, h: 0.72, fontFace: BODY_FONT, fontSize: 10, color: BODY, lineSpacingMultiple: 1.2 });
    fy17 += 2.35;
  });
  footer(s, 17);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 18 — CONCLUSION / BILAN
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: NAVY };
  sectionTag(s, 'Conclusion', true);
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
  footer(s, 18, true);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 19 — PERSPECTIVES
// ════════════════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  sectionTag(s, 'Perspectives');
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
  footer(s, 19);
}

// ════════════════════════════════════════════════════════════════
// SLIDE 20 — MERCI / QUESTIONS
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
