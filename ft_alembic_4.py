#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_4.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/10 14:06:34 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/10 14:25:22 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import alchemy

print("=== Alembic 4 ===")
print("Accessing alchemy/elements.py using 'import alchemy'")
print(f"Testing {alchemy.create_air.__name__}: ", end=' ')
print(alchemy.create_air())
print("Now show that not all functions can be reached")
print("This will raise an exception")
print("Testing the gidden create_earth:", end=' ')
print(alchemy.create_earth())
