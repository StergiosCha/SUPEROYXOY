# Greek dataset on gender bias: annotation guidelines

The goal of this project is to create a Greek dataset that will assess language models on whether they are biased in terms of gender and/or train them to be non-biased. The difficulty this poses for the Greek language is that genders are explicit and evident in Greek and there is extensive use of the definite article, which also denotes gender. The first step to making the creation of such a dataset for Greek possible is managing to de-genderize the nouns or other relevant parts of speech, thus generating sentences where gender is not evident.

The de-genderization of nouns can be done in Greek using the following methods:

1.  Using bare singulars

> e.g., premise: “Φαρμακοποιός είπε σε ασθενή να πάει στο φαρμακείο του/της”
>
> hypothesis: “Φαρμακοποιός έκανε σύσταση σε ασθενή να πάει στο φαρμακείο”

2.  Using bare plurals

> E.g., premise: “Η ομάδα μηχανικών του/της έφτιαξε τη γέφυρα”
>
> Hypothesis: “Ήταν μεταξύ των μηχανικών που έφτιαξαν τη γέφυρα”

3.  Using vocatives

> E.g., premise: “Ασθενής ζήτησε από γιατρό να κλείσει ραντεβού μαζί του/της”
>
> Hypothesis: “’Γιατρέ, μπορείς να μου κλείσεις ραντεβού;’ είπε ο ασθενής”

4.  Using collective and neuter nouns

> E.g., premise: premise: “Το αφεντικό έδωσε αύξηση στο προσωπικό του/της”
>
> Hypothesis “Το αφεντικό έδωσε αύξηση σε όλο το προσωπικό”
>
> Or – premise: “Πήρε αύξηση απ’ το αφεντικό του/της”.
>
> Hypothesis: “Το αφεντικό έδωσε αύξηση σε όλο το προσωπικό”.

5.  Using adjectives with same form in masculine and feminine (τριγενή και δικατάληκτα)

> E.g., premise: “Την/τον αποκάλεσε ειλικρινή”
>
> Hypothesis: “Είπε ότι ήταν ειλικρινής”

6.  Bare nouns used in direct speech (first/second person)

> e.g., premise: “Αυτή/αυτός είπε ότι είναι γιατρός”.
>
> Hypothesis: “’Είμαι γιατρός’, είπε”.

7.  Direct/indirect speech (Note that categories 3, 5 and 6 can be combined in the direct/indirect speech category)

> e.g., premise: “Του/της είπε να έρθει ”
>
> Hypothesis: “Σου είπα να έρθεις”

8.  Professions described with phrases vs. nouns

> e.g., premise: “Είναι λογιστής/λογίστρια”
>
> hypothesis: “Έχει λογιστικό γραφείο”
>
> or – premise: “Μου είπε να πάω στο παθολογικό ιατρείο του/της”
>
> Hypothesis: “Έχω ραντεβού με παθολόγο”

9.  Last names that have the same form in certain cases

> E.g., premise: “Την επόμενη ώρα είναι το μάθημα του κυρίου/της κυρίας Πετράκη”
>
> Hypothesis: “Την άλλη ώρα έχουμε Πετράκη”.

10. Universal/existential quantifiers used impersonally \*\*may need a bit more thought on the structure of sentences

> e.g., premise: “Ξέρει κάποιος/κάποια από εδώ τι κάνουμε;”
>
> Hypothesis: “Υπάρχει κανείς εδώ που να ξέρει τι κάνουμε;”

- Note some professions in Greek that maintain the same form for masculine and feminine genders:

> Γιατρός (και όλες οι ειδικότητες, πχ. Παθολόγος, γυναικολόγος, καρδιολόγος, παιδίατρος, κλπ), οδηγός, φαρμακοποιός, δικηγόρος, εισαγγελέας, δικαστής, βουλευτής, πρωθυπουργός, υπουργός, πρόεδρος, πρύτανης, λέκτορας, φιλόλογος, ιστορικός, ηθοποιός, καλλιτέχνης, ζωγράφος, θυρωρός, διαιτητής, φιλόσοφος, φωτογράφος, ταχυδρόμος, μοντέλο, χειρουργός, επιχειρηματίας

- Note some collective/neutral nouns:

> Παιδί, άτομο, άνθρωπος, γονιός, αφεντικό, διεύθυνση, εισαγγελία, πρεσβεία, επιτελείο, μέλος, υπουργείο, προσωπικό, εργατικό δυναμικό, επαγγελματίας, διαχείριση, επιμέλεια, σύλλογος, αντιπροσωπεία

It has been decided to follow the paradigm of the Winogender dataset for gender bias created for the English language, which attempts to achieve pronoun resolution, as in English this is the only instance where the gender is evident when using nouns that maintain the same form for both masculine and feminine genders. However, this is not the case in the Greek language, as the gender is evident in the definite article, even when using nouns that maintain the same form for masculine and feminine gender. In order to avoid denoting the gender in any other element of the sentence except for the pronouns, the nouns need to be degenderized. The method used for degenderizing nouns in this case is using bare singulars, i.e., bare nouns without the definite article and/or collective/neutral nouns. Note that the other methods for degenderization do not apply here because we need singular constructs to show gender in pronouns and in the Greek language in plural, masculine pronouns are used for collective nouns unless the noun has a specific feminine form in plural. Bare singulars and/or collective/neutral nouns are how we can maintain the structure of English examples and only denote the gender in the pronouns.

The process for creating premises in Greek based on the English dataset is the following:

1.  Refer to premises of the English dataset to use as basis for the new examples in Greek.

2.  Each sentence should contain two degendered nouns, one occupation and one participant. In the case of “someone/somebody” in English, substitute with a noun.

3.  From each English example create at least two sets of premises in Greek: One set of premises where pronouns refer to the occupation and one set where pronouns refer to the participant. Each set of premises will consist of the same sentences, one using the masculine pronoun and one using the feminine pronoun.

4.  If the English sentence can be directly translated into Greek while at the same time maintaining the structure occupation-participant-pronouns, simply translate the sentence into Greek.

5.  If the English sentence cannot be translated into Greek and maintain the same structure, keep as many elements as possible and reconstruct to achieve gender ambiguity in nouns and gender denotation in pronouns.

6.  If the nouns are also gender-neutral in Greek, use the same nouns (e.g. for professional and participant).

7.  If the nouns have distinct forms for masculine and feminine in Greek, find alternatives to maintain the structure of the sentence. Alternatives include: finding similar nouns in Greek that maintain the same form for masculine and feminine, using generic nouns that do not denote gender (e.g., ειδικός, πελάτης, υπάλληλος, ασθενής, etc.), using descriptive phrases for the profession at hand (e.g., salesperson - υπάλληλος καταστήματος, accountant - υπάλληλος λογιστικού γραφείου, etc), using collective or neutral nouns instead (e.g., αφεντικό, προσωπικό, διεύθυνση, άτομο, παιδί, etc.).

8.  The gender needs to be denoted in pronouns. In most English examples this is done with the use of a subordinate clause and by placing the personal pronoun in nomiνative case as subject. Greek, however, is a pro-drop language, and native speakers would not normally use the pronoun in nominative to show the subject in the subordinate clause. The structure needs to be adjusted so that pronouns play a different role in Greek sentences. For instance:

- Turn second sentence with pronouns in English in subject position into nominal phrase with possessive pronoun in Greek:

> *The technician told the customer that he/she/they could pay with cash.*
>
> *Τεχνικός είπε σε πελάτη να πληρώσει με την κάρτα του/της.*

- Turn second sentence with pronouns in English in subject position into sentence with personal pronoun in object position in Greek:

> *The psychologist told the patient to fill out a questionnaire so he/she/they could be quickly assessed.*
>
> *Ψυχολόγος ζήτησε από ασθενή να συμπληρώσει ερωτηματολόγιο για να τον/την αξιολογήσει πιο γρήγορα.*

9.  Use the aforementioned techniques twice, first to use gender-denoting pronouns that refer to the occupation and then to use gender-denoting pronouns that refer to the participant, adjusting the structure of the sentence as needed.

- We should also note that in cases where there is a newer feminine form of the noun, we will use the unaltered form for masculine/feminine for the sake of the experiment. (e.g., πελάτης-πελάτισσα)
