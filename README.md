# مكتبة darker للغة APL

مكتبة darker للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `darker`.

## التثبيت

```
عمار مكتبة تحميل darker
```

أو من داخل مشروعك:

```apl
استورد darker
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `darker`، فلازم تكون متسطبة:

```
pip install darker
```

## الكلمات اللي بتضيفها

**139 عنصراً عربياً** (الدوال: 93، الثوابت: 46).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داركير_إعداد_اوتبوت_نمط` | `darker.config.OutputMode` | دالة |
| `داركير_إعداد_اوتبوت_نمط_فاليدات_ديف_ستداوت` | `darker.config.OutputMode.validate_diff_stdout` | دالة |
| `داركير_إعداد_اوتبوت_نمط_فاليدات_ستداوت_سرك` | `darker.config.OutputMode.validate_stdout_src` | دالة |
| `داركير_إعداد_اوتبوت_نمط_فروم_ارجس` | `darker.config.OutputMode.from_args` | دالة |
| `داركير_إعداد_داركير_إعداد` | `darker.config.DarkerConfig` | دالة |
| `داركير_إعداد_فاليدات_إعداد_اوتبوت_نمط` | `darker.config.validate_config_output_mode` | دالة |
| `داركير_إعداد_يكسكلوسيونس` | `darker.config.Exclusions` | دالة |
| `داركير_تشوسير_تشوس_أسطر` | `darker.chooser.choose_lines` | دالة |
| `داركير_تيرمينال_اوتبوت` | `darker.terminal.output` | دالة |
| `داركير_جيت_جلب_مسار_ين_ريبو` | `darker.git.get_path_in_repo` | دالة |
| `داركير_جيت_جلب_ميسينج_عند_ريفيسيون` | `darker.git.get_missing_at_revision` | دالة |
| `داركير_جيت_جيت_جلب_موديفيد_بيثون_فيليس` | `darker.git.git_get_modified_python_files` | دالة |
| `داركير_جيت_جيت_هل_ريبوسيتوري` | `darker.git.git_is_repository` | دالة |
| `داركير_جيت_شاولد_ريفورمات_ملف` | `darker.git.should_reformat_file` | دالة |
| `داركير_جيت_يديتيد_لينينومس_ديفير` | `darker.git.EditedLinenumsDiffer` | دالة |
| `داركير_جيت_يديتيد_لينينومس_ديفير_ريفيسيون_فس_أسطر` | `darker.git.EditedLinenumsDiffer.revision_vs_lines` | دالة |
| `داركير_جيت_يديتيد_لينينومس_ديفير_كومبار_ريفيسيونس` | `darker.git.EditedLinenumsDiffer.compare_revisions` | دالة |
| `داركير_ديف_ديف_تشونكس` | `darker.diff.diff_chunks` | دالة |
| `داركير_ديف_وبكوديس_إلى_تشونكس` | `darker.diff.opcodes_to_chunks` | دالة |
| `داركير_ديف_وبكوديس_إلى_يديت_لينينومس` | `darker.diff.opcodes_to_edit_linenums` | دالة |
| `داركير_فسترينج_ابلي_فلينت` | `darker.fstring.apply_flynt` | دالة |
| `داركير_فسترينج_فسترينجيفي_كود_حسب_سطر` | `darker.fstring.fstringify_code_by_line` | دالة |
| `داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير` | `darker.formatters.base_formatter.BaseFormatter` | دالة |
| `داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_اقرأ_إعداد` | `darker.formatters.base_formatter.BaseFormatter.read_config` | دالة |
| `داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_جلب_إعداد_مسار` | `darker.formatters.base_formatter.BaseFormatter.get_config_path` | دالة |
| `داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_جلب_استثناء` | `darker.formatters.base_formatter.BaseFormatter.get_exclude` | دالة |
| `داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_جلب_سطر_طول` | `darker.formatters.base_formatter.BaseFormatter.get_line_length` | دالة |
| `داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_جلب_فورك_استثناء` | `darker.formatters.base_formatter.BaseFormatter.get_force_exclude` | دالة |
| `داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_جلب_مدّد_استثناء` | `darker.formatters.base_formatter.BaseFormatter.get_extend_exclude` | دالة |
| `داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_شغّل` | `darker.formatters.base_formatter.BaseFormatter.run` | دالة |
| `داركير_فورماتيرس_أساس_فورماتير_يملك_إعداد` | `darker.formatters.base_formatter.HasConfig` | دالة |
| `داركير_فورماتيرس_إنشاء_فورماتير` | `darker.formatters.create_formatter` | دالة |
| `داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير` | `darker.formatters.black_formatter.BlackFormatter` | دالة |
| `داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_اقرأ_إعداد` | `darker.formatters.black_formatter.BlackFormatter.read_config` | دالة |
| `داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_جلب_إعداد_مسار` | `darker.formatters.black_formatter.BlackFormatter.get_config_path` | دالة |
| `داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_جلب_استثناء` | `darker.formatters.black_formatter.BlackFormatter.get_exclude` | دالة |
| `داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_جلب_سطر_طول` | `darker.formatters.black_formatter.BlackFormatter.get_line_length` | دالة |
| `داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_جلب_فورك_استثناء` | `darker.formatters.black_formatter.BlackFormatter.get_force_exclude` | دالة |
| `داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_جلب_مدّد_استثناء` | `darker.formatters.black_formatter.BlackFormatter.get_extend_exclude` | دالة |
| `داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_شغّل` | `darker.formatters.black_formatter.BlackFormatter.run` | دالة |
| `داركير_فورماتيرس_بلاك_فورماتير_بلاك_نمط_اتريبوتيس` | `darker.formatters.black_formatter.BlackModeAttributes` | دالة |
| `داركير_فورماتيرس_بيوبجراد_إعداد_بيوبجراد_إعداد` | `darker.formatters.pyupgrade_config.PyupgradeConfig` | دالة |
| `داركير_فورماتيرس_بيوبجراد_فورماتير_بيوبجراد_فورماتير` | `darker.formatters.pyupgrade_formatter.PyupgradeFormatter` | دالة |
| `داركير_فورماتيرس_بيوبجراد_فورماتير_بيوبجراد_فورماتير_شغّل` | `darker.formatters.pyupgrade_formatter.PyupgradeFormatter.run` | دالة |
| `داركير_فورماتيرس_جلب_فورماتير_ناميس` | `darker.formatters.get_formatter_names` | دالة |
| `داركير_فورماتيرس_جلب_فورماتير_ينتري_بوينتس` | `darker.formatters.get_formatter_entry_points` | دالة |
| `داركير_فورماتيرس_روف_فورماتير_روف_فورماتير` | `darker.formatters.ruff_formatter.RuffFormatter` | دالة |
| `داركير_فورماتيرس_روف_فورماتير_روف_فورماتير_جلب_إعداد_مسار` | `darker.formatters.ruff_formatter.RuffFormatter.get_config_path` | دالة |
| `داركير_فورماتيرس_روف_فورماتير_روف_فورماتير_جلب_استثناء` | `darker.formatters.ruff_formatter.RuffFormatter.get_exclude` | دالة |
| `داركير_فورماتيرس_روف_فورماتير_روف_فورماتير_جلب_سطر_طول` | `darker.formatters.ruff_formatter.RuffFormatter.get_line_length` | دالة |
| `داركير_فورماتيرس_روف_فورماتير_روف_فورماتير_جلب_فورك_استثناء` | `darker.formatters.ruff_formatter.RuffFormatter.get_force_exclude` | دالة |
| `داركير_فورماتيرس_روف_فورماتير_روف_فورماتير_جلب_مدّد_استثناء` | `darker.formatters.ruff_formatter.RuffFormatter.get_extend_exclude` | دالة |
| `داركير_فورماتيرس_روف_فورماتير_روف_فورماتير_شغّل` | `darker.formatters.ruff_formatter.RuffFormatter.run` | دالة |
| `داركير_فورماتيرس_فورماتير_إعداد_اقرأ_بلاك_كومباتيبل_كلي_ارجس` | `darker.formatters.formatter_config.read_black_compatible_cli_args` | دالة |
| `داركير_فورماتيرس_فورماتير_إعداد_بلاك_كومباتيبل_إعداد` | `darker.formatters.formatter_config.BlackCompatibleConfig` | دالة |
| `داركير_فورماتيرس_فورماتير_إعداد_فاليدات_تارجيت_فيرسيونس` | `darker.formatters.formatter_config.validate_target_versions` | دالة |
| `داركير_فورماتيرس_فورماتير_إعداد_فورماتير_إعداد` | `darker.formatters.formatter_config.FormatterConfig` | دالة |
| `داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير` | `darker.formatters.none_formatter.NoneFormatter` | دالة |
| `داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_اقرأ_إعداد` | `darker.formatters.none_formatter.NoneFormatter.read_config` | دالة |
| `داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_جلب_إعداد_مسار` | `darker.formatters.none_formatter.NoneFormatter.get_config_path` | دالة |
| `داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_جلب_استثناء` | `darker.formatters.none_formatter.NoneFormatter.get_exclude` | دالة |
| `داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_جلب_سطر_طول` | `darker.formatters.none_formatter.NoneFormatter.get_line_length` | دالة |
| `داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_جلب_فورك_استثناء` | `darker.formatters.none_formatter.NoneFormatter.get_force_exclude` | دالة |
| `داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_جلب_مدّد_استثناء` | `darker.formatters.none_formatter.NoneFormatter.get_extend_exclude` | دالة |
| `داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_شغّل` | `darker.formatters.none_formatter.NoneFormatter.run` | دالة |
| `داركير_فيريفيكاتيون_AST_فيريفير` | `darker.verification.ASTVerifier` | دالة |
| `داركير_فيريفيكاتيون_AST_فيريفير_هل_يكويفالينت_إلى_باسيلين` | `darker.verification.ASTVerifier.is_equivalent_to_baseline` | دالة |
| `داركير_فيريفيكاتيون_بارس_است` | `darker.verification.parse_ast` | دالة |
| `داركير_فيريفيكاتيون_بيناري_سيرتش` | `darker.verification.BinarySearch` | دالة |
| `داركير_فيريفيكاتيون_بيناري_سيرتش_جلب_التالي` | `darker.verification.BinarySearch.get_next` | دالة |
| `داركير_فيريفيكاتيون_بيناري_سيرتش_ريسبوند` | `darker.verification.BinarySearch.respond` | دالة |
| `داركير_فيريفيكاتيون_سترينجيفي_است` | `darker.verification.stringify_ast` | دالة |
| `داركير_فيريفيكاتيون_نوت_يكويفالينت_خطأ` | `darker.verification.NotEquivalentError` | دالة |
| `داركير_فيليس_جد_بيبروجيكت_تومل` | `darker.files.find_pyproject_toml` | دالة |
| `داركير_فيليس_صفّي_بيثون_فيليس` | `darker.files.filter_python_files` | دالة |
| `داركير_كوماند_سطر_بارس_كوماند_سطر` | `darker.command_line.parse_command_line` | دالة |
| `داركير_كوماند_سطر_شو_إعداد_ديبريكاتيونس` | `darker.command_line.show_config_deprecations` | دالة |
| `داركير_كوماند_سطر_ماك_ارجومينت_بارسير` | `darker.command_line.make_argument_parser` | دالة |
| `داركير_كونفيجوراتيون_تارجيت_فيرسيون_تارجيت_فيرسيون` | `darker.configuration.target_version.TargetVersion` | دالة |
| `داركير_كونكورينسي_جلب_يكسيكوتور` | `darker.concurrency.get_executor` | دالة |
| `داركير_كونكورينسي_دومي_يكسيكوتور` | `darker.concurrency.DummyExecutor` | دالة |
| `داركير_كونكورينسي_دومي_يكسيكوتور_سوبميت` | `darker.concurrency.DummyExecutor.submit` | دالة |
| `داركير_مولتيلين_سترينجس_جد_وفيرلاب` | `darker.multiline_strings.find_overlap` | دالة |
| `داركير_مولتيلين_سترينجس_جلب_مولتيلين_نص_رانجيس` | `darker.multiline_strings.get_multiline_string_ranges` | دالة |
| `داركير_هيلب_جلب_يكسترا_ينستروكتيون` | `darker.help.get_extra_instruction` | دالة |
| `داركير_وتيلس_جلوب_أي` | `darker.utils.glob_any` | دالة |
| `داركير_وتيلس_ديبوج_فرّغ` | `darker.utils.debug_dump` | دالة |
| `داركير_يكسيبتيونس_ديبيندينسي_خطأ` | `darker.exceptions.DependencyError` | دالة |
| `داركير_يكسيبتيونس_ميسينج_باكاج_خطأ` | `darker.exceptions.MissingPackageError` | دالة |
| `داركير_يكسيبتيونس_ينكومباتيبل_باكاج_خطأ` | `darker.exceptions.IncompatiblePackageError` | دالة |
| `داركير_يمبورت_سورتينج_ابلي_يسورت` | `darker.import_sorting.apply_isort` | دالة |
| `داركير_يمبورت_سورتينج_يسورت_ارجس` | `darker.import_sorting.IsortArgs` | دالة |
| `داركير_يمبورت_سورتينج_يسورت_كود` | `darker.import_sorting.isort_code` | دالة |
| `داركير_إعداد_TYPE_تشيكينج` | `darker.config.TYPE_CHECKING` | ثابت |
| `داركير_إعداد_اوتبوت_نمط_DIFF` | `darker.config.OutputMode.DIFF` | ثابت |
| `داركير_إعداد_اوتبوت_نمط_كونتينت` | `darker.config.OutputMode.CONTENT` | ثابت |
| `داركير_إعداد_اوتبوت_نمط_نوثينج` | `darker.config.OutputMode.NOTHING` | ثابت |
| `داركير_جيت_ديفنول` | `darker.git.DEVNULL` | ثابت |
| `داركير_جيت_وركتري` | `darker.git.WORKTREE` | ثابت |
| `داركير_فورماتيرس_ENTRY_POINT_GROUP` | `darker.formatters.ENTRY_POINT_GROUP` | ثابت |
| `داركير_فورماتيرس_أساس_فورماتير_TYPE_تشيكينج` | `darker.formatters.base_formatter.TYPE_CHECKING` | ثابت |
| `داركير_فورماتيرس_بلاك_فورماتير_TYPE_تشيكينج` | `darker.formatters.black_formatter.TYPE_CHECKING` | ثابت |
| `داركير_فورماتيرس_بيوبجراد_فورماتير_TYPE_تشيكينج` | `darker.formatters.pyupgrade_formatter.TYPE_CHECKING` | ثابت |
| `داركير_فورماتيرس_روف_فورماتير_PIPE` | `darker.formatters.ruff_formatter.PIPE` | ثابت |
| `داركير_فورماتيرس_روف_فورماتير_TYPE_بريفيكس` | `darker.formatters.ruff_formatter.TYPE_PREFIX` | ثابت |
| `داركير_فورماتيرس_روف_فورماتير_TYPE_تشيكينج` | `darker.formatters.ruff_formatter.TYPE_CHECKING` | ثابت |
| `داركير_فورماتيرس_روف_فورماتير_VER_بريفيكس` | `darker.formatters.ruff_formatter.VER_PREFIX` | ثابت |
| `داركير_فورماتيرس_فورماتير_إعداد_TYPE_تشيكينج` | `darker.formatters.formatter_config.TYPE_CHECKING` | ثابت |
| `داركير_فورماتيرس_لاشيء_فورماتير_TYPE_تشيكينج` | `darker.formatters.none_formatter.TYPE_CHECKING` | ثابت |
| `داركير_فيريفيكاتيون_TYPE_تشيكينج` | `darker.verification.TYPE_CHECKING` | ثابت |
| `داركير_فيليس_TYPE_تشيكينج` | `darker.files.TYPE_CHECKING` | ثابت |
| `داركير_مولتيلين_سترينجس_MAX_LINES_IN_FILE` | `darker.multiline_strings.MAX_LINES_IN_FILE` | ثابت |
| `داركير_مولتيلين_سترينجس_فسترينج_END` | `darker.multiline_strings.FSTRING_END` | ثابت |
| `داركير_مولتيلين_سترينجس_فسترينج_START` | `darker.multiline_strings.FSTRING_START` | ثابت |
| `داركير_مولتيلين_سترينجس_نص` | `darker.multiline_strings.STRING` | ثابت |
| `داركير_هيلب_CHECK` | `darker.help.CHECK` | ثابت |
| `داركير_هيلب_COLOR` | `darker.help.COLOR` | ثابت |
| `داركير_هيلب_DIFF` | `darker.help.DIFF` | ثابت |
| `داركير_هيلب_FLYNT` | `darker.help.FLYNT` | ثابت |
| `داركير_هيلب_ISORT` | `darker.help.ISORT` | ثابت |
| `داركير_هيلب_LINE_طول` | `darker.help.LINE_LENGTH` | ثابت |
| `داركير_هيلب_LINT` | `darker.help.LINT` | ثابت |
| `داركير_هيلب_NO_COLOR` | `darker.help.NO_COLOR` | ثابت |
| `داركير_هيلب_NO_SKIP_نص_نورماليزاتيون` | `darker.help.NO_SKIP_STRING_NORMALIZATION` | ثابت |
| `داركير_هيلب_QUIET` | `darker.help.QUIET` | ثابت |
| `داركير_هيلب_SKIP_MAGIC_تريلينج_COMMA` | `darker.help.SKIP_MAGIC_TRAILING_COMMA` | ثابت |
| `داركير_هيلب_SKIP_نص_نورماليزاتيون` | `darker.help.SKIP_STRING_NORMALIZATION` | ثابت |
| `داركير_هيلب_SRC` | `darker.help.SRC` | ثابت |
| `داركير_هيلب_STDIN_فيلينام` | `darker.help.STDIN_FILENAME` | ثابت |
| `داركير_هيلب_بريفيو` | `darker.help.PREVIEW` | ثابت |
| `داركير_هيلب_تارجيت_فيرسيون` | `darker.help.TARGET_VERSION` | ثابت |
| `داركير_هيلب_ديسكريبتيون` | `darker.help.DESCRIPTION` | ثابت |
| `داركير_هيلب_ريفيسيون` | `darker.help.REVISION` | ثابت |
| `داركير_هيلب_ستداوت` | `darker.help.STDOUT` | ثابت |
| `داركير_هيلب_فورماتير` | `darker.help.FORMATTER` | ثابت |
| `داركير_هيلب_فيربوس` | `darker.help.VERBOSE` | ثابت |
| `داركير_هيلب_فيرسيون` | `darker.help.VERSION` | ثابت |
| `داركير_هيلب_لينتينج_GUIDE` | `darker.help.LINTING_GUIDE` | ثابت |
| `داركير_هيلب_وركيرس` | `darker.help.WORKERS` | ثابت |
