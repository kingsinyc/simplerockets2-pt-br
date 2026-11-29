# Edição ampliada PT-BR

Esta edição serve para **SimpleRockets 2 v0.9.704.0 no Windows**. Ela abre em português automaticamente, usando a interface normal do jogo. O pacote contém deltas de tradução e XML de interface. Você precisa da sua própria instalação do jogo.

## Instalar

1. Feche todas as janelas do jogo e extraia o arquivo `SimpleRockets2-0.9.704.0-PT-BR-Ampliada.zip`. [Release da edição ampliada](https://github.com/kingsinyc/simplerockets2-pt-br/releases/tag/v0.9.704.0-ptbr-ampliada.2).
2. Abra a pasta extraída e digite `powershell` na barra de endereço do Explorador. Confira se o Python 3 está disponível executando `py -3 --version`. Se ele estiver disponível como `python`, use esse comando nos exemplos.
3. Execute o comando abaixo com o caminho da pasta que contém `SimpleRockets2.exe`.

   ```powershell
   py -3 .\aplicar_ptbr_ampliada.py "C:\Games\SimpleRockets 2"
   ```

4. Abra o jogo. Na abertura, confira **Créditos**. No menu, confira **Nome** e **Preço de decolagem**. No Vizzy, abra a categoria **Comandos do veículo** e confira os campos **Acelerador** e **Arfagem**. No **Tutorial de voo**, confira as instruções em português e o estado **Pausado**.
5. No editor, selecione a cápsula e abra **Propriedades da peça**. Confira **Compartimento da tripulação**, **Escala da cápsula**, **Comando**, **Piloto automático** e **Giroscópio**.

O mesmo comando atualiza a edição ampliada anterior e migra da edição otimizada ou estendida. O aplicador valida os hashes dos arquivos instalados e usa o backup original quando precisa reconstruir um arquivo. Faça a migração com o jogo fechado.

## Começar do zero

Para começar com uma instalação limpa, instale ou extraia a versão **0.9.704.0** em uma pasta vazia. Para criar também um perfil novo no Windows, feche o jogo e renomeie a pasta **SimpleRockets 2** em `%USERPROFILE%\AppData\LocalLow\Jundroo`. Guarde essa cópia para recuperar seus mundos, veículos e programas depois. Aplique o patch sobre a pasta do novo executável antes de abrir o jogo. O jogo recria os dados do perfil no primeiro início.

A instalação normal do patch usa o perfil existente e conserva os mundos, os veículos e as configurações gráficas. Várias instalações da mesma versão podem compartilhar o perfil do Windows. Para recuperar os dados de um perfil arquivado, feche o jogo e copie apenas o conteúdo que quiser recuperar, como `UserData\CraftDesigns`, `UserData\FlightPrograms` ou `UserData\GameStates`.

## Como a tradução funciona

| Arquivo | O que contém nesta edição |
| --- | --- |
| `SimpleRockets2.dll` | Textos do menu, editor, voo, Planet Studio e instruções de tutoriais. |
| `ModApi.dll` | Rótulos, propriedades e opções do Vizzy, como Acelerador, Arfagem e Prógrado. |
| `resources.assets` | Títulos e descrições de missões, textos de peças, blocos do Vizzy e a mensagem de carregamento. |
| `level2` | O rótulo **Créditos** da tela inicial. |
| `UserInterface/Overrides` | XML de menus e painéis carregados pelo próprio jogo. |

O REA foi usado para inspecionar os arquivos .NET. O patch localiza **1.071 ocorrências** na `SimpleRockets2.dll` e **333** na `ModApi.dll`. Os textos aprovados foram acrescentados ao heap de strings de usuário (`#US`), e as instruções que carregam esses textos receberam referências novas. A revisão do painel de peças também localiza os atributos que fornecem títulos, rótulos e dicas ao editor. O formatador dos seletores mostra valores como **Foguete** e **Nenhum** em português e mantém os valores internos originais. As chaves usadas por programas do Vizzy, como `Input.Throttle`, continuam no formato do jogo. [Projeto REA](https://github.com/morluto/rea).

Alguns nomes próprios, abreviações, textos de mods e rótulos usados como chaves internas podem aparecer em inglês. A edição ampliada tem uma revisão própria. As medições publicadas para a edição otimizada se referem àquela edição. [Guia da edição otimizada](edicao-otimizada.md#teste-de-desempenho).

## Restaurar o idioma original ou trocar de edição

Feche o jogo e execute o comando abaixo. Ele restaura os arquivos originais de `_backup_idioma_original` e remove os XML que correspondem ao pacote. XML personalizados com conteúdo diferente são preservados.

```powershell
py -3 .\aplicar_ptbr_ampliada.py "C:\Games\SimpleRockets 2" --restaurar
```

Para trocar para a edição otimizada ou estendida, execute o aplicador desejado depois da restauração. Guarde a pasta `_backup_idioma_original` ao lado do executável.

## Solução de problemas

| O que apareceu | Próximo passo |
| --- | --- |
| `py` ou `python` não reconhecido | Instale o Python 3 para Windows e abra uma nova janela do PowerShell. [Python para Windows](https://www.python.org/downloads/windows/). |
| O aplicador pede a pasta de `SimpleRockets2.exe` | Copie o caminho da pasta que contém o executável e mantenha as aspas no comando. |
| Arquivo incompatível ou backup divergente | Restaure os arquivos pela sua fonte original, confirme a versão **0.9.704.0** e aplique o patch novamente. |
| Já existe uma personalização de interface | Mova apenas o XML indicado para uma pasta de backup fora de `Overrides` antes de instalar. |
| Ainda há um texto em inglês | Registre a tela, a mensagem em inglês e o caminho usado para chegar até ela. Isso ajuda a localizar a fonte do texto. |
