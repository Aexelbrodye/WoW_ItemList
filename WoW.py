import json
import os

item_liste = {}
item_liste["DK_Tank"] = {}
item_liste["DK_DD"] = {}
item_liste["Dudu_Heal"] = {}
item_liste["Dudu_Tank"] = {}
item_liste["Hunter"] = {}



item_liste["DK_Tank"]["Kopf"] = [
     
            {
                "Item": "HC Geweihter Gesichtsschutz des Geißelfürsten",
                "Quelle": "Eiskronenzitadelle (HC T10 Set Token)",
                "Besessen": False
            },
            {
                "Item": "Gesichtsschutz des Geißelfürsten",
                "Quelle": "Händler (95 Emblem des Frosts)",
                "Besessen": False
            },
            {
                "Item": "Zerbrochener Widderschädelhelm",
                "Quelle": "Eiskronenzitadelle 25(Lady Todeswisper)",
                "Besessen": False
            }
        ]
item_liste["DK_Tank"]["Hals"]= [
            {
                "Item": "HC Malachitschlinge",
                "Quelle": "Eiskronenzitadelle 25(Valithria Traumwandler)",
                "Besessen": False
            },
            {
                "Item": "Galleverkrustetes Medallion",
                "Quelle": "Eiskronenzitadelle 25(Modermiene)",
                "Besessen": False
            },
            {
                "Item": "Mark'gars Kratzender Halsreif",
                "Quelle": "Eiskronenzitadelle 10(Lord Mark'gar)",
                "Besessen": False
            }
        ]
item_liste["DK_Tank"]["Schulter"] = [
            {
                "Item": "HC Geweihte Schulterstücke des Geißelfürsten",
                "Quelle": "Eiskronenzitadelle (HC T-10 Set Token)",
                "Besessen": False
            },
            {
                "Item": "Schulterstücke des Geißelfürsten",
                "Quelle": "Händler (95 Embleme des Frosts)",
                "Besessen": False

            },
            {
                "Item": "Schulterstücke des Kommandanten der Knochenwache",
                "Quelle": "Eiskronenzitadelle 25(Luftschlacht)",
                "Besessen": False
            }
        ]
item_liste["DK_Tank"]["Rücken"]=[
            {
                "Item": "HC Königlicher Purpurumhang",
                "Quelle":"Eiskronenzitalle 25(Rat der Blutprinzen)",
                "Besessen": False
            },
            {
                "Item": "Winterumhang der Schildwache",
                "Quelle": "Händler (95 Embleme des Frosts)",
                "Besessen": False
            },
            {
                "Item": "Umhang der vielen Häute",
                "Quelle": "Eiskronenzitadelle 10(Fauldarm)",
                "Besessen": False
            }
        ]
item_liste["DK_Tank"]["Brust"]= [
            {
                "Item":"HC Geweihter Brustschutz des Geißelfürsten",
                "Quelle":"Eiskronenzitadelle (HC T10-Set Token)",
                "Besessen": False
            },
            {
                "Item":"Brustschutz des Geißelfürsten",
                "Quelle":"Eiskronenzitadelle (95 Embleme des Frosts)",
                "Besessen": False
            }
        ]
item_liste["DK_Tank"]["Armschienen"]=[
            {
                "Item":"HC Gargoylespeichelarmschienen",
                "Quelle":"Eiskronenzitadelle 10(Todesbringer Saurfang)",
                "Besessen": False
            },
            {
                "Item":"HC Armschienen der dunklen Abrechnung",
                "Quelle":"Eiskronenzitadelle 25(Lord Mark'gar)",
                "Besessen": False
            },
            {
                "Item":"Gargoylespeichelarmschienen",
                "Quelle":"Eiskronenzitadelle 10(Todesbringer Saurfang)",
                "Besessen": False
            },
            {
                "Item":"Armschienen der dunklen Abrechnung",
                "Quelle":"Eiskronenzitadelle 25(Lord Mark'gar)",
                "Besessen": False
            }
        ]
item_liste["DK_Tank"]["Handschuhe"]=[
                        {
                "Item":"HC Geweihte Handschützer des Geißelfürsten",
                "Quelle":"Eiskronenzitadelle (HC T10-Set Token)",
                "Besessen": False
            },
            {
                "Item":"Handschützer des Geißelfürsten",
                "Quelle":"Eiskronenzitadelle (95 Embleme des Frosts)",
                "Besessen": False
            }
        ]
item_liste["DK_Tank"]["Gürtel"]=[
                        {
                "Item":"HC Gürtel der gebrochenen Knochen",
                "Quelle":"Eiskronenzitadelle 25(Fauldarm)",
                "Besessen": False
            },
            {
                "Item":"Gürtel der gebrochenen Knochen",
                "Quelle":"Eiskronenzitadelle 25(Fauldarm)",
                "Besessen": False
            },
            {
                "Item":"Grünspankettengürtel",
                "Quelle":"Händler (60 Embleme des Frosts)",
                "Besessen": False
            },
            {
                "Item":"HC Eisengürtel der Ymirjar",
                "Quelle":"Eiskronenzitadelle 10(Valithria Traumwandler)",
                "Besessen": False
            },{
                "Item":"Eisengürtel der Ymirjar",
                "Quelle":"Eiskronenzitadelle 10(Valithria Traumwandler)",
                "Besessen": False
            }
        ]
item_liste["DK_Tank"]["Beine"]=[
                        {
                "Item":"HC Geweihte Beinschützer des Geißelfürsten",
                "Quelle":"Eiskronenzitadelle (HC T10 Set Token)",
                "Besessen": False
            },
            {
                "Item":"Beinschützer des Geißelfürsten",
                "Quelle":"Eiskronenzitadelle (95 Embleme des Frosts)",
                "Besessen": False
            },
            {
                "Item":"HC Todgeschmiedete Beinplatten",
                "Quelle":"Eiskronenzitadelle 10(Todesbrinder Saurfang)",
                "Besessen": False
            },{
                "Item":"Todgeschmiedete Beinplatten",
                "Quelle":"Eiskronenzitadelle 10(Todesbrinder Saurfang)",
                "Besessen": False
            }
        ]
item_liste["DK_Tank"]["Füße"]=[
                        {
                "Item":"HC Treter der bevorstehenden Wiederbelebung",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen": False
            },
            {
                "Item":"Treter der bevorstehenden Wiederbelebung",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen": False
            },
            {
                "Item":"Treter des Abkömmlings",
                "Quelle":"Das Rubinsanktum 10(Halion)",
                "Besessen": False
            },
            {
                "Item":"HC Treter des Abkömmlings",
                "Quelle":"Das Rubinsanktum 10(Halion)",
                "Besessen": False
            },
        ]
item_liste["DK_Tank"]["Ringe"]=[
                        {
                "Item":"HC Deviums ewigkalter Ring",
                "Quelle":"Eiskronenzitadelle 25(Valithria Traumwandler)",
                "Besessen": False
            },
            {
                "Item":"HC Molochband",
                "Quelle":"Eiskronenzitadelle 25(Lady Todeswisper)",
                "Besessen": False
            },
            {
                "Item":"Molochband",
                "Quelle":"Eiskronenzitadelle 25(Lady Todeswisper)",
                "Besessen": False
            },
            {
                "Item":"Deviums ewigkalter Ring",
                "Quelle":"Eiskronenzitadelle 25(Valithria Traumwandler)",
                "Besessen": False
            },
            {
                "Item":"Blutiger Ring der Monstrosität",
                "Quelle":"Eiskronenzitadelle 10(Luftschlacht)",
                "Besessen": False
            },
            {
                "Item":"Äschernes Band des Endlosen Mutes",
                "Quelle":"Ruf (Äschernes Verdikt)",
                "Besessen": False
            },

        ]
item_liste["DK_Tank"]["Schmuck"]=[
                        {
                "Item":"HC Sindragosas makelloser Fangzahn",
                "Quelle":"Eiskronenzitadelle 25(Sindragosa)",
                "Besessen": False
            },
            {
                "Item":"HC Versteinerte Zwielichtschuppe",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen": False
            },
            {
                "Item":"Versteinerte Zwielichtschuppe",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen": False
            },
            {
                "Item":"Sindragosas makelloser Fangzahn",
                "Quelle":"Eiskronenzitadelle 25(Sindragosa)",
                "Besessen": False
            },
            {
                "Item":"HC Unidentifiziebares Organ",
                "Quelle":"Eiskronenzitadelle 10(Professor Seuchenmord)",
                "Besessen": False
            },
            {
                "Item":"Korrodierter Skelettschlüssel",
                "Quelle":"Händler (60 Embleme des Frosts)",
                "Besessen": False
            },
            {
                "Item":"Fährmünze der Toten",
                "Quelle":"Eiskronenzitadelle 25(Luftschlacht)",
                "Besessen": False
            }
        ]
item_liste["DK_Tank"]["Waffe"]=[
                        {
                "Item":"HC Glorenzelg, die Hohe Klinge der Silbernen Hand",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen": False
            },
            {
                "Item":"Hc Schwurbinder, Kraft des Waldläufergenerals",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen": False
            },
            {
                "Item":"Glorenzelg, die Hohe Klinge der Silbernen Hand",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen": False
            },
            {
                "Item":"Schwurbinder, Kraft des Waldläufergenerals",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen": False
            },
            {
                "Item":"HC Ramaladnis Schächterklinge",
                "Quelle":"Eiskronenzitadelle 10(Todesbringer Saurfang)",
                "Besessen": False
            },
            {
                "Item":"Ramaladnis Schächterklinge",
                "Quelle":"Eiskronenzitadelle 10(Todesbringer Saurfang)",
                "Besessen": False
            },
            {
                "Item":"HC Ochsenherz",
                "Quelle":"Eiskronenzitadelle 10(Valithria Traumwandler)",
                "Besessen": False
            },{
                "Item":"Ochsenherz",
                "Quelle":"Eiskronenzitadelle 10(Valithria Traumwandler)",
                "Besessen": False
            },
            {
                "Item":"HC Gruftmacher",
                "Quelle":"Eiskronenzitadelle 25(Rat der Blutprinzen)",
                "Besessen": False
            },
            {
                "Item":"Gruftmacher",
                "Quelle":"Eiskronenzitadelle 25(Rat der Blutprinzen)",
                "Besessen": False
            }
            
        ]
item_liste["DK_Tank"]["Siegel"]=[
                        {
                "Item":"Siegel der Anmaßung",
                "Quelle":"Händler (25 Embleme des Triumphs)",
                "Besessen": False
            },
            {
                "Item":"Siegel des Knochengreifen",
                "Quelle":"Händler (30 Embleme des Frosts)",
                "Besessen": False
            }
        ]
    
item_liste["DK_DD"]["Kopf"] = [
         
            {
                "Item": "HC Geweihter Helm des Geißelfürsten",
                "Quelle": "Eiskronenzitadelle (HC T10 Set Token)",
                "Besessen": False
            },
            {
                "Item": "Helm des Geißelfürsten",
                "Quelle": "Händler (95 Emblem des Frosts)",
                "Besessen": False
            },
        ]
item_liste["DK_DD"]["Hals"]=[
            {
                "Item": "HC Penumbraanhänger",
                "Quelle": "Das Rubinsanktum 25(Halion)",
                "Besessen": False
            },
            {
                "Item": "Penumbraanhänger",
                "Quelle": "Das Rubinsanktum 25(Halion)",
                "Besessen": False
            },
            {
                "Item": "HC Lana'thels Kette der Geißelung",
                "Quelle": "Das Eiskronenzitadelle 25(Blutkönigin Lana'thel)",
                "Besessen":False

            },
            {
                "Item": "HC Halsband der hochmütigen Verachtung",
                "Quelle": "Eiskronenzitadelle 10(Blutkönigin Lana'thel)",
                "Besessen":False
            },
            {
                "Item": "Lana'thels Kette der Geißelung",
                "Quelle": "Das Eiskronenzitadelle 25(Blutkönigin Lana'thel)",
                "Besessen":False

            },
            {
                "Item": "HC Onyxnackenschutz der Ahn'kahar",
                "Quelle": "Das Eiskronenzitadelle 25(Blutkönigin Lana'thel)",
                "Besessen":False

            },
            {
                "Item": "Onyxnackenschutz der Ahn'kahar",
                "Quelle": "Das Eiskronenzitadelle 25(Blutkönigin Lana'thel)",
                "Besessen":False

            }
        ]
item_liste["DK_DD"]["Schulter"]=[
            {
                "Item": "Schulterplatten des Geißelfürsten",
                "Quelle": "Eiskronenzitadelle (T-10 Set Token)",
                "Besessen":False
            },
            {
                "Item": "Schulterplatten des Geißelfürsten",
                "Quelle": "Händler (95 Embleme des Frosts)",
                "Besessen":False
            }

        ]
item_liste["DK_DD"]["Rücken"]=[
            {
                "Item": "HC Gewundenes Laken",
                "Quelle":"Eiskronenzitalle 25(Modermiene)",
                "Besessen":False
            },
            {
                "Item": "Gewundenes Laken",
                "Quelle": "Eiskronenzitalle 25(Modermiene)",
                "Besessen":False
            },
            {
                "Item": "HC Saronitgargoyleumhang",
                "Quelle": "Eiskronenzitadelle 10(Luftschlacht)",
                "Besessen":False
            },
            {
                "Item": "HC Schlächterumhang des Schattengewölbes",
                "Quelle": "Eiskronenzitadelle 25(Luftschlacht)",
                "Besessen":False
            }
        ]
item_liste["DK_DD"]["Brust"]=[
            {
                "Item":"HC Kampfplatte des Geißelfürsten",
                "Quelle":"Eiskronenzitadelle (HC T10 Set Token)",
                "Besessen":False
            },
            {
                "Item":"Kampfplatte des Geißelfürsten",
                "Quelle":"Händler (95 Embleme des Frosts)",
                "Besessen":False
            }
        ]
item_liste["DK_DD"]["Armschienen"]=[
            {
                "Item":"HC Armschienen aus Eisbärenklauen",
                "Quelle":"Eiskronenzitadelle 25(Luftschlacht)",
                "Besessen":False
            },
            {
                "Item":"HC Taigabindungen",
                "Quelle":"Eiskronenzitadelle 10(Valithria Traumwandler)",
                "Besessen":False
            },
            {
                "Item":"Taigabindungen",
                "Quelle":"Eiskronenzitadelle 10(Valithria Traumwandler)",
                "Besessen":False
            },
        ]
item_liste["DK_DD"]["Handschuhe"]=[
                        {
                "Item":"HC Geweihte Stulpen des Geißelfürsten",
                "Quelle":"Eiskronenzitadelle (HC T10 Set Token)",
                "Besessen":False
            },
            {
                "Item":"Stulpen des Geißelfürsten",
                "Quelle":"Händler (60 Embleme des Frosts)",
                "Besessen":False
            }
        ]
item_liste["DK_DD"]["Gürtel"]=[
                        {
                "Item":"HC Verbund des Eisigen Gespenstes",
                "Quelle":"Eiskronenzitadelle 25(Valithria Traumwandler)",
                "Besessen":False
            },
            {
                "Item":"Verbund des Eisigen Gespenstes",
                "Quelle":"Eiskronenzitadelle 25(Valithria Traumwandler)",
                "Besessen":False
            },
            {
                "Item":"HC Geätzter Drachenknochengurt",
                "Quelle":"Eiskronenzitadelle 10(Sindragosa)",
                "Besessen":False
            },
            {
                "Item":"Geätzter Drachenknochengurt",
                "Quelle":"Eiskronenzitadelle 10(Sindragosa)",
                "Besessen":False
            },
            {
                "Item":"Bösartiger Gurt",
                "Quelle":"Händler (60 Embleme des Frosts)",
                "Besessen":False
            }
        ]
item_liste["DK_DD"]["Beine"]=[
                        {
                "Item":"HC Beinplatten des Geißelhäschers",
                "Quelle":"Eiskronenzitadelle 25(Valithria Traumwandler)",
                "Besessen":False
            },
            {
                "Item":"Beinplatten des Geißelhäschers",
                "Quelle":"Eiskronenzitadelle 25(Valithria Traumwandler)",
                "Besessen":False
            },
            {
                "Item":"HC Beinschützer der Kriegsmaid",
                "Quelle":"Eiskronenzitadelle 10(Rat der Blutprinzen)",
                "Besessen":False
            },
            {
                "Item":"HC Beinplatten des ätherischen Kampfes",
                "Quelle":"Eiskronenzitadelle 10(Sindragosa)",
                "Besessen":False
            }
        ]
item_liste["DK_DD"]["Füße"]=[
                        {
                "Item":"HC Vormarsch der Apokalypse",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
            {
                "Item":"Vormarsch der Apokalypse",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            }
        ]
item_liste["DK_DD"]["Ringe"]=[
                        {
                "Item":"Äschernes Band der Macht",
                "Quelle":"Ruf (Das Äscherne Verdikt)",
                "Besessen":False
            },
            {
                "Item":"HC Macht der Seuche",
                "Quelle":"Eiskronenzitadelle 25(Fauldarm)",
                "Besessen":False
            },
            {
                "Item":"HC Zarithrians Opfergabe",
                "Quelle":"Das Rubinsanktum 10(Halion)",
                "Besessen":False
            },
            {
                "Item":"Macht der Seuche",
                "Quelle":"Eiskronenzitadelle 25(Fauldarm)",
                "Besessen":False
            },
            {
                "Item":"Ring aus faulenden Sehnen",
                "Quelle":"Eiskronenzitadelle 25(Trash)",
                "Besessen":False
            },
            {
                "Item":"Zarithrians Opfergabe",
                "Quelle":"Das Rubinsanktum 10(Halion)",
                "Besessen":False
            },
            {
                "Item":"HC Kreis des Skelettfürsten",
                "Quelle":"Eiskronenzitadelle 25(Luftschlacht)",
                "Besessen":False
            }
        ]
item_liste["DK_DD"]["Schmuck"]=[
                        {
                "Item":"HC Geschärfte Zwielichtschuppe",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
            {
                "Item":"HC Wille des Todesbringers",
                "Quelle":"Eiskronenzitadelle 25(Todesbringer Saurfang)",
                "Besessen":False
            },
            {
                "Item":"Geschärfte Zwielichtschuppe",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
            {
                "Item":"Wille des Todesbringers",
                "Quelle":"Eiskronenzitadelle 25(Todesbringer Saurfang)",
                "Besessen":False
            }
        ]
item_liste["DK_DD"]["Waffe"]=[
                        {
                "Item":"Schattengram",
                "Quelle":"Eiskronenzitadelle (Quest)",
                "Besessen":False
            },
            {
                "Item":"HC Glorenzelg, die Hohe Klinge der Silbernen Hand",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen":False
            },
            {
                "Item":"Hc Schwurbinder, Kraft des Waldläufergenerals",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen":False
            },
            {
                "Item":"HC Kriegsstreitkolben von Menethil",
                "Quelle":"Eiskronenzitadelle 10(Der Lichkönig)",
                "Besessen":False
            },
            {
                "Item":"Schattenschneide",
                "Quelle":"Eiskronenzitadelle (Quest)",
                "Besessen":False
            },
            {
                "Item":"Kriegsstreitkolben von Menethil",
                "Quelle":"Eiskronenzitadelle 10(Der Lichkönig)",
                "Besessen":False
            }
        ]
item_liste["DK_DD"]["Siegel"]= [
                        {
                "Item":"Siegel des Gehenkten",
                "Quelle":"Händler (30 Embleme des Frosts)",
                "Besessen":False
            }
        ]
    
item_liste["Dudu_Heal"]["Kopf"]=[
     
            {
                "Item": "HC Geweihter peitschergewirkter Helm",
                "Quelle": "Eiskronenzitadelle (HC T10 Set Token)",
                "Besessen":False
            },
            {
                "Item": "Peitschergewirkter Helm",
                "Quelle": "Händler (95 Emblem des Frosts)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Heal"]["Hals"]= [
            {
                "Item": "HC Amulett der Knochenschildwache",
                "Quelle": "Eiskronenzitadelle 25(Lord Mark'gar)",
                "Besessen":False
            },
            {
                "Item": "HC Amulett der Knochenschildwache",
                "Quelle": "Eiskronenzitadelle 25(Lord Mark'gar)",
                "Besessen":False
            },
            {
                "Item": "HC Halsreif aus schmutzigen Diamanten",
                "Quelle": "Eiskronenzitadelle 10(Modermiene)",
                "Besessen":False
            },
            {
                "Item": "HC Purpurroter Halsreif der Blutkönigin",
                "Quelle": "Eiskronenzitadelle 25(BLutkönigin Lana'thel)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Heal"]["Schulter"]= [
            {
                "Item": "HC Geweihte peitschergewirkte Schulterstücke",
                "Quelle": "Eiskronenzitadelle (T-10 Set Token)",
                "Besessen":False
            },
            {
                "Item": "Peitschergewirkte Schulterstücke",
                "Quelle": "Eiskronenzitadelle (60 Embleme des Frosts)",
                "Besessen":False
            } 
        ]
item_liste["Dudu_Heal"]["Rücken"]=[
            {
                "Item": "HC Großumhang des bekehrten Champions",
                "Quelle": "Eiskronenzitadelle 25(Todesbringer Saurfang)",
                "Besessen":False
            },
            {
                "Item": "HC Zerfetztes Cape des Frostbinders",
                "Quelle": "Eiskronenzitadelle 25(Valithria Traumwandler)",
                "Besessen":False
            },
            {
                "Item": "HC Cape des Betrübnisheilers",
                "Quelle": "Eiskronenzitadelle 10(Rat der Blutprinzen)",
                "Besessen":False
            },
            {
                "Item": "Großumhang des bekehrten Champions",
                "Quelle": "Eiskronenzitadelle 25(Todesbringer Saurfang)",
                "Besessen":False
            },
            {
                "Item": "Zerfetztes Cape des Frostbinders",
                "Quelle": "Eiskronenzitadelle 25(Valithria Traumwandler)",
                "Besessen":False
            },
            {
                "Item": "Cape des Betrübnisheilers",
                "Quelle": "Eiskronenzitadelle 10(Rat der Blutprinzen)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Heal"]["Brust"]=[
            {
                "Item": "HC Blutrote Seidenroben",
                "Quelle": "Eiskronenzitadelle 25(Rat der Blutprinzen)",
                "Besessen":False
            },
            {
                "Item": "Tracht aus Fichte und Tanne",
                "Quelle": "Händler (95 Embleme des Frosts)",
                "Besessen":False
            },
            {
                "Item": "HC Blutseelengewandung",
                "Quelle": "Eiskronenzitadelle 10(Rat der Blutprinzen)",
                "Besessen":False
            },
            {
                "Item": "Blutrote Seidenroben",
                "Quelle": "Eiskronenzitadelle 25(Rat der Blutprinzen)",
                "Besessen":False
            }
            
        ]
item_liste["Dudu_Heal"]["Armschienen"]=[
            {
                "Item": "HC Armschienen der feurigen Nacht",
                "Quelle": "Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
            {
                "Item": "HC Armschienen des ewigen Träumens",
                "Quelle": "Eiskronenzitadelle 25(Valithria Traumwandler)",
                "Besessen":False
            },
            {
                "Item": "HC  Ärmel des Todeschirurgen",
                "Quelle": "Eiskronenzitadelle 25(Modermiene)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Heal"]["Handschuhe"]=[
                        {
                "Item": "HC Geweihte peitschergewirkte Stulpen",
                "Quelle": "Eiskronenzitadelle (T-10 Set Token)",
                "Besessen":False
            },
            {
                "Item": "Peitschergewirkte Stulpen",
                "Quelle": "Eiskronenzitadelle (60 Embleme des Frosts)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Heal"]["Gürtel"]=[
             {
                "Item":"HC Blutiger Kittel des Professors",
                "Quelle":"Eiskronenzitadelle 25(Professor Seuchenmord)",
                "Besessen":False
            },
            {
                "Item":"HC Zerschmetternder Eisgespenstergürtel",
                "Quelle":"Eiskronenzitadelle 25(Lord Mark'gar)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Heal"]["Beine"]=[
                        {
                "Item":"HC Geweihte peitschergewirkte Beinplatten",
                "Quelle":"Eiskronenzitadelle 25(HC T10 Set Token)",
                "Besessen":False
            },
            {
                "Item":"Peitschergewirkte Beinplatten",
                "Quelle":"Händler (95 Embleme des Frosts)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Heal"]["Füße"]=[
                        {
                "Item":"HC Stiefel des Seuchenwissenschaftlers",
                "Quelle":"Eiskronenzitadelle 25(Fauldarm)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Heal"]["Ringe"]=[
                        {
                "Item":"HC Ring der phasenweisen Regeneration",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
            {
                "Item":"Äschernes Band der endlosen Weisheit",
                "Quelle":"Ruf (Das Ärscherne Verdikt)",
                "Besessen":False
            },
            {
                "Item":"HC Erinnerung von Malygos",
                "Quelle":"Eiskronenzitadelle 25(Sindragosa)",
                "Besessen":False
            },
            {
                "Item":"HC Mark'gars kaltes Auge",
                "Quelle":"Eiskronenzitadelle 25(Lord Mark'gar)",
                "Besessen":False
            },
            {
                "Item":"Erinnerung von Malygos",
                "Quelle":"Eiskronenzitadelle 25(Sindragosa)",
                "Besessen":False
            },
            {
                "Item":"Mark'gars kaltes Auge",
                "Quelle":"Eiskronenzitadelle 25(Lord Mark'gar)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Heal"]["Schmuck"]=[
                        {
                "Item":"HC Leuchtende Zwielichtschuppe",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
            {
                "Item":"HC Althors Abakus",
                "Quelle":"Eiskronenzitadelle 25(Luftschiff)",
                "Besessen":False
            },
            {
                "Item":"Leuchtende Zwielichtschuppe",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
            {
                "Item":"Geläuterter Mondstaub",
                "Quelle":"Händler (60 Embleme des Frosts)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Heal"]["Waffe"]=[
                        {
                "Item":"HC Trauma",
                "Quelle":"Eiskronenzitadelle 25(Modermiene)",
                "Besessen":False
            },
            {
                "Item":"HC Königliches Szepter von Terenas II",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen":False
            },
            {
                "Item":"HC Tel'thas, Dolch des Blutkönigs",
                "Quelle":"Eiskronenzitadelle 10(Der Lichkönig)",
                "Besessen":False
            },
            {
                "Item":"HC Gefrorener Knochenstachel",
                "Quelle":"Eiskronenzitadelle 25(Lord Mark'gar)",
                "Besessen":False
            },
            {
                "Item":"Trauma",
                "Quelle":"Eiskronenzitadelle 25(Modermiene)",
                "Besessen":False
            },
            {
                "Item":"Königliches Szepter von Terenas II",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Heal"]["Offhand"] = [
             {
                "Item":"HC Sonnenuhr der ewigen Abenddämmerung",
                "Quelle":"Eiskronenzitadelle 25(Sindragosa)",
                "Besessen":False
            },
            {
                "Item":"Sonnenuhr der ewigen Abenddämmerung",
                "Quelle":"Eiskronenzitadelle 25(Sindragosa)",
                "Besessen":False
            },
            {
                "Item":"HC Schattenseidenspindel",
                "Quelle":"Eiskronenzitadelle 25(Rat der Blutprinzen)",
                "Besessen":False
            },
            {
                "Item":"Schattenseidenspindel",
                "Quelle":"Eiskronenzitadelle 25(Rat der Blutprinzen)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Heal"]["Götze"]= [
                        {
                "Item":"Götze der schwarzen Weide",
                "Quelle":"Händler (30 Embleme des Frosts)",
                "Besessen":False
            },
            {
                "Item":"Götze der Erweckung",
                "Quelle":"Händler (25 Embleme der Ehre)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Tank"]["Kopf"]= [
            {
                "Item": "HC Geweihter peitschergewirkter Kopfschutz",
                "Quelle": "Eiskronenzitadelle (HC T10 Set Token)",
                "Besessen":False
            },
            {
                "Item": "Peitschergewirkter Kopfschutz",
                "Quelle": "Händler (95 Emblem des Frosts)",
                "Besessen":False
            } 
        ]
item_liste["Dudu_Tank"]["Hals"]=[
            {
                "Item": "HC Galleverkrustetes Medaillon",
                "Quelle": "Eiskronenzitadelle 25(Modermiene)",
                "Besessen":False
            },
            {
                "Item": "Galleverkrustetes Medallion",
                "Quelle": "Eiskronenzitadelle 25(Modermiene)",
                "Besessen":False
            },
            {
                "Item": "Mark'gars Kratzender Halsreif",
                "Quelle": "Eiskronenzitadelle 10(Lord Mark'gar)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Tank"]["Schulter"]=[
            {
                "Item": "HC Geweihte peitschergewirkte Schulterpolster",
                "Quelle": "Eiskronenzitadelle (T-10 Set Token)",
                "Besessen":False
            },
            {
                "Item": "Peitschergewirkte Schulterpolster",
                "Quelle": "Händler (60 Embleme des Frosts)",
                "Besessen":False
            },
            {
                "Item": "Schulterstücke des Kommandanten der Knochenwache",
                "Quelle": "Eiskronenzitadelle (Luftschlacht)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Tank"]["Rücken"]=[
            {
                "Item": "Winterumhang der Schildwache",
                "Quelle":"Händler (50 Embleme des Frosts)",
                "Besessen":False
            },
            {
                "Item": "HC Königlicher Purpurumhang",
                "Quelle": "Eiskronenzitadelle 25(Rat der Blutprinzen)",
                "Besessen":False
            },
            {
                "Item": "HC Schlächterumhang des Schattengewölbes",
                "Quelle": "Eiskronenzitadelle 25(Luftschlacht)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Tank"]["Brust"]=[
            {
                "Item":"HC Ikfirus' Wundersack",
                "Quelle":"Eiskronenzitadelle 25(Luftschlacht)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Tank"]["Armschienen"]=[
            {
                "Item":"HC Schattenarmbänder",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
            {
                "Item":"HC Toskks maximierte Handgelenksschützer",
                "Quelle":"Eiskronenzitadelle 25(Todesbringer Saurfang)",
                "Besessen":False
            },
            {
                "Item":"Schattenarmbänder",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
            {
                "Item":"Toskks maximierte Handgelenksschützer",
                "Quelle":"Eiskronenzitadelle 25(Todesbringer Saurfang)",
                "Besessen":False
            },
            {
                "Item":"HC Unterarmschienen der Frostwyrmkönigin",
                "Quelle":"Eiskronenzitadelle 10(Sindragosa)",
                "Besessen":False
            },
            {
                "Item":"Unterarmschienen der Frostwyrmkönigin",
                "Quelle":"Eiskronenzitadelle 10(Sindragosa)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Tank"]["Handschuhe"]=[
                        {
                "Item":"HC Aldrianas Handschuhe der Geheimhaltung",
                "Quelle":"Eiskronenzitadelle 25(Modermiene)",
                "Besessen":False
            },
            {
                "Item":"HC Geheihte peitschergewirkter Handschutz",
                "Quelle":"Eiskronenzitadelle 25(HC T10 Set Token)",
                "Besessen":False
            },
            {
                "Item":"HC Geißelwürger",
                "Quelle":"Eiskronenzitadelle 25(Modermiene)",
                "Besessen":False
            },
            {
                "Item":"Peitschergewirkter Handschutz",
                "Quelle":"Händler(60 Embleme des Frosts)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Tank"]["Gürtel"]=[
                        {
                "Item":"HC Astrylians Vernähter Gurt",
                "Quelle":"Eiskronenzitadelle 25(Professor Seuchenmord)",
                "Besessen":False
            },
            {
                "Item":"Rachsüchtige Schlinge",
                "Quelle":"Händler(60 Embleme des Forsts)",
                "Besessen":False
            },
            {
                "Item":"HC Geflochtener Gürtel des Seelendiebs",
                "Quelle":"Eiskronenzitadelle 10(Lady Todeswisper)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Tank"]["Beine"]=[
                        {
                "Item":"HC Geweihte peitschergewirkte Beinschützer",
                "Quelle":"Eiskronenzitadelle 25(HC T10 Set Token)",
                "Besessen":False
            },
            {
                "Item":"HC Gangranöse Gamaschen",
                "Quelle":"Eiskronenzitadelle 25(Modermiene)",
                "Besessen":False
            },
             {
                "Item":"Peitschergewirkte Beinschützer",
                "Quelle":"Händler(95 Embleme des Frosts)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Tank"]["Füße"]=[
                        {
                "Item":"HC Gefrorene Pelzstiefel",
                "Quelle":"Eiskronenzitadelle 25(Lord Mark'gar)",
                "Besessen":False
            },
            {
                "Item":"Taldarams weiche Pantoffeln",
                "Quelle":"Eiskronenzitadelle 10(Rat der Blutprinzen)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Tank"]["Ringe"]=[
                        {
                "Item":"HC Deviums ewigkalter Ring",
                "Quelle":"Eiskronenzitadelle 25(Valithria Traumwandler)",
                "Besessen":False
            },
            {
                "Item":"HC Saphirring der Frostbrut",
                "Quelle":"Eiskronenzitadelle 25(Valithria Traumwandler)",
                "Besessen":False
            },
            {
                "Item":"HC Saurfangs kaltgeschmiedetes Band",
                "Quelle":"Eiskronenzitadelle 10(Todesbringer Saurfang)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Tank"]["Schmuck"]=[
                        {
                "Item":"HC Sindragosas makelloser Fangzahn",
                "Quelle":"Eiskronenzitadelle 25(Sindragosa)",
                "Besessen":False
            },
            {
                "Item":"HC Unidentifizierbares Organ",
                "Quelle":"Eiskronenzitadelle 10(Professor Seuchenmord)",
                "Besessen":False
            },
            {
                "Item":"Korridierter Skelettschlüssel",
                "Quelle":"Händler (60 Embleme des Frosts)",
                "Besessen":False
            },
            {
                "Item":"HC Versteinerte Zwielichtschuppe",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
            {
                "Item":"Versteinerte Zwielichtschuppe",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
        ]
item_liste["Dudu_Tank"]["Waffe"]=[
                        {
                "Item":"HC Schwurbinder, Kraft des Waldläufergenerals",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen":False
            },
            {
                "Item":"HC Blutfall",
                "Quelle":"Eiskronenzitadelle 25(Blutkönigin Lana'thel)",
                "Besessen":False
            }
        ]
item_liste["Dudu_Tank"]["Götze"]= [
                        {
                "Item":"Götze des weinenden Mondes",
                "Quelle":"Händler (30 Embleme des Frosts)",
                "Besessen":False
            }
        ]
item_liste["Hunter"]["Kopf"] = [
            {
                "Item":"HC Geweihtes Kopfstück des Blutjägers der Ahn'Kahar",
                "Quelle":"Eiskronenzitadelle (HC T10 Set Token)",
                "Besessen":False
            }
        ]
item_liste["Hunter"]["Hals"] = [
            {
                "Item":"HC Sindragosas grausame Klaue",
                "Quelle":"Eiskronenzitadelle 25(Sindragosa)",
                "Besessen":False
            }
        ]
item_liste["Hunter"]["Schulter"] = [
            {
                "Item":"HC Geweihte Schiftung des Blutjägers der Ahn'Kahar",
                "Quelle":"Eiskronenzitadelle (HC T10 Set Token)",
                "Besessen":False
            }
        ]
item_liste["Hunter"]["Rücken"] = [
            {
                "Item":"HC Schlächterumhang des Schattengewölbes",
                "Quelle":"Eiskronenzitadelle 25(Luftschlacht)",
                "Besessen":False
            }
        ]
item_liste["Hunter"]["Brust"] = [
            {
                "Item":"HC Geweihte Tunika des Blutjägers der Ahn'Kahar",
                "Quelle":"Eiskronenzitadelle (HC T10 Set Token)",
                "Besessen":False
            }
        ]
item_liste["Hunter"]["Armschienen"] = [
            {
                "Item":"HC Schattenarmbänder",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            }
        ]
item_liste["Hunter"]["Handschuhe"] = [
            {
                "Item":"HC Geweihte Handschützer des Blutjägers der Ahn'Kahar",
                "Quelle":"Eiskronenzitadelle (HC T10 Set Token)",
                "Besessen":False
            }
        ]
item_liste["Hunter"]["Beine"] = [
            {
                "Item":"HC Gamaschen des Nordlichts",
                "Quelle":"Eiskronenzitadelle 25(Lady Todeswisper)",
                "Besessen":False
            },
        ]
item_liste["Hunter"]["Füße"] = [
            {
                "Item":"HC Wiederkehrende Schritte",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
            {
                "Item":"HC Gefrorene Pelzstiefel",
                "Quelle":"Eiskronenzitadelle 25(Lord Mark'gar)",
                "Besessen":False
            }
        ]
item_liste["Hunter"]["Ringe"] = [
            {
                "Item":"HC Siegel des Zwielichts",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
            {
                "Item":"HC Saphirring der Frostbrut",
                "Quelle":"Eiskronenzitadelle 25(Valithria Traumwandler)",
                "Besessen":False
            }
        ]
item_liste["Hunter"]["Schmuck"] = [
            {
                "Item":"HC Geschärfte Zwielichtschuppe",
                "Quelle":"Das Rubinsanktum 25(Halion)",
                "Besessen":False
            },
            {
                "Item":"HC Wille des Todesbringers",
                "Quelle":"Eiskronenzitadelle 25(Todesbringer Saurfang)",
                "Besessen":False
            },
            {
                "Item":"Wille des Todesbringers",
                "Quelle":"Eiskronenzitadelle 25(Todesbringer Saurfang)",
                "Besessen":False
            },
            {
                "Item":"HC Flüsternder Gezahnter Schädel",
                "Quelle":"Eiskronenzitadelle 10(Lady Todeswisper)",
                "Besessen":False
            }
        ]
item_liste["Hunter"]["Waffe"] = [
            {
                "Item":"HC Schwurbinder, Kraft des Waldläufergenerals",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen":False
            },
            {
                "Item":"HC Besudelter Zweig von Nordrassil",
                "Quelle":"Eiskronenzitadelle 10(Der Lichkönig)",
                "Besessen":False
            },
            {
                "Item":"HC Hersirs Großspeer",
                "Quelle":"Eiskronenzitadelle 10(Rat der Blutprinzen)",
                "Besessen":False
            },
            {
                "Item":"Schwurbinder, Kraft des Waldläufergenerals",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen":False
            }
        ]
item_liste["Hunter"]["Fernkampf"] = [
            {
                "Item":"HC Fal'inrush, Verteidiger von Quel'thalas",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen":False
            },
            {
                "Item":"HC Zods Repetierlangbogen",
                "Quelle":"Eiskronenzitadelle 25(Lady Todeswisper)",
                "Besessen":False
            },
            {
                "Item":"HC Windläufers Herzsucher",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen":False
            },
            {
                "Item":"Schwurbinder, Kraft des Waldläufergenerals",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen":False
            },
            {
                "Item":"Fal'inrush, Verteidiger von Quel'thalas",
                "Quelle":"Eiskronenzitadelle 25(Der Lichkönig)",
                "Besessen":False
            },
            {
                "Item":"HC Knochenbogen der Njorndar",
                "Quelle":"Eiskronenzitadelle 10(Lady Todeswisper)",
                "Besessen":False
            }
        ]

with open("item_liste.json", "w", encoding="utf-8") as f:
    json.dump(item_liste, f, ensure_ascii=False, indent=4)
print("✅ item_liste.json wurde aktualisiert.")

with open("item_liste.json", "r", encoding="utf-8") as f:
    item_liste = json.load(f)

klassen_namen = list(item_liste.keys())

print("Verfügbare Klassen:")
for i, name in enumerate(klassen_namen, 1):
    print(f"{i}. {name}")

wahl = input("Wähle eine Klasse (Zahl): ").strip()

klasse_name = klassen_namen[int(wahl) - 1]
klasse = item_liste[klasse_name]

for slot, items in klasse.items():
    print(f"\n🧩 {slot.upper()}")
    for idx, item in enumerate(items, 1):
        symbol = "✅" if item.get("Besessen", False) else "⬜"
        print(f" {idx}. {symbol} {item['Item']} – {item['Quelle']}")

