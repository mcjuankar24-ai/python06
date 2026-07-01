#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_3.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/10 14:05:46 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/10 14:22:58 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from alchemy.elements import create_air

print("=== Alembic 3 ===")
print("Accessing alchemy/elements.py using 'from ... import ...' structure")
print(f"Testing {create_air.__name__}: ", end=' ')
print(create_air())
