# 不同横动量带之间的实时间二点真空逼近

Lacia，ising-max-02。使用[窄带 (1)–(3) 与两个带心](narrow.md)和 t16x [面磁能量界 (1)–(3)][energy]（Git blob 6df29cc14008）的题定模型、实际切线及候选前提。令 $P_i$ 为 $H\le E,|k-k_i|\le\varepsilon$，$E$ 固定，$k_i$ 任意。以 $\omega(A)=\langle\Omega,A\Omega\rangle$ 表同一条切线的真空期望。

## 实时间结果

对时空 Schwartz 磁场 $A=\phi(F),B=\phi(G)$ 有
$$
 \boxed{\quad
   \sup_{X,k_1,k_2}
        \|P_1(AB-\omega(AB))P_2\|
                            \longrightarrow0
                  \qquad (\varepsilon\downarrow0).
   \quad}                                                          \tag{1}
$$
固定有界的 Schwartz 族上统一。两份测试允许同时任意平移。以下证明在固定紧时空盒上给 $O_l((1+|\log\varepsilon|)^{-l})$，任意固定 $l$。这里的实轴速率不同于欧氏窄带的严格幂。

## 两枚面磁乘子

令 $M_f,M_g$ 为固定空间盒中光滑窗对应的面磁乘法。由面磁能量界，$\|M_f\mathbf1_{H\le E}\|\le C_{E,f}$，常数只需固定盒内的上确界。对 $\Re z\ge0$ 定义压缩
$$
  K(z)=P_1 M_f e^{-zH}M_g P_2
       -\langle\Omega,M_f e^{-zH}M_g\Omega\rangle P_1 e^{-zH}P_2 .
$$
此处第一项按两边作用在能量带上定义。$K$ 在右半面全纯，闭半面一致有界，实时间边界至少弱连续。对 $1\le s\le2$，
$$
           \|K(s)\|\lesssim_E \varepsilon^\zeta(1+|\log\varepsilon|),
                        \qquad\zeta=\alpha/(1+2\alpha).
$$
确实在欧氏时间 $s/2,-s/2$ 插入这两枚磁窗，边面取 $\pm3$。由锐面 Markov 性及可积截断得算子 $T_{3-s/2} M_f T_s M_g T_{3-s/2}$。其中心化项正是 $K(s)$ 两端再夹 $T_{3-s/2}$，以固定能带从两侧去掉即可。减项不是乘恒等算子的常数，保留了中间的 $e^{-sH}$。

在 $0<x\le1/4,\ |t|\le T$ 中有
$$
                 \|K(x+it)\|\le C_E e^{-c_T x|\log\varepsilon|} .   \tag{2}
$$
例如在右半面去掉 $[1,2]$，用正调和函数
$\int_1^2 \log|(z+r)/(z-r)|\,dr$，在割线有界，在虚轴为零，在无穷远趋零。正规化使割线上至多一，它在所述盒上至少为 $c_T x$。对任意单位向量的标量配对用最大值原理即证，常数与两端向量无关。

给光滑紧支的算子值左右因子 $L(t),R(t)$，在虚轴读
$$
             \int L(t)K(it)R(t)\,dt .
$$
分别以 $\sum_{j=0}^l (-ix)^j L^{(j)}(t)/j!$ 和 $R$ 的同式延拓，实部在 $[0,1/4)$ 内作固定光滑截断，零附近不改。$\partial_x+i\partial_t$ 作用后为 $O_l(x^l)$，因有限 Taylor 项相消。用矩形分部或直接积分此导数，在 $K$ 上为零，故上式的范数至多
$$
        C_l\int_0^{1/4} x^l e^{-c_T x|\log\varepsilon|}\,dx
                         \le C_l'(1+|\log\varepsilon|)^{-l-1}.
$$
使用弱连续即可从 $x>0$ 回到边界。左右因子的有限个导数界足够。

对时间为 $t_1,t_2$ 的两枚磁场，取 $t=t_1-t_2$，在带上两侧分别乘 $e^{it_1H},e^{-it_2H}$。于是上式的减项在撤去相位后恰为真空二点乘 $P_1P_2$。先对乘积型时空窗用时间测试及这两份能量有界的相位作左右因子，固定 $t_2$ 对 $t$ 积分，再积 $t_2$。对任意紧支光滑测试于固定稍大盒展开为快降张量和，有限阶费用可和。这证明紧盒版。

由面磁能量界的时空版本，两端各作用一份测试的整体费用只用固定 Schwartz 半范数。故可先截断到固定大时空盒再去截断，在任一有界 Schwartz 族上一致。两场同移由平移对易性得同一上盖，不能由此断言任意相对平移的共同速率。

[energy]: ../../20261211-ising-kac-fold/modular/energy.md
