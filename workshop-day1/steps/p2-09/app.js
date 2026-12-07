(() => {
  "use strict";

  const CSV_PATH = "room-bookings.csv";
  const START_HOUR = 8;
  const END_HOUR = 17;
  const START_MINUTES = START_HOUR * 60;
  const END_MINUTES = END_HOUR * 60;
  const TOTAL_MINUTES = END_MINUTES - START_MINUTES;
  const PALETTE_COUNT = 6;

  const ROOM_CAPACITIES = {
    "ห้องประชุม 1": 20,
    "ห้องประชุม 2": 12,
    "ห้องปัญญาประดิษฐ์ประยุกต์": 30,
    "ห้องประชุมเล็ก": 8,
  };

  const THAI_WEEKDAYS = [
    "วันอาทิตย์",
    "วันจันทร์",
    "วันอังคาร",
    "วันพุธ",
    "วันพฤหัสบดี",
    "วันศุกร์",
    "วันเสาร์",
  ];

  const THAI_SHORT_MONTHS = [
    "ม.ค.",
    "ก.พ.",
    "มี.ค.",
    "เม.ย.",
    "พ.ค.",
    "มิ.ย.",
    "ก.ค.",
    "ส.ค.",
    "ก.ย.",
    "ต.ค.",
    "พ.ย.",
    "ธ.ค.",
  ];

  const els = {
    summaryCards: document.getElementById("summary-cards"),
    statTotalBookings: document.getElementById("stat-total-bookings"),
    statTotalMeta: document.getElementById("stat-total-meta"),
    statConflictCard: document.getElementById("stat-conflict-card"),
    statConflictPairs: document.getElementById("stat-conflict-pairs"),
    statConflictMeta: document.getElementById("stat-conflict-meta"),
    statTopRoomCard: document.getElementById("stat-top-room-card"),
    statTopRoom: document.getElementById("stat-top-room"),
    statTopRoomMeta: document.getElementById("stat-top-room-meta"),
    statTotalHours: document.getElementById("stat-total-hours"),
    statHoursMeta: document.getElementById("stat-hours-meta"),
    statOvercapCard: document.getElementById("stat-overcap-card"),
    statOvercapCount: document.getElementById("stat-overcap-count"),
    statOvercapMeta: document.getElementById("stat-overcap-meta"),
    filterBar: document.getElementById("filter-bar"),
    filterRoom: document.getElementById("filter-room"),
    filterDepartment: document.getElementById("filter-department"),
    filterConflictsBtn: document.getElementById("filter-conflicts-btn"),
    filterResetBtn: document.getElementById("filter-reset-btn"),
    filterResultSummary: document.getElementById("filter-result-summary"),
    weekRange: document.getElementById("week-range"),
    roomLegend: document.getElementById("room-legend"),
    statusBanner: document.getElementById("status-banner"),
    emptyFilterState: document.getElementById("empty-filter-state"),
    emptyFilterDetail: document.getElementById("empty-filter-detail"),
    emptyResetBtn: document.getElementById("empty-reset-btn"),
    scheduleGrid: document.getElementById("schedule-grid"),
    scheduleMobileList: document.getElementById("schedule-mobile-list"),
    conflictSection: document.getElementById("conflict-section"),
    csvFileInput: document.getElementById("csv-file-input"),
    modalBackdrop: document.getElementById("booking-modal-backdrop"),
    modalDialog: document.getElementById("booking-detail-modal"),
    modalStatusBadges: document.getElementById("modal-status-badges"),
    modalTitle: document.getElementById("modal-title"),
    modalBookingId: document.getElementById("modal-booking-id"),
    modalDepartment: document.getElementById("modal-department"),
    modalRoom: document.getElementById("modal-room"),
    modalDatetime: document.getElementById("modal-datetime"),
    modalAttendees: document.getElementById("modal-attendees"),
    modalAlerts: document.getElementById("modal-alerts"),
    modalCloseX: document.getElementById("modal-close-x"),
    modalCloseBtn: document.getElementById("modal-close-btn"),
  };

  let lastFocusedTrigger = null;

  const appState = {
    allBookings: [],
    allConflictPairs: [],
    allConflictDetailsByBooking: new Map(),
    roomPaletteMap: new Map(),
    weekDays: [],
    filters: {
      room: "",
      department: "",
      onlyConflicts: false,
    },
  };

  let highlightTimer = null;

  function parseTimeToMinutes(timeStr) {
    if (typeof timeStr !== "string") return null;
    const match = timeStr.trim().match(/^(\d{1,2}):(\d{2})$/);
    if (!match) return null;
    const hours = Number(match[1]);
    const minutes = Number(match[2]);
    if (hours < 0 || hours > 23 || minutes < 0 || minutes > 59) return null;
    return hours * 60 + minutes;
  }

  function parseIsoDate(dateStr) {
    if (typeof dateStr !== "string") return null;
    const match = dateStr.trim().match(/^(\d{4})-(\d{2})-(\d{2})$/);
    if (!match) return null;
    const year = Number(match[1]);
    const month = Number(match[2]);
    const day = Number(match[3]);
    const date = new Date(year, month - 1, day);
    if (
      date.getFullYear() !== year ||
      date.getMonth() !== month - 1 ||
      date.getDate() !== day
    ) {
      return null;
    }
    return date;
  }

  function toIsoDate(date) {
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, "0");
    const day = String(date.getDate()).padStart(2, "0");
    return `${year}-${month}-${day}`;
  }

  function formatThaiDate(date) {
    return `${date.getDate()} ${THAI_SHORT_MONTHS[date.getMonth()]} ${date.getFullYear()}`;
  }

  function formatHourLabel(hour) {
    return `${String(hour).padStart(2, "0")}:00`;
  }

  function formatMinutesToTime(totalMinutes) {
    const hours = Math.floor(totalMinutes / 60);
    const minutes = totalMinutes % 60;
    return `${String(hours).padStart(2, "0")}:${String(minutes).padStart(2, "0")}`;
  }

  function formatThaiDateWithWeekday(isoDate) {
    const date = parseIsoDate(isoDate);
    if (!date) return isoDate;
    return `${THAI_WEEKDAYS[date.getDay()]}ที่ ${formatThaiDate(date)}`;
  }

  function formatHoursNumber(totalMinutes) {
    const hours = totalMinutes / 60;
    if (Number.isInteger(hours)) return String(hours);
    return hours.toFixed(1).replace(/\.0$/, "");
  }

  function getRoomCapacity(room) {
    return Object.prototype.hasOwnProperty.call(ROOM_CAPACITIES, room)
      ? ROOM_CAPACITIES[room]
      : null;
  }

  function isOverCapacity(booking) {
    const capacity = getRoomCapacity(booking.room);
    return capacity !== null && booking.attendees > capacity;
  }

  function buildWeekDays(bookings) {
    const validDates = bookings
      .map((b) => parseIsoDate(b.date))
      .filter(Boolean)
      .sort((a, b) => a.getTime() - b.getTime());

    const anchorDate = validDates.length > 0 ? validDates[0] : new Date();
    const dayOfWeek = anchorDate.getDay();
    const diffToMonday = dayOfWeek === 0 ? -6 : 1 - dayOfWeek;

    const monday = new Date(
      anchorDate.getFullYear(),
      anchorDate.getMonth(),
      anchorDate.getDate() + diffToMonday
    );

    const days = [];
    for (let i = 0; i < 5; i += 1) {
      const current = new Date(
        monday.getFullYear(),
        monday.getMonth(),
        monday.getDate() + i
      );
      days.push({
        dateObj: current,
        isoDate: toIsoDate(current),
        dayName: THAI_WEEKDAYS[current.getDay()],
        displayDate: formatThaiDate(current),
      });
    }
    return days;
  }

  function buildRoomPaletteMap(bookings) {
    const uniqueRooms = Array.from(new Set(bookings.map((b) => b.room))).sort(
      (a, b) => a.localeCompare(b, "th")
    );
    const map = new Map();
    uniqueRooms.forEach((room, index) => {
      map.set(room, `room-palette-${index % PALETTE_COUNT}`);
    });
    return map;
  }

  function normalizeRows(rawRows) {
    const bookings = [];
    for (const row of rawRows) {
      const date = row["วันที่"] || "";
      const startTime = row["เวลาเริ่ม"] || "";
      const endTime = row["เวลาสิ้นสุด"] || "";
      const room = row["ห้อง"] || "";
      const title = row["หัวข้อ"] || "";
      const startMinutes = parseTimeToMinutes(startTime);
      const endMinutes = parseTimeToMinutes(endTime);

      if (
        !parseIsoDate(date) ||
        startMinutes === null ||
        endMinutes === null ||
        endMinutes <= startMinutes
      ) {
        continue;
      }

      bookings.push({
        _uid: row["เลขที่จอง"] || `row-${bookings.length + 1}`,
        id: row["เลขที่จอง"] || "",
        date,
        startTime,
        endTime,
        room,
        title,
        department: row["หน่วยงาน"] || "",
        attendees: Number.parseInt(row["จำนวนผู้เข้าร่วม"], 10) || 0,
        startMinutes,
        endMinutes,
      });
    }
    return bookings;
  }

  /**
   * ตรวจจับรายการที่เวลาชนกันตามนิยามใน PLAN.md:
   * ห้องเดียวกัน + วันเดียวกัน + startA < endB && startB < endA
   * (กรณีจบและเริ่มต่อกันพอดี เช่น 10:30 ไม่นับว่าชน)
   */
  function detectConflicts(bookings) {
    const groups = new Map();
    for (const booking of bookings) {
      const key = `${booking.date}||${booking.room}`;
      if (!groups.has(key)) {
        groups.set(key, []);
      }
      groups.get(key).push(booking);
    }

    const pairs = [];
    const conflictDetailsByBooking = new Map();

    const addConflictDetail = (booking, partner, overlapText) => {
      if (!conflictDetailsByBooking.has(booking)) {
        conflictDetailsByBooking.set(booking, []);
      }
      conflictDetailsByBooking.get(booking).push({ partner, overlapText });
    };

    for (const group of groups.values()) {
      const sorted = [...group].sort((a, b) => {
        if (a.startMinutes !== b.startMinutes) return a.startMinutes - b.startMinutes;
        if (a.endMinutes !== b.endMinutes) return a.endMinutes - b.endMinutes;
        return a.id.localeCompare(b.id, "th");
      });

      for (let i = 0; i < sorted.length; i += 1) {
        for (let j = i + 1; j < sorted.length; j += 1) {
          const a = sorted[i];
          const b = sorted[j];

          if (a.startMinutes < b.endMinutes && b.startMinutes < a.endMinutes) {
            const overlapStart = Math.max(a.startMinutes, b.startMinutes);
            const overlapEnd = Math.min(a.endMinutes, b.endMinutes);
            const overlapStartText = formatMinutesToTime(overlapStart);
            const overlapEndText = formatMinutesToTime(overlapEnd);
            const overlapText = `${overlapStartText} – ${overlapEndText} น.`;

            pairs.push({
              date: a.date,
              room: a.room,
              bookingA: a,
              bookingB: b,
              overlapStart,
              overlapEnd,
              overlapStartText,
              overlapEndText,
              overlapMinutes: overlapEnd - overlapStart,
            });

            addConflictDetail(a, b, overlapText);
            addConflictDetail(b, a, overlapText);
          }
        }
      }
    }

    pairs.sort((p1, p2) => {
      if (p1.date !== p2.date) return p1.date.localeCompare(p2.date);
      if (p1.overlapStart !== p2.overlapStart) return p1.overlapStart - p2.overlapStart;
      return p1.room.localeCompare(p2.room, "th");
    });

    return { pairs, conflictDetailsByBooking };
  }

  /**
   * จัดคอลัมน์ย่อยสำหรับรายการที่เกิดขึ้นพร้อมกันในวันเดียวกัน
   * เพื่อให้กล่องทุกรายการแสดงเคียงข้างกันได้โดยไม่ทับบังข้อความ
   */
  function layoutDayBookings(dayBookings) {
    const sorted = [...dayBookings].sort((a, b) => {
      if (a.startMinutes !== b.startMinutes) return a.startMinutes - b.startMinutes;
      if (a.endMinutes !== b.endMinutes) return b.endMinutes - a.endMinutes;
      return a.room.localeCompare(b.room, "th");
    });

    const clusters = [];
    let currentCluster = [];
    let clusterEnd = -1;

    for (const item of sorted) {
      if (currentCluster.length > 0 && item.startMinutes >= clusterEnd) {
        clusters.push(currentCluster);
        currentCluster = [];
        clusterEnd = -1;
      }
      currentCluster.push(item);
      clusterEnd = Math.max(clusterEnd, item.endMinutes);
    }
    if (currentCluster.length > 0) {
      clusters.push(currentCluster);
    }

    const positioned = [];

    for (const cluster of clusters) {
      const laneEndTimes = [];
      const laneItems = [];

      for (const item of cluster) {
        let laneIndex = laneEndTimes.findIndex((end) => end <= item.startMinutes);
        if (laneIndex === -1) {
          laneIndex = laneEndTimes.length;
          laneEndTimes.push(item.endMinutes);
          laneItems.push([]);
        } else {
          laneEndTimes[laneIndex] = item.endMinutes;
        }
        laneItems[laneIndex].push(item);
        positioned.push({ booking: item, lane: laneIndex, totalLanes: 1, colSpan: 1 });
      }

      const totalLanes = laneEndTimes.length;
      const clusterPositioned = positioned.slice(positioned.length - cluster.length);

      for (const entry of clusterPositioned) {
        entry.totalLanes = totalLanes;
        let span = 1;
        while (entry.lane + span < totalLanes) {
          const nextLaneEvents = laneItems[entry.lane + span];
          const blocked = nextLaneEvents.some(
            (other) =>
              other.startMinutes < entry.booking.endMinutes &&
              entry.booking.startMinutes < other.endMinutes
          );
          if (blocked) break;
          span += 1;
        }
        entry.colSpan = span;
      }
    }

    return positioned;
  }

  function setStatus(message, isError = false) {
    els.statusBanner.textContent = message;
    els.statusBanner.classList.toggle("is-error", isError);
    els.statusBanner.hidden = false;
  }

  function hideStatus() {
    els.statusBanner.hidden = true;
  }

  function renderRoomLegend(roomPaletteMap, roomStatsMap, isFiltered) {
    els.roomLegend.textContent = "";
    if (roomPaletteMap.size === 0) {
      els.roomLegend.hidden = true;
      return;
    }

    const label = document.createElement("span");
    label.className = "legend-label";
    label.textContent = "คำอธิบายสีประจำห้อง:";
    els.roomLegend.appendChild(label);

    for (const [room, paletteClass] of roomPaletteMap.entries()) {
      const stats = roomStatsMap.get(room) || { count: 0 };
      const item = document.createElement("span");
      item.className =
        isFiltered && stats.count === 0
          ? `legend-item ${paletteClass} is-empty`
          : `legend-item ${paletteClass}`;

      const dot = document.createElement("span");
      dot.className = "room-dot";
      dot.setAttribute("aria-hidden", "true");

      const text = document.createElement("span");
      const cap = getRoomCapacity(room);
      text.textContent = cap !== null ? `${room} (จุ ${cap})` : room;

      const countEl = document.createElement("span");
      countEl.className = "legend-count";
      countEl.textContent = `· ${stats.count}`;

      item.appendChild(dot);
      item.appendChild(text);
      item.appendChild(countEl);
      els.roomLegend.appendChild(item);
    }

    const statusNotes = document.createElement("div");
    statusNotes.className = "legend-status-notes";

    const conflictNote = document.createElement("span");
    conflictNote.className = "legend-conflict-note";
    const conflictSample = document.createElement("span");
    conflictSample.className = "conflict-badge";
    conflictSample.textContent = "ชน";
    const conflictText = document.createElement("span");
    conflictText.textContent = "เวลาชนกัน";
    conflictNote.appendChild(conflictSample);
    conflictNote.appendChild(conflictText);

    const overcapNote = document.createElement("span");
    overcapNote.className = "legend-overcap-note";
    const overcapSample = document.createElement("span");
    overcapSample.className = "overcap-badge";
    overcapSample.textContent = "เกินความจุ";
    const overcapText = document.createElement("span");
    overcapText.textContent = "ผู้เข้าร่วมเกินความจุห้อง";
    overcapNote.appendChild(overcapSample);
    overcapNote.appendChild(overcapText);

    statusNotes.appendChild(conflictNote);
    statusNotes.appendChild(overcapNote);
    els.roomLegend.appendChild(statusNotes);

    els.roomLegend.hidden = false;
  }

  function computeRoomStats(bookings) {
    const stats = new Map();
    for (const booking of bookings) {
      const duration = Math.max(0, booking.endMinutes - booking.startMinutes);
      if (!stats.has(booking.room)) {
        stats.set(booking.room, { count: 0, minutes: 0 });
      }
      const entry = stats.get(booking.room);
      entry.count += 1;
      entry.minutes += duration;
    }
    return stats;
  }

  function renderSummaryCards(
    filteredBookings,
    filteredPairs,
    filteredConflictedCount,
    roomPaletteMap,
    roomStatsMap,
    isFiltered,
    totalAllBookings
  ) {
    const uniqueDates = new Set(filteredBookings.map((b) => b.date));
    const activeRoomsCount = roomStatsMap.size;
    const totalMinutes = filteredBookings.reduce(
      (sum, b) => sum + Math.max(0, b.endMinutes - b.startMinutes),
      0
    );

    // 1. จำนวนการจองทั้งหมด
    els.statTotalBookings.textContent = String(filteredBookings.length);
    if (filteredBookings.length === 0) {
      els.statTotalMeta.textContent = `จากทั้งหมด ${totalAllBookings} รายการ`;
    } else if (isFiltered) {
      els.statTotalMeta.textContent = `จากทั้งหมด ${totalAllBookings} รายการ · ${activeRoomsCount} ห้อง`;
    } else {
      els.statTotalMeta.textContent = `${activeRoomsCount} ห้องประชุม · ${uniqueDates.size} วันทำการ`;
    }

    // 2. จำนวนคู่ที่ชนกัน
    els.statConflictPairs.textContent = String(filteredPairs.length);
    els.statConflictCard.classList.toggle("has-conflicts", filteredPairs.length > 0);
    els.statConflictCard.classList.toggle("no-conflicts", filteredPairs.length === 0);
    if (filteredPairs.length > 0) {
      els.statConflictMeta.textContent = `เกี่ยวข้อง ${filteredConflictedCount} รายการที่แสดง · คลิกดูรายละเอียด`;
    } else {
      els.statConflictMeta.textContent = isFiltered
        ? "ไม่มีรายการเวลาชนกันตามเงื่อนไขที่เลือก"
        : "ไม่มีรายการเวลาชนกันในสัปดาห์นี้";
    }

    // 3. ห้องที่ถูกจองมากที่สุด
    let topRoom = "-";
    let topStats = { count: 0, minutes: 0 };
    for (const [room, stats] of roomStatsMap.entries()) {
      if (
        stats.count > topStats.count ||
        (stats.count === topStats.count && stats.minutes > topStats.minutes) ||
        (stats.count === topStats.count &&
          stats.minutes === topStats.minutes &&
          room.localeCompare(topRoom, "th") < 0)
      ) {
        topRoom = room;
        topStats = stats;
      }
    }

    els.statTopRoomCard.className = "summary-card";
    const topPalette = topStats.count > 0 ? roomPaletteMap.get(topRoom) : null;
    if (topPalette) {
      els.statTopRoomCard.classList.add(topPalette, "has-room-accent");
    }
    els.statTopRoom.textContent = topRoom;
    els.statTopRoom.title = topRoom;
    els.statTopRoomMeta.textContent =
      topStats.count > 0
        ? `${topStats.count} รายการ · รวม ${formatHoursNumber(topStats.minutes)} ชั่วโมง`
        : "ไม่มีข้อมูลตามเงื่อนไขที่เลือก";

    // 4. ชั่วโมงการใช้ห้องรวม
    els.statTotalHours.textContent = formatHoursNumber(totalMinutes);
    const avgMinutesPerDay =
      uniqueDates.size > 0 ? totalMinutes / uniqueDates.size : 0;
    els.statHoursMeta.textContent =
      filteredBookings.length > 0
        ? `เฉลี่ย ${formatHoursNumber(avgMinutesPerDay)} ชั่วโมง/วัน`
        : "เฉลี่ย 0 ชั่วโมง/วัน";

    // 5. รายการที่เกินความจุห้อง
    const overCapBookings = filteredBookings.filter(isOverCapacity);
    els.statOvercapCount.textContent = String(overCapBookings.length);
    els.statOvercapCard.classList.toggle("has-overcap", overCapBookings.length > 0);
    els.statOvercapCard.classList.toggle("no-overcap", overCapBookings.length === 0);
    if (overCapBookings.length > 0) {
      const ids = overCapBookings.map((b) => b.id).filter(Boolean);
      els.statOvercapMeta.textContent =
        ids.length > 0 && ids.length <= 4
          ? `รายการ: ${ids.join(", ")}`
          : "ผู้เข้าร่วมเกินความจุสูงสุดของห้อง";
    } else {
      els.statOvercapMeta.textContent = isFiltered
        ? "ไม่มีรายการเกินความจุตามเงื่อนไขที่เลือก"
        : "ทุกรายการอยู่ในความจุห้อง";
    }

    els.summaryCards.hidden = false;
  }

  function attachCardInteraction(card, booking, isConflict, overCap) {
    card.tabIndex = 0;
    card.setAttribute("role", "button");

    const labelParts = [
      booking.id ? `เลขที่จอง ${booking.id}` : "",
      booking.room,
      booking.title,
      `เวลา ${booking.startTime} ถึง ${booking.endTime} น.`,
    ].filter(Boolean);
    if (isConflict) labelParts.push("สถานะเวลาชนกัน");
    if (overCap) labelParts.push("สถานะเกินความจุห้อง");
    labelParts.push("กด Enter เพื่อดูรายละเอียด");
    card.setAttribute("aria-label", labelParts.join(" "));

    const open = () => openBookingModal(booking, card);
    card.addEventListener("click", open);
    card.addEventListener("keydown", (event) => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        open();
      }
    });
  }

  function openBookingModal(booking, triggerEl) {
    lastFocusedTrigger = triggerEl || document.activeElement || null;

    const conflictsForCard = appState.allConflictDetailsByBooking.get(booking) || [];
    const isConflict = conflictsForCard.length > 0;
    const capacity = getRoomCapacity(booking.room);
    const overCap = isOverCapacity(booking);
    const paletteClass = appState.roomPaletteMap.get(booking.room) || "room-palette-0";

    // Status badges in header
    els.modalStatusBadges.textContent = "";
    if (isConflict) {
      const conflictBadge = document.createElement("span");
      conflictBadge.className = "conflict-badge";
      conflictBadge.textContent = "ชน";
      els.modalStatusBadges.appendChild(conflictBadge);
    }
    if (overCap) {
      const overcapBadge = document.createElement("span");
      overcapBadge.className = "overcap-badge";
      overcapBadge.textContent = "เกินความจุ";
      els.modalStatusBadges.appendChild(overcapBadge);
    }

    els.modalTitle.textContent = booking.title || "-";
    els.modalBookingId.textContent = booking.id || "-";
    els.modalDepartment.textContent = booking.department || "-";

    // Room cell with consistent room color pill + capacity
    els.modalRoom.textContent = "";
    const roomWrap = document.createElement("div");
    roomWrap.className = "detail-room-wrap";

    const roomPill = document.createElement("span");
    roomPill.className = `conflict-room-pill ${paletteClass}`;
    const roomDot = document.createElement("span");
    roomDot.className = "room-dot";
    roomDot.setAttribute("aria-hidden", "true");
    const roomText = document.createElement("span");
    roomText.textContent = booking.room || "-";
    roomPill.appendChild(roomDot);
    roomPill.appendChild(roomText);
    roomWrap.appendChild(roomPill);

    if (capacity !== null) {
      const capHint = document.createElement("span");
      capHint.className = "detail-capacity-hint";
      capHint.textContent = `(ความจุสูงสุด ${capacity} คน)`;
      roomWrap.appendChild(capHint);
    }
    els.modalRoom.appendChild(roomWrap);

    // Date & time
    const durationMin = Math.max(0, booking.endMinutes - booking.startMinutes);
    els.modalDatetime.textContent = `${formatThaiDateWithWeekday(booking.date)} · ${booking.startTime} – ${booking.endTime} น. (${formatHoursNumber(durationMin)} ชั่วโมง)`;

    // Attendees + explicit over-capacity label
    els.modalAttendees.textContent = "";
    const attWrap = document.createElement("div");
    attWrap.className = "detail-attendees-wrap";
    const attText = document.createElement("span");
    attText.textContent =
      capacity !== null
        ? `${booking.attendees} คน (ความจุห้อง ${capacity} คน)`
        : `${booking.attendees} คน`;
    attWrap.appendChild(attText);

    if (overCap) {
      const overBadge = document.createElement("span");
      overBadge.className = "overcap-badge";
      overBadge.textContent = "เกินความจุ";
      attWrap.appendChild(overBadge);
    }
    els.modalAttendees.appendChild(attWrap);

    // Detailed warning alerts
    els.modalAlerts.textContent = "";
    if (isConflict) {
      const conflictBox = document.createElement("div");
      conflictBox.className = "modal-alert-box modal-alert-conflict";
      const heading = document.createElement("strong");
      heading.textContent = "แจ้งเตือน: เวลาชนกัน";
      conflictBox.appendChild(heading);

      for (const info of conflictsForCard) {
        const line = document.createElement("div");
        const partnerId = info.partner.id || "-";
        line.textContent = `ชนกับ ${partnerId} (${info.partner.startTime}–${info.partner.endTime} น. · ${info.partner.title}) — ทับกันช่วง ${info.overlapText}`;
        conflictBox.appendChild(line);
      }
      els.modalAlerts.appendChild(conflictBox);
    }

    if (overCap && capacity !== null) {
      const overBox = document.createElement("div");
      overBox.className = "modal-alert-box modal-alert-overcap";
      const heading = document.createElement("strong");
      heading.textContent = "แจ้งเตือน: เกินความจุห้อง";
      const desc = document.createElement("div");
      desc.textContent = `จำนวนผู้เข้าร่วม ${booking.attendees} คน เกินความจุห้อง ${booking.room} (${capacity} คน) อยู่ ${booking.attendees - capacity} คน`;
      overBox.appendChild(heading);
      overBox.appendChild(desc);
      els.modalAlerts.appendChild(overBox);
    }

    els.modalAlerts.hidden = !isConflict && !overCap;
    els.modalBackdrop.hidden = false;

    if (els.modalCloseX && typeof els.modalCloseX.focus === "function") {
      els.modalCloseX.focus();
    }
  }

  function closeBookingModal() {
    if (els.modalBackdrop.hidden) return;
    els.modalBackdrop.hidden = true;
    if (
      lastFocusedTrigger &&
      typeof lastFocusedTrigger.focus === "function"
    ) {
      lastFocusedTrigger.focus();
    }
    lastFocusedTrigger = null;
  }

  function createBookingCard(entry, roomPaletteMap, conflictDetailsByBooking) {
    const { booking, lane, totalLanes, colSpan } = entry;
    const clampedStart = Math.max(booking.startMinutes, START_MINUTES);
    const clampedEnd = Math.min(booking.endMinutes, END_MINUTES);

    const topPct = ((clampedStart - START_MINUTES) / TOTAL_MINUTES) * 100;
    const heightPct = ((clampedEnd - clampedStart) / TOTAL_MINUTES) * 100;
    const leftPct = (lane / totalLanes) * 100;
    const widthPct = (colSpan / totalLanes) * 100;

    const conflictsForCard = conflictDetailsByBooking.get(booking) || [];
    const isConflict = conflictsForCard.length > 0;
    const overCap = isOverCapacity(booking);
    const capacity = getRoomCapacity(booking.room);

    const paletteClass = roomPaletteMap.get(booking.room) || "room-palette-0";
    const card = document.createElement("article");
    const classNames = ["booking-card", paletteClass];
    if (isConflict) classNames.push("is-conflict");
    if (overCap) classNames.push("is-overcap");
    card.className = classNames.join(" ");
    card.dataset.bookingUid = booking._uid;
    card.style.top = `calc(${topPct.toFixed(4)}% + 1px)`;
    card.style.height = `calc(${heightPct.toFixed(4)}% - 2px)`;
    card.style.left = `calc(${leftPct.toFixed(4)}% + 2px)`;
    card.style.width = `calc(${widthPct.toFixed(4)}% - 4px)`;

    const timeText = `${booking.startTime} – ${booking.endTime} น.`;
    const tooltipLines = [
      `${booking.room}`,
      `${booking.title}`,
      `เวลา: ${timeText}`,
    ];
    if (booking.id) tooltipLines.unshift(`เลขที่จอง: ${booking.id}`);
    if (booking.department) tooltipLines.push(`หน่วยงาน: ${booking.department}`);
    if (booking.attendees > 0) {
      tooltipLines.push(
        capacity !== null
          ? `จำนวนผู้เข้าร่วม: ${booking.attendees} คน (ความจุ ${capacity} คน)`
          : `จำนวนผู้เข้าร่วม: ${booking.attendees} คน`
      );
    }
    if (overCap && capacity !== null) {
      tooltipLines.push(`เกินความจุ: เกินอยู่ ${booking.attendees - capacity} คน`);
    }
    if (isConflict) {
      for (const info of conflictsForCard) {
        const partnerLabel = info.partner.id || info.partner.title;
        tooltipLines.push(`เวลาชนกับ ${partnerLabel} (ทับกันช่วง ${info.overlapText})`);
      }
    }
    card.title = tooltipLines.join("\n");

    const topRow = document.createElement("div");
    topRow.className = "booking-card-top";

    const timeEl = document.createElement("div");
    timeEl.className = "booking-time";
    timeEl.textContent = timeText;
    topRow.appendChild(timeEl);

    if (isConflict || overCap) {
      const badgesWrap = document.createElement("div");
      badgesWrap.className = "booking-badges";
      if (isConflict) {
        const badgeEl = document.createElement("span");
        badgeEl.className = "conflict-badge";
        badgeEl.textContent = "ชน";
        badgesWrap.appendChild(badgeEl);
      }
      if (overCap) {
        const overBadgeEl = document.createElement("span");
        overBadgeEl.className = "overcap-badge";
        overBadgeEl.textContent = "เกินความจุ";
        badgesWrap.appendChild(overBadgeEl);
      }
      topRow.appendChild(badgesWrap);
    }

    const roomEl = document.createElement("div");
    roomEl.className = "booking-room";

    const roomDotEl = document.createElement("span");
    roomDotEl.className = "booking-room-dot";
    roomDotEl.setAttribute("aria-hidden", "true");

    const roomNameEl = document.createElement("span");
    roomNameEl.className = "booking-room-name";
    roomNameEl.textContent = booking.room;

    roomEl.appendChild(roomDotEl);
    roomEl.appendChild(roomNameEl);

    const titleEl = document.createElement("div");
    titleEl.className = "booking-title";
    titleEl.textContent = booking.title;

    card.appendChild(topRow);
    card.appendChild(roomEl);
    card.appendChild(titleEl);

    attachCardInteraction(card, booking, isConflict, overCap);

    return card;
  }

  function highlightBookings(uids) {
    if (highlightTimer) {
      clearTimeout(highlightTimer);
      highlightTimer = null;
    }

    const isMobileView =
      typeof window !== "undefined" &&
      typeof window.matchMedia === "function" &&
      window.matchMedia("(max-width: 719px)").matches;

    const container = isMobileView ? els.scheduleMobileList : els.scheduleGrid;
    const selector = isMobileView ? ".mobile-booking-card" : ".booking-card";

    const previousDesktop = els.scheduleGrid.querySelectorAll(".booking-card.is-highlighted");
    previousDesktop.forEach((el) => el.classList.remove("is-highlighted"));
    const previousMobile = els.scheduleMobileList.querySelectorAll(".mobile-booking-card.is-highlighted");
    previousMobile.forEach((el) => el.classList.remove("is-highlighted"));

    const targets = [];
    for (const uid of uids) {
      const card = container.querySelector(
        `${selector}[data-booking-uid="${CSS.escape(uid)}"]`
      );
      if (card) {
        card.classList.add("is-highlighted");
        targets.push(card);
      }
    }

    if (targets.length > 0) {
      targets[0].scrollIntoView({ behavior: "smooth", block: "center" });
      highlightTimer = setTimeout(() => {
        targets.forEach((el) => el.classList.remove("is-highlighted"));
      }, 2600);
    }
  }

  function createConflictBookingLine(booking) {
    const item = document.createElement("div");
    item.className = "conflict-booking-item";

    const idTag = document.createElement("span");
    idTag.className = "booking-id-tag";
    idTag.textContent = booking.id || "-";

    const timeSpan = document.createElement("span");
    timeSpan.className = "conflict-booking-time";
    timeSpan.textContent = `(${booking.startTime}–${booking.endTime} น.)`;

    const titleSpan = document.createElement("span");
    titleSpan.className = "conflict-booking-title";
    titleSpan.textContent = booking.title;

    item.appendChild(idTag);
    item.appendChild(timeSpan);
    item.appendChild(titleSpan);
    return item;
  }

  function renderConflictList(pairs, roomPaletteMap, isFiltered) {
    els.conflictSection.textContent = "";
    els.conflictSection.classList.toggle("is-clean", pairs.length === 0);

    const header = document.createElement("div");
    header.className = "conflict-section-header";

    const heading = document.createElement("h2");
    heading.textContent = `รายการคู่ที่เวลาชนกัน (${pairs.length} คู่)`;
    header.appendChild(heading);

    if (pairs.length > 0) {
      const hint = document.createElement("span");
      hint.className = "conflict-section-hint";
      hint.textContent = "คลิกที่แถวเพื่อเลื่อนไปเน้นรายการบนตาราง";
      header.appendChild(hint);
    }

    els.conflictSection.appendChild(header);

    if (pairs.length === 0) {
      const empty = document.createElement("div");
      empty.className = "conflict-empty";
      empty.textContent = isFiltered
        ? "ไม่พบรายการคู่ที่เวลาชนกันตามเงื่อนไขตัวกรองที่เลือก"
        : "ไม่พบรายการจองที่เวลาชนกันในสัปดาห์นี้";
      els.conflictSection.appendChild(empty);
      els.conflictSection.hidden = false;
      return;
    }

    const tableWrap = document.createElement("div");
    tableWrap.className = "conflict-table-wrap";

    const table = document.createElement("table");
    table.className = "conflict-table";

    const thead = document.createElement("thead");
    const headRow = document.createElement("tr");
    const headers = [
      "ลำดับ",
      "วันที่",
      "ห้อง",
      "เลขที่จองทั้งสองรายการ",
      "ช่วงเวลาที่ทับกัน",
    ];
    for (const label of headers) {
      const th = document.createElement("th");
      th.textContent = label;
      headRow.appendChild(th);
    }
    thead.appendChild(headRow);
    table.appendChild(thead);

    const tbody = document.createElement("tbody");
    pairs.forEach((pair, index) => {
      const tr = document.createElement("tr");
      tr.tabIndex = 0;
      const activateRow = () => {
        highlightBookings([pair.bookingA._uid, pair.bookingB._uid]);
      };
      tr.addEventListener("click", activateRow);
      tr.addEventListener("keydown", (event) => {
        if (event.key === "Enter" || event.key === " ") {
          event.preventDefault();
          activateRow();
        }
      });

      const indexTd = document.createElement("td");
      indexTd.dataset.label = "คู่ที่";
      indexTd.textContent = String(index + 1);

      const dateTd = document.createElement("td");
      dateTd.dataset.label = "วันที่";
      dateTd.textContent = formatThaiDateWithWeekday(pair.date);

      const roomTd = document.createElement("td");
      roomTd.dataset.label = "ห้อง";
      const paletteClass = roomPaletteMap.get(pair.room) || "room-palette-0";
      const roomPill = document.createElement("span");
      roomPill.className = `conflict-room-pill ${paletteClass}`;

      const roomDot = document.createElement("span");
      roomDot.className = "room-dot";
      roomDot.setAttribute("aria-hidden", "true");

      const roomLabel = document.createElement("span");
      roomLabel.textContent = pair.room;

      roomPill.appendChild(roomDot);
      roomPill.appendChild(roomLabel);
      roomTd.appendChild(roomPill);

      const pairTd = document.createElement("td");
      pairTd.dataset.label = "เลขที่จองทั้งสองรายการ";
      const pairBox = document.createElement("div");
      pairBox.className = "conflict-pair-cell";
      pairBox.appendChild(createConflictBookingLine(pair.bookingA));
      pairBox.appendChild(createConflictBookingLine(pair.bookingB));
      pairTd.appendChild(pairBox);

      const overlapTd = document.createElement("td");
      overlapTd.dataset.label = "ช่วงเวลาที่ทับกัน";
      const overlapPill = document.createElement("span");
      overlapPill.className = "overlap-window-pill";
      overlapPill.textContent = `${pair.overlapStartText} – ${pair.overlapEndText} น. (${pair.overlapMinutes} นาที)`;
      overlapTd.appendChild(overlapPill);

      tr.appendChild(indexTd);
      tr.appendChild(dateTd);
      tr.appendChild(roomTd);
      tr.appendChild(pairTd);
      tr.appendChild(overlapTd);
      tbody.appendChild(tr);
    });

    table.appendChild(tbody);
    tableWrap.appendChild(table);
    els.conflictSection.appendChild(tableWrap);
    els.conflictSection.hidden = false;
  }

  function populateSelectOptions(selectEl, values, defaultLabel) {
    selectEl.textContent = "";
    const defaultOpt = document.createElement("option");
    defaultOpt.value = "";
    defaultOpt.textContent = defaultLabel;
    selectEl.appendChild(defaultOpt);

    for (const value of values) {
      const opt = document.createElement("option");
      opt.value = value;
      opt.textContent = value;
      selectEl.appendChild(opt);
    }
  }

  function describeActiveFilters() {
    const parts = [];
    if (appState.filters.room) parts.push(`ห้อง: ${appState.filters.room}`);
    if (appState.filters.department) {
      parts.push(`หน่วยงาน: ${appState.filters.department}`);
    }
    if (appState.filters.onlyConflicts) parts.push("เฉพาะรายการที่เวลาชนกัน");
    return parts.join(" · ");
  }

  function createMobileBookingCard(
    booking,
    roomPaletteMap,
    conflictDetailsByBooking
  ) {
    const conflictsForCard = conflictDetailsByBooking.get(booking) || [];
    const isConflict = conflictsForCard.length > 0;
    const overCap = isOverCapacity(booking);
    const capacity = getRoomCapacity(booking.room);
    const paletteClass = roomPaletteMap.get(booking.room) || "room-palette-0";

    const card = document.createElement("article");
    const classNames = ["mobile-booking-card", paletteClass];
    if (isConflict) classNames.push("is-conflict");
    if (overCap) classNames.push("is-overcap");
    card.className = classNames.join(" ");
    card.dataset.bookingUid = booking._uid;

    const topRow = document.createElement("div");
    topRow.className = "mobile-booking-top";

    const timeGroup = document.createElement("div");
    timeGroup.className = "mobile-booking-time-group";

    const timeEl = document.createElement("span");
    timeEl.className = "mobile-booking-time";
    timeEl.textContent = `${booking.startTime} – ${booking.endTime} น.`;
    timeGroup.appendChild(timeEl);

    if (booking.id) {
      const idEl = document.createElement("span");
      idEl.className = "mobile-booking-id";
      idEl.textContent = booking.id;
      timeGroup.appendChild(idEl);
    }

    topRow.appendChild(timeGroup);

    if (isConflict || overCap) {
      const badgesWrap = document.createElement("div");
      badgesWrap.className = "booking-badges";
      if (isConflict) {
        const badgeEl = document.createElement("span");
        badgeEl.className = "conflict-badge";
        badgeEl.textContent = "ชน";
        badgesWrap.appendChild(badgeEl);
      }
      if (overCap) {
        const overBadgeEl = document.createElement("span");
        overBadgeEl.className = "overcap-badge";
        overBadgeEl.textContent = "เกินความจุ";
        badgesWrap.appendChild(overBadgeEl);
      }
      topRow.appendChild(badgesWrap);
    }

    const roomRow = document.createElement("div");
    roomRow.className = "mobile-booking-room";

    const roomDot = document.createElement("span");
    roomDot.className = "room-dot";
    roomDot.setAttribute("aria-hidden", "true");

    const roomName = document.createElement("span");
    roomName.textContent = booking.room;

    roomRow.appendChild(roomDot);
    roomRow.appendChild(roomName);

    const titleEl = document.createElement("div");
    titleEl.className = "mobile-booking-title";
    titleEl.textContent = booking.title;

    card.appendChild(topRow);
    card.appendChild(roomRow);
    card.appendChild(titleEl);

    const metaParts = [];
    if (booking.department) metaParts.push(booking.department);
    if (booking.attendees > 0) metaParts.push(`${booking.attendees} คน`);
    if (metaParts.length > 0) {
      const metaEl = document.createElement("div");
      metaEl.className = "mobile-booking-meta";
      metaEl.textContent = metaParts.join(" · ");
      card.appendChild(metaEl);
    }

    if (isConflict) {
      const conflictNote = document.createElement("div");
      conflictNote.className = "mobile-booking-conflict-note";
      const noteParts = conflictsForCard.map((info) => {
        const partnerLabel = info.partner.id || info.partner.title;
        return `ชนกับ ${partnerLabel} (${info.overlapText})`;
      });
      conflictNote.textContent = noteParts.join(" · ");
      card.appendChild(conflictNote);
    }

    if (overCap && capacity !== null) {
      const overNote = document.createElement("div");
      overNote.className = "mobile-booking-overcap-note";
      overNote.textContent = `เกินความจุห้อง: ผู้เข้าร่วม ${booking.attendees} คน (ความจุ ${capacity} คน)`;
      card.appendChild(overNote);
    }

    attachCardInteraction(card, booking, isConflict, overCap);

    return card;
  }

  function renderMobileScheduleList(filteredBookings) {
    els.scheduleMobileList.textContent = "";

    if (filteredBookings.length === 0) {
      els.scheduleMobileList.hidden = true;
      return;
    }

    const byDate = new Map();
    for (const day of appState.weekDays) {
      byDate.set(day.isoDate, []);
    }
    for (const booking of filteredBookings) {
      if (!byDate.has(booking.date)) {
        byDate.set(booking.date, []);
      }
      byDate.get(booking.date).push(booking);
    }

    for (const [isoDate, dayBookings] of byDate.entries()) {
      if (dayBookings.length === 0) continue;

      const sorted = [...dayBookings].sort((a, b) => {
        if (a.startMinutes !== b.startMinutes) return a.startMinutes - b.startMinutes;
        if (a.endMinutes !== b.endMinutes) return a.endMinutes - b.endMinutes;
        return a.room.localeCompare(b.room, "th");
      });

      const group = document.createElement("section");
      group.className = "mobile-day-group";

      const header = document.createElement("div");
      header.className = "mobile-day-header";

      const dayTitle = document.createElement("h3");
      dayTitle.className = "mobile-day-title";
      dayTitle.textContent = formatThaiDateWithWeekday(isoDate);

      const countPill = document.createElement("span");
      countPill.className = "mobile-day-count";
      countPill.textContent = `${sorted.length} รายการ`;

      header.appendChild(dayTitle);
      header.appendChild(countPill);

      const itemsWrap = document.createElement("div");
      itemsWrap.className = "mobile-day-items";
      for (const booking of sorted) {
        itemsWrap.appendChild(
          createMobileBookingCard(
            booking,
            appState.roomPaletteMap,
            appState.allConflictDetailsByBooking
          )
        );
      }

      group.appendChild(header);
      group.appendChild(itemsWrap);
      els.scheduleMobileList.appendChild(group);
    }

    els.scheduleMobileList.hidden = false;
  }

  function renderScheduleGrid(filteredBookings) {
    if (filteredBookings.length === 0) {
      els.scheduleGrid.hidden = true;
      els.scheduleGrid.textContent = "";
      els.scheduleMobileList.hidden = true;
      els.scheduleMobileList.textContent = "";
      const filterDesc = describeActiveFilters();
      els.emptyFilterDetail.textContent = filterDesc
        ? `เงื่อนไขปัจจุบัน — ${filterDesc}`
        : "ไม่มีรายการจองที่จะแสดง";
      els.emptyFilterState.hidden = false;
      return;
    }

    els.emptyFilterState.hidden = true;

    const byDate = new Map();
    for (const day of appState.weekDays) {
      byDate.set(day.isoDate, []);
    }
    for (const booking of filteredBookings) {
      if (byDate.has(booking.date)) {
        byDate.get(booking.date).push(booking);
      }
    }

    els.scheduleGrid.textContent = "";

    // Header Row
    const headerRow = document.createElement("div");
    headerRow.className = "schedule-header-row";

    const cornerCell = document.createElement("div");
    cornerCell.className = "time-header-cell";
    cornerCell.textContent = "เวลา";
    headerRow.appendChild(cornerCell);

    for (const day of appState.weekDays) {
      const dayHeader = document.createElement("div");
      dayHeader.className = "day-header-cell";

      const nameEl = document.createElement("div");
      nameEl.className = "day-header-name";
      nameEl.textContent = day.dayName;

      const dateEl = document.createElement("div");
      dateEl.className = "day-header-date";
      dateEl.textContent = day.displayDate;

      dayHeader.appendChild(nameEl);
      dayHeader.appendChild(dateEl);
      headerRow.appendChild(dayHeader);
    }

    // Body Wrapper & Grid
    const bodyWrap = document.createElement("div");
    bodyWrap.className = "schedule-body-wrap";

    const bodyRow = document.createElement("div");
    bodyRow.className = "schedule-body-row";

    // Left Time Axis (08:00 - 17:00)
    const timeAxis = document.createElement("div");
    timeAxis.className = "time-axis";
    const totalHours = END_HOUR - START_HOUR;
    for (let hour = START_HOUR; hour <= END_HOUR; hour += 1) {
      const label = document.createElement("div");
      label.className = "time-label";
      label.style.top = `${((hour - START_HOUR) / totalHours) * 100}%`;
      label.textContent = formatHourLabel(hour);
      timeAxis.appendChild(label);
    }
    bodyRow.appendChild(timeAxis);

    // Day Columns (Mon - Fri)
    for (const day of appState.weekDays) {
      const dayCol = document.createElement("div");
      dayCol.className = "day-column";
      dayCol.dataset.date = day.isoDate;

      const hourSlots = document.createElement("div");
      hourSlots.className = "hour-slots";
      for (let hour = START_HOUR; hour < END_HOUR; hour += 1) {
        const slot = document.createElement("div");
        slot.className = hour === 12 ? "hour-slot is-lunch" : "hour-slot";
        hourSlots.appendChild(slot);
      }

      const eventsLayer = document.createElement("div");
      eventsLayer.className = "events-layer";

      const dayBookings = byDate.get(day.isoDate) || [];
      const positioned = layoutDayBookings(dayBookings);
      for (const entry of positioned) {
        if (
          entry.booking.endMinutes <= START_MINUTES ||
          entry.booking.startMinutes >= END_MINUTES
        ) {
          continue;
        }
        eventsLayer.appendChild(
          createBookingCard(
            entry,
            appState.roomPaletteMap,
            appState.allConflictDetailsByBooking
          )
        );
      }

      dayCol.appendChild(hourSlots);
      dayCol.appendChild(eventsLayer);
      bodyRow.appendChild(dayCol);
    }

    bodyWrap.appendChild(bodyRow);
    els.scheduleGrid.appendChild(headerRow);
    els.scheduleGrid.appendChild(bodyWrap);
    els.scheduleGrid.hidden = false;

    renderMobileScheduleList(filteredBookings);
  }

  function applyFiltersAndRender() {
    const {
      allBookings,
      allConflictPairs,
      allConflictDetailsByBooking,
      roomPaletteMap,
      filters,
    } = appState;

    const isFiltered = Boolean(
      filters.room || filters.department || filters.onlyConflicts
    );

    const filteredBookings = allBookings.filter((booking) => {
      if (filters.room && booking.room !== filters.room) return false;
      if (filters.department && booking.department !== filters.department) {
        return false;
      }
      if (filters.onlyConflicts && !allConflictDetailsByBooking.has(booking)) {
        return false;
      }
      return true;
    });

    const filteredSet = new Set(filteredBookings);
    const filteredPairs = allConflictPairs.filter(
      (pair) => filteredSet.has(pair.bookingA) || filteredSet.has(pair.bookingB)
    );
    const filteredConflictedCount = filteredBookings.filter((b) =>
      allConflictDetailsByBooking.has(b)
    ).length;

    const filteredRoomStats = computeRoomStats(filteredBookings);

    // Sync filter controls UI
    els.filterRoom.value = filters.room;
    els.filterDepartment.value = filters.department;
    els.filterConflictsBtn.setAttribute(
      "aria-pressed",
      String(filters.onlyConflicts)
    );
    els.filterResetBtn.disabled = !isFiltered;
    els.filterResultSummary.textContent = isFiltered
      ? `แสดง ${filteredBookings.length} จาก ${allBookings.length} รายการ`
      : `แสดงทั้งหมด ${allBookings.length} รายการ`;

    renderSummaryCards(
      filteredBookings,
      filteredPairs,
      filteredConflictedCount,
      roomPaletteMap,
      filteredRoomStats,
      isFiltered,
      allBookings.length
    );

    renderRoomLegend(roomPaletteMap, filteredRoomStats, isFiltered);
    renderScheduleGrid(filteredBookings);
    renderConflictList(filteredPairs, roomPaletteMap, isFiltered);
    hideStatus();
  }

  function setDataset(bookings) {
    const { pairs, conflictDetailsByBooking } = detectConflicts(bookings);

    appState.allBookings = bookings;
    appState.allConflictPairs = pairs;
    appState.allConflictDetailsByBooking = conflictDetailsByBooking;
    appState.roomPaletteMap = buildRoomPaletteMap(bookings);
    appState.weekDays = buildWeekDays(bookings);
    appState.filters = { room: "", department: "", onlyConflicts: false };

    const uniqueRooms = Array.from(appState.roomPaletteMap.keys());
    const uniqueDepartments = Array.from(
      new Set(bookings.map((b) => b.department).filter(Boolean))
    ).sort((a, b) => a.localeCompare(b, "th"));

    populateSelectOptions(els.filterRoom, uniqueRooms, "ทุกห้อง");
    populateSelectOptions(els.filterDepartment, uniqueDepartments, "ทุกหน่วยงาน");
    els.filterBar.hidden = false;

    const firstDay = appState.weekDays[0];
    const lastDay = appState.weekDays[appState.weekDays.length - 1];
    els.weekRange.textContent = `${firstDay.dayName}ที่ ${firstDay.displayDate} – ${lastDay.dayName}ที่ ${lastDay.displayDate} · เวลา 08:00 – 17:00 น.`;

    applyFiltersAndRender();
  }

  function resetFilters() {
    appState.filters.room = "";
    appState.filters.department = "";
    appState.filters.onlyConflicts = false;
    applyFiltersAndRender();
  }

  function parseCsvText(csvText) {
    if (typeof Papa === "undefined") {
      setStatus(
        "ไม่สามารถโหลดไลบรารี PapaParse จาก CDN ได้ กรุณาตรวจสอบการเชื่อมต่ออินเทอร์เน็ตแล้วลองใหม่อีกครั้ง",
        true
      );
      return;
    }

    const cleanText = csvText.replace(/^\uFEFF/, "");
    const result = Papa.parse(cleanText, {
      header: true,
      skipEmptyLines: "greedy",
      transformHeader: (header) => header.trim(),
      transform: (value) => value.trim(),
    });

    if (result.errors && result.errors.length > 0 && result.data.length === 0) {
      setStatus(`อ่านไฟล์ CSV ไม่สำเร็จ: ${result.errors[0].message}`, true);
      return;
    }

    const bookings = normalizeRows(result.data || []);
    if (bookings.length === 0) {
      setStatus("ไม่พบข้อมูลการจองที่ถูกต้องในไฟล์ CSV", true);
      els.summaryCards.hidden = true;
      els.filterBar.hidden = true;
      els.roomLegend.hidden = true;
      els.emptyFilterState.hidden = true;
      els.scheduleGrid.hidden = true;
      els.scheduleMobileList.hidden = true;
      els.conflictSection.hidden = true;
      return;
    }

    setDataset(bookings);
  }

  async function loadDefaultCsv() {
    setStatus(`กำลังอ่านข้อมูลจากไฟล์ ${CSV_PATH} ...`);
    try {
      const response = await fetch(CSV_PATH, { cache: "no-store" });
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }
      const csvText = await response.text();
      parseCsvText(csvText);
    } catch (err) {
      setStatus(
        `ไม่สามารถโหลดไฟล์ ${CSV_PATH} อัตโนมัติได้ (${err.message}) — หากเปิดไฟล์ตรงจากเครื่อง กรุณารันผ่าน npx serve หรือคลิกปุ่ม "เลือกไฟล์ CSV" ด้านบนขวา`,
        true
      );
    }
  }

  function handleFileUpload(event) {
    const file = event.target.files && event.target.files[0];
    if (!file) return;

    setStatus(`กำลังอ่านไฟล์ ${file.name} ...`);
    const reader = new FileReader();
    reader.onload = () => {
      parseCsvText(String(reader.result || ""));
    };
    reader.onerror = () => {
      setStatus(`เกิดข้อผิดพลาดขณะอ่านไฟล์ ${file.name}`, true);
    };
    reader.readAsText(file, "UTF-8");
    event.target.value = "";
  }

  els.filterRoom.addEventListener("change", (event) => {
    appState.filters.room = event.target.value;
    applyFiltersAndRender();
  });

  els.filterDepartment.addEventListener("change", (event) => {
    appState.filters.department = event.target.value;
    applyFiltersAndRender();
  });

  els.filterConflictsBtn.addEventListener("click", () => {
    appState.filters.onlyConflicts = !appState.filters.onlyConflicts;
    applyFiltersAndRender();
  });

  els.filterResetBtn.addEventListener("click", resetFilters);
  els.emptyResetBtn.addEventListener("click", resetFilters);
  els.modalCloseX.addEventListener("click", closeBookingModal);
  els.modalCloseBtn.addEventListener("click", closeBookingModal);
  els.modalBackdrop.addEventListener("click", (event) => {
    if (event.target === els.modalBackdrop) {
      closeBookingModal();
    }
  });
  document.addEventListener("keydown", (event) => {
    if (els.modalBackdrop.hidden) return;
    if (event.key === "Escape") {
      event.preventDefault();
      closeBookingModal();
      return;
    }
    if (event.key === "Tab") {
      const focusable = [els.modalCloseX, els.modalCloseBtn].filter(Boolean);
      if (focusable.length === 0) return;
      const first = focusable[0];
      const last = focusable[focusable.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    }
  });
  els.csvFileInput.addEventListener("change", handleFileUpload);
  document.addEventListener("DOMContentLoaded", loadDefaultCsv);
})();
