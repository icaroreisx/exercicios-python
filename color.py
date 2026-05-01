# ==========================================
# TABELA DE CORES ANSI PARA TERMINAL PYTHON
# ==========================================

# Estrutura da cor:
# \033[STYLE;TEXT;BACKGROUNDm TEXTO \033[m

# STYLE (estilo do texto)
# 0 = normal
# 1 = negrito
# 4 = sublinhado
# 7 = inverter cor

# TEXT (cor da letra)
# 30 = preto
# 31 = vermelho
# 32 = verde
# 33 = amarelo
# 34 = azul
# 35 = roxo
# 36 = ciano
# 37 = branco

# BACKGROUND (cor de fundo)
# 40 = preto
# 41 = vermelho
# 42 = verde
# 43 = amarelo
# 44 = azul
# 45 = roxo
# 46 = ciano
# 47 = branco


# ==========================================
# CORES DO TEXTO
# ==========================================

print('\033[30mTexto preto\033[m')
print('\033[31mTexto vermelho\033[m')
print('\033[32mTexto verde\033[m')
print('\033[33mTexto amarelo\033[m')
print('\033[34mTexto azul\033[m')
print('\033[35mTexto roxo\033[m')
print('\033[36mTexto ciano\033[m')
print('\033[37mTexto branco\033[m')


# ==========================================
# ESTILOS
# ==========================================

print('\033[1mTexto em negrito\033[m')
print('\033[4mTexto sublinhado\033[m')
print('\033[7mTexto com cores invertidas\033[m')


# ==========================================
# FUNDO COLORIDO
# ==========================================

print('\033[30;41mTexto preto com fundo vermelho\033[m')
print('\033[30;42mTexto preto com fundo verde\033[m')
print('\033[30;43mTexto preto com fundo amarelo\033[m')
print('\033[30;44mTexto preto com fundo azul\033[m')


# ==========================================
# EXEMPLO USADO NO CURSO EM VÍDEO
# ==========================================

print('\033[1;33;44mOlá mundo colorido!\033[m')