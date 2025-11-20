from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'voila la clé fonctionne maintenant'

from flask import session, g
import pymysql.cursors

def get_db():
    if 'db' not in g:
        g.db =  pymysql.connect(
            host="serveurmysql",                 # à modifier
            user="mdumain3",                     # à modifier
            password="mdp",                # à modifier
            database="BDD_mdumain3",        # à modifier
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor
        )
    return g.db

@app.teardown_appcontext
def teardown_db(exception):
    db = g.pop('db', None)
    if db is not None:
        db.close()

app = Flask(__name__)
@app.route('/')
def show_accueil():
    return render_template('layout.html')

# Routes CRUD pour typesForet
@app.route('/type-foret/show')
def show_type_foret():
    mycursor = get_db().cursor()
    sql='''SELECT * FROM type_foret'''
    mycursor.execute(sql)
    typesForet = mycursor.fetchall()
    return render_template('typeForet/show_typesForet.html', typesForet=typesForet)

@app.route('/type-foret/add', methods=['GET'])
def add_type_foret():
    return render_template('typeForet/add_typesForet.html')

@app.route('/type-foret/add', methods=['POST'])
def valid_add_type_foret():
    mycursor = get_db().cursor()
    libelle_type = request.form['libelle_type']
    image = request.form['image']
    tuple_insert = (libelle_type, image)
    sql = '''INSERT INTO type_foret (libelle_type, image) VALUES ( %s, %s)'''
    mycursor.execute(sql, tuple_insert)
    get_db().commit()
    return redirect('/type-foret/show')



@app.route('/type-foret/edit', methods=['GET'])
def edit_type_foret():
    mycursor = get_db().cursor()
    id_type_foret = request.args.get('id')
    print(id_type_foret)
    tuple_type = (id_type_foret,)
    sql = ''' SELECT * FROM type_foret WHERE id_type_foret = %s'''
    mycursor.execute(sql, tuple_type)
    type_foret = mycursor.fetchone()
    return render_template('typeForet/edit_typesForet.html', type=type_foret)

@app.route('/type-foret/edit', methods=['POST'])
def valid_edit_type_foret():
    mycursor = get_db().cursor()
    id_type_foret = request.form['id_type_foret']
    libelle_type = request.form['libelle_type']
    image = request.form['image']
    tuple_edit = (libelle_type, image,id_type_foret,)
    print (tuple_edit)
    sql = '''UPDATE type_foret SET libelle_type = %s, image = %s WHERE id_type_foret = %s'''
    mycursor.execute(sql, tuple_edit)
    get_db().commit()
    return redirect('/type-foret/show')


@app.route('/type-foret/delete', methods=['GET'])
def delete_type_foret():
    mycursor = get_db().cursor()
    id_type_foret = request.args.get('id')

    # Récupérer les forêts associées
    sql_forets = '''SELECT * FROM foret WHERE type_foret_id = %s'''
    mycursor.execute(sql_forets, (id_type_foret,))
    forets = mycursor.fetchall()

    # Vérifier si des forêts sont liées
    if forets:
        return render_template('typeForet/confirm_delete.html', forets=forets, id_type_foret=id_type_foret)
    else:
        # Si aucune forêt n'est liée, supprimer directement le type de forêt
        sql_delete_type = '''DELETE FROM type_foret WHERE id_type_foret = %s'''
        mycursor.execute(sql_delete_type, (id_type_foret,))
        get_db().commit()
        return redirect('/type-foret/show')


@app.route('/foret/delete-cas', methods=['GET'])
def delete_cascade_foret():
    mycursor = get_db().cursor()
    id = request.args.get('id_foret')
    print("L'identifiant de la forêt à supprimer est : ", id)
    sql = '''DELETE FROM foret WHERE id_foret = %s'''
    mycursor.execute(sql, (id,))
    get_db().commit()
    mycursor = get_db().cursor()
    id_type_foret = request.args.get('id_type_foret')

    # Récupérer les forêts associées
    sql_forets = '''SELECT * FROM foret WHERE type_foret_id = %s'''
    mycursor.execute(sql_forets, (id_type_foret,))
    forets = mycursor.fetchall()

    # Vérifier si des forêts sont liées
    if forets:
        return render_template('typeForet/confirm_delete.html', forets=forets, id_type_foret=id_type_foret)
    else:
        # Si aucune forêt n'est liée, supprimer directement le type de forêt
        sql_delete_type = '''DELETE FROM type_foret WHERE id_type_foret = %s'''
        mycursor.execute(sql_delete_type, (id_type_foret,))
        get_db().commit()
        return redirect('/type-foret/show')

# Routes CRUD pour forets
@app.route('/foret/show')
def show_foret():
    mycursor = get_db().cursor()
    sql = '''SELECT * FROM foret
        INNER JOIN type_foret ON foret.type_foret_id = type_foret.id_type_foret
        ORDER BY id_foret'''

    mycursor.execute(sql)
    forets = mycursor.fetchall()


    return render_template('forets/show_foret.html', forets=forets)



@app.route('/foret/add', methods=['GET'])
def add_foret():
    mycursor = get_db().cursor()
    sql = '''SELECT id_type_foret, libelle_type FROM type_foret'''
    mycursor.execute(sql)
    type_foret = mycursor.fetchall()
    return render_template('forets/add_foret.html', types=type_foret)

@app.route('/foret/add', methods=['POST'])
def valid_add_foret():
    mycursor = get_db().cursor()
    surface = request.form['surface']
    date_relevee = request.form['date_relevee']
    localisation = request.form['localisation']
    nb_arbre_are = request.form['nb_arbre_are']
    type_foret_id = request.form['type_foret_id']
    cout_entretien = request.form['cout_entretien']
    photo = request.form['photo']
    tuple_insert = (surface, date_relevee, localisation, nb_arbre_are, type_foret_id, cout_entretien, photo)
    sql = '''INSERT INTO foret (surface, date_relevee, localisation, nb_arbre_are, type_foret_id, cout_entretien, photo) VALUES ( %s, %s, %s, %s, %s, %s, %s)'''
    mycursor.execute(sql, tuple_insert)
    get_db().commit()
    return redirect('/foret/show')


@app.route('/foret/edit', methods=['GET'])
def edit_foret():
    mycursor = get_db().cursor()
    id_foret = request.args.get('id_foret')
    print(id_foret)
    tuple_type = (id_foret,)
    sql = ''' SELECT *, type_foret.libelle_type FROM foret
     INNER JOIN type_foret ON foret.type_foret_id = type_foret.id_type_foret
     WHERE id_foret = %s'''
    mycursor.execute(sql, tuple_type)
    foret = mycursor.fetchone()


    sql = '''SELECT id_type_foret, libelle_type FROM type_foret'''
    mycursor.execute(sql)
    types = mycursor.fetchall()


    return render_template('forets/edit_foret.html', foret=foret, types=types)

@app.route('/foret/edit', methods=['POST'])
def valid_edit_foret():
    id_foret = request.form.get('id_foret', '')
    surface = request.form.get('surface', '')
    date_relevee = request.form.get('date_relevee', '')
    localisation = request.form.get('localisation', '')
    nb_arbre_are = request.form.get('nb_arbre_are', '')
    type_foret_id = request.form.get('type_foret_id', '')
    cout_entretien = request.form.get('cout_entretien', '')
    photo = request.form.get('photo', '')
    tuple_edit = (surface, date_relevee, localisation, nb_arbre_are, type_foret_id, cout_entretien, photo, id_foret)
    mycursor = get_db().cursor()
    print(tuple_edit)
    sql = '''UPDATE foret SET surface = %s, date_relevee = %s, localisation = %s, nb_arbre_are=%s, type_foret_id=%s, cout_entretien=%s, photo=%s WHERE id_foret = %s'''
    mycursor.execute(sql, tuple_edit)
    get_db().commit()

    return redirect('/foret/show')

@app.route('/foret/delete', methods=['GET'])
def delete_foret():
    mycursor = get_db().cursor()
    id = request.args.get('id_foret')
    print("L'identifiant de la forêt à supprimer est : ", id)
    sql = '''DELETE FROM foret WHERE id_foret = %s'''
    mycursor.execute(sql, (id,))
    get_db().commit()
    return redirect('/foret/show')

@app.route('/etat/show', methods=['GET'])
def show_etat():
    mycursor = get_db().cursor()

    # Récupération des données principales
    sql = '''
        SELECT foret.*, type_foret.libelle_type
        FROM foret
        INNER JOIN type_foret ON foret.type_foret_id = type_foret.id_type_foret
        ORDER BY id_foret
    '''
    mycursor.execute(sql)
    forets = mycursor.fetchall()

    # Calcul des statistiques
    sql_stats = '''
        SELECT 
            COUNT(*) AS total_forets,
            SUM(surface) AS surface_totale,
            AVG(cout_entretien) AS cout_moyen_entretien
        FROM foret
    '''
    mycursor.execute(sql_stats)
    stats = mycursor.fetchone()

    mycursor = get_db().cursor()

    # Compter le nombre total de forêts
    sql_count_forets = "SELECT COUNT(*) AS total_forets FROM foret"
    mycursor.execute(sql_count_forets)
    total_forets = mycursor.fetchone()['total_forets']

    # Obtenir la superficie totale des forêts
    sql_surface_total = "SELECT SUM(surface) AS total_surface FROM foret"
    mycursor.execute(sql_surface_total)
    total_surface = mycursor.fetchone()['total_surface']

    # Compter le nombre total de types de forêts
    sql_count_types = "SELECT COUNT(*) AS total_types FROM type_foret"
    mycursor.execute(sql_count_types)
    total_types = mycursor.fetchone()['total_types']

    # Liste des types de forêts et leur utilisation
    sql_types_usage = '''
           SELECT tf.libelle_type, COUNT(f.id_foret) AS nb_forets
           FROM type_foret tf
           LEFT JOIN foret f ON f.type_foret_id = tf.id_type_foret
           GROUP BY tf.id_type_foret
       '''
    mycursor.execute(sql_types_usage)
    types_usage = mycursor.fetchall()

    return render_template('/Etat/show_etat.html', forets=forets, stats=stats,total_forets=total_forets,
        total_surface=total_surface,
        total_types=total_types,
        types_usage=types_usage)


@app.route('/foret/filtre', methods=['GET', 'POST'])
def filtre_foret():
    mycursor = get_db().cursor()

    # Récupérer les filtres depuis le formulaire
    filters = {}
    if request.method == 'POST':
        filters['libelle_type'] = request.form.getlist('libelle_type')
        filters['surface_min'] = request.form.get('surface_min', 0)
        filters['surface_max'] = request.form.get('surface_max', 10000)

    # Construire la requête SQL en fonction des filtres
    sql_query = "SELECT * FROM foret INNER JOIN type_foret ON foret.type_foret_id = type_foret.id_type_foret WHERE 1=1"
    params = []

    if 'libelle_type' in filters and filters['libelle_type']:
        sql_query += " AND libelle_type IN (%s)" % ', '.join(['%s'] * len(filters['libelle_type']))
        params.extend(filters['libelle_type'])

    if 'surface_min' in filters:
        sql_query += " AND surface >= %s"
        params.append(filters['surface_min'])

    if 'surface_max' in filters:
        sql_query += " AND surface <= %s"
        params.append(filters['surface_max'])

    mycursor.execute(sql_query, tuple(params))
    forets = mycursor.fetchall()

    # Récupérer les types de forêt pour le filtre
    sql_types = "SELECT DISTINCT libelle_type FROM type_foret"
    mycursor.execute(sql_types)
    types_forets = mycursor.fetchall()

    return render_template(
        'front_foret_filtre_show.html',
        forets=forets,
        types_forets=types_forets,
        filters=filters
    )

@app.route('/execute_sql', methods=['POST'])
def execute_sql():
    mycursor = get_db().cursor()
    try:
        # Chargement du fichier SQL
        with open("sql_projet.sql", "r") as file:
            sql_script = file.read()

        # Exécution de chaque commande SQL séparément
        for command in sql_script.split(";"):
            if command.strip():
                mycursor.execute(command)

        # Commit des changements
        get_db().commit()
        message = "Le script SQL a été exécuté avec succès !"
    except Exception as e:
        get_db().rollback()
        message = f"Erreur lors de l'exécution du script SQL : {str(e)}"

    return render_template('execute_sql.html', message=message)


if __name__ == '__main__':
    app.run(debug=True)
