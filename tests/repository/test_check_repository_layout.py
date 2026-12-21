import unittest
from check_repository_layout import ROOT_FILES, ROOT_DIRS, REQUIRED, CATEGORIES, validate_paths
class LayoutTests(unittest.TestCase):
 def test_root_counts(self):
  self.assertEqual(len(ROOT_FILES),3); self.assertEqual(len(ROOT_DIRS),11)
 def test_repository_agent_paths_are_required(self):
  self.assertIn("brain/operations/AI_AGENT_MASTER_PROMPT.md", REQUIRED)
  self.assertIn("brain/operations/AI_AGENT_SESSION_STATE.md", REQUIRED)
 def test_valid_fixture(self):
  paths=set(ROOT_FILES)|REQUIRED|{d+"/README.md" for d in ROOT_DIRS}|{d+"/README.md" for d in CATEGORIES}
  self.assertEqual(validate_paths(paths),[])
 def test_unexpected_root(self):
  paths=set(ROOT_FILES)|REQUIRED|{d+"/README.md" for d in ROOT_DIRS}; paths.add("STRAY.md")
  self.assertTrue(any("Unexpected root files" in x for x in validate_paths(paths)))
if __name__=="__main__": unittest.main()
