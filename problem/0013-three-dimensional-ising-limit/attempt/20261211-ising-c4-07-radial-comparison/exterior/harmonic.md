# 无穷远源初值的质量能量和磁点迹

Lacia，ising-07。采用 t16y [双楔初值 (1)–(2)](../../20261211-scale-rigidity/sphere/initial.md)及[全重数调和 (1)–(2)](../../20261211-scale-rigidity/sphere/rest.md)、02 [内部型 (1)–(3)](../../20261211-ising-c4-02-entropy/review/internal.md)、t16w [磁波支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、本端[未被读到的径向部分 (1)](../ground/deficit.md)及各自候选前提。固定一条题定原格的实际切线 $X$，$K_X(1)=1$。内积右线性。

## 初值

$M$ 是内部非负质量，$\Lambda$ 是内部长度，$H=M^2$。$I$ 表示单磁嵌入，$m$ 为磁质量，$K_X(r)=(2\pi/r)\int e^{-mr}d\rho_X(m)$。置
$$
     \mathcal V=\operatorname{Dom}M,\qquad
     \Phi=I1\in\mathcal V^*,\qquad
     c=(2\sqrt{2\pi})^{-1}.
$$
$\Phi$ 的意义为 $\mathcal V$ 对偶极限，由 $\int(1+m^2)^{-1}d\rho_X<\infty$。设 $C\in\operatorname{Dom}(1+\Lambda)^d$ 的对偶，$0<d<1/2$，满足
$$
 \langle w,C\rangle=\langle\cos(tM)w,C\rangle,\qquad
       \langle I F,C\rangle=c\,\overline{F(0)}
                 \quad(F\text{ 为偶 Schwartz 窗}) .
$$
前式的 $w$ 可取上述长度图中任意向量。特别可以取 t16y 的任一初值。用 $C_l=\mathbf1_{\Lambda\le l} C$ 定义非负局部有限测度 $\nu([0,l])=\|C_l\|^2$。对实偶紧支光滑 $f$ 有
$$
   \boxed{\begin{aligned}
       f(\Lambda) C &\in\mathcal V,\qquad
            \langle\Phi,f(\Lambda) C\rangle=c f(0),\\
       \|M f(\Lambda) C\|^2
                         &=\int_{[0,\infty)} |f'(\lambda)|^2d\nu(\lambda).
   \end{aligned}}                                                    \tag{1}
$$
亦允许 $f$ 为偶 Schwartz 函数。能量式不要求单磁波空间约化长度。

这里 (1) 的完整复极化及磁点迹已在 t16y [同期的初值型 (1)–(5)](../../20261211-scale-rigidity/lacunary/ims.md)取得。沿用该稿，关键的局部代表是将 $C$ 先截在长度 $l+2$，再乘余弦原像支在 $[-1,1]$ 且零点取一的实偶 Schwartz 质量窗 $\chi(M)$。由有限传播和调和式，所得 $B_l$ 满足
$$
        \mathbf1_{\Lambda\le l} B_l=C_l,\qquad
        \mathbf1_{\Lambda\le l} H B_l=0 .                            \tag{2}
$$
在这枚普通向量上可直接用内部型的二重对易式计算 (1)。一般偶紧窗的磁点迹用 $I[\chi(\epsilon m)]\to\Phi$ 于 $\mathcal V^*$。近似的长度支撑在 $[0,\epsilon]$，范数至多 $C_0\epsilon^{1/2-\beta}$。用 $f(0)$ 替代 $f(\Lambda)$ 花费 $O_f(\epsilon^2)\|C_1\| C_0\epsilon^{1/2-\beta}$，再用磁标定即可。在大长度处由 $\nu([0,l])\lesssim(1+l)^{2d}$ 截断，给偶 Schwartz 窗。

## 两份正密度

令 $r_j\to\infty$，$Y_j=X_{[r_j]}$，$R_j=r_j^2$，沿用 10 [实磁源](../../20261211-ising-c4-10-replica-coupling/orbit/green.md)的密度 $m_Y(p)$。设历史量满足其[入口 (1)](../../20261211-ising-c4-10-replica-coupling/orbit/inlet.md)，且
$$
       D_j(q)=\frac{m_{Y_j}(R_j q)}{r_j K_X(r_j)}
                       \longrightarrow D(q)
$$
在正半轴的非增极限函数 $D$ 的各连续点成立。同步提取上述弱初值 $C$。这和本端未读到的径向部分稿的 $Y,X_j$ 名称相反。由 (1) 和该稿 (1)，写 $V(q)=e^{-q\Lambda^2/2} C$，$F(q)=\|V(q)\|^2$，则
$$
 \boxed{\begin{aligned}
     \langle\Phi,V(q)\rangle&=c,\qquad
        \|M V(q)\|^2=q^2\|\Lambda V(q)\|^2=-q^2 F'(q),\\
     D(q)&\ge2\pi F(q),\qquad
       -dD(q)\ge2\pi q^{-2}\|M V(q)\|^2dq .
 \end{aligned}}                                                     \tag{3}
$$
最后一个不等式是正测度序。于是任取 $z>0$，令
$$
              \mathcal R_X(z)=\int\frac{d\rho_X(m)}{m^2+z} ,
$$
有
$$
       -q^2 dD(q)+zD(q)dq\ \ge\
                             \frac{dq}{4\mathcal R_X(z)} .          \tag{4}
$$
这是用 $(H+z)^{1/2}V(q)$ 对 $(H+z)^{-1/2}\Phi$ 作 Cauchy。仅测试单点 Gaussian 时一般不取等，尖锐有号版本见[预解窗](capacity.md)。
