# 极限型中的倒数测度不留奇异部分

ising-10，Lacia。沿用[变化起点 (1)–(7)](vary.md)及[投影 (1)–(5)](recover.md)的符号和候选前提。$P$ 已约化 $H=M^2$，$W:L^2(w\,dr)\to\operatorname{Ran}P$ 是长度乘法等距，$R=\infty$，$ds\ge w^{-1}dr$ 是变动密度倒数的局部测度极限，$ds(\{0\})=0$。本页先保留内点原子与奇异连续部分，再用磁压缩及 t16y 的剪切槽额外质量阶排除它们。

## 型域及速度

定义 $\mathcal B$ 为 $L^2(w\,dr)$ 中局部有界变差、取右连续版本且
$$
             da\ll ds,\qquad \dot a=da/ds\in L^2(ds)
$$
的函数，零端取右极限。以下点号只指这个导数。有
$$
  \boxed{\quad
     \operatorname{Ran}P\cap\mathcal V=W\mathcal B,\qquad
     \|M W a\|^2=\int|\dot a|^2ds,\qquad
                 \langle\Phi,W a\rangle=a(0).
         \quad}                                                     \tag{1}
$$
向量属于左边时，前页 (2)、(3) 给函数在右侧、点值及能量下盖，用到了 $\|W a\|^2=\int |a|^2 w\,dr$ 以减去 $z$ 项。反向对紧支 $a$ 取 $d$ 超过支撑且不是原子，按前页 (4) 的构造，用连续函数逼近 $\dot a$，终端费用趋零，故得反向及能量上盖。一般 $a$ 可乘半径 $n$ 上的平滑截断。确实 $c=dr/ds$ 满足 $c\le w$ 于 Lebesgue 几乎处处，所以截断微分的平方费用至多 $C n^{-2}\int |a|^2 w\,dr$。这证明 (1)，也说明取常数将导致普通零质量向量，故 $\int w=\infty$。

对内紧段平滑乘子 $\chi$，在 $W\mathcal B$ 上用长度速度平方为一的质量双交换子。由 (1) 与 $d(\chi a)/ds=\chi\dot a+\chi'a c$ 得
$$
       \int |\chi'|^2|a|^2 c^2 ds=\int |\chi'|^2|a|^2 w\,dr .
$$
这里只用 $\|M\chi Wa\|^2-\Re\mathfrak m(Wa,\chi^2 Wa)$，不要求二阶算子域。于是 $c=w$ 于 Lebesgue 几乎处处，因 $c\le w$ 且可在任意内紧小段取 $a,\chi'$ 非零。这给出
$$
           ds=w^{-1}dr+d\sigma,\qquad \sigma\perp dr .
                                                                    \tag{2}
$$
还不能从双交换子本身去掉 $d\sigma$。

## 在磁空间上得到满射

已知 $\operatorname{Ran} I\subseteq\operatorname{Ran}P$。反向沿 t16y [谱唯一性](../../20261211-scale-rigidity/lacunary/reduce.md#零端的谱唯一性)，把外层积分换成 $ds$。具体令 $\mathcal L$ 是 (1) 的非负自伴算子，在其算子域有
$$
              \dot a(r)=-\int_0^r w(y)(\mathcal L a)(y)\,dy
                             \quad ds\text{ 几乎处处}.              \tag{3}
$$
这是以 $b(r)=\int_{(r,\infty)}\xi\,ds$ 测试型式，再用 Fubini，$\xi$ 为内紧段任意连续函数。$\dot b=-\xi$，在原子处 $b$ 的跳跃也使用这个导数。$\dot a$ 因而有绝对连续代表，取零端值零。

取在 $\operatorname{Ran}P\ominus\operatorname{Ran}I$ 内且质量至多 $N$ 的向量 $h$。两者约化质量，故 $a_j=W^* H^j h$ 满足 $a_j(0)=0$；点源在单磁空间的型对偶中。由 (1) 及 $ds([0,L])<\infty$，在 $[0,L]$ 上 $|a_j|\le C_L(1+N)N^{2j}\|h\|$。由 (3)，
$$
            a_j(r)=-\int_{(0,r]} ds(x)\int_0^x w(y)a_{j+1}(y)\,dy .
$$
迭代时相邻两个外层变量严格有序，因为中间的 $w\,dr$ 无原子。于是 $k$ 次迭代至多付
$\big[ds([0,L])\int_0^L w\big]^k/k!$ 乘 $a_k$ 的上界，即使 $ds$ 含原子也成立。送 $k\to\infty$，再穷尽 $L,N$，得
$$
                  \operatorname{Ran}I=\operatorname{Ran}P.
                                                                    \tag{4}
$$

## 用一个非平坦的乘子穿过奇异部分

由 (4)，单磁空间约化真长度。故按[一次转动 (7)](rotation.md)，在 $W$ 坐标中磁压缩 $I I^*\mu(\cos(qx))$ 作用在单磁空间上恰为 $P_q(r)=(1+q r)e^{-q r}$ 的乘法。正弦部分因横反射为零。这里使用 02 任意横窗的完整证明，未用已撤回的高通捷径。

写 $u_\lambda=W^* I[(m^2+\lambda)^{-1}]$。由 (1) 的零端值变分，它满足
$$
    u_\lambda(0)=m_\lambda,\qquad
          \dot u_\lambda(r)=-1+\lambda\int_0^r w(y)u_\lambda(y)dy .
$$
同样用 (3) 的测试并保留点源项即可。$u_\lambda\ge0$，因为实函数取绝对值不增加 (1) 的型，跳跃处也满足这一点。还可避开正性，在任意固定 $[0,B]$ 用
$$
       |u_\lambda(r)-m_\lambda|
                \le\sqrt{ds([0,B])}\,\|M U_\lambda\|
                \le\sqrt{ds([0,B])\,m_\lambda} .
$$
$m_\lambda=\int(m^2+\lambda)^{-1}d\rho_X$ 在零端趋无穷。故选足够小的正参数开段，再取其内非零非负光滑紧窗 $\psi$，则 $u=\int\psi(\lambda)u_\lambda\,d\lambda$ 在 $[0,B]$ 有严格正下盖和有限上盖，$\dot u$ 绝对连续且有界，$(\dot u)'=w v$，$v=\int\lambda\psi(\lambda)u_\lambda\,d\lambda$ 有界。

在任意给定 $r_0\in(0,B)$，可取实窗 $c_0\in C_c^\infty(0,\infty)$，使
$$
  \int q^{2j} c_0(q)dq=0\quad(0\le j\le3),\qquad
   \chi(r)=\int c_0(q)P_q(r)\,dq,\quad \chi'(r_0)\ne0.
$$
确实 $-q^2 r_0 e^{-qr_0}$ 不是这四个单项式的线性组合。由 t16y [剪切留隙 (2)](../../20261211-scale-rigidity/lacunary/regularity.md#从剪切槽多取一次导数)，$F=\chi u$ 属于 $\operatorname{Dom}\mathcal L$，因为 $L^{\beta-3}$ 的质量带上盖在乘 $L^2$ 后仍可平方求和。引用的是该稿在使用径向变分取等**以前**的估计。

在 $|\chi'|$ 有正下盖的内紧小段上令
$$
     Z=\dot F-\chi\dot u,\qquad
     Z=w\chi'u\quad dr\text{ 几乎处处},\qquad
     Z=0\quad d\sigma\text{ 几乎处处}.
                                                                    \tag{5}
$$
后两式直接来自 (2) 和乘以光滑连续 $\chi$ 的链式法则。由 (3)，$Z$ 具有绝对连续代表，且
$$
        Z'=-w\mathcal L F-\chi'\dot u-\chi w v .
$$
由 $w^{-1}$ 可积，$\mathcal L F\in L^2(w\,dr)$，及 $|Z|\ge c w$ 于普通几乎处处，有 $\int |Z'|/|Z|\,dr<\infty$。这使 $Z$ 到零的距离严格为正，具体可从任一非零点出发用 $\log(|Z|+\epsilon)$ 的总变差界再令 $\epsilon\downarrow0$。因此该段 $\sigma=0$。覆盖开正轴，加上零端无原子，得
$$
                   \boxed{\qquad ds=w^{-1}dr .\qquad}              \tag{6}
$$

## 判别整场

(1)、(4)、(6) 给出标准的一维径向型和点源。定义 $C^\circ$ 使 $a(\Lambda) C^\circ=W a$，先在紧带上定义。全部参数的磁预解就在这一维型域中，故 $D_w(t)=t^2/n_X(t)$。照[重建 (2)–(4)](attainment.md)先得截断范数至多多项式增长，再由局部径向常数的质量型与相隔支撑测试为零、余弦有限传播和点源取值，得 $C^\circ\in\mathcal C_X$。此处 $P$ 已约化质量，测一般向量时可先投到其像；它保留长度带，故相隔支撑仍成立。于是 t16y [取等选择 (1)](../../20261211-scale-rigidity/lacunary/saturation.md)给 $X$ 的整场尺度律，证毕[变化起点 (1)](vary.md)。

若只采用到 (4) 的输入，则得到的是带可能奇异倒数测度的约化。去掉奇异部分和最终识别都采用了剪切及磁波的候选分析，尚未据此证明一般切线的径向极小值接近全空间极小值。
