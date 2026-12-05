# مكتبة igittigitt للغة APL

مكتبة igittigitt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `igittigitt`.

## التثبيت

```
عمار مكتبة تحميل igittigitt
```

أو من داخل مشروعك:

```apl
استورد igittigitt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `igittigitt`، فلازم تكون متسطبة:

```
pip install igittigitt
```

## الكلمات اللي بتضيفها

**107 عنصراً عربياً** (الدوال: 71، الثوابت: 36).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يجيتيجيت_ابليكاتيون_بورتس_جلب_إعداد` | `igittigitt.application.ports.GetConfig` | دالة |
| `يجيتيجيت_ابليكاتيون_بورتس_جلب_افتراضي_إعداد_مسار` | `igittigitt.application.ports.GetDefaultConfigPath` | دالة |
| `يجيتيجيت_ابليكاتيون_بورتس_ديبلوي_كونفيجوراتيون` | `igittigitt.application.ports.DeployConfiguration` | دالة |
| `يجيتيجيت_ابليكاتيون_بورتس_ديسبلي_إعداد` | `igittigitt.application.ports.DisplayConfig` | دالة |
| `يجيتيجيت_ابليكاتيون_بورتس_ينيت_تسجيل` | `igittigitt.application.ports.InitLogging` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_بيرفورمانك_ابلي_بروسيس_ويد` | `igittigitt.adapters.config.performance.apply_process_wide` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_بيرفورمانك_بيرفورمانك_سيتينجس` | `igittigitt.adapters.config.performance.PerformanceSettings` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_بيرفورمانك_حمّل_بيرفورمانك_سيتينجس` | `igittigitt.adapters.config.performance.load_performance_settings` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_جسون_قيمة_اقرأ_جسون_قيمة` | `igittigitt.adapters.config.json_value.read_json_value` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_جسون_قيمة_اقرأ_ويث_ستدليب` | `igittigitt.adapters.config.json_value.read_with_stdlib` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_جسون_قيمة_جسون_قيمة_خطأ` | `igittigitt.adapters.config.json_value.JsonValueError` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_جسون_قيمة_سيليكت_ريدير` | `igittigitt.adapters.config.json_value.select_reader` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_ديبلوي_ديبلوي_كونفيجوراتيون` | `igittigitt.adapters.config.deploy.deploy_configuration` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_ديسبلي_ديسبلي_إعداد` | `igittigitt.adapters.config.display.display_config` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_لودير_إعداد_لودير_بروتوكول` | `igittigitt.adapters.config.loader.ConfigLoaderProtocol` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_لودير_إعداد_لودير_بروتوكول_ذاكرة_مؤقتة_امسح` | `igittigitt.adapters.config.loader.ConfigLoaderProtocol.cache_clear` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_لودير_بارس_بروفيل_اسم` | `igittigitt.adapters.config.loader.parse_profile_name` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_لودير_فاليدات_بروفيل` | `igittigitt.adapters.config.loader.validate_profile` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_وفيريديس_إعداد_وفيريد` | `igittigitt.adapters.config.overrides.ConfigOverride` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_وفيريديس_إعداد_وفيريديس` | `igittigitt.adapters.config.overrides.ConfigOverrides` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_وفيريديس_إعداد_وفيريديس_تري` | `igittigitt.adapters.config.overrides.ConfigOverrides.tree` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_وفيريديس_ابلي_وفيريديس` | `igittigitt.adapters.config.overrides.apply_overrides` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_وفيريديس_بارس_وفيريد` | `igittigitt.adapters.config.overrides.parse_override` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_وفيريديس_بارس_وفيريديس` | `igittigitt.adapters.config.overrides.parse_overrides` | دالة |
| `يجيتيجيت_ادابتيرس_إعداد_وفيريديس_كويرك_قيمة` | `igittigitt.adapters.config.overrides.coerce_value` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_بارس_بروفيل_خيار` | `igittigitt.adapters.cli.config_load.parse_profile_option` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_بارس_كوماند_سطر` | `igittigitt.adapters.cli.config_load.parse_command_line` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_بدء_تسجيل` | `igittigitt.adapters.cli.config_load.start_logging` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_حمّل_إعداد` | `igittigitt.adapters.cli.config_load.load_config` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_روت_كوماند_سطر` | `igittigitt.adapters.cli.config_load.RootCommandLine` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_ريبورت_حمّل_فيلور` | `igittigitt.adapters.cli.config_load.report_load_failure` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_ريكوير_إعداد` | `igittigitt.adapters.cli.config_load.require_config` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_يتشو_حمّل_تراسيباك` | `igittigitt.adapters.cli.config_load.echo_load_traceback` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_تيبيد_كليك_ارجومينت` | `igittigitt.adapters.cli.typed_click.argument` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_تيبيد_كليك_خيار` | `igittigitt.adapters.cli.typed_click.option` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_تيبيد_كليك_فيرسيون_خيار` | `igittigitt.adapters.cli.typed_click.version_option` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_كونتيكست_CLI_كونتيكست` | `igittigitt.adapters.cli.context.CLIContext` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_كونتيكست_ابلي_تراسيباك_بريفيرينسيس` | `igittigitt.adapters.cli.context.apply_traceback_preferences` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_كونتيكست_تراسيباك_حالة` | `igittigitt.adapters.cli.context.TracebackState` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_كونتيكست_جلب_كلي_كونتيكست` | `igittigitt.adapters.cli.context.get_cli_context` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_كونتيكست_ريستور_تراسيباك_حالة` | `igittigitt.adapters.cli.context.restore_traceback_state` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_كونتيكست_ستور_كلي_كونتيكست` | `igittigitt.adapters.cli.context.store_cli_context` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_كونتيكست_سنابشوت_تراسيباك_حالة` | `igittigitt.adapters.cli.context.snapshot_traceback_state` | دالة |
| `يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود` | `igittigitt.adapters.cli.exit_codes.ExitCode` | دالة |
| `يجيتيجيت_ادابتيرس_ميموري_إعداد_جلب_إعداد_ين_ميموري` | `igittigitt.adapters.memory.config.get_config_in_memory` | دالة |
| `يجيتيجيت_ادابتيرس_ميموري_إعداد_جلب_افتراضي_إعداد_مسار_ين_ميموري` | `igittigitt.adapters.memory.config.get_default_config_path_in_memory` | دالة |
| `يجيتيجيت_ادابتيرس_ميموري_إعداد_ديبلوي_كونفيجوراتيون_ين_ميموري` | `igittigitt.adapters.memory.config.deploy_configuration_in_memory` | دالة |
| `يجيتيجيت_ادابتيرس_ميموري_إعداد_ديسبلي_إعداد_ين_ميموري` | `igittigitt.adapters.memory.config.display_config_in_memory` | دالة |
| `يجيتيجيت_ادابتيرس_ميموري_تسجيل_ينيت_تسجيل_ين_ميموري` | `igittigitt.adapters.memory.logging.init_logging_in_memory` | دالة |
| `يجيتيجيت_دومين_ينومس_اوتبوت_فورمات` | `igittigitt.domain.enums.OutputFormat` | دالة |
| `يجيتيجيت_دومين_ينومس_ديبلوي_تارجيت` | `igittigitt.domain.enums.DeployTarget` | دالة |
| `يجيتيجيت_كومبوسيتيون_اب_سيرفيسيس` | `igittigitt.composition.AppServices` | دالة |
| `يجيتيجيت_كومبوسيتيون_بويلد_برودوكتيون` | `igittigitt.composition.build_production` | دالة |
| `يجيتيجيت_كومبوسيتيون_بويلد_تيستينج` | `igittigitt.composition.build_testing` | دالة |
| `يجيتيجيت_يجيتيجيت_إنشاء_رول_فارياتيونس` | `igittigitt.igittigitt.create_rule_variations` | دالة |
| `يجيتيجيت_يجيتيجيت_اطوِ_استيريسك_رونس` | `igittigitt.igittigitt.collapse_asterisk_runs` | دالة |
| `يجيتيجيت_يجيتيجيت_تريم_تريلينج_سباسيس` | `igittigitt.igittigitt.trim_trailing_spaces` | دالة |
| `يجيتيجيت_يجيتيجيت_تضمين_بارسير` | `igittigitt.igittigitt.IncludeParser` | دالة |
| `يجيتيجيت_يجيتيجيت_تضمين_بارسير_شوتيل_تضمين` | `igittigitt.igittigitt.IncludeParser.shutil_include` | دالة |
| `يجيتيجيت_يجيتيجيت_تضمين_بارسير_طابق` | `igittigitt.igittigitt.IncludeParser.match` | دالة |
| `يجيتيجيت_يجيتيجيت_جلب_روليس_فروم_جيت_باتيرن` | `igittigitt.igittigitt.get_rules_from_git_pattern` | دالة |
| `يجيتيجيت_يجيتيجيت_جلب_طابق_انتشوريد` | `igittigitt.igittigitt.get_match_anchored` | دالة |
| `يجيتيجيت_يجيتيجيت_جلب_طابق_فيليس` | `igittigitt.igittigitt.get_match_files` | دالة |
| `يجيتيجيت_يجيتيجيت_ضبط_باتيرن_ذاكرة_مؤقتة_حجم` | `igittigitt.igittigitt.set_pattern_cache_size` | دالة |
| `يجيتيجيت_يجيتيجيت_نهاية_ين_لون_باكسلاش` | `igittigitt.igittigitt.ends_in_lone_backslash` | دالة |
| `يجيتيجيت_يجيتيجيت_يجنور_بارسير` | `igittigitt.igittigitt.IgnoreParser` | دالة |
| `يجيتيجيت_يجيتيجيت_يجنور_بارسير_شوتيل_يجنور` | `igittigitt.igittigitt.IgnoreParser.shutil_ignore` | دالة |
| `يجيتيجيت_يجيتيجيت_يجنور_بارسير_طابق` | `igittigitt.igittigitt.IgnoreParser.match` | دالة |
| `يجيتيجيت_يجيتيجيت_يجنور_بارسير_طابق_ويث_رول` | `igittigitt.igittigitt.IgnoreParser.match_with_rule` | دالة |
| `يجيتيجيت_يجيتيجيت_يجنور_رول` | `igittigitt.igittigitt.IgnoreRule` | دالة |
| `يجيتيجيت_ينتري_مين` | `igittigitt.entry.main` | دالة |
| `يجيتيجيت_ابليكاتيون_بورتس_TYPE_تشيكينج` | `igittigitt.application.ports.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_إعداد_بيرفورمانك_TYPE_تشيكينج` | `igittigitt.adapters.config.performance.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_إعداد_جسون_قيمة_TYPE_تشيكينج` | `igittigitt.adapters.config.json_value.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_إعداد_ديبلوي_TYPE_تشيكينج` | `igittigitt.adapters.config.deploy.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_إعداد_ديسبلي_TYPE_تشيكينج` | `igittigitt.adapters.config.display.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_إعداد_لودير_افتراضي_MAX_بروفيل_طول` | `igittigitt.adapters.config.loader.DEFAULT_MAX_PROFILE_LENGTH` | ثابت |
| `يجيتيجيت_ادابتيرس_إعداد_وفيريديس_TYPE_تشيكينج` | `igittigitt.adapters.config.overrides.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_إعداد_حمّل_TYPE_تشيكينج` | `igittigitt.adapters.cli.config_load.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_تراسيباك_سوماري_LIMIT` | `igittigitt.adapters.cli.TRACEBACK_SUMMARY_LIMIT` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_تراسيباك_فيربوس_LIMIT` | `igittigitt.adapters.cli.TRACEBACK_VERBOSE_LIMIT` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_روت_TYPE_تشيكينج` | `igittigitt.adapters.cli.root.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_كوماندس_إعداد_TYPE_تشيكينج` | `igittigitt.adapters.cli.commands.config.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_كوماندس_تشيك_TYPE_تشيكينج` | `igittigitt.adapters.cli.commands.check.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_كوماندس_صفّي_TYPE_تشيكينج` | `igittigitt.adapters.cli.commands.filter.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_كونتيكست_TYPE_تشيكينج` | `igittigitt.adapters.cli.context.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_كونستانتس_تراسيباك_سوماري_LIMIT` | `igittigitt.adapters.cli.constants.TRACEBACK_SUMMARY_LIMIT` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_كونستانتس_تراسيباك_فيربوس_LIMIT` | `igittigitt.adapters.cli.constants.TRACEBACK_VERBOSE_LIMIT` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_FILE_NOT_FOUND` | `igittigitt.adapters.cli.exit_codes.ExitCode.FILE_NOT_FOUND` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_إعداد_ERROR` | `igittigitt.adapters.cli.exit_codes.ExitCode.CONFIG_ERROR` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_بروكين_PIPE` | `igittigitt.adapters.cli.exit_codes.ExitCode.BROKEN_PIPE` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_بيرميسيون_دينيد` | `igittigitt.adapters.cli.exit_codes.ExitCode.PERMISSION_DENIED` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_جينيرال_ERROR` | `igittigitt.adapters.cli.exit_codes.ExitCode.GENERAL_ERROR` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_سوكسيس` | `igittigitt.adapters.cli.exit_codes.ExitCode.SUCCESS` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_سيجنال_INT` | `igittigitt.adapters.cli.exit_codes.ExitCode.SIGNAL_INT` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_سيجنال_TERM` | `igittigitt.adapters.cli.exit_codes.ExitCode.SIGNAL_TERM` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_مهلة` | `igittigitt.adapters.cli.exit_codes.ExitCode.TIMEOUT` | ثابت |
| `يجيتيجيت_ادابتيرس_كلي_يكسيت_كوديس_يكسيت_كود_ينفاليد_ارجومينت` | `igittigitt.adapters.cli.exit_codes.ExitCode.INVALID_ARGUMENT` | ثابت |
| `يجيتيجيت_ادابتيرس_ميموري_TYPE_تشيكينج` | `igittigitt.adapters.memory.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_ميموري_إعداد_TYPE_تشيكينج` | `igittigitt.adapters.memory.config.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_ادابتيرس_ميموري_تسجيل_TYPE_تشيكينج` | `igittigitt.adapters.memory.logging.TYPE_CHECKING` | ثابت |
| `يجيتيجيت_دومين_ينومس_اوتبوت_فورمات_HUMAN` | `igittigitt.domain.enums.OutputFormat.HUMAN` | ثابت |
| `يجيتيجيت_دومين_ينومس_اوتبوت_فورمات_JSON` | `igittigitt.domain.enums.OutputFormat.JSON` | ثابت |
| `يجيتيجيت_دومين_ينومس_ديبلوي_تارجيت_APP` | `igittigitt.domain.enums.DeployTarget.APP` | ثابت |
| `يجيتيجيت_دومين_ينومس_ديبلوي_تارجيت_HOST` | `igittigitt.domain.enums.DeployTarget.HOST` | ثابت |
| `يجيتيجيت_دومين_ينومس_ديبلوي_تارجيت_USER` | `igittigitt.domain.enums.DeployTarget.USER` | ثابت |
| `يجيتيجيت_كومبوسيتيون_TYPE_تشيكينج` | `igittigitt.composition.TYPE_CHECKING` | ثابت |
