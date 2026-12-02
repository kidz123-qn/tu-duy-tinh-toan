# Bí kíp luyện rồng: bài 93–132 (sách: trang 41–61).
# Bài 93–100 thuộc Phần I, từ bài 101 bắt đầu Phần II (Điều kiện).
PROBLEMS = []

PROBLEMS += [
    dict(id="lr-093", num=93, part="I", topic="expr", level=2, mode="stdin",
         title="Phân số",
         statement=r'''
Cho số nguyên dương `x`. Hãy tìm ba số nguyên dương `a ≤ b ≤ c` sao cho

`1/x = 1/a + 1/b + 1/c`.

Có nhiều bộ số thỏa mãn; hãy chọn bộ có **tổng `a + b + c` nhỏ nhất**.

**Input:** một dòng chứa số nguyên `x` (1 ≤ x ≤ 10000).

**Output:** ba số `a b c` (a ≤ b ≤ c) cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Đọc x
# Tìm bộ a <= b <= c có tổng nhỏ nhất thỏa 1/x = 1/a + 1/b + 1/c rồi in ra
''',
         solution=r'''
x = int(input())
# (a + b + c) * (1/a + 1/b + 1/c) >= 9, mà 1/a + 1/b + 1/c = 1/x
# nên a + b + c >= 9x; dấu "=" chỉ xảy ra khi a = b = c = 3x
print(3 * x, 3 * x, 3 * x)
''',
         hints=["Thử với x = 5: bộ 10, 15, 30 thỏa mãn (1/10 + 1/15 + 1/30 = 1/5) nhưng tổng là 55; "
                "bộ 15, 15, 15 cũng thỏa mãn mà tổng chỉ là 45. Vậy cần tìm xem tổng nhỏ nhất có thể là bao nhiêu.",
                "Bất đẳng thức quen thuộc: với các số dương, (a + b + c)(1/a + 1/b + 1/c) ≥ 9. "
                "Thay 1/a + 1/b + 1/c = 1/x sẽ được a + b + c ≥ 9x.",
                "Dấu bằng xảy ra khi a = b = c, tức là mỗi số bằng 3x. Chỉ cần in 3x ba lần, không cần vòng lặp."],
         explain=r'''
Theo bất đẳng thức Cauchy–Schwarz, `(a + b + c)(1/a + 1/b + 1/c) ≥ 9`, nên mọi bộ thỏa mãn đều có tổng
ít nhất `9x`, và chỉ bộ `3x, 3x, 3x` đạt đúng `9x`. Vì vậy đáp án luôn là duy nhất.
**Ví dụ trong sách in `10 15 30`** (tức `2x, 3x, 6x`, xuất phát từ `1 = 1/2 + 1/3 + 1/6`): bộ này đúng là
thỏa phương trình nhưng tổng 55 lớn hơn 45, trái với yêu cầu "chọn bộ có tổng bé nhất" của chính đề,
nên ở đây ví dụ được sửa thành `15 15 15`. Có thể kiểm chứng bằng cách vét: cho `a` chạy từ `x + 1` đến
`3x`, `b` từ `a` trở đi, tính `c` và kiểm tra có nguyên không (chậm với x lớn, nhưng tốt để tự thử).
''',
         tests=[dict(stdin="5\n", stdout="15 15 15\n"),
                dict(stdin="1\n", stdout="3 3 3\n"),
                dict(stdin="2\n", stdout="6 6 6\n"),
                dict(stdin="7\n", stdout="21 21 21\n"),
                dict(stdin="123\n", stdout="369 369 369\n"),
                dict(stdin="10000\n", stdout="30000 30000 30000\n")]),

    dict(id="lr-094", num=94, part="I", topic="list", level=2, mode="stdin",
         title="Tam giác Pascal",
         statement=r'''
In ra tam giác Pascal gồm `n` dòng. Dòng thứ `i` (tính từ 1) có `i` số: số đầu và số cuối của mỗi dòng
bằng 1, mỗi số ở giữa bằng tổng của hai số đứng ngay phía trên nó ở dòng trước (số cùng vị trí và số
ở vị trí liền trước).

**Input:** một dòng chứa số nguyên dương `n` (1 ≤ n ≤ 10).

**Output:** `n` dòng của tam giác, các số trên một dòng cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Bắt đầu từ dòng [1]
# Lặp n lần: in dòng hiện tại, rồi tạo dòng kế tiếp từ dòng hiện tại
''',
         solution=r'''
n = int(input())
dong = [1]
for _ in range(n):
    print(*dong)
    # Dòng sau: 1, tổng từng cặp số kề nhau của dòng hiện tại, 1
    moi = [1]
    for j in range(1, len(dong)):
        moi.append(dong[j - 1] + dong[j])
    moi.append(1)
    dong = moi
''',
         hints=["Nhìn ví dụ: dòng `1 3 3 1` sinh ra dòng `1 4 6 4 1` vì 1+3 = 4, 3+3 = 6, 3+1 = 4, thêm số 1 ở hai đầu.",
                "Giữ dòng hiện tại trong một list. Mỗi vòng lặp: in list đó, rồi tạo list mới = [1] + tổng từng cặp kề nhau + [1].",
                "Dùng `print(*dong)` để in các số cách nhau một dấu cách. Cẩn thận dòng đầu tiên chỉ có một số 1 "
                "(không có cặp nào để cộng)."],
         explain=r'''
Mỗi dòng chỉ phụ thuộc vào dòng ngay trước, nên chỉ cần giữ một list và thay nó sau mỗi vòng lặp.
Với dòng `[1]`, vòng `for j in range(1, 1)` không chạy nên dòng mới là `[1, 1]`, đúng như mong đợi.
Cách khác: số thứ `j` của dòng `i` (đếm từ 0) là tổ hợp `C(i, j) = i! / (j! (i - j)!)`, có thể tính trực tiếp.
Lỗi hay gặp là in thừa dấu cách cuối dòng hoặc in list dạng `[1, 2, 1]` thay vì `1 2 1`.
''',
         tests=[dict(stdin="5\n", stdout="1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1\n"),
                dict(stdin="1\n", stdout="1\n"),
                dict(stdin="2\n", stdout="1\n1 1\n"),
                dict(stdin="7\n", stdout="1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1\n1 5 10 10 5 1\n1 6 15 20 15 6 1\n"),
                dict(stdin="10\n", stdout="1\n1 1\n1 2 1\n1 3 3 1\n1 4 6 4 1\n1 5 10 10 5 1\n1 6 15 20 15 6 1\n1 7 21 35 35 21 7 1\n1 8 28 56 70 56 28 8 1\n1 9 36 84 126 126 84 36 9 1\n")]),

    dict(id="lr-095", num=95, part="I", topic="loop", level=2, mode="stdin",
         title="Tổng liên tiếp",
         statement=r'''
Cho số nguyên dương `n`. Hãy viết `n` thành tổng của **ít nhất hai** số nguyên dương liên tiếp.
Dữ liệu đảm bảo luôn phân tích được. Nếu có nhiều cách, chọn cách có **nhiều số hạng nhất**
(cũng chính là cách có số hạng đầu tiên nhỏ nhất).

**Input:** một dòng chứa số nguyên `n` (1 ≤ n ≤ 1 000 000).

**Output:** các số hạng theo thứ tự từ bé đến lớn, cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Thử số số hạng k = 2, 3, ...: k số liên tiếp bắt đầu từ s có tổng k*s + k*(k-1)/2
# Giữ lại cách hợp lệ có k lớn nhất rồi in các số từ s đến s + k - 1
''',
         solution=r'''
n = int(input())
tot_nhat = None
k = 2
# k số liên tiếp nhỏ nhất là 1 + 2 + ... + k = k(k+1)/2, không được vượt quá n
while k * (k + 1) // 2 <= n:
    # k số bắt đầu từ s: k*s + k*(k-1)/2 = n
    phan_con = n - k * (k - 1) // 2
    if phan_con % k == 0:
        tot_nhat = (phan_con // k, k)   # k tăng dần nên cách sau luôn tốt hơn
    k += 1
s, k = tot_nhat
print(*range(s, s + k))
''',
         hints=["Với n = 10 chỉ có một cách: 1 + 2 + 3 + 4. Với n = 15 có ba cách (7+8, 4+5+6, 1+2+3+4+5); "
                "theo luật của đề phải chọn cách nhiều số hạng nhất là 1 2 3 4 5.",
                "Nếu dùng k số liên tiếp bắt đầu từ s thì tổng là k·s + k(k−1)/2. Vậy với mỗi k chỉ cần kiểm tra "
                "`n − k(k−1)/2` có chia hết cho k không; nếu có thì s là thương.",
                "Cho k chạy từ 2 trong khi k(k+1)/2 ≤ n (khi đó s ≥ 1) và nhớ lại cách hợp lệ cuối cùng (k lớn nhất). "
                "Số vòng lặp chỉ khoảng √(2n), rất nhanh. Tránh cách thử mọi số bắt đầu rồi cộng dồn: với n = 10^6 sẽ chậm."],
         explain=r'''
Tổng của `k` số liên tiếp bắt đầu từ `s` là `k·s + k(k−1)/2`, nên `s` nguyên dương khi và chỉ khi
`n − k(k−1)/2` chia hết cho `k` và không nhỏ hơn `k`; điều kiện vòng lặp `k(k+1)/2 ≤ n` bảo đảm điều thứ hai.
Vì `k` tăng dần, lần ghi nhận cuối cùng là cách có nhiều số hạng nhất. Đề gốc không nói rõ khi có nhiều cách
thì chọn cách nào, nên ở đây thêm luật "nhiều số hạng nhất" (khớp với ví dụ). Lũy thừa của 2 (1, 2, 4, 8, ...)
là những số không phân tích được, đề đã đảm bảo không cho các số này.
''',
         tests=[dict(stdin="10\n", stdout="1 2 3 4\n"),
                dict(stdin="15\n", stdout="1 2 3 4 5\n"),
                dict(stdin="9\n", stdout="2 3 4\n"),
                dict(stdin="3\n", stdout="1 2\n"),
                dict(stdin="1000\n", stdout="28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52\n"),
                dict(stdin="999999\n", stdout="29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119 120 121 122 123 124 125 126 127 128 129 130 131 132 133 134 135 136 137 138 139 140 141 142 143 144 145 146 147 148 149 150 151 152 153 154 155 156 157 158 159 160 161 162 163 164 165 166 167 168 169 170 171 172 173 174 175 176 177 178 179 180 181 182 183 184 185 186 187 188 189 190 191 192 193 194 195 196 197 198 199 200 201 202 203 204 205 206 207 208 209 210 211 212 213 214 215 216 217 218 219 220 221 222 223 224 225 226 227 228 229 230 231 232 233 234 235 236 237 238 239 240 241 242 243 244 245 246 247 248 249 250 251 252 253 254 255 256 257 258 259 260 261 262 263 264 265 266 267 268 269 270 271 272 273 274 275 276 277 278 279 280 281 282 283 284 285 286 287 288 289 290 291 292 293 294 295 296 297 298 299 300 301 302 303 304 305 306 307 308 309 310 311 312 313 314 315 316 317 318 319 320 321 322 323 324 325 326 327 328 329 330 331 332 333 334 335 336 337 338 339 340 341 342 343 344 345 346 347 348 349 350 351 352 353 354 355 356 357 358 359 360 361 362 363 364 365 366 367 368 369 370 371 372 373 374 375 376 377 378 379 380 381 382 383 384 385 386 387 388 389 390 391 392 393 394 395 396 397 398 399 400 401 402 403 404 405 406 407 408 409 410 411 412 413 414 415 416 417 418 419 420 421 422 423 424 425 426 427 428 429 430 431 432 433 434 435 436 437 438 439 440 441 442 443 444 445 446 447 448 449 450 451 452 453 454 455 456 457 458 459 460 461 462 463 464 465 466 467 468 469 470 471 472 473 474 475 476 477 478 479 480 481 482 483 484 485 486 487 488 489 490 491 492 493 494 495 496 497 498 499 500 501 502 503 504 505 506 507 508 509 510 511 512 513 514 515 516 517 518 519 520 521 522 523 524 525 526 527 528 529 530 531 532 533 534 535 536 537 538 539 540 541 542 543 544 545 546 547 548 549 550 551 552 553 554 555 556 557 558 559 560 561 562 563 564 565 566 567 568 569 570 571 572 573 574 575 576 577 578 579 580 581 582 583 584 585 586 587 588 589 590 591 592 593 594 595 596 597 598 599 600 601 602 603 604 605 606 607 608 609 610 611 612 613 614 615 616 617 618 619 620 621 622 623 624 625 626 627 628 629 630 631 632 633 634 635 636 637 638 639 640 641 642 643 644 645 646 647 648 649 650 651 652 653 654 655 656 657 658 659 660 661 662 663 664 665 666 667 668 669 670 671 672 673 674 675 676 677 678 679 680 681 682 683 684 685 686 687 688 689 690 691 692 693 694 695 696 697 698 699 700 701 702 703 704 705 706 707 708 709 710 711 712 713 714 715 716 717 718 719 720 721 722 723 724 725 726 727 728 729 730 731 732 733 734 735 736 737 738 739 740 741 742 743 744 745 746 747 748 749 750 751 752 753 754 755 756 757 758 759 760 761 762 763 764 765 766 767 768 769 770 771 772 773 774 775 776 777 778 779 780 781 782 783 784 785 786 787 788 789 790 791 792 793 794 795 796 797 798 799 800 801 802 803 804 805 806 807 808 809 810 811 812 813 814 815 816 817 818 819 820 821 822 823 824 825 826 827 828 829 830 831 832 833 834 835 836 837 838 839 840 841 842 843 844 845 846 847 848 849 850 851 852 853 854 855 856 857 858 859 860 861 862 863 864 865 866 867 868 869 870 871 872 873 874 875 876 877 878 879 880 881 882 883 884 885 886 887 888 889 890 891 892 893 894 895 896 897 898 899 900 901 902 903 904 905 906 907 908 909 910 911 912 913 914 915 916 917 918 919 920 921 922 923 924 925 926 927 928 929 930 931 932 933 934 935 936 937 938 939 940 941 942 943 944 945 946 947 948 949 950 951 952 953 954 955 956 957 958 959 960 961 962 963 964 965 966 967 968 969 970 971 972 973 974 975 976 977 978 979 980 981 982 983 984 985 986 987 988 989 990 991 992 993 994 995 996 997 998 999 1000 1001 1002 1003 1004 1005 1006 1007 1008 1009 1010 1011 1012 1013 1014 1015 1016 1017 1018 1019 1020 1021 1022 1023 1024 1025 1026 1027 1028 1029 1030 1031 1032 1033 1034 1035 1036 1037 1038 1039 1040 1041 1042 1043 1044 1045 1046 1047 1048 1049 1050 1051 1052 1053 1054 1055 1056 1057 1058 1059 1060 1061 1062 1063 1064 1065 1066 1067 1068 1069 1070 1071 1072 1073 1074 1075 1076 1077 1078 1079 1080 1081 1082 1083 1084 1085 1086 1087 1088 1089 1090 1091 1092 1093 1094 1095 1096 1097 1098 1099 1100 1101 1102 1103 1104 1105 1106 1107 1108 1109 1110 1111 1112 1113 1114 1115 1116 1117 1118 1119 1120 1121 1122 1123 1124 1125 1126 1127 1128 1129 1130 1131 1132 1133 1134 1135 1136 1137 1138 1139 1140 1141 1142 1143 1144 1145 1146 1147 1148 1149 1150 1151 1152 1153 1154 1155 1156 1157 1158 1159 1160 1161 1162 1163 1164 1165 1166 1167 1168 1169 1170 1171 1172 1173 1174 1175 1176 1177 1178 1179 1180 1181 1182 1183 1184 1185 1186 1187 1188 1189 1190 1191 1192 1193 1194 1195 1196 1197 1198 1199 1200 1201 1202 1203 1204 1205 1206 1207 1208 1209 1210 1211 1212 1213 1214 1215 1216 1217 1218 1219 1220 1221 1222 1223 1224 1225 1226 1227 1228 1229 1230 1231 1232 1233 1234 1235 1236 1237 1238 1239 1240 1241 1242 1243 1244 1245 1246 1247 1248 1249 1250 1251 1252 1253 1254 1255 1256 1257 1258 1259 1260 1261 1262 1263 1264 1265 1266 1267 1268 1269 1270 1271 1272 1273 1274 1275 1276 1277 1278 1279 1280 1281 1282 1283 1284 1285 1286 1287 1288 1289 1290 1291 1292 1293 1294 1295 1296 1297 1298 1299 1300 1301 1302 1303 1304 1305 1306 1307 1308 1309 1310 1311 1312 1313 1314 1315 1316 1317 1318 1319 1320 1321 1322 1323 1324 1325 1326 1327 1328 1329 1330 1331 1332 1333 1334 1335 1336 1337 1338 1339 1340 1341 1342 1343 1344 1345 1346 1347 1348 1349 1350 1351 1352 1353 1354 1355 1356 1357 1358 1359 1360 1361 1362 1363 1364 1365 1366 1367 1368 1369 1370 1371 1372 1373 1374 1375 1376 1377 1378 1379 1380 1381 1382 1383 1384 1385 1386 1387 1388 1389 1390 1391 1392 1393 1394 1395 1396 1397 1398 1399 1400 1401 1402 1403 1404 1405 1406 1407 1408 1409 1410 1411 1412 1413 1414\n"),
                dict(stdin="1000000\n", stdout="1243 1244 1245 1246 1247 1248 1249 1250 1251 1252 1253 1254 1255 1256 1257 1258 1259 1260 1261 1262 1263 1264 1265 1266 1267 1268 1269 1270 1271 1272 1273 1274 1275 1276 1277 1278 1279 1280 1281 1282 1283 1284 1285 1286 1287 1288 1289 1290 1291 1292 1293 1294 1295 1296 1297 1298 1299 1300 1301 1302 1303 1304 1305 1306 1307 1308 1309 1310 1311 1312 1313 1314 1315 1316 1317 1318 1319 1320 1321 1322 1323 1324 1325 1326 1327 1328 1329 1330 1331 1332 1333 1334 1335 1336 1337 1338 1339 1340 1341 1342 1343 1344 1345 1346 1347 1348 1349 1350 1351 1352 1353 1354 1355 1356 1357 1358 1359 1360 1361 1362 1363 1364 1365 1366 1367 1368 1369 1370 1371 1372 1373 1374 1375 1376 1377 1378 1379 1380 1381 1382 1383 1384 1385 1386 1387 1388 1389 1390 1391 1392 1393 1394 1395 1396 1397 1398 1399 1400 1401 1402 1403 1404 1405 1406 1407 1408 1409 1410 1411 1412 1413 1414 1415 1416 1417 1418 1419 1420 1421 1422 1423 1424 1425 1426 1427 1428 1429 1430 1431 1432 1433 1434 1435 1436 1437 1438 1439 1440 1441 1442 1443 1444 1445 1446 1447 1448 1449 1450 1451 1452 1453 1454 1455 1456 1457 1458 1459 1460 1461 1462 1463 1464 1465 1466 1467 1468 1469 1470 1471 1472 1473 1474 1475 1476 1477 1478 1479 1480 1481 1482 1483 1484 1485 1486 1487 1488 1489 1490 1491 1492 1493 1494 1495 1496 1497 1498 1499 1500 1501 1502 1503 1504 1505 1506 1507 1508 1509 1510 1511 1512 1513 1514 1515 1516 1517 1518 1519 1520 1521 1522 1523 1524 1525 1526 1527 1528 1529 1530 1531 1532 1533 1534 1535 1536 1537 1538 1539 1540 1541 1542 1543 1544 1545 1546 1547 1548 1549 1550 1551 1552 1553 1554 1555 1556 1557 1558 1559 1560 1561 1562 1563 1564 1565 1566 1567 1568 1569 1570 1571 1572 1573 1574 1575 1576 1577 1578 1579 1580 1581 1582 1583 1584 1585 1586 1587 1588 1589 1590 1591 1592 1593 1594 1595 1596 1597 1598 1599 1600 1601 1602 1603 1604 1605 1606 1607 1608 1609 1610 1611 1612 1613 1614 1615 1616 1617 1618 1619 1620 1621 1622 1623 1624 1625 1626 1627 1628 1629 1630 1631 1632 1633 1634 1635 1636 1637 1638 1639 1640 1641 1642 1643 1644 1645 1646 1647 1648 1649 1650 1651 1652 1653 1654 1655 1656 1657 1658 1659 1660 1661 1662 1663 1664 1665 1666 1667 1668 1669 1670 1671 1672 1673 1674 1675 1676 1677 1678 1679 1680 1681 1682 1683 1684 1685 1686 1687 1688 1689 1690 1691 1692 1693 1694 1695 1696 1697 1698 1699 1700 1701 1702 1703 1704 1705 1706 1707 1708 1709 1710 1711 1712 1713 1714 1715 1716 1717 1718 1719 1720 1721 1722 1723 1724 1725 1726 1727 1728 1729 1730 1731 1732 1733 1734 1735 1736 1737 1738 1739 1740 1741 1742 1743 1744 1745 1746 1747 1748 1749 1750 1751 1752 1753 1754 1755 1756 1757 1758 1759 1760 1761 1762 1763 1764 1765 1766 1767 1768 1769 1770 1771 1772 1773 1774 1775 1776 1777 1778 1779 1780 1781 1782 1783 1784 1785 1786 1787 1788 1789 1790 1791 1792 1793 1794 1795 1796 1797 1798 1799 1800 1801 1802 1803 1804 1805 1806 1807 1808 1809 1810 1811 1812 1813 1814 1815 1816 1817 1818 1819 1820 1821 1822 1823 1824 1825 1826 1827 1828 1829 1830 1831 1832 1833 1834 1835 1836 1837 1838 1839 1840 1841 1842 1843 1844 1845 1846 1847 1848 1849 1850 1851 1852 1853 1854 1855 1856 1857 1858 1859 1860 1861 1862 1863 1864 1865 1866 1867 1868 1869 1870 1871 1872 1873 1874 1875 1876 1877 1878 1879 1880 1881 1882\n"),
                dict(stdin="999983\n", stdout="499991 499992\n")]),

    dict(id="lr-096", num=96, part="I", topic="list", level=2, mode="stdin",
         title="Phần tử yên ngựa",
         statement=r'''
Cho ma trận `A` gồm `n` hàng, `m` cột. Phần tử `A[i][j]` được gọi là **phần tử yên ngựa** nếu nó là phần tử
nhỏ nhất của hàng chứa nó, đồng thời là phần tử lớn nhất của cột chứa nó (so sánh không ngặt: các phần tử
bằng nhau vẫn được tính). Hãy đếm số phần tử yên ngựa.

**Input:** dòng đầu chứa hai số nguyên dương `n`, `m` (1 ≤ n, m ≤ 20). `n` dòng tiếp theo, mỗi dòng gồm
`m` số nguyên trong đoạn [−1000, 1000].

**Output:** một số nguyên là số phần tử yên ngựa.
''',
         samples=1,
         starter=r'''
# Đọc ma trận thành list các hàng
# Với mỗi ô: so với min của hàng và max của cột, đếm các ô thỏa cả hai
''',
         solution=r'''
n, m = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]
dem = 0
for i in range(n):
    for j in range(m):
        cot = [a[k][j] for k in range(n)]
        if a[i][j] == min(a[i]) and a[i][j] == max(cot):
            dem += 1
print(dem)
''',
         hints=["Trong ví dụ, hàng cuối `5 8 5 7` có giá trị nhỏ nhất 5 ở cột 1 và cột 3; cả hai cột này đều có "
                "giá trị lớn nhất là 5, nên có 2 phần tử yên ngựa.",
                "Duyệt từng ô (i, j): ô là yên ngựa khi `A[i][j] == min(hàng i)` và `A[i][j] == max(cột j)`.",
                "Hàng i chính là `a[i]`; cột j phải tự gom: `[a[k][j] for k in range(n)]`. "
                "Đừng dừng ở phần tử nhỏ nhất đầu tiên của hàng: hàng có thể có nhiều giá trị nhỏ nhất bằng nhau."],
         explain=r'''
Lời giải kiểm tra trực tiếp định nghĩa cho từng ô nên đếm đúng cả khi có nhiều phần tử bằng nhau
(ví dụ ma trận toàn số giống nhau thì mọi ô đều là yên ngựa). Với n, m ≤ 20, việc tính lại min/max cho
mỗi ô vẫn rất nhanh; nếu muốn tối ưu, có thể tính trước min của mỗi hàng và max của mỗi cột rồi mới duyệt.
Lỗi hay gặp: chỉ lấy vị trí đầu tiên của min trong hàng (`a[i].index(...)`) nên bỏ sót các vị trí khác.
''',
         tests=[dict(stdin="3 4\n4 4 4 5\n5 6 4 8\n5 8 5 7\n", stdout="2\n"),
                dict(stdin="1 1\n-7\n", stdout="1\n"),
                dict(stdin="2 3\n5 5 5\n5 5 5\n", stdout="6\n"),
                dict(stdin="2 2\n1 2\n2 1\n", stdout="0\n"),
                dict(stdin="3 3\n3 1 2\n4 5 6\n1 0 7\n", stdout="1\n"),
                dict(stdin="3 2\n-5 -9\n-1 -3\n-8 -2\n", stdout="0\n"),
                dict(stdin="1 4\n9 3 3 8\n", stdout="2\n")]),

    dict(id="lr-097", num=97, part="I", topic="algo", level=3, mode="stdin",
         title="Gạch số #1",
         statement=r'''
Cho xâu `S` chỉ gồm các chữ số. Hãy gạch đi đúng `k` chữ số (các chữ số còn lại giữ nguyên thứ tự) sao cho
số tạo thành **lớn nhất**.

**Input:** dòng 1 chứa số nguyên `k` (0 ≤ k < độ dài của S). Dòng 2 chứa xâu `S` gồm các chữ số,
độ dài không quá 100.

**Output:** xâu còn lại sau khi gạch (in nguyên các chữ số còn lại, kể cả chữ số 0 ở đầu nếu có).
''',
         samples=1,
         starter=r'''
# Lặp k lần: mỗi lần gạch một chữ số sao cho số còn lại lớn nhất có thể
# Gợi ý: chữ số nào đứng trước một chữ số lớn hơn nó thì nên bị gạch
''',
         solution=r'''
k = int(input())
s = input().strip()
for _ in range(k):
    # Tìm chữ số đầu tiên nhỏ hơn chữ số ngay sau nó; nếu không có, chọn chữ số cuối
    i = 0
    while i < len(s) - 1 and s[i] >= s[i + 1]:
        i += 1
    s = s[:i] + s[i + 1:]
print(s)
''',
         hints=["Với `23571113`, k = 3: muốn chữ số đầu tiên lớn nhất có thể. Gạch 2, 3, 5 thì chữ số 7 lên đầu, "
                "được `71113`.",
                "Gạch từng chữ số một. Mỗi lần, chữ số nên gạch là chữ số **đầu tiên nhỏ hơn chữ số đứng ngay sau nó**: "
                "gạch nó làm một chữ số lớn hơn tiến lên vị trí cao hơn. Nếu dãy không tăng ở đâu cả (ví dụ 9 8 7), gạch chữ số cuối.",
                "Xâu không sửa tại chỗ được, nên tạo xâu mới `s[:i] + s[i+1:]`. So sánh hai chữ số dạng ký tự "
                "(`'3' < '5'`) cho kết quả giống so sánh số."],
         explain=r'''
Đây là chiến lược tham lam: các số cùng độ dài so sánh theo chữ số đầu tiên khác nhau, nên phải làm cho
các chữ số ở đầu càng lớn càng tốt. Nếu `s[i] < s[i+1]` với `i` nhỏ nhất, gạch `s[i]` làm chữ số ở vị trí `i`
tăng lên trong khi các chữ số phía trước giữ nguyên, và không cách gạch một chữ số nào tốt hơn.
Khi dãy không tăng ở đâu cả, gạch chữ số cuối là tốt nhất. Mỗi bước tốn O(|S|), tổng cộng O(k·|S|),
rất nhỏ với |S| ≤ 100. Cách khác: dùng ngăn xếp, duyệt từng chữ số và bỏ các chữ số nhỏ hơn ở đỉnh ngăn xếp
khi còn quyền gạch.
''',
         tests=[dict(stdin="3\n23571113\n", stdout="71113\n"),
                dict(stdin="2\n9876\n", stdout="98\n"),
                dict(stdin="2\n41532\n", stdout="532\n"),
                dict(stdin="9\n1234567890\n", stdout="9\n"),
                dict(stdin="1\n100\n", stdout="10\n"),
                dict(stdin="1\n0012\n", stdout="012\n"),
                dict(stdin="0\n5021\n", stdout="5021\n"),
                dict(stdin="2\n1111\n", stdout="11\n")]),

    dict(id="lr-098", num=98, part="I", topic="algo", level=3, mode="stdin",
         title="Gạch số #2",
         statement=r'''
Cho xâu `S` chỉ gồm các chữ số. Hãy gạch đi đúng `k` chữ số (các chữ số còn lại giữ nguyên thứ tự) sao cho
số tạo thành **nhỏ nhất**.

**Input:** dòng 1 chứa số nguyên `k` (0 ≤ k < độ dài của S). Dòng 2 chứa xâu `S` gồm các chữ số,
độ dài không quá 100.

**Output:** xâu còn lại sau khi gạch. In nguyên các chữ số còn lại, **kể cả các chữ số 0 ở đầu**
(ví dụ còn lại `0200` thì in `0200`).
''',
         samples=1,
         starter=r'''
# Lặp k lần: mỗi lần gạch một chữ số sao cho số còn lại nhỏ nhất có thể
# Gợi ý: chữ số nào đứng trước một chữ số nhỏ hơn nó thì nên bị gạch
''',
         solution=r'''
k = int(input())
s = input().strip()
for _ in range(k):
    # Tìm chữ số đầu tiên lớn hơn chữ số ngay sau nó; nếu không có, chọn chữ số cuối
    i = 0
    while i < len(s) - 1 and s[i] <= s[i + 1]:
        i += 1
    s = s[:i] + s[i + 1:]
print(s)
''',
         hints=["Với `23571113`, k = 3: giữ 2 ở đầu (không thể nhỏ hơn mà vẫn giữ đủ chữ số), rồi gạch 3, 5, 7 "
                "để các chữ số 1 tiến lên: `21113`.",
                "Ngược với bài Gạch số #1: mỗi lần gạch chữ số **đầu tiên lớn hơn chữ số đứng ngay sau nó**; "
                "nếu dãy không giảm ở đâu cả thì gạch chữ số cuối.",
                "Lặp đúng k lần, mỗi lần dựng xâu mới `s[:i] + s[i+1:]`. Không xóa các chữ số 0 ở đầu: đề yêu cầu in "
                "nguyên xâu còn lại."],
         explain=r'''
Hai số cùng độ dài so sánh theo chữ số đầu tiên khác nhau, nên cần các chữ số đầu càng nhỏ càng tốt.
Gạch chữ số đầu tiên có `s[i] > s[i+1]` làm vị trí `i` nhỏ đi mà phần phía trước không đổi, đó là bước tốt
nhất; nếu dãy không giảm, gạch chữ số cuối. Vì kết quả luôn có đúng `|S| − k` chữ số, so sánh xâu và so sánh
số là như nhau, nên giữ nguyên chữ số 0 ở đầu không làm sai thứ tự. Đề gốc không nói rõ về chữ số 0 ở đầu;
ở đây quy ước in nguyên xâu để đáp án duy nhất.
''',
         tests=[dict(stdin="3\n23571113\n", stdout="21113\n"),
                dict(stdin="1\n10200\n", stdout="0200\n"),
                dict(stdin="2\n4321\n", stdout="21\n"),
                dict(stdin="2\n1234\n", stdout="12\n"),
                dict(stdin="1\n90\n", stdout="0\n"),
                dict(stdin="3\n1432219\n", stdout="1219\n"),
                dict(stdin="0\n987\n", stdout="987\n")]),

    dict(id="lr-099", num=99, part="I", topic="list", level=3, mode="stdin",
         title="Sắp xếp xoắn ốc",
         statement=r'''
Cho mảng hai chiều `A` gồm `n` hàng, `m` cột. Hãy sắp xếp lại các phần tử của `A` **tăng dần theo đường
xoắn ốc chiều kim đồng hồ**: bắt đầu từ ô góc trên bên trái, đi hết hàng trên cùng sang phải, xuống hết cột
bên phải, sang trái hết hàng dưới cùng, lên cột bên trái, rồi tiếp tục như vậy với các vòng bên trong.

**Input:** dòng đầu chứa `n`, `m` (1 ≤ n, m ≤ 20). `n` dòng tiếp theo, mỗi dòng `m` số nguyên trong đoạn
[−1000, 1000].

**Output:** mảng sau khi sắp xếp: `n` dòng, mỗi dòng `m` số cách nhau một dấu cách.
''',
         samples=1,
         starter=r'''
# Gom mọi phần tử vào một list rồi sắp xếp tăng dần
# Đi theo đường xoắn ốc (giữ 4 biên trên, dưới, trái, phải) và đặt lần lượt từng số vào mảng mới
''',
         solution=r'''
n, m = map(int, input().split())
so = []
for _ in range(n):
    so += list(map(int, input().split()))
so.sort()

b = [[0] * m for _ in range(n)]
tren, duoi, trai, phai = 0, n - 1, 0, m - 1
k = 0
while tren <= duoi and trai <= phai:
    for j in range(trai, phai + 1):          # hàng trên: trái -> phải
        b[tren][j] = so[k]
        k += 1
    tren += 1
    for i in range(tren, duoi + 1):          # cột phải: trên -> dưới
        b[i][phai] = so[k]
        k += 1
    phai -= 1
    if tren <= duoi:
        for j in range(phai, trai - 1, -1):  # hàng dưới: phải -> trái
            b[duoi][j] = so[k]
            k += 1
        duoi -= 1
    if trai <= phai:
        for i in range(duoi, tren - 1, -1):  # cột trái: dưới -> trên
            b[i][trai] = so[k]
            k += 1
        trai += 1

for hang in b:
    print(*hang)
''',
         hints=["Trong ví dụ, sau khi sắp xếp các số là 1 2 3 4 5 6 7 9 10 11 13 20 ...; hàng đầu nhận 1 2 3 4, "
                "cột phải nhận tiếp 5 6 7, hàng cuối (đi ngược) nhận 9 10 11, cột trái (đi lên) nhận 13 20, rồi tới vòng trong.",
                "Bài tách làm hai việc độc lập: (1) lấy mọi số ra một list và `sort()`; (2) duyệt các ô theo thứ tự "
                "xoắn ốc và gán lần lượt từng số.",
                "Để đi xoắn ốc, giữ 4 biên `tren, duoi, trai, phai`; đi hết một cạnh thì thu biên đó lại. "
                "Bẫy: với mảng chỉ một hàng hoặc một cột, phải kiểm tra `tren <= duoi` và `trai <= phai` trước khi đi "
                "cạnh dưới và cạnh trái, nếu không sẽ ghi đè các ô đã điền."],
         explain=r'''
Thứ tự các ô trên đường xoắn ốc không phụ thuộc giá trị, nên chỉ cần sắp xếp các số một lần rồi rải theo thứ
tự đó. Bốn biên co dần bảo đảm mỗi ô được đi qua đúng một lần; hai câu lệnh `if` ngăn việc đi lại một hàng
hoặc một cột đã điền khi vòng trong chỉ còn một hàng hay một cột (ví dụ mảng 3×4 hay 1×5).
Cách khác là dùng hướng đi (phải, xuống, trái, lên) và đổi hướng khi gặp biên hoặc ô đã điền.
''',
         tests=[dict(stdin="4 4\n4 5 7 1\n21 32 10 6\n3 2 9 11\n13 20 34 67\n",
                     stdout="1 2 3 4\n20 21 32 5\n13 67 34 6\n11 10 9 7\n"),
                dict(stdin="1 1\n-5\n", stdout="-5\n"),
                dict(stdin="1 5\n5 4 3 2 1\n", stdout="1 2 3 4 5\n"),
                dict(stdin="5 1\n9\n-1\n3\n0\n2\n", stdout="-1\n0\n2\n3\n9\n"),
                dict(stdin="3 4\n12 11 10 9\n8 7 6 5\n4 3 2 1\n", stdout="1 2 3 4\n10 11 12 5\n9 8 7 6\n"),
                dict(stdin="3 3\n0 -1000 1000\n5 5 -3\n7 2 2\n", stdout="-1000 -3 0\n7 1000 2\n5 5 2\n"),
                dict(stdin="2 2\n4 3\n2 1\n", stdout="1 2\n4 3\n")]),

    dict(id="lr-100", num=100, part="I", topic="list", level=2, mode="stdin",
         title="Chia mảng tỉ lệ 1:k",
         statement=r'''
Cho dãy `A` gồm `n` số nguyên dương và số `k`. Hãy cắt dãy tại một vị trí thành hai đoạn liên tiếp, khác
rỗng: đoạn trước gồm `p` phần tử đầu, đoạn sau gồm `n − p` phần tử còn lại, sao cho **tổng của một đoạn
gấp `k` lần tổng của đoạn kia** (đoạn nào gấp cũng được). Nếu có nhiều vị trí cắt thỏa mãn, chọn vị trí có
`p` nhỏ nhất.

**Input:** dòng đầu chứa `n`, `k` (2 ≤ n ≤ 1000, 1 ≤ k ≤ 100). Dòng tiếp theo chứa `n` số nguyên dương
`a_i` (1 ≤ a_i ≤ 1 000 000).

**Output:** hai số `p` và `n − p` (số phần tử của đoạn trước và đoạn sau) cách nhau một dấu cách.
Nếu không chia được, in `NO`.
''',
         samples=2,
         starter=r'''
# Tính tổng cả dãy; cho p chạy từ 1 đến n - 1 và cộng dồn tổng đoạn trước
# Kiểm tra truoc == k * sau hoặc sau == k * truoc
''',
         solution=r'''
n, k = map(int, input().split())
a = list(map(int, input().split()))
tong = sum(a)
truoc = 0
tim_thay = False
for p in range(1, n):
    truoc += a[p - 1]          # tổng p phần tử đầu
    sau = tong - truoc
    if truoc == k * sau or sau == k * truoc:
        print(p, n - p)
        tim_thay = True
        break
if not tim_thay:
    print("NO")
''',
         hints=["Ví dụ 1: tổng cả dãy là 20. Cắt sau 2 phần tử được 5 và 15, mà 15 = 3·5, nên in `2 6`. "
                "Ví dụ 2: tổng là 21, không thể chia thành hai phần tỉ lệ 1:3 (21 không chia hết cho 4) nên in `NO`.",
                "Thử mọi vị trí cắt p = 1, 2, ..., n − 1. Tổng đoạn trước cộng dồn dần, tổng đoạn sau = tổng cả dãy − tổng đoạn trước.",
                "Kiểm tra cả hai chiều `truoc == k * sau` và `sau == k * truoc`, dừng ở vị trí đầu tiên tìm được. "
                "Dùng phép nhân thay cho phép chia để không phải lo chuyện chia không hết."],
         explain=r'''
Cộng dồn giúp mỗi vị trí cắt chỉ tốn O(1), cả bài O(n). So sánh bằng phép nhân (`truoc == k * sau`) chính xác
tuyệt đối với số nguyên, tránh được lỗi làm tròn của phép chia thực. Đề gốc nói "một phần gấp k lần phần còn
lại" mà không nói phần nào, và khi k > 1 có thể có hai vị trí cắt hợp lệ (ví dụ `1 1 1 1` với k = 3 cắt được
thành 1:3 hoặc 3:1), nên ở đây thêm luật chọn `p` nhỏ nhất để đáp án duy nhất.
''',
         tests=[dict(stdin="8 3\n2 3 1 2 3 3 4 2\n", stdout="2 6\n"),
                dict(stdin="8 3\n2 3 1 2 3 3 4 3\n", stdout="NO\n"),
                dict(stdin="4 3\n1 1 1 1\n", stdout="1 3\n"),
                dict(stdin="3 1\n1 2 3\n", stdout="2 1\n"),
                dict(stdin="2 1\n5 5\n", stdout="1 1\n"),
                dict(stdin="3 3\n6 1 1\n", stdout="1 2\n"),
                dict(stdin="2 2\n1 1\n", stdout="NO\n"),
                dict(stdin="5 100\n1000000 1000000 1000000 1000000 40000\n", stdout="4 1\n")]),
]

PROBLEMS += [
    dict(id="lr-101", num=101, part="II", topic="while", level=1, mode="stdin",
         title="Tổng dãy",
         statement=r'''
Cho số nguyên `x`. Hỏi `x` có bằng tổng `1 + 2 + ... + m` của các số tự nhiên liên tiếp bắt đầu từ 1
(với một số nguyên dương `m` nào đó) hay không.

**Input:** một dòng chứa số nguyên `x` (x ≤ 10 000 000; `x` có thể bằng 0 hoặc âm).

**Output:** `YES` nếu `x` là tổng như vậy, ngược lại in `NO`.
''',
         samples=1,
         starter=r'''
# Cộng dồn 1 + 2 + 3 + ... cho tới khi tổng không còn nhỏ hơn x
# So sánh tổng cuối cùng với x (nhớ trường hợp x <= 0)
''',
         solution=r'''
x = int(input())
tong = 0
m = 0
while tong < x:
    m += 1
    tong += m
# x <= 0 thì vòng lặp không chạy, tong = 0, và không có m dương nào thỏa
if x > 0 and tong == x:
    print("YES")
else:
    print("NO")
''',
         hints=["Các tổng có thể có là 1, 3, 6, 10, 15, ... (số tam giác). Ví dụ x = 3 = 1 + 2 nên in YES; x = 4 thì không.",
                "Cộng dồn 1, 2, 3, ... vào một biến tổng trong khi tổng còn nhỏ hơn x. Khi dừng, tổng ≥ x; "
                "x là số tam giác khi và chỉ khi tổng đúng bằng x.",
                "Vòng lặp chỉ chạy khoảng √(2x) ≈ 4500 lần với x = 10^7. Đừng quên x ≤ 0: khi đó phải in NO "
                "(tổng của ít nhất một số dương luôn dương)."],
         explain=r'''
Tổng `1 + 2 + ... + m` tăng ngặt theo `m`, nên vòng `while` dừng ở `m` nhỏ nhất có tổng ≥ x; nếu tổng này
khác x thì không `m` nào cho đúng x. Điều kiện `x > 0` xử lý trường hợp x bằng 0 hoặc âm (đề cho x ≤ 10^7
nên có thể nhận giá trị âm). Cách dùng công thức: x là số tam giác khi `8x + 1` là số chính phương,
kiểm tra bằng `math.isqrt(8 * x + 1) ** 2 == 8 * x + 1` (với x > 0).
''',
         tests=[dict(stdin="3\n", stdout="YES\n"),
                dict(stdin="1\n", stdout="YES\n"),
                dict(stdin="2\n", stdout="NO\n"),
                dict(stdin="0\n", stdout="NO\n"),
                dict(stdin="-6\n", stdout="NO\n"),
                dict(stdin="9997156\n", stdout="YES\n"),
                dict(stdin="10000000\n", stdout="NO\n")]),

    dict(id="lr-102", num=102, part="II", topic="cond", level=1, mode="stdin",
         title="Kẻ về nhì vĩ đại",
         statement=r'''
Cho 4 số nguyên `a, b, c, d`. Hãy tìm **số nhỏ thứ nhì**: sắp xếp 4 số tăng dần và lấy số đứng ở vị trí
thứ hai (các số bằng nhau vẫn tính riêng, ví dụ với `1 1 2 3` thì đáp án là 1).

**Input:** một dòng chứa 4 số nguyên `a, b, c, d` (−10^9 ≤ a, b, c, d ≤ 10^9).

**Output:** số nhỏ thứ nhì.
''',
         samples=2,
         starter=r'''
# Đọc 4 số
# Sắp xếp tăng dần (hoặc so sánh từng cặp) rồi lấy số thứ hai
''',
         solution=r'''
a, b, c, d = map(int, input().split())
ds = sorted([a, b, c, d])
print(ds[1])
''',
         hints=["Với `1923 1243 1231 9999`, sắp xếp tăng dần được 1231, 1243, 1923, 9999; số thứ hai là 1243.",
                "Cách gọn nhất: đưa 4 số vào list, `sorted(...)` rồi lấy phần tử chỉ số 1.",
                "Nếu muốn chỉ dùng so sánh: chia thành hai cặp (a, b) và (c, d). Số nhỏ thứ nhì là "
                "`min(max(nho1, nho2), min(lon1, lon2))` với `nho`, `lon` là số nhỏ, số lớn của mỗi cặp."],
         explain=r'''
Sau khi sắp xếp, phần tử chỉ số 1 chính là định nghĩa của số nhỏ thứ nhì, kể cả khi có các số bằng nhau.
Cách chỉ dùng `min`/`max`: số nhỏ nhất là `min(nho1, nho2)`; giả sử nó thuộc cặp thứ nhất, thì số nhỏ thứ nhì
chỉ có thể là số lớn của cặp đó hoặc số nhỏ của cặp kia, nên bằng `min(lon1, nho2)`; công thức
`min(max(nho1, nho2), min(lon1, lon2))` gộp cả hai trường hợp. Lỗi hay gặp: tìm số nhỏ thứ nhì "khác số nhỏ nhất"
(sẽ sai với `1 1 2 3`), hoặc khởi tạo biến nhỏ nhất bằng 0 làm sai khi mọi số đều dương hay đều âm.
''',
         tests=[dict(stdin="1 2 3 4\n", stdout="2\n"),
                dict(stdin="1923 1243 1231 9999\n", stdout="1243\n"),
                dict(stdin="5 5 5 5\n", stdout="5\n"),
                dict(stdin="1 1 2 3\n", stdout="1\n"),
                dict(stdin="-1000000000 1000000000 0 -5\n", stdout="-5\n"),
                dict(stdin="4 3 2 1\n", stdout="2\n"),
                dict(stdin="7 -2 -2 9\n", stdout="-2\n")]),

    dict(id="lr-103", num=103, part="II", topic="cond", level=2, mode="stdin",
         title="HPT2",
         statement=r'''
*(Tác giả: Đỗ Thái Đôn)* Giải hệ phương trình bậc nhất hai ẩn:

```
a1·x + b1·y = c1
a2·x + b2·y = c2
```

**Input:** dòng 1 chứa `a1 b1 c1`, dòng 2 chứa `a2 b2 c2` (các số nguyên, −10000 ≤ … ≤ 100000).

**Output:**
- Nếu hệ có nghiệm duy nhất: in `x y`, mỗi số làm tròn đến **1 chữ số thập phân**, cách nhau một dấu cách.
  Nếu một giá trị làm tròn thành 0 thì in `0.0` (không in `-0.0`).
- Nếu hệ vô nghiệm: in `0`.
- Nếu hệ vô số nghiệm: in `Inf`.
''',
         samples=1,
         starter=r'''
# Tính các định thức D, Dx, Dy (quy tắc Cramer)
# D khác 0: nghiệm duy nhất; D = 0: phân biệt vô nghiệm / vô số nghiệm
''',
         solution=r'''
a1, b1, c1 = map(int, input().split())
a2, b2, c2 = map(int, input().split())
d = a1 * b2 - a2 * b1
dx = c1 * b2 - c2 * b1
dy = a1 * c2 - a2 * c1


def dep(v):
    s = f"{v:.1f}"
    return "0.0" if s == "-0.0" else s


if d != 0:
    print(dep(dx / d), dep(dy / d))
elif dx != 0 or dy != 0:
    print(0)
elif a1 == 0 and b1 == 0 and a2 == 0 and b2 == 0 and (c1 != 0 or c2 != 0):
    print(0)        # có phương trình dạng 0x + 0y = c với c khác 0
else:
    print("Inf")
''',
         hints=["Ví dụ: x + 2y = 3 và 2x + y = 3. Trừ vế theo vế sẽ thấy x = y = 1, in `1.0 1.0`.",
                "Quy tắc Cramer: D = a1·b2 − a2·b1, Dx = c1·b2 − c2·b1, Dy = a1·c2 − a2·c1. "
                "Nếu D ≠ 0 thì x = Dx/D, y = Dy/D. Nếu D = 0 mà Dx hoặc Dy khác 0 thì hệ vô nghiệm.",
                "Bẫy: D = Dx = Dy = 0 **chưa chắc** vô số nghiệm. Nếu cả bốn hệ số a1, b1, a2, b2 đều bằng 0 mà c1 hoặc c2 "
                "khác 0 (ví dụ 0x + 0y = 1) thì hệ vô nghiệm. In số bằng `f\"{x:.1f}\"` và đổi `-0.0` thành `0.0`."],
         explain=r'''
Khi D ≠ 0 hệ có nghiệm duy nhất theo Cramer. Khi D = 0, hai vế trái tỉ lệ với nhau: nếu Dx hoặc Dy khác 0
thì hai phương trình mâu thuẫn; nếu cả hai bằng 0 thì hai phương trình tương đương, **trừ** trường hợp cả bốn
hệ số đều bằng 0 (khi đó hệ chỉ có nghiệm nếu c1 = c2 = 0). Mọi phép tính định thức đều trên số nguyên nên
không có sai số; chỉ phép chia cuối cùng mới ra số thực. Python có thể in `-0.0` (ví dụ `0 / -2`), nên lời giải
đổi thành `0.0` như đề yêu cầu.
''',
         tests=[dict(stdin="1 2 3\n2 1 3\n", stdout="1.0 1.0\n"),
                dict(stdin="1 1 2\n2 2 5\n", stdout="0\n"),
                dict(stdin="1 1 2\n2 2 4\n", stdout="Inf\n"),
                dict(stdin="0 0 0\n0 0 0\n", stdout="Inf\n"),
                dict(stdin="0 0 1\n0 0 0\n", stdout="0\n"),
                dict(stdin="0 0 0\n1 2 3\n", stdout="Inf\n"),
                dict(stdin="3 2 1\n1 -1 2\n", stdout="1.0 -1.0\n"),
                dict(stdin="2 3 7\n4 -1 1\n", stdout="0.7 1.9\n"),
                dict(stdin="1 3 0\n1 1 0\n", stdout="0.0 0.0\n"),
                dict(stdin="25 0 -1\n0 1 1\n", stdout="0.0 1.0\n")]),

    dict(id="lr-104", num=104, part="II", topic="algo", level=3, mode="stdin",
         title="HPT3",
         statement=r'''
Giải hệ phương trình bậc nhất ba ẩn:

```
a1·x + b1·y + c1·z = d1
a2·x + b2·y + c2·z = d2
a3·x + b3·y + c3·z = d3
```

**Input:** 3 dòng, dòng thứ `i` chứa `ai bi ci di` (các số nguyên trong đoạn [−10000, 10000]).

**Output:**
- Nếu hệ có nghiệm duy nhất: in `x y z`, mỗi số làm tròn đến **3 chữ số thập phân**, cách nhau một dấu cách
  (giá trị làm tròn thành 0 thì in `0.000`, không in `-0.000`).
- Nếu hệ vô nghiệm: in `No solution`.
- Nếu hệ vô số nghiệm: in `INF`.
''',
         samples=1,
         starter=r'''
# Định thức D của ma trận hệ số khác 0: nghiệm duy nhất theo Cramer
# D = 0: so sánh hạng của ma trận hệ số và ma trận mở rộng để biết vô nghiệm hay vô số nghiệm
''',
         solution=r'''
m = [list(map(int, input().split())) for _ in range(3)]


def dinh_thuc(a):
    return (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
            - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
            + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))


def thay_cot(k):
    # Ma trận hệ số, riêng cột k được thay bằng cột vế phải
    return [[m[i][3] if j == k else m[i][j] for j in range(3)] for i in range(3)]


def hang(a):
    # Hạng của ma trận số nguyên bằng khử Gauss (nhân chéo nên không cần số thực)
    a = [dong[:] for dong in a]
    r = 0
    for c in range(len(a[0])):
        p = -1
        for i in range(r, len(a)):
            if a[i][c] != 0:
                p = i
                break
        if p == -1:
            continue
        a[r], a[p] = a[p], a[r]
        for i in range(r + 1, len(a)):
            f, g = a[i][c], a[r][c]
            a[i] = [a[i][j] * g - a[r][j] * f for j in range(len(a[0]))]
        r += 1
    return r


def dep(v):
    s = f"{v:.3f}"
    return "0.000" if s == "-0.000" else s


he_so = [dong[:3] for dong in m]
d = dinh_thuc(he_so)
if d != 0:
    print(dep(dinh_thuc(thay_cot(0)) / d), dep(dinh_thuc(thay_cot(1)) / d), dep(dinh_thuc(thay_cot(2)) / d))
elif hang(he_so) < hang(m):
    print("No solution")
else:
    print("INF")
''',
         hints=["Ví dụ trong sách: mọi hệ số đều bằng 0, mọi bộ (x, y, z) đều thỏa nên in `INF`. "
                "Với hệ 2x + y − z = 8, −3x − y + 2z = −11, −2x + y + 2z = −3 thì nghiệm duy nhất là (2, 3, −1).",
                "Nếu định thức D của ma trận hệ số khác 0, dùng Cramer: x = Dx/D, y = Dy/D, z = Dz/D, trong đó Dx là định thức "
                "khi thay cột hệ số của x bằng cột vế phải (tương tự cho y, z).",
                "Bẫy lớn: khi D = 0, điều kiện Dx = Dy = Dz = 0 **không** đủ để kết luận vô số nghiệm (ví dụ x+y+z = 1, x+y+z = 2, "
                "x+y+z = 3 có mọi định thức bằng 0 nhưng vô nghiệm). Cách chắc chắn: khử Gauss để tìm hạng; hạng ma trận hệ số "
                "nhỏ hơn hạng ma trận mở rộng (thêm cột vế phải) thì vô nghiệm, bằng nhau thì vô số nghiệm."],
         explain=r'''
Khi D ≠ 0, hệ có nghiệm duy nhất và quy tắc Cramer cho đúng nghiệm đó. Khi D = 0, theo định lý Kronecker–Capelli,
hệ có nghiệm khi và chỉ khi hạng ma trận hệ số bằng hạng ma trận mở rộng; vì số ẩn là 3 mà hạng < 3 nên khi có nghiệm
thì có vô số nghiệm. Hàm `hang` khử Gauss bằng phép nhân chéo `a[i]·g − a[r]·f` nên chỉ dùng số nguyên, không có sai số
làm tròn (Python tự xử lý số lớn). Lỗi hay gặp: kết luận "vô số nghiệm" chỉ dựa vào Dx = Dy = Dz = 0 như hệ hai ẩn,
hoặc so sánh số thực bằng `==` sau khi khử Gauss bằng phép chia.
''',
         tests=[dict(stdin="0 0 0 0\n0 0 0 0\n0 0 0 0\n", stdout="INF\n"),
                dict(stdin="2 1 -1 8\n-3 -1 2 -11\n-2 1 2 -3\n", stdout="2.000 3.000 -1.000\n"),
                dict(stdin="1 1 1 1\n1 1 1 2\n1 1 1 3\n", stdout="No solution\n"),
                dict(stdin="1 1 1 3\n2 2 2 6\n1 -1 0 0\n", stdout="INF\n"),
                dict(stdin="0 0 0 1\n0 0 0 0\n0 0 0 0\n", stdout="No solution\n"),
                dict(stdin="1 2 3 1\n4 5 6 2\n7 8 10 4\n", stdout="0.667 -1.333 1.000\n"),
                dict(stdin="1 1 0 1\n0 1 1 1\n1 0 1 1\n", stdout="0.500 0.500 0.500\n"),
                dict(stdin="1 2 3 0\n2 4 6 0\n3 6 9 1\n", stdout="No solution\n"),
                dict(stdin="3 0 0 -1\n0 7 0 0\n0 0 -9 2\n", stdout="-0.333 0.000 -0.222\n"),
                dict(stdin="10000 -10000 9999 1\n-9999 10000 1 -10000\n1 1 1 10000\n", stdout="5001.500 5000.000 -1.500\n")]),

    dict(id="lr-105", num=105, part="II", topic="cond", level=1, mode="stdin",
         title="Lunar year",
         statement=r'''
Cho một năm dương lịch `x`. Hãy kiểm tra `x` có phải **năm nhuận** không. Theo lịch Gregory, năm nhuận là
năm chia hết cho 400, hoặc chia hết cho 4 nhưng không chia hết cho 100.

**Input:** một dòng chứa số nguyên `x` (0 ≤ x ≤ 1 000 000).

**Output:** `1` nếu `x` là năm nhuận, ngược lại in `0`.
''',
         samples=1,
         starter=r'''
# Đọc năm x
# Kiểm tra điều kiện năm nhuận (chia hết cho 400, hoặc chia hết cho 4 mà không chia hết cho 100)
''',
         solution=r'''
x = int(input())
if x % 400 == 0 or (x % 4 == 0 and x % 100 != 0):
    print(1)
else:
    print(0)
''',
         hints=["1999 không chia hết cho 4 nên không nhuận (in 0). 2000 chia hết cho 400 nên nhuận; 1900 chia hết cho 100 "
                "nhưng không chia hết cho 400 nên không nhuận.",
                "Viết một điều kiện ghép: `x % 400 == 0 or (x % 4 == 0 and x % 100 != 0)`.",
                "Thử lại các năm đặc biệt 1900, 2000, 2100, 2024 và năm 0 (chia hết cho 400 nên được coi là nhuận)."],
         explain=r'''
Điều kiện ghép mô tả đúng luật lịch Gregory: các năm chia hết cho 100 chỉ nhuận khi chia hết cho 400.
Lỗi hay gặp là chỉ kiểm tra `x % 4 == 0` (sai với 1900, 2100) hoặc đặt sai dấu ngoặc giữa `and`/`or`.
Tên bài là "Lunar year" nhưng đề hỏi năm nhuận của một năm **công lịch**, nên ở đây dùng luật dương lịch; năm nhuận
âm lịch theo một luật khác (năm có số dư khi chia cho 19 là 0, 3, 6, 9, 11, 14 hoặc 17). Với ví dụ 1999 thì cả hai cách
đều cho kết quả 0.
''',
         tests=[dict(stdin="1999\n", stdout="0\n"),
                dict(stdin="2000\n", stdout="1\n"),
                dict(stdin="1900\n", stdout="0\n"),
                dict(stdin="2024\n", stdout="1\n"),
                dict(stdin="0\n", stdout="1\n"),
                dict(stdin="2100\n", stdout="0\n"),
                dict(stdin="1000000\n", stdout="1\n"),
                dict(stdin="2023\n", stdout="0\n")]),

    dict(id="lr-106", num=106, part="II", topic="expr", level=2, mode="stdin",
         title="Born",
         statement=r'''
Cho ngày sinh của một học sinh. Hãy cho biết học sinh đó sinh vào **thứ mấy** trong tuần. Dùng lịch Gregory
cho mọi năm (năm nhuận: chia hết cho 400, hoặc chia hết cho 4 nhưng không chia hết cho 100).

**Input:** một dòng chứa ba số nguyên `d m y` là ngày, tháng, năm sinh (ngày hợp lệ, 1 ≤ y ≤ 10000).

**Output:** tên thứ bằng tiếng Anh: một trong `Monday`, `Tuesday`, `Wednesday`, `Thursday`, `Friday`,
`Saturday`, `Sunday`.
''',
         samples=1,
         starter=r'''
# Đếm số ngày từ 1/1/0001 (là thứ Hai) đến ngày d/m/y
# Lấy số đó chia lấy dư cho 7 để suy ra thứ
''',
         solution=r'''
d, m, y = map(int, input().split())
ngay_thang = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
    ngay_thang[1] = 29
# Số ngày của các năm 1, 2, ..., y - 1 (mỗi năm nhuận thêm 1 ngày)
t = y - 1
so_ngay = 365 * t + t // 4 - t // 100 + t // 400
# Cộng các tháng trước tháng m và d ngày của tháng m
so_ngay += sum(ngay_thang[:m - 1]) + d
thu = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
print(thu[(so_ngay - 1) % 7])   # ngày 1/1/0001 là thứ Hai
''',
         hints=["Ngày 11/6/2015 là thứ Năm (Thursday). Thứ lặp lại sau mỗi 7 ngày, nên chỉ cần biết hai ngày cách nhau "
                "bao nhiêu ngày rồi lấy dư cho 7.",
                "Chọn một mốc đã biết thứ, ví dụ 1/1/0001 là thứ Hai (theo lịch Gregory kéo dài về trước). "
                "Đếm số ngày từ mốc đến ngày cần tìm: các năm trọn vẹn, các tháng trọn vẹn của năm đó, rồi số ngày.",
                "Số năm nhuận trong các năm 1..t là `t//4 - t//100 + t//400`, không cần vòng lặp. Nhớ sửa tháng 2 thành 29 ngày "
                "nếu chính năm y là năm nhuận. Thứ tự tên thứ trong list phải bắt đầu từ Monday cho khớp mốc."],
         explain=r'''
Gọi N là số thứ tự của ngày tính từ mốc (1/1/0001 có N = 1). Vì mốc là thứ Hai, ngày có số N rơi vào thứ
`(N − 1) % 7` trong list bắt đầu từ Monday. Công thức đếm năm nhuận `t//4 − t//100 + t//400` tránh vòng lặp hàng
nghìn năm. Lỗi hay gặp: quên tháng 2 năm nhuận, cộng cả tháng m vào phần "các tháng trước", hoặc lệch một ngày do
đếm từ 0. Cách khác: công thức Zeller hoặc thuật toán Sakamoto cũng tính thứ trực tiếp từ d, m, y.
''',
         tests=[dict(stdin="11 6 2015\n", stdout="Thursday\n"),
                dict(stdin="1 1 1\n", stdout="Monday\n"),
                dict(stdin="22 11 2026\n", stdout="Sunday\n"),
                dict(stdin="29 2 2000\n", stdout="Tuesday\n"),
                dict(stdin="17 9 1999\n", stdout="Friday\n"),
                dict(stdin="1 3 1900\n", stdout="Thursday\n"),
                dict(stdin="31 12 9999\n", stdout="Friday\n"),
                dict(stdin="1 1 10000\n", stdout="Saturday\n")]),

    dict(id="lr-107", num=107, part="II", topic="cond", level=1, mode="stdin",
         title="Line3",
         statement=r'''
Cho tọa độ của 3 điểm trên mặt phẳng. Hãy kiểm tra 3 điểm đó có **thẳng hàng** không (các điểm trùng nhau
cũng được coi là thẳng hàng).

**Input:** một dòng chứa 6 số nguyên `x1 y1 x2 y2 x3 y3` (−10000 ≤ x, y ≤ 10000).

**Output:** `1` nếu 3 điểm thẳng hàng, ngược lại in `0`.
''',
         samples=1,
         starter=r'''
# Đọc 6 số
# Tính tích có hướng của hai vectơ AB và AC; bằng 0 nghĩa là thẳng hàng
''',
         solution=r'''
x1, y1, x2, y2, x3, y3 = map(int, input().split())
# Tích có hướng của AB = (x2-x1, y2-y1) và AC = (x3-x1, y3-y1)
tich = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
if tich == 0:
    print(1)
else:
    print(0)
''',
         hints=["Ba điểm (1, 1), (2, 2), (3, 3) cùng nằm trên đường y = x nên in 1.",
                "A, B, C thẳng hàng khi hai vectơ AB và AC cùng phương, tức tích có hướng "
                "`(x2−x1)(y3−y1) − (y2−y1)(x3−x1)` bằng 0.",
                "Đừng so sánh hệ số góc `(y2−y1)/(x2−x1)`: sẽ chia cho 0 khi đường thẳng đứng và có sai số số thực. "
                "Tích có hướng chỉ dùng phép nhân số nguyên nên chính xác tuyệt đối."],
         explain=r'''
Tích có hướng bằng hai lần diện tích (có dấu) của tam giác ABC; diện tích bằng 0 đúng khi ba điểm thẳng hàng,
kể cả trường hợp có điểm trùng nhau hoặc các điểm nằm trên đường thẳng đứng. Vì mọi phép tính là số nguyên nên
không có sai số. Cách dùng hệ số góc vừa phải xử lý riêng đường thẳng đứng, vừa dễ sai khi so sánh số thực bằng `==`.
''',
         tests=[dict(stdin="1 1 2 2 3 3\n", stdout="1\n"),
                dict(stdin="0 0 1 2 2 5\n", stdout="0\n"),
                dict(stdin="0 0 0 0 5 7\n", stdout="1\n"),
                dict(stdin="1 1 1 5 1 -3\n", stdout="1\n"),
                dict(stdin="-10000 -10000 0 0 10000 10000\n", stdout="1\n"),
                dict(stdin="0 0 3 1 6 3\n", stdout="0\n"),
                dict(stdin="-3 4 0 2 6 -2\n", stdout="1\n")]),

    dict(id="lr-108", num=108, part="II", topic="cond", level=2, mode="stdin",
         title="Comparemax",
         statement=r'''
Cho bán kính `R` của một hình bán nguyệt (nửa hình tròn) và tọa độ 4 đỉnh của một hình chữ nhật (các đỉnh cho
theo **thứ tự bất kỳ**, hình chữ nhật có thể nằm nghiêng). Hãy so sánh diện tích hình chữ nhật đã cho với diện tích
của **hình chữ nhật lớn nhất nằm bên trong hình bán nguyệt** (một cạnh nằm trên đường kính).

**Input:** dòng 1 chứa số thực `R` (0 < R ≤ 1000, không quá 2 chữ số thập phân). 4 dòng tiếp theo, mỗi dòng
chứa tọa độ nguyên `x y` của một đỉnh (|x|, |y| ≤ 1000).

**Output:** `>` nếu diện tích hình chữ nhật đã cho lớn hơn, `<` nếu nhỏ hơn, `=` nếu bằng.
''',
         samples=1,
         starter=r'''
# Diện tích hình chữ nhật lớn nhất trong nửa hình tròn bán kính R là bao nhiêu?
# Từ một đỉnh, tính khoảng cách tới 3 đỉnh còn lại để tìm hai cạnh của hình chữ nhật đã cho
''',
         solution=r'''
import math

r = float(input())
p = [tuple(map(int, input().split())) for _ in range(4)]
# Bình phương khoảng cách từ đỉnh đầu tiên tới 3 đỉnh còn lại: hai cạnh và một đường chéo
d = []
for i in range(1, 4):
    d.append((p[i][0] - p[0][0]) ** 2 + (p[i][1] - p[0][1]) ** 2)
d.sort()
s_cho = math.sqrt(d[0] * d[1])   # hai giá trị nhỏ là bình phương hai cạnh
s_max = r * r                    # hình chữ nhật lớn nhất trong nửa hình tròn có diện tích R^2
if abs(s_cho - s_max) < 1e-9:
    print("=")
elif s_cho > s_max:
    print(">")
else:
    print("<")
''',
         hints=["Ví dụ: hình chữ nhật có các đỉnh (1,2), (3,2), (1,4), (3,4) là hình vuông cạnh 2, diện tích 4. "
                "Nửa hình tròn bán kính 1.4 chứa được hình chữ nhật lớn nhất diện tích 1.96, nên in `>`.",
                "Hình chữ nhật nội tiếp nửa hình tròn có nửa cạnh đáy u và chiều cao h với u² + h² = R², diện tích 2uh. "
                "Vì 2uh ≤ u² + h² = R² nên diện tích lớn nhất là R² (khi u = h = R/√2).",
                "Các đỉnh không theo thứ tự, nên không lấy cạnh là đoạn nối đỉnh 1 với đỉnh 2. Từ một đỉnh, ba khoảng cách tới "
                "các đỉnh còn lại gồm hai cạnh và một đường chéo (lớn nhất); diện tích = tích hai khoảng cách nhỏ. "
                "So sánh số thực với một sai số nhỏ khi xét trường hợp bằng nhau."],
         explain=r'''
Hình chữ nhật lớn nhất trong nửa hình tròn có diện tích đúng bằng `R²` theo bất đẳng thức `2uh ≤ u² + h²`.
Với hình chữ nhật đã cho, từ một đỉnh bất kỳ luôn có hai đỉnh kề (cách một cạnh) và một đỉnh đối diện (cách một
đường chéo, xa nhất), nên sắp xếp ba bình phương khoảng cách rồi nhân hai số nhỏ là ra bình phương diện tích; cách này
đúng cả khi hình nằm nghiêng. Do tọa độ nguyên, diện tích chỉ có thể bằng `R²` khi R nguyên, nên so sánh với sai số
`1e-9` là an toàn. Đề gốc không ghi rõ thứ tự các đỉnh; ví dụ của sách cho các đỉnh không theo vòng, nên lời giải
không giả định thứ tự.
''',
         tests=[dict(stdin="1.4\n1 2\n3 2\n1 4\n3 4\n", stdout=">\n"),
                dict(stdin="2\n0 0\n2 0\n0 2\n2 2\n", stdout="=\n"),
                dict(stdin="3\n0 0\n1 0\n1 1\n0 1\n", stdout="<\n"),
                dict(stdin="2.24\n0 0\n1 3\n2 1\n-1 2\n", stdout="<\n"),
                dict(stdin="2.23\n2 1\n-1 2\n0 0\n1 3\n", stdout=">\n"),
                dict(stdin="10\n-5 -5\n5 5\n-5 5\n5 -5\n", stdout="=\n"),
                dict(stdin="0.5\n-3 -1\n-3 -2\n-1 -1\n-1 -2\n", stdout=">\n")]),
]

PROBLEMS += [
    dict(id="lr-109", num=109, part="II", topic="cond", level=3, mode="stdin",
         title="Checkloc",
         statement=r'''
Cho tọa độ 4 đỉnh của một **tứ giác lồi** (các đỉnh cho theo thứ tự bất kỳ) và tọa độ một điểm `M`.
Hãy kiểm tra `M` có nằm **ngoài** tứ giác không. Điểm nằm trên cạnh hoặc trùng đỉnh được coi là không nằm ngoài.

**Input:** 5 dòng, mỗi dòng chứa tọa độ nguyên `x y` (|x|, |y| ≤ 100000). Bốn dòng đầu là 4 đỉnh của tứ giác
(dữ liệu đảm bảo chúng tạo thành tứ giác lồi, không có 3 đỉnh nào thẳng hàng), dòng cuối là điểm `M`.

**Output:** `outside` nếu `M` nằm ngoài tứ giác, ngược lại in `not outside`.
''',
         samples=1,
         starter=r'''
# Tứ giác lồi là hợp của các tam giác tạo bởi 3 trong 4 đỉnh
# M không nằm ngoài khi M nằm trong (hoặc trên cạnh) ít nhất một tam giác như vậy
''',
         solution=r'''
def tich(o, a, b):
    # Tích có hướng của hai vectơ OA và OB
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def trong_tam_giac(m, a, b, c):
    t1 = tich(a, b, m)
    t2 = tich(b, c, m)
    t3 = tich(c, a, m)
    # M ở trong hoặc trên cạnh tam giác khi ba tích không trái dấu nhau
    co_am = t1 < 0 or t2 < 0 or t3 < 0
    co_duong = t1 > 0 or t2 > 0 or t3 > 0
    return not (co_am and co_duong)


p = [tuple(map(int, input().split())) for _ in range(4)]
m = tuple(map(int, input().split()))
ben_trong = False
for bo in range(4):
    # Bỏ đỉnh thứ `bo`, xét tam giác tạo bởi 3 đỉnh còn lại
    ba_dinh = [p[i] for i in range(4) if i != bo]
    if trong_tam_giac(m, ba_dinh[0], ba_dinh[1], ba_dinh[2]):
        ben_trong = True
if ben_trong:
    print("not outside")
else:
    print("outside")
''',
         hints=["Trong ví dụ, 4 đỉnh (1,2), (3,2), (1,4), (3,4) là hình vuông nhưng **không** cho theo thứ tự đi vòng quanh. "
                "Điểm (3,3) nằm trên cạnh x = 3 nên in `not outside`.",
                "Vì thứ tự đỉnh tùy ý, khó dùng trực tiếp các cạnh. Mẹo: tứ giác lồi chính là hợp của 4 tam giác tạo bởi "
                "3 trong 4 đỉnh, nên M không nằm ngoài khi và chỉ khi M thuộc ít nhất một tam giác đó.",
                "Kiểm tra M thuộc tam giác ABC bằng dấu của ba tích có hướng AB×AM, BC×BM, CA×CM: thuộc (kể cả trên cạnh) "
                "khi không có hai tích trái dấu. Dùng số nguyên nên không có sai số."],
         explain=r'''
Mọi điểm của tứ giác lồi nằm trong một trong hai tam giác do một đường chéo chia ra, và cả 4 tam giác "3 đỉnh" đều
nằm trong tứ giác, nên hợp của chúng đúng bằng tứ giác: đây là lý do không cần biết thứ tự các đỉnh. Một điểm thuộc
tam giác khi nó nằm cùng phía (hoặc trên) cả ba cạnh, tức ba tích có hướng không trái dấu; điểm trên cạnh cho một tích
bằng 0 nên được tính là không nằm ngoài. Đề gốc chỉ nói "tứ giác"; vì ví dụ của sách cho đỉnh không theo thứ tự vòng,
ở đây thêm giả thiết tứ giác lồi để hình được xác định duy nhất.
''',
         tests=[dict(stdin="1 2\n3 2\n1 4\n3 4\n3 3\n", stdout="not outside\n"),
                dict(stdin="0 0\n4 0\n4 4\n0 4\n2 1\n", stdout="not outside\n"),
                dict(stdin="0 0\n4 0\n4 4\n0 4\n5 1\n", stdout="outside\n"),
                dict(stdin="0 0\n4 0\n4 4\n0 4\n4 4\n", stdout="not outside\n"),
                dict(stdin="0 5\n0 -5\n5 0\n-5 0\n3 3\n", stdout="outside\n"),
                dict(stdin="0 5\n0 -5\n5 0\n-5 0\n2 3\n", stdout="not outside\n"),
                dict(stdin="8 9\n0 0\n1 7\n10 2\n9 1\n", stdout="outside\n"),
                dict(stdin="8 9\n0 0\n1 7\n10 2\n5 5\n", stdout="not outside\n"),
                dict(stdin="-100000 -100000\n100000 100000\n100000 -100000\n-100000 100000\n100001 0\n", stdout="outside\n")]),

    dict(id="lr-110", num=110, part="II", topic="cond", level=3, mode="stdin",
         title="Physical problem 1",
         statement=r'''
Hai xe máy cùng xuất phát từ A, đi về phía B (quãng đường AB = `d` km), chuyển động thẳng đều với vận tốc
`v1` và `v2` (km/h). Xe 1 xuất phát **trước** xe 2 một khoảng `Δt` giờ (nếu `Δt < 0` thì xe 2 xuất phát trước
`|Δt|` giờ). Sau khi tới B, các xe vẫn tiếp tục đi thẳng đều như cũ.

Hai xe **gặp nhau** khi xe xuất phát sau đuổi kịp xe xuất phát trước. Hãy tính khoảng thời gian (giờ) giữa thời
điểm hai xe gặp nhau và thời điểm chiếc xe **tới B sớm hơn** đến B. Nếu hai xe không bao giờ gặp nhau thì in `INF`
(khi `Δt = 0` hai xe xuất phát cùng lúc, không tính là gặp nhau).

**Input:** một dòng chứa 4 số nguyên `v1 v2 Δt d` (0 < v1, v2 ≤ 200; |Δt| ≤ 100; 1 ≤ d ≤ 100000).

**Output:** khoảng thời gian làm tròn đến số nguyên gần nhất (phần lẻ đúng 0,5 thì làm tròn lên), hoặc `INF`.
''',
         samples=1,
         starter=r'''
# Lấy mốc thời gian là lúc xe 1 xuất phát: xe 1 ở v1*t, xe 2 ở v2*(t - dt)
# Khi nào xe đi sau đuổi kịp? Thời điểm gặp, thời điểm xe đầu tiên tới B, rồi lấy hiệu và làm tròn
''',
         solution=r'''
v1, v2, dt, d = map(int, input().split())
# Xe xuất phát sau phải đi nhanh hơn thì mới đuổi kịp
if (dt > 0 and v2 > v1) or (dt < 0 and v1 > v2):
    t_gap = v2 * dt / (v2 - v1)            # giải v1*t = v2*(t - dt)
    t_den_b = min(d / v1, dt + d / v2)     # xe tới B sớm hơn
    kc = abs(t_gap - t_den_b)
    print(int(kc + 0.5 + 1e-9))            # làm tròn, phần lẻ 0,5 làm tròn lên
else:
    print("INF")
''',
         hints=["Ví dụ (tự đặt) `30 50 2 200`: lấy mốc là lúc xe 1 xuất phát. Xe 2 đuổi kịp khi 30t = 50(t − 2), tức t = 5. "
                "Xe 1 tới B lúc 200/30 ≈ 6,67; xe 2 tới B lúc 2 + 200/50 = 6, nên xe tới B sớm hơn là xe 2 (lúc 6). "
                "Khoảng cách thời gian là |5 − 6| = 1.",
                "Đặt mốc thời gian là lúc xe 1 xuất phát: vị trí xe 1 là v1·t, xe 2 là v2·(t − Δt). Gặp nhau khi hai vị trí bằng nhau: "
                "t = v2·Δt / (v2 − v1). Điều này chỉ có nghĩa khi xe xuất phát sau nhanh hơn hẳn: Δt > 0 cần v2 > v1, Δt < 0 cần v1 > v2.",
                "Thời điểm tới B: xe 1 là d/v1, xe 2 là Δt + d/v2; lấy giá trị nhỏ hơn. Kết quả là |t_gặp − t_B| làm tròn bằng "
                "`int(x + 0.5)`. Đừng dùng `round()` của Python: nó làm tròn 2.5 thành 2 (làm tròn về số chẵn)."],
         explain=r'''
Với mốc thời gian là lúc xe 1 xuất phát, phương trình gặp nhau `v1·t = v2·(t − Δt)` cho `t = v2·Δt/(v2 − v1)`;
nghiệm này nằm sau thời điểm cả hai đã xuất phát đúng khi xe đi sau nhanh hơn, còn lại (kể cả Δt = 0 hay hai xe cùng
vận tốc) thì không bao giờ gặp. Sách gốc không có ví dụ và cho phép đáp án lệch 1 đơn vị; để chấm tự động được, ở đây
quy định rõ: mốc thời gian, "xe đầu tiên đến B" là xe tới B sớm hơn, và làm tròn đến số nguyên gần nhất (các ca thử
tránh giá trị sát 0,5 nên cách tính số thực khác nhau vẫn cho cùng đáp án). Lượng `1e-9` cộng thêm chỉ để bù sai số
nhỏ của phép chia số thực.
''',
         tests=[dict(stdin="30 50 2 200\n", stdout="1\n"),
                dict(stdin="50 40 3 100\n", stdout="INF\n"),
                dict(stdin="60 40 -2 300\n", stdout="1\n"),
                dict(stdin="10 200 100 100000\n", stdout="495\n"),
                dict(stdin="40 40 5 1000\n", stdout="INF\n"),
                dict(stdin="70 30 0 500\n", stdout="INF\n"),
                dict(stdin="1 2 100 100000\n", stdout="49900\n"),
                dict(stdin="45 60 1 30\n", stdout="3\n"),
                dict(stdin="100 120 -1 10\n", stdout="INF\n"),
                dict(stdin="200 199 -100 100000\n", stdout="19497\n")]),

    dict(id="lr-111", num=111, part="II", topic="cond", level=3, mode="stdin",
         title="Physical problem 2",
         statement=r'''
Giống bài *Physical problem 1* (hai xe cùng xuất phát từ A, xe 1 xuất phát trước xe 2 `Δt` giờ, AB = `d` km,
qua B vẫn đi tiếp), nhưng lần này mỗi xe **chuyển động nhanh dần đều**: xe `i` có vận tốc ban đầu `vi` (km/h) và
gia tốc `ai` (m/s²). Đổi đơn vị: 1 m/s² = 3600² / 1000 = **12960 km/h²**. Sau `τ` giờ kể từ lúc xuất phát, xe `i`
đi được `vi·τ + Ai·τ²/2` km, với `Ai = 12960·ai`.

Hai xe gặp nhau ở **thời điểm đầu tiên** (sau khi cả hai đã xuất phát) mà vị trí hai xe bằng nhau. Hãy tính khoảng
thời gian (giờ) giữa thời điểm đó và thời điểm chiếc xe tới B sớm hơn đến B. Nếu hai xe không bao giờ gặp nhau
(hoặc luôn đi sát cạnh nhau) thì in `INF`.

**Input:** một dòng chứa `v1 v2 Δt d a1 a2`: bốn số nguyên `v1, v2, Δt, d` như bài trước (0 < v1, v2 ≤ 200;
|Δt| ≤ 100; 1 ≤ d ≤ 100000) và hai số thực `a1, a2` (0 ≤ a1, a2 ≤ 2, không quá 3 chữ số thập phân).

**Output:** khoảng thời gian làm tròn đến số nguyên gần nhất (phần lẻ 0,5 làm tròn lên), hoặc `INF`.
''',
         samples=1,
         starter=r'''
# Đổi gia tốc sang km/h^2; viết vị trí hai xe theo thời gian t (mốc: lúc xe 1 xuất phát)
# Giải phương trình bậc hai x2(t) - x1(t) = 0, lấy nghiệm nhỏ nhất sau khi cả hai đã xuất phát
''',
         solution=r'''
import math

ds = input().split()
v1, v2, dt, d = int(ds[0]), int(ds[1]), int(ds[2]), int(ds[3])
a1 = float(ds[4]) * 12960     # m/s^2 -> km/h^2
a2 = float(ds[5]) * 12960

# x1(t) = v1*t + a1*t^2/2 ;  x2(t) = v2*(t - dt) + a2*(t - dt)^2/2
# Hiệu x2(t) - x1(t) = p*t^2 + q*t + r
p = (a2 - a1) / 2
q = v2 - v1 - a2 * dt
r = -v2 * dt + a2 * dt * dt / 2
t0 = max(0, dt)               # từ thời điểm này cả hai xe đều đã xuất phát

nghiem = []
if p == 0:
    if q != 0:
        nghiem.append(-r / q)
else:
    delta = q * q - 4 * p * r
    if delta >= 0:
        nghiem.append((-q - math.sqrt(delta)) / (2 * p))
        nghiem.append((-q + math.sqrt(delta)) / (2 * p))
gap = [t for t in nghiem if t > t0 + 1e-9]

if len(gap) == 0:
    print("INF")
else:
    t_gap = min(gap)
    # Thời gian đi hết d km: v*tau + a*tau^2/2 = d  =>  tau = 2d / (v + sqrt(v^2 + 2ad))
    t1 = 2 * d / (v1 + math.sqrt(v1 * v1 + 2 * a1 * d))
    t2 = dt + 2 * d / (v2 + math.sqrt(v2 * v2 + 2 * a2 * d))
    print(int(abs(t_gap - min(t1, t2)) + 0.5 + 1e-9))
''',
         hints=["Khi a1 = a2 = 0 bài này trở về bài 110. Ví dụ (tự đặt) `40 50 1 200 0 0.001`: xe 2 có thêm gia tốc "
                "0,001 m/s² = 12,96 km/h², nên đuổi kịp sớm hơn một chút so với khi đi đều.",
                "Lấy mốc là lúc xe 1 xuất phát: x1(t) = v1·t + A1·t²/2, x2(t) = v2·(t − Δt) + A2·(t − Δt)²/2. "
                "Khai triển x2(t) − x1(t) thành p·t² + q·t + r rồi giải phương trình bậc hai (hoặc bậc nhất khi p = 0).",
                "Chỉ nhận nghiệm t > max(0, Δt) (cả hai đã xuất phát) và lấy nghiệm nhỏ nhất. Thời gian tới B giải từ v·τ + A·τ²/2 = d: "
                "τ = 2d / (v + √(v² + 2Ad)) (công thức này đúng cả khi A = 0). Cuối cùng làm tròn |t_gặp − t_B| bằng `int(x + 0.5)`."],
         explain=r'''
Hiệu vị trí hai xe là một đa thức bậc hai theo t, nên các thời điểm gặp nhau là nghiệm của `p·t² + q·t + r = 0`;
nghiệm nhỏ nhất sau thời điểm cả hai đã xuất phát là lần gặp đầu tiên. Trường hợp p = 0 phải xử lý riêng (phương trình
bậc nhất), và nếu cả p, q đều bằng 0 thì hai xe hoặc không gặp, hoặc luôn đi cạnh nhau: đều in INF. Công thức
`τ = 2d/(v + √(v² + 2Ad))` tương đương nghiệm dương thông thường nhưng không chia cho A nên dùng được khi A = 0.
Đề gốc cho |a| ≤ 2 (có thể chậm dần) và chấp nhận sai lệch 1; ở đây chỉ xét a ≥ 0 để xe không dừng lại hay quay đầu,
và quy định cách làm tròn để đáp án duy nhất (các ca thử tránh giá trị sát 0,5). Đề gốc không có ví dụ; ví dụ ở đây do
người biên soạn đặt.
''',
         tests=[dict(stdin="40 50 1 200 0 0.001\n", stdout="1\n"),
                dict(stdin="40 50 1 200 0 0\n", stdout="0\n"),
                dict(stdin="60 50 2 300 0 0\n", stdout="INF\n"),
                dict(stdin="60 50 2 300 0 0.01\n", stdout="0\n"),
                dict(stdin="50 50 0 100 0 0\n", stdout="INF\n"),
                dict(stdin="50 50 0 100 0.001 0\n", stdout="INF\n"),
                dict(stdin="80 40 0 1000 0 0.005\n", stdout="4\n"),
                dict(stdin="100 30 -3 5000 0.002 0\n", stdout="15\n"),
                dict(stdin="200 1 -100 100000 0 2\n", stdout="INF\n"),
                dict(stdin="1 200 100 100000 0.5 0.6\n", stdout="1142\n")]),

    dict(id="lr-112", num=112, part="II", topic="cond", level=1, mode="stdin",
         title="Findarea",
         statement=r'''
Hai trục tọa độ chia mặt phẳng Oxy thành 4 miền (góc phần tư): miền 1 (x > 0, y > 0), miền 2 (x < 0, y > 0),
miền 3 (x < 0, y < 0), miền 4 (x > 0, y < 0). Cho một điểm có tọa độ nguyên `(x, y)`, hãy cho biết điểm thuộc miền
nào. Nếu điểm nằm trên một hoặc cả hai trục, in số thứ tự của **tất cả các miền có biên chứa điểm đó**.

**Input:** một dòng chứa hai số nguyên `x y` (|x|, |y| ≤ 10^20).

**Output:** số thứ tự các miền, theo thứ tự tăng dần, cách nhau một dấu cách.
''',
         samples=2,
         starter=r'''
# Đọc x, y
# Kiểm tra lần lượt 4 miền (tính cả biên) và in các miền thỏa mãn
''',
         solution=r'''
x, y = map(int, input().split())
mien = []
# Xét mỗi miền kèm cả biên của nó (dấu >= và <=)
if x >= 0 and y >= 0:
    mien.append(1)
if x <= 0 and y >= 0:
    mien.append(2)
if x <= 0 and y <= 0:
    mien.append(3)
if x >= 0 and y <= 0:
    mien.append(4)
print(*mien)
''',
         hints=["Gốc tọa độ (0, 0) nằm trên biên của cả 4 miền nên in `1 2 3 4`; điểm (1, 1) chỉ thuộc miền 1.",
                "Điểm thuộc miền 1 hoặc biên của miền 1 khi x ≥ 0 và y ≥ 0. Tương tự cho 3 miền còn lại.",
                "Dùng 4 lệnh `if` **độc lập** (không dùng `elif`) để một điểm trên trục được ghi vào nhiều miền. "
                "Python đọc được số nguyên tới 10^20 bình thường (trong C phải cẩn thận vì vượt quá kiểu 64 bit)."],
         explain=r'''
Dùng các bất đẳng thức không ngặt biến mỗi miền thành "miền kèm biên", nên một điểm trên trục dương Ox (x > 0, y = 0)
thuộc miền 1 và 4, gốc tọa độ thuộc cả 4 miền, đúng yêu cầu. Nếu dùng `elif` thì chỉ in được một miền, sai với các điểm
trên trục. Các miền được xét theo thứ tự 1, 2, 3, 4 nên kết quả tự động tăng dần. Giá trị 10^20 vượt quá `long long`
của C nhưng số nguyên Python không giới hạn độ lớn.
''',
         tests=[dict(stdin="0 0\n", stdout="1 2 3 4\n"),
                dict(stdin="1 1\n", stdout="1\n"),
                dict(stdin="-3 7\n", stdout="2\n"),
                dict(stdin="-1 -1\n", stdout="3\n"),
                dict(stdin="5 -2\n", stdout="4\n"),
                dict(stdin="7 0\n", stdout="1 4\n"),
                dict(stdin="0 -9\n", stdout="3 4\n"),
                dict(stdin="-100000000000000000000 0\n", stdout="2 3\n"),
                dict(stdin="0 100000000000000000000\n", stdout="1 2\n")]),

    dict(id="lr-113", num=113, part="II", topic="algo", level=3, mode="stdin",
         title="Areacover",
         statement=r'''
Hai trục tọa độ chia mặt phẳng Oxy thành 4 miền (góc phần tư). Cho tọa độ 3 đỉnh của một tam giác (không suy biến).
Hãy đếm số miền mà tam giác **đè lên**: tam giác đè lên một miền nếu phần chung của chúng có **diện tích dương**
(chỉ chạm vào trục tọa độ hay gốc tọa độ thì không tính).

**Input:** 3 dòng, mỗi dòng chứa tọa độ nguyên `x y` của một đỉnh (−10000 ≤ x, y ≤ 10000). Dữ liệu đảm bảo
3 đỉnh không thẳng hàng.

**Output:** số miền mà tam giác đè lên.
''',
         samples=1,
         starter=r'''
# Với mỗi miền: tam giác đè lên miền khi có một điểm trên cạnh tam giác nằm hẳn bên trong miền đó
# Kiểm tra các đỉnh, rồi kiểm tra từng cạnh (chỉ cần xét điểm cạnh cắt đường phân giác của miền)
''',
         solution=r'''
def de_len(dinh, sx, sy):
    # Đổi dấu tọa độ để đưa miền đang xét về miền 1: cần điểm có u > 0 và v > 0
    q = [(sx * x, sy * y) for x, y in dinh]
    for u, v in q:
        if u > 0 and v > 0:              # có đỉnh nằm hẳn trong miền
            return True
    for i in range(3):
        u0, v0 = q[i]
        u1, v1 = q[(i + 1) % 3]
        w0, w1 = u0 - v0, u1 - v1
        if w0 * w1 < 0:                  # cạnh cắt đường phân giác u = v tại một điểm ở giữa cạnh
            # tại điểm cắt: u = v = (w0*u1 - w1*u0) / (w0 - w1); cần giá trị này dương
            if (w0 * u1 - w1 * u0) * (w0 - w1) > 0:
                return True
    return False


dinh = [tuple(map(int, input().split())) for _ in range(3)]
dem = 0
for sx, sy in [(1, 1), (-1, 1), (-1, -1), (1, -1)]:
    if de_len(dinh, sx, sy):
        dem += 1
print(dem)
''',
         hints=["Ví dụ (tự đặt): tam giác (−1, 10), (10, −1), (−10, −10) có đỉnh ở miền 2, 4, 3, nhưng cạnh nối (−1, 10) với "
                "(10, −1) đi qua điểm (4,5; 4,5) thuộc miền 1, nên tam giác đè lên cả 4 miền. Chỉ nhìn vị trí các đỉnh là chưa đủ.",
                "Tam giác đè lên một miền (diện tích dương) khi và chỉ khi có một điểm **trên cạnh** tam giác nằm hẳn bên trong miền "
                "(không nằm trên trục). Lý do: miền là vùng vô hạn còn tam giác thì hữu hạn, nên nếu bên trong tam giác có điểm thuộc "
                "miền thì đi ra xa trong miền sẽ phải cắt qua một cạnh.",
                "Đưa mỗi miền về miền 1 bằng cách đổi dấu tọa độ (u = ±x, v = ±y). Trên một cạnh, giá trị min(u, v) lớn nhất tại "
                "một đầu mút hoặc tại điểm cạnh cắt đường u = v. Vậy chỉ cần kiểm tra 3 đỉnh và các điểm cắt đó; tính bằng phép nhân "
                "số nguyên để tránh sai số."],
         explain=r'''
Lời giải dựa trên hai nhận xét: (1) tam giác đè lên miền (mở) khi và chỉ khi biên tam giác có điểm nằm hẳn trong miền;
(2) trên một đoạn thẳng, hàm `min(u, v)` là hàm lõm từng khúc, chỉ gãy tại chỗ `u = v`, nên giá trị lớn nhất đạt ở đầu mút
hoặc chỗ gãy. Toạ độ chỗ gãy là phân số `(w0·u1 − w1·u0)/(w0 − w1)`, nên xét dấu bằng tích của tử và mẫu, hoàn toàn bằng
số nguyên. Tam giác chỉ chạm trục (ví dụ (0,0), (5,0), (0,5)) chỉ được tính một miền. Sách gốc không có ví dụ và không nói
rõ "đè lên" nghĩa là gì; ở đây quy định là phần chung có diện tích dương.
''',
         tests=[dict(stdin="-1 10\n10 -1\n-10 -10\n", stdout="4\n"),
                dict(stdin="1 1\n2 1\n1 2\n", stdout="1\n"),
                dict(stdin="0 0\n5 0\n0 5\n", stdout="1\n"),
                dict(stdin="-5 1\n5 1\n0 5\n", stdout="2\n"),
                dict(stdin="-5 -5\n5 -5\n0 5\n", stdout="4\n"),
                dict(stdin="0 0\n5 -1\n5 1\n", stdout="2\n"),
                dict(stdin="-3 1\n1 -3\n-5 -5\n", stdout="3\n"),
                dict(stdin="-1 2\n2 -1\n-5 -5\n", stdout="4\n"),
                dict(stdin="-10000 1\n10000 1\n0 10000\n", stdout="2\n"),
                dict(stdin="-4 0\n0 -4\n4 4\n", stdout="4\n")]),

    dict(id="lr-114", num=114, part="II", topic="loop", level=2, mode="stdin",
         title="Perfect birthday",
         statement=r'''
Donny sinh ngày 17/09/1999 và cho rằng những ngày mà **số ngày** (ngày trong tháng) là số nguyên tố đều là ngày đẹp,
ví dụ 17/09 (17 là số nguyên tố) hay 02/05. Cho một ngày `d/m/y`, hãy đếm số ngày đẹp từ ngày 1/1/y đến hết ngày
`d/m/y` (tính cả ngày `d/m/y`). Năm nhuận theo lịch Gregory (tháng 2 có 29 ngày).

**Input:** một dòng chứa ba số nguyên `d m y` (ngày hợp lệ, 1 ≤ y ≤ 10000).

**Output:** số ngày đẹp đếm được.
''',
         samples=1,
         starter=r'''
# Lập list số ngày của 12 tháng (sửa tháng 2 nếu năm nhuận)
# Duyệt các ngày từ 1/1 đến d/m, đếm những ngày có số ngày là số nguyên tố
''',
         solution=r'''
d, m, y = map(int, input().split())
ngay_thang = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):
    ngay_thang[1] = 29


def nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


dem = 0
for thang in range(1, m + 1):
    # Các tháng trước tháng m: duyệt hết tháng; riêng tháng m chỉ tới ngày d
    cuoi = ngay_thang[thang - 1] if thang < m else d
    for ngay in range(1, cuoi + 1):
        if nguyen_to(ngay):
            dem += 1
print(dem)
''',
         hints=["Ví dụ (tự đặt) `17 9 1999`: tháng 1 có 11 ngày đẹp (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31), tháng 2 năm 1999 "
                "có 9, ... cộng 8 tháng đầu được 84, thêm các ngày 2, 3, 5, 7, 11, 13, 17 của tháng 9 là 91.",
                "Duyệt từng tháng từ 1 đến m; tháng trước m thì duyệt hết số ngày của tháng, tháng m thì chỉ tới ngày d. "
                "Với mỗi ngày, kiểm tra số ngày có phải số nguyên tố không.",
                "Bẫy: tháng 2 năm nhuận có ngày 29 (số nguyên tố) nên năm nhuận có thêm một ngày đẹp. "
                "Số 1 không phải số nguyên tố."],
         explain=r'''
Mỗi ngày từ 1/1 đến d/m được xét đúng một lần, nên kết quả chính xác; vòng lặp tối đa 366 ngày, kiểm tra nguyên tố
cho số ≤ 31 rất nhanh. Có thể nhận xét thêm: một tháng 28, 29, 30, 31 ngày lần lượt có 9, 10, 10, 11 ngày đẹp, từ đó
tính nhanh mà không cần duyệt từng ngày. Đề gốc ghi phần input là "Thứ / ngày / tháng" và không có ví dụ; vì cần biết
năm để xét tháng 2, ở đây input là ngày, tháng, năm.
''',
         tests=[dict(stdin="17 9 1999\n", stdout="91\n"),
                dict(stdin="1 1 2000\n", stdout="0\n"),
                dict(stdin="2 1 2000\n", stdout="1\n"),
                dict(stdin="31 12 2023\n", stdout="126\n"),
                dict(stdin="31 12 2024\n", stdout="127\n"),
                dict(stdin="29 2 2024\n", stdout="21\n"),
                dict(stdin="28 2 1900\n", stdout="20\n"),
                dict(stdin="22 11 2026\n", stdout="113\n")]),

    dict(id="lr-115", num=115, part="II", topic="cond", level=1, mode="stdin",
         title="Light sensor",
         statement=r'''
Cảm biến ánh sáng trên laptop của Donny bị hỏng. Cho mức ánh sáng môi trường `L` (từ 0 đến 100), màn hình hoạt động như sau:
- nếu `L < 50`: màn hình sáng gấp đôi bình thường, tức độ sáng là `2·L`;
- nếu `L > 70`: màn hình tắt, độ sáng là `0`;
- còn lại (50 ≤ L ≤ 70): màn hình nhấp nháy, không xác định được độ sáng.

**Input:** một dòng chứa số nguyên `L` (0 ≤ L ≤ 100).

**Output:** độ sáng màn hình (một số nguyên), hoặc `Break the Mac` nếu màn hình nhấp nháy.
''',
         samples=1,
         starter=r'''
# Đọc L
# Ba trường hợp: L < 50, L > 70, còn lại
''',
         solution=r'''
L = int(input())
if L < 50:
    print(2 * L)
elif L > 70:
    print(0)
else:
    print("Break the Mac")
''',
         hints=["Ví dụ (tự đặt): L = 30 < 50 nên độ sáng là 60; L = 80 > 70 nên in 0; L = 60 thì in `Break the Mac`.",
                "Dùng `if / elif / else` cho ba trường hợp. Chú ý dấu ở biên: L = 50 và L = 70 đều thuộc trường hợp nhấp nháy.",
                "Đọc L bằng `int(input())`, in đúng chuỗi `Break the Mac` (phân biệt chữ hoa, chữ thường)."],
         explain=r'''
Ba điều kiện `L < 50`, `L > 70` và phần còn lại chia đoạn [0, 100] thành ba phần rời nhau, nên mỗi L cho đúng một kết quả;
độ sáng lớn nhất là 2·49 = 98 nên không vượt quá 100. Lỗi hay gặp là viết `L <= 50` hoặc `L >= 70`, làm sai ở hai giá trị biên.
Đề gốc kể chuyện khá dài và không có ví dụ; ở đây tóm tắt thành ba luật trên theo mức ánh sáng môi trường.
''',
         tests=[dict(stdin="30\n", stdout="60\n"),
                dict(stdin="0\n", stdout="0\n"),
                dict(stdin="49\n", stdout="98\n"),
                dict(stdin="50\n", stdout="Break the Mac\n"),
                dict(stdin="70\n", stdout="Break the Mac\n"),
                dict(stdin="71\n", stdout="0\n"),
                dict(stdin="100\n", stdout="0\n")]),

    dict(id="lr-116", num=116, part="II", topic="cond", level=3, mode="stdin",
         title="X-O",
         statement=r'''
Donny và Blanky chơi cờ ca-rô trên bàn 3×3: hai người lần lượt đặt quân vào ô trống, ai có 3 quân liên tiếp trên một
hàng, một cột hoặc một đường chéo thì thắng; bàn hết ô trống mà chưa ai thắng thì hòa. Lần này có **một ô bị khóa**
(không ai được đặt quân vào ô đó). Donny đi trước, cả hai đều chơi tối ưu. Hãy xác định người thua cuộc.

**Input:** một dòng chứa hai số nguyên `x y` (1 ≤ x, y ≤ 3): ô bị khóa ở hàng `x`, cột `y`.

**Output:** tên người thua (`Donny` hoặc `Blanky`); nếu hai người hòa thì in `No winner`.
''',
         samples=1,
         starter=r'''
# Ô bị khóa làm mất những đường thắng đi qua nó
# Thử phân tích: người đi sau có luôn chặn được người đi trước không?
''',
         solution=r'''
x, y = map(int, input().split())
# Phân tích mọi ván cờ (xem phần giải thích): khóa ô nào thì người đi sau cũng luôn
# chặn được, còn người đi trước thì không bao giờ thua -> luôn hòa.
print("No winner")
''',
         hints=["Ô bị khóa làm mất các đường thắng đi qua nó: khóa ô giữa mất 4 đường (còn 4), khóa ô góc mất 3 đường (còn 5), "
                "khóa ô cạnh mất 2 đường (còn 6). Ít đường thắng thì người phòng thủ dễ chặn hơn.",
                "Người đi trước không bao giờ thua khi chơi tối ưu (có thêm một quân trên bàn không bao giờ thiệt), "
                "nên câu hỏi là: Blanky có luôn cầm hòa được không?",
                "Ví dụ khóa ô giữa: ghép cặp các ô (1,2)–(1,3), (2,3)–(3,3), (3,2)–(3,1), (2,1)–(1,1). Mỗi đường còn lại chứa trọn "
                "một cặp, nên hễ Donny đặt vào một ô thì Blanky đặt vào ô cùng cặp, Donny không bao giờ đủ 3 quân. "
                "Thử hết các ván (bằng tay hoặc bằng chương trình) cho ô góc và ô cạnh cũng đều ra hòa."],
         explain=r'''
Duyệt toàn bộ cây trò chơi bằng thuật toán minimax (thử mọi nước đi, mỗi người chọn nước tốt nhất cho mình; xem phần Đệ quy)
cho kết quả: cả 9 vị trí khóa đều dẫn tới **hòa**, nên chương trình luôn in `No winner`. Với ô giữa bị khóa có lý luận
gọn bằng chiến thuật ghép cặp ở hướng tư duy; với ô góc và ô cạnh, Blanky vẫn chặn được nhờ chiếm ô giữa hoặc chặn ngay
mỗi khi Donny có hai quân trên một đường còn trống. Bài này cho thấy đôi khi phân tích kỹ đề làm lời giải trở nên rất ngắn;
lỗi hay gặp là đoán người đi trước luôn thắng. Đề gốc không có ví dụ; ví dụ ở đây do người biên soạn đặt.
''',
         tests=[dict(stdin="1 1\n", stdout="No winner\n"),
                dict(stdin="2 2\n", stdout="No winner\n"),
                dict(stdin="1 2\n", stdout="No winner\n"),
                dict(stdin="3 3\n", stdout="No winner\n"),
                dict(stdin="2 3\n", stdout="No winner\n"),
                dict(stdin="3 1\n", stdout="No winner\n")]),
]

PROBLEMS += [
    dict(id="lr-117", num=117, part="II", topic="cond", level=1, mode="stdin",
         title="Late",
         statement=r'''
Blanky hay dậy muộn. Ai đến lớp **sau 7 giờ 5 phút** thì bị ghi đi muộn (đến đúng 7 giờ 5 phút thì không tính).
Một tuần có 6 buổi học; nếu đi muộn **quá 2 lần** trong tuần thì cuối tuần Blanky sẽ bị cô chủ nhiệm "hát cho nghe"
(bị phạt). Cho giờ đến lớp của 6 buổi, hãy dự đoán kết quả.

**Input:** 6 dòng, mỗi dòng chứa hai số nguyên `h m` (1 ≤ h ≤ 24, 0 ≤ m ≤ 60) là giờ và phút Blanky đến lớp.

**Output:** `:)` nếu Blanky đi muộn không quá 2 lần, ngược lại in `:'(`.
''',
         samples=1,
         starter=r'''
# Đọc 6 dòng, đổi giờ đến lớp ra số phút
# Đếm số buổi đến sau 7 giờ 5 phút, rồi so sánh với 2
''',
         solution=r'''
muon = 0
for _ in range(6):
    h, m = map(int, input().split())
    if h * 60 + m > 7 * 60 + 5:     # đổi ra phút để so sánh
        muon += 1
if muon > 2:
    print(":'(")
else:
    print(":)")
''',
         hints=["Ví dụ (tự đặt): các giờ 7:00, 7:10, 6:55, 7:05, 8:00, 7:03 có hai buổi muộn (7:10 và 8:00), không quá 2 nên in `:)`.",
                "Đổi mỗi giờ đến lớp ra số phút tính từ 0 giờ: `h * 60 + m`, so với 7·60 + 5 = 425. Lớn hơn hẳn thì là đi muộn.",
                "Đọc 6 dòng bằng vòng lặp `for`, đếm số lần muộn. Chú ý 7:05 không muộn (dấu `>` chứ không phải `>=`), và đề cho phép "
                "m = 60 (ví dụ 6 giờ 60 phút chính là 7:00), cách đổi ra phút xử lý được luôn trường hợp này."],
         explain=r'''
Đổi giờ:phút ra tổng số phút biến việc so sánh hai mốc thời gian thành so sánh hai số nguyên, tránh phải viết điều kiện
ghép kiểu `h > 7 or (h == 7 and m > 5)` (cách này vẫn đúng nhưng dễ sai, và sai với m = 60). Đề gốc viết "được nghe cô giáo hát"
theo nghĩa bị phạt, nên mặt cười dành cho trường hợp đi muộn không quá 2 lần. Lỗi hay gặp: dùng `>= 2` thay cho `> 2`,
hoặc coi 7:05 là muộn. Đề gốc không có ví dụ; ví dụ ở đây do người biên soạn đặt.
''',
         tests=[dict(stdin="7 0\n7 10\n6 55\n7 5\n8 0\n7 3\n", stdout=":)\n"),
                dict(stdin="7 6\n7 6\n7 6\n7 0\n7 0\n7 0\n", stdout=":'(\n"),
                dict(stdin="6 30\n6 30\n6 30\n6 30\n6 30\n6 30\n", stdout=":)\n"),
                dict(stdin="7 5\n7 5\n7 5\n7 5\n7 5\n7 5\n", stdout=":)\n"),
                dict(stdin="24 0\n13 15\n9 0\n1 0\n7 5\n6 60\n", stdout=":'(\n"),
                dict(stdin="7 6\n7 4\n7 6\n7 5\n6 59\n7 59\n", stdout=":'(\n")]),

    dict(id="lr-118", num=118, part="II", topic="cond", level=1, mode="stdin",
         title="Lego",
         statement=r'''
Em trai của Donny được giao hai miếng bìa hình chữ nhật và phải ghép chúng (đặt sát cạnh nhau, không chồng lên nhau,
được xoay) thành **một hình chữ nhật**. Hãy cho biết em có làm được không.

**Input:** một dòng chứa 4 số nguyên `a b c d`: miếng thứ nhất có kích thước `a × b`, miếng thứ hai có kích thước
`c × d` (1 ≤ a, b, c, d ≤ 10 000 000).

**Output:** `1` nếu ghép được, ngược lại in `0`.
''',
         samples=1,
         starter=r'''
# Hai hình chữ nhật ghép được thành hình chữ nhật khi nào?
# Kiểm tra các cặp cạnh của hai miếng
''',
         solution=r'''
a, b, c, d = map(int, input().split())
# Ghép được khi hai miếng có một cạnh dài bằng nhau
if a == c or a == d or b == c or b == d:
    print(1)
else:
    print(0)
''',
         hints=["Ví dụ (tự đặt): miếng 2×3 và miếng 3×5 có chung cạnh dài 3, đặt sát nhau dọc theo cạnh đó được hình 3×7, in 1. "
                "Miếng 2×3 và 4×5 không có cạnh nào bằng nhau nên in 0.",
                "Hai hình chữ nhật ghép thành một hình chữ nhật thì đường nối giữa chúng là một cạnh chung trọn vẹn, "
                "nên hai miếng phải có một cạnh dài bằng nhau.",
                "Vì được xoay, phải so sánh cả 4 cặp: a với c, a với d, b với c, b với d."],
         explain=r'''
Nếu hai miếng có cạnh bằng nhau (ví dụ b = c) thì đặt chúng sát nhau dọc theo cạnh đó được hình chữ nhật `(a + d) × b`.
Ngược lại, khi hai hình chữ nhật lấp kín một hình chữ nhật, đường phân cách giữa chúng phải chạy hết từ cạnh này sang cạnh
đối diện (nếu không sẽ có chỗ lõm), nên hai miếng có chung một cạnh. Lỗi hay gặp là chỉ so `a == c` và `b == d`, quên rằng
miếng bìa có thể xoay. Đề gốc cho kích thước trong [0, 10^7] và không có ví dụ; ở đây yêu cầu kích thước dương để miếng bìa
có nghĩa.
''',
         tests=[dict(stdin="2 3 3 5\n", stdout="1\n"),
                dict(stdin="2 3 4 5\n", stdout="0\n"),
                dict(stdin="5 5 5 5\n", stdout="1\n"),
                dict(stdin="10000000 1 1 7\n", stdout="1\n"),
                dict(stdin="1 2 3 4\n", stdout="0\n"),
                dict(stdin="7 4 2 7\n", stdout="1\n"),
                dict(stdin="6 9 9 6\n", stdout="1\n")]),

    dict(id="lr-119", num=119, part="II", topic="cond", level=3, mode="stdin",
         title="Game1",
         statement=r'''
Donny và Blanky chơi bốc sỏi với hai đống sỏi: đống thứ nhất có `a` viên, đống thứ hai có `b` viên. Luật chơi:
- Hai người lần lượt bốc, **Blanky đi trước**. Chơi ở đống thứ nhất trước; khi đống thứ nhất hết thì chuyển sang đống thứ hai.
- Lượt đầu tiên ở mỗi đống được bốc bao nhiêu viên tùy ý (ít nhất 1 viên). Các lượt sau trong cùng đống phải bốc
  **ít hơn** số viên người trước vừa bốc.
- Ai bốc **viên sỏi cuối cùng** (của cả hai đống) thì thua. Đến lượt mà không bốc được đúng luật (người trước vừa bốc
  1 viên mà đống vẫn còn sỏi) thì người đó cũng thua.

Cả hai chơi tối ưu. Hãy cho biết ai thắng.

**Input:** một dòng chứa hai số nguyên `a b` (1 ≤ a, b ≤ 10^9).

**Output:** tên người thắng: `Blanky` hoặc `Donny`.
''',
         samples=1,
         starter=r'''
# Phân tích đống thứ hai trước: người bắt đầu bốc ở đống thứ hai thắng hay thua?
# Từ đó suy ra ở đống thứ nhất, bốc viên cuối của đống thứ nhất là tốt hay xấu
''',
         solution=r'''
a, b = map(int, input().split())
# Blanky chỉ thua khi đống thứ nhất có đúng 1 viên (buộc phải bốc hết)
# và đống thứ hai có từ 2 viên trở lên (Donny được bắt đầu đống thứ hai)
if a == 1 and b >= 2:
    print("Donny")
else:
    print("Blanky")
''',
         hints=["Xét đống thứ hai trước. Người bắt đầu ở đống thứ hai với b ≥ 2 viên bốc b − 1 viên, còn lại 1 viên: đối thủ hoặc phải "
                "bốc viên cuối cùng, hoặc không bốc được (nếu b = 2), đều thua. Nếu b = 1 thì người bắt đầu buộc phải bốc viên cuối và thua.",
                "Vậy ở đống thứ nhất: nếu b ≥ 2 thì không ai muốn là người bốc viên cuối của đống thứ nhất (vì đối thủ sẽ được bắt đầu đống "
                "thứ hai). Nếu b = 1 thì ngược lại, ai bốc viên cuối của đống thứ nhất sẽ thắng.",
                "Chiến thuật của Blanky: nếu b = 1, bốc hết a viên ngay; nếu b ≥ 2 và a ≥ 2, bốc a − 1 viên để Donny phải bốc viên cuối "
                "của đống thứ nhất (hoặc không bốc được). Chỉ khi a = 1 và b ≥ 2 Blanky mới thua. Ví dụ (tự đặt): `3 5` → Blanky."],
         explain=r'''
Hướng tư duy chứng minh Blanky luôn có cách thắng, trừ trường hợp `a = 1, b ≥ 2`: khi đó Blanky buộc phải bốc viên duy nhất
của đống thứ nhất và Donny được bắt đầu đống thứ hai với ít nhất 2 viên, là thế thắng. Kết luận này đã được kiểm chứng bằng
cách thử hết mọi ván với a, b nhỏ. Vì đáp án chỉ phụ thuộc vào hai điều kiện, chương trình chạy tức thì kể cả khi a, b tới 10^9.
Đề gốc không nói rõ thứ tự chơi hai đống và trường hợp không bốc được; ở đây quy định chơi đống thứ nhất trước và người không
bốc được thì thua (nếu cho phép "bốc ít hơn hoặc bằng" thì kết quả vẫn y hệt). Đề gốc không có ví dụ.
''',
         tests=[dict(stdin="3 5\n", stdout="Blanky\n"),
                dict(stdin="1 5\n", stdout="Donny\n"),
                dict(stdin="1 1\n", stdout="Blanky\n"),
                dict(stdin="5 1\n", stdout="Blanky\n"),
                dict(stdin="2 2\n", stdout="Blanky\n"),
                dict(stdin="1 2\n", stdout="Donny\n"),
                dict(stdin="1000000000 1000000000\n", stdout="Blanky\n"),
                dict(stdin="1 1000000000\n", stdout="Donny\n")]),

    dict(id="lr-120", num=120, part="II", topic="algo", level=3, mode="stdin",
         title="Game3112",
         statement=r'''
Donny và Blanky chơi trò chọn ngày trong một **năm nhuận** (tháng 2 có 29 ngày). Donny chọn ngày đầu tiên; sau đó hai người
luân phiên (Blanky đi tiếp). Mỗi lượt phải chọn một ngày **muộn hơn** ngày vừa được chọn, và hoặc **cùng tháng** (ngày lớn hơn),
hoặc **cùng ngày** ở một tháng sau (ngày đó phải có trong tháng ấy). Ví dụ sau 17/09 có thể chọn 28/09 hoặc 17/10.
Ai phải chọn ngày **31/12** thì thua (nếu Donny chọn ngay 31/12 ở lượt đầu thì Donny thua). Cả hai chơi tối ưu.

**Input:** một dòng chứa hai số nguyên `d m`: ngày và tháng Donny chọn ở lượt đầu (ngày hợp lệ của năm nhuận).

**Output:** tên người thắng: `Donny` hoặc `Blanky`.
''',
         samples=1,
         starter=r'''
# Gọi một ngày là "tốt" nếu người vừa chọn nó chắc chắn thắng
# Tính từ 31/12 ngược về đầu năm: ngày tốt khi mọi ngày đối thủ chọn tiếp đều không tốt
''',
         solution=r'''
d0, m0 = map(int, input().split())
so_ngay = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
# tot[m][d] = True nếu người VỪA chọn ngày d/m sẽ thắng (đối thủ đi tiếp chắc chắn thua)
tot = [[False] * 32 for _ in range(13)]
for m in range(12, 0, -1):
    for d in range(so_ngay[m - 1], 0, -1):
        if d == 31 and m == 12:
            tot[m][d] = False                  # chọn 31/12 là thua
            continue
        doi_thu_thang = False
        for dd in range(d + 1, so_ngay[m - 1] + 1):      # cùng tháng, ngày sau
            if tot[m][dd]:
                doi_thu_thang = True
        for mm in range(m + 1, 13):                      # cùng ngày, tháng sau
            if d <= so_ngay[mm - 1] and tot[mm][d]:
                doi_thu_thang = True
        tot[m][d] = not doi_thu_thang
if tot[m0][d0]:
    print("Donny")
else:
    print("Blanky")
''',
         hints=["Xét cuối năm: sau 30/12 người đi tiếp chỉ còn cách chọn 31/12 nên thua, vậy ai chọn được 30/12 là thắng. Tương tự 31/10 "
                "(tháng 11 không có ngày 31 nên chỉ còn 31/12). Ví dụ (tự đặt): Donny chọn 17/09 thì Blanky thắng.",
                "Gọi ngày X là \"tốt\" nếu người vừa chọn X chắc thắng. X tốt khi và chỉ khi **mọi** ngày đối thủ có thể chọn tiếp từ X đều "
                "không tốt (31/12 là không tốt). Các ngày đi tiếp từ X đều muộn hơn X, nên tính từ cuối năm ngược về đầu năm.",
                "Dùng mảng `tot[thang][ngay]`, duyệt tháng từ 12 về 1 và ngày từ cuối tháng về 1; với mỗi ngày xét các ngày sau cùng tháng "
                "và cùng ngày ở các tháng sau (nhớ kiểm tra ngày đó có trong tháng không). Donny thắng khi ngày đầu tiên là ngày tốt."],
         explain=r'''
Đây là kỹ thuật quy hoạch động trên trò chơi: mỗi ngày được tính sau tất cả các ngày có thể đi tiếp từ nó, nên khi xét ngày X
mọi giá trị cần dùng đều đã đúng. Kết quả cho thấy chỉ có 12 ngày tốt: 20/1, 21/2, 22/3, …, 28/9 (ngày − tháng = 19), cùng
31/10, 29/11 và 30/12. Trò chơi giống trò Nim với hai đống (số ngày còn lại trong tháng và số tháng còn lại), nên các ngày tốt
nằm gần một "đường chéo". Sách gốc không có ví dụ và mô tả input là "ngày / tháng"; ở đây input là hai số `d m`.
''',
         tests=[dict(stdin="17 9\n", stdout="Blanky\n"),
                dict(stdin="28 9\n", stdout="Donny\n"),
                dict(stdin="20 1\n", stdout="Donny\n"),
                dict(stdin="31 12\n", stdout="Blanky\n"),
                dict(stdin="30 12\n", stdout="Donny\n"),
                dict(stdin="31 10\n", stdout="Donny\n"),
                dict(stdin="29 11\n", stdout="Donny\n"),
                dict(stdin="1 1\n", stdout="Blanky\n"),
                dict(stdin="29 2\n", stdout="Blanky\n"),
                dict(stdin="21 2\n", stdout="Donny\n")]),

    dict(id="lr-121", num=121, part="II", topic="cond", level=1, mode="stdin",
         title="So sánh #1",
         statement=r'''
Cho hai số nguyên `a` và `b`. In `YES` nếu `a > b`, ngược lại in `NO`.

**Input:** một dòng chứa hai số nguyên `a b` (|a|, |b| ≤ 10^9).

**Output:** `YES` hoặc `NO`.
''',
         samples=1,
         starter=r'''
# Đọc a, b trên cùng một dòng
# So sánh và in YES hoặc NO
''',
         solution=r'''
a, b = map(int, input().split())
if a > b:
    print("YES")
else:
    print("NO")
''',
         hints=["Với `2 6`: 2 không lớn hơn 6 nên in NO.",
                "Đọc hai số trên cùng một dòng bằng `map(int, input().split())`, rồi dùng `if a > b`.",
                "Khi a = b thì cũng in NO (vì a không lớn hơn b). Nhớ đổi sang `int`: so sánh hai chuỗi `\"10\" > \"9\"` cho kết quả sai."],
         explain=r'''
Một câu lệnh `if / else` là đủ. Hai bẫy thường gặp: quên trường hợp bằng nhau (phải in NO) và so sánh chuỗi thay vì số:
chuỗi so sánh theo từng ký tự nên `"10" > "9"` là `False`, trong khi `10 > 9` là `True`.
''',
         tests=[dict(stdin="2 6\n", stdout="NO\n"),
                dict(stdin="6 2\n", stdout="YES\n"),
                dict(stdin="5 5\n", stdout="NO\n"),
                dict(stdin="-3 -7\n", stdout="YES\n"),
                dict(stdin="10 9\n", stdout="YES\n"),
                dict(stdin="-1000000000 1000000000\n", stdout="NO\n")]),

    dict(id="lr-122", num=122, part="II", topic="cond", level=1, mode="stdin",
         title="So sánh #2",
         statement=r'''
Cho hai số nguyên `a` và `b`. Nếu hai số bằng nhau, in `a = b`; ngược lại in `a != b` (thay `a`, `b` bằng giá trị đã nhập).

**Input:** một dòng chứa hai số nguyên `a b` (|a|, |b| ≤ 10^9).

**Output:** một dòng như mô tả, các phần cách nhau đúng một dấu cách.
''',
         samples=2,
         starter=r'''
# Đọc a, b
# In theo mẫu "a = b" hoặc "a != b" với giá trị thật của a, b
''',
         solution=r'''
a, b = map(int, input().split())
if a == b:
    print(a, "=", b)
else:
    print(a, "!=", b)
''',
         hints=["Với `2 6` in `2 != 6`; với `10 10` in `10 = 10`.",
                "Dùng `if a == b` (hai dấu bằng để so sánh). `print(a, \"=\", b)` tự chèn một dấu cách giữa các phần.",
                "Có thể dùng f-string: `print(f\"{a} != {b}\")`. Chú ý đúng khoảng trắng hai bên dấu so sánh."],
         explain=r'''
`print` với nhiều đối số tự ngăn cách bằng một dấu cách, nên `print(a, "=", b)` cho đúng `10 = 10`. Lỗi hay gặp: dùng `=`
thay vì `==` trong điều kiện (lỗi cú pháp trong Python), hoặc in thiếu/thừa dấu cách quanh `=`, `!=` làm sai định dạng.
''',
         tests=[dict(stdin="2 6\n", stdout="2 != 6\n"),
                dict(stdin="10 10\n", stdout="10 = 10\n"),
                dict(stdin="-5 5\n", stdout="-5 != 5\n"),
                dict(stdin="0 0\n", stdout="0 = 0\n"),
                dict(stdin="7 3\n", stdout="7 != 3\n"),
                dict(stdin="-1000000000 -1000000000\n", stdout="-1000000000 = -1000000000\n")]),

    dict(id="lr-123", num=123, part="II", topic="cond", level=1, mode="stdin",
         title="Max min",
         statement=r'''
Cho 3 số nguyên `a, b, c`. In giá trị nhỏ nhất và giá trị lớn nhất của chúng.

**Input:** một dòng chứa 3 số nguyên `a b c` (|a|, |b|, |c| ≤ 10^9).

**Output:** giá trị nhỏ nhất và giá trị lớn nhất, cách nhau một dấu cách.
''',
         samples=2,
         starter=r'''
# Đọc 3 số
# Tìm số nhỏ nhất và lớn nhất (bằng if hoặc min/max) rồi in ra
''',
         solution=r'''
a, b, c = map(int, input().split())
nho = a
if b < nho:
    nho = b
if c < nho:
    nho = c
lon = a
if b > lon:
    lon = b
if c > lon:
    lon = c
print(nho, lon)
''',
         hints=["Với `2 6 5`: nhỏ nhất là 2, lớn nhất là 6, in `2 6`.",
                "Giả sử số nhỏ nhất là a, rồi lần lượt so với b và c, gặp số nhỏ hơn thì cập nhật. Làm tương tự cho số lớn nhất.",
                "Python có sẵn `min(a, b, c)` và `max(a, b, c)`. Nếu tự viết, đừng khởi tạo bằng 0 vì các số có thể đều âm."],
         explain=r'''
Mẫu "giả sử rồi cập nhật" là nền tảng cho các bài tìm min/max trên dãy sau này. Khởi tạo bằng chính phần tử đầu tiên
(không phải 0) giúp lời giải đúng cả khi mọi số đều âm hoặc đều dương lớn. Khi ba số bằng nhau, cả hai giá trị đều bằng
số đó, như ví dụ `3 3 3`. Cách ngắn hơn: `print(min(a, b, c), max(a, b, c))`.
''',
         tests=[dict(stdin="2 6 5\n", stdout="2 6\n"),
                dict(stdin="3 3 3\n", stdout="3 3\n"),
                dict(stdin="-1 -5 -3\n", stdout="-5 -1\n"),
                dict(stdin="9 1 9\n", stdout="1 9\n"),
                dict(stdin="1000000000 -1000000000 0\n", stdout="-1000000000 1000000000\n"),
                dict(stdin="4 7 1\n", stdout="1 7\n")]),

    dict(id="lr-124", num=124, part="II", topic="cond", level=1, mode="stdin",
         title="Xếp loại học sinh",
         statement=r'''
Cô giáo cần xếp loại học sinh theo điểm trung bình. Điểm hợp lệ nằm trong đoạn [0, 10]:
- điểm ≥ 9: in `A+`;
- điểm ≥ 8: in `A`;
- điểm ≥ 7: in `B`;
- điểm ≥ 6: in `C`;
- điểm ≥ 5: in `D`;
- điểm < 5: in `E`.

Nếu điểm không hợp lệ (lớn hơn 10) thì in `-1`. Bài có nhiều test.

**Input:** dòng đầu chứa số test `t` (0 < t < 1000). `t` dòng tiếp theo, mỗi dòng chứa điểm của một học sinh
(số thực, 0 ≤ điểm ≤ 100).

**Output:** `t` dòng, mỗi dòng là xếp loại tương ứng.
''',
         samples=2,
         starter=r'''
# Đọc t, rồi lặp t lần: đọc điểm (số thực)
# Dùng chuỗi if / elif xét từ mức cao xuống thấp; điểm ngoài [0, 10] in -1
''',
         solution=r'''
t = int(input())
for _ in range(t):
    diem = float(input())
    if diem < 0 or diem > 10:
        print(-1)
    elif diem >= 9:
        print("A+")
    elif diem >= 8:
        print("A")
    elif diem >= 7:
        print("B")
    elif diem >= 6:
        print("C")
    elif diem >= 5:
        print("D")
    else:
        print("E")
''',
         hints=["Ví dụ 1 có 3 học sinh: 6.5 → C, 10 → A+, 1 → E. Ví dụ 2 có điểm 100 không hợp lệ nên in -1.",
                "Đọc t, rồi vòng lặp `for` t lần; mỗi lần đọc điểm bằng `float(input())` vì điểm có thể là số thập phân.",
                "Kiểm tra điểm không hợp lệ trước, rồi xét từ mức cao xuống thấp bằng `elif`: nhánh `>= 9` phải đứng trước `>= 8`, "
                "nếu không điểm 9.5 sẽ bị xếp loại A."],
         explain=r'''
Chuỗi `if / elif` dừng ở nhánh đúng đầu tiên, nên xét từ ngưỡng cao xuống thấp thì mỗi nhánh tự động hiểu là "≥ ngưỡng này
và < ngưỡng trước". Phải dùng `float` vì điểm như 6.5 hay 8.75 không đọc được bằng `int`. Lỗi hay gặp: đặt kiểm tra `> 10` ở cuối
(điểm 100 rơi vào nhánh A+), hoặc dùng `> 9` thay cho `>= 9` làm điểm 9 bị xếp sai.
''',
         tests=[dict(stdin="3\n6.5\n10\n1\n", stdout="C\nA+\nE\n"),
                dict(stdin="5\n1\n3\n5\n7\n100\n", stdout="E\nE\nD\nB\n-1\n"),
                dict(stdin="7\n9\n8\n7\n6\n5\n4.99\n0\n", stdout="A+\nA\nB\nC\nD\nE\nE\n"),
                dict(stdin="2\n10.5\n0\n", stdout="-1\nE\n"),
                dict(stdin="1\n8.75\n", stdout="A\n"),
                dict(stdin="4\n9.99\n7.5\n5.01\n100\n", stdout="A+\nB\nD\n-1\n")]),
]

PROBLEMS += [
    dict(id="lr-125", num=125, part="II", topic="cond", level=2, mode="stdin",
         title="Giải phương trình",
         statement=r'''
Giải phương trình bậc hai `a·x² + b·x + c = 0` (khi `a = 0` thì đó là phương trình bậc nhất `b·x + c = 0`).

**Input:** một dòng chứa 3 số thực `a b c` (−1000 ≤ a, b, c ≤ 1000, không quá 2 chữ số thập phân). Dữ liệu đảm bảo
không có trường hợp `a = b = c = 0`.

**Output:** tất cả các nghiệm **phân biệt** theo thứ tự từ bé đến lớn, mỗi nghiệm làm tròn đến **2 chữ số thập phân**,
cách nhau một dấu cách (nghiệm làm tròn thành 0 thì in `0.00`, không in `-0.00`). Nếu phương trình vô nghiệm, in `No solution`.
''',
         samples=3,
         starter=r'''
# a = 0: phương trình bậc nhất; a khác 0: tính delta = b^2 - 4ac
# delta < 0: vô nghiệm; delta = 0: nghiệm kép; delta > 0: hai nghiệm, in theo thứ tự tăng dần
''',
         solution=r'''
import math

a, b, c = map(float, input().split())


def dep(v):
    s = f"{v:.2f}"
    return "0.00" if s == "-0.00" else s


if a == 0:
    if b == 0:
        print("No solution")           # 0x + c = 0 với c khác 0
    else:
        print(dep(-c / b))
else:
    delta = b * b - 4 * a * c
    if delta < -1e-7:
        print("No solution")
    elif delta <= 1e-7:                  # coi như delta = 0: nghiệm kép
        print(dep(-b / (2 * a)))
    else:
        x1 = (-b - math.sqrt(delta)) / (2 * a)
        x2 = (-b + math.sqrt(delta)) / (2 * a)
        print(dep(min(x1, x2)), dep(max(x1, x2)))
''',
         hints=["Ví dụ: 2x² + 3x + 4 có delta = 9 − 32 < 0 nên vô nghiệm; x² − 5x + 6 có hai nghiệm 2 và 3, in `2.00 3.00`.",
                "Xét a = 0 riêng (phương trình bậc nhất, nếu b cũng bằng 0 thì vô nghiệm). Với a ≠ 0 tính delta = b² − 4ac rồi chia ba "
                "trường hợp delta < 0, delta = 0, delta > 0.",
                "Bẫy: khi a < 0 thì nghiệm có dấu `+√delta` lại nhỏ hơn, nên hãy dùng `min`/`max` để in đúng thứ tự. So sánh delta với 0 "
                "bằng một sai số nhỏ (ví dụ 1e-7) vì số thực như 0.2·0.2 − 4·0.01·1 có thể ra 6.9e-18 thay vì 0. In bằng `f\"{x:.2f}\"`."],
         explain=r'''
Phân chia theo a rồi theo dấu delta bao phủ mọi trường hợp; nghiệm kép chỉ in một lần vì đề yêu cầu các nghiệm phân biệt.
Vì đầu vào có tối đa 2 chữ số thập phân, delta đúng (nếu khác 0) có trị tuyệt đối ít nhất 0,0001, nên ngưỡng 1e-7 vừa đủ nhỏ để
không nhầm, vừa đủ lớn để bù sai số số thực. **Ví dụ thứ hai trong sách in `2 3`**, trái với yêu cầu làm tròn đến 2 chữ số
thập phân của chính đề (ví dụ thứ ba in `-4.30 -0.45`), nên ở đây ví dụ được sửa thành `2.00 3.00`. Đề gốc không nói trường hợp
vô số nghiệm; ở đây dữ liệu đảm bảo không có a = b = c = 0.
''',
         tests=[dict(stdin="2 3 4\n", stdout="No solution\n"),
                dict(stdin="1 -5 6\n", stdout="2.00 3.00\n"),
                dict(stdin="1.2 5.7 2.3\n", stdout="-4.30 -0.45\n"),
                dict(stdin="1 -2 1\n", stdout="1.00\n"),
                dict(stdin="0 2 -3\n", stdout="1.50\n"),
                dict(stdin="0 0 5\n", stdout="No solution\n"),
                dict(stdin="-1 0 4\n", stdout="-2.00 2.00\n"),
                dict(stdin="1 0 0\n", stdout="0.00\n"),
                dict(stdin="0.01 0.2 1\n", stdout="-10.00\n"),
                dict(stdin="-1000 999.99 1000\n", stdout="-0.62 1.62\n")]),

    dict(id="lr-126", num=126, part="II", topic="func", level=2, mode="stdin",
         title="Nguyên tố",
         statement=r'''
Cho số nguyên dương `n` và một dãy `m` số `a1, a2, ..., am`. Với mỗi `ai`, hãy kiểm tra `ai` có phải là **ước nguyên tố**
của `n` không (tức `ai` là số nguyên tố và `n` chia hết cho `ai`).

**Input:** dòng đầu chứa hai số nguyên `n m` (0 < n, m ≤ 100). `m` dòng tiếp theo, mỗi dòng chứa một số nguyên `ai`
(1 ≤ ai ≤ 1000).

**Output:** `m` dòng, dòng thứ `i` là `YES` nếu `ai` là ước nguyên tố của `n`, ngược lại là `NO`.
''',
         samples=3,
         starter=r'''
# Viết hàm kiểm tra số nguyên tố
# Với mỗi ai: in YES nếu ai nguyên tố và n % ai == 0, ngược lại in NO
''',
         solution=r'''
def la_nguyen_to(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


n, m = map(int, input().split())
for _ in range(m):
    a = int(input())
    if la_nguyen_to(a) and n % a == 0:
        print("YES")
    else:
        print("NO")
''',
         hints=["Ví dụ 1: n = 12 = 2²·3. Trong các số 1, 2, 3, 4, 5 chỉ có 2 và 3 là ước nguyên tố (1 không nguyên tố, 4 là ước nhưng "
                "không nguyên tố, 5 không phải ước), nên in NO, YES, YES, NO, NO.",
                "Mỗi số cần thỏa hai điều kiện cùng lúc: là số nguyên tố, và là ước của n (`n % a == 0`).",
                "Viết hàm `la_nguyen_to(x)` thử chia từ 2 tới √x; nhớ trả về False cho x < 2. Đọc m số bằng vòng lặp, mỗi số một dòng."],
         explain=r'''
Ghép hai điều kiện bằng `and` cho đúng định nghĩa ước nguyên tố. Hàm kiểm tra nguyên tố chỉ cần thử các ước tới √x vì nếu
x = p·q với p ≤ q thì p ≤ √x. Đặt `la_nguyen_to(a)` trước `n % a == 0` cũng an toàn hơn: nhờ cơ chế "đoản mạch" của `and`,
phép chia không được thực hiện khi điều kiện đầu đã sai. Lỗi hay gặp: coi 1 là số nguyên tố, hoặc chỉ kiểm tra `n % a == 0`
(khi đó 4 và 6 sẽ bị in YES).
''',
         tests=[dict(stdin="12 5\n1\n2\n3\n4\n5\n", stdout="NO\nYES\nYES\nNO\nNO\n"),
                dict(stdin="13 2\n2\n5\n", stdout="NO\nNO\n"),
                dict(stdin="18 3\n3\n6\n2\n", stdout="YES\nNO\nYES\n"),
                dict(stdin="1 3\n1\n2\n3\n", stdout="NO\nNO\nNO\n"),
                dict(stdin="100 4\n2\n5\n10\n25\n", stdout="YES\nYES\nNO\nNO\n"),
                dict(stdin="97 2\n97\n1\n", stdout="YES\nNO\n"),
                dict(stdin="60 6\n2\n3\n4\n5\n7\n997\n", stdout="YES\nYES\nNO\nYES\nNO\nNO\n")]),

    dict(id="lr-127", num=127, part="II", topic="cond", level=1, mode="stdin",
         title="Number ten",
         statement=r'''
Cho hai số nguyên `a, b`. Hãy kiểm tra tích `a·b` có chia hết cho 10 không.

**Input:** một dòng chứa hai số nguyên `a b` (0 ≤ a, b ≤ 100).

**Output:** `1` nếu `a·b` chia hết cho 10, ngược lại in `0`.
''',
         samples=2,
         starter=r'''
# Đọc a, b
# Kiểm tra (a * b) % 10 == 0
''',
         solution=r'''
a, b = map(int, input().split())
if (a * b) % 10 == 0:
    print(1)
else:
    print(0)
''',
         hints=["5·2 = 10 chia hết cho 10 nên in 1; 12·3 = 36 không chia hết nên in 0.",
                "Một số chia hết cho 10 khi chia cho 10 dư 0: dùng phép `%`.",
                "Đừng quên số 0: 0 chia hết cho mọi số khác 0, nên nếu a hoặc b bằng 0 thì in 1."],
         explain=r'''
`(a * b) % 10 == 0` kiểm tra trực tiếp định nghĩa chia hết; với a, b ≤ 100 tích không quá 10000 nên không có vấn đề tràn số
(trong Python cũng không bao giờ tràn). Trường hợp có số 0 cho tích bằng 0, chia hết cho 10. Cách nghĩ khác: tích chia hết cho
10 khi trong các thừa số có đủ thừa số nguyên tố 2 và 5.
''',
         tests=[dict(stdin="5 2\n", stdout="1\n"),
                dict(stdin="12 3\n", stdout="0\n"),
                dict(stdin="0 7\n", stdout="1\n"),
                dict(stdin="0 0\n", stdout="1\n"),
                dict(stdin="25 4\n", stdout="1\n"),
                dict(stdin="15 3\n", stdout="0\n"),
                dict(stdin="100 1\n", stdout="1\n")]),

    dict(id="lr-128", num=128, part="II", topic="cond", level=1, mode="stdin",
         title="Có nên học đều",
         statement=r'''
Cho điểm 3 môn Toán, Lý, Hóa của một học sinh. Học sinh **đậu** nếu tổng điểm ≥ 15 và không có môn nào dưới 4.
Nếu đậu và cả ba môn đều **lớn hơn 5** thì in `Excellent`; đậu nhưng không như vậy thì in `Medium`; không đậu thì in `Fail`.

Bài có nhiều test: đọc đến hết dữ liệu.

**Input:** gồm nhiều dòng, mỗi dòng chứa 3 số nguyên `a b c` (0 ≤ a, b, c ≤ 10) là điểm của một học sinh.

**Output:** với mỗi dòng input, in một dòng kết quả.
''',
         samples=4,
         starter=r'''
# import sys rồi đọc từng dòng bằng for line in sys.stdin
# Xét điều kiện đậu trước, sau đó mới xét Excellent / Medium
''',
         solution=r'''
import sys

for line in sys.stdin:
    if line.strip() == "":
        continue
    a, b, c = map(int, line.split())
    if a + b + c >= 15 and min(a, b, c) >= 4:      # đậu
        if min(a, b, c) > 5:
            print("Excellent")
        else:
            print("Medium")
    else:
        print("Fail")
''',
         hints=["`10 10 10` đậu và mọi môn > 5 nên Excellent; `4 6 7` đậu (tổng 17, không môn nào dưới 4) nhưng có môn 4 nên Medium; "
                "`9 8 2` tổng 19 nhưng môn Hóa 2 điểm (dưới 4) nên không đậu: Fail.",
                "Viết điều kiện đậu: `a + b + c >= 15 and min(a, b, c) >= 4`. Trong nhánh đậu mới phân biệt Excellent (`min > 5`) và Medium.",
                "Bài nhiều test, không cho trước số dòng: dùng `for line in sys.stdin:` và bỏ qua dòng trống. "
                "Chú ý \"dưới 4\" nghĩa là < 4, nên điểm 4 vẫn được; \"lớn hơn 5\" nghĩa là > 5, nên điểm 5 không đủ Excellent."],
         explain=r'''
Lồng điều kiện theo đúng cấu trúc của đề (đậu → Excellent/Medium, không đậu → Fail) giúp không bỏ sót trường hợp. Dùng
`min(a, b, c)` để diễn đạt "không môn nào dưới 4" và "mọi môn lớn hơn 5" gọn gàng. **Ví dụ thứ tư trong sách (`9 8 2`) in
`Medium`**, trái với điều kiện "không có môn nào dưới 4" của chính đề, nên ở đây ví dụ được sửa thành `Fail`. Đọc bằng
`sys.stdin` giúp xử lý số dòng tùy ý mà không gặp lỗi EOFError.
''',
         tests=[dict(stdin="10 10 10\n", stdout="Excellent\n"),
                dict(stdin="1 2 3\n", stdout="Fail\n"),
                dict(stdin="4 6 7\n", stdout="Medium\n"),
                dict(stdin="9 8 2\n", stdout="Fail\n"),
                dict(stdin="6 6 6\n5 5 5\n4 4 7\n3 6 6\n10 10 3\n", stdout="Excellent\nMedium\nMedium\nFail\nFail\n"),
                dict(stdin="0 0 0\n", stdout="Fail\n"),
                dict(stdin="10 10 10\n1 2 3\n4 6 7\n9 8 2\n6 9 4\n", stdout="Excellent\nFail\nMedium\nFail\nMedium\n"),
                dict(stdin="5 5 4\n6 6 5\n", stdout="Fail\nMedium\n")]),

    dict(id="lr-129", num=129, part="II", topic="cond", level=1, mode="stdin",
         title="Good",
         statement=r'''
Cho một số nguyên `n`. Nếu `n` là số nguyên tố thì in `Good`, dòng tiếp theo in số chữ số của `n`.
Các trường hợp còn lại in `Bad`.

**Input:** một dòng chứa số nguyên `n` (0 ≤ n ≤ 1000).

**Output:** như mô tả.
''',
         samples=3,
         starter=r'''
# Kiểm tra n có phải số nguyên tố không (nhớ n < 2)
# Nếu có: in Good rồi in số chữ số của n; ngược lại in Bad
''',
         solution=r'''
n = int(input())
nguyen_to = n >= 2
for i in range(2, n):
    if n % i == 0:
        nguyen_to = False
        break
if nguyen_to:
    print("Good")
    print(len(str(n)))      # số chữ số
else:
    print("Bad")
''',
         hints=["19 là số nguyên tố có 2 chữ số nên in `Good` rồi `2`; 102 chia hết cho 2 nên in `Bad`.",
                "Kiểm tra nguyên tố: n ≥ 2 và không chia hết cho số nào từ 2 đến n − 1 (hoặc đến √n).",
                "Số chữ số có thể tính bằng `len(str(n))` hoặc chia dần cho 10. Nhớ in `Good` và số chữ số trên **hai dòng**."],
         explain=r'''
Biến cờ `nguyen_to` khởi tạo bằng `n >= 2` nên 0 và 1 tự động là Bad; vòng lặp tìm ước và đặt cờ thành False khi gặp.
Với n ≤ 1000, thử chia đến n − 1 vẫn rất nhanh; muốn nhanh hơn thì dừng ở √n. `len(str(n))` là cách đếm chữ số gọn nhất
trong Python. Lỗi hay gặp: in `Good 2` trên cùng một dòng, hoặc coi 1 là số nguyên tố.
''',
         tests=[dict(stdin="19\n", stdout="Good\n2\n"),
                dict(stdin="139\n", stdout="Good\n3\n"),
                dict(stdin="102\n", stdout="Bad\n"),
                dict(stdin="0\n", stdout="Bad\n"),
                dict(stdin="1\n", stdout="Bad\n"),
                dict(stdin="2\n", stdout="Good\n1\n"),
                dict(stdin="997\n", stdout="Good\n3\n"),
                dict(stdin="1000\n", stdout="Bad\n")]),

    dict(id="lr-130", num=130, part="II", topic="cond", level=1, mode="stdin",
         title="Cộng trừ nhân chia",
         statement=r'''
Cho hai số thực `a, b` và một ký tự phép toán `c` là một trong `+`, `-`, `*`, `/`. Hãy in kết quả của `a c b`,
làm tròn đến **2 chữ số thập phân** (kết quả làm tròn thành 0 thì in `0.00`, không in `-0.00`).

**Input:** một dòng chứa `a b c`, cách nhau một dấu cách (|a|, |b| ≤ 1000; khi `c` là `/` thì b ≠ 0).

**Output:** kết quả phép tính với đúng 2 chữ số thập phân.
''',
         samples=2,
         starter=r'''
# Tách dòng thành 3 phần: a, b (đổi sang float) và ký tự phép toán
# Dùng if / elif theo ký tự rồi in với 2 chữ số thập phân
''',
         solution=r'''
a, b, c = input().split()
a = float(a)
b = float(b)
if c == "+":
    kq = a + b
elif c == "-":
    kq = a - b
elif c == "*":
    kq = a * b
else:
    kq = a / b
s = f"{kq:.2f}"
if s == "-0.00":
    s = "0.00"
print(s)
''',
         hints=["`12.3 44.5 /` cho 12.3 / 44.5 = 0.2764..., làm tròn thành `0.28`. `12 43 +` cho 55, in `55.00`.",
                "Đọc cả dòng rồi `split()` thành 3 phần; hai phần đầu đổi sang `float`, phần thứ ba giữ nguyên là chuỗi để so sánh.",
                "Dùng `if c == \"+\"`, `elif c == \"-\"`, ... rồi in bằng `f\"{kq:.2f}\"`. Python có thể in `-0.00` (ví dụ `0 * -5`), "
                "nên đổi thành `0.00` như đề yêu cầu."],
         explain=r'''
Không thể dùng `map(float, ...)` cho cả dòng vì phần thứ ba là ký tự, nên tách chuỗi trước rồi đổi từng phần. Python không có
`switch-case` như C; chuỗi `if / elif` theo ký tự là cách tự nhiên. **Ví dụ thứ nhất trong sách in `55`**, trong khi đề yêu cầu
làm tròn đến 2 chữ số thập phân (như `printf("%.2f")` trong C), nên ở đây ví dụ được sửa thành `55.00`. Định dạng `:.2f` tự làm tròn,
không cần gọi `round` trước.
''',
         tests=[dict(stdin="12 43 +\n", stdout="55.00\n"),
                dict(stdin="12.3 44.5 /\n", stdout="0.28\n"),
                dict(stdin="5 7.5 -\n", stdout="-2.50\n"),
                dict(stdin="-3.5 2 *\n", stdout="-7.00\n"),
                dict(stdin="1000 -1000 *\n", stdout="-1000000.00\n"),
                dict(stdin="0 -5 *\n", stdout="0.00\n"),
                dict(stdin="10 3 /\n", stdout="3.33\n"),
                dict(stdin="-2 3 /\n", stdout="-0.67\n")]),

    dict(id="lr-131", num=131, part="II", topic="list", level=2, mode="stdin",
         title="Vượt thác",
         statement=r'''
X và Y chơi một trò chơi có `n` màn, đánh số từ 1 đến `n`. X vượt qua được `p` màn, Y vượt qua được `q` màn. Hai người hợp tác
thì vượt được một màn nếu ít nhất một người vượt được màn đó. Hỏi khi hợp tác, X và Y có vượt qua được toàn bộ trò chơi không.

**Input:** dòng 1 chứa `n` (1 ≤ n ≤ 100). Dòng 2 bắt đầu bằng `p` (0 ≤ p ≤ n), tiếp theo là `p` số nguyên phân biệt
(từ 1 đến n): các màn X vượt được. Dòng 3 bắt đầu bằng `q` (0 ≤ q ≤ n), tiếp theo là `q` số nguyên phân biệt: các màn Y vượt được.

**Output:** `WIN` nếu vượt được tất cả các màn, ngược lại in `LOSE`.
''',
         samples=2,
         starter=r'''
# Đọc hai dòng thành list, bỏ số đầu tiên (p hoặc q)
# Kiểm tra mọi màn từ 1 đến n có nằm trong ít nhất một list không
''',
         solution=r'''
n = int(input())
x = list(map(int, input().split()))[1:]     # bỏ số p ở đầu dòng
y = list(map(int, input().split()))[1:]     # bỏ số q ở đầu dòng
thang = True
for man in range(1, n + 1):
    if man not in x and man not in y:
        thang = False
if thang:
    print("WIN")
else:
    print("LOSE")
''',
         hints=["Ví dụ 1: X qua được màn 1, 2, 3; Y qua được màn 2, 4. Gộp lại đủ 1, 2, 3, 4 nên WIN. Ở ví dụ 2 không ai qua được màn 4 nên LOSE.",
                "Số đầu tiên của dòng 2 và dòng 3 là số lượng (p, q), không phải số hiệu màn: hãy bỏ nó đi bằng `[1:]`.",
                "Duyệt từng màn từ 1 đến n và kiểm tra `man in x or man in y`; chỉ cần một màn không ai qua là LOSE. Cách khác: "
                "gộp hai list thành tập hợp `set(x) | set(y)` rồi xem có đủ n phần tử không. Chú ý dòng có p = 0 chỉ chứa đúng số 0."],
         explain=r'''
Màn nào cũng phải có ít nhất một người vượt được, nên kiểm tra lần lượt từng màn là đúng định nghĩa. Bỏ phần tử đầu bằng
`[1:]` xử lý luôn trường hợp p = 0 (list rỗng). Lỗi hay gặp: quên bỏ số p, q ở đầu dòng (khi đó con số này có thể bị coi nhầm là
một màn), hoặc chỉ so sánh `p + q >= n` (sai khi hai người qua trùng màn, như ví dụ 2).
''',
         tests=[dict(stdin="4\n3 1 2 3\n2 2 4\n", stdout="WIN\n"),
                dict(stdin="4\n3 1 2 3\n2 2 3\n", stdout="LOSE\n"),
                dict(stdin="1\n0\n1 1\n", stdout="WIN\n"),
                dict(stdin="3\n0\n0\n", stdout="LOSE\n"),
                dict(stdin="5\n5 1 2 3 4 5\n0\n", stdout="WIN\n"),
                dict(stdin="5\n2 1 3\n2 2 4\n", stdout="LOSE\n"),
                dict(stdin="6\n3 6 4 2\n3 5 3 1\n", stdout="WIN\n")]),

    dict(id="lr-132", num=132, part="II", topic="cond", level=2, mode="stdin",
         title="Number nhảm",
         statement=r'''
Tuali rất thích các con số và đố các em: cho hai số `a` và `b`, nếu **ước chung lớn nhất** của `a` và `b` là số nguyên tố thì
in `yes`, ngược lại in `no`.

**Input:** một dòng chứa hai số nguyên `a b` (0 ≤ a, b ≤ 1000).

**Output:** `yes` hoặc `no`.
''',
         samples=1,
         starter=r'''
# Tính ước chung lớn nhất g của a và b (thuật toán Euclid hoặc math.gcd)
# Kiểm tra g có phải số nguyên tố không
''',
         solution=r'''
import math

a, b = map(int, input().split())
g = math.gcd(a, b)          # gcd(0, 0) = 0, gcd(0, b) = b
nguyen_to = g >= 2
for i in range(2, g):
    if g % i == 0:
        nguyen_to = False
        break
if nguyen_to:
    print("yes")
else:
    print("no")
''',
         hints=["Với `3 12`: ước chung lớn nhất là 3, là số nguyên tố, nên in `yes`. Với `12 18` thì ƯCLN là 6, không nguyên tố.",
                "Bài gồm hai bước: tính ƯCLN g (có `math.gcd`, hoặc tự viết thuật toán Euclid: thay (a, b) bằng (b, a % b) cho tới khi b = 0), "
                "rồi kiểm tra g có nguyên tố không.",
                "Chú ý trường hợp có số 0: ƯCLN(0, b) = b, còn ƯCLN(0, 0) = 0 không phải số nguyên tố. Số 1 cũng không nguyên tố."],
         explain=r'''
`math.gcd` xử lý đúng cả khi có số 0 (`gcd(0, 7) = 7`, `gcd(0, 0) = 0`), và cờ `nguyen_to = g >= 2` loại luôn các giá trị 0, 1.
Thuật toán Euclid dựa trên tính chất ƯCLN(a, b) = ƯCLN(b, a mod b), chạy rất nhanh. Lỗi hay gặp: tìm ƯCLN bằng cách thử mọi số
từ 1 đến min(a, b) rồi bị sai khi một số bằng 0 (min bằng 0 nên vòng lặp không chạy), hoặc in `Yes`/`YES` thay vì `yes`.
''',
         tests=[dict(stdin="3 12\n", stdout="yes\n"),
                dict(stdin="12 18\n", stdout="no\n"),
                dict(stdin="0 0\n", stdout="no\n"),
                dict(stdin="0 7\n", stdout="yes\n"),
                dict(stdin="1 1\n", stdout="no\n"),
                dict(stdin="1000 1000\n", stdout="no\n"),
                dict(stdin="13 26\n", stdout="yes\n"),
                dict(stdin="997 0\n", stdout="yes\n")]),
]
