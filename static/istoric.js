document.addEventListener("DOMContentLoaded", async () =>{

    //preluam id-urile pentru containere
    const container_viitoare = document.getElementById("container-viitoare");
    const container_finalizate = document.getElementById("container-finalizate");

    //functia care preia programarile
    async function preia_istoric() {
        try{
            const raspuns = await fetch('http://127.0.0.1:5000/api/istoric'); //facem apelul in app.py
            const rez = await raspuns.json(); //asteptam toate programarile

            if(rez.status === "succes"){
                deseneaza_viitoare(rez.programari_viitoare)
                deseneaza_finalizate(rez.programari_finalizate)
            }else{
                container_viitoare.innerHTML = '<p class="mesaj-gol">Eroare la încărcarea datelor</p>';
                container_finalizate.innerHTML = '';
            }

        }catch(e){
            console.error("Eroare la primirea datelor:", e);
        }
    }

    //functia pentru a desena programarille viitoare
    function deseneaza_viitoare(programari){
        container_viitoare.innerHTML = ''; //textul e gol
        //in cazul in care nu avem nici o programare in viitor
        if (programari.length === 0) {
            container_viitoare.innerHTML = '<p class="mesaj-gol">Nu ai nicio programare în viitor.</p>';
            return;
        }
        
        //pt fiecare programare ii creem un card si un buton pentru anulare
        programari.forEach(programare => {
            const card = document.createElement('div'); //ii creem un div
            card.className = 'card-programare'; //ii dam clasa card-programare

            card.innerHTML = `
                <div class="detalii">
                    <p><strong>Data:</strong> ${programare.data} | <strong>Ora:</strong> ${programare.ora_inceput}</p>
                    <p><strong>Doctor:</strong> ${programare.doctor}</p>
                    <p><strong>Status:</strong> Comfirmată</p>
                </div>
                <button class="buton buton-anulare" onclick = "anuleaza_programare(${programare.cod_programare})">Anulează</button>
            `;
            container_viitoare.appendChild(card);
        });
    }

    //functia pentru stergerea programarii
    window.anuleaza_programare = async function(cod_programare) {
        if (!confirm("Ești sigur că vrei să anulezi această programare?")) return; //pentru siguranta

        const date_extrase = {
            cod_programare : cod_programare
        };

        try{
            //trimitem catre app.py pentru stergere
            raspuns = await fetch('http://127.0.0.1:5000/api/anuleaza_programare',{
                method: "DELETE",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(date_extrase)
            });

            const rez = await raspuns.json(); //asteptam raspunsul cu json-ul primit

            if(rez.status === "succes"){
                    preia_istoric();
                }else{
                    alert("Eroare");
                }

        }catch(e){
            console.log(e)
        }   
    }

    //functia pentru a desena programarile finalizate
    function deseneaza_finalizate(programari){
        container_finalizate.innerHTML = ''; //textul e gol
        //in cazul in care nu avem nici o programare in viitor
        if (programari.length === 0) {
            container_finalizate.innerHTML = '<p class="mesaj-gol">Nu ai nicio programare în trecut.</p>';
            return;
        }

        //pt fiecare programare ii creem un card si pentru recenzie
        programari.forEach(programare => {
            const card = document.createElement('div'); //ii creem un div
            card.className = 'card-programare finalizata'; //ii dam clasa car-programare

            card.innerHTML = `
                <div class="detalii">
                    <p><strong>Data:</strong> ${programare.data} | <strong>Ora:</strong> ${programare.ora_inceput}</p>
                    <p><strong>Doctor:</strong> ${programare.doctor}</p>
                    <p><strong>Status:</strong> Finalizată</p>
                </div>
                <button class="buton buton-recenzie" onclick = "deschide_recenzie('${programare.doctor}', ${programare.cod_doctor})">Lasă Recenzie</button>
            `;
            container_finalizate.appendChild(card);
        });
    }

    let cod_doctor_curent = null;
    const nume_d = document.getElementById("nume-doctor");
    const modal_recenzie = document.getElementById("modal-recenzie");
    const buton_inchidere = document.getElementById("buton-inchidere");
    const buton_trimitere = document.getElementById("buton-trimitere");

    //cand apasam pe butonul apare pagina modal , si text contentul e salvat cu numele doctorului
    window.deschide_recenzie = async function(doctor,cod_doctor) { 
        cod_doctor_curent = cod_doctor;
        nume_d.textContent = doctor;
        modal_recenzie.style.display = 'flex';
    };

    //cand apasam pe butonul de renunta se inchide pagina modal
    buton_inchidere.addEventListener("click", () =>{
        const comentariu = document.getElementById("comentariu");
        modal_recenzie.style.display = 'none';
        comentariu.value = '';
    });

    buton_trimitere.addEventListener("click", async() =>{
        const comentariu = document.getElementById("comentariu").value;
        const nota2 = document.getElementById("nota").value;
        
        const date_extrase = {
            cod_doctor : cod_doctor_curent,
            nota : nota2,
            experienta : comentariu
        };

        try{

            raspuns = await fetch('http://127.0.0.1:5000/api/adauga_recenzie',{
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(date_extrase)
            });

            const rez = await raspuns.json(); //asteptam raspunsul cu json-ul primit

            if(rez.status === "succes"){
                modal_recenzie.style.display = 'none';
                comentariu.value = '';
            }else{
                alert("A aparut o eroare. Incearca din nou.")
            }

        }catch(e){
            alert(e);
        }



    });

    preia_istoric();
});