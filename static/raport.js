document.addEventListener("DOMContentLoaded", async () =>{
    const container_rapoarte = document.getElementById("container-rapoarte");

    //functia care preia rapoartele
    async function preia_rapoarte() {
        try{
            const raspuns = await fetch('http://127.0.0.1:5000/api/raport'); //facem apelul in app.py
            const rez = await raspuns.json(); //asteptam toate programarile

            if(rez.status === "succes"){
                deseneaza_rapoarte(rez.rapoarte)
            }else{
                container_rapoarte.innerHTML = '<p class="mesaj-gol">Eroare la încărcarea datelor</p>';
            }

        }catch(e){
            console.error("Eroare la primirea datelor:", e);
        }
    }

    function deseneaza_rapoarte(rapoarte){
         container_rapoarte.innerHTML = '';

         rapoarte.forEach(raport => {
            card_raport = document.createElement('div');
            card_raport.className = 'card-raport';

            //preluam informatiile necesare
            const data_programare = raport['data_programare'];
            const nume_complet = raport['nume_complet'];
            const diagnostic = raport['diagnostic'];
            const note = raport['note'];
            const tratament = raport['tratament'];

            card_raport.innerHTML = `
                <div class="antet-raport">
                    <div>
                        <strong>Dată consultație:</strong> ${data_programare} <br>
                        <strong>Doctor:</strong> ${nume_complet}
                    </div>
                    <div>
                        <button class="buton-pdf">Descarcă PDF</button>
                    </div>
                </div>

                <div class="camp-raport">
                    <h4>Diagnostic</h4>
                    <p>${diagnostic}</p>
                </div>

                <div class="camp-raport">
                    <h4>Note</h4>
                    <p>${note}</p>
                </div>

                <div class="camp-raport">
                    <h4>Tratament</h4>
                    <p>${tratament}</p>
                </div>
            `;

            const butonDescarca = card_raport.querySelector('.buton-pdf'); //butonul curent

            //la click
            butonDescarca.addEventListener('click', (eveniment) => {
                const cardulCorect = eveniment.target.closest('.card-raport');

                if (cardulCorect) {
                    // ii adaugam clasa activ
                    cardulCorect.classList.add('print-activ');

                    // delay si ii scoatem activ
                    setTimeout(() => {
                        window.print();
                        cardulCorect.classList.remove('print-activ');
                    }, 100);
                }
            });

            container_rapoarte.appendChild(card_raport);
         });
    }

    
    preia_rapoarte();
});