# 用一枚小正窗平分指定根的磁权重

固定最近邻三维临界自由态的一枚实际磁切线 $X$，可乘任意固定正数。采用[有号投影 (1)–(2)](../../higher/signed.md)、[实际切线上的尺度换元 (1)](../../../20261211-scale-rigidity/zero/array.md)、[远端泛函 (2)–(3)](../../transport/charge.md)、[远端严格 Rayleigh 界 (1)](../../../20261211-scale-rigidity/zero/remote.md)及[磁荷射线](../../../20261211-ising-c4-10-replica-coupling/tilt/ray.md)。这是对给定一枚磁切线的构造。下页[两场分离](fragment.md)才使用第二枚切线。均沿用各稿候选前提。

## 记号

对非零非负光滑紧支体窗 $f$ 记
$$
 \begin{aligned}
       M_f(t)&=E_{\rm prob}\exp(\mathrm i t X(f)),&
       H_f(t)&=\mathcal L_X(\sin(t X(f))),\\
       q_f(s)&=Q_X(sf)=\sum_i a_i(f)\frac{s}{1+s^2/\alpha_i(f)^2},&
       \mu_X(f)&=\sum_i a_i(f)\delta_{\alpha_i(f)} .
 \end{aligned}
$$
这里 $\alpha_i$ 是 $M_f$ 的全部正实根，均单纯；$a_i>0$，$\sum a_i=\int f$。在根 $\alpha$ 处，
$$
       a_\alpha(f)=-\frac{2H_f(\alpha)}{\alpha^2 M_f'(\alpha)} .    \tag{1}
$$
这是 $H_f(t)/M_f(t)=q_f(\mathrm i t)/\mathrm i$ 的留数。场单位乘 $c$ 只将所有根除以 $c$，保留权重。窗乘 $c$ 则权重也乘 $c$。

令 $g_X(r)=\sqrt{K_X(r e_1)}$，写 $X_r=X(r\,\cdot)/g_X(r)$。在 $r\downarrow0$ 的一列上 $X_r\to U$，轴距一的单位使 $U$ 非零。固定一枚光滑紧支非负概率窗 $\varphi$，取 $f$ 的一个正根 $\alpha$。在不碰 $\operatorname{supp}f$ 的任意开球中选 $x$，加
$$
      h_r(y)=\frac{c_r}{g_X(r)}\,r^{-3}\varphi((y-x)/r),
               \qquad c_r=\frac{\alpha_{X_r,1}(\varphi)}{\alpha}.
$$
$c_r$ 趋于固定正常数。$\int h_r\to0$ 但 $h_r$ 自身的第一根恰好为 $\alpha$。窗口的方差并不趋于零。

## 分裂定律

在 $\alpha$ 的一个足够小固定邻域内，$M_{f+h_r}$ 恰有两个根。对某个 $d>0$，
$$
 \boxed{\qquad
    \alpha_\pm(r)=\alpha\pm\frac{d+o(1)}{\sqrt{g_X(r)}},
       \qquad a_{\alpha_\pm(r)}(f+h_r)=\tfrac12 a_\alpha(f)+o(1).
       \qquad}                                                     \tag{2}
$$
此外 $\mu_X(f+h_r)\to\mu_X(f)$ 在 $[0,\infty]$ 上弱收敛。对任意别的场 $Y$，只要 $g_Y(r)/g_X(r)\to b<\infty$ 且 $Y_r\to V$，就有
$$
       M_{Y,f+h_r}\longrightarrow M_{Y,f}M_{V,b c_*\varphi},
            \qquad c_*=\alpha_{U,1}(\varphi)/\alpha                 \tag{3}
$$
在复紧集上一致。因此 $Y$ 的任一没有碰到第二因子零点的根只产生一枚根，其权重趋于原权重。若 $b=0$，第二因子是常数一。

## 一枚小盒的替换

令 $\epsilon=1/g_X(r)$，$M_r=M_{X_r,c_r\varphi}$，$H_r=H_{X_r,c_r\varphi}$，以下 $H_f$ 的远端泛函始终用当前场单位。对任意固定频率复紧集，有
$$
 \begin{split}
        M_{f+h_r}(t)&=M_f(t)M_r(t)-\epsilon H_r(t)A_f(t,x)
                                                +o(\epsilon),\\
        H_{f+h_r}(t)&=H_f(t)M_r(t)+O(\epsilon),\\
        A_f(t,x)&= E_{\rm prob}[X(x)\sin(t X(f))] .
 \end{split}                                                       \tag{4}
$$
最后一枚点只按远离 $f$ 的单点插入理解。可以先用磨光试验，所选开球内单点密度连续。具体地，在分离的小球中，给出小球外部后两枚相距 $u$ 的磁点的条件均值之差按物理单位至多 $C u^\eta$。把两点各自投到半径为点距的小壳，两份代表的格磁荷均为一，一阶范数为 $O(g_{\rm 点距})$，再用[有号投影 (1)](../../higher/signed.md)，两主项抵消即可。故可配外部一次范数有界的指数和导数再取点。

第一行在原格上只须对小窗指数与余下指数应用[有号投影 (2)](../../higher/signed.md)。把小窗的格磁荷除以原体格胞单位，取格距极限后，恰为 $\mathrm i\epsilon H_r(t)$，因为缩小空间不改变单位质量的线性腿，$X_r$ 的场单位另除以 $g_X(r)$。外端格站乘原体格胞单位给 $\mathrm i A_f(t,x)$。余项中两尺度的 $g$ 比至多 $C\epsilon$，另有空间比的固定正幂。这里 $x$ 及两个支撑的分离距固定，格上先取极限，随后 $r\to0$。局部块有一致的绝对一阶矩，由 Wick 及 $c_r$ 的界即可。

第二行可先把小窗指数投影到不碰 $f$ 的一张固定小壳。条件均值减 $M_r$ 的上确界为 $O(\epsilon)$，用同一个有号投影的逐表式和壳内磁化上盖。该投影不改变远端泛函，乘上 $f$ 的指数后在共同固定盒上用[一次范数上盖](../../transport/charge.md#远端量的存在及对测试函数的连续性)。这避免在根上除以配分。所有误差在固定复紧集上一致，允许在稍小圆盘内取导数。对 $Y$ 先用同一投影，因 $c_r g_Y(r)/g_X(r)$ 有界，得 (3) 以及相应的分子极限。

## 两个新根的权重

令 $M_*=M_{U,c_*\varphi}, H_*=H_{U,c_*\varphi}$。有
$$
      \frac{H_*(\alpha)}{M_*'(\alpha)}<0,\qquad
      \frac{A_f(\alpha,x)}{M_f'(\alpha)}<0 .
$$
前者由 (1)。对后者，在 $M_f(\alpha)=0$ 处，远端严格 Rayleigh 给 $H_f(\alpha)A_f(\alpha,x)>0$，先对小球上所有非负方向使用该稿的统一下盖，再取连续密度。因此
$$
          d^2=\frac{H_*(\alpha) A_f(\alpha,x)}
                              {M_f'(\alpha)M_*'(\alpha)}>0 .
$$
在 (4) 中取 $t=\alpha+\sqrt\epsilon\,v$，两分母在中心都恰为零。合窗分母除以 $\epsilon$ 趋于 $M_f'(\alpha)M_*'(\alpha)(v^2-d^2)$，分子除以 $\sqrt\epsilon$ 趋于 $H_f(\alpha)M_*'(\alpha)v$，局部一致。因此两根及在两根处取商的留数给 (2)。对原来固定的小圆盘，乘积极限在其中只有该二重零点，小圆计数排除额外根。

最后对于任意 $h\ge0$，$0\le Q_X(s(f+h))-Q_X(sf)\le s\int h$，由 $0\le DQ\le1$。实轴射线表示给出 $\mu_X(f+h)$ 当 $\int h\to0$ 的弱收敛。确实总质量收敛，核 $(1+s^2/\alpha^2)^{-1}$ 对紧化的根坐标连续，$s>0$ 的这些积分及总质量决定测度，亦可在 $s=1$ 展开读出 $1/(1+\alpha^2)$ 的所有矩。该证明对 $Y$ 同样成立，单独孤立的一枚根因而保留其权重。这里弱收敛与 (2) 中每个单点的质量减半相容。
