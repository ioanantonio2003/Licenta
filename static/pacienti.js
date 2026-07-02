document.addEventListener("DOMContentLoaded", async ()=>{
    const grid_pacienti = document.getElementById("grid-pacienti");
    const bara_cautare = document.getElementById("bara-cautare");
    const modal_programari = document.getElementById("modal-programari");
    const titlu_modal = document.getElementById("titlu-modal");
    const buton_inchidere = document.getElementById("buton-inchidere");
    const programari = document.getElementById("programari");
    let pacienti = [];


     async function preia_pacienti() {
        try{
            const raspuns = await fetch('http://127.0.0.1:5000/api/pacienti'); //facem apelul in app.py
            const rez = await raspuns.json(); //asteptam toate programarile

            if(rez.status === "succes"){
                pacienti = rez.pacienti;
                deseneaza_pacienti(rez.pacienti);
            }else{
                container_viitoare.innerHTML = '<p class="mesaj-gol">Eroare la încărcarea datelor</p>';
                container_finalizate.innerHTML = '';
            }

        }catch(e){
            console.error("Eroare la primirea datelor:", e);
        }
    }

    function deseneaza_pacienti(pacienti){
        grid_pacienti.innerHTML = '';

        pacienti.forEach(pacient => {
            const card = document.createElement('div'); //ii creem un div
            card.className = 'card-pacient'; //ii dam clasa card-pacient

            card.innerHTML = `
                <div>
                    <div class="nume-pacient">${pacient.nume_complet}</div>
                    <div class="detalii-pacient">
                        <strong>CNP:</strong> ${pacient.cnp} <br>
                        <strong>Vârstă:</strong> ${pacient.varsta} <br>
                        <strong>Telefon:</strong> ${pacient.telefon} <br>
                        <strong>Email:</strong> ${pacient.email} <br>
                    </div>
                </div>
                <button class="buton-programari" onclick="deschidere_programari(${pacient.cod_utilizator}, '${pacient.nume_complet}')">
                     Vezi Programări
                </button>
            `;
            grid_pacienti.appendChild(card);

        });
    };

    bara_cautare.addEventListener('input', (e) =>{
        const text = e.target.value.toLowerCase();

        const pacienti_selectati = pacienti.filter(pacient =>{
            const nume = pacient.nume_complet.toLowerCase().includes(text);
            const cnp = (pacient.cnp || "").toLowerCase().includes(text); //in caz de nimic
            return nume || cnp;
        });

        deseneaza_pacienti(pacienti_selectati);
    });

    window.deschidere_programari = async function(cod_pacient, pacient) {
        titlu_modal.textContent = `Programari : ${pacient}`;
        modal_programari.style.display = 'flex';

        try{

            raspuns = await fetch(`http://127.0.0.1:5000/api/programari_pacient/${cod_pacient}`)
            const rez = await raspuns.json(); //asteptam raspunsul cu json-ul primit

            if(rez.status === "succes"){
                if(rez.programari.length === 0){
                    programari.innerHTML = '<p class="mesaj-gol">Pacientul nu are nicio programare viitoare.</p>';
                }else{
                    programari.innerHTML = rez.programari.map(programare => `
                        <div class="item-programare">
                            <p><strong>Dată:</strong> ${programare.data} la ora <strong>${programare.ora_inceput}</strong></p>
                            <p><strong>Doctor:</strong> ${programare.doctor}</p>
                        </div>
                    `).join('');
                }
            }else{
                alert("A aparut o eroare. Incearca din nou.")
            }

        }catch(e){
            alert(e);
        }
    };

    buton_inchidere.addEventListener("click", () =>{
        modal_programari.style.display = 'none';
    });

    preia_pacienti();
});