"""Shared pieces for the country files."""
D6 = ("6 décembre 2026", "6 December 2026")
SECTIONS = [("agenda", ("Dates et actualité", "Dates and news")), ("regime", ("Le régime", "The system")), ("gouvernent", ("Qui gouverne", "Who governs")),
            ("parlement", ("Parlement", "Parliament")), ("partis", ("Partis", "Parties")), ("elections", ("Élections", "Elections")),
            ("enjeux", ("Enjeux", "Issues")), ("histoire", ("Histoire", "History")), ("lexique", ("Lexique", "Glossary")), ("sources", ("Sources", "Sources"))]
ISSUES_I = ("Des faits sourcés, sans prise de position. Archè ne soutient aucun parti.", "Sourced facts, without taking sides. Archè supports no party.")
def gov_intro():
    return ("Les plus hautes fonctions au 6 décembre 2026, puis le gouvernement.", "The highest offices on 6 December 2026, then the government.")
def mins_i():
    return ("Principaux membres au 6 décembre 2026.", "Main members on 6 December 2026.")
def secs(*drop):
    """Les sections du sommaire, sans celles qu'une fiche n'a pas (ex. « parlement », « partis »)."""
    return [x for x in SECTIONS if x[0] not in drop]
