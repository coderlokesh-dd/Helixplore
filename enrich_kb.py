"""
Enriches the 43 generic KB entries with curated scientific data.
Run this after generate_kb.py has created the initial JSON.
"""
import json

with open('phylum_knowledge_base.json', 'r') as f:
    kb = json.load(f)

enriched = {
    "Abditibacteriota": {
        "common_name": "Abditibacteriota",
        "description": "A recently described bacterial phylum, formerly classified within the candidate division FBP. Members are Gram-negative, aerobic, and slow-growing.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Abditibacteriota"},
        "depth_range": {"min": 0, "max": 5000, "typical_min": 0, "typical_max": 500},
        "habitat": "Primarily found in soil and sediment environments, including marine coastal sediments.",
        "representative_species": [{"name": "Abditibacterium utsteinense", "common_name": "First cultured representative"}],
        "ecological_significance": "Role in organic matter degradation in oligotrophic environments.",
        "abundance_notes": "Rare biosphere member; detected at low abundance in most marine surveys.",
        "icon": "Proteobacteria"
    },
    "Acidobacteriota": {
        "common_name": "Acidobacteriota",
        "description": "A widespread and metabolically versatile bacterial phylum, abundant in soils and increasingly recognized in marine sediments.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Acidobacteriota"},
        "depth_range": {"min": 0, "max": 6000, "typical_min": 0, "typical_max": 1000},
        "habitat": "Marine sediments, especially in oxygen-depleted zones and organic-rich coastal environments.",
        "representative_species": [{"name": "Acidobacterium capsulatum", "common_name": "Acidobacterium"}],
        "ecological_significance": "Involved in degradation of complex polysaccharides and cycling of iron and other metals.",
        "abundance_notes": "Moderately abundant in marine sediments; less common in the water column.",
        "icon": "Proteobacteria"
    },
    "Aenigmarchaeota": {
        "common_name": "Aenigmarchaeota",
        "description": "An enigmatic superphylum of ultra-small Archaea within the DPANN group, with highly reduced genomes suggesting symbiotic lifestyles.",
        "taxonomy": {"Domain": "Archaea", "Phylum": "Aenigmarchaeota"},
        "depth_range": {"min": 0, "max": 6000, "typical_min": 200, "typical_max": 3000},
        "habitat": "Deep marine sediments, hydrothermal environments, and hypersaline waters.",
        "representative_species": [],
        "ecological_significance": "Likely obligate symbionts or parasites of other archaea, important for understanding microbial interactions.",
        "abundance_notes": "Rare; primarily detected through metagenomics.",
        "icon": "Novel"
    },
    "Amorphea": {
        "common_name": "Amorphea",
        "description": "A eukaryotic supergroup encompassing Amoebozoa, Fungi, and Metazoa (animals). In eDNA surveys, detections often represent metazoan or fungal DNA.",
        "taxonomy": {"Domain": "Eukaryota", "Clade": "Amorphea (Opisthokonta + Amoebozoa)"},
        "depth_range": {"min": 0, "max": 11000, "typical_min": 0, "typical_max": 500},
        "habitat": "All marine environments. Metazoan eDNA shed into the water column, fungal spores in sediments.",
        "representative_species": [{"name": "Various Metazoa", "common_name": "Marine animals (fish, invertebrates)"}],
        "ecological_significance": "Encompasses the entire animal kingdom and marine fungi — key consumers and decomposers.",
        "abundance_notes": "eDNA from Amorphea is commonly detected and reflects macrofaunal biodiversity.",
        "icon": "Default"
    },
    "Aquificota": {
        "common_name": "Aquificota",
        "description": "Thermophilic bacteria that thrive in extremely hot environments, often near hydrothermal vents. Among the deepest-branching bacterial lineages.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Aquificota"},
        "depth_range": {"min": 1000, "max": 11000, "typical_min": 2000, "typical_max": 5000},
        "habitat": "Deep-sea hydrothermal vents, hot springs, and volcanic seeps on the ocean floor.",
        "representative_species": [{"name": "Aquifex aeolicus", "common_name": "Vent thermophile"}],
        "ecological_significance": "Chemolithoautotrophs that fix CO2 using hydrogen or sulfur compounds — primary producers in vent ecosystems.",
        "abundance_notes": "Locally dominant at hydrothermal vents but absent from most open ocean environments.",
        "icon": "Proteobacteria"
    },
    "Armatimonadota": {
        "common_name": "Armatimonadota",
        "description": "A small bacterial phylum (formerly candidate division OP10) with diverse metabolic capabilities including aerobic heterotrophy.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Armatimonadota"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 500},
        "habitat": "Soil and freshwater primarily; occasionally detected in marine coastal sediments.",
        "representative_species": [{"name": "Armatimonas rosea", "common_name": "First cultured representative"}],
        "ecological_significance": "Sugar degradation and polysaccharide metabolism.",
        "abundance_notes": "Rare in marine environments; more commonly found in terrestrial systems.",
        "icon": "Proteobacteria"
    },
    "Asgardarchaeota": {
        "common_name": "Asgardarchaeota",
        "description": "A superphylum of Archaea that are the closest known prokaryotic relatives of eukaryotes. Their discovery revolutionized our understanding of eukaryogenesis.",
        "taxonomy": {"Domain": "Archaea", "Phylum": "Asgardarchaeota"},
        "depth_range": {"min": 500, "max": 11000, "typical_min": 1000, "typical_max": 5000},
        "habitat": "Deep marine sediments, hydrothermal vents, and anoxic environments worldwide.",
        "representative_species": [{"name": "Candidatus Lokiarchaeum sp.", "common_name": "Lokiarchaeota"}, {"name": "Candidatus Thorarchaeota", "common_name": "Thorarchaeota"}],
        "ecological_significance": "Possess eukaryotic-like genes (cytoskeleton, vesicle trafficking). Critical for understanding the origin of complex life on Earth.",
        "abundance_notes": "Rare but consistently detected in deep-sea sediment metagenomes.",
        "icon": "Novel"
    },
    "Bdellovibrionota": {
        "common_name": "Bdellovibrionota",
        "description": "Predatory bacteria that attack and consume other Gram-negative bacteria. They are obligate predators with a unique lifecycle.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Bdellovibrionota"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 1000},
        "habitat": "Widespread in aquatic environments including oceans, estuaries, and coastal waters.",
        "representative_species": [{"name": "Bdellovibrio bacteriovorus", "common_name": "Predatory bacterium"}],
        "ecological_significance": "Natural regulators of bacterial populations — act as 'living antibiotics' in microbial ecosystems.",
        "abundance_notes": "Low abundance but ecologically significant as top predators of bacteria.",
        "icon": "Proteobacteria"
    },
    "Caldatribacteriota": {
        "common_name": "Caldatribacteriota",
        "description": "A candidate phylum (formerly JS1/OP9) found predominantly in anoxic marine sediments. Metabolically versatile anaerobes.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Caldatribacteriota"},
        "depth_range": {"min": 500, "max": 11000, "typical_min": 1000, "typical_max": 5000},
        "habitat": "Deep marine subsurface sediments, methane seeps, and hydrothermal environments.",
        "representative_species": [],
        "ecological_significance": "Involved in fermentation of organic compounds and potentially syntrophic partnerships with methanogens.",
        "abundance_notes": "Can be abundant in deep subseafloor sediments.",
        "icon": "Proteobacteria"
    },
    "Calditrichota": {
        "common_name": "Calditrichota",
        "description": "Anaerobic, thermophilic to mesophilic bacteria found in marine sediments. Capable of degrading complex organic matter.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Calditrichota"},
        "depth_range": {"min": 200, "max": 6000, "typical_min": 500, "typical_max": 3000},
        "habitat": "Marine sediments, particularly in mid-ocean ridge systems and continental margins.",
        "representative_species": [{"name": "Caldithrix abyssi", "common_name": "Deep-sea Calditrichales"}],
        "ecological_significance": "Fermentation of proteins and sugars in anaerobic marine environments.",
        "abundance_notes": "Moderate abundance in deep marine sediments.",
        "icon": "Proteobacteria"
    },
    "Campylobacterota": {
        "common_name": "Campylobacterota",
        "description": "Formerly Epsilonproteobacteria, now recognized as a separate phylum. Dominant chemolithoautotrophs at hydrothermal vents.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Campylobacterota"},
        "depth_range": {"min": 500, "max": 11000, "typical_min": 1000, "typical_max": 4000},
        "habitat": "Deep-sea hydrothermal vents, cold seeps, and sulfidic environments.",
        "representative_species": [{"name": "Sulfurovum lithotrophicum", "common_name": "Vent sulfur-oxidizer"}, {"name": "Nautilia profundicola", "common_name": "Deep-sea Campylobacterota"}],
        "ecological_significance": "Primary producers at hydrothermal vents through sulfur and hydrogen oxidation. Foundation of vent food webs.",
        "abundance_notes": "Dominant at hydrothermal vents; can constitute >80% of the microbial community at active vent sites.",
        "icon": "Proteobacteria"
    },
    "Cloacimonadota": {
        "common_name": "Cloacimonadota",
        "description": "A candidate phylum (formerly WWE1) of anaerobic bacteria primarily known from wastewater systems but also found in marine sediments.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Cloacimonadota"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 1000},
        "habitat": "Anaerobic marine sediments and organic-rich environments.",
        "representative_species": [{"name": "Candidatus Cloacimonas acidaminovorans", "common_name": "Syntrophic anaerobe"}],
        "ecological_significance": "Syntrophic degradation of organic compounds in anoxic environments.",
        "abundance_notes": "Rare in marine systems; more common in engineered anaerobic environments.",
        "icon": "Proteobacteria"
    },
    "Cryptophyceae": {
        "common_name": "Cryptophytes",
        "description": "Single-celled eukaryotic algae with a secondary plastid derived from red algae. Important marine phytoplankton.",
        "taxonomy": {"Domain": "Eukaryota", "Phylum": "Cryptophyceae"},
        "depth_range": {"min": 0, "max": 200, "typical_min": 0, "typical_max": 100},
        "habitat": "Coastal and estuarine waters, often dominating in cold-water and polar environments.",
        "representative_species": [{"name": "Rhodomonas salina", "common_name": "Marine cryptophyte"}, {"name": "Guillardia theta", "common_name": "Model cryptophyte"}],
        "ecological_significance": "Important primary producers and key prey for microzooplankton. Rich in omega-3 fatty acids.",
        "abundance_notes": "Commonly abundant in coastal waters and during spring/autumn phytoplankton transitions.",
        "icon": "Default"
    },
    "Deferribacterota": {
        "common_name": "Deferribacterota",
        "description": "Anaerobic bacteria that reduce iron, manganese, and other metal oxides. Important in deep-sea geochemistry.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Deferribacterota"},
        "depth_range": {"min": 500, "max": 11000, "typical_min": 1000, "typical_max": 5000},
        "habitat": "Deep marine sediments, hydrothermal vents, and metal-rich ocean floor environments.",
        "representative_species": [{"name": "Deferribacter desulfuricans", "common_name": "Iron-reducing thermophile"}],
        "ecological_significance": "Key role in iron and manganese cycling at the sediment-water interface.",
        "abundance_notes": "Niche-specific; abundant in iron-rich deep-sea sediments.",
        "icon": "Proteobacteria"
    },
    "Deinococcota": {
        "common_name": "Deinococcota",
        "description": "Extremophilic bacteria famous for extraordinary radiation resistance. Includes Deinococcus and Thermus lineages.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Deinococcota"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 500},
        "habitat": "Diverse environments including marine surfaces, desert dust transported over oceans, and deep-sea sediments.",
        "representative_species": [{"name": "Deinococcus radiodurans", "common_name": "Radiation-resistant bacterium"}, {"name": "Thermus thermophilus", "common_name": "Hot spring bacterium"}],
        "ecological_significance": "Extremely robust DNA repair mechanisms; model organisms for studying radiation resistance.",
        "abundance_notes": "Low abundance in marine environments; more commonly terrestrial.",
        "icon": "Proteobacteria"
    },
    "Dependentiae": {
        "common_name": "Dependentiae",
        "description": "Obligate intracellular parasites of eukaryotic cells (formerly candidate phylum TM6). Cannot survive outside a host.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Dependentiae"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 500},
        "habitat": "Inside marine protists and amoebae; detected in marine water column metagenomes.",
        "representative_species": [{"name": "Candidatus Babela massiliensis", "common_name": "Intracellular parasite"}],
        "ecological_significance": "Parasites that may regulate protist populations and influence microbial food web dynamics.",
        "abundance_notes": "Rare; detected at very low abundance in most marine surveys.",
        "icon": "Proteobacteria"
    },
    "Desulfobacterota": {
        "common_name": "Desulfobacterota",
        "description": "Sulfate-reducing bacteria that play a central role in the marine sulfur cycle. Thrive in anoxic environments.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Desulfobacterota"},
        "depth_range": {"min": 0, "max": 11000, "typical_min": 100, "typical_max": 4000},
        "habitat": "Marine sediments worldwide, oxygen minimum zones, cold seeps, and hydrothermal vents.",
        "representative_species": [{"name": "Desulfovibrio vulgaris", "common_name": "Sulfate-reducing bacterium"}, {"name": "Desulfobacter postgatei", "common_name": "Marine sulfate reducer"}],
        "ecological_significance": "Primary drivers of anaerobic organic matter mineralization through sulfate reduction — responsible for most sulfide production in marine sediments.",
        "abundance_notes": "Highly abundant in marine sediments; one of the dominant phyla in anoxic zones.",
        "icon": "Proteobacteria"
    },
    "Discoba": {
        "common_name": "Discoba",
        "description": "A eukaryotic supergroup containing diverse flagellates including kinetoplastids, euglenids, and heteroloboseans.",
        "taxonomy": {"Domain": "Eukaryota", "Clade": "Discoba"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 500},
        "habitat": "Marine water column and sediments; some are parasites of marine animals.",
        "representative_species": [{"name": "Diplonema papillatum", "common_name": "Marine diplonemid (one of the most abundant eukaryotes)"}],
        "ecological_significance": "Diplonemids are now recognized as among the most abundant and diverse eukaryotes in the deep ocean.",
        "abundance_notes": "Diplonemids can dominate eukaryotic diversity in mesopelagic waters.",
        "icon": "Default"
    },
    "Elusimicrobiota": {
        "common_name": "Elusimicrobiota",
        "description": "Small, often intracellular bacteria found in insect guts and increasingly in marine sediments. Formerly candidate phylum Termite Group 1 (TG1).",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Elusimicrobiota"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 1000},
        "habitat": "Marine sediments and animal gut environments.",
        "representative_species": [{"name": "Elusimicrobium minutum", "common_name": "First cultured representative"}],
        "ecological_significance": "May play roles in nitrogen cycling through nitrogen fixation in host environments.",
        "abundance_notes": "Rare in free-living marine environments.",
        "icon": "Proteobacteria"
    },
    "Fibrobacterota": {
        "common_name": "Fibrobacterota",
        "description": "Bacteria specialized in cellulose degradation. Best known from ruminant guts but also found in marine herbivore-associated microbiomes.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Fibrobacterota"},
        "depth_range": {"min": 0, "max": 1000, "typical_min": 0, "typical_max": 200},
        "habitat": "Guts of marine herbivores (sea urchins, fish) and coastal sediments with plant debris.",
        "representative_species": [{"name": "Fibrobacter succinogenes", "common_name": "Cellulose degrader"}],
        "ecological_significance": "Degradation of plant-derived cellulose and other structural polysaccharides.",
        "abundance_notes": "Niche-specific; primarily associated with herbivorous marine animals.",
        "icon": "Proteobacteria"
    },
    "Fusobacteriota": {
        "common_name": "Fusobacteriota",
        "description": "Anaerobic, Gram-negative bacteria with elongated cell morphology. Found in animal microbiomes and marine environments.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Fusobacteriota"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 500},
        "habitat": "Guts and skin of marine animals (fish, mammals); also in marine sediments.",
        "representative_species": [{"name": "Cetobacterium somerae", "common_name": "Fish gut bacterium"}],
        "ecological_significance": "Important members of marine animal microbiomes; involved in fermentation and vitamin B12 production.",
        "abundance_notes": "Abundant in marine animal-associated samples; rare in free-living marine environments.",
        "icon": "Proteobacteria"
    },
    "Gemmatimonadota": {
        "common_name": "Gemmatimonadota",
        "description": "Bacteria known for photoheterotrophy — some members possess anoxygenic photosynthesis genes acquired by horizontal gene transfer.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Gemmatimonadota"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 500},
        "habitat": "Soil and freshwater primarily; occasionally found in marine coastal sediments.",
        "representative_species": [{"name": "Gemmatimonas phototrophica", "common_name": "Phototrophic Gemmatimonadota"}],
        "ecological_significance": "One of the few phyla outside Cyanobacteria and Proteobacteria capable of phototrophy.",
        "abundance_notes": "Rare in marine environments; more commonly soil-associated.",
        "icon": "Proteobacteria"
    },
    "Hadarchaeota": {
        "common_name": "Hadarchaeota",
        "description": "A recently proposed archaeal phylum (within the Asgard superphylum or TACK group) found in extreme deep-sea environments.",
        "taxonomy": {"Domain": "Archaea", "Phylum": "Hadarchaeota"},
        "depth_range": {"min": 2000, "max": 11000, "typical_min": 3000, "typical_max": 8000},
        "habitat": "Hadal zone sediments, deep-sea trenches, and ultra-deep subseafloor environments.",
        "representative_species": [],
        "ecological_significance": "Potentially involved in methane and alkane metabolism in the deepest marine environments.",
        "abundance_notes": "Extremely rare; detected only in the deepest marine sediment metagenomes.",
        "icon": "Novel"
    },
    "Halanaerobiaeota": {
        "common_name": "Halanaerobiaeota",
        "description": "Halophilic (salt-loving) anaerobic bacteria. Thrive in hypersaline environments.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Halanaerobiaeota"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 500},
        "habitat": "Hypersaline marine environments like brine pools, salt marshes, and deep-sea brines.",
        "representative_species": [{"name": "Halanaerobium praevalens", "common_name": "Halophilic anaerobe"}],
        "ecological_significance": "Fermentation and organic matter degradation in extreme saline environments.",
        "abundance_notes": "Locally dominant in hypersaline marine niches; absent from typical ocean water.",
        "icon": "Proteobacteria"
    },
    "Halobacterota": {
        "common_name": "Halobacterota",
        "description": "Archaea encompassing extreme halophiles, methanogens (Methanobacteria), and anaerobic methane oxidizers (ANME).",
        "taxonomy": {"Domain": "Archaea", "Phylum": "Halobacterota"},
        "depth_range": {"min": 0, "max": 11000, "typical_min": 500, "typical_max": 4000},
        "habitat": "Deep marine sediments (methanogens/ANME), cold seeps, and hypersaline surface environments.",
        "representative_species": [{"name": "ANME-1 archaeon", "common_name": "Anaerobic methane oxidizer"}, {"name": "Halobacterium salinarum", "common_name": "Extreme halophile"}],
        "ecological_significance": "ANME archaea perform anaerobic oxidation of methane (AOM) — a globally significant methane sink preventing greenhouse gas release.",
        "abundance_notes": "ANME archaea can be extremely abundant at methane seeps; halophiles dominate salt environments.",
        "icon": "Novel"
    },
    "Hydrogenedentes": {
        "common_name": "Hydrogenedentes",
        "description": "A candidate bacterial phylum (formerly NKB19) detected primarily in marine sediments. Predicted to be hydrogen-metabolizing.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Hydrogenedentes"},
        "depth_range": {"min": 500, "max": 6000, "typical_min": 1000, "typical_max": 4000},
        "habitat": "Deep marine sediments and subsurface environments.",
        "representative_species": [],
        "ecological_significance": "Predicted hydrogen oxidation; potential role in syntrophic consortia in the deep biosphere.",
        "abundance_notes": "Rare; known primarily from deep-sea sediment metagenomes.",
        "icon": "Proteobacteria"
    },
    "Hydrothermarchaeota": {
        "common_name": "Hydrothermarchaeota",
        "description": "Archaea discovered at deep-sea hydrothermal vents. Adapted to extreme temperature and chemical conditions.",
        "taxonomy": {"Domain": "Archaea", "Phylum": "Hydrothermarchaeota"},
        "depth_range": {"min": 1500, "max": 11000, "typical_min": 2000, "typical_max": 5000},
        "habitat": "Hydrothermal vent chimneys and surrounding sediments at mid-ocean ridges.",
        "representative_species": [],
        "ecological_significance": "Carbon monoxide oxidation and heterotrophic metabolism under extreme conditions.",
        "abundance_notes": "Niche-specific; localized to active hydrothermal vent systems.",
        "icon": "Novel"
    },
    "Incertae Sedis": {
        "common_name": "Unclassified / Uncertain Placement",
        "description": "Taxonomically unplaced organisms — sequences that do not fit confidently into any established phylum. This designation often represents novel or poorly-characterized lineages.",
        "taxonomy": {"Status": "Incertae Sedis (uncertain placement)"},
        "depth_range": {"min": 0, "max": 11000, "typical_min": 0, "typical_max": 11000},
        "habitat": "Variable — these organisms span the full range of marine habitats.",
        "representative_species": [],
        "ecological_significance": "Potentially novel lineages of high scientific interest requiring further genomic characterization.",
        "abundance_notes": "Variable; aggregates many rare or uncharacterized sequences.",
        "icon": "Novel"
    },
    "Latescibacterota": {
        "common_name": "Latescibacterota",
        "description": "A candidate bacterial phylum (formerly WS3) found in marine sediments. Predicted to degrade complex carbohydrates.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Latescibacterota"},
        "depth_range": {"min": 200, "max": 6000, "typical_min": 500, "typical_max": 3000},
        "habitat": "Marine and estuarine sediments, especially organic-rich coastal environments.",
        "representative_species": [],
        "ecological_significance": "Genomic evidence suggests roles in polysaccharide degradation and carbon cycling in sediments.",
        "abundance_notes": "Moderate abundance in marine sediments; one of the more common candidate phyla.",
        "icon": "Proteobacteria"
    },
    "Methylomirabilota": {
        "common_name": "Methylomirabilota",
        "description": "Bacteria capable of anaerobic methane oxidation coupled to nitrite reduction (NC10 group). A unique biogeochemical pathway.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Methylomirabilota"},
        "depth_range": {"min": 100, "max": 4000, "typical_min": 200, "typical_max": 2000},
        "habitat": "Marine and freshwater sediments, oxygen minimum zones.",
        "representative_species": [{"name": "Candidatus Methylomirabilis oxyfera", "common_name": "Nitrite-dependent methane oxidizer"}],
        "ecological_significance": "Couples methane oxidation with denitrification — links the carbon and nitrogen cycles in a unique way.",
        "abundance_notes": "Niche-specific; enriched in environments with both methane and nitrate/nitrite.",
        "icon": "Proteobacteria"
    },
    "Micrarchaeota": {
        "common_name": "Micrarchaeota",
        "description": "Ultra-small archaea within the DPANN superphylum. Predicted ecto-parasites or symbionts of other archaea.",
        "taxonomy": {"Domain": "Archaea", "Phylum": "Micrarchaeota"},
        "depth_range": {"min": 0, "max": 6000, "typical_min": 100, "typical_max": 2000},
        "habitat": "Acidic and marine environments; found associated with other archaeal hosts.",
        "representative_species": [{"name": "Candidatus Micrarchaeum acidiphilum", "common_name": "ARMAN-2 archaeon"}],
        "ecological_significance": "Symbionts/parasites that influence archaeal community dynamics.",
        "abundance_notes": "Rare; detected primarily through single-cell genomics and metagenomics.",
        "icon": "Novel"
    },
    "Myxococcota": {
        "common_name": "Myxococcota",
        "description": "Social bacteria famous for cooperative predation and complex multicellular fruiting body development. Recently elevated from Deltaproteobacteria.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Myxococcota"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 1000},
        "habitat": "Marine sediments and soils. Some marine myxobacteria produce bioactive secondary metabolites.",
        "representative_species": [{"name": "Myxococcus xanthus", "common_name": "Social predatory bacterium"}, {"name": "Haliangium ochraceum", "common_name": "Marine myxobacterium"}],
        "ecological_significance": "Predators of other bacteria; prolific producers of bioactive compounds with antibiotic potential.",
        "abundance_notes": "Moderate abundance in marine sediments.",
        "icon": "Proteobacteria"
    },
    "NB1-j": {
        "common_name": "NB1-j clade",
        "description": "An uncultured candidate bacterial lineage detected in marine environments. Named after the original clone library sequence.",
        "taxonomy": {"Domain": "Bacteria", "Clade": "NB1-j"},
        "depth_range": {"min": 0, "max": 6000, "typical_min": 200, "typical_max": 2000},
        "habitat": "Marine water column and sediments; frequently detected in deep-sea surveys.",
        "representative_species": [],
        "ecological_significance": "Functional role unknown; represents the vast uncharacterized microbial diversity of the oceans.",
        "abundance_notes": "Low to moderate abundance; part of the marine rare biosphere.",
        "icon": "Proteobacteria"
    },
    "Nanoarchaeota": {
        "common_name": "Nanoarchaeota",
        "description": "Among the smallest known cellular organisms. Obligate symbionts that attach to the surface of larger archaeal hosts (e.g., Ignicoccus).",
        "taxonomy": {"Domain": "Archaea", "Phylum": "Nanoarchaeota"},
        "depth_range": {"min": 1000, "max": 11000, "typical_min": 2000, "typical_max": 5000},
        "habitat": "Deep-sea hydrothermal vents, where they parasitize other thermophilic archaea.",
        "representative_species": [{"name": "Nanoarchaeum equitans", "common_name": "Riding nanobe"}],
        "ecological_significance": "Obligate ecto-parasites with one of the smallest known genomes (~490 kb). Important for understanding minimal cellular life.",
        "abundance_notes": "Rare; found only where their archaeal hosts exist.",
        "icon": "Novel"
    },
    "Nitrospinota": {
        "common_name": "Nitrospinota",
        "description": "Chemolithoautotrophic bacteria that oxidize nitrite to nitrate. Major contributors to marine nitrification.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Nitrospinota"},
        "depth_range": {"min": 50, "max": 6000, "typical_min": 200, "typical_max": 2000},
        "habitat": "Mesopelagic and bathypelagic water column, especially near the primary nitrite maximum.",
        "representative_species": [{"name": "Nitrospina gracilis", "common_name": "Marine nitrite oxidizer"}],
        "ecological_significance": "Dominant nitrite-oxidizing bacteria in the ocean — complete the second step of nitrification, essential for the global nitrogen cycle.",
        "abundance_notes": "Consistently present in the dark ocean; key functional group despite moderate cell numbers.",
        "icon": "Proteobacteria"
    },
    "Nitrospirota": {
        "common_name": "Nitrospirota",
        "description": "Bacteria capable of complete nitrification (comammox — converting ammonia directly to nitrate in a single organism).",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Nitrospirota"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 1000},
        "habitat": "Marine sediments, biofilms, and aquatic systems. Also found in deep-sea environments.",
        "representative_species": [{"name": "Nitrospira inopinata", "common_name": "Complete ammonia oxidizer (comammox)"}],
        "ecological_significance": "Discovery of comammox Nitrospira revolutionized understanding of the nitrogen cycle. They perform both steps of nitrification.",
        "abundance_notes": "Present in marine systems but more dominant in freshwater and engineered environments.",
        "icon": "Proteobacteria"
    },
    "Patescibacteria": {
        "common_name": "Patescibacteria (CPR)",
        "description": "The Candidate Phyla Radiation — a massive group of ultra-small bacteria with reduced genomes. Many are predicted symbionts or parasites.",
        "taxonomy": {"Domain": "Bacteria", "Superphylum": "Patescibacteria (CPR)"},
        "depth_range": {"min": 0, "max": 6000, "typical_min": 0, "typical_max": 2000},
        "habitat": "Groundwater, marine sediments, and the water column. Ubiquitous but often overlooked due to small size.",
        "representative_species": [{"name": "Candidatus Saccharimonas aalborgensis", "common_name": "TM7 bacterium"}],
        "ecological_significance": "Represent a huge fraction of bacterial diversity. Many are parasites of other bacteria, acting as population regulators.",
        "abundance_notes": "Can represent up to 15-25% of bacterial diversity in some environments by species count, though low in biomass.",
        "icon": "Proteobacteria"
    },
    "Spirochaetota": {
        "common_name": "Spirochaetota",
        "description": "Helically-shaped bacteria with unique motility via internal flagella (endoflagella). Includes free-living marine species.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Spirochaetota"},
        "depth_range": {"min": 0, "max": 6000, "typical_min": 0, "typical_max": 2000},
        "habitat": "Marine sediments, the guts of marine animals, and symbiotic associations with marine invertebrates.",
        "representative_species": [{"name": "Salinispira pacifica", "common_name": "Marine spirochete"}],
        "ecological_significance": "Cellulose and hemicellulose degradation in marine sediments; important symbionts in wood-boring bivalves.",
        "abundance_notes": "Moderate abundance in marine sediments; enriched in wood-fall and organic-rich environments.",
        "icon": "Proteobacteria"
    },
    "Sumerlaeota": {
        "common_name": "Sumerlaeota",
        "description": "A recently proposed candidate bacterial phylum detected in aquatic environments. Very little is known about its physiology.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Sumerlaeota"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 1000},
        "habitat": "Marine and freshwater environments; detected in deep-sea metagenomes.",
        "representative_species": [],
        "ecological_significance": "Functional role largely unknown; represents understudied microbial dark matter.",
        "abundance_notes": "Rare; part of the uncultured microbial majority.",
        "icon": "Proteobacteria"
    },
    "Sva0485": {
        "common_name": "Sva0485 clade",
        "description": "An uncultured marine bacterial lineage named after the original clone library from Svalbard Arctic sediments.",
        "taxonomy": {"Domain": "Bacteria", "Clade": "Sva0485"},
        "depth_range": {"min": 100, "max": 6000, "typical_min": 500, "typical_max": 3000},
        "habitat": "Arctic and deep marine sediments; cold-adapted lineage.",
        "representative_species": [],
        "ecological_significance": "Predicted roles in organic matter degradation in cold marine sediments.",
        "abundance_notes": "Moderate abundance in polar and deep-sea sediments.",
        "icon": "Proteobacteria"
    },
    "Synergistota": {
        "common_name": "Synergistota",
        "description": "Anaerobic bacteria that degrade amino acids in syntrophic partnerships with hydrogen-consuming organisms.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Synergistota"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 1000},
        "habitat": "Anaerobic marine sediments, animal guts, and organic-rich environments.",
        "representative_species": [{"name": "Aminomonas paucivorans", "common_name": "Amino acid-degrading synergist"}],
        "ecological_significance": "Amino acid fermentation and syntrophic hydrogen production in anoxic environments.",
        "abundance_notes": "Low abundance in marine systems; more common in engineered anaerobic digesters.",
        "icon": "Proteobacteria"
    },
    "Thermotogota": {
        "common_name": "Thermotogota",
        "description": "Hyperthermophilic bacteria enclosed in a distinctive outer sheath ('toga'). Among the deepest-branching bacterial lineages.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Thermotogota"},
        "depth_range": {"min": 1000, "max": 11000, "typical_min": 2000, "typical_max": 5000},
        "habitat": "Deep-sea hydrothermal vents, oil reservoirs, and hot springs.",
        "representative_species": [{"name": "Thermotoga maritima", "common_name": "Marine thermotogale"}],
        "ecological_significance": "Fermentation of complex carbohydrates at extreme temperatures. Important for biotechnology (thermostable enzymes).",
        "abundance_notes": "Restricted to high-temperature niches; locally abundant at hydrothermal sites.",
        "icon": "Proteobacteria"
    },
    "Verrucomicrobiota": {
        "common_name": "Verrucomicrobiota",
        "description": "Bacteria related to Planctomycetota, found in diverse environments. Some are important algal polysaccharide degraders in the ocean.",
        "taxonomy": {"Domain": "Bacteria", "Phylum": "Verrucomicrobiota"},
        "depth_range": {"min": 0, "max": 6000, "typical_min": 0, "typical_max": 1000},
        "habitat": "Marine water column, associated with algal blooms, and in marine sediments.",
        "representative_species": [{"name": "Coraliomargarita akajimensis", "common_name": "Marine verrucomicrobium"}],
        "ecological_significance": "Degradation of fucoidans and other algal polysaccharides; important during phytoplankton bloom decay.",
        "abundance_notes": "Can become abundant during and after algal blooms in coastal waters.",
        "icon": "Proteobacteria"
    }
}

# Apply enrichments
count = 0
for phylum, data in enriched.items():
    if phylum in kb:
        kb[phylum] = data
        count += 1

with open('phylum_knowledge_base.json', 'w') as f:
    json.dump(kb, f, indent=2)

print(f"Enriched {count} entries. Total KB entries: {len(kb)}")

# Verify no generic entries remain
generic_remaining = [k for k, v in kb.items() if 'active research' in v['description']]
if generic_remaining:
    print(f"WARNING: {len(generic_remaining)} generic entries remain: {generic_remaining}")
else:
    print("SUCCESS: All entries now have curated scientific data!")
