def get_character_art(job):
    """Returns character artwork based on selected job."""

    match job:
        case "Rogue":
            return r"""
PUT ROGUE ART HERE
"""
        case "Wizard":
            return r"""
PUT WIZARD ART HERE
"""
        case "Warrior":
            return r"""
PUT WARRIOR ART HERE
"""
        case "Ranger":
            return r"""
PUT RANGER ART HERE
"""
        case _:
            return r"""
"""