const React = require('react');
const ReactDOMServer = require('react-dom/server');
const sharp = require('sharp');
const fs = require('fs');
const path = require('path');

const fa = require('react-icons/fa6');
const md = require('react-icons/md');
const gi = require('react-icons/gi');
const bs = require('react-icons/bs');
const io = require('react-icons/io5');

const OUT = path.join(__dirname, 'icons');
if (!fs.existsSync(OUT)) fs.mkdirSync(OUT, { recursive: true });

// name -> [component, color]
const icons = {
  // problem icons
  db_scatter: [fa.FaDatabase, 'FFFFFF'],
  clock_flow: [fa.FaClockRotateLeft, 'FFFFFF'],
  shield_alert: [fa.FaShieldHalved, 'FFFFFF'],
  phone_alert: [fa.FaPhoneSlash, 'FFFFFF'],
  // objectives
  dashboard: [fa.FaChartLine, 'FFFFFF'],
  lock: [fa.FaLock, 'FFFFFF'],
  sitemap: [fa.FaSitemap, 'FFFFFF'],
  team: [fa.FaUserGroup, 'FFFFFF'],
  bell: [fa.FaBell, 'FFFFFF'],
  // actors
  admin: [fa.FaUserGear, '2B6CB0'],
  technician: [fa.FaFlaskVial, '2B6CB0'],
  reception: [fa.FaAddressCard, '2B6CB0'],
  specialist: [fa.FaUserDoctor, '2B6CB0'],
  patient: [fa.FaUser, '2B6CB0'],
  // architecture
  browser: [fa.FaWindowMaximize, 'FFFFFF'],
  server: [fa.FaServer, 'FFFFFF'],
  database: [fa.FaDatabase, 'FFFFFF'],
  docker_box: [fa.FaBox, '1A365D'],
  arrow_right: [fa.FaArrowRight, '2B6CB0'],
  // i18n / security
  globe: [fa.FaGlobe, 'FFFFFF'],
  fingerprint: [fa.FaFingerprint, 'FFFFFF'],
  ban: [fa.FaBan, 'FFFFFF'],
  toggle: [fa.FaToggleOn, 'FFFFFF'],
  // features
  clipboard: [fa.FaClipboardList, 'FFFFFF'],
  chart_bar: [fa.FaChartColumn, 'FFFFFF'],
  users_cog: [fa.FaUsersGear, 'FFFFFF'],
  file_export: [fa.FaFileExport, 'FFFFFF'],
  timeline: [fa.FaTimeline, 'FFFFFF'],
  vial: [fa.FaVial, 'FFFFFF'],
  // testing
  check: [fa.FaCircleCheck, '2F855A'],
  test_tube: [fa.FaFlask, 'FFFFFF'],
  bug: [fa.FaBug, 'FFFFFF'],
  gauge: [fa.FaGaugeHigh, 'FFFFFF'],
  // conclusion / perspectives
  rocket: [fa.FaRocket, 'FFFFFF'],
  brain: [fa.FaBrain, 'FFFFFF'],
  mobile: [fa.FaMobileScreenButton, 'FFFFFF'],
  link: [fa.FaLink, 'FFFFFF'],
  flag: [fa.FaFlagCheckered, 'FFFFFF'],
  quote: [fa.FaQuoteLeft, 'FFFFFF'],
  heartbeat: [fa.FaHeartPulse, 'FFFFFF'],
  question: [fa.FaCircleQuestion, 'FFFFFF'],
};

(async () => {
  for (const [name, [Comp, color]] of Object.entries(icons)) {
    const svg = ReactDOMServer.renderToStaticMarkup(
      React.createElement(Comp, { size: 256, color: `#${color}` })
    );
    const fullSvg = `<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 512 512">${svg.replace(/<svg[^>]*>|<\/svg>/g, '')}</svg>`;
    // react-icons already outputs a full svg with viewBox 0 0 512 512 typically; just rasterize directly
    const buf = await sharp(Buffer.from(svg)).resize(256, 256).png().toBuffer();
    fs.writeFileSync(path.join(OUT, `${name}.png`), buf);
    console.log('wrote', name);
  }
})();
