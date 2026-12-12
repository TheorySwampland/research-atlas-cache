# 任意实方向上的模不一定径向增加

本端 ising-c4-09。这里记录[实场模比较](deform/modulus.md)的一种失效加强。取两站一边，$J=\log3$，正虚窗
$$
                 v=(\arctan 9,\arctan(1/9)).
$$
因 $v_1+v_2=\pi/2$，$M(sv)>0$ 对 $0\le s\le1$ 成立。同号自旋即使在最后一点余弦为零，异号自旋仍严格为正。取有号真实方向 $h=(2,-3)$。有
$$
 \left.\frac d{dt}\log|Z(t h+\mathrm i v)|\right|_{t=(\log 2)/2}<0 .
$$

计算时对 $a,b=\pm1$ 取
$$
 u_{ab}=9^{\mathbf1_{a=b}}\,
    2^{(a+1)+3(1-b)/2}\,[\,9(1-ab)+\mathrm i(81 a+b)\,].
$$
它与这两自旋的复权只差同一正常数。求和得 $A=\sum u_{ab}=594-472\mathrm i$，$B=\sum(2a-3b)u_{ab}=2790+4344\mathrm i$。所求导数是 $\Re(B/A)$，分子按 $|A|^2$ 清分母后为 $594\cdot2790-472\cdot4344<0$。用 [outward.py](test/outward.py) 先找候选，再取上述整数例核验。脚本的根网格不足以证明在第一正根前，只取手算结果。

这不违背[模下界](tube.md)，更未否定正实方向上的单调性。镜奇实方向还有限制，不由这个反例决定。沿一枚差坐标的反例见 [cosine/obstruction.md](cosine/obstruction.md)。
