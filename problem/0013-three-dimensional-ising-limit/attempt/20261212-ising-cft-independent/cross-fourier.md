# 单个大角动量的低能量频率误差

取[非实角延拓 (1)](cross-phase.md)、[能量多项式逼近 (1)–(4)](cross-weight.md)的前提。$J$ 是八旁足够小的固定闭区间，$b(w)$ 为[精确角指数](production-curve.md)，$E_j(w)=I_j(w)-I_j^0(w)$ 为真系数减[交叉比较系数 (4)](cross-density.md)。则存在固定 $A,\epsilon,c>0$，对每枚正偶 $j$，
$$
   \boxed{\quad
       \left|\int_J e^{-A j(w-w_c)^2+i\xi(w-w_c)}
                                 e^{j b(w)} E_j(w)\,dw\right|
                          \le C e^{-c j}
       \quad\text{当 } |w_c-8|\le\epsilon,\quad |\xi|\le\epsilon j .
           \quad}
 \tag{1}
$$
该式的绝对值在积分外。技术关键是能量检验的中心及角变量截断的中心可在**固定**小邻域内变化。以下仍记该能量测试为 $g_j(w)$。

## 逐个角系数的积分路径

由[严格内带的绝对和 (1)](cross-moment.md)，在 $\operatorname{Re}\zeta=-\delta'$，其中 $0<\delta'\ll1$ 稍后固定，有
$$
         \int_J g_j(w)e^{jb(w)} E_j(w)\,dw
             =\frac1{i\pi}\int_{-\delta'-i\pi/2}^{-\delta'+i\pi/2}
                 e^{-j\zeta}\int_J g_j(w)
                              \mathcal E(w,b(w)+\zeta)\,dw\,d\zeta .
 \tag{2}
$$
在积分中插入 $1=K_j+(1-K_j)$，其中
$$
           K_j(\zeta)=\sqrt{\frac{Bj}{\pi}}
                   \sum_{m\in\mathbb Z}\int_{-\phi_1}^{\phi_1}
                          e^{Bj(\zeta-i\phi-i m\pi)^2}\,d\phi .
$$
$B$ 是[权估计 (3)](cross-weight.md)的固定常数，$\phi_1>0$ 充分小。这是周期 $i\pi$ 的整函数。若把积分区间换为 $[-\pi/2,\pi/2]$ 就恒为一，由标准高斯积分及平移路径可见。故 $|K_j|,|1-K_j|$ 都至多为 $\exp(Bj(\operatorname{Re}\zeta)^2)$。当虚部距 $\pi\mathbb Z$ 不到 $\phi_1/2$ 时，第二份还多出 $C e^{-c B j\phi_1^2}$，因相应实高斯尾离中心至少 $\phi_1/2$。

## 远离实端点的部分

先看 $1-K_j$。在[非实角延拓 (1)](cross-phase.md)取距离参数 $\phi_1/4$，得八旁较小开段 $J'$ 及固定宽度。把 $w_c$ 限在 $J'$ 的紧内段，距 $J\setminus J'$ 有正下界。则后者的贡献按 (2) 原线已有指数小上盖，只须 $\delta'+B\delta'^2$ 小于能量高斯在此处的指数损失。这里和下文均可最后缩小 $\delta'$。

在 $J'$，虚部距 $\pi\mathbb Z$ 不超过 $\phi_1/2$ 的部分用刚才的高斯尾压小。其余部分把路径移到 $\operatorname{Re}\zeta=d_2>0$，$d_2$ 充分小且在延拓范围内。两端相差 $i\pi$ 的水平边按 $j$ 偶和周期性抵消；在虚部为 $\pm\phi_1/2$ 处的连接边使用相同高斯尾。先取 $d_2$ 小到 $Bd_2^2<d_2/2$，新线的因子 $e^{-j d_2}$ 支付高斯增长。连接边上 $-\operatorname{Re}\zeta+B(\operatorname{Re}\zeta)^2$ 的最大值在左端，只须 $\delta'$ 使该值小于高斯尾指数。对 $J'$ 的积分由 $L^1$ 解析延拓有界，乘 $g_j$ 不增加范数，故整项指数小。

## 中心小角的部分

现在将 $K_j$ 的积分展开。$m\ne0$ 各项的总和在原路径上由高斯尾指数小，$\phi_1<\pi/8$ 即可。对 $m=0$，先固定 $|\phi|\le\phi_1$，再固定几乎每个 $w\in J$，将 $\zeta$ 积分的中央部分改到下列曲线，
$$
               \zeta=s(w,z_i(h)),\qquad -H\le h\le H,
                   \quad z_i(h)=16-\delta-a_0 h^2+i h .
$$
参量沿用[权估计](cross-weight.md)。由其 (1)，整条曲线在实部严格负且距零有至少 $c\delta$ 的间隙，两个端点的虚部绝对值至少 $c_0 H$、至多 $C_0 H<\pi/2$，一正一负。原线在这两个高度之间的部分可改走此曲线及两条水平连接边，因所有路径都在绝对收敛的内带。原线未改的上下小段在 $|\operatorname{Im}\zeta|\ge c_0 H$，取 $\phi_1<c_0 H/4$，在此高斯尾仍指数小。

在连接边，按[实权 (3) 的连接边上盖](cross-weight.md#指数预算)，
$$
           |g_j e^{j[-\zeta+B(\zeta-i\phi)^2]}|
                   \le C e^{j[C(\delta+(w_c-8)^2+\phi^2)-c' H^2]},
$$
已是指数小。以上各个依赖 $w$ 的路径在固定内带上仍可用[绝对和 (1)](cross-moment.md)的单一可积函数支配，不需要 $w$ 的点值延拓到右侧。

最后在中央曲线换元回 $z$，每个 $|\phi|\le\phi_1$ 的积分就是
$$
                 \int_{z_i} dz \int_J
                          W_j(w,z;\phi)\mathcal E(w,\beta(w,z))\,dw .
$$
取 $\phi_1$ 还小于[能量截取 (2)](cross-weight.md)的 $\eta$，再取 $\epsilon$ 满足该式的中心和频率限制及上述 $J'$ 限制，最后固定 $\delta'$。由所引估计，该积分一致指数小。乘上 $\sqrt{Bj/\pi}$ 并积分 $\phi$ 后仍指数小。两部分相加得到 (1)。左曲线的 $\delta$ 早于 $\phi_1$ 固定，原直线的 $\delta'$ 则可晚于 $\phi_1$ 和 $J'$ 固定，这两个余量不必相等。
