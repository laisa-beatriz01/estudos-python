'''import pygame
pygame.init()
pygame.mixer.music.load('FicarPorFicar.mp3')
pygame.mixer.music.play()
pygame.event.wait()'''

import pygame

# Inicializa o mixer especificamente
pygame.init()

# Carrega a música
pygame.mixer.music.load('FicarPorFicar.mp3')

# Inicia a reprodução
pygame.mixer.music.play()

print("Tocando... Pressione Ctrl+C para parar.")

# Loop para manter o script rodando enquanto a música toca
while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10) # Economiza CPU

