"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_03201(self):
        value = "x" * 3201
        self.assertEqual(bounded_text(value, 3201), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3200)

    def test_boundary_03202(self):
        value = "x" * 3202
        self.assertEqual(bounded_text(value, 3202), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3201)

    def test_boundary_03203(self):
        value = "x" * 3203
        self.assertEqual(bounded_text(value, 3203), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3202)

    def test_boundary_03204(self):
        value = "x" * 3204
        self.assertEqual(bounded_text(value, 3204), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3203)

    def test_boundary_03205(self):
        value = "x" * 3205
        self.assertEqual(bounded_text(value, 3205), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3204)

    def test_boundary_03206(self):
        value = "x" * 3206
        self.assertEqual(bounded_text(value, 3206), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3205)

    def test_boundary_03207(self):
        value = "x" * 3207
        self.assertEqual(bounded_text(value, 3207), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3206)

    def test_boundary_03208(self):
        value = "x" * 3208
        self.assertEqual(bounded_text(value, 3208), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3207)

    def test_boundary_03209(self):
        value = "x" * 3209
        self.assertEqual(bounded_text(value, 3209), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3208)

    def test_boundary_03210(self):
        value = "x" * 3210
        self.assertEqual(bounded_text(value, 3210), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3209)

    def test_boundary_03211(self):
        value = "x" * 3211
        self.assertEqual(bounded_text(value, 3211), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3210)

    def test_boundary_03212(self):
        value = "x" * 3212
        self.assertEqual(bounded_text(value, 3212), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3211)

    def test_boundary_03213(self):
        value = "x" * 3213
        self.assertEqual(bounded_text(value, 3213), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3212)

    def test_boundary_03214(self):
        value = "x" * 3214
        self.assertEqual(bounded_text(value, 3214), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3213)

    def test_boundary_03215(self):
        value = "x" * 3215
        self.assertEqual(bounded_text(value, 3215), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3214)

    def test_boundary_03216(self):
        value = "x" * 3216
        self.assertEqual(bounded_text(value, 3216), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3215)

    def test_boundary_03217(self):
        value = "x" * 3217
        self.assertEqual(bounded_text(value, 3217), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3216)

    def test_boundary_03218(self):
        value = "x" * 3218
        self.assertEqual(bounded_text(value, 3218), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3217)

    def test_boundary_03219(self):
        value = "x" * 3219
        self.assertEqual(bounded_text(value, 3219), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3218)

    def test_boundary_03220(self):
        value = "x" * 3220
        self.assertEqual(bounded_text(value, 3220), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3219)

    def test_boundary_03221(self):
        value = "x" * 3221
        self.assertEqual(bounded_text(value, 3221), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3220)

    def test_boundary_03222(self):
        value = "x" * 3222
        self.assertEqual(bounded_text(value, 3222), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3221)

    def test_boundary_03223(self):
        value = "x" * 3223
        self.assertEqual(bounded_text(value, 3223), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3222)

    def test_boundary_03224(self):
        value = "x" * 3224
        self.assertEqual(bounded_text(value, 3224), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3223)

    def test_boundary_03225(self):
        value = "x" * 3225
        self.assertEqual(bounded_text(value, 3225), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3224)

    def test_boundary_03226(self):
        value = "x" * 3226
        self.assertEqual(bounded_text(value, 3226), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3225)

    def test_boundary_03227(self):
        value = "x" * 3227
        self.assertEqual(bounded_text(value, 3227), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3226)

    def test_boundary_03228(self):
        value = "x" * 3228
        self.assertEqual(bounded_text(value, 3228), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3227)

    def test_boundary_03229(self):
        value = "x" * 3229
        self.assertEqual(bounded_text(value, 3229), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3228)

    def test_boundary_03230(self):
        value = "x" * 3230
        self.assertEqual(bounded_text(value, 3230), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3229)

    def test_boundary_03231(self):
        value = "x" * 3231
        self.assertEqual(bounded_text(value, 3231), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3230)

    def test_boundary_03232(self):
        value = "x" * 3232
        self.assertEqual(bounded_text(value, 3232), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3231)

    def test_boundary_03233(self):
        value = "x" * 3233
        self.assertEqual(bounded_text(value, 3233), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3232)

    def test_boundary_03234(self):
        value = "x" * 3234
        self.assertEqual(bounded_text(value, 3234), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3233)

    def test_boundary_03235(self):
        value = "x" * 3235
        self.assertEqual(bounded_text(value, 3235), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3234)

    def test_boundary_03236(self):
        value = "x" * 3236
        self.assertEqual(bounded_text(value, 3236), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3235)

    def test_boundary_03237(self):
        value = "x" * 3237
        self.assertEqual(bounded_text(value, 3237), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3236)

    def test_boundary_03238(self):
        value = "x" * 3238
        self.assertEqual(bounded_text(value, 3238), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3237)

    def test_boundary_03239(self):
        value = "x" * 3239
        self.assertEqual(bounded_text(value, 3239), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3238)

    def test_boundary_03240(self):
        value = "x" * 3240
        self.assertEqual(bounded_text(value, 3240), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3239)

    def test_boundary_03241(self):
        value = "x" * 3241
        self.assertEqual(bounded_text(value, 3241), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3240)

    def test_boundary_03242(self):
        value = "x" * 3242
        self.assertEqual(bounded_text(value, 3242), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3241)

    def test_boundary_03243(self):
        value = "x" * 3243
        self.assertEqual(bounded_text(value, 3243), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3242)

    def test_boundary_03244(self):
        value = "x" * 3244
        self.assertEqual(bounded_text(value, 3244), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3243)

    def test_boundary_03245(self):
        value = "x" * 3245
        self.assertEqual(bounded_text(value, 3245), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3244)

    def test_boundary_03246(self):
        value = "x" * 3246
        self.assertEqual(bounded_text(value, 3246), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3245)

    def test_boundary_03247(self):
        value = "x" * 3247
        self.assertEqual(bounded_text(value, 3247), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3246)

    def test_boundary_03248(self):
        value = "x" * 3248
        self.assertEqual(bounded_text(value, 3248), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3247)

    def test_boundary_03249(self):
        value = "x" * 3249
        self.assertEqual(bounded_text(value, 3249), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3248)

    def test_boundary_03250(self):
        value = "x" * 3250
        self.assertEqual(bounded_text(value, 3250), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3249)

    def test_boundary_03251(self):
        value = "x" * 3251
        self.assertEqual(bounded_text(value, 3251), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3250)

    def test_boundary_03252(self):
        value = "x" * 3252
        self.assertEqual(bounded_text(value, 3252), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3251)

    def test_boundary_03253(self):
        value = "x" * 3253
        self.assertEqual(bounded_text(value, 3253), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3252)

    def test_boundary_03254(self):
        value = "x" * 3254
        self.assertEqual(bounded_text(value, 3254), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3253)

    def test_boundary_03255(self):
        value = "x" * 3255
        self.assertEqual(bounded_text(value, 3255), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3254)

    def test_boundary_03256(self):
        value = "x" * 3256
        self.assertEqual(bounded_text(value, 3256), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3255)

    def test_boundary_03257(self):
        value = "x" * 3257
        self.assertEqual(bounded_text(value, 3257), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3256)

    def test_boundary_03258(self):
        value = "x" * 3258
        self.assertEqual(bounded_text(value, 3258), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3257)

    def test_boundary_03259(self):
        value = "x" * 3259
        self.assertEqual(bounded_text(value, 3259), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3258)

    def test_boundary_03260(self):
        value = "x" * 3260
        self.assertEqual(bounded_text(value, 3260), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3259)

    def test_boundary_03261(self):
        value = "x" * 3261
        self.assertEqual(bounded_text(value, 3261), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3260)

    def test_boundary_03262(self):
        value = "x" * 3262
        self.assertEqual(bounded_text(value, 3262), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3261)

    def test_boundary_03263(self):
        value = "x" * 3263
        self.assertEqual(bounded_text(value, 3263), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3262)

    def test_boundary_03264(self):
        value = "x" * 3264
        self.assertEqual(bounded_text(value, 3264), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3263)

    def test_boundary_03265(self):
        value = "x" * 3265
        self.assertEqual(bounded_text(value, 3265), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3264)

    def test_boundary_03266(self):
        value = "x" * 3266
        self.assertEqual(bounded_text(value, 3266), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3265)

    def test_boundary_03267(self):
        value = "x" * 3267
        self.assertEqual(bounded_text(value, 3267), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3266)

    def test_boundary_03268(self):
        value = "x" * 3268
        self.assertEqual(bounded_text(value, 3268), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3267)

    def test_boundary_03269(self):
        value = "x" * 3269
        self.assertEqual(bounded_text(value, 3269), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3268)

    def test_boundary_03270(self):
        value = "x" * 3270
        self.assertEqual(bounded_text(value, 3270), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3269)

    def test_boundary_03271(self):
        value = "x" * 3271
        self.assertEqual(bounded_text(value, 3271), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3270)

    def test_boundary_03272(self):
        value = "x" * 3272
        self.assertEqual(bounded_text(value, 3272), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3271)

    def test_boundary_03273(self):
        value = "x" * 3273
        self.assertEqual(bounded_text(value, 3273), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3272)

    def test_boundary_03274(self):
        value = "x" * 3274
        self.assertEqual(bounded_text(value, 3274), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3273)

    def test_boundary_03275(self):
        value = "x" * 3275
        self.assertEqual(bounded_text(value, 3275), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3274)

    def test_boundary_03276(self):
        value = "x" * 3276
        self.assertEqual(bounded_text(value, 3276), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3275)

    def test_boundary_03277(self):
        value = "x" * 3277
        self.assertEqual(bounded_text(value, 3277), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3276)

    def test_boundary_03278(self):
        value = "x" * 3278
        self.assertEqual(bounded_text(value, 3278), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3277)

    def test_boundary_03279(self):
        value = "x" * 3279
        self.assertEqual(bounded_text(value, 3279), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3278)

    def test_boundary_03280(self):
        value = "x" * 3280
        self.assertEqual(bounded_text(value, 3280), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3279)

    def test_boundary_03281(self):
        value = "x" * 3281
        self.assertEqual(bounded_text(value, 3281), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3280)

    def test_boundary_03282(self):
        value = "x" * 3282
        self.assertEqual(bounded_text(value, 3282), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3281)

    def test_boundary_03283(self):
        value = "x" * 3283
        self.assertEqual(bounded_text(value, 3283), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3282)

    def test_boundary_03284(self):
        value = "x" * 3284
        self.assertEqual(bounded_text(value, 3284), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3283)

    def test_boundary_03285(self):
        value = "x" * 3285
        self.assertEqual(bounded_text(value, 3285), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3284)

    def test_boundary_03286(self):
        value = "x" * 3286
        self.assertEqual(bounded_text(value, 3286), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3285)

    def test_boundary_03287(self):
        value = "x" * 3287
        self.assertEqual(bounded_text(value, 3287), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3286)

    def test_boundary_03288(self):
        value = "x" * 3288
        self.assertEqual(bounded_text(value, 3288), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3287)

    def test_boundary_03289(self):
        value = "x" * 3289
        self.assertEqual(bounded_text(value, 3289), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3288)

    def test_boundary_03290(self):
        value = "x" * 3290
        self.assertEqual(bounded_text(value, 3290), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3289)

    def test_boundary_03291(self):
        value = "x" * 3291
        self.assertEqual(bounded_text(value, 3291), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3290)

    def test_boundary_03292(self):
        value = "x" * 3292
        self.assertEqual(bounded_text(value, 3292), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3291)

    def test_boundary_03293(self):
        value = "x" * 3293
        self.assertEqual(bounded_text(value, 3293), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3292)

    def test_boundary_03294(self):
        value = "x" * 3294
        self.assertEqual(bounded_text(value, 3294), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3293)

    def test_boundary_03295(self):
        value = "x" * 3295
        self.assertEqual(bounded_text(value, 3295), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3294)

    def test_boundary_03296(self):
        value = "x" * 3296
        self.assertEqual(bounded_text(value, 3296), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3295)

    def test_boundary_03297(self):
        value = "x" * 3297
        self.assertEqual(bounded_text(value, 3297), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3296)

    def test_boundary_03298(self):
        value = "x" * 3298
        self.assertEqual(bounded_text(value, 3298), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3297)

    def test_boundary_03299(self):
        value = "x" * 3299
        self.assertEqual(bounded_text(value, 3299), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3298)

    def test_boundary_03300(self):
        value = "x" * 3300
        self.assertEqual(bounded_text(value, 3300), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3299)

    def test_boundary_03301(self):
        value = "x" * 3301
        self.assertEqual(bounded_text(value, 3301), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3300)

    def test_boundary_03302(self):
        value = "x" * 3302
        self.assertEqual(bounded_text(value, 3302), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3301)

    def test_boundary_03303(self):
        value = "x" * 3303
        self.assertEqual(bounded_text(value, 3303), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3302)

    def test_boundary_03304(self):
        value = "x" * 3304
        self.assertEqual(bounded_text(value, 3304), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3303)

    def test_boundary_03305(self):
        value = "x" * 3305
        self.assertEqual(bounded_text(value, 3305), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3304)

    def test_boundary_03306(self):
        value = "x" * 3306
        self.assertEqual(bounded_text(value, 3306), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3305)

    def test_boundary_03307(self):
        value = "x" * 3307
        self.assertEqual(bounded_text(value, 3307), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3306)

    def test_boundary_03308(self):
        value = "x" * 3308
        self.assertEqual(bounded_text(value, 3308), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3307)

    def test_boundary_03309(self):
        value = "x" * 3309
        self.assertEqual(bounded_text(value, 3309), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3308)

    def test_boundary_03310(self):
        value = "x" * 3310
        self.assertEqual(bounded_text(value, 3310), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3309)

    def test_boundary_03311(self):
        value = "x" * 3311
        self.assertEqual(bounded_text(value, 3311), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3310)

    def test_boundary_03312(self):
        value = "x" * 3312
        self.assertEqual(bounded_text(value, 3312), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3311)

    def test_boundary_03313(self):
        value = "x" * 3313
        self.assertEqual(bounded_text(value, 3313), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3312)

    def test_boundary_03314(self):
        value = "x" * 3314
        self.assertEqual(bounded_text(value, 3314), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3313)

    def test_boundary_03315(self):
        value = "x" * 3315
        self.assertEqual(bounded_text(value, 3315), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3314)

    def test_boundary_03316(self):
        value = "x" * 3316
        self.assertEqual(bounded_text(value, 3316), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3315)

    def test_boundary_03317(self):
        value = "x" * 3317
        self.assertEqual(bounded_text(value, 3317), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3316)

    def test_boundary_03318(self):
        value = "x" * 3318
        self.assertEqual(bounded_text(value, 3318), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3317)

    def test_boundary_03319(self):
        value = "x" * 3319
        self.assertEqual(bounded_text(value, 3319), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3318)

    def test_boundary_03320(self):
        value = "x" * 3320
        self.assertEqual(bounded_text(value, 3320), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3319)

    def test_boundary_03321(self):
        value = "x" * 3321
        self.assertEqual(bounded_text(value, 3321), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3320)

    def test_boundary_03322(self):
        value = "x" * 3322
        self.assertEqual(bounded_text(value, 3322), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3321)

    def test_boundary_03323(self):
        value = "x" * 3323
        self.assertEqual(bounded_text(value, 3323), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3322)

    def test_boundary_03324(self):
        value = "x" * 3324
        self.assertEqual(bounded_text(value, 3324), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3323)

    def test_boundary_03325(self):
        value = "x" * 3325
        self.assertEqual(bounded_text(value, 3325), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3324)

    def test_boundary_03326(self):
        value = "x" * 3326
        self.assertEqual(bounded_text(value, 3326), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3325)

    def test_boundary_03327(self):
        value = "x" * 3327
        self.assertEqual(bounded_text(value, 3327), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3326)

    def test_boundary_03328(self):
        value = "x" * 3328
        self.assertEqual(bounded_text(value, 3328), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3327)

    def test_boundary_03329(self):
        value = "x" * 3329
        self.assertEqual(bounded_text(value, 3329), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3328)

    def test_boundary_03330(self):
        value = "x" * 3330
        self.assertEqual(bounded_text(value, 3330), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3329)

    def test_boundary_03331(self):
        value = "x" * 3331
        self.assertEqual(bounded_text(value, 3331), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3330)

    def test_boundary_03332(self):
        value = "x" * 3332
        self.assertEqual(bounded_text(value, 3332), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3331)

    def test_boundary_03333(self):
        value = "x" * 3333
        self.assertEqual(bounded_text(value, 3333), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3332)

    def test_boundary_03334(self):
        value = "x" * 3334
        self.assertEqual(bounded_text(value, 3334), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3333)

    def test_boundary_03335(self):
        value = "x" * 3335
        self.assertEqual(bounded_text(value, 3335), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3334)

    def test_boundary_03336(self):
        value = "x" * 3336
        self.assertEqual(bounded_text(value, 3336), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3335)

    def test_boundary_03337(self):
        value = "x" * 3337
        self.assertEqual(bounded_text(value, 3337), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3336)

    def test_boundary_03338(self):
        value = "x" * 3338
        self.assertEqual(bounded_text(value, 3338), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3337)

    def test_boundary_03339(self):
        value = "x" * 3339
        self.assertEqual(bounded_text(value, 3339), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3338)

    def test_boundary_03340(self):
        value = "x" * 3340
        self.assertEqual(bounded_text(value, 3340), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3339)

    def test_boundary_03341(self):
        value = "x" * 3341
        self.assertEqual(bounded_text(value, 3341), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3340)

    def test_boundary_03342(self):
        value = "x" * 3342
        self.assertEqual(bounded_text(value, 3342), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3341)

    def test_boundary_03343(self):
        value = "x" * 3343
        self.assertEqual(bounded_text(value, 3343), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3342)

    def test_boundary_03344(self):
        value = "x" * 3344
        self.assertEqual(bounded_text(value, 3344), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3343)

    def test_boundary_03345(self):
        value = "x" * 3345
        self.assertEqual(bounded_text(value, 3345), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3344)

    def test_boundary_03346(self):
        value = "x" * 3346
        self.assertEqual(bounded_text(value, 3346), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3345)

    def test_boundary_03347(self):
        value = "x" * 3347
        self.assertEqual(bounded_text(value, 3347), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3346)

    def test_boundary_03348(self):
        value = "x" * 3348
        self.assertEqual(bounded_text(value, 3348), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3347)

    def test_boundary_03349(self):
        value = "x" * 3349
        self.assertEqual(bounded_text(value, 3349), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3348)

    def test_boundary_03350(self):
        value = "x" * 3350
        self.assertEqual(bounded_text(value, 3350), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3349)

    def test_boundary_03351(self):
        value = "x" * 3351
        self.assertEqual(bounded_text(value, 3351), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3350)

    def test_boundary_03352(self):
        value = "x" * 3352
        self.assertEqual(bounded_text(value, 3352), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3351)

    def test_boundary_03353(self):
        value = "x" * 3353
        self.assertEqual(bounded_text(value, 3353), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3352)

    def test_boundary_03354(self):
        value = "x" * 3354
        self.assertEqual(bounded_text(value, 3354), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3353)

    def test_boundary_03355(self):
        value = "x" * 3355
        self.assertEqual(bounded_text(value, 3355), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3354)

    def test_boundary_03356(self):
        value = "x" * 3356
        self.assertEqual(bounded_text(value, 3356), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3355)

    def test_boundary_03357(self):
        value = "x" * 3357
        self.assertEqual(bounded_text(value, 3357), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3356)

    def test_boundary_03358(self):
        value = "x" * 3358
        self.assertEqual(bounded_text(value, 3358), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3357)

    def test_boundary_03359(self):
        value = "x" * 3359
        self.assertEqual(bounded_text(value, 3359), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3358)

    def test_boundary_03360(self):
        value = "x" * 3360
        self.assertEqual(bounded_text(value, 3360), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3359)

    def test_boundary_03361(self):
        value = "x" * 3361
        self.assertEqual(bounded_text(value, 3361), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3360)

    def test_boundary_03362(self):
        value = "x" * 3362
        self.assertEqual(bounded_text(value, 3362), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3361)

    def test_boundary_03363(self):
        value = "x" * 3363
        self.assertEqual(bounded_text(value, 3363), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3362)

    def test_boundary_03364(self):
        value = "x" * 3364
        self.assertEqual(bounded_text(value, 3364), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3363)

    def test_boundary_03365(self):
        value = "x" * 3365
        self.assertEqual(bounded_text(value, 3365), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3364)

    def test_boundary_03366(self):
        value = "x" * 3366
        self.assertEqual(bounded_text(value, 3366), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3365)

    def test_boundary_03367(self):
        value = "x" * 3367
        self.assertEqual(bounded_text(value, 3367), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3366)

    def test_boundary_03368(self):
        value = "x" * 3368
        self.assertEqual(bounded_text(value, 3368), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3367)

    def test_boundary_03369(self):
        value = "x" * 3369
        self.assertEqual(bounded_text(value, 3369), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3368)

    def test_boundary_03370(self):
        value = "x" * 3370
        self.assertEqual(bounded_text(value, 3370), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3369)

    def test_boundary_03371(self):
        value = "x" * 3371
        self.assertEqual(bounded_text(value, 3371), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3370)

    def test_boundary_03372(self):
        value = "x" * 3372
        self.assertEqual(bounded_text(value, 3372), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3371)

    def test_boundary_03373(self):
        value = "x" * 3373
        self.assertEqual(bounded_text(value, 3373), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3372)

    def test_boundary_03374(self):
        value = "x" * 3374
        self.assertEqual(bounded_text(value, 3374), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3373)

    def test_boundary_03375(self):
        value = "x" * 3375
        self.assertEqual(bounded_text(value, 3375), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3374)

    def test_boundary_03376(self):
        value = "x" * 3376
        self.assertEqual(bounded_text(value, 3376), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3375)

    def test_boundary_03377(self):
        value = "x" * 3377
        self.assertEqual(bounded_text(value, 3377), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3376)

    def test_boundary_03378(self):
        value = "x" * 3378
        self.assertEqual(bounded_text(value, 3378), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3377)

    def test_boundary_03379(self):
        value = "x" * 3379
        self.assertEqual(bounded_text(value, 3379), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3378)

    def test_boundary_03380(self):
        value = "x" * 3380
        self.assertEqual(bounded_text(value, 3380), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3379)

    def test_boundary_03381(self):
        value = "x" * 3381
        self.assertEqual(bounded_text(value, 3381), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3380)

    def test_boundary_03382(self):
        value = "x" * 3382
        self.assertEqual(bounded_text(value, 3382), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3381)

    def test_boundary_03383(self):
        value = "x" * 3383
        self.assertEqual(bounded_text(value, 3383), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3382)

    def test_boundary_03384(self):
        value = "x" * 3384
        self.assertEqual(bounded_text(value, 3384), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3383)

    def test_boundary_03385(self):
        value = "x" * 3385
        self.assertEqual(bounded_text(value, 3385), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3384)

    def test_boundary_03386(self):
        value = "x" * 3386
        self.assertEqual(bounded_text(value, 3386), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3385)

    def test_boundary_03387(self):
        value = "x" * 3387
        self.assertEqual(bounded_text(value, 3387), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3386)

    def test_boundary_03388(self):
        value = "x" * 3388
        self.assertEqual(bounded_text(value, 3388), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3387)

    def test_boundary_03389(self):
        value = "x" * 3389
        self.assertEqual(bounded_text(value, 3389), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3388)

    def test_boundary_03390(self):
        value = "x" * 3390
        self.assertEqual(bounded_text(value, 3390), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3389)

    def test_boundary_03391(self):
        value = "x" * 3391
        self.assertEqual(bounded_text(value, 3391), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3390)

    def test_boundary_03392(self):
        value = "x" * 3392
        self.assertEqual(bounded_text(value, 3392), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3391)

    def test_boundary_03393(self):
        value = "x" * 3393
        self.assertEqual(bounded_text(value, 3393), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3392)

    def test_boundary_03394(self):
        value = "x" * 3394
        self.assertEqual(bounded_text(value, 3394), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3393)

    def test_boundary_03395(self):
        value = "x" * 3395
        self.assertEqual(bounded_text(value, 3395), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3394)

    def test_boundary_03396(self):
        value = "x" * 3396
        self.assertEqual(bounded_text(value, 3396), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3395)

    def test_boundary_03397(self):
        value = "x" * 3397
        self.assertEqual(bounded_text(value, 3397), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3396)

    def test_boundary_03398(self):
        value = "x" * 3398
        self.assertEqual(bounded_text(value, 3398), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3397)

    def test_boundary_03399(self):
        value = "x" * 3399
        self.assertEqual(bounded_text(value, 3399), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3398)

    def test_boundary_03400(self):
        value = "x" * 3400
        self.assertEqual(bounded_text(value, 3400), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3399)

    def test_boundary_03401(self):
        value = "x" * 3401
        self.assertEqual(bounded_text(value, 3401), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3400)

    def test_boundary_03402(self):
        value = "x" * 3402
        self.assertEqual(bounded_text(value, 3402), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3401)

    def test_boundary_03403(self):
        value = "x" * 3403
        self.assertEqual(bounded_text(value, 3403), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3402)

    def test_boundary_03404(self):
        value = "x" * 3404
        self.assertEqual(bounded_text(value, 3404), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3403)

    def test_boundary_03405(self):
        value = "x" * 3405
        self.assertEqual(bounded_text(value, 3405), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3404)

    def test_boundary_03406(self):
        value = "x" * 3406
        self.assertEqual(bounded_text(value, 3406), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3405)

    def test_boundary_03407(self):
        value = "x" * 3407
        self.assertEqual(bounded_text(value, 3407), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3406)

    def test_boundary_03408(self):
        value = "x" * 3408
        self.assertEqual(bounded_text(value, 3408), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3407)

    def test_boundary_03409(self):
        value = "x" * 3409
        self.assertEqual(bounded_text(value, 3409), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3408)

    def test_boundary_03410(self):
        value = "x" * 3410
        self.assertEqual(bounded_text(value, 3410), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3409)

    def test_boundary_03411(self):
        value = "x" * 3411
        self.assertEqual(bounded_text(value, 3411), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3410)

    def test_boundary_03412(self):
        value = "x" * 3412
        self.assertEqual(bounded_text(value, 3412), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3411)

    def test_boundary_03413(self):
        value = "x" * 3413
        self.assertEqual(bounded_text(value, 3413), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3412)

    def test_boundary_03414(self):
        value = "x" * 3414
        self.assertEqual(bounded_text(value, 3414), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3413)

    def test_boundary_03415(self):
        value = "x" * 3415
        self.assertEqual(bounded_text(value, 3415), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3414)

    def test_boundary_03416(self):
        value = "x" * 3416
        self.assertEqual(bounded_text(value, 3416), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3415)

    def test_boundary_03417(self):
        value = "x" * 3417
        self.assertEqual(bounded_text(value, 3417), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3416)

    def test_boundary_03418(self):
        value = "x" * 3418
        self.assertEqual(bounded_text(value, 3418), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3417)

    def test_boundary_03419(self):
        value = "x" * 3419
        self.assertEqual(bounded_text(value, 3419), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3418)

    def test_boundary_03420(self):
        value = "x" * 3420
        self.assertEqual(bounded_text(value, 3420), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3419)

    def test_boundary_03421(self):
        value = "x" * 3421
        self.assertEqual(bounded_text(value, 3421), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3420)

    def test_boundary_03422(self):
        value = "x" * 3422
        self.assertEqual(bounded_text(value, 3422), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3421)

    def test_boundary_03423(self):
        value = "x" * 3423
        self.assertEqual(bounded_text(value, 3423), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3422)

    def test_boundary_03424(self):
        value = "x" * 3424
        self.assertEqual(bounded_text(value, 3424), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3423)

    def test_boundary_03425(self):
        value = "x" * 3425
        self.assertEqual(bounded_text(value, 3425), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3424)

    def test_boundary_03426(self):
        value = "x" * 3426
        self.assertEqual(bounded_text(value, 3426), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3425)

    def test_boundary_03427(self):
        value = "x" * 3427
        self.assertEqual(bounded_text(value, 3427), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3426)

    def test_boundary_03428(self):
        value = "x" * 3428
        self.assertEqual(bounded_text(value, 3428), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3427)

    def test_boundary_03429(self):
        value = "x" * 3429
        self.assertEqual(bounded_text(value, 3429), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3428)

    def test_boundary_03430(self):
        value = "x" * 3430
        self.assertEqual(bounded_text(value, 3430), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3429)

    def test_boundary_03431(self):
        value = "x" * 3431
        self.assertEqual(bounded_text(value, 3431), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3430)

    def test_boundary_03432(self):
        value = "x" * 3432
        self.assertEqual(bounded_text(value, 3432), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3431)

    def test_boundary_03433(self):
        value = "x" * 3433
        self.assertEqual(bounded_text(value, 3433), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3432)

    def test_boundary_03434(self):
        value = "x" * 3434
        self.assertEqual(bounded_text(value, 3434), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3433)

    def test_boundary_03435(self):
        value = "x" * 3435
        self.assertEqual(bounded_text(value, 3435), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3434)

    def test_boundary_03436(self):
        value = "x" * 3436
        self.assertEqual(bounded_text(value, 3436), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3435)

    def test_boundary_03437(self):
        value = "x" * 3437
        self.assertEqual(bounded_text(value, 3437), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3436)

    def test_boundary_03438(self):
        value = "x" * 3438
        self.assertEqual(bounded_text(value, 3438), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3437)

    def test_boundary_03439(self):
        value = "x" * 3439
        self.assertEqual(bounded_text(value, 3439), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3438)

    def test_boundary_03440(self):
        value = "x" * 3440
        self.assertEqual(bounded_text(value, 3440), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3439)

    def test_boundary_03441(self):
        value = "x" * 3441
        self.assertEqual(bounded_text(value, 3441), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3440)

    def test_boundary_03442(self):
        value = "x" * 3442
        self.assertEqual(bounded_text(value, 3442), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3441)

    def test_boundary_03443(self):
        value = "x" * 3443
        self.assertEqual(bounded_text(value, 3443), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3442)

    def test_boundary_03444(self):
        value = "x" * 3444
        self.assertEqual(bounded_text(value, 3444), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3443)

    def test_boundary_03445(self):
        value = "x" * 3445
        self.assertEqual(bounded_text(value, 3445), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3444)

    def test_boundary_03446(self):
        value = "x" * 3446
        self.assertEqual(bounded_text(value, 3446), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3445)

    def test_boundary_03447(self):
        value = "x" * 3447
        self.assertEqual(bounded_text(value, 3447), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3446)

    def test_boundary_03448(self):
        value = "x" * 3448
        self.assertEqual(bounded_text(value, 3448), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3447)

    def test_boundary_03449(self):
        value = "x" * 3449
        self.assertEqual(bounded_text(value, 3449), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3448)

    def test_boundary_03450(self):
        value = "x" * 3450
        self.assertEqual(bounded_text(value, 3450), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3449)

    def test_boundary_03451(self):
        value = "x" * 3451
        self.assertEqual(bounded_text(value, 3451), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3450)

    def test_boundary_03452(self):
        value = "x" * 3452
        self.assertEqual(bounded_text(value, 3452), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3451)

    def test_boundary_03453(self):
        value = "x" * 3453
        self.assertEqual(bounded_text(value, 3453), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3452)

    def test_boundary_03454(self):
        value = "x" * 3454
        self.assertEqual(bounded_text(value, 3454), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3453)

    def test_boundary_03455(self):
        value = "x" * 3455
        self.assertEqual(bounded_text(value, 3455), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3454)

    def test_boundary_03456(self):
        value = "x" * 3456
        self.assertEqual(bounded_text(value, 3456), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3455)

    def test_boundary_03457(self):
        value = "x" * 3457
        self.assertEqual(bounded_text(value, 3457), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3456)

    def test_boundary_03458(self):
        value = "x" * 3458
        self.assertEqual(bounded_text(value, 3458), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3457)

    def test_boundary_03459(self):
        value = "x" * 3459
        self.assertEqual(bounded_text(value, 3459), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3458)

    def test_boundary_03460(self):
        value = "x" * 3460
        self.assertEqual(bounded_text(value, 3460), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3459)

    def test_boundary_03461(self):
        value = "x" * 3461
        self.assertEqual(bounded_text(value, 3461), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3460)

    def test_boundary_03462(self):
        value = "x" * 3462
        self.assertEqual(bounded_text(value, 3462), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3461)

    def test_boundary_03463(self):
        value = "x" * 3463
        self.assertEqual(bounded_text(value, 3463), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3462)

    def test_boundary_03464(self):
        value = "x" * 3464
        self.assertEqual(bounded_text(value, 3464), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3463)

    def test_boundary_03465(self):
        value = "x" * 3465
        self.assertEqual(bounded_text(value, 3465), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3464)

    def test_boundary_03466(self):
        value = "x" * 3466
        self.assertEqual(bounded_text(value, 3466), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3465)

    def test_boundary_03467(self):
        value = "x" * 3467
        self.assertEqual(bounded_text(value, 3467), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3466)

    def test_boundary_03468(self):
        value = "x" * 3468
        self.assertEqual(bounded_text(value, 3468), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3467)

    def test_boundary_03469(self):
        value = "x" * 3469
        self.assertEqual(bounded_text(value, 3469), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3468)

    def test_boundary_03470(self):
        value = "x" * 3470
        self.assertEqual(bounded_text(value, 3470), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3469)

    def test_boundary_03471(self):
        value = "x" * 3471
        self.assertEqual(bounded_text(value, 3471), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3470)

    def test_boundary_03472(self):
        value = "x" * 3472
        self.assertEqual(bounded_text(value, 3472), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3471)

    def test_boundary_03473(self):
        value = "x" * 3473
        self.assertEqual(bounded_text(value, 3473), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3472)

    def test_boundary_03474(self):
        value = "x" * 3474
        self.assertEqual(bounded_text(value, 3474), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3473)

    def test_boundary_03475(self):
        value = "x" * 3475
        self.assertEqual(bounded_text(value, 3475), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3474)

    def test_boundary_03476(self):
        value = "x" * 3476
        self.assertEqual(bounded_text(value, 3476), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3475)

    def test_boundary_03477(self):
        value = "x" * 3477
        self.assertEqual(bounded_text(value, 3477), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3476)

    def test_boundary_03478(self):
        value = "x" * 3478
        self.assertEqual(bounded_text(value, 3478), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3477)

    def test_boundary_03479(self):
        value = "x" * 3479
        self.assertEqual(bounded_text(value, 3479), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3478)

    def test_boundary_03480(self):
        value = "x" * 3480
        self.assertEqual(bounded_text(value, 3480), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3479)

    def test_boundary_03481(self):
        value = "x" * 3481
        self.assertEqual(bounded_text(value, 3481), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3480)

    def test_boundary_03482(self):
        value = "x" * 3482
        self.assertEqual(bounded_text(value, 3482), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3481)

    def test_boundary_03483(self):
        value = "x" * 3483
        self.assertEqual(bounded_text(value, 3483), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3482)

    def test_boundary_03484(self):
        value = "x" * 3484
        self.assertEqual(bounded_text(value, 3484), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3483)

    def test_boundary_03485(self):
        value = "x" * 3485
        self.assertEqual(bounded_text(value, 3485), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3484)

    def test_boundary_03486(self):
        value = "x" * 3486
        self.assertEqual(bounded_text(value, 3486), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3485)

    def test_boundary_03487(self):
        value = "x" * 3487
        self.assertEqual(bounded_text(value, 3487), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3486)

    def test_boundary_03488(self):
        value = "x" * 3488
        self.assertEqual(bounded_text(value, 3488), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3487)

    def test_boundary_03489(self):
        value = "x" * 3489
        self.assertEqual(bounded_text(value, 3489), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3488)

    def test_boundary_03490(self):
        value = "x" * 3490
        self.assertEqual(bounded_text(value, 3490), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3489)

    def test_boundary_03491(self):
        value = "x" * 3491
        self.assertEqual(bounded_text(value, 3491), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3490)

    def test_boundary_03492(self):
        value = "x" * 3492
        self.assertEqual(bounded_text(value, 3492), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3491)

    def test_boundary_03493(self):
        value = "x" * 3493
        self.assertEqual(bounded_text(value, 3493), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3492)

    def test_boundary_03494(self):
        value = "x" * 3494
        self.assertEqual(bounded_text(value, 3494), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3493)

    def test_boundary_03495(self):
        value = "x" * 3495
        self.assertEqual(bounded_text(value, 3495), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3494)

    def test_boundary_03496(self):
        value = "x" * 3496
        self.assertEqual(bounded_text(value, 3496), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3495)

    def test_boundary_03497(self):
        value = "x" * 3497
        self.assertEqual(bounded_text(value, 3497), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3496)

    def test_boundary_03498(self):
        value = "x" * 3498
        self.assertEqual(bounded_text(value, 3498), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3497)

    def test_boundary_03499(self):
        value = "x" * 3499
        self.assertEqual(bounded_text(value, 3499), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3498)

    def test_boundary_03500(self):
        value = "x" * 3500
        self.assertEqual(bounded_text(value, 3500), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3499)

    def test_boundary_03501(self):
        value = "x" * 3501
        self.assertEqual(bounded_text(value, 3501), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3500)

    def test_boundary_03502(self):
        value = "x" * 3502
        self.assertEqual(bounded_text(value, 3502), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3501)

    def test_boundary_03503(self):
        value = "x" * 3503
        self.assertEqual(bounded_text(value, 3503), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3502)

    def test_boundary_03504(self):
        value = "x" * 3504
        self.assertEqual(bounded_text(value, 3504), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3503)

    def test_boundary_03505(self):
        value = "x" * 3505
        self.assertEqual(bounded_text(value, 3505), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3504)

    def test_boundary_03506(self):
        value = "x" * 3506
        self.assertEqual(bounded_text(value, 3506), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3505)

    def test_boundary_03507(self):
        value = "x" * 3507
        self.assertEqual(bounded_text(value, 3507), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3506)

    def test_boundary_03508(self):
        value = "x" * 3508
        self.assertEqual(bounded_text(value, 3508), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3507)

    def test_boundary_03509(self):
        value = "x" * 3509
        self.assertEqual(bounded_text(value, 3509), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3508)

    def test_boundary_03510(self):
        value = "x" * 3510
        self.assertEqual(bounded_text(value, 3510), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3509)

    def test_boundary_03511(self):
        value = "x" * 3511
        self.assertEqual(bounded_text(value, 3511), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3510)

    def test_boundary_03512(self):
        value = "x" * 3512
        self.assertEqual(bounded_text(value, 3512), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3511)

    def test_boundary_03513(self):
        value = "x" * 3513
        self.assertEqual(bounded_text(value, 3513), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3512)

    def test_boundary_03514(self):
        value = "x" * 3514
        self.assertEqual(bounded_text(value, 3514), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3513)

    def test_boundary_03515(self):
        value = "x" * 3515
        self.assertEqual(bounded_text(value, 3515), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3514)

    def test_boundary_03516(self):
        value = "x" * 3516
        self.assertEqual(bounded_text(value, 3516), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3515)

    def test_boundary_03517(self):
        value = "x" * 3517
        self.assertEqual(bounded_text(value, 3517), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3516)

    def test_boundary_03518(self):
        value = "x" * 3518
        self.assertEqual(bounded_text(value, 3518), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3517)

    def test_boundary_03519(self):
        value = "x" * 3519
        self.assertEqual(bounded_text(value, 3519), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3518)

    def test_boundary_03520(self):
        value = "x" * 3520
        self.assertEqual(bounded_text(value, 3520), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3519)

    def test_boundary_03521(self):
        value = "x" * 3521
        self.assertEqual(bounded_text(value, 3521), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3520)

    def test_boundary_03522(self):
        value = "x" * 3522
        self.assertEqual(bounded_text(value, 3522), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3521)

    def test_boundary_03523(self):
        value = "x" * 3523
        self.assertEqual(bounded_text(value, 3523), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3522)

    def test_boundary_03524(self):
        value = "x" * 3524
        self.assertEqual(bounded_text(value, 3524), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3523)

    def test_boundary_03525(self):
        value = "x" * 3525
        self.assertEqual(bounded_text(value, 3525), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3524)

    def test_boundary_03526(self):
        value = "x" * 3526
        self.assertEqual(bounded_text(value, 3526), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3525)

    def test_boundary_03527(self):
        value = "x" * 3527
        self.assertEqual(bounded_text(value, 3527), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3526)

    def test_boundary_03528(self):
        value = "x" * 3528
        self.assertEqual(bounded_text(value, 3528), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3527)

    def test_boundary_03529(self):
        value = "x" * 3529
        self.assertEqual(bounded_text(value, 3529), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3528)

    def test_boundary_03530(self):
        value = "x" * 3530
        self.assertEqual(bounded_text(value, 3530), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3529)

    def test_boundary_03531(self):
        value = "x" * 3531
        self.assertEqual(bounded_text(value, 3531), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3530)

    def test_boundary_03532(self):
        value = "x" * 3532
        self.assertEqual(bounded_text(value, 3532), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3531)

    def test_boundary_03533(self):
        value = "x" * 3533
        self.assertEqual(bounded_text(value, 3533), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3532)

    def test_boundary_03534(self):
        value = "x" * 3534
        self.assertEqual(bounded_text(value, 3534), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3533)

    def test_boundary_03535(self):
        value = "x" * 3535
        self.assertEqual(bounded_text(value, 3535), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3534)

    def test_boundary_03536(self):
        value = "x" * 3536
        self.assertEqual(bounded_text(value, 3536), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3535)

    def test_boundary_03537(self):
        value = "x" * 3537
        self.assertEqual(bounded_text(value, 3537), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3536)

    def test_boundary_03538(self):
        value = "x" * 3538
        self.assertEqual(bounded_text(value, 3538), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3537)

    def test_boundary_03539(self):
        value = "x" * 3539
        self.assertEqual(bounded_text(value, 3539), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3538)

    def test_boundary_03540(self):
        value = "x" * 3540
        self.assertEqual(bounded_text(value, 3540), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3539)

    def test_boundary_03541(self):
        value = "x" * 3541
        self.assertEqual(bounded_text(value, 3541), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3540)

    def test_boundary_03542(self):
        value = "x" * 3542
        self.assertEqual(bounded_text(value, 3542), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3541)

    def test_boundary_03543(self):
        value = "x" * 3543
        self.assertEqual(bounded_text(value, 3543), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3542)

    def test_boundary_03544(self):
        value = "x" * 3544
        self.assertEqual(bounded_text(value, 3544), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3543)

    def test_boundary_03545(self):
        value = "x" * 3545
        self.assertEqual(bounded_text(value, 3545), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3544)

    def test_boundary_03546(self):
        value = "x" * 3546
        self.assertEqual(bounded_text(value, 3546), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3545)

    def test_boundary_03547(self):
        value = "x" * 3547
        self.assertEqual(bounded_text(value, 3547), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3546)

    def test_boundary_03548(self):
        value = "x" * 3548
        self.assertEqual(bounded_text(value, 3548), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3547)

    def test_boundary_03549(self):
        value = "x" * 3549
        self.assertEqual(bounded_text(value, 3549), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3548)

    def test_boundary_03550(self):
        value = "x" * 3550
        self.assertEqual(bounded_text(value, 3550), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3549)

    def test_boundary_03551(self):
        value = "x" * 3551
        self.assertEqual(bounded_text(value, 3551), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3550)

    def test_boundary_03552(self):
        value = "x" * 3552
        self.assertEqual(bounded_text(value, 3552), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3551)

    def test_boundary_03553(self):
        value = "x" * 3553
        self.assertEqual(bounded_text(value, 3553), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3552)

    def test_boundary_03554(self):
        value = "x" * 3554
        self.assertEqual(bounded_text(value, 3554), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3553)

    def test_boundary_03555(self):
        value = "x" * 3555
        self.assertEqual(bounded_text(value, 3555), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3554)

    def test_boundary_03556(self):
        value = "x" * 3556
        self.assertEqual(bounded_text(value, 3556), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3555)

    def test_boundary_03557(self):
        value = "x" * 3557
        self.assertEqual(bounded_text(value, 3557), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3556)

    def test_boundary_03558(self):
        value = "x" * 3558
        self.assertEqual(bounded_text(value, 3558), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3557)

    def test_boundary_03559(self):
        value = "x" * 3559
        self.assertEqual(bounded_text(value, 3559), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3558)

    def test_boundary_03560(self):
        value = "x" * 3560
        self.assertEqual(bounded_text(value, 3560), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3559)

    def test_boundary_03561(self):
        value = "x" * 3561
        self.assertEqual(bounded_text(value, 3561), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3560)

    def test_boundary_03562(self):
        value = "x" * 3562
        self.assertEqual(bounded_text(value, 3562), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3561)

    def test_boundary_03563(self):
        value = "x" * 3563
        self.assertEqual(bounded_text(value, 3563), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3562)

    def test_boundary_03564(self):
        value = "x" * 3564
        self.assertEqual(bounded_text(value, 3564), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3563)

    def test_boundary_03565(self):
        value = "x" * 3565
        self.assertEqual(bounded_text(value, 3565), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3564)

    def test_boundary_03566(self):
        value = "x" * 3566
        self.assertEqual(bounded_text(value, 3566), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3565)

    def test_boundary_03567(self):
        value = "x" * 3567
        self.assertEqual(bounded_text(value, 3567), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3566)

    def test_boundary_03568(self):
        value = "x" * 3568
        self.assertEqual(bounded_text(value, 3568), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3567)

    def test_boundary_03569(self):
        value = "x" * 3569
        self.assertEqual(bounded_text(value, 3569), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3568)

    def test_boundary_03570(self):
        value = "x" * 3570
        self.assertEqual(bounded_text(value, 3570), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3569)

    def test_boundary_03571(self):
        value = "x" * 3571
        self.assertEqual(bounded_text(value, 3571), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3570)

    def test_boundary_03572(self):
        value = "x" * 3572
        self.assertEqual(bounded_text(value, 3572), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3571)

    def test_boundary_03573(self):
        value = "x" * 3573
        self.assertEqual(bounded_text(value, 3573), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3572)

    def test_boundary_03574(self):
        value = "x" * 3574
        self.assertEqual(bounded_text(value, 3574), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3573)

    def test_boundary_03575(self):
        value = "x" * 3575
        self.assertEqual(bounded_text(value, 3575), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3574)

    def test_boundary_03576(self):
        value = "x" * 3576
        self.assertEqual(bounded_text(value, 3576), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3575)

    def test_boundary_03577(self):
        value = "x" * 3577
        self.assertEqual(bounded_text(value, 3577), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3576)

    def test_boundary_03578(self):
        value = "x" * 3578
        self.assertEqual(bounded_text(value, 3578), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3577)

    def test_boundary_03579(self):
        value = "x" * 3579
        self.assertEqual(bounded_text(value, 3579), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3578)

    def test_boundary_03580(self):
        value = "x" * 3580
        self.assertEqual(bounded_text(value, 3580), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3579)

    def test_boundary_03581(self):
        value = "x" * 3581
        self.assertEqual(bounded_text(value, 3581), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3580)

    def test_boundary_03582(self):
        value = "x" * 3582
        self.assertEqual(bounded_text(value, 3582), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3581)

    def test_boundary_03583(self):
        value = "x" * 3583
        self.assertEqual(bounded_text(value, 3583), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3582)

    def test_boundary_03584(self):
        value = "x" * 3584
        self.assertEqual(bounded_text(value, 3584), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3583)

    def test_boundary_03585(self):
        value = "x" * 3585
        self.assertEqual(bounded_text(value, 3585), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3584)

    def test_boundary_03586(self):
        value = "x" * 3586
        self.assertEqual(bounded_text(value, 3586), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3585)

    def test_boundary_03587(self):
        value = "x" * 3587
        self.assertEqual(bounded_text(value, 3587), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3586)

    def test_boundary_03588(self):
        value = "x" * 3588
        self.assertEqual(bounded_text(value, 3588), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3587)

    def test_boundary_03589(self):
        value = "x" * 3589
        self.assertEqual(bounded_text(value, 3589), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3588)

    def test_boundary_03590(self):
        value = "x" * 3590
        self.assertEqual(bounded_text(value, 3590), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3589)

    def test_boundary_03591(self):
        value = "x" * 3591
        self.assertEqual(bounded_text(value, 3591), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3590)

    def test_boundary_03592(self):
        value = "x" * 3592
        self.assertEqual(bounded_text(value, 3592), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3591)

    def test_boundary_03593(self):
        value = "x" * 3593
        self.assertEqual(bounded_text(value, 3593), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3592)

    def test_boundary_03594(self):
        value = "x" * 3594
        self.assertEqual(bounded_text(value, 3594), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3593)

    def test_boundary_03595(self):
        value = "x" * 3595
        self.assertEqual(bounded_text(value, 3595), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3594)

    def test_boundary_03596(self):
        value = "x" * 3596
        self.assertEqual(bounded_text(value, 3596), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3595)

    def test_boundary_03597(self):
        value = "x" * 3597
        self.assertEqual(bounded_text(value, 3597), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3596)

    def test_boundary_03598(self):
        value = "x" * 3598
        self.assertEqual(bounded_text(value, 3598), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3597)

    def test_boundary_03599(self):
        value = "x" * 3599
        self.assertEqual(bounded_text(value, 3599), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3598)

    def test_boundary_03600(self):
        value = "x" * 3600
        self.assertEqual(bounded_text(value, 3600), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 3599)

