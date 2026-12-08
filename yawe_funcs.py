"""مولّد تلقائياً — مكتبة yawe لـ APL.

مكتبة workflow_engine للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية workflow_engine، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAWE_FUNCS = {
    "وركفلو_ينجين_تاسكس_أساس_تاسك": "workflow_engine.tasks.base.Task",
    "وركفلو_ينجين_تاسكس_أساس_تاسك_جلب_بارام": "workflow_engine.tasks.base.Task.get_param",
    "وركفلو_ينجين_تاسكس_أساس_تاسك_جلب_كونتيكست_بيانات": "workflow_engine.tasks.base.Task.get_context_data",
    "وركفلو_ينجين_تاسكس_أساس_تاسك_ضبط_كونتيكست_بيانات": "workflow_engine.tasks.base.Task.set_context_data",
    "وركفلو_ينجين_تاسكس_أساس_تاسك_يكسبورت_كونتيكست": "workflow_engine.tasks.base.Task.export_context",
    "وركفلو_ينجين_تاسكس_أساس_تاسك_يكسيكوت": "workflow_engine.tasks.base.Task.execute",
    "وركفلو_ينجين_تاسكس_فاكتوري_تاسك_فاكتوري": "workflow_engine.tasks.factory.TaskFactory",
    "وركفلو_ينجين_تاسكس_فاكتوري_تاسك_فاكتوري_إنشاء": "workflow_engine.tasks.factory.TaskFactory.create",
    "وركفلو_ينجين_تاسكس_فاكتوري_تاسك_فاكتوري_ريجيستير": "workflow_engine.tasks.factory.TaskFactory.register",
    "وركفلو_ينجين_تاسكس_فاكتوري_تاسك_فاكتوري_قائمة_أنواع": "workflow_engine.tasks.factory.TaskFactory.list_types",
    "وركفلو_ينجين_تاسكس_كوماند_تاسك_كوماند_تاسك": "workflow_engine.tasks.command_task.CommandTask",
    "وركفلو_ينجين_تاسكس_كوماند_تاسك_كوماند_تاسك_يكسيكوت": "workflow_engine.tasks.command_task.CommandTask.execute",
    "وركفلو_ينجين_تاسكس_ملف_انسخ_تاسك_ملف_انسخ_تاسك": "workflow_engine.tasks.file_copy_task.FileCopyTask",
    "وركفلو_ينجين_تاسكس_ملف_انسخ_تاسك_ملف_انسخ_تاسك_يكسبورت_كونتيكست": "workflow_engine.tasks.file_copy_task.FileCopyTask.export_context",
    "وركفلو_ينجين_تاسكس_ملف_انسخ_تاسك_ملف_انسخ_تاسك_يكسيكوت": "workflow_engine.tasks.file_copy_task.FileCopyTask.execute",
    "وركفلو_ينجين_تاسكس_نوتيفيكاتيون_تاسك_نوتيفيكاتيون_تاسك": "workflow_engine.tasks.notification_task.NotificationTask",
    "وركفلو_ينجين_تاسكس_نوتيفيكاتيون_تاسك_نوتيفيكاتيون_تاسك_يكسيكوت": "workflow_engine.tasks.notification_task.NotificationTask.execute",
    "وركفلو_ينجين_كلي_مين": "workflow_engine.cli.main",
    "وركفلو_ينجين_كور_إعداد_إعداد": "workflow_engine.core.config.Config",
    "وركفلو_ينجين_كور_إعداد_إعداد_جلب": "workflow_engine.core.config.Config.get",
    "وركفلو_ينجين_كور_إعداد_إعداد_جلب_سيكتيون": "workflow_engine.core.config.Config.get_section",
    "وركفلو_ينجين_كور_إعداد_إعداد_جلب_كل": "workflow_engine.core.config.Config.get_all",
    "وركفلو_ينجين_كور_إعداد_إعداد_حمّل": "workflow_engine.core.config.Config.load",
    "وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير": "workflow_engine.core.state_manager.WorkflowStateManager",
    "وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_إنشاء_حالة": "workflow_engine.core.state_manager.WorkflowStateManager.create_state",
    "وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_اكوير_قفل": "workflow_engine.core.state_manager.WorkflowStateManager.acquire_lock",
    "وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_حمّل_لاتيست_فيليد_حالة": "workflow_engine.core.state_manager.WorkflowStateManager.load_latest_failed_state",
    "وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_ريليس_قفل": "workflow_engine.core.state_manager.WorkflowStateManager.release_lock",
    "وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_ساف_حالة": "workflow_engine.core.state_manager.WorkflowStateManager.save_state",
    "وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_فاليدات_حالة": "workflow_engine.core.state_manager.WorkflowStateManager.validate_state",
    "وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_كالكولات_إعداد_هاش": "workflow_engine.core.state_manager.WorkflowStateManager.calculate_config_hash",
    "وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_كلينوب_ولد_ستاتيس": "workflow_engine.core.state_manager.WorkflowStateManager.cleanup_old_states",
    "وركفلو_ينجين_كور_لوجير_لوجير": "workflow_engine.core.logger.Logger",
    "وركفلو_ينجين_كور_لوجير_لوجير_استثناء": "workflow_engine.core.logger.Logger.exception",
    "وركفلو_ينجين_كور_لوجير_لوجير_جلب_سجل_ملف": "workflow_engine.core.logger.Logger.get_log_file",
    "وركفلو_ينجين_كور_لوجير_لوجير_خطأ": "workflow_engine.core.logger.Logger.error",
    "وركفلو_ينجين_كور_لوجير_لوجير_ديبوج": "workflow_engine.core.logger.Logger.debug",
    "وركفلو_ينجين_كور_لوجير_لوجير_سجل": "workflow_engine.core.logger.Logger.log",
    "وركفلو_ينجين_كور_لوجير_لوجير_ضبط_ليفيل": "workflow_engine.core.logger.Logger.set_level",
    "وركفلو_ينجين_كور_لوجير_لوجير_كريتيكال": "workflow_engine.core.logger.Logger.critical",
    "وركفلو_ينجين_كور_لوجير_لوجير_معلومات": "workflow_engine.core.logger.Logger.info",
    "وركفلو_ينجين_كور_لوجير_لوجير_وارنينج": "workflow_engine.core.logger.Logger.warning",
    "وركفلو_ينجين_كور_وركفلو_وركفلو_ينجين": "workflow_engine.core.workflow.WorkflowEngine",
    "وركفلو_ينجين_كور_وركفلو_وركفلو_ينجين_شغّل": "workflow_engine.core.workflow.WorkflowEngine.run",
    "وركفلو_ينجين_وتيلس_ترانسفير_ملف_ترانسفير": "workflow_engine.utils.transfer.FileTransfer",
    "وركفلو_ينجين_وتيلس_ترانسفير_ملف_ترانسفير_انسخ_إلى_ريموت": "workflow_engine.utils.transfer.FileTransfer.copy_to_remote",
    "وركفلو_ينجين_وتيلس_ترانسفير_ملف_ترانسفير_انسخ_فروم_ريموت": "workflow_engine.utils.transfer.FileTransfer.copy_from_remote",
    "وركفلو_ينجين_وتيلس_ترانسفير_ملف_ترانسفير_باكوب_ريموت_ديريكتوري": "workflow_engine.utils.transfer.FileTransfer.backup_remote_directory",
    "وركفلو_ينجين_وتيلس_ترانسفير_ملف_ترانسفير_تزامن_ديريكتوري": "workflow_engine.utils.transfer.FileTransfer.sync_directory",
    "وركفلو_ينجين_وتيلس_نوتيفير_نوتيفير": "workflow_engine.utils.notifier.Notifier",
    "وركفلو_ينجين_وتيلس_نوتيفير_نوتيفير_سيند_سوكسيس": "workflow_engine.utils.notifier.Notifier.send_success",
    "وركفلو_ينجين_وتيلس_نوتيفير_نوتيفير_سيند_فيلور": "workflow_engine.utils.notifier.Notifier.send_failure",
    "وركفلو_ينجين_وتيلس_نوتيفير_نوتيفير_سيند_نوتيفيكاتيون": "workflow_engine.utils.notifier.Notifier.send_notification",
    "وركفلو_ينجين_وتيلس_نوتيفير_نوتيفير_سيند_وارنينج": "workflow_engine.utils.notifier.Notifier.send_warning",
    "وركفلو_ينجين_وتيلس_نوتيفير_نوتيفير_ضبط_ابي_ورل": "workflow_engine.utils.notifier.Notifier.set_api_url",
    "وركفلو_ينجين_وتيلس_يكسيكوتور_SSH_يكسيكوتور": "workflow_engine.utils.executor.SSHExecutor",
    "وركفلو_ينجين_وتيلس_يكسيكوتور_SSH_يكسيكوتور_تشيك_كونيكتيون": "workflow_engine.utils.executor.SSHExecutor.check_connection",
    "وركفلو_ينجين_وتيلس_يكسيكوتور_SSH_يكسيكوتور_جلب_ريموت_ملف_كونتينت": "workflow_engine.utils.executor.SSHExecutor.get_remote_file_content",
    "وركفلو_ينجين_وتيلس_يكسيكوتور_SSH_يكسيكوتور_يكسيكوت_سكريبت": "workflow_engine.utils.executor.SSHExecutor.execute_script",
    "وركفلو_ينجين_وتيلس_يكسيكوتور_SSH_يكسيكوتور_يكسيكوت_كوماند": "workflow_engine.utils.executor.SSHExecutor.execute_command",
    "وركفلو_ينجين_وتيلس_يكسيكوتور_SSH_يكسيكوتور_يكسيكوت_ويث_إعادة_محاولة": "workflow_engine.utils.executor.SSHExecutor.execute_with_retry",
}

YAWE_CONSTS = {
    "وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_LOCK_FILE": "workflow_engine.core.state_manager.WorkflowStateManager.LOCK_FILE",
    "وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_STATE_DIR": "workflow_engine.core.state_manager.WorkflowStateManager.STATE_DIR",
    "وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_STATE_فيرسيون": "workflow_engine.core.state_manager.WorkflowStateManager.STATE_VERSION",
}

IMPORT_MODULES = ['workflow_engine', 'workflow_engine.cli', 'workflow_engine.core.config', 'workflow_engine.core.logger', 'workflow_engine.core.state_manager', 'workflow_engine.core.workflow', 'workflow_engine.tasks.base', 'workflow_engine.tasks.command_task', 'workflow_engine.tasks.factory', 'workflow_engine.tasks.file_copy_task', 'workflow_engine.tasks.notification_task', 'workflow_engine.utils.executor', 'workflow_engine.utils.notifier', 'workflow_engine.utils.transfer']
IMPORT_CHECK = r"(?<![\w.])(?:workflow_engine)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAWE_HELP = [
    "# yawe - مكتبة workflow_engine للغة APL",
]

_YAWE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yawe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAWE_CONSTS:
        return YAWE_CONSTS[word]
    if word in YAWE_FUNCS:
        return YAWE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAWE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAWE_TOKEN.sub(_yawe_replace, text)
