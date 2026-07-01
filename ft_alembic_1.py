#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_1.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/10 13:58:36 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/10 14:20:18 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

from elements import create_water

print("=== Alembic 1 ===")
print("Using 'from ... import ...' structure to access elements.py")
print(f"Testing {create_water.__name__}: ", end=' ')
print(create_water())
print()
