#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_2.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/10 14:02:50 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/10 14:22:06 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import alchemy.elements

print("=== Alembic 2 ===")
print("Accessing alchemy/elements.py using 'import ...' structure")
print(f"Testing {alchemy.elements.create_earth.__name__}: ", end=' ')
print(alchemy.elements.create_earth())
print()
