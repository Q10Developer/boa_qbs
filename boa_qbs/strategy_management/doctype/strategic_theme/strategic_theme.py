import frappe
import google.generativeai as genai
import json
import re
from frappe.model.document import Document


class StrategicTheme(Document):

    def after_insert(self):
        self.generate_ai_advisor()


    def on_update(self):
        self.generate_ai_advisor()


    def generate_ai_advisor(self):

        try:

            api_key=frappe.conf.get(
                "gemini_api_key"
            )

            if not api_key:

                frappe.throw(
                    "Gemini API key missing"
                )


            genai.configure(
                api_key=api_key
            )


            model=genai.GenerativeModel(
                "gemini-2.5-flash"
            )


            prompt=f"""
You are a strategic business advisor.

A company has defined the following strategic theme:

Theme: {self.theme_label}
Industry: {self.industry}
Business Stage: {self.business_stage}
Description: {self.description}

Based on this theme:

1. Identify expert types required
2. Suggest strategic initiatives
3. Identify major risks
4. Suggest first actions for founder

Generate EXACTLY 5 concise points.

Return STRICT JSON:

{{
"experts_required":[
"point1",
"point2",
"point3",
"point4",
"point5"
],

"suggested_initiatives":[
"point1",
"point2",
"point3",
"point4",
"point5"
],

"risk_indicators":[
"point1",
"point2",
"point3",
"point4",
"point5"
],

"recommended_first_steps":[
"point1",
"point2",
"point3",
"point4",
"point5"
]
}}
"""


            response=model.generate_content(
                prompt
            )


            cleaned=(

                response.text
                .replace("```json","")
                .replace("```","")
                .strip()

            )


            try:

                ai=json.loads(
                    cleaned
                )

            except:

                ai={

                    "experts_required":[
                        "AI Engineer"
                    ],

                    "suggested_initiatives":[
                        "Build MVP"
                    ],

                    "risk_indicators":[
                        "Budget Risk"
                    ],

                    "recommended_first_steps":[
                        "Validate market",
                        "Build prototype",
                        "Gather feedback",
                        "Plan roadmap",
                        "Launch pilot"
                    ]
                }



            def bullets(value):

                if not value:
                    return ""

                return (

                    "• "
                    +
                    "\n• ".join(
                        str(x)
                        for x in value
                    )

                )



            def html_list(value):

                if not value:
                    return ""


                cleaned=[]


                for x in value:

                    x=str(x)

                    x=re.sub(

                        r"^\d+[\.\)]\s*",

                        "",

                        x
                    )

                    cleaned.append(
                        x
                    )


                return(

                    "<ol>"
                    +
                    "".join(

                        [

                            f"<li>{x}</li>"

                            for x in cleaned

                        ]

                    )
                    +
                    "</ol>"

                )



            context={

                "theme":
                self.theme_label,

                "industry":
                self.industry,

                "business_stage":
                self.business_stage,

                "description":
                self.description,

                "owner":
                self.owner
            }



            # ALWAYS CREATE NEW SNAPSHOT
            snapshot=frappe.new_doc(
                "AI Context Snapshot"
            )



            snapshot.snapshot_title=(

                f"Snapshot-{self.name}"

            )


            snapshot.context_type=(
                "Theme"
            )

            snapshot.reference_doctype=(
                "Strategic Theme"
            )

            snapshot.reference_name=(
                self.name
            )

            snapshot.strategic_theme=(
                self.name
            )

            snapshot.business_stage=(
                self.business_stage
            )

            snapshot.industry=(
                self.industry
            )



            snapshot.company_context_json=(

                json.dumps(
                    context,
                    indent=4
                )

            )



            snapshot.prompt_template_version="v1"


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



            existing=frappe.db.exists(

                "AI Strategic Advisor",

                {

                    "strategic_theme":
                    self.name

                }

            )



            if existing:

                advisor=frappe.get_doc(

                    "AI Strategic Advisor",

                    existing
                )

            else:

                advisor=frappe.new_doc(
                    "AI Strategic Advisor"
                )



            advisor.advisor_title=(
                f"Advisor-{self.name}"
            )


            advisor.strategic_theme=(
                self.name
            )


            advisor.ai_context_snapshot=(
                snapshot.name
            )


            advisor.business_stage=(
                self.business_stage
            )


            advisor.industry_type=(
                self.industry
            )



            advisor.recommended_expert_summary=(

                bullets(

                    ai.get(
                        "experts_required"
                    )

                )

            )



            advisor.suggested_initiative_summary=(

                bullets(

                    ai.get(
                        "suggested_initiatives"
                    )

                )

            )



            risks=bullets(

                ai.get(
                    "risk_indicators"
                )

            )


            advisor.ai_risk_indicators=(
                risks
            )


            advisor.risk_summary=(
                risks
            )



            advisor.recommended_first_steps=(

                html_list(

                    ai.get(
                        "recommended_first_steps"
                    )

                )

            )



            advisor.ai_knowledge_sources="""
Gemini AI
Strategic Theme Description
Business Stage
Industry Information
AI Context Snapshot
"""


            advisor.confidence_score=85


            if not advisor.recommendation_status:

                advisor.recommendation_status=(
                    "Open"
                )



            # USER FIELDS ONLY
            advisor.review_notes=""

            advisor.reviewed_by=""

            advisor.reviewed_on=None



            if existing:

                advisor.save(
                    ignore_permissions=True
                )

            else:

                advisor.insert(
                    ignore_permissions=True
                )



            frappe.db.commit()



        except Exception:

            frappe.log_error(

                frappe.get_traceback(),

                "STRATEGIC THEME ERROR"

            )

            raise