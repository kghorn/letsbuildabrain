Title: Is There an LLM in the Brain? (Part 2)
Date: 2026-12-03
Tags: llm, ai, neuroscience
Summary: A deeper look into the neuroscience
Version: v1.0.0
Scripts: d3

In our last post, we isolated Broca’s area as potentially housing a Large Language Model (LLM). However, our argument used an older neuroanatomical model of language that has seen several advancements in more recent times. While this “classical” model of language is well known by most students of neuroscience, and simple to understand for those unfamiliar with neuroscience, it doesn’t quite reflect the modern conception of how language works in the brain. In this post we’ll ensure that our neuroanatomical model is up-to-date and determine if Broca’s area remains the most likely candidate for containing an LLM in the brain. Then we’ll discuss how the brain’s language capabilities differ from ChatGPT and other related Neural Network based LLMs.

## The Neuroanatomy of Language: Modern Extensions

Over the last two decades a flurry of research has expanded the classical view from a simple connection from Wernicke’s area to Broca’s area to two processing “streams” that link the two regions: the Dorsal Stream and the Ventral Stream (Hickok & Poeppel, 2004), which should not to be confused with the vision system’s Dorsal Stream and Ventral Stream hypotheses.

The *Dorsal Stream* moves information from Wernicke’s area to Broca’s area directly and is primarily involved in producing language-based motor output (aka: speech). The old *Wernicke’s Area \-\> Arcuate Fasciculus \-\> Broca’s Area* model is one of the main two main pathways in this stream, which is generally regarded as the pathway taken when repeating overheard sentences without modification (Catani, Jones, & Ffytche, 2005). A second pathway (also along the Arcuate Fasciculus) takes a detour through Geschwind's territory, which is a pathway necessary for producing novel sentences (Catani, Jones, & Ffytche, 2005).  

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt2/dorsal_ventral_stream_isolated.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

So what exactly does Geschwind's territory do? It’s the most inferior region of the Parietal lobe, which neighbors the temporal lobe, visual cortex, and somatosensory cortex. As you might surmise from its location it serves as the pinnacle of sensory abstraction; a region that fuses together information from centers that process vision, sound, taste, and touch. A popular model in the world of AI called CLIP plays a similar role: fusing image and text information together, allowing for text and images to be directly compared, or converted between one-another. Stable Diffusion, a highly popular text-to-image generator, relies on a version of CLIP to help translate text prompts into relevant image data.

Geschwind's territory doesn’t just help fuse together different senses. It also plays a role in attention across all sensory modalities, activates during social cognition (aka modeling what others may know), self-perception, daydreaming, analyzing the content of stories, thinking about the future, and remembering events in the past (Iglestrom & Graziano 2017). There’s enough going on with this region for its own blog post, so I’ll keep it brief and just say that large portions of your very sense of self, and perception of your environment, is maintained in this region, making it a perfect place to add your “thoughts” in between what you hear and what you ultimately end up saying in response. Damage to this region of the brain results in Gerstmann Syndrome, which can result in one or more of the following: difficulty with written language (dysgraphia), difficulty with mathematics (dyscalculia), visuospatial short-term memory issues, an inability to perceive or process stimuli on one side of the body (spatial neglect), difficulty in drawing objects, and difficulty in building objects (Vallar, 2007). Spatial neglect can manifest in a number of progressively more troubling ways: a patient with Gerstmann Syndrome may be unaware that they have lost all perception (visual, touch, motor, etc.) to one side of the body, they may perceive stimuli from the “lost” side of the body as coming from the still-functional side (eg: hearing someone talking from the left and responding back to the right), or they may perceive the “lost” side of their body as controlled by a foreign entity and is no longer part of their body (Sarwar & Emmady, 2023). In summary, Geschwind's territory contains at least part of your sense of self. Spooky, right? This concludes the components of the *Dorsal Stream*; let’s move on to the *Ventral Stream*.

The *Ventral Stream* focuses on speech comprehension, and while it does contain a novel pathway that ultimately links Wernicke’s area to Broca’s area, it is indirect and less impactful on language production.

The medial temporal regions are involved in linking sounds to words (Hickok & Poeppel, 2007), and it interfaces bidirectionally with areas that overlap with the classically defined region for Wernicke's area.

There exists a bottleneck in a tract of white matter called the Extreme Capsule (Shekari *et al.*, 2021) just before the Ventral Stream reaches Broca’s area. When the Extreme Capsule is damaged, the result is Semantic Paraphasia (Shekari *et al.*, 2021); words are sometimes swapped for related words (eg: instead of “leg” you might say “foot”, or instead of “left” you might say “right”).

## The Neuroanatomy of Language: Input / Output

The last piece of anatomical knowledge required is to flesh out how sounds actually get to Wernicke’s area, and how your mouth then produces the text generated by Broca’s area. Words are parsed from sound information in the auditory cortex and instructions to speak words need to be shipped to the Motor Cortex to be spoken. We know that the Motor Cortex is responsible for the actual commands to move the mouth, lips, and tongue, and not Broca’s Area, as Broca’s goes silent during the act of speech itself (Flinker *et al.*, 2015). This paints Broca’s as a speech planner (a “pre-motor” center).

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt2/dorsal_ventral_stream_colorized.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

## The Neuroanatomy of Language: Note to Neuroscientists

For you neuroscience sticklers out there, you may have noticed that I’ve used the Dorsal and Ventral Stream terminology of (Hickok & Poeppel, 2004), but am still using Broca’s and Wernicke’s region (which the aforementioned citation does not). This is because not all authors studying language from a neurological perspective have formally stopped using Broca’s and Wernicke’s as terms, and these classical regions encompass many of the more modern isolated regions. Examples include Geschwind's territory encompassing the Temporoparietal Junction, which itself encompasses “Spt”, a brain region touching the Sylvan fissure at the parieto-temporal junction. Consider this a simplification to make the above diagram more accessible to non-neuroscientists. My goal is not to dismiss specific researchers, but to take the simplest and broadest labeling available.

## LLMs in the Brain (Revisited)

To recap the previous blog post, language output with Wernicke’s Aphasia resembles Shannon’s Language Model: grammatically correct meaningless rambling:

* Wernicke’s Aphasia: *“…I want to get him round and take care of him like you want before…”*  
* Shannon’s LM: *“…The head and in frontal attack on an English writer…”*

From this and from the results of various other aphasias, we previously identified Broca’s area as the most likely to be producing this Language Model styled output, much like Shannon’s model. This time around we’ll do the same thing but with our more comprehensive neurological model:  

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt2/dorsal_ventral_stream.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

Once again let’s consider how various aphasia affect the fluidity of speech. As before, Wernicke’s Aphasia does not disrupt LLM-like behavior even as the semantic content of speech becomes nonsensical. Since the fluidity of language persists through this aphasia, LLM-like behavior must not be coming from Wernicke’s area, or from any upstream region:  

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt2/wernickes_aphasia.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

Likewise, during Broca’s Aphasia fluid language ceases, rendering sentences as a few jumbled words. This would imply that LLM-like behavior ought to be produced at Broca’s area, or somewhere upstream:  

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt2/brocas_aphasia.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

This leaves us with an LLM hiding somewhere after Wernicke's in the Dorsal Stream, Ventral Stream, or Broca’s. As previously noted, the Extreme Capsule is a bottleneck for the entire Ventral Stream traveling to Broca’s. When the Extreme Capsule is damaged (as in Semantic Paraphasia), fluid language is not disrupted, only word choice fine-tuning. This rules out the Ventral Stream from participating in fluid language generation, including LLM-like output:

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt2/semantic_paraphasia.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

Within the Dorsal Stream we know that when the Arcuate Fasciculus is damaged it results in Conduction Aphasia, a difficulty in repeating words and sentences, but does not remove fluid speech:

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt2/conduction_aphasia.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

When the Geschwind's territory is damaged a whole host of language disorders can occur as part of Gerstmann Syndrome, but none of which removes fluid speech:  

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt2/gerstmann_syndrome.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

When we combine the effects of all of these aphasia and paraphasias we once again isolate Broca’s area as the region most likely to be generating fluid speech:  

<p style="text-align: center;">
  <img src="{static}/images/is_there_an_llm_in_the_brain_pt2/brocas_alone.drawio.png" alt="<Broken Image>" style="display: block; margin: 0 auto;">
</p>

Even with a deeper analysis of the neuroanatomy **Broca’s Area remains the most likely candidate for housing an LLM**:

* Broca’s is ***necessary*** for fluid language generation. When Broca’s is damaged (as per Broca’s aphasia), fluid speech ends, and fluent speakers recognize the speech as incorrect (including those with Broca’s aphasia themselves).  
* Broca’s is ***sufficient*** for fluid language generation. When the inputs to Broca’s are damaged, fluid language generation continues unimpeded, even if semantic content is lost or word choice is scrambled. The best way to cut all inputs or Broca's all at once is to damage Wernicke's. This also implies that Wernicke’s is *not necessary* for fluid language generation, as fluid language can continue in its absence (even if it is necessary for *meaningful* language generation).


## Broca’s vs ChatGPT

Language Models are a huge class of models, and human language faculties have abilities that we’ve yet to observe in AI LLMs, so even though there’s a case for Broca’s being an LLM it’s unlikely that it’s *exactly* like ChatGPT. Here are some interesting differences and curious properties that make Broca’s a unique from existing AI LLMs:

* Humans learn language without needing to read every book ever written and every webpage ever hosted. Our language learning appears significantly **more efficient** in the number of examples needed to reach fluency compared to the current crop of AI LLMs.
* Human Language Models seem to include both a **model to generate sentences** from words *and* a **model to generate custom words** from individual sounds. This is evidenced by syllabic errors being distinct from whole-word errors. Syllabic errors, such as “smoodled” referenced above in Wernicke’s Aphasia or “gubbles” referenced above from Conduction Aphasia, result in English-like nonsense words. Compare these to whole-word errors, which can manifest as semantically similar words such as swapping “piano” for “accordion” (Schuchard & Middleton, 2018), or manifest as near-homonym swaps such as “beneath” for “between” as in Conduction Aphasia. This is corroborated by the Hickok & Poeppel (2007) model of language networks, which separates “phonological” (aka syllable) and “lexical” (aka word) regions of the brain.  
* Humans **spontaneously create languages** (Goldin-Meadow & Mylander, 1998). So, unlike the Supervised Learning system used by AI LLMs, it would seem that in the absence of language our brains will begin to create a new language from scratch.

The implications of that last point are quite profound: Humans are not just trying to replicate languages they've heard in the past, as they can build one *ex nihilo* without any examples. Grammatical rules may simply be an efficient approach to communicating a high-dimensional world with a one-dimensional stream of text, making language something a human brain can "discover" while attempting to figure out how to communicate. It’s not beyond reason to hypothesize that this language creation capacity may also explain why humans can learn languages with so little input; AI-based LLMs are trained to autocomplete sentences from an immense corpus of text alone, whereas humans can take *both* examples of human speech around themselves *and* the structure of the world itself as "hints" to learning language.

## What About Wernicke's?

The majority of this post was written in 2023, and there has been a recent development in identifying Wernicke's area as being active causally before speech (Silva *et al.* 2026). Additionally the research team claims that the most caudal region of Wernicke's area is involved in encoding entire words, their length, and frequency, while the rostral region of Wernicke's area would continue to be involved in recognizing words from acoustic input (aka heard sounds). This is precisely what you would want for a model that helps helps the brain *construct words*, but isn't involved in *constructing sentences*. In that sense, it would maintain Broca's area as being equivalent to an LLM Decoder, but would change Wernicke's role to that of a sophisticated tokenizer: rostrally it helps map acoustic sounds into word "tokens" and caudally it helps bind word "tokens" to all the other senses via its connection to Geschwind's territory. When articulating a sentence it would make sense that you would be thinking of the word you're trying to pronounce, so it's entirely reasonable that Wernicke's might be active for more than just listening. I'm not convinced there's evidence of a "direct" connection to motor centers from Wernicke's, but this wouldn't be necessary for it to fire causally just before speech, as observed by Silva and his collaborators. The wonderful thing about this study is that it highlights that the human language system is far more complex than the one used by AI models, as it needs to extract words from noisy acoustic data and map responses back out to over a hundred muscles (Simonyan & Horowitz 2011).

## Footnotes & Citations

* Catani, M., Jones, D.K. and Ffytche, D.H., 2005\. Perisylvian language networks of the human brain. *Annals of Neurology: Official Journal of the American Neurological Association and the Child Neurology Society*, *57*(1), pp.8-16.  
    * “Beyond the classical arcuate pathway connecting Broca's and Wernicke's areas directly, we show a previously undescribed, indirect pathway passing through inferior parietal cortex.”  
    * “In summary, the combined evidence from patients with aphasic disconnection syndromes, and our interpretation of such evidence in light of the parallel pathway model, suggests the following functions for indirect and direct pathways: the indirect pathway appears to relate to semantically based language functions (such as auditory comprehension and vocalization of semantic content), whereas the direct pathway relates to phonologically based language functions (such as automatic repetition).”
* Flinker, A., Korzeniewska, A., Shestyuk, A.Y., Franaszczuk, P.J., Dronkers, N.F., Knight, R.T. and Crone, N.E., 2015. Redefining the role of Broca’s area in speech. Proceedings of the National Academy of Sciences, 112(9), pp.2871-2875.
    * *“Broca’s area mediates a cascade of activation from sensory representations of words in temporal cortex to their corresponding articulatory gestures in motor cortex, but it is surprisingly quiescent during articulation.”*
* Goldin-Meadow, S. and Mylander, C., 1998. Spontaneous sign systems created by deaf children in two cultures. Nature, 391(6664), pp.279-281. Available at [https\://pubmed\.ncbi.nlm.nih.gov/28041786/](https://pubmed.ncbi.nlm.nih.gov/28041786/)
* Hickok, G. and Poeppel, D., 2004\. Dorsal and ventral streams: a framework for understanding aspects of the functional anatomy of language. *Cognition*, *92*(1-2), pp.67-99.  
    * *“This cortical processing system then diverges into two broad processing streams, a ventral stream, which is involved in mapping sound onto meaning, and a dorsal stream, which is involved in mapping sound onto articulatory-based representation”*  
* Hickok, G. and Poeppel, D., 2007\. The cortical organization of speech processing. *Nature reviews neuroscience*, *8*(5), pp.393-402.  
    * *“Damage to posterior temporal lobe regions, particularly along the middle temporal gyrus, has long been associated with auditory comprehension deficits”*  
    * *“We suggested previously that posterior middle temporal regions supported lexical and semantic access in the form of a sound-to-meaning interface network”*  
    * As is visible in Figure 1, “phonological” (aka syllable-based) regions are listed separately from “lexical” (aka word-based) regions.
* Sarwar, A. and Emmady, P.D., 2023\. *Spatial Neglect*. Available at: [https\://www\.ncbi.nlm.nih.gov/books/NBK562184/](https://www.ncbi.nlm.nih.gov/books/NBK562184/) (Accessed: 20 Dec 2023).  
    * *“On examination, the patient may exhibit any of these following signs:*  
        1. *After the stroke, the bed-ridden patients look away from the right side. The patient in a wheelchair will have difficulty in navigating towards the left side.*  
        2. *Allochiria: This is an illusory visual phenomenon in which patients with neglect will only respond to stimuli presented to the right side of their body as if it had been to the other side while neglecting the left sided-stimuli. When one approaches such patients from the left side, they respond looking at the right side; a phenomenon also labeled as allesthesia.*  
        3. *Somatoparaphrenia: The patient develops a delusional belief that the neglected side of the body belongs to someone else. At times, it can cause grave consequences when such patients deny life-threatening conditions, e.g., left-sided chest pain due to myocardial infarction.*  
        4. *The patient may have peripersonal or extrapersonal neglect, depending on the inability to reach out in the space within the reaching distance or outside that distance.”*
    * Note that StatsPearls has a deeply confusing convention of regularly updating while only including the most recent authors. As of Dec 2026 the authors are now listed as Benjamin & Gillespie 2026.
* Shekari, E., Goudarzi, S., Shahriari, E. and Joghataei, M.T., 2021\. Extreme capsule is a bottleneck for ventral pathway. *IBRO Neuroscience Reports*, *10*, pp.42-50.
    * Figure 3 includes a detailed diagram that shows the Extreme Capsule (EmC) being the Ventral Stream link between regions associated with Wernicke's area and regions associated with Broca's area
    * *"Electrical stimulation of the floor of EmC-the anterior IFOF-, can cause semantic paraphasia"*
* Silva, A.B., Leonard, M.K., Hullett, P.W., Levy, D.F., Wang, C., Xu, D., Bhaya-Grossman, I. and Chang, E.F., 2026. A neural code for generative speech production in human Wernicke’s area. Science, 394(6826), p.eaef8963.
    * *"Detailed analyses revealed that this region encodes properties of entire words, such as their length and frequency, rather than individual sounds or motor movements. This is distinct from neighboring brain regions that encode auditory feedback and do so by representing lower-level features such as articulation or sound."*
* Simonyan, K. and Horwitz, B., 2011. Laryngeal motor cortex and control of speech in humans. The Neuroscientist, 17(2), pp.197-208.
    * *"Speech production is one of the most complex and rapid motor behaviors, and it involves a precise coordination of more than 100 laryngeal, orofacial, and respiratory muscles"*
* Vallar, G., 2007\. Spatial neglect, Balint-Homes' and Gerstmann's syndrome, and other spatial disorders. *Cns Spectrums*, *12*(7), pp.527-536.  
    * *“Finally, lesions of the posterior parietal lobule (angular gyrus) in the left hemisphere may bring about a tetrad of symptoms (left-right disorientation, acalculia, finger agnosia, and agraphia) termed Gerstmann's syndrome, that also exists in a developmental form.”*  
    * *“The deficit is more frequent and severe after damage to the right hemisphere, involving particularly the posterior-inferior parietal cortex at the temporo-parietal junction. Damage to these posterior parietal regions may also impair visuospatial short-term memory, which may be associated with and worsen spatial neglect.”*