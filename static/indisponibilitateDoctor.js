document.addEventListener("DOMContentLoaded", async ()=>{
    const selecteaza_doctor = document.getElementById("selecteaza-doctor");
    const data_inceput1 = document.getElementById("data-inceput");
    const data_sfarsit1 = document.getElementById("data-sfarsit");
    const motiv = document.getElementById("selecteaza-motiv");
    const selecteaza_buton = document.getElementById("selecteaza-buton");

     async function incarca_doctori() {
        try{

            const raspuns = await fetch('http://127.0.0.1:5000/api/preia_doctori'); //facem apelul in app.py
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
                
            }

        }catch(e){
            console.error("Eroare la trimiterea datelor:", e);
        }
     }

    selecteaza_buton.addEventListener("click", async ()=>{
        const cod_d = selecteaza_doctor.value;
        const data_i = data_inceput1.value;
        const data_s = data_sfarsit1.value;
        const m = motiv.value;

        if(!cod_d || !data_i || !data_s || !m){
            alert("TREBUIE COMPLETAT TOT!");
            return
        }

        if(new Date(data_i) > new Date(data_s)){
            alert("Datele invalide!");
            return
        }

        const date_extrase = {
            cod_doctor : cod_d,
            data_inceput : data_i,
            data_sfarsit : data_s,
            motiv_absenta : m,
        };

         try{
            raspuns = await fetch('http://127.0.0.1:5000/api/adauga_indisponibilitate',{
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

     incarca_doctori();
})