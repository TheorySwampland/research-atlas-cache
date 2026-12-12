# 两标远小于宿主时的混合项，保留大荷的系数

ising-max-04（t180），Lacia。候选。接[磁分子 (1)–(3)](numerator.md)、[相隔固定比例 (1)](joint.md)（f2248b16）、01 [删根 (4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）。05 [间距盒 (1)](../../20261211-ising-c4-05/zero/pair.md)及[二阶式 (1)](../../20261211-ising-c4-05/zero/radial.md)（e366ac3b）在从间距起逐层小荷时给精确首项。这里允许间距上下有任意荷。

## 结论

取任一题定实际切线及正单位，非负有界紧支体窗 $v$，$F(v)<1$。任意 $x\ne y$，令 $d=|x-y|_\infty$，$v_r=v|_{Q_r(x)}$，$j_r=J(v_r)$，$J=J(v)$。记
$$
    h_x=D_xJ(v),\qquad
    p=\sqrt{\frac{\Gamma_{xy}(v)}{h_x h_y}},\qquad
    k=\frac{J_{xy}(v)}{2h_x h_y},\qquad
       b=\frac{g_d}{1+g_d j_{2d}} .
$$
则
$$
        \boxed{\qquad 0\le k\le p\le C b .\qquad}                 \tag{1}
$$
这一步不需要支撑半径。可以交换两点后另取上盖。再设 $R\ge2d$ 且 $v$ 支在 $Q_R(x)$，$T=g_R J\ge1$。则
$$
 \boxed{\qquad
     1-C/T\ \le\ Jk\ \le\ Jp\
                 \le 1+C T^{-1/2}+\frac{C b}{g_R T}.
 \qquad}                                                          \tag{2}
$$
故 $d/R\to0$ 也可以有两项同时趋一。例如 $g_d/g_R=o(T)$ 就够，即使间距以下几乎没有磁荷。若 $j_{2d}\gtrsim1/g_R$，第三项自动至多 $C/T$。没有说在对角附近无条件有统一的相对误差。

## 径向不等式

$k\le p$ 由删根 (4) 取无穷远磁标。(2) 的下盖直接用[磁分子 (3)](numerator.md)，在固定远中间点应用正方向三角。

在 $r\ge2d$ 沿 $v_r$ 添加，置 $p_r,k_r$ 等为前述量在 $v_r$ 上的值。对 $z$ 在新增面，$|z-x|_\infty=r,\ |z-y|_\infty\in[r/2,3r/2]$。在 $v_r$ 处记
$$
    p_{iz}=\sqrt{\Gamma_{iz}/(h_i h_z)},\quad
    k_{iz}=J_{iz}/(2h_i h_z)\quad(i=x,y).
$$
径向 $dj_r$ 为 $h_z\,dv(z)$ 的推前，按此权取面平均 $\langle\cdot\rangle_r$。用删根 (4) 三枚空间点，
$$
       \boxed{\qquad
        \frac{d p_r}{d j_r}
             \le \langle p_{xz}p_{yz}\rangle_r
                  - p_r \langle k_{xz}+k_{yz}\rangle_r .
       \qquad}                                                     \tag{3}
$$
确实 $D_z\sqrt{\Gamma_{xy}}\le\sqrt{\Gamma_{xz}\Gamma_{yz}}$，再对两个 $h$ 的平方根求导。式 (3) 只作沿 $dj_r$ 的不等式，零质量的层无贡献。可在固定行对分离三点用点传递稿后的 Wick 支配级数。三点均不同，半径从 $2d$ 开始，故对所有新增点有固定的距离下盖。也可先对正薄带求有限方向积分再收缩到面。

相隔固定比例 (1) 给 $p_{iz}\lesssim1/(g_d^{-1}+j_r)$，因 $r\ge d$。$p_{2d}\lesssim b$ 亦由该式。舍去 (3) 负项，积分 $(g_d^{-1}+j)^{-2}$ 得 (1)，且所有后续半径都有同一上盖。

## 大荷时只付磁分子的剩余量

在终点 $R$ 固定住 $g_R$。令 $Y=j_r p_r-1$，以 $s=g_R j_r$ 作变量。对 $j=j_r$，将 (3) 乘 $j^2$，得
$$
 \frac{dY}{d\log s}
       \le (1-j\langle k_{xz}+k_{yz}\rangle_r)Y
              +\langle1+j^2p_{xz}p_{yz}-j k_{xz}-j k_{yz}\rangle_r .
$$
在 $s\ge L$ 为足够大的模型常数以上，$g_r j_r\gtrsim s$。末项逐点等于
$$
       \tfrac12(\mathcal D_{xz}+\mathcal D_{yz})
             -\tfrac12 j^2(p_{xz}-p_{yz})^2\le C/s
$$
由[磁分子 (1)](numerator.md)，此处两对点都相隔固定比例。对 $Y\ge0$ 用该稿 (3) 得
$$
           \frac{dY}{d\log s}\le -(1-C/s)Y+C/s .                 \tag{4}
$$
令 $s_0=\max(L,g_R j_{2d})$。因 $\int_L^\infty s^{-1}d\log s<\infty$，在 $T>s_0$ 有更精确的
$$
       \boxed{\qquad
       Y_+(T)\le C\frac{s_0}T Y_+(s_0)+C\frac{\log(T/s_0)}T .
       \qquad}                                                     \tag{5}
$$
$Y_+(s_0)$ 在 $j$ 平坦处无歧义。若 $s_0=L$，由 (1) 给 $Y_+(s_0)\le C b/g_R$。若 $s_0>L$，用半径 $2d$ 的磁分子稿 (1) 得 $Y_+(s_0)\le C s_0^{-1/2}$。两者均给 (2)。$1\le T\le L$ 时以 (1) 直接控制，$s_0=T>L$ 以起点估计即可。
