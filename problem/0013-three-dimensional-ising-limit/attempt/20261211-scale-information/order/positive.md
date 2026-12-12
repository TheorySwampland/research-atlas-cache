# 任一实际切线在正的同位双层耦合下长程有序

ising-04，Lacia。固定 [#13](../../../problem.md) 的三维最近邻、单位耦合、精确临界、零场、无限体积自由态。$X$ 为任意实际三维磁切线，先以单位距离的磁二点 $K_X(1)=1$ 归一。用 [局部双层](../bilayer.md)、[内向两臂 (1)–(6)](local.md) 和 [竖键响应 (1)](hole.md) 及其中注明的同题候选输入。以下无需尺度协变或压强可微。

## 陈述

两份独立的 $X_1,X_2$ 在有界域 $D$ 以 $\exp(t\int_D X_1X_2)$ 归一改权，再以自由耗尽取极限 $\pi_t$。$t>0$。用分布核写同层二点
$$
      G_t(|x-y|)=E_{\pi_t} X_1(x)X_1(y),\qquad
      m_t^2=\lim_{r\to\infty}G_t(r).
$$
则
$$
      \boxed{\qquad m_t^2>0\qquad(t>0).\qquad}                     \tag{1}
$$
对任一固定 $0<a<b<\infty$，下界对全部归一实际切线、$t\in[a,b]$ 一致。对任何固定 $\delta>0$ 及 $R\ge1$，
$$
       \boxed{\qquad \int_a^b [G_t(R)-m_t^2]\,dt
                               \le C_{a,b,\delta} R^{-2+\delta} .
                \qquad}                                           \tag{2}
$$
按 [反对称相关长度](../../20261211-tangent-uniqueness/harnack/antisymmetric.md) 的原格方法，在整个含半径 $Cr$ 的作用域内用其同一指数上盖后自由耗尽，异层二点有同一远端常数，下文亦给不用指数估计的证明。$X$ 改作任意固定正单位，可将单位平方吸收到 $t$ 再恢复前因子。本页只讨论加竖键的比较模型。(1) 表示翻号对称态中存在正的远距二点平台，单点奇矩仍为零。

$G_t$ 的径向连续版本在正距离存在且非增。由 [异层核 (3) 后的轴向反射正性](../bilayer.md#同一先验的异层二点) 同一论证，对 $X_1$ 使用正时间平移半群，得到完全单调性。GKS 使 $G_t$ 关于 $t$ 非减，且 [同层增量上盖](../gradient/layer.md#全部格宽共用的层间二点界) 给出
$$
           K_X(r)\le G_t(r)\le K_X(r)+C_b \qquad(0<t\le b).
$$
这里 $K_X(r)\gtrsim r^{-2\beta}$ 于 $r\ge1$，$\beta<3/4$ 是滑动幂的上指数。

## 有限图和外根

沿给出 $X$ 的一列正实格宽倒数 $n\to\infty$，用 $\sigma/g_n$ 为格胞信号，$g_n=g_{\lfloor n\rfloor}$。竖键系数为
$$
                         \lambda=t/(n^3 q_n),\qquad q_n=g_n^2 .
$$
先取大固定作用域，选其中的一整块格胞，在两份更大自由宿主中施加这些竖键。未加竖键的外部保持原临界。以后先取宿主自由耗尽，再送 $n$，最后扩大作用域。以下 $t\in[a,b]$，所有误差上盖与外部宿主无关，只需它与作用域都含所用局部盒并留足余量。

固定充分大 $R$，令 $L=16R$。$i,j$ 是第一层上的两枚外根，分别按支在 $0,Le_1$ 附近半径小于一的光滑非负概率窗 $\phi,\psi$ 独立选择，按格胞积分取权。记 $\overline{\phantom{x}\cdot\phantom{x}}$ 为对此两点的平均。在当前图取
$$
        f_n(t)=\overline{Q(i,j)}/q_n .
$$
对空间区域
$$
     \Omega_R=\{z\in\mathbb R^3:R/2\le|z|\le3R,\ z_1\ge 3|z|/4\},
$$
取 $z_n=\lfloor nz\rfloor$。用 [内向稿](local.md) 的两臂事件及大常数 $K$。对 $0<\rho\le1$ 记 $s=\lfloor n\rho\rfloor$，
$$
                       W_n(\rho)=\int_{\Omega_R}
                              \overline{w_{z_n}(s)}\,\frac{dz}{q_n}.
$$
所有局部估计只需 $R$ 充分大，$n$ 在固定 $R$ 后充分大。各根附近半径为一的物理小盒独立支付单站臂上盖 $C g_n$，先在一盒外给定分区及外外实键，再处理另一盒，见 [内向稿的单站上盖](local.md#条件上盖与局部改权)。用固定剂量区间上盖，只改常数。故 $W_n(\rho)\le C_b R^3$。

## 收入同层两点行列式

记 $u=(z_n,1)$，$v=(z_n+\lfloor s/4\rfloor e_1,1)$。定义
$$
             I_n(\rho)=\int_{\Omega_R}
              \overline{Q(i,u)Q(j,v)-Q(i,v)Q(j,u)}\,\frac{dz}{q_n^2}.
$$
[内向稿 (1)](local.md) 及单站上盖给
$$
                       I_n(\rho)\le C_b \rho^{-2\beta} W_n(\rho).
                                                                    \tag{3}
$$
为在这里使用 $w_{z_n}(s)$ 而不扩大到 $Ks$，给定 $\partial\mathcal B_s$ 及其外部的无号记录，两个标记各付半径 $s/4$ 的单臂，均为 $C_b g_s$，外部保留的正是 $w_{z_n}(s)$。由 $q_s/q_n\lesssim \rho^{-2\beta}$ 得 (3)。

若同一尺度有
$$
                   W_n(\rho)\ge \eta\, W_n(K\rho) ,
$$
且 $b \rho^{3-2\beta}$ 足够小，则
$$
                         f_n'(t)\ \ge\ c_{a,b,\eta}\rho^3 W_n(\rho).
                                                                    \tag{4}
$$
确实，对 $(z,i,j)$ 逐项保留 $w_{z_n}(s)\ge(\eta/2) w_{z_n}(Ks)$ 的部分。余项的总和至多 $(\eta/2) W_n(K\rho)$，因为 $Ks\le\lfloor nK\rho\rfloor$。此处 $K\rho\le1$。保留项用 [竖键响应 (1)](hole.md)，有
$$
       \operatorname{Cov}(B,V)\ge c_\eta\lambda u_s^2 w_{z_n}(s),
       \qquad B=\sigma_i\sigma_j,\quad
                V=\sum_{x\in B_{32s}(z_n)}\sigma_{x,1}\sigma_{x,2}.
$$
其中 $\lambda u_s\le C b\rho^{3-2\beta}$，局部小量条件满足。任一竖键在 $z$ 积分中出现的体积至多 $C\rho^3$。GKS 使其它协方差非负，故
$$
    f_n'(t)\ge\frac{c}{\rho^3 n^3 q_n^2}
                \int_{\Omega_R}\overline{\operatorname{Cov}(B,V)}\,dz
       \ge c_\eta\frac{\lambda u_s^2}{\rho^3 n^3 q_n} W_n(\rho) .
$$
最后系数为 $t(s/n)^6 \rho^{-3} (q_s/q_n)^2$ 乘固定常数，给 (4)。

## 多档取一档

可设 $0<\delta<1/2$。择 $\epsilon=\delta/6$，$\rho_j=R^{-\epsilon/2} K^{-j}$，$0\le j\le N$，其中 $N$ 是使 $\rho_N\ge R^{-\epsilon}$ 的最大整数。选定 $\eta>0$ 足够小使对大 $R$ 有 $R^3\eta^N\le R^{-30}$。在此之后再令 $R$ 充分大，使 (4) 的局部要求满足。若某个 $1\le j\le N$ 有 $W_n(\rho_j)\ge\eta W_n(\rho_{j-1})$，由 (3)–(4) 得
$$
       f_n'(t)\ge c_{a,b,\delta} R^{-\delta}
                   \min_{1\le j\le N} [I_n(\rho_j)/\rho_j]_+ ,
$$
因为 $4+2\beta<6$。否则 $W_n(\rho_N)\le C_b R^{-30}$，(3) 给 $[I_n(\rho_N)/\rho_N]_+\le C R^{-25}$。因此总有
$$
     f_n'(t)+C R^{-20}\ge c_{a,b,\delta} R^{-\delta}
                 \min_{1\le j\le N} [I_n(\rho_j)/\rho_j]_+ .         \tag{5}
$$
方括号的下标 $+$ 表示非负部分。选择的层数可以依 $t,n$ 及宿主改变。没有令固定层在全部参数上同时满足比较。
## 对数积分与径向下盖

在 (5) 中除以 $f_n(t)$ 后在 $[a,b]$ 上积分，有限图上 $f_n>0$。对每个固定 $R$，先使两份自由宿主耗尽，再送网格，后扩大作用域，最后使 $\phi,\psi$ 缩到各自中心。左侧导数项在每个有限图上已化为 $\log f_n(b)-\log f_n(a)$。非负右侧用 Fatou 即够。误差积分 $C R^{-20}\int dt/f_n(t)$ 可用 $C R^{-20}(b-a)/f_n(a)$，故最后趋于至多 $C_{a,b}R^{-20+2\beta}$ 的量。$f_n(t)$ 在上述顺序中的极限为 $G_t(L)$。

说明 $I_n(\rho)$ 的传递。固定作用域及 $n$，自由宿主耗尽按 GKS 及有限参数本地矩即可。对任意固定有界盒，施加固定域竖键的同层二点格胞核除以 $q_n$ 后，在位置乘积体积的二次范数强收敛。事实上每个额外 $k$ 枚竖键的项是两份原格磁矩核的缩并，第一层 $k+2$ 槽，第二层 $k$ 槽，留第一层两位置。各核由 [固定域重叠与强收敛](../relative/continuity.md#有界域和自由耗尽) 的同一分离核收敛、Wick 平方可积包络收敛于二次范数。缩并范数至多为两份二次范数之积。取较大剂量的两份自配分、用 Cauchy 支付整级数尾，第一层多的两槽只给次数多项式。作用区域取整格胞的误差也由相同核的体积收敛消去。故外根先分别用 $\phi,\psi$ 积分后的两份函数在 $z$ 上二次收敛，把其中一份平移 $\lfloor s/4\rfloor e_1/n$ 仍二次收敛。两根独立选择确保行列式两项均为这种乘积。作用域扩大时同层核单调且有 [共同可积上盖](../gradient/layer.md#全部格宽共用的层间二点界)，也二次收敛。现在已到连续自由耗尽的正距离核，再缩外根即可。固定 $R$ 时只有有限个 $\rho_j$，故可对最小值直接取极限。

令 $h=\rho/4$，写 $I(\rho)$ 为所得极限。此时
$$
 \begin{aligned}
 I(\rho)&=\int_{\Omega_R}
      [G_t(|z|) G_t(|Le_1-z-he_1|)
                    -G_t(|z+he_1|)G_t(|Le_1-z|)]\,dz\\
 &\ge G_t(L)\int_{\Omega_R}
            [G_t(|z|)-G_t(|z|+3h/4)]\,dz\\
 &\ge c\rho R^2 G_t(L)\,[G_t(R)-G_t(2R)] .
 \end{aligned}                                                      \tag{6}
$$
用到 $|Le_1-z-he_1|\le |Le_1-z|\le L$，且 $|z+he_1|\ge |z|+3h/4$。最后一步在球壳 $[R/2,3R]$ 上取半径平方的下界，对每个半径 $r\in[R,2R]$ 的下降质量至少读到长 $3h/4$ 的区间。

因此在全部充分大 $R$ 上，
$$
   R^{2-\delta}\int_a^b [G_t(R)-G_t(2R)]\,dt
       \le C_{a,b,\delta}
                \left(\log\frac{G_b(16R)}{G_a(16R)}
                                         + R^{-20+2\beta}\right).   \tag{7}
$$
初次使用时右侧为 $O_{a,b,\delta}(\log R)$。沿二幂望远镜并用单调收敛，得
$$
               \int_a^b [G_t(R)-m_t^2]\,dt
                                  \le C_{a,b,\delta} R^{-2+\delta}\log R .
$$
取 $2-\delta>2\beta$，由 $G_t(R)\gtrsim R^{-2\beta}$，选固定足够大 $R$ 即有 $\int_a^b m_t^2\,dt\ge c_{a,b}>0$。$m_t^2$ 非减，故 $m_b^2$ 有统一正下界。取任意 $b>0$ 与 $a=b/2$，证 (1)。将正下界代回 (7)，可去掉对数，证 (2)。

## 异层和同层平台相同

对任意非负紧支实窗 $f$，先在有界耦合盒 $D$ 内取网格。记 $p_D$ 为 $W+\sqrt t X$ 报告密度，$Q_D=p_D^2\gamma_D/\int p_D^2d\gamma_D$。设 $A=\sqrt t X_1,\ B'=\sqrt t X_2$。给出两层重权报告 $Y=W+A+B'$ 后，$A,B'$ 条件独立同律，条件均值记为 $m$，见 [异层核 (3)](../bilayer.md#同一先验的异层二点)。有
$$
 \begin{aligned}
 E_{Q_D}\operatorname{Var}(A(f)\mid Y)
      &= E_{\pi_D} A(f)^2-E_{\pi_D} A(f) B'(f)\\
      &\le E_{\pi_D,W}|A(f)-Y(f)/2|^2
       =\tfrac12 E_{Q_D}\operatorname{Var}(A(f)\mid Y)
                                              +\tfrac14\|f\|_2^2 .
 \end{aligned}
$$
$f$ 支在盒中。第一步等式和第三步等式均由条件独立、两层交换和 $W$ 在加噪前独立得到。格上到固定域再送域的极限只需二次矩。因此
$$
          0\le t E_{\pi_t}[X_1(f)^2-X_1(f)X_2(f)]
                                             \le \tfrac12\|f\|_2^2 .
$$
对大盒的体积归一平均，右端趋零。两层两种核均趋向常数，近对角共同上盖可积，按 [异层核的记号](../bilayer.md#同一先验的异层二点) 遂有 $C_\infty=t m_t^2$。

**范围。** (7) 的积分在正剂量区间，不能直接变为逐剂量的 $R^{-2+\delta}$ 率。$m_t>0$ 未给出双层各自纯相的数目，也未在此证明辅助压强可微。该有序结论不选择原临界先验的场律，完整 Comparator C 仍待证。
