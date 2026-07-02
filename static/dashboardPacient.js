document.addEventListener("DOMContentLoaded", async () =>{
    //Preluam Selecturile pe care vrem sa le modificam
    const selecteaza_specializare = document.getElementById("selecteaza-specializare");
    const selecteaza_doctor = document.getElementById("selecteaza-doctor");
    const selecteaza_data = document.getElementById("selecteaza-data");

    //Preluam elementele invizibile - orele
    const zona_sloturi = document.getElementById("zona-sloturi");
    const mesaj_sloturi = document.getElementById("mesaj-sloturi");
    const cointainer_ore = document.getElementById("container-ore");
    const buton_rezerva = document.getElementById("buton-rezerva");
    let ora_selectata = null;

    const azi = new Date().toISOString().split('T')[0]; // Format YYYY-MM-DD
    selecteaza_data.setAttribute('min', azi); //minim azi

    //Functia care adauga optiunile de specializare
    async function incarca_specializari() {
        try{
            const raspuns = await fetch('http://127.0.0.1:5000/api/specializari'); //facem apelul in app.py
            const rez = await raspuns.json(); //asteptam toate specializarile

            //daca raspunsul a venit cu succes introducem variantele de specializare
            if(rez.status === "succes"){
                selecteaza_specializare.innerHTML = '<option value="">Alege specializarea</option>';

                rez.specializari.forEach(specializare => {
                    const optiune = document.createElement('option'); //creem optiunea ca sa o adaugam
                    optiune.value = specializare.cod_specializare; //vom avea nevoie de codul specializarii 
                    optiune.textContent = specializare.nume_specializare; // numele specializarii
                    selecteaza_specializare.appendChild(optiune);//adaugam optiunea
                });
            }
        }catch(e){
            console.error("Eroare la trimiterea datelor:", e);
        }
    }
    //functia care ne arata cand s a schimbat specializarea
    selecteaza_specializare.addEventListener('change', async (e) => {
        cod_specializare_aleasa = e.target.value //codul ales
        selecteaza_data.value = "";
        zona_sloturi.style.display = "none";

        selecteaza_doctor.innerHTML = '<option value="">Oricare medic disponibil</option>';
        selecteaza_doctor.disabled = true; //le lasam dezactivate
        selecteaza_data.disabled = true; //le lasam dezactivate
        console.log(cod_specializare_aleasa)
        if(cod_specializare_aleasa){
            try{
                const raspuns = await fetch(`http://127.0.0.1:5000/api/doctori/${cod_specializare_aleasa}`); //facem apelul in app.py
                const rez = await raspuns.json(); //asteptam toti doctorii

                //daca raspunsul a venit cu succes introducem variantele de doctori
                if(rez.status === "succes"){
                    rez.doctori.forEach(doctor => {
                        const optiune = document.createElement('option');//creem optiunea ca sa o adaugam
                        optiune.value = doctor.cod_doctor;//vom avea nevoie de codul doctorului 
                        optiune.textContent = `Dr. ${doctor.nume_complet}`;// numele doctorului
                        selecteaza_doctor.appendChild(optiune); //adaugam optiunea
                    });
                    selecteaza_doctor.disabled = false; //le activam
                    selecteaza_data.disabled = false; //le activam
                }
            }catch(e){
            console.error("Eroare la trimiterea datelor:", e);
            }
        }
    });

    //setam ca prenumele sa fie cel salvat in local storage
    const u = JSON.parse(localStorage.getItem('utilizatorL'));
        if (u && u.prenume_utilizator) {
            document.getElementById('titlu-bun-venit').textContent = `Salut, ${u.prenume_utilizator}!`;
        }


    async function deseneaza_sloturi_disponibile() {
        //preluam datele
        const cod_s = selecteaza_specializare.value;
        const cod_d = selecteaza_doctor.value;
        const data_aleasa = selecteaza_data.value;

        if(!data_aleasa) return; //daca inca nu e selectata data ne oprim

        zona_sloturi.style.display = 'block';
        mesaj_sloturi.textContent = "Căutăm sloturi libere...";
        mesaj_sloturi.style.color = "#333";
        cointainer_ore.innerHTML = ''; 
        buton_rezerva.style.display = 'none';

        const date_extrase = {
            cod_doctor : cod_d,
            cod_specializare : cod_s,
            data : data_aleasa
        };

        try{
            //cerem catre app.py sloturile libere
            raspuns = await fetch('http://127.0.0.1:5000/api/sloturi_disponibile',{
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(date_extrase)
            });

            const rez = await raspuns.json(); //asteptam raspunsul cu json-ul primit

            //daca raspunsul a fost primit cu succes continuam
            if(rez.status === "succes"){

                const sloturi = rez.sloturi; //preluam toate sloturile disponibile

                if(sloturi.length === 0){
                    mesaj_sloturi.textContent = "Ne pare rău,din pacate nu există sloturi disponibile.";
                    mesaj_sloturi.style.color = "#d9534f"; 
                }else{
                    mesaj_sloturi.textContent = "Te rog să alegi o data potrivită:";

                    //acum pentru fiecare ora creem un buton
                    sloturi.forEach(ora => {
                        const buton_ora = document.createElement('button'); // creem un nou buton
                        buton_ora.className = 'buton-ora';
                        buton_ora.textContent = ora;

                        //selectie unica si culoare
                        buton_ora.addEventListener('click', () => {
                            // cand un buton e apasat stergem clasa activa
                            document.querySelectorAll('.buton-ora').forEach(butonn => butonn.classList.remove('activ'));
                            
                            //punem clasa activ doar pe butonul selectat
                            buton_ora.classList.add('activ');
                            
                            // facem butonul de a rezerva vizibl
                            ora_selectata = ora;
                            buton_rezerva.style.display = 'block';
                        });

                        cointainer_ore.appendChild(buton_ora); // adaugam butonul
                    });

                }
            }
        }catch(e){
            //in caz de eroare
            mesaj_sloturi.textContent = "Nu exista programari in weekend!";
            mesaj_sloturi.style.color = "#d9534f";
        }    
    }

    //cand facem click pe butonul de rezerva
    buton_rezerva.addEventListener('click', async () => {
        //preluam datele
        const cod_s = selecteaza_specializare.value;
        const cod_d = selecteaza_doctor.value;
        const data_aleasa = selecteaza_data.value.split(" ")[0];
        ora_selectata = ora_selectata
        
        buton_rezerva.disabled = true;

        const date_extrase = {
            cod_specializare : cod_s,
            cod_doctor : cod_d,
            data : data_aleasa,
            ora : ora_selectata
        };

        try{
            raspuns = await fetch('http://127.0.0.1:5000/api/programare',{
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(date_extrase)
            });

            const rez = await raspuns.json(); //asteptam raspunsul cu json-ul primit

            if(rez.status === "succes"){
                window.location.reload();
            }else{
                alert("A aparut o eroare. Incearca din nou.")
                buton_rezerva.disabled = false;
            }

        }catch{
            alert("A aparut o eroare. Incearca din nou.")
            buton_rezerva.disabled = false;
        }

    });




    selecteaza_data.addEventListener('change', deseneaza_sloturi_disponibile);

    selecteaza_doctor.addEventListener('change', () => {
        if(selecteaza_data.value){
            deseneaza_sloturi_disponibile();
        }
    });

    incarca_specializari();
});