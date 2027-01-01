# 符號索引 — 函式／全域變數在哪个檔

> 用途：改功能前先查這張表定位檔案，再只讀那一段，避免整檔拖入上下文。
> 由 `node scripts/gen-index.mjs` 從原始碼自動產生；**改完 js 請重跑腳本同步**（`check-index.mjs` 會驗證）。

## 檔案分工

| 檔案 | 職責 |
|---|---|
| `js/00-globals.js` | 全域錯誤兜底 |
| `js/00c-icons.js` | 自繪 SVG 圖示：內嵌表 + `uiIcon` / `quadIcon` / `badgeIcon` / `challengeIcon` / `moodIcon`（由 `scripts/gen-ui-icons.mjs` 產生內嵌表） |
| `js/01-strings.js` | i18n 字典與 `t` / `setLang` / `applyI18n` |
| `js/02-data.js` | 儲存命名空間、`SCHEMA_VERSION`、遷移 |
| `js/03-model.js` | `db` 物件、日期工具、`QUADRANTS` / `SUB_INDEX` |
| `js/04-badges.js` | 等級、`ACTION_MAP`、徽章、XP / `buildStats` |
| `js/05-charts.js` | 今日頁狀態（`currentScores`）、雷達圖 |
| `js/06-today.js` | 象限提示、熱力圖、子維度評分存檔 |
| `js/06b-widgets.js` | V3.1 打卡年曆、生命平衡環、一鍵打卡、專注計時器 |
| `js/06c-autoscore.js` | 自動評分引擎（依近 30 天行動推估子維度分） |
| `js/07-checkin.js` | 打卡、心情、標籤、習慣、連續天數 |
| `js/08a-trends.js` | 趨勢圖、複盤、最佳行動、心情相關性、聯動 |
| `js/08b-monthly.js` | 策略庫、習慣 ROI、月度回顧、年度回顧、洞察、快照 |
| `js/08c-ritual.js` | V3-A 今日聚焦儀式（選子維度→寫原因→小行動；存 profile.focus） |
| `js/08d-weekly.js` | V3-B 本週洞察（規則模板週報＋文字／圖片分享） |
| `js/08e-moment.js` | V3-C 成就時刻（跨門檻彈層、最強／最弱象限高亮；存 profile.moments） |
| `js/09a-diary.js` | 日記列表、等級、徽章牆 |
| `js/09b-qr.js` | 自繪 QR 碼（分享圖用，零依賴） |
| `js/09b-share.js` | 分享圖配色與 canvas 繪製 |
| `js/09c-backup.js` | 匯出／匯入、IndexedDB 自動備份、v1 搬移 |
| `js/09d-issues.js` | 問題追蹤、實驗時間軸、提醒、願景 |
| `js/09e-profile.js` | 個人資料、Header 人生進度、生日三段下拉 |
| `js/09f-detail.js` | 子維度詳情、問題詳情／實驗紀錄 |
| `js/10-app.js` | 分頁、引導、PWA、a11y、boot |
| `js/11-challenge.js` | V3.2 打卡升級挑戰賽（自選／自訂／多人／邀請碼／節慶主題） |
| `js/12-event-editor.js` | 賽事編輯器（設定頁匯入賽事用） |
| `js/13-preview.js` | 賽事分享圖預覽（須排在 12 之前） |

## 常改的進入點（直接抄）

| 任務 | 檔案 |
|---|---|
| 改今日頁評分／熱力圖 | `06-today.js` |
| 改打卡表單／習慣 | `07-checkin.js` |
| 改趨勢圖／複盤 | `08a-trends.js` |
| 改月度回顧／分享月報 | `08b-monthly.js` |
| 改日記列表／徽章牆 | `09a-diary.js` |
| 改分享卡片版面 | `09b-share.js` |
| 改備份／匯入 | `09c-backup.js` |
| 改問題／實驗／提醒／願景 | `09d-issues.js` |
| 改個人資料／生日 | `09e-profile.js` |
| 改子維度／問題詳情彈窗 | `09f-detail.js` |
| 改分頁／引導／PWA／a11y | `10-app.js` |
| 改年曆／平衡環／一鍵打卡／計時器 | `06b-widgets.js` |
| 改自動評分 | `06c-autoscore.js` |
| 改今日聚焦儀式 | `08c-ritual.js` |
| 改本週洞察／週報分享 | `08d-weekly.js` |
| 改成就時刻／里程碑分享 | `08e-moment.js` |
| 改挑戰賽／邀請碼／同場 | `11-challenge.js` |
| 改賽事編輯器／分享圖預覽 | `12-event-editor.js` / `13-preview.js` |
| 改 QR 碼／分享預覽彈層 | `09b-qr.js` / `09b-share.js` |

## 符號 → 檔案

<!-- BEGIN AUTO-GEN -->
依檔案分組（`fn` = 函式，`var` = 頂層常數／變數）：

### `00c-icons.js`
- fn：`uiIcon` `quadIcon` `badgeIcon` `challengeTierSvg` `challengeIcon` `moodIcon`
- var：`UI_ICON_INNER` `QUAD_ICON` `CH_ICON` `MOOD_ICON` `MOOD_COLOR` `UI_ICON_FALLBACK` `BADGE_ICON` `UI_CH_COLOR` `UI_TIER_COLOR`

### `01-strings-en.js`
- var：`EN`

### `01-strings-zh.js`
- var：`ZH`

### `01-strings.js`
- fn：`t` `setLang` `applyI18n` `setToggleLabel`
- var：`LANG_KEY` `SUPPORTED_LANGS` `I18N` `LANG`

### `02-data.js`
- fn：`migrateSchema` `migrateStorage`
- var：`NS` `nsKey` `SCHEMA_VERSION` `SCHEMA_KEY` `MIGRATIONS` `subs` `experiments` `id` `ts`

### `03-model.js`
- fn：`dateStr` `sinceDate` `today` `rebuildDimIndex` `defaultSubs` `subsFromQuadrantScores` `subsFromQuadrantKeys` `quadrantScores` `normalizedSubs`
- var：`db` `v` `v` `last` `sameScores` `runStart` `v` `DEFAULT_QUADRANTS` `QUADRANTS` `SUB_INDEX` `QUAD_INDEX` `DIM_ORDER`

### `04-badges.js`
- fn：`badgeGroupOf` `badgeDef` `dayDiff` `ymdToUTC` `dateDiff` `longestStreakRun` `checkinHitsSub` `buildStats` `evaluateBadges` `issues_count` `badgeProgress` `levelFromCount` `computeProgress` `backfillBadges` `checkAndUnlockBadges`
- var：`TIERS` `TIER_ORDER` `TIER_RANK` `ACTION_MAP` `BADGE_DEFS` `BADGE_GROUPS` `BADGE_MAP` `LEVELS` `QUAD_LEVEL_STEPS` `v` `el`

### `05-charts.js`
- fn：`isDark` `chartTickColor` `chartGridColor` `chartAngleColor` `chartLegendColor` `dimColor` `GOAL_COLOR` `createRadarChart` `updateRadarData` `refreshRadarChart` `renderScoreCards` `syncScoreCards` `renderRadar` `renderRadarHint`
- var：`currentScores` `currentSubs` `selectedMood` `coloredAxesPlugin`

### `06-today.js`
- fn：`renderInsight` `balanceIndex` `heatColor` `renderHeatmap` `onHeatClick` `bindLongPress` `jumpToSub` `renderQuadrants` `subActionDates` `recentActionCount` `setPillarGoal` `renderPillarGoals` `renderGoalSummary` `toggleQuad` `setSub` `setGoal` `markStale` `clearStale` `saveScores`
- var：`heatLongPressed` `PILLAR_GOAL_PRESETS` `dirty`

### `06b-widgets.js`
- fn：`calendarWeeks` `checkinRichnessByDate` `renderCalendar` `calYearPrev` `calYearNext` `showDaySummary` `renderBalanceRings` `quickSaveCheckin` `updateTimerDisplay` `renderFocusTimer` `syncTimerButtons` `startTimer` `pauseTimer` `resetTimer` `tickTimer` `finishTimer` `pickTimerSub`
- var：`calYear` `focusTimer` `timerTid` `FOCUS_MINUTES`

### `06c-autoscore.js`
- fn：`autoActionDatesBySub` `avgMoodIn` `autoScoreFor` `computeAutoScores` `applyAutoScores` `renderAutoScoreNote`
- var：`AUTO_SCORE_DAYS` `AUTO_WEIGHT_ACTIVITY` `AUTO_WEIGHT_BASE` `AUTO_MAX_STEP`

### `07-checkin.js`
- fn：`isMeaningfulCheckin` `validCheckinDates` `renderTagGroups` `renderHabits` `toggleHabitSubEditor` `setHabitSub` `renderHabitList` `renderStrategyList` `addStrategy` `addCustomStrategy` `deleteCustomStrategy` `toggleHabitActive` `deleteHabit` `toggleHabit` `checkAllHabits` `checkYesterdayMissed` `clearHabitChecks` `pickMood` `toggleSubTag` `loadCheckinToForm` `renderCheckinEditState` `resetCheckinForm` `cancelEditCheckin` `prefillTodayCheckin` `continueYesterday` `saveCheckin` `streakInfo` `updateStreak` `renderCheckinDoneState`
- var：`selectedSubTags` `checkedHabits` `habitSubEditor` `q` `sub` `on` `open` `label` `editor` `editingCheckin`

### `08a-trends.js`
- fn：`setTrendView` `renderTrend` `renderReview` `renderBestAction` `corrWrap` `corrHint` `renderMoodCorrelation` `quadsOfCheckin` `synergiesOf` `synergyStats`
- var：`trendView` `keys` `am` `keys` `dated` `lastDate` `dd` `times` `subKey` `sub` `acted` `actW` `restW` `SYNERGIES`

### `08b-monthly.js`
- fn：`renderHabitROI` `renderSynergyPreview` `renderSynergyReport` `monthlyStats` `monthlyStatsFor` `renderMonthly` `shareMonthly` `yearlyStats` `shareYearly` `renderInsights` `renderSnapshots` `drawSnapshot`
- var：`STRATEGY_LIBRARY` `a` `deltaTxt` `deltaColor` `s` `a` `dl` `rec` `gapCls`

### `08c-ritual.js`
- fn：`focusStore` `focusToday` `saveFocusStore` `startFocus` `pickFocusSub` `setFocusWhy` `setFocusAction` `finishFocus` `clearFocus` `focusPendingCount` `focusStreak` `renderFocus`
- var：`FOCUS_DAYS_KEEP`

### `08d-weekly.js`
- fn：`weekRange` `inRange` `assessmentsIn` `avgQuadScores` `quadAvgSafe` `weeklyStats` `quadNameOr` `weeklyInsightLines` `renderWeekly` `weeklyPlainText` `copyWeeklyText` `fallbackCopy` `shareWeeklyImage` `weeklyShareText`

### `08e-moment.js`
- fn：`momentStore` `saveMomentStore` `checkSkillMoments` `checkSkillMomentsAndToast` `weeklyExtremes` `renderQuadHighlight` `showMomentToast` `flushMomentToast` `nextMomentToast` `shareMomentImage`
- var：`MOMENT_THRESHOLDS` `momentQueue` `momentOpenFlag`

### `09a-diary.js`
- fn：`renderDiary` `setDiaryFilter` `setDiaryQuery` `loadMoreDiary` `currentStreak` `tierChip` `renderBadges` `renderHeaderLevel` `showBadgeToast` `flushBadgeToast` `nextBadgeToast` `openBadgeWall`
- var：`subNames` `diaryFilter` `diaryLimit` `diaryQueryTimer` `on` `pr` `prTxt` `badgeToastQueue` `badgeToastOpen`

### `09b-share.js`
- fn：`sharePalette` `sharePaletteForTheme` `shareHexToRgb` `sharePaletteFor` `shareThemeStyle` `shareThemeKickerKey` `shareThemeTitle` `drawShareDeco` `drawShareRibbon` `shareQrEnabled` `toggleShareQr` `renderShareQrSwitch` `drawShareQr` `shareThemeFrame` `shareThemeKickerPos` `shareCard` `shareIssueImage` `hexToRgba` `fitFont` `roundRect` `wrapText` `shareTagline` `showSharePreview` `copyShareText` `downloadShare` `shareNative`
- var：`SHARE_THEME_STYLE` `SHARE_SITE_URL` `a` `x` `shareLastText`

### `09c-backup.js`
- fn：`exportData` `openBackupDB` `idbTx` `scheduleAutoBackup` `writeAutoBackup` `pruneAutoBackups` `listAutoBackups` `renderBackupStatus` `storageUsageBytes` `fmtBytes` `renderStorageUsage` `openBackupList` `downloadAutoBackup` `restoreAutoBackup` `isValidSubKey` `validateBackup` `importData` `renderLegacyImport` `importLegacyData` `dismissLegacyImport`
- var：`AUTOBACKUP_DB` `AUTOBACKUP_STORE` `AUTOBACKUP_MAX` `idb` `autoBackupTimer` `autoBackupPending` `lastAutoBackupTs` `STORAGE_LIMIT_BYTES` `STORAGE_WARN_RATIO` `STORAGE_FULL_RATIO` `d` `p` `when` `dt` `stat` `LEGACY_DISMISS_KEY`

### `09d-issues.js`
- fn：`renderIssueQuads` `pickIssueQuad` `renderIssues` `renderTimeline` `renderReminder` `toggleReminder` `setRemindTime` `scheduleReminder` `checkReminder` `initVision`
- var：`selectedIssueQuad` `remindTimer`

### `09e-profile.js`
- fn：`lifeExpectancy` `getProfile` `ageInfo` `renderHeader` `saveProfileField` `renderProfileNote` `initProfile` `monthNames` `daysInMonth` `fillSelect` `refreshBirthDays` `refreshBirthMonths` `fillBirthSelects` `onBirthChange`
- var：`DEFAULT_LIFE_EXPECTANCY` `BIRTH_YEAR_MIN`

### `09f-detail.js`
- fn：`subScoreHistory` `openSubDetail` `closeSubDetail` `openIssueModal` `closeIssueModal` `renderIssueModal` `saveExperiment` `deleteExperiment` `setVerdict` `makeHabit` `finishMakeHabit` `openHabitSubPicker` `closeHabitSubPicker` `pickHabitSub` `skipHabitSub` `cycleIssueQuad` `addIssue` `toggleIssue` `deleteIssue` `escapeHtml`
- var：`activeIssueId` `pendingHabit`

### `09g-dims.js`
- fn：`getDimsSetting` `saveDimsSetting` `applyDimsSetting` `dimsKey` `toggleDimSub` `renameDimSub` `addDimSub` `addDimQuad` `removeDimCustom` `resetDimsSetting` `dimNameOf` `dimsEncode` `dimsDecode` `copyDimsCode` `dimsForcedBannerHtml` `importDimsCode` `renderDimsSettings`

### `10-app.js`
- fn：`toggleSec` `tabFromLocation` `activateCardTab` `switchTab` `initTabs` `guideDismissed` `renderGuide` `dismissGuide` `focusVision` `gotoSec` `log` `setupPWA` `showUpdateToast` `installApp` `feedbackEnvText` `renderFeedback` `copyFeedbackEnv` `reportIssue` `reportEmail` `renderTabIcons` `chartReady` `showChartUnavailable` `hideChartUnavailable` `a11yDecorate` `initA11y` `syncA11yState` `reloadAppState`
- var：`TAB_KEY` `TAB_TARGETS` `TAB_TRANSIENT` `TAB_LABELS` `tabPushed` `lastRealTab` `PWA_ICON` `deferredInstall` `FEEDBACK_REPO` `FEEDBACK_EMAIL` `_a11yPending` `_saveScores`

### `11-challenge.js`
- fn：`challengeCustoms` `challengeDef` `challengeFirstHabit` `challengeMoodMinOf` `challengeSubValid` `challengeThemeOf` `challengePeriodOk` `challengeVisibleNow` `challengeTierFromScore` `challengeTier` `challengeTierIcon` `challengeTierLabel` `challengeDisplayName` `challengeName` `challengeDesc` `challengePeriodLabel` `challengeEnabled` `toggleChallengeOn` `renderChallengeSwitch` `setChallengeName` `renderChallengeImport` `challengeImportInput` `challengeImportPaste` `challengeImportParse` `challengeImportCommit` `challengeImportCancel` `challengeImportClear` `challengeAddDays` `dateStrOf` `challengeDaysBetween` `challengeStore` `saveChallengeStore` `challengeDatesInRange` `challengeXpInRange` `challengeProgress` `challengeLevelBaseline` `challengeActive` `challengeDoneInPeriod` `challengeStart` `challengeApplyForcedDims` `challengeBackupDims` `challengeRestoreDims` `challengePartySize` `challengePeerRows` `challengeInitial` `challengeCanInvite` `challengeCustomPack` `challengeCustomUnpack` `challengeCustomUnpackWithDims` `challengeInviteCode` `challengeParseInvite` `challengeMergeInvite` `challengeInviteFoldToggle` `challengeInviteMsg` `challengeInviteFromInput` `challengeInviteUrl` `challengeJoinFromUrl` `challengeCollectDef` `challengeCollectFromUrl` `challengeJoinInvite` `challengeAbort` `challengeSettle` `challengeSeasonStreak` `challengeSeason` `yoDaysSince1970` `challengeJoinSeason` `renderChallenge` `renderCustomChallengeForm` `challengeHistoryTier` `showChallengeHistoryDetail` `startChallenge` `joinSeasonChallenge` `abortChallenge` `shareChallengeInvite` `drawChallengeQr` `challengeShareImage` `shareChallengeProgress` `challengeOnDataChange` `showChallengeDoneMoment` `closeChallengeDoneMoment` `shareChallengeDoneImage` `checkChallengeLastDayNotify`
- var：`CHALLENGE_TIERS` `CHALLENGE_TIER_ICONS` `CHALLENGE_TIER_COLORS` `CHALLENGE_DEFS` `CHALLENGE_MAP` `CHALLENGE_SEASON_POOL` `CHALLENGE_SEASON_DAYS` `CHALLENGE_CUSTOM_TYPES` `CHALLENGE_SUB_TYPES` `CHALLENGE_MOOD_MIN_DEFAULT` `CHALLENGE_THEMES` `CHALLENGE_THEME_MAP` `settingsImport` `challengeInviteOpen` `challengeDonePending`

### `12-event-editor.js`
- fn：`eventLog` `challengeEditorDraft` `challengeCustomNewDraft` `challengeDraftToRaw` `challengeDraftError` `toggleCustomChallengeForm` `customDraftSet` `submitCustomChallenge` `saveEventEditorEdit` `removeCustomChallenge` `openEventEditor` `closeEventEditor` `editEventChallenge` `copyEventChallenge` `scrollEventEditorForm` `eventDraftTrial` `updateEventTrial` `eventDraftInput` `eventDimPreview` `eventDraftSelect` `eventPeriodSet` `b64Enc` `b64Dec` `challengeEventPack` `challengeEventUnpack` `challengeTextToEventDef` `eventImportInput` `eventImportPaste` `eventImportFocus` `eventImportPreview` `eventImportCommit` `eventImportantCancel` `eventShareChallenge` `eventShareCopyText` `eventShareCopy` `eventShareClose` `shareBaseUrl` `renderEventEditor` `eventNewDraft` `eventPlanDays` `eventImportCancel` `eventImportClear`
- var：`challengeEditor` `CHALLENGE_INVITE_PREFIX` `CHALLENGE_EVENT_PREFIX` `eventSharePreview`

### `13-preview.js`
- fn：`eventPreviewDef` `eventPreviewPick` `eventPreviewEdit` `eventPreviewTheme` `eventPreviewToggleDark` `eventPreviewAlign` `eventPreviewQrToggle` `eventPreviewText` `eventPreviewThemeKey` `eventPreviewAlignMode` `eventPreviewDefaultPos` `eventPreviewPosOf` `eventPreviewBindResize` `eventPreviewDraw` `eventPreviewOverlayPaint` `eventPreviewStickerImage` `challengeThemeStore` `saveChallengeThemeStore` `eventThemeSnapshot` `eventPreviewSaveTheme` `eventPreviewApplyTheme` `eventPreviewDeleteTheme` `eventPreviewMyThemePick` `eventPreviewLayoutOverlay` `eventPreviewBindDrag` `eventPreviewAddSticker` `eventPreviewAddImage` `eventPreviewStickerEdit` `eventPreviewStickerRemove` `eventPreviewResetAll` `eventPreviewPanelHtml` `eventPreviewReset` `eventPreviewDownload`
- var：`eventPreview` `EVENT_PREVIEW_BLOCKS` `EVENT_PREVIEW_W` `_eventPreviewResizeBound` `EVENT_PREVIEW_FONT` `EVENT_PREVIEW_SIZE` `_eventPreviewImgs` `EVENT_PREVIEW_IMG_MAX`
<!-- END AUTO-GEN -->
