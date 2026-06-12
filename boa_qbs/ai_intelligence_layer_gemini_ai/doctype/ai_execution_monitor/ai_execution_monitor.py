# Copyright (c) 2026, Astha and contributors

import frappe
import google.generativeai as genai
import re
import json

from frappe.model.document import Document
from frappe.utils import today


class AIExecutionMonitor(Document):
    pass


def analyze_execution_plan(execution_plan):

    try:

        if not execution_plan:
            return


        frappe.msgprint(
            f"AI analyzing {execution_plan}"
        )


        tasks = frappe.get_all(

            "Execution Task",

            filters={
                "execution_plan":
                execution_plan
            },

            fields=[
                "task_title",
                "status",
                "completion_",
                "priority",
                "due_date",
                "task_notes"
            ]
        )


        if not tasks:

            frappe.msgprint(
                "No tasks found"
            )

            return


        task_summary = ""


        for t in tasks:

            task_summary += f"""

Task Title:
{t.task_title}

Status:
{t.status}

Completion:
{t.completion_}

Priority:
{t.priority}

Due Date:
{t.due_date}

Notes:
{t.task_notes}

---------------------
"""


        # FETCH EXECUTION PLAN

        plan_doc = frappe.get_doc(
            "Execution Plan",
            execution_plan
        )


        # FETCH STRATEGIC INITIATIVE

        initiative_doc = frappe.get_doc(
            "Strategic Initiative",
            plan_doc.strategic_initiative
        )


        # FETCH STRATEGIC THEME

        theme_doc = frappe.get_doc(
            "Strategic Theme",
            initiative_doc.strategic_theme
        )


        industry = theme_doc.industry
        business_stage = theme_doc.business_stage


        # CONTEXT DATA

        context_data = {

            "execution_plan":
            execution_plan,

            "strategic_initiative":
            initiative_doc.name,

            "strategic_theme":
            theme_doc.name,

            "industry":
            industry,

            "business_stage":
            business_stage,

            "task_count":
            len(tasks),

            "tasks":[

                {

                    "task_title":
                    t.task_title,

                    "status":
                    t.status,

                    "completion":
                    t.completion_,

                    "priority":
                    t.priority,

                    "due_date":
                    str(t.due_date),

                    "notes":
                    t.task_notes

                }

                for t in tasks
            ]
        }


        # CREATE SNAPSHOT

        snapshot = frappe.new_doc(
            "AI Context Snapshot"
        )


        snapshot.snapshot_title = (
            f"Execution-Review-{execution_plan}"
        )


        snapshot.context_type = (
            "Execution Review"
        )


        snapshot.reference_doctype = (
            "Execution Plan"
        )


        snapshot.reference_name = (
            execution_plan
        )


        snapshot.industry = industry

        snapshot.business_stage = business_stage


        snapshot.company_context_json = (
            json.dumps(
                context_data,
                indent=4
            )
        )


        snapshot.prompt_template_version = "v1"


        snapshot.triggered_by = (
            frappe.session.user
        )


        snapshot.trigger_datetime = (
            frappe.utils.now_datetime()
        )


        snapshot.gemini_model_used = (
            "gemini-2.5-flash"
        )


        snapshot.status = (
            "Response Received"
        )


        snapshot.insert(
            ignore_permissions=True
        )


        # GEMINI API

        api_key = frappe.conf.get(
            "gemini_api_key"
        )


        if not api_key:

            frappe.throw(
                "Gemini API key missing"
            )


        genai.configure(
            api_key=api_key
        )


        model = genai.GenerativeModel(
            "models/gemini-2.5-flash"
        )


        prompt = f"""
You are an AI execution monitoring expert.

Analyze task progress and calculate ALL scores.

Execution Plan:
{execution_plan}

Industry:
{industry}

Business Stage:
{business_stage}

Task Details:
{task_summary}

Rules:

1. Always provide numeric values for ALL scores
2. Never leave any score blank
3. Use estimates if data missing
4. Delay risk based on completion and due date
5. Dependency risk based on blocked tasks and sequencing
6. Resource risk based on workload and priority
7. Budget risk based on execution complexity
8. Scores must be between 0-100
9. Use bullet points only
10. Never use *
11. Overall Health values:
Green
Amber
Red

Return EXACTLY:


Delay Risk Score: number

Dependency Risk Score: number

Resource Risk Score: number

Budget Risk Score: number


Overall Health:
Green/Amber/Red


Suggested Intervention:

• point

• point

• point


Suggested Expert Consultation:

Project Manager,Resource Manager
"""


        response = model.generate_content(
            prompt
        )


        ai_text = (
            response.text.strip()
        )


        frappe.log_error(

            title="Gemini Response",

            message=ai_text
        )


        # SMART SCORE EXTRACTION

        def extract_score(label, text):

            patterns = [

                rf"{label}\s*[:\-]?\s*(\d+(?:\.\d+)?)",

                rf"{label}\s*[:\-]?\s*(\d+(?:\.\d+)?)\/100",

                rf"{label}.*?(\d+(?:\.\d+)?)"
            ]


            for pattern in patterns:

                match = re.search(

                    pattern,

                    text,

                    re.IGNORECASE | re.DOTALL
                )

                if match:

                    return float(match.group(1))


            return 0


        delay_risk = extract_score(
            "Delay Risk Score",
            ai_text
        )


        dependency_risk = extract_score(
            "Dependency Risk Score",
            ai_text
        )


        resource_risk = extract_score(
            "Resource Risk Score",
            ai_text
        )


        budget_risk = extract_score(
            "Budget Risk Score",
            ai_text
        )


        # HEALTH

        health_match = re.search(

            r"Overall\s*Health\s*[:\-]?\s*(Green|Amber|Red)",

            ai_text,

            re.IGNORECASE
        )


        health = "Amber"


        if health_match:

            health = (
                health_match.group(1)
                .capitalize()
            )


        # INTERVENTION

        intervention_match = re.search(

            r"Suggested\s*Intervention\s*:(.*?)Suggested\s*Expert\s*Consultation\s*:",

            ai_text,

            re.DOTALL | re.IGNORECASE
        )


        intervention = ""


        if intervention_match:

            raw_intervention = (
                intervention_match.group(1)
                .strip()
            )

            cleaned_lines = []


            for line in raw_intervention.split("\n"):

                line = line.strip()

                if line:

                    line = re.sub(

                        r"^[\-\•\*\d\.\s]+",

                        "",

                        line
                    )

                    cleaned_lines.append(
                        f"• {line}"
                    )


            intervention = "\n\n".join(
                cleaned_lines
            )


        # EXPERTS

        expert_match = re.search(

            r"Suggested\s*Expert\s*Consultation\s*:(.*)",

            ai_text,

            re.DOTALL | re.IGNORECASE
        )


        expert = ""


        if expert_match:

            expert = (
                expert_match.group(1)
                .strip()
            )


        # CHECK EXISTING MONITOR

        existing = frappe.get_all(

            "AI Execution Monitor",

            filters={
                "execution_plan":
                execution_plan
            },

            limit=1
        )


        if existing:

            monitor = frappe.get_doc(

                "AI Execution Monitor",

                existing[0].name
            )

        else:

            monitor = frappe.new_doc(
                "AI Execution Monitor"
            )


            monitor.monitor_title = (
                f"Monitor-{execution_plan}"
            )


            monitor.execution_plan = (
                execution_plan
            )


        # UPDATE VALUES

        monitor.ai_context_snapshot = (
            snapshot.name
        )


        monitor.delay_risk_score = delay_risk

        # CORRECT FIELDNAMES
        monitor.dependency_risk = dependency_risk

        monitor.resource_risk_score = resource_risk

        # CORRECT FIELDNAME
        monitor.budget_risk = budget_risk

        monitor.overall_health = health

        monitor.ai_recommended_intervention = intervention

        monitor.suggested_expert_consultation = expert

        monitor.monitoring_date = today()

        monitor.status = "Open"


        # SAVE

        if existing:

            monitor.save(
                ignore_permissions=True
            )

        else:

            monitor.insert(
                ignore_permissions=True
            )


        frappe.db.commit()


        frappe.msgprint(
            f"AI Monitor Updated: {monitor.name}"
        )


        return monitor.name


    except Exception:

        frappe.log_error(

            frappe.get_traceback(),

            "AI Execution Monitor Error"
        )

        frappe.throw(
            "Error occurred. Check Error Log."
        )


def run_execution_monitor_scheduler():

    plans = frappe.get_all(
        "Execution Plan",
        pluck="name"
    )


    for plan in plans:

        try:

            analyze_execution_plan(
                plan
            )

        except Exception:

            frappe.log_error(

                frappe.get_traceback(),

                f"Scheduler Error: {plan}"
            )


    frappe.db.commit()


    frappe.logger().info(
        "Execution Monitor Scheduler Completed"
    )