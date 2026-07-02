document.addEventListener("DOMContentLoaded", async ()=>{
    const azi = document.getElementById("azi");
    const viitoare = document.getElementById("viitoare");
    const pacienti = document.getElementById("pacienti");
    const doctori = document.getElementById("doctori");

    try{
        const raspuns = await fetch('http://127.0.0.1:5000/api/get_dashboard'); //facem apelul in app.py
        const rez = await raspuns.json(); //asteptam toate specializarile

        if(rez.status === "succes"){
            //populam cardurile count
            azi.textContent = rez.programari_azi;
            viitoare.textContent = rez.programari_viitoare;
            pacienti.textContent = rez.utilizatori;
            doctori.textContent = rez.doctori;

            //populam top 3 doctori
            const top_doctori = document.getElementById('top-doctori');
            top_doctori.innerHTML = rez.top_doctori.map((doctor, index) => `
                <div class="lista-item">
                    <strong>#${index + 1} ${doctor.nume_complet}</strong> 
                    <span style="color: #28a745;">${doctor.programari} vizite</span>
                </div>
            `).join('');

            //populam recenziile
            const rec = document.getElementById('recenzii');
            rec.innerHTML = rez.recenzii.map(rec => `
                <div class="lista-item" style="flex-direction: column; align-items: flex-start; gap: 5px;">
                    <div style="width: 100%; display: flex; justify-content: space-between;">
                        <strong>⭐ ${rec.nota}/5</strong>
                        <span style="font-size: 13px; color:#28a745;">Pentru ${rec.nume_doctor}</span>
                    </div>
                    <em style="font-size: 14px;">"${rec.experienta}"</em>
                </div>
            `).join('');

            //populam absentele
            const absente = document.getElementById('absente');
            if (rez.absente.length > 0) {
                absente.innerHTML = rez.absente.map(concediu => `
                    <div class="lista-item">
                        <strong>${concediu.nume_complet}</strong> 
                        <span style="color: #e74c3c; font-size: 13px;">${concediu.motiv_absenta}</span>
                    </div>
                `).join('');
            } else {
                absente.innerHTML = '<p class="mesaj-gol">Toți medicii sunt la cabinet astăzi.</p>';
            }

            //creem graficul
            const grafic = document.getElementById('specializari').getContext('2d');
            const specializari = rez.distributie.map(s => s.nume_specializare);
            const numar = rez.distributie.map(s => s.total);

            new Chart(grafic, {
                type: 'doughnut',
                data: {
                    labels: specializari,
                    datasets: [{
                        data: numar,
                        // Câteva culori predefinite frumoase
                        backgroundColor: ['#1a293b', '#28a745', '#17a2b8', '#ffc107', '#e74c3c', '#6f42c1', '#42f5d4', '#9c0b6b'],
                        borderWidth: 1
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    plugins: {
                        legend: { position: 'right' }
                    }
                }
            });
           
        }

    }catch(e){
            console.error("Eroare la trimiterea datelor:", e);
    }
});