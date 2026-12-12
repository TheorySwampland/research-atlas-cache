# 移动自旋带和质量平方的共同逃逸

Lacia，t16v。候选推导。使用[固定输出空间动量 (1)–(5)](detector.md)、07 [静止自旋 (2)][spin]及[全光线公式 (2)][angle]的全部逐切线输入。$M,S$ 分别为内部质量、静止自旋，$J=MS$。$M,J$ 强对易，$\Lambda^2=\mu(x^2)$。与 07 [固定自旋乘积带的逃逸][low]相比，允许作快速旋转相位的校正，校正参数可以随切线无界移动。

## 结论

取任意实际切线列上的内部单位向量 $c_i$，设对每个 $\epsilon>0$
$$
          \|\mathbf1_{M>\epsilon}c_i\|\longrightarrow0,\qquad
          \langle c_i,\mu(|x|>\epsilon)c_i\rangle\longrightarrow0 .
                                                                    \tag{1}
$$
第二个条件可由 $\Lambda$ 的谱边际趋零给出。则对每个 $R<\infty$，
$$
 \boxed{\quad
      \sup_{\tau,\sigma\in\mathbb R}
       \|\mathbf1_{\{|J-\tau|+|JM^2-\sigma|\le R\}}c_i\|
                           \longrightarrow0 .
       \quad}                                                       \tag{2}
$$
特别地，有一致常数 $c>0$，对每个单位向量 $w$，
$$
 \boxed{\qquad
    \|\Lambda w\|\big(\|M w\|
       +\inf_{\tau}\|(J-\tau)w\|
       +\inf_{\sigma}\|(JM^2-\sigma)w\|^{1/3}\big)\ge c .
       \qquad}                                                      \tag{3}
$$
只在各项有限时解读。这允许两个中心都远离零，且不要求 $w$ 为任一群的实向量。没有排除两个移动量的联合谱持续摊开的列。

## 两个移动中心

可取 $\epsilon_i\downarrow0$ 足够慢，将 $c_i$ 限在 $M\le\epsilon_i$ 再归一，普通范数误差趋零，故仍有 (1)。假设 (2) 失败，取给定的 $\tau_i,\sigma_i$ 和一条投影范数有正下界的子列。有界的 $\tau_i$ 已由 [07 固定带][low] 的 [06 概率窗版本][short] 排除，故取 $|\tau_i|\to\infty$。对每个 $i$ 取 $t_i\in[0,\epsilon_i^2]$ 为 $\sigma_i/\tau_i$ 到该区间的最近点。则所用带内
$$
        |\tau_i|\,|M^2-t_i|\le R(1+\epsilon_i^2).
$$
在下文记 $\tau=\tau_i,\ t=t_i$，取联合投影
$$
      E_{L,i}=\mathbf1_{\{|J-\tau|+|\tau|\,|M^2-t|\le L\}} .
$$
目标为证每个固定 $L$ 都有 $\|E_{L,i}c_i\|\to0$。

## 一枚真实应力窗

在 $p=a n+b d+k e$ 标架取 $n\cdot d=1$，$a=(k^2+m^2)/(2b)$，其中 $m$ 是质量谱变量。保持 $d$ 的零旋转为 $U_s=e^{isN}$。从公共变量 $(B,K)$ 出发，置 $u=m^2$，定义
$$
       A=\frac{K^2+u}{2B},\qquad
       p_s(B,K,u)=(a,b,k)=(A,B+sK+s^2 A/2,K+s A).
$$
按 [07 静止标架 (2)][spin]，取相应自旋转向后，$U_s$ 把 $(B,K)$ 处的波搬到 $p_s$ 并乘
$$
 \begin{aligned}
       e^{iJ\Gamma_s(B,K,u)},\qquad
       \Gamma_s(B,K,u)
        &=\frac{2}{\sqrt u}\arctan\frac{\sqrt u\,s}{2B+sK}\\
        &=\int_0^s\frac{dv}{B+vK+v^2 A/2}.
 \end{aligned}                                                       \tag{4}
$$
确实 $N=i(k\partial_b+a\partial_k)+J/b$，沿轨道积分即得。所有 $u=0$ 的值按光滑延拓读取。

取 $B_0>0$、$K_0$ 及 $q_0\ne0$。在零质量时 $(B_0,K_0)$ 与 $(B_0,K_0+q_0)$ 给两个非平行未来零动量 $p_0,p_1$。取外波 $z,z'$ 分别光滑紧支于这两个光向坐标的充分小邻域。取 $\widehat g$ 光滑紧支于 $q_0$ 附近，号取成 $g(Y+x)=\int\widehat g(q)e^{iq(Y+x)}dq$。故 $H_g$ 在横向将 $K$ 移到 $K+q$，内因子为 $G_q=\mu(e^{iqx})$，外因子为 $B$。取法向磨光 $h$ 的 Fourier 窗紧支，在
$$
                  \lambda_0=\frac{(K_0+q_0)^2-K_0^2}{2B_0}
$$
的一小邻域为一。固定小 $\delta>0$，取 $w_\delta$ 为支在 $\delta<|s|<2\delta$、$s q_0<0$ 的光滑概率窗。考虑
$$
           T_\delta=\int w_\delta(s)U_s
               \left(\int h(v)e^{iva}H_g e^{-iva}\,dv\right)
                                         U_{-s}\,ds .               \tag{5}
$$
按 [07 全光线公式][angle]，此为固定 Schwartz 应力。这里适配轴为 $n_s=n+s e+s^2d/2,\ e_s=e+s d$，全光线公式可按这组坐标使用。确实把 $n_s$ 归一到固定时间分量只引入光滑角度权，$e_s$ 与相应的标准横轴相差一份 $n_s$，等于在转移变量上平移法向频率。也可由 [07 普通角稿的同一换元][ordinary]，将光滑的角度、法向频率及横频率共同窗在紧盒按 Fourier 级数展开。换元 Jacobian 在所取紧块离零。

转移形如 $\lambda n_s+q e_s$，在 $b$ 上移动 $s q+s^2\lambda/2$，严格为负。先取 $\lambda$ 支撑充分窄，再取两外波支撑及 $q$ 支撑更窄、$\delta$ 足够小，使转移均靠近 $p_1-p_0$，且两外波夹取时实际的 $a$ 差都在平台内。因 $2p_0-p_1$ 严格类空，[探测器 (3)](detector.md#反向转移被前向锥挡住)成立。在以下夹取中都可以去掉 $h$。每个固定 $\delta$ 先用 [探测器 (5)](detector.md#可加的双侧权) 送 $i\to\infty$，无需应力窗半范数在缩角中一致。

## 只用允许的变量校正相位

给定输入的 $b,k$ 及输出的实验室空间动量 $\mathbf p'$，先把两腿的质量平方均当作 $t$。输入保留 $b,k$，因而 $a_0=(k^2+t)/(2b)$。输出由 $\mathbf p'$ 及质量平方 $t$ 算出正能动量 $a'_0,b'_0,k'$。此处下标零表示推算值。解小根 $s_0$，
$$
              b'_0-b-s_0(k'-k)+\tfrac12 s_0^2(a'_0-a_0)=0 .
                                                                    \tag{6}
$$
零角中心处对 $s_0$ 的导数为 $-q_0$，故小盒上有光滑根。写
$$
    g_t(l;b,k)=\frac{2}{\sqrt t}\arctan\frac{\sqrt t\,l}{2b-l k},
    \qquad
    D_0=g_t(s_0;b'_0,k')-g_t(s_0;b,k) .
$$
$g_t$ 表把 (4) 改在旋转后的变量读取，因 $2b-sk=2B+sK$。给 (5) 的双侧矩阵元乘上
$$
                           \exp(-i\tau D_0).                        \tag{7}
$$
此权只读 [探测器 (5)](detector.md#可加的双侧权) 允许的变量，可在所取小盒外用光滑截断延拓。故输入 $z c_i$、输出 $z'E_{L,i} c_i$ 时，校正后的配对对每个固定 $L,\delta$ 都趋零。

为算同一配对，将 (5) 两端都换回公共变量。输入为 $p_s(B,K,u)$，输出为 $p_s(B,K+q,u')$，$u'$ 是输出质量平方。写
$$
  \Gamma=\Gamma_s(B,K,u),\qquad
  \Gamma'=\Gamma_s(B,K+q,u'),\qquad
  D(s,u,u')=\Gamma'-\Gamma-D_0 .
$$
$B,K,q,t$ 在 $D$ 的记号中略去。于是总相位为
$$
       (J'-\tau)\Gamma'-(J-\tau)\Gamma+\tau D(s,u,u') .             \tag{8}
$$
其中 $J'$ 仅表示输出谱值。所有双谱读数先按平滑张量展开理解，中间保留 $G_q$。此处未假设 $G_q$ 与质量或自旋交换。

## 三次项

先取 $u'=t$，则 $\mathbf p'$ 的推算是精确的。把 (6) 左端在 $s$ 处求值，得 $s^2(u-t)/(4b)$。故 $s_0-s=O(s^2(u-t))$。更要紧的是
$$
       \partial_l g_t(l;b,k)=
           (b-lk+l^2 a_0/2)^{-1}.
$$
两腿在 $l=s$ 处的导数之差为 $O(s^2(u-t))$，因为分母在输出为 $B$，在输入为 $B+s^2(t-u)/(4b)$。故将 $D_0$ 中的 $s_0$ 换成 $s$ 只需 $O(s^4(u-t)^2)$。固定 $b,k$ 展开
$$
       g_u(s;b,k)=\frac{2s}{2b-sk}
                 -\frac{2u s^3}{3(2b-sk)^3}+O(u^2s^5).
$$
于是
$$
                D(s,u,t)=(u-t)d(s,u,t),\qquad
                d(s,u,t)=\frac{s^3}{12B^3}+O(s^4) .               \tag{9}
$$
余项是 $s^4$ 乘共同有界的光滑函数，任意固定阶亦然。确实上述小根、反正切及它们的差商在共同紧盒光滑，且 $D(s,t,t)=0$。因而 $|d'|\le C s^2$，$d'''$ 有严格正下界，撇号对 $s$ 求导。

在真实输出上用 $u'=t+w/|\tau|$，$|w|\le L$。固定 $L$ 后有
$$
 \left\|\exp\!\left(i\tau[D(s,u,t+w/|\tau|)-D(s,u,t)]\right)-1
           \right\|_{C^2_w([-L,L])}
                    \le C_L(\delta+|\tau|^{-1}) .                  \tag{10}
$$
确实在 $s=0,u'=t$ 时根 $s_0=0$，$g_t(0;\cdot)=0$，对 $s_0$ 的两腿导数相等。故 $\partial_{u'}D(0,u,t)=0$，余下由共同光滑性给出。$t=0$ 附近若用到少量负的推算质量平方，只在光滑公式中延拓，空间动量模离零。

说明 (10) 在算子配对中的用法。乘固定平滑截断将 $w$ 区间略微扩大并周期化。逐 $u$ 作 $w$ 的 Fourier 展开，系数上确界之和至多 $C_L(\delta+|\tau|^{-1})$，用两次分部积分。每项在 $G_q$ 左侧是一枚输出酉，在右侧是输入质量的有界函数，故总误差同阶。其余单侧相位均为酉。这避免了从双变量上确界直接推出夹取算子界。每个固定 $i$ 可先在紧质量区上对两变量都取光滑张量展开，再按同一 Fourier 展开得到 (10) 的估计。所有谱演算均作用于有界窗，允许先对自旋作有限截断再取极限。

## 移走快速相位

以 $z(B,K),z'(B,K+q)$ 代替旋转后读到的两外波，费用 $O(\delta)$。两者的支撑均在共同紧块，读数差逐端按上确界算即可。输出端可去掉 $(J'-\tau)\Gamma'$，代价 $O_L(\delta)$。利用 (10) 和 (9)，(7) 校正后的配对在 $O_L(\delta+|\tau|^{-1})$ 内为
$$
 \int \overline{z'(B,K+q)}\,z(B,K)\widehat g(q)\,
       \big\langle E_{L,i} c_i, G_q\,F_{i,\delta}(B,K,q)c_i\big\rangle
                                               \,dB\,dK\,dq ,        \tag{11}
$$
这里 $H_g$ 给的 $B$ 与 $dB/B$ 相消，$F_{i,\delta}$ 是输入谱乘子
$$
          \int w_\delta(s)
             \exp\{i[-(J-\tau)\Gamma_s(B,K,u)
                         +\tau(u-t)d(s,u,t)]\}\,ds .
$$
所有估计在 (11) 的固定外变量紧块上一致。

令 $a_1=J-\tau,\ a_3=\tau(u-t)$。若 $|a_1|\ge c_* |a_3|$，取固定 $c_*>0$ 小，再限 $\delta$ 足够小，则相位一阶导数模至少为 $c|a_1|$，二阶至多 $C|a_1|$。这是 (4) 和 (9) 的直接结果。若 $|a_1|<c_*|a_3|$，三阶导数模至少为 $c|a_3|$。前者分部一次，后者用三阶 van der Corput，得到
$$
        |F_{i,\delta}|\le C_\delta
                         (1+|a_1|+|a_3|)^{-1/3}.
$$
三阶估计也可先删去 $|\mathrm{phase}'|\le |a_3|^{1/3}$ 的集合，由一阶导数的严格二次凸性或凹性，该集合长度至多 $C |a_3|^{-1/3}$。剩余分成有界多片，一阶导数单调，分部即得。另一方面 $|F_{i,\delta}-1|\le C_L\delta$ 在 $E_{L,i}$ 上成立。

取任一自由超滤，在内部 Hilbert 超积记 $E_L=[E_{L,i}]$、$P=\mathrm{s}\!-\!\lim_{L\to\infty}E_L$、$c=[c_i]$。由前一上盖，对每个固定小 $\delta$，$F_{i,\delta}$ 在 $(1-P)c$ 上的像在超积为零。具体取代表 $(1-E_{H,i})$ 乘该向量，费用至多 $C_\delta(1+H)^{-1/3}$，再令 $H\to\infty$。在 $Pc$ 上，先固定 $H$ 逼近 $E_H c$，再缩角得
$$
       \lim_{\delta\downarrow0}\lim_{\mathcal U}
             \sup_{B,K,q}\|F_{i,\delta}(B,K,q)c_i-(Pc)_i\|=0
$$
其中 $(Pc)_i$ 为任一代表。故 (11) 可先取超滤再缩角，然后令 $L\to\infty$。由 (7) 后的消去，得到
$$
   \lim_{\mathcal U}
     \int h(q)\widehat g(q)
           \langle (Pc)_i,G_q(Pc)_i\rangle\,dq=0,\qquad
       h(q)=\int\overline{z'(B,K+q)}z(B,K)dB\,dK .                  \tag{12}
$$
没有把超极限与 $q$ 积分交换。

在任意 $q_0\ne0$ 都可以取非负两外波使 $h$ 在其小邻域严格正。因此 (12) 说明 $(Pc)_i$ 的位置概率加权测度的模糊极限，其 Fourier 变换在零点之外恒零。该极限为有限正测度，故只能为零。取实紧支窗 $0\le f\le1$ 在原点附近恒一，由 (1) 有 $G(f)c_i-c_i\to0$。于是
$$
        \|Pc\|^4=|\langle Pc,c\rangle|^2
            \le\lim_{\mathcal U}\langle(Pc)_i,G(f)(Pc)_i\rangle=0 .
$$
与所选移动带的正下界矛盾，证明 (2)。

## 换单位

若 (3) 失败，令 $D_i$ 为括号内三项的和，$\lambda_i=\|\Lambda w_i\|$。取长度单位 $l_i=\sqrt{\lambda_i/D_i}$，换至相应实际切线。此时 $M,J,JM^2,\Lambda$ 分别乘 $l_i,l_i,l_i^3,l_i^{-1}$，所以质量和长度均在普通二次均值下趋零，两项中心化偏差也都趋零。这违反 (2)。零长度核已由[短真长度 (1)](length.md)排除，零质量核见 [07 零壳][energy]。

**边界与复核。** 核对了 (3) 所需的两个独立中心、(6) 所允许的输出变量、(9) 的三次系数、(10) 的单侧 Fourier 代价以及先固定 $\delta$ 后用输出探测器的顺序。未独立复核上游整条应力逼近与磁点链。若只知 $J$ 移动带紧而 $JM^2$ 在该带上仍摊开，(2) 尚未给矛盾。

[low]: ../../../20261211-ising-c4-07-radial-comparison/commutator/low.md
[short]: ../../../20261211-c4-06-exterior-response/packetcheck/short.md#一个统一的严格收缩
[spin]: ../../../20261211-ising-c4-07-radial-comparison/commutator/spin.md#半阶估计
[angle]: ../../../20261211-ising-c4-07-radial-comparison/massless/angle.md#使用的光线公式
[ordinary]: ../../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md
[energy]: ../../../20261211-ising-c4-07-radial-comparison/massless/energy.md
