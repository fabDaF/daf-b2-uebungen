NIVEAU = 'B2'
CODE = 'RW01V'
TITLE_TAB = 'Redewendungen 1 – Kopf, Augen, Nase (B2)'
H1 = 'Redewendungen 1: Kopf, Augen, Nase'
SUBTITLE = 'B2 – Redewendungen · Teil 1 von 9'
EMOJI = '🧠'
QUELLE = 'Auswahl der Redewendungen: „Die 100 wichtigsten Redewendungen“ (fabDaF), nach dem Phraseologischen Optimum (Hallsteinsdóttir/Šajánková/Quasthoff 2006) und Duden 11. Die Geschichte ist für diese Lektion geschrieben.'
BANNERS = [  # Vorentlastung, Lesetext, Genus, Lückentext, Verständnis, Satzbau, Wortschatz, Schreibwerkstatt
    ('b_entdecken', 'Leeres Notizbuch mit Stift'),
    ('b_lese', 'Café-Fenster mit zwei Kaffeebechern'),
    ('b_genus', 'Ein Auge in Nahaufnahme'),
    ('b_luecke', 'Zwei Freunde im Gespräch im Café'),
    ('b_verst', 'Lupe über einem Text'),
    ('b_satzbau', 'Bausteine mit Buchstaben'),
    ('b_wort', 'Karteikarten'),
    ('b_schreiben', 'Hand mit Füller über einem Notizbuch'),
]
LESE_TITLE = 'Maras Café'

LESETEXT_HTML = '''<p class="lead">In dieser Geschichte stecken 13 Redewendungen rund um Kopf, Augen, Nase, Haare und Hals. Sie sind farbig markiert. Tippen Sie darauf, dann sehen Sie, was sie bedeuten.</p>
      <h3>Ein Traum</h3>
      <p>Schon als Studentin hatte Mara {{59:es sich in den Kopf gesetzt}}, irgendwann ein eigenes Café zu eröffnen. Zwölf Jahre lang arbeitete sie trotzdem in einer Versicherung, saß jeden Tag vor Tabellen und wartete auf den richtigen Moment.</p>
      <p>Mit 35 {{16:hatte}} sie {{16:die Nase voll}}. Die langen Besprechungen, die immer gleichen E-Mails, der graue Flur – sie wollte nicht noch einmal zwölf Jahre so verbringen.</p>
      <p>Als ihre Bank ihr einen Kredit anbot, unterschrieb sie trotzdem nicht sofort. Sie {{3:ließ}} {{3:sich}} das Angebot eine ganze Woche lang {{3:durch den Kopf gehen}} und rechnete jeden Abend neu.</p>
      <p>Ihr Bruder Tim war skeptisch. Er selbst {{81:war}} vor drei Jahren mit einem Fahrradladen {{81:auf die Nase gefallen}} und hatte danach lange Schulden abbezahlt.</p>
      <h3>Die Suche</h3>
      <p>Die Suche nach einem Laden war schwierig. Der erste Vermieter versprach eine neue Küche, eine neue Heizung und neue Fenster – und {{91:führte}} sie zwei Monate lang {{91:an der Nase herum}}. Passiert ist nichts.</p>
      <p>Dann entdeckte sie in der Altstadt ein kleines Eckhaus. Das große, runde Fenster {{90:sprang}} ihr sofort {{90:ins Auge}}: Genau so hatte sie sich ihr Café immer vorgestellt.</p>
      <h3>Streit und Stress</h3>
      <p>Mit dem Architekten {{32:geriet}} sie {{32:sich}} schon in der ersten Woche {{32:in die Haare}}. Er wollte die Wände weiß streichen, sie wollte ein dunkles Grün.</p>
      <p>Irgendwann {{86:warf}} er ihr {{86:an den Kopf}}, sie habe von Gastronomie keine Ahnung.</p>
      <p>Mara antwortete scharf und sagte Dinge über seine Pläne, die ihn {{43:vor den Kopf stießen}}. Am nächsten Tag entschuldigten sich beide. Die Wände wurden grün.</p>
      <p>Viel mehr ärgerte sie die Baustelle vor der Tür. Seit Wochen wurde die Straße aufgerissen, und der Lärm {{40:war}} ihr {{40:ein Dorn im Auge}}.</p>
      <p>Auch das Geld machte ihr Sorgen. Jeden Abend saß sie am Küchentisch und {{1:behielt}} die Kosten genau {{1:im Auge}}.</p>
      <h3>Die Eröffnung</h3>
      <p>Am Tag der Eröffnung war das Café voll. Plötzlich stand Anna in der Tür – ihre beste Freundin aus der Schulzeit. Nach dem Abitur {{4:hatten}} sich die beiden {{4:aus den Augen verloren}}.</p>
      <p>Anna hatte die Eröffnung in der Zeitung gesehen. Mara {{55:fiel}} ihr {{55:um den Hals}}, und für einen Moment vergaß sie den Lärm, die Kosten und die grünen Wände.</p>'''

VORENTLASTUNG = [
    ('sich etw. in den Kopf setzen', 'etwas unbedingt wollen und nicht mehr davon abrücken'),
    ('sich etw. durch den Kopf gehen lassen', 'über etwas in Ruhe nachdenken, bevor man sich entscheidet'),
    ('jn. vor den Kopf stoßen', 'jemanden verletzen oder kränken, oft ohne es zu wollen'),
    ('jm. etw. an den Kopf werfen', 'jemandem etwas Unfreundliches direkt ins Gesicht sagen'),
    ('jn./etw. im Auge behalten', 'jemanden oder etwas weiter beobachten, nicht vergessen'),
    ('jn./etw. aus den Augen verlieren', 'keinen Kontakt mehr haben; etwas nicht mehr beachten'),
    ('jm. ein Dorn im Auge sein', 'jemanden sehr stören oder ärgern'),
    ('jm. ins Auge springen', 'sofort auffallen'),
    ('die Nase voll haben (von etw.)', 'von etwas genug haben, es nicht mehr ertragen'),
    ('auf die Nase fallen (mit etw.)', 'mit etwas keinen Erfolg haben, scheitern'),
    ('jn. an der Nase herumführen', 'jemanden täuschen, ihm etwas vormachen'),
    ('sich (mit jm.) in die Haare geraten', 'sich mit jemandem streiten'),
    ('jm. um den Hals fallen', 'jemanden vor Freude umarmen'),
]

GENUS = [
    ('🧠 Kopf', 'der'), ('👁️ Auge', 'das'), ('👃 Nase', 'die'), ('💇 Haar', 'das'),
    ('🧣 Hals', 'der'), ('🙂 Gesicht', 'das'), ('👄 Mund', 'der'), ('👂 Ohr', 'das'),
    ('👅 Zunge', 'die'), ('🦷 Zahn', 'der'), ('💋 Lippe', 'die'), ('😊 Wange', 'die'),
    ('🤔 Stirn', 'die'), ('🧔 Kinn', 'das'), ('💪 Schulter', 'die'), ('✋ Hand', 'die'),
    ('☝️ Finger', 'der'), ('🌹 Dorn', 'der'), ('❤️ Herz', 'das'), ('🔙 Rücken', 'der'),
    ('👀 Augen', 'pl'), ('💇 Haare', 'pl'),
]

LUECKEN = [
    'Jonas ruft seine Schwester an: „Ich habe die {{Nase}} voll. Mein Chef ändert jeden Tag die Pläne.“',
    '„Was willst du jetzt machen?“, fragt Lea. „Ich habe mir in den {{Kopf}} gesetzt, eine neue Stelle zu suchen.“',
    '„Eine Firma in Leipzig hat mir schon ein Angebot gemacht. Ich lasse es mir übers Wochenende durch den Kopf {{gehen}}.“',
    '„Pass auf, dass du nicht wieder auf die {{Nase}} fällst. Die letzte Stelle war auch ein Fehler.“',
    '„Damals hat mich der Personalchef an der Nase {{herumgeführt}}. Er hat mir ein höheres Gehalt versprochen.“',
    '„Und mit deinem Kollegen Felix? Ihr seid euch doch ständig in die {{Haare}} geraten.“',
    '„Ja, er hat mir einmal vor allen anderen an den Kopf {{geworfen}}, ich sei faul. Das vergesse ich nicht.“',
    '„Das neue Angebot ist mir sofort ins {{Auge}} gesprungen: mehr Urlaub und ein Team, das zusammenhält.“',
    '„Und die lange Fahrt nach Leipzig ist dir kein {{Dorn}} im Auge?“ – „Nein, im Zug kann ich lesen.“',
    '„Dann viel Glück! Und lass uns nicht wieder so lange aus den {{Augen}} verlieren.“',
]

MC = [
    ('Mara hatte es sich in den Kopf gesetzt, ein Café zu eröffnen. Das heißt:', ['Sie hatte Kopfschmerzen wegen des Cafés.', 'Sie wollte das Café unbedingt.', 'Sie hatte den Plan schon wieder vergessen.', 'Sie hat nur kurz an ein Café gedacht.'], 1),
    ('Mit 35 hatte Mara die Nase voll. Das heißt:', ['Sie war erkältet.', 'Sie hatte genug von ihrem alten Job.', 'Sie war sehr zufrieden.', 'Sie hatte viel Geld gespart.'], 1),
    ('Mara ließ sich das Angebot der Bank eine Woche lang durch den Kopf gehen. Das heißt:', ['Sie unterschrieb sofort.', 'Sie lehnte das Angebot ab.', 'Sie dachte in Ruhe darüber nach.', 'Sie vergaß das Angebot.'], 2),
    ('Tim war mit seinem Fahrradladen auf die Nase gefallen. Das heißt:', ['Er hatte einen Unfall mit dem Fahrrad.', 'Der Laden hatte großen Erfolg.', 'Der Laden war ein Misserfolg.', 'Er hat den Laden verschenkt.'], 2),
    ('Der erste Vermieter führte Mara an der Nase herum. Das heißt:', ['Er zeigte ihr die ganze Wohnung.', 'Er täuschte sie mit leeren Versprechen.', 'Er half ihr bei der Renovierung.', 'Er war sehr ehrlich zu ihr.'], 1),
    ('Das runde Fenster sprang Mara sofort ins Auge. Das heißt:', ['Es fiel ihr sofort auf.', 'Es war kaputt.', 'Sie hatte sich daran verletzt.', 'Es gefiel ihr gar nicht.'], 0),
    ('Mara geriet sich mit dem Architekten in die Haare. Das heißt:', ['Sie gingen zusammen zum Friseur.', 'Sie stritten sich.', 'Sie verstanden sich sofort.', 'Sie arbeiteten schweigend nebeneinander.'], 1),
    ('Der Lärm der Baustelle war Mara ein Dorn im Auge. Das heißt:', ['Er störte sie sehr.', 'Sie hörte ihn gar nicht.', 'Er machte ihr Spaß.', 'Er war gut für das Geschäft.'], 0),
    ('Mara und Anna hatten sich nach dem Abitur aus den Augen verloren. Das heißt:', ['Sie hatten sich gestritten.', 'Sie hatten keinen Kontakt mehr.', 'Sie wohnten zusammen.', 'Sie sahen sich jeden Tag.'], 1),
    ('Mara fiel Anna um den Hals. Das heißt:', ['Sie stolperte und fiel hin.', 'Sie umarmte Anna vor Freude.', 'Sie war wütend auf Anna.', 'Sie gab Anna einen Schal.'], 1),
]

SATZBAU = [
    'sie hat sich in den Kopf gesetzt, ein Café zu eröffnen.',
    'ich habe die Nase voll von den langen Besprechungen.',
    'lassen Sie sich das Angebot bis Montag durch den Kopf gehen.',
    'mit seinem ersten Laden ist er auf die Nase gefallen.',
    'der Vermieter hat uns monatelang an der Nase herumgeführt.',
    'das große Fenster ist mir sofort ins Auge gesprungen.',
    'die beiden geraten sich ständig in die Haare.',
    'wir behalten die Kosten genau im Auge.',
    'nach dem Abitur haben wir uns aus den Augen verloren.',
    'vor Freude ist sie ihrer Freundin um den Hals gefallen.',
]

WORTSCHATZ = [
    ('n', '🧠 head', 'der', 'Kopf', 'Köpfe'),
    ('n', '👁️ eye', 'das', 'Auge', 'Augen'),
    ('n', '👃 nose', 'die', 'Nase', 'Nasen'),
    ('n', '💇 hair', 'das', 'Haar', 'Haare'),
    ('n', '🧣 neck / throat', 'der', 'Hals', 'Hälse'),
    ('n', '🌹 thorn', 'der', 'Dorn', 'Dornen'),
    ('n', '🤔 forehead', 'die', 'Stirn', 'Stirnen'),
    ('n', '🙂 face', 'das', 'Gesicht', 'Gesichter'),
    ('n', '❌ failure', 'der', 'Misserfolg', 'Misserfolge'),
    ('n', '🤝 promise', 'das', 'Versprechen', 'Versprechen'),
    ('p', '🤗 to hug', 'umarmen'),
    ('p', '💔 to hurt sb.\'s feelings', 'kränken'),
    ('p', '🎭 to deceive', 'täuschen'),
    ('p', '🔭 to observe', 'beobachten'),
    ('p', '👀 to stand out, to be noticed', 'auffallen'),
    ('p', '📉 to fail', 'scheitern'),
]

AUFGABEN = [
    ('Ein großer Plan', 'Was haben Sie sich schon einmal in den Kopf gesetzt? Haben Sie es geschafft? Erzählen Sie in 50–70 Wörtern und verwenden Sie die Redewendung.'),
    ('Genug ist genug', 'Wovon haben Sie im Alltag oder im Beruf die Nase voll? Schreiben Sie 4–5 Sätze und begründen Sie Ihre Meinung.'),
    ('Aus den Augen verloren', 'Gibt es einen Menschen, den Sie aus den Augen verloren haben? Wie ist das passiert? (50–70 Wörter)'),
    ('Eine schwierige Entscheidung', 'Sie haben ein Jobangebot aus einer anderen Stadt bekommen. Schreiben Sie eine kurze Antwort-Mail: Sie bedanken sich und erklären, dass Sie sich das Angebot noch durch den Kopf gehen lassen möchten. (60–80 Wörter)'),
    ('Streit im Team', 'Zwei Kollegen geraten sich ständig in die Haare. Was raten Sie ihnen? Verwenden Sie mindestens zwei Redewendungen aus dieser Lektion. (60–80 Wörter)'),
]

GR_H2 = '🎯 Der feste Kern: Präposition und Kasus'
GR_REGEL_HTML = '''      <div class="gr-karte"><div class="gr-karte-kopf">Redewendungen sind fest</div><div class="gr-karte-bsp">Man darf die Wörter nicht austauschen: <b class="gr-verb">in den Kopf</b> setzen – nicht „in das Hirn“, nicht „im Kopf“. Präposition, Artikel und Kasus gehören zum festen Kern.</div></div>
      <div class="gr-karte"><div class="gr-karte-kopf">Richtung (wohin?) → Akkusativ</div><div class="gr-karte-bsp">sich etw. <b class="gr-verb">in den Kopf</b> setzen · jm. <b class="gr-verb">ins Auge</b> springen · <b class="gr-verb">auf die Nase</b> fallen · jm. <b class="gr-verb">um den Hals</b> fallen</div></div>
      <div class="gr-karte"><div class="gr-karte-kopf">Ort (wo?) → Dativ</div><div class="gr-karte-bsp">etw. <b class="gr-verb">im Auge</b> behalten · jm. ein Dorn <b class="gr-verb">im Auge</b> sein · jn. <b class="gr-verb">an der Nase</b> herumführen</div></div>
      <div class="gr-karte"><div class="gr-karte-kopf">Immer gleich: durch und um (Akk.), aus (Dativ)</div><div class="gr-karte-bsp">sich etw. <b class="gr-verb">durch den Kopf</b> gehen lassen · jn. <b class="gr-verb">aus den Augen</b> verlieren <i>(Plural: die Augen!)</i></div></div>'''
GR_ZONEN = ['Richtung: in / ins + Akk.', 'Richtung: an / auf / vor / um + Akk.', 'Ort: im / an der + Dativ', 'durch + Akk. / aus + Dativ / ohne Präp.']
GR_KASTEN = 'in den · ins · an den · vor den · auf die · um den · im · an der · durch den · aus den'
GR_CHIPS = [
    ('Sie hat sich in den Kopf gesetzt, ein Café zu eröffnen.', 'gz-a'),
    ('Das Fenster ist mir sofort ins Auge gesprungen.', 'gz-a'),
    ('Die beiden geraten sich oft in die Haare.', 'gz-a'),
    ('Er hat ihr an den Kopf geworfen, sie sei faul.', 'gz-b'),
    ('Seine Worte haben sie vor den Kopf gestoßen.', 'gz-b'),
    ('Mit dem Laden ist er auf die Nase gefallen.', 'gz-b'),
    ('Sie ist ihrer Freundin um den Hals gefallen.', 'gz-b'),
    ('Wir behalten die Kosten im Auge.', 'gz-c'),
    ('Der Lärm ist ihr ein Dorn im Auge.', 'gz-c'),
    ('Der Vermieter hat sie an der Nase herumgeführt.', 'gz-c'),
    ('Ich lasse mir das Angebot durch den Kopf gehen.', 'gz-d'),
    ('Wir haben uns aus den Augen verloren.', 'gz-d'),
    ('Ich habe die Nase voll.', 'gz-d'),
]
GR_HINTS = ['Präposition', 'Artikel']
GR_UMFORM = [
    ('Sie will unbedingt nach Japan ziehen.', 'Sie hat es sich', 'in', '', 'den', 'Kopf gesetzt, nach Japan zu ziehen.'),
    ('Wir beobachten die Preise weiter.', 'Wir', 'behalten', 'die Preise', 'im', 'Auge.', 'Verb', 'Präposition + Artikel'),
    ('Nach der Schule hatten wir keinen Kontakt mehr.', 'Nach der Schule haben wir uns', 'aus', '', 'den', 'Augen verloren.'),
    ('Der Fehler fällt sofort auf.', 'Der Fehler', 'springt', 'sofort', 'ins', 'Auge.', 'Verb', 'Präposition + Artikel'),
    ('Mit seiner Firma hatte er keinen Erfolg.', 'Mit seiner Firma ist er', 'auf', '', 'die', 'Nase gefallen.'),
    ('Seine Bemerkung hat sie gekränkt.', 'Seine Bemerkung hat sie', 'vor', '', 'den', 'Kopf gestoßen.'),
    ('Der Händler hat uns getäuscht.', 'Der Händler hat uns', 'an', '', 'der', 'Nase herumgeführt.'),
    ('Vor Freude umarmte sie ihren Bruder.', 'Vor Freude fiel sie ihrem Bruder', 'um', '', 'den', 'Hals.'),
]
