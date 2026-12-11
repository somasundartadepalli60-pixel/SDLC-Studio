"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_04001(self):
        value = "x" * 4001
        self.assertEqual(bounded_text(value, 4001), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4000)

    def test_boundary_04002(self):
        value = "x" * 4002
        self.assertEqual(bounded_text(value, 4002), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4001)

    def test_boundary_04003(self):
        value = "x" * 4003
        self.assertEqual(bounded_text(value, 4003), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4002)

    def test_boundary_04004(self):
        value = "x" * 4004
        self.assertEqual(bounded_text(value, 4004), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4003)

    def test_boundary_04005(self):
        value = "x" * 4005
        self.assertEqual(bounded_text(value, 4005), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4004)

    def test_boundary_04006(self):
        value = "x" * 4006
        self.assertEqual(bounded_text(value, 4006), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4005)

    def test_boundary_04007(self):
        value = "x" * 4007
        self.assertEqual(bounded_text(value, 4007), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4006)

    def test_boundary_04008(self):
        value = "x" * 4008
        self.assertEqual(bounded_text(value, 4008), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4007)

    def test_boundary_04009(self):
        value = "x" * 4009
        self.assertEqual(bounded_text(value, 4009), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4008)

    def test_boundary_04010(self):
        value = "x" * 4010
        self.assertEqual(bounded_text(value, 4010), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4009)

    def test_boundary_04011(self):
        value = "x" * 4011
        self.assertEqual(bounded_text(value, 4011), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4010)

    def test_boundary_04012(self):
        value = "x" * 4012
        self.assertEqual(bounded_text(value, 4012), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4011)

    def test_boundary_04013(self):
        value = "x" * 4013
        self.assertEqual(bounded_text(value, 4013), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4012)

    def test_boundary_04014(self):
        value = "x" * 4014
        self.assertEqual(bounded_text(value, 4014), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4013)

    def test_boundary_04015(self):
        value = "x" * 4015
        self.assertEqual(bounded_text(value, 4015), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4014)

    def test_boundary_04016(self):
        value = "x" * 4016
        self.assertEqual(bounded_text(value, 4016), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4015)

    def test_boundary_04017(self):
        value = "x" * 4017
        self.assertEqual(bounded_text(value, 4017), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4016)

    def test_boundary_04018(self):
        value = "x" * 4018
        self.assertEqual(bounded_text(value, 4018), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4017)

    def test_boundary_04019(self):
        value = "x" * 4019
        self.assertEqual(bounded_text(value, 4019), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4018)

    def test_boundary_04020(self):
        value = "x" * 4020
        self.assertEqual(bounded_text(value, 4020), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4019)

    def test_boundary_04021(self):
        value = "x" * 4021
        self.assertEqual(bounded_text(value, 4021), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4020)

    def test_boundary_04022(self):
        value = "x" * 4022
        self.assertEqual(bounded_text(value, 4022), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4021)

    def test_boundary_04023(self):
        value = "x" * 4023
        self.assertEqual(bounded_text(value, 4023), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4022)

    def test_boundary_04024(self):
        value = "x" * 4024
        self.assertEqual(bounded_text(value, 4024), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4023)

    def test_boundary_04025(self):
        value = "x" * 4025
        self.assertEqual(bounded_text(value, 4025), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4024)

    def test_boundary_04026(self):
        value = "x" * 4026
        self.assertEqual(bounded_text(value, 4026), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4025)

    def test_boundary_04027(self):
        value = "x" * 4027
        self.assertEqual(bounded_text(value, 4027), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4026)

    def test_boundary_04028(self):
        value = "x" * 4028
        self.assertEqual(bounded_text(value, 4028), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4027)

    def test_boundary_04029(self):
        value = "x" * 4029
        self.assertEqual(bounded_text(value, 4029), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4028)

    def test_boundary_04030(self):
        value = "x" * 4030
        self.assertEqual(bounded_text(value, 4030), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4029)

    def test_boundary_04031(self):
        value = "x" * 4031
        self.assertEqual(bounded_text(value, 4031), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4030)

    def test_boundary_04032(self):
        value = "x" * 4032
        self.assertEqual(bounded_text(value, 4032), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4031)

    def test_boundary_04033(self):
        value = "x" * 4033
        self.assertEqual(bounded_text(value, 4033), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4032)

    def test_boundary_04034(self):
        value = "x" * 4034
        self.assertEqual(bounded_text(value, 4034), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4033)

    def test_boundary_04035(self):
        value = "x" * 4035
        self.assertEqual(bounded_text(value, 4035), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4034)

    def test_boundary_04036(self):
        value = "x" * 4036
        self.assertEqual(bounded_text(value, 4036), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4035)

    def test_boundary_04037(self):
        value = "x" * 4037
        self.assertEqual(bounded_text(value, 4037), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4036)

    def test_boundary_04038(self):
        value = "x" * 4038
        self.assertEqual(bounded_text(value, 4038), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4037)

    def test_boundary_04039(self):
        value = "x" * 4039
        self.assertEqual(bounded_text(value, 4039), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4038)

    def test_boundary_04040(self):
        value = "x" * 4040
        self.assertEqual(bounded_text(value, 4040), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4039)

    def test_boundary_04041(self):
        value = "x" * 4041
        self.assertEqual(bounded_text(value, 4041), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4040)

    def test_boundary_04042(self):
        value = "x" * 4042
        self.assertEqual(bounded_text(value, 4042), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4041)

    def test_boundary_04043(self):
        value = "x" * 4043
        self.assertEqual(bounded_text(value, 4043), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4042)

    def test_boundary_04044(self):
        value = "x" * 4044
        self.assertEqual(bounded_text(value, 4044), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4043)

    def test_boundary_04045(self):
        value = "x" * 4045
        self.assertEqual(bounded_text(value, 4045), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4044)

    def test_boundary_04046(self):
        value = "x" * 4046
        self.assertEqual(bounded_text(value, 4046), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4045)

    def test_boundary_04047(self):
        value = "x" * 4047
        self.assertEqual(bounded_text(value, 4047), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4046)

    def test_boundary_04048(self):
        value = "x" * 4048
        self.assertEqual(bounded_text(value, 4048), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4047)

    def test_boundary_04049(self):
        value = "x" * 4049
        self.assertEqual(bounded_text(value, 4049), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4048)

    def test_boundary_04050(self):
        value = "x" * 4050
        self.assertEqual(bounded_text(value, 4050), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4049)

    def test_boundary_04051(self):
        value = "x" * 4051
        self.assertEqual(bounded_text(value, 4051), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4050)

    def test_boundary_04052(self):
        value = "x" * 4052
        self.assertEqual(bounded_text(value, 4052), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4051)

    def test_boundary_04053(self):
        value = "x" * 4053
        self.assertEqual(bounded_text(value, 4053), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4052)

    def test_boundary_04054(self):
        value = "x" * 4054
        self.assertEqual(bounded_text(value, 4054), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4053)

    def test_boundary_04055(self):
        value = "x" * 4055
        self.assertEqual(bounded_text(value, 4055), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4054)

    def test_boundary_04056(self):
        value = "x" * 4056
        self.assertEqual(bounded_text(value, 4056), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4055)

    def test_boundary_04057(self):
        value = "x" * 4057
        self.assertEqual(bounded_text(value, 4057), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4056)

    def test_boundary_04058(self):
        value = "x" * 4058
        self.assertEqual(bounded_text(value, 4058), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4057)

    def test_boundary_04059(self):
        value = "x" * 4059
        self.assertEqual(bounded_text(value, 4059), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4058)

    def test_boundary_04060(self):
        value = "x" * 4060
        self.assertEqual(bounded_text(value, 4060), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4059)

    def test_boundary_04061(self):
        value = "x" * 4061
        self.assertEqual(bounded_text(value, 4061), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4060)

    def test_boundary_04062(self):
        value = "x" * 4062
        self.assertEqual(bounded_text(value, 4062), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4061)

    def test_boundary_04063(self):
        value = "x" * 4063
        self.assertEqual(bounded_text(value, 4063), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4062)

    def test_boundary_04064(self):
        value = "x" * 4064
        self.assertEqual(bounded_text(value, 4064), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4063)

    def test_boundary_04065(self):
        value = "x" * 4065
        self.assertEqual(bounded_text(value, 4065), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4064)

    def test_boundary_04066(self):
        value = "x" * 4066
        self.assertEqual(bounded_text(value, 4066), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4065)

    def test_boundary_04067(self):
        value = "x" * 4067
        self.assertEqual(bounded_text(value, 4067), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4066)

    def test_boundary_04068(self):
        value = "x" * 4068
        self.assertEqual(bounded_text(value, 4068), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4067)

    def test_boundary_04069(self):
        value = "x" * 4069
        self.assertEqual(bounded_text(value, 4069), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4068)

    def test_boundary_04070(self):
        value = "x" * 4070
        self.assertEqual(bounded_text(value, 4070), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4069)

    def test_boundary_04071(self):
        value = "x" * 4071
        self.assertEqual(bounded_text(value, 4071), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4070)

    def test_boundary_04072(self):
        value = "x" * 4072
        self.assertEqual(bounded_text(value, 4072), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4071)

    def test_boundary_04073(self):
        value = "x" * 4073
        self.assertEqual(bounded_text(value, 4073), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4072)

    def test_boundary_04074(self):
        value = "x" * 4074
        self.assertEqual(bounded_text(value, 4074), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4073)

    def test_boundary_04075(self):
        value = "x" * 4075
        self.assertEqual(bounded_text(value, 4075), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4074)

    def test_boundary_04076(self):
        value = "x" * 4076
        self.assertEqual(bounded_text(value, 4076), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4075)

    def test_boundary_04077(self):
        value = "x" * 4077
        self.assertEqual(bounded_text(value, 4077), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4076)

    def test_boundary_04078(self):
        value = "x" * 4078
        self.assertEqual(bounded_text(value, 4078), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4077)

    def test_boundary_04079(self):
        value = "x" * 4079
        self.assertEqual(bounded_text(value, 4079), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4078)

    def test_boundary_04080(self):
        value = "x" * 4080
        self.assertEqual(bounded_text(value, 4080), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4079)

    def test_boundary_04081(self):
        value = "x" * 4081
        self.assertEqual(bounded_text(value, 4081), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4080)

    def test_boundary_04082(self):
        value = "x" * 4082
        self.assertEqual(bounded_text(value, 4082), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4081)

    def test_boundary_04083(self):
        value = "x" * 4083
        self.assertEqual(bounded_text(value, 4083), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4082)

    def test_boundary_04084(self):
        value = "x" * 4084
        self.assertEqual(bounded_text(value, 4084), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4083)

    def test_boundary_04085(self):
        value = "x" * 4085
        self.assertEqual(bounded_text(value, 4085), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4084)

    def test_boundary_04086(self):
        value = "x" * 4086
        self.assertEqual(bounded_text(value, 4086), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4085)

    def test_boundary_04087(self):
        value = "x" * 4087
        self.assertEqual(bounded_text(value, 4087), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4086)

    def test_boundary_04088(self):
        value = "x" * 4088
        self.assertEqual(bounded_text(value, 4088), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4087)

    def test_boundary_04089(self):
        value = "x" * 4089
        self.assertEqual(bounded_text(value, 4089), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4088)

    def test_boundary_04090(self):
        value = "x" * 4090
        self.assertEqual(bounded_text(value, 4090), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4089)

    def test_boundary_04091(self):
        value = "x" * 4091
        self.assertEqual(bounded_text(value, 4091), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4090)

    def test_boundary_04092(self):
        value = "x" * 4092
        self.assertEqual(bounded_text(value, 4092), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4091)

    def test_boundary_04093(self):
        value = "x" * 4093
        self.assertEqual(bounded_text(value, 4093), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4092)

    def test_boundary_04094(self):
        value = "x" * 4094
        self.assertEqual(bounded_text(value, 4094), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4093)

    def test_boundary_04095(self):
        value = "x" * 4095
        self.assertEqual(bounded_text(value, 4095), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4094)

    def test_boundary_04096(self):
        value = "x" * 4096
        self.assertEqual(bounded_text(value, 4096), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4095)

    def test_boundary_04097(self):
        value = "x" * 4097
        self.assertEqual(bounded_text(value, 4097), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4096)

    def test_boundary_04098(self):
        value = "x" * 4098
        self.assertEqual(bounded_text(value, 4098), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4097)

    def test_boundary_04099(self):
        value = "x" * 4099
        self.assertEqual(bounded_text(value, 4099), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4098)

    def test_boundary_04100(self):
        value = "x" * 4100
        self.assertEqual(bounded_text(value, 4100), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4099)

    def test_boundary_04101(self):
        value = "x" * 4101
        self.assertEqual(bounded_text(value, 4101), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4100)

    def test_boundary_04102(self):
        value = "x" * 4102
        self.assertEqual(bounded_text(value, 4102), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4101)

    def test_boundary_04103(self):
        value = "x" * 4103
        self.assertEqual(bounded_text(value, 4103), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4102)

    def test_boundary_04104(self):
        value = "x" * 4104
        self.assertEqual(bounded_text(value, 4104), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4103)

    def test_boundary_04105(self):
        value = "x" * 4105
        self.assertEqual(bounded_text(value, 4105), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4104)

    def test_boundary_04106(self):
        value = "x" * 4106
        self.assertEqual(bounded_text(value, 4106), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4105)

    def test_boundary_04107(self):
        value = "x" * 4107
        self.assertEqual(bounded_text(value, 4107), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4106)

    def test_boundary_04108(self):
        value = "x" * 4108
        self.assertEqual(bounded_text(value, 4108), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4107)

    def test_boundary_04109(self):
        value = "x" * 4109
        self.assertEqual(bounded_text(value, 4109), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4108)

    def test_boundary_04110(self):
        value = "x" * 4110
        self.assertEqual(bounded_text(value, 4110), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4109)

    def test_boundary_04111(self):
        value = "x" * 4111
        self.assertEqual(bounded_text(value, 4111), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4110)

    def test_boundary_04112(self):
        value = "x" * 4112
        self.assertEqual(bounded_text(value, 4112), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4111)

    def test_boundary_04113(self):
        value = "x" * 4113
        self.assertEqual(bounded_text(value, 4113), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4112)

    def test_boundary_04114(self):
        value = "x" * 4114
        self.assertEqual(bounded_text(value, 4114), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4113)

    def test_boundary_04115(self):
        value = "x" * 4115
        self.assertEqual(bounded_text(value, 4115), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4114)

    def test_boundary_04116(self):
        value = "x" * 4116
        self.assertEqual(bounded_text(value, 4116), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4115)

    def test_boundary_04117(self):
        value = "x" * 4117
        self.assertEqual(bounded_text(value, 4117), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4116)

    def test_boundary_04118(self):
        value = "x" * 4118
        self.assertEqual(bounded_text(value, 4118), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4117)

    def test_boundary_04119(self):
        value = "x" * 4119
        self.assertEqual(bounded_text(value, 4119), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4118)

    def test_boundary_04120(self):
        value = "x" * 4120
        self.assertEqual(bounded_text(value, 4120), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4119)

    def test_boundary_04121(self):
        value = "x" * 4121
        self.assertEqual(bounded_text(value, 4121), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4120)

    def test_boundary_04122(self):
        value = "x" * 4122
        self.assertEqual(bounded_text(value, 4122), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4121)

    def test_boundary_04123(self):
        value = "x" * 4123
        self.assertEqual(bounded_text(value, 4123), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4122)

    def test_boundary_04124(self):
        value = "x" * 4124
        self.assertEqual(bounded_text(value, 4124), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4123)

    def test_boundary_04125(self):
        value = "x" * 4125
        self.assertEqual(bounded_text(value, 4125), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4124)

    def test_boundary_04126(self):
        value = "x" * 4126
        self.assertEqual(bounded_text(value, 4126), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4125)

    def test_boundary_04127(self):
        value = "x" * 4127
        self.assertEqual(bounded_text(value, 4127), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4126)

    def test_boundary_04128(self):
        value = "x" * 4128
        self.assertEqual(bounded_text(value, 4128), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4127)

    def test_boundary_04129(self):
        value = "x" * 4129
        self.assertEqual(bounded_text(value, 4129), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4128)

    def test_boundary_04130(self):
        value = "x" * 4130
        self.assertEqual(bounded_text(value, 4130), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4129)

    def test_boundary_04131(self):
        value = "x" * 4131
        self.assertEqual(bounded_text(value, 4131), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4130)

    def test_boundary_04132(self):
        value = "x" * 4132
        self.assertEqual(bounded_text(value, 4132), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4131)

    def test_boundary_04133(self):
        value = "x" * 4133
        self.assertEqual(bounded_text(value, 4133), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4132)

    def test_boundary_04134(self):
        value = "x" * 4134
        self.assertEqual(bounded_text(value, 4134), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4133)

    def test_boundary_04135(self):
        value = "x" * 4135
        self.assertEqual(bounded_text(value, 4135), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4134)

    def test_boundary_04136(self):
        value = "x" * 4136
        self.assertEqual(bounded_text(value, 4136), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4135)

    def test_boundary_04137(self):
        value = "x" * 4137
        self.assertEqual(bounded_text(value, 4137), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4136)

    def test_boundary_04138(self):
        value = "x" * 4138
        self.assertEqual(bounded_text(value, 4138), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4137)

    def test_boundary_04139(self):
        value = "x" * 4139
        self.assertEqual(bounded_text(value, 4139), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4138)

    def test_boundary_04140(self):
        value = "x" * 4140
        self.assertEqual(bounded_text(value, 4140), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4139)

    def test_boundary_04141(self):
        value = "x" * 4141
        self.assertEqual(bounded_text(value, 4141), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4140)

    def test_boundary_04142(self):
        value = "x" * 4142
        self.assertEqual(bounded_text(value, 4142), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4141)

    def test_boundary_04143(self):
        value = "x" * 4143
        self.assertEqual(bounded_text(value, 4143), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4142)

    def test_boundary_04144(self):
        value = "x" * 4144
        self.assertEqual(bounded_text(value, 4144), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4143)

    def test_boundary_04145(self):
        value = "x" * 4145
        self.assertEqual(bounded_text(value, 4145), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4144)

    def test_boundary_04146(self):
        value = "x" * 4146
        self.assertEqual(bounded_text(value, 4146), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4145)

    def test_boundary_04147(self):
        value = "x" * 4147
        self.assertEqual(bounded_text(value, 4147), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4146)

    def test_boundary_04148(self):
        value = "x" * 4148
        self.assertEqual(bounded_text(value, 4148), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4147)

    def test_boundary_04149(self):
        value = "x" * 4149
        self.assertEqual(bounded_text(value, 4149), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4148)

    def test_boundary_04150(self):
        value = "x" * 4150
        self.assertEqual(bounded_text(value, 4150), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4149)

    def test_boundary_04151(self):
        value = "x" * 4151
        self.assertEqual(bounded_text(value, 4151), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4150)

    def test_boundary_04152(self):
        value = "x" * 4152
        self.assertEqual(bounded_text(value, 4152), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4151)

    def test_boundary_04153(self):
        value = "x" * 4153
        self.assertEqual(bounded_text(value, 4153), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4152)

    def test_boundary_04154(self):
        value = "x" * 4154
        self.assertEqual(bounded_text(value, 4154), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4153)

    def test_boundary_04155(self):
        value = "x" * 4155
        self.assertEqual(bounded_text(value, 4155), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4154)

    def test_boundary_04156(self):
        value = "x" * 4156
        self.assertEqual(bounded_text(value, 4156), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4155)

    def test_boundary_04157(self):
        value = "x" * 4157
        self.assertEqual(bounded_text(value, 4157), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4156)

    def test_boundary_04158(self):
        value = "x" * 4158
        self.assertEqual(bounded_text(value, 4158), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4157)

    def test_boundary_04159(self):
        value = "x" * 4159
        self.assertEqual(bounded_text(value, 4159), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4158)

    def test_boundary_04160(self):
        value = "x" * 4160
        self.assertEqual(bounded_text(value, 4160), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4159)

    def test_boundary_04161(self):
        value = "x" * 4161
        self.assertEqual(bounded_text(value, 4161), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4160)

    def test_boundary_04162(self):
        value = "x" * 4162
        self.assertEqual(bounded_text(value, 4162), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4161)

    def test_boundary_04163(self):
        value = "x" * 4163
        self.assertEqual(bounded_text(value, 4163), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4162)

    def test_boundary_04164(self):
        value = "x" * 4164
        self.assertEqual(bounded_text(value, 4164), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4163)

    def test_boundary_04165(self):
        value = "x" * 4165
        self.assertEqual(bounded_text(value, 4165), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4164)

    def test_boundary_04166(self):
        value = "x" * 4166
        self.assertEqual(bounded_text(value, 4166), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4165)

    def test_boundary_04167(self):
        value = "x" * 4167
        self.assertEqual(bounded_text(value, 4167), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4166)

    def test_boundary_04168(self):
        value = "x" * 4168
        self.assertEqual(bounded_text(value, 4168), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4167)

    def test_boundary_04169(self):
        value = "x" * 4169
        self.assertEqual(bounded_text(value, 4169), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4168)

    def test_boundary_04170(self):
        value = "x" * 4170
        self.assertEqual(bounded_text(value, 4170), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4169)

    def test_boundary_04171(self):
        value = "x" * 4171
        self.assertEqual(bounded_text(value, 4171), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4170)

    def test_boundary_04172(self):
        value = "x" * 4172
        self.assertEqual(bounded_text(value, 4172), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4171)

    def test_boundary_04173(self):
        value = "x" * 4173
        self.assertEqual(bounded_text(value, 4173), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4172)

    def test_boundary_04174(self):
        value = "x" * 4174
        self.assertEqual(bounded_text(value, 4174), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4173)

    def test_boundary_04175(self):
        value = "x" * 4175
        self.assertEqual(bounded_text(value, 4175), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4174)

    def test_boundary_04176(self):
        value = "x" * 4176
        self.assertEqual(bounded_text(value, 4176), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4175)

    def test_boundary_04177(self):
        value = "x" * 4177
        self.assertEqual(bounded_text(value, 4177), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4176)

    def test_boundary_04178(self):
        value = "x" * 4178
        self.assertEqual(bounded_text(value, 4178), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4177)

    def test_boundary_04179(self):
        value = "x" * 4179
        self.assertEqual(bounded_text(value, 4179), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4178)

    def test_boundary_04180(self):
        value = "x" * 4180
        self.assertEqual(bounded_text(value, 4180), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4179)

    def test_boundary_04181(self):
        value = "x" * 4181
        self.assertEqual(bounded_text(value, 4181), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4180)

    def test_boundary_04182(self):
        value = "x" * 4182
        self.assertEqual(bounded_text(value, 4182), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4181)

    def test_boundary_04183(self):
        value = "x" * 4183
        self.assertEqual(bounded_text(value, 4183), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4182)

    def test_boundary_04184(self):
        value = "x" * 4184
        self.assertEqual(bounded_text(value, 4184), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4183)

    def test_boundary_04185(self):
        value = "x" * 4185
        self.assertEqual(bounded_text(value, 4185), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4184)

    def test_boundary_04186(self):
        value = "x" * 4186
        self.assertEqual(bounded_text(value, 4186), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4185)

    def test_boundary_04187(self):
        value = "x" * 4187
        self.assertEqual(bounded_text(value, 4187), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4186)

    def test_boundary_04188(self):
        value = "x" * 4188
        self.assertEqual(bounded_text(value, 4188), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4187)

    def test_boundary_04189(self):
        value = "x" * 4189
        self.assertEqual(bounded_text(value, 4189), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4188)

    def test_boundary_04190(self):
        value = "x" * 4190
        self.assertEqual(bounded_text(value, 4190), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4189)

    def test_boundary_04191(self):
        value = "x" * 4191
        self.assertEqual(bounded_text(value, 4191), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4190)

    def test_boundary_04192(self):
        value = "x" * 4192
        self.assertEqual(bounded_text(value, 4192), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4191)

    def test_boundary_04193(self):
        value = "x" * 4193
        self.assertEqual(bounded_text(value, 4193), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4192)

    def test_boundary_04194(self):
        value = "x" * 4194
        self.assertEqual(bounded_text(value, 4194), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4193)

    def test_boundary_04195(self):
        value = "x" * 4195
        self.assertEqual(bounded_text(value, 4195), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4194)

    def test_boundary_04196(self):
        value = "x" * 4196
        self.assertEqual(bounded_text(value, 4196), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4195)

    def test_boundary_04197(self):
        value = "x" * 4197
        self.assertEqual(bounded_text(value, 4197), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4196)

    def test_boundary_04198(self):
        value = "x" * 4198
        self.assertEqual(bounded_text(value, 4198), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4197)

    def test_boundary_04199(self):
        value = "x" * 4199
        self.assertEqual(bounded_text(value, 4199), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4198)

    def test_boundary_04200(self):
        value = "x" * 4200
        self.assertEqual(bounded_text(value, 4200), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4199)

    def test_boundary_04201(self):
        value = "x" * 4201
        self.assertEqual(bounded_text(value, 4201), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4200)

    def test_boundary_04202(self):
        value = "x" * 4202
        self.assertEqual(bounded_text(value, 4202), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4201)

    def test_boundary_04203(self):
        value = "x" * 4203
        self.assertEqual(bounded_text(value, 4203), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4202)

    def test_boundary_04204(self):
        value = "x" * 4204
        self.assertEqual(bounded_text(value, 4204), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4203)

    def test_boundary_04205(self):
        value = "x" * 4205
        self.assertEqual(bounded_text(value, 4205), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4204)

    def test_boundary_04206(self):
        value = "x" * 4206
        self.assertEqual(bounded_text(value, 4206), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4205)

    def test_boundary_04207(self):
        value = "x" * 4207
        self.assertEqual(bounded_text(value, 4207), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4206)

    def test_boundary_04208(self):
        value = "x" * 4208
        self.assertEqual(bounded_text(value, 4208), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4207)

    def test_boundary_04209(self):
        value = "x" * 4209
        self.assertEqual(bounded_text(value, 4209), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4208)

    def test_boundary_04210(self):
        value = "x" * 4210
        self.assertEqual(bounded_text(value, 4210), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4209)

    def test_boundary_04211(self):
        value = "x" * 4211
        self.assertEqual(bounded_text(value, 4211), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4210)

    def test_boundary_04212(self):
        value = "x" * 4212
        self.assertEqual(bounded_text(value, 4212), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4211)

    def test_boundary_04213(self):
        value = "x" * 4213
        self.assertEqual(bounded_text(value, 4213), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4212)

    def test_boundary_04214(self):
        value = "x" * 4214
        self.assertEqual(bounded_text(value, 4214), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4213)

    def test_boundary_04215(self):
        value = "x" * 4215
        self.assertEqual(bounded_text(value, 4215), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4214)

    def test_boundary_04216(self):
        value = "x" * 4216
        self.assertEqual(bounded_text(value, 4216), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4215)

    def test_boundary_04217(self):
        value = "x" * 4217
        self.assertEqual(bounded_text(value, 4217), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4216)

    def test_boundary_04218(self):
        value = "x" * 4218
        self.assertEqual(bounded_text(value, 4218), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4217)

    def test_boundary_04219(self):
        value = "x" * 4219
        self.assertEqual(bounded_text(value, 4219), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4218)

    def test_boundary_04220(self):
        value = "x" * 4220
        self.assertEqual(bounded_text(value, 4220), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4219)

    def test_boundary_04221(self):
        value = "x" * 4221
        self.assertEqual(bounded_text(value, 4221), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4220)

    def test_boundary_04222(self):
        value = "x" * 4222
        self.assertEqual(bounded_text(value, 4222), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4221)

    def test_boundary_04223(self):
        value = "x" * 4223
        self.assertEqual(bounded_text(value, 4223), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4222)

    def test_boundary_04224(self):
        value = "x" * 4224
        self.assertEqual(bounded_text(value, 4224), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4223)

    def test_boundary_04225(self):
        value = "x" * 4225
        self.assertEqual(bounded_text(value, 4225), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4224)

    def test_boundary_04226(self):
        value = "x" * 4226
        self.assertEqual(bounded_text(value, 4226), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4225)

    def test_boundary_04227(self):
        value = "x" * 4227
        self.assertEqual(bounded_text(value, 4227), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4226)

    def test_boundary_04228(self):
        value = "x" * 4228
        self.assertEqual(bounded_text(value, 4228), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4227)

    def test_boundary_04229(self):
        value = "x" * 4229
        self.assertEqual(bounded_text(value, 4229), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4228)

    def test_boundary_04230(self):
        value = "x" * 4230
        self.assertEqual(bounded_text(value, 4230), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4229)

    def test_boundary_04231(self):
        value = "x" * 4231
        self.assertEqual(bounded_text(value, 4231), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4230)

    def test_boundary_04232(self):
        value = "x" * 4232
        self.assertEqual(bounded_text(value, 4232), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4231)

    def test_boundary_04233(self):
        value = "x" * 4233
        self.assertEqual(bounded_text(value, 4233), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4232)

    def test_boundary_04234(self):
        value = "x" * 4234
        self.assertEqual(bounded_text(value, 4234), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4233)

    def test_boundary_04235(self):
        value = "x" * 4235
        self.assertEqual(bounded_text(value, 4235), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4234)

    def test_boundary_04236(self):
        value = "x" * 4236
        self.assertEqual(bounded_text(value, 4236), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4235)

    def test_boundary_04237(self):
        value = "x" * 4237
        self.assertEqual(bounded_text(value, 4237), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4236)

    def test_boundary_04238(self):
        value = "x" * 4238
        self.assertEqual(bounded_text(value, 4238), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4237)

    def test_boundary_04239(self):
        value = "x" * 4239
        self.assertEqual(bounded_text(value, 4239), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4238)

    def test_boundary_04240(self):
        value = "x" * 4240
        self.assertEqual(bounded_text(value, 4240), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4239)

    def test_boundary_04241(self):
        value = "x" * 4241
        self.assertEqual(bounded_text(value, 4241), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4240)

    def test_boundary_04242(self):
        value = "x" * 4242
        self.assertEqual(bounded_text(value, 4242), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4241)

    def test_boundary_04243(self):
        value = "x" * 4243
        self.assertEqual(bounded_text(value, 4243), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4242)

    def test_boundary_04244(self):
        value = "x" * 4244
        self.assertEqual(bounded_text(value, 4244), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4243)

    def test_boundary_04245(self):
        value = "x" * 4245
        self.assertEqual(bounded_text(value, 4245), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4244)

    def test_boundary_04246(self):
        value = "x" * 4246
        self.assertEqual(bounded_text(value, 4246), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4245)

    def test_boundary_04247(self):
        value = "x" * 4247
        self.assertEqual(bounded_text(value, 4247), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4246)

    def test_boundary_04248(self):
        value = "x" * 4248
        self.assertEqual(bounded_text(value, 4248), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4247)

    def test_boundary_04249(self):
        value = "x" * 4249
        self.assertEqual(bounded_text(value, 4249), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4248)

    def test_boundary_04250(self):
        value = "x" * 4250
        self.assertEqual(bounded_text(value, 4250), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4249)

    def test_boundary_04251(self):
        value = "x" * 4251
        self.assertEqual(bounded_text(value, 4251), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4250)

    def test_boundary_04252(self):
        value = "x" * 4252
        self.assertEqual(bounded_text(value, 4252), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4251)

    def test_boundary_04253(self):
        value = "x" * 4253
        self.assertEqual(bounded_text(value, 4253), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4252)

    def test_boundary_04254(self):
        value = "x" * 4254
        self.assertEqual(bounded_text(value, 4254), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4253)

    def test_boundary_04255(self):
        value = "x" * 4255
        self.assertEqual(bounded_text(value, 4255), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4254)

    def test_boundary_04256(self):
        value = "x" * 4256
        self.assertEqual(bounded_text(value, 4256), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4255)

    def test_boundary_04257(self):
        value = "x" * 4257
        self.assertEqual(bounded_text(value, 4257), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4256)

    def test_boundary_04258(self):
        value = "x" * 4258
        self.assertEqual(bounded_text(value, 4258), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4257)

    def test_boundary_04259(self):
        value = "x" * 4259
        self.assertEqual(bounded_text(value, 4259), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4258)

    def test_boundary_04260(self):
        value = "x" * 4260
        self.assertEqual(bounded_text(value, 4260), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4259)

    def test_boundary_04261(self):
        value = "x" * 4261
        self.assertEqual(bounded_text(value, 4261), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4260)

    def test_boundary_04262(self):
        value = "x" * 4262
        self.assertEqual(bounded_text(value, 4262), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4261)

    def test_boundary_04263(self):
        value = "x" * 4263
        self.assertEqual(bounded_text(value, 4263), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4262)

    def test_boundary_04264(self):
        value = "x" * 4264
        self.assertEqual(bounded_text(value, 4264), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4263)

    def test_boundary_04265(self):
        value = "x" * 4265
        self.assertEqual(bounded_text(value, 4265), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4264)

    def test_boundary_04266(self):
        value = "x" * 4266
        self.assertEqual(bounded_text(value, 4266), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4265)

    def test_boundary_04267(self):
        value = "x" * 4267
        self.assertEqual(bounded_text(value, 4267), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4266)

    def test_boundary_04268(self):
        value = "x" * 4268
        self.assertEqual(bounded_text(value, 4268), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4267)

    def test_boundary_04269(self):
        value = "x" * 4269
        self.assertEqual(bounded_text(value, 4269), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4268)

    def test_boundary_04270(self):
        value = "x" * 4270
        self.assertEqual(bounded_text(value, 4270), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4269)

    def test_boundary_04271(self):
        value = "x" * 4271
        self.assertEqual(bounded_text(value, 4271), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4270)

    def test_boundary_04272(self):
        value = "x" * 4272
        self.assertEqual(bounded_text(value, 4272), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4271)

    def test_boundary_04273(self):
        value = "x" * 4273
        self.assertEqual(bounded_text(value, 4273), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4272)

    def test_boundary_04274(self):
        value = "x" * 4274
        self.assertEqual(bounded_text(value, 4274), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4273)

    def test_boundary_04275(self):
        value = "x" * 4275
        self.assertEqual(bounded_text(value, 4275), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4274)

    def test_boundary_04276(self):
        value = "x" * 4276
        self.assertEqual(bounded_text(value, 4276), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4275)

    def test_boundary_04277(self):
        value = "x" * 4277
        self.assertEqual(bounded_text(value, 4277), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4276)

    def test_boundary_04278(self):
        value = "x" * 4278
        self.assertEqual(bounded_text(value, 4278), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4277)

    def test_boundary_04279(self):
        value = "x" * 4279
        self.assertEqual(bounded_text(value, 4279), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4278)

    def test_boundary_04280(self):
        value = "x" * 4280
        self.assertEqual(bounded_text(value, 4280), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4279)

    def test_boundary_04281(self):
        value = "x" * 4281
        self.assertEqual(bounded_text(value, 4281), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4280)

    def test_boundary_04282(self):
        value = "x" * 4282
        self.assertEqual(bounded_text(value, 4282), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4281)

    def test_boundary_04283(self):
        value = "x" * 4283
        self.assertEqual(bounded_text(value, 4283), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4282)

    def test_boundary_04284(self):
        value = "x" * 4284
        self.assertEqual(bounded_text(value, 4284), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4283)

    def test_boundary_04285(self):
        value = "x" * 4285
        self.assertEqual(bounded_text(value, 4285), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4284)

    def test_boundary_04286(self):
        value = "x" * 4286
        self.assertEqual(bounded_text(value, 4286), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4285)

    def test_boundary_04287(self):
        value = "x" * 4287
        self.assertEqual(bounded_text(value, 4287), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4286)

    def test_boundary_04288(self):
        value = "x" * 4288
        self.assertEqual(bounded_text(value, 4288), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4287)

    def test_boundary_04289(self):
        value = "x" * 4289
        self.assertEqual(bounded_text(value, 4289), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4288)

    def test_boundary_04290(self):
        value = "x" * 4290
        self.assertEqual(bounded_text(value, 4290), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4289)

    def test_boundary_04291(self):
        value = "x" * 4291
        self.assertEqual(bounded_text(value, 4291), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4290)

    def test_boundary_04292(self):
        value = "x" * 4292
        self.assertEqual(bounded_text(value, 4292), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4291)

    def test_boundary_04293(self):
        value = "x" * 4293
        self.assertEqual(bounded_text(value, 4293), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4292)

    def test_boundary_04294(self):
        value = "x" * 4294
        self.assertEqual(bounded_text(value, 4294), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4293)

    def test_boundary_04295(self):
        value = "x" * 4295
        self.assertEqual(bounded_text(value, 4295), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4294)

    def test_boundary_04296(self):
        value = "x" * 4296
        self.assertEqual(bounded_text(value, 4296), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4295)

    def test_boundary_04297(self):
        value = "x" * 4297
        self.assertEqual(bounded_text(value, 4297), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4296)

    def test_boundary_04298(self):
        value = "x" * 4298
        self.assertEqual(bounded_text(value, 4298), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4297)

    def test_boundary_04299(self):
        value = "x" * 4299
        self.assertEqual(bounded_text(value, 4299), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4298)

    def test_boundary_04300(self):
        value = "x" * 4300
        self.assertEqual(bounded_text(value, 4300), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4299)

    def test_boundary_04301(self):
        value = "x" * 4301
        self.assertEqual(bounded_text(value, 4301), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4300)

    def test_boundary_04302(self):
        value = "x" * 4302
        self.assertEqual(bounded_text(value, 4302), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4301)

    def test_boundary_04303(self):
        value = "x" * 4303
        self.assertEqual(bounded_text(value, 4303), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4302)

    def test_boundary_04304(self):
        value = "x" * 4304
        self.assertEqual(bounded_text(value, 4304), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4303)

    def test_boundary_04305(self):
        value = "x" * 4305
        self.assertEqual(bounded_text(value, 4305), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4304)

    def test_boundary_04306(self):
        value = "x" * 4306
        self.assertEqual(bounded_text(value, 4306), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4305)

    def test_boundary_04307(self):
        value = "x" * 4307
        self.assertEqual(bounded_text(value, 4307), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4306)

    def test_boundary_04308(self):
        value = "x" * 4308
        self.assertEqual(bounded_text(value, 4308), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4307)

    def test_boundary_04309(self):
        value = "x" * 4309
        self.assertEqual(bounded_text(value, 4309), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4308)

    def test_boundary_04310(self):
        value = "x" * 4310
        self.assertEqual(bounded_text(value, 4310), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4309)

    def test_boundary_04311(self):
        value = "x" * 4311
        self.assertEqual(bounded_text(value, 4311), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4310)

    def test_boundary_04312(self):
        value = "x" * 4312
        self.assertEqual(bounded_text(value, 4312), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4311)

    def test_boundary_04313(self):
        value = "x" * 4313
        self.assertEqual(bounded_text(value, 4313), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4312)

    def test_boundary_04314(self):
        value = "x" * 4314
        self.assertEqual(bounded_text(value, 4314), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4313)

    def test_boundary_04315(self):
        value = "x" * 4315
        self.assertEqual(bounded_text(value, 4315), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4314)

    def test_boundary_04316(self):
        value = "x" * 4316
        self.assertEqual(bounded_text(value, 4316), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4315)

    def test_boundary_04317(self):
        value = "x" * 4317
        self.assertEqual(bounded_text(value, 4317), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4316)

    def test_boundary_04318(self):
        value = "x" * 4318
        self.assertEqual(bounded_text(value, 4318), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4317)

    def test_boundary_04319(self):
        value = "x" * 4319
        self.assertEqual(bounded_text(value, 4319), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4318)

    def test_boundary_04320(self):
        value = "x" * 4320
        self.assertEqual(bounded_text(value, 4320), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4319)

    def test_boundary_04321(self):
        value = "x" * 4321
        self.assertEqual(bounded_text(value, 4321), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4320)

    def test_boundary_04322(self):
        value = "x" * 4322
        self.assertEqual(bounded_text(value, 4322), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4321)

    def test_boundary_04323(self):
        value = "x" * 4323
        self.assertEqual(bounded_text(value, 4323), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4322)

    def test_boundary_04324(self):
        value = "x" * 4324
        self.assertEqual(bounded_text(value, 4324), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4323)

    def test_boundary_04325(self):
        value = "x" * 4325
        self.assertEqual(bounded_text(value, 4325), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4324)

    def test_boundary_04326(self):
        value = "x" * 4326
        self.assertEqual(bounded_text(value, 4326), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4325)

    def test_boundary_04327(self):
        value = "x" * 4327
        self.assertEqual(bounded_text(value, 4327), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4326)

    def test_boundary_04328(self):
        value = "x" * 4328
        self.assertEqual(bounded_text(value, 4328), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4327)

    def test_boundary_04329(self):
        value = "x" * 4329
        self.assertEqual(bounded_text(value, 4329), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4328)

    def test_boundary_04330(self):
        value = "x" * 4330
        self.assertEqual(bounded_text(value, 4330), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4329)

    def test_boundary_04331(self):
        value = "x" * 4331
        self.assertEqual(bounded_text(value, 4331), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4330)

    def test_boundary_04332(self):
        value = "x" * 4332
        self.assertEqual(bounded_text(value, 4332), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4331)

    def test_boundary_04333(self):
        value = "x" * 4333
        self.assertEqual(bounded_text(value, 4333), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4332)

    def test_boundary_04334(self):
        value = "x" * 4334
        self.assertEqual(bounded_text(value, 4334), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4333)

    def test_boundary_04335(self):
        value = "x" * 4335
        self.assertEqual(bounded_text(value, 4335), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4334)

    def test_boundary_04336(self):
        value = "x" * 4336
        self.assertEqual(bounded_text(value, 4336), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4335)

    def test_boundary_04337(self):
        value = "x" * 4337
        self.assertEqual(bounded_text(value, 4337), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4336)

    def test_boundary_04338(self):
        value = "x" * 4338
        self.assertEqual(bounded_text(value, 4338), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4337)

    def test_boundary_04339(self):
        value = "x" * 4339
        self.assertEqual(bounded_text(value, 4339), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4338)

    def test_boundary_04340(self):
        value = "x" * 4340
        self.assertEqual(bounded_text(value, 4340), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4339)

    def test_boundary_04341(self):
        value = "x" * 4341
        self.assertEqual(bounded_text(value, 4341), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4340)

    def test_boundary_04342(self):
        value = "x" * 4342
        self.assertEqual(bounded_text(value, 4342), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4341)

    def test_boundary_04343(self):
        value = "x" * 4343
        self.assertEqual(bounded_text(value, 4343), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4342)

    def test_boundary_04344(self):
        value = "x" * 4344
        self.assertEqual(bounded_text(value, 4344), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4343)

    def test_boundary_04345(self):
        value = "x" * 4345
        self.assertEqual(bounded_text(value, 4345), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4344)

    def test_boundary_04346(self):
        value = "x" * 4346
        self.assertEqual(bounded_text(value, 4346), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4345)

    def test_boundary_04347(self):
        value = "x" * 4347
        self.assertEqual(bounded_text(value, 4347), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4346)

    def test_boundary_04348(self):
        value = "x" * 4348
        self.assertEqual(bounded_text(value, 4348), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4347)

    def test_boundary_04349(self):
        value = "x" * 4349
        self.assertEqual(bounded_text(value, 4349), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4348)

    def test_boundary_04350(self):
        value = "x" * 4350
        self.assertEqual(bounded_text(value, 4350), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4349)

    def test_boundary_04351(self):
        value = "x" * 4351
        self.assertEqual(bounded_text(value, 4351), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4350)

    def test_boundary_04352(self):
        value = "x" * 4352
        self.assertEqual(bounded_text(value, 4352), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4351)

    def test_boundary_04353(self):
        value = "x" * 4353
        self.assertEqual(bounded_text(value, 4353), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4352)

    def test_boundary_04354(self):
        value = "x" * 4354
        self.assertEqual(bounded_text(value, 4354), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4353)

    def test_boundary_04355(self):
        value = "x" * 4355
        self.assertEqual(bounded_text(value, 4355), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4354)

    def test_boundary_04356(self):
        value = "x" * 4356
        self.assertEqual(bounded_text(value, 4356), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4355)

    def test_boundary_04357(self):
        value = "x" * 4357
        self.assertEqual(bounded_text(value, 4357), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4356)

    def test_boundary_04358(self):
        value = "x" * 4358
        self.assertEqual(bounded_text(value, 4358), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4357)

    def test_boundary_04359(self):
        value = "x" * 4359
        self.assertEqual(bounded_text(value, 4359), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4358)

    def test_boundary_04360(self):
        value = "x" * 4360
        self.assertEqual(bounded_text(value, 4360), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4359)

    def test_boundary_04361(self):
        value = "x" * 4361
        self.assertEqual(bounded_text(value, 4361), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4360)

    def test_boundary_04362(self):
        value = "x" * 4362
        self.assertEqual(bounded_text(value, 4362), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4361)

    def test_boundary_04363(self):
        value = "x" * 4363
        self.assertEqual(bounded_text(value, 4363), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4362)

    def test_boundary_04364(self):
        value = "x" * 4364
        self.assertEqual(bounded_text(value, 4364), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4363)

    def test_boundary_04365(self):
        value = "x" * 4365
        self.assertEqual(bounded_text(value, 4365), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4364)

    def test_boundary_04366(self):
        value = "x" * 4366
        self.assertEqual(bounded_text(value, 4366), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4365)

    def test_boundary_04367(self):
        value = "x" * 4367
        self.assertEqual(bounded_text(value, 4367), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4366)

    def test_boundary_04368(self):
        value = "x" * 4368
        self.assertEqual(bounded_text(value, 4368), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4367)

    def test_boundary_04369(self):
        value = "x" * 4369
        self.assertEqual(bounded_text(value, 4369), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4368)

    def test_boundary_04370(self):
        value = "x" * 4370
        self.assertEqual(bounded_text(value, 4370), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4369)

    def test_boundary_04371(self):
        value = "x" * 4371
        self.assertEqual(bounded_text(value, 4371), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4370)

    def test_boundary_04372(self):
        value = "x" * 4372
        self.assertEqual(bounded_text(value, 4372), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4371)

    def test_boundary_04373(self):
        value = "x" * 4373
        self.assertEqual(bounded_text(value, 4373), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4372)

    def test_boundary_04374(self):
        value = "x" * 4374
        self.assertEqual(bounded_text(value, 4374), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4373)

    def test_boundary_04375(self):
        value = "x" * 4375
        self.assertEqual(bounded_text(value, 4375), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4374)

    def test_boundary_04376(self):
        value = "x" * 4376
        self.assertEqual(bounded_text(value, 4376), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4375)

    def test_boundary_04377(self):
        value = "x" * 4377
        self.assertEqual(bounded_text(value, 4377), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4376)

    def test_boundary_04378(self):
        value = "x" * 4378
        self.assertEqual(bounded_text(value, 4378), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4377)

    def test_boundary_04379(self):
        value = "x" * 4379
        self.assertEqual(bounded_text(value, 4379), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4378)

    def test_boundary_04380(self):
        value = "x" * 4380
        self.assertEqual(bounded_text(value, 4380), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4379)

    def test_boundary_04381(self):
        value = "x" * 4381
        self.assertEqual(bounded_text(value, 4381), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4380)

    def test_boundary_04382(self):
        value = "x" * 4382
        self.assertEqual(bounded_text(value, 4382), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4381)

    def test_boundary_04383(self):
        value = "x" * 4383
        self.assertEqual(bounded_text(value, 4383), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4382)

    def test_boundary_04384(self):
        value = "x" * 4384
        self.assertEqual(bounded_text(value, 4384), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4383)

    def test_boundary_04385(self):
        value = "x" * 4385
        self.assertEqual(bounded_text(value, 4385), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4384)

    def test_boundary_04386(self):
        value = "x" * 4386
        self.assertEqual(bounded_text(value, 4386), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4385)

    def test_boundary_04387(self):
        value = "x" * 4387
        self.assertEqual(bounded_text(value, 4387), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4386)

    def test_boundary_04388(self):
        value = "x" * 4388
        self.assertEqual(bounded_text(value, 4388), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4387)

    def test_boundary_04389(self):
        value = "x" * 4389
        self.assertEqual(bounded_text(value, 4389), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4388)

    def test_boundary_04390(self):
        value = "x" * 4390
        self.assertEqual(bounded_text(value, 4390), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4389)

    def test_boundary_04391(self):
        value = "x" * 4391
        self.assertEqual(bounded_text(value, 4391), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4390)

    def test_boundary_04392(self):
        value = "x" * 4392
        self.assertEqual(bounded_text(value, 4392), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4391)

    def test_boundary_04393(self):
        value = "x" * 4393
        self.assertEqual(bounded_text(value, 4393), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4392)

    def test_boundary_04394(self):
        value = "x" * 4394
        self.assertEqual(bounded_text(value, 4394), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4393)

    def test_boundary_04395(self):
        value = "x" * 4395
        self.assertEqual(bounded_text(value, 4395), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4394)

    def test_boundary_04396(self):
        value = "x" * 4396
        self.assertEqual(bounded_text(value, 4396), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4395)

    def test_boundary_04397(self):
        value = "x" * 4397
        self.assertEqual(bounded_text(value, 4397), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4396)

    def test_boundary_04398(self):
        value = "x" * 4398
        self.assertEqual(bounded_text(value, 4398), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4397)

    def test_boundary_04399(self):
        value = "x" * 4399
        self.assertEqual(bounded_text(value, 4399), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4398)

    def test_boundary_04400(self):
        value = "x" * 4400
        self.assertEqual(bounded_text(value, 4400), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4399)

