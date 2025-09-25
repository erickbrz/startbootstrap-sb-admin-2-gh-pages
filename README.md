# 🚀 Sistema de Administração - Flask Dashboard

> **Uma solução completa de painel administrativo desenvolvida com Flask**

Este é um sistema de administração moderno e responsivo, construído com **Python Flask** e baseado no renomado template **SB Admin 2**. O projeto combina a robustez do backend Flask com uma interface administrativa elegante e funcional, oferecendo uma experiência completa para gestão de dados e visualizações.

## 📖 Sobre o Projeto

O **Flask Dashboard** é uma aplicação web full-stack que transforma o template estático SB Admin 2 em uma aplicação dinâmica e interativa. Com foco na usabilidade e performance, o sistema oferece:

- 🎯 **Interface Intuitiva**: Design limpo e moderno com navegação fluida
- ⚡ **Performance Otimizada**: Carregamento rápido e responsivo
- 🔧 **Altamente Configurável**: Personalizável através de variáveis de ambiente
- 📊 **Visualizações Avançadas**: Gráficos interativos e dashboards informativos
- 🛡️ **Seguro**: Implementação de boas práticas de segurança Flask

## 🚀 Características

- **Dashboard Interativo**: Painel principal com métricas e gráficos em tempo real
- **Gestão de Dados**: Tabelas dinâmicas com funcionalidades de busca e paginação
- **Componentes UI**: Botões, cards, modais e utilitários visuais
- **Gráficos**: Visualizações de dados com Chart.js
- **Responsivo**: Interface adaptável para desktop e mobile
- **Configuração Flexível**: Variáveis de ambiente para personalização

## 🎬 Demonstração

🌐 **Acesse a aplicação em:** `http://localhost:8080`

### Páginas Disponíveis:
- **Dashboard Principal** (`/`) - Visão geral com métricas e gráficos
- **Tabelas** (`/tables`) - Gestão de dados com DataTables
- **Gráficos** (`/charts`) - Visualizações com Chart.js
- **Componentes** (`/buttons`, `/cards`, `/modals`) - Elementos de UI
- **Utilitários** (`/utilities-*`) - Ferramentas de design

## 💼 Casos de Uso

Este sistema é ideal para:

- 📈 **Painéis Administrativos**: Gestão de empresas, e-commerce, SaaS
- 📊 **Dashboards Analíticos**: Visualização de métricas e KPIs
- 🏢 **Sistemas Corporativos**: CRM, ERP, gestão interna
- 📋 **Portais de Gestão**: Administração de conteúdo e usuários
- 🎓 **Projetos Educacionais**: Aprendizado de Flask e desenvolvimento web

## 📋 Pré-requisitos

- Python 3.8+
- pip (gerenciador de pacotes Python)

## 🛠️ Instalação

1. **Clone o repositório**

   ```bash
   git clone <url-do-repositorio>
   cd startbootstrap-sb-admin-2-gh-pages
   ```
2. **Crie um ambiente virtual**

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # No Windows: .venv\Scripts\activate
   ```
3. **Instale as dependências**

   ```bash
   pip install -r requirements.txt
   ```
4. **Configure as variáveis de ambiente**

   ```bash
   cp .env.example .env  # Se existir, ou crie um novo .env
   ```

## ⚙️ Configuração

Edite o arquivo `.env` com suas configurações:

```env
TITLE=Sistema de Administração
URL=http://localhost:8080
DATABASE=sqlite:///app.db
DEBUG=True
SECRET_KEY=sua-chave-secreta-aqui
FLASK_ENV=development
```

## 🚀 Execução

1. **Inicie o servidor de desenvolvimento**

   ```bash
   python app.py
   ```
2. **Acesse a aplicação**

   - Abra seu navegador em: http://localhost:8080

## 📁 Estrutura do Projeto

```
├── app.py                 # Aplicação principal Flask
├── requirements.txt       # Dependências Python
├── .env                  # Variáveis de ambiente
├── templates/            # Templates Jinja2
│   ├── base.html        # Template base
│   ├── index.html       # Dashboard principal
│   ├── tables.html      # Página de tabelas
│   ├── charts.html      # Página de gráficos
│   ├── modals.html      # Página de modais
│   └── ...
├── static/              # Arquivos estáticos
│   ├── css/            # Estilos CSS
│   ├── js/             # Scripts JavaScript
│   ├── img/            # Imagens
│   └── vendor/         # Bibliotecas externas
└── scss/               # Arquivos SASS (opcional)
```

## 🎯 Funcionalidades

### Dashboard

- Métricas em tempo real
- Gráficos interativos
- Cards informativos
- Tabelas de dados

### Páginas Disponíveis

- `/` - Dashboard principal
- `/tables` - Gestão de tabelas
- `/charts` - Visualizações gráficas
- `/buttons` - Componentes de botões
- `/cards` - Componentes de cards
- `/modals` - Componentes modais
- `/utilities-*` - Utilitários CSS

### APIs

- `/api/dashboard-data` - Dados do dashboard
- `/api/chart-data` - Dados dos gráficos
- `/api/table-data` - Dados das tabelas

## 🔧 Desenvolvimento

### Estrutura de Templates

Os templates utilizam Jinja2 e herdam de `base.html`:

```html
{% extends "base.html" %}
{% block title %}{{ app_title }} - Sua Página{% endblock %}
{% block content %}
<!-- Seu conteúdo aqui -->
{% endblock %}
```

### Adicionando Novas Rotas

```python
@app.route('/nova-pagina')
def nova_pagina():
    return render_template('nova-pagina.html')
```

### Personalizando Estilos

- Edite os arquivos SCSS em `/scss/`
- Compile com: `gulp css` (se usar Gulp)
- Ou edite diretamente `/static/css/sb-admin-2.css`

## 🌐 Deploy

### Desenvolvimento

```bash
python app.py
```

### Produção

Para produção, use um servidor WSGI como Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8080 app:app
```

## 🛠️ Tecnologias Utilizadas

### Backend
- **Flask** `2.3.3` - Framework web Python minimalista e flexível
- **python-dotenv** `1.0.0` - Gestão de variáveis de ambiente
- **Jinja2** - Engine de templates integrado ao Flask
- **Werkzeug** - Biblioteca WSGI para aplicações Python

### Frontend
- **Bootstrap** `4.6.2` - Framework CSS responsivo
- **jQuery** `3.6.0` - Biblioteca JavaScript para manipulação DOM
- **Chart.js** `2.9.4` - Biblioteca para gráficos interativos
- **DataTables** `1.10.21` - Plugin jQuery para tabelas avançadas
- **Font Awesome** `5.15.4` - Biblioteca de ícones vetoriais

### Ferramentas de Desenvolvimento
- **Sass/SCSS** - Pré-processador CSS
- **Gulp** - Automatizador de tarefas (opcional)
- **npm** - Gerenciador de pacotes Node.js (para assets frontend)

## 🤝 Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 🙏 Créditos

**Desenvolvimento:**
- Desenvolvido por **erickbrz**
- Integração Flask, APIs e configurações dinâmicas

**Template Original:**
- Template base: [SB Admin 2](https://startbootstrap.com/theme/sb-admin-2/) por Start Bootstrap
- Ícones: [Font Awesome](https://fontawesome.com/)
- Gráficos: [Chart.js](https://www.chartjs.org/)
- Framework CSS: [Bootstrap](https://getbootstrap.com/)
- 

**Desenvolvimento Flask:**

- Desenvolvido por erickbrz
- Integração Flask, APIs e configurações dinâmicas

## 📞 Suporte

Para suporte e dúvidas:

- Abra uma [issue](../../issues)
- Consulte a [documentação](../../wiki)

---

**Desenvolvido com ❤️ usando Flask e SB Admin 2**
