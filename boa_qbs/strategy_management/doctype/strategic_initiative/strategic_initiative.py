# Copyright (c) 2026, Astha and contributors
# For license information, please see license.txt

import frappe
import google.generativeai as genai
import json
import re
from frappe.model.document import Document


class StrategicInitiative(Document):

    def after_insert(self):

        self.generate_ai_analysis(
            create_new=True
        )


    def on_update(self):

        if self.is_new():
            return

        old_doc = self.get_doc_before_save()

        if not old_doc:
            return

        watched_fields = [

            "initiative_name",
            "description",
            "strategic_theme",
            "business_impact",
            "target_completion",
            "status"

        ]

        changed = any(

            old_doc.get(field)
            != self.get(field)

            for field in watched_fields
        )

        if changed:

            frappe.logger().info(
                f"AI update triggered for {self.name}"
            )

            self.generate_ai_analysis(
                create_new=False
            )


    def clean_list(
        self,
        items
    ):

        cleaned=[]

        for x in items:

            x=str(x)

            x=re.sub(
                r'^[•\-\*\d\.\s]+',
                '',
                x
            )

            x=re.sub(
                r'[*#`_]+',
                '',
                x
            )

            x=x.strip()

            if x:

                cleaned.append(x)

        return cleaned


    def generate_ai_analysis(
        self,
        create_new=True
    ):

        try:

            theme=frappe.get_doc(
                "Strategic Theme",
                self.strategic_theme
            )


            context={

                "initiative":
                self.initiative_name,

                "strategic_theme":
                theme.theme_label,

                "industry":
                theme.industry,

                "business_stage":
                theme.business_stage,

                "description":
                self.description
            }


            snapshot=frappe.new_doc(
                "AI Context Snapshot"
            )

            snapshot.snapshot_title=(
                f"Snapshot-{self.name}"
            )

            snapshot.context_type=(
                "Initiative"
            )

            snapshot.reference_doctype=(
                "Strategic Initiative"
            )

            snapshot.reference_name=(
                self.name
            )

            snapshot.strategic_theme=(
                self.strategic_theme
            )

            snapshot.strategic_initiative=(
                self.name
            )

            snapshot.business_stage=(
                theme.business_stage
            )

            snapshot.industry=(
                theme.industry
            )

            snapshot.company_context_json=(

                frappe.as_json(
                    context
                )

            )

            snapshot.prompt_template_version="v2"

            snapshot.triggered_by=(
                frappe.session.user
            )

            snapshot.trigger_datetime=(
                frappe.utils.now_datetime()
            )

            snapshot.gemini_model_used=(
                "gemini-2.5-flash"
            )

            snapshot.status=(
                "Response Received"
            )

            snapshot.insert(
                ignore_permissions=True
            )


            api_key=frappe.conf.get(
                "gemini_api_key"
            )

            genai.configure(
                api_key=api_key
            )

            model=genai.GenerativeModel(
                "models/gemini-2.5-flash"
            )


            prompt=f"""
You are an execution strategist.

Initiative:
{context["initiative"]}

Strategic Theme:
{context["strategic_theme"]}

Industry:
{context["industry"]}

Business Stage:
{context["business_stage"]}

Description:
{context["description"]}

Tasks:

1. Identify capabilities required
2. Identify execution risks
3. Suggest milestone structure
4. Suggest measurable outcome metrics
5. Suggest available capabilities if inferable
6. Suggest recommendations
7. Suggest hiring strategy

Rules:

- Return ONLY valid JSON
- No markdown
- No explanation
- Every field required
- capability_gap_score between 0 and 100
- risk_level:
Low / Medium / High / Critical

Return:

{{
"required_capabilities":["string"],
"available_capabilities":["string"],
"execution_risks":["string"],
"milestones":["string"],
"outcome_metrics":["string"],
"recommendations":["string"],
"capability_gap_score":0,
"risk_level":"Medium",
"hiring_mode":"Consultant"
}}
"""

            response=model.generate_content(
                prompt
            )


            raw_response=(

                response.text

                .replace(
                    "```json",
                    ""
                )

                .replace(
                    "```",
                    ""
                )

                .strip()

            )


            match=re.search(

                r"\{.*\}",

                raw_response,

                re.DOTALL

            )


            if match:

                raw_response=(
                    match.group()
                )


            frappe.log_error(

                title="Gemini Response",

                message=raw_response

            )


            ai_response=json.loads(
                raw_response
            )


            required=self.clean_list(
                ai_response.get(
                    "required_capabilities",
                    ["No capabilities identified"]
                )
            )


            available=self.clean_list(
                ai_response.get(
                    "available_capabilities",
                    ["No available capabilities identified"]
                )
            )


            execution_risks=self.clean_list(
                ai_response.get(
                    "execution_risks",
                    ["No risks identified"]
                )
            )


            milestones=self.clean_list(
                ai_response.get(
                    "milestones",
                    ["No milestones identified"]
                )
            )


            outcome_metrics=self.clean_list(
                ai_response.get(
                    "outcome_metrics",
                    ["No metrics identified"]
                )
            )


            recommendations=self.clean_list(
                ai_response.get(
                    "recommendations",
                    ["No recommendations generated"]
                )
            )


            if create_new:

                gap=frappe.new_doc(
                    "AI Capability Gap Analysis"
                )

            else:

                existing=frappe.get_all(

                    "AI Capability Gap Analysis",

                    filters={
                        "strategic_initiative":
                        self.name
                    },

                    limit=1

                )

                if existing:

                    gap=frappe.get_doc(

                        "AI Capability Gap Analysis",

                        existing[0].name

                    )

                else:

                    gap=frappe.new_doc(
                        "AI Capability Gap Analysis"
                    )


            gap.analysis_title=(
                f"Gap-{self.name}"
            )

            gap.strategic_initiative=(
                self.name
            )

            gap.ai_context_snapshot=(
                snapshot.name
            )


            gap.required_capability_summary=(

                "<br>".join(
                    [f"• {x}" for x in required]
                )

            )


            gap.available_capability_summary=(

                "<br>".join(
                    [f"• {x}" for x in available]
                )

            )


            gap.execution_risks=(

                "<br>".join(
                    [f"• {x}" for x in execution_risks]
                )

            )


            gap.suggested_milestone_structure=(

                "<br>".join(
                    [f"• {x}" for x in milestones]
                )

            )


            gap.suggested_outcome_metrics=(

                "<br>".join(
                    [f"• {x}" for x in outcome_metrics]
                )

            )


            gap.ai_recommendation=(

                "<br>".join(
                    [f"• {x}" for x in recommendations]
                )

            )


            gap.capability_gap_score=(

                ai_response.get(
                    "capability_gap_score",
                    0
                )

            )


            gap.risk_level=(

                ai_response.get(
                    "risk_level",
                    "Medium"
                )

            )


            gap.suggested_hiring__engagement_mode=(

                ai_response.get(
                    "hiring_mode",
                    "Consultant"
                )

            )


            gap.status="Open"


            if create_new:

                gap.insert(
                    ignore_permissions=True
                )

            else:

                gap.save(
                    ignore_permissions=True
                )


            frappe.db.commit()


        except Exception:

            frappe.log_error(

                frappe.get_traceback(),

                "INITIATIVE ERROR"

            )

            raise