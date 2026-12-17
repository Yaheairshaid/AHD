-- بنك ضع دائرة: روابط يشاركها الطلاب وبتنراجع قبل النشر (طُبّق كـ migration: mcq_bank_shared_links)
-- جداول: shared_links (url, title, branch, subject, kind, year, status), link_reports (3 بلاغات = إخفاء)
-- RLS: القراءة للمنشور أو لصاحبه، الإدخال pending فقط، حد ٥ روابط باليوم، رابط فريد
-- دوال الأدمن: admin_pending_links(), admin_set_link_status(lid, st)
-- مهم: GRANT صريح لـ authenticated و service_role (المشاريع الجديدة ما بتمنحها تلقائياً)

-- نقاط الإنجاز: عمود points بجدول weekly_stats + دالة points_leaderboard() (migration: points_leaderboard)

-- إشعارات التذكير: push_subs + push_config + push_save/push_off + cron كل ٥ دقائق + دالة push (migration: push_notifications)
