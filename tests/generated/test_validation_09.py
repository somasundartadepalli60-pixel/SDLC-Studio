"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_03601(self):
        value = "x" * 3601
        self.assertEqual(bounded_text(value, 3601), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3600)

    def test_boundary_03602(self):
        value = "x" * 3602
        self.assertEqual(bounded_text(value, 3602), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3601)

    def test_boundary_03603(self):
        value = "x" * 3603
        self.assertEqual(bounded_text(value, 3603), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3602)

    def test_boundary_03604(self):
        value = "x" * 3604
        self.assertEqual(bounded_text(value, 3604), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3603)

    def test_boundary_03605(self):
        value = "x" * 3605
        self.assertEqual(bounded_text(value, 3605), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3604)

    def test_boundary_03606(self):
        value = "x" * 3606
        self.assertEqual(bounded_text(value, 3606), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3605)

    def test_boundary_03607(self):
        value = "x" * 3607
        self.assertEqual(bounded_text(value, 3607), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3606)

    def test_boundary_03608(self):
        value = "x" * 3608
        self.assertEqual(bounded_text(value, 3608), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3607)

    def test_boundary_03609(self):
        value = "x" * 3609
        self.assertEqual(bounded_text(value, 3609), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3608)

    def test_boundary_03610(self):
        value = "x" * 3610
        self.assertEqual(bounded_text(value, 3610), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3609)

    def test_boundary_03611(self):
        value = "x" * 3611
        self.assertEqual(bounded_text(value, 3611), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3610)

    def test_boundary_03612(self):
        value = "x" * 3612
        self.assertEqual(bounded_text(value, 3612), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3611)

    def test_boundary_03613(self):
        value = "x" * 3613
        self.assertEqual(bounded_text(value, 3613), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3612)

    def test_boundary_03614(self):
        value = "x" * 3614
        self.assertEqual(bounded_text(value, 3614), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3613)

    def test_boundary_03615(self):
        value = "x" * 3615
        self.assertEqual(bounded_text(value, 3615), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3614)

    def test_boundary_03616(self):
        value = "x" * 3616
        self.assertEqual(bounded_text(value, 3616), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3615)

    def test_boundary_03617(self):
        value = "x" * 3617
        self.assertEqual(bounded_text(value, 3617), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3616)

    def test_boundary_03618(self):
        value = "x" * 3618
        self.assertEqual(bounded_text(value, 3618), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3617)

    def test_boundary_03619(self):
        value = "x" * 3619
        self.assertEqual(bounded_text(value, 3619), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3618)

    def test_boundary_03620(self):
        value = "x" * 3620
        self.assertEqual(bounded_text(value, 3620), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3619)

    def test_boundary_03621(self):
        value = "x" * 3621
        self.assertEqual(bounded_text(value, 3621), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3620)

    def test_boundary_03622(self):
        value = "x" * 3622
        self.assertEqual(bounded_text(value, 3622), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3621)

    def test_boundary_03623(self):
        value = "x" * 3623
        self.assertEqual(bounded_text(value, 3623), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3622)

    def test_boundary_03624(self):
        value = "x" * 3624
        self.assertEqual(bounded_text(value, 3624), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3623)

    def test_boundary_03625(self):
        value = "x" * 3625
        self.assertEqual(bounded_text(value, 3625), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3624)

    def test_boundary_03626(self):
        value = "x" * 3626
        self.assertEqual(bounded_text(value, 3626), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3625)

    def test_boundary_03627(self):
        value = "x" * 3627
        self.assertEqual(bounded_text(value, 3627), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3626)

    def test_boundary_03628(self):
        value = "x" * 3628
        self.assertEqual(bounded_text(value, 3628), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3627)

    def test_boundary_03629(self):
        value = "x" * 3629
        self.assertEqual(bounded_text(value, 3629), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3628)

    def test_boundary_03630(self):
        value = "x" * 3630
        self.assertEqual(bounded_text(value, 3630), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3629)

    def test_boundary_03631(self):
        value = "x" * 3631
        self.assertEqual(bounded_text(value, 3631), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3630)

    def test_boundary_03632(self):
        value = "x" * 3632
        self.assertEqual(bounded_text(value, 3632), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3631)

    def test_boundary_03633(self):
        value = "x" * 3633
        self.assertEqual(bounded_text(value, 3633), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3632)

    def test_boundary_03634(self):
        value = "x" * 3634
        self.assertEqual(bounded_text(value, 3634), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3633)

    def test_boundary_03635(self):
        value = "x" * 3635
        self.assertEqual(bounded_text(value, 3635), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3634)

    def test_boundary_03636(self):
        value = "x" * 3636
        self.assertEqual(bounded_text(value, 3636), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3635)

    def test_boundary_03637(self):
        value = "x" * 3637
        self.assertEqual(bounded_text(value, 3637), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3636)

    def test_boundary_03638(self):
        value = "x" * 3638
        self.assertEqual(bounded_text(value, 3638), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3637)

    def test_boundary_03639(self):
        value = "x" * 3639
        self.assertEqual(bounded_text(value, 3639), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3638)

    def test_boundary_03640(self):
        value = "x" * 3640
        self.assertEqual(bounded_text(value, 3640), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3639)

    def test_boundary_03641(self):
        value = "x" * 3641
        self.assertEqual(bounded_text(value, 3641), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3640)

    def test_boundary_03642(self):
        value = "x" * 3642
        self.assertEqual(bounded_text(value, 3642), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3641)

    def test_boundary_03643(self):
        value = "x" * 3643
        self.assertEqual(bounded_text(value, 3643), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3642)

    def test_boundary_03644(self):
        value = "x" * 3644
        self.assertEqual(bounded_text(value, 3644), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3643)

    def test_boundary_03645(self):
        value = "x" * 3645
        self.assertEqual(bounded_text(value, 3645), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3644)

    def test_boundary_03646(self):
        value = "x" * 3646
        self.assertEqual(bounded_text(value, 3646), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3645)

    def test_boundary_03647(self):
        value = "x" * 3647
        self.assertEqual(bounded_text(value, 3647), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3646)

    def test_boundary_03648(self):
        value = "x" * 3648
        self.assertEqual(bounded_text(value, 3648), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3647)

    def test_boundary_03649(self):
        value = "x" * 3649
        self.assertEqual(bounded_text(value, 3649), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3648)

    def test_boundary_03650(self):
        value = "x" * 3650
        self.assertEqual(bounded_text(value, 3650), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3649)

    def test_boundary_03651(self):
        value = "x" * 3651
        self.assertEqual(bounded_text(value, 3651), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3650)

    def test_boundary_03652(self):
        value = "x" * 3652
        self.assertEqual(bounded_text(value, 3652), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3651)

    def test_boundary_03653(self):
        value = "x" * 3653
        self.assertEqual(bounded_text(value, 3653), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3652)

    def test_boundary_03654(self):
        value = "x" * 3654
        self.assertEqual(bounded_text(value, 3654), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3653)

    def test_boundary_03655(self):
        value = "x" * 3655
        self.assertEqual(bounded_text(value, 3655), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3654)

    def test_boundary_03656(self):
        value = "x" * 3656
        self.assertEqual(bounded_text(value, 3656), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3655)

    def test_boundary_03657(self):
        value = "x" * 3657
        self.assertEqual(bounded_text(value, 3657), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3656)

    def test_boundary_03658(self):
        value = "x" * 3658
        self.assertEqual(bounded_text(value, 3658), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3657)

    def test_boundary_03659(self):
        value = "x" * 3659
        self.assertEqual(bounded_text(value, 3659), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3658)

    def test_boundary_03660(self):
        value = "x" * 3660
        self.assertEqual(bounded_text(value, 3660), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3659)

    def test_boundary_03661(self):
        value = "x" * 3661
        self.assertEqual(bounded_text(value, 3661), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3660)

    def test_boundary_03662(self):
        value = "x" * 3662
        self.assertEqual(bounded_text(value, 3662), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3661)

    def test_boundary_03663(self):
        value = "x" * 3663
        self.assertEqual(bounded_text(value, 3663), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3662)

    def test_boundary_03664(self):
        value = "x" * 3664
        self.assertEqual(bounded_text(value, 3664), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3663)

    def test_boundary_03665(self):
        value = "x" * 3665
        self.assertEqual(bounded_text(value, 3665), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3664)

    def test_boundary_03666(self):
        value = "x" * 3666
        self.assertEqual(bounded_text(value, 3666), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3665)

    def test_boundary_03667(self):
        value = "x" * 3667
        self.assertEqual(bounded_text(value, 3667), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3666)

    def test_boundary_03668(self):
        value = "x" * 3668
        self.assertEqual(bounded_text(value, 3668), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3667)

    def test_boundary_03669(self):
        value = "x" * 3669
        self.assertEqual(bounded_text(value, 3669), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3668)

    def test_boundary_03670(self):
        value = "x" * 3670
        self.assertEqual(bounded_text(value, 3670), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3669)

    def test_boundary_03671(self):
        value = "x" * 3671
        self.assertEqual(bounded_text(value, 3671), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3670)

    def test_boundary_03672(self):
        value = "x" * 3672
        self.assertEqual(bounded_text(value, 3672), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3671)

    def test_boundary_03673(self):
        value = "x" * 3673
        self.assertEqual(bounded_text(value, 3673), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3672)

    def test_boundary_03674(self):
        value = "x" * 3674
        self.assertEqual(bounded_text(value, 3674), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3673)

    def test_boundary_03675(self):
        value = "x" * 3675
        self.assertEqual(bounded_text(value, 3675), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3674)

    def test_boundary_03676(self):
        value = "x" * 3676
        self.assertEqual(bounded_text(value, 3676), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3675)

    def test_boundary_03677(self):
        value = "x" * 3677
        self.assertEqual(bounded_text(value, 3677), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3676)

    def test_boundary_03678(self):
        value = "x" * 3678
        self.assertEqual(bounded_text(value, 3678), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3677)

    def test_boundary_03679(self):
        value = "x" * 3679
        self.assertEqual(bounded_text(value, 3679), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3678)

    def test_boundary_03680(self):
        value = "x" * 3680
        self.assertEqual(bounded_text(value, 3680), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3679)

    def test_boundary_03681(self):
        value = "x" * 3681
        self.assertEqual(bounded_text(value, 3681), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3680)

    def test_boundary_03682(self):
        value = "x" * 3682
        self.assertEqual(bounded_text(value, 3682), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3681)

    def test_boundary_03683(self):
        value = "x" * 3683
        self.assertEqual(bounded_text(value, 3683), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3682)

    def test_boundary_03684(self):
        value = "x" * 3684
        self.assertEqual(bounded_text(value, 3684), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3683)

    def test_boundary_03685(self):
        value = "x" * 3685
        self.assertEqual(bounded_text(value, 3685), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3684)

    def test_boundary_03686(self):
        value = "x" * 3686
        self.assertEqual(bounded_text(value, 3686), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3685)

    def test_boundary_03687(self):
        value = "x" * 3687
        self.assertEqual(bounded_text(value, 3687), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3686)

    def test_boundary_03688(self):
        value = "x" * 3688
        self.assertEqual(bounded_text(value, 3688), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3687)

    def test_boundary_03689(self):
        value = "x" * 3689
        self.assertEqual(bounded_text(value, 3689), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3688)

    def test_boundary_03690(self):
        value = "x" * 3690
        self.assertEqual(bounded_text(value, 3690), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3689)

    def test_boundary_03691(self):
        value = "x" * 3691
        self.assertEqual(bounded_text(value, 3691), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3690)

    def test_boundary_03692(self):
        value = "x" * 3692
        self.assertEqual(bounded_text(value, 3692), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3691)

    def test_boundary_03693(self):
        value = "x" * 3693
        self.assertEqual(bounded_text(value, 3693), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3692)

    def test_boundary_03694(self):
        value = "x" * 3694
        self.assertEqual(bounded_text(value, 3694), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3693)

    def test_boundary_03695(self):
        value = "x" * 3695
        self.assertEqual(bounded_text(value, 3695), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3694)

    def test_boundary_03696(self):
        value = "x" * 3696
        self.assertEqual(bounded_text(value, 3696), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3695)

    def test_boundary_03697(self):
        value = "x" * 3697
        self.assertEqual(bounded_text(value, 3697), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3696)

    def test_boundary_03698(self):
        value = "x" * 3698
        self.assertEqual(bounded_text(value, 3698), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3697)

    def test_boundary_03699(self):
        value = "x" * 3699
        self.assertEqual(bounded_text(value, 3699), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3698)

    def test_boundary_03700(self):
        value = "x" * 3700
        self.assertEqual(bounded_text(value, 3700), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3699)

    def test_boundary_03701(self):
        value = "x" * 3701
        self.assertEqual(bounded_text(value, 3701), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3700)

    def test_boundary_03702(self):
        value = "x" * 3702
        self.assertEqual(bounded_text(value, 3702), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3701)

    def test_boundary_03703(self):
        value = "x" * 3703
        self.assertEqual(bounded_text(value, 3703), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3702)

    def test_boundary_03704(self):
        value = "x" * 3704
        self.assertEqual(bounded_text(value, 3704), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3703)

    def test_boundary_03705(self):
        value = "x" * 3705
        self.assertEqual(bounded_text(value, 3705), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3704)

    def test_boundary_03706(self):
        value = "x" * 3706
        self.assertEqual(bounded_text(value, 3706), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3705)

    def test_boundary_03707(self):
        value = "x" * 3707
        self.assertEqual(bounded_text(value, 3707), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3706)

    def test_boundary_03708(self):
        value = "x" * 3708
        self.assertEqual(bounded_text(value, 3708), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3707)

    def test_boundary_03709(self):
        value = "x" * 3709
        self.assertEqual(bounded_text(value, 3709), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3708)

    def test_boundary_03710(self):
        value = "x" * 3710
        self.assertEqual(bounded_text(value, 3710), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3709)

    def test_boundary_03711(self):
        value = "x" * 3711
        self.assertEqual(bounded_text(value, 3711), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3710)

    def test_boundary_03712(self):
        value = "x" * 3712
        self.assertEqual(bounded_text(value, 3712), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3711)

    def test_boundary_03713(self):
        value = "x" * 3713
        self.assertEqual(bounded_text(value, 3713), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3712)

    def test_boundary_03714(self):
        value = "x" * 3714
        self.assertEqual(bounded_text(value, 3714), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3713)

    def test_boundary_03715(self):
        value = "x" * 3715
        self.assertEqual(bounded_text(value, 3715), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3714)

    def test_boundary_03716(self):
        value = "x" * 3716
        self.assertEqual(bounded_text(value, 3716), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3715)

    def test_boundary_03717(self):
        value = "x" * 3717
        self.assertEqual(bounded_text(value, 3717), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3716)

    def test_boundary_03718(self):
        value = "x" * 3718
        self.assertEqual(bounded_text(value, 3718), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3717)

    def test_boundary_03719(self):
        value = "x" * 3719
        self.assertEqual(bounded_text(value, 3719), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3718)

    def test_boundary_03720(self):
        value = "x" * 3720
        self.assertEqual(bounded_text(value, 3720), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3719)

    def test_boundary_03721(self):
        value = "x" * 3721
        self.assertEqual(bounded_text(value, 3721), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3720)

    def test_boundary_03722(self):
        value = "x" * 3722
        self.assertEqual(bounded_text(value, 3722), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3721)

    def test_boundary_03723(self):
        value = "x" * 3723
        self.assertEqual(bounded_text(value, 3723), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3722)

    def test_boundary_03724(self):
        value = "x" * 3724
        self.assertEqual(bounded_text(value, 3724), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3723)

    def test_boundary_03725(self):
        value = "x" * 3725
        self.assertEqual(bounded_text(value, 3725), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3724)

    def test_boundary_03726(self):
        value = "x" * 3726
        self.assertEqual(bounded_text(value, 3726), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3725)

    def test_boundary_03727(self):
        value = "x" * 3727
        self.assertEqual(bounded_text(value, 3727), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3726)

    def test_boundary_03728(self):
        value = "x" * 3728
        self.assertEqual(bounded_text(value, 3728), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3727)

    def test_boundary_03729(self):
        value = "x" * 3729
        self.assertEqual(bounded_text(value, 3729), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3728)

    def test_boundary_03730(self):
        value = "x" * 3730
        self.assertEqual(bounded_text(value, 3730), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3729)

    def test_boundary_03731(self):
        value = "x" * 3731
        self.assertEqual(bounded_text(value, 3731), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3730)

    def test_boundary_03732(self):
        value = "x" * 3732
        self.assertEqual(bounded_text(value, 3732), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3731)

    def test_boundary_03733(self):
        value = "x" * 3733
        self.assertEqual(bounded_text(value, 3733), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3732)

    def test_boundary_03734(self):
        value = "x" * 3734
        self.assertEqual(bounded_text(value, 3734), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3733)

    def test_boundary_03735(self):
        value = "x" * 3735
        self.assertEqual(bounded_text(value, 3735), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3734)

    def test_boundary_03736(self):
        value = "x" * 3736
        self.assertEqual(bounded_text(value, 3736), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3735)

    def test_boundary_03737(self):
        value = "x" * 3737
        self.assertEqual(bounded_text(value, 3737), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3736)

    def test_boundary_03738(self):
        value = "x" * 3738
        self.assertEqual(bounded_text(value, 3738), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3737)

    def test_boundary_03739(self):
        value = "x" * 3739
        self.assertEqual(bounded_text(value, 3739), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3738)

    def test_boundary_03740(self):
        value = "x" * 3740
        self.assertEqual(bounded_text(value, 3740), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3739)

    def test_boundary_03741(self):
        value = "x" * 3741
        self.assertEqual(bounded_text(value, 3741), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3740)

    def test_boundary_03742(self):
        value = "x" * 3742
        self.assertEqual(bounded_text(value, 3742), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3741)

    def test_boundary_03743(self):
        value = "x" * 3743
        self.assertEqual(bounded_text(value, 3743), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3742)

    def test_boundary_03744(self):
        value = "x" * 3744
        self.assertEqual(bounded_text(value, 3744), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3743)

    def test_boundary_03745(self):
        value = "x" * 3745
        self.assertEqual(bounded_text(value, 3745), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3744)

    def test_boundary_03746(self):
        value = "x" * 3746
        self.assertEqual(bounded_text(value, 3746), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3745)

    def test_boundary_03747(self):
        value = "x" * 3747
        self.assertEqual(bounded_text(value, 3747), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3746)

    def test_boundary_03748(self):
        value = "x" * 3748
        self.assertEqual(bounded_text(value, 3748), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3747)

    def test_boundary_03749(self):
        value = "x" * 3749
        self.assertEqual(bounded_text(value, 3749), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3748)

    def test_boundary_03750(self):
        value = "x" * 3750
        self.assertEqual(bounded_text(value, 3750), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3749)

    def test_boundary_03751(self):
        value = "x" * 3751
        self.assertEqual(bounded_text(value, 3751), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3750)

    def test_boundary_03752(self):
        value = "x" * 3752
        self.assertEqual(bounded_text(value, 3752), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3751)

    def test_boundary_03753(self):
        value = "x" * 3753
        self.assertEqual(bounded_text(value, 3753), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3752)

    def test_boundary_03754(self):
        value = "x" * 3754
        self.assertEqual(bounded_text(value, 3754), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3753)

    def test_boundary_03755(self):
        value = "x" * 3755
        self.assertEqual(bounded_text(value, 3755), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3754)

    def test_boundary_03756(self):
        value = "x" * 3756
        self.assertEqual(bounded_text(value, 3756), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3755)

    def test_boundary_03757(self):
        value = "x" * 3757
        self.assertEqual(bounded_text(value, 3757), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3756)

    def test_boundary_03758(self):
        value = "x" * 3758
        self.assertEqual(bounded_text(value, 3758), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3757)

    def test_boundary_03759(self):
        value = "x" * 3759
        self.assertEqual(bounded_text(value, 3759), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3758)

    def test_boundary_03760(self):
        value = "x" * 3760
        self.assertEqual(bounded_text(value, 3760), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3759)

    def test_boundary_03761(self):
        value = "x" * 3761
        self.assertEqual(bounded_text(value, 3761), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3760)

    def test_boundary_03762(self):
        value = "x" * 3762
        self.assertEqual(bounded_text(value, 3762), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3761)

    def test_boundary_03763(self):
        value = "x" * 3763
        self.assertEqual(bounded_text(value, 3763), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3762)

    def test_boundary_03764(self):
        value = "x" * 3764
        self.assertEqual(bounded_text(value, 3764), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3763)

    def test_boundary_03765(self):
        value = "x" * 3765
        self.assertEqual(bounded_text(value, 3765), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3764)

    def test_boundary_03766(self):
        value = "x" * 3766
        self.assertEqual(bounded_text(value, 3766), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3765)

    def test_boundary_03767(self):
        value = "x" * 3767
        self.assertEqual(bounded_text(value, 3767), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3766)

    def test_boundary_03768(self):
        value = "x" * 3768
        self.assertEqual(bounded_text(value, 3768), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3767)

    def test_boundary_03769(self):
        value = "x" * 3769
        self.assertEqual(bounded_text(value, 3769), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3768)

    def test_boundary_03770(self):
        value = "x" * 3770
        self.assertEqual(bounded_text(value, 3770), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3769)

    def test_boundary_03771(self):
        value = "x" * 3771
        self.assertEqual(bounded_text(value, 3771), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3770)

    def test_boundary_03772(self):
        value = "x" * 3772
        self.assertEqual(bounded_text(value, 3772), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3771)

    def test_boundary_03773(self):
        value = "x" * 3773
        self.assertEqual(bounded_text(value, 3773), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3772)

    def test_boundary_03774(self):
        value = "x" * 3774
        self.assertEqual(bounded_text(value, 3774), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3773)

    def test_boundary_03775(self):
        value = "x" * 3775
        self.assertEqual(bounded_text(value, 3775), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3774)

    def test_boundary_03776(self):
        value = "x" * 3776
        self.assertEqual(bounded_text(value, 3776), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3775)

    def test_boundary_03777(self):
        value = "x" * 3777
        self.assertEqual(bounded_text(value, 3777), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3776)

    def test_boundary_03778(self):
        value = "x" * 3778
        self.assertEqual(bounded_text(value, 3778), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3777)

    def test_boundary_03779(self):
        value = "x" * 3779
        self.assertEqual(bounded_text(value, 3779), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3778)

    def test_boundary_03780(self):
        value = "x" * 3780
        self.assertEqual(bounded_text(value, 3780), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3779)

    def test_boundary_03781(self):
        value = "x" * 3781
        self.assertEqual(bounded_text(value, 3781), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3780)

    def test_boundary_03782(self):
        value = "x" * 3782
        self.assertEqual(bounded_text(value, 3782), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3781)

    def test_boundary_03783(self):
        value = "x" * 3783
        self.assertEqual(bounded_text(value, 3783), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3782)

    def test_boundary_03784(self):
        value = "x" * 3784
        self.assertEqual(bounded_text(value, 3784), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3783)

    def test_boundary_03785(self):
        value = "x" * 3785
        self.assertEqual(bounded_text(value, 3785), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3784)

    def test_boundary_03786(self):
        value = "x" * 3786
        self.assertEqual(bounded_text(value, 3786), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3785)

    def test_boundary_03787(self):
        value = "x" * 3787
        self.assertEqual(bounded_text(value, 3787), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3786)

    def test_boundary_03788(self):
        value = "x" * 3788
        self.assertEqual(bounded_text(value, 3788), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3787)

    def test_boundary_03789(self):
        value = "x" * 3789
        self.assertEqual(bounded_text(value, 3789), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3788)

    def test_boundary_03790(self):
        value = "x" * 3790
        self.assertEqual(bounded_text(value, 3790), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3789)

    def test_boundary_03791(self):
        value = "x" * 3791
        self.assertEqual(bounded_text(value, 3791), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3790)

    def test_boundary_03792(self):
        value = "x" * 3792
        self.assertEqual(bounded_text(value, 3792), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3791)

    def test_boundary_03793(self):
        value = "x" * 3793
        self.assertEqual(bounded_text(value, 3793), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3792)

    def test_boundary_03794(self):
        value = "x" * 3794
        self.assertEqual(bounded_text(value, 3794), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3793)

    def test_boundary_03795(self):
        value = "x" * 3795
        self.assertEqual(bounded_text(value, 3795), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3794)

    def test_boundary_03796(self):
        value = "x" * 3796
        self.assertEqual(bounded_text(value, 3796), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3795)

    def test_boundary_03797(self):
        value = "x" * 3797
        self.assertEqual(bounded_text(value, 3797), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3796)

    def test_boundary_03798(self):
        value = "x" * 3798
        self.assertEqual(bounded_text(value, 3798), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3797)

    def test_boundary_03799(self):
        value = "x" * 3799
        self.assertEqual(bounded_text(value, 3799), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3798)

    def test_boundary_03800(self):
        value = "x" * 3800
        self.assertEqual(bounded_text(value, 3800), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3799)

    def test_boundary_03801(self):
        value = "x" * 3801
        self.assertEqual(bounded_text(value, 3801), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3800)

    def test_boundary_03802(self):
        value = "x" * 3802
        self.assertEqual(bounded_text(value, 3802), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3801)

    def test_boundary_03803(self):
        value = "x" * 3803
        self.assertEqual(bounded_text(value, 3803), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3802)

    def test_boundary_03804(self):
        value = "x" * 3804
        self.assertEqual(bounded_text(value, 3804), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3803)

    def test_boundary_03805(self):
        value = "x" * 3805
        self.assertEqual(bounded_text(value, 3805), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3804)

    def test_boundary_03806(self):
        value = "x" * 3806
        self.assertEqual(bounded_text(value, 3806), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3805)

    def test_boundary_03807(self):
        value = "x" * 3807
        self.assertEqual(bounded_text(value, 3807), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3806)

    def test_boundary_03808(self):
        value = "x" * 3808
        self.assertEqual(bounded_text(value, 3808), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3807)

    def test_boundary_03809(self):
        value = "x" * 3809
        self.assertEqual(bounded_text(value, 3809), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3808)

    def test_boundary_03810(self):
        value = "x" * 3810
        self.assertEqual(bounded_text(value, 3810), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3809)

    def test_boundary_03811(self):
        value = "x" * 3811
        self.assertEqual(bounded_text(value, 3811), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3810)

    def test_boundary_03812(self):
        value = "x" * 3812
        self.assertEqual(bounded_text(value, 3812), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3811)

    def test_boundary_03813(self):
        value = "x" * 3813
        self.assertEqual(bounded_text(value, 3813), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3812)

    def test_boundary_03814(self):
        value = "x" * 3814
        self.assertEqual(bounded_text(value, 3814), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3813)

    def test_boundary_03815(self):
        value = "x" * 3815
        self.assertEqual(bounded_text(value, 3815), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3814)

    def test_boundary_03816(self):
        value = "x" * 3816
        self.assertEqual(bounded_text(value, 3816), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3815)

    def test_boundary_03817(self):
        value = "x" * 3817
        self.assertEqual(bounded_text(value, 3817), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3816)

    def test_boundary_03818(self):
        value = "x" * 3818
        self.assertEqual(bounded_text(value, 3818), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3817)

    def test_boundary_03819(self):
        value = "x" * 3819
        self.assertEqual(bounded_text(value, 3819), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3818)

    def test_boundary_03820(self):
        value = "x" * 3820
        self.assertEqual(bounded_text(value, 3820), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3819)

    def test_boundary_03821(self):
        value = "x" * 3821
        self.assertEqual(bounded_text(value, 3821), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3820)

    def test_boundary_03822(self):
        value = "x" * 3822
        self.assertEqual(bounded_text(value, 3822), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3821)

    def test_boundary_03823(self):
        value = "x" * 3823
        self.assertEqual(bounded_text(value, 3823), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3822)

    def test_boundary_03824(self):
        value = "x" * 3824
        self.assertEqual(bounded_text(value, 3824), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3823)

    def test_boundary_03825(self):
        value = "x" * 3825
        self.assertEqual(bounded_text(value, 3825), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3824)

    def test_boundary_03826(self):
        value = "x" * 3826
        self.assertEqual(bounded_text(value, 3826), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3825)

    def test_boundary_03827(self):
        value = "x" * 3827
        self.assertEqual(bounded_text(value, 3827), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3826)

    def test_boundary_03828(self):
        value = "x" * 3828
        self.assertEqual(bounded_text(value, 3828), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3827)

    def test_boundary_03829(self):
        value = "x" * 3829
        self.assertEqual(bounded_text(value, 3829), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3828)

    def test_boundary_03830(self):
        value = "x" * 3830
        self.assertEqual(bounded_text(value, 3830), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3829)

    def test_boundary_03831(self):
        value = "x" * 3831
        self.assertEqual(bounded_text(value, 3831), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3830)

    def test_boundary_03832(self):
        value = "x" * 3832
        self.assertEqual(bounded_text(value, 3832), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3831)

    def test_boundary_03833(self):
        value = "x" * 3833
        self.assertEqual(bounded_text(value, 3833), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3832)

    def test_boundary_03834(self):
        value = "x" * 3834
        self.assertEqual(bounded_text(value, 3834), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3833)

    def test_boundary_03835(self):
        value = "x" * 3835
        self.assertEqual(bounded_text(value, 3835), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3834)

    def test_boundary_03836(self):
        value = "x" * 3836
        self.assertEqual(bounded_text(value, 3836), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3835)

    def test_boundary_03837(self):
        value = "x" * 3837
        self.assertEqual(bounded_text(value, 3837), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3836)

    def test_boundary_03838(self):
        value = "x" * 3838
        self.assertEqual(bounded_text(value, 3838), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3837)

    def test_boundary_03839(self):
        value = "x" * 3839
        self.assertEqual(bounded_text(value, 3839), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3838)

    def test_boundary_03840(self):
        value = "x" * 3840
        self.assertEqual(bounded_text(value, 3840), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3839)

    def test_boundary_03841(self):
        value = "x" * 3841
        self.assertEqual(bounded_text(value, 3841), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3840)

    def test_boundary_03842(self):
        value = "x" * 3842
        self.assertEqual(bounded_text(value, 3842), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3841)

    def test_boundary_03843(self):
        value = "x" * 3843
        self.assertEqual(bounded_text(value, 3843), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3842)

    def test_boundary_03844(self):
        value = "x" * 3844
        self.assertEqual(bounded_text(value, 3844), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3843)

    def test_boundary_03845(self):
        value = "x" * 3845
        self.assertEqual(bounded_text(value, 3845), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3844)

    def test_boundary_03846(self):
        value = "x" * 3846
        self.assertEqual(bounded_text(value, 3846), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3845)

    def test_boundary_03847(self):
        value = "x" * 3847
        self.assertEqual(bounded_text(value, 3847), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3846)

    def test_boundary_03848(self):
        value = "x" * 3848
        self.assertEqual(bounded_text(value, 3848), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3847)

    def test_boundary_03849(self):
        value = "x" * 3849
        self.assertEqual(bounded_text(value, 3849), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3848)

    def test_boundary_03850(self):
        value = "x" * 3850
        self.assertEqual(bounded_text(value, 3850), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3849)

    def test_boundary_03851(self):
        value = "x" * 3851
        self.assertEqual(bounded_text(value, 3851), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3850)

    def test_boundary_03852(self):
        value = "x" * 3852
        self.assertEqual(bounded_text(value, 3852), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3851)

    def test_boundary_03853(self):
        value = "x" * 3853
        self.assertEqual(bounded_text(value, 3853), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3852)

    def test_boundary_03854(self):
        value = "x" * 3854
        self.assertEqual(bounded_text(value, 3854), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3853)

    def test_boundary_03855(self):
        value = "x" * 3855
        self.assertEqual(bounded_text(value, 3855), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3854)

    def test_boundary_03856(self):
        value = "x" * 3856
        self.assertEqual(bounded_text(value, 3856), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3855)

    def test_boundary_03857(self):
        value = "x" * 3857
        self.assertEqual(bounded_text(value, 3857), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3856)

    def test_boundary_03858(self):
        value = "x" * 3858
        self.assertEqual(bounded_text(value, 3858), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3857)

    def test_boundary_03859(self):
        value = "x" * 3859
        self.assertEqual(bounded_text(value, 3859), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3858)

    def test_boundary_03860(self):
        value = "x" * 3860
        self.assertEqual(bounded_text(value, 3860), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3859)

    def test_boundary_03861(self):
        value = "x" * 3861
        self.assertEqual(bounded_text(value, 3861), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3860)

    def test_boundary_03862(self):
        value = "x" * 3862
        self.assertEqual(bounded_text(value, 3862), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3861)

    def test_boundary_03863(self):
        value = "x" * 3863
        self.assertEqual(bounded_text(value, 3863), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3862)

    def test_boundary_03864(self):
        value = "x" * 3864
        self.assertEqual(bounded_text(value, 3864), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3863)

    def test_boundary_03865(self):
        value = "x" * 3865
        self.assertEqual(bounded_text(value, 3865), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3864)

    def test_boundary_03866(self):
        value = "x" * 3866
        self.assertEqual(bounded_text(value, 3866), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3865)

    def test_boundary_03867(self):
        value = "x" * 3867
        self.assertEqual(bounded_text(value, 3867), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3866)

    def test_boundary_03868(self):
        value = "x" * 3868
        self.assertEqual(bounded_text(value, 3868), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3867)

    def test_boundary_03869(self):
        value = "x" * 3869
        self.assertEqual(bounded_text(value, 3869), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3868)

    def test_boundary_03870(self):
        value = "x" * 3870
        self.assertEqual(bounded_text(value, 3870), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3869)

    def test_boundary_03871(self):
        value = "x" * 3871
        self.assertEqual(bounded_text(value, 3871), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3870)

    def test_boundary_03872(self):
        value = "x" * 3872
        self.assertEqual(bounded_text(value, 3872), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3871)

    def test_boundary_03873(self):
        value = "x" * 3873
        self.assertEqual(bounded_text(value, 3873), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3872)

    def test_boundary_03874(self):
        value = "x" * 3874
        self.assertEqual(bounded_text(value, 3874), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3873)

    def test_boundary_03875(self):
        value = "x" * 3875
        self.assertEqual(bounded_text(value, 3875), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3874)

    def test_boundary_03876(self):
        value = "x" * 3876
        self.assertEqual(bounded_text(value, 3876), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3875)

    def test_boundary_03877(self):
        value = "x" * 3877
        self.assertEqual(bounded_text(value, 3877), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3876)

    def test_boundary_03878(self):
        value = "x" * 3878
        self.assertEqual(bounded_text(value, 3878), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3877)

    def test_boundary_03879(self):
        value = "x" * 3879
        self.assertEqual(bounded_text(value, 3879), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3878)

    def test_boundary_03880(self):
        value = "x" * 3880
        self.assertEqual(bounded_text(value, 3880), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3879)

    def test_boundary_03881(self):
        value = "x" * 3881
        self.assertEqual(bounded_text(value, 3881), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3880)

    def test_boundary_03882(self):
        value = "x" * 3882
        self.assertEqual(bounded_text(value, 3882), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3881)

    def test_boundary_03883(self):
        value = "x" * 3883
        self.assertEqual(bounded_text(value, 3883), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3882)

    def test_boundary_03884(self):
        value = "x" * 3884
        self.assertEqual(bounded_text(value, 3884), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3883)

    def test_boundary_03885(self):
        value = "x" * 3885
        self.assertEqual(bounded_text(value, 3885), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3884)

    def test_boundary_03886(self):
        value = "x" * 3886
        self.assertEqual(bounded_text(value, 3886), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3885)

    def test_boundary_03887(self):
        value = "x" * 3887
        self.assertEqual(bounded_text(value, 3887), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3886)

    def test_boundary_03888(self):
        value = "x" * 3888
        self.assertEqual(bounded_text(value, 3888), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3887)

    def test_boundary_03889(self):
        value = "x" * 3889
        self.assertEqual(bounded_text(value, 3889), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3888)

    def test_boundary_03890(self):
        value = "x" * 3890
        self.assertEqual(bounded_text(value, 3890), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3889)

    def test_boundary_03891(self):
        value = "x" * 3891
        self.assertEqual(bounded_text(value, 3891), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3890)

    def test_boundary_03892(self):
        value = "x" * 3892
        self.assertEqual(bounded_text(value, 3892), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3891)

    def test_boundary_03893(self):
        value = "x" * 3893
        self.assertEqual(bounded_text(value, 3893), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3892)

    def test_boundary_03894(self):
        value = "x" * 3894
        self.assertEqual(bounded_text(value, 3894), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3893)

    def test_boundary_03895(self):
        value = "x" * 3895
        self.assertEqual(bounded_text(value, 3895), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3894)

    def test_boundary_03896(self):
        value = "x" * 3896
        self.assertEqual(bounded_text(value, 3896), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3895)

    def test_boundary_03897(self):
        value = "x" * 3897
        self.assertEqual(bounded_text(value, 3897), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3896)

    def test_boundary_03898(self):
        value = "x" * 3898
        self.assertEqual(bounded_text(value, 3898), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3897)

    def test_boundary_03899(self):
        value = "x" * 3899
        self.assertEqual(bounded_text(value, 3899), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3898)

    def test_boundary_03900(self):
        value = "x" * 3900
        self.assertEqual(bounded_text(value, 3900), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3899)

    def test_boundary_03901(self):
        value = "x" * 3901
        self.assertEqual(bounded_text(value, 3901), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3900)

    def test_boundary_03902(self):
        value = "x" * 3902
        self.assertEqual(bounded_text(value, 3902), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3901)

    def test_boundary_03903(self):
        value = "x" * 3903
        self.assertEqual(bounded_text(value, 3903), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3902)

    def test_boundary_03904(self):
        value = "x" * 3904
        self.assertEqual(bounded_text(value, 3904), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3903)

    def test_boundary_03905(self):
        value = "x" * 3905
        self.assertEqual(bounded_text(value, 3905), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3904)

    def test_boundary_03906(self):
        value = "x" * 3906
        self.assertEqual(bounded_text(value, 3906), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3905)

    def test_boundary_03907(self):
        value = "x" * 3907
        self.assertEqual(bounded_text(value, 3907), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3906)

    def test_boundary_03908(self):
        value = "x" * 3908
        self.assertEqual(bounded_text(value, 3908), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3907)

    def test_boundary_03909(self):
        value = "x" * 3909
        self.assertEqual(bounded_text(value, 3909), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3908)

    def test_boundary_03910(self):
        value = "x" * 3910
        self.assertEqual(bounded_text(value, 3910), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3909)

    def test_boundary_03911(self):
        value = "x" * 3911
        self.assertEqual(bounded_text(value, 3911), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3910)

    def test_boundary_03912(self):
        value = "x" * 3912
        self.assertEqual(bounded_text(value, 3912), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3911)

    def test_boundary_03913(self):
        value = "x" * 3913
        self.assertEqual(bounded_text(value, 3913), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3912)

    def test_boundary_03914(self):
        value = "x" * 3914
        self.assertEqual(bounded_text(value, 3914), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3913)

    def test_boundary_03915(self):
        value = "x" * 3915
        self.assertEqual(bounded_text(value, 3915), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3914)

    def test_boundary_03916(self):
        value = "x" * 3916
        self.assertEqual(bounded_text(value, 3916), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3915)

    def test_boundary_03917(self):
        value = "x" * 3917
        self.assertEqual(bounded_text(value, 3917), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3916)

    def test_boundary_03918(self):
        value = "x" * 3918
        self.assertEqual(bounded_text(value, 3918), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3917)

    def test_boundary_03919(self):
        value = "x" * 3919
        self.assertEqual(bounded_text(value, 3919), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3918)

    def test_boundary_03920(self):
        value = "x" * 3920
        self.assertEqual(bounded_text(value, 3920), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3919)

    def test_boundary_03921(self):
        value = "x" * 3921
        self.assertEqual(bounded_text(value, 3921), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3920)

    def test_boundary_03922(self):
        value = "x" * 3922
        self.assertEqual(bounded_text(value, 3922), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3921)

    def test_boundary_03923(self):
        value = "x" * 3923
        self.assertEqual(bounded_text(value, 3923), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3922)

    def test_boundary_03924(self):
        value = "x" * 3924
        self.assertEqual(bounded_text(value, 3924), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3923)

    def test_boundary_03925(self):
        value = "x" * 3925
        self.assertEqual(bounded_text(value, 3925), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3924)

    def test_boundary_03926(self):
        value = "x" * 3926
        self.assertEqual(bounded_text(value, 3926), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3925)

    def test_boundary_03927(self):
        value = "x" * 3927
        self.assertEqual(bounded_text(value, 3927), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3926)

    def test_boundary_03928(self):
        value = "x" * 3928
        self.assertEqual(bounded_text(value, 3928), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3927)

    def test_boundary_03929(self):
        value = "x" * 3929
        self.assertEqual(bounded_text(value, 3929), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3928)

    def test_boundary_03930(self):
        value = "x" * 3930
        self.assertEqual(bounded_text(value, 3930), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3929)

    def test_boundary_03931(self):
        value = "x" * 3931
        self.assertEqual(bounded_text(value, 3931), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3930)

    def test_boundary_03932(self):
        value = "x" * 3932
        self.assertEqual(bounded_text(value, 3932), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3931)

    def test_boundary_03933(self):
        value = "x" * 3933
        self.assertEqual(bounded_text(value, 3933), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3932)

    def test_boundary_03934(self):
        value = "x" * 3934
        self.assertEqual(bounded_text(value, 3934), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3933)

    def test_boundary_03935(self):
        value = "x" * 3935
        self.assertEqual(bounded_text(value, 3935), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3934)

    def test_boundary_03936(self):
        value = "x" * 3936
        self.assertEqual(bounded_text(value, 3936), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3935)

    def test_boundary_03937(self):
        value = "x" * 3937
        self.assertEqual(bounded_text(value, 3937), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3936)

    def test_boundary_03938(self):
        value = "x" * 3938
        self.assertEqual(bounded_text(value, 3938), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3937)

    def test_boundary_03939(self):
        value = "x" * 3939
        self.assertEqual(bounded_text(value, 3939), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3938)

    def test_boundary_03940(self):
        value = "x" * 3940
        self.assertEqual(bounded_text(value, 3940), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3939)

    def test_boundary_03941(self):
        value = "x" * 3941
        self.assertEqual(bounded_text(value, 3941), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3940)

    def test_boundary_03942(self):
        value = "x" * 3942
        self.assertEqual(bounded_text(value, 3942), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3941)

    def test_boundary_03943(self):
        value = "x" * 3943
        self.assertEqual(bounded_text(value, 3943), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3942)

    def test_boundary_03944(self):
        value = "x" * 3944
        self.assertEqual(bounded_text(value, 3944), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3943)

    def test_boundary_03945(self):
        value = "x" * 3945
        self.assertEqual(bounded_text(value, 3945), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3944)

    def test_boundary_03946(self):
        value = "x" * 3946
        self.assertEqual(bounded_text(value, 3946), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3945)

    def test_boundary_03947(self):
        value = "x" * 3947
        self.assertEqual(bounded_text(value, 3947), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3946)

    def test_boundary_03948(self):
        value = "x" * 3948
        self.assertEqual(bounded_text(value, 3948), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3947)

    def test_boundary_03949(self):
        value = "x" * 3949
        self.assertEqual(bounded_text(value, 3949), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3948)

    def test_boundary_03950(self):
        value = "x" * 3950
        self.assertEqual(bounded_text(value, 3950), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3949)

    def test_boundary_03951(self):
        value = "x" * 3951
        self.assertEqual(bounded_text(value, 3951), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3950)

    def test_boundary_03952(self):
        value = "x" * 3952
        self.assertEqual(bounded_text(value, 3952), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3951)

    def test_boundary_03953(self):
        value = "x" * 3953
        self.assertEqual(bounded_text(value, 3953), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3952)

    def test_boundary_03954(self):
        value = "x" * 3954
        self.assertEqual(bounded_text(value, 3954), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3953)

    def test_boundary_03955(self):
        value = "x" * 3955
        self.assertEqual(bounded_text(value, 3955), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3954)

    def test_boundary_03956(self):
        value = "x" * 3956
        self.assertEqual(bounded_text(value, 3956), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3955)

    def test_boundary_03957(self):
        value = "x" * 3957
        self.assertEqual(bounded_text(value, 3957), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3956)

    def test_boundary_03958(self):
        value = "x" * 3958
        self.assertEqual(bounded_text(value, 3958), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3957)

    def test_boundary_03959(self):
        value = "x" * 3959
        self.assertEqual(bounded_text(value, 3959), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3958)

    def test_boundary_03960(self):
        value = "x" * 3960
        self.assertEqual(bounded_text(value, 3960), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3959)

    def test_boundary_03961(self):
        value = "x" * 3961
        self.assertEqual(bounded_text(value, 3961), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3960)

    def test_boundary_03962(self):
        value = "x" * 3962
        self.assertEqual(bounded_text(value, 3962), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3961)

    def test_boundary_03963(self):
        value = "x" * 3963
        self.assertEqual(bounded_text(value, 3963), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3962)

    def test_boundary_03964(self):
        value = "x" * 3964
        self.assertEqual(bounded_text(value, 3964), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3963)

    def test_boundary_03965(self):
        value = "x" * 3965
        self.assertEqual(bounded_text(value, 3965), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3964)

    def test_boundary_03966(self):
        value = "x" * 3966
        self.assertEqual(bounded_text(value, 3966), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3965)

    def test_boundary_03967(self):
        value = "x" * 3967
        self.assertEqual(bounded_text(value, 3967), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3966)

    def test_boundary_03968(self):
        value = "x" * 3968
        self.assertEqual(bounded_text(value, 3968), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3967)

    def test_boundary_03969(self):
        value = "x" * 3969
        self.assertEqual(bounded_text(value, 3969), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3968)

    def test_boundary_03970(self):
        value = "x" * 3970
        self.assertEqual(bounded_text(value, 3970), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3969)

    def test_boundary_03971(self):
        value = "x" * 3971
        self.assertEqual(bounded_text(value, 3971), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3970)

    def test_boundary_03972(self):
        value = "x" * 3972
        self.assertEqual(bounded_text(value, 3972), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3971)

    def test_boundary_03973(self):
        value = "x" * 3973
        self.assertEqual(bounded_text(value, 3973), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3972)

    def test_boundary_03974(self):
        value = "x" * 3974
        self.assertEqual(bounded_text(value, 3974), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3973)

    def test_boundary_03975(self):
        value = "x" * 3975
        self.assertEqual(bounded_text(value, 3975), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3974)

    def test_boundary_03976(self):
        value = "x" * 3976
        self.assertEqual(bounded_text(value, 3976), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3975)

    def test_boundary_03977(self):
        value = "x" * 3977
        self.assertEqual(bounded_text(value, 3977), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3976)

    def test_boundary_03978(self):
        value = "x" * 3978
        self.assertEqual(bounded_text(value, 3978), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3977)

    def test_boundary_03979(self):
        value = "x" * 3979
        self.assertEqual(bounded_text(value, 3979), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3978)

    def test_boundary_03980(self):
        value = "x" * 3980
        self.assertEqual(bounded_text(value, 3980), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3979)

    def test_boundary_03981(self):
        value = "x" * 3981
        self.assertEqual(bounded_text(value, 3981), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3980)

    def test_boundary_03982(self):
        value = "x" * 3982
        self.assertEqual(bounded_text(value, 3982), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3981)

    def test_boundary_03983(self):
        value = "x" * 3983
        self.assertEqual(bounded_text(value, 3983), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3982)

    def test_boundary_03984(self):
        value = "x" * 3984
        self.assertEqual(bounded_text(value, 3984), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3983)

    def test_boundary_03985(self):
        value = "x" * 3985
        self.assertEqual(bounded_text(value, 3985), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3984)

    def test_boundary_03986(self):
        value = "x" * 3986
        self.assertEqual(bounded_text(value, 3986), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3985)

    def test_boundary_03987(self):
        value = "x" * 3987
        self.assertEqual(bounded_text(value, 3987), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3986)

    def test_boundary_03988(self):
        value = "x" * 3988
        self.assertEqual(bounded_text(value, 3988), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3987)

    def test_boundary_03989(self):
        value = "x" * 3989
        self.assertEqual(bounded_text(value, 3989), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3988)

    def test_boundary_03990(self):
        value = "x" * 3990
        self.assertEqual(bounded_text(value, 3990), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3989)

    def test_boundary_03991(self):
        value = "x" * 3991
        self.assertEqual(bounded_text(value, 3991), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3990)

    def test_boundary_03992(self):
        value = "x" * 3992
        self.assertEqual(bounded_text(value, 3992), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3991)

    def test_boundary_03993(self):
        value = "x" * 3993
        self.assertEqual(bounded_text(value, 3993), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3992)

    def test_boundary_03994(self):
        value = "x" * 3994
        self.assertEqual(bounded_text(value, 3994), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3993)

    def test_boundary_03995(self):
        value = "x" * 3995
        self.assertEqual(bounded_text(value, 3995), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3994)

    def test_boundary_03996(self):
        value = "x" * 3996
        self.assertEqual(bounded_text(value, 3996), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3995)

    def test_boundary_03997(self):
        value = "x" * 3997
        self.assertEqual(bounded_text(value, 3997), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3996)

    def test_boundary_03998(self):
        value = "x" * 3998
        self.assertEqual(bounded_text(value, 3998), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3997)

    def test_boundary_03999(self):
        value = "x" * 3999
        self.assertEqual(bounded_text(value, 3999), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3998)

    def test_boundary_04000(self):
        value = "x" * 4000
        self.assertEqual(bounded_text(value, 4000), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3999)

