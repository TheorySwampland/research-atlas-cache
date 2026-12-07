# 除去上磁端整颗七点星后的四次漂移

在[五点余差界](source-exterior-deficit.md)的同一临界自由态、同一对固定光滑磁窗与半空间求和次序下，令 $\mathcal V_{>1,R}^+$ 为 $\mathcal V_R^+$ 中仅保留 $|y-x|_1>1$ 的部分。$y$ 是上磁端，$x$ 是四次算符的中心。采用下述三维临界耦合区间，有
$$
 \alpha\mathcal D_R^{\rm flat}-\frac{r\gamma k}{4}\mathcal V_{>1,R}^+
                         \ \ge\ \frac{3}{1000}\mathcal C_R-o(1).       \tag{1}
$$
从而若完整平面剪切匹配 Ward 接触，单是七点星外的四次漂移就须以负号提供阶一贡献。这里使用 Qiu 预印本 v1 定理 1.1 给出的临界区间。五点界使用原先较宽的自足区间。下面的局部证书只重放本处从该区间到 (1) 的推导。[Qiu，式 (1.4)](https://arxiv.org/html/2611.31872v1#S1.SS3)

## 两个纵邻的磁性系数

保留[源邻域分解 (3)](magnetic-source-neighborhood.md)的约定。$g=g_3=o+2b$，$o,b$ 是原格的相反、斜邻两点。记 $\lambda_3$ 为一对相反邻点外加一横邻的单项式在远磁源下的比值，$\lambda_5$ 用六邻中任取五点，$\lambda_c$ 用三个互不相同的轴各取一枚邻点。这些比值均以 $G(z)$ 为分母，极限无关于 $z$ 趋向无穷的方向。单个邻点的比值 $L(s)$ 为一，因为 $L(s)>0$，有限平移与反演分别给 $L(s)L(-s)=1$、$L(s)=L(-s)$。上磁端在两个纵邻的贡献为
$$
 \mathcal V_{\parallel,R}=-2\lambda_O\mathcal C_R+o(1),\qquad
       \frac{\lambda_O}{4}=(1+g)\lambda_3-\lambda_5-g .
$$
其中 $o(1)$ 使用单源临界电流的局部极限。不需要收敛速率。[Panis，定理 3.1](https://arxiv.org/html/2406.15243v2#S3.SS1)

Lebowitz 四点上盖给 $0\le\lambda_3\le g$。从五邻中选一对斜邻，使余下三点含一对相反邻点，GKS 给 $\lambda_5\ge b\lambda_3\ge g\lambda_3/3$。末步用 $o\le b$。还有 $\lambda_c\ge\lambda_3$。在 $x_1+x_2=0$ 上反射，将 $-e_1$ 映至 $e_2$。$e_1,e_2$ 在同侧，$e_3$ 及沿 $e_3$ 轴趋远的磁根在固定面。比较四点函数时，同侧减异侧留下非负的差侧二点乘固定面两点的条件期望。以 $G(z)$ 归一化后取极限即得。

令 $t=\tanh\beta_c$, $x=t^2$, $D=1+6x+x^2$, $J=1+14x+x^2$。对中心自旋作单点条件期望，$\tanh(\beta_c\sum_{i=1}^6s_i)$ 的一、三、五次 Walsh 系数分别为
$$
 a_1=\frac{t(1+16x+46x^2+16x^3+x^4)}{(1+x)DJ},\quad
 a_3=-\frac{2t^3}{(1+x)J},\quad
 a_5=\frac{16t^5}{(1+x)DJ}.
$$
逐项乘远磁根再取比值得到
$1=6a_1+a_3(12\lambda_3+8\lambda_c)+6a_5\lambda_5$。故 $\lambda_3\le A+B\lambda_5$，其中 $A=(6a_1-1)/(20|a_3|)$、$B=6a_5/(20|a_3|)$。本次区间有 $A>0$ 及 $(1+g)B<1$。设 $v=\lambda_5-g\lambda_3/3\ge0$，上式给 $\lambda_3\le(A+Bv)/(1-Bg/3)$。代回 $\lambda_O$ 后 $v$ 的系数为负。再使用 $\lambda_3\le g$，得到
$$
        \frac{\lambda_O}{4}\le
        \min\!\left\{\frac{2g^2}{3},
                  \frac{A(1+2g/3)}{1-Bg/3}-g\right\}.                 \tag{2}
$$

## 原星腔中的有理数下界

设 $H_5=H'-\eta S_5$，$\eta=\gamma k/2$，用[五点同一份差侧磁权及删心同号律](source-exterior-deficit.md)。扣除纵邻的 $-2\lambda_O\mathcal C_R$ 后，所需余差为该磁权中 $\alpha-r(H_5+\eta\lambda_O)$ 的平均乘 $\mathcal C_R$，另有 $o(1)$。这一步保留五点漂移与两纵邻的相对符号。

Qiu 定理的两个有理端点为 $u_-<e^{2\beta_c}<u_+$。以 $(u-1)/(u+1)$ 换元后，得到 $0.2125<t<0.226$。取 $t$ 区间宽 $0.0005$，$g$ 区间宽 $0.02$，仍用五点证明的 $g\le0.852/(2t)-1$。$B=12x/(5D)$ 在此区间递增。对 $A$ 的有理式求导并将分子每项分别取端点下界，可验证 $A$ 也递增。故在盒 $[t_0,t_1]\times[g_0,g_1]$，以
$$
 \Lambda=4\min\!\left\{2g_1^2/3,
       \frac{A(t_1)(1+2g_1/3)}{1-B(t_1)g_1/3}-g_0\right\}
$$
上盖 $\lambda_O$，并将五点证书中 $H_5$ 的上界增加 $\eta(t_1)\max(0,\Lambda)$。沿用同一删中心六邻星腔、旋转轨道及矩约束，1,290 个参数盒中的每个轨道均通过严格有理检验，未归一化下界为 $6/1000$。星因子 $\mathbb E_*Z_s\le1+15t_1^2+15t_1^4+t_1^6<2$，给系数 $3/1000$。先前穿源项与横邻涂抹的误差为 $O(R^{-1})$。纵邻比值的收敛只给 $o(1)$，合并为 (1)。[七点证书](verify_full_source_star.py) · [五点红外积分与星腔约束](verify_source_exterior.py)

当 $\mathcal C_R\ge c_0>0$，若 $\mathcal D_R^{\rm flat}=o(1)$，式 (1) 要求 $-\mathcal V_{>1,R}^+\ge12c_0/(1000r\gamma k)-o(1)$。星外实际带符号和能否达到所需数值仍待证明。

对在上窗邻域为一的固定紧支位移，七种放置仍可在同一接触权下扣除。若 $\mathcal V_{>1,R}(w)$ 表示加权漂移中 $|y-x|_1>1$ 的部分，则[紧支穿源式 (1a)](source-exterior-deficit.md)相应给出
$$
  \alpha\mathcal D_R[h e_q]-\frac{r\gamma k}{4}\mathcal V_{>1,R}(w)
       +rX_R(w)-\alpha\mathcal L_R(w)\ge \frac{3}{1000}\mathcal C_R-o(1).
$$
紧支的侧面与对角响应保留在左侧。
