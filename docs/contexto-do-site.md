# Contexto do Site — Cultura Gaúcha

Documento de referência para agentes e colaboradores que passam a trabalhar neste projeto.
Atualizado em: 2026-12-15. Informações técnicas verificadas no código; decisões de projeto
recuperadas do histórico de desenvolvimento são sinalizadas com `[histórico]`.

---

## Finalidade

Site estático sobre cultura, história, gastronomia, território, patrimônio e identidade do
Rio Grande do Sul. Tem **finalidade didática**: serve de demonstrador de tecnologias web
(HTML, CSS, JS, SEO, publicação estática, documentação, CI/CD) para disciplinas de TI,
Sistemas de Informação e Desenvolvimento Web. O domínio é `culturagaucha.com.br`.

---

## Tecnologias

| Camada | Escolha |
|--------|---------|
| Linguagem | HTML5, CSS3, JavaScript (sem framework) |
| Tipografia | Google Fonts: Inter, Playfair Display, Roboto |
| Mapas | Leaflet.js (páginas de mapas históricos) |
| Hospedagem | Estática; configuração Vercel presente (`*.vercel` no `.gitignore`) |
| Repositório | `https://github.com/neievandro/culturagaucha` (branch `main`) |
| CI/CD | GitHub Actions: `.github/workflows/validate.yml` roda `node tools/validate-site.js` a cada push/PR |
| Segurança | Cloudflare (CDN + cabeçalhos HTTP), CSP `[histórico]` |

Não há backend, banco de dados nem sistema de build. Tudo roda no navegador ou via Node.js
em tarefas de manutenção local.

---

## Estrutura de Arquivos

```
/                        ← raiz: hubs, páginas institucionais, funcionais e técnicas
  index.html             ← página inicial (hub principal)
  historia.html          ← hub História
  cultura.html           ← hub Cultura
  culinaria.html         ← hub Gastronomia
  territorio.html        ← hub Território
  turismo.html           ← hub Turismo
  patrimonio.html        ← hub Patrimônio
  eventos.html           ← Agenda de Eventos (criada nov/2026)
  busca.html             ← busca local (funcional)
  mapa-do-site.html      ← índice completo (funcional)
  sobre-o-site.html      ← institucional
  licenca.html           ← institucional
  privacidade.html       ← institucional
  governanca.html        ← institucional
  404.html               ← técnica, fora do sitemap
  template.html          ← modelo de página, fora do sitemap
  sitemap.xml            ← 232 URLs (verificado em nov/2026)
  robots.txt             ← libera indexação, referencia sitemap

assets/
  css/styles.css         ← estilos globais únicos
  js/script.js           ← busca, menu, tema escuro, linha do tempo, etc.
  img/                   ← favicon-mate.png, favicon.png, fundo.webp

paginas/                 ← todas as páginas de conteúdo (~155 páginas)
  contos/                ← 7 páginas (Simões Lopes Neto etc.)
  cultura/               ← 15 páginas
  economia/              ← 7 páginas
  esporte/               ← 8 páginas
  gastronomia/           ← 16 páginas
  historia/              ← 12 páginas
  linguagem/             ← 3 páginas
  literatura/            ← 5 páginas
  meio-ambiente/         ← 4 páginas
  midia/                 ← 3 páginas
  municipios/            ← 11 páginas
  musica-danca/          ← 19 páginas
  patrimonio/            ← 8 páginas
  personalidades/        ← 9 páginas
  simbolos/              ← 4 páginas
  sociedade/             ← 5 páginas
  temas/                 ← 2 páginas (Revolução Federalista: mapa + linha do tempo)
  territorio/            ← 12 páginas
  lendas-do-sul/         ← pasta presente no disco
  tempo-e-vento/         ← pasta presente no disco

docs/                    ← documentação do projeto
  guia-editorial.md      ← padrões de conteúdo, fontes, imagens, links
  taxonomia.md           ← tipos de página e temas
  publicacao.md          ← checklist e comandos de validação
  roteiro-didatico.md    ← sugestões pedagógicas
  auditoria-profundidade.md ← gerado por tools/audit-content-depth.js
  contexto-do-site.md    ← este arquivo

tools/                   ← scripts Node.js de manutenção
  validate-site.js       ← validação antes de publicar (roda no CI)
  audit-content-depth.js ← auditoria de profundidade de conteúdo
  stamp-review-dates.js  ← carimba datas de revisão nas páginas
  gerar-taxonomia-paginas.js
  legacy/                ← scripts antigos (só referência)

tmp/                     ← excluído do Git (.gitignore); arquivos de trabalho local
```

---

## Identidade Visual

- **Paleta principal**: cores da bandeira do RS — verde `#0a4f32`, vermelho `#c1121f`, amarelo/dourado `#dda15e`.
- **Tema escuro**: classe `.dark-theme` no `<body>`; variáveis CSS redefinidas em bloco `.dark-theme { }`.
- **Tipografia**: Inter (corpo), Playfair Display (títulos de destaque), Roboto (alternativa).
- **Layout**: container max-width 1200px, padding lateral 24px.
- **Cards de navegação**: `.card-btn` com ícone emoji + texto.
- **Sombras e bordas**: variáveis `--shadow-sm/md/lg` e `--radius-sm/md/lg`.

---

## Padrão de Página

Toda página pública segue esta estrutura HTML:

```html
<header class="top-header">   ← links: Governo RS · MTG · Instagram
<nav class="main-nav">        ← menu principal (8 itens)
<header class="page-header">  ← h1 + subtítulo da página
<main>                        ← conteúdo
<footer>                      ← rodapé com copyright e links
<script src="./assets/js/script.js" defer>
```

**Itens obrigatórios no `<head>`**:
- `<meta charset="UTF-8">`
- `<meta name="viewport" ...>`
- `<title>` específico
- `<link rel="stylesheet" href="...assets/css/styles.css">`
- `<link rel="icon" href="...assets/img/favicon-mate.png">`
- `<link rel="canonical" href="https://culturagaucha.com.br/[caminho]">` (sem `www`)

**Páginas de conteúdo** (`paginas/`) devem incluir ainda:
- `<p class="revisao-editorial" data-revisao="1">Última revisão: DD/MM/AAAA</p>` no início do `.content-wrapper`
- Breadcrumb (`<nav aria-label="Localização...">`)
- Bloco "Para saber mais" / fontes ao final
- Bloco "Como citar esta página" (gerado automaticamente pelo JS)

**Caminhos relativos**: páginas em `paginas/subpasta/` usam `../../assets/css/styles.css`,
`../../assets/js/script.js`, e links para hubs como `../../historia.html`.

---

## JavaScript Principal (`assets/js/script.js`)

Funcionalidades implementadas (verificadas no arquivo):
- Índice de busca local (`sitePages[]`) com ~170+ entradas
- Menu responsivo (toggle mobile)
- Destaque da página ativa no menu (`.active`)
- Tema escuro (toggle + localStorage)
- Linha do tempo interativa (componente reutilizável)
- Mapas Leaflet (páginas específicas)
- Botão "voltar ao topo"
- Geração automática do bloco "Como citar esta página"

---

## Eventos (`eventos.html`)

Página criada em novembro/2026 `[histórico]`. Funcionalidades:
- Array `var eventos = [...]` com objetos contendo: `titulo`, `categoria`, `local`, `data_inicio`, `data_fim`, `data_exibicao`, `desc`, `url`, `url_label`, `ilustracao`.
- Renderização via JS: cards com filtro por categoria (`data-ev-filtro`).
- Eventos com `data_fim` anterior à data atual são automaticamente ocultados (`data-passado="true"`).
- Ilustrações: 4 SVGs inline via `<template>` — `svg-natal-luz`, `svg-natal-gaucho`, `svg-rodeio-serra`, `svg-rodeio-pampa`.
- Categorias CSS: `.cat-natal` (fundo escuro/amarelo), `.cat-rodeio` (fundo marrom/trigo).
- Para adicionar eventos: inserir objeto no array `eventos` antes do fechamento `];`.

---

## Links no Cabeçalho e Rodapé (site-wide)

O cabeçalho (`.top-header`) de todas as páginas contém:
```
Governo do RS · MTG · Instagram
```

O rodapé contém:
```
© 2024 Cultura Gaúcha ... Contato: admin@culturagaucha.com.br · Instagram
```

**Atenção**: alterar esses elementos exige atualização em ~230+ arquivos HTML. Use substituição
em massa (PowerShell `[System.IO.File]::ReadAllText/WriteAllText` ou similar) `[histórico]`.

---

## Regras de SEO e Publicação

- Canonicals sempre `https://culturagaucha.com.br/` **sem** `www`.
- `sitemap.xml`: somente páginas públicas; excluir `404.html`, `template.html`, backups.
- Links externos: sempre `target="_blank" rel="noopener noreferrer"`.
- Imagens: `alt` descritivo, `loading="lazy"`, legenda com crédito, `<figure class="imagem-ilustrativa">`.
- Não duplicar conteúdo entre páginas.
- Receitas/pratos ficam em páginas dedicadas, **não** no hub `culinaria.html`.

---

## Tom e Conteúdo

- Português do Brasil; tom educativo, claro, acessível, sem linguagem promocional excessiva.
- Evitar reduzir a cultura gaúcha a imagem única, heroica ou folclórica.
- Reconhecer diversidade regional, indígena, negra, feminina, urbana, rural, fronteiriça e contemporânea.
- Fontes confiáveis: IBGE, Governo RS, arquivos públicos, museus, universidades, bibliotecas digitais.
- Histórico: correções de precisão foram feitas nas páginas da Revolução Federalista (mapa e linha do tempo) com fontes acadêmicas e datas verificadas `[histórico]`.

---

## Comandos Úteis

```powershell
# Validar antes de publicar (também roda no CI a cada push)
node tools/validate-site.js

# Atualizar datas de revisão editorial nas páginas
node tools/stamp-review-dates.js

# Gerar relatório de profundidade de conteúdo
node tools/audit-content-depth.js

# Verificar sintaxe do JS manualmente
node --check "assets/js/script.js"

# Publicar: commit e push para main (CI valida automaticamente)
git add <arquivos>
git commit -m "Descrição"
git push origin main
```

---

## Regras de Commit/Push

> **Nunca commitar nem fazer push sem autorização explícita do proprietário.**
> Aguardar "Pode fazer o commit e o push." antes de executar.

---

## Funcionalidades Concluídas `[histórico]`

- Site estático completo com ~232 páginas HTML públicas
- Busca local JS (sem backend)
- Tema escuro
- Linha do tempo interativa (Revolução Farroupilha, Revolução Federalista)
- Mapa Leaflet da Revolução Federalista com marcadores e popups
- Página de Agenda de Eventos (`eventos.html`) com SVGs ilustrativos e filtros
- Link do Instagram em header e footer de todas as páginas
- CI/CD via GitHub Actions
- Scripts de manutenção (validação, auditoria de profundidade, carimbagem de datas)
- Correções históricas na linha do tempo da Revolução Federalista (Degola do Boi Preto, Batalha de Passo Fundo)
- Dicionário de Gauchês ampliado: 30 novos termos, 2 novos temas (Território e paisagem; Clima e fenômenos naturais), totalizando mais de 130 termos em 12 categorias
- `docs/contexto-do-site.md` criado como referência para agentes externos
- `CLAUDE.md` e `AGENTS.md` reorganizados: removidas regras de fórum, mantido contexto do site
- Validador (`tools/validate-site.js`) melhorado: exclui `_template-historia.html` da contagem e ignora hrefs de fragmentos JS/placeholders

---

## Pendências Conhecidas `[histórico]`

- Agenda de Eventos (`eventos.html`): eventos de dezembro/2026 e janeiro/2027 cadastrados.
  Após jan/2027, adicionar novos eventos para manter a agenda relevante.
- Alunos não localizados na plataforma de correção (ver memória do projeto).
- Algumas pastas em `paginas/` (`lendas-do-sul/`, `tempo-e-vento/`) existem no disco
  mas não foram inspecionadas nesta sessão — verificar se têm conteúdo pendente.

---

## Arquivos que NÃO devem ser alterados neste contexto

- `instrucoes-forum.md` — regras de correção de fóruns da Plataforma A (uso pelo proprietário; não relacionado ao desenvolvimento do site)

---

## Referências Internas

| Documento | Conteúdo |
|-----------|----------|
| `docs/guia-editorial.md` | Padrões de escrita, fontes, imagens, links |
| `docs/taxonomia.md` | Tipos de página e temas |
| `docs/publicacao.md` | Checklist completo de publicação |
| `docs/roteiro-didatico.md` | Uso pedagógico do site |
| `docs/auditoria-profundidade.md` | Páginas mais rasas (candidatas a aprofundamento) |
| `README.md` | Visão geral técnica e lista de scripts |
| `CHANGELOG.md` | Histórico de versões |
