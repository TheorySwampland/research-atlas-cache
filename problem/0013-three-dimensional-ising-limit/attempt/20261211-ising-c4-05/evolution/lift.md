# 标记能量的检测与剔除移动纵窗

**ising-05 子研究，Lacia 的条件证明。** 用[整轴公式 (1)–(7)](clock.md)、[探测器与能量 (1)](../sector/comparison.md)、[原子同窗 (1)–(5)](../sector/atom.md)、[三个部分与提升 (1)–(3)](../sector/operator.md)及所列输入。结论在任一固定实际切线上。保留横位置标签后，原子所需的对数纵带下盖在删掉任意固定数目的移动纵窗后仍然成立，窗宽甚至可以共同缓慢趋于无穷。

## 记号

在[提升稿](../sector/operator.md#加一份读出点)的带位置空间 $\mathcal K$ 中，用 $s=b$ 表原源光动量，$z$ 为加回中心后的标记位置，
$$
             w_z=\lambda(\{z\}),\qquad e_z=s w_z .
$$
先固定 $0<s_0<s_1<\infty$，只用 $s_0\le s\le s_1$。对有限和
$$
    F=\sum_i h_i\otimes\phi_i,\qquad
          \psi_i=b^{-1/2}\phi_i,\qquad
    \mathcal J_\delta F=\sum_i h_i(y)D A^{-1/2} B_\delta^*\phi_i
$$
取 $h_i$ 光滑紧支，$\phi_i$ 在上述带及任一固定物理紧能带中。$A$ 是源物理时间能量，$B_\delta$ 是[推进稿](../boost/limit.md)的真实推进。$\mathcal J_\delta F$ 暂按这份表示读，其范数趋于 $\|F\|_{\mathcal K}$，由[推进强极限 (1)](../boost/strong.md)及极化。$F$ 的零表示在所有有界位置权下均不留费用。

固定[整轴公式](clock.md)中的 $g,\omega,P$，$0\le P,\omega\le1$。令 $U_X(-z e_\perp)$ 为源横移，使外位置变量 $Y$ 的原波读在 $Y+z$。写
$$
   (\mathcal T_\delta F)(v,z)=
           \sum_i h_i(z)\,Y_\delta[U_X(-z e_\perp)\psi_i](v).
$$
右端每份 $Y_\delta$ 用[整轴公式 (1)](clock.md)。以 $g^\flat$ 表 $g$ 的酉 Fourier 变换，定义
$$
  d(s,w)=s w\int_0^\infty
        |g^\flat(q)\omega(q)|^2
         \left|P\left(\frac{q^2}{2sw},
                            q^2(1/w-1)\right)\right|^2 dq
                 \quad(w>0),\qquad d(s,0)=0 .
$$
则
$$
 \boxed{\quad
   \lim_{\delta\downarrow0}\|\mathcal T_\delta F\|_{L^2(dv\,dz)}^2
                         =\langle F,d(s,w_z)F\rangle_{\mathcal K}.
   \quad}                                                         \tag{1}
$$
对任一固定 $t\in\mathbb R$ 在极限中还交织 $e^{it e_z}$ 与纵移 $v\mapsto v-t$。准确含义是把 $\mathcal T_\delta F$ 送到沿任意自由超滤的 Hilbert 空间，由 (1) 延拓为有界算子 $\mathcal T$，有
$$
                   \mathcal T(e^{it e_z}F)(v,z)
                                  =(\mathcal T F)(v-t,z)             \tag{2}
$$
按上述列空间的变换理解。点态 $v$ 不在这一超极限中取值。

## 同一份位置权

给任意随 $\delta$ 变化的实窗 $0\le f_\delta(v,z)\le1$，满足
$$
      \operatorname{Lip}_v f_\delta+
                       \delta\operatorname{Lip}_z f_\delta\to0 .
$$
有常数 $C$，只用选定的两端 $s$ 和各窗，不用物理源能量上限或有限和的项数，使
$$
 \boxed{\quad
  \|f_\delta\mathcal T_\delta F\|_{L^2(dv\,dz)}^2
       \le C\left\|f_\delta\left(\frac{x}{\sqrt2\delta},y\right)
                                  \mathcal J_\delta F\right\|^2+o(1).
 \quad}                                                           \tag{3}
$$
误差逐有限和趋零，对同一 Lipschitz 上盖下的窗一致。这里 $(x,y)$ 是源真面坐标。

证明 (1)–(2)。对每个 $z$，按 07 [单点模型 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/massless/particle.md)，$a=q^2/(2sw)$，$m^2=q^2(1/w-1)$。在 $Y=-u$ 读出的内部原子 $u$ 的模型波幅是
$$
             s w\,g^\flat(q)\sum_i h_i(z)\psi_i(s,z-u).
$$
其余重数及共同谱变量省略。乘好 $\omega,P$ 后作范数，先用 (1) 所引整轴稿的等距换元，再积 $z$，用 $Y=z-u$ 和 $\psi_i=b^{-1/2}\phi_i$。模型的 $w^2$ 中一份已经进入 $\lambda(dz)$，得到 (1)。固定紧支上用单轴上盖支配 $z$ 积分。给纵移后的内积只须在同一极化式中多乘 $e^{itq^2/(2a)}$，由模型即是 $e^{it e_z}$。比较两份范数和交叉项得到 (2)，先用有限和逼近其右侧所需的标记输入。该逼近在 $\mathcal K$ 内可行，因为常横槽向量乘光滑紧横窗的有限和稠密，物理紧带可再作强逼近，$b$ 限带与物理谱投影对易。

证明 (3)。在[整轴稿 (7)](clock.md#缓变纵窗)先作有限线性组合，$z$ 暂固定。对 $z$ 积分，误差由单轴上盖与整面探测器上盖在固定紧集支配。换 $z=\delta y'$，$x'=\sqrt2 v$，使用横移协变，左边由常数倍的
$$
   \sum_j\int f_\delta(x'/\sqrt2,\delta y')^2
        \left\|\sum_i h_i(\delta y') A_j(0,x',y')W_\delta\psi_i
                                                \right\|^2dx'\,dy'
                                                                    \tag{4}
$$
加 $o(1)$ 上盖。实验室坐标用撇号。对单一源可直接用[探测器比较 (1)](../sector/comparison.md)。对叠加，在 $z$ 轴上把所有 $h_i$ 同时按固定小间距 $\epsilon$ 冻结。具体取紧集附近光滑平方分割 $\sum_l p_l(z)^2=1$，每片直径至多 $C\epsilon$ 且重叠有界，分割在所有支撑并集上完整，在外至多为一。在 (4) 的第 $l$ 份用 $p_l(\delta y')$，再将 $h_i$ 换成该片一点的值。由整面上盖，所有替换的平方和开方至多 $C_F\epsilon$，因为每个 $i$ 的冻结误差在每点按 $p_l^2$ 求和至多 $C_{h_i}\epsilon^2$。取 $p_l$ 非负，逐片对固定组合源使用同一探测器比较，位置权为 $p_l(\delta y')f_\delta(x'/\sqrt2,\delta y')$。目标物理能量在充分小 $\delta$ 时只由 $s_1$ 给共同上盖。还原 $h_i$ 的费用由 $\|D w\|^2=\langle w,A w\rangle$ 同样控制。先送 $\delta\downarrow0$，再送 $\epsilon\downarrow0$，比较常数无须乘有限和的项数。

最后用[同窗稿 (5) 后](../sector/atom.md#同一横位的积分)的真面单位换元及
$$
      \left\|\sqrt{\sqrt2\delta}\,D B_\delta^* b^{-1/2}\phi_i
                                  - D A^{-1/2}B_\delta^*\phi_i\right\|\to0 .
$$
后式因 $\sqrt{b+\delta^2a}\,b^{-1/2}\phi_i\to\phi_i$，每槽的固定上盖足以相加。常数吸收固定的坐标因子，证 (3)。

## 没有移动定宽质量

有一个比整轴稿 (6) 较强的结论，
$$
   \boxed{\quad
          \int_{\mathbb R}\sup_v
                \|(\mathcal T_\delta F)(v,z)\|^2dz\longrightarrow0 .
   \quad}                                                         \tag{5}
$$
用 (1) 的普通积分选 $v$ 连续版本。对每个固定 $z$ 和每一槽，在 $d$ 标架写
$$
               e^{-iv q^2/(2a)}
                  = e^{iv m^2/(2a)} e^{-iv b} .
$$
第一因子与 $N$ 强交换。后一因子乘窄角响应后，所有固定宽 $N$ 带的范数随 $\delta\to0$ 一致于 $v$ 趋零，由 t16w [移动谱窗 (2)](../../20261211-conformal-locality/horizon/carrier.md#移动谱窗)。把整轴稿 (1) 改回 $q$ 积分，剩下的核是 $\omega(q)\sqrt{q/a}\,P(a,m^2)$，在所需 $a$ 带是共同光滑紧支族。作为从 $q$ 二次空间到标量的测试，$|N|>M$ 的范数按任意幂趋零，因 $N=i a\partial_q$。先令 $\delta\downarrow0$ 再令 $M\to\infty$ 即得逐 $z$ 结论。按 Cauchy 和窄角上盖，该上确界对固定有限和有共同可积上盖，得 (5)。

## 可删掉的集合

固定 $\eta>0$，把各窗选成 $d(s,w)\ge c w$ 于 $s_0\le s\le s_1,\ w\ge\eta$。只须取 $\|g\|_2=1$，令 $\omega$ 在其 Fourier 支撑为一，并按这两个带把 $P$ 的一段取值一。存在常数 $K,c_\eta>0$ 和共同的数列函数 $l_\delta\to\infty,\ l_\delta=o(\log(1/\delta))$，使下述结论对任意上述有限和成立。设 $S_\delta\subset\mathbb R^2_{v,z}$ 为闭集。以
$$
       d_\delta((v,z),(v',z'))=
                \max\{|v-v'|,\delta^{-1}|z-z'|\}
$$
取邻域。要求几乎每条固定 $z$ 的纵切片满足
$$
       \big|\{v: d_\delta((v,z),S_\delta)<\sqrt{l_\delta}\}\big|
                                                   \le l_\delta .
$$
例如固定数目的图线 $v=r_{\delta,j}(z)$，$\delta\operatorname{Lip}r_{\delta,j}$ 一致有界，各自加宽到 $o(l_\delta)$，均符合要求。令
$$
    U_\delta=\big\{(v,z):\sqrt{l_\delta}<|v|<K\log(1/\delta)\big\}
                                                 \setminus S_\delta .
$$
则
$$
 \boxed{\quad
   \liminf_{\delta\downarrow0}
       \left\|\mathbf1_{U_\delta}\left(\frac{x}{\sqrt2\delta},y\right)
                                \mathcal J_\delta F\right\|^2
        \ge c_\eta\,
              \langle F,w_z\mathbf1_{\{w_z\ge\eta\}} F\rangle_{\mathcal K}.
    \quad}                                                        \tag{6}
$$
同一 $l_\delta$ 可用于这份切线和固定两端 $s$、固定 $\eta$ 下的全部有限和及全部允许的 $S_\delta$，未给其增长速度。

先选 $\mathcal K$ 中该 $s$ 带的一列稠密有限和。依 (5) 由对角选择让乘上 $l_\delta$ 后的量对这列每个成员仍趋零。由[整轴稿 (5)](clock.md#轴端和密度)及紧支 $z$ 积分，$|v|>K\log(1/\delta)/2$ 的 $\mathcal T_\delta F$ 二次质量趋零，$K$ 可共同选。取
$$
       f_\delta(v,z)=\min\{1,
                   d_\delta((v,z),U_\delta^c)/\sqrt{l_\delta}\} .
$$
它满足 (3) 所要求的两项小量。按 (5)，所删集合的邻域及 $|v|\le2\sqrt{l_\delta}$ 两部分总计的二次质量趋零。故 (3) 左侧趋于 (1) 的值，右侧至多 (6) 左端取极限前的量乘固定常数加 $o(1)$。先得 (6) 于稠密列，再用 $\mathcal J_\delta$ 的渐近等距性按范数逼近任一有限和。结论也能在任一自由超滤的标记扩张中按正算子序读取。整个证明不需令 $F$ 随 $\delta$ 改变。

**尚缺。** 若这类真面能量确能归入每条横片上少量移动纵窗，(6) 即可排除相应原子。现在仅给出不浓集的必要条件，未排除一份横片上的能量连续铺散在对数纵带内。
