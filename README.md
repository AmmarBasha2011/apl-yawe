# مكتبة yawe للغة APL

مكتبة workflow_engine للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `workflow_engine`.

## التثبيت

```
عمار مكتبة تحميل yawe
```

أو من داخل مشروعك:

```apl
استورد workflow_engine
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `workflow_engine`، فلازم تكون متسطبة:

```
pip install yawe
```

## الكلمات اللي بتضيفها

**64 عنصراً عربياً** (الدوال: 61، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وركفلو_ينجين_تاسكس_أساس_تاسك` | `workflow_engine.tasks.base.Task` | دالة |
| `وركفلو_ينجين_تاسكس_أساس_تاسك_جلب_بارام` | `workflow_engine.tasks.base.Task.get_param` | دالة |
| `وركفلو_ينجين_تاسكس_أساس_تاسك_جلب_كونتيكست_بيانات` | `workflow_engine.tasks.base.Task.get_context_data` | دالة |
| `وركفلو_ينجين_تاسكس_أساس_تاسك_ضبط_كونتيكست_بيانات` | `workflow_engine.tasks.base.Task.set_context_data` | دالة |
| `وركفلو_ينجين_تاسكس_أساس_تاسك_يكسبورت_كونتيكست` | `workflow_engine.tasks.base.Task.export_context` | دالة |
| `وركفلو_ينجين_تاسكس_أساس_تاسك_يكسيكوت` | `workflow_engine.tasks.base.Task.execute` | دالة |
| `وركفلو_ينجين_تاسكس_فاكتوري_تاسك_فاكتوري` | `workflow_engine.tasks.factory.TaskFactory` | دالة |
| `وركفلو_ينجين_تاسكس_فاكتوري_تاسك_فاكتوري_إنشاء` | `workflow_engine.tasks.factory.TaskFactory.create` | دالة |
| `وركفلو_ينجين_تاسكس_فاكتوري_تاسك_فاكتوري_ريجيستير` | `workflow_engine.tasks.factory.TaskFactory.register` | دالة |
| `وركفلو_ينجين_تاسكس_فاكتوري_تاسك_فاكتوري_قائمة_أنواع` | `workflow_engine.tasks.factory.TaskFactory.list_types` | دالة |
| `وركفلو_ينجين_تاسكس_كوماند_تاسك_كوماند_تاسك` | `workflow_engine.tasks.command_task.CommandTask` | دالة |
| `وركفلو_ينجين_تاسكس_كوماند_تاسك_كوماند_تاسك_يكسيكوت` | `workflow_engine.tasks.command_task.CommandTask.execute` | دالة |
| `وركفلو_ينجين_تاسكس_ملف_انسخ_تاسك_ملف_انسخ_تاسك` | `workflow_engine.tasks.file_copy_task.FileCopyTask` | دالة |
| `وركفلو_ينجين_تاسكس_ملف_انسخ_تاسك_ملف_انسخ_تاسك_يكسبورت_كونتيكست` | `workflow_engine.tasks.file_copy_task.FileCopyTask.export_context` | دالة |
| `وركفلو_ينجين_تاسكس_ملف_انسخ_تاسك_ملف_انسخ_تاسك_يكسيكوت` | `workflow_engine.tasks.file_copy_task.FileCopyTask.execute` | دالة |
| `وركفلو_ينجين_تاسكس_نوتيفيكاتيون_تاسك_نوتيفيكاتيون_تاسك` | `workflow_engine.tasks.notification_task.NotificationTask` | دالة |
| `وركفلو_ينجين_تاسكس_نوتيفيكاتيون_تاسك_نوتيفيكاتيون_تاسك_يكسيكوت` | `workflow_engine.tasks.notification_task.NotificationTask.execute` | دالة |
| `وركفلو_ينجين_كلي_مين` | `workflow_engine.cli.main` | دالة |
| `وركفلو_ينجين_كور_إعداد_إعداد` | `workflow_engine.core.config.Config` | دالة |
| `وركفلو_ينجين_كور_إعداد_إعداد_جلب` | `workflow_engine.core.config.Config.get` | دالة |
| `وركفلو_ينجين_كور_إعداد_إعداد_جلب_سيكتيون` | `workflow_engine.core.config.Config.get_section` | دالة |
| `وركفلو_ينجين_كور_إعداد_إعداد_جلب_كل` | `workflow_engine.core.config.Config.get_all` | دالة |
| `وركفلو_ينجين_كور_إعداد_إعداد_حمّل` | `workflow_engine.core.config.Config.load` | دالة |
| `وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير` | `workflow_engine.core.state_manager.WorkflowStateManager` | دالة |
| `وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_إنشاء_حالة` | `workflow_engine.core.state_manager.WorkflowStateManager.create_state` | دالة |
| `وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_اكوير_قفل` | `workflow_engine.core.state_manager.WorkflowStateManager.acquire_lock` | دالة |
| `وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_حمّل_لاتيست_فيليد_حالة` | `workflow_engine.core.state_manager.WorkflowStateManager.load_latest_failed_state` | دالة |
| `وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_ريليس_قفل` | `workflow_engine.core.state_manager.WorkflowStateManager.release_lock` | دالة |
| `وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_ساف_حالة` | `workflow_engine.core.state_manager.WorkflowStateManager.save_state` | دالة |
| `وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_فاليدات_حالة` | `workflow_engine.core.state_manager.WorkflowStateManager.validate_state` | دالة |
| `وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_كالكولات_إعداد_هاش` | `workflow_engine.core.state_manager.WorkflowStateManager.calculate_config_hash` | دالة |
| `وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_كلينوب_ولد_ستاتيس` | `workflow_engine.core.state_manager.WorkflowStateManager.cleanup_old_states` | دالة |
| `وركفلو_ينجين_كور_لوجير_لوجير` | `workflow_engine.core.logger.Logger` | دالة |
| `وركفلو_ينجين_كور_لوجير_لوجير_استثناء` | `workflow_engine.core.logger.Logger.exception` | دالة |
| `وركفلو_ينجين_كور_لوجير_لوجير_جلب_سجل_ملف` | `workflow_engine.core.logger.Logger.get_log_file` | دالة |
| `وركفلو_ينجين_كور_لوجير_لوجير_خطأ` | `workflow_engine.core.logger.Logger.error` | دالة |
| `وركفلو_ينجين_كور_لوجير_لوجير_ديبوج` | `workflow_engine.core.logger.Logger.debug` | دالة |
| `وركفلو_ينجين_كور_لوجير_لوجير_سجل` | `workflow_engine.core.logger.Logger.log` | دالة |
| `وركفلو_ينجين_كور_لوجير_لوجير_ضبط_ليفيل` | `workflow_engine.core.logger.Logger.set_level` | دالة |
| `وركفلو_ينجين_كور_لوجير_لوجير_كريتيكال` | `workflow_engine.core.logger.Logger.critical` | دالة |
| `وركفلو_ينجين_كور_لوجير_لوجير_معلومات` | `workflow_engine.core.logger.Logger.info` | دالة |
| `وركفلو_ينجين_كور_لوجير_لوجير_وارنينج` | `workflow_engine.core.logger.Logger.warning` | دالة |
| `وركفلو_ينجين_كور_وركفلو_وركفلو_ينجين` | `workflow_engine.core.workflow.WorkflowEngine` | دالة |
| `وركفلو_ينجين_كور_وركفلو_وركفلو_ينجين_شغّل` | `workflow_engine.core.workflow.WorkflowEngine.run` | دالة |
| `وركفلو_ينجين_وتيلس_ترانسفير_ملف_ترانسفير` | `workflow_engine.utils.transfer.FileTransfer` | دالة |
| `وركفلو_ينجين_وتيلس_ترانسفير_ملف_ترانسفير_انسخ_إلى_ريموت` | `workflow_engine.utils.transfer.FileTransfer.copy_to_remote` | دالة |
| `وركفلو_ينجين_وتيلس_ترانسفير_ملف_ترانسفير_انسخ_فروم_ريموت` | `workflow_engine.utils.transfer.FileTransfer.copy_from_remote` | دالة |
| `وركفلو_ينجين_وتيلس_ترانسفير_ملف_ترانسفير_باكوب_ريموت_ديريكتوري` | `workflow_engine.utils.transfer.FileTransfer.backup_remote_directory` | دالة |
| `وركفلو_ينجين_وتيلس_ترانسفير_ملف_ترانسفير_تزامن_ديريكتوري` | `workflow_engine.utils.transfer.FileTransfer.sync_directory` | دالة |
| `وركفلو_ينجين_وتيلس_نوتيفير_نوتيفير` | `workflow_engine.utils.notifier.Notifier` | دالة |
| `وركفلو_ينجين_وتيلس_نوتيفير_نوتيفير_سيند_سوكسيس` | `workflow_engine.utils.notifier.Notifier.send_success` | دالة |
| `وركفلو_ينجين_وتيلس_نوتيفير_نوتيفير_سيند_فيلور` | `workflow_engine.utils.notifier.Notifier.send_failure` | دالة |
| `وركفلو_ينجين_وتيلس_نوتيفير_نوتيفير_سيند_نوتيفيكاتيون` | `workflow_engine.utils.notifier.Notifier.send_notification` | دالة |
| `وركفلو_ينجين_وتيلس_نوتيفير_نوتيفير_سيند_وارنينج` | `workflow_engine.utils.notifier.Notifier.send_warning` | دالة |
| `وركفلو_ينجين_وتيلس_نوتيفير_نوتيفير_ضبط_ابي_ورل` | `workflow_engine.utils.notifier.Notifier.set_api_url` | دالة |
| `وركفلو_ينجين_وتيلس_يكسيكوتور_SSH_يكسيكوتور` | `workflow_engine.utils.executor.SSHExecutor` | دالة |
| `وركفلو_ينجين_وتيلس_يكسيكوتور_SSH_يكسيكوتور_تشيك_كونيكتيون` | `workflow_engine.utils.executor.SSHExecutor.check_connection` | دالة |
| `وركفلو_ينجين_وتيلس_يكسيكوتور_SSH_يكسيكوتور_جلب_ريموت_ملف_كونتينت` | `workflow_engine.utils.executor.SSHExecutor.get_remote_file_content` | دالة |
| `وركفلو_ينجين_وتيلس_يكسيكوتور_SSH_يكسيكوتور_يكسيكوت_سكريبت` | `workflow_engine.utils.executor.SSHExecutor.execute_script` | دالة |
| `وركفلو_ينجين_وتيلس_يكسيكوتور_SSH_يكسيكوتور_يكسيكوت_كوماند` | `workflow_engine.utils.executor.SSHExecutor.execute_command` | دالة |
| `وركفلو_ينجين_وتيلس_يكسيكوتور_SSH_يكسيكوتور_يكسيكوت_ويث_إعادة_محاولة` | `workflow_engine.utils.executor.SSHExecutor.execute_with_retry` | دالة |
| `وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_LOCK_FILE` | `workflow_engine.core.state_manager.WorkflowStateManager.LOCK_FILE` | ثابت |
| `وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_STATE_DIR` | `workflow_engine.core.state_manager.WorkflowStateManager.STATE_DIR` | ثابت |
| `وركفلو_ينجين_كور_حالة_ماناجير_وركفلو_حالة_ماناجير_STATE_فيرسيون` | `workflow_engine.core.state_manager.WorkflowStateManager.STATE_VERSION` | ثابت |
