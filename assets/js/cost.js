/* ============================================================
   MERIDIAN V6 · COST INTELLIGENCE
   Anomaly detection · Savings opportunities · OpEx scenario
   ============================================================ */

function initCost() {
    renderCostSummaryStrip();
    renderAnomalyFeed();
    renderCircleLeaderboard();
    renderOpExScenario();
    renderCostBriefPlaceholder();
}

/* ── SUMMARY STRIP ──────────────────────────────────────── */
function renderCostSummaryStrip() {
    var el = document.getElementById('cost-summary-strip');
    if (!el) return;
    var s = window.COST_INTELLIGENCE_SUMMARY || {};
    var metrics = [
        { label: 'IDENTIFIED SAVINGS',    value: '₹' + (s.totalSavingCr || 0) + ' Cr', color: '#00C0AE', sub: 'Annual opportunity' },
        { label: 'ANOMALIES DETECTED',    value: s.anomalyCount || 0,                   color: '#FD349C', sub: s.criticalCount + ' high priority' },
        { label: 'CIRCLES FLAGGED',       value: (s.circlesFlagged || 0) + ' / 22',    color: '#F59E0B', sub: 'Have cost leakage' },
        { label: 'RECOVERY RATE',         value: (s.recoveryRatePct || 0) + '%',        color: '#00B8F5', sub: 'Of flagged issues resolved' },
        { label: 'LAST SCAN',             value: (s.lastScanMinutes || 0) + ' min ago', color: 'var(--text-primary)', sub: (s.dataPointsAnalysed || 0) + ' data points analysed' },
    ];
    el.innerHTML = metrics.map(function(m) {
        return '<div style="flex:1;background:var(--bg-card);border:1px solid var(--border);border-radius:var(--radius-sm);padding:12px 16px;">' +
            '<div style="font-family:var(--font-mono);font-size:9px;font-weight:700;letter-spacing:1px;color:var(--text-muted);margin-bottom:6px;">' + m.label + '</div>' +
            '<div style="font-family:var(--font-mono);font-size:20px;font-weight:700;color:' + m.color + ';margin-bottom:2px;">' + m.value + '</div>' +
            '<div style="font-size:10px;color:var(--text-muted);">' + m.sub + '</div>' +
        '</div>';
    }).join('');
}

/* ── ANOMALY FEED ───────────────────────────────────────── */
function renderAnomalyFeed() {
    var el = document.getElementById('cost-anomaly-feed');
    if (!el) return;
    var anomalies = window.COST_ANOMALIES || [];

    var catColors = {
        'Spectrum Waste':              'var(--text-muted)',
        'OpEx Inefficiency':           'var(--text-muted)',
        'Subscriber Acquisition Cost': 'var(--text-muted)',
        'Revenue Leakage':             'var(--text-muted)',
    };

    var categories = [];
    anomalies.forEach(function(a) { if (categories.indexOf(a.category) === -1) categories.push(a.category); });

    el.innerHTML = '<div class="data-card" style="overflow:hidden;">' +
        '<div style="display:grid;grid-template-columns:1fr 90px 100px 70px 20px;gap:8px;padding:8px 14px;border-bottom:1px solid var(--border);background:var(--bg);">' +
            '<div style="font-family:var(--font-mono);font-size:9px;font-weight:700;letter-spacing:1px;color:var(--text-muted);">ANOMALY</div>' +
            '<div style="font-family:var(--font-mono);font-size:9px;font-weight:700;letter-spacing:1px;color:var(--text-muted);text-align:right;">SAVING/YR</div>' +
            '<div style="font-family:var(--font-mono);font-size:9px;font-weight:700;letter-spacing:1px;color:var(--text-muted);">CIRCLE</div>' +
            '<div style="font-family:var(--font-mono);font-size:9px;font-weight:700;letter-spacing:1px;color:var(--text-muted);">CONF.</div>' +
            '<div></div>' +
        '</div>' +
        categories.map(function(cat) {
            var color = catColors[cat] || '#8A9BB0';
            var catRows = anomalies.filter(function(a) { return a.category === cat; });
            return '<div style="padding:5px 14px;background:var(--bg);border-bottom:1px solid var(--border);">' +
                '<span style="font-family:var(--font-mono);font-size:8px;font-weight:700;letter-spacing:1px;color:' + color + ';">▸ ' + cat.toUpperCase() + ' · ' + catRows.length + ' ITEMS</span>' +
            '</div>' +
            catRows.map(function(a) {
                var sevColor = a.severity === 'HIGH' ? '#FD349C' : '#F59E0B';
                return '<div onclick="openCostAnomalyModal(\'' + a.id + '\')" ' +
                    'style="display:grid;grid-template-columns:1fr 90px 100px 70px 20px;gap:8px;align-items:center;padding:9px 14px;border-bottom:1px solid var(--border);cursor:pointer;transition:background 0.15s;" ' +
                    'onmouseover="this.style.background=\'var(--bg-hover)\'" onmouseout="this.style.background=\'\'">' +
                    '<div>' +
                        '<div style="font-size:12px;font-weight:600;color:var(--text-primary);margin-bottom:2px;">' + a.title + '</div>' +
                        '<div style="display:flex;align-items:center;gap:6px;">' +
                            '<span style="font-family:var(--font-mono);font-size:8px;font-weight:700;color:' + sevColor + ';">' + a.severity + '</span>' +
                            '<span style="font-size:10px;color:var(--text-muted);">' + a.description.substring(0, 55) + '…</span>' +
                        '</div>' +
                    '</div>' +
                    '<div style="font-family:var(--font-mono);font-size:13px;font-weight:700;color:#00C0AE;text-align:right;">₹' + a.savingCr + ' Cr</div>' +
                    '<div style="font-family:var(--font-mono);font-size:11px;color:var(--text-muted);">' + a.circle + '</div>' +
                    '<div>' +
                        '<div style="height:3px;background:var(--border);border-radius:2px;margin-bottom:2px;">' +
                            '<div style="height:3px;background:' + color + ';border-radius:2px;width:' + a.confidence + '%;"></div>' +
                        '</div>' +
                        '<div style="font-family:var(--font-mono);font-size:8px;color:var(--text-muted);">' + a.confidence + '%</div>' +
                    '</div>' +
                    '<div style="color:var(--text-muted);font-size:12px;">›</div>' +
                '</div>';
            }).join('');
        }).join('') +
    '</div>';
}

/* ── CIRCLE LEADERBOARD ─────────────────────────────────── */
function renderCircleLeaderboard() {
    var el = document.getElementById('cost-leaderboard');
    if (!el) return;
    var anomalies = window.COST_ANOMALIES || [];

    // Aggregate savings by circle
    var byCircle = {};
    anomalies.forEach(function(a) {
        if (!byCircle[a.circle]) byCircle[a.circle] = { circle: a.circle, saving: 0, count: 0, topCategory: a.category };
        byCircle[a.circle].saving += a.savingCr;
        byCircle[a.circle].count++;
    });
    var ranked = Object.values(byCircle).sort(function(a, b) { return b.saving - a.saving; });
    var maxSaving = ranked[0] ? ranked[0].saving : 1;

    el.innerHTML = '<div class="data-card" style="padding:0;overflow:hidden;">' +
        ranked.map(function(r, i) {
            var pct = Math.round(r.saving / maxSaving * 100);
            return '<div style="padding:10px 16px;border-bottom:1px solid var(--border);display:flex;align-items:center;gap:12px;">' +
                '<div style="font-family:var(--font-mono);font-size:11px;font-weight:700;color:var(--text-muted);width:20px;">' + (i+1) + '</div>' +
                '<div style="flex:1;">' +
                    '<div style="font-size:12px;font-weight:700;color:var(--text-primary);margin-bottom:4px;">' + r.circle + '</div>' +
                    '<div style="height:3px;background:var(--border);border-radius:2px;">' +
                        '<div style="height:3px;background:#00C0AE;border-radius:2px;width:' + pct + '%;"></div>' +
                    '</div>' +
                '</div>' +
                '<div style="text-align:right;flex-shrink:0;">' +
                    '<div style="font-family:var(--font-mono);font-size:13px;font-weight:700;color:#00C0AE;">₹' + r.saving.toFixed(1) + ' Cr</div>' +
                    '<div style="font-size:9px;color:var(--text-muted);">' + r.count + ' anomal' + (r.count === 1 ? 'y' : 'ies') + '</div>' +
                '</div>' +
            '</div>';
        }).join('') +
    '</div>';
}

/* ── OPEX SCENARIO ──────────────────────────────────────── */
var COST_SCENARIO = { networkOpex: 0, vendorSavings: 0, spectrumEff: 0, headcount: 0 };

function renderOpExScenario() {
    var el = document.getElementById('cost-scenario');
    if (!el) return;
    var base = window.SCENARIO_BASE || { ebitda: 1184, revenue: 3420, ebitdaPct: 34.6 };

    var sliders = [
        { id: 'cs-network',   label: 'Network OpEx Reduction',            key: 'networkOpex',   min: 0, max: 15, unit: '%', hint: 'Network sharing, automation' },
        { id: 'cs-vendor',    label: 'Vendor Contract Renegotiation',     key: 'vendorSavings', min: 0, max: 20, unit: '%', hint: 'Bulk renegotiation cycle Q3 FY26' },
        { id: 'cs-spectrum',  label: 'Spectrum Refarming Efficiency',     key: 'spectrumEff',   min: 0, max: 25, unit: '%', hint: 'Underutilised bands refarmed' },
        { id: 'cs-headcount', label: 'Field Force Digitalisation',        key: 'headcount',     min: 0, max: 10, unit: '%', hint: 'Automation of field operations' },
    ];

    el.innerHTML =
        '<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;">' +
            '<div>' +
                sliders.map(function(s) {
                    return '<div style="margin-bottom:16px;">' +
                        '<div style="display:flex;justify-content:space-between;margin-bottom:4px;">' +
                            '<span style="font-size:12px;color:var(--text-secondary);">' + s.label + '</span>' +
                            '<span id="' + s.id + '-val" style="font-family:var(--font-mono);font-size:12px;font-weight:700;color:var(--text-muted);">0%</span>' +
                        '</div>' +
                        '<input type="range" min="' + s.min + '" max="' + s.max + '" value="0" ' +
                            'oninput="updateCostScenario(\'' + s.key + '\',this.value,\'' + s.id + '-val\')" ' +
                            'style="width:100%;accent-color:var(--text-muted);">' +
                        '<div style="font-size:10px;color:var(--text-muted);margin-top:2px;">' + s.hint + '</div>' +
                    '</div>';
                }).join('') +
            '</div>' +
            '<div style="background:var(--bg);border-radius:var(--radius-sm);padding:20px;display:flex;flex-direction:column;justify-content:center;gap:12px;">' +
                '<div>' +
                    '<div style="font-family:var(--font-mono);font-size:9px;font-weight:700;letter-spacing:1px;color:var(--text-muted);margin-bottom:4px;">ANNUAL EBITDA IMPROVEMENT</div>' +
                    '<div id="cs-ebitda-improvement" style="font-family:var(--font-mono);font-size:28px;font-weight:700;color:#00C0AE;">₹0 Cr</div>' +
                '</div>' +
                '<div>' +
                    '<div style="font-family:var(--font-mono);font-size:9px;font-weight:700;letter-spacing:1px;color:var(--text-muted);margin-bottom:4px;">MARGIN EXPANSION</div>' +
                    '<div id="cs-margin-expansion" style="font-family:var(--font-mono);font-size:20px;font-weight:700;color:#00B8F5;">+0.0%</div>' +
                '</div>' +
                '<div>' +
                    '<div style="font-family:var(--font-mono);font-size:9px;font-weight:700;letter-spacing:1px;color:var(--text-muted);margin-bottom:4px;">NEW EBITDA MARGIN</div>' +
                    '<div id="cs-new-margin" style="font-family:var(--font-mono);font-size:20px;font-weight:700;color:var(--text-primary);">' + base.ebitdaPct + '%</div>' +
                '</div>' +
            '</div>' +
        '</div>';
}

function updateCostScenario(key, value, labelId) {
    COST_SCENARIO[key] = parseFloat(value);
    document.getElementById(labelId).textContent = value + '%';

    var base = window.SCENARIO_BASE || { ebitda: 1184, revenue: 3420, ebitdaPct: 34.6 };
    var opexBase = base.revenue * (1 - base.ebitdaPct / 100);

    var networkSaving   = opexBase * 0.28 * (COST_SCENARIO.networkOpex   / 100);
    var vendorSaving    = opexBase * 0.22 * (COST_SCENARIO.vendorSavings  / 100);
    var spectrumSaving  = opexBase * 0.08 * (COST_SCENARIO.spectrumEff    / 100);
    var headcountSaving = opexBase * 0.12 * (COST_SCENARIO.headcount       / 100);

    var totalSaving = networkSaving + vendorSaving + spectrumSaving + headcountSaving;
    var newEbitda   = base.ebitda + totalSaving;
    var newMargin   = (newEbitda / base.revenue * 100);
    var expansion   = newMargin - base.ebitdaPct;

    document.getElementById('cs-ebitda-improvement').textContent = '₹' + Math.round(totalSaving) + ' Cr';
    document.getElementById('cs-margin-expansion').textContent   = '+' + expansion.toFixed(1) + '%';
    document.getElementById('cs-new-margin').textContent         = newMargin.toFixed(1) + '%';
}

/* ── COST BRIEF PLACEHOLDER ─────────────────────────────── */
function renderCostBriefPlaceholder() {
    var el = document.getElementById('cost-brief-text');
    if (!el) return;
    var s = window.COST_INTELLIGENCE_SUMMARY || {};
    el.innerHTML = '<span style="color:var(--text-muted);font-size:12px;">Click GENERATE to produce a board-ready AI summary of ₹' + (s.totalSavingCr || 0) + ' Cr in identified savings opportunities across ' + (s.circlesFlagged || 0) + ' circles.</span>';
}

/* ── AI COST BRIEF ──────────────────────────────────────── */
function generateCostBrief() {
    var el  = document.getElementById('cost-brief-text');
    var btn = document.getElementById('cost-brief-btn');
    if (!el) return;

    var s = window.COST_INTELLIGENCE_SUMMARY || {};
    var anomalies = (window.COST_ANOMALIES || []).slice(0, 5);
    var anomalySummary = anomalies.map(function(a) {
        return a.category + ' in ' + a.circle + ': ' + a.savingLabel + ' (' + a.confidence + '% confidence)';
    }).join('; ');

    var prompt = 'You are a CFO intelligence assistant for Apex Telecom, an Indian telco with 22 circles. ' +
        'Write exactly 3 sentences, max 80 words total, board-ready language. ' +
        'Sentence 1: total identified savings and top opportunity. ' +
        'Sentence 2: top 2 specific anomalies with circle names and ₹ amounts. ' +
        'Sentence 3: recommended immediate action for the CFO. ' +
        'Plain prose only. No bullets. No markdown. ' +
        'Data: ₹' + s.totalSavingCr + ' Cr total savings across ' + s.circlesFlagged + ' circles, ' +
        s.anomalyCount + ' anomalies detected. Top findings: ' + anomalySummary;

    if (btn) { btn.disabled = true; btn.innerHTML = '… RUNNING'; }

    showApiKeyPrompt(function() {
        callGroq(prompt, null,
            function(response) {
                el.innerHTML = '<span style="color:var(--text-secondary);">' + response.replace(/\n/g, ' ').trim() + '</span>';
                if (btn) { btn.disabled = false; btn.innerHTML = '&#8635; GENERATE'; }
            },
            function() {
                el.innerHTML = '<span style="color:var(--text-muted);">Groq unavailable — add API key to generate brief.</span>';
                if (btn) { btn.disabled = false; btn.innerHTML = '&#8635; GENERATE'; }
            }
        );
    });
}

/* ── ANOMALY DETAIL MODAL ───────────────────────────────── */
function openCostAnomalyModal(id) {
    var a = (window.COST_ANOMALIES || []).find(function(x) { return x.id === id; });
    if (!a) return;
    var box = document.getElementById('modal-box');
    if (!box) return;

    var catColors = {
        'Spectrum Waste':              'var(--text-muted)',
        'OpEx Inefficiency':           'var(--text-muted)',
        'Subscriber Acquisition Cost': 'var(--text-muted)',
        'Revenue Leakage':             'var(--text-muted)',
    };
    var color = catColors[a.category] || 'var(--text-muted)';

    box.innerHTML =
        '<div class="modal-header">' +
            '<div>' +
                '<div style="font-family:var(--font-mono);font-size:10px;font-weight:700;letter-spacing:1.5px;color:' + color + ';margin-bottom:6px;text-transform:uppercase;">' + a.category + ' · ' + a.severity + '</div>' +
                '<div class="modal-title">' + a.title + '</div>' +
                '<div style="font-size:12px;color:var(--text-muted);margin-top:2px;">' + a.circle + ' · Confidence ' + a.confidence + '%</div>' +
            '</div>' +
            '<div class="modal-close" onclick="closeModal()">✕</div>' +
        '</div>' +

        '<div style="display:flex;gap:12px;margin-bottom:16px;">' +
            '<div style="flex:1;background:var(--bg);border-radius:var(--radius-sm);padding:14px;text-align:center;">' +
                '<div style="font-family:var(--font-mono);font-size:28px;font-weight:700;color:#00C0AE;">' + a.savingLabel + '</div>' +
                '<div style="font-size:10px;color:var(--text-muted);margin-top:4px;">POTENTIAL ANNUAL SAVING</div>' +
            '</div>' +
            '<div style="flex:1;background:var(--bg);border-radius:var(--radius-sm);padding:14px;text-align:center;">' +
                '<div style="font-family:var(--font-mono);font-size:28px;font-weight:700;color:#00B8F5;">' + a.confidence + '%</div>' +
                '<div style="font-size:10px;color:var(--text-muted);margin-top:4px;">CONFIDENCE SCORE</div>' +
                '<div style="height:3px;background:var(--border);border-radius:2px;margin-top:8px;">' +
                    '<div style="height:3px;background:' + color + ';border-radius:2px;width:' + a.confidence + '%;"></div>' +
                '</div>' +
            '</div>' +
            '<div style="flex:1;background:var(--bg);border-radius:var(--radius-sm);padding:14px;text-align:center;">' +
                '<div style="font-family:var(--font-mono);font-size:16px;font-weight:700;color:#F59E0B;">' + a.timeToResolve + '</div>' +
                '<div style="font-size:10px;color:var(--text-muted);margin-top:4px;">TIME TO RESOLVE</div>' +
            '</div>' +
        '</div>' +

        '<div style="background:var(--bg);border-radius:var(--radius-sm);padding:14px;margin-bottom:12px;">' +
            '<div style="font-family:var(--font-mono);font-size:9px;font-weight:700;letter-spacing:1px;color:var(--text-muted);margin-bottom:6px;">DESCRIPTION</div>' +
            '<div style="font-size:12px;color:var(--text-secondary);line-height:1.6;">' + a.description + '</div>' +
        '</div>' +

        '<div style="background:var(--bg);border-radius:var(--radius-sm);padding:14px;margin-bottom:12px;">' +
            '<div style="font-family:var(--font-mono);font-size:9px;font-weight:700;letter-spacing:1px;color:var(--text-muted);margin-bottom:6px;">ROOT CAUSE</div>' +
            '<div style="font-size:12px;color:var(--text-secondary);">' + a.rootCause + '</div>' +
        '</div>' +

        '<div style="background:var(--bg);border-radius:var(--radius-sm);padding:14px;border-left:3px solid #00C0AE;margin-bottom:20px;">' +
            '<div style="font-family:var(--font-mono);font-size:9px;font-weight:700;letter-spacing:1px;color:#00C0AE;margin-bottom:6px;">RECOMMENDED ACTION</div>' +
            '<div style="font-size:12px;color:var(--text-secondary);">' + a.action + '</div>' +
        '</div>' +

        '<div style="display:flex;gap:12px;">' +
            '<button class="btn btn-primary" onclick="closeModal()">Acknowledge</button>' +
            '<button class="btn btn-secondary" onclick="closeModal()">Raise Issue</button>' +
        '</div>';

    document.getElementById('modal-overlay').classList.add('active');
    document.body.style.overflow = 'hidden';
}