#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   light_validator.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/10 15:50:26 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/11 11:41:41 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def light_validator(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients

    allowed: list[str] = light_spell_allowed_ingredients()
    list_ing: list[str] = ingredients.split(", ")
    output: str = "INVALID"
    for ingredient in list_ing:
        if ingredient in allowed:
            output = "VALID"
            break
    return output
