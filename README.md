# just-watch-mcp

[![Soutenir sur Ko-fi](https://img.shields.io/badge/Ko--fi-Soutenir%20le%20projet-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/pierrobn)

Serveur MCP en lecture seule pour rechercher des films et des séries et savoir où les regarder. Le serveur interroge le catalogue JustWatch par pays, sans compte ni clé d'API. Ce fork reprend le projet de Karol Krizka. [Dépôt d'origine](https://github.com/kkrizka/mcp-justwatch)

## Installation

**Python 3.11 ou plus récent** est requis.

```sh
git clone https://github.com/pierro-bn/just-watch-mcp.git
cd just-watch-mcp
python -m venv .venv
```

Activez l'environnement avec `.venv\Scripts\Activate.ps1` sous PowerShell ou `source .venv/bin/activate` sous macOS/Linux, puis installez le projet.

```sh
python -m pip install -e .
```

Le client MCP lance `just-watch-mcp` ou le Python de cet environnement avec `-m mcp_justwatch`. Le serveur communique sur **stdio**. Avec uv, `uv sync --locked` installe les versions enregistrées dans `uv.lock`.

## Fonctionnalités et limites

| Outil | Utilisation |
| --- | --- |
| `search_content` | Recherche un titre par nom et affiche ses offres dans le pays demandé. Retourne jusqu'à 5 résultats par défaut, avec un maximum de 20. |
| `get_details` | Affiche la fiche et les offres d'un titre à partir de son `node_id`. Reprenez l'`Entry ID` renvoyé par la recherche. |
| `get_offers_for_countries` | Compare les offres d'un même titre dans les pays indiqués dans `countries`. |

Indiquez `country: "FR"` et `language: "fr"` pour rechercher dans le catalogue français. Par défaut, la recherche et la fiche utilisent le catalogue des États-Unis (`US`) et répondent en anglais (`en`). Le paramètre `best_only` sélectionne les meilleures offres par défaut. Passez-le à `false` pour consulter toutes les offres renvoyées par JustWatch.

Les résultats peuvent inclure la plateforme, le type d'offre (abonnement, location ou achat), la résolution, le prix et le lien. La disponibilité varie selon le pays et la date. Les tarifs et les conditions sont à vérifier chez le fournisseur.

Essayez « Où puis-je regarder *Matrix* en France ? Distingue les offres incluses dans un abonnement et celles en location. »

## Développement

Le module se trouve dans `src/mcp_justwatch.py`. Les tests couvrent les trois outils avec des réponses simulées et vérifient leur découverte au lancement sur stdio. GitHub Actions exécute la suite sous Windows et Linux.

```sh
python -m pip install -e ".[dev]"
python -m pytest
python -m ruff check .
```

## Confidentialité

Les titres recherchés et les paramètres de pays ou de langue sont envoyés à JustWatch par une bibliothèque non officielle. [Bibliothèque simple-justwatch-python-api](https://github.com/Electronic-Mango/simple-justwatch-python-api)

## Codex, Claude et ChatGPT

Les exemples utilisent un chemin Windows absolu. Adaptez-le à votre installation. Sous macOS et Linux, le Python de l'environnement se trouve dans `.venv/bin/python`.

### Codex

Ajoutez le serveur dans la configuration avec cette commande ou fusionnez le [fichier TOML d'exemple](examples/codex_config.example.toml) avec votre `config.toml`.

```sh
codex mcp add just-watch-mcp --env FASTMCP_CHECK_FOR_UPDATES=off -- "C:/mcp/just-watch-mcp/.venv/Scripts/python.exe" -m mcp_justwatch
```

Vérifiez l'entrée avec `codex mcp get just-watch-mcp`. [Guide MCP de Codex](https://developers.openai.com/codex/mcp/)

### Claude Desktop

Fusionnez l'entrée `just-watch-mcp` de l'[exemple JSON](examples/claude_desktop_config.example.json) avec votre fichier `claude_desktop_config.json`, adaptez le chemin de `command`, puis redémarrez Claude Desktop.

### Claude Code

```sh
claude mcp add --scope user --env FASTMCP_CHECK_FOR_UPDATES=off --transport stdio just-watch-mcp -- "C:/mcp/just-watch-mcp/.venv/Scripts/python.exe" -m mcp_justwatch
```

Utilisez `/mcp` dans Claude Code pour vérifier le statut. [Guide MCP de Claude Code](https://code.claude.com/docs/en/mcp)

### ChatGPT via un tunnel privé

Si votre espace ChatGPT prend en charge les tunnels MCP, reliez le serveur stdio local avec `tunnel-client`. Dans le profil du tunnel, utilisez le chemin absolu de l'exécutable `just-watch-mcp` installé dans l'environnement Python. [Guide Secure MCP Tunnel](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels)

### MCPHost

Adaptez le chemin Python dans le [fichier YAML d'exemple](examples/mcphost_config.example.yaml).

## Soutenir le projet

Vous pouvez soutenir la maintenance de ce fork avec un don facultatif. [Ko-fi](https://ko-fi.com/pierrobn)
