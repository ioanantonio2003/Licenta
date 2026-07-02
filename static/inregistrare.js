document.addEventListener("DOMContentLoaded", () => {
    const form_inregistrare = document.getElementById("form-inregistrare"); // formul de inregistrare
    const eroare_inregistrare = document.getElementById("eroare-inregistrare"); //mesajul in caz de eroare

    //prelucrarea datelor dupa ce se da submit la formular
    form_inregistrare.addEventListener("submit", async(e) => {
        e.preventDefault(); //oprim reload-ul paginii

        //preluam datele din label-uri
        const date_extrase = {
            nume_utilizator : document.getElementById("nume").value,
            prenume_utilizator : document.getElementById("prenume").value,
            email : document.getElementById("email").value,
            parola : document.getElementById("parola").value,
            cnp : document.getElementById("cnp").value,
            varsta : document.getElementById("varsta").value,
            telefon : document.getElementById("telefon").value
        };

        try{
            //trimitem catre app.py datele noastre pentru verificare
            raspuns = await fetch('http://127.0.0.1:5000/api/inregistrare',{
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(date_extrase)
            });

            const rez = await raspuns.json(); //asteptam raspunsul cu json-ul primit
            
            //daca raspunsul este ok redierctionam catre pagina de login
            if(raspuns.ok){
                window.location.href = '/logare';
            //in caz contrar este eroare
            }else{
                eroare_inregistrare.textContent = rez.mesaj;
                eroare_inregistrare.style.display = 'block';
            }

        }catch(e){
            console.error("Eroare la trimiterea datelor:", e);
            eroare_inregistrare.textContent = 'EROARE CONEXIUNE CU SERVERUL';
            eroare_inregistrare.style.display = 'block';
        }
    });
});