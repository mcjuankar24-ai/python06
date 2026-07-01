#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   potions.py                                           :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/10 14:31:06 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/10 15:14:52 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from .elements import create_air, create_earth
import elements


def healing_potion() -> str:
    return (f"Healing potion brewed with '{create_earth()}'"
            f"and '{create_air()}'")


def strength_potion() -> str:
    return (f"Strength potion brewed with '{elements.create_fire()}'"
            f" and '{elements.create_water()}'")
