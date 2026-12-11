"""Generated boundary test cases; not handwritten production code."""
import unittest
from sdlc.projects import bounded_text

class GeneratedValidation(unittest.TestCase):
    def test_boundary_01201(self):
        value = "x" * 1201
        self.assertEqual(bounded_text(value, 1201), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1200)

    def test_boundary_01202(self):
        value = "x" * 1202
        self.assertEqual(bounded_text(value, 1202), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1201)

    def test_boundary_01203(self):
        value = "x" * 1203
        self.assertEqual(bounded_text(value, 1203), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1202)

    def test_boundary_01204(self):
        value = "x" * 1204
        self.assertEqual(bounded_text(value, 1204), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1203)

    def test_boundary_01205(self):
        value = "x" * 1205
        self.assertEqual(bounded_text(value, 1205), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1204)

    def test_boundary_01206(self):
        value = "x" * 1206
        self.assertEqual(bounded_text(value, 1206), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1205)

    def test_boundary_01207(self):
        value = "x" * 1207
        self.assertEqual(bounded_text(value, 1207), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1206)

    def test_boundary_01208(self):
        value = "x" * 1208
        self.assertEqual(bounded_text(value, 1208), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1207)

    def test_boundary_01209(self):
        value = "x" * 1209
        self.assertEqual(bounded_text(value, 1209), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1208)

    def test_boundary_01210(self):
        value = "x" * 1210
        self.assertEqual(bounded_text(value, 1210), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1209)

    def test_boundary_01211(self):
        value = "x" * 1211
        self.assertEqual(bounded_text(value, 1211), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1210)

    def test_boundary_01212(self):
        value = "x" * 1212
        self.assertEqual(bounded_text(value, 1212), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1211)

    def test_boundary_01213(self):
        value = "x" * 1213
        self.assertEqual(bounded_text(value, 1213), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1212)

    def test_boundary_01214(self):
        value = "x" * 1214
        self.assertEqual(bounded_text(value, 1214), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1213)

    def test_boundary_01215(self):
        value = "x" * 1215
        self.assertEqual(bounded_text(value, 1215), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1214)

    def test_boundary_01216(self):
        value = "x" * 1216
        self.assertEqual(bounded_text(value, 1216), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1215)

    def test_boundary_01217(self):
        value = "x" * 1217
        self.assertEqual(bounded_text(value, 1217), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1216)

    def test_boundary_01218(self):
        value = "x" * 1218
        self.assertEqual(bounded_text(value, 1218), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1217)

    def test_boundary_01219(self):
        value = "x" * 1219
        self.assertEqual(bounded_text(value, 1219), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1218)

    def test_boundary_01220(self):
        value = "x" * 1220
        self.assertEqual(bounded_text(value, 1220), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1219)

    def test_boundary_01221(self):
        value = "x" * 1221
        self.assertEqual(bounded_text(value, 1221), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1220)

    def test_boundary_01222(self):
        value = "x" * 1222
        self.assertEqual(bounded_text(value, 1222), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1221)

    def test_boundary_01223(self):
        value = "x" * 1223
        self.assertEqual(bounded_text(value, 1223), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1222)

    def test_boundary_01224(self):
        value = "x" * 1224
        self.assertEqual(bounded_text(value, 1224), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1223)

    def test_boundary_01225(self):
        value = "x" * 1225
        self.assertEqual(bounded_text(value, 1225), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1224)

    def test_boundary_01226(self):
        value = "x" * 1226
        self.assertEqual(bounded_text(value, 1226), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1225)

    def test_boundary_01227(self):
        value = "x" * 1227
        self.assertEqual(bounded_text(value, 1227), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1226)

    def test_boundary_01228(self):
        value = "x" * 1228
        self.assertEqual(bounded_text(value, 1228), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1227)

    def test_boundary_01229(self):
        value = "x" * 1229
        self.assertEqual(bounded_text(value, 1229), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1228)

    def test_boundary_01230(self):
        value = "x" * 1230
        self.assertEqual(bounded_text(value, 1230), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1229)

    def test_boundary_01231(self):
        value = "x" * 1231
        self.assertEqual(bounded_text(value, 1231), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1230)

    def test_boundary_01232(self):
        value = "x" * 1232
        self.assertEqual(bounded_text(value, 1232), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1231)

    def test_boundary_01233(self):
        value = "x" * 1233
        self.assertEqual(bounded_text(value, 1233), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1232)

    def test_boundary_01234(self):
        value = "x" * 1234
        self.assertEqual(bounded_text(value, 1234), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1233)

    def test_boundary_01235(self):
        value = "x" * 1235
        self.assertEqual(bounded_text(value, 1235), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1234)

    def test_boundary_01236(self):
        value = "x" * 1236
        self.assertEqual(bounded_text(value, 1236), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1235)

    def test_boundary_01237(self):
        value = "x" * 1237
        self.assertEqual(bounded_text(value, 1237), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1236)

    def test_boundary_01238(self):
        value = "x" * 1238
        self.assertEqual(bounded_text(value, 1238), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1237)

    def test_boundary_01239(self):
        value = "x" * 1239
        self.assertEqual(bounded_text(value, 1239), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1238)

    def test_boundary_01240(self):
        value = "x" * 1240
        self.assertEqual(bounded_text(value, 1240), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1239)

    def test_boundary_01241(self):
        value = "x" * 1241
        self.assertEqual(bounded_text(value, 1241), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1240)

    def test_boundary_01242(self):
        value = "x" * 1242
        self.assertEqual(bounded_text(value, 1242), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1241)

    def test_boundary_01243(self):
        value = "x" * 1243
        self.assertEqual(bounded_text(value, 1243), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1242)

    def test_boundary_01244(self):
        value = "x" * 1244
        self.assertEqual(bounded_text(value, 1244), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1243)

    def test_boundary_01245(self):
        value = "x" * 1245
        self.assertEqual(bounded_text(value, 1245), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1244)

    def test_boundary_01246(self):
        value = "x" * 1246
        self.assertEqual(bounded_text(value, 1246), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1245)

    def test_boundary_01247(self):
        value = "x" * 1247
        self.assertEqual(bounded_text(value, 1247), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1246)

    def test_boundary_01248(self):
        value = "x" * 1248
        self.assertEqual(bounded_text(value, 1248), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1247)

    def test_boundary_01249(self):
        value = "x" * 1249
        self.assertEqual(bounded_text(value, 1249), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1248)

    def test_boundary_01250(self):
        value = "x" * 1250
        self.assertEqual(bounded_text(value, 1250), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1249)

    def test_boundary_01251(self):
        value = "x" * 1251
        self.assertEqual(bounded_text(value, 1251), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1250)

    def test_boundary_01252(self):
        value = "x" * 1252
        self.assertEqual(bounded_text(value, 1252), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1251)

    def test_boundary_01253(self):
        value = "x" * 1253
        self.assertEqual(bounded_text(value, 1253), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1252)

    def test_boundary_01254(self):
        value = "x" * 1254
        self.assertEqual(bounded_text(value, 1254), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1253)

    def test_boundary_01255(self):
        value = "x" * 1255
        self.assertEqual(bounded_text(value, 1255), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1254)

    def test_boundary_01256(self):
        value = "x" * 1256
        self.assertEqual(bounded_text(value, 1256), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1255)

    def test_boundary_01257(self):
        value = "x" * 1257
        self.assertEqual(bounded_text(value, 1257), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1256)

    def test_boundary_01258(self):
        value = "x" * 1258
        self.assertEqual(bounded_text(value, 1258), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1257)

    def test_boundary_01259(self):
        value = "x" * 1259
        self.assertEqual(bounded_text(value, 1259), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1258)

    def test_boundary_01260(self):
        value = "x" * 1260
        self.assertEqual(bounded_text(value, 1260), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1259)

    def test_boundary_01261(self):
        value = "x" * 1261
        self.assertEqual(bounded_text(value, 1261), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1260)

    def test_boundary_01262(self):
        value = "x" * 1262
        self.assertEqual(bounded_text(value, 1262), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1261)

    def test_boundary_01263(self):
        value = "x" * 1263
        self.assertEqual(bounded_text(value, 1263), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1262)

    def test_boundary_01264(self):
        value = "x" * 1264
        self.assertEqual(bounded_text(value, 1264), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1263)

    def test_boundary_01265(self):
        value = "x" * 1265
        self.assertEqual(bounded_text(value, 1265), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1264)

    def test_boundary_01266(self):
        value = "x" * 1266
        self.assertEqual(bounded_text(value, 1266), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1265)

    def test_boundary_01267(self):
        value = "x" * 1267
        self.assertEqual(bounded_text(value, 1267), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1266)

    def test_boundary_01268(self):
        value = "x" * 1268
        self.assertEqual(bounded_text(value, 1268), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1267)

    def test_boundary_01269(self):
        value = "x" * 1269
        self.assertEqual(bounded_text(value, 1269), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1268)

    def test_boundary_01270(self):
        value = "x" * 1270
        self.assertEqual(bounded_text(value, 1270), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1269)

    def test_boundary_01271(self):
        value = "x" * 1271
        self.assertEqual(bounded_text(value, 1271), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1270)

    def test_boundary_01272(self):
        value = "x" * 1272
        self.assertEqual(bounded_text(value, 1272), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1271)

    def test_boundary_01273(self):
        value = "x" * 1273
        self.assertEqual(bounded_text(value, 1273), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1272)

    def test_boundary_01274(self):
        value = "x" * 1274
        self.assertEqual(bounded_text(value, 1274), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1273)

    def test_boundary_01275(self):
        value = "x" * 1275
        self.assertEqual(bounded_text(value, 1275), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1274)

    def test_boundary_01276(self):
        value = "x" * 1276
        self.assertEqual(bounded_text(value, 1276), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1275)

    def test_boundary_01277(self):
        value = "x" * 1277
        self.assertEqual(bounded_text(value, 1277), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1276)

    def test_boundary_01278(self):
        value = "x" * 1278
        self.assertEqual(bounded_text(value, 1278), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1277)

    def test_boundary_01279(self):
        value = "x" * 1279
        self.assertEqual(bounded_text(value, 1279), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1278)

    def test_boundary_01280(self):
        value = "x" * 1280
        self.assertEqual(bounded_text(value, 1280), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1279)

    def test_boundary_01281(self):
        value = "x" * 1281
        self.assertEqual(bounded_text(value, 1281), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1280)

    def test_boundary_01282(self):
        value = "x" * 1282
        self.assertEqual(bounded_text(value, 1282), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1281)

    def test_boundary_01283(self):
        value = "x" * 1283
        self.assertEqual(bounded_text(value, 1283), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1282)

    def test_boundary_01284(self):
        value = "x" * 1284
        self.assertEqual(bounded_text(value, 1284), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1283)

    def test_boundary_01285(self):
        value = "x" * 1285
        self.assertEqual(bounded_text(value, 1285), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1284)

    def test_boundary_01286(self):
        value = "x" * 1286
        self.assertEqual(bounded_text(value, 1286), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1285)

    def test_boundary_01287(self):
        value = "x" * 1287
        self.assertEqual(bounded_text(value, 1287), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1286)

    def test_boundary_01288(self):
        value = "x" * 1288
        self.assertEqual(bounded_text(value, 1288), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1287)

    def test_boundary_01289(self):
        value = "x" * 1289
        self.assertEqual(bounded_text(value, 1289), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1288)

    def test_boundary_01290(self):
        value = "x" * 1290
        self.assertEqual(bounded_text(value, 1290), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1289)

    def test_boundary_01291(self):
        value = "x" * 1291
        self.assertEqual(bounded_text(value, 1291), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1290)

    def test_boundary_01292(self):
        value = "x" * 1292
        self.assertEqual(bounded_text(value, 1292), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1291)

    def test_boundary_01293(self):
        value = "x" * 1293
        self.assertEqual(bounded_text(value, 1293), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1292)

    def test_boundary_01294(self):
        value = "x" * 1294
        self.assertEqual(bounded_text(value, 1294), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1293)

    def test_boundary_01295(self):
        value = "x" * 1295
        self.assertEqual(bounded_text(value, 1295), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1294)

    def test_boundary_01296(self):
        value = "x" * 1296
        self.assertEqual(bounded_text(value, 1296), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1295)

    def test_boundary_01297(self):
        value = "x" * 1297
        self.assertEqual(bounded_text(value, 1297), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1296)

    def test_boundary_01298(self):
        value = "x" * 1298
        self.assertEqual(bounded_text(value, 1298), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1297)

    def test_boundary_01299(self):
        value = "x" * 1299
        self.assertEqual(bounded_text(value, 1299), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1298)

    def test_boundary_01300(self):
        value = "x" * 1300
        self.assertEqual(bounded_text(value, 1300), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1299)

    def test_boundary_01301(self):
        value = "x" * 1301
        self.assertEqual(bounded_text(value, 1301), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1300)

    def test_boundary_01302(self):
        value = "x" * 1302
        self.assertEqual(bounded_text(value, 1302), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1301)

    def test_boundary_01303(self):
        value = "x" * 1303
        self.assertEqual(bounded_text(value, 1303), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1302)

    def test_boundary_01304(self):
        value = "x" * 1304
        self.assertEqual(bounded_text(value, 1304), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1303)

    def test_boundary_01305(self):
        value = "x" * 1305
        self.assertEqual(bounded_text(value, 1305), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1304)

    def test_boundary_01306(self):
        value = "x" * 1306
        self.assertEqual(bounded_text(value, 1306), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1305)

    def test_boundary_01307(self):
        value = "x" * 1307
        self.assertEqual(bounded_text(value, 1307), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1306)

    def test_boundary_01308(self):
        value = "x" * 1308
        self.assertEqual(bounded_text(value, 1308), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1307)

    def test_boundary_01309(self):
        value = "x" * 1309
        self.assertEqual(bounded_text(value, 1309), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1308)

    def test_boundary_01310(self):
        value = "x" * 1310
        self.assertEqual(bounded_text(value, 1310), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1309)

    def test_boundary_01311(self):
        value = "x" * 1311
        self.assertEqual(bounded_text(value, 1311), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1310)

    def test_boundary_01312(self):
        value = "x" * 1312
        self.assertEqual(bounded_text(value, 1312), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1311)

    def test_boundary_01313(self):
        value = "x" * 1313
        self.assertEqual(bounded_text(value, 1313), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1312)

    def test_boundary_01314(self):
        value = "x" * 1314
        self.assertEqual(bounded_text(value, 1314), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1313)

    def test_boundary_01315(self):
        value = "x" * 1315
        self.assertEqual(bounded_text(value, 1315), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1314)

    def test_boundary_01316(self):
        value = "x" * 1316
        self.assertEqual(bounded_text(value, 1316), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1315)

    def test_boundary_01317(self):
        value = "x" * 1317
        self.assertEqual(bounded_text(value, 1317), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1316)

    def test_boundary_01318(self):
        value = "x" * 1318
        self.assertEqual(bounded_text(value, 1318), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1317)

    def test_boundary_01319(self):
        value = "x" * 1319
        self.assertEqual(bounded_text(value, 1319), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1318)

    def test_boundary_01320(self):
        value = "x" * 1320
        self.assertEqual(bounded_text(value, 1320), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1319)

    def test_boundary_01321(self):
        value = "x" * 1321
        self.assertEqual(bounded_text(value, 1321), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1320)

    def test_boundary_01322(self):
        value = "x" * 1322
        self.assertEqual(bounded_text(value, 1322), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1321)

    def test_boundary_01323(self):
        value = "x" * 1323
        self.assertEqual(bounded_text(value, 1323), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1322)

    def test_boundary_01324(self):
        value = "x" * 1324
        self.assertEqual(bounded_text(value, 1324), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1323)

    def test_boundary_01325(self):
        value = "x" * 1325
        self.assertEqual(bounded_text(value, 1325), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1324)

    def test_boundary_01326(self):
        value = "x" * 1326
        self.assertEqual(bounded_text(value, 1326), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1325)

    def test_boundary_01327(self):
        value = "x" * 1327
        self.assertEqual(bounded_text(value, 1327), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1326)

    def test_boundary_01328(self):
        value = "x" * 1328
        self.assertEqual(bounded_text(value, 1328), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1327)

    def test_boundary_01329(self):
        value = "x" * 1329
        self.assertEqual(bounded_text(value, 1329), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1328)

    def test_boundary_01330(self):
        value = "x" * 1330
        self.assertEqual(bounded_text(value, 1330), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1329)

    def test_boundary_01331(self):
        value = "x" * 1331
        self.assertEqual(bounded_text(value, 1331), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1330)

    def test_boundary_01332(self):
        value = "x" * 1332
        self.assertEqual(bounded_text(value, 1332), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1331)

    def test_boundary_01333(self):
        value = "x" * 1333
        self.assertEqual(bounded_text(value, 1333), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1332)

    def test_boundary_01334(self):
        value = "x" * 1334
        self.assertEqual(bounded_text(value, 1334), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1333)

    def test_boundary_01335(self):
        value = "x" * 1335
        self.assertEqual(bounded_text(value, 1335), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1334)

    def test_boundary_01336(self):
        value = "x" * 1336
        self.assertEqual(bounded_text(value, 1336), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1335)

    def test_boundary_01337(self):
        value = "x" * 1337
        self.assertEqual(bounded_text(value, 1337), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1336)

    def test_boundary_01338(self):
        value = "x" * 1338
        self.assertEqual(bounded_text(value, 1338), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1337)

    def test_boundary_01339(self):
        value = "x" * 1339
        self.assertEqual(bounded_text(value, 1339), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1338)

    def test_boundary_01340(self):
        value = "x" * 1340
        self.assertEqual(bounded_text(value, 1340), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1339)

    def test_boundary_01341(self):
        value = "x" * 1341
        self.assertEqual(bounded_text(value, 1341), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1340)

    def test_boundary_01342(self):
        value = "x" * 1342
        self.assertEqual(bounded_text(value, 1342), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1341)

    def test_boundary_01343(self):
        value = "x" * 1343
        self.assertEqual(bounded_text(value, 1343), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1342)

    def test_boundary_01344(self):
        value = "x" * 1344
        self.assertEqual(bounded_text(value, 1344), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1343)

    def test_boundary_01345(self):
        value = "x" * 1345
        self.assertEqual(bounded_text(value, 1345), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1344)

    def test_boundary_01346(self):
        value = "x" * 1346
        self.assertEqual(bounded_text(value, 1346), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1345)

    def test_boundary_01347(self):
        value = "x" * 1347
        self.assertEqual(bounded_text(value, 1347), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1346)

    def test_boundary_01348(self):
        value = "x" * 1348
        self.assertEqual(bounded_text(value, 1348), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1347)

    def test_boundary_01349(self):
        value = "x" * 1349
        self.assertEqual(bounded_text(value, 1349), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1348)

    def test_boundary_01350(self):
        value = "x" * 1350
        self.assertEqual(bounded_text(value, 1350), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1349)

    def test_boundary_01351(self):
        value = "x" * 1351
        self.assertEqual(bounded_text(value, 1351), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1350)

    def test_boundary_01352(self):
        value = "x" * 1352
        self.assertEqual(bounded_text(value, 1352), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1351)

    def test_boundary_01353(self):
        value = "x" * 1353
        self.assertEqual(bounded_text(value, 1353), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1352)

    def test_boundary_01354(self):
        value = "x" * 1354
        self.assertEqual(bounded_text(value, 1354), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1353)

    def test_boundary_01355(self):
        value = "x" * 1355
        self.assertEqual(bounded_text(value, 1355), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1354)

    def test_boundary_01356(self):
        value = "x" * 1356
        self.assertEqual(bounded_text(value, 1356), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1355)

    def test_boundary_01357(self):
        value = "x" * 1357
        self.assertEqual(bounded_text(value, 1357), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1356)

    def test_boundary_01358(self):
        value = "x" * 1358
        self.assertEqual(bounded_text(value, 1358), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1357)

    def test_boundary_01359(self):
        value = "x" * 1359
        self.assertEqual(bounded_text(value, 1359), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1358)

    def test_boundary_01360(self):
        value = "x" * 1360
        self.assertEqual(bounded_text(value, 1360), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1359)

    def test_boundary_01361(self):
        value = "x" * 1361
        self.assertEqual(bounded_text(value, 1361), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1360)

    def test_boundary_01362(self):
        value = "x" * 1362
        self.assertEqual(bounded_text(value, 1362), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1361)

    def test_boundary_01363(self):
        value = "x" * 1363
        self.assertEqual(bounded_text(value, 1363), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1362)

    def test_boundary_01364(self):
        value = "x" * 1364
        self.assertEqual(bounded_text(value, 1364), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1363)

    def test_boundary_01365(self):
        value = "x" * 1365
        self.assertEqual(bounded_text(value, 1365), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1364)

    def test_boundary_01366(self):
        value = "x" * 1366
        self.assertEqual(bounded_text(value, 1366), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1365)

    def test_boundary_01367(self):
        value = "x" * 1367
        self.assertEqual(bounded_text(value, 1367), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1366)

    def test_boundary_01368(self):
        value = "x" * 1368
        self.assertEqual(bounded_text(value, 1368), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1367)

    def test_boundary_01369(self):
        value = "x" * 1369
        self.assertEqual(bounded_text(value, 1369), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1368)

    def test_boundary_01370(self):
        value = "x" * 1370
        self.assertEqual(bounded_text(value, 1370), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1369)

    def test_boundary_01371(self):
        value = "x" * 1371
        self.assertEqual(bounded_text(value, 1371), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1370)

    def test_boundary_01372(self):
        value = "x" * 1372
        self.assertEqual(bounded_text(value, 1372), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1371)

    def test_boundary_01373(self):
        value = "x" * 1373
        self.assertEqual(bounded_text(value, 1373), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1372)

    def test_boundary_01374(self):
        value = "x" * 1374
        self.assertEqual(bounded_text(value, 1374), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1373)

    def test_boundary_01375(self):
        value = "x" * 1375
        self.assertEqual(bounded_text(value, 1375), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1374)

    def test_boundary_01376(self):
        value = "x" * 1376
        self.assertEqual(bounded_text(value, 1376), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1375)

    def test_boundary_01377(self):
        value = "x" * 1377
        self.assertEqual(bounded_text(value, 1377), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1376)

    def test_boundary_01378(self):
        value = "x" * 1378
        self.assertEqual(bounded_text(value, 1378), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1377)

    def test_boundary_01379(self):
        value = "x" * 1379
        self.assertEqual(bounded_text(value, 1379), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1378)

    def test_boundary_01380(self):
        value = "x" * 1380
        self.assertEqual(bounded_text(value, 1380), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1379)

    def test_boundary_01381(self):
        value = "x" * 1381
        self.assertEqual(bounded_text(value, 1381), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1380)

    def test_boundary_01382(self):
        value = "x" * 1382
        self.assertEqual(bounded_text(value, 1382), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1381)

    def test_boundary_01383(self):
        value = "x" * 1383
        self.assertEqual(bounded_text(value, 1383), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1382)

    def test_boundary_01384(self):
        value = "x" * 1384
        self.assertEqual(bounded_text(value, 1384), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1383)

    def test_boundary_01385(self):
        value = "x" * 1385
        self.assertEqual(bounded_text(value, 1385), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1384)

    def test_boundary_01386(self):
        value = "x" * 1386
        self.assertEqual(bounded_text(value, 1386), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1385)

    def test_boundary_01387(self):
        value = "x" * 1387
        self.assertEqual(bounded_text(value, 1387), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1386)

    def test_boundary_01388(self):
        value = "x" * 1388
        self.assertEqual(bounded_text(value, 1388), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1387)

    def test_boundary_01389(self):
        value = "x" * 1389
        self.assertEqual(bounded_text(value, 1389), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1388)

    def test_boundary_01390(self):
        value = "x" * 1390
        self.assertEqual(bounded_text(value, 1390), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1389)

    def test_boundary_01391(self):
        value = "x" * 1391
        self.assertEqual(bounded_text(value, 1391), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1390)

    def test_boundary_01392(self):
        value = "x" * 1392
        self.assertEqual(bounded_text(value, 1392), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1391)

    def test_boundary_01393(self):
        value = "x" * 1393
        self.assertEqual(bounded_text(value, 1393), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1392)

    def test_boundary_01394(self):
        value = "x" * 1394
        self.assertEqual(bounded_text(value, 1394), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1393)

    def test_boundary_01395(self):
        value = "x" * 1395
        self.assertEqual(bounded_text(value, 1395), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1394)

    def test_boundary_01396(self):
        value = "x" * 1396
        self.assertEqual(bounded_text(value, 1396), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1395)

    def test_boundary_01397(self):
        value = "x" * 1397
        self.assertEqual(bounded_text(value, 1397), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1396)

    def test_boundary_01398(self):
        value = "x" * 1398
        self.assertEqual(bounded_text(value, 1398), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1397)

    def test_boundary_01399(self):
        value = "x" * 1399
        self.assertEqual(bounded_text(value, 1399), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1398)

    def test_boundary_01400(self):
        value = "x" * 1400
        self.assertEqual(bounded_text(value, 1400), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1399)

    def test_boundary_01401(self):
        value = "x" * 1401
        self.assertEqual(bounded_text(value, 1401), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1400)

    def test_boundary_01402(self):
        value = "x" * 1402
        self.assertEqual(bounded_text(value, 1402), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1401)

    def test_boundary_01403(self):
        value = "x" * 1403
        self.assertEqual(bounded_text(value, 1403), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1402)

    def test_boundary_01404(self):
        value = "x" * 1404
        self.assertEqual(bounded_text(value, 1404), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1403)

    def test_boundary_01405(self):
        value = "x" * 1405
        self.assertEqual(bounded_text(value, 1405), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1404)

    def test_boundary_01406(self):
        value = "x" * 1406
        self.assertEqual(bounded_text(value, 1406), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1405)

    def test_boundary_01407(self):
        value = "x" * 1407
        self.assertEqual(bounded_text(value, 1407), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1406)

    def test_boundary_01408(self):
        value = "x" * 1408
        self.assertEqual(bounded_text(value, 1408), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1407)

    def test_boundary_01409(self):
        value = "x" * 1409
        self.assertEqual(bounded_text(value, 1409), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1408)

    def test_boundary_01410(self):
        value = "x" * 1410
        self.assertEqual(bounded_text(value, 1410), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1409)

    def test_boundary_01411(self):
        value = "x" * 1411
        self.assertEqual(bounded_text(value, 1411), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1410)

    def test_boundary_01412(self):
        value = "x" * 1412
        self.assertEqual(bounded_text(value, 1412), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1411)

    def test_boundary_01413(self):
        value = "x" * 1413
        self.assertEqual(bounded_text(value, 1413), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1412)

    def test_boundary_01414(self):
        value = "x" * 1414
        self.assertEqual(bounded_text(value, 1414), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1413)

    def test_boundary_01415(self):
        value = "x" * 1415
        self.assertEqual(bounded_text(value, 1415), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1414)

    def test_boundary_01416(self):
        value = "x" * 1416
        self.assertEqual(bounded_text(value, 1416), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1415)

    def test_boundary_01417(self):
        value = "x" * 1417
        self.assertEqual(bounded_text(value, 1417), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1416)

    def test_boundary_01418(self):
        value = "x" * 1418
        self.assertEqual(bounded_text(value, 1418), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1417)

    def test_boundary_01419(self):
        value = "x" * 1419
        self.assertEqual(bounded_text(value, 1419), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1418)

    def test_boundary_01420(self):
        value = "x" * 1420
        self.assertEqual(bounded_text(value, 1420), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1419)

    def test_boundary_01421(self):
        value = "x" * 1421
        self.assertEqual(bounded_text(value, 1421), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1420)

    def test_boundary_01422(self):
        value = "x" * 1422
        self.assertEqual(bounded_text(value, 1422), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1421)

    def test_boundary_01423(self):
        value = "x" * 1423
        self.assertEqual(bounded_text(value, 1423), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1422)

    def test_boundary_01424(self):
        value = "x" * 1424
        self.assertEqual(bounded_text(value, 1424), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1423)

    def test_boundary_01425(self):
        value = "x" * 1425
        self.assertEqual(bounded_text(value, 1425), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1424)

    def test_boundary_01426(self):
        value = "x" * 1426
        self.assertEqual(bounded_text(value, 1426), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1425)

    def test_boundary_01427(self):
        value = "x" * 1427
        self.assertEqual(bounded_text(value, 1427), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1426)

    def test_boundary_01428(self):
        value = "x" * 1428
        self.assertEqual(bounded_text(value, 1428), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1427)

    def test_boundary_01429(self):
        value = "x" * 1429
        self.assertEqual(bounded_text(value, 1429), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1428)

    def test_boundary_01430(self):
        value = "x" * 1430
        self.assertEqual(bounded_text(value, 1430), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1429)

    def test_boundary_01431(self):
        value = "x" * 1431
        self.assertEqual(bounded_text(value, 1431), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1430)

    def test_boundary_01432(self):
        value = "x" * 1432
        self.assertEqual(bounded_text(value, 1432), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1431)

    def test_boundary_01433(self):
        value = "x" * 1433
        self.assertEqual(bounded_text(value, 1433), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1432)

    def test_boundary_01434(self):
        value = "x" * 1434
        self.assertEqual(bounded_text(value, 1434), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1433)

    def test_boundary_01435(self):
        value = "x" * 1435
        self.assertEqual(bounded_text(value, 1435), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1434)

    def test_boundary_01436(self):
        value = "x" * 1436
        self.assertEqual(bounded_text(value, 1436), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1435)

    def test_boundary_01437(self):
        value = "x" * 1437
        self.assertEqual(bounded_text(value, 1437), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1436)

    def test_boundary_01438(self):
        value = "x" * 1438
        self.assertEqual(bounded_text(value, 1438), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1437)

    def test_boundary_01439(self):
        value = "x" * 1439
        self.assertEqual(bounded_text(value, 1439), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1438)

    def test_boundary_01440(self):
        value = "x" * 1440
        self.assertEqual(bounded_text(value, 1440), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1439)

    def test_boundary_01441(self):
        value = "x" * 1441
        self.assertEqual(bounded_text(value, 1441), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1440)

    def test_boundary_01442(self):
        value = "x" * 1442
        self.assertEqual(bounded_text(value, 1442), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1441)

    def test_boundary_01443(self):
        value = "x" * 1443
        self.assertEqual(bounded_text(value, 1443), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1442)

    def test_boundary_01444(self):
        value = "x" * 1444
        self.assertEqual(bounded_text(value, 1444), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1443)

    def test_boundary_01445(self):
        value = "x" * 1445
        self.assertEqual(bounded_text(value, 1445), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1444)

    def test_boundary_01446(self):
        value = "x" * 1446
        self.assertEqual(bounded_text(value, 1446), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1445)

    def test_boundary_01447(self):
        value = "x" * 1447
        self.assertEqual(bounded_text(value, 1447), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1446)

    def test_boundary_01448(self):
        value = "x" * 1448
        self.assertEqual(bounded_text(value, 1448), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1447)

    def test_boundary_01449(self):
        value = "x" * 1449
        self.assertEqual(bounded_text(value, 1449), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1448)

    def test_boundary_01450(self):
        value = "x" * 1450
        self.assertEqual(bounded_text(value, 1450), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1449)

    def test_boundary_01451(self):
        value = "x" * 1451
        self.assertEqual(bounded_text(value, 1451), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1450)

    def test_boundary_01452(self):
        value = "x" * 1452
        self.assertEqual(bounded_text(value, 1452), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1451)

    def test_boundary_01453(self):
        value = "x" * 1453
        self.assertEqual(bounded_text(value, 1453), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1452)

    def test_boundary_01454(self):
        value = "x" * 1454
        self.assertEqual(bounded_text(value, 1454), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1453)

    def test_boundary_01455(self):
        value = "x" * 1455
        self.assertEqual(bounded_text(value, 1455), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1454)

    def test_boundary_01456(self):
        value = "x" * 1456
        self.assertEqual(bounded_text(value, 1456), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1455)

    def test_boundary_01457(self):
        value = "x" * 1457
        self.assertEqual(bounded_text(value, 1457), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1456)

    def test_boundary_01458(self):
        value = "x" * 1458
        self.assertEqual(bounded_text(value, 1458), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1457)

    def test_boundary_01459(self):
        value = "x" * 1459
        self.assertEqual(bounded_text(value, 1459), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1458)

    def test_boundary_01460(self):
        value = "x" * 1460
        self.assertEqual(bounded_text(value, 1460), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1459)

    def test_boundary_01461(self):
        value = "x" * 1461
        self.assertEqual(bounded_text(value, 1461), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1460)

    def test_boundary_01462(self):
        value = "x" * 1462
        self.assertEqual(bounded_text(value, 1462), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1461)

    def test_boundary_01463(self):
        value = "x" * 1463
        self.assertEqual(bounded_text(value, 1463), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1462)

    def test_boundary_01464(self):
        value = "x" * 1464
        self.assertEqual(bounded_text(value, 1464), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1463)

    def test_boundary_01465(self):
        value = "x" * 1465
        self.assertEqual(bounded_text(value, 1465), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1464)

    def test_boundary_01466(self):
        value = "x" * 1466
        self.assertEqual(bounded_text(value, 1466), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1465)

    def test_boundary_01467(self):
        value = "x" * 1467
        self.assertEqual(bounded_text(value, 1467), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1466)

    def test_boundary_01468(self):
        value = "x" * 1468
        self.assertEqual(bounded_text(value, 1468), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1467)

    def test_boundary_01469(self):
        value = "x" * 1469
        self.assertEqual(bounded_text(value, 1469), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1468)

    def test_boundary_01470(self):
        value = "x" * 1470
        self.assertEqual(bounded_text(value, 1470), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1469)

    def test_boundary_01471(self):
        value = "x" * 1471
        self.assertEqual(bounded_text(value, 1471), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1470)

    def test_boundary_01472(self):
        value = "x" * 1472
        self.assertEqual(bounded_text(value, 1472), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1471)

    def test_boundary_01473(self):
        value = "x" * 1473
        self.assertEqual(bounded_text(value, 1473), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1472)

    def test_boundary_01474(self):
        value = "x" * 1474
        self.assertEqual(bounded_text(value, 1474), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1473)

    def test_boundary_01475(self):
        value = "x" * 1475
        self.assertEqual(bounded_text(value, 1475), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1474)

    def test_boundary_01476(self):
        value = "x" * 1476
        self.assertEqual(bounded_text(value, 1476), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1475)

    def test_boundary_01477(self):
        value = "x" * 1477
        self.assertEqual(bounded_text(value, 1477), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1476)

    def test_boundary_01478(self):
        value = "x" * 1478
        self.assertEqual(bounded_text(value, 1478), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1477)

    def test_boundary_01479(self):
        value = "x" * 1479
        self.assertEqual(bounded_text(value, 1479), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1478)

    def test_boundary_01480(self):
        value = "x" * 1480
        self.assertEqual(bounded_text(value, 1480), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1479)

    def test_boundary_01481(self):
        value = "x" * 1481
        self.assertEqual(bounded_text(value, 1481), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1480)

    def test_boundary_01482(self):
        value = "x" * 1482
        self.assertEqual(bounded_text(value, 1482), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1481)

    def test_boundary_01483(self):
        value = "x" * 1483
        self.assertEqual(bounded_text(value, 1483), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1482)

    def test_boundary_01484(self):
        value = "x" * 1484
        self.assertEqual(bounded_text(value, 1484), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1483)

    def test_boundary_01485(self):
        value = "x" * 1485
        self.assertEqual(bounded_text(value, 1485), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1484)

    def test_boundary_01486(self):
        value = "x" * 1486
        self.assertEqual(bounded_text(value, 1486), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1485)

    def test_boundary_01487(self):
        value = "x" * 1487
        self.assertEqual(bounded_text(value, 1487), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1486)

    def test_boundary_01488(self):
        value = "x" * 1488
        self.assertEqual(bounded_text(value, 1488), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1487)

    def test_boundary_01489(self):
        value = "x" * 1489
        self.assertEqual(bounded_text(value, 1489), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1488)

    def test_boundary_01490(self):
        value = "x" * 1490
        self.assertEqual(bounded_text(value, 1490), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1489)

    def test_boundary_01491(self):
        value = "x" * 1491
        self.assertEqual(bounded_text(value, 1491), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1490)

    def test_boundary_01492(self):
        value = "x" * 1492
        self.assertEqual(bounded_text(value, 1492), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1491)

    def test_boundary_01493(self):
        value = "x" * 1493
        self.assertEqual(bounded_text(value, 1493), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1492)

    def test_boundary_01494(self):
        value = "x" * 1494
        self.assertEqual(bounded_text(value, 1494), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1493)

    def test_boundary_01495(self):
        value = "x" * 1495
        self.assertEqual(bounded_text(value, 1495), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1494)

    def test_boundary_01496(self):
        value = "x" * 1496
        self.assertEqual(bounded_text(value, 1496), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1495)

    def test_boundary_01497(self):
        value = "x" * 1497
        self.assertEqual(bounded_text(value, 1497), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1496)

    def test_boundary_01498(self):
        value = "x" * 1498
        self.assertEqual(bounded_text(value, 1498), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1497)

    def test_boundary_01499(self):
        value = "x" * 1499
        self.assertEqual(bounded_text(value, 1499), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1498)

    def test_boundary_01500(self):
        value = "x" * 1500
        self.assertEqual(bounded_text(value, 1500), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1499)

    def test_boundary_01501(self):
        value = "x" * 1501
        self.assertEqual(bounded_text(value, 1501), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1500)

    def test_boundary_01502(self):
        value = "x" * 1502
        self.assertEqual(bounded_text(value, 1502), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1501)

    def test_boundary_01503(self):
        value = "x" * 1503
        self.assertEqual(bounded_text(value, 1503), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1502)

    def test_boundary_01504(self):
        value = "x" * 1504
        self.assertEqual(bounded_text(value, 1504), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1503)

    def test_boundary_01505(self):
        value = "x" * 1505
        self.assertEqual(bounded_text(value, 1505), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1504)

    def test_boundary_01506(self):
        value = "x" * 1506
        self.assertEqual(bounded_text(value, 1506), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1505)

    def test_boundary_01507(self):
        value = "x" * 1507
        self.assertEqual(bounded_text(value, 1507), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1506)

    def test_boundary_01508(self):
        value = "x" * 1508
        self.assertEqual(bounded_text(value, 1508), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1507)

    def test_boundary_01509(self):
        value = "x" * 1509
        self.assertEqual(bounded_text(value, 1509), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1508)

    def test_boundary_01510(self):
        value = "x" * 1510
        self.assertEqual(bounded_text(value, 1510), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1509)

    def test_boundary_01511(self):
        value = "x" * 1511
        self.assertEqual(bounded_text(value, 1511), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1510)

    def test_boundary_01512(self):
        value = "x" * 1512
        self.assertEqual(bounded_text(value, 1512), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1511)

    def test_boundary_01513(self):
        value = "x" * 1513
        self.assertEqual(bounded_text(value, 1513), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1512)

    def test_boundary_01514(self):
        value = "x" * 1514
        self.assertEqual(bounded_text(value, 1514), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1513)

    def test_boundary_01515(self):
        value = "x" * 1515
        self.assertEqual(bounded_text(value, 1515), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1514)

    def test_boundary_01516(self):
        value = "x" * 1516
        self.assertEqual(bounded_text(value, 1516), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1515)

    def test_boundary_01517(self):
        value = "x" * 1517
        self.assertEqual(bounded_text(value, 1517), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1516)

    def test_boundary_01518(self):
        value = "x" * 1518
        self.assertEqual(bounded_text(value, 1518), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1517)

    def test_boundary_01519(self):
        value = "x" * 1519
        self.assertEqual(bounded_text(value, 1519), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1518)

    def test_boundary_01520(self):
        value = "x" * 1520
        self.assertEqual(bounded_text(value, 1520), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1519)

    def test_boundary_01521(self):
        value = "x" * 1521
        self.assertEqual(bounded_text(value, 1521), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1520)

    def test_boundary_01522(self):
        value = "x" * 1522
        self.assertEqual(bounded_text(value, 1522), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1521)

    def test_boundary_01523(self):
        value = "x" * 1523
        self.assertEqual(bounded_text(value, 1523), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1522)

    def test_boundary_01524(self):
        value = "x" * 1524
        self.assertEqual(bounded_text(value, 1524), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1523)

    def test_boundary_01525(self):
        value = "x" * 1525
        self.assertEqual(bounded_text(value, 1525), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1524)

    def test_boundary_01526(self):
        value = "x" * 1526
        self.assertEqual(bounded_text(value, 1526), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1525)

    def test_boundary_01527(self):
        value = "x" * 1527
        self.assertEqual(bounded_text(value, 1527), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1526)

    def test_boundary_01528(self):
        value = "x" * 1528
        self.assertEqual(bounded_text(value, 1528), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1527)

    def test_boundary_01529(self):
        value = "x" * 1529
        self.assertEqual(bounded_text(value, 1529), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1528)

    def test_boundary_01530(self):
        value = "x" * 1530
        self.assertEqual(bounded_text(value, 1530), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1529)

    def test_boundary_01531(self):
        value = "x" * 1531
        self.assertEqual(bounded_text(value, 1531), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1530)

    def test_boundary_01532(self):
        value = "x" * 1532
        self.assertEqual(bounded_text(value, 1532), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1531)

    def test_boundary_01533(self):
        value = "x" * 1533
        self.assertEqual(bounded_text(value, 1533), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1532)

    def test_boundary_01534(self):
        value = "x" * 1534
        self.assertEqual(bounded_text(value, 1534), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1533)

    def test_boundary_01535(self):
        value = "x" * 1535
        self.assertEqual(bounded_text(value, 1535), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1534)

    def test_boundary_01536(self):
        value = "x" * 1536
        self.assertEqual(bounded_text(value, 1536), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1535)

    def test_boundary_01537(self):
        value = "x" * 1537
        self.assertEqual(bounded_text(value, 1537), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1536)

    def test_boundary_01538(self):
        value = "x" * 1538
        self.assertEqual(bounded_text(value, 1538), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1537)

    def test_boundary_01539(self):
        value = "x" * 1539
        self.assertEqual(bounded_text(value, 1539), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1538)

    def test_boundary_01540(self):
        value = "x" * 1540
        self.assertEqual(bounded_text(value, 1540), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1539)

    def test_boundary_01541(self):
        value = "x" * 1541
        self.assertEqual(bounded_text(value, 1541), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1540)

    def test_boundary_01542(self):
        value = "x" * 1542
        self.assertEqual(bounded_text(value, 1542), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1541)

    def test_boundary_01543(self):
        value = "x" * 1543
        self.assertEqual(bounded_text(value, 1543), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1542)

    def test_boundary_01544(self):
        value = "x" * 1544
        self.assertEqual(bounded_text(value, 1544), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1543)

    def test_boundary_01545(self):
        value = "x" * 1545
        self.assertEqual(bounded_text(value, 1545), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1544)

    def test_boundary_01546(self):
        value = "x" * 1546
        self.assertEqual(bounded_text(value, 1546), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1545)

    def test_boundary_01547(self):
        value = "x" * 1547
        self.assertEqual(bounded_text(value, 1547), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1546)

    def test_boundary_01548(self):
        value = "x" * 1548
        self.assertEqual(bounded_text(value, 1548), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1547)

    def test_boundary_01549(self):
        value = "x" * 1549
        self.assertEqual(bounded_text(value, 1549), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1548)

    def test_boundary_01550(self):
        value = "x" * 1550
        self.assertEqual(bounded_text(value, 1550), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1549)

    def test_boundary_01551(self):
        value = "x" * 1551
        self.assertEqual(bounded_text(value, 1551), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1550)

    def test_boundary_01552(self):
        value = "x" * 1552
        self.assertEqual(bounded_text(value, 1552), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1551)

    def test_boundary_01553(self):
        value = "x" * 1553
        self.assertEqual(bounded_text(value, 1553), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1552)

    def test_boundary_01554(self):
        value = "x" * 1554
        self.assertEqual(bounded_text(value, 1554), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1553)

    def test_boundary_01555(self):
        value = "x" * 1555
        self.assertEqual(bounded_text(value, 1555), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1554)

    def test_boundary_01556(self):
        value = "x" * 1556
        self.assertEqual(bounded_text(value, 1556), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1555)

    def test_boundary_01557(self):
        value = "x" * 1557
        self.assertEqual(bounded_text(value, 1557), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1556)

    def test_boundary_01558(self):
        value = "x" * 1558
        self.assertEqual(bounded_text(value, 1558), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1557)

    def test_boundary_01559(self):
        value = "x" * 1559
        self.assertEqual(bounded_text(value, 1559), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1558)

    def test_boundary_01560(self):
        value = "x" * 1560
        self.assertEqual(bounded_text(value, 1560), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1559)

    def test_boundary_01561(self):
        value = "x" * 1561
        self.assertEqual(bounded_text(value, 1561), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1560)

    def test_boundary_01562(self):
        value = "x" * 1562
        self.assertEqual(bounded_text(value, 1562), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1561)

    def test_boundary_01563(self):
        value = "x" * 1563
        self.assertEqual(bounded_text(value, 1563), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1562)

    def test_boundary_01564(self):
        value = "x" * 1564
        self.assertEqual(bounded_text(value, 1564), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1563)

    def test_boundary_01565(self):
        value = "x" * 1565
        self.assertEqual(bounded_text(value, 1565), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1564)

    def test_boundary_01566(self):
        value = "x" * 1566
        self.assertEqual(bounded_text(value, 1566), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1565)

    def test_boundary_01567(self):
        value = "x" * 1567
        self.assertEqual(bounded_text(value, 1567), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1566)

    def test_boundary_01568(self):
        value = "x" * 1568
        self.assertEqual(bounded_text(value, 1568), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1567)

    def test_boundary_01569(self):
        value = "x" * 1569
        self.assertEqual(bounded_text(value, 1569), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1568)

    def test_boundary_01570(self):
        value = "x" * 1570
        self.assertEqual(bounded_text(value, 1570), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1569)

    def test_boundary_01571(self):
        value = "x" * 1571
        self.assertEqual(bounded_text(value, 1571), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1570)

    def test_boundary_01572(self):
        value = "x" * 1572
        self.assertEqual(bounded_text(value, 1572), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1571)

    def test_boundary_01573(self):
        value = "x" * 1573
        self.assertEqual(bounded_text(value, 1573), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1572)

    def test_boundary_01574(self):
        value = "x" * 1574
        self.assertEqual(bounded_text(value, 1574), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1573)

    def test_boundary_01575(self):
        value = "x" * 1575
        self.assertEqual(bounded_text(value, 1575), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1574)

    def test_boundary_01576(self):
        value = "x" * 1576
        self.assertEqual(bounded_text(value, 1576), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1575)

    def test_boundary_01577(self):
        value = "x" * 1577
        self.assertEqual(bounded_text(value, 1577), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1576)

    def test_boundary_01578(self):
        value = "x" * 1578
        self.assertEqual(bounded_text(value, 1578), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1577)

    def test_boundary_01579(self):
        value = "x" * 1579
        self.assertEqual(bounded_text(value, 1579), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1578)

    def test_boundary_01580(self):
        value = "x" * 1580
        self.assertEqual(bounded_text(value, 1580), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1579)

    def test_boundary_01581(self):
        value = "x" * 1581
        self.assertEqual(bounded_text(value, 1581), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1580)

    def test_boundary_01582(self):
        value = "x" * 1582
        self.assertEqual(bounded_text(value, 1582), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1581)

    def test_boundary_01583(self):
        value = "x" * 1583
        self.assertEqual(bounded_text(value, 1583), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1582)

    def test_boundary_01584(self):
        value = "x" * 1584
        self.assertEqual(bounded_text(value, 1584), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1583)

    def test_boundary_01585(self):
        value = "x" * 1585
        self.assertEqual(bounded_text(value, 1585), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1584)

    def test_boundary_01586(self):
        value = "x" * 1586
        self.assertEqual(bounded_text(value, 1586), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1585)

    def test_boundary_01587(self):
        value = "x" * 1587
        self.assertEqual(bounded_text(value, 1587), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1586)

    def test_boundary_01588(self):
        value = "x" * 1588
        self.assertEqual(bounded_text(value, 1588), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1587)

    def test_boundary_01589(self):
        value = "x" * 1589
        self.assertEqual(bounded_text(value, 1589), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1588)

    def test_boundary_01590(self):
        value = "x" * 1590
        self.assertEqual(bounded_text(value, 1590), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1589)

    def test_boundary_01591(self):
        value = "x" * 1591
        self.assertEqual(bounded_text(value, 1591), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1590)

    def test_boundary_01592(self):
        value = "x" * 1592
        self.assertEqual(bounded_text(value, 1592), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1591)

    def test_boundary_01593(self):
        value = "x" * 1593
        self.assertEqual(bounded_text(value, 1593), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1592)

    def test_boundary_01594(self):
        value = "x" * 1594
        self.assertEqual(bounded_text(value, 1594), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1593)

    def test_boundary_01595(self):
        value = "x" * 1595
        self.assertEqual(bounded_text(value, 1595), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1594)

    def test_boundary_01596(self):
        value = "x" * 1596
        self.assertEqual(bounded_text(value, 1596), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1595)

    def test_boundary_01597(self):
        value = "x" * 1597
        self.assertEqual(bounded_text(value, 1597), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1596)

    def test_boundary_01598(self):
        value = "x" * 1598
        self.assertEqual(bounded_text(value, 1598), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1597)

    def test_boundary_01599(self):
        value = "x" * 1599
        self.assertEqual(bounded_text(value, 1599), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1598)

    def test_boundary_01600(self):
        value = "x" * 1600
        self.assertEqual(bounded_text(value, 1600), value)
        with self.assertRaises(ValueError):
            bounded_text(value, 1599)

