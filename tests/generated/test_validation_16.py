"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_06401(self):
        value = "x" * 6401
        self.assertEqual(bounded_text(value, 6401), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6400)

    def test_boundary_06402(self):
        value = "x" * 6402
        self.assertEqual(bounded_text(value, 6402), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6401)

    def test_boundary_06403(self):
        value = "x" * 6403
        self.assertEqual(bounded_text(value, 6403), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6402)

    def test_boundary_06404(self):
        value = "x" * 6404
        self.assertEqual(bounded_text(value, 6404), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6403)

    def test_boundary_06405(self):
        value = "x" * 6405
        self.assertEqual(bounded_text(value, 6405), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6404)

    def test_boundary_06406(self):
        value = "x" * 6406
        self.assertEqual(bounded_text(value, 6406), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6405)

    def test_boundary_06407(self):
        value = "x" * 6407
        self.assertEqual(bounded_text(value, 6407), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6406)

    def test_boundary_06408(self):
        value = "x" * 6408
        self.assertEqual(bounded_text(value, 6408), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6407)

    def test_boundary_06409(self):
        value = "x" * 6409
        self.assertEqual(bounded_text(value, 6409), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6408)

    def test_boundary_06410(self):
        value = "x" * 6410
        self.assertEqual(bounded_text(value, 6410), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6409)

    def test_boundary_06411(self):
        value = "x" * 6411
        self.assertEqual(bounded_text(value, 6411), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6410)

    def test_boundary_06412(self):
        value = "x" * 6412
        self.assertEqual(bounded_text(value, 6412), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6411)

    def test_boundary_06413(self):
        value = "x" * 6413
        self.assertEqual(bounded_text(value, 6413), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6412)

    def test_boundary_06414(self):
        value = "x" * 6414
        self.assertEqual(bounded_text(value, 6414), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6413)

    def test_boundary_06415(self):
        value = "x" * 6415
        self.assertEqual(bounded_text(value, 6415), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6414)

    def test_boundary_06416(self):
        value = "x" * 6416
        self.assertEqual(bounded_text(value, 6416), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6415)

    def test_boundary_06417(self):
        value = "x" * 6417
        self.assertEqual(bounded_text(value, 6417), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6416)

    def test_boundary_06418(self):
        value = "x" * 6418
        self.assertEqual(bounded_text(value, 6418), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6417)

    def test_boundary_06419(self):
        value = "x" * 6419
        self.assertEqual(bounded_text(value, 6419), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6418)

    def test_boundary_06420(self):
        value = "x" * 6420
        self.assertEqual(bounded_text(value, 6420), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6419)

    def test_boundary_06421(self):
        value = "x" * 6421
        self.assertEqual(bounded_text(value, 6421), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6420)

    def test_boundary_06422(self):
        value = "x" * 6422
        self.assertEqual(bounded_text(value, 6422), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6421)

    def test_boundary_06423(self):
        value = "x" * 6423
        self.assertEqual(bounded_text(value, 6423), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6422)

    def test_boundary_06424(self):
        value = "x" * 6424
        self.assertEqual(bounded_text(value, 6424), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6423)

    def test_boundary_06425(self):
        value = "x" * 6425
        self.assertEqual(bounded_text(value, 6425), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6424)

    def test_boundary_06426(self):
        value = "x" * 6426
        self.assertEqual(bounded_text(value, 6426), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6425)

    def test_boundary_06427(self):
        value = "x" * 6427
        self.assertEqual(bounded_text(value, 6427), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6426)

    def test_boundary_06428(self):
        value = "x" * 6428
        self.assertEqual(bounded_text(value, 6428), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6427)

    def test_boundary_06429(self):
        value = "x" * 6429
        self.assertEqual(bounded_text(value, 6429), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6428)

    def test_boundary_06430(self):
        value = "x" * 6430
        self.assertEqual(bounded_text(value, 6430), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6429)

    def test_boundary_06431(self):
        value = "x" * 6431
        self.assertEqual(bounded_text(value, 6431), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6430)

    def test_boundary_06432(self):
        value = "x" * 6432
        self.assertEqual(bounded_text(value, 6432), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6431)

    def test_boundary_06433(self):
        value = "x" * 6433
        self.assertEqual(bounded_text(value, 6433), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6432)

    def test_boundary_06434(self):
        value = "x" * 6434
        self.assertEqual(bounded_text(value, 6434), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6433)

    def test_boundary_06435(self):
        value = "x" * 6435
        self.assertEqual(bounded_text(value, 6435), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6434)

    def test_boundary_06436(self):
        value = "x" * 6436
        self.assertEqual(bounded_text(value, 6436), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6435)

    def test_boundary_06437(self):
        value = "x" * 6437
        self.assertEqual(bounded_text(value, 6437), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6436)

    def test_boundary_06438(self):
        value = "x" * 6438
        self.assertEqual(bounded_text(value, 6438), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6437)

    def test_boundary_06439(self):
        value = "x" * 6439
        self.assertEqual(bounded_text(value, 6439), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6438)

    def test_boundary_06440(self):
        value = "x" * 6440
        self.assertEqual(bounded_text(value, 6440), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6439)

    def test_boundary_06441(self):
        value = "x" * 6441
        self.assertEqual(bounded_text(value, 6441), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6440)

    def test_boundary_06442(self):
        value = "x" * 6442
        self.assertEqual(bounded_text(value, 6442), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6441)

    def test_boundary_06443(self):
        value = "x" * 6443
        self.assertEqual(bounded_text(value, 6443), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6442)

    def test_boundary_06444(self):
        value = "x" * 6444
        self.assertEqual(bounded_text(value, 6444), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6443)

    def test_boundary_06445(self):
        value = "x" * 6445
        self.assertEqual(bounded_text(value, 6445), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6444)

    def test_boundary_06446(self):
        value = "x" * 6446
        self.assertEqual(bounded_text(value, 6446), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6445)

    def test_boundary_06447(self):
        value = "x" * 6447
        self.assertEqual(bounded_text(value, 6447), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6446)

    def test_boundary_06448(self):
        value = "x" * 6448
        self.assertEqual(bounded_text(value, 6448), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6447)

    def test_boundary_06449(self):
        value = "x" * 6449
        self.assertEqual(bounded_text(value, 6449), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6448)

    def test_boundary_06450(self):
        value = "x" * 6450
        self.assertEqual(bounded_text(value, 6450), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6449)

    def test_boundary_06451(self):
        value = "x" * 6451
        self.assertEqual(bounded_text(value, 6451), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6450)

    def test_boundary_06452(self):
        value = "x" * 6452
        self.assertEqual(bounded_text(value, 6452), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6451)

    def test_boundary_06453(self):
        value = "x" * 6453
        self.assertEqual(bounded_text(value, 6453), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6452)

    def test_boundary_06454(self):
        value = "x" * 6454
        self.assertEqual(bounded_text(value, 6454), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6453)

    def test_boundary_06455(self):
        value = "x" * 6455
        self.assertEqual(bounded_text(value, 6455), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6454)

    def test_boundary_06456(self):
        value = "x" * 6456
        self.assertEqual(bounded_text(value, 6456), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6455)

    def test_boundary_06457(self):
        value = "x" * 6457
        self.assertEqual(bounded_text(value, 6457), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6456)

    def test_boundary_06458(self):
        value = "x" * 6458
        self.assertEqual(bounded_text(value, 6458), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6457)

    def test_boundary_06459(self):
        value = "x" * 6459
        self.assertEqual(bounded_text(value, 6459), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6458)

    def test_boundary_06460(self):
        value = "x" * 6460
        self.assertEqual(bounded_text(value, 6460), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6459)

    def test_boundary_06461(self):
        value = "x" * 6461
        self.assertEqual(bounded_text(value, 6461), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6460)

    def test_boundary_06462(self):
        value = "x" * 6462
        self.assertEqual(bounded_text(value, 6462), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6461)

    def test_boundary_06463(self):
        value = "x" * 6463
        self.assertEqual(bounded_text(value, 6463), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6462)

    def test_boundary_06464(self):
        value = "x" * 6464
        self.assertEqual(bounded_text(value, 6464), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6463)

    def test_boundary_06465(self):
        value = "x" * 6465
        self.assertEqual(bounded_text(value, 6465), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6464)

    def test_boundary_06466(self):
        value = "x" * 6466
        self.assertEqual(bounded_text(value, 6466), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6465)

    def test_boundary_06467(self):
        value = "x" * 6467
        self.assertEqual(bounded_text(value, 6467), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6466)

    def test_boundary_06468(self):
        value = "x" * 6468
        self.assertEqual(bounded_text(value, 6468), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6467)

    def test_boundary_06469(self):
        value = "x" * 6469
        self.assertEqual(bounded_text(value, 6469), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6468)

    def test_boundary_06470(self):
        value = "x" * 6470
        self.assertEqual(bounded_text(value, 6470), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6469)

    def test_boundary_06471(self):
        value = "x" * 6471
        self.assertEqual(bounded_text(value, 6471), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6470)

    def test_boundary_06472(self):
        value = "x" * 6472
        self.assertEqual(bounded_text(value, 6472), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6471)

    def test_boundary_06473(self):
        value = "x" * 6473
        self.assertEqual(bounded_text(value, 6473), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6472)

    def test_boundary_06474(self):
        value = "x" * 6474
        self.assertEqual(bounded_text(value, 6474), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6473)

    def test_boundary_06475(self):
        value = "x" * 6475
        self.assertEqual(bounded_text(value, 6475), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6474)

    def test_boundary_06476(self):
        value = "x" * 6476
        self.assertEqual(bounded_text(value, 6476), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6475)

    def test_boundary_06477(self):
        value = "x" * 6477
        self.assertEqual(bounded_text(value, 6477), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6476)

    def test_boundary_06478(self):
        value = "x" * 6478
        self.assertEqual(bounded_text(value, 6478), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6477)

    def test_boundary_06479(self):
        value = "x" * 6479
        self.assertEqual(bounded_text(value, 6479), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6478)

    def test_boundary_06480(self):
        value = "x" * 6480
        self.assertEqual(bounded_text(value, 6480), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6479)

    def test_boundary_06481(self):
        value = "x" * 6481
        self.assertEqual(bounded_text(value, 6481), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6480)

    def test_boundary_06482(self):
        value = "x" * 6482
        self.assertEqual(bounded_text(value, 6482), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6481)

    def test_boundary_06483(self):
        value = "x" * 6483
        self.assertEqual(bounded_text(value, 6483), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6482)

    def test_boundary_06484(self):
        value = "x" * 6484
        self.assertEqual(bounded_text(value, 6484), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6483)

    def test_boundary_06485(self):
        value = "x" * 6485
        self.assertEqual(bounded_text(value, 6485), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6484)

    def test_boundary_06486(self):
        value = "x" * 6486
        self.assertEqual(bounded_text(value, 6486), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6485)

    def test_boundary_06487(self):
        value = "x" * 6487
        self.assertEqual(bounded_text(value, 6487), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6486)

    def test_boundary_06488(self):
        value = "x" * 6488
        self.assertEqual(bounded_text(value, 6488), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6487)

    def test_boundary_06489(self):
        value = "x" * 6489
        self.assertEqual(bounded_text(value, 6489), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6488)

    def test_boundary_06490(self):
        value = "x" * 6490
        self.assertEqual(bounded_text(value, 6490), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6489)

    def test_boundary_06491(self):
        value = "x" * 6491
        self.assertEqual(bounded_text(value, 6491), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6490)

    def test_boundary_06492(self):
        value = "x" * 6492
        self.assertEqual(bounded_text(value, 6492), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6491)

    def test_boundary_06493(self):
        value = "x" * 6493
        self.assertEqual(bounded_text(value, 6493), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6492)

    def test_boundary_06494(self):
        value = "x" * 6494
        self.assertEqual(bounded_text(value, 6494), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6493)

    def test_boundary_06495(self):
        value = "x" * 6495
        self.assertEqual(bounded_text(value, 6495), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6494)

    def test_boundary_06496(self):
        value = "x" * 6496
        self.assertEqual(bounded_text(value, 6496), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6495)

    def test_boundary_06497(self):
        value = "x" * 6497
        self.assertEqual(bounded_text(value, 6497), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6496)

    def test_boundary_06498(self):
        value = "x" * 6498
        self.assertEqual(bounded_text(value, 6498), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6497)

    def test_boundary_06499(self):
        value = "x" * 6499
        self.assertEqual(bounded_text(value, 6499), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6498)

    def test_boundary_06500(self):
        value = "x" * 6500
        self.assertEqual(bounded_text(value, 6500), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6499)

    def test_boundary_06501(self):
        value = "x" * 6501
        self.assertEqual(bounded_text(value, 6501), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6500)

    def test_boundary_06502(self):
        value = "x" * 6502
        self.assertEqual(bounded_text(value, 6502), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6501)

    def test_boundary_06503(self):
        value = "x" * 6503
        self.assertEqual(bounded_text(value, 6503), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6502)

    def test_boundary_06504(self):
        value = "x" * 6504
        self.assertEqual(bounded_text(value, 6504), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6503)

    def test_boundary_06505(self):
        value = "x" * 6505
        self.assertEqual(bounded_text(value, 6505), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6504)

    def test_boundary_06506(self):
        value = "x" * 6506
        self.assertEqual(bounded_text(value, 6506), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6505)

    def test_boundary_06507(self):
        value = "x" * 6507
        self.assertEqual(bounded_text(value, 6507), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6506)

    def test_boundary_06508(self):
        value = "x" * 6508
        self.assertEqual(bounded_text(value, 6508), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6507)

    def test_boundary_06509(self):
        value = "x" * 6509
        self.assertEqual(bounded_text(value, 6509), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6508)

    def test_boundary_06510(self):
        value = "x" * 6510
        self.assertEqual(bounded_text(value, 6510), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6509)

    def test_boundary_06511(self):
        value = "x" * 6511
        self.assertEqual(bounded_text(value, 6511), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6510)

    def test_boundary_06512(self):
        value = "x" * 6512
        self.assertEqual(bounded_text(value, 6512), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6511)

    def test_boundary_06513(self):
        value = "x" * 6513
        self.assertEqual(bounded_text(value, 6513), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6512)

    def test_boundary_06514(self):
        value = "x" * 6514
        self.assertEqual(bounded_text(value, 6514), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6513)

    def test_boundary_06515(self):
        value = "x" * 6515
        self.assertEqual(bounded_text(value, 6515), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6514)

    def test_boundary_06516(self):
        value = "x" * 6516
        self.assertEqual(bounded_text(value, 6516), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6515)

    def test_boundary_06517(self):
        value = "x" * 6517
        self.assertEqual(bounded_text(value, 6517), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6516)

    def test_boundary_06518(self):
        value = "x" * 6518
        self.assertEqual(bounded_text(value, 6518), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6517)

    def test_boundary_06519(self):
        value = "x" * 6519
        self.assertEqual(bounded_text(value, 6519), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6518)

    def test_boundary_06520(self):
        value = "x" * 6520
        self.assertEqual(bounded_text(value, 6520), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6519)

    def test_boundary_06521(self):
        value = "x" * 6521
        self.assertEqual(bounded_text(value, 6521), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6520)

    def test_boundary_06522(self):
        value = "x" * 6522
        self.assertEqual(bounded_text(value, 6522), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6521)

    def test_boundary_06523(self):
        value = "x" * 6523
        self.assertEqual(bounded_text(value, 6523), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6522)

    def test_boundary_06524(self):
        value = "x" * 6524
        self.assertEqual(bounded_text(value, 6524), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6523)

    def test_boundary_06525(self):
        value = "x" * 6525
        self.assertEqual(bounded_text(value, 6525), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6524)

    def test_boundary_06526(self):
        value = "x" * 6526
        self.assertEqual(bounded_text(value, 6526), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6525)

    def test_boundary_06527(self):
        value = "x" * 6527
        self.assertEqual(bounded_text(value, 6527), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6526)

    def test_boundary_06528(self):
        value = "x" * 6528
        self.assertEqual(bounded_text(value, 6528), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6527)

    def test_boundary_06529(self):
        value = "x" * 6529
        self.assertEqual(bounded_text(value, 6529), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6528)

    def test_boundary_06530(self):
        value = "x" * 6530
        self.assertEqual(bounded_text(value, 6530), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6529)

    def test_boundary_06531(self):
        value = "x" * 6531
        self.assertEqual(bounded_text(value, 6531), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6530)

    def test_boundary_06532(self):
        value = "x" * 6532
        self.assertEqual(bounded_text(value, 6532), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6531)

    def test_boundary_06533(self):
        value = "x" * 6533
        self.assertEqual(bounded_text(value, 6533), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6532)

    def test_boundary_06534(self):
        value = "x" * 6534
        self.assertEqual(bounded_text(value, 6534), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6533)

    def test_boundary_06535(self):
        value = "x" * 6535
        self.assertEqual(bounded_text(value, 6535), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6534)

    def test_boundary_06536(self):
        value = "x" * 6536
        self.assertEqual(bounded_text(value, 6536), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6535)

    def test_boundary_06537(self):
        value = "x" * 6537
        self.assertEqual(bounded_text(value, 6537), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6536)

    def test_boundary_06538(self):
        value = "x" * 6538
        self.assertEqual(bounded_text(value, 6538), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6537)

    def test_boundary_06539(self):
        value = "x" * 6539
        self.assertEqual(bounded_text(value, 6539), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6538)

    def test_boundary_06540(self):
        value = "x" * 6540
        self.assertEqual(bounded_text(value, 6540), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6539)

    def test_boundary_06541(self):
        value = "x" * 6541
        self.assertEqual(bounded_text(value, 6541), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6540)

    def test_boundary_06542(self):
        value = "x" * 6542
        self.assertEqual(bounded_text(value, 6542), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6541)

    def test_boundary_06543(self):
        value = "x" * 6543
        self.assertEqual(bounded_text(value, 6543), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6542)

    def test_boundary_06544(self):
        value = "x" * 6544
        self.assertEqual(bounded_text(value, 6544), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6543)

    def test_boundary_06545(self):
        value = "x" * 6545
        self.assertEqual(bounded_text(value, 6545), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6544)

    def test_boundary_06546(self):
        value = "x" * 6546
        self.assertEqual(bounded_text(value, 6546), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6545)

    def test_boundary_06547(self):
        value = "x" * 6547
        self.assertEqual(bounded_text(value, 6547), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6546)

    def test_boundary_06548(self):
        value = "x" * 6548
        self.assertEqual(bounded_text(value, 6548), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6547)

    def test_boundary_06549(self):
        value = "x" * 6549
        self.assertEqual(bounded_text(value, 6549), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6548)

    def test_boundary_06550(self):
        value = "x" * 6550
        self.assertEqual(bounded_text(value, 6550), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6549)

    def test_boundary_06551(self):
        value = "x" * 6551
        self.assertEqual(bounded_text(value, 6551), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6550)

    def test_boundary_06552(self):
        value = "x" * 6552
        self.assertEqual(bounded_text(value, 6552), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6551)

    def test_boundary_06553(self):
        value = "x" * 6553
        self.assertEqual(bounded_text(value, 6553), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6552)

    def test_boundary_06554(self):
        value = "x" * 6554
        self.assertEqual(bounded_text(value, 6554), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6553)

    def test_boundary_06555(self):
        value = "x" * 6555
        self.assertEqual(bounded_text(value, 6555), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6554)

    def test_boundary_06556(self):
        value = "x" * 6556
        self.assertEqual(bounded_text(value, 6556), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6555)

    def test_boundary_06557(self):
        value = "x" * 6557
        self.assertEqual(bounded_text(value, 6557), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6556)

    def test_boundary_06558(self):
        value = "x" * 6558
        self.assertEqual(bounded_text(value, 6558), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6557)

    def test_boundary_06559(self):
        value = "x" * 6559
        self.assertEqual(bounded_text(value, 6559), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6558)

    def test_boundary_06560(self):
        value = "x" * 6560
        self.assertEqual(bounded_text(value, 6560), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6559)

    def test_boundary_06561(self):
        value = "x" * 6561
        self.assertEqual(bounded_text(value, 6561), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6560)

    def test_boundary_06562(self):
        value = "x" * 6562
        self.assertEqual(bounded_text(value, 6562), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6561)

    def test_boundary_06563(self):
        value = "x" * 6563
        self.assertEqual(bounded_text(value, 6563), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6562)

    def test_boundary_06564(self):
        value = "x" * 6564
        self.assertEqual(bounded_text(value, 6564), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6563)

    def test_boundary_06565(self):
        value = "x" * 6565
        self.assertEqual(bounded_text(value, 6565), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6564)

    def test_boundary_06566(self):
        value = "x" * 6566
        self.assertEqual(bounded_text(value, 6566), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6565)

    def test_boundary_06567(self):
        value = "x" * 6567
        self.assertEqual(bounded_text(value, 6567), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6566)

    def test_boundary_06568(self):
        value = "x" * 6568
        self.assertEqual(bounded_text(value, 6568), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6567)

    def test_boundary_06569(self):
        value = "x" * 6569
        self.assertEqual(bounded_text(value, 6569), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6568)

    def test_boundary_06570(self):
        value = "x" * 6570
        self.assertEqual(bounded_text(value, 6570), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6569)

    def test_boundary_06571(self):
        value = "x" * 6571
        self.assertEqual(bounded_text(value, 6571), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6570)

    def test_boundary_06572(self):
        value = "x" * 6572
        self.assertEqual(bounded_text(value, 6572), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6571)

    def test_boundary_06573(self):
        value = "x" * 6573
        self.assertEqual(bounded_text(value, 6573), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6572)

    def test_boundary_06574(self):
        value = "x" * 6574
        self.assertEqual(bounded_text(value, 6574), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6573)

    def test_boundary_06575(self):
        value = "x" * 6575
        self.assertEqual(bounded_text(value, 6575), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6574)

    def test_boundary_06576(self):
        value = "x" * 6576
        self.assertEqual(bounded_text(value, 6576), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6575)

    def test_boundary_06577(self):
        value = "x" * 6577
        self.assertEqual(bounded_text(value, 6577), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6576)

    def test_boundary_06578(self):
        value = "x" * 6578
        self.assertEqual(bounded_text(value, 6578), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6577)

    def test_boundary_06579(self):
        value = "x" * 6579
        self.assertEqual(bounded_text(value, 6579), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6578)

    def test_boundary_06580(self):
        value = "x" * 6580
        self.assertEqual(bounded_text(value, 6580), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6579)

    def test_boundary_06581(self):
        value = "x" * 6581
        self.assertEqual(bounded_text(value, 6581), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6580)

    def test_boundary_06582(self):
        value = "x" * 6582
        self.assertEqual(bounded_text(value, 6582), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6581)

    def test_boundary_06583(self):
        value = "x" * 6583
        self.assertEqual(bounded_text(value, 6583), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6582)

    def test_boundary_06584(self):
        value = "x" * 6584
        self.assertEqual(bounded_text(value, 6584), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6583)

    def test_boundary_06585(self):
        value = "x" * 6585
        self.assertEqual(bounded_text(value, 6585), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6584)

    def test_boundary_06586(self):
        value = "x" * 6586
        self.assertEqual(bounded_text(value, 6586), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6585)

    def test_boundary_06587(self):
        value = "x" * 6587
        self.assertEqual(bounded_text(value, 6587), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6586)

    def test_boundary_06588(self):
        value = "x" * 6588
        self.assertEqual(bounded_text(value, 6588), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6587)

    def test_boundary_06589(self):
        value = "x" * 6589
        self.assertEqual(bounded_text(value, 6589), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6588)

    def test_boundary_06590(self):
        value = "x" * 6590
        self.assertEqual(bounded_text(value, 6590), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6589)

    def test_boundary_06591(self):
        value = "x" * 6591
        self.assertEqual(bounded_text(value, 6591), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6590)

    def test_boundary_06592(self):
        value = "x" * 6592
        self.assertEqual(bounded_text(value, 6592), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6591)

    def test_boundary_06593(self):
        value = "x" * 6593
        self.assertEqual(bounded_text(value, 6593), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6592)

    def test_boundary_06594(self):
        value = "x" * 6594
        self.assertEqual(bounded_text(value, 6594), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6593)

    def test_boundary_06595(self):
        value = "x" * 6595
        self.assertEqual(bounded_text(value, 6595), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6594)

    def test_boundary_06596(self):
        value = "x" * 6596
        self.assertEqual(bounded_text(value, 6596), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6595)

    def test_boundary_06597(self):
        value = "x" * 6597
        self.assertEqual(bounded_text(value, 6597), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6596)

    def test_boundary_06598(self):
        value = "x" * 6598
        self.assertEqual(bounded_text(value, 6598), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6597)

    def test_boundary_06599(self):
        value = "x" * 6599
        self.assertEqual(bounded_text(value, 6599), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6598)

    def test_boundary_06600(self):
        value = "x" * 6600
        self.assertEqual(bounded_text(value, 6600), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6599)

    def test_boundary_06601(self):
        value = "x" * 6601
        self.assertEqual(bounded_text(value, 6601), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6600)

    def test_boundary_06602(self):
        value = "x" * 6602
        self.assertEqual(bounded_text(value, 6602), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6601)

    def test_boundary_06603(self):
        value = "x" * 6603
        self.assertEqual(bounded_text(value, 6603), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6602)

    def test_boundary_06604(self):
        value = "x" * 6604
        self.assertEqual(bounded_text(value, 6604), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6603)

    def test_boundary_06605(self):
        value = "x" * 6605
        self.assertEqual(bounded_text(value, 6605), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6604)

    def test_boundary_06606(self):
        value = "x" * 6606
        self.assertEqual(bounded_text(value, 6606), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6605)

    def test_boundary_06607(self):
        value = "x" * 6607
        self.assertEqual(bounded_text(value, 6607), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6606)

    def test_boundary_06608(self):
        value = "x" * 6608
        self.assertEqual(bounded_text(value, 6608), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6607)

    def test_boundary_06609(self):
        value = "x" * 6609
        self.assertEqual(bounded_text(value, 6609), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6608)

    def test_boundary_06610(self):
        value = "x" * 6610
        self.assertEqual(bounded_text(value, 6610), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6609)

    def test_boundary_06611(self):
        value = "x" * 6611
        self.assertEqual(bounded_text(value, 6611), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6610)

    def test_boundary_06612(self):
        value = "x" * 6612
        self.assertEqual(bounded_text(value, 6612), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6611)

    def test_boundary_06613(self):
        value = "x" * 6613
        self.assertEqual(bounded_text(value, 6613), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6612)

    def test_boundary_06614(self):
        value = "x" * 6614
        self.assertEqual(bounded_text(value, 6614), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6613)

    def test_boundary_06615(self):
        value = "x" * 6615
        self.assertEqual(bounded_text(value, 6615), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6614)

    def test_boundary_06616(self):
        value = "x" * 6616
        self.assertEqual(bounded_text(value, 6616), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6615)

    def test_boundary_06617(self):
        value = "x" * 6617
        self.assertEqual(bounded_text(value, 6617), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6616)

    def test_boundary_06618(self):
        value = "x" * 6618
        self.assertEqual(bounded_text(value, 6618), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6617)

    def test_boundary_06619(self):
        value = "x" * 6619
        self.assertEqual(bounded_text(value, 6619), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6618)

    def test_boundary_06620(self):
        value = "x" * 6620
        self.assertEqual(bounded_text(value, 6620), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6619)

    def test_boundary_06621(self):
        value = "x" * 6621
        self.assertEqual(bounded_text(value, 6621), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6620)

    def test_boundary_06622(self):
        value = "x" * 6622
        self.assertEqual(bounded_text(value, 6622), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6621)

    def test_boundary_06623(self):
        value = "x" * 6623
        self.assertEqual(bounded_text(value, 6623), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6622)

    def test_boundary_06624(self):
        value = "x" * 6624
        self.assertEqual(bounded_text(value, 6624), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6623)

    def test_boundary_06625(self):
        value = "x" * 6625
        self.assertEqual(bounded_text(value, 6625), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6624)

    def test_boundary_06626(self):
        value = "x" * 6626
        self.assertEqual(bounded_text(value, 6626), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6625)

    def test_boundary_06627(self):
        value = "x" * 6627
        self.assertEqual(bounded_text(value, 6627), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6626)

    def test_boundary_06628(self):
        value = "x" * 6628
        self.assertEqual(bounded_text(value, 6628), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6627)

    def test_boundary_06629(self):
        value = "x" * 6629
        self.assertEqual(bounded_text(value, 6629), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6628)

    def test_boundary_06630(self):
        value = "x" * 6630
        self.assertEqual(bounded_text(value, 6630), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6629)

    def test_boundary_06631(self):
        value = "x" * 6631
        self.assertEqual(bounded_text(value, 6631), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6630)

    def test_boundary_06632(self):
        value = "x" * 6632
        self.assertEqual(bounded_text(value, 6632), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6631)

    def test_boundary_06633(self):
        value = "x" * 6633
        self.assertEqual(bounded_text(value, 6633), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6632)

    def test_boundary_06634(self):
        value = "x" * 6634
        self.assertEqual(bounded_text(value, 6634), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6633)

    def test_boundary_06635(self):
        value = "x" * 6635
        self.assertEqual(bounded_text(value, 6635), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6634)

    def test_boundary_06636(self):
        value = "x" * 6636
        self.assertEqual(bounded_text(value, 6636), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6635)

    def test_boundary_06637(self):
        value = "x" * 6637
        self.assertEqual(bounded_text(value, 6637), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6636)

    def test_boundary_06638(self):
        value = "x" * 6638
        self.assertEqual(bounded_text(value, 6638), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6637)

    def test_boundary_06639(self):
        value = "x" * 6639
        self.assertEqual(bounded_text(value, 6639), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6638)

    def test_boundary_06640(self):
        value = "x" * 6640
        self.assertEqual(bounded_text(value, 6640), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6639)

    def test_boundary_06641(self):
        value = "x" * 6641
        self.assertEqual(bounded_text(value, 6641), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6640)

    def test_boundary_06642(self):
        value = "x" * 6642
        self.assertEqual(bounded_text(value, 6642), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6641)

    def test_boundary_06643(self):
        value = "x" * 6643
        self.assertEqual(bounded_text(value, 6643), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6642)

    def test_boundary_06644(self):
        value = "x" * 6644
        self.assertEqual(bounded_text(value, 6644), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6643)

    def test_boundary_06645(self):
        value = "x" * 6645
        self.assertEqual(bounded_text(value, 6645), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6644)

    def test_boundary_06646(self):
        value = "x" * 6646
        self.assertEqual(bounded_text(value, 6646), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6645)

    def test_boundary_06647(self):
        value = "x" * 6647
        self.assertEqual(bounded_text(value, 6647), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6646)

    def test_boundary_06648(self):
        value = "x" * 6648
        self.assertEqual(bounded_text(value, 6648), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6647)

    def test_boundary_06649(self):
        value = "x" * 6649
        self.assertEqual(bounded_text(value, 6649), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6648)

    def test_boundary_06650(self):
        value = "x" * 6650
        self.assertEqual(bounded_text(value, 6650), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6649)

    def test_boundary_06651(self):
        value = "x" * 6651
        self.assertEqual(bounded_text(value, 6651), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6650)

    def test_boundary_06652(self):
        value = "x" * 6652
        self.assertEqual(bounded_text(value, 6652), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6651)

    def test_boundary_06653(self):
        value = "x" * 6653
        self.assertEqual(bounded_text(value, 6653), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6652)

    def test_boundary_06654(self):
        value = "x" * 6654
        self.assertEqual(bounded_text(value, 6654), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6653)

    def test_boundary_06655(self):
        value = "x" * 6655
        self.assertEqual(bounded_text(value, 6655), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6654)

    def test_boundary_06656(self):
        value = "x" * 6656
        self.assertEqual(bounded_text(value, 6656), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6655)

    def test_boundary_06657(self):
        value = "x" * 6657
        self.assertEqual(bounded_text(value, 6657), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6656)

    def test_boundary_06658(self):
        value = "x" * 6658
        self.assertEqual(bounded_text(value, 6658), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6657)

    def test_boundary_06659(self):
        value = "x" * 6659
        self.assertEqual(bounded_text(value, 6659), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6658)

    def test_boundary_06660(self):
        value = "x" * 6660
        self.assertEqual(bounded_text(value, 6660), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6659)

    def test_boundary_06661(self):
        value = "x" * 6661
        self.assertEqual(bounded_text(value, 6661), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6660)

    def test_boundary_06662(self):
        value = "x" * 6662
        self.assertEqual(bounded_text(value, 6662), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6661)

    def test_boundary_06663(self):
        value = "x" * 6663
        self.assertEqual(bounded_text(value, 6663), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6662)

    def test_boundary_06664(self):
        value = "x" * 6664
        self.assertEqual(bounded_text(value, 6664), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6663)

    def test_boundary_06665(self):
        value = "x" * 6665
        self.assertEqual(bounded_text(value, 6665), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6664)

    def test_boundary_06666(self):
        value = "x" * 6666
        self.assertEqual(bounded_text(value, 6666), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6665)

    def test_boundary_06667(self):
        value = "x" * 6667
        self.assertEqual(bounded_text(value, 6667), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6666)

    def test_boundary_06668(self):
        value = "x" * 6668
        self.assertEqual(bounded_text(value, 6668), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6667)

    def test_boundary_06669(self):
        value = "x" * 6669
        self.assertEqual(bounded_text(value, 6669), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6668)

    def test_boundary_06670(self):
        value = "x" * 6670
        self.assertEqual(bounded_text(value, 6670), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6669)

    def test_boundary_06671(self):
        value = "x" * 6671
        self.assertEqual(bounded_text(value, 6671), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6670)

    def test_boundary_06672(self):
        value = "x" * 6672
        self.assertEqual(bounded_text(value, 6672), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6671)

    def test_boundary_06673(self):
        value = "x" * 6673
        self.assertEqual(bounded_text(value, 6673), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6672)

    def test_boundary_06674(self):
        value = "x" * 6674
        self.assertEqual(bounded_text(value, 6674), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6673)

    def test_boundary_06675(self):
        value = "x" * 6675
        self.assertEqual(bounded_text(value, 6675), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6674)

    def test_boundary_06676(self):
        value = "x" * 6676
        self.assertEqual(bounded_text(value, 6676), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6675)

    def test_boundary_06677(self):
        value = "x" * 6677
        self.assertEqual(bounded_text(value, 6677), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6676)

    def test_boundary_06678(self):
        value = "x" * 6678
        self.assertEqual(bounded_text(value, 6678), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6677)

    def test_boundary_06679(self):
        value = "x" * 6679
        self.assertEqual(bounded_text(value, 6679), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6678)

    def test_boundary_06680(self):
        value = "x" * 6680
        self.assertEqual(bounded_text(value, 6680), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6679)

    def test_boundary_06681(self):
        value = "x" * 6681
        self.assertEqual(bounded_text(value, 6681), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6680)

    def test_boundary_06682(self):
        value = "x" * 6682
        self.assertEqual(bounded_text(value, 6682), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6681)

    def test_boundary_06683(self):
        value = "x" * 6683
        self.assertEqual(bounded_text(value, 6683), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6682)

    def test_boundary_06684(self):
        value = "x" * 6684
        self.assertEqual(bounded_text(value, 6684), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6683)

    def test_boundary_06685(self):
        value = "x" * 6685
        self.assertEqual(bounded_text(value, 6685), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6684)

    def test_boundary_06686(self):
        value = "x" * 6686
        self.assertEqual(bounded_text(value, 6686), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6685)

    def test_boundary_06687(self):
        value = "x" * 6687
        self.assertEqual(bounded_text(value, 6687), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6686)

    def test_boundary_06688(self):
        value = "x" * 6688
        self.assertEqual(bounded_text(value, 6688), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6687)

    def test_boundary_06689(self):
        value = "x" * 6689
        self.assertEqual(bounded_text(value, 6689), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6688)

    def test_boundary_06690(self):
        value = "x" * 6690
        self.assertEqual(bounded_text(value, 6690), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6689)

    def test_boundary_06691(self):
        value = "x" * 6691
        self.assertEqual(bounded_text(value, 6691), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6690)

    def test_boundary_06692(self):
        value = "x" * 6692
        self.assertEqual(bounded_text(value, 6692), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6691)

    def test_boundary_06693(self):
        value = "x" * 6693
        self.assertEqual(bounded_text(value, 6693), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6692)

    def test_boundary_06694(self):
        value = "x" * 6694
        self.assertEqual(bounded_text(value, 6694), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6693)

    def test_boundary_06695(self):
        value = "x" * 6695
        self.assertEqual(bounded_text(value, 6695), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6694)

    def test_boundary_06696(self):
        value = "x" * 6696
        self.assertEqual(bounded_text(value, 6696), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6695)

    def test_boundary_06697(self):
        value = "x" * 6697
        self.assertEqual(bounded_text(value, 6697), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6696)

    def test_boundary_06698(self):
        value = "x" * 6698
        self.assertEqual(bounded_text(value, 6698), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6697)

    def test_boundary_06699(self):
        value = "x" * 6699
        self.assertEqual(bounded_text(value, 6699), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6698)

    def test_boundary_06700(self):
        value = "x" * 6700
        self.assertEqual(bounded_text(value, 6700), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6699)

    def test_boundary_06701(self):
        value = "x" * 6701
        self.assertEqual(bounded_text(value, 6701), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6700)

    def test_boundary_06702(self):
        value = "x" * 6702
        self.assertEqual(bounded_text(value, 6702), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6701)

    def test_boundary_06703(self):
        value = "x" * 6703
        self.assertEqual(bounded_text(value, 6703), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6702)

    def test_boundary_06704(self):
        value = "x" * 6704
        self.assertEqual(bounded_text(value, 6704), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6703)

    def test_boundary_06705(self):
        value = "x" * 6705
        self.assertEqual(bounded_text(value, 6705), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6704)

    def test_boundary_06706(self):
        value = "x" * 6706
        self.assertEqual(bounded_text(value, 6706), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6705)

    def test_boundary_06707(self):
        value = "x" * 6707
        self.assertEqual(bounded_text(value, 6707), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6706)

    def test_boundary_06708(self):
        value = "x" * 6708
        self.assertEqual(bounded_text(value, 6708), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6707)

    def test_boundary_06709(self):
        value = "x" * 6709
        self.assertEqual(bounded_text(value, 6709), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6708)

    def test_boundary_06710(self):
        value = "x" * 6710
        self.assertEqual(bounded_text(value, 6710), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6709)

    def test_boundary_06711(self):
        value = "x" * 6711
        self.assertEqual(bounded_text(value, 6711), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6710)

    def test_boundary_06712(self):
        value = "x" * 6712
        self.assertEqual(bounded_text(value, 6712), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6711)

    def test_boundary_06713(self):
        value = "x" * 6713
        self.assertEqual(bounded_text(value, 6713), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6712)

    def test_boundary_06714(self):
        value = "x" * 6714
        self.assertEqual(bounded_text(value, 6714), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6713)

    def test_boundary_06715(self):
        value = "x" * 6715
        self.assertEqual(bounded_text(value, 6715), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6714)

    def test_boundary_06716(self):
        value = "x" * 6716
        self.assertEqual(bounded_text(value, 6716), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6715)

    def test_boundary_06717(self):
        value = "x" * 6717
        self.assertEqual(bounded_text(value, 6717), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6716)

    def test_boundary_06718(self):
        value = "x" * 6718
        self.assertEqual(bounded_text(value, 6718), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6717)

    def test_boundary_06719(self):
        value = "x" * 6719
        self.assertEqual(bounded_text(value, 6719), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6718)

    def test_boundary_06720(self):
        value = "x" * 6720
        self.assertEqual(bounded_text(value, 6720), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6719)

    def test_boundary_06721(self):
        value = "x" * 6721
        self.assertEqual(bounded_text(value, 6721), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6720)

    def test_boundary_06722(self):
        value = "x" * 6722
        self.assertEqual(bounded_text(value, 6722), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6721)

    def test_boundary_06723(self):
        value = "x" * 6723
        self.assertEqual(bounded_text(value, 6723), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6722)

    def test_boundary_06724(self):
        value = "x" * 6724
        self.assertEqual(bounded_text(value, 6724), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6723)

    def test_boundary_06725(self):
        value = "x" * 6725
        self.assertEqual(bounded_text(value, 6725), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6724)

    def test_boundary_06726(self):
        value = "x" * 6726
        self.assertEqual(bounded_text(value, 6726), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6725)

    def test_boundary_06727(self):
        value = "x" * 6727
        self.assertEqual(bounded_text(value, 6727), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6726)

    def test_boundary_06728(self):
        value = "x" * 6728
        self.assertEqual(bounded_text(value, 6728), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6727)

    def test_boundary_06729(self):
        value = "x" * 6729
        self.assertEqual(bounded_text(value, 6729), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6728)

    def test_boundary_06730(self):
        value = "x" * 6730
        self.assertEqual(bounded_text(value, 6730), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6729)

    def test_boundary_06731(self):
        value = "x" * 6731
        self.assertEqual(bounded_text(value, 6731), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6730)

    def test_boundary_06732(self):
        value = "x" * 6732
        self.assertEqual(bounded_text(value, 6732), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6731)

    def test_boundary_06733(self):
        value = "x" * 6733
        self.assertEqual(bounded_text(value, 6733), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6732)

    def test_boundary_06734(self):
        value = "x" * 6734
        self.assertEqual(bounded_text(value, 6734), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6733)

    def test_boundary_06735(self):
        value = "x" * 6735
        self.assertEqual(bounded_text(value, 6735), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6734)

    def test_boundary_06736(self):
        value = "x" * 6736
        self.assertEqual(bounded_text(value, 6736), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6735)

    def test_boundary_06737(self):
        value = "x" * 6737
        self.assertEqual(bounded_text(value, 6737), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6736)

    def test_boundary_06738(self):
        value = "x" * 6738
        self.assertEqual(bounded_text(value, 6738), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6737)

    def test_boundary_06739(self):
        value = "x" * 6739
        self.assertEqual(bounded_text(value, 6739), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6738)

    def test_boundary_06740(self):
        value = "x" * 6740
        self.assertEqual(bounded_text(value, 6740), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6739)

    def test_boundary_06741(self):
        value = "x" * 6741
        self.assertEqual(bounded_text(value, 6741), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6740)

    def test_boundary_06742(self):
        value = "x" * 6742
        self.assertEqual(bounded_text(value, 6742), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6741)

    def test_boundary_06743(self):
        value = "x" * 6743
        self.assertEqual(bounded_text(value, 6743), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6742)

    def test_boundary_06744(self):
        value = "x" * 6744
        self.assertEqual(bounded_text(value, 6744), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6743)

    def test_boundary_06745(self):
        value = "x" * 6745
        self.assertEqual(bounded_text(value, 6745), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6744)

    def test_boundary_06746(self):
        value = "x" * 6746
        self.assertEqual(bounded_text(value, 6746), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6745)

    def test_boundary_06747(self):
        value = "x" * 6747
        self.assertEqual(bounded_text(value, 6747), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6746)

    def test_boundary_06748(self):
        value = "x" * 6748
        self.assertEqual(bounded_text(value, 6748), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6747)

    def test_boundary_06749(self):
        value = "x" * 6749
        self.assertEqual(bounded_text(value, 6749), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6748)

    def test_boundary_06750(self):
        value = "x" * 6750
        self.assertEqual(bounded_text(value, 6750), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6749)

    def test_boundary_06751(self):
        value = "x" * 6751
        self.assertEqual(bounded_text(value, 6751), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6750)

    def test_boundary_06752(self):
        value = "x" * 6752
        self.assertEqual(bounded_text(value, 6752), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6751)

    def test_boundary_06753(self):
        value = "x" * 6753
        self.assertEqual(bounded_text(value, 6753), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6752)

    def test_boundary_06754(self):
        value = "x" * 6754
        self.assertEqual(bounded_text(value, 6754), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6753)

    def test_boundary_06755(self):
        value = "x" * 6755
        self.assertEqual(bounded_text(value, 6755), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6754)

    def test_boundary_06756(self):
        value = "x" * 6756
        self.assertEqual(bounded_text(value, 6756), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6755)

    def test_boundary_06757(self):
        value = "x" * 6757
        self.assertEqual(bounded_text(value, 6757), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6756)

    def test_boundary_06758(self):
        value = "x" * 6758
        self.assertEqual(bounded_text(value, 6758), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6757)

    def test_boundary_06759(self):
        value = "x" * 6759
        self.assertEqual(bounded_text(value, 6759), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6758)

    def test_boundary_06760(self):
        value = "x" * 6760
        self.assertEqual(bounded_text(value, 6760), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6759)

    def test_boundary_06761(self):
        value = "x" * 6761
        self.assertEqual(bounded_text(value, 6761), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6760)

    def test_boundary_06762(self):
        value = "x" * 6762
        self.assertEqual(bounded_text(value, 6762), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6761)

    def test_boundary_06763(self):
        value = "x" * 6763
        self.assertEqual(bounded_text(value, 6763), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6762)

    def test_boundary_06764(self):
        value = "x" * 6764
        self.assertEqual(bounded_text(value, 6764), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6763)

    def test_boundary_06765(self):
        value = "x" * 6765
        self.assertEqual(bounded_text(value, 6765), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6764)

    def test_boundary_06766(self):
        value = "x" * 6766
        self.assertEqual(bounded_text(value, 6766), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6765)

    def test_boundary_06767(self):
        value = "x" * 6767
        self.assertEqual(bounded_text(value, 6767), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6766)

    def test_boundary_06768(self):
        value = "x" * 6768
        self.assertEqual(bounded_text(value, 6768), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6767)

    def test_boundary_06769(self):
        value = "x" * 6769
        self.assertEqual(bounded_text(value, 6769), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6768)

    def test_boundary_06770(self):
        value = "x" * 6770
        self.assertEqual(bounded_text(value, 6770), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6769)

    def test_boundary_06771(self):
        value = "x" * 6771
        self.assertEqual(bounded_text(value, 6771), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6770)

    def test_boundary_06772(self):
        value = "x" * 6772
        self.assertEqual(bounded_text(value, 6772), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6771)

    def test_boundary_06773(self):
        value = "x" * 6773
        self.assertEqual(bounded_text(value, 6773), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6772)

    def test_boundary_06774(self):
        value = "x" * 6774
        self.assertEqual(bounded_text(value, 6774), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6773)

    def test_boundary_06775(self):
        value = "x" * 6775
        self.assertEqual(bounded_text(value, 6775), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6774)

    def test_boundary_06776(self):
        value = "x" * 6776
        self.assertEqual(bounded_text(value, 6776), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6775)

    def test_boundary_06777(self):
        value = "x" * 6777
        self.assertEqual(bounded_text(value, 6777), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6776)

    def test_boundary_06778(self):
        value = "x" * 6778
        self.assertEqual(bounded_text(value, 6778), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6777)

    def test_boundary_06779(self):
        value = "x" * 6779
        self.assertEqual(bounded_text(value, 6779), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6778)

    def test_boundary_06780(self):
        value = "x" * 6780
        self.assertEqual(bounded_text(value, 6780), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6779)

    def test_boundary_06781(self):
        value = "x" * 6781
        self.assertEqual(bounded_text(value, 6781), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6780)

    def test_boundary_06782(self):
        value = "x" * 6782
        self.assertEqual(bounded_text(value, 6782), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6781)

    def test_boundary_06783(self):
        value = "x" * 6783
        self.assertEqual(bounded_text(value, 6783), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6782)

    def test_boundary_06784(self):
        value = "x" * 6784
        self.assertEqual(bounded_text(value, 6784), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6783)

    def test_boundary_06785(self):
        value = "x" * 6785
        self.assertEqual(bounded_text(value, 6785), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6784)

    def test_boundary_06786(self):
        value = "x" * 6786
        self.assertEqual(bounded_text(value, 6786), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6785)

    def test_boundary_06787(self):
        value = "x" * 6787
        self.assertEqual(bounded_text(value, 6787), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6786)

    def test_boundary_06788(self):
        value = "x" * 6788
        self.assertEqual(bounded_text(value, 6788), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6787)

    def test_boundary_06789(self):
        value = "x" * 6789
        self.assertEqual(bounded_text(value, 6789), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6788)

    def test_boundary_06790(self):
        value = "x" * 6790
        self.assertEqual(bounded_text(value, 6790), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6789)

    def test_boundary_06791(self):
        value = "x" * 6791
        self.assertEqual(bounded_text(value, 6791), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6790)

    def test_boundary_06792(self):
        value = "x" * 6792
        self.assertEqual(bounded_text(value, 6792), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6791)

    def test_boundary_06793(self):
        value = "x" * 6793
        self.assertEqual(bounded_text(value, 6793), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6792)

    def test_boundary_06794(self):
        value = "x" * 6794
        self.assertEqual(bounded_text(value, 6794), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6793)

    def test_boundary_06795(self):
        value = "x" * 6795
        self.assertEqual(bounded_text(value, 6795), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6794)

    def test_boundary_06796(self):
        value = "x" * 6796
        self.assertEqual(bounded_text(value, 6796), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6795)

    def test_boundary_06797(self):
        value = "x" * 6797
        self.assertEqual(bounded_text(value, 6797), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6796)

    def test_boundary_06798(self):
        value = "x" * 6798
        self.assertEqual(bounded_text(value, 6798), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6797)

    def test_boundary_06799(self):
        value = "x" * 6799
        self.assertEqual(bounded_text(value, 6799), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6798)

    def test_boundary_06800(self):
        value = "x" * 6800
        self.assertEqual(bounded_text(value, 6800), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6799)

