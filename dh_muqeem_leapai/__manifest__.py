# Copyright 2026 LeapAI (https://leapai.ai)
# License OPL-1 (https://www.odoo.com/documentation/master/legal/licenses.html).
{
    "name": "Muqeem Integration by leapai.ai",
    "version": "20.0.2.3.3",
    "summary": "Exit re-entry, final exit, iqama, passport and Muqeem reports from Odoo HR",
    "description": """
Muqeem Integration by leapai.ai

Run Muqeem (Saudi Jawazat) exit re-entry, final exit, iqama, passport and reporting
services directly from Odoo HR — one click from the employee file, with manager
approval, a full audit trail and built-in personal-data retention.

Requires a LeapAI gateway activation key and a dedicated Muqeem user created by your
establishment for the integration.

Contact & Support
King Abdulaziz Branch Road, Riyadh, Saudi Arabia
Email: sales@leapai.ai | Phone: +966 53 553 3627 | Website: https://leapai.ai
Developer: Abdulkaraim Osman - Tech Manager | Backend Engineer | DevOps Engineer at
Bab International Corp For Specialized Services
LinkedIn: linkedin.com/in/abdulkaraim-o-385b7a110
""",
    "author": "LeapAI",
    "maintainer": "LeapAI",
    "website": "https://leapai.ai",
    "category": "Human Resources",
    "license": "OPL-1",
    "depends": ["hr", "mail"],
    "external_dependencies": {"python": ["requests"]},
    "data": [
        "security/muqeem_security.xml",
        "security/ir.access.csv",
        "data/ir_sequence_data.xml",
        "data/ir_cron_data.xml",
        "views/muqeem_request_views.xml",
        "views/muqeem_lookup_views.xml",
        "views/hr_employee_views.xml",
        "views/res_config_settings_views.xml",
        "views/muqeem_menus.xml",
    ],
    "demo": [
        "demo/muqeem_demo.xml",
    ],
    "images": ["static/description/screen_employee_tab.png", "static/description/screen_requests_list.png",
               "static/description/screen_request_done.png", "static/description/screen_settings.png"],
    "installable": True,
    "application": True,
}
