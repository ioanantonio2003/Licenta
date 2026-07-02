document.addEventListener("DOMContentLoaded", async () =>{
    const selecteaza_doctor = document.getElementById("selecteaza-doctor");
    const selecteaza_pacient = document.getElementById("selecteaza-pacient");
    const selecteaza_data = document.getElementById("selecteaza-data");
    const selecteaza_diagnostic = document.getElementById("selecteaza-diagnostic");
    const selecteaza_note = document.getElementById("selecteaza-note");
    const selecteaza_tratament = document.getElementById("selecteaza-tratament");
    const buton_salveaza = document.getElementById("buton-salveaza");

    //functia pentru incarcarea docotirlor si pacientilor
    async function incarca_doctori_pacienti() {
        try{

            const raspuns = await fetch('http://127.0.0.1:5000/api/preia_doctori_pacienti'); //facem apelul in app.py
            const rez = await raspuns.json(); //asteptam toate specializarile

             //daca raspunsul a venit cu succes introducem variantele de specializare
            if(rez.status === "succes"){
                selecteaza_doctor.innerHTML = '<option value="">Alege doctorul</option>';

                rez.lista_doctori.forEach(doctor => {
                    const optiune = document.createElement('option'); //creem optiunea ca sa o adaugam
                    optiune.value = doctor.cod_doctor; //vom avea nevoie de codul specializarii 
                    optiune.textContent = doctor.nume_complet; // numele specializarii
                    selecteaza_doctor.appendChild(optiune);//adaugam optiunea
                });

                selecteaza_pacient.innerHTML = '<option value="">Alege pacientul</option>';

                rez.lista_pacienti.forEach(pacient => {
                    const optiune = document.createElement('option'); //creem optiunea ca sa o adaugam
                    optiune.value = pacient.cod_utilizator; //vom avea nevoie de codul specializarii 
                    optiune.textContent = pacient.nume_complet; // numele specializarii
                    selecteaza_pacient.appendChild(optiune);//adaugam optiunea
                });
                
            }

        }catch(e){
            console.error("Eroare la trimiterea datelor:", e);
        }
    }


    //functia care la click trimite datele sa le insereze
    buton_salveaza.addEventListener("click", async() =>{
        const cod_d = selecteaza_doctor.value;
        const cod_pacient = selecteaza_pacient.value;
        const dat = selecteaza_data.value;
        const diagnosti = selecteaza_diagnostic.value.trim();
        const nota = selecteaza_note.value.trim();
        const tratamen = selecteaza_tratament.value.trim();

        if(!cod_d || !cod_pacient || !dat || !diagnosti || !nota || !tratamen){
            alert("TREBUIE COMPLETAT TOT!");
            return
        }

        const date_extrase = {
            cod_doctor : cod_d,
            cod_utilizator : cod_pacient,
            data : dat,
            diagnostic : diagnosti,
            note : nota,
            tratament: tratamen
        };

        try{
            raspuns = await fetch('http://127.0.0.1:5000/api/adauga_raport',{
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(date_extrase)
            });

            const rez = await raspuns.json(); //asteptam raspunsul cu json-ul primit

            if(rez.status === "succes"){
                window.location.reload();
            }else{
                alert("A aparut o eroare.")
            }

        }catch{
            alert("A aparut o eroare. Incearca din nou.")
        }
    })

    incarca_doctori_pacienti();
});