from django import template

register = template.Library()

@register.filter
def format_reference(reference, style="ieee"):
    if not reference:
        return ""

    # BibTeX type matches ref_type literally
    bibtex_type = {
        "book": "book",
        "research paper": "researchpaper",
        "article": "article"
    }.get(reference.ref_type.lower(), "article")

    if style.lower() == "bibtex":
        return f"\n@{bibtex_type}{{{reference.author.replace(' ', '_')}_{reference.year},\n  title={{{reference.title}}},\n  author={{{reference.author}}},\n  year={{{reference.year}}}" + \
               (f",\n  pages={{{reference.pages}}}" if reference.pages else "") + \
               (f",\n  doi={{{reference.doi}}}" if reference.doi else "") + "\n}"
    elif style.lower() == "ieee":
        return f"{reference.author}, \"{reference.title},\" {reference.ref_type}, {reference.year}."
    elif style.lower() == "mla":
        return f"{reference.author}. \"{reference.title}.\" {reference.ref_type}, {reference.year}."
    else:
        return f"{reference.author} ({reference.year}). {reference.title}."