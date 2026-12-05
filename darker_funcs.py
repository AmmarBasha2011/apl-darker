"""مولّد تلقائياً — مكتبة darker لـ APL.

مكتبة darker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية darker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DARKER_FUNCS = {
    "داركير_إعداد_اوتبوت_نمط": "darker.config.OutputMode",
    "داركير_إعداد_اوتبوت_نمط_فاليدات_ديف_ستداوت": "darker.config.OutputMode.validate_diff_stdout",
    "داركير_إعداد_اوتبوت_نمط_فاليدات_ستداوت_سرك": "darker.config.OutputMode.validate_stdout_src",
    "داركير_إعداد_اوتبوت_نمط_فروم_ارجس": "darker.config.OutputMode.from_args",
    "داركير_إعداد_داركير_إعداد": "darker.config.DarkerConfig",
    "داركير_إعداد_فاليدات_إعداد_اوتبوت_نمط": "darker.config.validate_config_output_mode",
    "داركير_إعداد_يكسكلوسيونس": "darker.config.Exclusions",
    "داركير_تشوسير_تشوس_أسطر": "darker.chooser.choose_lines",
    "داركير_تيرمينال_اوتبوت": "darker.terminal.output",
    "داركير_جيت_جلب_مسار_ين_ريبو": "darker.git.get_path_in_repo",
    "داركير_جيت_جلب_ميسينج_عند_ريفيسيون": "darker.git.get_missing_at_revision",
    "داركير_جيت_جيت_جلب_موديفيد_بيثون_فيليس": "darker.git.git_get_modified_python_files",
    "داركير_جيت_جيت_هل_ريبوسيتوري": "darker.git.git_is_repository",
    "داركير_جيت_شاولد_ريفورمات_ملف": "darker.git.should_reformat_file",
    "داركير_جيت_يديتيد_لينينومس_ديفير": "darker.git.EditedLinenumsDiffer",
    "داركير_جيت_يديتيد_لينينومس_ديفير_ريفيسيون_فس_أسطر": "darker.git.EditedLinenumsDiffer.revision_vs_lines",
    "داركير_جيت_يديتيد_لينينومس_ديفير_كومبار_ريفيسيونس": "darker.git.EditedLinenumsDiffer.compare_revisions",
    "داركير_ديف_ديف_تشونكس": "darker.diff.diff_chunks",
    "داركير_ديف_وبكوديس_إلى_تشونكس": "darker.diff.opcodes_to_chunks",
    "داركير_ديف_وبكوديس_إلى_يديت_لينينومس": "darker.diff.opcodes_to_edit_linenums",
    "داركير_فسترينج_ابلي_فلينت": "darker.fstring.apply_flynt",
    "داركير_فسترينج_فسترينجيفي_كود_حسب_سطر": "darker.fstring.fstringify_code_by_line",
    "داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير": "darker.formatters.base_formatter.BaseFormatter",
    "داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_اقرأ_إعداد": "darker.formatters.base_formatter.BaseFormatter.read_config",
    "داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_جلب_إعداد_مسار": "darker.formatters.base_formatter.BaseFormatter.get_config_path",
    "داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_جلب_استثناء": "darker.formatters.base_formatter.BaseFormatter.get_exclude",
    "داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_جلب_سطر_طول": "darker.formatters.base_formatter.BaseFormatter.get_line_length",
    "داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_جلب_فورك_استثناء": "darker.formatters.base_formatter.BaseFormatter.get_force_exclude",
    "داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_جلب_مدّد_استثناء": "darker.formatters.base_formatter.BaseFormatter.get_extend_exclude",
    "داركير_فورماتيرس_أساس_فورماتير_أساس_فورماتير_شغّل": "darker.formatters.base_formatter.BaseFormatter.run",
    "داركير_فورماتيرس_أساس_فورماتير_يملك_إعداد": "darker.formatters.base_formatter.HasConfig",
    "داركير_فورماتيرس_إنشاء_فورماتير": "darker.formatters.create_formatter",
    "داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير": "darker.formatters.black_formatter.BlackFormatter",
    "داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_اقرأ_إعداد": "darker.formatters.black_formatter.BlackFormatter.read_config",
    "داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_جلب_إعداد_مسار": "darker.formatters.black_formatter.BlackFormatter.get_config_path",
    "داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_جلب_استثناء": "darker.formatters.black_formatter.BlackFormatter.get_exclude",
    "داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_جلب_سطر_طول": "darker.formatters.black_formatter.BlackFormatter.get_line_length",
    "داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_جلب_فورك_استثناء": "darker.formatters.black_formatter.BlackFormatter.get_force_exclude",
    "داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_جلب_مدّد_استثناء": "darker.formatters.black_formatter.BlackFormatter.get_extend_exclude",
    "داركير_فورماتيرس_بلاك_فورماتير_بلاك_فورماتير_شغّل": "darker.formatters.black_formatter.BlackFormatter.run",
    "داركير_فورماتيرس_بلاك_فورماتير_بلاك_نمط_اتريبوتيس": "darker.formatters.black_formatter.BlackModeAttributes",
    "داركير_فورماتيرس_بيوبجراد_إعداد_بيوبجراد_إعداد": "darker.formatters.pyupgrade_config.PyupgradeConfig",
    "داركير_فورماتيرس_بيوبجراد_فورماتير_بيوبجراد_فورماتير": "darker.formatters.pyupgrade_formatter.PyupgradeFormatter",
    "داركير_فورماتيرس_بيوبجراد_فورماتير_بيوبجراد_فورماتير_شغّل": "darker.formatters.pyupgrade_formatter.PyupgradeFormatter.run",
    "داركير_فورماتيرس_جلب_فورماتير_ناميس": "darker.formatters.get_formatter_names",
    "داركير_فورماتيرس_جلب_فورماتير_ينتري_بوينتس": "darker.formatters.get_formatter_entry_points",
    "داركير_فورماتيرس_روف_فورماتير_روف_فورماتير": "darker.formatters.ruff_formatter.RuffFormatter",
    "داركير_فورماتيرس_روف_فورماتير_روف_فورماتير_جلب_إعداد_مسار": "darker.formatters.ruff_formatter.RuffFormatter.get_config_path",
    "داركير_فورماتيرس_روف_فورماتير_روف_فورماتير_جلب_استثناء": "darker.formatters.ruff_formatter.RuffFormatter.get_exclude",
    "داركير_فورماتيرس_روف_فورماتير_روف_فورماتير_جلب_سطر_طول": "darker.formatters.ruff_formatter.RuffFormatter.get_line_length",
    "داركير_فورماتيرس_روف_فورماتير_روف_فورماتير_جلب_فورك_استثناء": "darker.formatters.ruff_formatter.RuffFormatter.get_force_exclude",
    "داركير_فورماتيرس_روف_فورماتير_روف_فورماتير_جلب_مدّد_استثناء": "darker.formatters.ruff_formatter.RuffFormatter.get_extend_exclude",
    "داركير_فورماتيرس_روف_فورماتير_روف_فورماتير_شغّل": "darker.formatters.ruff_formatter.RuffFormatter.run",
    "داركير_فورماتيرس_فورماتير_إعداد_اقرأ_بلاك_كومباتيبل_كلي_ارجس": "darker.formatters.formatter_config.read_black_compatible_cli_args",
    "داركير_فورماتيرس_فورماتير_إعداد_بلاك_كومباتيبل_إعداد": "darker.formatters.formatter_config.BlackCompatibleConfig",
    "داركير_فورماتيرس_فورماتير_إعداد_فاليدات_تارجيت_فيرسيونس": "darker.formatters.formatter_config.validate_target_versions",
    "داركير_فورماتيرس_فورماتير_إعداد_فورماتير_إعداد": "darker.formatters.formatter_config.FormatterConfig",
    "داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير": "darker.formatters.none_formatter.NoneFormatter",
    "داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_اقرأ_إعداد": "darker.formatters.none_formatter.NoneFormatter.read_config",
    "داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_جلب_إعداد_مسار": "darker.formatters.none_formatter.NoneFormatter.get_config_path",
    "داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_جلب_استثناء": "darker.formatters.none_formatter.NoneFormatter.get_exclude",
    "داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_جلب_سطر_طول": "darker.formatters.none_formatter.NoneFormatter.get_line_length",
    "داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_جلب_فورك_استثناء": "darker.formatters.none_formatter.NoneFormatter.get_force_exclude",
    "داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_جلب_مدّد_استثناء": "darker.formatters.none_formatter.NoneFormatter.get_extend_exclude",
    "داركير_فورماتيرس_لاشيء_فورماتير_لاشيء_فورماتير_شغّل": "darker.formatters.none_formatter.NoneFormatter.run",
    "داركير_فيريفيكاتيون_AST_فيريفير": "darker.verification.ASTVerifier",
    "داركير_فيريفيكاتيون_AST_فيريفير_هل_يكويفالينت_إلى_باسيلين": "darker.verification.ASTVerifier.is_equivalent_to_baseline",
    "داركير_فيريفيكاتيون_بارس_است": "darker.verification.parse_ast",
    "داركير_فيريفيكاتيون_بيناري_سيرتش": "darker.verification.BinarySearch",
    "داركير_فيريفيكاتيون_بيناري_سيرتش_جلب_التالي": "darker.verification.BinarySearch.get_next",
    "داركير_فيريفيكاتيون_بيناري_سيرتش_ريسبوند": "darker.verification.BinarySearch.respond",
    "داركير_فيريفيكاتيون_سترينجيفي_است": "darker.verification.stringify_ast",
    "داركير_فيريفيكاتيون_نوت_يكويفالينت_خطأ": "darker.verification.NotEquivalentError",
    "داركير_فيليس_جد_بيبروجيكت_تومل": "darker.files.find_pyproject_toml",
    "داركير_فيليس_صفّي_بيثون_فيليس": "darker.files.filter_python_files",
    "داركير_كوماند_سطر_بارس_كوماند_سطر": "darker.command_line.parse_command_line",
    "داركير_كوماند_سطر_شو_إعداد_ديبريكاتيونس": "darker.command_line.show_config_deprecations",
    "داركير_كوماند_سطر_ماك_ارجومينت_بارسير": "darker.command_line.make_argument_parser",
    "داركير_كونفيجوراتيون_تارجيت_فيرسيون_تارجيت_فيرسيون": "darker.configuration.target_version.TargetVersion",
    "داركير_كونكورينسي_جلب_يكسيكوتور": "darker.concurrency.get_executor",
    "داركير_كونكورينسي_دومي_يكسيكوتور": "darker.concurrency.DummyExecutor",
    "داركير_كونكورينسي_دومي_يكسيكوتور_سوبميت": "darker.concurrency.DummyExecutor.submit",
    "داركير_مولتيلين_سترينجس_جد_وفيرلاب": "darker.multiline_strings.find_overlap",
    "داركير_مولتيلين_سترينجس_جلب_مولتيلين_نص_رانجيس": "darker.multiline_strings.get_multiline_string_ranges",
    "داركير_هيلب_جلب_يكسترا_ينستروكتيون": "darker.help.get_extra_instruction",
    "داركير_وتيلس_جلوب_أي": "darker.utils.glob_any",
    "داركير_وتيلس_ديبوج_فرّغ": "darker.utils.debug_dump",
    "داركير_يكسيبتيونس_ديبيندينسي_خطأ": "darker.exceptions.DependencyError",
    "داركير_يكسيبتيونس_ميسينج_باكاج_خطأ": "darker.exceptions.MissingPackageError",
    "داركير_يكسيبتيونس_ينكومباتيبل_باكاج_خطأ": "darker.exceptions.IncompatiblePackageError",
    "داركير_يمبورت_سورتينج_ابلي_يسورت": "darker.import_sorting.apply_isort",
    "داركير_يمبورت_سورتينج_يسورت_ارجس": "darker.import_sorting.IsortArgs",
    "داركير_يمبورت_سورتينج_يسورت_كود": "darker.import_sorting.isort_code",
}

DARKER_CONSTS = {
    "داركير_إعداد_TYPE_تشيكينج": "darker.config.TYPE_CHECKING",
    "داركير_إعداد_اوتبوت_نمط_DIFF": "darker.config.OutputMode.DIFF",
    "داركير_إعداد_اوتبوت_نمط_كونتينت": "darker.config.OutputMode.CONTENT",
    "داركير_إعداد_اوتبوت_نمط_نوثينج": "darker.config.OutputMode.NOTHING",
    "داركير_جيت_ديفنول": "darker.git.DEVNULL",
    "داركير_جيت_وركتري": "darker.git.WORKTREE",
    "داركير_فورماتيرس_ENTRY_POINT_GROUP": "darker.formatters.ENTRY_POINT_GROUP",
    "داركير_فورماتيرس_أساس_فورماتير_TYPE_تشيكينج": "darker.formatters.base_formatter.TYPE_CHECKING",
    "داركير_فورماتيرس_بلاك_فورماتير_TYPE_تشيكينج": "darker.formatters.black_formatter.TYPE_CHECKING",
    "داركير_فورماتيرس_بيوبجراد_فورماتير_TYPE_تشيكينج": "darker.formatters.pyupgrade_formatter.TYPE_CHECKING",
    "داركير_فورماتيرس_روف_فورماتير_PIPE": "darker.formatters.ruff_formatter.PIPE",
    "داركير_فورماتيرس_روف_فورماتير_TYPE_بريفيكس": "darker.formatters.ruff_formatter.TYPE_PREFIX",
    "داركير_فورماتيرس_روف_فورماتير_TYPE_تشيكينج": "darker.formatters.ruff_formatter.TYPE_CHECKING",
    "داركير_فورماتيرس_روف_فورماتير_VER_بريفيكس": "darker.formatters.ruff_formatter.VER_PREFIX",
    "داركير_فورماتيرس_فورماتير_إعداد_TYPE_تشيكينج": "darker.formatters.formatter_config.TYPE_CHECKING",
    "داركير_فورماتيرس_لاشيء_فورماتير_TYPE_تشيكينج": "darker.formatters.none_formatter.TYPE_CHECKING",
    "داركير_فيريفيكاتيون_TYPE_تشيكينج": "darker.verification.TYPE_CHECKING",
    "داركير_فيليس_TYPE_تشيكينج": "darker.files.TYPE_CHECKING",
    "داركير_مولتيلين_سترينجس_MAX_LINES_IN_FILE": "darker.multiline_strings.MAX_LINES_IN_FILE",
    "داركير_مولتيلين_سترينجس_فسترينج_END": "darker.multiline_strings.FSTRING_END",
    "داركير_مولتيلين_سترينجس_فسترينج_START": "darker.multiline_strings.FSTRING_START",
    "داركير_مولتيلين_سترينجس_نص": "darker.multiline_strings.STRING",
    "داركير_هيلب_CHECK": "darker.help.CHECK",
    "داركير_هيلب_COLOR": "darker.help.COLOR",
    "داركير_هيلب_DIFF": "darker.help.DIFF",
    "داركير_هيلب_FLYNT": "darker.help.FLYNT",
    "داركير_هيلب_ISORT": "darker.help.ISORT",
    "داركير_هيلب_LINE_طول": "darker.help.LINE_LENGTH",
    "داركير_هيلب_LINT": "darker.help.LINT",
    "داركير_هيلب_NO_COLOR": "darker.help.NO_COLOR",
    "داركير_هيلب_NO_SKIP_نص_نورماليزاتيون": "darker.help.NO_SKIP_STRING_NORMALIZATION",
    "داركير_هيلب_QUIET": "darker.help.QUIET",
    "داركير_هيلب_SKIP_MAGIC_تريلينج_COMMA": "darker.help.SKIP_MAGIC_TRAILING_COMMA",
    "داركير_هيلب_SKIP_نص_نورماليزاتيون": "darker.help.SKIP_STRING_NORMALIZATION",
    "داركير_هيلب_SRC": "darker.help.SRC",
    "داركير_هيلب_STDIN_فيلينام": "darker.help.STDIN_FILENAME",
    "داركير_هيلب_بريفيو": "darker.help.PREVIEW",
    "داركير_هيلب_تارجيت_فيرسيون": "darker.help.TARGET_VERSION",
    "داركير_هيلب_ديسكريبتيون": "darker.help.DESCRIPTION",
    "داركير_هيلب_ريفيسيون": "darker.help.REVISION",
    "داركير_هيلب_ستداوت": "darker.help.STDOUT",
    "داركير_هيلب_فورماتير": "darker.help.FORMATTER",
    "داركير_هيلب_فيربوس": "darker.help.VERBOSE",
    "داركير_هيلب_فيرسيون": "darker.help.VERSION",
    "داركير_هيلب_لينتينج_GUIDE": "darker.help.LINTING_GUIDE",
    "داركير_هيلب_وركيرس": "darker.help.WORKERS",
}

IMPORT_MODULES = ['darker', 'darker.chooser', 'darker.command_line', 'darker.concurrency', 'darker.config', 'darker.configuration.target_version', 'darker.diff', 'darker.exceptions', 'darker.files', 'darker.formatters', 'darker.formatters.base_formatter', 'darker.formatters.black_formatter', 'darker.formatters.formatter_config', 'darker.formatters.none_formatter', 'darker.formatters.pyupgrade_config', 'darker.formatters.pyupgrade_formatter', 'darker.formatters.ruff_formatter', 'darker.fstring', 'darker.git', 'darker.help', 'darker.import_sorting', 'darker.multiline_strings', 'darker.terminal', 'darker.utils', 'darker.verification']
IMPORT_CHECK = r"(?<![\w.])(?:darker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DARKER_HELP = [
    "# darker - مكتبة darker للغة APL",
]

_DARKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _darker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DARKER_CONSTS:
        return DARKER_CONSTS[word]
    if word in DARKER_FUNCS:
        return DARKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DARKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DARKER_TOKEN.sub(_darker_replace, text)
