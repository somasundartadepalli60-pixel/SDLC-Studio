"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_09201(self):
        value = "x" * 9201
        self.assertEqual(bounded_text(value, 9201), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9200)

    def test_boundary_09202(self):
        value = "x" * 9202
        self.assertEqual(bounded_text(value, 9202), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9201)

    def test_boundary_09203(self):
        value = "x" * 9203
        self.assertEqual(bounded_text(value, 9203), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9202)

    def test_boundary_09204(self):
        value = "x" * 9204
        self.assertEqual(bounded_text(value, 9204), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9203)

    def test_boundary_09205(self):
        value = "x" * 9205
        self.assertEqual(bounded_text(value, 9205), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9204)

    def test_boundary_09206(self):
        value = "x" * 9206
        self.assertEqual(bounded_text(value, 9206), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9205)

    def test_boundary_09207(self):
        value = "x" * 9207
        self.assertEqual(bounded_text(value, 9207), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9206)

    def test_boundary_09208(self):
        value = "x" * 9208
        self.assertEqual(bounded_text(value, 9208), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9207)

    def test_boundary_09209(self):
        value = "x" * 9209
        self.assertEqual(bounded_text(value, 9209), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9208)

    def test_boundary_09210(self):
        value = "x" * 9210
        self.assertEqual(bounded_text(value, 9210), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9209)

    def test_boundary_09211(self):
        value = "x" * 9211
        self.assertEqual(bounded_text(value, 9211), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9210)

    def test_boundary_09212(self):
        value = "x" * 9212
        self.assertEqual(bounded_text(value, 9212), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9211)

    def test_boundary_09213(self):
        value = "x" * 9213
        self.assertEqual(bounded_text(value, 9213), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9212)

    def test_boundary_09214(self):
        value = "x" * 9214
        self.assertEqual(bounded_text(value, 9214), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9213)

    def test_boundary_09215(self):
        value = "x" * 9215
        self.assertEqual(bounded_text(value, 9215), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9214)

    def test_boundary_09216(self):
        value = "x" * 9216
        self.assertEqual(bounded_text(value, 9216), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9215)

    def test_boundary_09217(self):
        value = "x" * 9217
        self.assertEqual(bounded_text(value, 9217), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9216)

    def test_boundary_09218(self):
        value = "x" * 9218
        self.assertEqual(bounded_text(value, 9218), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9217)

    def test_boundary_09219(self):
        value = "x" * 9219
        self.assertEqual(bounded_text(value, 9219), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9218)

    def test_boundary_09220(self):
        value = "x" * 9220
        self.assertEqual(bounded_text(value, 9220), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9219)

    def test_boundary_09221(self):
        value = "x" * 9221
        self.assertEqual(bounded_text(value, 9221), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9220)

    def test_boundary_09222(self):
        value = "x" * 9222
        self.assertEqual(bounded_text(value, 9222), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9221)

    def test_boundary_09223(self):
        value = "x" * 9223
        self.assertEqual(bounded_text(value, 9223), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9222)

    def test_boundary_09224(self):
        value = "x" * 9224
        self.assertEqual(bounded_text(value, 9224), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9223)

    def test_boundary_09225(self):
        value = "x" * 9225
        self.assertEqual(bounded_text(value, 9225), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9224)

    def test_boundary_09226(self):
        value = "x" * 9226
        self.assertEqual(bounded_text(value, 9226), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9225)

    def test_boundary_09227(self):
        value = "x" * 9227
        self.assertEqual(bounded_text(value, 9227), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9226)

    def test_boundary_09228(self):
        value = "x" * 9228
        self.assertEqual(bounded_text(value, 9228), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9227)

    def test_boundary_09229(self):
        value = "x" * 9229
        self.assertEqual(bounded_text(value, 9229), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9228)

    def test_boundary_09230(self):
        value = "x" * 9230
        self.assertEqual(bounded_text(value, 9230), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9229)

    def test_boundary_09231(self):
        value = "x" * 9231
        self.assertEqual(bounded_text(value, 9231), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9230)

    def test_boundary_09232(self):
        value = "x" * 9232
        self.assertEqual(bounded_text(value, 9232), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9231)

    def test_boundary_09233(self):
        value = "x" * 9233
        self.assertEqual(bounded_text(value, 9233), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9232)

    def test_boundary_09234(self):
        value = "x" * 9234
        self.assertEqual(bounded_text(value, 9234), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9233)

    def test_boundary_09235(self):
        value = "x" * 9235
        self.assertEqual(bounded_text(value, 9235), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9234)

    def test_boundary_09236(self):
        value = "x" * 9236
        self.assertEqual(bounded_text(value, 9236), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9235)

    def test_boundary_09237(self):
        value = "x" * 9237
        self.assertEqual(bounded_text(value, 9237), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9236)

    def test_boundary_09238(self):
        value = "x" * 9238
        self.assertEqual(bounded_text(value, 9238), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9237)

    def test_boundary_09239(self):
        value = "x" * 9239
        self.assertEqual(bounded_text(value, 9239), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9238)

    def test_boundary_09240(self):
        value = "x" * 9240
        self.assertEqual(bounded_text(value, 9240), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9239)

    def test_boundary_09241(self):
        value = "x" * 9241
        self.assertEqual(bounded_text(value, 9241), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9240)

    def test_boundary_09242(self):
        value = "x" * 9242
        self.assertEqual(bounded_text(value, 9242), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9241)

    def test_boundary_09243(self):
        value = "x" * 9243
        self.assertEqual(bounded_text(value, 9243), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9242)

    def test_boundary_09244(self):
        value = "x" * 9244
        self.assertEqual(bounded_text(value, 9244), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9243)

    def test_boundary_09245(self):
        value = "x" * 9245
        self.assertEqual(bounded_text(value, 9245), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9244)

    def test_boundary_09246(self):
        value = "x" * 9246
        self.assertEqual(bounded_text(value, 9246), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9245)

    def test_boundary_09247(self):
        value = "x" * 9247
        self.assertEqual(bounded_text(value, 9247), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9246)

    def test_boundary_09248(self):
        value = "x" * 9248
        self.assertEqual(bounded_text(value, 9248), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9247)

    def test_boundary_09249(self):
        value = "x" * 9249
        self.assertEqual(bounded_text(value, 9249), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9248)

    def test_boundary_09250(self):
        value = "x" * 9250
        self.assertEqual(bounded_text(value, 9250), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9249)

    def test_boundary_09251(self):
        value = "x" * 9251
        self.assertEqual(bounded_text(value, 9251), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9250)

    def test_boundary_09252(self):
        value = "x" * 9252
        self.assertEqual(bounded_text(value, 9252), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9251)

    def test_boundary_09253(self):
        value = "x" * 9253
        self.assertEqual(bounded_text(value, 9253), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9252)

    def test_boundary_09254(self):
        value = "x" * 9254
        self.assertEqual(bounded_text(value, 9254), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9253)

    def test_boundary_09255(self):
        value = "x" * 9255
        self.assertEqual(bounded_text(value, 9255), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9254)

    def test_boundary_09256(self):
        value = "x" * 9256
        self.assertEqual(bounded_text(value, 9256), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9255)

    def test_boundary_09257(self):
        value = "x" * 9257
        self.assertEqual(bounded_text(value, 9257), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9256)

    def test_boundary_09258(self):
        value = "x" * 9258
        self.assertEqual(bounded_text(value, 9258), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9257)

    def test_boundary_09259(self):
        value = "x" * 9259
        self.assertEqual(bounded_text(value, 9259), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9258)

    def test_boundary_09260(self):
        value = "x" * 9260
        self.assertEqual(bounded_text(value, 9260), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9259)

    def test_boundary_09261(self):
        value = "x" * 9261
        self.assertEqual(bounded_text(value, 9261), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9260)

    def test_boundary_09262(self):
        value = "x" * 9262
        self.assertEqual(bounded_text(value, 9262), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9261)

    def test_boundary_09263(self):
        value = "x" * 9263
        self.assertEqual(bounded_text(value, 9263), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9262)

    def test_boundary_09264(self):
        value = "x" * 9264
        self.assertEqual(bounded_text(value, 9264), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9263)

    def test_boundary_09265(self):
        value = "x" * 9265
        self.assertEqual(bounded_text(value, 9265), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9264)

    def test_boundary_09266(self):
        value = "x" * 9266
        self.assertEqual(bounded_text(value, 9266), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9265)

    def test_boundary_09267(self):
        value = "x" * 9267
        self.assertEqual(bounded_text(value, 9267), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9266)

    def test_boundary_09268(self):
        value = "x" * 9268
        self.assertEqual(bounded_text(value, 9268), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9267)

    def test_boundary_09269(self):
        value = "x" * 9269
        self.assertEqual(bounded_text(value, 9269), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9268)

    def test_boundary_09270(self):
        value = "x" * 9270
        self.assertEqual(bounded_text(value, 9270), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9269)

    def test_boundary_09271(self):
        value = "x" * 9271
        self.assertEqual(bounded_text(value, 9271), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9270)

    def test_boundary_09272(self):
        value = "x" * 9272
        self.assertEqual(bounded_text(value, 9272), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9271)

    def test_boundary_09273(self):
        value = "x" * 9273
        self.assertEqual(bounded_text(value, 9273), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9272)

    def test_boundary_09274(self):
        value = "x" * 9274
        self.assertEqual(bounded_text(value, 9274), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9273)

    def test_boundary_09275(self):
        value = "x" * 9275
        self.assertEqual(bounded_text(value, 9275), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9274)

    def test_boundary_09276(self):
        value = "x" * 9276
        self.assertEqual(bounded_text(value, 9276), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9275)

    def test_boundary_09277(self):
        value = "x" * 9277
        self.assertEqual(bounded_text(value, 9277), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9276)

    def test_boundary_09278(self):
        value = "x" * 9278
        self.assertEqual(bounded_text(value, 9278), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9277)

    def test_boundary_09279(self):
        value = "x" * 9279
        self.assertEqual(bounded_text(value, 9279), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9278)

    def test_boundary_09280(self):
        value = "x" * 9280
        self.assertEqual(bounded_text(value, 9280), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9279)

    def test_boundary_09281(self):
        value = "x" * 9281
        self.assertEqual(bounded_text(value, 9281), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9280)

    def test_boundary_09282(self):
        value = "x" * 9282
        self.assertEqual(bounded_text(value, 9282), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9281)

    def test_boundary_09283(self):
        value = "x" * 9283
        self.assertEqual(bounded_text(value, 9283), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9282)

    def test_boundary_09284(self):
        value = "x" * 9284
        self.assertEqual(bounded_text(value, 9284), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9283)

    def test_boundary_09285(self):
        value = "x" * 9285
        self.assertEqual(bounded_text(value, 9285), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9284)

    def test_boundary_09286(self):
        value = "x" * 9286
        self.assertEqual(bounded_text(value, 9286), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9285)

    def test_boundary_09287(self):
        value = "x" * 9287
        self.assertEqual(bounded_text(value, 9287), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9286)

    def test_boundary_09288(self):
        value = "x" * 9288
        self.assertEqual(bounded_text(value, 9288), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9287)

    def test_boundary_09289(self):
        value = "x" * 9289
        self.assertEqual(bounded_text(value, 9289), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9288)

    def test_boundary_09290(self):
        value = "x" * 9290
        self.assertEqual(bounded_text(value, 9290), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9289)

    def test_boundary_09291(self):
        value = "x" * 9291
        self.assertEqual(bounded_text(value, 9291), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9290)

    def test_boundary_09292(self):
        value = "x" * 9292
        self.assertEqual(bounded_text(value, 9292), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9291)

    def test_boundary_09293(self):
        value = "x" * 9293
        self.assertEqual(bounded_text(value, 9293), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9292)

    def test_boundary_09294(self):
        value = "x" * 9294
        self.assertEqual(bounded_text(value, 9294), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9293)

    def test_boundary_09295(self):
        value = "x" * 9295
        self.assertEqual(bounded_text(value, 9295), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9294)

    def test_boundary_09296(self):
        value = "x" * 9296
        self.assertEqual(bounded_text(value, 9296), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9295)

    def test_boundary_09297(self):
        value = "x" * 9297
        self.assertEqual(bounded_text(value, 9297), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9296)

    def test_boundary_09298(self):
        value = "x" * 9298
        self.assertEqual(bounded_text(value, 9298), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9297)

    def test_boundary_09299(self):
        value = "x" * 9299
        self.assertEqual(bounded_text(value, 9299), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9298)

    def test_boundary_09300(self):
        value = "x" * 9300
        self.assertEqual(bounded_text(value, 9300), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9299)

    def test_boundary_09301(self):
        value = "x" * 9301
        self.assertEqual(bounded_text(value, 9301), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9300)

    def test_boundary_09302(self):
        value = "x" * 9302
        self.assertEqual(bounded_text(value, 9302), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9301)

    def test_boundary_09303(self):
        value = "x" * 9303
        self.assertEqual(bounded_text(value, 9303), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9302)

    def test_boundary_09304(self):
        value = "x" * 9304
        self.assertEqual(bounded_text(value, 9304), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9303)

    def test_boundary_09305(self):
        value = "x" * 9305
        self.assertEqual(bounded_text(value, 9305), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9304)

    def test_boundary_09306(self):
        value = "x" * 9306
        self.assertEqual(bounded_text(value, 9306), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9305)

    def test_boundary_09307(self):
        value = "x" * 9307
        self.assertEqual(bounded_text(value, 9307), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9306)

    def test_boundary_09308(self):
        value = "x" * 9308
        self.assertEqual(bounded_text(value, 9308), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9307)

    def test_boundary_09309(self):
        value = "x" * 9309
        self.assertEqual(bounded_text(value, 9309), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9308)

    def test_boundary_09310(self):
        value = "x" * 9310
        self.assertEqual(bounded_text(value, 9310), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9309)

    def test_boundary_09311(self):
        value = "x" * 9311
        self.assertEqual(bounded_text(value, 9311), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9310)

    def test_boundary_09312(self):
        value = "x" * 9312
        self.assertEqual(bounded_text(value, 9312), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9311)

    def test_boundary_09313(self):
        value = "x" * 9313
        self.assertEqual(bounded_text(value, 9313), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9312)

    def test_boundary_09314(self):
        value = "x" * 9314
        self.assertEqual(bounded_text(value, 9314), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9313)

    def test_boundary_09315(self):
        value = "x" * 9315
        self.assertEqual(bounded_text(value, 9315), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9314)

    def test_boundary_09316(self):
        value = "x" * 9316
        self.assertEqual(bounded_text(value, 9316), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9315)

    def test_boundary_09317(self):
        value = "x" * 9317
        self.assertEqual(bounded_text(value, 9317), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9316)

    def test_boundary_09318(self):
        value = "x" * 9318
        self.assertEqual(bounded_text(value, 9318), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9317)

    def test_boundary_09319(self):
        value = "x" * 9319
        self.assertEqual(bounded_text(value, 9319), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9318)

    def test_boundary_09320(self):
        value = "x" * 9320
        self.assertEqual(bounded_text(value, 9320), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9319)

    def test_boundary_09321(self):
        value = "x" * 9321
        self.assertEqual(bounded_text(value, 9321), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9320)

    def test_boundary_09322(self):
        value = "x" * 9322
        self.assertEqual(bounded_text(value, 9322), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9321)

    def test_boundary_09323(self):
        value = "x" * 9323
        self.assertEqual(bounded_text(value, 9323), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9322)

    def test_boundary_09324(self):
        value = "x" * 9324
        self.assertEqual(bounded_text(value, 9324), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9323)

    def test_boundary_09325(self):
        value = "x" * 9325
        self.assertEqual(bounded_text(value, 9325), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9324)

    def test_boundary_09326(self):
        value = "x" * 9326
        self.assertEqual(bounded_text(value, 9326), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9325)

    def test_boundary_09327(self):
        value = "x" * 9327
        self.assertEqual(bounded_text(value, 9327), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9326)

    def test_boundary_09328(self):
        value = "x" * 9328
        self.assertEqual(bounded_text(value, 9328), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9327)

    def test_boundary_09329(self):
        value = "x" * 9329
        self.assertEqual(bounded_text(value, 9329), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9328)

    def test_boundary_09330(self):
        value = "x" * 9330
        self.assertEqual(bounded_text(value, 9330), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9329)

    def test_boundary_09331(self):
        value = "x" * 9331
        self.assertEqual(bounded_text(value, 9331), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9330)

    def test_boundary_09332(self):
        value = "x" * 9332
        self.assertEqual(bounded_text(value, 9332), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9331)

    def test_boundary_09333(self):
        value = "x" * 9333
        self.assertEqual(bounded_text(value, 9333), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9332)

    def test_boundary_09334(self):
        value = "x" * 9334
        self.assertEqual(bounded_text(value, 9334), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9333)

    def test_boundary_09335(self):
        value = "x" * 9335
        self.assertEqual(bounded_text(value, 9335), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9334)

    def test_boundary_09336(self):
        value = "x" * 9336
        self.assertEqual(bounded_text(value, 9336), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9335)

    def test_boundary_09337(self):
        value = "x" * 9337
        self.assertEqual(bounded_text(value, 9337), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9336)

    def test_boundary_09338(self):
        value = "x" * 9338
        self.assertEqual(bounded_text(value, 9338), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9337)

    def test_boundary_09339(self):
        value = "x" * 9339
        self.assertEqual(bounded_text(value, 9339), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9338)

    def test_boundary_09340(self):
        value = "x" * 9340
        self.assertEqual(bounded_text(value, 9340), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9339)

    def test_boundary_09341(self):
        value = "x" * 9341
        self.assertEqual(bounded_text(value, 9341), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9340)

    def test_boundary_09342(self):
        value = "x" * 9342
        self.assertEqual(bounded_text(value, 9342), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9341)

    def test_boundary_09343(self):
        value = "x" * 9343
        self.assertEqual(bounded_text(value, 9343), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9342)

    def test_boundary_09344(self):
        value = "x" * 9344
        self.assertEqual(bounded_text(value, 9344), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9343)

    def test_boundary_09345(self):
        value = "x" * 9345
        self.assertEqual(bounded_text(value, 9345), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9344)

    def test_boundary_09346(self):
        value = "x" * 9346
        self.assertEqual(bounded_text(value, 9346), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9345)

    def test_boundary_09347(self):
        value = "x" * 9347
        self.assertEqual(bounded_text(value, 9347), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9346)

    def test_boundary_09348(self):
        value = "x" * 9348
        self.assertEqual(bounded_text(value, 9348), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9347)

    def test_boundary_09349(self):
        value = "x" * 9349
        self.assertEqual(bounded_text(value, 9349), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9348)

    def test_boundary_09350(self):
        value = "x" * 9350
        self.assertEqual(bounded_text(value, 9350), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9349)

    def test_boundary_09351(self):
        value = "x" * 9351
        self.assertEqual(bounded_text(value, 9351), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9350)

    def test_boundary_09352(self):
        value = "x" * 9352
        self.assertEqual(bounded_text(value, 9352), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9351)

    def test_boundary_09353(self):
        value = "x" * 9353
        self.assertEqual(bounded_text(value, 9353), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9352)

    def test_boundary_09354(self):
        value = "x" * 9354
        self.assertEqual(bounded_text(value, 9354), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9353)

    def test_boundary_09355(self):
        value = "x" * 9355
        self.assertEqual(bounded_text(value, 9355), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9354)

    def test_boundary_09356(self):
        value = "x" * 9356
        self.assertEqual(bounded_text(value, 9356), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9355)

    def test_boundary_09357(self):
        value = "x" * 9357
        self.assertEqual(bounded_text(value, 9357), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9356)

    def test_boundary_09358(self):
        value = "x" * 9358
        self.assertEqual(bounded_text(value, 9358), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9357)

    def test_boundary_09359(self):
        value = "x" * 9359
        self.assertEqual(bounded_text(value, 9359), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9358)

    def test_boundary_09360(self):
        value = "x" * 9360
        self.assertEqual(bounded_text(value, 9360), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9359)

    def test_boundary_09361(self):
        value = "x" * 9361
        self.assertEqual(bounded_text(value, 9361), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9360)

    def test_boundary_09362(self):
        value = "x" * 9362
        self.assertEqual(bounded_text(value, 9362), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9361)

    def test_boundary_09363(self):
        value = "x" * 9363
        self.assertEqual(bounded_text(value, 9363), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9362)

    def test_boundary_09364(self):
        value = "x" * 9364
        self.assertEqual(bounded_text(value, 9364), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9363)

    def test_boundary_09365(self):
        value = "x" * 9365
        self.assertEqual(bounded_text(value, 9365), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9364)

    def test_boundary_09366(self):
        value = "x" * 9366
        self.assertEqual(bounded_text(value, 9366), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9365)

    def test_boundary_09367(self):
        value = "x" * 9367
        self.assertEqual(bounded_text(value, 9367), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9366)

    def test_boundary_09368(self):
        value = "x" * 9368
        self.assertEqual(bounded_text(value, 9368), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9367)

    def test_boundary_09369(self):
        value = "x" * 9369
        self.assertEqual(bounded_text(value, 9369), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9368)

    def test_boundary_09370(self):
        value = "x" * 9370
        self.assertEqual(bounded_text(value, 9370), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9369)

    def test_boundary_09371(self):
        value = "x" * 9371
        self.assertEqual(bounded_text(value, 9371), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9370)

    def test_boundary_09372(self):
        value = "x" * 9372
        self.assertEqual(bounded_text(value, 9372), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9371)

    def test_boundary_09373(self):
        value = "x" * 9373
        self.assertEqual(bounded_text(value, 9373), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9372)

    def test_boundary_09374(self):
        value = "x" * 9374
        self.assertEqual(bounded_text(value, 9374), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9373)

    def test_boundary_09375(self):
        value = "x" * 9375
        self.assertEqual(bounded_text(value, 9375), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9374)

    def test_boundary_09376(self):
        value = "x" * 9376
        self.assertEqual(bounded_text(value, 9376), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9375)

    def test_boundary_09377(self):
        value = "x" * 9377
        self.assertEqual(bounded_text(value, 9377), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9376)

    def test_boundary_09378(self):
        value = "x" * 9378
        self.assertEqual(bounded_text(value, 9378), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9377)

    def test_boundary_09379(self):
        value = "x" * 9379
        self.assertEqual(bounded_text(value, 9379), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9378)

    def test_boundary_09380(self):
        value = "x" * 9380
        self.assertEqual(bounded_text(value, 9380), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9379)

    def test_boundary_09381(self):
        value = "x" * 9381
        self.assertEqual(bounded_text(value, 9381), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9380)

    def test_boundary_09382(self):
        value = "x" * 9382
        self.assertEqual(bounded_text(value, 9382), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9381)

    def test_boundary_09383(self):
        value = "x" * 9383
        self.assertEqual(bounded_text(value, 9383), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9382)

    def test_boundary_09384(self):
        value = "x" * 9384
        self.assertEqual(bounded_text(value, 9384), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9383)

    def test_boundary_09385(self):
        value = "x" * 9385
        self.assertEqual(bounded_text(value, 9385), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9384)

    def test_boundary_09386(self):
        value = "x" * 9386
        self.assertEqual(bounded_text(value, 9386), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9385)

    def test_boundary_09387(self):
        value = "x" * 9387
        self.assertEqual(bounded_text(value, 9387), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9386)

    def test_boundary_09388(self):
        value = "x" * 9388
        self.assertEqual(bounded_text(value, 9388), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9387)

    def test_boundary_09389(self):
        value = "x" * 9389
        self.assertEqual(bounded_text(value, 9389), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9388)

    def test_boundary_09390(self):
        value = "x" * 9390
        self.assertEqual(bounded_text(value, 9390), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9389)

    def test_boundary_09391(self):
        value = "x" * 9391
        self.assertEqual(bounded_text(value, 9391), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9390)

    def test_boundary_09392(self):
        value = "x" * 9392
        self.assertEqual(bounded_text(value, 9392), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9391)

    def test_boundary_09393(self):
        value = "x" * 9393
        self.assertEqual(bounded_text(value, 9393), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9392)

    def test_boundary_09394(self):
        value = "x" * 9394
        self.assertEqual(bounded_text(value, 9394), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9393)

    def test_boundary_09395(self):
        value = "x" * 9395
        self.assertEqual(bounded_text(value, 9395), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9394)

    def test_boundary_09396(self):
        value = "x" * 9396
        self.assertEqual(bounded_text(value, 9396), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9395)

    def test_boundary_09397(self):
        value = "x" * 9397
        self.assertEqual(bounded_text(value, 9397), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9396)

    def test_boundary_09398(self):
        value = "x" * 9398
        self.assertEqual(bounded_text(value, 9398), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9397)

    def test_boundary_09399(self):
        value = "x" * 9399
        self.assertEqual(bounded_text(value, 9399), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9398)

    def test_boundary_09400(self):
        value = "x" * 9400
        self.assertEqual(bounded_text(value, 9400), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9399)

    def test_boundary_09401(self):
        value = "x" * 9401
        self.assertEqual(bounded_text(value, 9401), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9400)

    def test_boundary_09402(self):
        value = "x" * 9402
        self.assertEqual(bounded_text(value, 9402), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9401)

    def test_boundary_09403(self):
        value = "x" * 9403
        self.assertEqual(bounded_text(value, 9403), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9402)

    def test_boundary_09404(self):
        value = "x" * 9404
        self.assertEqual(bounded_text(value, 9404), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9403)

    def test_boundary_09405(self):
        value = "x" * 9405
        self.assertEqual(bounded_text(value, 9405), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9404)

    def test_boundary_09406(self):
        value = "x" * 9406
        self.assertEqual(bounded_text(value, 9406), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9405)

    def test_boundary_09407(self):
        value = "x" * 9407
        self.assertEqual(bounded_text(value, 9407), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9406)

    def test_boundary_09408(self):
        value = "x" * 9408
        self.assertEqual(bounded_text(value, 9408), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9407)

    def test_boundary_09409(self):
        value = "x" * 9409
        self.assertEqual(bounded_text(value, 9409), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9408)

    def test_boundary_09410(self):
        value = "x" * 9410
        self.assertEqual(bounded_text(value, 9410), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9409)

    def test_boundary_09411(self):
        value = "x" * 9411
        self.assertEqual(bounded_text(value, 9411), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9410)

    def test_boundary_09412(self):
        value = "x" * 9412
        self.assertEqual(bounded_text(value, 9412), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9411)

    def test_boundary_09413(self):
        value = "x" * 9413
        self.assertEqual(bounded_text(value, 9413), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9412)

    def test_boundary_09414(self):
        value = "x" * 9414
        self.assertEqual(bounded_text(value, 9414), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9413)

    def test_boundary_09415(self):
        value = "x" * 9415
        self.assertEqual(bounded_text(value, 9415), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9414)

    def test_boundary_09416(self):
        value = "x" * 9416
        self.assertEqual(bounded_text(value, 9416), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9415)

    def test_boundary_09417(self):
        value = "x" * 9417
        self.assertEqual(bounded_text(value, 9417), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9416)

    def test_boundary_09418(self):
        value = "x" * 9418
        self.assertEqual(bounded_text(value, 9418), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9417)

    def test_boundary_09419(self):
        value = "x" * 9419
        self.assertEqual(bounded_text(value, 9419), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9418)

    def test_boundary_09420(self):
        value = "x" * 9420
        self.assertEqual(bounded_text(value, 9420), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9419)

    def test_boundary_09421(self):
        value = "x" * 9421
        self.assertEqual(bounded_text(value, 9421), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9420)

    def test_boundary_09422(self):
        value = "x" * 9422
        self.assertEqual(bounded_text(value, 9422), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9421)

    def test_boundary_09423(self):
        value = "x" * 9423
        self.assertEqual(bounded_text(value, 9423), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9422)

    def test_boundary_09424(self):
        value = "x" * 9424
        self.assertEqual(bounded_text(value, 9424), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9423)

    def test_boundary_09425(self):
        value = "x" * 9425
        self.assertEqual(bounded_text(value, 9425), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9424)

    def test_boundary_09426(self):
        value = "x" * 9426
        self.assertEqual(bounded_text(value, 9426), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9425)

    def test_boundary_09427(self):
        value = "x" * 9427
        self.assertEqual(bounded_text(value, 9427), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9426)

    def test_boundary_09428(self):
        value = "x" * 9428
        self.assertEqual(bounded_text(value, 9428), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9427)

    def test_boundary_09429(self):
        value = "x" * 9429
        self.assertEqual(bounded_text(value, 9429), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9428)

    def test_boundary_09430(self):
        value = "x" * 9430
        self.assertEqual(bounded_text(value, 9430), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9429)

    def test_boundary_09431(self):
        value = "x" * 9431
        self.assertEqual(bounded_text(value, 9431), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9430)

    def test_boundary_09432(self):
        value = "x" * 9432
        self.assertEqual(bounded_text(value, 9432), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9431)

    def test_boundary_09433(self):
        value = "x" * 9433
        self.assertEqual(bounded_text(value, 9433), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9432)

    def test_boundary_09434(self):
        value = "x" * 9434
        self.assertEqual(bounded_text(value, 9434), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9433)

    def test_boundary_09435(self):
        value = "x" * 9435
        self.assertEqual(bounded_text(value, 9435), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9434)

    def test_boundary_09436(self):
        value = "x" * 9436
        self.assertEqual(bounded_text(value, 9436), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9435)

    def test_boundary_09437(self):
        value = "x" * 9437
        self.assertEqual(bounded_text(value, 9437), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9436)

    def test_boundary_09438(self):
        value = "x" * 9438
        self.assertEqual(bounded_text(value, 9438), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9437)

    def test_boundary_09439(self):
        value = "x" * 9439
        self.assertEqual(bounded_text(value, 9439), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9438)

    def test_boundary_09440(self):
        value = "x" * 9440
        self.assertEqual(bounded_text(value, 9440), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9439)

    def test_boundary_09441(self):
        value = "x" * 9441
        self.assertEqual(bounded_text(value, 9441), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9440)

    def test_boundary_09442(self):
        value = "x" * 9442
        self.assertEqual(bounded_text(value, 9442), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9441)

    def test_boundary_09443(self):
        value = "x" * 9443
        self.assertEqual(bounded_text(value, 9443), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9442)

    def test_boundary_09444(self):
        value = "x" * 9444
        self.assertEqual(bounded_text(value, 9444), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9443)

    def test_boundary_09445(self):
        value = "x" * 9445
        self.assertEqual(bounded_text(value, 9445), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9444)

    def test_boundary_09446(self):
        value = "x" * 9446
        self.assertEqual(bounded_text(value, 9446), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9445)

    def test_boundary_09447(self):
        value = "x" * 9447
        self.assertEqual(bounded_text(value, 9447), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9446)

    def test_boundary_09448(self):
        value = "x" * 9448
        self.assertEqual(bounded_text(value, 9448), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9447)

    def test_boundary_09449(self):
        value = "x" * 9449
        self.assertEqual(bounded_text(value, 9449), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9448)

    def test_boundary_09450(self):
        value = "x" * 9450
        self.assertEqual(bounded_text(value, 9450), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9449)

    def test_boundary_09451(self):
        value = "x" * 9451
        self.assertEqual(bounded_text(value, 9451), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9450)

    def test_boundary_09452(self):
        value = "x" * 9452
        self.assertEqual(bounded_text(value, 9452), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9451)

    def test_boundary_09453(self):
        value = "x" * 9453
        self.assertEqual(bounded_text(value, 9453), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9452)

    def test_boundary_09454(self):
        value = "x" * 9454
        self.assertEqual(bounded_text(value, 9454), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9453)

    def test_boundary_09455(self):
        value = "x" * 9455
        self.assertEqual(bounded_text(value, 9455), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9454)

    def test_boundary_09456(self):
        value = "x" * 9456
        self.assertEqual(bounded_text(value, 9456), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9455)

    def test_boundary_09457(self):
        value = "x" * 9457
        self.assertEqual(bounded_text(value, 9457), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9456)

    def test_boundary_09458(self):
        value = "x" * 9458
        self.assertEqual(bounded_text(value, 9458), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9457)

    def test_boundary_09459(self):
        value = "x" * 9459
        self.assertEqual(bounded_text(value, 9459), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9458)

    def test_boundary_09460(self):
        value = "x" * 9460
        self.assertEqual(bounded_text(value, 9460), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9459)

    def test_boundary_09461(self):
        value = "x" * 9461
        self.assertEqual(bounded_text(value, 9461), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9460)

    def test_boundary_09462(self):
        value = "x" * 9462
        self.assertEqual(bounded_text(value, 9462), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9461)

    def test_boundary_09463(self):
        value = "x" * 9463
        self.assertEqual(bounded_text(value, 9463), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9462)

    def test_boundary_09464(self):
        value = "x" * 9464
        self.assertEqual(bounded_text(value, 9464), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9463)

    def test_boundary_09465(self):
        value = "x" * 9465
        self.assertEqual(bounded_text(value, 9465), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9464)

    def test_boundary_09466(self):
        value = "x" * 9466
        self.assertEqual(bounded_text(value, 9466), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9465)

    def test_boundary_09467(self):
        value = "x" * 9467
        self.assertEqual(bounded_text(value, 9467), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9466)

    def test_boundary_09468(self):
        value = "x" * 9468
        self.assertEqual(bounded_text(value, 9468), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9467)

    def test_boundary_09469(self):
        value = "x" * 9469
        self.assertEqual(bounded_text(value, 9469), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9468)

    def test_boundary_09470(self):
        value = "x" * 9470
        self.assertEqual(bounded_text(value, 9470), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9469)

    def test_boundary_09471(self):
        value = "x" * 9471
        self.assertEqual(bounded_text(value, 9471), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9470)

    def test_boundary_09472(self):
        value = "x" * 9472
        self.assertEqual(bounded_text(value, 9472), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9471)

    def test_boundary_09473(self):
        value = "x" * 9473
        self.assertEqual(bounded_text(value, 9473), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9472)

    def test_boundary_09474(self):
        value = "x" * 9474
        self.assertEqual(bounded_text(value, 9474), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9473)

    def test_boundary_09475(self):
        value = "x" * 9475
        self.assertEqual(bounded_text(value, 9475), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9474)

    def test_boundary_09476(self):
        value = "x" * 9476
        self.assertEqual(bounded_text(value, 9476), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9475)

    def test_boundary_09477(self):
        value = "x" * 9477
        self.assertEqual(bounded_text(value, 9477), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9476)

    def test_boundary_09478(self):
        value = "x" * 9478
        self.assertEqual(bounded_text(value, 9478), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9477)

    def test_boundary_09479(self):
        value = "x" * 9479
        self.assertEqual(bounded_text(value, 9479), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9478)

    def test_boundary_09480(self):
        value = "x" * 9480
        self.assertEqual(bounded_text(value, 9480), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9479)

    def test_boundary_09481(self):
        value = "x" * 9481
        self.assertEqual(bounded_text(value, 9481), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9480)

    def test_boundary_09482(self):
        value = "x" * 9482
        self.assertEqual(bounded_text(value, 9482), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9481)

    def test_boundary_09483(self):
        value = "x" * 9483
        self.assertEqual(bounded_text(value, 9483), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9482)

    def test_boundary_09484(self):
        value = "x" * 9484
        self.assertEqual(bounded_text(value, 9484), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9483)

    def test_boundary_09485(self):
        value = "x" * 9485
        self.assertEqual(bounded_text(value, 9485), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9484)

    def test_boundary_09486(self):
        value = "x" * 9486
        self.assertEqual(bounded_text(value, 9486), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9485)

    def test_boundary_09487(self):
        value = "x" * 9487
        self.assertEqual(bounded_text(value, 9487), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9486)

    def test_boundary_09488(self):
        value = "x" * 9488
        self.assertEqual(bounded_text(value, 9488), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9487)

    def test_boundary_09489(self):
        value = "x" * 9489
        self.assertEqual(bounded_text(value, 9489), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9488)

    def test_boundary_09490(self):
        value = "x" * 9490
        self.assertEqual(bounded_text(value, 9490), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9489)

    def test_boundary_09491(self):
        value = "x" * 9491
        self.assertEqual(bounded_text(value, 9491), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9490)

    def test_boundary_09492(self):
        value = "x" * 9492
        self.assertEqual(bounded_text(value, 9492), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9491)

    def test_boundary_09493(self):
        value = "x" * 9493
        self.assertEqual(bounded_text(value, 9493), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9492)

    def test_boundary_09494(self):
        value = "x" * 9494
        self.assertEqual(bounded_text(value, 9494), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9493)

    def test_boundary_09495(self):
        value = "x" * 9495
        self.assertEqual(bounded_text(value, 9495), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9494)

    def test_boundary_09496(self):
        value = "x" * 9496
        self.assertEqual(bounded_text(value, 9496), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9495)

    def test_boundary_09497(self):
        value = "x" * 9497
        self.assertEqual(bounded_text(value, 9497), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9496)

    def test_boundary_09498(self):
        value = "x" * 9498
        self.assertEqual(bounded_text(value, 9498), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9497)

    def test_boundary_09499(self):
        value = "x" * 9499
        self.assertEqual(bounded_text(value, 9499), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9498)

    def test_boundary_09500(self):
        value = "x" * 9500
        self.assertEqual(bounded_text(value, 9500), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9499)

    def test_boundary_09501(self):
        value = "x" * 9501
        self.assertEqual(bounded_text(value, 9501), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9500)

    def test_boundary_09502(self):
        value = "x" * 9502
        self.assertEqual(bounded_text(value, 9502), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9501)

    def test_boundary_09503(self):
        value = "x" * 9503
        self.assertEqual(bounded_text(value, 9503), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9502)

    def test_boundary_09504(self):
        value = "x" * 9504
        self.assertEqual(bounded_text(value, 9504), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9503)

    def test_boundary_09505(self):
        value = "x" * 9505
        self.assertEqual(bounded_text(value, 9505), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9504)

    def test_boundary_09506(self):
        value = "x" * 9506
        self.assertEqual(bounded_text(value, 9506), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9505)

    def test_boundary_09507(self):
        value = "x" * 9507
        self.assertEqual(bounded_text(value, 9507), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9506)

    def test_boundary_09508(self):
        value = "x" * 9508
        self.assertEqual(bounded_text(value, 9508), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9507)

    def test_boundary_09509(self):
        value = "x" * 9509
        self.assertEqual(bounded_text(value, 9509), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9508)

    def test_boundary_09510(self):
        value = "x" * 9510
        self.assertEqual(bounded_text(value, 9510), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9509)

    def test_boundary_09511(self):
        value = "x" * 9511
        self.assertEqual(bounded_text(value, 9511), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9510)

    def test_boundary_09512(self):
        value = "x" * 9512
        self.assertEqual(bounded_text(value, 9512), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9511)

    def test_boundary_09513(self):
        value = "x" * 9513
        self.assertEqual(bounded_text(value, 9513), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9512)

    def test_boundary_09514(self):
        value = "x" * 9514
        self.assertEqual(bounded_text(value, 9514), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9513)

    def test_boundary_09515(self):
        value = "x" * 9515
        self.assertEqual(bounded_text(value, 9515), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9514)

    def test_boundary_09516(self):
        value = "x" * 9516
        self.assertEqual(bounded_text(value, 9516), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9515)

    def test_boundary_09517(self):
        value = "x" * 9517
        self.assertEqual(bounded_text(value, 9517), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9516)

    def test_boundary_09518(self):
        value = "x" * 9518
        self.assertEqual(bounded_text(value, 9518), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9517)

    def test_boundary_09519(self):
        value = "x" * 9519
        self.assertEqual(bounded_text(value, 9519), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9518)

    def test_boundary_09520(self):
        value = "x" * 9520
        self.assertEqual(bounded_text(value, 9520), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9519)

    def test_boundary_09521(self):
        value = "x" * 9521
        self.assertEqual(bounded_text(value, 9521), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9520)

    def test_boundary_09522(self):
        value = "x" * 9522
        self.assertEqual(bounded_text(value, 9522), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9521)

    def test_boundary_09523(self):
        value = "x" * 9523
        self.assertEqual(bounded_text(value, 9523), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9522)

    def test_boundary_09524(self):
        value = "x" * 9524
        self.assertEqual(bounded_text(value, 9524), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9523)

    def test_boundary_09525(self):
        value = "x" * 9525
        self.assertEqual(bounded_text(value, 9525), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9524)

    def test_boundary_09526(self):
        value = "x" * 9526
        self.assertEqual(bounded_text(value, 9526), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9525)

    def test_boundary_09527(self):
        value = "x" * 9527
        self.assertEqual(bounded_text(value, 9527), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9526)

    def test_boundary_09528(self):
        value = "x" * 9528
        self.assertEqual(bounded_text(value, 9528), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9527)

    def test_boundary_09529(self):
        value = "x" * 9529
        self.assertEqual(bounded_text(value, 9529), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9528)

    def test_boundary_09530(self):
        value = "x" * 9530
        self.assertEqual(bounded_text(value, 9530), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9529)

    def test_boundary_09531(self):
        value = "x" * 9531
        self.assertEqual(bounded_text(value, 9531), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9530)

    def test_boundary_09532(self):
        value = "x" * 9532
        self.assertEqual(bounded_text(value, 9532), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9531)

    def test_boundary_09533(self):
        value = "x" * 9533
        self.assertEqual(bounded_text(value, 9533), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9532)

    def test_boundary_09534(self):
        value = "x" * 9534
        self.assertEqual(bounded_text(value, 9534), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9533)

    def test_boundary_09535(self):
        value = "x" * 9535
        self.assertEqual(bounded_text(value, 9535), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9534)

    def test_boundary_09536(self):
        value = "x" * 9536
        self.assertEqual(bounded_text(value, 9536), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9535)

    def test_boundary_09537(self):
        value = "x" * 9537
        self.assertEqual(bounded_text(value, 9537), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9536)

    def test_boundary_09538(self):
        value = "x" * 9538
        self.assertEqual(bounded_text(value, 9538), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9537)

    def test_boundary_09539(self):
        value = "x" * 9539
        self.assertEqual(bounded_text(value, 9539), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9538)

    def test_boundary_09540(self):
        value = "x" * 9540
        self.assertEqual(bounded_text(value, 9540), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9539)

    def test_boundary_09541(self):
        value = "x" * 9541
        self.assertEqual(bounded_text(value, 9541), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9540)

    def test_boundary_09542(self):
        value = "x" * 9542
        self.assertEqual(bounded_text(value, 9542), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9541)

    def test_boundary_09543(self):
        value = "x" * 9543
        self.assertEqual(bounded_text(value, 9543), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9542)

    def test_boundary_09544(self):
        value = "x" * 9544
        self.assertEqual(bounded_text(value, 9544), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9543)

    def test_boundary_09545(self):
        value = "x" * 9545
        self.assertEqual(bounded_text(value, 9545), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9544)

    def test_boundary_09546(self):
        value = "x" * 9546
        self.assertEqual(bounded_text(value, 9546), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9545)

    def test_boundary_09547(self):
        value = "x" * 9547
        self.assertEqual(bounded_text(value, 9547), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9546)

    def test_boundary_09548(self):
        value = "x" * 9548
        self.assertEqual(bounded_text(value, 9548), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9547)

    def test_boundary_09549(self):
        value = "x" * 9549
        self.assertEqual(bounded_text(value, 9549), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9548)

    def test_boundary_09550(self):
        value = "x" * 9550
        self.assertEqual(bounded_text(value, 9550), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9549)

    def test_boundary_09551(self):
        value = "x" * 9551
        self.assertEqual(bounded_text(value, 9551), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9550)

    def test_boundary_09552(self):
        value = "x" * 9552
        self.assertEqual(bounded_text(value, 9552), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9551)

    def test_boundary_09553(self):
        value = "x" * 9553
        self.assertEqual(bounded_text(value, 9553), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9552)

    def test_boundary_09554(self):
        value = "x" * 9554
        self.assertEqual(bounded_text(value, 9554), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9553)

    def test_boundary_09555(self):
        value = "x" * 9555
        self.assertEqual(bounded_text(value, 9555), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9554)

    def test_boundary_09556(self):
        value = "x" * 9556
        self.assertEqual(bounded_text(value, 9556), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9555)

    def test_boundary_09557(self):
        value = "x" * 9557
        self.assertEqual(bounded_text(value, 9557), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9556)

    def test_boundary_09558(self):
        value = "x" * 9558
        self.assertEqual(bounded_text(value, 9558), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9557)

    def test_boundary_09559(self):
        value = "x" * 9559
        self.assertEqual(bounded_text(value, 9559), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9558)

    def test_boundary_09560(self):
        value = "x" * 9560
        self.assertEqual(bounded_text(value, 9560), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9559)

    def test_boundary_09561(self):
        value = "x" * 9561
        self.assertEqual(bounded_text(value, 9561), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9560)

    def test_boundary_09562(self):
        value = "x" * 9562
        self.assertEqual(bounded_text(value, 9562), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9561)

    def test_boundary_09563(self):
        value = "x" * 9563
        self.assertEqual(bounded_text(value, 9563), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9562)

    def test_boundary_09564(self):
        value = "x" * 9564
        self.assertEqual(bounded_text(value, 9564), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9563)

    def test_boundary_09565(self):
        value = "x" * 9565
        self.assertEqual(bounded_text(value, 9565), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9564)

    def test_boundary_09566(self):
        value = "x" * 9566
        self.assertEqual(bounded_text(value, 9566), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9565)

    def test_boundary_09567(self):
        value = "x" * 9567
        self.assertEqual(bounded_text(value, 9567), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9566)

    def test_boundary_09568(self):
        value = "x" * 9568
        self.assertEqual(bounded_text(value, 9568), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9567)

    def test_boundary_09569(self):
        value = "x" * 9569
        self.assertEqual(bounded_text(value, 9569), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9568)

    def test_boundary_09570(self):
        value = "x" * 9570
        self.assertEqual(bounded_text(value, 9570), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9569)

    def test_boundary_09571(self):
        value = "x" * 9571
        self.assertEqual(bounded_text(value, 9571), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9570)

    def test_boundary_09572(self):
        value = "x" * 9572
        self.assertEqual(bounded_text(value, 9572), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9571)

    def test_boundary_09573(self):
        value = "x" * 9573
        self.assertEqual(bounded_text(value, 9573), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9572)

    def test_boundary_09574(self):
        value = "x" * 9574
        self.assertEqual(bounded_text(value, 9574), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9573)

    def test_boundary_09575(self):
        value = "x" * 9575
        self.assertEqual(bounded_text(value, 9575), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9574)

    def test_boundary_09576(self):
        value = "x" * 9576
        self.assertEqual(bounded_text(value, 9576), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9575)

    def test_boundary_09577(self):
        value = "x" * 9577
        self.assertEqual(bounded_text(value, 9577), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9576)

    def test_boundary_09578(self):
        value = "x" * 9578
        self.assertEqual(bounded_text(value, 9578), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9577)

    def test_boundary_09579(self):
        value = "x" * 9579
        self.assertEqual(bounded_text(value, 9579), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9578)

    def test_boundary_09580(self):
        value = "x" * 9580
        self.assertEqual(bounded_text(value, 9580), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9579)

    def test_boundary_09581(self):
        value = "x" * 9581
        self.assertEqual(bounded_text(value, 9581), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9580)

    def test_boundary_09582(self):
        value = "x" * 9582
        self.assertEqual(bounded_text(value, 9582), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9581)

    def test_boundary_09583(self):
        value = "x" * 9583
        self.assertEqual(bounded_text(value, 9583), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9582)

    def test_boundary_09584(self):
        value = "x" * 9584
        self.assertEqual(bounded_text(value, 9584), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9583)

    def test_boundary_09585(self):
        value = "x" * 9585
        self.assertEqual(bounded_text(value, 9585), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9584)

    def test_boundary_09586(self):
        value = "x" * 9586
        self.assertEqual(bounded_text(value, 9586), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9585)

    def test_boundary_09587(self):
        value = "x" * 9587
        self.assertEqual(bounded_text(value, 9587), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9586)

    def test_boundary_09588(self):
        value = "x" * 9588
        self.assertEqual(bounded_text(value, 9588), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9587)

    def test_boundary_09589(self):
        value = "x" * 9589
        self.assertEqual(bounded_text(value, 9589), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9588)

    def test_boundary_09590(self):
        value = "x" * 9590
        self.assertEqual(bounded_text(value, 9590), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9589)

    def test_boundary_09591(self):
        value = "x" * 9591
        self.assertEqual(bounded_text(value, 9591), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9590)

    def test_boundary_09592(self):
        value = "x" * 9592
        self.assertEqual(bounded_text(value, 9592), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9591)

    def test_boundary_09593(self):
        value = "x" * 9593
        self.assertEqual(bounded_text(value, 9593), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9592)

    def test_boundary_09594(self):
        value = "x" * 9594
        self.assertEqual(bounded_text(value, 9594), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9593)

    def test_boundary_09595(self):
        value = "x" * 9595
        self.assertEqual(bounded_text(value, 9595), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9594)

    def test_boundary_09596(self):
        value = "x" * 9596
        self.assertEqual(bounded_text(value, 9596), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9595)

    def test_boundary_09597(self):
        value = "x" * 9597
        self.assertEqual(bounded_text(value, 9597), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9596)

    def test_boundary_09598(self):
        value = "x" * 9598
        self.assertEqual(bounded_text(value, 9598), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9597)

    def test_boundary_09599(self):
        value = "x" * 9599
        self.assertEqual(bounded_text(value, 9599), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9598)

    def test_boundary_09600(self):
        value = "x" * 9600
        self.assertEqual(bounded_text(value, 9600), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 9599)

