"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_02401(self):
        value = "x" * 2401
        self.assertEqual(bounded_text(value, 2401), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2400)

    def test_boundary_02402(self):
        value = "x" * 2402
        self.assertEqual(bounded_text(value, 2402), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2401)

    def test_boundary_02403(self):
        value = "x" * 2403
        self.assertEqual(bounded_text(value, 2403), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2402)

    def test_boundary_02404(self):
        value = "x" * 2404
        self.assertEqual(bounded_text(value, 2404), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2403)

    def test_boundary_02405(self):
        value = "x" * 2405
        self.assertEqual(bounded_text(value, 2405), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2404)

    def test_boundary_02406(self):
        value = "x" * 2406
        self.assertEqual(bounded_text(value, 2406), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2405)

    def test_boundary_02407(self):
        value = "x" * 2407
        self.assertEqual(bounded_text(value, 2407), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2406)

    def test_boundary_02408(self):
        value = "x" * 2408
        self.assertEqual(bounded_text(value, 2408), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2407)

    def test_boundary_02409(self):
        value = "x" * 2409
        self.assertEqual(bounded_text(value, 2409), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2408)

    def test_boundary_02410(self):
        value = "x" * 2410
        self.assertEqual(bounded_text(value, 2410), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2409)

    def test_boundary_02411(self):
        value = "x" * 2411
        self.assertEqual(bounded_text(value, 2411), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2410)

    def test_boundary_02412(self):
        value = "x" * 2412
        self.assertEqual(bounded_text(value, 2412), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2411)

    def test_boundary_02413(self):
        value = "x" * 2413
        self.assertEqual(bounded_text(value, 2413), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2412)

    def test_boundary_02414(self):
        value = "x" * 2414
        self.assertEqual(bounded_text(value, 2414), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2413)

    def test_boundary_02415(self):
        value = "x" * 2415
        self.assertEqual(bounded_text(value, 2415), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2414)

    def test_boundary_02416(self):
        value = "x" * 2416
        self.assertEqual(bounded_text(value, 2416), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2415)

    def test_boundary_02417(self):
        value = "x" * 2417
        self.assertEqual(bounded_text(value, 2417), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2416)

    def test_boundary_02418(self):
        value = "x" * 2418
        self.assertEqual(bounded_text(value, 2418), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2417)

    def test_boundary_02419(self):
        value = "x" * 2419
        self.assertEqual(bounded_text(value, 2419), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2418)

    def test_boundary_02420(self):
        value = "x" * 2420
        self.assertEqual(bounded_text(value, 2420), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2419)

    def test_boundary_02421(self):
        value = "x" * 2421
        self.assertEqual(bounded_text(value, 2421), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2420)

    def test_boundary_02422(self):
        value = "x" * 2422
        self.assertEqual(bounded_text(value, 2422), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2421)

    def test_boundary_02423(self):
        value = "x" * 2423
        self.assertEqual(bounded_text(value, 2423), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2422)

    def test_boundary_02424(self):
        value = "x" * 2424
        self.assertEqual(bounded_text(value, 2424), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2423)

    def test_boundary_02425(self):
        value = "x" * 2425
        self.assertEqual(bounded_text(value, 2425), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2424)

    def test_boundary_02426(self):
        value = "x" * 2426
        self.assertEqual(bounded_text(value, 2426), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2425)

    def test_boundary_02427(self):
        value = "x" * 2427
        self.assertEqual(bounded_text(value, 2427), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2426)

    def test_boundary_02428(self):
        value = "x" * 2428
        self.assertEqual(bounded_text(value, 2428), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2427)

    def test_boundary_02429(self):
        value = "x" * 2429
        self.assertEqual(bounded_text(value, 2429), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2428)

    def test_boundary_02430(self):
        value = "x" * 2430
        self.assertEqual(bounded_text(value, 2430), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2429)

    def test_boundary_02431(self):
        value = "x" * 2431
        self.assertEqual(bounded_text(value, 2431), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2430)

    def test_boundary_02432(self):
        value = "x" * 2432
        self.assertEqual(bounded_text(value, 2432), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2431)

    def test_boundary_02433(self):
        value = "x" * 2433
        self.assertEqual(bounded_text(value, 2433), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2432)

    def test_boundary_02434(self):
        value = "x" * 2434
        self.assertEqual(bounded_text(value, 2434), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2433)

    def test_boundary_02435(self):
        value = "x" * 2435
        self.assertEqual(bounded_text(value, 2435), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2434)

    def test_boundary_02436(self):
        value = "x" * 2436
        self.assertEqual(bounded_text(value, 2436), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2435)

    def test_boundary_02437(self):
        value = "x" * 2437
        self.assertEqual(bounded_text(value, 2437), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2436)

    def test_boundary_02438(self):
        value = "x" * 2438
        self.assertEqual(bounded_text(value, 2438), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2437)

    def test_boundary_02439(self):
        value = "x" * 2439
        self.assertEqual(bounded_text(value, 2439), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2438)

    def test_boundary_02440(self):
        value = "x" * 2440
        self.assertEqual(bounded_text(value, 2440), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2439)

    def test_boundary_02441(self):
        value = "x" * 2441
        self.assertEqual(bounded_text(value, 2441), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2440)

    def test_boundary_02442(self):
        value = "x" * 2442
        self.assertEqual(bounded_text(value, 2442), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2441)

    def test_boundary_02443(self):
        value = "x" * 2443
        self.assertEqual(bounded_text(value, 2443), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2442)

    def test_boundary_02444(self):
        value = "x" * 2444
        self.assertEqual(bounded_text(value, 2444), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2443)

    def test_boundary_02445(self):
        value = "x" * 2445
        self.assertEqual(bounded_text(value, 2445), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2444)

    def test_boundary_02446(self):
        value = "x" * 2446
        self.assertEqual(bounded_text(value, 2446), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2445)

    def test_boundary_02447(self):
        value = "x" * 2447
        self.assertEqual(bounded_text(value, 2447), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2446)

    def test_boundary_02448(self):
        value = "x" * 2448
        self.assertEqual(bounded_text(value, 2448), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2447)

    def test_boundary_02449(self):
        value = "x" * 2449
        self.assertEqual(bounded_text(value, 2449), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2448)

    def test_boundary_02450(self):
        value = "x" * 2450
        self.assertEqual(bounded_text(value, 2450), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2449)

    def test_boundary_02451(self):
        value = "x" * 2451
        self.assertEqual(bounded_text(value, 2451), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2450)

    def test_boundary_02452(self):
        value = "x" * 2452
        self.assertEqual(bounded_text(value, 2452), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2451)

    def test_boundary_02453(self):
        value = "x" * 2453
        self.assertEqual(bounded_text(value, 2453), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2452)

    def test_boundary_02454(self):
        value = "x" * 2454
        self.assertEqual(bounded_text(value, 2454), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2453)

    def test_boundary_02455(self):
        value = "x" * 2455
        self.assertEqual(bounded_text(value, 2455), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2454)

    def test_boundary_02456(self):
        value = "x" * 2456
        self.assertEqual(bounded_text(value, 2456), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2455)

    def test_boundary_02457(self):
        value = "x" * 2457
        self.assertEqual(bounded_text(value, 2457), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2456)

    def test_boundary_02458(self):
        value = "x" * 2458
        self.assertEqual(bounded_text(value, 2458), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2457)

    def test_boundary_02459(self):
        value = "x" * 2459
        self.assertEqual(bounded_text(value, 2459), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2458)

    def test_boundary_02460(self):
        value = "x" * 2460
        self.assertEqual(bounded_text(value, 2460), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2459)

    def test_boundary_02461(self):
        value = "x" * 2461
        self.assertEqual(bounded_text(value, 2461), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2460)

    def test_boundary_02462(self):
        value = "x" * 2462
        self.assertEqual(bounded_text(value, 2462), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2461)

    def test_boundary_02463(self):
        value = "x" * 2463
        self.assertEqual(bounded_text(value, 2463), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2462)

    def test_boundary_02464(self):
        value = "x" * 2464
        self.assertEqual(bounded_text(value, 2464), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2463)

    def test_boundary_02465(self):
        value = "x" * 2465
        self.assertEqual(bounded_text(value, 2465), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2464)

    def test_boundary_02466(self):
        value = "x" * 2466
        self.assertEqual(bounded_text(value, 2466), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2465)

    def test_boundary_02467(self):
        value = "x" * 2467
        self.assertEqual(bounded_text(value, 2467), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2466)

    def test_boundary_02468(self):
        value = "x" * 2468
        self.assertEqual(bounded_text(value, 2468), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2467)

    def test_boundary_02469(self):
        value = "x" * 2469
        self.assertEqual(bounded_text(value, 2469), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2468)

    def test_boundary_02470(self):
        value = "x" * 2470
        self.assertEqual(bounded_text(value, 2470), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2469)

    def test_boundary_02471(self):
        value = "x" * 2471
        self.assertEqual(bounded_text(value, 2471), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2470)

    def test_boundary_02472(self):
        value = "x" * 2472
        self.assertEqual(bounded_text(value, 2472), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2471)

    def test_boundary_02473(self):
        value = "x" * 2473
        self.assertEqual(bounded_text(value, 2473), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2472)

    def test_boundary_02474(self):
        value = "x" * 2474
        self.assertEqual(bounded_text(value, 2474), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2473)

    def test_boundary_02475(self):
        value = "x" * 2475
        self.assertEqual(bounded_text(value, 2475), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2474)

    def test_boundary_02476(self):
        value = "x" * 2476
        self.assertEqual(bounded_text(value, 2476), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2475)

    def test_boundary_02477(self):
        value = "x" * 2477
        self.assertEqual(bounded_text(value, 2477), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2476)

    def test_boundary_02478(self):
        value = "x" * 2478
        self.assertEqual(bounded_text(value, 2478), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2477)

    def test_boundary_02479(self):
        value = "x" * 2479
        self.assertEqual(bounded_text(value, 2479), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2478)

    def test_boundary_02480(self):
        value = "x" * 2480
        self.assertEqual(bounded_text(value, 2480), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2479)

    def test_boundary_02481(self):
        value = "x" * 2481
        self.assertEqual(bounded_text(value, 2481), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2480)

    def test_boundary_02482(self):
        value = "x" * 2482
        self.assertEqual(bounded_text(value, 2482), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2481)

    def test_boundary_02483(self):
        value = "x" * 2483
        self.assertEqual(bounded_text(value, 2483), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2482)

    def test_boundary_02484(self):
        value = "x" * 2484
        self.assertEqual(bounded_text(value, 2484), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2483)

    def test_boundary_02485(self):
        value = "x" * 2485
        self.assertEqual(bounded_text(value, 2485), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2484)

    def test_boundary_02486(self):
        value = "x" * 2486
        self.assertEqual(bounded_text(value, 2486), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2485)

    def test_boundary_02487(self):
        value = "x" * 2487
        self.assertEqual(bounded_text(value, 2487), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2486)

    def test_boundary_02488(self):
        value = "x" * 2488
        self.assertEqual(bounded_text(value, 2488), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2487)

    def test_boundary_02489(self):
        value = "x" * 2489
        self.assertEqual(bounded_text(value, 2489), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2488)

    def test_boundary_02490(self):
        value = "x" * 2490
        self.assertEqual(bounded_text(value, 2490), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2489)

    def test_boundary_02491(self):
        value = "x" * 2491
        self.assertEqual(bounded_text(value, 2491), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2490)

    def test_boundary_02492(self):
        value = "x" * 2492
        self.assertEqual(bounded_text(value, 2492), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2491)

    def test_boundary_02493(self):
        value = "x" * 2493
        self.assertEqual(bounded_text(value, 2493), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2492)

    def test_boundary_02494(self):
        value = "x" * 2494
        self.assertEqual(bounded_text(value, 2494), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2493)

    def test_boundary_02495(self):
        value = "x" * 2495
        self.assertEqual(bounded_text(value, 2495), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2494)

    def test_boundary_02496(self):
        value = "x" * 2496
        self.assertEqual(bounded_text(value, 2496), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2495)

    def test_boundary_02497(self):
        value = "x" * 2497
        self.assertEqual(bounded_text(value, 2497), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2496)

    def test_boundary_02498(self):
        value = "x" * 2498
        self.assertEqual(bounded_text(value, 2498), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2497)

    def test_boundary_02499(self):
        value = "x" * 2499
        self.assertEqual(bounded_text(value, 2499), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2498)

    def test_boundary_02500(self):
        value = "x" * 2500
        self.assertEqual(bounded_text(value, 2500), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2499)

    def test_boundary_02501(self):
        value = "x" * 2501
        self.assertEqual(bounded_text(value, 2501), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2500)

    def test_boundary_02502(self):
        value = "x" * 2502
        self.assertEqual(bounded_text(value, 2502), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2501)

    def test_boundary_02503(self):
        value = "x" * 2503
        self.assertEqual(bounded_text(value, 2503), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2502)

    def test_boundary_02504(self):
        value = "x" * 2504
        self.assertEqual(bounded_text(value, 2504), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2503)

    def test_boundary_02505(self):
        value = "x" * 2505
        self.assertEqual(bounded_text(value, 2505), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2504)

    def test_boundary_02506(self):
        value = "x" * 2506
        self.assertEqual(bounded_text(value, 2506), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2505)

    def test_boundary_02507(self):
        value = "x" * 2507
        self.assertEqual(bounded_text(value, 2507), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2506)

    def test_boundary_02508(self):
        value = "x" * 2508
        self.assertEqual(bounded_text(value, 2508), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2507)

    def test_boundary_02509(self):
        value = "x" * 2509
        self.assertEqual(bounded_text(value, 2509), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2508)

    def test_boundary_02510(self):
        value = "x" * 2510
        self.assertEqual(bounded_text(value, 2510), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2509)

    def test_boundary_02511(self):
        value = "x" * 2511
        self.assertEqual(bounded_text(value, 2511), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2510)

    def test_boundary_02512(self):
        value = "x" * 2512
        self.assertEqual(bounded_text(value, 2512), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2511)

    def test_boundary_02513(self):
        value = "x" * 2513
        self.assertEqual(bounded_text(value, 2513), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2512)

    def test_boundary_02514(self):
        value = "x" * 2514
        self.assertEqual(bounded_text(value, 2514), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2513)

    def test_boundary_02515(self):
        value = "x" * 2515
        self.assertEqual(bounded_text(value, 2515), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2514)

    def test_boundary_02516(self):
        value = "x" * 2516
        self.assertEqual(bounded_text(value, 2516), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2515)

    def test_boundary_02517(self):
        value = "x" * 2517
        self.assertEqual(bounded_text(value, 2517), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2516)

    def test_boundary_02518(self):
        value = "x" * 2518
        self.assertEqual(bounded_text(value, 2518), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2517)

    def test_boundary_02519(self):
        value = "x" * 2519
        self.assertEqual(bounded_text(value, 2519), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2518)

    def test_boundary_02520(self):
        value = "x" * 2520
        self.assertEqual(bounded_text(value, 2520), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2519)

    def test_boundary_02521(self):
        value = "x" * 2521
        self.assertEqual(bounded_text(value, 2521), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2520)

    def test_boundary_02522(self):
        value = "x" * 2522
        self.assertEqual(bounded_text(value, 2522), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2521)

    def test_boundary_02523(self):
        value = "x" * 2523
        self.assertEqual(bounded_text(value, 2523), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2522)

    def test_boundary_02524(self):
        value = "x" * 2524
        self.assertEqual(bounded_text(value, 2524), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2523)

    def test_boundary_02525(self):
        value = "x" * 2525
        self.assertEqual(bounded_text(value, 2525), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2524)

    def test_boundary_02526(self):
        value = "x" * 2526
        self.assertEqual(bounded_text(value, 2526), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2525)

    def test_boundary_02527(self):
        value = "x" * 2527
        self.assertEqual(bounded_text(value, 2527), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2526)

    def test_boundary_02528(self):
        value = "x" * 2528
        self.assertEqual(bounded_text(value, 2528), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2527)

    def test_boundary_02529(self):
        value = "x" * 2529
        self.assertEqual(bounded_text(value, 2529), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2528)

    def test_boundary_02530(self):
        value = "x" * 2530
        self.assertEqual(bounded_text(value, 2530), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2529)

    def test_boundary_02531(self):
        value = "x" * 2531
        self.assertEqual(bounded_text(value, 2531), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2530)

    def test_boundary_02532(self):
        value = "x" * 2532
        self.assertEqual(bounded_text(value, 2532), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2531)

    def test_boundary_02533(self):
        value = "x" * 2533
        self.assertEqual(bounded_text(value, 2533), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2532)

    def test_boundary_02534(self):
        value = "x" * 2534
        self.assertEqual(bounded_text(value, 2534), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2533)

    def test_boundary_02535(self):
        value = "x" * 2535
        self.assertEqual(bounded_text(value, 2535), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2534)

    def test_boundary_02536(self):
        value = "x" * 2536
        self.assertEqual(bounded_text(value, 2536), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2535)

    def test_boundary_02537(self):
        value = "x" * 2537
        self.assertEqual(bounded_text(value, 2537), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2536)

    def test_boundary_02538(self):
        value = "x" * 2538
        self.assertEqual(bounded_text(value, 2538), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2537)

    def test_boundary_02539(self):
        value = "x" * 2539
        self.assertEqual(bounded_text(value, 2539), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2538)

    def test_boundary_02540(self):
        value = "x" * 2540
        self.assertEqual(bounded_text(value, 2540), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2539)

    def test_boundary_02541(self):
        value = "x" * 2541
        self.assertEqual(bounded_text(value, 2541), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2540)

    def test_boundary_02542(self):
        value = "x" * 2542
        self.assertEqual(bounded_text(value, 2542), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2541)

    def test_boundary_02543(self):
        value = "x" * 2543
        self.assertEqual(bounded_text(value, 2543), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2542)

    def test_boundary_02544(self):
        value = "x" * 2544
        self.assertEqual(bounded_text(value, 2544), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2543)

    def test_boundary_02545(self):
        value = "x" * 2545
        self.assertEqual(bounded_text(value, 2545), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2544)

    def test_boundary_02546(self):
        value = "x" * 2546
        self.assertEqual(bounded_text(value, 2546), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2545)

    def test_boundary_02547(self):
        value = "x" * 2547
        self.assertEqual(bounded_text(value, 2547), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2546)

    def test_boundary_02548(self):
        value = "x" * 2548
        self.assertEqual(bounded_text(value, 2548), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2547)

    def test_boundary_02549(self):
        value = "x" * 2549
        self.assertEqual(bounded_text(value, 2549), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2548)

    def test_boundary_02550(self):
        value = "x" * 2550
        self.assertEqual(bounded_text(value, 2550), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2549)

    def test_boundary_02551(self):
        value = "x" * 2551
        self.assertEqual(bounded_text(value, 2551), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2550)

    def test_boundary_02552(self):
        value = "x" * 2552
        self.assertEqual(bounded_text(value, 2552), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2551)

    def test_boundary_02553(self):
        value = "x" * 2553
        self.assertEqual(bounded_text(value, 2553), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2552)

    def test_boundary_02554(self):
        value = "x" * 2554
        self.assertEqual(bounded_text(value, 2554), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2553)

    def test_boundary_02555(self):
        value = "x" * 2555
        self.assertEqual(bounded_text(value, 2555), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2554)

    def test_boundary_02556(self):
        value = "x" * 2556
        self.assertEqual(bounded_text(value, 2556), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2555)

    def test_boundary_02557(self):
        value = "x" * 2557
        self.assertEqual(bounded_text(value, 2557), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2556)

    def test_boundary_02558(self):
        value = "x" * 2558
        self.assertEqual(bounded_text(value, 2558), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2557)

    def test_boundary_02559(self):
        value = "x" * 2559
        self.assertEqual(bounded_text(value, 2559), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2558)

    def test_boundary_02560(self):
        value = "x" * 2560
        self.assertEqual(bounded_text(value, 2560), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2559)

    def test_boundary_02561(self):
        value = "x" * 2561
        self.assertEqual(bounded_text(value, 2561), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2560)

    def test_boundary_02562(self):
        value = "x" * 2562
        self.assertEqual(bounded_text(value, 2562), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2561)

    def test_boundary_02563(self):
        value = "x" * 2563
        self.assertEqual(bounded_text(value, 2563), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2562)

    def test_boundary_02564(self):
        value = "x" * 2564
        self.assertEqual(bounded_text(value, 2564), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2563)

    def test_boundary_02565(self):
        value = "x" * 2565
        self.assertEqual(bounded_text(value, 2565), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2564)

    def test_boundary_02566(self):
        value = "x" * 2566
        self.assertEqual(bounded_text(value, 2566), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2565)

    def test_boundary_02567(self):
        value = "x" * 2567
        self.assertEqual(bounded_text(value, 2567), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2566)

    def test_boundary_02568(self):
        value = "x" * 2568
        self.assertEqual(bounded_text(value, 2568), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2567)

    def test_boundary_02569(self):
        value = "x" * 2569
        self.assertEqual(bounded_text(value, 2569), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2568)

    def test_boundary_02570(self):
        value = "x" * 2570
        self.assertEqual(bounded_text(value, 2570), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2569)

    def test_boundary_02571(self):
        value = "x" * 2571
        self.assertEqual(bounded_text(value, 2571), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2570)

    def test_boundary_02572(self):
        value = "x" * 2572
        self.assertEqual(bounded_text(value, 2572), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2571)

    def test_boundary_02573(self):
        value = "x" * 2573
        self.assertEqual(bounded_text(value, 2573), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2572)

    def test_boundary_02574(self):
        value = "x" * 2574
        self.assertEqual(bounded_text(value, 2574), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2573)

    def test_boundary_02575(self):
        value = "x" * 2575
        self.assertEqual(bounded_text(value, 2575), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2574)

    def test_boundary_02576(self):
        value = "x" * 2576
        self.assertEqual(bounded_text(value, 2576), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2575)

    def test_boundary_02577(self):
        value = "x" * 2577
        self.assertEqual(bounded_text(value, 2577), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2576)

    def test_boundary_02578(self):
        value = "x" * 2578
        self.assertEqual(bounded_text(value, 2578), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2577)

    def test_boundary_02579(self):
        value = "x" * 2579
        self.assertEqual(bounded_text(value, 2579), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2578)

    def test_boundary_02580(self):
        value = "x" * 2580
        self.assertEqual(bounded_text(value, 2580), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2579)

    def test_boundary_02581(self):
        value = "x" * 2581
        self.assertEqual(bounded_text(value, 2581), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2580)

    def test_boundary_02582(self):
        value = "x" * 2582
        self.assertEqual(bounded_text(value, 2582), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2581)

    def test_boundary_02583(self):
        value = "x" * 2583
        self.assertEqual(bounded_text(value, 2583), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2582)

    def test_boundary_02584(self):
        value = "x" * 2584
        self.assertEqual(bounded_text(value, 2584), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2583)

    def test_boundary_02585(self):
        value = "x" * 2585
        self.assertEqual(bounded_text(value, 2585), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2584)

    def test_boundary_02586(self):
        value = "x" * 2586
        self.assertEqual(bounded_text(value, 2586), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2585)

    def test_boundary_02587(self):
        value = "x" * 2587
        self.assertEqual(bounded_text(value, 2587), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2586)

    def test_boundary_02588(self):
        value = "x" * 2588
        self.assertEqual(bounded_text(value, 2588), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2587)

    def test_boundary_02589(self):
        value = "x" * 2589
        self.assertEqual(bounded_text(value, 2589), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2588)

    def test_boundary_02590(self):
        value = "x" * 2590
        self.assertEqual(bounded_text(value, 2590), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2589)

    def test_boundary_02591(self):
        value = "x" * 2591
        self.assertEqual(bounded_text(value, 2591), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2590)

    def test_boundary_02592(self):
        value = "x" * 2592
        self.assertEqual(bounded_text(value, 2592), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2591)

    def test_boundary_02593(self):
        value = "x" * 2593
        self.assertEqual(bounded_text(value, 2593), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2592)

    def test_boundary_02594(self):
        value = "x" * 2594
        self.assertEqual(bounded_text(value, 2594), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2593)

    def test_boundary_02595(self):
        value = "x" * 2595
        self.assertEqual(bounded_text(value, 2595), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2594)

    def test_boundary_02596(self):
        value = "x" * 2596
        self.assertEqual(bounded_text(value, 2596), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2595)

    def test_boundary_02597(self):
        value = "x" * 2597
        self.assertEqual(bounded_text(value, 2597), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2596)

    def test_boundary_02598(self):
        value = "x" * 2598
        self.assertEqual(bounded_text(value, 2598), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2597)

    def test_boundary_02599(self):
        value = "x" * 2599
        self.assertEqual(bounded_text(value, 2599), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2598)

    def test_boundary_02600(self):
        value = "x" * 2600
        self.assertEqual(bounded_text(value, 2600), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2599)

    def test_boundary_02601(self):
        value = "x" * 2601
        self.assertEqual(bounded_text(value, 2601), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2600)

    def test_boundary_02602(self):
        value = "x" * 2602
        self.assertEqual(bounded_text(value, 2602), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2601)

    def test_boundary_02603(self):
        value = "x" * 2603
        self.assertEqual(bounded_text(value, 2603), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2602)

    def test_boundary_02604(self):
        value = "x" * 2604
        self.assertEqual(bounded_text(value, 2604), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2603)

    def test_boundary_02605(self):
        value = "x" * 2605
        self.assertEqual(bounded_text(value, 2605), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2604)

    def test_boundary_02606(self):
        value = "x" * 2606
        self.assertEqual(bounded_text(value, 2606), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2605)

    def test_boundary_02607(self):
        value = "x" * 2607
        self.assertEqual(bounded_text(value, 2607), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2606)

    def test_boundary_02608(self):
        value = "x" * 2608
        self.assertEqual(bounded_text(value, 2608), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2607)

    def test_boundary_02609(self):
        value = "x" * 2609
        self.assertEqual(bounded_text(value, 2609), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2608)

    def test_boundary_02610(self):
        value = "x" * 2610
        self.assertEqual(bounded_text(value, 2610), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2609)

    def test_boundary_02611(self):
        value = "x" * 2611
        self.assertEqual(bounded_text(value, 2611), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2610)

    def test_boundary_02612(self):
        value = "x" * 2612
        self.assertEqual(bounded_text(value, 2612), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2611)

    def test_boundary_02613(self):
        value = "x" * 2613
        self.assertEqual(bounded_text(value, 2613), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2612)

    def test_boundary_02614(self):
        value = "x" * 2614
        self.assertEqual(bounded_text(value, 2614), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2613)

    def test_boundary_02615(self):
        value = "x" * 2615
        self.assertEqual(bounded_text(value, 2615), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2614)

    def test_boundary_02616(self):
        value = "x" * 2616
        self.assertEqual(bounded_text(value, 2616), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2615)

    def test_boundary_02617(self):
        value = "x" * 2617
        self.assertEqual(bounded_text(value, 2617), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2616)

    def test_boundary_02618(self):
        value = "x" * 2618
        self.assertEqual(bounded_text(value, 2618), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2617)

    def test_boundary_02619(self):
        value = "x" * 2619
        self.assertEqual(bounded_text(value, 2619), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2618)

    def test_boundary_02620(self):
        value = "x" * 2620
        self.assertEqual(bounded_text(value, 2620), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2619)

    def test_boundary_02621(self):
        value = "x" * 2621
        self.assertEqual(bounded_text(value, 2621), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2620)

    def test_boundary_02622(self):
        value = "x" * 2622
        self.assertEqual(bounded_text(value, 2622), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2621)

    def test_boundary_02623(self):
        value = "x" * 2623
        self.assertEqual(bounded_text(value, 2623), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2622)

    def test_boundary_02624(self):
        value = "x" * 2624
        self.assertEqual(bounded_text(value, 2624), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2623)

    def test_boundary_02625(self):
        value = "x" * 2625
        self.assertEqual(bounded_text(value, 2625), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2624)

    def test_boundary_02626(self):
        value = "x" * 2626
        self.assertEqual(bounded_text(value, 2626), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2625)

    def test_boundary_02627(self):
        value = "x" * 2627
        self.assertEqual(bounded_text(value, 2627), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2626)

    def test_boundary_02628(self):
        value = "x" * 2628
        self.assertEqual(bounded_text(value, 2628), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2627)

    def test_boundary_02629(self):
        value = "x" * 2629
        self.assertEqual(bounded_text(value, 2629), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2628)

    def test_boundary_02630(self):
        value = "x" * 2630
        self.assertEqual(bounded_text(value, 2630), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2629)

    def test_boundary_02631(self):
        value = "x" * 2631
        self.assertEqual(bounded_text(value, 2631), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2630)

    def test_boundary_02632(self):
        value = "x" * 2632
        self.assertEqual(bounded_text(value, 2632), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2631)

    def test_boundary_02633(self):
        value = "x" * 2633
        self.assertEqual(bounded_text(value, 2633), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2632)

    def test_boundary_02634(self):
        value = "x" * 2634
        self.assertEqual(bounded_text(value, 2634), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2633)

    def test_boundary_02635(self):
        value = "x" * 2635
        self.assertEqual(bounded_text(value, 2635), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2634)

    def test_boundary_02636(self):
        value = "x" * 2636
        self.assertEqual(bounded_text(value, 2636), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2635)

    def test_boundary_02637(self):
        value = "x" * 2637
        self.assertEqual(bounded_text(value, 2637), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2636)

    def test_boundary_02638(self):
        value = "x" * 2638
        self.assertEqual(bounded_text(value, 2638), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2637)

    def test_boundary_02639(self):
        value = "x" * 2639
        self.assertEqual(bounded_text(value, 2639), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2638)

    def test_boundary_02640(self):
        value = "x" * 2640
        self.assertEqual(bounded_text(value, 2640), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2639)

    def test_boundary_02641(self):
        value = "x" * 2641
        self.assertEqual(bounded_text(value, 2641), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2640)

    def test_boundary_02642(self):
        value = "x" * 2642
        self.assertEqual(bounded_text(value, 2642), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2641)

    def test_boundary_02643(self):
        value = "x" * 2643
        self.assertEqual(bounded_text(value, 2643), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2642)

    def test_boundary_02644(self):
        value = "x" * 2644
        self.assertEqual(bounded_text(value, 2644), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2643)

    def test_boundary_02645(self):
        value = "x" * 2645
        self.assertEqual(bounded_text(value, 2645), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2644)

    def test_boundary_02646(self):
        value = "x" * 2646
        self.assertEqual(bounded_text(value, 2646), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2645)

    def test_boundary_02647(self):
        value = "x" * 2647
        self.assertEqual(bounded_text(value, 2647), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2646)

    def test_boundary_02648(self):
        value = "x" * 2648
        self.assertEqual(bounded_text(value, 2648), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2647)

    def test_boundary_02649(self):
        value = "x" * 2649
        self.assertEqual(bounded_text(value, 2649), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2648)

    def test_boundary_02650(self):
        value = "x" * 2650
        self.assertEqual(bounded_text(value, 2650), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2649)

    def test_boundary_02651(self):
        value = "x" * 2651
        self.assertEqual(bounded_text(value, 2651), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2650)

    def test_boundary_02652(self):
        value = "x" * 2652
        self.assertEqual(bounded_text(value, 2652), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2651)

    def test_boundary_02653(self):
        value = "x" * 2653
        self.assertEqual(bounded_text(value, 2653), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2652)

    def test_boundary_02654(self):
        value = "x" * 2654
        self.assertEqual(bounded_text(value, 2654), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2653)

    def test_boundary_02655(self):
        value = "x" * 2655
        self.assertEqual(bounded_text(value, 2655), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2654)

    def test_boundary_02656(self):
        value = "x" * 2656
        self.assertEqual(bounded_text(value, 2656), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2655)

    def test_boundary_02657(self):
        value = "x" * 2657
        self.assertEqual(bounded_text(value, 2657), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2656)

    def test_boundary_02658(self):
        value = "x" * 2658
        self.assertEqual(bounded_text(value, 2658), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2657)

    def test_boundary_02659(self):
        value = "x" * 2659
        self.assertEqual(bounded_text(value, 2659), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2658)

    def test_boundary_02660(self):
        value = "x" * 2660
        self.assertEqual(bounded_text(value, 2660), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2659)

    def test_boundary_02661(self):
        value = "x" * 2661
        self.assertEqual(bounded_text(value, 2661), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2660)

    def test_boundary_02662(self):
        value = "x" * 2662
        self.assertEqual(bounded_text(value, 2662), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2661)

    def test_boundary_02663(self):
        value = "x" * 2663
        self.assertEqual(bounded_text(value, 2663), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2662)

    def test_boundary_02664(self):
        value = "x" * 2664
        self.assertEqual(bounded_text(value, 2664), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2663)

    def test_boundary_02665(self):
        value = "x" * 2665
        self.assertEqual(bounded_text(value, 2665), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2664)

    def test_boundary_02666(self):
        value = "x" * 2666
        self.assertEqual(bounded_text(value, 2666), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2665)

    def test_boundary_02667(self):
        value = "x" * 2667
        self.assertEqual(bounded_text(value, 2667), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2666)

    def test_boundary_02668(self):
        value = "x" * 2668
        self.assertEqual(bounded_text(value, 2668), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2667)

    def test_boundary_02669(self):
        value = "x" * 2669
        self.assertEqual(bounded_text(value, 2669), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2668)

    def test_boundary_02670(self):
        value = "x" * 2670
        self.assertEqual(bounded_text(value, 2670), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2669)

    def test_boundary_02671(self):
        value = "x" * 2671
        self.assertEqual(bounded_text(value, 2671), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2670)

    def test_boundary_02672(self):
        value = "x" * 2672
        self.assertEqual(bounded_text(value, 2672), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2671)

    def test_boundary_02673(self):
        value = "x" * 2673
        self.assertEqual(bounded_text(value, 2673), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2672)

    def test_boundary_02674(self):
        value = "x" * 2674
        self.assertEqual(bounded_text(value, 2674), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2673)

    def test_boundary_02675(self):
        value = "x" * 2675
        self.assertEqual(bounded_text(value, 2675), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2674)

    def test_boundary_02676(self):
        value = "x" * 2676
        self.assertEqual(bounded_text(value, 2676), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2675)

    def test_boundary_02677(self):
        value = "x" * 2677
        self.assertEqual(bounded_text(value, 2677), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2676)

    def test_boundary_02678(self):
        value = "x" * 2678
        self.assertEqual(bounded_text(value, 2678), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2677)

    def test_boundary_02679(self):
        value = "x" * 2679
        self.assertEqual(bounded_text(value, 2679), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2678)

    def test_boundary_02680(self):
        value = "x" * 2680
        self.assertEqual(bounded_text(value, 2680), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2679)

    def test_boundary_02681(self):
        value = "x" * 2681
        self.assertEqual(bounded_text(value, 2681), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2680)

    def test_boundary_02682(self):
        value = "x" * 2682
        self.assertEqual(bounded_text(value, 2682), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2681)

    def test_boundary_02683(self):
        value = "x" * 2683
        self.assertEqual(bounded_text(value, 2683), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2682)

    def test_boundary_02684(self):
        value = "x" * 2684
        self.assertEqual(bounded_text(value, 2684), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2683)

    def test_boundary_02685(self):
        value = "x" * 2685
        self.assertEqual(bounded_text(value, 2685), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2684)

    def test_boundary_02686(self):
        value = "x" * 2686
        self.assertEqual(bounded_text(value, 2686), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2685)

    def test_boundary_02687(self):
        value = "x" * 2687
        self.assertEqual(bounded_text(value, 2687), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2686)

    def test_boundary_02688(self):
        value = "x" * 2688
        self.assertEqual(bounded_text(value, 2688), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2687)

    def test_boundary_02689(self):
        value = "x" * 2689
        self.assertEqual(bounded_text(value, 2689), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2688)

    def test_boundary_02690(self):
        value = "x" * 2690
        self.assertEqual(bounded_text(value, 2690), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2689)

    def test_boundary_02691(self):
        value = "x" * 2691
        self.assertEqual(bounded_text(value, 2691), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2690)

    def test_boundary_02692(self):
        value = "x" * 2692
        self.assertEqual(bounded_text(value, 2692), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2691)

    def test_boundary_02693(self):
        value = "x" * 2693
        self.assertEqual(bounded_text(value, 2693), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2692)

    def test_boundary_02694(self):
        value = "x" * 2694
        self.assertEqual(bounded_text(value, 2694), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2693)

    def test_boundary_02695(self):
        value = "x" * 2695
        self.assertEqual(bounded_text(value, 2695), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2694)

    def test_boundary_02696(self):
        value = "x" * 2696
        self.assertEqual(bounded_text(value, 2696), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2695)

    def test_boundary_02697(self):
        value = "x" * 2697
        self.assertEqual(bounded_text(value, 2697), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2696)

    def test_boundary_02698(self):
        value = "x" * 2698
        self.assertEqual(bounded_text(value, 2698), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2697)

    def test_boundary_02699(self):
        value = "x" * 2699
        self.assertEqual(bounded_text(value, 2699), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2698)

    def test_boundary_02700(self):
        value = "x" * 2700
        self.assertEqual(bounded_text(value, 2700), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2699)

    def test_boundary_02701(self):
        value = "x" * 2701
        self.assertEqual(bounded_text(value, 2701), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2700)

    def test_boundary_02702(self):
        value = "x" * 2702
        self.assertEqual(bounded_text(value, 2702), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2701)

    def test_boundary_02703(self):
        value = "x" * 2703
        self.assertEqual(bounded_text(value, 2703), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2702)

    def test_boundary_02704(self):
        value = "x" * 2704
        self.assertEqual(bounded_text(value, 2704), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2703)

    def test_boundary_02705(self):
        value = "x" * 2705
        self.assertEqual(bounded_text(value, 2705), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2704)

    def test_boundary_02706(self):
        value = "x" * 2706
        self.assertEqual(bounded_text(value, 2706), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2705)

    def test_boundary_02707(self):
        value = "x" * 2707
        self.assertEqual(bounded_text(value, 2707), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2706)

    def test_boundary_02708(self):
        value = "x" * 2708
        self.assertEqual(bounded_text(value, 2708), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2707)

    def test_boundary_02709(self):
        value = "x" * 2709
        self.assertEqual(bounded_text(value, 2709), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2708)

    def test_boundary_02710(self):
        value = "x" * 2710
        self.assertEqual(bounded_text(value, 2710), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2709)

    def test_boundary_02711(self):
        value = "x" * 2711
        self.assertEqual(bounded_text(value, 2711), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2710)

    def test_boundary_02712(self):
        value = "x" * 2712
        self.assertEqual(bounded_text(value, 2712), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2711)

    def test_boundary_02713(self):
        value = "x" * 2713
        self.assertEqual(bounded_text(value, 2713), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2712)

    def test_boundary_02714(self):
        value = "x" * 2714
        self.assertEqual(bounded_text(value, 2714), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2713)

    def test_boundary_02715(self):
        value = "x" * 2715
        self.assertEqual(bounded_text(value, 2715), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2714)

    def test_boundary_02716(self):
        value = "x" * 2716
        self.assertEqual(bounded_text(value, 2716), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2715)

    def test_boundary_02717(self):
        value = "x" * 2717
        self.assertEqual(bounded_text(value, 2717), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2716)

    def test_boundary_02718(self):
        value = "x" * 2718
        self.assertEqual(bounded_text(value, 2718), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2717)

    def test_boundary_02719(self):
        value = "x" * 2719
        self.assertEqual(bounded_text(value, 2719), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2718)

    def test_boundary_02720(self):
        value = "x" * 2720
        self.assertEqual(bounded_text(value, 2720), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2719)

    def test_boundary_02721(self):
        value = "x" * 2721
        self.assertEqual(bounded_text(value, 2721), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2720)

    def test_boundary_02722(self):
        value = "x" * 2722
        self.assertEqual(bounded_text(value, 2722), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2721)

    def test_boundary_02723(self):
        value = "x" * 2723
        self.assertEqual(bounded_text(value, 2723), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2722)

    def test_boundary_02724(self):
        value = "x" * 2724
        self.assertEqual(bounded_text(value, 2724), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2723)

    def test_boundary_02725(self):
        value = "x" * 2725
        self.assertEqual(bounded_text(value, 2725), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2724)

    def test_boundary_02726(self):
        value = "x" * 2726
        self.assertEqual(bounded_text(value, 2726), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2725)

    def test_boundary_02727(self):
        value = "x" * 2727
        self.assertEqual(bounded_text(value, 2727), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2726)

    def test_boundary_02728(self):
        value = "x" * 2728
        self.assertEqual(bounded_text(value, 2728), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2727)

    def test_boundary_02729(self):
        value = "x" * 2729
        self.assertEqual(bounded_text(value, 2729), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2728)

    def test_boundary_02730(self):
        value = "x" * 2730
        self.assertEqual(bounded_text(value, 2730), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2729)

    def test_boundary_02731(self):
        value = "x" * 2731
        self.assertEqual(bounded_text(value, 2731), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2730)

    def test_boundary_02732(self):
        value = "x" * 2732
        self.assertEqual(bounded_text(value, 2732), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2731)

    def test_boundary_02733(self):
        value = "x" * 2733
        self.assertEqual(bounded_text(value, 2733), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2732)

    def test_boundary_02734(self):
        value = "x" * 2734
        self.assertEqual(bounded_text(value, 2734), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2733)

    def test_boundary_02735(self):
        value = "x" * 2735
        self.assertEqual(bounded_text(value, 2735), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2734)

    def test_boundary_02736(self):
        value = "x" * 2736
        self.assertEqual(bounded_text(value, 2736), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2735)

    def test_boundary_02737(self):
        value = "x" * 2737
        self.assertEqual(bounded_text(value, 2737), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2736)

    def test_boundary_02738(self):
        value = "x" * 2738
        self.assertEqual(bounded_text(value, 2738), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2737)

    def test_boundary_02739(self):
        value = "x" * 2739
        self.assertEqual(bounded_text(value, 2739), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2738)

    def test_boundary_02740(self):
        value = "x" * 2740
        self.assertEqual(bounded_text(value, 2740), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2739)

    def test_boundary_02741(self):
        value = "x" * 2741
        self.assertEqual(bounded_text(value, 2741), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2740)

    def test_boundary_02742(self):
        value = "x" * 2742
        self.assertEqual(bounded_text(value, 2742), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2741)

    def test_boundary_02743(self):
        value = "x" * 2743
        self.assertEqual(bounded_text(value, 2743), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2742)

    def test_boundary_02744(self):
        value = "x" * 2744
        self.assertEqual(bounded_text(value, 2744), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2743)

    def test_boundary_02745(self):
        value = "x" * 2745
        self.assertEqual(bounded_text(value, 2745), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2744)

    def test_boundary_02746(self):
        value = "x" * 2746
        self.assertEqual(bounded_text(value, 2746), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2745)

    def test_boundary_02747(self):
        value = "x" * 2747
        self.assertEqual(bounded_text(value, 2747), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2746)

    def test_boundary_02748(self):
        value = "x" * 2748
        self.assertEqual(bounded_text(value, 2748), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2747)

    def test_boundary_02749(self):
        value = "x" * 2749
        self.assertEqual(bounded_text(value, 2749), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2748)

    def test_boundary_02750(self):
        value = "x" * 2750
        self.assertEqual(bounded_text(value, 2750), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2749)

    def test_boundary_02751(self):
        value = "x" * 2751
        self.assertEqual(bounded_text(value, 2751), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2750)

    def test_boundary_02752(self):
        value = "x" * 2752
        self.assertEqual(bounded_text(value, 2752), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2751)

    def test_boundary_02753(self):
        value = "x" * 2753
        self.assertEqual(bounded_text(value, 2753), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2752)

    def test_boundary_02754(self):
        value = "x" * 2754
        self.assertEqual(bounded_text(value, 2754), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2753)

    def test_boundary_02755(self):
        value = "x" * 2755
        self.assertEqual(bounded_text(value, 2755), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2754)

    def test_boundary_02756(self):
        value = "x" * 2756
        self.assertEqual(bounded_text(value, 2756), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2755)

    def test_boundary_02757(self):
        value = "x" * 2757
        self.assertEqual(bounded_text(value, 2757), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2756)

    def test_boundary_02758(self):
        value = "x" * 2758
        self.assertEqual(bounded_text(value, 2758), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2757)

    def test_boundary_02759(self):
        value = "x" * 2759
        self.assertEqual(bounded_text(value, 2759), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2758)

    def test_boundary_02760(self):
        value = "x" * 2760
        self.assertEqual(bounded_text(value, 2760), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2759)

    def test_boundary_02761(self):
        value = "x" * 2761
        self.assertEqual(bounded_text(value, 2761), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2760)

    def test_boundary_02762(self):
        value = "x" * 2762
        self.assertEqual(bounded_text(value, 2762), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2761)

    def test_boundary_02763(self):
        value = "x" * 2763
        self.assertEqual(bounded_text(value, 2763), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2762)

    def test_boundary_02764(self):
        value = "x" * 2764
        self.assertEqual(bounded_text(value, 2764), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2763)

    def test_boundary_02765(self):
        value = "x" * 2765
        self.assertEqual(bounded_text(value, 2765), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2764)

    def test_boundary_02766(self):
        value = "x" * 2766
        self.assertEqual(bounded_text(value, 2766), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2765)

    def test_boundary_02767(self):
        value = "x" * 2767
        self.assertEqual(bounded_text(value, 2767), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2766)

    def test_boundary_02768(self):
        value = "x" * 2768
        self.assertEqual(bounded_text(value, 2768), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2767)

    def test_boundary_02769(self):
        value = "x" * 2769
        self.assertEqual(bounded_text(value, 2769), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2768)

    def test_boundary_02770(self):
        value = "x" * 2770
        self.assertEqual(bounded_text(value, 2770), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2769)

    def test_boundary_02771(self):
        value = "x" * 2771
        self.assertEqual(bounded_text(value, 2771), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2770)

    def test_boundary_02772(self):
        value = "x" * 2772
        self.assertEqual(bounded_text(value, 2772), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2771)

    def test_boundary_02773(self):
        value = "x" * 2773
        self.assertEqual(bounded_text(value, 2773), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2772)

    def test_boundary_02774(self):
        value = "x" * 2774
        self.assertEqual(bounded_text(value, 2774), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2773)

    def test_boundary_02775(self):
        value = "x" * 2775
        self.assertEqual(bounded_text(value, 2775), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2774)

    def test_boundary_02776(self):
        value = "x" * 2776
        self.assertEqual(bounded_text(value, 2776), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2775)

    def test_boundary_02777(self):
        value = "x" * 2777
        self.assertEqual(bounded_text(value, 2777), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2776)

    def test_boundary_02778(self):
        value = "x" * 2778
        self.assertEqual(bounded_text(value, 2778), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2777)

    def test_boundary_02779(self):
        value = "x" * 2779
        self.assertEqual(bounded_text(value, 2779), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2778)

    def test_boundary_02780(self):
        value = "x" * 2780
        self.assertEqual(bounded_text(value, 2780), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2779)

    def test_boundary_02781(self):
        value = "x" * 2781
        self.assertEqual(bounded_text(value, 2781), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2780)

    def test_boundary_02782(self):
        value = "x" * 2782
        self.assertEqual(bounded_text(value, 2782), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2781)

    def test_boundary_02783(self):
        value = "x" * 2783
        self.assertEqual(bounded_text(value, 2783), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2782)

    def test_boundary_02784(self):
        value = "x" * 2784
        self.assertEqual(bounded_text(value, 2784), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2783)

    def test_boundary_02785(self):
        value = "x" * 2785
        self.assertEqual(bounded_text(value, 2785), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2784)

    def test_boundary_02786(self):
        value = "x" * 2786
        self.assertEqual(bounded_text(value, 2786), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2785)

    def test_boundary_02787(self):
        value = "x" * 2787
        self.assertEqual(bounded_text(value, 2787), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2786)

    def test_boundary_02788(self):
        value = "x" * 2788
        self.assertEqual(bounded_text(value, 2788), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2787)

    def test_boundary_02789(self):
        value = "x" * 2789
        self.assertEqual(bounded_text(value, 2789), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2788)

    def test_boundary_02790(self):
        value = "x" * 2790
        self.assertEqual(bounded_text(value, 2790), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2789)

    def test_boundary_02791(self):
        value = "x" * 2791
        self.assertEqual(bounded_text(value, 2791), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2790)

    def test_boundary_02792(self):
        value = "x" * 2792
        self.assertEqual(bounded_text(value, 2792), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2791)

    def test_boundary_02793(self):
        value = "x" * 2793
        self.assertEqual(bounded_text(value, 2793), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2792)

    def test_boundary_02794(self):
        value = "x" * 2794
        self.assertEqual(bounded_text(value, 2794), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2793)

    def test_boundary_02795(self):
        value = "x" * 2795
        self.assertEqual(bounded_text(value, 2795), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2794)

    def test_boundary_02796(self):
        value = "x" * 2796
        self.assertEqual(bounded_text(value, 2796), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2795)

    def test_boundary_02797(self):
        value = "x" * 2797
        self.assertEqual(bounded_text(value, 2797), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2796)

    def test_boundary_02798(self):
        value = "x" * 2798
        self.assertEqual(bounded_text(value, 2798), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2797)

    def test_boundary_02799(self):
        value = "x" * 2799
        self.assertEqual(bounded_text(value, 2799), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2798)

    def test_boundary_02800(self):
        value = "x" * 2800
        self.assertEqual(bounded_text(value, 2800), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 2799)

