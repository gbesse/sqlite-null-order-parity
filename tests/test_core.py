import unittest
from sqlite_null_order_parity import run
fixture = {'scores': [None, 4, 0, None]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'default_ids': [0, 3, 2, 1], 'nulls_last_ids': [2, 1, 0, 3], 'different': True})
    
    def test_equal_non_null_values_keep_secondary_order(self):
        self.assertEqual(run({"scores":[3,3]})["nulls_last_ids"],[0,1])
