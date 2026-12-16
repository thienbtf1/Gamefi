v=dict(wheat=42,carrot=49,rice=53,tomato=72,corn=80,egg=70,milk=105,WF=275,CF=320,RF=345,CornF=520,cream=260,bread=715,cookies=590,cornbread=855,leaves=8)
orders=[
("11/12 18:40 O1",{"CF":2,"RF":2,"WF":3},2693),
("11/12 18:40 O2",{"wheat":18,"RF":2,"WF":3},2838),
("11/12 18:40 O3",{"wheat":18,"CF":2,"WF":3},2776),
("11/12 22:13 O1",{"rice":14,"WF":3,"CF":2},2758),
("11/12 22:13 O3",{"WF":3,"CF":2,"cream":3},2245),
("12/12 08:01 O2",{"milk":8,"WF":3,"carrot":16},2449),
("13/12 00:04 O1",{"CF":3,"milk":8,"tomato":11},2592),
("13/12 00:04 O2",{"RF":2,"CF":3,"WF":3},2475),
("13/12 00:04 O3",{"RF":2,"rice":15,"WF":3},2310),
("14/12 15:24 O1",{"milk":8,"tomato":12,"wheat":21},2586),
("14/12 15:24 O2",{"cream":4,"CF":3,"corn":12,"RF":3},3995),
("14/12 15:24 O3",{"WF":3,"carrot":19,"tomato":13,"cream":4},3732),
("14/12 20:08 O1",{"CF":3,"bread":1,"cream":4,"RF":3},3750),
("14/12 20:08 O2",{"corn":12,"cookies":2,"WF":3,"wheat":22},3889),
("14/12 20:08 O3",{"bread":1,"CF":3,"cornbread":1,"CornF":2},3570),
("15/12 04:01 O1",{"egg":13,"bread":1,"WF":3,"tomato":13},3386),
("15/12 04:01 O2",{"carrot":19,"cornbread":1,"tomato":13,"rice":17},3623),
("15/12 04:01 O3",{"cornbread":1,"egg":13,"WF":3,"bread":1},3305),
("Task cream",{"cream":2},520),("Task cornflour",{"CornF":2},1040),("Task WF",{"WF":4},1100),
("Task tomato",{"tomato":14},1008),("Task RF",{"RF":2},690),("Task corn",{"corn":10},800),
("Task leaves",{"leaves":8},64),("Task milk",{"milk":5},525),
("16/12 02:47 O1",{"cookies":2,"CornF":2,"CF":3,"milk":9},4125),
("16/12 02:47 O2",{"RF":3,"cornbread":1,"bread":1,"wheat":24},3613),
("16/12 02:47 O3",{"WF":4,"wheat":24,"egg":14,"CornF":2},4128),
("Task bread 15/12",{"bread":4},2860),("Task cookies 15/12",{"cookies":2},1180),("Task cream 15/12",{"cream":2},520),
]
for n,o,r in orders:
    s=sum(v[k]*q for k,q in o.items())
    print(f"{n:18} tính={s:5} thật={r:5} tỷ lệ={r/s:.3f}")
