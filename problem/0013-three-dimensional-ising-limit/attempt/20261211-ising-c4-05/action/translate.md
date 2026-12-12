# 有限真面片平移的 Fisher 面积密度

**ising-05，条件证明。** 固定实际磁切线，用[零动量得分 (1)–(6)](current.md)、[板内通量 (1)–(5)](flux.md)、[刚体平移](../../20261211-conformal-locality/local/translation.md)与[信息面积 (1)、(5)](../information/area.md)及其输入。令 $D_L$ 为中心边长 $L$ 的方片。在高度零取 $D_L$，在高度 $t>0$ 取 $v+D_L$，$v\in\mathbb R^2$。用片内同一坐标读数，记两片联合律相对其边际积 $\nu_L$ 的密度为 $r_L(v,t)$。边际积在平移时不变。下标 $i=1,2,3$ 分别表示 $v_1,v_2,t$ 三个参数，$\Delta_3$ 为三个参数的二阶偏导之和。令
$$
 \begin{aligned}
  Q_i^L&=\partial_i\log r_L,\qquad
  \mathcal I_{ij}^L=\int Q_i^L Q_j^L r_L\,d\nu_L,\\
  \mathcal A_L(v,t)&=\int (\Delta_3 r_L)\log r_L\,d\nu_L.
 \end{aligned}
$$
$Q_i^L$ 按实际联合律取值，正号对应移动上片，和[局部法向得分](score.md)的缩短间距号相反。

## 结论

在每个 $v,t$，
$$
  \boxed{\qquad
  \lim_{L\to\infty} L^{-2}\mathcal I^L
     =\operatorname{diag}\!\left(T(t)/(2t^2),T(t)/(2t^2),F(t)\right).
  \qquad}                                                          \tag{1}
$$
以 $(v,t)$ 的分布解释，
$$
 \boxed{\qquad
       L^{-2}\mathcal A_L(v,t)
               \longrightarrow 2J(t)-F(t)-T(t)/t^2 .
 \qquad}                                                            \tag{2}
$$
此式只给积分分布极限。没有用任意两整面相对边际积的绝对连续性。

## 平移得分是投影的中面通量

有限 $L$ 时相对表给 $r_L$ 的正上下盖。与[倾斜稿 (3)](tilt.md)的内外过渡层同理，固定面积和正间距时，对两片任一事件的联合概率，刚体平移的每个固定阶导数均有原概率乘确定常数的上盖。对两个有限分类的每对类别先分别取导，再取有限不交并即可。每次微分的应力只读和两片分离的位置，高一阶上盖允许在 $L^\infty(\nu_L)$ 中求导。也可先对生成代数作 Taylor，再用余项的共同上盖及 Radon–Nikodym 定理。于是上式中 $Q_i^L$ 定义良好。

以 $\mathcal G_L$ 表两片真实资料，$m=t/2$，$B_{3i}(x,m)$ 表给定两整面后的点应力预测。则
$$
       Q_i^L=\int_{\mathbb R^2} E[B_{3i}(x,m)\mid\mathcal G_L]\,d^2x
                      \qquad\text{于实际律的二次空间}.             \tag{3}
$$
确实，对两片乘积测试配对，用[零动量稿 (6)](current.md)的中层平移 Ward，得 (3)。一般测试可先取翻号偶部，因为所有速度导数和应力均为偶。设 $d(x)$ 为 $x$ 离两片水平投影并集的距离，则
$$
        |E[B_{3i}(x,m)\mid\mathcal G_L]|
                          \le C_t(1+d(x))^{-3}.
                                                                    \tag{4}
$$
在与 $\mathcal G_L$ 配对时可把应力代表的壳半径放到 $c_t(1+d(x))$。此壳允许穿过未读取的平面部分，因为换壳是在去掉整面条件后，仅与 $\mathcal G_L$ 配对时做。按[分离点代表](../../20261211-conformal-locality/local/point.md)有 (4)，故积分绝对收敛。片外远处不能依赖对整面条件化后仍可换到大壳。

## 面积极限

比较 $Q_i^L$ 与 $A_i^L=\int_{D_L}B_{3i}(x,m)\,d^2x$。在参数紧区取 $w=L^{1/5}$，$L$ 充分大，故 $w\gg 1+|v|$。在 $D_L$ 距边超过 $2w$ 的部分，板内屏蔽给 (3) 与 $B_{3i}(x,m)$ 的点值差 $O(e^{-c w})$。在 $D_L$ 外距边超过 $2w$ 的部分，(4) 给积分上盖 $C(L/w^2+1/w)$。其余区域面积 $O(Lw)$，整面预测的积分二次范数至多 $C\sqrt{L w}$，取条件期望后亦然。说明此处的协方差界。固定 $m$ 的 $B_{3i}$ 由屏蔽有指数局部逼近，取半宽为两点间距的平方根或对数的充分大倍数。用[局部偶函数混合](../energy/zero.md)的 $4\alpha>2$ 及对数半宽，得到整面预测协方差的共同绝对可积上盖。因此
$$
         \|Q_i^L-A_i^L\|_2\le C L^{3/5},
          \qquad \|A_i^L\|_2\le C L .
                                                                    \tag{5}
$$
所有常数在 $v,t$ 的紧区一致。用两枚 $D_L$ 的重叠面积除以 $L^2$ 逐点趋一，得 $L^{-2}E[A_i^L A_j^L]\to(C_i,C_j)_0$。点代表平移平均为 $\omega$ 后零动量的像不变，见[零动量稿 (3)–(4)](current.md)。由 (5) 和该稿 (1) 即得 (1)。

## 概率的二阶微分

对 $I_L(v,t)=\int r_L\log r_L\,d\nu_L$ 有
$$
                 \Delta_3 I_L=\mathcal A_L+\operatorname{tr}\mathcal I^L .
$$
固定 $v,t$ 时，$I_L/L^2\to S(t)$，因为两片同时含有对齐的边长 $L-2|v|$ 方片，也同时包含于对齐的边长 $L+2|v|$ 方片。由[面积稿 (1)、(5)](../information/area.md)和单调性有参数紧区共同上盖。故在分布意义 $L^{-2}\Delta_3 I_L\to S''(t)=2J(t)$。余项用 (1)、(5) 和支配收敛，得 (2)。

对两个有限分类的类别指示 $a,b$，令 $A$ 为整面法向生成元，$\mathbf P$ 为两水平自伴动量，$\tau_v$ 为水平平移。则
$$
       \int a b\,\Delta_3 r_L\,d\nu_L
                 =\langle a,(A^2-|\mathbf P|^2)e^{-tA}\tau_v b\rangle .
                                                                    \tag{6}
$$
把 $a,b$ 延拓到整面，按真面半群直接对配对微分，或在参数分布意义微分后再用前述固定片的光滑性。故 $\mathcal A_L$ 可先对 $\log r_L$ 作有限表逼近，再按 (6) 逐类配对。即使在 $v=0$ 对称放片并使用谱锥正性，也还需要控制乘子 $\log r_L$ 的双线性型，不能仅由 (6) 断言 $\mathcal A_L\ge0$。
