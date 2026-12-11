"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_06001(self):
        value = "x" * 6001
        self.assertEqual(bounded_text(value, 6001), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6000)

    def test_boundary_06002(self):
        value = "x" * 6002
        self.assertEqual(bounded_text(value, 6002), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6001)

    def test_boundary_06003(self):
        value = "x" * 6003
        self.assertEqual(bounded_text(value, 6003), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6002)

    def test_boundary_06004(self):
        value = "x" * 6004
        self.assertEqual(bounded_text(value, 6004), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6003)

    def test_boundary_06005(self):
        value = "x" * 6005
        self.assertEqual(bounded_text(value, 6005), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6004)

    def test_boundary_06006(self):
        value = "x" * 6006
        self.assertEqual(bounded_text(value, 6006), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6005)

    def test_boundary_06007(self):
        value = "x" * 6007
        self.assertEqual(bounded_text(value, 6007), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6006)

    def test_boundary_06008(self):
        value = "x" * 6008
        self.assertEqual(bounded_text(value, 6008), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6007)

    def test_boundary_06009(self):
        value = "x" * 6009
        self.assertEqual(bounded_text(value, 6009), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6008)

    def test_boundary_06010(self):
        value = "x" * 6010
        self.assertEqual(bounded_text(value, 6010), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6009)

    def test_boundary_06011(self):
        value = "x" * 6011
        self.assertEqual(bounded_text(value, 6011), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6010)

    def test_boundary_06012(self):
        value = "x" * 6012
        self.assertEqual(bounded_text(value, 6012), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6011)

    def test_boundary_06013(self):
        value = "x" * 6013
        self.assertEqual(bounded_text(value, 6013), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6012)

    def test_boundary_06014(self):
        value = "x" * 6014
        self.assertEqual(bounded_text(value, 6014), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6013)

    def test_boundary_06015(self):
        value = "x" * 6015
        self.assertEqual(bounded_text(value, 6015), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6014)

    def test_boundary_06016(self):
        value = "x" * 6016
        self.assertEqual(bounded_text(value, 6016), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6015)

    def test_boundary_06017(self):
        value = "x" * 6017
        self.assertEqual(bounded_text(value, 6017), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6016)

    def test_boundary_06018(self):
        value = "x" * 6018
        self.assertEqual(bounded_text(value, 6018), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6017)

    def test_boundary_06019(self):
        value = "x" * 6019
        self.assertEqual(bounded_text(value, 6019), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6018)

    def test_boundary_06020(self):
        value = "x" * 6020
        self.assertEqual(bounded_text(value, 6020), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6019)

    def test_boundary_06021(self):
        value = "x" * 6021
        self.assertEqual(bounded_text(value, 6021), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6020)

    def test_boundary_06022(self):
        value = "x" * 6022
        self.assertEqual(bounded_text(value, 6022), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6021)

    def test_boundary_06023(self):
        value = "x" * 6023
        self.assertEqual(bounded_text(value, 6023), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6022)

    def test_boundary_06024(self):
        value = "x" * 6024
        self.assertEqual(bounded_text(value, 6024), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6023)

    def test_boundary_06025(self):
        value = "x" * 6025
        self.assertEqual(bounded_text(value, 6025), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6024)

    def test_boundary_06026(self):
        value = "x" * 6026
        self.assertEqual(bounded_text(value, 6026), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6025)

    def test_boundary_06027(self):
        value = "x" * 6027
        self.assertEqual(bounded_text(value, 6027), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6026)

    def test_boundary_06028(self):
        value = "x" * 6028
        self.assertEqual(bounded_text(value, 6028), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6027)

    def test_boundary_06029(self):
        value = "x" * 6029
        self.assertEqual(bounded_text(value, 6029), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6028)

    def test_boundary_06030(self):
        value = "x" * 6030
        self.assertEqual(bounded_text(value, 6030), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6029)

    def test_boundary_06031(self):
        value = "x" * 6031
        self.assertEqual(bounded_text(value, 6031), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6030)

    def test_boundary_06032(self):
        value = "x" * 6032
        self.assertEqual(bounded_text(value, 6032), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6031)

    def test_boundary_06033(self):
        value = "x" * 6033
        self.assertEqual(bounded_text(value, 6033), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6032)

    def test_boundary_06034(self):
        value = "x" * 6034
        self.assertEqual(bounded_text(value, 6034), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6033)

    def test_boundary_06035(self):
        value = "x" * 6035
        self.assertEqual(bounded_text(value, 6035), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6034)

    def test_boundary_06036(self):
        value = "x" * 6036
        self.assertEqual(bounded_text(value, 6036), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6035)

    def test_boundary_06037(self):
        value = "x" * 6037
        self.assertEqual(bounded_text(value, 6037), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6036)

    def test_boundary_06038(self):
        value = "x" * 6038
        self.assertEqual(bounded_text(value, 6038), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6037)

    def test_boundary_06039(self):
        value = "x" * 6039
        self.assertEqual(bounded_text(value, 6039), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6038)

    def test_boundary_06040(self):
        value = "x" * 6040
        self.assertEqual(bounded_text(value, 6040), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6039)

    def test_boundary_06041(self):
        value = "x" * 6041
        self.assertEqual(bounded_text(value, 6041), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6040)

    def test_boundary_06042(self):
        value = "x" * 6042
        self.assertEqual(bounded_text(value, 6042), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6041)

    def test_boundary_06043(self):
        value = "x" * 6043
        self.assertEqual(bounded_text(value, 6043), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6042)

    def test_boundary_06044(self):
        value = "x" * 6044
        self.assertEqual(bounded_text(value, 6044), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6043)

    def test_boundary_06045(self):
        value = "x" * 6045
        self.assertEqual(bounded_text(value, 6045), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6044)

    def test_boundary_06046(self):
        value = "x" * 6046
        self.assertEqual(bounded_text(value, 6046), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6045)

    def test_boundary_06047(self):
        value = "x" * 6047
        self.assertEqual(bounded_text(value, 6047), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6046)

    def test_boundary_06048(self):
        value = "x" * 6048
        self.assertEqual(bounded_text(value, 6048), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6047)

    def test_boundary_06049(self):
        value = "x" * 6049
        self.assertEqual(bounded_text(value, 6049), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6048)

    def test_boundary_06050(self):
        value = "x" * 6050
        self.assertEqual(bounded_text(value, 6050), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6049)

    def test_boundary_06051(self):
        value = "x" * 6051
        self.assertEqual(bounded_text(value, 6051), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6050)

    def test_boundary_06052(self):
        value = "x" * 6052
        self.assertEqual(bounded_text(value, 6052), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6051)

    def test_boundary_06053(self):
        value = "x" * 6053
        self.assertEqual(bounded_text(value, 6053), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6052)

    def test_boundary_06054(self):
        value = "x" * 6054
        self.assertEqual(bounded_text(value, 6054), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6053)

    def test_boundary_06055(self):
        value = "x" * 6055
        self.assertEqual(bounded_text(value, 6055), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6054)

    def test_boundary_06056(self):
        value = "x" * 6056
        self.assertEqual(bounded_text(value, 6056), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6055)

    def test_boundary_06057(self):
        value = "x" * 6057
        self.assertEqual(bounded_text(value, 6057), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6056)

    def test_boundary_06058(self):
        value = "x" * 6058
        self.assertEqual(bounded_text(value, 6058), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6057)

    def test_boundary_06059(self):
        value = "x" * 6059
        self.assertEqual(bounded_text(value, 6059), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6058)

    def test_boundary_06060(self):
        value = "x" * 6060
        self.assertEqual(bounded_text(value, 6060), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6059)

    def test_boundary_06061(self):
        value = "x" * 6061
        self.assertEqual(bounded_text(value, 6061), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6060)

    def test_boundary_06062(self):
        value = "x" * 6062
        self.assertEqual(bounded_text(value, 6062), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6061)

    def test_boundary_06063(self):
        value = "x" * 6063
        self.assertEqual(bounded_text(value, 6063), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6062)

    def test_boundary_06064(self):
        value = "x" * 6064
        self.assertEqual(bounded_text(value, 6064), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6063)

    def test_boundary_06065(self):
        value = "x" * 6065
        self.assertEqual(bounded_text(value, 6065), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6064)

    def test_boundary_06066(self):
        value = "x" * 6066
        self.assertEqual(bounded_text(value, 6066), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6065)

    def test_boundary_06067(self):
        value = "x" * 6067
        self.assertEqual(bounded_text(value, 6067), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6066)

    def test_boundary_06068(self):
        value = "x" * 6068
        self.assertEqual(bounded_text(value, 6068), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6067)

    def test_boundary_06069(self):
        value = "x" * 6069
        self.assertEqual(bounded_text(value, 6069), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6068)

    def test_boundary_06070(self):
        value = "x" * 6070
        self.assertEqual(bounded_text(value, 6070), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6069)

    def test_boundary_06071(self):
        value = "x" * 6071
        self.assertEqual(bounded_text(value, 6071), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6070)

    def test_boundary_06072(self):
        value = "x" * 6072
        self.assertEqual(bounded_text(value, 6072), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6071)

    def test_boundary_06073(self):
        value = "x" * 6073
        self.assertEqual(bounded_text(value, 6073), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6072)

    def test_boundary_06074(self):
        value = "x" * 6074
        self.assertEqual(bounded_text(value, 6074), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6073)

    def test_boundary_06075(self):
        value = "x" * 6075
        self.assertEqual(bounded_text(value, 6075), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6074)

    def test_boundary_06076(self):
        value = "x" * 6076
        self.assertEqual(bounded_text(value, 6076), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6075)

    def test_boundary_06077(self):
        value = "x" * 6077
        self.assertEqual(bounded_text(value, 6077), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6076)

    def test_boundary_06078(self):
        value = "x" * 6078
        self.assertEqual(bounded_text(value, 6078), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6077)

    def test_boundary_06079(self):
        value = "x" * 6079
        self.assertEqual(bounded_text(value, 6079), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6078)

    def test_boundary_06080(self):
        value = "x" * 6080
        self.assertEqual(bounded_text(value, 6080), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6079)

    def test_boundary_06081(self):
        value = "x" * 6081
        self.assertEqual(bounded_text(value, 6081), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6080)

    def test_boundary_06082(self):
        value = "x" * 6082
        self.assertEqual(bounded_text(value, 6082), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6081)

    def test_boundary_06083(self):
        value = "x" * 6083
        self.assertEqual(bounded_text(value, 6083), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6082)

    def test_boundary_06084(self):
        value = "x" * 6084
        self.assertEqual(bounded_text(value, 6084), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6083)

    def test_boundary_06085(self):
        value = "x" * 6085
        self.assertEqual(bounded_text(value, 6085), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6084)

    def test_boundary_06086(self):
        value = "x" * 6086
        self.assertEqual(bounded_text(value, 6086), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6085)

    def test_boundary_06087(self):
        value = "x" * 6087
        self.assertEqual(bounded_text(value, 6087), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6086)

    def test_boundary_06088(self):
        value = "x" * 6088
        self.assertEqual(bounded_text(value, 6088), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6087)

    def test_boundary_06089(self):
        value = "x" * 6089
        self.assertEqual(bounded_text(value, 6089), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6088)

    def test_boundary_06090(self):
        value = "x" * 6090
        self.assertEqual(bounded_text(value, 6090), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6089)

    def test_boundary_06091(self):
        value = "x" * 6091
        self.assertEqual(bounded_text(value, 6091), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6090)

    def test_boundary_06092(self):
        value = "x" * 6092
        self.assertEqual(bounded_text(value, 6092), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6091)

    def test_boundary_06093(self):
        value = "x" * 6093
        self.assertEqual(bounded_text(value, 6093), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6092)

    def test_boundary_06094(self):
        value = "x" * 6094
        self.assertEqual(bounded_text(value, 6094), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6093)

    def test_boundary_06095(self):
        value = "x" * 6095
        self.assertEqual(bounded_text(value, 6095), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6094)

    def test_boundary_06096(self):
        value = "x" * 6096
        self.assertEqual(bounded_text(value, 6096), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6095)

    def test_boundary_06097(self):
        value = "x" * 6097
        self.assertEqual(bounded_text(value, 6097), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6096)

    def test_boundary_06098(self):
        value = "x" * 6098
        self.assertEqual(bounded_text(value, 6098), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6097)

    def test_boundary_06099(self):
        value = "x" * 6099
        self.assertEqual(bounded_text(value, 6099), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6098)

    def test_boundary_06100(self):
        value = "x" * 6100
        self.assertEqual(bounded_text(value, 6100), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6099)

    def test_boundary_06101(self):
        value = "x" * 6101
        self.assertEqual(bounded_text(value, 6101), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6100)

    def test_boundary_06102(self):
        value = "x" * 6102
        self.assertEqual(bounded_text(value, 6102), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6101)

    def test_boundary_06103(self):
        value = "x" * 6103
        self.assertEqual(bounded_text(value, 6103), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6102)

    def test_boundary_06104(self):
        value = "x" * 6104
        self.assertEqual(bounded_text(value, 6104), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6103)

    def test_boundary_06105(self):
        value = "x" * 6105
        self.assertEqual(bounded_text(value, 6105), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6104)

    def test_boundary_06106(self):
        value = "x" * 6106
        self.assertEqual(bounded_text(value, 6106), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6105)

    def test_boundary_06107(self):
        value = "x" * 6107
        self.assertEqual(bounded_text(value, 6107), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6106)

    def test_boundary_06108(self):
        value = "x" * 6108
        self.assertEqual(bounded_text(value, 6108), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6107)

    def test_boundary_06109(self):
        value = "x" * 6109
        self.assertEqual(bounded_text(value, 6109), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6108)

    def test_boundary_06110(self):
        value = "x" * 6110
        self.assertEqual(bounded_text(value, 6110), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6109)

    def test_boundary_06111(self):
        value = "x" * 6111
        self.assertEqual(bounded_text(value, 6111), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6110)

    def test_boundary_06112(self):
        value = "x" * 6112
        self.assertEqual(bounded_text(value, 6112), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6111)

    def test_boundary_06113(self):
        value = "x" * 6113
        self.assertEqual(bounded_text(value, 6113), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6112)

    def test_boundary_06114(self):
        value = "x" * 6114
        self.assertEqual(bounded_text(value, 6114), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6113)

    def test_boundary_06115(self):
        value = "x" * 6115
        self.assertEqual(bounded_text(value, 6115), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6114)

    def test_boundary_06116(self):
        value = "x" * 6116
        self.assertEqual(bounded_text(value, 6116), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6115)

    def test_boundary_06117(self):
        value = "x" * 6117
        self.assertEqual(bounded_text(value, 6117), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6116)

    def test_boundary_06118(self):
        value = "x" * 6118
        self.assertEqual(bounded_text(value, 6118), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6117)

    def test_boundary_06119(self):
        value = "x" * 6119
        self.assertEqual(bounded_text(value, 6119), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6118)

    def test_boundary_06120(self):
        value = "x" * 6120
        self.assertEqual(bounded_text(value, 6120), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6119)

    def test_boundary_06121(self):
        value = "x" * 6121
        self.assertEqual(bounded_text(value, 6121), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6120)

    def test_boundary_06122(self):
        value = "x" * 6122
        self.assertEqual(bounded_text(value, 6122), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6121)

    def test_boundary_06123(self):
        value = "x" * 6123
        self.assertEqual(bounded_text(value, 6123), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6122)

    def test_boundary_06124(self):
        value = "x" * 6124
        self.assertEqual(bounded_text(value, 6124), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6123)

    def test_boundary_06125(self):
        value = "x" * 6125
        self.assertEqual(bounded_text(value, 6125), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6124)

    def test_boundary_06126(self):
        value = "x" * 6126
        self.assertEqual(bounded_text(value, 6126), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6125)

    def test_boundary_06127(self):
        value = "x" * 6127
        self.assertEqual(bounded_text(value, 6127), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6126)

    def test_boundary_06128(self):
        value = "x" * 6128
        self.assertEqual(bounded_text(value, 6128), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6127)

    def test_boundary_06129(self):
        value = "x" * 6129
        self.assertEqual(bounded_text(value, 6129), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6128)

    def test_boundary_06130(self):
        value = "x" * 6130
        self.assertEqual(bounded_text(value, 6130), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6129)

    def test_boundary_06131(self):
        value = "x" * 6131
        self.assertEqual(bounded_text(value, 6131), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6130)

    def test_boundary_06132(self):
        value = "x" * 6132
        self.assertEqual(bounded_text(value, 6132), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6131)

    def test_boundary_06133(self):
        value = "x" * 6133
        self.assertEqual(bounded_text(value, 6133), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6132)

    def test_boundary_06134(self):
        value = "x" * 6134
        self.assertEqual(bounded_text(value, 6134), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6133)

    def test_boundary_06135(self):
        value = "x" * 6135
        self.assertEqual(bounded_text(value, 6135), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6134)

    def test_boundary_06136(self):
        value = "x" * 6136
        self.assertEqual(bounded_text(value, 6136), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6135)

    def test_boundary_06137(self):
        value = "x" * 6137
        self.assertEqual(bounded_text(value, 6137), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6136)

    def test_boundary_06138(self):
        value = "x" * 6138
        self.assertEqual(bounded_text(value, 6138), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6137)

    def test_boundary_06139(self):
        value = "x" * 6139
        self.assertEqual(bounded_text(value, 6139), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6138)

    def test_boundary_06140(self):
        value = "x" * 6140
        self.assertEqual(bounded_text(value, 6140), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6139)

    def test_boundary_06141(self):
        value = "x" * 6141
        self.assertEqual(bounded_text(value, 6141), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6140)

    def test_boundary_06142(self):
        value = "x" * 6142
        self.assertEqual(bounded_text(value, 6142), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6141)

    def test_boundary_06143(self):
        value = "x" * 6143
        self.assertEqual(bounded_text(value, 6143), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6142)

    def test_boundary_06144(self):
        value = "x" * 6144
        self.assertEqual(bounded_text(value, 6144), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6143)

    def test_boundary_06145(self):
        value = "x" * 6145
        self.assertEqual(bounded_text(value, 6145), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6144)

    def test_boundary_06146(self):
        value = "x" * 6146
        self.assertEqual(bounded_text(value, 6146), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6145)

    def test_boundary_06147(self):
        value = "x" * 6147
        self.assertEqual(bounded_text(value, 6147), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6146)

    def test_boundary_06148(self):
        value = "x" * 6148
        self.assertEqual(bounded_text(value, 6148), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6147)

    def test_boundary_06149(self):
        value = "x" * 6149
        self.assertEqual(bounded_text(value, 6149), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6148)

    def test_boundary_06150(self):
        value = "x" * 6150
        self.assertEqual(bounded_text(value, 6150), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6149)

    def test_boundary_06151(self):
        value = "x" * 6151
        self.assertEqual(bounded_text(value, 6151), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6150)

    def test_boundary_06152(self):
        value = "x" * 6152
        self.assertEqual(bounded_text(value, 6152), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6151)

    def test_boundary_06153(self):
        value = "x" * 6153
        self.assertEqual(bounded_text(value, 6153), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6152)

    def test_boundary_06154(self):
        value = "x" * 6154
        self.assertEqual(bounded_text(value, 6154), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6153)

    def test_boundary_06155(self):
        value = "x" * 6155
        self.assertEqual(bounded_text(value, 6155), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6154)

    def test_boundary_06156(self):
        value = "x" * 6156
        self.assertEqual(bounded_text(value, 6156), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6155)

    def test_boundary_06157(self):
        value = "x" * 6157
        self.assertEqual(bounded_text(value, 6157), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6156)

    def test_boundary_06158(self):
        value = "x" * 6158
        self.assertEqual(bounded_text(value, 6158), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6157)

    def test_boundary_06159(self):
        value = "x" * 6159
        self.assertEqual(bounded_text(value, 6159), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6158)

    def test_boundary_06160(self):
        value = "x" * 6160
        self.assertEqual(bounded_text(value, 6160), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6159)

    def test_boundary_06161(self):
        value = "x" * 6161
        self.assertEqual(bounded_text(value, 6161), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6160)

    def test_boundary_06162(self):
        value = "x" * 6162
        self.assertEqual(bounded_text(value, 6162), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6161)

    def test_boundary_06163(self):
        value = "x" * 6163
        self.assertEqual(bounded_text(value, 6163), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6162)

    def test_boundary_06164(self):
        value = "x" * 6164
        self.assertEqual(bounded_text(value, 6164), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6163)

    def test_boundary_06165(self):
        value = "x" * 6165
        self.assertEqual(bounded_text(value, 6165), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6164)

    def test_boundary_06166(self):
        value = "x" * 6166
        self.assertEqual(bounded_text(value, 6166), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6165)

    def test_boundary_06167(self):
        value = "x" * 6167
        self.assertEqual(bounded_text(value, 6167), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6166)

    def test_boundary_06168(self):
        value = "x" * 6168
        self.assertEqual(bounded_text(value, 6168), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6167)

    def test_boundary_06169(self):
        value = "x" * 6169
        self.assertEqual(bounded_text(value, 6169), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6168)

    def test_boundary_06170(self):
        value = "x" * 6170
        self.assertEqual(bounded_text(value, 6170), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6169)

    def test_boundary_06171(self):
        value = "x" * 6171
        self.assertEqual(bounded_text(value, 6171), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6170)

    def test_boundary_06172(self):
        value = "x" * 6172
        self.assertEqual(bounded_text(value, 6172), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6171)

    def test_boundary_06173(self):
        value = "x" * 6173
        self.assertEqual(bounded_text(value, 6173), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6172)

    def test_boundary_06174(self):
        value = "x" * 6174
        self.assertEqual(bounded_text(value, 6174), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6173)

    def test_boundary_06175(self):
        value = "x" * 6175
        self.assertEqual(bounded_text(value, 6175), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6174)

    def test_boundary_06176(self):
        value = "x" * 6176
        self.assertEqual(bounded_text(value, 6176), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6175)

    def test_boundary_06177(self):
        value = "x" * 6177
        self.assertEqual(bounded_text(value, 6177), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6176)

    def test_boundary_06178(self):
        value = "x" * 6178
        self.assertEqual(bounded_text(value, 6178), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6177)

    def test_boundary_06179(self):
        value = "x" * 6179
        self.assertEqual(bounded_text(value, 6179), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6178)

    def test_boundary_06180(self):
        value = "x" * 6180
        self.assertEqual(bounded_text(value, 6180), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6179)

    def test_boundary_06181(self):
        value = "x" * 6181
        self.assertEqual(bounded_text(value, 6181), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6180)

    def test_boundary_06182(self):
        value = "x" * 6182
        self.assertEqual(bounded_text(value, 6182), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6181)

    def test_boundary_06183(self):
        value = "x" * 6183
        self.assertEqual(bounded_text(value, 6183), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6182)

    def test_boundary_06184(self):
        value = "x" * 6184
        self.assertEqual(bounded_text(value, 6184), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6183)

    def test_boundary_06185(self):
        value = "x" * 6185
        self.assertEqual(bounded_text(value, 6185), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6184)

    def test_boundary_06186(self):
        value = "x" * 6186
        self.assertEqual(bounded_text(value, 6186), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6185)

    def test_boundary_06187(self):
        value = "x" * 6187
        self.assertEqual(bounded_text(value, 6187), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6186)

    def test_boundary_06188(self):
        value = "x" * 6188
        self.assertEqual(bounded_text(value, 6188), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6187)

    def test_boundary_06189(self):
        value = "x" * 6189
        self.assertEqual(bounded_text(value, 6189), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6188)

    def test_boundary_06190(self):
        value = "x" * 6190
        self.assertEqual(bounded_text(value, 6190), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6189)

    def test_boundary_06191(self):
        value = "x" * 6191
        self.assertEqual(bounded_text(value, 6191), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6190)

    def test_boundary_06192(self):
        value = "x" * 6192
        self.assertEqual(bounded_text(value, 6192), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6191)

    def test_boundary_06193(self):
        value = "x" * 6193
        self.assertEqual(bounded_text(value, 6193), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6192)

    def test_boundary_06194(self):
        value = "x" * 6194
        self.assertEqual(bounded_text(value, 6194), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6193)

    def test_boundary_06195(self):
        value = "x" * 6195
        self.assertEqual(bounded_text(value, 6195), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6194)

    def test_boundary_06196(self):
        value = "x" * 6196
        self.assertEqual(bounded_text(value, 6196), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6195)

    def test_boundary_06197(self):
        value = "x" * 6197
        self.assertEqual(bounded_text(value, 6197), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6196)

    def test_boundary_06198(self):
        value = "x" * 6198
        self.assertEqual(bounded_text(value, 6198), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6197)

    def test_boundary_06199(self):
        value = "x" * 6199
        self.assertEqual(bounded_text(value, 6199), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6198)

    def test_boundary_06200(self):
        value = "x" * 6200
        self.assertEqual(bounded_text(value, 6200), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6199)

    def test_boundary_06201(self):
        value = "x" * 6201
        self.assertEqual(bounded_text(value, 6201), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6200)

    def test_boundary_06202(self):
        value = "x" * 6202
        self.assertEqual(bounded_text(value, 6202), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6201)

    def test_boundary_06203(self):
        value = "x" * 6203
        self.assertEqual(bounded_text(value, 6203), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6202)

    def test_boundary_06204(self):
        value = "x" * 6204
        self.assertEqual(bounded_text(value, 6204), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6203)

    def test_boundary_06205(self):
        value = "x" * 6205
        self.assertEqual(bounded_text(value, 6205), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6204)

    def test_boundary_06206(self):
        value = "x" * 6206
        self.assertEqual(bounded_text(value, 6206), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6205)

    def test_boundary_06207(self):
        value = "x" * 6207
        self.assertEqual(bounded_text(value, 6207), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6206)

    def test_boundary_06208(self):
        value = "x" * 6208
        self.assertEqual(bounded_text(value, 6208), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6207)

    def test_boundary_06209(self):
        value = "x" * 6209
        self.assertEqual(bounded_text(value, 6209), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6208)

    def test_boundary_06210(self):
        value = "x" * 6210
        self.assertEqual(bounded_text(value, 6210), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6209)

    def test_boundary_06211(self):
        value = "x" * 6211
        self.assertEqual(bounded_text(value, 6211), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6210)

    def test_boundary_06212(self):
        value = "x" * 6212
        self.assertEqual(bounded_text(value, 6212), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6211)

    def test_boundary_06213(self):
        value = "x" * 6213
        self.assertEqual(bounded_text(value, 6213), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6212)

    def test_boundary_06214(self):
        value = "x" * 6214
        self.assertEqual(bounded_text(value, 6214), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6213)

    def test_boundary_06215(self):
        value = "x" * 6215
        self.assertEqual(bounded_text(value, 6215), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6214)

    def test_boundary_06216(self):
        value = "x" * 6216
        self.assertEqual(bounded_text(value, 6216), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6215)

    def test_boundary_06217(self):
        value = "x" * 6217
        self.assertEqual(bounded_text(value, 6217), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6216)

    def test_boundary_06218(self):
        value = "x" * 6218
        self.assertEqual(bounded_text(value, 6218), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6217)

    def test_boundary_06219(self):
        value = "x" * 6219
        self.assertEqual(bounded_text(value, 6219), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6218)

    def test_boundary_06220(self):
        value = "x" * 6220
        self.assertEqual(bounded_text(value, 6220), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6219)

    def test_boundary_06221(self):
        value = "x" * 6221
        self.assertEqual(bounded_text(value, 6221), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6220)

    def test_boundary_06222(self):
        value = "x" * 6222
        self.assertEqual(bounded_text(value, 6222), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6221)

    def test_boundary_06223(self):
        value = "x" * 6223
        self.assertEqual(bounded_text(value, 6223), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6222)

    def test_boundary_06224(self):
        value = "x" * 6224
        self.assertEqual(bounded_text(value, 6224), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6223)

    def test_boundary_06225(self):
        value = "x" * 6225
        self.assertEqual(bounded_text(value, 6225), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6224)

    def test_boundary_06226(self):
        value = "x" * 6226
        self.assertEqual(bounded_text(value, 6226), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6225)

    def test_boundary_06227(self):
        value = "x" * 6227
        self.assertEqual(bounded_text(value, 6227), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6226)

    def test_boundary_06228(self):
        value = "x" * 6228
        self.assertEqual(bounded_text(value, 6228), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6227)

    def test_boundary_06229(self):
        value = "x" * 6229
        self.assertEqual(bounded_text(value, 6229), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6228)

    def test_boundary_06230(self):
        value = "x" * 6230
        self.assertEqual(bounded_text(value, 6230), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6229)

    def test_boundary_06231(self):
        value = "x" * 6231
        self.assertEqual(bounded_text(value, 6231), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6230)

    def test_boundary_06232(self):
        value = "x" * 6232
        self.assertEqual(bounded_text(value, 6232), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6231)

    def test_boundary_06233(self):
        value = "x" * 6233
        self.assertEqual(bounded_text(value, 6233), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6232)

    def test_boundary_06234(self):
        value = "x" * 6234
        self.assertEqual(bounded_text(value, 6234), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6233)

    def test_boundary_06235(self):
        value = "x" * 6235
        self.assertEqual(bounded_text(value, 6235), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6234)

    def test_boundary_06236(self):
        value = "x" * 6236
        self.assertEqual(bounded_text(value, 6236), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6235)

    def test_boundary_06237(self):
        value = "x" * 6237
        self.assertEqual(bounded_text(value, 6237), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6236)

    def test_boundary_06238(self):
        value = "x" * 6238
        self.assertEqual(bounded_text(value, 6238), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6237)

    def test_boundary_06239(self):
        value = "x" * 6239
        self.assertEqual(bounded_text(value, 6239), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6238)

    def test_boundary_06240(self):
        value = "x" * 6240
        self.assertEqual(bounded_text(value, 6240), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6239)

    def test_boundary_06241(self):
        value = "x" * 6241
        self.assertEqual(bounded_text(value, 6241), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6240)

    def test_boundary_06242(self):
        value = "x" * 6242
        self.assertEqual(bounded_text(value, 6242), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6241)

    def test_boundary_06243(self):
        value = "x" * 6243
        self.assertEqual(bounded_text(value, 6243), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6242)

    def test_boundary_06244(self):
        value = "x" * 6244
        self.assertEqual(bounded_text(value, 6244), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6243)

    def test_boundary_06245(self):
        value = "x" * 6245
        self.assertEqual(bounded_text(value, 6245), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6244)

    def test_boundary_06246(self):
        value = "x" * 6246
        self.assertEqual(bounded_text(value, 6246), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6245)

    def test_boundary_06247(self):
        value = "x" * 6247
        self.assertEqual(bounded_text(value, 6247), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6246)

    def test_boundary_06248(self):
        value = "x" * 6248
        self.assertEqual(bounded_text(value, 6248), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6247)

    def test_boundary_06249(self):
        value = "x" * 6249
        self.assertEqual(bounded_text(value, 6249), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6248)

    def test_boundary_06250(self):
        value = "x" * 6250
        self.assertEqual(bounded_text(value, 6250), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6249)

    def test_boundary_06251(self):
        value = "x" * 6251
        self.assertEqual(bounded_text(value, 6251), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6250)

    def test_boundary_06252(self):
        value = "x" * 6252
        self.assertEqual(bounded_text(value, 6252), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6251)

    def test_boundary_06253(self):
        value = "x" * 6253
        self.assertEqual(bounded_text(value, 6253), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6252)

    def test_boundary_06254(self):
        value = "x" * 6254
        self.assertEqual(bounded_text(value, 6254), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6253)

    def test_boundary_06255(self):
        value = "x" * 6255
        self.assertEqual(bounded_text(value, 6255), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6254)

    def test_boundary_06256(self):
        value = "x" * 6256
        self.assertEqual(bounded_text(value, 6256), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6255)

    def test_boundary_06257(self):
        value = "x" * 6257
        self.assertEqual(bounded_text(value, 6257), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6256)

    def test_boundary_06258(self):
        value = "x" * 6258
        self.assertEqual(bounded_text(value, 6258), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6257)

    def test_boundary_06259(self):
        value = "x" * 6259
        self.assertEqual(bounded_text(value, 6259), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6258)

    def test_boundary_06260(self):
        value = "x" * 6260
        self.assertEqual(bounded_text(value, 6260), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6259)

    def test_boundary_06261(self):
        value = "x" * 6261
        self.assertEqual(bounded_text(value, 6261), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6260)

    def test_boundary_06262(self):
        value = "x" * 6262
        self.assertEqual(bounded_text(value, 6262), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6261)

    def test_boundary_06263(self):
        value = "x" * 6263
        self.assertEqual(bounded_text(value, 6263), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6262)

    def test_boundary_06264(self):
        value = "x" * 6264
        self.assertEqual(bounded_text(value, 6264), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6263)

    def test_boundary_06265(self):
        value = "x" * 6265
        self.assertEqual(bounded_text(value, 6265), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6264)

    def test_boundary_06266(self):
        value = "x" * 6266
        self.assertEqual(bounded_text(value, 6266), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6265)

    def test_boundary_06267(self):
        value = "x" * 6267
        self.assertEqual(bounded_text(value, 6267), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6266)

    def test_boundary_06268(self):
        value = "x" * 6268
        self.assertEqual(bounded_text(value, 6268), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6267)

    def test_boundary_06269(self):
        value = "x" * 6269
        self.assertEqual(bounded_text(value, 6269), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6268)

    def test_boundary_06270(self):
        value = "x" * 6270
        self.assertEqual(bounded_text(value, 6270), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6269)

    def test_boundary_06271(self):
        value = "x" * 6271
        self.assertEqual(bounded_text(value, 6271), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6270)

    def test_boundary_06272(self):
        value = "x" * 6272
        self.assertEqual(bounded_text(value, 6272), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6271)

    def test_boundary_06273(self):
        value = "x" * 6273
        self.assertEqual(bounded_text(value, 6273), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6272)

    def test_boundary_06274(self):
        value = "x" * 6274
        self.assertEqual(bounded_text(value, 6274), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6273)

    def test_boundary_06275(self):
        value = "x" * 6275
        self.assertEqual(bounded_text(value, 6275), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6274)

    def test_boundary_06276(self):
        value = "x" * 6276
        self.assertEqual(bounded_text(value, 6276), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6275)

    def test_boundary_06277(self):
        value = "x" * 6277
        self.assertEqual(bounded_text(value, 6277), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6276)

    def test_boundary_06278(self):
        value = "x" * 6278
        self.assertEqual(bounded_text(value, 6278), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6277)

    def test_boundary_06279(self):
        value = "x" * 6279
        self.assertEqual(bounded_text(value, 6279), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6278)

    def test_boundary_06280(self):
        value = "x" * 6280
        self.assertEqual(bounded_text(value, 6280), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6279)

    def test_boundary_06281(self):
        value = "x" * 6281
        self.assertEqual(bounded_text(value, 6281), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6280)

    def test_boundary_06282(self):
        value = "x" * 6282
        self.assertEqual(bounded_text(value, 6282), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6281)

    def test_boundary_06283(self):
        value = "x" * 6283
        self.assertEqual(bounded_text(value, 6283), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6282)

    def test_boundary_06284(self):
        value = "x" * 6284
        self.assertEqual(bounded_text(value, 6284), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6283)

    def test_boundary_06285(self):
        value = "x" * 6285
        self.assertEqual(bounded_text(value, 6285), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6284)

    def test_boundary_06286(self):
        value = "x" * 6286
        self.assertEqual(bounded_text(value, 6286), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6285)

    def test_boundary_06287(self):
        value = "x" * 6287
        self.assertEqual(bounded_text(value, 6287), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6286)

    def test_boundary_06288(self):
        value = "x" * 6288
        self.assertEqual(bounded_text(value, 6288), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6287)

    def test_boundary_06289(self):
        value = "x" * 6289
        self.assertEqual(bounded_text(value, 6289), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6288)

    def test_boundary_06290(self):
        value = "x" * 6290
        self.assertEqual(bounded_text(value, 6290), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6289)

    def test_boundary_06291(self):
        value = "x" * 6291
        self.assertEqual(bounded_text(value, 6291), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6290)

    def test_boundary_06292(self):
        value = "x" * 6292
        self.assertEqual(bounded_text(value, 6292), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6291)

    def test_boundary_06293(self):
        value = "x" * 6293
        self.assertEqual(bounded_text(value, 6293), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6292)

    def test_boundary_06294(self):
        value = "x" * 6294
        self.assertEqual(bounded_text(value, 6294), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6293)

    def test_boundary_06295(self):
        value = "x" * 6295
        self.assertEqual(bounded_text(value, 6295), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6294)

    def test_boundary_06296(self):
        value = "x" * 6296
        self.assertEqual(bounded_text(value, 6296), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6295)

    def test_boundary_06297(self):
        value = "x" * 6297
        self.assertEqual(bounded_text(value, 6297), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6296)

    def test_boundary_06298(self):
        value = "x" * 6298
        self.assertEqual(bounded_text(value, 6298), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6297)

    def test_boundary_06299(self):
        value = "x" * 6299
        self.assertEqual(bounded_text(value, 6299), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6298)

    def test_boundary_06300(self):
        value = "x" * 6300
        self.assertEqual(bounded_text(value, 6300), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6299)

    def test_boundary_06301(self):
        value = "x" * 6301
        self.assertEqual(bounded_text(value, 6301), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6300)

    def test_boundary_06302(self):
        value = "x" * 6302
        self.assertEqual(bounded_text(value, 6302), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6301)

    def test_boundary_06303(self):
        value = "x" * 6303
        self.assertEqual(bounded_text(value, 6303), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6302)

    def test_boundary_06304(self):
        value = "x" * 6304
        self.assertEqual(bounded_text(value, 6304), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6303)

    def test_boundary_06305(self):
        value = "x" * 6305
        self.assertEqual(bounded_text(value, 6305), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6304)

    def test_boundary_06306(self):
        value = "x" * 6306
        self.assertEqual(bounded_text(value, 6306), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6305)

    def test_boundary_06307(self):
        value = "x" * 6307
        self.assertEqual(bounded_text(value, 6307), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6306)

    def test_boundary_06308(self):
        value = "x" * 6308
        self.assertEqual(bounded_text(value, 6308), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6307)

    def test_boundary_06309(self):
        value = "x" * 6309
        self.assertEqual(bounded_text(value, 6309), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6308)

    def test_boundary_06310(self):
        value = "x" * 6310
        self.assertEqual(bounded_text(value, 6310), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6309)

    def test_boundary_06311(self):
        value = "x" * 6311
        self.assertEqual(bounded_text(value, 6311), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6310)

    def test_boundary_06312(self):
        value = "x" * 6312
        self.assertEqual(bounded_text(value, 6312), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6311)

    def test_boundary_06313(self):
        value = "x" * 6313
        self.assertEqual(bounded_text(value, 6313), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6312)

    def test_boundary_06314(self):
        value = "x" * 6314
        self.assertEqual(bounded_text(value, 6314), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6313)

    def test_boundary_06315(self):
        value = "x" * 6315
        self.assertEqual(bounded_text(value, 6315), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6314)

    def test_boundary_06316(self):
        value = "x" * 6316
        self.assertEqual(bounded_text(value, 6316), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6315)

    def test_boundary_06317(self):
        value = "x" * 6317
        self.assertEqual(bounded_text(value, 6317), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6316)

    def test_boundary_06318(self):
        value = "x" * 6318
        self.assertEqual(bounded_text(value, 6318), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6317)

    def test_boundary_06319(self):
        value = "x" * 6319
        self.assertEqual(bounded_text(value, 6319), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6318)

    def test_boundary_06320(self):
        value = "x" * 6320
        self.assertEqual(bounded_text(value, 6320), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6319)

    def test_boundary_06321(self):
        value = "x" * 6321
        self.assertEqual(bounded_text(value, 6321), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6320)

    def test_boundary_06322(self):
        value = "x" * 6322
        self.assertEqual(bounded_text(value, 6322), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6321)

    def test_boundary_06323(self):
        value = "x" * 6323
        self.assertEqual(bounded_text(value, 6323), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6322)

    def test_boundary_06324(self):
        value = "x" * 6324
        self.assertEqual(bounded_text(value, 6324), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6323)

    def test_boundary_06325(self):
        value = "x" * 6325
        self.assertEqual(bounded_text(value, 6325), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6324)

    def test_boundary_06326(self):
        value = "x" * 6326
        self.assertEqual(bounded_text(value, 6326), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6325)

    def test_boundary_06327(self):
        value = "x" * 6327
        self.assertEqual(bounded_text(value, 6327), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6326)

    def test_boundary_06328(self):
        value = "x" * 6328
        self.assertEqual(bounded_text(value, 6328), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6327)

    def test_boundary_06329(self):
        value = "x" * 6329
        self.assertEqual(bounded_text(value, 6329), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6328)

    def test_boundary_06330(self):
        value = "x" * 6330
        self.assertEqual(bounded_text(value, 6330), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6329)

    def test_boundary_06331(self):
        value = "x" * 6331
        self.assertEqual(bounded_text(value, 6331), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6330)

    def test_boundary_06332(self):
        value = "x" * 6332
        self.assertEqual(bounded_text(value, 6332), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6331)

    def test_boundary_06333(self):
        value = "x" * 6333
        self.assertEqual(bounded_text(value, 6333), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6332)

    def test_boundary_06334(self):
        value = "x" * 6334
        self.assertEqual(bounded_text(value, 6334), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6333)

    def test_boundary_06335(self):
        value = "x" * 6335
        self.assertEqual(bounded_text(value, 6335), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6334)

    def test_boundary_06336(self):
        value = "x" * 6336
        self.assertEqual(bounded_text(value, 6336), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6335)

    def test_boundary_06337(self):
        value = "x" * 6337
        self.assertEqual(bounded_text(value, 6337), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6336)

    def test_boundary_06338(self):
        value = "x" * 6338
        self.assertEqual(bounded_text(value, 6338), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6337)

    def test_boundary_06339(self):
        value = "x" * 6339
        self.assertEqual(bounded_text(value, 6339), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6338)

    def test_boundary_06340(self):
        value = "x" * 6340
        self.assertEqual(bounded_text(value, 6340), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6339)

    def test_boundary_06341(self):
        value = "x" * 6341
        self.assertEqual(bounded_text(value, 6341), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6340)

    def test_boundary_06342(self):
        value = "x" * 6342
        self.assertEqual(bounded_text(value, 6342), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6341)

    def test_boundary_06343(self):
        value = "x" * 6343
        self.assertEqual(bounded_text(value, 6343), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6342)

    def test_boundary_06344(self):
        value = "x" * 6344
        self.assertEqual(bounded_text(value, 6344), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6343)

    def test_boundary_06345(self):
        value = "x" * 6345
        self.assertEqual(bounded_text(value, 6345), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6344)

    def test_boundary_06346(self):
        value = "x" * 6346
        self.assertEqual(bounded_text(value, 6346), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6345)

    def test_boundary_06347(self):
        value = "x" * 6347
        self.assertEqual(bounded_text(value, 6347), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6346)

    def test_boundary_06348(self):
        value = "x" * 6348
        self.assertEqual(bounded_text(value, 6348), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6347)

    def test_boundary_06349(self):
        value = "x" * 6349
        self.assertEqual(bounded_text(value, 6349), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6348)

    def test_boundary_06350(self):
        value = "x" * 6350
        self.assertEqual(bounded_text(value, 6350), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6349)

    def test_boundary_06351(self):
        value = "x" * 6351
        self.assertEqual(bounded_text(value, 6351), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6350)

    def test_boundary_06352(self):
        value = "x" * 6352
        self.assertEqual(bounded_text(value, 6352), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6351)

    def test_boundary_06353(self):
        value = "x" * 6353
        self.assertEqual(bounded_text(value, 6353), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6352)

    def test_boundary_06354(self):
        value = "x" * 6354
        self.assertEqual(bounded_text(value, 6354), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6353)

    def test_boundary_06355(self):
        value = "x" * 6355
        self.assertEqual(bounded_text(value, 6355), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6354)

    def test_boundary_06356(self):
        value = "x" * 6356
        self.assertEqual(bounded_text(value, 6356), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6355)

    def test_boundary_06357(self):
        value = "x" * 6357
        self.assertEqual(bounded_text(value, 6357), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6356)

    def test_boundary_06358(self):
        value = "x" * 6358
        self.assertEqual(bounded_text(value, 6358), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6357)

    def test_boundary_06359(self):
        value = "x" * 6359
        self.assertEqual(bounded_text(value, 6359), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6358)

    def test_boundary_06360(self):
        value = "x" * 6360
        self.assertEqual(bounded_text(value, 6360), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6359)

    def test_boundary_06361(self):
        value = "x" * 6361
        self.assertEqual(bounded_text(value, 6361), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6360)

    def test_boundary_06362(self):
        value = "x" * 6362
        self.assertEqual(bounded_text(value, 6362), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6361)

    def test_boundary_06363(self):
        value = "x" * 6363
        self.assertEqual(bounded_text(value, 6363), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6362)

    def test_boundary_06364(self):
        value = "x" * 6364
        self.assertEqual(bounded_text(value, 6364), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6363)

    def test_boundary_06365(self):
        value = "x" * 6365
        self.assertEqual(bounded_text(value, 6365), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6364)

    def test_boundary_06366(self):
        value = "x" * 6366
        self.assertEqual(bounded_text(value, 6366), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6365)

    def test_boundary_06367(self):
        value = "x" * 6367
        self.assertEqual(bounded_text(value, 6367), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6366)

    def test_boundary_06368(self):
        value = "x" * 6368
        self.assertEqual(bounded_text(value, 6368), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6367)

    def test_boundary_06369(self):
        value = "x" * 6369
        self.assertEqual(bounded_text(value, 6369), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6368)

    def test_boundary_06370(self):
        value = "x" * 6370
        self.assertEqual(bounded_text(value, 6370), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6369)

    def test_boundary_06371(self):
        value = "x" * 6371
        self.assertEqual(bounded_text(value, 6371), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6370)

    def test_boundary_06372(self):
        value = "x" * 6372
        self.assertEqual(bounded_text(value, 6372), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6371)

    def test_boundary_06373(self):
        value = "x" * 6373
        self.assertEqual(bounded_text(value, 6373), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6372)

    def test_boundary_06374(self):
        value = "x" * 6374
        self.assertEqual(bounded_text(value, 6374), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6373)

    def test_boundary_06375(self):
        value = "x" * 6375
        self.assertEqual(bounded_text(value, 6375), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6374)

    def test_boundary_06376(self):
        value = "x" * 6376
        self.assertEqual(bounded_text(value, 6376), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6375)

    def test_boundary_06377(self):
        value = "x" * 6377
        self.assertEqual(bounded_text(value, 6377), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6376)

    def test_boundary_06378(self):
        value = "x" * 6378
        self.assertEqual(bounded_text(value, 6378), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6377)

    def test_boundary_06379(self):
        value = "x" * 6379
        self.assertEqual(bounded_text(value, 6379), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6378)

    def test_boundary_06380(self):
        value = "x" * 6380
        self.assertEqual(bounded_text(value, 6380), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6379)

    def test_boundary_06381(self):
        value = "x" * 6381
        self.assertEqual(bounded_text(value, 6381), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6380)

    def test_boundary_06382(self):
        value = "x" * 6382
        self.assertEqual(bounded_text(value, 6382), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6381)

    def test_boundary_06383(self):
        value = "x" * 6383
        self.assertEqual(bounded_text(value, 6383), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6382)

    def test_boundary_06384(self):
        value = "x" * 6384
        self.assertEqual(bounded_text(value, 6384), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6383)

    def test_boundary_06385(self):
        value = "x" * 6385
        self.assertEqual(bounded_text(value, 6385), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6384)

    def test_boundary_06386(self):
        value = "x" * 6386
        self.assertEqual(bounded_text(value, 6386), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6385)

    def test_boundary_06387(self):
        value = "x" * 6387
        self.assertEqual(bounded_text(value, 6387), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6386)

    def test_boundary_06388(self):
        value = "x" * 6388
        self.assertEqual(bounded_text(value, 6388), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6387)

    def test_boundary_06389(self):
        value = "x" * 6389
        self.assertEqual(bounded_text(value, 6389), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6388)

    def test_boundary_06390(self):
        value = "x" * 6390
        self.assertEqual(bounded_text(value, 6390), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6389)

    def test_boundary_06391(self):
        value = "x" * 6391
        self.assertEqual(bounded_text(value, 6391), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6390)

    def test_boundary_06392(self):
        value = "x" * 6392
        self.assertEqual(bounded_text(value, 6392), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6391)

    def test_boundary_06393(self):
        value = "x" * 6393
        self.assertEqual(bounded_text(value, 6393), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6392)

    def test_boundary_06394(self):
        value = "x" * 6394
        self.assertEqual(bounded_text(value, 6394), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6393)

    def test_boundary_06395(self):
        value = "x" * 6395
        self.assertEqual(bounded_text(value, 6395), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6394)

    def test_boundary_06396(self):
        value = "x" * 6396
        self.assertEqual(bounded_text(value, 6396), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6395)

    def test_boundary_06397(self):
        value = "x" * 6397
        self.assertEqual(bounded_text(value, 6397), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6396)

    def test_boundary_06398(self):
        value = "x" * 6398
        self.assertEqual(bounded_text(value, 6398), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6397)

    def test_boundary_06399(self):
        value = "x" * 6399
        self.assertEqual(bounded_text(value, 6399), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6398)

    def test_boundary_06400(self):
        value = "x" * 6400
        self.assertEqual(bounded_text(value, 6400), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 6399)

