# 删去一枚胞后两表的整条回填曲线

Lacia，ising-09。接[联合选权及一阶速度](rate.md)、[共同长区间 (1)–(3)](../entropy/scale.md)、[真三点等势 (1)–(11)](potential.md)、[体位置 (1)–(7)](ambient.md)、[独删 (3)–(6)](saturate.md)及其所用候选。本页将同一份强表中只对一枚胞恢复有限剂量，同时允许另一份表在该胞改动。误差按**原质量取样**，未对每一个确定格的全部胞作一致下盖。

## 取样、记号和结论

按[共同长区间](../entropy/scale.md#常值段和随后的下降)联合取价和取 $N\to\infty$，在 $N\le J\le\lfloor3N/2\rfloor$ 均匀取层、格平移 $\sigma$ 均匀、按 $M_C/|\mu|$ 取胞 $C$，其中 $\mu\ne0$ 为给定的联合近极大极限。沿用 $M_C=|\nu_C|,\ \nu_C=\mu|_C,\ x_C=Q_X(\infty\nu_C),\ r_C=M_C/x_C,\ L_C=M_Cr_C^2,\ p_C=DP(\mu)[\nu_C]/M_C$，$c=c_*$ 为[共同短距比 (4)](ratio.md)。写 $\sigma_C=\mu-\nu_C$，并记
$$
  A_{\sigma_C}(s)=\lim_{t\to\infty} A(t\sigma_C+s\nu_C),\qquad
       A_\mu=\lim_{t\to\infty}A(t\mu),\qquad
       \mathcal H_\mu=-D^2G(\mu).
$$
与[最初删除稿](delete.md)相同，两个极限沿所指测度，不作闭支撑全钉。下文记
$$
       T_C\simeq U_C
        \quad\Longleftrightarrow\quad
        \frac{|T_C-U_C|}{M_C r_C^b}\longrightarrow0
          \quad\text{依概率，对每个固定 }b>0 .
$$
对一组参数写一致时，先取绝对误差的上确界，再作上述判断。$\simeq$ 只在本页中采用此义。保持同一选择后有
$$
 \boxed{\quad
   A_{\sigma_C}(s)-A_\mu\simeq
           c\,p_C L_C\left(1-\frac{s r_C}{\sqrt{1+s^2r_C^2}}\right)
                      \quad\text{一致于 }0\le s<\infty .
 \quad}                                                             \tag{1}
$$
对每个固定 $B<\infty$，
$$
 \boxed{\quad
 \begin{aligned}
    G(\mu)-G(\sigma_C+a\nu_C)
       &\simeq M_C p_C
          \left(c r_C^2+a-
               \frac{a(1+c r_C^2)^{3/2}}{\sqrt{1+c a^2 r_C^2}}\right)
                                &&\text{一致于 }0\le a\le B,\\
    \mathcal H_\mu[\nu_C,\nu_C]
       &\simeq \frac{3c\,p_C L_C}{1+c r_C^2} .
 \end{aligned}
 \quad}                                                             \tag{2}
$$
(1) 不断言先除以 $1-sr_C/\sqrt{1+s^2r_C^2}$ 后仍有相同速度。以下也给出任意固定阶的胞内磁荷系数。

## 确定速度及取样

[直接首球](first.md)取固定的 $\eta$ 使细荷包络独立于联合参数 $(W,\beta)$。在[共同长区间 (1)](../entropy/scale.md)的 $u_N$ 中纳入[真三点稿](potential.md) (4)、(6)、(11) 所用全部趋零包络在 $J\ge N$ 的上确界。这里 (4)、(11) 指[损失相对精度][rel]按同一弱荷上盖的速度，(6) 加上由两份切线决定的共同短距三次误差。它们均可先于 $(W,\beta)$ 固定。若有常数依赖 $\mu$，只在固定的上盖外乘常数，不影响取法。

[rel]: ../../20261211-ising-kac-fold/response/deficit.md

有两条常用规则。第一，若 $e_C$ 非负且其期望总和满足
$$
      \mathbb E_{J,\sigma}\sum_C e_C\le C N^{-\theta}
                                                   \quad(\theta>0),
$$
则 $e_C\simeq0$。因为在 $r_C\ge d_N^2\ge N^{-2/m}$ 的部分，按 $M_C/|\mu|$ 对 $e_C/(M_C r_C^b)$ 积分，至多多付 $N^{2b/m}$，而 $m\to\infty$。其余胞总质量的平均趋零，见共同长区间 (2) 的证明。第二，$(\omega_J+W_{J-2m_J})M_C\simeq0$，其中 $\omega_J$ 取所有上述包络及[联合选权 (5)](rate.md)中原质量的包络，$m_J=\lceil B_1\log_2(J+2)\rceil$ 如[删除系数稿](loss.md)。这是由 $W_{J-2m_J}\le\beta_{2J}^{1/\gamma}$ 及共同长区间 (2) 得出，此处 $m_J$ 与所选区间的序号 $m$ 不同。由[联合选权 (5) 的证明](rate.md#原质量下的一阶松量有幂次速度)和[同胞二阶 (4)](loss.md)可得
$$
      G_C+\zeta DS_{>J}(\mu)[\nu_C]
                 +\zeta D^2S(\mu)[\nu_C,\nu_C]\simeq0 ,              \tag{3}
$$
其中 $G_C=(M_C-F(x_C,y_C))_+$，$y_C=Q_Y(\nu_C)$，$F$ 为截断透视式。

## 真三次项与全剂量磁荷

在[真三点稿 (7)–(9)](potential.md)中保留 Cauchy 上盖，未使用 Young 不等式前有
$$
     |2P_Z(\nu_C)-\chi_Z L_C|
        \le C\left\{G_C+\omega_J L_C+
                   \sqrt{d_C(G_C+\omega_J L_C)}\right\},
        \qquad \chi_X=1,\quad\chi_Y=c ,
$$
这里 $d_C=M_C-y_C$，$Z=X,Y$。故上式右端 $\simeq0$。在同稿等势的有号方向证明中，替换 (9) 右端为这份上盖，令步长为 $\tfrac14\min(1,r_C^{b+1})$，对每个固定 $b>0$，得到
$$
      \sum_Z\int_C
       \big|DP_Z(\nu_C;x)-\tfrac32\chi_Z r_C^2\big|\,d\mu(x)
                                      \simeq 0.                    \tag{4}
$$
这里 $P_Z$ 是三次项，与原质量价 $P$ 不同。因而由同稿 (10) 有
$$
 \boxed{\quad
        Q_Z(s\nu_C)\simeq
                \frac{s M_C}{\sqrt{1+\chi_Z s^2 r_C^2}}
                       \quad\text{一致于 }s\ge0.
 \quad}                                                             \tag{5}
$$
确实绝对误差最多在该稿给出的归一误差外乘 $C M_C/r_C$。除以任意固定次 $r_C$ 仍可用上述两条规则。特别有 $Q_Y(\infty\nu_C)\simeq x_C/\sqrt c$。

## 一枚胞单独回填时的 X 读数

在[独删稿](saturate.md)的有界体密度 $h$ 上，暂取 $x_C=Q_X(h_C),\ u_C=x_C\rho_C$，$h_C=h|_C$，$\mathcal F=-A_{\le J}$。对 $0\le\theta\le1$，定义
$$
    f_C(\theta)=\mathcal F(h-h_C+\theta u_C)-\mathcal F(h-h_C).
$$
有
$$
     \mathbb E_\sigma\sum_C
       \sup_{0\le\theta\le1}
           |f_C(\theta)-\theta f_C(1)|\le C H_J .                    \tag{6}
$$
$H_J$ 这里取独删稿的原表几何平均。证明只需重用该稿 (3)、(5)–(6) 所需的同编号自作用费用。对 $a=h-h_C+\theta u_C$，$b(a),c_f(a)$ 从 $\theta=0$ 处的相对下降至多 $2m(h+u_C)[u_C]$，收费胞的 $b(a|_P)$ 同理。$\ell(a)[u_C]$ 相较其初值，绝对误差由 $C x_C(m(h+u_C)[u_C]+x_C)$ 支付，按该稿 (5) 证明中的混合损失导数式。每层价格变动量为 $C g_i^2 M_i(C)x_C$ 以内，碰触 $u_C$ 的所有收费胞用一个大盒，按 $u_C$ 积分只乘 $x_C$。这里 $M_i(C)$ 是独删稿的原表大盒荷，初值的全部冻结系数乘初值的梯度之和由该稿 (3) 对 $h-h_C$ 上盖。故 $\sup_\theta |f_C'(\theta)-f_C'(0)|$ 的总和已经由该稿 (6) 支付，得 (6)。

再取 $0\le v_C\le h_C$，将
$\mathcal F(h-h_C+v_C)-\mathcal F(h-h_C)$ 与 $f_C(Q_X(v_C)/x_C)$ 比较。这里本编号可为原胞任意子源，替换体窗的总量相应换成 $Q_X(v_C)$。在[独删稿 (4) 第一行的证明](saturate.md#同一份替换费用可用三次)中，近、远两组的上盖仍用 $h+2\sum_Cu_C$；自己的切口损失单调，邻居完全不变。祖先远环的荷下盖只用去掉本编号固定倍邻域的背景，也完全不变。故全部编号在所有上述 $v_C$ 上的共同替换误差期望至多 $C H_J$。参见[10 端共同上盖 (4)][cover]对非负子源主项的核对。结合 (6)，对原表整胞增量 $D_C=\mathcal F(h)-\mathcal F(h-h_C)$ 有
$$
  \mathbb E_\sigma\sum_C \sup_{0\le v_C\le h_C}
   \left|\mathcal F(h-h_C+v_C)-\mathcal F(h-h_C)
                         -D_C\,Q_X(v_C)/x_C\right|\le C H_J.        \tag{7}
$$
这里也可只对 $v_C$ 是原分量有理倍数的取法使用 (7)，足够以下结论。

[cover]: ../../20261211-ising-c4-10-replica-coupling/tilt/cover.md#统一于格依赖子源的摊开

在 (7) 中取 $h=t\mu_n$ 而 $v_C=s\mu_n|_C$，$0\le s\le t$。固定 $J,t$ 先送 $n$，再送 $t\to\infty$，顺序同[独删稿](saturate.md#固定层先让有限剂量逼近饱和)。可先对有限多个有理 $s$ 作此传递，单调穷竭，最后由有限剂量的连续性用全部 $s$。后者在 $A_{\sigma_C}$ 上也成立，因为 $F_0$ 对新增源质量有固定 Lipschitz 上盖，收费项由[独删稿 (3)](saturate.md)逐层积分后对新增体密度有同一上盖，传递后仍成立。于是
$$
       A_{\sigma_C}(0)-A_{\sigma_C}(s)
             \simeq V_C\,Q_X(s\nu_C)/x_C .                          \tag{8}
$$
补回 $\Lambda_{>J}$ 对左端的费用至多 $V_C-V_C^{\le J}$，对右端同样。这里用的是 $V_C-V_C^{\le J}\simeq0$ 而非只有一般删除式的 $o_{\Pr}(L_C)$。为核对这一步，从[体位置稿 (5)–(7)](ambient.md)和[联合选权 (5)](rate.md)直接得到
$$
        V_C^{\le J}\simeq V_C\simeq U_C\simeq c p_C L_C.             \tag{9}
$$
确实 $y_C\simeq M_C/\sqrt{1+c r_C^2}$，$y_C'\simeq M_C/(1+c r_C^2)^{3/2}$，后一式用[删除系数稿的割线](loss.md#固定饱和荷改变同胞的原剂量)及 (3)，取步长为任意充分高的 $r_C$ 幂。故体位置稿 (5) 的 $M_C$ 加权误差均 $\simeq0$，包括将 $b_C^0$ 换为 $p_C(1+c r_C^2)^{3/2}$。体位置稿 (6)–(7) 给 $V_C^{\le J}$ 的下盖，$U_C$ 的上盖用该稿 (5) 及[删除系数稿的代回式](loss.md#代回极限驻性)，即得 (9)。合用 (5)、(8)、(9) 得 (1)。

## Y 表的实曲线及高阶差商

在 [删除系数 (7)](loss.md) 中把 $0\le a\le1$ 改为 $0\le a\le B$ 只会增加依赖 $B$ 的常数。用上节的 $b_C^0$，由该式积分、$W_{J-2m_J} M_C\simeq0$ 和 (3) 得到
$$
 \begin{aligned}
     L(\sigma_C+a\nu_C)-L(\mu)
                      &\simeq b_C^0\{Q_Y(a\nu_C)-y_C\},\\
     P(\sigma_C+a\nu_C)-P(\mu)
                      &\simeq (a-1) M_C p_C .
 \end{aligned}
$$
第二式用非负多标核的二阶余项至多 $C_B\zeta D^2 S(\mu)[\nu_C,\nu_C]$。结合 (5)、(9) 后对 $b_C^0$ 的取值，得到 (2) 第一行。

以下说明为何此式还可在 $a=1$ 处取任意固定阶导数。不能只对每枚胞用一个与胞数无关的二阶以上上盖再直接求和。记 $F$ 为 $G$，指标层 $J$ 和平移任意，取
$$
                 f_C(z)=F(\mu+z\nu_C).
$$
存在固定 $\delta>0$ 使
$$
         \sum_C\ \sup_{|z|\le\delta}
               |f_C^{(j)}(z)|\le C_j\qquad(j\ge1).                 \tag{10}
$$
这里可用实区间，下面按局部全纯延拓证明。一切有界实乘子 $|v|\le1$，$F(\mu+z v\mu)$ 在固定复盘上有一致有界的全纯延拓。对 $Q_Y$、$R_i$ 及 $b_Y[f]$ 采用[10 端实解析性的证明][analytic]，对 $P$ 直接用多项式。为明确所需的一致性，沿 $z$ 取 $|z|<1/2$，共同磨光后各位置的场实部非负，故磁荷由正实部 Harnack 在小同心盘受中心值常数倍上盖，包含 $Q_Y(\mu+zv\mu+\tau f)$，$0\le\tau\le1$。每枚限制胞在不加探针时用其质量作上盖。沿 $f$ 相邻二进右割线的差在复盘有 $C/\tau$ 上盖，在实直径有 $C\tau$ 上盖，后者用[分离导数](../polar/contact.md)或[硬端割线 (6)](../polar/order.md#从硬钉梯度传到软剂量)。半盘的两常数定理给定小同心盘内 $C\tau^{1/2}$，可求和。由固定实剂量传递和正常族唯一性，所得盘半径及上盖均与 $v$ 无关。

[analytic]: ../../20261211-ising-c4-10-replica-coupling/tilt/class.md#真实-y-端给出非恒等的解析限制

令 $T_n(v)$ 为上述展开的 $n$ 次齐次系数。对任意实 $|v|\le1$ 有 $|T_n(v)|\le C A^n$。在任意给定有限分割上它是实齐次多项式，可先在共同磨光的有限维乘子上极化再逐项取极限。用实极化公式，关联多线性型在单位球上的上盖只多 $n^n/n!\le e^n$，故复乘子下 $|T_n(v)|\le C(2 e A)^n$。固定 $n\ge1$，对每胞取独立均匀的 $n$ 次单位根 $\xi_C$，另取 $|\alpha_C|=1$ 使 $\alpha_C^n T_n(\mathbf1_C)=|T_n(\mathbf1_C)|$。则
$$
      \sum_C |T_n(\mathbf1_C)|
       =\mathbb E\,T_n\left(\sum_C\alpha_C\xi_C\mathbf1_C\right)
                   \le C(2 e A)^n .
$$
等式来自总次数恰为 $n$，混合单项均被平均去掉。$n=1$ 时是线性。取 $\delta$ 足够小，对 $\sum_C |T_n(\mathbf1_C)|$ 乘逐项求 $j$ 阶导的几何权，即得 (10)。

由 (10) 对每个固定 $j$ 有
$$
       \Pr\left\{\sup_{|z|\le\delta}|f_C^{(j)}(z)|>
                                       M_C/r_C\right\}\to0 .
$$
确实先限制 $r_C\le\lambda$，坏胞质量和至多 $C_j\lambda$，其余质量在固定 $\lambda$ 下趋零，再送 $\lambda\downarrow0$。因此在 (2) 第一行用固定阶实差分，步长 $r_C^d$，$d$ 为任意大的固定整数，在 $a=1$ 取任意固定阶导后仍有 $\simeq$。具体的 $j$ 阶差分将值误差除以 $r_C^{dj}$，而截断余项在上述高概率事件内至多 $C_j M_C r_C^{d-1}$，显式侧有更好的相同上盖。这证明 (2) 第二行，系数来自
$$
       -\frac{d^2}{da^2}
       \left.\left(\frac{a(1+c r_C^2)^{3/2}}{\sqrt{1+c a^2r_C^2}}\right)
                  \right|_{a=1}
                       =\frac{3c r_C^2}{1+c r_C^2}.
$$

## X 和 Y 的固定阶磁荷系数

在两份表上分别记 $m_{j,Z}(\nu_C)=(-1)^j[s^{2j+1}]Q_Z(s\nu_C)$。对每个固定非负整数 $j$，有
$$
  \boxed{\qquad m_{j,Z}(\nu_C)
          \simeq M_C \frac{\binom{2j}{j}}{4^j}\,
                                (\chi_Z r_C^2)^j .
  \qquad}                                                           \tag{11}
$$
特别 $j=2$ 给 $\frac38 M_C\chi_Z^2 r_C^4$。对奇异测度此处的系数按实轴磁荷延拓读取。验证有统一零点邻域如下。由[真三点稿 (8)](potential.md)，在原表 $0\le w\le\nu_{n,C}$ 上 $P_Z(w)\le C|w|$，用三标核单调性及 $D P_Z(\nu_{n,C})\le C$ 在施场测度几乎处处。按[三次能量与首根 (1)](../limit.md)，原表的首根倒数有共同上盖。故[正谱 (3)](../polar/deficit.md)给
$$
             Q_Z(s\nu_{n,C})/s
                      =\int (1+s^2\lambda)^{-1}\,d\rho_n(\lambda)
$$
且 $\rho_n$ 总质量为 $M_{n,C}$，支撑在固定的 $[0,C']$ 内。固定胞传递后保持这一式，紧区间上的测度由实轴值唯一决定。例如读零点所有矩再用多项式稠密。于是 $Q_Z(s\nu_C)$ 的各阶导数在固定小段内由 $C_j M_C$ 上盖。对 (5) 于零点作相同步长的单侧差分，得到 (11)。

## 在一枚方向上回代双源式

[删除稿 (2)](delete.md)允许在 $X$ 侧回填 $s\nu_C$，$Y$ 侧回填 $a\nu_C$，并按 $a/\sqrt{1-c a^2/s^2}$ 计费。对 $s>0$，在 (1)–(2) 的显式主项中取
$$
         a_s=\frac{s r_C}{\sqrt{1+(s^2+c)r_C^2}},
           \qquad
       \frac{a_s}{\sqrt{1-c a_s^2/s^2}}
                  =\frac{s r_C}{\sqrt{1+s^2 r_C^2}} .
$$
两枚系数均至多一。由 (3)，收费的两份 $P$ 差可取线性主项，代回后上盖恰为 (1) 的右边至 $\simeq$。这是标量最优方向，因为显式上盖的可变部分除以 $M_Cp_C$ 后为
$$
        \frac a{\sqrt{1-c a^2/s^2}}
            -\frac{a(1+c r_C^2)^{3/2}}{\sqrt{1+c a^2r_C^2}} .
$$
第一项的导数严格递增，后一项未取负号时的导数递减，唯一交点为 $a_s$。故这类单胞等比例回填即使保留任何固定阶的小 $r_C$ 展开也没有产生严格主项差。$A=1-\epsilon Q_X-\Lambda,\ X=Y$ 的替代目标在同样前提下仍满足全页结论。
