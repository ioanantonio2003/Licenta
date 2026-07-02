from baza_de_date import get_db_connection 
from flask import Flask, request, jsonify, render_template, session
from werkzeug.security import generate_password_hash, check_password_hash # pentru hash-uirea parolei si dehash-uirea
import re # pentru validari regex
from flask_cors import CORS #ca sa mearga\
from datetime import datetime




app = Flask(__name__)
CORS(app)

app.secret_key = 'cheie_secreta' #ca utilizatori sa fie tinuti logati pe server


@app.route('/inregistrare', methods=['GET'])
def inregistrare2():
    return render_template('inregistrare.html')

@app.route('/logare')
def logare2():
    return render_template('logare.html', methods=['GET'])

@app.route('/dashboardPacient', methods=['GET'])
def dashboardPacient2():
    return render_template('dashboardPacient.html')

@app.route('/istoric' , methods = ['GET'])
def istoric2():
    return render_template('istoric.html')

@app.route('/echipa_medicala', methods = ['GET'])
def echipa_medicala2():
    return render_template('echipaMedicala.html')

@app.route('/raport', methods = ['GET'])
def raport2():
    return render_template('raport.html')

@app.route('/adaugare_raport', methods = ['GET'])
def adaugare_raport2():
    return render_template('adaugareRaport.html')

@app.route('/indisponibilitate_doctor', methods = ['GET'])
def indisponibilitate():
    return render_template('indisponibilitateDoctor.html')

@app.route('/dashboardAdmin', methods = ['GET'])
def dashboardAdmin():
    return render_template('dashboardAdmin.html')

@app.route('/pacienti', methods = ['GET'])
def pacienti2():
    return render_template('pacienti.html')

@app.route('/api/inregistrare', methods = ['POST'])
def inregistrare():
    #PASUL 1 - Preluarea informatiilor din JS(FORM)

    utilizator = request.get_json() #utilizator are toate datele
    nume_utilizator = utilizator.get('nume_utilizator')
    prenume_utilizator = utilizator.get('prenume_utilizator')
    email = utilizator.get('email')
    parola = utilizator.get('parola')
    cnp = utilizator.get('cnp')
    varsta = utilizator.get('varsta')
    telefon = utilizator.get('telefon')

    #PASUL 2 - Vericam ca datele sa fie valida

    #verificam daca emailul este valid
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return jsonify({"status": "eroare", "mesaj": "Email invalid"}), 400
    
    #verificam daca parola este valida
    if not re.match(r"^(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$", parola):
        return jsonify({"status": "eroare", "mesaj": "Parola invalida. Va rog sa aveti minim 8 caractere, cel putin o litera mare, o cifra si un caracater special."}), 400

    #verificam daca numarul de telefon este valid
    if not re.match(r"^07\d{8}$", telefon):
        return jsonify({"status": "eroare", "mesaj": "Numar de telefon invalid"}), 400
    
    #verificam daca cnp-ul este valid
    if not re.match(r"^[1-9]\d{12}$", cnp):
        return jsonify({"status": "eroare", "mesaj": "cnp invalid"}), 400
    
    #PASUL 3 - Verificarea daca utilizatorul e deja existent

    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    cursor.execute("SELECT cod_utilizator FROM utilizator WHERE email = ? OR cnp = ?", (email, cnp)) #cautam toti utilizatori cu emailul primit si cno-ul primit
    verificiare_utilizator = cursor.fetchone() #luam doar primul (daca exista)

    if verificiare_utilizator:
        conn.close() #inchidem
        return jsonify({"status": "eroare", "mesaj": "Utilizator deja existent. Verificati emailul sau cnp-ul."}), 400
    
    #PASUL 4 - Hash-uim parola si introducerea in baza de date
    else:
        parola_hashuita = generate_password_hash(parola) #hashuim parola

        try:
            #introducem in baza de date - automat cu rol de PACIENT
            cursor.execute('''
                INSERT INTO utilizator (nume_utilizator, prenume_utilizator, email, parola, cnp, varsta, telefon)
                    VALUES (?, ?, ?, ?, ?, ?, ?)''', 
                (nume_utilizator, prenume_utilizator, email, parola_hashuita, cnp, int(varsta), telefon))
            
            conn.commit()

            return jsonify({"status": "succes", "mesaj": "Contul a fost creat cu succes."}), 201
        
        except Exception:
            return jsonify({"status": "eroare", "mesaj": "Eroare la baza de date"}), 500
            
        finally:
            conn.close() #inchidem

@app.route('/api/logare', methods = ['POST'])
def logare():
    #PASUL 1 - Preluarea informatiilor din JS(FORM)

    utilizator = request.get_json() #utilizator are toate datele
    email = utilizator.get('email')
    parola = utilizator.get('parola')

    #PASUL 2 - Creem conexiunea si verificam daca exista un utilizator cu acest email si daca parola se potriveste

    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    cursor.execute("SELECT * FROM utilizator WHERE email = ?", (email,)) #cautam daca exista un utilizator cu emailul primit
    u = cursor.fetchone() #luam doar primul (daca exista)

    #PASUL 3 - Daca emailul exista si parola exista , salvam informatiile necesare si permitem conectarea la cont

    if u and check_password_hash(u['parola'],parola): #verificam daca parola e aceasi cu parola hashuita din utilizator
        conn.close() #inchidem

        #Salvam codul utilizatorului si rolul in sesiunea curenta
        session['cod_utilizator'] = u['cod_utilizator']
        session['rol'] = u['rol']

        return jsonify({
            "status": "succes",
            "mesaj" : "Logare cu succes",
            "utilizator" : {
                "cod_utilizator" : u['cod_utilizator'],
                "nume_utilizator" : u['nume_utilizator'],
                "prenume_utilizator" : u['prenume_utilizator'],
                "rol" : u['rol']
            }
        }), 200

    return jsonify({"status": "eroare", "mesaj": "Email sau parola gresita."}), 400

@app.route('/api/specializari', methods = ['GET'])
def specializari():
    #PASUL 1 - Creem conexiunea si preluam specializarile

    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    cursor.execute("SELECT cod_specializare, nume_specializare FROM specializare") #luam specializarile
    specializari = cursor.fetchall() #le luam pe toate

    lista_specializari = [{"cod_specializare": s["cod_specializare"], "nume_specializare": s["nume_specializare"]} for s in specializari]

    if len(lista_specializari) > 0 :
        return jsonify({
            "status" : "succes",
            "specializari" :  lista_specializari
        }) 

    return jsonify({"status": "succes", "doctori": "Eroare la preluarea specializarilor."}), 400 

@app.route('/api/doctori/<int:id_specializare>', methods=['GET'])
def doctori(id_specializare):
    #PASUL 1 - Creem conexiunea si preluam doctorii

    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    cursor.execute("SELECT cod_doctor, nume_doctor, prenume_doctor FROM doctor WHERE cod_specializare = ?", (id_specializare,)) #luam doctorii
    doctori = cursor.fetchall() #ii luam pe toti

    lista_doctori = [{"cod_doctor" : d["cod_doctor"], "nume_complet": f"{d['nume_doctor']} {d['prenume_doctor']}"} for d in doctori]

    if len(lista_doctori) > 0 :
        return jsonify({
            "status" : "succes",
            "doctori" :  lista_doctori
        }) 

    return jsonify({"status": "eroare", "mesaj": "Eroare la preluarea doctorilor."}), 400


@app.route('/api/sloturi_disponibile', methods = ['POST'])
def sloturi_disponibile():
    #Pasul 1 - Preluarea informatiilor din JS

    cerere = request.get_json() #cerer are toate datele
    cod_doctor = cerere.get('cod_doctor')
    cod_specializare = cerere.get('cod_specializare')
    data_cerere = cerere.get('data')
    

    #Pasul 2 - Aflam ziua saptamanii 

    zile_ale_saptamanii = ['luni', 'marti', 'miercuri', 'joi', 'vineri', 'sambata', 'duminica']
    data_de_azi = datetime.strptime(data_cerere, '%Y-%m-%d') #parsam stringul intr-un obiect de tip data
    zi_a_saptamanii = zile_ale_saptamanii[data_de_azi.weekday()] #aflam ziua saptamanii
    zi = f"program_{zi_a_saptamanii}" #pt a fi comform bazei de date

    data_de_azi = data_de_azi.strftime('%Y-%m-%d')


    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL
    sloturi_finale = set() # pt a nu fi duplicate in cazul in care nu e setat id-ul medicului

    #Pasul 3 - gasim sloturile libere pentru ambele cazuri : cod_doctor/fara
    if cod_doctor:
        query = f"SELECT {zi} FROM doctor WHERE cod_doctor = ?"
        cursor.execute(query, (cod_doctor,)) # cautam programul din ziua respectiva a doctorului
        program = cursor.fetchone() #luam doar primul

        if program and program[zi] != 'NU': #daca doctorul lucreaza in ziua respectiva continuam

            sloturi_program = [] #sloturile libere ca program

            if '-' not in program[zi]:
                sloturi_program = []
            else:
                ore = program[zi].split('-') #stringul e in formatul ora-ora
                ora_inceput = int(ore[0]) #ora de inceput
                ora_sfarsit = int(ore[1]) #ora de sfarsit

                #punem cele 2 sloturi din ora
                for ora in range(ora_inceput, ora_sfarsit):
                    ora_slot = f"0{ora}" if ora < 10 else f"{ora}"
                    sloturi_program.append(f"{ora_slot}:00") 
                    sloturi_program.append(f"{ora_slot}:30")

            #Verificam daca doctorul este in concediu in aceasta data
            concediu = 0
            cursor.execute("SELECT cod_absenta FROM indisponibilitate_doctor WHERE cod_doctor = ? AND ? BETWEEN data_inceput AND data_sfarsit", (cod_doctor, data_de_azi))
            sloturi_ocupate = []

            if not cursor.fetchone():#daca nu e concediu
                cursor.execute("SELECT ora_inceput FROM programare WHERE cod_doctor = ? AND data = ?", (cod_doctor, data_de_azi))

                sloturi_ocupate = [rand['ora_inceput'] for rand in cursor.fetchall()] #verificam sloturile ocupate
            else:
                concediu = 1

            for slot in sloturi_program:
                if slot not in sloturi_ocupate and concediu == 0:
                    sloturi_finale.add(slot)
                
    else:
        query = f"SELECT cod_doctor, {zi} FROM doctor WHERE cod_specializare = ?"
        cursor.execute(query, (cod_specializare,)) #toti doctorii care au aceasta specializare

        doctori = cursor.fetchall() #doctorii

        for doctor in doctori:
            cod_doctor = doctor['cod_doctor']
            program_azi = doctor[zi]

            if "-" not in program_azi: #azi nu lucreaza
                continue

            sloturi_program = [] #sloturile libere ca program

            ore = program_azi.split('-') #stringul e in formatul ora-ora
            ora_inceput = int(ore[0]) #ora de inceput
            ora_sfarsit = int(ore[1]) #ora de sfarsit

            #punem cele 2 sloturi din ora
            for ora in range(ora_inceput, ora_sfarsit):
                ora_slot = f"0{ora}" if ora < 10 else f"{ora}"
                sloturi_program.append(f"{ora_slot}:00") 
                sloturi_program.append(f"{ora_slot}:30")

            #Verificam daca doctorul este in concediu in aceasta data
            concediu = 0
            cursor.execute("SELECT cod_absenta FROM indisponibilitate_doctor WHERE cod_doctor = ? AND ? BETWEEN data_inceput AND data_sfarsit", (cod_doctor, data_de_azi))
            sloturi_ocupate = []

            if not cursor.fetchone():#daca nu e concediu
                cursor.execute("SELECT ora_inceput FROM programare WHERE cod_doctor = ? AND data = ?", (cod_doctor, data_de_azi))

                sloturi_ocupate = [rand['ora_inceput'] for rand in cursor.fetchall()] #verificam sloturile ocupate
            else:
                concediu = 1

            for slot in sloturi_program:
                if slot not in sloturi_ocupate and concediu == 0:
                    sloturi_finale.add(slot)

    conn.close() #inchidem

    sortate = sorted(list(sloturi_finale))

    return jsonify({
        "status" : "succes",
        "sloturi" : sortate
    })

@app.route('/api/programare', methods = ['PUT'])
def programare():
    #PASUL 1 - Prealuarea informatiilor din js

    #Daca user-ul nu mai e logat 
    if 'cod_utilizator' not in session:
        return jsonify({
            "status" : "eroare",
            "mesaj" : "Sesiune expirata."
        })
    
    cod_utilizator = session['cod_utilizator']
    cerere = request.get_json()
    cod_specializare = cerere.get('cod_specializare')
    cod_doctor = cerere.get('cod_doctor')
    data_cerere = cerere.get('data')
    ora = cerere.get('ora')


    #Pasul 2 - aflam ziua saptamanii ca la sloturi:
    zile_ale_saptamanii = ['luni', 'marti', 'miercuri', 'joi', 'vineri', 'sambata', 'duminica']
    data_de_azi = datetime.strptime(data_cerere, '%Y-%m-%d') #parsam stringul intr-un obiect de tip data
    zi_a_saptamanii = zile_ale_saptamanii[data_de_azi.weekday()] #aflam ziua saptamanii
    zi = f"program_{zi_a_saptamanii}" #pt a fi comform bazei de date

    data_de_azi = data_de_azi.strftime('%Y-%m-%d')

    #PASUL 3 - Creem conexiunea

    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    cod_d = None

    try:
        #daca doctorul a fost selectat
        if cod_doctor:
            cursor.execute("SELECT cod_programare FROM programare WHERE cod_doctor = ? AND data = ? AND ora_inceput = ?", (cod_doctor,data_de_azi,ora)) # vedem daca exista deja o programare better safe

            if cursor.fetchone():
                return jsonify({
                    "status" : "eroare",
                    "mesaj" : "Din pacate ora a fost intre timp ocupata."
                })
            cod_d = cod_doctor
        #iar acum in cazul in care nu e selectat un doctor     
        else:
            query = f"SELECT cod_doctor, {zi} FROM doctor WHERE cod_specializare = ?"
            cursor.execute(query, (cod_specializare,)) #toti doctorii care au aceasta specializare

            doctori = cursor.fetchall() #doctorii

            for doctor in doctori:
                cod_doctor = doctor['cod_doctor']
                program_azi = doctor[zi]

                if "-" not in program_azi: #azi nu lucreaza
                    continue

                sloturi_program = [] #sloturile libere ca program

                ore = program_azi.split('-') #stringul e in formatul ora-ora
                ora_inceput = int(ore[0]) #ora de inceput
                ora_sfarsit = int(ore[1]) #ora de sfarsit

                #punem cele 2 sloturi din ora
                for ora2 in range(ora_inceput, ora_sfarsit):
                    ora_slot = f"0{ora2}" if ora2 < 10 else f"{ora2}"
                    sloturi_program.append(f"{ora_slot}:00") 
                    sloturi_program.append(f"{ora_slot}:30")
                


                #Verificam daca doctorul este in concediu in aceasta data
                cursor.execute("SELECT cod_absenta FROM indisponibilitate_doctor WHERE cod_doctor = ? AND ? BETWEEN data_inceput AND data_sfarsit", (cod_doctor, data_de_azi))

                if not cursor.fetchone():#daca nu e concediu
                    cursor.execute("SELECT cod_programare FROM programare WHERE cod_doctor = ? AND data = ? and ora_inceput = ?", (cod_doctor, data_de_azi,ora))

                    if not cursor.fetchone():
                        cod_d = cod_doctor
                        break
        
        if not cod_d:
            return jsonify({
            "status" : "eroare",
            "mesaj" : "Nu exista slot."
        })


        cursor.execute("INSERT INTO programare(cod_utilizator, cod_doctor, data, ora_inceput) VALUES (?,?,?,?)", (cod_utilizator,cod_d,data_de_azi,ora))

        conn.commit()

        return jsonify({
            "status" : "succes",
            "mesaj" : "Programarea este comfirmata."
        })

    except:
        conn.rollback() #in caz de erori;
        return jsonify({
            "status" : "eroare",
            "mesaj" : "Ceva nu a mers bine"
        })
    finally:
        conn.close() #inchidem


@app.route('/api/istoric', methods = ['GET'])
def istoric():
    #- Creem conexiunea

    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    if 'cod_utilizator' not in session:
        return jsonify({
            "status" : "eroare",
            "mesaj" : "Sesiune expirata."
        })
    
    cod_utilizator = session['cod_utilizator']


    try:
        #gasim toate programarile in care se afla codul utilizatorului + detaliile acestuia
        cursor.execute('''SELECT p.cod_programare, p.data, p.ora_inceput,
                       d.nume_doctor, d.prenume_doctor,d.cod_doctor
                       FROM programare p JOIN doctor d ON p.cod_doctor = d.cod_doctor
                       WHERE p.cod_utilizator = ?
                       ORDER BY p.data asc, p.ora_inceput asc
                ''', (cod_utilizator,))
        
        programari = cursor.fetchall()
        
        #creem varaibilele pt cele deja finalizate si cele viitoare + data de acum
        programari_viitoare = []
        programari_finalizate = []
        azi = datetime.now()

        for programare in programari:
            
            detalii_programare = {
                "cod_programare" : programare['cod_programare'],
                "data" : programare['data'],
                "ora_inceput" : programare['ora_inceput'],
                "doctor" : f"Dr. {programare['nume_doctor']} {programare['prenume_doctor']}",
                "cod_doctor" : programare['cod_doctor']
            }

            #vedem data programarii legata
            d = f"{programare['data']} {programare['ora_inceput']}"
            data_programare_completa= datetime.strptime(d, '%Y-%m-%d %H:%M') #tipul data + ora

            #in functie de data vedem unde o atribuim
            if azi >= data_programare_completa:
                programari_finalizate.append(detalii_programare)
            else:
                programari_viitoare.append(detalii_programare)

        programari_finalizate.reverse()
        

        return jsonify({
            "status" : "succes",
            "programari_finalizate" : programari_finalizate,
            "programari_viitoare" : programari_viitoare
        })

    except Exception as e:#in caz de eorare
        return jsonify({
            "status" : "eroare",
            "mesaj" :  str(e)
        })
    finally:
        conn.close() #inchidem 

@app.route('/api/anuleaza_programare' , methods = ['DELETE'])
def anuleaza_programare():
    #- Creem conexiunea

    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    if 'cod_utilizator' not in session:
        return jsonify({
            "status" : "eroare",
            "mesaj" : "Sesiune expirata."
        })
    
    cerere_anulare = request.get_json()
    cod_programare = cerere_anulare.get('cod_programare')

    try:
        cursor.execute("DELETE FROM programare WHERE cod_programare = ?", (cod_programare,)) #stergem programarea

        #daca sa sters totul e in regula
        if cursor.rowcount != 0:
            conn.commit();
            return jsonify({
                "status" : "succes",
                "mesaj" : "Programare stearsa."
            })
        
        return jsonify({
                "status" : "eroare",
                "mesaj" : "Eroare la stergere"
            })
    except:
        conn.rollback()
        return jsonify({
                        "status" : "eroare",
                        "mesaj" : "Eroare la stergere"
                    })
    finally:
        conn.close()#inchide

@app.route('/api/adauga_recenzie', methods = ['PUT'])
def adauga_recenzie():   
    #- Creem conexiunea

    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    if 'cod_utilizator' not in session:
        return jsonify({
            "status" : "eroare",
            "mesaj" : "Sesiune expirata."
        })
    
    
    cod_utilizator = session['cod_utilizator']
    cerere = request.get_json()
    cod_doctor = cerere.get('cod_doctor')
    nota = cerere.get('nota')
    experienta = cerere.get('experienta')

    print(experienta)

    try:
        cursor.execute("INSERT INTO recenzie(cod_utilizator, cod_doctor, nota, experienta) VALUES (?,?,?,?)", 
                       (cod_utilizator, cod_doctor, nota, experienta)) #adaugam recenzia
                       
        conn.commit()
        return jsonify({
            "status" : "succes",
            "mesaj" :  "Recenzie adaugata cu succes"
        })

    except Exception as e:#in caz de eorare
        conn.rollback()
        return jsonify({
            "status" : "eroare",
            "mesaj" :  str(e)
        })
    finally:
        conn.close() #inchidem



@app.route('/api/echipa_medicala', methods = ['GET'])
def echipa_medicala():
    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL
    try:
        cursor.execute('''SELECT d.cod_doctor, d.nume_doctor, d.prenume_doctor,ROUND(AVG(r.nota),1) as medie,COUNT(r.cod_recenzie) as numar
                    FROM doctor d LEFT JOIN recenzie r ON d.cod_doctor = r.cod_doctor
                    GROUP BY d.cod_doctor        
                ''') #preluam toti doctorii
        doctori = cursor.fetchall()
        lista_doctori = []
        
        for doctor in doctori:
            m = 0
            if doctor['medie'] is not None: #daca nu are nicio recenzie ii dam 0
                m = doctor['medie']
            
            lista_doctori.append({"nume_complet": f"{doctor['nume_doctor']} {doctor['prenume_doctor']}",
                                "cod_doctor" : doctor['cod_doctor'],
                                "medie" : m,
                                "numar" : doctor['numar']
                                })
            
        return jsonify({
                "status" : "succes",
                "doctori" :  lista_doctori
            }) 
    except Exception as e:
        return jsonify({
                "status" : "eroare",
                "mesaj" :  e
            }) 


@app.route('/api/recenzii/<int:cod_doctor>', methods=['GET'])
def recenzii(cod_doctor):
    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    try:
        cursor.execute('''SELECT r.nota, r.experienta, u.prenume_utilizator
                    FROM recenzie r JOIN utilizator u on r.cod_utilizator = u.cod_utilizator
                    WHERE r.cod_doctor = ? AND r.experienta != ''
                        ''',(cod_doctor,)) #preluam toate recenziile pentru doctorul cu acest cod
        recenzii = cursor.fetchall()
        lista_recenzii = []

        for recenzie in recenzii:
            
            lista_recenzii.append({
                "prenume_utilizator" : recenzie['prenume_utilizator'],
                "nota" : recenzie['nota'],
                "experienta" : recenzie['experienta']
            })
        
        return jsonify({
            "status" : "succes",
            "recenzii" :  lista_recenzii
        }) 

    except Exception as e:
        return jsonify({"status": "eroare", "mesaj": e}), 400



@app.route('/api/raport', methods = ['GET'])
def raport():
    #- Creem conexiunea

    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    if 'cod_utilizator' not in session:
        return jsonify({
            "status" : "eroare",
            "mesaj" : "Sesiune expirata."
        })
    
    cod_utilizator = session['cod_utilizator']

    try:
        cursor.execute('''SELECT r.data_programare, r.diagnostic, r.note, r.tratament, d.nume_doctor, d.prenume_doctor
                        FROM raport r JOIN doctor d ON r.cod_doctor = d.cod_doctor
                        WHERE cod_utilizator = ?
                        ORDER BY r.data_programare DESC
                       ''',(cod_utilizator,))
        
        lista_rapoarte = []
        rapoarte = cursor.fetchall()

        for raport in rapoarte:
            lista_rapoarte.append({
                "data_programare" : raport['data_programare'],
                "nume_complet" : f"{raport['nume_doctor']} {raport['prenume_doctor']}",
                "diagnostic" : raport['diagnostic'],
                "note" : raport['note'],
                "tratament" : raport['tratament'] 
            })

        return jsonify({
            "status" : "succes",
            "rapoarte" : lista_rapoarte
        })

    except Exception as e:
        return jsonify({"status": "eroare", "mesaj": e}), 400
    
    finally:
        conn.close()


@app.route("/api/preia_doctori_pacienti", methods = ['GET'])
def preia_doctori_pacienti():
    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    if 'cod_utilizator' not in session:
        return jsonify({
            "status" : "eroare",
            "mesaj" : "Sesiune expirata."
        })

    try:
        cursor.execute("SELECT cod_doctor, nume_doctor, prenume_doctor FROM doctor") #luam doctorii
        doctori = cursor.fetchall() #ii luam pe toti

        lista_doctori = [{"cod_doctor" : d["cod_doctor"], "nume_complet": f"{d['nume_doctor']} {d['prenume_doctor']}"} for d in doctori]

        

        cursor.execute('SELECT cod_utilizator, prenume_utilizator, nume_utilizator FROM utilizator WHERE rol = "Pacient" ORDER BY nume_utilizator,prenume_utilizator') #luam pacientii
        pacienti = cursor.fetchall() #ii luam pe toti

        lista_pacienti = [{"cod_utilizator" : pacient["cod_utilizator"], "nume_complet": f"{pacient['nume_utilizator']} {pacient['prenume_utilizator']}"} for pacient in pacienti]

        return jsonify({
            "status" : "succes",
            "lista_doctori" : lista_doctori,
            "lista_pacienti" : lista_pacienti
        })
    except Exception as e:
        return jsonify({"status": "eroare", "mesaj": e}), 400
    finally:
        conn.close()


@app.route('/api/adauga_raport', methods = ['PUT'])
def adauga_raport():
    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    
    cerere = request.get_json()
    cod_utilizator = cerere.get('cod_utilizator')
    cod_doctor = cerere.get('cod_doctor')
    diagnostic = cerere.get('diagnostic')
    note = cerere.get('note')
    tratament = cerere.get('tratament')

    data_ = cerere.get('data')

    data_de_azi = datetime.strptime(data_, '%Y-%m-%d') #parsam stringul intr-un obiect de tip data

    data = data_de_azi.strftime('%Y-%m-%d')


    try:
        cursor.execute('''INSERT INTO raport(data_programare, cod_utilizator, cod_doctor, diagnostic, note, tratament) VALUES 
            (?,?,?,?,?,?);''', (data,cod_utilizator,cod_doctor,diagnostic,note,tratament))
        
        conn.commit()
        return jsonify({
            "status" : "succes",
            "mesaj" :  "Raport adaugat cu succes"
        })


    except Exception as e:#in caz de eorare
            conn.rollback()
            return jsonify({
                "status" : "eroare",
                "mesaj" :  str(e)
            })
    finally:
        conn.close() #inchidem

@app.route("/api/preia_doctori", methods = ['GET'])
def preia_doctori():
    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    if 'cod_utilizator' not in session:
        return jsonify({
            "status" : "eroare",
            "mesaj" : "Sesiune expirata."
        })
    try:
        cursor.execute("SELECT cod_doctor, nume_doctor, prenume_doctor FROM doctor") #luam doctorii
        doctori = cursor.fetchall() #ii luam pe toti

        lista_doctori = [{"cod_doctor" : d["cod_doctor"], "nume_complet": f"Dr. {d['nume_doctor']} {d['prenume_doctor']}"} for d in doctori]

        return jsonify({
            "status" : "succes",
            "lista_doctori" : lista_doctori
        })

    except Exception as e:
        return jsonify({"status": "eroare", "mesaj": e}), 400
    finally:
        conn.close()

@app.route('/api/adauga_indisponibilitate', methods = ['PUT'])
def adauga_indisponibilitate():
    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    if 'cod_utilizator' not in session:
        return jsonify({
            "status" : "eroare",
            "mesaj" : "Sesiune expirata."
        })

    cerere = request.get_json()
    cod_doctor = cerere.get('cod_doctor')
    data_i = cerere.get('data_inceput')
    data_s = cerere.get('data_sfarsit')
    motiv_absenta = cerere.get('motiv_absenta')


    data_de_azi = datetime.strptime(data_i, '%Y-%m-%d') #parsam stringul intr-un obiect de tip data
    data_de_azi2 = datetime.strptime(data_s, '%Y-%m-%d') #parsam stringul intr-un obiect de tip data

    data_inceput = data_de_azi.strftime('%Y-%m-%d')
    data_sfarsit = data_de_azi2.strftime('%Y-%m-%d')

    try:
        cursor.execute('''INSERT INTO indisponibilitate_doctor(cod_doctor, data_inceput, data_sfarsit, motiv_absenta) VALUES 
            (?,?,?,?);''', (cod_doctor,data_inceput,data_sfarsit,motiv_absenta))
        
        conn.commit()
        return jsonify({
            "status" : "succes",
            "mesaj" :  "Indisponibilitate adaugata cu succes"
        })

    except Exception as e:#in caz de eorare
            conn.rollback()
            return jsonify({
                "status" : "eroare",
                "mesaj" :  str(e)
            })
    finally:
        conn.close() #inchidem

@app.route('/api/get_dashboard', methods = ['GET'])
def get_dashboard():
    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL
    azi = datetime.now().strftime('%Y-%m-%d')

    if 'cod_utilizator' not in session:
        return jsonify({
            "status" : "eroare",
            "mesaj" : "Sesiune expirata."
        })
    
    try:
        #1.Programarile de astazi:
        cursor.execute("SELECT COUNT(cod_programare) as programari FROM programare WHERE data = ?", (azi,))
        programari_azi = cursor.fetchone()['programari']

        #2.Programariile viitoare
        cursor.execute("SELECT COUNT(cod_programare) as programari_v FROM programare WHERE data > ?", (azi,))
        programari_viitoare = cursor.fetchone()['programari_v']

        #3.Numarul total de utilizatori(pacienti)
        cursor.execute("SELECT COUNT(cod_utilizator) as utilizatori FROM utilizator WHERE rol = 'Pacient'")
        utilizatori = cursor.fetchone()['utilizatori']

        #4.Numarul total de doctori
        cursor.execute("SELECT COUNT(cod_doctor) as doctori FROM doctor")
        doctori = cursor.fetchone()['doctori']

        #5.Absentele
        cursor.execute('''SELECT d.nume_doctor, d.prenume_doctor, i.motiv_absenta
                        FROM indisponibilitate_doctor i
                        JOIN doctor d ON d.cod_doctor = i.cod_doctor
                       WHERE ? BETWEEN i.data_inceput AND i.data_sfarsit    
                ''',(azi,))
        
        absente = []
        if cursor.fetchone():
            cursor.execute('''SELECT d.nume_doctor, d.prenume_doctor, i.motiv_absenta
                        FROM indisponibilitate_doctor i
                        JOIN doctor d ON d.cod_doctor = i.cod_doctor
                       WHERE ? BETWEEN i.data_inceput AND i.data_sfarsit    
                ''',(azi,))
            absente = [{"nume_complet": f"Dr. {d['nume_doctor']} {d['prenume_doctor']}", "motiv_absenta" : d['motiv_absenta']} for d in cursor.fetchall()]
      
        #6.Ultimele 5 recenzii
        cursor.execute('''SELECT r.cod_utilizator, d.nume_doctor, r.nota, r.experienta
                       FROM recenzie r
                       JOIN doctor d ON r.cod_doctor = d.cod_doctor
                       ORDER BY r.cod_recenzie DESC
                       LIMIT 5
                ''')
        recenzii = [{"nume_doctor" : r['nume_doctor'], "cod_utilizator" : r['cod_utilizator'], "nota" : r['nota'], "experienta" : r['experienta']} for r in cursor.fetchall()]

        #7.Cei mai solicitati doctori
        cursor.execute('''SELECT d.prenume_doctor, d.nume_doctor, COUNT(p.cod_programare) as programari
                       FROM doctor d
                       JOIN programare p ON d.cod_doctor = p.cod_doctor
                       GROUP BY(d.cod_doctor)
                       ORDER BY programari DESC
                       LIMIT 3
                ''')
        top_doctori = [{"nume_complet": f"Dr. {d['nume_doctor']} {d['prenume_doctor']}", "programari" : d['programari']} for d in cursor.fetchall()]

        #8. Distributia per specializare
        cursor.execute('''SELECT s.nume_specializare, COUNT(d.cod_doctor) as total
                       FROM specializare s
                       LEFT JOIN doctor d ON s.cod_specializare = d.cod_specializare
                       GROUP BY(s.cod_specializare)
                ''')
        distributie = [{"nume_specializare" : s['nume_specializare'], "total" : s['total']} for s in cursor.fetchall()]

        return jsonify({
            "status" : "succes",
            "programari_azi": programari_azi,
            "programari_viitoare" : programari_viitoare,
            "utilizatori" : utilizatori,
            "doctori" : doctori,
            "absente" : absente,
            "recenzii" : recenzii,
            "top_doctori" : top_doctori,
            "distributie" : distributie
        })

    except Exception as e:#in caz de eorare
            return jsonify({
                "status" : "eroare",
                "mesaj" :  str(e)
            })
    finally:
        conn.close() 

@app.route('/api/pacienti', methods = ['GET'])
def pacienti():
    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    if 'cod_utilizator' not in session:
            return jsonify({
                "status" : "eroare",
                "mesaj" : "Sesiune expirata."
            })
    try:
        cursor.execute("SELECT * FROM utilizator WHERE rol = 'Pacient'")
        pacienti = cursor.fetchall()
        lista_pacienti = []

        for pacient in pacienti:
            lista_pacienti.append({
                "nume_complet" : f"{pacient['nume_utilizator']} {pacient['prenume_utilizator']}",
                "cod_utilizator" : pacient['cod_utilizator'],
                "email" : pacient['email'],
                "cnp" : pacient['cnp'],
                "varsta" : pacient['varsta'],
                "telefon" : pacient['telefon']
            })

        return jsonify({
                    "status" : "succes",
                    "pacienti" :  lista_pacienti
                })


    except Exception as e:#in caz de eorare
                return jsonify({
                    "status" : "eroare",
                    "mesaj" :  str(e)
                })
    finally:
        conn.close() 

@app.route('/api/programari_pacient/<int:cod_pacient>', methods = ['GET'])
def programari_pacient(cod_pacient):
    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL

    
    azi = datetime.now().strftime('%Y-%m-%d')
    
    try:
        #gasim toate programarile in care se afla codul utilizatorului + detaliile acestuia
        cursor.execute('''SELECT p.data, p.ora_inceput,
                        d.nume_doctor, d.prenume_doctor,d.cod_doctor
                        FROM programare p JOIN doctor d ON p.cod_doctor = d.cod_doctor
                        WHERE p.cod_utilizator = ? AND p.data >= ?
                        ORDER BY p.data ASC, p.ora_inceput ASC
                ''', (cod_pacient,azi))
        
        programari = cursor.fetchall()
        lista_programari = []

        for programare in programari:
            detalii_programare = {
                    "data" : programare['data'],
                    "ora_inceput" : programare['ora_inceput'],
                    "doctor" : f"Dr. {programare['nume_doctor']} {programare['prenume_doctor']}",
                }
            lista_programari.append(detalii_programare)
            
        return jsonify({
                    "status" : "succes",
                    "programari" :  lista_programari
                })    

    except Exception as e:#in caz de eorare
                return jsonify({
                    "status" : "eroare",
                    "mesaj" :  str(e)
                })
    finally:
        conn.close()

        


def adauga_admin():
    conn = get_db_connection() #creem conexiunea
    cursor = conn.cursor() # creem cursorul pentru a putea face interogari SQL
    parola_hashuita = generate_password_hash("miau") #hashuim parola

    #introducem in baza de date - automat cu rol de PACIENT
    cursor.execute('''
        INSERT INTO utilizator (nume_utilizator, prenume_utilizator, email, parola, cnp, varsta, telefon, rol)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)''', 
        ("C", "C", 'c@gmail.com', parola_hashuita, '-', 2, '503110441130', "Admin"))
    
    
    
    conn.commit()
    conn.close()



if __name__ == '__main__':
    app.run(debug=True)