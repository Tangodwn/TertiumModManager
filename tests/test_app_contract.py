from pathlib import Path


def test_play_modded_auto_recovery_contract():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")

    assert "self.auto_recovery_armed = False" in source
    assert "self.auto_recovery_attempted = False" in source
    assert "Automatic Crash Recovery" in source
    assert "enter_troubleshooting_safe_mode(" in source
    assert "self.root.after(750, lambda: self.repair_and_launch(skip_crash_guard=True))" in source
    assert "maintain_load_order=True" in source


def test_update_all_uses_guided_free_account_fallback():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")

    worker = source[source.index("    def _update_all_worker"):source.index("    def save_profile")]
    assert 'webbrowser.open(' not in worker
    assert 'self.queue.put(("guided_updates", remaining))' in worker
    assert "guided free-account queue" in worker
    assert "will not open Nexus" not in worker


def test_play_modded_never_advances_guided_nexus_queue():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")

    repair = source[source.index("    def repair_and_launch"):source.index("    def _repair_worker")]
    assert "self.guided_update_active = False" in repair
    assert "self.guided_update_queue.clear()" not in repair
    assert "self._save_guided_update_state()" in repair
    assert "if self.worker_active:" in repair
    assert "self.guided_waiting_mod_id = None" in repair
    assert "self.guided_installing_mod_id = None" in repair

    drain = source[source.index('                elif kind == "done":'):source.index('                elif kind == "error":')]
    assert "completed_guided_update" in drain
    assert "if completed_guided_update and self.guided_update_active" in drain


def test_user_can_override_or_remove_crash_quarantine():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")

    toggle = source[source.index("    def toggle_selected"):source.index("    def rollback_selected_update")]
    assert "self.compatibility.clear_quarantine(logical_name)" in toggle
    assert "write_mod_load_order(self.game_dir, enabled)" in toggle

    remove_start = source.index("    def remove_selected")
    remove_end = source.find("\n    def ", remove_start + 8)
    remove = source[remove_start: remove_end if remove_end != -1 else len(source)]
    assert "self.compatibility.clear_quarantine(logical_name)" in remove
    assert "write_mod_load_order(self.game_dir, enabled)" in remove
    assert "self._refresh_crash_guard()" in remove


def test_reenabled_quarantine_rearms_crash_detection():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")
    assert "def _undismiss_crash_signatures_for_mod" in source
    assert "def _learned_crash_candidate" in source
    refresh = source[source.index("    def _refresh_crash_guard"):source.index("    def _remember_handled_crash")]
    assert "learned-crash-signature" in refresh
    toggle = source[source.index("    def toggle_selected"):source.index("    def rollback_selected_update")]
    assert "_undismiss_crash_signatures_for_mod(logical_name)" in toggle


def test_crash_guard_exposes_delete_suspect_action():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")
    assert 'text="Delete Suspect"' in source
    assert "def delete_crash_suspect" in source
    method = source[source.index("    def delete_crash_suspect"):source.index("    def launch_crash_anyway")]
    assert "quarantine_mod_folder" in method
    assert "self.store.remove_mod" in method
    assert "self.compatibility.clear_quarantine" in method
    assert "write_mod_load_order(self.game_dir, enabled)" in method


def test_mod_install_always_updates_load_order():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")
    method = source[source.index("    def _install_record_archive"):source.index("    def _reapply_aml_if_cached")]
    assert "self.store.get(AML_MOD_ID) is None" not in method
    assert 'if record.mod_id not in {DMF_MOD_ID, AML_MOD_ID}:' in method
    assert 'write_mod_load_order(self.game_dir, enabled)' in method
    assert 'Updated mod_load_order.txt' in method


def test_reenabled_mod_ignores_stale_crash_until_fresh_failure():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")
    assert "def _arm_crash_retest" in source
    assert "def _crash_retest_cutoff" in source
    refresh = source[source.index("    def _refresh_crash_guard"):source.index("    def _remember_handled_crash")]
    assert "was explicitly re-enabled for testing" in refresh
    assert "float(finding.get(\"mtime\") or 0.0) <= retest_after" in refresh
    toggle = source[source.index("    def toggle_selected"):source.index("    def rollback_selected_update")]
    assert "self._arm_crash_retest(logical_name)" in toggle
    quarantine = source[source.index("    def _quarantine_candidate"):source.index("    def disable_crash_suspect_and_retry")]
    assert "self._clear_crash_retest(logical_name)" in quarantine


def test_hybrid_visual_polish_has_borders_and_brand_graphic():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")
    assert 'style.configure("Border.TFrame"' in source
    assert 'style.configure("AccentBorder.TFrame"' in source
    assert 'style.configure("AccentCard.TLabelframe"' in source
    assert 'style.configure("DangerCard.TLabelframe"' in source
    assert "brand_mark = tk.Canvas(" in source
    assert "brand_mark.create_polygon(" in source
    assert 'text="T"' in source
    assert 'style="DangerCard.TLabelframe"' in source
    assert 'style="AccentCard.TLabelframe"' in source
    assert 'tree_shell = ttk.Frame(mods_tab, style="Border.TFrame"' in source


def test_main_tabs_have_restrained_themed_banners():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")
    assert "def _build_tab_banner" in source
    assert '"DEPLOYMENT"' in source
    assert '"MOD CONTROL"' in source
    assert '"RECOVERY & CRASH GUARD"' in source
    assert '"TOOLS & DIAGNOSTICS"' in source
    assert '"MACHINE SETTINGS"' in source
    assert '"mods",' in source
    assert '"recovery",' in source
    assert '"tools",' in source
    assert '"settings",' in source
    assert 'bundled_resource("assets", "tab_art_sprite.png")' in source
    assert "frame_index" in source
    assert '"mods": 1' in source
    assert '"recovery": 2' in source
    assert '"tools": 3' in source
    assert '"settings": 4' in source


def test_tab_art_asset_is_packaged():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")
    spec = (root / "TertiumModManager.spec").read_text(encoding="utf-8")
    assert "tab_art_sprite.png" in source
    assert "tab_art_sprite.png" in spec
    assert (root / "assets" / "tab_art_sprite.png").exists()


def test_settings_and_tools_are_separate_tabs():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")
    assert 'settings_tab = ttk.Frame(notebook, padding=10)' in source
    assert 'notebook.add(tools_tab, text="  Tools & Diagnostics  ")' in source
    assert 'notebook.add(settings_tab, text="  Settings  ")' in source
    assert 'self.settings_tab = settings_tab' in source
    assert 'interface_box = ttk.LabelFrame(settings_tab' in source
    assert 'settings_top = ttk.Frame(settings_tab)' in source
    assert 'diag = ttk.LabelFrame(tools_tab' in source
    assert 'self.notebook.hide(self.tools_tab)' in source


def test_shortcut_icon_refreshes_after_self_update():
    root = Path(__file__).resolve().parents[1]
    updater = (root / "self_update.py").read_text(encoding="utf-8")
    installer = (root / "installer" / "TertiumModManager.iss").read_text(encoding="utf-8")
    spec = (root / "TertiumModManager.spec").read_text(encoding="utf-8")
    assert "tertium_desktop_v3.ico" in updater
    assert "WScript.Shell" in updater
    assert "Shortcut icon refreshed" in updater
    assert "tertium_desktop_v3.ico" in installer
    assert "tertium_t.ico" in spec
    assert (root / "assets" / "tertium_t.ico").exists()


def test_windows_t_badge_icon_is_multires_asset():
    root = Path(__file__).resolve().parents[1]
    exe_icon = root / "assets" / "tertium.ico"
    shortcut_icon = root / "assets" / "tertium_t.ico"
    assert exe_icon.exists()
    assert shortcut_icon.exists()
    assert exe_icon.stat().st_size > 30000
    assert shortcut_icon.stat().st_size > 30000
    assert exe_icon.read_bytes() == shortcut_icon.read_bytes()


def test_startup_repairs_cached_windows_shortcut_icon():
    root = Path(__file__).resolve().parents[1]
    app = (root / "app.py").read_text(encoding="utf-8")
    winutil = (root / "winutil.py").read_text(encoding="utf-8")
    updater = (root / "self_update.py").read_text(encoding="utf-8")
    installer = (root / "installer" / "TertiumModManager.iss").read_text(encoding="utf-8")
    spec = (root / "TertiumModManager.spec").read_text(encoding="utf-8")
    assert "refresh_tertium_shortcuts" in app
    assert "tertium_desktop_v3.ico" in winutil
    assert "SHChangeNotify" in winutil
    assert "tertium_desktop_v3.ico" in updater
    assert "tertium_desktop_v3.ico" in installer
    assert 'tertium_desktop_v3.ico"), ".")' in spec
    assert (root / "assets" / "tertium_desktop_v3.ico").exists()


def test_recovery_paths_always_rewrite_load_order():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")

    profile = source[source.index("    def apply_selected_profile"):source.index("    def delete_selected_profile")]
    safe = source[source.index("    def enter_safe_mode"):source.index("    def export_setup")]
    restored = source[source.index("    def restore_removed_mod"):source.index("    def open_data_folder")]
    rollback = source[source.index("    def rollback_selected_update"):source.index("    def remove_selected")]

    assert "maintain_load_order=True" in profile
    assert "maintain_load_order=True" in safe
    assert "self.store.get(AML_MOD_ID) is None" not in restored
    assert "write_mod_load_order(self.game_dir, enabled)" in restored
    assert "self.store.get(AML_MOD_ID) is None" not in rollback
    assert "write_mod_load_order(self.game_dir, enabled)" in rollback


def test_live_launch_state_and_updater_status_tools():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")
    assert 'self.launch_state_text = StringVar(value="Launch state: checking…")' in source
    assert 'darktide_launcher_process(self.game_dir)' in source
    assert 'Launch state: Darktide is running' in source
    assert 'Launch state: Darktide launcher is open' in source
    assert 'Launch state: ready' in source
    assert 'def _refresh_last_update_status' in source
    assert 'def open_update_log' in source
    assert 'def clean_update_cache' in source
    assert 'text="Open Update Log"' in source
    assert 'text="Clean Update Cache"' in source


def test_crash_guard_uses_recent_mod_changes_as_fallback_evidence():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")
    assert "def _recent_change_crash_candidates" in source
    assert '"source": "recent-install-or-update"' in source
    assert "2 * 60 * 60" in source
    assert "Tertium will not auto-blame it without stronger evidence." in source
    details = source[source.index("    def show_crash_guard_details"):source.index("    def dismiss_crash_notice")]
    assert "evidence:" in details


def test_guided_update_queue_persists_and_resumes():
    root = Path(__file__).resolve().parents[1]
    source = (root / "app.py").read_text(encoding="utf-8")
    assert "def _save_guided_update_state" in source
    assert "def _restore_guided_update_state" in source
    assert "def _clear_guided_update_state" in source
    assert "def _guided_update_progress_text" in source
    assert 'self.config["guided_update_queue"]' in source
    assert '"Resume Update All"' in source
    assert "paused from the previous session" in source
    assert 'self.guided_update_status = StringVar(value="Update queue: idle")' in source
    assert "self._save_guided_update_state()" in source
    assert "resume from this mod" in source


def test_guided_queue_waits_for_worker_and_pauses_on_browser_failure():
    source = (Path(__file__).resolve().parents[1] / "app.py").read_text(encoding="utf-8")
    begin = source[source.index("    def _begin_guided_updates"):source.index("    def _open_next_guided_update")]
    advance = source[source.index("    def _open_next_guided_update"):source.index("    def _update_all_worker")]
    assert "self.root.after(250, self._open_next_guided_update)" in begin
    assert "if not opened:" in advance
    assert "self._save_guided_update_state()" in advance
    assert "if is_darktide_running():" in advance
