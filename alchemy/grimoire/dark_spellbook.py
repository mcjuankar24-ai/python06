#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   dark_spellbook.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/10 15:33:53 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/11 11:56:18 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from . import dark_validator


def format_list(elements: list[str]) -> str:
    if not elements:
        return ""
    if len(elements) == 1:
        return elements[0]
    return ", ".join(elements[:-1]) + " and " + elements[-1]


def dark_spell_allowed_ingredients() -> list[str]:
    return (["bats", "frogs", "arsenic", "eyeball"])


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    print("Testing record dark spell: ", end=' ')
    ingr_list: list[str] = ingredients.split(", ")
    ingr_format: str = format_list(ingr_list)
    output: str = ""
    check: str = dark_validator.dark_validator(ingredients)
    if (check == "VALID"):
        output = f"Spell recorded: {spell_name} {ingr_format} - {check}"
    else:
        output = f"Spell rejected: {spell_name} {ingr_format} - {check}"
    return output
