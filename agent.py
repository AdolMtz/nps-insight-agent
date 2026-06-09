import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "survey.csv")


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    return df


def compute_stats(df: pd.DataFrame) -> dict:
    total = len(df)
    promoters = len(df[df["NPS_Score"] >= 9])
    passives = len(df[(df["NPS_Score"] >= 7) & (df["NPS_Score"] <= 8)])
    detractors = len(df[df["NPS_Score"] <= 6])
    nps = round(((promoters - detractors) / total) * 100, 1)

    avg_satisfaction = round(df["Satisfaction_Rating"].mean(), 2)
    avg_nps = round(df["NPS_Score"].mean(), 2)

    by_membership = (
        df.groupby("Membership_Type")["NPS_Score"].mean().round(2).to_dict()
    )
    by_age = (
        df.groupby("Age_Group")["NPS_Score"].mean().round(2).to_dict()
    )
    by_gender = (
        df.groupby("Gender")["NPS_Score"].mean().round(2).to_dict()
    )
    by_product = (
        df.groupby("Preferred_Product")["NPS_Score"].mean().round(2).to_dict()
    )

    low_sat = df[df["Satisfaction_Rating"] <= 2]
    top_issues = (
        low_sat["Membership_Type"].value_counts().head(3).to_dict()
        if not low_sat.empty
        else {}
    )

    return {
        "total_responses": total,
        "nps_score": nps,
        "promoters": promoters,
        "passives": passives,
        "detractors": detractors,
        "avg_satisfaction": avg_satisfaction,
        "avg_nps": avg_nps,
        "nps_by_membership": by_membership,
        "nps_by_age": by_age,
        "nps_by_gender": by_gender,
        "nps_by_product": by_product,
        "low_satisfaction_segments": top_issues,
    }


def build_context(stats: dict) -> str:
    return f"""
You are an expert customer experience analyst. Analyze NPS and satisfaction data and give clear, actionable insights.

SURVEY DATA SUMMARY:
- Total responses: {stats['total_responses']}
- NPS Score: {stats['nps_score']} (Promoters: {stats['promoters']}, Passives: {stats['passives']}, Detractors: {stats['detractors']})
- Average Satisfaction Rating: {stats['avg_satisfaction']} / 5
- Average NPS Score: {stats['avg_nps']} / 10

NPS by Membership Type: {stats['nps_by_membership']}
NPS by Age Group: {stats['nps_by_age']}
NPS by Gender: {stats['nps_by_gender']}
NPS by Preferred Product: {stats['nps_by_product']}
Segments with lowest satisfaction: {stats['low_satisfaction_segments']}

Answer questions about this data clearly and concisely. Provide specific recommendations when asked.
If asked in Spanish, answer in Spanish. If asked in English, answer in English.
"""


def ask_agent(question: str, conversation_history: list) -> str:
    try:
        from openai import OpenAI

        api_key = os.getenv("GITHUB_TOKEN")
        if not api_key:
            return answer_without_ai(question)

        client = OpenAI(
            base_url="https://models.inference.ai.azure.com",
            api_key=api_key,
        )

        df = load_data()
        stats = compute_stats(df)
        system_prompt = build_context(stats)

        messages = [{"role": "system", "content": system_prompt}]
        messages.extend(conversation_history[-6:])
        messages.append({"role": "user", "content": question})

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
            max_tokens=600,
            temperature=0.7,
        )

        return response.choices[0].message.content

    except Exception as e:
        return answer_without_ai(question)


def answer_without_ai(question: str) -> str:
    df = load_data()
    stats = compute_stats(df)
    q = question.lower()

    if any(w in q for w in ["nps", "score", "puntuacion", "puntuación"]):
        return (
            f"El NPS Score general es **{stats['nps_score']}**. "
            f"Tienes {stats['promoters']} promotores, {stats['passives']} pasivos y {stats['detractors']} detractores "
            f"de un total de {stats['total_responses']} respuestas."
        )
    elif any(w in q for w in ["satisfaccion", "satisfacción", "satisfaction"]):
        return (
            f"La satisfacción promedio es **{stats['avg_satisfaction']}/5**. "
            f"Los segmentos con menor satisfacción son: {stats['low_satisfaction_segments']}."
        )
    elif any(w in q for w in ["membresia", "membresía", "membership"]):
        breakdown = ", ".join(
            [f"{k}: {v}" for k, v in stats["nps_by_membership"].items()]
        )
        return f"NPS por tipo de membresía: {breakdown}."
    elif any(w in q for w in ["edad", "age", "grupo"]):
        breakdown = ", ".join(
            [f"{k}: {v}" for k, v in stats["nps_by_age"].items()]
        )
        return f"NPS por grupo de edad: {breakdown}."
    elif any(w in q for w in ["genero", "género", "gender"]):
        breakdown = ", ".join(
            [f"{k}: {v}" for k, v in stats["nps_by_gender"].items()]
        )
        return f"NPS por género: {breakdown}."
    elif any(w in q for w in ["recomend", "mejorar", "improve", "accion", "acción"]):
        worst = min(stats["nps_by_membership"], key=stats["nps_by_membership"].get)
        best = max(stats["nps_by_membership"], key=stats["nps_by_membership"].get)
        return (
            f"Recomendaciones basadas en los datos:\n"
            f"1. Enfoca esfuerzos en la membresía '{worst}' que tiene el NPS más bajo.\n"
            f"2. Replica las estrategias de '{best}' que tiene el mejor desempeño.\n"
            f"3. Atiende los {stats['detractors']} detractores con seguimiento personalizado."
        )
    else:
        return (
            f"Resumen del análisis NPS:\n"
            f"- Total de respuestas: {stats['total_responses']}\n"
            f"- NPS Score: {stats['nps_score']}\n"
            f"- Satisfacción promedio: {stats['avg_satisfaction']}/5\n"
            f"Puedes preguntar sobre NPS, satisfacción, membresías, edad o género."
        )