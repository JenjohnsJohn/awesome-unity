import unittest,app
class Tests(unittest.TestCase):
    def test_movement(self):
        self.assertAlmostEqual(app.move_towards(0,10,3,0.5),1.5)
        self.assertEqual(app.move_towards(9,10,3,0.5),10)
        self.assertEqual(app.move_towards(5,0,2,1),3)
if __name__=="__main__":unittest.main()
