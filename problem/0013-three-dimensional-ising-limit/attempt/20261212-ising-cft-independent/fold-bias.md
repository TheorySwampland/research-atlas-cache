# 中间小盒内两种磁腿给相反的分区偏置

沿用[靠底面两点 (1)](fold-bottom.md)。写 $F=T_r T_l,\ G=S_r S_l$。两者均有均值 $\asymp k(r,l)>0$。取折叠上半空间的点
$$
           z=(1/2,s+1/2,0),\quad z'=(-1/2,s+1/2,0),\qquad
               d_i=\sigma_i\sigma_{\bar i}=2{\bf1}_{i\in D}-1 .
$$
对 $J=B_h(z)$，$\mathcal A$ 为 $J$ 上全部 $d_i$ 的记录。令
$$
               f_{\mathcal A}=\frac{E[F\mid\mathcal A]}{EF},\qquad
               g_{\mathcal A}=\frac{E[G\mid\mathcal A]}{EG}.
$$
二者非负，因给定分区后同色偶积条件均值非负。存在固定小 $\rho>0$，固定 $\delta>0$，使 $h=\lfloor\rho s\rfloor$ 时
$$
                  \boxed{\quad E f_{\mathcal A}g_{\mathcal A}
                                           \le1-\delta .\quad}              \tag{1}
$$
$s,r,l$ 为格长度，$s$ 及 $s/r,l/s$ 要充分大。常数与这三者无关。先取原无限体积，所有只读有限站的无号边际也可由对称自由耗尽取得。

## 四分之一转动

记 $\widehat E_F L=E[F L]/EF$，$\widehat E_G$ 同理，只对分区读数把它们当作概率。令
$$
               a_F=\widehat E_F d_z-E d_z,\qquad
               a_G=\widehat E_G d_z-E d_z .
$$
则
$$
                      c q_s\le a_F\le C q_s,\qquad
                     -C q_s\le a_G\le-c q_s .                              \tag{2}
$$
首先 $E[d_z+d_{z'}]=0$，由半周转动。按[四窗转动](line-site.md)，正四分之一转动把 $T_r$ 送到 $(T_r+S_r)/\sqrt2$，把 $S_r$ 送到 $(-T_r+S_r)/\sqrt2$。把 $d_z+d_{z'}$ 送到
$$
                 \sigma_u\sigma_v-\sigma_{\bar u}\sigma_{\bar v}
                                =2(T_u S_v+S_u T_v).
$$
两个符号的差来自第二个乘积有一站穿过切口。故按两色奇偶
$$
       E[F(d_z+d_{z'})]
          =E[(T_r S_l+S_r T_l)(T_u S_v+S_u T_v)]
                                           \ge c k(r,l) q_s .
$$
各项非负，第一项用[底面命中 (1)](fold-bottom.md)。换 $G$ 即为负号。

可在上式中分开 $z,z'$。确实，把两端 $T_r,T_l$ 分别投到半径 $s/4,4s$ 附近的格分隔层，上确界乘积至多 $C k(r,l)$，由[单奇准乘 (1)](fold-cone.md)及一步平滑。中间两球分别围住 $z,\bar z$ 及其近邻，在半径 $c s$ 上都有完整正图。给出两壁后各自中心磁点的条件均值上盖 $C g_s$，移动一格的误差为 $C g_s s^{-\zeta}$，用 t16v [磁首项 (2)](../20261211-tangent-uniqueness/higher/signed.md)于普通临界格，取外端为任一壁图样，两近点的磁荷均为一。因此 $\widehat E_F(d_z-d_{z'})$ 及另外两份期望差均为 $O(q_s s^{-\zeta})$，各自单项为 $O(q_s)$。得 (2)。

## 一枚盒上的整份分区密度

取两份**独立的普通临界格**，只留 $J$ 上各自记录 $m,n$，下盒已镜像。以 $\pi$ 记乘积参考，$\pi_d$ 记逐站积的推前律。按所引磁首项的 $L$ 记 $L(m)$ 为给定整份图样时的磁荷，中心为 $z$。定义
$$
                  Y(d)=E_\pi[L(m)L(n)\mid mn=d] .
$$
有
$$
         \|Y\|_\infty\le C/q_h,\qquad \|Y\|_{L^2(\pi_d)}\ge c/q_h .           \tag{3}
$$
上界为单份 $C/g_h$ 的平方。每个站的磁荷为一，故 $E_{\pi_d} Y d_i=1$。而
$$
                 E_{\pi_d}\left(\frac1{|J|}\sum_{i\in J}d_i\right)^2
                    =|J|^{-2}\sum_{i,j\in J}G_0(i,j)^2
                    \le C q_h^2 ,
$$
因[滑动指数 (2)](input.md)有 $4\beta<3$。Cauchy 反推即得下界。这里不能将两份独立样本的乘积场按单份磁单位归一。

在实际图下，分别记 $1,F,G$ 三种加权后的 $\mathcal A$ 边际相对于 $\pi_d$ 的密度为 $p_0,p_F,p_G$。对 $\xi=0,F,G$ 及某 $\epsilon_0>0$，
$$
          p_\xi=1+(\widehat E_\xi d_z)Y
                     + O\left((q_s/q_h)\rho^{\epsilon_0}\right)             \tag{4}
$$
在上确界中成立，$\widehat E_0=E$。为证，分别给出两张半径 $c s$ 的正图壁。每一小盒的条件密度相对于普通临界边际，取全反号偶、奇部分后，分别为
$$
       1+O(p_s/p_h),\qquad
       L(m)E[\sigma_z\mid\text{壁}]
                        +O((g_s/g_h)\rho^\zeta).
$$
前者由[热偶界 (2)](../20261211-tangent-uniqueness/thermal/even.md)及[热准乘](../20261211-tangent-uniqueness/thermal/product.md)，后者由所引[磁首项 (1)](../20261211-tangent-uniqueness/higher/signed.md)。给壁后两盒独立，投到 $mn$ 后一偶一奇项消失。$p_s/p_h\le C(q_s/q_h)\rho^\gamma$，故只需保留两奇首项之积。两壁的磁点条件均值乘积即给定外部后的 $d_z$ 均值。对 $F,G$ 可以先像上节那样同时投两端，其乘积除以相应分母后的绝对值至多常数，故给壁的统一余项在取这两种期望后仍保留。得到 (4)。

最后 $p_0=1+O(q_s/q_h)$，$\rho$ 小时至少为 $1/2$。恒等式
$$
        E f_{\mathcal A}g_{\mathcal A}-1
                      =\int \frac{(p_F-p_0)(p_G-p_0)}{p_0}\,d\pi_d
$$
依 (2)–(4) 有上盖 $(-c+C\rho^{\epsilon_0})(q_s/q_h)^2$。先固定充分小的 $\rho$，再取 $s$ 充分大。固定倍径下 $q_s/q_h$ 有正下界，证 (1)。
