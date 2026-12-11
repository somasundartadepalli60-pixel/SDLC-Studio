"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_04401(self):
        value = "x" * 4401
        self.assertEqual(bounded_text(value, 4401), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4400)

    def test_boundary_04402(self):
        value = "x" * 4402
        self.assertEqual(bounded_text(value, 4402), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4401)

    def test_boundary_04403(self):
        value = "x" * 4403
        self.assertEqual(bounded_text(value, 4403), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4402)

    def test_boundary_04404(self):
        value = "x" * 4404
        self.assertEqual(bounded_text(value, 4404), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4403)

    def test_boundary_04405(self):
        value = "x" * 4405
        self.assertEqual(bounded_text(value, 4405), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4404)

    def test_boundary_04406(self):
        value = "x" * 4406
        self.assertEqual(bounded_text(value, 4406), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4405)

    def test_boundary_04407(self):
        value = "x" * 4407
        self.assertEqual(bounded_text(value, 4407), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4406)

    def test_boundary_04408(self):
        value = "x" * 4408
        self.assertEqual(bounded_text(value, 4408), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4407)

    def test_boundary_04409(self):
        value = "x" * 4409
        self.assertEqual(bounded_text(value, 4409), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4408)

    def test_boundary_04410(self):
        value = "x" * 4410
        self.assertEqual(bounded_text(value, 4410), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4409)

    def test_boundary_04411(self):
        value = "x" * 4411
        self.assertEqual(bounded_text(value, 4411), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4410)

    def test_boundary_04412(self):
        value = "x" * 4412
        self.assertEqual(bounded_text(value, 4412), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4411)

    def test_boundary_04413(self):
        value = "x" * 4413
        self.assertEqual(bounded_text(value, 4413), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4412)

    def test_boundary_04414(self):
        value = "x" * 4414
        self.assertEqual(bounded_text(value, 4414), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4413)

    def test_boundary_04415(self):
        value = "x" * 4415
        self.assertEqual(bounded_text(value, 4415), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4414)

    def test_boundary_04416(self):
        value = "x" * 4416
        self.assertEqual(bounded_text(value, 4416), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4415)

    def test_boundary_04417(self):
        value = "x" * 4417
        self.assertEqual(bounded_text(value, 4417), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4416)

    def test_boundary_04418(self):
        value = "x" * 4418
        self.assertEqual(bounded_text(value, 4418), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4417)

    def test_boundary_04419(self):
        value = "x" * 4419
        self.assertEqual(bounded_text(value, 4419), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4418)

    def test_boundary_04420(self):
        value = "x" * 4420
        self.assertEqual(bounded_text(value, 4420), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4419)

    def test_boundary_04421(self):
        value = "x" * 4421
        self.assertEqual(bounded_text(value, 4421), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4420)

    def test_boundary_04422(self):
        value = "x" * 4422
        self.assertEqual(bounded_text(value, 4422), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4421)

    def test_boundary_04423(self):
        value = "x" * 4423
        self.assertEqual(bounded_text(value, 4423), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4422)

    def test_boundary_04424(self):
        value = "x" * 4424
        self.assertEqual(bounded_text(value, 4424), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4423)

    def test_boundary_04425(self):
        value = "x" * 4425
        self.assertEqual(bounded_text(value, 4425), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4424)

    def test_boundary_04426(self):
        value = "x" * 4426
        self.assertEqual(bounded_text(value, 4426), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4425)

    def test_boundary_04427(self):
        value = "x" * 4427
        self.assertEqual(bounded_text(value, 4427), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4426)

    def test_boundary_04428(self):
        value = "x" * 4428
        self.assertEqual(bounded_text(value, 4428), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4427)

    def test_boundary_04429(self):
        value = "x" * 4429
        self.assertEqual(bounded_text(value, 4429), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4428)

    def test_boundary_04430(self):
        value = "x" * 4430
        self.assertEqual(bounded_text(value, 4430), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4429)

    def test_boundary_04431(self):
        value = "x" * 4431
        self.assertEqual(bounded_text(value, 4431), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4430)

    def test_boundary_04432(self):
        value = "x" * 4432
        self.assertEqual(bounded_text(value, 4432), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4431)

    def test_boundary_04433(self):
        value = "x" * 4433
        self.assertEqual(bounded_text(value, 4433), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4432)

    def test_boundary_04434(self):
        value = "x" * 4434
        self.assertEqual(bounded_text(value, 4434), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4433)

    def test_boundary_04435(self):
        value = "x" * 4435
        self.assertEqual(bounded_text(value, 4435), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4434)

    def test_boundary_04436(self):
        value = "x" * 4436
        self.assertEqual(bounded_text(value, 4436), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4435)

    def test_boundary_04437(self):
        value = "x" * 4437
        self.assertEqual(bounded_text(value, 4437), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4436)

    def test_boundary_04438(self):
        value = "x" * 4438
        self.assertEqual(bounded_text(value, 4438), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4437)

    def test_boundary_04439(self):
        value = "x" * 4439
        self.assertEqual(bounded_text(value, 4439), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4438)

    def test_boundary_04440(self):
        value = "x" * 4440
        self.assertEqual(bounded_text(value, 4440), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4439)

    def test_boundary_04441(self):
        value = "x" * 4441
        self.assertEqual(bounded_text(value, 4441), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4440)

    def test_boundary_04442(self):
        value = "x" * 4442
        self.assertEqual(bounded_text(value, 4442), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4441)

    def test_boundary_04443(self):
        value = "x" * 4443
        self.assertEqual(bounded_text(value, 4443), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4442)

    def test_boundary_04444(self):
        value = "x" * 4444
        self.assertEqual(bounded_text(value, 4444), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4443)

    def test_boundary_04445(self):
        value = "x" * 4445
        self.assertEqual(bounded_text(value, 4445), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4444)

    def test_boundary_04446(self):
        value = "x" * 4446
        self.assertEqual(bounded_text(value, 4446), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4445)

    def test_boundary_04447(self):
        value = "x" * 4447
        self.assertEqual(bounded_text(value, 4447), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4446)

    def test_boundary_04448(self):
        value = "x" * 4448
        self.assertEqual(bounded_text(value, 4448), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4447)

    def test_boundary_04449(self):
        value = "x" * 4449
        self.assertEqual(bounded_text(value, 4449), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4448)

    def test_boundary_04450(self):
        value = "x" * 4450
        self.assertEqual(bounded_text(value, 4450), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4449)

    def test_boundary_04451(self):
        value = "x" * 4451
        self.assertEqual(bounded_text(value, 4451), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4450)

    def test_boundary_04452(self):
        value = "x" * 4452
        self.assertEqual(bounded_text(value, 4452), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4451)

    def test_boundary_04453(self):
        value = "x" * 4453
        self.assertEqual(bounded_text(value, 4453), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4452)

    def test_boundary_04454(self):
        value = "x" * 4454
        self.assertEqual(bounded_text(value, 4454), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4453)

    def test_boundary_04455(self):
        value = "x" * 4455
        self.assertEqual(bounded_text(value, 4455), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4454)

    def test_boundary_04456(self):
        value = "x" * 4456
        self.assertEqual(bounded_text(value, 4456), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4455)

    def test_boundary_04457(self):
        value = "x" * 4457
        self.assertEqual(bounded_text(value, 4457), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4456)

    def test_boundary_04458(self):
        value = "x" * 4458
        self.assertEqual(bounded_text(value, 4458), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4457)

    def test_boundary_04459(self):
        value = "x" * 4459
        self.assertEqual(bounded_text(value, 4459), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4458)

    def test_boundary_04460(self):
        value = "x" * 4460
        self.assertEqual(bounded_text(value, 4460), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4459)

    def test_boundary_04461(self):
        value = "x" * 4461
        self.assertEqual(bounded_text(value, 4461), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4460)

    def test_boundary_04462(self):
        value = "x" * 4462
        self.assertEqual(bounded_text(value, 4462), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4461)

    def test_boundary_04463(self):
        value = "x" * 4463
        self.assertEqual(bounded_text(value, 4463), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4462)

    def test_boundary_04464(self):
        value = "x" * 4464
        self.assertEqual(bounded_text(value, 4464), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4463)

    def test_boundary_04465(self):
        value = "x" * 4465
        self.assertEqual(bounded_text(value, 4465), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4464)

    def test_boundary_04466(self):
        value = "x" * 4466
        self.assertEqual(bounded_text(value, 4466), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4465)

    def test_boundary_04467(self):
        value = "x" * 4467
        self.assertEqual(bounded_text(value, 4467), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4466)

    def test_boundary_04468(self):
        value = "x" * 4468
        self.assertEqual(bounded_text(value, 4468), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4467)

    def test_boundary_04469(self):
        value = "x" * 4469
        self.assertEqual(bounded_text(value, 4469), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4468)

    def test_boundary_04470(self):
        value = "x" * 4470
        self.assertEqual(bounded_text(value, 4470), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4469)

    def test_boundary_04471(self):
        value = "x" * 4471
        self.assertEqual(bounded_text(value, 4471), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4470)

    def test_boundary_04472(self):
        value = "x" * 4472
        self.assertEqual(bounded_text(value, 4472), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4471)

    def test_boundary_04473(self):
        value = "x" * 4473
        self.assertEqual(bounded_text(value, 4473), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4472)

    def test_boundary_04474(self):
        value = "x" * 4474
        self.assertEqual(bounded_text(value, 4474), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4473)

    def test_boundary_04475(self):
        value = "x" * 4475
        self.assertEqual(bounded_text(value, 4475), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4474)

    def test_boundary_04476(self):
        value = "x" * 4476
        self.assertEqual(bounded_text(value, 4476), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4475)

    def test_boundary_04477(self):
        value = "x" * 4477
        self.assertEqual(bounded_text(value, 4477), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4476)

    def test_boundary_04478(self):
        value = "x" * 4478
        self.assertEqual(bounded_text(value, 4478), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4477)

    def test_boundary_04479(self):
        value = "x" * 4479
        self.assertEqual(bounded_text(value, 4479), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4478)

    def test_boundary_04480(self):
        value = "x" * 4480
        self.assertEqual(bounded_text(value, 4480), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4479)

    def test_boundary_04481(self):
        value = "x" * 4481
        self.assertEqual(bounded_text(value, 4481), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4480)

    def test_boundary_04482(self):
        value = "x" * 4482
        self.assertEqual(bounded_text(value, 4482), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4481)

    def test_boundary_04483(self):
        value = "x" * 4483
        self.assertEqual(bounded_text(value, 4483), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4482)

    def test_boundary_04484(self):
        value = "x" * 4484
        self.assertEqual(bounded_text(value, 4484), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4483)

    def test_boundary_04485(self):
        value = "x" * 4485
        self.assertEqual(bounded_text(value, 4485), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4484)

    def test_boundary_04486(self):
        value = "x" * 4486
        self.assertEqual(bounded_text(value, 4486), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4485)

    def test_boundary_04487(self):
        value = "x" * 4487
        self.assertEqual(bounded_text(value, 4487), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4486)

    def test_boundary_04488(self):
        value = "x" * 4488
        self.assertEqual(bounded_text(value, 4488), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4487)

    def test_boundary_04489(self):
        value = "x" * 4489
        self.assertEqual(bounded_text(value, 4489), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4488)

    def test_boundary_04490(self):
        value = "x" * 4490
        self.assertEqual(bounded_text(value, 4490), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4489)

    def test_boundary_04491(self):
        value = "x" * 4491
        self.assertEqual(bounded_text(value, 4491), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4490)

    def test_boundary_04492(self):
        value = "x" * 4492
        self.assertEqual(bounded_text(value, 4492), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4491)

    def test_boundary_04493(self):
        value = "x" * 4493
        self.assertEqual(bounded_text(value, 4493), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4492)

    def test_boundary_04494(self):
        value = "x" * 4494
        self.assertEqual(bounded_text(value, 4494), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4493)

    def test_boundary_04495(self):
        value = "x" * 4495
        self.assertEqual(bounded_text(value, 4495), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4494)

    def test_boundary_04496(self):
        value = "x" * 4496
        self.assertEqual(bounded_text(value, 4496), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4495)

    def test_boundary_04497(self):
        value = "x" * 4497
        self.assertEqual(bounded_text(value, 4497), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4496)

    def test_boundary_04498(self):
        value = "x" * 4498
        self.assertEqual(bounded_text(value, 4498), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4497)

    def test_boundary_04499(self):
        value = "x" * 4499
        self.assertEqual(bounded_text(value, 4499), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4498)

    def test_boundary_04500(self):
        value = "x" * 4500
        self.assertEqual(bounded_text(value, 4500), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4499)

    def test_boundary_04501(self):
        value = "x" * 4501
        self.assertEqual(bounded_text(value, 4501), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4500)

    def test_boundary_04502(self):
        value = "x" * 4502
        self.assertEqual(bounded_text(value, 4502), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4501)

    def test_boundary_04503(self):
        value = "x" * 4503
        self.assertEqual(bounded_text(value, 4503), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4502)

    def test_boundary_04504(self):
        value = "x" * 4504
        self.assertEqual(bounded_text(value, 4504), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4503)

    def test_boundary_04505(self):
        value = "x" * 4505
        self.assertEqual(bounded_text(value, 4505), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4504)

    def test_boundary_04506(self):
        value = "x" * 4506
        self.assertEqual(bounded_text(value, 4506), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4505)

    def test_boundary_04507(self):
        value = "x" * 4507
        self.assertEqual(bounded_text(value, 4507), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4506)

    def test_boundary_04508(self):
        value = "x" * 4508
        self.assertEqual(bounded_text(value, 4508), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4507)

    def test_boundary_04509(self):
        value = "x" * 4509
        self.assertEqual(bounded_text(value, 4509), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4508)

    def test_boundary_04510(self):
        value = "x" * 4510
        self.assertEqual(bounded_text(value, 4510), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4509)

    def test_boundary_04511(self):
        value = "x" * 4511
        self.assertEqual(bounded_text(value, 4511), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4510)

    def test_boundary_04512(self):
        value = "x" * 4512
        self.assertEqual(bounded_text(value, 4512), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4511)

    def test_boundary_04513(self):
        value = "x" * 4513
        self.assertEqual(bounded_text(value, 4513), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4512)

    def test_boundary_04514(self):
        value = "x" * 4514
        self.assertEqual(bounded_text(value, 4514), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4513)

    def test_boundary_04515(self):
        value = "x" * 4515
        self.assertEqual(bounded_text(value, 4515), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4514)

    def test_boundary_04516(self):
        value = "x" * 4516
        self.assertEqual(bounded_text(value, 4516), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4515)

    def test_boundary_04517(self):
        value = "x" * 4517
        self.assertEqual(bounded_text(value, 4517), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4516)

    def test_boundary_04518(self):
        value = "x" * 4518
        self.assertEqual(bounded_text(value, 4518), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4517)

    def test_boundary_04519(self):
        value = "x" * 4519
        self.assertEqual(bounded_text(value, 4519), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4518)

    def test_boundary_04520(self):
        value = "x" * 4520
        self.assertEqual(bounded_text(value, 4520), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4519)

    def test_boundary_04521(self):
        value = "x" * 4521
        self.assertEqual(bounded_text(value, 4521), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4520)

    def test_boundary_04522(self):
        value = "x" * 4522
        self.assertEqual(bounded_text(value, 4522), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4521)

    def test_boundary_04523(self):
        value = "x" * 4523
        self.assertEqual(bounded_text(value, 4523), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4522)

    def test_boundary_04524(self):
        value = "x" * 4524
        self.assertEqual(bounded_text(value, 4524), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4523)

    def test_boundary_04525(self):
        value = "x" * 4525
        self.assertEqual(bounded_text(value, 4525), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4524)

    def test_boundary_04526(self):
        value = "x" * 4526
        self.assertEqual(bounded_text(value, 4526), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4525)

    def test_boundary_04527(self):
        value = "x" * 4527
        self.assertEqual(bounded_text(value, 4527), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4526)

    def test_boundary_04528(self):
        value = "x" * 4528
        self.assertEqual(bounded_text(value, 4528), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4527)

    def test_boundary_04529(self):
        value = "x" * 4529
        self.assertEqual(bounded_text(value, 4529), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4528)

    def test_boundary_04530(self):
        value = "x" * 4530
        self.assertEqual(bounded_text(value, 4530), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4529)

    def test_boundary_04531(self):
        value = "x" * 4531
        self.assertEqual(bounded_text(value, 4531), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4530)

    def test_boundary_04532(self):
        value = "x" * 4532
        self.assertEqual(bounded_text(value, 4532), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4531)

    def test_boundary_04533(self):
        value = "x" * 4533
        self.assertEqual(bounded_text(value, 4533), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4532)

    def test_boundary_04534(self):
        value = "x" * 4534
        self.assertEqual(bounded_text(value, 4534), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4533)

    def test_boundary_04535(self):
        value = "x" * 4535
        self.assertEqual(bounded_text(value, 4535), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4534)

    def test_boundary_04536(self):
        value = "x" * 4536
        self.assertEqual(bounded_text(value, 4536), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4535)

    def test_boundary_04537(self):
        value = "x" * 4537
        self.assertEqual(bounded_text(value, 4537), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4536)

    def test_boundary_04538(self):
        value = "x" * 4538
        self.assertEqual(bounded_text(value, 4538), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4537)

    def test_boundary_04539(self):
        value = "x" * 4539
        self.assertEqual(bounded_text(value, 4539), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4538)

    def test_boundary_04540(self):
        value = "x" * 4540
        self.assertEqual(bounded_text(value, 4540), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4539)

    def test_boundary_04541(self):
        value = "x" * 4541
        self.assertEqual(bounded_text(value, 4541), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4540)

    def test_boundary_04542(self):
        value = "x" * 4542
        self.assertEqual(bounded_text(value, 4542), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4541)

    def test_boundary_04543(self):
        value = "x" * 4543
        self.assertEqual(bounded_text(value, 4543), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4542)

    def test_boundary_04544(self):
        value = "x" * 4544
        self.assertEqual(bounded_text(value, 4544), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4543)

    def test_boundary_04545(self):
        value = "x" * 4545
        self.assertEqual(bounded_text(value, 4545), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4544)

    def test_boundary_04546(self):
        value = "x" * 4546
        self.assertEqual(bounded_text(value, 4546), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4545)

    def test_boundary_04547(self):
        value = "x" * 4547
        self.assertEqual(bounded_text(value, 4547), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4546)

    def test_boundary_04548(self):
        value = "x" * 4548
        self.assertEqual(bounded_text(value, 4548), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4547)

    def test_boundary_04549(self):
        value = "x" * 4549
        self.assertEqual(bounded_text(value, 4549), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4548)

    def test_boundary_04550(self):
        value = "x" * 4550
        self.assertEqual(bounded_text(value, 4550), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4549)

    def test_boundary_04551(self):
        value = "x" * 4551
        self.assertEqual(bounded_text(value, 4551), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4550)

    def test_boundary_04552(self):
        value = "x" * 4552
        self.assertEqual(bounded_text(value, 4552), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4551)

    def test_boundary_04553(self):
        value = "x" * 4553
        self.assertEqual(bounded_text(value, 4553), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4552)

    def test_boundary_04554(self):
        value = "x" * 4554
        self.assertEqual(bounded_text(value, 4554), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4553)

    def test_boundary_04555(self):
        value = "x" * 4555
        self.assertEqual(bounded_text(value, 4555), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4554)

    def test_boundary_04556(self):
        value = "x" * 4556
        self.assertEqual(bounded_text(value, 4556), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4555)

    def test_boundary_04557(self):
        value = "x" * 4557
        self.assertEqual(bounded_text(value, 4557), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4556)

    def test_boundary_04558(self):
        value = "x" * 4558
        self.assertEqual(bounded_text(value, 4558), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4557)

    def test_boundary_04559(self):
        value = "x" * 4559
        self.assertEqual(bounded_text(value, 4559), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4558)

    def test_boundary_04560(self):
        value = "x" * 4560
        self.assertEqual(bounded_text(value, 4560), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4559)

    def test_boundary_04561(self):
        value = "x" * 4561
        self.assertEqual(bounded_text(value, 4561), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4560)

    def test_boundary_04562(self):
        value = "x" * 4562
        self.assertEqual(bounded_text(value, 4562), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4561)

    def test_boundary_04563(self):
        value = "x" * 4563
        self.assertEqual(bounded_text(value, 4563), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4562)

    def test_boundary_04564(self):
        value = "x" * 4564
        self.assertEqual(bounded_text(value, 4564), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4563)

    def test_boundary_04565(self):
        value = "x" * 4565
        self.assertEqual(bounded_text(value, 4565), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4564)

    def test_boundary_04566(self):
        value = "x" * 4566
        self.assertEqual(bounded_text(value, 4566), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4565)

    def test_boundary_04567(self):
        value = "x" * 4567
        self.assertEqual(bounded_text(value, 4567), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4566)

    def test_boundary_04568(self):
        value = "x" * 4568
        self.assertEqual(bounded_text(value, 4568), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4567)

    def test_boundary_04569(self):
        value = "x" * 4569
        self.assertEqual(bounded_text(value, 4569), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4568)

    def test_boundary_04570(self):
        value = "x" * 4570
        self.assertEqual(bounded_text(value, 4570), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4569)

    def test_boundary_04571(self):
        value = "x" * 4571
        self.assertEqual(bounded_text(value, 4571), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4570)

    def test_boundary_04572(self):
        value = "x" * 4572
        self.assertEqual(bounded_text(value, 4572), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4571)

    def test_boundary_04573(self):
        value = "x" * 4573
        self.assertEqual(bounded_text(value, 4573), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4572)

    def test_boundary_04574(self):
        value = "x" * 4574
        self.assertEqual(bounded_text(value, 4574), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4573)

    def test_boundary_04575(self):
        value = "x" * 4575
        self.assertEqual(bounded_text(value, 4575), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4574)

    def test_boundary_04576(self):
        value = "x" * 4576
        self.assertEqual(bounded_text(value, 4576), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4575)

    def test_boundary_04577(self):
        value = "x" * 4577
        self.assertEqual(bounded_text(value, 4577), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4576)

    def test_boundary_04578(self):
        value = "x" * 4578
        self.assertEqual(bounded_text(value, 4578), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4577)

    def test_boundary_04579(self):
        value = "x" * 4579
        self.assertEqual(bounded_text(value, 4579), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4578)

    def test_boundary_04580(self):
        value = "x" * 4580
        self.assertEqual(bounded_text(value, 4580), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4579)

    def test_boundary_04581(self):
        value = "x" * 4581
        self.assertEqual(bounded_text(value, 4581), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4580)

    def test_boundary_04582(self):
        value = "x" * 4582
        self.assertEqual(bounded_text(value, 4582), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4581)

    def test_boundary_04583(self):
        value = "x" * 4583
        self.assertEqual(bounded_text(value, 4583), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4582)

    def test_boundary_04584(self):
        value = "x" * 4584
        self.assertEqual(bounded_text(value, 4584), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4583)

    def test_boundary_04585(self):
        value = "x" * 4585
        self.assertEqual(bounded_text(value, 4585), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4584)

    def test_boundary_04586(self):
        value = "x" * 4586
        self.assertEqual(bounded_text(value, 4586), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4585)

    def test_boundary_04587(self):
        value = "x" * 4587
        self.assertEqual(bounded_text(value, 4587), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4586)

    def test_boundary_04588(self):
        value = "x" * 4588
        self.assertEqual(bounded_text(value, 4588), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4587)

    def test_boundary_04589(self):
        value = "x" * 4589
        self.assertEqual(bounded_text(value, 4589), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4588)

    def test_boundary_04590(self):
        value = "x" * 4590
        self.assertEqual(bounded_text(value, 4590), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4589)

    def test_boundary_04591(self):
        value = "x" * 4591
        self.assertEqual(bounded_text(value, 4591), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4590)

    def test_boundary_04592(self):
        value = "x" * 4592
        self.assertEqual(bounded_text(value, 4592), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4591)

    def test_boundary_04593(self):
        value = "x" * 4593
        self.assertEqual(bounded_text(value, 4593), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4592)

    def test_boundary_04594(self):
        value = "x" * 4594
        self.assertEqual(bounded_text(value, 4594), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4593)

    def test_boundary_04595(self):
        value = "x" * 4595
        self.assertEqual(bounded_text(value, 4595), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4594)

    def test_boundary_04596(self):
        value = "x" * 4596
        self.assertEqual(bounded_text(value, 4596), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4595)

    def test_boundary_04597(self):
        value = "x" * 4597
        self.assertEqual(bounded_text(value, 4597), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4596)

    def test_boundary_04598(self):
        value = "x" * 4598
        self.assertEqual(bounded_text(value, 4598), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4597)

    def test_boundary_04599(self):
        value = "x" * 4599
        self.assertEqual(bounded_text(value, 4599), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4598)

    def test_boundary_04600(self):
        value = "x" * 4600
        self.assertEqual(bounded_text(value, 4600), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4599)

    def test_boundary_04601(self):
        value = "x" * 4601
        self.assertEqual(bounded_text(value, 4601), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4600)

    def test_boundary_04602(self):
        value = "x" * 4602
        self.assertEqual(bounded_text(value, 4602), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4601)

    def test_boundary_04603(self):
        value = "x" * 4603
        self.assertEqual(bounded_text(value, 4603), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4602)

    def test_boundary_04604(self):
        value = "x" * 4604
        self.assertEqual(bounded_text(value, 4604), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4603)

    def test_boundary_04605(self):
        value = "x" * 4605
        self.assertEqual(bounded_text(value, 4605), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4604)

    def test_boundary_04606(self):
        value = "x" * 4606
        self.assertEqual(bounded_text(value, 4606), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4605)

    def test_boundary_04607(self):
        value = "x" * 4607
        self.assertEqual(bounded_text(value, 4607), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4606)

    def test_boundary_04608(self):
        value = "x" * 4608
        self.assertEqual(bounded_text(value, 4608), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4607)

    def test_boundary_04609(self):
        value = "x" * 4609
        self.assertEqual(bounded_text(value, 4609), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4608)

    def test_boundary_04610(self):
        value = "x" * 4610
        self.assertEqual(bounded_text(value, 4610), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4609)

    def test_boundary_04611(self):
        value = "x" * 4611
        self.assertEqual(bounded_text(value, 4611), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4610)

    def test_boundary_04612(self):
        value = "x" * 4612
        self.assertEqual(bounded_text(value, 4612), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4611)

    def test_boundary_04613(self):
        value = "x" * 4613
        self.assertEqual(bounded_text(value, 4613), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4612)

    def test_boundary_04614(self):
        value = "x" * 4614
        self.assertEqual(bounded_text(value, 4614), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4613)

    def test_boundary_04615(self):
        value = "x" * 4615
        self.assertEqual(bounded_text(value, 4615), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4614)

    def test_boundary_04616(self):
        value = "x" * 4616
        self.assertEqual(bounded_text(value, 4616), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4615)

    def test_boundary_04617(self):
        value = "x" * 4617
        self.assertEqual(bounded_text(value, 4617), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4616)

    def test_boundary_04618(self):
        value = "x" * 4618
        self.assertEqual(bounded_text(value, 4618), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4617)

    def test_boundary_04619(self):
        value = "x" * 4619
        self.assertEqual(bounded_text(value, 4619), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4618)

    def test_boundary_04620(self):
        value = "x" * 4620
        self.assertEqual(bounded_text(value, 4620), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4619)

    def test_boundary_04621(self):
        value = "x" * 4621
        self.assertEqual(bounded_text(value, 4621), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4620)

    def test_boundary_04622(self):
        value = "x" * 4622
        self.assertEqual(bounded_text(value, 4622), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4621)

    def test_boundary_04623(self):
        value = "x" * 4623
        self.assertEqual(bounded_text(value, 4623), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4622)

    def test_boundary_04624(self):
        value = "x" * 4624
        self.assertEqual(bounded_text(value, 4624), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4623)

    def test_boundary_04625(self):
        value = "x" * 4625
        self.assertEqual(bounded_text(value, 4625), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4624)

    def test_boundary_04626(self):
        value = "x" * 4626
        self.assertEqual(bounded_text(value, 4626), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4625)

    def test_boundary_04627(self):
        value = "x" * 4627
        self.assertEqual(bounded_text(value, 4627), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4626)

    def test_boundary_04628(self):
        value = "x" * 4628
        self.assertEqual(bounded_text(value, 4628), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4627)

    def test_boundary_04629(self):
        value = "x" * 4629
        self.assertEqual(bounded_text(value, 4629), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4628)

    def test_boundary_04630(self):
        value = "x" * 4630
        self.assertEqual(bounded_text(value, 4630), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4629)

    def test_boundary_04631(self):
        value = "x" * 4631
        self.assertEqual(bounded_text(value, 4631), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4630)

    def test_boundary_04632(self):
        value = "x" * 4632
        self.assertEqual(bounded_text(value, 4632), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4631)

    def test_boundary_04633(self):
        value = "x" * 4633
        self.assertEqual(bounded_text(value, 4633), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4632)

    def test_boundary_04634(self):
        value = "x" * 4634
        self.assertEqual(bounded_text(value, 4634), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4633)

    def test_boundary_04635(self):
        value = "x" * 4635
        self.assertEqual(bounded_text(value, 4635), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4634)

    def test_boundary_04636(self):
        value = "x" * 4636
        self.assertEqual(bounded_text(value, 4636), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4635)

    def test_boundary_04637(self):
        value = "x" * 4637
        self.assertEqual(bounded_text(value, 4637), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4636)

    def test_boundary_04638(self):
        value = "x" * 4638
        self.assertEqual(bounded_text(value, 4638), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4637)

    def test_boundary_04639(self):
        value = "x" * 4639
        self.assertEqual(bounded_text(value, 4639), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4638)

    def test_boundary_04640(self):
        value = "x" * 4640
        self.assertEqual(bounded_text(value, 4640), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4639)

    def test_boundary_04641(self):
        value = "x" * 4641
        self.assertEqual(bounded_text(value, 4641), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4640)

    def test_boundary_04642(self):
        value = "x" * 4642
        self.assertEqual(bounded_text(value, 4642), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4641)

    def test_boundary_04643(self):
        value = "x" * 4643
        self.assertEqual(bounded_text(value, 4643), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4642)

    def test_boundary_04644(self):
        value = "x" * 4644
        self.assertEqual(bounded_text(value, 4644), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4643)

    def test_boundary_04645(self):
        value = "x" * 4645
        self.assertEqual(bounded_text(value, 4645), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4644)

    def test_boundary_04646(self):
        value = "x" * 4646
        self.assertEqual(bounded_text(value, 4646), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4645)

    def test_boundary_04647(self):
        value = "x" * 4647
        self.assertEqual(bounded_text(value, 4647), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4646)

    def test_boundary_04648(self):
        value = "x" * 4648
        self.assertEqual(bounded_text(value, 4648), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4647)

    def test_boundary_04649(self):
        value = "x" * 4649
        self.assertEqual(bounded_text(value, 4649), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4648)

    def test_boundary_04650(self):
        value = "x" * 4650
        self.assertEqual(bounded_text(value, 4650), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4649)

    def test_boundary_04651(self):
        value = "x" * 4651
        self.assertEqual(bounded_text(value, 4651), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4650)

    def test_boundary_04652(self):
        value = "x" * 4652
        self.assertEqual(bounded_text(value, 4652), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4651)

    def test_boundary_04653(self):
        value = "x" * 4653
        self.assertEqual(bounded_text(value, 4653), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4652)

    def test_boundary_04654(self):
        value = "x" * 4654
        self.assertEqual(bounded_text(value, 4654), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4653)

    def test_boundary_04655(self):
        value = "x" * 4655
        self.assertEqual(bounded_text(value, 4655), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4654)

    def test_boundary_04656(self):
        value = "x" * 4656
        self.assertEqual(bounded_text(value, 4656), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4655)

    def test_boundary_04657(self):
        value = "x" * 4657
        self.assertEqual(bounded_text(value, 4657), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4656)

    def test_boundary_04658(self):
        value = "x" * 4658
        self.assertEqual(bounded_text(value, 4658), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4657)

    def test_boundary_04659(self):
        value = "x" * 4659
        self.assertEqual(bounded_text(value, 4659), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4658)

    def test_boundary_04660(self):
        value = "x" * 4660
        self.assertEqual(bounded_text(value, 4660), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4659)

    def test_boundary_04661(self):
        value = "x" * 4661
        self.assertEqual(bounded_text(value, 4661), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4660)

    def test_boundary_04662(self):
        value = "x" * 4662
        self.assertEqual(bounded_text(value, 4662), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4661)

    def test_boundary_04663(self):
        value = "x" * 4663
        self.assertEqual(bounded_text(value, 4663), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4662)

    def test_boundary_04664(self):
        value = "x" * 4664
        self.assertEqual(bounded_text(value, 4664), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4663)

    def test_boundary_04665(self):
        value = "x" * 4665
        self.assertEqual(bounded_text(value, 4665), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4664)

    def test_boundary_04666(self):
        value = "x" * 4666
        self.assertEqual(bounded_text(value, 4666), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4665)

    def test_boundary_04667(self):
        value = "x" * 4667
        self.assertEqual(bounded_text(value, 4667), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4666)

    def test_boundary_04668(self):
        value = "x" * 4668
        self.assertEqual(bounded_text(value, 4668), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4667)

    def test_boundary_04669(self):
        value = "x" * 4669
        self.assertEqual(bounded_text(value, 4669), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4668)

    def test_boundary_04670(self):
        value = "x" * 4670
        self.assertEqual(bounded_text(value, 4670), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4669)

    def test_boundary_04671(self):
        value = "x" * 4671
        self.assertEqual(bounded_text(value, 4671), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4670)

    def test_boundary_04672(self):
        value = "x" * 4672
        self.assertEqual(bounded_text(value, 4672), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4671)

    def test_boundary_04673(self):
        value = "x" * 4673
        self.assertEqual(bounded_text(value, 4673), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4672)

    def test_boundary_04674(self):
        value = "x" * 4674
        self.assertEqual(bounded_text(value, 4674), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4673)

    def test_boundary_04675(self):
        value = "x" * 4675
        self.assertEqual(bounded_text(value, 4675), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4674)

    def test_boundary_04676(self):
        value = "x" * 4676
        self.assertEqual(bounded_text(value, 4676), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4675)

    def test_boundary_04677(self):
        value = "x" * 4677
        self.assertEqual(bounded_text(value, 4677), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4676)

    def test_boundary_04678(self):
        value = "x" * 4678
        self.assertEqual(bounded_text(value, 4678), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4677)

    def test_boundary_04679(self):
        value = "x" * 4679
        self.assertEqual(bounded_text(value, 4679), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4678)

    def test_boundary_04680(self):
        value = "x" * 4680
        self.assertEqual(bounded_text(value, 4680), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4679)

    def test_boundary_04681(self):
        value = "x" * 4681
        self.assertEqual(bounded_text(value, 4681), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4680)

    def test_boundary_04682(self):
        value = "x" * 4682
        self.assertEqual(bounded_text(value, 4682), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4681)

    def test_boundary_04683(self):
        value = "x" * 4683
        self.assertEqual(bounded_text(value, 4683), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4682)

    def test_boundary_04684(self):
        value = "x" * 4684
        self.assertEqual(bounded_text(value, 4684), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4683)

    def test_boundary_04685(self):
        value = "x" * 4685
        self.assertEqual(bounded_text(value, 4685), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4684)

    def test_boundary_04686(self):
        value = "x" * 4686
        self.assertEqual(bounded_text(value, 4686), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4685)

    def test_boundary_04687(self):
        value = "x" * 4687
        self.assertEqual(bounded_text(value, 4687), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4686)

    def test_boundary_04688(self):
        value = "x" * 4688
        self.assertEqual(bounded_text(value, 4688), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4687)

    def test_boundary_04689(self):
        value = "x" * 4689
        self.assertEqual(bounded_text(value, 4689), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4688)

    def test_boundary_04690(self):
        value = "x" * 4690
        self.assertEqual(bounded_text(value, 4690), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4689)

    def test_boundary_04691(self):
        value = "x" * 4691
        self.assertEqual(bounded_text(value, 4691), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4690)

    def test_boundary_04692(self):
        value = "x" * 4692
        self.assertEqual(bounded_text(value, 4692), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4691)

    def test_boundary_04693(self):
        value = "x" * 4693
        self.assertEqual(bounded_text(value, 4693), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4692)

    def test_boundary_04694(self):
        value = "x" * 4694
        self.assertEqual(bounded_text(value, 4694), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4693)

    def test_boundary_04695(self):
        value = "x" * 4695
        self.assertEqual(bounded_text(value, 4695), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4694)

    def test_boundary_04696(self):
        value = "x" * 4696
        self.assertEqual(bounded_text(value, 4696), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4695)

    def test_boundary_04697(self):
        value = "x" * 4697
        self.assertEqual(bounded_text(value, 4697), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4696)

    def test_boundary_04698(self):
        value = "x" * 4698
        self.assertEqual(bounded_text(value, 4698), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4697)

    def test_boundary_04699(self):
        value = "x" * 4699
        self.assertEqual(bounded_text(value, 4699), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4698)

    def test_boundary_04700(self):
        value = "x" * 4700
        self.assertEqual(bounded_text(value, 4700), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4699)

    def test_boundary_04701(self):
        value = "x" * 4701
        self.assertEqual(bounded_text(value, 4701), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4700)

    def test_boundary_04702(self):
        value = "x" * 4702
        self.assertEqual(bounded_text(value, 4702), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4701)

    def test_boundary_04703(self):
        value = "x" * 4703
        self.assertEqual(bounded_text(value, 4703), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4702)

    def test_boundary_04704(self):
        value = "x" * 4704
        self.assertEqual(bounded_text(value, 4704), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4703)

    def test_boundary_04705(self):
        value = "x" * 4705
        self.assertEqual(bounded_text(value, 4705), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4704)

    def test_boundary_04706(self):
        value = "x" * 4706
        self.assertEqual(bounded_text(value, 4706), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4705)

    def test_boundary_04707(self):
        value = "x" * 4707
        self.assertEqual(bounded_text(value, 4707), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4706)

    def test_boundary_04708(self):
        value = "x" * 4708
        self.assertEqual(bounded_text(value, 4708), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4707)

    def test_boundary_04709(self):
        value = "x" * 4709
        self.assertEqual(bounded_text(value, 4709), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4708)

    def test_boundary_04710(self):
        value = "x" * 4710
        self.assertEqual(bounded_text(value, 4710), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4709)

    def test_boundary_04711(self):
        value = "x" * 4711
        self.assertEqual(bounded_text(value, 4711), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4710)

    def test_boundary_04712(self):
        value = "x" * 4712
        self.assertEqual(bounded_text(value, 4712), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4711)

    def test_boundary_04713(self):
        value = "x" * 4713
        self.assertEqual(bounded_text(value, 4713), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4712)

    def test_boundary_04714(self):
        value = "x" * 4714
        self.assertEqual(bounded_text(value, 4714), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4713)

    def test_boundary_04715(self):
        value = "x" * 4715
        self.assertEqual(bounded_text(value, 4715), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4714)

    def test_boundary_04716(self):
        value = "x" * 4716
        self.assertEqual(bounded_text(value, 4716), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4715)

    def test_boundary_04717(self):
        value = "x" * 4717
        self.assertEqual(bounded_text(value, 4717), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4716)

    def test_boundary_04718(self):
        value = "x" * 4718
        self.assertEqual(bounded_text(value, 4718), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4717)

    def test_boundary_04719(self):
        value = "x" * 4719
        self.assertEqual(bounded_text(value, 4719), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4718)

    def test_boundary_04720(self):
        value = "x" * 4720
        self.assertEqual(bounded_text(value, 4720), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4719)

    def test_boundary_04721(self):
        value = "x" * 4721
        self.assertEqual(bounded_text(value, 4721), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4720)

    def test_boundary_04722(self):
        value = "x" * 4722
        self.assertEqual(bounded_text(value, 4722), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4721)

    def test_boundary_04723(self):
        value = "x" * 4723
        self.assertEqual(bounded_text(value, 4723), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4722)

    def test_boundary_04724(self):
        value = "x" * 4724
        self.assertEqual(bounded_text(value, 4724), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4723)

    def test_boundary_04725(self):
        value = "x" * 4725
        self.assertEqual(bounded_text(value, 4725), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4724)

    def test_boundary_04726(self):
        value = "x" * 4726
        self.assertEqual(bounded_text(value, 4726), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4725)

    def test_boundary_04727(self):
        value = "x" * 4727
        self.assertEqual(bounded_text(value, 4727), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4726)

    def test_boundary_04728(self):
        value = "x" * 4728
        self.assertEqual(bounded_text(value, 4728), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4727)

    def test_boundary_04729(self):
        value = "x" * 4729
        self.assertEqual(bounded_text(value, 4729), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4728)

    def test_boundary_04730(self):
        value = "x" * 4730
        self.assertEqual(bounded_text(value, 4730), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4729)

    def test_boundary_04731(self):
        value = "x" * 4731
        self.assertEqual(bounded_text(value, 4731), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4730)

    def test_boundary_04732(self):
        value = "x" * 4732
        self.assertEqual(bounded_text(value, 4732), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4731)

    def test_boundary_04733(self):
        value = "x" * 4733
        self.assertEqual(bounded_text(value, 4733), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4732)

    def test_boundary_04734(self):
        value = "x" * 4734
        self.assertEqual(bounded_text(value, 4734), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4733)

    def test_boundary_04735(self):
        value = "x" * 4735
        self.assertEqual(bounded_text(value, 4735), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4734)

    def test_boundary_04736(self):
        value = "x" * 4736
        self.assertEqual(bounded_text(value, 4736), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4735)

    def test_boundary_04737(self):
        value = "x" * 4737
        self.assertEqual(bounded_text(value, 4737), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4736)

    def test_boundary_04738(self):
        value = "x" * 4738
        self.assertEqual(bounded_text(value, 4738), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4737)

    def test_boundary_04739(self):
        value = "x" * 4739
        self.assertEqual(bounded_text(value, 4739), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4738)

    def test_boundary_04740(self):
        value = "x" * 4740
        self.assertEqual(bounded_text(value, 4740), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4739)

    def test_boundary_04741(self):
        value = "x" * 4741
        self.assertEqual(bounded_text(value, 4741), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4740)

    def test_boundary_04742(self):
        value = "x" * 4742
        self.assertEqual(bounded_text(value, 4742), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4741)

    def test_boundary_04743(self):
        value = "x" * 4743
        self.assertEqual(bounded_text(value, 4743), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4742)

    def test_boundary_04744(self):
        value = "x" * 4744
        self.assertEqual(bounded_text(value, 4744), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4743)

    def test_boundary_04745(self):
        value = "x" * 4745
        self.assertEqual(bounded_text(value, 4745), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4744)

    def test_boundary_04746(self):
        value = "x" * 4746
        self.assertEqual(bounded_text(value, 4746), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4745)

    def test_boundary_04747(self):
        value = "x" * 4747
        self.assertEqual(bounded_text(value, 4747), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4746)

    def test_boundary_04748(self):
        value = "x" * 4748
        self.assertEqual(bounded_text(value, 4748), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4747)

    def test_boundary_04749(self):
        value = "x" * 4749
        self.assertEqual(bounded_text(value, 4749), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4748)

    def test_boundary_04750(self):
        value = "x" * 4750
        self.assertEqual(bounded_text(value, 4750), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4749)

    def test_boundary_04751(self):
        value = "x" * 4751
        self.assertEqual(bounded_text(value, 4751), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4750)

    def test_boundary_04752(self):
        value = "x" * 4752
        self.assertEqual(bounded_text(value, 4752), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4751)

    def test_boundary_04753(self):
        value = "x" * 4753
        self.assertEqual(bounded_text(value, 4753), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4752)

    def test_boundary_04754(self):
        value = "x" * 4754
        self.assertEqual(bounded_text(value, 4754), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4753)

    def test_boundary_04755(self):
        value = "x" * 4755
        self.assertEqual(bounded_text(value, 4755), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4754)

    def test_boundary_04756(self):
        value = "x" * 4756
        self.assertEqual(bounded_text(value, 4756), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4755)

    def test_boundary_04757(self):
        value = "x" * 4757
        self.assertEqual(bounded_text(value, 4757), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4756)

    def test_boundary_04758(self):
        value = "x" * 4758
        self.assertEqual(bounded_text(value, 4758), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4757)

    def test_boundary_04759(self):
        value = "x" * 4759
        self.assertEqual(bounded_text(value, 4759), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4758)

    def test_boundary_04760(self):
        value = "x" * 4760
        self.assertEqual(bounded_text(value, 4760), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4759)

    def test_boundary_04761(self):
        value = "x" * 4761
        self.assertEqual(bounded_text(value, 4761), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4760)

    def test_boundary_04762(self):
        value = "x" * 4762
        self.assertEqual(bounded_text(value, 4762), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4761)

    def test_boundary_04763(self):
        value = "x" * 4763
        self.assertEqual(bounded_text(value, 4763), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4762)

    def test_boundary_04764(self):
        value = "x" * 4764
        self.assertEqual(bounded_text(value, 4764), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4763)

    def test_boundary_04765(self):
        value = "x" * 4765
        self.assertEqual(bounded_text(value, 4765), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4764)

    def test_boundary_04766(self):
        value = "x" * 4766
        self.assertEqual(bounded_text(value, 4766), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4765)

    def test_boundary_04767(self):
        value = "x" * 4767
        self.assertEqual(bounded_text(value, 4767), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4766)

    def test_boundary_04768(self):
        value = "x" * 4768
        self.assertEqual(bounded_text(value, 4768), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4767)

    def test_boundary_04769(self):
        value = "x" * 4769
        self.assertEqual(bounded_text(value, 4769), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4768)

    def test_boundary_04770(self):
        value = "x" * 4770
        self.assertEqual(bounded_text(value, 4770), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4769)

    def test_boundary_04771(self):
        value = "x" * 4771
        self.assertEqual(bounded_text(value, 4771), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4770)

    def test_boundary_04772(self):
        value = "x" * 4772
        self.assertEqual(bounded_text(value, 4772), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4771)

    def test_boundary_04773(self):
        value = "x" * 4773
        self.assertEqual(bounded_text(value, 4773), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4772)

    def test_boundary_04774(self):
        value = "x" * 4774
        self.assertEqual(bounded_text(value, 4774), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4773)

    def test_boundary_04775(self):
        value = "x" * 4775
        self.assertEqual(bounded_text(value, 4775), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4774)

    def test_boundary_04776(self):
        value = "x" * 4776
        self.assertEqual(bounded_text(value, 4776), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4775)

    def test_boundary_04777(self):
        value = "x" * 4777
        self.assertEqual(bounded_text(value, 4777), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4776)

    def test_boundary_04778(self):
        value = "x" * 4778
        self.assertEqual(bounded_text(value, 4778), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4777)

    def test_boundary_04779(self):
        value = "x" * 4779
        self.assertEqual(bounded_text(value, 4779), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4778)

    def test_boundary_04780(self):
        value = "x" * 4780
        self.assertEqual(bounded_text(value, 4780), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4779)

    def test_boundary_04781(self):
        value = "x" * 4781
        self.assertEqual(bounded_text(value, 4781), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4780)

    def test_boundary_04782(self):
        value = "x" * 4782
        self.assertEqual(bounded_text(value, 4782), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4781)

    def test_boundary_04783(self):
        value = "x" * 4783
        self.assertEqual(bounded_text(value, 4783), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4782)

    def test_boundary_04784(self):
        value = "x" * 4784
        self.assertEqual(bounded_text(value, 4784), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4783)

    def test_boundary_04785(self):
        value = "x" * 4785
        self.assertEqual(bounded_text(value, 4785), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4784)

    def test_boundary_04786(self):
        value = "x" * 4786
        self.assertEqual(bounded_text(value, 4786), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4785)

    def test_boundary_04787(self):
        value = "x" * 4787
        self.assertEqual(bounded_text(value, 4787), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4786)

    def test_boundary_04788(self):
        value = "x" * 4788
        self.assertEqual(bounded_text(value, 4788), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4787)

    def test_boundary_04789(self):
        value = "x" * 4789
        self.assertEqual(bounded_text(value, 4789), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4788)

    def test_boundary_04790(self):
        value = "x" * 4790
        self.assertEqual(bounded_text(value, 4790), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4789)

    def test_boundary_04791(self):
        value = "x" * 4791
        self.assertEqual(bounded_text(value, 4791), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4790)

    def test_boundary_04792(self):
        value = "x" * 4792
        self.assertEqual(bounded_text(value, 4792), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4791)

    def test_boundary_04793(self):
        value = "x" * 4793
        self.assertEqual(bounded_text(value, 4793), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4792)

    def test_boundary_04794(self):
        value = "x" * 4794
        self.assertEqual(bounded_text(value, 4794), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4793)

    def test_boundary_04795(self):
        value = "x" * 4795
        self.assertEqual(bounded_text(value, 4795), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4794)

    def test_boundary_04796(self):
        value = "x" * 4796
        self.assertEqual(bounded_text(value, 4796), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4795)

    def test_boundary_04797(self):
        value = "x" * 4797
        self.assertEqual(bounded_text(value, 4797), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4796)

    def test_boundary_04798(self):
        value = "x" * 4798
        self.assertEqual(bounded_text(value, 4798), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4797)

    def test_boundary_04799(self):
        value = "x" * 4799
        self.assertEqual(bounded_text(value, 4799), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4798)

    def test_boundary_04800(self):
        value = "x" * 4800
        self.assertEqual(bounded_text(value, 4800), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4799)

