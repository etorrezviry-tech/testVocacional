from flask import Flask, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from collections import defaultdict
import random


# ============================================================
# CREAR APLICACIÓN
# ============================================================

app = Flask(__name__)


# ============================================================
# CONFIGURACIÓN
# ============================================================

app.secret_key = 'mi-clave-secreta-test-vocacional-2024'

app.config['SQLALCHEMY_DATABASE_URI'] = (
    'mysql+pymysql://root:@localhost:3306/test_vocacional'
)

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


# ============================================================
# INICIALIZAR BASE DE DATOS
# ============================================================

db = SQLAlchemy(app)


# ============================================================
# MODELOS
# ============================================================

class AreaVocacional(db.Model):

    __tablename__ = 'areas_vocacionales'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nombre = db.Column(
        db.String(100),
        nullable=False
    )

    descripcion = db.Column(
        db.Text
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


class Carrera(db.Model):

    __tablename__ = 'carreras'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nombre = db.Column(
        db.String(150),
        nullable=False
    )

    descripcion = db.Column(
        db.Text
    )

    area_id = db.Column(
        db.Integer,
        db.ForeignKey('areas_vocacionales.id')
    )


class Pregunta(db.Model):

    __tablename__ = 'preguntas'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    texto = db.Column(
        db.Text,
        nullable=False
    )

    area_id = db.Column(
        db.Integer,
        db.ForeignKey('areas_vocacionales.id')
    )


class Usuario(db.Model):

    __tablename__ = 'usuarios'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    nombre = db.Column(
        db.String(100)
    )

    email = db.Column(
        db.String(100)
    )

    edad = db.Column(
        db.Integer
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )


class Respuesta(db.Model):

    __tablename__ = 'respuestas'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey('usuarios.id')
    )

    pregunta_id = db.Column(
        db.Integer,
        db.ForeignKey('preguntas.id')
    )

    puntuacion = db.Column(
        db.Integer
    )


class Resultado(db.Model):

    __tablename__ = 'resultados'

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey('usuarios.id')
    )

    area_id = db.Column(
        db.Integer,
        db.ForeignKey('areas_vocacionales.id')
    )

    puntuacion_total = db.Column(
        db.Integer
    )

    porcentaje = db.Column(
        db.Numeric(5, 2)
    )


# ============================================================
# INICIO
# ============================================================

@app.route('/')
def index():

    return '''
    <!DOCTYPE html>

    <html lang="es">

    <head>

        <meta charset="UTF-8">

        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <title>Test Vocacional</title>

        <link
            href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
            rel="stylesheet"
        >

        <link
            rel="stylesheet"
            href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css"
        >

        <style>

            * {
                box-sizing: border-box;
            }

            body {

                margin: 0;

                min-height: 100vh;

                font-family: Arial, sans-serif;

                background:
                    linear-gradient(
                        135deg,
                        #EAF4FF,
                        #F8FBFF,
                        #EEF2FF
                    );

                display: flex;

                justify-content: center;

                align-items: center;

                padding: 30px;

            }


            .contenedor-principal {

                width: 1050px;

                max-width: 100%;

                min-height: 560px;

                display: flex;

                background: white;

                border-radius: 30px;

                overflow: hidden;

                box-shadow:
                    0 20px 50px
                    rgba(100, 116, 139, 0.18);

            }


            /* ==========================
               LADO IZQUIERDO
            ========================== */

            .lado-logo {

                width: 45%;

                padding: 50px 40px;

                display: flex;

                flex-direction: column;

                justify-content: center;

                align-items: center;

                text-align: center;

                background:
                    linear-gradient(
                        135deg,
                        #DBEAFE,
                        #EDE9FE
                    );

            }


            .logo {

                width: 210px;

                height: 210px;

                object-fit: contain;

                margin-bottom: 25px;

                filter:
                    drop-shadow(
                        0 10px 20px
                        rgba(59, 130, 246, 0.25)
                    );

            }


            .titulo-logo {

                color: #1E3A8A;

                font-size: 35px;

                font-weight: bold;

                margin-bottom: 15px;

            }


            .descripcion-logo {

                color: #475569;

                font-size: 17px;

                line-height: 1.6;

                max-width: 360px;

            }


            /* ==========================
               LADO DERECHO
            ========================== */

            .lado-formulario {

                width: 55%;

                padding: 55px;

                display: flex;

                flex-direction: column;

                justify-content: center;

            }


            .titulo-formulario {

                font-size: 32px;

                font-weight: bold;

                color: #2563EB;

                margin-bottom: 10px;

            }


            .subtitulo {

                color: #64748B;

                margin-bottom: 30px;

            }


            .form-label {

                color: #334155;

                font-weight: bold;

                margin-bottom: 8px;

            }


            .input-container {

                position: relative;

                margin-bottom: 22px;

            }


            .input-icon {

                position: absolute;

                left: 17px;

                top: 50%;

                transform: translateY(-50%);

                color: #3B82F6;

                font-size: 20px;

            }


            .form-control {

                height: 55px;

                padding-left: 50px;

                border-radius: 14px;

                border:
                    2px solid #E2E8F0;

                background: #F8FAFC;

                color: #334155;

                transition: 0.3s;

            }


            .form-control:focus {

                border-color: #60A5FA;

                background: white;

                box-shadow:
                    0 0 0 4px
                    rgba(96, 165, 250, 0.15);

            }


            .btn-comenzar {

                width: 100%;

                height: 58px;

                border: none;

                border-radius: 15px;

                color: white;

                font-size: 17px;

                font-weight: bold;

                background:
                    linear-gradient(
                        135deg,
                        #3B82F6,
                        #6366F1
                    );

                box-shadow:
                    0 10px 20px
                    rgba(59, 130, 246, 0.25);

                transition: 0.3s;

            }


            .btn-comenzar:hover {

                transform:
                    translateY(-3px);

                background:
                    linear-gradient(
                        135deg,
                        #2563EB,
                        #4F46E5
                    );

            }


            /* ==========================
               RESPONSIVE
            ========================== */

            @media (max-width: 768px) {

                .contenedor-principal {

                    flex-direction: column;

                }


                .lado-logo {

                    width: 100%;

                    padding: 40px 25px;

                }


                .lado-formulario {

                    width: 100%;

                    padding: 40px 25px;

                }


                .logo {

                    width: 150px;

                    height: 150px;

                }

            }

        </style>

    </head>


    <body>


        <div class="contenedor-principal">


            <!-- ======================
                 LOGO IZQUIERDO
            ======================= -->

            <div class="lado-logo">

                <img
                    src="/static/img/logo.png"
                    alt="Logo ITSJC"
                    class="logo"
                >

                <h1 class="titulo-logo">

                    Test Vocacional

                </h1>

                <p class="descripcion-logo">

                    Descubre qué área profesional se
                    relaciona más con tus intereses,
                    habilidades y preferencias.

                </p>

            </div>


            <!-- ======================
                 FORMULARIO DERECHO
            ======================= -->

            <div class="lado-formulario">

                <h2 class="titulo-formulario">

                    ¡Comencemos!

                </h2>

                <p class="subtitulo">

                    Completa tus datos antes de iniciar
                    el Test Vocacional.

                </p>


                <form
                    method="POST"
                    action="/iniciar_test"
                >


                    <label class="form-label">

                        Nombre completo

                    </label>

                    <div class="input-container">

                        <i
                            class="bi bi-person input-icon"
                        ></i>

                        <input
                            type="text"
                            name="nombre"
                            class="form-control"
                            placeholder="Ingresa tu nombre"
                            required
                        >

                    </div>



                    <label class="form-label">

                        Correo electrónico

                    </label>

                    <div class="input-container">

                        <i
                            class="bi bi-envelope input-icon"
                        ></i>

                        <input
                            type="email"
                            name="email"
                            class="form-control"
                            placeholder="Ingresa tu correo"
                            required
                        >

                    </div>



                    <label class="form-label">

                        Edad

                    </label>

                    <div class="input-container">

                        <i
                            class="bi bi-calendar3 input-icon"
                        ></i>

                        <input
                            type="number"
                            name="edad"
                            class="form-control"
                            placeholder="Ingresa tu edad"
                            min="15"
                            max="100"
                            required
                        >

                    </div>



                    <button
                        type="submit"
                        class="btn-comenzar"
                    >

                        Comenzar Test

                        <i class="bi bi-arrow-right"></i>

                    </button>


                </form>

            </div>


        </div>


    </body>

    </html>
    '''


# ============================================================
# INICIAR TEST
# ============================================================

@app.route('/iniciar_test', methods=['POST'])
def iniciar_test():

    session['nombre'] = request.form['nombre']

    session['email'] = request.form['email']

    session['edad'] = request.form['edad']


    # OBTENER TODAS LAS PREGUNTAS

    preguntas = Pregunta.query.all()


    # MEZCLAR LAS PREGUNTAS

    random.shuffle(preguntas)


    # GUARDAR EL NUEVO ORDEN

    session['preguntas'] = [

        pregunta.id

        for pregunta in preguntas

    ]


    session['pregunta_actual'] = 0

    session['total_preguntas'] = len(preguntas)

    session['respuestas'] = {}


    return redirect(
        url_for('test')
    )


# ============================================================
# MOSTRAR PREGUNTAS
# ============================================================

@app.route('/test')
def test():

    if 'nombre' not in session:

        return redirect(
            url_for('index')
        )


    pregunta_actual = session.get(
        'pregunta_actual',
        0
    )


    lista_preguntas = session.get(
        'preguntas',
        []
    )


    # SI TERMINÓ EL TEST

    if pregunta_actual >= len(lista_preguntas):

        return redirect(
            url_for('procesar_resultados')
        )


    pregunta_id = lista_preguntas[
        pregunta_actual
    ]


    pregunta = Pregunta.query.get(
        pregunta_id
    )


    progreso = (
        (pregunta_actual + 1)
        /
        len(lista_preguntas)
    ) * 100


    return f'''
    <!DOCTYPE html>

    <html lang="es">

    <head>

        <meta charset="UTF-8">

        <meta
            name="viewport"
            content="width=device-width, initial-scale=1.0"
        >

        <title>
            Pregunta {pregunta_actual + 1}
        </title>


        <link
            href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
            rel="stylesheet"
        >


        <style>

            * {{
                box-sizing: border-box;
            }}


            body {{

                margin: 0;

                min-height: 100vh;

                font-family: Arial, sans-serif;

                background:
                    linear-gradient(
                        135deg,
                        #EAF4FF,
                        #F8FAFC,
                        #EEF2FF
                    );

                display: flex;

                align-items: center;

                justify-content: center;

                padding: 25px;

            }}


            .contenedor {{

                width: 850px;

                max-width: 100%;

                background: white;

                padding: 45px;

                border-radius: 30px;

                box-shadow:
                    0 20px 45px
                    rgba(100, 116, 139, 0.15);

            }}


            .numero-pregunta {{

                display: inline-block;

                padding: 8px 20px;

                border-radius: 30px;

                background: #DBEAFE;

                color: #2563EB;

                font-weight: bold;

                margin-bottom: 20px;

            }}


            .titulo {{

                color: #1E3A8A;

                font-size: 30px;

                font-weight: bold;

            }}


            .progress {{

                height: 14px;

                border-radius: 20px;

                background: #E2E8F0;

                margin: 20px 0 35px;

            }}


            .progress-bar {{

                border-radius: 20px;

                background:
                    linear-gradient(
                        90deg,
                        #3B82F6,
                        #6366F1
                    );

            }}


            .pregunta {{

                color: #1E293B;

                font-size: 25px;

                line-height: 1.5;

                margin-bottom: 30px;

            }}


            .opcion {{

                display: flex;

                align-items: center;

                gap: 15px;

                padding: 18px 20px;

                margin-bottom: 14px;

                border:
                    2px solid #E2E8F0;

                border-radius: 16px;

                background: #F8FAFC;

                color: #334155;

                cursor: pointer;

                transition: 0.25s;

            }}


            .opcion:hover {{

                background: #EFF6FF;

                border-color: #93C5FD;

                transform:
                    translateX(5px);

            }}


            .opcion input {{

                width: 20px;

                height: 20px;

                accent-color: #3B82F6;

            }}


            .btn-siguiente {{

                border: none;

                padding: 14px 35px;

                border-radius: 14px;

                color: white;

                font-size: 16px;

                font-weight: bold;

                background:
                    linear-gradient(
                        135deg,
                        #3B82F6,
                        #6366F1
                    );

                transition: 0.3s;

            }}


            .btn-siguiente:hover {{

                transform:
                    translateY(-3px);

                background:
                    linear-gradient(
                        135deg,
                        #2563EB,
                        #4F46E5
                    );

            }}


            @media (max-width: 576px) {{

                .contenedor {{

                    padding: 28px 20px;

                }}


                .pregunta {{

                    font-size: 20px;

                }}

            }}

        </style>

    </head>


    <body>


        <div class="contenedor">


            <div class="numero-pregunta">

                Pregunta
                {pregunta_actual + 1}
                de
                {len(lista_preguntas)}

            </div>


            <h1 class="titulo">

                Test Vocacional

            </h1>


            <div class="progress">

                <div
                    class="progress-bar"
                    style="width:{progreso}%"
                >

                    {progreso:.0f}%

                </div>

            </div>


            <h2 class="pregunta">

                {pregunta.texto}

            </h2>


            <form
                method="POST"
                action="/responder"
            >


                <input
                    type="hidden"
                    name="pregunta_id"
                    value="{pregunta.id}"
                >


                <label class="opcion">

                    <input
                        type="radio"
                        name="puntuacion"
                        value="1"
                        required
                    >

                    Muy en desacuerdo

                </label>


                <label class="opcion">

                    <input
                        type="radio"
                        name="puntuacion"
                        value="2"
                    >

                    En desacuerdo

                </label>


                <label class="opcion">

                    <input
                        type="radio"
                        name="puntuacion"
                        value="3"
                    >

                    Neutral

                </label>


                <label class="opcion">

                    <input
                        type="radio"
                        name="puntuacion"
                        value="4"
                    >

                    De acuerdo

                </label>


                <label class="opcion">

                    <input
                        type="radio"
                        name="puntuacion"
                        value="5"
                    >

                    Muy de acuerdo

                </label>


                <div class="text-end mt-4">

                    <button
                        type="submit"
                        class="btn-siguiente"
                    >

                        Siguiente

                        →

                    </button>

                </div>


            </form>


        </div>


    </body>

    </html>
    '''


# ============================================================
# GUARDAR RESPUESTAS
# ============================================================

@app.route('/responder', methods=['POST'])
def responder():

    if 'respuestas' not in session:

        session['respuestas'] = {}


    pregunta_id = request.form[
        'pregunta_id'
    ]


    puntuacion = int(
        request.form['puntuacion']
    )


    session['respuestas'][
        pregunta_id
    ] = puntuacion


    session['pregunta_actual'] = (

        session.get(
            'pregunta_actual',
            0
        )

        + 1

    )


    session.modified = True


    return redirect(
        url_for('test')
    )


# ============================================================
# PROCESAR RESULTADOS
# ============================================================

@app.route('/procesar_resultados')
def procesar_resultados():

    if 'respuestas' not in session:

        return redirect(
            url_for('index')
        )


    # ========================================================
    # CREAR USUARIO
    # ========================================================

    usuario = Usuario(

        nombre=session['nombre'],

        email=session['email'],

        edad=int(
            session['edad']
        )

    )


    db.session.add(usuario)

    db.session.commit()


    # ========================================================
    # GUARDAR RESPUESTAS
    # ========================================================

    for pregunta_id, puntuacion in session[
        'respuestas'
    ].items():

        respuesta = Respuesta(

            usuario_id=usuario.id,

            pregunta_id=int(
                pregunta_id
            ),

            puntuacion=puntuacion

        )


        db.session.add(respuesta)


    # ========================================================
    # CALCULAR RESULTADOS POR ÁREA
    # ========================================================

    puntuaciones_areas = defaultdict(int)

    areas_preguntas = defaultdict(int)


    for pregunta_id, puntuacion in session[
        'respuestas'
    ].items():

        pregunta = Pregunta.query.get(
            int(pregunta_id)
        )


        if pregunta:

            puntuaciones_areas[
                pregunta.area_id
            ] += puntuacion


            areas_preguntas[
                pregunta.area_id
            ] += 1


    resultados = []


    for area_id, puntuacion_total in (
        puntuaciones_areas.items()
    ):


        max_puntuacion = (

            areas_preguntas[area_id]

            * 5

        )


        porcentaje = (

            puntuacion_total

            / max_puntuacion

        ) * 100


        resultado = Resultado(

            usuario_id=usuario.id,

            area_id=area_id,

            puntuacion_total=puntuacion_total,

            porcentaje=porcentaje

        )


        db.session.add(resultado)


        area = AreaVocacional.query.get(
            area_id
        )


        carreras = Carrera.query.filter_by(

            area_id=area_id

        ).all()


        resultados.append(

            (
                area,
                porcentaje,
                carreras
            )

        )


    # ========================================================
    # ORDENAR RESULTADOS
    # ========================================================

    resultados.sort(

        key=lambda x: x[1],

        reverse=True

    )


    # ========================================================
    # OBTENER MEJOR RESULTADO
    # ========================================================

    if resultados:

        mejor_area, mejor_porcentaje, carreras = (
            resultados[0]
        )

    else:

        db.session.commit()

        return '''

        <h2
            style="
                text-align:center;
                font-family:Arial;
                margin-top:50px;
            "
        >

            No se pudieron calcular los resultados.

        </h2>

        '''


    # ========================================================
    # GUARDAR TODO
    # ========================================================

    db.session.commit()


    # ========================================================
    # CARRERA GANADORA
    # ========================================================

    if carreras:

        carrera = carreras[0]

        nombre_carrera = carrera.nombre

        descripcion_carrera = carrera.descripcion

    else:

        nombre_carrera = (
            'No se encontró una carrera asociada'
        )

        descripcion_carrera = (
            'No existe una carrera registrada para esta área.'
        )


    # ========================================================
    # CONTAR LAS RESPUESTAS
    # ========================================================

    respuestas = list(
        session['respuestas'].values()
    )


    total_respuestas = len(respuestas)


    cantidad_1 = respuestas.count(1)

    cantidad_2 = respuestas.count(2)

    cantidad_3 = respuestas.count(3)

    cantidad_4 = respuestas.count(4)

    cantidad_5 = respuestas.count(5)


    # ========================================================
    # CALCULAR PORCENTAJE DE CADA RESPUESTA
    # ========================================================

    if total_respuestas > 0:

        porcentaje_1 = (
            cantidad_1
            /
            total_respuestas
        ) * 100


        porcentaje_2 = (
            cantidad_2
            /
            total_respuestas
        ) * 100


        porcentaje_3 = (
            cantidad_3
            /
            total_respuestas
        ) * 100


        porcentaje_4 = (
            cantidad_4
            /
            total_respuestas
        ) * 100


        porcentaje_5 = (
            cantidad_5
            /
            total_respuestas
        ) * 100

    else:

        porcentaje_1 = 0

        porcentaje_2 = 0

        porcentaje_3 = 0

        porcentaje_4 = 0

        porcentaje_5 = 0


    # ========================================================
    # MOSTRAR RESULTADO
    # ========================================================

    return f'''
    <!DOCTYPE html>

    <html lang="es">

    <head>

        <meta charset="UTF-8">

        <meta
            name="viewport"
            content="width=device-width, initial-scale=1.0"
        >


        <title>

            Resultado del Test Vocacional

        </title>


        <link
            href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
            rel="stylesheet"
        >


        <link
            rel="stylesheet"
            href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css"
        >


        <style>

            * {{
                box-sizing: border-box;
            }}


            body {{

                margin: 0;

                min-height: 100vh;

                font-family: Arial, sans-serif;

                background:
                    linear-gradient(
                        135deg,
                        #EAF4FF,
                        #F8FAFC,
                        #EEF2FF
                    );

                padding: 40px 20px;

            }}


            .resultado {{

                width: 800px;

                max-width: 100%;

                margin: auto;

                background: white;

                padding: 50px;

                border-radius: 30px;

                box-shadow:
                    0 20px 50px
                    rgba(100, 116, 139, 0.16);

            }}


            .icono-resultado {{

                width: 100px;

                height: 100px;

                margin: 0 auto 20px;

                display: flex;

                justify-content: center;

                align-items: center;

                border-radius: 50%;

                font-size: 48px;

                background: #DBEAFE;

            }}


            .titulo {{

                text-align: center;

                color: #1E3A8A;

                font-size: 35px;

                font-weight: bold;

            }}


            .nombre {{

                text-align: center;

                color: #64748B;

                font-size: 18px;

                margin-bottom: 25px;

            }}


            .mensaje {{

                text-align: center;

                color: #64748B;

                font-size: 17px;

                margin-top: 30px;

            }}


            .area {{

                text-align: center;

                color: #2563EB;

                font-size: 32px;

                font-weight: bold;

                margin: 15px 0;

            }}


            .porcentaje {{

                text-align: center;

                font-size: 65px;

                font-weight: bold;

                color: #3B82F6;

                margin: 10px 0;

            }}


            /* ==========================
               BARRA PRINCIPAL
            ========================== */

            .barra-contenedor {{

                width: 100%;

                height: 22px;

                background: #E2E8F0;

                border-radius: 30px;

                overflow: hidden;

                margin: 20px 0 10px;

            }}


            .barra-afinidad {{

                height: 100%;

                width: {mejor_porcentaje}%;

                border-radius: 30px;

                background:
                    linear-gradient(
                        90deg,
                        #3B82F6,
                        #6366F1
                    );

                transition:
                    width 1.5s ease;

            }}


            .texto-barra {{

                text-align: center;

                color: #64748B;

                margin-bottom: 35px;

            }}


            /* ==========================
               CARRERA
            ========================== */

            .carrera {{

                padding: 28px;

                border-radius: 20px;

                background: #F8FAFC;

                border:
                    1px solid #E2E8F0;

                margin-top: 25px;

                text-align: center;

            }}


            .carrera h4 {{

                color: #2563EB;

                font-weight: bold;

                margin-bottom: 15px;

            }}


            .carrera h3 {{

                color: #1E293B;

                font-weight: bold;

            }}


            .carrera p {{

                color: #64748B;

                margin-bottom: 0;

            }}


            /* ==========================
               RESUMEN DE RESPUESTAS
            ========================== */

            .resumen {{

                margin-top: 35px;

                padding: 30px;

                border-radius: 20px;

                background: #F8FAFC;

                border:
                    1px solid #E2E8F0;

            }}


            .resumen-titulo {{

                color: #1E3A8A;

                font-size: 24px;

                font-weight: bold;

                margin-bottom: 25px;

                text-align: center;

            }}


            .respuesta-item {{

                margin-bottom: 20px;

            }}


            .respuesta-cabecera {{

                display: flex;

                justify-content: space-between;

                align-items: center;

                margin-bottom: 8px;

                color: #334155;

                font-weight: bold;

            }}


            .mini-barra {{

                height: 14px;

                background: #E2E8F0;

                border-radius: 20px;

                overflow: hidden;

            }}


            .relleno-1 {{

                height: 100%;

                width: {porcentaje_1}%;

                background: #FCA5A5;

                border-radius: 20px;

            }}


            .relleno-2 {{

                height: 100%;

                width: {porcentaje_2}%;

                background: #FDBA74;

                border-radius: 20px;

            }}


            .relleno-3 {{

                height: 100%;

                width: {porcentaje_3}%;

                background: #FDE68A;

                border-radius: 20px;

            }}


            .relleno-4 {{

                height: 100%;

                width: {porcentaje_4}%;

                background: #93C5FD;

                border-radius: 20px;

            }}


            .relleno-5 {{

                height: 100%;

                width: {porcentaje_5}%;

                background: #86EFAC;

                border-radius: 20px;

            }}


            .btn-nuevo {{

                display: inline-block;

                margin-top: 35px;

                padding: 15px 35px;

                border-radius: 14px;

                color: white;

                font-weight: bold;

                text-decoration: none;

                background:
                    linear-gradient(
                        135deg,
                        #3B82F6,
                        #6366F1
                    );

                transition: 0.3s;

            }}


            .btn-nuevo:hover {{

                color: white;

                transform:
                    translateY(-3px);

                background:
                    linear-gradient(
                        135deg,
                        #2563EB,
                        #4F46E5
                    );

            }}


            @media (max-width: 576px) {{

                .resultado {{

                    padding: 30px 20px;

                }}


                .titulo {{

                    font-size: 28px;

                }}


                .area {{

                    font-size: 25px;

                }}


                .porcentaje {{

                    font-size: 52px;

                }}

            }}

        </style>

    </head>


    <body>


        <div class="resultado">


            <!-- ICONO -->

            <div class="icono-resultado">

                🎓

            </div>


            <!-- TITULO -->

            <h1 class="titulo">

                Resultado del Test Vocacional

            </h1>


            <p class="nombre">

                Resultado de:

                <strong>

                    {usuario.nombre}

                </strong>

            </p>


            <hr>


            <!-- ÁREA -->

            <p class="mensaje">

                Tu mayor afinidad vocacional es:

            </p>


            <h2 class="area">

                {mejor_area.nombre}

            </h2>


            <!-- PORCENTAJE -->

            <div class="porcentaje">

                {mejor_porcentaje:.1f}%

            </div>


            <!-- BARRA DE AFINIDAD -->

            <div class="barra-contenedor">

                <div
                    class="barra-afinidad"
                ></div>

            </div>


            <p class="texto-barra">

                Porcentaje de afinidad obtenido
                según tus respuestas.

            </p>


            <!-- CARRERA GANADORA -->

            <div class="carrera">


                <h4>

                    <i class="bi bi-award"></i>

                    Carrera recomendada

                </h4>


                <h3>

                    {nombre_carrera}

                </h3>


                <p>

                    {descripcion_carrera}

                </p>


            </div>


            <!-- RESUMEN DE RESPUESTAS -->

            <div class="resumen">


                <h3 class="resumen-titulo">

                    <i class="bi bi-bar-chart"></i>

                    Resumen de tus respuestas

                </h3>


                <!-- MUY EN DESACUERDO -->

                <div class="respuesta-item">

                    <div class="respuesta-cabecera">

                        <span>

                            Muy en desacuerdo

                        </span>

                        <span>

                            {cantidad_1}
                            respuestas
                            ({porcentaje_1:.0f}%)

                        </span>

                    </div>

                    <div class="mini-barra">

                        <div
                            class="relleno-1"
                        ></div>

                    </div>

                </div>


                <!-- EN DESACUERDO -->

                <div class="respuesta-item">

                    <div class="respuesta-cabecera">

                        <span>

                            En desacuerdo

                        </span>

                        <span>

                            {cantidad_2}
                            respuestas
                            ({porcentaje_2:.0f}%)

                        </span>

                    </div>

                    <div class="mini-barra">

                        <div
                            class="relleno-2"
                        ></div>

                    </div>

                </div>


                <!-- NEUTRAL -->

                <div class="respuesta-item">

                    <div class="respuesta-cabecera">

                        <span>

                            Neutral

                        </span>

                        <span>

                            {cantidad_3}
                            respuestas
                            ({porcentaje_3:.0f}%)

                        </span>

                    </div>

                    <div class="mini-barra">

                        <div
                            class="relleno-3"
                        ></div>

                    </div>

                </div>


                <!-- DE ACUERDO -->

                <div class="respuesta-item">

                    <div class="respuesta-cabecera">

                        <span>

                            De acuerdo

                        </span>

                        <span>

                            {cantidad_4}
                            respuestas
                            ({porcentaje_4:.0f}%)

                        </span>

                    </div>

                    <div class="mini-barra">

                        <div
                            class="relleno-4"
                        ></div>

                    </div>

                </div>


                <!-- MUY DE ACUERDO -->

                <div class="respuesta-item">

                    <div class="respuesta-cabecera">

                        <span>

                            Muy de acuerdo

                        </span>

                        <span>

                            {cantidad_5}
                            respuestas
                            ({porcentaje_5:.0f}%)

                        </span>

                    </div>

                    <div class="mini-barra">

                        <div
                            class="relleno-5"
                        ></div>

                    </div>

                </div>


            </div>


            <!-- BOTONES FINALES -->

            <div class="text-center d-flex justify-content-center gap-3 flex-wrap">
                <a href="/dashboard" class="btn-nuevo" style="margin-top:35px;">
                    <i class="bi bi-speedometer2"></i>
                    Dashboard
                </a>
                <a href="/reiniciar" class="btn-nuevo">
                    <i class="bi bi-arrow-repeat"></i>
                    Realizar Nuevo Test
                </a>
            </div>
        </div>


    </body>

    </html>
    '''


# ============================================================
# VER RESULTADO DE UN USUARIO DESDE EL DASHBOARD
# ============================================================

@app.route('/resultado/<int:usuario_id>')
def ver_resultado(usuario_id):
    usuario = Usuario.query.get_or_404(usuario_id)

    resultados_usuario = (
        Resultado.query
        .filter_by(usuario_id=usuario.id)
        .order_by(Resultado.porcentaje.desc())
        .all()
    )

    if not resultados_usuario:
        return '''
        <div style="font-family:Arial;text-align:center;margin-top:80px;">
            <h2>No existe un resultado para este usuario.</h2>
            <a href="/dashboard">Volver al Dashboard</a>
        </div>
        '''

    mejor = resultados_usuario[0]
    area = AreaVocacional.query.get(mejor.area_id)

    carreras = Carrera.query.filter_by(area_id=mejor.area_id).all()
    if carreras:
        carrera = carreras[0]
        nombre_carrera = carrera.nombre
        descripcion_carrera = carrera.descripcion
    else:
        nombre_carrera = 'No se encontró una carrera asociada'
        descripcion_carrera = 'No existe una carrera registrada para esta área.'

    respuestas_db = Respuesta.query.filter_by(usuario_id=usuario.id).all()
    respuestas = [r.puntuacion for r in respuestas_db]
    total_respuestas = len(respuestas)

    cantidades = {i: respuestas.count(i) for i in range(1, 6)}
    porcentajes = {
        i: (cantidades[i] / total_respuestas * 100) if total_respuestas else 0
        for i in range(1, 6)
    }

    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Resultado de {usuario.nombre}</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
        <style>
            * {{ box-sizing:border-box; }}
            body {{ margin:0; min-height:100vh; font-family:Arial,sans-serif; background:linear-gradient(135deg,#eaf4ff,#f8fafc,#eef2ff); padding:40px 20px; }}
            .resultado {{ width:800px; max-width:100%; margin:auto; background:white; padding:50px; border-radius:30px; box-shadow:0 20px 50px rgba(100,116,139,.16); }}
            .icono {{ width:100px;height:100px;margin:0 auto 20px;display:flex;justify-content:center;align-items:center;border-radius:50%;font-size:48px;background:#dbeafe; }}
            .titulo {{ text-align:center;color:#1e3a8a;font-size:34px;font-weight:bold; }}
            .nombre {{ text-align:center;color:#64748b;font-size:18px;margin-bottom:25px; }}
            .mensaje {{ text-align:center;color:#64748b;font-size:17px;margin-top:30px; }}
            .area {{ text-align:center;color:#2563eb;font-size:32px;font-weight:bold;margin:15px 0; }}
            .porcentaje {{ text-align:center;font-size:65px;font-weight:bold;color:#3b82f6;margin:10px 0; }}
            .barra {{ width:100%;height:22px;background:#e2e8f0;border-radius:30px;overflow:hidden;margin:20px 0 10px; }}
            .relleno {{ height:100%;width:{float(mejor.porcentaje):.2f}%;border-radius:30px;background:linear-gradient(90deg,#3b82f6,#6366f1); }}
            .texto-barra {{ text-align:center;color:#64748b;margin-bottom:35px; }}
            .carrera {{ padding:28px;border-radius:20px;background:#f8fafc;border:1px solid #e2e8f0;margin-top:25px;text-align:center; }}
            .carrera h4 {{ color:#2563eb;font-weight:bold;margin-bottom:15px; }}
            .carrera h3 {{ color:#1e293b;font-weight:bold; }}
            .carrera p {{ color:#64748b;margin-bottom:0; }}
            .resumen {{ margin-top:35px;padding:30px;border-radius:20px;background:#f8fafc;border:1px solid #e2e8f0; }}
            .resumen h3 {{ color:#1e3a8a;font-size:24px;font-weight:bold;margin-bottom:25px;text-align:center; }}
            .item {{ margin-bottom:20px; }}
            .cabecera {{ display:flex;justify-content:space-between;margin-bottom:8px;color:#334155;font-weight:bold; }}
            .mini {{ height:14px;background:#e2e8f0;border-radius:20px;overflow:hidden; }}
            .mini span {{ display:block;height:100%;border-radius:20px; }}
            .c1 {{ background:#fca5a5; }} .c2 {{ background:#fdba74; }} .c3 {{ background:#fde68a; }} .c4 {{ background:#93c5fd; }} .c5 {{ background:#86efac; }}
            .botones {{ display:flex;justify-content:center;gap:12px;flex-wrap:wrap;margin-top:35px; }}
            .btn {{ display:inline-block;padding:14px 24px;border-radius:14px;color:white;font-weight:bold;text-decoration:none;transition:.25s; }}
            .btn:hover {{ color:white;transform:translateY(-3px); }}
            .btn-dashboard {{ background:linear-gradient(135deg,#2563eb,#4f46e5); }}
            .btn-nuevo {{ background:linear-gradient(135deg,#64748b,#475569); }}
        </style>
    </head>
    <body>
        <div class="resultado">
            <div class="icono">🎓</div>
            <h1 class="titulo">Resultado del Test Vocacional</h1>
            <p class="nombre">Resultado de: <strong>{usuario.nombre}</strong></p>
            <hr>
            <p class="mensaje">La mayor afinidad vocacional de este usuario es:</p>
            <h2 class="area">{area.nombre if area else 'Sin área'}</h2>
            <div class="porcentaje">{float(mejor.porcentaje):.1f}%</div>
            <div class="barra"><div class="relleno"></div></div>
            <p class="texto-barra">Porcentaje de afinidad obtenido según sus respuestas.</p>
            <div class="carrera">
                <h4><i class="bi bi-award"></i> Carrera recomendada</h4>
                <h3>{nombre_carrera}</h3>
                <p>{descripcion_carrera}</p>
            </div>
            <div class="resumen">
                <h3><i class="bi bi-bar-chart"></i> Resumen de respuestas</h3>
                <div class="item"><div class="cabecera"><span>Muy en desacuerdo</span><span>{cantidades[1]} respuestas ({porcentajes[1]:.0f}%)</span></div><div class="mini"><span class="c1" style="width:{porcentajes[1]:.1f}%"></span></div></div>
                <div class="item"><div class="cabecera"><span>En desacuerdo</span><span>{cantidades[2]} respuestas ({porcentajes[2]:.0f}%)</span></div><div class="mini"><span class="c2" style="width:{porcentajes[2]:.1f}%"></span></div></div>
                <div class="item"><div class="cabecera"><span>Neutral</span><span>{cantidades[3]} respuestas ({porcentajes[3]:.0f}%)</span></div><div class="mini"><span class="c3" style="width:{porcentajes[3]:.1f}%"></span></div></div>
                <div class="item"><div class="cabecera"><span>De acuerdo</span><span>{cantidades[4]} respuestas ({porcentajes[4]:.0f}%)</span></div><div class="mini"><span class="c4" style="width:{porcentajes[4]:.1f}%"></span></div></div>
                <div class="item"><div class="cabecera"><span>Muy de acuerdo</span><span>{cantidades[5]} respuestas ({porcentajes[5]:.0f}%)</span></div><div class="mini"><span class="c5" style="width:{porcentajes[5]:.1f}%"></span></div></div>
            </div>
            <div class="botones">
                <a href="/dashboard" class="btn btn-dashboard"><i class="bi bi-speedometer2"></i> Dashboard</a>
                <a href="/reiniciar" class="btn btn-nuevo"><i class="bi bi-arrow-repeat"></i> Realizar Nuevo Test</a>
            </div>
        </div>
    </body>
    </html>
    '''


# ============================================================
# DASHBOARD ADMINISTRATIVO
# ============================================================

@app.route('/dashboard')

def dashboard():
    total_usuarios = Usuario.query.count()
    total_areas = AreaVocacional.query.count()
    total_carreras = Carrera.query.count()

    resultados = Resultado.query.all()
    promedio_afinidad = (
        sum(float(r.porcentaje) for r in resultados) / len(resultados)
        if resultados else 0
    )

    conteo_areas = defaultdict(int)
    for usuario in Usuario.query.all():
        mejor = (Resultado.query.filter_by(usuario_id=usuario.id)
                 .order_by(Resultado.porcentaje.desc()).first())
        if mejor:
            conteo_areas[mejor.area_id] += 1

    areas = AreaVocacional.query.all()
    nombres_areas = [area.nombre for area in areas]
    cantidades_areas = [conteo_areas.get(area.id, 0) for area in areas]

    area_ganadora = None
    cantidad_ganadora = 0
    if conteo_areas:
        area_id = max(conteo_areas, key=conteo_areas.get)
        area_ganadora = AreaVocacional.query.get(area_id)
        cantidad_ganadora = conteo_areas[area_id]

    usuarios_recientes = (Usuario.query.order_by(Usuario.created_at.desc())
                          .limit(8).all())
    datos_usuarios = []
    for usuario in usuarios_recientes:
        mejor = (Resultado.query.filter_by(usuario_id=usuario.id)
                 .order_by(Resultado.porcentaje.desc()).first())
        area = AreaVocacional.query.get(mejor.area_id) if mejor else None
        datos_usuarios.append({
            'id': usuario.id,
            'nombre': usuario.nombre,
            'email': usuario.email,
            'edad': usuario.edad,
            'fecha': usuario.created_at.strftime('%d/%m/%Y %H:%M'),
            'area': area.nombre if area else 'Sin resultado',
            'porcentaje': float(mejor.porcentaje) if mejor else 0
        })

    filas = ''.join(f'''
        <tr>
            <td><strong>{dato['nombre']}</strong></td>
            <td>{dato['email']}</td>
            <td>{dato['edad']}</td>
            <td><span class="badge area">{dato['area']}</span></td>
            <td><span class="badge porcentaje">{dato['porcentaje']:.1f}%</span></td>
            <td>{dato['fecha']}</td>
            <td><a href="/resultado/{dato['id']}" class="btn-ver"><i class="bi bi-eye-fill"></i> Ver resultado</a></td>
        </tr>
    ''' for dato in datos_usuarios)

    if not filas:
        filas = '''<tr><td colspan="6" class="vacio">
        <i class="bi bi-inbox"></i><br><br>
        Aún no existen usuarios que hayan realizado el test.
        </td></tr>'''

    return f'''
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Dashboard | Test Vocacional</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.min.css">
        <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
        <style>
            * {{ box-sizing:border-box; }}
            body {{ margin:0; font-family:Arial,sans-serif; background:#f4f7fb; color:#1e293b; }}
            .sidebar {{ position:fixed; top:0; left:0; width:260px; height:100vh; padding:30px 20px; background:linear-gradient(180deg,#1e3a8a,#312e81); color:white; display:flex; flex-direction:column; z-index:1000; }}
            .logo-dashboard {{ display:flex; align-items:center; gap:12px; font-size:22px; font-weight:bold; margin-bottom:50px; }}
            .logo-icono {{ width:48px; height:48px; border-radius:14px; background:rgba(255,255,255,.15); display:flex; align-items:center; justify-content:center; font-size:24px; }}
            .menu {{ display:flex; flex-direction:column; gap:10px; }}
            .menu a,.sidebar-footer a {{ color:rgba(255,255,255,.78); text-decoration:none; padding:14px 16px; border-radius:12px; transition:.3s; }}
            .menu a i,.sidebar-footer i {{ margin-right:10px; }}
            .menu a:hover,.menu .activo {{ background:white; color:#2563eb; font-weight:bold; }}
            .sidebar-footer {{ margin-top:auto; padding-top:20px; border-top:1px solid rgba(255,255,255,.15); }}
            .contenido {{ margin-left:260px; min-height:100vh; padding:35px; }}
            .header {{ display:flex; justify-content:space-between; align-items:center; margin-bottom:35px; }}
            .header h1 {{ margin:0; font-size:30px; font-weight:bold; }}
            .header p {{ margin:6px 0 0; color:#64748b; }}
            .fecha {{ background:white; padding:12px 18px; border-radius:14px; box-shadow:0 5px 20px rgba(0,0,0,.05); color:#64748b; }}
            .tarjeta,.panel {{ background:white; border:1px solid #edf1f7; border-radius:20px; box-shadow:0 10px 30px rgba(15,23,42,.06); }}
            .tarjeta {{ padding:25px; height:100%; transition:.3s; }}
            .tarjeta:hover {{ transform:translateY(-5px); }}
            .tarjeta-contenido {{ display:flex; justify-content:space-between; align-items:center; }}
            .tarjeta-titulo {{ color:#64748b; font-size:15px; margin-bottom:8px; }}
            .tarjeta-numero {{ font-size:34px; font-weight:bold; }}
            .tarjeta-icono {{ width:60px; height:60px; border-radius:18px; display:flex; justify-content:center; align-items:center; font-size:26px; }}
            .azul {{ background:#dbeafe; color:#2563eb; }} .morado {{ background:#ede9fe; color:#7c3aed; }} .verde {{ background:#dcfce7; color:#16a34a; }} .amarillo {{ background:#fef3c7; color:#d97706; }}
            .panel {{ padding:28px; height:100%; }}
            .panel-titulo {{ font-size:19px; font-weight:bold; margin-bottom:25px; }}
            .area-destacada {{ height:100%; padding:35px; border-radius:20px; background:linear-gradient(135deg,#2563eb,#4f46e5); color:white; }}
            .area-destacada small {{ opacity:.8; }} .area-destacada h2 {{ font-weight:bold; margin-top:12px; font-size:28px; }}
            .cantidad {{ font-size:48px; font-weight:bold; margin-top:20px; }}
            .tabla-contenedor {{ overflow-x:auto; }} table {{ width:100%; border-collapse:collapse; }}
            th {{ color:#64748b; font-size:14px; padding:15px; border-bottom:1px solid #e2e8f0; text-align:left; }}
            td {{ padding:17px 15px; border-bottom:1px solid #f1f5f9; color:#334155; }}
            .badge {{ padding:7px 12px; border-radius:20px; font-size:13px; font-weight:bold; }}
            .area {{ background:#eff6ff; color:#2563eb; }} .porcentaje {{ background:#dcfce7; color:#15803d; }}
            .btn-ver {{ display:inline-flex; align-items:center; gap:6px; padding:8px 13px; border-radius:10px; background:#2563eb; color:white; text-decoration:none; font-size:13px; font-weight:bold; transition:.25s; white-space:nowrap; }}
            .btn-ver:hover {{ background:#1d4ed8; color:white; transform:translateY(-2px); }}
            .vacio {{ text-align:center; padding:40px; color:#64748b; }} .vacio i {{ font-size:35px; }}
            @media(max-width:992px) {{ .sidebar {{ width:75px; padding:25px 12px; }} .logo-dashboard span {{ display:none; }} .logo-dashboard {{ justify-content:center; }} .menu a,.sidebar-footer a {{ font-size:0; text-align:center; padding:15px; }} .menu a i,.sidebar-footer i {{ margin:0; font-size:22px; }} .contenido {{ margin-left:75px; }} }}
            @media(max-width:768px) {{ .contenido {{ padding:25px 18px; }} .header {{ flex-direction:column; align-items:flex-start; gap:15px; }} .header h1 {{ font-size:25px; }} }}
        </style>
    </head>
    <body>
        <aside class="sidebar">
            <div class="logo-dashboard"><div class="logo-icono"><i class="bi bi-mortarboard-fill"></i></div><span>Test Vocacional</span></div>
            <nav class="menu">
                <a href="/dashboard" class="activo"><i class="bi bi-grid-fill"></i>Dashboard</a>
                <a href="/"><i class="bi bi-clipboard-check"></i>Realizar Test</a>
                <a href="#usuarios"><i class="bi bi-people-fill"></i>Usuarios</a>
                <a href="#estadisticas"><i class="bi bi-bar-chart-fill"></i>Estadísticas</a>
            </nav>
            <div class="sidebar-footer"><a href="/"><i class="bi bi-box-arrow-left"></i>Volver al inicio</a></div>
        </aside>
        <main class="contenido">
            <div class="header"><div><h1>Dashboard</h1><p>Panel de estadísticas del Test Vocacional</p></div><div class="fecha"><i class="bi bi-calendar3"></i> {datetime.now().strftime('%d/%m/%Y')}</div></div>
            <div class="row g-4 mb-4">
                <div class="col-xl-3 col-md-6"><div class="tarjeta"><div class="tarjeta-contenido"><div><div class="tarjeta-titulo">Total Usuarios</div><div class="tarjeta-numero">{total_usuarios}</div></div><div class="tarjeta-icono azul"><i class="bi bi-people-fill"></i></div></div></div></div>
                <div class="col-xl-3 col-md-6"><div class="tarjeta"><div class="tarjeta-contenido"><div><div class="tarjeta-titulo">Áreas Vocacionales</div><div class="tarjeta-numero">{total_areas}</div></div><div class="tarjeta-icono morado"><i class="bi bi-diagram-3-fill"></i></div></div></div></div>
                <div class="col-xl-3 col-md-6"><div class="tarjeta"><div class="tarjeta-contenido"><div><div class="tarjeta-titulo">Carreras</div><div class="tarjeta-numero">{total_carreras}</div></div><div class="tarjeta-icono verde"><i class="bi bi-mortarboard-fill"></i></div></div></div></div>
                <div class="col-xl-3 col-md-6"><div class="tarjeta"><div class="tarjeta-contenido"><div><div class="tarjeta-titulo">Afinidad Promedio</div><div class="tarjeta-numero">{promedio_afinidad:.1f}%</div></div><div class="tarjeta-icono amarillo"><i class="bi bi-graph-up-arrow"></i></div></div></div></div>
            </div>
            <div class="row g-4 mb-4" id="estadisticas">
                <div class="col-lg-8"><div class="panel"><h3 class="panel-titulo"><i class="bi bi-bar-chart-fill"></i> Áreas más recomendadas</h3><canvas id="graficoAreas"></canvas></div></div>
                <div class="col-lg-4"><div class="area-destacada"><small><i class="bi bi-trophy-fill"></i> ÁREA MÁS RECOMENDADA</small><h2>{area_ganadora.nombre if area_ganadora else 'Sin datos'}</h2><div class="cantidad">{cantidad_ganadora}</div><p>recomendaciones obtenidas</p></div></div>
            </div>
            <div class="panel" id="usuarios"><h3 class="panel-titulo"><i class="bi bi-clock-history"></i> Últimos usuarios que realizaron el test</h3><div class="tabla-contenedor"><table><thead><tr><th>Usuario</th><th>Correo</th><th>Edad</th><th>Área Recomendada</th><th>Afinidad</th><th>Fecha</th><th>Resultado</th></tr></thead><tbody>{filas}</tbody></table></div></div>
        </main>
        <script>
            new Chart(document.getElementById('graficoAreas'), {{
                type:'bar',
                data:{{labels:{nombres_areas},datasets:[{{label:'Cantidad de recomendaciones',data:{cantidades_areas},borderRadius:8}}]}},
                options:{{responsive:true,plugins:{{legend:{{display:false}}}},scales:{{y:{{beginAtZero:true,ticks:{{precision:0}}}}}}}}
            }});
        </script>
    </body>
    </html>
    '''



# ============================================================
# REINICIAR TEST
# ============================================================

@app.route('/reiniciar')
def reiniciar():

    session.clear()

    return redirect(
        url_for('index')
    )


# ============================================================
# INICIALIZAR BASE DE DATOS
# ============================================================

def init_db():

    with app.app_context():

        try:

            db.create_all()

            print("Tablas creadas")


            if AreaVocacional.query.first():

                print(
                    "Los datos ya existen"
                )

                return


            # =================================================
            # ÁREAS VOCACIONALES
            # =================================================

            areas = [

                AreaVocacional(
                    nombre='Ciencias e Ingeniería',
                    descripcion=(
                        'Matemáticas, física, química '
                        'y tecnología'
                    )
                ),

                AreaVocacional(
                    nombre='Ciencias de la Salud',
                    descripcion=(
                        'Medicina, enfermería y psicología'
                    )
                ),

                AreaVocacional(
                    nombre='Humanidades y Ciencias Sociales',
                    descripcion=(
                        'Historia, filosofía y sociología'
                    )
                ),

                AreaVocacional(
                    nombre='Arte y Diseño',
                    descripcion=(
                        'Bellas artes, diseño, música '
                        'y teatro'
                    )
                ),

                AreaVocacional(
                    nombre='Negocios y Administración',
                    descripcion=(
                        'Administración, economía '
                        'y marketing'
                    )
                ),

                AreaVocacional(
                    nombre='Educación',
                    descripcion=(
                        'Pedagogía y docencia'
                    )
                )

            ]


            for area in areas:

                db.session.add(area)


            db.session.commit()


            # =================================================
            # CARRERAS
            # =================================================

            carreras = [

                Carrera(
                    nombre='Ingeniería de Sistemas',
                    descripcion=(
                        'Desarrollo de software, '
                        'programación y tecnología.'
                    ),
                    area_id=1
                ),

                Carrera(
                    nombre='Medicina',
                    descripcion=(
                        'Diagnóstico, prevención y '
                        'tratamiento de enfermedades.'
                    ),
                    area_id=2
                ),

                Carrera(
                    nombre='Psicología',
                    descripcion=(
                        'Estudio del comportamiento '
                        'y la mente humana.'
                    ),
                    area_id=3
                ),

                Carrera(
                    nombre='Diseño Gráfico',
                    descripcion=(
                        'Comunicación visual, creatividad '
                        'y diseño digital.'
                    ),
                    area_id=4
                ),

                Carrera(
                    nombre='Administración',
                    descripcion=(
                        'Gestión empresarial, liderazgo '
                        'y organización.'
                    ),
                    area_id=5
                ),

                Carrera(
                    nombre='Pedagogía',
                    descripcion=(
                        'Formación, enseñanza '
                        'y educación.'
                    ),
                    area_id=6
                )

            ]


            for carrera in carreras:

                db.session.add(carrera)


            db.session.commit()


            # =================================================
            # PREGUNTAS
            # =================================================

            preguntas = [

                Pregunta(
                    texto=(
                        'Me gusta resolver problemas '
                        'matemáticos'
                    ),
                    area_id=1
                ),

                Pregunta(
                    texto=(
                        'Disfruto trabajando '
                        'con tecnología'
                    ),
                    area_id=1
                ),

                Pregunta(
                    texto=(
                        'Me interesa ayudar con '
                        'problemas de salud'
                    ),
                    area_id=2
                ),

                Pregunta(
                    texto=(
                        'Me fascina estudiar '
                        'el cuerpo humano'
                    ),
                    area_id=2
                ),

                Pregunta(
                    texto=(
                        'Me gusta leer sobre '
                        'historia y filosofía'
                    ),
                    area_id=3
                ),

                Pregunta(
                    texto=(
                        'Me interesa analizar '
                        'el comportamiento humano'
                    ),
                    area_id=3
                ),

                Pregunta(
                    texto=(
                        'Me encanta crear '
                        'diseños y contenidos visuales'
                    ),
                    area_id=4
                ),

                Pregunta(
                    texto=(
                        'La música y el arte '
                        'son importantes para mí'
                    ),
                    area_id=4
                ),

                Pregunta(
                    texto=(
                        'Me gusta dirigir '
                        'y organizar equipos'
                    ),
                    area_id=5
                ),

                Pregunta(
                    texto=(
                        'Me interesa analizar '
                        'oportunidades de negocio'
                    ),
                    area_id=5
                ),

                Pregunta(
                    texto=(
                        'Disfruto enseñando '
                        'a otras personas'
                    ),
                    area_id=6
                ),

                Pregunta(
                    texto=(
                        'Tengo paciencia para '
                        'explicar y ayudar a otros'
                    ),
                    area_id=6
                )

            ]


            for pregunta in preguntas:

                db.session.add(pregunta)


            db.session.commit()


            print(
                "Datos insertados exitosamente"
            )


        except Exception as e:

            print(
                f"Error: {e}"
            )


# ============================================================
# EJECUTAR APLICACIÓN
# ============================================================

if __name__ == '__main__':

    init_db()

    print(
        "Iniciando aplicación Flask..."
    )


    app.run(

        debug=True,

        host='0.0.0.0',

        port=5000

    )