"""مولّد تلقائياً — مكتبة portablemc لـ APL.

مكتبة portablemc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية portablemc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PORTABLEMC_FUNCS = {
    "بورتابليمك_أساس_اسيتس_نوت_فاوند_خطأ": "portablemc.base.AssetsNotFoundError",
    "بورتابليمك_أساس_جام": "portablemc.base.Game",
    "بورتابليمك_أساس_جام_ارجس": "portablemc.base.Game.args",
    "بورتابليمك_أساس_جام_كوماند": "portablemc.base.Game.command",
    "بورتابليمك_أساس_جفم_بوليسي": "portablemc.base.JvmPolicy",
    "بورتابليمك_أساس_جفم_نوت_فاوند_خطأ": "portablemc.base.JvmNotFoundError",
    "بورتابليمك_أساس_خطأ": "portablemc.base.Error",
    "بورتابليمك_أساس_دونلود_خطأ": "portablemc.base.DownloadError",
    "بورتابليمك_أساس_دونلود_ريساورسيس_كانسيليد_خطأ": "portablemc.base.DownloadResourcesCancelledError",
    "بورتابليمك_أساس_فيرسيون_تشانيل": "portablemc.base.VersionChannel",
    "بورتابليمك_أساس_فيرسيون_نوت_فاوند_خطأ": "portablemc.base.VersionNotFoundError",
    "بورتابليمك_أساس_كلينت_نوت_فاوند_خطأ": "portablemc.base.ClientNotFoundError",
    "بورتابليمك_أساس_لوديد_فيرسيون": "portablemc.base.LoadedVersion",
    "بورتابليمك_أساس_لوديد_ليبراري": "portablemc.base.LoadedLibrary",
    "بورتابليمك_أساس_ليبراري_دونلود": "portablemc.base.LibraryDownload",
    "بورتابليمك_أساس_ليبراري_نوت_فاوند_خطأ": "portablemc.base.LibraryNotFoundError",
    "بورتابليمك_أساس_مين_كلاس_نوت_فاوند_خطأ": "portablemc.base.MainClassNotFoundError",
    "بورتابليمك_أساس_هاندلير": "portablemc.base.Handler",
    "بورتابليمك_أساس_هاندلير_حمّل_اسيتس": "portablemc.base.Handler.load_assets",
    "بورتابليمك_أساس_هاندلير_حمّل_جفم": "portablemc.base.Handler.load_jvm",
    "بورتابليمك_أساس_هاندلير_حمّل_فيرسيون": "portablemc.base.Handler.load_version",
    "بورتابليمك_أساس_هاندلير_حمّل_كلينت": "portablemc.base.Handler.load_client",
    "بورتابليمك_أساس_هاندلير_حمّل_لوجير": "portablemc.base.Handler.load_logger",
    "بورتابليمك_أساس_هاندلير_حمّل_ليبراريس": "portablemc.base.Handler.load_libraries",
    "بورتابليمك_أساس_هاندلير_حمّل_هيرارتشي": "portablemc.base.Handler.load_hierarchy",
    "بورتابليمك_أساس_هاندلير_دونلود_بروجريس": "portablemc.base.Handler.download_progress",
    "بورتابليمك_أساس_هاندلير_دونلود_ريساورسيس": "portablemc.base.Handler.download_resources",
    "بورتابليمك_أساس_هاندلير_دونلوديد_ريساورسيس": "portablemc.base.Handler.downloaded_resources",
    "بورتابليمك_أساس_هاندلير_صفّي_فيتوريس": "portablemc.base.Handler.filter_features",
    "بورتابليمك_أساس_هاندلير_صفّي_ليبراريس": "portablemc.base.Handler.filter_libraries",
    "بورتابليمك_أساس_هاندلير_صفّي_ليبراريس_فيليس": "portablemc.base.Handler.filter_libraries_files",
    "بورتابليمك_أساس_هاندلير_فاوند_جفم_سيستيم_فيرسيون": "portablemc.base.Handler.found_jvm_system_version",
    "بورتابليمك_أساس_هاندلير_فيريفيد_اسيتس": "portablemc.base.Handler.verified_assets",
    "بورتابليمك_أساس_هاندلير_لوديد_اسيتس": "portablemc.base.Handler.loaded_assets",
    "بورتابليمك_أساس_هاندلير_لوديد_جفم": "portablemc.base.Handler.loaded_jvm",
    "بورتابليمك_أساس_هاندلير_لوديد_فيتوريس": "portablemc.base.Handler.loaded_features",
    "بورتابليمك_أساس_هاندلير_لوديد_فيرسيون": "portablemc.base.Handler.loaded_version",
    "بورتابليمك_أساس_هاندلير_لوديد_كلينت": "portablemc.base.Handler.loaded_client",
    "بورتابليمك_أساس_هاندلير_لوديد_لوجير": "portablemc.base.Handler.loaded_logger",
    "بورتابليمك_أساس_هاندلير_لوديد_ليبراريس": "portablemc.base.Handler.loaded_libraries",
    "بورتابليمك_أساس_هاندلير_لوديد_ليبراريس_فيليس": "portablemc.base.Handler.loaded_libraries_files",
    "بورتابليمك_أساس_هاندلير_لوديد_هيرارتشي": "portablemc.base.Handler.loaded_hierarchy",
    "بورتابليمك_أساس_هاندلير_نو_اسيتس": "portablemc.base.Handler.no_assets",
    "بورتابليمك_أساس_هاندلير_نو_لوجير": "portablemc.base.Handler.no_logger",
    "بورتابليمك_أساس_هاندلير_نيد_فيرسيون": "portablemc.base.Handler.need_version",
    "بورتابليمك_أساس_هاندلير_وارن_جفم_ميسينج_ديستريبوتيون": "portablemc.base.Handler.warn_jvm_missing_distribution",
    "بورتابليمك_أساس_هاندلير_وارن_جفم_ونسوبورتيد_بلاتفورم": "portablemc.base.Handler.warn_jvm_unsupported_platform",
    "بورتابليمك_أساس_هاندلير_وارن_جفم_ونسوبورتيد_ديناميك_كرت": "portablemc.base.Handler.warn_jvm_unsupported_dynamic_crt",
    "بورتابليمك_أساس_هاندلير_يكستراكتيد_بيناريس": "portablemc.base.Handler.extracted_binaries",
    "بورتابليمك_أساس_هيرارتشي_لوب_خطأ": "portablemc.base.HierarchyLoopError",
    "بورتابليمك_أساس_ينتيرنال_خطأ": "portablemc.base.InternalError",
    "بورتابليمك_أساس_ينستالير": "portablemc.base.Installer",
    "بورتابليمك_أساس_ينستالير_ضبط_مين_دير": "portablemc.base.Installer.set_main_dir",
    "بورتابليمك_أساس_ينستالير_ينستال": "portablemc.base.Installer.install",
    "بورتابليمك_فابريك_ابي": "portablemc.fabric.Api",
    "بورتابليمك_فابريك_ابي_جام_فيرسيون": "portablemc.fabric.ApiGameVersion",
    "بورتابليمك_فابريك_ابي_ريكويست_جام_فيرسيونس": "portablemc.fabric.Api.request_game_versions",
    "بورتابليمك_فابريك_ابي_ريكويست_لودير_فيرسيونس": "portablemc.fabric.Api.request_loader_versions",
    "بورتابليمك_فابريك_ابي_لودير_فيرسيون": "portablemc.fabric.ApiLoaderVersion",
    "بورتابليمك_فابريك_جام_فيرسيون": "portablemc.fabric.GameVersion",
    "بورتابليمك_فابريك_جام_فيرسيون_نوت_فاوند_خطأ": "portablemc.fabric.GameVersionNotFoundError",
    "بورتابليمك_فابريك_لاتيست_فيرسيون_نوت_فاوند_خطأ": "portablemc.fabric.LatestVersionNotFoundError",
    "بورتابليمك_فابريك_لودير": "portablemc.fabric.Loader",
    "بورتابليمك_فابريك_لودير_فيرسيون": "portablemc.fabric.LoaderVersion",
    "بورتابليمك_فابريك_لودير_فيرسيون_نوت_فاوند_خطأ": "portablemc.fabric.LoaderVersionNotFoundError",
    "بورتابليمك_فابريك_هاندلير": "portablemc.fabric.Handler",
    "بورتابليمك_فابريك_هاندلير_فيتش_لودير_فيرسيون": "portablemc.fabric.Handler.fetch_loader_version",
    "بورتابليمك_فابريك_هاندلير_فيتشيد_لودير_فيرسيون": "portablemc.fabric.Handler.fetched_loader_version",
    "بورتابليمك_فابريك_ينستالير": "portablemc.fabric.Installer",
    "بورتابليمك_فابريك_ينستالير_ينستال": "portablemc.fabric.Installer.install",
    "بورتابليمك_فورج_ريبو": "portablemc.forge.Repo",
    "بورتابليمك_فورج_ريبو_جد_حسب_اسم": "portablemc.forge.Repo.find_by_name",
    "بورتابليمك_فورج_ريبو_جد_لاتيست": "portablemc.forge.Repo.find_latest",
    "بورتابليمك_فورج_ريبو_ريكويست": "portablemc.forge.Repo.request",
    "بورتابليمك_فورج_ريبو_فيرسيون": "portablemc.forge.RepoVersion",
    "بورتابليمك_فورج_فيرسيون": "portablemc.forge.Version",
    "بورتابليمك_فورج_لاتيست_فيرسيون_نوت_فاوند_خطأ": "portablemc.forge.LatestVersionNotFoundError",
    "بورتابليمك_فورج_لودير": "portablemc.forge.Loader",
    "بورتابليمك_فورج_مافين_ميتاداتا_مالفورميد_خطأ": "portablemc.forge.MavenMetadataMalformedError",
    "بورتابليمك_فورج_هاندلير": "portablemc.forge.Handler",
    "بورتابليمك_فورج_هاندلير_شغّل_ينستالير_بروسيسور": "portablemc.forge.Handler.run_installer_processor",
    "بورتابليمك_فورج_هاندلير_فيتش_ينستالير": "portablemc.forge.Handler.fetch_installer",
    "بورتابليمك_فورج_هاندلير_فيتش_ينستالير_ليبراريس": "portablemc.forge.Handler.fetch_installer_libraries",
    "بورتابليمك_فورج_هاندلير_فيتشيد_ينستالير": "portablemc.forge.Handler.fetched_installer",
    "بورتابليمك_فورج_هاندلير_فيتشيد_ينستالير_ليبراريس": "portablemc.forge.Handler.fetched_installer_libraries",
    "بورتابليمك_فورج_هاندلير_ينستاليد": "portablemc.forge.Handler.installed",
    "بورتابليمك_فورج_هاندلير_ينستالينج": "portablemc.forge.Handler.installing",
    "بورتابليمك_فورج_هاندلير_ينستالينج_جام": "portablemc.forge.Handler.installing_game",
    "بورتابليمك_فورج_ينستال_ريسون": "portablemc.forge.InstallReason",
    "بورتابليمك_فورج_ينستالير": "portablemc.forge.Installer",
    "بورتابليمك_فورج_ينستالير_بروسيسور_ديبيندينسي_نوت_فاوند_خطأ": "portablemc.forge.InstallerProcessorDependencyNotFoundError",
    "بورتابليمك_فورج_ينستالير_بروسيسور_فيليد_خطأ": "portablemc.forge.InstallerProcessorFailedError",
    "بورتابليمك_فورج_ينستالير_بروسيسور_كوروبتيد_خطأ": "portablemc.forge.InstallerProcessorCorruptedError",
    "بورتابليمك_فورج_ينستالير_بروسيسور_مين_كلاس_نوت_فاوند_خطأ": "portablemc.forge.InstallerProcessorMainClassNotFoundError",
    "بورتابليمك_فورج_ينستالير_بروسيسور_نوت_فاوند_خطأ": "portablemc.forge.InstallerProcessorNotFoundError",
    "بورتابليمك_فورج_ينستالير_بروفيل_نوت_فاوند_خطأ": "portablemc.forge.InstallerProfileNotFoundError",
    "بورتابليمك_فورج_ينستالير_بروفيل_ينكوهيرينت_خطأ": "portablemc.forge.InstallerProfileIncoherentError",
    "بورتابليمك_فورج_ينستالير_فيرسيون_ميتاداتا_نوت_فاوند_خطأ": "portablemc.forge.InstallerVersionMetadataNotFoundError",
    "بورتابليمك_فورج_ينستالير_ملف_نوت_فاوند_خطأ": "portablemc.forge.InstallerFileNotFoundError",
    "بورتابليمك_فورج_ينستالير_نوت_فاوند_خطأ": "portablemc.forge.InstallerNotFoundError",
    "بورتابليمك_فورج_ينستالير_ينستال": "portablemc.forge.Installer.install",
    "بورتابليمك_مسا_اكاونت": "portablemc.msa.Account",
    "بورتابليمك_مسا_اكاونت_ريكويست_بروفيل": "portablemc.msa.Account.request_profile",
    "بورتابليمك_مسا_اكاونت_ريكويست_ريفريش": "portablemc.msa.Account.request_refresh",
    "بورتابليمك_مسا_اوث": "portablemc.msa.Auth",
    "بورتابليمك_مسا_اوث_اوتداتيد_توكين_خطأ": "portablemc.msa.AuthOutdatedTokenError",
    "بورتابليمك_مسا_اوث_تيميد_اوت_خطأ": "portablemc.msa.AuthTimedOutError",
    "بورتابليمك_مسا_اوث_خطأ": "portablemc.msa.AuthError",
    "بورتابليمك_مسا_اوث_دويس_نوت_ون_جام_خطأ": "portablemc.msa.AuthDoesNotOwnGameError",
    "بورتابليمك_مسا_اوث_ديكلينيد_خطأ": "portablemc.msa.AuthDeclinedError",
    "بورتابليمك_مسا_اوث_ريكويست_ديفيك_كود": "portablemc.msa.Auth.request_device_code",
    "بورتابليمك_مسا_اوث_ينفاليد_ستاتوس_خطأ": "portablemc.msa.AuthInvalidStatusError",
    "بورتابليمك_مسا_داتاباس": "portablemc.msa.Database",
    "بورتابليمك_مسا_داتاباس_احذف_فروم_وسيرنام": "portablemc.msa.Database.remove_from_username",
    "بورتابليمك_مسا_داتاباس_احذف_فروم_ويد": "portablemc.msa.Database.remove_from_uuid",
    "بورتابليمك_مسا_داتاباس_اكتب_فيليد_خطأ": "portablemc.msa.DatabaseWriteFailedError",
    "بورتابليمك_مسا_داتاباس_حمّل_تكرار": "portablemc.msa.Database.load_iter",
    "بورتابليمك_مسا_داتاباس_حمّل_فروم_وسيرنام": "portablemc.msa.Database.load_from_username",
    "بورتابليمك_مسا_داتاباس_حمّل_فروم_ويد": "portablemc.msa.Database.load_from_uuid",
    "بورتابليمك_مسا_داتاباس_خطأ": "portablemc.msa.DatabaseError",
    "بورتابليمك_مسا_داتاباس_ستور": "portablemc.msa.Database.store",
    "بورتابليمك_مسا_داتاباس_كوروبتيد_خطأ": "portablemc.msa.DatabaseCorruptedError",
    "بورتابليمك_مسا_ديفيك_كود_فلو": "portablemc.msa.DeviceCodeFlow",
    "بورتابليمك_مسا_ديفيك_كود_فلو_انتظار": "portablemc.msa.DeviceCodeFlow.wait",
    "بورتابليمك_موجانج_فيتش_استثناء": "portablemc.mojang.FetchExclude",
    "بورتابليمك_موجانج_فيرسيون": "portablemc.mojang.Version",
    "بورتابليمك_موجانج_كويك_بلي": "portablemc.mojang.QuickPlay",
    "بورتابليمك_موجانج_لوجل_فيكس_نوت_فاوند_خطأ": "portablemc.mojang.LwjglFixNotFoundError",
    "بورتابليمك_موجانج_مانيفيست": "portablemc.mojang.Manifest",
    "بورتابليمك_موجانج_مانيفيست_جد_حسب_اسم": "portablemc.mojang.Manifest.find_by_name",
    "بورتابليمك_موجانج_مانيفيست_ريكويست": "portablemc.mojang.Manifest.request",
    "بورتابليمك_موجانج_مانيفيست_فيرسيون": "portablemc.mojang.ManifestVersion",
    "بورتابليمك_موجانج_هاندلير": "portablemc.mojang.Handler",
    "بورتابليمك_موجانج_هاندلير_ثابت_بروكين_اوثليب": "portablemc.mojang.Handler.fixed_broken_authlib",
    "بورتابليمك_موجانج_هاندلير_ثابت_ليجاسي_بروكسي": "portablemc.mojang.Handler.fixed_legacy_proxy",
    "بورتابليمك_موجانج_هاندلير_ثابت_ليجاسي_ريسولوتيون": "portablemc.mojang.Handler.fixed_legacy_resolution",
    "بورتابليمك_موجانج_هاندلير_ثابت_ليجاسي_كويك_بلي": "portablemc.mojang.Handler.fixed_legacy_quick_play",
    "بورتابليمك_موجانج_هاندلير_ثابت_ليجاسي_ميرج_رتّب": "portablemc.mojang.Handler.fixed_legacy_merge_sort",
    "بورتابليمك_موجانج_هاندلير_فيتش_فيرسيون": "portablemc.mojang.Handler.fetch_version",
    "بورتابليمك_موجانج_هاندلير_فيتشيد_فيرسيون": "portablemc.mojang.Handler.fetched_version",
    "بورتابليمك_موجانج_هاندلير_وارن_ونسوبورتيد_ريسولوتيون": "portablemc.mojang.Handler.warn_unsupported_resolution",
    "بورتابليمك_موجانج_هاندلير_وارن_ونسوبورتيد_كويك_بلي": "portablemc.mojang.Handler.warn_unsupported_quick_play",
    "بورتابليمك_موجانج_هاندلير_ينفاليداتيد_فيرسيون": "portablemc.mojang.Handler.invalidated_version",
    "بورتابليمك_موجانج_ينستالير": "portablemc.mojang.Installer",
    "بورتابليمك_موجانج_ينستالير_أضف_فيتش_استثناء": "portablemc.mojang.Installer.add_fetch_exclude",
    "بورتابليمك_موجانج_ينستالير_امسح_فيتش_استثناء": "portablemc.mojang.Installer.clear_fetch_exclude",
    "بورتابليمك_موجانج_ينستالير_ضبط_اوث_مسا": "portablemc.mojang.Installer.set_auth_msa",
    "بورتابليمك_موجانج_ينستالير_ضبط_اوث_وفلين": "portablemc.mojang.Installer.set_auth_offline",
    "بورتابليمك_موجانج_ينستالير_ضبط_اوث_وفلين_هوستنام": "portablemc.mojang.Installer.set_auth_offline_hostname",
    "بورتابليمك_موجانج_ينستالير_ضبط_اوث_وفلين_وسيرنام": "portablemc.mojang.Installer.set_auth_offline_username",
    "بورتابليمك_موجانج_ينستالير_ضبط_اوث_وفلين_وسيرنام_ليجاسي": "portablemc.mojang.Installer.set_auth_offline_username_legacy",
    "بورتابليمك_موجانج_ينستالير_ضبط_اوث_وفلين_ويد": "portablemc.mojang.Installer.set_auth_offline_uuid",
    "بورتابليمك_موجانج_ينستالير_ينستال": "portablemc.mojang.Installer.install",
}

PORTABLEMC_CONSTS = {
}

IMPORT_MODULES = ['portablemc', 'portablemc.base', 'portablemc.fabric', 'portablemc.forge', 'portablemc.mojang', 'portablemc.msa']
IMPORT_CHECK = r"(?<![\w.])(?:portablemc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PORTABLEMC_HELP = [
    "# portablemc - مكتبة portablemc للغة APL",
]

_PORTABLEMC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _portablemc_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PORTABLEMC_CONSTS:
        return PORTABLEMC_CONSTS[word]
    if word in PORTABLEMC_FUNCS:
        return PORTABLEMC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PORTABLEMC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PORTABLEMC_TOKEN.sub(_portablemc_replace, text)
