import json

class PhylumKnowledgeBase:
    def __init__(self, filepath='phylum_knowledge_base.json'):
        try:
            with open(filepath, 'r') as f:
                self._data = json.load(f)
        except Exception as e:
            print(f"Failed to load KB: {e}")
            self._data = {}
            
        self._default = {
            "common_name": "Unknown Group",
            "description": "No information available for this taxonomic group.",
            "taxonomy": {},
            "depth_range": {"min": 0, "max": 11000, "typical_min": 0, "typical_max": 11000},
            "habitat": "Unknown",
            "representative_species": [],
            "ecological_significance": "Requires further study.",
            "abundance_notes": "No data available.",
            "icon": "Default"
        }

    def get(self, phylum_name):
        return self._data.get(phylum_name, self._default)

    def enrich_result(self, result):
        """Takes a raw prediction result dict and enriches it with knowledge base data."""
        info = self.get(result.get('phylum'))
        result['kb'] = info
        return result
