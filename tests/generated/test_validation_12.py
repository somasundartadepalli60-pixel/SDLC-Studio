"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_04801(self):
        value = "x" * 4801
        self.assertEqual(bounded_text(value, 4801), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4800)

    def test_boundary_04802(self):
        value = "x" * 4802
        self.assertEqual(bounded_text(value, 4802), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4801)

    def test_boundary_04803(self):
        value = "x" * 4803
        self.assertEqual(bounded_text(value, 4803), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4802)

    def test_boundary_04804(self):
        value = "x" * 4804
        self.assertEqual(bounded_text(value, 4804), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4803)

    def test_boundary_04805(self):
        value = "x" * 4805
        self.assertEqual(bounded_text(value, 4805), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4804)

    def test_boundary_04806(self):
        value = "x" * 4806
        self.assertEqual(bounded_text(value, 4806), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4805)

    def test_boundary_04807(self):
        value = "x" * 4807
        self.assertEqual(bounded_text(value, 4807), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4806)

    def test_boundary_04808(self):
        value = "x" * 4808
        self.assertEqual(bounded_text(value, 4808), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4807)

    def test_boundary_04809(self):
        value = "x" * 4809
        self.assertEqual(bounded_text(value, 4809), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4808)

    def test_boundary_04810(self):
        value = "x" * 4810
        self.assertEqual(bounded_text(value, 4810), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4809)

    def test_boundary_04811(self):
        value = "x" * 4811
        self.assertEqual(bounded_text(value, 4811), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4810)

    def test_boundary_04812(self):
        value = "x" * 4812
        self.assertEqual(bounded_text(value, 4812), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4811)

    def test_boundary_04813(self):
        value = "x" * 4813
        self.assertEqual(bounded_text(value, 4813), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4812)

    def test_boundary_04814(self):
        value = "x" * 4814
        self.assertEqual(bounded_text(value, 4814), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4813)

    def test_boundary_04815(self):
        value = "x" * 4815
        self.assertEqual(bounded_text(value, 4815), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4814)

    def test_boundary_04816(self):
        value = "x" * 4816
        self.assertEqual(bounded_text(value, 4816), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4815)

    def test_boundary_04817(self):
        value = "x" * 4817
        self.assertEqual(bounded_text(value, 4817), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4816)

    def test_boundary_04818(self):
        value = "x" * 4818
        self.assertEqual(bounded_text(value, 4818), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4817)

    def test_boundary_04819(self):
        value = "x" * 4819
        self.assertEqual(bounded_text(value, 4819), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4818)

    def test_boundary_04820(self):
        value = "x" * 4820
        self.assertEqual(bounded_text(value, 4820), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4819)

    def test_boundary_04821(self):
        value = "x" * 4821
        self.assertEqual(bounded_text(value, 4821), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4820)

    def test_boundary_04822(self):
        value = "x" * 4822
        self.assertEqual(bounded_text(value, 4822), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4821)

    def test_boundary_04823(self):
        value = "x" * 4823
        self.assertEqual(bounded_text(value, 4823), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4822)

    def test_boundary_04824(self):
        value = "x" * 4824
        self.assertEqual(bounded_text(value, 4824), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4823)

    def test_boundary_04825(self):
        value = "x" * 4825
        self.assertEqual(bounded_text(value, 4825), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4824)

    def test_boundary_04826(self):
        value = "x" * 4826
        self.assertEqual(bounded_text(value, 4826), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4825)

    def test_boundary_04827(self):
        value = "x" * 4827
        self.assertEqual(bounded_text(value, 4827), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4826)

    def test_boundary_04828(self):
        value = "x" * 4828
        self.assertEqual(bounded_text(value, 4828), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4827)

    def test_boundary_04829(self):
        value = "x" * 4829
        self.assertEqual(bounded_text(value, 4829), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4828)

    def test_boundary_04830(self):
        value = "x" * 4830
        self.assertEqual(bounded_text(value, 4830), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4829)

    def test_boundary_04831(self):
        value = "x" * 4831
        self.assertEqual(bounded_text(value, 4831), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4830)

    def test_boundary_04832(self):
        value = "x" * 4832
        self.assertEqual(bounded_text(value, 4832), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4831)

    def test_boundary_04833(self):
        value = "x" * 4833
        self.assertEqual(bounded_text(value, 4833), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4832)

    def test_boundary_04834(self):
        value = "x" * 4834
        self.assertEqual(bounded_text(value, 4834), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4833)

    def test_boundary_04835(self):
        value = "x" * 4835
        self.assertEqual(bounded_text(value, 4835), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4834)

    def test_boundary_04836(self):
        value = "x" * 4836
        self.assertEqual(bounded_text(value, 4836), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4835)

    def test_boundary_04837(self):
        value = "x" * 4837
        self.assertEqual(bounded_text(value, 4837), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4836)

    def test_boundary_04838(self):
        value = "x" * 4838
        self.assertEqual(bounded_text(value, 4838), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4837)

    def test_boundary_04839(self):
        value = "x" * 4839
        self.assertEqual(bounded_text(value, 4839), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4838)

    def test_boundary_04840(self):
        value = "x" * 4840
        self.assertEqual(bounded_text(value, 4840), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4839)

    def test_boundary_04841(self):
        value = "x" * 4841
        self.assertEqual(bounded_text(value, 4841), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4840)

    def test_boundary_04842(self):
        value = "x" * 4842
        self.assertEqual(bounded_text(value, 4842), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4841)

    def test_boundary_04843(self):
        value = "x" * 4843
        self.assertEqual(bounded_text(value, 4843), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4842)

    def test_boundary_04844(self):
        value = "x" * 4844
        self.assertEqual(bounded_text(value, 4844), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4843)

    def test_boundary_04845(self):
        value = "x" * 4845
        self.assertEqual(bounded_text(value, 4845), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4844)

    def test_boundary_04846(self):
        value = "x" * 4846
        self.assertEqual(bounded_text(value, 4846), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4845)

    def test_boundary_04847(self):
        value = "x" * 4847
        self.assertEqual(bounded_text(value, 4847), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4846)

    def test_boundary_04848(self):
        value = "x" * 4848
        self.assertEqual(bounded_text(value, 4848), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4847)

    def test_boundary_04849(self):
        value = "x" * 4849
        self.assertEqual(bounded_text(value, 4849), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4848)

    def test_boundary_04850(self):
        value = "x" * 4850
        self.assertEqual(bounded_text(value, 4850), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4849)

    def test_boundary_04851(self):
        value = "x" * 4851
        self.assertEqual(bounded_text(value, 4851), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4850)

    def test_boundary_04852(self):
        value = "x" * 4852
        self.assertEqual(bounded_text(value, 4852), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4851)

    def test_boundary_04853(self):
        value = "x" * 4853
        self.assertEqual(bounded_text(value, 4853), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4852)

    def test_boundary_04854(self):
        value = "x" * 4854
        self.assertEqual(bounded_text(value, 4854), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4853)

    def test_boundary_04855(self):
        value = "x" * 4855
        self.assertEqual(bounded_text(value, 4855), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4854)

    def test_boundary_04856(self):
        value = "x" * 4856
        self.assertEqual(bounded_text(value, 4856), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4855)

    def test_boundary_04857(self):
        value = "x" * 4857
        self.assertEqual(bounded_text(value, 4857), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4856)

    def test_boundary_04858(self):
        value = "x" * 4858
        self.assertEqual(bounded_text(value, 4858), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4857)

    def test_boundary_04859(self):
        value = "x" * 4859
        self.assertEqual(bounded_text(value, 4859), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4858)

    def test_boundary_04860(self):
        value = "x" * 4860
        self.assertEqual(bounded_text(value, 4860), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4859)

    def test_boundary_04861(self):
        value = "x" * 4861
        self.assertEqual(bounded_text(value, 4861), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4860)

    def test_boundary_04862(self):
        value = "x" * 4862
        self.assertEqual(bounded_text(value, 4862), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4861)

    def test_boundary_04863(self):
        value = "x" * 4863
        self.assertEqual(bounded_text(value, 4863), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4862)

    def test_boundary_04864(self):
        value = "x" * 4864
        self.assertEqual(bounded_text(value, 4864), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4863)

    def test_boundary_04865(self):
        value = "x" * 4865
        self.assertEqual(bounded_text(value, 4865), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4864)

    def test_boundary_04866(self):
        value = "x" * 4866
        self.assertEqual(bounded_text(value, 4866), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4865)

    def test_boundary_04867(self):
        value = "x" * 4867
        self.assertEqual(bounded_text(value, 4867), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4866)

    def test_boundary_04868(self):
        value = "x" * 4868
        self.assertEqual(bounded_text(value, 4868), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4867)

    def test_boundary_04869(self):
        value = "x" * 4869
        self.assertEqual(bounded_text(value, 4869), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4868)

    def test_boundary_04870(self):
        value = "x" * 4870
        self.assertEqual(bounded_text(value, 4870), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4869)

    def test_boundary_04871(self):
        value = "x" * 4871
        self.assertEqual(bounded_text(value, 4871), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4870)

    def test_boundary_04872(self):
        value = "x" * 4872
        self.assertEqual(bounded_text(value, 4872), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4871)

    def test_boundary_04873(self):
        value = "x" * 4873
        self.assertEqual(bounded_text(value, 4873), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4872)

    def test_boundary_04874(self):
        value = "x" * 4874
        self.assertEqual(bounded_text(value, 4874), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4873)

    def test_boundary_04875(self):
        value = "x" * 4875
        self.assertEqual(bounded_text(value, 4875), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4874)

    def test_boundary_04876(self):
        value = "x" * 4876
        self.assertEqual(bounded_text(value, 4876), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4875)

    def test_boundary_04877(self):
        value = "x" * 4877
        self.assertEqual(bounded_text(value, 4877), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4876)

    def test_boundary_04878(self):
        value = "x" * 4878
        self.assertEqual(bounded_text(value, 4878), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4877)

    def test_boundary_04879(self):
        value = "x" * 4879
        self.assertEqual(bounded_text(value, 4879), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4878)

    def test_boundary_04880(self):
        value = "x" * 4880
        self.assertEqual(bounded_text(value, 4880), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4879)

    def test_boundary_04881(self):
        value = "x" * 4881
        self.assertEqual(bounded_text(value, 4881), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4880)

    def test_boundary_04882(self):
        value = "x" * 4882
        self.assertEqual(bounded_text(value, 4882), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4881)

    def test_boundary_04883(self):
        value = "x" * 4883
        self.assertEqual(bounded_text(value, 4883), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4882)

    def test_boundary_04884(self):
        value = "x" * 4884
        self.assertEqual(bounded_text(value, 4884), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4883)

    def test_boundary_04885(self):
        value = "x" * 4885
        self.assertEqual(bounded_text(value, 4885), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4884)

    def test_boundary_04886(self):
        value = "x" * 4886
        self.assertEqual(bounded_text(value, 4886), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4885)

    def test_boundary_04887(self):
        value = "x" * 4887
        self.assertEqual(bounded_text(value, 4887), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4886)

    def test_boundary_04888(self):
        value = "x" * 4888
        self.assertEqual(bounded_text(value, 4888), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4887)

    def test_boundary_04889(self):
        value = "x" * 4889
        self.assertEqual(bounded_text(value, 4889), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4888)

    def test_boundary_04890(self):
        value = "x" * 4890
        self.assertEqual(bounded_text(value, 4890), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4889)

    def test_boundary_04891(self):
        value = "x" * 4891
        self.assertEqual(bounded_text(value, 4891), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4890)

    def test_boundary_04892(self):
        value = "x" * 4892
        self.assertEqual(bounded_text(value, 4892), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4891)

    def test_boundary_04893(self):
        value = "x" * 4893
        self.assertEqual(bounded_text(value, 4893), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4892)

    def test_boundary_04894(self):
        value = "x" * 4894
        self.assertEqual(bounded_text(value, 4894), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4893)

    def test_boundary_04895(self):
        value = "x" * 4895
        self.assertEqual(bounded_text(value, 4895), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4894)

    def test_boundary_04896(self):
        value = "x" * 4896
        self.assertEqual(bounded_text(value, 4896), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4895)

    def test_boundary_04897(self):
        value = "x" * 4897
        self.assertEqual(bounded_text(value, 4897), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4896)

    def test_boundary_04898(self):
        value = "x" * 4898
        self.assertEqual(bounded_text(value, 4898), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4897)

    def test_boundary_04899(self):
        value = "x" * 4899
        self.assertEqual(bounded_text(value, 4899), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4898)

    def test_boundary_04900(self):
        value = "x" * 4900
        self.assertEqual(bounded_text(value, 4900), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4899)

    def test_boundary_04901(self):
        value = "x" * 4901
        self.assertEqual(bounded_text(value, 4901), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4900)

    def test_boundary_04902(self):
        value = "x" * 4902
        self.assertEqual(bounded_text(value, 4902), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4901)

    def test_boundary_04903(self):
        value = "x" * 4903
        self.assertEqual(bounded_text(value, 4903), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4902)

    def test_boundary_04904(self):
        value = "x" * 4904
        self.assertEqual(bounded_text(value, 4904), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4903)

    def test_boundary_04905(self):
        value = "x" * 4905
        self.assertEqual(bounded_text(value, 4905), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4904)

    def test_boundary_04906(self):
        value = "x" * 4906
        self.assertEqual(bounded_text(value, 4906), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4905)

    def test_boundary_04907(self):
        value = "x" * 4907
        self.assertEqual(bounded_text(value, 4907), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4906)

    def test_boundary_04908(self):
        value = "x" * 4908
        self.assertEqual(bounded_text(value, 4908), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4907)

    def test_boundary_04909(self):
        value = "x" * 4909
        self.assertEqual(bounded_text(value, 4909), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4908)

    def test_boundary_04910(self):
        value = "x" * 4910
        self.assertEqual(bounded_text(value, 4910), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4909)

    def test_boundary_04911(self):
        value = "x" * 4911
        self.assertEqual(bounded_text(value, 4911), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4910)

    def test_boundary_04912(self):
        value = "x" * 4912
        self.assertEqual(bounded_text(value, 4912), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4911)

    def test_boundary_04913(self):
        value = "x" * 4913
        self.assertEqual(bounded_text(value, 4913), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4912)

    def test_boundary_04914(self):
        value = "x" * 4914
        self.assertEqual(bounded_text(value, 4914), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4913)

    def test_boundary_04915(self):
        value = "x" * 4915
        self.assertEqual(bounded_text(value, 4915), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4914)

    def test_boundary_04916(self):
        value = "x" * 4916
        self.assertEqual(bounded_text(value, 4916), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4915)

    def test_boundary_04917(self):
        value = "x" * 4917
        self.assertEqual(bounded_text(value, 4917), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4916)

    def test_boundary_04918(self):
        value = "x" * 4918
        self.assertEqual(bounded_text(value, 4918), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4917)

    def test_boundary_04919(self):
        value = "x" * 4919
        self.assertEqual(bounded_text(value, 4919), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4918)

    def test_boundary_04920(self):
        value = "x" * 4920
        self.assertEqual(bounded_text(value, 4920), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4919)

    def test_boundary_04921(self):
        value = "x" * 4921
        self.assertEqual(bounded_text(value, 4921), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4920)

    def test_boundary_04922(self):
        value = "x" * 4922
        self.assertEqual(bounded_text(value, 4922), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4921)

    def test_boundary_04923(self):
        value = "x" * 4923
        self.assertEqual(bounded_text(value, 4923), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4922)

    def test_boundary_04924(self):
        value = "x" * 4924
        self.assertEqual(bounded_text(value, 4924), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4923)

    def test_boundary_04925(self):
        value = "x" * 4925
        self.assertEqual(bounded_text(value, 4925), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4924)

    def test_boundary_04926(self):
        value = "x" * 4926
        self.assertEqual(bounded_text(value, 4926), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4925)

    def test_boundary_04927(self):
        value = "x" * 4927
        self.assertEqual(bounded_text(value, 4927), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4926)

    def test_boundary_04928(self):
        value = "x" * 4928
        self.assertEqual(bounded_text(value, 4928), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4927)

    def test_boundary_04929(self):
        value = "x" * 4929
        self.assertEqual(bounded_text(value, 4929), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4928)

    def test_boundary_04930(self):
        value = "x" * 4930
        self.assertEqual(bounded_text(value, 4930), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4929)

    def test_boundary_04931(self):
        value = "x" * 4931
        self.assertEqual(bounded_text(value, 4931), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4930)

    def test_boundary_04932(self):
        value = "x" * 4932
        self.assertEqual(bounded_text(value, 4932), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4931)

    def test_boundary_04933(self):
        value = "x" * 4933
        self.assertEqual(bounded_text(value, 4933), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4932)

    def test_boundary_04934(self):
        value = "x" * 4934
        self.assertEqual(bounded_text(value, 4934), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4933)

    def test_boundary_04935(self):
        value = "x" * 4935
        self.assertEqual(bounded_text(value, 4935), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4934)

    def test_boundary_04936(self):
        value = "x" * 4936
        self.assertEqual(bounded_text(value, 4936), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4935)

    def test_boundary_04937(self):
        value = "x" * 4937
        self.assertEqual(bounded_text(value, 4937), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4936)

    def test_boundary_04938(self):
        value = "x" * 4938
        self.assertEqual(bounded_text(value, 4938), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4937)

    def test_boundary_04939(self):
        value = "x" * 4939
        self.assertEqual(bounded_text(value, 4939), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4938)

    def test_boundary_04940(self):
        value = "x" * 4940
        self.assertEqual(bounded_text(value, 4940), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4939)

    def test_boundary_04941(self):
        value = "x" * 4941
        self.assertEqual(bounded_text(value, 4941), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4940)

    def test_boundary_04942(self):
        value = "x" * 4942
        self.assertEqual(bounded_text(value, 4942), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4941)

    def test_boundary_04943(self):
        value = "x" * 4943
        self.assertEqual(bounded_text(value, 4943), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4942)

    def test_boundary_04944(self):
        value = "x" * 4944
        self.assertEqual(bounded_text(value, 4944), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4943)

    def test_boundary_04945(self):
        value = "x" * 4945
        self.assertEqual(bounded_text(value, 4945), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4944)

    def test_boundary_04946(self):
        value = "x" * 4946
        self.assertEqual(bounded_text(value, 4946), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4945)

    def test_boundary_04947(self):
        value = "x" * 4947
        self.assertEqual(bounded_text(value, 4947), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4946)

    def test_boundary_04948(self):
        value = "x" * 4948
        self.assertEqual(bounded_text(value, 4948), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4947)

    def test_boundary_04949(self):
        value = "x" * 4949
        self.assertEqual(bounded_text(value, 4949), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4948)

    def test_boundary_04950(self):
        value = "x" * 4950
        self.assertEqual(bounded_text(value, 4950), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4949)

    def test_boundary_04951(self):
        value = "x" * 4951
        self.assertEqual(bounded_text(value, 4951), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4950)

    def test_boundary_04952(self):
        value = "x" * 4952
        self.assertEqual(bounded_text(value, 4952), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4951)

    def test_boundary_04953(self):
        value = "x" * 4953
        self.assertEqual(bounded_text(value, 4953), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4952)

    def test_boundary_04954(self):
        value = "x" * 4954
        self.assertEqual(bounded_text(value, 4954), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4953)

    def test_boundary_04955(self):
        value = "x" * 4955
        self.assertEqual(bounded_text(value, 4955), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4954)

    def test_boundary_04956(self):
        value = "x" * 4956
        self.assertEqual(bounded_text(value, 4956), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4955)

    def test_boundary_04957(self):
        value = "x" * 4957
        self.assertEqual(bounded_text(value, 4957), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4956)

    def test_boundary_04958(self):
        value = "x" * 4958
        self.assertEqual(bounded_text(value, 4958), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4957)

    def test_boundary_04959(self):
        value = "x" * 4959
        self.assertEqual(bounded_text(value, 4959), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4958)

    def test_boundary_04960(self):
        value = "x" * 4960
        self.assertEqual(bounded_text(value, 4960), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4959)

    def test_boundary_04961(self):
        value = "x" * 4961
        self.assertEqual(bounded_text(value, 4961), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4960)

    def test_boundary_04962(self):
        value = "x" * 4962
        self.assertEqual(bounded_text(value, 4962), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4961)

    def test_boundary_04963(self):
        value = "x" * 4963
        self.assertEqual(bounded_text(value, 4963), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4962)

    def test_boundary_04964(self):
        value = "x" * 4964
        self.assertEqual(bounded_text(value, 4964), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4963)

    def test_boundary_04965(self):
        value = "x" * 4965
        self.assertEqual(bounded_text(value, 4965), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4964)

    def test_boundary_04966(self):
        value = "x" * 4966
        self.assertEqual(bounded_text(value, 4966), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4965)

    def test_boundary_04967(self):
        value = "x" * 4967
        self.assertEqual(bounded_text(value, 4967), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4966)

    def test_boundary_04968(self):
        value = "x" * 4968
        self.assertEqual(bounded_text(value, 4968), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4967)

    def test_boundary_04969(self):
        value = "x" * 4969
        self.assertEqual(bounded_text(value, 4969), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4968)

    def test_boundary_04970(self):
        value = "x" * 4970
        self.assertEqual(bounded_text(value, 4970), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4969)

    def test_boundary_04971(self):
        value = "x" * 4971
        self.assertEqual(bounded_text(value, 4971), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4970)

    def test_boundary_04972(self):
        value = "x" * 4972
        self.assertEqual(bounded_text(value, 4972), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4971)

    def test_boundary_04973(self):
        value = "x" * 4973
        self.assertEqual(bounded_text(value, 4973), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4972)

    def test_boundary_04974(self):
        value = "x" * 4974
        self.assertEqual(bounded_text(value, 4974), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4973)

    def test_boundary_04975(self):
        value = "x" * 4975
        self.assertEqual(bounded_text(value, 4975), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4974)

    def test_boundary_04976(self):
        value = "x" * 4976
        self.assertEqual(bounded_text(value, 4976), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4975)

    def test_boundary_04977(self):
        value = "x" * 4977
        self.assertEqual(bounded_text(value, 4977), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4976)

    def test_boundary_04978(self):
        value = "x" * 4978
        self.assertEqual(bounded_text(value, 4978), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4977)

    def test_boundary_04979(self):
        value = "x" * 4979
        self.assertEqual(bounded_text(value, 4979), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4978)

    def test_boundary_04980(self):
        value = "x" * 4980
        self.assertEqual(bounded_text(value, 4980), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4979)

    def test_boundary_04981(self):
        value = "x" * 4981
        self.assertEqual(bounded_text(value, 4981), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4980)

    def test_boundary_04982(self):
        value = "x" * 4982
        self.assertEqual(bounded_text(value, 4982), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4981)

    def test_boundary_04983(self):
        value = "x" * 4983
        self.assertEqual(bounded_text(value, 4983), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4982)

    def test_boundary_04984(self):
        value = "x" * 4984
        self.assertEqual(bounded_text(value, 4984), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4983)

    def test_boundary_04985(self):
        value = "x" * 4985
        self.assertEqual(bounded_text(value, 4985), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4984)

    def test_boundary_04986(self):
        value = "x" * 4986
        self.assertEqual(bounded_text(value, 4986), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4985)

    def test_boundary_04987(self):
        value = "x" * 4987
        self.assertEqual(bounded_text(value, 4987), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4986)

    def test_boundary_04988(self):
        value = "x" * 4988
        self.assertEqual(bounded_text(value, 4988), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4987)

    def test_boundary_04989(self):
        value = "x" * 4989
        self.assertEqual(bounded_text(value, 4989), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4988)

    def test_boundary_04990(self):
        value = "x" * 4990
        self.assertEqual(bounded_text(value, 4990), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4989)

    def test_boundary_04991(self):
        value = "x" * 4991
        self.assertEqual(bounded_text(value, 4991), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4990)

    def test_boundary_04992(self):
        value = "x" * 4992
        self.assertEqual(bounded_text(value, 4992), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4991)

    def test_boundary_04993(self):
        value = "x" * 4993
        self.assertEqual(bounded_text(value, 4993), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4992)

    def test_boundary_04994(self):
        value = "x" * 4994
        self.assertEqual(bounded_text(value, 4994), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4993)

    def test_boundary_04995(self):
        value = "x" * 4995
        self.assertEqual(bounded_text(value, 4995), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4994)

    def test_boundary_04996(self):
        value = "x" * 4996
        self.assertEqual(bounded_text(value, 4996), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4995)

    def test_boundary_04997(self):
        value = "x" * 4997
        self.assertEqual(bounded_text(value, 4997), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4996)

    def test_boundary_04998(self):
        value = "x" * 4998
        self.assertEqual(bounded_text(value, 4998), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4997)

    def test_boundary_04999(self):
        value = "x" * 4999
        self.assertEqual(bounded_text(value, 4999), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4998)

    def test_boundary_05000(self):
        value = "x" * 5000
        self.assertEqual(bounded_text(value, 5000), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 4999)

    def test_boundary_05001(self):
        value = "x" * 5001
        self.assertEqual(bounded_text(value, 5001), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5000)

    def test_boundary_05002(self):
        value = "x" * 5002
        self.assertEqual(bounded_text(value, 5002), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5001)

    def test_boundary_05003(self):
        value = "x" * 5003
        self.assertEqual(bounded_text(value, 5003), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5002)

    def test_boundary_05004(self):
        value = "x" * 5004
        self.assertEqual(bounded_text(value, 5004), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5003)

    def test_boundary_05005(self):
        value = "x" * 5005
        self.assertEqual(bounded_text(value, 5005), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5004)

    def test_boundary_05006(self):
        value = "x" * 5006
        self.assertEqual(bounded_text(value, 5006), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5005)

    def test_boundary_05007(self):
        value = "x" * 5007
        self.assertEqual(bounded_text(value, 5007), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5006)

    def test_boundary_05008(self):
        value = "x" * 5008
        self.assertEqual(bounded_text(value, 5008), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5007)

    def test_boundary_05009(self):
        value = "x" * 5009
        self.assertEqual(bounded_text(value, 5009), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5008)

    def test_boundary_05010(self):
        value = "x" * 5010
        self.assertEqual(bounded_text(value, 5010), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5009)

    def test_boundary_05011(self):
        value = "x" * 5011
        self.assertEqual(bounded_text(value, 5011), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5010)

    def test_boundary_05012(self):
        value = "x" * 5012
        self.assertEqual(bounded_text(value, 5012), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5011)

    def test_boundary_05013(self):
        value = "x" * 5013
        self.assertEqual(bounded_text(value, 5013), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5012)

    def test_boundary_05014(self):
        value = "x" * 5014
        self.assertEqual(bounded_text(value, 5014), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5013)

    def test_boundary_05015(self):
        value = "x" * 5015
        self.assertEqual(bounded_text(value, 5015), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5014)

    def test_boundary_05016(self):
        value = "x" * 5016
        self.assertEqual(bounded_text(value, 5016), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5015)

    def test_boundary_05017(self):
        value = "x" * 5017
        self.assertEqual(bounded_text(value, 5017), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5016)

    def test_boundary_05018(self):
        value = "x" * 5018
        self.assertEqual(bounded_text(value, 5018), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5017)

    def test_boundary_05019(self):
        value = "x" * 5019
        self.assertEqual(bounded_text(value, 5019), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5018)

    def test_boundary_05020(self):
        value = "x" * 5020
        self.assertEqual(bounded_text(value, 5020), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5019)

    def test_boundary_05021(self):
        value = "x" * 5021
        self.assertEqual(bounded_text(value, 5021), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5020)

    def test_boundary_05022(self):
        value = "x" * 5022
        self.assertEqual(bounded_text(value, 5022), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5021)

    def test_boundary_05023(self):
        value = "x" * 5023
        self.assertEqual(bounded_text(value, 5023), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5022)

    def test_boundary_05024(self):
        value = "x" * 5024
        self.assertEqual(bounded_text(value, 5024), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5023)

    def test_boundary_05025(self):
        value = "x" * 5025
        self.assertEqual(bounded_text(value, 5025), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5024)

    def test_boundary_05026(self):
        value = "x" * 5026
        self.assertEqual(bounded_text(value, 5026), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5025)

    def test_boundary_05027(self):
        value = "x" * 5027
        self.assertEqual(bounded_text(value, 5027), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5026)

    def test_boundary_05028(self):
        value = "x" * 5028
        self.assertEqual(bounded_text(value, 5028), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5027)

    def test_boundary_05029(self):
        value = "x" * 5029
        self.assertEqual(bounded_text(value, 5029), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5028)

    def test_boundary_05030(self):
        value = "x" * 5030
        self.assertEqual(bounded_text(value, 5030), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5029)

    def test_boundary_05031(self):
        value = "x" * 5031
        self.assertEqual(bounded_text(value, 5031), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5030)

    def test_boundary_05032(self):
        value = "x" * 5032
        self.assertEqual(bounded_text(value, 5032), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5031)

    def test_boundary_05033(self):
        value = "x" * 5033
        self.assertEqual(bounded_text(value, 5033), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5032)

    def test_boundary_05034(self):
        value = "x" * 5034
        self.assertEqual(bounded_text(value, 5034), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5033)

    def test_boundary_05035(self):
        value = "x" * 5035
        self.assertEqual(bounded_text(value, 5035), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5034)

    def test_boundary_05036(self):
        value = "x" * 5036
        self.assertEqual(bounded_text(value, 5036), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5035)

    def test_boundary_05037(self):
        value = "x" * 5037
        self.assertEqual(bounded_text(value, 5037), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5036)

    def test_boundary_05038(self):
        value = "x" * 5038
        self.assertEqual(bounded_text(value, 5038), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5037)

    def test_boundary_05039(self):
        value = "x" * 5039
        self.assertEqual(bounded_text(value, 5039), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5038)

    def test_boundary_05040(self):
        value = "x" * 5040
        self.assertEqual(bounded_text(value, 5040), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5039)

    def test_boundary_05041(self):
        value = "x" * 5041
        self.assertEqual(bounded_text(value, 5041), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5040)

    def test_boundary_05042(self):
        value = "x" * 5042
        self.assertEqual(bounded_text(value, 5042), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5041)

    def test_boundary_05043(self):
        value = "x" * 5043
        self.assertEqual(bounded_text(value, 5043), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5042)

    def test_boundary_05044(self):
        value = "x" * 5044
        self.assertEqual(bounded_text(value, 5044), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5043)

    def test_boundary_05045(self):
        value = "x" * 5045
        self.assertEqual(bounded_text(value, 5045), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5044)

    def test_boundary_05046(self):
        value = "x" * 5046
        self.assertEqual(bounded_text(value, 5046), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5045)

    def test_boundary_05047(self):
        value = "x" * 5047
        self.assertEqual(bounded_text(value, 5047), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5046)

    def test_boundary_05048(self):
        value = "x" * 5048
        self.assertEqual(bounded_text(value, 5048), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5047)

    def test_boundary_05049(self):
        value = "x" * 5049
        self.assertEqual(bounded_text(value, 5049), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5048)

    def test_boundary_05050(self):
        value = "x" * 5050
        self.assertEqual(bounded_text(value, 5050), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5049)

    def test_boundary_05051(self):
        value = "x" * 5051
        self.assertEqual(bounded_text(value, 5051), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5050)

    def test_boundary_05052(self):
        value = "x" * 5052
        self.assertEqual(bounded_text(value, 5052), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5051)

    def test_boundary_05053(self):
        value = "x" * 5053
        self.assertEqual(bounded_text(value, 5053), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5052)

    def test_boundary_05054(self):
        value = "x" * 5054
        self.assertEqual(bounded_text(value, 5054), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5053)

    def test_boundary_05055(self):
        value = "x" * 5055
        self.assertEqual(bounded_text(value, 5055), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5054)

    def test_boundary_05056(self):
        value = "x" * 5056
        self.assertEqual(bounded_text(value, 5056), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5055)

    def test_boundary_05057(self):
        value = "x" * 5057
        self.assertEqual(bounded_text(value, 5057), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5056)

    def test_boundary_05058(self):
        value = "x" * 5058
        self.assertEqual(bounded_text(value, 5058), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5057)

    def test_boundary_05059(self):
        value = "x" * 5059
        self.assertEqual(bounded_text(value, 5059), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5058)

    def test_boundary_05060(self):
        value = "x" * 5060
        self.assertEqual(bounded_text(value, 5060), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5059)

    def test_boundary_05061(self):
        value = "x" * 5061
        self.assertEqual(bounded_text(value, 5061), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5060)

    def test_boundary_05062(self):
        value = "x" * 5062
        self.assertEqual(bounded_text(value, 5062), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5061)

    def test_boundary_05063(self):
        value = "x" * 5063
        self.assertEqual(bounded_text(value, 5063), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5062)

    def test_boundary_05064(self):
        value = "x" * 5064
        self.assertEqual(bounded_text(value, 5064), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5063)

    def test_boundary_05065(self):
        value = "x" * 5065
        self.assertEqual(bounded_text(value, 5065), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5064)

    def test_boundary_05066(self):
        value = "x" * 5066
        self.assertEqual(bounded_text(value, 5066), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5065)

    def test_boundary_05067(self):
        value = "x" * 5067
        self.assertEqual(bounded_text(value, 5067), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5066)

    def test_boundary_05068(self):
        value = "x" * 5068
        self.assertEqual(bounded_text(value, 5068), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5067)

    def test_boundary_05069(self):
        value = "x" * 5069
        self.assertEqual(bounded_text(value, 5069), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5068)

    def test_boundary_05070(self):
        value = "x" * 5070
        self.assertEqual(bounded_text(value, 5070), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5069)

    def test_boundary_05071(self):
        value = "x" * 5071
        self.assertEqual(bounded_text(value, 5071), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5070)

    def test_boundary_05072(self):
        value = "x" * 5072
        self.assertEqual(bounded_text(value, 5072), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5071)

    def test_boundary_05073(self):
        value = "x" * 5073
        self.assertEqual(bounded_text(value, 5073), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5072)

    def test_boundary_05074(self):
        value = "x" * 5074
        self.assertEqual(bounded_text(value, 5074), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5073)

    def test_boundary_05075(self):
        value = "x" * 5075
        self.assertEqual(bounded_text(value, 5075), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5074)

    def test_boundary_05076(self):
        value = "x" * 5076
        self.assertEqual(bounded_text(value, 5076), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5075)

    def test_boundary_05077(self):
        value = "x" * 5077
        self.assertEqual(bounded_text(value, 5077), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5076)

    def test_boundary_05078(self):
        value = "x" * 5078
        self.assertEqual(bounded_text(value, 5078), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5077)

    def test_boundary_05079(self):
        value = "x" * 5079
        self.assertEqual(bounded_text(value, 5079), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5078)

    def test_boundary_05080(self):
        value = "x" * 5080
        self.assertEqual(bounded_text(value, 5080), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5079)

    def test_boundary_05081(self):
        value = "x" * 5081
        self.assertEqual(bounded_text(value, 5081), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5080)

    def test_boundary_05082(self):
        value = "x" * 5082
        self.assertEqual(bounded_text(value, 5082), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5081)

    def test_boundary_05083(self):
        value = "x" * 5083
        self.assertEqual(bounded_text(value, 5083), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5082)

    def test_boundary_05084(self):
        value = "x" * 5084
        self.assertEqual(bounded_text(value, 5084), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5083)

    def test_boundary_05085(self):
        value = "x" * 5085
        self.assertEqual(bounded_text(value, 5085), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5084)

    def test_boundary_05086(self):
        value = "x" * 5086
        self.assertEqual(bounded_text(value, 5086), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5085)

    def test_boundary_05087(self):
        value = "x" * 5087
        self.assertEqual(bounded_text(value, 5087), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5086)

    def test_boundary_05088(self):
        value = "x" * 5088
        self.assertEqual(bounded_text(value, 5088), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5087)

    def test_boundary_05089(self):
        value = "x" * 5089
        self.assertEqual(bounded_text(value, 5089), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5088)

    def test_boundary_05090(self):
        value = "x" * 5090
        self.assertEqual(bounded_text(value, 5090), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5089)

    def test_boundary_05091(self):
        value = "x" * 5091
        self.assertEqual(bounded_text(value, 5091), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5090)

    def test_boundary_05092(self):
        value = "x" * 5092
        self.assertEqual(bounded_text(value, 5092), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5091)

    def test_boundary_05093(self):
        value = "x" * 5093
        self.assertEqual(bounded_text(value, 5093), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5092)

    def test_boundary_05094(self):
        value = "x" * 5094
        self.assertEqual(bounded_text(value, 5094), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5093)

    def test_boundary_05095(self):
        value = "x" * 5095
        self.assertEqual(bounded_text(value, 5095), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5094)

    def test_boundary_05096(self):
        value = "x" * 5096
        self.assertEqual(bounded_text(value, 5096), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5095)

    def test_boundary_05097(self):
        value = "x" * 5097
        self.assertEqual(bounded_text(value, 5097), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5096)

    def test_boundary_05098(self):
        value = "x" * 5098
        self.assertEqual(bounded_text(value, 5098), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5097)

    def test_boundary_05099(self):
        value = "x" * 5099
        self.assertEqual(bounded_text(value, 5099), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5098)

    def test_boundary_05100(self):
        value = "x" * 5100
        self.assertEqual(bounded_text(value, 5100), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5099)

    def test_boundary_05101(self):
        value = "x" * 5101
        self.assertEqual(bounded_text(value, 5101), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5100)

    def test_boundary_05102(self):
        value = "x" * 5102
        self.assertEqual(bounded_text(value, 5102), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5101)

    def test_boundary_05103(self):
        value = "x" * 5103
        self.assertEqual(bounded_text(value, 5103), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5102)

    def test_boundary_05104(self):
        value = "x" * 5104
        self.assertEqual(bounded_text(value, 5104), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5103)

    def test_boundary_05105(self):
        value = "x" * 5105
        self.assertEqual(bounded_text(value, 5105), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5104)

    def test_boundary_05106(self):
        value = "x" * 5106
        self.assertEqual(bounded_text(value, 5106), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5105)

    def test_boundary_05107(self):
        value = "x" * 5107
        self.assertEqual(bounded_text(value, 5107), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5106)

    def test_boundary_05108(self):
        value = "x" * 5108
        self.assertEqual(bounded_text(value, 5108), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5107)

    def test_boundary_05109(self):
        value = "x" * 5109
        self.assertEqual(bounded_text(value, 5109), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5108)

    def test_boundary_05110(self):
        value = "x" * 5110
        self.assertEqual(bounded_text(value, 5110), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5109)

    def test_boundary_05111(self):
        value = "x" * 5111
        self.assertEqual(bounded_text(value, 5111), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5110)

    def test_boundary_05112(self):
        value = "x" * 5112
        self.assertEqual(bounded_text(value, 5112), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5111)

    def test_boundary_05113(self):
        value = "x" * 5113
        self.assertEqual(bounded_text(value, 5113), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5112)

    def test_boundary_05114(self):
        value = "x" * 5114
        self.assertEqual(bounded_text(value, 5114), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5113)

    def test_boundary_05115(self):
        value = "x" * 5115
        self.assertEqual(bounded_text(value, 5115), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5114)

    def test_boundary_05116(self):
        value = "x" * 5116
        self.assertEqual(bounded_text(value, 5116), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5115)

    def test_boundary_05117(self):
        value = "x" * 5117
        self.assertEqual(bounded_text(value, 5117), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5116)

    def test_boundary_05118(self):
        value = "x" * 5118
        self.assertEqual(bounded_text(value, 5118), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5117)

    def test_boundary_05119(self):
        value = "x" * 5119
        self.assertEqual(bounded_text(value, 5119), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5118)

    def test_boundary_05120(self):
        value = "x" * 5120
        self.assertEqual(bounded_text(value, 5120), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5119)

    def test_boundary_05121(self):
        value = "x" * 5121
        self.assertEqual(bounded_text(value, 5121), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5120)

    def test_boundary_05122(self):
        value = "x" * 5122
        self.assertEqual(bounded_text(value, 5122), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5121)

    def test_boundary_05123(self):
        value = "x" * 5123
        self.assertEqual(bounded_text(value, 5123), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5122)

    def test_boundary_05124(self):
        value = "x" * 5124
        self.assertEqual(bounded_text(value, 5124), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5123)

    def test_boundary_05125(self):
        value = "x" * 5125
        self.assertEqual(bounded_text(value, 5125), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5124)

    def test_boundary_05126(self):
        value = "x" * 5126
        self.assertEqual(bounded_text(value, 5126), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5125)

    def test_boundary_05127(self):
        value = "x" * 5127
        self.assertEqual(bounded_text(value, 5127), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5126)

    def test_boundary_05128(self):
        value = "x" * 5128
        self.assertEqual(bounded_text(value, 5128), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5127)

    def test_boundary_05129(self):
        value = "x" * 5129
        self.assertEqual(bounded_text(value, 5129), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5128)

    def test_boundary_05130(self):
        value = "x" * 5130
        self.assertEqual(bounded_text(value, 5130), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5129)

    def test_boundary_05131(self):
        value = "x" * 5131
        self.assertEqual(bounded_text(value, 5131), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5130)

    def test_boundary_05132(self):
        value = "x" * 5132
        self.assertEqual(bounded_text(value, 5132), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5131)

    def test_boundary_05133(self):
        value = "x" * 5133
        self.assertEqual(bounded_text(value, 5133), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5132)

    def test_boundary_05134(self):
        value = "x" * 5134
        self.assertEqual(bounded_text(value, 5134), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5133)

    def test_boundary_05135(self):
        value = "x" * 5135
        self.assertEqual(bounded_text(value, 5135), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5134)

    def test_boundary_05136(self):
        value = "x" * 5136
        self.assertEqual(bounded_text(value, 5136), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5135)

    def test_boundary_05137(self):
        value = "x" * 5137
        self.assertEqual(bounded_text(value, 5137), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5136)

    def test_boundary_05138(self):
        value = "x" * 5138
        self.assertEqual(bounded_text(value, 5138), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5137)

    def test_boundary_05139(self):
        value = "x" * 5139
        self.assertEqual(bounded_text(value, 5139), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5138)

    def test_boundary_05140(self):
        value = "x" * 5140
        self.assertEqual(bounded_text(value, 5140), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5139)

    def test_boundary_05141(self):
        value = "x" * 5141
        self.assertEqual(bounded_text(value, 5141), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5140)

    def test_boundary_05142(self):
        value = "x" * 5142
        self.assertEqual(bounded_text(value, 5142), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5141)

    def test_boundary_05143(self):
        value = "x" * 5143
        self.assertEqual(bounded_text(value, 5143), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5142)

    def test_boundary_05144(self):
        value = "x" * 5144
        self.assertEqual(bounded_text(value, 5144), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5143)

    def test_boundary_05145(self):
        value = "x" * 5145
        self.assertEqual(bounded_text(value, 5145), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5144)

    def test_boundary_05146(self):
        value = "x" * 5146
        self.assertEqual(bounded_text(value, 5146), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5145)

    def test_boundary_05147(self):
        value = "x" * 5147
        self.assertEqual(bounded_text(value, 5147), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5146)

    def test_boundary_05148(self):
        value = "x" * 5148
        self.assertEqual(bounded_text(value, 5148), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5147)

    def test_boundary_05149(self):
        value = "x" * 5149
        self.assertEqual(bounded_text(value, 5149), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5148)

    def test_boundary_05150(self):
        value = "x" * 5150
        self.assertEqual(bounded_text(value, 5150), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5149)

    def test_boundary_05151(self):
        value = "x" * 5151
        self.assertEqual(bounded_text(value, 5151), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5150)

    def test_boundary_05152(self):
        value = "x" * 5152
        self.assertEqual(bounded_text(value, 5152), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5151)

    def test_boundary_05153(self):
        value = "x" * 5153
        self.assertEqual(bounded_text(value, 5153), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5152)

    def test_boundary_05154(self):
        value = "x" * 5154
        self.assertEqual(bounded_text(value, 5154), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5153)

    def test_boundary_05155(self):
        value = "x" * 5155
        self.assertEqual(bounded_text(value, 5155), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5154)

    def test_boundary_05156(self):
        value = "x" * 5156
        self.assertEqual(bounded_text(value, 5156), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5155)

    def test_boundary_05157(self):
        value = "x" * 5157
        self.assertEqual(bounded_text(value, 5157), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5156)

    def test_boundary_05158(self):
        value = "x" * 5158
        self.assertEqual(bounded_text(value, 5158), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5157)

    def test_boundary_05159(self):
        value = "x" * 5159
        self.assertEqual(bounded_text(value, 5159), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5158)

    def test_boundary_05160(self):
        value = "x" * 5160
        self.assertEqual(bounded_text(value, 5160), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5159)

    def test_boundary_05161(self):
        value = "x" * 5161
        self.assertEqual(bounded_text(value, 5161), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5160)

    def test_boundary_05162(self):
        value = "x" * 5162
        self.assertEqual(bounded_text(value, 5162), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5161)

    def test_boundary_05163(self):
        value = "x" * 5163
        self.assertEqual(bounded_text(value, 5163), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5162)

    def test_boundary_05164(self):
        value = "x" * 5164
        self.assertEqual(bounded_text(value, 5164), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5163)

    def test_boundary_05165(self):
        value = "x" * 5165
        self.assertEqual(bounded_text(value, 5165), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5164)

    def test_boundary_05166(self):
        value = "x" * 5166
        self.assertEqual(bounded_text(value, 5166), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5165)

    def test_boundary_05167(self):
        value = "x" * 5167
        self.assertEqual(bounded_text(value, 5167), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5166)

    def test_boundary_05168(self):
        value = "x" * 5168
        self.assertEqual(bounded_text(value, 5168), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5167)

    def test_boundary_05169(self):
        value = "x" * 5169
        self.assertEqual(bounded_text(value, 5169), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5168)

    def test_boundary_05170(self):
        value = "x" * 5170
        self.assertEqual(bounded_text(value, 5170), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5169)

    def test_boundary_05171(self):
        value = "x" * 5171
        self.assertEqual(bounded_text(value, 5171), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5170)

    def test_boundary_05172(self):
        value = "x" * 5172
        self.assertEqual(bounded_text(value, 5172), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5171)

    def test_boundary_05173(self):
        value = "x" * 5173
        self.assertEqual(bounded_text(value, 5173), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5172)

    def test_boundary_05174(self):
        value = "x" * 5174
        self.assertEqual(bounded_text(value, 5174), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5173)

    def test_boundary_05175(self):
        value = "x" * 5175
        self.assertEqual(bounded_text(value, 5175), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5174)

    def test_boundary_05176(self):
        value = "x" * 5176
        self.assertEqual(bounded_text(value, 5176), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5175)

    def test_boundary_05177(self):
        value = "x" * 5177
        self.assertEqual(bounded_text(value, 5177), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5176)

    def test_boundary_05178(self):
        value = "x" * 5178
        self.assertEqual(bounded_text(value, 5178), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5177)

    def test_boundary_05179(self):
        value = "x" * 5179
        self.assertEqual(bounded_text(value, 5179), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5178)

    def test_boundary_05180(self):
        value = "x" * 5180
        self.assertEqual(bounded_text(value, 5180), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5179)

    def test_boundary_05181(self):
        value = "x" * 5181
        self.assertEqual(bounded_text(value, 5181), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5180)

    def test_boundary_05182(self):
        value = "x" * 5182
        self.assertEqual(bounded_text(value, 5182), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5181)

    def test_boundary_05183(self):
        value = "x" * 5183
        self.assertEqual(bounded_text(value, 5183), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5182)

    def test_boundary_05184(self):
        value = "x" * 5184
        self.assertEqual(bounded_text(value, 5184), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5183)

    def test_boundary_05185(self):
        value = "x" * 5185
        self.assertEqual(bounded_text(value, 5185), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5184)

    def test_boundary_05186(self):
        value = "x" * 5186
        self.assertEqual(bounded_text(value, 5186), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5185)

    def test_boundary_05187(self):
        value = "x" * 5187
        self.assertEqual(bounded_text(value, 5187), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5186)

    def test_boundary_05188(self):
        value = "x" * 5188
        self.assertEqual(bounded_text(value, 5188), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5187)

    def test_boundary_05189(self):
        value = "x" * 5189
        self.assertEqual(bounded_text(value, 5189), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5188)

    def test_boundary_05190(self):
        value = "x" * 5190
        self.assertEqual(bounded_text(value, 5190), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5189)

    def test_boundary_05191(self):
        value = "x" * 5191
        self.assertEqual(bounded_text(value, 5191), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5190)

    def test_boundary_05192(self):
        value = "x" * 5192
        self.assertEqual(bounded_text(value, 5192), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5191)

    def test_boundary_05193(self):
        value = "x" * 5193
        self.assertEqual(bounded_text(value, 5193), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5192)

    def test_boundary_05194(self):
        value = "x" * 5194
        self.assertEqual(bounded_text(value, 5194), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5193)

    def test_boundary_05195(self):
        value = "x" * 5195
        self.assertEqual(bounded_text(value, 5195), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5194)

    def test_boundary_05196(self):
        value = "x" * 5196
        self.assertEqual(bounded_text(value, 5196), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5195)

    def test_boundary_05197(self):
        value = "x" * 5197
        self.assertEqual(bounded_text(value, 5197), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5196)

    def test_boundary_05198(self):
        value = "x" * 5198
        self.assertEqual(bounded_text(value, 5198), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5197)

    def test_boundary_05199(self):
        value = "x" * 5199
        self.assertEqual(bounded_text(value, 5199), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5198)

    def test_boundary_05200(self):
        value = "x" * 5200
        self.assertEqual(bounded_text(value, 5200), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5199)

