"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_09601(self):
        value = "x" * 9601
        self.assertEqual(bounded_text(value, 9601), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9600)

    def test_boundary_09602(self):
        value = "x" * 9602
        self.assertEqual(bounded_text(value, 9602), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9601)

    def test_boundary_09603(self):
        value = "x" * 9603
        self.assertEqual(bounded_text(value, 9603), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9602)

    def test_boundary_09604(self):
        value = "x" * 9604
        self.assertEqual(bounded_text(value, 9604), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9603)

    def test_boundary_09605(self):
        value = "x" * 9605
        self.assertEqual(bounded_text(value, 9605), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9604)

    def test_boundary_09606(self):
        value = "x" * 9606
        self.assertEqual(bounded_text(value, 9606), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9605)

    def test_boundary_09607(self):
        value = "x" * 9607
        self.assertEqual(bounded_text(value, 9607), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9606)

    def test_boundary_09608(self):
        value = "x" * 9608
        self.assertEqual(bounded_text(value, 9608), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9607)

    def test_boundary_09609(self):
        value = "x" * 9609
        self.assertEqual(bounded_text(value, 9609), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9608)

    def test_boundary_09610(self):
        value = "x" * 9610
        self.assertEqual(bounded_text(value, 9610), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9609)

    def test_boundary_09611(self):
        value = "x" * 9611
        self.assertEqual(bounded_text(value, 9611), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9610)

    def test_boundary_09612(self):
        value = "x" * 9612
        self.assertEqual(bounded_text(value, 9612), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9611)

    def test_boundary_09613(self):
        value = "x" * 9613
        self.assertEqual(bounded_text(value, 9613), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9612)

    def test_boundary_09614(self):
        value = "x" * 9614
        self.assertEqual(bounded_text(value, 9614), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9613)

    def test_boundary_09615(self):
        value = "x" * 9615
        self.assertEqual(bounded_text(value, 9615), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9614)

    def test_boundary_09616(self):
        value = "x" * 9616
        self.assertEqual(bounded_text(value, 9616), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9615)

    def test_boundary_09617(self):
        value = "x" * 9617
        self.assertEqual(bounded_text(value, 9617), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9616)

    def test_boundary_09618(self):
        value = "x" * 9618
        self.assertEqual(bounded_text(value, 9618), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9617)

    def test_boundary_09619(self):
        value = "x" * 9619
        self.assertEqual(bounded_text(value, 9619), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9618)

    def test_boundary_09620(self):
        value = "x" * 9620
        self.assertEqual(bounded_text(value, 9620), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9619)

    def test_boundary_09621(self):
        value = "x" * 9621
        self.assertEqual(bounded_text(value, 9621), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9620)

    def test_boundary_09622(self):
        value = "x" * 9622
        self.assertEqual(bounded_text(value, 9622), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9621)

    def test_boundary_09623(self):
        value = "x" * 9623
        self.assertEqual(bounded_text(value, 9623), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9622)

    def test_boundary_09624(self):
        value = "x" * 9624
        self.assertEqual(bounded_text(value, 9624), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9623)

    def test_boundary_09625(self):
        value = "x" * 9625
        self.assertEqual(bounded_text(value, 9625), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9624)

    def test_boundary_09626(self):
        value = "x" * 9626
        self.assertEqual(bounded_text(value, 9626), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9625)

    def test_boundary_09627(self):
        value = "x" * 9627
        self.assertEqual(bounded_text(value, 9627), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9626)

    def test_boundary_09628(self):
        value = "x" * 9628
        self.assertEqual(bounded_text(value, 9628), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9627)

    def test_boundary_09629(self):
        value = "x" * 9629
        self.assertEqual(bounded_text(value, 9629), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9628)

    def test_boundary_09630(self):
        value = "x" * 9630
        self.assertEqual(bounded_text(value, 9630), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9629)

    def test_boundary_09631(self):
        value = "x" * 9631
        self.assertEqual(bounded_text(value, 9631), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9630)

    def test_boundary_09632(self):
        value = "x" * 9632
        self.assertEqual(bounded_text(value, 9632), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9631)

    def test_boundary_09633(self):
        value = "x" * 9633
        self.assertEqual(bounded_text(value, 9633), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9632)

    def test_boundary_09634(self):
        value = "x" * 9634
        self.assertEqual(bounded_text(value, 9634), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9633)

    def test_boundary_09635(self):
        value = "x" * 9635
        self.assertEqual(bounded_text(value, 9635), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9634)

    def test_boundary_09636(self):
        value = "x" * 9636
        self.assertEqual(bounded_text(value, 9636), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9635)

    def test_boundary_09637(self):
        value = "x" * 9637
        self.assertEqual(bounded_text(value, 9637), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9636)

    def test_boundary_09638(self):
        value = "x" * 9638
        self.assertEqual(bounded_text(value, 9638), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9637)

    def test_boundary_09639(self):
        value = "x" * 9639
        self.assertEqual(bounded_text(value, 9639), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9638)

    def test_boundary_09640(self):
        value = "x" * 9640
        self.assertEqual(bounded_text(value, 9640), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9639)

    def test_boundary_09641(self):
        value = "x" * 9641
        self.assertEqual(bounded_text(value, 9641), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9640)

    def test_boundary_09642(self):
        value = "x" * 9642
        self.assertEqual(bounded_text(value, 9642), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9641)

    def test_boundary_09643(self):
        value = "x" * 9643
        self.assertEqual(bounded_text(value, 9643), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9642)

    def test_boundary_09644(self):
        value = "x" * 9644
        self.assertEqual(bounded_text(value, 9644), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9643)

    def test_boundary_09645(self):
        value = "x" * 9645
        self.assertEqual(bounded_text(value, 9645), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9644)

    def test_boundary_09646(self):
        value = "x" * 9646
        self.assertEqual(bounded_text(value, 9646), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9645)

    def test_boundary_09647(self):
        value = "x" * 9647
        self.assertEqual(bounded_text(value, 9647), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9646)

    def test_boundary_09648(self):
        value = "x" * 9648
        self.assertEqual(bounded_text(value, 9648), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9647)

    def test_boundary_09649(self):
        value = "x" * 9649
        self.assertEqual(bounded_text(value, 9649), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9648)

    def test_boundary_09650(self):
        value = "x" * 9650
        self.assertEqual(bounded_text(value, 9650), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9649)

    def test_boundary_09651(self):
        value = "x" * 9651
        self.assertEqual(bounded_text(value, 9651), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9650)

    def test_boundary_09652(self):
        value = "x" * 9652
        self.assertEqual(bounded_text(value, 9652), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9651)

    def test_boundary_09653(self):
        value = "x" * 9653
        self.assertEqual(bounded_text(value, 9653), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9652)

    def test_boundary_09654(self):
        value = "x" * 9654
        self.assertEqual(bounded_text(value, 9654), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9653)

    def test_boundary_09655(self):
        value = "x" * 9655
        self.assertEqual(bounded_text(value, 9655), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9654)

    def test_boundary_09656(self):
        value = "x" * 9656
        self.assertEqual(bounded_text(value, 9656), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9655)

    def test_boundary_09657(self):
        value = "x" * 9657
        self.assertEqual(bounded_text(value, 9657), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9656)

    def test_boundary_09658(self):
        value = "x" * 9658
        self.assertEqual(bounded_text(value, 9658), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9657)

    def test_boundary_09659(self):
        value = "x" * 9659
        self.assertEqual(bounded_text(value, 9659), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9658)

    def test_boundary_09660(self):
        value = "x" * 9660
        self.assertEqual(bounded_text(value, 9660), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9659)

    def test_boundary_09661(self):
        value = "x" * 9661
        self.assertEqual(bounded_text(value, 9661), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9660)

    def test_boundary_09662(self):
        value = "x" * 9662
        self.assertEqual(bounded_text(value, 9662), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9661)

    def test_boundary_09663(self):
        value = "x" * 9663
        self.assertEqual(bounded_text(value, 9663), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9662)

    def test_boundary_09664(self):
        value = "x" * 9664
        self.assertEqual(bounded_text(value, 9664), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9663)

    def test_boundary_09665(self):
        value = "x" * 9665
        self.assertEqual(bounded_text(value, 9665), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9664)

    def test_boundary_09666(self):
        value = "x" * 9666
        self.assertEqual(bounded_text(value, 9666), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9665)

    def test_boundary_09667(self):
        value = "x" * 9667
        self.assertEqual(bounded_text(value, 9667), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9666)

    def test_boundary_09668(self):
        value = "x" * 9668
        self.assertEqual(bounded_text(value, 9668), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9667)

    def test_boundary_09669(self):
        value = "x" * 9669
        self.assertEqual(bounded_text(value, 9669), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9668)

    def test_boundary_09670(self):
        value = "x" * 9670
        self.assertEqual(bounded_text(value, 9670), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9669)

    def test_boundary_09671(self):
        value = "x" * 9671
        self.assertEqual(bounded_text(value, 9671), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9670)

    def test_boundary_09672(self):
        value = "x" * 9672
        self.assertEqual(bounded_text(value, 9672), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9671)

    def test_boundary_09673(self):
        value = "x" * 9673
        self.assertEqual(bounded_text(value, 9673), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9672)

    def test_boundary_09674(self):
        value = "x" * 9674
        self.assertEqual(bounded_text(value, 9674), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9673)

    def test_boundary_09675(self):
        value = "x" * 9675
        self.assertEqual(bounded_text(value, 9675), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9674)

    def test_boundary_09676(self):
        value = "x" * 9676
        self.assertEqual(bounded_text(value, 9676), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9675)

    def test_boundary_09677(self):
        value = "x" * 9677
        self.assertEqual(bounded_text(value, 9677), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9676)

    def test_boundary_09678(self):
        value = "x" * 9678
        self.assertEqual(bounded_text(value, 9678), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9677)

    def test_boundary_09679(self):
        value = "x" * 9679
        self.assertEqual(bounded_text(value, 9679), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9678)

    def test_boundary_09680(self):
        value = "x" * 9680
        self.assertEqual(bounded_text(value, 9680), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9679)

    def test_boundary_09681(self):
        value = "x" * 9681
        self.assertEqual(bounded_text(value, 9681), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9680)

    def test_boundary_09682(self):
        value = "x" * 9682
        self.assertEqual(bounded_text(value, 9682), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9681)

    def test_boundary_09683(self):
        value = "x" * 9683
        self.assertEqual(bounded_text(value, 9683), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9682)

    def test_boundary_09684(self):
        value = "x" * 9684
        self.assertEqual(bounded_text(value, 9684), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9683)

    def test_boundary_09685(self):
        value = "x" * 9685
        self.assertEqual(bounded_text(value, 9685), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9684)

    def test_boundary_09686(self):
        value = "x" * 9686
        self.assertEqual(bounded_text(value, 9686), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9685)

    def test_boundary_09687(self):
        value = "x" * 9687
        self.assertEqual(bounded_text(value, 9687), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9686)

    def test_boundary_09688(self):
        value = "x" * 9688
        self.assertEqual(bounded_text(value, 9688), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9687)

    def test_boundary_09689(self):
        value = "x" * 9689
        self.assertEqual(bounded_text(value, 9689), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9688)

    def test_boundary_09690(self):
        value = "x" * 9690
        self.assertEqual(bounded_text(value, 9690), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9689)

    def test_boundary_09691(self):
        value = "x" * 9691
        self.assertEqual(bounded_text(value, 9691), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9690)

    def test_boundary_09692(self):
        value = "x" * 9692
        self.assertEqual(bounded_text(value, 9692), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9691)

    def test_boundary_09693(self):
        value = "x" * 9693
        self.assertEqual(bounded_text(value, 9693), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9692)

    def test_boundary_09694(self):
        value = "x" * 9694
        self.assertEqual(bounded_text(value, 9694), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9693)

    def test_boundary_09695(self):
        value = "x" * 9695
        self.assertEqual(bounded_text(value, 9695), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9694)

    def test_boundary_09696(self):
        value = "x" * 9696
        self.assertEqual(bounded_text(value, 9696), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9695)

    def test_boundary_09697(self):
        value = "x" * 9697
        self.assertEqual(bounded_text(value, 9697), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9696)

    def test_boundary_09698(self):
        value = "x" * 9698
        self.assertEqual(bounded_text(value, 9698), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9697)

    def test_boundary_09699(self):
        value = "x" * 9699
        self.assertEqual(bounded_text(value, 9699), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9698)

    def test_boundary_09700(self):
        value = "x" * 9700
        self.assertEqual(bounded_text(value, 9700), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9699)

    def test_boundary_09701(self):
        value = "x" * 9701
        self.assertEqual(bounded_text(value, 9701), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9700)

    def test_boundary_09702(self):
        value = "x" * 9702
        self.assertEqual(bounded_text(value, 9702), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9701)

    def test_boundary_09703(self):
        value = "x" * 9703
        self.assertEqual(bounded_text(value, 9703), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9702)

    def test_boundary_09704(self):
        value = "x" * 9704
        self.assertEqual(bounded_text(value, 9704), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9703)

    def test_boundary_09705(self):
        value = "x" * 9705
        self.assertEqual(bounded_text(value, 9705), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9704)

    def test_boundary_09706(self):
        value = "x" * 9706
        self.assertEqual(bounded_text(value, 9706), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9705)

    def test_boundary_09707(self):
        value = "x" * 9707
        self.assertEqual(bounded_text(value, 9707), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9706)

    def test_boundary_09708(self):
        value = "x" * 9708
        self.assertEqual(bounded_text(value, 9708), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9707)

    def test_boundary_09709(self):
        value = "x" * 9709
        self.assertEqual(bounded_text(value, 9709), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9708)

    def test_boundary_09710(self):
        value = "x" * 9710
        self.assertEqual(bounded_text(value, 9710), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9709)

    def test_boundary_09711(self):
        value = "x" * 9711
        self.assertEqual(bounded_text(value, 9711), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9710)

    def test_boundary_09712(self):
        value = "x" * 9712
        self.assertEqual(bounded_text(value, 9712), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9711)

    def test_boundary_09713(self):
        value = "x" * 9713
        self.assertEqual(bounded_text(value, 9713), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9712)

    def test_boundary_09714(self):
        value = "x" * 9714
        self.assertEqual(bounded_text(value, 9714), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9713)

    def test_boundary_09715(self):
        value = "x" * 9715
        self.assertEqual(bounded_text(value, 9715), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9714)

    def test_boundary_09716(self):
        value = "x" * 9716
        self.assertEqual(bounded_text(value, 9716), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9715)

    def test_boundary_09717(self):
        value = "x" * 9717
        self.assertEqual(bounded_text(value, 9717), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9716)

    def test_boundary_09718(self):
        value = "x" * 9718
        self.assertEqual(bounded_text(value, 9718), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9717)

    def test_boundary_09719(self):
        value = "x" * 9719
        self.assertEqual(bounded_text(value, 9719), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9718)

    def test_boundary_09720(self):
        value = "x" * 9720
        self.assertEqual(bounded_text(value, 9720), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9719)

    def test_boundary_09721(self):
        value = "x" * 9721
        self.assertEqual(bounded_text(value, 9721), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9720)

    def test_boundary_09722(self):
        value = "x" * 9722
        self.assertEqual(bounded_text(value, 9722), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9721)

    def test_boundary_09723(self):
        value = "x" * 9723
        self.assertEqual(bounded_text(value, 9723), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9722)

    def test_boundary_09724(self):
        value = "x" * 9724
        self.assertEqual(bounded_text(value, 9724), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9723)

    def test_boundary_09725(self):
        value = "x" * 9725
        self.assertEqual(bounded_text(value, 9725), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9724)

    def test_boundary_09726(self):
        value = "x" * 9726
        self.assertEqual(bounded_text(value, 9726), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9725)

    def test_boundary_09727(self):
        value = "x" * 9727
        self.assertEqual(bounded_text(value, 9727), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9726)

    def test_boundary_09728(self):
        value = "x" * 9728
        self.assertEqual(bounded_text(value, 9728), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9727)

    def test_boundary_09729(self):
        value = "x" * 9729
        self.assertEqual(bounded_text(value, 9729), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9728)

    def test_boundary_09730(self):
        value = "x" * 9730
        self.assertEqual(bounded_text(value, 9730), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9729)

    def test_boundary_09731(self):
        value = "x" * 9731
        self.assertEqual(bounded_text(value, 9731), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9730)

    def test_boundary_09732(self):
        value = "x" * 9732
        self.assertEqual(bounded_text(value, 9732), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9731)

    def test_boundary_09733(self):
        value = "x" * 9733
        self.assertEqual(bounded_text(value, 9733), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9732)

    def test_boundary_09734(self):
        value = "x" * 9734
        self.assertEqual(bounded_text(value, 9734), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9733)

    def test_boundary_09735(self):
        value = "x" * 9735
        self.assertEqual(bounded_text(value, 9735), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9734)

    def test_boundary_09736(self):
        value = "x" * 9736
        self.assertEqual(bounded_text(value, 9736), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9735)

    def test_boundary_09737(self):
        value = "x" * 9737
        self.assertEqual(bounded_text(value, 9737), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9736)

    def test_boundary_09738(self):
        value = "x" * 9738
        self.assertEqual(bounded_text(value, 9738), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9737)

    def test_boundary_09739(self):
        value = "x" * 9739
        self.assertEqual(bounded_text(value, 9739), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9738)

    def test_boundary_09740(self):
        value = "x" * 9740
        self.assertEqual(bounded_text(value, 9740), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9739)

    def test_boundary_09741(self):
        value = "x" * 9741
        self.assertEqual(bounded_text(value, 9741), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9740)

    def test_boundary_09742(self):
        value = "x" * 9742
        self.assertEqual(bounded_text(value, 9742), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9741)

    def test_boundary_09743(self):
        value = "x" * 9743
        self.assertEqual(bounded_text(value, 9743), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9742)

    def test_boundary_09744(self):
        value = "x" * 9744
        self.assertEqual(bounded_text(value, 9744), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9743)

    def test_boundary_09745(self):
        value = "x" * 9745
        self.assertEqual(bounded_text(value, 9745), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9744)

    def test_boundary_09746(self):
        value = "x" * 9746
        self.assertEqual(bounded_text(value, 9746), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9745)

    def test_boundary_09747(self):
        value = "x" * 9747
        self.assertEqual(bounded_text(value, 9747), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9746)

    def test_boundary_09748(self):
        value = "x" * 9748
        self.assertEqual(bounded_text(value, 9748), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9747)

    def test_boundary_09749(self):
        value = "x" * 9749
        self.assertEqual(bounded_text(value, 9749), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9748)

    def test_boundary_09750(self):
        value = "x" * 9750
        self.assertEqual(bounded_text(value, 9750), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9749)

    def test_boundary_09751(self):
        value = "x" * 9751
        self.assertEqual(bounded_text(value, 9751), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9750)

    def test_boundary_09752(self):
        value = "x" * 9752
        self.assertEqual(bounded_text(value, 9752), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9751)

    def test_boundary_09753(self):
        value = "x" * 9753
        self.assertEqual(bounded_text(value, 9753), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9752)

    def test_boundary_09754(self):
        value = "x" * 9754
        self.assertEqual(bounded_text(value, 9754), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9753)

    def test_boundary_09755(self):
        value = "x" * 9755
        self.assertEqual(bounded_text(value, 9755), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9754)

    def test_boundary_09756(self):
        value = "x" * 9756
        self.assertEqual(bounded_text(value, 9756), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9755)

    def test_boundary_09757(self):
        value = "x" * 9757
        self.assertEqual(bounded_text(value, 9757), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9756)

    def test_boundary_09758(self):
        value = "x" * 9758
        self.assertEqual(bounded_text(value, 9758), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9757)

    def test_boundary_09759(self):
        value = "x" * 9759
        self.assertEqual(bounded_text(value, 9759), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9758)

    def test_boundary_09760(self):
        value = "x" * 9760
        self.assertEqual(bounded_text(value, 9760), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9759)

    def test_boundary_09761(self):
        value = "x" * 9761
        self.assertEqual(bounded_text(value, 9761), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9760)

    def test_boundary_09762(self):
        value = "x" * 9762
        self.assertEqual(bounded_text(value, 9762), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9761)

    def test_boundary_09763(self):
        value = "x" * 9763
        self.assertEqual(bounded_text(value, 9763), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9762)

    def test_boundary_09764(self):
        value = "x" * 9764
        self.assertEqual(bounded_text(value, 9764), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9763)

    def test_boundary_09765(self):
        value = "x" * 9765
        self.assertEqual(bounded_text(value, 9765), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9764)

    def test_boundary_09766(self):
        value = "x" * 9766
        self.assertEqual(bounded_text(value, 9766), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9765)

    def test_boundary_09767(self):
        value = "x" * 9767
        self.assertEqual(bounded_text(value, 9767), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9766)

    def test_boundary_09768(self):
        value = "x" * 9768
        self.assertEqual(bounded_text(value, 9768), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9767)

    def test_boundary_09769(self):
        value = "x" * 9769
        self.assertEqual(bounded_text(value, 9769), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9768)

    def test_boundary_09770(self):
        value = "x" * 9770
        self.assertEqual(bounded_text(value, 9770), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9769)

    def test_boundary_09771(self):
        value = "x" * 9771
        self.assertEqual(bounded_text(value, 9771), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9770)

    def test_boundary_09772(self):
        value = "x" * 9772
        self.assertEqual(bounded_text(value, 9772), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9771)

    def test_boundary_09773(self):
        value = "x" * 9773
        self.assertEqual(bounded_text(value, 9773), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9772)

    def test_boundary_09774(self):
        value = "x" * 9774
        self.assertEqual(bounded_text(value, 9774), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9773)

    def test_boundary_09775(self):
        value = "x" * 9775
        self.assertEqual(bounded_text(value, 9775), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9774)

    def test_boundary_09776(self):
        value = "x" * 9776
        self.assertEqual(bounded_text(value, 9776), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9775)

    def test_boundary_09777(self):
        value = "x" * 9777
        self.assertEqual(bounded_text(value, 9777), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9776)

    def test_boundary_09778(self):
        value = "x" * 9778
        self.assertEqual(bounded_text(value, 9778), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9777)

    def test_boundary_09779(self):
        value = "x" * 9779
        self.assertEqual(bounded_text(value, 9779), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9778)

    def test_boundary_09780(self):
        value = "x" * 9780
        self.assertEqual(bounded_text(value, 9780), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9779)

    def test_boundary_09781(self):
        value = "x" * 9781
        self.assertEqual(bounded_text(value, 9781), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9780)

    def test_boundary_09782(self):
        value = "x" * 9782
        self.assertEqual(bounded_text(value, 9782), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9781)

    def test_boundary_09783(self):
        value = "x" * 9783
        self.assertEqual(bounded_text(value, 9783), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9782)

    def test_boundary_09784(self):
        value = "x" * 9784
        self.assertEqual(bounded_text(value, 9784), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9783)

    def test_boundary_09785(self):
        value = "x" * 9785
        self.assertEqual(bounded_text(value, 9785), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9784)

    def test_boundary_09786(self):
        value = "x" * 9786
        self.assertEqual(bounded_text(value, 9786), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9785)

    def test_boundary_09787(self):
        value = "x" * 9787
        self.assertEqual(bounded_text(value, 9787), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9786)

    def test_boundary_09788(self):
        value = "x" * 9788
        self.assertEqual(bounded_text(value, 9788), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9787)

    def test_boundary_09789(self):
        value = "x" * 9789
        self.assertEqual(bounded_text(value, 9789), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9788)

    def test_boundary_09790(self):
        value = "x" * 9790
        self.assertEqual(bounded_text(value, 9790), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9789)

    def test_boundary_09791(self):
        value = "x" * 9791
        self.assertEqual(bounded_text(value, 9791), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9790)

    def test_boundary_09792(self):
        value = "x" * 9792
        self.assertEqual(bounded_text(value, 9792), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9791)

    def test_boundary_09793(self):
        value = "x" * 9793
        self.assertEqual(bounded_text(value, 9793), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9792)

    def test_boundary_09794(self):
        value = "x" * 9794
        self.assertEqual(bounded_text(value, 9794), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9793)

    def test_boundary_09795(self):
        value = "x" * 9795
        self.assertEqual(bounded_text(value, 9795), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9794)

    def test_boundary_09796(self):
        value = "x" * 9796
        self.assertEqual(bounded_text(value, 9796), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9795)

    def test_boundary_09797(self):
        value = "x" * 9797
        self.assertEqual(bounded_text(value, 9797), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9796)

    def test_boundary_09798(self):
        value = "x" * 9798
        self.assertEqual(bounded_text(value, 9798), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9797)

    def test_boundary_09799(self):
        value = "x" * 9799
        self.assertEqual(bounded_text(value, 9799), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9798)

    def test_boundary_09800(self):
        value = "x" * 9800
        self.assertEqual(bounded_text(value, 9800), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9799)

    def test_boundary_09801(self):
        value = "x" * 9801
        self.assertEqual(bounded_text(value, 9801), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9800)

    def test_boundary_09802(self):
        value = "x" * 9802
        self.assertEqual(bounded_text(value, 9802), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9801)

    def test_boundary_09803(self):
        value = "x" * 9803
        self.assertEqual(bounded_text(value, 9803), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9802)

    def test_boundary_09804(self):
        value = "x" * 9804
        self.assertEqual(bounded_text(value, 9804), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9803)

    def test_boundary_09805(self):
        value = "x" * 9805
        self.assertEqual(bounded_text(value, 9805), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9804)

    def test_boundary_09806(self):
        value = "x" * 9806
        self.assertEqual(bounded_text(value, 9806), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9805)

    def test_boundary_09807(self):
        value = "x" * 9807
        self.assertEqual(bounded_text(value, 9807), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9806)

    def test_boundary_09808(self):
        value = "x" * 9808
        self.assertEqual(bounded_text(value, 9808), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9807)

    def test_boundary_09809(self):
        value = "x" * 9809
        self.assertEqual(bounded_text(value, 9809), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9808)

    def test_boundary_09810(self):
        value = "x" * 9810
        self.assertEqual(bounded_text(value, 9810), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9809)

    def test_boundary_09811(self):
        value = "x" * 9811
        self.assertEqual(bounded_text(value, 9811), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9810)

    def test_boundary_09812(self):
        value = "x" * 9812
        self.assertEqual(bounded_text(value, 9812), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9811)

    def test_boundary_09813(self):
        value = "x" * 9813
        self.assertEqual(bounded_text(value, 9813), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9812)

    def test_boundary_09814(self):
        value = "x" * 9814
        self.assertEqual(bounded_text(value, 9814), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9813)

    def test_boundary_09815(self):
        value = "x" * 9815
        self.assertEqual(bounded_text(value, 9815), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9814)

    def test_boundary_09816(self):
        value = "x" * 9816
        self.assertEqual(bounded_text(value, 9816), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9815)

    def test_boundary_09817(self):
        value = "x" * 9817
        self.assertEqual(bounded_text(value, 9817), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9816)

    def test_boundary_09818(self):
        value = "x" * 9818
        self.assertEqual(bounded_text(value, 9818), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9817)

    def test_boundary_09819(self):
        value = "x" * 9819
        self.assertEqual(bounded_text(value, 9819), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9818)

    def test_boundary_09820(self):
        value = "x" * 9820
        self.assertEqual(bounded_text(value, 9820), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9819)

    def test_boundary_09821(self):
        value = "x" * 9821
        self.assertEqual(bounded_text(value, 9821), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9820)

    def test_boundary_09822(self):
        value = "x" * 9822
        self.assertEqual(bounded_text(value, 9822), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9821)

    def test_boundary_09823(self):
        value = "x" * 9823
        self.assertEqual(bounded_text(value, 9823), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9822)

    def test_boundary_09824(self):
        value = "x" * 9824
        self.assertEqual(bounded_text(value, 9824), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9823)

    def test_boundary_09825(self):
        value = "x" * 9825
        self.assertEqual(bounded_text(value, 9825), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9824)

    def test_boundary_09826(self):
        value = "x" * 9826
        self.assertEqual(bounded_text(value, 9826), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9825)

    def test_boundary_09827(self):
        value = "x" * 9827
        self.assertEqual(bounded_text(value, 9827), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9826)

    def test_boundary_09828(self):
        value = "x" * 9828
        self.assertEqual(bounded_text(value, 9828), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9827)

    def test_boundary_09829(self):
        value = "x" * 9829
        self.assertEqual(bounded_text(value, 9829), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9828)

    def test_boundary_09830(self):
        value = "x" * 9830
        self.assertEqual(bounded_text(value, 9830), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9829)

    def test_boundary_09831(self):
        value = "x" * 9831
        self.assertEqual(bounded_text(value, 9831), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9830)

    def test_boundary_09832(self):
        value = "x" * 9832
        self.assertEqual(bounded_text(value, 9832), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9831)

    def test_boundary_09833(self):
        value = "x" * 9833
        self.assertEqual(bounded_text(value, 9833), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9832)

    def test_boundary_09834(self):
        value = "x" * 9834
        self.assertEqual(bounded_text(value, 9834), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9833)

    def test_boundary_09835(self):
        value = "x" * 9835
        self.assertEqual(bounded_text(value, 9835), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9834)

    def test_boundary_09836(self):
        value = "x" * 9836
        self.assertEqual(bounded_text(value, 9836), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9835)

    def test_boundary_09837(self):
        value = "x" * 9837
        self.assertEqual(bounded_text(value, 9837), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9836)

    def test_boundary_09838(self):
        value = "x" * 9838
        self.assertEqual(bounded_text(value, 9838), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9837)

    def test_boundary_09839(self):
        value = "x" * 9839
        self.assertEqual(bounded_text(value, 9839), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9838)

    def test_boundary_09840(self):
        value = "x" * 9840
        self.assertEqual(bounded_text(value, 9840), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9839)

    def test_boundary_09841(self):
        value = "x" * 9841
        self.assertEqual(bounded_text(value, 9841), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9840)

    def test_boundary_09842(self):
        value = "x" * 9842
        self.assertEqual(bounded_text(value, 9842), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9841)

    def test_boundary_09843(self):
        value = "x" * 9843
        self.assertEqual(bounded_text(value, 9843), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9842)

    def test_boundary_09844(self):
        value = "x" * 9844
        self.assertEqual(bounded_text(value, 9844), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9843)

    def test_boundary_09845(self):
        value = "x" * 9845
        self.assertEqual(bounded_text(value, 9845), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9844)

    def test_boundary_09846(self):
        value = "x" * 9846
        self.assertEqual(bounded_text(value, 9846), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9845)

    def test_boundary_09847(self):
        value = "x" * 9847
        self.assertEqual(bounded_text(value, 9847), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9846)

    def test_boundary_09848(self):
        value = "x" * 9848
        self.assertEqual(bounded_text(value, 9848), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9847)

    def test_boundary_09849(self):
        value = "x" * 9849
        self.assertEqual(bounded_text(value, 9849), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9848)

    def test_boundary_09850(self):
        value = "x" * 9850
        self.assertEqual(bounded_text(value, 9850), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9849)

    def test_boundary_09851(self):
        value = "x" * 9851
        self.assertEqual(bounded_text(value, 9851), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9850)

    def test_boundary_09852(self):
        value = "x" * 9852
        self.assertEqual(bounded_text(value, 9852), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9851)

    def test_boundary_09853(self):
        value = "x" * 9853
        self.assertEqual(bounded_text(value, 9853), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9852)

    def test_boundary_09854(self):
        value = "x" * 9854
        self.assertEqual(bounded_text(value, 9854), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9853)

    def test_boundary_09855(self):
        value = "x" * 9855
        self.assertEqual(bounded_text(value, 9855), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9854)

    def test_boundary_09856(self):
        value = "x" * 9856
        self.assertEqual(bounded_text(value, 9856), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9855)

    def test_boundary_09857(self):
        value = "x" * 9857
        self.assertEqual(bounded_text(value, 9857), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9856)

    def test_boundary_09858(self):
        value = "x" * 9858
        self.assertEqual(bounded_text(value, 9858), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9857)

    def test_boundary_09859(self):
        value = "x" * 9859
        self.assertEqual(bounded_text(value, 9859), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9858)

    def test_boundary_09860(self):
        value = "x" * 9860
        self.assertEqual(bounded_text(value, 9860), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9859)

    def test_boundary_09861(self):
        value = "x" * 9861
        self.assertEqual(bounded_text(value, 9861), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9860)

    def test_boundary_09862(self):
        value = "x" * 9862
        self.assertEqual(bounded_text(value, 9862), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9861)

    def test_boundary_09863(self):
        value = "x" * 9863
        self.assertEqual(bounded_text(value, 9863), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9862)

    def test_boundary_09864(self):
        value = "x" * 9864
        self.assertEqual(bounded_text(value, 9864), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9863)

    def test_boundary_09865(self):
        value = "x" * 9865
        self.assertEqual(bounded_text(value, 9865), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9864)

    def test_boundary_09866(self):
        value = "x" * 9866
        self.assertEqual(bounded_text(value, 9866), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9865)

    def test_boundary_09867(self):
        value = "x" * 9867
        self.assertEqual(bounded_text(value, 9867), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9866)

    def test_boundary_09868(self):
        value = "x" * 9868
        self.assertEqual(bounded_text(value, 9868), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9867)

    def test_boundary_09869(self):
        value = "x" * 9869
        self.assertEqual(bounded_text(value, 9869), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9868)

    def test_boundary_09870(self):
        value = "x" * 9870
        self.assertEqual(bounded_text(value, 9870), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9869)

    def test_boundary_09871(self):
        value = "x" * 9871
        self.assertEqual(bounded_text(value, 9871), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9870)

    def test_boundary_09872(self):
        value = "x" * 9872
        self.assertEqual(bounded_text(value, 9872), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9871)

    def test_boundary_09873(self):
        value = "x" * 9873
        self.assertEqual(bounded_text(value, 9873), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9872)

    def test_boundary_09874(self):
        value = "x" * 9874
        self.assertEqual(bounded_text(value, 9874), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9873)

    def test_boundary_09875(self):
        value = "x" * 9875
        self.assertEqual(bounded_text(value, 9875), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9874)

    def test_boundary_09876(self):
        value = "x" * 9876
        self.assertEqual(bounded_text(value, 9876), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9875)

    def test_boundary_09877(self):
        value = "x" * 9877
        self.assertEqual(bounded_text(value, 9877), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9876)

    def test_boundary_09878(self):
        value = "x" * 9878
        self.assertEqual(bounded_text(value, 9878), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9877)

    def test_boundary_09879(self):
        value = "x" * 9879
        self.assertEqual(bounded_text(value, 9879), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9878)

    def test_boundary_09880(self):
        value = "x" * 9880
        self.assertEqual(bounded_text(value, 9880), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9879)

    def test_boundary_09881(self):
        value = "x" * 9881
        self.assertEqual(bounded_text(value, 9881), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9880)

    def test_boundary_09882(self):
        value = "x" * 9882
        self.assertEqual(bounded_text(value, 9882), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9881)

    def test_boundary_09883(self):
        value = "x" * 9883
        self.assertEqual(bounded_text(value, 9883), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9882)

    def test_boundary_09884(self):
        value = "x" * 9884
        self.assertEqual(bounded_text(value, 9884), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9883)

    def test_boundary_09885(self):
        value = "x" * 9885
        self.assertEqual(bounded_text(value, 9885), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9884)

    def test_boundary_09886(self):
        value = "x" * 9886
        self.assertEqual(bounded_text(value, 9886), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9885)

    def test_boundary_09887(self):
        value = "x" * 9887
        self.assertEqual(bounded_text(value, 9887), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9886)

    def test_boundary_09888(self):
        value = "x" * 9888
        self.assertEqual(bounded_text(value, 9888), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9887)

    def test_boundary_09889(self):
        value = "x" * 9889
        self.assertEqual(bounded_text(value, 9889), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9888)

    def test_boundary_09890(self):
        value = "x" * 9890
        self.assertEqual(bounded_text(value, 9890), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9889)

    def test_boundary_09891(self):
        value = "x" * 9891
        self.assertEqual(bounded_text(value, 9891), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9890)

    def test_boundary_09892(self):
        value = "x" * 9892
        self.assertEqual(bounded_text(value, 9892), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9891)

    def test_boundary_09893(self):
        value = "x" * 9893
        self.assertEqual(bounded_text(value, 9893), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9892)

    def test_boundary_09894(self):
        value = "x" * 9894
        self.assertEqual(bounded_text(value, 9894), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9893)

    def test_boundary_09895(self):
        value = "x" * 9895
        self.assertEqual(bounded_text(value, 9895), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9894)

    def test_boundary_09896(self):
        value = "x" * 9896
        self.assertEqual(bounded_text(value, 9896), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9895)

    def test_boundary_09897(self):
        value = "x" * 9897
        self.assertEqual(bounded_text(value, 9897), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9896)

    def test_boundary_09898(self):
        value = "x" * 9898
        self.assertEqual(bounded_text(value, 9898), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9897)

    def test_boundary_09899(self):
        value = "x" * 9899
        self.assertEqual(bounded_text(value, 9899), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9898)

    def test_boundary_09900(self):
        value = "x" * 9900
        self.assertEqual(bounded_text(value, 9900), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9899)

    def test_boundary_09901(self):
        value = "x" * 9901
        self.assertEqual(bounded_text(value, 9901), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9900)

    def test_boundary_09902(self):
        value = "x" * 9902
        self.assertEqual(bounded_text(value, 9902), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9901)

    def test_boundary_09903(self):
        value = "x" * 9903
        self.assertEqual(bounded_text(value, 9903), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9902)

    def test_boundary_09904(self):
        value = "x" * 9904
        self.assertEqual(bounded_text(value, 9904), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9903)

    def test_boundary_09905(self):
        value = "x" * 9905
        self.assertEqual(bounded_text(value, 9905), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9904)

    def test_boundary_09906(self):
        value = "x" * 9906
        self.assertEqual(bounded_text(value, 9906), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9905)

    def test_boundary_09907(self):
        value = "x" * 9907
        self.assertEqual(bounded_text(value, 9907), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9906)

    def test_boundary_09908(self):
        value = "x" * 9908
        self.assertEqual(bounded_text(value, 9908), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9907)

    def test_boundary_09909(self):
        value = "x" * 9909
        self.assertEqual(bounded_text(value, 9909), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9908)

    def test_boundary_09910(self):
        value = "x" * 9910
        self.assertEqual(bounded_text(value, 9910), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9909)

    def test_boundary_09911(self):
        value = "x" * 9911
        self.assertEqual(bounded_text(value, 9911), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9910)

    def test_boundary_09912(self):
        value = "x" * 9912
        self.assertEqual(bounded_text(value, 9912), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9911)

    def test_boundary_09913(self):
        value = "x" * 9913
        self.assertEqual(bounded_text(value, 9913), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9912)

    def test_boundary_09914(self):
        value = "x" * 9914
        self.assertEqual(bounded_text(value, 9914), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9913)

    def test_boundary_09915(self):
        value = "x" * 9915
        self.assertEqual(bounded_text(value, 9915), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9914)

    def test_boundary_09916(self):
        value = "x" * 9916
        self.assertEqual(bounded_text(value, 9916), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9915)

    def test_boundary_09917(self):
        value = "x" * 9917
        self.assertEqual(bounded_text(value, 9917), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9916)

    def test_boundary_09918(self):
        value = "x" * 9918
        self.assertEqual(bounded_text(value, 9918), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9917)

    def test_boundary_09919(self):
        value = "x" * 9919
        self.assertEqual(bounded_text(value, 9919), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9918)

    def test_boundary_09920(self):
        value = "x" * 9920
        self.assertEqual(bounded_text(value, 9920), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9919)

    def test_boundary_09921(self):
        value = "x" * 9921
        self.assertEqual(bounded_text(value, 9921), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9920)

    def test_boundary_09922(self):
        value = "x" * 9922
        self.assertEqual(bounded_text(value, 9922), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9921)

    def test_boundary_09923(self):
        value = "x" * 9923
        self.assertEqual(bounded_text(value, 9923), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9922)

    def test_boundary_09924(self):
        value = "x" * 9924
        self.assertEqual(bounded_text(value, 9924), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9923)

    def test_boundary_09925(self):
        value = "x" * 9925
        self.assertEqual(bounded_text(value, 9925), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9924)

    def test_boundary_09926(self):
        value = "x" * 9926
        self.assertEqual(bounded_text(value, 9926), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9925)

    def test_boundary_09927(self):
        value = "x" * 9927
        self.assertEqual(bounded_text(value, 9927), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9926)

    def test_boundary_09928(self):
        value = "x" * 9928
        self.assertEqual(bounded_text(value, 9928), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9927)

    def test_boundary_09929(self):
        value = "x" * 9929
        self.assertEqual(bounded_text(value, 9929), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9928)

    def test_boundary_09930(self):
        value = "x" * 9930
        self.assertEqual(bounded_text(value, 9930), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9929)

    def test_boundary_09931(self):
        value = "x" * 9931
        self.assertEqual(bounded_text(value, 9931), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9930)

    def test_boundary_09932(self):
        value = "x" * 9932
        self.assertEqual(bounded_text(value, 9932), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9931)

    def test_boundary_09933(self):
        value = "x" * 9933
        self.assertEqual(bounded_text(value, 9933), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9932)

    def test_boundary_09934(self):
        value = "x" * 9934
        self.assertEqual(bounded_text(value, 9934), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9933)

    def test_boundary_09935(self):
        value = "x" * 9935
        self.assertEqual(bounded_text(value, 9935), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9934)

    def test_boundary_09936(self):
        value = "x" * 9936
        self.assertEqual(bounded_text(value, 9936), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9935)

    def test_boundary_09937(self):
        value = "x" * 9937
        self.assertEqual(bounded_text(value, 9937), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9936)

    def test_boundary_09938(self):
        value = "x" * 9938
        self.assertEqual(bounded_text(value, 9938), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9937)

    def test_boundary_09939(self):
        value = "x" * 9939
        self.assertEqual(bounded_text(value, 9939), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9938)

    def test_boundary_09940(self):
        value = "x" * 9940
        self.assertEqual(bounded_text(value, 9940), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9939)

    def test_boundary_09941(self):
        value = "x" * 9941
        self.assertEqual(bounded_text(value, 9941), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9940)

    def test_boundary_09942(self):
        value = "x" * 9942
        self.assertEqual(bounded_text(value, 9942), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9941)

    def test_boundary_09943(self):
        value = "x" * 9943
        self.assertEqual(bounded_text(value, 9943), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9942)

    def test_boundary_09944(self):
        value = "x" * 9944
        self.assertEqual(bounded_text(value, 9944), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9943)

    def test_boundary_09945(self):
        value = "x" * 9945
        self.assertEqual(bounded_text(value, 9945), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9944)

    def test_boundary_09946(self):
        value = "x" * 9946
        self.assertEqual(bounded_text(value, 9946), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9945)

    def test_boundary_09947(self):
        value = "x" * 9947
        self.assertEqual(bounded_text(value, 9947), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9946)

    def test_boundary_09948(self):
        value = "x" * 9948
        self.assertEqual(bounded_text(value, 9948), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9947)

    def test_boundary_09949(self):
        value = "x" * 9949
        self.assertEqual(bounded_text(value, 9949), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9948)

    def test_boundary_09950(self):
        value = "x" * 9950
        self.assertEqual(bounded_text(value, 9950), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9949)

    def test_boundary_09951(self):
        value = "x" * 9951
        self.assertEqual(bounded_text(value, 9951), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9950)

    def test_boundary_09952(self):
        value = "x" * 9952
        self.assertEqual(bounded_text(value, 9952), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9951)

    def test_boundary_09953(self):
        value = "x" * 9953
        self.assertEqual(bounded_text(value, 9953), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9952)

    def test_boundary_09954(self):
        value = "x" * 9954
        self.assertEqual(bounded_text(value, 9954), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9953)

    def test_boundary_09955(self):
        value = "x" * 9955
        self.assertEqual(bounded_text(value, 9955), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9954)

    def test_boundary_09956(self):
        value = "x" * 9956
        self.assertEqual(bounded_text(value, 9956), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9955)

    def test_boundary_09957(self):
        value = "x" * 9957
        self.assertEqual(bounded_text(value, 9957), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9956)

    def test_boundary_09958(self):
        value = "x" * 9958
        self.assertEqual(bounded_text(value, 9958), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9957)

    def test_boundary_09959(self):
        value = "x" * 9959
        self.assertEqual(bounded_text(value, 9959), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9958)

    def test_boundary_09960(self):
        value = "x" * 9960
        self.assertEqual(bounded_text(value, 9960), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9959)

    def test_boundary_09961(self):
        value = "x" * 9961
        self.assertEqual(bounded_text(value, 9961), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9960)

    def test_boundary_09962(self):
        value = "x" * 9962
        self.assertEqual(bounded_text(value, 9962), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9961)

    def test_boundary_09963(self):
        value = "x" * 9963
        self.assertEqual(bounded_text(value, 9963), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9962)

    def test_boundary_09964(self):
        value = "x" * 9964
        self.assertEqual(bounded_text(value, 9964), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9963)

    def test_boundary_09965(self):
        value = "x" * 9965
        self.assertEqual(bounded_text(value, 9965), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9964)

    def test_boundary_09966(self):
        value = "x" * 9966
        self.assertEqual(bounded_text(value, 9966), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9965)

    def test_boundary_09967(self):
        value = "x" * 9967
        self.assertEqual(bounded_text(value, 9967), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9966)

    def test_boundary_09968(self):
        value = "x" * 9968
        self.assertEqual(bounded_text(value, 9968), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9967)

    def test_boundary_09969(self):
        value = "x" * 9969
        self.assertEqual(bounded_text(value, 9969), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9968)

    def test_boundary_09970(self):
        value = "x" * 9970
        self.assertEqual(bounded_text(value, 9970), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9969)

    def test_boundary_09971(self):
        value = "x" * 9971
        self.assertEqual(bounded_text(value, 9971), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9970)

    def test_boundary_09972(self):
        value = "x" * 9972
        self.assertEqual(bounded_text(value, 9972), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9971)

    def test_boundary_09973(self):
        value = "x" * 9973
        self.assertEqual(bounded_text(value, 9973), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9972)

    def test_boundary_09974(self):
        value = "x" * 9974
        self.assertEqual(bounded_text(value, 9974), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9973)

    def test_boundary_09975(self):
        value = "x" * 9975
        self.assertEqual(bounded_text(value, 9975), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9974)

    def test_boundary_09976(self):
        value = "x" * 9976
        self.assertEqual(bounded_text(value, 9976), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9975)

    def test_boundary_09977(self):
        value = "x" * 9977
        self.assertEqual(bounded_text(value, 9977), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9976)

    def test_boundary_09978(self):
        value = "x" * 9978
        self.assertEqual(bounded_text(value, 9978), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9977)

    def test_boundary_09979(self):
        value = "x" * 9979
        self.assertEqual(bounded_text(value, 9979), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9978)

    def test_boundary_09980(self):
        value = "x" * 9980
        self.assertEqual(bounded_text(value, 9980), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9979)

    def test_boundary_09981(self):
        value = "x" * 9981
        self.assertEqual(bounded_text(value, 9981), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9980)

    def test_boundary_09982(self):
        value = "x" * 9982
        self.assertEqual(bounded_text(value, 9982), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9981)

    def test_boundary_09983(self):
        value = "x" * 9983
        self.assertEqual(bounded_text(value, 9983), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9982)

    def test_boundary_09984(self):
        value = "x" * 9984
        self.assertEqual(bounded_text(value, 9984), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9983)

    def test_boundary_09985(self):
        value = "x" * 9985
        self.assertEqual(bounded_text(value, 9985), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9984)

    def test_boundary_09986(self):
        value = "x" * 9986
        self.assertEqual(bounded_text(value, 9986), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9985)

    def test_boundary_09987(self):
        value = "x" * 9987
        self.assertEqual(bounded_text(value, 9987), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9986)

    def test_boundary_09988(self):
        value = "x" * 9988
        self.assertEqual(bounded_text(value, 9988), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9987)

    def test_boundary_09989(self):
        value = "x" * 9989
        self.assertEqual(bounded_text(value, 9989), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9988)

    def test_boundary_09990(self):
        value = "x" * 9990
        self.assertEqual(bounded_text(value, 9990), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9989)

    def test_boundary_09991(self):
        value = "x" * 9991
        self.assertEqual(bounded_text(value, 9991), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9990)

    def test_boundary_09992(self):
        value = "x" * 9992
        self.assertEqual(bounded_text(value, 9992), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9991)

    def test_boundary_09993(self):
        value = "x" * 9993
        self.assertEqual(bounded_text(value, 9993), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9992)

    def test_boundary_09994(self):
        value = "x" * 9994
        self.assertEqual(bounded_text(value, 9994), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9993)

    def test_boundary_09995(self):
        value = "x" * 9995
        self.assertEqual(bounded_text(value, 9995), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9994)

    def test_boundary_09996(self):
        value = "x" * 9996
        self.assertEqual(bounded_text(value, 9996), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9995)

    def test_boundary_09997(self):
        value = "x" * 9997
        self.assertEqual(bounded_text(value, 9997), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9996)

    def test_boundary_09998(self):
        value = "x" * 9998
        self.assertEqual(bounded_text(value, 9998), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9997)

    def test_boundary_09999(self):
        value = "x" * 9999
        self.assertEqual(bounded_text(value, 9999), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9998)

    def test_boundary_10000(self):
        value = "x" * 10000
        self.assertEqual(bounded_text(value, 10000), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9999)

