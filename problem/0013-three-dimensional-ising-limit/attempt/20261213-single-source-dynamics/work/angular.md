# 角峰的真实宽度是间隙的平方

沿用[旋转热迹](twist.md)、[球壳屏蔽及角导数](jacket.md)和其中全部候选输入。取任一实际切线，$0<t\ll1$，对任意轴、任意转角 $|\theta|\le\pi$ 有
$$
 \boxed{\qquad
   \exp\{-C\min(\theta^2/t^4,t^{-2})\}
      \ \le\ \frac{Z_t(g_\theta,+)}{Z_t}\
      \le\ \exp\{-c\min(\theta^2/t^4,t^{-2})\}.
 \qquad}                                                          \tag{1}
$$
常数一致。其余三个群分支仍用旋转热迹 (1) 的指数损失。本页处理的小角端，需要无条件偶混合强于一次、给定两球的片间影响在二维可和这两项不同的输入。

## 1　角得分确实在一对有限帽内波动

令 $P=P_1$，$L_\theta=\log K_{(g_\theta,+)}$，$s_0=t L'_0$。$W$ 是中心 $n$ 半径 $Mt$ 的两帽记录，$\Pi$ 为只给 $W$ 外记录的 $P$ 条件投影。若旋转速度 $|Jn|\ge1/2$，则可固定大常数 $M$ 使
$$
                     \|(I-\Pi)s_0\|_{L^2(P)}\ge c_0>0 .            \tag{2}
$$

先造一个测试。在外球方向 $n$ 和内球方向 $g_t n$ 附近各取半径 $\rho t$ 的光滑非负概率窗，各磁读数除以 $g_X(t)$。令 $F$ 为两读数之积减去 $P$ 均值。其二次范数有统一上盖，由曲面行和及 Wick。取 $\rho$ 充分小，则
$$
                          |E_P F s_0|\ge c_1>0.                    \tag{3}
$$
事实上，右边要测的导数是保持 $F$ 的中心化常数不变，改 $P$ 为 $P_{(g_\theta,+)}$，对 $\theta$ 在零求导并乘 $t$。两个积分点间距离 $d$ 在角度零时与 $t$ 可比，且 $|\partial_\theta d|$ 有正下盖并同号。对中心这是由
$d^2=(1-e^{-t})^2+e^{-t}|n-g_{t+\theta}n|^2$
立即得到的，偏移 $\rho t$ 只使距离导数改变 $O(\rho)$。用[球帽稿第 3 节](cap.md)的两点斜率界即可。也可先取差商，再用 $L^\infty$ 的密度微分，避免点导数的选择。

由于 $F$ 翻号偶，t16v [偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)给出
$$
                         \|\Pi F\|_\infty\le C M^{-2\alpha-\epsilon}.
$$
先用于有界偶读数的层蛋糕表示，按近远两组的相对密度误差付一次范数；对固定 $t$ 用薄层逼近传到任意球面记录，最后截断取极限。严格大于一的幂是关键。

采用球壳稿 (4) 的第一条过渡带，在原场上写 $s_0$ 为 $\sum_i t Z_i$ 的两面预测。按距帽心 $3Mt$ 内外分成近、远部分。未投影的近部有
$$
                   \left\|\sum_{\rm near} t Z_i\right\|_2\le C M .
$$
确实近部 $O(M^2)$ 枚，各自有界且中心化，两个扩大支撑互隔且中心距 $d\gg t$ 时交叉期望至多 $C(t/d)^6$。这里用[分离插入 (2)](../../20261211-conformal-locality/stress/separated.md)将配对写成两个应力插入，再用分离应力二点 $C d^{-6}$ 及 $t e(v)$ 各片的 $O(t^3)$ 一次积分。二点上盖见 t16w [分离核 (1)](../../20261211-conformal-locality/stress/kernel.md)。邻片只需上确界。因此 (3) 近部将 $F$ 换成 $(I-\Pi)F$ 至多花 $CM^{1-2\alpha-\epsilon}$。远部配 $(I-\Pi)F$ 的确很小，由球壳稿 (1) 可把远部预测以 $O(e^{-c M})$ 的上确界误差换成 $W$ 以外的读数。

还需排除 (3) 本身全由远部产生。对每枚远片，$E[F t Z_i]$ 至多 $C(t/d)^3$。一种直接证明是将这枚应力与距它 $d$ 的整个 $F$ 配对，用半宽 $c d$ 的代表。按[分离点插入](../../20261211-conformal-locality/local/point.md)的 (1)，点代表随位置的上确界为 $Cd^{-3}$，再对 $t e(v)$ 积分。具体地，用该点插入的平滑近似与壳表示在距 $d$ 的外资料上配对，距离单位换成 $d$，用局部代表的一致界，磁迹乘积先作薄层近似再取极限。因此二维求和为 $O(M^{-1})$。综上，先固定充分大的 $M$，
$$
             |E_P[(I-\Pi)F\,s_0]|\ge c_1/2,
$$
由 Cauchy 得 (2)。

## 2　把平均波动移到任意外记录下

球壳稿 (5) 给
$$
                  s_0=H+J_*+\Delta,\qquad
                 \|\Delta\|_\infty\le C e^{-cM} ,
$$
$H$ 只读半径 $6Mt$ 的两帽，$J_*$ 只读 $W$ 以外，$\|H\|_\infty\le C M^2$。按 (2) 及证明，$M$ 以后还可选大，$c_0$ 不随它缩小。取 $\widehat W$ 为半径 $12Mt$ 两帽。需要防止 $J_*$ 在更大的帽内把 $H$ 抵消。为此保留 $W$ 外的全部记录，在半径 $6Mt$ 的局部记录中只重抽核心 $W$。

令 $V$ 为半径 $6Mt$ 内除 $W$ 外的记录，$Y$ 为再以外的记录。在 $P$ 下
$$
  E_P\operatorname{Var}_P(H\mid V)
       \ge E_P\operatorname{Var}_P(H\mid V,Y)\ge c_0^2/4 .
$$
由[球帽 (1)](cap.md)，给定 $V$ 后，$W$ 与 $Y$ 的联合律相对条件边际积双向有界，常数可以独立于 $M$，因为两次比较可分别对两球的同位置记录作为一小组，直径与分离尺度同阶。因此对几乎所有 $V,Y$，
$$
     \operatorname{Var}_P(H\mid V,Y)
                  \ge c\,\operatorname{Var}_P(H\mid V).
$$
另外，给定 $\widehat W$ 外的记录，$V$ 律相对其无条件律有共同正下盖，仍用同一比较。先对 $W$ 重抽，此时 $J_*$ 不变，然后平均 $V$，由条件方差分解与 $\Delta$ 的统一界，得到
$$
             \operatorname{Var}_P(s_0\mid\widehat W^c)\ge c_2>0 .   \tag{4}
$$
上述最后两次比较的常数可在增大 $M$ 前固定。

记 $u=\theta/t$，$F_\theta=L_\theta-L_0$，并引入插值
$$
 d\rho_a=\mathcal Z(a)^{-1}\exp\{2L_0+2a F_\theta\}\,dm,\qquad
                              0\le a\le1 .
$$
按[旋转稿 (3)](twist.md)，在给出 $\widehat W$ 外后，$\rho_a$ 的条件律与 $P$ 的条件律双向可比，常数可依固定 $M$，对 $|\theta|\le t$ 一致。球壳稿 (3) 的二阶振幅给
$$
           \operatorname{osc}_{\widehat W}(F_\theta-u s_0)
                                      \le C_M u^2 .
$$
故存在固定 $u_*>0$，对 $|u|\le u_*$，
$$
 \boxed{\qquad
       \operatorname{Var}_{\rho_a}(F_\theta\mid\widehat W^c)
                              \ge c_M u^2,\qquad
       \operatorname{osc}_{\widehat W}F_\theta\le C_M|u| .
 \qquad}                                                           \tag{5}
$$
这里是在条件方差的平方根中先用三角不等式，常数项不收费。

## 3　方差相加而不削小角度

选一个坐标极点，使转速在其邻域至少 $1/2$。总可以做到，因为三个坐标向量的转速平方和是二。按球壳稿第 3 节取充分小的固定邻域，在内选 $N\asymp_M t^{-2}$ 个中心，帽对 $\widehat W_i$ 彼此距离至少充分大固定倍 $Mt$。写
$$
        G_i=F_\theta-E_{\rho_a}[F_\theta\mid\widehat W_i^c].
$$
由 (5)，$E_{\rho_a}F_\theta G_i=\|G_i\|_2^2\ge c_M u^2$。下证
$$
    |E_{\rho_a}G_iG_j|\le C_M u^2(t/d_{ij})^{2p_0}
                                         \quad(i\ne j).            \tag{6}
$$

先固定两帽对以外记录。由球壳稿 (6)，$m,P_1,P_{(g_\theta,+)}$ 下两变量的条件密度均为各自两个单变量因子乘上在对数意义下为 $O_M((t/d_{ij})^{2p_0})$ 的误差因子，即误差因子的对数满足这份上盖。采用同一乘积参照可吸收边际变换。因此 $\rho_a$ 也满足该界，三个有号幂次依次为 $-1,2(1-a),2a$，再归一化只改常数。给第二变量任意两个典型值，第一变量条件律的总变差也有同一上盖。

在这张二变量表上把 $F_\theta(x,y)$ 的第一个参数冻结在一个典型基准点 $x_0$，减去 $F_\theta(x_0,y)$，不改变 $G_i$。所得函数上确界至多 $C_M |u|$，在第二参数的振幅由球壳稿 (3) 交叉差至多 $C_M |u| e^{-c d_{ij}/t}$。故 $G_i$ 在第二参数的振幅至多 $C_M |u|(t/d_{ij})^{2p_0}$。而 $G_j$ 给定第一参数后中心化。两者相乘取均值得 (6)。上述对条件表的操作都可在等价乘积律上按 Fubini 选择版本。

由于 $2p_0>2$，每行可和。于是
$$
    \left\|\sum_i G_i\right\|_2^2\le C_M Nu^2,\qquad
    \operatorname{Var}_{\rho_a} F_\theta
       \ge \frac{(\sum_i E_{\rho_a} F_\theta G_i)^2}
                     {\|\sum_i G_i\|_2^2}
       \ge c N u^2 .
$$
零角度单独按等号处理。归一化函数满足 $(\log\mathcal Z)''=4\operatorname{Var}_{\rho_a} F_\theta$，端点均为 $\mathcal Z(0)=\mathcal Z(1)=Z_t$，中点为 $\mathcal Z(1/2)=Z_t(g_\theta,+)$。积分得 (1) 小角上盖。其余角度直接用旋转热迹 (1)。

下盖用边际旋转把两份核改为相反半角。写 $\nu_1$ 为 $K_1^2 dm/Z_t$，有
$$
 \frac{Z_t(g_\theta,+)}{Z_t}
       = E_{\nu_1}\exp\{L_{\theta/2}+L_{-\theta/2}-2L_0\}.
                                                                    \tag{7}
$$
球壳稿 (2) 的二阶给出 $e^{-C\theta^2/t^4}$ 下盖，旋转稿第 2 节的双向核界另给 $e^{-C/t^2}$，合成 (1)。

[自旋分布](profile.md)将 (7) 的二阶量保留在期望内，识别所有高温子列的角动量分布类型。没有使用热力学高温系数存在的假设。
