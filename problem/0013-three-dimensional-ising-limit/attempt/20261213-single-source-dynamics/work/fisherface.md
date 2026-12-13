# 体压可能退化时，固定长方窗仍有表面阶 Fisher 零

沿用[热表面自由能](surfaceheat.md)与[反向计数](fisherscale.md)各自候选。$F_B(z)=D_X(z{\bf1}_B;1)$，$W_B(t)=\log F_B(t)$，$N_B$ 为重数计数。热单位按 t1 约定。以 $T(r)=L_X(r)/r^3$，$L_X$ 为 t1 [换尺 (5)](../../20261212-ising-cft-independent/limit.md)的热单位比。由热二点同壳比较，$T(r)\asymp1/(r^3\sqrt{K_X(re_1)})$。取[反向计数第 1 节](fisherscale.md)的 $M(T)\asymp r^{-3}$，$T\asymp T(r)$。

## 1　无需 D 的两枚固定窗

令 $B$ 为单位立方，$B'$ 是两份共面立方的并。任取 $1<s<3$，有
$$
 \boxed{\qquad
 \sum_{\xi\text{ 属于 }F_B,F_{B'}}|\xi|^{-s}<\infty
 \quad\Longrightarrow\quad
            \sum_{j\ge1}2^{-js} M(2^j)^{2/3}<\infty .
 \qquad}                                                          \tag{1}
$$
两条零列分开计重数。特别固定两窗中至少有一枚，其上计数指数不小于 $2\chi/3$，其中 $\chi$ 是反向计数稿 (2) 的最优上指数。这里不以选择新的尺度依赖窗来取得某个零。

写 $G(T)=\mathcal G_T(B,\theta B)$，镜面对着公共面。按热表面稿 (4)、(6) 及末段，缩到 $r$ 尺重读同一剂量，得
$$
 G(T)=W_{B'}(T)-2W_B(T)+T^2 K_X({\bf1}_B,{\bf1}_{\theta B})
                            \asymp M(T)^{2/3}.
$$
选一个充分大的固定 $a>1$。由反向计数稿 (3) 后关于 $M$ 的比较，$p_+<3$，故
$$
      a^2 G(T/a)-G(T)\ge
          (c a^{2-2p_+/3}-C)M(T)^{2/3}\gtrsim M(T)^{2/3}           \tag{2}
$$
对充分大 $T$ 成立。二次项恰消。

对任一上述窗记 $J(T)=a^2 W(T/a)-W(T)$。由[三次可和](fisherthird.md)的二次典范乘积和反向计数稿第 2 节每零点的实轴平均上盖，
$$
 \int_1^2|J(Tu)|du\le C_a\sum_\xi
                \min(T/|\xi|,(T/|\xi|)^3).
$$
中段 $|\xi|\asymp_a T$ 的平均对数奇性一致可积，固定倍数吸入常数。把 (2) 在 $Tu$ 处平均，取 $T=2^j$，乘 $T^{-s}$ 后求和。每个零点在 $T=|\xi|$ 两边给两个几何级数，合计至多 $C_{a,s}|\xi|^{-s}$，即得 (1)。只用大剂量结论，舍弃有限个初始项不影响可和性。

## 2　尺度固定时的精确表面项

现在要求实际切线 $X$ 满足 D。热维数 $1<e<2$，令
$$
       y=3-e,\quad p=3/y,\quad q=2/y,\quad \alpha=3-2e,
       \qquad b=\int_{\partial[-1,1]^3}K_X(z)\,dS(z).
$$
$1<q<2$。取任一固定非退化坐标长方体 $B$。用 t1 [二阶接触项 (3)–(4)](../../20261212-ising-cft-independent/anomaly.md)的 $C_\pm$，记 $H=H_X(B)$ 如热表面稿 (1)，则 $T\to\infty$ 时
$$
 \begin{aligned}
 W_B(\pm T)&=
 \begin{cases}
 C_\pm |B|T^p-\tfrac12(H+b|B|/\alpha)T^2,& \alpha\ne0,\\
 (C_\pm |B|-H/2)T^2-\tfrac{b|B|}{2y}T^2\log T,&\alpha=0
 \end{cases}\\
 &\hspace{10mm}-\sigma_X(\pm1)|\partial B|T^q+o(T^q).
 \end{aligned}                                                      \tag{3}
$$
确实 (4) 的格上换尺给 $S_{\pm T}(B)=S_{\pm1}(T^{1/y}B)$，用 (2) 的面积律，再在原尺度代入齐次压力即可。因而强热源的第二个非接触幂在两侧**均有严格负的系数**。

当 $e>3/2$ 时，给每一枚这样的固定窗有如下加强。

* 若 $C_+,C_-$ 中至少一项不为零，则 $N_B(T)\asymp_B T^p$。确实选该支的符号，(3) 消去二次项后 $\int_1^2 |J(\pm Tu)|du\gtrsim T^p$，按[反向计数 (3)–(4)](fisherscale.md)即得，负号用 $F_B(-z)$。上盖用[真实温度窗 (2)](fishermesh.md)，固定较大支撑可先换尺度。
* 若两项均为零，仍有 $\sum_\xi|\xi|^{-q}=\infty$。现在 $|J(\pm T)|\sim(a^{2-q}-1)\sigma_X(\pm1)|\partial B|T^q$。用上一节按 $j$ 加权求和的单窗证明，取 $s=q$，左边发散。故上计数指数至少 $q$。未由此声称局部环带计数已有 $T^q$ 下界。
* 若 $\sum_\xi|\xi|^{-2}<\infty$，必在第二种情形，而且
$$
            \sum_\xi\Re(\xi^{-2})
                  =\int_{B\times B^c}K_X(x-y)\,dx\,dy>0.            \tag{4}
$$
确实对二次典范乘积在 $Tu$ 处取对数模，除以 $(Tu)^2$ 并在 $1\le u\le2$ 平均，每个零的贡献趋于 $\tfrac12\Re(\xi^{-2})$，绝对平均至多 $C|\xi|^{-2}$。由 (3) 得和为 $-H-b|B|/\alpha$。此处 $e>3/2$，$\int_{|z|_\infty>1}K_X(z)dz=-b/\alpha$，所以正好留下 (4) 的跨界积分。特别在这条假设支，必有零落在 $|\Re\xi|>|\Im\xi|$ 的扇区。不可把完整二次扣除整函数的二次逆幂和预设为非正。

$e\le3/2$ 时已有[零点维数](wickorder.md)和[真实温度窗](fishermesh.md)的体积阶计数。此处新增的是独立的表面系数。即使在固定点上，(3) 的严格面项也不迫使某个体积系数非零。对一般运动切线，目前得到的面量按换尺带两次长度幂变化。要由此排斥非固定回归，还缺一条让无量纲系数沿真实临界尺度取单方向变化的比较。
