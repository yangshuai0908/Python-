# 类型注解---->未指定类型注释
a = 589
score = 95.8
hobby = "python"
flag = True
pic = None

names = ["a", "b", "c"]
phones = ["13111111111", "2222222222", "3333333333", "4444444444"]
options = {"count": 2, "total": 10}
goods = ("手机", 6900, 1)

# 变量定义--------->指定类型注释
a2: int = 596
score2: float = 59.6
hobby2: str = "python"
flag2: bool = True
pic2: None = None

names2: list[str | int] = ["a", "b", "c"]
phones2: set[str] = {"13111111111", "2222222222", "3333333333", "4444444444"}
options2: dict[str, int] = {"count": 2, "total": 10}
goods2: tuple[str, int, int] = ("手机", 6999, 1)

names2.append(5)
