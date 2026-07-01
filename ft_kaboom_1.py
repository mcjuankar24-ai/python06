#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_kaboom_1.py                                       :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/11 11:56:27 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/26 14:39:30 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

try:
    from alchemy.grimoire.dark_spellbook import dark_spell_record
except ImportError:
    print("=== Kaboom 1 ===")
    print("Access to alchemy/grimoire/dark_spellbook.py directly")
    print("Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")
    raise

print(dark_spell_record("Cruzzio", "Fire, Rainbows, Flowers"))
