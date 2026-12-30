
const svg = (p, s = 22) =>
  `<svg width="${s}" height="${s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${p}</svg>`;

const arrow = svg('<path d="M5 12h14M13 6l6 6-6 6"/>', 18);
const backArrow = svg('<path d="M19 12H5M11 6l-6 6 6 6"/>', 18);

const feats = [
  {
    name: 'URL Checker',
    desc: 'Identify suspicious links and detect potential phishing threats before you visit.',
    tag: 'Browse with confidence. Know your links before you click.',
    icon: '<path d="M10 13a5 5 0 0 0 7.07 0l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.07 0l-3 3A5 5 0 0 0 11 21.07l1.71-1.71"/>',
    pts: [
      ['Suspicious links', 'Identify unusual URL structures and warning signs.'],
      ['Phishing indicators', 'Look for links that imitate trusted websites.'],
      ['Risk assessment', 'Get a risk score based on detected warning signs.']
    ]
  },
  {
    name: 'Email analyzer',
    desc: 'Detect phishing messages, suspicious senders and malicious links.',
    tag: 'Think before you trust an email.',
    icon: '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    pts: [
      ['Sender analysis', 'Examine sender details for suspicious signs.'],
      ['Message inspection', 'Identify suspicious words and phishing patterns.'],
      ['Link detection', 'Check links included in email messages.']
    ]
  },
  {
    name: 'File Scanner',
    desc: 'Analyze files for suspicious content and potential security threats.',
    tag: 'Examine uploaded files for potentially suspicious characteristics.',
    icon: '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h8"/>',
    pts: [
      ['File inspection', 'Examine uploaded files for suspicious characteristics.'],
      ['Threat indicators', 'Identify potentially harmful file patterns.'],
      ['Scan results', 'Display the analysis and potential risk level.']
    ]
  },
  {
    name: 'QR Scanner',
    desc: 'Scan QR codes and inspect embedded links for potential threats.',
    tag: 'Scan smart. Stay protected.',
    icon: '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v2M17 20h4M20 17v4"/>',
    pts: [
      ['QR code decoding', 'Extract information stored inside QR codes.'],
      ['Link inspection', 'Identify URLs embedded in QR codes.'],
      ['Link awareness', 'Review decoded links carefully before opening them.']
    ]
  },
  {
    name: 'Image Scanner',
    desc: 'Examine images for suspicious content and potential hidden risks.',
    tag: 'Look beyond what the image shows.',
    icon: '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><path d="m21 15-5-5L5 21"/>',
    pts: [
      ['Image inspection', 'Examine uploaded images for suspicious characteristics.'],
      ['Hidden information', 'Inspect image metadata where supported.'],
      ['Analysis results', 'Display findings from the image inspection.']
    ]
  }
];

function home() {
  const cards = feats.map((f, i) => `
    <a href="#feature-${i + 1}" class="card">
      <span class="chip">${svg(f.icon)}</span>
      <span>
        <h3>${f.name}</h3>
        <p>${f.desc}</p>
      </span>
      <span class="more">Learn more ${arrow}</span>
    </a>
  `).join('');

  const steps = [
    ['Scan a URL', 'Check suspicious links before you click.'],
    ['Analyze an email', 'Identify phishing attempts and suspicious messages.'],
    ['Scan a file', 'Check uploaded files for potential threats.'],
    ['Inspect an image', 'Analyze images for suspicious content.'],
    ['Scan a QR code', 'Decode QR codes and inspect their embedded content.']
  ].map((s, i) => `
    <div class="step">
      <b>0${i + 1}</b>
      <span>${s[0]}</span>
      <small>${s[1]}</small>
    </div>
  `).join('');

  return `
    <section class="wrap hero">
      <div class="txt">
        <p class="pill">Digital Security, Simplified</p>
        <h1>Multi-Module Threat Detector and Risk Analyzer</h1>
        <p class="lead">
          An all-in-one security platform designed to detect potential digital
          threats and assess risks across URLs, emails, files, images, and QR codes.
        </p>
        <div class="btns">
          <a href="#features" class="btn">Get Started</a>
        </div>
      </div>

      <div class="art">
        <img
          src="threat-analysis.png"
          alt="Threat detection and risk analysis illustration"
          style="width:100%; height:100%; object-fit:contain;"
        >
      </div>
    </section>

    <section id="features" class="wrap">
      <h2>Features</h2>
      <p class="sub">
        Explore five dedicated scanners and their ways to identify and prevent digital threats.
      </p>
      <div class="grid">${cards}</div>
    </section>

    <section id="about">
      <div class="wrap">
        <div>
          <h2>Made for people who value digital safety, not complexity.</h2>
          <p class="sub">Five simple steps to make your digital world safer.</p>
        </div>
        <div class="steps">${steps}</div>
      </div>
    </section>`;
}


// FEATURE PAGES
function feature(i) {
  const f = feats[i];

  const pts = f.pts.map((p, k) => `
    <div class="pt">
      <b>0${k + 1}</b>
      <h3>${p[0]}</h3>
      <p>${p[1]}</p>
    </div>
  `).join('');

  const urlForm = i === 0 ? `
    <section class="wrap">
      <form id="urlForm" novalidate>
        <div class="srow">
          <input id="urlInput" placeholder="Enter your URL here"
            aria-label="Enter your URL here" autocomplete="off" maxlength="2048">
          <button type="submit">Search</button>
        </div>
        <p id="urlError" role="alert"></p>
      </form>

      <section class="results">
        <h2>Results</h2>
        <div id="urlOutput">
          <p class="empty">Your result will appear here.</p>
        </div>
      </section>
    </section>` :

  i === 1 ? `
    <section class="wrap">
      <form id="emailForm" novalidate>
        <label for="emailInput">Paste your email content</label>
        <textarea id="emailInput"
          placeholder="Paste the complete email here, including From, To and Subject..."
          rows="10"></textarea>
        <button type="submit">Analyze Email</button>
        <p id="emailError" role="alert"></p>
      </form>

      <section class="results">
        <h2>Results</h2>
        <div id="emailOutput">
          <p class="empty">Your email analysis will appear here.</p>
        </div>
      </section>
    </section>` :

  i === 2 ? `
    <section class="wrap">
      <form id="fileForm" enctype="multipart/form-data">

        <input type="file" id="fileInput" name="file"
          accept=".pdf,.txt,.zip,.exe,.jpg,.jpeg,.png" hidden>

        <div class="file-upload-row">
          <div class="file-upload-left">
            <label for="fileInput" class="file-drop-area" id="fileDropArea">
              <span class="upload-icon">
                ${svg('<path d="M12 16V4m-5 5 5-5 5 5M4 16v4h16v-4"/>', 32)}
              </span>
              <strong>Select / drag your file here</strong>
              <small>PDF, TXT, ZIP, EXE, JPG, PNG</small>
              <span id="selectedFileName">No file selected</span>
            </label>

            <button type="submit" class="file-scan-button">Scan File</button>
          </div>

          <div class="file-info-box">
            <h3>What does File Scanner check?</h3>
            <ul>
              <li><strong>File Type:</strong> Checks whether the extension matches the actual file format.</li>
              <li><strong>File Size:</strong> Flags files larger than 50 MB.</li>
              <li><strong>Executable Files:</strong> Identifies EXE files that can run code.</li>
              <li><strong>MD5 and SHA-256 Hashes:</strong> Generate digital fingerprints for file comparison.</li>
            </ul>
          </div>
        </div>

        <p id="fileError" role="alert"></p>
      </form>

      <section class="results">
        <h2>Results</h2>
        <div id="fileOutput">
          <p class="empty">Your file analysis will appear here.</p>
        </div>
      </section>
    </section>` :

  i === 3 ? `
    <section class="wrap">
      <div class="image-scanner-layout">

        <div class="image-upload-section">
          <form id="qrForm" enctype="multipart/form-data">

            <input type="file" id="qrInput" name="qr_image"
              accept=".jpg,.jpeg,.png,.webp" hidden>

            <label for="qrInput" class="file-drop-area">
              <span class="upload-icon">
                ${svg('<path d="M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h3v3h-3zM19 14h2v7h-7v-2"/>', 32)}
              </span>
              <strong>Select a QR code image</strong>
              <small>JPG, JPEG, PNG, WEBP</small>
              <span id="selectedQRName">No image selected</span>
            </label>

            <button type="submit">Scan QR Code</button>
            <p id="qrError" role="alert"></p>
          </form>

          <section class="results">
            <h2>Results</h2>
            <div id="qrOutput">
              <p class="empty">Your QR code analysis will appear here.</p>
            </div>
          </section>
        </div>

        <div class="image-info">
          <h2>Understanding QR Scanner</h2>
          <ul>
            <li><strong>QR Type Detection:</strong> Identifies UPI, website, Wi-Fi, email, contact and other QR types.</li>
            <li><strong>URL Analysis:</strong> Extracts website links and checks their potential risk.</li>
            <li><strong>Suspicious Content:</strong> Identifies shortened links and suspicious wording.</li>
            <li><strong>Payment Details:</strong> Extracts available UPI IDs, receiver names and currency information.</li>
            <li><strong>Risk Summary:</strong> Displays potential warnings based on the decoded content.</li>
          </ul>

          <p class="info-note">
            Always verify payment details and website links independently
            before making payments or opening links.
          </p>
        </div>

      </div>
    </section>` :

  i === 4 ? `
    <section class="wrap">
      <div class="image-scanner-layout">

        <div class="image-upload-section">
          <form id="imageForm" enctype="multipart/form-data">

            <input
              type="file"
              id="imageInput"
              name="image"
              accept=".jpg,.jpeg,.png,.webp"
              hidden
            >

            <label for="imageInput" class="file-drop-area">
              <span class="upload-icon">
                ${svg('<path d="M12 16V4m-5 5 5-5 5 5M4 16v4h16v-4"/>', 32)}
              </span>

              <strong>Select an image to scan</strong>
              <small>JPG, JPEG, PNG, WEBP</small>
              <span id="selectedImageName">No image selected</span>
            </label>

            <button type="submit">Scan Image</button>

            <p id="imageError" role="alert"></p>
          </form>

          <section class="results">
            <h2>Results</h2>
            <div id="imageOutput">
              <p class="empty">Your image analysis will appear here.</p>
            </div>
          </section>
        </div>

        <div class="image-info">
          <h2>Understanding Scan Results</h2>

          <ul>
            <li><strong>MD5 Hash:</strong> Creates a digital fingerprint for file comparison.</li>
            <li><strong>SHA-256 Hash:</strong> Generates a cryptographic fingerprint for file integrity checks.</li>
            <li><strong>EXIF Metadata:</strong> Provides available details such as camera model, date taken and sometimes GPS location.</li>
            <li><strong>Warnings:</strong> Displays unusual findings detected during image inspection.</li>
          </ul>

          <p class="info-note">
            These results help inspect image properties and identify suspicious characteristics.
            They do not guarantee that an image is completely safe.
          </p>
        </div>

      </div>
    </section>` :

  `
    <section class="wrap">
      <div class="points">${pts}</div>
    </section>`;

  return `
    <section class="fhead">
      <div class="wrap">
        <a href="#" class="back">${backArrow} Back to Home</a>
        <div class="fbox">
          <span class="ficon">${svg(f.icon, 26)}</span>
          <h1>${f.name}</h1>
          <p>${f.tag}</p>
        </div>
      </div>
    </section>

    ${urlForm}

    <section class="wrap cta">
      <a href="#features" class="btn">See all features</a>
    </section>`;
}


// ESCAPE USER CONTENT
function escapeHTML(value) {
  return String(value ?? '').replace(/[&<>"']/g, char => ({
    '&': '&amp;',
    '<': '&lt;',
    '>': '&gt;',
    '"': '&quot;',
    "'": '&#39;'
  })[char]);
}


// SELECTED FILE NAMES
document.addEventListener('change', e => {
  if (e.target.id === 'fileInput') {
    const display = document.getElementById('selectedFileName');

    if (display) {
      display.textContent = e.target.files.length
        ? e.target.files[0].name
        : 'No file selected';
    }
  }

  if (e.target.id === 'qrInput') {
    const display = document.getElementById('selectedQRName');

    if (display) {
      display.textContent = e.target.files.length
        ? e.target.files[0].name
        : 'No image selected';
    }
  }

  if (e.target.id === 'imageInput') {
    const display = document.getElementById('selectedImageName');

    if (display) {
      display.textContent = e.target.files.length
        ? e.target.files[0].name
        : 'No image selected';
    }
  }
});


// FILE DRAG AND DROP
document.addEventListener('dragover', e => {
  if (e.target.closest && e.target.closest('#fileDropArea')) {
    e.preventDefault();
    document.getElementById('fileDropArea')?.classList.add('drag-over');
  }
});

document.addEventListener('dragleave', e => {
  const area = document.getElementById('fileDropArea');

  if (area && !area.contains(e.relatedTarget)) {
    area.classList.remove('drag-over');
  }
});

document.addEventListener('drop', e => {
  const area = e.target.closest && e.target.closest('#fileDropArea');

  if (!area) return;

  e.preventDefault();
  area.classList.remove('drag-over');

  const input = document.getElementById('fileInput');

  if (!input || !e.dataTransfer.files.length) return;

  input.files = e.dataTransfer.files;

  const display = document.getElementById('selectedFileName');

  if (display) {
    display.textContent = input.files[0].name;
  }
});


// URL CHECKER
document.addEventListener('submit', async e => {
  if (e.target.id !== 'urlForm') return;

  e.preventDefault();

  const error = document.getElementById('urlError');
  const output = document.getElementById('urlOutput');
  const input = document.getElementById('urlInput');

  error.textContent = '';

  const url = input.value.trim();

  if (!url) {
    error.textContent = 'Please enter a URL.';
    return;
  }

  output.innerHTML = '<p class="empty">Analyzing URL...</p>';

  try {
    const response = await fetch('/scan-url', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ url })
    });

    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.error || 'Unable to scan URL.');
    }

    const status = result.final_result;
    const cls = status === 'Legitimate'
      ? 'low'
      : status === 'Suspicious' ? 'mid' : 'high';

    const score = result.manual_risk_score;
    const probability = result.phishing_probability;
    const warnings = result.warnings || [];

    output.innerHTML = `
      <div class="sc ${cls}">
        <div class="num">${escapeHTML(score)}<small>/100</small></div>
        <div>
          <span class="badge">${escapeHTML(status)}</span>
          <p>Manual risk score: <b>${escapeHTML(score)}/100</b></p>
          <p>ML prediction: <b>${escapeHTML(result.ml_prediction)}</b></p>
          <p>Phishing probability: <b>${escapeHTML(probability)}%</b></p>
        </div>
      </div>

      <div class="note">
        <h3>Detected Warnings</h3>
        ${
          warnings.length
            ? `<ul>${warnings.map(w => `<li>${escapeHTML(w)}</li>`).join('')}</ul>`
            : '<p>No suspicious indicators detected.</p>'
        }
      </div>
    `;
  } catch (err) {
    error.textContent = err.message;
    output.innerHTML = '<p class="empty">Scan could not be completed.</p>';
  }
});


// EMAIL ANALYZER
document.addEventListener('submit', async e => {
  if (e.target.id !== 'emailForm') return;

  e.preventDefault();

  const input = document.getElementById('emailInput');
  const error = document.getElementById('emailError');
  const output = document.getElementById('emailOutput');

  error.textContent = '';

  const email = input.value.trim();

  if (!email) {
    error.textContent = 'Please paste an email to analyze.';
    return;
  }

  output.innerHTML = '<p class="empty">Analyzing email...</p>';

  try {
    const response = await fetch('/scan-email', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email })
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || 'Unable to analyze email.');
    }

    const analysis = data.analysis;
    const status = analysis.result;

    const cls = status === 'Low Risk'
      ? 'low'
      : status === 'Suspicious' ? 'mid' : 'high';

    const headers = analysis.headers || data.headers || {
      from: analysis.sender || '',
      to: analysis.to || '',
      cc: analysis.cc || '',
      reply_to: analysis.reply_to || '',
      subject: analysis.subject || '',
      date: analysis.date || ''
    };

    const warnings = analysis.warnings || [];
    const urlResults = analysis.url_results || [];

    const urlHTML = urlResults.length
      ? urlResults.map(item => `
          <div class="email-url-card">
            <p><b>URL:</b> ${escapeHTML(item.url)}</p>
            <p>Result: <b>${escapeHTML(item.analysis.final_result)}</b></p>
            <p>ML prediction: ${escapeHTML(item.analysis.ml_prediction)}</p>
            <p>Phishing probability: ${escapeHTML(item.analysis.phishing_probability)}%</p>
            <p>Manual risk score: ${escapeHTML(item.analysis.manual_risk_score)}/100</p>
          </div>
        `).join('')
      : '<p>No URLs found in this email.</p>';

    output.innerHTML = `
      <div class="sc ${cls}">
        <div class="num">${escapeHTML(analysis.risk_score)}<small>/100</small></div>
        <div>
          <span class="badge">${escapeHTML(status)}</span>
          <p>Email risk score: <b>${escapeHTML(analysis.risk_score)}/100</b></p>
        </div>
      </div>

      <div class="email-results-grid">
        <div class="note">
          <h3>Email Details</h3>
          <p>From: ${escapeHTML(headers.from)}</p>
          <p>To: ${escapeHTML(headers.to)}</p>
          <p>CC: ${escapeHTML(headers.cc)}</p>
          <p>Reply-To: ${escapeHTML(headers.reply_to)}</p>
          <p>Subject: ${escapeHTML(headers.subject)}</p>
          <p>Date: ${escapeHTML(headers.date)}</p>
        </div>

        <div class="note">
          <h3>Detected Warnings</h3>
          ${
            warnings.length
              ? `<ul>${warnings.map(w => `<li>${escapeHTML(w)}</li>`).join('')}</ul>`
              : '<p>No suspicious indicators detected.</p>'
          }
        </div>

        <div class="note">
          <h3>Email Message</h3>
          <p style="white-space: pre-wrap">${escapeHTML(data.body)}</p>
        </div>

        <div class="note">
          <h3>URL Analysis (${escapeHTML(analysis.url_count)})</h3>
          ${urlHTML}
        </div>
      </div>
    `;
  } catch (err) {
    error.textContent = err.message;
    output.innerHTML = '<p class="empty">Email analysis could not be completed.</p>';
  }
});


// FILE SCANNER
document.addEventListener('submit', async e => {
  if (e.target.id !== 'fileForm') return;

  e.preventDefault();

  const input = document.getElementById('fileInput');
  const error = document.getElementById('fileError');
  const output = document.getElementById('fileOutput');

  error.textContent = '';

  if (!input.files.length) {
    error.textContent = 'Please select a file.';
    return;
  }

  const formData = new FormData();
  formData.append('file', input.files[0]);

  output.innerHTML = '<p class="empty">Analyzing file...</p>';

  try {
    const response = await fetch('/scan-file', {
      method: 'POST',
      body: formData
    });

    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.error || 'Unable to scan file.');
    }

    const status = result.result;

    const cls = status === 'No known threat detected'
      ? 'low'
      : status === 'Suspicious' ? 'mid' : 'high';

    const warnings = result.warnings || [];

    output.innerHTML = `
      <div class="sc ${cls}">
        <div class="num">${escapeHTML(result.risk_score)}<small>/100</small></div>
        <div>
          <span class="badge">${escapeHTML(status)}</span>
          <p>File name: <b>${escapeHTML(result.file_name)}</b></p>
          <p>File size: <b>${escapeHTML(result.file_size)} bytes</b></p>
          <p>Extension: <b>${escapeHTML(result.file_extension)}</b></p>
          <p>Actual file type: <b>${escapeHTML(result.actual_file_type)}</b></p>
        </div>
      </div>

      <div class="note">
        <h3>File Hashes</h3>

        <p><b>MD5:</b></p>
        <p style="overflow-wrap:anywhere">${escapeHTML(result.md5)}</p>

        <p><b>SHA-256:</b></p>
        <p style="overflow-wrap:anywhere">${escapeHTML(result.sha256)}</p>
      </div>

      <div class="note">
        <h3>Detected Warnings</h3>
        ${
          warnings.length
            ? `<ul>${warnings.map(w => `<li>${escapeHTML(w)}</li>`).join('')}</ul>`
            : '<p>No suspicious indicators detected by the configured checks.</p>'
        }
      </div>
    `;
  } catch (err) {
    error.textContent = err.message;
    output.innerHTML = '<p class="empty">File analysis could not be completed.</p>';
  }
});


// QR SCANNER
document.addEventListener('submit', async e => {
  if (e.target.id !== 'qrForm') return;

  e.preventDefault();

  const input = document.getElementById('qrInput');
  const error = document.getElementById('qrError');
  const output = document.getElementById('qrOutput');

  error.textContent = '';

  if (!input || !input.files.length) {
    error.textContent = 'Please select a QR code image.';
    return;
  }

  const formData = new FormData();
  formData.append('qr_image', input.files[0]);

  output.innerHTML = '<p class="empty">Analyzing QR code...</p>';

  try {
    const response = await fetch('/scan-qr', {
      method: 'POST',
      body: formData
    });

    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.error || 'Unable to scan QR code.');
    }

    const risk = String(result.risk_level || 'Unknown');
    const riskLower = risk.toLowerCase();

    const riskClass = /high|danger|malicious/.test(riskLower)
      ? 'high'
      : /suspicious|review|unknown/.test(riskLower)
        ? 'mid'
        : 'low';

    const urls = result.urls || [];
    const urlResults = result.url_analysis || [];
    const payment = result.payment_details || {};
    const warnings = result.suspicious_content || [];

    const urlHTML = urls.length
      ? urls.map(url => {
          const item = urlResults.find(x => x.url === url);
          const analysis = item?.analysis || {};

          const status = analysis.final_result ||
            analysis.result ||
            analysis.error ||
            'Analysis unavailable';

          return `
            <div class="note">
              <p><b>URL:</b></p>
              <p style="overflow-wrap:anywhere">${escapeHTML(url)}</p>
              <p><b>URL Risk:</b> ${escapeHTML(status)}</p>
              ${analysis.manual_risk_score !== undefined
                ? `<p>Risk Score: ${escapeHTML(analysis.manual_risk_score)}/100</p>`
                : ''}
              ${analysis.ml_prediction
                ? `<p>ML Prediction: ${escapeHTML(analysis.ml_prediction)}</p>`
                : ''}
              ${analysis.phishing_probability !== undefined
                ? `<p>Phishing Probability: ${escapeHTML(analysis.phishing_probability)}%</p>`
                : ''}
            </div>
          `;
        }).join('')
      : '<p>No website URLs found in this QR code.</p>';

    const paymentHTML = Object.keys(payment).length
      ? Object.entries(payment).map(([key, value]) => `
          <p><b>${escapeHTML(
            key.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase())
          )}:</b> ${escapeHTML(value)}</p>
        `).join('')
      : '<p>No UPI payment details found.</p>';

    const warningHTML = warnings.length
      ? `<ul>${warnings.map(w => `<li>${escapeHTML(w)}</li>`).join('')}</ul>`
      : '<p>No specific suspicious indicators detected.</p>';

    output.innerHTML = `
      <div class="sc ${riskClass}">
        <div>
          <span class="badge">${escapeHTML(risk)}</span>
          <p><b>Overall QR Risk Assessment</b></p>
          <p>QR Type: <b>${escapeHTML(result.qr_type || 'Unknown')}</b></p>
        </div>
      </div>

      <div class="note">
        <h3>Decoded Content</h3>
        <p style="overflow-wrap:anywhere">
          ${escapeHTML(result.decoded_text)}
        </p>
      </div>

      <div class="note">
        <h3>Payment Details</h3>
        <p><b>Payment Classification:</b> ${escapeHTML(result.payment_status || 'Not Applicable')}</p>
        ${paymentHTML}
      </div>

      <div class="note">
        <h3>URL Detection and Risk Analysis</h3>
        ${urlHTML}
      </div>

      <div class="note">
        <h3>Suspicious Content Warnings</h3>
        ${warningHTML}
      </div>

      <p class="sub">${escapeHTML(result.message || '')}</p>
    `;

  } catch (err) {
    error.textContent = err.message;
    output.innerHTML =
      '<p class="empty">QR analysis could not be completed.</p>';
  }
});


// IMAGE SCANNER
document.addEventListener('submit', async e => {
  if (e.target.id !== 'imageForm') return;

  e.preventDefault();

  const input = document.getElementById('imageInput');
  const error = document.getElementById('imageError');
  const output = document.getElementById('imageOutput');

  error.textContent = '';

  if (!input || !input.files.length) {
    error.textContent = 'Please select an image.';
    return;
  }

  const formData = new FormData();
  formData.append('image', input.files[0]);

  output.innerHTML = '<p class="empty">Analyzing image...</p>';

  try {
    const response = await fetch('/scan-image', {
      method: 'POST',
      body: formData
    });

    const result = await response.json();

    if (!response.ok) {
      throw new Error(result.error || 'Unable to analyze image.');
    }

    const cls = result.risk_level === 'High'
      ? 'high'
      : result.risk_level === 'Medium' ? 'mid' : 'low';

    const warnings = result.warnings || [];

    const metadata = Object.entries(result.metadata || {})
      .map(([key, value]) => `
        <p><b>${escapeHTML(key)}:</b> ${escapeHTML(value)}</p>
      `).join('');

    output.innerHTML = `
      <div class="sc ${cls}">
        <div class="num">
          ${escapeHTML(result.risk_score)}<small>/100</small>
        </div>
        <div>
          <span class="badge">${escapeHTML(result.risk_level)} Risk</span>
          <p>Image: <b>${escapeHTML(result.filename)}</b></p>
          <p>Format: <b>${escapeHTML(result.format)}</b></p>
          <p>Dimensions: <b>${escapeHTML(result.width)} × ${escapeHTML(result.height)}</b></p>
          <p>File size: <b>${escapeHTML(result.size)} bytes</b></p>
        </div>
      </div>

      <div class="note">
        <h3>File Hashes</h3>
        <p><b>MD5:</b></p>
        <p style="overflow-wrap:anywhere">${escapeHTML(result.md5)}</p>
        <p><b>SHA-256:</b></p>
        <p style="overflow-wrap:anywhere">${escapeHTML(result.sha256)}</p>
      </div>

      <div class="note">
        <h3>EXIF Metadata</h3>
        ${metadata || '<p>No EXIF metadata found.</p>'}
      </div>

      <div class="note">
        <h3>Detected Warnings</h3>
        ${
          warnings.length
            ? `<ul>${warnings.map(w => `<li>${escapeHTML(w)}</li>`).join('')}</ul>`
            : '<p>No suspicious indicators detected.</p>'
        }
      </div>

      <p class="sub">${escapeHTML(result.message)}</p>
    `;
  } catch (err) {
    error.textContent = err.message;
    output.innerHTML = '<p class="empty">Image analysis could not be completed.</p>';
  }
});


// PAGE NAVIGATION
const app = document.getElementById('app');

function route() {
  const h = location.hash.slice(1);
  const m = h.match(/^feature-(\d)$/);

  if (m && feats[m[1] - 1]) {
    app.innerHTML = feature(m[1] - 1);
    document.title = feats[m[1] - 1].name + ' · Threat detector and risk analyzer';
    window.scrollTo(0, 0);
    return;
  }

  if (h === 'contact' && app.innerHTML) {
    const contact = document.getElementById('contact');

    if (contact) {
      contact.scrollIntoView();
      return;
    }
  }

  app.innerHTML = home();
  document.title = 'Threat detector and risk analyzer';

  const el = h && document.getElementById(h);

  if (el) {
    el.scrollIntoView();
  } else {
    window.scrollTo(0, 0);
  }
}

window.addEventListener('hashchange', route);
route();
