# SimpleRockets 2 em português brasileiro

Tradução comunitária parcial para o SimpleRockets 2 no Windows. Os pacotes contêm o aplicador e os arquivos da tradução. Você precisa ter o jogo instalado.

## Qual edição escolher

| Versão do jogo | Edição | Cobertura |
| --- | --- | --- |
| **0.9.704.0** | **Ampliada** | Mostra textos em PT-BR diretamente de duas DLLs do jogo. Inclui a interface, tutoriais, descrições de peças, menus e opções do Vizzy. Alguns termos internos, nomes e textos adicionais podem aparecer em inglês. |
| **0.9.704.0** | **Otimizada** | Menus, editor, painéis de voo, títulos e descrições das missões e principais blocos do Vizzy. Alguns rótulos, opções de blocos e instruções durante o tutorial aparecem em inglês. |
| **0.9.704.0** | **Estendida** | Interface, descrições, missões, instruções de tutoriais e mais opções do Vizzy, como **Acelerador**, **Arfagem** e **Rumo**. |
| **0.8.107.0** | **Original do projeto** | Interface, descrições, missões e tutoriais. |

Para ter mais telas em português na **0.9.704.0**, use a edição ampliada. A edição otimizada continua disponível e tem uma comparação de desempenho feita na plataforma de lançamento com a versão original e a estendida. [Resultados e limites do teste da edição otimizada](docs/edicao-otimizada.md#teste-de-desempenho).

## Antes de instalar

1. Feche o jogo, inclusive outras cópias abertas.
2. Instale o **Python 3** se precisar. O aplicador usa a biblioteca padrão. [Python para Windows](https://www.python.org/downloads/windows/).
3. Baixe e extraia o ZIP da edição escolhida. Todas as edições também estão no ZIP da branch **main**, em **Code → Download ZIP**. [Release da edição ampliada](https://github.com/kingsinyc/simplerockets2-pt-br/releases/tag/v0.9.704.0-ptbr-ampliada.1) · [Release da edição otimizada](https://github.com/kingsinyc/simplerockets2-pt-br/releases/tag/v0.9.704.0-ptbr-otimizada.1).
4. Abra a pasta extraída e digite `powershell` na barra de endereço do Explorador para abrir o terminal nessa pasta.
5. Localize a pasta que contém `SimpleRockets2.exe` e substitua `C:\Games\SimpleRockets 2` pelo seu caminho nos comandos. Mantenha as aspas.

Os exemplos usam `py -3`. Se esse comando não existir e o Python estiver disponível como `python`, use `python` no lugar de `py -3`.

## Instalar a edição ampliada

```powershell
py -3 .\aplicar_ptbr_ampliada.py "C:\Games\SimpleRockets 2"
```

O mesmo comando instala em uma cópia limpa da **0.9.704.0** ou migra uma instalação com a edição otimizada ou estendida. A migração usa os arquivos guardados no backup original. [Guia da edição ampliada](docs/edicao-ampliada.md).

## Instalar a edição otimizada

```powershell
py -3 .\aplicar_ptbr_otimizada.py "C:\Games\SimpleRockets 2"
```

Esse mesmo comando converte uma instalação com a edição estendida se o backup original estiver disponível. Abra o jogo depois que o aplicador confirmar a instalação. [Guia da edição otimizada, troca de edição e solução de problemas](docs/edicao-otimizada.md).

Se estiver usando a edição ampliada, restaure primeiro o inglês com o aplicador dela.

## Instalar a edição estendida ou a tradução da 0.8.107.0

```powershell
py -3 .\aplicar_ptbr.py "C:\Games\SimpleRockets 2"
```

O aplicador identifica a versão pelos arquivos do jogo. Se a edição otimizada estiver instalada, use primeiro o comando de restauração dela.

## Restaurar o inglês

Feche o jogo e use o aplicador correspondente à edição instalada.

**Edição ampliada**

```powershell
py -3 .\aplicar_ptbr_ampliada.py "C:\Games\SimpleRockets 2" --restaurar
```

**Edição otimizada**

```powershell
py -3 .\aplicar_ptbr_otimizada.py "C:\Games\SimpleRockets 2" --restaurar
```

**Edição estendida ou tradução da 0.8.107.0**

```powershell
py -3 .\aplicar_ptbr.py "C:\Games\SimpleRockets 2" --restaurar
```

Guarde a pasta `_backup_idioma_original` que os aplicadores usam para restaurar os arquivos. Ela fica ao lado de `SimpleRockets2.exe`. Os comandos atuam sobre arquivos do jogo e da interface. Seus foguetes, mundos e configurações gráficas permanecem no perfil.

## Créditos

Tradução comunitária para português brasileiro. A adaptação teve como referência as traduções comunitárias do Juno: New Origins, desenvolvidas com a Jundroo. [Projeto de tradução do Juno](https://github.com/JundrooPedro/JNO-Translation).
