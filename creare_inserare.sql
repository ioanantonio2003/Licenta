--TABELA UTILIZATOR

CREATE TABLE utilizator (
    cod_utilizator INTEGER PRIMARY KEY AUTOINCREMENT,
    nume_utilizator TEXT NOT NULL,
    prenume_utilizator TEXT NOT NULL,
    email TEXT NOT NULL,
    parola TEXT NOT NULL,
    cnp TEXT NOT NULL UNIQUE,
    varsta INTEGER NOT NULL,
    telefon TEXT NOT NULL,
    rol TEXT NOT NULL DEFAULT 'Pacient'
);

--TABELA SPECIALIZARE

CREATE TABLE specializare (
    cod_specializare INTEGER PRIMARY KEY AUTOINCREMENT,
    nume_specializare TEXT NOT NULL UNIQUE
);

--TABELA DOCTOR

CREATE TABLE doctor (
    cod_doctor INTEGER PRIMARY KEY AUTOINCREMENT,
    nume_doctor TEXT NOT NULL,
    prenume_doctor TEXT NOT NULL,
    cod_specializare INTEGER NOT NULL,
    program_luni TEXT NOT NULL,
    program_marti TEXT NOT NULL,
    program_miercuri TEXT NOT NULL,
    program_joi TEXT NOT NULL,
    program_vineri TEXT NOT NULL,
    FOREIGN KEY(cod_specializare) REFERENCES specializare(cod_specializare)
);

-- TABELA PROGRAMARE

CREATE TABLE programare (
    cod_programare INTEGER PRIMARY KEY AUTOINCREMENT,
    cod_utilizator INTEGER NOT NULL,
    cod_doctor INTEGER NOT NULL,
    data DATE,
    ora_inceput TEXT NOT NULL,
    status TEXT DEFAULT 'Comfirmata',
    FOREIGN KEY(cod_utilizator) REFERENCES utilizator(cod_utilizator),
    FOREIGN KEY(cod_doctor) REFERENCES doctor(cod_doctor)
);

drop table programare;

drop table programare;

--TABELA RAPORT

CREATE TABLE raport (
    cod_raport INTEGER PRIMARY KEY AUTOINCREMENT,
    data_programare date NOT NULL,
    cod_utilizator INTEGER NOT NULL,
    cod_doctor INTEGER NOT NULL,
    diagnostic TEXT NOT NULL,
    note TEXT NOT NULL,
    tratament TEXT NOT NULL,
    FOREIGN KEY(cod_utilizator) REFERENCES utilizator(cod_utilizator),
    FOREIGN KEY(cod_doctor) REFERENCES doctor(cod_doctor)
);

--TABELA INDISPONIBILITATE_DOCTOR

CREATE TABLE indisponibilitate_doctor (
    cod_absenta INTEGER PRIMARY KEY AUTOINCREMENT,
    cod_doctor INTEGER NOT NULL,
    data_inceput DATE NOT NULL,
    data_sfarsit DATE NOT NULL,
    motiv_absenta TEXT,
    FOREIGN KEY(cod_doctor) REFERENCES doctor(cod_doctor)
);

--TABELA RECENZIE

CREATE TABLE recenzie (
    cod_recenzie INTEGER PRIMARY KEY AUTOINCREMENT,
    cod_utilizator INTEGER NOT NULL,
    cod_doctor INTEGER NOT NULL,
    nota INTEGER NOT NULL,
    experienta TEXT,
    FOREIGN KEY(cod_utilizator) REFERENCES utilizator(cod_utilizator),
    FOREIGN KEY(cod_doctor) REFERENCES doctor(cod_doctor)
);

drop table recenzie;

--INSERARE SPECIALIZARI

INSERT INTO specializare(nume_specializare) VALUES
            ('Cardiologie'),
            ('Pneumologie'),
            ('Gastroenterologie'),
            ('Nefrologie'),
            ('Endocrinologie'),
            ('Neurologie'),
            ('Reumatologie'),
            ('Hematologie');

--INSERARE DOCTOI

INSERT INTO doctor(nume_doctor, prenume_doctor, cod_specializare, program_luni, program_marti, program_miercuri, program_joi, program_vineri) VALUES
            ('Ioan', 'Antonio', 1, '8-16','8-16','8-16','8-16','8-16'),
            ('Popa', 'Alexandru', 1, '12-20','12-20','12-20','12-20','12-20'),
            ('Maxim', 'Dorel', 2, '8-16', '8-16', '8-16', '8-16', 'NU'),
            ('Tanase', 'Cosmin', 3, '8-16','8-16','8-16','8-16','8-16'),
            ('Troca', 'Cornel', 3, '12-20','12-20','12-20','12-20','12-20'),
            ('Pasare', 'Maria', 4, '10-18','10-18','10-18','10-18','10-18'),
            ('Glod', 'Laurentiu', 5, '10-18','10-18','10-18','10-18','10-18'),
            ('Floare', 'Denisa', 5, '10-18','10-18','NU','10-18','10-18'),
            ('Popescu', 'Marian', 6, '8-16','8-16','8-16','8-16','8-16'),
            ('Gheorghe', 'Vlad', 6, '10-18','10-18','10-18','10-18','10-18'),
            ('Branza', 'Eusebiu', 7, '12-20','12-20','12-20','12-20','12-20'),
            ('Lat', 'Mario', 8, '8-16','8-16','8-16','8-16','8-16'),
            ('Lawrence', 'Abigail', 8, '10-18','10-18','10-18','10-18','10-18'),
            ('Stan', 'Filip', 8, 'NU','12-20','12-20','12-20','NU');
            
--TESTE

INSERT INTO utilizator(nume_utilizator, prenume_utilizator, email, cnp, varsta, telefon, rol) VALUES 
            ('test','test','test','test',1,'test','test');



            
INSERT INTO programare(cod_utilizator, cod_doctor, data, motiv_programare) VALUES 
            (1,1,'2026-04-01','test');

            
INSERT INTO raport(cod_programare, cod_utilizator, cod_doctor, diagnostic, note, tratament) VALUES 
            (1,1,1,'test','test','test');

INSERT INTO indisponibilitate_doctor(cod_doctor, data_inceput, data_sfarsit, motiv_absenta) VALUES
            (3, '2026-04-01', '2026-04-02', 'test');

INSERT INTO indisponibilitate_doctor(cod_doctor, data_inceput, data_sfarsit, motiv_absenta) VALUES
            (3, '2026-04-013', '2026-04-15', 'test');


INSERT INTO recenzie(cod_utilizator, cod_doctor, nota, experienta) VALUES
            (1,1,5,'test');

INSERT INTO programare(cod_utilizator, cod_doctor,data, ora_inceput, motiv_programare) VALUES
            (10,1,'2026-04-06', '15:30', '-');

INSERT INTO indisponibilitate_doctor(cod_doctor, data_inceput, data_sfarsit, motiv_absenta) VALUES
            (1, '2026-04-01', '2026-04-07', 'test');   

delete from indisponibilitate_doctor;

delete from programare;

INSERT INTO programare(cod_utilizator, cod_doctor,data, ora_inceput) VALUES
            (10,1,'2026-04-06', '15:30');

INSERT INTO programare(cod_utilizator, cod_doctor,data, ora_inceput) VALUES
            (10,1,'2026-04-09', '15:30');

INSERT INTO programare(cod_utilizator, cod_doctor,data, ora_inceput) VALUES
            (17,1,'2026-04-06', '15:30');

INSERT INTO programare(cod_utilizator, cod_doctor,data, ora_inceput) VALUES
            (17,1,'2026-04-09', '15:30');

SELECT d.cod_doctor, d.nume_doctor, d.prenume_doctor,ROUND(AVG(r.nota),1) as medie,COUNT(r.cod_recenzie) as numar
                    FROM doctor d LEFT JOIN recenzie r ON d.cod_doctor = r.cod_doctor
                    GROUP BY d.cod_doctor;

INSERT INTO recenzie(cod_utilizator, cod_doctor, nota, experienta) VALUES
            (17,1,5,'asdaasda');

INSERT INTO recenzie(cod_utilizator, cod_doctor, nota, experienta) VALUES
            (17,1,4,'sadsds');

INSERT INTO recenzie(cod_utilizator, cod_doctor, nota, experienta) VALUES
            (17,3,5,'asdasda');


SELECT r.nota, r.experienta, u.prenume_utilizator
                   FROM recenzie r JOIN utilizator u on r.cod_utilizator = u.cod_utilizator
                   WHERE r.cod_doctor = 3 AND r.experienta != '';

SELECT r.data_programare, r.diagnostic, r.note, r.tratament, d.nume_doctor, d.prenume_doctor
FROM raport r JOIN doctor d ON r.cod_doctor = d.cod_doctor
WHERE cod_utilizator = 17
ORDER BY r.data_programare ASC;

            
INSERT INTO raport(data_programare, cod_utilizator, cod_doctor, diagnostic, note, tratament) VALUES 
            ('2026-04-10',17,1,'test','test','test');
INSERT INTO raport(data_programare, cod_utilizator, cod_doctor, diagnostic, note, tratament) VALUES 
            ('2026-04-09',17,2,'test','test','test');

SELECT cod_doctor, nume_doctor, prenume_doctor FROM doctor;

SELECT data from programare WHERE cod_doctor = 1 and cod_utilizator = 17;

SELECT cod_utilizator, prenume_utilizator, nume_utilizator FROM utilizator WHERE rol = "Pacient" ORDER BY nume_utilizator,prenume_utilizator;

select * from utilizator where cnp = '-';

INSERT INTO programare(cod_utilizator, cod_doctor,data, ora_inceput) VALUES
            (23,1,'2026-04-02', '10:30');
INSERT INTO programare(cod_utilizator, cod_doctor,data, ora_inceput) VALUES
            (17,1,'2026-04-14', '16:30');
INSERT INTO programare(cod_utilizator, cod_doctor,data, ora_inceput) VALUES
            (17,1,'2026-04-15', '15:30');
INSERT INTO programare(cod_utilizator, cod_doctor,data, ora_inceput) VALUES
            (17,1,'2026-04-16', '15:30');
INSERT INTO programare(cod_utilizator, cod_doctor,data, ora_inceput) VALUES
            (17,1,'2026-04-17', '15:30');


SELECT * FROM recenzie;


INSERT INTO indisponibilitate_doctor(cod_doctor, data_inceput, data_sfarsit, motiv_absenta) VALUES
            (3, '2026-04-013', '2026-04-15', 'test');

SELECT COUNT(cod_programare) as programari FROM programare WHERE data = '2026-04-18';

select * from utilizator where rol = 'Pacient';


DELETE FROM utilizator
WHERE cod_utilizator <> 19;

delete from recenzie
where cod_utilizator <> 23;

INSERT INTO recenzie(cod_utilizator, cod_doctor, nota, experienta) VALUES
            (20,1,5,'Un doctor minunat!');

INSERT INTO recenzie(cod_utilizator, cod_doctor, nota, experienta) VALUES
            (21,1,3,'Nu a fost pe gustul meu.');

INSERT INTO recenzie(cod_utilizator, cod_doctor, nota, experienta) VALUES
            (22,1,5,'Extraordinar.');

INSERT INTO recenzie(cod_utilizator, cod_doctor, nota, experienta) VALUES
            (22,2,4,'Ok');


INSERT INTO raport(data_programare, cod_utilizator, cod_doctor, diagnostic, note, tratament) VALUES 
            ('2026-04-02',23,1,'Bronșită acută','Pacientul prezintă tuse productivă de aproximativ 5 zile, însoțită de febră moderată (38°C), fatigabilitate și ușoară dispnee la efort.','Repaus la domiciliu 5-7 zile,Hidratare corespunzătoare,Inhalații cu aburi');
