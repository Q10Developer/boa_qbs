# Copyright (c) 2026, Astha and contributors
# For license information, please see license.txt

import frappe
import importlib
from frappe.model.document import Document


class ExecutionTask(Document):

    def on_update(self):

        frappe.msgprint(
            "Execution Task Triggered"
        )

        if self.execution_plan:

            module = importlib.import_module(
                "boa_qbs.ai_intelligence_layer_gemini_ai.doctype.ai_execution_monitor.ai_execution_monitor"
            )

            analyze_execution_plan = getattr(
                module,
                "analyze_execution_plan"
            )

            analyze_execution_plan(
                self.execution_plan
            )