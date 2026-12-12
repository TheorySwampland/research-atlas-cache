# 在同一半轴上消去升能类时转移

**ising-05 子研究，Lacia 的条件证明。** 接[同楔平直窗 (1)–(5)](flat.md)、[高法向能量泄漏 (1)–(4)](leak.md)及其输入。用[零面点型 (2)–(5)](../sector/boundary.md)和[同楔交换差 (1)–(4)](../boost/notch.md)。本页改动三变量相位，给一族**不再有类时泄漏**的估计。还没有在该估计的左边恢复所有需要的角带。

## 两个解析方向

物理动量写 $(a,b,k)$，算子转移写
$$
 A=\Delta a,\qquad G=\Delta b,\qquad K=\Delta k,\qquad
                  s=K^2-2AG .
$$
时空测试的反演相位是 $-iAu-iGv+iKy$。$\widehat F$ 下文专指此约定下的转移幅，$s>0$ 为类空。用 $R_\theta=e^{i\theta N}$ 记保持 $d$ 的零旋转，$B$ 为使 $v$ 放大的推进生成元。对 $T(F)$ 作 $R_\theta$ 共轭，频率幅变为
$$
    \widehat F(A,G-\theta K+\theta^2 A/2,K-\theta A)
$$
再乘分量之间次数至多四的矩阵多项式。特别 $A,s$ 不变。取单个应力分量即可，允许有限线性组合。

设 $L\in\mathbb R,\ c>0,\ d\in\mathbb R$，满足
$$
       P(K)=cK^2+K+L+d\ge0\quad(\forall K\in\mathbb R).
$$
对 $A\ne0,\ K\ne L$ 用相位
$$
 \boxed{\quad
    \Phi=2G\left(c+\frac1{K-L}\right)-\frac{P(K)}{A}
         =\frac1A\left(\frac{L^2-s}{K-L}-cs-d\right).
    \quad}                                                         \tag{1}
$$
置 $K_0=L-1/c$。选 $H(A)$ 为上半面有界全纯函数的 Schwartz 边值，在零处平坦，$g(K)$ 为下半面有界全纯函数的 Schwartz 边值，在 $L,K_0$ 两处平坦。可要求 $H$ 在上半面含 $e^{i\eta A}$ 因子，$\eta>0$，去掉此因子后仍有界全纯。取快速下降的版本，在相应半面内连乘任意多项式仍有界。例如取正半轴内部光滑紧支函数的 Fourier 积分，用 $e^{iAu}$ 及 $e^{-iKy}$，再分别乘
$$
            \exp(-(-iA)^{-\beta}),\qquad
        \prod_{l\in\{L,K_0\}} \exp(-(i(K-l))^{-\beta}),
                         \qquad 0<\beta<1 .
$$
取主支。闭半面内指数实部至多为 $-\cos(\pi\beta/2)$ 乘相应距离的 $-\beta$ 次幂，故任意固定阶导数在所需点平坦。允许在这些幅上另乘多项式。

令 $r\ge1$，$\rho\in C_c^\infty((0,\infty))$，$m$ 为充分大的固定正整数。取
$$
     \widehat F_r(A,G,K)
      =H(A)g(K)s^m \int_0^\infty \rho(t)e^{irt\Phi}\,dt .           \tag{2}
$$
在上述例外点补零。令 $F_r^+,F_r^-$ 分别表示按 $s>0,\ s<0$ 切分的幅所给的测试，$m$ 只需大到使切分后的一切所用应力图均连续。上标不表示能量正负。

## 结论

源 $C$ 为[同楔平直窗](flat.md)的左楔内紧局域光滑算子，$\psi_\delta=W_\delta C\Omega=C_\delta\Omega$。用
$$
  P_B=(1+e^{-2\pi B})^{-1/2},\qquad
   V_h(N)=\mathbf1_{N<0}\exp\!\left(-\log^2(-N/h)\right),\quad h\ge1 .
$$
取光滑 $0\le\xi\le1$，在 $v\le-\epsilon_0$ 为一，$v\ge-\epsilon_0/2$ 为零，$\epsilon_0>0$ 充分小使 $C_\delta$ 支在 $v<-2\epsilon_0$。则有固定 $j,D$ 及固定阶 Schwartz 半范数 $p_j$，使
$$
 \boxed{\quad
   \delta^{-1/2}\|P_B V_h(N)T(F_r^+)\psi_\delta\|
                 \le C\,p_j(\xi F_r)+C (1+r)^D\sqrt\delta .
   \quad}                                                         \tag{3}
$$
常数对 $h\ge1$ 一致。另有
$$
 \boxed{\quad
   \|V_h(N)[T(F_r^-),C_\delta]\Omega\|
            \le C (1+r)^D(\delta/h+\delta^2) .
   \quad}                                                         \tag{4}
$$
(4) 在普通 Hilbert 范数成立，故不涉及高 $a$ 截断与模权交换。只在 (3) 右端使用**整窗**的负 $v$ 部分。对数级的 $r,h$ 不损害 (3) 的末项。参数 $c,L,d$、$H,g,\rho$ 暂时固定，改变时需另计半范数。

## 支撑和光滑性

令 $\lambda(K)=2(c+1/(K-L))$。积掉 $t$ 后，任意有限次频率导数在 $A=0$ 或 $K=L$ 等例外点以外，至多花费 $r,|A|,|A|^{-1},1+|K|,|K-L|^{-1},1+|G|$ 的固定多项式，乘 $H,g$ 的相应导数和 $(1+|r\Phi|)^{-M}$，其中 $M$ 任取。利用
$$
      |G|\le \frac{|K-L|}{2c|K-K_0|}
                    \left(|\Phi|+\frac{|P(K)|}{|A|}\right)
$$
及平坦性，得到全部 Schwartz 半范数的上盖，增长至多是 $r$ 的固定幂，幂次只取决于该半范数。切分 $s$ 后在任意预先指定的有限阶上亦然，先选阶再增 $m$。若需由 Schwartz 窗定义切分项，先将 $s=0$ 两侧宽 $\varepsilon$ 的带光滑删去，按 $s^m$ 的零点和前述上盖在所需半范数中收敛。$m$ 只为切分处的有限阶连续性所需，由应力能量图界先固定一次即可。

固定实 $G,K$，当 $\Im A>0$ 时，$-P(K)/A$ 虚部非负，故指数不增长。沿 $A$ 下界为零的上半面移线，得 $u\ge\eta$ 的支撑。具体可先从 $\Im A>0$ 移至更高平行线，$H(A)e^{-i\eta A}$ 支付全部需要的幂，$u<\eta$ 时有严格指数衰减。另在固定 $A,K$ 作 $G$ 的逆变换，$s^m$ 只产生 $\delta$ 分布的导数，故
$$
       v\in r\lambda(K)\operatorname{supp}\rho .                    \tag{5}
$$
特别在 $v<0$ 只读 $K_0<K<L$，其余频率不进入右端的 $p_j(\xi F_r)$。这是对整窗的部分 Fourier 变换所说的支撑，切开类时、类空后不再使用。

## 消去类时项

先在 $F_r^-$ 内取 $A>0$，将所得测试记作 $F_\uparrow$。对任一固定 $A>0,s<0$，由 (1) 第二式，$K$ 在下半面时
$$
              \Im\frac{L^2-s}{A(K-L)}\ge0 .
$$
所以沿 $K\mapsto K-\theta A$ 的群轨道，(2) 作为 $\theta$ 的函数在上半面全纯，固定该轨道时有足够的快速下降，连乘换标架的矩阵多项式仍然如此。因而对所有 $h>0$，若
$$
       V_h(z)=\int_{\mathbb R} \kappa_h(\theta)e^{i\theta z}d\theta,
                 \qquad \kappa_h(\theta)=h\kappa_1(h\theta),
$$
则
$$
      \int \kappa_h(\theta)
           R_\theta T(F_\uparrow)R_{-\theta}\,d\theta=0             \tag{6}
$$
按能量图成立。确实 $V_1$ 在零处平坦，为负半轴上的 Schwartz 函数。先用其支在负紧段的光滑逼近，沿每条轨道对 $\theta$ 上移轮廓即可，因 $\kappa_h$ 的反演相位是 $-i\theta z,\ z<0$。撤去逼近用实 $\theta$ 上的 Schwartz 收敛。整窗上实角共轭的有限阶半范数按 $\theta$ 多项式增长，故可在频率侧先逐点算得零再按能量图使用。$s$ 截断取为 $s$ 本身的函数，不破坏轨道上的全纯性。$A=0$ 的截断同理。

用 $R_\theta\psi_\delta=W_\delta R_{\delta\theta} C\Omega$，任一固定阶目标能量图中
$$
        \|E^j(R_\theta-1)\psi_\delta\|
                    \le C_j\delta|\theta|(1+|\theta|)^{D_j}.
$$
因此在 $V_h(N)T(F_\uparrow)\psi_\delta$ 中把末端 $R_\theta\psi_\delta$ 换成 $\psi_\delta$，按 (6) 主项为零，误差至多 $C (1+r)^D\delta/h$。同理对 $C_\delta T(F_\uparrow)\Omega$，用
$\|R_\theta C_\delta R_{-\theta}-C_\delta\|\le C\delta|\theta|$
及 (6)。这些上盖不要求 $T(F_\uparrow)$ 的输入真空化，也不限制 $b$ 转移靠近零。

$A<0$ 的类时项杀真空。在 $|A|\asymp l$ 的二幂片，输入必须有 $a\ge c_1 l$。因 $aW_\delta=\delta^2 W_\delta a$，这一输入的固定能量图费用至多 $C\delta^2/l$。取光滑分割，平坦性与 $H$ 的迅降使每片测试的固定阶费用至多 $C(1+r)^D \min(l^2,l^{-2})$，足以求和。两段合并证明 (4)。

## 送过模权

$e^{it B}N e^{-it B}=e^{-t}N$，所以 $V_h(N)$ 可按[零面点型 (3)](../sector/boundary.md#两面图)的同一闭图证明送过 $e^{\pi B}$。在 $N<0$ 的谱上将 $\log(-N/h)$ 换成 $\log(-N/h)+z$，$0\le\Im z\le\pi$，其余谱上保持为零。所用算子范数至多 $e^{\pi^2}$，故
$$
             \|P_B V_h(N)w\|\le C\|P_B w\|
$$
对全部 $w$ 成立。可直接将 $w$ 分到 $B\ge0$ 和 $B<0$，第一块付普通范数，第二块用 $\|P_B z\|\le\|e^{\pi B}z\|$ 及上述闭图式。不能将 $V_h$ 换成任意一枚负紧带硬截断。

因 $u\ge\eta$，$\xi F_r$ 在左楔。按[同楔交换差 (2)](../boost/notch.md)作二幂盒分割，给 $\|P_B [T(\xi F_r),C_\delta]\Omega\|\le C\sqrt\delta\,p_j(\xi F_r)$。整窗剩下部分在 $u<c_C/(2\delta^2)$ 与 $C_\delta$ 类空，$c_C>0$ 是源 $u$ 的下界。用光滑分割，$u$ 的大尾多取固定阶 Schwartz 权即至多 $C(1+r)^D\delta^2$。合上段及 (4)，再用 $T(F_r^+)\Omega=0$，得到 (3)。

**限制**　(3) 右端若要很小，(5) 提示压低 $g$ 在有限区间 $(K_0,L)$ 上的模。$g$ 的下半面解析条件同时影响 $V_h(N)$ 的左端。[相位代价](cost.md)计算了这种做法的一个临界阻碍。
