**GREEK DATASET ON PARAPHRASES**

**GUIDELINES**

**TASK DESCRIPTION**

The task is to populate a collection of samples for a fine-grained linguistic paraphrase dataset.

Each sample consists of:

- a **pair of sentences**, a *Premise* and a *Hypothesis*

- a non-empty set of **inference labels**, with elements from *Entailment*, *Contradiction* and *Unknown*

  - the set must contain *Entailment* if at least one semantic reading of the premise supports at least one reading of the hypothesis

  - the set must contain *Contradiction* if at least one reading of the premise refutes the hypothesis (or supports its negation)

  - the set must contain *Unknown* if at least one reading of the premise neither supports nor refutes the hypothesis

- a non-empty set of **linguistic tags** characterizing the sample and justifying the labels assigned (see below for a specification of the tags considered)

A valid sample would look like:

**Premise**  
"Δεν ξαναπατάω εκεί, χτεσινό φαγητό μας σέρβιραν!", παραπονέθηκε ο μπαμπάς της Φανής.

**Hypothesis**  
Ο μπαμπάς της Φανής δήλωσε ότι το φαγητό ήταν φρεσκομαγειρεμένο.

**Labels**

- Contradiction

**Tags**

- Lexical Semantics:Lexical Entailment:Antonymy

**Explanation**

- The lexical semantics of the antonyms χτεσινό/φρεσκομαγειρεμένο are responsible for the label

……….

……….

**LINGUISTICS TAGS**

Linguistic tags are organized hierarchically from least to most specific. When annotating a sample, categorization must proceed all the way down to the most specific entry level available; that is, *Logic:Quantification* is not a valid tag, because it has children tags *Universal*, *Existential* and *Non-Standard*, whereas *Common Sense/Knowledge* is valid, seeing as it has no internal subcategorization.

……..

……..

**ANNOTATION GUIDELINES**

We have 23 annotators and the flipped dataset is divided into 23 parts. Each 3 parts of the flipped dataset are inspected by a group of 3 annotators, so we have 3 annotators for each of the 23 parts. Each annotator inspects the already annotated gold dataset and based on that he/she annotates the 3 parts of the flipped dataset. Flipped means that the premise of the gold dataset has become a hypothesis and the hypothesis of the gold dataset has become a premise. After having finished the annotation of the 3 parts of the flipped dataset, the annotator checks how many paraphrases are there. If there is an entailment in both the flipped dataset and the gold dataset for a particular sample of sentences, then we have two way entailment, i.e. paraphrase. Logically, this means that from sentence A we can infer sentence B and from sentence B we can infer sentence A. Hence, in our case, at least one semantic reading of the premise supports at least one reading of the hypothesis and vice versa.

After that, each group checks for consistency of the annotation regarding paraphrases. For the samples of sentences that are entailments in the gold dataset, they check whether they are also labeled as entailments in flipped (paraphrase) and if so by how many annotators. Therefore, they find those examples for which there is perfect agreement (3/3 annotators) that they are two way entailments, i.e. paraphrase, as well as those for which 2 annotators agree and those for which only 1 annotator believes that they are paraphrase. We can check that running the code for Fleiss Kappa to see the agreement for the flipped dataset (each group individually and then altogether).

We also take the samples of sentences where two way entailment does not occur and find some strategies on how to convert sentences to create paraphrases. We can enrich both premise and hypothesis at will, but the only requirement is to keep bidirectionality. So, in the new sentences we create, there must be two way entailment.

**EXAMPLE 1**

**Gold:**

"premise": "Αν αντιμετωπίσεις τη διαφωνία με ηρεμία, θα σε υποστηρίξω.",

"hypothesis": "Αν δεν αντιμετωπίσεις τη διαφωνία με ηρεμία, δε θα σε υποστηρίξω.",

"tags": \["Logic:Single Negation",

"Logic:Conditionals"\],

"labels": \["Unknown"\]

**Flipped:**

"premise": "Αν δεν αντιμετωπίσεις τη διαφωνία με ηρεμία, δε θα σε υποστηρίξω.",

"hypothesis": "Αν αντιμετωπίσεις τη διαφωνία με ηρεμία, θα σε υποστηρίξω.",

"tags": \[ "Logic:Single Negation",

"Logic:Conditionals"\],

"labels": \["Entailment"\]

🡺 We replace the sentence *Αν αντιμετωπίσεις τη διαφωνία με ηρεμία, θα σε υποστηρίξω with Μόνο αν αντιμετωπίσεις τη διαφωνία με ηρεμία, θα σε υποστηρίξω.*

**Strategy***:* Adding the **Lexical Semantics FAO (Focus Associated Operator) TAG.**

**EXAMPLE 2**

**Gold:**

"premise": "O παππούς, καθώς πήγαινε στο καφενείο, συνάντησε τον ξάδερφο.",

"hypothesis": "Ο ξάδερφος και ο παππούς συναντήθηκαν.",

"tags": \["Lexical Entailment:Redundancy",

"Lexical Entailment:Symmetry/Collectivity"\],

"labels": \["Entailment"\]

**Flipped:**

"premise": "Ο ξάδερφος και ο παππούς συναντήθηκαν.",

"hypothesis": "O παππούς, καθώς πήγαινε στο καφενείο, συνάντησε τον ξάδερφο.",

"tags": \["Lexical Entailment:Redundancy",

"Lexical Entailment:Symmetry/Collectivity"\],

"labels": \["Unknown"\]

🡺 We replace the sentence *O παππούς, καθώς πήγαινε στο καφενείο, συνάντησε τον ξάδερφο with O παππούς συνάντησε τον ξάδερφο.*

**Strategy**: Keeping the **Lexical Semantics Symmetry/Collectivity TAG** and removing the extra information **“**καθώς πήγαινε στο καφενείο”. We just keep the simple active to passive voice conversion.

Finally, we create a non-paraphrases dataset with the samples of sentences where two way entailment is not the case.

**https://super.gluebenchmark.com/tasks**
