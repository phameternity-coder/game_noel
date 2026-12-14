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

function _jsonResponse(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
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
  return _jsonResponse({ ok: true, status: "Giveaway endpoint ready" });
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

    var name = String(data.name || "").trim();
    var studentClass = String(data.student_class || "").trim();
    var school = String(data.school || "").trim();
    var ending = String(data.ending || "HIDDEN ENDING").trim();
    var gameTime = String(data.game_time || "").trim();
    var runCode = String(data.run_code || "").trim();

    if (!name || !studentClass || !school || !runCode) {
      return _jsonResponse({ ok: false, error: "Thieu thong tin bat buoc" });
    }

    var sheet = _getOrCreateSheet();
    var lastRow = sheet.getLastRow();
    if (lastRow > 1) {
      var existingCodes = sheet.getRange(2, 7, lastRow - 1, 1).getValues();
      for (var i = 0; i < existingCodes.length; i++) {
        if (String(existingCodes[i][0]).trim() === runCode) {
          return _jsonResponse({ ok: true, duplicate: true });
        }
      }
    }

    sheet.appendRow([
      new Date(),
      name,
      studentClass,
      school,
      ending,
      gameTime,
      runCode
    ]);

    return _jsonResponse({ ok: true });
  } catch (err) {
    return _jsonResponse({ ok: false, error: String(err) });
  } finally {
    lock.releaseLock();
  }
}
