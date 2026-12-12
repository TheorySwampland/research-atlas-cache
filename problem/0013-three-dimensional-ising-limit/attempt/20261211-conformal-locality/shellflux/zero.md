# 半光线偏振在二次横向权上的零动量值

使用[纵坐标 (1)–(3)](shift.md)及其输入。采用 $2\,du\,dv-dy^2$，先在 $u$ 方向标架中读波，$a>0$ 为外部动量。另用 [08 的偏振换基](../../20261211-ising-c4-08-even-spectrum/ward/dispersion.md#输出的两种偏振)、07 的[单切线谱支撑 (1)](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)。全篇逐切线，不使用完整两光线交换式。这里先只算已经写成谱配对的量，半光线积分能否直接换成该量须独立说明。

## 公式

记 $c=t+\ell/2$，$t,w_0,\ell$ 分别表示 $J_t,J_w,J_\ell$ 的质量波标号；$w_0$ 与下面的纵向测试窗 $w$ 不同。写
$$
        D=M^2+k^2,\qquad
        v_k=t\,\frac{k^2}{D}-w_0\,\frac{kM}{D} .
$$
$\mathscr R(k)$ 表[纵坐标稿末节](shift.md#换回正向适配标架)的换轴。$H$ 为[线段配对稿 (3)](bridge.md)的光滑截断，$H(0)=1$。取实 $w\in C_c^\infty(0,1)$、$\eta\in C_c^\infty(I\times J)$，其中 $I<J$ 留正距。令 $G_g$ 用在 $I$ 为零而在 $J$ 为一的剖面。取
$$
       \zeta^w=\frac{1}{2\pi}\int_{\mathbb R}
                      \widehat w(a)e^{iaG_g}\zeta_\eta\,da,\qquad
       \widehat w(a)=\int e^{-ia\tau}w(\tau)\,d\tau .
$$
其为 $\mathcal H_*^{-s}$ 向量，$2\beta-1<s<1/2$。对实光滑紧支横窗 $F$，$\widehat F(k)=\int e^{-ikY}F(Y)\,dY$，用 $\mathcal H_*$ 配对，置
$$
   L_e(F)=\frac1\pi\Re\int_0^\infty \widehat w(a)
       \left\langle \widehat F(k) H(e M)D\mathscr R(k)c,\,
                                  e^{iaG_g}\zeta_\eta\right\rangle da .
$$
这里已经去除 $da/a$ 中的 $a$ 分母，尚未乘任何来自物理半光线的额外系数。则
$$
 \boxed{\begin{aligned}
   L(F):=\lim_{e\downarrow0} L_e(F)
       &= 4\left\langle\Lambda_a(r,\ell'),\
            w(\ell'/r)\int F''(y+\ell')\eta(y,y+r)\,dy \right\rangle\\
       &\quad+ 8\left\langle k^2 \widehat F(k)v_k,\zeta^w\right\rangle .
 \end{aligned}}                                                      \tag{1}
$$
取 $F_R(Y)=Y^2\chi(Y/R)$，实 $\chi\in C_c^\infty$，在零附近为一，则
$$
    \boxed{\quad
      \lim_{R\to\infty} L(F_R)=
        8\left\langle\Lambda_a(r,\ell'),\
                w(\ell'/r)\int\eta(y,y+r)\,dy\right\rangle .
       \quad}                                                        \tag{2}
$$
若 $F_R$ 中的 $Y^2$ 改用 $1$ 或 $Y$，右边为零。对趋于无穷的 $R$、趋零的 $e$，(2) 允许任意共同序列。所有等式限于 $w$ 避开两端点的情形。

## 局部项的消去

按[纵坐标稿 (1)](shift.md)，$\zeta^w$ 可写成
$$
                 \int \eta(y,z) w((Y-y)/(z-y))\zeta_{y,z}\,dy\,dz .
$$
先在 $y,z$ 上有限分片，可使该 $Y$ 支撑在一紧区间 $K$，与该片的两枚磁横窗有正距。更明确地，每个片可另选紧支光滑 $Y$ 截断为一，移到另一端的光滑测试中；这些等式在 $\mathcal H_*^{-s}$ 由[剖面图估计](profile.md#剖面对正负阶图空间的作用)及稠密性成立。令 $\lambda$ 为在 $K$ 邻域为一、在两横窗邻域为零的实光滑紧支剖面。$G_\lambda\zeta^w=0$，因为各 $G$ 对易，且[缺口稿 (4)](profile.md#缺口内的模位移)可直接用于该片的 $\zeta_\eta$。分片前选择的 $g$ 不必变化。

在正阶测试一边考虑 $B_e(Y)=b(Y)L_e^0$，$b$ 光滑紧支，内部向量 $L_e^0$ 满足
$$
 \mathbf1_{\{\Lambda>C e\}}L_e^0=0,\qquad
               \|L_e^0\|+\|M L_e^0\|\le C e^{-m}\quad(0<e\le1)
$$
对某个 $m$ 成立。这里 $\Lambda=\sqrt{\kappa}$ 为内部长度。则对任意给定 $N$ 有
$$
                        |\langle B_e,\zeta^w\rangle|
                                           \le C_{N,b} e^N .        \tag{3}
$$
先将 $b$ 截在 $\lambda=1$ 的开区且在 $K$ 附近不动。然后把第一槽改为 $(1-G_\lambda)^j B_e$，配对不变。因内部位置概率质心为零、二阶矩为 $\Lambda^2$，在所用支撑上 $|1-G_\lambda|\le C\Lambda^2$，故新向量的二次范数至多 $C_j e^{2j-m}$。一阶图范数直接由 $G_\lambda$ 的图有界性上盖为 $C_j e^{-m}$。在 $\mathcal H_*^s$ 作插值，取充分大 $j$ 即证 (3)。此处只需 $b$ 在 $K$ 固定小邻域内的一阶导数及上确界，故也可传到在该邻域有共同界的变化测试。

## 换轴

按旋转矩阵直接计算
$$
 \begin{aligned}
    D\mathscr R(k)c
      &= M^2 c+4 k M w_0+k^2(c-8t)+8 k^2v_k\\
      &= M^2 c+4 k M w_0-7k^2c+4k^2\ell+8 k^2 v_k .                \tag{4}
 \end{aligned}
$$
确实 $t$ 的系数为 $D-8k^2 M^2/D$，$w_0$ 的系数为 $-4kM(k^2-M^2)/D$，$\ell$ 的系数始终是 $D/2$。这是有理函数恒等式，在 $M>0$ 的每段上可先逐点核对。整份测试为楔反射中的实向量，因为 $\ell,t$ 保实，$w_0$ 反号，$\widehat F(-k)=\overline{\widehat F(k)}$。因此 $L_e(F)$ 即整个测试与 $\zeta^w$ 的配对。

在 (4) 第二行前三项乘 $H(eM)$ 后，内部的 $M^2c,c$ 用余弦原像的紧支撑，$M w_0$ 用正弦原像的紧支撑。由 07 谱支撑稿 (1) 得到 $\Lambda\le Ce$；质量图范数由 $\rho_j([0,T])\le C T$ 及快速衰减给固定多项式上盖。将 $k,k^2$ 移成 $Y$ 导数后，(3) 适用。第四项用[纵坐标稿 (2)](shift.md)，因 $k^2\widehat F$ 对应 $-F''$，得到 (1) 首行，符号为正。最后一项在 $\mathcal H_*^s$ 中去掉 $H(eM)$ 只需支配收敛，见下段。

## 小横动量

由质量谱上盖及 $s<1/2$，
$$
 \begin{aligned}
 \|(1+M^2+k^2)^{s/2}v_k\|^2
     &=\int (1+M^2+k^2)^s
                      \frac{k^2}{M^2+k^2}\,d\rho_2(M)\\
     &\le C_s |k|(1+k^2)^s .
 \end{aligned}                                                       \tag{5}
$$
在 $M\le |k|$ 用常数上盖，随后按二幂分段，尾部指数为 $2s-1<0$。乘任一上述截断 $H(eM)$ 后仍有相同上盖。

$k^2\widehat F_R(k)=R\,\widehat b(Rk)$，其中 $b=-(Y^2\chi(Y))''$。故按 (5)，$k^2\widehat F_R v_k$ 的 $\mathcal H_*^s$ 范数一致有界，其在 $|k|\ge d$ 的部分对每个固定 $d>0$ 强趋零。因此同固定负阶向量配对趋零，在任意共同 $e\downarrow0$ 时也成立。常权、一次权截断只再多负幂。其余项在 $Y$ 固定紧区间无需送 $R$ 到极限即已等于未截断的多项式权，结合 (3) 及[纵坐标稿 (2)](shift.md)即得 (2)。这一步没有对 $k=0$ 的质量谱使用点态二次求导。

本页尚未处理包含 $b=(k^2+M^2)/(2a)$ 的额外阻尼和边值限制。特别地，不能将这些乘子直接从 $a$ 积分提出。
