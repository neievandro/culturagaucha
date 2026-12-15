# Changelog

Histórico de mudanças do site Cultura Gaúcha. Formato inspirado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/).

## [1.4] - 2026-12-15

### Dicionário de Gauchês
- Adicionados 30 novos termos em 8 categorias existentes e 2 novas categorias: **Território e paisagem** (Banhado, Coxilha, Estiva, Lomba, Rincão, Sanga) e **Clima e fenômenos naturais** (Friagem, Minuano, Pampeiro).
- Novos termos distribuídos nas categorias existentes: Arribar, Bodega, Carneada, Chuleta, Colono, Encruar, Estância, Estiva, Gauderiada, Lomilho, Maragato, Matreiro, Naco, Nativismo, Nativista, Paleta, Palheiro, Parelha, Patrão, Pica-pau, Pingo, Querenciar, Rebenque, Repuntar, Xirú.
- Descrição do glossário atualizada: mais de 130 termos em 12 categorias temáticas.

### Nova página e agenda de eventos
- Criada a página **Agenda de Eventos** (`eventos.html`) com cards filtráveis por categoria, ilustrações SVG inline e ocultação automática de eventos encerrados.
- Eventos cadastrados: Natal Luz de Gramado, Natal Gaúcho de São Francisco de Paula, Rodeios Crioulos de dez/2026 e jan/2027.
- Página vinculada ao `index.html`, `turismo.html`, `mapa-do-site.html` e `sitemap.xml`.

### Instagram
- Link para `instagram.com/siteculturagaucha/` adicionado ao cabeçalho e rodapé de todas as páginas.

### Linha do tempo da Revolução Federalista
- Corrigida data e posição cronológica da Degola do Boi Preto (5 abr. 1894).
- Adicionada a Batalha de Passo Fundo (27 jun. 1894).
- Seção "Para saber mais" atualizada com fontes acadêmicas verificadas.

### Correções
- Corrigido link quebrado em `paginas/literatura/a-asa-esquerda-do-anjo.html`: `imigracao-gaucha.html` → `imigracao.html`.

### Validador (`tools/validate-site.js`)
- Exclui `paginas/historia/_template-historia.html` da contagem de páginas públicas e da verificação de links.
- Ignora hrefs que são fragmentos de código JavaScript ou placeholders (`'...`, `[...`).

### Documentação
- Criado `docs/contexto-do-site.md` com referência completa do projeto para agentes e colaboradores externos.
- `CLAUDE.md` e `AGENTS.md` reorganizados: removidas regras de fórum (movidas para `instrucoes-forum.md`), mantido apenas contexto do site.
- `.gitignore` atualizado para excluir a pasta `tmp/`; arquivos de trabalho anteriormente commitados foram removidos do repositório.

## [1.3] - 2026-07-09

### Links de pesquisa externa ("Para saber mais")
- Corrigido o link da Biblioteca Nacional Digital em todas as 142 páginas de conteúdo (caminho estava incorreto: `/acervo-digital/` → `/acervodigital/`).
- Removidos os links de busca SciELO sem resultado real (73 páginas) e simplificada a expressão de busca nas 69 páginas restantes, eliminando buscas com termos longos demais que não retornavam nada.
- Removidos os links de busca no IPHAN de 130 páginas sem relação real com o mandato do órgão (tombamento e patrimônio imaterial); mantidos apenas nas 12 páginas com vínculo comprovado (ex.: Missões Jesuíticas, Charqueadas de Pelotas, Doces de Pelotas).

### Vídeos incorporados
- Corrigido o erro 153 ("erro de configuração do player") nos vídeos do YouTube, presente em todas as páginas com vídeo incorporado.
- Substituídos por vídeos reais e verificados os 10 links de "vídeo indisponível para incorporação" (Rancheira, Chamarrita, Pezinho, Balaio, Chula, Fandango, Pajada e Trova, Gaita-Ponto, Violão Gaúcho, Música Gaúcha Contemporânea).

### Nova página
- Criada a página **Instituições da Cultura e do Tradicionalismo Gaúcho**, reunindo MTG-RS, CBTG, 35º CTG, Fundação Cultural Gaúcha, IHGRGS, Academia Rio-Grandense de Letras, IGTF e Sedac — com os devidos ajustes no hub de Patrimônio, mapa do site e sitemap.

### Correções estruturais
- Corrigido bug de HTML em 18 páginas que fazia o bloco final "Para saber mais" aparecer desalinhado, fora do card de conteúdo.
- Removidos 14 botões internos que apontavam para âncoras dentro da própria seção (links sem efeito real), em 3 páginas.

### Documentação do site
- Atualizada a página "Sobre o Site" com a descrição real da camada de segurança (Cloudflare, cabeçalhos HTTP, CSP, proteção do repositório) e o uso do Claude Code no desenvolvimento.

Nenhuma mudança estrutural de conteúdo textual — só correções de funcionamento, navegação e precisão dos links.
