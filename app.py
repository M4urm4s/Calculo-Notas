from flask import Flask, render_template, request
 
app = Flask(__name__)
 
 
@app.route('/')
def index():
    return render_template('index.html')
 
 
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    if request.method == 'POST':
        nota1 = float(request.form['nota1'])
        nota2 = float(request.form['nota2'])
        nota3 = float(request.form['nota3'])
        asistencia = float(request.form['asistencia'])
 
        promedio = round((nota1 + nota2 + nota3) / 3, 1)
 
        if promedio >= 40 and asistencia >= 75:
            estado = 'Aprobado'
        else:
            estado = 'Reprobado'
 
        return render_template('resultado1.html',
                               nota1=nota1,
                               nota2=nota2,
                               nota3=nota3,
                               asistencia=asistencia,
                               promedio=promedio,
                               estado=estado)
 
    return render_template('ejercicio1.html')
 
 
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']
 
        nombres = [nombre1, nombre2, nombre3]
        nombre_mayor = max(nombres, key=len)
        cantidad = len(nombre_mayor)
 
        return render_template('resultado2.html',
                               nombres=nombres,
                               nombre_mayor=nombre_mayor,
                               cantidad=cantidad)
 
    return render_template('ejercicio2.html')
 
 
if __name__ == '__main__':
    app.run(debug=False, port=5001, host='localhost')
