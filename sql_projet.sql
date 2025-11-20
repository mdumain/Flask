DROP TABLE IF EXISTS foret;
DROP TABLE IF EXISTS type_foret;

CREATE TABLE type_foret(

    id_type_foret INT AUTO_INCREMENT,
    libelle_type VARCHAR(50),
    image VARCHAR(50),
    PRIMARY KEY (id_type_foret)

);
CREATE TABLE foret(
    id_foret INT AUTO_INCREMENT,
    surface INT,
    date_relevee DATE,
    localisation VARCHAR(40),
    nb_arbre_are INT,
    type_foret_id INT,
    cout_entretien NUMERIC(60,2),
    photo VARCHAR(50),
    PRIMARY KEY (id_foret),
    CONSTRAINT fk_type_foret FOREIGN KEY (type_foret_id) REFERENCES type_foret(id_type_foret)

);






INSERT INTO type_foret(id_type_foret, libelle_type, image) VALUES
(NULL ,'Tropicale','tropicale.jpeg'), -- 1
(NULL ,'Taiga','taiga.jpg'), -- 2
(NULL ,'Jungle','jungle.jpg'), -- 3
(NULL ,'Sombre','sombre.jpg'), -- 4
(NULL ,'Amazonienne','amazonie.jpg'), -- 5
(NULL ,'Tempéré','tempere.jpg'); -- 6


INSERT INTO foret (id_foret, surface,date_relevee,localisation,nb_arbre_are,type_foret_id,cout_entretien, photo) VALUES
(NULL   , 1500, '2020-02-02', 'Bangui', 5, 1, 20.5, 'img_bangui.png'),
(NULL   , 6000, '2019-01-24', 'Deggendorf', 6, 6, 80.3, 'img_Deggendorf.png' ),
(NULL   , 7800, '2013-08-11', 'Manaus', 7, 5, 125.25, 'img_Manaus.png' ),
(NULL   , 300, '2015-09-12', 'Tomsk', 8, 2, 30.2, 'img_Tomsk.png' ),
(NULL   , 340, '2020-10-23', 'Boende', 9, 3, 80.6, 'img_Boende.png' ),
(NULL   , 1500, '2020-09-01', 'Aokigahara', 10, 4, 20.5, 'img_Aokigahara.png' ),
(NULL   , 740, '2008-08-15', 'Blair', 9, 4, 43.2, 'img_Blair.png' ),
(NULL   , 25000, '2017-02-14', 'Jakarta', 8, 1, 13.1, 'img_Jakarta.png' ),
(NULL   , 5300, '2018-03-23', 'Bussang', 7, 6, 20.6, 'img_Bussang.png' ),
(NULL   , 2000, '2015-01-30', 'Kupio', 6, 2, 20.7, 'img_Kupio.png');


ALTER TABLE foret
DROP FOREIGN KEY fk_type_foret;


ALTER TABLE foret
ADD CONSTRAINT fk_forets_types
FOREIGN KEY (type_foret_id)
REFERENCES type_foret (id_type_foret)
ON DELETE CASCADE
ON UPDATE CASCADE;

SELECT COUNT(*) AS Nombre_foret, type_foret.libelle_type
FROM foret
LEFT JOIN type_foret
ON foret.type_foret_id = type_foret.id_type_foret
GROUP BY type_foret.libelle_type
