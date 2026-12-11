"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_05201(self):
        value = "x" * 5201
        self.assertEqual(bounded_text(value, 5201), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5200)

    def test_boundary_05202(self):
        value = "x" * 5202
        self.assertEqual(bounded_text(value, 5202), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5201)

    def test_boundary_05203(self):
        value = "x" * 5203
        self.assertEqual(bounded_text(value, 5203), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5202)

    def test_boundary_05204(self):
        value = "x" * 5204
        self.assertEqual(bounded_text(value, 5204), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5203)

    def test_boundary_05205(self):
        value = "x" * 5205
        self.assertEqual(bounded_text(value, 5205), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5204)

    def test_boundary_05206(self):
        value = "x" * 5206
        self.assertEqual(bounded_text(value, 5206), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5205)

    def test_boundary_05207(self):
        value = "x" * 5207
        self.assertEqual(bounded_text(value, 5207), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5206)

    def test_boundary_05208(self):
        value = "x" * 5208
        self.assertEqual(bounded_text(value, 5208), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5207)

    def test_boundary_05209(self):
        value = "x" * 5209
        self.assertEqual(bounded_text(value, 5209), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5208)

    def test_boundary_05210(self):
        value = "x" * 5210
        self.assertEqual(bounded_text(value, 5210), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5209)

    def test_boundary_05211(self):
        value = "x" * 5211
        self.assertEqual(bounded_text(value, 5211), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5210)

    def test_boundary_05212(self):
        value = "x" * 5212
        self.assertEqual(bounded_text(value, 5212), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5211)

    def test_boundary_05213(self):
        value = "x" * 5213
        self.assertEqual(bounded_text(value, 5213), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5212)

    def test_boundary_05214(self):
        value = "x" * 5214
        self.assertEqual(bounded_text(value, 5214), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5213)

    def test_boundary_05215(self):
        value = "x" * 5215
        self.assertEqual(bounded_text(value, 5215), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5214)

    def test_boundary_05216(self):
        value = "x" * 5216
        self.assertEqual(bounded_text(value, 5216), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5215)

    def test_boundary_05217(self):
        value = "x" * 5217
        self.assertEqual(bounded_text(value, 5217), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5216)

    def test_boundary_05218(self):
        value = "x" * 5218
        self.assertEqual(bounded_text(value, 5218), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5217)

    def test_boundary_05219(self):
        value = "x" * 5219
        self.assertEqual(bounded_text(value, 5219), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5218)

    def test_boundary_05220(self):
        value = "x" * 5220
        self.assertEqual(bounded_text(value, 5220), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5219)

    def test_boundary_05221(self):
        value = "x" * 5221
        self.assertEqual(bounded_text(value, 5221), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5220)

    def test_boundary_05222(self):
        value = "x" * 5222
        self.assertEqual(bounded_text(value, 5222), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5221)

    def test_boundary_05223(self):
        value = "x" * 5223
        self.assertEqual(bounded_text(value, 5223), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5222)

    def test_boundary_05224(self):
        value = "x" * 5224
        self.assertEqual(bounded_text(value, 5224), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5223)

    def test_boundary_05225(self):
        value = "x" * 5225
        self.assertEqual(bounded_text(value, 5225), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5224)

    def test_boundary_05226(self):
        value = "x" * 5226
        self.assertEqual(bounded_text(value, 5226), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5225)

    def test_boundary_05227(self):
        value = "x" * 5227
        self.assertEqual(bounded_text(value, 5227), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5226)

    def test_boundary_05228(self):
        value = "x" * 5228
        self.assertEqual(bounded_text(value, 5228), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5227)

    def test_boundary_05229(self):
        value = "x" * 5229
        self.assertEqual(bounded_text(value, 5229), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5228)

    def test_boundary_05230(self):
        value = "x" * 5230
        self.assertEqual(bounded_text(value, 5230), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5229)

    def test_boundary_05231(self):
        value = "x" * 5231
        self.assertEqual(bounded_text(value, 5231), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5230)

    def test_boundary_05232(self):
        value = "x" * 5232
        self.assertEqual(bounded_text(value, 5232), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5231)

    def test_boundary_05233(self):
        value = "x" * 5233
        self.assertEqual(bounded_text(value, 5233), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5232)

    def test_boundary_05234(self):
        value = "x" * 5234
        self.assertEqual(bounded_text(value, 5234), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5233)

    def test_boundary_05235(self):
        value = "x" * 5235
        self.assertEqual(bounded_text(value, 5235), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5234)

    def test_boundary_05236(self):
        value = "x" * 5236
        self.assertEqual(bounded_text(value, 5236), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5235)

    def test_boundary_05237(self):
        value = "x" * 5237
        self.assertEqual(bounded_text(value, 5237), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5236)

    def test_boundary_05238(self):
        value = "x" * 5238
        self.assertEqual(bounded_text(value, 5238), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5237)

    def test_boundary_05239(self):
        value = "x" * 5239
        self.assertEqual(bounded_text(value, 5239), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5238)

    def test_boundary_05240(self):
        value = "x" * 5240
        self.assertEqual(bounded_text(value, 5240), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5239)

    def test_boundary_05241(self):
        value = "x" * 5241
        self.assertEqual(bounded_text(value, 5241), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5240)

    def test_boundary_05242(self):
        value = "x" * 5242
        self.assertEqual(bounded_text(value, 5242), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5241)

    def test_boundary_05243(self):
        value = "x" * 5243
        self.assertEqual(bounded_text(value, 5243), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5242)

    def test_boundary_05244(self):
        value = "x" * 5244
        self.assertEqual(bounded_text(value, 5244), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5243)

    def test_boundary_05245(self):
        value = "x" * 5245
        self.assertEqual(bounded_text(value, 5245), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5244)

    def test_boundary_05246(self):
        value = "x" * 5246
        self.assertEqual(bounded_text(value, 5246), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5245)

    def test_boundary_05247(self):
        value = "x" * 5247
        self.assertEqual(bounded_text(value, 5247), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5246)

    def test_boundary_05248(self):
        value = "x" * 5248
        self.assertEqual(bounded_text(value, 5248), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5247)

    def test_boundary_05249(self):
        value = "x" * 5249
        self.assertEqual(bounded_text(value, 5249), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5248)

    def test_boundary_05250(self):
        value = "x" * 5250
        self.assertEqual(bounded_text(value, 5250), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5249)

    def test_boundary_05251(self):
        value = "x" * 5251
        self.assertEqual(bounded_text(value, 5251), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5250)

    def test_boundary_05252(self):
        value = "x" * 5252
        self.assertEqual(bounded_text(value, 5252), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5251)

    def test_boundary_05253(self):
        value = "x" * 5253
        self.assertEqual(bounded_text(value, 5253), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5252)

    def test_boundary_05254(self):
        value = "x" * 5254
        self.assertEqual(bounded_text(value, 5254), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5253)

    def test_boundary_05255(self):
        value = "x" * 5255
        self.assertEqual(bounded_text(value, 5255), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5254)

    def test_boundary_05256(self):
        value = "x" * 5256
        self.assertEqual(bounded_text(value, 5256), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5255)

    def test_boundary_05257(self):
        value = "x" * 5257
        self.assertEqual(bounded_text(value, 5257), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5256)

    def test_boundary_05258(self):
        value = "x" * 5258
        self.assertEqual(bounded_text(value, 5258), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5257)

    def test_boundary_05259(self):
        value = "x" * 5259
        self.assertEqual(bounded_text(value, 5259), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5258)

    def test_boundary_05260(self):
        value = "x" * 5260
        self.assertEqual(bounded_text(value, 5260), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5259)

    def test_boundary_05261(self):
        value = "x" * 5261
        self.assertEqual(bounded_text(value, 5261), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5260)

    def test_boundary_05262(self):
        value = "x" * 5262
        self.assertEqual(bounded_text(value, 5262), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5261)

    def test_boundary_05263(self):
        value = "x" * 5263
        self.assertEqual(bounded_text(value, 5263), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5262)

    def test_boundary_05264(self):
        value = "x" * 5264
        self.assertEqual(bounded_text(value, 5264), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5263)

    def test_boundary_05265(self):
        value = "x" * 5265
        self.assertEqual(bounded_text(value, 5265), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5264)

    def test_boundary_05266(self):
        value = "x" * 5266
        self.assertEqual(bounded_text(value, 5266), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5265)

    def test_boundary_05267(self):
        value = "x" * 5267
        self.assertEqual(bounded_text(value, 5267), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5266)

    def test_boundary_05268(self):
        value = "x" * 5268
        self.assertEqual(bounded_text(value, 5268), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5267)

    def test_boundary_05269(self):
        value = "x" * 5269
        self.assertEqual(bounded_text(value, 5269), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5268)

    def test_boundary_05270(self):
        value = "x" * 5270
        self.assertEqual(bounded_text(value, 5270), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5269)

    def test_boundary_05271(self):
        value = "x" * 5271
        self.assertEqual(bounded_text(value, 5271), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5270)

    def test_boundary_05272(self):
        value = "x" * 5272
        self.assertEqual(bounded_text(value, 5272), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5271)

    def test_boundary_05273(self):
        value = "x" * 5273
        self.assertEqual(bounded_text(value, 5273), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5272)

    def test_boundary_05274(self):
        value = "x" * 5274
        self.assertEqual(bounded_text(value, 5274), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5273)

    def test_boundary_05275(self):
        value = "x" * 5275
        self.assertEqual(bounded_text(value, 5275), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5274)

    def test_boundary_05276(self):
        value = "x" * 5276
        self.assertEqual(bounded_text(value, 5276), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5275)

    def test_boundary_05277(self):
        value = "x" * 5277
        self.assertEqual(bounded_text(value, 5277), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5276)

    def test_boundary_05278(self):
        value = "x" * 5278
        self.assertEqual(bounded_text(value, 5278), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5277)

    def test_boundary_05279(self):
        value = "x" * 5279
        self.assertEqual(bounded_text(value, 5279), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5278)

    def test_boundary_05280(self):
        value = "x" * 5280
        self.assertEqual(bounded_text(value, 5280), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5279)

    def test_boundary_05281(self):
        value = "x" * 5281
        self.assertEqual(bounded_text(value, 5281), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5280)

    def test_boundary_05282(self):
        value = "x" * 5282
        self.assertEqual(bounded_text(value, 5282), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5281)

    def test_boundary_05283(self):
        value = "x" * 5283
        self.assertEqual(bounded_text(value, 5283), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5282)

    def test_boundary_05284(self):
        value = "x" * 5284
        self.assertEqual(bounded_text(value, 5284), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5283)

    def test_boundary_05285(self):
        value = "x" * 5285
        self.assertEqual(bounded_text(value, 5285), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5284)

    def test_boundary_05286(self):
        value = "x" * 5286
        self.assertEqual(bounded_text(value, 5286), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5285)

    def test_boundary_05287(self):
        value = "x" * 5287
        self.assertEqual(bounded_text(value, 5287), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5286)

    def test_boundary_05288(self):
        value = "x" * 5288
        self.assertEqual(bounded_text(value, 5288), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5287)

    def test_boundary_05289(self):
        value = "x" * 5289
        self.assertEqual(bounded_text(value, 5289), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5288)

    def test_boundary_05290(self):
        value = "x" * 5290
        self.assertEqual(bounded_text(value, 5290), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5289)

    def test_boundary_05291(self):
        value = "x" * 5291
        self.assertEqual(bounded_text(value, 5291), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5290)

    def test_boundary_05292(self):
        value = "x" * 5292
        self.assertEqual(bounded_text(value, 5292), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5291)

    def test_boundary_05293(self):
        value = "x" * 5293
        self.assertEqual(bounded_text(value, 5293), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5292)

    def test_boundary_05294(self):
        value = "x" * 5294
        self.assertEqual(bounded_text(value, 5294), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5293)

    def test_boundary_05295(self):
        value = "x" * 5295
        self.assertEqual(bounded_text(value, 5295), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5294)

    def test_boundary_05296(self):
        value = "x" * 5296
        self.assertEqual(bounded_text(value, 5296), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5295)

    def test_boundary_05297(self):
        value = "x" * 5297
        self.assertEqual(bounded_text(value, 5297), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5296)

    def test_boundary_05298(self):
        value = "x" * 5298
        self.assertEqual(bounded_text(value, 5298), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5297)

    def test_boundary_05299(self):
        value = "x" * 5299
        self.assertEqual(bounded_text(value, 5299), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5298)

    def test_boundary_05300(self):
        value = "x" * 5300
        self.assertEqual(bounded_text(value, 5300), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5299)

    def test_boundary_05301(self):
        value = "x" * 5301
        self.assertEqual(bounded_text(value, 5301), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5300)

    def test_boundary_05302(self):
        value = "x" * 5302
        self.assertEqual(bounded_text(value, 5302), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5301)

    def test_boundary_05303(self):
        value = "x" * 5303
        self.assertEqual(bounded_text(value, 5303), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5302)

    def test_boundary_05304(self):
        value = "x" * 5304
        self.assertEqual(bounded_text(value, 5304), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5303)

    def test_boundary_05305(self):
        value = "x" * 5305
        self.assertEqual(bounded_text(value, 5305), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5304)

    def test_boundary_05306(self):
        value = "x" * 5306
        self.assertEqual(bounded_text(value, 5306), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5305)

    def test_boundary_05307(self):
        value = "x" * 5307
        self.assertEqual(bounded_text(value, 5307), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5306)

    def test_boundary_05308(self):
        value = "x" * 5308
        self.assertEqual(bounded_text(value, 5308), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5307)

    def test_boundary_05309(self):
        value = "x" * 5309
        self.assertEqual(bounded_text(value, 5309), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5308)

    def test_boundary_05310(self):
        value = "x" * 5310
        self.assertEqual(bounded_text(value, 5310), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5309)

    def test_boundary_05311(self):
        value = "x" * 5311
        self.assertEqual(bounded_text(value, 5311), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5310)

    def test_boundary_05312(self):
        value = "x" * 5312
        self.assertEqual(bounded_text(value, 5312), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5311)

    def test_boundary_05313(self):
        value = "x" * 5313
        self.assertEqual(bounded_text(value, 5313), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5312)

    def test_boundary_05314(self):
        value = "x" * 5314
        self.assertEqual(bounded_text(value, 5314), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5313)

    def test_boundary_05315(self):
        value = "x" * 5315
        self.assertEqual(bounded_text(value, 5315), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5314)

    def test_boundary_05316(self):
        value = "x" * 5316
        self.assertEqual(bounded_text(value, 5316), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5315)

    def test_boundary_05317(self):
        value = "x" * 5317
        self.assertEqual(bounded_text(value, 5317), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5316)

    def test_boundary_05318(self):
        value = "x" * 5318
        self.assertEqual(bounded_text(value, 5318), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5317)

    def test_boundary_05319(self):
        value = "x" * 5319
        self.assertEqual(bounded_text(value, 5319), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5318)

    def test_boundary_05320(self):
        value = "x" * 5320
        self.assertEqual(bounded_text(value, 5320), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5319)

    def test_boundary_05321(self):
        value = "x" * 5321
        self.assertEqual(bounded_text(value, 5321), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5320)

    def test_boundary_05322(self):
        value = "x" * 5322
        self.assertEqual(bounded_text(value, 5322), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5321)

    def test_boundary_05323(self):
        value = "x" * 5323
        self.assertEqual(bounded_text(value, 5323), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5322)

    def test_boundary_05324(self):
        value = "x" * 5324
        self.assertEqual(bounded_text(value, 5324), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5323)

    def test_boundary_05325(self):
        value = "x" * 5325
        self.assertEqual(bounded_text(value, 5325), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5324)

    def test_boundary_05326(self):
        value = "x" * 5326
        self.assertEqual(bounded_text(value, 5326), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5325)

    def test_boundary_05327(self):
        value = "x" * 5327
        self.assertEqual(bounded_text(value, 5327), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5326)

    def test_boundary_05328(self):
        value = "x" * 5328
        self.assertEqual(bounded_text(value, 5328), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5327)

    def test_boundary_05329(self):
        value = "x" * 5329
        self.assertEqual(bounded_text(value, 5329), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5328)

    def test_boundary_05330(self):
        value = "x" * 5330
        self.assertEqual(bounded_text(value, 5330), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5329)

    def test_boundary_05331(self):
        value = "x" * 5331
        self.assertEqual(bounded_text(value, 5331), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5330)

    def test_boundary_05332(self):
        value = "x" * 5332
        self.assertEqual(bounded_text(value, 5332), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5331)

    def test_boundary_05333(self):
        value = "x" * 5333
        self.assertEqual(bounded_text(value, 5333), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5332)

    def test_boundary_05334(self):
        value = "x" * 5334
        self.assertEqual(bounded_text(value, 5334), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5333)

    def test_boundary_05335(self):
        value = "x" * 5335
        self.assertEqual(bounded_text(value, 5335), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5334)

    def test_boundary_05336(self):
        value = "x" * 5336
        self.assertEqual(bounded_text(value, 5336), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5335)

    def test_boundary_05337(self):
        value = "x" * 5337
        self.assertEqual(bounded_text(value, 5337), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5336)

    def test_boundary_05338(self):
        value = "x" * 5338
        self.assertEqual(bounded_text(value, 5338), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5337)

    def test_boundary_05339(self):
        value = "x" * 5339
        self.assertEqual(bounded_text(value, 5339), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5338)

    def test_boundary_05340(self):
        value = "x" * 5340
        self.assertEqual(bounded_text(value, 5340), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5339)

    def test_boundary_05341(self):
        value = "x" * 5341
        self.assertEqual(bounded_text(value, 5341), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5340)

    def test_boundary_05342(self):
        value = "x" * 5342
        self.assertEqual(bounded_text(value, 5342), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5341)

    def test_boundary_05343(self):
        value = "x" * 5343
        self.assertEqual(bounded_text(value, 5343), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5342)

    def test_boundary_05344(self):
        value = "x" * 5344
        self.assertEqual(bounded_text(value, 5344), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5343)

    def test_boundary_05345(self):
        value = "x" * 5345
        self.assertEqual(bounded_text(value, 5345), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5344)

    def test_boundary_05346(self):
        value = "x" * 5346
        self.assertEqual(bounded_text(value, 5346), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5345)

    def test_boundary_05347(self):
        value = "x" * 5347
        self.assertEqual(bounded_text(value, 5347), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5346)

    def test_boundary_05348(self):
        value = "x" * 5348
        self.assertEqual(bounded_text(value, 5348), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5347)

    def test_boundary_05349(self):
        value = "x" * 5349
        self.assertEqual(bounded_text(value, 5349), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5348)

    def test_boundary_05350(self):
        value = "x" * 5350
        self.assertEqual(bounded_text(value, 5350), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5349)

    def test_boundary_05351(self):
        value = "x" * 5351
        self.assertEqual(bounded_text(value, 5351), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5350)

    def test_boundary_05352(self):
        value = "x" * 5352
        self.assertEqual(bounded_text(value, 5352), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5351)

    def test_boundary_05353(self):
        value = "x" * 5353
        self.assertEqual(bounded_text(value, 5353), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5352)

    def test_boundary_05354(self):
        value = "x" * 5354
        self.assertEqual(bounded_text(value, 5354), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5353)

    def test_boundary_05355(self):
        value = "x" * 5355
        self.assertEqual(bounded_text(value, 5355), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5354)

    def test_boundary_05356(self):
        value = "x" * 5356
        self.assertEqual(bounded_text(value, 5356), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5355)

    def test_boundary_05357(self):
        value = "x" * 5357
        self.assertEqual(bounded_text(value, 5357), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5356)

    def test_boundary_05358(self):
        value = "x" * 5358
        self.assertEqual(bounded_text(value, 5358), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5357)

    def test_boundary_05359(self):
        value = "x" * 5359
        self.assertEqual(bounded_text(value, 5359), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5358)

    def test_boundary_05360(self):
        value = "x" * 5360
        self.assertEqual(bounded_text(value, 5360), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5359)

    def test_boundary_05361(self):
        value = "x" * 5361
        self.assertEqual(bounded_text(value, 5361), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5360)

    def test_boundary_05362(self):
        value = "x" * 5362
        self.assertEqual(bounded_text(value, 5362), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5361)

    def test_boundary_05363(self):
        value = "x" * 5363
        self.assertEqual(bounded_text(value, 5363), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5362)

    def test_boundary_05364(self):
        value = "x" * 5364
        self.assertEqual(bounded_text(value, 5364), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5363)

    def test_boundary_05365(self):
        value = "x" * 5365
        self.assertEqual(bounded_text(value, 5365), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5364)

    def test_boundary_05366(self):
        value = "x" * 5366
        self.assertEqual(bounded_text(value, 5366), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5365)

    def test_boundary_05367(self):
        value = "x" * 5367
        self.assertEqual(bounded_text(value, 5367), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5366)

    def test_boundary_05368(self):
        value = "x" * 5368
        self.assertEqual(bounded_text(value, 5368), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5367)

    def test_boundary_05369(self):
        value = "x" * 5369
        self.assertEqual(bounded_text(value, 5369), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5368)

    def test_boundary_05370(self):
        value = "x" * 5370
        self.assertEqual(bounded_text(value, 5370), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5369)

    def test_boundary_05371(self):
        value = "x" * 5371
        self.assertEqual(bounded_text(value, 5371), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5370)

    def test_boundary_05372(self):
        value = "x" * 5372
        self.assertEqual(bounded_text(value, 5372), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5371)

    def test_boundary_05373(self):
        value = "x" * 5373
        self.assertEqual(bounded_text(value, 5373), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5372)

    def test_boundary_05374(self):
        value = "x" * 5374
        self.assertEqual(bounded_text(value, 5374), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5373)

    def test_boundary_05375(self):
        value = "x" * 5375
        self.assertEqual(bounded_text(value, 5375), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5374)

    def test_boundary_05376(self):
        value = "x" * 5376
        self.assertEqual(bounded_text(value, 5376), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5375)

    def test_boundary_05377(self):
        value = "x" * 5377
        self.assertEqual(bounded_text(value, 5377), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5376)

    def test_boundary_05378(self):
        value = "x" * 5378
        self.assertEqual(bounded_text(value, 5378), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5377)

    def test_boundary_05379(self):
        value = "x" * 5379
        self.assertEqual(bounded_text(value, 5379), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5378)

    def test_boundary_05380(self):
        value = "x" * 5380
        self.assertEqual(bounded_text(value, 5380), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5379)

    def test_boundary_05381(self):
        value = "x" * 5381
        self.assertEqual(bounded_text(value, 5381), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5380)

    def test_boundary_05382(self):
        value = "x" * 5382
        self.assertEqual(bounded_text(value, 5382), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5381)

    def test_boundary_05383(self):
        value = "x" * 5383
        self.assertEqual(bounded_text(value, 5383), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5382)

    def test_boundary_05384(self):
        value = "x" * 5384
        self.assertEqual(bounded_text(value, 5384), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5383)

    def test_boundary_05385(self):
        value = "x" * 5385
        self.assertEqual(bounded_text(value, 5385), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5384)

    def test_boundary_05386(self):
        value = "x" * 5386
        self.assertEqual(bounded_text(value, 5386), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5385)

    def test_boundary_05387(self):
        value = "x" * 5387
        self.assertEqual(bounded_text(value, 5387), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5386)

    def test_boundary_05388(self):
        value = "x" * 5388
        self.assertEqual(bounded_text(value, 5388), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5387)

    def test_boundary_05389(self):
        value = "x" * 5389
        self.assertEqual(bounded_text(value, 5389), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5388)

    def test_boundary_05390(self):
        value = "x" * 5390
        self.assertEqual(bounded_text(value, 5390), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5389)

    def test_boundary_05391(self):
        value = "x" * 5391
        self.assertEqual(bounded_text(value, 5391), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5390)

    def test_boundary_05392(self):
        value = "x" * 5392
        self.assertEqual(bounded_text(value, 5392), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5391)

    def test_boundary_05393(self):
        value = "x" * 5393
        self.assertEqual(bounded_text(value, 5393), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5392)

    def test_boundary_05394(self):
        value = "x" * 5394
        self.assertEqual(bounded_text(value, 5394), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5393)

    def test_boundary_05395(self):
        value = "x" * 5395
        self.assertEqual(bounded_text(value, 5395), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5394)

    def test_boundary_05396(self):
        value = "x" * 5396
        self.assertEqual(bounded_text(value, 5396), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5395)

    def test_boundary_05397(self):
        value = "x" * 5397
        self.assertEqual(bounded_text(value, 5397), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5396)

    def test_boundary_05398(self):
        value = "x" * 5398
        self.assertEqual(bounded_text(value, 5398), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5397)

    def test_boundary_05399(self):
        value = "x" * 5399
        self.assertEqual(bounded_text(value, 5399), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5398)

    def test_boundary_05400(self):
        value = "x" * 5400
        self.assertEqual(bounded_text(value, 5400), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5399)

    def test_boundary_05401(self):
        value = "x" * 5401
        self.assertEqual(bounded_text(value, 5401), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5400)

    def test_boundary_05402(self):
        value = "x" * 5402
        self.assertEqual(bounded_text(value, 5402), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5401)

    def test_boundary_05403(self):
        value = "x" * 5403
        self.assertEqual(bounded_text(value, 5403), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5402)

    def test_boundary_05404(self):
        value = "x" * 5404
        self.assertEqual(bounded_text(value, 5404), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5403)

    def test_boundary_05405(self):
        value = "x" * 5405
        self.assertEqual(bounded_text(value, 5405), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5404)

    def test_boundary_05406(self):
        value = "x" * 5406
        self.assertEqual(bounded_text(value, 5406), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5405)

    def test_boundary_05407(self):
        value = "x" * 5407
        self.assertEqual(bounded_text(value, 5407), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5406)

    def test_boundary_05408(self):
        value = "x" * 5408
        self.assertEqual(bounded_text(value, 5408), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5407)

    def test_boundary_05409(self):
        value = "x" * 5409
        self.assertEqual(bounded_text(value, 5409), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5408)

    def test_boundary_05410(self):
        value = "x" * 5410
        self.assertEqual(bounded_text(value, 5410), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5409)

    def test_boundary_05411(self):
        value = "x" * 5411
        self.assertEqual(bounded_text(value, 5411), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5410)

    def test_boundary_05412(self):
        value = "x" * 5412
        self.assertEqual(bounded_text(value, 5412), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5411)

    def test_boundary_05413(self):
        value = "x" * 5413
        self.assertEqual(bounded_text(value, 5413), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5412)

    def test_boundary_05414(self):
        value = "x" * 5414
        self.assertEqual(bounded_text(value, 5414), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5413)

    def test_boundary_05415(self):
        value = "x" * 5415
        self.assertEqual(bounded_text(value, 5415), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5414)

    def test_boundary_05416(self):
        value = "x" * 5416
        self.assertEqual(bounded_text(value, 5416), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5415)

    def test_boundary_05417(self):
        value = "x" * 5417
        self.assertEqual(bounded_text(value, 5417), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5416)

    def test_boundary_05418(self):
        value = "x" * 5418
        self.assertEqual(bounded_text(value, 5418), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5417)

    def test_boundary_05419(self):
        value = "x" * 5419
        self.assertEqual(bounded_text(value, 5419), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5418)

    def test_boundary_05420(self):
        value = "x" * 5420
        self.assertEqual(bounded_text(value, 5420), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5419)

    def test_boundary_05421(self):
        value = "x" * 5421
        self.assertEqual(bounded_text(value, 5421), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5420)

    def test_boundary_05422(self):
        value = "x" * 5422
        self.assertEqual(bounded_text(value, 5422), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5421)

    def test_boundary_05423(self):
        value = "x" * 5423
        self.assertEqual(bounded_text(value, 5423), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5422)

    def test_boundary_05424(self):
        value = "x" * 5424
        self.assertEqual(bounded_text(value, 5424), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5423)

    def test_boundary_05425(self):
        value = "x" * 5425
        self.assertEqual(bounded_text(value, 5425), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5424)

    def test_boundary_05426(self):
        value = "x" * 5426
        self.assertEqual(bounded_text(value, 5426), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5425)

    def test_boundary_05427(self):
        value = "x" * 5427
        self.assertEqual(bounded_text(value, 5427), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5426)

    def test_boundary_05428(self):
        value = "x" * 5428
        self.assertEqual(bounded_text(value, 5428), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5427)

    def test_boundary_05429(self):
        value = "x" * 5429
        self.assertEqual(bounded_text(value, 5429), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5428)

    def test_boundary_05430(self):
        value = "x" * 5430
        self.assertEqual(bounded_text(value, 5430), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5429)

    def test_boundary_05431(self):
        value = "x" * 5431
        self.assertEqual(bounded_text(value, 5431), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5430)

    def test_boundary_05432(self):
        value = "x" * 5432
        self.assertEqual(bounded_text(value, 5432), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5431)

    def test_boundary_05433(self):
        value = "x" * 5433
        self.assertEqual(bounded_text(value, 5433), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5432)

    def test_boundary_05434(self):
        value = "x" * 5434
        self.assertEqual(bounded_text(value, 5434), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5433)

    def test_boundary_05435(self):
        value = "x" * 5435
        self.assertEqual(bounded_text(value, 5435), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5434)

    def test_boundary_05436(self):
        value = "x" * 5436
        self.assertEqual(bounded_text(value, 5436), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5435)

    def test_boundary_05437(self):
        value = "x" * 5437
        self.assertEqual(bounded_text(value, 5437), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5436)

    def test_boundary_05438(self):
        value = "x" * 5438
        self.assertEqual(bounded_text(value, 5438), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5437)

    def test_boundary_05439(self):
        value = "x" * 5439
        self.assertEqual(bounded_text(value, 5439), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5438)

    def test_boundary_05440(self):
        value = "x" * 5440
        self.assertEqual(bounded_text(value, 5440), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5439)

    def test_boundary_05441(self):
        value = "x" * 5441
        self.assertEqual(bounded_text(value, 5441), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5440)

    def test_boundary_05442(self):
        value = "x" * 5442
        self.assertEqual(bounded_text(value, 5442), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5441)

    def test_boundary_05443(self):
        value = "x" * 5443
        self.assertEqual(bounded_text(value, 5443), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5442)

    def test_boundary_05444(self):
        value = "x" * 5444
        self.assertEqual(bounded_text(value, 5444), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5443)

    def test_boundary_05445(self):
        value = "x" * 5445
        self.assertEqual(bounded_text(value, 5445), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5444)

    def test_boundary_05446(self):
        value = "x" * 5446
        self.assertEqual(bounded_text(value, 5446), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5445)

    def test_boundary_05447(self):
        value = "x" * 5447
        self.assertEqual(bounded_text(value, 5447), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5446)

    def test_boundary_05448(self):
        value = "x" * 5448
        self.assertEqual(bounded_text(value, 5448), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5447)

    def test_boundary_05449(self):
        value = "x" * 5449
        self.assertEqual(bounded_text(value, 5449), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5448)

    def test_boundary_05450(self):
        value = "x" * 5450
        self.assertEqual(bounded_text(value, 5450), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5449)

    def test_boundary_05451(self):
        value = "x" * 5451
        self.assertEqual(bounded_text(value, 5451), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5450)

    def test_boundary_05452(self):
        value = "x" * 5452
        self.assertEqual(bounded_text(value, 5452), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5451)

    def test_boundary_05453(self):
        value = "x" * 5453
        self.assertEqual(bounded_text(value, 5453), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5452)

    def test_boundary_05454(self):
        value = "x" * 5454
        self.assertEqual(bounded_text(value, 5454), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5453)

    def test_boundary_05455(self):
        value = "x" * 5455
        self.assertEqual(bounded_text(value, 5455), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5454)

    def test_boundary_05456(self):
        value = "x" * 5456
        self.assertEqual(bounded_text(value, 5456), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5455)

    def test_boundary_05457(self):
        value = "x" * 5457
        self.assertEqual(bounded_text(value, 5457), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5456)

    def test_boundary_05458(self):
        value = "x" * 5458
        self.assertEqual(bounded_text(value, 5458), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5457)

    def test_boundary_05459(self):
        value = "x" * 5459
        self.assertEqual(bounded_text(value, 5459), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5458)

    def test_boundary_05460(self):
        value = "x" * 5460
        self.assertEqual(bounded_text(value, 5460), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5459)

    def test_boundary_05461(self):
        value = "x" * 5461
        self.assertEqual(bounded_text(value, 5461), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5460)

    def test_boundary_05462(self):
        value = "x" * 5462
        self.assertEqual(bounded_text(value, 5462), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5461)

    def test_boundary_05463(self):
        value = "x" * 5463
        self.assertEqual(bounded_text(value, 5463), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5462)

    def test_boundary_05464(self):
        value = "x" * 5464
        self.assertEqual(bounded_text(value, 5464), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5463)

    def test_boundary_05465(self):
        value = "x" * 5465
        self.assertEqual(bounded_text(value, 5465), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5464)

    def test_boundary_05466(self):
        value = "x" * 5466
        self.assertEqual(bounded_text(value, 5466), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5465)

    def test_boundary_05467(self):
        value = "x" * 5467
        self.assertEqual(bounded_text(value, 5467), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5466)

    def test_boundary_05468(self):
        value = "x" * 5468
        self.assertEqual(bounded_text(value, 5468), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5467)

    def test_boundary_05469(self):
        value = "x" * 5469
        self.assertEqual(bounded_text(value, 5469), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5468)

    def test_boundary_05470(self):
        value = "x" * 5470
        self.assertEqual(bounded_text(value, 5470), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5469)

    def test_boundary_05471(self):
        value = "x" * 5471
        self.assertEqual(bounded_text(value, 5471), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5470)

    def test_boundary_05472(self):
        value = "x" * 5472
        self.assertEqual(bounded_text(value, 5472), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5471)

    def test_boundary_05473(self):
        value = "x" * 5473
        self.assertEqual(bounded_text(value, 5473), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5472)

    def test_boundary_05474(self):
        value = "x" * 5474
        self.assertEqual(bounded_text(value, 5474), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5473)

    def test_boundary_05475(self):
        value = "x" * 5475
        self.assertEqual(bounded_text(value, 5475), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5474)

    def test_boundary_05476(self):
        value = "x" * 5476
        self.assertEqual(bounded_text(value, 5476), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5475)

    def test_boundary_05477(self):
        value = "x" * 5477
        self.assertEqual(bounded_text(value, 5477), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5476)

    def test_boundary_05478(self):
        value = "x" * 5478
        self.assertEqual(bounded_text(value, 5478), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5477)

    def test_boundary_05479(self):
        value = "x" * 5479
        self.assertEqual(bounded_text(value, 5479), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5478)

    def test_boundary_05480(self):
        value = "x" * 5480
        self.assertEqual(bounded_text(value, 5480), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5479)

    def test_boundary_05481(self):
        value = "x" * 5481
        self.assertEqual(bounded_text(value, 5481), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5480)

    def test_boundary_05482(self):
        value = "x" * 5482
        self.assertEqual(bounded_text(value, 5482), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5481)

    def test_boundary_05483(self):
        value = "x" * 5483
        self.assertEqual(bounded_text(value, 5483), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5482)

    def test_boundary_05484(self):
        value = "x" * 5484
        self.assertEqual(bounded_text(value, 5484), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5483)

    def test_boundary_05485(self):
        value = "x" * 5485
        self.assertEqual(bounded_text(value, 5485), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5484)

    def test_boundary_05486(self):
        value = "x" * 5486
        self.assertEqual(bounded_text(value, 5486), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5485)

    def test_boundary_05487(self):
        value = "x" * 5487
        self.assertEqual(bounded_text(value, 5487), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5486)

    def test_boundary_05488(self):
        value = "x" * 5488
        self.assertEqual(bounded_text(value, 5488), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5487)

    def test_boundary_05489(self):
        value = "x" * 5489
        self.assertEqual(bounded_text(value, 5489), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5488)

    def test_boundary_05490(self):
        value = "x" * 5490
        self.assertEqual(bounded_text(value, 5490), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5489)

    def test_boundary_05491(self):
        value = "x" * 5491
        self.assertEqual(bounded_text(value, 5491), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5490)

    def test_boundary_05492(self):
        value = "x" * 5492
        self.assertEqual(bounded_text(value, 5492), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5491)

    def test_boundary_05493(self):
        value = "x" * 5493
        self.assertEqual(bounded_text(value, 5493), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5492)

    def test_boundary_05494(self):
        value = "x" * 5494
        self.assertEqual(bounded_text(value, 5494), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5493)

    def test_boundary_05495(self):
        value = "x" * 5495
        self.assertEqual(bounded_text(value, 5495), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5494)

    def test_boundary_05496(self):
        value = "x" * 5496
        self.assertEqual(bounded_text(value, 5496), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5495)

    def test_boundary_05497(self):
        value = "x" * 5497
        self.assertEqual(bounded_text(value, 5497), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5496)

    def test_boundary_05498(self):
        value = "x" * 5498
        self.assertEqual(bounded_text(value, 5498), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5497)

    def test_boundary_05499(self):
        value = "x" * 5499
        self.assertEqual(bounded_text(value, 5499), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5498)

    def test_boundary_05500(self):
        value = "x" * 5500
        self.assertEqual(bounded_text(value, 5500), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5499)

    def test_boundary_05501(self):
        value = "x" * 5501
        self.assertEqual(bounded_text(value, 5501), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5500)

    def test_boundary_05502(self):
        value = "x" * 5502
        self.assertEqual(bounded_text(value, 5502), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5501)

    def test_boundary_05503(self):
        value = "x" * 5503
        self.assertEqual(bounded_text(value, 5503), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5502)

    def test_boundary_05504(self):
        value = "x" * 5504
        self.assertEqual(bounded_text(value, 5504), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5503)

    def test_boundary_05505(self):
        value = "x" * 5505
        self.assertEqual(bounded_text(value, 5505), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5504)

    def test_boundary_05506(self):
        value = "x" * 5506
        self.assertEqual(bounded_text(value, 5506), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5505)

    def test_boundary_05507(self):
        value = "x" * 5507
        self.assertEqual(bounded_text(value, 5507), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5506)

    def test_boundary_05508(self):
        value = "x" * 5508
        self.assertEqual(bounded_text(value, 5508), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5507)

    def test_boundary_05509(self):
        value = "x" * 5509
        self.assertEqual(bounded_text(value, 5509), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5508)

    def test_boundary_05510(self):
        value = "x" * 5510
        self.assertEqual(bounded_text(value, 5510), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5509)

    def test_boundary_05511(self):
        value = "x" * 5511
        self.assertEqual(bounded_text(value, 5511), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5510)

    def test_boundary_05512(self):
        value = "x" * 5512
        self.assertEqual(bounded_text(value, 5512), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5511)

    def test_boundary_05513(self):
        value = "x" * 5513
        self.assertEqual(bounded_text(value, 5513), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5512)

    def test_boundary_05514(self):
        value = "x" * 5514
        self.assertEqual(bounded_text(value, 5514), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5513)

    def test_boundary_05515(self):
        value = "x" * 5515
        self.assertEqual(bounded_text(value, 5515), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5514)

    def test_boundary_05516(self):
        value = "x" * 5516
        self.assertEqual(bounded_text(value, 5516), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5515)

    def test_boundary_05517(self):
        value = "x" * 5517
        self.assertEqual(bounded_text(value, 5517), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5516)

    def test_boundary_05518(self):
        value = "x" * 5518
        self.assertEqual(bounded_text(value, 5518), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5517)

    def test_boundary_05519(self):
        value = "x" * 5519
        self.assertEqual(bounded_text(value, 5519), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5518)

    def test_boundary_05520(self):
        value = "x" * 5520
        self.assertEqual(bounded_text(value, 5520), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5519)

    def test_boundary_05521(self):
        value = "x" * 5521
        self.assertEqual(bounded_text(value, 5521), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5520)

    def test_boundary_05522(self):
        value = "x" * 5522
        self.assertEqual(bounded_text(value, 5522), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5521)

    def test_boundary_05523(self):
        value = "x" * 5523
        self.assertEqual(bounded_text(value, 5523), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5522)

    def test_boundary_05524(self):
        value = "x" * 5524
        self.assertEqual(bounded_text(value, 5524), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5523)

    def test_boundary_05525(self):
        value = "x" * 5525
        self.assertEqual(bounded_text(value, 5525), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5524)

    def test_boundary_05526(self):
        value = "x" * 5526
        self.assertEqual(bounded_text(value, 5526), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5525)

    def test_boundary_05527(self):
        value = "x" * 5527
        self.assertEqual(bounded_text(value, 5527), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5526)

    def test_boundary_05528(self):
        value = "x" * 5528
        self.assertEqual(bounded_text(value, 5528), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5527)

    def test_boundary_05529(self):
        value = "x" * 5529
        self.assertEqual(bounded_text(value, 5529), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5528)

    def test_boundary_05530(self):
        value = "x" * 5530
        self.assertEqual(bounded_text(value, 5530), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5529)

    def test_boundary_05531(self):
        value = "x" * 5531
        self.assertEqual(bounded_text(value, 5531), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5530)

    def test_boundary_05532(self):
        value = "x" * 5532
        self.assertEqual(bounded_text(value, 5532), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5531)

    def test_boundary_05533(self):
        value = "x" * 5533
        self.assertEqual(bounded_text(value, 5533), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5532)

    def test_boundary_05534(self):
        value = "x" * 5534
        self.assertEqual(bounded_text(value, 5534), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5533)

    def test_boundary_05535(self):
        value = "x" * 5535
        self.assertEqual(bounded_text(value, 5535), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5534)

    def test_boundary_05536(self):
        value = "x" * 5536
        self.assertEqual(bounded_text(value, 5536), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5535)

    def test_boundary_05537(self):
        value = "x" * 5537
        self.assertEqual(bounded_text(value, 5537), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5536)

    def test_boundary_05538(self):
        value = "x" * 5538
        self.assertEqual(bounded_text(value, 5538), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5537)

    def test_boundary_05539(self):
        value = "x" * 5539
        self.assertEqual(bounded_text(value, 5539), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5538)

    def test_boundary_05540(self):
        value = "x" * 5540
        self.assertEqual(bounded_text(value, 5540), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5539)

    def test_boundary_05541(self):
        value = "x" * 5541
        self.assertEqual(bounded_text(value, 5541), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5540)

    def test_boundary_05542(self):
        value = "x" * 5542
        self.assertEqual(bounded_text(value, 5542), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5541)

    def test_boundary_05543(self):
        value = "x" * 5543
        self.assertEqual(bounded_text(value, 5543), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5542)

    def test_boundary_05544(self):
        value = "x" * 5544
        self.assertEqual(bounded_text(value, 5544), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5543)

    def test_boundary_05545(self):
        value = "x" * 5545
        self.assertEqual(bounded_text(value, 5545), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5544)

    def test_boundary_05546(self):
        value = "x" * 5546
        self.assertEqual(bounded_text(value, 5546), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5545)

    def test_boundary_05547(self):
        value = "x" * 5547
        self.assertEqual(bounded_text(value, 5547), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5546)

    def test_boundary_05548(self):
        value = "x" * 5548
        self.assertEqual(bounded_text(value, 5548), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5547)

    def test_boundary_05549(self):
        value = "x" * 5549
        self.assertEqual(bounded_text(value, 5549), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5548)

    def test_boundary_05550(self):
        value = "x" * 5550
        self.assertEqual(bounded_text(value, 5550), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5549)

    def test_boundary_05551(self):
        value = "x" * 5551
        self.assertEqual(bounded_text(value, 5551), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5550)

    def test_boundary_05552(self):
        value = "x" * 5552
        self.assertEqual(bounded_text(value, 5552), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5551)

    def test_boundary_05553(self):
        value = "x" * 5553
        self.assertEqual(bounded_text(value, 5553), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5552)

    def test_boundary_05554(self):
        value = "x" * 5554
        self.assertEqual(bounded_text(value, 5554), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5553)

    def test_boundary_05555(self):
        value = "x" * 5555
        self.assertEqual(bounded_text(value, 5555), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5554)

    def test_boundary_05556(self):
        value = "x" * 5556
        self.assertEqual(bounded_text(value, 5556), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5555)

    def test_boundary_05557(self):
        value = "x" * 5557
        self.assertEqual(bounded_text(value, 5557), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5556)

    def test_boundary_05558(self):
        value = "x" * 5558
        self.assertEqual(bounded_text(value, 5558), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5557)

    def test_boundary_05559(self):
        value = "x" * 5559
        self.assertEqual(bounded_text(value, 5559), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5558)

    def test_boundary_05560(self):
        value = "x" * 5560
        self.assertEqual(bounded_text(value, 5560), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5559)

    def test_boundary_05561(self):
        value = "x" * 5561
        self.assertEqual(bounded_text(value, 5561), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5560)

    def test_boundary_05562(self):
        value = "x" * 5562
        self.assertEqual(bounded_text(value, 5562), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5561)

    def test_boundary_05563(self):
        value = "x" * 5563
        self.assertEqual(bounded_text(value, 5563), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5562)

    def test_boundary_05564(self):
        value = "x" * 5564
        self.assertEqual(bounded_text(value, 5564), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5563)

    def test_boundary_05565(self):
        value = "x" * 5565
        self.assertEqual(bounded_text(value, 5565), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5564)

    def test_boundary_05566(self):
        value = "x" * 5566
        self.assertEqual(bounded_text(value, 5566), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5565)

    def test_boundary_05567(self):
        value = "x" * 5567
        self.assertEqual(bounded_text(value, 5567), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5566)

    def test_boundary_05568(self):
        value = "x" * 5568
        self.assertEqual(bounded_text(value, 5568), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5567)

    def test_boundary_05569(self):
        value = "x" * 5569
        self.assertEqual(bounded_text(value, 5569), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5568)

    def test_boundary_05570(self):
        value = "x" * 5570
        self.assertEqual(bounded_text(value, 5570), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5569)

    def test_boundary_05571(self):
        value = "x" * 5571
        self.assertEqual(bounded_text(value, 5571), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5570)

    def test_boundary_05572(self):
        value = "x" * 5572
        self.assertEqual(bounded_text(value, 5572), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5571)

    def test_boundary_05573(self):
        value = "x" * 5573
        self.assertEqual(bounded_text(value, 5573), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5572)

    def test_boundary_05574(self):
        value = "x" * 5574
        self.assertEqual(bounded_text(value, 5574), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5573)

    def test_boundary_05575(self):
        value = "x" * 5575
        self.assertEqual(bounded_text(value, 5575), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5574)

    def test_boundary_05576(self):
        value = "x" * 5576
        self.assertEqual(bounded_text(value, 5576), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5575)

    def test_boundary_05577(self):
        value = "x" * 5577
        self.assertEqual(bounded_text(value, 5577), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5576)

    def test_boundary_05578(self):
        value = "x" * 5578
        self.assertEqual(bounded_text(value, 5578), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5577)

    def test_boundary_05579(self):
        value = "x" * 5579
        self.assertEqual(bounded_text(value, 5579), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5578)

    def test_boundary_05580(self):
        value = "x" * 5580
        self.assertEqual(bounded_text(value, 5580), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5579)

    def test_boundary_05581(self):
        value = "x" * 5581
        self.assertEqual(bounded_text(value, 5581), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5580)

    def test_boundary_05582(self):
        value = "x" * 5582
        self.assertEqual(bounded_text(value, 5582), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5581)

    def test_boundary_05583(self):
        value = "x" * 5583
        self.assertEqual(bounded_text(value, 5583), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5582)

    def test_boundary_05584(self):
        value = "x" * 5584
        self.assertEqual(bounded_text(value, 5584), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5583)

    def test_boundary_05585(self):
        value = "x" * 5585
        self.assertEqual(bounded_text(value, 5585), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5584)

    def test_boundary_05586(self):
        value = "x" * 5586
        self.assertEqual(bounded_text(value, 5586), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5585)

    def test_boundary_05587(self):
        value = "x" * 5587
        self.assertEqual(bounded_text(value, 5587), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5586)

    def test_boundary_05588(self):
        value = "x" * 5588
        self.assertEqual(bounded_text(value, 5588), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5587)

    def test_boundary_05589(self):
        value = "x" * 5589
        self.assertEqual(bounded_text(value, 5589), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5588)

    def test_boundary_05590(self):
        value = "x" * 5590
        self.assertEqual(bounded_text(value, 5590), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5589)

    def test_boundary_05591(self):
        value = "x" * 5591
        self.assertEqual(bounded_text(value, 5591), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5590)

    def test_boundary_05592(self):
        value = "x" * 5592
        self.assertEqual(bounded_text(value, 5592), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5591)

    def test_boundary_05593(self):
        value = "x" * 5593
        self.assertEqual(bounded_text(value, 5593), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5592)

    def test_boundary_05594(self):
        value = "x" * 5594
        self.assertEqual(bounded_text(value, 5594), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5593)

    def test_boundary_05595(self):
        value = "x" * 5595
        self.assertEqual(bounded_text(value, 5595), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5594)

    def test_boundary_05596(self):
        value = "x" * 5596
        self.assertEqual(bounded_text(value, 5596), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5595)

    def test_boundary_05597(self):
        value = "x" * 5597
        self.assertEqual(bounded_text(value, 5597), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5596)

    def test_boundary_05598(self):
        value = "x" * 5598
        self.assertEqual(bounded_text(value, 5598), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5597)

    def test_boundary_05599(self):
        value = "x" * 5599
        self.assertEqual(bounded_text(value, 5599), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5598)

    def test_boundary_05600(self):
        value = "x" * 5600
        self.assertEqual(bounded_text(value, 5600), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 5599)

