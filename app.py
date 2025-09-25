from flask import Flask, render_template, jsonify, request, redirect, url_for
import random
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

app = Flask(__name__)

# Configurações da aplicação usando variáveis de ambiente
app.config['TITLE'] = os.getenv('TITLE', 'SB Admin 2')
app.config['URL'] = os.getenv('URL', 'http://localhost:8080')
app.config['DATABASE'] = os.getenv('DATABASE', 'sqlite:///default.db')
app.config['DEBUG'] = os.getenv('DEBUG', 'True').lower() == 'true'
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-here')

# Context processor para disponibilizar configurações globalmente
@app.context_processor
def inject_config():
    """Injeta configurações nos templates"""
    return {
        'app_title': app.config['TITLE'],
        'app_url': app.config['URL'],
        'app_database': app.config['DATABASE']
    }

# Dados simulados para demonstração
def get_dashboard_data():
    """Gera dados simulados para o dashboard"""
    return {
        'earnings_monthly': 40000,
        'earnings_annual': 215000,
        'tasks_completion': 50,
        'pending_requests': 18,
        'recent_activities': [
            {'action': 'Novo usuário cadastrado', 'time': '2 min atrás', 'icon': 'user'},
            {'action': 'Relatório gerado', 'time': '15 min atrás', 'icon': 'file'},
            {'action': 'Backup realizado', 'time': '1 hora atrás', 'icon': 'database'},
            {'action': 'Sistema atualizado', 'time': '2 horas atrás', 'icon': 'cog'}
        ]
    }

def get_chart_data():
    """Gera dados para os gráficos"""
    # Dados para gráfico de área (últimos 12 meses)
    months = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai', 'Jun', 
              'Jul', 'Ago', 'Set', 'Out', 'Nov', 'Dez']
    area_data = [random.randint(10000, 40000) for _ in months]
    
    # Dados para gráfico de barras
    bar_data = [random.randint(1000, 8000) for _ in months]
    
    # Dados para gráfico de pizza
    pie_data = {
        'labels': ['Desktop', 'Mobile', 'Tablet'],
        'data': [55, 30, 15]
    }
    
    # Dados para vendas mensais
    monthly_sales_data = [random.randint(100, 500) for _ in months]
    
    # Dados para categorias
    categories = ['Electronics', 'Clothing', 'Books', 'Home & Garden', 'Sports']
    category_data = [random.randint(10, 50) for _ in categories]
    
    return {
        'area_chart': {'labels': months, 'data': area_data},
        'bar_chart': {'labels': months, 'data': bar_data},
        'pie_chart': pie_data,
        'monthly_sales': {'labels': months, 'data': monthly_sales_data},
        'category_chart': {'labels': categories, 'data': category_data}
    }

def get_table_data():
    """Gera dados para as tabelas"""
    employees = []
    names = ['João Silva', 'Maria Santos', 'Pedro Oliveira', 'Ana Costa', 'Carlos Ferreira']
    positions = ['Desenvolvedor', 'Designer', 'Gerente', 'Analista', 'Coordenador']
    offices = ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Porto Alegre', 'Brasília']
    
    for i in range(20):
        employees.append({
            'name': random.choice(names),
            'position': random.choice(positions),
            'office': random.choice(offices),
            'age': random.randint(22, 65),
            'start_date': (datetime.now() - timedelta(days=random.randint(30, 1000))).strftime('%d/%m/%Y'),
            'salary': random.randint(3000, 15000)
        })
    
    return employees

def get_products_data():
    """Gera dados para produtos"""
    products = []
    product_names = ['Notebook Dell', 'Mouse Logitech', 'Teclado Mecânico', 'Monitor Samsung', 
                    'Headset Gamer', 'Webcam HD', 'Impressora HP', 'Tablet iPad', 'Smartphone', 'Carregador']
    categories = ['Informática', 'Periféricos', 'Eletrônicos', 'Acessórios']
    
    for i in range(15):
        stock = random.randint(0, 50)
        products.append({
            'id': f'PRD{i+1:03d}',
            'name': random.choice(product_names),
            'category': random.choice(categories),
            'price': random.uniform(50, 2000),
            'stock': stock
        })
    return products

# Rotas principais
@app.route('/')
def index():
    """Página principal do dashboard"""
    data = get_dashboard_data()
    return render_template('index.html', **data)

@app.route('/buttons')
def buttons():
    """Página de botões"""
    return render_template('buttons.html')

@app.route('/cards')
def cards():
    """Página de cards"""
    return render_template('cards.html')

@app.route('/charts')
def charts():
    """Página de gráficos"""
    chart_data = get_chart_data()
    return render_template('charts.html', chart_data=chart_data)

@app.route('/tables')
def tables():
    """Página de tabelas"""
    employees = get_table_data()
    products = get_products_data()
    return render_template('tables.html', employees=employees, products=products)

@app.route('/utilities-color')
def utilities_color():
    """Página de utilitários de cor"""
    return render_template('utilities-color.html')

@app.route('/utilities-border')
def utilities_border():
    """Página de utilitários de borda"""
    return render_template('utilities-border.html')

@app.route('/utilities-animation')
def utilities_animation():
    """Página de utilitários de animação"""
    return render_template('utilities-animation.html')

@app.route('/utilities-other')
def utilities_other():
    """Página de outros utilitários"""
    return render_template('utilities-other.html')

@app.route('/modals')
def modals():
    """Página de modais"""
    return render_template('modals.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Página de login"""
    if request.method == 'POST':
        # Aqui você pode adicionar lógica de autenticação
        # Por enquanto, apenas redireciona para o dashboard
        return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Página de registro"""
    if request.method == 'POST':
        # Aqui você pode adicionar lógica de registro
        # Por enquanto, apenas redireciona para o login
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    """Página de recuperação de senha"""
    if request.method == 'POST':
        # Aqui você pode adicionar lógica de recuperação de senha
        # Por enquanto, apenas redireciona para o login
        return redirect(url_for('login'))
    return render_template('forgot-password.html')

@app.route('/404')
def error_404():
    """Página de erro 404"""
    return render_template('404.html')

@app.route('/blank')
def blank():
    """Página em branco"""
    return render_template('blank.html')

# APIs para dados dinâmicos
@app.route('/api/chart-data')
def api_chart_data():
    """API para dados dos gráficos"""
    return jsonify(get_chart_data())

@app.route('/api/dashboard-data')
def api_dashboard_data():
    """API para dados do dashboard"""
    return jsonify(get_dashboard_data())

@app.route('/api/table-data')
def api_table_data():
    """API para dados das tabelas"""
    return jsonify(get_table_data())

if __name__ == '__main__':
    app.run(debug=app.config['DEBUG'], host='0.0.0.0', port=8080)