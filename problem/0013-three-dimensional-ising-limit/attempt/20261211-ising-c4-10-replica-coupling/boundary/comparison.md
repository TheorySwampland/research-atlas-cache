# 一枚热波与线段中点的严格余项互相控制

ising-10（t17r）内部稿。采用[单热波](heat.md)和[平衡稿 (2)](balance.md#一份固定热波的上盖)所引的单切线候选输入。以下比较适用于**任意**伸缩不变正 Radon 测度 $m$，可支在整个切线集或非固定集，允许无穷总质量。无需预先有 02 的端点平衡或迹积分上盖。

## 比较及斜率费用

记 $G$ 为单热波的严格余项，$\mathcal R=\mathcal R_{\nu(X)}(X,0)$ 为 t16w 的[中点严格余项](../../20261211-conformal-locality/escape/length/README.md#一阶变化式)，$d=\nu-1/2$，$\delta$ 用[热窗定标](heat.md#热窗定标)，$u=-h'_X(1)/h_X(1)$。写 $I=\pi D/(h_X(1)A)$、$P=P_X(1,1/2)$。常数不依测度，有
$$
 \boxed{\begin{aligned}
        \int G\,dm &\asymp\int\mathcal R\,dm ,\\
        \int\!\left[(\delta-d)^2+(u-d)^2+|\dot d|^2+|\dot\delta|^2
                                      +I^2+P^2\right]dm
                           &\le C\int G\,dm .
 \end{aligned}}                                                     \tag{1}
$$
更强地，取任一充分小的固定 $\eta>0$，对 $F=G$ 或 $F=\mathcal R$ 置
$$
              E_F(X)=\int_{\mathbb R}e^{-\eta |s|}F(\sigma_s X)\,ds .
$$
任一实际切线上有
$$
   \boxed{\qquad
      G+\mathcal R+|\delta-u|^2+|d-u|^2+|\dot d|^2+|\dot\delta|^2+I^2+P^2
                                  \le C_\eta E_F .
        \qquad}                                                     \tag{1a}
$$
因此还可对任意一条轨道上的任意区间积分，只在右侧多付两端以外按到区间距离指数衰减的尾。
特别地，若取 02 的回归测度，或取一条非固定且 $\int v_X(r)\,dr/r<\infty$ 的**等维**返回轨道，则两份带符号读数的普通积分也双向可比，
$$
              0<\int I_\varepsilon\,dm\asymp
                    \int P/A_K\,dm<\infty ,                        \tag{2}
$$
其中 $I_\varepsilon$ 为任意正宽度的[对数 Gaussian 平滑](gaussian.md)，$A_K$ 是中点定标的参数导数。因为这两种情形的端点维数项均为零，(2) 由 (1) 及[平衡稿 (1)–(2)](balance.md#一份固定热波的上盖)直接得到。此处没有要求两份带符号读数各自逐切线非负。

## 用过去一整段的热斜率

以下将两组 $(c,F)=(\delta,G)$ 或 $(d,\mathcal R)$ 同时处理。用 $X_s=\sigma_sX$。对 $1\le l\le3$ 有
$$
          \boxed{\quad |u(X_{-l})-c(X)|\le C\sqrt{F(X)} .\quad}     \tag{3}
$$
事实上 $F$ 在两种情形都下盖固定正数乘 $\|W_{1/2}^{c(X)}\|^2$，第二组用[平衡稿 (2)](balance.md#一份固定热波的上盖)只取 $1/(8v)\in[1,2]$ 后再用[缩短热时 (2)](heat.md#缩短热时)。置 $t=e^{-2l}$，在该切线选择 $a=t/3,\ b=2t/3$，用同一个参考参数 $c(X)$。两热时都小于 $1/4$，(3) 的证明与[平衡稿 (4)](balance.md#换到热窗选取的参数)相同。具体地，把
$$
     4 a c(X) h_X(t)+4a^2 h_X'(t)-\langle\Lambda J f_a,\Lambda J f_b\rangle
            =\int_0^\infty\langle W_a^{c(X)}(T),J f_b\rangle\,dT
$$
和两热时互换的式子相减。右侧由[缩短热时 (3)](heat.md#缩短热时)以 $C\sqrt F$ 上盖。左侧除以 $4(a-b)h_X(t)$ 得 $c(X)-u(X_{-l})$，分母在这段有一致的绝对值正下界。

若 $|t-t'|\le 1$，任取 $s\in[t+1,t+3]\cap[t'+1,t'+3]$。在 $X_s$ 上对过去的两个点应用 (3)，得到
$$
              |u(X_t)-u(X_{t'})|^2\le C F(X_s) .
$$
共同区间长度至少一，故对 $s$ 积分后右边至多 $C_\eta e^{\eta |t|}E_F(X)$。从零到 $t$ 以整数步和最后余步分段，先对每段取平方根再求几何和，得
$$
        |u(X_t)-u(X)|\le C_\eta e^{\eta |t|/2}\sqrt{E_F(X)} .
                                                                    \tag{4}
$$

## 换参数

记 $Y=H$ 或 $K_*$ 如[Gaussian 稿 (4)](gaussian.md#两种积分的换元)。置 $u_Y(s)=-(\log Y)'(s)/2$，$u_H(s)=u(X_s)$。由 $K_*(s)=\int p(b)H(s+b)db$，
$$
        u_{K_*}(s)=\int \frac{p(b)H(s+b)}{K_*(s)}u_H(s+b)\,db .
$$
这份概率密度有共同上盖 $C p(b)e^{2\delta_+|b|\mathbf1_{\{b<0\}}}$，因为 $K_*(s)/H(s)$ 上下有正界。故 (4) 左边也可换成 $|u_{K_*}(t)-u(X)|$，只须 $\eta<2$。

以 $c_Y$ 表对应的根 $\delta$ 或 $d$。在根方程代入 $u=u(X)$，它在 $(0,\infty)$ 的固定紧段内，因为磁质量在正半轴且按单位二点归一。由
$$
   \left|e^{-2ul}Y(-l)/Y(0)-1\right|
                    \le C e^{2\delta_+ l}\int_{-l}^0|u_Y(s)-u|ds
$$
及参数导数的一致绝对值下界，得 $|c_Y-u|\le C_\eta\sqrt{E_F}$。在实际根处作轨道微分，保持参数不动时比值的导数只多乘 $2(u_Y(0)-u_Y(-l))$。两次都可用 $k(l)e^{(2\delta_++\eta/2)l}$ 的全体多项式矩，取 $\eta<1$。结合 $E_F(X_s)\le e^{\eta|s|}E_F(X)$ 和 (4)，有
$$
     |c_Y(X_s)-u(X)|+|\dot c_Y(X_s)|
                      \le C_\eta e^{\eta|s|/2}\sqrt{E_F(X)} .       \tag{5}
$$

## 热时积分

由参考长度截断或[单热波 (5)](heat.md#热窗定标)连同[长度单位变换 (3)](../../20261211-ising-c4-05/energy/resolvent.md#换元与高质量尾)，固定参数 $c$ 时，
$$
   \|W_{e^{2s}/2}^{c}(X)\|^2
                 = e^{3s} K_X(e^s)\|W_{1/2}^{c}(X_s)\|^2 .
$$
代入[中点积分](balance.md#一份固定热波的上盖)，以 $v=e^{-2s}/4$ 换元，
$$
      \mathcal R(X)=\frac{\sqrt\pi}{2}\int_{\mathbb R}
               e^{-e^{-2s}/4}K_X(e^s)
                    \|W_{1/2}^{d(X)}(X_s)\|^2ds .                  \tag{6}
$$
按[参数 Lipschitz 上盖](balance.md#换到热窗选取的参数)，末项至多为
$C(F(X_s)+|d(X)-c(X_s)|^2)$，这里的 $c$ 按 (3) 所用两组选取。由 (5)，差的平方至多为 $C_\eta e^{\eta|s|}E_F(X)$。前面的正权由滑动幂在正半轴按 $e^{-2\alpha s}$ 上盖，$2\alpha>1$，在负半轴有双指数尾，上盖可统一取在所有 $X$。因此 $\mathcal R(X)\le C_\eta E_F(X)$。

再用 (3) 前的下盖以及同一参数 Lipschitz 上盖，
$$
           G(X)\le C(\mathcal R(X)+|\delta(X)-d(X)|^2)
                       \le C_\eta E_F(X) .
$$
最后 $P=\mathcal R+(A_K/4\pi)\dot d$，$I=G+\dot\delta$。两正余项本身有共同上盖，由[单热波 (5)](heat.md#热窗定标)与 (6) 即见。故取 (5) 的 $s=0$ 得 (1a)。按任一不变测度积分即得 (1)。若先以稍大于 $\eta$ 的指数作 (1a)，再用 $e^{-\eta|s|}$ 卷积，还给出逐点 $E_{\mathcal R}\asymp_\eta E_G$。

这些比较只要求所引单切线公式和不变性。没有给出真实模型的零上盖。
