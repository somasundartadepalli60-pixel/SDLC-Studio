"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_08801(self):
        value = "x" * 8801
        self.assertEqual(bounded_text(value, 8801), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8800)

    def test_boundary_08802(self):
        value = "x" * 8802
        self.assertEqual(bounded_text(value, 8802), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8801)

    def test_boundary_08803(self):
        value = "x" * 8803
        self.assertEqual(bounded_text(value, 8803), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8802)

    def test_boundary_08804(self):
        value = "x" * 8804
        self.assertEqual(bounded_text(value, 8804), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8803)

    def test_boundary_08805(self):
        value = "x" * 8805
        self.assertEqual(bounded_text(value, 8805), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8804)

    def test_boundary_08806(self):
        value = "x" * 8806
        self.assertEqual(bounded_text(value, 8806), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8805)

    def test_boundary_08807(self):
        value = "x" * 8807
        self.assertEqual(bounded_text(value, 8807), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8806)

    def test_boundary_08808(self):
        value = "x" * 8808
        self.assertEqual(bounded_text(value, 8808), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8807)

    def test_boundary_08809(self):
        value = "x" * 8809
        self.assertEqual(bounded_text(value, 8809), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8808)

    def test_boundary_08810(self):
        value = "x" * 8810
        self.assertEqual(bounded_text(value, 8810), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8809)

    def test_boundary_08811(self):
        value = "x" * 8811
        self.assertEqual(bounded_text(value, 8811), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8810)

    def test_boundary_08812(self):
        value = "x" * 8812
        self.assertEqual(bounded_text(value, 8812), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8811)

    def test_boundary_08813(self):
        value = "x" * 8813
        self.assertEqual(bounded_text(value, 8813), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8812)

    def test_boundary_08814(self):
        value = "x" * 8814
        self.assertEqual(bounded_text(value, 8814), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8813)

    def test_boundary_08815(self):
        value = "x" * 8815
        self.assertEqual(bounded_text(value, 8815), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8814)

    def test_boundary_08816(self):
        value = "x" * 8816
        self.assertEqual(bounded_text(value, 8816), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8815)

    def test_boundary_08817(self):
        value = "x" * 8817
        self.assertEqual(bounded_text(value, 8817), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8816)

    def test_boundary_08818(self):
        value = "x" * 8818
        self.assertEqual(bounded_text(value, 8818), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8817)

    def test_boundary_08819(self):
        value = "x" * 8819
        self.assertEqual(bounded_text(value, 8819), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8818)

    def test_boundary_08820(self):
        value = "x" * 8820
        self.assertEqual(bounded_text(value, 8820), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8819)

    def test_boundary_08821(self):
        value = "x" * 8821
        self.assertEqual(bounded_text(value, 8821), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8820)

    def test_boundary_08822(self):
        value = "x" * 8822
        self.assertEqual(bounded_text(value, 8822), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8821)

    def test_boundary_08823(self):
        value = "x" * 8823
        self.assertEqual(bounded_text(value, 8823), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8822)

    def test_boundary_08824(self):
        value = "x" * 8824
        self.assertEqual(bounded_text(value, 8824), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8823)

    def test_boundary_08825(self):
        value = "x" * 8825
        self.assertEqual(bounded_text(value, 8825), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8824)

    def test_boundary_08826(self):
        value = "x" * 8826
        self.assertEqual(bounded_text(value, 8826), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8825)

    def test_boundary_08827(self):
        value = "x" * 8827
        self.assertEqual(bounded_text(value, 8827), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8826)

    def test_boundary_08828(self):
        value = "x" * 8828
        self.assertEqual(bounded_text(value, 8828), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8827)

    def test_boundary_08829(self):
        value = "x" * 8829
        self.assertEqual(bounded_text(value, 8829), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8828)

    def test_boundary_08830(self):
        value = "x" * 8830
        self.assertEqual(bounded_text(value, 8830), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8829)

    def test_boundary_08831(self):
        value = "x" * 8831
        self.assertEqual(bounded_text(value, 8831), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8830)

    def test_boundary_08832(self):
        value = "x" * 8832
        self.assertEqual(bounded_text(value, 8832), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8831)

    def test_boundary_08833(self):
        value = "x" * 8833
        self.assertEqual(bounded_text(value, 8833), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8832)

    def test_boundary_08834(self):
        value = "x" * 8834
        self.assertEqual(bounded_text(value, 8834), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8833)

    def test_boundary_08835(self):
        value = "x" * 8835
        self.assertEqual(bounded_text(value, 8835), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8834)

    def test_boundary_08836(self):
        value = "x" * 8836
        self.assertEqual(bounded_text(value, 8836), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8835)

    def test_boundary_08837(self):
        value = "x" * 8837
        self.assertEqual(bounded_text(value, 8837), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8836)

    def test_boundary_08838(self):
        value = "x" * 8838
        self.assertEqual(bounded_text(value, 8838), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8837)

    def test_boundary_08839(self):
        value = "x" * 8839
        self.assertEqual(bounded_text(value, 8839), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8838)

    def test_boundary_08840(self):
        value = "x" * 8840
        self.assertEqual(bounded_text(value, 8840), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8839)

    def test_boundary_08841(self):
        value = "x" * 8841
        self.assertEqual(bounded_text(value, 8841), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8840)

    def test_boundary_08842(self):
        value = "x" * 8842
        self.assertEqual(bounded_text(value, 8842), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8841)

    def test_boundary_08843(self):
        value = "x" * 8843
        self.assertEqual(bounded_text(value, 8843), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8842)

    def test_boundary_08844(self):
        value = "x" * 8844
        self.assertEqual(bounded_text(value, 8844), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8843)

    def test_boundary_08845(self):
        value = "x" * 8845
        self.assertEqual(bounded_text(value, 8845), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8844)

    def test_boundary_08846(self):
        value = "x" * 8846
        self.assertEqual(bounded_text(value, 8846), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8845)

    def test_boundary_08847(self):
        value = "x" * 8847
        self.assertEqual(bounded_text(value, 8847), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8846)

    def test_boundary_08848(self):
        value = "x" * 8848
        self.assertEqual(bounded_text(value, 8848), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8847)

    def test_boundary_08849(self):
        value = "x" * 8849
        self.assertEqual(bounded_text(value, 8849), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8848)

    def test_boundary_08850(self):
        value = "x" * 8850
        self.assertEqual(bounded_text(value, 8850), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8849)

    def test_boundary_08851(self):
        value = "x" * 8851
        self.assertEqual(bounded_text(value, 8851), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8850)

    def test_boundary_08852(self):
        value = "x" * 8852
        self.assertEqual(bounded_text(value, 8852), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8851)

    def test_boundary_08853(self):
        value = "x" * 8853
        self.assertEqual(bounded_text(value, 8853), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8852)

    def test_boundary_08854(self):
        value = "x" * 8854
        self.assertEqual(bounded_text(value, 8854), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8853)

    def test_boundary_08855(self):
        value = "x" * 8855
        self.assertEqual(bounded_text(value, 8855), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8854)

    def test_boundary_08856(self):
        value = "x" * 8856
        self.assertEqual(bounded_text(value, 8856), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8855)

    def test_boundary_08857(self):
        value = "x" * 8857
        self.assertEqual(bounded_text(value, 8857), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8856)

    def test_boundary_08858(self):
        value = "x" * 8858
        self.assertEqual(bounded_text(value, 8858), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8857)

    def test_boundary_08859(self):
        value = "x" * 8859
        self.assertEqual(bounded_text(value, 8859), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8858)

    def test_boundary_08860(self):
        value = "x" * 8860
        self.assertEqual(bounded_text(value, 8860), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8859)

    def test_boundary_08861(self):
        value = "x" * 8861
        self.assertEqual(bounded_text(value, 8861), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8860)

    def test_boundary_08862(self):
        value = "x" * 8862
        self.assertEqual(bounded_text(value, 8862), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8861)

    def test_boundary_08863(self):
        value = "x" * 8863
        self.assertEqual(bounded_text(value, 8863), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8862)

    def test_boundary_08864(self):
        value = "x" * 8864
        self.assertEqual(bounded_text(value, 8864), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8863)

    def test_boundary_08865(self):
        value = "x" * 8865
        self.assertEqual(bounded_text(value, 8865), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8864)

    def test_boundary_08866(self):
        value = "x" * 8866
        self.assertEqual(bounded_text(value, 8866), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8865)

    def test_boundary_08867(self):
        value = "x" * 8867
        self.assertEqual(bounded_text(value, 8867), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8866)

    def test_boundary_08868(self):
        value = "x" * 8868
        self.assertEqual(bounded_text(value, 8868), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8867)

    def test_boundary_08869(self):
        value = "x" * 8869
        self.assertEqual(bounded_text(value, 8869), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8868)

    def test_boundary_08870(self):
        value = "x" * 8870
        self.assertEqual(bounded_text(value, 8870), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8869)

    def test_boundary_08871(self):
        value = "x" * 8871
        self.assertEqual(bounded_text(value, 8871), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8870)

    def test_boundary_08872(self):
        value = "x" * 8872
        self.assertEqual(bounded_text(value, 8872), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8871)

    def test_boundary_08873(self):
        value = "x" * 8873
        self.assertEqual(bounded_text(value, 8873), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8872)

    def test_boundary_08874(self):
        value = "x" * 8874
        self.assertEqual(bounded_text(value, 8874), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8873)

    def test_boundary_08875(self):
        value = "x" * 8875
        self.assertEqual(bounded_text(value, 8875), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8874)

    def test_boundary_08876(self):
        value = "x" * 8876
        self.assertEqual(bounded_text(value, 8876), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8875)

    def test_boundary_08877(self):
        value = "x" * 8877
        self.assertEqual(bounded_text(value, 8877), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8876)

    def test_boundary_08878(self):
        value = "x" * 8878
        self.assertEqual(bounded_text(value, 8878), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8877)

    def test_boundary_08879(self):
        value = "x" * 8879
        self.assertEqual(bounded_text(value, 8879), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8878)

    def test_boundary_08880(self):
        value = "x" * 8880
        self.assertEqual(bounded_text(value, 8880), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8879)

    def test_boundary_08881(self):
        value = "x" * 8881
        self.assertEqual(bounded_text(value, 8881), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8880)

    def test_boundary_08882(self):
        value = "x" * 8882
        self.assertEqual(bounded_text(value, 8882), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8881)

    def test_boundary_08883(self):
        value = "x" * 8883
        self.assertEqual(bounded_text(value, 8883), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8882)

    def test_boundary_08884(self):
        value = "x" * 8884
        self.assertEqual(bounded_text(value, 8884), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8883)

    def test_boundary_08885(self):
        value = "x" * 8885
        self.assertEqual(bounded_text(value, 8885), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8884)

    def test_boundary_08886(self):
        value = "x" * 8886
        self.assertEqual(bounded_text(value, 8886), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8885)

    def test_boundary_08887(self):
        value = "x" * 8887
        self.assertEqual(bounded_text(value, 8887), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8886)

    def test_boundary_08888(self):
        value = "x" * 8888
        self.assertEqual(bounded_text(value, 8888), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8887)

    def test_boundary_08889(self):
        value = "x" * 8889
        self.assertEqual(bounded_text(value, 8889), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8888)

    def test_boundary_08890(self):
        value = "x" * 8890
        self.assertEqual(bounded_text(value, 8890), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8889)

    def test_boundary_08891(self):
        value = "x" * 8891
        self.assertEqual(bounded_text(value, 8891), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8890)

    def test_boundary_08892(self):
        value = "x" * 8892
        self.assertEqual(bounded_text(value, 8892), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8891)

    def test_boundary_08893(self):
        value = "x" * 8893
        self.assertEqual(bounded_text(value, 8893), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8892)

    def test_boundary_08894(self):
        value = "x" * 8894
        self.assertEqual(bounded_text(value, 8894), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8893)

    def test_boundary_08895(self):
        value = "x" * 8895
        self.assertEqual(bounded_text(value, 8895), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8894)

    def test_boundary_08896(self):
        value = "x" * 8896
        self.assertEqual(bounded_text(value, 8896), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8895)

    def test_boundary_08897(self):
        value = "x" * 8897
        self.assertEqual(bounded_text(value, 8897), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8896)

    def test_boundary_08898(self):
        value = "x" * 8898
        self.assertEqual(bounded_text(value, 8898), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8897)

    def test_boundary_08899(self):
        value = "x" * 8899
        self.assertEqual(bounded_text(value, 8899), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8898)

    def test_boundary_08900(self):
        value = "x" * 8900
        self.assertEqual(bounded_text(value, 8900), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8899)

    def test_boundary_08901(self):
        value = "x" * 8901
        self.assertEqual(bounded_text(value, 8901), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8900)

    def test_boundary_08902(self):
        value = "x" * 8902
        self.assertEqual(bounded_text(value, 8902), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8901)

    def test_boundary_08903(self):
        value = "x" * 8903
        self.assertEqual(bounded_text(value, 8903), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8902)

    def test_boundary_08904(self):
        value = "x" * 8904
        self.assertEqual(bounded_text(value, 8904), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8903)

    def test_boundary_08905(self):
        value = "x" * 8905
        self.assertEqual(bounded_text(value, 8905), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8904)

    def test_boundary_08906(self):
        value = "x" * 8906
        self.assertEqual(bounded_text(value, 8906), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8905)

    def test_boundary_08907(self):
        value = "x" * 8907
        self.assertEqual(bounded_text(value, 8907), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8906)

    def test_boundary_08908(self):
        value = "x" * 8908
        self.assertEqual(bounded_text(value, 8908), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8907)

    def test_boundary_08909(self):
        value = "x" * 8909
        self.assertEqual(bounded_text(value, 8909), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8908)

    def test_boundary_08910(self):
        value = "x" * 8910
        self.assertEqual(bounded_text(value, 8910), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8909)

    def test_boundary_08911(self):
        value = "x" * 8911
        self.assertEqual(bounded_text(value, 8911), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8910)

    def test_boundary_08912(self):
        value = "x" * 8912
        self.assertEqual(bounded_text(value, 8912), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8911)

    def test_boundary_08913(self):
        value = "x" * 8913
        self.assertEqual(bounded_text(value, 8913), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8912)

    def test_boundary_08914(self):
        value = "x" * 8914
        self.assertEqual(bounded_text(value, 8914), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8913)

    def test_boundary_08915(self):
        value = "x" * 8915
        self.assertEqual(bounded_text(value, 8915), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8914)

    def test_boundary_08916(self):
        value = "x" * 8916
        self.assertEqual(bounded_text(value, 8916), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8915)

    def test_boundary_08917(self):
        value = "x" * 8917
        self.assertEqual(bounded_text(value, 8917), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8916)

    def test_boundary_08918(self):
        value = "x" * 8918
        self.assertEqual(bounded_text(value, 8918), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8917)

    def test_boundary_08919(self):
        value = "x" * 8919
        self.assertEqual(bounded_text(value, 8919), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8918)

    def test_boundary_08920(self):
        value = "x" * 8920
        self.assertEqual(bounded_text(value, 8920), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8919)

    def test_boundary_08921(self):
        value = "x" * 8921
        self.assertEqual(bounded_text(value, 8921), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8920)

    def test_boundary_08922(self):
        value = "x" * 8922
        self.assertEqual(bounded_text(value, 8922), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8921)

    def test_boundary_08923(self):
        value = "x" * 8923
        self.assertEqual(bounded_text(value, 8923), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8922)

    def test_boundary_08924(self):
        value = "x" * 8924
        self.assertEqual(bounded_text(value, 8924), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8923)

    def test_boundary_08925(self):
        value = "x" * 8925
        self.assertEqual(bounded_text(value, 8925), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8924)

    def test_boundary_08926(self):
        value = "x" * 8926
        self.assertEqual(bounded_text(value, 8926), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8925)

    def test_boundary_08927(self):
        value = "x" * 8927
        self.assertEqual(bounded_text(value, 8927), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8926)

    def test_boundary_08928(self):
        value = "x" * 8928
        self.assertEqual(bounded_text(value, 8928), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8927)

    def test_boundary_08929(self):
        value = "x" * 8929
        self.assertEqual(bounded_text(value, 8929), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8928)

    def test_boundary_08930(self):
        value = "x" * 8930
        self.assertEqual(bounded_text(value, 8930), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8929)

    def test_boundary_08931(self):
        value = "x" * 8931
        self.assertEqual(bounded_text(value, 8931), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8930)

    def test_boundary_08932(self):
        value = "x" * 8932
        self.assertEqual(bounded_text(value, 8932), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8931)

    def test_boundary_08933(self):
        value = "x" * 8933
        self.assertEqual(bounded_text(value, 8933), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8932)

    def test_boundary_08934(self):
        value = "x" * 8934
        self.assertEqual(bounded_text(value, 8934), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8933)

    def test_boundary_08935(self):
        value = "x" * 8935
        self.assertEqual(bounded_text(value, 8935), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8934)

    def test_boundary_08936(self):
        value = "x" * 8936
        self.assertEqual(bounded_text(value, 8936), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8935)

    def test_boundary_08937(self):
        value = "x" * 8937
        self.assertEqual(bounded_text(value, 8937), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8936)

    def test_boundary_08938(self):
        value = "x" * 8938
        self.assertEqual(bounded_text(value, 8938), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8937)

    def test_boundary_08939(self):
        value = "x" * 8939
        self.assertEqual(bounded_text(value, 8939), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8938)

    def test_boundary_08940(self):
        value = "x" * 8940
        self.assertEqual(bounded_text(value, 8940), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8939)

    def test_boundary_08941(self):
        value = "x" * 8941
        self.assertEqual(bounded_text(value, 8941), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8940)

    def test_boundary_08942(self):
        value = "x" * 8942
        self.assertEqual(bounded_text(value, 8942), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8941)

    def test_boundary_08943(self):
        value = "x" * 8943
        self.assertEqual(bounded_text(value, 8943), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8942)

    def test_boundary_08944(self):
        value = "x" * 8944
        self.assertEqual(bounded_text(value, 8944), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8943)

    def test_boundary_08945(self):
        value = "x" * 8945
        self.assertEqual(bounded_text(value, 8945), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8944)

    def test_boundary_08946(self):
        value = "x" * 8946
        self.assertEqual(bounded_text(value, 8946), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8945)

    def test_boundary_08947(self):
        value = "x" * 8947
        self.assertEqual(bounded_text(value, 8947), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8946)

    def test_boundary_08948(self):
        value = "x" * 8948
        self.assertEqual(bounded_text(value, 8948), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8947)

    def test_boundary_08949(self):
        value = "x" * 8949
        self.assertEqual(bounded_text(value, 8949), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8948)

    def test_boundary_08950(self):
        value = "x" * 8950
        self.assertEqual(bounded_text(value, 8950), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8949)

    def test_boundary_08951(self):
        value = "x" * 8951
        self.assertEqual(bounded_text(value, 8951), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8950)

    def test_boundary_08952(self):
        value = "x" * 8952
        self.assertEqual(bounded_text(value, 8952), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8951)

    def test_boundary_08953(self):
        value = "x" * 8953
        self.assertEqual(bounded_text(value, 8953), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8952)

    def test_boundary_08954(self):
        value = "x" * 8954
        self.assertEqual(bounded_text(value, 8954), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8953)

    def test_boundary_08955(self):
        value = "x" * 8955
        self.assertEqual(bounded_text(value, 8955), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8954)

    def test_boundary_08956(self):
        value = "x" * 8956
        self.assertEqual(bounded_text(value, 8956), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8955)

    def test_boundary_08957(self):
        value = "x" * 8957
        self.assertEqual(bounded_text(value, 8957), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8956)

    def test_boundary_08958(self):
        value = "x" * 8958
        self.assertEqual(bounded_text(value, 8958), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8957)

    def test_boundary_08959(self):
        value = "x" * 8959
        self.assertEqual(bounded_text(value, 8959), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8958)

    def test_boundary_08960(self):
        value = "x" * 8960
        self.assertEqual(bounded_text(value, 8960), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8959)

    def test_boundary_08961(self):
        value = "x" * 8961
        self.assertEqual(bounded_text(value, 8961), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8960)

    def test_boundary_08962(self):
        value = "x" * 8962
        self.assertEqual(bounded_text(value, 8962), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8961)

    def test_boundary_08963(self):
        value = "x" * 8963
        self.assertEqual(bounded_text(value, 8963), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8962)

    def test_boundary_08964(self):
        value = "x" * 8964
        self.assertEqual(bounded_text(value, 8964), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8963)

    def test_boundary_08965(self):
        value = "x" * 8965
        self.assertEqual(bounded_text(value, 8965), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8964)

    def test_boundary_08966(self):
        value = "x" * 8966
        self.assertEqual(bounded_text(value, 8966), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8965)

    def test_boundary_08967(self):
        value = "x" * 8967
        self.assertEqual(bounded_text(value, 8967), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8966)

    def test_boundary_08968(self):
        value = "x" * 8968
        self.assertEqual(bounded_text(value, 8968), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8967)

    def test_boundary_08969(self):
        value = "x" * 8969
        self.assertEqual(bounded_text(value, 8969), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8968)

    def test_boundary_08970(self):
        value = "x" * 8970
        self.assertEqual(bounded_text(value, 8970), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8969)

    def test_boundary_08971(self):
        value = "x" * 8971
        self.assertEqual(bounded_text(value, 8971), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8970)

    def test_boundary_08972(self):
        value = "x" * 8972
        self.assertEqual(bounded_text(value, 8972), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8971)

    def test_boundary_08973(self):
        value = "x" * 8973
        self.assertEqual(bounded_text(value, 8973), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8972)

    def test_boundary_08974(self):
        value = "x" * 8974
        self.assertEqual(bounded_text(value, 8974), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8973)

    def test_boundary_08975(self):
        value = "x" * 8975
        self.assertEqual(bounded_text(value, 8975), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8974)

    def test_boundary_08976(self):
        value = "x" * 8976
        self.assertEqual(bounded_text(value, 8976), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8975)

    def test_boundary_08977(self):
        value = "x" * 8977
        self.assertEqual(bounded_text(value, 8977), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8976)

    def test_boundary_08978(self):
        value = "x" * 8978
        self.assertEqual(bounded_text(value, 8978), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8977)

    def test_boundary_08979(self):
        value = "x" * 8979
        self.assertEqual(bounded_text(value, 8979), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8978)

    def test_boundary_08980(self):
        value = "x" * 8980
        self.assertEqual(bounded_text(value, 8980), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8979)

    def test_boundary_08981(self):
        value = "x" * 8981
        self.assertEqual(bounded_text(value, 8981), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8980)

    def test_boundary_08982(self):
        value = "x" * 8982
        self.assertEqual(bounded_text(value, 8982), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8981)

    def test_boundary_08983(self):
        value = "x" * 8983
        self.assertEqual(bounded_text(value, 8983), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8982)

    def test_boundary_08984(self):
        value = "x" * 8984
        self.assertEqual(bounded_text(value, 8984), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8983)

    def test_boundary_08985(self):
        value = "x" * 8985
        self.assertEqual(bounded_text(value, 8985), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8984)

    def test_boundary_08986(self):
        value = "x" * 8986
        self.assertEqual(bounded_text(value, 8986), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8985)

    def test_boundary_08987(self):
        value = "x" * 8987
        self.assertEqual(bounded_text(value, 8987), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8986)

    def test_boundary_08988(self):
        value = "x" * 8988
        self.assertEqual(bounded_text(value, 8988), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8987)

    def test_boundary_08989(self):
        value = "x" * 8989
        self.assertEqual(bounded_text(value, 8989), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8988)

    def test_boundary_08990(self):
        value = "x" * 8990
        self.assertEqual(bounded_text(value, 8990), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8989)

    def test_boundary_08991(self):
        value = "x" * 8991
        self.assertEqual(bounded_text(value, 8991), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8990)

    def test_boundary_08992(self):
        value = "x" * 8992
        self.assertEqual(bounded_text(value, 8992), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8991)

    def test_boundary_08993(self):
        value = "x" * 8993
        self.assertEqual(bounded_text(value, 8993), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8992)

    def test_boundary_08994(self):
        value = "x" * 8994
        self.assertEqual(bounded_text(value, 8994), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8993)

    def test_boundary_08995(self):
        value = "x" * 8995
        self.assertEqual(bounded_text(value, 8995), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8994)

    def test_boundary_08996(self):
        value = "x" * 8996
        self.assertEqual(bounded_text(value, 8996), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8995)

    def test_boundary_08997(self):
        value = "x" * 8997
        self.assertEqual(bounded_text(value, 8997), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8996)

    def test_boundary_08998(self):
        value = "x" * 8998
        self.assertEqual(bounded_text(value, 8998), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8997)

    def test_boundary_08999(self):
        value = "x" * 8999
        self.assertEqual(bounded_text(value, 8999), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8998)

    def test_boundary_09000(self):
        value = "x" * 9000
        self.assertEqual(bounded_text(value, 9000), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 8999)

    def test_boundary_09001(self):
        value = "x" * 9001
        self.assertEqual(bounded_text(value, 9001), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9000)

    def test_boundary_09002(self):
        value = "x" * 9002
        self.assertEqual(bounded_text(value, 9002), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9001)

    def test_boundary_09003(self):
        value = "x" * 9003
        self.assertEqual(bounded_text(value, 9003), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9002)

    def test_boundary_09004(self):
        value = "x" * 9004
        self.assertEqual(bounded_text(value, 9004), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9003)

    def test_boundary_09005(self):
        value = "x" * 9005
        self.assertEqual(bounded_text(value, 9005), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9004)

    def test_boundary_09006(self):
        value = "x" * 9006
        self.assertEqual(bounded_text(value, 9006), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9005)

    def test_boundary_09007(self):
        value = "x" * 9007
        self.assertEqual(bounded_text(value, 9007), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9006)

    def test_boundary_09008(self):
        value = "x" * 9008
        self.assertEqual(bounded_text(value, 9008), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9007)

    def test_boundary_09009(self):
        value = "x" * 9009
        self.assertEqual(bounded_text(value, 9009), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9008)

    def test_boundary_09010(self):
        value = "x" * 9010
        self.assertEqual(bounded_text(value, 9010), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9009)

    def test_boundary_09011(self):
        value = "x" * 9011
        self.assertEqual(bounded_text(value, 9011), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9010)

    def test_boundary_09012(self):
        value = "x" * 9012
        self.assertEqual(bounded_text(value, 9012), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9011)

    def test_boundary_09013(self):
        value = "x" * 9013
        self.assertEqual(bounded_text(value, 9013), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9012)

    def test_boundary_09014(self):
        value = "x" * 9014
        self.assertEqual(bounded_text(value, 9014), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9013)

    def test_boundary_09015(self):
        value = "x" * 9015
        self.assertEqual(bounded_text(value, 9015), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9014)

    def test_boundary_09016(self):
        value = "x" * 9016
        self.assertEqual(bounded_text(value, 9016), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9015)

    def test_boundary_09017(self):
        value = "x" * 9017
        self.assertEqual(bounded_text(value, 9017), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9016)

    def test_boundary_09018(self):
        value = "x" * 9018
        self.assertEqual(bounded_text(value, 9018), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9017)

    def test_boundary_09019(self):
        value = "x" * 9019
        self.assertEqual(bounded_text(value, 9019), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9018)

    def test_boundary_09020(self):
        value = "x" * 9020
        self.assertEqual(bounded_text(value, 9020), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9019)

    def test_boundary_09021(self):
        value = "x" * 9021
        self.assertEqual(bounded_text(value, 9021), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9020)

    def test_boundary_09022(self):
        value = "x" * 9022
        self.assertEqual(bounded_text(value, 9022), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9021)

    def test_boundary_09023(self):
        value = "x" * 9023
        self.assertEqual(bounded_text(value, 9023), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9022)

    def test_boundary_09024(self):
        value = "x" * 9024
        self.assertEqual(bounded_text(value, 9024), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9023)

    def test_boundary_09025(self):
        value = "x" * 9025
        self.assertEqual(bounded_text(value, 9025), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9024)

    def test_boundary_09026(self):
        value = "x" * 9026
        self.assertEqual(bounded_text(value, 9026), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9025)

    def test_boundary_09027(self):
        value = "x" * 9027
        self.assertEqual(bounded_text(value, 9027), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9026)

    def test_boundary_09028(self):
        value = "x" * 9028
        self.assertEqual(bounded_text(value, 9028), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9027)

    def test_boundary_09029(self):
        value = "x" * 9029
        self.assertEqual(bounded_text(value, 9029), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9028)

    def test_boundary_09030(self):
        value = "x" * 9030
        self.assertEqual(bounded_text(value, 9030), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9029)

    def test_boundary_09031(self):
        value = "x" * 9031
        self.assertEqual(bounded_text(value, 9031), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9030)

    def test_boundary_09032(self):
        value = "x" * 9032
        self.assertEqual(bounded_text(value, 9032), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9031)

    def test_boundary_09033(self):
        value = "x" * 9033
        self.assertEqual(bounded_text(value, 9033), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9032)

    def test_boundary_09034(self):
        value = "x" * 9034
        self.assertEqual(bounded_text(value, 9034), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9033)

    def test_boundary_09035(self):
        value = "x" * 9035
        self.assertEqual(bounded_text(value, 9035), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9034)

    def test_boundary_09036(self):
        value = "x" * 9036
        self.assertEqual(bounded_text(value, 9036), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9035)

    def test_boundary_09037(self):
        value = "x" * 9037
        self.assertEqual(bounded_text(value, 9037), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9036)

    def test_boundary_09038(self):
        value = "x" * 9038
        self.assertEqual(bounded_text(value, 9038), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9037)

    def test_boundary_09039(self):
        value = "x" * 9039
        self.assertEqual(bounded_text(value, 9039), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9038)

    def test_boundary_09040(self):
        value = "x" * 9040
        self.assertEqual(bounded_text(value, 9040), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9039)

    def test_boundary_09041(self):
        value = "x" * 9041
        self.assertEqual(bounded_text(value, 9041), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9040)

    def test_boundary_09042(self):
        value = "x" * 9042
        self.assertEqual(bounded_text(value, 9042), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9041)

    def test_boundary_09043(self):
        value = "x" * 9043
        self.assertEqual(bounded_text(value, 9043), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9042)

    def test_boundary_09044(self):
        value = "x" * 9044
        self.assertEqual(bounded_text(value, 9044), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9043)

    def test_boundary_09045(self):
        value = "x" * 9045
        self.assertEqual(bounded_text(value, 9045), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9044)

    def test_boundary_09046(self):
        value = "x" * 9046
        self.assertEqual(bounded_text(value, 9046), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9045)

    def test_boundary_09047(self):
        value = "x" * 9047
        self.assertEqual(bounded_text(value, 9047), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9046)

    def test_boundary_09048(self):
        value = "x" * 9048
        self.assertEqual(bounded_text(value, 9048), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9047)

    def test_boundary_09049(self):
        value = "x" * 9049
        self.assertEqual(bounded_text(value, 9049), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9048)

    def test_boundary_09050(self):
        value = "x" * 9050
        self.assertEqual(bounded_text(value, 9050), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9049)

    def test_boundary_09051(self):
        value = "x" * 9051
        self.assertEqual(bounded_text(value, 9051), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9050)

    def test_boundary_09052(self):
        value = "x" * 9052
        self.assertEqual(bounded_text(value, 9052), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9051)

    def test_boundary_09053(self):
        value = "x" * 9053
        self.assertEqual(bounded_text(value, 9053), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9052)

    def test_boundary_09054(self):
        value = "x" * 9054
        self.assertEqual(bounded_text(value, 9054), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9053)

    def test_boundary_09055(self):
        value = "x" * 9055
        self.assertEqual(bounded_text(value, 9055), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9054)

    def test_boundary_09056(self):
        value = "x" * 9056
        self.assertEqual(bounded_text(value, 9056), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9055)

    def test_boundary_09057(self):
        value = "x" * 9057
        self.assertEqual(bounded_text(value, 9057), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9056)

    def test_boundary_09058(self):
        value = "x" * 9058
        self.assertEqual(bounded_text(value, 9058), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9057)

    def test_boundary_09059(self):
        value = "x" * 9059
        self.assertEqual(bounded_text(value, 9059), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9058)

    def test_boundary_09060(self):
        value = "x" * 9060
        self.assertEqual(bounded_text(value, 9060), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9059)

    def test_boundary_09061(self):
        value = "x" * 9061
        self.assertEqual(bounded_text(value, 9061), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9060)

    def test_boundary_09062(self):
        value = "x" * 9062
        self.assertEqual(bounded_text(value, 9062), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9061)

    def test_boundary_09063(self):
        value = "x" * 9063
        self.assertEqual(bounded_text(value, 9063), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9062)

    def test_boundary_09064(self):
        value = "x" * 9064
        self.assertEqual(bounded_text(value, 9064), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9063)

    def test_boundary_09065(self):
        value = "x" * 9065
        self.assertEqual(bounded_text(value, 9065), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9064)

    def test_boundary_09066(self):
        value = "x" * 9066
        self.assertEqual(bounded_text(value, 9066), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9065)

    def test_boundary_09067(self):
        value = "x" * 9067
        self.assertEqual(bounded_text(value, 9067), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9066)

    def test_boundary_09068(self):
        value = "x" * 9068
        self.assertEqual(bounded_text(value, 9068), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9067)

    def test_boundary_09069(self):
        value = "x" * 9069
        self.assertEqual(bounded_text(value, 9069), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9068)

    def test_boundary_09070(self):
        value = "x" * 9070
        self.assertEqual(bounded_text(value, 9070), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9069)

    def test_boundary_09071(self):
        value = "x" * 9071
        self.assertEqual(bounded_text(value, 9071), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9070)

    def test_boundary_09072(self):
        value = "x" * 9072
        self.assertEqual(bounded_text(value, 9072), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9071)

    def test_boundary_09073(self):
        value = "x" * 9073
        self.assertEqual(bounded_text(value, 9073), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9072)

    def test_boundary_09074(self):
        value = "x" * 9074
        self.assertEqual(bounded_text(value, 9074), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9073)

    def test_boundary_09075(self):
        value = "x" * 9075
        self.assertEqual(bounded_text(value, 9075), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9074)

    def test_boundary_09076(self):
        value = "x" * 9076
        self.assertEqual(bounded_text(value, 9076), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9075)

    def test_boundary_09077(self):
        value = "x" * 9077
        self.assertEqual(bounded_text(value, 9077), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9076)

    def test_boundary_09078(self):
        value = "x" * 9078
        self.assertEqual(bounded_text(value, 9078), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9077)

    def test_boundary_09079(self):
        value = "x" * 9079
        self.assertEqual(bounded_text(value, 9079), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9078)

    def test_boundary_09080(self):
        value = "x" * 9080
        self.assertEqual(bounded_text(value, 9080), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9079)

    def test_boundary_09081(self):
        value = "x" * 9081
        self.assertEqual(bounded_text(value, 9081), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9080)

    def test_boundary_09082(self):
        value = "x" * 9082
        self.assertEqual(bounded_text(value, 9082), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9081)

    def test_boundary_09083(self):
        value = "x" * 9083
        self.assertEqual(bounded_text(value, 9083), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9082)

    def test_boundary_09084(self):
        value = "x" * 9084
        self.assertEqual(bounded_text(value, 9084), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9083)

    def test_boundary_09085(self):
        value = "x" * 9085
        self.assertEqual(bounded_text(value, 9085), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9084)

    def test_boundary_09086(self):
        value = "x" * 9086
        self.assertEqual(bounded_text(value, 9086), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9085)

    def test_boundary_09087(self):
        value = "x" * 9087
        self.assertEqual(bounded_text(value, 9087), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9086)

    def test_boundary_09088(self):
        value = "x" * 9088
        self.assertEqual(bounded_text(value, 9088), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9087)

    def test_boundary_09089(self):
        value = "x" * 9089
        self.assertEqual(bounded_text(value, 9089), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9088)

    def test_boundary_09090(self):
        value = "x" * 9090
        self.assertEqual(bounded_text(value, 9090), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9089)

    def test_boundary_09091(self):
        value = "x" * 9091
        self.assertEqual(bounded_text(value, 9091), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9090)

    def test_boundary_09092(self):
        value = "x" * 9092
        self.assertEqual(bounded_text(value, 9092), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9091)

    def test_boundary_09093(self):
        value = "x" * 9093
        self.assertEqual(bounded_text(value, 9093), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9092)

    def test_boundary_09094(self):
        value = "x" * 9094
        self.assertEqual(bounded_text(value, 9094), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9093)

    def test_boundary_09095(self):
        value = "x" * 9095
        self.assertEqual(bounded_text(value, 9095), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9094)

    def test_boundary_09096(self):
        value = "x" * 9096
        self.assertEqual(bounded_text(value, 9096), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9095)

    def test_boundary_09097(self):
        value = "x" * 9097
        self.assertEqual(bounded_text(value, 9097), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9096)

    def test_boundary_09098(self):
        value = "x" * 9098
        self.assertEqual(bounded_text(value, 9098), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9097)

    def test_boundary_09099(self):
        value = "x" * 9099
        self.assertEqual(bounded_text(value, 9099), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9098)

    def test_boundary_09100(self):
        value = "x" * 9100
        self.assertEqual(bounded_text(value, 9100), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9099)

    def test_boundary_09101(self):
        value = "x" * 9101
        self.assertEqual(bounded_text(value, 9101), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9100)

    def test_boundary_09102(self):
        value = "x" * 9102
        self.assertEqual(bounded_text(value, 9102), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9101)

    def test_boundary_09103(self):
        value = "x" * 9103
        self.assertEqual(bounded_text(value, 9103), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9102)

    def test_boundary_09104(self):
        value = "x" * 9104
        self.assertEqual(bounded_text(value, 9104), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9103)

    def test_boundary_09105(self):
        value = "x" * 9105
        self.assertEqual(bounded_text(value, 9105), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9104)

    def test_boundary_09106(self):
        value = "x" * 9106
        self.assertEqual(bounded_text(value, 9106), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9105)

    def test_boundary_09107(self):
        value = "x" * 9107
        self.assertEqual(bounded_text(value, 9107), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9106)

    def test_boundary_09108(self):
        value = "x" * 9108
        self.assertEqual(bounded_text(value, 9108), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9107)

    def test_boundary_09109(self):
        value = "x" * 9109
        self.assertEqual(bounded_text(value, 9109), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9108)

    def test_boundary_09110(self):
        value = "x" * 9110
        self.assertEqual(bounded_text(value, 9110), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9109)

    def test_boundary_09111(self):
        value = "x" * 9111
        self.assertEqual(bounded_text(value, 9111), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9110)

    def test_boundary_09112(self):
        value = "x" * 9112
        self.assertEqual(bounded_text(value, 9112), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9111)

    def test_boundary_09113(self):
        value = "x" * 9113
        self.assertEqual(bounded_text(value, 9113), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9112)

    def test_boundary_09114(self):
        value = "x" * 9114
        self.assertEqual(bounded_text(value, 9114), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9113)

    def test_boundary_09115(self):
        value = "x" * 9115
        self.assertEqual(bounded_text(value, 9115), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9114)

    def test_boundary_09116(self):
        value = "x" * 9116
        self.assertEqual(bounded_text(value, 9116), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9115)

    def test_boundary_09117(self):
        value = "x" * 9117
        self.assertEqual(bounded_text(value, 9117), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9116)

    def test_boundary_09118(self):
        value = "x" * 9118
        self.assertEqual(bounded_text(value, 9118), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9117)

    def test_boundary_09119(self):
        value = "x" * 9119
        self.assertEqual(bounded_text(value, 9119), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9118)

    def test_boundary_09120(self):
        value = "x" * 9120
        self.assertEqual(bounded_text(value, 9120), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9119)

    def test_boundary_09121(self):
        value = "x" * 9121
        self.assertEqual(bounded_text(value, 9121), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9120)

    def test_boundary_09122(self):
        value = "x" * 9122
        self.assertEqual(bounded_text(value, 9122), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9121)

    def test_boundary_09123(self):
        value = "x" * 9123
        self.assertEqual(bounded_text(value, 9123), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9122)

    def test_boundary_09124(self):
        value = "x" * 9124
        self.assertEqual(bounded_text(value, 9124), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9123)

    def test_boundary_09125(self):
        value = "x" * 9125
        self.assertEqual(bounded_text(value, 9125), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9124)

    def test_boundary_09126(self):
        value = "x" * 9126
        self.assertEqual(bounded_text(value, 9126), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9125)

    def test_boundary_09127(self):
        value = "x" * 9127
        self.assertEqual(bounded_text(value, 9127), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9126)

    def test_boundary_09128(self):
        value = "x" * 9128
        self.assertEqual(bounded_text(value, 9128), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9127)

    def test_boundary_09129(self):
        value = "x" * 9129
        self.assertEqual(bounded_text(value, 9129), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9128)

    def test_boundary_09130(self):
        value = "x" * 9130
        self.assertEqual(bounded_text(value, 9130), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9129)

    def test_boundary_09131(self):
        value = "x" * 9131
        self.assertEqual(bounded_text(value, 9131), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9130)

    def test_boundary_09132(self):
        value = "x" * 9132
        self.assertEqual(bounded_text(value, 9132), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9131)

    def test_boundary_09133(self):
        value = "x" * 9133
        self.assertEqual(bounded_text(value, 9133), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9132)

    def test_boundary_09134(self):
        value = "x" * 9134
        self.assertEqual(bounded_text(value, 9134), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9133)

    def test_boundary_09135(self):
        value = "x" * 9135
        self.assertEqual(bounded_text(value, 9135), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9134)

    def test_boundary_09136(self):
        value = "x" * 9136
        self.assertEqual(bounded_text(value, 9136), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9135)

    def test_boundary_09137(self):
        value = "x" * 9137
        self.assertEqual(bounded_text(value, 9137), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9136)

    def test_boundary_09138(self):
        value = "x" * 9138
        self.assertEqual(bounded_text(value, 9138), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9137)

    def test_boundary_09139(self):
        value = "x" * 9139
        self.assertEqual(bounded_text(value, 9139), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9138)

    def test_boundary_09140(self):
        value = "x" * 9140
        self.assertEqual(bounded_text(value, 9140), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9139)

    def test_boundary_09141(self):
        value = "x" * 9141
        self.assertEqual(bounded_text(value, 9141), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9140)

    def test_boundary_09142(self):
        value = "x" * 9142
        self.assertEqual(bounded_text(value, 9142), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9141)

    def test_boundary_09143(self):
        value = "x" * 9143
        self.assertEqual(bounded_text(value, 9143), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9142)

    def test_boundary_09144(self):
        value = "x" * 9144
        self.assertEqual(bounded_text(value, 9144), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9143)

    def test_boundary_09145(self):
        value = "x" * 9145
        self.assertEqual(bounded_text(value, 9145), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9144)

    def test_boundary_09146(self):
        value = "x" * 9146
        self.assertEqual(bounded_text(value, 9146), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9145)

    def test_boundary_09147(self):
        value = "x" * 9147
        self.assertEqual(bounded_text(value, 9147), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9146)

    def test_boundary_09148(self):
        value = "x" * 9148
        self.assertEqual(bounded_text(value, 9148), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9147)

    def test_boundary_09149(self):
        value = "x" * 9149
        self.assertEqual(bounded_text(value, 9149), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9148)

    def test_boundary_09150(self):
        value = "x" * 9150
        self.assertEqual(bounded_text(value, 9150), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9149)

    def test_boundary_09151(self):
        value = "x" * 9151
        self.assertEqual(bounded_text(value, 9151), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9150)

    def test_boundary_09152(self):
        value = "x" * 9152
        self.assertEqual(bounded_text(value, 9152), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9151)

    def test_boundary_09153(self):
        value = "x" * 9153
        self.assertEqual(bounded_text(value, 9153), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9152)

    def test_boundary_09154(self):
        value = "x" * 9154
        self.assertEqual(bounded_text(value, 9154), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9153)

    def test_boundary_09155(self):
        value = "x" * 9155
        self.assertEqual(bounded_text(value, 9155), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9154)

    def test_boundary_09156(self):
        value = "x" * 9156
        self.assertEqual(bounded_text(value, 9156), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9155)

    def test_boundary_09157(self):
        value = "x" * 9157
        self.assertEqual(bounded_text(value, 9157), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9156)

    def test_boundary_09158(self):
        value = "x" * 9158
        self.assertEqual(bounded_text(value, 9158), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9157)

    def test_boundary_09159(self):
        value = "x" * 9159
        self.assertEqual(bounded_text(value, 9159), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9158)

    def test_boundary_09160(self):
        value = "x" * 9160
        self.assertEqual(bounded_text(value, 9160), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9159)

    def test_boundary_09161(self):
        value = "x" * 9161
        self.assertEqual(bounded_text(value, 9161), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9160)

    def test_boundary_09162(self):
        value = "x" * 9162
        self.assertEqual(bounded_text(value, 9162), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9161)

    def test_boundary_09163(self):
        value = "x" * 9163
        self.assertEqual(bounded_text(value, 9163), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9162)

    def test_boundary_09164(self):
        value = "x" * 9164
        self.assertEqual(bounded_text(value, 9164), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9163)

    def test_boundary_09165(self):
        value = "x" * 9165
        self.assertEqual(bounded_text(value, 9165), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9164)

    def test_boundary_09166(self):
        value = "x" * 9166
        self.assertEqual(bounded_text(value, 9166), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9165)

    def test_boundary_09167(self):
        value = "x" * 9167
        self.assertEqual(bounded_text(value, 9167), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9166)

    def test_boundary_09168(self):
        value = "x" * 9168
        self.assertEqual(bounded_text(value, 9168), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9167)

    def test_boundary_09169(self):
        value = "x" * 9169
        self.assertEqual(bounded_text(value, 9169), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9168)

    def test_boundary_09170(self):
        value = "x" * 9170
        self.assertEqual(bounded_text(value, 9170), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9169)

    def test_boundary_09171(self):
        value = "x" * 9171
        self.assertEqual(bounded_text(value, 9171), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9170)

    def test_boundary_09172(self):
        value = "x" * 9172
        self.assertEqual(bounded_text(value, 9172), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9171)

    def test_boundary_09173(self):
        value = "x" * 9173
        self.assertEqual(bounded_text(value, 9173), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9172)

    def test_boundary_09174(self):
        value = "x" * 9174
        self.assertEqual(bounded_text(value, 9174), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9173)

    def test_boundary_09175(self):
        value = "x" * 9175
        self.assertEqual(bounded_text(value, 9175), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9174)

    def test_boundary_09176(self):
        value = "x" * 9176
        self.assertEqual(bounded_text(value, 9176), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9175)

    def test_boundary_09177(self):
        value = "x" * 9177
        self.assertEqual(bounded_text(value, 9177), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9176)

    def test_boundary_09178(self):
        value = "x" * 9178
        self.assertEqual(bounded_text(value, 9178), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9177)

    def test_boundary_09179(self):
        value = "x" * 9179
        self.assertEqual(bounded_text(value, 9179), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9178)

    def test_boundary_09180(self):
        value = "x" * 9180
        self.assertEqual(bounded_text(value, 9180), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9179)

    def test_boundary_09181(self):
        value = "x" * 9181
        self.assertEqual(bounded_text(value, 9181), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9180)

    def test_boundary_09182(self):
        value = "x" * 9182
        self.assertEqual(bounded_text(value, 9182), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9181)

    def test_boundary_09183(self):
        value = "x" * 9183
        self.assertEqual(bounded_text(value, 9183), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9182)

    def test_boundary_09184(self):
        value = "x" * 9184
        self.assertEqual(bounded_text(value, 9184), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9183)

    def test_boundary_09185(self):
        value = "x" * 9185
        self.assertEqual(bounded_text(value, 9185), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9184)

    def test_boundary_09186(self):
        value = "x" * 9186
        self.assertEqual(bounded_text(value, 9186), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9185)

    def test_boundary_09187(self):
        value = "x" * 9187
        self.assertEqual(bounded_text(value, 9187), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9186)

    def test_boundary_09188(self):
        value = "x" * 9188
        self.assertEqual(bounded_text(value, 9188), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9187)

    def test_boundary_09189(self):
        value = "x" * 9189
        self.assertEqual(bounded_text(value, 9189), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9188)

    def test_boundary_09190(self):
        value = "x" * 9190
        self.assertEqual(bounded_text(value, 9190), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9189)

    def test_boundary_09191(self):
        value = "x" * 9191
        self.assertEqual(bounded_text(value, 9191), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9190)

    def test_boundary_09192(self):
        value = "x" * 9192
        self.assertEqual(bounded_text(value, 9192), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9191)

    def test_boundary_09193(self):
        value = "x" * 9193
        self.assertEqual(bounded_text(value, 9193), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9192)

    def test_boundary_09194(self):
        value = "x" * 9194
        self.assertEqual(bounded_text(value, 9194), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9193)

    def test_boundary_09195(self):
        value = "x" * 9195
        self.assertEqual(bounded_text(value, 9195), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9194)

    def test_boundary_09196(self):
        value = "x" * 9196
        self.assertEqual(bounded_text(value, 9196), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9195)

    def test_boundary_09197(self):
        value = "x" * 9197
        self.assertEqual(bounded_text(value, 9197), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9196)

    def test_boundary_09198(self):
        value = "x" * 9198
        self.assertEqual(bounded_text(value, 9198), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9197)

    def test_boundary_09199(self):
        value = "x" * 9199
        self.assertEqual(bounded_text(value, 9199), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9198)

    def test_boundary_09200(self):
        value = "x" * 9200
        self.assertEqual(bounded_text(value, 9200), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9199)

