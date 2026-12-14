# 一枚偏移的矩阵序和整条磁轴的平方恒等式

## 1　有限图上移动一枚偏置

承接[偏置守恒](biasbalance.md)。这里先只用[有限图矩阵场序 (1)](matrixghs.md)。在任一有限二体铁磁 Ising 图上，$C(z)$ 表实外场 $z$ 时的协方差，给严格正列 $w$，置
$$
                  K^w(h)=\int_{\mathbb R}C(tw+h)\,dt .
$$
$K^w(h)w=2\mathbf1$，故差矩阵杀掉 $w$。对任一站点 $i$ 有
$$
             \boxed{\quad K^w(a e_i)\succeq K^w(b e_i),
                                       \qquad |a|\ge |b| .\quad}    \tag{1}
$$
特别地，用任意有号探针读这份偏置积分，其他场固定为同步变化时，推迟或提前一个站点都会使积分增加。证明容许非均匀斜率。

记第 $i$ 站磁化为 $m_i$，并令
$$
 L_i(z)=\operatorname{arctanh}m_i(z)
  = z_i+\tfrac12\log\frac{Z_{-i}(z_{-i}+J_i)}{Z_{-i}(z_{-i}-J_i)},
 \qquad B=\nabla L_i,\qquad D=\nabla^2 L_i .
$$
$J_i$ 为连到该站的非负耦合列。$B,D$ 与 $z_i$ 无关，$B_i=1$，其余分量由 FKG 非负。$D$ 的非平凡块是两种删站场下协方差之差的一半，故在 $t\ge0$、$z_{-i}=tw_{-i}$ 时，$D\preceq0$，因为 $|tw_{-i}-J_i|\le tw_{-i}+J_i$。按第 $i$ 站条件化，
$$
            C=A+m_i D+(1-m_i^2)BB^\top,
$$
其中 $A$ 为两份条件协方差的算术平均，补零行列。沿 $tw$ 令 $m_a=\tanh(L_i(tw)+a)$，对固定列 $v$ 写 $\lambda=(B\cdot v)/(B\cdot w)$，有
$$
 v^\top(K^w(ae_i)-K^w(be_i))v
             =\int (m_a-m_b)D[v-\lambda w,v-\lambda w]dt .          \tag{2}
$$
确实外积差为 $(m_a-m_b)'(B\cdot v)^2/(B\cdot w)$，分部后用 $B'=Dw$ 即得。$B\cdot w\ge w_i$，边界消失。$B$ 关于 $t$ 偶，$D$ 奇，在 $t>0$ 折合两侧，乘 $D$ 的系数是
$$
 (m_a+m_{-a})-(m_b+m_{-b}),\qquad
 m_a+m_{-a}=\frac{2\sinh(2L_i(tw))}
                      {\cosh(2L_i(tw))+\cosh(2a)} .
$$
系数非正，得 (1)。

### 不能把 (1) 逐站累加成径向序

三个站，$w=\mathbf1$，$J_{12}=J>0,J_{13}=B>0,J_{23}=0$。取 $h=(B,0,-L)$，$v=(1,-1,0)$。对任意固定 $\lambda>0$，
$$
        v^\top K^w(\lambda h)v\longrightarrow
             v_{12}^\top K^{(1,1)}_{12}((\lambda-1)B,0)v_{12}
                         \qquad (L\to\infty).
$$
每个有限 $t$ 第三站钉负。尾部只看前两站，其方差由单站条件场下界以 $C_{\lambda,J,B}e^{-2|t|}$ 控制，两站方差之和的两倍控制所求量。故可用支配收敛。二站图中 (1) 对本探针在 $|a|>|b|$ 时严格，因删站的 $D_{22}$ 在 $t>0$ 严格负，且 $v_2-\lambda(t)w_2\ne0$，这里 $\lambda(t)$ 指 (2) 的投影系数。因此充分大有限 $L$ 时
$$
                    v^\top K^w(h)v < v^\top K^w(h/2)v .
$$
整体偏置可加常量，故反例的 $h$ 也能取成非负。它只否定射线上任意两剂量之间的矩阵序，未否定 $K^w(h)\succeq K^w(0)$ 这一更弱问题。也不把三站反例当成临界原格上的反例。

## 2　连续场的正平方与流速

取[三腿正核 (3)–(5)](flowmode.md)的实际切线及候选条件，$t>0$，$m=p'(t)$，$\chi=m'$。现在固定原点，令 $C=C_t(0,\cdot)$，$N=N_t$ 为负三点连通核，$v$ 为实光滑紧支测试，$c(t)=C[v]$，$u(t)=c(t)/\chi(t)$。则
$$
  N[1,1]=-\chi',\qquad N[v,1]=-c',\qquad
  N[v-u,v-u]=N[v,v]+(c^2/\chi)' .
$$
常数槽使用指数尾，$\chi'<0$ 由逐动量下界在零点给出。对 $T\ge0$，
$$
 \boxed{\quad
 \begin{aligned}
 H_T(v)&:=\int_T^\infty \{mN[v,v]-c^2\}\,dt\\
       &=m(T)c(T)^2/\chi(T)
                +\int_T^\infty m N[v-u,v-u]\,dt\\
       &\ge m(T)c(T)^2/\chi(T)
           +\int_T^\infty\frac{m\chi^2}{-\chi'}\,|u'|^2dt .
 \end{aligned}\quad}                                               \tag{3}
$$
$T=0$ 取首项零。等式因 $m'=\chi$，不等式将 $v-u$ 再投到常数槽。这一式给出归一化磁化率分布 $C/\chi$ 在**磁场参数**上的速度控制。

说明可积性。近零处 $c$ 有界，$N[v,v]$ 由[近对 (1)](flowjet.md)受 $C_v m$ 控制。大场时 $m\int N=m(-\chi')\lesssim\chi^2$，$|c|\le C_v\chi$，由[逐动量 (1)](flowmode.md)的 $k=0$ 上界及 $\chi\asymp R^3m^2$。$\chi^2$ 在大 $t$ 可积，每档至多 $C R^3g(R)^3$。上端 $m c^2/\chi\lesssim m\chi$ 趋零。故有限区间恒等式有上述极限。对有限区间 $[T,T']$，$H$ 被积项恰是 $-\frac12$ 倍的
$$
    \left.\partial_\lambda^2
                E_{t+\lambda v}[X(0)]^2\right|_{\lambda=0},
$$
这里平方指均值平方。用局部磁窗收点，固定 $t>0$ 时磁倾斜微分由局部指数矩，近碰撞的可积上盖给极限。未交换未经控制的全轴非线性微分。

## 3　在每个半径上严格的两个下盖

取 $v$ 为距离锚点 $r>0$ 处的点质量，以窄窗极限理解。(5) 的位置对角给 $N[v,v]=2m C_t(r)$。于是
$$
 \boxed{\quad
 \int_0^\infty [2m(t)^2 C_t(r)-C_t(r)^2]\,dt
      \ \ge\ \int_0^\infty\frac{m\chi^2}{-\chi'}
           \left|\partial_t\frac{C_t(r)}{\chi(t)}\right|^2dt
                  \ \asymp\ \frac{g(r)^3}{r^3} .\quad}              \tag{4}
$$
左端也有相同上界。换到 $r=1$ 磁单位，$t$ 换成 $t M(r)$，两边共同因子 $g(r)^4/M(r)$。在该单位，小 $t$ 用 $C_t(r)\le G(r)$，大 $t$ 用[近对 (1)](flowjet.md)换锚到两枚邻近读数后以两条远二点的指数尾控制 $N$，故窄窗可去，导数下盖用 Fatou。$C_t(1)/\chi(t)$ 在某固定小正 $t_0$ 一致有正下盖，因 $C_t(1)\ge1-m^2$。在更小的固定 $t_1>0$ 可使其一致小于此下盖一半，因 $\chi\to\infty$。在 $[t_1,t_0]$ 上权一致有正下盖，Cauchy 不等式给出严格量级。此处两项先作差再积分，靠近 $t=0$ 被积函数确为负。

## 4　对所有锚点求和

把 (3) 中的锚点移至 $x$，相应形式记为 $H_0^x$，则
$$
 \begin{aligned}
   \int H_0^x(v)\,dx
       &=\int |\widehat v(k)|^2\, B(k)d\bar k,\\
   B(k)&=\int_0^\infty W_{m(t)^2}(k)
                     [\chi(t)-W_{m(t)^2}(k)]\,dt
           \asymp r^3 g(r)^3,\qquad r=|k|^{-1},\ k\ne0 .
 \end{aligned}                                                      \tag{5}
$$
先在 $t$ 内紧段求和，第一项由平移和三点对称变为 $-m\partial_t W$，第二项为 $-W^2$。端点 $mW$ 在两端为零，对每个 $k\ne0$ 用 (1) 的谱上盖即可。分部后 $0\le W\le\chi$，故两项的原始全积分各自有限，只须证 $\int_0^\infty W\chi\,dt\lesssim r^3g(r)^3$。在 $t\le 1/M(r)$ 用 $W\lesssim V(r)$，积分 $\chi$ 得 $O(g(r))$，其余分档用 $\chi^2$，如第 2 节。乘 $|\widehat v|^2$ 后零点可积、远处可和。第一项在位置亦非负，故可先用 Tonelli 再认定积分。下盖取 $t$ 为 $1/M(r)$ 的充分小固定倍数的一段，$R\gg r$，由 (1) 有 $W\asymp V(r)$ 及 $\chi\ge 2W$。该段 $\chi\,dt$ 总量可比 $g(r)$，得 (5)。

(3)–(5) 连接偏置对角的非线性响应、归一磁化率的速度和整个动量分布。代价具有确定的尺度量级，固定点上仍然严格正。对真实尺度变化，它须先去掉固定点本身的贡献，不能直接与[逐点稿 (5)](flowpoint.md)的周期二次累计量比较。
