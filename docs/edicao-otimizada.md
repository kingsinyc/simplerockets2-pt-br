# Guia da edição otimizada

A edição otimizada é uma alternativa para o **SimpleRockets 2 v0.9.704.0 no Windows**. Ela mantém os menus, os títulos e as descrições das missões e os principais blocos do Vizzy em português brasileiro. As instruções exibidas durante o tutorial, parte dos rótulos dinâmicos e algumas opções de blocos permanecem em inglês.

## Instalar e conferir

1. Feche todas as janelas do jogo. Extraia o ZIP da release para uma pasta onde você possa gravar arquivos.
2. Abra o PowerShell na pasta extraída. Confira o Python com `py -3 --version`. Se você usa o comando `python`, confira com `python --version` e substitua `py -3` nos exemplos.
3. Execute o instalador com o caminho da pasta de `SimpleRockets2.exe`.

   ```powershell
   py -3 .\aplicar_ptbr_otimizada.py "C:\Games\SimpleRockets 2"
   ```

4. Após a confirmação, abra o jogo. No editor de foguetes, selecione um módulo de comando compatível com Vizzy e abra **Editar programa**. O bloco inicial aparece como **ao iniciar**. Na lista de missões, procure **Tutorial de voo**.

A pasta `_backup_idioma_original`, ao lado do executável, guarda os arquivos necessários para voltar ao inglês. O aplicador confere os hashes SHA-256 dos arquivos do jogo e prepara os novos conteúdos antes de substituí-los.

## Trocar de edição ou voltar ao inglês

**Da estendida para a otimizada.** Feche o jogo e execute o instalador da edição otimizada. Ele reconhece os arquivos da edição estendida e usa os originais guardados em `_backup_idioma_original` para fazer a troca.

**Da otimizada para o inglês.** Feche o jogo e execute o comando abaixo. Ele restaura os arquivos originais e remove os XML que ainda correspondem ao pacote. XML com conteúdo diferente são preservados e listados pelo aplicador.

```powershell
py -3 .\aplicar_ptbr_otimizada.py "C:\Games\SimpleRockets 2" --restaurar
```

**Da otimizada para a estendida.** Execute primeiro o comando de restauração acima. Depois, com o jogo ainda fechado, execute o instalador da edição estendida.

```powershell
py -3 .\aplicar_ptbr.py "C:\Games\SimpleRockets 2"
```

## Onde ficam os arquivos

| Local | Função |
| --- | --- |
| `%USERPROFILE%\AppData\LocalLow\Jundroo\SimpleRockets 2\UserInterface\Overrides` | Recebe os 67 arquivos XML de interface, com a estrutura de subpastas mantida. |
| `SimpleRockets2_Data\resources.assets` | Recebe um delta binário aplicado ao arquivo original. O delta altera dois recursos de texto, `VizzyToolbox` e `Levels`, para manter os blocos e as descrições das missões traduzidos. |
| `SimpleRockets2_Data\Managed\SimpleRockets2.dll`, `SimpleRockets2_Data\Managed\ModApi.dll` e `SimpleRockets2_Data\level2` | A edição otimizada usa os três arquivos originais do jogo. A restauração deles ocorre durante a troca da edição estendida. |
| `_backup_idioma_original` | Guarda os originais necessários para restauração, com a estrutura de subpastas do jogo. |

O jogo usa o próprio carregador de interface para ler os XML do perfil. As bibliotecas que executam os blocos do Vizzy permanecem originais. O aplicador mantém `Settings.xml`, foguetes e mundos intactos. [Documentação da Jundroo sobre substituições de interface](https://www.simplerockets.com/Releases/View/58569).

A pasta de interface pertence à conta do Windows. Se duas instalações do jogo lerem o mesmo perfil, instalar ou remover os XML pode mudar a interface das duas.

## Teste de desempenho

O teste comparou as edições na mesma cena do **Tutorial de voo**, com o foguete parado na plataforma de lançamento. Foi usado um notebook conectado à tomada com GPU GeForce RTX 4050, resolução **1920 × 1080**, **MSAA 8×** e as mesmas opções de qualidade alta em todas as rodadas.

Cada rodada teve 12 segundos de espera após carregar a cena e 18 segundos de medição. Uma rotina igual em todas as cópias de teste registrou os intervalos entre quadros no fim de cada frame da Unity. O cálculo da média usa a quantidade de quadros dividida pelo tempo medido.

| Variante | FPS médio ↑ | Tempo de quadro no percentil 99 ↓ | Quadros acima de 33,3 ms ↓ |
| --- | ---: | ---: | ---: |
| Original em inglês | 84,7 | 23,5 ms | 1 |
| Tradução estendida | 49,2 | 29,7 ms | 6 |
| Apenas os XML de interface | 87,7 | 23,7 ms | 0 |
| **Edição otimizada publicada** | **95,1** | **20,6 ms** | **0** |

O percentil 99 indica o tempo abaixo do qual ficaram aproximadamente 99% dos quadros. Quadros acima de 33,3 ms ajudam a identificar pausas mais longas mesmo em uma sessão com boa média.

A queda da edição estendida apareceu nessa comparação, e a revisão recuperou o desempenho na cena medida. A causa exata dentro do patch estendido não foi isolada. O teste foi curto e cobriu uma única cena. FPS pode variar com a máquina, a energia, o tamanho do foguete, a fase do voo e os processos em segundo plano. A rotina de medição ficou só nas cópias de teste.

## Solução de problemas

| Sintoma | O que fazer |
| --- | --- |
| `py` ou `python` não é reconhecido | Instale o [Python 3 para Windows](https://www.python.org/downloads/windows/) e abra uma nova janela do PowerShell. Confira qual dos dois comandos está disponível. |
| O aplicador pede a pasta de `SimpleRockets2.exe` | Abra a pasta do jogo no Explorador, copie o caminho pela barra de endereço e coloque-o entre aspas no comando. |
| Um arquivo é incompatível com a versão 0.9.704.0 | Confirme a versão instalada e se há outros mods que substituem esses arquivos. Para uma cópia dessa versão com arquivos divergentes, restaure a instalação pelo seu instalador original e tente novamente. |
| O backup original está ausente ou divergente | Restaure a instalação da versão compatível pela sua fonte original. Se o aplicador ainda apontar um backup divergente, mova a pasta `_backup_idioma_original` para outro local e repita a instalação para criar um backup válido. |
| Já existe uma personalização de interface | Feche o jogo. Mova apenas o XML indicado para uma pasta de backup fora de `Overrides`, depois repita a instalação. Você pode devolvê-lo ao local original após remover o pacote. |
| A atualização do jogo voltou a mostrar textos em inglês | Confira a versão e os arquivos instalados. Um atualizador pode repor `resources.assets`, e outras versões podem carregar os XML de forma diferente. Reaplique somente se o aplicador reconhecer a versão. |
| O jogo trava mesmo com a edição otimizada | Compare a mesma cena, com a mesma nave e as mesmas opções gráficas, com o notebook na tomada. Ao relatar o problema, informe a versão do jogo, a edição da tradução, resolução, MSAA, GPU e em qual cena ocorre. |
