#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_alembic_0.py                                      :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: jmesa-ci <jmesa-ci@student.42malaga.com>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/06/10 13:58:06 by jmesa-ci            #+#    #+#            #
#   Updated: 2026/06/10 14:18:57 by jmesa-ci           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

import elements

print("=== Alembic 0 ===")
print("Using 'import ...' structure to access elements.py")
print(f"Testing {elements.create_fire.__name__}: ", end=' ')
print(elements.create_fire())
print()
