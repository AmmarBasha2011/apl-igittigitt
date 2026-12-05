"""مولّد تلقائياً — مكتبة igittigitt لـ APL.

مكتبة igittigitt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية igittigitt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IGITTIGITT_FUNCS = {
    "يجيتيجيت_ابليكاتيون_بورتس_جلب_إعداد": "igittigitt.application.ports.GetConfig",
    "يجيتيجيت_ابليكاتيون_بورتس_جلب_افتراضي_إعداد_مسار": "igittigitt.application.ports.GetDefaultConfigPath",
    "يجيتيجيت_ابليكاتيون_بورتس_ديبلوي_كونفيجوراتيون": "igittigitt.application.ports.DeployConfiguration",
    "يجيتيجيت_ابليكاتيون_بورتس_ديسبلي_إعداد": "igittigitt.application.ports.DisplayConfig",
    "يجيتيجيت_ابليكاتيون_بورتس_ينيت_تسجيل": "igittigitt.application.ports.InitLogging",
    "يجيتيجيت_ادابتيرس_إعداد_بيرفورمانك_ابلي_بروسيس_ويد": "igittigitt.adapters.config.performance.apply_process_wide",
    "يجيتيجيت_ادابتيرس_إعداد_بيرفورمانك_بيرفورمانك_سيتينجس": "igittigitt.adapters.config.performance.PerformanceSettings",
    "يجيتيجيت_ادابتيرس_إعداد_بيرفورمانك_حمّل_بيرفورمانك_سيتينجس": "igittigitt.adapters.config.performance.load_performance_settings",
    "يجيتيجيت_ادابتيرس_إعداد_جسون_قيمة_اقرأ_جسون_قيمة": "igittigitt.adapters.config.json_value.read_json_value",
    "يجيتيجيت_ادابتيرس_إعداد_جسون_قيمة_اقرأ_ويث_ستدليب": "igittigitt.adapters.config.json_value.read_with_stdlib",
    "يجيتيجيت_ادابتيرس_إعداد_جسون_قيمة_جسون_قيمة_خطأ": "igittigitt.adapters.config.json_value.JsonValueError",
    "يجيتيجيت_ادابتيرس_إعداد_جسون_قيمة_سيليكت_ريدير": "igittigitt.adapters.config.json_value.select_reader",
    "يجيتيجيت_ادابتيرس_إعداد_ديبلوي_ديبلوي_كونفيجوراتيون": "igittigitt.adapters.config.deploy.deploy_configuration",
    "يجيتيجيت_ادابتيرس_إعداد_ديسبلي_ديسبلي_إعداد": "igittigitt.adapters.config.display.display_config",
    "يجيتيجيت_ادابتيرس_إعداد_لودير_إعداد_لودير_بروتوكول": "igittigitt.adapters.config.loader.ConfigLoaderProtocol",
    "يجيتيجيت_ادابتيرس_إعداد_لودير_إعداد_لودير_بروتوكول_ذاكرة_مؤقتة_امسح": "igittigitt.adapters.config.loader.ConfigLoaderProtocol.cache_clear",
    "يجيتيجيت_ادابتيرس_إعداد_لودير_بارس_بروفيل_اسم": "igittigitt.adapters.config.loader.parse_profile_name",
    "يجيتيجيت_ادابتيرس_إعداد_لودير_فاليدات_بروفيل": "igittigitt.adapters.config.loader.validate_profile",
    "يجيتيجيت_ادابتيرس_إعداد_وفيريديس_إعداد_وفيريد": "igittigitt.adapters.config.overrides.ConfigOverride",
    "يجيتيجيت_ادابتيرس_إعداد_وفيريديس_إعداد_وفيريديس": "igittigitt.adapters.config.overrides.ConfigOverrides",
    "يجيتيجيت_ادابتيرس_إعداد_وفيريديس_إعداد_وفيريديس_تري": "igittigitt.adapters.config.overrides.ConfigOverrides.tree",
    "يجيتيجيت_ادابتيرس_إعداد_وفيريديس_ابلي_وفيريديس": "igittigitt.adapters.config.overrides.apply_overrides",
    "يجيتيجيت_ادابتيرس_إعداد_وفيريديس_بارس_وفيريد": "igittigitt.adapters.config.overrides.parse_override",
    "يجيتيجيت_ادابتيرس_إعداد_وفيريديس_بارس_وفيريديس": "igittigitt.adapters.config.overrides.parse_overrides",
    "يجيتيجيت_ادابتيرس_إعداد_وفيريديس_كويرك_قيمة": "igittigitt.adapters.config.overrides.coerce_value",
    "يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_بارس_بروفيل_خيار": "igittigitt.adapters.cli.config_load.parse_profile_option",
    "يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_بارس_كوماند_سطر": "igittigitt.adapters.cli.config_load.parse_command_line",
    "يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_بدء_تسجيل": "igittigitt.adapters.cli.config_load.start_logging",
    "يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_حمّل_إعداد": "igittigitt.adapters.cli.config_load.load_config",
    "يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_روت_كوماند_سطر": "igittigitt.adapters.cli.config_load.RootCommandLine",
    "يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_ريبورت_حمّل_فيلور": "igittigitt.adapters.cli.config_load.report_load_failure",
    "يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_ريكوير_إعداد": "igittigitt.adapters.cli.config_load.require_config",
    "يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_يتشو_حمّل_تراسيباك": "igittigitt.adapters.cli.config_load.echo_load_traceback",
    "يجيتيجيت_ادابتيرس_كلي_تيبيد_كليك_ارجومينت": "igittigitt.adapters.cli.typed_click.argument",
    "يجيتيجيت_ادابتيرس_كلي_تيبيد_كليك_خيار": "igittigitt.adapters.cli.typed_click.option",
    "يجيتيجيت_ادابتيرس_كلي_تيبيد_كليك_فيرسيون_خيار": "igittigitt.adapters.cli.typed_click.version_option",
    "يجيتيجيت_ادابتيرس_كلي_كونتيكست_CLI_كونتيكست": "igittigitt.adapters.cli.context.CLIContext",
    "يجيتيجيت_ادابتيرس_كلي_كونتيكست_ابلي_تراسيباك_بريفيرينسيس": "igittigitt.adapters.cli.context.apply_traceback_preferences",
    "يجيتيجيت_ادابتيرس_كلي_كونتيكست_تراسيباك_حالة": "igittigitt.adapters.cli.context.TracebackState",
    "يجيتيجيت_ادابتيرس_كلي_كونتيكست_جلب_كلي_كونتيكست": "igittigitt.adapters.cli.context.get_cli_context",
    "يجيتيجيت_ادابتيرس_كلي_كونتيكست_ريستور_تراسيباك_حالة": "igittigitt.adapters.cli.context.restore_traceback_state",
    "يجيتيجيت_ادابتيرس_كلي_كونتيكست_ستور_كلي_كونتيكست": "igittigitt.adapters.cli.context.store_cli_context",
    "يجيتيجيت_ادابتيرس_كلي_كونتيكست_سنابشوت_تراسيباك_حالة": "igittigitt.adapters.cli.context.snapshot_traceback_state",
    "يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود": "igittigitt.adapters.cli.exit_codes.ExitCode",
    "يجيتيجيت_ادابتيرس_ميموري_إعداد_جلب_إعداد_ين_ميموري": "igittigitt.adapters.memory.config.get_config_in_memory",
    "يجيتيجيت_ادابتيرس_ميموري_إعداد_جلب_افتراضي_إعداد_مسار_ين_ميموري": "igittigitt.adapters.memory.config.get_default_config_path_in_memory",
    "يجيتيجيت_ادابتيرس_ميموري_إعداد_ديبلوي_كونفيجوراتيون_ين_ميموري": "igittigitt.adapters.memory.config.deploy_configuration_in_memory",
    "يجيتيجيت_ادابتيرس_ميموري_إعداد_ديسبلي_إعداد_ين_ميموري": "igittigitt.adapters.memory.config.display_config_in_memory",
    "يجيتيجيت_ادابتيرس_ميموري_تسجيل_ينيت_تسجيل_ين_ميموري": "igittigitt.adapters.memory.logging.init_logging_in_memory",
    "يجيتيجيت_دومين_ينومس_اوتبوت_فورمات": "igittigitt.domain.enums.OutputFormat",
    "يجيتيجيت_دومين_ينومس_ديبلوي_تارجيت": "igittigitt.domain.enums.DeployTarget",
    "يجيتيجيت_كومبوسيتيون_اب_سيرفيسيس": "igittigitt.composition.AppServices",
    "يجيتيجيت_كومبوسيتيون_بويلد_برودوكتيون": "igittigitt.composition.build_production",
    "يجيتيجيت_كومبوسيتيون_بويلد_تيستينج": "igittigitt.composition.build_testing",
    "يجيتيجيت_يجيتيجيت_إنشاء_رول_فارياتيونس": "igittigitt.igittigitt.create_rule_variations",
    "يجيتيجيت_يجيتيجيت_اطوِ_استيريسك_رونس": "igittigitt.igittigitt.collapse_asterisk_runs",
    "يجيتيجيت_يجيتيجيت_تريم_تريلينج_سباسيس": "igittigitt.igittigitt.trim_trailing_spaces",
    "يجيتيجيت_يجيتيجيت_تضمين_بارسير": "igittigitt.igittigitt.IncludeParser",
    "يجيتيجيت_يجيتيجيت_تضمين_بارسير_شوتيل_تضمين": "igittigitt.igittigitt.IncludeParser.shutil_include",
    "يجيتيجيت_يجيتيجيت_تضمين_بارسير_طابق": "igittigitt.igittigitt.IncludeParser.match",
    "يجيتيجيت_يجيتيجيت_جلب_روليس_فروم_جيت_باتيرن": "igittigitt.igittigitt.get_rules_from_git_pattern",
    "يجيتيجيت_يجيتيجيت_جلب_طابق_انتشوريد": "igittigitt.igittigitt.get_match_anchored",
    "يجيتيجيت_يجيتيجيت_جلب_طابق_فيليس": "igittigitt.igittigitt.get_match_files",
    "يجيتيجيت_يجيتيجيت_ضبط_باتيرن_ذاكرة_مؤقتة_حجم": "igittigitt.igittigitt.set_pattern_cache_size",
    "يجيتيجيت_يجيتيجيت_نهاية_ين_لون_باكسلاش": "igittigitt.igittigitt.ends_in_lone_backslash",
    "يجيتيجيت_يجيتيجيت_يجنور_بارسير": "igittigitt.igittigitt.IgnoreParser",
    "يجيتيجيت_يجيتيجيت_يجنور_بارسير_شوتيل_يجنور": "igittigitt.igittigitt.IgnoreParser.shutil_ignore",
    "يجيتيجيت_يجيتيجيت_يجنور_بارسير_طابق": "igittigitt.igittigitt.IgnoreParser.match",
    "يجيتيجيت_يجيتيجيت_يجنور_بارسير_طابق_ويث_رول": "igittigitt.igittigitt.IgnoreParser.match_with_rule",
    "يجيتيجيت_يجيتيجيت_يجنور_رول": "igittigitt.igittigitt.IgnoreRule",
    "يجيتيجيت_ينتري_مين": "igittigitt.entry.main",
}

IGITTIGITT_CONSTS = {
    "يجيتيجيت_ابليكاتيون_بورتس_TYPE_تشيكينج": "igittigitt.application.ports.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_إعداد_بيرفورمانك_TYPE_تشيكينج": "igittigitt.adapters.config.performance.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_إعداد_جسون_قيمة_TYPE_تشيكينج": "igittigitt.adapters.config.json_value.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_إعداد_ديبلوي_TYPE_تشيكينج": "igittigitt.adapters.config.deploy.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_إعداد_ديسبلي_TYPE_تشيكينج": "igittigitt.adapters.config.display.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_إعداد_لودير_افتراضي_MAX_بروفيل_طول": "igittigitt.adapters.config.loader.DEFAULT_MAX_PROFILE_LENGTH",
    "يجيتيجيت_ادابتيرس_إعداد_وفيريديس_TYPE_تشيكينج": "igittigitt.adapters.config.overrides.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_TYPE_تشيكينج": "igittigitt.adapters.cli.config_load.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_كلي_تراسيباك_سوماري_LIMIT": "igittigitt.adapters.cli.TRACEBACK_SUMMARY_LIMIT",
    "يجيتيجيت_ادابتيرس_كلي_تراسيباك_فيربوس_LIMIT": "igittigitt.adapters.cli.TRACEBACK_VERBOSE_LIMIT",
    "يجيتيجيت_ادابتيرس_كلي_روت_TYPE_تشيكينج": "igittigitt.adapters.cli.root.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_كلي_كوماندس_إعداد_TYPE_تشيكينج": "igittigitt.adapters.cli.commands.config.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_كلي_كوماندس_تشيك_TYPE_تشيكينج": "igittigitt.adapters.cli.commands.check.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_كلي_كوماندس_صفّي_TYPE_تشيكينج": "igittigitt.adapters.cli.commands.filter.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_كلي_كونتيكست_TYPE_تشيكينج": "igittigitt.adapters.cli.context.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_كلي_كونستانتس_تراسيباك_سوماري_LIMIT": "igittigitt.adapters.cli.constants.TRACEBACK_SUMMARY_LIMIT",
    "يجيتيجيت_ادابتيرس_كلي_كونستانتس_تراسيباك_فيربوس_LIMIT": "igittigitt.adapters.cli.constants.TRACEBACK_VERBOSE_LIMIT",
    "يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_FILE_NOT_FOUND": "igittigitt.adapters.cli.exit_codes.ExitCode.FILE_NOT_FOUND",
    "يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_إعداد_ERROR": "igittigitt.adapters.cli.exit_codes.ExitCode.CONFIG_ERROR",
    "يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_بروكين_PIPE": "igittigitt.adapters.cli.exit_codes.ExitCode.BROKEN_PIPE",
    "يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_بيرميسيون_دينيد": "igittigitt.adapters.cli.exit_codes.ExitCode.PERMISSION_DENIED",
    "يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_جينيرال_ERROR": "igittigitt.adapters.cli.exit_codes.ExitCode.GENERAL_ERROR",
    "يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_سوكسيس": "igittigitt.adapters.cli.exit_codes.ExitCode.SUCCESS",
    "يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_سيجنال_INT": "igittigitt.adapters.cli.exit_codes.ExitCode.SIGNAL_INT",
    "يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_سيجنال_TERM": "igittigitt.adapters.cli.exit_codes.ExitCode.SIGNAL_TERM",
    "يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_مهلة": "igittigitt.adapters.cli.exit_codes.ExitCode.TIMEOUT",
    "يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_ينفاليد_ارجومينت": "igittigitt.adapters.cli.exit_codes.ExitCode.INVALID_ARGUMENT",
    "يجيتيجيت_ادابتيرس_ميموري_TYPE_تشيكينج": "igittigitt.adapters.memory.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_ميموري_إعداد_TYPE_تشيكينج": "igittigitt.adapters.memory.config.TYPE_CHECKING",
    "يجيتيجيت_ادابتيرس_ميموري_تسجيل_TYPE_تشيكينج": "igittigitt.adapters.memory.logging.TYPE_CHECKING",
    "يجيتيجيت_دومين_ينومس_اوتبوت_فورمات_HUMAN": "igittigitt.domain.enums.OutputFormat.HUMAN",
    "يجيتيجيت_دومين_ينومس_اوتبوت_فورمات_JSON": "igittigitt.domain.enums.OutputFormat.JSON",
    "يجيتيجيت_دومين_ينومس_ديبلوي_تارجيت_APP": "igittigitt.domain.enums.DeployTarget.APP",
    "يجيتيجيت_دومين_ينومس_ديبلوي_تارجيت_HOST": "igittigitt.domain.enums.DeployTarget.HOST",
    "يجيتيجيت_دومين_ينومس_ديبلوي_تارجيت_USER": "igittigitt.domain.enums.DeployTarget.USER",
    "يجيتيجيت_كومبوسيتيون_TYPE_تشيكينج": "igittigitt.composition.TYPE_CHECKING",
}

IMPORT_MODULES = ['igittigitt', 'igittigitt.adapters.cli', 'igittigitt.adapters.cli.commands.check', 'igittigitt.adapters.cli.commands.config', 'igittigitt.adapters.cli.commands.filter', 'igittigitt.adapters.cli.config_load', 'igittigitt.adapters.cli.constants', 'igittigitt.adapters.cli.context', 'igittigitt.adapters.cli.exit_codes', 'igittigitt.adapters.cli.main', 'igittigitt.adapters.cli.root', 'igittigitt.adapters.cli.typed_click', 'igittigitt.adapters.config.deploy', 'igittigitt.adapters.config.display', 'igittigitt.adapters.config.json_value', 'igittigitt.adapters.config.loader', 'igittigitt.adapters.config.overrides', 'igittigitt.adapters.config.performance', 'igittigitt.adapters.memory', 'igittigitt.adapters.memory.config', 'igittigitt.adapters.memory.logging', 'igittigitt.application.ports', 'igittigitt.composition', 'igittigitt.conf_igittigitt', 'igittigitt.domain.enums', 'igittigitt.entry', 'igittigitt.igittigitt']
IMPORT_CHECK = r"(?<![\w.])(?:igittigitt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IGITTIGITT_HELP = [
    "# igittigitt - مكتبة igittigitt للغة APL",
]

_IGITTIGITT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _igittigitt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IGITTIGITT_CONSTS:
        return IGITTIGITT_CONSTS[word]
    if word in IGITTIGITT_FUNCS:
        return IGITTIGITT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IGITTIGITT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IGITTIGITT_TOKEN.sub(_igittigitt_replace, text)
