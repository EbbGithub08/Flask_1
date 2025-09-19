from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return f'''
    <h1>Dyr i Norge!</h1>
    <p>Her er en liste over dyr som bor i Norge.</p>
    <ul>
        <li>Bjørn</li>
        <li>Delfin</li>
        <li>Ulv</li>
    </ul>
    '''

if __name__ == '__main__':
    app.run()