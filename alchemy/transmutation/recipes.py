#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   recipes.py                                           :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/10 14:59:27 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/10 15:09:47 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import elements
from ..elements import create_air
import alchemy.potions


def lead_to_gold() -> str:
    return (f"Recipe transmuting Lead to Gold: brew"
            f" '{create_air()}' and"
            f" '{alchemy.potions.strength_potion()}' mixed with"
            f" '{elements.create_fire()}'")
