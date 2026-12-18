"""对比导入整个模块和只导入一个函数的写法。"""

if __package__:
    from . import case_learning
    from .case_learning import create_case
else:
    import case_learning
    from case_learning import create_case

if __name__ == "__main__":
    print(case_learning.create_case(10001))
    print(create_case(10001))
