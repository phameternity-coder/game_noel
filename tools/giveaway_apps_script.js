/**
 * Google Apps Script Web App cho Giveaway Hidden Ending (game_noel).
 *
 * Huong dan cai dat (5 phut):
 * 1. Mo Google Sheet -> Tien ich mo rong (Extensions) -> Apps Script.
 * 2. Xoa code mac dinh va dan toan bo file nay vao.
 * 3. Nhan Trien khai (Deploy) -> Trien khai moi (New deployment).
 * 4. Chon loai: Ung dung web (Web app).
 *    - Thuc thi voi tu cach (Execute as): Toi (Me).
 *    - Nguoi co quyen truy cap (Who has access): Bat ky ai (Anyone).
 * 5. Sao chep URL Web App va dan vao GIVEAWAY_WEBHOOK_URL trong game/core/giveaway.rpy.
 */

var SHEET_NAME = "Giveaway_HiddenEnding";
var APP_TOKEN = "qh-noel-2026-hidden";
// Doi thanh true khi ket thuc su kien de ngung nhan don Giveaway ma khong can go deployment
var EVENT_CLOSED = false;

function _jsonResponse(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

function _sanitizeSheetCell(val) {
  var s = String(val || "").trim();
  if (/^[=+\-@\t\r]/.test(s) || /^\d{1,2}[\/\-]\d{1,4}$/.test(s)) {
    return "'" + s;
  }
  return s;
}

function _normalizeKeyPart(val) {
  return String(val || "")
    .replace(/^'+/, "")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[đĐ]/g, "d")
    .toLowerCase()
    .replace(/\s+/g, " ")
    .trim();
}

function _studentKey(name, studentClass, school) {
  return _normalizeKeyPart(name) + "|" + _normalizeKeyPart(studentClass) + "|" + _normalizeKeyPart(school);
}

function _getOrCreateSheet() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sheet = ss.getSheetByName(SHEET_NAME);
  if (!sheet) {
    sheet = ss.insertSheet(SHEET_NAME);
  }
  if (sheet.getLastRow() === 0) {
    sheet.appendRow([
      "Thoi gian gui",
      "Ho va ten",
      "Lop",
      "Truong",
      "Ending",
      "Gio trong game",
      "Ma xac nhan"
    ]);
    sheet.getRange(1, 1, 1, 7).setFontWeight("bold");
  }
  return sheet;
}

function doGet() {
  return _jsonResponse({
    ok: true,
    status: EVENT_CLOSED ? "Giveaway event closed" : "Giveaway endpoint ready",
    closed: EVENT_CLOSED
  });
}

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(10000);
    var raw = (e && e.postData && e.postData.contents) ? e.postData.contents : "{}";
    var data = JSON.parse(raw);

    if (data.token !== APP_TOKEN) {
      return _jsonResponse({ ok: false, error: "Unauthorized token" });
    }

    if (EVENT_CLOSED) {
      return _jsonResponse({ ok: false, closed: true, error: "Su kien Giveaway da ket thuc" });
    }

    var name = String(data.name || "").replace(/\s+/g, " ").trim();
    var studentClass = String(data.student_class || "").replace(/\s+/g, " ").trim();
    var school = String(data.school || "").replace(/\s+/g, " ").trim();
    var ending = String(data.ending || "HIDDEN ENDING").trim();
    var gameTime = String(data.game_time || "").trim();
    var runCode = String(data.run_code || "").trim();

    if (!name || !studentClass || !school || !runCode) {
      return _jsonResponse({ ok: false, error: "Thieu thong tin bat buoc" });
    }
    if (name.length < 4 || name.length > 80 || studentClass.length < 2 || studentClass.length > 24 || school.length < 3 || school.length > 100 || !/^QH-[A-F0-9]{4}-[A-F0-9]{4}$/.test(runCode)) {
      return _jsonResponse({ ok: false, error: "Thong tin khong hop le" });
    }

    var incomingKey = _studentKey(name, studentClass, school);
    var sheet = _getOrCreateSheet();
    var lastRow = sheet.getLastRow();
    if (lastRow > 1) {
      var existingRows = sheet.getRange(2, 2, lastRow - 1, 6).getDisplayValues();
      for (var i = 0; i < existingRows.length; i++) {
        var row = existingRows[i];
        if (String(row[5]).trim() === runCode) {
          return _jsonResponse({ ok: true, duplicate: true });
        }
        if (_studentKey(row[0], row[1], row[2]) === incomingKey) {
          return _jsonResponse({ ok: true, duplicate: true, duplicate_person: true });
        }
      }
    }

    sheet.appendRow([
      new Date(),
      _sanitizeSheetCell(name),
      _sanitizeSheetCell(studentClass),
      _sanitizeSheetCell(school),
      _sanitizeSheetCell(ending),
      _sanitizeSheetCell(gameTime),
      _sanitizeSheetCell(runCode)
    ]);

    return _jsonResponse({ ok: true });
  } catch (err) {
    return _jsonResponse({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}
