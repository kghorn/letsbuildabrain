Title: Is There an LLM in the Brain? (Part 1)
Date: 2026-11-28
Tags: llm, ai, neuroscience
Summary: A first-pass at whether the brain uses LLMs
Version: v1.0.0
Scripts: d3

Large Language Models (LLMs) like ChatGPT have progressed at a phenomenal pace over the last few years, morphing from stilted chat-bots to effortlessly replicating human conversation. This begs an interesting question: Have AI researchers stumbled into how the *human* brain generates language? Or have we created a *new* way to produce language? Let's review the evidence for LLM-like behavior in the brain and, discuss the implications., and then return to how neural systems for language differ. 

## Language Models

First let’s explore the history of language models – we need to define what they are before we can determine if the brain has something similar. 

In 1948 a Bell Labs employee by the name of Claude Shannon published a watershed paper, “A Mathematical Theory of Communication” (Shannon 1948), which consequently established the field of Information Theory. Tucked away within the paper was a section entitled “The Series of Approximations to English”, which would become the great grandfather of all ML-based language models. In this section, Shannon showed the outputs of several simple statistical models of language, including one that generates sentences by selecting words probabilistically with the same frequencies observed in English. The results of this model produce "sentences" that are surprisingly language-like, even if they lack coherent semantic content:

*“THE HEAD AND IN FRONTAL ATTACK ON AN ENGLISH WRITER THAT THE CHARACTER OF THIS POINT IS THEREFORE ANOTHER METHOD FOR THE LETTERS THAT THE TIME OF WHO EVER TOLD THE PROBLEM FOR AN UNEXPECTED.”*

Specifically, this model selects words randomly conditioned on knowing the two previous words:  

$$P(word_t\ |\ word_{t-1} \cap word_{t-2})$$

In the above, the word “ATTACK” was selected based on randomly picking a word in English that follows “IN” and “FRONTAL”. Since “ATTACK” is more likely to follow “IN FRONTAL” than most other words, it has a higher chance of being selected, although other words could have been chosen.

The probabilities required to select each word can be created by digesting a massive English corpus to get the odds of any given word following a two-word pair. Of course, Shannon was operating in the 1940’s, so without the internet or a personal computer he instead did something clever: He turned a book to a random page and then read it until he encountered “IN FRONTAL”, and then took whatever word came next. In essence, he sampled English itself to get followup words, which takes the same assumptions as building out a massive table of probabilities.

Although Shannon’s model is interesting, it is not capable of coherent speech. It may surprise you, then, that ChatGPT and its cousins are part of the same family of models, called Language Models (LMs). LMs are probability models that assign a probability to any given English sentence, where valid sentences will have a non-zero probability. Let’s look at an example sentence: “THE FARMER PLANTED WHEAT”.

Using the definition of conditional probability:  

$$P(A|B) = \frac{P(A \cap B)}{P(B)}$$

We can rearrange the probability of a full sentence to the probability of the *next word* in a sentence:  

$$\small{P(word_4=\text{WHEAT}\ |\ \text{word}_1 = \text{THE} \cap \text{word}_2 = \text{FARMER} \cap \text{word}_3 = \text{PLANTED}) =}$$

$$\small{\frac
{P(word_1=\text{THE} \cap word_2=\text{FARMER} \cap word_3=\text{PLANTED} \cap word_4=\text{WHEAT})}
{P(word_1=\text{THE} \cap word_2=\text{FARMER} \cap word_3=\text{PLANTED})}}$$

Or, to put it less formally and more intuitively:  

$$P(next\ word =\text{WHEAT}) =
\frac
{P(\text{THE} \ \ \ \text{FARMER} \ \ \ \text{PLANTED} \ \ \ \text{WHEAT})}
{P(\text{THE} \ \ \ \text{FARMER} \ \ \ \text{PLANTED})}$$

To generate sentences using these probabilities, we take our current sentence and observe the probabilities for the next word:

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt1/word_probability.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

Because words that are more likely to appear as the next word in a sentence have a higher probability, the model steers us toward reasonable-looking sentences. This is essentially how ChatGPT works: continually estimating the most likely next word in a partially constructed sentence, until the sentence is complete. What’s truly phenomenal is that ChatGPT only adds two ingredients to the formula:

1. A deep neural network to output probabilities in lieu of an explicit table of word probabilities. This expands the model to billions of parameters, making it a *Large* Language Model.  
2. An “attention” mechanism that allows the meaning of the current word in a sentence to be defined in part by other words in the sentence. (Vaswani *et al.*, 2017).

Note that these Language Models, which focus on a statistical view of language, contrast to an explicit list of grammar rules you might find in a linguistics textbook. Traditional linguistics has very much been spearheaded by the famous linguist Noam Chomsky, who is also one of the most vocal supporters of *innate* grammatical rules, as opposed to language rules being *learned*. While Shannon himself had little interest in being a professional linguist, Language Models like his own, and its descendents like ChatGPT, support a purely learned language paradigm. Exactly where the brain falls along the *innate* vs *learned* grammatical rules spectrum is something we'll examine as we take a closer look at the brain's language centers.

## The Neuroanatomy of Language: Classical Model

So where might we find an LLM in the brain? The obvious candidates are the two classic brain regions implicated in language production and comprehension: Broca's area and Wernicke's area. In addition, I’ll include the Arcuate Fasciculus, which connects the two:  

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt1/classical_model.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

Let’s review the neuroanatomy: Broca’s area is in the left frontal lobe, and is generally recognized as responsible for language *production*. Damage to this region (often due to stroke) results in Broca’s Aphasia, a condition where individuals lose the ability to construct full sentences. People with this aphasia are only capable of short utterances or “bags of words” where grammar is completely absent. Consider one example given by the NIH (2017) – *“book book two table”* instead of the sentence *“There are two books on the table.”* Because damage to Broca’s region doesn’t impair comprehension, individuals with Broca’s Aphasia are often frustrated by their inability to produce fluid language, and realize their impairment.

Wernicke’s region is in the left temporal lobe adjacent to the primary auditory cortex (where sound inputs from the cochlea arrive in the cortex), and is generally recognized as responsible for language *comprehension*. It receives inputs directly from the auditory cortex for spoken words. Damage to this region (Wernicke’s Aphasia) produces streams of grammatically correct, yet nonsensical statements. An example given by the NIH (2017): 

*“You know that smoodle pinkered and that I want to get him round and take care of him like you want before."* 

If you've ever played with your phone's autocomplete by repeatedly tapping the next predicted word, then you may have noticed that the above output has a surprisingly similar cadence – no surprise then that autocomplete is powered by a language model. Unlike Broca’s Aphasia, Wernicke Aphasia comes with language comprehension impairment, and so the speaker of these nonsensical statements may not realize they’re generating sentences devoid of meaning.

Broca’s and Wernicke’s are connected by a tract of white-matter called the Arcuate Fasciculus. Since white-matter doesn’t contain neurons of its own (only axons), the actual neural bodies from the Arcuate Fasciculus reside in Wernicke’s. You can think of white-matter as the brain’s version of fiber-optic cables, sending information at high-speeds between distal regions of the brain.

When the connection between Broca’s and Wernicke’s is damaged (typically by stroke), Conduction Aphasia is often the result. Comprehension and language production are maintained, but words and sentences can become jumbled. Portions of words can be dropped (eg: “under blankets” can become “und blankets”), whole words can be swapped with near-homonyms (eg: “between cars” become “beneath cars”)(Caramazza *et al.*, 1981), and phonemes can be distorted (“goggles” can become “gubbles”)(Schuchard & Middleton, 2018).

## LLMs in the Brain

Let’s jump back to Language Models. As you may recall, during Wernicke’s Aphasia language production resembles the output of Shannon's simple language model: grammatically correct, but meandering and devoid of meaning:

* Wernicke’s Aphasia: *“…I want to get him round and take care of him like you want before…”*  
* Shannon’s LM: *“…The head and in frontal attack on an English writer…”*

During Wernicke’s Aphasia, Broca’s is disconnected from its main input (Wernicke’s Area) and is outputting language with no guidance from other parts of the brain. Ergo, this meandering speech likely reflects Broca’s contribution to language itself. Since it closely resembles Shannon’s simpler Language Model, we can hypothesize that Broca’s contribution to language is to serve as a Language Model. Or, as one medical team phrased it (Hopkins Medicine, 2015), Broca’s serves as the “scriptwriter” that takes semantic content from Wernicke’s and weaves the actual words together into fluid speech. 

Now that we’ve established the hypothesis that Broca’s might be a Language Model, let’s revisit the neuroanatomy to confirm no other part of the brain might be responsible for Language Model-like behavior. Namely, we’re looking for *“fluid speech”*, or speech that flows in a mostly syntactically correct fashion even if the meaning is all garbled.

We can use what we know so far about the brain’s language circuitry and how damage to that circuitry (aka aphasias) modifies our own language output to help support (or refute) the hypothesis that Broca’s may be an LLM by looking at when fluid speech breaks down (or is maintained), and also use this to rule out that other parts of the brain may be serving as an LLM instead. First let’s recap the general flow of information through the brain’s language circuitry from the previous section:

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt1/classic_brocas_wernickes.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

Now, let’s consider what happens when we break some of this circuitry. During Wernicke’s Aphasia, LLM-like behavior is *not lost* even though speech becomes nonsensical. The implication is that that LLM-like behavior could not have been produced at or upstream of Wernicke’s area, because LLM-like behavior persists in its absence:

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt1/classic_wernickes_aphasia.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

When Broca’s itself is damaged in Broca’s Aphasia, all fluid language vanishes (including LLM-like output) resulting in stilted one and two word statements. This would imply that LLM-like behavior could not be occurring downstream, and LLM-like output could be mediated by Broca’s or any other region upstream:

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt1/classic_brocas_aphasia.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

Damage to the Arcuate Fasciculus produces Conduction Aphasia, where phonemes and word choice get distorted, but fluid language remains, again implying that the Arcuate Fasciculus and everything upstream of that tract would not be involved in generating fluid speech:

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt1/classic_conduction_aphasia.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

Taken all together **Broca’s Area is the most likely candidate for housing an LLM**:

* Broca’s still produces LLM-like output even when fully severed from input (during Wernicke’s Aphasia).  
* When Broca’s is damaged all fluid language ceases, including LLM-like output (during Broca’s Aphasia). This is not true of separately damaging any neural machinery upstream of Broca’s.

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt1/classic_brocas_final.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

Broca’s also appears both necessary and sufficient for fluid language generation. Ergo, if Broca's contains an LLM then **an LLM may be a key component of fluid human speech**.

As one last aside, one might wonder if Broca’s houses a Language Model (like Shannon’s model) or a ***Large*** **Language Model** (like ChatGPT):

* In the two areas of the brain comprising Broca’s area (BA44 and BA45 in the left hemisphere), it has been estimated that there are roughly 100-200 million neurons (Uylings, 2006), where each biological neuron in the brain has 1,000 connections on average (TODO) making it equivalent to a 100-200 billion parameter model. GPT3, the predecessor to ChatGPT, had 175 billion parameters.

While biological neurons are significantly more complex than artificial neurons (the topic of a future blog post) we can take the number of neurons plus the number of synaptic connections as a conservative estimate of parameters, putting Broca's on par with GPT3, but it couldeasilybe equivalent to a model with an order of magnitudemore parameters. Given its scale, Broca’s is certainly capable of being a *Large* Language Model.

## Conclusions

To circle back to our original question: Have AI researchers stumbled into how the *human* brains generates language? Certainly Broca’s seems to be more like a Large Language Model than a bag of pre-defined linguistics rules, and so we have a good case for the *similarities* between Broca’s and ChatGPT. But, we’ve yet to dig deep enough to see the clear *differences*. In the next installment of this series we’ll returngo back to our neural model of language: and expand from the classical model of language in the brain to include advancements over the last ten years. Will our claim that Broca’s is likely an LLM hold up to the scrutiny of modern neurological research? Stay tuned\!

## Footnotes & Citations

Note that I also include a relevant text snippet from citations to make it easier to cross-check the validity of my citation choice. 

* Agostinelli, A., Denk, T.I., Borsos, Z., Engel, J., Verzetti, M., Caillon, A., Huang, Q., Jansen, A., Roberts, A., Tagliasacchi, M. and Sharifi, M., 2023\. Musiclm: Generating music from text. *arXiv preprint arXiv:2301.11325*.  
  * *“MusicLM casts the process of conditional music generation as a hierarchical sequence-to-sequence modeling task”*  
* Caramazza, A., Basili, A.G., Koller, J.J. and Berndt, R.S., 1981\. An investigation of repetition and language processing in a case of conduction aphasia. *Brain and language*, *14*(2), pp.235-271.  
  * Table 9 has several examples of word changes between a verbal prompt and the patient’s response. Here’s a small sample:  
    * *between cars \-\> beneath cars*  
    * *at home \-\> on home*  
    * *few people \-\> \-people*  
    * *under blankets \-\> “und” blankets*  
* Catani, M., Jones, D.K. and Ffytche, D.H., 2005\. Perisylvian language networks of the human brain. *Annals of Neurology: Official Journal of the American Neurological Association and the Child Neurology Society*, *57*(1), pp.8-16.  
  * “Beyond the classical arcuate pathway connecting Broca's and Wernicke's areas directly, we show a previously undescribed, indirect pathway passing through inferior parietal cortex.”  
  * “In summary, the combined evidence from patients with aphasic disconnection syndromes, and our interpretation of such evidence in light of the parallel pathway model, suggests the following functions for indirect and direct pathways: the indirect pathway appears to relate to semantically based language functions (such as auditory comprehension and vocalization of semantic content), whereas the direct pathway relates to phonologically based language functions (such as automatic repetition).”  
* Fadiga, L., Craighero, L. and D’Ausilio, A., 2009\. Broca's area in language, action, and music. *Annals of the New York academy of sciences*, *1169*(1), pp.448-458.  
  * *“Summing up, several EEG/MEG studies have found the emergence of an ERAN \[“early right anterior negativity”\] (around 200 ms) when subjects were presented with structurally irregular chords. More interestingly, the ERAN is very similar to another deviance-related negativity, such as the early left anterior negativity, which reflects the processing of syntactic structures in language. The generator of the ERAN was localized in BA44 \[which is within Broca’s\]”*  
* Fadiga, L., Craighero, L. and Roy, A., 2006\. Broca’s region: a speech area. *Broca’s region*, pp.137-152.  
  * *“The perceptual involvement of Broca’s area seems not restricted to speech perception. Since early ‘70s several groups have shown a strict correlation between frontal aphasia and impairment in gestures/pantomimes recognition”*  
* Flinker, A., Korzeniewska, A., Shestyuk, A.Y., Franaszczuk, P.J., Dronkers, N.F., Knight, R.T. and Crone, N.E., 2015\. Redefining the role of Broca’s area in speech. *Proceedings of the National Academy of Sciences*, *112*(9), pp.2871-2875.  
  * *“Broca’s area mediates a cascade of activation from sensory representations of words in temporal cortex to their corresponding articulatory gestures in motor cortex, but it is surprisingly quiescent during articulation.”*  
* Friederici, A.D., Rüschemeyer, S.A., Hahne, A. and Fiebach, C.J., 2003\. The role of left inferior frontal and superior temporal cortex in sentence comprehension: localizing syntactic and semantic processes. *Cerebral cortex*, *13*(2), pp.170-177.  
  * *“Processing of syntactic violations specifically involved the anterior portion of the left superior temporal gyrus, the left posterior frontal operculum adjacent to Broca’s area and the putamen in the left basal ganglia”*  
* Goldin-Meadow, S. and Mylander, C., 1998\. Spontaneous sign systems created by deaf children in two cultures. *Nature*, *391*(6664), pp.279-281.  
* Grodzinsky, Y. and Santi, A., 2008\. The battle for Broca’s region. *Trends in cognitive sciences*, *12*(12), pp.474-480.  
  * Table 1 lists four main positions (with citations) on the function of Broca’s region: Action perception, Working memory, Syntactic complexity and Syntactic movement.  
* Hickok, G. and Poeppel, D., 2004\. Dorsal and ventral streams: a framework for understanding aspects of the functional anatomy of language. *Cognition*, *92*(1-2), pp.67-99.  
  * *“This cortical processing system then diverges into two broad processing streams, a ventral stream, which is involved in mapping sound onto meaning, and a dorsal stream, which is involved in mapping sound onto articulatory-based representation”*  
  * As is visible in Table 1, “pholological” (aka syllable-based) regions are listed separately from “lexical” (aka word-based) regions.  
* Hickok, G. and Poeppel, D., 2007\. The cortical organization of speech processing. *Nature reviews neuroscience*, *8*(5), pp.393-402.  
  * *“Damage to posterior temporal lobe regions, particularly along the middle temporal gyrus, has long been associated with auditory comprehension deficits”*  
  * *“We suggested previously that posterior middle temporal regions supported lexical and semantic access in the form of a sound-to-meaning interface network”*  
* Hopkins Medicine (2015) *Broca’s Area Is the Brain’s Scriptwriter, Shaping Speech, Study Finds*. Available at: https\://www\.hopkinsmedicine.org/news/media/releases/brocas\_area\_is\_the\_brains\_scriptwriter\_shaping\_speech\_study\_finds (Accessed: 1 Jan 2024).  
* Jagaiah, T., Olinghouse, N.G. and Kearns, D.M., 2020\. Syntactic complexity measures: variation by genre, grade-level, students’ writing abilities, and writing quality. *Reading and Writing*, *33*, pp.2577-2638.  
* NIH (2017) *Aphasia*. Available at: https\://www\.nidcd.nih.gov/health/aphasia (Accessed: 28 Dec 2023).  
* OpenAI (2019) *Research: MuseNet*. Available at: https\://openai.com/research/musenet. (Accessed 24 Dec 2023).  
  * *“We’ve created MuseNet, a deep neural network that can generate 4-minute musical compositions with 10 different instruments, and can combine styles from country to Mozart to the Beatles. MuseNet was not explicitly programmed with our understanding of music, but instead discovered patterns of harmony, rhythm, and style by learning to predict the next token in hundreds of thousands of MIDI files.”*  
* Prado, J., 2018\. The relationship between deductive reasoning and the syntax of language in Broca’s area: A review of the neuroimaging literature. *L’année Psychologique*, *118*(3), pp.289-315.  
  * *“Studies have demonstrated enhanced activity in Broca’s area when syntactically complex sentences (e.g., The juice that the child spilled stained the rug) are compared to syntactically simple sentences (e.g., The child spilled the juice that stained the rug), or when syntactic violations are detected” (e.g., The shirt was on ironed vs. The shirt was ironed)”*  
  * *“Comparing deductive arguments (including categorical and propositional syllogisms) to a baseline condition in which participants had to determine how many of the sentences in an argument had people as subject, the authors did find enhanced activity in Broca’s area (BA 45).”*  
* Sarward, A. and Emmady, P.D., 2023\. *Spatial Neglect*. Available at: [https\://www\.ncbi.nlm.nih.gov/books/NBK562184/](https://www.ncbi.nlm.nih.gov/books/NBK562184/) (Accessed: 20 Dec 2023).  
  * *“On examination, the patient may exhibit any of these following signs:*  
1. *After the stroke, the bed-ridden patients look away from the right side. The patient in a wheelchair will have difficulty in navigating towards the left side.*  
2. *Allochiria: This is an illusory visual phenomenon in which patients with neglect will only respond to stimuli presented to the right side of their body as if it had been to the other side while neglecting the left sided-stimuli. When one approaches such patients from the left side, they respond looking at the right side; a phenomenon also labeled as allesthesia.*  
3. *Somatoparaphrenia: The patient develops a delusional belief that the neglected side of the body belongs to someone else.At times, it can cause grave consequences when such patients deny life-threatening conditions, e.g., left-sided chest pain due to myocardial infarction.*  
4. *The patient may have peripersonal or extrapersonal neglect, depending on the inability to reach out in the space within the reaching distance or outside that distance.”*  
* Shannon, C.E., 1948\. A mathematical theory of communication. *The Bell system technical journal*, *27*(3), pp.379-423.  
* Schuchard, J. and Middleton, E.L., 2018\. Word repetition and retrieval practice effects in aphasia: Evidence for use-dependent learning in lexical access. *Cognitive Neuropsychology*, *35*(5-6), pp.271-287.  
  * *“A ubiquitous problem for people with aphasia is difficulty retrieving words for oral production, including names for common objects, actions, and people (i.e., naming impairment). Naming impairment can manifest as different types of speech errors, including semantic errors (e.g., “piano” for “accordion”) and phonological errors (e.g., “gubbles” for “goggles”)”*  
* Shekari, E., Goudarzi, S., Shahriari, E. and Joghataei, M.T., 2021\. Extreme capsule is a bottleneck for ventral pathway. *IBRO Neuroscience Reports*, *10*, pp.42-50.  
* Uylings, H.B., Jacobsen, A.M., Zilles, K. and Amunts, K., 2006\. Left-right asymmetry in volume and number of neurons in adult Broca's area. *Cortex*, *42*(4), pp.652-658.  
* Vallar, G., 2007\. Spatial neglect, Balint-Homes' and Gerstmann's syndrome, and other spatial disorders. *Cns Spectrums*, *12*(7), pp.527-536.  
  * *“Finally, lesions of the posterior parietal lobule (angular gyrus) in the left hemisphere may bring about a tetrad of symptoms (left-right disorientation, acalculia, finger agnosia, and agraphia) termed Gerstmann's syndrome, that also exists in a developmental form.”*  
  * *“The deficit is more frequent and severe after damage to the right hemisphere, involving particularly the posterior-inferior parietal cortex at the temporo-parietal junction. Damage to these posterior parietal regions may also impair visuospatial short-term memory, which may be associated with and worsen spatial neglect.”*  
* Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A.N., Kaiser, Ł. and Polosukhin, I., 2017\. Attention is all you need. *Advances in neural information processing systems*, *30*.  
* Willems, R.M. and Hagoort, P., 2009\. Broca's region: battles are not won by ignoring half of the facts. *Trends in Cognitive Sciences*, *13*(3), p.101.  
  * *“Indefrey and colleagues have shown that Broca’s region has a role in syntactic encoding during language production, a result that could not be accounted for in terms of syntactic movement.”*


### _Media Citations_

* The brain image containing Broca’s & Wernicke’s was remixed from an image covered under the Creative Commons Attribution-Share Alike 2.1 Japan license.  
  * The original image can be found here: https\://commons.wikimedia.org/wiki/File:BA17,18,19\_-\_Visual\_cortex\_(V1,\_V2,\_V3)\_-\_lateral\_view.png  
  * The original license can be found here: https\://creativecommons.org/licenses/by-sa/2.1/jp/deed.en