"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_08001(self):
        value = "x" * 8001
        self.assertEqual(bounded_text(value, 8001), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8000)

    def test_boundary_08002(self):
        value = "x" * 8002
        self.assertEqual(bounded_text(value, 8002), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8001)

    def test_boundary_08003(self):
        value = "x" * 8003
        self.assertEqual(bounded_text(value, 8003), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8002)

    def test_boundary_08004(self):
        value = "x" * 8004
        self.assertEqual(bounded_text(value, 8004), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8003)

    def test_boundary_08005(self):
        value = "x" * 8005
        self.assertEqual(bounded_text(value, 8005), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8004)

    def test_boundary_08006(self):
        value = "x" * 8006
        self.assertEqual(bounded_text(value, 8006), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8005)

    def test_boundary_08007(self):
        value = "x" * 8007
        self.assertEqual(bounded_text(value, 8007), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8006)

    def test_boundary_08008(self):
        value = "x" * 8008
        self.assertEqual(bounded_text(value, 8008), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8007)

    def test_boundary_08009(self):
        value = "x" * 8009
        self.assertEqual(bounded_text(value, 8009), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8008)

    def test_boundary_08010(self):
        value = "x" * 8010
        self.assertEqual(bounded_text(value, 8010), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8009)

    def test_boundary_08011(self):
        value = "x" * 8011
        self.assertEqual(bounded_text(value, 8011), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8010)

    def test_boundary_08012(self):
        value = "x" * 8012
        self.assertEqual(bounded_text(value, 8012), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8011)

    def test_boundary_08013(self):
        value = "x" * 8013
        self.assertEqual(bounded_text(value, 8013), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8012)

    def test_boundary_08014(self):
        value = "x" * 8014
        self.assertEqual(bounded_text(value, 8014), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8013)

    def test_boundary_08015(self):
        value = "x" * 8015
        self.assertEqual(bounded_text(value, 8015), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8014)

    def test_boundary_08016(self):
        value = "x" * 8016
        self.assertEqual(bounded_text(value, 8016), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8015)

    def test_boundary_08017(self):
        value = "x" * 8017
        self.assertEqual(bounded_text(value, 8017), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8016)

    def test_boundary_08018(self):
        value = "x" * 8018
        self.assertEqual(bounded_text(value, 8018), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8017)

    def test_boundary_08019(self):
        value = "x" * 8019
        self.assertEqual(bounded_text(value, 8019), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8018)

    def test_boundary_08020(self):
        value = "x" * 8020
        self.assertEqual(bounded_text(value, 8020), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8019)

    def test_boundary_08021(self):
        value = "x" * 8021
        self.assertEqual(bounded_text(value, 8021), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8020)

    def test_boundary_08022(self):
        value = "x" * 8022
        self.assertEqual(bounded_text(value, 8022), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8021)

    def test_boundary_08023(self):
        value = "x" * 8023
        self.assertEqual(bounded_text(value, 8023), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8022)

    def test_boundary_08024(self):
        value = "x" * 8024
        self.assertEqual(bounded_text(value, 8024), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8023)

    def test_boundary_08025(self):
        value = "x" * 8025
        self.assertEqual(bounded_text(value, 8025), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8024)

    def test_boundary_08026(self):
        value = "x" * 8026
        self.assertEqual(bounded_text(value, 8026), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8025)

    def test_boundary_08027(self):
        value = "x" * 8027
        self.assertEqual(bounded_text(value, 8027), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8026)

    def test_boundary_08028(self):
        value = "x" * 8028
        self.assertEqual(bounded_text(value, 8028), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8027)

    def test_boundary_08029(self):
        value = "x" * 8029
        self.assertEqual(bounded_text(value, 8029), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8028)

    def test_boundary_08030(self):
        value = "x" * 8030
        self.assertEqual(bounded_text(value, 8030), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8029)

    def test_boundary_08031(self):
        value = "x" * 8031
        self.assertEqual(bounded_text(value, 8031), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8030)

    def test_boundary_08032(self):
        value = "x" * 8032
        self.assertEqual(bounded_text(value, 8032), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8031)

    def test_boundary_08033(self):
        value = "x" * 8033
        self.assertEqual(bounded_text(value, 8033), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8032)

    def test_boundary_08034(self):
        value = "x" * 8034
        self.assertEqual(bounded_text(value, 8034), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8033)

    def test_boundary_08035(self):
        value = "x" * 8035
        self.assertEqual(bounded_text(value, 8035), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8034)

    def test_boundary_08036(self):
        value = "x" * 8036
        self.assertEqual(bounded_text(value, 8036), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8035)

    def test_boundary_08037(self):
        value = "x" * 8037
        self.assertEqual(bounded_text(value, 8037), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8036)

    def test_boundary_08038(self):
        value = "x" * 8038
        self.assertEqual(bounded_text(value, 8038), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8037)

    def test_boundary_08039(self):
        value = "x" * 8039
        self.assertEqual(bounded_text(value, 8039), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8038)

    def test_boundary_08040(self):
        value = "x" * 8040
        self.assertEqual(bounded_text(value, 8040), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8039)

    def test_boundary_08041(self):
        value = "x" * 8041
        self.assertEqual(bounded_text(value, 8041), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8040)

    def test_boundary_08042(self):
        value = "x" * 8042
        self.assertEqual(bounded_text(value, 8042), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8041)

    def test_boundary_08043(self):
        value = "x" * 8043
        self.assertEqual(bounded_text(value, 8043), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8042)

    def test_boundary_08044(self):
        value = "x" * 8044
        self.assertEqual(bounded_text(value, 8044), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8043)

    def test_boundary_08045(self):
        value = "x" * 8045
        self.assertEqual(bounded_text(value, 8045), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8044)

    def test_boundary_08046(self):
        value = "x" * 8046
        self.assertEqual(bounded_text(value, 8046), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8045)

    def test_boundary_08047(self):
        value = "x" * 8047
        self.assertEqual(bounded_text(value, 8047), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8046)

    def test_boundary_08048(self):
        value = "x" * 8048
        self.assertEqual(bounded_text(value, 8048), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8047)

    def test_boundary_08049(self):
        value = "x" * 8049
        self.assertEqual(bounded_text(value, 8049), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8048)

    def test_boundary_08050(self):
        value = "x" * 8050
        self.assertEqual(bounded_text(value, 8050), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8049)

    def test_boundary_08051(self):
        value = "x" * 8051
        self.assertEqual(bounded_text(value, 8051), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8050)

    def test_boundary_08052(self):
        value = "x" * 8052
        self.assertEqual(bounded_text(value, 8052), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8051)

    def test_boundary_08053(self):
        value = "x" * 8053
        self.assertEqual(bounded_text(value, 8053), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8052)

    def test_boundary_08054(self):
        value = "x" * 8054
        self.assertEqual(bounded_text(value, 8054), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8053)

    def test_boundary_08055(self):
        value = "x" * 8055
        self.assertEqual(bounded_text(value, 8055), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8054)

    def test_boundary_08056(self):
        value = "x" * 8056
        self.assertEqual(bounded_text(value, 8056), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8055)

    def test_boundary_08057(self):
        value = "x" * 8057
        self.assertEqual(bounded_text(value, 8057), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8056)

    def test_boundary_08058(self):
        value = "x" * 8058
        self.assertEqual(bounded_text(value, 8058), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8057)

    def test_boundary_08059(self):
        value = "x" * 8059
        self.assertEqual(bounded_text(value, 8059), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8058)

    def test_boundary_08060(self):
        value = "x" * 8060
        self.assertEqual(bounded_text(value, 8060), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8059)

    def test_boundary_08061(self):
        value = "x" * 8061
        self.assertEqual(bounded_text(value, 8061), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8060)

    def test_boundary_08062(self):
        value = "x" * 8062
        self.assertEqual(bounded_text(value, 8062), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8061)

    def test_boundary_08063(self):
        value = "x" * 8063
        self.assertEqual(bounded_text(value, 8063), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8062)

    def test_boundary_08064(self):
        value = "x" * 8064
        self.assertEqual(bounded_text(value, 8064), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8063)

    def test_boundary_08065(self):
        value = "x" * 8065
        self.assertEqual(bounded_text(value, 8065), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8064)

    def test_boundary_08066(self):
        value = "x" * 8066
        self.assertEqual(bounded_text(value, 8066), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8065)

    def test_boundary_08067(self):
        value = "x" * 8067
        self.assertEqual(bounded_text(value, 8067), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8066)

    def test_boundary_08068(self):
        value = "x" * 8068
        self.assertEqual(bounded_text(value, 8068), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8067)

    def test_boundary_08069(self):
        value = "x" * 8069
        self.assertEqual(bounded_text(value, 8069), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8068)

    def test_boundary_08070(self):
        value = "x" * 8070
        self.assertEqual(bounded_text(value, 8070), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8069)

    def test_boundary_08071(self):
        value = "x" * 8071
        self.assertEqual(bounded_text(value, 8071), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8070)

    def test_boundary_08072(self):
        value = "x" * 8072
        self.assertEqual(bounded_text(value, 8072), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8071)

    def test_boundary_08073(self):
        value = "x" * 8073
        self.assertEqual(bounded_text(value, 8073), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8072)

    def test_boundary_08074(self):
        value = "x" * 8074
        self.assertEqual(bounded_text(value, 8074), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8073)

    def test_boundary_08075(self):
        value = "x" * 8075
        self.assertEqual(bounded_text(value, 8075), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8074)

    def test_boundary_08076(self):
        value = "x" * 8076
        self.assertEqual(bounded_text(value, 8076), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8075)

    def test_boundary_08077(self):
        value = "x" * 8077
        self.assertEqual(bounded_text(value, 8077), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8076)

    def test_boundary_08078(self):
        value = "x" * 8078
        self.assertEqual(bounded_text(value, 8078), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8077)

    def test_boundary_08079(self):
        value = "x" * 8079
        self.assertEqual(bounded_text(value, 8079), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8078)

    def test_boundary_08080(self):
        value = "x" * 8080
        self.assertEqual(bounded_text(value, 8080), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8079)

    def test_boundary_08081(self):
        value = "x" * 8081
        self.assertEqual(bounded_text(value, 8081), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8080)

    def test_boundary_08082(self):
        value = "x" * 8082
        self.assertEqual(bounded_text(value, 8082), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8081)

    def test_boundary_08083(self):
        value = "x" * 8083
        self.assertEqual(bounded_text(value, 8083), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8082)

    def test_boundary_08084(self):
        value = "x" * 8084
        self.assertEqual(bounded_text(value, 8084), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8083)

    def test_boundary_08085(self):
        value = "x" * 8085
        self.assertEqual(bounded_text(value, 8085), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8084)

    def test_boundary_08086(self):
        value = "x" * 8086
        self.assertEqual(bounded_text(value, 8086), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8085)

    def test_boundary_08087(self):
        value = "x" * 8087
        self.assertEqual(bounded_text(value, 8087), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8086)

    def test_boundary_08088(self):
        value = "x" * 8088
        self.assertEqual(bounded_text(value, 8088), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8087)

    def test_boundary_08089(self):
        value = "x" * 8089
        self.assertEqual(bounded_text(value, 8089), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8088)

    def test_boundary_08090(self):
        value = "x" * 8090
        self.assertEqual(bounded_text(value, 8090), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8089)

    def test_boundary_08091(self):
        value = "x" * 8091
        self.assertEqual(bounded_text(value, 8091), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8090)

    def test_boundary_08092(self):
        value = "x" * 8092
        self.assertEqual(bounded_text(value, 8092), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8091)

    def test_boundary_08093(self):
        value = "x" * 8093
        self.assertEqual(bounded_text(value, 8093), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8092)

    def test_boundary_08094(self):
        value = "x" * 8094
        self.assertEqual(bounded_text(value, 8094), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8093)

    def test_boundary_08095(self):
        value = "x" * 8095
        self.assertEqual(bounded_text(value, 8095), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8094)

    def test_boundary_08096(self):
        value = "x" * 8096
        self.assertEqual(bounded_text(value, 8096), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8095)

    def test_boundary_08097(self):
        value = "x" * 8097
        self.assertEqual(bounded_text(value, 8097), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8096)

    def test_boundary_08098(self):
        value = "x" * 8098
        self.assertEqual(bounded_text(value, 8098), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8097)

    def test_boundary_08099(self):
        value = "x" * 8099
        self.assertEqual(bounded_text(value, 8099), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8098)

    def test_boundary_08100(self):
        value = "x" * 8100
        self.assertEqual(bounded_text(value, 8100), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8099)

    def test_boundary_08101(self):
        value = "x" * 8101
        self.assertEqual(bounded_text(value, 8101), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8100)

    def test_boundary_08102(self):
        value = "x" * 8102
        self.assertEqual(bounded_text(value, 8102), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8101)

    def test_boundary_08103(self):
        value = "x" * 8103
        self.assertEqual(bounded_text(value, 8103), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8102)

    def test_boundary_08104(self):
        value = "x" * 8104
        self.assertEqual(bounded_text(value, 8104), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8103)

    def test_boundary_08105(self):
        value = "x" * 8105
        self.assertEqual(bounded_text(value, 8105), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8104)

    def test_boundary_08106(self):
        value = "x" * 8106
        self.assertEqual(bounded_text(value, 8106), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8105)

    def test_boundary_08107(self):
        value = "x" * 8107
        self.assertEqual(bounded_text(value, 8107), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8106)

    def test_boundary_08108(self):
        value = "x" * 8108
        self.assertEqual(bounded_text(value, 8108), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8107)

    def test_boundary_08109(self):
        value = "x" * 8109
        self.assertEqual(bounded_text(value, 8109), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8108)

    def test_boundary_08110(self):
        value = "x" * 8110
        self.assertEqual(bounded_text(value, 8110), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8109)

    def test_boundary_08111(self):
        value = "x" * 8111
        self.assertEqual(bounded_text(value, 8111), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8110)

    def test_boundary_08112(self):
        value = "x" * 8112
        self.assertEqual(bounded_text(value, 8112), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8111)

    def test_boundary_08113(self):
        value = "x" * 8113
        self.assertEqual(bounded_text(value, 8113), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8112)

    def test_boundary_08114(self):
        value = "x" * 8114
        self.assertEqual(bounded_text(value, 8114), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8113)

    def test_boundary_08115(self):
        value = "x" * 8115
        self.assertEqual(bounded_text(value, 8115), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8114)

    def test_boundary_08116(self):
        value = "x" * 8116
        self.assertEqual(bounded_text(value, 8116), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8115)

    def test_boundary_08117(self):
        value = "x" * 8117
        self.assertEqual(bounded_text(value, 8117), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8116)

    def test_boundary_08118(self):
        value = "x" * 8118
        self.assertEqual(bounded_text(value, 8118), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8117)

    def test_boundary_08119(self):
        value = "x" * 8119
        self.assertEqual(bounded_text(value, 8119), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8118)

    def test_boundary_08120(self):
        value = "x" * 8120
        self.assertEqual(bounded_text(value, 8120), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8119)

    def test_boundary_08121(self):
        value = "x" * 8121
        self.assertEqual(bounded_text(value, 8121), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8120)

    def test_boundary_08122(self):
        value = "x" * 8122
        self.assertEqual(bounded_text(value, 8122), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8121)

    def test_boundary_08123(self):
        value = "x" * 8123
        self.assertEqual(bounded_text(value, 8123), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8122)

    def test_boundary_08124(self):
        value = "x" * 8124
        self.assertEqual(bounded_text(value, 8124), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8123)

    def test_boundary_08125(self):
        value = "x" * 8125
        self.assertEqual(bounded_text(value, 8125), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8124)

    def test_boundary_08126(self):
        value = "x" * 8126
        self.assertEqual(bounded_text(value, 8126), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8125)

    def test_boundary_08127(self):
        value = "x" * 8127
        self.assertEqual(bounded_text(value, 8127), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8126)

    def test_boundary_08128(self):
        value = "x" * 8128
        self.assertEqual(bounded_text(value, 8128), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8127)

    def test_boundary_08129(self):
        value = "x" * 8129
        self.assertEqual(bounded_text(value, 8129), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8128)

    def test_boundary_08130(self):
        value = "x" * 8130
        self.assertEqual(bounded_text(value, 8130), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8129)

    def test_boundary_08131(self):
        value = "x" * 8131
        self.assertEqual(bounded_text(value, 8131), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8130)

    def test_boundary_08132(self):
        value = "x" * 8132
        self.assertEqual(bounded_text(value, 8132), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8131)

    def test_boundary_08133(self):
        value = "x" * 8133
        self.assertEqual(bounded_text(value, 8133), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8132)

    def test_boundary_08134(self):
        value = "x" * 8134
        self.assertEqual(bounded_text(value, 8134), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8133)

    def test_boundary_08135(self):
        value = "x" * 8135
        self.assertEqual(bounded_text(value, 8135), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8134)

    def test_boundary_08136(self):
        value = "x" * 8136
        self.assertEqual(bounded_text(value, 8136), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8135)

    def test_boundary_08137(self):
        value = "x" * 8137
        self.assertEqual(bounded_text(value, 8137), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8136)

    def test_boundary_08138(self):
        value = "x" * 8138
        self.assertEqual(bounded_text(value, 8138), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8137)

    def test_boundary_08139(self):
        value = "x" * 8139
        self.assertEqual(bounded_text(value, 8139), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8138)

    def test_boundary_08140(self):
        value = "x" * 8140
        self.assertEqual(bounded_text(value, 8140), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8139)

    def test_boundary_08141(self):
        value = "x" * 8141
        self.assertEqual(bounded_text(value, 8141), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8140)

    def test_boundary_08142(self):
        value = "x" * 8142
        self.assertEqual(bounded_text(value, 8142), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8141)

    def test_boundary_08143(self):
        value = "x" * 8143
        self.assertEqual(bounded_text(value, 8143), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8142)

    def test_boundary_08144(self):
        value = "x" * 8144
        self.assertEqual(bounded_text(value, 8144), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8143)

    def test_boundary_08145(self):
        value = "x" * 8145
        self.assertEqual(bounded_text(value, 8145), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8144)

    def test_boundary_08146(self):
        value = "x" * 8146
        self.assertEqual(bounded_text(value, 8146), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8145)

    def test_boundary_08147(self):
        value = "x" * 8147
        self.assertEqual(bounded_text(value, 8147), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8146)

    def test_boundary_08148(self):
        value = "x" * 8148
        self.assertEqual(bounded_text(value, 8148), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8147)

    def test_boundary_08149(self):
        value = "x" * 8149
        self.assertEqual(bounded_text(value, 8149), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8148)

    def test_boundary_08150(self):
        value = "x" * 8150
        self.assertEqual(bounded_text(value, 8150), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8149)

    def test_boundary_08151(self):
        value = "x" * 8151
        self.assertEqual(bounded_text(value, 8151), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8150)

    def test_boundary_08152(self):
        value = "x" * 8152
        self.assertEqual(bounded_text(value, 8152), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8151)

    def test_boundary_08153(self):
        value = "x" * 8153
        self.assertEqual(bounded_text(value, 8153), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8152)

    def test_boundary_08154(self):
        value = "x" * 8154
        self.assertEqual(bounded_text(value, 8154), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8153)

    def test_boundary_08155(self):
        value = "x" * 8155
        self.assertEqual(bounded_text(value, 8155), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8154)

    def test_boundary_08156(self):
        value = "x" * 8156
        self.assertEqual(bounded_text(value, 8156), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8155)

    def test_boundary_08157(self):
        value = "x" * 8157
        self.assertEqual(bounded_text(value, 8157), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8156)

    def test_boundary_08158(self):
        value = "x" * 8158
        self.assertEqual(bounded_text(value, 8158), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8157)

    def test_boundary_08159(self):
        value = "x" * 8159
        self.assertEqual(bounded_text(value, 8159), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8158)

    def test_boundary_08160(self):
        value = "x" * 8160
        self.assertEqual(bounded_text(value, 8160), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8159)

    def test_boundary_08161(self):
        value = "x" * 8161
        self.assertEqual(bounded_text(value, 8161), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8160)

    def test_boundary_08162(self):
        value = "x" * 8162
        self.assertEqual(bounded_text(value, 8162), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8161)

    def test_boundary_08163(self):
        value = "x" * 8163
        self.assertEqual(bounded_text(value, 8163), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8162)

    def test_boundary_08164(self):
        value = "x" * 8164
        self.assertEqual(bounded_text(value, 8164), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8163)

    def test_boundary_08165(self):
        value = "x" * 8165
        self.assertEqual(bounded_text(value, 8165), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8164)

    def test_boundary_08166(self):
        value = "x" * 8166
        self.assertEqual(bounded_text(value, 8166), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8165)

    def test_boundary_08167(self):
        value = "x" * 8167
        self.assertEqual(bounded_text(value, 8167), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8166)

    def test_boundary_08168(self):
        value = "x" * 8168
        self.assertEqual(bounded_text(value, 8168), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8167)

    def test_boundary_08169(self):
        value = "x" * 8169
        self.assertEqual(bounded_text(value, 8169), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8168)

    def test_boundary_08170(self):
        value = "x" * 8170
        self.assertEqual(bounded_text(value, 8170), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8169)

    def test_boundary_08171(self):
        value = "x" * 8171
        self.assertEqual(bounded_text(value, 8171), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8170)

    def test_boundary_08172(self):
        value = "x" * 8172
        self.assertEqual(bounded_text(value, 8172), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8171)

    def test_boundary_08173(self):
        value = "x" * 8173
        self.assertEqual(bounded_text(value, 8173), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8172)

    def test_boundary_08174(self):
        value = "x" * 8174
        self.assertEqual(bounded_text(value, 8174), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8173)

    def test_boundary_08175(self):
        value = "x" * 8175
        self.assertEqual(bounded_text(value, 8175), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8174)

    def test_boundary_08176(self):
        value = "x" * 8176
        self.assertEqual(bounded_text(value, 8176), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8175)

    def test_boundary_08177(self):
        value = "x" * 8177
        self.assertEqual(bounded_text(value, 8177), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8176)

    def test_boundary_08178(self):
        value = "x" * 8178
        self.assertEqual(bounded_text(value, 8178), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8177)

    def test_boundary_08179(self):
        value = "x" * 8179
        self.assertEqual(bounded_text(value, 8179), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8178)

    def test_boundary_08180(self):
        value = "x" * 8180
        self.assertEqual(bounded_text(value, 8180), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8179)

    def test_boundary_08181(self):
        value = "x" * 8181
        self.assertEqual(bounded_text(value, 8181), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8180)

    def test_boundary_08182(self):
        value = "x" * 8182
        self.assertEqual(bounded_text(value, 8182), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8181)

    def test_boundary_08183(self):
        value = "x" * 8183
        self.assertEqual(bounded_text(value, 8183), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8182)

    def test_boundary_08184(self):
        value = "x" * 8184
        self.assertEqual(bounded_text(value, 8184), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8183)

    def test_boundary_08185(self):
        value = "x" * 8185
        self.assertEqual(bounded_text(value, 8185), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8184)

    def test_boundary_08186(self):
        value = "x" * 8186
        self.assertEqual(bounded_text(value, 8186), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8185)

    def test_boundary_08187(self):
        value = "x" * 8187
        self.assertEqual(bounded_text(value, 8187), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8186)

    def test_boundary_08188(self):
        value = "x" * 8188
        self.assertEqual(bounded_text(value, 8188), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8187)

    def test_boundary_08189(self):
        value = "x" * 8189
        self.assertEqual(bounded_text(value, 8189), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8188)

    def test_boundary_08190(self):
        value = "x" * 8190
        self.assertEqual(bounded_text(value, 8190), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8189)

    def test_boundary_08191(self):
        value = "x" * 8191
        self.assertEqual(bounded_text(value, 8191), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8190)

    def test_boundary_08192(self):
        value = "x" * 8192
        self.assertEqual(bounded_text(value, 8192), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8191)

    def test_boundary_08193(self):
        value = "x" * 8193
        self.assertEqual(bounded_text(value, 8193), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8192)

    def test_boundary_08194(self):
        value = "x" * 8194
        self.assertEqual(bounded_text(value, 8194), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8193)

    def test_boundary_08195(self):
        value = "x" * 8195
        self.assertEqual(bounded_text(value, 8195), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8194)

    def test_boundary_08196(self):
        value = "x" * 8196
        self.assertEqual(bounded_text(value, 8196), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8195)

    def test_boundary_08197(self):
        value = "x" * 8197
        self.assertEqual(bounded_text(value, 8197), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8196)

    def test_boundary_08198(self):
        value = "x" * 8198
        self.assertEqual(bounded_text(value, 8198), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8197)

    def test_boundary_08199(self):
        value = "x" * 8199
        self.assertEqual(bounded_text(value, 8199), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8198)

    def test_boundary_08200(self):
        value = "x" * 8200
        self.assertEqual(bounded_text(value, 8200), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8199)

    def test_boundary_08201(self):
        value = "x" * 8201
        self.assertEqual(bounded_text(value, 8201), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8200)

    def test_boundary_08202(self):
        value = "x" * 8202
        self.assertEqual(bounded_text(value, 8202), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8201)

    def test_boundary_08203(self):
        value = "x" * 8203
        self.assertEqual(bounded_text(value, 8203), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8202)

    def test_boundary_08204(self):
        value = "x" * 8204
        self.assertEqual(bounded_text(value, 8204), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8203)

    def test_boundary_08205(self):
        value = "x" * 8205
        self.assertEqual(bounded_text(value, 8205), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8204)

    def test_boundary_08206(self):
        value = "x" * 8206
        self.assertEqual(bounded_text(value, 8206), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8205)

    def test_boundary_08207(self):
        value = "x" * 8207
        self.assertEqual(bounded_text(value, 8207), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8206)

    def test_boundary_08208(self):
        value = "x" * 8208
        self.assertEqual(bounded_text(value, 8208), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8207)

    def test_boundary_08209(self):
        value = "x" * 8209
        self.assertEqual(bounded_text(value, 8209), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8208)

    def test_boundary_08210(self):
        value = "x" * 8210
        self.assertEqual(bounded_text(value, 8210), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8209)

    def test_boundary_08211(self):
        value = "x" * 8211
        self.assertEqual(bounded_text(value, 8211), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8210)

    def test_boundary_08212(self):
        value = "x" * 8212
        self.assertEqual(bounded_text(value, 8212), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8211)

    def test_boundary_08213(self):
        value = "x" * 8213
        self.assertEqual(bounded_text(value, 8213), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8212)

    def test_boundary_08214(self):
        value = "x" * 8214
        self.assertEqual(bounded_text(value, 8214), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8213)

    def test_boundary_08215(self):
        value = "x" * 8215
        self.assertEqual(bounded_text(value, 8215), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8214)

    def test_boundary_08216(self):
        value = "x" * 8216
        self.assertEqual(bounded_text(value, 8216), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8215)

    def test_boundary_08217(self):
        value = "x" * 8217
        self.assertEqual(bounded_text(value, 8217), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8216)

    def test_boundary_08218(self):
        value = "x" * 8218
        self.assertEqual(bounded_text(value, 8218), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8217)

    def test_boundary_08219(self):
        value = "x" * 8219
        self.assertEqual(bounded_text(value, 8219), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8218)

    def test_boundary_08220(self):
        value = "x" * 8220
        self.assertEqual(bounded_text(value, 8220), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8219)

    def test_boundary_08221(self):
        value = "x" * 8221
        self.assertEqual(bounded_text(value, 8221), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8220)

    def test_boundary_08222(self):
        value = "x" * 8222
        self.assertEqual(bounded_text(value, 8222), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8221)

    def test_boundary_08223(self):
        value = "x" * 8223
        self.assertEqual(bounded_text(value, 8223), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8222)

    def test_boundary_08224(self):
        value = "x" * 8224
        self.assertEqual(bounded_text(value, 8224), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8223)

    def test_boundary_08225(self):
        value = "x" * 8225
        self.assertEqual(bounded_text(value, 8225), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8224)

    def test_boundary_08226(self):
        value = "x" * 8226
        self.assertEqual(bounded_text(value, 8226), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8225)

    def test_boundary_08227(self):
        value = "x" * 8227
        self.assertEqual(bounded_text(value, 8227), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8226)

    def test_boundary_08228(self):
        value = "x" * 8228
        self.assertEqual(bounded_text(value, 8228), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8227)

    def test_boundary_08229(self):
        value = "x" * 8229
        self.assertEqual(bounded_text(value, 8229), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8228)

    def test_boundary_08230(self):
        value = "x" * 8230
        self.assertEqual(bounded_text(value, 8230), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8229)

    def test_boundary_08231(self):
        value = "x" * 8231
        self.assertEqual(bounded_text(value, 8231), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8230)

    def test_boundary_08232(self):
        value = "x" * 8232
        self.assertEqual(bounded_text(value, 8232), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8231)

    def test_boundary_08233(self):
        value = "x" * 8233
        self.assertEqual(bounded_text(value, 8233), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8232)

    def test_boundary_08234(self):
        value = "x" * 8234
        self.assertEqual(bounded_text(value, 8234), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8233)

    def test_boundary_08235(self):
        value = "x" * 8235
        self.assertEqual(bounded_text(value, 8235), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8234)

    def test_boundary_08236(self):
        value = "x" * 8236
        self.assertEqual(bounded_text(value, 8236), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8235)

    def test_boundary_08237(self):
        value = "x" * 8237
        self.assertEqual(bounded_text(value, 8237), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8236)

    def test_boundary_08238(self):
        value = "x" * 8238
        self.assertEqual(bounded_text(value, 8238), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8237)

    def test_boundary_08239(self):
        value = "x" * 8239
        self.assertEqual(bounded_text(value, 8239), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8238)

    def test_boundary_08240(self):
        value = "x" * 8240
        self.assertEqual(bounded_text(value, 8240), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8239)

    def test_boundary_08241(self):
        value = "x" * 8241
        self.assertEqual(bounded_text(value, 8241), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8240)

    def test_boundary_08242(self):
        value = "x" * 8242
        self.assertEqual(bounded_text(value, 8242), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8241)

    def test_boundary_08243(self):
        value = "x" * 8243
        self.assertEqual(bounded_text(value, 8243), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8242)

    def test_boundary_08244(self):
        value = "x" * 8244
        self.assertEqual(bounded_text(value, 8244), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8243)

    def test_boundary_08245(self):
        value = "x" * 8245
        self.assertEqual(bounded_text(value, 8245), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8244)

    def test_boundary_08246(self):
        value = "x" * 8246
        self.assertEqual(bounded_text(value, 8246), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8245)

    def test_boundary_08247(self):
        value = "x" * 8247
        self.assertEqual(bounded_text(value, 8247), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8246)

    def test_boundary_08248(self):
        value = "x" * 8248
        self.assertEqual(bounded_text(value, 8248), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8247)

    def test_boundary_08249(self):
        value = "x" * 8249
        self.assertEqual(bounded_text(value, 8249), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8248)

    def test_boundary_08250(self):
        value = "x" * 8250
        self.assertEqual(bounded_text(value, 8250), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8249)

    def test_boundary_08251(self):
        value = "x" * 8251
        self.assertEqual(bounded_text(value, 8251), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8250)

    def test_boundary_08252(self):
        value = "x" * 8252
        self.assertEqual(bounded_text(value, 8252), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8251)

    def test_boundary_08253(self):
        value = "x" * 8253
        self.assertEqual(bounded_text(value, 8253), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8252)

    def test_boundary_08254(self):
        value = "x" * 8254
        self.assertEqual(bounded_text(value, 8254), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8253)

    def test_boundary_08255(self):
        value = "x" * 8255
        self.assertEqual(bounded_text(value, 8255), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8254)

    def test_boundary_08256(self):
        value = "x" * 8256
        self.assertEqual(bounded_text(value, 8256), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8255)

    def test_boundary_08257(self):
        value = "x" * 8257
        self.assertEqual(bounded_text(value, 8257), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8256)

    def test_boundary_08258(self):
        value = "x" * 8258
        self.assertEqual(bounded_text(value, 8258), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8257)

    def test_boundary_08259(self):
        value = "x" * 8259
        self.assertEqual(bounded_text(value, 8259), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8258)

    def test_boundary_08260(self):
        value = "x" * 8260
        self.assertEqual(bounded_text(value, 8260), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8259)

    def test_boundary_08261(self):
        value = "x" * 8261
        self.assertEqual(bounded_text(value, 8261), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8260)

    def test_boundary_08262(self):
        value = "x" * 8262
        self.assertEqual(bounded_text(value, 8262), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8261)

    def test_boundary_08263(self):
        value = "x" * 8263
        self.assertEqual(bounded_text(value, 8263), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8262)

    def test_boundary_08264(self):
        value = "x" * 8264
        self.assertEqual(bounded_text(value, 8264), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8263)

    def test_boundary_08265(self):
        value = "x" * 8265
        self.assertEqual(bounded_text(value, 8265), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8264)

    def test_boundary_08266(self):
        value = "x" * 8266
        self.assertEqual(bounded_text(value, 8266), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8265)

    def test_boundary_08267(self):
        value = "x" * 8267
        self.assertEqual(bounded_text(value, 8267), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8266)

    def test_boundary_08268(self):
        value = "x" * 8268
        self.assertEqual(bounded_text(value, 8268), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8267)

    def test_boundary_08269(self):
        value = "x" * 8269
        self.assertEqual(bounded_text(value, 8269), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8268)

    def test_boundary_08270(self):
        value = "x" * 8270
        self.assertEqual(bounded_text(value, 8270), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8269)

    def test_boundary_08271(self):
        value = "x" * 8271
        self.assertEqual(bounded_text(value, 8271), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8270)

    def test_boundary_08272(self):
        value = "x" * 8272
        self.assertEqual(bounded_text(value, 8272), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8271)

    def test_boundary_08273(self):
        value = "x" * 8273
        self.assertEqual(bounded_text(value, 8273), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8272)

    def test_boundary_08274(self):
        value = "x" * 8274
        self.assertEqual(bounded_text(value, 8274), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8273)

    def test_boundary_08275(self):
        value = "x" * 8275
        self.assertEqual(bounded_text(value, 8275), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8274)

    def test_boundary_08276(self):
        value = "x" * 8276
        self.assertEqual(bounded_text(value, 8276), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8275)

    def test_boundary_08277(self):
        value = "x" * 8277
        self.assertEqual(bounded_text(value, 8277), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8276)

    def test_boundary_08278(self):
        value = "x" * 8278
        self.assertEqual(bounded_text(value, 8278), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8277)

    def test_boundary_08279(self):
        value = "x" * 8279
        self.assertEqual(bounded_text(value, 8279), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8278)

    def test_boundary_08280(self):
        value = "x" * 8280
        self.assertEqual(bounded_text(value, 8280), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8279)

    def test_boundary_08281(self):
        value = "x" * 8281
        self.assertEqual(bounded_text(value, 8281), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8280)

    def test_boundary_08282(self):
        value = "x" * 8282
        self.assertEqual(bounded_text(value, 8282), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8281)

    def test_boundary_08283(self):
        value = "x" * 8283
        self.assertEqual(bounded_text(value, 8283), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8282)

    def test_boundary_08284(self):
        value = "x" * 8284
        self.assertEqual(bounded_text(value, 8284), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8283)

    def test_boundary_08285(self):
        value = "x" * 8285
        self.assertEqual(bounded_text(value, 8285), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8284)

    def test_boundary_08286(self):
        value = "x" * 8286
        self.assertEqual(bounded_text(value, 8286), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8285)

    def test_boundary_08287(self):
        value = "x" * 8287
        self.assertEqual(bounded_text(value, 8287), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8286)

    def test_boundary_08288(self):
        value = "x" * 8288
        self.assertEqual(bounded_text(value, 8288), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8287)

    def test_boundary_08289(self):
        value = "x" * 8289
        self.assertEqual(bounded_text(value, 8289), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8288)

    def test_boundary_08290(self):
        value = "x" * 8290
        self.assertEqual(bounded_text(value, 8290), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8289)

    def test_boundary_08291(self):
        value = "x" * 8291
        self.assertEqual(bounded_text(value, 8291), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8290)

    def test_boundary_08292(self):
        value = "x" * 8292
        self.assertEqual(bounded_text(value, 8292), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8291)

    def test_boundary_08293(self):
        value = "x" * 8293
        self.assertEqual(bounded_text(value, 8293), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8292)

    def test_boundary_08294(self):
        value = "x" * 8294
        self.assertEqual(bounded_text(value, 8294), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8293)

    def test_boundary_08295(self):
        value = "x" * 8295
        self.assertEqual(bounded_text(value, 8295), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8294)

    def test_boundary_08296(self):
        value = "x" * 8296
        self.assertEqual(bounded_text(value, 8296), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8295)

    def test_boundary_08297(self):
        value = "x" * 8297
        self.assertEqual(bounded_text(value, 8297), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8296)

    def test_boundary_08298(self):
        value = "x" * 8298
        self.assertEqual(bounded_text(value, 8298), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8297)

    def test_boundary_08299(self):
        value = "x" * 8299
        self.assertEqual(bounded_text(value, 8299), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8298)

    def test_boundary_08300(self):
        value = "x" * 8300
        self.assertEqual(bounded_text(value, 8300), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8299)

    def test_boundary_08301(self):
        value = "x" * 8301
        self.assertEqual(bounded_text(value, 8301), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8300)

    def test_boundary_08302(self):
        value = "x" * 8302
        self.assertEqual(bounded_text(value, 8302), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8301)

    def test_boundary_08303(self):
        value = "x" * 8303
        self.assertEqual(bounded_text(value, 8303), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8302)

    def test_boundary_08304(self):
        value = "x" * 8304
        self.assertEqual(bounded_text(value, 8304), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8303)

    def test_boundary_08305(self):
        value = "x" * 8305
        self.assertEqual(bounded_text(value, 8305), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8304)

    def test_boundary_08306(self):
        value = "x" * 8306
        self.assertEqual(bounded_text(value, 8306), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8305)

    def test_boundary_08307(self):
        value = "x" * 8307
        self.assertEqual(bounded_text(value, 8307), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8306)

    def test_boundary_08308(self):
        value = "x" * 8308
        self.assertEqual(bounded_text(value, 8308), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8307)

    def test_boundary_08309(self):
        value = "x" * 8309
        self.assertEqual(bounded_text(value, 8309), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8308)

    def test_boundary_08310(self):
        value = "x" * 8310
        self.assertEqual(bounded_text(value, 8310), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8309)

    def test_boundary_08311(self):
        value = "x" * 8311
        self.assertEqual(bounded_text(value, 8311), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8310)

    def test_boundary_08312(self):
        value = "x" * 8312
        self.assertEqual(bounded_text(value, 8312), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8311)

    def test_boundary_08313(self):
        value = "x" * 8313
        self.assertEqual(bounded_text(value, 8313), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8312)

    def test_boundary_08314(self):
        value = "x" * 8314
        self.assertEqual(bounded_text(value, 8314), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8313)

    def test_boundary_08315(self):
        value = "x" * 8315
        self.assertEqual(bounded_text(value, 8315), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8314)

    def test_boundary_08316(self):
        value = "x" * 8316
        self.assertEqual(bounded_text(value, 8316), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8315)

    def test_boundary_08317(self):
        value = "x" * 8317
        self.assertEqual(bounded_text(value, 8317), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8316)

    def test_boundary_08318(self):
        value = "x" * 8318
        self.assertEqual(bounded_text(value, 8318), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8317)

    def test_boundary_08319(self):
        value = "x" * 8319
        self.assertEqual(bounded_text(value, 8319), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8318)

    def test_boundary_08320(self):
        value = "x" * 8320
        self.assertEqual(bounded_text(value, 8320), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8319)

    def test_boundary_08321(self):
        value = "x" * 8321
        self.assertEqual(bounded_text(value, 8321), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8320)

    def test_boundary_08322(self):
        value = "x" * 8322
        self.assertEqual(bounded_text(value, 8322), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8321)

    def test_boundary_08323(self):
        value = "x" * 8323
        self.assertEqual(bounded_text(value, 8323), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8322)

    def test_boundary_08324(self):
        value = "x" * 8324
        self.assertEqual(bounded_text(value, 8324), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8323)

    def test_boundary_08325(self):
        value = "x" * 8325
        self.assertEqual(bounded_text(value, 8325), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8324)

    def test_boundary_08326(self):
        value = "x" * 8326
        self.assertEqual(bounded_text(value, 8326), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8325)

    def test_boundary_08327(self):
        value = "x" * 8327
        self.assertEqual(bounded_text(value, 8327), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8326)

    def test_boundary_08328(self):
        value = "x" * 8328
        self.assertEqual(bounded_text(value, 8328), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8327)

    def test_boundary_08329(self):
        value = "x" * 8329
        self.assertEqual(bounded_text(value, 8329), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8328)

    def test_boundary_08330(self):
        value = "x" * 8330
        self.assertEqual(bounded_text(value, 8330), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8329)

    def test_boundary_08331(self):
        value = "x" * 8331
        self.assertEqual(bounded_text(value, 8331), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8330)

    def test_boundary_08332(self):
        value = "x" * 8332
        self.assertEqual(bounded_text(value, 8332), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8331)

    def test_boundary_08333(self):
        value = "x" * 8333
        self.assertEqual(bounded_text(value, 8333), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8332)

    def test_boundary_08334(self):
        value = "x" * 8334
        self.assertEqual(bounded_text(value, 8334), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8333)

    def test_boundary_08335(self):
        value = "x" * 8335
        self.assertEqual(bounded_text(value, 8335), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8334)

    def test_boundary_08336(self):
        value = "x" * 8336
        self.assertEqual(bounded_text(value, 8336), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8335)

    def test_boundary_08337(self):
        value = "x" * 8337
        self.assertEqual(bounded_text(value, 8337), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8336)

    def test_boundary_08338(self):
        value = "x" * 8338
        self.assertEqual(bounded_text(value, 8338), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8337)

    def test_boundary_08339(self):
        value = "x" * 8339
        self.assertEqual(bounded_text(value, 8339), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8338)

    def test_boundary_08340(self):
        value = "x" * 8340
        self.assertEqual(bounded_text(value, 8340), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8339)

    def test_boundary_08341(self):
        value = "x" * 8341
        self.assertEqual(bounded_text(value, 8341), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8340)

    def test_boundary_08342(self):
        value = "x" * 8342
        self.assertEqual(bounded_text(value, 8342), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8341)

    def test_boundary_08343(self):
        value = "x" * 8343
        self.assertEqual(bounded_text(value, 8343), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8342)

    def test_boundary_08344(self):
        value = "x" * 8344
        self.assertEqual(bounded_text(value, 8344), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8343)

    def test_boundary_08345(self):
        value = "x" * 8345
        self.assertEqual(bounded_text(value, 8345), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8344)

    def test_boundary_08346(self):
        value = "x" * 8346
        self.assertEqual(bounded_text(value, 8346), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8345)

    def test_boundary_08347(self):
        value = "x" * 8347
        self.assertEqual(bounded_text(value, 8347), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8346)

    def test_boundary_08348(self):
        value = "x" * 8348
        self.assertEqual(bounded_text(value, 8348), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8347)

    def test_boundary_08349(self):
        value = "x" * 8349
        self.assertEqual(bounded_text(value, 8349), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8348)

    def test_boundary_08350(self):
        value = "x" * 8350
        self.assertEqual(bounded_text(value, 8350), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8349)

    def test_boundary_08351(self):
        value = "x" * 8351
        self.assertEqual(bounded_text(value, 8351), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8350)

    def test_boundary_08352(self):
        value = "x" * 8352
        self.assertEqual(bounded_text(value, 8352), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8351)

    def test_boundary_08353(self):
        value = "x" * 8353
        self.assertEqual(bounded_text(value, 8353), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8352)

    def test_boundary_08354(self):
        value = "x" * 8354
        self.assertEqual(bounded_text(value, 8354), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8353)

    def test_boundary_08355(self):
        value = "x" * 8355
        self.assertEqual(bounded_text(value, 8355), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8354)

    def test_boundary_08356(self):
        value = "x" * 8356
        self.assertEqual(bounded_text(value, 8356), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8355)

    def test_boundary_08357(self):
        value = "x" * 8357
        self.assertEqual(bounded_text(value, 8357), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8356)

    def test_boundary_08358(self):
        value = "x" * 8358
        self.assertEqual(bounded_text(value, 8358), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8357)

    def test_boundary_08359(self):
        value = "x" * 8359
        self.assertEqual(bounded_text(value, 8359), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8358)

    def test_boundary_08360(self):
        value = "x" * 8360
        self.assertEqual(bounded_text(value, 8360), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8359)

    def test_boundary_08361(self):
        value = "x" * 8361
        self.assertEqual(bounded_text(value, 8361), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8360)

    def test_boundary_08362(self):
        value = "x" * 8362
        self.assertEqual(bounded_text(value, 8362), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8361)

    def test_boundary_08363(self):
        value = "x" * 8363
        self.assertEqual(bounded_text(value, 8363), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8362)

    def test_boundary_08364(self):
        value = "x" * 8364
        self.assertEqual(bounded_text(value, 8364), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8363)

    def test_boundary_08365(self):
        value = "x" * 8365
        self.assertEqual(bounded_text(value, 8365), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8364)

    def test_boundary_08366(self):
        value = "x" * 8366
        self.assertEqual(bounded_text(value, 8366), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8365)

    def test_boundary_08367(self):
        value = "x" * 8367
        self.assertEqual(bounded_text(value, 8367), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8366)

    def test_boundary_08368(self):
        value = "x" * 8368
        self.assertEqual(bounded_text(value, 8368), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8367)

    def test_boundary_08369(self):
        value = "x" * 8369
        self.assertEqual(bounded_text(value, 8369), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8368)

    def test_boundary_08370(self):
        value = "x" * 8370
        self.assertEqual(bounded_text(value, 8370), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8369)

    def test_boundary_08371(self):
        value = "x" * 8371
        self.assertEqual(bounded_text(value, 8371), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8370)

    def test_boundary_08372(self):
        value = "x" * 8372
        self.assertEqual(bounded_text(value, 8372), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8371)

    def test_boundary_08373(self):
        value = "x" * 8373
        self.assertEqual(bounded_text(value, 8373), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8372)

    def test_boundary_08374(self):
        value = "x" * 8374
        self.assertEqual(bounded_text(value, 8374), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8373)

    def test_boundary_08375(self):
        value = "x" * 8375
        self.assertEqual(bounded_text(value, 8375), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8374)

    def test_boundary_08376(self):
        value = "x" * 8376
        self.assertEqual(bounded_text(value, 8376), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8375)

    def test_boundary_08377(self):
        value = "x" * 8377
        self.assertEqual(bounded_text(value, 8377), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8376)

    def test_boundary_08378(self):
        value = "x" * 8378
        self.assertEqual(bounded_text(value, 8378), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8377)

    def test_boundary_08379(self):
        value = "x" * 8379
        self.assertEqual(bounded_text(value, 8379), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8378)

    def test_boundary_08380(self):
        value = "x" * 8380
        self.assertEqual(bounded_text(value, 8380), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8379)

    def test_boundary_08381(self):
        value = "x" * 8381
        self.assertEqual(bounded_text(value, 8381), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8380)

    def test_boundary_08382(self):
        value = "x" * 8382
        self.assertEqual(bounded_text(value, 8382), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8381)

    def test_boundary_08383(self):
        value = "x" * 8383
        self.assertEqual(bounded_text(value, 8383), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8382)

    def test_boundary_08384(self):
        value = "x" * 8384
        self.assertEqual(bounded_text(value, 8384), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8383)

    def test_boundary_08385(self):
        value = "x" * 8385
        self.assertEqual(bounded_text(value, 8385), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8384)

    def test_boundary_08386(self):
        value = "x" * 8386
        self.assertEqual(bounded_text(value, 8386), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8385)

    def test_boundary_08387(self):
        value = "x" * 8387
        self.assertEqual(bounded_text(value, 8387), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8386)

    def test_boundary_08388(self):
        value = "x" * 8388
        self.assertEqual(bounded_text(value, 8388), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8387)

    def test_boundary_08389(self):
        value = "x" * 8389
        self.assertEqual(bounded_text(value, 8389), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8388)

    def test_boundary_08390(self):
        value = "x" * 8390
        self.assertEqual(bounded_text(value, 8390), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8389)

    def test_boundary_08391(self):
        value = "x" * 8391
        self.assertEqual(bounded_text(value, 8391), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8390)

    def test_boundary_08392(self):
        value = "x" * 8392
        self.assertEqual(bounded_text(value, 8392), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8391)

    def test_boundary_08393(self):
        value = "x" * 8393
        self.assertEqual(bounded_text(value, 8393), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8392)

    def test_boundary_08394(self):
        value = "x" * 8394
        self.assertEqual(bounded_text(value, 8394), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8393)

    def test_boundary_08395(self):
        value = "x" * 8395
        self.assertEqual(bounded_text(value, 8395), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8394)

    def test_boundary_08396(self):
        value = "x" * 8396
        self.assertEqual(bounded_text(value, 8396), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8395)

    def test_boundary_08397(self):
        value = "x" * 8397
        self.assertEqual(bounded_text(value, 8397), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8396)

    def test_boundary_08398(self):
        value = "x" * 8398
        self.assertEqual(bounded_text(value, 8398), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8397)

    def test_boundary_08399(self):
        value = "x" * 8399
        self.assertEqual(bounded_text(value, 8399), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8398)

    def test_boundary_08400(self):
        value = "x" * 8400
        self.assertEqual(bounded_text(value, 8400), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8399)

