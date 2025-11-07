from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    pokemon_data = None
    error_message = None

    if request.method == 'POST':
        # obtener el nombre del Pokémon desde el formulario
        pokemon_name = request.form['pokemon_name'].lower().strip()

        # consultar la API con el nombre ingresado
        response = requests.get(f'https://pokeapi.co/api/v2/pokemon/{pokemon_name}')

        if response.status_code == 200:
            data = response.json()
            pokemon_data = {
                'name': data['name'],
                'types': [t['type']['name'] for t in data['types']],
                'moves': [m['move']['name'] for m in data['moves'][:10]],
                'front_image': data['sprites']['front_default'],
                'back_image': data['sprites']['back_default']
            }
        else:
            error_message = f"No se encontró el Pokémon '{pokemon_name}'. Verifica el nombre."

    return render_template('index.html', pokemon=pokemon_data, error=error_message)

if __name__ == '__main__':
    app.run(debug=True)
