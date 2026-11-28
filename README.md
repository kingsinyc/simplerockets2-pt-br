# SimpleRockets 2 em português brasileiro

Tradução comunitária parcial para o **SimpleRockets 2 no Windows**. Inclui menus, editor de foguetes, painel de voo, descrições de peças e textos de missões e tutoriais. Alguns nomes de peças, propriedades e indicadores ainda aparecem em inglês.

| Versão do jogo | Tradução disponível |
| --- | --- |
| **0.8.107.0** | Interface, descrições, missões e tutoriais |
| **0.9.704.0** | Interface, descrições, missões, tutoriais, principais blocos do Vizzy e opções como **Acelerador**, **Arfagem** e **Rumo** |

O aplicador identifica a versão pelos arquivos da instalação e verifica a compatibilidade antes de aplicar o patch.

## Como instalar

1. Feche o jogo.
2. Na branch **main**, baixe o ZIP em **Code → Download ZIP** e extraia.
3. Com o Python 3 instalado, abra o PowerShell na pasta extraída. Execute o comando abaixo com o caminho da pasta que contém o executável do jogo.

   ```powershell
   python .\aplicar_ptbr.py "C:\Games\SimpleRockets 2"
   ```

4. Abra o jogo. O português aparece automaticamente.

## Como voltar ao inglês

O aplicador guarda os originais na pasta `_backup_idioma_original`, dentro da pasta do jogo. Com o jogo fechado, execute o comando abaixo usando o caminho da sua instalação.

```powershell
python .\aplicar_ptbr.py "C:\Games\SimpleRockets 2" --restaurar
```

## Créditos

A adaptação para português brasileiro usou como referência as traduções comunitárias do Juno: New Origins, desenvolvidas com a Jundroo. [Projeto de tradução do Juno](https://github.com/JundrooPedro/JNO-Translation).
