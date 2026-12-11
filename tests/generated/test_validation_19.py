"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_07601(self):
        value = "x" * 7601
        self.assertEqual(bounded_text(value, 7601), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7600)

    def test_boundary_07602(self):
        value = "x" * 7602
        self.assertEqual(bounded_text(value, 7602), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7601)

    def test_boundary_07603(self):
        value = "x" * 7603
        self.assertEqual(bounded_text(value, 7603), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7602)

    def test_boundary_07604(self):
        value = "x" * 7604
        self.assertEqual(bounded_text(value, 7604), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7603)

    def test_boundary_07605(self):
        value = "x" * 7605
        self.assertEqual(bounded_text(value, 7605), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7604)

    def test_boundary_07606(self):
        value = "x" * 7606
        self.assertEqual(bounded_text(value, 7606), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7605)

    def test_boundary_07607(self):
        value = "x" * 7607
        self.assertEqual(bounded_text(value, 7607), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7606)

    def test_boundary_07608(self):
        value = "x" * 7608
        self.assertEqual(bounded_text(value, 7608), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7607)

    def test_boundary_07609(self):
        value = "x" * 7609
        self.assertEqual(bounded_text(value, 7609), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7608)

    def test_boundary_07610(self):
        value = "x" * 7610
        self.assertEqual(bounded_text(value, 7610), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7609)

    def test_boundary_07611(self):
        value = "x" * 7611
        self.assertEqual(bounded_text(value, 7611), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7610)

    def test_boundary_07612(self):
        value = "x" * 7612
        self.assertEqual(bounded_text(value, 7612), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7611)

    def test_boundary_07613(self):
        value = "x" * 7613
        self.assertEqual(bounded_text(value, 7613), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7612)

    def test_boundary_07614(self):
        value = "x" * 7614
        self.assertEqual(bounded_text(value, 7614), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7613)

    def test_boundary_07615(self):
        value = "x" * 7615
        self.assertEqual(bounded_text(value, 7615), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7614)

    def test_boundary_07616(self):
        value = "x" * 7616
        self.assertEqual(bounded_text(value, 7616), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7615)

    def test_boundary_07617(self):
        value = "x" * 7617
        self.assertEqual(bounded_text(value, 7617), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7616)

    def test_boundary_07618(self):
        value = "x" * 7618
        self.assertEqual(bounded_text(value, 7618), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7617)

    def test_boundary_07619(self):
        value = "x" * 7619
        self.assertEqual(bounded_text(value, 7619), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7618)

    def test_boundary_07620(self):
        value = "x" * 7620
        self.assertEqual(bounded_text(value, 7620), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7619)

    def test_boundary_07621(self):
        value = "x" * 7621
        self.assertEqual(bounded_text(value, 7621), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7620)

    def test_boundary_07622(self):
        value = "x" * 7622
        self.assertEqual(bounded_text(value, 7622), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7621)

    def test_boundary_07623(self):
        value = "x" * 7623
        self.assertEqual(bounded_text(value, 7623), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7622)

    def test_boundary_07624(self):
        value = "x" * 7624
        self.assertEqual(bounded_text(value, 7624), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7623)

    def test_boundary_07625(self):
        value = "x" * 7625
        self.assertEqual(bounded_text(value, 7625), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7624)

    def test_boundary_07626(self):
        value = "x" * 7626
        self.assertEqual(bounded_text(value, 7626), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7625)

    def test_boundary_07627(self):
        value = "x" * 7627
        self.assertEqual(bounded_text(value, 7627), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7626)

    def test_boundary_07628(self):
        value = "x" * 7628
        self.assertEqual(bounded_text(value, 7628), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7627)

    def test_boundary_07629(self):
        value = "x" * 7629
        self.assertEqual(bounded_text(value, 7629), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7628)

    def test_boundary_07630(self):
        value = "x" * 7630
        self.assertEqual(bounded_text(value, 7630), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7629)

    def test_boundary_07631(self):
        value = "x" * 7631
        self.assertEqual(bounded_text(value, 7631), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7630)

    def test_boundary_07632(self):
        value = "x" * 7632
        self.assertEqual(bounded_text(value, 7632), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7631)

    def test_boundary_07633(self):
        value = "x" * 7633
        self.assertEqual(bounded_text(value, 7633), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7632)

    def test_boundary_07634(self):
        value = "x" * 7634
        self.assertEqual(bounded_text(value, 7634), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7633)

    def test_boundary_07635(self):
        value = "x" * 7635
        self.assertEqual(bounded_text(value, 7635), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7634)

    def test_boundary_07636(self):
        value = "x" * 7636
        self.assertEqual(bounded_text(value, 7636), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7635)

    def test_boundary_07637(self):
        value = "x" * 7637
        self.assertEqual(bounded_text(value, 7637), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7636)

    def test_boundary_07638(self):
        value = "x" * 7638
        self.assertEqual(bounded_text(value, 7638), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7637)

    def test_boundary_07639(self):
        value = "x" * 7639
        self.assertEqual(bounded_text(value, 7639), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7638)

    def test_boundary_07640(self):
        value = "x" * 7640
        self.assertEqual(bounded_text(value, 7640), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7639)

    def test_boundary_07641(self):
        value = "x" * 7641
        self.assertEqual(bounded_text(value, 7641), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7640)

    def test_boundary_07642(self):
        value = "x" * 7642
        self.assertEqual(bounded_text(value, 7642), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7641)

    def test_boundary_07643(self):
        value = "x" * 7643
        self.assertEqual(bounded_text(value, 7643), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7642)

    def test_boundary_07644(self):
        value = "x" * 7644
        self.assertEqual(bounded_text(value, 7644), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7643)

    def test_boundary_07645(self):
        value = "x" * 7645
        self.assertEqual(bounded_text(value, 7645), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7644)

    def test_boundary_07646(self):
        value = "x" * 7646
        self.assertEqual(bounded_text(value, 7646), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7645)

    def test_boundary_07647(self):
        value = "x" * 7647
        self.assertEqual(bounded_text(value, 7647), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7646)

    def test_boundary_07648(self):
        value = "x" * 7648
        self.assertEqual(bounded_text(value, 7648), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7647)

    def test_boundary_07649(self):
        value = "x" * 7649
        self.assertEqual(bounded_text(value, 7649), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7648)

    def test_boundary_07650(self):
        value = "x" * 7650
        self.assertEqual(bounded_text(value, 7650), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7649)

    def test_boundary_07651(self):
        value = "x" * 7651
        self.assertEqual(bounded_text(value, 7651), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7650)

    def test_boundary_07652(self):
        value = "x" * 7652
        self.assertEqual(bounded_text(value, 7652), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7651)

    def test_boundary_07653(self):
        value = "x" * 7653
        self.assertEqual(bounded_text(value, 7653), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7652)

    def test_boundary_07654(self):
        value = "x" * 7654
        self.assertEqual(bounded_text(value, 7654), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7653)

    def test_boundary_07655(self):
        value = "x" * 7655
        self.assertEqual(bounded_text(value, 7655), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7654)

    def test_boundary_07656(self):
        value = "x" * 7656
        self.assertEqual(bounded_text(value, 7656), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7655)

    def test_boundary_07657(self):
        value = "x" * 7657
        self.assertEqual(bounded_text(value, 7657), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7656)

    def test_boundary_07658(self):
        value = "x" * 7658
        self.assertEqual(bounded_text(value, 7658), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7657)

    def test_boundary_07659(self):
        value = "x" * 7659
        self.assertEqual(bounded_text(value, 7659), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7658)

    def test_boundary_07660(self):
        value = "x" * 7660
        self.assertEqual(bounded_text(value, 7660), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7659)

    def test_boundary_07661(self):
        value = "x" * 7661
        self.assertEqual(bounded_text(value, 7661), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7660)

    def test_boundary_07662(self):
        value = "x" * 7662
        self.assertEqual(bounded_text(value, 7662), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7661)

    def test_boundary_07663(self):
        value = "x" * 7663
        self.assertEqual(bounded_text(value, 7663), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7662)

    def test_boundary_07664(self):
        value = "x" * 7664
        self.assertEqual(bounded_text(value, 7664), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7663)

    def test_boundary_07665(self):
        value = "x" * 7665
        self.assertEqual(bounded_text(value, 7665), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7664)

    def test_boundary_07666(self):
        value = "x" * 7666
        self.assertEqual(bounded_text(value, 7666), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7665)

    def test_boundary_07667(self):
        value = "x" * 7667
        self.assertEqual(bounded_text(value, 7667), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7666)

    def test_boundary_07668(self):
        value = "x" * 7668
        self.assertEqual(bounded_text(value, 7668), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7667)

    def test_boundary_07669(self):
        value = "x" * 7669
        self.assertEqual(bounded_text(value, 7669), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7668)

    def test_boundary_07670(self):
        value = "x" * 7670
        self.assertEqual(bounded_text(value, 7670), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7669)

    def test_boundary_07671(self):
        value = "x" * 7671
        self.assertEqual(bounded_text(value, 7671), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7670)

    def test_boundary_07672(self):
        value = "x" * 7672
        self.assertEqual(bounded_text(value, 7672), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7671)

    def test_boundary_07673(self):
        value = "x" * 7673
        self.assertEqual(bounded_text(value, 7673), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7672)

    def test_boundary_07674(self):
        value = "x" * 7674
        self.assertEqual(bounded_text(value, 7674), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7673)

    def test_boundary_07675(self):
        value = "x" * 7675
        self.assertEqual(bounded_text(value, 7675), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7674)

    def test_boundary_07676(self):
        value = "x" * 7676
        self.assertEqual(bounded_text(value, 7676), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7675)

    def test_boundary_07677(self):
        value = "x" * 7677
        self.assertEqual(bounded_text(value, 7677), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7676)

    def test_boundary_07678(self):
        value = "x" * 7678
        self.assertEqual(bounded_text(value, 7678), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7677)

    def test_boundary_07679(self):
        value = "x" * 7679
        self.assertEqual(bounded_text(value, 7679), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7678)

    def test_boundary_07680(self):
        value = "x" * 7680
        self.assertEqual(bounded_text(value, 7680), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7679)

    def test_boundary_07681(self):
        value = "x" * 7681
        self.assertEqual(bounded_text(value, 7681), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7680)

    def test_boundary_07682(self):
        value = "x" * 7682
        self.assertEqual(bounded_text(value, 7682), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7681)

    def test_boundary_07683(self):
        value = "x" * 7683
        self.assertEqual(bounded_text(value, 7683), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7682)

    def test_boundary_07684(self):
        value = "x" * 7684
        self.assertEqual(bounded_text(value, 7684), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7683)

    def test_boundary_07685(self):
        value = "x" * 7685
        self.assertEqual(bounded_text(value, 7685), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7684)

    def test_boundary_07686(self):
        value = "x" * 7686
        self.assertEqual(bounded_text(value, 7686), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7685)

    def test_boundary_07687(self):
        value = "x" * 7687
        self.assertEqual(bounded_text(value, 7687), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7686)

    def test_boundary_07688(self):
        value = "x" * 7688
        self.assertEqual(bounded_text(value, 7688), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7687)

    def test_boundary_07689(self):
        value = "x" * 7689
        self.assertEqual(bounded_text(value, 7689), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7688)

    def test_boundary_07690(self):
        value = "x" * 7690
        self.assertEqual(bounded_text(value, 7690), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7689)

    def test_boundary_07691(self):
        value = "x" * 7691
        self.assertEqual(bounded_text(value, 7691), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7690)

    def test_boundary_07692(self):
        value = "x" * 7692
        self.assertEqual(bounded_text(value, 7692), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7691)

    def test_boundary_07693(self):
        value = "x" * 7693
        self.assertEqual(bounded_text(value, 7693), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7692)

    def test_boundary_07694(self):
        value = "x" * 7694
        self.assertEqual(bounded_text(value, 7694), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7693)

    def test_boundary_07695(self):
        value = "x" * 7695
        self.assertEqual(bounded_text(value, 7695), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7694)

    def test_boundary_07696(self):
        value = "x" * 7696
        self.assertEqual(bounded_text(value, 7696), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7695)

    def test_boundary_07697(self):
        value = "x" * 7697
        self.assertEqual(bounded_text(value, 7697), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7696)

    def test_boundary_07698(self):
        value = "x" * 7698
        self.assertEqual(bounded_text(value, 7698), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7697)

    def test_boundary_07699(self):
        value = "x" * 7699
        self.assertEqual(bounded_text(value, 7699), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7698)

    def test_boundary_07700(self):
        value = "x" * 7700
        self.assertEqual(bounded_text(value, 7700), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7699)

    def test_boundary_07701(self):
        value = "x" * 7701
        self.assertEqual(bounded_text(value, 7701), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7700)

    def test_boundary_07702(self):
        value = "x" * 7702
        self.assertEqual(bounded_text(value, 7702), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7701)

    def test_boundary_07703(self):
        value = "x" * 7703
        self.assertEqual(bounded_text(value, 7703), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7702)

    def test_boundary_07704(self):
        value = "x" * 7704
        self.assertEqual(bounded_text(value, 7704), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7703)

    def test_boundary_07705(self):
        value = "x" * 7705
        self.assertEqual(bounded_text(value, 7705), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7704)

    def test_boundary_07706(self):
        value = "x" * 7706
        self.assertEqual(bounded_text(value, 7706), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7705)

    def test_boundary_07707(self):
        value = "x" * 7707
        self.assertEqual(bounded_text(value, 7707), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7706)

    def test_boundary_07708(self):
        value = "x" * 7708
        self.assertEqual(bounded_text(value, 7708), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7707)

    def test_boundary_07709(self):
        value = "x" * 7709
        self.assertEqual(bounded_text(value, 7709), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7708)

    def test_boundary_07710(self):
        value = "x" * 7710
        self.assertEqual(bounded_text(value, 7710), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7709)

    def test_boundary_07711(self):
        value = "x" * 7711
        self.assertEqual(bounded_text(value, 7711), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7710)

    def test_boundary_07712(self):
        value = "x" * 7712
        self.assertEqual(bounded_text(value, 7712), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7711)

    def test_boundary_07713(self):
        value = "x" * 7713
        self.assertEqual(bounded_text(value, 7713), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7712)

    def test_boundary_07714(self):
        value = "x" * 7714
        self.assertEqual(bounded_text(value, 7714), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7713)

    def test_boundary_07715(self):
        value = "x" * 7715
        self.assertEqual(bounded_text(value, 7715), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7714)

    def test_boundary_07716(self):
        value = "x" * 7716
        self.assertEqual(bounded_text(value, 7716), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7715)

    def test_boundary_07717(self):
        value = "x" * 7717
        self.assertEqual(bounded_text(value, 7717), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7716)

    def test_boundary_07718(self):
        value = "x" * 7718
        self.assertEqual(bounded_text(value, 7718), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7717)

    def test_boundary_07719(self):
        value = "x" * 7719
        self.assertEqual(bounded_text(value, 7719), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7718)

    def test_boundary_07720(self):
        value = "x" * 7720
        self.assertEqual(bounded_text(value, 7720), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7719)

    def test_boundary_07721(self):
        value = "x" * 7721
        self.assertEqual(bounded_text(value, 7721), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7720)

    def test_boundary_07722(self):
        value = "x" * 7722
        self.assertEqual(bounded_text(value, 7722), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7721)

    def test_boundary_07723(self):
        value = "x" * 7723
        self.assertEqual(bounded_text(value, 7723), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7722)

    def test_boundary_07724(self):
        value = "x" * 7724
        self.assertEqual(bounded_text(value, 7724), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7723)

    def test_boundary_07725(self):
        value = "x" * 7725
        self.assertEqual(bounded_text(value, 7725), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7724)

    def test_boundary_07726(self):
        value = "x" * 7726
        self.assertEqual(bounded_text(value, 7726), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7725)

    def test_boundary_07727(self):
        value = "x" * 7727
        self.assertEqual(bounded_text(value, 7727), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7726)

    def test_boundary_07728(self):
        value = "x" * 7728
        self.assertEqual(bounded_text(value, 7728), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7727)

    def test_boundary_07729(self):
        value = "x" * 7729
        self.assertEqual(bounded_text(value, 7729), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7728)

    def test_boundary_07730(self):
        value = "x" * 7730
        self.assertEqual(bounded_text(value, 7730), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7729)

    def test_boundary_07731(self):
        value = "x" * 7731
        self.assertEqual(bounded_text(value, 7731), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7730)

    def test_boundary_07732(self):
        value = "x" * 7732
        self.assertEqual(bounded_text(value, 7732), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7731)

    def test_boundary_07733(self):
        value = "x" * 7733
        self.assertEqual(bounded_text(value, 7733), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7732)

    def test_boundary_07734(self):
        value = "x" * 7734
        self.assertEqual(bounded_text(value, 7734), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7733)

    def test_boundary_07735(self):
        value = "x" * 7735
        self.assertEqual(bounded_text(value, 7735), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7734)

    def test_boundary_07736(self):
        value = "x" * 7736
        self.assertEqual(bounded_text(value, 7736), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7735)

    def test_boundary_07737(self):
        value = "x" * 7737
        self.assertEqual(bounded_text(value, 7737), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7736)

    def test_boundary_07738(self):
        value = "x" * 7738
        self.assertEqual(bounded_text(value, 7738), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7737)

    def test_boundary_07739(self):
        value = "x" * 7739
        self.assertEqual(bounded_text(value, 7739), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7738)

    def test_boundary_07740(self):
        value = "x" * 7740
        self.assertEqual(bounded_text(value, 7740), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7739)

    def test_boundary_07741(self):
        value = "x" * 7741
        self.assertEqual(bounded_text(value, 7741), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7740)

    def test_boundary_07742(self):
        value = "x" * 7742
        self.assertEqual(bounded_text(value, 7742), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7741)

    def test_boundary_07743(self):
        value = "x" * 7743
        self.assertEqual(bounded_text(value, 7743), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7742)

    def test_boundary_07744(self):
        value = "x" * 7744
        self.assertEqual(bounded_text(value, 7744), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7743)

    def test_boundary_07745(self):
        value = "x" * 7745
        self.assertEqual(bounded_text(value, 7745), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7744)

    def test_boundary_07746(self):
        value = "x" * 7746
        self.assertEqual(bounded_text(value, 7746), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7745)

    def test_boundary_07747(self):
        value = "x" * 7747
        self.assertEqual(bounded_text(value, 7747), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7746)

    def test_boundary_07748(self):
        value = "x" * 7748
        self.assertEqual(bounded_text(value, 7748), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7747)

    def test_boundary_07749(self):
        value = "x" * 7749
        self.assertEqual(bounded_text(value, 7749), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7748)

    def test_boundary_07750(self):
        value = "x" * 7750
        self.assertEqual(bounded_text(value, 7750), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7749)

    def test_boundary_07751(self):
        value = "x" * 7751
        self.assertEqual(bounded_text(value, 7751), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7750)

    def test_boundary_07752(self):
        value = "x" * 7752
        self.assertEqual(bounded_text(value, 7752), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7751)

    def test_boundary_07753(self):
        value = "x" * 7753
        self.assertEqual(bounded_text(value, 7753), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7752)

    def test_boundary_07754(self):
        value = "x" * 7754
        self.assertEqual(bounded_text(value, 7754), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7753)

    def test_boundary_07755(self):
        value = "x" * 7755
        self.assertEqual(bounded_text(value, 7755), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7754)

    def test_boundary_07756(self):
        value = "x" * 7756
        self.assertEqual(bounded_text(value, 7756), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7755)

    def test_boundary_07757(self):
        value = "x" * 7757
        self.assertEqual(bounded_text(value, 7757), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7756)

    def test_boundary_07758(self):
        value = "x" * 7758
        self.assertEqual(bounded_text(value, 7758), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7757)

    def test_boundary_07759(self):
        value = "x" * 7759
        self.assertEqual(bounded_text(value, 7759), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7758)

    def test_boundary_07760(self):
        value = "x" * 7760
        self.assertEqual(bounded_text(value, 7760), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7759)

    def test_boundary_07761(self):
        value = "x" * 7761
        self.assertEqual(bounded_text(value, 7761), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7760)

    def test_boundary_07762(self):
        value = "x" * 7762
        self.assertEqual(bounded_text(value, 7762), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7761)

    def test_boundary_07763(self):
        value = "x" * 7763
        self.assertEqual(bounded_text(value, 7763), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7762)

    def test_boundary_07764(self):
        value = "x" * 7764
        self.assertEqual(bounded_text(value, 7764), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7763)

    def test_boundary_07765(self):
        value = "x" * 7765
        self.assertEqual(bounded_text(value, 7765), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7764)

    def test_boundary_07766(self):
        value = "x" * 7766
        self.assertEqual(bounded_text(value, 7766), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7765)

    def test_boundary_07767(self):
        value = "x" * 7767
        self.assertEqual(bounded_text(value, 7767), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7766)

    def test_boundary_07768(self):
        value = "x" * 7768
        self.assertEqual(bounded_text(value, 7768), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7767)

    def test_boundary_07769(self):
        value = "x" * 7769
        self.assertEqual(bounded_text(value, 7769), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7768)

    def test_boundary_07770(self):
        value = "x" * 7770
        self.assertEqual(bounded_text(value, 7770), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7769)

    def test_boundary_07771(self):
        value = "x" * 7771
        self.assertEqual(bounded_text(value, 7771), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7770)

    def test_boundary_07772(self):
        value = "x" * 7772
        self.assertEqual(bounded_text(value, 7772), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7771)

    def test_boundary_07773(self):
        value = "x" * 7773
        self.assertEqual(bounded_text(value, 7773), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7772)

    def test_boundary_07774(self):
        value = "x" * 7774
        self.assertEqual(bounded_text(value, 7774), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7773)

    def test_boundary_07775(self):
        value = "x" * 7775
        self.assertEqual(bounded_text(value, 7775), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7774)

    def test_boundary_07776(self):
        value = "x" * 7776
        self.assertEqual(bounded_text(value, 7776), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7775)

    def test_boundary_07777(self):
        value = "x" * 7777
        self.assertEqual(bounded_text(value, 7777), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7776)

    def test_boundary_07778(self):
        value = "x" * 7778
        self.assertEqual(bounded_text(value, 7778), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7777)

    def test_boundary_07779(self):
        value = "x" * 7779
        self.assertEqual(bounded_text(value, 7779), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7778)

    def test_boundary_07780(self):
        value = "x" * 7780
        self.assertEqual(bounded_text(value, 7780), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7779)

    def test_boundary_07781(self):
        value = "x" * 7781
        self.assertEqual(bounded_text(value, 7781), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7780)

    def test_boundary_07782(self):
        value = "x" * 7782
        self.assertEqual(bounded_text(value, 7782), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7781)

    def test_boundary_07783(self):
        value = "x" * 7783
        self.assertEqual(bounded_text(value, 7783), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7782)

    def test_boundary_07784(self):
        value = "x" * 7784
        self.assertEqual(bounded_text(value, 7784), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7783)

    def test_boundary_07785(self):
        value = "x" * 7785
        self.assertEqual(bounded_text(value, 7785), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7784)

    def test_boundary_07786(self):
        value = "x" * 7786
        self.assertEqual(bounded_text(value, 7786), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7785)

    def test_boundary_07787(self):
        value = "x" * 7787
        self.assertEqual(bounded_text(value, 7787), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7786)

    def test_boundary_07788(self):
        value = "x" * 7788
        self.assertEqual(bounded_text(value, 7788), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7787)

    def test_boundary_07789(self):
        value = "x" * 7789
        self.assertEqual(bounded_text(value, 7789), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7788)

    def test_boundary_07790(self):
        value = "x" * 7790
        self.assertEqual(bounded_text(value, 7790), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7789)

    def test_boundary_07791(self):
        value = "x" * 7791
        self.assertEqual(bounded_text(value, 7791), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7790)

    def test_boundary_07792(self):
        value = "x" * 7792
        self.assertEqual(bounded_text(value, 7792), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7791)

    def test_boundary_07793(self):
        value = "x" * 7793
        self.assertEqual(bounded_text(value, 7793), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7792)

    def test_boundary_07794(self):
        value = "x" * 7794
        self.assertEqual(bounded_text(value, 7794), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7793)

    def test_boundary_07795(self):
        value = "x" * 7795
        self.assertEqual(bounded_text(value, 7795), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7794)

    def test_boundary_07796(self):
        value = "x" * 7796
        self.assertEqual(bounded_text(value, 7796), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7795)

    def test_boundary_07797(self):
        value = "x" * 7797
        self.assertEqual(bounded_text(value, 7797), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7796)

    def test_boundary_07798(self):
        value = "x" * 7798
        self.assertEqual(bounded_text(value, 7798), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7797)

    def test_boundary_07799(self):
        value = "x" * 7799
        self.assertEqual(bounded_text(value, 7799), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7798)

    def test_boundary_07800(self):
        value = "x" * 7800
        self.assertEqual(bounded_text(value, 7800), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7799)

    def test_boundary_07801(self):
        value = "x" * 7801
        self.assertEqual(bounded_text(value, 7801), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7800)

    def test_boundary_07802(self):
        value = "x" * 7802
        self.assertEqual(bounded_text(value, 7802), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7801)

    def test_boundary_07803(self):
        value = "x" * 7803
        self.assertEqual(bounded_text(value, 7803), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7802)

    def test_boundary_07804(self):
        value = "x" * 7804
        self.assertEqual(bounded_text(value, 7804), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7803)

    def test_boundary_07805(self):
        value = "x" * 7805
        self.assertEqual(bounded_text(value, 7805), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7804)

    def test_boundary_07806(self):
        value = "x" * 7806
        self.assertEqual(bounded_text(value, 7806), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7805)

    def test_boundary_07807(self):
        value = "x" * 7807
        self.assertEqual(bounded_text(value, 7807), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7806)

    def test_boundary_07808(self):
        value = "x" * 7808
        self.assertEqual(bounded_text(value, 7808), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7807)

    def test_boundary_07809(self):
        value = "x" * 7809
        self.assertEqual(bounded_text(value, 7809), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7808)

    def test_boundary_07810(self):
        value = "x" * 7810
        self.assertEqual(bounded_text(value, 7810), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7809)

    def test_boundary_07811(self):
        value = "x" * 7811
        self.assertEqual(bounded_text(value, 7811), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7810)

    def test_boundary_07812(self):
        value = "x" * 7812
        self.assertEqual(bounded_text(value, 7812), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7811)

    def test_boundary_07813(self):
        value = "x" * 7813
        self.assertEqual(bounded_text(value, 7813), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7812)

    def test_boundary_07814(self):
        value = "x" * 7814
        self.assertEqual(bounded_text(value, 7814), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7813)

    def test_boundary_07815(self):
        value = "x" * 7815
        self.assertEqual(bounded_text(value, 7815), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7814)

    def test_boundary_07816(self):
        value = "x" * 7816
        self.assertEqual(bounded_text(value, 7816), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7815)

    def test_boundary_07817(self):
        value = "x" * 7817
        self.assertEqual(bounded_text(value, 7817), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7816)

    def test_boundary_07818(self):
        value = "x" * 7818
        self.assertEqual(bounded_text(value, 7818), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7817)

    def test_boundary_07819(self):
        value = "x" * 7819
        self.assertEqual(bounded_text(value, 7819), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7818)

    def test_boundary_07820(self):
        value = "x" * 7820
        self.assertEqual(bounded_text(value, 7820), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7819)

    def test_boundary_07821(self):
        value = "x" * 7821
        self.assertEqual(bounded_text(value, 7821), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7820)

    def test_boundary_07822(self):
        value = "x" * 7822
        self.assertEqual(bounded_text(value, 7822), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7821)

    def test_boundary_07823(self):
        value = "x" * 7823
        self.assertEqual(bounded_text(value, 7823), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7822)

    def test_boundary_07824(self):
        value = "x" * 7824
        self.assertEqual(bounded_text(value, 7824), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7823)

    def test_boundary_07825(self):
        value = "x" * 7825
        self.assertEqual(bounded_text(value, 7825), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7824)

    def test_boundary_07826(self):
        value = "x" * 7826
        self.assertEqual(bounded_text(value, 7826), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7825)

    def test_boundary_07827(self):
        value = "x" * 7827
        self.assertEqual(bounded_text(value, 7827), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7826)

    def test_boundary_07828(self):
        value = "x" * 7828
        self.assertEqual(bounded_text(value, 7828), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7827)

    def test_boundary_07829(self):
        value = "x" * 7829
        self.assertEqual(bounded_text(value, 7829), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7828)

    def test_boundary_07830(self):
        value = "x" * 7830
        self.assertEqual(bounded_text(value, 7830), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7829)

    def test_boundary_07831(self):
        value = "x" * 7831
        self.assertEqual(bounded_text(value, 7831), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7830)

    def test_boundary_07832(self):
        value = "x" * 7832
        self.assertEqual(bounded_text(value, 7832), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7831)

    def test_boundary_07833(self):
        value = "x" * 7833
        self.assertEqual(bounded_text(value, 7833), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7832)

    def test_boundary_07834(self):
        value = "x" * 7834
        self.assertEqual(bounded_text(value, 7834), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7833)

    def test_boundary_07835(self):
        value = "x" * 7835
        self.assertEqual(bounded_text(value, 7835), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7834)

    def test_boundary_07836(self):
        value = "x" * 7836
        self.assertEqual(bounded_text(value, 7836), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7835)

    def test_boundary_07837(self):
        value = "x" * 7837
        self.assertEqual(bounded_text(value, 7837), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7836)

    def test_boundary_07838(self):
        value = "x" * 7838
        self.assertEqual(bounded_text(value, 7838), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7837)

    def test_boundary_07839(self):
        value = "x" * 7839
        self.assertEqual(bounded_text(value, 7839), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7838)

    def test_boundary_07840(self):
        value = "x" * 7840
        self.assertEqual(bounded_text(value, 7840), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7839)

    def test_boundary_07841(self):
        value = "x" * 7841
        self.assertEqual(bounded_text(value, 7841), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7840)

    def test_boundary_07842(self):
        value = "x" * 7842
        self.assertEqual(bounded_text(value, 7842), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7841)

    def test_boundary_07843(self):
        value = "x" * 7843
        self.assertEqual(bounded_text(value, 7843), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7842)

    def test_boundary_07844(self):
        value = "x" * 7844
        self.assertEqual(bounded_text(value, 7844), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7843)

    def test_boundary_07845(self):
        value = "x" * 7845
        self.assertEqual(bounded_text(value, 7845), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7844)

    def test_boundary_07846(self):
        value = "x" * 7846
        self.assertEqual(bounded_text(value, 7846), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7845)

    def test_boundary_07847(self):
        value = "x" * 7847
        self.assertEqual(bounded_text(value, 7847), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7846)

    def test_boundary_07848(self):
        value = "x" * 7848
        self.assertEqual(bounded_text(value, 7848), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7847)

    def test_boundary_07849(self):
        value = "x" * 7849
        self.assertEqual(bounded_text(value, 7849), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7848)

    def test_boundary_07850(self):
        value = "x" * 7850
        self.assertEqual(bounded_text(value, 7850), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7849)

    def test_boundary_07851(self):
        value = "x" * 7851
        self.assertEqual(bounded_text(value, 7851), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7850)

    def test_boundary_07852(self):
        value = "x" * 7852
        self.assertEqual(bounded_text(value, 7852), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7851)

    def test_boundary_07853(self):
        value = "x" * 7853
        self.assertEqual(bounded_text(value, 7853), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7852)

    def test_boundary_07854(self):
        value = "x" * 7854
        self.assertEqual(bounded_text(value, 7854), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7853)

    def test_boundary_07855(self):
        value = "x" * 7855
        self.assertEqual(bounded_text(value, 7855), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7854)

    def test_boundary_07856(self):
        value = "x" * 7856
        self.assertEqual(bounded_text(value, 7856), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7855)

    def test_boundary_07857(self):
        value = "x" * 7857
        self.assertEqual(bounded_text(value, 7857), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7856)

    def test_boundary_07858(self):
        value = "x" * 7858
        self.assertEqual(bounded_text(value, 7858), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7857)

    def test_boundary_07859(self):
        value = "x" * 7859
        self.assertEqual(bounded_text(value, 7859), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7858)

    def test_boundary_07860(self):
        value = "x" * 7860
        self.assertEqual(bounded_text(value, 7860), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7859)

    def test_boundary_07861(self):
        value = "x" * 7861
        self.assertEqual(bounded_text(value, 7861), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7860)

    def test_boundary_07862(self):
        value = "x" * 7862
        self.assertEqual(bounded_text(value, 7862), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7861)

    def test_boundary_07863(self):
        value = "x" * 7863
        self.assertEqual(bounded_text(value, 7863), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7862)

    def test_boundary_07864(self):
        value = "x" * 7864
        self.assertEqual(bounded_text(value, 7864), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7863)

    def test_boundary_07865(self):
        value = "x" * 7865
        self.assertEqual(bounded_text(value, 7865), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7864)

    def test_boundary_07866(self):
        value = "x" * 7866
        self.assertEqual(bounded_text(value, 7866), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7865)

    def test_boundary_07867(self):
        value = "x" * 7867
        self.assertEqual(bounded_text(value, 7867), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7866)

    def test_boundary_07868(self):
        value = "x" * 7868
        self.assertEqual(bounded_text(value, 7868), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7867)

    def test_boundary_07869(self):
        value = "x" * 7869
        self.assertEqual(bounded_text(value, 7869), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7868)

    def test_boundary_07870(self):
        value = "x" * 7870
        self.assertEqual(bounded_text(value, 7870), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7869)

    def test_boundary_07871(self):
        value = "x" * 7871
        self.assertEqual(bounded_text(value, 7871), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7870)

    def test_boundary_07872(self):
        value = "x" * 7872
        self.assertEqual(bounded_text(value, 7872), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7871)

    def test_boundary_07873(self):
        value = "x" * 7873
        self.assertEqual(bounded_text(value, 7873), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7872)

    def test_boundary_07874(self):
        value = "x" * 7874
        self.assertEqual(bounded_text(value, 7874), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7873)

    def test_boundary_07875(self):
        value = "x" * 7875
        self.assertEqual(bounded_text(value, 7875), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7874)

    def test_boundary_07876(self):
        value = "x" * 7876
        self.assertEqual(bounded_text(value, 7876), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7875)

    def test_boundary_07877(self):
        value = "x" * 7877
        self.assertEqual(bounded_text(value, 7877), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7876)

    def test_boundary_07878(self):
        value = "x" * 7878
        self.assertEqual(bounded_text(value, 7878), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7877)

    def test_boundary_07879(self):
        value = "x" * 7879
        self.assertEqual(bounded_text(value, 7879), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7878)

    def test_boundary_07880(self):
        value = "x" * 7880
        self.assertEqual(bounded_text(value, 7880), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7879)

    def test_boundary_07881(self):
        value = "x" * 7881
        self.assertEqual(bounded_text(value, 7881), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7880)

    def test_boundary_07882(self):
        value = "x" * 7882
        self.assertEqual(bounded_text(value, 7882), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7881)

    def test_boundary_07883(self):
        value = "x" * 7883
        self.assertEqual(bounded_text(value, 7883), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7882)

    def test_boundary_07884(self):
        value = "x" * 7884
        self.assertEqual(bounded_text(value, 7884), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7883)

    def test_boundary_07885(self):
        value = "x" * 7885
        self.assertEqual(bounded_text(value, 7885), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7884)

    def test_boundary_07886(self):
        value = "x" * 7886
        self.assertEqual(bounded_text(value, 7886), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7885)

    def test_boundary_07887(self):
        value = "x" * 7887
        self.assertEqual(bounded_text(value, 7887), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7886)

    def test_boundary_07888(self):
        value = "x" * 7888
        self.assertEqual(bounded_text(value, 7888), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7887)

    def test_boundary_07889(self):
        value = "x" * 7889
        self.assertEqual(bounded_text(value, 7889), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7888)

    def test_boundary_07890(self):
        value = "x" * 7890
        self.assertEqual(bounded_text(value, 7890), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7889)

    def test_boundary_07891(self):
        value = "x" * 7891
        self.assertEqual(bounded_text(value, 7891), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7890)

    def test_boundary_07892(self):
        value = "x" * 7892
        self.assertEqual(bounded_text(value, 7892), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7891)

    def test_boundary_07893(self):
        value = "x" * 7893
        self.assertEqual(bounded_text(value, 7893), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7892)

    def test_boundary_07894(self):
        value = "x" * 7894
        self.assertEqual(bounded_text(value, 7894), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7893)

    def test_boundary_07895(self):
        value = "x" * 7895
        self.assertEqual(bounded_text(value, 7895), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7894)

    def test_boundary_07896(self):
        value = "x" * 7896
        self.assertEqual(bounded_text(value, 7896), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7895)

    def test_boundary_07897(self):
        value = "x" * 7897
        self.assertEqual(bounded_text(value, 7897), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7896)

    def test_boundary_07898(self):
        value = "x" * 7898
        self.assertEqual(bounded_text(value, 7898), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7897)

    def test_boundary_07899(self):
        value = "x" * 7899
        self.assertEqual(bounded_text(value, 7899), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7898)

    def test_boundary_07900(self):
        value = "x" * 7900
        self.assertEqual(bounded_text(value, 7900), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7899)

    def test_boundary_07901(self):
        value = "x" * 7901
        self.assertEqual(bounded_text(value, 7901), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7900)

    def test_boundary_07902(self):
        value = "x" * 7902
        self.assertEqual(bounded_text(value, 7902), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7901)

    def test_boundary_07903(self):
        value = "x" * 7903
        self.assertEqual(bounded_text(value, 7903), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7902)

    def test_boundary_07904(self):
        value = "x" * 7904
        self.assertEqual(bounded_text(value, 7904), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7903)

    def test_boundary_07905(self):
        value = "x" * 7905
        self.assertEqual(bounded_text(value, 7905), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7904)

    def test_boundary_07906(self):
        value = "x" * 7906
        self.assertEqual(bounded_text(value, 7906), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7905)

    def test_boundary_07907(self):
        value = "x" * 7907
        self.assertEqual(bounded_text(value, 7907), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7906)

    def test_boundary_07908(self):
        value = "x" * 7908
        self.assertEqual(bounded_text(value, 7908), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7907)

    def test_boundary_07909(self):
        value = "x" * 7909
        self.assertEqual(bounded_text(value, 7909), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7908)

    def test_boundary_07910(self):
        value = "x" * 7910
        self.assertEqual(bounded_text(value, 7910), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7909)

    def test_boundary_07911(self):
        value = "x" * 7911
        self.assertEqual(bounded_text(value, 7911), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7910)

    def test_boundary_07912(self):
        value = "x" * 7912
        self.assertEqual(bounded_text(value, 7912), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7911)

    def test_boundary_07913(self):
        value = "x" * 7913
        self.assertEqual(bounded_text(value, 7913), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7912)

    def test_boundary_07914(self):
        value = "x" * 7914
        self.assertEqual(bounded_text(value, 7914), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7913)

    def test_boundary_07915(self):
        value = "x" * 7915
        self.assertEqual(bounded_text(value, 7915), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7914)

    def test_boundary_07916(self):
        value = "x" * 7916
        self.assertEqual(bounded_text(value, 7916), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7915)

    def test_boundary_07917(self):
        value = "x" * 7917
        self.assertEqual(bounded_text(value, 7917), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7916)

    def test_boundary_07918(self):
        value = "x" * 7918
        self.assertEqual(bounded_text(value, 7918), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7917)

    def test_boundary_07919(self):
        value = "x" * 7919
        self.assertEqual(bounded_text(value, 7919), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7918)

    def test_boundary_07920(self):
        value = "x" * 7920
        self.assertEqual(bounded_text(value, 7920), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7919)

    def test_boundary_07921(self):
        value = "x" * 7921
        self.assertEqual(bounded_text(value, 7921), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7920)

    def test_boundary_07922(self):
        value = "x" * 7922
        self.assertEqual(bounded_text(value, 7922), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7921)

    def test_boundary_07923(self):
        value = "x" * 7923
        self.assertEqual(bounded_text(value, 7923), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7922)

    def test_boundary_07924(self):
        value = "x" * 7924
        self.assertEqual(bounded_text(value, 7924), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7923)

    def test_boundary_07925(self):
        value = "x" * 7925
        self.assertEqual(bounded_text(value, 7925), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7924)

    def test_boundary_07926(self):
        value = "x" * 7926
        self.assertEqual(bounded_text(value, 7926), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7925)

    def test_boundary_07927(self):
        value = "x" * 7927
        self.assertEqual(bounded_text(value, 7927), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7926)

    def test_boundary_07928(self):
        value = "x" * 7928
        self.assertEqual(bounded_text(value, 7928), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7927)

    def test_boundary_07929(self):
        value = "x" * 7929
        self.assertEqual(bounded_text(value, 7929), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7928)

    def test_boundary_07930(self):
        value = "x" * 7930
        self.assertEqual(bounded_text(value, 7930), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7929)

    def test_boundary_07931(self):
        value = "x" * 7931
        self.assertEqual(bounded_text(value, 7931), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7930)

    def test_boundary_07932(self):
        value = "x" * 7932
        self.assertEqual(bounded_text(value, 7932), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7931)

    def test_boundary_07933(self):
        value = "x" * 7933
        self.assertEqual(bounded_text(value, 7933), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7932)

    def test_boundary_07934(self):
        value = "x" * 7934
        self.assertEqual(bounded_text(value, 7934), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7933)

    def test_boundary_07935(self):
        value = "x" * 7935
        self.assertEqual(bounded_text(value, 7935), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7934)

    def test_boundary_07936(self):
        value = "x" * 7936
        self.assertEqual(bounded_text(value, 7936), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7935)

    def test_boundary_07937(self):
        value = "x" * 7937
        self.assertEqual(bounded_text(value, 7937), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7936)

    def test_boundary_07938(self):
        value = "x" * 7938
        self.assertEqual(bounded_text(value, 7938), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7937)

    def test_boundary_07939(self):
        value = "x" * 7939
        self.assertEqual(bounded_text(value, 7939), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7938)

    def test_boundary_07940(self):
        value = "x" * 7940
        self.assertEqual(bounded_text(value, 7940), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7939)

    def test_boundary_07941(self):
        value = "x" * 7941
        self.assertEqual(bounded_text(value, 7941), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7940)

    def test_boundary_07942(self):
        value = "x" * 7942
        self.assertEqual(bounded_text(value, 7942), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7941)

    def test_boundary_07943(self):
        value = "x" * 7943
        self.assertEqual(bounded_text(value, 7943), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7942)

    def test_boundary_07944(self):
        value = "x" * 7944
        self.assertEqual(bounded_text(value, 7944), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7943)

    def test_boundary_07945(self):
        value = "x" * 7945
        self.assertEqual(bounded_text(value, 7945), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7944)

    def test_boundary_07946(self):
        value = "x" * 7946
        self.assertEqual(bounded_text(value, 7946), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7945)

    def test_boundary_07947(self):
        value = "x" * 7947
        self.assertEqual(bounded_text(value, 7947), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7946)

    def test_boundary_07948(self):
        value = "x" * 7948
        self.assertEqual(bounded_text(value, 7948), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7947)

    def test_boundary_07949(self):
        value = "x" * 7949
        self.assertEqual(bounded_text(value, 7949), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7948)

    def test_boundary_07950(self):
        value = "x" * 7950
        self.assertEqual(bounded_text(value, 7950), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7949)

    def test_boundary_07951(self):
        value = "x" * 7951
        self.assertEqual(bounded_text(value, 7951), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7950)

    def test_boundary_07952(self):
        value = "x" * 7952
        self.assertEqual(bounded_text(value, 7952), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7951)

    def test_boundary_07953(self):
        value = "x" * 7953
        self.assertEqual(bounded_text(value, 7953), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7952)

    def test_boundary_07954(self):
        value = "x" * 7954
        self.assertEqual(bounded_text(value, 7954), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7953)

    def test_boundary_07955(self):
        value = "x" * 7955
        self.assertEqual(bounded_text(value, 7955), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7954)

    def test_boundary_07956(self):
        value = "x" * 7956
        self.assertEqual(bounded_text(value, 7956), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7955)

    def test_boundary_07957(self):
        value = "x" * 7957
        self.assertEqual(bounded_text(value, 7957), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7956)

    def test_boundary_07958(self):
        value = "x" * 7958
        self.assertEqual(bounded_text(value, 7958), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7957)

    def test_boundary_07959(self):
        value = "x" * 7959
        self.assertEqual(bounded_text(value, 7959), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7958)

    def test_boundary_07960(self):
        value = "x" * 7960
        self.assertEqual(bounded_text(value, 7960), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7959)

    def test_boundary_07961(self):
        value = "x" * 7961
        self.assertEqual(bounded_text(value, 7961), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7960)

    def test_boundary_07962(self):
        value = "x" * 7962
        self.assertEqual(bounded_text(value, 7962), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7961)

    def test_boundary_07963(self):
        value = "x" * 7963
        self.assertEqual(bounded_text(value, 7963), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7962)

    def test_boundary_07964(self):
        value = "x" * 7964
        self.assertEqual(bounded_text(value, 7964), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7963)

    def test_boundary_07965(self):
        value = "x" * 7965
        self.assertEqual(bounded_text(value, 7965), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7964)

    def test_boundary_07966(self):
        value = "x" * 7966
        self.assertEqual(bounded_text(value, 7966), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7965)

    def test_boundary_07967(self):
        value = "x" * 7967
        self.assertEqual(bounded_text(value, 7967), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7966)

    def test_boundary_07968(self):
        value = "x" * 7968
        self.assertEqual(bounded_text(value, 7968), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7967)

    def test_boundary_07969(self):
        value = "x" * 7969
        self.assertEqual(bounded_text(value, 7969), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7968)

    def test_boundary_07970(self):
        value = "x" * 7970
        self.assertEqual(bounded_text(value, 7970), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7969)

    def test_boundary_07971(self):
        value = "x" * 7971
        self.assertEqual(bounded_text(value, 7971), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7970)

    def test_boundary_07972(self):
        value = "x" * 7972
        self.assertEqual(bounded_text(value, 7972), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7971)

    def test_boundary_07973(self):
        value = "x" * 7973
        self.assertEqual(bounded_text(value, 7973), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7972)

    def test_boundary_07974(self):
        value = "x" * 7974
        self.assertEqual(bounded_text(value, 7974), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7973)

    def test_boundary_07975(self):
        value = "x" * 7975
        self.assertEqual(bounded_text(value, 7975), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7974)

    def test_boundary_07976(self):
        value = "x" * 7976
        self.assertEqual(bounded_text(value, 7976), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7975)

    def test_boundary_07977(self):
        value = "x" * 7977
        self.assertEqual(bounded_text(value, 7977), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7976)

    def test_boundary_07978(self):
        value = "x" * 7978
        self.assertEqual(bounded_text(value, 7978), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7977)

    def test_boundary_07979(self):
        value = "x" * 7979
        self.assertEqual(bounded_text(value, 7979), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7978)

    def test_boundary_07980(self):
        value = "x" * 7980
        self.assertEqual(bounded_text(value, 7980), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7979)

    def test_boundary_07981(self):
        value = "x" * 7981
        self.assertEqual(bounded_text(value, 7981), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7980)

    def test_boundary_07982(self):
        value = "x" * 7982
        self.assertEqual(bounded_text(value, 7982), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7981)

    def test_boundary_07983(self):
        value = "x" * 7983
        self.assertEqual(bounded_text(value, 7983), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7982)

    def test_boundary_07984(self):
        value = "x" * 7984
        self.assertEqual(bounded_text(value, 7984), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7983)

    def test_boundary_07985(self):
        value = "x" * 7985
        self.assertEqual(bounded_text(value, 7985), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7984)

    def test_boundary_07986(self):
        value = "x" * 7986
        self.assertEqual(bounded_text(value, 7986), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7985)

    def test_boundary_07987(self):
        value = "x" * 7987
        self.assertEqual(bounded_text(value, 7987), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7986)

    def test_boundary_07988(self):
        value = "x" * 7988
        self.assertEqual(bounded_text(value, 7988), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7987)

    def test_boundary_07989(self):
        value = "x" * 7989
        self.assertEqual(bounded_text(value, 7989), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7988)

    def test_boundary_07990(self):
        value = "x" * 7990
        self.assertEqual(bounded_text(value, 7990), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7989)

    def test_boundary_07991(self):
        value = "x" * 7991
        self.assertEqual(bounded_text(value, 7991), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7990)

    def test_boundary_07992(self):
        value = "x" * 7992
        self.assertEqual(bounded_text(value, 7992), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7991)

    def test_boundary_07993(self):
        value = "x" * 7993
        self.assertEqual(bounded_text(value, 7993), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7992)

    def test_boundary_07994(self):
        value = "x" * 7994
        self.assertEqual(bounded_text(value, 7994), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7993)

    def test_boundary_07995(self):
        value = "x" * 7995
        self.assertEqual(bounded_text(value, 7995), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7994)

    def test_boundary_07996(self):
        value = "x" * 7996
        self.assertEqual(bounded_text(value, 7996), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7995)

    def test_boundary_07997(self):
        value = "x" * 7997
        self.assertEqual(bounded_text(value, 7997), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7996)

    def test_boundary_07998(self):
        value = "x" * 7998
        self.assertEqual(bounded_text(value, 7998), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7997)

    def test_boundary_07999(self):
        value = "x" * 7999
        self.assertEqual(bounded_text(value, 7999), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7998)

    def test_boundary_08000(self):
        value = "x" * 8000
        self.assertEqual(bounded_text(value, 8000), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7999)

