NRS = [59, 16, 3, 81, 91, 90, 32, 86, 43, 40, 1, 4, 55]
STICKY_TITEL = 'Die 13 Redewendungen dieser Lektion'
STICKY = [
    '<p><b class="rw-hl">Kopf:</b> sich etw. in den Kopf setzen · sich etw. durch den Kopf gehen lassen · jn. vor den Kopf stoßen · jm. etw. an den Kopf werfen</p>',
    '<p><b class="rw-hl">Auge:</b> etw. im Auge behalten · jn. aus den Augen verlieren · jm. ein Dorn im Auge sein · jm. ins Auge springen</p>',
    '<p><b class="rw-hl">Nase, Haare, Hals:</b> die Nase voll haben · auf die Nase fallen · jn. an der Nase herumführen · sich in die Haare geraten · jm. um den Hals fallen</p>',
]
MC_ANL = 'Wählen Sie die Bedeutung. Danach sehen Sie das Bild hinter der Redewendung.'
MC = [
    {'nr': 43, 'frage': 'Mit seiner Absage hat er die Kunden <b>vor den Kopf gestoßen</b>. Das heißt:', 'opts': ['Er hat die Kunden gekränkt.', 'Er hat die Kunden überzeugt.', 'Er hat die Kunden körperlich verletzt.'], 'ok': 0},
    {'nr': 86, 'frage': 'Im Streit hat sie ihm Dinge <b>an den Kopf geworfen</b>, die sie später bereut hat. Das heißt:', 'opts': ['Sie hat mit Gegenständen geworfen.', 'Sie hat ihm sehr unfreundliche Dinge gesagt.', 'Sie hat ihm Komplimente gemacht.'], 'ok': 1},
    {'nr': 1, 'frage': 'Wir <b>behalten</b> die Kosten in den nächsten Monaten genau <b>im Auge</b>. Das heißt:', 'opts': ['Wir vergessen die Kosten.', 'Wir beobachten die Kosten weiter.', 'Wir senken die Kosten sofort.'], 'ok': 1},
    {'nr': 40, 'frage': 'Die neue Regelung <b>ist</b> vielen Mitarbeitern <b>ein Dorn im Auge</b>. Das heißt:', 'opts': ['Sie gefällt allen.', 'Sie ist sehr neu.', 'Sie stört viele sehr.'], 'ok': 2},
    {'nr': 91, 'frage': 'Der Verkäufer hat uns monatelang <b>an der Nase herumgeführt</b>. Das heißt:', 'opts': ['Er hat uns getäuscht.', 'Er hat uns durch den Laden geführt.', 'Er hat uns gut beraten.'], 'ok': 0},
]
WB = [
    {'s': 'Beim Fußball ist er gestolpert und auf die Nase gefallen.', 'ok': 'wörtlich', 'why': 'Er ist wirklich hingefallen.'},
    {'s': 'Mit ihrer ersten Firma ist sie auf die Nase gefallen.', 'ok': 'bildlich', 'why': 'Die Firma hatte keinen Erfolg.'},
    {'s': 'Das Kind hat dem Hund einen Ball an den Kopf geworfen.', 'ok': 'wörtlich', 'why': 'Der Ball fliegt wirklich an den Kopf.'},
    {'s': 'Im Meeting hat der Chef ihr Vorwürfe an den Kopf geworfen.', 'ok': 'bildlich', 'why': 'Es fliegen nur Worte.'},
    {'s': 'Die Rose hat einen Dorn, pass auf deine Finger auf!', 'ok': 'wörtlich', 'why': 'Ein echter Dorn an der Pflanze.'},
    {'s': 'Das neue Parkhaus ist den Anwohnern ein Dorn im Auge.', 'ok': 'bildlich', 'why': 'Das Parkhaus stört die Anwohner.'},
    {'s': 'Die Kinder sind ihrer Oma am Bahnhof um den Hals gefallen.', 'ok': 'bildlich', 'why': 'Sie haben die Oma vor Freude umarmt – niemand ist gefallen.'},
    {'s': 'Der Bergsteiger behielt den Gipfel die ganze Zeit im Auge.', 'ok': 'wörtlich', 'why': 'Er schaut wirklich auf den Gipfel.'},
]
KERN = [
    {'a': 'Sie hat sich in den ', 'l': 'Kopf', 'b': ' gesetzt, Pilotin zu werden.'},
    {'a': 'Lass dir das Angebot in Ruhe durch den Kopf ', 'l': 'gehen', 'b': '.'},
    {'a': 'Ich habe die ', 'l': 'Nase', 'b': ' voll von diesem Lärm.'},
    {'a': 'Seit der Schulzeit haben wir uns aus den ', 'l': 'Augen', 'b': ' verloren.'},
    {'a': 'Der Fehler ist mir sofort ins ', 'l': 'Auge', 'b': ' gesprungen.'},
    {'a': 'Die Nachbarn geraten sich ständig in die ', 'l': 'Haare', 'b': '.'},
    {'a': 'Vor Freude ist sie ihm um den ', 'l': 'Hals', 'b': ' gefallen.'},
    {'a': 'Der Vermieter hat uns an der Nase ', 'l': 'herumgeführt', 'b': '.'},
    {'a': 'Die Baustelle ist mir ein ', 'l': 'Dorn', 'b': ' im Auge.'},
    {'a': 'Bitte behalten Sie die Termine ', 'l': 'im', 'b': ' Auge.'},
]
SIT_REIHE = [16, 59, 90, 4]
SIT = [
    {'s': 'Seit Monaten kommt der Bus zu spät. Ich kann das nicht mehr ertragen.', 'ok': 16},
    {'s': 'Meine Tochter will unbedingt Tierärztin werden. Nichts kann sie davon abbringen.', 'ok': 59},
    {'s': 'In der Präsentation war ein Tippfehler im Titel. Alle haben ihn sofort gesehen.', 'ok': 90},
    {'s': 'Früher war Tom mein bester Freund. Heute weiß ich nicht einmal, wo er wohnt.', 'ok': 4},
    {'s': 'Er hat seit Jahren denselben Plan: ein Haus am Meer. Er spart jeden Euro dafür.', 'ok': 59},
    {'s': 'Nach drei Wochen Regen und Kälte: Ich habe genug von dem Wetter!', 'ok': 16},
]
JETZT = [
    'Wovon haben Sie im Moment <b>die Nase voll</b>?',
    'Was haben Sie sich für dieses Jahr <b>in den Kopf gesetzt</b>?',
    'Wen haben Sie <b>aus den Augen verloren</b> – und würden Sie ihn gern wiederfinden?',
    'Was <b>ist</b> Ihnen in Ihrer Stadt <b>ein Dorn im Auge</b>?',
]
