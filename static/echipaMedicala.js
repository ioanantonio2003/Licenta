document.addEventListener("DOMContentLoaded", async () =>{
    //preluam informatiile necesare
    grid_echipa = document.getElementById("grid-echipa");

    //functia care aifseaza toti doctorii
    async function preia_doctori() {
        try{
            const raspuns = await fetch('http://127.0.0.1:5000/api/echipa_medicala'); //facem apelul in app.py
            const rez = await raspuns.json(); //asteptam toate programarile

            if(rez.status === "succes"){
                deseneaza_doctori(rez.doctori);
            }else{
                grid_echipa.innerHTML = '<p class="mesaj-gol">Eroare la încărcarea datelor</p>';
            }

        }catch(e){
            console.error("Eroare la primirea datelor:", e);
        }
    }

    //functia care creeaza cardurile pentru doctoru si ii adauga in container
    function deseneaza_doctori(doctori){
        grid_echipa.innerHTML = '';

        doctori.forEach(doctor => {
            //pt fiecare doctor creem cardul sii ii aatribuim clasa
            card_doctor = document.createElement('div');
            card_doctor.className = 'card-doctor';

            let nota = '';
            let recenzii = '';

            //daca nu are medie ii dam ca nare nicio nota inca
            if(doctor.medie != 0){
                nota = `⭐ ${doctor.medie} / 5.0`;
            }else{
                nota = 'Nicio notă încă';
            }

            //zicem frumos 1 recenzie/ 2 recenzii
            if(doctor.numar === 1){
                recenzii = '1 recenzie';
            }else{
                recenzii = `${doctor.numar} recenzii`;
            }

            let dis = '';
            let rec = 'Citește recenzii';

            //dezcativam butonul pentru recenzii
            if(doctor.numar === 0){
                dis = 'disabled';
                rec = 'Nu există recenzii'
            }

            card_doctor.innerHTML = `
                <h3>${doctor.nume_complet}</h3>
                <div class="nota-medie">${nota}</div>
                <div class="numar-recenzii">${recenzii}</div>
                <button class="buton-citeste" ${dis} onclick = "deschide_recenzii('${doctor.nume_complet}', ${doctor.cod_doctor})">${rec}</button>
            `;
            grid_echipa.appendChild(card_doctor)
        });
    }

    //preluam informatiile
    const modal_recenzii = document.getElementById("modal-recenzii");
    const titlu_doctor = document.getElementById("titlu-doctor");
    const container_recenzii = document.getElementById("container-recenzii");
    const buton_inchide = document.getElementById("buton-inchide-modal");

    //functia unde primim recenziile de la un anumit doctor si le afisam
    window.deschide_recenzii = async function(nume_complet, cod_doctor) {
        titlu_doctor.textContent = `Recenzii Dr.${nume_complet}`
        modal_recenzii.style.display = 'flex';

        try{

            raspuns = await fetch(`http://127.0.0.1:5000/api/recenzii/${cod_doctor}`);

            const rez = await raspuns.json(); //asteptam raspunsul cu json-ul primit

            if(rez.status === "succes"){
                container_recenzii.innerHTML = '';

                recenzii = rez.recenzii;

                recenzii.forEach(recenzie => {
                    card_recenzie = document.createElement('div');
                    card_recenzie.className = 'recenzie';

                    card_recenzie.innerHTML = `
                        <div class="header-recenzie">
                            <span class="stele">⭐ ${recenzie.nota} / 5</span>
                            <span>De la: ${recenzie.prenume_utilizator}</span>
                        </div>
                        <p>"${recenzie.experienta}"</p>
                    `;

                    container_recenzii.appendChild(card_recenzie);
                });
                
            }else{
                alert("A aparut o eroare. Incearca din nou.");
            }
        }catch(e){
            alert(e);
        }
    }


    buton_inchide.addEventListener('click', () =>{
        modal_recenzii.style.display = 'none';
    });

    preia_doctori();
});