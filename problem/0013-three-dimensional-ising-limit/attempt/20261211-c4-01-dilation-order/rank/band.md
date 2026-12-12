# 纯空带的交叉压强与单根速度

ising-01 · Lacia。候选。回应 04 端[单轴稿 (1)][axis]与[变时钟稿 (1)–(3)][speed]的适用范围。这里仅考察把两胞中间的空带拉长，严格保持各胞内部时钟。另见本端[盒内时钟 (1)–(3)](../covariance/clock.md)。

## 一枚空带

$X$ 是题定三维模型的一条实际磁切线。取固定非负非零光滑紧支窗 $h$，沿一轴镜偶，平移记为 $\tau_R$，置 $f_R=h+\tau_R h$。令 $M(z)=E\exp(i z X(h))$，$H(z)=\mathcal L_X(\sin(zX(h)))$，$y$ 为首枚正根。按[远端严格性][normal]有 $M'(y)<0$、$H(y)>0$。写 $K(R)=g(R)^2$ 为轴二点，$\lambda_j$ 为正根倒数，$\Lambda$ 为实压强，$Q$ 为实磁荷。点表示对 $\log R$ 求导。

定义 $\sigma(R)=-\dot g(R)/g(R)$。有 $0<c\le\sigma(R)\le C$。当 $R\to\infty$，
$$
 \boxed{\begin{aligned}
   \lambda_{1,2}(f_R)&=y^{-1}\ \pm\ a\,g(R)+o(g(R)),\\
   \dot\lambda_{1,2}(f_R)&=\mp a\,\sigma(R) g(R)+o(g(R)),
        \qquad a=\frac{H(y)}{y^2 |M'(y)|}>0,\\
   \Lambda(u f_R)-2\Lambda(u h)
          &=K(R)\left[Q(u h)^2+o(1)\right],\\
   \frac d{d\log R}\Lambda(u f_R)
          &=-2\sigma(R)K(R) Q(u h)^2+o(K(R)).
 \end{aligned}}                                                     \tag{1}
$$
末两式中 $u>0$ 固定。可在正实紧区间上一致使用。首两根在此都有严格的速度符号。特别是即使精确扣去全部单胞压强，正剂量下实压强的速度仍比单根速度小一阶。这个结论只涉及空带伸缩，未排除整个图样作共同倍率伸缩时的更强估计。

### 分离误差的空间导数

用 t16x [双窗公式 (1)][remote]，
$$
      E e^{i z X(f_R)}
          =M(z)^2-K(R)H(z)^2+o(K(R)) .                            \tag{2}
$$
系数 $z$ 所在复紧集固定。需补充的是最后一项在 $\log R$ 上求一次导数后仍为 $o(K(R))$。

取 $h$ 的时间支撑在 $[-b,b]$。把左窗中心放在 $-b$，右窗中心放在 $R-b$。由[时间半群][markov]，(2) 左边减去 $M(z)^2$ 是两个居中边界预测量的半群配对，间隔 $R-2b$，时间参数可全纯延到 $\Re R>2b$。指数读数以 $L^2$ 近似，所需指数矩由 Wick 给出。对复 $R$，Cauchy 不等式把配对的模压到实间隔 $\Re R-2b$ 的自配对上，两端互为复共轭的镜像。因 $h$ 镜偶，此自配对就是实距 $\Re R$、参数 $z,-\bar z$ 的居中双窗式，按 [双窗公式 (1)][remote] 为 $O(K(\Re R))$。

$K$ 本身在右半平面有正谱表示。可先在横面上取非负逼近单位，单轴半群给相同的正谱表示，再在正实距离用分离点收敛，复距离取正规族极限。故 $|K(R)|\le K(\Re R)$，且 $K$ 在正半轴非增凸。用[滑动幂][power]取固定 $A>1$ 使 $K(AR)\le K(R)/2$；由凸性在 $R,AR$ 和 $R/2,R$ 两段夹导数，得前述 $\sigma$ 双边界。

因此用实 $R_0\to\infty$，将 (2) 的误差在 $R=R_0 w$ 处除以 $K(R_0)$，在 $\Re w>0$ 的任意紧集上最终一致有界。该函数在实 $w>0$ 趋零，故在 $w=1$ 的导数也趋零。对 $z$ 的紧集一致性可用 $z$ 同取收敛子列，或用两变量正规性。

### 两枚根与实轴

把 $z=y+g(R)\xi$ 代入 (2)，同除 $K(R)$，得极限多项式 $M'(y)^2\xi^2-H(y)^2$。两个根单纯，每枚附近恰有一个零点，由实根性及离开该邻域的紧开收敛，给出最前两位。用 $\partial_z$ 与 $\partial_{\log R}$ 的 (2) 导数及隐函数公式，再取倒数，即得 (1) 前两行。令 $z=-iu$ 后 $H(-iu)=-iM(-iu)Q(uh)$，取对数便给末两行。

有限可逆双态链也有直接检验。相关 $r=e^{-R}$，两站等幅特征函数为 $\cos^2 z-r\sin^2 z$，正根最前两位为 $\arctan(1/\sqrt r)$ 与 $\pi-\arctan(1/\sqrt r)$。实配分 $\cosh^2 u+r\sinh^2 u$ 逐剂量递减。此处仅用于核对穿根方向，实际场结论由上面独立给出。

## 随机前缀

对任一非负非零光滑紧支体窗 $f$，令 $x_j=\lambda_j(f)^2$，$V=E X(f)^2$。设 $q$ 为非负随机门槛，$q_1,q_2$ 独立同律，分布函数为 $s x/(1+s x)$，$s>0$ 固定。写
$$
       L(q)=\sum_j(x_j-q)_+
                    =\max_{k\ge0}\left(\sum_{j\le k}x_j-kq\right)
                                     \qquad(q>0).
$$
则
$$
 \boxed{\begin{aligned}
       E L(q_1)&=\frac V2-\frac{\Lambda(\sqrt s f)}s,\\
       E L(\max(q_1,q_2))&=\frac V2-
              \frac{2\Lambda(\sqrt s f)}s+
                          \partial_s\Lambda(\sqrt s f).
 \end{aligned}}                                                     \tag{3}
$$
把一份和两份分布函数分别从零积分到 $x_j$，用[平方和与乘积](real.md)的 $\sum_j x_j=V/2$ 和 $\sum_j\log(1+s x_j)=\Lambda(\sqrt s f)$ 即可。两项读数都在一对接近的根上抵消一阶反向移动，详见[平滑权的分差 (2)](../covariance/clock.md)。两份门槛还消去低阶展开的平方和与四次和。这里门槛独立抽取与两段时间层独立伸缩作用不同，后者会保留断口的一阶响应。

[axis]: ../../20261211-scale-information/band/axis.md
[speed]: ../../20261211-scale-information/band/speed.md
[normal]: ../../20261211-scale-rigidity/zero/remote.md
[remote]: ../../20261211-ising-kac-fold/extremal/remote.md
[markov]: ../../20261211-tangent-uniqueness/fk/sharp.md#时间转移
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
