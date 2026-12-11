"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_05601(self):
        value = "x" * 5601
        self.assertEqual(bounded_text(value, 5601), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5600)

    def test_boundary_05602(self):
        value = "x" * 5602
        self.assertEqual(bounded_text(value, 5602), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5601)

    def test_boundary_05603(self):
        value = "x" * 5603
        self.assertEqual(bounded_text(value, 5603), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5602)

    def test_boundary_05604(self):
        value = "x" * 5604
        self.assertEqual(bounded_text(value, 5604), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5603)

    def test_boundary_05605(self):
        value = "x" * 5605
        self.assertEqual(bounded_text(value, 5605), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5604)

    def test_boundary_05606(self):
        value = "x" * 5606
        self.assertEqual(bounded_text(value, 5606), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5605)

    def test_boundary_05607(self):
        value = "x" * 5607
        self.assertEqual(bounded_text(value, 5607), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5606)

    def test_boundary_05608(self):
        value = "x" * 5608
        self.assertEqual(bounded_text(value, 5608), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5607)

    def test_boundary_05609(self):
        value = "x" * 5609
        self.assertEqual(bounded_text(value, 5609), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5608)

    def test_boundary_05610(self):
        value = "x" * 5610
        self.assertEqual(bounded_text(value, 5610), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5609)

    def test_boundary_05611(self):
        value = "x" * 5611
        self.assertEqual(bounded_text(value, 5611), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5610)

    def test_boundary_05612(self):
        value = "x" * 5612
        self.assertEqual(bounded_text(value, 5612), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5611)

    def test_boundary_05613(self):
        value = "x" * 5613
        self.assertEqual(bounded_text(value, 5613), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5612)

    def test_boundary_05614(self):
        value = "x" * 5614
        self.assertEqual(bounded_text(value, 5614), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5613)

    def test_boundary_05615(self):
        value = "x" * 5615
        self.assertEqual(bounded_text(value, 5615), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5614)

    def test_boundary_05616(self):
        value = "x" * 5616
        self.assertEqual(bounded_text(value, 5616), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5615)

    def test_boundary_05617(self):
        value = "x" * 5617
        self.assertEqual(bounded_text(value, 5617), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5616)

    def test_boundary_05618(self):
        value = "x" * 5618
        self.assertEqual(bounded_text(value, 5618), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5617)

    def test_boundary_05619(self):
        value = "x" * 5619
        self.assertEqual(bounded_text(value, 5619), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5618)

    def test_boundary_05620(self):
        value = "x" * 5620
        self.assertEqual(bounded_text(value, 5620), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5619)

    def test_boundary_05621(self):
        value = "x" * 5621
        self.assertEqual(bounded_text(value, 5621), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5620)

    def test_boundary_05622(self):
        value = "x" * 5622
        self.assertEqual(bounded_text(value, 5622), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5621)

    def test_boundary_05623(self):
        value = "x" * 5623
        self.assertEqual(bounded_text(value, 5623), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5622)

    def test_boundary_05624(self):
        value = "x" * 5624
        self.assertEqual(bounded_text(value, 5624), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5623)

    def test_boundary_05625(self):
        value = "x" * 5625
        self.assertEqual(bounded_text(value, 5625), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5624)

    def test_boundary_05626(self):
        value = "x" * 5626
        self.assertEqual(bounded_text(value, 5626), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5625)

    def test_boundary_05627(self):
        value = "x" * 5627
        self.assertEqual(bounded_text(value, 5627), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5626)

    def test_boundary_05628(self):
        value = "x" * 5628
        self.assertEqual(bounded_text(value, 5628), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5627)

    def test_boundary_05629(self):
        value = "x" * 5629
        self.assertEqual(bounded_text(value, 5629), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5628)

    def test_boundary_05630(self):
        value = "x" * 5630
        self.assertEqual(bounded_text(value, 5630), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5629)

    def test_boundary_05631(self):
        value = "x" * 5631
        self.assertEqual(bounded_text(value, 5631), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5630)

    def test_boundary_05632(self):
        value = "x" * 5632
        self.assertEqual(bounded_text(value, 5632), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5631)

    def test_boundary_05633(self):
        value = "x" * 5633
        self.assertEqual(bounded_text(value, 5633), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5632)

    def test_boundary_05634(self):
        value = "x" * 5634
        self.assertEqual(bounded_text(value, 5634), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5633)

    def test_boundary_05635(self):
        value = "x" * 5635
        self.assertEqual(bounded_text(value, 5635), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5634)

    def test_boundary_05636(self):
        value = "x" * 5636
        self.assertEqual(bounded_text(value, 5636), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5635)

    def test_boundary_05637(self):
        value = "x" * 5637
        self.assertEqual(bounded_text(value, 5637), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5636)

    def test_boundary_05638(self):
        value = "x" * 5638
        self.assertEqual(bounded_text(value, 5638), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5637)

    def test_boundary_05639(self):
        value = "x" * 5639
        self.assertEqual(bounded_text(value, 5639), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5638)

    def test_boundary_05640(self):
        value = "x" * 5640
        self.assertEqual(bounded_text(value, 5640), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5639)

    def test_boundary_05641(self):
        value = "x" * 5641
        self.assertEqual(bounded_text(value, 5641), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5640)

    def test_boundary_05642(self):
        value = "x" * 5642
        self.assertEqual(bounded_text(value, 5642), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5641)

    def test_boundary_05643(self):
        value = "x" * 5643
        self.assertEqual(bounded_text(value, 5643), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5642)

    def test_boundary_05644(self):
        value = "x" * 5644
        self.assertEqual(bounded_text(value, 5644), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5643)

    def test_boundary_05645(self):
        value = "x" * 5645
        self.assertEqual(bounded_text(value, 5645), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5644)

    def test_boundary_05646(self):
        value = "x" * 5646
        self.assertEqual(bounded_text(value, 5646), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5645)

    def test_boundary_05647(self):
        value = "x" * 5647
        self.assertEqual(bounded_text(value, 5647), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5646)

    def test_boundary_05648(self):
        value = "x" * 5648
        self.assertEqual(bounded_text(value, 5648), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5647)

    def test_boundary_05649(self):
        value = "x" * 5649
        self.assertEqual(bounded_text(value, 5649), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5648)

    def test_boundary_05650(self):
        value = "x" * 5650
        self.assertEqual(bounded_text(value, 5650), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5649)

    def test_boundary_05651(self):
        value = "x" * 5651
        self.assertEqual(bounded_text(value, 5651), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5650)

    def test_boundary_05652(self):
        value = "x" * 5652
        self.assertEqual(bounded_text(value, 5652), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5651)

    def test_boundary_05653(self):
        value = "x" * 5653
        self.assertEqual(bounded_text(value, 5653), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5652)

    def test_boundary_05654(self):
        value = "x" * 5654
        self.assertEqual(bounded_text(value, 5654), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5653)

    def test_boundary_05655(self):
        value = "x" * 5655
        self.assertEqual(bounded_text(value, 5655), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5654)

    def test_boundary_05656(self):
        value = "x" * 5656
        self.assertEqual(bounded_text(value, 5656), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5655)

    def test_boundary_05657(self):
        value = "x" * 5657
        self.assertEqual(bounded_text(value, 5657), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5656)

    def test_boundary_05658(self):
        value = "x" * 5658
        self.assertEqual(bounded_text(value, 5658), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5657)

    def test_boundary_05659(self):
        value = "x" * 5659
        self.assertEqual(bounded_text(value, 5659), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5658)

    def test_boundary_05660(self):
        value = "x" * 5660
        self.assertEqual(bounded_text(value, 5660), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5659)

    def test_boundary_05661(self):
        value = "x" * 5661
        self.assertEqual(bounded_text(value, 5661), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5660)

    def test_boundary_05662(self):
        value = "x" * 5662
        self.assertEqual(bounded_text(value, 5662), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5661)

    def test_boundary_05663(self):
        value = "x" * 5663
        self.assertEqual(bounded_text(value, 5663), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5662)

    def test_boundary_05664(self):
        value = "x" * 5664
        self.assertEqual(bounded_text(value, 5664), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5663)

    def test_boundary_05665(self):
        value = "x" * 5665
        self.assertEqual(bounded_text(value, 5665), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5664)

    def test_boundary_05666(self):
        value = "x" * 5666
        self.assertEqual(bounded_text(value, 5666), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5665)

    def test_boundary_05667(self):
        value = "x" * 5667
        self.assertEqual(bounded_text(value, 5667), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5666)

    def test_boundary_05668(self):
        value = "x" * 5668
        self.assertEqual(bounded_text(value, 5668), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5667)

    def test_boundary_05669(self):
        value = "x" * 5669
        self.assertEqual(bounded_text(value, 5669), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5668)

    def test_boundary_05670(self):
        value = "x" * 5670
        self.assertEqual(bounded_text(value, 5670), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5669)

    def test_boundary_05671(self):
        value = "x" * 5671
        self.assertEqual(bounded_text(value, 5671), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5670)

    def test_boundary_05672(self):
        value = "x" * 5672
        self.assertEqual(bounded_text(value, 5672), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5671)

    def test_boundary_05673(self):
        value = "x" * 5673
        self.assertEqual(bounded_text(value, 5673), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5672)

    def test_boundary_05674(self):
        value = "x" * 5674
        self.assertEqual(bounded_text(value, 5674), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5673)

    def test_boundary_05675(self):
        value = "x" * 5675
        self.assertEqual(bounded_text(value, 5675), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5674)

    def test_boundary_05676(self):
        value = "x" * 5676
        self.assertEqual(bounded_text(value, 5676), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5675)

    def test_boundary_05677(self):
        value = "x" * 5677
        self.assertEqual(bounded_text(value, 5677), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5676)

    def test_boundary_05678(self):
        value = "x" * 5678
        self.assertEqual(bounded_text(value, 5678), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5677)

    def test_boundary_05679(self):
        value = "x" * 5679
        self.assertEqual(bounded_text(value, 5679), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5678)

    def test_boundary_05680(self):
        value = "x" * 5680
        self.assertEqual(bounded_text(value, 5680), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5679)

    def test_boundary_05681(self):
        value = "x" * 5681
        self.assertEqual(bounded_text(value, 5681), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5680)

    def test_boundary_05682(self):
        value = "x" * 5682
        self.assertEqual(bounded_text(value, 5682), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5681)

    def test_boundary_05683(self):
        value = "x" * 5683
        self.assertEqual(bounded_text(value, 5683), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5682)

    def test_boundary_05684(self):
        value = "x" * 5684
        self.assertEqual(bounded_text(value, 5684), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5683)

    def test_boundary_05685(self):
        value = "x" * 5685
        self.assertEqual(bounded_text(value, 5685), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5684)

    def test_boundary_05686(self):
        value = "x" * 5686
        self.assertEqual(bounded_text(value, 5686), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5685)

    def test_boundary_05687(self):
        value = "x" * 5687
        self.assertEqual(bounded_text(value, 5687), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5686)

    def test_boundary_05688(self):
        value = "x" * 5688
        self.assertEqual(bounded_text(value, 5688), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5687)

    def test_boundary_05689(self):
        value = "x" * 5689
        self.assertEqual(bounded_text(value, 5689), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5688)

    def test_boundary_05690(self):
        value = "x" * 5690
        self.assertEqual(bounded_text(value, 5690), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5689)

    def test_boundary_05691(self):
        value = "x" * 5691
        self.assertEqual(bounded_text(value, 5691), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5690)

    def test_boundary_05692(self):
        value = "x" * 5692
        self.assertEqual(bounded_text(value, 5692), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5691)

    def test_boundary_05693(self):
        value = "x" * 5693
        self.assertEqual(bounded_text(value, 5693), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5692)

    def test_boundary_05694(self):
        value = "x" * 5694
        self.assertEqual(bounded_text(value, 5694), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5693)

    def test_boundary_05695(self):
        value = "x" * 5695
        self.assertEqual(bounded_text(value, 5695), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5694)

    def test_boundary_05696(self):
        value = "x" * 5696
        self.assertEqual(bounded_text(value, 5696), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5695)

    def test_boundary_05697(self):
        value = "x" * 5697
        self.assertEqual(bounded_text(value, 5697), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5696)

    def test_boundary_05698(self):
        value = "x" * 5698
        self.assertEqual(bounded_text(value, 5698), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5697)

    def test_boundary_05699(self):
        value = "x" * 5699
        self.assertEqual(bounded_text(value, 5699), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5698)

    def test_boundary_05700(self):
        value = "x" * 5700
        self.assertEqual(bounded_text(value, 5700), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5699)

    def test_boundary_05701(self):
        value = "x" * 5701
        self.assertEqual(bounded_text(value, 5701), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5700)

    def test_boundary_05702(self):
        value = "x" * 5702
        self.assertEqual(bounded_text(value, 5702), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5701)

    def test_boundary_05703(self):
        value = "x" * 5703
        self.assertEqual(bounded_text(value, 5703), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5702)

    def test_boundary_05704(self):
        value = "x" * 5704
        self.assertEqual(bounded_text(value, 5704), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5703)

    def test_boundary_05705(self):
        value = "x" * 5705
        self.assertEqual(bounded_text(value, 5705), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5704)

    def test_boundary_05706(self):
        value = "x" * 5706
        self.assertEqual(bounded_text(value, 5706), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5705)

    def test_boundary_05707(self):
        value = "x" * 5707
        self.assertEqual(bounded_text(value, 5707), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5706)

    def test_boundary_05708(self):
        value = "x" * 5708
        self.assertEqual(bounded_text(value, 5708), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5707)

    def test_boundary_05709(self):
        value = "x" * 5709
        self.assertEqual(bounded_text(value, 5709), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5708)

    def test_boundary_05710(self):
        value = "x" * 5710
        self.assertEqual(bounded_text(value, 5710), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5709)

    def test_boundary_05711(self):
        value = "x" * 5711
        self.assertEqual(bounded_text(value, 5711), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5710)

    def test_boundary_05712(self):
        value = "x" * 5712
        self.assertEqual(bounded_text(value, 5712), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5711)

    def test_boundary_05713(self):
        value = "x" * 5713
        self.assertEqual(bounded_text(value, 5713), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5712)

    def test_boundary_05714(self):
        value = "x" * 5714
        self.assertEqual(bounded_text(value, 5714), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5713)

    def test_boundary_05715(self):
        value = "x" * 5715
        self.assertEqual(bounded_text(value, 5715), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5714)

    def test_boundary_05716(self):
        value = "x" * 5716
        self.assertEqual(bounded_text(value, 5716), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5715)

    def test_boundary_05717(self):
        value = "x" * 5717
        self.assertEqual(bounded_text(value, 5717), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5716)

    def test_boundary_05718(self):
        value = "x" * 5718
        self.assertEqual(bounded_text(value, 5718), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5717)

    def test_boundary_05719(self):
        value = "x" * 5719
        self.assertEqual(bounded_text(value, 5719), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5718)

    def test_boundary_05720(self):
        value = "x" * 5720
        self.assertEqual(bounded_text(value, 5720), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5719)

    def test_boundary_05721(self):
        value = "x" * 5721
        self.assertEqual(bounded_text(value, 5721), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5720)

    def test_boundary_05722(self):
        value = "x" * 5722
        self.assertEqual(bounded_text(value, 5722), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5721)

    def test_boundary_05723(self):
        value = "x" * 5723
        self.assertEqual(bounded_text(value, 5723), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5722)

    def test_boundary_05724(self):
        value = "x" * 5724
        self.assertEqual(bounded_text(value, 5724), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5723)

    def test_boundary_05725(self):
        value = "x" * 5725
        self.assertEqual(bounded_text(value, 5725), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5724)

    def test_boundary_05726(self):
        value = "x" * 5726
        self.assertEqual(bounded_text(value, 5726), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5725)

    def test_boundary_05727(self):
        value = "x" * 5727
        self.assertEqual(bounded_text(value, 5727), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5726)

    def test_boundary_05728(self):
        value = "x" * 5728
        self.assertEqual(bounded_text(value, 5728), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5727)

    def test_boundary_05729(self):
        value = "x" * 5729
        self.assertEqual(bounded_text(value, 5729), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5728)

    def test_boundary_05730(self):
        value = "x" * 5730
        self.assertEqual(bounded_text(value, 5730), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5729)

    def test_boundary_05731(self):
        value = "x" * 5731
        self.assertEqual(bounded_text(value, 5731), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5730)

    def test_boundary_05732(self):
        value = "x" * 5732
        self.assertEqual(bounded_text(value, 5732), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5731)

    def test_boundary_05733(self):
        value = "x" * 5733
        self.assertEqual(bounded_text(value, 5733), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5732)

    def test_boundary_05734(self):
        value = "x" * 5734
        self.assertEqual(bounded_text(value, 5734), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5733)

    def test_boundary_05735(self):
        value = "x" * 5735
        self.assertEqual(bounded_text(value, 5735), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5734)

    def test_boundary_05736(self):
        value = "x" * 5736
        self.assertEqual(bounded_text(value, 5736), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5735)

    def test_boundary_05737(self):
        value = "x" * 5737
        self.assertEqual(bounded_text(value, 5737), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5736)

    def test_boundary_05738(self):
        value = "x" * 5738
        self.assertEqual(bounded_text(value, 5738), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5737)

    def test_boundary_05739(self):
        value = "x" * 5739
        self.assertEqual(bounded_text(value, 5739), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5738)

    def test_boundary_05740(self):
        value = "x" * 5740
        self.assertEqual(bounded_text(value, 5740), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5739)

    def test_boundary_05741(self):
        value = "x" * 5741
        self.assertEqual(bounded_text(value, 5741), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5740)

    def test_boundary_05742(self):
        value = "x" * 5742
        self.assertEqual(bounded_text(value, 5742), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5741)

    def test_boundary_05743(self):
        value = "x" * 5743
        self.assertEqual(bounded_text(value, 5743), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5742)

    def test_boundary_05744(self):
        value = "x" * 5744
        self.assertEqual(bounded_text(value, 5744), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5743)

    def test_boundary_05745(self):
        value = "x" * 5745
        self.assertEqual(bounded_text(value, 5745), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5744)

    def test_boundary_05746(self):
        value = "x" * 5746
        self.assertEqual(bounded_text(value, 5746), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5745)

    def test_boundary_05747(self):
        value = "x" * 5747
        self.assertEqual(bounded_text(value, 5747), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5746)

    def test_boundary_05748(self):
        value = "x" * 5748
        self.assertEqual(bounded_text(value, 5748), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5747)

    def test_boundary_05749(self):
        value = "x" * 5749
        self.assertEqual(bounded_text(value, 5749), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5748)

    def test_boundary_05750(self):
        value = "x" * 5750
        self.assertEqual(bounded_text(value, 5750), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5749)

    def test_boundary_05751(self):
        value = "x" * 5751
        self.assertEqual(bounded_text(value, 5751), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5750)

    def test_boundary_05752(self):
        value = "x" * 5752
        self.assertEqual(bounded_text(value, 5752), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5751)

    def test_boundary_05753(self):
        value = "x" * 5753
        self.assertEqual(bounded_text(value, 5753), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5752)

    def test_boundary_05754(self):
        value = "x" * 5754
        self.assertEqual(bounded_text(value, 5754), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5753)

    def test_boundary_05755(self):
        value = "x" * 5755
        self.assertEqual(bounded_text(value, 5755), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5754)

    def test_boundary_05756(self):
        value = "x" * 5756
        self.assertEqual(bounded_text(value, 5756), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5755)

    def test_boundary_05757(self):
        value = "x" * 5757
        self.assertEqual(bounded_text(value, 5757), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5756)

    def test_boundary_05758(self):
        value = "x" * 5758
        self.assertEqual(bounded_text(value, 5758), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5757)

    def test_boundary_05759(self):
        value = "x" * 5759
        self.assertEqual(bounded_text(value, 5759), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5758)

    def test_boundary_05760(self):
        value = "x" * 5760
        self.assertEqual(bounded_text(value, 5760), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5759)

    def test_boundary_05761(self):
        value = "x" * 5761
        self.assertEqual(bounded_text(value, 5761), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5760)

    def test_boundary_05762(self):
        value = "x" * 5762
        self.assertEqual(bounded_text(value, 5762), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5761)

    def test_boundary_05763(self):
        value = "x" * 5763
        self.assertEqual(bounded_text(value, 5763), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5762)

    def test_boundary_05764(self):
        value = "x" * 5764
        self.assertEqual(bounded_text(value, 5764), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5763)

    def test_boundary_05765(self):
        value = "x" * 5765
        self.assertEqual(bounded_text(value, 5765), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5764)

    def test_boundary_05766(self):
        value = "x" * 5766
        self.assertEqual(bounded_text(value, 5766), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5765)

    def test_boundary_05767(self):
        value = "x" * 5767
        self.assertEqual(bounded_text(value, 5767), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5766)

    def test_boundary_05768(self):
        value = "x" * 5768
        self.assertEqual(bounded_text(value, 5768), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5767)

    def test_boundary_05769(self):
        value = "x" * 5769
        self.assertEqual(bounded_text(value, 5769), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5768)

    def test_boundary_05770(self):
        value = "x" * 5770
        self.assertEqual(bounded_text(value, 5770), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5769)

    def test_boundary_05771(self):
        value = "x" * 5771
        self.assertEqual(bounded_text(value, 5771), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5770)

    def test_boundary_05772(self):
        value = "x" * 5772
        self.assertEqual(bounded_text(value, 5772), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5771)

    def test_boundary_05773(self):
        value = "x" * 5773
        self.assertEqual(bounded_text(value, 5773), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5772)

    def test_boundary_05774(self):
        value = "x" * 5774
        self.assertEqual(bounded_text(value, 5774), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5773)

    def test_boundary_05775(self):
        value = "x" * 5775
        self.assertEqual(bounded_text(value, 5775), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5774)

    def test_boundary_05776(self):
        value = "x" * 5776
        self.assertEqual(bounded_text(value, 5776), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5775)

    def test_boundary_05777(self):
        value = "x" * 5777
        self.assertEqual(bounded_text(value, 5777), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5776)

    def test_boundary_05778(self):
        value = "x" * 5778
        self.assertEqual(bounded_text(value, 5778), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5777)

    def test_boundary_05779(self):
        value = "x" * 5779
        self.assertEqual(bounded_text(value, 5779), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5778)

    def test_boundary_05780(self):
        value = "x" * 5780
        self.assertEqual(bounded_text(value, 5780), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5779)

    def test_boundary_05781(self):
        value = "x" * 5781
        self.assertEqual(bounded_text(value, 5781), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5780)

    def test_boundary_05782(self):
        value = "x" * 5782
        self.assertEqual(bounded_text(value, 5782), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5781)

    def test_boundary_05783(self):
        value = "x" * 5783
        self.assertEqual(bounded_text(value, 5783), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5782)

    def test_boundary_05784(self):
        value = "x" * 5784
        self.assertEqual(bounded_text(value, 5784), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5783)

    def test_boundary_05785(self):
        value = "x" * 5785
        self.assertEqual(bounded_text(value, 5785), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5784)

    def test_boundary_05786(self):
        value = "x" * 5786
        self.assertEqual(bounded_text(value, 5786), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5785)

    def test_boundary_05787(self):
        value = "x" * 5787
        self.assertEqual(bounded_text(value, 5787), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5786)

    def test_boundary_05788(self):
        value = "x" * 5788
        self.assertEqual(bounded_text(value, 5788), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5787)

    def test_boundary_05789(self):
        value = "x" * 5789
        self.assertEqual(bounded_text(value, 5789), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5788)

    def test_boundary_05790(self):
        value = "x" * 5790
        self.assertEqual(bounded_text(value, 5790), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5789)

    def test_boundary_05791(self):
        value = "x" * 5791
        self.assertEqual(bounded_text(value, 5791), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5790)

    def test_boundary_05792(self):
        value = "x" * 5792
        self.assertEqual(bounded_text(value, 5792), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5791)

    def test_boundary_05793(self):
        value = "x" * 5793
        self.assertEqual(bounded_text(value, 5793), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5792)

    def test_boundary_05794(self):
        value = "x" * 5794
        self.assertEqual(bounded_text(value, 5794), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5793)

    def test_boundary_05795(self):
        value = "x" * 5795
        self.assertEqual(bounded_text(value, 5795), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5794)

    def test_boundary_05796(self):
        value = "x" * 5796
        self.assertEqual(bounded_text(value, 5796), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5795)

    def test_boundary_05797(self):
        value = "x" * 5797
        self.assertEqual(bounded_text(value, 5797), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5796)

    def test_boundary_05798(self):
        value = "x" * 5798
        self.assertEqual(bounded_text(value, 5798), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5797)

    def test_boundary_05799(self):
        value = "x" * 5799
        self.assertEqual(bounded_text(value, 5799), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5798)

    def test_boundary_05800(self):
        value = "x" * 5800
        self.assertEqual(bounded_text(value, 5800), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5799)

    def test_boundary_05801(self):
        value = "x" * 5801
        self.assertEqual(bounded_text(value, 5801), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5800)

    def test_boundary_05802(self):
        value = "x" * 5802
        self.assertEqual(bounded_text(value, 5802), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5801)

    def test_boundary_05803(self):
        value = "x" * 5803
        self.assertEqual(bounded_text(value, 5803), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5802)

    def test_boundary_05804(self):
        value = "x" * 5804
        self.assertEqual(bounded_text(value, 5804), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5803)

    def test_boundary_05805(self):
        value = "x" * 5805
        self.assertEqual(bounded_text(value, 5805), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5804)

    def test_boundary_05806(self):
        value = "x" * 5806
        self.assertEqual(bounded_text(value, 5806), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5805)

    def test_boundary_05807(self):
        value = "x" * 5807
        self.assertEqual(bounded_text(value, 5807), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5806)

    def test_boundary_05808(self):
        value = "x" * 5808
        self.assertEqual(bounded_text(value, 5808), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5807)

    def test_boundary_05809(self):
        value = "x" * 5809
        self.assertEqual(bounded_text(value, 5809), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5808)

    def test_boundary_05810(self):
        value = "x" * 5810
        self.assertEqual(bounded_text(value, 5810), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5809)

    def test_boundary_05811(self):
        value = "x" * 5811
        self.assertEqual(bounded_text(value, 5811), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5810)

    def test_boundary_05812(self):
        value = "x" * 5812
        self.assertEqual(bounded_text(value, 5812), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5811)

    def test_boundary_05813(self):
        value = "x" * 5813
        self.assertEqual(bounded_text(value, 5813), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5812)

    def test_boundary_05814(self):
        value = "x" * 5814
        self.assertEqual(bounded_text(value, 5814), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5813)

    def test_boundary_05815(self):
        value = "x" * 5815
        self.assertEqual(bounded_text(value, 5815), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5814)

    def test_boundary_05816(self):
        value = "x" * 5816
        self.assertEqual(bounded_text(value, 5816), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5815)

    def test_boundary_05817(self):
        value = "x" * 5817
        self.assertEqual(bounded_text(value, 5817), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5816)

    def test_boundary_05818(self):
        value = "x" * 5818
        self.assertEqual(bounded_text(value, 5818), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5817)

    def test_boundary_05819(self):
        value = "x" * 5819
        self.assertEqual(bounded_text(value, 5819), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5818)

    def test_boundary_05820(self):
        value = "x" * 5820
        self.assertEqual(bounded_text(value, 5820), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5819)

    def test_boundary_05821(self):
        value = "x" * 5821
        self.assertEqual(bounded_text(value, 5821), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5820)

    def test_boundary_05822(self):
        value = "x" * 5822
        self.assertEqual(bounded_text(value, 5822), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5821)

    def test_boundary_05823(self):
        value = "x" * 5823
        self.assertEqual(bounded_text(value, 5823), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5822)

    def test_boundary_05824(self):
        value = "x" * 5824
        self.assertEqual(bounded_text(value, 5824), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5823)

    def test_boundary_05825(self):
        value = "x" * 5825
        self.assertEqual(bounded_text(value, 5825), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5824)

    def test_boundary_05826(self):
        value = "x" * 5826
        self.assertEqual(bounded_text(value, 5826), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5825)

    def test_boundary_05827(self):
        value = "x" * 5827
        self.assertEqual(bounded_text(value, 5827), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5826)

    def test_boundary_05828(self):
        value = "x" * 5828
        self.assertEqual(bounded_text(value, 5828), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5827)

    def test_boundary_05829(self):
        value = "x" * 5829
        self.assertEqual(bounded_text(value, 5829), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5828)

    def test_boundary_05830(self):
        value = "x" * 5830
        self.assertEqual(bounded_text(value, 5830), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5829)

    def test_boundary_05831(self):
        value = "x" * 5831
        self.assertEqual(bounded_text(value, 5831), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5830)

    def test_boundary_05832(self):
        value = "x" * 5832
        self.assertEqual(bounded_text(value, 5832), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5831)

    def test_boundary_05833(self):
        value = "x" * 5833
        self.assertEqual(bounded_text(value, 5833), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5832)

    def test_boundary_05834(self):
        value = "x" * 5834
        self.assertEqual(bounded_text(value, 5834), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5833)

    def test_boundary_05835(self):
        value = "x" * 5835
        self.assertEqual(bounded_text(value, 5835), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5834)

    def test_boundary_05836(self):
        value = "x" * 5836
        self.assertEqual(bounded_text(value, 5836), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5835)

    def test_boundary_05837(self):
        value = "x" * 5837
        self.assertEqual(bounded_text(value, 5837), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5836)

    def test_boundary_05838(self):
        value = "x" * 5838
        self.assertEqual(bounded_text(value, 5838), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5837)

    def test_boundary_05839(self):
        value = "x" * 5839
        self.assertEqual(bounded_text(value, 5839), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5838)

    def test_boundary_05840(self):
        value = "x" * 5840
        self.assertEqual(bounded_text(value, 5840), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5839)

    def test_boundary_05841(self):
        value = "x" * 5841
        self.assertEqual(bounded_text(value, 5841), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5840)

    def test_boundary_05842(self):
        value = "x" * 5842
        self.assertEqual(bounded_text(value, 5842), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5841)

    def test_boundary_05843(self):
        value = "x" * 5843
        self.assertEqual(bounded_text(value, 5843), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5842)

    def test_boundary_05844(self):
        value = "x" * 5844
        self.assertEqual(bounded_text(value, 5844), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5843)

    def test_boundary_05845(self):
        value = "x" * 5845
        self.assertEqual(bounded_text(value, 5845), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5844)

    def test_boundary_05846(self):
        value = "x" * 5846
        self.assertEqual(bounded_text(value, 5846), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5845)

    def test_boundary_05847(self):
        value = "x" * 5847
        self.assertEqual(bounded_text(value, 5847), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5846)

    def test_boundary_05848(self):
        value = "x" * 5848
        self.assertEqual(bounded_text(value, 5848), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5847)

    def test_boundary_05849(self):
        value = "x" * 5849
        self.assertEqual(bounded_text(value, 5849), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5848)

    def test_boundary_05850(self):
        value = "x" * 5850
        self.assertEqual(bounded_text(value, 5850), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5849)

    def test_boundary_05851(self):
        value = "x" * 5851
        self.assertEqual(bounded_text(value, 5851), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5850)

    def test_boundary_05852(self):
        value = "x" * 5852
        self.assertEqual(bounded_text(value, 5852), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5851)

    def test_boundary_05853(self):
        value = "x" * 5853
        self.assertEqual(bounded_text(value, 5853), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5852)

    def test_boundary_05854(self):
        value = "x" * 5854
        self.assertEqual(bounded_text(value, 5854), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5853)

    def test_boundary_05855(self):
        value = "x" * 5855
        self.assertEqual(bounded_text(value, 5855), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5854)

    def test_boundary_05856(self):
        value = "x" * 5856
        self.assertEqual(bounded_text(value, 5856), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5855)

    def test_boundary_05857(self):
        value = "x" * 5857
        self.assertEqual(bounded_text(value, 5857), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5856)

    def test_boundary_05858(self):
        value = "x" * 5858
        self.assertEqual(bounded_text(value, 5858), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5857)

    def test_boundary_05859(self):
        value = "x" * 5859
        self.assertEqual(bounded_text(value, 5859), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5858)

    def test_boundary_05860(self):
        value = "x" * 5860
        self.assertEqual(bounded_text(value, 5860), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5859)

    def test_boundary_05861(self):
        value = "x" * 5861
        self.assertEqual(bounded_text(value, 5861), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5860)

    def test_boundary_05862(self):
        value = "x" * 5862
        self.assertEqual(bounded_text(value, 5862), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5861)

    def test_boundary_05863(self):
        value = "x" * 5863
        self.assertEqual(bounded_text(value, 5863), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5862)

    def test_boundary_05864(self):
        value = "x" * 5864
        self.assertEqual(bounded_text(value, 5864), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5863)

    def test_boundary_05865(self):
        value = "x" * 5865
        self.assertEqual(bounded_text(value, 5865), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5864)

    def test_boundary_05866(self):
        value = "x" * 5866
        self.assertEqual(bounded_text(value, 5866), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5865)

    def test_boundary_05867(self):
        value = "x" * 5867
        self.assertEqual(bounded_text(value, 5867), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5866)

    def test_boundary_05868(self):
        value = "x" * 5868
        self.assertEqual(bounded_text(value, 5868), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5867)

    def test_boundary_05869(self):
        value = "x" * 5869
        self.assertEqual(bounded_text(value, 5869), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5868)

    def test_boundary_05870(self):
        value = "x" * 5870
        self.assertEqual(bounded_text(value, 5870), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5869)

    def test_boundary_05871(self):
        value = "x" * 5871
        self.assertEqual(bounded_text(value, 5871), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5870)

    def test_boundary_05872(self):
        value = "x" * 5872
        self.assertEqual(bounded_text(value, 5872), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5871)

    def test_boundary_05873(self):
        value = "x" * 5873
        self.assertEqual(bounded_text(value, 5873), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5872)

    def test_boundary_05874(self):
        value = "x" * 5874
        self.assertEqual(bounded_text(value, 5874), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5873)

    def test_boundary_05875(self):
        value = "x" * 5875
        self.assertEqual(bounded_text(value, 5875), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5874)

    def test_boundary_05876(self):
        value = "x" * 5876
        self.assertEqual(bounded_text(value, 5876), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5875)

    def test_boundary_05877(self):
        value = "x" * 5877
        self.assertEqual(bounded_text(value, 5877), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5876)

    def test_boundary_05878(self):
        value = "x" * 5878
        self.assertEqual(bounded_text(value, 5878), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5877)

    def test_boundary_05879(self):
        value = "x" * 5879
        self.assertEqual(bounded_text(value, 5879), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5878)

    def test_boundary_05880(self):
        value = "x" * 5880
        self.assertEqual(bounded_text(value, 5880), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5879)

    def test_boundary_05881(self):
        value = "x" * 5881
        self.assertEqual(bounded_text(value, 5881), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5880)

    def test_boundary_05882(self):
        value = "x" * 5882
        self.assertEqual(bounded_text(value, 5882), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5881)

    def test_boundary_05883(self):
        value = "x" * 5883
        self.assertEqual(bounded_text(value, 5883), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5882)

    def test_boundary_05884(self):
        value = "x" * 5884
        self.assertEqual(bounded_text(value, 5884), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5883)

    def test_boundary_05885(self):
        value = "x" * 5885
        self.assertEqual(bounded_text(value, 5885), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5884)

    def test_boundary_05886(self):
        value = "x" * 5886
        self.assertEqual(bounded_text(value, 5886), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5885)

    def test_boundary_05887(self):
        value = "x" * 5887
        self.assertEqual(bounded_text(value, 5887), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5886)

    def test_boundary_05888(self):
        value = "x" * 5888
        self.assertEqual(bounded_text(value, 5888), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5887)

    def test_boundary_05889(self):
        value = "x" * 5889
        self.assertEqual(bounded_text(value, 5889), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5888)

    def test_boundary_05890(self):
        value = "x" * 5890
        self.assertEqual(bounded_text(value, 5890), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5889)

    def test_boundary_05891(self):
        value = "x" * 5891
        self.assertEqual(bounded_text(value, 5891), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5890)

    def test_boundary_05892(self):
        value = "x" * 5892
        self.assertEqual(bounded_text(value, 5892), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5891)

    def test_boundary_05893(self):
        value = "x" * 5893
        self.assertEqual(bounded_text(value, 5893), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5892)

    def test_boundary_05894(self):
        value = "x" * 5894
        self.assertEqual(bounded_text(value, 5894), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5893)

    def test_boundary_05895(self):
        value = "x" * 5895
        self.assertEqual(bounded_text(value, 5895), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5894)

    def test_boundary_05896(self):
        value = "x" * 5896
        self.assertEqual(bounded_text(value, 5896), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5895)

    def test_boundary_05897(self):
        value = "x" * 5897
        self.assertEqual(bounded_text(value, 5897), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5896)

    def test_boundary_05898(self):
        value = "x" * 5898
        self.assertEqual(bounded_text(value, 5898), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5897)

    def test_boundary_05899(self):
        value = "x" * 5899
        self.assertEqual(bounded_text(value, 5899), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5898)

    def test_boundary_05900(self):
        value = "x" * 5900
        self.assertEqual(bounded_text(value, 5900), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5899)

    def test_boundary_05901(self):
        value = "x" * 5901
        self.assertEqual(bounded_text(value, 5901), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5900)

    def test_boundary_05902(self):
        value = "x" * 5902
        self.assertEqual(bounded_text(value, 5902), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5901)

    def test_boundary_05903(self):
        value = "x" * 5903
        self.assertEqual(bounded_text(value, 5903), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5902)

    def test_boundary_05904(self):
        value = "x" * 5904
        self.assertEqual(bounded_text(value, 5904), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5903)

    def test_boundary_05905(self):
        value = "x" * 5905
        self.assertEqual(bounded_text(value, 5905), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5904)

    def test_boundary_05906(self):
        value = "x" * 5906
        self.assertEqual(bounded_text(value, 5906), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5905)

    def test_boundary_05907(self):
        value = "x" * 5907
        self.assertEqual(bounded_text(value, 5907), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5906)

    def test_boundary_05908(self):
        value = "x" * 5908
        self.assertEqual(bounded_text(value, 5908), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5907)

    def test_boundary_05909(self):
        value = "x" * 5909
        self.assertEqual(bounded_text(value, 5909), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5908)

    def test_boundary_05910(self):
        value = "x" * 5910
        self.assertEqual(bounded_text(value, 5910), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5909)

    def test_boundary_05911(self):
        value = "x" * 5911
        self.assertEqual(bounded_text(value, 5911), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5910)

    def test_boundary_05912(self):
        value = "x" * 5912
        self.assertEqual(bounded_text(value, 5912), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5911)

    def test_boundary_05913(self):
        value = "x" * 5913
        self.assertEqual(bounded_text(value, 5913), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5912)

    def test_boundary_05914(self):
        value = "x" * 5914
        self.assertEqual(bounded_text(value, 5914), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5913)

    def test_boundary_05915(self):
        value = "x" * 5915
        self.assertEqual(bounded_text(value, 5915), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5914)

    def test_boundary_05916(self):
        value = "x" * 5916
        self.assertEqual(bounded_text(value, 5916), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5915)

    def test_boundary_05917(self):
        value = "x" * 5917
        self.assertEqual(bounded_text(value, 5917), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5916)

    def test_boundary_05918(self):
        value = "x" * 5918
        self.assertEqual(bounded_text(value, 5918), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5917)

    def test_boundary_05919(self):
        value = "x" * 5919
        self.assertEqual(bounded_text(value, 5919), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5918)

    def test_boundary_05920(self):
        value = "x" * 5920
        self.assertEqual(bounded_text(value, 5920), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5919)

    def test_boundary_05921(self):
        value = "x" * 5921
        self.assertEqual(bounded_text(value, 5921), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5920)

    def test_boundary_05922(self):
        value = "x" * 5922
        self.assertEqual(bounded_text(value, 5922), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5921)

    def test_boundary_05923(self):
        value = "x" * 5923
        self.assertEqual(bounded_text(value, 5923), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5922)

    def test_boundary_05924(self):
        value = "x" * 5924
        self.assertEqual(bounded_text(value, 5924), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5923)

    def test_boundary_05925(self):
        value = "x" * 5925
        self.assertEqual(bounded_text(value, 5925), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5924)

    def test_boundary_05926(self):
        value = "x" * 5926
        self.assertEqual(bounded_text(value, 5926), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5925)

    def test_boundary_05927(self):
        value = "x" * 5927
        self.assertEqual(bounded_text(value, 5927), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5926)

    def test_boundary_05928(self):
        value = "x" * 5928
        self.assertEqual(bounded_text(value, 5928), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5927)

    def test_boundary_05929(self):
        value = "x" * 5929
        self.assertEqual(bounded_text(value, 5929), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5928)

    def test_boundary_05930(self):
        value = "x" * 5930
        self.assertEqual(bounded_text(value, 5930), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5929)

    def test_boundary_05931(self):
        value = "x" * 5931
        self.assertEqual(bounded_text(value, 5931), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5930)

    def test_boundary_05932(self):
        value = "x" * 5932
        self.assertEqual(bounded_text(value, 5932), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5931)

    def test_boundary_05933(self):
        value = "x" * 5933
        self.assertEqual(bounded_text(value, 5933), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5932)

    def test_boundary_05934(self):
        value = "x" * 5934
        self.assertEqual(bounded_text(value, 5934), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5933)

    def test_boundary_05935(self):
        value = "x" * 5935
        self.assertEqual(bounded_text(value, 5935), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5934)

    def test_boundary_05936(self):
        value = "x" * 5936
        self.assertEqual(bounded_text(value, 5936), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5935)

    def test_boundary_05937(self):
        value = "x" * 5937
        self.assertEqual(bounded_text(value, 5937), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5936)

    def test_boundary_05938(self):
        value = "x" * 5938
        self.assertEqual(bounded_text(value, 5938), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5937)

    def test_boundary_05939(self):
        value = "x" * 5939
        self.assertEqual(bounded_text(value, 5939), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5938)

    def test_boundary_05940(self):
        value = "x" * 5940
        self.assertEqual(bounded_text(value, 5940), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5939)

    def test_boundary_05941(self):
        value = "x" * 5941
        self.assertEqual(bounded_text(value, 5941), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5940)

    def test_boundary_05942(self):
        value = "x" * 5942
        self.assertEqual(bounded_text(value, 5942), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5941)

    def test_boundary_05943(self):
        value = "x" * 5943
        self.assertEqual(bounded_text(value, 5943), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5942)

    def test_boundary_05944(self):
        value = "x" * 5944
        self.assertEqual(bounded_text(value, 5944), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5943)

    def test_boundary_05945(self):
        value = "x" * 5945
        self.assertEqual(bounded_text(value, 5945), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5944)

    def test_boundary_05946(self):
        value = "x" * 5946
        self.assertEqual(bounded_text(value, 5946), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5945)

    def test_boundary_05947(self):
        value = "x" * 5947
        self.assertEqual(bounded_text(value, 5947), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5946)

    def test_boundary_05948(self):
        value = "x" * 5948
        self.assertEqual(bounded_text(value, 5948), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5947)

    def test_boundary_05949(self):
        value = "x" * 5949
        self.assertEqual(bounded_text(value, 5949), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5948)

    def test_boundary_05950(self):
        value = "x" * 5950
        self.assertEqual(bounded_text(value, 5950), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5949)

    def test_boundary_05951(self):
        value = "x" * 5951
        self.assertEqual(bounded_text(value, 5951), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5950)

    def test_boundary_05952(self):
        value = "x" * 5952
        self.assertEqual(bounded_text(value, 5952), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5951)

    def test_boundary_05953(self):
        value = "x" * 5953
        self.assertEqual(bounded_text(value, 5953), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5952)

    def test_boundary_05954(self):
        value = "x" * 5954
        self.assertEqual(bounded_text(value, 5954), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5953)

    def test_boundary_05955(self):
        value = "x" * 5955
        self.assertEqual(bounded_text(value, 5955), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5954)

    def test_boundary_05956(self):
        value = "x" * 5956
        self.assertEqual(bounded_text(value, 5956), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5955)

    def test_boundary_05957(self):
        value = "x" * 5957
        self.assertEqual(bounded_text(value, 5957), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5956)

    def test_boundary_05958(self):
        value = "x" * 5958
        self.assertEqual(bounded_text(value, 5958), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5957)

    def test_boundary_05959(self):
        value = "x" * 5959
        self.assertEqual(bounded_text(value, 5959), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5958)

    def test_boundary_05960(self):
        value = "x" * 5960
        self.assertEqual(bounded_text(value, 5960), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5959)

    def test_boundary_05961(self):
        value = "x" * 5961
        self.assertEqual(bounded_text(value, 5961), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5960)

    def test_boundary_05962(self):
        value = "x" * 5962
        self.assertEqual(bounded_text(value, 5962), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5961)

    def test_boundary_05963(self):
        value = "x" * 5963
        self.assertEqual(bounded_text(value, 5963), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5962)

    def test_boundary_05964(self):
        value = "x" * 5964
        self.assertEqual(bounded_text(value, 5964), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5963)

    def test_boundary_05965(self):
        value = "x" * 5965
        self.assertEqual(bounded_text(value, 5965), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5964)

    def test_boundary_05966(self):
        value = "x" * 5966
        self.assertEqual(bounded_text(value, 5966), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5965)

    def test_boundary_05967(self):
        value = "x" * 5967
        self.assertEqual(bounded_text(value, 5967), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5966)

    def test_boundary_05968(self):
        value = "x" * 5968
        self.assertEqual(bounded_text(value, 5968), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5967)

    def test_boundary_05969(self):
        value = "x" * 5969
        self.assertEqual(bounded_text(value, 5969), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5968)

    def test_boundary_05970(self):
        value = "x" * 5970
        self.assertEqual(bounded_text(value, 5970), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5969)

    def test_boundary_05971(self):
        value = "x" * 5971
        self.assertEqual(bounded_text(value, 5971), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5970)

    def test_boundary_05972(self):
        value = "x" * 5972
        self.assertEqual(bounded_text(value, 5972), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5971)

    def test_boundary_05973(self):
        value = "x" * 5973
        self.assertEqual(bounded_text(value, 5973), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5972)

    def test_boundary_05974(self):
        value = "x" * 5974
        self.assertEqual(bounded_text(value, 5974), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5973)

    def test_boundary_05975(self):
        value = "x" * 5975
        self.assertEqual(bounded_text(value, 5975), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5974)

    def test_boundary_05976(self):
        value = "x" * 5976
        self.assertEqual(bounded_text(value, 5976), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5975)

    def test_boundary_05977(self):
        value = "x" * 5977
        self.assertEqual(bounded_text(value, 5977), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5976)

    def test_boundary_05978(self):
        value = "x" * 5978
        self.assertEqual(bounded_text(value, 5978), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5977)

    def test_boundary_05979(self):
        value = "x" * 5979
        self.assertEqual(bounded_text(value, 5979), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5978)

    def test_boundary_05980(self):
        value = "x" * 5980
        self.assertEqual(bounded_text(value, 5980), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5979)

    def test_boundary_05981(self):
        value = "x" * 5981
        self.assertEqual(bounded_text(value, 5981), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5980)

    def test_boundary_05982(self):
        value = "x" * 5982
        self.assertEqual(bounded_text(value, 5982), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5981)

    def test_boundary_05983(self):
        value = "x" * 5983
        self.assertEqual(bounded_text(value, 5983), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5982)

    def test_boundary_05984(self):
        value = "x" * 5984
        self.assertEqual(bounded_text(value, 5984), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5983)

    def test_boundary_05985(self):
        value = "x" * 5985
        self.assertEqual(bounded_text(value, 5985), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5984)

    def test_boundary_05986(self):
        value = "x" * 5986
        self.assertEqual(bounded_text(value, 5986), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5985)

    def test_boundary_05987(self):
        value = "x" * 5987
        self.assertEqual(bounded_text(value, 5987), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5986)

    def test_boundary_05988(self):
        value = "x" * 5988
        self.assertEqual(bounded_text(value, 5988), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5987)

    def test_boundary_05989(self):
        value = "x" * 5989
        self.assertEqual(bounded_text(value, 5989), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5988)

    def test_boundary_05990(self):
        value = "x" * 5990
        self.assertEqual(bounded_text(value, 5990), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5989)

    def test_boundary_05991(self):
        value = "x" * 5991
        self.assertEqual(bounded_text(value, 5991), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5990)

    def test_boundary_05992(self):
        value = "x" * 5992
        self.assertEqual(bounded_text(value, 5992), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5991)

    def test_boundary_05993(self):
        value = "x" * 5993
        self.assertEqual(bounded_text(value, 5993), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5992)

    def test_boundary_05994(self):
        value = "x" * 5994
        self.assertEqual(bounded_text(value, 5994), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5993)

    def test_boundary_05995(self):
        value = "x" * 5995
        self.assertEqual(bounded_text(value, 5995), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5994)

    def test_boundary_05996(self):
        value = "x" * 5996
        self.assertEqual(bounded_text(value, 5996), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5995)

    def test_boundary_05997(self):
        value = "x" * 5997
        self.assertEqual(bounded_text(value, 5997), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5996)

    def test_boundary_05998(self):
        value = "x" * 5998
        self.assertEqual(bounded_text(value, 5998), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5997)

    def test_boundary_05999(self):
        value = "x" * 5999
        self.assertEqual(bounded_text(value, 5999), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5998)

    def test_boundary_06000(self):
        value = "x" * 6000
        self.assertEqual(bounded_text(value, 6000), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5999)

