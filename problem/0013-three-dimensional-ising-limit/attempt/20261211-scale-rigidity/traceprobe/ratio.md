# 有第二支时，单磁振幅的质量解析商

取[第二支与磁质量](szego.md)、[能量平移与两端式](shift.md)的同一实际切线、角零单磁列、固定移动带及其全部候选前提。假定 $\sqrt{E+M}$ 支在单磁上有非零存留。若存留发生在负半轴，以下半平面位置互换，故先说正半轴。由[第二支稿 (1)](szego.md)，$d\nu=w(m)dm+d\nu_{\rm s}$ 的 $w$ 在正轴 Lebesgue 几乎处处正。

## 同一门槛共用一个分母

固定 $\lambda>0$，取全部 $v\in\mathcal B_\lambda\cap\mathcal H_\sigma$ 的普通角零分量，逐质量振幅为 $F_v(m,E)$。存在一个不恒零的下半面全纯函数 $D(\zeta)$，对每个这样的 $v$ 存在一份 $A_v(\zeta,u)$ 在 $\Im\zeta<0,\ u\in\mathbb C$ 联合全纯，对 $v$ 线性，满足
$$
  \boxed{\begin{aligned}
     A_v(m-i0,u)&=D(m-i0)F_v(m,m+u),\\
     |A_v(\zeta,u)|&\le C_K\|v\|
                        e^{2\sqrt\lambda\,|\Im\sqrt u|}
                               \qquad(\zeta\in K\Subset\mathbb C_-).
    \end{aligned}}                                                  \tag{1}
$$
首行在正质量 Lebesgue 几乎处处按边值成立，可先对 $u$ 取可数稠密集。每个 $u$ 上分子、分母在下半面都是有界型，即有界全纯函数之商。于是只要该 $u$ 的 $F_v(m,m+u)$ 在一个正 Lebesgue 测度集上不为零，就有
$$
          \int_0^\infty
                \frac{|\log |F_v(m,m+u)||}{1+m^2}\,dm<\infty .
                                                                    \tag{2}
$$
约分后的质量亚纯延拓不随测试或分母选择改变，真极点至多在一个与 $v,u$ 无关的离散集中。这里尚未取得分母无零、上边与下边拼接或对奇异质量集的恢复。

## 证明

记 $b=2\sqrt\lambda$。在[两端式 (2)](shift.md)中固定 $c,c',d$，令 $f$ 为其中 $\xi=0$ 的切口函数。按[第二支稿](szego.md)取一枚输出向量 $e$ 和一枚 Fourier 支紧含 $(C_*b,\infty)$ 的 Schwartz 测试 $\varphi$，定义 $g_0,g_+,g_-$。仍可保证 $\mu_+\ne0$。否则对任何正半轴输入 $\mathbf1_{r>0}V_0(r)h$，上端至多 $C_*b$，移去线性相位后用半轴上的消失即得全零，违反存留假设。

沿用三份测度 $g_0 f\,d\nu,\ g_\pm f_\pm\,d\nu$ 的对数质量推前 $\mu_0,\mu_\pm$，构造 $D(\zeta)$ 为[第二支稿 (3)](szego.md)把变量换成 $z=\log\zeta$ 后的函数，取 $-\pi<\arg\zeta<0$。原来未加 $F$ 的切口支撑仍成立，因额外的 $e^{-d\sqrt q}$ 在割面有界，端点各阶由平坦因子控制。对每个 $v,u$，按下式替换推前以前的三份测度，
$$
  \begin{aligned}
       g_0(m) f(m)\,d\nu(m)
           &\longmapsto
              F_v(m,-m+u)\,g_0(m) f(m)\,d\nu(m),\\
       g_\pm(m) f_\pm(m)\,d\nu(m)
           &\longmapsto
              F_v(m,m+u)\,g_\pm(m) f_\pm(m)\,d\nu(m).
  \end{aligned}
$$
它们的总变差均不超过 $C\|v\|e^{b|\Im\sqrt u|}$，因为[能量平移稿 (1)](shift.md)中
$|\Im\sqrt{u-2m}|\le|\Im\sqrt u|+\sqrt{2m}$，且 $d>\sqrt2 b$。乘虚幂后的三份测度仍满足[第二支稿 (2)](szego.md)，正是所取 Fourier 支撑和[两端式 (2)](shift.md)的结果。令相应的 Cauchy 积分为 $A_v(\zeta,u)$。积分核在 $\zeta$ 的内紧集上一致有界，故其联合全纯性和模上盖如称。首行的边值是相应 $\mu_+$ 的密度，由同一证明，每个 $u$ 的分母与分子有界型也同。上边界非零时 Jensen 对数界相减即给 (2)。

唯一性由有界型函数在正测度集的边值唯一性给出。相同理由，若在某个质量正测度集上 $F_v(m,\cdot)$ 整个为零，则其在 Lebesgue 几乎每条正质量上恒为零，先对有理 $u$ 检验，再用逐质量整性即可。仍可能只在奇异质量上有原波，这一步没有将 Lebesgue 零集视作 $\nu$ 零集。

## 对固定光轴的意义

用 $\gamma=(E-p_1)/2>0$、$k=p_2$。单磁角零在固定外变量的原波可以写成
$$
       F_v\left(m,\gamma+\frac{k^2+m^2}{4\gamma}\right).
$$
由 (1) 中明示的分子，候选延拓为
$$
     \frac{A_v\big(\zeta,((\zeta-2\gamma)^2+k^2)/(4\gamma)\big)}
                    {D(\zeta)} .
$$
复能量平移付出的指数至多
$\exp(\sqrt{\lambda/\gamma}\,|\Im\zeta|)$，因为 $k$ 实。这一项的速度与[单根锐长度窗](recover.md)所需的一样。但 (1) 还有内紧集的常数与可能的分母零点。这里未证明这一延拓就是有相同全局速度的向量 Hardy 边值。尤其不能从单条质量半轴上有解析商直接得到未来整锥标准性。
