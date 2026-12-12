# 逐坐标双曲线上的最优实场比较

取任意有限自由、零场、有限二体铁磁图 $G$，记 $Z_G$ 为零场归一配分，$m^G$ 为磁化，$\Gamma^G$ 为截断二点。$D\le G$ 允许逐键减弱、删站和逐站缩小场。具体给定 $\varrho_i\in[0,1]$，把 $D$ 上的 $Z_D(z)$ 理解为 $Z_{D,\mathrm{原}}(\varrho z)$，其磁化导数已乘 $\varrho_i$。删站等价于置零邻键和该场。令
$$
          A_{G,D}(z)=\log Z_G(z)-\log Z_D(z),\qquad
          z_i=h_i+\mathrm i v_i,\qquad
          h_i\ge |v_i|,\qquad a_i=\sqrt{h_i^2-v_i^2}.
$$
复对数由零场沿线段提升，所用实部无分支问题。

## 结论

以下是有限图推导，未形式化。所用分母下盖见[四次单位根 (4)](README.md)，实轴 GKS 与[双流删图 (2)](../../../20261211-conformal-locality/choice/magnetic/delete.md)之外无须小场输入。比较与 09 端的[两图共同递推](../../../20261211-ising-c4-09/mixture.md)相似，实参考场在路上随各坐标改变。

$$
 \boxed{\begin{aligned}
        \Re A_{G,D}(z)&\ge A_{G,D}(a),\\
        |\Gamma^G_{ij}(z)|&\le\Gamma^G_{ij}(a),\\
        |m_i^G(z)|&\le\sum_j|z_j|\int_0^1\Gamma^G_{ij}(s a)\,ds .
 \end{aligned}}                                                     \tag{1}
$$
首式等价于 $|Z_G(z)|/Z_G(a)$ 随图增强及逐站增加非负振幅而非减。后一句中的增加振幅指同时将两份实虚场乘同一逐坐标因子，并非各自改变相位。特别地，令 $Q_{ij}^G=E_{G,z}\sigma_i\sigma_j$ 表未截断二点作为源的函数，则
$$
                \Re Q_{ij}^G(z)\ge Q_{ij}^G(a).
                                                                    \tag{2}
$$
这是只加一条键的右导数，含原强度为零。取 $D$ 为空图有 $|Z_G(z)|\ge Z_G(a)$。后一项的最优性不需非高斯输入。

若 $\max_i|v_i|/h_i\le t<1$，记 $\lambda=\sqrt{(1+t^2)/(1-t^2)}$，零比零取零，则
$$
 \begin{aligned}
    |m_i^G(z)-m_i^D(z)|&\le\lambda\big(m_i^G(a)-m_i^D(a)\big),\\
    |\partial_j\partial_k m_i^G(z)|
               &\le\lambda\big(-\partial_j\partial_k m_i^G(a)\big).
 \end{aligned}                                                       \tag{3}
$$
尤其取 $D$ 为空图即有 $|m_i^G(z)|\le\lambda m_i^G(a)$。

## 一条可同时比较的曲线

先设 $t<1$。若 $t=0$ 直接用实轴。对 $h_i>0$ 置 $t_i=|v_i|/h_i$，其余坐标在下文恒取零。选 $\epsilon>0$ 使 $1-t^2-2\epsilon t>0$。令公共参数 $\tau$ 从 $\epsilon$ 递增到 $t+\epsilon$。每站在 $\epsilon\le \tau\le t_i+\epsilon$ 时走
$$
 \begin{aligned}
     x_i&=h_i\sqrt{(t_i+\epsilon)/\tau},\\
     z_i(\tau)&=x_i(1+\mathrm i\operatorname{sgn}(v_i)(\tau-\epsilon)),\\
     a_i(\tau)&=x_i\sqrt{1-\tau^2+\epsilon^2}.
 \end{aligned}
$$
走到 $t_i+\epsilon$ 就冻结该站。起点都是相同的实场，终点分别为 $h_i+\mathrm i v_i$ 和 $h_i\sqrt{1-t_i^2-2\epsilon t_i}$。令
$$
             l(\tau)=\sqrt{\frac{1+(\tau-\epsilon)^2}{1-\tau^2+\epsilon^2}} .
$$
这在所用区间非减，故对全部站同时有
$$
               |z_i(\tau)|\le l(\tau)a_i(\tau),\qquad
                  -a_i'(\tau)\ge l(\tau)|z_i'(\tau)|.              \tag{4}
$$
导数在各段开区间取。对未冻结站，$|z_i'|=\frac{x_i}{2\tau}\sqrt{1+(\tau+\epsilon)^2}$，$-a_i'=\frac{x_i}{2\tau}(1+\tau^2+\epsilon^2)/\sqrt{1-\tau^2+\epsilon^2}$。所需不等式即
$$
 \big(1+(\tau-\epsilon)^2\big)\big(1+(\tau+\epsilon)^2\big)
                         \le(1+\tau^2+\epsilon^2)^2 .
$$
冻结站由单调性及两导数为零立即成立。

## 所有图和振幅的共同亏量

固定上述一条曲线。用 $H=(J,r)$ 标记与原图同站集、键在原键和零之间、并在每站把场乘 $r_i\in[0,1]$ 的归一配分。偏序 $D\le H$ 同时比较键和振幅。写 $m^H=\nabla\log Z_H$，$\Gamma^H=\nabla^2\log Z_H$，两者对**乘振幅以前**的自变量求导。比如 $\Gamma^H_{ij}(z)=r_i r_j\Gamma^J_{ij}(r z)$。令
$$
    d(\tau)=\max_{D\le H\le G}\left[
            A_{H,D}(a(\tau))-\Re A_{H,D}(z(\tau))\right]_+ .
$$
该量在起点为零。所有键及振幅在紧盒内，曲线上 $|\Im z_i|\le\Re z_i$，故[钟模型 (4)](README.md)给全部分母模不小于一。于是 $d$ 连续、有界。振幅盒也包含 $r\mapsto s r$ 的每个共同缩放，$0\le s\le1$。以下省略 $\tau$。

首步对振幅为一的任一图 $J$ 及任意盒内 $r$ 先用双流删根，得
$$
 \begin{aligned}
 |\Gamma^J_{ij}(r z)|
    &\le G^J_{ij}\,E_C\exp\left(-2\Re A_{J,J-C}(r z)\right)\\
    &\le e^{2d}\Gamma^J_{ij}(r a).
 \end{aligned}                                                       \tag{5}
$$
$G^J_{ij}$ 为图 $J$ 的零场二点，零时两边皆零。第二行使用 $H=(J,r)$ 与相应删图 $(J-C,r)$，故不另假定某个删根的比值已控制。对 $s r$ 使用同式，沿 $s$ 径向积分，按 (4) 得
$$
           |m_i^J(r z)|\le l e^{2d}m_i^J(r a).                     \tag{6}
$$
特别注意 (6) 对未乘导数振幅的磁化本身也成立，即使探测站上的振幅为零。

下一步同时比较全部 $D\le H$，
$$
       |m_i^H(z)-m_i^D(z)|
                 \le l e^{4d}\big(m_i^H(a)-m_i^D(a)\big).          \tag{7}
$$
右侧括号非负。先固定较弱键，把振幅从较小者逐站调大。对 $r_j$ 求 $r_i m_i^J(r z)$ 的导数得
$$
                 \mathbf1_{i=j}m_i^J(r z)+r_i z_j\Gamma^J_{ij}(r z).
$$
故 (4)–(6) 逐项给 $l e^{2d}$ 倍的相应实导数上盖。再固定振幅逐键恢复。沿键 $uv$ 的导数是 $r_i\partial_i Q^J_{uv}(r z)$，其中 $\partial_i$ 作用于实际场。按双流删图次式，
$$
     \partial_i Q^J_{uv}(r z)
        =\sum_{(b,c)=(u,v),(v,u)}
                G^J_{ib}\, E_C\left[
                  e^{-2A_{J,J-C}(r z)} m_c^{J-C}(r z)\right] .
$$
余图缺站读数为零。指数因子用亏量给 $e^{2d}$，磁化由 (6) 给 $l e^{2d}$，故键导数有 $l e^{4d}$ 倍的相应实上盖。沿全部振幅和键积分得 (7)。

## 闭合与边界

对固定一对 $D\le H$，在每段曲线上用 (4) 和 (7)，记 $\Delta_i=m_i^H(a)-m_i^D(a)\ge0$，则
$$
 \begin{aligned}
   \frac{d}{d\tau}
      \left[A_{H,D}(a)-\Re A_{H,D}(z)\right]
   &\le\sum_i\left(a_i'+l e^{4d}|z_i'|\right)\Delta_i\\
   &\le (e^{4d}-1)\sum_i(-a_i')\Delta_i\le C_\epsilon d .
 \end{aligned}
$$
最后常数可依赖这张有限原图、源和 $\epsilon$，对所取所有图、振幅和曲线段一致。逐对从起点积分以后才取最大值，得 $d(\tau)\le C_\epsilon\int_\epsilon^\tau d(s)\,ds$，故恒为零。无需让 $C_\epsilon$ 在 $\epsilon\downarrow0$ 时有界。

在终点令 $\epsilon\downarrow0$，所有结论逐个有限图直接传递。(1) 前两式由亏量及 (5) 给出，第三式保留 (6) 径向积分中各站的 $|z_j|$。第一条 (3) 取 (7) 的终点，第二条对 (5) 的删根恒等式求一次导数，用
$$
      \partial_k\Gamma_{ij}^G
           =-2 G^G_{ij}\,E_C\left[
                e^{-2A_{G,G-C}}(m_k^G-m_k^{G-C})\right]
$$
和刚得的第一条 (3)。复权未取绝对值以前使用有限解析恒等式。若有 $|v_i|=h_i>0$，用 $(1-\delta)v$ 先证 (1)–(2)，在 $\delta\downarrow0$ 时分母模至少一，逐项传递。此时不使用 $\lambda$ 无界的 (3)。

## 精度及极限

在两站独立图上取同向小源 $z_1=z_2=\epsilon(1+\mathrm i t)$，(2) 左侧为 $(1-t^2)\epsilon^2+O(\epsilon^4)$。在单站上有 $|\Gamma(z_1)|=1-(1-t^2)\epsilon^2+O(\epsilon^4)$，$\Gamma(c\epsilon)=1-c^2\epsilon^2+O(\epsilon^4)$。故形如 $a_i=c(t_i)h_i$ 且适用于任意图及强度的实参考场，其每个 $c(t)$ 都至多为 $\sqrt{1-t^2}$。这里的最优性仅指这种逐站统一替换。

固定原格有限支撑先取自由耗尽。实际磁切线的固定光滑紧支体窗可按[远端读数](../../transport/charge.md)和[指数矩传递](../../../20261211-critical-magnetic-path/paper/field.tex)处理。场格胞积分与 $a$ 的逐坐标平方根一般不交换。可在每格直接取 $\int a$ 为实参考场，因为
$$
       \int\sqrt{h^2-v^2}\le
                   \sqrt{\int(h+v)\int(h-v)}
$$
由 Cauchy，且减弱参考实场使 $A_{G,D}(a)$ 不增，使 $\Gamma(a)$ 不减。第三式中 $|z|$ 的权还可改用 $\int |z|$ 的格胞质量，保留积分上盖。实比较也可先取实际格胞平方根，其格胞内密度在有界紧支源时由 Lebesgue 微分及控制收敛趋于 $a$。需要精确传递 (3) 时使用后一做法。各阶固定非负探测窗可先在有限图上按线性组合使用，极限只传递相关导数已有共同极限的版本，不假定连续删图存在。
