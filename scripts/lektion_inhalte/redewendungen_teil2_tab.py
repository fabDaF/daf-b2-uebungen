NRS = [39, 7, 65, 72, 58, 84, 36, 52, 10, 15, 21, 57, 37, 33]
STICKY_TITEL = 'Die 14 Redewendungen dieser Lektion'
STICKY = [
    '<p><b class="rw-hl">Hand:</b> alle Hände voll zu tun haben · jm. freie Hand lassen · js. rechte Hand sein · etw. in die Hand nehmen · auf der Hand liegen</p>',
    '<p><b class="rw-hl">Finger, Faust, Arm, Griff:</b> jm. auf die Finger schauen · etw. auf eigene Faust tun · jm. unter die Arme greifen · etw. in den Griff bekommen</p>',
    '<p><b class="rw-hl">Fuß und Bein:</b> in js. Fußstapfen treten · auf den Beinen sein · jm. etw. in die Schuhe schieben · jm. auf den Fersen sein · etw. auf die Beine stellen</p>',
]
MC_ANL = 'Wählen Sie die Bedeutung. Danach sehen Sie das Bild hinter der Redewendung.'
MC = [
    {'nr': 36, 'frage': 'Der Kollege hat mir seinen Fehler <b>in die Schuhe geschoben</b>. Das heißt:', 'opts': ['Er hat mir die Schuld gegeben.', 'Er hat mir neue Schuhe gekauft.', 'Er hat mir bei der Arbeit geholfen.'], 'ok': 0},
    {'nr': 37, 'frage': 'Nach dem Brand haben die Nachbarn der Familie <b>unter die Arme gegriffen</b>. Das heißt:', 'opts': ['Sie haben die Familie festgehalten.', 'Sie haben der Familie geholfen.', 'Sie haben die Familie kritisiert.'], 'ok': 1},
    {'nr': 15, 'frage': 'Die Lösung <b>liegt</b> doch <b>auf der Hand</b>! Das heißt:', 'opts': ['Die Lösung ist schwierig.', 'Die Lösung ist ganz offensichtlich.', 'Die Lösung ist noch geheim.'], 'ok': 1},
    {'nr': 72, 'frage': 'Die Chefin <b>lässt</b> dem Team bei der Planung <b>freie Hand</b>. Das heißt:', 'opts': ['Das Team darf selbst entscheiden.', 'Das Team bekommt frei.', 'Das Team muss alles allein bezahlen.'], 'ok': 0},
    {'nr': 57, 'frage': 'Die Polizei <b>ist</b> den Tätern dicht <b>auf den Fersen</b>. Das heißt:', 'opts': ['Die Polizei hat die Täter verloren.', 'Die Polizei folgt den Tätern ganz dicht.', 'Die Polizei hat die Täter schon gefasst.'], 'ok': 1},
]
WB = [
    {'s': 'Das Kind tritt im Schnee genau in die Fußstapfen seines Vaters.', 'ok': 'wörtlich', 'why': 'Es setzt die Füße wirklich in die Spuren im Schnee.'},
    {'s': 'Die Tochter ist Ärztin geworden und in die Fußstapfen ihrer Mutter getreten.', 'ok': 'bildlich', 'why': 'Sie hat denselben Beruf gewählt.'},
    {'s': 'Der Kellner hat beide Hände voll: drei Teller und zwei Gläser.', 'ok': 'wörtlich', 'why': 'Seine Hände tragen wirklich etwas.'},
    {'s': 'Vor Weihnachten haben wir im Laden alle Hände voll zu tun.', 'ok': 'bildlich', 'why': 'Es gibt sehr viel Arbeit.'},
    {'s': 'Seit fünf Uhr bin ich auf den Beinen und habe noch nichts gegessen.', 'ok': 'bildlich', 'why': 'Gemeint ist: aktiv und unterwegs, nicht im Bett.'},
    {'s': 'Die Lehrerin schaut dem Schüler beim Klavierspielen auf die Finger.', 'ok': 'wörtlich', 'why': 'Sie sieht wirklich auf seine Hände am Klavier.'},
    {'s': 'Das Finanzamt schaut der Firma genau auf die Finger.', 'ok': 'bildlich', 'why': 'Es kontrolliert die Firma genau.'},
    {'s': 'Der Trainer hält den Ball in der rechten Hand.', 'ok': 'wörtlich', 'why': 'Es geht um seine echte rechte Hand.'},
]
KERN = [
    {'a': 'Vor Ostern haben wir alle Hände voll zu ', 'l': 'tun', 'b': '.'},
    {'a': 'Die Chefin lässt uns freie ', 'l': 'Hand', 'b': '.'},
    {'a': 'Seit zehn Jahren ist sie seine rechte ', 'l': 'Hand', 'b': '.'},
    {'a': 'Du kannst mir das nicht in die ', 'l': 'Schuhe', 'b': ' schieben!'},
    {'a': 'Jetzt nehmen wir die Sache selbst in die ', 'l': 'Hand', 'b': '.'},
    {'a': 'Er ist auf eigene ', 'l': 'Faust', 'b': ' nach Island gereist.'},
    {'a': 'Die Antwort liegt doch auf der ', 'l': 'Hand', 'b': '.'},
    {'a': 'Wir haben das Problem endlich in den ', 'l': 'Griff', 'b': ' bekommen.'},
    {'a': 'Meine Eltern haben mir beim Studium unter die ', 'l': 'Arme', 'b': ' gegriffen.'},
    {'a': 'Die Schüler haben ein Theaterstück auf die ', 'l': 'Beine', 'b': ' gestellt.'},
]
SIT_REIHE = [7, 36, 15, 37]
SIT = [
    {'s': 'Im Dezember arbeite ich jeden Tag zwölf Stunden. Ich habe keine Minute frei.', 'ok': 7},
    {'s': 'Die Vase ist kaputt. Mein Bruder sagt, ich war es – aber das stimmt nicht.', 'ok': 36},
    {'s': 'Der Zug fährt nicht, die Straßen sind voller Schnee. Warum kommen alle zu spät? Das ist doch klar!', 'ok': 15},
    {'s': 'Meine Freundin hatte kein Geld für die Miete. Ich habe ihr 300 Euro geliehen.', 'ok': 37},
    {'s': 'Wir haben so viele Bestellungen, dass wir am Wochenende auch arbeiten müssen.', 'ok': 7},
    {'s': 'Beim Umzug haben mir vier Freunde geholfen, die Möbel zu tragen.', 'ok': 37},
]
JETZT = [
    'Wann <b>hatten</b> Sie zuletzt <b>alle Hände voll zu tun</b>?',
    'Wer ist im Moment Ihre <b>rechte Hand</b> – im Beruf oder zu Hause?',
    'Was haben Sie schon einmal <b>auf eigene Faust</b> gemacht?',
    'Wer hat Ihnen schon einmal <b>unter die Arme gegriffen</b>?',
]
