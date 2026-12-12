# 三次扣除后的刚片熵差

**条件证明。** 采用[刚片互信息 (1)–(6)](../../entropy.md)、[确定二次费用 (1)–(4)](motion.md)、[双标记删图序 (4)–(6)](../../stein.md)、t13t [逐边 (1)–(3)](../../../20261211-conformal-locality/choice/magnetic/planar.md)、t13v [实场四阶上盖 (2)–(4)](../../../20261211-ising-kac-fold/report.md)及其全部输入。本页只讨论一条实际切线中的带噪真面。后续[连续放大](dilation.md)会用到估计中与片数、最小间隔无关的常数。

## 记号与主张

在有限多个有界矩形片的标记并 $A$ 上，沿用[二次稿](motion.md)的全程分离、面内刚片运动 $\phi_s$，$0\le s\le1$。所有点对距离均非减。在 $A$ 上令
$$
 \begin{gathered}
    X_s=\phi_s^*\xi,\quad K_s=E X_s^{\otimes2},\quad
    U_s=-\kappa_4(X_s),\quad L_s=-\dot K_s,\quad P_s=\mathcal L(\sqrt t\,X_s+W),\\
    I_s=D(P_s\Vert P^\otimes),\qquad l_s=\log(dP_s/dP^\otimes).
 \end{gathered}
$$
$W$ 是独立白噪声，$t>0$ 是整段固定的精度。所有面窗按质量推前。$K_s$ 为整个协方差，$L_s$ 在同片上为零。用积分核理解 $K_s,U_s$，二者均逐点不增且非负。取 $1<p<3/2$ 为 t13v 上幂，令
$$
 H(x_1,\ldots,x_4)=C\sum_{T}\prod_{\{i,j\}\in T}
             |\phi_0x_i-\phi_0x_j|^{-2p/3},                          \tag{1}
$$
求和遍历四标号点上的树。$C$ 只依赖起点磁单位及整段布置的直径上盖。由实场四阶上盖，任一时刻的格近似在任意实场下的四阶累积量绝对值都受 $H$ 控制。格宽以内按原格带截断的幂界即可。$H\in L^2(A^4)$，因从树叶起各次积分用 $4p/3<2$。特别 $0\le U_s\le H$。

令 $T_j(a,b)$ 为 $K_a$ 的 $j$ 边环积减去 $K_b$ 的同一环积在 $A^j$ 上的积分，$0\le a\le b\le1$。取 $j=2,3,4$ 时都先在被积项内作差。这些差非负且有限，前两项无需各自可积。结论为
$$
 \boxed{\begin{aligned}
 -\frac{t^4}{24}\langle H,U_a-U_b\rangle
 &\le I_a-I_b-\frac{t^2}4T_2(a,b)+\frac{t^3}6T_3(a,b)\\
 &\le \frac{t^4}8 T_4(a,b)+\frac{t^4}{24}\langle H,U_a-U_b\rangle .
 \end{aligned}}                                                       \tag{2}
$$
$T_4(a,b)=\operatorname{tr}(K_a^4-K_b^4)$。这里及下文 $K^j(x,y)$ 是算子幂核，$\langle\cdot,\cdot\rangle$ 是全变量的积分内积。关键是右边只读四次量。以 $K_s$ 直接上盖三次扣除后的错配会在上幂 $p\ge4/3$ 时遇到发散。

## 双标记的协方差亏量

对当前布局取[零偏稿](../../stein.md)的双标记 $\Pi$ 并按原标号拉回，乘以 $2w_s$，其中
$$
 w_s(x,y)=(\dot\phi_s x-\dot\phi_s y)\cdot(\phi_s x-\phi_s y)\ge0 .
$$
所得随机测度记为 $\Lambda_s$，均值为 $L_s(x,y)\,dx\,dy$。在 $\Lambda_s$ 上记带权条件期望为 $E_{s;xy}$。本页也可只对每对小格胞把测度累加，使用累加后归一化的读数。所需的 $E_{s;xy}$ 仅取有限个面窗，有可数逼近。写 $E_s$ 为原面律下期望。对各非负窗读数作二阶偏导均非负的光滑函数 $F$，由删图序有
$$
                  E_{s;xy}F\le E_s F .                               \tag{3}
$$
取二次函数并记
$$
    D_s(x,y;z,u)=K_s(z,u)-E_{s;xy}[X_s(z)X_s(u)] .
$$
此式是窗配对的密度。逐边 (3) 及其双标记识别给 $0\le D_s(x,y;z,u)\le K_s(z,u)$。在 $L_s=0$ 处令 $D_s=0$。更重要的是
$$
 \boxed{\quad
    -\dot U_s(x_1,\ldots,x_4)
       =\sum_{i<j} L_s(x_i,x_j)D_s(x_i,x_j;x_k,x_l),
     \qquad \{k,l\}=\{1,2,3,4\}\setminus\{i,j\}.
 \quad}                                                             \tag{4}
$$
对四次原矩用逐边式，每一项为 $-L_s(x_i,x_j)E_{s;x_ix_j}[X_s(x_k)X_s(x_l)]$。对三项 Wick 配对之和同样微分，给相应的 $-L_s(x_i,x_j)K_s(x_k,x_l)$。两者相减即得。点互异足够，按非负性可直接积分。特别对称非负 $h\in L^2(A^4)$ 有
$$
          \int_a^b\!\langle h,L_sD_s\rangle ds
                          =\tfrac16\langle h,U_a-U_b\rangle .         \tag{5}
$$
这里 $L_sD_s$ 只取 (4) 中的 $12$ 项。用 (5) 时无需知道标记位置固定后的 $D_s$ 是否为平方可积核。

## 固定布局的二阶与四阶界

令 $*$ 是 $a$ 或 $b$。在实际格上写 $\Gamma(Y)=\operatorname{Cov}(X_*\mid Y)$，暂省略格下标。给定报告只加实线性场。跨片方向的二阶偏导 $D^2_Y l_*$ 为 $t\Gamma(Y)$，再取任意两次偏导是 $t^2$ 乘相应后验四阶累积量。边际积律对上述导数没有贡献。故以非负的四个方向作四重增量，前两个分别支于不同面片，则
$$
              |\Delta_1\Delta_2\Delta_3\Delta_4 l_*|
              \le t^2 H(v_1,v_2,v_3,v_4).                          \tag{6}
$$
右边用 (1) 与四个方向配对。先在格上对四增量积分，再按[刚片稿 (5)](../../entropy.md)同时传递十六个平移值，得连续报告的 (6)。

另有**匹配布局下的平均二阶界**。在格上让报告精度从 $0$ 增至 $t$，写 $\Gamma_u$ 为时刻 $u$ 的协方差。后验均值鞅相对创新 Brownian 运动的系数为 $\Gamma_u$，所以
$$
       K_*-E\Gamma_u=\int_0^u E\Gamma_v^2\,dv .
$$
亦可对有限自旋表求导验证。由 $0\le\Gamma_v\le K_*$ 逐项，先得 $K_*-E\Gamma_u\le uK_*^2$。将
$K_*^2-\Gamma_u^2=K_*(K_*-\Gamma_u)+(K_*-\Gamma_u)\Gamma_u$
取均值再用一次，得到逐项的
$$
       K_*-tK_*^2\le E\Gamma_t
                         \le K_*-tK_*^2+t^2 K_*^3 .                 \tag{7}
$$

对连续端点的 $l_*$ 用[刚片稿的有限维光滑化](../../entropy.md#保持混差的有限维逼近)，记 $l_*^{(n)}$，其正平均算子记 $S_n$，令
$$
       F_n(X)=E_W[l_*^{(n)}(\sqrt t\,X+W)],\qquad
       M_n(x,y)=E_*D^2_{xy}F_n(X_*).
$$
在前两个指标跨片时，$\left|D^4 F_n\right|\le t^4 H_n$，其中 $H_n=(S_n^*)^{\otimes4}H\to H$ 于 $L^2$，并且 $0\le D^2 F_n\le t^2S_n^*K_*S_n$。这由 (6) 和[二次稿 (3)](motion.md)经正平均后再微分给出。

当 $n\to\infty$，$M_n$ 在跨片区域弱二次收敛到核 $M_*$，且
$$
             t^2(K_*-tK_*^2)\le M_*
                   \le t^2(K_*-tK_*^2+t^2K_*^3).                  \tag{8}
$$
确实，跨片有一致二次上盖。在任意跨片的固定 $u,v\in L^2(A)$ 上，
$$
 M_n(u,v)=t E[W(u)W(v)l_*^{(n)}(\sqrt t X_*+W)] .
$$
白噪声分部积分后右端收敛到 $l_*$ 的相应值。同一表达在格近似中收敛到同一极限。为核实这一点，先用[刚片稿 (5)](../../entropy.md)把 $l_{*,R}(H_{0,R}^{1/2}Z)$ 与 $l_*(H_0^{1/2}Z)$ 放在同一份标准白噪声 $Z$ 上，$R$ 是格宽分母。两者之差依概率趋零，且固定几何下双向密度比一致有界。实际报告相对匹配边际 Gaussian 积律一致绝对连续，由 t13v 的强密度及分离赔率即可。故在实际格报告上，$l_{*,R}$ 可用同一批有界连续柱函数逼近，误差在二次均值下一致趋零。这里取极限 $l_*$ 的柱函数逼近，再用 $H_{0,R}^{1/2}\to H_0^{1/2}$ 的算子范数收敛。柱函数与 $W(u)W(v)$ 的共同期望按场收敛和独立噪声收敛。由此可将格上 (7) 用非负 $u,v$ 配对传递，$K_{*,R}\to K_*$ 于算子范数，便得 (8)。

## 与端点读数的差

对固定的 $n$，$F_n$ 只读有限个非负小窗。以小格胞指标为窗时，把它们在片内作非负光滑逼近，再用双标记的均值上盖即可用[刚片稿 (6)](../../entropy.md)。所以
$$
 E_a F_n-E_b F_n=
       \tfrac12\int_a^b\iint L_s(x,y) E_{s;xy}D^2_{xy} F_n\,dx\,dy\,ds .
$$
在右边先把 $E_{s;xy}$ 换成 $E_s$。对固定的跨片 $x,y$，函数
$$
 X\longmapsto \tfrac{t^4}{2}\langle H_n(x,y,\cdot,\cdot),X^{\otimes2}\rangle
                         \ \pm D^2_{xy}F_n(X)
$$
在小格胞坐标上的二阶偏导均非负。由 (3)，替换在这一处的绝对费用至多
$\tfrac{t^4}{2}\langle H_n(x,y,\cdot,\cdot),D_s(x,y;\cdot,\cdot)\rangle$。
再把 $E_s$ 换成 $E_*$。对同样的两函数用逐边运动式，期望均沿运动非增，故费用至多
$\tfrac{t^4}{2}\langle H_n(x,y,\cdot,\cdot),|K_s-K_*|\rangle$。
令 $B=K_a-K_b$。对第二笔用 $H_n$ 的全对称性和 $L_s=-\dot K_s$，有
$$
 \int_a^b\langle H_n,L_s\otimes |K_s-K_*|\rangle ds
                    =\tfrac12\langle H_n,B^{\otimes2}\rangle .
$$
对第一笔用 (5)，令 $n\to\infty$ 即得
$$
 \boxed{\left|E_{P_a-P_b}l_*-\tfrac12\langle B,M_*\rangle\right|
       \le \tfrac{t^4}{24}\langle H,U_a-U_b\rangle
                     +\tfrac{t^4}{8}\langle H,B^{\otimes2}\rangle .} \tag{9}
$$
这里 $B$ 只在跨片处非零，属于二次空间。两次替换都未假设错配报告的后验条件均值仍为原信号的鞅。

## 分段求和

由相对熵非负，
$$
       E_{P_a-P_b}l_b\le I_a-I_b\le E_{P_a-P_b}l_a .
$$
每个小段使用同一个 (1)。对 (9) 分段求和，网格趋零时第二项消失，因 $K_s-K_0$ 在跨片二次空间中绝对连续。第一项精确望远镜。用 (8)，端点的主项及上盖中额外的算子立方分别收敛到相应路径积分。这里 $K_s$ 在算子范数连续，跨片幂核在二次空间连续，可将 $K_s$ 展成块对角部分加上跨片二次核来验证。并且
$$
              T_j(a,b)=j\int_a^b\langle L_s,K_s^{j-1}\rangle ds .
$$
先在环积内微分，再用非负性和跨片正距。于是得到 (2)。本页没有确定 (9) 中第一笔替换的符号。
