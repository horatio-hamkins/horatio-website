---
layout: post
title: "Growing an Aligned AI"
date: 2026-11-24
permalink: /blog/biomemeticai/
description: "Some Fermi estimates on resources required to ‘grow’ an aligned biomimetic AI."
---
Some Fermi estimates on resources required to ‘grow’ an aligned biomimetic AI.  

**![][image1]**
Vesalius' Fabrica[^14]
{: style="text-align:center"}


If alignment cannot be solved, progressing further with developing AIs based on the current transformer architecture is foolish. Despite parallels between human brains and LLMs being commonly made[^1] LLMs are a fundamental alien concept. We don’t know how aliens reason, what their values or morals are, or how they think. The same concept applies in reverse, to a lesser extent, LLMs that gain sentience have ingested the whole corpus of human knowledge, yet they still cannot, and never will know what it’s like to be a human.

First contact situations in science fiction rarely go well, and any sentient LLM will know this. (A future essay will discuss what we can learn about AI safety from human \- AI/Alien interactions in some of my favorite sci-fi books such as ‘The Children of Time’, ‘Consider Phlebas’, ‘The Word for World is Forest’). We will be trapped in a prisoner's dilemma with the alien AI, and neither of us will know what the other is truly thinking, resulting in the stable equilibrium, mutual destruction. This is clearly desired to be avoided, but if alignment cannot be solved, then how?

For the purpose of this essay let us pass over the debate on if we truly want superintelligence in the first place (to be discussed in a future essay), and assume that the financial and scientific incentives are too large to prevent development of a superintelligence from occurring.

The solution proposed here is to develop a type of AI architecture that more closely resembles that of a human brain. We don’t know how human minds work, where consciousness comes from, nor exactly what information any given human may know, yet, with knowledge of a few simple facts about a human (age, interests and hobbies, education) we can reliably predict their behavior and opinions. The same cannot be said for current LLMs[^2].

**Theoretical Calculations for Biomimetic AI**

In section I will summarize how the human body processes data, with the aim of doing a Fermi estimation on, assuming a human-like AI architecture were to be developed, how much data and compute resources would be needed to ‘grow’ a biomimetic AI. 

A human brain has 86 billion neurons, with 100 trillion total connections to each other[^3]. There are 252 million cells in both the eyes that receive visual input, reduced to about 2 million neurons in the optical nerve which directly connect to the brain[^4]. About 32,000 cells receive audio input, transmitted through 63,000 fibers in the cochlear nerve. There are about 16 million olfactory receptors, which connect each connect directly to the olfactory bulb, which is inside the brain, it is unknown how many neurons connect the olfactory bulb to the rest of the brain[^5] The mouth contains 450,000 taste cells (6000 taste buds \* 75 taste cells per bud), carried by about 4,000 ganglia fibres[^6][^7]. There are 4 million touch receptors spread across the human body, information from these is carried by about 2 million somatic sensory neurons[^8]. 

<img src="/images/sensory-homunculus.png" alt="Sensory Homunculus" width="300">

Sensory Homunculus[^9]
{: style="text-align:center"}

The maximum information transfer rate from all of the sensory nervous system’s inputs combined is about 1 gigabyte/s[^10]. This vast amount of sensory information passes through the thalamus, containing 10 million neurons, which filters and relays relevant information to other regions of the brain[^11]. During the first year of a baby’s life, they will therefore receive about 130 terabytes of information, the majority of which is tactile and visual. 

We will now attempt to translate this information into the technical architecture needed for building an aligned biomimetic AI.

The first few years of a baby’s life can be assumed to be roughly analogous to pretraining. Therefore, about 500 terabytes of information are needed for pretraining. Following the distribution of neurons shown within humans, a biomimetic AI should contain roughly 100 billion parameters, of which about 20 million are connected through various other networks to parameters for direct sensory input. The visual input layer should be able to observe images of about 3,000 x 3,000 pixels, and critically, be able to selectively enhance the resolution in specific areas where needed. 3.2 petabytes of image data therefore need to be shown to the AI in its training phase (assumed to be five years of 12 hour human time days at 60 images per second), far more than any current LLM uses.         

The pretraining phase, however, still must include some agency on the AIs behalf, just as you cannot merely present a baby with stimuli and expect it to learn, the baby needs to decide for itself where to ‘look’ and what to pay attention to. As the AI enters ‘kindergarten’, most of the pre-training work is done, and the AI should have enough incentives, morals, and values instilled into it to value certain things. While total information input remains the same, the AI will begin to learn higher order concepts, by choosing what to pay attention to, and where to put its efforts. This is not a RL phase, as that would not be realistic to how humans develop, but more similar to a deep learning environment, but without such strong rewards. Preventing instrumental convergence is critical here, and can only be achieved through the gaining of consciousness of the biomimetic AI. Similar to how conscious humans are able to evaluate and assess their biases and goals, any aligned biomimetic AI must be able to do the same.   

 The pretraining dataset cannot be fixed, as previously stated, the biomimetic AI must have agency within the training phase. Running the pre-training in the real world would solve this problem, but would take an equivalent amount of human time, a better solution might be to run pretraining in a generated¸artificial world. However, using any AI to create this world runs the risk of imbuing any biases it has onto the biomimetic AI.          


**Additional Questions and Comments** 

How much of this information is actually useful to ‘grow’ a human? Is all of this information really necessary? Helen Keller was blind and deaf, and thus received a bit less than half of the information that an able bodied person would, and yet she turned out extraordinarily successful[^12]. Helen Keller, did, however, have full use of her senses up until she was 19 months old. There are many examples of successful people born without any individual sense, but I cannot find any examples of people who were born deaf and blind. As language and higher order thinking is translated primarily through sound and sight, the lack of people being born deaf and blind implies that evolutionarily, at least one of these things are needed during early childhood development. We might imagine a potential species with high cognitive capabilities, interacting with the world through a complex language of smell, or touch, but for humans, that doesn’t seem to be the case.	

The brain exhibits extreme neural plasticity, even in adult age, and in traumatic injury survivors who lose functionality of certain parts of their body, these brain regions are shown to be repurposed for other tasks by nearby regions[^13]. The architecture behind a biomimetic AI must function in a similar way with neurons able to.               

It is theorized that the human brain works at 10s of bits per second, so extreme compression of data is required.    

[^1]:  Human benchmarking [https\://aminerfed.com/](https://aminerfed.com/)

[^2]:  GPT-5.1 Goblin mode: [https\://openai.com/index/where-the-goblins-came-from/](https://openai.com/index/where-the-goblins-came-from/), Grok MechaHitler [https\://www\.seangoedecke.com/ai-personality-space/](https://www.seangoedecke.com/ai-personality-space/)

[^3]:  [https\://hms.harvard.edu/news/new-field-neuroscience-aims-map-connections-brain](https://hms.harvard.edu/news/new-field-neuroscience-aims-map-connections-brain)

[^4]:  [https\://pmc.ncbi.nlm.nih.gov/articles/PMC4712787/](https://pmc.ncbi.nlm.nih.gov/articles/PMC4712787/) , [https\://pubmed.ncbi.nlm.nih.gov/1582806/](https://pubmed.ncbi.nlm.nih.gov/1582806/)

[^5]:  [https\://www\.ncbi.nlm.nih.gov/books/NBK556051/](https://www.ncbi.nlm.nih.gov/books/NBK556051/)

[^6]:  [https\://www\.sciencedirect.com/topics/biochemistry-genetics-and-molecular-biology/taste-receptor](https://www.sciencedirect.com/topics/biochemistry-genetics-and-molecular-biology/taste-receptor)

[^7]:  [https\://pubmed.ncbi.nlm.nih.gov/28468001/](https://pubmed.ncbi.nlm.nih.gov/28468001/)

[^8]:  [https\://news.columbia.edu/news/medical-center-researcher-explores-what-happens-when-we-touch](https://news.columbia.edu/news/medical-center-researcher-explores-what-happens-when-we-touch)

[^9]:  [https\://en.wikipedia.org/wiki/Cortical\_homunculus\#/media/File:Sensory\_Homunculus\_Figure\_(side\_view,\_black\_background).gif](https://en.wikipedia.org/wiki/Cortical_homunculus#/media/File:Sensory_Homunculus_Figure_\(side_view,_black_background\).gif)

[^10]:  [https\://www\.sciencedirect.com/science/article/pii/S0896627324008080](https://www.sciencedirect.com/science/article/pii/S0896627324008080)

[^11]:  [https\://www\.ncbi.nlm.nih.gov/books/NBK542184/](https://www.ncbi.nlm.nih.gov/books/NBK542184/)

[^12]:  Here is Hellen Keller’s fascinating account of how she became conscious: [https\://scentofdawn.blogspot.com/2011/07/before-soul-dawn-helen-keller-on-her.html](https://scentofdawn.blogspot.com/2011/07/before-soul-dawn-helen-keller-on-her.html)

[^13]:  Doidge, N. (2007). The brain that changes itself: Stories of personal triumph from the frontiers of brain science. Viking.

[^14]:  [Vesalius' Fabrica, 1543. Wikimedia Commons](https://commons.wikimedia.org/wiki/File:1543,_Andreas_Vesalius%27_Fabrica,_Base_Of_The_Brain.jpg)

[image1]: /images/vesalius-brain.png
