"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_00801(self):
        value = "x" * 801
        self.assertEqual(bounded_text(value, 801), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 800)

    def test_boundary_00802(self):
        value = "x" * 802
        self.assertEqual(bounded_text(value, 802), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 801)

    def test_boundary_00803(self):
        value = "x" * 803
        self.assertEqual(bounded_text(value, 803), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 802)

    def test_boundary_00804(self):
        value = "x" * 804
        self.assertEqual(bounded_text(value, 804), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 803)

    def test_boundary_00805(self):
        value = "x" * 805
        self.assertEqual(bounded_text(value, 805), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 804)

    def test_boundary_00806(self):
        value = "x" * 806
        self.assertEqual(bounded_text(value, 806), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 805)

    def test_boundary_00807(self):
        value = "x" * 807
        self.assertEqual(bounded_text(value, 807), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 806)

    def test_boundary_00808(self):
        value = "x" * 808
        self.assertEqual(bounded_text(value, 808), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 807)

    def test_boundary_00809(self):
        value = "x" * 809
        self.assertEqual(bounded_text(value, 809), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 808)

    def test_boundary_00810(self):
        value = "x" * 810
        self.assertEqual(bounded_text(value, 810), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 809)

    def test_boundary_00811(self):
        value = "x" * 811
        self.assertEqual(bounded_text(value, 811), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 810)

    def test_boundary_00812(self):
        value = "x" * 812
        self.assertEqual(bounded_text(value, 812), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 811)

    def test_boundary_00813(self):
        value = "x" * 813
        self.assertEqual(bounded_text(value, 813), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 812)

    def test_boundary_00814(self):
        value = "x" * 814
        self.assertEqual(bounded_text(value, 814), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 813)

    def test_boundary_00815(self):
        value = "x" * 815
        self.assertEqual(bounded_text(value, 815), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 814)

    def test_boundary_00816(self):
        value = "x" * 816
        self.assertEqual(bounded_text(value, 816), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 815)

    def test_boundary_00817(self):
        value = "x" * 817
        self.assertEqual(bounded_text(value, 817), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 816)

    def test_boundary_00818(self):
        value = "x" * 818
        self.assertEqual(bounded_text(value, 818), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 817)

    def test_boundary_00819(self):
        value = "x" * 819
        self.assertEqual(bounded_text(value, 819), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 818)

    def test_boundary_00820(self):
        value = "x" * 820
        self.assertEqual(bounded_text(value, 820), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 819)

    def test_boundary_00821(self):
        value = "x" * 821
        self.assertEqual(bounded_text(value, 821), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 820)

    def test_boundary_00822(self):
        value = "x" * 822
        self.assertEqual(bounded_text(value, 822), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 821)

    def test_boundary_00823(self):
        value = "x" * 823
        self.assertEqual(bounded_text(value, 823), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 822)

    def test_boundary_00824(self):
        value = "x" * 824
        self.assertEqual(bounded_text(value, 824), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 823)

    def test_boundary_00825(self):
        value = "x" * 825
        self.assertEqual(bounded_text(value, 825), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 824)

    def test_boundary_00826(self):
        value = "x" * 826
        self.assertEqual(bounded_text(value, 826), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 825)

    def test_boundary_00827(self):
        value = "x" * 827
        self.assertEqual(bounded_text(value, 827), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 826)

    def test_boundary_00828(self):
        value = "x" * 828
        self.assertEqual(bounded_text(value, 828), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 827)

    def test_boundary_00829(self):
        value = "x" * 829
        self.assertEqual(bounded_text(value, 829), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 828)

    def test_boundary_00830(self):
        value = "x" * 830
        self.assertEqual(bounded_text(value, 830), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 829)

    def test_boundary_00831(self):
        value = "x" * 831
        self.assertEqual(bounded_text(value, 831), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 830)

    def test_boundary_00832(self):
        value = "x" * 832
        self.assertEqual(bounded_text(value, 832), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 831)

    def test_boundary_00833(self):
        value = "x" * 833
        self.assertEqual(bounded_text(value, 833), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 832)

    def test_boundary_00834(self):
        value = "x" * 834
        self.assertEqual(bounded_text(value, 834), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 833)

    def test_boundary_00835(self):
        value = "x" * 835
        self.assertEqual(bounded_text(value, 835), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 834)

    def test_boundary_00836(self):
        value = "x" * 836
        self.assertEqual(bounded_text(value, 836), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 835)

    def test_boundary_00837(self):
        value = "x" * 837
        self.assertEqual(bounded_text(value, 837), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 836)

    def test_boundary_00838(self):
        value = "x" * 838
        self.assertEqual(bounded_text(value, 838), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 837)

    def test_boundary_00839(self):
        value = "x" * 839
        self.assertEqual(bounded_text(value, 839), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 838)

    def test_boundary_00840(self):
        value = "x" * 840
        self.assertEqual(bounded_text(value, 840), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 839)

    def test_boundary_00841(self):
        value = "x" * 841
        self.assertEqual(bounded_text(value, 841), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 840)

    def test_boundary_00842(self):
        value = "x" * 842
        self.assertEqual(bounded_text(value, 842), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 841)

    def test_boundary_00843(self):
        value = "x" * 843
        self.assertEqual(bounded_text(value, 843), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 842)

    def test_boundary_00844(self):
        value = "x" * 844
        self.assertEqual(bounded_text(value, 844), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 843)

    def test_boundary_00845(self):
        value = "x" * 845
        self.assertEqual(bounded_text(value, 845), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 844)

    def test_boundary_00846(self):
        value = "x" * 846
        self.assertEqual(bounded_text(value, 846), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 845)

    def test_boundary_00847(self):
        value = "x" * 847
        self.assertEqual(bounded_text(value, 847), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 846)

    def test_boundary_00848(self):
        value = "x" * 848
        self.assertEqual(bounded_text(value, 848), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 847)

    def test_boundary_00849(self):
        value = "x" * 849
        self.assertEqual(bounded_text(value, 849), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 848)

    def test_boundary_00850(self):
        value = "x" * 850
        self.assertEqual(bounded_text(value, 850), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 849)

    def test_boundary_00851(self):
        value = "x" * 851
        self.assertEqual(bounded_text(value, 851), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 850)

    def test_boundary_00852(self):
        value = "x" * 852
        self.assertEqual(bounded_text(value, 852), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 851)

    def test_boundary_00853(self):
        value = "x" * 853
        self.assertEqual(bounded_text(value, 853), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 852)

    def test_boundary_00854(self):
        value = "x" * 854
        self.assertEqual(bounded_text(value, 854), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 853)

    def test_boundary_00855(self):
        value = "x" * 855
        self.assertEqual(bounded_text(value, 855), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 854)

    def test_boundary_00856(self):
        value = "x" * 856
        self.assertEqual(bounded_text(value, 856), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 855)

    def test_boundary_00857(self):
        value = "x" * 857
        self.assertEqual(bounded_text(value, 857), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 856)

    def test_boundary_00858(self):
        value = "x" * 858
        self.assertEqual(bounded_text(value, 858), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 857)

    def test_boundary_00859(self):
        value = "x" * 859
        self.assertEqual(bounded_text(value, 859), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 858)

    def test_boundary_00860(self):
        value = "x" * 860
        self.assertEqual(bounded_text(value, 860), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 859)

    def test_boundary_00861(self):
        value = "x" * 861
        self.assertEqual(bounded_text(value, 861), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 860)

    def test_boundary_00862(self):
        value = "x" * 862
        self.assertEqual(bounded_text(value, 862), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 861)

    def test_boundary_00863(self):
        value = "x" * 863
        self.assertEqual(bounded_text(value, 863), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 862)

    def test_boundary_00864(self):
        value = "x" * 864
        self.assertEqual(bounded_text(value, 864), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 863)

    def test_boundary_00865(self):
        value = "x" * 865
        self.assertEqual(bounded_text(value, 865), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 864)

    def test_boundary_00866(self):
        value = "x" * 866
        self.assertEqual(bounded_text(value, 866), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 865)

    def test_boundary_00867(self):
        value = "x" * 867
        self.assertEqual(bounded_text(value, 867), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 866)

    def test_boundary_00868(self):
        value = "x" * 868
        self.assertEqual(bounded_text(value, 868), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 867)

    def test_boundary_00869(self):
        value = "x" * 869
        self.assertEqual(bounded_text(value, 869), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 868)

    def test_boundary_00870(self):
        value = "x" * 870
        self.assertEqual(bounded_text(value, 870), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 869)

    def test_boundary_00871(self):
        value = "x" * 871
        self.assertEqual(bounded_text(value, 871), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 870)

    def test_boundary_00872(self):
        value = "x" * 872
        self.assertEqual(bounded_text(value, 872), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 871)

    def test_boundary_00873(self):
        value = "x" * 873
        self.assertEqual(bounded_text(value, 873), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 872)

    def test_boundary_00874(self):
        value = "x" * 874
        self.assertEqual(bounded_text(value, 874), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 873)

    def test_boundary_00875(self):
        value = "x" * 875
        self.assertEqual(bounded_text(value, 875), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 874)

    def test_boundary_00876(self):
        value = "x" * 876
        self.assertEqual(bounded_text(value, 876), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 875)

    def test_boundary_00877(self):
        value = "x" * 877
        self.assertEqual(bounded_text(value, 877), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 876)

    def test_boundary_00878(self):
        value = "x" * 878
        self.assertEqual(bounded_text(value, 878), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 877)

    def test_boundary_00879(self):
        value = "x" * 879
        self.assertEqual(bounded_text(value, 879), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 878)

    def test_boundary_00880(self):
        value = "x" * 880
        self.assertEqual(bounded_text(value, 880), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 879)

    def test_boundary_00881(self):
        value = "x" * 881
        self.assertEqual(bounded_text(value, 881), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 880)

    def test_boundary_00882(self):
        value = "x" * 882
        self.assertEqual(bounded_text(value, 882), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 881)

    def test_boundary_00883(self):
        value = "x" * 883
        self.assertEqual(bounded_text(value, 883), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 882)

    def test_boundary_00884(self):
        value = "x" * 884
        self.assertEqual(bounded_text(value, 884), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 883)

    def test_boundary_00885(self):
        value = "x" * 885
        self.assertEqual(bounded_text(value, 885), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 884)

    def test_boundary_00886(self):
        value = "x" * 886
        self.assertEqual(bounded_text(value, 886), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 885)

    def test_boundary_00887(self):
        value = "x" * 887
        self.assertEqual(bounded_text(value, 887), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 886)

    def test_boundary_00888(self):
        value = "x" * 888
        self.assertEqual(bounded_text(value, 888), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 887)

    def test_boundary_00889(self):
        value = "x" * 889
        self.assertEqual(bounded_text(value, 889), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 888)

    def test_boundary_00890(self):
        value = "x" * 890
        self.assertEqual(bounded_text(value, 890), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 889)

    def test_boundary_00891(self):
        value = "x" * 891
        self.assertEqual(bounded_text(value, 891), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 890)

    def test_boundary_00892(self):
        value = "x" * 892
        self.assertEqual(bounded_text(value, 892), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 891)

    def test_boundary_00893(self):
        value = "x" * 893
        self.assertEqual(bounded_text(value, 893), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 892)

    def test_boundary_00894(self):
        value = "x" * 894
        self.assertEqual(bounded_text(value, 894), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 893)

    def test_boundary_00895(self):
        value = "x" * 895
        self.assertEqual(bounded_text(value, 895), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 894)

    def test_boundary_00896(self):
        value = "x" * 896
        self.assertEqual(bounded_text(value, 896), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 895)

    def test_boundary_00897(self):
        value = "x" * 897
        self.assertEqual(bounded_text(value, 897), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 896)

    def test_boundary_00898(self):
        value = "x" * 898
        self.assertEqual(bounded_text(value, 898), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 897)

    def test_boundary_00899(self):
        value = "x" * 899
        self.assertEqual(bounded_text(value, 899), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 898)

    def test_boundary_00900(self):
        value = "x" * 900
        self.assertEqual(bounded_text(value, 900), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 899)

    def test_boundary_00901(self):
        value = "x" * 901
        self.assertEqual(bounded_text(value, 901), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 900)

    def test_boundary_00902(self):
        value = "x" * 902
        self.assertEqual(bounded_text(value, 902), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 901)

    def test_boundary_00903(self):
        value = "x" * 903
        self.assertEqual(bounded_text(value, 903), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 902)

    def test_boundary_00904(self):
        value = "x" * 904
        self.assertEqual(bounded_text(value, 904), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 903)

    def test_boundary_00905(self):
        value = "x" * 905
        self.assertEqual(bounded_text(value, 905), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 904)

    def test_boundary_00906(self):
        value = "x" * 906
        self.assertEqual(bounded_text(value, 906), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 905)

    def test_boundary_00907(self):
        value = "x" * 907
        self.assertEqual(bounded_text(value, 907), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 906)

    def test_boundary_00908(self):
        value = "x" * 908
        self.assertEqual(bounded_text(value, 908), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 907)

    def test_boundary_00909(self):
        value = "x" * 909
        self.assertEqual(bounded_text(value, 909), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 908)

    def test_boundary_00910(self):
        value = "x" * 910
        self.assertEqual(bounded_text(value, 910), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 909)

    def test_boundary_00911(self):
        value = "x" * 911
        self.assertEqual(bounded_text(value, 911), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 910)

    def test_boundary_00912(self):
        value = "x" * 912
        self.assertEqual(bounded_text(value, 912), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 911)

    def test_boundary_00913(self):
        value = "x" * 913
        self.assertEqual(bounded_text(value, 913), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 912)

    def test_boundary_00914(self):
        value = "x" * 914
        self.assertEqual(bounded_text(value, 914), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 913)

    def test_boundary_00915(self):
        value = "x" * 915
        self.assertEqual(bounded_text(value, 915), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 914)

    def test_boundary_00916(self):
        value = "x" * 916
        self.assertEqual(bounded_text(value, 916), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 915)

    def test_boundary_00917(self):
        value = "x" * 917
        self.assertEqual(bounded_text(value, 917), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 916)

    def test_boundary_00918(self):
        value = "x" * 918
        self.assertEqual(bounded_text(value, 918), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 917)

    def test_boundary_00919(self):
        value = "x" * 919
        self.assertEqual(bounded_text(value, 919), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 918)

    def test_boundary_00920(self):
        value = "x" * 920
        self.assertEqual(bounded_text(value, 920), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 919)

    def test_boundary_00921(self):
        value = "x" * 921
        self.assertEqual(bounded_text(value, 921), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 920)

    def test_boundary_00922(self):
        value = "x" * 922
        self.assertEqual(bounded_text(value, 922), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 921)

    def test_boundary_00923(self):
        value = "x" * 923
        self.assertEqual(bounded_text(value, 923), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 922)

    def test_boundary_00924(self):
        value = "x" * 924
        self.assertEqual(bounded_text(value, 924), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 923)

    def test_boundary_00925(self):
        value = "x" * 925
        self.assertEqual(bounded_text(value, 925), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 924)

    def test_boundary_00926(self):
        value = "x" * 926
        self.assertEqual(bounded_text(value, 926), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 925)

    def test_boundary_00927(self):
        value = "x" * 927
        self.assertEqual(bounded_text(value, 927), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 926)

    def test_boundary_00928(self):
        value = "x" * 928
        self.assertEqual(bounded_text(value, 928), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 927)

    def test_boundary_00929(self):
        value = "x" * 929
        self.assertEqual(bounded_text(value, 929), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 928)

    def test_boundary_00930(self):
        value = "x" * 930
        self.assertEqual(bounded_text(value, 930), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 929)

    def test_boundary_00931(self):
        value = "x" * 931
        self.assertEqual(bounded_text(value, 931), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 930)

    def test_boundary_00932(self):
        value = "x" * 932
        self.assertEqual(bounded_text(value, 932), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 931)

    def test_boundary_00933(self):
        value = "x" * 933
        self.assertEqual(bounded_text(value, 933), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 932)

    def test_boundary_00934(self):
        value = "x" * 934
        self.assertEqual(bounded_text(value, 934), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 933)

    def test_boundary_00935(self):
        value = "x" * 935
        self.assertEqual(bounded_text(value, 935), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 934)

    def test_boundary_00936(self):
        value = "x" * 936
        self.assertEqual(bounded_text(value, 936), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 935)

    def test_boundary_00937(self):
        value = "x" * 937
        self.assertEqual(bounded_text(value, 937), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 936)

    def test_boundary_00938(self):
        value = "x" * 938
        self.assertEqual(bounded_text(value, 938), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 937)

    def test_boundary_00939(self):
        value = "x" * 939
        self.assertEqual(bounded_text(value, 939), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 938)

    def test_boundary_00940(self):
        value = "x" * 940
        self.assertEqual(bounded_text(value, 940), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 939)

    def test_boundary_00941(self):
        value = "x" * 941
        self.assertEqual(bounded_text(value, 941), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 940)

    def test_boundary_00942(self):
        value = "x" * 942
        self.assertEqual(bounded_text(value, 942), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 941)

    def test_boundary_00943(self):
        value = "x" * 943
        self.assertEqual(bounded_text(value, 943), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 942)

    def test_boundary_00944(self):
        value = "x" * 944
        self.assertEqual(bounded_text(value, 944), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 943)

    def test_boundary_00945(self):
        value = "x" * 945
        self.assertEqual(bounded_text(value, 945), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 944)

    def test_boundary_00946(self):
        value = "x" * 946
        self.assertEqual(bounded_text(value, 946), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 945)

    def test_boundary_00947(self):
        value = "x" * 947
        self.assertEqual(bounded_text(value, 947), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 946)

    def test_boundary_00948(self):
        value = "x" * 948
        self.assertEqual(bounded_text(value, 948), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 947)

    def test_boundary_00949(self):
        value = "x" * 949
        self.assertEqual(bounded_text(value, 949), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 948)

    def test_boundary_00950(self):
        value = "x" * 950
        self.assertEqual(bounded_text(value, 950), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 949)

    def test_boundary_00951(self):
        value = "x" * 951
        self.assertEqual(bounded_text(value, 951), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 950)

    def test_boundary_00952(self):
        value = "x" * 952
        self.assertEqual(bounded_text(value, 952), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 951)

    def test_boundary_00953(self):
        value = "x" * 953
        self.assertEqual(bounded_text(value, 953), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 952)

    def test_boundary_00954(self):
        value = "x" * 954
        self.assertEqual(bounded_text(value, 954), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 953)

    def test_boundary_00955(self):
        value = "x" * 955
        self.assertEqual(bounded_text(value, 955), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 954)

    def test_boundary_00956(self):
        value = "x" * 956
        self.assertEqual(bounded_text(value, 956), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 955)

    def test_boundary_00957(self):
        value = "x" * 957
        self.assertEqual(bounded_text(value, 957), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 956)

    def test_boundary_00958(self):
        value = "x" * 958
        self.assertEqual(bounded_text(value, 958), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 957)

    def test_boundary_00959(self):
        value = "x" * 959
        self.assertEqual(bounded_text(value, 959), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 958)

    def test_boundary_00960(self):
        value = "x" * 960
        self.assertEqual(bounded_text(value, 960), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 959)

    def test_boundary_00961(self):
        value = "x" * 961
        self.assertEqual(bounded_text(value, 961), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 960)

    def test_boundary_00962(self):
        value = "x" * 962
        self.assertEqual(bounded_text(value, 962), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 961)

    def test_boundary_00963(self):
        value = "x" * 963
        self.assertEqual(bounded_text(value, 963), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 962)

    def test_boundary_00964(self):
        value = "x" * 964
        self.assertEqual(bounded_text(value, 964), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 963)

    def test_boundary_00965(self):
        value = "x" * 965
        self.assertEqual(bounded_text(value, 965), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 964)

    def test_boundary_00966(self):
        value = "x" * 966
        self.assertEqual(bounded_text(value, 966), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 965)

    def test_boundary_00967(self):
        value = "x" * 967
        self.assertEqual(bounded_text(value, 967), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 966)

    def test_boundary_00968(self):
        value = "x" * 968
        self.assertEqual(bounded_text(value, 968), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 967)

    def test_boundary_00969(self):
        value = "x" * 969
        self.assertEqual(bounded_text(value, 969), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 968)

    def test_boundary_00970(self):
        value = "x" * 970
        self.assertEqual(bounded_text(value, 970), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 969)

    def test_boundary_00971(self):
        value = "x" * 971
        self.assertEqual(bounded_text(value, 971), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 970)

    def test_boundary_00972(self):
        value = "x" * 972
        self.assertEqual(bounded_text(value, 972), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 971)

    def test_boundary_00973(self):
        value = "x" * 973
        self.assertEqual(bounded_text(value, 973), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 972)

    def test_boundary_00974(self):
        value = "x" * 974
        self.assertEqual(bounded_text(value, 974), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 973)

    def test_boundary_00975(self):
        value = "x" * 975
        self.assertEqual(bounded_text(value, 975), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 974)

    def test_boundary_00976(self):
        value = "x" * 976
        self.assertEqual(bounded_text(value, 976), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 975)

    def test_boundary_00977(self):
        value = "x" * 977
        self.assertEqual(bounded_text(value, 977), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 976)

    def test_boundary_00978(self):
        value = "x" * 978
        self.assertEqual(bounded_text(value, 978), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 977)

    def test_boundary_00979(self):
        value = "x" * 979
        self.assertEqual(bounded_text(value, 979), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 978)

    def test_boundary_00980(self):
        value = "x" * 980
        self.assertEqual(bounded_text(value, 980), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 979)

    def test_boundary_00981(self):
        value = "x" * 981
        self.assertEqual(bounded_text(value, 981), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 980)

    def test_boundary_00982(self):
        value = "x" * 982
        self.assertEqual(bounded_text(value, 982), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 981)

    def test_boundary_00983(self):
        value = "x" * 983
        self.assertEqual(bounded_text(value, 983), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 982)

    def test_boundary_00984(self):
        value = "x" * 984
        self.assertEqual(bounded_text(value, 984), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 983)

    def test_boundary_00985(self):
        value = "x" * 985
        self.assertEqual(bounded_text(value, 985), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 984)

    def test_boundary_00986(self):
        value = "x" * 986
        self.assertEqual(bounded_text(value, 986), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 985)

    def test_boundary_00987(self):
        value = "x" * 987
        self.assertEqual(bounded_text(value, 987), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 986)

    def test_boundary_00988(self):
        value = "x" * 988
        self.assertEqual(bounded_text(value, 988), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 987)

    def test_boundary_00989(self):
        value = "x" * 989
        self.assertEqual(bounded_text(value, 989), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 988)

    def test_boundary_00990(self):
        value = "x" * 990
        self.assertEqual(bounded_text(value, 990), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 989)

    def test_boundary_00991(self):
        value = "x" * 991
        self.assertEqual(bounded_text(value, 991), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 990)

    def test_boundary_00992(self):
        value = "x" * 992
        self.assertEqual(bounded_text(value, 992), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 991)

    def test_boundary_00993(self):
        value = "x" * 993
        self.assertEqual(bounded_text(value, 993), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 992)

    def test_boundary_00994(self):
        value = "x" * 994
        self.assertEqual(bounded_text(value, 994), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 993)

    def test_boundary_00995(self):
        value = "x" * 995
        self.assertEqual(bounded_text(value, 995), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 994)

    def test_boundary_00996(self):
        value = "x" * 996
        self.assertEqual(bounded_text(value, 996), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 995)

    def test_boundary_00997(self):
        value = "x" * 997
        self.assertEqual(bounded_text(value, 997), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 996)

    def test_boundary_00998(self):
        value = "x" * 998
        self.assertEqual(bounded_text(value, 998), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 997)

    def test_boundary_00999(self):
        value = "x" * 999
        self.assertEqual(bounded_text(value, 999), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 998)

    def test_boundary_01000(self):
        value = "x" * 1000
        self.assertEqual(bounded_text(value, 1000), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 999)

    def test_boundary_01001(self):
        value = "x" * 1001
        self.assertEqual(bounded_text(value, 1001), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1000)

    def test_boundary_01002(self):
        value = "x" * 1002
        self.assertEqual(bounded_text(value, 1002), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1001)

    def test_boundary_01003(self):
        value = "x" * 1003
        self.assertEqual(bounded_text(value, 1003), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1002)

    def test_boundary_01004(self):
        value = "x" * 1004
        self.assertEqual(bounded_text(value, 1004), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1003)

    def test_boundary_01005(self):
        value = "x" * 1005
        self.assertEqual(bounded_text(value, 1005), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1004)

    def test_boundary_01006(self):
        value = "x" * 1006
        self.assertEqual(bounded_text(value, 1006), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1005)

    def test_boundary_01007(self):
        value = "x" * 1007
        self.assertEqual(bounded_text(value, 1007), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1006)

    def test_boundary_01008(self):
        value = "x" * 1008
        self.assertEqual(bounded_text(value, 1008), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1007)

    def test_boundary_01009(self):
        value = "x" * 1009
        self.assertEqual(bounded_text(value, 1009), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1008)

    def test_boundary_01010(self):
        value = "x" * 1010
        self.assertEqual(bounded_text(value, 1010), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1009)

    def test_boundary_01011(self):
        value = "x" * 1011
        self.assertEqual(bounded_text(value, 1011), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1010)

    def test_boundary_01012(self):
        value = "x" * 1012
        self.assertEqual(bounded_text(value, 1012), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1011)

    def test_boundary_01013(self):
        value = "x" * 1013
        self.assertEqual(bounded_text(value, 1013), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1012)

    def test_boundary_01014(self):
        value = "x" * 1014
        self.assertEqual(bounded_text(value, 1014), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1013)

    def test_boundary_01015(self):
        value = "x" * 1015
        self.assertEqual(bounded_text(value, 1015), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1014)

    def test_boundary_01016(self):
        value = "x" * 1016
        self.assertEqual(bounded_text(value, 1016), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1015)

    def test_boundary_01017(self):
        value = "x" * 1017
        self.assertEqual(bounded_text(value, 1017), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1016)

    def test_boundary_01018(self):
        value = "x" * 1018
        self.assertEqual(bounded_text(value, 1018), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1017)

    def test_boundary_01019(self):
        value = "x" * 1019
        self.assertEqual(bounded_text(value, 1019), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1018)

    def test_boundary_01020(self):
        value = "x" * 1020
        self.assertEqual(bounded_text(value, 1020), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1019)

    def test_boundary_01021(self):
        value = "x" * 1021
        self.assertEqual(bounded_text(value, 1021), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1020)

    def test_boundary_01022(self):
        value = "x" * 1022
        self.assertEqual(bounded_text(value, 1022), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1021)

    def test_boundary_01023(self):
        value = "x" * 1023
        self.assertEqual(bounded_text(value, 1023), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1022)

    def test_boundary_01024(self):
        value = "x" * 1024
        self.assertEqual(bounded_text(value, 1024), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1023)

    def test_boundary_01025(self):
        value = "x" * 1025
        self.assertEqual(bounded_text(value, 1025), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1024)

    def test_boundary_01026(self):
        value = "x" * 1026
        self.assertEqual(bounded_text(value, 1026), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1025)

    def test_boundary_01027(self):
        value = "x" * 1027
        self.assertEqual(bounded_text(value, 1027), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1026)

    def test_boundary_01028(self):
        value = "x" * 1028
        self.assertEqual(bounded_text(value, 1028), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1027)

    def test_boundary_01029(self):
        value = "x" * 1029
        self.assertEqual(bounded_text(value, 1029), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1028)

    def test_boundary_01030(self):
        value = "x" * 1030
        self.assertEqual(bounded_text(value, 1030), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1029)

    def test_boundary_01031(self):
        value = "x" * 1031
        self.assertEqual(bounded_text(value, 1031), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1030)

    def test_boundary_01032(self):
        value = "x" * 1032
        self.assertEqual(bounded_text(value, 1032), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1031)

    def test_boundary_01033(self):
        value = "x" * 1033
        self.assertEqual(bounded_text(value, 1033), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1032)

    def test_boundary_01034(self):
        value = "x" * 1034
        self.assertEqual(bounded_text(value, 1034), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1033)

    def test_boundary_01035(self):
        value = "x" * 1035
        self.assertEqual(bounded_text(value, 1035), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1034)

    def test_boundary_01036(self):
        value = "x" * 1036
        self.assertEqual(bounded_text(value, 1036), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1035)

    def test_boundary_01037(self):
        value = "x" * 1037
        self.assertEqual(bounded_text(value, 1037), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1036)

    def test_boundary_01038(self):
        value = "x" * 1038
        self.assertEqual(bounded_text(value, 1038), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1037)

    def test_boundary_01039(self):
        value = "x" * 1039
        self.assertEqual(bounded_text(value, 1039), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1038)

    def test_boundary_01040(self):
        value = "x" * 1040
        self.assertEqual(bounded_text(value, 1040), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1039)

    def test_boundary_01041(self):
        value = "x" * 1041
        self.assertEqual(bounded_text(value, 1041), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1040)

    def test_boundary_01042(self):
        value = "x" * 1042
        self.assertEqual(bounded_text(value, 1042), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1041)

    def test_boundary_01043(self):
        value = "x" * 1043
        self.assertEqual(bounded_text(value, 1043), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1042)

    def test_boundary_01044(self):
        value = "x" * 1044
        self.assertEqual(bounded_text(value, 1044), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1043)

    def test_boundary_01045(self):
        value = "x" * 1045
        self.assertEqual(bounded_text(value, 1045), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1044)

    def test_boundary_01046(self):
        value = "x" * 1046
        self.assertEqual(bounded_text(value, 1046), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1045)

    def test_boundary_01047(self):
        value = "x" * 1047
        self.assertEqual(bounded_text(value, 1047), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1046)

    def test_boundary_01048(self):
        value = "x" * 1048
        self.assertEqual(bounded_text(value, 1048), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1047)

    def test_boundary_01049(self):
        value = "x" * 1049
        self.assertEqual(bounded_text(value, 1049), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1048)

    def test_boundary_01050(self):
        value = "x" * 1050
        self.assertEqual(bounded_text(value, 1050), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1049)

    def test_boundary_01051(self):
        value = "x" * 1051
        self.assertEqual(bounded_text(value, 1051), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1050)

    def test_boundary_01052(self):
        value = "x" * 1052
        self.assertEqual(bounded_text(value, 1052), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1051)

    def test_boundary_01053(self):
        value = "x" * 1053
        self.assertEqual(bounded_text(value, 1053), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1052)

    def test_boundary_01054(self):
        value = "x" * 1054
        self.assertEqual(bounded_text(value, 1054), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1053)

    def test_boundary_01055(self):
        value = "x" * 1055
        self.assertEqual(bounded_text(value, 1055), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1054)

    def test_boundary_01056(self):
        value = "x" * 1056
        self.assertEqual(bounded_text(value, 1056), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1055)

    def test_boundary_01057(self):
        value = "x" * 1057
        self.assertEqual(bounded_text(value, 1057), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1056)

    def test_boundary_01058(self):
        value = "x" * 1058
        self.assertEqual(bounded_text(value, 1058), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1057)

    def test_boundary_01059(self):
        value = "x" * 1059
        self.assertEqual(bounded_text(value, 1059), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1058)

    def test_boundary_01060(self):
        value = "x" * 1060
        self.assertEqual(bounded_text(value, 1060), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1059)

    def test_boundary_01061(self):
        value = "x" * 1061
        self.assertEqual(bounded_text(value, 1061), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1060)

    def test_boundary_01062(self):
        value = "x" * 1062
        self.assertEqual(bounded_text(value, 1062), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1061)

    def test_boundary_01063(self):
        value = "x" * 1063
        self.assertEqual(bounded_text(value, 1063), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1062)

    def test_boundary_01064(self):
        value = "x" * 1064
        self.assertEqual(bounded_text(value, 1064), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1063)

    def test_boundary_01065(self):
        value = "x" * 1065
        self.assertEqual(bounded_text(value, 1065), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1064)

    def test_boundary_01066(self):
        value = "x" * 1066
        self.assertEqual(bounded_text(value, 1066), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1065)

    def test_boundary_01067(self):
        value = "x" * 1067
        self.assertEqual(bounded_text(value, 1067), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1066)

    def test_boundary_01068(self):
        value = "x" * 1068
        self.assertEqual(bounded_text(value, 1068), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1067)

    def test_boundary_01069(self):
        value = "x" * 1069
        self.assertEqual(bounded_text(value, 1069), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1068)

    def test_boundary_01070(self):
        value = "x" * 1070
        self.assertEqual(bounded_text(value, 1070), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1069)

    def test_boundary_01071(self):
        value = "x" * 1071
        self.assertEqual(bounded_text(value, 1071), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1070)

    def test_boundary_01072(self):
        value = "x" * 1072
        self.assertEqual(bounded_text(value, 1072), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1071)

    def test_boundary_01073(self):
        value = "x" * 1073
        self.assertEqual(bounded_text(value, 1073), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1072)

    def test_boundary_01074(self):
        value = "x" * 1074
        self.assertEqual(bounded_text(value, 1074), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1073)

    def test_boundary_01075(self):
        value = "x" * 1075
        self.assertEqual(bounded_text(value, 1075), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1074)

    def test_boundary_01076(self):
        value = "x" * 1076
        self.assertEqual(bounded_text(value, 1076), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1075)

    def test_boundary_01077(self):
        value = "x" * 1077
        self.assertEqual(bounded_text(value, 1077), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1076)

    def test_boundary_01078(self):
        value = "x" * 1078
        self.assertEqual(bounded_text(value, 1078), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1077)

    def test_boundary_01079(self):
        value = "x" * 1079
        self.assertEqual(bounded_text(value, 1079), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1078)

    def test_boundary_01080(self):
        value = "x" * 1080
        self.assertEqual(bounded_text(value, 1080), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1079)

    def test_boundary_01081(self):
        value = "x" * 1081
        self.assertEqual(bounded_text(value, 1081), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1080)

    def test_boundary_01082(self):
        value = "x" * 1082
        self.assertEqual(bounded_text(value, 1082), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1081)

    def test_boundary_01083(self):
        value = "x" * 1083
        self.assertEqual(bounded_text(value, 1083), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1082)

    def test_boundary_01084(self):
        value = "x" * 1084
        self.assertEqual(bounded_text(value, 1084), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1083)

    def test_boundary_01085(self):
        value = "x" * 1085
        self.assertEqual(bounded_text(value, 1085), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1084)

    def test_boundary_01086(self):
        value = "x" * 1086
        self.assertEqual(bounded_text(value, 1086), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1085)

    def test_boundary_01087(self):
        value = "x" * 1087
        self.assertEqual(bounded_text(value, 1087), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1086)

    def test_boundary_01088(self):
        value = "x" * 1088
        self.assertEqual(bounded_text(value, 1088), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1087)

    def test_boundary_01089(self):
        value = "x" * 1089
        self.assertEqual(bounded_text(value, 1089), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1088)

    def test_boundary_01090(self):
        value = "x" * 1090
        self.assertEqual(bounded_text(value, 1090), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1089)

    def test_boundary_01091(self):
        value = "x" * 1091
        self.assertEqual(bounded_text(value, 1091), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1090)

    def test_boundary_01092(self):
        value = "x" * 1092
        self.assertEqual(bounded_text(value, 1092), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1091)

    def test_boundary_01093(self):
        value = "x" * 1093
        self.assertEqual(bounded_text(value, 1093), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1092)

    def test_boundary_01094(self):
        value = "x" * 1094
        self.assertEqual(bounded_text(value, 1094), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1093)

    def test_boundary_01095(self):
        value = "x" * 1095
        self.assertEqual(bounded_text(value, 1095), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1094)

    def test_boundary_01096(self):
        value = "x" * 1096
        self.assertEqual(bounded_text(value, 1096), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1095)

    def test_boundary_01097(self):
        value = "x" * 1097
        self.assertEqual(bounded_text(value, 1097), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1096)

    def test_boundary_01098(self):
        value = "x" * 1098
        self.assertEqual(bounded_text(value, 1098), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1097)

    def test_boundary_01099(self):
        value = "x" * 1099
        self.assertEqual(bounded_text(value, 1099), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1098)

    def test_boundary_01100(self):
        value = "x" * 1100
        self.assertEqual(bounded_text(value, 1100), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1099)

    def test_boundary_01101(self):
        value = "x" * 1101
        self.assertEqual(bounded_text(value, 1101), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1100)

    def test_boundary_01102(self):
        value = "x" * 1102
        self.assertEqual(bounded_text(value, 1102), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1101)

    def test_boundary_01103(self):
        value = "x" * 1103
        self.assertEqual(bounded_text(value, 1103), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1102)

    def test_boundary_01104(self):
        value = "x" * 1104
        self.assertEqual(bounded_text(value, 1104), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1103)

    def test_boundary_01105(self):
        value = "x" * 1105
        self.assertEqual(bounded_text(value, 1105), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1104)

    def test_boundary_01106(self):
        value = "x" * 1106
        self.assertEqual(bounded_text(value, 1106), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1105)

    def test_boundary_01107(self):
        value = "x" * 1107
        self.assertEqual(bounded_text(value, 1107), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1106)

    def test_boundary_01108(self):
        value = "x" * 1108
        self.assertEqual(bounded_text(value, 1108), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1107)

    def test_boundary_01109(self):
        value = "x" * 1109
        self.assertEqual(bounded_text(value, 1109), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1108)

    def test_boundary_01110(self):
        value = "x" * 1110
        self.assertEqual(bounded_text(value, 1110), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1109)

    def test_boundary_01111(self):
        value = "x" * 1111
        self.assertEqual(bounded_text(value, 1111), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1110)

    def test_boundary_01112(self):
        value = "x" * 1112
        self.assertEqual(bounded_text(value, 1112), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1111)

    def test_boundary_01113(self):
        value = "x" * 1113
        self.assertEqual(bounded_text(value, 1113), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1112)

    def test_boundary_01114(self):
        value = "x" * 1114
        self.assertEqual(bounded_text(value, 1114), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1113)

    def test_boundary_01115(self):
        value = "x" * 1115
        self.assertEqual(bounded_text(value, 1115), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1114)

    def test_boundary_01116(self):
        value = "x" * 1116
        self.assertEqual(bounded_text(value, 1116), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1115)

    def test_boundary_01117(self):
        value = "x" * 1117
        self.assertEqual(bounded_text(value, 1117), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1116)

    def test_boundary_01118(self):
        value = "x" * 1118
        self.assertEqual(bounded_text(value, 1118), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1117)

    def test_boundary_01119(self):
        value = "x" * 1119
        self.assertEqual(bounded_text(value, 1119), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1118)

    def test_boundary_01120(self):
        value = "x" * 1120
        self.assertEqual(bounded_text(value, 1120), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1119)

    def test_boundary_01121(self):
        value = "x" * 1121
        self.assertEqual(bounded_text(value, 1121), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1120)

    def test_boundary_01122(self):
        value = "x" * 1122
        self.assertEqual(bounded_text(value, 1122), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1121)

    def test_boundary_01123(self):
        value = "x" * 1123
        self.assertEqual(bounded_text(value, 1123), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1122)

    def test_boundary_01124(self):
        value = "x" * 1124
        self.assertEqual(bounded_text(value, 1124), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1123)

    def test_boundary_01125(self):
        value = "x" * 1125
        self.assertEqual(bounded_text(value, 1125), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1124)

    def test_boundary_01126(self):
        value = "x" * 1126
        self.assertEqual(bounded_text(value, 1126), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1125)

    def test_boundary_01127(self):
        value = "x" * 1127
        self.assertEqual(bounded_text(value, 1127), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1126)

    def test_boundary_01128(self):
        value = "x" * 1128
        self.assertEqual(bounded_text(value, 1128), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1127)

    def test_boundary_01129(self):
        value = "x" * 1129
        self.assertEqual(bounded_text(value, 1129), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1128)

    def test_boundary_01130(self):
        value = "x" * 1130
        self.assertEqual(bounded_text(value, 1130), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1129)

    def test_boundary_01131(self):
        value = "x" * 1131
        self.assertEqual(bounded_text(value, 1131), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1130)

    def test_boundary_01132(self):
        value = "x" * 1132
        self.assertEqual(bounded_text(value, 1132), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1131)

    def test_boundary_01133(self):
        value = "x" * 1133
        self.assertEqual(bounded_text(value, 1133), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1132)

    def test_boundary_01134(self):
        value = "x" * 1134
        self.assertEqual(bounded_text(value, 1134), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1133)

    def test_boundary_01135(self):
        value = "x" * 1135
        self.assertEqual(bounded_text(value, 1135), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1134)

    def test_boundary_01136(self):
        value = "x" * 1136
        self.assertEqual(bounded_text(value, 1136), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1135)

    def test_boundary_01137(self):
        value = "x" * 1137
        self.assertEqual(bounded_text(value, 1137), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1136)

    def test_boundary_01138(self):
        value = "x" * 1138
        self.assertEqual(bounded_text(value, 1138), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1137)

    def test_boundary_01139(self):
        value = "x" * 1139
        self.assertEqual(bounded_text(value, 1139), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1138)

    def test_boundary_01140(self):
        value = "x" * 1140
        self.assertEqual(bounded_text(value, 1140), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1139)

    def test_boundary_01141(self):
        value = "x" * 1141
        self.assertEqual(bounded_text(value, 1141), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1140)

    def test_boundary_01142(self):
        value = "x" * 1142
        self.assertEqual(bounded_text(value, 1142), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1141)

    def test_boundary_01143(self):
        value = "x" * 1143
        self.assertEqual(bounded_text(value, 1143), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1142)

    def test_boundary_01144(self):
        value = "x" * 1144
        self.assertEqual(bounded_text(value, 1144), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1143)

    def test_boundary_01145(self):
        value = "x" * 1145
        self.assertEqual(bounded_text(value, 1145), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1144)

    def test_boundary_01146(self):
        value = "x" * 1146
        self.assertEqual(bounded_text(value, 1146), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1145)

    def test_boundary_01147(self):
        value = "x" * 1147
        self.assertEqual(bounded_text(value, 1147), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1146)

    def test_boundary_01148(self):
        value = "x" * 1148
        self.assertEqual(bounded_text(value, 1148), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1147)

    def test_boundary_01149(self):
        value = "x" * 1149
        self.assertEqual(bounded_text(value, 1149), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1148)

    def test_boundary_01150(self):
        value = "x" * 1150
        self.assertEqual(bounded_text(value, 1150), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1149)

    def test_boundary_01151(self):
        value = "x" * 1151
        self.assertEqual(bounded_text(value, 1151), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1150)

    def test_boundary_01152(self):
        value = "x" * 1152
        self.assertEqual(bounded_text(value, 1152), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1151)

    def test_boundary_01153(self):
        value = "x" * 1153
        self.assertEqual(bounded_text(value, 1153), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1152)

    def test_boundary_01154(self):
        value = "x" * 1154
        self.assertEqual(bounded_text(value, 1154), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1153)

    def test_boundary_01155(self):
        value = "x" * 1155
        self.assertEqual(bounded_text(value, 1155), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1154)

    def test_boundary_01156(self):
        value = "x" * 1156
        self.assertEqual(bounded_text(value, 1156), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1155)

    def test_boundary_01157(self):
        value = "x" * 1157
        self.assertEqual(bounded_text(value, 1157), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1156)

    def test_boundary_01158(self):
        value = "x" * 1158
        self.assertEqual(bounded_text(value, 1158), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1157)

    def test_boundary_01159(self):
        value = "x" * 1159
        self.assertEqual(bounded_text(value, 1159), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1158)

    def test_boundary_01160(self):
        value = "x" * 1160
        self.assertEqual(bounded_text(value, 1160), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1159)

    def test_boundary_01161(self):
        value = "x" * 1161
        self.assertEqual(bounded_text(value, 1161), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1160)

    def test_boundary_01162(self):
        value = "x" * 1162
        self.assertEqual(bounded_text(value, 1162), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1161)

    def test_boundary_01163(self):
        value = "x" * 1163
        self.assertEqual(bounded_text(value, 1163), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1162)

    def test_boundary_01164(self):
        value = "x" * 1164
        self.assertEqual(bounded_text(value, 1164), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1163)

    def test_boundary_01165(self):
        value = "x" * 1165
        self.assertEqual(bounded_text(value, 1165), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1164)

    def test_boundary_01166(self):
        value = "x" * 1166
        self.assertEqual(bounded_text(value, 1166), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1165)

    def test_boundary_01167(self):
        value = "x" * 1167
        self.assertEqual(bounded_text(value, 1167), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1166)

    def test_boundary_01168(self):
        value = "x" * 1168
        self.assertEqual(bounded_text(value, 1168), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1167)

    def test_boundary_01169(self):
        value = "x" * 1169
        self.assertEqual(bounded_text(value, 1169), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1168)

    def test_boundary_01170(self):
        value = "x" * 1170
        self.assertEqual(bounded_text(value, 1170), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1169)

    def test_boundary_01171(self):
        value = "x" * 1171
        self.assertEqual(bounded_text(value, 1171), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1170)

    def test_boundary_01172(self):
        value = "x" * 1172
        self.assertEqual(bounded_text(value, 1172), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1171)

    def test_boundary_01173(self):
        value = "x" * 1173
        self.assertEqual(bounded_text(value, 1173), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1172)

    def test_boundary_01174(self):
        value = "x" * 1174
        self.assertEqual(bounded_text(value, 1174), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1173)

    def test_boundary_01175(self):
        value = "x" * 1175
        self.assertEqual(bounded_text(value, 1175), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1174)

    def test_boundary_01176(self):
        value = "x" * 1176
        self.assertEqual(bounded_text(value, 1176), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1175)

    def test_boundary_01177(self):
        value = "x" * 1177
        self.assertEqual(bounded_text(value, 1177), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1176)

    def test_boundary_01178(self):
        value = "x" * 1178
        self.assertEqual(bounded_text(value, 1178), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1177)

    def test_boundary_01179(self):
        value = "x" * 1179
        self.assertEqual(bounded_text(value, 1179), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1178)

    def test_boundary_01180(self):
        value = "x" * 1180
        self.assertEqual(bounded_text(value, 1180), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1179)

    def test_boundary_01181(self):
        value = "x" * 1181
        self.assertEqual(bounded_text(value, 1181), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1180)

    def test_boundary_01182(self):
        value = "x" * 1182
        self.assertEqual(bounded_text(value, 1182), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1181)

    def test_boundary_01183(self):
        value = "x" * 1183
        self.assertEqual(bounded_text(value, 1183), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1182)

    def test_boundary_01184(self):
        value = "x" * 1184
        self.assertEqual(bounded_text(value, 1184), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1183)

    def test_boundary_01185(self):
        value = "x" * 1185
        self.assertEqual(bounded_text(value, 1185), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1184)

    def test_boundary_01186(self):
        value = "x" * 1186
        self.assertEqual(bounded_text(value, 1186), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1185)

    def test_boundary_01187(self):
        value = "x" * 1187
        self.assertEqual(bounded_text(value, 1187), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1186)

    def test_boundary_01188(self):
        value = "x" * 1188
        self.assertEqual(bounded_text(value, 1188), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1187)

    def test_boundary_01189(self):
        value = "x" * 1189
        self.assertEqual(bounded_text(value, 1189), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1188)

    def test_boundary_01190(self):
        value = "x" * 1190
        self.assertEqual(bounded_text(value, 1190), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1189)

    def test_boundary_01191(self):
        value = "x" * 1191
        self.assertEqual(bounded_text(value, 1191), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1190)

    def test_boundary_01192(self):
        value = "x" * 1192
        self.assertEqual(bounded_text(value, 1192), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1191)

    def test_boundary_01193(self):
        value = "x" * 1193
        self.assertEqual(bounded_text(value, 1193), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1192)

    def test_boundary_01194(self):
        value = "x" * 1194
        self.assertEqual(bounded_text(value, 1194), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1193)

    def test_boundary_01195(self):
        value = "x" * 1195
        self.assertEqual(bounded_text(value, 1195), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1194)

    def test_boundary_01196(self):
        value = "x" * 1196
        self.assertEqual(bounded_text(value, 1196), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1195)

    def test_boundary_01197(self):
        value = "x" * 1197
        self.assertEqual(bounded_text(value, 1197), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1196)

    def test_boundary_01198(self):
        value = "x" * 1198
        self.assertEqual(bounded_text(value, 1198), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1197)

    def test_boundary_01199(self):
        value = "x" * 1199
        self.assertEqual(bounded_text(value, 1199), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1198)

    def test_boundary_01200(self):
        value = "x" * 1200
        self.assertEqual(bounded_text(value, 1200), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1199)

