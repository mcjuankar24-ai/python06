#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_5.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/10 14:10:50 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/10 14:26:22 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from alchemy import create_air

print("=== Alembic 5 ===")
print("Accessing the alchemy module using 'from alchemy import ...'")
print(f"Testing {create_air.__name__}: ", end=' ')
print(create_air())
