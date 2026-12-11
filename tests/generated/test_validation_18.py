"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_07201(self):
        value = "x" * 7201
        self.assertEqual(bounded_text(value, 7201), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7200)

    def test_boundary_07202(self):
        value = "x" * 7202
        self.assertEqual(bounded_text(value, 7202), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7201)

    def test_boundary_07203(self):
        value = "x" * 7203
        self.assertEqual(bounded_text(value, 7203), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7202)

    def test_boundary_07204(self):
        value = "x" * 7204
        self.assertEqual(bounded_text(value, 7204), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7203)

    def test_boundary_07205(self):
        value = "x" * 7205
        self.assertEqual(bounded_text(value, 7205), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7204)

    def test_boundary_07206(self):
        value = "x" * 7206
        self.assertEqual(bounded_text(value, 7206), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7205)

    def test_boundary_07207(self):
        value = "x" * 7207
        self.assertEqual(bounded_text(value, 7207), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7206)

    def test_boundary_07208(self):
        value = "x" * 7208
        self.assertEqual(bounded_text(value, 7208), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7207)

    def test_boundary_07209(self):
        value = "x" * 7209
        self.assertEqual(bounded_text(value, 7209), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7208)

    def test_boundary_07210(self):
        value = "x" * 7210
        self.assertEqual(bounded_text(value, 7210), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7209)

    def test_boundary_07211(self):
        value = "x" * 7211
        self.assertEqual(bounded_text(value, 7211), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7210)

    def test_boundary_07212(self):
        value = "x" * 7212
        self.assertEqual(bounded_text(value, 7212), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7211)

    def test_boundary_07213(self):
        value = "x" * 7213
        self.assertEqual(bounded_text(value, 7213), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7212)

    def test_boundary_07214(self):
        value = "x" * 7214
        self.assertEqual(bounded_text(value, 7214), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7213)

    def test_boundary_07215(self):
        value = "x" * 7215
        self.assertEqual(bounded_text(value, 7215), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7214)

    def test_boundary_07216(self):
        value = "x" * 7216
        self.assertEqual(bounded_text(value, 7216), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7215)

    def test_boundary_07217(self):
        value = "x" * 7217
        self.assertEqual(bounded_text(value, 7217), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7216)

    def test_boundary_07218(self):
        value = "x" * 7218
        self.assertEqual(bounded_text(value, 7218), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7217)

    def test_boundary_07219(self):
        value = "x" * 7219
        self.assertEqual(bounded_text(value, 7219), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7218)

    def test_boundary_07220(self):
        value = "x" * 7220
        self.assertEqual(bounded_text(value, 7220), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7219)

    def test_boundary_07221(self):
        value = "x" * 7221
        self.assertEqual(bounded_text(value, 7221), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7220)

    def test_boundary_07222(self):
        value = "x" * 7222
        self.assertEqual(bounded_text(value, 7222), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7221)

    def test_boundary_07223(self):
        value = "x" * 7223
        self.assertEqual(bounded_text(value, 7223), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7222)

    def test_boundary_07224(self):
        value = "x" * 7224
        self.assertEqual(bounded_text(value, 7224), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7223)

    def test_boundary_07225(self):
        value = "x" * 7225
        self.assertEqual(bounded_text(value, 7225), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7224)

    def test_boundary_07226(self):
        value = "x" * 7226
        self.assertEqual(bounded_text(value, 7226), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7225)

    def test_boundary_07227(self):
        value = "x" * 7227
        self.assertEqual(bounded_text(value, 7227), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7226)

    def test_boundary_07228(self):
        value = "x" * 7228
        self.assertEqual(bounded_text(value, 7228), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7227)

    def test_boundary_07229(self):
        value = "x" * 7229
        self.assertEqual(bounded_text(value, 7229), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7228)

    def test_boundary_07230(self):
        value = "x" * 7230
        self.assertEqual(bounded_text(value, 7230), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7229)

    def test_boundary_07231(self):
        value = "x" * 7231
        self.assertEqual(bounded_text(value, 7231), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7230)

    def test_boundary_07232(self):
        value = "x" * 7232
        self.assertEqual(bounded_text(value, 7232), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7231)

    def test_boundary_07233(self):
        value = "x" * 7233
        self.assertEqual(bounded_text(value, 7233), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7232)

    def test_boundary_07234(self):
        value = "x" * 7234
        self.assertEqual(bounded_text(value, 7234), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7233)

    def test_boundary_07235(self):
        value = "x" * 7235
        self.assertEqual(bounded_text(value, 7235), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7234)

    def test_boundary_07236(self):
        value = "x" * 7236
        self.assertEqual(bounded_text(value, 7236), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7235)

    def test_boundary_07237(self):
        value = "x" * 7237
        self.assertEqual(bounded_text(value, 7237), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7236)

    def test_boundary_07238(self):
        value = "x" * 7238
        self.assertEqual(bounded_text(value, 7238), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7237)

    def test_boundary_07239(self):
        value = "x" * 7239
        self.assertEqual(bounded_text(value, 7239), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7238)

    def test_boundary_07240(self):
        value = "x" * 7240
        self.assertEqual(bounded_text(value, 7240), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7239)

    def test_boundary_07241(self):
        value = "x" * 7241
        self.assertEqual(bounded_text(value, 7241), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7240)

    def test_boundary_07242(self):
        value = "x" * 7242
        self.assertEqual(bounded_text(value, 7242), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7241)

    def test_boundary_07243(self):
        value = "x" * 7243
        self.assertEqual(bounded_text(value, 7243), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7242)

    def test_boundary_07244(self):
        value = "x" * 7244
        self.assertEqual(bounded_text(value, 7244), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7243)

    def test_boundary_07245(self):
        value = "x" * 7245
        self.assertEqual(bounded_text(value, 7245), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7244)

    def test_boundary_07246(self):
        value = "x" * 7246
        self.assertEqual(bounded_text(value, 7246), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7245)

    def test_boundary_07247(self):
        value = "x" * 7247
        self.assertEqual(bounded_text(value, 7247), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7246)

    def test_boundary_07248(self):
        value = "x" * 7248
        self.assertEqual(bounded_text(value, 7248), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7247)

    def test_boundary_07249(self):
        value = "x" * 7249
        self.assertEqual(bounded_text(value, 7249), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7248)

    def test_boundary_07250(self):
        value = "x" * 7250
        self.assertEqual(bounded_text(value, 7250), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7249)

    def test_boundary_07251(self):
        value = "x" * 7251
        self.assertEqual(bounded_text(value, 7251), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7250)

    def test_boundary_07252(self):
        value = "x" * 7252
        self.assertEqual(bounded_text(value, 7252), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7251)

    def test_boundary_07253(self):
        value = "x" * 7253
        self.assertEqual(bounded_text(value, 7253), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7252)

    def test_boundary_07254(self):
        value = "x" * 7254
        self.assertEqual(bounded_text(value, 7254), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7253)

    def test_boundary_07255(self):
        value = "x" * 7255
        self.assertEqual(bounded_text(value, 7255), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7254)

    def test_boundary_07256(self):
        value = "x" * 7256
        self.assertEqual(bounded_text(value, 7256), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7255)

    def test_boundary_07257(self):
        value = "x" * 7257
        self.assertEqual(bounded_text(value, 7257), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7256)

    def test_boundary_07258(self):
        value = "x" * 7258
        self.assertEqual(bounded_text(value, 7258), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7257)

    def test_boundary_07259(self):
        value = "x" * 7259
        self.assertEqual(bounded_text(value, 7259), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7258)

    def test_boundary_07260(self):
        value = "x" * 7260
        self.assertEqual(bounded_text(value, 7260), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7259)

    def test_boundary_07261(self):
        value = "x" * 7261
        self.assertEqual(bounded_text(value, 7261), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7260)

    def test_boundary_07262(self):
        value = "x" * 7262
        self.assertEqual(bounded_text(value, 7262), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7261)

    def test_boundary_07263(self):
        value = "x" * 7263
        self.assertEqual(bounded_text(value, 7263), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7262)

    def test_boundary_07264(self):
        value = "x" * 7264
        self.assertEqual(bounded_text(value, 7264), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7263)

    def test_boundary_07265(self):
        value = "x" * 7265
        self.assertEqual(bounded_text(value, 7265), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7264)

    def test_boundary_07266(self):
        value = "x" * 7266
        self.assertEqual(bounded_text(value, 7266), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7265)

    def test_boundary_07267(self):
        value = "x" * 7267
        self.assertEqual(bounded_text(value, 7267), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7266)

    def test_boundary_07268(self):
        value = "x" * 7268
        self.assertEqual(bounded_text(value, 7268), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7267)

    def test_boundary_07269(self):
        value = "x" * 7269
        self.assertEqual(bounded_text(value, 7269), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7268)

    def test_boundary_07270(self):
        value = "x" * 7270
        self.assertEqual(bounded_text(value, 7270), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7269)

    def test_boundary_07271(self):
        value = "x" * 7271
        self.assertEqual(bounded_text(value, 7271), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7270)

    def test_boundary_07272(self):
        value = "x" * 7272
        self.assertEqual(bounded_text(value, 7272), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7271)

    def test_boundary_07273(self):
        value = "x" * 7273
        self.assertEqual(bounded_text(value, 7273), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7272)

    def test_boundary_07274(self):
        value = "x" * 7274
        self.assertEqual(bounded_text(value, 7274), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7273)

    def test_boundary_07275(self):
        value = "x" * 7275
        self.assertEqual(bounded_text(value, 7275), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7274)

    def test_boundary_07276(self):
        value = "x" * 7276
        self.assertEqual(bounded_text(value, 7276), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7275)

    def test_boundary_07277(self):
        value = "x" * 7277
        self.assertEqual(bounded_text(value, 7277), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7276)

    def test_boundary_07278(self):
        value = "x" * 7278
        self.assertEqual(bounded_text(value, 7278), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7277)

    def test_boundary_07279(self):
        value = "x" * 7279
        self.assertEqual(bounded_text(value, 7279), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7278)

    def test_boundary_07280(self):
        value = "x" * 7280
        self.assertEqual(bounded_text(value, 7280), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7279)

    def test_boundary_07281(self):
        value = "x" * 7281
        self.assertEqual(bounded_text(value, 7281), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7280)

    def test_boundary_07282(self):
        value = "x" * 7282
        self.assertEqual(bounded_text(value, 7282), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7281)

    def test_boundary_07283(self):
        value = "x" * 7283
        self.assertEqual(bounded_text(value, 7283), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7282)

    def test_boundary_07284(self):
        value = "x" * 7284
        self.assertEqual(bounded_text(value, 7284), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7283)

    def test_boundary_07285(self):
        value = "x" * 7285
        self.assertEqual(bounded_text(value, 7285), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7284)

    def test_boundary_07286(self):
        value = "x" * 7286
        self.assertEqual(bounded_text(value, 7286), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7285)

    def test_boundary_07287(self):
        value = "x" * 7287
        self.assertEqual(bounded_text(value, 7287), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7286)

    def test_boundary_07288(self):
        value = "x" * 7288
        self.assertEqual(bounded_text(value, 7288), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7287)

    def test_boundary_07289(self):
        value = "x" * 7289
        self.assertEqual(bounded_text(value, 7289), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7288)

    def test_boundary_07290(self):
        value = "x" * 7290
        self.assertEqual(bounded_text(value, 7290), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7289)

    def test_boundary_07291(self):
        value = "x" * 7291
        self.assertEqual(bounded_text(value, 7291), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7290)

    def test_boundary_07292(self):
        value = "x" * 7292
        self.assertEqual(bounded_text(value, 7292), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7291)

    def test_boundary_07293(self):
        value = "x" * 7293
        self.assertEqual(bounded_text(value, 7293), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7292)

    def test_boundary_07294(self):
        value = "x" * 7294
        self.assertEqual(bounded_text(value, 7294), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7293)

    def test_boundary_07295(self):
        value = "x" * 7295
        self.assertEqual(bounded_text(value, 7295), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7294)

    def test_boundary_07296(self):
        value = "x" * 7296
        self.assertEqual(bounded_text(value, 7296), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7295)

    def test_boundary_07297(self):
        value = "x" * 7297
        self.assertEqual(bounded_text(value, 7297), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7296)

    def test_boundary_07298(self):
        value = "x" * 7298
        self.assertEqual(bounded_text(value, 7298), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7297)

    def test_boundary_07299(self):
        value = "x" * 7299
        self.assertEqual(bounded_text(value, 7299), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7298)

    def test_boundary_07300(self):
        value = "x" * 7300
        self.assertEqual(bounded_text(value, 7300), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7299)

    def test_boundary_07301(self):
        value = "x" * 7301
        self.assertEqual(bounded_text(value, 7301), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7300)

    def test_boundary_07302(self):
        value = "x" * 7302
        self.assertEqual(bounded_text(value, 7302), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7301)

    def test_boundary_07303(self):
        value = "x" * 7303
        self.assertEqual(bounded_text(value, 7303), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7302)

    def test_boundary_07304(self):
        value = "x" * 7304
        self.assertEqual(bounded_text(value, 7304), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7303)

    def test_boundary_07305(self):
        value = "x" * 7305
        self.assertEqual(bounded_text(value, 7305), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7304)

    def test_boundary_07306(self):
        value = "x" * 7306
        self.assertEqual(bounded_text(value, 7306), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7305)

    def test_boundary_07307(self):
        value = "x" * 7307
        self.assertEqual(bounded_text(value, 7307), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7306)

    def test_boundary_07308(self):
        value = "x" * 7308
        self.assertEqual(bounded_text(value, 7308), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7307)

    def test_boundary_07309(self):
        value = "x" * 7309
        self.assertEqual(bounded_text(value, 7309), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7308)

    def test_boundary_07310(self):
        value = "x" * 7310
        self.assertEqual(bounded_text(value, 7310), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7309)

    def test_boundary_07311(self):
        value = "x" * 7311
        self.assertEqual(bounded_text(value, 7311), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7310)

    def test_boundary_07312(self):
        value = "x" * 7312
        self.assertEqual(bounded_text(value, 7312), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7311)

    def test_boundary_07313(self):
        value = "x" * 7313
        self.assertEqual(bounded_text(value, 7313), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7312)

    def test_boundary_07314(self):
        value = "x" * 7314
        self.assertEqual(bounded_text(value, 7314), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7313)

    def test_boundary_07315(self):
        value = "x" * 7315
        self.assertEqual(bounded_text(value, 7315), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7314)

    def test_boundary_07316(self):
        value = "x" * 7316
        self.assertEqual(bounded_text(value, 7316), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7315)

    def test_boundary_07317(self):
        value = "x" * 7317
        self.assertEqual(bounded_text(value, 7317), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7316)

    def test_boundary_07318(self):
        value = "x" * 7318
        self.assertEqual(bounded_text(value, 7318), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7317)

    def test_boundary_07319(self):
        value = "x" * 7319
        self.assertEqual(bounded_text(value, 7319), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7318)

    def test_boundary_07320(self):
        value = "x" * 7320
        self.assertEqual(bounded_text(value, 7320), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7319)

    def test_boundary_07321(self):
        value = "x" * 7321
        self.assertEqual(bounded_text(value, 7321), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7320)

    def test_boundary_07322(self):
        value = "x" * 7322
        self.assertEqual(bounded_text(value, 7322), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7321)

    def test_boundary_07323(self):
        value = "x" * 7323
        self.assertEqual(bounded_text(value, 7323), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7322)

    def test_boundary_07324(self):
        value = "x" * 7324
        self.assertEqual(bounded_text(value, 7324), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7323)

    def test_boundary_07325(self):
        value = "x" * 7325
        self.assertEqual(bounded_text(value, 7325), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7324)

    def test_boundary_07326(self):
        value = "x" * 7326
        self.assertEqual(bounded_text(value, 7326), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7325)

    def test_boundary_07327(self):
        value = "x" * 7327
        self.assertEqual(bounded_text(value, 7327), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7326)

    def test_boundary_07328(self):
        value = "x" * 7328
        self.assertEqual(bounded_text(value, 7328), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7327)

    def test_boundary_07329(self):
        value = "x" * 7329
        self.assertEqual(bounded_text(value, 7329), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7328)

    def test_boundary_07330(self):
        value = "x" * 7330
        self.assertEqual(bounded_text(value, 7330), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7329)

    def test_boundary_07331(self):
        value = "x" * 7331
        self.assertEqual(bounded_text(value, 7331), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7330)

    def test_boundary_07332(self):
        value = "x" * 7332
        self.assertEqual(bounded_text(value, 7332), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7331)

    def test_boundary_07333(self):
        value = "x" * 7333
        self.assertEqual(bounded_text(value, 7333), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7332)

    def test_boundary_07334(self):
        value = "x" * 7334
        self.assertEqual(bounded_text(value, 7334), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7333)

    def test_boundary_07335(self):
        value = "x" * 7335
        self.assertEqual(bounded_text(value, 7335), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7334)

    def test_boundary_07336(self):
        value = "x" * 7336
        self.assertEqual(bounded_text(value, 7336), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7335)

    def test_boundary_07337(self):
        value = "x" * 7337
        self.assertEqual(bounded_text(value, 7337), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7336)

    def test_boundary_07338(self):
        value = "x" * 7338
        self.assertEqual(bounded_text(value, 7338), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7337)

    def test_boundary_07339(self):
        value = "x" * 7339
        self.assertEqual(bounded_text(value, 7339), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7338)

    def test_boundary_07340(self):
        value = "x" * 7340
        self.assertEqual(bounded_text(value, 7340), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7339)

    def test_boundary_07341(self):
        value = "x" * 7341
        self.assertEqual(bounded_text(value, 7341), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7340)

    def test_boundary_07342(self):
        value = "x" * 7342
        self.assertEqual(bounded_text(value, 7342), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7341)

    def test_boundary_07343(self):
        value = "x" * 7343
        self.assertEqual(bounded_text(value, 7343), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7342)

    def test_boundary_07344(self):
        value = "x" * 7344
        self.assertEqual(bounded_text(value, 7344), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7343)

    def test_boundary_07345(self):
        value = "x" * 7345
        self.assertEqual(bounded_text(value, 7345), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7344)

    def test_boundary_07346(self):
        value = "x" * 7346
        self.assertEqual(bounded_text(value, 7346), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7345)

    def test_boundary_07347(self):
        value = "x" * 7347
        self.assertEqual(bounded_text(value, 7347), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7346)

    def test_boundary_07348(self):
        value = "x" * 7348
        self.assertEqual(bounded_text(value, 7348), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7347)

    def test_boundary_07349(self):
        value = "x" * 7349
        self.assertEqual(bounded_text(value, 7349), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7348)

    def test_boundary_07350(self):
        value = "x" * 7350
        self.assertEqual(bounded_text(value, 7350), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7349)

    def test_boundary_07351(self):
        value = "x" * 7351
        self.assertEqual(bounded_text(value, 7351), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7350)

    def test_boundary_07352(self):
        value = "x" * 7352
        self.assertEqual(bounded_text(value, 7352), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7351)

    def test_boundary_07353(self):
        value = "x" * 7353
        self.assertEqual(bounded_text(value, 7353), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7352)

    def test_boundary_07354(self):
        value = "x" * 7354
        self.assertEqual(bounded_text(value, 7354), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7353)

    def test_boundary_07355(self):
        value = "x" * 7355
        self.assertEqual(bounded_text(value, 7355), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7354)

    def test_boundary_07356(self):
        value = "x" * 7356
        self.assertEqual(bounded_text(value, 7356), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7355)

    def test_boundary_07357(self):
        value = "x" * 7357
        self.assertEqual(bounded_text(value, 7357), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7356)

    def test_boundary_07358(self):
        value = "x" * 7358
        self.assertEqual(bounded_text(value, 7358), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7357)

    def test_boundary_07359(self):
        value = "x" * 7359
        self.assertEqual(bounded_text(value, 7359), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7358)

    def test_boundary_07360(self):
        value = "x" * 7360
        self.assertEqual(bounded_text(value, 7360), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7359)

    def test_boundary_07361(self):
        value = "x" * 7361
        self.assertEqual(bounded_text(value, 7361), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7360)

    def test_boundary_07362(self):
        value = "x" * 7362
        self.assertEqual(bounded_text(value, 7362), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7361)

    def test_boundary_07363(self):
        value = "x" * 7363
        self.assertEqual(bounded_text(value, 7363), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7362)

    def test_boundary_07364(self):
        value = "x" * 7364
        self.assertEqual(bounded_text(value, 7364), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7363)

    def test_boundary_07365(self):
        value = "x" * 7365
        self.assertEqual(bounded_text(value, 7365), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7364)

    def test_boundary_07366(self):
        value = "x" * 7366
        self.assertEqual(bounded_text(value, 7366), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7365)

    def test_boundary_07367(self):
        value = "x" * 7367
        self.assertEqual(bounded_text(value, 7367), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7366)

    def test_boundary_07368(self):
        value = "x" * 7368
        self.assertEqual(bounded_text(value, 7368), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7367)

    def test_boundary_07369(self):
        value = "x" * 7369
        self.assertEqual(bounded_text(value, 7369), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7368)

    def test_boundary_07370(self):
        value = "x" * 7370
        self.assertEqual(bounded_text(value, 7370), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7369)

    def test_boundary_07371(self):
        value = "x" * 7371
        self.assertEqual(bounded_text(value, 7371), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7370)

    def test_boundary_07372(self):
        value = "x" * 7372
        self.assertEqual(bounded_text(value, 7372), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7371)

    def test_boundary_07373(self):
        value = "x" * 7373
        self.assertEqual(bounded_text(value, 7373), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7372)

    def test_boundary_07374(self):
        value = "x" * 7374
        self.assertEqual(bounded_text(value, 7374), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7373)

    def test_boundary_07375(self):
        value = "x" * 7375
        self.assertEqual(bounded_text(value, 7375), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7374)

    def test_boundary_07376(self):
        value = "x" * 7376
        self.assertEqual(bounded_text(value, 7376), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7375)

    def test_boundary_07377(self):
        value = "x" * 7377
        self.assertEqual(bounded_text(value, 7377), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7376)

    def test_boundary_07378(self):
        value = "x" * 7378
        self.assertEqual(bounded_text(value, 7378), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7377)

    def test_boundary_07379(self):
        value = "x" * 7379
        self.assertEqual(bounded_text(value, 7379), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7378)

    def test_boundary_07380(self):
        value = "x" * 7380
        self.assertEqual(bounded_text(value, 7380), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7379)

    def test_boundary_07381(self):
        value = "x" * 7381
        self.assertEqual(bounded_text(value, 7381), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7380)

    def test_boundary_07382(self):
        value = "x" * 7382
        self.assertEqual(bounded_text(value, 7382), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7381)

    def test_boundary_07383(self):
        value = "x" * 7383
        self.assertEqual(bounded_text(value, 7383), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7382)

    def test_boundary_07384(self):
        value = "x" * 7384
        self.assertEqual(bounded_text(value, 7384), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7383)

    def test_boundary_07385(self):
        value = "x" * 7385
        self.assertEqual(bounded_text(value, 7385), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7384)

    def test_boundary_07386(self):
        value = "x" * 7386
        self.assertEqual(bounded_text(value, 7386), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7385)

    def test_boundary_07387(self):
        value = "x" * 7387
        self.assertEqual(bounded_text(value, 7387), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7386)

    def test_boundary_07388(self):
        value = "x" * 7388
        self.assertEqual(bounded_text(value, 7388), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7387)

    def test_boundary_07389(self):
        value = "x" * 7389
        self.assertEqual(bounded_text(value, 7389), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7388)

    def test_boundary_07390(self):
        value = "x" * 7390
        self.assertEqual(bounded_text(value, 7390), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7389)

    def test_boundary_07391(self):
        value = "x" * 7391
        self.assertEqual(bounded_text(value, 7391), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7390)

    def test_boundary_07392(self):
        value = "x" * 7392
        self.assertEqual(bounded_text(value, 7392), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7391)

    def test_boundary_07393(self):
        value = "x" * 7393
        self.assertEqual(bounded_text(value, 7393), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7392)

    def test_boundary_07394(self):
        value = "x" * 7394
        self.assertEqual(bounded_text(value, 7394), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7393)

    def test_boundary_07395(self):
        value = "x" * 7395
        self.assertEqual(bounded_text(value, 7395), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7394)

    def test_boundary_07396(self):
        value = "x" * 7396
        self.assertEqual(bounded_text(value, 7396), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7395)

    def test_boundary_07397(self):
        value = "x" * 7397
        self.assertEqual(bounded_text(value, 7397), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7396)

    def test_boundary_07398(self):
        value = "x" * 7398
        self.assertEqual(bounded_text(value, 7398), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7397)

    def test_boundary_07399(self):
        value = "x" * 7399
        self.assertEqual(bounded_text(value, 7399), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7398)

    def test_boundary_07400(self):
        value = "x" * 7400
        self.assertEqual(bounded_text(value, 7400), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7399)

    def test_boundary_07401(self):
        value = "x" * 7401
        self.assertEqual(bounded_text(value, 7401), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7400)

    def test_boundary_07402(self):
        value = "x" * 7402
        self.assertEqual(bounded_text(value, 7402), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7401)

    def test_boundary_07403(self):
        value = "x" * 7403
        self.assertEqual(bounded_text(value, 7403), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7402)

    def test_boundary_07404(self):
        value = "x" * 7404
        self.assertEqual(bounded_text(value, 7404), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7403)

    def test_boundary_07405(self):
        value = "x" * 7405
        self.assertEqual(bounded_text(value, 7405), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7404)

    def test_boundary_07406(self):
        value = "x" * 7406
        self.assertEqual(bounded_text(value, 7406), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7405)

    def test_boundary_07407(self):
        value = "x" * 7407
        self.assertEqual(bounded_text(value, 7407), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7406)

    def test_boundary_07408(self):
        value = "x" * 7408
        self.assertEqual(bounded_text(value, 7408), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7407)

    def test_boundary_07409(self):
        value = "x" * 7409
        self.assertEqual(bounded_text(value, 7409), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7408)

    def test_boundary_07410(self):
        value = "x" * 7410
        self.assertEqual(bounded_text(value, 7410), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7409)

    def test_boundary_07411(self):
        value = "x" * 7411
        self.assertEqual(bounded_text(value, 7411), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7410)

    def test_boundary_07412(self):
        value = "x" * 7412
        self.assertEqual(bounded_text(value, 7412), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7411)

    def test_boundary_07413(self):
        value = "x" * 7413
        self.assertEqual(bounded_text(value, 7413), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7412)

    def test_boundary_07414(self):
        value = "x" * 7414
        self.assertEqual(bounded_text(value, 7414), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7413)

    def test_boundary_07415(self):
        value = "x" * 7415
        self.assertEqual(bounded_text(value, 7415), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7414)

    def test_boundary_07416(self):
        value = "x" * 7416
        self.assertEqual(bounded_text(value, 7416), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7415)

    def test_boundary_07417(self):
        value = "x" * 7417
        self.assertEqual(bounded_text(value, 7417), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7416)

    def test_boundary_07418(self):
        value = "x" * 7418
        self.assertEqual(bounded_text(value, 7418), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7417)

    def test_boundary_07419(self):
        value = "x" * 7419
        self.assertEqual(bounded_text(value, 7419), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7418)

    def test_boundary_07420(self):
        value = "x" * 7420
        self.assertEqual(bounded_text(value, 7420), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7419)

    def test_boundary_07421(self):
        value = "x" * 7421
        self.assertEqual(bounded_text(value, 7421), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7420)

    def test_boundary_07422(self):
        value = "x" * 7422
        self.assertEqual(bounded_text(value, 7422), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7421)

    def test_boundary_07423(self):
        value = "x" * 7423
        self.assertEqual(bounded_text(value, 7423), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7422)

    def test_boundary_07424(self):
        value = "x" * 7424
        self.assertEqual(bounded_text(value, 7424), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7423)

    def test_boundary_07425(self):
        value = "x" * 7425
        self.assertEqual(bounded_text(value, 7425), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7424)

    def test_boundary_07426(self):
        value = "x" * 7426
        self.assertEqual(bounded_text(value, 7426), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7425)

    def test_boundary_07427(self):
        value = "x" * 7427
        self.assertEqual(bounded_text(value, 7427), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7426)

    def test_boundary_07428(self):
        value = "x" * 7428
        self.assertEqual(bounded_text(value, 7428), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7427)

    def test_boundary_07429(self):
        value = "x" * 7429
        self.assertEqual(bounded_text(value, 7429), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7428)

    def test_boundary_07430(self):
        value = "x" * 7430
        self.assertEqual(bounded_text(value, 7430), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7429)

    def test_boundary_07431(self):
        value = "x" * 7431
        self.assertEqual(bounded_text(value, 7431), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7430)

    def test_boundary_07432(self):
        value = "x" * 7432
        self.assertEqual(bounded_text(value, 7432), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7431)

    def test_boundary_07433(self):
        value = "x" * 7433
        self.assertEqual(bounded_text(value, 7433), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7432)

    def test_boundary_07434(self):
        value = "x" * 7434
        self.assertEqual(bounded_text(value, 7434), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7433)

    def test_boundary_07435(self):
        value = "x" * 7435
        self.assertEqual(bounded_text(value, 7435), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7434)

    def test_boundary_07436(self):
        value = "x" * 7436
        self.assertEqual(bounded_text(value, 7436), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7435)

    def test_boundary_07437(self):
        value = "x" * 7437
        self.assertEqual(bounded_text(value, 7437), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7436)

    def test_boundary_07438(self):
        value = "x" * 7438
        self.assertEqual(bounded_text(value, 7438), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7437)

    def test_boundary_07439(self):
        value = "x" * 7439
        self.assertEqual(bounded_text(value, 7439), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7438)

    def test_boundary_07440(self):
        value = "x" * 7440
        self.assertEqual(bounded_text(value, 7440), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7439)

    def test_boundary_07441(self):
        value = "x" * 7441
        self.assertEqual(bounded_text(value, 7441), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7440)

    def test_boundary_07442(self):
        value = "x" * 7442
        self.assertEqual(bounded_text(value, 7442), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7441)

    def test_boundary_07443(self):
        value = "x" * 7443
        self.assertEqual(bounded_text(value, 7443), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7442)

    def test_boundary_07444(self):
        value = "x" * 7444
        self.assertEqual(bounded_text(value, 7444), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7443)

    def test_boundary_07445(self):
        value = "x" * 7445
        self.assertEqual(bounded_text(value, 7445), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7444)

    def test_boundary_07446(self):
        value = "x" * 7446
        self.assertEqual(bounded_text(value, 7446), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7445)

    def test_boundary_07447(self):
        value = "x" * 7447
        self.assertEqual(bounded_text(value, 7447), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7446)

    def test_boundary_07448(self):
        value = "x" * 7448
        self.assertEqual(bounded_text(value, 7448), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7447)

    def test_boundary_07449(self):
        value = "x" * 7449
        self.assertEqual(bounded_text(value, 7449), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7448)

    def test_boundary_07450(self):
        value = "x" * 7450
        self.assertEqual(bounded_text(value, 7450), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7449)

    def test_boundary_07451(self):
        value = "x" * 7451
        self.assertEqual(bounded_text(value, 7451), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7450)

    def test_boundary_07452(self):
        value = "x" * 7452
        self.assertEqual(bounded_text(value, 7452), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7451)

    def test_boundary_07453(self):
        value = "x" * 7453
        self.assertEqual(bounded_text(value, 7453), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7452)

    def test_boundary_07454(self):
        value = "x" * 7454
        self.assertEqual(bounded_text(value, 7454), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7453)

    def test_boundary_07455(self):
        value = "x" * 7455
        self.assertEqual(bounded_text(value, 7455), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7454)

    def test_boundary_07456(self):
        value = "x" * 7456
        self.assertEqual(bounded_text(value, 7456), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7455)

    def test_boundary_07457(self):
        value = "x" * 7457
        self.assertEqual(bounded_text(value, 7457), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7456)

    def test_boundary_07458(self):
        value = "x" * 7458
        self.assertEqual(bounded_text(value, 7458), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7457)

    def test_boundary_07459(self):
        value = "x" * 7459
        self.assertEqual(bounded_text(value, 7459), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7458)

    def test_boundary_07460(self):
        value = "x" * 7460
        self.assertEqual(bounded_text(value, 7460), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7459)

    def test_boundary_07461(self):
        value = "x" * 7461
        self.assertEqual(bounded_text(value, 7461), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7460)

    def test_boundary_07462(self):
        value = "x" * 7462
        self.assertEqual(bounded_text(value, 7462), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7461)

    def test_boundary_07463(self):
        value = "x" * 7463
        self.assertEqual(bounded_text(value, 7463), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7462)

    def test_boundary_07464(self):
        value = "x" * 7464
        self.assertEqual(bounded_text(value, 7464), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7463)

    def test_boundary_07465(self):
        value = "x" * 7465
        self.assertEqual(bounded_text(value, 7465), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7464)

    def test_boundary_07466(self):
        value = "x" * 7466
        self.assertEqual(bounded_text(value, 7466), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7465)

    def test_boundary_07467(self):
        value = "x" * 7467
        self.assertEqual(bounded_text(value, 7467), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7466)

    def test_boundary_07468(self):
        value = "x" * 7468
        self.assertEqual(bounded_text(value, 7468), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7467)

    def test_boundary_07469(self):
        value = "x" * 7469
        self.assertEqual(bounded_text(value, 7469), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7468)

    def test_boundary_07470(self):
        value = "x" * 7470
        self.assertEqual(bounded_text(value, 7470), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7469)

    def test_boundary_07471(self):
        value = "x" * 7471
        self.assertEqual(bounded_text(value, 7471), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7470)

    def test_boundary_07472(self):
        value = "x" * 7472
        self.assertEqual(bounded_text(value, 7472), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7471)

    def test_boundary_07473(self):
        value = "x" * 7473
        self.assertEqual(bounded_text(value, 7473), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7472)

    def test_boundary_07474(self):
        value = "x" * 7474
        self.assertEqual(bounded_text(value, 7474), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7473)

    def test_boundary_07475(self):
        value = "x" * 7475
        self.assertEqual(bounded_text(value, 7475), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7474)

    def test_boundary_07476(self):
        value = "x" * 7476
        self.assertEqual(bounded_text(value, 7476), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7475)

    def test_boundary_07477(self):
        value = "x" * 7477
        self.assertEqual(bounded_text(value, 7477), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7476)

    def test_boundary_07478(self):
        value = "x" * 7478
        self.assertEqual(bounded_text(value, 7478), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7477)

    def test_boundary_07479(self):
        value = "x" * 7479
        self.assertEqual(bounded_text(value, 7479), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7478)

    def test_boundary_07480(self):
        value = "x" * 7480
        self.assertEqual(bounded_text(value, 7480), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7479)

    def test_boundary_07481(self):
        value = "x" * 7481
        self.assertEqual(bounded_text(value, 7481), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7480)

    def test_boundary_07482(self):
        value = "x" * 7482
        self.assertEqual(bounded_text(value, 7482), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7481)

    def test_boundary_07483(self):
        value = "x" * 7483
        self.assertEqual(bounded_text(value, 7483), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7482)

    def test_boundary_07484(self):
        value = "x" * 7484
        self.assertEqual(bounded_text(value, 7484), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7483)

    def test_boundary_07485(self):
        value = "x" * 7485
        self.assertEqual(bounded_text(value, 7485), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7484)

    def test_boundary_07486(self):
        value = "x" * 7486
        self.assertEqual(bounded_text(value, 7486), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7485)

    def test_boundary_07487(self):
        value = "x" * 7487
        self.assertEqual(bounded_text(value, 7487), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7486)

    def test_boundary_07488(self):
        value = "x" * 7488
        self.assertEqual(bounded_text(value, 7488), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7487)

    def test_boundary_07489(self):
        value = "x" * 7489
        self.assertEqual(bounded_text(value, 7489), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7488)

    def test_boundary_07490(self):
        value = "x" * 7490
        self.assertEqual(bounded_text(value, 7490), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7489)

    def test_boundary_07491(self):
        value = "x" * 7491
        self.assertEqual(bounded_text(value, 7491), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7490)

    def test_boundary_07492(self):
        value = "x" * 7492
        self.assertEqual(bounded_text(value, 7492), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7491)

    def test_boundary_07493(self):
        value = "x" * 7493
        self.assertEqual(bounded_text(value, 7493), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7492)

    def test_boundary_07494(self):
        value = "x" * 7494
        self.assertEqual(bounded_text(value, 7494), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7493)

    def test_boundary_07495(self):
        value = "x" * 7495
        self.assertEqual(bounded_text(value, 7495), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7494)

    def test_boundary_07496(self):
        value = "x" * 7496
        self.assertEqual(bounded_text(value, 7496), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7495)

    def test_boundary_07497(self):
        value = "x" * 7497
        self.assertEqual(bounded_text(value, 7497), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7496)

    def test_boundary_07498(self):
        value = "x" * 7498
        self.assertEqual(bounded_text(value, 7498), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7497)

    def test_boundary_07499(self):
        value = "x" * 7499
        self.assertEqual(bounded_text(value, 7499), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7498)

    def test_boundary_07500(self):
        value = "x" * 7500
        self.assertEqual(bounded_text(value, 7500), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7499)

    def test_boundary_07501(self):
        value = "x" * 7501
        self.assertEqual(bounded_text(value, 7501), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7500)

    def test_boundary_07502(self):
        value = "x" * 7502
        self.assertEqual(bounded_text(value, 7502), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7501)

    def test_boundary_07503(self):
        value = "x" * 7503
        self.assertEqual(bounded_text(value, 7503), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7502)

    def test_boundary_07504(self):
        value = "x" * 7504
        self.assertEqual(bounded_text(value, 7504), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7503)

    def test_boundary_07505(self):
        value = "x" * 7505
        self.assertEqual(bounded_text(value, 7505), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7504)

    def test_boundary_07506(self):
        value = "x" * 7506
        self.assertEqual(bounded_text(value, 7506), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7505)

    def test_boundary_07507(self):
        value = "x" * 7507
        self.assertEqual(bounded_text(value, 7507), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7506)

    def test_boundary_07508(self):
        value = "x" * 7508
        self.assertEqual(bounded_text(value, 7508), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7507)

    def test_boundary_07509(self):
        value = "x" * 7509
        self.assertEqual(bounded_text(value, 7509), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7508)

    def test_boundary_07510(self):
        value = "x" * 7510
        self.assertEqual(bounded_text(value, 7510), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7509)

    def test_boundary_07511(self):
        value = "x" * 7511
        self.assertEqual(bounded_text(value, 7511), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7510)

    def test_boundary_07512(self):
        value = "x" * 7512
        self.assertEqual(bounded_text(value, 7512), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7511)

    def test_boundary_07513(self):
        value = "x" * 7513
        self.assertEqual(bounded_text(value, 7513), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7512)

    def test_boundary_07514(self):
        value = "x" * 7514
        self.assertEqual(bounded_text(value, 7514), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7513)

    def test_boundary_07515(self):
        value = "x" * 7515
        self.assertEqual(bounded_text(value, 7515), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7514)

    def test_boundary_07516(self):
        value = "x" * 7516
        self.assertEqual(bounded_text(value, 7516), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7515)

    def test_boundary_07517(self):
        value = "x" * 7517
        self.assertEqual(bounded_text(value, 7517), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7516)

    def test_boundary_07518(self):
        value = "x" * 7518
        self.assertEqual(bounded_text(value, 7518), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7517)

    def test_boundary_07519(self):
        value = "x" * 7519
        self.assertEqual(bounded_text(value, 7519), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7518)

    def test_boundary_07520(self):
        value = "x" * 7520
        self.assertEqual(bounded_text(value, 7520), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7519)

    def test_boundary_07521(self):
        value = "x" * 7521
        self.assertEqual(bounded_text(value, 7521), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7520)

    def test_boundary_07522(self):
        value = "x" * 7522
        self.assertEqual(bounded_text(value, 7522), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7521)

    def test_boundary_07523(self):
        value = "x" * 7523
        self.assertEqual(bounded_text(value, 7523), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7522)

    def test_boundary_07524(self):
        value = "x" * 7524
        self.assertEqual(bounded_text(value, 7524), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7523)

    def test_boundary_07525(self):
        value = "x" * 7525
        self.assertEqual(bounded_text(value, 7525), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7524)

    def test_boundary_07526(self):
        value = "x" * 7526
        self.assertEqual(bounded_text(value, 7526), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7525)

    def test_boundary_07527(self):
        value = "x" * 7527
        self.assertEqual(bounded_text(value, 7527), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7526)

    def test_boundary_07528(self):
        value = "x" * 7528
        self.assertEqual(bounded_text(value, 7528), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7527)

    def test_boundary_07529(self):
        value = "x" * 7529
        self.assertEqual(bounded_text(value, 7529), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7528)

    def test_boundary_07530(self):
        value = "x" * 7530
        self.assertEqual(bounded_text(value, 7530), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7529)

    def test_boundary_07531(self):
        value = "x" * 7531
        self.assertEqual(bounded_text(value, 7531), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7530)

    def test_boundary_07532(self):
        value = "x" * 7532
        self.assertEqual(bounded_text(value, 7532), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7531)

    def test_boundary_07533(self):
        value = "x" * 7533
        self.assertEqual(bounded_text(value, 7533), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7532)

    def test_boundary_07534(self):
        value = "x" * 7534
        self.assertEqual(bounded_text(value, 7534), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7533)

    def test_boundary_07535(self):
        value = "x" * 7535
        self.assertEqual(bounded_text(value, 7535), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7534)

    def test_boundary_07536(self):
        value = "x" * 7536
        self.assertEqual(bounded_text(value, 7536), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7535)

    def test_boundary_07537(self):
        value = "x" * 7537
        self.assertEqual(bounded_text(value, 7537), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7536)

    def test_boundary_07538(self):
        value = "x" * 7538
        self.assertEqual(bounded_text(value, 7538), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7537)

    def test_boundary_07539(self):
        value = "x" * 7539
        self.assertEqual(bounded_text(value, 7539), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7538)

    def test_boundary_07540(self):
        value = "x" * 7540
        self.assertEqual(bounded_text(value, 7540), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7539)

    def test_boundary_07541(self):
        value = "x" * 7541
        self.assertEqual(bounded_text(value, 7541), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7540)

    def test_boundary_07542(self):
        value = "x" * 7542
        self.assertEqual(bounded_text(value, 7542), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7541)

    def test_boundary_07543(self):
        value = "x" * 7543
        self.assertEqual(bounded_text(value, 7543), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7542)

    def test_boundary_07544(self):
        value = "x" * 7544
        self.assertEqual(bounded_text(value, 7544), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7543)

    def test_boundary_07545(self):
        value = "x" * 7545
        self.assertEqual(bounded_text(value, 7545), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7544)

    def test_boundary_07546(self):
        value = "x" * 7546
        self.assertEqual(bounded_text(value, 7546), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7545)

    def test_boundary_07547(self):
        value = "x" * 7547
        self.assertEqual(bounded_text(value, 7547), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7546)

    def test_boundary_07548(self):
        value = "x" * 7548
        self.assertEqual(bounded_text(value, 7548), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7547)

    def test_boundary_07549(self):
        value = "x" * 7549
        self.assertEqual(bounded_text(value, 7549), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7548)

    def test_boundary_07550(self):
        value = "x" * 7550
        self.assertEqual(bounded_text(value, 7550), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7549)

    def test_boundary_07551(self):
        value = "x" * 7551
        self.assertEqual(bounded_text(value, 7551), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7550)

    def test_boundary_07552(self):
        value = "x" * 7552
        self.assertEqual(bounded_text(value, 7552), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7551)

    def test_boundary_07553(self):
        value = "x" * 7553
        self.assertEqual(bounded_text(value, 7553), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7552)

    def test_boundary_07554(self):
        value = "x" * 7554
        self.assertEqual(bounded_text(value, 7554), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7553)

    def test_boundary_07555(self):
        value = "x" * 7555
        self.assertEqual(bounded_text(value, 7555), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7554)

    def test_boundary_07556(self):
        value = "x" * 7556
        self.assertEqual(bounded_text(value, 7556), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7555)

    def test_boundary_07557(self):
        value = "x" * 7557
        self.assertEqual(bounded_text(value, 7557), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7556)

    def test_boundary_07558(self):
        value = "x" * 7558
        self.assertEqual(bounded_text(value, 7558), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7557)

    def test_boundary_07559(self):
        value = "x" * 7559
        self.assertEqual(bounded_text(value, 7559), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7558)

    def test_boundary_07560(self):
        value = "x" * 7560
        self.assertEqual(bounded_text(value, 7560), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7559)

    def test_boundary_07561(self):
        value = "x" * 7561
        self.assertEqual(bounded_text(value, 7561), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7560)

    def test_boundary_07562(self):
        value = "x" * 7562
        self.assertEqual(bounded_text(value, 7562), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7561)

    def test_boundary_07563(self):
        value = "x" * 7563
        self.assertEqual(bounded_text(value, 7563), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7562)

    def test_boundary_07564(self):
        value = "x" * 7564
        self.assertEqual(bounded_text(value, 7564), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7563)

    def test_boundary_07565(self):
        value = "x" * 7565
        self.assertEqual(bounded_text(value, 7565), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7564)

    def test_boundary_07566(self):
        value = "x" * 7566
        self.assertEqual(bounded_text(value, 7566), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7565)

    def test_boundary_07567(self):
        value = "x" * 7567
        self.assertEqual(bounded_text(value, 7567), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7566)

    def test_boundary_07568(self):
        value = "x" * 7568
        self.assertEqual(bounded_text(value, 7568), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7567)

    def test_boundary_07569(self):
        value = "x" * 7569
        self.assertEqual(bounded_text(value, 7569), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7568)

    def test_boundary_07570(self):
        value = "x" * 7570
        self.assertEqual(bounded_text(value, 7570), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7569)

    def test_boundary_07571(self):
        value = "x" * 7571
        self.assertEqual(bounded_text(value, 7571), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7570)

    def test_boundary_07572(self):
        value = "x" * 7572
        self.assertEqual(bounded_text(value, 7572), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7571)

    def test_boundary_07573(self):
        value = "x" * 7573
        self.assertEqual(bounded_text(value, 7573), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7572)

    def test_boundary_07574(self):
        value = "x" * 7574
        self.assertEqual(bounded_text(value, 7574), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7573)

    def test_boundary_07575(self):
        value = "x" * 7575
        self.assertEqual(bounded_text(value, 7575), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7574)

    def test_boundary_07576(self):
        value = "x" * 7576
        self.assertEqual(bounded_text(value, 7576), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7575)

    def test_boundary_07577(self):
        value = "x" * 7577
        self.assertEqual(bounded_text(value, 7577), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7576)

    def test_boundary_07578(self):
        value = "x" * 7578
        self.assertEqual(bounded_text(value, 7578), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7577)

    def test_boundary_07579(self):
        value = "x" * 7579
        self.assertEqual(bounded_text(value, 7579), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7578)

    def test_boundary_07580(self):
        value = "x" * 7580
        self.assertEqual(bounded_text(value, 7580), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7579)

    def test_boundary_07581(self):
        value = "x" * 7581
        self.assertEqual(bounded_text(value, 7581), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7580)

    def test_boundary_07582(self):
        value = "x" * 7582
        self.assertEqual(bounded_text(value, 7582), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7581)

    def test_boundary_07583(self):
        value = "x" * 7583
        self.assertEqual(bounded_text(value, 7583), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7582)

    def test_boundary_07584(self):
        value = "x" * 7584
        self.assertEqual(bounded_text(value, 7584), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7583)

    def test_boundary_07585(self):
        value = "x" * 7585
        self.assertEqual(bounded_text(value, 7585), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7584)

    def test_boundary_07586(self):
        value = "x" * 7586
        self.assertEqual(bounded_text(value, 7586), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7585)

    def test_boundary_07587(self):
        value = "x" * 7587
        self.assertEqual(bounded_text(value, 7587), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7586)

    def test_boundary_07588(self):
        value = "x" * 7588
        self.assertEqual(bounded_text(value, 7588), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7587)

    def test_boundary_07589(self):
        value = "x" * 7589
        self.assertEqual(bounded_text(value, 7589), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7588)

    def test_boundary_07590(self):
        value = "x" * 7590
        self.assertEqual(bounded_text(value, 7590), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7589)

    def test_boundary_07591(self):
        value = "x" * 7591
        self.assertEqual(bounded_text(value, 7591), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7590)

    def test_boundary_07592(self):
        value = "x" * 7592
        self.assertEqual(bounded_text(value, 7592), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7591)

    def test_boundary_07593(self):
        value = "x" * 7593
        self.assertEqual(bounded_text(value, 7593), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7592)

    def test_boundary_07594(self):
        value = "x" * 7594
        self.assertEqual(bounded_text(value, 7594), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7593)

    def test_boundary_07595(self):
        value = "x" * 7595
        self.assertEqual(bounded_text(value, 7595), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7594)

    def test_boundary_07596(self):
        value = "x" * 7596
        self.assertEqual(bounded_text(value, 7596), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7595)

    def test_boundary_07597(self):
        value = "x" * 7597
        self.assertEqual(bounded_text(value, 7597), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7596)

    def test_boundary_07598(self):
        value = "x" * 7598
        self.assertEqual(bounded_text(value, 7598), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7597)

    def test_boundary_07599(self):
        value = "x" * 7599
        self.assertEqual(bounded_text(value, 7599), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7598)

    def test_boundary_07600(self):
        value = "x" * 7600
        self.assertEqual(bounded_text(value, 7600), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 7599)

