"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_08401(self):
        value = "x" * 8401
        self.assertEqual(bounded_text(value, 8401), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8400)

    def test_boundary_08402(self):
        value = "x" * 8402
        self.assertEqual(bounded_text(value, 8402), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8401)

    def test_boundary_08403(self):
        value = "x" * 8403
        self.assertEqual(bounded_text(value, 8403), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8402)

    def test_boundary_08404(self):
        value = "x" * 8404
        self.assertEqual(bounded_text(value, 8404), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8403)

    def test_boundary_08405(self):
        value = "x" * 8405
        self.assertEqual(bounded_text(value, 8405), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8404)

    def test_boundary_08406(self):
        value = "x" * 8406
        self.assertEqual(bounded_text(value, 8406), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8405)

    def test_boundary_08407(self):
        value = "x" * 8407
        self.assertEqual(bounded_text(value, 8407), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8406)

    def test_boundary_08408(self):
        value = "x" * 8408
        self.assertEqual(bounded_text(value, 8408), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8407)

    def test_boundary_08409(self):
        value = "x" * 8409
        self.assertEqual(bounded_text(value, 8409), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8408)

    def test_boundary_08410(self):
        value = "x" * 8410
        self.assertEqual(bounded_text(value, 8410), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8409)

    def test_boundary_08411(self):
        value = "x" * 8411
        self.assertEqual(bounded_text(value, 8411), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8410)

    def test_boundary_08412(self):
        value = "x" * 8412
        self.assertEqual(bounded_text(value, 8412), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8411)

    def test_boundary_08413(self):
        value = "x" * 8413
        self.assertEqual(bounded_text(value, 8413), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8412)

    def test_boundary_08414(self):
        value = "x" * 8414
        self.assertEqual(bounded_text(value, 8414), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8413)

    def test_boundary_08415(self):
        value = "x" * 8415
        self.assertEqual(bounded_text(value, 8415), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8414)

    def test_boundary_08416(self):
        value = "x" * 8416
        self.assertEqual(bounded_text(value, 8416), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8415)

    def test_boundary_08417(self):
        value = "x" * 8417
        self.assertEqual(bounded_text(value, 8417), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8416)

    def test_boundary_08418(self):
        value = "x" * 8418
        self.assertEqual(bounded_text(value, 8418), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8417)

    def test_boundary_08419(self):
        value = "x" * 8419
        self.assertEqual(bounded_text(value, 8419), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8418)

    def test_boundary_08420(self):
        value = "x" * 8420
        self.assertEqual(bounded_text(value, 8420), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8419)

    def test_boundary_08421(self):
        value = "x" * 8421
        self.assertEqual(bounded_text(value, 8421), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8420)

    def test_boundary_08422(self):
        value = "x" * 8422
        self.assertEqual(bounded_text(value, 8422), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8421)

    def test_boundary_08423(self):
        value = "x" * 8423
        self.assertEqual(bounded_text(value, 8423), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8422)

    def test_boundary_08424(self):
        value = "x" * 8424
        self.assertEqual(bounded_text(value, 8424), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8423)

    def test_boundary_08425(self):
        value = "x" * 8425
        self.assertEqual(bounded_text(value, 8425), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8424)

    def test_boundary_08426(self):
        value = "x" * 8426
        self.assertEqual(bounded_text(value, 8426), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8425)

    def test_boundary_08427(self):
        value = "x" * 8427
        self.assertEqual(bounded_text(value, 8427), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8426)

    def test_boundary_08428(self):
        value = "x" * 8428
        self.assertEqual(bounded_text(value, 8428), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8427)

    def test_boundary_08429(self):
        value = "x" * 8429
        self.assertEqual(bounded_text(value, 8429), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8428)

    def test_boundary_08430(self):
        value = "x" * 8430
        self.assertEqual(bounded_text(value, 8430), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8429)

    def test_boundary_08431(self):
        value = "x" * 8431
        self.assertEqual(bounded_text(value, 8431), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8430)

    def test_boundary_08432(self):
        value = "x" * 8432
        self.assertEqual(bounded_text(value, 8432), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8431)

    def test_boundary_08433(self):
        value = "x" * 8433
        self.assertEqual(bounded_text(value, 8433), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8432)

    def test_boundary_08434(self):
        value = "x" * 8434
        self.assertEqual(bounded_text(value, 8434), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8433)

    def test_boundary_08435(self):
        value = "x" * 8435
        self.assertEqual(bounded_text(value, 8435), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8434)

    def test_boundary_08436(self):
        value = "x" * 8436
        self.assertEqual(bounded_text(value, 8436), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8435)

    def test_boundary_08437(self):
        value = "x" * 8437
        self.assertEqual(bounded_text(value, 8437), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8436)

    def test_boundary_08438(self):
        value = "x" * 8438
        self.assertEqual(bounded_text(value, 8438), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8437)

    def test_boundary_08439(self):
        value = "x" * 8439
        self.assertEqual(bounded_text(value, 8439), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8438)

    def test_boundary_08440(self):
        value = "x" * 8440
        self.assertEqual(bounded_text(value, 8440), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8439)

    def test_boundary_08441(self):
        value = "x" * 8441
        self.assertEqual(bounded_text(value, 8441), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8440)

    def test_boundary_08442(self):
        value = "x" * 8442
        self.assertEqual(bounded_text(value, 8442), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8441)

    def test_boundary_08443(self):
        value = "x" * 8443
        self.assertEqual(bounded_text(value, 8443), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8442)

    def test_boundary_08444(self):
        value = "x" * 8444
        self.assertEqual(bounded_text(value, 8444), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8443)

    def test_boundary_08445(self):
        value = "x" * 8445
        self.assertEqual(bounded_text(value, 8445), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8444)

    def test_boundary_08446(self):
        value = "x" * 8446
        self.assertEqual(bounded_text(value, 8446), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8445)

    def test_boundary_08447(self):
        value = "x" * 8447
        self.assertEqual(bounded_text(value, 8447), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8446)

    def test_boundary_08448(self):
        value = "x" * 8448
        self.assertEqual(bounded_text(value, 8448), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8447)

    def test_boundary_08449(self):
        value = "x" * 8449
        self.assertEqual(bounded_text(value, 8449), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8448)

    def test_boundary_08450(self):
        value = "x" * 8450
        self.assertEqual(bounded_text(value, 8450), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8449)

    def test_boundary_08451(self):
        value = "x" * 8451
        self.assertEqual(bounded_text(value, 8451), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8450)

    def test_boundary_08452(self):
        value = "x" * 8452
        self.assertEqual(bounded_text(value, 8452), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8451)

    def test_boundary_08453(self):
        value = "x" * 8453
        self.assertEqual(bounded_text(value, 8453), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8452)

    def test_boundary_08454(self):
        value = "x" * 8454
        self.assertEqual(bounded_text(value, 8454), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8453)

    def test_boundary_08455(self):
        value = "x" * 8455
        self.assertEqual(bounded_text(value, 8455), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8454)

    def test_boundary_08456(self):
        value = "x" * 8456
        self.assertEqual(bounded_text(value, 8456), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8455)

    def test_boundary_08457(self):
        value = "x" * 8457
        self.assertEqual(bounded_text(value, 8457), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8456)

    def test_boundary_08458(self):
        value = "x" * 8458
        self.assertEqual(bounded_text(value, 8458), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8457)

    def test_boundary_08459(self):
        value = "x" * 8459
        self.assertEqual(bounded_text(value, 8459), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8458)

    def test_boundary_08460(self):
        value = "x" * 8460
        self.assertEqual(bounded_text(value, 8460), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8459)

    def test_boundary_08461(self):
        value = "x" * 8461
        self.assertEqual(bounded_text(value, 8461), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8460)

    def test_boundary_08462(self):
        value = "x" * 8462
        self.assertEqual(bounded_text(value, 8462), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8461)

    def test_boundary_08463(self):
        value = "x" * 8463
        self.assertEqual(bounded_text(value, 8463), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8462)

    def test_boundary_08464(self):
        value = "x" * 8464
        self.assertEqual(bounded_text(value, 8464), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8463)

    def test_boundary_08465(self):
        value = "x" * 8465
        self.assertEqual(bounded_text(value, 8465), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8464)

    def test_boundary_08466(self):
        value = "x" * 8466
        self.assertEqual(bounded_text(value, 8466), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8465)

    def test_boundary_08467(self):
        value = "x" * 8467
        self.assertEqual(bounded_text(value, 8467), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8466)

    def test_boundary_08468(self):
        value = "x" * 8468
        self.assertEqual(bounded_text(value, 8468), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8467)

    def test_boundary_08469(self):
        value = "x" * 8469
        self.assertEqual(bounded_text(value, 8469), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8468)

    def test_boundary_08470(self):
        value = "x" * 8470
        self.assertEqual(bounded_text(value, 8470), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8469)

    def test_boundary_08471(self):
        value = "x" * 8471
        self.assertEqual(bounded_text(value, 8471), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8470)

    def test_boundary_08472(self):
        value = "x" * 8472
        self.assertEqual(bounded_text(value, 8472), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8471)

    def test_boundary_08473(self):
        value = "x" * 8473
        self.assertEqual(bounded_text(value, 8473), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8472)

    def test_boundary_08474(self):
        value = "x" * 8474
        self.assertEqual(bounded_text(value, 8474), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8473)

    def test_boundary_08475(self):
        value = "x" * 8475
        self.assertEqual(bounded_text(value, 8475), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8474)

    def test_boundary_08476(self):
        value = "x" * 8476
        self.assertEqual(bounded_text(value, 8476), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8475)

    def test_boundary_08477(self):
        value = "x" * 8477
        self.assertEqual(bounded_text(value, 8477), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8476)

    def test_boundary_08478(self):
        value = "x" * 8478
        self.assertEqual(bounded_text(value, 8478), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8477)

    def test_boundary_08479(self):
        value = "x" * 8479
        self.assertEqual(bounded_text(value, 8479), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8478)

    def test_boundary_08480(self):
        value = "x" * 8480
        self.assertEqual(bounded_text(value, 8480), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8479)

    def test_boundary_08481(self):
        value = "x" * 8481
        self.assertEqual(bounded_text(value, 8481), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8480)

    def test_boundary_08482(self):
        value = "x" * 8482
        self.assertEqual(bounded_text(value, 8482), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8481)

    def test_boundary_08483(self):
        value = "x" * 8483
        self.assertEqual(bounded_text(value, 8483), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8482)

    def test_boundary_08484(self):
        value = "x" * 8484
        self.assertEqual(bounded_text(value, 8484), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8483)

    def test_boundary_08485(self):
        value = "x" * 8485
        self.assertEqual(bounded_text(value, 8485), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8484)

    def test_boundary_08486(self):
        value = "x" * 8486
        self.assertEqual(bounded_text(value, 8486), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8485)

    def test_boundary_08487(self):
        value = "x" * 8487
        self.assertEqual(bounded_text(value, 8487), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8486)

    def test_boundary_08488(self):
        value = "x" * 8488
        self.assertEqual(bounded_text(value, 8488), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8487)

    def test_boundary_08489(self):
        value = "x" * 8489
        self.assertEqual(bounded_text(value, 8489), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8488)

    def test_boundary_08490(self):
        value = "x" * 8490
        self.assertEqual(bounded_text(value, 8490), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8489)

    def test_boundary_08491(self):
        value = "x" * 8491
        self.assertEqual(bounded_text(value, 8491), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8490)

    def test_boundary_08492(self):
        value = "x" * 8492
        self.assertEqual(bounded_text(value, 8492), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8491)

    def test_boundary_08493(self):
        value = "x" * 8493
        self.assertEqual(bounded_text(value, 8493), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8492)

    def test_boundary_08494(self):
        value = "x" * 8494
        self.assertEqual(bounded_text(value, 8494), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8493)

    def test_boundary_08495(self):
        value = "x" * 8495
        self.assertEqual(bounded_text(value, 8495), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8494)

    def test_boundary_08496(self):
        value = "x" * 8496
        self.assertEqual(bounded_text(value, 8496), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8495)

    def test_boundary_08497(self):
        value = "x" * 8497
        self.assertEqual(bounded_text(value, 8497), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8496)

    def test_boundary_08498(self):
        value = "x" * 8498
        self.assertEqual(bounded_text(value, 8498), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8497)

    def test_boundary_08499(self):
        value = "x" * 8499
        self.assertEqual(bounded_text(value, 8499), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8498)

    def test_boundary_08500(self):
        value = "x" * 8500
        self.assertEqual(bounded_text(value, 8500), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8499)

    def test_boundary_08501(self):
        value = "x" * 8501
        self.assertEqual(bounded_text(value, 8501), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8500)

    def test_boundary_08502(self):
        value = "x" * 8502
        self.assertEqual(bounded_text(value, 8502), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8501)

    def test_boundary_08503(self):
        value = "x" * 8503
        self.assertEqual(bounded_text(value, 8503), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8502)

    def test_boundary_08504(self):
        value = "x" * 8504
        self.assertEqual(bounded_text(value, 8504), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8503)

    def test_boundary_08505(self):
        value = "x" * 8505
        self.assertEqual(bounded_text(value, 8505), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8504)

    def test_boundary_08506(self):
        value = "x" * 8506
        self.assertEqual(bounded_text(value, 8506), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8505)

    def test_boundary_08507(self):
        value = "x" * 8507
        self.assertEqual(bounded_text(value, 8507), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8506)

    def test_boundary_08508(self):
        value = "x" * 8508
        self.assertEqual(bounded_text(value, 8508), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8507)

    def test_boundary_08509(self):
        value = "x" * 8509
        self.assertEqual(bounded_text(value, 8509), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8508)

    def test_boundary_08510(self):
        value = "x" * 8510
        self.assertEqual(bounded_text(value, 8510), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8509)

    def test_boundary_08511(self):
        value = "x" * 8511
        self.assertEqual(bounded_text(value, 8511), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8510)

    def test_boundary_08512(self):
        value = "x" * 8512
        self.assertEqual(bounded_text(value, 8512), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8511)

    def test_boundary_08513(self):
        value = "x" * 8513
        self.assertEqual(bounded_text(value, 8513), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8512)

    def test_boundary_08514(self):
        value = "x" * 8514
        self.assertEqual(bounded_text(value, 8514), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8513)

    def test_boundary_08515(self):
        value = "x" * 8515
        self.assertEqual(bounded_text(value, 8515), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8514)

    def test_boundary_08516(self):
        value = "x" * 8516
        self.assertEqual(bounded_text(value, 8516), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8515)

    def test_boundary_08517(self):
        value = "x" * 8517
        self.assertEqual(bounded_text(value, 8517), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8516)

    def test_boundary_08518(self):
        value = "x" * 8518
        self.assertEqual(bounded_text(value, 8518), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8517)

    def test_boundary_08519(self):
        value = "x" * 8519
        self.assertEqual(bounded_text(value, 8519), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8518)

    def test_boundary_08520(self):
        value = "x" * 8520
        self.assertEqual(bounded_text(value, 8520), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8519)

    def test_boundary_08521(self):
        value = "x" * 8521
        self.assertEqual(bounded_text(value, 8521), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8520)

    def test_boundary_08522(self):
        value = "x" * 8522
        self.assertEqual(bounded_text(value, 8522), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8521)

    def test_boundary_08523(self):
        value = "x" * 8523
        self.assertEqual(bounded_text(value, 8523), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8522)

    def test_boundary_08524(self):
        value = "x" * 8524
        self.assertEqual(bounded_text(value, 8524), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8523)

    def test_boundary_08525(self):
        value = "x" * 8525
        self.assertEqual(bounded_text(value, 8525), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8524)

    def test_boundary_08526(self):
        value = "x" * 8526
        self.assertEqual(bounded_text(value, 8526), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8525)

    def test_boundary_08527(self):
        value = "x" * 8527
        self.assertEqual(bounded_text(value, 8527), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8526)

    def test_boundary_08528(self):
        value = "x" * 8528
        self.assertEqual(bounded_text(value, 8528), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8527)

    def test_boundary_08529(self):
        value = "x" * 8529
        self.assertEqual(bounded_text(value, 8529), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8528)

    def test_boundary_08530(self):
        value = "x" * 8530
        self.assertEqual(bounded_text(value, 8530), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8529)

    def test_boundary_08531(self):
        value = "x" * 8531
        self.assertEqual(bounded_text(value, 8531), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8530)

    def test_boundary_08532(self):
        value = "x" * 8532
        self.assertEqual(bounded_text(value, 8532), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8531)

    def test_boundary_08533(self):
        value = "x" * 8533
        self.assertEqual(bounded_text(value, 8533), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8532)

    def test_boundary_08534(self):
        value = "x" * 8534
        self.assertEqual(bounded_text(value, 8534), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8533)

    def test_boundary_08535(self):
        value = "x" * 8535
        self.assertEqual(bounded_text(value, 8535), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8534)

    def test_boundary_08536(self):
        value = "x" * 8536
        self.assertEqual(bounded_text(value, 8536), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8535)

    def test_boundary_08537(self):
        value = "x" * 8537
        self.assertEqual(bounded_text(value, 8537), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8536)

    def test_boundary_08538(self):
        value = "x" * 8538
        self.assertEqual(bounded_text(value, 8538), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8537)

    def test_boundary_08539(self):
        value = "x" * 8539
        self.assertEqual(bounded_text(value, 8539), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8538)

    def test_boundary_08540(self):
        value = "x" * 8540
        self.assertEqual(bounded_text(value, 8540), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8539)

    def test_boundary_08541(self):
        value = "x" * 8541
        self.assertEqual(bounded_text(value, 8541), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8540)

    def test_boundary_08542(self):
        value = "x" * 8542
        self.assertEqual(bounded_text(value, 8542), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8541)

    def test_boundary_08543(self):
        value = "x" * 8543
        self.assertEqual(bounded_text(value, 8543), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8542)

    def test_boundary_08544(self):
        value = "x" * 8544
        self.assertEqual(bounded_text(value, 8544), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8543)

    def test_boundary_08545(self):
        value = "x" * 8545
        self.assertEqual(bounded_text(value, 8545), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8544)

    def test_boundary_08546(self):
        value = "x" * 8546
        self.assertEqual(bounded_text(value, 8546), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8545)

    def test_boundary_08547(self):
        value = "x" * 8547
        self.assertEqual(bounded_text(value, 8547), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8546)

    def test_boundary_08548(self):
        value = "x" * 8548
        self.assertEqual(bounded_text(value, 8548), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8547)

    def test_boundary_08549(self):
        value = "x" * 8549
        self.assertEqual(bounded_text(value, 8549), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8548)

    def test_boundary_08550(self):
        value = "x" * 8550
        self.assertEqual(bounded_text(value, 8550), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8549)

    def test_boundary_08551(self):
        value = "x" * 8551
        self.assertEqual(bounded_text(value, 8551), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8550)

    def test_boundary_08552(self):
        value = "x" * 8552
        self.assertEqual(bounded_text(value, 8552), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8551)

    def test_boundary_08553(self):
        value = "x" * 8553
        self.assertEqual(bounded_text(value, 8553), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8552)

    def test_boundary_08554(self):
        value = "x" * 8554
        self.assertEqual(bounded_text(value, 8554), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8553)

    def test_boundary_08555(self):
        value = "x" * 8555
        self.assertEqual(bounded_text(value, 8555), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8554)

    def test_boundary_08556(self):
        value = "x" * 8556
        self.assertEqual(bounded_text(value, 8556), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8555)

    def test_boundary_08557(self):
        value = "x" * 8557
        self.assertEqual(bounded_text(value, 8557), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8556)

    def test_boundary_08558(self):
        value = "x" * 8558
        self.assertEqual(bounded_text(value, 8558), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8557)

    def test_boundary_08559(self):
        value = "x" * 8559
        self.assertEqual(bounded_text(value, 8559), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8558)

    def test_boundary_08560(self):
        value = "x" * 8560
        self.assertEqual(bounded_text(value, 8560), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8559)

    def test_boundary_08561(self):
        value = "x" * 8561
        self.assertEqual(bounded_text(value, 8561), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8560)

    def test_boundary_08562(self):
        value = "x" * 8562
        self.assertEqual(bounded_text(value, 8562), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8561)

    def test_boundary_08563(self):
        value = "x" * 8563
        self.assertEqual(bounded_text(value, 8563), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8562)

    def test_boundary_08564(self):
        value = "x" * 8564
        self.assertEqual(bounded_text(value, 8564), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8563)

    def test_boundary_08565(self):
        value = "x" * 8565
        self.assertEqual(bounded_text(value, 8565), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8564)

    def test_boundary_08566(self):
        value = "x" * 8566
        self.assertEqual(bounded_text(value, 8566), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8565)

    def test_boundary_08567(self):
        value = "x" * 8567
        self.assertEqual(bounded_text(value, 8567), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8566)

    def test_boundary_08568(self):
        value = "x" * 8568
        self.assertEqual(bounded_text(value, 8568), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8567)

    def test_boundary_08569(self):
        value = "x" * 8569
        self.assertEqual(bounded_text(value, 8569), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8568)

    def test_boundary_08570(self):
        value = "x" * 8570
        self.assertEqual(bounded_text(value, 8570), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8569)

    def test_boundary_08571(self):
        value = "x" * 8571
        self.assertEqual(bounded_text(value, 8571), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8570)

    def test_boundary_08572(self):
        value = "x" * 8572
        self.assertEqual(bounded_text(value, 8572), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8571)

    def test_boundary_08573(self):
        value = "x" * 8573
        self.assertEqual(bounded_text(value, 8573), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8572)

    def test_boundary_08574(self):
        value = "x" * 8574
        self.assertEqual(bounded_text(value, 8574), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8573)

    def test_boundary_08575(self):
        value = "x" * 8575
        self.assertEqual(bounded_text(value, 8575), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8574)

    def test_boundary_08576(self):
        value = "x" * 8576
        self.assertEqual(bounded_text(value, 8576), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8575)

    def test_boundary_08577(self):
        value = "x" * 8577
        self.assertEqual(bounded_text(value, 8577), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8576)

    def test_boundary_08578(self):
        value = "x" * 8578
        self.assertEqual(bounded_text(value, 8578), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8577)

    def test_boundary_08579(self):
        value = "x" * 8579
        self.assertEqual(bounded_text(value, 8579), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8578)

    def test_boundary_08580(self):
        value = "x" * 8580
        self.assertEqual(bounded_text(value, 8580), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8579)

    def test_boundary_08581(self):
        value = "x" * 8581
        self.assertEqual(bounded_text(value, 8581), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8580)

    def test_boundary_08582(self):
        value = "x" * 8582
        self.assertEqual(bounded_text(value, 8582), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8581)

    def test_boundary_08583(self):
        value = "x" * 8583
        self.assertEqual(bounded_text(value, 8583), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8582)

    def test_boundary_08584(self):
        value = "x" * 8584
        self.assertEqual(bounded_text(value, 8584), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8583)

    def test_boundary_08585(self):
        value = "x" * 8585
        self.assertEqual(bounded_text(value, 8585), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8584)

    def test_boundary_08586(self):
        value = "x" * 8586
        self.assertEqual(bounded_text(value, 8586), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8585)

    def test_boundary_08587(self):
        value = "x" * 8587
        self.assertEqual(bounded_text(value, 8587), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8586)

    def test_boundary_08588(self):
        value = "x" * 8588
        self.assertEqual(bounded_text(value, 8588), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8587)

    def test_boundary_08589(self):
        value = "x" * 8589
        self.assertEqual(bounded_text(value, 8589), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8588)

    def test_boundary_08590(self):
        value = "x" * 8590
        self.assertEqual(bounded_text(value, 8590), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8589)

    def test_boundary_08591(self):
        value = "x" * 8591
        self.assertEqual(bounded_text(value, 8591), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8590)

    def test_boundary_08592(self):
        value = "x" * 8592
        self.assertEqual(bounded_text(value, 8592), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8591)

    def test_boundary_08593(self):
        value = "x" * 8593
        self.assertEqual(bounded_text(value, 8593), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8592)

    def test_boundary_08594(self):
        value = "x" * 8594
        self.assertEqual(bounded_text(value, 8594), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8593)

    def test_boundary_08595(self):
        value = "x" * 8595
        self.assertEqual(bounded_text(value, 8595), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8594)

    def test_boundary_08596(self):
        value = "x" * 8596
        self.assertEqual(bounded_text(value, 8596), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8595)

    def test_boundary_08597(self):
        value = "x" * 8597
        self.assertEqual(bounded_text(value, 8597), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8596)

    def test_boundary_08598(self):
        value = "x" * 8598
        self.assertEqual(bounded_text(value, 8598), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8597)

    def test_boundary_08599(self):
        value = "x" * 8599
        self.assertEqual(bounded_text(value, 8599), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8598)

    def test_boundary_08600(self):
        value = "x" * 8600
        self.assertEqual(bounded_text(value, 8600), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8599)

    def test_boundary_08601(self):
        value = "x" * 8601
        self.assertEqual(bounded_text(value, 8601), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8600)

    def test_boundary_08602(self):
        value = "x" * 8602
        self.assertEqual(bounded_text(value, 8602), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8601)

    def test_boundary_08603(self):
        value = "x" * 8603
        self.assertEqual(bounded_text(value, 8603), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8602)

    def test_boundary_08604(self):
        value = "x" * 8604
        self.assertEqual(bounded_text(value, 8604), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8603)

    def test_boundary_08605(self):
        value = "x" * 8605
        self.assertEqual(bounded_text(value, 8605), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8604)

    def test_boundary_08606(self):
        value = "x" * 8606
        self.assertEqual(bounded_text(value, 8606), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8605)

    def test_boundary_08607(self):
        value = "x" * 8607
        self.assertEqual(bounded_text(value, 8607), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8606)

    def test_boundary_08608(self):
        value = "x" * 8608
        self.assertEqual(bounded_text(value, 8608), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8607)

    def test_boundary_08609(self):
        value = "x" * 8609
        self.assertEqual(bounded_text(value, 8609), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8608)

    def test_boundary_08610(self):
        value = "x" * 8610
        self.assertEqual(bounded_text(value, 8610), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8609)

    def test_boundary_08611(self):
        value = "x" * 8611
        self.assertEqual(bounded_text(value, 8611), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8610)

    def test_boundary_08612(self):
        value = "x" * 8612
        self.assertEqual(bounded_text(value, 8612), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8611)

    def test_boundary_08613(self):
        value = "x" * 8613
        self.assertEqual(bounded_text(value, 8613), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8612)

    def test_boundary_08614(self):
        value = "x" * 8614
        self.assertEqual(bounded_text(value, 8614), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8613)

    def test_boundary_08615(self):
        value = "x" * 8615
        self.assertEqual(bounded_text(value, 8615), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8614)

    def test_boundary_08616(self):
        value = "x" * 8616
        self.assertEqual(bounded_text(value, 8616), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8615)

    def test_boundary_08617(self):
        value = "x" * 8617
        self.assertEqual(bounded_text(value, 8617), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8616)

    def test_boundary_08618(self):
        value = "x" * 8618
        self.assertEqual(bounded_text(value, 8618), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8617)

    def test_boundary_08619(self):
        value = "x" * 8619
        self.assertEqual(bounded_text(value, 8619), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8618)

    def test_boundary_08620(self):
        value = "x" * 8620
        self.assertEqual(bounded_text(value, 8620), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8619)

    def test_boundary_08621(self):
        value = "x" * 8621
        self.assertEqual(bounded_text(value, 8621), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8620)

    def test_boundary_08622(self):
        value = "x" * 8622
        self.assertEqual(bounded_text(value, 8622), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8621)

    def test_boundary_08623(self):
        value = "x" * 8623
        self.assertEqual(bounded_text(value, 8623), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8622)

    def test_boundary_08624(self):
        value = "x" * 8624
        self.assertEqual(bounded_text(value, 8624), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8623)

    def test_boundary_08625(self):
        value = "x" * 8625
        self.assertEqual(bounded_text(value, 8625), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8624)

    def test_boundary_08626(self):
        value = "x" * 8626
        self.assertEqual(bounded_text(value, 8626), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8625)

    def test_boundary_08627(self):
        value = "x" * 8627
        self.assertEqual(bounded_text(value, 8627), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8626)

    def test_boundary_08628(self):
        value = "x" * 8628
        self.assertEqual(bounded_text(value, 8628), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8627)

    def test_boundary_08629(self):
        value = "x" * 8629
        self.assertEqual(bounded_text(value, 8629), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8628)

    def test_boundary_08630(self):
        value = "x" * 8630
        self.assertEqual(bounded_text(value, 8630), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8629)

    def test_boundary_08631(self):
        value = "x" * 8631
        self.assertEqual(bounded_text(value, 8631), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8630)

    def test_boundary_08632(self):
        value = "x" * 8632
        self.assertEqual(bounded_text(value, 8632), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8631)

    def test_boundary_08633(self):
        value = "x" * 8633
        self.assertEqual(bounded_text(value, 8633), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8632)

    def test_boundary_08634(self):
        value = "x" * 8634
        self.assertEqual(bounded_text(value, 8634), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8633)

    def test_boundary_08635(self):
        value = "x" * 8635
        self.assertEqual(bounded_text(value, 8635), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8634)

    def test_boundary_08636(self):
        value = "x" * 8636
        self.assertEqual(bounded_text(value, 8636), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8635)

    def test_boundary_08637(self):
        value = "x" * 8637
        self.assertEqual(bounded_text(value, 8637), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8636)

    def test_boundary_08638(self):
        value = "x" * 8638
        self.assertEqual(bounded_text(value, 8638), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8637)

    def test_boundary_08639(self):
        value = "x" * 8639
        self.assertEqual(bounded_text(value, 8639), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8638)

    def test_boundary_08640(self):
        value = "x" * 8640
        self.assertEqual(bounded_text(value, 8640), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8639)

    def test_boundary_08641(self):
        value = "x" * 8641
        self.assertEqual(bounded_text(value, 8641), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8640)

    def test_boundary_08642(self):
        value = "x" * 8642
        self.assertEqual(bounded_text(value, 8642), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8641)

    def test_boundary_08643(self):
        value = "x" * 8643
        self.assertEqual(bounded_text(value, 8643), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8642)

    def test_boundary_08644(self):
        value = "x" * 8644
        self.assertEqual(bounded_text(value, 8644), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8643)

    def test_boundary_08645(self):
        value = "x" * 8645
        self.assertEqual(bounded_text(value, 8645), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8644)

    def test_boundary_08646(self):
        value = "x" * 8646
        self.assertEqual(bounded_text(value, 8646), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8645)

    def test_boundary_08647(self):
        value = "x" * 8647
        self.assertEqual(bounded_text(value, 8647), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8646)

    def test_boundary_08648(self):
        value = "x" * 8648
        self.assertEqual(bounded_text(value, 8648), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8647)

    def test_boundary_08649(self):
        value = "x" * 8649
        self.assertEqual(bounded_text(value, 8649), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8648)

    def test_boundary_08650(self):
        value = "x" * 8650
        self.assertEqual(bounded_text(value, 8650), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8649)

    def test_boundary_08651(self):
        value = "x" * 8651
        self.assertEqual(bounded_text(value, 8651), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8650)

    def test_boundary_08652(self):
        value = "x" * 8652
        self.assertEqual(bounded_text(value, 8652), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8651)

    def test_boundary_08653(self):
        value = "x" * 8653
        self.assertEqual(bounded_text(value, 8653), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8652)

    def test_boundary_08654(self):
        value = "x" * 8654
        self.assertEqual(bounded_text(value, 8654), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8653)

    def test_boundary_08655(self):
        value = "x" * 8655
        self.assertEqual(bounded_text(value, 8655), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8654)

    def test_boundary_08656(self):
        value = "x" * 8656
        self.assertEqual(bounded_text(value, 8656), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8655)

    def test_boundary_08657(self):
        value = "x" * 8657
        self.assertEqual(bounded_text(value, 8657), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8656)

    def test_boundary_08658(self):
        value = "x" * 8658
        self.assertEqual(bounded_text(value, 8658), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8657)

    def test_boundary_08659(self):
        value = "x" * 8659
        self.assertEqual(bounded_text(value, 8659), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8658)

    def test_boundary_08660(self):
        value = "x" * 8660
        self.assertEqual(bounded_text(value, 8660), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8659)

    def test_boundary_08661(self):
        value = "x" * 8661
        self.assertEqual(bounded_text(value, 8661), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8660)

    def test_boundary_08662(self):
        value = "x" * 8662
        self.assertEqual(bounded_text(value, 8662), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8661)

    def test_boundary_08663(self):
        value = "x" * 8663
        self.assertEqual(bounded_text(value, 8663), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8662)

    def test_boundary_08664(self):
        value = "x" * 8664
        self.assertEqual(bounded_text(value, 8664), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8663)

    def test_boundary_08665(self):
        value = "x" * 8665
        self.assertEqual(bounded_text(value, 8665), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8664)

    def test_boundary_08666(self):
        value = "x" * 8666
        self.assertEqual(bounded_text(value, 8666), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8665)

    def test_boundary_08667(self):
        value = "x" * 8667
        self.assertEqual(bounded_text(value, 8667), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8666)

    def test_boundary_08668(self):
        value = "x" * 8668
        self.assertEqual(bounded_text(value, 8668), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8667)

    def test_boundary_08669(self):
        value = "x" * 8669
        self.assertEqual(bounded_text(value, 8669), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8668)

    def test_boundary_08670(self):
        value = "x" * 8670
        self.assertEqual(bounded_text(value, 8670), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8669)

    def test_boundary_08671(self):
        value = "x" * 8671
        self.assertEqual(bounded_text(value, 8671), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8670)

    def test_boundary_08672(self):
        value = "x" * 8672
        self.assertEqual(bounded_text(value, 8672), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8671)

    def test_boundary_08673(self):
        value = "x" * 8673
        self.assertEqual(bounded_text(value, 8673), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8672)

    def test_boundary_08674(self):
        value = "x" * 8674
        self.assertEqual(bounded_text(value, 8674), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8673)

    def test_boundary_08675(self):
        value = "x" * 8675
        self.assertEqual(bounded_text(value, 8675), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8674)

    def test_boundary_08676(self):
        value = "x" * 8676
        self.assertEqual(bounded_text(value, 8676), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8675)

    def test_boundary_08677(self):
        value = "x" * 8677
        self.assertEqual(bounded_text(value, 8677), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8676)

    def test_boundary_08678(self):
        value = "x" * 8678
        self.assertEqual(bounded_text(value, 8678), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8677)

    def test_boundary_08679(self):
        value = "x" * 8679
        self.assertEqual(bounded_text(value, 8679), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8678)

    def test_boundary_08680(self):
        value = "x" * 8680
        self.assertEqual(bounded_text(value, 8680), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8679)

    def test_boundary_08681(self):
        value = "x" * 8681
        self.assertEqual(bounded_text(value, 8681), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8680)

    def test_boundary_08682(self):
        value = "x" * 8682
        self.assertEqual(bounded_text(value, 8682), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8681)

    def test_boundary_08683(self):
        value = "x" * 8683
        self.assertEqual(bounded_text(value, 8683), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8682)

    def test_boundary_08684(self):
        value = "x" * 8684
        self.assertEqual(bounded_text(value, 8684), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8683)

    def test_boundary_08685(self):
        value = "x" * 8685
        self.assertEqual(bounded_text(value, 8685), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8684)

    def test_boundary_08686(self):
        value = "x" * 8686
        self.assertEqual(bounded_text(value, 8686), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8685)

    def test_boundary_08687(self):
        value = "x" * 8687
        self.assertEqual(bounded_text(value, 8687), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8686)

    def test_boundary_08688(self):
        value = "x" * 8688
        self.assertEqual(bounded_text(value, 8688), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8687)

    def test_boundary_08689(self):
        value = "x" * 8689
        self.assertEqual(bounded_text(value, 8689), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8688)

    def test_boundary_08690(self):
        value = "x" * 8690
        self.assertEqual(bounded_text(value, 8690), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8689)

    def test_boundary_08691(self):
        value = "x" * 8691
        self.assertEqual(bounded_text(value, 8691), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8690)

    def test_boundary_08692(self):
        value = "x" * 8692
        self.assertEqual(bounded_text(value, 8692), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8691)

    def test_boundary_08693(self):
        value = "x" * 8693
        self.assertEqual(bounded_text(value, 8693), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8692)

    def test_boundary_08694(self):
        value = "x" * 8694
        self.assertEqual(bounded_text(value, 8694), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8693)

    def test_boundary_08695(self):
        value = "x" * 8695
        self.assertEqual(bounded_text(value, 8695), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8694)

    def test_boundary_08696(self):
        value = "x" * 8696
        self.assertEqual(bounded_text(value, 8696), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8695)

    def test_boundary_08697(self):
        value = "x" * 8697
        self.assertEqual(bounded_text(value, 8697), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8696)

    def test_boundary_08698(self):
        value = "x" * 8698
        self.assertEqual(bounded_text(value, 8698), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8697)

    def test_boundary_08699(self):
        value = "x" * 8699
        self.assertEqual(bounded_text(value, 8699), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8698)

    def test_boundary_08700(self):
        value = "x" * 8700
        self.assertEqual(bounded_text(value, 8700), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8699)

    def test_boundary_08701(self):
        value = "x" * 8701
        self.assertEqual(bounded_text(value, 8701), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8700)

    def test_boundary_08702(self):
        value = "x" * 8702
        self.assertEqual(bounded_text(value, 8702), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8701)

    def test_boundary_08703(self):
        value = "x" * 8703
        self.assertEqual(bounded_text(value, 8703), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8702)

    def test_boundary_08704(self):
        value = "x" * 8704
        self.assertEqual(bounded_text(value, 8704), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8703)

    def test_boundary_08705(self):
        value = "x" * 8705
        self.assertEqual(bounded_text(value, 8705), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8704)

    def test_boundary_08706(self):
        value = "x" * 8706
        self.assertEqual(bounded_text(value, 8706), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8705)

    def test_boundary_08707(self):
        value = "x" * 8707
        self.assertEqual(bounded_text(value, 8707), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8706)

    def test_boundary_08708(self):
        value = "x" * 8708
        self.assertEqual(bounded_text(value, 8708), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8707)

    def test_boundary_08709(self):
        value = "x" * 8709
        self.assertEqual(bounded_text(value, 8709), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8708)

    def test_boundary_08710(self):
        value = "x" * 8710
        self.assertEqual(bounded_text(value, 8710), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8709)

    def test_boundary_08711(self):
        value = "x" * 8711
        self.assertEqual(bounded_text(value, 8711), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8710)

    def test_boundary_08712(self):
        value = "x" * 8712
        self.assertEqual(bounded_text(value, 8712), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8711)

    def test_boundary_08713(self):
        value = "x" * 8713
        self.assertEqual(bounded_text(value, 8713), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8712)

    def test_boundary_08714(self):
        value = "x" * 8714
        self.assertEqual(bounded_text(value, 8714), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8713)

    def test_boundary_08715(self):
        value = "x" * 8715
        self.assertEqual(bounded_text(value, 8715), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8714)

    def test_boundary_08716(self):
        value = "x" * 8716
        self.assertEqual(bounded_text(value, 8716), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8715)

    def test_boundary_08717(self):
        value = "x" * 8717
        self.assertEqual(bounded_text(value, 8717), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8716)

    def test_boundary_08718(self):
        value = "x" * 8718
        self.assertEqual(bounded_text(value, 8718), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8717)

    def test_boundary_08719(self):
        value = "x" * 8719
        self.assertEqual(bounded_text(value, 8719), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8718)

    def test_boundary_08720(self):
        value = "x" * 8720
        self.assertEqual(bounded_text(value, 8720), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8719)

    def test_boundary_08721(self):
        value = "x" * 8721
        self.assertEqual(bounded_text(value, 8721), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8720)

    def test_boundary_08722(self):
        value = "x" * 8722
        self.assertEqual(bounded_text(value, 8722), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8721)

    def test_boundary_08723(self):
        value = "x" * 8723
        self.assertEqual(bounded_text(value, 8723), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8722)

    def test_boundary_08724(self):
        value = "x" * 8724
        self.assertEqual(bounded_text(value, 8724), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8723)

    def test_boundary_08725(self):
        value = "x" * 8725
        self.assertEqual(bounded_text(value, 8725), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8724)

    def test_boundary_08726(self):
        value = "x" * 8726
        self.assertEqual(bounded_text(value, 8726), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8725)

    def test_boundary_08727(self):
        value = "x" * 8727
        self.assertEqual(bounded_text(value, 8727), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8726)

    def test_boundary_08728(self):
        value = "x" * 8728
        self.assertEqual(bounded_text(value, 8728), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8727)

    def test_boundary_08729(self):
        value = "x" * 8729
        self.assertEqual(bounded_text(value, 8729), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8728)

    def test_boundary_08730(self):
        value = "x" * 8730
        self.assertEqual(bounded_text(value, 8730), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8729)

    def test_boundary_08731(self):
        value = "x" * 8731
        self.assertEqual(bounded_text(value, 8731), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8730)

    def test_boundary_08732(self):
        value = "x" * 8732
        self.assertEqual(bounded_text(value, 8732), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8731)

    def test_boundary_08733(self):
        value = "x" * 8733
        self.assertEqual(bounded_text(value, 8733), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8732)

    def test_boundary_08734(self):
        value = "x" * 8734
        self.assertEqual(bounded_text(value, 8734), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8733)

    def test_boundary_08735(self):
        value = "x" * 8735
        self.assertEqual(bounded_text(value, 8735), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8734)

    def test_boundary_08736(self):
        value = "x" * 8736
        self.assertEqual(bounded_text(value, 8736), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8735)

    def test_boundary_08737(self):
        value = "x" * 8737
        self.assertEqual(bounded_text(value, 8737), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8736)

    def test_boundary_08738(self):
        value = "x" * 8738
        self.assertEqual(bounded_text(value, 8738), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8737)

    def test_boundary_08739(self):
        value = "x" * 8739
        self.assertEqual(bounded_text(value, 8739), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8738)

    def test_boundary_08740(self):
        value = "x" * 8740
        self.assertEqual(bounded_text(value, 8740), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8739)

    def test_boundary_08741(self):
        value = "x" * 8741
        self.assertEqual(bounded_text(value, 8741), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8740)

    def test_boundary_08742(self):
        value = "x" * 8742
        self.assertEqual(bounded_text(value, 8742), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8741)

    def test_boundary_08743(self):
        value = "x" * 8743
        self.assertEqual(bounded_text(value, 8743), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8742)

    def test_boundary_08744(self):
        value = "x" * 8744
        self.assertEqual(bounded_text(value, 8744), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8743)

    def test_boundary_08745(self):
        value = "x" * 8745
        self.assertEqual(bounded_text(value, 8745), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8744)

    def test_boundary_08746(self):
        value = "x" * 8746
        self.assertEqual(bounded_text(value, 8746), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8745)

    def test_boundary_08747(self):
        value = "x" * 8747
        self.assertEqual(bounded_text(value, 8747), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8746)

    def test_boundary_08748(self):
        value = "x" * 8748
        self.assertEqual(bounded_text(value, 8748), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8747)

    def test_boundary_08749(self):
        value = "x" * 8749
        self.assertEqual(bounded_text(value, 8749), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8748)

    def test_boundary_08750(self):
        value = "x" * 8750
        self.assertEqual(bounded_text(value, 8750), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8749)

    def test_boundary_08751(self):
        value = "x" * 8751
        self.assertEqual(bounded_text(value, 8751), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8750)

    def test_boundary_08752(self):
        value = "x" * 8752
        self.assertEqual(bounded_text(value, 8752), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8751)

    def test_boundary_08753(self):
        value = "x" * 8753
        self.assertEqual(bounded_text(value, 8753), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8752)

    def test_boundary_08754(self):
        value = "x" * 8754
        self.assertEqual(bounded_text(value, 8754), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8753)

    def test_boundary_08755(self):
        value = "x" * 8755
        self.assertEqual(bounded_text(value, 8755), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8754)

    def test_boundary_08756(self):
        value = "x" * 8756
        self.assertEqual(bounded_text(value, 8756), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8755)

    def test_boundary_08757(self):
        value = "x" * 8757
        self.assertEqual(bounded_text(value, 8757), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8756)

    def test_boundary_08758(self):
        value = "x" * 8758
        self.assertEqual(bounded_text(value, 8758), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8757)

    def test_boundary_08759(self):
        value = "x" * 8759
        self.assertEqual(bounded_text(value, 8759), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8758)

    def test_boundary_08760(self):
        value = "x" * 8760
        self.assertEqual(bounded_text(value, 8760), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8759)

    def test_boundary_08761(self):
        value = "x" * 8761
        self.assertEqual(bounded_text(value, 8761), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8760)

    def test_boundary_08762(self):
        value = "x" * 8762
        self.assertEqual(bounded_text(value, 8762), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8761)

    def test_boundary_08763(self):
        value = "x" * 8763
        self.assertEqual(bounded_text(value, 8763), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8762)

    def test_boundary_08764(self):
        value = "x" * 8764
        self.assertEqual(bounded_text(value, 8764), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8763)

    def test_boundary_08765(self):
        value = "x" * 8765
        self.assertEqual(bounded_text(value, 8765), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8764)

    def test_boundary_08766(self):
        value = "x" * 8766
        self.assertEqual(bounded_text(value, 8766), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8765)

    def test_boundary_08767(self):
        value = "x" * 8767
        self.assertEqual(bounded_text(value, 8767), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8766)

    def test_boundary_08768(self):
        value = "x" * 8768
        self.assertEqual(bounded_text(value, 8768), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8767)

    def test_boundary_08769(self):
        value = "x" * 8769
        self.assertEqual(bounded_text(value, 8769), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8768)

    def test_boundary_08770(self):
        value = "x" * 8770
        self.assertEqual(bounded_text(value, 8770), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8769)

    def test_boundary_08771(self):
        value = "x" * 8771
        self.assertEqual(bounded_text(value, 8771), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8770)

    def test_boundary_08772(self):
        value = "x" * 8772
        self.assertEqual(bounded_text(value, 8772), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8771)

    def test_boundary_08773(self):
        value = "x" * 8773
        self.assertEqual(bounded_text(value, 8773), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8772)

    def test_boundary_08774(self):
        value = "x" * 8774
        self.assertEqual(bounded_text(value, 8774), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8773)

    def test_boundary_08775(self):
        value = "x" * 8775
        self.assertEqual(bounded_text(value, 8775), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8774)

    def test_boundary_08776(self):
        value = "x" * 8776
        self.assertEqual(bounded_text(value, 8776), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8775)

    def test_boundary_08777(self):
        value = "x" * 8777
        self.assertEqual(bounded_text(value, 8777), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8776)

    def test_boundary_08778(self):
        value = "x" * 8778
        self.assertEqual(bounded_text(value, 8778), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8777)

    def test_boundary_08779(self):
        value = "x" * 8779
        self.assertEqual(bounded_text(value, 8779), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8778)

    def test_boundary_08780(self):
        value = "x" * 8780
        self.assertEqual(bounded_text(value, 8780), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8779)

    def test_boundary_08781(self):
        value = "x" * 8781
        self.assertEqual(bounded_text(value, 8781), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8780)

    def test_boundary_08782(self):
        value = "x" * 8782
        self.assertEqual(bounded_text(value, 8782), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8781)

    def test_boundary_08783(self):
        value = "x" * 8783
        self.assertEqual(bounded_text(value, 8783), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8782)

    def test_boundary_08784(self):
        value = "x" * 8784
        self.assertEqual(bounded_text(value, 8784), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8783)

    def test_boundary_08785(self):
        value = "x" * 8785
        self.assertEqual(bounded_text(value, 8785), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8784)

    def test_boundary_08786(self):
        value = "x" * 8786
        self.assertEqual(bounded_text(value, 8786), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8785)

    def test_boundary_08787(self):
        value = "x" * 8787
        self.assertEqual(bounded_text(value, 8787), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8786)

    def test_boundary_08788(self):
        value = "x" * 8788
        self.assertEqual(bounded_text(value, 8788), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8787)

    def test_boundary_08789(self):
        value = "x" * 8789
        self.assertEqual(bounded_text(value, 8789), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8788)

    def test_boundary_08790(self):
        value = "x" * 8790
        self.assertEqual(bounded_text(value, 8790), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8789)

    def test_boundary_08791(self):
        value = "x" * 8791
        self.assertEqual(bounded_text(value, 8791), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8790)

    def test_boundary_08792(self):
        value = "x" * 8792
        self.assertEqual(bounded_text(value, 8792), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8791)

    def test_boundary_08793(self):
        value = "x" * 8793
        self.assertEqual(bounded_text(value, 8793), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8792)

    def test_boundary_08794(self):
        value = "x" * 8794
        self.assertEqual(bounded_text(value, 8794), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8793)

    def test_boundary_08795(self):
        value = "x" * 8795
        self.assertEqual(bounded_text(value, 8795), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8794)

    def test_boundary_08796(self):
        value = "x" * 8796
        self.assertEqual(bounded_text(value, 8796), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8795)

    def test_boundary_08797(self):
        value = "x" * 8797
        self.assertEqual(bounded_text(value, 8797), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8796)

    def test_boundary_08798(self):
        value = "x" * 8798
        self.assertEqual(bounded_text(value, 8798), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8797)

    def test_boundary_08799(self):
        value = "x" * 8799
        self.assertEqual(bounded_text(value, 8799), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8798)

    def test_boundary_08800(self):
        value = "x" * 8800
        self.assertEqual(bounded_text(value, 8800), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8799)

