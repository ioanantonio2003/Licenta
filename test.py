import requests

BASE_URL = "http://127.0.0.1:5000"

def test_register(nume,prenume,email,parola,cnp,varsta,telefon):
    url = f"{BASE_URL}/api/inregistrare"
    data = {
        "nume_utilizator": nume,
        "prenume_utilizator" : prenume,
        "email" : email,
        "parola": parola,
        "cnp" : cnp,
        "varsta": varsta,
        "telefon" : telefon
    }
    response = requests.post(url, json=data)
    print("REGISTER RESPONSE:", response.status_code, response.json())

def test_login(email,parola):
    url = f"{BASE_URL}/api/logare"
    data = {
        "email" : email,
        "parola" : parola
    }
    response = requests.post(url, json=data)
    print("LOGIN RESPONSE:", response.status_code, response.json())


def test_sloturi_disponibile(cod_doctor, nume_specializare, data_cerere):
    url = f"{BASE_URL}/api/sloturi_disponibile"
    data = {
        "cod_doctor" : cod_doctor,
        "nume_specializare" : nume_specializare,
        "data" : data_cerere
    }
    response = requests.post(url, json=data)
    print("Sloturi Disponibile Response:", response.json())

def test_specializari():
    url = f"{BASE_URL}/api/specializari"
    response = requests.post(url)
    print("Specializari:", response.json())

def test_doctori():
    url = f"{BASE_URL}/api/doctori/8"
    response = requests.post(url)
    print("Doctori:", response.json())

def test_programare(cod_doctor, cod_specializare, data, ora):
    url = f"{BASE_URL}/api/programare"
    data = {
        "cod_doctor" : cod_doctor,
        "cod_specializare" : cod_specializare,
        "data" : data,
        "ora" : ora
    }
    response = requests.post(url, json=data)
    print("Programare", response.json())

def test_istoric():
    url = f"{BASE_URL}/api/istoric"
    response = requests.post(url)
    print("Istoric:",response.json())

def test_anuleaza(cod_programare):
    url = f"{BASE_URL}/api/anuleaza_programare"
    data = {
        "cod_programare" :cod_programare
    }
    response = requests.post(url, json=data)
    print("Anulare:",response.json())

def test_adauga_recenzie(cod_doctor, nota,experienta):
    url = f"{BASE_URL}/api/adauga_recenzie"
    data = {
        "cod_doctor" :cod_doctor,
        "nota" : nota,
        "experienta" : experienta
    }
    response = requests.post(url, json=data)
    print("Recenzie adaugata:",response.json())

def test_echipa_medicala():
    url = f"{BASE_URL}/api/echipa_medicala"
    response = requests.post(url)
    print("Echipa:",response.json())

def test_recenzii():
    url = f"{BASE_URL}/api/recenzii/10"
    response = requests.post(url)
    print("Recenzii:", response.json())

def test_rapoarte():
    url = f"{BASE_URL}/api/raport"
    response = requests.post(url)
    print("Rapoarte:", response.json())

def test_preia_doctori_pacienti():
    url = f"{BASE_URL}/api/preia_doctori_pacienti"
    response = requests.post(url)
    print("Rasouns:", response.json())

def test_adauga_rapoarte():
    url = f"{BASE_URL}/api/adauga_raport"
    data = {
        "cod_doctor" :1,
        "cod_utilizator" : 17,
        "note" : "test2",
        "diagnostic" : "diagnostic",
        "tratament" :"tratament",
        "data" : "2026-04-13"
    }
    response = requests.post(url, json=data)
    print("Raport adaugata:",response.json())

def test_preia_doctori():
    url = f"{BASE_URL}/api/preia_doctori"
    response = requests.post(url)
    print("Rasouns:", response.json()) 

def test_adauga_indisponibilitate():
    url = f"{BASE_URL}/api/adauga_indisponibilitate"
    data = {
        "cod_doctor" :1,
        "data_inceput" : "2026-04-11",
        "data_sfarsit" : "2026-04-12",
        "motiv_absenta" :"salut"
    }
    response = requests.post(url, json=data)
    print("Raport adaugata:",response.json())   
    
def test_dashboard():
    url = f"{BASE_URL}/api/get_dashboard"
    response = requests.post(url)
    print("Rasouns:", response.json()) 

def test_pacienti():
    url = f"{BASE_URL}/api/pacienti"
    response = requests.post(url)
    print("Rasouns:", response.json()) 

def test_pr():
    url = f"{BASE_URL}/api/programari_pacient/17"
    response = requests.post(url)
    print("Rasouns:", response.json()) 


if __name__ == "__main__":
    test_pr()
    