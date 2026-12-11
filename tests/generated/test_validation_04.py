"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_01601(self):
        value = "x" * 1601
        self.assertEqual(bounded_text(value, 1601), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1600)

    def test_boundary_01602(self):
        value = "x" * 1602
        self.assertEqual(bounded_text(value, 1602), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1601)

    def test_boundary_01603(self):
        value = "x" * 1603
        self.assertEqual(bounded_text(value, 1603), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1602)

    def test_boundary_01604(self):
        value = "x" * 1604
        self.assertEqual(bounded_text(value, 1604), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1603)

    def test_boundary_01605(self):
        value = "x" * 1605
        self.assertEqual(bounded_text(value, 1605), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1604)

    def test_boundary_01606(self):
        value = "x" * 1606
        self.assertEqual(bounded_text(value, 1606), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1605)

    def test_boundary_01607(self):
        value = "x" * 1607
        self.assertEqual(bounded_text(value, 1607), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1606)

    def test_boundary_01608(self):
        value = "x" * 1608
        self.assertEqual(bounded_text(value, 1608), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1607)

    def test_boundary_01609(self):
        value = "x" * 1609
        self.assertEqual(bounded_text(value, 1609), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1608)

    def test_boundary_01610(self):
        value = "x" * 1610
        self.assertEqual(bounded_text(value, 1610), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1609)

    def test_boundary_01611(self):
        value = "x" * 1611
        self.assertEqual(bounded_text(value, 1611), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1610)

    def test_boundary_01612(self):
        value = "x" * 1612
        self.assertEqual(bounded_text(value, 1612), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1611)

    def test_boundary_01613(self):
        value = "x" * 1613
        self.assertEqual(bounded_text(value, 1613), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1612)

    def test_boundary_01614(self):
        value = "x" * 1614
        self.assertEqual(bounded_text(value, 1614), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1613)

    def test_boundary_01615(self):
        value = "x" * 1615
        self.assertEqual(bounded_text(value, 1615), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1614)

    def test_boundary_01616(self):
        value = "x" * 1616
        self.assertEqual(bounded_text(value, 1616), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1615)

    def test_boundary_01617(self):
        value = "x" * 1617
        self.assertEqual(bounded_text(value, 1617), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1616)

    def test_boundary_01618(self):
        value = "x" * 1618
        self.assertEqual(bounded_text(value, 1618), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1617)

    def test_boundary_01619(self):
        value = "x" * 1619
        self.assertEqual(bounded_text(value, 1619), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1618)

    def test_boundary_01620(self):
        value = "x" * 1620
        self.assertEqual(bounded_text(value, 1620), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1619)

    def test_boundary_01621(self):
        value = "x" * 1621
        self.assertEqual(bounded_text(value, 1621), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1620)

    def test_boundary_01622(self):
        value = "x" * 1622
        self.assertEqual(bounded_text(value, 1622), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1621)

    def test_boundary_01623(self):
        value = "x" * 1623
        self.assertEqual(bounded_text(value, 1623), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1622)

    def test_boundary_01624(self):
        value = "x" * 1624
        self.assertEqual(bounded_text(value, 1624), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1623)

    def test_boundary_01625(self):
        value = "x" * 1625
        self.assertEqual(bounded_text(value, 1625), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1624)

    def test_boundary_01626(self):
        value = "x" * 1626
        self.assertEqual(bounded_text(value, 1626), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1625)

    def test_boundary_01627(self):
        value = "x" * 1627
        self.assertEqual(bounded_text(value, 1627), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1626)

    def test_boundary_01628(self):
        value = "x" * 1628
        self.assertEqual(bounded_text(value, 1628), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1627)

    def test_boundary_01629(self):
        value = "x" * 1629
        self.assertEqual(bounded_text(value, 1629), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1628)

    def test_boundary_01630(self):
        value = "x" * 1630
        self.assertEqual(bounded_text(value, 1630), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1629)

    def test_boundary_01631(self):
        value = "x" * 1631
        self.assertEqual(bounded_text(value, 1631), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1630)

    def test_boundary_01632(self):
        value = "x" * 1632
        self.assertEqual(bounded_text(value, 1632), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1631)

    def test_boundary_01633(self):
        value = "x" * 1633
        self.assertEqual(bounded_text(value, 1633), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1632)

    def test_boundary_01634(self):
        value = "x" * 1634
        self.assertEqual(bounded_text(value, 1634), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1633)

    def test_boundary_01635(self):
        value = "x" * 1635
        self.assertEqual(bounded_text(value, 1635), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1634)

    def test_boundary_01636(self):
        value = "x" * 1636
        self.assertEqual(bounded_text(value, 1636), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1635)

    def test_boundary_01637(self):
        value = "x" * 1637
        self.assertEqual(bounded_text(value, 1637), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1636)

    def test_boundary_01638(self):
        value = "x" * 1638
        self.assertEqual(bounded_text(value, 1638), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1637)

    def test_boundary_01639(self):
        value = "x" * 1639
        self.assertEqual(bounded_text(value, 1639), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1638)

    def test_boundary_01640(self):
        value = "x" * 1640
        self.assertEqual(bounded_text(value, 1640), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1639)

    def test_boundary_01641(self):
        value = "x" * 1641
        self.assertEqual(bounded_text(value, 1641), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1640)

    def test_boundary_01642(self):
        value = "x" * 1642
        self.assertEqual(bounded_text(value, 1642), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1641)

    def test_boundary_01643(self):
        value = "x" * 1643
        self.assertEqual(bounded_text(value, 1643), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1642)

    def test_boundary_01644(self):
        value = "x" * 1644
        self.assertEqual(bounded_text(value, 1644), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1643)

    def test_boundary_01645(self):
        value = "x" * 1645
        self.assertEqual(bounded_text(value, 1645), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1644)

    def test_boundary_01646(self):
        value = "x" * 1646
        self.assertEqual(bounded_text(value, 1646), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1645)

    def test_boundary_01647(self):
        value = "x" * 1647
        self.assertEqual(bounded_text(value, 1647), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1646)

    def test_boundary_01648(self):
        value = "x" * 1648
        self.assertEqual(bounded_text(value, 1648), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1647)

    def test_boundary_01649(self):
        value = "x" * 1649
        self.assertEqual(bounded_text(value, 1649), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1648)

    def test_boundary_01650(self):
        value = "x" * 1650
        self.assertEqual(bounded_text(value, 1650), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1649)

    def test_boundary_01651(self):
        value = "x" * 1651
        self.assertEqual(bounded_text(value, 1651), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1650)

    def test_boundary_01652(self):
        value = "x" * 1652
        self.assertEqual(bounded_text(value, 1652), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1651)

    def test_boundary_01653(self):
        value = "x" * 1653
        self.assertEqual(bounded_text(value, 1653), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1652)

    def test_boundary_01654(self):
        value = "x" * 1654
        self.assertEqual(bounded_text(value, 1654), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1653)

    def test_boundary_01655(self):
        value = "x" * 1655
        self.assertEqual(bounded_text(value, 1655), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1654)

    def test_boundary_01656(self):
        value = "x" * 1656
        self.assertEqual(bounded_text(value, 1656), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1655)

    def test_boundary_01657(self):
        value = "x" * 1657
        self.assertEqual(bounded_text(value, 1657), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1656)

    def test_boundary_01658(self):
        value = "x" * 1658
        self.assertEqual(bounded_text(value, 1658), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1657)

    def test_boundary_01659(self):
        value = "x" * 1659
        self.assertEqual(bounded_text(value, 1659), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1658)

    def test_boundary_01660(self):
        value = "x" * 1660
        self.assertEqual(bounded_text(value, 1660), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1659)

    def test_boundary_01661(self):
        value = "x" * 1661
        self.assertEqual(bounded_text(value, 1661), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1660)

    def test_boundary_01662(self):
        value = "x" * 1662
        self.assertEqual(bounded_text(value, 1662), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1661)

    def test_boundary_01663(self):
        value = "x" * 1663
        self.assertEqual(bounded_text(value, 1663), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1662)

    def test_boundary_01664(self):
        value = "x" * 1664
        self.assertEqual(bounded_text(value, 1664), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1663)

    def test_boundary_01665(self):
        value = "x" * 1665
        self.assertEqual(bounded_text(value, 1665), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1664)

    def test_boundary_01666(self):
        value = "x" * 1666
        self.assertEqual(bounded_text(value, 1666), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1665)

    def test_boundary_01667(self):
        value = "x" * 1667
        self.assertEqual(bounded_text(value, 1667), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1666)

    def test_boundary_01668(self):
        value = "x" * 1668
        self.assertEqual(bounded_text(value, 1668), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1667)

    def test_boundary_01669(self):
        value = "x" * 1669
        self.assertEqual(bounded_text(value, 1669), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1668)

    def test_boundary_01670(self):
        value = "x" * 1670
        self.assertEqual(bounded_text(value, 1670), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1669)

    def test_boundary_01671(self):
        value = "x" * 1671
        self.assertEqual(bounded_text(value, 1671), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1670)

    def test_boundary_01672(self):
        value = "x" * 1672
        self.assertEqual(bounded_text(value, 1672), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1671)

    def test_boundary_01673(self):
        value = "x" * 1673
        self.assertEqual(bounded_text(value, 1673), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1672)

    def test_boundary_01674(self):
        value = "x" * 1674
        self.assertEqual(bounded_text(value, 1674), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1673)

    def test_boundary_01675(self):
        value = "x" * 1675
        self.assertEqual(bounded_text(value, 1675), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1674)

    def test_boundary_01676(self):
        value = "x" * 1676
        self.assertEqual(bounded_text(value, 1676), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1675)

    def test_boundary_01677(self):
        value = "x" * 1677
        self.assertEqual(bounded_text(value, 1677), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1676)

    def test_boundary_01678(self):
        value = "x" * 1678
        self.assertEqual(bounded_text(value, 1678), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1677)

    def test_boundary_01679(self):
        value = "x" * 1679
        self.assertEqual(bounded_text(value, 1679), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1678)

    def test_boundary_01680(self):
        value = "x" * 1680
        self.assertEqual(bounded_text(value, 1680), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1679)

    def test_boundary_01681(self):
        value = "x" * 1681
        self.assertEqual(bounded_text(value, 1681), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1680)

    def test_boundary_01682(self):
        value = "x" * 1682
        self.assertEqual(bounded_text(value, 1682), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1681)

    def test_boundary_01683(self):
        value = "x" * 1683
        self.assertEqual(bounded_text(value, 1683), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1682)

    def test_boundary_01684(self):
        value = "x" * 1684
        self.assertEqual(bounded_text(value, 1684), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1683)

    def test_boundary_01685(self):
        value = "x" * 1685
        self.assertEqual(bounded_text(value, 1685), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1684)

    def test_boundary_01686(self):
        value = "x" * 1686
        self.assertEqual(bounded_text(value, 1686), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1685)

    def test_boundary_01687(self):
        value = "x" * 1687
        self.assertEqual(bounded_text(value, 1687), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1686)

    def test_boundary_01688(self):
        value = "x" * 1688
        self.assertEqual(bounded_text(value, 1688), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1687)

    def test_boundary_01689(self):
        value = "x" * 1689
        self.assertEqual(bounded_text(value, 1689), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1688)

    def test_boundary_01690(self):
        value = "x" * 1690
        self.assertEqual(bounded_text(value, 1690), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1689)

    def test_boundary_01691(self):
        value = "x" * 1691
        self.assertEqual(bounded_text(value, 1691), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1690)

    def test_boundary_01692(self):
        value = "x" * 1692
        self.assertEqual(bounded_text(value, 1692), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1691)

    def test_boundary_01693(self):
        value = "x" * 1693
        self.assertEqual(bounded_text(value, 1693), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1692)

    def test_boundary_01694(self):
        value = "x" * 1694
        self.assertEqual(bounded_text(value, 1694), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1693)

    def test_boundary_01695(self):
        value = "x" * 1695
        self.assertEqual(bounded_text(value, 1695), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1694)

    def test_boundary_01696(self):
        value = "x" * 1696
        self.assertEqual(bounded_text(value, 1696), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1695)

    def test_boundary_01697(self):
        value = "x" * 1697
        self.assertEqual(bounded_text(value, 1697), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1696)

    def test_boundary_01698(self):
        value = "x" * 1698
        self.assertEqual(bounded_text(value, 1698), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1697)

    def test_boundary_01699(self):
        value = "x" * 1699
        self.assertEqual(bounded_text(value, 1699), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1698)

    def test_boundary_01700(self):
        value = "x" * 1700
        self.assertEqual(bounded_text(value, 1700), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1699)

    def test_boundary_01701(self):
        value = "x" * 1701
        self.assertEqual(bounded_text(value, 1701), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1700)

    def test_boundary_01702(self):
        value = "x" * 1702
        self.assertEqual(bounded_text(value, 1702), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1701)

    def test_boundary_01703(self):
        value = "x" * 1703
        self.assertEqual(bounded_text(value, 1703), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1702)

    def test_boundary_01704(self):
        value = "x" * 1704
        self.assertEqual(bounded_text(value, 1704), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1703)

    def test_boundary_01705(self):
        value = "x" * 1705
        self.assertEqual(bounded_text(value, 1705), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1704)

    def test_boundary_01706(self):
        value = "x" * 1706
        self.assertEqual(bounded_text(value, 1706), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1705)

    def test_boundary_01707(self):
        value = "x" * 1707
        self.assertEqual(bounded_text(value, 1707), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1706)

    def test_boundary_01708(self):
        value = "x" * 1708
        self.assertEqual(bounded_text(value, 1708), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1707)

    def test_boundary_01709(self):
        value = "x" * 1709
        self.assertEqual(bounded_text(value, 1709), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1708)

    def test_boundary_01710(self):
        value = "x" * 1710
        self.assertEqual(bounded_text(value, 1710), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1709)

    def test_boundary_01711(self):
        value = "x" * 1711
        self.assertEqual(bounded_text(value, 1711), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1710)

    def test_boundary_01712(self):
        value = "x" * 1712
        self.assertEqual(bounded_text(value, 1712), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1711)

    def test_boundary_01713(self):
        value = "x" * 1713
        self.assertEqual(bounded_text(value, 1713), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1712)

    def test_boundary_01714(self):
        value = "x" * 1714
        self.assertEqual(bounded_text(value, 1714), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1713)

    def test_boundary_01715(self):
        value = "x" * 1715
        self.assertEqual(bounded_text(value, 1715), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1714)

    def test_boundary_01716(self):
        value = "x" * 1716
        self.assertEqual(bounded_text(value, 1716), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1715)

    def test_boundary_01717(self):
        value = "x" * 1717
        self.assertEqual(bounded_text(value, 1717), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1716)

    def test_boundary_01718(self):
        value = "x" * 1718
        self.assertEqual(bounded_text(value, 1718), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1717)

    def test_boundary_01719(self):
        value = "x" * 1719
        self.assertEqual(bounded_text(value, 1719), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1718)

    def test_boundary_01720(self):
        value = "x" * 1720
        self.assertEqual(bounded_text(value, 1720), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1719)

    def test_boundary_01721(self):
        value = "x" * 1721
        self.assertEqual(bounded_text(value, 1721), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1720)

    def test_boundary_01722(self):
        value = "x" * 1722
        self.assertEqual(bounded_text(value, 1722), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1721)

    def test_boundary_01723(self):
        value = "x" * 1723
        self.assertEqual(bounded_text(value, 1723), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1722)

    def test_boundary_01724(self):
        value = "x" * 1724
        self.assertEqual(bounded_text(value, 1724), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1723)

    def test_boundary_01725(self):
        value = "x" * 1725
        self.assertEqual(bounded_text(value, 1725), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1724)

    def test_boundary_01726(self):
        value = "x" * 1726
        self.assertEqual(bounded_text(value, 1726), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1725)

    def test_boundary_01727(self):
        value = "x" * 1727
        self.assertEqual(bounded_text(value, 1727), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1726)

    def test_boundary_01728(self):
        value = "x" * 1728
        self.assertEqual(bounded_text(value, 1728), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1727)

    def test_boundary_01729(self):
        value = "x" * 1729
        self.assertEqual(bounded_text(value, 1729), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1728)

    def test_boundary_01730(self):
        value = "x" * 1730
        self.assertEqual(bounded_text(value, 1730), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1729)

    def test_boundary_01731(self):
        value = "x" * 1731
        self.assertEqual(bounded_text(value, 1731), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1730)

    def test_boundary_01732(self):
        value = "x" * 1732
        self.assertEqual(bounded_text(value, 1732), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1731)

    def test_boundary_01733(self):
        value = "x" * 1733
        self.assertEqual(bounded_text(value, 1733), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1732)

    def test_boundary_01734(self):
        value = "x" * 1734
        self.assertEqual(bounded_text(value, 1734), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1733)

    def test_boundary_01735(self):
        value = "x" * 1735
        self.assertEqual(bounded_text(value, 1735), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1734)

    def test_boundary_01736(self):
        value = "x" * 1736
        self.assertEqual(bounded_text(value, 1736), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1735)

    def test_boundary_01737(self):
        value = "x" * 1737
        self.assertEqual(bounded_text(value, 1737), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1736)

    def test_boundary_01738(self):
        value = "x" * 1738
        self.assertEqual(bounded_text(value, 1738), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1737)

    def test_boundary_01739(self):
        value = "x" * 1739
        self.assertEqual(bounded_text(value, 1739), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1738)

    def test_boundary_01740(self):
        value = "x" * 1740
        self.assertEqual(bounded_text(value, 1740), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1739)

    def test_boundary_01741(self):
        value = "x" * 1741
        self.assertEqual(bounded_text(value, 1741), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1740)

    def test_boundary_01742(self):
        value = "x" * 1742
        self.assertEqual(bounded_text(value, 1742), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1741)

    def test_boundary_01743(self):
        value = "x" * 1743
        self.assertEqual(bounded_text(value, 1743), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1742)

    def test_boundary_01744(self):
        value = "x" * 1744
        self.assertEqual(bounded_text(value, 1744), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1743)

    def test_boundary_01745(self):
        value = "x" * 1745
        self.assertEqual(bounded_text(value, 1745), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1744)

    def test_boundary_01746(self):
        value = "x" * 1746
        self.assertEqual(bounded_text(value, 1746), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1745)

    def test_boundary_01747(self):
        value = "x" * 1747
        self.assertEqual(bounded_text(value, 1747), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1746)

    def test_boundary_01748(self):
        value = "x" * 1748
        self.assertEqual(bounded_text(value, 1748), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1747)

    def test_boundary_01749(self):
        value = "x" * 1749
        self.assertEqual(bounded_text(value, 1749), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1748)

    def test_boundary_01750(self):
        value = "x" * 1750
        self.assertEqual(bounded_text(value, 1750), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1749)

    def test_boundary_01751(self):
        value = "x" * 1751
        self.assertEqual(bounded_text(value, 1751), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1750)

    def test_boundary_01752(self):
        value = "x" * 1752
        self.assertEqual(bounded_text(value, 1752), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1751)

    def test_boundary_01753(self):
        value = "x" * 1753
        self.assertEqual(bounded_text(value, 1753), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1752)

    def test_boundary_01754(self):
        value = "x" * 1754
        self.assertEqual(bounded_text(value, 1754), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1753)

    def test_boundary_01755(self):
        value = "x" * 1755
        self.assertEqual(bounded_text(value, 1755), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1754)

    def test_boundary_01756(self):
        value = "x" * 1756
        self.assertEqual(bounded_text(value, 1756), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1755)

    def test_boundary_01757(self):
        value = "x" * 1757
        self.assertEqual(bounded_text(value, 1757), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1756)

    def test_boundary_01758(self):
        value = "x" * 1758
        self.assertEqual(bounded_text(value, 1758), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1757)

    def test_boundary_01759(self):
        value = "x" * 1759
        self.assertEqual(bounded_text(value, 1759), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1758)

    def test_boundary_01760(self):
        value = "x" * 1760
        self.assertEqual(bounded_text(value, 1760), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1759)

    def test_boundary_01761(self):
        value = "x" * 1761
        self.assertEqual(bounded_text(value, 1761), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1760)

    def test_boundary_01762(self):
        value = "x" * 1762
        self.assertEqual(bounded_text(value, 1762), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1761)

    def test_boundary_01763(self):
        value = "x" * 1763
        self.assertEqual(bounded_text(value, 1763), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1762)

    def test_boundary_01764(self):
        value = "x" * 1764
        self.assertEqual(bounded_text(value, 1764), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1763)

    def test_boundary_01765(self):
        value = "x" * 1765
        self.assertEqual(bounded_text(value, 1765), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1764)

    def test_boundary_01766(self):
        value = "x" * 1766
        self.assertEqual(bounded_text(value, 1766), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1765)

    def test_boundary_01767(self):
        value = "x" * 1767
        self.assertEqual(bounded_text(value, 1767), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1766)

    def test_boundary_01768(self):
        value = "x" * 1768
        self.assertEqual(bounded_text(value, 1768), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1767)

    def test_boundary_01769(self):
        value = "x" * 1769
        self.assertEqual(bounded_text(value, 1769), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1768)

    def test_boundary_01770(self):
        value = "x" * 1770
        self.assertEqual(bounded_text(value, 1770), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1769)

    def test_boundary_01771(self):
        value = "x" * 1771
        self.assertEqual(bounded_text(value, 1771), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1770)

    def test_boundary_01772(self):
        value = "x" * 1772
        self.assertEqual(bounded_text(value, 1772), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1771)

    def test_boundary_01773(self):
        value = "x" * 1773
        self.assertEqual(bounded_text(value, 1773), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1772)

    def test_boundary_01774(self):
        value = "x" * 1774
        self.assertEqual(bounded_text(value, 1774), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1773)

    def test_boundary_01775(self):
        value = "x" * 1775
        self.assertEqual(bounded_text(value, 1775), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1774)

    def test_boundary_01776(self):
        value = "x" * 1776
        self.assertEqual(bounded_text(value, 1776), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1775)

    def test_boundary_01777(self):
        value = "x" * 1777
        self.assertEqual(bounded_text(value, 1777), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1776)

    def test_boundary_01778(self):
        value = "x" * 1778
        self.assertEqual(bounded_text(value, 1778), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1777)

    def test_boundary_01779(self):
        value = "x" * 1779
        self.assertEqual(bounded_text(value, 1779), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1778)

    def test_boundary_01780(self):
        value = "x" * 1780
        self.assertEqual(bounded_text(value, 1780), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1779)

    def test_boundary_01781(self):
        value = "x" * 1781
        self.assertEqual(bounded_text(value, 1781), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1780)

    def test_boundary_01782(self):
        value = "x" * 1782
        self.assertEqual(bounded_text(value, 1782), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1781)

    def test_boundary_01783(self):
        value = "x" * 1783
        self.assertEqual(bounded_text(value, 1783), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1782)

    def test_boundary_01784(self):
        value = "x" * 1784
        self.assertEqual(bounded_text(value, 1784), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1783)

    def test_boundary_01785(self):
        value = "x" * 1785
        self.assertEqual(bounded_text(value, 1785), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1784)

    def test_boundary_01786(self):
        value = "x" * 1786
        self.assertEqual(bounded_text(value, 1786), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1785)

    def test_boundary_01787(self):
        value = "x" * 1787
        self.assertEqual(bounded_text(value, 1787), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1786)

    def test_boundary_01788(self):
        value = "x" * 1788
        self.assertEqual(bounded_text(value, 1788), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1787)

    def test_boundary_01789(self):
        value = "x" * 1789
        self.assertEqual(bounded_text(value, 1789), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1788)

    def test_boundary_01790(self):
        value = "x" * 1790
        self.assertEqual(bounded_text(value, 1790), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1789)

    def test_boundary_01791(self):
        value = "x" * 1791
        self.assertEqual(bounded_text(value, 1791), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1790)

    def test_boundary_01792(self):
        value = "x" * 1792
        self.assertEqual(bounded_text(value, 1792), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1791)

    def test_boundary_01793(self):
        value = "x" * 1793
        self.assertEqual(bounded_text(value, 1793), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1792)

    def test_boundary_01794(self):
        value = "x" * 1794
        self.assertEqual(bounded_text(value, 1794), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1793)

    def test_boundary_01795(self):
        value = "x" * 1795
        self.assertEqual(bounded_text(value, 1795), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1794)

    def test_boundary_01796(self):
        value = "x" * 1796
        self.assertEqual(bounded_text(value, 1796), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1795)

    def test_boundary_01797(self):
        value = "x" * 1797
        self.assertEqual(bounded_text(value, 1797), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1796)

    def test_boundary_01798(self):
        value = "x" * 1798
        self.assertEqual(bounded_text(value, 1798), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1797)

    def test_boundary_01799(self):
        value = "x" * 1799
        self.assertEqual(bounded_text(value, 1799), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1798)

    def test_boundary_01800(self):
        value = "x" * 1800
        self.assertEqual(bounded_text(value, 1800), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1799)

    def test_boundary_01801(self):
        value = "x" * 1801
        self.assertEqual(bounded_text(value, 1801), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1800)

    def test_boundary_01802(self):
        value = "x" * 1802
        self.assertEqual(bounded_text(value, 1802), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1801)

    def test_boundary_01803(self):
        value = "x" * 1803
        self.assertEqual(bounded_text(value, 1803), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1802)

    def test_boundary_01804(self):
        value = "x" * 1804
        self.assertEqual(bounded_text(value, 1804), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1803)

    def test_boundary_01805(self):
        value = "x" * 1805
        self.assertEqual(bounded_text(value, 1805), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1804)

    def test_boundary_01806(self):
        value = "x" * 1806
        self.assertEqual(bounded_text(value, 1806), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1805)

    def test_boundary_01807(self):
        value = "x" * 1807
        self.assertEqual(bounded_text(value, 1807), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1806)

    def test_boundary_01808(self):
        value = "x" * 1808
        self.assertEqual(bounded_text(value, 1808), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1807)

    def test_boundary_01809(self):
        value = "x" * 1809
        self.assertEqual(bounded_text(value, 1809), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1808)

    def test_boundary_01810(self):
        value = "x" * 1810
        self.assertEqual(bounded_text(value, 1810), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1809)

    def test_boundary_01811(self):
        value = "x" * 1811
        self.assertEqual(bounded_text(value, 1811), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1810)

    def test_boundary_01812(self):
        value = "x" * 1812
        self.assertEqual(bounded_text(value, 1812), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1811)

    def test_boundary_01813(self):
        value = "x" * 1813
        self.assertEqual(bounded_text(value, 1813), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1812)

    def test_boundary_01814(self):
        value = "x" * 1814
        self.assertEqual(bounded_text(value, 1814), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1813)

    def test_boundary_01815(self):
        value = "x" * 1815
        self.assertEqual(bounded_text(value, 1815), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1814)

    def test_boundary_01816(self):
        value = "x" * 1816
        self.assertEqual(bounded_text(value, 1816), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1815)

    def test_boundary_01817(self):
        value = "x" * 1817
        self.assertEqual(bounded_text(value, 1817), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1816)

    def test_boundary_01818(self):
        value = "x" * 1818
        self.assertEqual(bounded_text(value, 1818), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1817)

    def test_boundary_01819(self):
        value = "x" * 1819
        self.assertEqual(bounded_text(value, 1819), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1818)

    def test_boundary_01820(self):
        value = "x" * 1820
        self.assertEqual(bounded_text(value, 1820), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1819)

    def test_boundary_01821(self):
        value = "x" * 1821
        self.assertEqual(bounded_text(value, 1821), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1820)

    def test_boundary_01822(self):
        value = "x" * 1822
        self.assertEqual(bounded_text(value, 1822), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1821)

    def test_boundary_01823(self):
        value = "x" * 1823
        self.assertEqual(bounded_text(value, 1823), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1822)

    def test_boundary_01824(self):
        value = "x" * 1824
        self.assertEqual(bounded_text(value, 1824), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1823)

    def test_boundary_01825(self):
        value = "x" * 1825
        self.assertEqual(bounded_text(value, 1825), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1824)

    def test_boundary_01826(self):
        value = "x" * 1826
        self.assertEqual(bounded_text(value, 1826), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1825)

    def test_boundary_01827(self):
        value = "x" * 1827
        self.assertEqual(bounded_text(value, 1827), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1826)

    def test_boundary_01828(self):
        value = "x" * 1828
        self.assertEqual(bounded_text(value, 1828), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1827)

    def test_boundary_01829(self):
        value = "x" * 1829
        self.assertEqual(bounded_text(value, 1829), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1828)

    def test_boundary_01830(self):
        value = "x" * 1830
        self.assertEqual(bounded_text(value, 1830), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1829)

    def test_boundary_01831(self):
        value = "x" * 1831
        self.assertEqual(bounded_text(value, 1831), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1830)

    def test_boundary_01832(self):
        value = "x" * 1832
        self.assertEqual(bounded_text(value, 1832), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1831)

    def test_boundary_01833(self):
        value = "x" * 1833
        self.assertEqual(bounded_text(value, 1833), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1832)

    def test_boundary_01834(self):
        value = "x" * 1834
        self.assertEqual(bounded_text(value, 1834), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1833)

    def test_boundary_01835(self):
        value = "x" * 1835
        self.assertEqual(bounded_text(value, 1835), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1834)

    def test_boundary_01836(self):
        value = "x" * 1836
        self.assertEqual(bounded_text(value, 1836), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1835)

    def test_boundary_01837(self):
        value = "x" * 1837
        self.assertEqual(bounded_text(value, 1837), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1836)

    def test_boundary_01838(self):
        value = "x" * 1838
        self.assertEqual(bounded_text(value, 1838), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1837)

    def test_boundary_01839(self):
        value = "x" * 1839
        self.assertEqual(bounded_text(value, 1839), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1838)

    def test_boundary_01840(self):
        value = "x" * 1840
        self.assertEqual(bounded_text(value, 1840), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1839)

    def test_boundary_01841(self):
        value = "x" * 1841
        self.assertEqual(bounded_text(value, 1841), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1840)

    def test_boundary_01842(self):
        value = "x" * 1842
        self.assertEqual(bounded_text(value, 1842), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1841)

    def test_boundary_01843(self):
        value = "x" * 1843
        self.assertEqual(bounded_text(value, 1843), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1842)

    def test_boundary_01844(self):
        value = "x" * 1844
        self.assertEqual(bounded_text(value, 1844), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1843)

    def test_boundary_01845(self):
        value = "x" * 1845
        self.assertEqual(bounded_text(value, 1845), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1844)

    def test_boundary_01846(self):
        value = "x" * 1846
        self.assertEqual(bounded_text(value, 1846), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1845)

    def test_boundary_01847(self):
        value = "x" * 1847
        self.assertEqual(bounded_text(value, 1847), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1846)

    def test_boundary_01848(self):
        value = "x" * 1848
        self.assertEqual(bounded_text(value, 1848), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1847)

    def test_boundary_01849(self):
        value = "x" * 1849
        self.assertEqual(bounded_text(value, 1849), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1848)

    def test_boundary_01850(self):
        value = "x" * 1850
        self.assertEqual(bounded_text(value, 1850), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1849)

    def test_boundary_01851(self):
        value = "x" * 1851
        self.assertEqual(bounded_text(value, 1851), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1850)

    def test_boundary_01852(self):
        value = "x" * 1852
        self.assertEqual(bounded_text(value, 1852), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1851)

    def test_boundary_01853(self):
        value = "x" * 1853
        self.assertEqual(bounded_text(value, 1853), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1852)

    def test_boundary_01854(self):
        value = "x" * 1854
        self.assertEqual(bounded_text(value, 1854), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1853)

    def test_boundary_01855(self):
        value = "x" * 1855
        self.assertEqual(bounded_text(value, 1855), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1854)

    def test_boundary_01856(self):
        value = "x" * 1856
        self.assertEqual(bounded_text(value, 1856), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1855)

    def test_boundary_01857(self):
        value = "x" * 1857
        self.assertEqual(bounded_text(value, 1857), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1856)

    def test_boundary_01858(self):
        value = "x" * 1858
        self.assertEqual(bounded_text(value, 1858), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1857)

    def test_boundary_01859(self):
        value = "x" * 1859
        self.assertEqual(bounded_text(value, 1859), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1858)

    def test_boundary_01860(self):
        value = "x" * 1860
        self.assertEqual(bounded_text(value, 1860), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1859)

    def test_boundary_01861(self):
        value = "x" * 1861
        self.assertEqual(bounded_text(value, 1861), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1860)

    def test_boundary_01862(self):
        value = "x" * 1862
        self.assertEqual(bounded_text(value, 1862), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1861)

    def test_boundary_01863(self):
        value = "x" * 1863
        self.assertEqual(bounded_text(value, 1863), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1862)

    def test_boundary_01864(self):
        value = "x" * 1864
        self.assertEqual(bounded_text(value, 1864), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1863)

    def test_boundary_01865(self):
        value = "x" * 1865
        self.assertEqual(bounded_text(value, 1865), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1864)

    def test_boundary_01866(self):
        value = "x" * 1866
        self.assertEqual(bounded_text(value, 1866), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1865)

    def test_boundary_01867(self):
        value = "x" * 1867
        self.assertEqual(bounded_text(value, 1867), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1866)

    def test_boundary_01868(self):
        value = "x" * 1868
        self.assertEqual(bounded_text(value, 1868), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1867)

    def test_boundary_01869(self):
        value = "x" * 1869
        self.assertEqual(bounded_text(value, 1869), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1868)

    def test_boundary_01870(self):
        value = "x" * 1870
        self.assertEqual(bounded_text(value, 1870), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1869)

    def test_boundary_01871(self):
        value = "x" * 1871
        self.assertEqual(bounded_text(value, 1871), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1870)

    def test_boundary_01872(self):
        value = "x" * 1872
        self.assertEqual(bounded_text(value, 1872), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1871)

    def test_boundary_01873(self):
        value = "x" * 1873
        self.assertEqual(bounded_text(value, 1873), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1872)

    def test_boundary_01874(self):
        value = "x" * 1874
        self.assertEqual(bounded_text(value, 1874), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1873)

    def test_boundary_01875(self):
        value = "x" * 1875
        self.assertEqual(bounded_text(value, 1875), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1874)

    def test_boundary_01876(self):
        value = "x" * 1876
        self.assertEqual(bounded_text(value, 1876), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1875)

    def test_boundary_01877(self):
        value = "x" * 1877
        self.assertEqual(bounded_text(value, 1877), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1876)

    def test_boundary_01878(self):
        value = "x" * 1878
        self.assertEqual(bounded_text(value, 1878), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1877)

    def test_boundary_01879(self):
        value = "x" * 1879
        self.assertEqual(bounded_text(value, 1879), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1878)

    def test_boundary_01880(self):
        value = "x" * 1880
        self.assertEqual(bounded_text(value, 1880), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1879)

    def test_boundary_01881(self):
        value = "x" * 1881
        self.assertEqual(bounded_text(value, 1881), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1880)

    def test_boundary_01882(self):
        value = "x" * 1882
        self.assertEqual(bounded_text(value, 1882), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1881)

    def test_boundary_01883(self):
        value = "x" * 1883
        self.assertEqual(bounded_text(value, 1883), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1882)

    def test_boundary_01884(self):
        value = "x" * 1884
        self.assertEqual(bounded_text(value, 1884), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1883)

    def test_boundary_01885(self):
        value = "x" * 1885
        self.assertEqual(bounded_text(value, 1885), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1884)

    def test_boundary_01886(self):
        value = "x" * 1886
        self.assertEqual(bounded_text(value, 1886), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1885)

    def test_boundary_01887(self):
        value = "x" * 1887
        self.assertEqual(bounded_text(value, 1887), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1886)

    def test_boundary_01888(self):
        value = "x" * 1888
        self.assertEqual(bounded_text(value, 1888), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1887)

    def test_boundary_01889(self):
        value = "x" * 1889
        self.assertEqual(bounded_text(value, 1889), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1888)

    def test_boundary_01890(self):
        value = "x" * 1890
        self.assertEqual(bounded_text(value, 1890), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1889)

    def test_boundary_01891(self):
        value = "x" * 1891
        self.assertEqual(bounded_text(value, 1891), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1890)

    def test_boundary_01892(self):
        value = "x" * 1892
        self.assertEqual(bounded_text(value, 1892), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1891)

    def test_boundary_01893(self):
        value = "x" * 1893
        self.assertEqual(bounded_text(value, 1893), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1892)

    def test_boundary_01894(self):
        value = "x" * 1894
        self.assertEqual(bounded_text(value, 1894), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1893)

    def test_boundary_01895(self):
        value = "x" * 1895
        self.assertEqual(bounded_text(value, 1895), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1894)

    def test_boundary_01896(self):
        value = "x" * 1896
        self.assertEqual(bounded_text(value, 1896), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1895)

    def test_boundary_01897(self):
        value = "x" * 1897
        self.assertEqual(bounded_text(value, 1897), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1896)

    def test_boundary_01898(self):
        value = "x" * 1898
        self.assertEqual(bounded_text(value, 1898), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1897)

    def test_boundary_01899(self):
        value = "x" * 1899
        self.assertEqual(bounded_text(value, 1899), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1898)

    def test_boundary_01900(self):
        value = "x" * 1900
        self.assertEqual(bounded_text(value, 1900), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1899)

    def test_boundary_01901(self):
        value = "x" * 1901
        self.assertEqual(bounded_text(value, 1901), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1900)

    def test_boundary_01902(self):
        value = "x" * 1902
        self.assertEqual(bounded_text(value, 1902), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1901)

    def test_boundary_01903(self):
        value = "x" * 1903
        self.assertEqual(bounded_text(value, 1903), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1902)

    def test_boundary_01904(self):
        value = "x" * 1904
        self.assertEqual(bounded_text(value, 1904), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1903)

    def test_boundary_01905(self):
        value = "x" * 1905
        self.assertEqual(bounded_text(value, 1905), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1904)

    def test_boundary_01906(self):
        value = "x" * 1906
        self.assertEqual(bounded_text(value, 1906), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1905)

    def test_boundary_01907(self):
        value = "x" * 1907
        self.assertEqual(bounded_text(value, 1907), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1906)

    def test_boundary_01908(self):
        value = "x" * 1908
        self.assertEqual(bounded_text(value, 1908), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1907)

    def test_boundary_01909(self):
        value = "x" * 1909
        self.assertEqual(bounded_text(value, 1909), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1908)

    def test_boundary_01910(self):
        value = "x" * 1910
        self.assertEqual(bounded_text(value, 1910), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1909)

    def test_boundary_01911(self):
        value = "x" * 1911
        self.assertEqual(bounded_text(value, 1911), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1910)

    def test_boundary_01912(self):
        value = "x" * 1912
        self.assertEqual(bounded_text(value, 1912), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1911)

    def test_boundary_01913(self):
        value = "x" * 1913
        self.assertEqual(bounded_text(value, 1913), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1912)

    def test_boundary_01914(self):
        value = "x" * 1914
        self.assertEqual(bounded_text(value, 1914), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1913)

    def test_boundary_01915(self):
        value = "x" * 1915
        self.assertEqual(bounded_text(value, 1915), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1914)

    def test_boundary_01916(self):
        value = "x" * 1916
        self.assertEqual(bounded_text(value, 1916), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1915)

    def test_boundary_01917(self):
        value = "x" * 1917
        self.assertEqual(bounded_text(value, 1917), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1916)

    def test_boundary_01918(self):
        value = "x" * 1918
        self.assertEqual(bounded_text(value, 1918), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1917)

    def test_boundary_01919(self):
        value = "x" * 1919
        self.assertEqual(bounded_text(value, 1919), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1918)

    def test_boundary_01920(self):
        value = "x" * 1920
        self.assertEqual(bounded_text(value, 1920), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1919)

    def test_boundary_01921(self):
        value = "x" * 1921
        self.assertEqual(bounded_text(value, 1921), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1920)

    def test_boundary_01922(self):
        value = "x" * 1922
        self.assertEqual(bounded_text(value, 1922), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1921)

    def test_boundary_01923(self):
        value = "x" * 1923
        self.assertEqual(bounded_text(value, 1923), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1922)

    def test_boundary_01924(self):
        value = "x" * 1924
        self.assertEqual(bounded_text(value, 1924), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1923)

    def test_boundary_01925(self):
        value = "x" * 1925
        self.assertEqual(bounded_text(value, 1925), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1924)

    def test_boundary_01926(self):
        value = "x" * 1926
        self.assertEqual(bounded_text(value, 1926), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1925)

    def test_boundary_01927(self):
        value = "x" * 1927
        self.assertEqual(bounded_text(value, 1927), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1926)

    def test_boundary_01928(self):
        value = "x" * 1928
        self.assertEqual(bounded_text(value, 1928), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1927)

    def test_boundary_01929(self):
        value = "x" * 1929
        self.assertEqual(bounded_text(value, 1929), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1928)

    def test_boundary_01930(self):
        value = "x" * 1930
        self.assertEqual(bounded_text(value, 1930), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1929)

    def test_boundary_01931(self):
        value = "x" * 1931
        self.assertEqual(bounded_text(value, 1931), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1930)

    def test_boundary_01932(self):
        value = "x" * 1932
        self.assertEqual(bounded_text(value, 1932), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1931)

    def test_boundary_01933(self):
        value = "x" * 1933
        self.assertEqual(bounded_text(value, 1933), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1932)

    def test_boundary_01934(self):
        value = "x" * 1934
        self.assertEqual(bounded_text(value, 1934), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1933)

    def test_boundary_01935(self):
        value = "x" * 1935
        self.assertEqual(bounded_text(value, 1935), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1934)

    def test_boundary_01936(self):
        value = "x" * 1936
        self.assertEqual(bounded_text(value, 1936), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1935)

    def test_boundary_01937(self):
        value = "x" * 1937
        self.assertEqual(bounded_text(value, 1937), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1936)

    def test_boundary_01938(self):
        value = "x" * 1938
        self.assertEqual(bounded_text(value, 1938), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1937)

    def test_boundary_01939(self):
        value = "x" * 1939
        self.assertEqual(bounded_text(value, 1939), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1938)

    def test_boundary_01940(self):
        value = "x" * 1940
        self.assertEqual(bounded_text(value, 1940), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1939)

    def test_boundary_01941(self):
        value = "x" * 1941
        self.assertEqual(bounded_text(value, 1941), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1940)

    def test_boundary_01942(self):
        value = "x" * 1942
        self.assertEqual(bounded_text(value, 1942), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1941)

    def test_boundary_01943(self):
        value = "x" * 1943
        self.assertEqual(bounded_text(value, 1943), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1942)

    def test_boundary_01944(self):
        value = "x" * 1944
        self.assertEqual(bounded_text(value, 1944), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1943)

    def test_boundary_01945(self):
        value = "x" * 1945
        self.assertEqual(bounded_text(value, 1945), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1944)

    def test_boundary_01946(self):
        value = "x" * 1946
        self.assertEqual(bounded_text(value, 1946), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1945)

    def test_boundary_01947(self):
        value = "x" * 1947
        self.assertEqual(bounded_text(value, 1947), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1946)

    def test_boundary_01948(self):
        value = "x" * 1948
        self.assertEqual(bounded_text(value, 1948), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1947)

    def test_boundary_01949(self):
        value = "x" * 1949
        self.assertEqual(bounded_text(value, 1949), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1948)

    def test_boundary_01950(self):
        value = "x" * 1950
        self.assertEqual(bounded_text(value, 1950), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1949)

    def test_boundary_01951(self):
        value = "x" * 1951
        self.assertEqual(bounded_text(value, 1951), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1950)

    def test_boundary_01952(self):
        value = "x" * 1952
        self.assertEqual(bounded_text(value, 1952), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1951)

    def test_boundary_01953(self):
        value = "x" * 1953
        self.assertEqual(bounded_text(value, 1953), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1952)

    def test_boundary_01954(self):
        value = "x" * 1954
        self.assertEqual(bounded_text(value, 1954), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1953)

    def test_boundary_01955(self):
        value = "x" * 1955
        self.assertEqual(bounded_text(value, 1955), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1954)

    def test_boundary_01956(self):
        value = "x" * 1956
        self.assertEqual(bounded_text(value, 1956), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1955)

    def test_boundary_01957(self):
        value = "x" * 1957
        self.assertEqual(bounded_text(value, 1957), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1956)

    def test_boundary_01958(self):
        value = "x" * 1958
        self.assertEqual(bounded_text(value, 1958), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1957)

    def test_boundary_01959(self):
        value = "x" * 1959
        self.assertEqual(bounded_text(value, 1959), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1958)

    def test_boundary_01960(self):
        value = "x" * 1960
        self.assertEqual(bounded_text(value, 1960), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1959)

    def test_boundary_01961(self):
        value = "x" * 1961
        self.assertEqual(bounded_text(value, 1961), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1960)

    def test_boundary_01962(self):
        value = "x" * 1962
        self.assertEqual(bounded_text(value, 1962), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1961)

    def test_boundary_01963(self):
        value = "x" * 1963
        self.assertEqual(bounded_text(value, 1963), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1962)

    def test_boundary_01964(self):
        value = "x" * 1964
        self.assertEqual(bounded_text(value, 1964), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1963)

    def test_boundary_01965(self):
        value = "x" * 1965
        self.assertEqual(bounded_text(value, 1965), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1964)

    def test_boundary_01966(self):
        value = "x" * 1966
        self.assertEqual(bounded_text(value, 1966), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1965)

    def test_boundary_01967(self):
        value = "x" * 1967
        self.assertEqual(bounded_text(value, 1967), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1966)

    def test_boundary_01968(self):
        value = "x" * 1968
        self.assertEqual(bounded_text(value, 1968), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1967)

    def test_boundary_01969(self):
        value = "x" * 1969
        self.assertEqual(bounded_text(value, 1969), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1968)

    def test_boundary_01970(self):
        value = "x" * 1970
        self.assertEqual(bounded_text(value, 1970), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1969)

    def test_boundary_01971(self):
        value = "x" * 1971
        self.assertEqual(bounded_text(value, 1971), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1970)

    def test_boundary_01972(self):
        value = "x" * 1972
        self.assertEqual(bounded_text(value, 1972), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1971)

    def test_boundary_01973(self):
        value = "x" * 1973
        self.assertEqual(bounded_text(value, 1973), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1972)

    def test_boundary_01974(self):
        value = "x" * 1974
        self.assertEqual(bounded_text(value, 1974), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1973)

    def test_boundary_01975(self):
        value = "x" * 1975
        self.assertEqual(bounded_text(value, 1975), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1974)

    def test_boundary_01976(self):
        value = "x" * 1976
        self.assertEqual(bounded_text(value, 1976), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1975)

    def test_boundary_01977(self):
        value = "x" * 1977
        self.assertEqual(bounded_text(value, 1977), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1976)

    def test_boundary_01978(self):
        value = "x" * 1978
        self.assertEqual(bounded_text(value, 1978), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1977)

    def test_boundary_01979(self):
        value = "x" * 1979
        self.assertEqual(bounded_text(value, 1979), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1978)

    def test_boundary_01980(self):
        value = "x" * 1980
        self.assertEqual(bounded_text(value, 1980), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1979)

    def test_boundary_01981(self):
        value = "x" * 1981
        self.assertEqual(bounded_text(value, 1981), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1980)

    def test_boundary_01982(self):
        value = "x" * 1982
        self.assertEqual(bounded_text(value, 1982), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1981)

    def test_boundary_01983(self):
        value = "x" * 1983
        self.assertEqual(bounded_text(value, 1983), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1982)

    def test_boundary_01984(self):
        value = "x" * 1984
        self.assertEqual(bounded_text(value, 1984), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1983)

    def test_boundary_01985(self):
        value = "x" * 1985
        self.assertEqual(bounded_text(value, 1985), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1984)

    def test_boundary_01986(self):
        value = "x" * 1986
        self.assertEqual(bounded_text(value, 1986), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1985)

    def test_boundary_01987(self):
        value = "x" * 1987
        self.assertEqual(bounded_text(value, 1987), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1986)

    def test_boundary_01988(self):
        value = "x" * 1988
        self.assertEqual(bounded_text(value, 1988), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1987)

    def test_boundary_01989(self):
        value = "x" * 1989
        self.assertEqual(bounded_text(value, 1989), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1988)

    def test_boundary_01990(self):
        value = "x" * 1990
        self.assertEqual(bounded_text(value, 1990), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1989)

    def test_boundary_01991(self):
        value = "x" * 1991
        self.assertEqual(bounded_text(value, 1991), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1990)

    def test_boundary_01992(self):
        value = "x" * 1992
        self.assertEqual(bounded_text(value, 1992), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1991)

    def test_boundary_01993(self):
        value = "x" * 1993
        self.assertEqual(bounded_text(value, 1993), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1992)

    def test_boundary_01994(self):
        value = "x" * 1994
        self.assertEqual(bounded_text(value, 1994), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1993)

    def test_boundary_01995(self):
        value = "x" * 1995
        self.assertEqual(bounded_text(value, 1995), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1994)

    def test_boundary_01996(self):
        value = "x" * 1996
        self.assertEqual(bounded_text(value, 1996), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1995)

    def test_boundary_01997(self):
        value = "x" * 1997
        self.assertEqual(bounded_text(value, 1997), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1996)

    def test_boundary_01998(self):
        value = "x" * 1998
        self.assertEqual(bounded_text(value, 1998), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1997)

    def test_boundary_01999(self):
        value = "x" * 1999
        self.assertEqual(bounded_text(value, 1999), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1998)

    def test_boundary_02000(self):
        value = "x" * 2000
        self.assertEqual(bounded_text(value, 2000), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1999)

