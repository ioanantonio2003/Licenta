document.addEventListener("DOMContentLoaded", () => {
    const form_logare = document.getElementById("form-logare"); // formul de logare
    const eroare_logare = document.getElementById("eroare-logare"); //mesajul in caz de eroare

    //prelucrarea datelor dupa ce se da submit la formular
    form_logare.addEventListener("submit", async(e) => {
        e.preventDefault(); //oprim reload-ul paginii

        //preluam datele din label-uri
        const date_extrase = {
            email : document.getElementById("email").value,
            parola : document.getElementById("parola").value
        };

        console.log(email,parola)

        try{
            //trimitem catre app.py datele noastre pentru verificare
            raspuns = await fetch('http://127.0.0.1:5000/api/logare',{
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(date_extrase)
            });

            const rez = await raspuns.json(); //asteptam raspunsul cu json-ul primit
            
            //daca raspunsul este ok ne conectam la pagina principal
            if(raspuns.ok){
                localStorage.setItem('utilizatorL', JSON.stringify(rez.utilizator)); //salvam in local storage utilizatorul care intra

                const rol = rez.utilizator.rol;

                if (rol === 'Admin') {
                    //daca utilizatorul e adminstrator il redirectionam catre pagina sa
                    window.location.href = '/adaugare_raport';
                }else if(rol === 'Pacient')
                    //daca utilizatorul e pacient il rederectionam catre pagina sa
                    window.location.href = '/dashboardPacient';

            //in caz contrar este eroare
            }else{
                eroare_logare.textContent = rez.mesaj;
                eroare_logare.style.display = 'block';
            }

        }catch(e){
            console.error("Eroare la trimiterea datelor:", e);
            eroare_logare.textContent = 'EROARE CONEXIUNE CU SERVERUL';
            eroare_logare.style.display = 'block';
        }

    });
});