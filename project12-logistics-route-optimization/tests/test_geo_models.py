import unittest, math
from logistics_route_opt.models import Location, Vehicle, Order
from logistics_route_opt.geo import haversine_km, bearing_deg, centroid, distance_matrix, tour_distance, nearest, travel_minutes, manhattan_km
from logistics_route_opt.exceptions import ValidationError
A=Location("a",30.0,31.0); B=Location("b",30.1,31.1); C=Location("c",31.0,32.0)
class TestGeo(unittest.TestCase):
    def test_zero_distance(self): self.assertEqual(haversine_km(A,A),0)
    def test_positive(self): self.assertGreater(haversine_km(A,B),0)
    def test_symmetric(self): self.assertAlmostEqual(haversine_km(A,B),haversine_km(B,A))
    def test_known_scale(self): self.assertTrue(10<haversine_km(A,B)<20)
    def test_bearing_range(self): self.assertTrue(0<=bearing_deg(A,B)<360)
    def test_centroid(self):
        c=centroid([A,C]); self.assertAlmostEqual(c.lat,30.5); self.assertAlmostEqual(c.lon,31.5)
    def test_centroid_empty(self):
        with self.assertRaises(ValueError): centroid([])
    def test_matrix_shape(self):
        m=distance_matrix([A,B,C]); self.assertEqual(len(m),3); self.assertEqual(m[0][0],0)
    def test_tour(self): self.assertGreater(tour_distance(A,[B,C]),haversine_km(A,B))
    def test_tour_empty(self): self.assertEqual(tour_distance(A,[]),0)
    def test_nearest(self): self.assertEqual(nearest(A,[B,C]).id,"b")
    def test_travel_minutes(self): self.assertEqual(travel_minutes(40,40),60)
    def test_manhattan(self): self.assertGreater(manhattan_km(A,B),0)
class TestModels(unittest.TestCase):
    def test_bad_lat(self):
        with self.assertRaises(ValidationError): Location("x",91,0)
    def test_bad_lon(self):
        with self.assertRaises(ValidationError): Location("x",0,181)
    def test_empty_id(self):
        with self.assertRaises(ValidationError): Location("",0,0)
    def test_bad_capacity(self):
        with self.assertRaises(ValidationError): Vehicle("v",capacity=0)
    def test_bad_speed(self):
        with self.assertRaises(ValidationError): Vehicle("v",speed_kmh=0)
    def test_bad_window(self):
        with self.assertRaises(ValidationError): Order("o",A,window_start=600,window_end=500)
    def test_negative_demand(self):
        with self.assertRaises(ValidationError): Order("o",A,demand=-1)
if __name__=="__main__": unittest.main()
