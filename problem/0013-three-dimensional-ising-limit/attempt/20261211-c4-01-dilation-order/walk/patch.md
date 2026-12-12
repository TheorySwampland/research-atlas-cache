# 局部首根有余量的块不能承载正比例法向

ising-01 · Lacia。候选。本页复核[双窗提取 (1)–(3)](response.md)，用[单层边界稿 (3)–(4)](boundary.md)与[一色试验 (1)–(4)](ghost.md)补上局部球的删域事件。上游的[正系数](../../20261211-conformal-locality/choice/magnetic/delete.md)、[磁荷远端传递](escape.md#根上的归一-rayleigh-下盖)、[无原子稿 (1)](silent.md)及各自引用保持原候选状态。

## 单场结论

令 $U$ 为任意实际切线的正倍数，$g$ 为它的二点平方根。记 $F$ 为正首根倒数，$Q_r$ 为最大范数半宽 $r$ 的盒，$G$ 为零场二点配对。取非负非零光滑紧支体窗 $f$，$F(f)=1$，$\alpha(a)=D_a F(f)$，故 $\alpha(f)=1$。有界密度限制按[分区法向稿](../rank/local.md)理解。

给定 $0<\kappa<1$，假设存在 $r>0$ 和 $x$，使
$$
          F(f|_{Q_{2r}(x)})\le 1-\kappa,
        \qquad \alpha(f|_{Q_r(x)})\ge\kappa .
$$
则存在 $c_\kappa>0$ 使
$$
       \boxed{\qquad
         g(r)\lim_{t\uparrow1}(1-t)J_U(t f)\ge c_\kappa .
       \qquad}                                                     \tag{1}
$$
无需对 $f$ 的支撑直径、总质量及方差另给上盖。常数只用 $\kappa$ 和实际场族的共同全尺度常数。可将首项条件改为 $F(f|_{Q_{(1+\epsilon)r}(x)})\le 1-\kappa$，固定 $0<\epsilon<1$，常数另依赖 $\epsilon$。

## 选取跨壁二点小的事件

按[磁荷换尺度](silent.md#一致性与换尺度)改到 $x=0,r=g(1)=1$。由[三点能量 (1)](../../20261211-ising-c4-09/limit.md)有
$$
                        f(Q_s(y))\le C/g(s)
                           \qquad(s>0,\ y\in\mathbb R^3).
$$
在 $[1,2]$ 均匀选 $u$，记 $h=f|_{Q_u},d=f-h$。必有 $F(h)\le1-\kappa$ 及 $\alpha(h)\ge\kappa$。任给稍后固定的 $\eta>0$，可先选 $L\ge8$ 大到使 $G(h,f|_{Q_L^c})\le\eta/8$，因为按距离二幂求和，远点对的总贡献至多 $C g(L)$。在本文的区域内，距离为 $s\lesssim1$ 的两点被壁分开的概率至多 $C s$，所以
$$
      \mathbb E_u G(h,d)\le C,\qquad
      \mathbb E_u\int_{|y-z|_\infty<\rho}
                         K_U(y-z)\,dh(y)\,dd(z)
                 \le C\sum_{s\lesssim\rho}s\,g(s)
                 \le C'\rho^{1-\beta} .
$$
这里 $K_U$ 是二点核，和取二幂，滑动上幂 $\beta<1$。先定 $\rho$ 充分小再用 Markov，可选一壁使 $G(h,d)\le C_0$ 且近对贡献至多 $\eta/8$。这些条件传回足够晚的原格仍成立，可把两个 $\eta/8$ 放宽为 $\eta/4$，近对门槛收为 $\rho/2$。对固定窗用二点可积和分离收敛即可，允许逐窗选格距门槛。

令 $a=f|_{Q_L}$。它支在固定盒内，$F(a)\le1$，故满足[单层边界稿 (3)](boundary.md)的两项及总质量上盖。用该稿的[平均避让](boundary.md#单流试验只需平均避让)和[一色试验 (2)](ghost.md#光滑试验任意细的目标)，以 $a$ 为目标，把距离至少 $\rho/2$ 的余图二点能量期望压到 $\eta/16$。Markov 给概率至少 $7/8$ 的事件，使这部分至多 $\eta/2$。按[合并两色](ghost.md#合为一枚双流带端分量)，存在支撑及密度统一有界的光滑非负试验窗 $b$，使充分远的站 $y$ 满足
$$
        \sum_z b_z\int \mathbf1_{\{G_D(h,d)\le\eta\}}\,d\mu_{zy}
                                   \ge c_\eta G_{\rm lat}(0,y).    \tag{2}
$$
此处 $D$ 是删去完整带端分量后的自由余图，$G_D$ 用磁化读数单位，$b_z$ 是格胞质量，右侧是原格二点。合并时只会继续删站，近对、远尾和中段全都保持上盖。鬼场不需要控制 $f|_{Q_L^c}$，$y$ 的远端极限可为每个固定 $f$ 另取。

## 双窗复核

使用[双窗提取稿](response.md)的记号。其行列式、谱投影和迹范数推导按[二元实稳定近似 (5)](../rank/block.md)复核。特别地，对 $z=(1-\delta)e^{-i\delta u}$，低谱的实特征值允许为负，仍有
$$
  1-\lambda\le |1-z\lambda|+|1-z|
             \le(2+|u|)|1-z\lambda| .
$$
高谱项中左右两因子都用同一 $z$ 的代数转置，迹范数上盖用向量的复欧氏范数。由 $\operatorname{Tr}P\Pi P\le4G(h,d)/\kappa^2$，删图及全图各自的 $O(\delta G(h,d)+\operatorname{Tr}\dot A)$ 在 $d\delta/\delta$ 下可积。Fourier 反演的函数在 $y=0$ 和 $x+y=0$ 附近按零延拓。$\chi$ 取非负非零，$\psi$ 选在所有高于固定门槛至一的值等于一，减小门槛时同时减小 (2) 的 $\eta$。

具体可先把首根余量放宽到 $\kappa/2$，只取 $\delta<\delta_*(\kappa)$。全图由凸性
$$
               F\big((1-\delta)f+(2\delta/\kappa)h\big)\ge1+\delta .
$$
固定 $\delta_0>0$ 后在 $[\delta_0,\delta_*]$ 保留严格不等式即可。多项式近似的倒根在该紧区间一致传递，因紧开收敛和一元实根性对任意收敛参数列适用。原格和余图的多项式可同除以一个趋于一的上盖，使 $\|T\|\le1$，先对一张固定格表取极限，再回连续场。于是 $Y$ 在 $z=1-\delta$ 有特征值至少 $\kappa/2$，低谱贡献的算子范数至多 $4\delta/\kappa$，使 $A$ 有特征值至少 $\kappa/4$。删图则 $\operatorname{Tr} A\le16\eta/\kappa^2$。例如取 $\psi$ 在 $[\kappa/4,1]$ 等于一，在 $[0,\kappa/8]$ 等于零，再取 $\eta<\kappa^3/256$。若格近似有附加误差可继续缩小 $\eta$。以上选择不随 $\delta_0$ 改变。

[提取稿 (1)](response.md#按齐次项中子窗次数的比例选取)积分时只用 $2\delta_0<\delta<\delta_*$，被 $1-2\delta_0/\delta$ 扣去的对数积分有界。对每个出现的 $n$，$1-2\delta_0/\delta\le1-n\delta_0\le (1-\delta_0)^n$。固定 $\delta_0$ 时只要有限阶系数，撤近似后才用删差的多元非负性。因此在 (2) 的同一事件上有
$$
                b_D((1-\delta_0)f)\ge\log(1/\delta_0)-C_\kappa .   \tag{3}
$$
这一步不需要平方前缀序，只用[压强稿](budget.md#删图的前缀和与逐系数比较)中删差系数非负的部分。若先在有限格上读，容许可随格距消去的误差，因上面选取的严格门槛均可略留余量。

## 两端探针与远端

设 $b'$ 为远盒的平移光滑概率窗，$K_{\rm ref}$ 为相应距离处用读数单位的参考二点。由 (2)–(3)、[压强稿 (6)](budget.md#远端双流给出的上界)的前两行及近远二点比较，传到切线有
$$
          c_\kappa K_{\rm ref}\delta_0^{-2}
                    \le C_\kappa K_{\rm ref}
                       +m_b((1-\delta_0)f)m_{b'}((1-\delta_0)f),
        \qquad m_v(w)=-D_v\log M_U(w).
$$
每个固定 $f$ 的近端上盖对全族一致。确实 $G(b,f)\le C_\kappa$，在 $b$ 支撑附近用密度上界、核可积与局部球质量，远处用球质量按距离层求和，费用至多常数乘 $\sum_{l\ge0}g(2^l)$。故由单腿 Pick 表示 $m_b\le C_\kappa/\delta_0$。先除以 $K_{\rm ref}$ 再令 $b'$ 送远，得 $J_U((1-\delta_0)f)\ge c_\kappa/\delta_0$，再让 $\delta_0\downarrow0$ 得 (1)。此处按每个固定窗取极限，无需 $|f|$ 一致有界。

## 最优比列

在[无原子稿](silent.md)的共同短距场族上，若 $F_Z(f)=1,F_W(f)\to1$，可在应用无原子稿前以 $F_W(f)$ 除窗，因磁荷表示的原子质量只同乘该幅度，谱点亦同乘该幅度。因而在任意固定 $A<\infty$ 和 $\kappa>0$ 下，
$$
 \boxed{\quad
      \sup_{\substack{x,r:\ \operatorname{diam}(\operatorname{supp} f)\le A r\\
                               F_Z(f|_{Q_{2r}(x)})\le1-\kappa}}
                        \alpha_{Z,f}(f|_{Q_r(x)})\longrightarrow0 .
 \quad}                                                            \tag{4}
$$
空上确界读零。可对固定个数的盒取并。若支撑直径相对 $r$ 无界，(1) 仍给按 $g(r)$ 归一的正下界，[无原子稿 (1)](silent.md)当前只给按支撑尺度的上盖，二者尚不能矛盾。若可把无原子性改为总质量归一，则 (4) 的直径条件可改成 $g_Z(r)|f|\le A$。
