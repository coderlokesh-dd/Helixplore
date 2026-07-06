import json
import joblib
import os

# Load the classes
try:
    le = joblib.load('label_encoder.pkl')
    classes = list(le.classes_)
except Exception as e:
    print(f"Error loading classes: {e}")
    classes = []

kb = {}

# We'll define a robust mapping for known marine microbial phyla
custom_data = {
    'Cyanobacteria': {
        "common_name": "Cyanobacteria",
        "description": "Photosynthetic bacteria that form the foundation of marine food webs. Includes abundant groups like Prochlorococcus and Synechococcus.",
        "taxonomy": {"Kingdom": "Bacteria", "Phylum": "Cyanobacteria"},
        "depth_range": {"min": 0, "max": 200, "typical_min": 0, "typical_max": 150},
        "habitat": "Epipelagic zone, globally distributed in sunlit surface waters.",
        "representative_species": [{"name": "Prochlorococcus marinus", "common_name": "Marine picocyanobacteria"}],
        "ecological_significance": "Primary producers responsible for a significant portion of global oxygen production and carbon fixation.",
        "abundance_notes": "Extremely abundant in oligotrophic oceans.",
        "icon": "Proteobacteria" # using bacteria icon
    },
    'Proteobacteria': {
        "common_name": "Proteobacteria",
        "description": "A major phylum of Gram-negative bacteria, encompassing extraordinary metabolic diversity (e.g., SAR11 clade, Roseobacter).",
        "taxonomy": {"Kingdom": "Bacteria", "Phylum": "Proteobacteria"},
        "depth_range": {"min": 0, "max": 11000, "typical_min": 0, "typical_max": 4000},
        "habitat": "Ubiquitous across all marine environments, from surface waters to deep-sea sediments and hydrothermal vents.",
        "representative_species": [{"name": "Pelagibacter ubique", "common_name": "SAR11 clade bacterium"}],
        "ecological_significance": "Crucial for nutrient cycling, including carbon, nitrogen, and sulfur cycles.",
        "abundance_notes": "Often the most abundant bacterial phylum in marine metagenomes (especially the SAR11 clade).",
        "icon": "Proteobacteria"
    },
    'Bacteroidota': {
        "common_name": "Bacteroidota",
        "description": "Bacteria known for degrading complex organic matter, such as algal polysaccharides.",
        "taxonomy": {"Kingdom": "Bacteria", "Phylum": "Bacteroidota"},
        "depth_range": {"min": 0, "max": 6000, "typical_min": 0, "typical_max": 2000},
        "habitat": "Common in coastal waters, associated with phytoplankton blooms and marine snow.",
        "representative_species": [{"name": "Polaribacter sp.", "common_name": "Marine Bacteroidetes"}],
        "ecological_significance": "Key players in the microbial loop, breaking down high-molecular-weight organic matter.",
        "abundance_notes": "Abundant during and after algal blooms.",
        "icon": "Proteobacteria"
    },
    'Actinobacteriota': {
        "common_name": "Actinobacteriota",
        "description": "Gram-positive bacteria found in diverse environments, often associated with secondary metabolite production.",
        "taxonomy": {"Kingdom": "Bacteria", "Phylum": "Actinobacteriota"},
        "depth_range": {"min": 0, "max": 10000, "typical_min": 0, "typical_max": 3000},
        "habitat": "Marine sediments and water column, though often more prevalent in terrestrial/freshwater systems.",
        "representative_species": [{"name": "Salinispora tropica", "common_name": "Marine Actinomycete"}],
        "ecological_significance": "Important for the degradation of recalcitrant organic matter and as a source of novel antibiotics.",
        "abundance_notes": "Present but generally less dominant than Proteobacteria in the open ocean.",
        "icon": "Proteobacteria"
    },
    'Firmicutes': {
        "common_name": "Firmicutes",
        "description": "Gram-positive bacteria, many of which can form endospores to survive extreme conditions.",
        "taxonomy": {"Kingdom": "Bacteria", "Phylum": "Firmicutes"},
        "depth_range": {"min": 0, "max": 11000, "typical_min": 1000, "typical_max": 6000},
        "habitat": "Deep-sea sediments, hydrothermal vents, and the guts of marine animals.",
        "representative_species": [{"name": "Bacillus subtilis", "common_name": "Hay bacillus (marine strains)"}],
        "ecological_significance": "Involved in carbon cycling in deep sea environments and symbiotic relationships.",
        "abundance_notes": "Variable, often enriched in specific niches like animal microbiomes.",
        "icon": "Proteobacteria"
    },
    'Chloroflexi': {
        "common_name": "Chloroflexi",
        "description": "A diverse group including aerobic thermophiles, anoxygenic phototrophs, and deep-sea benthic organisms.",
        "taxonomy": {"Kingdom": "Bacteria", "Phylum": "Chloroflexi"},
        "depth_range": {"min": 200, "max": 11000, "typical_min": 1000, "typical_max": 5000},
        "habitat": "Common in deep marine sediments and the mesopelagic/bathypelagic water column (e.g., SAR202 clade).",
        "representative_species": [{"name": "SAR202 clade bacterium", "common_name": "SAR202"}],
        "ecological_significance": "Implicated in the degradation of recalcitrant dissolved organic matter in the deep ocean.",
        "abundance_notes": "Can be highly abundant in the dark ocean.",
        "icon": "Proteobacteria"
    },
    'Planctomycetota': {
        "common_name": "Planctomycetota",
        "description": "Bacteria with complex intracellular compartmentalization. Many are capable of anaerobic ammonium oxidation (anammox).",
        "taxonomy": {"Kingdom": "Bacteria", "Phylum": "Planctomycetota"},
        "depth_range": {"min": 50, "max": 6000, "typical_min": 200, "typical_max": 2000},
        "habitat": "Oxygen minimum zones (OMZs), marine snow, and sediments.",
        "representative_species": [{"name": "Candidatus Scalindua", "common_name": "Anammox bacterium"}],
        "ecological_significance": "Crucial role in the marine nitrogen cycle, responsible for significant nitrogen loss in OMZs.",
        "abundance_notes": "Highly enriched in hypoxic and anoxic marine environments.",
        "icon": "Proteobacteria"
    },
    'Marinimicrobia (SAR406 clade)': {
        "common_name": "Marinimicrobia",
        "description": "An uncultured phylum of bacteria widely distributed in the oceans, originally designated as the SAR406 clade.",
        "taxonomy": {"Kingdom": "Bacteria", "Phylum": "Marinimicrobia"},
        "depth_range": {"min": 100, "max": 6000, "typical_min": 500, "typical_max": 3000},
        "habitat": "Prevalent in oxygen minimum zones and the deep dark ocean.",
        "representative_species": [{"name": "SAR406 clade bacterium", "common_name": "SAR406"}],
        "ecological_significance": "Involved in complex biogeochemical cycling, potentially coupling carbon and nitrogen cycles in low-oxygen waters.",
        "abundance_notes": "Can be quite abundant in the mesopelagic and bathypelagic zones.",
        "icon": "Proteobacteria"
    },
    'SAR324 clade(Marine group B)': {
        "common_name": "SAR324 clade",
        "description": "A group of versatile bacteria found in diverse environments, from surface waters to deep-sea hydrothermal vents.",
        "taxonomy": {"Kingdom": "Bacteria", "Phylum": "SAR324 clade"},
        "depth_range": {"min": 0, "max": 6000, "typical_min": 500, "typical_max": 4000},
        "habitat": "Mesopelagic to bathypelagic zones, often associated with sinking particles.",
        "representative_species": [{"name": "SAR324 clade bacterium", "common_name": "SAR324"}],
        "ecological_significance": "Metabolically flexible, capable of lithotrophy (e.g., sulfur oxidation) and heterotrophy, linking carbon and sulfur cycles.",
        "abundance_notes": "Widespread but typically at moderate abundance.",
        "icon": "Proteobacteria"
    },
    'Euryarchaeota': {
        "common_name": "Euryarchaeota",
        "description": "A diverse phylum of Archaea, including methanogens, halophiles, and abundant marine groups (e.g., Marine Group II).",
        "taxonomy": {"Kingdom": "Archaea", "Phylum": "Euryarchaeota"},
        "depth_range": {"min": 0, "max": 11000, "typical_min": 0, "typical_max": 4000},
        "habitat": "Surface waters (MGII) to deep-sea sediments and hydrothermal vents (methanogens).",
        "representative_species": [{"name": "Marine Group II archaeon", "common_name": "MGII Archaea"}],
        "ecological_significance": "Important for protein degradation in surface waters and methane cycling in sediments.",
        "abundance_notes": "MGII can represent a significant fraction of the microbial community in surface oceans.",
        "icon": "Novel" # Using Novel icon for Archaea for now, can be updated
    },
    'Crenarchaeota': {
        "common_name": "Crenarchaeota",
        "description": "A phylum of Archaea originally known as thermophiles, but encompassing the abundant Marine Group I (Thaumarchaeota).",
        "taxonomy": {"Kingdom": "Archaea", "Phylum": "Crenarchaeota"},
        "depth_range": {"min": 50, "max": 11000, "typical_min": 200, "typical_max": 5000},
        "habitat": "Mesopelagic and bathypelagic zones.",
        "representative_species": [{"name": "Nitrosopumilus maritimus", "common_name": "Ammonia-oxidizing archaeon"}],
        "ecological_significance": "Major players in the global nitrogen cycle (ammonia oxidation) and carbon fixation in the dark ocean.",
        "abundance_notes": "Extremely abundant in the deep ocean, often outnumbering bacteria.",
        "icon": "Novel"
    },
    'Thermoplasmatota': {
        "common_name": "Thermoplasmatota",
        "description": "A phylum of Archaea often lacking a cell wall, including some marine groups.",
        "taxonomy": {"Kingdom": "Archaea", "Phylum": "Thermoplasmatota"},
        "depth_range": {"min": 0, "max": 6000, "typical_min": 100, "typical_max": 2000},
        "habitat": "Various marine environments, including oxygen minimum zones.",
        "representative_species": [{"name": "Marine Group III archaeon", "common_name": "MGIII Archaea"}],
        "ecological_significance": "Role is still being elucidated, but likely involved in complex organic matter degradation.",
        "abundance_notes": "Generally less abundant than Euryarchaeota and Crenarchaeota in the water column.",
        "icon": "Novel"
    },
    'SAR': {
        "common_name": "SAR supergroup",
        "description": "A major eukaryotic clade comprising Stramenopiles, Alveolates, and Rhizaria. Includes diatoms, dinoflagellates, and radiolarians.",
        "taxonomy": {"Domain": "Eukaryota", "Clade": "SAR"},
        "depth_range": {"min": 0, "max": 10000, "typical_min": 0, "typical_max": 500},
        "habitat": "Sunlit surface waters (phytoplankton) to deep sea (benthic foraminifera).",
        "representative_species": [{"name": "Thalassiosira pseudonana", "common_name": "Marine diatom"}],
        "ecological_significance": "Massive contribution to primary production (diatoms), marine food webs, and carbon export (silica/calcite tests).",
        "abundance_notes": "Dominant eukaryotic microorganisms in most marine environments.",
        "icon": "Default" # Use generic for eukaryotes
    },
    'Excavata': {
        "common_name": "Excavata",
        "description": "A major eukaryotic supergroup consisting of various flagellate protozoa.",
        "taxonomy": {"Domain": "Eukaryota", "Clade": "Excavata"},
        "depth_range": {"min": 0, "max": 4000, "typical_min": 0, "typical_max": 200},
        "habitat": "Marine water column and sediments.",
        "representative_species": [{"name": "Euglena gracilis", "common_name": "Euglenid"}],
        "ecological_significance": "Function as heterotrophic grazers or mixotrophs in microbial food webs.",
        "abundance_notes": "Common components of the marine microzooplankton.",
        "icon": "Default"
    },
    'Archaeplastida': {
        "common_name": "Archaeplastida",
        "description": "Eukaryotic group comprising red algae (Rhodophyta), green algae, and land plants.",
        "taxonomy": {"Domain": "Eukaryota", "Clade": "Archaeplastida"},
        "depth_range": {"min": 0, "max": 200, "typical_min": 0, "typical_max": 50},
        "habitat": "Coastal environments, coral reefs, and sunlit surface waters (e.g., prasinophytes).",
        "representative_species": [{"name": "Ostreococcus tauri", "common_name": "Pico-green alga"}],
        "ecological_significance": "Important marine primary producers, especially in coastal ecosystems and as part of the picophytoplankton.",
        "abundance_notes": "Locally dominant in coastal areas and key members of the picophytoplankton globally.",
        "icon": "Default"
    },
    'Haptophyta': {
        "common_name": "Haptophyta",
        "description": "Marine phytoplankton, many of which produce calcareous plates (coccolithophores).",
        "taxonomy": {"Domain": "Eukaryota", "Clade": "Haptophyta"},
        "depth_range": {"min": 0, "max": 200, "typical_min": 0, "typical_max": 100},
        "habitat": "Epipelagic zone, known for forming massive blooms visible from space.",
        "representative_species": [{"name": "Emiliania huxleyi", "common_name": "Coccolithophore"}],
        "ecological_significance": "Crucial for the biological carbon pump and marine calcification.",
        "abundance_notes": "Widespread and can form massive, highly abundant blooms.",
        "icon": "Default"
    }
}


for c in classes:
    if c in custom_data:
        kb[c] = custom_data[c]
    else:
        # Generate generic but scientifically plausible fallback for other mostly bacterial/archaeal phyla
        is_archaea = 'archae' in c.lower()
        domain = 'Archaea' if is_archaea else 'Bacteria'
        icon = 'Novel' if is_archaea else 'Proteobacteria'
        
        # Check if it might be eukaryotic based on some common suffixes or known groups
        if c in ['Amorphea', 'Cryptophyceae', 'Discoba']:
            domain = 'Eukaryota'
            icon = 'Default'

        kb[c] = {
            "common_name": c,
            "description": f"A taxonomic group within the domain {domain} detected in marine eDNA surveys. Functional roles and distribution are subjects of active research.",
            "taxonomy": {"Domain": domain, "Phylum": c},
            "depth_range": {"min": 0, "max": 11000, "typical_min": 50, "typical_max": 2000},
            "habitat": "Marine environments, distribution varies by specific lineage.",
            "representative_species": [],
            "ecological_significance": "Contributes to microbial diversity and biogeochemical cycling.",
            "abundance_notes": "Typically represents a minor fraction of the total microbial community, or is localized to specific niches.",
            "icon": icon
        }

with open('phylum_knowledge_base.json', 'w') as f:
    json.dump(kb, f, indent=2)

print(f"Generated knowledge base with {len(kb)} entries.")
