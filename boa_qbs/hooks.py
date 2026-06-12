app_name = "boa_qbs"
app_title = "Business Ochestration App"
app_publisher = "Astha"
app_description = "Business Ochestration App"
app_email = "astha@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "boa_qbs",
# 		"logo": "/assets/boa_qbs/logo.png",
# 		"title": "Business Ochestration App",
# 		"route": "/boa_qbs",
# 		"has_permission": "boa_qbs.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/boa_qbs/css/boa_qbs.css"
# app_include_js = "/assets/boa_qbs/js/boa_qbs.js"

# include js, css files in header of web template
# web_include_css = "/assets/boa_qbs/css/boa_qbs.css"
# web_include_js = "/assets/boa_qbs/js/boa_qbs.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "boa_qbs/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "boa_qbs/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "boa_qbs.utils.jinja_methods",
# 	"filters": "boa_qbs.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "boa_qbs.install.before_install"
# after_install = "boa_qbs.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "boa_qbs.uninstall.before_uninstall"
# after_uninstall = "boa_qbs.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "boa_qbs.utils.before_app_install"
# after_app_install = "boa_qbs.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "boa_qbs.utils.before_app_uninstall"
# after_app_uninstall = "boa_qbs.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "boa_qbs.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"boa_qbs.tasks.all"
# 	],
# 	"daily": [
# 		"boa_qbs.tasks.daily"
# 	],
# 	"hourly": [
# 		"boa_qbs.tasks.hourly"
# 	],
# 	"weekly": [
# 		"boa_qbs.tasks.weekly"
# 	],
# 	"monthly": [
# 		"boa_qbs.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "boa_qbs.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "boa_qbs.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "boa_qbs.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "boa_qbs.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["boa_qbs.utils.before_request"]
# after_request = ["boa_qbs.utils.after_request"]

# Job Events
# ----------
# before_job = ["boa_qbs.utils.before_job"]
# after_job = ["boa_qbs.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"boa_qbs.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []


scheduler_events = {
    "daily": [
        "boa_qbs.ai_intelligence_layer_gemini_ai.doctype.ai_execution_monitor.ai_execution_monitor.run_execution_monitor_scheduler"
    ]
}