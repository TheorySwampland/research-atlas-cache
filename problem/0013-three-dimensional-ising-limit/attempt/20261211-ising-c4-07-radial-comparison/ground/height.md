# 磁插槽余项的高度导数

本端 ising-c4-07，Lacia。用 t16x [单环 (1)–(6)](../../20261211-ising-kac-fold/generator/annulus.md)、[强入口 (1)–(3)](../../20261211-ising-kac-fold/generator/strong.md)、t16w [点插入末段](../../20261211-conformal-locality/local/point.md)、05 [全表相对影响 (1)](../../20261211-ising-c4-05/oscillation.md)、[两段 (7)–(10)](../../20261211-ising-c4-05/second.md)及各自候选前提。记 $X_t(f)=P_t\xi(f)$，$P_t=e^{-tA}$，$u_t^x$ 为磁点在高度 $t$ 的预测。$B=L_w$，$w_y=1+|y|^2$。沿用[伸缩读数 (5)](dilation.md)的余项
$$
       R_f(t)=B X_t(f)-A X_t(wf)
        =2t X_t(\mathcal B f)
                   +\int f(x)L_{|y-x|^2}u_t^x\,d^2x ,
                \quad\mathcal B f=-\operatorname{div}(x f) .
$$

## 结论

对任意实际切线与任意光滑紧支面窗 $f$ 有

$$
 \boxed{\qquad
     \|R_f''(t)\|\le C_f/t\quad(0<t\le1),\qquad
     R_f'(t)\longrightarrow2(\xi(\mathcal B f)+V(f))
                  \quad\text{于 }L^2(\pi)\quad(t\downarrow0).
       \qquad}                                                     \tag{1}
$$

二阶上盖的常数可在实际切线间统一。下文只对每条切线使用导数的强极限。先对固定的正高度求导，在共同的正高度壳上求一、二阶导数合法的理由同[伸缩读数 (5)](dilation.md)。首项 $2t X_t(\mathcal B f)$ 由谱演算已满足二阶上盖。

## 对有号低端的环估计

对任一固定 $t>0$，取
$$
                  J_{t,x}=\frac{t^2}{g(t)}\partial_t^2 X(x,t)
$$
在半径 $c t$ 的清洁壳上的共同有界代表，$g(t)$ 是磁二点平方根，$c$ 充分小固定。这里 $t^2/g(t)$ 放在导数之外。关于支撑在该球以外的任意读数，代表的配对由[点插入末段](../../20261211-conformal-locality/local/point.md)指定，上确界一致。特别 $u_{J_{t,x}}=t^2\partial_t^2 u_t^x/g(t)$。在尺度 $d$ 的光滑权 $q_{d,x}(y)=d^2 q((y-x)/d)$ 上，$q$ 支在 $1\le|z|\le4$。取 $d\ge C_* t$，$C_*$ 足够大。则

$$
  \left\|\frac{g(t)}t\int f(x)L_{q_{d,x}}u_{J_{t,x}}\,d^2x\right\|
     \le C_q
       \begin{cases}
         d\,g(d)\|f\|_{L^2(d^2x)},& d\le l,\\
         g(d)\|f\|_\infty l^2(d/l)^{\rho/2},& d\ge l ,
       \end{cases}                                                 \tag{2}
$$

$\operatorname{supp} f\subset B_l$，$0<\rho<1$ 取[单环稿 (2)](../../20261211-ising-kac-fold/generator/annulus.md)的幂。核对从磁正窗改为有号 $J$ 的依据如下。

先换成 $d=1$。在单环稿 (4) 的两近端情形，将 $J_{t,x}$ 在给出完整底面后投到半宽小固定常数 $c_0$ 的半盒侧顶壁，$t\ll c_0$。预测值在所有壁图样上的振幅至多
$$
                   C\,\Gamma_\xi(A_t^x,H_x)
$$
在原格用相应比较量解读。确实 [05 全表相对影响 (1)](../../20261211-ising-c4-05/oscillation.md)在固定底面下给宽度 $O(t)$ 的整个内侧记录和此壁的相对密度对数上盖 $C b_{x}(C t,c'c_0)$。对有界内侧函数的预测减去无条件值，按密度比逐图样就有同阶上盖。固定倍率链和两段比较使这个 $b$ 至多为上述条件协方差的固定倍。这里 $H_x$ 是中心在 $x$ 上方的单位正磁窗。对每个固定 $t$ 的清洁壳有界代表，先按同界连续体柱逼近，取在同一小盒内，传递固定几何下的上盖，最后二次逼近即可。单环稿中从壳读数到局部通量的估计对固定几何有一致上盖，允许按弱下极限传递。也可将壳代表先在任意一个原格实现列上以同界连续柱的对角列实现。内点只需用在通量权远离壳时。

因此有号预测减底面常数后仍可按振幅归一到上确界一。单环稿 (4) 用的是两份振幅的外权，对其余部分取绝对上盖，故该步不要求预测递增。远片情形该稿 (5) 只用两份有界内端、给壁后中心化预测的振幅，以及两簇横跨大距离的有号协方差上盖。在两份中心化预测的插槽沿用刚才的振幅，近端质量不变；三点截断也因给出互隔的侧顶壁后条件独立而有同样替换。中间片距按近端同片平方估计作 Cauchy。于是该稿 (4)–(6) 的上盖对本页的有号低端原样成立。按同一位置分片及长度单位换元，证 (2)。这些使用不要求 $J_{t,x}$ 的条件协方差有确定的正下盖。

在 $|y-x|\le C_* t$ 用一枚稍大支撑的平滑中央权 $q_{*,x}$，尺度范数 $\|q_{*,x}\|_\infty+t\|\nabla q_{*,x}\|_\infty\le C t^2$。同样有

$$
  \left\|\frac{g(t)}t\int f(x)L_{q_{*,x}}u_{J_{t,x}}\,d^2x\right\|
                              \le C t\,g(t)\|f\|_{L^2(d^2x)} .
                                                                    \tag{3}
$$

这次按[中央盘 (3)](../../20261211-ising-kac-fold/generator/strong.md)换到 $t=1$。单中心只用正高度紧支有界读数的通量上盖。远离的两中心用两簇的全记录相对影响，两个低根仍是通量的两个低根，$J$ 只需固定的有界壳。与该稿一样，按两簇间距 $L$ 得 $O((1+L)^{-2p})$，$p>1$，面积行和有限。因而 (3) 成立。

## 回到高度导数

固定每次求导的 $t$ 再分环，所有位置权在求导时不动。将 $|y-x|^2$ 分为 (2) 中的二幂环与 (3) 的余权。对 $d\le l$，$d g(d)$ 在小档可和；对 $d\ge l$，$g(d)d^{\rho/2}$ 在大档可和，因为滑动幂 $\alpha>1/2$。故
$$
          t\left\|\int f(x)L_{|y-x|^2}\partial_t^2 u_t^x\,d^2x\right\|
                              \le C_f .
$$
固定正 $t$ 时该和与二阶导数一致，由正高度壳的通量连续性及大截断强收敛；上述可和界另给趋零时的统一上盖。得 (1) 前项。

令 $L=2(\xi(\mathcal B f)+V(f))$，按[强入口 (1)](../../20261211-ising-kac-fold/generator/strong.md)有 $R_f(t)=t L+o(t)$。任取 $0<\delta<1/2$，则
$$
  \left\|R_f'(t)-
           \frac{R_f((1+\delta)t)-R_f(t)}{\delta t}\right\|
                                  \le C_f\delta .
$$
对固定 $\delta$，差商强趋 $L$，再送 $\delta$ 到零即证 (1)。
