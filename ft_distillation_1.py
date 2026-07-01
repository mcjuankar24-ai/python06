#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_distillation_1.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/10 14:52:43 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/10 14:56:54 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import alchemy

print("=== Distilation 1 ===")
print("Using: 'import alchemy' structure to access potions")
print(f"Testing {alchemy.potions.strength_potion.__name__}: ", end=' ')
print(alchemy.potions.strength_potion())
print(f"Testing heal alias: {alchemy.heal()}")
