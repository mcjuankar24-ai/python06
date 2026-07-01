#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   dark_validator.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/10 15:50:26 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/26 14:36:57 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from .dark_spellbook import dark_spell_allowed_ingredients


def dark_validator(ingredients: str) -> str:

    allowed: list[str] = dark_spell_allowed_ingredients()
    list_ing: list[str] = ingredients.split(", ")
    output: str = "INVALID"
    for ingredient in list_ing:
        if ingredient in allowed:
            output = "VALID"
            break
    return output
