#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_destillation_0.py                                 :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/10 14:43:29 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/10 14:50:23 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from alchemy import potions

print("=== Distillation 0 ===")
print("Direct access to alchemy/potions")
print(f"Testing {potions.strength_potion.__name__}:", end=' ')
print(potions.strength_potion())
print(f"Testing {potions.healing_potion.__name__}:", end=' ')
print(potions.healing_potion())
