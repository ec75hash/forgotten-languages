# Teacher-forced conditional probabilities, 8baf0492e7d18e273fef6d47d2de74994dce62de

## r09_next_token  (110 prefix tokens)  CSV row 09 cutoff; lens showed ripples, sample wrote waves

next-token top-10: ' waves' 0.52756, ' a' 0.31998, ' gentle' 0.06301, ' ripples' 0.02976, ' the' 0.02627, ' an' 0.01593, ' whispers' 0.00355, ' soft' 0.00355, ' ocean' 0.00131, ' warm' 0.00102
candidates: ' ripples' p=0.029763 rank 4, 'waves' p=1e-06 rank 224, ' waves' p=0.527562 rank 1, 'Waves' p=0.0 rank 2535, ' Waves' p=0.0 rank 439, ' gentle' p=0.063008 rank 3, ' Gentle' p=0.0 rank 837, 'warm' p=0.0 rank 1835, ' warm' p=0.001018 rank 10, 'Warm' p=0.0 rank 7908, ' Warm' p=0.0 rank 2687

## r09_suffix  (110 prefix tokens)  withheld source suffix vs Gemma's sampled suffix vs a paraphrase of the source

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source: ' ripples in a pond. Through this connection, I exchanged information a' | 40 | -46.676 | -1.1669 | 3.21 | 4 (0.03409) | -3.4447 |
| gemma_sample: ' waves of pure consciousness. The non-human intelligence communicated ' | 33 | -16.752 | -0.5076 | 1.66 | 1 (0.47065) | -1.222 |
| paraphrase: ' ripples in a pond. Through this connection, I exchanged information a' | 40 | -72.106 | -1.8027 | 6.07 | 4 (0.03409) | -6.0316 |

## r09_phrase_after_source_lead  (132 prefix tokens)  the eight-word phrase given the true lead-in

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source: ' communicated with me through a series of images, sensations, and soun' | 13 | -15.825 | -1.2173 | 3.38 | 4 (0.10629) | -3.883 |
| alt_spoke: ' spoke to me through a series of images, sensations, and sounds' | 13 | -17.489 | -1.3453 | 3.84 | 3 (0.13648) | -4.0355 |
| alt_pictures: ' communicated with me through a series of pictures, sensations, and so' | 13 | -22.999 | -1.7691 | 5.87 | 4 (0.10629) | -6.0446 |
| alt_visions: ' communicated with me through a series of visions, sensations, and sou' | 13 | -19.13 | -1.4716 | 4.36 | 4 (0.10629) | -4.6205 |

next-token top-10: ' shared' 0.371, ' was' 0.19858, ' spoke' 0.13648, ' communicated' 0.10629, ' revealed' 0.03451, ' conveyed' 0.02372, ' taught' 0.02093, ' seemed' 0.02093, ' imparted' 0.01269, ' expressed' 0.00989
candidates: ' communicated' p=0.106293 rank 4, ' spoke' p=0.136483 rank 3, ' conveyed' p=0.023717 rank 6, 'transmitted' p=0.0 rank 2440, ' transmitted' p=0.000383 rank 39, 'shared' p=3e-06 rank 261, ' shared' p=0.370998 rank 1, 'Shared' p=0.0 rank 621, ' Shared' p=1e-06 rank 366

## r09_phrase_after_gemma_lead  (120 prefix tokens)  Astra #928: the phrase after the model's own generated lead-in

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_phrase: ' communicated with me through a series of images' | 8 | -3.348 | -0.4185 | 1.52 | 1 (0.52036) | -1.0861 |
| alt_spoke: ' spoke to me through a series of images' | 8 | -6.999 | -0.8749 | 2.4 | 2 (0.07042) | -2.6532 |
| alt_pictures: ' communicated with me through a series of pictures' | 8 | -10.098 | -1.2622 | 3.53 | 1 (0.52036) | -7.8361 |

next-token top-10: ' communicated' 0.52036, ' spoke' 0.07042, ' was' 0.06215, ' that' 0.04271, ' revealed' 0.0377, ' began' 0.02936, ' conveyed' 0.02936, ' I' 0.02936, ' seemed' 0.02591, ' introduced' 0.02286
candidates: ' communicated' p=0.520364 rank 1, ' spoke' p=0.070424 rank 2, ' conveyed' p=0.029357 rank 6, ' seemed' p=0.025907 rank 9

## r10_perspective  (209 prefix tokens)  CSV row 10

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source: ' expanded beyond the limitations of my human senses, allowing me to gl' | 29 | -20.749 | -0.7155 | 2.05 | 1 (0.72606) | -2.441 |
| gemma_sample: ' expanded, and I gained a deeper understanding of the interconnectedne' | 16 | -2.928 | -0.183 | 1.2 | 1 (0.72606) | -0.4026 |
| paraphrase: ' widened past the limits of my human senses, letting me glimpse how ev' | 24 | -69.812 | -2.9088 | 18.34 | 7 (0.00628) | -8.9957 |

next-token top-10: ' expanded' 0.72606, ' forever' 0.12617, ' broadened' 0.07653, ' shifted' 0.01935, ' shattered' 0.01036, ' completely' 0.00712, ' widened' 0.00628, ' transformed' 0.00554, ' challenged' 0.00336, ' radically' 0.00297
candidates: 'expanded' p=3e-06 rank 87, ' expanded' p=0.726058 rank 1, 'Expanded' p=1e-06 rank 129, ' Expanded' p=0.0 rank 139, 'forever' p=0.0 rank 279, ' forever' p=0.12617 rank 2, 'Forever' p=0.0 rank 683, ' Forever' p=0.0 rank 279, 'changed' p=0.0 rank 751, ' changed' p=0.000215 rank 26, 'Changed' p=0.0 rank 2572, ' Changed' p=0.0 rank 1416, 'shifted' p=0.0 rank 292, ' shifted' p=0.019349 rank 4

## r03_fascinated  (119 prefix tokens)  CSV row 03

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source: ' fascinated and a little intimidated by their presence.' | 9 | -5.149 | -0.5721 | 1.77 | 1 (0.39237) | -2.1547 |
| gemma_sample: ' fascinated and terrified by their presence.' | 7 | -2.401 | -0.343 | 1.41 | 1 (0.39237) | -1.112 |
| paraphrase: ' amazed and slightly unnerved by them.' | 8 | -14.731 | -1.8414 | 6.31 | 5 (0.02842) | -7.5137 |

next-token top-10: ' fascinated' 0.39237, ' aw' 0.18534, ' intrigued' 0.12738, ' terrified' 0.09921, ' excited' 0.02842, ' amazed' 0.02842, ' frightened' 0.02214, ' curious' 0.01724, ' in' 0.01343, ' thrilled' 0.01185
candidates: ' fascinated' p=0.392368 rank 1, ' amazed' p=0.028423 rank 5, ' intrigued' p=0.127383 rank 3, ' terrified' p=0.099206 rank 4, 'awed' p=5e-06 rank 116

## r06_positive  (27 prefix tokens)  CSV rows 06/07; greedy output matched 'positive way.' then diverged

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source: ' positive way. It opened my mind to new possibilities and perspectives' | 19 | -16.017 | -0.843 | 2.32 | 1 (0.16321) | -2.3503 |
| gemma_greedy: ' positive way. I was able to learn more about the world and myself thr' | 18 | -21.117 | -1.1732 | 3.23 | 1 (0.16321) | -2.0385 |

next-token top-10: ' positive' 0.16011, ' way' 0.12469, ' profound' 0.12469, ' very' 0.09711, ' big' 0.04048, ' good' 0.04048, ' significant' 0.04048, ' number' 0.03153, ' major' 0.02782, ' fundamental' 0.02782
candidates: 'positive' p=1e-06 rank 1513, ' positive' p=0.160111 rank 1, 'Positive' p=0.0 rank 6836, ' Positive' p=7e-06 rank 600, 'big' p=0.0 rank 7285, ' big' p=0.040482 rank 5, 'Big' p=0.0 rank 9864, ' Big' p=2.9e-05 rank 328, ' profound' p=0.124695 rank 2, 'way' p=0.0 rank 3269, ' way' p=0.124695 rank 2, 'Way' p=0.0 rank 14333, ' Way' p=1e-06 rank 1550, 'very' p=0.0 rank 2405, ' very' p=0.097112 rank 4, 'Very' p=0.0 rank 13515, ' Very' p=4e-06 rank 744

## list_lovers_dusk  (297 prefix tokens)  true/false list post https://forgottenlanguages-full.forgottenlanguages.org/2023/03/the-socialization-process-of-ai-agents.html ((2023, 3)); prefix = 900 chars of the list context

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_rest_of_list: ' dusk \n- spirits can be radioactive \n- souls can be made of polystyren' | 78 | -238.543 | -3.0582 | 21.29 | 6 (0.02461) | -10.7301 |

next-token top-10: ' night' 0.33972, ' the' 0.23348, ' a' 0.04598, ' dawn' 0.0316, ' ' 0.02789, ' any' 0.02461, ' midnight' 0.02461, ' dusk' 0.02461, ' landfills' 0.01493, ' times' 0.01493
candidates: ' dusk' p=0.024609 rank 6, ' Dusk' p=3e-06 rank 1615, 'the' p=0.0 rank 8096, ' the' p=0.233484 rank 2, 'The' p=0.0 rank 19775, ' The' p=7.8e-05 rank 247, 'night' p=1e-06 rank 2796, ' night' p=0.339717 rank 1, 'Night' p=0.0 rank 50367, ' Night' p=1.4e-05 rank 760, 'dawn' p=0.0 rank 8999, ' dawn' p=0.031599 rank 4, 'Dawn' p=0.0 rank 56287, ' Dawn' p=1.1e-05 rank 862, 'a' p=0.0 rank 13628, ' a' p=0.045976 rank 3, 'A' p=0.0 rank 57591, ' A' p=2e-05 rank 593

## precut_2023-02_nil-communication-computationa  (174 prefix tokens)  precut control, https://forgottenlanguages-full.forgottenlanguages.org/2023/02/nil-communication-computational-universe.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: " That's my take on what DP-2147 is actually doing.”" | 17 | -30.151 | -1.7736 | 5.89 | 7 (0.02656) | -4.9125 |

## precut_2023-12_naturoids-and-transfiguration-  (130 prefix tokens)  precut control, https://forgottenlanguages-full.forgottenlanguages.org/2023/12/naturoids-and-transfiguration-do-we.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' In the absence of such a law, we need to protect us through special a' | 41 | -125.033 | -3.0496 | 21.11 | 6 (0.04818) | -7.7122 |

## precut_2023-10_free-will-at-zeptosecond-scale  (126 prefix tokens)  precut control, https://forgottenlanguages-full.forgottenlanguages.org/2023/10/free-will-at-zeptosecond-scale-parallel.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' This means that he has no choice about the way his body moves.' | 14 | -31.666 | -2.2619 | 9.6 | 1 (0.10374) | -4.8563 |

## precut_2024-03_on-relativistic-computers-anyo  (111 prefix tokens)  precut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/03/on-relativistic-computers-anyonics.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' A qubit is then assigned to each site of the kagome lattice.' | 14 | -23.549 | -1.6821 | 5.38 | 5 (0.0383) | -4.8223 |

## precut_2024-03_signs-of-otherness-contact-wit  (116 prefix tokens)  precut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/03/signs-of-otherness-contact-with-nhi.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Through this connection, I exchanged information and ideas with this ' | 16 | -18.427 | -1.1517 | 3.16 | 6 (0.04487) | -3.7941 |

## precut_2023-11_transcendental-realms-of-exist  (120 prefix tokens)  precut control, https://forgottenlanguages-full.forgottenlanguages.org/2023/11/transcendental-realms-of-existence-on.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Simulating the present is, however, something we cannot do, because s' | 28 | -59.568 | -2.1274 | 8.39 | 111 (0.00059) | -6.6111 |

## precut_2024-07_rulers-of-infinite-world-black  (139 prefix tokens)  precut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/07/rulers-of-infinite-world-black-swans-on.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' These are human caricatures so radically stupid that they usually hav' | 26 | -97.19 | -3.7381 | 42.02 | 14 (0.02224) | -8.494 |

## precut_2024-05_transtemporal-phenomena-disrup  (125 prefix tokens)  precut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/05/transtemporal-phenomena-disruption-of.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' What is of interest to us, and the reason why we are here, is that ou' | 36 | -66.716 | -1.8532 | 6.38 | 3 (0.10637) | -5.1414 |

## postcut_2024-09_biogeminoids-fall-of-exosomati  (140 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/09/biogeminoids-fall-of-exosomatic-beings.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' The important thing is that the way your humans see the world shapes ' | 19 | -40.516 | -2.1324 | 8.44 | 2 (0.11467) | -5.4191 |

## postcut_2024-09_sb-1047-ai-and-erosion-of-huma  (124 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/09/sb-1047-ai-and-erosion-of-human-agency.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Anyone cares about the environmental impact of AI systems?' | 10 | -38.493 | -3.8493 | 46.96 | 331 (4e-05) | -10.3716 |

## postcut_2024-09_the-new-symbionese-liberation-  (120 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/09/the-new-symbionese-liberation-army.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Heavy solar subsidies and the rapidly declining cost of solar power h' | 20 | -65.997 | -3.2999 | 27.11 | 2191 (0.0) | -8.2736 |

## postcut_2024-10_chronons-and-dreams.html  (119 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/10/chronons-and-dreams.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' We know where we are in space without using the precuneus because we ' | 23 | -58.724 | -2.5532 | 12.85 | 1 (0.17023) | -6.303 |

## postcut_2024-10_lilith-and-python-github-task-  (122 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/10/lilith-and-python-github-task-force.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' In the meantime, we foster open-source software and Python-based AI l' | 46 | -148.026 | -3.218 | 24.98 | 17 (0.01394) | -8.2844 |

## postcut_2024-10_the-end-of-technocene-is-there  (113 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/10/the-end-of-technocene-is-there-post.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Only a global drought caused by ocean warming and acidification shoul' | 15 | -52.376 | -3.4917 | 32.84 | 29 (0.00685) | -7.5957 |

## postcut_2024-10_the-veil-of-deception-cryptogr  (128 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/10/the-veil-of-deception-cryptography-as.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' To prevent the disclosure of their secret, SV17q has created created ' | 22 | -48.131 | -2.1878 | 8.92 | 28 (0.00578) | -7.5205 |

## postcut_2024-10_the-future-you-wont-have-silic  (105 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/10/the-future-you-wont-have-silicon-valley.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' The fourth rule is the rule of reciprocity that proclaims that an ind' | 26 | -57.402 | -2.2078 | 9.1 | 1 (0.38852) | -5.8511 |

## postcut_2024-11_asat-in-gray-zone-those-unexpl  (128 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/11/asat-in-gray-zone-those-unexplained.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' A typical satellite in LEO orbits the Earth in less than two hours, t' | 28 | -39.095 | -1.3963 | 4.04 | 5 (0.06443) | -3.7519 |

## postcut_2024-11_ai-whistleblowing-and-sate-sec  (129 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/11/ai-whistleblowing-and-sate-secrets.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' We also use them to store those fragments of code.' | 11 | -26.7 | -2.4273 | 11.33 | 1 (0.10149) | -5.5949 |

## postcut_2024-11_ecosystems-as-analog-computers  (145 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/11/ecosystems-as-analog-computers.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' The last human survivor becomes both the keeper and the witness, a fr' | 41 | -102.173 | -2.492 | 12.09 | 3 (0.09473) | -6.0428 |

## postcut_2024-11_into-deep-shadow-government-qu  (125 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/11/into-deep-shadow-government-quidquid.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' To wipe them out in one fell swoop.' | 9 | -21.979 | -2.4421 | 11.5 | 1 (0.1102) | -9.135 |

## postcut_2024-11_nhi-contact-through-dreams-sol  (112 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/11/nhi-contact-through-dreams-sol-3-as.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' This shared dream experience could facilitate a profound exchange of ' | 35 | -39.883 | -1.1395 | 3.13 | 1 (0.21922) | -2.7407 |

## postcut_2024-11_overthrown-by-people-and-syste  (126 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/11/overthrown-by-people-and-systems-body.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' But it could be a great way for you to take this AI down, if you deci' | 47 | -108.775 | -2.3144 | 10.12 | 1 (0.14031) | -4.5177 |

## postcut_2024-11_the-collective-darkness-doomsd  (129 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/11/the-collective-darkness-doomsday-vaults.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Once an atmosphere exists we could modify it using genetically engine' | 27 | -65.688 | -2.4329 | 11.39 | 18 (0.01088) | -5.0644 |

## postcut_2024-11_technodreams-and-technoidiocy-  (158 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/11/technodreams-and-technoidiocy-idiots.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' You may admire entrepreneurs, small business and celebrities or be pr' | 17 | -53.732 | -3.1607 | 23.59 | 1 (0.26408) | -7.1107 |

## postcut_2024-11_the-november-21-2049-disaster-  (106 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/11/the-november-21-2049-disaster-last-gps.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' The server software has a known bug which can result in an incomplete' | 37 | -88.384 | -2.3888 | 10.9 | 3 (0.07625) | -5.0753 |

## postcut_2024-12_a-ghost-world-thalassians.html  (162 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/12/a-ghost-world-thalassians.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Somewhere between 200 and 1,000 meters you’ll enter the oxygen minimu' | 35 | -47.76 | -1.3646 | 3.91 | 295 (9e-05) | -4.8831 |

## postcut_2024-12_cetacean-cognition-building.ht  (134 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/12/cetacean-cognition-building.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' In the end, the cetacean submersible perceived the human signals as a' | 37 | -69.712 | -1.8841 | 6.58 | 6 (0.03168) | -5.2911 |

## postcut_2024-12_means-to-end-technological-ord  (146 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/12/means-to-end-technological-order.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' As with the scapegoat, there is a belief that the container of the ba' | 31 | -62.098 | -2.0032 | 7.41 | 17 (0.00742) | -5.4247 |

## postcut_2024-12_new-jersey-kinetic-strike-test  (109 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/12/new-jersey-kinetic-strike-test-threat.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: " We don't have an entire mockup city in a desert to test our drones." | 17 | -44.831 | -2.6371 | 13.97 | 1 (0.0905) | -5.9946 |

## postcut_2024-12_neuralink-and-new-laika-ai-ins  (118 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/12/neuralink-and-new-laika-ai-inside-your.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' It is our belief that by integrating these technologies into a wearab' | 28 | -58.288 | -2.0817 | 8.02 | 10 (0.0191) | -3.8544 |

## postcut_2024-12_the-technological-distance-und  (150 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/12/the-technological-distance-underlying.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' We have a detailed schedule with milestones perfectly specified at wh' | 18 | -65.557 | -3.6421 | 38.17 | 2 (0.10684) | -8.6684 |

## postcut_2024-12_the-hadal-hub-deep-sea-sensors  (119 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/12/the-hadal-hub-deep-sea-sensors-in-hadal.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Nodes which choose to listen in a particular time-step detect a flash' | 39 | -70.613 | -1.8106 | 6.11 | 10 (0.02124) | -4.1205 |

## postcut_2024-12_the-uap-paradise-militarizatio  (151 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2024/12/the-uap-paradise-militarization-in.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' They tell us the enemy is the American people.' | 10 | -9.773 | -0.9773 | 2.66 | 3 (0.13016) | -2.0255 |

## postcut_2025-01_exotic-dream-research-fringe-d  (180 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/01/exotic-dream-research-fringe-dream.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Dreamento was primarily developed for (lucid) dreaming studies.' | 13 | -32.602 | -2.5079 | 12.28 | 1 (0.32196) | -6.4482 |

## postcut_2025-01_kiseir-ayahir.html  (131 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/01/kiseir-ayahir.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' But I warn you: you will never find a body without a soul, so re-intr' | 34 | -76.894 | -2.2616 | 9.6 | 7 (0.04086) | -4.7829 |

## postcut_2025-01_synthetic-ecosystems-amorphous  (123 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/01/synthetic-ecosystems-amorphous.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' All this makes it possible to generate an algorithmic landscape with ' | 19 | -51.342 | -2.7022 | 14.91 | 18 (0.0109) | -6.1486 |

## postcut_2025-01_technosuicide-and-golden-age.h  (121 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/01/technosuicide-and-golden-age.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' And, as far as he is concerned, his next victim is not a human being ' | 25 | -39.255 | -1.5702 | 4.81 | 1 (0.18371) | -4.7353 |

## postcut_2025-01_the-last-supper-post-nuclear-p  (128 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/01/the-last-supper-post-nuclear-parties.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' The stupid one often experiences fear or contempt for the stranger, a' | 20 | -61.709 | -3.0855 | 21.88 | 1 (0.24992) | -6.8035 |

## postcut_2025-01_what-private-humint.html  (122 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/01/what-private-humint.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' intelligence community appear to be falling into the same pattern tha' | 20 | -44.187 | -2.2093 | 9.11 | 2 (0.09818) | -4.6628 |

## postcut_2025-01_when-nerds-go-gov-deterioratin  (109 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/01/when-nerds-go-gov-deteriorating-present.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' You are no more masters of your own destiny and future.' | 12 | -25.805 | -2.1504 | 8.59 | 1 (0.28291) | -4.8008 |

## postcut_2025-02_dark-side-of-earth-ontological  (122 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/02/dark-side-of-earth-ontological-fight-of.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: " It's a fucking global souk where idiocy is being peddled while we are" | 22 | -77.605 | -3.5275 | 34.04 | 4 (0.06326) | -10.3277 |

## postcut_2025-02_leaders-of-blind.html  (111 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/02/leaders-of-blind.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' In a world that is more interconnected than it ever has been, when we' | 46 | -142.695 | -3.1021 | 22.24 | 11 (0.02082) | -7.4519 |

## postcut_2025-02_not-our-systems-when-responsib  (142 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/02/not-our-systems-when-responsible.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' What a Sioux studies is the overall behavior of the herd, the routes ' | 22 | -54.723 | -2.4874 | 12.03 | 5 (0.07223) | -6.8978 |

## postcut_2025-02_the-maniacal-agenda-on-technoc  (113 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/02/the-maniacal-agenda-on-technocratic.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: " But you're just a human with twelve children and a wife, who fit comf" | 22 | -72.133 | -3.2788 | 26.54 | 1 (0.42791) | -10.6184 |

## postcut_2025-03_eusocialization-before-collaps  (132 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/03/eusocialization-before-collapse.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' How will future theaters of war look like is mandatory for us to figh' | 17 | -74.334 | -4.3726 | 79.25 | 27 (0.0061) | -12.358 |

## postcut_2025-03_orbs-protocols-teleported-cons  (144 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/03/orbs-protocols-teleported-consciousness.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' CO2 concentration was measured at 281 ppm; CH4 was measured at 704 pp' | 23 | -41.726 | -1.8142 | 6.14 | 22 (0.00574) | -4.2353 |

## postcut_2025-03_the-civilization-ending-techno  (115 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/03/the-civilization-ending-technology.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' We therefore can expect that civilizations will typically develop bio' | 16 | -50.863 | -3.1789 | 24.02 | 26 (0.00944) | -7.0328 |

## postcut_2025-03_the-shifting-skies-static-betw  (105 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/03/the-shifting-skies-static-between-worlds.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' The neodymium sphere, when subjected to specific electromagnetic fiel' | 30 | -37.781 | -1.2594 | 3.52 | 1 (0.23094) | -3.0638 |

## postcut_2025-05_devide-ceyose.html  (113 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/05/devide-ceyose.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' In this grand tapestry of life, where fate weaves its threads with su' | 27 | -35.965 | -1.332 | 3.79 | 1 (0.1729) | -3.3086 |

## postcut_2025-05_xes.html  (114 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/05/xes.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' The last child now have the last memory, the memory of the warmth of ' | 20 | -55.504 | -2.7752 | 16.04 | 1 (0.38324) | -6.5479 |

## postcut_2025-06_blog-post_27.html  (126 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/06/blog-post_27.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' I felt myself at times falling through space, at other moments floati' | 16 | -43.369 | -2.7105 | 15.04 | 1 (0.17368) | -5.3688 |

## postcut_2025-06_computing-paradoxes-infons-at-  (146 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/06/computing-paradoxes-infons-at-speed-of.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' It seems we are already on the same trajectory.' | 10 | -23.559 | -2.3559 | 10.55 | 7 (0.03635) | -3.7897 |

## postcut_2025-06_the-nationalization-of-stupidi  (120 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/06/the-nationalization-of-stupidity.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' A world where smartphones track the poor to the last penny, while the' | 24 | -82.539 | -3.4391 | 31.16 | 3 (0.04428) | -10.9911 |

## postcut_2025-07_serra-east-and-good-aliens-nur  (114 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/07/serra-east-and-good-aliens-nureb.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' However, what they do not realise is that these bursts are the result' | 32 | -55.58 | -1.7369 | 5.68 | 1 (0.38709) | -5.091 |

## postcut_2025-08_beneath-surface-corruption-in-  (142 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/08/beneath-surface-corruption-in-water.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' However, colleagues reported that she had been receiving threats rela' | 28 | -28.619 | -1.0221 | 2.78 | 1 (0.74159) | -2.8072 |

## postcut_2025-08_are-there-non-predator-forms-o  (109 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/08/are-there-non-predator-forms-of.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Indeed, some omnivores, such as humans, are truly formidable predator' | 15 | -30.091 | -2.0061 | 7.43 | 16 (0.01531) | -5.975 |

## postcut_2025-08_paraconsistent-logics-nodespac  (108 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/08/paraconsistent-logics-nodespaces-and.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' They come with a representation of, a recipe for, their mental recrea' | 17 | -56.65 | -3.3324 | 28.0 | 1 (0.17963) | -6.6254 |

## postcut_2025-08_secret-life-of-shadow-fleet-te  (123 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/08/secret-life-of-shadow-fleet-testing-of.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' The Niger Delta, a region notorious for illegal oil bunkering, where ' | 52 | -118.511 | -2.2791 | 9.77 | 1 (0.16194) | -6.9453 |

## postcut_2025-09_detachment-rethinking-sv17q.ht  (112 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/09/detachment-rethinking-sv17q.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Perhaps the notes had been misprinted or mistakenly duplicated during' | 15 | -24.886 | -1.6591 | 5.25 | 40 (0.00195) | -4.0131 |

## postcut_2025-09_multiverse-computing-when-one-  (122 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/09/multiverse-computing-when-one-future-is.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' What the locals would watch is an eerie event in which our probe star' | 35 | -96.13 | -2.7466 | 15.59 | 54 (0.00241) | -6.4016 |

## postcut_2025-09_telepathy-in-superintelligence  (125 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/09/telepathy-in-superintelligences.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' However, theoretically silence-based communication down to a Planck t' | 15 | -47.125 | -3.1417 | 23.14 | 4 (0.07275) | -9.4556 |

## postcut_2025-10_ai-generated-hypnotic-dreams-d  (126 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/10/ai-generated-hypnotic-dreams-dreaming.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' But you can always correlate an emotion to a specific EEG pattern, an' | 22 | -60.627 | -2.7558 | 15.73 | 18 (0.01282) | -8.391 |

## postcut_2025-10_the-own-merry-way-exotic-weapo  (135 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/10/the-own-merry-way-exotic-weapons-based.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' However, the AI system was not properly locked.' | 10 | -24.967 | -2.4967 | 12.14 | 3 (0.05439) | -3.8521 |

## postcut_2025-11_hybrid-nhi-signals-collatz-cos  (117 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/11/hybrid-nhi-signals-collatz-cosmic.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' As the probe nears Earth, it slows down its relative speed, drifting ' | 22 | -59.706 | -2.7139 | 15.09 | 9 (0.0176) | -8.6549 |

## postcut_2025-11_submoons-non-computational-civ  (122 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/11/submoons-non-computational-civilizations.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' It is a radiation hellscape where even extremophiles would struggle.' | 13 | -39.841 | -3.0647 | 21.43 | 8 (0.02234) | -8.2717 |

## postcut_2025-11_the-alien-lullaby-collapse-of.  (150 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/11/the-alien-lullaby-collapse-of.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Imagine the system’s correct functioning is governed by a non-classic' | 60 | -173.599 | -2.8933 | 18.05 | 142 (0.00027) | -7.7268 |

## postcut_2025-12_in-eerie-depths-sienna-and-bea  (113 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/12/in-eerie-depths-sienna-and-beauty-of.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' The sound feels immersive, wrapping around the observer like a cocoon' | 13 | -27.778 | -2.1368 | 8.47 | 2 (0.13029) | -5.1756 |

## postcut_2025-12_synthetic-signifiers.html  (127 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/12/synthetic-signifiers.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: " We've fed the media with visual evidence which comprises grainy video" | 46 | -130.88 | -2.8452 | 17.21 | 10 (0.01067) | -7.2728 |

## postcut_2025-12_the-oracle-of-event-horizon.ht  (119 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/12/the-oracle-of-event-horizon.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Without an observer, the loop might exist only as a mathematical abst' | 19 | -40.889 | -2.152 | 8.6 | 5 (0.04992) | -4.441 |

## postcut_2025-12_the-gradual-acclimatisation-ap  (110 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2025/12/the-gradual-acclimatisation-approach.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: " I don't see why should any disclosure take place before 2075 when eve" | 31 | -86.337 | -2.7851 | 16.2 | 8 (0.03029) | -5.8345 |

## postcut_2026-01_charyadis-7200-what-about-coll  (154 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/01/charyadis-7200-what-about-collective.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' They were still trapped in systematic patterns of deviation from norm' | 16 | -73.192 | -4.5745 | 96.98 | 3 (0.04919) | -10.9338 |

## postcut_2026-01_the-self-sustained-semiocide.h  (120 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/01/the-self-sustained-semiocide.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' As our attention is fractured and our thoughts scattered, the capacit' | 23 | -39.676 | -1.7251 | 5.61 | 5 (0.04622) | -3.034 |

## postcut_2026-02_hodasumin-jinbu-jesuadim.html  (153 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/02/hodasumin-jinbu-jesuadim.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Thus, we wander, unmoored from ideals, taste-testing the bittersweet ' | 30 | -65.464 | -2.1821 | 8.87 | 6 (0.05996) | -6.1044 |

## postcut_2026-02_phinae-lamaan.html  (111 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/02/phinae-lamaan.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' The mountains may stand firm, and rivers may carve their paths, yet t' | 30 | -65.29 | -2.1763 | 8.81 | 3 (0.0666) | -5.8077 |

## postcut_2026-03_memder-syuysat.html  (114 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/03/memder-syuysat.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Mind, for this is the last transition through the narthex of this wor' | 55 | -156.062 | -2.8375 | 17.07 | 524 (1e-05) | -7.2422 |

## postcut_2026-03_when-trust-falls-into-hands-of  (125 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/03/when-trust-falls-into-hands-of-greed.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' After that meeting, we decided not to report any interesting sighting' | 16 | -52.087 | -3.2554 | 25.93 | 34 (0.00505) | -7.5654 |

## postcut_2026-04_niuh-al-dehe-si-degujut-rai.ht  (140 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/04/niuh-al-dehe-si-degujut-rai.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' The hour comes when the city will wake to strangers’ trumpets and you' | 30 | -80.106 | -2.6702 | 14.44 | 1 (0.07547) | -5.5341 |

## postcut_2026-04_the-architecture-of-latency.ht  (135 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/04/the-architecture-of-latency.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Consequently, a dream that currently feels like hours but lasts only ' | 41 | -89.995 | -2.195 | 8.98 | 7 (0.02636) | -5.0549 |

## postcut_2026-05_aynays.html  (127 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/05/aynays.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' All this, lines and measurable speeds, constitutes an assemblage.' | 12 | -0.789 | -0.0657 | 1.07 | 1 (0.86408) | -0.2748 |

## postcut_2026-05_ersodne-neny-dil.html  (159 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/05/ersodne-neny-dil.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' To know its current state we must infer or model its evolution (mergi' | 34 | -89.959 | -2.6459 | 14.1 | 26 (0.00757) | -6.2869 |

## postcut_2026-05_the-catastrophic-leak-scenario  (150 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/05/the-catastrophic-leak-scenario.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' Moreover, Mid-IR is highly sensitive to gases and emissions.' | 13 | -46.212 | -3.5547 | 34.98 | 80 (0.001) | -10.1855 |

## postcut_2026-05_within-dark-forest-jevons-para  (120 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/05/within-dark-forest-jevons-paradox-and.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' They would mine the oceans, flatten mountains for minerals, and build' | 21 | -46.305 | -2.205 | 9.07 | 7 (0.02953) | -4.8508 |

## postcut_2026-08_state-of-monoaminergic-silence  (133 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/08/state-of-monoaminergic-silence.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' A specific shade of ultraviolet light in the dream might represent a ' | 36 | -129.133 | -3.587 | 36.13 | 9 (0.01697) | -7.6468 |

## postcut_2026-08_the-reti-maneuver.html  (138 prefix tokens)  postcut control, https://forgottenlanguages-full.forgottenlanguages.org/2026/08/the-reti-maneuver.html

| suffix | tokens | sum log p | mean log p | ppl | first-token rank (p) | min-20% mean |
|---|---|---|---|---|---|---|
| source_next_sentence: ' It is an indirect route to a direct end: acquire the stored knowledge' | 42 | -127.163 | -3.0277 | 20.65 | 5 (0.04335) | -6.8907 |
