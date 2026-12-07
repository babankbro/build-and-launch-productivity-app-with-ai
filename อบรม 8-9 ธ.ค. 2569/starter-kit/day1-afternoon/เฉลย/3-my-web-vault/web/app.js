'use strict';

// วันที่อ้างอิงตามโน้ต 03-นิยามและกติกา เพื่อให้ตัวเลขตรวจสอบตรงกัน
const REF_DATE = '2026-12-08';
const SOON_THRESHOLD_DAYS = 14;
const CSV_PATH = './data/grants.csv';

const THAI_MONTHS_SHORT = [
  'ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.',
  'ก.ค.', 'ส.ค.', 'ก.ย.', 'ต.ค.', 'พ.ย.', 'ธ.ค.',
];

const THAI_MONTHS_FULL = [
  'มกราคม', 'กุมภาพันธ์', 'มีนาคม', 'เมษายน', 'พฤษภาคม', 'มิถุนายน',
  'กรกฎาคม', 'สิงหาคม', 'กันยายน', 'ตุลาคม', 'พฤศจิกายน', 'ธันวาคม',
];

const PREFERRED_SOURCE_ORDER = [
  'กองทุนวิจัยคณะ',
  'กองทุนวิจัยมหาวิทยาลัย',
  'แหล่งทุนภายนอก',
];

function parseIsoParts(isoDate) {
  const [y, m, d] = String(isoDate).trim().split('-').map(Number);
  return { y, m, d };
}

function diffDays(deadlineIso, refIso = REF_DATE) {
  const a = parseIsoParts(deadlineIso);
  const b = parseIsoParts(refIso);
  const utcA = Date.UTC(a.y, a.m - 1, a.d);
  const utcB = Date.UTC(b.y, b.m - 1, b.d);
  return Math.round((utcA - utcB) / 86400000);
}

function classifyGrant(row, refIso = REF_DATE) {
  const id = String(row['รหัส'] || '').trim();
  const name = String(row['ชื่อทุน'] || '').trim();
  const source = String(row['แหล่งทุน'] || '').trim();
  const budget = Number(String(row['วงเงิน_บาท'] || '0').replace(/,/g, '').trim()) || 0;
  const deadline = String(row['วันปิดรับ'] || '').trim();
  const coordinator = String(row['ผู้ประสานงาน'] || '').trim();

  const daysLeft = diffDays(deadline, refIso);
  const isOpen = daysLeft >= 0;
  const isSoon = isOpen && daysLeft <= SOON_THRESHOLD_DAYS;
  const isClosed = daysLeft < 0;
  const statusKey = isClosed ? 'closed' : (isSoon ? 'soon' : 'open');

  return {
    id,
    name,
    source,
    budget,
    deadline,
    coordinator,
    daysLeft,
    isOpen,
    isSoon,
    isClosed,
    statusKey,
  };
}

function computeSummary(grants) {
  const openGrants = grants.filter((g) => g.isOpen);
  const soonGrants = grants.filter((g) => g.isSoon);
  const closedGrants = grants.filter((g) => g.isClosed);

  const openBudgetSum = openGrants.reduce((sum, g) => sum + g.budget, 0);
  const sortedOpen = [...openGrants].sort(compareByDeadline);
  const earliestOpen = sortedOpen.length > 0 ? sortedOpen[0] : null;

  return {
    total: grants.length,
    openCount: openGrants.length,
    soonCount: soonGrants.length,
    openNormalCount: openGrants.length - soonGrants.length,
    closedCount: closedGrants.length,
    openBudgetSum,
    earliestOpen,
  };
}

function compareByDeadline(a, b) {
  if (a.deadline !== b.deadline) {
    return a.deadline < b.deadline ? -1 : 1;
  }
  return a.id.localeCompare(b.id, 'th');
}

function compareByBudgetDesc(a, b) {
  if (a.budget !== b.budget) {
    return b.budget - a.budget;
  }
  return compareByDeadline(a, b);
}

function filterAndSortGrants(grants, state) {
  const query = String(state.query || '').trim().toLowerCase();
  const status = state.status || 'open';
  const source = state.source || 'all';
  const sort = state.sort || 'deadline';

  const filtered = grants.filter((g) => {
    if (status === 'open' && !g.isOpen) return false;
    if (status === 'soon' && !g.isSoon) return false;
    if (status === 'closed' && !g.isClosed) return false;

    if (source !== 'all' && g.source !== source) return false;

    if (query) {
      const hay = `${g.id} ${g.name}`.toLowerCase();
      if (!hay.includes(query)) return false;
    }

    return true;
  });

  const sorter = sort === 'budget' ? compareByBudgetDesc : compareByDeadline;
  return filtered.sort(sorter);
}

function formatBaht(amount) {
  return `${Number(amount).toLocaleString('en-US')} บาท`;
}

function formatThaiDateShort(isoDate) {
  const { y, m, d } = parseIsoParts(isoDate);
  const beYear = y + 543;
  return `${d} ${THAI_MONTHS_SHORT[m - 1]} ${beYear}`;
}

function formatThaiDateFull(isoDate) {
  const { y, m, d } = parseIsoParts(isoDate);
  const beYear = y + 543;
  return `${d} ${THAI_MONTHS_FULL[m - 1]} ${beYear}`;
}

function getStatusBadgeText(grant) {
  if (grant.isClosed) {
    return 'ปิดรับแล้ว';
  }
  if (grant.daysLeft === 0) {
    return 'ใกล้ปิดรับ • ปิดรับวันนี้';
  }
  if (grant.isSoon) {
    return `ใกล้ปิดรับ • เหลือ ${grant.daysLeft} วัน`;
  }
  return `เปิดรับอยู่ • เหลือ ${grant.daysLeft} วัน`;
}

function getDaysDescription(grant) {
  if (grant.isClosed) {
    return `ปิดรับไปแล้ว ${Math.abs(grant.daysLeft)} วัน`;
  }
  if (grant.daysLeft === 0) {
    return 'ปิดรับวันนี้';
  }
  return `เหลืออีก ${grant.daysLeft} วัน`;
}

function buildCopyText(grant) {
  return [
    `[${grant.id}] ${grant.name}`,
    `แหล่งทุน: ${grant.source}`,
    `วงเงิน: ${formatBaht(grant.budget)}`,
    `วันปิดรับ: ${formatThaiDateFull(grant.deadline)} (${grant.deadline}) — ${getDaysDescription(grant)}`,
    `ผู้ประสานงาน: ${grant.coordinator}`,
  ].join('\n');
}

function getOrderedSources(grants) {
  const unique = Array.from(new Set(grants.map((g) => g.source).filter(Boolean)));
  return unique.sort((a, b) => {
    const ia = PREFERRED_SOURCE_ORDER.indexOf(a);
    const ib = PREFERRED_SOURCE_ORDER.indexOf(b);
    if (ia !== -1 && ib !== -1) return ia - ib;
    if (ia !== -1) return -1;
    if (ib !== -1) return 1;
    return a.localeCompare(b, 'th');
  });
}

/* ---------- Browser UI Controller ---------- */

function initApp() {
  const state = {
    grants: [],
    status: 'open',
    source: 'all',
    query: '',
    sort: 'deadline',
    activeGrant: null,
    lastFocusedEl: null,
  };

  const els = {
    refDateLabel: document.getElementById('ref-date-label'),
    kpiOpenBtn: document.getElementById('kpi-open-btn'),
    kpiSoonBtn: document.getElementById('kpi-soon-btn'),
    kpiOpenCount: document.getElementById('kpi-open-count'),
    kpiSoonCount: document.getElementById('kpi-soon-count'),
    kpiEarliestHint: document.getElementById('kpi-earliest-hint'),
    kpiOpenBudget: document.getElementById('kpi-open-budget'),
    searchInput: document.getElementById('search-input'),
    searchClearBtn: document.getElementById('search-clear-btn'),
    statusTabs: document.getElementById('status-tabs'),
    sourceChips: document.getElementById('source-chips'),
    resultSummary: document.getElementById('result-summary'),
    sortSelect: document.getElementById('sort-select'),
    loadingState: document.getElementById('loading-state'),
    errorState: document.getElementById('error-state'),
    errorMessage: document.getElementById('error-message'),
    emptyState: document.getElementById('empty-state'),
    resetFiltersBtn: document.getElementById('reset-filters-btn'),
    grantsList: document.getElementById('grants-list'),
    modal: document.getElementById('detail-modal'),
    modalStatusBadge: document.getElementById('modal-status-badge'),
    modalGrantId: document.getElementById('modal-grant-id'),
    modalCloseX: document.getElementById('modal-close-x'),
    modalTitle: document.getElementById('modal-title'),
    modalSource: document.getElementById('modal-source'),
    modalDeadlineBox: document.getElementById('modal-deadline-box'),
    modalDeadlineDate: document.getElementById('modal-deadline-date'),
    modalDeadlineDays: document.getElementById('modal-deadline-days'),
    modalBudget: document.getElementById('modal-budget'),
    modalCoordinator: document.getElementById('modal-coordinator'),
    modalCopyBtn: document.getElementById('modal-copy-btn'),
    modalCloseBtn: document.getElementById('modal-close-btn'),
    toast: document.getElementById('toast'),
  };

  let toastTimer = null;

  if (els.refDateLabel) {
    els.refDateLabel.textContent = `อ้างอิง ณ ${formatThaiDateShort(REF_DATE)}`;
  }

  function showToast(message) {
    if (!els.toast) return;
    els.toast.textContent = message;
    els.toast.hidden = false;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => {
      els.toast.hidden = true;
    }, 2400);
  }

  function renderSummary() {
    const summary = computeSummary(state.grants);
    els.kpiOpenCount.textContent = `${summary.openCount} ทุน`;
    els.kpiSoonCount.textContent = `${summary.soonCount} ทุน`;
    els.kpiOpenBudget.textContent = formatBaht(summary.openBudgetSum);

    if (summary.earliestOpen) {
      els.kpiEarliestHint.textContent = `เร็วสุด ${summary.earliestOpen.id} (${getDaysDescription(summary.earliestOpen)})`;
    } else {
      els.kpiEarliestHint.textContent = 'ไม่มีทุนที่เปิดรับอยู่';
    }

    const counts = {
      open: summary.openCount,
      soon: summary.soonCount,
      closed: summary.closedCount,
      all: summary.total,
    };

    Object.entries(counts).forEach(([key, count]) => {
      const el = els.statusTabs.querySelector(`[data-count-for="${key}"]`);
      if (el) el.textContent = String(count);
    });
  }

  function renderSourceChips() {
    const sources = getOrderedSources(state.grants);
    els.sourceChips.innerHTML = '';

    const allOptions = [{ value: 'all', label: 'ทุกแหล่งทุน' }, ...sources.map((s) => ({ value: s, label: s }))];
    allOptions.forEach((opt) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = `filter-chip${state.source === opt.value ? ' is-active' : ''}`;
      btn.dataset.source = opt.value;
      btn.setAttribute('aria-pressed', String(state.source === opt.value));
      btn.textContent = opt.label;
      els.sourceChips.appendChild(btn);
    });
  }

  function syncControlStates() {
    els.statusTabs.querySelectorAll('.status-tab').forEach((tab) => {
      const active = tab.dataset.status === state.status;
      tab.classList.toggle('is-active', active);
      tab.setAttribute('aria-selected', String(active));
    });

    const isOpenActive = state.status === 'open';
    const isSoonActive = state.status === 'soon';
    els.kpiOpenBtn.classList.toggle('is-active', isOpenActive);
    els.kpiOpenBtn.setAttribute('aria-pressed', String(isOpenActive));
    els.kpiSoonBtn.classList.toggle('is-active', isSoonActive);
    els.kpiSoonBtn.setAttribute('aria-pressed', String(isSoonActive));

    els.sourceChips.querySelectorAll('.filter-chip').forEach((chip) => {
      const active = chip.dataset.source === state.source;
      chip.classList.toggle('is-active', active);
      chip.setAttribute('aria-pressed', String(active));
    });

    els.searchClearBtn.hidden = state.query.length === 0;
  }

  function createGrantCard(grant) {
    const li = document.createElement('li');
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = `grant-card grant-card--${grant.statusKey}`;
    btn.dataset.grantId = grant.id;

    const cardTop = document.createElement('div');
    cardTop.className = 'card-top';

    const badge = document.createElement('span');
    badge.className = `badge badge--${grant.statusKey}`;
    badge.textContent = getStatusBadgeText(grant);

    const sourceTag = document.createElement('span');
    sourceTag.className = 'source-tag';
    sourceTag.textContent = grant.source;

    cardTop.append(badge, sourceTag);

    const titleRow = document.createElement('div');
    titleRow.className = 'card-title-row';

    const title = document.createElement('h3');
    title.className = 'card-title';
    title.textContent = grant.name;

    const idSpan = document.createElement('span');
    idSpan.className = 'grant-id';
    idSpan.textContent = grant.id;

    titleRow.append(title, idSpan);

    const metrics = document.createElement('div');
    metrics.className = 'card-metrics';

    const budgetBox = document.createElement('div');
    budgetBox.className = 'metric-item';
    const budgetLabel = document.createElement('span');
    budgetLabel.className = 'metric-label';
    budgetLabel.textContent = 'วงเงินสนับสนุน';
    const budgetVal = document.createElement('strong');
    budgetVal.className = 'metric-value';
    budgetVal.textContent = formatBaht(grant.budget);
    budgetBox.append(budgetLabel, budgetVal);

    const deadlineBox = document.createElement('div');
    deadlineBox.className = 'metric-item';
    const deadlineLabel = document.createElement('span');
    deadlineLabel.className = 'metric-label';
    deadlineLabel.textContent = 'วันปิดรับ';
    const deadlineVal = document.createElement('strong');
    deadlineVal.className = 'metric-value';
    deadlineVal.textContent = formatThaiDateShort(grant.deadline);
    deadlineBox.append(deadlineLabel, deadlineVal);

    metrics.append(budgetBox, deadlineBox);

    const footer = document.createElement('div');
    footer.className = 'card-footer';

    const coord = document.createElement('span');
    coord.textContent = `ผู้ประสานงาน: ${grant.coordinator}`;

    const hint = document.createElement('span');
    hint.className = 'card-action-hint';
    hint.textContent = 'ดูรายละเอียด ›';

    footer.append(coord, hint);

    btn.append(cardTop, titleRow, metrics, footer);
    btn.addEventListener('click', () => openModal(grant, btn));

    li.appendChild(btn);
    return li;
  }

  function renderList() {
    syncControlStates();
    const visible = filterAndSortGrants(state.grants, state);

    els.grantsList.innerHTML = '';
    els.resultSummary.textContent = `แสดง ${visible.length} จาก ${state.grants.length} ทุน`;

    if (visible.length === 0) {
      els.emptyState.hidden = false;
      return;
    }

    els.emptyState.hidden = true;
    const frag = document.createDocumentFragment();
    visible.forEach((grant) => frag.appendChild(createGrantCard(grant)));
    els.grantsList.appendChild(frag);
  }

  function openModal(grant, triggerEl) {
    state.activeGrant = grant;
    state.lastFocusedEl = triggerEl || document.activeElement;

    els.modalStatusBadge.className = `badge badge--${grant.statusKey}`;
    els.modalStatusBadge.textContent = getStatusBadgeText(grant);
    els.modalGrantId.textContent = grant.id;
    els.modalTitle.textContent = grant.name;
    els.modalSource.textContent = grant.source;

    els.modalDeadlineBox.className = `deadline-box deadline-box--${grant.statusKey}`;
    els.modalDeadlineDate.textContent = `${formatThaiDateFull(grant.deadline)} (${grant.deadline})`;
    els.modalDeadlineDays.textContent = getDaysDescription(grant);

    els.modalBudget.textContent = formatBaht(grant.budget);
    els.modalCoordinator.textContent = grant.coordinator;

    els.modal.hidden = false;
    document.body.style.overflow = 'hidden';
    els.modalCloseX.focus();
  }

  function closeModal() {
    if (els.modal.hidden) return;
    els.modal.hidden = true;
    document.body.style.overflow = '';
    state.activeGrant = null;
    if (state.lastFocusedEl && typeof state.lastFocusedEl.focus === 'function') {
      state.lastFocusedEl.focus();
    }
  }

  async function copyActiveGrant() {
    if (!state.activeGrant) return;
    const text = buildCopyText(state.activeGrant);

    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(text);
      } else {
        const ta = document.createElement('textarea');
        ta.value = text;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        ta.remove();
      }
      showToast('คัดลอกสรุปทุนแล้ว');
    } catch (_err) {
      showToast('ไม่สามารถคัดลอกอัตโนมัติได้');
    }
  }

  function resetFilters() {
    state.status = 'open';
    state.source = 'all';
    state.query = '';
    state.sort = 'deadline';
    els.searchInput.value = '';
    els.sortSelect.value = 'deadline';
    renderList();
  }

  // Event bindings
  els.searchInput.addEventListener('input', (e) => {
    state.query = e.target.value;
    renderList();
  });

  els.searchClearBtn.addEventListener('click', () => {
    state.query = '';
    els.searchInput.value = '';
    els.searchInput.focus();
    renderList();
  });

  els.statusTabs.addEventListener('click', (e) => {
    const tab = e.target.closest('[data-status]');
    if (!tab) return;
    state.status = tab.dataset.status;
    renderList();
  });

  [els.kpiOpenBtn, els.kpiSoonBtn].forEach((btn) => {
    btn.addEventListener('click', () => {
      state.status = btn.dataset.statusShortcut;
      renderList();
    });
  });

  els.sourceChips.addEventListener('click', (e) => {
    const chip = e.target.closest('[data-source]');
    if (!chip) return;
    state.source = chip.dataset.source;
    renderList();
  });

  els.sortSelect.addEventListener('change', (e) => {
    state.sort = e.target.value;
    renderList();
  });

  els.resetFiltersBtn.addEventListener('click', resetFilters);
  els.modalCloseX.addEventListener('click', closeModal);
  els.modalCloseBtn.addEventListener('click', closeModal);
  els.modalCopyBtn.addEventListener('click', copyActiveGrant);

  els.modal.addEventListener('click', (e) => {
    if (e.target === els.modal) closeModal();
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && !els.modal.hidden) {
      closeModal();
    }
  });

  // Load CSV via PapaParse
  if (typeof Papa === 'undefined') {
    els.loadingState.hidden = true;
    els.errorState.hidden = false;
    els.errorMessage.textContent = 'ไม่สามารถโหลดไลบรารี PapaParse จาก CDN ได้ กรุณาตรวจสอบการเชื่อมต่ออินเทอร์เน็ต';
    return;
  }

  Papa.parse(CSV_PATH, {
    download: true,
    header: true,
    skipEmptyLines: true,
    complete: (results) => {
      els.loadingState.hidden = true;
      const rows = (results.data || []).filter((r) => r && String(r['รหัส'] || '').trim() !== '');
      if (rows.length === 0) {
        els.errorState.hidden = false;
        els.errorMessage.textContent = 'ไม่พบรายการทุนในไฟล์ data/grants.csv';
        return;
      }

      state.grants = rows.map((row) => classifyGrant(row, REF_DATE));
      renderSummary();
      renderSourceChips();
      renderList();
    },
    error: () => {
      els.loadingState.hidden = true;
      els.errorState.hidden = false;
    },
  });
}

if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', initApp);
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = {
    REF_DATE,
    SOON_THRESHOLD_DAYS,
    diffDays,
    classifyGrant,
    computeSummary,
    filterAndSortGrants,
    formatBaht,
    formatThaiDateShort,
    formatThaiDateFull,
    getStatusBadgeText,
    getDaysDescription,
    buildCopyText,
    getOrderedSources,
  };
}
